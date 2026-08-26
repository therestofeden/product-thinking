# Query Ambiguity in Fashion Search for Ad Platform Candidate Retrieval

**Author:** Stefano Restelli — Senior Product Manager, Zalando

## Abstract

Search queries in a fashion e-commerce platform come with the implicit assumption that a term like "sneakers" or "casual top" denotes a well-defined set of products.

We test this assumption empirically. In a labelling survey experiment, 81 participants each judged the same 15 items per query across 7 common fashion search terms, yielding 6,105 binary relevance judgements.
We measure inter-rater agreement using Fleiss' Kappa, per-item decision entropy, and distributional divergence (KS distance vs. Uniform).

Results show that 6 of 7 queries produce κ < 0.4 (fair-or-worse agreement), with the most ambiguous queries, "sneakers" (κ = 0.054) and "casual top" (κ = 0.115) , being indistinguishable from chance.
Up to 11 of 15 items per query fall within the high-entropy contested zone (H > 0.8 bits), indicating that disagreement is pervasive rather than confined to a few edge cases.

The Publisher's data further corroborates these metrics as [published research on relevance assessment][1] indicates human-to-human consensus of approximately 60% using a three-point scale across 20,000 professionally annotated pairs. Notably, agreement decreases significantly for style-register queries, something observed in our experiment as well.

These observations align with the hypothesis that a singular retrieval result set cannot fulfill the requirements of all users for common fashion queries; this justifies strategies centered on personalization, diversification, and uncertainty-aware evaluation. We must acknowledge a critical methodological caveat: because the 15 items per query were manually curated rather than sampled via probability from the broader retrieval population, low agreement could potentially reflect a sampling artifact where the curator selected primarily borderline cases.

We conclude that this evidence, while incomplete and not definitive, suggest that ad candidate retrieval systems can - in some context - transition from aggregate relevance models toward strategies emphasizing diversification, personalization, and the explicit modeling of semantic uncertainty to mitigate the structural limitations of query fuzziness; justifying our ad platform's ad candidate retrieval project.

## The Research Question

> When multiple people see the same set of products do they have the same or similar definition of what they are looking at? To which extent do they agree?

Depending on system design, this is a core question for any search or recommender systems that retrieve candidate items from a textual query. If users share a common understanding of what fits a label, the system's role simplifies to learning that common mapping. However, if interpretations diverge, for instance, if "sneakers" signifies different items to different individuals, the retrieval task becomes substantially more complex: the engine must then incorporate personalization, employ diversification strategies, or explicitly account for semantic uncertainty (potentially leveraging advertising to explore these boundaries, an approach currently pursued at the ad platform).

## The Experiment

### Setup

We designed a game where participants were shown 15 product images and asked a simple yes/no question: *"Is this item a [query]?"* for each product. Seven queries were tested:

![Study entry screen: participants enter a name or alias and country before starting a run of five questions.](figures/fig0-game-start.png)

| Query ID | Query label |
|---|---|
| q1 | white shoes |
| q2 | sneakers |
| q3 | coat |
| q4 | casual top |
| q5 | formal shoes |
| q6 | red |
| q7 | oversized |

Every participant saw the **same 15 items per query**, making direct cross-person comparison valid.

![Question screen for the query "red": participants select all items they consider red from a 15-item grid.](figures/fig0-question-red.png)

![Question screen for the query "oversized": participants select all items they would expect to find after searching for "oversized".](figures/fig0-question-oversized.png)

### Data

- **81 unique participants**
- **6,105 individual item judgements** (player × item × question)
- **105 unique items** across all 7 queries (15 per query)
- Each item received between 54–63 independent binary judgements

### What we measured

For each query, we computed four complementary metrics that together paint a complete picture of ambiguity. Each metric answers a different question about the data.

## The Metrics and Results

### 1. Fleiss' Kappa (κ): The Core Metric

**What it is:** A statistical measure of inter-rater agreement that corrects for chance. It answers the question: *"After subtracting the agreement we'd expect from people clicking randomly, how much do they actually coordinate?"*

**The formula (simplified):**

```
κ = (observed agreement − chance agreement) / (perfect agreement − chance agreement)
```

**Why we need chance correction:**

In binary annotation tasks, raw agreement metrics are susceptible to the base rate effect, where the observed agreement is inflated by the marginal distribution of the labels rather than true inter-rater consistency. In tasks with higher selection rates, stochastic behavior inevitably yields a baseline of expected agreement. Fleiss' Kappa corrects for this by normalizing the observed agreement against the agreement expected by chance under the null hypothesis of random assignment. Consequently, it isolates systematic consensus from spurious, coincidental agreement, providing a more rigorous metric of the reliability of the underlying conceptual mapping.

In other words, Imagine a query where players collectively select about 50% of items. Even if everyone clicked randomly, you'd see ~50% overlap between any two players just by chance. Raw agreement is misleading, Kappa strips out that statistical noise and measures only the *genuine* coordination.

**How to read it:**

| κ value | What it means | In plain language |
|---|---|---|
| < 0 | Worse than random | People are *actively disagreeing*, one person's "yes" is consistently another's "no" |
| 0 – 0.20 | Slight agreement | Barely better than flipping coins |
| 0.21 – 0.40 | Fair agreement | Some shared notion exists, but boundaries are very fuzzy |
| 0.41 – 0.60 | Moderate agreement | A reasonably shared concept, though edge cases are common |
| 0.61 – 0.80 | Substantial agreement | People mostly agree; disagreements are rare and at the margins |
| 0.81 – 1.00 | Near-perfect | Everyone has the same mental model |

**Our results:**

![Inter-Rater Agreement per Query](figures/fig1-kappa-per-query.png)

*Figure 1. Inter-Rater Agreement per Query*

**Key Finding:** Inter-rater agreement for six of the seven evaluated queries remained below κ = 0.4. Notably, for the query "sneakers" (κ = 0.054), participant classifications were statistically indistinguishable from random selection, demonstrating a lack of consensus regarding a shared conceptual definition among respondents.

### 2. Selection Rate (p)

- **What it is:** The simplest metric, just the fraction of participants who selected a given item.
- **Example:** If 44 out of 60 players said item X is a "sneaker", then p = 44/60 = 0.73.
- **What it tells you:** The *direction* of the majority opinion. Is this item mostly considered "in" (p close to 1) or mostly "out" (p close to 0)?
- **What it doesn't tell you:** How *confident* we should be in that majority. An item at p = 0.73 looks like a clear "yes", but 27% of people disagree. Is that a lot? That's what the next metric answers.

What we did: for each query, this chart shows how the 15 items' selection rates (p) are distributed across players. Each dot is one item; the violin shape shows the density of items at each rate.

- A wide violin centred near p = 0.5 (the red dashed line) means most items are ambiguous and players were split on nearly everything
- A narrow violin at either extreme means items cleanly sorted into "yes" and "no" buckets. Here players agreed, even if they disagreed on exactly where the boundary sits

Queries ordered by median selection rate (left = higher median, players selected more items on average).

It is evident that only `formal shoes` and, to a limited extent, `white shoes` exhibit a clear delineation. Notably, the "white shoes" query included three items with selection rates ranging from 0.5 to 0.7, indicating significant uncertainty among respondents.

![Distribution of Item Selection Rates per Query](figures/fig2-selection-rate-violin.png)

*Figure 2. Distribution of Item Selection Rates per Query*

### 3. Binary Entropy (H)

**Definition & Formula:** A metric that quantifies the degree of uncertainty or randomness in an item's classification decision. Expressed mathematically as:

```
H(p) = −p × log₂(p) − (1−p) × log₂(1−p)
```

**Core Intuition:** Entropy measures predictability by answering: *"How unexpected would a randomly chosen player's response be for this specific product?"*

- **H = 0 bits:** Zero surprise. Every participant agreed on a single choice (unanimous "yes" or "no"), indicating total consensus.
- **H = 0.8 bits:** High uncertainty. Selection rates fall roughly between 24% and 76%, placing the item in the "contested zone".
- **H = 1 bit:** Peak surprise. Represents a pure 50/50 split (coin flip), leaving individual responses entirely unpredictable.

**Key Insights & Relevance:**

- **Boundary Detection:** High entropy identifies products located precisely at a concept's edge. Because there is no objective consensus, any selection system forced to make a binary decision must do so arbitrarily.
- **Symmetry Around p = 0.5:** Entropy measures disagreement intensity regardless of majority direction. An item chosen by 30% of participants (p = 0.3) carries the exact same entropy as one chosen by 70% (p = 0.7).

**Our Implementation:**

- **Mean Entropy:** Evaluates overall participant split per query, calculated as the average entropy across all 15 evaluated items (measured in bits, from 0.0 for full consensus to 1.0 for complete uncertainty).
- **Contested Items Count:** Tracks how many of the 15 query items fall in the contested zone (H > 0.8 bits, selected by ~24–76% of players). These boundary cases lack a single correct answer, forcing retrieval systems to make arbitrary calls.

![Item-Level Contestedness: mean entropy across items, and items in the contested zone out of 15](figures/fig3-item-contestedness.png)

*Figure 3. Item-Level Contestedness*

**Key Findings:** Within our dataset, queries such as `casual top`, `sneakers`, `oversized`, and `red` lie at or slightly below the contested boundary on average across all SKUs. Consequently, a substantial proportion of SKUs were indecisively classified by respondents, with at least 9 out of 15 items landing in the contested zone for each of these four queries.

### 4. What Low Agreement Does and Does Not Prove

Before drawing strategic conclusions, one question has to be settled: what could actually have produced these results? The intuitive reading would be: people hold different private definitions of "sneaker" so we can supports personalisation/exploration, but that reading is not the only one consistent with the number.

So we simulated four worlds, each matched to our design (15 items, 80 raters, 3,000 replicates), and computed what κ each produces:

![Simulated Kappa under Four Worlds (15 items, 80 raters, 3,000 replicates each)](figures/fig4-simulated-worlds.png)

*Figure 4. Simulated Kappa under Four Worlds*

| World | Description | Median κ | 90% interval |
|---|---|---|---|
| 1 | Random (no shared concept) | 0.048 | [0.022, 0.081] |
| 2 | Weak concept (noisy preferences) | 0.184 | [0.097, 0.288] |
| 3 | Moderate concept (clear-ish boundary) | 0.366 | [0.227, 0.508] |
| 4 | Strong concept (sharp boundary) | 0.597 | [0.436, 0.752] |

Mapping our observed queries onto these worlds:

- "sneakers" (κ = 0.054) and "casual top" (κ = 0.115): sit squarely inside World 1 (random). We cannot distinguish these from a world where no shared concept exists at all.
- "oversized" (κ = 0.203), "red" (κ = 0.276): overlap with Worlds 1–2 boundary. Weak-at-best shared concept.
- "coat" (κ = 0.366), "white shoes" (κ = 0.399): match World 3 median. A moderate concept exists but the boundary is fuzzy.
- "formal shoes" (κ = 0.479): falls within the upper range of World 3 / lower range of World 4. The only query approaching a clear shared concept.

## Summary of Results

| Query | κ (agreement) | Mean H (entropy) | Contested items |
|---|---|---|---|
| formal shoes | 0.479 | 0.482 | 1 / 15 |
| white shoes | 0.399 | 0.637 | 3 / 15 |
| coat | 0.366 | 0.680 | 5 / 15 |
| red | 0.276 | 0.744 | 9 / 15 |
| oversized | 0.203 | 0.789 | 9 / 15 |
| sneakers | 0.054 | 0.839 | 10 / 15 |
| casual top | 0.115 | 0.856 | 11 / 15 |

## Strategic Synthesis: Implications for Ad Platform Candidate Retrieval

| Strategic Focus | Key Implication/Argument |
|---|---|
| What the evidence supports | The data shows contested zones where ranking is unclear. Query-dependent ambiguity (e.g., gradable vs. category modifiers) is likely, necessitating personalization or diversification over a single organic ranking; but there is heterogeneity over query which we might need to account for, that is to say ad candidate retrieval might perform differently across categories given the shared concepts users might have. |
| Ad-platform-specific argument | **1. The bid is unique information we do not have:** In semantic uncertainty, bidding provides a signal the Publisher cannot replicate. An advertiser who knows their product is - or wants to position it as - a *performance sneaker* rather than a *fashion sneaker*, and bids on "sneakers" accordingly, is revealing intent-segment information no organic relevance model has access to. Thus, query ambiguity increases the auction's option value instead of improving general ranking performance. This seems to support the possibility to introduce keyword targeting for the ad platform.<br><br>**2. Ambiguity as a Metric for Incrementality (iROAS).** Low-ambiguity terms like "formal shoes" are probably already well-served by organic ranking (and our current integration) , meaning ad placements there play the game of allowing advertisers to skip the queue. Conversely, for high-ambiguity queries where organic models structurally favor a single interpretation, ads can reach distinct demand segments. We hypothesize that more incremental value is concentrated here. This is empirically testable and should be done as a dedicated follow-up study, stratifying an incrementality (iROAS) measurement by query-ambiguity level.<br><br>**3. Breaking the Organic Feedback Loop.** Organic models optimize for the *mean* of what is often a multimodal distribution of user preferences. Once a compromise interpretation surfaces, position bias reinforces it through historical clicks, locking in a sub-optimal experience for many users. Ad platform ad slots, allocated via willingness-to-pay, provide a funded mechanism for exploration. This reframes our retrieval system not as a secondary ranking layer, but as an economically driven tool to explore the boundaries of semantic uncertainty.<br><br>**4. Architectural Limits of Single-Vector Retrieval.** Standard production systems map queries to a single vector, making it architecturally impossible to return a bimodal neighborhood. If our "World 3" hypothesis of moderate shared concepts holds, model tuning cannot overcome this structural constraint. This represents the most robust justification for a separate ad platform retrieval strategy (and an improvement over our first approach), though it remains falsifiable if data suggests a simpler "World 2" noise distribution. |
| Evaluation frameworks | Evaluation must decouple from organic ranking positions, focusing on Auction Expected Value to reward incremental reach rather than consensus-based exposure. |

## Methodology Notes, Limitations and Future Work

- **Methodological Caveat on Sample Size and Selection:** Both the query volume and the cohort of participants represent a limited, non-randomized population. Consequently, these findings should be interpreted as directional indicators rather than a definitive statistical representation.
- **Within-Rater Reliability and Stability of Semantic Drift:** Future research should investigate classification noise within individual subjects. By requiring participants to re-evaluate identical items over multiple time intervals, we could quantify the stability of personal conceptual mappings and further substantiate the inherent fuzziness of these shared fashion definitions.

## How to Reproduce

The underlying data and analysis notebook are not included in this public version. If you would like access to reproduce these results, discuss the methodology, or collaborate on a follow-up study, please reach out to Stefano Restelli at stefano.restelli@zalando.de.

## References

[1]: https://arxiv.org/abs/2409.11860

[1] Kasra Hosseini, Thomas Kober, Josip Krapac, Roland Vollgraf, Weiwei Cheng, and Ana Peleteiro Ramallo. 2024. *Retrieve, Annotate, Evaluate, Repeat: Leveraging Multimodal LLMs for Large-Scale Product Retrieval Evaluation.* arXiv:2409.11860. <https://arxiv.org/abs/2409.11860>
