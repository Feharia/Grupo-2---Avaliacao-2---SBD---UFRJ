# Frente B — checkpoint de execução

Atualização final de 29/11: após autorização para decidir, candidato de hash
validado com1004medições/168configurações;504operações pareadas dão16reduções
e152empates, sem aumentos deR/W. Nova recomendação para curso50%:
Hashclustering375, B+477, no domínio medido. Capítulo/apêndice próprios
preservam resultados anteriores e distinguem7/37grupos sem convergência
temporal. Ver docs/revisao-final/DECISAO_HASH_2026-11-29.md. Publicação de B
abaixo é histórica; nova revisão local não atualizou o Project remoto.

## Correções locais posteriores — 29/11

Em `docs/revisao-relatorios`, derivada de C: ajustadas interpretações D/E e
B/D, justificativas de chunk/M e recomendações. Estudo suplementar da mesma
implementação tem 48 execuções e 18 controles de E/S, separados da rodada
oficial. Evidências em `evidencias/REVISAO_RELATORIOS/2026-11-29-correcao/`.
A publicação original de B descrita abaixo permanece histórica; a prévia
isolada não foi reescrita. Usar o técnico integrado para esta revisão.

Branch: `docs/frente-b`. Worktree: `frente-b-experimentacao`.
Base publicada: `7f9f2b29682633f53ae6a717e5ddc63b9fac207a`.
Programa congelado: `d95acc612b7885e6d35839f15c227c1cd527fca0`.

## Estado em 28/11/2026

O usuário autorizou a execução completa de B, sem aprovações intermediárias.
Após a pausa por quota, autorizou explicitamente a retomada. Produção dos
quatro capítulos, apêndice e oito gráficos concluída; validação final aprovada.

- DOC-B1/#28: metodologia escrita; 697 medições/168 combinações; fronteiras,
  oráculos, coortes, convergência e limitações documentados. SQL independente
  confirma 168 medianas, 84 deltas e 297 pares.
- DOC-B2/#29: oito figuras PDF/SVG/PNG, 168 modelos recalculados, tabelas
  completas de custos/buffer e 31 estruturas de ocupação. Seis testes de análise e cinco de publicação OK.
  Maior diferença entre equações e CSV: 0,04645 bloco, dentro do
  arredondamento a uma casa decimal. Rascunhos anteriores preservados.
- DOC-B3/#30: resultados e recomendações escritos, com limites de inferência
  explícitos. Prévia isolada compilada; última compilação incorpora as
  métricas de expulsões sujas e gravações forçadas apontadas pela revisão.
- Revisão independente realizada; ajustes incorporados e reconferidos. Revisão humana final continua pendente (DOC-R1).
- Sem edição do motor, dados oficiais, main ou tag. Sem nova rodada da bancada.

## Publicação e ponto de encontro

Publicação confirmada pelo usuário: SHA
`83cfb5b46e30483260936647cc6677ca53565449`, PR #39 contra
`docs/coordenacao-relatorios`. DOC-B1/#28, B2/#29 e B3/#30 estão em Done
no Project #2. Comprovante preservado em
`evidencias/FRENTE-B/2026-11-28/publicacao/publicacao.json`.

Prévia final: 34 páginas inspecionadas, sem Overfull nem referências ausentes.
Evidências, README de integração e POST_MORTEM consolidados. Produção B entregue;
infraestrutura comum e integração A+B pertencem a DOC-01/DOC-I1.
CI do PR #39 confirmado posteriormente pela saída enviada pelo usuário:
seis checks aprovados (normal, sanitizers e gate em push/pull_request),
sem checks pendentes/falhos. Runs 46212439938 e 46212447062. Comprovante
estruturado ao lado de publicacao.json. O publicador não fez essa consulta.
Revisão humana final pendente. Não houve merge nem envio de main/tag.

## Âncoras para retomada

M inclui páginas de índice na reserva da operação medida. Buffer invalidado
entre repetições; page cache do SO não esvaziado. b físico e d denso são
parâmetros distintos. ResultSink não materializa relação de saída. Consultas
pontuais entre caminhos usam três lotes comuns; comparação de políticas usa
3–10 pares por caminho. Repetições não são bases independentes.

Skills utilizadas: scientific-writing, scientific-visualization, pdf e
requesting-code-review. Referência da biblioteca de skills verificada em
arXiv:2609.00065; não se alega eficácia da ferramenta. Bibliografia seletiva
verificada; normas/livros não são redistribuídos nem se alega conformidade.
