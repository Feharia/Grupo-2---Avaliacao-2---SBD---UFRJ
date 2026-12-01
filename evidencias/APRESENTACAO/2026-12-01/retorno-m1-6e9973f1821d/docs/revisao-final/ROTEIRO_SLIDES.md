# Roteiro da apresentação — marco M1

Esqueleto para avaliar a sequência, os recortes e a distribuição do tempo. O usuário definiu limite de 30 minutos; a proposta reserva 28 minutos de conteúdo e dois de margem. O ensaio humano ainda não foi realizado. A quantidade de slides é uma previsão, ajustada de 19 para 20 neste marco: conteúdo relevante pode ser dividido para preservar a clareza, sem comprimir texto nem ultrapassar 30 minutos.

- [PDF do esqueleto](../../relatorios/slides/esqueleto/apresentacao-esqueleto.pdf).
- [Fonte Beamer](../../relatorios/slides/esqueleto/main.tex) e [estrutura com tempos, fontes e cuidados por slide](../../relatorios/slides/esqueleto/estrutura.json).
- [PDF anterior congelado](../../evidencias/APRESENTACAO/2026-12-01/congelado-a83ac01f5858/relatorios/slides/apresentacao.pdf) e [manifesto do snapshot](../../evidencias/APRESENTACAO/2026-12-01/congelado-a83ac01f5858/manifesto.json).

O congelamento preserva fontes, PDF, figuras, integrantes e Makefile da versão local anterior; não é uma nova tag nem um commit. A apresentação antiga também continua em relatorios/slides/main.tex e apresentacao.pdf. O novo esqueleto está separado para que a avaliação não substitua o material anterior.

## Sequência proposta

| Slide | Intervalo | Tópico | Propósito verificável |
|---|---|---|---|
| 1 | 0:00–0:30 | A bancada e a pergunta central | Identificar o grupo e a versão; comparar configurações pelo custo de E/S. |
| 2 | 0:30–1:30 | Do enunciado às decisões do projeto | Relacionar requisitos às opções que serão comparadas. |
| 3 | 1:30–3:00 | Como chegamos à versão avaliada? | Mostrar planejamento, protótipo, revisão e validação como processo iterativo. |
| 4 | 3:00–4:30 | Uma consulta atravessa quatro camadas | Explicar responsabilidades e onde ocorre a transferência contada. |
| 5 | 4:30–6:15 | Da página ao registro: slots e RID | Relacionar layout, capacidade de páginas e organizações primárias. |
| 6 | 6:15–8:00 | Memória disponível muda a execução | Delimitar M e a cobrança de dados, índices e estruturas auxiliares. |
| 7 | 8:00–9:15 | Como verificamos a correção? | Separar testes funcionais, invariantes, integração, estresse e experimentos. |
| 8 | 9:15–10:45 | A B+ devolvia tuplas e violava o contrato | Mostrar requisito, teste independente, correção e resultado. |
| 9 | 10:45–12:00 | O que o CI bloqueia e o que sinaliza? | Apresentar controle de qualidade e acompanhamento de E/S. |
| 10 | 12:00–13:30 | Mesmos dados, configurações explícitas | Explicar matriz, fatores controlados e cobertura. |
| 11 | 13:30–15:00 | O que significa o custo medido? | Definir R+W, fronteiras, repetições e limites dos oráculos. |
| 12 | 15:00–16:00 | Quando cabe, precisamos preparar as entradas? | Interpretar o custo de preparação no par pequeno. |
| 13 | 16:00–18:00 | A organização muda a melhor junção | Explicar passagens, temporários e reaproveitamento da ordem. |
| 14 | 18:00–20:00 | Quando o índice perde para o scan? | Relacionar seletividade e acessos dispersos ao Heap. |
| 15 | 20:00–21:30 | Mais chunk reduz as passagens do BNL | Explicar passagens pela interna e orçamento do diretório, com o empate prático entre políticas. |
| 16 | 21:30–22:30 | Mais memória favorece a B+ nesta busca | Interpretar o efeito de M e da política nas leituras dos caminhos da árvore. |
| 17 | 22:30–24:00 | Uma alteração pequena mudou a recomendação | Conectar dispersão de inteiros, overflow e ganho observado. |
| 18 | 24:00–25:00 | Por que estimativa e medição divergem? | Mostrar o limite de uma hipótese de custo com um caso concreto. |
| 19 | 25:00–26:00 | Consultas não contam todo o custo | Separar ocupação, reserva e manutenção da E/S de consulta. |
| 20 | 26:00–28:00 | Que configuração recomendamos para cada carga? | Sintetizar recomendações condicionais, evidências e limites. |

## Critérios visuais e uso durante a fala

Fundo claro, azul/cinza frio, hierarquia discreta e pouco texto. Cada slide tem uma mensagem central; os elementos visuais devem explicar um mecanismo ou sustentar uma comparação. Palavras-chave e valores essenciais ajudam o apresentador a recuperar a sequência. Notas ocultas no Beamer preservam transições, detalhes e cuidados sem transformar a projeção em manuscrito.

A sensibilidade foi separada em dois slides para distinguir tamanho do chunk no BNL de memória nas seleções. Isso evita comprimir duas perguntas em um único slide.

O esqueleto inclui diagramas esquemáticos de camadas, página e fronteira de medição. Reutiliza os gráficos validados de junção e faixa; não foram feitas novas medições nem redesenho generativo dos resultados. Quadros tracejados indicam composições ainda a desenvolver. As demais tabelas são âncoras factuais para avaliar o recorte, com fontes registradas.

## Pontos de interpretação

- Referência d95acc6, sensibilidade e candidato Hash permanecem identificados separadamente. Ganhos de estudos distintos não são combinados.
- M é o orçamento de trabalho declarado; não é RSS. Requisição, hit e transferência são indicadores diferentes.
- Aumento de E/S gera alerta no CI. Não se afirma que o gate bloqueia qualquer aumento nem que o candidato passou no CI remoto.
- Os 119 testes C++ e 69 Python são do candidato. LSan foi uma validação complementar; contagem de testes não é cobertura percentual.
- Os resultados sustentam recomendações por consulta sob as condições avaliadas. Tempo, manutenção e carga mista têm limites explícitos.

## Marco e próximo desenvolvimento

Este marco entrega estrutura compilável com mensagens, tempos, fontes, diagramas provisórios e valores-âncora. A avaliação pode verificar se a sequência faz sentido, se há conteúdo demais ou ausente e se os detalhes de implementação ajudam a explicar os resultados.

Ficam pendentes o acabamento dos diagramas, a seleção/adaptação visual final dos gráficos, o refino das notas, a atribuição nominal das falas e o ensaio cronometrado. O PDF M1 não é a versão final para entrega.

Compilação independente: `make -C relatorios slides-esqueleto`. Saída de build: `relatorios/build/slides-esqueleto/main.pdf`. O PDF para revisão fica em `relatorios/slides/esqueleto/apresentacao-esqueleto.pdf`.
