EXAMPLE := examples/sorting-lab
IMAGES  := docs/images

# The example loads the style from the repository root.
export TEXINPUTS := $(CURDIR):

.PHONY: all example screenshots structure check-structure clean

all: screenshots

example: $(EXAMPLE)/main.pdf

$(EXAMPLE)/main.pdf: $(EXAMPLE)/main.tex vntu-report.sty
	cd $(EXAMPLE) && latexmk -xelatex -interaction=nonstopmode main.tex

# Whole pages, not crops: title, contents, text and code.
screenshots: $(EXAMPLE)/main.pdf
	mkdir -p $(IMAGES)
	pdftoppm -r 90 -png -singlefile -f 1 -l 1 $< $(IMAGES)/title
	pdftoppm -r 90 -png -singlefile -f 2 -l 2 $< $(IMAGES)/contents
	pdftoppm -r 90 -png -singlefile -f 3 -l 3 $< $(IMAGES)/text
	pdftoppm -r 90 -png -singlefile -f 4 -l 4 $< $(IMAGES)/code

# vntu-structure.sty is generated from data/structure.toml and committed, so
# users do not need Python. Run this after editing the data file.
structure:
	python3 scripts/gen_structure.py

check-structure:
	python3 scripts/gen_structure.py --check

clean:
	cd $(EXAMPLE) && latexmk -c
