# Frente A e integração técnica — checkpoint

Atualização final de 29/11: usuário autorizou decidir sobre hash; candidato
com módulo nos arquivos/índices recomendado após validação. Técnico passa
a distinguir a referência d95acc6 e o candidato hash-1fe318d6ce92. Código
separado em fix/hash-inteiros-entrega, sem commit/tag/publicação novos.
Ver docs/revisao-final/DECISAO_HASH_2026-11-29.md. As notas anteriores abaixo
registram os estados de cada etapa.

## Correções locais posteriores — 29/11

Em `docs/revisao-relatorios`, derivada de C: completada a justificativa
retrospectiva do recorte sem coleções e corrigido o argumento sobre hash.
O estudo analítico identifica alternativa com melhor distribuição nesta
base; o programa d95acc6 não foi alterado. A publicação de A descrita abaixo
é histórica. Resposta consolidada em
`docs/revisao-final/RESPOSTA_REVISAO_COLEGA_2026-11-29.md`.

Autorização: usuário pediu assumir A, informando que ninguém a havia iniciado.
Branch `docs/frente-a`, worktree `frente-a-arquitetura`, base B publicada
`83cfb5b46e30483260936647cc6677ca53565449`. Programa congelado d95acc6.
Os registros locais posteriores de publicação/CI de B foram copiados para
esta branch; o worktree B e suas alterações continuam preservados.

## Escopo assumido

- DOC-A1/#25: arquitetura, contratos e decisões na tag.
- DOC-A2/#26: diagramas/fontes editáveis e formato físico.
- DOC-A3/#27: capítulos A e síntese de testes.
- DOC-01/#24: pequeno estilo comum e amostra editorial.
- DOC-I1/#34: relatório técnico integrado A+B e bibliografia comum.

Esta é a execução das tarefas do plano documental já aprovado, com produção
nesta sessão e revisão humana somente do conjunto completo. Não é um novo
ciclo de planejamento ou autorização por subseção. C permanece independente.
Não editar motor, tag, dados oficiais nem material de autoria histórica.

## Sequência de execução

1. Conferir fontes congeladas e registrar mapa de evidências/requisitos.
2. Escrever três capítulos A com escolhas e limites verificáveis.
3. Produzir diagramas vetoriais com fontes editáveis e rastreabilidade.
4. Preparar estilo pequeno scrreprt/A4/11 pt e amostra funcional.
5. Integrar capítulos A+B, apêndices e bibliografia, sem recalcular o motor.
6. Conferir números/contratos, compilar, renderizar e revisar todo o PDF.
7. Revisão independente, ajustes e pacote para revisão humana/publicação.

## Dependências externas

- Os seis nomes/DREs foram enviados pelo usuário e incluídos na ordem
  indicada em relatorios/compartilhado/integrantes.{json,tex}.
- Publicação confirmada pelo terminal do usuário: PR #40 e cinco tarefas
  Done no Project; seis checks do CI aprovados conforme saída enviada depois.
  Ninguém havia assumido
  A segundo informação expressa do usuário antes da produção.
- Integração com C inclui compartilhar estilo/metadata; não editar seu texto.

Skills: redação científica e pdf já usadas em B; aplicada visualização de
arquitetura para as vistas. Não criar novas skills nem incorporar templates
completos. Sem alegação de conformidade formal com normas.


## Checkpoint inicial de compilação (histórico)

Três capítulos A e apêndice escritos; quatro diagramas DOT/PDF/SVG/PNG.
Inventário confere seis tabelas/36 campos e 114 casos C++/69 Python contra
os artefatos preservados, sem nova execução do motor. Revisão independente
reconferiu quatro ajustes: alcance da API clustering, gatilho de compactação,
justificativa de parâmetros Hash e recência global na contagem sequencial.

Infraestrutura scrreprt + cbd-report.sty e amostra já compiladas. Técnico
A+B integrado em relatorios/build/tecnico/main.pdf (54 páginas) e amostra
em build/exemplo/main.pdf (8 páginas). Gate completo aprovado, 14 chaves
bibliográficas, 12 figuras, referências resolvidas/fontes embutidas e zero
avisos de layout relevantes. Metadados em /tmp/cbd-tecnico-verificacao-9rageoqy.
Render completo em /tmp/cbd-tecnico-inspecao-final, em execução para inspeção.

Restante: inspeção visual integral, README final/evidências/POST_MORTEM,
verificar reprodução em outro diretório, commit e publicação para Project.
Nenhum arquivo de C foi criado/editado; infraestrutura pronta para uso por C.
O publicador da tomada é /tmp/assumir-frente-a.sh; execução remota ainda não
confirmada nesta sessão. Não presumir status remoto alterado.


## Estado final de produção local

Técnico A+B completo: relatorios/tecnico/relatorio-tecnico.pdf, 52 páginas;
amostra editorial de 8 páginas. Identificação dos seis integrantes incluída
na ordem informada. Gate aprovado: 40 refs internas, 14 chaves bibliográficas,
12 figuras, fontes embutidas e nenhum erro de layout. Dois builds em pastas
diferentes têm as mesmas fontes e texto extraído. Inventário reproduzido
idêntico, sem executar o motor.

Inspeção: todas as 54 páginas da versão anterior e 8 da amostra vistas em
folhas de contato; após ajustes, 41 corpos de páginas são idênticos e as
11 páginas alteradas foram reinspecionadas. A amostra final é idêntica nas
8 imagens. Capítulos, dados, modelos e tag preservados. Revisão humana pendente.

Evidências consolidadas em evidencias/FRENTE-A/2026-11-28/. QA temporária:
/tmp/cbd-tecnico-qa-entrega; reprodução /tmp/cbd-tecnico-reproducao-F0sBRk.
O publicador de A/01/I1 foi preparado para PR draft sobre `docs/frente-b`,
comentários e status nas cinco tarefas, sem merge ou fechamento de issues.
Oito testes simulados passaram, incluindo três regressões de fontes de
reprodução alteradas após a validação (antes: três falhas; depois: zero).
O manifesto abrange entradas TeX efetivas e Bib/DOT/SVG/PNG/Makefile/geradores.
Revisão independente reconferiu as fronteiras do publicador.

## Publicação confirmada

O usuário executou `/tmp/publicar-frente-a.sh` com sucesso. Entrega publicada
no SHA `44e40a9bf3a62385663ad4930a1325444a1a08d5`, PR #40 sobre `docs/frente-b`.
DOC-01/A1/A2/A3/I1 foram confirmadas em Done no Project #2. O comentário de
entrega em DOC-01 inclui o estilo/metadata para C. Comprovante real em
`evidencias/FRENTE-A/2026-11-28/publicacao/publicacao.json`.

O publicador não consultou o CI. Depois, o usuário enviou a confirmação dos
seis checks aprovados do PR #40: normal, sanitizers e gate, em push e
pull_request, sem falhas ou pendências. Runs 46217673257 e 46217680853;
comprovante estruturado ao lado de publicacao.json. A saída não contém
headSha, portanto não substitui a identificação separada da publicação.
Não houve merge nem envio da main/tag. Revisão humana final
permanece pendente, com DOC-I2 aguardando também C. Registros posteriores
salvos localmente, sem novo commit ou push.
