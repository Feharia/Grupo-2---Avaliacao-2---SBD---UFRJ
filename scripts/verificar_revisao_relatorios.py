#!/usr/bin/env python3
"""Confira evidências suplementares e tabelas, sem executar novamente o motor."""
import csv
import hashlib
import json
from pathlib import Path
import re
import statistics
import subprocess
from preparar_candidato_hash import current_implementation

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT/'evidencias/REVISAO_RELATORIOS/2026-11-29-correcao'
OFFICIAL = ROOT/'evidencias/CONGELAMENTO/2026-11-27-entrega'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def rows(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream))

def verify(records=None):
    measured = rows(EVIDENCE/'sensibilidade/resultados.csv') if records is None else records
    manifest = json.loads((EVIDENCE/'sensibilidade/manifesto.json').read_text())
    executed=ROOT/'evidencias/REVISAO_RELATORIOS/2026-11-29-hash-integracao/medir-sensibilidade-executado.py'
    for line in (EVIDENCE/'sensibilidade/artefatos.sha256').read_text().splitlines():
        expected_hash, name = line.split('  ',1)
        path=executed if name=='scripts/medir_sensibilidade_relatorios.py' else ROOT/name
        assert sha(path)==expected_hash, ('Artefato mudou após registro',name)
    assert sha(ROOT/'scripts/sensibilidade_relatorios.cpp')==manifest['driver_sha256']
    assert sha(executed)==manifest['runner_sha256']
    assert sha(OFFICIAL/'entradas-oficiais.tar.gz')==manifest['official_inputs_sha256']
    assert sha(OFFICIAL/'full/resultados.csv')==manifest['official_results_sha256']
    implementation=current_implementation()
    expected = set()
    paths = ('aluno_bt_dre:primary_btree','aluno_h_dre:primary_hash')
    join = 'aluno_heap_sem_indices:scan x inscricao_heap_sem_indices:scan'
    fields = ('politica','operacao','variante','m','chunk','rep')
    for policy in ('LRU','MRU'):
        for rep in ('1','2','3'):
            for chunk in ('16','26'):
                expected.add((policy,'j_mestre_detalhe',join,'32',chunk,rep))
            for budget in ('2','4','8'):
                for path in paths:
                    expected.add((policy,'sel_pt_dre',path,budget,'',rep))
    actual = [tuple(r[k] for k in fields) for r in measured]
    assert len(actual)==len(set(actual))==48 and set(actual)==expected, 'Cobertura/duplicação dos ensaios'
    reference = {tuple(r[k] for k in ('politica','operacao','variante','algoritmo','rep')):r
                 for r in rows(OFFICIAL/'full/resultados.csv') if r['status']=='ok'}
    groups = {}
    controls = 0
    for row in measured:
        key = tuple(row[k] for k in ('politica','operacao','variante','algoritmo','rep'))
        ref = reference[key]
        assert row['status']=='ok' and all(row[k]==ref[k] for k in ('linhas','checksum'))
        assert row['gravacoes']=='0' and row['flush_writes']=='0'
        if row['chunk']=='16' or (row['operacao']=='sel_pt_dre' and row['m']=='2'):
            assert row['leituras']==ref['leituras'] and row['gravacoes']==ref['gravacoes']
            controls += 1
        if row['chunk']:
            c = int(row['chunk'])
            directory = (c * 31 * 24 + 4095)//4096
            assert int(row['dir_frames'])==directory
            assert int(row['frames_used'])==c+directory+1<=32
        groups.setdefault(tuple(row[k] for k in fields[:-1]),[]).append(row)
    assert controls==18
    text = (ROOT/'relatorios/tecnico/secoes/b-sensibilidade.tex').read_text()
    median = lambda pol,op,path,m,c: int(statistics.median(int(r['leituras']) for r in groups[(pol,op,path,m,c)]))
    numeric_text = re.sub(r'\\num\{(\d+)\}', r'\1', text)
    for chunk in ('16','26'):
        d = (int(chunk)*31*24+4095)//4096
        used = int(chunk)+d+1
        line = f'{chunk} & {d} & {used} & {32-used} & '+str(median('LRU','j_mestre_detalhe',join,'32',chunk))+' & '+str(median('MRU','j_mestre_detalhe',join,'32',chunk))
        assert line in numeric_text, ('Tabela BNL não corresponde aos CSVs',line)
    for m in ('2','4','8'):
        numbers = [median(p,'sel_pt_dre',path,m,'') for p in ('LRU','MRU') for path in paths]
        assert m+' & '+' & '.join(map(str,numbers)) in numeric_text, 'Tabela M não corresponde aos CSVs'
    analytical = subprocess.check_output(['python3','-B',ROOT/'evidencias/REVISAO_RELATORIOS/2026-11-29/contagem_hash.py'],cwd=ROOT)
    assert analytical==(ROOT/'evidencias/REVISAO_RELATORIOS/2026-11-29/contagem-analitica.json').read_bytes()
    for row in json.loads(analytical)['hash_distributions']:
        now, other = row['current_function'], row['integer_modulo']
        for metric in ('overflow_pages','empty_buckets','max_chain_pages_including_primary'):
            assert f"${now[metric]}\\to{other[metric]}$" in text
    return {'supplemental_rows':48,'groups':16,'io_controls':controls,
            'row_checksum_matches_official':48,'tables_reconciled':3,
            'hash_model_reproduced':True,'documented_implementation':implementation,
            'new_motor_execution_by_this_verifier':False}

if __name__=='__main__':
    print(json.dumps(verify(),ensure_ascii=False,indent=2))
