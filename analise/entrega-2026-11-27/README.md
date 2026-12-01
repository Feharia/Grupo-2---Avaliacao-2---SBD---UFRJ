# Análise e gráficos da rodada oficial

Leia a [análise experimental](ANALISE.md) ou abra o [caderno de gráficos em PDF](gerado/graficos.pdf).
Programa congelado em `d95acc6`; resultados oficiais preservados sem alteração.
Esta pasta constitui o passo 1 da preparação da entrega, não o relatório
acadêmico final nem uma nova versão do programa.

## Figuras

Cada figura tem versões vetoriais PDF/SVG e uma versão PNG de 1800 × 1100.

| Figura | Pergunta | PDF | SVG | PNG |
|---|---|---|---|---|
| 01 | Como se comportam os algoritmos no menor × menor? | [PDF](gerado/figuras/01_j_pequenas.pdf) | [SVG](gerado/figuras/01_j_pequenas.svg) | [PNG](gerado/figuras/01_j_pequenas.png) |
| 02 | O que muda quando somente uma entrada é grande? | [PDF](gerado/figuras/02_j_grande_pequena.pdf) | [SVG](gerado/figuras/02_j_grande_pequena.svg) | [PNG](gerado/figuras/02_j_grande_pequena.png) |
| 03 | Como a organização muda o melhor join grande? | [PDF](gerado/figuras/03_j_mestre_detalhe.pdf) | [SVG](gerado/figuras/03_j_mestre_detalhe.svg) | [PNG](gerado/figuras/03_j_mestre_detalhe.png) |
| 04 | Quanto do custo do join grande é leitura ou escrita? | [PDF](gerado/figuras/04_leituras_escritas.pdf) | [SVG](gerado/figuras/04_leituras_escritas.svg) | [PNG](gerado/figuras/04_leituras_escritas.png) |
| 05 | Qual o custo por chave nos mesmos lotes? | [PDF](gerado/figuras/05_igualdade.pdf) | [SVG](gerado/figuras/05_igualdade.svg) | [PNG](gerado/figuras/05_igualdade.png) |
| 06 | Quando o índice ajuda ou prejudica uma faixa? | [PDF](gerado/figuras/06_faixas.pdf) | [SVG](gerado/figuras/06_faixas.svg) | [PNG](gerado/figuras/06_faixas.png) |
| 07 | Qual a diferença LRU/MRU nas mesmas repetições? | [PDF](gerado/figuras/07_politicas_pareadas.pdf) | [SVG](gerado/figuras/07_politicas_pareadas.svg) | [PNG](gerado/figuras/07_politicas_pareadas.png) |
| 08 | Os estimados acompanham os medidos? | [PDF](gerado/figuras/08_estimado_medido.pdf) | [SVG](gerado/figuras/08_estimado_medido.svg) | [PNG](gerado/figuras/08_estimado_medido.png) |
| 09 | Quais são os maiores desvios de estimativa? | [PDF](gerado/figuras/09_erros_estimativa.pdf) | [SVG](gerado/figuras/09_erros_estimativa.svg) | [PNG](gerado/figuras/09_erros_estimativa.png) |
| 10 | Como os arquivos crescem com a manutenção? | [PDF](gerado/figuras/10_ocupacao.pdf) | [SVG](gerado/figuras/10_ocupacao.svg) | [PNG](gerado/figuras/10_ocupacao.png) |
| 11 | Como se comportam os equijoins opcionais? | [PDF](gerado/figuras/11_juncoes_opcionais.pdf) | [SVG](gerado/figuras/11_juncoes_opcionais.svg) | [PNG](gerado/figuras/11_juncoes_opcionais.png) |
| 12 | O que muda ao inverter os papéis do join? | [PDF](gerado/figuras/12_papeis.pdf) | [SVG](gerado/figuras/12_papeis.svg) | [PNG](gerado/figuras/12_papeis.png) |

A identificação das células A–E está na análise; P01…P16 da figura 07
estão em [legenda_politicas.csv](gerado/tabelas/legenda_politicas.csv) e
E01…E12 da figura 09 em [legenda_erros.csv](gerado/tabelas/legenda_erros.csv).
Os valores de todas as combinações, incluindo dispersão e n, estão em
[resumo_168_combinacoes.csv](gerado/tabelas/resumo_168_combinacoes.csv).

## Reprodução

Dependências usadas: Python 3.11 com biblioteca padrão, GNUplot 6.0 com
terminais `svg`, `pngcairo`, `pdfcairo` e `pdfunite` para reunir os PDFs.
Não é necessário instalar Matplotlib, NumPy ou Pandas. A geração não
executa o motor e não modifica os CSVs de entrada.

Na raiz do checkout:

```bash
python3 scripts/analisar_experimentos.py --saida /tmp/cbd-analise-nova
```

Escolha uma saída inexistente. O script rejeita diretório existente e usa
por padrão os CSVs da evidência oficial versionada. `--fonte` permite
especificar outra cópia dos mesmos artefatos do SHA congelado. Os scripts
GNUplot exportados contêm os caminhos da execução; para gerar em outro
checkout, executar novamente o script Python.

`gerado/proveniencia.json` registra os hashes de entrada, do gerador e as
versões de ferramentas. Os gráficos não corrigem nem substituem as tabelas
históricas. O pareamento novo evita atribuir à política a diferença de lotes
quando a parada adaptativa produz quantidades distintas de repetições.

A [validação](VALIDACAO.md) descreve as conferências numéricas, reprodução e revisão independente.
