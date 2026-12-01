#!/usr/bin/env python3
"""Publique somente a entrega B, seus checkpoints e um PR para integração documental."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import tempfile

from publicar_coordenacao_documental import GitHub, REPOSITORY, normalized

ROOT = Path(__file__).resolve().parents[1]
BRANCH = 'docs/frente-b'
BASE = 'docs/coordenacao-relatorios'
FROZEN = 'd95acc612b7885e6d35839f15c227c1cd527fca0'
PROJECT = 'https://github.com/users/Feharia/projects/2'
TASKS = [(28, 'DOC-B1'), (29, 'DOC-B2'), (30, 'DOC-B3')]
EVIDENCE = ROOT / 'evidencias/FRENTE-B/2026-11-28'


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True).strip()


def check_local(expected):
    if not re.fullmatch(r'[0-9a-f]{40}', expected) or git('rev-parse', 'HEAD') != expected:
        raise ValueError('O HEAD difere do commit preparado; não publicar outro conteúdo.')
    if git('branch', '--show-current') != BRANCH or git('status', '--porcelain'):
        raise ValueError('Use docs/frente-b com árvore de trabalho limpa.')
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
    if (result['source_commit'], result['cost_rows_verified'], result['buffer_rows_verified'],
            result['occupancy_rows'], result['figures'], result['layout_warnings']) != (
            FROZEN, 168, 168, 31, 8, []):
        raise ValueError('A validação local não corresponde à entrega preparada.')
    return result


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
        raise RuntimeError('O SHA remoto da branch B não foi confirmado.')
    prefix = f'https://github.com/{REPOSITORY}/blob/{expected}/'
    summary = f'''A Frente B entrega método, modelos de custo, resultados e recomendações completos para integração A+B. Inclui oito gráficos vetoriais e apêndice com as 168 combinações e 31 estruturas de ocupação.

Validação: seis testes dos scripts, SQL independente de 168 medianas/84 deltas/297 pares, 168 equações reavaliadas, 29 arquivos de dados/tabelas reproduzidos e prévia de {result['pages']} páginas inspecionada. Sem referências ausentes ou Overfull. Revisão independente de IA concluída; revisão humana final pendente.

[Guia de integração]({prefix}docs/frente-b/README.md) · [Prévia PDF]({prefix}relatorios/tecnico/previa-frente-b.pdf) · [Evidências]({prefix}evidencias/FRENTE-B/2026-11-28/README.md).

Programa congelado e dados brutos preservados. Este PR tem como base a branch documental, sem merge na main. DOC-I1/#34 integra A+B; DOC-R1/#37 cobre revisão humana. CI remoto será registrado separadamente; as verificações acima são locais.
'''
    body = output / 'pr.md'
    body.write_text(summary)
    prs = api.gh('pr', 'list', '--repo', REPOSITORY, '--state', 'open', '--base', BASE,
                 '--head', BRANCH, '--json', 'number,url,isDraft')
    if len(prs) > 1:
        raise ValueError('Mais de um PR de integração B; conferir antes de comentar.')
    if prs:
        if not prs[0].get('isDraft'):
            raise ValueError('O PR existente já não é draft; conferir a integração antes de atualizar seus checkpoints.')
        pr_url = prs[0]['url']
    else:
        pr_url = api.gh('pr', 'create', '--repo', REPOSITORY, '--base', BASE, '--head', BRANCH,
                        '--draft', '--title', 'docs: entrega da avaliação experimental (Frente B)',
                        '--body-file', str(body), json_result=False)
    completed = []
    for number, task, issue, item in selected:
        marker = f'<!-- cbd-frente-b:{task}:{expected} -->'
        comments = api.gh('api', '--paginate', f'repos/{REPOSITORY}/issues/{number}/comments?per_page=100',
                          '--jq', '.[].body', json_result=False)
        if marker not in comments:
            filename = output / f'{task}.md'
            filename.write_text(marker + '\n' + f'**{task}: produção B concluída, pronta para integração.**\n\n'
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
    output = Path(tempfile.mkdtemp(prefix='cbd-frente-b-publicacao-'))
    print('Evidências:', output, flush=True)
    try:
        result = publish(args.expected_sha, output, args.status)
    except (ValueError, RuntimeError, KeyError, StopIteration, subprocess.CalledProcessError) as error:
        (output / 'erro.txt').write_text(str(error) + '\n')
        raise SystemExit(f'Publicação interrompida: {error}\nPode repetir o comando para retomar; não houve merge.') from error
    print(json.dumps(result, ensure_ascii=False, indent=2))
    print('Frente B publicada para integração; Project atualizado. Main e tag não foram enviadas.')


if __name__ == '__main__':
    main()
