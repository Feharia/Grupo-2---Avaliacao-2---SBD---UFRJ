#!/usr/bin/env python3
"""Regressões do destino de publicação e da reutilização de PR; nenhuma rede."""
import tempfile
import hashlib
import json
from pathlib import Path
import unittest
from unittest.mock import patch

import publicar_frente_c as publisher

SHA = 'a' * 40
URL = 'git@github.com:' + publisher.REPOSITORY + '.git'


def fake_git(push_url=URL):
    def command(*args):
        if args == ('rev-parse', 'HEAD'): return SHA
        if args == ('branch', '--show-current'): return publisher.BRANCH
        if args[0] in ('status', 'diff'): return ''
        if args == ('rev-parse', 'entrega-programa-2026-11-27^{commit}'): return publisher.FROZEN
        if args == ('remote', 'get-url', 'origin'): return URL
        if args == ('remote', 'get-url', '--push', '--all', 'origin'): return push_url
        if args[0] == 'ls-remote': return SHA + '\trefs/heads/' + publisher.BRANCH
        raise AssertionError(args)
    return command


class FakeGitHub:
    def __init__(self, draft): self.draft = draft; self.comments = []; self.updates = []
    def get_project(self): return {'id': 'project', 'url': publisher.PROJECT, 'closed': False}
    def get_fields(self): return [{'id': 'status', 'name': 'Status', 'options': [{'name': 'Done', 'id': 'done'}]}]
    def get_items(self): return [{'id': str(n), 'status': 'Done', 'content': {'url': 'issue/' + str(n)}} for n, _ in publisher.TASKS]
    def set_option(self, *args): self.updates.append(args)
    def gh(self, *args, **kwargs):
        if args[:2] == ('issue', 'view'):
            n = int(args[2]); task = 'DOC-R1' if n == 37 else dict(publisher.TASKS)[n]
            return {'number': n, 'title': '[' + task + '] trabalho', 'url': 'issue/' + str(n), 'body': ''}
        if args[:2] == ('pr', 'list'): return [{'number': 99, 'url': 'pr/99', 'isDraft': self.draft}]
        if args[0] == 'api': return ''
        if args[:2] == ('issue', 'comment'): self.comments.append(args); return 'comment'
        raise AssertionError(args)


class PublicationBoundaryTests(unittest.TestCase):
    def test_historical_sources_are_bound_in_the_qa(self):
        qa = json.loads((publisher.EVIDENCE / 'validacao.json').read_text())
        history = json.loads((publisher.ROOT / 'docs/frente-c/gerado/proveniencia.json').read_text())
        for record in history['sources'].values():
            self.assertEqual(qa['sources_sha256'].get(record['path']), record['sha256'], record['path'])
        self.assertIn('docs/frente-c/PROMPTS_COMPLEMENTARES.md', qa['sources_sha256'])

    def test_authorized_single_push_destination_is_accepted(self):
        with patch.object(publisher, 'git', fake_git()):
            publisher.check_local(SHA)

    def test_different_push_destination_is_rejected(self):
        with patch.object(publisher, 'git', fake_git('git@github.com:example/other.git')):
            with self.assertRaisesRegex(ValueError, 'destino|push'):
                publisher.check_local(SHA)

    def test_multiple_push_destinations_are_rejected(self):
        with patch.object(publisher, 'git', fake_git(URL + '\n' + URL)):
            with self.assertRaisesRegex(ValueError, 'destino|push'):
                publisher.check_local(SHA)

    def reject_changed_source(self, filename):
        # Fixture apenas de hashes: nenhum PDF real, Git remoto ou programa é executado.
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory); evidence = root / 'evidence'; evidence.mkdir()
            source = root / filename; source.parent.mkdir(parents=True, exist_ok=True)
            source.write_text('original')
            digest = lambda data: hashlib.sha256(data).hexdigest()
            documents = {}
            for name,path in [('tecnico','tecnico/relatorio-tecnico.pdf'),('ia','ia/relatorio-ia.pdf'),
                              ('slides','slides/apresentacao.pdf'),('exemplo','exemplo/amostra-editorial.pdf'),
                              ('capa','folha-de-rosto.pdf')]:
                target = root/'relatorios'/path; target.parent.mkdir(parents=True,exist_ok=True); target.write_bytes(b'pdf')
                documents[name]={'pages':19,'layout_errors':[],'sha256':digest(b'pdf')}
            data={'frozen_program':publisher.FROZEN,'submission_approved':False,'human_review':'pending',
                  'sources_sha256':{filename:digest(b'original')},'documents':documents}
            (evidence/'validacao.json').write_text(json.dumps(data))
            source.write_text('alterada depois da QA')
            with patch.object(publisher, 'ROOT', root), patch.object(publisher, 'EVIDENCE', evidence), \
                    patch.object(publisher, 'git', fake_git()):
                with self.assertRaisesRegex(ValueError, 'Fonte alterada'):
                    publisher.check_local(SHA)

    def test_bibliographic_proposal_changed_after_qa_is_rejected(self):
        self.reject_changed_source('relatorios/compartilhado/propostas-a.bib')

    def test_diagram_source_changed_after_qa_is_rejected(self):
        self.reject_changed_source('relatorios/tecnico/figuras/a-camadas.dot')

    def test_makefile_changed_after_qa_is_rejected(self):
        self.reject_changed_source('relatorios/Makefile')

    def run_publication(self, api, directory):
        with patch.object(publisher, 'check_local', return_value={'pages':19,'technical_pages':52,'slides_pages':17}), \
                patch.object(publisher, 'GitHub', return_value=api), \
                patch.object(publisher, 'git', fake_git()), \
                patch.object(publisher.subprocess, 'run') as push:
            result = publisher.publish(SHA, directory)
            args = push.call_args.args[0]
            self.assertEqual(args, ['git', 'push', '--no-follow-tags', 'origin', SHA + ':refs/heads/' + publisher.BRANCH])
            return result

    def test_existing_ready_pr_is_rejected_before_comments_or_status_updates(self):
        api = FakeGitHub(False)
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaisesRegex(ValueError, 'draft|rascunho'):
                self.run_publication(api, Path(directory))
        self.assertFalse(api.comments)
        self.assertFalse(api.updates)

    def test_existing_draft_pr_is_reused_for_exact_five_tasks(self):
        api = FakeGitHub(True)
        with tempfile.TemporaryDirectory() as directory:
            result = self.run_publication(api, Path(directory))
        self.assertEqual(result['pr'], 'pr/99')
        self.assertEqual([c[2] for c in api.comments], ['31', '32', '33', '35', '36', '37'])
        self.assertEqual(len(api.updates), 5)


if __name__ == '__main__': unittest.main(verbosity=2)
