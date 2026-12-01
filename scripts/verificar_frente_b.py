#!/usr/bin/env python3
"""Confere os números entregues e compila prévia isolada, sem editar o estilo comum."""
import argparse
from collections import defaultdict
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
from statistics import median
import subprocess
import tempfile
from preparar_frente_b import audit_models

ROOT=Path(__file__).resolve().parents[1]
ART=ROOT/'analise/entrega-2026-11-27/final-b'
SOURCE=ROOT/'evidencias/CONGELAMENTO/2026-11-27-entrega/full'
KEY=('politica','operacao','variante','algoritmo')


def read(path):
    with path.open(newline='',encoding='utf-8') as file:return list(csv.DictReader(file))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--saida',type=Path,help='Diretório novo para PDF/logs; padrão /tmp')
    parser.add_argument('--artefatos',type=Path,default=ART,help='Diretório gerado a conferir')
    parser.add_argument('--sem-pdf',action='store_true')
    args=parser.parse_args()
    art=args.artefatos.resolve()
    out=args.saida.resolve() if args.saida else Path(tempfile.mkdtemp(prefix='cbd-frente-b-verificacao-'))
    if args.saida:out.mkdir(parents=True,exist_ok=False)
    metadata=json.loads((art/'proveniencia.json').read_text())
    for filename,digest in metadata['source_sha256'].items():
        assert hashlib.sha256((ROOT/filename).read_bytes()).hexdigest()==digest,filename
    assert hashlib.sha256((ROOT/'scripts/preparar_frente_b.py').read_bytes()).hexdigest()==metadata['script_sha256']
    for filename,digest in metadata['output_sha256'].items():
        assert hashlib.sha256((art/filename).read_bytes()).hexdigest()==digest,filename
    groups=defaultdict(list)
    for row in read(SOURCE/'resultados.csv'):
        if row['status']=='ok':groups[tuple(row[k] for k in KEY)].append(row)
    assert len(groups)==168 and sum(map(len,groups.values()))==697
    for rs in groups.values():
        for r in rs:
            assert int(r['leituras'])==int(r['leituras_seq'])+int(r['leituras_aleat'])
            assert int(r['gravacoes'])==int(r['gravacoes_seq'])+int(r['gravacoes_aleat'])
            assert int(r['requisicoes'])==int(r['acertos'])+int(r['faltas'])
            assert int(r['flush_writes'])==0
    ordered=sorted(groups,key=lambda k:(not bool(k[3]),k[1],k[2],k[3],k[0]))
    def tex_rows(filename):return [line for line in (art/'tabelas'/filename).read_text().splitlines() if r'\num{' in line and ' & ' in line]
    costs,buffers=tex_rows('b-custos.tex'),tex_rows('b-buffer.tex')
    assert len(costs)==len(buffers)==168
    for key,line,buffer in zip(ordered,costs,buffers):
        rs=groups[key]
        r,w,t,e=[median(float(x[col]) if col!='total' else int(x['leituras'])+int(x['gravacoes']) for x in rs)
                 for col in ['leituras','gravacoes','total','estimado_transf']]
        expected=[r,w,t,e,100*(e-t)/t]
        numbers=list(map(float,re.findall(r'\\num\{([^}]+)\}',line)))
        assert len(numbers)==5 and all(abs(a-b)<=.00500001 for a,b in zip(numbers,expected)),(key,numbers,expected)
        assert int(line.split(' & ')[4])==len(rs)
        numbers=list(map(float,re.findall(r'\\num\{([^}]+)\}',buffer)))
        expected=[median(int(x[c]) for x in rs) for c in ['requisicoes','acertos','faltas']]
        expected+=[100*median(int(x['acertos'])/int(x['requisicoes']) for x in rs)]
        expected+=[median(int(x[c]) for x in rs) for c in ['expulsoes_sujas','gravacoes_forcadas']]
        assert len(numbers)==6 and all(abs(a-b)<=.00500001 for a,b in zip(numbers,expected)),key
    occupancy_rows=tex_rows('b-ocupacao.tex')
    assert len(occupancy_rows)==31
    occupancy={(r['politica'],r['momento'],r['estrutura']):r for r in read(SOURCE/'ocupacao.csv')}
    for line in occupancy_rows:
        structure=re.search(r'\\path\{([^}]+)\}',line)[1]
        values=list(map(float,re.findall(r'\\num\{([^}]+)\}',line)))
        expected=[]
        for phase in ['antes','depois']:
            a=occupancy['LRU',phase,structure];b=occupancy['MRU',phase,structure]
            assert all(a[k]==b[k] for k in a if k!='politica')
            expected.extend(int(a[key]) for key in ['usados','livres_reservados','total_arquivo'])
            assert int(a['usados'])+int(a['livres_reservados'])==int(a['total_arquivo'])
        assert values==expected,structure
    fragments=sorted((ROOT/'relatorios/tecnico/secoes').glob('b-*.tex'))
    all_tex='\n'.join(p.read_text() for p in [*fragments,*sorted((art/'tabelas').glob('*.tex'))])
    labels=re.findall(r'\\label\{([^}]+)\}',all_tex)
    references=re.findall(r'\\ref\{([^}]+)\}',all_tex)
    external_tex='\n'.join(p.read_text() for p in [
        *sorted((ROOT/'relatorios/tecnico/secoes').glob('h-*.tex')),
        *sorted((ROOT/'docs/revisao-final/gerado-hash').glob('*.tex'))])
    external_labels=set(re.findall(r'\\label\{([^}]+)\}',external_tex))
    assert len(labels)==len(set(labels))
    assert set(references)<=set(labels)|external_labels,set(references)-set(labels)-external_labels
    bib=(ROOT/'relatorios/compartilhado/propostas-b.bib').read_text()
    bibkeys=set(re.findall(r'@\w+\{([^,]+)',bib))
    cites={key for citation in re.findall(r'\\cite(?:\[[^\]]*\])*\{([^}]+)\}',all_tex) for key in citation.split(',')}
    assert cites<=bibkeys,cites-bibkeys
    figures=re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}',all_tex)
    assert len(figures)==8 and all((art/'figuras'/filename).exists() for filename in figures)
    for f in metadata['figures']:
        info=subprocess.check_output(['pdfinfo',str(art/'figuras'/(f['id']+'.pdf'))],text=True)
        dimensions=re.search(r'Page size:\s+([\d.]+) x ([\d.]+)',info)
        assert dimensions and abs(float(dimensions[1])-160/25.4*72)<1
        assert 'Pages:           1' in info
    parity=[row for p in (art/'dados').glob('paridade-*.tsv') for row in list(csv.reader(p.open(),delimiter='\t'))[1:]]
    assert len(parity)==168
    fresh_models=audit_models(read(ROOT/'analise/entrega-2026-11-27/gerado/tabelas/resumo_168_combinacoes.csv'))
    exported_models={tuple(r[k] for k in KEY):r for r in read(art/'tabelas/modelos-recalculados.csv')}
    assert len(fresh_models)==len(exported_models)==168
    for model in fresh_models:
        saved=exported_models[tuple(model[k] for k in KEY)]
        assert abs(model['recalculado']-float(saved['recalculado']))<1e-9
    result={'source_commit':metadata['frozen_commit'],'raw_rows':697,'combinations':168,'cost_rows_verified':168,
            'buffer_rows_verified':168,'occupancy_rows':31,'figures':8,'model_equations_recomputed':168,
            'max_model_rounding_error':max(abs(r['diferenca_arredondamento']) for r in fresh_models),
            'references_resolved':len(references),'bibliographic_keys':sorted(cites),'human_review':'pending',
            'validation':'raw CSV table arithmetic independent of generator; model re-evaluation; prior independent SQL verification'}
    if not args.sem_pdf:
        driver=r'''\documentclass[paper=a4,fontsize=11pt,oneside,open=any]{scrreprt}
\usepackage[brazil]{babel}
\usepackage{fontspec}
\setmainfont{Latin Modern Roman}
\setsansfont{Latin Modern Sans}
\setmonofont{Latin Modern Mono}
\usepackage[margin=25mm,includeheadfoot]{geometry}
\usepackage{microtype,amsmath,booktabs,longtable,tabularx,graphicx,siunitx,xurl,csquotes}
\sisetup{output-decimal-marker={,},group-separator={\,},group-minimum-digits=4}
\usepackage{scrlayer-scrpage}
\clearpairofpagestyles\ihead{Frente B: avaliação experimental}\ohead{COS480/UFRJ}\cfoot{\pagemark}
\usepackage[backend=biber,style=numeric,sorting=none]{biblatex}
\addbibresource{compartilhado/propostas-b.bib}
\usepackage[hidelinks]{hyperref}
\graphicspath{{../analise/entrega-2026-11-27/final-b/figuras/}}
\begin{document}
\begin{titlepage}
\centering\vspace*{25mm}
{\Large Construção de Banco de Dados — COS480/UFRJ\par}\vspace{12mm}
{\huge Avaliação experimental\par}\vspace{6mm}
{\Large Parte da Frente B para integração\par}\vspace{15mm}
{\large Programa congelado: entrega-programa-2026-11-27\par}\vspace{8mm}
{\small\texttt{d95acc612b7885e6d35839f15c227c1cd527fca0}\par}\vfill
\begin{minipage}{.85\linewidth}
Esta prévia verifica os fragmentos experimentais, suas tabelas e figuras.
O relatório técnico completo será integrado com a Frente A, incluindo sua
folha de rosto com todos os integrantes/DREs. A numeração desta prévia é
local. Revisão humana final pendente.
\end{minipage}\vfill
28 de novembro de 2026
\end{titlepage}
\tableofcontents
\input{tecnico/secoes/b-metodologia.tex}
\input{tecnico/secoes/b-modelos.tex}
\input{tecnico/secoes/b-resultados.tex}
\input{tecnico/secoes/b-sensibilidade.tex}
\input{tecnico/secoes/b-conclusoes.tex}
\input{tecnico/secoes/h-candidato.tex}
\appendix
\input{tecnico/secoes/b-apendice.tex}
\input{tecnico/secoes/h-apendice.tex}
\printbibliography
\end{document}
'''
        driver=driver.replace('../analise/entrega-2026-11-27/final-b/figuras/',art.joinpath('figuras').as_posix()+'/')
        # Os inputs de tabelas dos fragmentos mantêm a origem canônica; para
        # compilar uma reprodução, reescreva esses inputs em cópias temporárias.
        for fragment in fragments:
            content=fragment.read_text().replace('../analise/entrega-2026-11-27/final-b/',art.as_posix()+'/')
            copy=out/fragment.name;copy.write_text(content)
            driver=driver.replace('tecnico/secoes/'+fragment.name,copy.as_posix())
        filename=out/'previa-frente-b.tex';filename.write_text(driver)
        cache=Path('/tmp/cbd-frente-b-tex-cache');cache.mkdir(exist_ok=True)
        environment=dict(os.environ,TEXMFCACHE=str(cache),TEXMFVAR=str(cache))
        command=['latexmk','-norc','-lualatex','-halt-on-error','-interaction=nonstopmode','-outdir='+str(out),str(filename)]
        execution=subprocess.run(command,cwd=ROOT/'relatorios',env=environment,capture_output=True,text=True)
        (out/'compilacao.log').write_text(execution.stdout+execution.stderr)
        if execution.returncode:raise RuntimeError('Falha de compilação: '+str(out/'compilacao.log'))
        log=(out/'previa-frente-b.log').read_text(errors='replace')
        assert not re.search(r'(undefined references|Citation .* undefined|Reference .* undefined|Missing character:)',log),str(out/'previa-frente-b.log')
        warnings=[line for line in log.splitlines() if 'Overfull' in line]
        result['layout_warnings']=warnings
        info=subprocess.check_output(['pdfinfo',str(out/'previa-frente-b.pdf')],text=True)
        result['pages']=int(re.search(r'^Pages:\s+(\d+)',info,re.M)[1])
        result['pdf']=str(out/'previa-frente-b.pdf')
        (out/'pdfinfo.txt').write_text(info)
        subprocess.run(['pdftoppm','-r','90','-png',str(out/'previa-frente-b.pdf'),str(out/'pagina')],check=True,capture_output=True)
    (out/'validacao.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False,indent=2))
    print('Evidências:',out)

if __name__=='__main__':main()
