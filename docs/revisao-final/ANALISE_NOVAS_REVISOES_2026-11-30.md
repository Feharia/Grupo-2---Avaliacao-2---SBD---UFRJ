# Análise da segunda rodada de revisões e plano de intervenção

Data: 30/11/2026. A implementação e o fechamento dos relatórios estão pausados
por solicitação do usuário. Este documento avalia os apontamentos; não aplica
suas correções. Nenhum teste ou experimento do motor foi executado nesta etapa.

## 1. Material lido e referência da comparação

Foram lidos integralmente os três novos documentos em `revisoes-relatorios/`:

| Documento | Linhas | Papel |
|---|---:|---|
| `problemas_relatorio_tecnico.md` | 180 | Revisão do técnico originalmente publicado, de 52 páginas |
| `problemas_relatorio_ia.md` | 138 | Revisão do IA de 20 páginas, após a edição dos prompts |
| `Devolutiva de Criticas - Felipe.md` | 218 | Reavaliação das seis críticas da primeira revisão |

As 536 linhas e seus hashes estão preservados em
`evidencias/REVISAO_RELATORIOS/2026-11-30-analise/`. A primeira revisão PDF
continua sendo uma fonte histórica separada. As três revisões novas não são
três confirmações independentes: discutem os mesmos relatórios e vários dos
mesmos números.

A comparação considera três estados distintos:

1. Os relatórios originalmente publicados, examinados pelos colegas.
2. O trabalho local já corrigido: fontes e builds de **62 páginas no técnico,
   22 no IA e 19 slides**, preservados no checkpoint. Parte das críticas já
   foi tratada nesse estado.
3. Os PDFs canônicos versionados no checkout, ainda anteriores ao último
   build. A sincronização final estava pendente quando houve a interrupção.

O checkpoint está em
`../checkpoints/2026-11-30-pausa-antes-novas-revisoes/`. Preserva os dois
worktrees, 524 arquivos alterados/novos, diffs, manifestos, PDFs e o QA.
HEAD documental: `a4a3ce6ccaed6961d0f13c1457e8c1145240486e`, branch
`docs/revisao-relatorios`. O candidato de hash ainda não tem commit próprio:
`d95acc6 + hash-1fe318d6ce92`. A tag anterior permanece em d95acc6.

O enunciado foi consultado nas decisões de layout/buffer, metodologia e
§§7.1–7.3. A distinção sequencial/aleatório está no §2.1.4; o número de
seeks do §6.1.2 é condicionado à modelagem. Uma coisa não deve substituir
automaticamente a outra.

## 2. Parecer geral

Concordo com a maior parte das lacunas identificadas nas versões antigas.
As revisões reforçam a necessidade de justificar escolhas e mostrar
evidências, sem demonstrar um novo defeito funcional do motor. Elas também
acrescentam pendências documentais relevantes, sobretudo a divisão
sequencial/aleatória, a síntese dos achados e o quadro antes/depois.

O ponto de hash já avançou além das sugestões: a alternativa foi implementada
em candidato, testada e medida. A decisão já foi autorizada pelo usuário;
não é necessário reabrir a pergunta de qual função escolher. Ainda falta
formalizar e publicar a versão escolhida no fechamento futuro.

Há discordâncias concretas: a soma apontada como errada já estava correta;
a referência arXiv existe; a vantagem MRU não desapareceu exatamente nos
nossos dados; e justificativas atuais não devem ser convertidas em decisões
históricas que não foram registradas. Também não devemos generalizar o não
uso dos secundários D/E para toda a API ou tratar M=2 como mínimo universal.

## 3. Relatório técnico: avaliação por apontamento

“Tratado localmente” significa presente nas fontes/builds recentes, ainda
sujeito à revisão e à sincronização dos PDFs finais.

| ID | Apontamento | Parecer e situação atual | Intervenção proposta |
|---|---|---|---|
| T01 | Argumento incorreto sobre mistura de hash e sufixo | **Concordo; tratado localmente.** Módulo por primo não equivale a usar só um sufixo. `a-decisoes-testes.tex` já retirou essa justificativa. | Manter a correção e a comparação quantitativa. |
| T02 | Alternativa modular e inversão da recomendação de curso | **Concordo; implementado e medido em candidato.** Não é mais apenas previsão: overflow DRE 87/495→0; curso 580→549; faixa alta com clustering 668→375, abaixo de B+ 477. | Consolidar a versão final escolhida e suas recomendações; preservar os resultados antigos como referência. |
| T03 | Chunk 16 não justificado pelo diretório | **Concordo; tratado localmente.** 26 cabe com cinco molduras de diretório e uma interna. Há seção e 48 execuções suplementares preservadas. | Conservar a distinção entre configuração para observar cache e configuração de menor E/S neste caso. |
| T04 | MRU depende da folga; com 26 os custos seriam exatamente iguais | **Concordo com a dependência; discordo da igualdade exata.** Medimos 43.021 LRU e 43.020 MRU. A diferença passa de 493 leituras a uma, não a zero. | Usar os valores medidos, sem inventar uma explicação causal para a leitura residual. |
| T05 | M=2 e M=32 apenas registrados | **Parcialmente tratado.** O texto explica o orçamento baixo comum das seleções e mostra M=2/4/8. Falta uma justificativa mais direta para M=32 e seu vínculo com os três portes. | Explicar que 32 preserva as relações pequena/pequena, pequena/grande e grande/grande escolhidas e cabe na área Work; não alegar ótimo. |
| T06 | Áreas 32/16/4/32 sem razão explícita | **Concordo; parcialmente tratado.** Arquitetura e cobrança estão corretas, mas a razão dos tamanhos ainda é fraca. | Explicitar Work=32 para a maior reserva, catálogo e áreas fora das consultas medidas; distinguir configuração fixa de dimensionamento ótimo não medido. Não inventar uma otimização que não ocorreu. |
| T07 | Dados/índices servem apenas à carga/manutenção | **Concordo no contexto da bancada medida, com ajuste de alcance.** Dados/índices da consulta usam a reserva. A API geral também admite acessos sem reserva fora da janela, portanto “apenas” não deve ser uma proibição geral. | Descrever os papéis na rodada e separar o catálogo constante da memória do operador. |
| T08 | Omissão dos campos multivalorados sem justificativa | **Concordo; tratado localmente.** O texto já explica o recorte escalar e os VarChar existentes. | Acrescentar, se útil, a alternativa de relação separada/codificação explícita; não implementar coleções por causa da revisão textual. |
| T09 | Comparar 2/4/8 KiB e extents | **Concordo como complemento analítico.** Não há necessidade automática de nova bancada. Os números nominais propostos são consistentes com os tamanhos atuais. | Mostrar capacidade 15/31/62, chaves internas 253/509/1021 e Heap 1334/646/323 páginas; rotular como cálculo de layout, sem confundir com folhas B+ a 70% ou custos medidos. Explicar a troca de espaço por menos extensões no extent. |
| T10 | Remover ressalvas retrospectivas e apresentar todas as escolhas como decisões do grupo | **Concordo em enxugar; discordo de reescrever a história.** Justificar a manutenção atual de uma escolha é legítimo; atribuir deliberação original sem registro não é. | Uma nota metodológica curta, justificativas diretas e identificação de decisões atuais. Evitar repetir ressalvas em cada parágrafo. |
| T11 | D/E não percorrem o secundário | **Concordo; tratado localmente para secundários não clustering.** O texto atual é específico. A API de Sort-Merge também admite clustering ordenado; a generalização “nunca usa secundários” seria falsa. | Manter o alcance restrito aos caminhos D/E da bancada. |
| T12 | Estimar ~100 mil leituras para Sort-Merge pelo secundário | **Plausível como hipótese, sem evidência de execução anexada.** Troca de página não equivale automaticamente a miss; depende do cache e da sequência completa. | Não importar o valor como medição. A explicação qualitativa de acesso disperso é suficiente; eventual número deve vir de cálculo reproduzível com premissas declaradas. |
| T13 | Erro na expressão “2341 + 4·2341 + 4·312” | **Discordo: falso positivo de extração.** O fonte original e o PDF publicado têm `31²`: 2341 + 9364 + 3844 = 15.549. Conferência visual da página 36 preservada. | Nenhuma correção matemática. Pode-se explicitar “31²=961” por legibilidade, sem anunciar que se corrigiu uma soma errada. |
| T14 | Configuração-base e confusão B→D em Curso–Aluno | **Concordo; parcialmente tratado.** A legenda e a discussão já dizem que muda a tabela ordenada. A base completa pode ficar mais explícita. O enunciado sugere um fator por vez; não proíbe comparar arranjos completos. | Declarar A/LRU/M32 nas junções e scan/LRU/M2 nas seleções como referências. Reservar inferência sobre um fator às comparações que o isolam. Não reclassificar retrospectivamente B/D como controle de um fator. |
| T15 | Recomendações fracas para buffer/índices e ausência de síntese por carga | **Concordo; parcialmente tratado.** A tabela já incorpora sensibilidade, primário/ secundário e limites. Falta uma síntese integrada mais direta. | Recomendar por perfil: pontual, faixa pequena/grande, junção ordenada e sem ordem. Dizer como M/política alteram o resultado. Não inventar limiar de seletividade, frequência de consultas ou M ótimo. |
| T16 | Não distinguir Hash primário/ secundário no mesmo campo | **Concordo com a limitação, não com ampliar a conclusão.** DRE primário e CPF secundário não isolam o papel do índice. | Explicitar o que foi medido; não exigir nova carga apenas para preencher uma comparação ausente. |
| T17 | Falta tabela sequencial × aleatório | **Concordo; ainda pendente.** Os CSVs já contêm as quatro colunas, e os valores da revisão foram reconferidos nas duas versões. | Gerar tabela e verificação de R=Rseq+Raleat e W=Wseq+Waleat. Descrever o traço lógico, sem extrapolar latência física de disco. |
| T18 | Fontes fora de main e menção ao terminal/PR39 | **Concordo como pendência de fechamento.** As fontes existem nos worktrees/branches. O CI da tag é a evidência principal do programa antigo; o candidato novo tem validação local própria. Estado remoto atual não foi consultado nesta tarefa. | Citar diretamente o CI pertinente e a versão correspondente. Integrar/publicar somente no fechamento autorizado, verificando os caminhos no commit final. Não associar o CI antigo ao candidato novo. |
| T19 | Capa, mapa do Heap, bibliografia e skills | **Concordo em parte.** Mapa não usado na colocação já está descrito: mantê-lo. A nota “texto de seis páginas disponibilizado” é dispensável. Skills cabem melhor no IA. A referência existe. Marcas de revisão só devem sair após a revisão/aprovação correspondente. | Limpeza editorial localizada, sem remover limites de validade nem registrar aprovação ainda não dada. |

### Números conferidos sem executar o programa

Os CSVs existentes reproduzem a tabela sugerida, tanto na referência quanto
no candidato, para Aluno–Inscrição Heap/Heap com LRU:

| Algoritmo | Leituras seq. | Leituras aleat. | Escritas seq. | Escritas aleat. |
|---|---:|---:|---:|---:|
| BNL | 70.059 | 82 | 0 | 0 |
| Sort-Merge | 2.250 | 4.782 | 3.187 | 1.504 |
| Partition-Hash | 2.938 | 1.770 | 3 | 2.364 |

São medianas por componente nas respectivas coortes, registradas em
`conferencias.json`, com fonte, hash e repetições. A classificação compara
cada transferência com a imediatamente anterior global, no mesmo arquivo
e bloco sucessor (`file_manager.cpp::count`); intercalações de arquivos
rompem a sequência. Isso acrescenta informação útil e não mede seeks reais.

## 4. Relatório de IA: avaliação por apontamento

| ID | Apontamento | Parecer e situação atual | Intervenção proposta |
|---|---|---|---|
| I01 | Seis casos não representam todos os achados | **Concordo com ampliar a visão; não com somar todas as siglas como bugs distintos.** P/CBD/BENCH/issues contêm aliases, riscos, requisitos e itens descartados. O corpo já tem sete casos com o hash. | Catálogo compacto reconciliado: origem/aliases, categoria, situação, correção/PR e evidência. Separar confirmado, não reproduzido, escolha, limitação e resolvido. |
| I02 | Quadro dos sete itens do §7.1 | **Concordo; pendente.** A rastreabilidade atual é por casos/requisitos, sem o quadro completo pedido pela revisão. | Mapear cada preocupação à evidência disponível e aos limites. “Nenhum defeito encontrado nesses testes” não equivale a conformidade universal. |
| I03 | Ineficiência/complexidade pouco demonstradas | **A crítica era pertinente; parcialmente superada.** IA-07 agora mostra a especialização do hash com ganho de E/S medido. Casos antigos também tratam recursos/memória. | Consolidar esses resultados e explicitar a complexidade relevante onde sustentada pelo código; não criar um caso artificial só para aumentar o catálogo. |
| I04 | Acrescentar caso do chunk do BNL | **Concordo com documentar; já está parcialmente em `c-critica.tex`.** É revisão de configuração com estudo controlado, não correção de tuplas nem uma refatoração executada do padrão. | Dar visibilidade à escolha, 70.141→43.021 e decisão de manter o padrão/comparar a alternativa. Manter IA-07 como hash; não reutilizar identificadores históricos. |
| I05 | Comparação “ingênuo × refatorado” fraca | **Concordo em consolidar; discordo de apagar pioras de tempo.** Há antes/depois funcional, de memória e E/S preservados; “supera” precisa indicar a dimensão. | Tabela por caso com versão, falha/invariante, antes/depois, recurso e evidência. Manter os tempos desfavoráveis e a natureza localizada dos ganhos. |
| I06 | Incluir estresse aleatório do Felipe e executar em b61b87b | **Concordo como reforço possível, não como execução já disponível.** Os três novos documentos não fornecem esses fontes/logs. O acervo atual já contém estresse dirigido. | Aproveitar o material preservado. Uma campanha CRUD com modelo independente e semente fixa pode complementar, se necessária; não esperar terceiros nem alegar execução ausente. Rodar na versão antiga só com harness compatível e preservado. |
| I07 | LSan desligado deixa vazamentos sem validação | **Concordo com a lacuna; nenhum vazamento novo foi demonstrado.** ASan/UBSan e medição de pico não substituem essa validação. Linux, por si, não garante que o runtime funcione; houve falha histórica até em programa vazio. | Após retomada, controle mínimo do runtime e suíte com detecção de leaks em ambiente compatível, com fontes/build/ambiente/log. Separar falha do runtime de diagnóstico do projeto. Não reutilizar E29: ele já identifica a aceitação do hash. |
| I08 | Faltam prompts do Claude Code do colaborador | **Concordo; lacuna permanece.** O usuário já orientou continuar sem esperar esses materiais. A narrativa disponível não é uma transcrição literal das sessões. | Manter a lacuna explícita e inventário preciso do que existe. Acrescentar somente exportações autênticas que eventualmente sejam fornecidas; não reconstruir prompts como citações. |
| I09 | Código bruto inicial e primeira resposta literal ausentes | **Limitação histórica real e já documentada.** O snapshot disponível contém iterações da IA; não é a primeira resposta literal. Isso não torna inexistente todo código preservado. | Preservar snapshot, fragmentos e delimitação; não renomear material posterior como primeira geração intacta. |
| I10 | E21/snapshot/prompts fora de main | **Concordo como pendência de publicação.** Arquivos estão presentes no checkout documental e no checkpoint. | Verificação de caminhos/hash no estado a entregar após integração autorizada. Evitar fazer os colegas procurar arquivos na branch errada. |
| I11 | Excesso de ressalvas, marcas de revisão, bibliografia e Python | **Concordo em enxugar e documentar `BUILD_DIR`; a referência não é inexistente.** 69 testes sem skips estão registrados; cinco pulados sem binário não são cinco falhas. A revisão do grupo está em curso. | Uma nota concisa de reprodução; consolidar limites sem apagá-los; atualizar aprovação/capa só com a revisão correspondente registrada. |

O §7.2.3 cita eficiência, complexidade e vazamentos como objetos de revisão.
Isso justifica investigar e reportar evidências/limites; não exige inventar
um defeito em cada categoria. O quadro de §7.1 deve permitir ver onde houve
verificação, onde houve correção e onde a cobertura continua limitada.

O ganho do candidato de hash compara com d95acc6, já revisado; não pode ser
anunciado como comparação integral com a primeira geração b61b87b. Os casos
históricos mantêm suas próprias baselines e logs. Da mesma forma, 114 é o
total histórico de C++; 119 pertence ao candidato, não uma correção retroativa
do catálogo antigo. As contagens de 697/1004 e os 7/37 grupos sem convergência
de tempo pertencem a versões/rodadas diferentes.

## 5. Parecer sobre a devolutiva da primeira revisão

| Crítica da devolutiva | Avaliação |
|---|---|
| 1. D/E iguais e secundário no Sort-Merge | Concordo com a equivalência nos arranjos indicados e com não introduzir Index Nested-Loop. Restringir “nunca” aos não clustering da bancada. Não transformar transições de página estimadas em leituras medidas. |
| 2. Chunk, diretório e MRU | Concordo com 26 + 5 + 1 = 32 e a explicação do padrão 16. Nosso estudo encontra uma leitura residual entre políticas; rejeito a igualdade exata e a causalidade absoluta sem traço que a demonstre. A interface pública já permitiu o estudo sem modificar a CLI do motor. |
| 3. Sensibilidade de M | Concordo com a redução da vantagem em LRU. 1.008/998 versus 1.007/995 são diferenças de coorte, não contradição. Não chamar M=2 de mínimo de todo caminho nem de garantia de zero cache; scan e secundário têm necessidades distintas. MRU também altera a sensibilidade. |
| 4. Dispersão Hash | Concordo; a opção por corrigir já foi executada localmente. A estimativa 374 tornou-se medição de 375 no candidato; não substituir retroativamente uma previsão pela observação. A tag antiga continua válida como referência histórica, não passa a apontar ao código novo. |
| 5. B/D, multivalorados, mapa e integração | Concordo, com as correções locais e pendências indicadas em T08/T14/T18. Mapa não utilizado não justifica outra mudança do motor agora. |
| 6. Limites do IA | Concordo em reunir melhor evidências e eficiência. Preservar as lacunas genuínas e não alegar que os novos testes do colega foram executados sem suas fontes/logs. |
| Python e pequenas mudanças | Concordo que skips por ambiente não invalidam os 69 casos do CI. Concordo que poucas linhas de hash exigem validação ampla; essa validação já foi realizada e preservada. Discordo de dizer que o estudo de chunk exigia nova opção na CLI: o driver usou a API existente. |

## 6. Conferências que evitam correções indevidas

**A expressão já era correta.** Fonte original em
`HEAD:relatorios/tecnico/secoes/b-resultados.tex`:
`2341+4·2341+4·31^2=15549`. A página 36 renderizada confirma o sobrescrito.
Não existe erro aritmético a corrigir. A sugestão de escrever 961 pode ser
adotada como clareza editorial.

**A referência existe.** Reaberto o
[registro primário no arXiv](https://arxiv.org/abs/2609.00065): título,
autores e DOI 10.48550/arXiv.2609.00065 correspondem à entrada bibliográfica;
v2 de 02/09/2026. Isso não demonstra eficácia das skills. Concordo em mover
a discussão de ferramentas para o IA por pertinência, não por inexistência.

**Não retroagir aprovação.** O representante pode justificar agora por que
mantém escolhas. Isso não prova como cada escolha foi deliberada na geração
inicial. Uma nota metodológica basta; a informação não deve ser falsificada.

**Não confundir limites com defeitos atuais.** LSan não validado, conversas
ausentes, ausência de comparação no mesmo campo ou falta de limiar de
seletividade são lacunas distintas. Nenhuma permite, isoladamente, afirmar
que consultas retornam tuplas erradas.

## 7. Plano de intervenção após a retomada

O plano aproveita o trabalho salvo. Não propõe reescrever os relatórios ou
refazer toda a bancada. Não foi executado nesta etapa.

| Ordem | Trabalho | Arquivos/artefatos previstos | Critério de conclusão |
|---|---|---|---|
| 1 | Consolidar o diagnóstico em uma lista única, eliminando duplicação das revisões | Esta matriz e resposta da revisão; mapa de requisitos/achados | Todo apontamento com parecer, evidência e situação; nenhum falso positivo tratado como bug corrigido. |
| 2 | Fechar evidências ainda ausentes: primeiro vazamentos, depois decidir se o estresse existente precisa de complemento | Nova pasta de evidências; eventualmente harness de teste separado | Controle de runtime, logs da versão exata, resultado/limite documentado. Se houver defeito novo, isolar e avaliar antes de modificar o programa. Não importar estresse sem fontes. |
| 3 | Completar o técnico: áreas/M32, base experimental, alternativas analíticas, seq/aleatório e síntese por carga | `a-decisoes-testes.tex`, `a-dados-arquitetura.tex`, `b-metodologia.tex`, `b-resultados.tex`, `b-conclusoes.tex`; gerador/verificador de tabelas | Cada justificativa distingue razão técnica, medição e decisão atual. Novas tabelas reconciliam com os CSVs; conclusões respeitam campo, versão, M e política. |
| 4 | Completar o IA: catálogo reconciliado, quadro de §7.1 e antes/depois por dimensão | `c-casos.tex`, `c-testes.tex`, `c-critica.tex`, apêndice gerado e mapa de fontes | IDs sem dupla contagem; risco não apresentado como bug; memória/E/S/correção/tempo separados; baselines e testes localizáveis. |
| 5 | Fazer a limpeza editorial final e alinhar versão/recomendações entre técnico, IA e slides | Bibliografia, capas, seções de limites, slides/roteiro | Limites concisos, referência verificada, `BUILD_DIR` explicado; nenhuma marca de aprovação inexistente; candidato atual e referência antiga inequívocos. |
| 6 | Compilar, verificar, inspecionar e sincronizar o pacote único de revisão | Builds, PDFs canônicos, manifestos e pasta nova de QA | PDF entregue coincide por hash com o validado; tabelas/citações/caminhos conferidos; páginas novas inspecionadas; nenhuma execução antiga apresentada como nova. |
| 7 | Entregar ao grupo a versão completa para revisão final; publicar/integrar quando autorizado | Pacote dos dois relatórios, slides e roteiro/checklist; Git/CI/versionamento posteriores | Grupo revisa os PDFs corretos. Código escolhido, resultados e identificação de entrega correspondem. Tag antiga preservada; aprovação humana e postagem registradas só quando ocorrerem. |

As etapas 3 e 4 podem avançar enquanto um ensaio já autorizado estiver em
execução na etapa 2. A aprovação humana deve ocorrer sobre PDFs completos,
conforme a divisão de trabalho definida pelo usuário; não se transfere a
produção dos textos ao grupo.

Prioridade: consistência da versão e evidências ligadas aos requisitos,
seguidas de clareza editorial. Comparação de 2/4/8 KiB é analítica;
nova carga para achar limiar de seletividade, uma grade de buffers, algoritmo
novo e reconstrução de conversas ausentes não entram no caminho crítico.

## 8. Limitações e preservação

- Nenhum acesso de escrita ao GitHub, commit, merge ou alteração de tag.
- Nenhuma correção nova em fontes do programa, testes ou relatórios.
- Novos arquivos limitam-se a checkpoint, cópias das revisões, conferências,
  esta análise e registro no POST_MORTEM.
- O QA arquivado aprovava a compilação anterior à pausa. Novos registros
  mudam insumos documentais; será necessária validação fresca no fechamento.
- O estado remoto dos PRs não foi reconfirmado. As afirmações de integração
  pendente derivam do estado preservado e das revisões, não de consulta atual.
- Não existe necessidade de uma resposta do usuário para concluir esta análise;
  a execução das intervenções permanece pausada por sua solicitação.


## 9. Esclarecimentos após os comentários do usuário — 30/11/2026

- O `pdftotext -layout` reproduz a transformação de 31² em 312 na página
  36 original. Isso explica a crítica sem identificar qual ferramenta o
  revisor efetivamente usou. Fonte LaTeX e render estão corretos.
- A crítica bibliográfica mistura existência com pertinência. O registro
  arXiv foi reaberto e confirmado; a nota do técnico fala de ferramentas
  de redação/visualização. A proposta é concentrar esse assunto no IA.
- **Ajuste de peso da análise T04:** uma leitura em 43021 corresponde a
  0,0023244462%. A conclusão prática deve ser empate entre LRU e MRU para
  esse caso, preservando 43021/43020 na tabela. A diferença exata não é
  uma pendência relevante nem motivo para outra investigação. Não atribuir
  a leitura residual a ruído: são contagens discretas observadas.
- O usuário reforçou concisão e clareza, sem extensão artificial. Remover
  ressalvas repetidas sobre aprovação/justificativa retrospectiva do técnico;
  explicar diretamente escolha, motivo e consequência. História necessária
  ao processo de IA pode ficar no relatório de IA/POST_MORTEM, sem duplicação.
  Limitações materiais, como M, coortes e LSan, continuam necessárias de
  forma curta. Essas orientações não retomam as correções nesta etapa.


## 10. Orientações confirmadas pelo usuário — 30/11/2026

- Equação: usuário conferiu pessoalmente o PDF e confirmou que está correta.
  Apontamento encerrado, sem ação necessária. Retirar da lista de intervenções
  e da discussão dos relatórios finais. Manter 31²; 961 seria apenas opção
  editorial, sem prioridade. Evidências e revisões originais preservadas.
- Skills: incluir nota de rodapé com link de acesso na primeira menção de
  cada skill comentada no relatório de IA, preferencialmente apontando ao
  SKILL.md/repositório de origem verificado. Não substituir links específicos
  apenas pela referência geral da biblioteca. Quando a cópia tiver adaptações
  locais, distinguir origem e versão utilizada, identificada nos registros
  de proveniência. Evitar repetir notas para a mesma skill.
- Confirmados o empate prático LRU/MRU e a limpeza das ressalvas repetidas.
  Esta confirmação ajusta a estratégia; a implementação dos relatórios
  continua pausada até a retomada.


## 11. Encerramento da lacuna de LSan — 30/11/2026

O usuário executou o auxiliar no terminal, fora do runtime restrito. Foram
conferidos controles limpo/positivo (0/23, vazamento conhecido1337B), 50
arquivos de fontes/testes, hashes dos dois binários, XMLs e logs:108+11casos
C++ sem falhas/skips ou diagnósticos de ASan/UBSan/LSan nas suítes. Resultado
primário em evidencias/REVISAO_RELATORIOS/2026-11-30-lsan-153652/; E43/E44
indexam o resultado e sua conferência. Isso encerra a lacuna de validação
no escopo executado, sem reescrever a falha histórica do runtime ou atribuir
LSan à execução antiga da tag d95acc6. Não foi medida cobertura universal.
