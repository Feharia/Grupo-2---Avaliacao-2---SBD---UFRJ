# Evidências da avaliação da revisão do colega

Avaliação em
`docs/revisao-final/AVALIACAO_REVISAO_COLEGA_2026-11-29.md`.

- `revisao-colega.pdf`: cópia integral do único arquivo recebido em
  `../revisoes-relatorios/`, quatro páginas, sem scripts ou logs anexos.
- `escopo-inicial.json`: SHA-256 da revisão e de todos os arquivos dos
  relatórios fora de `build/`, antes desta avaliação; identifica programa e
  checkout documental. Permite conferir que os relatórios não foram editados.
- `contagem_hash.py`: análise somente de leitura dos CSVs oficiais arquivados,
  com contagem de inteiros e empacotamento de registros fixos. Reproduz a
  mistura uint64 do motor para seed zero e compara com módulo inteiro, com
  a mesma quantidade de buckets e capacidade. Não invoca o SBD.
- `contagem-analitica.json`: resultado do script, hashes dos dados de entrada
  e cálculo ilustrativo do BNL. Asserções conferem população, capacidade,
  overflow e cadeia máxima atuais contra `full/estatisticas.csv`.
- `ARQUIVOS-anterior.sha256`: manifesto local de revisão antes do novo
  acréscimo ao POST_MORTEM. O manifesto publicado continua preservado no
  registro da publicação de C e no Git.
- `verificacao.json`: resultado da conferência final desta avaliação.

Para reproduzir o cálculo a partir da raiz deste checkout:

```bash
python3 evidencias/REVISAO_RELATORIOS/2026-11-29/contagem_hash.py \
  > /tmp/cbd-contagem-hash-reproduzida.json
cmp evidencias/REVISAO_RELATORIOS/2026-11-29/contagem-analitica.json \
  /tmp/cbd-contagem-hash-reproduzida.json
```

Não são estimadas as transferências de consultas após uma troca de função.
O modelo considera carga de registros fixos sem remoções, páginas preenchidas
até a capacidade e uma página primária mesmo para bucket vazio. A cadeia
máxima inclui essa página: 14→5 em curso equivale a 13→4 páginas somente de
overflow. O cálculo do BNL é uma aplicação da fórmula sem cache, não nova
medição do motor.

O enunciado consultado foi
`../Avaliacao_2_v2_Indexacao_e_Processamento_de_Consultas-1.pdf`, §§3.5.3,
5.1, 6, 7.1 e 7.2. O prazo impresso foi desconsiderado, conforme orientação
do usuário. Não se fizeram builds, testes da suíte, sanitizers, novas rodadas
da bancada, modificações nos relatórios ou operações remotas.
