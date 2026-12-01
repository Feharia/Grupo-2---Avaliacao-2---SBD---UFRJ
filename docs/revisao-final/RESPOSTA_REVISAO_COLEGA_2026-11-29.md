# Resposta aos apontamentos da revisão dos relatórios

Leitura crítica inicial em AVALIACAO_REVISAO_COLEGA_2026-11-29.md.
Esta resposta registra o tratamento posterior autorizado pelo usuário.
Programa d95acc6 e rodada oficial preservados; mudanças em branch documental
local `docs/revisao-relatorios`. Não substitui a aprovação final do grupo.

| Item | Tratamento realizado | Onde conferir |
|---|---|---|
| 1 — D/E | Explicitado que os secundários não clustering não são usados; distinguido o caminho clustering da API. Cobertura nominal não é evidência de efeito do índice. | Técnico, resultados de junções; b-resultados.tex |
| 2 — BNL | Retirada a justificativa insuficiente de que cobrança auxiliar determina chunk 16; registrada intenção histórica de observar políticas com cache. Medidos 16/26 com M32 nas duas políticas, três vezes. | Técnico, modelo BNL e estudo suplementar; b-modelos.tex, b-sensibilidade.tex |
| 3 — M2 | Razão técnica retrospectiva identificada, sem alegar ótimo ou história não registrada. Medidos M2/4/8 nos mesmos lotes DRE e políticas. Vantagem do Hash diminui em LRU, permanece nos valores testados. | Técnico, metodologia, estudo e recomendações |
| 4 — Hash | Retirado argumento de “chave inteira”; análise inicial seguida, após autorização, de candidato com módulo euclidiano nos arquivos/índices e mistura temporária preservada. Validado: 119 C++ normais/sanitizers, 69 Python, SQLite/matriz e 16 reduções/152 empates de E/S. | Técnico, capítulo do candidato e apêndice completo; IA-07; evidencias/HASH-INTEIROS/2026-11-29/ |
| 5 — B/D | Legenda e discussão deixam explícitas duas mudanças: lado ordenado e organização de Aluno. Não se atribui efeito causal isolado ao secundário. | Técnico, Figura 6.2 e discussão das junções |
| 5 — campos | Justificativa retrospectiva do recorte escalar/variável, sem inventar experimento com coleções. | Técnico, dados e chaves |
| 5 — Heap | Preservada decisão já explicitada de apêndice/RIDs/lacunas. Não removido mapa nem criada nova política de colocação sem defeito funcional demonstrado. | Técnico, decisões Heap |
| 5 — entrega | Arquivos existem na cadeia documental; integração continua separada e posterior à revisão. Não realizado merge nesta tarefa. | docs/revisao-final/README.md |
| 6 — histórico IA | Preservadas ausência da primeira resposta literal, baseline real e distinção entre correção, memória, E/S e tempo. Acrescentada revisão posterior e efeitos do estudo de configuração, sem contá-lo como refatoração. | IA, análise crítica |
| Novos testes do colega | Não recebidos scripts/SHA/logs. Não incorporados como execução reproduzível do grupo. O estudo de chunk/M foi refeito localmente com artefatos próprios. | Manifesto/48 resultados em evidencias/REVISAO_RELATORIOS/2026-11-29-correcao/ |

Slides e roteiro foram atualizados, incluindo estudo suplementar e limites.
Os gráficos originais continuam vinculados à rodada oficial. As tabelas
suplementares têm três repetições por condição, sem inferência temporal.

A revisão independente dos novos conteúdos reconferiu dados/controles e
identificou uma frase remanescente sobre não testar outras memórias;
corrigida para delimitar a rodada principal e remeter ao estudo posterior.
A aprovação humana continua pendente. Posteriormente, o usuário delegou
a decisão sobre hash. O candidato foi implementado, testado e recomendado,
sem substituir a tag, os dados anteriores ou criar um SHA inexistente.
A faixa alta por curso caiu de 668 para 375 transferências e muda a
recomendação naquele domínio. Os gráficos/tabelas históricos estão
identificados como referência, separados dos resultados novos. Commit,
publicação, integração e aprovação para postagem não foram realizados.
