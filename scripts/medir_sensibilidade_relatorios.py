#!/usr/bin/env python3
"""Meça chunk/M na implementação congelada; preserve a rodada oficial."""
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

ROOT = Path(__file__).resolve().parents[1]
FROZEN = 'd95acc612b7885e6d35839f15c227c1cd527fca0'
SOURCE = ROOT / 'PrototipoIA/Implementacao'
OFFICIAL = ROOT / 'evidencias/CONGELAMENTO/2026-11-27-entrega'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def read_rows(path):
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--saida', type=Path, required=True)
    args = parser.parse_args()
    out = args.saida.resolve()
    out.mkdir(parents=True, exist_ok=False)
    work = Path(tempfile.mkdtemp(prefix='cbd-sensibilidade-relatorios-'))
    snapshot=work/'source';snapshot.mkdir()
    archive_source=work/'fonte-congelada.tar'
    with archive_source.open('wb') as stream:
        subprocess.run(['git','archive',FROZEN,'PrototipoIA/Implementacao'],cwd=ROOT,stdout=stream,check=True)
    subprocess.run(['tar','-xf',archive_source,'-C',snapshot],check=True)
    source=snapshot/'PrototipoIA/Implementacao'
    commands = []
    def run(name, command):
        command = list(map(str, command))
        commands.append({'name': name, 'argv': command})
        print(name, flush=True)
        with (out / (name+'.log')).open('w') as log:
            subprocess.run(command, cwd=ROOT, stdout=log, stderr=subprocess.STDOUT, check=True,
                           env=os.environ | {'CBD_COMMIT': FROZEN})
    build = work / 'build'
    run('configure', ['cmake', '-S', source, '-B', build, '-DCMAKE_BUILD_TYPE=Release'])
    run('build', ['cmake', '--build', build, '--target', 'cbd_motor', '--parallel', '2'])
    exe = work / 'sensibilidade'
    run('driver-build', ['c++', '-std=c++20', '-O3', '-DNDEBUG', '-Wall', '-Wextra', '-Wpedantic',
        '-I'+str(source/'src'), '-DCBD_BENCH_SOURCE="'+str(source/'src/layer1/bench.cpp')+'"',
        '-DCBD_FLAGS="Release supplemental driver"', ROOT/'scripts/sensibilidade_relatorios.cpp',
        build/'libcbd_motor.a', '-o', exe])
    data = work / 'run'
    (data/'lotes').mkdir(parents=True)
    archive = OFFICIAL/'entradas-oficiais.tar.gz'
    with tarfile.open(archive) as packed:
        for rep in range(1,4):
            name = f'lotes/sel_pt_dre_{rep}.csv'
            (data/name).write_bytes(packed.extractfile(name).read())
    run('measure', [exe, data])
    # A geração oficial reutilizada deve produzir exatamente as mesmas seis bases.
    inputs = {}
    with tarfile.open(archive) as packed:
        for path in sorted((data/'dados').glob('*.csv')):
            name = 'dados/'+path.name
            expected = hashlib.sha256(packed.extractfile(name).read()).hexdigest()
            assert sha(path) == expected, name
            inputs[name] = expected
        for path in sorted((data/'lotes').glob('*.csv')):
            inputs['lotes/'+path.name] = sha(path)
    official = [r for r in read_rows(OFFICIAL/'full/resultados.csv') if r['status']=='ok']
    lookup = {(r['politica'],r['operacao'],r['variante'],r['algoritmo'],r['rep']):r for r in official}
    rows = read_rows(data/'resultados.csv')
    assert len(rows)==48
    controls = 0
    groups = {}
    for row in rows:
        key = tuple(row[k] for k in ('politica','operacao','variante','algoritmo','rep'))
        ref = lookup[key]
        assert row['status']=='ok' and row['linhas']==ref['linhas'] and row['checksum']==ref['checksum'],key
        assert int(row['flush_writes'])==0,key
        control = row['chunk']=='16' or (row['operacao']=='sel_pt_dre' and row['m']=='2')
        if control:
            for metric in ('leituras','gravacoes'):
                assert row[metric]==ref[metric],(key,metric,row[metric],ref[metric])
            controls += 1
        groups.setdefault(tuple(row[k] for k in ('politica','operacao','variante','m','chunk')), []).append(row)
    assert controls==18 and len(groups)==16
    summary=[]
    for key, repetitions in sorted(groups.items()):
        assert len(repetitions)==3
        summary.append(dict(zip(('politica','operacao','variante','m','chunk'),key)) | {
            'reps':3,'leituras_mediana':statistics.median(int(r['leituras']) for r in repetitions),
            'leituras_min':min(int(r['leituras']) for r in repetitions),
            'leituras_max':max(int(r['leituras']) for r in repetitions),
            'gravacoes_mediana':statistics.median(int(r['gravacoes']) for r in repetitions),
            'frames_used':repetitions[0]['frames_used'],'dir_frames':repetitions[0]['dir_frames']})
    (out/'resultados.csv').write_bytes((data/'resultados.csv').read_bytes())
    (out/'resumo.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    manifest={'frozen_program':FROZEN,'implementation_unchanged':True,'new_motor_execution':True,
        'study':'Sensibilidade posterior à revisão; não substitui a rodada oficial',
        'replications':'Três operações/lotes pareados na mesma base; não são três bases independentes',
        'row_checksum_matches_sqlite_validated_official':48,'io_controls_match_official':controls,
        'all_final_flush_zero':True,'new_rows':48,'groups':16,'inputs_sha256':inputs,
        'official_inputs_sha256':sha(archive),'official_results_sha256':sha(OFFICIAL/'full/resultados.csv'),
        'source_archive_sha256':sha(archive_source),'source_snapshot':'git archive '+FROZEN,
        'driver_sha256':sha(ROOT/'scripts/sensibilidade_relatorios.cpp'),
        'runner_sha256':sha(Path(__file__)),'binary_sha256':sha(exe),'work_dir':str(work),
        'platform':platform.platform(),'compiler':subprocess.check_output(['c++','--version'],text=True),
        'commands':commands,'timing_inference':False,'human_review':'pending'}
    (out/'manifesto.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'new_rows':48,'groups':16,'controls':controls,'saida':str(out)},indent=2))

if __name__=='__main__':
    main()
