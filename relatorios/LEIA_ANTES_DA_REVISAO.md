# Pacote revisado — orientação ao grupo

**Consolidação final de 01/12/2026.** Estes PDFs substituem as primeiras
versões examinadas nas revisões anteriores:

| Arquivo | Conteúdo |
|---|---|
| `relatorio-tecnico.pdf` — 64 páginas | Arquitetura, decisões, experimentos e recomendações; frentes A+B. |
| `relatorio-ia.pdf` — 27 páginas | Desenvolvimento assistido, revisão crítica, testes e post-mortem; frente C. |
| `slides/apresentacao.pdf` — 20 slides principais + cinco apoios | Versão preliminar completa; 28 minutos previstos e dois de margem. |
| `slides/notas-apresentadores.pdf` — 25 páginas | Mensagens, explicações e transições para o ensaio; não projetar. |
| `folha-de-rosto.pdf` — 1 página | Identificação dos seis integrantes. |

## O que foi feito

- **Técnico:** completadas justificativas de memória, áreas do buffer e
  tamanho dos blocos; explicitada a configuração-base; acrescentadas
  sensibilidade de M/chunk, divisão sequencial/aleatória e recomendações por carga.
- **Hash:** implementada e validada a especialização para inteiros. A rodada
  nova tem 1.004 medições e 168 configurações. Na comparação pareada, 16
  configurações reduzem E/S e 152 empatam, sem aumento de leituras ou escritas.
  A recomendação da faixa alta por curso foi atualizada para essa distribuição.
- **IA:** contextualizados os prompts; reunidos sete casos, catálogo de
  29 itens reconciliados (não 29 bugs distintos), quadro dos sete pontos do
  §7.1 e comparação antes/depois por correção, memória e desempenho.
  Incluídos links das skills em notas de rodapé.
- **Validação:** evidências de 119 casos C++ e 69 Python; em 30/11, os 119 C++
  passaram com ASan/UBSan/LSan, sem diagnósticos nas suítes. Relatórios e slides
  recompilados, conferidos e inspecionados; PDFs sincronizados aos validados.
- **Apresentação de 01/12:** diagramas de implementação, sete figuras derivadas
  dos dados preservados, discussão e apoios completos. M1 guardado como ponto
  de retorno; slides e notas têm conferência própria. Não houve nova execução
  do motor. O ensaio humano ainda não ocorreu; ajustes possíveis até 09/12.

## O que foi mantido ou não realizado, e por quê

- **Padrão do BNL:** chunk 16 preservado para manter a configuração estudada.
  Chunk 26 e M=2/4/8 são estudos de sensibilidade na referência anterior;
  seus ganhos não foram combinados com os do novo hash.
- **Estresse adicional do colega:** não incorporado como execução reproduzível,
  pois não recebemos seus fontes/logs. Aproveitamos o estresse dirigido
  preservado, sem criar outra campanha apenas para aumentar o volume de testes.
- **Histórico ausente:** não reconstruímos conversas do Claude nem a primeira
  resposta literal. O snapshot disponível e as lacunas são identificados.
- **Modelos e tempo:** não ajustamos fórmulas artificialmente nem alegamos
  aceleração temporal: 37 grupos da rodada nova não convergiram em tempo.
- **Identificação:** código registrado em `3828e21`, equivalente ao candidato
  medido `d95acc6 + hash-1fe318d6ce92`. Publicação e integração seguem o
  fechamento em `docs/revisao-final/FECHAMENTO_ENTREGA.md`; a tag antiga é preservada.

## Acesso ao repositório

As capas dos dois relatórios e a folha de rosto contêm links clicáveis
para o repositório e para a versão final `entrega-programa-2026-12-01`.

## Ajustes após a última revisão

Ressalva de densidade/fill 0,7 na comparação B+/Hash, descrição do bucket
ligada ao candidato e caminhos canônicos explícitos. Não foi incorporado
324/fill 1,0 como resultado próprio. Os dados brutos não mudaram.

## Foco da revisão final

Conferir correção técnica, correspondência entre versões/dados, clareza das
justificativas, interpretação dos resultados, nomes/DREs e legibilidade.
Nos apontamentos, indicar **arquivo, página, trecho e correção proposta**.
A aprovação final e a publicação do pacote ainda estão pendentes.
