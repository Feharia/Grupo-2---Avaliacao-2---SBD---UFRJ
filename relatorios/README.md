# Relatórios COS480 — infraestrutura e integração

O técnico integra as frentes A e B. A Frente C produz o relatório de IA
separadamente, reutilizando o estilo e a identificação. O programa avaliado
continua na tag `entrega-programa-2026-11-27`, commit `d95acc6`.

## Organização

- `compartilhado/cbd-report.sty`: somente convenções editoriais comuns.
- `compartilhado/integrantes.{json,tex}`: seis nomes/DREs na ordem enviada
  pelo usuário; o JSON registra a origem. Não inferir autoria ou contribuições.
- `compartilhado/propostas-{a,b,c}.bib`: referências de cada frente.
  `referencias.bib` é consolidado por script, rejeitando chaves duplicadas.
- `tecnico/main.tex`: composição dos capítulos A+B e apêndices.
- `tecnico/secoes/`: conteúdo, sem preâmbulos individuais.
- `tecnico/figuras/a-*.dot`: fontes editáveis dos quatro diagramas.
- `exemplo/main.tex`: amostra editorial interna, sem resultados novos.
- `ia/main.tex`: reservado à Frente C; ainda não fornecido nesta branch.
- `build/`: saídas intermediárias ignoradas pelo Git.

Os oito gráficos experimentais permanecem em sua origem canônica
`../analise/entrega-2026-11-27/final-b/`; não foram copiados ou recalculados
para a integração. O dicionário é gerado a partir do esquema da tag em
`../docs/frente-a/gerado/`. Catálogos/hashes e notas da entrega A estão em
`../docs/frente-a/`. A prévia isolada de B permanece como histórico da entrega.

## Compilação

Requisitos: GNU Make, Python 3.11+, Graphviz (`dot`), LuaLaTeX, latexmk,
Biber e Poppler (`pdfinfo`, `pdffonts`, `pdftotext`, `pdftoppm`). TeX Live
deve oferecer KOMA-Script, Latin Modern, babel/brazil, fontspec, microtype,
amsmath, booktabs, longtable, tabularx, graphicx, placeins, siunitx, xurl, csquotes,
listings, algorithm/algpseudocode, scrhack, scrlayer-scrpage, biblatex e hyperref.
A classe é `scrreprt`, sem classe própria ou shell escape.

Na raiz do repositório:

```bash
make -C relatorios tecnico exemplo
make -C relatorios verificar
```

Saídas: `relatorios/build/tecnico/main.pdf` e `build/exemplo/main.pdf`.
Para conferir todas as páginas como imagens em uma pasta nova:

```bash
python3 -B scripts/verificar_relatorio_tecnico.py --render
```

Para um segundo build, usar `BUILD_DIR` novo, por exemplo:

```bash
compilacao=$(mktemp -d /tmp/cbd-relatorios-XXXXXX)
make -C relatorios BUILD_DIR="$compilacao/build" tecnico exemplo
python3 -B scripts/verificar_relatorio_tecnico.py \
  --build-dir "$compilacao/build" --render
```

O build usa caminhos relativos ao diretório `relatorios/`; caminhos pessoais
dos logs históricos não são dependências. Fontes, diagramas e bibliografia
estão no checkout; não se consulta rede durante a compilação. Cache de fontes
e intermediários ficam no diretório de build. Não se exige PDF idêntico byte
a byte em builds com metadados de data distintos.

O verificador confere esquema, hashes, inventário histórico de testes,
identificação, referências e citações, gráficos, fontes embutidas e erros
de layout. Ele não executa o motor nem concede aprovação humana. A inspeção
visual e a revisão final do grupo continuam necessárias. Não usar Python
com `-O`, pois as verificações empregam asserções.

## Integração com C

O relatório de IA pode usar a mesma primeira linha de `tecnico/main.tex`,
`\usepackage{compartilhado/cbd-report}`, identificação por
`\input{compartilhado/integrantes.tex}` e a bibliografia comum.
Configurações do estilo não devem ser copiadas ao preâmbulo de C.
Depois de fornecer `ia/main.tex`, `make -C relatorios ia` compila-o de forma
independente, em `build/ia/`. Conteúdo e ilustrações de C não foram editados.

Ao acrescentar `propostas-c.bib`, consolidar novamente com
`make -C relatorios -B compartilhado/referencias.bib`. Se uma referência já
existe em A/B, reutilizar sua chave; o consolidador rejeita duplicatas,
sem decidir automaticamente qual versão bibliográfica deveria prevalecer.
O técnico imprime apenas as referências que cita.

O cabeçalho, a tipografia e as convenções são comuns. O título, a composição,
as seções, os agradecimentos/divulgações e a aprovação de cada documento
continuam sob responsabilidade de sua frente e dos autores humanos.
