# Frente C e conjunto pronto para revisão

Estado local consolidado: branch `entrega/consolidacao-final`, derivada de
`docs/revisao-relatorios` sobre a publicação C `a4a3ce6`.
A referência d95acc6 e os seis casos históricos foram preservados; IA-07 e
o capítulo final do técnico documentam o candidato recomendado
`d95acc6 + hash-1fe318d6ce92`, implementado em `fix/hash-inteiros-entrega`.
O código foi registrado em `3828e21`, com fontes idênticas às medidas;
publicação e integração seguem o [fechamento final](../revisao-final/FECHAMENTO_ENTREGA.md).
O usuário autorizou
assumir C e concluir a produção documental, incluindo conferência conjunta
e slides; seus colegas assumirão também a parte de revisão que era dele.
Não esperamos conversas/exportações externas, por orientação expressa.

## Produtos

- [Relatório de IA](../../relatorios/ia/relatorio-ia.pdf): proveniência,
  método de revisão, sete casos, testes/estresse, custos e post-mortem;
  oito prompts históricos e fragmentos literais no próprio PDF.
- [Técnico integrado A+B](../../relatorios/tecnico/relatorio-tecnico.pdf),
  preservando os capítulos e resultados já produzidos.
- [Slides](../../relatorios/slides/apresentacao.pdf), com gráficos próprios
  simplificados para projeção, derivados das medianas de B.
- [Folha de rosto](../../relatorios/folha-de-rosto.pdf), uma página com todos
  os nomes/DREs na ordem enviada pelo usuário.
- [Pacote de revisão](../revisao-final/README.md): seis eixos a distribuir
  entre os colegas, roteiro de slides e checklist de postagem humana.

Não são dois relatórios técnicos: A+B compõem um técnico, e C compõe o de IA.
A prévia B e a amostra editorial são históricos/instrumentos internos.
DOC-C1/C2/C3, DOC-I2/I3 correspondem à produção; DOC-R1 e aprovação/postagem
de DOC-F1 permanecem humanas. Ninguém foi marcado como revisor individual.

## Proveniência e limites

`gerado/proveniencia.json` liga E01–E38 aos arquivos consultados e seus hashes.
E01–E28 são históricos; E29–E38 identificam a nova validação de hash.
`gerado/fontes.tex` é o índice incluído no PDF. Os fragmentos em
relatorios/ia/fragmentos/ têm commit, caminho, linha inicial e hash.
`bruto/snapshot-b61b87b-implementacao.tar.gz` é extraído de Git e contém o
diretório Implementacao do primeiro snapshot disponível. Não é a primeira
resposta literal do Claude, que não está disponível. Essa lacuna é explícita
no corpo do relatório, sem criação retroativa de tag ia-bruto-v1.

`PROMPTS_COMPLEMENTARES.md` contém recortes fornecidos na conversa, com
seleção datada de hoje, não uma exportação completa ou novos timestamps.
Claude/Opus 5.5 são identificação declarada em PROMPTS/POST_MORTEM; não se
alega metadado independente do provedor. Commits/squashes não são prova de
contribuição individual de cada integrante. Nenhum teste histórico virou
uma execução nova por ter sido catalogado na produção documental.

## Reprodução

Na raiz do checkout, com as dependências de relatorios/README.md:

```bash
make -C relatorios all
python3 -B scripts/verificar_entrega_documental.py --render
```

O primeiro comando compila técnico, IA, slides, amostra e capa. O segundo
reconfere inventário/fragmentos/snapshot, medianas dos gráficos, QA numérica
A/B, identificação, citações, fontes, layout e integridade do PDF durante
a leitura. Não sobrepor builds no mesmo diretório. `BUILD_DIR` diferente
permite reprodução sem compartilhar intermediários/cache TeX.

Os extratores `inventariar_frente_c.py` e `gerar_figuras_slides.py` exigem
`--saida` novo, preservando as saídas existentes. Scripts e gráficos têm
fontes editáveis; consulta de rede não é necessária para compilar/verificar.
Nenhum desses comandos roda o programa ou movimenta a tag.

Para reproduzir os 69 testes Python do motor, a variável `BUILD_DIR` deve
apontar para o build CMake com os binários compilados. Sem ela, cinco casos
de integração da CLI são pulados. Exemplo, a partir de
`PrototipoIA/Implementacao/`: `BUILD_DIR=/caminho/do/build python3 -B -m
unittest discover -s tests/python -v`.

## Publicação e revisão

O publicador preparado usa somente docs/frente-c, PR draft sobre
docs/frente-a e checkpoints #31–33/#35–36. Avisa #37 de que os materiais estão
disponíveis, sem concluir a revisão. Não fecha issues, faz merge, envia tags
ou posta no AVA. Publicação confirmada pelo usuário: [PR #41](https://github.com/Feharia/Grupo-2---Avaliacao-2---SBD---UFRJ/pull/41),
SHA `a4a3ce6`, com as cinco tarefas em Done. Comprovante em
evidencias/FRENTE-C/2026-11-29/publicacao/. O CI desse PR ainda não foi
consultado; aprovação humana permanece pendente. Não houve merge.
