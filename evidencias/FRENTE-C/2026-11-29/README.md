# Frente C, integração interna e slides — evidências

Autorização: em 29/11 o usuário pediu assumir C e terminar a produção,
deixando aos colegas inclusive sua parte de revisão. Orientou não esperar
exportações ou conversas externas. Branch docs/frente-c sobre A 44e40a9;
registros locais posteriores de A/publicação/CI copiados, preservando A.
Nenhuma alteração do motor, tag, dados oficiais ou conteúdo A/B.

## Artefatos e aceitação interna

- Técnico integrado: 52 páginas; relatório de IA: 19; apresentação: 17;
  folha de rosto: uma; amostra editorial: oito.
- `validacao.json`: 112 entradas por hash, incluindo fontes TeX/Bib,
  fragmentos, gráficos/geradores e as 28 fontes históricas. Identificação dos
  seis integrantes/ordem, referências/citações, fontes embutidas e nenhum
  erro de layout/caractere ou referência ausente. A capa equivale à primeira
  página do técnico. O checker detecta PDF alterado durante a leitura.
- Inventário C reproduz fragmentos literais e snapshot Git; oito prompts
  históricos extraídos da transcrição. Não demonstra primeira resposta
  literal inicial, cuja ausência é explícita. Não houve execução do motor.
- Gate A/B reavaliou tabelas/modelos contra os brutos preservados. As duas
  figuras novas dos slides são seleções de medianas já validadas; seus PDFs
  regenerados coincidem em pixels a 90 dpi. Não são novas medições.
- `reproducao.json` e `revalidacao-reproducao.json`: cinco PDFs compilados
  em outro diretório, com textos, páginas e 112 insumos idênticos. Os bytes
  PDF diferem por metadados; não se promete identidade binária entre builds.
- `compilacao-final.log` e `compilacao-reproducao.log` preservam os comandos
  e resultados de compilação; fontes e intermediários não foram misturados.

## Inspeção visual

Todas as 19 páginas finais de IA e os 17 slides foram vistos em folhas de
contato; a capa individual deriva da capa técnica já conferida e tem todos
os nomes/DREs. As 52 páginas do técnico e oito da amostra são idênticas em
pixels às versões inspecionadas anteriormente. Metadados em
`inspecao-visual.json`; renders temporários em
`/tmp/cbd-frente-c-qa-sequencial/`. Isso é inspeção de IA, não aprovação humana.

Foram corrigidos: um nome de script sem quebra de linha, fragmento de código
dividido entre páginas, parágrafo isolado e til no modo enhanced do Gnuplot
sobrepondo rótulos percentuais. Não houve redução artificial da fonte para
alterar número de páginas. Os gráficos dos slides têm menos categorias e
fonte apropriada à projeção; os gráficos completos permanecem no técnico.

## Revisão independente e regressão

`REVISAO.md` preserva as respostas do revisor. Corrigida a redação sobre
CMake local permitir o substituto enquanto CI exige GoogleTest real.
Outro achado: apenas incluir proveniencia.json no preflight deixava seus
28 arquivos referenciados sem conferência direta depois da QA. A regressão
`vinculo-historico-antes.log` falhou por ausência de hash; após incluir os
caminhos e os prompts complementares, `publicador-depois.log` registra nove
testes OK. Revisor reconferiu hashes e renderização dos gráficos.
Os testes usam Git/API simulados; não comprovam publicação ou CI remoto.

## QA intermediária descartada

`qa-intermediaria-invalidada.json` é a cópia intacta da primeira captura;
não usar como aceitação. Duas compilações no mesmo diretório se sobrepuseram,
e a inspeção viu 20 páginas enquanto a captura de metadados registrara 19.
A produção descartou essa conferência, passou a compilar em sequência e
acrescentou comparação de hash antes/depois da leitura/render e contagem das
quebras de página do texto. A QA final e a reprodução independente passaram
com os mesmos 19 fólios e fontes finais. Não foi defeito do SBD.

DOC-C1/C2/C3 e I2/I3 estão prontos para integração/revisão. DOC-R1 e a
aprovação/envio de F1 continuam humanos. Publicador preparado para branch C,
PR draft sobre A e aviso a #37, sem merge/tags/fechamento de issues/postagem.
Posteriormente, o usuário confirmou a publicação no PR #41, SHA a4a3ce6,
com as cinco tarefas Done no Project. Comprovante copiado para publicacao/.
O publicador não consulta CI; checks de C ainda não confirmados.
