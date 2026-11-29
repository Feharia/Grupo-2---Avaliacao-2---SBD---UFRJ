#!/usr/bin/env python3
"""Produz artefatos finais B sem executar o motor ou sobrescrever saídas."""
import argparse
from collections import defaultdict
import csv
import hashlib
import json
import math
from pathlib import Path
import subprocess
from statistics import median

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'evidencias/CONGELAMENTO/2026-11-27-entrega/full'
DRAFT=ROOT/'analise/entrega-2026-11-27/gerado/tabelas'
KEY=('politica','operacao','variante','algoritmo')
ALGS=('bnl','sort_merge','hash')
ALG={'bnl':'BNL','sort_merge':'Sort-Merge','hash':'Partition-Hash','':'—'}
COLORS=('#0072B2','#D55E00','#009E73','#CC79A7','#555555')
POINTS=(5,9,7,13,11)
OPS={'j_pequenas':'Curso–Disciplina','j_grande_pequena':'Curso–Aluno','j_mestre_detalhe':'Aluno–Inscrição','j_unique':'Aluno–Detalhes','j_not_unique':'Aluno–Turma'}
CELLS=('Heap/Heap','B+/Heap','B+/B+','Hash/Hash','B+/sec. B+','sec. Hash/sec. B+')


def read(path):
    with path.open(newline='',encoding='utf-8') as file:return list(csv.DictReader(file))


def write_csv(path,rows):
    with path.open('w',newline='',encoding='utf-8') as file:
        writer=csv.DictWriter(file,list(rows[0]),lineterminator='\n');writer.writeheader();writer.writerows(rows)


def join_cost(algorithm,p,outer_n):
    b0,b1=p['b_ext'],p['b_int']
    if algorithm=='bnl':
        views=int(p['dir_frames'])*4096//24
        rounds=max(math.ceil(b0/p['chunk']),math.ceil(outer_n/views))
        return b0+rounds*b1
    d0,d1=p['d_ext'],p['d_int']
    if algorithm=='sort_merge':
        return sum(b+2*d*(p['passes_'+side]+1) if p['ordena_'+side]=='sim' else b
                   for b,d,side in [(b0,d0,'ext'),(b1,d1,'int')])
    if algorithm=='hash':
        if p['particoes']<=1:return b0+b1
        levels=max(1,p['niveis'])
        data=sum(b+2*(levels-(p['pre_'+side]=='sim'))*d for b,d,side in [(b0,d0,'ext'),(b1,d1,'int')])
        return data+4*p['particoes']*(p['m']-1)**(levels-1)
    raise ValueError('Algoritmo não documentado: '+algorithm)


def select_cost(path,is_range,batch,rows,n,b,height,distinct,chain,clustering_hash=False):
    internal=max(0,height-1)
    per_key=rows if is_range else rows/batch
    if path=='scan':return b if is_range else batch*b/2
    if path in ('primary_btree','clustering_btree'):
        data=max(1,math.ceil(min(1,per_key/n)*b))
        if clustering_hash:data=max(1,math.ceil(min(1,per_key/n)*distinct))*chain
        one=internal+(1 if not is_range else data)
        return one if is_range else batch*one
    if path=='primary_hash':return batch*chain
    if path=='secondary_hash':return batch*(chain+1)
    if path=='secondary_btree':return internal+1+per_key if is_range else batch*(internal+1+per_key)
    raise ValueError('Caminho não documentado: '+path)


def parameters(text):
    result={}
    for part in text.split(';'):
        name,value=(s.strip() for s in part.split('=',1))
        try:result[name]=float(value)
        except ValueError:result[name]=value
    return result


def audit_models(summaries):
    pars={tuple(r[k] for k in KEY):parameters(r['parametros']) for r in read(SOURCE/'parametros.csv') if '=' in r['parametros']}
    config={tuple(r[k] for k in KEY):r for r in read(SOURCE/'configuracoes.csv')}
    stats={(r['politica'],r['estrutura']):r for r in read(SOURCE/'estatisticas.csv')}
    n_table={(r['politica'],r['tabela']):int(r['n']) for r in stats.values()}
    audited=[]
    for row in summaries:
        key=tuple(row[k] for k in KEY);p=pars[key]
        if row['algoritmo']:
            computed=join_cost(row['algoritmo'],p,n_table[row['politica'],row['externa']])
        else:
            table,path=row['variante'].split(':');field=config[key]['campo_externa']
            suffix={'scan':'heap','primary_btree':'btree','primary_hash':'hash','secondary_hash':f'sec_hash({field})',
                    'secondary_btree':f'sec_btree({field})','clustering_btree':f'sec_btree_clustering({field})'}[path]
            stat=stats[row['politica'],table+':'+suffix]
            h=int(stat['altura'] or 0);distinct=int(stat['distintos'] or 0)
            clustering_hash=path=='clustering_btree' and (row['politica'],table+':hash') in stats
            chain_stat=stats[row['politica'],table+':hash'] if clustering_hash else stat
            buckets=int(chain_stat['buckets'] or 0)
            chain=(buckets+int(chain_stat['overflow'] or 0))/buckets if buckets else 1
            computed=select_cost(path,row['tipo']!='igualdade_unique',p['lote'],p['linhas_esperadas'],p['n'],p['b'],h,distinct,chain,clustering_hash)
        exported=float(row['estimado_transf_mediana'])
        # O CSV exporta estimativa com uma casa decimal; cadeia exata vem de buckets+overflow.
        if abs(computed-exported)>0.050000001:raise AssertionError((key,computed,exported,p))
        audited.append({**{k:row[k] for k in KEY},'recalculado':computed,'exportado':exported,'diferenca_arredondamento':computed-exported})
    return audited


def cell(row):
    if row['config']=='c':return 'B+/B+' if 'primary_btree' in row['variante'] else 'Hash/Hash'
    return {'a':CELLS[0],'b':CELLS[1],'d':CELLS[4],'e':CELLS[5]}[row['config']]


def quote(text):return json.dumps(str(text),ensure_ascii=False)


def generate(out):
    if out.exists():raise FileExistsError('Escolha uma saída nova; evidências existentes são preservadas.')
    raw=[r for r in read(SOURCE/'resultados.csv') if r['status']=='ok']
    rows=read(DRAFT/'resumo_168_combinacoes.csv')
    assert len(raw)==697 and len(rows)==168
    assert all(int(r['flush_writes'])==0 for r in raw)
    audited=audit_models(rows)
    groups=defaultdict(list)
    for row in raw:groups[tuple(row[k] for k in KEY)].append(row)
    out.mkdir(parents=True);(out/'figuras').mkdir();(out/'dados').mkdir();(out/'gnuplot').mkdir();(out/'tabelas').mkdir()
    write_csv(out/'tabelas/modelos-recalculados.csv',audited)
    write_csv(out/'tabelas/custos-completos.csv',rows)
    figures=[]

    def data(name,headers,values):
        filename=out/'dados'/f'{name}.tsv'
        with filename.open('w',encoding='utf-8',newline='') as file:
            writer=csv.writer(file,delimiter='\t',lineterminator='\n');writer.writerow(headers);writer.writerows(values)
        return filename

    def render(name,height,commands,question,source,note):
        for ext in ('pdf','svg'):
            width_px=round(160/25.4*96);height_px=round(height/25.4*96)
            term=f'pdfcairo enhanced color size {160/25.4:.10f}in,{height/25.4:.10f}in font "Latin Modern Roman,9.5"' if ext=='pdf' else f'svg enhanced size {width_px},{height_px} font "Latin Modern Roman,12.7"'
            body=['reset','set encoding utf8','set terminal '+term,'set output '+quote(out/'figuras'/f'{name}.{ext}'),
                  'set datafile separator "\\t"','set border 3','set tics nomirror','set decimalsign ","','set grid xtics lc rgb "#dddddd"',
                  'set lmargin at screen 0.30','set rmargin at screen 0.97','set tmargin at screen 0.94','set bmargin at screen 0.20',
                  'set key at screen 0.5,0.03 center bottom horizontal width 2 samplen 1.2','set pointsize 0.8',*commands,'unset output']
            script=out/'gnuplot'/f'{name}-{ext}.gp';script.write_text('\n'.join(body)+'\n')
            result=subprocess.run(['gnuplot',str(script)],capture_output=True,text=True)
            if result.returncode or result.stderr.strip():raise RuntimeError(result.stderr)
        subprocess.run(['pdftoppm','-singlefile','-r','160','-png',str(out/'figuras'/f'{name}.pdf'),str(out/'figuras'/name)],check=True,capture_output=True)
        figures.append({'id':name,'width_mm':160,'height_mm':height,'question':question,'sources':source,'note':note})

    # Três tamanhos; LRU como referência. MRU está no quadro pareado e no apêndice completo.
    for op,slug in [('j_pequenas','pp'),('j_grande_pequena','pg'),('j_mestre_detalhe','gg')]:
        subset=[r for r in rows if r['politica']=='LRU' and r['operacao']==op and 'papeis trocados' not in r['variante']]
        values={(cell(r),r['algoritmo']):r for r in subset}
        assert len(values)==18
        files=[]
        for j,alg in enumerate(ALGS):
            files.append(data(f'join-{slug}-{alg}',['cenario','y','mediana','minimo','maximo','n'],
                [[label,6-i+(j-1)*.18,values[label,alg]['total_mediana'],values[label,alg]['total_min'],values[label,alg]['total_max'],values[label,alg]['n']] for i,label in enumerate(CELLS)]))
        bounds={'j_pequenas':(10,100),'j_grande_pequena':(500,3000),'j_mestre_detalhe':(1000,200000)}[op]
        assert all(bounds[0]<=float(r['total_min'])<=float(r['total_max'])<=bounds[1] for r in subset)
        commands=['set logscale x','set format x "10^{%L}"',f'set xrange [{bounds[0]}:{bounds[1]}]','set yrange [.4:6.6]',
                  'set ytics ('+', '.join(quote(label)+f' {6-i}' for i,label in enumerate(CELLS))+')',
                  'set xlabel "Transferências de blocos por junção (escala log)"']
        if op=='j_grande_pequena':commands+=['set xtics ("500" 500, "1.000" 1000, "2.000" 2000)']
        commands+=['plot '+', '.join(f'{quote(f)} using 3:2:4:5 with xerrorbars pt {POINTS[j]} lc rgb {quote(COLORS[j])} title {quote(ALG[alg])}' for j,(alg,f) in enumerate(zip(ALGS,files)))]
        render('b-juncao-'+slug,91,commands,'Como organização e porte alteram o custo da junção?', ['resultados.csv',op], 'LRU; mediana e amplitude observada; 3–10 repetições por combinação.')

    points=read(DRAFT/'igualdade_lotes_pareados.csv')
    configs=[('sel_pt_dre','aluno_heap_sem_indices:scan','DRE: Heap'),('sel_pt_dre','aluno_bt_dre:primary_btree','DRE: B+ primária'),('sel_pt_dre','aluno_h_dre:primary_hash','DRE: Hash primário'),('sel_pt_cpf','aluno_heap_sem_indices:scan','CPF: Heap'),('sel_pt_cpf','aluno_heap:secondary_hash','CPF: Hash secundário')]
    files=[]
    for j,policy in enumerate(('LRU','MRU')):
        values=[]
        for i,(op,variant,label) in enumerate(configs):
            summary=next(r for r in points if r['politica']==policy and r['operacao']==op and r['variante']==variant)
            reps=set(summary['reps'].split('|'));rs=[r for r in groups[policy,op,variant,''] if r['rep'] in reps]
            costs=[(int(r['leituras'])+int(r['gravacoes']))/1000 for r in rs]
            values.append([label,5-i+(j-.5)*.18,median(costs),min(costs),max(costs),len(costs)])
        files.append(data('pontos-'+policy,['acesso','y','mediana','minimo','maximo','n'],values))
    render('b-pontuais',92,['set logscale x','set format x "10^{%L}"','set xrange [.7:500]','set yrange [.4:5.6]',
        'set ytics ('+', '.join(quote(c[2])+f' {5-i}' for i,c in enumerate(configs))+')','set xlabel "Transferências por chave (escala log)"',
        'plot '+', '.join(f'{quote(f)} using 3:2:4:5 with xerrorbars pt {POINTS[j]} lc rgb {quote(COLORS[j])} title {quote(policy)}' for j,(policy,f) in enumerate(zip(('LRU','MRU'),files)))],
        'Qual acesso favorece a igualdade UNIQUE?', ['igualdade_lotes_pareados.csv','resultados.csv'], '3 lotes comuns por operação; 1.000 chaves/lote; barras são mínimo–máximo.')

    cases=[('sel_rg_cr_baixa','CR: alvo 1%'),('sel_rg_cr_alta','CR: alvo 50%'),('sel_rg_curso_baixa','curso: alvo 1%'),('sel_rg_curso_alta','curso: alvo 50%')]
    paths=[('aluno_heap_sem_indices:scan','Heap'),('aluno_heap:secondary_btree','B+ secundária'),('aluno_bt_curso:primary_btree','B+ primária'),('aluno_bt_curso:clustering_btree','Clust. sobre B+'),('aluno_h_curso:clustering_btree','Clust. sobre Hash')]
    files=[]
    for j,(variant,label) in enumerate(paths):
        selected=[]
        for i,(op,_) in enumerate(cases):
            found=[r for r in rows if r['politica']=='LRU' and r['operacao']==op and r['variante']==variant]
            if found:selected.append([4-i+(j-2)*.13,found[0]['total_mediana']])
        files.append(data('faixas-'+str(j),['y','mediana'],selected))
    render('b-faixas',105,['set logscale x','set format x "10^{%L}"','set xrange [7:15000]','set yrange [.4:4.6]',
        'set bmargin at screen .26','set key maxrows 3','set ytics ('+', '.join(quote(c[1].replace('%','%%'))+f' {4-i}' for i,c in enumerate(cases))+')',
        'set xlabel "Transferências por consulta (escala log)"','plot '+', '.join(f'{quote(f)} using 2:1 with points pt {POINTS[j]} lc rgb {quote(COLORS[j])} title {quote(paths[j][1])}' for j,f in enumerate(files))],
        'Em quais faixas um índice reduz ou aumenta a E/S?', ['resultados.csv','constantes.csv'], 'LRU; caminhos não aplicáveis ao campo são omitidos, não custo zero; n e dispersão no quadro completo.')

    paired=read(DRAFT/'politicas_resumo_pareado.csv')
    choices=[('j_unique','bnl','aluno_heap_sem_indices:scan x detalhes_heap:scan','BNL: Aluno–Detalhes'),('j_mestre_detalhe','bnl','aluno_heap_sem_indices:scan x inscricao_heap_sem_indices:scan (papeis trocados)','BNL: Inscrição–Aluno'),('j_mestre_detalhe','bnl','aluno_heap_sem_indices:scan x inscricao_heap_sem_indices:scan','BNL: Aluno–Inscrição'),('sel_pt_dre','','aluno_heap_sem_indices:scan','DRE: Heap'),('sel_pt_cpf','','aluno_heap_sem_indices:scan','CPF: Heap'),('sel_pt_cpf','','aluno_heap:secondary_hash','CPF: Hash secundário')]
    values=[]
    for i,(op,alg,variant,label) in enumerate(choices):
        r=next(r for r in paired if r['operacao']==op and r['algoritmo']==alg and r['variante']==variant)
        base=float(r['lru_mediana_pareada'])
        values.append([label,6-i,r['delta_pct_sobre_lru'],100*float(r['delta_min'])/base,100*float(r['delta_max'])/base,r['n_pares']])
    f=data('politicas',['cenario','y','delta','minimo','maximo','n'],values)
    render('b-politicas',96,['set xrange [-1.9:.7]','set yrange [.4:6.6]','set key off',
        'set ytics ('+', '.join(quote(c[3])+f' {6-i}' for i,c in enumerate(choices))+')',
        'set arrow from 0,.4 to 0,6.6 nohead lc rgb "#555555" dt 2','set xlabel "Variação MRU frente a LRU (%)"',
        f'plot {quote(f)} using 3:2:4:5 with xerrorbars pt 7 lc rgb "#0072B2" notitle'],
        'Qual a diferença nas mesmas repetições?', ['politicas_resumo_pareado.csv','politicas_repeticoes_pareadas.csv'], 'Seis casos representativos; delta mediano pareado / mediana LRU; amplitude não é IC.')

    families=[('bnl','BNL'),('sort_merge','Sort-Merge'),('hash','Partition-Hash'),('igualdade_unique','Pontual: lote'),('faixa','Faixa')]
    files=[]
    for j,(code,label) in enumerate(families):
        chosen=[r for r in rows if r['algoritmo']==code or not r['algoritmo'] and (r['tipo']==code or code=='faixa' and r['tipo']!='igualdade_unique')]
        files.append(data('paridade-'+str(j),['medido','estimado'],[[r['total_mediana'],r['estimado_transf_mediana']] for r in chosen]))
    render('b-modelos',136,['set lmargin at screen .18','set rmargin at screen .86','set tmargin at screen .96','set bmargin at screen .25',
        'set logscale xy','set xrange [8:500000]','set yrange [8:500000]','set format xy "10^{%L}"','set size ratio 1','set ytics autofreq','set key maxrows 3',
        'set xlabel "Medido (blocos; escala log)"','set ylabel "Estimado (blocos; escala log)"',
        'plot x with lines lc rgb "#777777" dt 2 notitle, '+', '.join(f'{quote(f)} using 1:2 with points pt {POINTS[j]} ps .55 lc rgb {quote(COLORS[j])} title {quote(families[j][1])}' for j,f in enumerate(files))],
        'Quais famílias se afastam da igualdade entre custo estimado e medido?', ['resumo_168_combinacoes.csv','modelos-recalculados.csv'], '168 combinações; pontos sobrepostos; dois eixos log; diagonal indica igualdade.')

    occupancy=read(DRAFT/'ocupacao_sem_duplicar_politicas.csv')
    primaries=[('aluno_heap_sem_indices:heap','Heap'),('aluno_bt_dre:btree','B+ por DRE'),('aluno_bt_curso:btree','B+ por curso'),('aluno_h_dre:hash','Hash por DRE'),('aluno_h_curso:hash','Hash por curso')]
    files=[]
    for j,phase in enumerate(('antes','depois')):
        files.append(data('ocupacao-'+phase,['arquivo','y','blocos'],[[label,5-i+(j-.5)*.2,next(r for r in occupancy if r['estrutura']==structure)['total_arquivo_'+phase]] for i,(structure,label) in enumerate(primaries)]))
    render('b-ocupacao',89,['set xrange [0:1150]','set yrange [.4:5.6]','set ytics ('+', '.join(quote(c[1])+f' {5-i}' for i,c in enumerate(primaries))+')',
        'set xlabel "Blocos lógicos do conjunto de arquivos"','plot '+', '.join(f'{quote(f)} using 3:2 with points pt {POINTS[j]} lc rgb {quote(COLORS[j])} title {quote(phase.capitalize())}' for j,(phase,f) in enumerate(zip(('antes','depois'),files)))],
        'Como a manutenção alterou o tamanho lógico das estruturas primárias de Aluno?', ['ocupacao.csv'], 'Inclui usados, livres reservados e auxiliares intrínsecos; índices secundários separados; políticas não somadas.')

    make_tables(out,rows,groups,occupancy)
    script=Path(__file__)
    manifest={'frozen_commit':'d95acc612b7885e6d35839f15c227c1cd527fca0','raw_rows':697,'combinations':168,'models_recomputed':len(audited),
       'script_sha256':hashlib.sha256(script.read_bytes()).hexdigest(),
       'source_sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [*SOURCE.glob('*.csv'),SOURCE/'manifesto.txt',*DRAFT.glob('*.csv')]},
       'output_sha256':{str(p.relative_to(out)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(out.rglob('*')) if p.is_file()},
       'figures':figures,'gnuplot':subprocess.check_output(['gnuplot','--version'],text=True).strip(),
       'chart_policy':'LRU reference + explicit paired policy analysis; point intervals are observed min/max, not confidence intervals'}
    (out/'proveniencia.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print(f'{len(audited)} modelos conferidos; {len(figures)} figuras exportadas; fontes brutas preservadas.')


def num(value,digits=0):
    return r'\num{'+(f'{float(value):.{digits}f}' if digits else f'{float(value):.12g}')+'}'


def scenario(row):
    if row['algoritmo']:
        operation={'j_pequenas':'PP','j_grande_pequena':'PG','j_mestre_detalhe':'GG','j_unique':'JU','j_not_unique':'JN'}[row['operacao']]
        if 'papeis trocados' in row['variante']:operation+='i'
        arrangement={'a':'A','b':'B','c':r'$C_B$' if 'primary_btree' in row['variante'] else r'$C_H$','d':'D','e':'E'}[row['config']]
        if operation=='JU':arrangement='HH'
        if operation=='JN':arrangement='SS'
        algorithm={'bnl':'BNL','sort_merge':'SM','hash':'PH'}[row['algoritmo']]
    else:
        operation={'sel_pt_dre':'DRE =','sel_pt_cpf':'CPF =','sel_rg_dre_baixa':r'DRE 1\%','sel_rg_dre_alta':r'DRE 50\%',
                   'sel_rg_cr_baixa':r'CR 1\%','sel_rg_cr_alta':r'CR 50\%','sel_rg_curso_baixa':r'curso 1\%','sel_rg_curso_alta':r'curso 50\%'}[row['operacao']]
        arrangement={'scan':'Heap','primary_btree':'B+','primary_hash':'Hash','secondary_hash':'H+Hash','secondary_btree':'H+B+',
                     'clustering_btree':'Cl.B+' if row['externa']=='aluno_bt_curso' else 'Cl.Hash'}[row['variante'].split(':')[-1]]
        algorithm='—'
    return operation,arrangement,algorithm,'L' if row['politica']=='LRU' else 'M'


def longtable(path,caption,label,columns,headers,values):
    def row_line(items):return ' & '.join(items)+r' \\'+'\n'
    text=r'\begingroup\small\setlength{\tabcolsep}{3pt}'+'\n'+r'\begin{longtable}{'+columns+'}\n'
    text+=r'\caption{'+caption+r'}\label{'+label+r'}\\'+'\n'+r'\toprule'+'\n'+row_line(headers)+r'\midrule\endfirsthead'+'\n'
    text+=r'\multicolumn{'+str(len(headers))+r'}{l}{\small Continuação da Tabela~\ref{'+label+r'}.}\\'+'\n'+r'\toprule'+'\n'+row_line(headers)+r'\midrule\endhead'+'\n'
    text+=r'\midrule\multicolumn{'+str(len(headers))+r'}{r}{\small Continua na próxima página.}\\\endfoot'+'\n'+r'\bottomrule\endlastfoot'+'\n'
    text+=''.join(row_line(items) for items in values)+r'\end{longtable}\endgroup'+'\n'
    path.write_text(text)


def make_tables(out,rows,groups,occupancy):
    ordered=sorted(rows,key=lambda r:(not bool(r['algoritmo']),r['operacao'],r['variante'],r['algoritmo'],r['politica']))
    values=[];buffers=[]
    for r in ordered:
        fields=list(scenario(r))
        values.append(fields+[r['n'],num(r['leituras_mediana']),num(r['gravacoes_mediana']),num(r['total_mediana']),num(r['estimado_transf_mediana'],1),num(r['erro_estimativa_pct'],2)])
        rs=groups[tuple(r[k] for k in KEY)]
        buffers.append(fields+[r['n'],num(r['requisicoes_mediana']),num(r['acertos_mediana']),num(r['faltas_mediana']),num(100*median(int(x['acertos'])/int(x['requisicoes']) for x in rs),2),
            num(median(int(x['expulsoes_sujas']) for x in rs)),num(median(int(x['gravacoes_forcadas']) for x in rs))])
    longtable(out/'tabelas/b-custos.tex','Custos das 168 combinações: medianas por combinação, com estimativa e erro relativo.','b:tab-completa','llllrrrrrr',
              ['Op.','Arr.','Alg.','Pol.','$n$','$R$','$W$',r'$\widetilde T$',r'$\widehat T$',r'$e$ (\%)'],values)
    longtable(out/'tabelas/b-buffer.tex',r'Indicadores de buffer nas mesmas combinações da Tabela~\ref{b:tab-completa}.','b:tab-buffer','llllrrrrrrr',
              ['Op.','Arr.','Alg.','Pol.','$n$','Req.','Acertos','Faltas',r'Acerto (\%)','Sujas','Forç.'],buffers)
    occrows=[[r'\path{'+r['estrutura']+'}']+[num(r[key+'_'+phase]) for phase in ['antes','depois'] for key in ['usados','livres_reservados','total_arquivo']] for r in occupancy]
    longtable(out/'tabelas/b-ocupacao.tex','Ocupação das 31 estruturas; políticas idênticas, apresentadas uma única vez.','b:tab-ocupacao-completa',r'p{.39\linewidth}rrrrrr',
              ['Estrutura',r'$U_a$',r'$L_a$',r'$T_a$',r'$U_d$',r'$L_d$',r'$T_d$'],occrows)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--saida',required=True,type=Path)
    generate(parser.parse_args().saida.resolve())

if __name__=='__main__':main()
