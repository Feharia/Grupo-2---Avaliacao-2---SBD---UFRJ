#!/usr/bin/env python3
"""Confira candidato preservado e gere comparação documental, sem executar o SBD."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import statistics
import subprocess
import tempfile

import preparar_frente_b as b

ROOT=Path(__file__).resolve().parents[1]
E=ROOT/'evidencias/HASH-INTEIROS/2026-11-29'
BASE=ROOT/'evidencias/CONGELAMENTO/2026-11-27-entrega/full'
KEY=('politica','operacao','variante','algoritmo')

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def read(path):
    with path.open(newline='') as f:return list(csv.DictReader(f))

def current_implementation(code_root=ROOT):
    accepted=json.loads((E/'validacao/aceitacao.json').read_text())
    prefix='PrototipoIA/Implementacao/'
    candidate=accepted['source_hashes']
    git_bytes=lambda n:subprocess.check_output(['git','show',accepted['base']+':'+n],cwd=ROOT)
    frozen={name:hashlib.sha256(git_bytes(name)).hexdigest() for name in candidate}
    actual={str(p.relative_to(code_root)):sha(p) for p in (code_root/prefix/'src').rglob('*') if p.suffix in ('.cpp','.hpp')}
    if actual==frozen:kind,identifier='reference',accepted['base']
    else:
        assert actual==candidate,'Implementação não corresponde à referência nem ao candidato testado'
        kind,identifier='candidate',accepted['identifier']
    names=subprocess.check_output(['git','ls-tree','-r','--name-only',accepted['base'],'--',prefix+'tests'],cwd=ROOT,text=True).splitlines()
    expected_tests={n:hashlib.sha256(git_bytes(n)).hexdigest() for n in names if Path(n).suffix in ('.cpp','.hpp','.py')}
    if kind=='candidate':expected_tests[prefix+'tests/test_hash_domain.cpp']=sha(E/'fontes/test_hash_domain.cpp')
    actual_tests={str(p.relative_to(code_root)):sha(p) for p in (code_root/prefix/'tests').rglob('*') if p.suffix in ('.cpp','.hpp','.py')}
    assert actual_tests==expected_tests,'Fontes de teste diferentes da versão identificada'
    tools=subprocess.check_output(['git','ls-tree','-r','--name-only',accepted['base'],'--',prefix+'tools'],cwd=ROOT,text=True).splitlines()
    expected_tools={n:hashlib.sha256(git_bytes(n)).hexdigest() for n in tools}
    actual_tools={str(p.relative_to(code_root)):sha(p) for p in (code_root/prefix/'tools').rglob('*')
                  if p.is_file() and '__pycache__' not in p.parts}
    assert actual_tools==expected_tools,'Auxiliares de bancada diferentes da referência validada'
    for name in ('CMakeLists.txt','Makefile'):
        assert (code_root/prefix/name).read_bytes()==git_bytes(prefix+name),'Build do motor mudou'
    return {'kind':kind,'identifier':identifier,'source_files':len(actual),'tests_source_match':True,'benchmark_tools_match':True}

def inspect():
    files=json.loads((E/'ARQUIVOS.json').read_text())
    assert all(sha(E/name)==h for name,h in files.items()),'Evidência mudou após registro'
    accepted=json.loads((E/'validacao/aceitacao.json').read_text())
    assert sha(E/'validacao/implementacao.patch')==accepted['patch_sha256']
    assert sha(BASE/'resultados.csv')==accepted['reference_results_sha256']
    modified={'PrototipoIA/Implementacao/src/layer3/'+n for n in ('structures.cpp','structures.hpp')}
    for name,h in accepted['source_hashes'].items():
        if name in modified:assert sha(E/'fontes'/Path(name).name)==h
        else:assert hashlib.sha256(subprocess.check_output(['git','show',accepted['base']+':'+name],cwd=ROOT)).hexdigest()==h
    with tempfile.TemporaryDirectory(prefix='cbd-hash-patch-check-') as temp:
        work=Path(temp)
        for name in modified:
            p=work/name;p.parent.mkdir(parents=True,exist_ok=True)
            p.write_bytes(subprocess.check_output(['git','show',accepted['base']+':'+name],cwd=ROOT))
        subprocess.run(['git','apply',str(E/'validacao/implementacao.patch')],cwd=work,check=True,capture_output=True)
        for name in modified:assert sha(work/name)==accepted['source_hashes'][name]
    old=read(BASE/'resultados.csv');new=read(E/'validacao/full/resultados.csv')
    def group(data):
        result={}
        for row in data:
            if row['status']=='ok':result.setdefault(tuple(row[k] for k in KEY),{})[int(row['rep'])]=row
        return result
    a,c=group(old),group(new)
    assert a.keys()==c.keys() and len(c)==168
    compare={tuple(r[k] for k in KEY):r for r in read(E/'validacao/comparacao.csv')}
    result=[];checked=0
    for key in sorted(c):
        first=c[key][1]
        values=[]
        for collection in (a,c):
            sample=[collection[key][i] for i in (1,2,3)]
            values.append(tuple(statistics.median(int(r[k]) for r in sample) for k in ('leituras','gravacoes')))
            values[-1]+= (statistics.median(int(r['leituras'])+int(r['gravacoes']) for r in sample),)
        before,after=values
        for i in (1,2,3):
            assert all(a[key][i][k]==c[key][i][k] for k in ('linhas','checksum'))
            assert int(c[key][i]['leituras'])<=int(a[key][i]['leituras']) and int(c[key][i]['gravacoes'])<=int(a[key][i]['gravacoes'])
            checked+=1
        saved=compare[key]
        for column,value in zip(('reads_before','writes_before','total_before','reads_after','writes_after','total_after'),before+after):
            assert float(saved[column])==value,(key,column)
        result.append(first|{'n':'3','leituras_mediana':after[0],'gravacoes_mediana':after[1],
            'total_mediana':after[2],'estimado_transf_mediana':statistics.median(float(c[key][i]['estimado_transf']) for i in (1,2,3)),
            'before_r':before[0],'before_w':before[1],'before_t':before[2],'delta':after[2]-before[2]})
    assert checked==504 and sum(r['delta']<0 for r in result)==16 and sum(r['delta']>0 for r in result)==0
    inputs=json.loads((E/'validacao/insumos.json').read_text())
    assert len(inputs['inputs_sha256'])==26 and sha(BASE.parent/'entradas-oficiais.tar.gz')==inputs['official_archive_sha256']
    # Reexpressão documental das mesmas fórmulas, com as estatísticas novas.
    saved=b.SOURCE
    try:b.SOURCE=E/'validacao/full';models=b.audit_models(result)
    finally:b.SOURCE=saved
    return accepted,result,models

def generate(out):
    accepted,records,models=inspect()
    out.mkdir(parents=True,exist_ok=False)
    values=[]
    for row in records:
        values.append(list(b.scenario(row))+[b.num(row[k]) for k in ('before_r','before_w','leituras_mediana','gravacoes_mediana','total_mediana')]+[b.num(row['estimado_transf_mediana'],1),b.num(row['delta'])])
    b.longtable(out/'h-completa.tex','Candidato versus referência: mesmas repetições 1, 2 e 3. Valores em transferências de blocos; subscritos 0/1 identificam referência/candidato.',
        'h:tab-completa','llllrrrrrrr',['Op.','Arr.','Alg.','Pol.',r'$R_0$',r'$W_0$',r'$R_1$',r'$W_1$',r'$T_1$',r'$\widehat T_1$',r'$\Delta T$'],values)
    selected=[r for r in records if r['politica']=='LRU' and r['delta']<0]
    assert len(selected)==8
    b.longtable(out/'h-destaques.tex','As oito configurações LRU com redução; em MRU os mesmos oito casos também melhoram. As demais 152 combinações não mudam.',
        'h:tab-destaques','lllrrr',['Op.','Arr.','Alg.',r'$T_0$',r'$T_1$',r'$\Delta$ (\%)'],
        [list(b.scenario(r))[:3]+[b.num(r['before_t']),b.num(r['total_mediana']),b.num(100*r['delta']/r['before_t'],2)] for r in selected])
    labels={('j_mestre_detalhe','bnl'):'GG Hash/Hash, BNL',('j_mestre_detalhe','sort_merge'):'GG Hash/Hash, SM',
            ('j_mestre_detalhe','hash'):'GG Hash/Hash, PH',('sel_pt_dre',''):'DRE =, Hash',('sel_rg_curso_alta',''):'curso 50%, Cl.Hash'}
    points=[r for r in selected if (r['operacao'],r['algoritmo']) in labels]
    with (out/'h-dados.tsv').open('w') as f:
        f.write('caso\tantes\tdepois\tlinha\n')
        for i,r in enumerate(points):f.write(f"{labels[r['operacao'],r['algoritmo']]}\t{r['before_t']}\t{r['total_mediana']}\t{i}\n")
    gp='''reset
set encoding utf8
set terminal pdfcairo enhanced color size 6.2992in,3.1496in font "Latin Modern Roman,9.5"
set output "h-custos.pdf"
set datafile separator "\\t"
set border 3
set tics nomirror
set logscale x
set xrange [250:200000]
set yrange [4.6:-0.6]
set grid xtics lc rgb "#dddddd"
set lmargin at screen 0.34
set rmargin at screen 0.97
set bmargin at screen 0.25
set tmargin at screen 0.96
set xlabel "Transferências por operação (lote de 1000 em DRE)"
set key at screen 0.56,0.03 center bottom horizontal
plot "h-dados.tsv" every ::1 using 2:4:yticlabels(1) with points pt 7 ps 0.8 lc rgb "#0072B2" title "Referência", \\
     "h-dados.tsv" every ::1 using 3:4 with points pt 5 ps 0.8 lc rgb "#D55E00" title "Candidato"
unset output
'''
    (out/'h-custos.gp').write_text(gp)
    subprocess.run(['gnuplot','h-custos.gp'],cwd=out,check=True,capture_output=True)
    subprocess.run(['pdftoppm','-r','90','-singlefile','-png','h-custos.pdf','h-custos'],cwd=out,check=True,capture_output=True)
    (out/'modelos.json').write_text(json.dumps(models,ensure_ascii=False,indent=2)+'\n')
    body=(E/'fontes/structures.cpp').read_text().splitlines()
    first=next(i for i,line in enumerate(body) if 'detail::static_hash_bucket' in line)
    (out/'h-helper.cpp').write_text('\n'.join(body[first:first+10])+'\n')
    manifest={'candidate':accepted['identifier'],'base':accepted['base'],'patch_sha256':accepted['patch_sha256'],
        'source_manifest_sha256':sha(E/'ARQUIVOS.json'),'paired_rows':504,'groups':168,
        'io_improvements':16,'io_unchanged':152,'io_regressions':0,'models_reexpressed':len(models),
        'new_motor_execution':False,'human_review':'pending','generator_sha256':sha(Path(__file__))}
    (out/'proveniencia.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(manifest,ensure_ascii=False,indent=2))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--saida',required=True,type=Path)
    generate(parser.parse_args().saida.resolve())
