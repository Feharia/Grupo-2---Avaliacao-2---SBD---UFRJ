# Revisão independente de C — respostas preservadas

Revisor review_frente_a, acionado pela skill requesting-code-review.
Somente leitura; sem alterações, rede, bancada ou testes do motor.

## Conteúdo e extrator

> Um ajuste P2 confirmado:
>
> - `relatorios/ia/secoes/c-testes.tex:7` afirma que “CMake/CI também exige GoogleTest real”. O CMake local permite o substituto (`CMakeLists.txt:40–48`); o CI é que exige GoogleTest com `CMAKE_REQUIRE_FIND_PACKAGE_GTest=TRUE`. Ajustar essa distinção.
>
> Não encontrei outros problemas concretos no escopo examinado. Conferi os 28 caminhos/hashes, os quatro fragmentos literais contra Git e o hash do snapshot arquivado. Proveniência, comparações históricas e limites de M/E/S/RSS/LSan estão apresentados corretamente.
>
> A ausência da primeira resposta literal continua explicitamente reconhecida como limitação histórica. Revisão somente de leitura; sem motor, bancada, rede ou alterações.

## Publicador e gate

> A correção CMake/shim versus CI foi resolvida. O publicador respeita o escopo autorizado, inclusive #37 apenas como aviso.
>
> Há um P2 no preflight: `verificar_entrega_documental.py:94–96` protege `proveniencia.json`, mas não incorpora os arquivos históricos nele referenciados. Confirmei que os 28 caminhos estão ausentes das 83 fontes da QA. Alterar, por exemplo, E03 depois da QA não seria detectado pelo publicador. Incluir esses caminhos/hashes e `PROMPTS_COMPLEMENTARES.md` em `sources_sha256`.
>
> A comparação de pixels dos gráficos permanece como ajuste já planejado. O log registra oito testes simulados aprovados. Revisão somente de leitura; sem motor, rede ou alterações.

## Reconferência

> Os dois pontos estão resolvidos:
>
> - As 28 evidências e os prompts complementares integram os 112 hashes conferidos pelo preflight.
> - Os PDFs dos dois gráficos são regenerados e comparados por renderização a 90 dpi.
>
> Conferi os hashes atuais e a igualdade de insumos, textos e páginas entre QA e reprodução. Os logs preservam a regressão falhando antes e nove testes aprovados depois.
>
> Sem pendências nesses pontos. Apenas leitura; sem rede, motor ou alterações.

Números de linha são históricos. A revisão não substitui a aprovação humana.
