# Decisão sobre a alternativa de hash

O usuário delegou a decisão em 29/11. Foi escolhida a especialização de
inteiros nos arquivos/índices estáticos, após validar o candidato. Não é
reparo de tuplas perdidas nem prova de ótimo global. É uma escolha melhor
sustentada para o domínio medido, em resposta ao requisito de dispersão.

## Localização e identificação

- Código: worktree `../candidato-hash-entrega`, branch `fix/hash-inteiros-entrega`.
- Documentos: este checkout, branch `docs/revisao-relatorios`.
- Referência preservada: d95acc612b7885e6d35839f15c227c1cd527fca0, tag antiga.
- Candidato: base acima + patch SHA-256
  `1fe318d6ce9278c95c0a743691513b6c9dbf5742e107ab0ed244ff779d5dd66f`.
  `hash-1fe318d6ce92` abrevia esse hash; não é commit Git.
- Evidências: `evidencias/HASH-INTEIROS/2026-11-29/`, incluindo fontes,
  patch, teste novo, logs, manifestos, CSVs completos e decisão estruturada.

Somente structures.cpp/hpp mudam no motor: helper interno com módulo
euclidiano para Int32/Int64 e cálculo anterior para strings. A função comum
com seeds de temporários/Hash Join permanece intacta. Cinco testes novos
são de integração; a versão original reprova quatro e passa um controle.

## Resultado que sustenta a decisão

119 casos C++ normais e ASan/UBSan, 69 Python sem skips; zero divergências
SQLite/matriz e tuplas reduzidas. Mesmos26insumos oficiais. Comparação
pareada em504operações/168configurações:16reduções deE/S,152empates,
zero aumentos de leituras ou escritas. Não se alega melhora temporal:
37grupos não convergiram no tempo. Exemplos LRU:

| Caso | Antes | Depois |
|---|---:|---:|
| GG Hash/Hash, BNL | 147840 | 109388 |
| GG Hash/Hash, Partition-Hash | 4840 | 4254 |
| DRE, Hash primário, lote1000 | 1007 | 998 |
| curso50%, clustering sobre Hash | 668 | 375 |

O último passa a custar menos que a B+ (477) nessa distribuição; a
recomendação foi atualizada no capítulo do candidato. Não extrapolar a
domínios periódicos, outra memória ou aos custos de manutenção/carga.

## Reprodução sem alterar a referência

Em checkout que contenha estas evidências e o arquivo oficial de entradas,
com Git/C++20/CMake/Python/GoogleTest instalados:

```bash
origem_docs=$(pwd -P)
destino_codigo=$(mktemp -d /tmp/cbd-hash-repro-XXXXXX)
git worktree add --detach "$destino_codigo" d95acc612b7885e6d35839f15c227c1cd527fca0
git -C "$destino_codigo" apply "$origem_docs/evidencias/HASH-INTEIROS/2026-11-29/validacao/implementacao.patch"
git -C "$destino_codigo" apply "$origem_docs/evidencias/HASH-INTEIROS/2026-11-29/testes.diff"
mkdir -p "$destino_codigo/docs/hash-inteiros"
cp "$origem_docs/evidencias/HASH-INTEIROS/2026-11-29/validar.py" "$destino_codigo/docs/hash-inteiros/validar.py"
python3 -B "$destino_codigo/docs/hash-inteiros/validar.py" \
  --referencia "$origem_docs/evidencias/CONGELAMENTO/2026-11-27-entrega/full" \
  --saida "$destino_codigo/evidencias-reproducao"
```

Builds novos ficam em diretório temporário exclusivo. O validador exige
saída nova; `--retomar` verifica patch, identificador, fontes e binário antes
de reutilizar fases concluídas. O erro de caminho da primeira consolidação
foi corrigido sem repetir bancada; as versões executadas dos auxiliares e
os logs de retomada estão preservados. Reconstruir organizações dos CSVs;
não se oferece migração de arquivos feitos pela função anterior.

## Limites da conclusão e próximo estado

É adoção local recomendada sob autorização do usuário. Não houve commit,
push, PR, merge, movimentação da tag ou aprovação humana dos documentos.
O checkout documental incorpora localmente o candidato validado. Seus
gates aceitam apenas os hashes da referência ou do candidato e mantêm os
inventários históricos ligados a Git, sem confundir os119casos atuais
com os114da tag. Essa integração local não é merge/publicação remota.
Os dados de27/11 e os PDFs anteriores estão preservados. A integração e
a identificação final por novo SHA/tag devem ocorrer com os arquivos já
validados, sem usar um SHA de documentação como versão do programa.
