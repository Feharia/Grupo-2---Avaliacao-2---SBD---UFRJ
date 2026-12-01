# Correções após revisão dos relatórios — plano de execução

## Continuação autorizada: escolha de hash

Depois de concluir o ciclo documental abaixo, o usuário delegou a decisão
sobre hash. O candidato `d95acc6 + hash-1fe318d6ce92` foi implementado em
worktree separado, testado e recomendado. O programa de referência/tag não
foi sobrescrito. Evidências em `evidencias/HASH-INTEIROS/2026-11-29/` e
decisão/reprodução em `DECISAO_HASH_2026-11-29.md`. A restrição original
abaixo descreve a primeira etapa, anterior a essa autorização; não deve
ser interpretada como uma pendência de decisão atual. Commit/publicação
e revisão humana continuam separados.

**Execução:** diretamente nesta sessão, conforme autorização do usuário para
continuar até depender de ação externa. Revisão independente antes de concluir.
Não se solicita nova aprovação por parte; não há autorização nova de push,
commit, merge ou substituição do programa congelado.

**Goal:** entregar os relatórios e slides corrigidos, com explicações precisas
e sensibilidade experimental reproduzível, para a revisão final do grupo.

**Architecture:** manter o motor d95acc6 e os resultados oficiais imutáveis;
executar comparações suplementares por interfaces existentes; atualizar fontes,
rastreabilidade e PDFs no mesmo checkout, preservando o estado anterior.

**Tech Stack:** C++20/CMake, Python, LuaLaTeX/latexmk e Poppler existentes.

**Spec:** AVALIACAO_REVISAO_COLEGA_2026-11-29.md e enunciado §§3.5.3, 6, 7.2.

## Restrições e foco de revisão

- Preservar implementação, tag, resultados oficiais e registros históricos.
- Não apresentar justificativa retrospectiva como decisão histórica do grupo.
- Separar cálculo analítico, medição nova e resultado somente relatado.
- Parear chaves, base, política e preparo ao variar somente chunk ou M.
- Comparar contagem/checksum com os resultados oficiais já validados em SQLite;
  rejeitar resultados divergentes ou flush final não zero.
- Não converter melhora de distribuição em ganho medido de consultas.
- Não alegar otimização universal, ausência de bugs ou aprovação humana.

## Etapas

- [x] Criar docs/revisao-relatorios e preservar PDFs/diff locais anteriores em
  evidencias/REVISAO_RELATORIOS/2026-11-29-correcao/antes/.
- [x] Medir BNL com chunks 16/26 e DRE com M=2/4/8, três repetições e ambas as
  políticas. Reutilizar geração/carga da bancada congelada sem editar fontes
  do motor; salvar driver, comandos, versões, hashes, CSV e validação.
- [x] Completar protocolo e alcance do cálculo de hash, com a convenção de
  cadeia explícita. Documentar a alternativa melhor nesses dados e a lacuna
  da escolha atual; não trocar função compartilhada neste ciclo documental.
- [x] Corrigir capítulos A/B: justificativas, D/E, B/D, M, escolhas dos campos,
  resultados suplementares e limites das recomendações. Atualizar slides e
  relatório de IA com a revisão posterior, sem inventar correções executadas.
- [x] Atualizar rastreabilidade, resposta item a item, status e POST_MORTEM.
- [x] Compilar PDFs, verificar números/fontes/citações/referências, inspecionar
  visualmente as páginas e realizar revisão independente; tratar achados.
- [x] Atualizar PDFs canônicos e manifesto somente após a validação final.

## Produtos e critérios de aceite

Fontes em relatorios/ e dados suplementares em evidencias/REVISAO_RELATORIOS/.
Cada crítica terá resposta com evidência e destino; novos números serão
identificados como estudo posterior. Comandos de reprodução locais completos,
checksum/contagem reconciliados e erros de layout ausentes. Programa e dados
oficiais idênticos aos originais. Revisão humana permanecerá pendente.
