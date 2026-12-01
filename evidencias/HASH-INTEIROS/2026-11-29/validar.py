#!/usr/bin/env python3
"""Valide o único candidato de hash e compare com a rodada congelada preservada."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import platform
import statistics
import subprocess
import tarfile
import tempfile
import time

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT/'PrototipoIA/Implementacao'
BASE = 'd95acc612b7885e6d35839f15c227c1cd527fca0'
EVIDENCE = ROOT/'evidencias/HASH-INTEIROS/2026-11-29'
REFERENCE = ROOT/'evidencias/CONGELAMENTO/2026-11-27-entrega/full'
PREFIX = '/home/carlos/.local/cbd-deps/googletest-03597a01ee50ed33e9dfd640b249b4be3799d395'

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def rows(path):
    with path.open(newline='') as stream: return list(csv.DictReader(stream))

def check_resume(out, patch, identifier):
    assert (out/'implementacao.patch').read_bytes()==patch, 'Fontes mudaram; não reutilizar a rodada anterior'
    manifest=out/'full/manifesto.txt'
    if manifest.exists():
        recorded=dict(line.split(': ',1) for line in manifest.read_text().splitlines())
        assert recorded['commit']==identifier, 'Manifesto não identifica este candidato'
    acceptance=out/'aceitacao.json'
    if acceptance.exists():
        previous=json.loads(acceptance.read_text())
        assert previous['identifier']==identifier
        assert all(sha(ROOT/name)==h for name,h in previous['source_hashes'].items()), 'Fonte diferente da execução preservada'
        build=next(p['argv'][2] for p in previous['phases'] if p['phase']=='release-build')
        assert sha(Path(build)/'bancada')==previous['binary_sha256'], 'Binário mudou'

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--referencia',type=Path,default=REFERENCE)
    parser.add_argument('--retomar',action='store_true',help='Reutilizar fases concluídas, sem repetir bancada')
    parser.add_argument('--saida',type=Path,default=EVIDENCE/'validacao',help='Diretório novo, ou o existente com --retomar')
    args=parser.parse_args()
    reference=args.referencia.resolve()
    if not (reference/'resultados.csv').is_file():parser.error('--referencia deve apontar para full/ da rodada oficial')
    out=args.saida.resolve()
    out.mkdir(parents=True,exist_ok=args.retomar)
    phases=json.loads((out/'progresso.json').read_text()) if args.retomar else []
    if args.retomar:
        release=Path(next(p['argv'][2] for p in phases if p['phase']=='release-build'))
        command=next(p['argv'] for p in phases if p['phase']=='sanitize-configure')
        sanitize=Path(command[command.index('-B')+1])
    else:
        build_root=Path(tempfile.mkdtemp(prefix='cbd-hash-build-'))
        release=build_root/'release';sanitize=build_root/'sanitize'
    patch=subprocess.check_output(['git','diff',BASE,'--','PrototipoIA/Implementacao/src'],cwd=ROOT)
    identifier=BASE+'+hash-'+hashlib.sha256(patch).hexdigest()[:12]
    assert not subprocess.check_output(['git','ls-files','--others','--exclude-standard','--','PrototipoIA/Implementacao/src'],cwd=ROOT)
    if args.retomar:check_resume(out,patch,identifier)
    else:(out/'implementacao.patch').write_bytes(patch)
    env=os.environ|{'CBD_COMMIT':identifier,'ASAN_OPTIONS':'detect_leaks=0:halt_on_error=1',
                    'UBSAN_OPTIONS':'halt_on_error=1:print_stacktrace=1'}
    def run(name, command, extra=None):
        if args.retomar and any(p['phase']==name for p in phases):
            print(name+': reutilizado',flush=True)
            return
        command=list(map(str,command));print(name,flush=True);start=time.monotonic()
        with (out/(name+'.log')).open('w') as log:
            log.write(json.dumps(command,ensure_ascii=False)+'\n');log.flush()
            subprocess.run(command,cwd=SOURCE,env=env|(extra or {}),stdout=log,stderr=subprocess.STDOUT,check=True)
        phases.append({'phase':name,'argv':command,'seconds':round(time.monotonic()-start,3)})
        (out/'progresso.json').write_text(json.dumps(phases,ensure_ascii=False,indent=2)+'\n')
    run('release-configure',['cmake','-S',SOURCE,'-B',release,'-DCMAKE_BUILD_TYPE=Release',
        '-DCMAKE_REQUIRE_FIND_PACKAGE_GTest=TRUE','-DCMAKE_PREFIX_PATH='+PREFIX])
    run('release-build',['cmake','--build',release,'--parallel','2'])
    run('directed',[release/'testes','--gtest_filter=HashDomain.*'],{'CBD_TEST_DIR':'/tmp/cbd-hash-directed-final'})
    run('normal',['ctest','--test-dir',release,'--output-on-failure'],{'CBD_TEST_DIR':'/tmp/cbd-hash-normal-data'})
    run('python',['python3','-B','-m','unittest','discover','-s','tests/python','-v'],{'BUILD_DIR':str(release)})
    run('sanitize-configure',['cmake','-S',SOURCE,'-B',sanitize,'-DCMAKE_BUILD_TYPE=Debug',
        '-DCBD_SANITIZE=ON','-DCMAKE_REQUIRE_FIND_PACKAGE_GTest=TRUE','-DCMAKE_PREFIX_PATH='+PREFIX])
    run('sanitize-build',['cmake','--build',sanitize,'--target','testes','testes_memoria','--parallel','2'])
    run('sanitize',['ctest','--test-dir',sanitize,'--output-on-failure'],{'CBD_TEST_DIR':'/tmp/cbd-hash-sanitize-data'})
    full=out/'full'
    run('bancada',[release/'bancada','--escala','1','--politicas','lru,mru','--reps-min','3','--reps-max','10',
        '--tolerancia','0.05','--m-juncao','32','--m-selecao','2','--lote','1000','--saida',full])
    for name,tool in [('sqlite','reference.py'),('compare','compare.py'),('matrix','verificar_matriz.py'),('tables','tabelas.py')]:
        run(name,['python3','-I',SOURCE/'tools'/tool,full])
    inputs={}
    archive=reference.parent/'entradas-oficiais.tar.gz'
    with tarfile.open(archive) as packed:
        for folder in ('dados','lotes'):
            for path in sorted((full/folder).glob('*.csv')):
                name=str(path.relative_to(full))
                expected=hashlib.sha256(packed.extractfile(name).read()).hexdigest()
                assert sha(path)==expected,name
                inputs[name]=expected
    assert len(inputs)==26
    (out/'insumos.json').write_text(json.dumps({'official_archive_sha256':sha(archive),'inputs_sha256':inputs},ensure_ascii=False,indent=2)+'\n')
    assert 'ausentes: 0; divergências: 0' in (out/'compare.log').read_text()
    assert 'matriz: aprovada (0 falhas)' in (out/'matrix.log').read_text()
    assert 'skipped=' not in (out/'python.log').read_text(), 'Testes Python não devem ser pulados'
    measured=[r for r in rows(full/'resultados.csv') if r['status']=='ok']
    original=[r for r in rows(reference/'resultados.csv') if r['status']=='ok']
    fields=('politica','operacao','variante','algoritmo')
    def group(data):
        grouped={}
        for row in data: grouped.setdefault(tuple(row[k] for k in fields),{})[int(row['rep'])]=row
        return grouped
    a,b=group(original),group(measured)
    assert a.keys()==b.keys() and len(a)==168
    comparison=[]
    for key in sorted(a):
        common=sorted(a[key].keys()&b[key].keys())
        assert len(common)>=3,key
        # Coorte fixa 1/2/3 para parear caminhos e evitar misturar lotes adaptativos.
        paired=[1,2,3]
        for rep in paired:
            assert a[key][rep]['linhas']==b[key][rep]['linhas'] and a[key][rep]['checksum']==b[key][rep]['checksum'],(key,rep)
            assert b[key][rep]['flush_writes']=='0'
        oldr=statistics.median(int(a[key][rep]['leituras']) for rep in paired)
        newr=statistics.median(int(b[key][rep]['leituras']) for rep in paired)
        oldw=statistics.median(int(a[key][rep]['gravacoes']) for rep in paired)
        neww=statistics.median(int(b[key][rep]['gravacoes']) for rep in paired)
        before=statistics.median(int(a[key][rep]['leituras'])+int(a[key][rep]['gravacoes']) for rep in paired)
        after=statistics.median(int(b[key][rep]['leituras'])+int(b[key][rep]['gravacoes']) for rep in paired)
        comparison.append(dict(zip(fields,key))|{'reads_before':oldr,'reads_after':newr,'writes_before':oldw,'writes_after':neww,
            'total_before':before,'total_after':after,'delta':after-before,'pct':100*(after-before)/before if before else 0,'paired_reps':'1,2,3'})
    with (out/'comparacao.csv').open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(comparison[0]),lineterminator='\n');writer.writeheader();writer.writerows(comparison)
    assert all(r['flush_writes']=='0' for r in measured)
    convergence=[r for r in rows(full/'convergencia.csv') if r['parada']!='nao_executada']
    assert len(convergence)==168 and all(r['convergiu_io']=='sim' for r in convergence)
    stats=rows(full/'estatisticas.csv')
    for name,overflow,chain in [('aluno_h_dre',0,1),('inscricao_h_dre',0,1),('aluno_h_curso',549,5)]:
        matches=[r for r in stats if r['estrutura']==name+':hash']
        assert len(matches)==2 and all(int(r['overflow'])==overflow and int(r['cadeia_max'])==chain for r in matches),name
    reduced=out/'tuplas-reduzido'
    run('reduced-tuples',[release/'bancada','--rapido','--tuplas','--saida',reduced])
    run('reduced-sqlite',['python3','-I',SOURCE/'tools/reference.py',reduced,'--tuplas'])
    run('reduced-compare',['python3','-I',SOURCE/'tools/compare.py',reduced,'--tuplas'])
    assert 'ausentes: 0; divergências: 0' in (out/'reduced-compare.log').read_text()
    assert patch==subprocess.check_output(['git','diff',BASE,'--','PrototipoIA/Implementacao/src'],cwd=ROOT)
    source_hashes={str(p.relative_to(ROOT)):sha(p) for p in sorted((SOURCE/'src').rglob('*')) if p.suffix in ('.cpp','.hpp')}
    summary={'identifier':identifier,'base':BASE,'actual_git_head':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        'uncommitted_candidate':True,'source_hashes':source_hashes,'patch_sha256':hashlib.sha256(patch).hexdigest(),
        'full_rows':len(measured),'groups':168,'paired_reps':[1,2,3],
        'io_improvements':sum(r['delta']<0 for r in comparison),'io_regressions':sum(r['delta']>0 for r in comparison),
        'io_unchanged':sum(r['delta']==0 for r in comparison),'all_final_flush_zero':True,
        'time_not_converged':sum(r['convergiu_tempo']!='sim' for r in convergence),
        'sqlite_differences':0,'matrix_failures':0,'reduced_tuple_differences':0,
        'normal_tests':'CTest testes+testes_memoria','python_tests':'unittest sem skips','sanitizers':'ASan/UBSan; LSan desativado',
        'platform':platform.platform(),'binary_sha256':sha(release/'bancada'),'phases':phases,
        'promotion':'pending review','reference_results_sha256':sha(reference/'resultados.csv'),
        'reference_directory':str(reference),'validator_sha256':sha(Path(__file__))}
    (out/'aceitacao.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in summary.items() if k not in ('source_hashes','phases')},ensure_ascii=False,indent=2),flush=True)

if __name__=='__main__':main()
