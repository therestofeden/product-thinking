# Sports Narrowcasting: A Ten-Year Retrospective Analysis

**Read it:** [on GitHub](sports-narrowcasting-retrospective.md) · [as a PDF](Sports-Narrowcasting-Ten-Year-Retrospective.pdf)

In 2016 my bachelor thesis made two bets on live sport. This paper checks them ten years later. Both were half right.

| What I claimed in 2016 | By 2026 |
|---|---|
| Live sport moves from broadcasting to narrowcasting | **Half right.** It is delivered and sold in new ways, but most people still buy bundles and watch the biggest games live on a television. |
| Streaming services and tech giants buy the rights and pay for them with advertising | **Half right.** They became major buyers, and Amazon sells its games with its own customer data. But advertising covers less than half of the fee, and the games are not free. |

I used Claude, an AI model, to search for evidence, run the analyses, review drafts and help write the text. Many figures are trade estimates, company claims or my own arithmetic. The text says which, and Section 7 lists the main weaknesses.

## Rebuild

From this folder, with Python 3, pandas, matplotlib and LaTeX:

```
python3 figures/make_figures.py
latexmk -pdf paper.tex
```

## What is here

- `sports-narrowcasting-retrospective.md`: the paper, readable on GitHub.
- `Sports-Narrowcasting-Ten-Year-Retrospective.pdf`: the same paper as a PDF, built from `paper.tex` and `references.bib`.
- `figures/`: the six charts and the script that draws them.
- `data/charts/`: the chart data. `02_rights_share_by_buyer_type.csv` lists every rights fee behind the tech firms' share, with its source.
- `data/oos/`: the Google Trends results behind Figure 5.
- `data/rights_real_terms.csv`: rights fees in 2026 prices.
