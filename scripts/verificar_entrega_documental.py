#!/usr/bin/env python3
"""Confira relatórios, slides e evidências; aprovação humana permanece pendente."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile

from inventariar_frente_c import generate, FROZEN
from verificar_revisao_relatorios import verify as verify_supplement
from preparar_candidato_hash import generate as generate_hash, current_implementation
from preparar_revisao_final import generate as generate_revision
from verificar_lsan_evidencias import verify as verify_lsan

ROOT=Path(__file__).resolve().parents[1]
REPORTS=ROOT/'relatorios'

def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def run(args,**kwargs): return subprocess.check_output(args,text=True,**kwargs)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build-dir',type=Path,default=Path('build'))
    parser.add_argument('--saida',type=Path)
    parser.add_argument('--render',action='store_true')
    args=parser.parse_args()
    output=args.saida.resolve() if args.saida else Path(tempfile.mkdtemp(prefix='cbd-documentos-verificacao-'))
    if args.saida: output.mkdir(parents=True,exist_ok=False)
    build=(REPORTS/args.build_dir).resolve()
    implementation=current_implementation()
    lsan=verify_lsan()
    assert lsan==json.loads((ROOT/'evidencias/REVISAO_RELATORIOS/2026-11-30-fechamento/conferencia-lsan.json').read_text()),'Conferência LSan desatualizada'
    revision=generate_revision(output/'revisao-final')
    for path in (ROOT/'docs/revisao-final/gerado-revisao').iterdir():
        if path.is_file():
            assert path.read_bytes()==(output/'revisao-final'/path.name).read_bytes(),('Tabela da revisão diverge',path.name)
    supplemental = verify_supplement()
    (output/'sensibilidade-validacao.json').write_text(json.dumps(supplemental,ensure_ascii=False,indent=2)+'\n')
    generate_hash(output/'candidato-hash')
    hash_source=ROOT/'docs/revisao-final/gerado-hash'
    for path in hash_source.iterdir():
        if path.is_file() and path.suffix!='.pdf':
            assert path.read_bytes()==(output/'candidato-hash'/path.name).read_bytes(),('Candidato diverge da geração',path.name)
    current=generate(output/'inventario-c')
    assert current==json.loads((ROOT/'docs/frente-c/gerado/proveniencia.json').read_text())
    mappings={p.name:p for p in (ROOT/'docs/frente-c/gerado').iterdir() if p.is_file()}
    mappings.update({p.name:p for p in (REPORTS/'ia/fragmentos').iterdir() if p.is_file()})
    mappings['snapshot-b61b87b-implementacao.tar.gz']=ROOT/'docs/frente-c/bruto/snapshot-b61b87b-implementacao.tar.gz'
    for name,path in mappings.items(): assert path.read_bytes()==(output/'inventario-c'/name).read_bytes(),name
    subprocess.run(['python3','-B','scripts/gerar_figuras_slides.py','--saida',str(output/'figuras-slides')],cwd=ROOT,check=True,capture_output=True)
    for name in ('juncao.tsv','faixa.tsv','proveniencia.json','juncao.gp','faixa.gp'):
        assert (output/'figuras-slides'/name).read_bytes()==(REPORTS/'slides/figuras'/name).read_bytes(),name
    for name in ('juncao','faixa'):
        for kind,path in [('novo',output/'figuras-slides'/f'{name}.pdf'),('usado',REPORTS/'slides/figuras'/f'{name}.pdf')]:
            subprocess.run(['pdftoppm','-r','90','-singlefile','-png',str(path),str(output/f'{name}-{kind}')],check=True,capture_output=True)
        assert (output/f'{name}-novo.png').read_bytes()==(output/f'{name}-usado.png').read_bytes(),('PDF do gráfico diverge da geração',name)
    # A/B recompõem parâmetros, tabelas, inventários e referências contra fontes.
    with (output/'gate-tecnico.log').open('w') as log:
        subprocess.run(['python3','-B','scripts/verificar_relatorio_tecnico.py','--build-dir',str(build),
                        '--saida',str(output/'tecnico')],cwd=ROOT,stdout=log,stderr=subprocess.STDOUT,check=True)
    roster=json.loads((REPORTS/'compartilhado/integrantes.json').read_text())['integrantes']
    bib=(REPORTS/'compartilhado/referencias.bib').read_text()
    keys=set(re.findall(r'^@\w+\{([^,]+),',bib,re.M))
    content='\n'.join(p.read_text() for p in (REPORTS/'ia/secoes').glob('c-*.tex'))
    content+='\n'+(ROOT/'docs/frente-c/gerado/fontes.tex').read_text()
    content+='\n'+(ROOT/'docs/revisao-final/gerado-revisao/catalogo.tex').read_text()
    labels=re.findall(r'\\label\{([^}]+)\}',content)
    refs=re.findall(r'\\ref\{([^}]+)\}',content)
    assert len(labels)==len(set(labels)) and set(refs)<=set(labels)
    citations={k for group in re.findall(r'\\cite(?:\[[^\]]*\])*\{([^}]+)\}',content) for k in group.split(',')}
    assert citations<=keys
    assert all(case in content for case in ('IA-01','IA-02','IA-03','IA-04','IA-05','IA-06'))
    assert 'Não dispomos da primeira resposta literal' in content
    source_hashes={}
    documents={}
    for document in ('tecnico','ia','slides','exemplo','capa'):
        folder=build/document; pdf=folder/'main.pdf'
        pdf_at_start=digest(pdf)
        log=(folder/'main.log').read_text(errors='replace') if document!='capa' else ''
        errors=[line for line in log.splitlines() if re.search(r'(Overfull|Float too large|undefined references|Citation .* undefined|Reference .* undefined|Missing character:|Font shape .* undefined|multiply defined)',line)]
        assert not errors,(document,errors)
        info=run(['pdfinfo',str(pdf)]); fonts=run(['pdffonts',str(pdf)])
        embedded=re.findall(r'\s+(yes|no)\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$',fonts,re.M)
        assert embedded and all(f[0]=='yes' for f in embedded),document
        pages=int(re.search(r'^Pages:\s+(\d+)',info,re.M)[1])
        if document!='slides': assert '(A4)' in info,document
        else: assert '453.543 x 255.118' in info,info
        text=run(['pdftotext','-layout',str(pdf),'-'])
        assert text.count('\f')==pages,(document,'PDF mudou durante leitura ou contagem inconsistente')
        if document in ('tecnico','ia','slides','capa'):
            assert all(p['nome'] in text and p['dre'] in text for p in roster),document
            assert [text.index(p['nome']) for p in roster]==sorted(text.index(p['nome']) for p in roster)
        for suffix,value in [('texto',text),('pdfinfo',info),('fontes',fonts)]:
            (output/(document+'-'+suffix+'.txt')).write_text(value)
        if document=='capa':
            assert pages==1
            assert text==run(['pdftotext','-layout','-f','1','-l','1',str(build/'tecnico/main.pdf'),'-'])
        recorder=(folder/'main.fls').read_text() if document!='capa' else ''
        for filename in re.findall(r'^INPUT (.+)$',recorder,re.M):
            path=(REPORTS/filename).resolve()
            if path.is_relative_to(ROOT) and not path.is_relative_to(build) and path.suffix in ('.tex','.sty','.cpp','.pdf','.bib','.png'):
                assert path.stat().st_mtime_ns<=pdf.stat().st_mtime_ns,(document,'fonte mais nova que PDF',path)
                source_hashes[str(path.relative_to(ROOT))]=digest(path)
        documents[document]={'pages':pages,'sha256':digest(pdf),'text_sha256':hashlib.sha256(text.encode()).hexdigest(),
                             'embedded_fonts':True,'layout_errors':[]}
        if args.render:
            rendered=output/document; rendered.mkdir(exist_ok=True)
            subprocess.run(['pdftoppm','-r','90','-png',str(pdf),str(rendered/'pagina')],check=True,capture_output=True)
        assert digest(pdf)==pdf_at_start,(document,'PDF alterado durante a conferência; não sobrepor builds')
    # Biber e fontes de gráficos não constam necessariamente no recorder TeX.
    for pattern in ('compartilhado/*.bib','compartilhado/*.json','slides/figuras/*','ia/fragmentos/*','tecnico/figuras/a-*.dot'):
        for path in REPORTS.glob(pattern):
            if path.is_file(): source_hashes[str(path.relative_to(ROOT))]=digest(path)
    for path in [REPORTS/'Makefile',*sorted((ROOT/'scripts').glob('*.py')),
                 ROOT/'docs/frente-c/gerado/proveniencia.json',ROOT/'docs/frente-c/bruto/snapshot-b61b87b-implementacao.tar.gz']:
        source_hashes[str(path.relative_to(ROOT))]=digest(path)
    for record in current['sources'].values():
        source_hashes[record['path']]=record['sha256']
    source_hashes['docs/frente-c/PROMPTS_COMPLEMENTARES.md']=digest(ROOT/'docs/frente-c/PROMPTS_COMPLEMENTARES.md')
    for base in [ROOT/'docs/revisao-final/gerado-hash',ROOT/'docs/revisao-final/gerado-revisao',ROOT/'evidencias/HASH-INTEIROS/2026-11-29']:
        for path in base.rglob('*'):
            if path.is_file():source_hashes[str(path.relative_to(ROOT))]=digest(path)
    supplement_root = ROOT/'evidencias/REVISAO_RELATORIOS'
    for path in [ROOT/'scripts/sensibilidade_relatorios.cpp',
                 *sorted((supplement_root/'2026-11-29-correcao/sensibilidade').glob('*')),
                 supplement_root/'2026-11-29/contagem_hash.py',
                 supplement_root/'2026-11-29/contagem-analitica.json']:
        if path.is_file(): source_hashes[str(path.relative_to(ROOT))]=digest(path)
    source_hashes.update(lsan['evidence_sha256'])
    result={'frozen_program':FROZEN,'implementation_unchanged':implementation['kind']=='reference',
            'documented_implementation':implementation,'implementation_matches_evidence':True,'new_motor_execution':False,
            'documents':documents,'sources_sha256':dict(sorted(source_hashes.items())),
            'historical_sources_checked':len(current['sources']),'ia_references_resolved':len(refs),
            'ia_citation_keys':sorted(citations),'supplemental_study':supplemental,'revision_tables':revision,'leak_validation':lsan,
            'human_review':'pending','submission_approved':False}
    assert all(digest(ROOT/name)==value for name,value in source_hashes.items()), 'Fonte mudou durante conferência'
    (output/'validacao.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'documents':documents,'sources':len(source_hashes),'human_review':'pending'},ensure_ascii=False,indent=2))
    print('Evidências:',output)

if __name__=='__main__': main()
