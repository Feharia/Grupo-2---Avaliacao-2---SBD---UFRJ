# Consulta seletiva e rastreabilidade das referências

O enunciado e o código congelado determinam os requisitos e fatos.
Literatura orienta a organização; não descreve a implementação por analogia.
Normas/livros do pacote externo não foram adicionados ao Git.

| Referência | Recorte utilizado e efeito verificável |
|---|---|
| Enunciado revisado | Leitura integral; §§2–4/7.2 guiam o mapa de escolhas; §§5–6 ligados à parte B |
| Views and Beyond, 2ª edição | Vistas selecionadas, interfaces, relações e justificativas; mapa de módulos, dados, formato e execução, sem reproduzir todos os estilos |
| ISO/IEC/IEEE 42010:2022 | Contexto conceitual do plano aprovado; texto integral não disponível/verificado. Não se afirma conformidade normativa |
| arc42 | Referência complementar de contexto/blocos/conceitos/decisões; não gerou outro documento arquitetural paralelo |
| SQLite Architecture | Exemplo primário de delimitação de componentes; contrastado com a ausência de parser/VM no nosso código |
| SQLite File Format | Exemplo de apresentação separada de cabeçalho, página e registro; nosso formato é definido pelos nossos headers, sem importar o formato SQLite |
| NASA Software Test Report | §1: resultados, limitações, versão e evidências; §4: adaptação proporcional a projetos pequenos. Sintetizado no capítulo de testes |
| Google Technical Writing | Audiência e informação necessária para leitura: professor e integrantes; sem introdução genérica ou catálogo de toda classe |
| Referências de B | Preservadas, sem nova calibração de equações ou análise inferencial |

Metadados de Views and Beyond conferidos no catálogo primário do SEI:
https://www.sei.cmu.edu/library/documenting-software-architectures-views-and-beyond-second-edition/
Autores, 2ª edição, ISBN 9780321552686 e publicação em outubro de 2010.
O PDF parcial fornecido tem aviso de copyright 2011 e primeira impressão em
outubro de 2010; a bibliografia segue a data de publicação do catálogo.
O recorte local contém 93 páginas; não se alega consulta à edição integral.

NASA: o primeiro endereço tentado para SWE-104/Results estava incorreto.
O arquivo local SWE-104 é Test Plan. A referência efetivamente usada é
STR — Software Test Report, Ver D, recuperada na fonte oficial:
https://swehb.nasa.gov/spaces/SWEHBVD/pages/140640609/STR%2B-%2BSoftware%2BTest%2BReport
Não se atribuiu o título errado à referência bibliográfica.

SQLite: páginas primárias `https://www.sqlite.org/arch.html` e
`https://www.sqlite.org/fileformat.html` consultadas. Os diagramas produzidos
são próprios, baseados no código do grupo; nenhum diagrama externo foi copiado.

Skills já aplicadas em B apoiam redação/inspeção. Em A foi aplicada
`uml-and-software-architecture-visualization`: mapas e fluxo em DOT, com
PDF/SVG/PNG, sem reivindicar UML formal. Suas referências adjacentes não
estão instaladas; o escopo estático foi atendido com Graphviz existente,
fontes editáveis e inspeção de rótulos/conectores. Não foram criadas skills
novas ou uma aplicação interativa. Revisão independente por
`requesting-code-review`; falha inicial da capa diagnosticada pelo log,
seguindo `systematic-debugging`. Aprovação humana permanece pendente.
