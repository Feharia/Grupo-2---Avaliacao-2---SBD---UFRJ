# Frente B — experimentação

Escolhida pelo Codex da conversa que preparou este pacote. Leia README e
contrato comum. Entrega: parte experimental completa do relatório técnico,
com modelos, tabelas, gráficos, discussão e recomendações.

## Entrada seletiva

- `evidencias/CONGELAMENTO/2026-11-27-entrega/{README.md,aceitacao.json}` e
  CSVs de `full/`: resultados, convergência, métodos, parâmetros, configurações,
  estatísticas, ocupação, caminhos e constantes.
- `analise/entrega-2026-11-27/{README.md,ANALISE.md,VALIDACAO.md}`, validacao.json
  e proveniência dos derivados; scripts em `scripts/analisar_experimentos.py`
  e `scripts/verificar_analise.py`. Já existem 12 figuras provisórias.
- Código congelado das estimativas/algoritmos/monitor e estatísticas somente
  nos pontos necessários para conferir parâmetros e fronteiras. Perfil B
  do guia de referências. Não refazer a rodada por padrão.

## Caminho e entrega

- DOC-B1: documentar carga/configurações, validade, oráculo, unidades, fases,
  repetições, coortes, agregação e ameaças à validade.
- DOC-B2: conferir modelos/hipóteses, produzir tabelas/figuras finais e
  explicar maiores discrepâncias sem calibrar fórmulas artificialmente.
- DOC-B3: redigir resultados por pergunta, interpretação e recomendações
  limitadas às configurações avaliadas.

LaTeX: `relatorios/tecnico/secoes/b-metodologia.tex`, `b-modelos.tex`,
`b-resultados.tex`, `b-conclusoes.tex`. Preservar `gerado/` provisório;
novas figuras finais podem ter diretório novo em `analise/entrega-2026-11-27/`.
Usar fontes e dimensões finais compatíveis com largura útil ~160 mm.

## Cuidados e aceite

LRU/MRU: 297 pares/84 casos; delta é mediana(MRU−LRU) / mediana(LRU).
Comparação pontual entre caminhos usa três lotes comuns a todos os caminhos
E políticas; as coortes não são intercambiáveis. Contagens pontuais são por
lote. Não chamar diferenças de medianas independentes de comparação pareada.
Zero, N/A e ausente são diferentes. Tempo é complementar; não criar testes
inferenciais/curvas de escalabilidade sem necessidade e suporte dos dados.

Todo gráfico precisa de pergunta, unidade/fase, casos/n, agregação,
legenda autossuficiente e dados/script de origem. Diferenciar leituras e
escritas e evitar cor como único código. Medição não prova a causa de um
desvio: separar hipótese, evidência e limitação. Validar cálculos e inspecionar
figuras finais. Encontro com A: definições/integração; com C: evidências dos
trade-offs. Entregar conteúdo pronto para inclusão, com arquivos reproduzíveis.
