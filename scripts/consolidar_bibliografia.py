#!/usr/bin/env python3
"""Consolide propostas BibLaTeX sem duplicar chaves nem sobrescrever uma fonte."""
import argparse
from pathlib import Path
import re


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--saida', type=Path, required=True)
    parser.add_argument('fontes', nargs='+', type=Path)
    args = parser.parse_args()
    assert args.saida.resolve() not in [p.resolve() for p in args.fontes]
    keys = set(); parts = ['% Gerado de propostas-*.bib; editar as fontes, depois make.\n']
    for source in args.fontes:
        text = source.read_text()
        found = re.findall(r'(?m)^@\w+\{([^,]+),', text)
        assert found and len(found) == len(set(found)) and keys.isdisjoint(found), source
        keys.update(found)
        parts.append('% Fonte: ' + source.name + '\n' + text.rstrip() + '\n')
    args.saida.write_text('\n'.join(parts))
    print('Bibliografia consolidada:', len(keys), 'chaves em', args.saida)


if __name__ == '__main__': main()
