# Frente C — relatório de IA

Leia README e contrato comum. Seu resultado é um relatório de IA completo,
com fontes LaTeX e evidências rastreáveis. Não é necessário esperar o texto
arquitetural ou experimental, mas fatos compartilhados devem ser conferidos.

Checkpoint em 29/11/2026: o usuário autorizou o Codex assumir também C,
concluir a produção, conferência conjunta e slides; os colegas ficam com
a revisão. Entrega local em [docs/frente-c/](../frente-c/README.md), branch
`docs/frente-c`, sobre A. [Pacote completo](../revisao-final/README.md).
Publicação confirmada pelo usuário no PR #41, SHA a4a3ce6, com cinco tarefas
Done no Project; CI desse PR ainda não confirmado. Revisão humana pendente.

## Entrada seletiva

1. Enunciado §§7.1–7.3, POST_MORTEM.md e
   `PrototipoIA/Implementacao/PROMPTS.md`.
2. Histórico Git, primeiro snapshot preservado `b61b87b` e diffs/revisões
   relevantes, sem confundi-lo com a primeira saída literal da IA.
3. Índices sob `evidencias/`, regressões, logs antes/depois e testes de estresse.
   Ler por caso, não carregar todos os logs nem auditar bugs adicionais.
4. Guias de referências/perfil C e inventário de skills. Não atribuir a
   execução histórica uma skill instalada posteriormente sem evidência.

## Caminho e entrega

- DOC-C1: identificar prompts, versões brutas realmente disponíveis,
  ferramentas/modelos registrados e intervenções humanas comprováveis;
  indicar ausências sem inventar reconstruções.
- DOC-C2: selecionar casos representativos: falha e requisito/oráculo,
  baseline preservada, intervenção/diff, testes antes/depois, efeitos e limites.
  Incluir estresse; separar execução comprovada de teste apenas existente.
- DOC-C3: redigir relatório completo: escopo/proveniência, revisão crítica,
  casos, resultados/trade-offs, limitações, lições e responsabilidade humana.

Arquivos: `relatorios/ia/main.tex`, `relatorios/ia/secoes/c-*.tex`, figuras
próprias e propostas bibliográficas. Usar o estilo comum quando disponível;
não redefini-lo. Fazer síntese do POST_MORTEM, sem copiá-lo cronologicamente.
Registrar acréscimos relevantes de sua frente de modo aditivo na própria branch.

## Integração e aceite

Com A, conferir contratos e significado dos testes; com B, os efeitos
experimentais que tenham relevância aos casos. Não afirmar que correções
sempre reduziram E/S. Não atribuir autoria pelo autor do squash ou inventar
aprovação de grupo/decisão histórica. Dados privados ou conversas pessoais
não essenciais não devem ser replicados integralmente por conveniência.

Aceite: exigências do enunciado presentes, casos com evidência localizável,
antes/depois verificáveis, lacunas explícitas, distinção entre desempenho e
correção, fontes/links resolvidos e PDF completo inspecionado. Conclusão
crítica, não elogio genérico da IA ou log de atividades sem análise.
