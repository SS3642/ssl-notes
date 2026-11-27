# Build targets for the SSL Handbook repo.
.PHONY: all pdf chapters notebooks clean

all: pdf chapters notebooks

pdf:
	cd latex && latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
	cp latex/main.pdf pdf/SSL-Handbook.pdf

chapters: pdf
	python scripts/split_chapters.py

notebooks:
	python scripts/build_notebooks.py

clean:
	cd latex && latexmk -C main.tex
