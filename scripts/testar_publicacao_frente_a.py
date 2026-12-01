#!/usr/bin/env python3
"""Regressões do destino de publicação e da reutilização de PR; nenhuma rede."""
import tempfile
import hashlib
import json
from pathlib import Path
import unittest
from unittest.mock import patch

import publicar_frente_a as publisher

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
            n = int(args[2]); task = dict(publisher.TASKS)[n]
            return {'number': n, 'title': '[' + task + '] trabalho', 'url': 'issue/' + str(n), 'body': ''}
        if args[:2] == ('pr', 'list'): return [{'number': 99, 'url': 'pr/99', 'isDraft': self.draft}]
        if args[0] == 'api': return ''
        if args[:2] == ('issue', 'comment'): self.comments.append(args); return 'comment'
        raise AssertionError(args)


class PublicationBoundaryTests(unittest.TestCase):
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
            checker = root / 'scripts/verificar_relatorio_tecnico.py'
            checker.parent.mkdir(exist_ok=True); checker.write_bytes(b'gate')
            pdfs = {}
            for name, path in [('tecnico','tecnico/relatorio-tecnico.pdf'), ('exemplo','exemplo/amostra-editorial.pdf')]:
                p = root / 'relatorios' / path; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(b'pdf')
                pdfs[name] = {'pages':52, 'layout_errors':[], 'sha256':digest(b'pdf')}
            data = {'frozen_commit':publisher.FROZEN, 'authors_identified':6, 'figures':12,
                    'compiled_source_sha256':{}, 'reproduction_source_sha256':{filename:digest(b'original')},
                    'verification_script_sha256':digest(b'gate'), 'pdfs':pdfs}
            (evidence / 'validacao.json').write_text(json.dumps(data))
            source.write_text('alterada depois da QA')
            with patch.object(publisher, 'ROOT', root), patch.object(publisher, 'EVIDENCE', evidence), \
                    patch.object(publisher, 'git', fake_git()):
                with self.assertRaisesRegex(ValueError, 'reprodução'):
                    publisher.check_local(SHA)

    def test_bibliographic_proposal_changed_after_qa_is_rejected(self):
        self.reject_changed_source('relatorios/compartilhado/propostas-a.bib')

    def test_diagram_source_changed_after_qa_is_rejected(self):
        self.reject_changed_source('relatorios/tecnico/figuras/a-camadas.dot')

    def test_makefile_changed_after_qa_is_rejected(self):
        self.reject_changed_source('relatorios/Makefile')

    def run_publication(self, api, directory):
        with patch.object(publisher, 'check_local', return_value={'pages': 34}), \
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
        self.assertEqual([c[2] for c in api.comments], ['24', '25', '26', '27', '34'])
        self.assertEqual(len(api.updates), 5)


if __name__ == '__main__': unittest.main(verbosity=2)
