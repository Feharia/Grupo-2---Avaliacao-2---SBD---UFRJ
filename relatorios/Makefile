PYTHON ?= python3
LATEXMK ?= latexmk
BUILD_DIR ?= build
export TEXMFCACHE := $(abspath $(BUILD_DIR)/tex-cache)
export TEXMFVAR := $(abspath $(BUILD_DIR)/tex-cache)

DOTS := $(wildcard tecnico/figuras/a-*.dot)
PDFS := $(DOTS:.dot=.pdf)
SVGS := $(DOTS:.dot=.svg)
PNGS := $(DOTS:.dot=.png)
BIBS := $(sort $(wildcard compartilhado/propostas-*.bib))

.PHONY: all tecnico exemplo ia slides slides-notas slides-esqueleto verificar-figuras-slides capa figuras verificar verificar-todos
all: tecnico ia slides exemplo capa

figuras: $(PDFS) $(SVGS) $(PNGS)
tecnico/figuras/%.pdf: tecnico/figuras/%.dot
	dot -Tpdf $< -o $@
tecnico/figuras/%.svg: tecnico/figuras/%.dot
	dot -Tsvg $< -o $@
tecnico/figuras/%.png: tecnico/figuras/%.dot
	dot -Tpng $< -o $@

compartilhado/referencias.bib: $(BIBS)
	$(PYTHON) ../scripts/consolidar_bibliografia.py --saida $@ $(BIBS)

tecnico: figuras compartilhado/referencias.bib
	mkdir -p $(BUILD_DIR)/tecnico $(TEXMFCACHE)
	$(LATEXMK) -norc -lualatex -halt-on-error -interaction=nonstopmode -outdir=$(BUILD_DIR)/tecnico tecnico/main.tex

exemplo: figuras compartilhado/referencias.bib
	mkdir -p $(BUILD_DIR)/exemplo $(TEXMFCACHE)
	$(LATEXMK) -norc -lualatex -halt-on-error -interaction=nonstopmode -outdir=$(BUILD_DIR)/exemplo exemplo/main.tex

ia: compartilhado/referencias.bib
	test -f ia/main.tex
	mkdir -p $(BUILD_DIR)/ia $(TEXMFCACHE)
	$(LATEXMK) -norc -lualatex -halt-on-error -interaction=nonstopmode -outdir=$(BUILD_DIR)/ia ia/main.tex

verificar-figuras-slides:
	$(PYTHON) -B ../scripts/gerar_figuras_apresentacao.py --verificar slides/figuras-preliminar

slides: verificar-figuras-slides
	mkdir -p $(BUILD_DIR)/slides $(TEXMFCACHE)
	$(LATEXMK) -norc -lualatex -halt-on-error -interaction=nonstopmode -outdir=$(BUILD_DIR)/slides slides/main.tex

slides-notas: verificar-figuras-slides
	mkdir -p $(BUILD_DIR)/slides-notas $(TEXMFCACHE)
	$(LATEXMK) -norc -lualatex -halt-on-error -interaction=nonstopmode -outdir=$(BUILD_DIR)/slides-notas slides/notas.tex

# Marco de avaliação independente da apresentação anterior congelada.
slides-esqueleto:
	mkdir -p $(BUILD_DIR)/slides-esqueleto $(TEXMFCACHE)
	$(LATEXMK) -norc -lualatex -halt-on-error -interaction=nonstopmode -outdir=$(BUILD_DIR)/slides-esqueleto slides/esqueleto/main.tex

capa: tecnico
	mkdir -p $(BUILD_DIR)/capa
	pdfseparate -f 1 -l 1 $(BUILD_DIR)/tecnico/main.pdf $(BUILD_DIR)/capa/folha-%d.pdf
	mv $(BUILD_DIR)/capa/folha-1.pdf $(BUILD_DIR)/capa/main.pdf

verificar: tecnico exemplo
	$(PYTHON) -B ../scripts/verificar_relatorio_tecnico.py --build-dir $(BUILD_DIR)

verificar-todos: all
	$(PYTHON) -B ../scripts/verificar_entrega_documental.py --build-dir $(BUILD_DIR)
