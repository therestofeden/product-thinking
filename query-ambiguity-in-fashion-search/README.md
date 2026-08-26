# Query Ambiguity in Fashion Search

*Do people even agree on what "sneakers" means? 81 participants, 6,105 binary judgements, seven fashion queries — and what the answer implies for ad candidate retrieval.*

Search engines assume a query like `sneakers` or `casual top` denotes a well-defined set of products. This study tests that assumption directly: participants were shown the same 15 items per query and asked, item by item, whether it matched the term.

Six of the seven queries came back below κ = 0.4 — fair-or-worse inter-rater agreement. The two worst, `sneakers` (κ = 0.054) and `casual top` (κ = 0.115), are statistically indistinguishable from people clicking at random. Up to 11 of 15 items per query sit in the high-entropy contested zone.

The paper also asks the harder question — what *else* could produce numbers like these — by simulating four generative worlds matched to the study design and checking which ones the observed κ values are consistent with.

## Read it

- **[Markdown version](query-ambiguity-in-fashion-search.md)** — renders inline on GitHub
- **[PDF version](Query-Ambiguity-in-Fashion-Search.pdf)** — typeset for reading and download

Both contain identical content. `paper.tex` is the LaTeX source the PDF is built from (`xelatex paper.tex`).

## A note on naming

This is a public version of an internal document. The retail media network it was written for is referred to throughout as **the ad platform**, and the e-commerce retailer operating it as **the Publisher**. No findings, figures, or arguments have been altered.

---

*Stefano Restelli*
