# Entrega A, infraestrutura e integração A+B

Programa congelado d95acc6; base documental B 83cfb5b. O usuário autorizou
assumir A, ainda sem responsável, e forneceu os seis nomes/DREs na ordem
usada. Foram produzidos capítulos/diagramas A, estilo compartilhado, amostra
e o técnico integrado. C permanece independente; não se editou seu conteúdo.

## Conferências

- `docs/frente-a/gerado/inventario.json`: seis tabelas/36 campos extraídos
  da tag e comparados com CSV/estatísticas; 114 nomes de testes C++ conferidos
  com XMLs (103+11), 69 Python com fontes/log. As árvores a502/d95/HEAD do
  diretório Implementacao são idênticas. Isso usa artefatos históricos;
  nenhum teste C++ ou nova bancada foi executado nesta tarefa.
- `validacao.json`: identificação de seis integrantes; 40 referências
  internas e 14 chaves bibliográficas; 12 figuras; fontes embutidas e sem
  referências/caracteres ausentes, Overfull ou float grande demais.
  Fontes efetivamente compiladas têm hashes e não são mais novas que o PDF.
  Um manifesto adicional cobre Bib/DOT/SVG/PNG, Makefile, identificação JSON
  e geradores, incluindo entradas que não aparecem no recorder do TeX.
  O gate de B reavalia 168 expressões e tabelas contra os brutos preservados.
- `reproducao.json`: builds em diretórios distintos produziram o mesmo
  texto extraído e os mesmos hashes de entrada. PDF pode diferir em
  metadados; não se exige igualdade binária. Inventário gerado novamente
  ficou idêntico byte a byte. `ferramentas.json` registra versões.
- `compilacao-inicial-capa-erro.log`: primeira compilação identificou uso
  de `\par` em argumento curto de `\subject`. Substituição por quebra de
  linha apropriada corrigiu a capa. Também foram resolvidos avisos de fonte
  monoespaçada bold, floats KOMA e versão PDF. Não eram defeitos do motor.
- `compilacao-{tecnico,exemplo}.log`: última compilação bem-sucedida.
  Dois problemas de layout na primeira integração (SHA não quebrável e
  dimensão do ER) foram corrigidos. A disposição dos diagramas foi
  ajustada para manter cada vista junto à sua seção; a introdução e o
  apêndice perderam repetições, sem reduzir fonte ou suprimir campos.
- `verificacao-final.log` e `revalidacao-final.json`: nova execução de
  `make -C relatorios verificar` antes do commit, aprovada. O cache de fontes
  levou o latexmk a recompilar. Texto e os dois manifestos de entrada ficaram
  idênticos; apenas os bytes/metadados dos PDFs do build mudaram. Os PDFs
  estáveis mantêm os hashes de `validacao.json`, com inspeção já registrada.

## Inspeção visual

Técnico final: 52 páginas; amostra: oito. Todas as 54 páginas da integração
anterior foram vistas em folhas de contato; a capa também em resolução
integral, com nomes e DREs legíveis. Após a revisão editorial, 41 corpos de
páginas continuaram idênticos em comparação de pixels a 90 dpi, excluídos
cabeçalhos/rodapés e paginação. As 11 alteradas (2, 3, 4, 5, 7, 9, 10,
11, 12, 13 e 40) foram reinspecionadas. Oito páginas da amostra foram
inspecionadas e são idênticas às da versão final.

`comparacao-visual.json` registra a correspondência, e os comandos do
README geram todos os renders novamente. Imagens temporárias estão em
`/tmp/cbd-tecnico-qa-entrega/`; não são necessárias à compilação.
Não foram observados cortes, sobreposições ou conectores sobre texto.
Essa inspeção é de IA e não substitui a revisão humana final.

## Revisão independente e limites

O subagente `review_frente_a`, acionado pela skill requesting-code-review,
confrontou os requisitos §§2–4/7.2 e os capítulos/diagramas com a tag.
Identificou três ajustes: clustering NOT UNIQUE como configuração medida,
e não limite geral da API; gatilho de compactação/reuso de slots; e
justificativa dos parâmetros Hash/domínio. Apontou também esclarecer a
comparação com a transferência anterior global. Todos foram incorporados
e reconferidos pelo revisor, sem alteração de arquivos por ele ou execução
do motor. Respostas preservadas em `REVISAO.md`.

Justificativas retrospectivas são identificadas. NATURAL/JOIN ON, M/RSS,
catálogo resumido, ausência de medição de alternativas e LSan não validado
continuam explícitos. Sem alegação de conformidade normativa, eficácia de
skills ou correção universal. I2/revisão conjunta dependem do relatório C;
AVA, merge na main e aprovação final permanecem humanos.

## Publicador documental

Revisão estática apontou uma lacuna do preflight: o recorder `.fls` não
inclui bibliografia lida pelo Biber nem fontes editáveis dos diagramas e
Makefile. Três regressões alteraram proposta bibliográfica, DOT e Makefile
depois da validação. `publicador-fontes-antes.log`: oito testes, três falhas
por aceitação indevida. O gate passou a registrar esses insumos explicitamente,
e o publicador confere seus hashes. `publicador-fontes-depois.log`: oito OK.
Dois builds foram novamente conferidos com o manifesto ampliado, sem alterar
os PDFs já inspecionados. Os testes usam Git/API simulados e não comprovam
publicação, acesso ao GitHub ou CI remoto.

O script publica apenas `docs/frente-a`, sem tags/force, cria/reutiliza PR
draft sobre B e registra entrega nas tarefas #24–27/#34. Não realiza merge,
não fecha issues e mantém a revisão humana pendente.

Execução real posteriormente confirmada pelo usuário: PR #40, SHA 44e40a9,
cinco tarefas Done no Project. Comprovante copiado para `publicacao/`.
O publicador não consultou CI. Posteriormente, o usuário confirmou os seis
checks aprovados do PR #40; a saída estruturada está em `publicacao/`.
