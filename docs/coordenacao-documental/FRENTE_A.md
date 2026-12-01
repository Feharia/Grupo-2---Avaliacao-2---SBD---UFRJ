# Frente A — arquitetura e implementação

Leia README e contrato comum. Seu resultado é a parte arquitetural completa
para o relatório técnico. B fornece a parte experimental; C redige o de IA.
A responsabilidade de integrar o técnico é assumida separadamente em DOC-I1.

Checkpoint de produção: A, DOC-01 e DOC-I1 foram assumidas juntas na branch
`docs/frente-a`, baseada na entrega B `83cfb5b`. O técnico integrado, a
infraestrutura e as evidências estão em [docs/frente-a/](../frente-a/README.md).
Consulte esse checkpoint antes de iniciar trabalho nos mesmos arquivos.
Publicação confirmada pelo usuário no PR #40, sobre B, e cinco tarefas Done
no Project. O usuário confirmou os seis checks do novo PR aprovados.
Revisão humana pendente; o PDF ainda está na branch documental, sem merge.

## Entrada seletiva

1. Enunciado; código da tag em `PrototipoIA/Implementacao/src/` e headers.
2. `PrototipoIA/diagrama_camadas_v6.svg` e PNG, somente como ponto de partida.
3. `PrototipoIA/HANDOFF_ARQUITETURA_2026-11-08.md`, decisões por categoria/do
   enunciado: consultar por tópico e confrontar com o código. Não carregar
   tudo como verdade nem atribuir ratificação histórica sem registro.
4. Testes atuais e evidências pertinentes, índices de congelamento e
   POST_MORTEM para decisões efetivas. Referências no perfil A do guia.

## Caminho e entrega

- DOC-A1: conferir módulos, responsabilidades, interfaces, ownership,
  contratos de memória e opções de armazenamento. Registrar evidências por
  arquivo/símbolo e distinguir decisões comprovadas de justificativas atuais.
- DOC-A2: preparar vistas selecionadas: contexto/quatro camadas, módulos e
  contratos, execução de seleção/junção quando útil, formato físico. Conferir
  cada elemento com a tag; não inventar processos, MVCC, transações ou parser.
- DOC-A3: redigir contexto, dados/organização física, arquitetura, escolhas
  justificadas e síntese dos testes funcionais/invariantes/estresse.

Arquivos: `relatorios/tecnico/secoes/a-escopo.tex`,
`a-dados-arquitetura.tex`, `a-decisoes-testes.tex`; diagramas em
`relatorios/tecnico/figuras/a-*`, com fontes editáveis. Não transcrever todas
as classes; toda vista deve responder a uma pergunta e ter legenda.

## Integração e aceite

Fornecer a B definições verificadas de M, áreas de cache, blocos, estruturas,
acessos e fases contadas. A pode avançar a partir do código sem aguardar os
capítulos de B. Dúvidas ficam nas issues e decisões comuns em DOC-00.
Com C, separar catálogo dos testes atuais e casos históricos antes/depois.

Aceite: descrição fiel da tag, todas as opções exigidas justificadas,
diagramas legíveis/rastreáveis, testes descritos com limites e nenhuma
referência a recurso inexistente. Entregar LaTeX, figuras e referências,
não apenas relatório de inspeção. DOC-01 e DOC-I1 são tarefas comuns que
podem ser assumidas por quem estiver em A; registrar explicitamente no Project.
