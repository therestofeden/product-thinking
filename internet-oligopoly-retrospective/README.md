# Is the Internet an Oligopoly, and Why? A Seven-Year Retrospective Analysis

This folder holds a paper by Stefano Restelli (December 2026), a seven-year follow-up to his 2019 master's thesis on nudges, freedom of choice and the "internet oligopoly". It asks two questions the thesis raised without answering: how concentrated digital markets are and how long their leaders stay on top, and why, using W. Brian Arthur's theory of increasing returns, with artificial intelligence as a test case. It includes two analyses of StatCounter data: the persistence of market leaders since 2009, and a difference-in-differences comparison of the EU with eight countries around the choice screens of the Digital Markets Act. Market shares for AI come partly from an investor in one of the firms and from card-payment data, as marked in the text and in the Limitations section.

## Rebuild

From this folder:

```
python3 scripts/fetch_statcounter.py          # optional: downloads the StatCounter series again
python3 scripts/leader_persistence.py
python3 scripts/choice_screens_did.py
python3 scripts/choice_screens_robustness.py
python3 figures/make_figures.py
latexmk -pdf paper.tex
python3 scripts/make_markdown.py
```

The scripts need Python 3 with pandas, numpy, statsmodels and matplotlib. The robustness script runs 4,999 bootstrap draws and takes a few minutes. The figure script writes the PNG and PDF versions of each figure into `figures/`.

## Layout

- `paper.tex`, `references.bib`: the paper and its bibliography (author-year, natbib).
- `figures/`: the three figures (PNG and PDF) and the script that draws them.
- `scripts/`: data download, the leader-persistence count, the choice-screen analysis and its robustness checks, and the LaTeX-to-Markdown converter.
- `data/raw/`: StatCounter monthly series by country and worldwide (each CSV has a `.url` file with its download address) and Epoch AI datasets. `data/charts/`: analysis outputs and the series behind the figures and tables, with sources in each file.
- `research/`: the research notes and the three review reports (structure, competition economics, fact-check) on which the last revision is based. They record how each source was read.
- `Is-the-Internet-an-Oligopoly-Seven-Year-Retrospective.pdf`: the built paper.
- `internet-oligopoly-retrospective.md`: the same paper as Markdown, readable on GitHub.
