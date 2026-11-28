# Revisão independente do publicador

Revisor separado, somente leitura, via skill requesting-code-review.
Escopo: guias/catálogo, gh 2.45, retomada, preservação de progresso e congelamento.

Achados reproduzidos e corrigidos:

1. Dois IDs podiam apontar para uma issue quando título e marcador divergiam;
   rejeição anterior às mutações e regressão acrescentadas.
2. Reexecução no mesmo diretório apagava a fotografia antes.json; a original
   é preservada e retomadas geram outras fotografias.
3. push.followTags=true enviava tags alcançáveis apesar do refspec explícito;
   --no-follow-tags e regressão com Git local real corrigem a operação.

Verificação do revisor após as correções: 11 testes passaram, sem achado
acionável restante nesse escopo. Flags presentes no gh 2.45 e referências
locais conferidas. Integração com API real continua pendente.
