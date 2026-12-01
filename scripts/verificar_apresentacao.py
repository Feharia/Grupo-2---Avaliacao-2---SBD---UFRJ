#!/usr/bin/env python3
"""Conferência documental dos slides; não compila nem executa o motor C++."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess
import unicodedata
import xml.etree.ElementTree as ET

from gerar_figuras_apresentacao import generate, verify
from preparar_candidato_hash import current_implementation

ROOT = Path(__file__).resolve().parents[1]
SLIDES = ROOT / 'relatorios/slides'
FROZEN = 'd95acc612b7885e6d35839f15c227c1cd527fca0'
REPORTS = {
    'relatorios/tecnico/relatorio-tecnico.pdf': 'abf50bab0b4aa0f512e6c7b51a6ee46a3774f833831970fa004b4d350a5dd9f6',
    'relatorios/ia/relatorio-ia.pdf': 'e6abf0de322e5d30c19a8717d5a9276bb17c325658eb4af44f8142bfb3a188c9',
    'relatorios/folha-de-rosto.pdf': 'a72dc754235baaa172dee22a38751ee93ec87a9174c9be42d87761bc1778732a',
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def command(args):
    return subprocess.check_output(args, text=True)


def inspect_pdf(pdf, log, destination):
    info = command(['pdfinfo', str(pdf)])
    fonts = command(['pdffonts', str(pdf)])
    text = command(['pdftotext', '-layout', str(pdf), '-'])
    boxes = command(['pdftotext', '-bbox', str(pdf), '-'])
    issues = [line for line in log.read_text().splitlines() if re.search(
        r'Overfull|Float too large|undefined references|Citation .* undefined|'
        r'Reference .* undefined|Missing character:|Font shape .* undefined|^!', line)]
    require(not issues, f'{pdf.name}: erros de layout/compilação: {issues}')
    embedded = re.findall(r'\s+(yes|no)\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$', fonts, re.M)
    require(embedded and all(row[0] == 'yes' for row in embedded), 'Fonte não embutida')
    pages = int(re.search(r'^Pages:\s+(\d+)', info, re.M)[1])
    require(pages == 25 and text.count('\f') == pages, f'Esperado 25 páginas: {pdf}')
    require('453.543 x 255.118' in info, 'Formato esperado: Beamer 16:9')
    outside = []
    # Poppler pode extrair delimitadores matemáticos como U+0016/U+0017.
    # Preservar a saída bruta; substituir apenas no parser, mantendo as caixas.
    controls = sorted({f'U+{ord(c):04X}' for c in boxes if ord(c) < 32 and c not in '\n\r\t'})
    safe_boxes = re.sub(r'[\x00-\x08\x0B\x0C\x0E-\x1F]', '\ufffd', boxes)
    xml_pages = [p for p in ET.fromstring(safe_boxes).iter() if p.tag.endswith('}page')]
    require(len(xml_pages) == pages, 'Extração de caixas incompleta')
    for number, page in enumerate(xml_pages, 1):
        width, height = float(page.attrib['width']), float(page.attrib['height'])
        for word in page.iter():
            if not word.tag.endswith('}word'):
                continue
            x1, y1, x2, y2 = [float(word.attrib[key]) for key in ('xMin', 'yMin', 'xMax', 'yMax')]
            if x1 < -.5 or y1 < -.5 or x2 > width + .5 or y2 > height + .5:
                outside.append({'pagina': number, 'texto': word.text})
    require(not outside, f'Texto fora da página: {outside}')
    require(not re.search(r'\bTODO\b|\bTBD\b|composição prevista|gráfico futuro|acabamento pendente',
                          text, re.I), 'Texto de produção incompleta no PDF')
    for suffix, value in [('info.txt', info), ('fontes.txt', fonts), ('texto.txt', text), ('bbox.html', boxes)]:
        (destination / suffix).write_text(value)
    return {'paginas': pages, 'sha256': digest(pdf), 'fontes_embutidas': True,
            'controles_no_texto_extraido_por_poppler': controls,
            'erros_log': issues, 'texto_fora_da_pagina': outside}, text


def render(pdf, directory):
    from PIL import Image, ImageDraw
    directory.mkdir()
    subprocess.run(['pdftoppm', '-r', '110', '-png', str(pdf), str(directory / 'pagina')],
                   check=True, capture_output=True)
    files = sorted(directory.glob('pagina-*.png'))
    for start in range(0, len(files), 6):
        canvas = Image.new('RGB', (1420, 1360), '#dce1e5')
        draw = ImageDraw.Draw(canvas)
        for offset, path in enumerate(files[start:start + 6]):
            picture = Image.open(path).convert('RGB')
            picture.thumbnail((690, 405))
            x, y = 10 + (offset % 2) * 710, 30 + (offset // 2) * 450
            canvas.paste(picture, (x, y))
            draw.text((x, y - 20), f'Página {start + offset + 1}', fill='black')
        canvas.save(directory / f'contato-{start // 6 + 1}.png')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--saida', type=Path, required=True, help='Diretório novo para evidências')
    parser.add_argument('--build-dir', type=Path, default=ROOT / 'relatorios/build')
    parser.add_argument('--render', action='store_true')
    args = parser.parse_args()
    output, build = args.saida.resolve(), args.build_dir.resolve()
    output.mkdir(parents=True, exist_ok=False)
    source = (SLIDES / 'main.tex').read_text()
    structure = json.loads((SLIDES / 'estrutura.json').read_text())
    labels = re.findall(r'\\begin\{frame\}\[label=([^]]+)\]', source)
    require(labels == [f's{i:02d}' for i in range(1, 21)] + [f'a{i}' for i in range(1, 6)],
            'Sequência diferente dos 20 slides + cinco apoios')
    require(source.count('\\nota{') == 25, 'Cada slide precisa de notas')
    require('\\def\\NotasSomente{1}' in (SLIDES / 'notas.tex').read_text(), 'Notas sem seletor')
    require(len(structure['slides']) == 20 and len(structure['apoio']) == 5, 'Metadados incompletos')
    require(sum(s['segundos'] for s in structure['slides']) == 1680, 'Duração difere de 28 min')
    previous = 0
    for slide in structure['slides']:
        require(slide['inicio_segundos'] == previous, 'Lacuna nos intervalos')
        require(slide['fim_segundos'] - previous == slide['segundos'], 'Duração inconsistente')
        previous = slide['fim_segundos']
        require((ROOT / slide['fonte']).is_file(), 'Fonte de slide ausente')
    require(structure['margem_segundos'] + previous == 1800, 'Margem diferente de dois minutos')

    provenance = verify(SLIDES / 'figuras-preliminar')
    regenerated = output / 'figuras-reproduzidas'
    generate(regenerated)
    from PIL import Image
    for name in provenance['figuras']:
        for suffix in ('.gp', '.tsv'):
            require((regenerated / (name + suffix)).read_bytes() ==
                    (SLIDES / 'figuras-preliminar' / (name + suffix)).read_bytes(),
                    f'Dados/script regenerado diverge: {name}')
        original = Image.open(SLIDES / 'figuras-preliminar' / (name + '.png')).convert('RGB')
        repeated = Image.open(regenerated / (name + '.png')).convert('RGB')
        require(original.size == repeated.size and original.tobytes() == repeated.tobytes(),
                f'Renderização da figura diverge: {name}')
        require(source.count('{'+name+'.pdf}') == 1, f'Figura não usada uma vez: {name}')
    expected = {'pequena': [[1,19,0,19],[2,38,19,57],[3,19,0,19]],
                'juncao': [[1,70141,11723,7075],[2,147292,3395,8125],[3,147840,12902,4840]],
                'faixa': [[1,646,201],[2,646,9700]],
                'chunk': [[1,16,70141,69648],[2,26,43021,43020]],
                'memoria': [[2,3041,1007,3037,1009],[4,1715,1005,3025,1007],[8,1242,995,3007,1003]],
                'hash': [[3,668],[2,375],[1,477]], 'modelo': [[2,15549],[1,12035]]}
    for name, values in expected.items():
        with (regenerated / (name + '.tsv')).open() as handle:
            records = list(csv.reader(handle, delimiter='\t'))
        numeric = [[float(v) for v in row if re.fullmatch(r'[\d.]+', v)] for row in records]
        require(numeric == values, f'Valores divergem das âncoras dos relatórios: {name}')
    require((regenerated / 'ocupacao.json').read_bytes() ==
            (SLIDES / 'figuras-preliminar/ocupacao.json').read_bytes(), 'Ocupação divergente')
    hash_meta = json.loads((ROOT / 'docs/revisao-final/gerado-hash/proveniencia.json').read_text())
    require([hash_meta[k] for k in ('paired_rows','groups','io_improvements','io_unchanged','io_regressions')]
            == [504,168,16,152,0], 'Comparação pareada diferente da apresentada')
    pointer = json.loads((ROOT / 'evidencias/APRESENTACAO/2026-12-01/PONTO_DE_RETORNO_M1.json').read_text())
    snapshot = ROOT / pointer['snapshot']
    require(digest(snapshot / 'manifesto.json') == pointer['manifesto_sha256'], 'Manifesto M1 alterado')
    preserved = json.loads((snapshot / 'manifesto.json').read_text())['arquivos_sha256']
    for name, value in preserved.items():
        require(digest(snapshot / name) == value, f'Retorno M1 alterado: {name}')
    for name, value in REPORTS.items():
        require(digest(ROOT / name) == value, f'PDF de relatório alterado: {name}')
    require(command(['git','rev-parse','entrega-programa-2026-11-27^{commit}']).strip() == FROZEN,
            'Tag de referência mudou')
    implementation = current_implementation()

    documents = {}
    for name, root, published in [('slides', 'main', 'apresentacao.pdf'),
                                   ('slides-notas', 'notas', 'notas-apresentadores.pdf')]:
        destination = output / name
        destination.mkdir()
        pdf = build / name / (root + '.pdf')
        require(pdf.stat().st_mtime_ns >= (SLIDES / 'main.tex').stat().st_mtime_ns,
                'PDF mais antigo que fonte; compilar antes')
        documents[name], text = inspect_pdf(pdf, build / name / (root + '.log'), destination)
        if name == 'slides':
            roster = json.loads((ROOT / 'relatorios/compartilhado/integrantes.json').read_text())
            roster = roster['integrantes'] if isinstance(roster, dict) else roster
            normalized = unicodedata.normalize('NFC', text)
            require(all(p['nome'] in normalized and p['dre'] in normalized for p in roster),
                    'Integrantes incompletos')
        else:
            require(text.count('Mensagem:') == 25 and text.count('Transição:') == 25,
                    'Notas incompletas no PDF')
        documents[name]['copia_de_entrega_sincronizada'] = digest(SLIDES / published) == digest(pdf)
        if args.render:
            render(pdf, destination / 'render')
    sources = [SLIDES / 'main.tex', SLIDES / 'notas.tex', SLIDES / 'estrutura.json',
               ROOT / 'relatorios/Makefile', ROOT / 'docs/revisao-final/ROTEIRO_SLIDES.md',
               Path(__file__).resolve(), ROOT / 'scripts/gerar_figuras_apresentacao.py',
               SLIDES / 'figuras-preliminar/proveniencia.json']
    result = {'status': 'conferência automática aprovada', 'versao': 'preliminar completa 01/12/2026',
              'slides_principais': 20, 'apoios': 5, 'duracao_prevista_segundos': 1680,
              'margem_segundos': 120, 'documentos': documents,
              'figuras_regeneradas_com_dados_e_pixels_iguais': 7,
              'retorno_m1_integro': True, 'arquivos_no_retorno': len(preserved),
              'pdfs_relatorios_inalterados': REPORTS, 'implementacao': implementation,
              'referencia': FROZEN, 'nova_execucao_motor': False,
              'renderizacao_todas_paginas': args.render,
              'fontes_sha256': {str(p.relative_to(ROOT)): digest(p) for p in sources},
              'revisao_visual': 'registrar separadamente após inspecionar imagens',
              'ensaio_humano': 'não realizado; tempo previsto, não medido',
              'aprovacao_humana': 'não presumida'}
    (output / 'validacao.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
