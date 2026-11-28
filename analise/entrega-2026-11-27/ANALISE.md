# Análise experimental da versão congelada

Programa: `d95acc612b7885e6d35839f15c227c1cd527fca0`, tag
`entrega-programa-2026-11-27`. Esta análise usa exclusivamente os
[CSVs da rodada oficial](../../evidencias/CONGELAMENTO/2026-11-27-entrega/full/).
Não houve nova execução da bancada nem alteração das fórmulas ou do motor.

## 1. Escopo e método

A rodada contém 697 execuções válidas, agregadas em 168 combinações:
84 por política. Os casos declarados não aplicáveis estão separados e
não são desenhados como custo zero. A matriz obrigatória foi aceita pelo
verificador: 108 células executadas e 12 não aplicáveis. O total de
combinações medidas também inclui variantes físicas, inversão de papéis
e junções opcionais; não deve ser confundido com a matriz lógica mínima.

A configuração é escala 1, blocos de 4.096 B, extents de 8 blocos, áreas
32/16/4/32, M=32 para junções, M=2 para seleções, lote de 1.000 chaves,
semente 20261122 e 3–10 repetições. Prefetch e toss-immediate estão desligados.
Todas as combinações medidas convergiram em E/S. Sete grupos atingiram o
limite sem convergir em tempo; tempo é complementar e não determina as
recomendações abaixo. O limite de repetições não equivale a convergência.

A métrica principal é **leituras + escritas de blocos entre arquivo e
buffer**, antes do flush final (sempre zero nesta rodada). Não são acessos
físicos medidos no SSD. Temporários da execução estão incluídos; carga e
manutenção não são custos de consulta nesse CSV. A ocupação é medida antes
e depois da manutenção e representa comprimento lógico dos arquivos.
As consultas usam o estado anterior à manutenção; não substituir seus
parâmetros pelas estatísticas posteriores.

Em cada combinação, calculamos a mediana do total por repetição, além de
mínimo, máximo e n. Não somamos custos de consultas distintas como se fossem
uma carga com frequência definida, nem produzimos um ranking universal.
Gráficos em log indicam explicitamente a escala; a altura das barras não
representa diferença linear. Para obter números exatos, usar os CSVs.

As seleções pontuais variam o lote por repetição. A figura 05 compara
somente as três repetições comuns a **todos os caminhos e ambas as políticas**
de cada operação, conferindo linhas e checksum. A figura 07 tem outro
objetivo: compara cada caminho entre LRU/MRU, aproveitando todas as suas
repetições em comum (3–10). São 297 pares; nenhum apresentou resultado
relacional diferente. As populações e os denominadores estão nos CSVs.

O delta de políticas é definido como `mediana(MRU_i − LRU_i)` e seu
percentual como `100 × delta / mediana(LRU_i)`, para as mesmas repetições.
Isso não é a diferença de medianas calculadas sobre amostras independentes,
nem a mediana dos percentuais individuais. Essa distinção é relevante para
lotes diferentes e para a comparação com as tabelas históricas da bancada.

## 2. Junções obrigatórias: a organização muda o algoritmo preferível

As figuras 01–03 mostram as três combinações de tamanho em LRU e MRU.
As células físicas são:

| Rótulo | Configuração dos campos de junção |
|---|---|
| A | Heap sem índices nas duas tabelas |
| B | B+ primária em uma tabela e Heap sem índices na outra |
| C B+ | B+ primária nas duas tabelas |
| C Hash | Hash primário nas duas tabelas |
| D | B+ primária em uma tabela, Heap com índice B+ secundário na outra |
| E | Heap com Hash secundário em uma tabela, Heap com B+ secundário na outra |

A tabela seguinte mostra medianas LRU, com papéis padrão. As figuras
incluem MRU; o CSV de resumo preserva os nomes de externa e interna.

| Situação | BNL | Sort-Merge | Partition-Hash |
|---|---:|---:|---:|
| Curso × Disciplina, dois Heaps sem índices | 19 | 57 | 19 |
| Curso × Aluno, dois Heaps sem índices | 653 | 1.979 | 653 |
| Aluno × Inscrição, dois Heaps sem índices | 70.141 | 11.723 | 7.075 |
| Aluno × Inscrição, duas B+ primárias | 147.292 | 3.395 | 8.125 |
| Aluno × Inscrição, dois Hash primários | 147.840 | 12.902 | 4.840 |

Quando a entrada pequena cabe no orçamento, BNL e Hash podem processar o
par sem particionamento externo ou múltiplas varreduras completas. Nos
Heaps pequenos, Sort-Merge acrescenta a geração e leitura de temporários.
Isso explica os empates 19/653 entre BNL e Hash, em vez de uma superioridade
universal de um algoritmo. Essas conclusões valem para os portes efetivos
conferidos pelo verificador, não apenas para o nome das tabelas.

No maior × maior em Heap, o custo do BNL reflete as múltiplas passagens da
interna. Os parâmetros registram chunk=16, não M−2=30. Para o caso padrão,
`646 + ceil(646/16) × 1695 = 70.141`. Aplicar uma fórmula com chunk=30
representaria outra configuração, não a execução medida. Hash com o build
padrão usa 7.075 transferências e supera Sort-Merge/BNL nesse cenário.

Com ambas as entradas B+ ordenadas, Sort-Merge evita a ordenação externa e
faz 3.395 leituras, sem escritas. A figura 04 separa leituras e escritas
para a junção grande em LRU. Com Hash primário, o Hash Join tem custo 4.840;
os parâmetros mostram `pre_ext=nao; pre_int=sim`. Portanto, o aproveitamento
de pré-particionamento nessa execução é da interna: não atribuir a redução
a um reaproveitamento simultâneo das duas entradas.

As células A/E e B/D têm custos iguais em várias junções. O
[caminho executado](gerado/tabelas/caminhos.csv) mostra que a presença de
índices secundários não implica que o algoritmo os utilize. Esse resultado
não permite concluir que índices secundários sejam inúteis em geral.

A figura 12 trata a inversão de papéis separadamente. No Hash Join em Heap,
a ordem padrão custa 7.075 e a invertida 12.035 transferências. A escolha
do build altera particionamentos e temporários. O rótulo “papéis trocados”
precisa ser lido com externa/interna reais por algoritmo: Sort-Merge pode
escolher a entrada UNIQUE como interna e não seguir a orientação do BNL.

## 3. Seleções: seletividade e caminho físico

### Igualdade em UNIQUE

Na figura 05, os mesmos três lotes de 1.000 chaves são usados em todos os
caminhos e políticas. Em LRU, as leituras medianas por chave são:

| Campo | Varredura do Heap | B+ primária | Hash primário | Hash secundário sobre Heap |
|---|---:|---:|---:|---:|
| DRE | 326,680 | 3,041 | 1,007 | — |
| CPF | 319,669 | — | — | 1,992 |

O Hash primário favorece a igualdade UNIQUE nessa configuração; o secundário
sobre Heap exige também recuperar o registro. Não é uma comparação direta
entre todos os caminhos da mesma chave: CPF e DRE são operações distintas.
As quantidades são por chave; multiplicar por 1.000 recupera o custo mediano
do lote. Um lote de buscas pontuais não é uma consulta com seletividade 50%.

### Faixas em NOT UNIQUE

A figura 06 compara CR e curso. Para CR, em LRU:

| Faixa | Linhas retornadas | Heap | Heap + B+ secundária | Interpretação |
|---|---:|---:|---:|---|
| Alvo 1% | 199 | 646 | 201 | O índice reduz E/S em 3,21× |
| Alvo 50% | 9.976 | 646 | 9.700 | A varredura reduz E/S em 15,02× |

No segundo caso, o acesso por RID dispersa as leituras de dados. Os
contadores mostram 130 leituras de índice e 9.570 faltas de dados; há 406
hits. O executor segue as posting lists e não ordena RIDs nessa configuração
M=2 ([select_probe](../../PrototipoIA/Implementacao/src/layer2/algorithms.cpp#L438)).
A conclusão prática é usar o secundário nessa faixa pequena e preferir o
scan nessa faixa grande. Não inferimos o ponto exato de cruzamento, porque
não foram medidas seletividades intermediárias.

Para curso, com alvo 50%, B+ primária e clustering sobre B+ custam 477
transferências em LRU, contra 646 do Heap e 668 do clustering sobre Hash.
Com alvo 1%, os custos são 13, 13, 646 e 10, respectivamente. A vantagem
local do clustering sobre Hash na faixa pequena não o torna equivalente
a um arquivo B+ ordenado na faixa grande.

Usar as seletividades efetivas de `constantes.csv`: curso baixo retorna
207/20.000=1,035%, curso alto 9.967/20.000=49,835%, CR alto 49,88%.
O CSV arredonda a fração exportada; os valores exatos acima derivam das
contagens. A faixa em DRE UNIQUE é opcional e está incluída no resumo
completo; não substitui as faixas obrigatórias em NOT UNIQUE.

## 4. LRU versus MRU: parear os lotes é necessário

A figura 07 e `politicas_resumo_pareado.csv` usam 84 comparações pareadas.
Em 68, todas as repetições comuns têm contagens idênticas. Há 14 casos
com menos transferências em MRU em todas as repetições comuns, um com
vantagem de LRU em todas e um com empates/pequena vantagem de LRU.
O maior benefício mediano relativo de MRU nesta rodada é de cerca de 1,67%
no BNL de Aluno × Detalhes; no BNL mestre/detalhe padrão em Heap é 0,70%.

Na varredura pontual de DRE, a tabela histórica compara medianas de amostras
com tamanhos diferentes e sugere −1,10%. Com nosso delta mediano pareado e
seu denominador declarado, obtemos −0,1393% (−455 transferências por lote).
Para CPF/Heap, o delta é −0,1677% (−539). O resultado é descritivo; não foi
feito teste de significância ou uma amostragem de diferentes bases.
A figura 05 usa um conjunto comum ainda mais restrito entre caminhos;
por isso seus valores não devem ser substituídos silenciosamente pelos
da tabela de políticas, nem combinados para calcular percentuais.

Esses resultados favorecem MRU modestamente em passagens repetidas do BNL,
mas não justificam afirmar que MRU sempre supera LRU. Houve pequena perda
no Hash secundário CPF e empate em grande parte dos cenários. Não foram
avaliados FIFO/Clock nem diferentes tamanhos de buffer, logo não há ótimo
global de política ou de M demonstrado por esta rodada.

## 5. Estimado versus medido: explicar as premissas

As figuras 08/09 e `estimativas_todas.csv` mantêm as fórmulas congeladas e
calculam `100 × (estimado − medido) / medido` sobre as medianas da mesma
combinação. Há 168 pontos, com sobreposições. Os custos pontuais são de
lotes completos nessa figura, não os valores por chave da figura 05.
Os parâmetros de cada caso estão preservados junto das estimativas.

Três casos são especialmente úteis ao relatório:

| Caso LRU | Estimado | Medido | Erro |
|---|---:|---:|---:|
| Curso 50%, clustering B+ sobre Hash | 375,9 | 668 | −43,73% |
| Hash Join Aluno × Inscrição com papéis invertidos, Heap | 15.549 | 12.035 | +29,20% |
| CR 50%, B+ secundária sobre Heap | 9.978 | 9.700 | +2,87% |

**Clustering sobre Hash.** A
[estimativa](../../PrototipoIA/Implementacao/src/layer2/algorithms.cpp#L528)
usa aproximadamente 100 valores × cadeia média global 791/211=3,749,
mais um nível interno. O executor percorre, para cada valor, o sufixo da
cadeia a partir do primeiro RID correspondente. Foram 666 leituras de
dados e duas de índice: a média global de buckets não descreve o custo
por valor selecionado dessa consulta. Atribuir quantitativamente o desvio
à distribuição específica das colisões exigiria telemetria por chave não
preservada; essa causa detalhada permanece hipótese, não erro de tuplas.

**Hash invertido.** O modelo usa `2341 + 4×2341 + 4×31² = 15.549`. O
[executor](../../PrototipoIA/Implementacao/src/layer2/algorithms.cpp#L352)
adapta a quantidade de partições a cada reparticionamento; a fórmula usa
uma árvore completa com fator 31. As fases registram 32 reparticionamentos,
zero bailouts, e não 32 níveis de profundidade. Essa diferença de premissa
explica a tendência de superestimação; não distribuímos cada transferência
entre cabeçalhos e dados sem observação por arquivo.

**CR alto.** A estimativa fica próxima do total medido, mas isso não prova
que cada componente do modelo esteja correto. O modelo aproxima os índices
por duas páginas e os dados por uma falta por RID. A execução leu 130 páginas
de índice e teve 406 hits de dados; as diferenças se compensam parcialmente.
Portanto, proximidade do total não basta para validar os detalhes da fórmula.

As diferenças restantes são resultados a interpretar, não autorização para
calibrar artificialmente fórmulas ou modificar o programa já congelado.
A fonte bibliográfica e a dedução de cada fórmula devem ser desenvolvidas
no relatório técnico; este passo fornece resultados e explicações rastreáveis.

## 6. Ocupação e manutenção

A figura 10 mostra arquivos primários de Aluno antes/depois, separando
usados e livres reservados. Políticas não foram somadas: os 31 arquivos/
estruturas têm ocupações idênticas entre LRU/MRU. A tabela exportada contém
todas as estruturas, incluindo índices secundários e overflow.

| Arquivo primário | Blocos antes | Blocos depois | Variação |
|---|---:|---:|---:|
| Heap sem índices | 649 | 681 | +4,93% |
| B+ por DRE | 970 | 1.026 | +5,77% |
| B+ por curso | 970 | 970 | 0,00% |
| Hash por DRE | 897 | 937 | +4,46% |
| Hash por curso | 793 | 833 | +5,04% |

O B+ por curso continua com 970 blocos de comprimento lógico, embora os
blocos usados de dados passem de 952 para 955. Isso ilustra o efeito dos
blocos já reservados: estabilidade do tamanho não significa ausência de
mudança no conteúdo. O índice B+ secundário de CR cresce de 161 para 185
blocos (+14,91%); seus blocos de overflow passam de 93 para 117. Não há
medição comparativa de E/S de manutenção neste CSV, portanto não inferimos
qual estrutura tem manutenção mais barata só a partir dessa ocupação.

A figura de primárias não inclui o custo dos índices secundários. Para
comparar espaço total de uma configuração, somar somente os índices que
ela realmente mantém, usando o CSV completo. `aluno_heap` mantém vários
índices, enquanto `aluno_heap_sem_indices` não os mantém. Nenhuma medida
de comprimento lógico equivale automaticamente a bytes físicos no SSD.

## 7. Recomendações sustentadas e limites

| Carga observada | Recomendação sustentada pelos resultados |
|---|---|
| Join com uma entrada pequena cabendo na reserva | BNL ou Hash; evitar ordenação externa desnecessária |
| Join grande em Heaps não ordenados | Hash com build adequado |
| Join grande com duas entradas B+ já ordenadas | Sort-Merge aproveitando a ordem |
| Join grande com organização Hash compatível | Hash; conferir qual entrada reutiliza particionamento |
| Igualdade UNIQUE | Acesso Hash na configuração medida; avaliar também custo de manter o índice |
| Faixa pequena em CR no Heap | B+ secundária |
| Faixa grande em CR no Heap | Varredura |
| Faixa grande por curso | B+ ordenada/clustering sobre B+ nos casos medidos |
| Políticas no BNL com múltiplas passagens | MRU apresenta redução modesta; preservar a comparação pareada |

Estas recomendações tratam da implementação, dados, M e organizações
medidos. Não demonstram ótimo de M, impacto de outros tamanhos de bloco,
benefício de políticas não testadas ou desempenho de uma carga mista cujas
frequências não foram definidas. As junções opcionais estão na figura 11
e no resumo; seu resultado não é extrapolado para a matriz obrigatória.
