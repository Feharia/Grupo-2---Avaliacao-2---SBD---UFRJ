# Consolidação final da entrega — 01/12/2026

O programa está registrado em **3828e21c5660cb1f43c6e966d93704a84f3b9508**.
Os hashes das fontes, testes, ferramentas e configuração ligam esse commit
ao candidato medido `d95acc6 + hash-1fe318d6ce92`. O commit versiona o código;
não representa outra execução experimental. A tag de 27/11 e os CSVs originais
permanecem como referência. A identificação compartilhada das capas e dos
slides está em `relatorios/compartilhado/versao-entrega.{json,tex}`.

## Ajustes da revisão final

- A recomendação de curso 50% identifica o fill 0,7 da B+ e a diferença de
  densidade. O ganho Hash 668→375 mantém os demais parâmetros; a comparação
  375 contra 477 também inclui a folga da B+. Não foi alterado o fill padrão.
- O resultado externo 324 com fill 1,0 não foi incorporado como medição do
  grupo, por não estar acompanhado de evidência local preservada. A ressalva
  qualitativa basta para delimitar a conclusão; não houve nova bancada integral.
- A descrição do bucket distingue a referência e o candidato, sem atribuir
  alteração à função comum `hash_key`. Caminhos de A/B estão explícitos.
- Capas, identificação de versão e IA-07 apontam ao commit. Identificadores
  antigos permanecem onde descrevem a execução e a história.
- Recuperado o registro local de 13/11 e seus cinco arquivos CBD-002, que
  estavam apenas no checkout antigo da main. A proposta de memória daquela
  etapa está marcada como histórica, anterior ao contrato efetivamente adotado.

## Conjunto atual

- [Relatório técnico](../../relatorios/tecnico/relatorio-tecnico.pdf).
- [Relatório de IA](../../relatorios/ia/relatorio-ia.pdf).
- [Slides](../../relatorios/slides/apresentacao.pdf) e
  [notas](../../relatorios/slides/notas-apresentadores.pdf): 20 principais,
  cinco apoios; 28 minutos previstos e dois de margem.
- [Folha de rosto](../../relatorios/folha-de-rosto.pdf), código,
  `POST_MORTEM.md`, scripts e evidências no mesmo estado consolidado.

As frentes coordenação→B→A→C formam uma sequência de commits. A branch
`entrega/consolidacao-final` reúne essa sequência, o candidato e as revisões
posteriores. Não é preciso mesclar todas as frentes novamente. Branches e
worktrees anteriores são preservados como histórico; sua remoção não é
necessária à entrega. Instalações locais de skills não são descartadas.

## Verificação e publicação

Evidências novas em `evidencias/CONSOLIDACAO_FINAL/2026-12-01/`: 119 casos C++
normais e ASan/UBSan, 69 Python sem skips e smoke com 168 consultas/tuplas
conferidas contra SQLite. Nesta execução C++ foi usado o executor local
porque GoogleTest não estava disponível no ambiente do agente. A execução
histórica com GoogleTest/LSan permanece preservada e conferida por hashes.
O CI remoto continua exigindo GoogleTest real.

Gates documentais e inspeção visual acompanham os PDFs recompilados.
O manifesto atual é `docs/revisao-final/ARQUIVOS.sha256`; os manifestos de
etapas anteriores descrevem o estado de seus respectivos snapshots.

`scripts/publicar_consolidacao.py --expected-sha SHA_COMPLETO --check` faz
somente o preflight local. Sem `--check`, publica a branch, cria/reutiliza
um PR para main, espera os CIs do SHA exato, integra, confere a árvore e
o CI da main e publica `entrega-programa-2026-12-01`. A tag anterior não é
movida. O script aceita retomada de PR já integrado e não repete seu merge.
Não força referências, exclui branches ou altera configurações do GitHub.

A confirmação remota é emitida em `resultado.json` e no terminal. A presença
deste documento ou de um commit local não declara que push, merge ou tag
já foram publicados. Postagem no AVA e ensaio continuam atividades humanas.
