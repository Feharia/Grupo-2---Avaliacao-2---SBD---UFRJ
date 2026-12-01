# Diagnóstico CBD-002 versus CBD-003

HEAD analisado: `4091762d65a52495c02c9cf63da5bc630998ff4d`, em 13/11/2026.
Reexecutado o probe histórico Work, preservado em `audit_probe.cpp`, sem
alterar o motor. As saídas pertinentes estão em `memoria.log`.

- E02: reserva de 2 frames, 2 páginas pinned na reserva e 3 guards válidos
  simultaneamente ao incluir índice sem reserva. Corresponde ao CBD-003 do
  backlog atual; não é automaticamente bug sob M=trabalho e caches externos
  fixos, declarados e medidos consistentemente.
- E03: 1.364 registros Int32 em 2 páginas (8.192 bytes); `sort_by` pediu uma
  alocação auxiliar de 54.560 bytes, fora dessas páginas. Soma dos pedidos
  durante `sort_by`: 68.200 bytes, **não pico de memória viva**. Alocações
  anteriores, como crescimento de slots, não entram nessa janela do probe.
  Corresponde ao CBD-002; aceitar caches externos não soluciona esse caso.

O PDF revisado de 04/11, §2.2, permite escolher repartição por tipo/operação;
§7.1 identifica como erro junções com estruturas da linguagem maiores que a
área reservada. É necessário definir o contrato sem usar a definição de
overhead para ocultar memória algorítmica incompatível com essa exigência.
Não foi adotado contrato nem implementada correção nesta análise.

Comandos, a partir de `PrototipoIA/Implementacao/`, após criar diretório
temporário novo e definir `probe_dir` para ele:

```bash
cmake --build /tmp/cbd-ci-kzV5kR/cbd-normal/build --target cbd_motor --parallel 2
g++ -std=c++20 -O2 -Isrc -Itests \
  ../../evidencias/CBD-002/2026-11-13-diagnostico/audit_probe.cpp \
  /tmp/cbd-ci-kzV5kR/cbd-normal/build/libcbd_motor.a -o "$probe_dir/audit_probe"
CBD_TEST_DIR="$probe_dir/dados" "$probe_dir/audit_probe"
```

Na execução registrada, `probe_dir=/tmp/cbd-memoria-JMhVYE`. O probe também
executa casos históricos de página livre e contadores; somente E02/E03
foram objeto desta avaliação. Para outra máquina, recompilar `cbd_motor` e
ajustar o caminho do build. Este é um diagnóstico histórico reaplicado,
não uma nova suíte de aceitação para um contrato de M ainda não definido.
