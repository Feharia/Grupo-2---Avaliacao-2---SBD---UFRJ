#!/usr/bin/env python3
"""Gere tabelas da revisão a partir de fontes preservadas; não execute o motor."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import statistics
import subprocess

from inventariar_frente_c import latex

ROOT = Path(__file__).resolve().parents[1]
PREFIX = ROOT/'PrototipoIA/Implementacao'


def generate(out):
    out.mkdir(parents=True, exist_ok=False)
    source = ROOT/'evidencias/HASH-INTEIROS/2026-11-29/validacao/full/resultados.csv'
    with source.open() as stream:
        rows = list(csv.DictReader(stream))
    measured = [r for r in rows if r['status'] == 'ok']
    assert len(measured) == 1004
    assert all(int(r['leituras']) == int(r['leituras_seq'])+int(r['leituras_aleat']) and
               int(r['gravacoes']) == int(r['gravacoes_seq'])+int(r['gravacoes_aleat'])
               for r in measured)
    selected = [r for r in measured if r['politica'] == 'LRU' and
                r['operacao'] == 'j_mestre_detalhe' and
                r['variante'] == 'aluno_heap_sem_indices:scan x inscricao_heap_sem_indices:scan']
    lines = [r'\begin{table}[htbp]\centering',
             r'\caption{Aluno--Inscrição em Heap, candidato, LRU/M=32: medianas de três repetições. Seq./aleat. classificam transferências lógicas.}',
             r'\label{r:sequencial}', r'\begin{tabular}{@{}lrrrr@{}}\toprule',
             r'Algoritmo & $R_{seq}$ & $R_{aleat}$ & $W_{seq}$ & $W_{aleat}$ \\ \midrule']
    medians = {}
    for algorithm, name in [('bnl', 'BNL'), ('sort_merge', 'Sort-Merge'), ('hash', 'Partition-Hash')]:
        group = [r for r in selected if r['algoritmo'] == algorithm]
        assert sorted(int(r['rep']) for r in group) == [1, 2, 3]
        values = [int(statistics.median(int(r[k]) for r in group)) for k in
                  ('leituras_seq', 'leituras_aleat', 'gravacoes_seq', 'gravacoes_aleat')]
        medians[algorithm] = values
        lines.append(name+' & '+' & '.join(r'\num{'+str(v)+'}' for v in values)+r' \\')
    lines += [r'\bottomrule\end{tabular}\end{table}']
    (out/'sequencial.tex').write_text('\n'.join(lines)+'\n')
    inventory = ROOT/'docs/frente-a/gerado/inventario.json'
    schema = next(s for s in json.loads(inventory.read_text())['schemas'] if s['table'] == 'aluno')
    assert schema['max_record_bytes'] == 127
    layout = []
    for size in (2048, 4096, 8192):
        bfr = (size-24)//(schema['max_record_bytes']+4)
        layout.append([size//1024, bfr, (size-24)//8, (20000+bfr-1)//bfr])
    assert layout == [[2, 15, 253, 1334], [4, 31, 509, 646], [8, 62, 1021, 323]]
    lines = [r'\begin{table}[htbp]\centering',
             r'\caption{Projeção analítica de layout; não são execuções com outros blocos.}',
             r'\label{r:blocagem}', r'\begin{tabular}{@{}rrrr@{}}\toprule',
             r'Bloco (KiB) & Alunos/página & Chaves/nó interno & Páginas Heap \\ \midrule']
    lines += [' & '.join(r'\num{'+str(v)+'}' for v in row)+r' \\' for row in layout]
    lines += [r'\bottomrule\end{tabular}\end{table}']
    (out/'blocagem.tex').write_text('\n'.join(lines)+'\n')
    catalog = ROOT/'docs/revisao-final/catalogo-achados.json'
    records = json.loads(catalog.read_text())['records']
    assert len({x['id'] for x in records}) == len(records)
    lines = [r'\begingroup\small\setlength{\tabcolsep}{3pt}',
             r'\begin{longtable}{@{}p{.10\linewidth}p{.25\linewidth}p{.24\linewidth}p{.33\linewidth}@{}}',
             r'\caption{Achados reconciliados. Aliases, natureza e limites constam no catálogo JSON; linhas não são uma contagem de defeitos distintos.}\label{c:catalogo}\\',
             r'\toprule ID & Achado e situação & Mudança & Teste e evidência \\ \midrule\endfirsthead',
             r'\toprule ID & Achado e situação & Mudança & Teste e evidência \\ \midrule\endhead',
             r'\bottomrule\endlastfoot']
    for record in records:
        assert (PREFIX/record['source']).is_file()
        for revision in record['changes'].split('; '):
            if not revision.startswith('hash-'):
                subprocess.check_output(['git', 'rev-parse', '--verify', revision+'^{commit}'], cwd=ROOT)
        test_text = latex(record['test']) if ' ' in record['test'] else r'\path{'+record['test']+'}'
        lines.append(latex(record['id'])+' & '+latex(record['description'])+r'\par '+latex(record['status'])+
                     ' & '+r'\par '.join(r'\path{'+revision+'}' for revision in record['changes'].split('; '))+r'\par '+latex(record['aliases'])+
                     ' & '+test_text+r'\par '+latex(record['evidence'])+r' \\[.4em]')
    lines += [r'\end{longtable}\endgroup']
    (out/'catalogo.tex').write_text('\n'.join(lines)+'\n')
    provenance = {'new_motor_execution': False, 'rows_reconciled': len(measured),
                  'sequential_medians': medians, 'analytical_layout': layout, 'catalog_entries': len(records),
                  'source_sha256': {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                                    for p in (source, inventory, catalog, Path(__file__))}}
    (out/'proveniencia.json').write_text(json.dumps(provenance, ensure_ascii=False, indent=2)+'\n')
    return provenance


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--saida', required=True, type=Path)
    print(json.dumps(generate(parser.parse_args().saida), ensure_ascii=False, indent=2))
