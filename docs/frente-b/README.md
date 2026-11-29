# Entrega da Frente B — experimentação

Conteúdo experimental completo para integração ao relatório técnico, na
branch `docs/frente-b`. Programa avaliado:
`d95acc612b7885e6d35839f15c227c1cd527fca0`, tag
`entrega-programa-2026-11-27`. Não houve alteração do programa ou nova rodada
da bancada. As seis pessoas do grupo revisam o conjunto **depois** da
integração; esta entrega passou por verificação automatizada e revisão de IA.

## Material pronto

| Arquivo/origem | Conteúdo |
|---|---|
| `relatorios/tecnico/secoes/b-metodologia.tex` | Base, parâmetros, cobertura, fronteiras, coortes, convergência, oráculos e limites |
| `b-modelos.tex`, no mesmo diretório | Equações efetivas de BNL, Sort-Merge, Partition-Hash e seleções; hipóteses e parâmetros |
| `b-resultados.tex` | Comparações, interpretação dos desvios e ocupação antes/depois |
| `b-conclusoes.tex` | Recomendações condicionadas às configurações medidas |
| `b-apendice.tex` | Todas as 168 combinações, indicadores de buffer, 31 ocupações e sete casos sem convergência temporal |
| `analise/entrega-2026-11-27/final-b/` | Oito figuras PDF/SVG/PNG, dados TSV, scripts GNUplot, tabelas e hashes |
| `relatorios/compartilhado/propostas-b.bib` | Nove referências propostas, para consolidação pelo integrador |
| `relatorios/tecnico/previa-frente-b.pdf` | Prévia compilada dos fragmentos B; não é o relatório técnico completo |
| `evidencias/FRENTE-B/2026-11-28/` | Testes antes/depois, validação numérica, compilação e revisões |

O texto explica os resultados; o apêndice mantém a cobertura completa.
Os CSVs brutos e a análise preliminar em `gerado/` permanecem preservados.
Consulte [RASTREABILIDADE.csv](RASTREABILIDADE.csv) para localizar fontes
canônicas, trechos do código e procedimentos associados às afirmações.

## Reprodução sem executar o motor

Na raiz deste checkout, usar Python 3.11+, GNUplot 6 com pdfcairo/SVG,
Latin Modern e Poppler (`pdfinfo`, `pdftoppm`). A compilação usa LuaLaTeX,
latexmk e Biber, com KOMA-Script e os pacotes enumerados no verificador.
As ferramentas estavam disponíveis no ambiente desta entrega; não se usa
rede para gerar os artefatos a partir dos arquivos preservados.

```bash
python3 -B scripts/testar_frente_b.py
python3 -B scripts/testar_publicacao_frente_b.py
python3 -B scripts/verificar_analise.py analise/entrega-2026-11-27/gerado

# mktemp cria a pasta de trabalho; os dois destinos abaixo ainda não existem.
trabalho_b=$(mktemp -d /tmp/cbd-frente-b-reproducao-XXXXXX)
python3 -B scripts/preparar_frente_b.py --saida "$trabalho_b/artefatos"
python3 -B scripts/verificar_frente_b.py \
  --artefatos "$trabalho_b/artefatos" --saida "$trabalho_b/validacao"
```

Para conferir os artefatos versionados, omitir `--artefatos`. Para conferir
somente números, hashes e referências sem compilar, usar `--sem-pdf`.
Não usar Python com `-O`: as verificações empregam asserções. Os scripts
recusam diretórios de saída existentes. Não apagar dados oficiais ou
rascunhos para repetir a geração. Metadados de criação de PDFs/SVGs podem
variar; a reprodução exige igualdade dos dados e cálculos, não dos bytes
de documentos que contenham datas ou identificadores de renderização.

O gate confere aritmética contra CSVs brutos, reavalia 168 expressões e
confere hashes dos derivados. A verificação SQL anterior é independente do
gerador de agregados. As seis provas aritméticas dos modelos são testes
dos scripts documentais, **não** novos testes de correção dos algoritmos C++.
Reexpressar o estimador verifica sua documentação; não prova sua capacidade
preditiva nem constitui um oráculo independente da implementação.

## Integração com A — DOC-01/DOC-I1

O estilo, o `main.tex` técnico e o Makefile comuns não foram criados ou
alterados por B. O integrador deve assumir essas tarefas no Project e:

1. Compilar a partir de `relatorios/`, para resolver os caminhos dos inputs.
2. Incluir os quatro capítulos `b-metodologia`, `b-modelos`, `b-resultados`
   e `b-conclusoes` após a descrição arquitetural pertinente.
3. Incluir `b-apendice` na parte de apêndices, após `\appendix`.
4. Configurar `\graphicspath{{../analise/entrega-2026-11-27/final-b/figuras/}}`.
   Os inputs de tabelas já usam caminhos relativos a `relatorios/`.
5. Consolidar `propostas-b.bib` na bibliografia comum, mantendo as chaves
   `b:*` dos labels e `b-...` das citações, ou alterar seus consumidores
   conjuntamente. Não repetir entradas bibliográficas de A/C.
6. Disponibilizar `amsmath`, `booktabs`, `longtable`, `tabularx`, `graphicx`,
   `siunitx`, `xurl`, `csquotes`, `biblatex`/Biber e `hyperref`. Configurar
   vírgula decimal e espaço fino de milhar em `siunitx`; a prévia oferece
   uma configuração funcional, não um segundo estilo a manter.
7. Conferir novamente todas as páginas, referências e legendas no PDF
   integrado. A numeração da prévia é local e mudará automaticamente.

Âncoras a sincronizar com A: M inclui índices na reserva da operação; não é
RSS. Custos são transferências arquivo↔buffer. Dados b e cópias densas d são
distintos. Ocupação de B+ primária soma arquivos de folhas e de nós. O sink
integral conta/calcula checksum, sem materializar a relação resultante.

## Encontro com C e limites de conclusão

C pode usar a distinção entre índice disponível e caminho executado, o
modelo Hash de árvore completa versus reparticionamento adaptativo, e a
compensação entre leituras de índice/dados na faixa CR como casos técnicos.
As interpretações são retrospectivas, não hipóteses pré-registradas. A
análise não atribui autoria histórica, não inventa prompts e não demonstra
correção universal. Os resultados atuais não são medidas antes/depois de
uma mudança nem desempenho de manutenção.

A skill `scientific-writing` solicitou reconhecimento da biblioteca de
skills: a referência verificada Kassis et al. (2026), arXiv:2609.00065,
está na nota de ferramentas e em `propostas-b.bib`. Isso não alega eficácia
experimental da ferramenta no projeto. Referências externas foram usadas
seletivamente; não se reivindica conformidade com TPC-H/ISO/SIGMOD.

## Estado de coordenação

Publicação confirmada pelo usuário no SHA `83cfb5b46e30483260936647cc6677ca53565449`,
[PR #39](https://github.com/Feharia/Grupo-2---Avaliacao-2---SBD---UFRJ/pull/39)
contra `docs/coordenacao-relatorios`. DOC-B1/#28, B2/#29 e B3/#30 estão
em Done no Project #2. O comprovante real foi preservado em
`evidencias/FRENTE-B/2026-11-28/publicacao/`. O usuário confirmou também
os seis checks aprovados do PR #39: normal, sanitizers e gate em push e
pull_request (runs 46212439938 e 46212447062).
A integração A+B e a revisão humana continuam em DOC-I1/R1.
Não é necessário aguardar nova redação de B para iniciar essa integração.


## Publicação pelo terminal do usuário

O lançador `/tmp/publicar-frente-b.sh` aponta para este checkout e para o
commit preparado. Executá-lo envia somente `docs/frente-b`, sem force ou
followTags, abre/reutiliza um PR **draft** contra `docs/coordenacao-relatorios`
e registra a entrega nas issues #28–30 e seus itens existentes do Project.
Não modifica corpos de issues, não as fecha, não integra main e não aguarda
CI. Os status Done significam produção B pronta; integração/revisão humana
são tarefas separadas. CI remoto foi confirmado posteriormente pelo usuário,
com evidência preservada no diretório de publicação.

O publicador exige HEAD esperado/árvore limpa, tag correta e um único destino
de push autorizado. É retomável: comentário existente com mesmo ID/commit
não é duplicado. Cada execução salva evidências em uma pasta nova de `/tmp`.
Se o PR já tiver sido promovido para pronto, interrompe para preservar esse
estado. Os cinco testes da ferramenta simulam API/comandos; o usuário deve
confirmar `publicacao.json` para afirmar que a publicação real terminou.
