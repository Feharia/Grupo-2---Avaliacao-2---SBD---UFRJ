# Problemas do relatório técnico (`HANDOFF_ARQUITETURA_2026-11-08.pdf`)

Revisão do "Relatório técnico — Avaliação 2" (52 páginas, versão de 29/11/2026), que corresponde ao produto 2 do §7.2 do enunciado. O relatório foi conferido contra o que esse produto deve entregar:
- **§7.2.2.a:** justificar todas as opções, comparando-as com as preteridas;
- **§7.2.2.b:** tabelas e gráficos com os indicadores medidos ao lado dos custos estimados;
- **§7.2.2.c:** conclusão com recomendações de organização primária, índices e buffer para cada caso;
- **§2 a §6:** as decisões que o enunciado pede.

As páginas citadas são as do PDF. As críticas da revisão do Felipe que tratam deste relatório estão detalhadas, com números, em `Devolutiva de Criticas - Felipe.md`; aqui aparecem resumidas e com remissão.

**Situação geral.** O relatório é sólido:
- A arquitetura descrita confere com o código congelado: as camadas, o `on_moved` no lugar de um IndexMaintainer e a cobrança de índices em M.
- A cobertura experimental é completa: 168 combinações, indicadores de buffer, ocupação antes e depois da manutenção.
- Os desvios entre estimado e medido são explicados, e não escondidos.

Os problemas abaixo estão ordenados do mais importante ao menos importante.

## Cobertura do §7.2.2

| Exigência | Situação | Onde |
|---|---|---|
| a. Tamanho do bloco e blocagem | Justificados, mas sem comparação com 2 e 8 KiB | §3.1, §2.3 |
| a. Base, campos e chaves | Justificados, exceto a omissão dos campos multivalorados | §2.1, apêndice A |
| a. Estruturas dos arquivos e cabeçalhos | Justificadas | §2.3, §3.1 |
| a. Campos de ordenação e ordem das árvores | Justificados | §2.4.2, §3.1 |
| a. Funções de hash | **Argumento errado e nenhuma comparação** | §3.1 (p. 16) |
| a. Configuração do buffer pool | Áreas fixas e políticas justificadas; **tamanhos das áreas, M = 32, M = 2 e chunk do BNL sem justificativa** | §2.5, §3.1, §4.2, §5.2 |
| b. Medido ao lado do estimado | Completo | §6.4, apêndice B.1 |
| b. Indicadores de buffer | Completos | apêndice B.2 |
| b. Ocupação antes e depois da manutenção | Completa | §6.5, apêndice B.3 |
| b. Acessos sequenciais e aleatórios (seeks) | **Contados pelo motor, mas não apresentados** | §4.3 |
| c. Recomendações por caso | Boas para algoritmo e organização; **fracas para índices e buffer, sem síntese por perfil de carga** | §7, Tabela 7.1 |

---

## 1. Justificativas ausentes ou incorretas (§7.2.2.a)

O §7.2.2.a pede que **todas** as opções sejam justificadas, comparando-as, quando pertinente, com as configurações preteridas. As lacunas são estas:

- **Função de hash (§3.1, p. 16).**
  - O argumento de que chaves sequenciais pedem mistura "em lugar de selecionar apenas seu sufixo" está errado: `k mod primo` usa a chave inteira, e quem seleciona o sufixo é o módulo por potência de 2.
  - Para os DREs sequenciais da base, o módulo elimina o overflow:

    | Estrutura | Função atual | Com módulo |
    |---|---|---|
    | `aluno_h_dre` | 87 páginas de overflow | 0 |
    | `inscricao_h_dre` | 495 páginas de overflow | 0 |

  - Com o módulo, a faixa grande por curso poderia cair para cerca de 374 blocos, abaixo dos 477 da B+, o que inverteria uma linha da Tabela 7.1.
  - **Correção:** corrigir o argumento e incluir a comparação como configuração preterida. Ver crítica 4 da devolutiva.
- **Chunk do BNL = ⌊m/2⌋ (§5.2, p. 24–25).**
  - O texto explica por que não se usa 30, mas não por que 16. O motivo real, registrado no handoff, é deixar molduras de cache para a interna, para que LRU e MRU se diferenciem.
  - O maior chunk viável é 26, e com ele a junção grande em Heap custaria 43.021 (−39%).
  - **Correção:** dizer isso e avisar, no §6.3, que o ganho do MRU no BNL depende dessa folga. Ver crítica 2 da devolutiva.
- **M = 2 nas seleções e M = 32 nas junções (§4.2, Tabela 4.1).**
  - Os valores são apenas registrados.
  - A justificativa de M = 2 existe no handoff: é o mínimo para o probe (índice e dados fixados) e torna a medida comparável às fórmulas sem cache.
  - A vantagem do Hash sobre a B+ cai de cerca de 3× (M = 2) para cerca de 1,25× (M = 8).
  - **Correção:** justificar os dois valores e incluir a tabela de sensibilidade. Ver crítica 3 da devolutiva.
- **Tamanhos das áreas do buffer (§2.5).**
  - Não há justificativa para 32 de dados, 16 de índices, 4 de catálogo e 32 de trabalho (84 molduras).
  - Também não se diz explicitamente que as áreas de dados e de índices servem apenas à carga e à manutenção, porque toda página de uma operação medida vem da reserva M.
  - **Correção:** explicar a escolha dos tamanhos e esse papel das áreas.
- **Campos multivalorados (§2.1, p. 5).**
  - O §3.1.2 do enunciado pergunta como serão tratados, e o relatório só diz que "não foram acrescentados".
  - **Correção:** justificar a omissão (por exemplo, que não afetam as operações medidas) ou descrever a alternativa preterida, como tabela separada ou campo repetido.
- **Bloco de 4 KiB e extent de 8 (§3.1, p. 15).**
  - O texto diz que "não foram medidas outras combinações". A comparação pode ser analítica, sem nova medição:

    | Bloco | Registros de Aluno por página | Fan-out da B+ com chave Int32 | Páginas do Heap de Aluno |
    |---|---|---|---|
    | 2 KiB | 15 | 253 | cerca de 1.334 |
    | 4 KiB | 31 | 509 | 646 |
    | 8 KiB | 62 | 1.021 | cerca de 323 |

- **Justificativas "retrospectivas".**
  - Três trechos se eximem das decisões:
    - §1.2, p. 4: "justificativas técnicas retrospectivas, sem atribuir aprovação ao grupo";
    - §3.1, p. 15: "Não constituem registro retrospectivo de aprovação de cada detalhe pelo grupo";
    - p. 16: "Como justificativa técnica retrospectiva".
  - Num relatório cuja exigência central é justificar as opções adotadas, isso enfraquece todas as justificativas.
  - **Correção:** apresentar as escolhas como decisões adotadas pelo grupo. Quando uma escolha veio do projeto gerado pela IA e o grupo a manteve, basta dizer que foi mantida e por quê.

## 2. Configurações d e e das junções (§6.1, p. 31)

- A frase "esses algoritmos não necessariamente percorrem o índice" está imprecisa.
- O `caminhos.csv` e o código (`bench.cpp:578`) mostram que BNL, Sort-Merge e Partition-Hash **nunca** leem o índice secundário não clustering. Por isso d = b e e = a na junção grande.
- O resultado é válido: esses três algoritmos não usam índice secundário. O que se beneficiaria dele é o *index nested-loop*, que não está na lista do enunciado.
- Um Sort-Merge lendo pela B+ secundária faria cerca de 100.000 leituras aleatórias, contra 11.723, porque a Inscrição está fisicamente embaralhada.

**Correção:** escrever "nunca, por construção" e explicar, com essa estimativa. Ver crítica 1 da devolutiva.

## 3. Erro de conta na Equação 5.6 (§6.4, p. 36)

O texto escreve "2341 + 4·2341 + 4·312 = 15 549". A soma não confere: 2.341 + 9.364 + 1.248 = 12.953.

Os parâmetros da rodada (`parametros.csv`: `particoes=31; niveis=2`) dão N_H = 31 · 31¹ = 961, e o termo correto é 4·961 = 3.844. O total de 15.549, exportado pelo motor, está certo; só a expressão está errada.

**Correção:** "2 341 + 4·2 341 + 4·961 = 15 549".

## 4. Metodologia: um fator por vez (§6 do enunciado)

O enunciado sugere variar um fator por vez em torno de uma configuração-base declarada. O relatório não declara a configuração-base, e em Curso–Aluno a passagem de B para D muda dois fatores ao mesmo tempo:
- B = B+ em `aluno.curso` e Heap em Curso;
- D = B+ em `curso.codigo` e secundário em Aluno.

A diferença na Figura 6.2 (959 contra 655) vem de a B+ ter mudado de tabela, não do índice. Ver crítica 5 da devolutiva.

**Correção:**
- Declarar a base: arranjo A, LRU e M = 32 nas junções; scan do Heap e M = 2 nas seleções.
- Apresentar cada comparação como a variação de um fator.
- Pôr uma nota na Figura 6.2 sobre B e D em Curso–Aluno.

## 5. Conclusão e recomendações (§7.2.2.c)

A Tabela 7.1 está bem fundamentada para a escolha de algoritmo e de organização. Pontos fracos:

- **Buffer:** a única recomendação é que o MRU traz pequena redução no BNL, e ela depende da folga do chunk (item 1). Não há recomendação sobre o tamanho de M ou das áreas, que o próprio §7 admite não ter avaliado.
- **Índices:** a recomendação de igualdade UNIQUE não distingue Hash primário de secundário no mesmo campo. O índice `aluno_heap:sec_hash(dre)` existe, mas a igualdade em DRE não foi medida por ele; a comparação disponível, DRE no Hash primário (1.008) contra CPF no Hash secundário (1.992), mistura campos, como o próprio §6.2.1 adverte. Também falta dizer quando um índice secundário em NOT UNIQUE compensa: há só dois pontos de seletividade (201 contra 646 e 9.700 contra 646).
- **Síntese por perfil de carga:** a pergunta do trabalho é "qual configuração […] para uma dada carga de trabalho". Um parágrafo final por perfil responderia diretamente, por exemplo:
  - buscas pontuais por chave → Hash primário;
  - faixas e junções pela chave → B+ primária e Sort-Merge;
  - junções sem ordem disponível → Partition-Hash.
- **Dependências:** três recomendações dependem de escolhas do item 1 e devem dizê-lo:
  - igualdade UNIQUE depende de M = 2;
  - faixa grande por curso depende da função de hash;
  - o MRU no BNL depende do chunk.

## 6. Sequencial × aleatório não aparece (§2.1.4 e §6.1.2 do enunciado)

O motor conta leituras e escritas sequenciais e aleatórias (colunas `leituras_seq`, `leituras_aleat`, `gravacoes_seq` e `gravacoes_aleat` do `resultados.csv`), e o enunciado pede esses contadores. O relatório diz que "não os usamos" (§4.3, p. 22).

**Correção:** incluir ao menos uma tabela com a divisão sequencial × aleatória nas junções grandes. Ela mostra uma diferença real entre os algoritmos. Na junção Aluno–Inscrição em Heap, com LRU (medianas do `resultados.csv`):

| Algoritmo | Leituras seq. | Leituras aleat. | Escritas seq. | Escritas aleat. |
|---|---|---|---|---|
| BNL | 70.059 | 82 | 0 | 0 |
| Sort-Merge | 2.250 | 4.782 | 3.187 | 1.504 |
| Partition-Hash | 2.938 | 1.770 | 3 | 2.364 |

O BNL transfere mais blocos, mas quase todos em sequência. Sort-Merge e Partition-Hash transferem menos, com boa parte aleatória nas runs e partições. É uma classificação do traço de transferências, como o próprio relatório já explica, e acrescenta nuance à comparação.

## 7. Referências a material fora do `main`

- **§1.2 (p. 4):** "o mapa de fontes está em `docs/frente-a/`".
- **§4.5, nota 1 (p. 23):** "pacote da Frente B".
- **§3.3 (p. 19):** "os checks posteriores do PR 39 também foram confirmados pelo terminal do usuário".

O `docs/frente-a/` e o pacote da Frente B só existem nos PRs #39 (Frente B), #40 (Frente A) e #41 (Frente C), todos abertos. O PR 39 é de documentação; o que valida o programa é o CI da tag congelada.

**Correção:**
- Integrar os três PRs antes da entrega.
- No §3.3, citar o CI da tag (com o link da execução) no lugar do "terminal do usuário".

## 8. Ajustes menores

- **Capa:** remover "Versão para revisão final do grupo".
- **Mapa de espaço livre do Heap:** é mantido e nunca usado. O relatório já admite (§2.4.1 e §3.1); basta manter a explicação, porque removê-lo mudaria o programa congelado.
- **Nota 1 (p. 23) e referência [12] (arXiv 2609.00065):** falam das skills usadas na redação, o que não é conteúdo técnico, e não consegui confirmar que a referência existe. Sugiro mover para o relatório de IA ou remover.
- **Referência [8]:** a anotação "Texto de seis páginas disponibilizado no pacote de referências" não cabe numa bibliografia.

---

## Conferido e correto

- **Arquitetura (§2):** camadas, chamadas e manutenção dos índices por `set_on_move`/`on_moved`, sem IndexMaintainer, conferem com o código e com o diagrama v6.
- **Fórmulas e constantes:**
  - bfr de Aluno = (4096 − 24)/(127 + 4) = 31;
  - 509 chaves por nó interno;
  - 32.576 posições no bitmap;
  - 84 molduras = 336 KiB.
- **Testes:** os 114 casos C++ somam 17 + 20 + 19 + 26 + 6 + 8 + 6 + 1 = 103, mais 11 de memória. Os 69 testes Python aprovados conferem com o CI, que define `BUILD_DIR`.
- **Equações e estimativas:**
  - Eq. 5.3: 646 + 41 · 1.695 = 70.141;
  - estimativa do clustering sobre Hash: 1 + 100 · 791/211 ≈ 375,9;
  - CR 50%: 9.978 estimado contra 9.700 medido (+2,87%).
- **Seleções:** seletividades efetivas de 0,995%, 49,88%, 1,035% e 49,835%.
- **Ocupação:** os crescimentos da Tabela 6.5 (4,93%, 5,77%, 0,00%, 4,46% e 5,04%) e a Tabela B.3 conferem com `estatisticas.csv`. Por exemplo, `aluno_h_dre` tem 897 blocos = 809 buckets + 87 de overflow + 1 de cabeçalho.
- **Totais da rodada:** 697 execuções, 168 combinações, 108 células obrigatórias e 12 não aplicáveis, 132 linhas "não aplicável" e 7 combinações sem convergência de tempo.
- **LRU × MRU:** o delta do BNL em Aluno–Inscrição é −493 blocos (−0,7029%).
