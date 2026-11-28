# Estratégia documental do CBD — proposta para avaliação

**Estado:** proposta, ainda não aprovada. **Data:** 28/11/2026.
**Entrega confirmada pelo usuário:** 29/11/2026. **Apresentação:** 09/12/2026.
**Equipe:** seis integrantes, com este trabalho como prioridade até a entrega.
**Esclarecimento do usuário:** o Codex produz e integra os materiais; os seis
integrantes dividem a revisão final de documentos completos, não sua produção.
**Paralelização entre IAs:** o usuário informou que outras IAs poderão assumir
caminhos distintos. Este agente escolheu a **Frente B — Experimentação**;
ver seção I. A produção completa descrita neste plano é o resultado conjunto,
não uma atribuição exclusiva de todas as frentes a este agente.

Para retomar após compactação, ler primeiro [RETOMADA.md](RETOMADA.md).

Esta proposta interrompe a produção definitiva. Não cria skills, não instala
ferramentas, não refaz experimentos e não modifica o programa. O material
anterior de análise e gráficos continua preservado como rascunho, sujeito
à revisão dos critérios abaixo.

## Decisões propostas para aprovar primeiro

1. Dois relatórios principais em LaTeX, A4 e uma coluna, com padrão editorial
   comum; slides e POST_MORTEM.md cumprem funções distintas. Não usar metas
   de páginas nem adotar automaticamente a classe PVLDB.
2. Arquitetura descrita por vistas selecionadas do sistema implementado;
   método, testes e resultados ligados a evidências existentes. Não criar
   um documento independente para cada template consultado.
3. Um mapa compartilhado de requisitos, decisões, afirmações e evidências,
   com fontes bibliográficas verificadas. A revisão humana ocorre por
   conteúdo e responsabilidade, não apenas ao fim da diagramação.
4. Skills externas usadas em escopos definidos. Começar, se aprovado,
   com um adaptador experimental e um revisor documental do projeto;
   avaliar a necessidade das demais durante um piloto curto.
5. Antes do texto completo, validar internamente roteiro e uma pequena
   amostra com texto técnico, figura, tabela, equação e referência. O grupo
   recebe os documentos completos para revisão final, sem precisar aprovar
   amostras ou produzir capítulos durante a execução.

## A. Inventário e avaliação do estado atual

### Código, resultados e documentos do projeto

| Elemento | Estado e uso nesta fase |
|---|---|
| Programa congelado | Tag `entrega-programa-2026-11-27`, SHA `d95acc612b7885e6d35839f15c227c1cd527fca0`. É a autoridade sobre o comportamento implementado. |
| Registros integrados | Main remota recebida em `ef8a4e7` após PR #22; documentação/evidências publicadas sem mudança da implementação. |
| Rodada oficial | 697 medições, 168 combinações; SQLite e matriz obrigatória aprovados. Manifesto, parâmetros, estatísticas, ocupação, caminhos e entradas preservados em `evidencias/CONGELAMENTO/2026-11-27-entrega/`. |
| Tabelas e estimativas | 16 tabelas oficiais; todas as medições válidas têm estimativa. É preciso explicar fórmulas, parâmetros e desvios, não recalcular tudo por padrão. |
| Testes | Suítes, logs, regressões antes/depois e estresse preservados; revisão local registrou 114 C++ e 69 Python, além dos checks normais e ASan/UBSan do CI. Não equivalem a prova universal de correção. |
| Origem e evolução da IA | PROMPTS.md, primeiro snapshot versionado `b61b87b`, diffs e POST_MORTEM.md. O primeiro snapshot já contém autocorreções da IA; não representa necessariamente sua primeira saída literal. |
| Arquitetura/decisões | Handoff histórico, catálogo de decisões, headers, fontes e diagrama v6. A descrição final depende da confrontação com a tag; nenhuma aprovação histórica será inventada. |
| Rascunho de análise | Branch local `analise/resultados-entrega`: texto, 12 figuras em PDF/SVG/PNG, dados derivados, gerador e validação. Preservar como insumo; não promover automaticamente a texto/figuras finais. |
| PDFs finais e slides | Não encontrados versionados nos checkouts inspecionados. O grupo deve confirmar materiais existentes fora do Git antes de duplicar trabalho. |

### Materiais disponibilizados

O ZIP de referências e sua extração conferem entre si. Os 52 arquivos do
manifesto `SHA256SUMS` passaram na verificação. Essa checagem comprova
integridade em relação ao pacote, não autoridade científica ou licença.
Há dois PDFs avulsos e `skill_creation_prompts.md`, além do pacote extraído.

- **Views and Beyond:** o PDF de 93 páginas identifica a 2ª edição, mas é
  parcial: elementos iniciais, prólogo e índice remissivo. Os capítulos 9/10
  aparecem no sumário, mas seus textos não estão nessa cópia. A consulta
  efetiva não será descrita como leitura do livro integral.
- **29119-3:** o PDF avulso tem 274 páginas e é uma edição redline da norma
  de 2021. A apresentação inclui versão-base e marcações comparativas;
  texto extraído pode misturar conteúdo suprimido e vigente. Conferir a
  parte-base e o localizador antes de citar requisitos. Não alegar
  conformidade formal.
- **42010, template SEI, Hellerstein e Graefe:** o pacote oferece referências
  ou links, não cópias integrais locais desses materiais. O catálogo ISO
  retornou 403 na consulta; as tentativas de abrir os PDFs de Hellerstein
  e Graefe não forneceram seus textos. Nenhum capítulo inacessível será
  citado como se tivesse sido consultado.
- **Gopen/Swan, guia PVLDB, template SEI e SIGMOD ARI:** páginas/fontes
  primárias acessíveis foram consultadas por web. O texto SQLite File
  Format foi consultado no site oficial; não há cópia local no pacote.
- **Skills:** as oito selecionadas estão no checkout principal, em
  `Grupo-2---Avaliacao-2---SBD---UFRJ/.agents/skills/`; não no diretório
  global inicialmente pesquisado. A instalação e skills-lock.json ainda
  têm alterações locais. São objetos de avaliação, não instruções para
  produzir relatórios nesta etapa.

**Divergência operacional importante:** o checkout em que as skills estão
instaladas mantém HEAD antigo `4091762`. Documentar a partir desse HEAD
produziria descrições erradas. Usar sempre o checkout limpo da tag ou
`git show entrega-programa-2026-11-27:caminho`, mesmo quando a skill for
carregada daquele diretório. Para o histórico e resultados, usar também
os registros integrados da main; código e documentação têm revisões distintas.

### Ajuste da hierarquia

Separar duas perguntas: o enunciado determina **o que deve ser entregue**;
código, testes e experimentos determinam **o que podemos afirmar que existe
ou foi observado**. Uma divergência entre eles é registrada, não resolvida
alterando silenciosamente um dos lados. Decisões aprovadas valem dentro do
escopo do enunciado. Clareza é critério transversal de apresentação, não
uma autoridade para mudar um fato técnico. Normas/literatura orientam método
e interpretação; skills operacionalizam os critérios aprovados.

## B. Matriz de utilização das referências

P0 = indispensável ao requisito ou à integridade; P1 = apoio seletivo com
benefício direto; P2 = consulta complementar. A prioridade é de uso, não um
ranking universal de autoridade. As seções indicadas para acesso pendente
são destinos de consulta, não leituras já realizadas.

| Referência / disponibilidade | Finalidade e produto | Recorte a usar | O que não aplicar | Prioridade |
|---|---|---|---|---|
| Enunciado v2, PDF do projeto | Todos os produtos e critérios de aceite | §§1–6 para sistema/método; §§7.1–7.3 para IA, produtos e postagem | Data incorreta do PDF; transformar recomendações em novos requisitos sem justificativa | P0 |
| [Gopen/Swan, artigo do autor](https://georgegopen.com/wp-content/uploads/2026/04/the-science-of-scientific-writing-1.pdf) | Redação dos dois relatórios e revisão | Expectativas do leitor, tópico, contexto conhecido/novo e posição de ênfase | Fórmula rígida de frases ou simplificação que perca precisão | P1 |
| MIT EECS, Paper: Results, local | Resultados, discussão, legendas e slides | Organização por achado; figura e legenda que sustentem uma afirmação; separar evidência e especulação | Transcrever números de todas as tabelas ou inventar hipóteses anteriores à coleta | P1 |
| Google Technical Writing One, local | Terminologia e texto técnico | Público, escopo, voz, frases, parágrafos, listas e tabelas | Migrar tudo para estilo de tutorial genérico | P1 |
| Google Technical Writing Two, local | Revisão e documentos longos | Autoedição em passadas, navegação, ilustrações e limites da revisão por IA | Usar IA como verificadora final de fatos/autoria | P1 |
| [PVLDB/ACM, guia online](https://www.vldb.org/2026/formatting-guidelines.html) e template por link | Convenções de apresentação | Numeração, referência cruzada, equações, algoritmos, bibliografia e disponibilização de artefatos | Classe de submissão, duas colunas, copyright editorial, metadados de conferência ou limites de páginas | P2 |
| ISO/IEC/IEEE 42010:2022, catálogo/índice; integral indisponível | Vocabulário arquitetural | Interesses, leitores, vistas e pontos de vista, apenas no alcance efetivamente verificado | Alegar conformidade; extrair definições de 2022 de um livro anterior como se fossem idênticas | P1 |
| Views and Beyond 2ª ed., PDF parcial | Método de descrição arquitetural | Prólogo P.2–P.5: propósito, categorias de vistas e regras de boa documentação; capítulos de escolha/empacotamento só após acesso | Dizer que capítulos 9/10 foram lidos; produzir todas as vistas possíveis | P1 |
| [SEI, Views and Beyond Documentation Template](https://www.sei.cmu.edu/library/views-and-beyond-documentation-template/), link oficial | Organização das vistas no relatório técnico | Roteiro do leitor, vista, catálogo de elementos/relações, contexto, interfaces e justificativa, após consulta ao template | Preencher integralmente um SAD empresarial ou criar documento autônomo obrigatório | P1 |
| arc42 9.1.2-EN, local | Verificação complementar da arquitetura | Contexto, blocos, execução e decisões; checar lacunas | Duplicar a organização Views and Beyond ou criar todas as seções arc42 | P2 |
| Hellerstein/Stonebraker/Hamilton, link; texto não recuperado nesta leitura | Precisão conceitual do relatório técnico | Consulta seletiva proposta: §1.1, §§4.4–4.5 e §§5.1–5.3, confrontadas com a implementação | Descrever SQL parser, otimizador, transações e concorrência como recursos nossos | P1 |
| SQLite Architecture, local | Exemplo de descrição de responsabilidades | Relação entre módulos, responsabilidades e percurso da operação | Copiar a decomposição SQLite para o nosso sistema | P1 |
| [SQLite Database File Format](https://www.sqlite.org/fileformat.html), online consultado | Exemplo de precisão na descrição física | Tabelas de campo, offset, tamanho, significado e invariantes | Atribuir formatos, byte order, WAL ou journaling SQLite ao protótipo | P1 |
| PostgreSQL 18 Internals, recortes locais | Exemplo complementar de documentação | Visão geral, percurso da consulta e armazenamento físico | Importar arquitetura multiprocesso, MVCC ou parâmetros do PostgreSQL | P2 |
| ISO/IEC/IEEE 29119-3:2021, redline local | Documentação proporcional dos testes | Elementos comuns (§5), plano/conclusão (§7), casos/procedimentos/logs/resultados (§8), conferindo texto-base | Conformidade formal, recriação fictícia de planejamento anterior ou todos os formulários normativos | P1 |
| NASA SWE-065, local | Separar intenção, procedimento e resultado | Distinção plano/procedimento/relato e rastreabilidade | Processos de certificação espacial, hazards ou aprovações que não existiram | P1 |
| NASA SWE-104, local | Escopo e estratégia dos testes | Objetivo, nível, ambiente, oráculo e aceite | Criar novo projeto de testes completo porque o template oferece campos | P1 |
| NASA Software Test Report, local | Registro factual das execuções | Identificador, configuração efetiva, resultado, desvios, anomalias e logs | Confundir teste presente no fonte com execução comprovada no SHA citado | P1 |
| SQLite How SQLite Is Tested, local | Exemplos para classificar evidência | Fronteiras, estresse, comparação entre motores e testes de falha pertinentes | Alegar a cobertura/robustez do SQLite ou implementar suas campanhas completas | P2 |
| TPC-H 3.0.1, local | Transparência do protocolo e artefatos | §§8.1–8.3, disclosure de parâmetros/scripts; Apêndice E como exemplo, se útil | Workload TPC-H, QphH, preço/desempenho, auditoria formal ou rotulagem TPC-compliant | P1 |
| Raasveldt et al., Fair Benchmarking, local | Integridade das comparações | §3 e checklist: equivalência, configuração, compilação, cache, preparação e efeito da apresentação | Reproduzir os mock benchmarks ou alterar o programa só para seguir o artigo | P0 |
| [SIGMOD ARI 2026](https://reproducibility.sigmod.org/2026/), online consultado | Revisão da reprodutibilidade | Disponibilidade, funcionamento e reprodução das afirmações centrais | Alegar selos, certificação ou submissão ao processo ARI | P1 |
| NIST/SEMATECH, recortes locais | Resumos, unidades de repetição e limites | Localização/dispersão; comparar pareado quando cabe; distinguir fatores fixados e variados | t-test/ANOVA/poder por padrão; tratar repetições do mesmo caso como novas bases independentes | P1 |
| Graefe/Linville/Shapiro, Sort vs. Hash, link não recuperado | Discussão técnica do resultado | Consultar §§III–IV antes de citar: tamanhos, ordem disponível, memória e materialização | Usar números do Volcano como resultados nossos ou inferir ótimo global | P1 |
| Shapiro 1986, local | Hipóteses de custo das junções | Modelos de memória/E/S e condições das famílias sort/hash, selecionando variantes realmente implementadas | Afirmar implementação de hybrid hash, memória virtual ou filtros descritos no artigo | P1 |

### Consulta seletiva e bibliografia

Cada tarefa recebe um pacote curto: seção do enunciado, artefatos primários,
recortes pertinentes e uma ficha de fonte com autor/título/edição,
localizador (seção/página impressa e PDF quando diferirem), acesso e estado
integral/parcial/pendente. O arquivo de bibliografia é compartilhado. Uma
referência entra na bibliografia final quando efetivamente usada e conferida,
não por estar nesta matriz. Normas e PDFs licenciados são materiais de
consulta; não precisam ser republicados no repositório público.

## C. Estratégia de utilização das skills

Foram lidos os SKILL.md locais; não foram executados seus pipelines,
instalados pacotes ou feitos benchmarks de eficácia/consumo. A origem e
os commits declarados em skills-lock.json são registros de instalação,
não validação remota independente de toda a distribuição.

| Skill | Papel proposto | Limites/adaptação necessária |
|---|---|---|
| scientific-writing | Apoio à estrutura, fidelidade e revisão da prosa, depois das decisões de conteúdo | Tem foco forte em periódicos/biomedicina e registros por afirmação: não importar ICMJE/CRediT, CONSORT, ética clínica, autoria de periódico ou submissão científica para a disciplina. Nenhuma declaração/DOI será preenchida por suposição. |
| scientific-visualization | Critérios de codificação visual, unidades, escalas, variabilidade, acessibilidade e tamanho final | A ferramenta atual é GNUplot. Não trocar por Matplotlib/Plotly nem instalar suas dependências só porque são exemplos da skill. Aplicar os critérios independentes da biblioteca e conferir a saída real. |
| experimental-design | Referência para diagnosticar o desenho já executado; opcional em experimento adicional autorizado | A skill se destina a decisões antes da coleta. Não chamar a rodada existente de randomizada, pré-registrada ou fatorial por reconstrução posterior. Não disparar DOE/power como tarefa automática. |
| statistical-analysis | Verificação pontual da unidade, pareamento, agregação, dispersão e interpretação | Escopo principal é inferencial e requer stack próprio. Aqui usar descrição e diferenças pareadas já justificadas. Não criar p-values/intervalos/poder sem pergunta e desenho que os sustentem. |
| uml-and-software-architecture-visualization | Selecionar e revisar notação estática/de execução | Referências a node-link-and-diagram-layout e bibliotecas de fundamentos não estão nessa instalação. Não criar dashboards, exploradores ou stack web; as vistas estáticas bastam. Relações inferidas devem ser marcadas. |
| pdf | Renderização e revisão visual dos PDFs finais | Seu padrão ReportLab e output/pdf não sobrepõe a escolha LaTeX e a organização aprovada do projeto. Aproveitar Poppler/inspeção, verificando acentos, fórmulas, fontes e recortes no resultado. |
| skill-creator | Criar apenas os adaptadores aprovados e de uso repetido | Existem cópias global e local com instruções diferentes. Escolher uma versão explicitamente, registrar hash e validar estrutura/comportamento sem misturar os dois roteiros. Não criar as cinco skills nesta etapa. |
| evaluate-skill | Triagem estrutural opcional dos adaptadores | O comando plugin-eval não foi encontrado no PATH e há referências auxiliares ausentes. A avaliação atual é manual; não houve pontuação ou benchmark. Não instalar o plugin nem criar campanha .plugin-eval automaticamente. |

### Conflitos concretos e resolução

- **Registro científico completo versus proporcionalidade:** scientific-writing
  pede registros detalhados e verificação humana das afirmações. Preservar
  a responsabilização, mas usar uma matriz compartilhada por afirmação
  material/figura/fórmula/decisão. Não adotar vários cadastros paralelos de
  autoria clínica, protocolo ou periódico. O adaptador local deve explicitar
  esse escopo; a habilidade genérica não será ativada integralmente por rotina.
- **LaTeX versus ReportLab; GNUplot versus stacks de plotting:** as preferências
  técnicas das skills não constituem requisitos. Manter ferramentas capazes
  já disponíveis e trocar apenas se houver benefício concreto aprovado.
- **Projeto anterior à coleta versus análise retrospectiva:** descrever o que
  de fato foi feito, inclusive parada adaptativa e reanálise pareada posterior.
  Esta estratégia não será apresentada como protocolo aprovado antes dos dados.
- **Autocitação das scientific skills:** há instrução de citar uma publicação
  própria se houver contribuição material. Verificar existência/metadados e
  pertinência antes de qualquer inclusão; registrar a versão da skill usada.
  Não inserir automaticamente referência não conferida nem usar uma revisão
  mais recente para descrever a ferramenta executada anteriormente.
- **Dependências ausentes e gatilhos amplos:** não carregar integrações web,
  estatística bayesiana ou skills auxiliares ausentes por mera menção a
  “comparar” ou “arquitetura”. Delimitar uma responsável por tarefa e uma
  revisão com objetivo distinto. Correção factual precede revisão editorial.

### Skills especializadas previstas

A separação em cinco responsabilidades é útil; cinco instalações novas
não são pré-requisito para trabalhar. Minha recomendação inicial é:

| Responsabilidade | Implementação mínima proposta |
|---|---|
| dbms-experimental-evaluation | Primeiro adaptador: CSVs/manifesto reais, unidades, fases, pareamento, limites, parâmetros teóricos e vínculo de figuras; não autoriza novo benchmark. |
| technical-documentation-review | Segundo adaptador: conferência independente entre enunciado, texto, dados, código, fontes e render; não reescreve números para resolver inconsistências. |
| dbms-architecture-documentation | Perfil/template seletivo de vistas e decisões. Promover a skill separada se o piloto mostrar repetição ou desvio que o template não resolve. |
| software-test-documentation | Perfil de catálogo: objetivo, caso, oráculo, revisão, comando, resultado, alcance e log; mantém a evidência canônica dos testes. |
| ai-development-postmortem | Perfil de caso ligado ao catálogo de testes: prompt/ausência, versão inicial preservada, intervenção comprovada, diff, antes/depois e lição. Pode compartilhar o suporte dos testes sem fundir fatos de execução com autoria. |

A criação dos dois adaptadores integra a proposta de aprovação, não está
executada. Se a estratégia for aprovada como está, prepará-los junto do
roteiro e da amostra, dentro do limite de tempo abaixo. Os outros três
perfis permanecem templates até que haja benefício demonstrável em
separá-los como skills. Avaliar com exemplos pequenos:
contador de requisições rotulado como leitura; lote versus consulta;
aprovação estrutural com erro relacional; requisito antigo ausente no código;
prompt faltante; ganho sem baseline pareada; figura ilegível em A4.
Critério é detectar o problema e preservar o que está correto, sem fabricar
fatos ou expandir o escopo. Um linter estrutural não comprova essa competência.

## D. Arquitetura documental

### Relatório técnico

Proposta de encadeamento, sem obrigar uma seção por camada de código:

1. Objetivo, escopo e requisitos da avaliação, identificando a versão aceita.
2. Base de dados, esquema físico, carga e configurações efetivas.
3. Arquitetura implementada, contratos e decisões justificadas.
4. Metodologia: métrica/fronteiras, oráculo, execução, repetições e validade.
5. Resultados por pergunta: junções ao centro, seleções e políticas; custo
   estimado/medido apresentado com hipóteses e explicação dos maiores desvios.
6. Recomendações condicionadas à carga, limitações e conclusão.
7. Referências e apêndices seletivos com detalhes necessários à consulta.

Todos os tipos de escolha pedidos em §7.2.2a precisam estar justificados
no relatório; um link para o catálogo não substitui a justificativa.
O catálogo detalha variantes, localizadores e alternativas sem repetir o
mesmo texto. Evitar um capítulo de conceitos genéricos de SGBDs.

### Vistas arquiteturais suficientes para este sistema

- **Contexto e responsabilidades:** bancada, quatro camadas, tipos comuns,
  arquivos/SO e SQLite como oráculo externo. Não há parser SQL/otimizador.
- **Vista estática de módulos e contratos:** diagrama v6 como ponto de partida,
  dependências permitidas e serviços; explicitar quem chama quem e com que
  ownership/reserva. Não tratar caixas de arquivos C++ como processos.
- **Comportamento de execução:** uma seleção indexada e uma junção com trabalho
  externo, quando complementares. Mostrar pin/unpin, reserva M, temporários,
  resultado e pontos dos contadores. Não inventar concorrência/transações.
- **Modelo físico consultável:** esquema/chaves e layout de arquivo, página,
  registro e índices, com campos/tamanhos/offsets quando relevantes. O corpo
  explica as escolhas; tabelas detalhadas podem ir para apêndice.

Não criar vistas de implantação distribuída, catálogo de todas as classes
ou todos os diagramas UML. Cada vista declara pergunta/leitor, elementos,
relações, legenda, correspondência com o código e decisão que esclarece.

### Relatório de IA

1. Escopo e proveniência: ferramentas/modelos efetivamente registrados,
   prompts disponíveis e primeiro estado de código preservado.
2. Método de revisão: critérios do enunciado e escolha dos testes/oráculos.
3. Casos representativos: falha demonstrada → intervenção justificada →
   evidência antes/depois, incluindo fronteiras e estresse pertinentes.
4. Resultados e trade-offs: correção, memória, viabilidade e E/S; não dizer
   que toda correção reduz leituras/escritas.
5. Limitações de evidência, lições e responsabilidade humana comprovável.

O POST_MORTEM.md continua cronológico e obrigatório na raiz. O relatório
é a síntese crítica, não sua transcrição. Logs e prompts extensos ficam
como evidência primária, com trechos essenciais presentes no relatório.
Não atribuir ações humanas só pelo autor de um commit de squash.

### Complementos e locais canônicos

| Informação | Local principal proposto |
|---|---|
| Narrativa e justificativas obrigatórias | Relatório técnico e relatório de IA |
| Decisões e rastreabilidade detalhadas | Uma matriz compartilhada, com estados e localizadores; exportável como apêndice |
| Testes | Um catálogo compacto, ligado aos testes/logs existentes; síntese nos dois relatórios com funções distintas |
| Protocolo experimental | Seção de metodologia; comandos/manifestos existentes como evidência, sem novo FDR independente |
| Reprodutibilidade | Atualizar/reusar docs/ENTREGA_PROGRAMA.md e índice de evidências, sem criar outro manifesto equivalente |
| Definições dos CSVs | Glossário/dicionário curto junto aos scripts de análise, com referência no método |
| Arquitetura detalhada | Corpo e apêndices; fontes editáveis dos diagramas no repositório, sem outro SAD por obrigação |
| Dados, código, logs e prompts | Artefatos originais preservados, identificados por revisão e caminho |
| Navegação | Um índice da entrega com relatórios, tag de código e revisão dos registros |

IDs simples podem distinguir REQ, DEC, TEST, EXP e IA. Cada afirmação material
ou tabela aponta para uma evidência: revisão, arquivo/símbolo, comando e
saída, ou linhas do CSV e transformação. Números repetidos devem ter fonte
canônica única. A bibliografia não substitui a evidência do projeto e um
commit do projeto não substitui fonte teórica.

### Formato editorial proposto

Proposta refinada pelo complemento do usuário: classe `scrreprt`
(KOMA-Script) e um pequeno `cbd-report.sty` compartilhado, A4, uma coluna,
11 pt e margens próximas de 25 mm. A seção H concentra as decisões de
infraestrutura, separação de responsabilidades, compilação e amostra.
Essas são escolhas para avaliação, não exigências do enunciado. Código e
figuras precisam ser legíveis na página final; apêndices não substituem
conteúdo obrigatório no corpo. Não há meta de 30–45/15–20 páginas.

## E. Fluxo de produção e revisão humana final

### Sequência com pontos de revisão

1. **Aprovar esta estratégia:** fontes, estrutura, convenções,
   limites das skills e local de trabalho. Confirmar horário real do AVA.
2. **Preparar os suportes mínimos:** matriz de rastreabilidade, bibliografia,
   perfis e, se aprovados, dois adaptadores. Definir como as skills locais
   serão acessadas pelos outros worktrees sem trocar a revisão do código.
3. **Validar internamente roteiro e amostra diagramada:** o Codex confere
   conteúdo representativo com figura/tabela/equação/referência no tamanho
   final, sem exigir uma rodada intermediária de revisão dos integrantes.
4. **Produzir e integrar o conjunto completo:** o Codex redige os relatórios,
   prepara figuras, slides e complementos necessários, ligando-os à evidência.
5. **Conferir tecnicamente durante a produção:** contratos e decisões versus tag; fórmulas e
   parâmetros; testes, oráculos e histórico; resolver divergências antes
   de polir a redação.
6. **Revisar integridade experimental:** unidade, fase, coorte, comparabilidade,
   n, agregação, variabilidade, zeros/N/A, limitações e inferências.
7. **Revisar editorialmente e por relevância:** cada elemento precisa atender
   requisito, explicar, justificar, comprovar, permitir reprodução ou orientar
   a leitura. Remover repetição, não hipóteses necessárias.
8. **Entregar documentos completos para revisão final:** o Codex compila e
   inspeciona PDFs/slides, links, fontes, recortes e números antes de entregar
   o conjunto ao grupo. Os seis integrantes dividem a revisão descrita abaixo.
9. **Incorporar correções, aprovação do grupo e postagem:** o Codex trata os
   apontamentos; o grupo aprova dois relatórios, slides, repositório,
   nomes/DREs e folha individual. A IA não envia ao AVA por conta própria.

Aprovar a estratégia não equivale a aprovar os relatórios finais ou a
submissão. Não serão exigidas novas confirmações para cada edição rotineira
que esteja dentro do escopo de produção que vier a ser autorizado.

### Frentes propostas para a revisão final pelos seis integrantes

| Frente | O que conferir nos materiais completos | Sobreposição útil |
|---|---|---|
| R1 — integração/editorial | Completude, navegação, clareza, bibliografia, apresentação visual e checklist do AVA | R6 confere narrativa; R4 legibilidade das figuras |
| R2 — arquitetura/decisões | Vistas, esquema físico, contratos e justificativas versus código congelado | R5 confere invariantes e testes relacionados |
| R3 — método/modelos | Fronteiras de medição, parâmetros, fórmulas, repetições e ameaças à validade | R4 confere cálculos e coortes |
| R4 — resultados/figuras | Valores, unidades, análise, figuras e recomendações condicionais | R3 confere interpretação e comparabilidade |
| R5 — testes/evidências | Casos de correção, invariantes, estresse, oráculos e resultados comprovados | R2 confere cobertura e significado |
| R6 — IA/post-mortem | Prompts/bases disponíveis, diffs, papéis humanos, lições e antes/depois | R5 confere execução dos testes; R1 coerência da narrativa |

R1–R6 são frentes de revisão a distribuir, não nomes ou autoria presumidos.
Não se atribui aos integrantes redação, geração de figuras ou preparação do
LaTeX. O Codex entrega um conjunto completo e revisado internamente, com
PDFs, fontes e referências às evidências, para permitir revisão paralela.
Limitações reais ficam documentadas; trechos essenciais por redigir não
devem ser transferidos ao grupo como trabalho de revisão. O Codex incorpora
os apontamentos e reapresenta o conjunto corrigido para aprovação final.
Slides reaproveitam as conclusões aceitas e precisam estar entregáveis até
29/11. Ensaios e estudo podem continuar até a apresentação de 09/12.

### Destino do material provisório já produzido

Preservar a análise numérica, hashes e pareamento que se sustentam, após
conferência. Selecionar figuras pelo achado, não pelo fato de já existirem.
Rever os gráficos quanto a largura A4, fontes, legendas externas P/E/A–E,
cores redundantes e dispersão pertinente. Barras em log exigem reconsiderar
a codificação: quando o intervalo é pequeno, preferir escala linear;
para ordens de grandeza, pontos em escala log podem ser mais claros.
Não introduzir curva de escalabilidade a partir de uma única escala/M.

Uma figura final terá pergunta, população/casos, unidade/fase, estimador,
n e eventual intervalo descritivo nomeado, rótulos e legenda autossuficientes,
fontes/cálculo e exportação vetorial. Leituras/escritas não serão confundidas
com requisições, zeros não serão confundidos com N/A e não será acrescentado
IC95% por decoração. Comparações pareadas e lotes pontuais permanecem
explícitos; não comparar silenciosamente amostras de repetições diferentes.

## F. Critérios de aceitação

| Produto | Aceitação objetiva |
|---|---|
| Estratégia/roteiro | Requisitos mapeados, locais canônicos, responsáveis e estrutura aprovados; divergências importantes explícitas |
| Matriz e bibliografia | Toda exigência tem seção de destino; afirmações materiais têm fonte/localizador; citações conferidas; decisões observadas e justificativas reconstruídas distinguíveis |
| Relatório técnico | Todas as opções adotadas justificadas; descrição da tag sem recursos fictícios; método reproduzível; resultados e estimativas comparáveis; recomendações e limites cobrem o que foi testado |
| Relatório de IA | Prompts/bases disponíveis identificados; casos de revisão com intervenções e testes antes/depois comprováveis; estresse documentado; ausências e autoria não inventadas; síntese crítica além do log |
| Catálogo de testes | Identificador, objetivo/requisito, dados, oráculo, revisão, comando, resultado e evidência; executado/inconclusivo/proposto distinguíveis; nenhum teste atual usado como prova de execução antiga sem log |
| Figuras/tabelas | Rastreáveis; unidades/fases/coortes e n corretos; N/A explícito; escalas honestas; leitura no tamanho final; nenhuma cor como único código; valores iguais aos dados/transformações |
| Reprodutibilidade | Tag, inputs, ambiente, parâmetros e comandos localizáveis; geração de tabela/figura principal reproduzida em diretório novo e comparada numericamente; resultado bruto preservado |
| PDF | Compila sem referências/citações pendentes; sem trechos vazios ou placeholders finais; texto pesquisável, fontes adequadas, nenhuma figura/equação cortada; inspeção visual do render completo |
| Slides | Afirmações compatíveis com relatórios; figuras legíveis em projeção; decisões/resultados/casos de IA explicáveis pelo grupo; sem fatos novos não verificados |
| Postagem | PDFs com nomes/DREs completos; responsável pela postagem conjunta e folhas individuais definidos; slides e repositório corretos; confirmação humana do envio |

Critérios verificam os produtos, não a quantidade de páginas nem uma
pontuação de skill. O escopo da revisão tem limites: não declarar prova
universal de correção, conformidade ISO, auditoria TPC ou selo SIGMOD.

## G. Viabilidade até a entrega

**Caminho crítico:** acordar estrutura/amostra → fechar afirmações e
referências principais → integrar texto/figuras → revisão técnica e visual
→ aprovação e postagem. A criação de um ecossistema de skills não pode
se tornar a dependência crítica dos relatórios.

A produção e integração cabem ao Codex. Os seis integrantes dedicados
permitem paralelizar a revisão final, mas não reduzem automaticamente o
tempo de produção dos textos. O conjunto precisa estar completo antes
dessa leitura. Reservar um ciclo de revisão e uma margem para incorporar
correções e renderizar antes do envio; esse horário ainda precisa ser
confirmado. Não presumir 23:59 apenas pela data de 29/11.

### Marcos propostos, relativos ao prazo real

Definir **T** como o horário de encerramento do AVA em 29/11, ainda a
confirmar. Os marcos abaixo são uma proposta de organização, não datas
atribuídas ao professor:

| Marco | Resultado verificável |
|---|---|
| Logo após aprovação da estratégia | Até 30 minutos para fixar locais/fontes e fechar o roteiro; propor a divisão R1–R6 para a revisão posterior |
| Piloto de preparação | Até 60 minutos para amostra e avaliação dos dois adaptadores; se a criação de skills bloquear conteúdo, usar imediatamente perfis/templates |
| Até T−8h | Conjunto completo e conferido pelo Codex, pronto para revisão final: ambos os relatórios, figuras, slides e complementos necessários, sem lacunas de redação |
| Até T−6h | Leitura cruzada técnica/experimental encerrada; lista curta de correções com responsável |
| Até T−4h | Correções incorporadas e PDFs renderizados para revisão final |
| Até T−2h | Aprovação humana do conjunto e conferência de nomes/DREs/arquivos |
| Até T−1h | Postagem conjunta e individual verificadas, preservando margem para imprevistos |

Se o horário confirmado deixar menos de oito horas úteis, adaptar os marcos
com o grupo sem eliminar revisão e conferência do envio. O corte inicial
recai sobre novas skills, documentação complementar independente, gráficos
redundantes e polimento ornamental. Não cortar justificativas obrigatórias,
evidência dos casos de IA ou a validação de números para compensar atraso.
O Codex organiza fontes e conteúdo sem aguardar contribuição textual do
grupo. A revisão final recebe os documentos completos e um roteiro de
conferência com localizadores, sem exigir que os integrantes reconstruam
por conta própria a organização das evidências.

**Essencial:** requisitos do enunciado, fatos da implementação, decisões
justificadas, método/limites, resultados e estimativas, casos de IA/estresse,
PDFs/slides legíveis e entrega individual correta.

**Simplificável:** número de vistas, quantidade de figuras no corpo,
formalismo dos catálogos, automação de lint e número de skills próprias.
Detalhes extensos permanecem em apêndice/artefato com índice acessível.

**Dispensável agora:** conformidade formal com normas, remodelagem completa
da documentação histórica, dashboards interativos, stack científico novo,
TPC-H, benchmark de skills ou novos experimentos só para ampliar o escopo.
Se uma pergunta não é respondida pelos dados existentes, restringir a
conclusão ou registrar a lacuna. Qualquer experimento adicional ou correção
da implementação é uma proposta separada, dependente de autorização.

**Alcance proposto da próxima aprovação:** se aprovada como está, esta
estratégia libera preparação, piloto e produção completa pelo Codex no
escopo documental acordado, com validações internas e sem depender de
aprovações intermediárias de roteiro, amostra ou capítulos pelo grupo.
O esclarecimento sobre a divisão da revisão corrige esta proposta; não
equivale, por si, a uma ordem para iniciar a redação nesta etapa de registro.
A revisão e aprovação finais dos documentos completos e da postagem
continuam humanas. Não se autoriza alterar a tag, fazer merge/push ou
submeter externamente de forma automática.

## H. Complemento: infraestrutura LaTeX e padrão editorial

**Estado em 28/11/2026:** decisões propostas, sem criação do estilo ou da
amostra. Este complemento refina o item D e o piloto de E/G; não autoriza
a redação definitiva. Programa, tag, dados e gráficos anteriores preservados.

### Classe, custo e ferramentas

Adotar **`scrreprt` com `cbd-report.sty`**, sem classe própria. KOMA-Script
fornece uma alternativa à classe report com recursos de tipografia,
organização e configuração adequados à divisão em capítulos. Sua manutenção
e distribuição no TeX Live favorecem essa escolha; a adequação concreta ao
nosso conteúdo será confirmada na amostra, não presumida pelo nome da classe.
Usar seus comandos para títulos e `scrlayer-scrpage` para cabeçalhos reduz a
necessidade de sobrepor mecanismos de formatação. Não há benefício concreto
identificado para desenvolver uma classe nova neste prazo.

**Ambiente conferido:** TeX Live 2023/Debian, KOMA-Script 3.41, LuaHBTeX
1.17.0, latexmk 4.83 e Biber 2.19 instalados. Também foram localizados os
pacotes de tipografia, tabelas, matemática, algoritmos, código, bibliografia
e links relacionados abaixo, além das fontes Latin Modern. Poppler está
disponível para renderização e inspeção. Essa constatação verifica presença
e versões: **a combinação ainda não foi compilada**. Não é necessário
atualizar o TeX Live ou instalar ferramentas para iniciar o piloto.

Propor uma única cadeia principal: **LuaLaTeX + latexmk + biblatex/Biber**.
LuaLaTeX permite trabalhar com texto UTF-8 e fontes OpenType; Latin Modern
será o ponto de partida para texto, matemática e monoespaçada. Libertinus
fica como alternativa se a amostra revelar um benefício legível. Não manter
simultaneamente configurações para três motores. Se surgir incompatibilidade
concreta no piloto, resolver localmente e registrar a troca necessária.

### Convenções e responsabilidade do pacote

| Aspecto | Proposta |
|---|---|
| Página | A4, uma coluna, 11 pt, impressão simples (`oneside`), sem páginas em branco para abertura de capítulos |
| Margens | Aproximadamente 25 mm; `geometry` como configuração explícita única, sem comandos posteriores concorrentes de recálculo de área |
| Tipografia | Latin Modern, português brasileiro, entrelinha normal da classe e `microtype`; nenhuma expansão para atingir extensão |
| Títulos e navegação | Hierarquia KOMA, sumário e links discretos; cabeçalho curto com capítulo e paginação; folha de rosto sem número visível |
| Contadores | Figuras, tabelas, algoritmos e equações numerados por capítulo, com referências automáticas; nada numerado manualmente |
| Tabelas | `booktabs`; `tabularx` quando o texto exigir ajuste de largura, `longtable` com cabeçalho repetido quando ultrapassar página, `siunitx` para números e unidades |
| Figuras | PDF vetorial para inclusão; preservar SVG/fontes editáveis e dados na origem. Definir dimensões finais antes da exportação, sem reduzir uma figura ilegível para caber |
| Matemática | `amsmath`; símbolos definidos, unidades explícitas e fórmulas ligadas às hipóteses do modelo |
| Pseudocódigo e C++ | `algorithm`/`algpseudocode` para procedimentos selecionados e `listings` para trechos curtos; validar acentos e símbolos na amostra |
| Bibliografia | Base `.bib` comum, citações numéricas por ordem de primeira menção, via `biblatex`/Biber; cada relatório imprime apenas o que cita |
| Referências e links | `hyperref` e, se útil, `cleveref` com nomes em português; verificar caminhos, URLs longas e texto extraído do PDF |

Com margens laterais de 25 mm, a largura disponível aproxima-se de 160 mm.
Essa largura passa a orientar a geração dos gráficos. As tabelas extensas
devem ser selecionadas, divididas ou colocadas em apêndice quando apropriado;
reduzir o corpo indiscriminadamente não é solução editorial. Legendas e
rótulos precisam continuar legíveis no tamanho final e em impressão cinza.

O `.sty` concentra fontes, idioma, margens, aparência de títulos e legendas,
cabeçalhos, estilos de tabelas/código e política de referências. As opções
necessárias na chamada da classe ficam nas duas linhas de `documentclass`,
mantidas iguais e conferidas na revisão; não criar uma classe intermediária
só para eliminar essa repetição mínima. Carregar apenas os pacotes usados.

Cada `main.tex` contém metadados, ordem dos capítulos, inclusão de conteúdos
e a ligação com a base bibliográfica. Nomes e DREs pertencem aos metadados do
grupo, não ao pacote. Criar um arquivo comum de autoria apenas se evitar
uma duplicação efetiva. No máximo, uma macro simples de folha de rosto se a
amostra confirmar o benefício; nenhum sistema genérico de configuração.

Os capítulos contêm texto, notação, tabelas, legendas, referências e inclusões
de figuras. A escolha semântica de um símbolo ou uma unidade pode estar no
conteúdo; ajustes recorrentes de fonte/espaçamento ficam no estilo. O pacote
não contém resultados, justificativas, caminhos absolutos da máquina nem
código para executar a bancada ou transformar os dados experimentais.

### Organização proposta, sem mover o material existente

Criar, após aprovação, uma pasta na raiz do worktree documental ativo:

```text
relatorios/
├── compartilhado/
│   ├── cbd-report.sty
│   └── referencias.bib
├── tecnico/
│   ├── main.tex
│   └── secoes/                 # separar conforme o roteiro, não por parágrafo
├── ia/
│   ├── main.tex
│   └── secoes/
├── exemplo/
│   └── main.tex
├── Makefile
├── README.md                  # comando, versões e contrato de caminhos
└── build/                     # gerado, separado por documento e ignorado no Git
```

Os recursos bibliográficos e editoriais são compartilhados; um relatório
não inclui o `main.tex` nem depende de compilar o outro. As chaves das fontes
são comuns, mas seus números de citação podem diferir entre relatórios.
Manter imagens/análises em seus locais canônicos (`analise/`, evidências e
fontes dos diagramas), com inclusão por caminhos relativos. Adicionar uma
pasta de figuras compartilhadas somente para novos recursos que não tenham
local principal; não copiar os CSVs e 12 gráficos existentes para três locais.

O Makefile documental terá alvos independentes para exemplo, técnico, IA e
conjunto, delegando a recompilação e bibliografia ao latexmk. Fixar um único
diretório de execução e o caminho de busca do pacote no Makefile; os arquivos
não dependem da configuração pessoal de TEXINPUTS nem de instalações locais
do `.sty`. Saídas e auxiliares ficam isolados por documento, inclusive nas
compilações paralelas. A limpeza alcança somente essas saídas documentais.

Registrar versões do motor, classe, pacotes e Biber a partir da compilação,
preservar logs e permitir uma compilação limpa sem downloads. Isso busca
reprodução de conteúdo e apresentação sob o ambiente registrado; igualdade
binária de PDFs entre ambientes não é um requisito assumido. Um alvo de
relatórios não recompila o motor C++ nem regenera experimentos. Acrescentar
CI documental pode ser considerado depois que o fluxo local estiver estável;
não faz parte do caminho crítico agora.

### Amostra, validação e integração ao piloto

Preparar **um único exemplo pequeno**, reaproveitável, contendo folha de
rosto com seis autores/DREs, sumário, capítulos/seções, parágrafo técnico,
diagrama das quatro camadas, gráfico já validado, tabela curta e tabela que
atravesse página, equação de custo, pseudocódigo, trecho C++, citações e
bibliografia. Usar material existente com origem indicada; dados ilustrativos
precisam ser identificados. Não transformar isso num relatório adicional.

O exemplo deve verificar também legenda longa, quebra de URL, título de
capítulo longo, acentos, símbolos matemáticos e uma página de abertura.
Conferir os diferentes estilos de página, referências cruzadas e numeração,
inclusive continuação de tabela. A folha de rosto ensaia os campos exigidos
pelo enunciado; dados pessoais ausentes não serão inventados.

**Aceite da infraestrutura:**

1. Compilação limpa com bibliografia e referências resolvidas, sem erro de
   fonte, caractere ausente ou conteúdo cortado; avisos avaliados e corrigidos
   quando afetarem a saída. Inspecionar especialmente os `overfull` do log.
2. PDFs A4 com texto pesquisável/copiatável e fontes incorporadas; equações,
   diagramas, tabelas e código legíveis no tamanho real, sem depender de cor.
3. Renderização e inspeção visual pelo Codex de todas as páginas da amostra
   antes de propagar o estilo. Repetir nos PDFs completos, que serão então
   submetidos à revisão humana final.
4. Compartilhamento confirmado pelo mesmo estilo e base bibliográfica, com
   compilação independente de cada documento e saídas separadas. A amostra
   pode ser recompilada após mudanças no estilo para detectar efeitos visuais.
5. Origem das figuras e números preservada; sem alteração na implementação,
   na tag ou nos dados brutos. Macro, pacote ou recurso sem uso é retirado.

Integrar a configuração inicial e a amostra ao **piloto já limitado a 60
minutos**, sem somar outra fase longa de infraestrutura. O Codex prepara e
inspeciona a amostra, confere o gráfico/modelo escolhido e organiza evidências
e roteiro. Não atribuir essas tarefas aos seis revisores nem aguardar uma
revisão humana intermediária para produzir os documentos completos.
Se o piloto estourar, simplificar o estilo e os adaptadores; priorizar os
itens representativos de maior risco, concluindo os demais checks antes
dos PDFs finais. Não gastar o prazo comparando várias famílias tipográficas.

### Ajustes em relação às referências e skills

- ACM/PVLDB e IEEE permanecem exemplos de convenções editoriais, sem adotar
  suas classes, duas colunas, metadados de congresso ou regras de submissão.
  `scrreprt` substitui a alternativa ainda aberta article/report na seção D.
- Usar os recursos de título/cabeçalho do KOMA; não sobrepor `titlesec` ou
  outro sistema de cabeçalhos por hábito. O tamanho da fonte e da área útil
  acordados prevalecem sobre presets de revistas presentes em skills.
- A skill `pdf` pode orientar inspeção/renderização. Sua preferência por
  ReportLab ou diretórios genéricos não muda o gerador LaTeX nem o destino
  aprovado do projeto. `scientific-visualization` atua nas figuras à largura
  final; o estilo não corrige escalas, coortes ou números dos gráficos.
- Não há necessidade identificada de uma nova skill de LaTeX. O README,
  pacote pequeno e amostra bastam como contrato operacional inicial.

Fontes primárias consultadas para este complemento:
[KOMA-Script](https://ctan.org/pkg/koma-script),
[latexmk](https://ctan.org/pkg/latexmk) e
[biblatex](https://ctan.org/pkg/biblatex). As versões disponíveis no CTAN não
substituem as versões locais registradas; não se propõe uma atualização geral.

## I. Delimitação da produção paralela entre IAs

O usuário informou a possibilidade de outras IAs produzirem partes distintas
e pediu que este agente escolha um dos três caminhos da imagem e siga até
sua conclusão ou encontro com outro caminho. **Escolha: Frente B —
Experimentação.** A atribuição das frentes A/C a outras IAs ainda não foi
confirmada; não presumir seus responsáveis nem criar subagentes por isso.

A escolha aproveita o trabalho numérico já preservado neste worktree e
delimita a produção a:

1. Dados e metodologia: rodada oficial, configurações, unidades, fases,
   repetições, pareamento, agregação, oráculos e limites experimentais.
2. Custos, tabelas e gráficos: hipóteses e parâmetros dos modelos, comparação
   com medições, figuras finais rastreáveis e transformações reproduzíveis.
3. Análise e recomendações: resultados sustentados pelos dados, explicação
   de desvios e recomendações condicionadas às cargas/configurações avaliadas.

**Entrega da frente:** conteúdo experimental completo e revisado, preparado
para inclusão no relatório técnico, com fontes LaTeX, figuras/tabelas,
referências e localizadores de dados/scripts/evidências. Não apenas notas
soltas ou gráficos sem interpretação. Consultar seletivamente o código
congelado para conferir modelos e métricas faz parte desse trabalho.

**Encontro com A:** integração ao relatório técnico e conferência das
definições compartilhadas — M, caches, estruturas, caminhos de acesso,
estatísticas e fronteiras de medição. Consultar os contratos existentes para
avançar; registrar dúvidas concretas sem inventar decisões. Redação de
arquitetura e integração global devem ser coordenadas com quem assumir A.

**Encontro com C:** compartilhar evidências experimentais e de testes quando
necessárias a casos do relatório de IA. A autoria da narrativa histórica e
das intervenções cabe a C; não duplicar sua redação nem confundir ensaios de
desempenho com validação funcional.

O contrato documental comum, bibliografia, estilo e arquivos de integração
exigem coordenação para evitar edições concorrentes. Reutilizar suas versões
acordadas; não redefinir unilateralmente a infraestrutura compartilhada para
concluir B. A organização R1–R6 continua sendo revisão humana final, distinta
dessas três frentes de produção por IAs. O programa congelado permanece
inalterado e novos experimentos não são presumidos como autorizados.
