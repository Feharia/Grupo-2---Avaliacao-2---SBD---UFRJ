#!/usr/bin/env python3
"""Publique contexto e issues no Project existente; retomada preserva progresso."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import tempfile
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = 'Feharia/Grupo-2---Avaliacao-2---SBD---UFRJ'
BRANCH = 'docs/coordenacao-relatorios'
FROZEN = 'd95acc612b7885e6d35839f15c227c1cd527fca0'
PROJECT_URL = 'https://github.com/users/Feharia/projects/2'
FRONTS = ['Comum', 'A', 'B', 'C', 'Integração', 'Revisão']


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def validate_spec(spec):
    if (spec['repository'], spec['branch'], spec['project']['url'],
        spec['project']['owner'], spec['project']['number'], spec['frozen_commit']) != (
            REPOSITORY, BRANCH, PROJECT_URL, 'Feharia', 2, FROZEN):
        raise ValueError('Catálogo não corresponde ao repositório/Project/congelamento autorizado.')
    indexed = {}
    for task in spec['tasks']:
        if task['id'] in indexed or not re.fullmatch(r'DOC-(00|01|[ABCIRF][1-3])', task['id']):
            raise ValueError('Identificador duplicado ou inválido no catálogo.')
        if task['front'] not in FRONTS or not all(task[k] for k in ['title', 'goal', 'outputs', 'acceptance']):
            raise ValueError('Tarefa incompleta ou frente inválida.')
        indexed[task['id']] = task
    ordered, visiting, visited = [], set(), set()

    def visit(key):
        if key not in indexed or key in visiting:
            raise ValueError(f'Dependência ausente ou circular: {key}')
        if key in visited:
            return
        visiting.add(key)
        for dependency in indexed[key]['depends_on']:
            visit(dependency)
        visiting.remove(key)
        visited.add(key)
        ordered.append(indexed[key])

    for key in indexed:
        visit(key)
    return ordered


def normalized(text):
    return ''.join(c for c in unicodedata.normalize('NFKD', text.lower()) if not unicodedata.combining(c)).strip()


def todo_option(status, requested=None):
    choices = {normalized(o['name']): o['id'] for o in status.get('options', [])}
    candidates = [normalized(requested)] if requested else ['todo', 'to do', 'a fazer', 'a iniciar', 'planejado', 'backlog', 'not started', 'nao iniciado']
    for candidate in candidates:
        if candidate in choices:
            return choices[candidate]
    raise ValueError('Status inicial não reconhecido. Opções: ' + ', '.join(choices)
                     + '. Use --todo-status com o nome existente; nenhum status foi alterado.')


def issue_index(tasks, issues):
    result, claimed_urls = {}, {}
    for task in tasks:
        marker = f'<!-- cbd-documental:{task["id"]} -->'
        matches = [i for i in issues if marker in (i.get('body') or '')
                   or i['title'].startswith(f'[{task["id"]}]')]
        if len(matches) > 1:
            raise ValueError(f'Identificador remoto duplicado: {task["id"]}. Conferir antes de publicar.')
        if matches:
            url = matches[0]['url']
            if url in claimed_urls:
                raise ValueError(f'Identificadores conflitantes em {url}: {claimed_urls[url]} e {task["id"]}.')
            claimed_urls[url] = task['id']
            result[task['id']] = matches[0]
    return result


def issue_body(task, spec, resolved):
    base = f'https://github.com/{REPOSITORY}/tree/{BRANCH}/'
    dependencies = '\n'.join(f'- [{key}]({resolved[key]["url"]})' for key in task['depends_on']) or '- Nenhuma.'
    outputs = '\n'.join(f'- `{value}`' for value in task['outputs'])
    acceptance = '\n'.join(f'- [ ] {value}' for value in task['acceptance'])
    guide = f'FRENTE_{task["front"]}.md' if task['front'] in ['A', 'B', 'C'] else 'CONTRATO_COMUM.md'
    return f'''<!-- cbd-documental:{task['id']} -->
Frente: **{task['front']}**. Programa congelado: `{FROZEN}`.

{task['goal']}

Leia o [contexto comum]({base}{spec['context']}) e o
[guia aplicável]({base}docs/coordenacao-documental/{guide}).
O [catálogo completo]({base}docs/coordenacao-documental/TAREFAS.json) e
[o Project #2]({PROJECT_URL}) registram o processo das três frentes.

## Dependências e insumos

{dependencies}

Dependências descrevem os insumos; consulte as entregas reais e os checkpoints.
As frentes podem produzir em paralelo sem aguardar capítulos completos alheios.
Integração e revisão final exigem os produtos completos indicados no catálogo.

## Entregas

{outputs}

## Critérios de conclusão

{acceptance}

## Coordenação

Antes de começar, comente IA/sessão, branch e escopo assumido. B já foi
escolhida pelo Codex desta conversa; A/C aguardam tomada explícita. Atualize
Status e registre decisões, bloqueios, arquivos/SHA e verificações em comentários.
Preserve este corpo e o progresso de outras IAs. Os seis integrantes revisam
os documentos completos; não são responsáveis por redigir estas entregas.
'''


def publish(spec, api, evidence, requested_status=None):
    tasks = validate_spec(spec)
    evidence.mkdir(parents=True, exist_ok=True)
    project = api.get_project()
    if project.get('url') != PROJECT_URL or project.get('closed') or not project.get('id'):
        raise ValueError('Project incorreto, fechado ou inacessível; nenhuma mutação realizada.')
    fields, remote_issues, items = api.get_fields(), api.get_issues(), api.get_items()
    indexed = issue_index(tasks, remote_issues)
    status = next((f for f in fields if f['name'] == 'Status'), None)
    if not status:
        raise ValueError('Campo Status existente não encontrado; conferir Project antes de publicar.')
    todo = todo_option(status, requested_status)
    front = next((f for f in fields if f['name'] == 'Frente documental'), None)
    if front and not set(FRONTS).issubset({o['name'] for o in front.get('options', [])}):
        raise ValueError('Campo Frente documental existente incompatível; ele não será substituído.')
    snapshot = evidence / 'antes.json'
    if snapshot.exists():
        with tempfile.NamedTemporaryFile(prefix='retomada-', suffix='.json', dir=evidence, delete=False) as handle:
            snapshot = Path(handle.name)
    dump(snapshot, {'project': project, 'fields': fields, 'items': items})
    source_sha = api.push()
    if not front:
        api.create_front_field(FRONTS)
        front = next(f for f in api.get_fields() if f['name'] == 'Frente documental')
    options = {o['name']: o['id'] for o in front['options']}
    by_url = {i.get('content', {}).get('url'): i for i in items}
    resolved = {}
    for task in tasks:
        issue = indexed.get(task['id'])
        if not issue:
            issue = api.create_issue(f'[{task["id"]}] {task["title"]}', issue_body(task, spec, resolved))
        item = by_url.get(issue['url'])
        if not item:
            # A issue pode ter entrado no Project depois da leitura inicial.
            item = next((i for i in api.get_items()
                         if i.get('content', {}).get('url') == issue['url']), None)
            if not item:
                try:
                    item = api.add_item(issue['url'])
                except RuntimeError as error:
                    if 'Content already exists in this project' not in str(error):
                        raise
                    # Outra inclusão pode ocorrer entre a consulta e a mutação.
                    item = next((i for i in api.get_items()
                                 if i.get('content', {}).get('url') == issue['url']), None)
                    if not item:
                        raise
            by_url[issue['url']] = item
        api.set_option(project['id'], item['id'], front['id'], options[task['front']])
        if not item.get('status') and issue['state'].upper() == 'OPEN':
            api.set_option(project['id'], item['id'], status['id'], todo)
        resolved[task['id']] = dict(issue, item_id=item['id'])
        dump(evidence / 'andamento.json', {'source_sha': source_sha, 'tasks': resolved})
        print(f'{task["id"]}: {issue["url"]}', flush=True)
    # Verificação por nova leitura; não confundir sucesso das chamadas com resultado completo.
    confirmed = issue_index(tasks, api.get_issues())
    final_items = api.get_items()
    linked = {i.get('content', {}).get('url') for i in final_items}
    for task in tasks:
        if task['id'] not in confirmed or confirmed[task['id']]['url'] not in linked:
            raise RuntimeError(f'Verificação do Project falhou para {task["id"]}; retome sem duplicar.')
    result = {'repository': REPOSITORY, 'branch': BRANCH, 'source_sha': source_sha,
              'project': project, 'tasks': {k: {'url': v['url'], 'item_id': v['item_id']} for k, v in resolved.items()},
              'frozen_program': FROZEN, 'verified': True, 'main_or_tag_changed': False}
    dump(evidence / 'depois.json', final_items)
    dump(evidence / 'publicacao.json', result)
    return result


def push_documentation_branch(root, sha):
    subprocess.run(['git', 'push', '--no-follow-tags', 'origin', f'{sha}:refs/heads/{BRANCH}'], cwd=root, check=True)


class GitHub:
    def __init__(self, root):
        self.root = root

    def gh(self, *args, json_result=True):
        result = subprocess.run(['gh', *args], cwd=self.root, text=True, capture_output=True)
        if result.returncode:
            raise RuntimeError(f'gh {" ".join(args[:3])}: {result.stderr.strip()}')
        return json.loads(result.stdout) if json_result else result.stdout.strip()

    def get_project(self):
        repository = self.gh('api', f'repos/{REPOSITORY}')
        if repository.get('full_name', '').lower() != REPOSITORY.lower() or not repository.get('permissions', {}).get('push'):
            raise ValueError('Repositório inesperado ou sem permissão de escrita; nada publicado.')
        return self.gh('project', 'view', '2', '--owner', 'Feharia', '--format', 'json')

    def get_fields(self):
        data = self.gh('project', 'field-list', '2', '--owner', 'Feharia', '--limit', '100', '--format', 'json')
        if data.get('totalCount', 0) > len(data['fields']):
            raise ValueError('Lista de campos truncada; não publicar com contexto incompleto.')
        return data['fields']

    def get_issues(self):
        data = self.gh('issue', 'list', '--repo', REPOSITORY, '--state', 'all', '--limit', '1000', '--json', 'number,title,body,url,state')
        if len(data) >= 1000:
            raise ValueError('Lista de issues atingiu o limite; ampliar paginação antes de publicar.')
        return data

    def get_items(self):
        data = self.gh('project', 'item-list', '2', '--owner', 'Feharia', '--limit', '1000', '--format', 'json')
        if data.get('totalCount', 0) > len(data['items']) or len(data['items']) >= 1000:
            raise ValueError('Lista de itens truncada; não publicar com contexto incompleto.')
        return data['items']

    def push(self):
        def git(*args):
            return subprocess.check_output(['git', *args], cwd=self.root, text=True).strip()
        if git('branch', '--show-current') != BRANCH or git('status', '--porcelain'):
            raise ValueError('Use a branch documental preparada, sem mudanças locais, para publicar.')
        if git('rev-parse', 'entrega-programa-2026-11-27^{commit}') != FROZEN:
            raise ValueError('Tag local difere do congelamento registrado.')
        if git('diff', FROZEN, '--', 'PrototipoIA/Implementacao'):
            raise ValueError('Implementação difere do congelamento; publicação interrompida.')
        expected = [f'git@github.com:{REPOSITORY}.git', f'https://github.com/{REPOSITORY}.git']
        if git('remote', 'get-url', 'origin') not in expected:
            raise ValueError('Origin não corresponde ao repositório autorizado.')
        sha = git('rev-parse', 'HEAD')
        push_documentation_branch(self.root, sha)
        remote = git('ls-remote', 'origin', f'refs/heads/{BRANCH}').split()
        if not remote or remote[0] != sha:
            raise RuntimeError('Não foi possível confirmar o SHA documental no remoto.')
        return sha

    def create_front_field(self, names):
        self.gh('project', 'field-create', '2', '--owner', 'Feharia', '--name', 'Frente documental',
                '--data-type', 'SINGLE_SELECT', '--single-select-options', ','.join(names), '--format', 'json')

    def create_issue(self, title, body):
        with tempfile.TemporaryDirectory(prefix='cbd-issue-') as temporary:
            filename = Path(temporary) / 'corpo.md'
            filename.write_text(body)
            url = self.gh('issue', 'create', '--repo', REPOSITORY, '--title', title, '--body-file', str(filename), json_result=False)
        return self.gh('issue', 'view', url, '--repo', REPOSITORY, '--json', 'number,title,body,url,state')

    def add_item(self, url):
        return self.gh('project', 'item-add', '2', '--owner', 'Feharia', '--url', url, '--format', 'json')

    def set_option(self, project, item, field, option):
        self.gh('project', 'item-edit', '--id', item, '--project-id', project,
                '--field-id', field, '--single-select-option-id', option, json_result=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true', help='Validação local, sem rede ou mutações')
    mode.add_argument('--publish', action='store_true', help='Enviar branch e materializar tarefas no Project #2')
    parser.add_argument('--todo-status', help='Nome exato de um status inicial já existente, se não reconhecido')
    parser.add_argument('--evidence-dir', type=Path)
    args = parser.parse_args()
    spec = json.loads((ROOT / 'docs/coordenacao-documental/TAREFAS.json').read_text())
    tasks = validate_spec(spec)
    if args.check:
        print(f'Catálogo válido: {len(tasks)} tarefas; dependências acíclicas; Project autorizado: {PROJECT_URL}.')
        for task in tasks:
            print(f'{task["id"]}: {task["front"]} / {task["title"]}')
        return
    evidence = args.evidence_dir or Path(tempfile.mkdtemp(prefix='cbd-coordenacao-publicacao-'))
    evidence.mkdir(parents=True, exist_ok=True)
    print(f'Evidências: {evidence}', flush=True)
    try:
        result = publish(spec, GitHub(ROOT), evidence, args.todo_status)
    except (ValueError, RuntimeError, subprocess.CalledProcessError, KeyError) as error:
        (evidence / 'erro.txt').write_text(str(error) + '\n')
        raise SystemExit(f'Publicação interrompida: {error}\nPode retomar o mesmo comando. Veja {evidence}.') from error
    print(f'Contexto publicado e {len(result["tasks"])} tarefas verificadas no Project #2. Main e tag preservadas.')


if __name__ == '__main__':
    main()
