#!/usr/bin/env python3
"""Confira a execução externa preservada de LSan, sem executar testes novamente."""
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET

from preparar_candidato_hash import current_implementation

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT/'evidencias/REVISAO_RELATORIOS/2026-11-30-lsan-153652'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify(evidence=EVIDENCE):
    result = json.loads((evidence/'resultado.json').read_text())
    assert result['status'] == 'passed' and result['runtime_validated'] is True
    assert result['implementation'] == current_implementation()
    assert result['environment'] == {
        'ASAN_OPTIONS': 'detect_leaks=1:halt_on_error=1',
        'UBSAN_OPTIONS': 'halt_on_error=1:print_stacktrace=1',
        'LSAN_OPTIONS': 'exitcode=23'}
    source_files = {str(p.relative_to(ROOT)) for folder in ('src', 'tests')
                    for p in (ROOT/'PrototipoIA/Implementacao'/folder).rglob('*')
                    if p.is_file() and p.suffix in ('.cpp', '.hpp')}
    assert set(result['source_hashes']) == source_files
    assert all(sha(ROOT/name) == expected for name, expected in result['source_hashes'].items())
    phases = {p['name']: p for p in result['phases']}
    assert len(phases) == len(result['phases']) == 8
    for name in ('limpo-build', 'limpo', 'vazamento-build', 'configure', 'build', 'testes', 'testes_memoria'):
        assert phases[name]['returncode'] == 0
    assert phases['vazamento']['returncode'] == 23
    for name, phase in phases.items():
        first_line = (evidence/(name+'.log')).read_text().splitlines()[0]
        assert json.loads(first_line) == phase['argv']
    leak = (evidence/'vazamento.log').read_text()
    assert 'LeakSanitizer: detected memory leaks' in leak and '1337 byte(s)' in leak
    assert 'fatal error' not in (evidence/'limpo.log').read_text()
    assert '-DCBD_SANITIZE=ON' in phases['configure']['argv']
    assert '-DCMAKE_REQUIRE_FIND_PACKAGE_GTest=TRUE' in phases['configure']['argv']
    suites = {}
    for name, expected in (('testes', 108), ('testes_memoria', 11)):
        tree = ET.parse(evidence/(name+'.xml')).getroot()
        cases = list(tree.iter('testcase'))
        assert int(tree.get('tests')) == len(cases) == expected
        assert all(int(tree.get(k, '0')) == 0 for k in ('failures', 'errors', 'disabled', 'skipped'))
        assert all(c.get('status') == 'run' and c.get('result') == 'completed' and
                   c.find('failure') is None and c.find('skipped') is None for c in cases)
        assert len({(c.get('classname'), c.get('name')) for c in cases}) == expected
        recorded = result['suites'][name]
        assert recorded['cases'] == expected and recorded['returncode'] == 0
        log = (evidence/(name+'.log')).read_text()
        assert f'[  PASSED  ] {expected} tests.' in log
        assert not any(message in log for message in
                       ('ERROR: LeakSanitizer', 'ERROR: AddressSanitizer', 'runtime error:',
                        'LeakSanitizer has encountered a fatal error'))
        binary = Path(phases[name]['argv'][0])
        if binary.is_file():
            assert sha(binary) == recorded['binary_sha256']
        suites[name] = {'cases': expected, 'failures': 0, 'skips': 0, 'returncode': 0}
    return {'candidate': result['implementation']['identifier'], 'source_files_checked': len(source_files),
            'controls': {'clean_returncode': 0, 'known_leak_returncode': 23, 'known_leak_bytes': 1337},
            'suites': suites, 'total_cases': 119, 'diagnostics_in_project_suites': 0,
            'new_motor_execution_by_verifier': False,
            'evidence_sha256': {str(p.relative_to(ROOT)): sha(p) for p in sorted(evidence.iterdir()) if p.is_file()}}


if __name__ == '__main__':
    print(json.dumps(verify(), ensure_ascii=False, indent=2))
