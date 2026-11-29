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

.PHONY: all tecnico exemplo ia figuras verificar
all: tecnico exemplo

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

verificar: tecnico exemplo
	$(PYTHON) -B ../scripts/verificar_relatorio_tecnico.py --build-dir $(BUILD_DIR)
