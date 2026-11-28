# Verificações desta análise

- Verificador independente com janelas SQL/SQLite: 168 medianas do total,
  84 medianas de deltas e seus percentuais, 297 pares com resultados iguais.
- Duas gerações em diretórios separados: 16 CSVs numéricos/referências
  idênticos byte a byte. PDFs podem conter metadados de data de criação;
  não se exige igualdade binária desses arquivos para afirmar reprodução
  dos dados apresentados.
- Metadados registram SHA-256 dos CSVs de entrada e do gerador; conferidos
  novamente pelo verificador. Código e evidências oficiais permaneceram
  sem alterações.
- 12 figuras × 3 formatos, caderno PDF de 12 páginas; arquivos existentes,
  legíveis e PNGs inspecionados visualmente. Ajustados margens, legendas e
  interpretação dos underscores do GNUplot, sem alteração dos dados.
- Rejeitados diretório de saída existente e fonte com flush final não zero.
- Links dos documentos conferidos e revisão metodológica independente
  (skill requesting-code-review) sem achados acionáveis.

Comandos, na raiz deste checkout:

```bash
python3 scripts/analisar_experimentos.py --saida /tmp/cbd-analise-nova
python3 scripts/verificar_analise.py /tmp/cbd-analise-nova
```

O arquivo [validacao.json](validacao.json) resume os resultados. Nenhum teste
C++ ou nova medição da bancada foi executado: esta tarefa transforma e
interpreta os dados já aceitos, sem modificar o sistema.
