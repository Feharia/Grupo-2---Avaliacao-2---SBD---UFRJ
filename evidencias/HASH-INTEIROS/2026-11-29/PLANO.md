# Hash inteiro em arquivos — candidato de entrega

Autorização: em 29/11 o usuário delegou a escolha e validação da alternativa
mais apropriada. Branch fix/hash-inteiros-entrega, worktree separado, base
d95acc6. Não substituir a tag existente nem publicar/commitar sem autorização.

Hipótese única: módulo euclidiano em inteiros reduz colisões artificiais nos
arquivos/índices estáticos desta base, sem alterar o hash com seed dos
diretórios temporários e do reparticionamento. Strings mantêm a função atual.
Comparar somente uma alternativa com a referência congelada. Métrica
principal: leituras/escritas; overflow e cadeia explicam os efeitos. Não se
busca ótimo global ou ganho obrigatório em todos os cenários.

## Contrato proposto e oráculos independentes

- Helper interno de bucket compartilhado entre HashFile e HashIndex;
  resíduo não negativo também para Int32/Int64 negativos e extremos.
- Preservar hash_key e consumidores com seed. O Hash Join pré-particionado
  usa StorageManager::bucket_of; seu outro lado seguirá a função do arquivo.
- Com 17 buckets, 51 inteiros consecutivos e registros de 1004 bytes cabem
  três por bucket (capacidade quatro): nenhuma página de overflow necessária.
- Com chaves repetidas, contar todas as tuplas e seguir overflow quando
  necessário; a função não elimina concentração de uma mesma chave.
- No secundário Int64, 3400 inteiros consecutivos sobre o índice dimensionado
  para carga 0,8 ficam abaixo da capacidade de 203. Buscar, apagar e reorganizar deve
  preservar registros/RIDs e a atualização do índice.
- Gates: regressões antes/depois, suíte C++/Python, ASan/UBSan e bancada
  integral com referência SQLite. Registrar contagens e checksum; um aumento
  de E/S deve ser explicado, nunca ocultado ou tratado como zero.

## Execução

- [ ] Acrescentar testes de integração e observar falhas na versão original.
- [ ] Implementar helper local e revisar os consumidores de bucket/partição.
- [ ] Rodar testes normais, sanitizers e Python com executáveis definidos.
- [ ] Executar bancada integral com os parâmetros/dados oficiais em saída
  nova, comparar SQLite/matriz e parear as 168 configurações com a referência.
- [ ] Revisão independente do diff/resultados e decisão de adoção.
- [ ] Registrar decisão e efeitos no POST_MORTEM e na documentação, sem
  substituir evidências, tag ou versão anterior silenciosamente.

O candidato é identificado por base + patch/hashes até que haja autorização
de commit/publicação. Resultado do benchmark não deve fingir ser um SHA novo.
