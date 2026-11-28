# Como usar os materiais compartilhados

O pacote de referências é apoio, não um novo escopo. Não carregar todos os
PDFs/skills em todas as tarefas. Consulte este mapa, o arquivo necessário e
o trecho relacionado à afirmação que está produzindo.

## Distribuição e integridade

O usuário possui `referencias/` fora do Git, com `referencias_cbd.zip`, extração,
Views and Beyond, ISO 29119-3 redline e prompts de skills. Pode compartilhar
esse conjunto separadamente. O índice com nomes/hashes está em
`../planejamento-documental/INVENTARIO.json` (caminhos são relativos à máquina
original; adapte o prefixo, não suponha a existência do mesmo diretório).
O ZIP tinha 52 hashes válidos e extração idêntica; isso confirma integridade
contra o pacote, não substitui avaliação de autoria/edição.

No GitHub publicamos instruções e índice, não cópias automáticas das normas
licenciadas/livros. Quem receber o pacote coloca-o em pasta local fora dos
arquivos versionados ou aponta seu caminho. Não adicionar toda a pasta ao
Git por conveniência. Citações referenciam a fonte original, não o ZIP.
Se não receber um arquivo, registrar ausência e consultar a fonte primária
por link; não fingir acesso ou concluir leitura a partir de um índice.

## Consulta por finalidade

| Fonte | Frente/uso proporcional | Limites |
|---|---|---|
| Enunciado | Todas; requisitos e entrega | PDF no próprio repo; ignorar data impressa |
| Gopen/Swan, MIT, Google TW | Todas; estrutura, clareza, figuras/legendas e revisão | Não impor IMRAD ou extensão artificial |
| IEEE 42010, SEI Views and Beyond | A; leitores, vistas, relações, interfaces e decisões | 42010 integral indisponível; V&B local tem 93 páginas parciais, não capítulos completos |
| arc42 | A; conferência complementar de contexto/blocos/decisões | Não preencher todas as seções nem duplicar outro SAD |
| Hellerstein, SQLite, PostgreSQL | A; precisão e exemplos de documentação | Implementação própria vem da tag; não importar MVCC/parser/arquitetura alheia |
| ISO 29119-3, NASA, SQLite Testing | A/C; objetivos, casos, procedimentos, oráculos, logs/resultados | ISO local é redline de 274 páginas: distinguir texto vigente e suprimido; sem alegar conformidade |
| TPC-H, SIGMOD ARI, Fair Benchmarking | B; transparência, configuração, comparabilidade, artefatos | Não implementar TPC-H, não alegar auditoria/selo |
| NIST | B; unidades experimentais, descrição/variabilidade/pareamento | Sem inferência decorativa para contagens determinísticas |
| Shapiro e Graefe | B; premissas e interpretação de algoritmos de junção | Conferir modelo versus implementação; nenhum ajuste só para reduzir erro |
| ACM/PVLDB/IEEE editorial | Todas; tabelas, equações, algoritmos e referências | Não aplicar classes, duas colunas, metadados de congresso ou limites de páginas |

O pacote contém recortes Google/MIT, arc42/SQLite/PostgreSQL, NASA, NIST,
TPC-H 3.0.1, Fair Benchmarking e Shapiro. Hellerstein/Graefe estavam por link;
as tentativas anteriores não recuperaram o texto. O template SEI tinha link,
não cópia integral local. Leitura do material completo depende de acesso real.
A matriz detalhada B da proposta registra os recortes/prioridades e links.

## Skills: usar instruções efetivamente acessíveis

O inventário registra oito SKILL.md e suas origens/versões declaradas. Na
máquina original eles estão no checkout antigo em `.agents/skills/`; não
são automaticamente transportados por este pacote nem prova de eficácia.
Compartilhar os arquivos correspondentes ou obter as versões registradas
antes de alegar utilização. O código a documentar continua sendo o da tag.

- scientific-writing: revisão de clareza/evidência; não importar processos de
  periódicos/biomedicina ou autocitações sem verificar pertinência/metadados.
- scientific-visualization: B e diagramas de A/C; legibilidade, escalas,
  cores redundantes, unidades e proveniência. Não exige trocar GNUplot.
- experimental-design: B, para auditar premissas/limites; não descrever
  randomização ou pré-registro retrospectivamente nem executar novo DOE.
- statistical-analysis: B, quando uma pergunta exigir método apropriado;
  não impor p-valores, ANOVA ou intervalos inferenciais aos dados por padrão.
- uml-and-software-architecture-visualization: A; vistas seletivas/fontes
  editáveis. Recursos adjacentes estão ausentes na instalação original.
- pdf: renderizar e inspecionar; não trocar LaTeX por ReportLab por default.
- skill-creator/evaluate-skill: só se necessárias ao suporte mínimo. Há duas
  versões de skill-creator; plugin-eval não está disponível no ambiente original.

Nenhuma nova skill especializada foi criada. Foram propostos apenas dois
adaptadores mínimos: avaliação experimental e revisão documental. Arquitetura,
testes e post-mortem podem usar perfis deste pacote. Não executar todos os
prompts de `skill_creation_prompts.md` nem deixar skills bloquearem a redação.
