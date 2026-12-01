# Revisão factual independente de A

Revisor: `review_frente_a`; somente leitura. Fontes: capítulos A, DOTs,
headers/fontes congelados, enunciado e evidências preservadas.

## Primeira resposta — preservada

> Encontrei três ajustes P2, com alta confiança:
>
> 1. **Contrato de clustering mais restrito que a API.** `a-dados-arquitetura.tex:204–205` afirma que só admite NOT UNIQUE. `storage_manager.cpp:143–154` aceita também UNIQUE, exercitado em `test_layer2.cpp:630–662`. Apresentar NOT UNIQUE como configuração exigida/avaliada, sem atribuir essa restrição à API.
>
> 2. **Critério de compactação omitido.** `a-dados-arquitetura.tex:114–119,149–155` explica efeitos e reorganização, mas falta a decisão explicitamente pedida no §3.2(2). `page.cpp:119–130,162–164` compacta quando o espaço total basta, porém a região livre contígua é insuficiente; reutiliza slots removidos.
>
> 3. **Hash descrito sem justificar parâmetros centrais.** `a-decisoes-testes.tex:72–81` e `a-dados-arquitetura.tex:188–195` identificam FNV/mistura, primo e α=0,8, mas não explicam sua adequação ao domínio/distribuição, requerida nos §§3.5(3) e 7.2(a). Cabe justificativa técnica retrospectiva, sem alegar comparação experimental ausente.
>
> P3, ambiguidade de redação: `a-dados-arquitetura.tex:306–307` pode sugerir histórico independente por arquivo. `FileManager::count`, linhas 170–181, usa a **transferência imediatamente anterior global**, exigindo mesmo arquivo e bloco sucessor. Explicitar essa condição.
>
> Não identifiquei outros problemas concretos nos diagramas, contratos examinados ou classificação dos testes. Os artefatos sustentam 103+11 casos C++ e 69 Python; as três árvores `Implementacao` conferidas são idênticas. Nenhuma alteração ou execução do motor.

## Reconferência — preservada

> Os quatro pontos foram resolvidos:
>
> - Compactação/reuso: `a-dados-arquitetura.tex:121–125`.
> - Clustering e alcance da API: `a-dados-arquitetura.tex:210–213`.
> - Justificativa retrospectiva do Hash: `a-decisoes-testes.tex:81–93`.
> - Sequência global das transferências: `a-dados-arquitetura.tex:315–319`.
>
> A redação está consistente com as fontes já conferidas e distingue argumentos técnicos de comparações não realizadas. Sem pendências nesses quatro pontos. Apenas releitura; nenhum arquivo modificado ou motor executado.

Os números de linha referem-se à versão revisada naquele momento. Depois
houve ajuste editorial de posição de figuras e concisão, sem alteração dos
contratos/valores reconferidos. A inspeção completa do PDF e o gate numérico
foram executados pela produção e estão descritos no README desta pasta.

## Revisão estática do publicador e gate — preservada

> Um achado P2 no gate de fontes:
>
> - `verificar_relatorio_tecnico.py:71–75` coleta hashes somente de `main.fls`. O manifesto atual tem 29 entradas, sem `.bib`, `.dot` ou `.svg`. Biber lê a bibliografia separadamente; portanto, mudanças bibliográficas mantendo as mesmas chaves podem passar pelo preflight com PDFs anteriores. O mesmo ocorre com fontes editáveis dos diagramas. Incluir esses insumos explicitamente no manifesto, além do Makefile para reprodução.
>
> As demais fronteiras examinadas estão corretas: push exclusivo de `docs/frente-a`, sem tags/force; PR draft sobre `docs/frente-b`; comentários/status limitados às cinco tarefas; nenhuma chamada de merge ou fechamento. O log preservado confirma os cinco testes simulados aprovados. Nenhuma mutação, rede ou execução do motor.

A produção adicionou o manifesto explícito de reprodução e sua validação
no publicador. Três regressões reproduziram a aceitação indevida antes da
correção e passaram depois: oito testes finais aprovados. Logs e resultado
da QA ampliada estão nesta pasta. Isso não altera a implementação congelada.

## Reconferência do manifesto — preservada

> O P2 identificado está resolvido. O gate registra 19 insumos adicionais e o publicador verifica seus hashes; os 29 insumos compilados continuam protegidos. Conferi os hashes atuais e a igualdade dos dois manifestos QA/reprodução.
>
> As evidências preservam três regressões falhando antes e oito testes aprovados depois. Limite: esta reconferência foi estática e de hashes; não repeti builds, testes ou publicação. A revisão humana permanece pendente. Nenhum arquivo alterado, motor ou rede acionados.
