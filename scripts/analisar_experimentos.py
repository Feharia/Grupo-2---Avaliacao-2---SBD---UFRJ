#!/usr/bin/env python3
"""Analisa CSVs oficiais sem executar ou modificar o motor. Python padrão + GNUplot."""
import argparse
from collections import defaultdict
import csv
import hashlib
import json
from pathlib import Path
import shutil
from statistics import median
import subprocess
import sys

FROZEN = 'd95acc612b7885e6d35839f15c227c1cd527fca0'
REPO = Path(__file__).resolve().parents[1]
KEY = ('politica', 'operacao', 'variante', 'algoritmo')
METRICS = ('leituras', 'gravacoes', 'requisicoes', 'acertos', 'faltas', 'tempo_ms', 'estimado_transf')
OPS = {'j_pequenas': 'Curso ⋈ Disciplina — menor × menor',
       'j_grande_pequena': 'Curso ⋈ Aluno — menor × maior',
       'j_mestre_detalhe': 'Aluno ⋈ Inscrição — maior × maior',
       'j_unique': 'Aluno ⋈ Detalhes — opcional UNIQUE',
       'j_not_unique': 'Aluno ⋈ Turma — opcional NOT UNIQUE'}
ALGS = ('bnl', 'sort_merge', 'hash')
ALG_LABEL = {'bnl': 'BNL', 'sort_merge': 'Sort-Merge', 'hash': 'Partition-Hash'}
PATH_LABEL = {'scan': 'Heap: varredura', 'primary_btree': 'B+ primária', 'primary_hash': 'Hash primário',
              'secondary_hash': 'Heap + hash secundário', 'secondary_btree': 'Heap + B+ secundária'}


def read(path):
    with path.open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def dump(path, rows, fields=None):
    fields = fields or list(rows[0])
    with path.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fields, lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def total(row):
    return int(row['leituras']) + int(row['gravacoes'])


def summary(rows):
    s = {k: rows[0][k] for k in (*KEY, 'tipo', 'tamanho', 'config', 'seletividade', 'externa', 'interna', 'm')}
    assert all(all(r[k] == s[k] for k in s) for r in rows)
    s |= {'n': len(rows), 'reps': '|'.join(str(x) for x in sorted(int(r['rep']) for r in rows))}
    for col in METRICS:
        s[col + '_mediana'] = median(float(r[col]) for r in rows)
    s |= {'total_mediana': median(total(r) for r in rows), 'total_min': min(map(total, rows)),
          'total_max': max(map(total, rows)),
          'taxa_acerto_mediana': median(int(r['acertos']) / int(r['requisicoes']) if int(r['requisicoes']) else 0 for r in rows)}
    s['erro_estimativa_pct'] = 100 * (s['estimado_transf_mediana'] / s['total_mediana'] - 1)
    return s


def family(s):
    return 'Junção: ' + ALG_LABEL[s['algoritmo']] if s['algoritmo'] else ('Igualdade UNIQUE' if s['tipo'] == 'igualdade_unique' else 'Faixa')


def q(text):
    return json.dumps(str(text), ensure_ascii=False)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--fonte', type=Path, default=REPO / 'evidencias/CONGELAMENTO/2026-11-27-entrega/full')
    ap.add_argument('--saida', required=True, type=Path, help='diretório novo; nunca sobrescreve artefatos')
    args = ap.parse_args()
    src = args.fonte.resolve()
    out = args.saida.resolve()
    if out.exists():
        raise ValueError('Escolha um diretório de saída novo.')
    if not shutil.which('gnuplot'):
        raise ValueError('GNUplot não encontrado (terminais svg, pngcairo e pdfcairo necessários).')
    manifest = dict(line.split(': ', 1) for line in (src / 'manifesto.txt').read_text().splitlines())
    assert manifest['commit'] == FROZEN and manifest['escala'] == '1'
    assert manifest['m_juncao'] == '32' and manifest['m_selecao'] == '2' and manifest['lote'] == '1000'
    raw = read(src / 'resultados.csv')
    measured = [r for r in raw if r['status'] == 'ok']
    assert len(measured) == 697 and {r['politica'] for r in measured} == {'LRU', 'MRU'}
    assert all(int(r['flush_writes']) == 0 and int(r['leituras']) == int(r['leituras_seq']) + int(r['leituras_aleat'])
               and int(r['gravacoes']) == int(r['gravacoes_seq']) + int(r['gravacoes_aleat'])
               and int(r['requisicoes']) == int(r['acertos']) + int(r['faltas']) for r in measured)
    groups = defaultdict(list)
    for r in measured:
        groups[tuple(r[k] for k in KEY)].append(r)
    assert len(groups) == 168
    assert all(3 <= len(rs) <= 10 and len({r['rep'] for r in rs}) == len(rs) for rs in groups.values())
    summaries = {k: summary(rs) for k, rs in groups.items()}
    out.mkdir(parents=True)
    tables = out / 'tabelas'; tables.mkdir()
    plots = out / 'figuras'; plots.mkdir()
    gpdir = out / 'gnuplot'; gpdir.mkdir()
    dump(tables / 'resumo_168_combinacoes.csv', list(summaries.values()))
    dump(tables / 'nao_executadas.csv', [r for r in raw if r['status'] != 'ok'])
    params = {tuple(r[k] for k in KEY): r['parametros'] for r in read(src / 'parametros.csv')}
    errors = [s | {'familia': family(s), 'parametros': params[k]} for k, s in summaries.items()]
    dump(tables / 'estimativas_todas.csv', sorted(errors, key=lambda s: -abs(s['erro_estimativa_pct'])))

    paired = []
    policy_pairs = []
    point_pairs = []
    for k in sorted(groups):
        if k[0] != 'LRU':
            continue
        other = ('MRU', *k[1:])
        left = {int(r['rep']): r for r in groups[k]}
        right = {int(r['rep']): r for r in groups[other]}
        common = sorted(left.keys() & right.keys())
        assert len(common) >= 3
        for rep in common:
            l, r = left[rep], right[rep]
            assert all(l[c] == r[c] for c in ('checksum', 'linhas', 'm', 'externa', 'interna'))
            policy_pairs.append(dict(zip(KEY[1:], k[1:])) | {'rep': rep, 'lru_total': total(l), 'mru_total': total(r),
                'delta_mru_menos_lru': total(r) - total(l), 'linhas': l['linhas'], 'checksum': l['checksum']})
        base = median(total(left[x]) for x in common)
        delta = median(total(right[x]) - total(left[x]) for x in common)
        paired.append(dict(zip(KEY[1:], k[1:])) | {'n_pares': len(common), 'lru_mediana_pareada': base,
            'mru_mediana_pareada': median(total(right[x]) for x in common), 'delta_mediana_pareada': delta,
            'delta_pct_sobre_lru': 100 * delta / base,
            'delta_min': min(total(right[x]) - total(left[x]) for x in common),
            'delta_max': max(total(right[x]) - total(left[x]) for x in common)})
    assert len(policy_pairs) == 297 and len(paired) == 84
    dump(tables / 'politicas_repeticoes_pareadas.csv', policy_pairs)
    dump(tables / 'politicas_resumo_pareado.csv', paired)
    # Igualdade: mesmos lotes em TODOS os caminhos e nas duas políticas, por operação.
    for op in ('sel_pt_dre', 'sel_pt_cpf'):
        keys = [k for k in groups if k[1] == op]
        common = set.intersection(*({int(r['rep']) for r in groups[k]} for k in keys))
        assert len(common) >= 3
        outputs = defaultdict(set)
        for k in keys:
            rs = [r for r in groups[k] if int(r['rep']) in common]
            for r in rs:
                outputs[r['rep']].add((r['checksum'], r['linhas']))
            s = summary(rs)
            point_pairs.append(s | {'leituras_por_chave': s['leituras_mediana'] / int(manifest['lote']),
                                    'transferencias_por_chave': s['total_mediana'] / int(manifest['lote'])})
        assert all(len(v) == 1 for v in outputs.values())
    dump(tables / 'igualdade_lotes_pareados.csv', point_pairs)

    occ = read(src / 'ocupacao.csv')
    occupancy = []
    for structure in sorted({r['estrutura'] for r in occ}):
        phases = {}
        for phase in ('antes', 'depois'):
            rs = [r for r in occ if r['estrutura'] == structure and r['momento'] == phase]
            assert len(rs) == 2 and rs[0]['politica'] != rs[1]['politica']
            assert all(rs[0][k] == rs[1][k] for k in rs[0] if k != 'politica')
            r = rs[0]
            used, free, size = map(lambda k: int(r[k]), ('usados', 'livres_reservados', 'total_arquivo'))
            assert used + free == size
            phases[phase] = r
        a, b = phases['antes'], phases['depois']
        occupancy.append({'estrutura': structure, 'tabela': a['tabela'],
            **{f'{field}_{phase}': int(row[field]) for phase, row in phases.items()
               for field in ('dados', 'overflow', 'usados', 'livres_reservados', 'total_arquivo')},
            'delta_blocos_arquivo': int(b['total_arquivo']) - int(a['total_arquivo']),
            'delta_arquivo_pct': 100 * (int(b['total_arquivo']) / int(a['total_arquivo']) - 1)})
    dump(tables / 'ocupacao_sem_duplicar_politicas.csv', occupancy)
    conv = read(src / 'convergencia.csv')
    conv_keys = {tuple(r[k] for k in KEY): r for r in conv}
    assert len(conv_keys) == len(conv)
    assert all(conv_keys[k]['convergiu_io'] == 'sim' for k in groups)
    assert all(r['parada'] == 'nao_executada' for k, r in conv_keys.items() if k not in groups)
    dump(tables / 'convergencia_grupos_medidos.csv', [conv_keys[k] for k in groups])
    for n in ('parametros.csv', 'constantes.csv', 'caminhos.csv', 'configuracoes.csv', 'metodos.csv', 'estatisticas.csv'):
        shutil.copy2(src / n, tables / n)

    figures = []
    def dat(name, header, rows):
        path = gpdir / (name + '.tsv')
        with path.open('w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, delimiter='\t', lineterminator='\n')
            w.writerow(header); w.writerows(rows)
        return path

    def histogram(path, cols, log=True, ylabel='Blocos transferidos (leituras + escritas)', extra=''):
        return (('set logscale y\nset yrange [1:*]\n' if log else 'unset logscale y\nset yrange [0:*]\n') +
            'set autoscale x\nset style data histograms\nset style histogram clustered gap 1\n'
            'set style fill solid 0.85 border -1\nset boxwidth 0.85\n'
            'set offsets graph 0,graph 0,graph .15,graph 0\nset xtics rotate by -12\nset key inside top left horizontal\nset ylabel ' + q(ylabel) + '\n' + extra +
            'plot ' + ', '.join(f'{q(path)} using {i}:xtic(1) title columnhead({i}) lc rgb {q(color)}'
                                for i, color in zip(range(2, cols + 2), ('#2678ad', '#e09025', '#36926d'))) + '\n')

    def render(name, title, panels, layout, footer):
        for ext, terminal in [('svg', 'svg size 1800,1100 dynamic noenhanced font "DejaVu Sans,13"'),
                              ('png', 'pngcairo size 1800,1100 noenhanced font "DejaVu Sans,13"'),
                              ('pdf', 'pdfcairo size 14in,8.5in noenhanced font "DejaVu Sans,11"')]:
            script = gpdir / (name + '-' + ext + '.gp')
            lines = ['reset', 'set encoding utf8', 'set datafile separator "\\t"', 'set terminal ' + terminal,
                'set output ' + q(plots / (name + '.' + ext)), 'set border 3', 'set grid ytics lc rgb "#dddddd"',
                'set tics nomirror', 'set format y "%g"', 'set multiplot layout ' + layout + ' margins 0.10,0.98,0.19,0.84 spacing 0.12,0.17 title ' + q(title) + ' font ",17"',
                'set label 100 ' + q(footer + ' | SHA d95acc6') + ' at screen 0.015,0.015 front font ",10"']
            for heading, body in panels:
                lines += ['set title ' + q(heading), body]
            lines += ['unset multiplot', 'unset output']
            script.write_text('\n'.join(lines) + '\n')
            result = subprocess.run(['gnuplot', str(script)], capture_output=True, text=True, check=True)
            if result.stderr.strip():
                print(name + ': ' + result.stderr.strip(), file=sys.stderr)
        figures.append({'id': name, 'title': title, 'panels': len(panels)})

    main_ops = ('j_pequenas', 'j_grande_pequena', 'j_mestre_detalhe')
    def cell(s):
        return {'a': 'A', 'b': 'B', 'd': 'D', 'e': 'E'}.get(s['config'], 'C B+' if 'primary_btree' in s['variante'] else 'C Hash')
    cells = ['A', 'B', 'C B+', 'C Hash', 'D', 'E']
    for number, op in enumerate(main_ops, 1):
        panels = []
        for policy in ('LRU', 'MRU'):
            subset = [s for s in summaries.values() if s['operacao'] == op and s['politica'] == policy and 'papeis trocados' not in s['variante']]
            values = {(cell(s), s['algoritmo']): s['total_mediana'] for s in subset}
            assert len(values) == 18
            path = dat(op + '-' + policy, ['Célula', *map(ALG_LABEL.get, ALGS)], [[c, *[values[c, a] for a in ALGS]] for c in cells])
            panels.append((policy, histogram(path, 3)))
        render(f'{number:02d}_{op}', OPS[op], panels, '1,2', 'Medianas de 3–10 repetições; eixo Y logarítmico; leia células em README.md')

    # Custos separados: maior × maior, LRU, todos os caminhos padrão.
    subset = [s for s in summaries.values() if s['operacao'] == 'j_mestre_detalhe' and s['politica'] == 'LRU' and 'papeis trocados' not in s['variante']]
    path = dat('io-juncao-grande', ['Célula/algoritmo', 'Leituras', 'Escritas'],
        [[cell(s) + '/' + ALG_LABEL[s['algoritmo']], s['leituras_mediana'], s['gravacoes_mediana']]
         for s in sorted(subset, key=lambda s: (cells.index(cell(s)), ALGS.index(s['algoritmo'])))])
    render('04_leituras_escritas', 'Aluno ⋈ Inscrição — leituras e escritas (LRU)',
        [('Custos separados', histogram(path, 2, False, extra='set xtics rotate by -40\n'))], '1,1', 'Escala linear; temporários estão na contagem; valores completos em resumo_168_combinacoes.csv')

    panels = []
    for op in ('sel_pt_dre', 'sel_pt_cpf'):
        variants = sorted({s['variante'] for s in point_pairs if s['operacao'] == op}, key=lambda v: v.split(':')[-1])
        values = {(s['politica'], s['variante']): s for s in point_pairs if s['operacao'] == op}
        path = dat(op, ['Acesso', 'LRU', 'MRU'], [[PATH_LABEL[v.split(':')[-1]], *[values[p, v]['leituras_por_chave'] for p in ('LRU', 'MRU')]] for v in variants])
        n = next(iter(values.values()))['n']
        panels.append((op.replace('sel_pt_', '').upper() + f' — {n} lotes comuns de 1.000 chaves', histogram(path, 2, True, 'Leituras por chave (lote pareado)', extra='set yrange [0.5:*]\n')))
    render('05_igualdade', 'Seleção pontual UNIQUE — caminhos sobre os mesmos lotes', panels, '1,2', 'Lotes comuns aos caminhos e políticas; não confundir um lote com consulta de seletividade 50%')

    panels = []
    for field in ('cr', 'curso'):
        for policy in ('LRU', 'MRU'):
            subset = [s for s in summaries.values() if s['politica'] == policy and s['operacao'] in (f'sel_rg_{field}_baixa', f'sel_rg_{field}_alta')]
            variants = sorted({s['variante'] for s in subset})
            def label(v):
                table, access = v.split(':')
                if access == 'clustering_btree': return 'Clustering / ' + ('Hash' if '_h_' in table else 'B+')
                return PATH_LABEL[access]
            vals = {(s['variante'], s['seletividade']): s['total_mediana'] for s in subset}
            path = dat('faixa-' + field + '-' + policy, ['Acesso', 'Alvo 1%', 'Alvo 50%'],
                       [[label(v), vals[v, '1%'], vals[v, '50%']] for v in variants])
            panels.append((field.upper() + ' — ' + policy, histogram(path, 2)))
    render('06_faixas', 'Faixas em NOT UNIQUE — baixa e alta seletividade', panels, '2,2', 'Medianas; seletividades efetivas em constantes.csv; eixo Y logarítmico')

    changed = sorted((r for r in paired if r['delta_min'] != 0 or r['delta_max'] != 0), key=lambda r: r['delta_pct_sobre_lru'])
    labels = {i: f"P{i:02d}" for i in range(1, len(changed) + 1)}
    path = dat('politicas-pareadas', ['Caso', 'Delta_pct'], [[labels[i], r['delta_pct_sobre_lru']] for i, r in enumerate(changed, 1)])
    dump(tables / 'legenda_politicas.csv', [{'id': labels[i]} | r for i, r in enumerate(changed, 1)])
    body = 'unset logscale y\nset yrange [*:*]\nset style data boxes\nset style fill solid .8\nset boxwidth .7\nset xtics rotate by -25\nunset key\nset ylabel "Δ mediano pareado / mediana LRU (%)"\nset xzeroaxis\n'
    body += f'plot {q(path)} using 0:2:xtic(1) lc rgb "#2678ad"\n'
    render('07_politicas_pareadas', 'LRU × MRU — diferenças nas mesmas repetições', [('Negativo: MRU transfere menos', body)], '1,1', f'{len(changed)} de 84 casos com algum delta; 297 pares; identificação em legenda_politicas.csv')

    panels = []
    fams = sorted({r['familia'] for r in errors})
    paths = []
    for i, fam in enumerate(fams):
        paths.append(dat('estimativa-' + str(i), ['Medido', 'Estimado'], [[r['total_mediana'], r['estimado_transf_mediana']] for r in errors if r['familia'] == fam]))
    body = 'set logscale xy\nset xrange [5:1000000]\nset yrange [5:1000000]\nset xlabel "Medido (blocos transferidos)"\nset ylabel "Estimado (blocos)"\nset key inside top left horizontal\nset xtics norotate\n'
    body += 'plot x title "Estimado = medido" lc rgb "#777777" dt 2, ' + ', '.join(f'{q(p)} using 1:2 title {q(fam)} with points pt {i+4} ps .8 lc rgb {q(("#2678ad", "#803a9d", "#cf6a18", "#0a7f62", "#b8475d")[i])}' for i, (p, fam) in enumerate(zip(paths, fams))) + '\n'
    render('08_estimado_medido', 'Estimado × medido — todas as 168 combinações', [('Diagrama de paridade; eixos logarítmicos', body)], '1,1', 'Cada ponto é uma combinação; há sobreposições; LRU e MRU incluídos')

    top = sorted(errors, key=lambda r: -abs(r['erro_estimativa_pct']))[:12]
    path = dat('maiores-erros', ['Caso', 'Erro_pct'], [[f'E{i:02d}', r['erro_estimativa_pct']] for i, r in enumerate(top, 1)])
    dump(tables / 'legenda_erros.csv', [{'id': f'E{i:02d}'} | r for i, r in enumerate(top, 1)])
    render('09_erros_estimativa', 'Maiores desvios do modelo — casos para discutir', [('Erro = 100 × (estimado − medido) / medido',
        'unset logscale xy\nset autoscale x\nset yrange [*:*]\nset xtics norotate\nunset xlabel\nset ylabel "Erro (%)"\nunset key\nset style fill solid .8\nset boxwidth .7\nset xzeroaxis\n' + f'plot {q(path)} using 0:2:xtic(1) with boxes lc rgb "#e09025"\n')], '1,1', 'Negativo: subestimação; casos e parâmetros em legenda_erros.csv; sem ajuste das fórmulas')

    primary = ['aluno_heap_sem_indices', 'aluno_bt_dre', 'aluno_bt_curso', 'aluno_h_dre', 'aluno_h_curso']
    vals = []
    for table in primary:
        items = [r for r in occupancy if r['tabela'] == table and ':sec_' not in r['estrutura']]
        assert len(items) == 1
        r = items[0]
        for phase in ('antes', 'depois'):
            vals.append([table.replace('aluno_', '') + '/' + phase, r['usados_' + phase], r['livres_reservados_' + phase]])
    path = dat('ocupacao-primarias', ['Estrutura/fase', 'Usados', 'Livres reservados'], vals)
    body = histogram(path, 2, False, 'Blocos do arquivo (comprimento lógico)', extra='set style histogram rowstacked\nset xtics rotate by -25\n')
    render('10_ocupacao', 'Ocupação das organizações primárias de Aluno', [('Usados + livres reservados = total do arquivo', body)], '1,1', 'Não inclui índices secundários; todas as 31 estruturas estão na tabela de ocupação; não mede bytes físicos do SSD')

    # Opcionais e inversão de papéis não entram silenciosamente na matriz obrigatória.
    panels = []
    for op in ('j_unique', 'j_not_unique'):
        vals = {s['algoritmo']: s['total_mediana'] for s in summaries.values() if s['politica'] == 'LRU' and s['operacao'] == op}
        path = dat(op, ['Algoritmo', 'LRU'], [[ALG_LABEL[a], vals[a]] for a in ALGS])
        panels.append((OPS[op], histogram(path, 1)))
    render('11_juncoes_opcionais', 'Junções opcionais — escopo separado (LRU)', panels, '1,2', 'Mesma organização por painel; resultados opcionais não substituem cobertura do NATURAL JOIN')
    panels = []
    for policy in ('LRU', 'MRU'):
        subset = [s for s in summaries.values() if s['politica'] == policy and s['operacao'] == 'j_mestre_detalhe' and s['config'] == 'a']
        vals = {(s['algoritmo'], 'papeis trocados' in s['variante']): s['total_mediana'] for s in subset}
        assert len(vals) == 6
        path = dat('papeis-' + policy, ['Algoritmo', 'Padrão', 'Papéis trocados'], [[ALG_LABEL[a], vals[a, False], vals[a, True]] for a in ALGS])
        panels.append((policy, histogram(path, 2)))
    render('12_papeis', 'Aluno ⋈ Inscrição em Heap — inversão de papéis', panels, '1,2', 'Externa/interna ou build/probe reais em resumo_168_combinacoes.csv; inversão depende do algoritmo')
    if shutil.which('pdfunite'):
        subprocess.run(['pdfunite', *[str(plots / (f['id'] + '.pdf')) for f in figures], str(out / 'graficos.pdf')], check=True)
    metadata = {'program_commit': FROZEN, 'measured_rows': len(measured), 'groups': len(groups),
        'policy_pairs': len(policy_pairs), 'policy_groups': len(paired),
        'policy_ever_changed': len(changed), 'policy_nonzero_median': sum(r['delta_mediana_pareada'] != 0 for r in paired),
        'time_not_converged': sum(conv_keys[k]['convergiu_tempo'] != 'sim' for k in groups),
        'figures': figures, 'input_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(src.glob('*.csv'))} |
                     {'manifesto.txt': hashlib.sha256((src / 'manifesto.txt').read_bytes()).hexdigest()},
        'python': sys.version, 'gnuplot': subprocess.check_output(['gnuplot', '--version'], text=True).strip(),
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (out / 'proveniencia.json').write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({k: v for k, v in metadata.items() if k not in ('input_sha256', 'figures')}, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
