# Segunda rodada de revisões — conferências de 30/11/2026

Escopo: preservar o trabalho em andamento, ler e avaliar as três revisões
novas. Sem correções do programa/relatórios, execução do motor, testes,
benchmarks, commits ou operações remotas de escrita.

- `entradas/`: cópias integrais dos três Markdown recebidos; 536 linhas.
- `conferencias.json`: hashes, inventário, conferência da equação, consulta
  bibliográfica e recálculo descritivo a partir de CSVs já existentes.
- `checkpoint-verificado.json`: comparação dos 524 arquivos preservados com
  os manifestos e os arquivos de trabalho antes desta análise.
- `equacao-original.tex`: expressão já presente em HEAD a4a3ce6.
- `equacao-publicada-p36.png`: render da página 36 do técnico originalmente
  publicado; mostra `31` elevado ao quadrado. A inspeção visual confirma
  que a leitura `312` veio da extração linear, não da expressão impressa.

Análise e plano: `docs/revisao-final/ANALISE_NOVAS_REVISOES_2026-11-30.md`.
Checkpoint fora do Git, com alterações, PDFs compilados e renders:
`../checkpoints/2026-11-30-pausa-antes-novas-revisoes/`, considerando a raiz
do worktree documental como ponto de partida.

A consulta primária confirmou o registro
[Scientific Agent Skills](https://arxiv.org/abs/2609.00065). Isso confirma
os metadados bibliográficos; não demonstra eficácia das skills no projeto.
O recálculo sequencial/aleatório lê os CSVs preservados, sem executar novas
consultas. O estado atual de PRs e checks remotos não foi consultado.
