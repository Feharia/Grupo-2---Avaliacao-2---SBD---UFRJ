# Contrato documental comum

## Requisitos, fatos e preservação

O enunciado revisado é a autoridade de requisitos. A data impressa está
incorreta; valem as datas confirmadas no README. Código congelado, dados e
logs determinam os fatos. Literatura fundamenta métodos; skills ajudam a
executá-los. Não alegar conformidade formal ISO/TPC ou certificação de artefatos.

Ler integralmente o PDF já versionado em
`PrototipoIA/Avaliacao_2_v2_Indexacao_e_Processamento_de_Consultas.pdf`, com
atenção a §§5–7. O relatório técnico justifica todas as opções adotadas,
apresenta custos estimados/medidos, tabelas/gráficos e recomendações. O de IA
inclui prompts/código bruto disponíveis, crítica, testes inclusive estresse,
refatorações e antes/depois. POST_MORTEM.md é obrigatório. PDFs precisam
identificar todos os integrantes/DREs; slides e procedimentos de postagem
são exigências distintas. Não transferir conteúdo obrigatório para links.

Não alterar `PrototipoIA/Implementacao/`, tag ou dados brutos. Problemas que
exijam correção ou novo experimento são registrados separadamente para o
usuário. Não usar o backlog antigo como diagnóstico atual. Não inventar
resultados, decisões, autoria, prompts ou primeira versão bruta não preservada.
Distinguir justificativas reconstruídas e análises retrospectivas.

## Fontes canônicas e resultados já disponíveis

- `docs/ENTREGA_PROGRAMA.md` e `evidencias/CONGELAMENTO/README.md`.
- Rodada oficial: `evidencias/CONGELAMENTO/2026-11-27-entrega/`, incluindo
  `aceitacao.json`, `full/`, entradas, scripts/logs e `ENTREGA.sha256`.
- 697 medições, 168 combinações, 132 registros N/A; matriz obrigatória
  validada e comparação SQLite sem divergências de contagem/checksum.
- Todas as combinações medidas convergiram em I/O; sete não convergiram em
  tempo. Contagens são transferências arquivo↔buffer, não I/O físico do SSD.
- Revisão anterior registrou 114 testes C++ e 69 Python; CI normal e ASan/UBSan
  aprovado. Isso não é execução nova nem prova universal. LSan não validado.
- `analise/entrega-2026-11-27/` e scripts analisar/verificar são rascunhos
  preservados, não figuras ou texto automaticamente finais. O README explica
  proveniência, pareamento e limitações; consultar antes de reutilizar números.

## Interfaces entre frentes e propriedade dos arquivos

| Frente | Produção principal e arquivos sob sua responsabilidade |
|---|---|
| A | Arquitetura, esquema, decisões e síntese funcional dos testes; `relatorios/tecnico/secoes/a-*.tex`, diagramas `relatorios/tecnico/figuras/a-*` |
| B | Método, modelos, resultados e recomendações; `relatorios/tecnico/secoes/b-*.tex`, análise/scripts experimentais e figuras em sua origem canônica |
| C | Relatório de IA completo; `relatorios/ia/main.tex`, `relatorios/ia/secoes/`, figuras próprias e casos históricos |
| Comum/integração | `relatorios/compartilhado/`, Makefile, exemplo, `relatorios/tecnico/main.tex`, bibliografia final, slides e índices; assumir DOC-01/I1 antes de editar |

O agente de A é o candidato natural para assumir a infraestrutura e a
integração técnica, mas precisa registrar isso nas respectivas issues.
Nenhuma outra IA deve editar os mesmos arquivos comuns simultaneamente.
Capítulos podem ser produzidos antes da infraestrutura, usando `\chapter`,
`\section`, `\label`, `\ref` e `\cite`; não duplicar preâmbulos locais.
Cada frente pode propor referências em seu próprio arquivo
`relatorios/compartilhado/propostas-{a,b,c}.bib`; o integrador consolida
`referencias.bib`, verifica duplicatas e mantém citações resolvidas.

Prefixos de labels: `a:`, `b:` e `c:`. Figuras/tabelas/equações usam referências
automáticas; citações são numéricas. Unidades, termos e parâmetros devem
coincidir com o código e CSVs. Uma informação tem um local principal.
A/B sincronizam M, caches, acessos, estatísticas, custos e contadores; A/C
sincronizam testes atuais e históricos; B/C sincronizam efeitos observados.
Não confundir teste funcional com experimento de desempenho.

## Padrão editorial e verificação

Proposta corrente: LaTeX `scrreprt` + pequeno `cbd-report.sty`, A4, uma coluna,
11 pt, margens ~25 mm, Latin Modern, LuaLaTeX/latexmk/biblatex-Biber.
O ambiente original possui as ferramentas, mas essa combinação ainda não foi
compilada. Quem prepara o estilo verifica a disponibilidade em sua máquina.
Usar booktabs, tabelas multipágina quando necessário e figuras vetoriais.
Não criar classe própria, migrar tudo para template de revista ou perseguir
metas de páginas. Texto, código e figuras precisam ser legíveis no tamanho final.

O piloto comum não deve ultrapassar 60 minutos nem bloquear conteúdo por
novas skills. Compilar, conferir números/fontes/links e inspecionar render
completo antes da revisão humana. Trabalho completo significa material
integrado e verificável, com limitações reais explícitas e sem conteúdo
essencial por redigir. Alterações remotas são em branches documentais;
merge na main e envio ao AVA dependem de instrução do usuário.

POST_MORTEM é compartilhado: publicar acréscimos na própria branch e integrar
por append, preservando registros existentes e evitando edições concorrentes.
