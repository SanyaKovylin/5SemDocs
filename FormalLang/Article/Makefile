# Сборка конспектов в папку build/

PDFS := build/parity_games_brief.pdf build/parity_games_detailed.pdf

.PHONY: all brief detailed clean tree

all: $(PDFS)

brief: build/parity_games_brief.pdf

detailed: build/parity_games_detailed.pdf

build/%.pdf: src/%.tex
	mkdir -p build/logs
	cd build && pdflatex -interaction=nonstopmode -halt-on-error ../$<
	cd build && pdflatex -interaction=nonstopmode -halt-on-error ../$<

clean:
	rm -f build/*.aux build/*.log build/*.out build/*.toc
	rm -f build/logs/*.log

tree:
	@find . -maxdepth 3 -not -path './.git' -not -path './.git/*' -print | sort
