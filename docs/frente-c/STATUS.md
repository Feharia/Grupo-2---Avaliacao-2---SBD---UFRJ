# Consolidação final — 01/12/2026

Código em `3828e21`; branch `entrega/consolidacao-final`. Estado e publicação
atual em [FECHAMENTO_ENTREGA.md](../revisao-final/FECHAMENTO_ENTREGA.md).
As entradas abaixo são históricas e preservam o estado de cada etapa.

# Frente C e pacote completo para revisão — checkpoint

## Estado atual — revisão de 30/11

Execução do plano atualizado autorizada pelo usuário. Complementos do técnico,
IA e slides estão na branch local `docs/revisao-relatorios`; os registros
abaixo preservam a produção/publicação anterior. Situação corrente e comandos:
`docs/revisao-final/EXECUCAO_REVISAO_2026-11-30.md`. O runtime LSan local falhou até no controle vazio; a execução externa de
30/11 aprovou os 119 casos C++ com ASan/UBSan/LSan, com controles conferidos.
Aprovação humana, nova publicação e integração permanecem pendentes.

## Histórico anterior

Atualização final de 29/11: autorizado decidir o hash; candidato recomendado
hash-1fe318d6ce92, base d95acc6, com119casosC++ normais/sanitizers e69Python.
Relatório inclui IA-07, fontesE29–E38 e origem do helper arquivado sem commit.
Slides incluem a decisão e distinguem CI histórico de testes locais novos.
Tag anterior preservada; sem novo commit/publicação/aprovação humana.
Decisão/reprodução em docs/revisao-final/DECISAO_HASH_2026-11-29.md. As notas
abaixo sobre limite analítico/pedido pendente descrevem a etapa anterior.

## Correções locais posteriores — 29/11

Branch atual `docs/revisao-relatorios`, criada sobre a4a3ce6 preservando as
edições locais anteriores dos prompts. IA agora inclui a revisão posterior
dos relatórios, distinguindo estudo de configuração, análise de hash e
refatorações históricas. Slides/roteiro incluem o novo estudo. Não houve
mudança da implementação, tag, publicação remota ou aprovação humana.
O comprovante de publicação C abaixo refere-se à versão anterior, não a
estas correções. Resposta e evidências em `docs/revisao-final/` e
`evidencias/REVISAO_RELATORIOS/2026-11-29-correcao/`.

Autorização do usuário em 29/11/2026: assumir C e concluir a produção; os
colegas ficam com a revisão final. Não esperar exportações/conversas de terceiros.
Branch docs/frente-c, worktree frente-c-relatorio-ia, base A publicada 44e40a9.
Registros posteriores de A/publicação/CI copiados; worktree A preservado.
Programa congelado d95acc6; nenhuma alteração do motor ou dos dados oficiais.

## Execução autorizada

- [x] DOC-C1/#31: inventário de prompts, versões, procedência e lacunas.
- [x] DOC-C2/#32: casos com requisito, oráculo, antes/depois e estresse.
- [x] DOC-C3/#33: relatório de IA completo, fontes, bibliografia e PDF.
- [x] DOC-I2/#35: conferir os dois relatórios, reproduzir builds e inspecionar.
- [x] DOC-I3/#36: slides derivados das evidências já conferidas.
- [x] Preparar DOC-R1/#37 e checklist F1/#38; a revisão/aprovação são humanas.

GitHub indisponível na consulta desta sessão. Não presumir atualização do
Project nem recebimento de material C de outra IA. Não há C no checkout local.
O publicador será preparado ao final; não há autorização de merge na main.
Seguir o plano documental aprovado, sem pausas para aprovação por subseção.

## Âncoras históricas

PROMPTS.md declara Claude Opus 5.5/Claude Code; é identificação do documento,
não metadado independente da sessão. b61b87b é o primeiro snapshot Git
preservado, já com iterações/autocorreções descritas, não primeira resposta
literal. Não existe tag ia-bruto-v1; há apenas a tag de entrega. Exportações
integrais não disponíveis; lacuna de proveniência será explícita no PDF.
IDs de casos IA-01 etc. evitam confundir CBD/P/issue, cuja numeração mudou.
A revisão humana de evidências permanece pendente; nada é submission-approved.

## Checkpoint intermediário de produção local (histórico)

Relatório C escrito/compilado: 19 páginas, oito prompts, seis casos centrais,
fragmentos Git literais e snapshot b61 arquivado, sem inventar resposta inicial.
Técnico A+B 52 páginas, slides 17, amostra 8, capa individual 1. Primeira QA
em /tmp/cbd-frente-c-qa-primeira (83 fontes, 28 evidências históricas) foi
posteriormente invalidada por captura durante builds sobrepostos.
Capa corresponde à primeira página do técnico; nomes/DREs/ordem conferidos.

Revisor review_frente_a conferiu o texto e manifestos, encontrou imprecisão
CMake/GoogleTest e ela foi corrigida: CMake local admite substituto, CI exige
GTest. Ainda falta inspeção das imagens, reprodução em outro build, conferir
publicador/testes, registrar evidências finais e commit. Scripts/publicador
C já preparados, ainda não executados remotamente. Cópias canônicas dos PDFs
serão atualizadas depois da conferência. Não editar motor/main/tag.

Fontes geradas: scripts/inventariar_frente_c.py, gerar_figuras_slides.py,
verificar_entrega_documental.py. Dois erros de elaboração resolvidos: log
GREEN do BNL inclui um unitário além das duas regressões; seleção de medianas
deve usar a identidade da variante porque Sort-Merge pode inverter operandos.
Labels percentuais do Gnuplot usam %% para renderizar %. Sem nova medição.

## Estado final local para publicação

Produtos completos: técnico 52 páginas, IA 19, slides 17, capa 1 e amostra 8.
QA final em /tmp/cbd-frente-c-qa-final: 112 fontes, incluindo as 28 evidências
históricas e os prompts complementares. Nove testes simulados do publicador
aprovados; regressão do vínculo histórico falhou antes e passou depois.
Revisor reconferiu esse ponto e os pixels dos gráficos regenerados.

Builds sequenciais e reprodução em /tmp/cbd-documentos-reproducao-YbEW3q
produziram mesmos textos, páginas e 112 insumos. Todos os renders de C/slides
inspecionados; técnico/amostra idênticos em pixels à inspeção anterior.
Evidências consolidadas em evidencias/FRENTE-C/2026-11-29/.

## Publicação confirmada

O usuário executou `/tmp/publicar-frente-c.sh` com sucesso: SHA
`a4a3ce6ccaed6961d0f13c1457e8c1145240486e`, PR #41 sobre `docs/frente-a`.
DOC-C1/C2/C3/I2/I3 confirmadas em Done no Project #2. O publicador avisa #37
da disponibilidade do conjunto, sem marcar revisão humana Done. Comprovante
real em evidencias/FRENTE-C/2026-11-29/publicacao/publicacao.json.

O publicador não consultou CI; checks do PR #41 ainda precisam de confirmação.
DOC-R1 e aprovação/postagem F1 pendentes. Programa/main/tag preservados;
nenhum merge. Registros posteriores locais, sem novo commit ou push.

## Revisão editorial posterior — local, ainda não publicada

Usuário pediu rever a seleção e contextualização dos exemplos. Apêndice A
agora destaca as solicitações de diagnóstico e regressão com critérios
verificáveis. Respostas curtas integram uma tabela cronológica contextualizada,
mantendo os oito registros literais de E01. O recorte sobre independência
abrevia a abertura com [...], preservando a fonte completa disponível.

PDF local atualizado para 20 páginas; QA aprovada e inspeção do sumário/
apêndices concluída. Evidências separadas em
evidencias/FRENTE-C/2026-11-29-revisao-prompts/. O aceite da publicação a4a3ce6
continua preservado no diretório anterior. Sem commit ou push desta edição;
o script de publicação anterior identifica a4a3ce6, não a revisão local.
