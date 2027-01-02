# Is the Internet an Oligopoly, and Why? A Seven-Year Retrospective Analysis

This folder holds a paper by Stefano Restelli (December 2026), a seven-year follow-up to his 2019 master's thesis on nudges, freedom of choice and the "internet oligopoly". It asks how concentrated digital markets are and how long their leaders stay first, and why, using W. Brian Arthur's theory of increasing returns set against the evidence market by market, with artificial intelligence as a test case. It includes three analyses: leader changes worldwide since 2009, national leaders in 45 countries (search, browsers, mobile systems) and 36 (messaging apps) in 2018 and now, and a difference-in-differences comparison of the EU with eight countries around the search choice screens of the Digital Markets Act. Some figures for AI come from an investor in one of the firms and from card-payment data, as marked in the text and in the Limitations section.

## Rebuild

From this folder:

```
python3 scripts/fetch_statcounter.py          # optional: downloads the StatCounter series again
python3 scripts/fetch_national.py             # optional: the same for 45 countries since 2009
python3 scripts/leader_persistence.py
python3 scripts/national_leaders.py
python3 scripts/choice_screens_did.py
python3 scripts/choice_screens_robustness.py
python3 scripts/choice_screens_extended.py
sh build.sh                                   # chip shares, figures, PDF and Markdown
```

The scripts need Python 3 with pandas, numpy, statsmodels and matplotlib. The robustness script runs 4,999 bootstrap draws and takes a few minutes. The figure script writes the PNG and PDF versions of each figure into `figures/`.

## Layout

- `paper.tex`, `references.bib`: the paper and its bibliography (author-year, natbib).
- `figures/`: the three figures (PNG and PDF) and the script that draws them.
- `scripts/`: data download, leader changes worldwide and by country, the choice-screen analysis with its robustness checks and its extension to November 2026, chip shares, and the LaTeX-to-Markdown converter.
- `data/raw/`: StatCounter monthly series by country and worldwide (each CSV has a `.url` file with its download address) and Epoch AI datasets. `data/charts/`: analysis outputs and the series behind the figures and tables, with sources in each file.
- `research/`: the research notes, which record how each source was read, and the review reports. The three `review_december_*` files (referee, fact-check, style) are the basis of the last revision; the others belong to the version before it.
- `Is-the-Internet-an-Oligopoly-Seven-Year-Retrospective.pdf`: the built paper.
- `internet-oligopoly-retrospective.md`: the same paper as Markdown, readable on GitHub.
