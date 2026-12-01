# Recortes de direção humana na revisão

Seleção registrada em 29/11/2026, a partir da conversa fornecida ao Codex.
Não é exportação integral; não se atribuem timestamps ou versões ausentes.
Os prompts iniciais do Claude estão no PROMPTS.md histórico, sem alteração.

## Diagnóstico antes de alterar o repositório

Solicitação de abertura da revisão, transcrita da conversa disponibilizada.

> Estou continuando a Avaliação 2 de Construção de Banco de Dados (COS480/UFRJ) sobre o protótipo existente, gerado pelo Claude. Você está na raiz do repositório Feharia/Grupo-2---Avaliacao-2---SBD---UFRJ.
>
> Extraia o zip presente no diretório, e leia AGENTS.md, codex_context/00_COMECE_AQUI.md, 01_ESTADO_E_FONTES.md, 02_REQUISITOS_E_ESCOPO.md e 03_PENDENCIAS_PRIORIZADAS.md. Não leia por enquanto os documentos e ZIPs extensos de referência. Confira HEAD, working tree, ambiente e os testes existentes. Não presuma que todos os problemas de 09/11 continuem presentes.
>
> Primeiro me devolva um diagnóstico breve e factual: SHA atual, build/testes disponíveis, três correções mais urgentes que ainda sejam reproduzíveis e quais arquivos serão afetados. Não modifique código ainda; eu vou escolher a primeira tarefa. Não faça push, PR nem commits sem autorização.

## Regressão e classificação dos testes

> Começaremos fazendo um teste que acusa o problema CBD-001. Utilize a ferramenta $cpp-testing para produzir os testes relacionados ao problema. Identifique se os testes serão unitários ou de integração.

## Questionamento da origem dos esperados

> Uma coisa que eu esqueci de perguntar: você por acaso utilizou a implementação para construir os testes? Isso é importante de saber, dado que testes devem ser produzidos com base na especificação, não da implementação

## Preservação da trajetória

> Sempre registre o que for relevante ao POST_MORTEM.md.

## Intervenção e comparação

> crie um branch para este problema; mova o head para ele; stageie e commita o estado atual com a mensagem referente aos novos testes que você gerou agora pouco; implemente a correção que você propôs; execute os testes ao final para validar sua solução; Registre valores de desempenho para efeitos de comparação.

## Reprodução e correção com escopo delimitado

Recorte do pedido referente aos dois casos SlottedPage/prefetch do PR #19.
Os itens abaixo são literais; a apresentação em bloco não acrescenta falas.

> Execute exclusivamente a seguinte tarefa:
>
> - Leia as implementações e os testes já existentes.
> - Adicione testes de regressão para esses dois casos.
> - Execute os testes antes de modificar a implementação, registrando o resultado.
> - Corrija os defeitos com alterações mínimas.
> - Reexecute os testes e registre os resultados.
>
> Salve os testes e as evidências no repositório, em uma branch de correção. Não altere a main, não faça push e não realize outras auditorias.
>
> Ao concluir, apresente um resumo curto com arquivos alterados, testes executados e resultados. Não investigue outras questões nesta etapa.

Resultados efetivos não são inferidos desses pedidos: estão nos logs e
READMEs referenciados pelo relatório. A seleção não substitui os testes nem
atribui autoria de patches a quem apenas autorizou sua execução.
