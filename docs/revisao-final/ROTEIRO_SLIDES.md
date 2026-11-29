# Roteiro de apresentação e conferência

Os 17 slides derivam dos dois relatórios, sem um tempo de fala imposto:
o enunciado consultado não informa duração. O grupo deve ensaiar e adequar
o ritmo ao tempo comunicado pelo professor. As notas são apoio para explicar
o mecanismo; não são texto para ler integralmente em voz alta.

| Slide | Mensagem e ponto a explicar | Fonte para estudo |
|---|---|---|
| 1 | Identificar grupo/disciplina e o programa congelado | Capas e tag |
| 2 | A pergunta é condicional à carga; blocos são a métrica principal | Técnico, escopo |
| 3 | Explicar as responsabilidades e onde a contagem começa/termina | Técnico, arquitetura |
| 4 | Distinguir 84 molduras físicas, reserva M e memória do processo | Técnico, dados/contratos |
| 5 | Mesmo código/dados, repetições adaptativas e limites da referência SQLite | Técnico, metodologia |
| 6 | Quando a pequena cabe, preparar ordenação pode custar sem benefício | Técnico, junções pequenas |
| 7 | Ler o eixo logarítmico e apontar mecanismo por organização | Técnico, figura grande--grande |
| 8 | Relacionar 3395 ao uso da ordem e 4840 ao pré-particionamento da interna | Técnico, tabela de junções |
| 9 | Lote de mil chaves não é uma única busca; primário/secundário diferem | Técnico, seleções pontuais |
| 10 | Acesso disperso no secundário pode perder para scan em faixa grande | Técnico, faixas |
| 11 | Política não tem vencedor universal; fórmulas não provam correção | Técnico, políticas/modelos |
| 12 | Por que os 40 testes iniciais não pegaram a B+ inválida | IA, IA-01 e oráculos |
| 13 | Dar um exemplo concreto de requisito, regressão e patch mínimo | IA, IA-02–IA-04 |
| 14 | Mudar o contrato aplicado muda o cache; aceitar custo não é ocultar alerta | IA, IA-06 |
| 15 | Delimitar estresse, sanitizers e ausência de resposta literal inicial | IA, testes/limitações |
| 16 | Recomendar conforme a carga, sem extrapolar para manutenção/carga mista | Técnico, conclusão |
| 17 | Explicar fontes/evidências e a responsabilidade humana pela entrega | IA, post-mortem; enunciado §7.3 |

Os gráficos dos slides são seleções simplificadas, geradas das medianas já
validadas; não são novas medições. Duas figuras com fontes Gnuplot/TSV e
proveniência em relatorios/slides/figuras/. Cores são redundantes com símbolos,
e os eixos logarítmicos estão identificados. Os oito gráficos completos e
as amplitudes observadas permanecem no técnico.
