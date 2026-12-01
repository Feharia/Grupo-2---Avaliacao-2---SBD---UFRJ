#!/usr/bin/env python3
"""Publica a consolidação aprovada; permite retomar após falha sem repetir merge."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
REPO = 'Feharia/Grupo-2---Avaliacao-2---SBD---UFRJ'
BRANCH = 'entrega/consolidacao-final'
TAG = 'entrega-programa-2026-12-01'
OLD_TAG = 'entrega-programa-2026-11-27'
BASE = 'd95acc612b7885e6d35839f15c227c1cd527fca0'
EVIDENCE = 'evidencias/CONSOLIDACAO_FINAL/2026-12-01'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def run(*args, cwd=ROOT):
    return subprocess.check_output(list(args), cwd=cwd, text=True).strip()


def git(*args, cwd=ROOT):
    return run('git', *args, cwd=cwd)


def gh(*args):
    return json.loads(run('gh', *args))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_tree(revision, files):
    for name, expected in files.items():
        raw = subprocess.check_output(['git', 'show', revision+':'+name], cwd=ROOT)
        require(hashlib.sha256(raw).hexdigest() == expected,
                f'Conteúdo do commit diverge: {revision}:{name}')


def preflight(expected):
    require(re.fullmatch(r'[0-9a-f]{40}', expected), 'SHA completo obrigatório')
    require(git('rev-parse', 'HEAD') == expected, 'HEAD mudou desde a preparação')
    require(git('branch', '--show-current') == BRANCH, 'Branch de consolidação não está ativa')
    require(not git('status', '--porcelain'), 'Há alterações locais; não publicar conteúdo diferente')
    urls = git('remote', 'get-url', '--push', '--all', 'origin').splitlines()
    require(len(urls) == 1 and urls[0] in
            (f'git@github.com:{REPO}.git', f'https://github.com/{REPO}.git'),
            'Origin difere do repositório autorizado')
    require(git('rev-parse', OLD_TAG+'^{commit}') == BASE, 'Tag anterior mudou')
    version = json.loads((ROOT/'relatorios/compartilhado/versao-entrega.json').read_text())
    subprocess.run(['git','merge-base','--is-ancestor', version['commit_programa'],expected],
                   cwd=ROOT, check=True)
    for line in (ROOT/'docs/revisao-final/ARQUIVOS.sha256').read_text().splitlines():
        value, name = line.split('  ', 1)
        require(digest(ROOT/name) == value, 'Hash documental alterado: '+name)
    for folder, key in [('qa-documental','sources_sha256'),('qa-slides','fontes_sha256')]:
        data = json.loads((ROOT/EVIDENCE/folder/'validacao.json').read_text())
        require(all(digest(ROOT/name) == value for name,value in data[key].items()),
                'Fonte mudou após a validação: '+folder)
    qa = json.loads((ROOT/EVIDENCE/'qa-documental/validacao.json').read_text())
    for kind, name in [('tecnico','tecnico/relatorio-tecnico.pdf'),('ia','ia/relatorio-ia.pdf'),
                       ('slides','slides/apresentacao.pdf'),('capa','folha-de-rosto.pdf')]:
        require(digest(ROOT/'relatorios'/name) == qa['documents'][kind]['sha256'],
                'PDF de entrega diverge: '+name)
    notes = json.loads((ROOT/EVIDENCE/'qa-slides/validacao.json').read_text())
    require(digest(ROOT/'relatorios/slides/notas-apresentadores.pdf') ==
            notes['documentos']['slides-notas']['sha256'], 'Notas divergem da validação')
    metadata = json.loads((ROOT/EVIDENCE/'consolidacao.json').read_text())
    check_tree(expected, metadata['program_files_sha256'])
    check_tree(version['commit_programa'], metadata['program_files_sha256'])
    return version, metadata


def wait_ci(branch, event, sha):
    deadline = time.monotonic()+180
    while True:
        runs = gh('run','list','--repo',REPO,'--workflow','correcao.yml','--branch',branch,
                  '--event',event,'--commit',sha,'--limit','20',
                  '--json','databaseId,status,conclusion,headSha,url')
        if runs:
            selected = runs[0]
            break
        require(time.monotonic() < deadline, 'Actions ainda não encontrado; repetir para retomar')
        print(f'Aguardando Actions: {branch}, {event}, {sha}', flush=True)
        time.sleep(5)
    require(selected['headSha'] == sha, 'Actions corresponde a outro SHA')
    if selected['status'] != 'completed':
        subprocess.run(['gh','run','watch',str(selected['databaseId']),'--repo',REPO,
                        '--exit-status'], cwd=ROOT, check=True, timeout=1800)
    selected = gh('run','view',str(selected['databaseId']),'--repo',REPO,
                  '--json','databaseId,status,conclusion,headSha,url')
    require(selected['headSha'] == sha and selected['status'] == 'completed' and
            selected['conclusion'] == 'success', 'CI não aprovado para o SHA esperado')
    return selected


def pr_state(number):
    return gh('pr','view',str(number),'--repo',REPO,
              '--json','number,state,url,headRefOid,baseRefName,mergeCommit')


def publish(expected, version, metadata, output):
    existing = gh('pr','list','--repo',REPO,'--head',BRANCH,'--base','main','--state','all',
                  '--json','number,state,url')
    active = [p for p in existing if p['state'] in ('OPEN','MERGED')]
    require(len(active) <= 1, 'Mais de um PR correspondente; conferir antes de publicar')
    pr = pr_state(active[0]['number']) if active else None
    if not pr or pr['state'] != 'MERGED':
        require(not git('ls-remote','--tags','origin','refs/tags/'+TAG,'refs/tags/'+TAG+'^{}'),
                'Tag final remota já existe antes do merge; conferir a identificação')
        local_tag = subprocess.run(['git','rev-parse','--verify',TAG+'^{commit}'],
                                   cwd=ROOT,text=True,capture_output=True)
        require(local_tag.returncode != 0, 'Tag final local já existe antes do merge')
        git('fetch','origin','main')
        subprocess.run(['git','merge-base','--is-ancestor','origin/main',expected],
                       cwd=ROOT,check=True)
        subprocess.run(['git','push','-u','origin',expected+':refs/heads/'+BRANCH],
                       cwd=ROOT,check=True)
        if not pr:
            body = output/'pr.md'
            body.write_text('''Consolida na main o código, os relatórios revisados, slides e evidências.

Código de entrega: '''+version['commit_programa']+''', com fontes idênticas ao candidato
d95acc6 + hash-1fe318d6ce92 já medido. Preserva referência e dados históricos.
Explicita fill 0,7 na comparação B+/Hash, atualiza a descrição do bucket e
publica os caminhos citados nos PDFs. Inclui as frentes A/B/C e revisões posteriores.

Validação local: 119 C++ normais e ASan/UBSan com executor local; 69 Python
sem skips; 168 consultas reduzidas com tuplas/SQLite; gates documentais,
renderização e revisão independente. A execução histórica com GoogleTest/LSan
está preservada; o CI desta publicação instalará GoogleTest real.

Refs #39, #40, #41. Evidências em evidencias/CONSOLIDACAO_FINAL/2026-12-01/.
''')
            url = run('gh','pr','create','--repo',REPO,'--base','main','--head',BRANCH,
                      '--title','Consolida entrega final: código, relatórios e slides',
                      '--body-file',str(body))
            pr = gh('pr','view',url,'--repo',REPO,
                    '--json','number,state,url,headRefOid,baseRefName,mergeCommit')
        else:
            pr = pr_state(pr['number'])
        require(pr['baseRefName'] == 'main' and pr['headRefOid'] == expected,
                'HEAD ou base do PR divergem')
        push_ci = wait_ci(BRANCH,'push',expected)
        pull_ci = wait_ci(BRANCH,'pull_request',expected)
        subprocess.run(['gh','pr','checks',str(pr['number']),'--repo',REPO],
                       cwd=ROOT,check=True)
        fresh = pr_state(pr['number'])
        require(fresh['state'] == 'OPEN' and fresh['headRefOid'] == expected,
                'PR mudou antes do merge')
        settings = gh('api','repos/'+REPO)
        require(settings.get('delete_branch_on_merge') is False,
                'GitHub está configurado para excluir branches após merge; não prosseguir assim')
        mode = '--merge' if settings.get('allow_merge_commit') else '--squash'
        require(mode == '--merge' or settings.get('allow_squash_merge'), 'Merge não habilitado')
        (output/'ci-branch.json').write_text(json.dumps({'push':push_ci,'pr':pull_ci},indent=2)+'\n')
        subprocess.run(['gh','pr','merge',str(pr['number']),'--repo',REPO,mode,
                        '--match-head-commit',expected,'--subject',
                        'Consolida entrega final: código e documentos validados'],
                       cwd=ROOT,check=True)
    pr = pr_state(pr['number'])
    require(pr['state'] == 'MERGED' and pr['headRefOid'] == expected and
            pr['baseRefName'] == 'main', 'Merge não confirmado para o conteúdo preparado')
    merged = pr['mergeCommit']['oid']
    (output/'merge.json').write_text(json.dumps(pr,indent=2)+'\n')
    print(f'Merge confirmado: {merged}. Pode repetir este comando para retomar.', flush=True)
    if not (output/'ci-branch.json').exists():
        (output/'ci-branch.json').write_text(json.dumps({
            'push':wait_ci(BRANCH,'push',expected),
            'pr':wait_ci(BRANCH,'pull_request',expected)},indent=2)+'\n')
    git('fetch','origin','main')
    subprocess.run(['git','merge-base','--is-ancestor',merged,'origin/main'],cwd=ROOT,check=True)
    # A árvore integrada deve conter exatamente os documentos e código preparados.
    require(git('rev-parse',merged+'^{tree}') == git('rev-parse',expected+'^{tree}'),
            'Árvore integrada diverge: não criar tag sem nova validação')
    check_tree(merged, metadata['program_files_sha256'])
    main_ci = wait_ci('main','push',merged)
    local = subprocess.run(['git','rev-parse','--verify',TAG+'^{commit}'],
                           cwd=ROOT,text=True,capture_output=True)
    if local.returncode == 0:
        require(local.stdout.strip() == merged, 'Tag local já aponta para outro commit')
    remote_tag = git('ls-remote','--tags','origin','refs/tags/'+TAG,'refs/tags/'+TAG+'^{}')
    if remote_tag:
        target = remote_tag.splitlines()[-1].split()[0]
        require(target == merged, 'Tag remota já existe em outro commit; não sobrescrever')
    else:
        if local.returncode != 0:
            git('tag','-a',TAG,merged,'-m','Entrega final: código Hash e documentação consolidados')
        subprocess.run(['git','push','origin','refs/tags/'+TAG],cwd=ROOT,check=True)
    require(git('rev-parse',OLD_TAG+'^{commit}') == BASE, 'Referência histórica mudou')
    # Atualizar somente um checkout main que aceite fast-forward com seu estado local.
    main_update = 'não há checkout local da main'
    for block in git('worktree','list','--porcelain').split('\n\n'):
        lines = block.splitlines()
        if 'branch refs/heads/main' not in lines:
            continue
        path = Path(next(line[9:] for line in lines if line.startswith('worktree ')))
        result = subprocess.run(['git','merge','--ff-only','origin/main'],cwd=path,
                                text=True,capture_output=True)
        main_update = 'atualizada' if result.returncode == 0 else 'preservada; '+result.stderr.strip()
    result = {'sourceHead':expected,'codeCommit':version['commit_programa'],'pr':pr,
              'mergeSha':merged,'ciMain':main_ci,'tag':TAG,'oldTagPreserved':True,
              'mainLocal':main_update,'branchesPreserved':True,'evidenceDir':str(output)}
    (output/'resultado.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--expected-sha',required=True)
    parser.add_argument('--check',action='store_true',help='Somente preflight; sem rede/mutações')
    args = parser.parse_args()
    version, metadata = preflight(args.expected_sha)
    if args.check:
        print('Preflight aprovado; nenhuma operação remota realizada.')
        return
    output = Path(tempfile.mkdtemp(prefix='cbd-consolidacao-publicacao-'))
    print('Evidências: '+str(output),flush=True)
    print(json.dumps(publish(args.expected_sha,version,metadata,output),ensure_ascii=False,indent=2))


if __name__ == '__main__':
    main()
