#!/usr/bin/env python3
"""Extraia evidências históricas de C; sem compilar ou executar o motor."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
FROZEN = 'd95acc612b7885e6d35839f15c227c1cd527fca0'
BASELINE = 'b61b87b4c3363e84eb199a21afaaee063a74e775'
PREFIX = 'PrototipoIA/Implementacao/'
SOURCES = {
 'E01': PREFIX+'PROMPTS.md',
 'E02': 'docs/cbd001/CONTRATO_E_RASTREABILIDADE.md',
 'E03': 'evidencias/CBD-001/2026-11-12-normativa-AqCN94/final-red-baseline.log',
 'E04': 'evidencias/CBD-001/2026-11-12-normativa-AqCN94/full-release-cases.log',
 'E05': 'evidencias/CBD-001/2026-11-12-normativa-AqCN94/full-sanitizers-cases.log',
 'E06': 'evidencias/CBD-001/2026-11-12-green-voCJqx/validated-review-oracle.log',
 'E07': 'evidencias/CBD-001/2026-11-12-green-voCJqx/confirmacao/resumo.json',
 'E08': 'evidencias/PR-19/2026-11-22-slot-prefetch/red.log',
 'E09': 'evidencias/PR-19/2026-11-22-slot-prefetch/green.log',
 'E10': 'evidencias/PR-19/2026-11-22-sort-merge-variavel/red.log',
 'E11': 'evidencias/PR-19/2026-11-22-sort-merge-variavel/green.log',
 'E12': 'evidencias/PR-19/2026-11-22-bnl/red.log',
 'E13': 'evidencias/PR-19/2026-11-22-bnl/green.log',
 'E14': 'evidencias/PR-19/2026-11-22-bnl/green-memory.log',
 'E15': 'evidencias/CONGELAMENTO/2026-11-23-correcoes/ocupacao-cpp-red.log',
 'E16': 'evidencias/CONGELAMENTO/2026-11-23-correcoes/ocupacao-cpp-green.log',
 'E17': 'evidencias/CONGELAMENTO/2026-11-23-correcoes/manutencao-red.log',
 'E18': 'evidencias/CONGELAMENTO/2026-11-23-correcoes/make-maintenance.log',
 'E19': 'evidencias/PR-19/2026-11-22-io-main/decomposicao-pontuais.csv',
 'E20': 'evidencias/CONGELAMENTO/2026-11-27-entrega/aceitacao.json',
 'E21': 'docs/frente-a/gerado/inventario.json',
 'E22': 'evidencias/CBD-001/2026-11-12-normativa-AqCN94/README.md',
 'E23': 'evidencias/PR-19/2026-11-22-slot-prefetch/README.md',
 'E24': 'evidencias/PR-19/2026-11-22-sort-merge-variavel/README.md',
 'E25': 'evidencias/PR-19/2026-11-22-bnl/README.md',
 'E26': 'evidencias/CONGELAMENTO/2026-11-23-correcoes/README.md',
 'E27': 'evidencias/PR-19/2026-11-22-io-main/README.md',
 'E28': 'evidencias/CBD-001/2026-11-12-green-voCJqx/README.md',
}

def git(*args):
    return subprocess.check_output(['git', *args],cwd=ROOT)

def source(revision, relative):
    return git('show', revision+':'+PREFIX+relative).decode()

def fragment(text, needle, count):
    lines=text.splitlines(); index=next(i for i,line in enumerate(lines) if needle in line)
    return '\n'.join(lines[index:index+count])+'\n',index+1

def latex(text):
    symbols={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}
    return ''.join(symbols.get(c,c) for c in text)

def generate(output):
    output.mkdir(parents=True,exist_ok=False)
    records={key:{'path':path,'sha256':hashlib.sha256((ROOT/path).read_bytes()).hexdigest(),
                  'checked_by':'Codex; conferência documental, não aprovação humana'} for key,path in SOURCES.items()}
    read=lambda key:(ROOT/SOURCES[key]).read_text(errors='replace')
    assert '13 FAILED TESTS' in read('E03')
    assert '[  PASSED  ] 59 tests.' in read('E04') and '[  PASSED  ] 59 tests.' in read('E05')
    assert 'PASS 2500 cases; valid=1045 impossible=1455' in read('E06')
    for red,green,n,passed in [('E08','E09',2,2),('E10','E11',3,3),('E12','E13',2,3),('E15','E16',6,6)]:
        assert f'{n} FAILED TESTS' in read(red),red
        assert re.search(r'\[\s+PASSED\s+\]\s+'+str(passed)+r' tests?\.',read(green)),green
    assert '4860 B' in read('E14') and '5002 B' in read('E14')
    acceptance=json.loads(read('E20'))
    assert acceptance['commit']==FROZEN and acceptance['full_rows']==697 and acceptance['combinations']==168
    assert acceptance['required_missing']==acceptance['sqlite_missing']==acceptance['sqlite_different']==0
    fragments={}
    for name,revision,path,needle,count in [
        ('bplus-antes',BASELINE,'src/layer3/bplus.cpp','if (check_occupancy && !meta_.root_is_leaf',2),
        ('bplus-depois',FROZEN,'src/layer3/bplus.cpp','if (check_occupancy && !meta_.root_is_leaf',2),
        ('slot-antes','f817771','src/layer3/page.cpp','const Slot s = slot_at(p, i);',4),
        ('slot-depois','2f0148c','src/layer3/page.cpp','const Slot s = slot_at(p, i);',4),
    ]:
        value,line=fragment(source(revision,path),needle,count)
        (output/(name+'.cpp')).write_text(value)
        fragments[name]={'commit':git('rev-parse',revision).decode().strip(),'path':PREFIX+path,
                         'first_line':line,'lines':count,'sha256':hashlib.sha256(value.encode()).hexdigest()}
    patch=git('diff','2f0148c^','2f0148c','--',PREFIX+'src/layer3/page.cpp',PREFIX+'src/layer4/buffer_pool.cpp')
    (output/'slot-prefetch.patch').write_bytes(patch)
    archive=output/'snapshot-b61b87b-implementacao.tar.gz'
    subprocess.run(['git','archive','--format=tar.gz','--output='+str(archive),BASELINE,PREFIX.rstrip('/')],cwd=ROOT,check=True)
    # Oito prompts transcritos no documento histórico; não são exportação integral.
    prompts=[]
    for line in read('E01').splitlines():
        match=re.match(r'^(?:\d+\. )?\s*> (.*)',line)
        if match: prompts.append(match[1])
    assert len(prompts)==8,len(prompts)
    (output/'prompts.tex').write_text('\n'.join('\\paragraph{Prompt '+str(i)+'}\\begin{quote}'+latex(p)+'\\end{quote}' for i,p in enumerate(prompts,1))+'\n')
    result={'frozen_program':FROZEN,'first_preserved_snapshot':BASELINE,
            'first_literal_ai_response_available':False,'sources':records,'fragments':fragments,
            'archive_sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),
            'historical_assertions_checked':{'bplus_red_failed':13,'bplus_green_passed':59,'slot_prefetch_red_failed':2,
                'sort_merge_red_failed':3,'bnl_red_failed':2,'occupancy_red_failed':6,'exploratory_cases':2500},
            'transcribed_prompts':8,'new_motor_execution':False,'human_review':'pending'}
    (output/'proveniencia.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    rows=['\\begin{longtable}{@{}p{9mm}p{144mm}@{}}','\\caption{Localizadores das evidências históricas. Os identificadores E01--E28 são usados nos casos.}\\label{c:fontes}\\\\',
          '\\toprule ID & Caminho relativo à raiz do repositório \\\\ \\midrule\\endfirsthead',
          '\\toprule ID & Caminho \\\\ \\midrule\\endhead']
    rows += [key+' & \\path{'+path+'} \\\\' for key,path in SOURCES.items()]
    rows += ['\\bottomrule','\\end{longtable}']
    (output/'fontes.tex').write_text('\n'.join(rows)+'\n')
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--saida',type=Path,required=True)
    args=parser.parse_args()
    record=generate(args.saida.resolve())
    print('Fontes:',len(record['sources']),'prompts:',record['transcribed_prompts'],'execuções novas do motor: nenhuma')
