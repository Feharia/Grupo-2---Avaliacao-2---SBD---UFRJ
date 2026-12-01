# Fechamento da revisão documental — 30/11/2026

- `auditoria-P01-P15.md`: fonte histórica para os aliases do catálogo.
- `lsan/`: controles locais de runtime, fontes, comandos, ambiente e logs.
  Ambos falham antes de qualquer diagnóstico do projeto, com incompatibilidade
  do runtime/ptrace. Os binários podem ser recompilados pelos comandos gravados;
  não foram incluídos no pacote versionado.
- Os quadros são gerados por `scripts/preparar_revisao_final.py` de fontes
  preservadas. Dados/manifesto em `docs/revisao-final/gerado-revisao/`.
- Auxiliar para execução externa: `scripts/validar_lsan_entrega.py`; wrapper
  solicitado ao usuário em `/tmp/verificar-lsan-entrega.sh`.
- Revisão independente: nenhuma divergência factual material demonstrada nos
  números, baselines ou aliases. Tratados os ajustes de legibilidade: hashes
  por linha, texto com espaços e 12 BNL dentro das48operações de sensibilidade.
- Código/testes do motor preservados desde o checkpoint da pausa. Sem novos
  benchmarks. Compilação e QA finais devem ser associados aos hashes exatos
  registrados na versão final deste diretório.

Aprovação humana continua pendente. A execução externa foi acrescentada em
`../2026-11-30-lsan-153652/`:119casos C++ aprovados com ASan/UBSan/LSan,
controles0/23 conferidos e nenhum diagnóstico nas suítes. Os controles
locais com falha permanecem inalterados. O QA e PDFs atuais são identificados
em `qa-documental-lsan/` e `pacote-local-lsan.json`; os registros anteriores
permanecem como histórico.
