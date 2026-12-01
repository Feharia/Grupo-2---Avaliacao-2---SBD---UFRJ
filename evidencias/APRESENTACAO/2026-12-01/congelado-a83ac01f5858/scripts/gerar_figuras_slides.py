#!/usr/bin/env python3
"""Selecione medianas já validadas para gráficos legíveis em projeção."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import subprocess

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'analise/entrega-2026-11-27/final-b/tabelas/custos-completos.csv'

def generate(output):
    output.mkdir(parents=True,exist_ok=False)
    rows=list(csv.DictReader(SOURCE.open()))
    def value(operation,external,internal,algorithm,variant=None):
        selected=[r for r in rows if r['politica']=='LRU' and r['operacao']==operation
                  and r['algoritmo']==algorithm
                  and ((variant and r['variante']==variant) or
                       (not variant and r['externa']==external and (not internal or r['interna']==internal)))]
        assert len(selected)==1,(operation,external,algorithm,len(selected))
        return float(selected[0]['total_mediana'])
    joins=[]
    for i,(external,internal) in enumerate([('aluno_heap_sem_indices','inscricao_heap_sem_indices'),
                                          ('aluno_bt_dre','inscricao_bt_dre'),('aluno_h_dre','inscricao_h_dre')],1):
        access='scan' if 'sem_indices' in external else ('primary_btree' if '_bt_' in external else 'primary_hash')
        variant=external+':'+access+' x '+internal+':'+access
        joins.append([i,*[value('j_mestre_detalhe',external,internal,a,variant) for a in ('bnl','sort_merge','hash')]])
    ranges=[]
    for i,operation in enumerate(('sel_rg_cr_baixa','sel_rg_cr_alta'),1):
        ranges.append([i,value(operation,'aluno_heap_sem_indices',None,''),
                       value(operation,'aluno_heap',None,'','aluno_heap:secondary_btree')])
    for name,data in [('juncao',joins),('faixa',ranges)]:
        (output/(name+'.tsv')).write_text('\n'.join('\t'.join(format(v,'.15g') for v in row) for row in data)+'\n')
    header='''set encoding utf8
set terminal pdfcairo enhanced color size 5.3in,1.85in font "Latin Modern Sans,13"
set lmargin 11
set rmargin 1
set tmargin 2
set bmargin 3
set key outside top center horizontal font ",11"
set logscale x
set grid xtics lc rgb "#dddddd"
set border 1
set tics nomirror
set xlabel "Transferências (blocos/op.)" font ",12" offset 0,0.5
'''
    plots={
      'juncao': '''set output "juncao.pdf"
set xrange [1000:200000]
set yrange [0.5:3.5]
set ytics ("Heap/Heap" 1, "B+/B+" 2, "Hash/Hash" 3)
set xtics ("1000" 1000, "10000" 10000, "100000" 100000)
plot "juncao.tsv" using 2:($1-0.15) with points pt 7 ps 1.15 lc rgb "#21618c" title "BNL", \\
     "juncao.tsv" using 3:1 with points pt 5 ps 1.15 lc rgb "#c05a11" title "Sort-Merge", \\
     "juncao.tsv" using 4:($1+0.15) with points pt 9 ps 1.15 lc rgb "#247a52" title "Partition-Hash"
''',
      'faixa': '''set output "faixa.pdf"
set xrange [100:20000]
set yrange [0.5:2.5]
set ytics ("Baixa (1%%)" 1, "Alta (50%%)" 2)
set xtics ("200" 200, "1000" 1000, "10000" 10000)
plot "faixa.tsv" using 2:($1-0.08) with points pt 7 ps 1.25 lc rgb "#21618c" title "Scan", \\
     "faixa.tsv" using 3:($1+0.08) with points pt 5 ps 1.25 lc rgb "#c05a11" title "B+ secundária"
'''}
    for name,body in plots.items():
        (output/(name+'.gp')).write_text(header+body)
        subprocess.run(['gnuplot',name+'.gp'],cwd=output,check=True)
    metadata={'source':str(SOURCE.relative_to(ROOT)),'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
              'policy':'LRU','statistic':'mediana','metric':'leituras+gravacoes antes do flush final',
              'join_rows':joins,'range_rows':ranges,'new_motor_execution':False}
    (output/'proveniencia.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+'\n')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--saida',required=True,type=Path)
    generate(p.parse_args().saida.resolve())
