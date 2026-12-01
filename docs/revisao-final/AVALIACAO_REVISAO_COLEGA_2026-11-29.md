# Avaliação da revisão dos relatórios — 29/11/2026

A revisão é útil e identifica fragilidades reais, sobretudo na escolha do
chunk do BNL e na justificativa da função de hash. Há também generalizações
que precisam de ressalvas. Ela sustenta ações de revisão experimental e
documental; não demonstra um novo defeito de correção de tuplas nem permite
certificar que o motor inteiro está correto.

## Escopo e evidências

- Programa confrontado: `d95acc612b7885e6d35839f15c227c1cd527fca0`, tag
  `entrega-programa-2026-11-27`. Implementação local idêntica à congelada.
- Documentação: branch `docs/frente-c`, HEAD `a4a3ce6`. O técnico tem 52
  páginas; o IA local tem 20, após revisão editorial do apêndice ainda não
  publicada. O IA publicado nesse HEAD tem 19. O PDF do colega não identifica
  os hashes dos relatórios ou o SHA do programa que ele executou.
- Lidos os quatro fólios da revisão, trechos pertinentes do enunciado,
  fontes do motor, relatórios, histórico e resultados oficiais preservados.
  Uma segunda leitura independente conferiu BNL, caminhos de junção,
  orçamento das seleções e comparação Curso–Aluno.
- Não se executaram o SBD, testes C++/Python da suíte, sanitizers ou uma nova
  bancada. Executou-se somente um cálculo analítico reproduzível sobre os
  CSVs oficiais arquivados. Ele não mede E/S de um executável alterado.
- O PDF recebido não acompanha os scripts, comandos ou logs dos novos
  testes de estresse, da medição com chunk 26 ou da sensibilidade a M.
  Esses resultados permanecem **relatados pelo colega**, com as confirmações
  parciais indicadas abaixo.

PDF recebido, hashes, cálculo e resultados estão em
[evidencias/REVISAO_RELATORIOS/2026-11-29](../../evidencias/REVISAO_RELATORIOS/2026-11-29/).

## Avaliação dos apontamentos

| Item do colega | Avaliação | Tratamento recomendado |
|---|---|---|
| 1. Junções D/E não usam os secundários | Confirmado para os secundários não clustering dessas configurações; a afirmação sobre todos os caminhos da API é ampla demais. | Explicitar os acessos efetivos e o alcance da matriz. Não concluir que índices secundários são inúteis. |
| 2. BNL poderia usar chunk 26 | Confirmado pelo plano e pela conta de memória. Nossa justificativa de 16 é insuficiente. | Corrigir a explicação e avaliar uma comparação controlada de chunks. |
| 3. M=2 influencia B+ versus Hash | Influência é pertinente; falta justificar a escolha. O técnico já restringe suas conclusões à configuração medida. | Tornar a justificativa explícita; tratar M=4/8 como resultados ainda sem artefatos reproduzíveis. |
| 4. Hash dispersa pior nesses domínios | Confirmado por contagem analítica independente dos dados oficiais. | Rever o argumento e decidir conscientemente se haverá experimento com alternativa. |
| 5. Curso–Aluno B/D, Heap e entrega | Mistura de fatores confirmada; omissão de campos carece de razão explícita. Heap por apêndice já tem justificativa. Integração documental continua pendente conhecida. | Corrigir a interpretação do gráfico e completar razões; integrar somente após revisão. |
| 6. Limites da evidência de IA | Ausência da resposta literal inicial é real; a comparação antes/depois não se resume a velocidade. | Preservar a limitação e distinguir melhoria de correção, memória, E/S e tempo. |

### 1. Secundários nas junções

`src/layer1/bench.cpp:354–378` define os arranjos e `:577–595` declara os
acessos efetivos. BNL, geração de runs e particionamento varrem a organização
primária nas configurações questionadas. Os secundários não clustering de
D/E não são usados. Os resultados oficiais confirmam A=E e B=D nas junções
grande–grande e pequeno–pequeno.

O texto de `b-resultados.tex` deve ser mais específico que “não
necessariamente percorrem”. Entretanto, substituir isso por “os algoritmos
nunca usam índices secundários” seria incorreto: o plano de Sort-Merge aceita
ordem de B+ clustering e pode usar o cursor correspondente
(`monitor.cpp:181–193`, `algorithms.cpp:223–226`,
`storage_manager.cpp:280–283`). Esse caminho não é o secundário não
clustering das configurações em discussão.

A presença das configurações atende à cobertura nominal da matriz; não
demonstra o efeito de usar esses índices. O aceite da matriz e a comparação
SQLite não resolvem essa questão experimental. Incluir uma execução por
B+ secundária seria trabalho novo; não decorre automaticamente deste
apontamento que o algoritmo atual produza tuplas erradas.

### 2. Chunk do BNL

O plano usa `floor(M/2)` por padrão, salvo casos em que a externa cabe
inteira, e admite um chunk explícito (`monitor.cpp:161–177`). O handoff,
seção “Acoplamentos que esvaziam um fator experimental”, registra a intenção
de deixar cache para observar diferenças entre LRU e MRU. Isso explica uma
opção experimental, não uma escolha que minimize E/S do BNL.

Para Aluno–Inscrição Heap, com M=32 e RecordView de 24 bytes:

| Chunk | Diretório | Página interna | Reserva ocupada | Rodadas | Custo pela fórmula, sem cache |
|---:|---:|---:|---:|---:|---:|
| 16 | 3 | 1 | 20 | 41 | 70.141 |
| 26 | 5 | 1 | 32 | 25 | 43.021 |

O diretório de três molduras vale para chunk 16. Com 26 são cinco; ainda
assim o conjunto cabe exatamente em M. A conta é
`646 + ceil(646/26) * 1695 = 43021`, redução de aproximadamente 38,7%.
Ela corrobora a plausibilidade da medição relatada, sem substituí-la.

O relatório explica corretamente por que não usar ingenuamente M−2=30,
mas isso **não justifica escolher 16 em vez de 26**. Essa insuficiência deve
ser corrigida. Também é necessário condicionar a vantagem observada de MRU
ao chunk e ao cache livre. Mesmo com 43.021, BNL continuaria mais caro que
Sort-Merge (11.723) e Hash (7.075) nesse caso; não há inversão demonstrada
desse ranking.

### 3. M=2 nas seleções

Falta uma razão explícita para esse valor. A implementação permite explicar
retrospectivamente que duas páginas são o menor orçamento comum capaz de
acomodar acesso ao secundário e recuperação no Heap; isso não demonstra
que seja um orçamento representativo ou ótimo, nem prova que tenha sido a
razão histórica da escolha.

Há duas ressalvas à revisão. O técnico já diz “nessa configuração” na
comparação de DRE e declara, nas conclusões, M=2, ausência de curva de
memória e necessidade de reavaliar fora das configurações medidas.
Além disso, dizer que “não cabe a raiz” é impreciso: uma página de raiz cabe
em duas molduras. A questão envolve manter o caminho e as folhas entre
buscas; as estatísticas oficiais registram altura três e quatro páginas
internas para essa B+.

Os valores M=4/8 ainda precisam dos artefatos do colega para reprodução.
Sua própria tabela mantém Hash mais barato nos três valores, com vantagem
menor. Ela mostra sensibilidade, não uma inversão da recomendação. O
enunciado não exige expressamente uma varredura de M, mas justificar o
valor e delimitar a conclusão é necessário.

### 4. Função de hash

A crítica é tecnicamente relevante para o §3.5.3 do enunciado, que pede
escolher a função segundo domínio, dispersão e colisões. O módulo por primo
é uma alternativa legítima para os inteiros desta base; o argumento de
“usar a chave inteira” não basta para justificar a mistura escolhida.

O cálculo independente aplica a rotina de `common.cpp:171–184`, seed zero,
às chaves oficiais e compara com `k % nbuckets`, mantendo buckets e
capacidade por página. O empacotamento reproduz os overflows e as cadeias
máximas registrados nas estatísticas atuais:

| Organização | Overflow atual → módulo inteiro | Buckets vazios atual → módulo | Cadeia máxima atual → módulo, incluindo página primária |
|---|---:|---:|---:|
| aluno_h_dre | 87 → 0 | 0 → 0 | 2 → 1 |
| inscricao_h_dre | 495 → 0 | 2 → 0 | 2 → 1 |
| aluno_h_curso | 580 → 549 | 80 → 11 | 14 → 5 |

O PDF informa 13→4 para a última cadeia. Esses números são compatíveis com
contar somente as páginas de overflow, excluindo a primária; essa convenção
precisa ser explicitada antes de tratar o caso como divergência de dados.
Para curso, o módulo não elimina o overflow causado por muitos registros
com a mesma chave.

O resultado enfraquece a justificativa atual e demonstra uma alternativa
com melhor distribuição nesses dados. Não mede o ganho em consultas e não
estabelece a melhor função para quaisquer domínios ou sementes. A escolha
atual precisa ser defendida com seus custos reais ou reavaliada; não basta
manter uma alegação genérica de boa dispersão.

Alterar `hash_key` não afeta só uma tabela: a rotina também é usada nos
índices secundários, no particionamento com seed do Hash Join e nos
diretórios auxiliares (`structures.hpp`, `algorithms.cpp`, `handles.cpp`).
Poucas linhas de diff não significam validação pequena. Uma eventual troca
deve distinguir essas finalidades e preservar a coerência entre consumidores.

### 5. Demais pontos

- **Curso–Aluno B/D:** confirmado. B ordena Aluno.curso; D ordena
  Curso.codigo e mantém Aluno em Heap com secundário. Não se pode atribuir
  a diferença isoladamente à adição do secundário. A Figura 6.2 pode permanecer
  como comparação de configurações completas, com essa ressalva explícita.
  O §6 recomenda variar um fator; isso não proíbe apresentar arranjos
  completos, mas limita conclusões causais.
- **Campos multivalorados:** falta explicar por que foram omitidos.
  O enunciado permite ajustar campos; isso não exige automaticamente
  implementar listas nesta etapa.
- **Mapa de espaço livre:** a manutenção sem uso na colocação é real;
  `a-decisoes-testes.tex` já explica apêndice, estabilidade dos RIDs e lacunas
  até reorganização. Remover ou passar a usar o mapa seria outra alteração
  de implementação, sem defeito funcional demonstrado por esse ponto.
- **Integração:** a necessidade de integrar as branches documentais é real
  e já está registrada. Os arquivos existem na cadeia de PRs, não estão
  perdidos. Esta avaliação não realiza merges nem confirma estado remoto novo.
- **Cinco testes Python pulados:** existem exatamente cinco casos protegidos
  pela presença do binário da bancada em três arquivos. O padrão relatado
  é compatível com `BUILD_DIR` não apontando para o build; não é evidência
  de cinco testes falhando nem invalida uma execução anterior com 69 casos.

### 6. Relatório de IA e alegações de correção

A resposta literal inicial não foi preservada; b61b87b é o primeiro snapshot
disponível e já contém iterações da IA. Isso é uma limitação real. Contudo,
o enunciado também usa a expressão “antes de qualquer modificação manual”:
autocorreção da IA e modificação manual não são sinônimos. Não se deve
concluir que inexiste todo código bruto preservado, nem assegurar atendimento
integral sem considerar essa lacuna histórica.

É legítimo pedir evidência mais forte de eficiência. Mas os casos anteriores
têm falhas reproduzidas, controles, invariantes independentes e comparações
antes/depois; o ganho não se restringe ao tempo. Passar a respeitar ocupação,
memória e alocação é melhoria demonstrável mesmo com custo adicional.
“Supera” deve ser explicado por dimensão, sem vender melhora universal de
velocidade ou ocultar regressões. Os novos apontamentos poderão entrar no
post-mortem como revisão posterior; não como correções já executadas.

Os novos testes de estresse relatados pelo colega são úteis, mas sem seus
fontes/logs não podem ser incorporados como execução reproduzível do grupo.
Mesmo que passem, não autorizam “não há bug funcional na main” ou “todos os
requisitos estão demonstrados”: testes finitos sustentam conclusões dentro
das condições testadas.

## Encaminhamento recomendado

1. Tratar primeiro os acertos documentais: razões de chunk e M, alcance dos
   caminhos D/E, interpretação B/D e argumento da função de hash. Não mudar
   números oficiais para acomodar resultados ainda não reproduzidos.
2. Solicitar ao colega SHA, comandos, scripts, sementes e logs dos novos
   testes e experimentos, sem condicionar esta avaliação à resposta.
3. Decidir separadamente se serão feitos experimentos controlados de
   chunk/M e uma avaliação de alternativa de hash. O hash merece prioridade
   pela relação direta com o requisito de dispersão; a contagem disponível
   já é suficiente para não descartar a crítica.
4. Não aceitar automaticamente “duas mudanças pequenas e nova bancada”.
   Se houver mudança do programa congelado, usar candidato separado,
   regressões, comparação com a referência, nova rodada e identificação
   explícita da versão. Não substituir a tag ou resultados antigos.

Nesta tarefa foram acrescentados somente a avaliação e seus registros de
evidência. Relatórios, dados oficiais e implementação não foram alterados;
nenhum teste novo do motor foi alegado, e não houve commit, push ou merge.
