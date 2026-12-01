#!/usr/bin/env python3
"""Figuras de projeção a partir de resultados preservados; nenhuma execução do motor."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import statistics
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'analise/entrega-2026-11-27/final-b/tabelas/custos-completos.csv'
SENS = ROOT / 'evidencias/REVISAO_RELATORIOS/2026-11-29-correcao/sensibilidade/resultados.csv'
HASH = ROOT / 'docs/revisao-final/gerado-hash/h-dados.tsv'
HASH_META = ROOT / 'docs/revisao-final/gerado-hash/proveniencia.json'
OCC = ROOT / 'analise/entrega-2026-11-27/gerado/tabelas/ocupacao_sem_duplicar_politicas.csv'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_csv(path):
    with path.open() as handle:
        return list(csv.DictReader(handle))


def generate(output):
    output.mkdir(parents=True, exist_ok=False)
    rows, sensitivity = read_csv(SOURCE), read_csv(SENS)
    used = []

    def row(operation, variant, algorithm=''):
        selected = [r for r in rows if r['politica'] == 'LRU' and
                    r['operacao'] == operation and r['variante'] == variant and
                    r['algoritmo'] == algorithm]
        if len(selected) != 1:
            raise ValueError((operation, variant, algorithm, len(selected)))
        used.append(selected[0])
        return selected[0]

    def median(policy, operation, **filters):
        selected = [r for r in sensitivity if r['politica'] == policy and
                    r['operacao'] == operation and
                    all(r[key] == str(value) for key, value in filters.items())]
        if len(selected) != 3 or any(r['status'] != 'ok' for r in selected):
            raise ValueError((policy, operation, filters, len(selected)))
        if any(int(r['gravacoes']) != 0 for r in selected):
            raise ValueError('O gráfico de leituras presume escritas zero neste estudo.')
        return statistics.median(int(r['leituras']) for r in selected)

    def tsv(name, records):
        (output / f'{name}.tsv').write_text(''.join(
            '\t'.join(format(x, '.15g') if isinstance(x, (int, float)) else str(x)
                      for x in record) + '\n' for record in records))

    small = []
    for i, (algorithm, label) in enumerate([
            ('bnl', 'BNL'), ('sort_merge', 'Sort-Merge'), ('hash', 'Partition-Hash')], 1):
        r = row('j_pequenas', 'curso_heap_sem_indices:scan x disciplina_heap_sem_indices:scan', algorithm)
        reads, writes, total = (float(r[key]) for key in
                               ('leituras_mediana', 'gravacoes_mediana', 'total_mediana'))
        if reads + writes != total:
            raise ValueError('Não empilhar medianas cuja soma difere da mediana de R+W.')
        small.append([i, label, reads, writes, total])
    tsv('pequena', small)

    large = []
    for i, (external, internal, access) in enumerate([
            ('aluno_heap_sem_indices', 'inscricao_heap_sem_indices', 'scan'),
            ('aluno_bt_dre', 'inscricao_bt_dre', 'primary_btree'),
            ('aluno_h_dre', 'inscricao_h_dre', 'primary_hash')], 1):
        variant = f'{external}:{access} x {internal}:{access}'
        large.append([i, *[float(row('j_mestre_detalhe', variant, algorithm)['total_mediana'])
                          for algorithm in ('bnl', 'sort_merge', 'hash')]])
    tsv('juncao', large)
    ranges = []
    for i, operation in enumerate(('sel_rg_cr_baixa', 'sel_rg_cr_alta'), 1):
        ranges.append([i, *[float(row(operation, variant)['total_mediana']) for variant in
                            ('aluno_heap_sem_indices:scan', 'aluno_heap:secondary_btree')]])
    tsv('faixa', ranges)
    chunk = [[i, value, median('LRU', 'j_mestre_detalhe', algoritmo='bnl', chunk=value),
              median('MRU', 'j_mestre_detalhe', algoritmo='bnl', chunk=value)]
             for i, value in enumerate((16, 26), 1)]
    tsv('chunk', chunk)
    memory = [[m, *[median(policy, 'sel_pt_dre', externa=table, m=m)
                      for policy in ('LRU', 'MRU')
                      for table in ('aluno_bt_dre', 'aluno_h_dre')]] for m in (2, 4, 8)]
    tsv('memoria', memory)

    # A comparação de versões vem da coorte fixa 1/2/3, não das medianas adaptativas.
    with HASH.open() as handle:
        hash_rows = list(csv.DictReader(handle, delimiter='\t'))
    course = next(r for r in hash_rows if r['caso'] == 'curso 50%, Cl.Hash')
    bplus = float(row('sel_rg_curso_alta', 'aluno_bt_curso:primary_btree')['total_mediana'])
    tsv('hash', [[3, 'Hash anterior', int(course['antes'])],
                 [2, 'Hash candidato', int(course['depois'])], [1, 'B+ primária', bplus]])
    inverted = next(r for r in rows if r['politica'] == 'LRU' and
                    r['operacao'] == 'j_mestre_detalhe' and r['algoritmo'] == 'hash' and
                    'papeis trocados' in r['variante'] and r['externa'] == 'inscricao_heap_sem_indices')
    used.append(inverted)
    tsv('modelo', [[2, 'Estimado', float(inverted['estimado_transf_mediana'])],
                   [1, 'Medido', float(inverted['total_mediana'])]])
    occupancy = next(r for r in read_csv(OCC) if r['estrutura'] == 'aluno_bt_curso:btree')
    (output / 'ocupacao.json').write_text(json.dumps(occupancy, ensure_ascii=False, indent=2) + '\n')
    # Paleta fria; forma/posição também identificam as séries.
    common = '''set encoding utf8
set datafile separator "\\t"
set terminal pdfcairo enhanced color size 5.7in,2.5in font "Latin Modern Sans,16"
set border 1 lc rgb "#425868"
set tics nomirror textcolor rgb "#253B4A"
set xtics font ",14"
set ytics font ",15"
set lmargin 13
set rmargin 4
set tmargin 2
set bmargin 3.5
set key outside top center horizontal font ",14"
set grid xtics lc rgb "#DFE5EA"
'''
    plots = {}
    plots['pequena'] = '''set output "pequena.pdf"
set xrange [0:68]
set yrange [0.5:3.5]
set ytics ("BNL" 1, "Sort-Merge" 2, "Partition-Hash" 3)
set xlabel "Transferências (blocos/operação)"
plot "pequena.tsv" using (0):1:3:(0) with vectors nohead lw 17 lc rgb "#244D68" title "Leituras", \\
     "pequena.tsv" using ($4>0?$3:1/0):1:4:(0) with vectors nohead lw 17 lc rgb "#728A9B" title "Escritas", \\
     "pequena.tsv" using 5:1:(sprintf("%.0f",$5)) with labels offset char 1,0 left tc rgb "#17384E" notitle
'''
    plots['juncao'] = '''set output "juncao.pdf"
set logscale x 10
set xrange [1000:250000]
set yrange [0.5:3.5]
set ytics ("Heap/Heap" 1,"B+/B+" 2,"Hash/Hash" 3)
set xtics ("1 000" 1000,"10 000" 10000,"100 000" 100000)
set xlabel "Transferências (blocos/operação; escala log10)"
plot "juncao.tsv" using 2:($1-0.16) with points pt 7 ps 1.3 lc rgb "#244D68" title "BNL", \\
     "juncao.tsv" using 3:1 with points pt 5 ps 1.3 lc rgb "#687781" title "Sort-Merge", \\
     "juncao.tsv" using 4:($1+0.16) with points pt 9 ps 1.4 lc rgb "#237D91" title "Partition-Hash"
'''
    plots['faixa'] = '''set output "faixa.pdf"
set logscale x 10
set xrange [100:20000]
set yrange [0.5:2.5]
set ytics ("Baixa (1%%)" 1,"Alta (50%%)" 2)
set xtics ("100" 100,"1 000" 1000,"10 000" 10000)
set xlabel "Transferências (blocos/operação; escala log10)"
plot "faixa.tsv" using 2:1 with points pt 7 ps 1.3 lc rgb "#244D68" title "Scan", \\
     "faixa.tsv" using 3:1 with points pt 5 ps 1.3 lc rgb "#687781" title "B+ secundária", \\
     "faixa.tsv" using 2:1:(sprintf("%.0f",$2)) with labels offset char 0,1.2 tc rgb "#244D68" notitle, \\
     "faixa.tsv" using 3:1:(sprintf("%.0f",$3)) with labels offset char 0,-1.2 tc rgb "#526471" notitle
'''
    plots['chunk'] = '''set output "chunk.pdf"
unset key
set xrange [0:86000]
set xtics ("0" 0,"20 000" 20000,"40 000" 40000,"60 000" 60000,"80 000" 80000)
set yrange [0.5:2.5]
set ytics ("Chunk 16" 1,"Chunk 26" 2)
set xlabel "Leituras (blocos/operação; LRU)"
plot "chunk.tsv" using (0):1:3:(0) with vectors nohead lw 20 lc rgb "#244D68" notitle, \\
     "chunk.tsv" using 3:1:(sprintf("%.0f",$3)) with labels offset char 1,0 left tc rgb "#17384E" notitle
'''
    plots['memoria'] = '''set terminal pdfcairo enhanced color size 6.6in,2.5in font "Latin Modern Sans,15"
set output "memoria.pdf"
set multiplot layout 1,2 margins 0.13,0.96,0.25,0.78 spacing 0.10,0.05
set xrange [1:9]
set yrange [0:3500]
set xtics (2,4,8)
set ytics ("0" 0,"1 000" 1000,"2 000" 2000,"3 000" 3000) font ",13"
set xlabel "Reserva M (páginas)"
set ylabel "Leituras / lote" offset 0.5,0
set key at screen 0.52,0.98 center top horizontal font ",13" samplen 1.3 spacing 0.8
set label 1 "LRU" at graph 0.5,1.07 center font ",16"
plot "memoria.tsv" using 1:2 with linespoints pt 7 lw 2 ps 1 lc rgb "#244D68" title "B+", \\
     "memoria.tsv" using 1:3 with linespoints pt 5 lw 2 ps 1 lc rgb "#687781" title "Hash"
unset ylabel
unset key
set label 1 "MRU" at graph 0.5,1.07 center font ",16"
plot "memoria.tsv" using 1:4 with linespoints pt 7 lw 2 ps 1 lc rgb "#244D68" title "B+", \\
     "memoria.tsv" using 1:5 with linespoints pt 5 lw 2 ps 1 lc rgb "#687781" title "Hash"
unset multiplot
'''
    for name, maximum, xlabel in [('hash', 850, 'Transferências (blocos/operação)'),
                                  ('modelo', 19000, 'Transferências (blocos/operação)')]:
        ticks = '("Hash anterior" 3,"Hash candidato" 2,"B+ primária" 1)' if name == 'hash' else '("Estimado" 2,"Medido" 1)'
        ymax = 3.5 if name == 'hash' else 2.5
        plots[name] = f'''set output "{name}.pdf"
unset key
set xrange [0:{maximum}]
set yrange [0.5:{ymax}]
set ytics {ticks}
set xlabel "{xlabel}"
plot "{name}.tsv" using (0):1:3:(0) with vectors nohead lw 19 lc rgb "#244D68" notitle, \\
     "{name}.tsv" using 3:1:(sprintf("%.0f",$3)) with labels offset char 1,0 left tc rgb "#17384E" notitle
'''
    for name, code in plots.items():
        (output / f'{name}.gp').write_text(common + code)
        subprocess.run(['gnuplot', f'{name}.gp'], cwd=output, check=True, capture_output=True)
        subprocess.run(['pdftoppm', '-r', '110', '-singlefile', '-png', f'{name}.pdf', name],
                       cwd=output, check=True, capture_output=True)
    inputs = [SOURCE, SENS, HASH, HASH_META, OCC, Path(__file__).resolve()]
    result = {
        'destino': 'slides acadêmicos 16:9; versão preliminar completa',
        'referencia': 'd95acc612b7885e6d35839f15c227c1cd527fca0',
        'candidato': json.loads(HASH_META.read_text())['candidate'],
        'nova_execucao_motor': False,
        'fontes_sha256': {str(p.relative_to(ROOT)): digest(p) for p in inputs},
        'gnuplot': subprocess.check_output(['gnuplot', '--version'], text=True).strip(),
        'selecao': 'LRU nas comparações de organizações; LRU/MRU pareadas no estudo de memória.',
        'agregacao': 'Medianas já validadas da referência; sensibilidade = medianas de três lotes; candidato = coorte fixa 1/2/3.',
        'unidade': 'Transferências arquivo↔buffer; R+W por operação, leituras por lote de mil chaves no estudo de memória.',
        'escalas': 'Barras com origem zero; pontos log10 em junção/faixa; memória com limites comuns e três condições medidas.',
        'variabilidade': 'Recorte de medianas para apresentação; amplitudes e execuções individuais permanecem no relatório/CSV. Sem IC ou teste inferencial.',
        'linhas_memoria': 'Segmentos apenas unem as três condições medidas; não são ajuste nem previsão para M não medidos.',
        'dados_referencia_selecionados': used,
        'figuras': {name: {'pdf': f'{name}.pdf', 'dados': f'{name}.tsv', 'script': f'{name}.gp'} for name in plots},
    }
    result['artefatos_sha256'] = {p.name: digest(p) for p in sorted(output.iterdir()) if p.is_file()}
    (output / 'proveniencia.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    return result


def verify(output):
    data = json.loads((output / 'proveniencia.json').read_text())
    for name, expected in data['fontes_sha256'].items():
        if digest(ROOT / name) != expected:
            raise ValueError(f'Fonte alterada desde a geração: {name}')
    for name, expected in data['artefatos_sha256'].items():
        if digest(output / name) != expected:
            raise ValueError(f'Artefato alterado: {name}')
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--saida', type=Path)
    group.add_argument('--verificar', type=Path)
    args = parser.parse_args()
    data = generate(args.saida.resolve()) if args.saida else verify(args.verificar.resolve())
    print(json.dumps({'figuras': len(data['figuras']), 'nova_execucao_motor': False,
                      'status': 'geradas' if args.saida else 'hashes conferidos'}, ensure_ascii=False))


if __name__ == '__main__':
    main()
