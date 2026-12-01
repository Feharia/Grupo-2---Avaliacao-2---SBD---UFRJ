# Apresentação — versão preliminar completa, 01/12/2026

A produção está concluída para a entrega preliminar: **20 slides principais, 28 minutos previstos e dois de margem**, mais **cinco slides de apoio** para perguntas. As notas estão completas e acompanham a mesma fonte. O ensaio humano ainda não ocorreu; o tempo é uma previsão de roteiro, não uma duração medida. Alterações posteriores são possíveis até a apresentação de **09/12/2026**.

## Arquivos atuais e ponto de retorno

- [Apresentação para projeção/entrega](../../relatorios/slides/apresentacao.pdf).
- [Notas dos apresentadores](../../relatorios/slides/notas-apresentadores.pdf): mensagem, apoio à explicação e transição para cada slide. Não precisam ser projetadas ou entregues ao professor.
- [Fonte Beamer](../../relatorios/slides/main.tex), [tempos, propósitos e fontes por slide](../../relatorios/slides/estrutura.json) e [proveniência das sete figuras](../../relatorios/slides/figuras-preliminar/proveniencia.json).
- [M1 preservado para retorno](../../evidencias/APRESENTACAO/2026-12-01/retorno-m1-6e9973f1821d/relatorios/slides/esqueleto/apresentacao-esqueleto.pdf), [manifesto](../../evidencias/APRESENTACAO/2026-12-01/retorno-m1-6e9973f1821d/manifesto.json) e [ponteiro do congelamento](../../evidencias/APRESENTACAO/2026-12-01/PONTO_DE_RETORNO_M1.json).

O ponto de retorno guarda fontes, PDFs e hashes do estado aprovado, inclusive arquivos locais não commitados. Não é um commit/tag. Seu conteúdo não deve ser sobrescrito. Para retomar M1, consultar a cópia em outra pasta; restaurar arquivos sobre a versão nova só com intenção explícita, preservando antes os dois estados. O esqueleto continua acessível separadamente em `relatorios/slides/esqueleto/`.

## Sequência e mensagens

| Slide | Intervalo | Conteúdo e visual | Mensagem para a fala |
|---|---|---|---|
| 1 | 0:00–0:30 | Pergunta central, integrantes e versão | Escolher configurações físicas pelo custo de E/S. |
| 2 | 0:30–1:30 | Requisito → decisão → evidência | Blocos, memória e comparações têm contratos verificáveis. |
| 3 | 1:30–3:00 | Fluxo do desenvolvimento | Protótipo assistido, revisão, regressões e decisões humanas. |
| 4 | 3:00–4:30 | Quatro camadas e busca por DRE | Responsabilidades e distinção entre requisição, hit e leitura. |
| 5 | 4:30–6:15 | Página, slots e RID | Layout determina capacidade; compactação preserva slots. |
| 6 | 6:15–8:00 | Barra de orçamento BNL | M inclui dados, índices e auxiliares; não representa RSS. |
| 7 | 8:00–9:15 | Propriedades e oráculos | Correção de tuplas, invariantes e limites exigem testes distintos. |
| 8 | 9:15–10:45 | B+ antes/depois | Uma árvore pode devolver tuplas e ainda violar ocupação. |
| 9 | 10:45–12:00 | CI bloqueante e alertas de E/S | Aumento de custo precisa de investigação; não é reprovação automática. |
| 10 | 12:00–13:30 | Portes, matriz e fatores | Mesmos dados e configurações explícitas; medições não são configurações. |
| 11 | 13:30–15:00 | T=R+W e janela de medição | Conta-se arquivo↔buffer, incluindo temporários; carga/flush são separados. |
| 12 | 15:00–16:00 | Leituras/escritas do par pequeno | Ordenar pode gerar custo desnecessário quando uma entrada cabe. |
| 13 | 16:00–18:00 | Junção grande, três organizações | Particionamento favorece Heap; ordem utilizável favorece Sort-Merge. |
| 14 | 18:00–20:00 | Faixas de CR contra scan | Dispersão de RIDs pode fazer índice perder em faixa ampla. |
| 15 | 20:00–21:30 | Chunk 16/26 no BNL | Menos passagens reduzem leituras; LRU/MRU empatam na prática em 26. |
| 16 | 21:30–22:30 | M=2/4/8, LRU/MRU | Orçamento e política interagem; ganho da B+ não é constante. |
| 17 | 22:30–24:00 | Hash anterior, candidato e B+ | Uma alteração pequena de dispersão muda uma recomendação neste domínio. |
| 18 | 24:00–25:00 | Estimativa contra medição | Árvore completa do modelo difere do particionamento adaptativo. |
| 19 | 25:00–26:00 | Ocupação antes/depois | Comprimento lógico constante pode ocultar consumo de páginas reservadas. |
| 20 | 26:00–28:00 | Recomendações condicionais | Escolher organização, algoritmo e memória em conjunto. |

Os apoios A1–A5 cobrem parâmetros/matriz, custos completos da junção grande, testes/estresse, versões/reprodução e referências. Não entram nos 28 minutos. A exposição pode terminar no slide 20 e os apoios ser abertos apenas quando uma pergunta os exigir.

## Divisão sugerida entre seis apresentadores

Sem atribuir nomes ou presumir contribuições individuais, uma divisão por continuidade é: slides 1–3 (3 min), 4–6 (5 min), 7–9 (4 min), 10–12 (4 min), 13–16 (6 min 30 s) e 17–20 (5 min 30 s). A quinta fala concentra discussão gráfica; a primeira pode assumir a abertura das perguntas. O grupo pode redistribuir as falas no ensaio, preservando transições e duração total.

## Uso das notas e revisão até 09/12

Ler as notas para compreender o mecanismo e as qualificações de cada figura; não decorar todos os números. Na projeção, destacar a comparação que sustenta a mensagem e então explicar a causa. Se faltar uma palavra ou valor, os rótulos, tabelas e frases centrais permitem recuperar a sequência.

No primeiro ensaio, conferir visibilidade no projetor, nomes/DREs, ritmo das trocas e tempo total. Se passar de 28 minutos, reduzir repetição na fala e detalhes dos apoios antes de comprimir conteúdo ou fonte. Não há produção visual ou seção textual pendente nesta versão; ensaio e apontamentos humanos orientam refinamentos posteriores.

## Cuidados de interpretação

- Referência `d95acc6`, estudos de sensibilidade e candidato `d95acc6+hash-1fe318d6ce92` têm identificação própria. A execução é identificada por base+hash de patch; o código equivalente foi registrado em `3828e21`. Não combinar ganhos de estudos distintos.
- M é a reserva de trabalho declarada; não RSS. Cache extra fora da reserva alteraria a comparação. As áreas físicas do buffer não são um orçamento adicional gratuito da consulta.
- R/W são transferências de blocos entre arquivo e buffer. Não chamar de I/O físico do SSD nem inferir aceleração temporal de redução de blocos.
- No CI, correção e protocolo bloqueiam; aumento de E/S alerta. O candidato tem evidência local, sem novo CI remoto atribuído a ele.
- 119 C++ e 69 Python pertencem ao candidato; LSan teve controles complementares fora do CI. Não declarar cobertura percentual ou prova universal.
- Figura de junção e de faixa usa eixo log10; barras partem de zero. Medianas vêm dos CSVs preservados. Não são intervalos de confiança; amplitude/repetições estão nos relatórios.
- O estudo de memória usa os mesmos três lotes de mil chaves em M=2/4/8. Segmentos unem condições medidas, sem previsão de condições novas.
- 43021 versus 43020 é empate prático, não evidência relevante de superioridade de política.
- Curso 50%: a comparação Hash375/B+477 pressupõe fill 0,7 na B+ e inclui diferença de densidade. Não generalizar para B+ densa; 324/fill1 não é medição incorporada.
- Duas seletividades não estabelecem um limiar exato. Recomendação depende da carga/distribuição avaliada; manutenção e tempo têm limites explícitos.

## Reprodução e conferência

```bash
make -C relatorios slides slides-notas
python3 -B scripts/verificar_apresentacao.py --saida /tmp/cbd-apresentacao-QA-NOVO --render
```

O destino do verificador deve ser novo. Ele confere dados, regeneração das figuras, parâmetros do roteiro, PDFs, fontes embutidas, limites de texto e integridade do retorno M1. A inspeção visual também é necessária. A compilação não copia automaticamente PDFs para entrega; depois da conferência, sincronizar `build/slides/main.pdf` e `build/slides-notas/notas.pdf` com as cópias acima.

Não há execução do motor nesta produção. Geração isolada das figuras: `python3 -B scripts/gerar_figuras_apresentacao.py --saida DIRETORIO_NOVO`; validação dos hashes: `make -C relatorios verificar-figuras-slides`. GNUplot, LuaLaTeX/Beamer e Poppler já estavam disponíveis; não foram instaladas skills nem dependências externas nesta etapa.

## Referências de produção e revisão

A escolha aprovada foi aproveitar seletivamente os guias, sem instalar conjuntos completos: [Orchestra — narrativa e exposição](https://github.com/Orchestra-Research/AI-Research-SKILLs/tree/main/20-ml-paper-writing/presenting-conference-talks), [K-Dense — figuras e slides científicos](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/scientific-slides) e [Noi1r — verificações Beamer](https://github.com/Noi1r/beamer-skill). A avaliação crítica e os limites estão em [AVALIACAO_SKILLS_SLIDES_2026-12-01.json](AVALIACAO_SKILLS_SLIDES_2026-12-01.json).

Aplicadas nesta produção: `pdf` para inspeção das páginas renderizadas; `scientific-visualization` para unidades, escalas, redundância visual e proveniência; `verification-before-completion` para evidências antes da conclusão. O problema de formatação de rótulos no GNUplot foi isolado antes da correção, seguindo `systematic-debugging`. O artigo de Kassis et al. está creditado no apoio A5; não se presume eficácia das skills. Os dados e as afirmações continuam subordinados ao enunciado e às evidências reais do projeto.
