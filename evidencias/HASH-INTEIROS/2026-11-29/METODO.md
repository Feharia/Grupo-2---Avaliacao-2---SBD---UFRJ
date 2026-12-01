# Escopo da alternativa de hash

Esta é uma revisão de escolha de dispersão, não uma correção de tuplas
comprovadamente perdidas na versão anterior. O enunciado pede a função
adequada ao domínio; a análise da base preservada encontrou colisões entre
grupos inteiros que o módulo evita. A hipótese foi registrada antes da
rodada integral do candidato.

## Alteração e consumidores

Somente `layer3/structures.hpp` e `structures.cpp` mudam no motor. HashFile
e HashIndex passam a usar um helper interno comum:

- Int32/Int64: resíduo euclidiano no intervalo [0,buckets), com divisor
  positivo promovido a Int64; evita abs(INT64_MIN) e o cast unsigned de
  negativos antes do módulo.
- Strings: exatamente a função anterior `hash_key(key,0) % buckets`, sem
  converter CPF para número ou perder zeros iniciais.

O tamanho de registros/páginas, RIDs, M e contadores não muda. `hash_key`
e os seeds de ScratchSpace e Hash Join permanecem idênticos. Quando o join
aproveita o hash primário, rotear a outra relação por `StorageManager::bucket_of`
usa o mesmo cálculo do arquivo. Função e quantidade de buckets são coerentes
entre arquivos criados pela mesma implementação.

Não há migração de arquivos de dados existentes. As comparações constroem
organizações novas a partir dos CSVs. A tag e os arquivos anteriores são
referência preservada, não arquivos a reabrir com outro mapa de buckets.

## Testes e independência dos esperados

Cinco testes de integração exercitam componentes reais. Esperados de
dispersão vêm de domínio e capacidade de páginas, sem chamar a função
testada para calcular o resultado:

- 51 inteiros consecutivos, 17 buckets, três por bucket, capacidade quatro;
  entradas positivas e negativas em Int32/Int64 não precisam de overflow.
- 17 chaves, cada uma repetida três vezes: mesma capacidade, com todas as
  ocorrências recuperadas. Não se confunde repetição de chave com colisão.
- Secundário dimensionado sobre dados existentes: busca, exclusão e
  reorganização conferem a manutenção do índice e recuperação do registro.
- Extremos: buscas/remoções e resíduos literais em 17 buckets, incluindo
  INT64_MIN, sem usar a aritmética da implementação como oráculo.
- HashIndex diretamente com 3400 Int64 e 17 buckets: 200 entradas por bucket,
  capacidade203. É carga dirigida próxima de0,985; não é o dimensionamento
  automático de0,8 do experimento principal. RIDs opacos são conferidos sem
  buscar uma tabela inexistente.

A primeira bateria tinha quatro casos: dois falharam por overflow e dois
controles passaram. A revisão independente apontou reforçar extremos e
proteger especificamente o secundário; a bateria final de cinco casos foi
executada também contra a biblioteca congelada original: quatro falham e
o controle de manutenção passa. Um mutante que mantinha somente HashIndex
no cálculo antigo também foi rejeitado, com seis páginas de overflow.

## Comparação experimental

Uma alternativa, mesma semente/escala, M e políticas do congelamento. A
bancada integral e a referência SQLite são novas execuções. A comparação
antes/depois usa os três primeiros lotes/repetições comuns em cada uma das
168 configurações; não soma custos de cargas distintas como se suas
frequências tivessem sido fornecidas. O CSV completo registra também casos
sem mudança ou com aumento. E/S é transferência arquivo-buffer, não I/O
físico do SSD. Tempos/convergência são preservados, sem inferência de
aceleração temporal entre as rodadas.

Módulo não é melhor em qualquer domínio: valores separados pelo número de
buckets podem colidir. A escolha é sustentada pelo domínio medido e pelos
testes, sem promessa de ótimo global. O resultado de cada operação, inclusive
eventuais aumentos de E/S, determina a decisão final de adoção.
