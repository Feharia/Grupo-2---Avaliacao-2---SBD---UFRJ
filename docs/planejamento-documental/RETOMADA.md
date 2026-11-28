# Ponto de retomada — documentação da entrega CBD

Snapshot de 28/11/2026. Ler este arquivo primeiro após compactação; ele
resume o estado, não substitui as instruções do usuário nem o enunciado.
Reconfirmar Git e autorização antes de agir, sem presumir que o snapshot
permanece atual.

## Última orientação e autorização

- **Publicação parcial confirmada pelo usuário:** a branch documental no SHA
  22ca90b foi enviada ao GitHub, DOC-00 virou issue #23 e DOC-01 #24. Depois,
  houve conflito ao adicionar conteúdo já incluído no Project. Publicador
  corrigido para reler/reutilizar itens e preservar progresso; 14 testes
  locais aprovados. Repetir `bash /tmp/publicar-coordenacao-documental.sh`.
  As 16 associações ainda aguardam confirmação real; não apagar/recriar issues.
- **Tarefa atual de coordenação:** o usuário autorizou usar o repositório
  GitHub para transmitir contexto e materializar as três frentes no Project
  ativo, cuja URL confirmou: `https://github.com/users/Feharia/projects/2`.
  Pacote portátil em `docs/coordenacao-documental/README.md`, no worktree
  `coordenacao-documental/`, branch `docs/coordenacao-relatorios`, base ef8a4e7.
  Publicação documental e criação/associação de issues fazem parte do pedido;
  produção dos relatórios continua sendo a etapa seguinte. API inacessível
  neste ambiente; não confundir pacote local com publicação remota confirmada.
- **Orientação mais recente:** outras IAs poderão produzir caminhos distintos
  da imagem apresentada. O usuário pediu escolher um deles e seguir até sua
  conclusão ou integração. Este agente escolheu **Frente B — Experimentação**.
  Escopo: metodologia/dados, custos, tabelas/gráficos, análise/recomendações;
  entrega completa e revisada para inclusão no relatório técnico. A/C ainda
  não têm responsáveis confirmados. Não assumir redação integral das três
  frentes nem interpretar a possibilidade como ordem para criar subagentes.
- Ponto de encontro com A: integrar conteúdo experimental e conferir contratos
  de M/caches/acessos/medição. Com C: fornecer evidências, sem duplicar o
  relatório de IA. Coordenar mudanças em estilo, bibliografia e integração
  comuns. O plano geral abaixo descreve o resultado conjunto, não tarefas
  exclusivas deste agente. Ver seção I de PROPOSTA.md.
- O usuário interrompeu a produção para consolidar uma estratégia documental
  com referências e skills. Solicitou proposta, não redação definitiva.
- A proposta A–H foi entregue e ainda está em avaliação. O complemento mais
  recente avaliou infraestrutura LaTeX; não implementou estilo ou amostra.
- **Correção essencial do usuário:** o trabalho de produção NÃO será dividido
  entre seis integrantes. O Codex deve produzir e integrar os materiais; o
  grupo dividirá a revisão final de documentos já completos. Não esperar
  capítulos, figuras ou LaTeX dos integrantes. Não exigir revisões humanas
  intermediárias de amostra/roteiro como condição para avançar após autorização.
- A etapa anterior foi registrar contexto e corrigir essa premissa. Isso não
  iniciou a redação. A aprovação futura da estratégia, como agora proposta,
  libera preparação e produção completa, com verificações internas; depois
  vêm revisão humana final, correções pelo Codex e aprovação do conjunto.
- O pedido atual autoriza publicar a coordenação em branch documental e no
  Project indicado. Não autoriza merge na main, alteração da tag/programa ou
  envio ao AVA. Sempre registrar fatos relevantes no POST_MORTEM.
- Entrega em **29/11/2026**, apresentação em **09/12/2026**, confirmadas pelo
  usuário. Seis integrantes dedicados à revisão. Horário do AVA não informado;
  não presumir 23:59. Ignorar a data incorreta impressa no PDF.

## Onde trabalhar e o que preservar

Diretório-pai (não é um repositório Git):
`/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados`.

Worktree documental ativo: `analise-experimental-entrega/`, branch
`analise/resultados-entrega`, HEAD/base no snapshot
`ef8a4e780f3982231a7a7b68d0cfdb74aedb5737`.

Status local esperado, sem stage/commit:

```text
 M POST_MORTEM.md
?? analise/
?? docs/planejamento-documental/
?? scripts/
```

Esses arquivos são trabalho preservado, inclusive análise anterior; não os
limpar ou sobrescrever. Os diretórios de outros worktrees também contêm
pendências próprias, que não pertencem a esta tarefa.

- Programa congelado: tag `entrega-programa-2026-11-27`, commit
  `d95acc612b7885e6d35839f15c227c1cd527fca0`.
- Registros integrados: `ef8a4e780f3982231a7a7b68d0cfdb74aedb5737` (PR #22);
  implementação idêntica à tag. CI da main aprovado no histórico recebido.
- Checkout `entrega-programa-2026-11-27/`: detached limpo para consultar código.
- Checkout `Grupo-2---Avaliacao-2---SBD---UFRJ/`: HEAD local antigo `4091762`,
  embora contenha as skills novas e alterações do usuário. **Não usá-lo como
  implementação atual nem resetar suas mudanças.**
- Checkout `pr19-slot-prefetch/`: HEAD antigo `2cd1696`, com registros próprios.
- Checkout `registros-finais-entrega/`: HEAD `7877458`, registros anteriores
  ao squash; não é o worktree documental ativo.
- Instruções e contexto inicial ficam no diretório-pai: `AGENTS.md` e
  `codex_context/`. São históricos; não reabrir bugs antigos por presunção.

## Arquivos de leitura para continuar

1. [PROPOSTA.md](PROPOSTA.md): estratégia completa A–G e complemento LaTeX H.
   E/G/H já corrigidos para produção pelo Codex e revisão final pelo grupo.
2. [INVENTARIO.json](INVENTARIO.json): materiais, hashes, skills, limitações
   e presença/versões das ferramentas LaTeX.
3. `../../POST_MORTEM.md`: entradas finais registram análise, interrupção,
   âncoras, complemento LaTeX e correção da divisão de trabalho.
4. Enunciado no diretório-pai:
   `Avaliacao_2_v2_Indexacao_e_Processamento_de_Consultas-1.pdf` (8 páginas,
   já lido integralmente). Fonte máxima de requisitos; não reler bibliotecas
   inteiras para retomar. Código/evidências determinam os fatos documentáveis.
5. `docs/ENTREGA_PROGRAMA.md` e `evidencias/CONGELAMENTO/README.md` no worktree:
   índices da entrega e dos resultados oficiais.

## Evidências e análise que já existem

Rodada oficial: `evidencias/CONGELAMENTO/2026-11-27-entrega/`, com aceitação,
CSVs, entradas, scripts, logs e hashes. Resultados previamente conferidos:
697 medições, 168 combinações, 132 registros N/A; matriz obrigatória com
108 execuções/12 N/A, nenhum caso obrigatório ausente ou inviável; comparação
SQLite sem divergências de contagem/checksum. Todas as combinações medidas
convergiram em I/O; sete não convergiram em tempo. São resultados anteriores,
não testes reexecutados nesta etapa.

Revisão local anterior registrou 114 testes C++ e 69 Python; CI normal e
ASan/UBSan aprovado. LeakSanitizer permanece limitação conhecida, não validação
concluída. Não declarar prova universal de correção ou cobertura integral.

Análise anterior, preservada como **provisória**:

- `analise/entrega-2026-11-27/{README,ANALISE,VALIDACAO}.md` e `validacao.json`;
- `gerado/`: 12 figuras PDF/SVG/PNG, caderno PDF, 16 CSVs e proveniência;
- `scripts/analisar_experimentos.py` e `scripts/verificar_analise.py`;
- geração usa Python padrão e GNUplot 6, sem executar novamente o motor;
- validação independente SQL de 168 medianas e 84 deltas; segunda geração
  reproduziu os CSVs. Preservar dados brutos e saídas antigas.

Cuidados já identificados: LRU/MRU usam repetições comuns pareadas (297 pares,
84 casos); o delta é mediana(MRU−LRU) / mediana(LRU), não mediana dos
percentuais. Comparação pontual entre caminhos usa três lotes comuns a todos
os caminhos/políticas; leituras pontuais são por lote, não por consulta.
Não misturar essas coortes. Contagens medem transferências arquivo↔buffer,
não I/O físico do SSD. Tempo é complementar. Zero, ausente e N/A são distintos.

Os gráficos ainda precisam de seleção e adequação editorial (dimensões,
rótulos, cores redundantes, escalas, legendas). Não promover os 12 a finais
automaticamente. Não calibrar fórmulas para coincidir com observação e não
inventar escalabilidade a partir de uma única escala/M.

## Referências e skills: limites que não podem se perder

Referências no diretório-pai `referencias/`. Pacote extraído com 52 hashes
válidos e conteúdo idêntico ao ZIP. `INVENTARIO.json` registra os arquivos.

- Views and Beyond: PDF de **93 páginas parcial**, não livro integral.
- ISO 29119-3: **redline de 274 páginas**; distinguir texto vigente/suprimido.
- ISO 42010 integral indisponível; Hellerstein/Graefe oferecidos por links,
  textos não recuperados na consulta anterior. Não alegar leitura integral.
- TPC-H é referência metodológica, não nova carga a implementar. Não alegar
  conformidade ISO, auditoria TPC ou selo SIGMOD. Não publicar automaticamente
  cópias licenciadas de normas/livros no repositório público.
- `skill_creation_prompts.md` é material a avaliar, não ordem para executar
  todos os prompts ou criar cinco skills imediatamente.

As oito skills avaliadas estão em
`Grupo-2---Avaliacao-2---SBD---UFRJ/.agents/skills/`: scientific-writing,
scientific-visualization, experimental-design, statistical-analysis,
uml-and-software-architecture-visualization, pdf, skill-creator, evaluate-skill.
Seus SKILL.md já foram lidos. Nenhum pipeline/benchmark delas foi executado.

Uso seletivo: escrita e visualização proporcionais; DOE/inferência não são
automáticos para contagens determinísticas. Não substituir GNUplot por uma
stack nova por preferência de skill. Recursos auxiliares UML e `plugin-eval`
estão ausentes. Há versões distintas de skill-creator; escolher/pinar uma
se for realmente usada. Não inserir autocitações não verificadas.

Proposta: inicialmente dois adaptadores mínimos —
`dbms-experimental-evaluation` e `technical-documentation-review` — apenas
após aprovação e dentro do piloto. Arquitetura, testes e IA podem começar
como perfis/templates. Nenhuma nova skill foi criada até este snapshot.

## Decisões editoriais ainda propostas

- Dois relatórios principais LaTeX, A4, uma coluna, 11 pt, margens ~25 mm,
  **scrreprt + cbd-report.sty**, Latin Modern, LuaLaTeX/latexmk/Biber.
- Estilo pequeno; conteúdo e metadados independentes; bibliografia comum,
  citações numéricas por ordem de menção; booktabs/longtable; figuras vetoriais.
- Pasta futura `relatorios/` com compartilhado, tecnico, ia, exemplo e build
  separado/ignorado. Não mover dados/gráficos existentes nem criar classe própria.
- Ambiente: TeX Live 2023, KOMA-Script 3.41, LuaHBTeX 1.17.0, latexmk 4.83,
  Biber 2.19 e pacotes relevantes encontrados. **Combinação não compilada.**
- **Ainda não existem** `relatorios/`, `.sty`, amostra ou relatórios definitivos
  desta etapa. Nenhuma instalação/atualização foi feita.
- Piloto de preparação/amostra/adaptadores limitado a 60 minutos; se bloquear
  conteúdo, simplificar suportes. Não criar nova skill de LaTeX por padrão.

## Próximo fluxo, quando autorizado

Este é o fluxo geral da entrega. Para este agente, aplicar somente o escopo
de B e encaminhar os pontos de integração às outras frentes; não reassumir
toda a produção por causa dos itens gerais abaixo.

1. Incorporar eventuais ajustes do usuário e consolidar a estratégia.
2. Produzir roteiro, matriz de requisitos/evidências, bibliografia, estilo
   mínimo e amostra; verificar internamente sem aguardar tarefas do grupo.
3. Produzir e integrar relatórios, figuras, complementos necessários e slides;
   conferir código congelado, números, fontes, histórico e PDFs renderizados.
4. Entregar **conjunto completo** e roteiro de conferência aos seis revisores:
   R1 editorial/completude, R2 arquitetura/decisões, R3 método/modelos,
   R4 resultados/figuras, R5 testes/evidências, R6 IA/post-mortem.
5. Incorporar os apontamentos, validar novamente o conjunto e obter aprovação
   humana final. Submissão e operações remotas exigem instrução apropriada.

Sem metas de páginas. Não inventar resultados, decisões, autoria, prompts ou
baseline bruta inexistente. Distinguir justificativa reconstruída e hipótese
retrospectiva. Cada informação tem um local principal; não multiplicar
documentos por template. Novos experimentos ou mudanças no programa congelado
ficam fora do escopo documental e precisam de autorização específica.
