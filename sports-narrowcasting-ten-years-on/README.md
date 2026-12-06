# Sports Narrowcasting, Ten Years On: A Product Retrospective of My Bachelor Thesis

This folder holds a paper by Stefano Restelli (December 2026), a ten-year follow-up to his 2016 bachelor thesis "Sports Narrowcasting". It tests the thesis's two main claims against what happened by 2026: that live sport would move from broadcast to narrowcast, and that over-the-top platforms and large technology companies would buy the rights and pay for them with targeted advertising. Rights values, audience figures and advertising figures are partly trade estimates, company claims or the author's own arithmetic, as marked in the text and in the Limitations section.

## Rebuild

From this folder:

```
python3 figures/fig_h1.py
python3 figures/make_figures_rest.py
latexmk -pdf paper.tex
```

The scripts need Python 3 with pandas and matplotlib. They write the PNG and PDF versions of each figure into `figures/`.

## Layout

- `paper.tex`, `references.bib`: the paper and its bibliography (author-year, natbib).
- `figures/`: the six figures (PNG and PDF) and the two scripts that draw them (`fig_h1.py` for Figure 1, `make_figures_rest.py` for Figures 2 to 6).
- `data/`: the CSV and JSON files the scripts read. `data/charts/` holds the chart CSVs, `data/oos/` the Google Trends results, `data/rights_real_terms.csv` the rights series in 2026 prices. The three advertising bounds in Figure 3 are typed into the script, with sources noted there.
- `Sports-Narrowcasting-Ten-Years-On.pdf`: the built paper.
- `sports-narrowcasting-ten-years-on.md`: the same paper as Markdown, readable on GitHub.
