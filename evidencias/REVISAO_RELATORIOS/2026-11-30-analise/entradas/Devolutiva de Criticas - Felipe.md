# Devolutiva de Críticas — Felipe

Esta é a resposta à "Revisão da Avaliação 2 — Grupo 2 (SBD/UFRJ)", de 29/11/2026.

As críticas 1 a 5 tratam do relatório técnico, e a 6 trata do relatório de IA. A revisão completa de cada relatório, com outros pontos além destes, está em `problemas_relatorio_tecnico.md` e em `problemas_relatorio_ia.md`, nesta pasta.

A revisão foi muito útil: todas as críticas principais procedem em essência. Alguns pontos, porém, procedem só em parte, por exagero ou por imprecisão, e um deles deixa de ser problema quando se olha o ambiente de execução. Abaixo separamos, em cada crítica, o que procede, o que não procede e por quê.

## Como conferimos

- **Código:** a tag `entrega-programa-2026-11-27` (`d95acc6`), que é o programa congelado.
- **Resultados oficiais:** `evidencias/CONGELAMENTO/2026-11-27-entrega/full/`, com `resultados.csv`, `estatisticas.csv`, `parametros.csv`, `configuracoes.csv` e `caminhos.csv`.
- **Novas execuções:** a bancada, com o mesmo build, rodou as seleções pontuais com `--m-selecao 2`, `4` e `8`.
- **Simulação da função de hash:** um script em Python replica `hash_key` (`common.cpp`) sobre a base oficial. Antes de calcular a alternativa `k mod nb`, conferimos que a simulação reproduz exatamente as estatísticas oficiais: 87, 580 e 495 páginas de overflow, 80 buckets vazios e cadeia máxima de 14 páginas.

## Resumo

| # | Crítica | Veredito | O que muda |
|---|---|---|---|
| 1 | As configurações d/e das junções são iguais a b/a | **Procede**, com uma ressalva na interpretação | Texto do §6.1 |
| 2 | O chunk do BNL é ⌊m/2⌋ = 16, quando caberia 26 | **Procede** e, num ponto, é até conservadora | Texto do §5.2 e a conclusão sobre o MRU |
| 3 | M = 2 decide a comparação B+ × Hash | **Procede em parte** | Texto dos §4.2, §6.2.1 e §7 |
| 4 | A função de hash piora a dispersão | **Procede**, com impacto maior do que o apontado | Texto do §3.1; código, se o grupo decidir |
| 5 | Pontos menores | **Procedem todos**; o mapa de espaço livre é de baixa prioridade | Texto e integração dos PRs |
| 6 | Limites do relatório de IA | **Procede** | Relatório de IA (ver `problemas_relatorio_ia.md`) |
| — | "64 testes Python passam e 5 são pulados" | **Não procede** como falha | Só documentação |

---

## 1. As configurações d e e das junções são iguais a b e a

**Veredito: procede, com uma ressalva na interpretação.**

**O que procede**
- Os números coincidem. Na junção grande (GG), E = A (70.141 / 11.723 / 7.075) e D = B (102.652 / 9.447 / 7.381).
- O próprio `caminhos.csv` registra, para os arranjos d e e, "varredura do heap (índice secundário não usado)". O comentário em `bench.cpp:578` diz o mesmo: "um índice secundário não clustering nunca é lido".
- Por isso a frase do relatório técnico (§6.1, p. 31), segundo a qual os algoritmos "não necessariamente percorrem o índice", está imprecisa. O certo é "nunca percorrem, por construção".

**O que não procede**
- "O experimento não consegue mostrar nenhum efeito do índice" não é defeito do experimento. É o resultado esperado para os três algoritmos que o enunciado manda comparar (§5.1).
- Nas formulações de livro-texto, BNL, Sort-Merge e Partition-Hash leem as relações inteiras. O algoritmo de junção que se beneficia de um índice secundário é o *index nested-loop*, que não está na lista do enunciado.
- Medir d e e e constatar que o índice não altera o custo é um resultado válido. Falta apenas explicá-lo.

**Sobre a sugestão de um Sort-Merge que leia pela B+ secundária**
- Conferimos a ordem física da base oficial. A Inscrição está embaralhada: ler 100.000 registros na ordem do DRE troca de página 99.874 vezes.
- Pelo índice secundário, isso dá cerca de 441 blocos de índice mais quase uma leitura aleatória por registro, algo em torno de 100.000 leituras. O Sort-Merge atual custa 11.723, ou seja, a variante seria quase 10 vezes pior.
- O resultado é previsível pela conta e não justifica alterar o programa congelado.

**O que fazer**
- Trocar "não necessariamente" por "nunca, por construção".
- Explicar por que esses três algoritmos não usam índice secundário não clustering.
- Incluir a estimativa acima como justificativa para não implementar a variante.

---

## 2. O BNL usa ⌊m/2⌋ = 16 páginas para a externa, quando cabem 26

**Veredito: procede. Num ponto, a crítica é até conservadora.**

**O que procede**
- O chunk padrão é `m / 2` (`monitor.cpp:164`). O motivo está no handoff (linha 1666): com o chunk ocupando quase todo M, LRU e MRU dariam números idênticos.
- O relatório técnico não diz isso. A frase do §5.2 ("substituir C por 30 […] esconderia a cobrança de estruturas auxiliares") explica por que não se usa 30, mas não explica por que 16.
- O maior chunk viável é de fato 26. O plano exige chunk + 1 + molduras do diretório ≤ M:

  | Chunk | Diretório | Total | Cabe em M = 32? |
  |---|---|---|---|
  | 26 | ⌈26 · 31 · 24 / 4096⌉ = 5 molduras | 26 + 1 + 5 = 32 | sim |
  | 27 | 5 molduras | 33 | não |

- O custo com chunk 26 confere: Q = max(⌈646/26⌉, ⌈20000/853⌉) = 25 rodadas, e 646 + 25 · 1.695 = **43.021**, o mesmo número medido na revisão. O erro da fórmula do BNL na rodada oficial é de 0,00% em LRU, então o valor é confiável mesmo sem nova medição.
- O BNL fica mais caro que o do livro com o mesmo M. A fórmula do livro, com M − 2 = 30, daria 646 + 22 · 1.695 = 37.936.

**O que procede só em parte**
- "O diretório ocupa só 3 molduras" vale para o chunk 16 (`parametros.csv`: `chunk=16; dir_frames=3`). Com o chunk 26, o diretório precisa de 5.
- A cobrança das estruturas auxiliares explica, portanto, a distância entre 30 e 26 (o BNL do livro não reserva memória para o diretório) e a distância entre 37.936 e 43.021. A distância entre 26 e 16 é escolha de projeto.
- A justificativa do relatório não está "errada": ela está incompleta e aplicada ao valor errado.

**Onde a crítica é conservadora**
- A revisão diz que o ganho do MRU (~0,7%) "é em boa parte efeito dessa folga". Na verdade, é **inteiramente** efeito dela.
- Com chunk 26 sobram 32 − 26 − 1 − 5 = 0 molduras de cache para a interna, e LRU e MRU passam a fazer exatamente as mesmas leituras.
- A conclusão do §6.3 sobre o MRU no BNL vale só com essa folga deliberada.

**O que não muda**
- A ordem dos algoritmos na junção grande em Heap continua a mesma: Partition-Hash (7.075) < Sort-Merge (11.723) < BNL (43.021 no melhor caso).
- As recomendações da Tabela 7.1 sobre algoritmos se mantêm.

**O que fazer**
- No §5.2, dizer que ⌊m/2⌋ é uma escolha deliberada, para deixar molduras de cache à interna e permitir comparar as políticas.
- Informar que o maior chunk viável é 26, com custo de 43.021 (−39%).
- No §6.3, deixar claro que a vantagem do MRU depende dessa folga.

---

## 3. M = 2 nas seleções não tem justificativa e decide a comparação B+ × Hash

**Veredito: procede em parte.**

**O que procede**
- Os números se reproduzem. Rodamos de novo as igualdades em DRE (lote de 1.000 chaves, LRU) e obtivemos, pela mediana de todas as repetições:

  | M | B+ primária | Hash primário |
  |---|---|---|
  | 2 | 3.041 | 1.008 |
  | 4 | 1.715 | 1.005 |
  | 8 | 1.242 | 998 |

  A revisão usou as repetições comuns e chegou a 1.007 e 995; a diferença é só de coorte.
- A diferença de 3× vem de M = 2. A B+ por DRE tem altura 3 (raiz, 3 nós internos abaixo dela e 952 folhas). Com 2 molduras, cada busca relê os três níveis. Com 8, os nós internos ficam no buffer e resta, em média, cerca de 1,24 leitura por chave.
- Nenhum dos dois relatórios justifica M = 2, nem diz que a comparação depende dele. O relatório técnico só registra o valor (Tabela 4.1 e §7).

**O que não procede**
- "A conclusão depende basicamente de não caber a raiz da B+ no buffer" é exagero. Mesmo com M = 8, o Hash continua cerca de 20% mais barato (998 contra 1.242). O sentido da conclusão se mantém; só a magnitude depende de M.
- O relatório também não diz que o "Hash é bem mais barato". A Tabela 7.1 diz que o "Hash apresenta baixo custo por chave", e o §6.2.1 fala em "menor custo observado […] nessa configuração". O defeito está em não dizer **qual** aspecto da configuração pesa.
- Existe uma justificativa para M = 2; ela só não chegou ao relatório:
  - M = 2 é o mínimo que todo caminho de acesso exige, porque o probe mantém fixadas ao mesmo tempo a página do índice e a de dados (handoff, seção "Seleções").
  - Com M = 2, a medida isola o custo do caminho de acesso, sem cache, que é a hipótese das fórmulas do livro (h + 1, c̄). O handoff registra que, depois da decisão 172 (P02), que passou a cobrar de M as páginas de índice e corresponde ao caso IA-06 do relatório de IA, a fórmula h + 1 da B+ passou a bater: −1,3%, contra +187% antes.

**O que fazer**
- Levar ao §4.2 a justificativa de M = 2: é o mínimo para índice e dados e o valor comparável às fórmulas.
- No §6.2.1, incluir a tabela de sensibilidade acima e dizer que a vantagem do Hash cai de cerca de 3× para cerca de 1,25× quando M sobe para 8, sem se inverter.

---

## 4. A função de hash piora a dispersão

**Veredito: procede. Em um caso, o impacto é maior do que o apontado.**

**O que procede**
- O argumento do relatório técnico (§3.1, p. 16) está errado. Ele diz que chaves sequenciais pedem mistura "em lugar de selecionar apenas seu sufixo", mas `k mod primo` usa a chave inteira. Quem seleciona só os bits baixos é o módulo por potência de 2.
- Os números se confirmam. Os DREs da base são sequenciais (120000000 a 120019999). Pela simulação, que reproduz exatamente as estatísticas oficiais:

  | Estrutura | Função atual (oficial) | Com `k mod nb` |
  |---|---|---|
  | `aluno_h_dre` (809 buckets, 31 registros por página) | 87 páginas de overflow | 0 |
  | `inscricao_h_dre` (2.129 buckets, 59 registros por página) | 495 páginas de overflow (+23% de blocos) | 0 |
  | `aluno_h_curso` (211 buckets) | 80 buckets vazios, cadeia máxima de 14 páginas | 11 buckets vazios, cadeia máxima de 5 páginas |

  A cadeia máxima de 13 citada na revisão conta só as páginas de overflow; a de 14 inclui o bucket primário. As duas contagens são consistentes.
- O §3.5.3 do enunciado pede escolher a função "segundo o domínio e a distribuição de valores". O domínio é conhecido, e o relatório não compara alternativas.

**O que precisa de ajuste**
- "Domínios reais" não é a expressão exata. A base é sintética, com chaves densas e consecutivas, o caso em que o módulo por primo é perfeito. Com DREs reais, com lacunas e prefixo de ano, o módulo continua bom, mas não perfeito.
- A mistura multiplicativa é uma escolha robusta para distribuições desconhecidas. Ainda assim, o enunciado pede a escolha pelo domínio, e para estes campos inteiros o módulo é melhor.
- Em `aluno_h_curso`, o módulo melhora a distribuição, mas quase não reduz o tamanho: o overflow cai de 580 para 549 páginas. Cada curso tem de 80 a 139 alunos e precisa de 3 a 5 páginas, qualquer que seja a função.

**Onde o impacto é maior do que o apontado**
- Com o módulo, cada curso fica sozinho no seu bucket. A faixa grande por curso (cursos 1 a 101, 9.967 linhas) passaria a ler cerca de 372 páginas de dados, mais 2 de índice.
- Isso fica abaixo dos 477 da B+ primária e pode **inverter** a recomendação da Tabela 7.1 para "faixa grande por curso", hoje favorável à B+.
- É uma estimativa aritmética, não medida.
- Os custos sobre Hash também cairiam nas junções Hash/Hash. O BNL de Aluno–Inscrição, por exemplo, iria de 147.840 para cerca de 109.000 pela fórmula. Nenhuma outra recomendação parece se inverter.

**O que fazer: decisão do grupo**
- **Só texto:** corrigir o argumento do §3.1 e incluir a tabela acima como configuração preterida, como pede o §7.2.a. É preciso dizer explicitamente que o módulo seria melhor para estes domínios e que a recomendação de faixa por curso depende dessa escolha.
- **Código:** usar o módulo para chaves inteiras e FNV só para strings (CPF). A alteração é pequena em linhas, mas muda as estruturas Hash, as seleções e as junções Hash/Hash. Exigiria uma nova rodada oficial, uma nova tag e a atualização de todas as tabelas e evidências.

---

## 5. Pontos menores

**Curso–Aluno: B → D muda dois fatores. Procede.**
- O `configuracoes.csv` confirma:
  - B = `curso_heap_sem_indices × aluno_bt_curso`, com a B+ em Aluno;
  - D = `curso_bt_codigo × aluno_heap` (secundário em `curso`), com a B+ em Curso.
- Como o secundário nunca é lido (crítica 1), a diferença entre B (959) e D (655) vem de a B+ ter mudado de tabela, não do índice.
- Um D coerente com B seria `aluno_bt_curso × curso_heap` com Hash secundário em `codigo`. Pelo §4.2, o secundário sobre campo UNIQUE em Heap é Hash.
- Na junção grande, B e D são coerentes: ambos põem a B+ em `aluno.dre`.
- **O que fazer:** no texto da Figura 6.2, avisar que, em Curso–Aluno, B e D diferem pela tabela que tem a B+.

**§7.2.a: faltam justificativas. Procede.**
- O chunk ⌊m/2⌋ e o M = 2 estão tratados nas críticas 2 e 3.
- Sobre os campos multivalorados, o §3.1.2 do enunciado pede explicitamente como serão tratados. O relatório só diz que "não foram acrescentados", o que é uma decisão sem justificativa.

**Mapa de espaço livre do Heap mantido e nunca usado. Procede, mas tem baixa prioridade.**
- O relatório já admite (§2.4.1 e §3.1).
- Não afeta resultados nem correção. Removê-lo agora mudaria o programa congelado sem ganho mensurável. Basta manter a explicação.

**Entrega: material em branches não integrados. Procede.**
- `docs/frente-a/`, o pacote da Frente B, E21 e o snapshot de `b61b87b` só existem nos PRs #39 (Frente B), #40 (Frente A) e #41 (Frente C), todos abertos.
- Precisam ser integrados ao `main` antes da entrega.

---

## 6. Limites do relatório de IA

**Veredito: procede.**

- O próprio relatório de IA reconhece os dois limites: falta a resposta literal da primeira geração, e o §4.3 diz que a vantagem da versão refatorada é "localizada".
- Concordamos que a evidência pedida pelo §7.2.3.d precisa ser reforçada. A proposta é uma tabela "ingênuo × refatorado" focada em correção e respeito aos contratos, não em tempo.
- Também concordamos que as críticas 2 e 4 deveriam aparecer no relatório de IA, como escolhas ineficientes da IA encontradas na revisão.
- O detalhamento está em `problemas_relatorio_ia.md`, nesta pasta.

---

## Observações sobre outras afirmações da revisão

**"Dos 69 testes Python, 64 passam e 5 são pulados." Não procede como falha.**
- Os 5 testes (em `test_maintenance.py`, `test_bench_filter.py` e `test_occupancy.py`) têm `skipUnless` e só rodam quando a variável `BUILD_DIR` aponta para o build CMake.
- O CI define `BUILD_DIR`, e o log da evidência (`evidencias/CONGELAMENTO/2026-11-23-correcoes/python.log`) registra 69 testes aprovados, sem pulados.
- Os relatórios estão corretos. Vale apenas documentar no README que esses testes exigem `BUILD_DIR`.

**"Os quatro primeiros alteram números ou conclusões do relatório." Procede em parte.**
- Sem mudar o código, nenhum número medido muda. Mudam a interpretação da crítica 1, a conclusão sobre o MRU no BNL (crítica 2), a magnitude da vantagem do Hash (crítica 3) e a justificativa da função de hash (crítica 4).
- Se a função de hash mudar no código, a recomendação de faixa grande por curso pode se inverter.

**"Os itens 2 e 4 exigem alterações pequenas no código." Procede em parte.**
- A crítica 2 não exige código para o relatório: o custo com chunk 26 sai exato da fórmula, que tem erro de 0% no BNL. Medir de novo exigiria expor o chunk na linha de comando da bancada e repetir a rodada.
- A crítica 4 é pequena em linhas, mas grande em impacto: invalida a rodada oficial e a tag congelada.

## Proposta de encaminhamento

1. **Só texto, sem mexer no programa:**
   - crítica 1: "nunca, por construção", com a estimativa do Sort-Merge pelo secundário;
   - crítica 2: motivo do ⌊m/2⌋, a alternativa 26 → 43.021 e a dependência do MRU;
   - crítica 3: justificativa de M = 2 e tabela de sensibilidade;
   - crítica 4: correção do argumento e tabela das funções como configuração preterida;
   - crítica 5: nota na Figura 6.2 e justificativa dos campos multivalorados.
2. **Decisão do grupo:** manter a função de hash e documentar, ou trocá-la e refazer a rodada oficial.
3. **Antes da entrega:** integrar os PRs #39, #40 e #41.
