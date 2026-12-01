# Evidências da produção experimental documental

Programa e rodada: `d95acc612b7885e6d35839f15c227c1cd527fca0`.
Esta tarefa produziu os fragmentos B; não executou novamente o motor, a
suíte C++ ou benchmarks. A leitura do código congelado limitou-se à
conferência dos parâmetros, modelos e fronteiras usados nos resultados.

## Testes e conferências

- `testes-antes-gerador-ausente.log`: cinco falhas porque o novo gerador
  ainda não existia. Isso é a fase inicial dos testes documentais, não
  reprodução de um defeito do sistema de banco de dados.
- `testes-depois-cinco.log`: cinco testes aprovados após criar o gerador.
- `regressao-precisao-antes.log`: teste adicional reproduziu a perda de
  `323072.5` para `323072` na serialização com precisão padrão de `:g`.
  O formato passou a preservar 12 dígitos significativos.
- `testes-finais.log`: seis testes aprovados, incluindo aquela regressão,
  as expressões com resultados literais e a recusa de sobrescrever saída.
- `validacao-sql.log`: 168 medianas e 84 deltas/percentuais conferidos por
  consultas SQL independentes do gerador; 297 pares com saída igual.
- `validacao.json`: 168 linhas de custo e 168 de buffer verificadas contra
  o bruto; 31 ocupações com seis valores e igualdade das políticas;
  reavaliação das 168 expressões dentro do arredondamento exportado;
  oito figuras, 25 referências internas e nove chaves bibliográficas
  resolvidas. A reavaliação dos modelos compartilha a expressão documental
  com o gerador e não é um oráculo independente dos algoritmos C++.
- `preservacao-reproducao.json`: motor, tag, evidências oficiais e rascunhos
  preservados. Outra geração em diretório novo produziu 29 arquivos de
  dados/tabelas idênticos byte a byte; PDFs podem variar em metadados.

`recordview-size.cpp` é uma sonda somente de tipo, compilada separadamente
com `g++ -std=c++20 -I PrototipoIA/Implementacao/src` e executada fora do
motor. `recordview-size.txt` registra 24 bytes no ambiente, usados na
capacidade do diretório BNL. Isso não é uma medição de desempenho.

## PDF e revisão

Prévia final em `relatorios/tecnico/previa-frente-b.pdf`: 34 páginas,
A4/uma coluna/11 pt, Latin Modern; oito figuras vetoriais com largura
nominal de 160 mm. Compilação sem referências/citações/caracteres ausentes
e sem avisos Overfull. Os logs e `pdfinfo.txt` estão neste diretório.
`driver-usado.tex` registra a configuração efetivamente compilada; seus
caminhos temporários são históricos. Reproduzir com o verificador indicado
no README de B, que cria novas cópias e um novo driver automaticamente.

A inspeção visual por IA cobriu todas as 35 páginas da prévia anterior;
após mover a discussão de ocupação antes das figuras, a versão final tem
34. Foram reinspecionadas as páginas 2 e 20–34; as páginas 1 e 3–19 são
byte a byte idênticas nas imagens renderizadas a 90 dpi. Não foram
observados cortes, sobreposições ou legendas faltantes. A revisão final
do PDF integrado e a aprovação humana permanecem pendentes.

`REVISAO.md` registra os achados da revisão independente e sua reconferência.
Comandos e integração estão em `docs/frente-b/README.md`. O uso da biblioteca
de skills foi reconhecido no texto/bibliografia, sem alegação de eficácia.


## Ferramenta de publicação

A revisão estática encontrou URL de push não conferida e reutilização de
PR não draft. `publicador-antes.log`: três falhas em cinco testes reproduzem
os dois problemas (incluindo múltiplos destinos). `publicador-depois.log`:
cinco OK após os ajustes. Destino único autorizado e PR draft são exigidos;
API e subprocessos são simulados nos testes. Não se alega publicação remota.
O lançador faz o preflight local antes de acessar o GitHub. A confirmação
real virá do `publicacao.json` produzido pelo terminal do usuário.
