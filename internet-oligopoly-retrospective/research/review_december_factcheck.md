# December fact-check, 26 December 2026

Checked: `internet-oligopoly-retrospective.md` (line numbers "md N"), with `paper.tex` compared for numbers and citations. No network used. No paper, data or script file edited.
Verdict counts are per table row; several rows group related claims.

## WRONG and IMPRECISE

| # | Claim (quoted) | Section | Verdict | Evidence | Corrected wording |
|---|---|---|---|---|---|
| 1 | "Nvidia designed 95.5% of the new AI computing power installed in 2022" | 5, md 182; Fig. 3a | WRONG | `data/raw/epoch_ai_chip_sales_timelines_by_chip.csv`: AMD, Amazon, Huawei, Cambricon have no row before 2024-01-01; Google starts 2022-10-01; Nvidia starts 2022-01-01. 95.5% is a coverage artefact. 2023 (85.0%) has the same fault. `rq3_epoch_ai_chip_sales_designer_share.csv` shows the missing data as 0.0. | Drop the 2022 and 2023 figures: "Epoch AI's estimates, comparable across designers from 2024, give Nvidia about 65% in 2024 and 2025." Start Fig. 3a in 2024. |
| 2 | "and about 75% in 2026, a figure that includes projected quarters" | 5, md 182; Fig. 3a | WRONG | Same file: in 2026 Nvidia has four quarters (to Oct-Dec), Google three, AMD, Amazon, Huawei only two (to Apr-Jun). On Jan-Jun 2026, which all have: Nvidia 64.9%, Google 22.4%, Amazon 4.6%, AMD 4.3%, Huawei 3.6%. The apparent rebound comes from unequal coverage. | "and about 65% in the first half of 2026." |
| 3 | "The share it lost by 2024 went largely to Google and Amazon..., to AMD, and to Huawei" | 5, md 182 (also "shares moved" for chips, md 202) | WRONG | No 2022 data for Amazon, AMD or Huawei (row 1), so no transfer of share can be measured. | Delete the sentence. In md 202 do not say Nvidia's share moved unless on another source; on comparable data it is flat (2024 to mid-2026). |
| 4 | "in eight countries only one messaging app is listed" | Table 2 caption, md 67 | WRONG | `messaging_leaders_dnr_2018_2026.csv`: `second_2026` is blank for 20 of the 36 (matches country pages in `/tmp/ver/dnr26.txt`, e.g. Germany, Sweden, Switzerland, UK, Turkey). Blank in both years: 9 (Denmark, Finland, Hungary, Netherlands, Norway, Spain, US, Japan, South Korea). The note "only one messaging app" is on 8; South Korea lacks it (dnr18 lists Band there, which may explain 8 if Band counts). | "in 20 of the 36 countries the 2026 report lists only one messaging app" |
| 5 | "interim measures on Meta's WhatsApp policy, IP/26/1276 (June 2026)" | Primary documents, md 276 | WRONG | Nothing in the text refers to Meta's WhatsApp policy or interim measures (the 2021 privacy change and interoperability are different matters). | Remove it from the list. |
| 6 | "eMarketer expected Meta's net revenue to pass Google's in 2026" | 2, md 46 | IMPRECISE | `research/01_rq1_concentration.md` l.15: net advertising revenue, $243.5bn against $239.5bn; `review_factcheck.md` l.62. It is worldwide, but the sentence sits among US figures. | "Meta's worldwide net advertising revenue to pass Google's" |
| 7 | "Apple still expected twice as much from Google" (after "Microsoft offered Apple all of Bing's revenue") | 4, md 144 | IMPRECISE | `/tmp/ver/opinion.txt` l.6388-6424: the "double the $20 billion" compares Google's about $40bn with Microsoft's $20bn offer at a 90% revenue share, not with the 100% offer. | "Microsoft offered Apple 90% and later all of Bing's revenue, and Apple expected about $40 billion from Google over five years, twice the value of the 90% offer." |
| 8 | "it could lower the quality of its results without losing revenue" | 4, md 164 | IMPRECISE | opinion.txt l.2860-2875: the tested degradation went with a 0.66-0.99% fall in search revenue (p. 154 of the opinion words it more strongly). | "without losing significant revenue" |
| 9 | "a rival must both offer a better product and persuade users to move together (Crémer et al., 2019, p. 23)" | 4, md 140 | IMPRECISE | `/tmp/fc2/cremer.pdf`: this statement is on printed p. 36 (and p. 2), and reads "better quality and/or a lower price". p. 23 only says network effects can stop a superior platform. | "a rival must offer better quality or a lower price and also persuade users to move together (p. 36)" |
| 10 | "digital platform markets 'cannot generally be considered freely contestable' (... para. 1.112)" | 4, md 150 | IMPRECISE | `/tmp/dl/furman.txt` l.2168: the subject is "established digital platform markets". | "established digital platform markets" |
| 11 | "The 2026 questions were asked again in March, to about 1,000 people per market" | 7, md 218 | IMPRECISE | dnr26 methodology (near l.180-215): only the social media, messaging and video network questions were repolled in all markets. | "The 2026 questions on messaging and social networks were asked again" |
| 12 | "the main messaging app" (Norway counted as Messenger; "seven"; Meta "31 in 2026") | 2, md 58; Table 2 | IMPRECISE | dnr26 Norway page: Snapchat 64%, Messenger 60%. dnr18.txt l.5187 counts Snapchat among messaging apps. Counting it gives 8 changes and Meta leading in 30. | Add: "Snapchat is treated as social media; counting it, Norway's leader would also have changed." |
| 13 | "the CMA warned in 2024 that personalisation and customisation could have this effect" | 5, md 194 | IMPRECISE | `research/04_policy_lit.md` l.181: the customisation lock-in point is in the Initial Report of September 2023 (paras 4.36, 4.46-4.47), not listed; the April 2024 paper (para 49) speaks of personalisation and tipping. | "the CMA warned in 2023 and 2024 ...", and add the 2023 report to the sources. |
| 14 | Fig. 1 header: "In these four markets the leader last changed in 2012" | Fig. 1, `make_figures.py` fig1 | IMPRECISE | `leader_changes_by_rule.csv`: search never changed, social media last changed August 2009. | "No leader in these four markets has changed since 2012" |
| 15 | "Menlo Ventures, The State of Enterprise AI (2025 and November 2026 reports)" | Primary documents, md 276 | IMPRECISE | Fig. 3 source line cites 2024, 2025 and 2026; `rq3_menlo_enterprise_llm_share.csv` takes Anthropic's end-2023 12% from the 2024 report. | Add the 2024 report. |
| 16 | Claims with no primary source in the list: CMA gave **Google** strategic market status (md 73); where the March 2024 screens appeared (md 114); Japan's screens since December 2025 (md 124); the stakes in OpenAI and Anthropic (md 194) | 2, 3, 5 | IMPRECISE | md 276 lists only the Apple SMS decision, Google's 2019-2021 Android blogs, and nothing for Japan or the stakes. | Add the CMA Google mobile decision (22 October 2025), Google's and Apple's DMA compliance documents, Japan's Mobile Software Competition Act guidance, and the investment announcements. |

## CORRECT

| Claim | Section | Evidence |
|---|---|---|
| Thesis: Milan; "ever more polarized"; "more than 49 percent"; Facebook 53%; Google 90%; "If numbers do not lie... resounding yes"; "first-takes-it-all"; no Arthur | 1, 2 | thesis PDF in uploads, pp. 16-17 (images: 49 percent, first-takes-it-all, 53.26, 89.95); `thesis_2019_fulltext.txt` l.2316, 2334 |
| Table 1 StatCounter rows 92.6/90.6, 63.3/69.0, 75.7/69.3, 69.1/73.6 (recomputed from raw); YouTube 73/84; Amazon 37.7/35.7; cloud 33/26; ads 73.9/71.9; dates in caption | 2 | `data/raw/statcounter/*_ww.csv`; `rq1_*.csv` |
| "rose in three markets and fell in five"; eMarketer 47% to 37.7%; Microsoft 18 to 19; Google 16; 61%; about 72% | 2 | same |
| "89.2% of American general search" (the data year is 2020) | 2 | opinion.txt l.950, 8800 |
| Three changes of leader and their months; same on six months; "none since"; more than fourteen years; three of four leaders are Alphabet's | 2, 4 | `leader_changes_by_rule.csv`, `leader_spells.csv` |
| 45 countries; Google 45; Chrome 45; 35 Android, 10 iOS (all high income); medians and ranges 89 (48-98), 65 (36-90), 65 (51-94), 79 (45-91); 0, 1, 2, 7; three-month changes 1, 3, 9; Korea dates; social differences India, Japan, Korea | 2, Table 2 | `national_leaders.csv` |
| 36 countries; WhatsApp 23, Messenger 8, Viber 2, Line 2, KakaoTalk 1; seven named changes and two ties; Meta 32 and 31 (Snapchat: row 12); 8 of 14; 16 of 16; seven already in 2025 report; Australia; shares match country pages | 2, 3 | messaging csv; dnr18, dnr25, dnr26 |
| Appendix B lists 45 and 36 countries, no duplicates, matching the data | App. B | script lists; csv |
| Pew TikTok 21% to 37%; FTC v. Meta and its reasoning; SMS October 2025; six gatekeepers | 2, 3 | research notes 01, 05a; figures taken as read |
| Arthur 1989 pp. 121-122, 126, 122/127; 1996 pp. 103, 106; 2013 | 3, 4 | page images of the PDFs |
| 26.3 billion in 2021; 13 months and 17 years; default contracts and scale; supracompetitive prices; Cue "no price"; Bing "even better" | 3, 4 | opinion.txt l.2253, 5816, 6440-6466, 14356 |
| Ad tech "self-reinforcing" loop, April 2025, unlawful conduct | 3 | adtech.txt l.1396-1404 |
| Bursztyn 55/39, 47/37 and "prefer nobody used it"; Griggio; Singh 1%/1.5%; Bresnahan 0.02 and one eighth (per note); CMA developers, browsers, "to some extent mixed", cloud costs and under 1% switching; Poland 64/12/5; Farronato; Cullen; Chiou; Bajari; Schaefer | 3 | traps.txt, singh.txt, cma_*.txt, cloud.txt; notes 02, 05b, 05c |
| All choice-screen estimates, intervals, p-values, 2.4%, "add about a third", 27-29% Safari, eight countries, about two points | 3, App. A | `dma_did_results.json`, `dma_robustness.json`, `dma_extended_2026.json` |
| Every row and footnote number of Table 4; 96% (87% to 99%); iOS 3.1 (0.1 to 6.0); Korea, Turkey, Japan remarks; Fig. 2 image and text agree with these | App. A, Fig. 2 | same; `dma_panel.csv` |
| Decarolis under 2, Turkey 12, Russia 7 (per note, VoxEU on the working paper) | 3, 7 | `02_rq2_mechanisms.md` l.101 |
| Training cost 2.4 times; open-weight lag four months | 5 | `03_rq3_ai_stack.md` l.97, 101 |
| Ramp 34.4/32.3, 45.6/40.6, 57.8, 52%, token range 56.5-60.7 and 35.2-38.8, "at least 49%" (28.4/57.8 = 49.1%) | 5, 6 | figures taken as read; `rq3_ramp_ai_index.csv` |
| Menlo 50, 55/31/9, 86% | 5, Fig. 3c | `rq3_menlo_enterprise_llm_share.csv` |
| Similarweb 76, 53, 55.6; Gemini under 9, about 27, 24; Claude 2, 13; "largest gain over the past year" (Claude +11, Gemini +3 since December 2025, not stated in the paper) | 5, Fig. 3d | notes 03 l.139; `review_december_referee.md` l.86; given figures |
| Prediction: 33 of 36, about three, four or more | 6 | 7 changes x 3/8 years = 2.6 |
| Grinnell quotation (as quoted in the search opinion); WhatsApp interoperability, off by default, Signal and Threema; remedies dates | 4 | opinion.txt l.7596; note 05a l.75 |
| Tellis 19 markets, 3.8 years, quality (quality result from the working paper only); Hagiu-Wright (working paper); Liebowitz-Margolis; Syrmoudis; Narechania | 4, 5 | notes 02, 04; `review_factcheck2.md` |
| 45 cited keys = 45 reference entries, with matching years; nothing uncited | References | `paper.tex`, `paper.bbl`, md 228-272 |
| Numbers in md and tex agree; abstract agrees with body and Table 3 | all | token comparison |

## NOT CHECKED

| Claim | Source that would settle it |
|---|---|
| "InternetTrend put Naver at 63% of Korean search in 2025" (md 56; not in data or research notes) | Yonhap, January 2026 |
| Remedies court "wrote that generative AI had changed the course of the case"; detail of the remedies ordered | Remedies opinion, 2 September 2025 |
| Goldstein and Salib's argument and page range | Minnesota Law Review Headnotes 110 |
| "Microsoft holds a stake in OpenAI, Amazon and Google hold stakes in Anthropic": true per notes but possibly incomplete. `03_rq3_ai_stack.md` l.155 reports a Microsoft investment in Anthropic; from my own background knowledge, not verified, Amazon also announced an investment in OpenAI in 2026 | The companies' announcements |
| Theory attributions (Cabral; Halaburda; Biglaiser; Demsetz; Gilbert-Newbery; Reinganum; Schmalensee; Shaked-Sutton; Sutton; Evans-Schmalensee; Easterbrook; Farrell-Saloner; Katz-Shapiro; David; Prat-Valletti; Berry et al.; Cottier beyond the growth rate); Brynjolfsson "thousands of dollars"; Watzinger | The articles |
| Volume, issue and page numbers of the references, apart from Arthur's three | Publisher or Crossref records |
| "The two studies are a decade old in their data" (Singh yes, 2013-14; Bresnahan's data years not confirmed) | Bresnahan, Orsini and Yin (2020) |
| Cloud 33% is for Q4 2019 rather than the full year (`rq3_cloud_infrastructure_shares.csv` says the page did not say) | Synergy release, 4 February 2020 |
| Nvidia design costs, software lock-in and skills; Menlo and Ramp counting cloud purchases | Not cited in the paper |
| US remedies, UK decision and AI summary dates affecting comparison countries | Official announcements |
| Section 7's account of what the assistants read in full | Session records |
