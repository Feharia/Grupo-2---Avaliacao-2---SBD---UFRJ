#!/usr/bin/env python3
"""Confira o técnico A+B, a amostra, o inventário e as fontes; sem executar o motor."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET

from inventariar_frente_a import inventory, FROZEN
from preparar_candidato_hash import current_implementation

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / 'relatorios'


def run(command, **kwargs):
    return subprocess.check_output(command, text=True, **kwargs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build-dir', type=Path, default=Path('build'))
    parser.add_argument('--saida', type=Path)
    parser.add_argument('--render', action='store_true', help='Renderizar todas as páginas para inspeção visual')
    args = parser.parse_args()
    output = args.saida.resolve() if args.saida else Path(tempfile.mkdtemp(prefix='cbd-tecnico-verificacao-'))
    if args.saida: output.mkdir(parents=True, exist_ok=False)
    build = (REPORTS / args.build_dir).resolve()
    saved = json.loads((ROOT / 'docs/frente-a/gerado/inventario.json').read_text())
    fresh = inventory()
    assert saved == fresh, 'Inventário diverge da extração/fingerprints atuais.'
    implementation=current_implementation()
    roster = json.loads((REPORTS / 'compartilhado/integrantes.json').read_text())['integrantes']
    assert len(roster) == 6 and len({p['dre'] for p in roster}) == 6
    assert all(p['nome'].strip() and re.fullmatch(r'\d{9}', p['dre']) for p in roster)
    authors = (REPORTS / 'compartilhado/integrantes.tex').read_text()
    assert all(p['nome'] in authors and p['dre'] in authors for p in roster)
    assert not any(w in authors.lower() for w in ['aguardando', 'pendente', 'placeholder'])
    fragments = [*sorted((REPORTS / 'tecnico/secoes').glob('*.tex')),
                 ROOT / 'docs/frente-a/gerado/esquema.tex',
                 *sorted((ROOT / 'analise/entrega-2026-11-27/final-b/tabelas').glob('*.tex')),
                 *sorted((ROOT / 'docs/revisao-final/gerado-hash').glob('*.tex'))]
    fragments += [ROOT/'docs/revisao-final/gerado-revisao'/name for name in ('blocagem.tex','sequencial.tex')]
    text = '\n'.join(p.read_text() for p in fragments)
    labels = re.findall(r'\\label\{([^}]+)\}', text)
    refs = re.findall(r'\\ref\{([^}]+)\}', text)
    assert len(labels) == len(set(labels)), 'Labels duplicados'
    assert set(refs) <= set(labels), set(refs) - set(labels)
    bib = (REPORTS / 'compartilhado/referencias.bib').read_text()
    bibkeys = re.findall(r'(?m)^@\w+\{([^,]+),', bib)
    assert len(bibkeys) == len(set(bibkeys))
    citations = {k for c in re.findall(r'\\cite(?:\[[^\]]*\])*\{([^}]+)\}', text) for k in c.split(',')}
    assert citations <= set(bibkeys), citations - set(bibkeys)
    figures = re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}', text)
    assert len(figures) == len(set(figures)) == 13
    fonts = {}
    for dot in sorted((REPORTS / 'tecnico/figuras').glob('a-*.dot')):
        svg = ET.parse(dot.with_suffix('.svg')).getroot()
        info = run(['pdfinfo', str(dot.with_suffix('.pdf'))])
        width = float(re.search(r'Page size:\s+([\d.]+)', info)[1])
        assert abs(width - float(svg.attrib['width'].removesuffix('pt'))) < 1
        included_mm = 136 if dot.stem == 'a-esquema' else 160
        size = min(float(e.attrib['font-size']) for e in svg.iter() if 'font-size' in e.attrib)
        fonts[dot.stem] = size * (included_mm / 25.4 * 72) / width
        assert fonts[dot.stem] >= 9.5, (dot.stem, fonts[dot.stem])
    records = {}
    compiled_sources = {}
    # Biber lê .bib fora do recorder do TeX. DOT/SVG/Makefile também não são
    # INPUTs de main.fls, mas precisam acompanhar os PDFs verificados.
    reproduction_inputs = sorted(set([
        REPORTS / 'Makefile', REPORTS / 'compartilhado/integrantes.json',
        *REPORTS.glob('compartilhado/*.bib'),
        *REPORTS.glob('tecnico/figuras/a-*.dot'),
        *REPORTS.glob('tecnico/figuras/a-*.svg'),
        *REPORTS.glob('tecnico/figuras/a-*.png'),
        ROOT / 'scripts/inventariar_frente_a.py', ROOT / 'scripts/consolidar_bibliografia.py',
    ]))
    reproduction_sources = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in reproduction_inputs}
    for document in ['tecnico', 'exemplo']:
        pdf = build / document / 'main.pdf'
        for source in reproduction_inputs:
            assert source.stat().st_mtime_ns <= pdf.stat().st_mtime_ns, ('PDF desatualizado; executar make', source)
        fls = (build / document / 'main.fls').read_text()
        for filename in re.findall(r'^INPUT (.+)$', fls, re.M):
            source = (REPORTS / filename).resolve()
            if source.is_relative_to(ROOT) and not source.is_relative_to(build) and source.suffix in ('.tex', '.sty', '.bib', '.pdf', '.png'):
                assert source.stat().st_mtime_ns <= pdf.stat().st_mtime_ns, ('PDF desatualizado; executar make', source)
                compiled_sources[str(source.relative_to(ROOT))] = hashlib.sha256(source.read_bytes()).hexdigest()
        log = (build / document / 'main.log').read_text(errors='replace')
        problems = [line for line in log.splitlines() if re.search(
            r'(Overfull|Float too large|undefined references|Citation .* undefined|Reference .* undefined|Missing character:|Font shape .* undefined|multiply defined)', line)]
        assert not problems, (document, problems)
        info = run(['pdfinfo', str(pdf)])
        pages = int(re.search(r'^Pages:\s+(\d+)', info, re.M)[1])
        assert re.search(r'Page size:\s+595\.\d+ x 841\.\d+ pts \(A4\)', info)
        pdffonts = run(['pdffonts', str(pdf)])
        flags = re.findall(r'\s+(yes|no)\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$', pdffonts, re.M)
        assert flags and all(f[0] == 'yes' for f in flags), (document, pdffonts)
        (output / (document + '-pdfinfo.txt')).write_text(info)
        (output / (document + '-fontes.txt')).write_text(pdffonts)
        extracted = run(['pdftotext', '-layout', str(pdf), '-'])
        if document == 'tecnico':
            assert all(p['nome'] in extracted and p['dre'] in extracted for p in roster)
            positions = [extracted.index(p['nome']) for p in roster]
            assert positions == sorted(positions), 'Ordem dos integrantes diferente da informada.'
        (output / (document + '-texto.txt')).write_text(extracted)
        records[document] = {'pages': pages, 'sha256': hashlib.sha256(pdf.read_bytes()).hexdigest(),
                             'embedded_fonts': True, 'layout_errors': []}
        if args.render:
            folder = output / document; folder.mkdir()
            subprocess.run(['pdftoppm', '-r', '90', '-png', str(pdf), str(folder / 'pagina')], check=True, capture_output=True)
    numerical = run(['python3', '-B', 'scripts/verificar_frente_b.py', '--sem-pdf', '--saida', str(output / 'numeros-b')], cwd=ROOT)
    (output / 'numeros-b.log').write_text(numerical)
    result = {'frozen_commit': FROZEN, 'implementation_unchanged': implementation['kind']=='reference',
              'documented_implementation':implementation,
              'schemas': 6, 'fields': 36, 'historical_cpp_cases': 114, 'historical_python_cases': 69,
              'new_motor_execution': False, 'authors_identified': 6,
              'internal_references_resolved': len(refs), 'bibliographic_keys': sorted(citations),
              'figures': 13, 'diagram_min_font_pt': fonts, 'pdfs': records,
              'compiled_source_sha256': compiled_sources,
              'reproduction_source_sha256': reproduction_sources,
              'verification_script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'human_review': 'pending', 'submission_approved': False}
    (output / 'validacao.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(result, ensure_ascii=False, indent=2))
    print('Evidências:', output)


if __name__ == '__main__': main()
