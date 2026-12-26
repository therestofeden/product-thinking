# Referee report, December 2026

Paper: *Is the Internet an Oligopoly, and Why? A Seven-Year Retrospective Analysis* (Markdown version, 26 December 2026).

Referee: an AI assistant built on Claude, made by Anthropic. Anthropic is discussed in Section 5, so points 3 and 7 below should also be checked by someone else. I read the paper before any earlier review. While searching the notes for sources I saw a few single lines of earlier reviews in search results; none is used here.

## Recommendation: major revision, all of it in the text

Section numbers are those printed in the PDF. The brief I was given calls Section 3.4 "3.5" and Section 3.3 "3.4".

The data work is sound and reproduces. The problems are in what the paper concludes from it. The central conclusion contradicts Section 5. The headline answer to question 1 contradicts the paper's own tally. Several statements are contradicted by their sources or by the repository's own data. Each longer replacement comes with a cut, and the Length section lists further cuts that bring the total back to the present length.

How each point was checked is marked: **[data]** I ran the data, **[source]** I read the source text, **[reasoned]** I worked from the paper's text, **[UNVERIFIED]** not checked.

---

## Major problems, in order of severity

### 1. The central conclusion contradicts Section 5 and does not follow from Table 3 or from Arthur

Section 3.4 (Verdict):
> "I conclude that increasing returns explain how many firms survive better than they explain which firm leads."

Section 5.1 (The hypothesis):
> "How many firms a market can hold is the subject of the theory of sunk costs. [...] Which firm leads, and whether it stays, is Arthur's question."

Section 5.5 (Verdict):
> "On this reading, depth and entry costs bear on how many firms there are, and increasing returns on whether the leader stays."

Why it is wrong:

- **The two sections assign opposite jobs to the same theory.** [reasoned, from the quotations above]
- **Table 3 has evidence on the number of firms for one market only, mobile systems.** That evidence is the CMA's finding on entry and one unpublished paper on American data from January 2013, whose third platform is hypothetical. The authors call part of the reading an extrapolation. [source: Bresnahan et al., pp. 18, 31 to 33, through WebFetch]
- **Search is a counter-example.** The paper reports a limit to the returns from search data (Chiou and Tucker), yet one firm holds about 90%. If that limit is real, it did not produce an oligopoly. [reasoned, from Section 3.2 and Table 1]
- **Arthur does not say that bounded returns fix the number of firms.** Page 126: "in the bounded case, some event histories dynamically lead to a shared market; other event histories lead to dominance." In his model the number of survivors depends on history just as the winner does. The paper's weaker sentence, that levelling-off makes oligopoly "a possible outcome", is correct. The stronger sentence before it is not. [source: scan, p. 126]

Replace the last paragraph of Section 3.4 with:

> I conclude that the evidence supports one part of Arthur's account better than another. It supports the claim that increasing returns keep small rivals out, most clearly in mobile systems. It does not show that an early lead decided which firm leads. Nor do increasing returns alone fix the number of firms. Where returns level off, some histories in Arthur's model end in a shared market and others in dominance (Arthur, 1989, p. 126). Oligopoly is then a possible outcome, not a predicted one. Search is an example: there is some evidence that its returns to data are limited, yet one firm holds about 90% of the market. The number of firms also depends on fixed costs (Section 5), and their identity on the quality of their products and on what they do to protect them.

Replace the last sentence of Section 5.5 with:

> On this reading, fixed costs limit how many firms there are, and increasing returns affect how easily a small firm can enter and a user can leave.

In Section 5.1 replace "Which firm leads, and whether it stays, is Arthur's question." with:

> Whether a lead lasts, and whether small rivals can enter, is Arthur's question.

### 2. The answer to question 1 contradicts the paper's own count

Section 2.4:
> "Market by market, the answer is more often dominance than oligopoly."

Section 6:
> "Digital markets are concentrated, more often under one dominant firm than in an oligopoly."

Why it is wrong: the same paragraph lists two markets with a dominant firm (search, browsers) and three with two or three large firms (mobile systems, cloud, American advertising). A duopoly is an oligopoly. Two more are "concentrated but contested". By this count oligopoly is the more common result, three to two. The abstract lists the markets correctly. E-commerce and video are in Table 1 but get no verdict. [reasoned, by counting]

Replace the first four sentences of Section 2.4 with:

> Market by market, the answer is mixed. Search is close to a monopoly, and browsers have a dominant firm with about 70% worldwide. The other three classified markets are oligopolies. Mobile operating systems are a duopoly, and the UK's Competition and Markets Authority (CMA) gave both Apple and Google strategic market status in October 2025.

Replace the first sentence of Section 6 with:

> Digital markets are concentrated. Search and browsers have one dominant firm, while mobile systems, cloud and American digital advertising have two or three large ones.

A related contradiction: the abstract says there is "good evidence" that a product gains from its users in "search, messaging, social media and mobile systems". Table 3 rates messaging "Likely, not measured", and Section 3.4 leaves it out of the documented cases. Delete "messaging," from that sentence of the abstract.

### 3. The AI section draws a contrast that its own figures and newer figures from the same source contradict

**3a. The model layer is more concentrated than cloud, not less.**

Abstract:
> "In artificial intelligence, chips and cloud are concentrated, while about half of the businesses that pay for AI pay two model suppliers."

Section 5.5:
> "AI is concentrated at its base, about as much as the platform markets of 2019, and less locked in above it."

On the paper's own numbers, two firms take 86% of enterprise spending on models (Menlo, 55 plus 31) and about 95% of token spending (Ramp). Three firms take 61% of cloud spending. The difference between the layers is how secure the lead is, not how concentrated they are. This also counts against the claim in Figure 3 that AI markets stay concentrated "where increasing returns are strong". [data: arithmetic on the figures in Section 5.3 and `rq3_menlo_enterprise_llm_share.csv`]

**3b. The statement about consumers is out of date and now wrong.**

Section 5.5:
> "Among consumers, the firm gaining most is the one with the most existing users to carry over."

The paper stops at May 2026. Similarweb's figures for November 2026 are ChatGPT 55.6%, Gemini 23.6%, Claude 13.2%, Meta AI 1.1% and Copilot 0.1%. In December 2025 they were 66.0%, 20.5%, 2.0%, 0.3% and 1.2%. Over that year Gemini gained 3 points and Claude 11. Since May, Gemini has fallen and ChatGPT has risen slightly. The firm gaining most had no large consumer business from which to carry users over. [source: [OfficeChai, 10 December 2026, reporting Similarweb](https://officechai.com/ai/claude-takes-share-from-both-chatgpt-and-gemini-in-generative-ai-traffic-in-november-2026-similarweb-data/), opened through WebFetch; [The Decoder, 7 September 2026](https://the-decoder.com/chatgpt-claws-back-web-traffic-share-to-55-5-percent-as-geminis-brief-comeback-fades/) gives the same direction: ChatGPT 55.5%, Gemini 25.6% after 27.8% three months earlier.]

Check against the repository's own data: `rq3_statcounter_ai_chatbot_referrals_ww.csv` does not confirm the rise of Claude (between 1% and 3% of referrals from July to September 2026). It measures referrals to other websites, not visits, and the notes mark its last two months as anomalous. So the new figures rest on Similarweb alone, reported at second hand. Say so. Because the gain is Anthropic's, the author should open the source personally.

**3c. An unsupported inference about Nvidia.**

> "Its share moved by thirty points while its lead held, which again suggests returns that level off."

In the paper's own Epoch file, Nvidia's fall from 95.5% to 65% matches rises for Google (4.5% to 20%), Amazon and Huawei. These are customers designing their own chips and a Chinese supplier. That is not evidence about returns. Delete the sentence. [data]

Replacements:

Abstract, last sentence:
> Artificial intelligence is concentrated at every layer, but the leading supplier of models to businesses has changed, and about half of the paying businesses in one American sample use both leaders.

Section 5.4, second to fourth sentences:
> Similarweb estimates that its share of visits to generative AI websites fell from about 76% in June 2025 to about 53% in May 2026 and was about 56% in November. Google's Gemini rose from under 9% to about 27% and then fell to about 24%. Claude rose from about 2% to 13%. Google placed Gemini in Search, Android, Chrome and its office software, which is the linking of markets that Arthur described. Anthropic had no comparable products in which to place Claude.

Section 5.5, first two sentences, then the last but one:
> AI is concentrated at every layer. Three firms take 61% of cloud spending, and on Menlo's figures two take 86% of enterprise spending on models. The layers differ in how secure the lead is. In chips and cloud, which are costly to leave, the leaders have kept their places while their shares moved.

> Among consumers, an existing user base helped Google, but the largest gain over the past year went to a firm without one.

### 4. "Google outbid everyone" misstates the court's findings, and the reply to Liebowitz and Margolis rests on it

Section 4.1:
> "Bidding for default placement is a way of paying to bring a change about, and Google outbid everyone."

The liability opinion says something different (findings 323 to 327, pp. 112 to 113 of the slip opinion). Microsoft offered Apple 90% and then 100% of Bing's revenue. Apple still expected about 40 billion dollars from Google over five years, twice Microsoft's offer. Apple's executive also testified that there was "no price that Microsoft could ever offer", because of Bing's lower quality. The court concluded that there was no real price competition for the default. This helps the paper's argument about scale more than the present sentence does. It also supports the rival explanation, quality, and the paper should say so. [source: [opinion of 5 August 2024](https://www.cs.princeton.edu/courses/archive/fall24/cos109/dojvsgoogle.pdf), downloaded and read at those findings]

Replace that sentence and the next one with:

> Paying for default placement is one way to bring a change about. The US court found that Microsoft offered Apple all of Bing's revenue, and that Apple still expected twice as much from Google. A small rival cannot win such a contest even by giving everything away. But Apple also said that no price would have been enough, because Bing's results were worse.

Cut to make room: "Nobody can easily show whether a rival with the same data would have been better." It repeats the paragraph before. The list of primary documents can now cite the opinion itself instead of law-firm summaries for the points checked here (13 months of data equal to over 17 years of Bing's, 26.3 billion dollars, 89.2%, the quality study). I confirmed all four in the text.

### 5. Table 2 counts changes in two different ways, and the 2026 messaging data have an undisclosed break

**5a. Two measures in one column.** For search, browsers and mobile systems, the last column counts any three-month change at any time since January 2018. For messaging it compares two dates. The paper then ranks the rows against each other.

> "since 2018 the lead has changed in nine, mostly where the two are close to even."

> "In single countries they are stable in search and browsers, and less so in mobile systems and messaging."

I applied the messaging method to all rows: the leader on average in 2018 against the leader in the latest twelve months. [data: `data/raw/statcounter_national/`, same leader definition as the script]

| Market | Changed at least once (paper) | Different leader, 2018 and now |
|---|---|---|
| Search | 1 of 45 | 0 |
| Browsers | 3 of 45 | 1 (Switzerland) |
| Mobile systems | 9 of 45 | 2 (Luxembourg, New Zealand) |
| Messaging | not known | 7 of 36 |

So mobile systems are about as stable as browsers. Messaging is the exception. "Mostly where the two are close to even" is also weak: in five of the nine the gap is now more than ten points, and in Denmark it is 26. Lithuania is probably a fault in the data. The share of iOS there jumped from 29% to 65% in one month (December 2023) and fell back in February 2025. The Lithuanian browser change falls inside that period.

Replace the mobile sentences with:

> In mobile systems Android leads in 35 countries and iOS in ten, all of them high-income. The lead changed at least once in nine countries, but in most it changed back. On average over 2018 and over the latest twelve months, only Luxembourg and New Zealand have different leaders.

Head the last column "Different leader, 2018 and now" and enter 0, 1, 2 and 7. In the caption replace "The three changes in browsers lasted less than six months each" with:

> Under the three-month rule the lead changed at least once in one, three and nine countries.

Replace the sentence in Section 6 with:

> In single countries they are mostly stable too, and least so in messaging.

**5b. The 2026 survey was repeated after a fault, and the paper does not say so.** The 2026 report states that questions about individual social networks "both for any purpose and for news" were "repolled in all markets in the second half of March after an issue was discovered in the way these brands were presented to respondents" (Methodology). The repeat had about 1,000 respondents per market. Levels jumped: among the 35 countries I could match, the leading app's share rose in every one between the 2025 and 2026 reports, by 10 points at the median. The "78 (45 to 91)" in Table 2 is therefore not comparable with other years. [source: dnr26.txt, Methodology and note to Graph 33; data: [2025 report](https://reutersinstitute.politics.ox.ac.uk/sites/default/files/2025-06/Digital_News-Report_2025.pdf), downloaded and parsed]

The count of seven survives. All seven changes are already in the 2025 report, before the break: Belgium 60 to 43, Bulgaria 62 to 49, Croatia 65 to 42, Czechia 58 to 43, France 51 to 35, Greece 62 to 55, Portugal 67 to 33.

Replace in Section 7 "The messaging comparison rests on two online surveys, which list only the apps most used for news, and it says nothing about the years between them." with:

> The messaging comparison rests on two online surveys, which list only the apps most used for news. The 2026 questions were asked again in March, to about 1,000 people per market, after a fault in the first survey. Levels are therefore not comparable with 2018, but the seven changes already appear in the 2025 report.

**5c. Social media was collected for the same 45 countries and left out, and the paper does not say so.** The files are in the repository. Facebook leads in 42. The leader differs between 2018 and now in three (India, Japan and South Korea), and seven changed at least once. Leaving the row out is reasonable, because the series misses TikTok, but the paper should disclose it. [data] Add:

> The same count for social media, left out of the table because the series misses most use of TikTok, finds a different leader in India, Japan and South Korea.

Cut to make room: "Android also passed Windows across all devices in March 2017, but that reflects phones overtaking computers."

### 6. The messaging data fit Arthur less well than the paper says

Section 3.4:
> "Where the gains come from people one knows, as in messaging, different apps lead in different countries, which is what Arthur's model predicts when each country runs its own race."

Three facts in the paper's own files point the other way. [data: `messaging_leaders_dnr_2018_2026.csv`, `national_leaders.csv`]

- WhatsApp kept its lead in 16 of 16 countries. Messenger kept its lead in only 8 of 14. Both depend on users' contacts, so network effects alone do not explain the difference (Fisher exact test, p = 0.005). The paper reports the first figure and not the second.
- National leaders are converging. WhatsApp led in 16 countries in 2018 and leads in 23 now. Separate locked-in races predict lasting differences.
- Different national leaders do not need separate races. The race in mobile systems is worldwide, yet iOS leads in ten countries, all high-income. Income, not history, is the obvious candidate.

Replace the second paragraph of Section 3.4 with:

> The national data help to separate these accounts only in part. In messaging, different apps lead in different countries, which fits a separate race in each. Two facts fit less well. Messenger kept its lead in only eight of the 14 countries where it had it in 2018, while WhatsApp kept all of its 16, although both depend on users' contacts. And WhatsApp now leads in 23 countries, so national leaders are becoming more alike. In search and browsers one firm leads almost everywhere. That is a single outcome, and it cannot show whether an early lead or a better product produced it.

### 7. The predictions can fail without meaning what the paper says

**First prediction.** The threshold leaves a gap: "at least 21 of its 23" allows two losses, and the account is weakened only at "five or more". Three or four losses mean nothing. It is also safe. WhatsApp lost none of its 16 leads in eight years. The informative cases are the other leaders. At the 2018 to 2026 rate, about three of all 36 leads would change in three years. [data: 7 of 36 over eight years gives 2.8 expected, a 69% chance of three or fewer, and about a 6% chance of six or more]

> First, in at least 33 of the 36 countries in Table 2, the messaging app that led in 2026 will still lead in the Digital News Report of 2029. At the rate seen since 2018, about three would change. Four or five changes would narrowly refute the prediction. Six or more would show that leads built on users' contacts are weaker than I claim.

**Second prediction.** "If the figure falls below 25%, lock-in has arrived at the model layer." This does not follow. The calculation in Section 5 gives a minimum: Anthropic plus OpenAI minus all payers, divided by all payers. It falls when more businesses pay only for other suppliers, even if nobody stops using both. If payers rose from 57.8% to 62% in that way, the figure would fall from 49% to 39% with the same firms paying both. It would also fall if one supplier simply became better. The range from 25% to 40% has no meaning. The prediction also does not follow from the account, which says of dual use that "this may not last". [data: arithmetic]

> Second, on Ramp's data, at least 40% of the businesses that pay for AI will pay both Anthropic and OpenAI in every quarter to the end of 2028, computed as in Section 5. A lower figure would refute the prediction but would not show lock-in, because the calculation gives only a minimum.

**Third prediction.** Similarweb counts visits to websites. Section 7 says these estimates "miss assistants built into other products". Those are the main route by which Copilot, Meta AI and Gemini are distributed, so the measure omits the mechanism it is meant to test. Copilot (0.1%) and Meta AI (1.1%) hardly register. "The third partly extends a trend" is no longer true: since May 2026 Gemini has lost share and ChatGPT has gained (point 3b). The three stand at about 25% against 56%. [source and data]

> Third, on Similarweb's data, Gemini will exceed ChatGPT by December 2028. In November 2026 it had about 24% of visits against 56%. The measure leaves out assistants used inside other products, so a failure would show only that distribution did not bring visits to Google's own site.

The author should choose the threshold; the point is to name what the measure can show.

### 8. The policy argument assumes returns that never level off, after Section 3 found that they do

Section 4.3:
> "In Arthur's model, taxes and subsidies lose force as the leader's advantage grows."

Section 6:
> "correction becomes harder with time"

Arthur's result, that the subsidy needed "increases without bound" (p. 122), belongs to the case where returns keep increasing. The paper's best evidence is that in mobile systems they level off. If they do, the leader's advantage stops growing, and so does the subsidy needed. The paper uses the unbounded case for policy and the bounded case for market structure. [source: pp. 122 and 126; the step from bounded returns to a bounded subsidy is my reasoning from his payoff function on p. 125]

> In Arthur's model, the subsidy needed to change users' choices grows without limit while returns keep increasing (Arthur, 1989, p. 122). Where returns level off, it should stop growing, although it may still be large.

> and correction becomes harder for as long as returns keep increasing

Cut to make room, in Section 4.3: "Interoperability, data portability and data sharing are of this kind." Move the three nouns into the sentence before it.

### 9. The choice-screen test: one missing result and one wrong figure

**9a.** Section 3.3 (Default or choice?):
> "Allowing for a separate EU trend, the estimates are −0.14 and −0.15 points, and neither can be told apart from zero."

The numbers match the files. But the text treats the trend as a repair, and Appendix A shows that it fails its own check. With the EU trend included, a false start date of March 2023 still gives −0.57 points (p = 0.006). The monthly data show why. The gap between the EU and the comparison countries fell by about half a point between January and April 2023, and then rose and fell without a steady direction until February 2024. A straight line does not describe that. [data: `dma_robustness.json`, `placebo_wcr`; monthly gap from `dma_panel.csv`] Add after that sentence:

> That correction is not secure either: with it, a false start date of March 2023 still gives −0.57 points (p = 0.006). The test makes a loss of more than about two points unlikely. It cannot tell a small effect from none.

Cut to make room: the last sentence of the section, on Japan ("Google's mobile share there in 2026 was 0.4 points lower [...] since 2021"). The sentence before it already says the screens are too recent to judge.

**9b.**
> "Safari users on iPhones, about a third of EU mobile page views, saw no search-engine screen."

The repository gives Safari 29.3% of EU mobile page views before March 2024 and 26.9% in 2025. A third (33%) is the share of iOS as a whole. [data: `dma_did_results.json`, `safari_mobile` and `ios_share`, unweighted country means] Replace "about a third" with "between a quarter and 30%".

**9c.** Appendix A does not mention that the share of iOS moved 3.1 points more in the EU than in the comparison countries after March 2024 (95% interval 0.1 to 6.0). A change in the mix of phones can move Google's share by itself. [data: same file] Add to the last paragraph of Appendix A, in place of its last two sentences (the Safari proxy, to which the paper gives little weight):

> The share of iOS itself rose 3.1 points relative to the comparison countries (0.1 to 6.0), so part of any change may reflect the mix of phones.

---

## Length

The replacements above are longer than the text they replace by about 190 words after the cuts named beside them. These further cuts, 200 words together, cover that. The matching references go too. The first two make unsupported claims and should go in any case.

| Section | Sentence to cut | Words | Reason |
|---|---|---|---|
| 5.2 | "Its share moved by thirty points while its lead [...]" | 17 | unsupported (point 3c) |
| 6 | "For someone building products, the account suggests that advantage [...]" | 28 | Section 3 does not support it, and Section 4.2 reports that most changes of leader went to a better product (Tellis et al.) |
| 3.1 | "An experiment with 14,341 participants showed a similar process. [...]" | 31 | not a digital market and not used again |
| 6 | "The thesis put this mechanism in the background. It [...]" | 22 | repeats Section 1 |
| 4.4 | "The benefits are also large. In online experiments users [...]" | 25 | not used in the argument; then start the next sentence with "A service can be valued" |
| 3.4 | "A pioneering brand can also keep an advantage without [...]" | 13 | a fourth rival account that is not used again |
| 2.4 | "Alphabet owns three of the four leaders in Figure [...]" | 10 | repeats Section 2.3 |
| 2.3 | "A six-month rule gives the same result. [...]" | 7 | robustness detail; can move to the note of Figure 1 |
| 3.2 | "and a study of a market for local services [...]" | 19 | a second example of the same point |
| 2.2 | "In June 2019 eMarketer cut its estimate from 47% [...]" | 18 | both figures are in Table 1 |
| 2.2 | "Microsoft's was 18% and then 19%, and Google's reached [...]" | 10 | shown in Figure 3 |

---

## Minor problems

1. **CMA on browsers.** The paper says the CMA "calls the evidence from market participants mixed", and Table 3 says "Regulator calls the evidence mixed". Paragraph 2.113 reads: "to some extent mixed, but on balance suggests that web compatibility acts as a barrier for smaller browsers". The second half is missing. Write: "calls the evidence mixed but finds that on balance it shows a barrier for small browsers". [source]
2. **Poland.** The 6% and 81% are for *core* general marketplaces. Among all general marketplaces Allegro has 64%, Temu 12% and Amazon 5%, so a late entrant did gain a place. Write: "about 6% of traffic to core general marketplaces, against 81% for Allegro, or 5% and 64% when platforms such as Temu (12%) are included". [source: OECD chapter 7, Tables 7.1 and 7.2, through WebFetch]
3. **Table 3, marketplaces.** "Amazon has not caught Allegro" is a stable leader, which the paragraph above the table says is not evidence of increasing returns. The OECD does make the specific finding. Write: "OECD finds that network effects hold back Amazon in Poland (2026)". [source, same page]
4. **Table 3, mobile.** "Entrants failed for lack of apps (CMA)" should be "Entrants say they failed for lack of apps (CMA)". The CMA reports submissions (6.141(b)); its own finding is that network effects are a barrier (6.143). The text of Section 3.2 has this right. [source]
5. **Mobile systems, a rival cause.** Paragraphs 6.147 and 6.148 of the same decision say that Google's agreements limit rival versions of Android. In Section 3.2 replace "explains why there is room for two systems and not for a third" with "is consistent with room for two systems and not for a third, although Google's agreements with phone makers also limit entry". [source]
6. **Korea.** "Google leads search in all of them" and "Google in 45" hold only on StatCounter's measure, and the paper itself quotes 63% for Naver. Write "On this measure Google leads search in all of them". [data]
7. **"Main messaging app".** In eight of the 36 countries the tables list only one messaging app, according to the data file's own notes. In the United States the 2024 and 2026 tables list Messenger and not WhatsApp, and the 2025 table lists WhatsApp and not Messenger. Add to the caption: "In eight countries only one messaging app is listed." None of the seven changes is in these eight. [data and source]
8. **"Polarisation was increasing" is rejected on one series.** Table 1 gives better support: the share rose in three rows and fell in five. Write: "is not supported: in Table 1 the leader's share rose in three markets and fell in five." [data]
9. **Section 4, opening.** "Much reasoning about competition" names nobody, so it reads as a straw man, although the next sentence limits the damage. The paper already cites holders of all three views: Demsetz (1973), Evans and Schmalensee (2002) and Easterbrook (1984). Put the names in the sentence and cut "Neither law nor economics treats them as rules." Change "Increasing returns show when each assumption fails" to "Increasing returns suggest when each may fail". That Demsetz and Easterbrook hold these views is from general knowledge. [UNVERIFIED in the texts]
10. **Section 4.2.** "an incumbent that carries its users into the new technology keeps its lead, as Google did with search on phones" is a rule drawn from one case. Write "can keep". Arthur's own statement that lock-in lasts only as long as a technology wave is in the 1996 article, p. 103, and could be cited there. [source]
11. **Section 4.1.** Add p. 127 to the citation of Arthur (1989, p. 122). Remark 2 on p. 127 makes the paper's point directly: be "cautious of any exercise that seeks the means by which the winner's innate 'superiority' came to be translated into adoption". [source]
12. **Rounding.** The medians for search (88.5) and messaging (78.5) are printed as 88 and 78. Print 89 and 79, or one decimal. [data]
13. **Meta passing Google in advertising in 2026** is still given as a forecast at the end of 2026. Say whether it happened, or that it is not yet known. [UNVERIFIED]

---

## What is sound

- **The script reproduces.** `national_leaders.py` rewrites its CSV byte for byte, and every number in the first three rows of Table 2 matches apart from the rounding above. Every leading-app figure in the messaging file appears for that app in the tables of the 2018 and 2026 reports. [data and source]
- **The reading of Bresnahan, Orsini and Yin is right.** The elasticity is the change in the log of a platform's total app attractiveness for a change in the log of its installed base, about 0.02 for both systems. "With 1% more users, the attractiveness of a system's apps rose by about 0.02%" is correct. So is "would probably tip against it" ("The small platform is likely to tip out"). The 1.5% from Singh et al. is also right. [source]
- **Arthur is reported accurately** in Section 3.1, on pp. 121, 122 and 126 of the 1989 article and pp. 103 and 106 of the 1996 one. This includes his support for regulatory restraint and his rule against head starts. [source]
- **The CMA paragraphs on mobile systems** (6.139 to 6.143) are reported accurately in the text. [source]
- **The choice-screen figures** in the text and Appendix A match the files. I reproduced the main estimate (−0.75) and the pre-period trend estimate (−0.15). Estimating trend and effect in one step gives a slightly narrower interval than the one printed, so the printed one is not too optimistic. The refusal to read −0.75 as the effect of the screens is right. [data]
- **The court figures on search data, payments and share** are in the opinion. [source]
- **The definition of the question, the disclosure of AI assistance and of Anthropic's stake, and the statement that the account was built after the outcomes** are all good practice and should stay.

## Not verified

Decarolis et al. on the 2020 screen and Turkey; Tellis et al.; Crémer et al., p. 23; Furman et al., para. 1.112; the Ramp figures of May, November and December 2026; Synergy, eMarketer, Pew and InternetTrend figures; the remedies judgment and appeals; the statements on WhatsApp interoperability; Farronato et al. and Cullen and Farronato beyond the notes.
