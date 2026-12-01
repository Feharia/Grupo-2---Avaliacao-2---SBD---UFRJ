#!/usr/bin/env python3
"""Extraia o esquema explícito da tag e confronte os testes com XMLs preservados."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
CODE = ROOT / 'PrototipoIA/Implementacao'
FROZEN = 'd95acc612b7885e6d35839f15c227c1cd527fca0'
REVIEW = 'evidencias/PR-21/2026-11-27-revisao'


def read_csv(path):
    with path.open(newline='') as f: return list(csv.DictReader(f))


def write_csv(path, rows):
    with path.open('w', newline='') as f:
        w = csv.DictWriter(f, list(rows[0])); w.writeheader(); w.writerows(rows)


def tex(text): return text.replace('_', r'\_')


def inventory():
    def tree(ref):
        return subprocess.check_output(['git', 'rev-parse', ref + ':PrototipoIA/Implementacao'], cwd=ROOT, text=True).strip()
    implementation = tree(FROZEN)
    assert tree('a502a5f573626623b6fd2b71195902aeceeadb24') == implementation
    names=subprocess.check_output(['git','ls-tree','-r','--name-only',FROZEN,'--','PrototipoIA/Implementacao'],cwd=ROOT,text=True).splitlines()
    def historical(name):return subprocess.check_output(['git','show',FROZEN+':'+name],cwd=ROOT)
    source = historical('PrototipoIA/Implementacao/src/layer1/bench.cpp').decode()
    schemas = []
    # Extrator limitado à declaração literal BaseTable desta versão; não é parser C++ geral.
    for table, body in re.findall(r'BaseTable\s+\w+\{"(\w+)",\s*\{(.*?)\},\s*\{\}\};', source, re.S):
        fields = []
        for name, kind, tail in re.findall(r'\{"(\w+)",\s*FieldType::(\w+)([^}]*)\}', body):
            args = [s.strip() for s in tail.lstrip(',').split(',')] if tail.strip() else []
            size = {'Int32': 4, 'Int64': 8}.get(kind, int(args[0]) if args else 0)
            fields.append({'name': name, 'type': kind, 'size': size,
                           'unique': len(args) > 1 and args[1] == 'true',
                           'nullable': len(args) > 2 and args[2] == 'true'})
        null_bytes = (sum(f['nullable'] for f in fields) + 7) // 8
        variable = sum(f['type'] == 'VarChar' for f in fields)
        maximum = null_bytes + 2 * variable + sum(f['size'] for f in fields)
        schemas.append({'table': table, 'fields': fields, 'max_record_bytes': maximum,
                        'null_bytes': null_bytes, 'var_fields': variable,
                        'nominal_bfr': (4096 - 24) // (maximum + 4)})
    assert len(schemas) == 6 and sum(len(s['fields']) for s in schemas) == 36
    exported = {(r['tabela'], r['campo']): r['tipo'] for r in read_csv(ROOT / 'evidencias/CONGELAMENTO/2026-11-27-entrega/full/esquema.csv')}
    extracted = {(s['table'], f['name']): ('text' if f['type'] in ('Char', 'VarChar') else 'int') for s in schemas for f in s['fields']}
    assert extracted == exported
    statistics = read_csv(ROOT / 'evidencias/CONGELAMENTO/2026-11-27-entrega/full/estatisticas.csv')
    for schema in schemas:
        # Para registros variáveis r exportado é o máximo declarado; bfr_medio é separado.
        primary = [r for r in statistics if r['politica'] == 'LRU' and r['tabela'].startswith(schema['table'] + '_')
                   and not ':sec_' in r['estrutura']]
        assert primary and all(int(r['r']) == schema['max_record_bytes'] and int(r['bfr']) == schema['nominal_bfr'] for r in primary)
    cpp = []
    for name in sorted(n for n in names if '/tests/' in n and n.endswith('.cpp')):
        text=historical(name).decode()
        for match in re.finditer(r'(?m)^TEST\(([^,]+),\s*([^\)]+)\)', text):
            cpp.append({'suite': match[1].strip(), 'case': match[2].strip(), 'file': name,
                        'line': text[:match.start()].count('\n') + 1,
                        'executable': 'testes_memoria' if Path(name).parent.name == 'memoria' else 'testes'})
    assert len(cpp) == 114
    xml_cases = set()
    for name, total in [('testes', 103), ('testes_memoria', 11)]:
        root = ET.parse(ROOT / REVIEW / 'gtest' / (name + '.xml')).getroot()
        assert int(root.attrib['tests']) == total
        assert all(root.attrib[k] == '0' for k in ('failures', 'disabled', 'errors'))
        xml_cases.update((t.attrib['classname'], t.attrib['name']) for t in root.iter('testcase'))
    assert xml_cases == {(t['suite'], t['case']) for t in cpp}
    py = []
    for name in sorted(n for n in names if '/tests/python/test_' in n and n.endswith('.py')):
        for match in re.finditer(r'(?m)^\s+def (test_\w+)\(', historical(name).decode()):
            py.append({'case': match[1], 'file': name})
    assert len(py) == 69
    python_log = (ROOT / REVIEW / 'python.log').read_text()
    assert 'Ran 69 tests' in python_log and python_log.rstrip().endswith('OK')
    code_names=[n for n in names if ('/src/' in n and Path(n).suffix in ('.cpp','.hpp')) or
                ('/tests/' in n and n.endswith('.cpp')) or ('/tests/python/test_' in n and n.endswith('.py'))]
    sources = [
               ROOT / 'evidencias/CONGELAMENTO/2026-11-27-entrega/full/esquema.csv',
               ROOT / 'evidencias/CONGELAMENTO/2026-11-27-entrega/full/estatisticas.csv',
               ROOT / REVIEW / 'gtest/testes.xml', ROOT / REVIEW / 'gtest/testes_memoria.xml', ROOT / REVIEW / 'python.log']
    return {'frozen_commit': FROZEN, 'implementation_tree': implementation, 'schemas': schemas,
            'cpp_tests': cpp, 'python_tests': py, 'execution_source': REVIEW,
            'execution_kind': 'historical artifacts; no new motor/test execution',
            'human_review': 'pending',
            'source_origin': 'Frozen Git objects for code/tests; preserved files for execution evidence',
            'source_sha256': {**{n:hashlib.sha256(historical(n)).hexdigest() for n in sorted(code_names)},
                              **{str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(set(sources))}},
            'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--saida', type=Path, required=True)
    args = parser.parse_args()
    result = inventory()
    args.saida.mkdir(parents=True, exist_ok=False)
    (args.saida / 'inventario.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    write_csv(args.saida / 'testes-cpp.csv', result['cpp_tests'])
    write_csv(args.saida / 'testes-python.csv', result['python_tests'])
    lines = [r'\begingroup\small', r'\begin{longtable}{@{}lllr@{}}',
             r'\caption{Dicionário físico dos 36 campos. U: UNIQUE; N: anulável; traço: nenhum desses indicadores.}\label{a:tab-esquema-completo}\\',
             r'\toprule Tabela & Campo & Tipo (bytes) & Indicadores \\', r'\midrule\endfirsthead',
             r'\toprule Tabela & Campo & Tipo (bytes) & Indicadores \\', r'\midrule\endhead',
             r'\midrule\multicolumn{4}{r}{Continua na próxima página.}\\\endfoot', r'\bottomrule\endlastfoot']
    for schema in result['schemas']:
        for f in schema['fields']:
            kind = f['type'] if f['type'].startswith('Int') else f"{f['type']}({f['size']})"
            flags = ','.join(k for k, present in [('U', f['unique']), ('N', f['nullable'])] if present) or '---'
            lines.append(' & '.join([tex(schema['table']), tex(f['name']), kind, flags]) + r' \\')
        lines.append(r'\addlinespace')
    lines.extend([r'\end{longtable}', r'\endgroup'])
    (args.saida / 'esquema.tex').write_text('\n'.join(lines) + '\n')
    print('Inventário conferido: 6 tabelas/36 campos, 114 testes C++ e 69 Python; sem execução do motor.')


if __name__ == '__main__': main()
