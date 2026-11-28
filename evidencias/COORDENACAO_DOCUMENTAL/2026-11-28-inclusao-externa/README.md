# Retomada após inclusão externa de item no Project

Em 28/11/2026 o usuário publicou a branch docs/coordenacao-relatorios no SHA
22ca90b41ee428e115664eed49059a6c97f1478f. O script registrou DOC-00 (#23) e
DOC-01 (#24), depois parou em `Content already exists in this project`.
A fotografia inicial tinha 18 itens e não contém os itens criados depois.
O mecanismo que fez a inclusão externa não foi inspecionado: pode ser
workflow do Project ou outro agente; não se atribui causa sem evidência.

O publicador usava a fotografia inicial até o fim e supunha que adicionar
item existente seria idempotente. O serviço em memória repetia essa
suposição, embora a API real retornasse conflito. Isso foi corrigido no
modelo do serviço e na implementação, sem alterar as issues já criadas.

## Reprodução e correção

Acrescentados casos para inclusão automática após criar issue, inclusão
entre consulta e add, e erro diferente de conflito. Antes: 14 testes, duas
falhas com a mesma mensagem observada no GitHub; depois: 14 aprovados.
A correção relê os itens antes do add e, diante apenas do conflito conhecido,
recupera o item por URL. Status preexistente é preservado. Outros erros ou
conflitos sem item recuperável continuam interrompendo, sem falso sucesso.

Comando: `python3 -B scripts/testar_publicacao_documental.py`.
Os testes de API usam serviço em memória; a regressão anterior de push
continua usando repositórios Git locais reais. Implementação do motor, main
local e tag de entrega preservadas. Não se reexecutou a bancada.

A retomada real pelo usuário deve executar o mesmo script Bash. Ela encontra
as issues por seus IDs e reaproveita os vínculos existentes. `publicacao.json`
com verified=true só é gravado após conferir as 16 tarefas e associações.
Não apagar issues/itens ou recriar o Project para retomar.

Revisão independente, somente leitura: nenhuma pendência acionável nesse
diff; o revisor também executou os 14 testes com sucesso. A validação da
retomada contra o GitHub real ainda depende da execução pelo usuário.
