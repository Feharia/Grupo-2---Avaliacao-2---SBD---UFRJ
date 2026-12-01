# Entrega A e relatório técnico integrado

Branch `docs/frente-a`, derivada da entrega B `83cfb5b`. Programa documentado:
`entrega-programa-2026-11-27`, commit `d95acc612b7885e6d35839f15c227c1cd527fca0`.
Nenhuma alteração da implementação congelada ou dos resultados oficiais.

## Produtos

- `relatorios/tecnico/relatorio-tecnico.pdf`: técnico A+B completo para revisão
  final do grupo, com os seis integrantes/DREs enviados pelo usuário.
- Três capítulos A em `relatorios/tecnico/secoes/a-*.tex`: objetivo/escopo,
  dados/arquitetura e decisões/testes; apêndice `a-apendice.tex` com os campos.
- Quatro diagramas `a-*.dot` em `relatorios/tecnico/figuras/`, exportados em
  PDF/SVG/PNG: módulos/quatro camadas, esquema lógico, formato físico e execução.
- `relatorios/compartilhado/cbd-report.sty`: estilo pequeno sobre scrreprt,
  reutilizável pela Frente C, com identificação e bibliografia compartilhadas.
- `relatorios/exemplo/amostra-editorial.pdf`: validação interna do estilo,
  incluindo código, pseudocódigo, equação, gráficos e tabela multipágina.
- `gerado/`: esquema/36 campos, catálogo de 114 casos C++ e 69 Python,
  fingerprints e proveniência da extração. Os testes são históricos,
  não novas execuções do motor nesta tarefa.
- `RASTREABILIDADE.csv`: 24 tópicos que ligam escolhas do enunciado,
  labels dos capítulos e símbolos das fontes. `REFERENCIAS.md` registra
  consultas seletivas e limites de acesso às referências/skills.
- `evidencias/FRENTE-A/2026-11-28/`: conferências e revisão independente.

O escopo corresponde a DOC-A1/#25, A2/#26, A3/#27, DOC-01/#24 e DOC-I1/#34.
O conteúdo da Frente C não foi editado; DOC-I2, revisão conjunta dos dois
relatórios, depende de sua entrega. Revisão interna/IA não é aprovação humana.

## Compilação e verificação

Consulte [relatorios/README.md](../../relatorios/README.md) para dependências,
compilação e a interface compartilhada com C. Na raiz deste checkout:

```bash
make -C relatorios tecnico exemplo
make -C relatorios verificar
python3 -B scripts/verificar_relatorio_tecnico.py --render
```

A verificação recompõe o inventário contra a tag e os XMLs/logs preservados,
confere identificação, fontes efetivamente compiladas, referências/citações,
fontes embutidas e dimensões/fontes dos diagramas. Também chama o gate
numérico de B. Não executa C++, não refaz a rodada e não move a tag.
O PDF deve estar atualizado: entradas TeX/Bib/figuras mais novas que ele
reprovam o gate, indicando recompilação. Não usar Python com `-O`.

Para reproduzir só o inventário, usar um destino novo e comparar o JSON:

```bash
trabalho_a=$(mktemp -d /tmp/cbd-inventario-a-XXXXXX)
python3 -B scripts/inventariar_frente_a.py --saida "$trabalho_a/inventario"
cmp docs/frente-a/gerado/inventario.json "$trabalho_a/inventario/inventario.json"
```

O extrator é específico das declarações literais de BaseTable da tag,
não um parser C++ genérico. Valores de tipo/tamanho foram confrontados
com os CSVs; o catálogo C++ também é confrontado com os nomes dos XMLs.

## Diagramas e decisões

As vistas são mapas arquiteturais/fluxos, não UML formal. Graphviz DOT
permite manter fontes editáveis e renderização local determinística no
layout. Legendas delimitam o escopo: relações geradas não são um sistema
de FKs; blocos/registro não estão desenhados em escala; fluxo ilustrado
é de acesso indexado. Uma alternativa seria sequência UML, mas acrescentaria
participantes e mensagens sem ajudar a explicação das fronteiras escolhidas.

Justificativas sem registro de aprovação são identificadas como análise
retrospectiva. A interpretação de `natural_join` explicita campos PK/FK,
concatenação dos operandos e referência JOIN ON, distinguindo-a de NATURAL
SQL literal. M inclui índices, tem cobrança de auxiliares e não é RSS.
O catálogo persiste resumo, sem recuperação completa do banco em outro
processo. Esses limites não foram encobertos por diagramas ou terminologia.

## Ponto de encontro com C e revisão humana

C pode reutilizar `compartilhado/cbd-report.sty`, `integrantes.tex` e a
bibliografia, mantendo seu título/composição independentes. Deve conferir
suas fontes com o código e os registros históricos, sem atribuir autoria
ou aprovações por inferência. A distinção entre teste/correção/experimento
está estabelecida no capítulo A de validação e nos limites experimentais B.

A revisão final dos seis integrantes ocorre sobre os dois relatórios
completos. Este técnico fornece a parte pronta; não distribui tarefas de
redação entre eles nem antecipa a aprovação para postagem.

Publicação confirmada pelo usuário: [PR #40](https://github.com/Feharia/Grupo-2---Avaliacao-2---SBD---UFRJ/pull/40),
SHA `44e40a9`, sobre `docs/frente-b`. As cinco tarefas estão em Done no Project;
comprovante em `evidencias/FRENTE-A/2026-11-28/publicacao/`. O usuário confirmou
depois os seis checks do CI aprovados, também registrados nessa pasta.
Não houve merge; revisão humana segue pendente. O PDF está nesta branch,
em `relatorios/tecnico/relatorio-tecnico.pdf`, e ainda não foi integrado à main.
Não realizar merge na main ou postagem no AVA sem instrução do usuário.
