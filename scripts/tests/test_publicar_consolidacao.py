"""Fluxos de publicação simulados: sem GitHub, Git real ou mudança de branch."""
import importlib.util
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location('publisher', Path(__file__).parents[1]/'publicar_consolidacao.py')
P = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(P)
HEAD, OLD, MERGED = 'a'*40, 'b'*40, 'c'*40


class PublicationTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='cbd-publicador-test-')
        self.addCleanup(self.temp.cleanup)
        self.output = Path(self.temp.name)
        self.calls = []
        self.pr = dict(number=42,state='OPEN',url='https://example.invalid/pr/42',
                       headRefOid=OLD,baseRefName='main',mergeCommit=None)
        self.delete_branch = False
        self.ci_failed = False
        self.remote_tag = None
        self.local_tag = None
        self.tag_after_merge = False

    def gh(self, *args):
        if args[:2] == ('pr','list'):
            return [dict(number=42,state=self.pr['state'])]
        if args[:2] == ('pr','view'):
            return dict(self.pr)
        if args[0] == 'api':
            return dict(allow_merge_commit=True,delete_branch_on_merge=self.delete_branch)
        raise AssertionError(args)

    def git(self, *args, **kwargs):
        self.calls.append(('git',args))
        if args[0] == 'rev-parse' and args[1].endswith('^{tree}'):
            return 'same-tree'
        if args[0] == 'ls-remote':
            target = self.remote_tag or (MERGED if self.tag_after_merge and self.pr['state']=='MERGED' else None)
            return target+'\trefs/tags/'+P.TAG+'^{}' if target else ''
        if args[0] == 'rev-parse' and args[1] == P.OLD_TAG+'^{commit}':
            return P.BASE
        return ''

    def run_command(self, args, **kwargs):
        self.calls.append(('run',tuple(args)))
        if args[:3] == ['git','rev-parse','--verify']:
            return SimpleNamespace(returncode=0 if self.local_tag else 1,
                                   stdout=(self.local_tag or '')+'\n',stderr='')
        if args[:2] == ['git','push'] and 'refs/heads/' in args[-1]:
            self.pr['headRefOid'] = HEAD
        if args[:3] == ['gh','pr','merge']:
            # CI deve estar preservado antes da mutação remota.
            assert (self.output/'ci-branch.json').is_file()
            self.pr.update(state='MERGED',mergeCommit={'oid':MERGED})
        return SimpleNamespace(returncode=0,stdout='',stderr='')

    def wait_ci(self, *args):
        self.calls.append(('ci',args))
        if self.ci_failed:
            raise ValueError('CI não aprovado')
        return dict(status='completed',conclusion='success',headSha=args[-1])

    def execute(self):
        with patch.object(P,'gh',self.gh),patch.object(P,'git',self.git), \
             patch.object(P.subprocess,'run',self.run_command),patch.object(P,'wait_ci',self.wait_ci), \
             patch.object(P,'check_tree',lambda *args: None):
            return P.publish(HEAD,{'commit_programa':HEAD},{'program_files_sha256':{}},self.output)

    def did(self, prefix):
        return [call for call in self.calls if call[0]=='run' and call[1][:len(prefix)]==prefix]

    def merged_state(self):
        self.pr.update(state='MERGED',headRefOid=HEAD,mergeCommit={'oid':MERGED})

    def test_open_pr_refreshes_head_after_push(self):
        self.execute()
        self.assertEqual(len(self.did(('gh','pr','merge'))),1)
        self.assertTrue((self.output/'ci-branch.json').is_file())
        self.assertTrue((self.output/'resultado.json').is_file())

    def test_resume_merged_tagged_does_not_repeat_merge_push_or_tag(self):
        self.merged_state(); self.remote_tag = self.local_tag = MERGED
        result = self.execute()
        self.assertEqual(result['mergeSha'],MERGED)
        self.assertFalse(self.did(('gh','pr','merge')))
        self.assertFalse(self.did(('git','push')))
        self.assertFalse(any(c[0]=='git' and c[1][0]=='tag' for c in self.calls))
        self.assertTrue((self.output/'ci-branch.json').is_file())

    def test_ci_failure_prevents_merge_and_tag(self):
        self.ci_failed = True
        with self.assertRaisesRegex(ValueError,'CI não aprovado'):
            self.execute()
        self.assertFalse(self.did(('gh','pr','merge')))
        self.assertFalse(any(c[0]=='git' and c[1][0]=='tag' for c in self.calls))

    def test_repository_auto_delete_prevents_merge(self):
        self.delete_branch = True
        with self.assertRaisesRegex(ValueError,'excluir branches'):
            self.execute()
        self.assertFalse(self.did(('gh','pr','merge')))

    def test_existing_final_tag_prevents_new_merge(self):
        self.remote_tag = OLD
        with self.assertRaisesRegex(ValueError,'já existe antes do merge'):
            self.execute()
        self.assertFalse(self.did(('git','push')))
        self.assertFalse(self.did(('gh','pr','merge')))

    def test_divergent_local_tag_is_rejected_even_if_remote_is_correct(self):
        self.merged_state(); self.remote_tag = MERGED; self.local_tag = OLD
        with self.assertRaisesRegex(ValueError,'Tag local já aponta'):
            self.execute()
        self.assertFalse(self.did(('git','push')))


if __name__ == '__main__':
    unittest.main()
