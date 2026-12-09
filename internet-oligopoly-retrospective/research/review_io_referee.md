# Referee report (industrial organisation and competition economics)

**Paper:** "Is the Internet an Oligopoly, and Why? A Seven-Year Retrospective Analysis" (Markdown version, `internet-oligopoly-retrospective.md`, December 2026)
**Remit:** test the economics: the use of Arthur, the definitions, Section 4's account of competition analysis, the choice-screen inference, the AI section and the two predictions.
**Date:** 9 December 2026

## What I checked, and how

- **Arthur's texts, read directly.** Arthur (1989) in full (all 16 pages of the scanned PDF, read as page images, including the appendix). Arthur (1996, HBR) in full (pp. 100–109, including the sidebar "In the Case of Microsoft..."). Arthur (2013) in full (pp. 1186–1187). Arthur (2021): PMC full text (PMC7844781), read through a summarising fetch tool, so not verbatim. The Marshall point it supports also appears in Arthur (2013, p. 1186), which I read directly.
- **Choice-screen outputs.** `data/charts/dma_did_results.json` and `dma_robustness.json`, and Figure 2. I made one calculation of my own in the container's compute tool: each estimate expressed relative to rivals' pre-period share, the Ramp multi-homing bound, and the top-three HHI for cloud. Every number below comes from those files or from that run.
- **Research notes.** `research/04_policy_lit.md` for the EU, UK and Stigler reports, Evans and Schmalensee, Liebowitz and Margolis, Hagiu and Wright and the CMA. I did not reopen those reports, so my comments on them rest on the notes.
- **Web checks.** I checked each new citation in part (C) against the Crossref API, or against IDEAS/RePEc for AER articles from before DOIs. Other checks:
  - Bursztyn et al.: RePEc record of the AER publication.
  - Easterbrook: Chicago Unbound.
  - The *Grinnell* phrase: an exact-phrase web search.
  - Exposure to the DMA choice screens: Google's own pages, android.com/choicescreen/dma/searchengine and google.com/chrome/choicescreen.
  - What the US liability opinion said about text-ad prices and search quality: the Jenner & Block and Tech Policy Press summaries. I could not open the opinion itself (the Texas AG copy failed to load).
  - The remedies court on generative AI: NPR, 2 September 2025.
  - Brynjolfsson et al.'s valuations: MIT News.

  Claims checked only through summaries are marked as such where I use them.

**Overall assessment.** The paper is careful about its data and candid in its limitations (Section 7). The economics is weaker than the empirics.

- Every statement attributed to Arthur is accurate as a quotation or paraphrase. I found no misquotation. But the paper leaves out the qualifications and policy views in the same texts that cut against its conclusions.
- It applies results derived for unsponsored technologies to platform firms that set prices.
- Section 4 attacks a version of "standard competition analysis" that the literature it cites had already abandoned.
- The two empirical tests, the choice screens and the AI layers, are read more strongly than the designs allow.
- The predictions would probably come true under the rival accounts too.

None of this is fatal. Most of it can be fixed by restating claims and adding a modest amount of literature and analysis.

---

## (A) The five most serious problems, ranked

### A1. Results from Arthur's 1989 model are applied to a setting they were not derived for, and Arthur's own qualifications and policy views are left out

**Sentences at issue**
- Abstract: "Increasing returns undermine three assumptions of standard competition analysis: ... and that remedies at the margin can restore competition."
- Section 4: "In Arthur's model, once the market has locked in, the tax or subsidy needed to change future choices grows without limit (p. 122). Because that cost rises with the leader's lead, policy is cheapest before a market tips."
- Section 6: "For policy, it places the leverage before a market tips and at the boundary between waves".
- Section 3: "In 1996 he proposed that firms which dominate neighbouring technologies should not be allowed a head start when a new market opens (Arthur, 1996, p. 106)."

**Problems**

1. **The 1989 model is about unsponsored technologies.** Arthur says so on p. 117: "The technologies are not sponsored or strategically manipulated by any firm; they are open to all" (footnote 2 defines "sponsored"). On sponsorship he writes (p. 123): "For technologies sponsored by firms, would the possibility of strategic action alter the outcomes just described? A complete answer is not yet known."
   - Footnote 10 (p. 127) says sponsorship weakens the very market failure he diagnoses: "Competition between sponsored technologies suffers less from this missing market. Sponsoring firms can more easily appropriate later payoffs ... Of course, if a product succeeds and locks-in the market, monopoly-pricing problems may arise."
   - The paper reports Hanson's penetration-pricing result from the same page but not the sentence before it, and not footnote 10.
   - Platforms are sponsored, set prices strategically (often zero or negative on one side), and their users can multi-home. In Arthur's own framing, the welfare problem then moves from "the wrong technology wins" to "the winner has market power". The paper's harm argument should follow that move (see A3 on prices).
2. **"Grows without limit" holds only for unbounded returns.**
   - The inflexibility result comes from the linear model, where returns rise without bound. Theorem III (p. 125) needs the improvement function to rise "at least at rate ε".
   - With bounded returns, which the paper itself cites (p. 126), any gap that remains is finite and a finite subsidy can close it.
   - The paper's own evidence in Section 3 points to bounded returns in many markets: diminishing returns to data (Bajari et al.), no measurable effect of shorter data retention (Chiou and Tucker), and learning curves that flatten (Hagiu and Wright).
   - So the unbounded-case result cannot carry the policy conclusion.
3. **Arthur's "marginal adjustment" is a tax or subsidy on one technology's returns.** The appendix (p. 128) defines flexibility as whether "a given marginal adjustment g to the technologies' returns can alter future choices". Interoperability, data portability and mandated data sharing are not adjustments of that kind. They pool adoption across technologies, letting B's users benefit from A's installed base. In the model this removes the absorbing barriers altogether.
   - Read literally, Arthur's model says that remedies which pool the returns can work after lock-in. That is the reverse of the heading "Remedies at the margin do not undo lock-in".
   - Hagiu and Wright's point about anticipated data sharing is a separate argument about investment incentives, and should be presented as one.
4. **Arthur's own policy views are reported selectively.** The paper quotes his principle "Don't allow head starts for the privileged" but leaves out:
   - the rest of the same HBR sidebar (p. 106): "On balance, I would favor a high degree of regulatory restraint", "Do not penalize success. Short-term monopolization of an increasing-returns market is correctly perceived as a reward or prize for innovation and risk taking", and "it may be impracticable to regulate a market before it forms—before it is even fully defined";
   - the 1989 warning (pp. 127–128) that a planner choosing among technologies "faces a classic multi-arm bandit problem", and that "The fundamental problem of possibly locking-in a regrettable course of development remains".

   "Policy is cheapest before a market tips" is the author's inference, not Arthur's. Arthur's non-predictability property cuts against it: before tipping, nobody knows which outcome to favour. This is the error-cost argument of Easterbrook (1984).
5. **Prices.** "Arthur thought monopoly pricing would rarely be the main worry" quotes the sidebar accurately. But the same article lists "fat profits for the winner" among the hallmarks of increasing returns and says Microsoft "enjoyed killer margins" (p. 102). The 1989 paper speaks of "potential monopoly profits later" (p. 123) and "monopoly-pricing problems" (footnote 10).

**What to change**
- Add a short paragraph in Section 3 on what the 1989 model covers: unsponsored technologies, myopic adopters, a single adoption per adopter (no multi-homing), and unbounded returns for the sharp results.
- Limit the inflexibility claim to unbounded returns and marginal taxes or subsidies.
- Separate remedies that pool returns (interoperability, portability, data sharing) from marginal ones, and say what the model implies for each.
- Report Arthur's 1996 stance in full, and present "before tipping" as a trade-off against non-predictability and the cost of errors.
- For the sponsored case, use the modern dynamic models of platform competition with pricing (Cabral, 2011; Halaburda, Jullien and Yehezkel, 2020; Biglaiser, Calvano and Crémer, 2019) as the bridge from Arthur to platforms.

### A2. The causal account is stated more strongly than any test in the paper supports

**Sentences at issue**
- Section 6: "The leaders persist because of increasing returns in their products and in their distribution ... They were the explanation."
- Section 3, verdict: "Increasing returns explain the pattern in Section 2 better than the mechanism of the thesis."

Against these, Section 7 says: "Reading the persistence of leaders as lock-in, rather than as the continuing superiority of their products, is an interpretation that the data allow but do not prove", and "I did not measure the strength of any source of increasing returns."

**Problems**

1. **Persistent leadership is predicted by at least four accounts besides Arthur's:**
   - continued superiority, the efficiency reading of concentration (Demsetz, 1973);
   - Schumpeterian pre-emption. The incumbent has more to lose than an entrant gains, so it wins each race, and its monopoly persists even with intense competition for the market (Gilbert and Newbery, 1982);
   - exclusionary conduct, which is what the 2024 US liability ruling is about;
   - first-mover and brand advantages that need no network effects (Schmalensee, 1982). Bronnenberg, Dhar and Dubé (2009) find that consumer-goods brand shares reflect early entry for decades.

   The choice-screen test cannot separate these. The paper says it "cannot tell merit from the feedback that built the product's lead". So the thesis's nudge account is rejected for not having been measured, while the replacement is not measured either.
2. **Table 2 makes the account hard to falsify.** It lists "Paid defaults", "Acquisitions" and "Switching costs" as "Sources of increasing returns". The first two are conduct, which may work because of increasing returns but is not increasing returns. Switching costs are distinct from increasing returns in the literature the paper cites (Farrell and Klemperer, 2007). Arthur's own three sources are up-front costs, network effects and "customer groove-in" (1996, p. 103). Folding conduct into the mechanism erases the line that matters for law and remedies: lock-in by structure is lawful, lock-in by conduct is not.
3. **"Persistent" has no benchmark.** Four leader changes in seventeen years is not compared with anything. Leaders also persist in ordinary manufacturing (Geroski and Toker, 1996). Golder (2000) is the standard long-run test of how often market leaders change.

**What to change**
- Restate the conclusion in Sections 3 and 6 and in the abstract as "consistent with", and say what each rival account predicts.
- Split Table 2 into structural feedback (network effects, learning from data, up-front costs, groove-in) and conduct (defaults, acquisitions, self-preferencing).
- Use the evidence the paper already has that can discriminate:
  - Leaders differ across countries: Naver in Korea, Yandex in Turkey and Russia, Seznam in Czechia. Markets with similar technology and different early histories that end with different, persistent leaders are the closest thing to Arthur's "rerun the tape", and are harder to explain by continued superiority alone.
  - The court found (per Jenner & Block's summary, Op. 155) that Google could lower search quality without losing revenue. That is direct evidence of market power rather than merit.
  - Schaefer and Sapi's link between scale and quality is the right kind of evidence for the learning feedback.
- Add a benchmark for leader turnover outside digital markets.

### A3. Section 4's "three assumptions of standard competition analysis" are a straw man, and one is mapped onto Arthur wrongly

**Sentences at issue**
- "Competition analysis relies on three working assumptions that hold under diminishing returns. The first is that the market outcome reflects preferences and costs, so that a large share is evidence that customers prefer what the leader offers."
- "... in a contestable market, where entry and exit are free and no costs are sunk, even a single firm has to behave as if it faced competitors (Baumol, 1982)."
- "In Arthur's model the first and third hold under diminishing returns and fail under increasing returns (Arthur, 1989, p. 121)."
- "These failures are not mainly about prices. Consumers pay nothing for search, browsers or social networks".

**Problems**

1. **The first assumption is not held by competition law, and it does not fail in Arthur's model as worded.**
   - Competition law treats a large share as evidence of power, not of merit. It then asks whether the power was acquired or kept by exclusionary conduct "as distinguished from growth or development as a consequence of a superior product, business acumen, or historic accident" (*United States v. Grinnell Corp.*, 384 U.S. 563, 570–571 (1966)). "Historic accident" is Arthur's path dependence; the law already allows for it and chooses not to punish it. The efficiency reading of concentration is a contested hypothesis (Demsetz, 1973), not a working assumption.
   - In Arthur's model, once a barrier is crossed both types of adopter choose A (pp. 120–121), so a large share *is* evidence that customers prefer what the leader offers. What fails is path-efficiency, the comparison with equal development: "S-agents would each gain (b_S − a_S) if their favoured technology B had been equally developed" (p. 122). The paper's real point, made later in the section, is narrower: under increasing returns, current preference does not show that the leader would win at equal scale.
2. **Contestability is not a working assumption, and it is not tied to diminishing returns.**
   - Merger guidelines treat entry as an empirical question: entry must be "timely, likely and sufficient" (US Horizontal Merger Guidelines 2010, section 9; EU Horizontal Merger Guidelines 2004, para. 68).
   - Baumol's theory was built for natural monopoly, that is, for increasing returns to scale. It fails when costs are sunk, which is Baumol's own condition, and it was heavily criticised from the start (Shepherd, 1984).
   - So "three working assumptions that hold under diminishing returns" puts the second assumption in the wrong place. The paper read Baumol only through a secondary summary (Section 7). It should read the original before characterising it.
3. **The third assumption is the view of a literature that the paper cites as having already rejected it.** Since Farrell and Saloner (1985, 1986) and Katz and Shapiro (1985, 1986), network-effects economics has said that tipped markets show excess inertia, and sometimes excess momentum, and that remedies after the fact are hard. Farrell and Klemperer (2007), the EU report and the UK report, all cited, say the same. Note also that in Arthur's Table 3 (p. 121) constant returns are inflexible too.
4. **The two-sided structure is missing, and price harm is set aside against the paper's own primary sources.**
   - Search is a two-sided market. A zero price to users is a choice of price structure (Rochet and Tirole, 2003; Armstrong, 2006). Market power shows up in advertisers' prices and in quality and privacy terms for users.
   - The US liability court, as summarised by Jenner & Block (a source the paper uses), found that Google's agreements let it "charge supracompetitive prices for text ads, to degrade the quality of text ads, and to cap rivals' advertising revenue" (Op. 259–65). Tech Policy Press reports that Google did not dispute that it raised ad prices steadily without losing business.
   - The section's sentence "Both fit the evidence better than prices do" should be withdrawn or argued against these findings.

**What to change**
- Rewrite the opening of Section 4 as "What increasing returns add to standard analysis".
- Attribute each position to a named school with citations: the Chicago efficiency view (Demsetz), contestability (Baumol, with Shepherd's critique), and Pigouvian correction.
- Say that network-effects economics and both expert reports already reject these positions, and state the paper's own contribution: scale-built quality cannot be separated from merit, and the timing of remedies matters.
- Add the two-sided analysis and the court's findings on price and quality.

### A4. The choice-screen result is over-interpreted, and who was exposed is misdescribed

**Sentences at issue**
- Abstract: "Google's share fell by less than one point against comparable countries: few users left when asked to choose."
- Section 3, verdict: "The choice screens show that the search leader's hold does not rest on habits that a neutral prompt can break".
- Section 4: "The choice screens moved Google's share by less than one point."

These contradict the paper's own "This small estimate cannot be read as the effect of the screens" (Section 3) and the Figure 2 subtitle, "The data cannot say whether habit or preference kept users."

**Problems**

1. **By the paper's own diagnostics the estimate is not identified.**
   - The EU-specific pre-trend is −0.25 points a year (95% interval −0.40 to −0.09; `dma_robustness.json`).
   - Placebo dates give −0.59 for March 2023 (wild bootstrap p = 0.005) and −0.31 for March 2022 (p = 0.018).
   - Allowing for the trend leaves −0.14 (−0.57 to +0.30).
   - Adding South Korea or Turkey to the comparison group flips the sign.

   No sentence outside Section 3.3 and the appendix should treat −0.75 as the effect of the screens.
2. **Most mobile users were probably never asked to choose a search engine.**
   - Android: Google's page says the screen appears "During the initial setup of their new Android device", once per device, and only where the manufacturer places the Google Search box on the home screen. An updated screen reached new devices from 7 August 2024.
   - Chrome: the screen is shown to "new and existing Chrome users on iOS and desktop devices in the EEA".
   - Safari on iPhones: users saw Apple's *browser* choice screen, not a search-engine screen, and Safari's default search engine stayed Google. iOS was about 33% of EU mobile page views in the pre-period (`ios_share`, `eu_pre` = 32.9).

   So the mobile estimate is an intention-to-treat effect on a partly exposed population, and "few users left when asked to choose" is not what it measures. Desktop is the cleaner test of being "asked", because existing Chrome users saw the screen there. Its estimate is −0.41 (−1.90 to +1.09), and +0.24 with the EU trend. It does not appear in Table 3.
3. **The scale of the effect is understated.**
   - Rivals held 2.38% of EU mobile search referrals before the screens. My calculation from the paper's estimates:
     - −0.75 is about 32% of rivals' share;
     - the interval's lower end, −1.53, is about 64%;
     - the trend-adjusted −0.14 is about 6%.
   - On all devices, −0.70 is about 12% of rivals' 6.0%.
   - In the paper's own account, rivals' scale is what feeds their learning, so effects should be reported relative to rivals' share. On that measure the test cannot rule out an economically material effect.
4. **Even with full exposure, a null cannot separate preference from habit.** A screen does not remove habit: it asks a habituated user, who picks the familiar brand. Decarolis et al. conclude that such interventions matter only where a capable local rival exists. The null therefore speaks to rivals' quality, the supply side, which the paper half-acknowledges.

**What to change**
- Remove causal language from the abstract, the Section 3 verdict, Section 4 and Section 6.
- Describe exposure platform by platform.
- Add desktop and all-device estimates to Table 3, and express every estimate relative to rivals' share.
- Report sensitivity to violations of parallel trends (Rambachan and Roth, 2023) or a synthetic difference-in-differences (Arkhangelsky et al., 2021).
- Use variation in exposure across countries (Chrome's desktop share, Android device replacement) for a dose–response check.
- Make the Section 3 verdict match the Figure 2 subtitle.

### A5. The AI test and the Section 6 predictions do not discriminate between the account and its rivals

**Sentences at issue**
- Abstract: "the leader in sales to businesses changed within three years, because the feedback that would hold customers is still weak."
- Section 5: "If every frontier model can do most tasks and nothing ties a customer to one, models become substitutes, and Arthur's model predicts that bounded returns can leave a market shared."
- Section 5, verdict: "Where Arthur's sources of increasing returns are strong, in chips and cloud, concentration has been durable".
- Figure 3: "Chips and cloud, where feedback is strongest, stay concentrated."

**Problems**

1. **Arthur's model itself predicts early changes of leader.** Before absorption, the difference in adoptions d_n is a random walk between the barriers and changes sign repeatedly (pp. 120–121), and expectations narrow the barriers (pp. 123, 129). A change of leader in a market's third year is therefore not evidence of weak feedback.
   - The quantity that tests Arthur is the adoption function p(x) (pp. 124–125): does the probability that a new adopter chooses a provider rise with that provider's share, after allowing for quality and price?
   - In principle Ramp's firm-level data could estimate it.
2. **In Arthur, a shared market under bounded returns needs differences in preferences, not substitutes.** The result on p. 126 rests on two types of adopter, R and S, or a continuum of preferences. With identical adopters the market is cornered (the Table 2 example, p. 119).
   - With close substitutes and high fixed costs, standard economics predicts few firms and tough price competition (Sutton, 1991), not a shared market.
   - The multi-homing evidence fits differentiation by task (each model used for what it does best) as well as it fits substitution. I reproduce the paper's bound: (44.7 + 40.5 − 56.8) / 56.8 = 50.0% of AI-paying Ramp firms pay both, exactly on the "at least half" line.
3. **Feedback strength is assumed for each layer, not measured.** Figure 3's own note says "Panels do not measure the strength of feedback directly", so "durable where feedback is strong" is circular. And the "strong-feedback" layers show the largest losses by a leader anywhere in the paper:
   - Nvidia fell from 95.5% in 2022 to about 65% in 2024–25.
   - AWS fell from 33% to 26%.
   - Cloud's three largest firms hold 61%. Their squared shares alone give an HHI of 1,293. With a fringe of small firms the index probably stays below the "highly concentrated" threshold of the 2023 US Merger Guidelines (1,800), though I have no fringe data.
4. **"Depth" is never measured, and Arthur is the wrong theory for the number of firms.** No layer is ranked by depth. Arthur's model is about *which* technology wins, not *how many* firms survive.
   - The economics of how many firms is endogenous sunk costs and natural oligopoly (Shaked and Sutton, 1983; Sutton, 1991, 1998). Where quality rises with fixed outlays that raise willingness to pay across the market, concentration has a lower bound that does not fall as the market grows.
   - Training costs rising 2.4 times a year (Cottier et al.) are that escalation mechanism.
   - This, not Arthur, is the natural foundation for "depth explains how few firms there are".
5. **The predictions are not risky.**
   - *Prediction 1*:
     - It is joint, and its Nvidia half is close to certain.
     - The Ramp half uses an adoption rate, not a market share. The shares sum to more than 100%, and the gap is four points on a monthly series, with no rule for what counts as a change of leader. Section 2 uses a three-month rule; nothing is said here.
     - It has an escape clause: if the leader does not change, "feedback formed" rescues the account.
   - *Prediction 2*:
     - "Similarweb's or Sensor Tower's" gives two chances.
     - The set of "firms that own an operating system, a search engine or a messaging app" is not listed. Are xAI (X), ByteDance and Tencent in? Does OpenAI enter if its browser counts?
     - Both measures miss assistants built into operating systems, search and messaging, which is the very distribution channel the prediction is about.
     - ChatGPT's fall from 76% to 53% in eleven months means a straight extrapolation already predicts the outcome.

**What to change**
- Drop the causal "because" in the abstract and Section 5.
- Rebuild the AI comparison around measured quantities: the slope of the adoption function, the multi-homing overlap over time, switching rates, and price trends.
- Ground the "depth" half of the hypothesis in Sutton.
- Rewrite each prediction with:
  - one named series and data vintage;
  - an explicit rule for a change of leader;
  - thresholds that the rival accounts would *not* also predict. For example, the overlap among Ramp firms stays at or above X% if feedback stays weak, and falls below Y% if memory and agents create lock-in;
  - an enumerated list of the "distribution owners";
  - what the author will conclude if each prediction fails.

---

## (B) Other problems, by section

### B0. Statements attributed to Arthur, checked one by one

All are accurate as quotations or paraphrases. The problems are scope and selection, not misquotation.

| Paper's statement (location) | What the source says | Verdict |
|---|---|---|
| Standard analysis rests on diminishing returns; a predictable equilibrium of prices and shares (Sec. 3, Arthur 1996) | pp. 100–102, the same | Accurate |
| Marshall 1890: the market goes to "whatever firm first gets a good start"; static theory cannot say which (Arthur 2021) | Arthur 2021 (via fetch summary); also Arthur 2013, p. 1186, read directly | Accurate |
| Hicks: "the wreckage of the greater part of economic theory" (1996, p. 102) | p. 102, the same words | Accurate |
| Two types, equal numbers, random order of arrival (1989) | pp. 117–118 | Accurate |
| Constant or diminishing returns: shared, predictable (1989) | p. 121 | Accurate |
| Four properties (p. 121) | Table 3, p. 121; definitions pp. 118–119 and appendix p. 128 | Accurate. Add that constant returns are also inflexible |
| "None of this requires irrational adopters" | Adopters are myopic ("greedy algorithm", footnote 5, p. 119); rational expectations hasten lock-in (pp. 123, 129–130) | Accurate but incomplete: say myopic, and report the expectations result |
| Bounded returns can end shared (p. 126) | "Increasing returns, if they are bounded, are in general *not* sufficient to guarantee eventual monopoly" | Accurate |
| Hanson: penetration pricing, all but one exit (p. 123) | Same; preceded by "A complete answer is not yet known"; footnote 10 on sponsorship | Accurate but selective (A1) |
| Three sources; Windows $50m and $3 (1996, p. 103) | Same | Accurate |
| Lock-in lasts only as long as a wave (p. 103) | "a lock-in such as DOS's can last only as long as a particular wave lasts" | Accurate. p. 103 also says some products "later in their life cycle become virtual commodities", which is relevant to AI models and unused |
| DOS to Windows to the online network (p. 106) | "DOS onto Windows, then onto Windows 95, and then onto Microsoft Network" | Accurate |
| 2013: lock-in separate from optimality; Facebook and Google | p. 1187, same. Also: "Most often, a standard taken up at the outset is optimal for the people choosing", and optimality criteria "can be moved around by those who have axes to grind" | Accurate. The two omitted sentences qualify both sides and belong in Sec. 4 |
| "Two or three times better" (1996, p. 105) | Same, as an aside illustrated by NeXT | Accurate, but a rule of thumb. Using it to explain the choice-screen null means any outcome fits |
| Linking and leveraging; no head start (p. 106) | Same, inside a sidebar that favours "a high degree of regulatory restraint" and says "Do not penalize success" | Accurate but selective (A1) |
| "the first and third hold under diminishing returns and fail under increasing returns (p. 121)" | Table 3 | Mapping wrong for the first assumption (A3) |
| Caution about taking dominance as proof of superiority (p. 127) | "we should thus be cautious of any exercise that seeks the means by which the winner's innate 'superiority' came to be translated into adoption" | Fair paraphrase |
| Subsidy "grows without limit" (p. 122) | Same, in the linear unbounded model | Accurate; limited scope (A1) |
| Monopoly pricing "rarely a major worry" (p. 106) | Sidebar, "Pricing" | Accurate, but contradicted by "killer margins" (p. 102) and by 1989, p. 123 and footnote 10 |
| His concerns: holding back better alternatives; unfair leverage (p. 106) | "Technology Development"; "Fairness" | Accurate. Omits "If a product locks in because it is superior, this is fair, and it would be foolish to penalize such success" |
| A single standard is convenient | "Convenience" | Accurate |
| Bounded returns can leave a market shared, applied to substitutes (Sec. 5) | Requires differences in preferences | Misapplied (A5) |
| Leaders fall when a new wave comes (Sec. 3) | pp. 103, 108 | Accurate, but "wave" is not defined in advance (B3) |

One passage the paper could use and does not: "in practice an early-start technology may already be locked in, so that a new potentially-superior arrival cannot gain a footing" (1989, p. 123). This is Arthur's own statement about entry, and it suits Section 4's "Entry does not discipline the leader" better than Baumol.

### B1. Abstract and Section 1

- "In five long series of market shares the leader last changed in 2017". Figure 1's subtitle says "The leader last changed in these series in 2012". The 2017 change, Android passing Windows across all devices, reflects phones overtaking computers in page views. It is not a change of leader in any market where the two products compete. Use 2012 as the last change within a market, or explain the difference.
- "Where each new user makes a product more valuable to the next, through ... up-front costs spread over more users, ecosystems and paid defaults". Paid defaults do not make the product more valuable to the next user; they are conduct. Up-front costs raise value only through lower prices or higher quality. Tighten the sentence (A2).

### B2. Section 2: is it an oligopoly? (question 2)

1. **Definitions.** "by oligopoly a market in which a few firms hold most of the share" is a purely structural definition.
   - In industrial organisation, oligopoly means strategic interdependence among a few sellers. A dominant firm with a competitive fringe is a different model. Law also separates single dominance (monopoly power) from collective dominance.
   - The paper's own classification gives a mixed answer:
     - search: a near-monopoly;
     - browsers: a dominant firm;
     - mobile operating systems: a duopoly. Worldwide Android shares hide markets where iOS is level or ahead, and the CMA found strategic market status for *both* Apple and Google (October 2025), which the paper reports;
     - cloud and US digital advertising: oligopolies of three.
   - The title question deserves that answer stated plainly.
2. **"What the thesis called an oligopoly is better described as persistent leadership"** mixes a category of structure with a category of dynamics. A persistent oligopoly is still an oligopoly. Report concentration (CR and HHI, by national market where possible) and persistence separately, and answer each.
3. **The conglomerate reading of the thesis is untested.** "The internet oligopoly" most naturally means a few firms across many markets: the six DMA gatekeepers, and three of the four leaders in Figure 1 owned by Alphabet. That is a question about concentration across ecosystems, for which Prat and Valletti's (2022) "attention oligopoly" is the obvious framework. The three-firm share of US digital advertising (71.9%, Table 1) is the most direct test of the thesis's claim, and the paper does not treat it as one.
4. **The identity of the leader is a coarse statistic.** It does not register AWS losing a fifth of its share or Nvidia losing 30 points. Add measures of rank mobility or share instability, and persistence of margins.
5. **Persistence needs a benchmark** (Geroski and Toker, 1996; Golder, 2000).
6. **Worldwide shares weighted by traffic are not markets.** The national exceptions (Korea, Turkey, Russia, Czechia) are evidence, not noise (A2).
7. **Market definition.** "Search had no change at all" holds only on StatCounter's definition, which excludes AI assistants. NPR reports that the remedies court described generative AI as a threat to "the primacy of traditional internet search". State the definition used and why.

### B3. Section 3

1. **Table 2** mixes structure and conduct (A2).
2. **Bing on Edge, "about 80%".** This is selected: users who keep Edge are those who accept defaults, and users who prefer Google tend to leave Edge. The paper's own Section 7 says it comes from secondary summaries, and the summaries differ on users versus searches. It cannot be read as the causal effect of a default "held by a rival".
3. **Chrome as evidence that "Users can leave a default".** Chrome is the paper's own example of linking and leveraging: "Google carried search into browsers ... through Chrome, which it built". Its rise was helped by Google's distribution. On Android, pre-installation was a licensing condition, which was the subject of the Commission's 2018 Android decision; the author should cite it. On desktop, it was promoted from Google's own pages; the author should check and source this. It is weak evidence that users unaided escape defaults.
4. **"When leaders change."** The waves are identified after the event.
   - Chrome passing Internet Explorer was not a wave, as the paper concedes.
   - TikTok has not displaced Facebook in the paper's own series.
   - Define a wave in advance (for example, a change in the device or interface through which most use flows) and test whether every change of leader coincides with one.
5. **The 1996 rule of thumb.** Using "two or three times better" to explain a null makes the test one-sided: had users moved, that would have shown habit, and since they did not, it shows scale-built quality (B0).

### B4. Section 4

1. **Liebowitz and Margolis.**
   - Add Liebowitz and Margolis (1994) on network *effects* versus network *externalities*. With a sponsor, the effect is internalised. That is the same point as Arthur's footnote 10.
   - The strongest reply to them is missing. Their mechanism, "those who would gain from a better standard can pay to bring it about", is exactly the bidding for defaults. The court found Google paid more than $26 billion in 2021 and that the contracts denied rivals scale. If a rival's willingness to pay for distribution rises with its scale, the market for defaults itself has increasing returns, and the Liebowitz–Margolis remedy is captured by the incumbent. The paper should make this argument.
2. **"The digital evidence sides with Liebowitz and Margolis on quality"** is selective. The same court that said Google "has long been the best search engine" found that Google could lower quality without losing revenue (Op. 155) and rejected the superior-product defence because the agreements produced "market stasis" (Op. 198–203). Both points come from the Jenner & Block summary.
3. **Evans and Schmalensee.**
   - "The defence predicts turnover" is too simple. Competition for the market predicts that the leader must keep winning races:
     - persistence is the equilibrium when innovation is deterministic and the incumbent's incentive to pre-empt exceeds the entrant's (Gilbert and Newbery, 1982);
     - turnover is the equilibrium when innovation is uncertain and drastic (Reinganum, 1983).
   - The test of the defence is whether incumbents behave as if threatened (R&D, prices, quality), not the number of changes of leader.
   - Section 5 itself documents a live race in generative AI, and the remedies court relied on it. Section 4 should engage with that rather than say the races have stopped.
   - Tellis et al.'s nineteen finely defined software categories (word processors, spreadsheets) are not comparable with five broad worldwide series. Finer categories show more turnover mechanically.
4. **Expert reports** (from the 04 notes; I did not reopen them).
   - Crémer et al.'s burden-of-proof proposal is hedged ("one may want to ...") and limited to some conduct. "Proposed that ... a dominant platform should bear the burden" overstates it.
   - "Both expert reports accept that concentration in these markets can be efficient" cites only Crémer (p. 23). Add Furman, para. 1.118.
   - Furman, para. 1.98 credits antitrust with part of the displacement of IBM and Microsoft. That bears directly on "remedies weak once tipped" and is omitted.
5. **Remedies.**
   - "The remedies of the last few years fit this" is premature. The US remedies have applied for about fifteen months, and the DMA estimate is not identified (A4).
   - There is counter-evidence that remedies applied after dominance can work: compulsory licensing under the 1956 Bell consent decree raised later innovation (Watzinger et al., 2020).
6. **"What harm, if the product is free?"**
   - Users pay with data and attention (Stigler, p. 8; Crémer, pp. 44–45, per the notes).
   - The section needs the evidence on both sides:
     - zero-price services deliver large consumer surplus. MIT News reports valuations averaging about $17,530 a year for search engines (Brynjolfsson, Collis and Eggers, 2019);
     - in a deactivation experiment, users had to be paid substantial sums to give up Facebook, yet reported higher well-being when they did (Allcott et al., 2020; I verified the citation, but this summary of the findings is from memory, so check it);
     - Bursztyn et al. (2025) find that consumer surplus turns negative once the losses of non-users are counted, a "collective trap". That is direct evidence of an Arthur-type inefficient lock-in in consumption, and it supports the paper's argument.
   - The markup evidence (Calligaris et al.) is a sector average and says nothing about these firms in particular.

### B5. Section 5 (question 5, including fairness to Anthropic and its rivals)

**Fairness.** I find no systematic tilt towards Anthropic:
- the conflicts of interest are disclosed (the research assistants and reviewers are built by Anthropic; Menlo invests in Anthropic);
- Ramp's independence is checked;
- Prediction 1 bets that Anthropic's lead will not hold.

Four asymmetries should still be fixed.

1. **"Linking and leveraging" is applied to one side only.** Gemini's gain is called "the linking and leveraging of Section 3", a term Arthur pairs with "unfair". Anthropic's and OpenAI's enterprise distribution through AWS Bedrock and Microsoft's Azure and 365 products, and the incumbents' equity stakes (Microsoft in OpenAI; Amazon and Google in Anthropic), get only "both depend on those platforms' clouds and investment". Apply the concept to both sides or to neither.
   - "The two leaders are not the platforms of 2019" should also be qualified: partial ownership weakens the independence that sentence implies.
2. **Google's 1.7% on Ramp is left unexplained.** Card and bill data assign spending to whoever sends the bill. Models bought through Vertex, Bedrock or Azure are billed by the cloud provider, and Gemini bundled with Workspace by Workspace. This plausibly explains Google's figure, and could understate OpenAI (sold through Azure) or Anthropic (sold through Bedrock). The paper notes that Menlo and Ramp disagree but not this likely cause.
3. **Menlo's Google series is cut.** `rq3_menlo_enterprise_llm_share.csv` has Google at 20% (mid-2025, use) and 21% (2025 full year, spending as restated) before 9% (2026). Reporting only the 9% hides a fall, or a change of method. Either way it bears on whether owners of distribution are gaining at the enterprise layer.
4. **The only example of falling switching costs for chips is Anthropic.** "Anthropic trains and serves its models on chips from three designers" is that example. Add rivals' multi-sourcing (for example, OpenAI's arrangements with other chip designers, if the author can source them) or drop it.

**Other points**
5. **The Ramp figures are misdescribed.** They are adoption rates, not market shares. The token-spending figure is for one week ("week ending 27 Nov 2026" in the CSV); the text says "in late November 2026".
6. **"Firms that use two suppliers at once are not locked in to either."** Multi-homing by a firm does not rule out lock-in at the level of a task (A5).
7. **The open-weight lag of about four months** is evidence of a quality ladder with leapfrogging (Reinganum-type), not of adoption feedback. Say so; Arthur's model does not describe that kind of competition.
8. **No price evidence.** Prices per unit of capability at the model layer are the most direct evidence about market power there, and are not discussed.
9. **Figure 3(b)** draws a hatched bar of positive height for Google's 2019 cloud share, labelled "not in release". A bar should not be drawn where there is no value.

### B6. Section 6

- "They were the explanation" (A2).
- The policy sentence (A1).
- The predictions (A5).

### B7. Section 7 and Appendix A

- The limitations are candid, but they contradict sentences in the abstract and the verdicts. Bring the two into line (A2, A4).
- **Randomisation inference.** Drawing eight "comparison" countries from 35, 27 of which are in the EU, gives placebo "treated" groups that are mostly EU countries. The pre-trend already rejects the sharp null, so the randomisation p-value (0.09) does not address the main threat to the design.
- **Weighting.** Unweighted country means give Malta the same weight as Germany. For a claim about how many users left, a user-weighted estimate is the relevant one.
- **Contamination of the comparison group.** The comparison countries were affected in the window by the US remedies (September 2025), the UK's strategic market status designation (October 2025) and a different timing of AI Overviews. Some of these are mentioned; their likely direction is not.

---

## (C) Missing literature a referee would insist on

Each entry was checked for existence and bibliographic details as noted. "Insist" means the argument as written needs it. "Recommend" means it would strengthen the paper.

**Network effects, excess inertia and sponsorship (insist)**
1. Katz, M. L. and Shapiro, C. (1985). Network externalities, competition, and compatibility. *American Economic Review* 75(3): 424–440. [IDEAS; also in Arthur 1989's references]
2. Katz, M. L. and Shapiro, C. (1986). Technology adoption in the presence of network externalities. *Journal of Political Economy* 94(4): 822–841. https://doi.org/10.1086/261409 [Crossref]
3. Farrell, J. and Saloner, G. (1985). Standardization, compatibility, and innovation. *RAND Journal of Economics* 16(1): 70–83. https://doi.org/10.2307/2555589 [Crossref]
4. Farrell, J. and Saloner, G. (1986). Installed base and compatibility: innovation, product preannouncements, and predation. *American Economic Review* 76(5): 940–955. [IDEAS]
5. Liebowitz, S. J. and Margolis, S. E. (1994). Network externality: an uncommon tragedy. *Journal of Economic Perspectives* 8(2): 133–150. https://doi.org/10.1257/jep.8.2.133 [Crossref]
6. David, P. A. (1985). Clio and the economics of QWERTY. *American Economic Review* 75(2): 332–337. [IDEAS] (The paper discusses QWERTY without citing its origin.)
7. Ellison, G. and Fudenberg, D. (2003). Knife-edge or plateau: when do market models tip? *Quarterly Journal of Economics* 118(4): 1249–1278. https://doi.org/10.1162/003355303322552793 [Crossref] (recommend)

**Dynamic platform competition with pricing: Arthur with sponsors (insist)**
8. Cabral, L. (2011). Dynamic price competition with network effects. *Review of Economic Studies* 78(1): 83–111. https://doi.org/10.1093/restud/rdq007 [Crossref]
9. Halaburda, H., Jullien, B. and Yehezkel, Y. (2020). Dynamic competition with network externalities: how history matters. *RAND Journal of Economics* 51(1): 3–31. https://doi.org/10.1111/1756-2171.12304 [Crossref]
10. Biglaiser, G., Calvano, E. and Crémer, J. (2019). Incumbency advantage and its value. *Journal of Economics & Management Strategy* 28(1): 41–48. https://doi.org/10.1111/jems.12307 [Crossref; already in the 04 notes]

**Two-sided markets and multi-homing (insist on 11–13; recommend 14–17)**
11. Rochet, J.-C. and Tirole, J. (2003). Platform competition in two-sided markets. *Journal of the European Economic Association* 1(4): 990–1029. https://doi.org/10.1162/154247603322493212 [Crossref]
12. Caillaud, B. and Jullien, B. (2003). Chicken & egg: competition among intermediation service providers. *RAND Journal of Economics* 34(2): 309–328. https://doi.org/10.2307/1593720 [Crossref]
13. Armstrong, M. (2006). Competition in two-sided markets. *RAND Journal of Economics* 37(3): 668–691. https://doi.org/10.1111/j.1756-2171.2006.tb00037.x [Crossref]
14. Jullien, B., Pavan, A. and Rysman, M. (2021). Two-sided markets, pricing, and network effects. In *Handbook of Industrial Organization*, vol. 4: 485–592. https://doi.org/10.1016/bs.hesind.2021.11.007 [Crossref]
15. Belleflamme, P. and Peitz, M. (2019). Platform competition: who benefits from multihoming? *International Journal of Industrial Organization* 64: 1–26. https://doi.org/10.1016/j.ijindorg.2018.03.014 [Crossref]
16. Athey, S., Calvano, E. and Gans, J. S. (2018). The impact of consumer multi-homing on advertising markets and media competition. *Management Science* 64(4): 1574–1590. https://doi.org/10.1287/mnsc.2016.2675 [Crossref]
17. Landsman, V. and Stremersch, S. (2011). Multihoming in two-sided markets: an empirical inquiry in the video game console industry. *Journal of Marketing* 75(6): 39–54. https://doi.org/10.1509/jm.09.0199 [Crossref]

**Schumpeterian competition and the persistence of monopoly (insist on 18–20)**
18. Gilbert, R. J. and Newbery, D. M. G. (1982). Preemptive patenting and the persistence of monopoly. *American Economic Review* 72(3): 514–526. [IDEAS]
19. Reinganum, J. F. (1983). Uncertain innovation and the persistence of monopoly. *American Economic Review* 73(4): 741–748. [IDEAS]
20. Segal, I. and Whinston, M. D. (2007). Antitrust in innovative industries. *American Economic Review* 97(5): 1703–1730. https://doi.org/10.1257/aer.97.5.1703 [Crossref]
21. Aghion, P., Bloom, N., Blundell, R., Griffith, R. and Howitt, P. (2005). Competition and innovation: an inverted-U relationship. *Quarterly Journal of Economics* 120(2): 701–728. https://doi.org/10.1093/qje/120.2.701 [Crossref] (recommend)
22. Bresnahan, T. F. and Greenstein, S. (1999). Technological competition and the structure of the computer industry. *Journal of Industrial Economics* 47(1): 1–40. https://doi.org/10.1111/1467-6451.00088 [Crossref] (recommend: the classic account of platform persistence and of change through new segments, i.e. "waves")

**Market structure, sunk costs and the efficiency view (insist on 23–25 and 27)**
23. Shaked, A. and Sutton, J. (1983). Natural oligopolies. *Econometrica* 51(5): 1469–1483. https://doi.org/10.2307/1912285 [Crossref; first page only listed there]
24. Sutton, J. (1991). *Sunk Costs and Market Structure: Price Competition, Advertising, and the Evolution of Concentration*. MIT Press. [verified through Crossref records of its reviews in RAND 1992 and EJ 1992]
25. Sutton, J. (1998). *Technology and Market Structure: Theory and History*. MIT Press. [verified through Crossref records of reviews in SEJ 2000 and RIO 1999]
26. Demsetz, H. (1973). Industry structure, market rivalry, and public policy. *Journal of Law and Economics* 16(1): 1–9. https://doi.org/10.1086/466752 [Crossref]
27. Shepherd, W. G. (1984). "Contestability" vs. competition. *American Economic Review* 74(4): 572–587. [IDEAS]
28. Schmalensee, R. (1982). Product differentiation advantages of pioneering brands. *American Economic Review* 72(3): 349–365. [IDEAS]

**Benchmarks for persistence (insist on at least one)**
29. Geroski, P. A. and Toker, S. (1996). The turnover of market leaders in UK manufacturing industry, 1979–86. *International Journal of Industrial Organization* 14(2): 141–158. https://doi.org/10.1016/0167-7187(95)00479-3 [Crossref]
30. Golder, P. N. (2000). Historical method in marketing research with new evidence on long-term market share stability. *Journal of Marketing Research* 37(2): 156–172. https://doi.org/10.1509/jmkr.37.2.156.18732 [Crossref]
31. Bronnenberg, B. J., Dhar, S. K. and Dubé, J.-P. (2009). Brand history, geography, and the persistence of brand shares. *Journal of Political Economy* 117(1): 87–115. https://doi.org/10.1086/597301 [Crossref]

**Concentration across platforms and attention (insist, for the title question)**
32. Prat, A. and Valletti, T. (2022). Attention oligopoly. *American Economic Journal: Microeconomics* 14(3): 530–557. https://doi.org/10.1257/mic.20200134 [Crossref]

**Welfare in zero-price markets (insist on 33 and 35)**
33. Brynjolfsson, E., Collis, A. and Eggers, F. (2019). Using massive online choice experiments to measure changes in well-being. *PNAS* 116(15): 7250–7255. https://doi.org/10.1073/pnas.1815663116 [Crossref; the dollar values are from MIT News, not the paper]
34. Allcott, H., Braghieri, L., Eichmeyer, S. and Gentzkow, M. (2020). The welfare effects of social media. *American Economic Review* 110(3): 629–676. https://doi.org/10.1257/aer.20190658 [Crossref]
35. Bursztyn, L., Handel, B., Jiménez-Durán, R. and Roth, C. (2025). When product markets become collective traps: the case of social media. *American Economic Review* 115(12): 4105–4136. [RePEc; NBER WP 31771]

**Remedies, error costs and law (insist on 36 and 38)**
36. Watzinger, M., Fackler, T. A., Nagler, M. and Schnitzer, M. (2020). How antitrust enforcement can spur innovation: Bell Labs and the 1956 consent decree. *American Economic Journal: Economic Policy* 12(4): 328–359. https://doi.org/10.1257/pol.20190086 [Crossref]
37. Easterbrook, F. H. (1984). The limits of antitrust. *Texas Law Review* 63: 1. [Chicago Unbound record]
38. *United States v. Grinnell Corp.*, 384 U.S. 563, 570–571 (1966). [phrase verified by exact-phrase search]

**Econometrics for Appendix A (insist on one of them)**
39. Rambachan, A. and Roth, J. (2023). A more credible approach to parallel trends. *Review of Economic Studies* 90(5): 2555–2591. https://doi.org/10.1093/restud/rdad018 [Crossref]
40. Arkhangelsky, D., Athey, S., Hirshberg, D. A., Imbens, G. W. and Wager, S. (2021). Synthetic difference-in-differences. *American Economic Review* 111(12): 4088–4118. https://doi.org/10.1257/aer.20190159 [Crossref]

**Housekeeping in the existing bibliography**
- Arthur (2013): Crossref gives the issue as 6–7, not 6.
- Decarolis et al. (2025): the DOI 10.1257/mic.20230193 is missing.
- The Stigler Committee entry sits out of alphabetical order.

---

## Summary (8 lines)

1. Every statement attributed to Arthur is accurately quoted. But the paper drops his caveats on sponsored technologies (1989, p. 123 and footnote 10) and his 1996 call for regulatory restraint.
2. The 1989 inflexibility result needs unbounded returns and marginal subsidies. It does not support "remedies cannot undo lock-in", and pooling remedies may work even in Arthur's own model.
3. Persistence fits rival accounts (merit, pre-emption, conduct, brand capital). Restate the causal claim, split structure from conduct, and use cross-country leaders as quasi-reruns.
4. Section 4's three "assumptions" are a straw man. Rewrite them against Grinnell, contestability's critics and network-effects IO, and add the two-sided price and quality findings.
5. The choice-screen estimate is not identified and exposure was partial. Drop the causal language and report effects relative to rivals' share, which could be large.
6. "Persistent leadership" mixes structure with dynamics. Answer the oligopoly question per market, and test the conglomerate reading.
7. In the AI section, early changes of leader are what Arthur's model predicts anyway. Ground "depth" in Sutton, and fix the asymmetric "leveraging" label and the Ramp channel artefacts.
8. The predictions are near-certain or extrapolations. Name one series each, add rules and thresholds that discriminate between accounts, and say what failure would mean.
