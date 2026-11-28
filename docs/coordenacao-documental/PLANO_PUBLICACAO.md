# Publicação da coordenação documental — plano de execução

Objetivo: disponibilizar contexto versionado e tarefas das três frentes no
Project Feharia/2, sem modificar implementação ou progresso de itens antigos.
Execução local e publicação foram solicitadas pelo usuário; não há nova
rodada de aprovação para passos rotineiros deste pacote.

- [x] Isolar branch documental na base ef8a4e7 e preservar os worktrees existentes.
- [x] Preparar contrato, guias A/B/C, referências e catálogo com dependências.
- [x] Escrever testes do publicador antes da implementação: retomada sem
  duplicação, falha parcial, manutenção de estado/corpo existente, validação
  de dependências e Project correto antes de mutações.
- [x] Implementar publicador via gh disponível (2.45), sem gh pr checks --json.
- [x] Executar a suíte do publicador e conferir documentos/links/diff congelado.
- [ ] Commit documental com lista explícita de arquivos e publicação sem force.
- [ ] Consultar Project #2, preservar seus campos/status e criar apenas campo
  de frente se necessário; reutilizar/criar issues identificadas e adicionar.
- [ ] Verificar todas as associações, salvar URLs e resultado da publicação.

Se a API permanecer inacessível aqui, entregar script testado ao terminal do
usuário; não declarar publicação ou consulta remota concluída. A leitura de
campos e autenticação precede a criação das issues. Falha deve permitir
retomar sem duplicar issues, reabrir itens concluídos ou apagar comentários.

Não executar testes do programa C++ por uma mudança só documental/de tooling;
validar o publicador e conferir a preservação da árvore congelada. As evidências
locais não equivalem a validação da API remota, que fica explicitamente pendente.

Revisão independente concluída: três achados corrigidos, 11 testes finais
aprovados; API real pendente. Ver evidencias/COORDENACAO_DOCUMENTAL/2026-11-28/.
