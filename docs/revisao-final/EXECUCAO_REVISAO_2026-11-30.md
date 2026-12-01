# Execução da revisão aprovada — 30/11/2026

Plano aprovado pelo usuário; produção dos documentos pelo Codex, revisão
final pelo grupo. Checkpoint anterior preservado em
../checkpoints/2026-11-30-pausa-antes-novas-revisoes/ (fora deste worktree).

## Estado do trabalho

- Implementação/testes do motor: nenhuma mudança adicional ao candidato
  hash-1fe318d6ce92 já validado antes da pausa.
- Técnico: justificativas, base experimental, blocagem analítica, divisão
  sequencial/aleatória, conclusão atualizada e perfis de carga incorporados.
- IA: catálogo reconciliado de29itens, quadro dos sete pontos de §7.1,
  antes/depois por dimensão e links individuais das seis skills citadas.
- Estresse: aproveitados os casos de fronteira, B+ em três níveis, registros
  variáveis, pressão de M, recursão/skew e manutenção já preservados. Não
  criada campanha aleatória nova apenas para aumentar volume de evidências.
- Revisão independente dos novos dados/scripts: sem defeito factual material
  demonstrado; observações de legibilidade tratadas no catálogo.
- Compilação/QA final: técnico64páginas, IA27, slides19, amostra8 e capa1;
  246fontes e44evidências indexadas conferidas. PDFs canônicos sincronizados por hash ao último
  build validado. Evidências duráveis em
  `evidencias/REVISAO_RELATORIOS/2026-11-30-fechamento/qa-documental-lsan/`.
  Sumário do IA prioriza os capítulos dos apêndices; seções continuam nos
  bookmarks do PDF, sem mudar fontes, margens ou espaçamentos.

## Validação externa de LeakSanitizer — concluída em 30/11

Os controles limpo e com vazamento conhecido falham no runtime deste
ambiente, com mensagem de incompatibilidade com ptrace. Não foi executada
uma suíte inteira sob um detector cujo controle já falha. Logs em
`evidencias/REVISAO_RELATORIOS/2026-11-30-fechamento/lsan/`.

Comando executado pelo usuário:

```bash
bash /tmp/verificar-lsan-entrega.sh
```

Reprodução durável, na raiz deste worktree:

```bash
python3 -B scripts/validar_lsan_entrega.py
```

O auxiliar primeiro exige programa limpo com retorno0 e vazamento conhecido
com diagnóstico esperado. Depois compila GoogleTest/ASan/UBSan e executa
108casos principais+11de memória com detecção de leaks, preservando XMLs,
comandos, ambiente, hashes e resultado em diretório novo. Não modifica o
motor, os relatórios, tags ou GitHub. A execução externa aprovou os 119
casos C++ com ASan/UBSan/LSan. Programa limpo: retorno0; vazamento conhecido
de1337B: diagnóstico e retorno23. Sem falhas ou skips nos XMLs e sem
diagnósticos nas suítes do projeto. Os50arquivos de fontes/testes e hashes
dos dois binários correspondem ao candidato.

Evidências primárias:
`evidencias/REVISAO_RELATORIOS/2026-11-30-lsan-153652/`.
Conferência independente dos registros:
`scripts/verificar_lsan_evidencias.py`. O gate rejeitou cópias com leaks
desativado, XML com falha ou controle positivo sem diagnóstico.
O ensaio local anterior com falha do runtime permanece preservado.

## Fechamento posterior

1. Resultado válido de LSan incorporado aos dois relatórios, slides e catálogo.
2. Edição recompilada, conferida e inspecionada; PDFs canônicos sincronizados
   aos hashes do QA que incorpora a execução externa. QA anterior preservado.
3. Entregar PDFs completos e checklist para a revisão final humana.
4. Consolidar versão/publicação autorizada após revisão, preservando a tag
   anterior e distinguindo-a do candidato. Nenhum commit/push/merge foi
   realizado nesta rodada.
