# Problemas do relatório de IA (`relatorio-ia.pdf`)

Revisão do relatório "Desenvolvimento assistido por IA — Revisão crítica e post-mortem" (20 páginas, versão de 29/11/2026), que corresponde ao produto 3 do §7.2 do enunciado. O relatório foi conferido contra o que esse produto deve entregar:
- **§7.2.3.a:** log dos prompts e código bruto;
- **§7.2.3.b:** code review do código da IA;
- **§7.2.3.c:** bateria de testes, incluindo estresse;
- **§7.2.3.d:** análise crítica e post-mortem.

As questões de arquitetura, justificativas de projeto e resultados experimentais pertencem ao relatório técnico e estão em `problemas_relatorio_tecnico.md`. As páginas citadas são as do PDF.

**Situação geral.** O relatório é bom no que se propõe:
- Cada caso, de IA-01 a IA-06, mostra a propriedade violada, o fragmento do código anterior, a intervenção e os logs de antes e depois, rastreáveis pelos identificadores E01–E28.
- Os limites do material são declarados com honestidade.
- A narrativa do processo, com o usuário, a IA e os revisores em terceira pessoa, é adequada a um relato do desenvolvimento assistido.

Os problemas abaixo estão ordenados do mais importante ao menos importante.

## Cobertura do §7.2.3

| Exigência | Situação | Onde |
|---|---|---|
| a. Log dos prompts | Parcial: os 8 prompts originais e recortes do Codex; **faltam as sessões de auditoria no Claude Code** | apêndice A |
| a. Código bruto gerado | Snapshot de `b61b87b` e fragmentos nos casos. A primeira resposta literal não existe, o que o relatório declara | §1.1 |
| b. Code review: código errado | Seis casos bem documentados; **sem o catálogo dos demais defeitos** | §3 |
| b. Code review: ineficiência e complexidade | **Fraco:** nenhum caso de ineficiência de projeto ou de complexidade | — |
| b. Code review: vazamentos de memória | **Não avaliado:** o LSan está desligado | §4.4, §5.4 |
| b. Code review: acessos fora da faixa | Coberto | IA-02 |
| c. Bateria de testes e estresse | Coberta | §4.1, §4.2 |
| d. `POST_MORTEM.md` na raiz | Presente e referenciado | §1 |
| d. Prompts-chave e fragmentos brutos | Presentes nos casos e no apêndice A | §3, apêndice A |
| d. Justificativa da refatoração | Presente em cada caso | §3 |
| d. Refatorado supera o ingênuo | **Fraco:** o próprio §4.3 chama a evidência de "localizada" | §4.3 |

---

## 1. Falta o catálogo dos defeitos encontrados (§7.2.3.b)

O relatório aprofunda seis casos. As revisões, porém, encontraram muito mais: P01–P15, CBD-001 a CBD-011, BENCH-005 a BENCH-009 e as issues #1–#18. O §7 diz que a autoria é avaliada pela capacidade de "encontrar, explicar e corrigir os defeitos do código gerado", e o §7.2.3.b pede um code review que identifique onde o código é errado ou ineficiente. Seis casos subestimam o trabalho feito.

**Correção:**
- Acrescentar um apêndice com uma tabela de todos os defeitos, com estas colunas: ID, descrição curta, categoria (correção, eficiência, memória, faixa, bancada), commit ou PR da correção, teste de regressão e situação.
- Acrescentar um quadro que percorra os 7 itens do §7.1, um por linha, com o veredito e a evidência:
  - leitura de blocos fora do buffer;
  - pin sem unpin ou página alterada sem dirty bit;
  - busca binária sobre registros;
  - ocupação, encadeamento e propagação na B+;
  - cadeia de overflow no hash;
  - estruturas da linguagem maiores que a área reservada;
  - campos variáveis fora da faixa.

## 2. Duas escolhas ineficientes da IA ficaram de fora (§7.2.3.b)

O §7.2.3.b pede identificar "código ineficiente" e "falhas de eficiência". A revisão do Felipe encontrou duas decisões do projeto gerado pela IA que custam E/S. Nenhum dos seis casos é desse tipo.

- **IA-07, chunk do BNL.**
  - O plano usa ⌊m/2⌋ = 16 páginas para a externa (`monitor.cpp:164`), para que LRU e MRU se diferenciem (handoff, linha 1666).
  - O maior chunk viável é 26, e com ele a junção grande em Heap cai de 70.141 para 43.021 transferências (−39%).
  - Sem a folga, o ganho do MRU desaparece.
- **IA-08, função de hash.**
  - A mistura multiplicativa, aplicada a DREs sequenciais, gera overflow que `k mod nb` não geraria:

    | Estrutura | Função atual | Com `k mod nb` |
    |---|---|---|
    | `aluno_h_dre` | 87 páginas de overflow | 0 |
    | `inscricao_h_dre` | 495 páginas de overflow (+23% de blocos) | 0 |
    | `aluno_h_curso` | 80 buckets vazios, cadeia máxima de 14 páginas | 11 buckets vazios, cadeia máxima de 5 páginas |

  - O argumento que a sustentava no relatório técnico estava errado.

**Correção:**
- Acrescentar os dois casos, com a escolha original, o custo medido ou calculado e a decisão do grupo (manter e documentar, ou corrigir).
- Os números completos estão nas críticas 2 e 4 de `Devolutiva de Criticas - Felipe.md`.

## 3. "O código refatorado supera o ingênuo" está fraco (§7.2.3.d.d)

O enunciado pede "relatório dos testes de estresse mostrando que o código refatorado supera o código ingênuo". O §4.3 (p. 12) compara tempos, conclui que a vantagem é "localizada" e mostra tempos que pioraram. Os dados que sustentam a superioridade em correção e em uso de recursos já estão no relatório, só que espalhados:
- IA-01: 13 dos 19 testes revisados falham na biblioteca original e nenhum falha na corrigida (E03 a E05);
- IA-03: três testes de integração falhavam antes e passam depois (E10/E11);
- IA-04: com 171 linhas externas, a junção era inviável e passou a rodar (Tabela 3.1, E25); o heap ficou dentro do limite declarado (E14);
- IA-05: seis regressões de ocupação e o falso sucesso da manutenção (E15 a E18).

**Correção:**
- Consolidar uma tabela "ingênuo × refatorado", caso a caso, com testes que falham, invariantes violadas, casos viáveis e memória.
- Dizer explicitamente que a superioridade é de correção e de respeito aos contratos, não de tempo.
- Incluir na bateria os testes de estresse do Felipe: milhares de inserções e remoções aleatórias em B+, Hash e Heap, comparadas a um modelo em memória, com ASan/UBSan. Se possível, rodá-los também contra `b61b87b`; o resultado contra a versão ingênua seria a evidência mais direta que o enunciado pede.

## 4. Vazamentos de memória sem evidência (§7.2.3.b)

O §7.2.3.b cita vazamentos de memória explicitamente. O relatório declara que o LeakSanitizer "permaneceu desativado e sem validação" (p. 12 e 14), e o CI de fato roda com `ASAN_OPTIONS: detect_leaks=0`.

**Correção:**
- Rodar a suíte uma vez com `detect_leaks=1` no Linux, onde o LSan funciona, e guardar o log como evidência E29.
- Se aparecer vazamento, tratá-lo como mais um caso.

## 5. Faltam os prompts das sessões de auditoria (§7.2.3.a)

O apêndice A traz os 8 prompts do `PROMPTS.md` original e recortes da conversa com o Codex (`docs/frente-c/PROMPTS_COMPLEMENTARES.md`). Faltam os prompts das sessões de auditoria no Claude Code, que produziram P01–P15, as correções das issues e boa parte do PR #19. O próprio §1.2 reconhece "Claude Code na geração e em correções do colaborador", mas nenhum prompt dessas correções aparece.

**Correção:** incluir, na seção A.1, os prompts-chave dessas sessões, com o contexto e o resultado de cada um, como já se fez com os do Codex.

## 6. Material citado fora do `main`

Conferimos os 28 caminhos da Tabela B.1 no `main`. Todos existem, exceto o E21 (`docs/frente-a/gerado/inventario.json`). Também só existem nos branches de documentação:
- o snapshot `docs/frente-c/bruto/snapshot-b61b87b-implementacao.tar.gz`, citado no §1.1 como o código bruto;
- o `docs/frente-c/PROMPTS_COMPLEMENTARES.md`, citado no apêndice A.

Esses arquivos estão nos PRs #40 (Frente A) e #41 (Frente C), ainda abertos.

**Correção:** integrar os PRs antes da entrega e conferir de novo os caminhos.

## 7. Ajustes menores

- **Marcas de versão em revisão.** Estes trechos ficarão falsos depois que o grupo revisar o material:
  - a capa ("Versão para revisão final do grupo");
  - "cuja revisão deste conjunto está pendente" (p. 4);
  - "A aprovação para entrega depende dos integrantes…" (p. 14);
  - "A revisão humana ainda está pendente" (p. 18).

  Atualizar depois da revisão, registrando que ela foi feita.
- **Excesso de ressalvas.** Muitas frases dizem o que o texto não afirma, por exemplo em §1.2, §2.3 e §4.2. Enxugar deixa os achados mais visíveis.
- **Referência [2]** (arXiv 2609.00065): não consegui confirmar que ela existe. Conferir.
- **Testes Python.** Os 69 aprovados estão corretos no CI, que define `BUILD_DIR`. Sem essa variável, 5 testes são pulados, e foi isso que a revisão do Felipe registrou. Vale uma nota de reprodução.

---

## Conferido e correto

- **Commits citados:** todos existem, com as datas do texto:
  - `b61b87b` (08/11, com 40 testes, como diz a Tabela 1.1);
  - `4d5f1b6` (12/11);
  - `2f0148c` e `b1c0de5` (22/11);
  - `a6b3d48` (22/11);
  - `8569e0e` (23/11);
  - `d95acc6` (27/11);
  - e as referências `4091762` e `f817771`.
- **Evidências:** E01–E28 existem no `main`, exceto E21 (item 6).
- **Testes:** 103 + 11 casos C++ e 69 testes Python, conforme o CI.
- **Rodada oficial:** 697 execuções, 168 combinações, 108 células obrigatórias e 12 não aplicáveis.
