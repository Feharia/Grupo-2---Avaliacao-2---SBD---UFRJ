# Recortes de direção humana na revisão

Seleção registrada em 29/11/2026, a partir da conversa fornecida ao Codex.
Não é exportação integral; não se atribuem timestamps ou versões ausentes.
Os prompts iniciais do Claude estão no PROMPTS.md histórico, sem alteração.

## Regressão e classificação dos testes

> Começaremos fazendo um teste que acusa o problema CBD-001. Utilize a ferramenta $cpp-testing para produzir os testes relacionados ao problema. Identifique se os testes serão unitários ou de integração.

## Questionamento da origem dos esperados

> Uma coisa que eu esqueci de perguntar: você por acaso utilizou a implementação para construir os testes? Isso é importante de saber, dado que testes devem ser produzidos com base na especificação, não da implementação

## Preservação da trajetória

> Sempre registre o que for relevante ao POST_MORTEM.md.

## Intervenção e comparação

> crie um branch para este problema; mova o head para ele; stageie e commita o estado atual com a mensagem referente aos novos testes que você gerou agora pouco; implemente a correção que você propôs; execute os testes ao final para validar sua solução; Registre valores de desempenho para efeitos de comparação.

Resultados efetivos não são inferidos desses pedidos: estão nos logs e
READMEs referenciados pelo relatório. A seleção não substitui os testes nem
atribui autoria de patches a quem apenas autorizou sua execução.
