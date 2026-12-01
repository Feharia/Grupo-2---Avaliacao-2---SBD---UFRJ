# Revisão editorial dos exemplos de prompts

Pedido do usuário: rever a representatividade e o contexto dos exemplos do
relatório de IA. A publicação anterior está no commit a4a3ce6, PR #41.
Esta revisão é local; nenhum commit ou push foi realizado nesta etapa.

## Alterações

- Exemplos principais: diagnóstico inicial completo e procedimento de
  regressão do PR #19, com contexto, limites e critérios verificáveis.
- Critérios específicos de independência dos esperados e comparação de
  desempenho acompanhados dos resultados/localizadores correspondentes.
- Oito registros de E01 mantidos literais e na mesma ordem, em tabela
  cronológica com contexto resumido do próprio documento. Respostas de
  continuidade deixam de receber destaque individual como prompts-chave.
- Citação sobre independência abreviada com `[...]`; o trecho completo
  permanece em PROMPTS_COMPLEMENTARES.md. Não foi criada nova fala histórica.
- Distinção entre a sessão histórica, a geração do protótipo no pedido 4
  e os pedidos posteriores 5–8. Ausência da primeira resposta literal
  integral permanece explícita.

Fontes anteriores do apêndice preservadas nesta pasta; a versão publicada
inteira continua no Git em a4a3ce6. PrototipoIA/Implementacao/PROMPTS.md,
snapshots, dados experimentais e resultados dos casos não foram alterados.

## Conferência

Revisor independente conferiu citações, contextos e atribuições contra as
fontes locais. Apontou corrigir a distinção de etapas históricas e um
underscore sem escape no LaTeX; ambos ajustados. O primeiro erro de
compilação está em compilacao-erro-underscore.log. Também foi ampliada a
coluna do cabeçalho da tabela para remover um excesso de 2,57 pt, sem reduzir
fonte ou mudar margens. Gate documental e render foram repetidos.

A QA desta revisão está nesta pasta, separada das evidências da publicação
original. Testes do motor não foram reexecutados. A revisão humana final
continua pendente; a versão remota do PR #41 permanece a anteriormente enviada.

Resultado: PDF de 20 páginas; gate com 112 fontes aprovado, referências
resolvidas e fontes embutidas, sem erros de layout. Sumário (página 2) e
apêndices (15–20) inspecionados; páginas 1 e 3–14 idênticas à inspeção
anterior. `validacao.json`, `inspecao-visual.json` e `compilacao-final.log`
registram essa edição. O texto de PROMPTS.md e os resultados experimentais
continuam inalterados. O manifesto publicado a4a3ce6 permanece no Git e no
comprovante de publicação; o manifesto local foi atualizado para esta edição.
