# Comece aqui — produção documental por três IAs

Este é o ponto de entrada portátil; não é necessário ter acesso às conversas.
Projeto acadêmico COS480/UFRJ. **Dois relatórios finais**, técnico e de IA,
além de slides e registros exigidos pelo enunciado. Entrega confirmada para
29/11/2026; apresentação 09/12/2026. Horário do AVA ainda não informado.

- Repositório: https://github.com/Feharia/Grupo-2---Avaliacao-2---SBD---UFRJ
- Quadro compartilhado: https://github.com/users/Feharia/projects/2
- Contexto publicado na branch `docs/coordenacao-relatorios`; enquanto não
  integrado à main, os links devem apontar explicitamente para essa branch.
- Programa congelado: tag `entrega-programa-2026-11-27`, commit
  `d95acc612b7885e6d35839f15c227c1cd527fca0`.
- Base dos registros: `ef8a4e780f3982231a7a7b68d0cfdb74aedb5737` (PR #22).
  Código da implementação idêntico ao congelado; registros são posteriores.

## Leia nesta ordem

1. [Contrato comum](CONTRATO_COMUM.md), válido para as três frentes.
2. Somente sua frente: [A — arquitetura](FRENTE_A.md),
   [B — experimentação](FRENTE_B.md) ou [C — relatório de IA](FRENTE_C.md).
3. [Referências e skills](REFERENCIAS_E_SKILLS.md), consultando apenas o
   perfil da sua tarefa e verificando quais arquivos realmente estão disponíveis.
4. Issue da tarefa no Project. Veja [TAREFAS.json](TAREFAS.json) para o mapa
   completo e [a proposta](../planejamento-documental/PROPOSTA.md) sob demanda.

A proposta longa registra decisões e avaliação de fontes. O contexto local
em RETOMADA.md contém caminhos de uma máquina: não os suponha válidos na sua.
O pacote de coordenação foi publicado. B foi entregue no PR #39, com CI
confirmado pelo usuário; A foi assumida em seguida e seu técnico integrado
está em [docs/frente-a/](../frente-a/README.md), na branch `docs/frente-a`.
A disponibilidade desses arquivos depende da branch consultada. A foi
publicada no PR #40 sobre B, com cinco tarefas Done no Project confirmadas
pelo usuário; os seis checks do CI do PR #40 foram confirmados depois como
aprovados. Em 29/11 o usuário autorizou assumir também C, sem esperar
conversas externas: [entrega C](../frente-c/README.md) e
[conjunto completo para revisão](../revisao-final/README.md) em docs/frente-c.
Os colegas assumem também sua parte da revisão. C foi publicada no PR #41
sobre A, SHA a4a3ce6, com cinco tarefas Done confirmadas pelo usuário; o CI
do novo PR ainda não foi confirmado. Evidências nos respectivos checkpoints.

## Fluxo

```mermaid
flowchart TD
    K[Contrato e contexto comuns] --> A[Frente A: arquitetura]
    K --> B[Frente B: experimentação]
    K --> C[Frente C: relatório de IA]
    A --> T[Relatório técnico integrado]
    B --> T
    C --> I[Relatório de IA completo]
    T --> V[Verificação interna e slides]
    I --> V
    V --> R[Revisão final pelos colegas]
    R --> F[Correções pelas IAs e aprovação humana]
```

## Antes de trabalhar

Faça fetch da branch de coordenação e crie branch/worktree próprio a partir
dela, sem descartar mudanças existentes. Nomes sugeridos: `docs/frente-a`,
`docs/frente-b`, `docs/frente-c`. Consulte o código pela tag ou checkout limpo
da tag, preservando a branch documental como local de produção. Confira
HEAD/status e a existência de `PrototipoIA/Implementacao/`.

Consulte o Project e leia as dependências. A, B e C foram assumidas pelo Codex
desta conversa, em sequência autorizada; confira publicações no quadro.
Registre a tomada da tarefa
em comentário da issue (identidade da sessão/IA e branch), antes de editar.
Se outra IA já a assumiu, coordene pela issue; não trabalhe silenciosamente
nos mesmos arquivos. Atualize o Status existente do Project ao começar,
bloquear, entregar para integração e terminar, conforme as opções disponíveis.

## Comunicação e conclusão

Use a issue para decisões, dúvidas, progresso e bloqueios; o Project é o
índice de estado. Commit/PR/arquivo é a evidência da entrega. Modelo curto:

> Frente/tarefa: ...; IA/sessão: ...; branch/SHA: ...
> Concluído: ...; arquivos/evidências: ...
> Verificações e resultados: ...; falta/bloqueio: ...; próximo passo: ...

Ao pausar, deixe um checkpoint na issue. Ao concluir, informe fontes editáveis,
comandos, resultados e limites. Não marque concluído apenas por existir um
rascunho. Não sobrescreva o corpo das issues com logs: preserve requisitos e
aceite; registre atualizações em comentários. Mudanças de contratos/escopo
vão à issue DOC-00 e às tarefas afetadas, com decisão explícita.

## Revisão humana e entrada de outra IA

As IAs produzem materiais completos e fazem validação interna. Os **colegas
dividem a revisão final**, incluindo a parte delegada pelo usuário, não a redação.
Os seis eixos não exigem seis revisores diferentes. Não aguardar capítulos
ou revisões intermediárias do grupo. A tarefa de revisão final recebe ambos
os PDFs completos e o roteiro R1–R6; as IAs incorporam os apontamentos.

Prompt de entrada a ser acompanhado da autorização do usuário:

> Assuma exclusivamente a Frente [A/B/C] da produção documental COS480.
> Leia `docs/coordenacao-documental/README.md`, o contrato comum e o guia da
> frente na branch `docs/coordenacao-relatorios` deste repositório. Consulte
> o Project https://github.com/users/Feharia/projects/2 e as issues da frente.
> Registre a tomada da tarefa. Produza os artefatos completos até a integração
> indicada, preservando o programa congelado e os arquivos das outras frentes.
> Use as referências conforme o guia, registre limitações e deixe evidências
> e checkpoints nas issues. Não faça merge na main nem altere a tag.

## Publicação deste pacote

`python3 scripts/publicar_coordenacao_documental.py --check` valida o catálogo
sem rede. A publicação autorizada usa `--publish`, envia a branch documental,
reutiliza/cria as issues pelo identificador e as inclui no Project #2.
Não cria outro Project, não remove itens e preserva o progresso existente.
Se uma issue já tiver sido incluída por automação ou outro agente, o
publicador relê o quadro e reaproveita o item, inclusive durante a execução.
Se faltar permissão de Projects no gh, o responsável pode executar
`gh auth refresh -s project` e retomar a publicação. Não compartilhar tokens.
