#!/usr/bin/env python3
"""Publique A, infraestrutura e o técnico A+B, sem integrar branches."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile

from publicar_coordenacao_documental import GitHub, REPOSITORY, normalized

ROOT = Path(__file__).resolve().parents[1]
BRANCH = 'docs/frente-a'
BASE = 'docs/frente-b'
FROZEN = 'd95acc612b7885e6d35839f15c227c1cd527fca0'
PROJECT = 'https://github.com/users/Feharia/projects/2'
TASKS = [(24, 'DOC-01'), (25, 'DOC-A1'), (26, 'DOC-A2'), (27, 'DOC-A3'), (34, 'DOC-I1')]
EVIDENCE = ROOT / 'evidencias/FRENTE-A/2026-11-28'


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True).strip()


def check_local(expected):
    if not re.fullmatch(r'[0-9a-f]{40}', expected) or git('rev-parse', 'HEAD') != expected:
        raise ValueError('O HEAD difere do commit preparado; não publicar outro conteúdo.')
    if git('branch', '--show-current') != BRANCH or git('status', '--porcelain'):
        raise ValueError('Use docs/frente-a com árvore de trabalho limpa.')
    if git('rev-parse', 'entrega-programa-2026-11-27^{commit}') != FROZEN:
        raise ValueError('A tag local não corresponde ao congelamento.')
    if git('diff', FROZEN, '--', 'PrototipoIA/Implementacao'):
        raise ValueError('O motor difere do congelamento; publicação interrompida.')
    if git('remote', 'get-url', 'origin') not in (
            f'git@github.com:{REPOSITORY}.git', f'https://github.com/{REPOSITORY}.git'):
        raise ValueError('Origin difere do repositório autorizado.')
    destinations = git('remote', 'get-url', '--push', '--all', 'origin').splitlines()
    if len(destinations) != 1 or destinations[0] not in (
            f'git@github.com:{REPOSITORY}.git', f'https://github.com/{REPOSITORY}.git'):
        raise ValueError('Exigir um único destino de push correspondente ao repositório autorizado.')
    result = json.loads((EVIDENCE / 'validacao.json').read_text())
    if (result['frozen_commit'], result['authors_identified'], result['figures']) != (FROZEN, 6, 12):
        raise ValueError('Validação não corresponde ao técnico integrado preparado.')
    for filename, digest in result['compiled_source_sha256'].items():
        if hashlib.sha256((ROOT / filename).read_bytes()).hexdigest() != digest:
            raise ValueError('Fonte compilada alterada desde a validação: ' + filename)
    for filename, digest in result['reproduction_source_sha256'].items():
        if hashlib.sha256((ROOT / filename).read_bytes()).hexdigest() != digest:
            raise ValueError('Fonte de reprodução alterada desde a validação: ' + filename)
    if hashlib.sha256((ROOT / 'scripts/verificar_relatorio_tecnico.py').read_bytes()).hexdigest() != result['verification_script_sha256']:
        raise ValueError('Verificador alterado desde a validação.')
    for name, filename in [('tecnico', 'tecnico/relatorio-tecnico.pdf'), ('exemplo', 'exemplo/amostra-editorial.pdf')]:
        if (result['pdfs'][name]['layout_errors'] or
                hashlib.sha256((ROOT / 'relatorios' / filename).read_bytes()).hexdigest() != result['pdfs'][name]['sha256']):
            raise ValueError('PDF diverge do artefato aprovado no gate: ' + name)
    return {'pages': result['pdfs']['tecnico']['pages']}



def publish(expected, output, requested_status=None):
    result = check_local(expected)
    api = GitHub(ROOT)
    project = api.get_project()
    if project.get('url') != PROJECT or project.get('closed'):
        raise ValueError('Project esperado indisponível ou fechado.')
    fields, items = api.get_fields(), api.get_items()
    status = next(f for f in fields if f['name'] == 'Status')
    names = {normalized(o['name']): o['id'] for o in status['options']}
    choices = [normalized(requested_status)] if requested_status else [
        'done', 'concluido', 'concluida', 'concluidos', 'concluidas', 'finalizado', 'completed']
    option = next((names[n] for n in choices if n in names), None)
    if not option:
        raise ValueError('Status final não reconhecido: ' + ', '.join(names) + '. Use --status com o nome existente.')
    selected = []
    for number, task in TASKS:
        issue = api.gh('issue', 'view', str(number), '--repo', REPOSITORY, '--json', 'number,title,url,body')
        if not (issue['title'].startswith('[' + task + ']')
                or '<!-- cbd-documental:' + task + ' -->' in issue['body']):
            raise ValueError(f'A issue #{number} não corresponde a {task}.')
        matches = [i for i in items if i.get('content', {}).get('url') == issue['url']]
        if len(matches) != 1:
            raise ValueError(f'Conferir associação única de {task} ao Project; nada foi enviado.')
        selected.append((number, task, issue, matches[0]))
    (output / 'antes.json').write_text(json.dumps({'project': project, 'tasks': selected}, ensure_ascii=False, indent=2) + '\n')

    # Sem force, merge, followTags ou envio de refs adicionais.
    subprocess.run(['git', 'push', '--no-follow-tags', 'origin',
                    expected + ':refs/heads/' + BRANCH], cwd=ROOT, check=True)
    remote = git('ls-remote', 'origin', 'refs/heads/' + BRANCH).split()
    if not remote or remote[0] != expected:
        raise RuntimeError('O SHA remoto da branch A não foi confirmado.')
    prefix = f'https://github.com/{REPOSITORY}/blob/{expected}/'
    summary = f'''O relatório técnico agora integra arquitetura, implementação, decisões e testes (A) com metodologia, modelos e resultados (B). O PDF tem {result['pages']} páginas, 12 figuras e a identificação dos seis integrantes. A infraestrutura compartilhada e a amostra editorial estão prontas para C.

Validação documental: esquema de seis tabelas/36 campos e catálogo histórico 114 C++/69 Python reconferidos, 40 refs internas/14 chaves bibliográficas, gate numérico de B, fontes embutidas e ausência de erros de layout. Dois builds têm texto extraído e fontes idênticos. Revisão independente e inspeção visual concluídas; revisão humana final pendente. Não houve nova execução do motor ou alteração da tag d95acc6.

[PDF técnico]({prefix}relatorios/tecnico/relatorio-tecnico.pdf) · [Entrega A]({prefix}docs/frente-a/README.md) · [Infraestrutura para C]({prefix}relatorios/README.md) · [Evidências]({prefix}evidencias/FRENTE-A/2026-11-28/README.md).

Estilo: `relatorios/compartilhado/cbd-report.sty`; identificação: `integrantes.tex`/JSON; bibliografia proposta por frente. Compilar da raiz com `make -C relatorios tecnico exemplo`; C mantém seu conteúdo independente e pode reutilizar esses recursos. Instruções no README.

Esta entrega conclui a produção A, DOC-01 e DOC-I1 para integração/revisão, na branch `docs/frente-a`, baseada na entrega B 83cfb5b. O PR usa `docs/frente-b` como base para manter o diff de A separado do PR #39. Não houve merge, fechamento de issues ou alteração da main. DOC-I2 aguarda também C; revisão conjunta em DOC-R1. CI remoto deste novo commit ainda não consultado.
'''
    body = output / 'pr.md'
    body.write_text(summary)
    prs = api.gh('pr', 'list', '--repo', REPOSITORY, '--state', 'open', '--base', BASE,
                 '--head', BRANCH, '--json', 'number,url,isDraft')
    if len(prs) > 1:
        raise ValueError('Mais de um PR de integração A; conferir antes de comentar.')
    if prs:
        if not prs[0].get('isDraft'):
            raise ValueError('O PR existente já não é draft; conferir a integração antes de atualizar seus checkpoints.')
        pr_url = prs[0]['url']
    else:
        pr_url = api.gh('pr', 'create', '--repo', REPOSITORY, '--base', BASE, '--head', BRANCH,
                        '--draft', '--title', 'docs: concluir arquitetura e integrar relatório técnico A+B',
                        '--body-file', str(body), json_result=False)
    completed = []
    for number, task, issue, item in selected:
        marker = f'<!-- cbd-frente-a:{task}:{expected} -->'
        comments = api.gh('api', '--paginate', f'repos/{REPOSITORY}/issues/{number}/comments?per_page=100',
                          '--jq', '.[].body', json_result=False)
        if marker not in comments:
            filename = output / f'{task}.md'
            filename.write_text(marker + '\n' + f'**{task}: produção técnica A/infraestrutura/integração concluída para revisão.**\n\n'
                                + f'Codex, branch `{BRANCH}`, commit `{expected}`.\n\n'
                                + summary + '\nPR documental: ' + pr_url + '\n')
            api.gh('issue', 'comment', str(number), '--repo', REPOSITORY,
                   '--body-file', str(filename), json_result=False)
        api.set_option(project['id'], item['id'], status['id'], option)
        completed.append({'task': task, 'issue': issue['url'], 'item': item['id']})
    final_items = {i['id']: i for i in api.get_items()}
    desired_name = next(o['name'] for o in status['options'] if o['id'] == option)
    if not all(final_items[t['item']].get('status') == desired_name for t in completed):
        raise RuntimeError('Ainda não foi possível confirmar todos os status finais; repetir para reconferir.')
    result = {'branch': BRANCH, 'headSha': expected, 'pr': pr_url, 'base': BASE, 'tasks': completed,
              'projectStatus': desired_name, 'frozenProgram': FROZEN, 'merged': False,
              'humanReview': 'pending', 'ci': 'not checked by this publisher'}
    (output / 'publicacao.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--expected-sha', required=True)
    parser.add_argument('--check', action='store_true', help='Somente preflight local, sem acesso remoto')
    parser.add_argument('--status', help='Nome exato do status final existente no Project')
    args = parser.parse_args()
    if args.check:
        check_local(args.expected_sha)
        print('Preflight local aprovado; nenhuma operação remota realizada.')
        return
    output = Path(tempfile.mkdtemp(prefix='cbd-frente-a-publicacao-'))
    print('Evidências:', output, flush=True)
    try:
        result = publish(args.expected_sha, output, args.status)
    except (ValueError, RuntimeError, KeyError, StopIteration, subprocess.CalledProcessError) as error:
        (output / 'erro.txt').write_text(str(error) + '\n')
        raise SystemExit(f'Publicação interrompida: {error}\nPode repetir o comando para retomar; não houve merge.') from error
    print(json.dumps(result, ensure_ascii=False, indent=2))
    print('Técnico A+B e infraestrutura publicados; Project atualizado. Main e tag não foram enviadas.')


if __name__ == '__main__':
    main()
