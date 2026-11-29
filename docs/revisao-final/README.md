# Conjunto completo para revisão humana

Os materiais desta branch documental são a versão para revisão, não uma
aprovação para postagem. O programa continua na tag entrega-programa-2026-11-27
(d95acc6); relatórios e slides foram produzidos posteriormente. Não houve merge
documental na main nesta etapa. A+B constituem **um** relatório técnico; C é
o relatório de IA. A prévia de B e a amostra editorial não são novos produtos
obrigatórios a entregar.

## Arquivos a revisar

| Produto | Arquivo na raiz deste checkout | Fontes e rastreabilidade |
|---|---|---|
| Relatório técnico | [relatorio-tecnico.pdf](../../relatorios/tecnico/relatorio-tecnico.pdf) | relatorios/tecnico/; docs/frente-a/ e docs/frente-b/ |
| Relatório de IA | [relatorio-ia.pdf](../../relatorios/ia/relatorio-ia.pdf) | relatorios/ia/; docs/frente-c/ |
| Apresentação | [apresentacao.pdf](../../relatorios/slides/apresentacao.pdf) | relatorios/slides/; roteiro abaixo |
| Folha de rosto individual | [folha-de-rosto.pdf](../../relatorios/folha-de-rosto.pdf) | Primeira página do técnico; seis integrantes/DREs |
| Registro histórico obrigatório | [POST_MORTEM.md](../../POST_MORTEM.md) | Raiz, adições preservadas |
| Dados e código | docs/ENTREGA_PROGRAMA.md; evidencias/CONGELAMENTO/ | Código da tag; resultados oficiais e scripts |

As branches de coordenação, B, A e C são encadeadas. Esta branch já contém
os produtos anteriores. A integração remota/merge será uma etapa separada,
com instrução do usuário; não escolher só main para procurar material ainda
publicado em PR. Use o SHA da publicação para manter links estáveis.

## Seis eixos, com produção já concluída

O usuário informou que seus colegas assumirão também a parte de revisão que
era dele. Os seis eixos abaixo não exigem seis revisores diferentes: distribuam
entre os colegas, sem atribuição automática de nomes ou declaração de revisão
concluída. Não há capítulo a redigir antes de começar.

| Eixo | Conferência concreta | Onde começar |
|---|---|---|
| R1 — editorial e entrega | Nomes/DREs/ordem, sumário, figuras, tabelas, fontes, unidades e legibilidade dos três PDFs | Capas e índices; checklist de postagem |
| R2 — arquitetura | Conferir quatro camadas, layout, B+/Hash, RIDs/ownership, catálogo e decisões contra a tag | Técnico, capítulos A e mapa docs/frente-a/RASTREABILIDADE.csv |
| R3 — método/modelos | M inclui índices; fronteiras; repetições/lotes; parâmetros e custos; não confundir I/O com SSD | Técnico, metodologia/modelos; dados brutos |
| R4 — resultados | Conferir totais, seletividade efetiva, N/A/ausências, estimado/medido e alcance das recomendações | Técnico, resultados e apêndice; oito figuras completas |
| R5 — testes/estresse | Distinguir testes executados/existentes, CTest/casos, oráculos, memória e LSan | Técnico, validação; IA, casos e bateria; logs E03–E18 |
| R6 — IA e apresentação | Confirmar prompts, baseline, fragmentos, refatorações, autoria e limitações; ensaiar explicação dos slides | IA completo; PROMPTS.md; POST_MORTEM; ROTEIRO_SLIDES.md |

## Como devolver os apontamentos

Anotem no formato abaixo, com página impressa e também número do PDF se
forem diferentes. Um comentário deve identificar uma afirmação verificável.

```text
Produto / página / seção, figura ou tabela:
Afirmação ou problema observado:
Evidência ou requisito para comparação:
Correção proposta ou dúvida:
Revisor / eixo:
Prioridade: bloqueia entrega | factual | legibilidade | sugestão
```

Usem a issue DOC-R1/#37 para consolidar apontamentos, sem substituir seu corpo.
O estado atual é **revisão humana pendente**. Correções cabem às IAs sob
direção do usuário; a aprovação será explicitamente registrada após tratamento
dos apontamentos. Quantidade de páginas, checks verdes e revisão de IA não
substituem essa aprovação.

## Pontos que precisam ser entendidos na defesa

1. b61b87b é o primeiro snapshot preservado, não a primeira resposta literal.
2. M é a reserva da operação, não a memória total/RSS do processo.
3. SQLite integral foi contagem/checksum; tuplas completas no perfil reduzido.
4. Comparações antes/depois de versões e entre configurações são experimentos distintos.
5. Correções podem aumentar E/S/tempo. Os 29 alertas do PR 19 foram mantidos.
6. Há sete grupos sem convergência temporal; E/S convergiu em todos.
7. NATURAL JOIN tem a interpretação explícita PK/FK/concatenação documentada.
8. LSan não validado; sem alegação de cobertura percentual ou correção universal.

## Verificação interna e reprodução

`make -C relatorios verificar-todos` recompila e confere os documentos sem
executar o motor. A evidência desta produção está em
evidencias/FRENTE-C/2026-11-29/. O relatório técnico preserva os resultados
e fontes de A/B. Novas medições ou correções do programa não são realizadas
para facilitar o fechamento documental.
