# Problemas identificados no protótipo CBD — insumo para correções

**Snapshot auditado:** `b61b87b4c3363e84eb199a21afaaee063a74e775`  
**Repositório:** https://github.com/Feharia/Grupo-2---Avaliacao-2---SBD---UFRJ  
**Raiz dos caminhos abaixo:** `PrototipoIA/Implementacao/`  
**Referências:** `AUDITORIA_CBD_POS_EXECUCAO_2026-11-09.md` e `RESULTADOS_TESTES_CBD_2026-11-09(1).zip` (`RELATORIO_EXECUCAO...`, `audit_probe.cpp`, `reproduzir_probe.py`, logs e CSVs).  
**Escopo:** somente defeitos observados, incompatibilidades com o enunciado e riscos técnicos/experimentais levantados nas auditorias. Não é um plano geral de entrega.

> **ATENÇÃO:** todos os achados descrevem o commit acima. Antes de corrigir, confirmar se cada questão ainda existe no `HEAD` atual. **Não reimplementar o sistema**, não adicionar recursos não exigidos; preferir alterações locais e testes de regressão. Distinguir bug comprovado de risco pendente de validação. O enunciado atualizado é o PDF de **04/11/2026**, não o de 02/11.

## P0 — Impedem conformidade ou ameaçam a validade experimental

### P01 — Memória auxiliar ultrapassa o orçamento de páginas (`E03`, reproduzido)

- **Local:** `src/layer3/handles.cpp`, `ScratchSpace::sort_by()` (aprox. linhas 165–180); verificar também `slots_`, `heads_`, `chain_`, `sort_rids()` e `build_hash()`.
- **Evidência medida:** com 2 páginas × 4096 B = **8192 B** e 1364 registros `Int32`, a ordenação solicitou uma alocação auxiliar isolada de **54.560 B** (`max_single_aux_allocation`), ~**6,66×** o orçamento de páginas. A soma das alocações solicitadas foi 68.200 B, **não** o pico de memória viva.
- **Causa observável:** vetores de `Key`, índices e posições no heap C++ fora das molduras de `ScratchSpace`; a capacidade das páginas não limita esses bytes.
- **Impacto:** as afirmações de respeito a `M` podem ser falsas; o §7.1 do enunciado chama atenção para estruturas auxiliares não contabilizadas.
- **Correção esperada:** adotar uma semântica explícita para `M` e **limitar ou contabilizar materialmente** as estruturas auxiliares. Se forem incorporadas ao orçamento, reduzir a capacidade efetiva de registros. Não basta apenas alterar um comentário ou informar que `pages().size() <= M`.
- **Aceite:** teste reproduzível que comprova o limite adotado no pior caso considerado, com resultado anterior/posterior; suíte normal e sanitizers aprovados.

### P02 — Orçamento `M` exclui páginas de índice/catálogo (`E02`, reproduzido; depende de decisão contratual)

- **Locais:** `src/layer4/buffer_pool.cpp` (`region_for`, `fetch`, `reserve`); `src/layer3/storage_manager.cpp` e índices consultados com `kNoReservation`; `src/layer2/monitor.cpp` (`frames_used`, `measured`).
- **Evidência:** `QUOTA declared=2 reservation_pinned=2 simultaneous_guards=3`: duas páginas de dados com reserva de `M=2` coexistem com uma página de índice fora dela.
- **Classificação correta:** **não é automaticamente bug**. É coerente com um modelo em que `M` conta apenas frames de trabalho e os caches de índice/catálogo são recursos adicionais fixos; seria violação caso `M` signifique *toda* a memória do operador.
- **Ação exigida:** decidir, registrar e implementar de forma consistente a semântica de `M`; verificar interpretação do professor se essa escolha mudar o sentido da comparação. Manter caches adicionais constantes entre cenários e não anunciar `M` como memória total quando não for.
- **Aceite:** contrato de memória explícito; teste que mede páginas fixadas dentro e fora da reserva; coerência entre implementação, métricas e relatório. **Não fundir áreas do buffer sem justificativa.**

### P03 — Outras estruturas auxiliares potencialmente escapam de `M` (risco ainda não quantificado)

- **Locais:** `src/layer2/algorithms.cpp`, `bnl_join()` (vetor de pares `Key, RecordView`); `src/layer3/handles.cpp`, ordenação/hashing de `ScratchSpace`; diretórios de runs, buckets e RIDs.
- **Problema:** algumas estruturas alocadas via `std::vector` e outros contêineres não integram a reserva de frames. **Somente o caso específico de `ScratchSpace::sort_by()` foi medido no `E03`; não alegar extrapolação numérica para todos os operadores.**
- **Ação:** auditar bytes auxiliares vivos nos três joins e nas seleções; limitar os dados/diretórios ao orçamento definido em P01–P02, ou explicitar limites e overhead permitidos.
- **Aceite:** testes nos limites de `M` e com dados enviesados; nenhum operador ultrapassa o contrato ou falha de modo não controlado; `inviavel` quando realmente não couber.

### P04 — Seletividade baixa errada: 0,1% em vez de 1% (incompatibilidade confirmada)

- **Local:** `src/layer1/bench.cpp`, `spec_padrao()`, próximo à construção das faixas: `0.001` / `"0,1%"`.
- **Enunciado:** revisão de 04/11 requer **1% (`0.01`)** e 50%; o protótipo ainda segue o texto antigo.
- **Evidência:** na base de 20.000 alunos, consultas de baixa seletividade retornaram DRE=20 (**0,10%**), CR=21 (**0,105%**) e curso=107 (**0,535%**), este último também distante do alvo anterior por granularidade do campo.
- **Correção:** atualizar fração, rótulos, construção de faixas, constantes, CSVs e resultados; guardar **seletividade solicitada e efetiva** e explicar limitações de valores discretos/empates.
- **Aceite:** novas consultas próximas a 1% de linhas, dentro de tolerância justificada; reexecução e conferência SQLite; não reutilizar números gerados com 0,1%.

### P05 — Matriz obrigatória de NATURAL JOIN incompleta (incompatibilidade confirmada)

- **Local:** `src/layer1/bench.cpp`, `spec_padrao()`, definição dos `JoinCase` e variantes físicas.
- **Enunciado de 04/11:** NATURAL JOIN obrigatório; três classes de tamanho (P×P, P×G, G×G), configurações de acesso `a`–`e`, comparadas com **BNL, Sort-Merge e Partition-Hash**.
- **Cobertura atual, por células lógicas:** P×P: `a`; P×G: `a,b`; G×G: `a,b,c,d`. **7/15**; faltam **8**: P×P `b,c,d,e`; P×G `c,d,e`; G×G `e`. Ter B+ e Hash diferentes para `c` não substitui as demais células.
- **Correção:** criar as variantes físicas e índices necessários segundo o §4.2 e incluir os casos na bancada; executar os três algoritmos por célula realizável. Se uma combinação for *genuinamente* contraditória, justificá-la como não aplicável em vez de gerar um falso experimento.
- **Aceite:** matriz de cobertura gerada dos resultados com **zero células obrigatórias ausentes sem justificativa**; classes P/G conferidas pelo número **real** de blocos de cada variante e por `M`; resultados comparados ao SQLite.
- **Nota:** os equijoins tipos 2/3 e a seleção por faixa UNIQUE são **opcionais** no PDF atualizado. Não investir neles antes de completar o obrigatório.

## P1 — Defeitos pontuais, correção da metodologia ou validação ainda necessária

### P06 — `BufferPool::fetch()` aceita bloco liberado (`E01`, defeito reproduzido)

- **Local:** `src/layer4/buffer_pool.cpp`, `BufferPool::fetch()` (aprox. linhas 184–194); `FileManager::is_free()` já existe.
- **Reprodução:** alocar página → escrever/persistir → liberar bloco → tentar `fetch` com o mesmo `BlockId` antes de realocar.
- **Saída observada:** `FREE_PAGE fetch_after_free_accepted=1`.
- **Correção:** rejeitar páginas marcadas como livres no bitmap, mantendo o tratamento apropriado para cabeçalhos e temporários; testar também realocação válida após liberação.
- **Aceite:** teste de regressão **falha antes e passa depois**; os demais 40 testes permanecem aprovados. Não foi observada corrupção nos benchmarks existentes.

### P07 — Critério de convergência pode encerrar sem satisfazer 5% (confirmado na execução)

- **Local:** `src/layer1/bench.cpp`, lógica de `repeat()` (aprox. linhas 506–523) e CSV de resultados.
- **Evidência:** 8 dos 108 grupos atingiram o teto de 10 repetições; em **7** a dispersão temporal das últimas três ainda superava 5%, chegando a cerca de 30%; E/S permaneceu estável nesses 7.
- **Problema:** a rotina termina ao alcançar `max_reps` sem registrar explicitamente que a condição temporal não convergiu. Não afirmar que todos os casos cumpriram 5%.
- **Correção:** exportar `convergiu_io`, `convergiu_tempo`, `n_repeticoes` e a dispersão calculada; distinguir métrica primária de E/S e tempo auxiliar. Repetir em ambiente menos ruidoso se tempo fizer parte das conclusões.
- **Aceite:** casos que atingem o teto sem convergir aparecem explicitamente marcados, sem serem tratados como convergidos.

### P08 — Fórmulas/estimativas divergem muito em cenários específicos (problema de modelagem; não de correção de tuplas)

- **Locais:** `src/layer2/algorithms.cpp`, `estimate_join()` e `estimate_select()`; estatísticas de blocagem/ocupação na camada 3.
- **Exemplos registrados (estimado vs. medido):** Hash Join Aluno×Detalhes **12.952 vs. 3.624** (+257,4%); busca pontual B+ **3.000 vs. 1.045** (+187,1%); faixa 50% em B+ clustering sobre Hash **326 vs. 672** (−51,5%); faixa 50% na B+ primária por DRE **325 vs. 479** (~−32%).
- **Causas a testar:** estimar páginas por `bfr` nominal sem considerar ocupação de 70%; registros variáveis dimensionados pelo máximo em vez da ocupação efetiva; nós internos no cache; acessos dispersos, overflow e número de passes.
- **Correção:** corrigir *premissas comprovadamente incorretas* e registrar diferenças remanescentes; não calibrar artificialmente fórmulas para coincidir com a observação.
- **Aceite:** modelo documenta os parâmetros efetivamente usados, com comparação quantitativa e explicação fundamentada dos maiores erros.

### P09 — Caminhos com índices secundários podem não ser aproveitados pelo JOIN (risco de desenho experimental)

- **Local:** `src/layer2/algorithms.cpp`, `bnl_join()`, `sort_merge_join()`, `hash_join()`; matriz `a–e` da bancada.
- **Observação:** BNL usa varreduras da organização primária; sort-merge aproveita entradas já ordenadas; partition-hash pode explorar Hash primário pré-particionado. Ter índices secundários no esquema **não implica** que algum desses três algoritmos os leia efetivamente.
- **Risco:** configurações experimentais nominalmente diferentes podem executar o mesmo acesso e produzir E/S idêntica, dificultando interpretar a comparação exigida.
- **Ação:** verificar o caminho de acesso realmente usado em cada célula (inclusive `e`), registrá-lo nos resultados; se a presença do índice não afeta os algoritmos obrigatórios, **explicitar isso**. Não acrescentar Index Nested-Loop Join sem exigência.
- **Aceite:** configuração e caminho executado não são confundidos no relatório/CSV.

### P10 — Índice B+ clustering sobre Hash: semântica física e casos de colisão não demonstrados amplamente (risco)

- **Local:** `src/layer3/structures.cpp`, `ClusteringHashSearch`, `HashFile::first_of_group()` e manutenção de índices.
- **Observação:** a B+ aponta ao primeiro RID do valor, mas a cadeia de buckets Hash pode intercalar registros de chaves diferentes. Um agrupamento físico ordenado/contíguo por valor **não decorre** apenas do índice.
- **Risco:** leitura ou estimativa incorreta após colisões, overflow, exclusões e reorganização; a funcionalidade básica passou nos casos exercitados, portanto **não há bug reproduzido aqui**.
- **Ação:** adicionar teste com chaves colidindo no mesmo bucket e registros intercalados, antes/depois de inserções e remoções; comparar com oráculo e conferir custo/semântica.
- **Aceite:** conjunto completo de resultados e RIDs corretos em colisões; interpretação física documentada.

### P11 — Falta validar mais casos-limite de manutenção e operadores (lacuna de cobertura, não defeitos confirmados)

- **Locais:** `tests/test_layer3.cpp`, `tests/test_layer2.cpp`, módulos B+/Hash/Heap/RecordView.
- **Casos-alvo:** B+ splits/fusões/redistribuições e raiz; RIDs e índices secundários após `reorganize`; Hash UNIQUE/NOT UNIQUE com cadeias longas e exclusões; NULL e VarChar nos limites, slotted page com slots apagados; sort-merge com duplicatas além de `group_pages`; partition-hash com skew, recursão e bailout.
- **Ação:** fortalecer testes determinísticos onde há alto impacto e lacunas demonstráveis, priorizando caminhos realmente usados na matriz final; conferir contra SQLite quando aplicável.
- **Aceite:** testes de regressão/estresse com entradas, saída esperada e resultados arquivados; **não** considerar aprovação dos 40 testes como prova universal.

### P12 — Medição de E/S correta no caso básico, mas fronteiras ainda merecem testes (lacuna de validação)

- **Locais:** `src/layer2/monitor.cpp`, `Monitor::measured()`; `src/layer4/buffer_pool.cpp` e `FileManager`.
- **Resultado positivo já observado (`E04`):** `requests=3`, `hits=2`, `misses=1`, `reads=1`, `writes_before_flush=0`, `cleanup_writes=1`. Nas 460 medições, `flush_writes=0`.
- **Risco ainda não excluído:** escritas de temporários, evicções, destruição e limpeza depois do snapshot podem alterar o custo atribuído à operação.
- **Ação:** instrumentar testes direcionados de fases com temporários sujos e forçar evicções; distinguir preparação, execução e flush/limpeza administrativos.
- **Aceite:** contadores observados batem com uma sequência manual de I/O; transferências imputáveis ao operador não desaparecem por ocorrerem depois do snapshot.

### P13 — Ausência de prova do build CMake/GoogleTest e LeakSanitizer (limitação de validação)

- **Locais:** `CMakeLists.txt`, `Makefile`, `tests/mini_test.hpp` e scripts de teste.
- **Evidência:** no Work, Make/GCC 13.3 + 40 testes funcionaram; ASan/UBSan também passaram. **CMake e GoogleTest real não estavam instalados**; usou-se o test runner próprio. LSan falhou inclusive em um executável-controle vazio, logo é **inconclusivo**, não vazamento confirmado.
- **Ação:** testar a configuração de build que o grupo efetivamente entregará; se CMake/GoogleTest forem requisitos ou promessas documentadas, confirmar seu funcionamento ou atualizar a descrição. Executar LSan em outro Linux compatível, se viável.
- **Aceite:** procedimento de build/teste reproduzível no Linux; não anunciar cobertura de ferramentas não executadas.

### P14 — Documentação dos contratos diverge de headers compilados (descompasso documental)

- **Locais:** `HANDOFF_ARQUITETURA_2026-11-08.md`, `METODOS_DE_INTERFACE_2026-11-08.md`, headers em `src/`.
- **Exemplos identificados na revisão documental:** diferença de retorno de `plan_join()` (`optional` no handoff vs `variant<JoinPlan, NotApplicable>` no código/arquivo de métodos); métodos `Monitor::schema`, `verify`, `structures`, `StorageManager::erase_key`, `suggest_buckets`, `PageGuard::reset` não refletidos em certas declarações do handoff.
- **Ação:** comparar com os **headers do commit atual** e sincronizar apenas divergências reais. Não alterar assinaturas compiladas só para fazê-las coincidir com texto antigo.
- **Aceite:** documentos usados para delegação não contradizem o código e deixam claro quando algo é proposto versus implementado.

### P15 — Classificação de casos impossíveis, seletividade UNIQUE e semântica da referência (riscos de interpretação)

- **Locais:** `src/layer1/bench.cpp`, declaração de `nao_aplicavel` e SQL de referência; `src/layer2/monitor.cpp`, `NotApplicable`.
- **Casos já identificados:** equijoin opcional em campos que **não** ditam organização primária contradiz configurações `b/c/d`; igualdade em campo UNIQUE devolve no máximo uma linha por consulta (não pode individualmente ter 1%/50% em tabela grande); Hash por campo de busca não atende a faixa; secundário Hash UNIQUE não atende a faixa UNIQUE.
- **Risco:** marcar cenário faltante como `nao_aplicavel` sem justificar, ou tratar um **lote** de buscas pontuais como uma única seleção de 1%/50%. Há também convenção de duplicação de colunas de junção na consulta SQL escrita explicitamente com `JOIN ... ON` versus `NATURAL JOIN` literal.
- **Ação:** distinguir `nao_aplicavel` por incompatibilidade normativa, `inviavel` por limite de recurso e `nao_implementado` por lacuna; verificar que o resultado do motor e o SQLite seguem a mesma convenção de colunas.
- **Aceite:** matriz sem falsa cobertura, consultas descritas com semântica consistente e motivos específicos de exclusão.

## Notas para evitar correções indevidas

- **Não há erro de fan-out de 4 bytes**: com cabeçalho de 24 B incluindo o primeiro filho (`aux`), cabem 509 pares `(chave u32, ponteiro u32)`, ou **509 chaves e 510 filhos** em 4096 B. Uma crítica inicial foi **retratada** após exame de `src/layer3/page.cpp`.
- O teste `E04` **passou**; não modificar snapshots/flush sem reproduzir uma falha concreta.
- Os 40 testes e as conferências SQLite são evidências positivas no escopo exercitado: 460 resultados medidos, zero divergências; 108 comparações de multiconjuntos, zero divergências. Isso **não** completa por si a matriz obrigatória.
- As métricas registram transferências *entre os arquivos simulados e o Buffer Pool* (`pread`/`pwrite`), **não I/O físico do SSD**, por influência do page cache do SO. Seeks são classificados/modelados, não movimentos mecânicos observados. Corrigir **terminologia e conclusões**, não adicionar `O_DIRECT` ou instrumentação do kernel.
- A rodada `--rapido` (escala 0,1) muda o porte de certas relações; serve para teste funcional/tuplas, **não** para validar células P/G da rodada integral.
- Evitar redesenho das quatro camadas, reimplementação do zero ou melhorias de produção fora do enunciado. Priorizar correções locais, testes que falhem antes e passem depois, e comparação com a baseline.
