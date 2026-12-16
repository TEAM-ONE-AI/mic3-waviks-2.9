PY ?= python

.PHONY: test run report

test:
	pytest -q

run:
	$(PY) -m mic3.cli --download-movies

report:
	cd report && pdflatex -interaction=nonstopmode summary.tex && pdflatex -interaction=nonstopmode summary.tex
