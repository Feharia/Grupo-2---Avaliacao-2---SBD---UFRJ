#!/usr/bin/env python3
"""Valide o runtime LSan e a suíte candidata; preserve logs em diretório novo."""
import argparse
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import tempfile
import xml.etree.ElementTree as ET

from preparar_candidato_hash import current_implementation

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--saida', type=Path)
    parser.add_argument('--controles-apenas', action='store_true')
    args = parser.parse_args()
    default = ROOT/'evidencias/REVISAO_RELATORIOS'/datetime.now().strftime('%Y-%m-%d-lsan-%H%M%S')
    out = (args.saida or default).resolve()
    out.mkdir(parents=True, exist_ok=False)
    work = Path(tempfile.mkdtemp(prefix='cbd-lsan-entrega-'))
    env = os.environ | {'ASAN_OPTIONS': 'detect_leaks=1:halt_on_error=1',
                        'UBSAN_OPTIONS': 'halt_on_error=1:print_stacktrace=1',
                        'LSAN_OPTIONS': 'exitcode=23'}
    report = {'implementation': current_implementation(), 'platform': platform.platform(),
              'environment': {k: env[k] for k in ('ASAN_OPTIONS', 'UBSAN_OPTIONS', 'LSAN_OPTIONS')},
              'source_hashes': {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                               for p in (ROOT/'PrototipoIA/Implementacao').rglob('*')
                               if p.is_file() and p.suffix in ('.cpp', '.hpp') and
                               ('src' in p.relative_to(ROOT/'PrototipoIA/Implementacao').parts[:1]
                                or 'tests' in p.relative_to(ROOT/'PrototipoIA/Implementacao').parts[:1])},
              'phases': [], 'status': 'in_progress', 'evidence_dir': str(out)}

    def save():
        (out/'resultado.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n')

    def run(name, argv, extra=None):
        argv = list(map(str, argv))
        print(name, flush=True)
        with (out/(name+'.log')).open('w') as log:
            log.write(json.dumps(argv, ensure_ascii=False)+'\n'); log.flush()
            process = subprocess.run(argv, cwd=ROOT, env=env | (extra or {}),
                                     stdout=log, stderr=subprocess.STDOUT)
        report['phases'].append({'name': name, 'argv': argv, 'returncode': process.returncode})
        save()
        return process.returncode

    programs = {'limpo': 'int main() { return 0; }\n',
                'vazamento': '#include <cstdlib>\n__attribute__((noinline)) void leak() { '
                'void* p = std::malloc(1337); asm volatile("" : : "r"(p) : "memory"); }\n'
                'int main() { leak(); }\n'}
    checks = {}
    for name, source in programs.items():
        path = out/(name+'.cpp'); path.write_text(source)
        binary = work/name
        if run(name+'-build', ['g++', '-g', '-O1', '-fsanitize=address,undefined',
                              '-fno-omit-frame-pointer', path, '-o', binary]):
            report['status'] = 'control_build_failed'; save(); return 2
        checks[name] = run(name, [binary])
    if not (checks['limpo'] == 0 and checks['vazamento'] == 23 and
            'LeakSanitizer: detected memory leaks' in (out/'vazamento.log').read_text()):
        report['status'] = 'runtime_unavailable'; save()
        print(f'Runtime indisponível; confira os controles em {out}. Não é diagnóstico do projeto.')
        return 2
    report['runtime_validated'] = True
    if args.controles_apenas:
        report['status'] = 'controls_passed'; save(); return 0
    build = work/'build'
    configure = ['cmake', '-S', ROOT/'PrototipoIA/Implementacao', '-B', build,
                 '-DCMAKE_BUILD_TYPE=Debug', '-DCBD_SANITIZE=ON',
                 '-DCMAKE_REQUIRE_FIND_PACKAGE_GTest=TRUE']
    prefix = Path.home()/'.local/cbd-deps/googletest-03597a01ee50ed33e9dfd640b249b4be3799d395'
    if prefix.is_dir(): configure.append('-DCMAKE_PREFIX_PATH='+str(prefix))
    if run('configure', configure) or run('build', ['cmake', '--build', build, '--target',
                                                 'testes', 'testes_memoria', '--parallel', '2']):
        report['status'] = 'project_build_failed'; save(); return 2
    report['suites'] = {}
    for executable, expected in [('testes', 108), ('testes_memoria', 11)]:
        binary = build/executable; xml = out/(executable+'.xml')
        code = run(executable, [binary, '--gtest_output=xml:'+str(xml)],
                   {'CBD_TEST_DIR': str(work/('dados-'+executable))})
        if code:
            report['status'] = 'project_tests_failed'; save(); return 3
        tree = ET.parse(xml).getroot()
        assert int(tree.get('tests')) == expected
        assert all(int(tree.get(k, '0')) == 0 for k in ('failures', 'errors', 'disabled'))
        report['suites'][executable] = {'cases': expected, 'returncode': code,
            'binary_sha256': hashlib.sha256(binary.read_bytes()).hexdigest()}
    assert report['implementation'] == current_implementation()
    report['status'] = 'passed'; save()
    print(f'119 casos C++ aprovados com ASan/UBSan/LSan. Evidências: {out}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
