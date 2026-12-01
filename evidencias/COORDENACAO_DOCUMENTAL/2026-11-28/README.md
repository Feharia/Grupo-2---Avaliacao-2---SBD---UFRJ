# Preparação da coordenação documental — 28/11/2026

Projeto indicado pelo usuário: https://github.com/users/Feharia/projects/2.
Base ef8a4e7; branch docs/coordenacao-relatorios. O pacote inclui instruções,
referências de uso seletivo, três guias e catálogo de 16 tarefas com aceite.

## Verificação local

Antes da implementação, oito testes falharam com "publicador ainda não
implementado". Após a implementação, os oito passaram. A revisão acrescentou três
regressões; a suíte final tem 11 testes aprovados. Os testes exercitam
validação de destino e dependências, preservação de corpo/progresso,
retomada sem duplicatas, falha parcial e detecção de vínculo ausente.
**O serviço da API é em memória: não são testes contra o GitHub real.**
A regressão de push usa dois repositórios Git locais reais, com
push.followTags=true: antes enviava uma tag adicional; depois de
--no-follow-tags enviou somente a branch. As outras duas regressões
reproduzem a colisão de IDs e a perda da primeira fotografia na retomada.

Comandos:

```bash
python3 -B scripts/testar_publicacao_documental.py
python3 -B scripts/publicar_coordenacao_documental.py --check
git diff --check
git diff entrega-programa-2026-11-27 -- PrototipoIA/Implementacao
```

Catálogo: 16 tarefas, dependências acíclicas. Links relativos dos guias
conferidos. Árvore da implementação preservada. Nenhuma rodada C++ ou
experimental reexecutada por esta alteração documental/de publicação.

CLI local gh 2.45.0: flags consultadas por --help; formatos JSON conferidos
no código primário da versão (queries.go no repositório cli/cli). A versão
2.45 suporta --format json em project e --json em issue; não se utiliza
`gh pr checks --json`.

## Limitação de publicação

A API retornou "error connecting to api.github.com" neste ambiente.
Consulta do Project, envio da branch e criação das issues permanecem
pendentes de uma execução real do publicador. O plugin GitHub foi encontrado,
mas não havia instalação/conexão confirmada. Não se declara sucesso remoto.

A execução real grava antes.json, andamento.json, depois.json e
publicacao.json em diretório novo; se falhar, erro.txt. Guardar esse resultado
como evidência adicional, sem confundi-lo com os testes locais.

Fontes primárias de compatibilidade:
- https://cli.github.com/manual/gh_project_item-add
- https://cli.github.com/manual/gh_project_item-edit
- https://github.com/cli/cli/blob/v2.45.0/pkg/cmd/project/shared/queries/queries.go

## Espaços em artefatos preservados

O diff completo sinaliza espaços finais/linha vazia final nos SVGs originais
do GNUplot e no log bruto da regressão de push. Foram preservados para manter
a integridade/proveniência. Nenhum outro aviso de whitespace foi encontrado;
fontes e documentos autorais passaram na checagem com esses artefatos excluídos.
A saída integral está em whitespace.log.
