#!/usr/bin/env python3
"""Publique C, slides e pacote completo para revisão, sem integrar branches."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile

from publicar_coordenacao_documental import GitHub, REPOSITORY, normalized

ROOT = Path(__file__).resolve().parents[1]
BRANCH = 'docs/frente-c'
BASE = 'docs/frente-a'
FROZEN = 'd95acc612b7885e6d35839f15c227c1cd527fca0'
PROJECT = 'https://github.com/users/Feharia/projects/2'
TASKS = [(31, 'DOC-C1'), (32, 'DOC-C2'), (33, 'DOC-C3'), (35, 'DOC-I2'), (36, 'DOC-I3')]
EVIDENCE = ROOT / 'evidencias/FRENTE-C/2026-11-29'


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True).strip()


def check_local(expected):
    if not re.fullmatch(r'[0-9a-f]{40}', expected) or git('rev-parse', 'HEAD') != expected:
        raise ValueError('O HEAD difere do commit preparado; não publicar outro conteúdo.')
    if git('branch', '--show-current') != BRANCH or git('status', '--porcelain'):
        raise ValueError('Use docs/frente-c com árvore de trabalho limpa.')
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
    if result['frozen_program'] != FROZEN or result['submission_approved'] or result['human_review'] != 'pending':
        raise ValueError('Conferir programa congelado e estado de revisão humana.')
    for filename, digest in result['sources_sha256'].items():
        if hashlib.sha256((ROOT / filename).read_bytes()).hexdigest() != digest:
            raise ValueError('Fonte alterada desde a validação: ' + filename)
    for name, filename in [('tecnico','tecnico/relatorio-tecnico.pdf'), ('ia','ia/relatorio-ia.pdf'),
                            ('slides','slides/apresentacao.pdf'), ('exemplo','exemplo/amostra-editorial.pdf'),
                            ('capa','folha-de-rosto.pdf')]:
        record = result['documents'][name]
        if record['layout_errors'] or hashlib.sha256((ROOT / 'relatorios' / filename).read_bytes()).hexdigest() != record['sha256']:
            raise ValueError('PDF difere da validação: ' + name)
    return {'pages':result['documents']['ia']['pages'], 'technical_pages':result['documents']['tecnico']['pages'],
            'slides_pages':result['documents']['slides']['pages']}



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
    review = api.gh('issue', 'view', '37', '--repo', REPOSITORY, '--json', 'number,title,url,body')
    if not (review['title'].startswith('[DOC-R1]') or '<!-- cbd-documental:DOC-R1 -->' in review['body']):
        raise ValueError('Conferir identidade da tarefa de revisão antes de publicar.')
    (output / 'antes.json').write_text(json.dumps({'project': project, 'tasks': selected}, ensure_ascii=False, indent=2) + '\n')

    # Sem force, merge, followTags ou envio de refs adicionais.
    subprocess.run(['git', 'push', '--no-follow-tags', 'origin',
                    expected + ':refs/heads/' + BRANCH], cwd=ROOT, check=True)
    remote = git('ls-remote', 'origin', 'refs/heads/' + BRANCH).split()
    if not remote or remote[0] != expected:
        raise RuntimeError('O SHA remoto da branch C não foi confirmado.')
    prefix = f'https://github.com/{REPOSITORY}/blob/{expected}/'
    summary = f'''A produção documental está pronta para a revisão dos colegas: relatório técnico A+B ({result['technical_pages']} páginas), relatório de IA ({result['pages']} páginas), apresentação ({result['slides_pages']} slides) e folha de rosto individual. Inclui fontes editáveis, evidências e roteiro de revisão/postagem.

O relatório C apresenta oito prompts históricos, snapshot b61 preservado, fragmentos literais e seis casos com antes/depois, estresse e efeitos de desempenho. A primeira resposta literal integral da IA não está disponível; essa lacuna é explícita. Não houve alteração do programa d95acc6 nem nova execução do motor.

[Relatório de IA]({prefix}relatorios/ia/relatorio-ia.pdf) · [Técnico A+B]({prefix}relatorios/tecnico/relatorio-tecnico.pdf) · [Slides]({prefix}relatorios/slides/apresentacao.pdf) · [Folha de rosto]({prefix}relatorios/folha-de-rosto.pdf).

[Pacote e seis eixos de revisão]({prefix}docs/revisao-final/README.md) · [Entrega C]({prefix}docs/frente-c/README.md) · [Evidências]({prefix}evidencias/FRENTE-C/2026-11-29/README.md).

Validação interna: inventário histórico, conferência numérica A/B, fontes/citações/links, builds reproduzidos, inspeção visual e revisão independente. Não equivale à aprovação humana. O usuário autorizou assumir C sem esperar conversas externas; os colegas assumirão também sua parte de revisão. Os seis eixos podem ser divididos entre eles, sem nomes atribuídos automaticamente.

Conclui DOC-C1/C2/C3 e DOC-I2/I3 para revisão. DOC-R1/#37 e a aprovação/postagem de DOC-F1/#38 permanecem pendentes. Branch docs/frente-c sobre docs/frente-a (PR #40); PR draft, sem merge. CI remoto deste novo commit ainda não consultado. Main/tag preservadas.
'''
    body = output / 'pr.md'
    body.write_text(summary)
    prs = api.gh('pr', 'list', '--repo', REPOSITORY, '--state', 'open', '--base', BASE,
                 '--head', BRANCH, '--json', 'number,url,isDraft')
    if len(prs) > 1:
        raise ValueError('Mais de um PR de integração C; conferir antes de comentar.')
    if prs:
        if not prs[0].get('isDraft'):
            raise ValueError('O PR existente já não é draft; conferir a integração antes de atualizar seus checkpoints.')
        pr_url = prs[0]['url']
    else:
        pr_url = api.gh('pr', 'create', '--repo', REPOSITORY, '--base', BASE, '--head', BRANCH,
                        '--draft', '--title', 'docs: concluir relatório de IA e preparar revisão final do conjunto',
                        '--body-file', str(body), json_result=False)
    completed = []
    for number, task, issue, item in selected:
        marker = f'<!-- cbd-frente-c:{task}:{expected} -->'
        comments = api.gh('api', '--paginate', f'repos/{REPOSITORY}/issues/{number}/comments?per_page=100',
                          '--jq', '.[].body', json_result=False)
        if marker not in comments:
            filename = output / f'{task}.md'
            filename.write_text(marker + '\n' + f'**{task}: produção C/conferência/slides concluída para revisão humana.**\n\n'
                                + f'Codex, branch `{BRANCH}`, commit `{expected}`.\n\n'
                                + summary + '\nPR documental: ' + pr_url + '\n')
            api.gh('issue', 'comment', str(number), '--repo', REPOSITORY,
                   '--body-file', str(filename), json_result=False)
        api.set_option(project['id'], item['id'], status['id'], option)
        completed.append({'task': task, 'issue': issue['url'], 'item': item['id']})
    # Apenas notificar disponibilidade; não marcar revisão humana como concluída.
    review_marker = f'<!-- cbd-frente-c:review-ready:{expected} -->'
    comments = api.gh('api', '--paginate', f'repos/{REPOSITORY}/issues/37/comments?per_page=100',
                      '--jq', '.[].body', json_result=False)
    if review_marker not in comments:
        note = output / 'DOC-R1.md'
        note.write_text(review_marker + '\nConjunto completo disponível para revisão dos colegas.\n\n' + summary)
        api.gh('issue', 'comment', '37', '--repo', REPOSITORY, '--body-file', str(note), json_result=False)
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
    print('Relatórios, slides e pacote de revisão publicados; Project atualizado. Sem merge, aprovação ou postagem.')


if __name__ == '__main__':
    main()
