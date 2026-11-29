#!/usr/bin/env python3
"""Aritmética das equações documentadas e preservação da saída existente."""
import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]

class ModelDocumentationTests(unittest.TestCase):
    def module(self):
        source = ROOT/'scripts/preparar_frente_b.py'
        self.assertTrue(source.exists(), 'gerador da Frente B ainda não implementado')
        spec=importlib.util.spec_from_file_location('frente_b',source)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        return module

    def test_bnl_accounts_for_page_chunks_and_directory_capacity(self):
        m=self.module()
        self.assertEqual(m.join_cost('bnl',{'b_ext':646,'b_int':1695,'chunk':16,'dir_frames':3},20000),70141)
        # Dez blocos caberiam em um chunk, mas 2.000 views exigem 12 rodadas de 170.
        self.assertEqual(m.join_cost('bnl',{'b_ext':10,'b_int':20,'chunk':10,'dir_frames':1},2000),250)

    def test_sort_cost_distinguishes_organized_and_dense_blocks(self):
        m=self.module()
        p={'b_ext':100,'b_int':200,'d_ext':80,'d_int':160,'ordena_ext':'sim','ordena_int':'sim','passes_ext':0,'passes_int':1}
        self.assertEqual(m.join_cost('sort_merge',p,0),1100)
        p['ordena_ext']='nao';p['ordena_int']='nao'
        self.assertEqual(m.join_cost('sort_merge',p,0),300)

    def test_hash_model_counts_levels_headers_and_reused_partition(self):
        m=self.module()
        p={'m':10,'b_ext':100,'b_int':200,'d_ext':80,'d_int':160,'particoes':9,'niveis':2,'pre_ext':'nao','pre_int':'nao'}
        self.assertEqual(m.join_cost('hash',p,0),1584)
        p['pre_int']='sim'
        self.assertEqual(m.join_cost('hash',p,0),1264)
        p['particoes']=1
        self.assertEqual(m.join_cost('hash',p,0),300)

    def test_selection_units_and_clustering_hash_model(self):
        m=self.module()
        self.assertEqual(m.select_cost('scan',False,1000,1000,20000,646,0,0,1),323000)
        self.assertEqual(m.select_cost('primary_btree',False,1000,1000,20000,952,3,20000,1),3000)
        self.assertEqual(m.select_cost('secondary_btree',True,1,9976,20000,646,2,571,1),9978)
        self.assertAlmostEqual(m.select_cost('clustering_btree',True,1,9967,20000,791,2,200,791/211,True),375.8815165876777)

    def test_serialized_table_preserves_half_block_median(self):
        m=self.module()
        encoded=m.num(323072.5)
        decoded=float(encoded.split('{',1)[1].rstrip('}'))
        self.assertEqual(decoded,323072.5)

    def test_existing_output_is_never_overwritten(self):
        m=self.module()
        with tempfile.TemporaryDirectory() as folder:
            out=Path(folder);sentinel=out/'original';sentinel.write_text('preservar')
            with self.assertRaises(FileExistsError):m.generate(out)
            self.assertEqual(sentinel.read_text(),'preservar')

if __name__=='__main__':unittest.main(verbosity=2)
