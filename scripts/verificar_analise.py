#!/usr/bin/env python3
"""Confere resultados agregados com medianas SQL independentes do gerador."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import subprocess

REPO = Path(__file__).resolve().parents[1]


def read(path):
    with path.open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('saida', type=Path)
    ap.add_argument('--fonte', type=Path, default=REPO / 'evidencias/CONGELAMENTO/2026-11-27-entrega/full')
    a = ap.parse_args()
    out, src = a.saida.resolve(), a.fonte.resolve()
    provenance = json.loads((out / 'proveniencia.json').read_text())
    assert all(hashlib.sha256((src / n).read_bytes()).hexdigest() == h for n, h in provenance['input_sha256'].items())
    assert hashlib.sha256((REPO / 'scripts/analisar_experimentos.py').read_bytes()).hexdigest() == provenance['script_sha256']
    rows = [r for r in read(src / 'resultados.csv') if r['status'] == 'ok']
    db = sqlite3.connect(':memory:')
    db.execute('CREATE TABLE r(policy,op,variant,algorithm,rep INTEGER,reads INTEGER,writes INTEGER,checksum,nrows INTEGER)')
    db.executemany('INSERT INTO r VALUES (?,?,?,?,?,?,?,?,?)',
        [(r['politica'], r['operacao'], r['variante'], r['algoritmo'], int(r['rep']), int(r['leituras']), int(r['gravacoes']), r['checksum'], int(r['linhas'])) for r in rows])
    medians = db.execute('''WITH ranked AS (
        SELECT *, reads+writes AS total,
        row_number() OVER (PARTITION BY policy,op,variant,algorithm ORDER BY reads+writes) AS rn,
        count(*) OVER (PARTITION BY policy,op,variant,algorithm) AS n FROM r)
        SELECT policy,op,variant,algorithm,avg(total),max(n) FROM ranked
        WHERE rn IN ((n+1)/2,(n+2)/2) GROUP BY policy,op,variant,algorithm''').fetchall()
    exported = {tuple(r[k] for k in ('politica', 'operacao', 'variante', 'algoritmo')): r
                for r in read(out / 'tabelas/resumo_168_combinacoes.csv')}
    assert len(rows) == 697 and len(medians) == len(exported) == 168
    for *k, value, n in medians:
        e = exported[tuple(k)]
        assert float(e['total_mediana']) == value and int(e['n']) == n, k
    db.execute('''CREATE VIEW pairs AS SELECT l.op,l.variant,l.algorithm,l.rep,
        l.reads+l.writes AS base, (m.reads+m.writes)-(l.reads+l.writes) AS delta,
        l.checksum=m.checksum AND l.nrows=m.nrows AS same_output
        FROM r l JOIN r m ON l.op=m.op AND l.variant=m.variant AND l.algorithm=m.algorithm AND l.rep=m.rep
        WHERE l.policy='LRU' AND m.policy='MRU' ''')
    count, equal = db.execute('SELECT count(*),sum(same_output) FROM pairs').fetchone()
    assert count == equal == 297
    def median_sql(column):
        return {tuple(r[:3]): (r[3], r[4]) for r in db.execute(f'''WITH ranked AS (
          SELECT *, row_number() OVER (PARTITION BY op,variant,algorithm ORDER BY {column}) rn,
          count(*) OVER (PARTITION BY op,variant,algorithm) n FROM pairs)
          SELECT op,variant,algorithm,avg({column}),max(n) FROM ranked WHERE rn IN ((n+1)/2,(n+2)/2)
          GROUP BY op,variant,algorithm''')}
    delta, base = median_sql('delta'), median_sql('base')
    policies = read(out / 'tabelas/politicas_resumo_pareado.csv')
    assert len(policies) == len(delta) == 84
    for e in policies:
        k = tuple(e[c] for c in ('operacao', 'variante', 'algoritmo'))
        assert float(e['delta_mediana_pareada']) == delta[k][0]
        assert int(e['n_pares']) == delta[k][1]
        assert abs(float(e['delta_pct_sobre_lru']) - 100 * delta[k][0] / base[k][0]) < 1e-10
    for e in read(out / 'tabelas/ocupacao_sem_duplicar_politicas.csv'):
        for phase in ('antes', 'depois'):
            assert int(e['usados_' + phase]) + int(e['livres_reservados_' + phase]) == int(e['total_arquivo_' + phase])
    for entry in provenance['figures']:
        for ext in ('png', 'svg', 'pdf'):
            p = out / 'figuras' / (entry['id'] + '.' + ext)
            assert p.is_file() and p.stat().st_size > 5000, str(p)
    info = subprocess.check_output(['pdfinfo', str(out / 'graficos.pdf')], text=True)
    assert int(re.search(r'^Pages:\s+(\d+)', info, re.M)[1]) == 12
    print('Validação: 168 medianas e 84 deltas pareados conferidos via SQL; 297 pares com saída igual; 12 figuras/36 arquivos + PDF de 12 páginas; hashes válidos.')


if __name__ == '__main__':
    main()
