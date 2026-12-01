# Correções documentais e estudo suplementar — 29/11/2026

Branch local `docs/revisao-relatorios`, base documental a4a3ce6. A edição
anterior dos prompts/publicação C já estava no working tree e foi preservada.
O programa permanece em d95acc6 e os dados oficiais de 27/11 não mudaram.
Esta etapa foi autorizada depois da avaliação da revisão do colega.

## Delineamento anterior à coleta

Perguntas: quanto o BNL depende de chunk 16 em M=32 e quanto a igualdade por
DRE depende de M=2? Tratamentos: chunk 16/26, ou M=2/4/8; LRU e MRU como
blocos de comparação. Base escala 1/seed 20261122, bloco 4096, lote de mil
chaves, três repetições/lotes oficiais pareados. Buffer invalidado e flush
antes de cada operação; carga fora da janela. Ordem dos valores invertida
na repetição 2. Não são bases independentes; a análise é descritiva de E/S,
sem inferência temporal ou critério adaptativo de convergência.

O driver inclui o arquivo original da bancada com sua função main renomeada
somente na tradução auxiliar. Reutiliza gerador/carga originais, sem editar
esse arquivo, e chama APIs públicas. Constrói somente quatro organizações.
O runner exige igualdade dos seis CSVs gerados com o arquivo de entradas
oficiais e igualdade de contagem/checksum em todos os resultados, contra a
rodada já validada em SQLite. Não executa uma nova referência SQLite.

## Reprodução

Na raiz do checkout, com C++20, CMake e Python existentes:

```bash
python3 -B scripts/medir_sensibilidade_relatorios.py \
  --saida /tmp/cbd-sensibilidade-NOME-NOVO
python3 -B scripts/verificar_revisao_relatorios.py
make -C relatorios all
python3 -B scripts/verificar_entrega_documental.py --render
```

O primeiro comando exige saída inexistente e cria build/dados em /tmp.
Não sobrescrever a pasta sensibilidade desta evidência. Os próximos comandos
conferem os artefatos preservados, sem nova execução do motor. Para analisar
uma reprodução separada, comparar seu CSV e metadados com estes arquivos.

## Arquivos e resultados

- `antes/`: quatro PDFs anteriores, manifesto e diff local anterior à tarefa.
- `estado-inicial.json`: hashes dos produtos antes das correções.
- `sensibilidade/`: comandos exatos, plataforma, compilador, hashes,
  logs da compilação/execução, 48 resultados e 16 resumos. Todos os resultados
  coincidiram em contagem/checksum; 18 controles reproduziram E/S; zero
  escritas e flushes finais. O compilador emitiu avisos preservados nos logs,
  inclusive de std::variant no driver; não se alega compilação sem avisos
  nem uma nova execução de sanitizers.
- `gate-negativo.json`: o verificador rejeitou duplicação de ensaio,
  checksum alterado e leitura de controle alterada. Sua primeira versão
  confundiu a formatação opcional num{995} com mudança de valor; corrigida
  normalizando a apresentação TeX antes de comparar números.
- `validacao-documental/`: conferência final, hashes e registros de layout,
  preenchida após finalizar os PDFs.

BNL LRU: 70141→43021; MRU: 69648→43020, chunk 16→26. DRE/LRU, M2/4/8:
B+ 3041/1715/1242; Hash 1007/1005/995. DRE/MRU: B+ 3037/3025/3007;
Hash 1009/1007/1003. Não houve inversão dos rankings nesses casos.

A comparação de hash continua analítica, em `../2026-11-29/`; não houve
versão executada com outra função. A decisão de mudar o programa congelado
foi apresentada separadamente ao usuário. Revisão humana, commit, publicação
e integração não são realizados por esses scripts.
