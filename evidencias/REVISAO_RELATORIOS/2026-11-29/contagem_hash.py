#!/usr/bin/env python3
"""Análise de distribuição das chaves oficiais; não executa o SBD.

Modelo: registros fixos, sem remoções, páginas preenchidas até a capacidade.
Buckets vazios continuam ocupando sua página primária, como no HashFile.
Não prevê E/S de consultas, tempo ou comportamento de um executável modificado.
"""
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path
import tarfile

ROOT = Path(__file__).resolve().parents[3]
OFFICIAL = ROOT / 'evidencias/CONGELAMENTO/2026-11-27-entrega'
ARCHIVE = OFFICIAL / 'entradas-oficiais.tar.gz'

def current_hash(integer):
    # common.cpp:171–184, Key Int32 positivo, seed=0, aritmética uint64.
    mask = (1 << 64) - 1
    value = (integer & mask) ^ 0x632BE59BD9B4E019
    value = (value * 0x9E3779B97F4A7C15) & mask
    return value ^ (value >> 29)

def packing(counts, buckets, capacity, function):
    slots = [0] * buckets
    for key, repetitions in counts.items():
        slots[function(key) % buckets] += repetitions
    chains = [max(1, (n + capacity - 1) // capacity) for n in slots]
    return {'overflow_pages': sum(n - 1 for n in chains),
            'empty_buckets': sum(n == 0 for n in slots),
            'max_chain_pages_including_primary': max(chains),
            'data_pages_including_empty_buckets': sum(chains)}

def main():
    counts = {}
    with tarfile.open(ARCHIVE) as archive:
        for table, fields in [('aluno', ('dre','curso')), ('inscricao', ('dre',))]:
            with io.TextIOWrapper(archive.extractfile('dados/'+table+'.csv'),encoding='utf-8') as stream:
                rows = csv.DictReader(stream)
                for field in fields: counts[table,field] = Counter()
                for row in rows:
                    for field in fields: counts[table,field][int(row[field])] += 1
    stats = list(csv.DictReader((OFFICIAL/'full/estatisticas.csv').open()))
    results = []
    for name, table, field in [('aluno_h_dre','aluno','dre'),('inscricao_h_dre','inscricao','dre'),('aluno_h_curso','aluno','curso')]:
        row = next(r for r in stats if r['politica']=='LRU' and r['estrutura']==name+':hash')
        capacity, buckets = int(row['bfr']), int(row['buckets'])
        assert capacity == (4096-24)//(int(row['r'])+4)
        assert sum(counts[table,field].values())==int(row['n'])
        current = packing(counts[table,field],buckets,capacity,current_hash)
        assert current['overflow_pages']==int(row['overflow']), name
        assert current['max_chain_pages_including_primary']==int(row['cadeia_max']), name
        results.append({'structure':name,'records':int(row['n']),'distinct':len(counts[table,field]),
                        'buckets':buckets,'capacity':capacity,'current_function':current,
                        'integer_modulo':packing(counts[table,field],buckets,capacity,lambda key:key)})
    bnl = []
    for chunk in (16,26):
        per_page=(20000+646-1)//646
        directory_frames=(chunk*per_page*24+4095)//4096
        entries=directory_frames*4096//24
        rounds=max((646+chunk-1)//chunk,(20000+entries-1)//entries)
        bnl.append({'chunk':chunk,'directory_frames':directory_frames,'reserved_frames':chunk+1+directory_frames,
                    'full_pass_rounds':rounds,'formula_transfers_no_cache':646+rounds*1695})
    output={'input_archive_sha256':hashlib.sha256(ARCHIVE.read_bytes()).hexdigest(),
            'stats_sha256':hashlib.sha256((OFFICIAL/'full/estatisticas.csv').read_bytes()).hexdigest(),
            'method':'Contagem analítica de chaves preservadas e empacotamento de registros fixos; sem execução do motor.',
            'hash_distributions':results,'bnl_formula_only':bnl,'new_dbms_run':False}
    print(json.dumps(output,ensure_ascii=False,indent=2))

if __name__=='__main__': main()
