#!/usr/bin/env python3
"""Contrato do publicador: execução local, sem acesso à API real."""
import contextlib
import copy
import io
import importlib.util
import json
import subprocess
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / 'scripts/publicar_coordenacao_documental.py'
SPEC = json.loads((ROOT / 'docs/coordenacao-documental/TAREFAS.json').read_text())


class MemoryGitHub:
    """Serviço em memória: a API externa não está acessível nestes testes."""
    def __init__(self):
        self.project = {'id': 'P2', 'url': SPEC['project']['url'], 'closed': False}
        self.field_data = [
            {'id': 'STATUS', 'name': 'Status', 'options': [
                {'id': 'TODO', 'name': 'Todo'}, {'id': 'DOING', 'name': 'In Progress'},
                {'id': 'DONE', 'name': 'Done'}]}]
        self.issue_data = []
        self.item_data = []
        self.pushed = False
        self.fail_once = False
        self.set_values = []
        self.drop_verification_item = False
        self.item_reads = 0

    def get_project(self):
        return copy.deepcopy(self.project)

    def get_fields(self):
        return copy.deepcopy(self.field_data)

    def get_issues(self):
        return copy.deepcopy(self.issue_data)

    def get_items(self):
        self.item_reads += 1
        result = copy.deepcopy(self.item_data)
        if self.drop_verification_item and self.item_reads > 1:
            return result[:-1]
        return result

    def push(self):
        self.pushed = True
        return 'test-documental-sha'

    def create_front_field(self, names):
        self.field_data.append({'id': 'FRONT', 'name': 'Frente documental',
                                'options': [{'id': n, 'name': n} for n in names]})

    def create_issue(self, title, body):
        if self.fail_once and len(self.issue_data) == 3:
            self.fail_once = False
            raise RuntimeError('simulated connection failure')
        number = len(self.issue_data) + 100
        issue = {'number': number, 'title': title, 'body': body, 'state': 'OPEN',
                 'url': f'https://github.com/{SPEC["repository"]}/issues/{number}'}
        self.issue_data.append(issue)
        return copy.deepcopy(issue)

    def add_item(self, url):
        for item in self.item_data:
            if item['content']['url'] == url:
                raise RuntimeError('GraphQL: Content already exists in this project (addProjectV2ItemById)')
        item = {'id': f'ITEM{len(self.item_data)}', 'content': {'url': url}}
        self.item_data.append(item)
        return copy.deepcopy(item)

    def set_option(self, project, item, field, option):
        self.set_values.append((item, field, option))
        target = next(x for x in self.item_data if x['id'] == item)
        target['status' if field == 'STATUS' else 'Frente documental'] = option


class PublicationTests(unittest.TestCase):
    def module(self):
        self.assertTrue(MODULE.is_file(), 'publicador ainda não implementado')
        definition = importlib.util.spec_from_file_location('publication', MODULE)
        module = importlib.util.module_from_spec(definition)
        definition.loader.exec_module(module)
        return module

    def test_invalid_dependency_and_cycle_are_rejected(self):
        m = self.module()
        for dependency in ['UNKNOWN', 'DOC-A3']:
            spec = copy.deepcopy(SPEC)
            next(t for t in spec['tasks'] if t['id'] == 'DOC-A1')['depends_on'] = [dependency]
            with self.assertRaises(ValueError):
                m.validate_spec(spec)

    def test_wrong_project_is_rejected_before_any_mutation(self):
        m, service = self.module(), MemoryGitHub()
        service.project['url'] = 'https://github.com/users/Feharia/projects/3'
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(ValueError):
                m.publish(SPEC, service, Path(folder))
        self.assertFalse(service.pushed)
        self.assertEqual(service.issue_data, [])

    def test_closed_project_is_rejected_before_push(self):
        m, service = self.module(), MemoryGitHub()
        service.project['closed'] = True
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(ValueError):
                m.publish(SPEC, service, Path(folder))
        self.assertFalse(service.pushed)

    def test_repeat_publish_has_one_issue_and_item_per_task(self):
        m, service = self.module(), MemoryGitHub()
        with tempfile.TemporaryDirectory() as folder:
            result = m.publish(SPEC, service, Path(folder))
            m.publish(SPEC, service, Path(folder))
        self.assertEqual(len(service.issue_data), len(SPEC['tasks']))
        self.assertEqual(len(service.item_data), len(SPEC['tasks']))
        self.assertEqual(len(result['tasks']), len(SPEC['tasks']))
        for issue in service.issue_data:
            self.assertIn('Critérios de conclusão', issue['body'])
            self.assertIn('/tree/docs/coordenacao-relatorios/', issue['body'])
        child = next(i for i in service.issue_data if i['title'].startswith('[DOC-A2]'))
        parent = next(i for i in service.issue_data if i['title'].startswith('[DOC-A1]'))
        self.assertIn(parent['url'], child['body'])

    def test_partial_failure_can_resume_without_duplicates(self):
        m, service = self.module(), MemoryGitHub()
        service.fail_once = True
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaisesRegex(RuntimeError, 'connection failure'):
                m.publish(SPEC, service, Path(folder))
            self.assertEqual(len(service.issue_data), 3)
            m.publish(SPEC, service, Path(folder))
        self.assertEqual(len(service.issue_data), len(SPEC['tasks']))
        self.assertEqual(len({i['url'] for i in service.issue_data}), len(SPEC['tasks']))

    def test_existing_issue_body_and_progress_are_preserved(self):
        m, service = self.module(), MemoryGitHub()
        body = '<!-- cbd-documental:DOC-00 -->\nAnotação humana que deve permanecer.'
        issue = service.create_issue('[DOC-00] Contexto já editado pelo usuário', body)
        item = service.add_item(issue['url'])
        service.item_data[0]['status'] = 'In Progress'
        with tempfile.TemporaryDirectory() as folder:
            m.publish(SPEC, service, Path(folder))
        self.assertEqual(service.issue_data[0]['body'], body)
        self.assertEqual(service.item_data[0]['status'], 'In Progress')
        self.assertNotIn((item['id'], 'STATUS', 'TODO'), service.set_values)

    def test_duplicate_remote_identifier_aborts_before_push(self):
        m, service = self.module(), MemoryGitHub()
        service.create_issue('[DOC-00] um', '<!-- cbd-documental:DOC-00 -->')
        service.create_issue('[DOC-00] dois', '<!-- cbd-documental:DOC-00 -->')
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(ValueError):
                m.publish(SPEC, service, Path(folder))
        self.assertFalse(service.pushed)

    def test_conflicting_body_marker_and_title_cannot_share_one_issue(self):
        m, service = self.module(), MemoryGitHub()
        service.create_issue('[DOC-A1] Título alterado', '<!-- cbd-documental:DOC-00 -->')
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(ValueError):
                m.publish(SPEC, service, Path(folder))
        self.assertFalse(service.pushed)

    def test_resume_preserves_original_before_snapshot(self):
        m, service = self.module(), MemoryGitHub()
        service.fail_once = True
        with tempfile.TemporaryDirectory() as folder:
            evidence = Path(folder)
            with self.assertRaises(RuntimeError):
                m.publish(SPEC, service, evidence)
            original = (evidence / 'antes.json').read_bytes()
            m.publish(SPEC, service, evidence)
            self.assertEqual((evidence / 'antes.json').read_bytes(), original)

    def test_branch_push_does_not_publish_reachable_tags_with_follow_tags_enabled(self):
        m = self.module()
        self.assertTrue(hasattr(m, 'push_documentation_branch'), 'push isolado ainda não implementado')
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            source, destination = base / 'source', base / 'destination.git'
            source.mkdir()
            def git(cwd, *args):
                return subprocess.check_output(['git', *args], cwd=cwd, text=True, stderr=subprocess.DEVNULL).strip()
            git(base, 'init', '--bare', str(destination))
            git(source, 'init')
            git(source, '-c', 'user.name=Publication Test', '-c', 'user.email=test@example.invalid',
                'commit', '--allow-empty', '-m', 'fixture')
            git(source, '-c', 'user.name=Publication Test', '-c', 'user.email=test@example.invalid',
                'tag', '-a', 'should-stay-local', '-m', 'fixture')
            git(source, 'remote', 'add', 'origin', str(destination))
            git(source, 'config', 'push.followTags', 'true')
            sha = git(source, 'rev-parse', 'HEAD')
            m.push_documentation_branch(source, sha)
            self.assertEqual(git(base, '--git-dir', str(destination), 'tag'), '')
            self.assertEqual(git(base, '--git-dir', str(destination), 'rev-parse',
                                 'refs/heads/docs/coordenacao-relatorios'), sha)

    def test_automatic_project_inclusion_preserves_progress_and_finishes(self):
        m = self.module()
        class AutoAddGitHub(MemoryGitHub):
            def create_issue(self, title, body):
                issue = super().create_issue(title, body)
                super().add_item(issue['url'])
                self.item_data[-1]['status'] = 'In Progress'
                return issue
        service = AutoAddGitHub()
        with tempfile.TemporaryDirectory() as folder:
            try:
                result = m.publish(SPEC, service, Path(folder))
            except RuntimeError as error:
                self.fail(f'Inclusão automática interrompeu a publicação: {error}')
        self.assertEqual(len(service.issue_data), 16)
        self.assertEqual(len(service.item_data), 16)
        self.assertEqual(len(result['tasks']), 16)
        self.assertTrue(all(item['status'] == 'In Progress' for item in service.item_data))

    def test_item_created_during_add_conflict_is_reused(self):
        m = self.module()
        class ConcurrentAddGitHub(MemoryGitHub):
            def add_item(self, url):
                super().add_item(url)
                self.item_data[-1]['status'] = 'In Progress'
                raise RuntimeError('GraphQL: Content already exists in this project (addProjectV2ItemById)')
        service = ConcurrentAddGitHub()
        with tempfile.TemporaryDirectory() as folder:
            try:
                m.publish(SPEC, service, Path(folder))
            except RuntimeError as error:
                self.fail(f'Item incluído em paralelo não foi recuperado: {error}')
        self.assertEqual(len(service.issue_data), 16)
        self.assertEqual(len(service.item_data), 16)
        self.assertTrue(all(item['status'] == 'In Progress' for item in service.item_data))

    def test_unrelated_add_error_is_not_hidden_by_recovery(self):
        m = self.module()
        class DeniedGitHub(MemoryGitHub):
            def add_item(self, url):
                raise RuntimeError('GraphQL: Resource not accessible')
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaisesRegex(RuntimeError, 'Resource not accessible'):
                m.publish(SPEC, DeniedGitHub(), Path(folder))
            self.assertFalse((Path(folder) / 'publicacao.json').exists())

    def test_missing_project_association_cannot_report_success(self):
        m, service = self.module(), MemoryGitHub()
        service.drop_verification_item = True
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaisesRegex(RuntimeError, 'Project'):
                m.publish(SPEC, service, Path(folder))
            self.assertFalse((Path(folder) / 'publicacao.json').exists())


if __name__ == '__main__':
    with contextlib.redirect_stdout(io.StringIO()):
        unittest.main(verbosity=2)
