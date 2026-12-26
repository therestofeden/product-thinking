#!/bin/sh
# Rebuild figures, PDF and Markdown. Run from the paper folder.
set -e
python3 scripts/chip_shares.py
python3 figures/make_figures.py
pdflatex -interaction=nonstopmode paper.tex > build.log
bibtex paper >> build.log
pdflatex -interaction=nonstopmode paper.tex >> build.log
pdflatex -interaction=nonstopmode paper.tex >> build.log
python3 scripts/make_markdown.py
