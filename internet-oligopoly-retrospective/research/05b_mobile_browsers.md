# 05b. Increasing returns in mobile operating systems / app stores and in browsers

Compiled 26 December 2026. Russia excluded.

**Reading labels used below**
- RAW = PDF downloaded and the quoted passage read in the extracted text (only the passages cited, not the whole document).
- FETCH = page opened with WebFetch, which returns a small model's answer about the page, not the page text. Often only part of a long document. Verify before quoting.
- ABSTRACT ONLY / SNIPPET ONLY = as stated.

**Types**: a = measured or described feedback; b = entry failing for lack of scale; c = switching; d = why the market stays shared; NS = not specific to increasing returns.

## 1. Verdicts

**Mobile OS and app stores.** Indirect network effects are supported as a barrier to a THIRD platform: structural estimates find a two-sided feedback (mostly working papers), and the CMA reports that Microsoft, Samsung and Mozilla attribute their failed entry to too few developers. A stable duopoly fits bounded returns: Bresnahan, Orsini and Yin find app attractiveness barely responds to installed base at US scale but would respond much more for a small platform. What is NOT demonstrated is that a small early lead decided which firms lead, since iOS and Android displaced earlier leaders. Low switching is well measured but is a source of persistence that also reflects satisfaction, brand and price segment, so it is not specific. Overall: demonstrated enough for "entry barrier", plausible only for "path dependence".

**Browsers.** Increasing returns are plausible, not demonstrated by measurement. The CMA (2025) finds that web compatibility creates an indirect network effect favouring large engines, but calls the market-participant evidence mixed, and its developer evidence is qualitative and non-representative. I found no estimate of the size of the effect and no measured rate of site breakage. Internet Explorer displacing Netscape and Chrome displacing Internet Explorer show the lead can be reversed, and the one older study I saw (abstract) credits distribution, not network effects alone.

## 2. Evidence cards

### Mobile

**M1. Two-sided feedback, handsets and apps (type a).**
- Singh, A., Hosanagar, K., Nevo, A. "Network Externalities and Cross-Platform App Development in Mobile Platforms". Working paper (Wharton). Year not on the pages read; data 2013-2014. No journal, volume, pages or DOI seen.
- 1% more apps raises smartphone sales by 1.5% (first specification); platform utility elasticity 1.3% in the full model. Delayed app entry cost Android about $208M (2013) and $260M (2014) in handset revenue. 64.6% of the cross-platform apps in the sample launched on Apple first.
- https://marketing.wharton.upenn.edu/wp-content/uploads/2021/09/09.29.2021-Singh-Amandeep-PAPER1-appmarket.pdf (RAW)

**M2. Structural estimates of both sides (type a).**
- Sun, Y. (2012). "The Value of Branding in Two-Sided Platforms". Working paper, 27 November 2012 (Rotman). No journal/DOI.
- Platforms: iPhone, BlackBerry, Android (not Windows Phone). Demand coefficient on log(apps) 0.447 (s.e. 0.225) in the preferred model; 0.393 and not significant in another. Supply coefficient on log(installed base) 1.224 (OLS) to 1.330 (IV, s.e. 0.103).
- https://ftp.zew.de/pub/zew-docs/veranstaltungen/ICT2013/Papers/ICT2013_Sun.pdf (RAW for abstract and coefficients)

**M3. App quality and tablet demand (type a; tablets, not phones).**
- Doan, T., Manenti, F. M., Mariuzzo, F. (2020). "Platform competition in the tablet PC market: The effect of application quality". Marco Fanno WP 266. Published version not checked.
- App quality raises demand for own-platform tablets. Removing the lowest-rated 10% of apps raises UK shares by about 6.65% (Apple) and 3.80% (Android).
- https://www.economia.unipd.it/sites/economia.unipd.it/files/20200266.pdf (FETCH)

**M4. Why two platforms persist, and why a third tips out (types a, d). Most useful single paper.**
- Bresnahan, T., Orsini, J., Yin, P.-L. (2020). "Heterogeneous Applications and Platform Competition: Mobile Apps". Working paper dated 30 September 2020. No journal/DOI.
- Elasticity of app attractiveness to installed base about 0.02 for both iOS and Android in the US. Implied bound on iPhone demand elasticity to iOS app availability above 25 (authors call it implausibly large), falling to about 3.1 in a market one sixth the US size or for a hypothetical third platform with one eighth of the iOS base. A third US platform would have needed to be far larger than Windows Mobile ever was. Depends on extrapolating app supply and demand across platforms and countries.
- https://questromworld.bu.edu/platformstrategy/wp-content/uploads/sites/49/2022/07/PlatStrat2022_paper_20.pdf (FETCH, first 100k of 119k characters; direct download returned 403). Check the exact definition of the two elasticities before citing.

**M5. Developer multi-homing and no imminent tip (type d).**
- Bresnahan, T. F., Davis, J. P., Yin, P.-L. (2015). "Economic Value Creation in Mobile Applications". In A. B. Jaffe and B. F. Jones (eds.), *The Changing Frontier: Rethinking Science and Innovation Policy*, University of Chicago Press, pp. 233-286. No DOI on the page.
- About 64% of ~1,231 top apps (January 2013) available on both iOS and Android by developer websites, about 23% by comScore usage measure; in a ~4,000-app sample 23% of Android and 29% of iOS apps multi-home. Authors see no imminent tip, but describe possible temporary stasis near an unstable equilibrium.
- https://www.nber.org/chapters/c13044.pdf (citation, FETCH); https://www.nber.org/system/files/chapters/c13044/revisions/c13044.rev0.pdf (figures, FETCH). The 64% vs 23% gap depends on measure; check the text.

**M6. Regulator finding of indirect network effects and failed entry (types a, b).**
- CMA (October 2025), Apple mobile platform SMS decision, paras 6.139-6.143.
- Finds strong indirect network effects, especially for native apps. Microsoft, Samsung and Mozilla each submitted that their entry failed for want of app developers (6.141(b); submissions redacted). Amazon Fire Phone: narrow app selection, including no Google apps, given as one reported reason; UK launch September 2014, exit a year later. Web content is written once, so the effect is weaker there (6.142).
- https://assets.publishing.service.gov.uk/media/68fb86f430c331c88be6f0cb/Final_decision_report.pdf (RAW)
- Caveat: these are parties' own explanations. The Fire Phone and Huawei cases mix scale with a missing supplier (Google apps).
- Same finding earlier: CMA, Mobile ecosystems market study final report (2022), paras 3.132-3.135, a "chicken and egg" problem; 3.126 cites exit or failed entry of Microsoft and Amazon. https://assets.publishing.service.gov.uk/media/63f61bc0d3bf7f62e8c34a02/Mobile_Ecosystems_Final_Report_amended_2.pdf (FETCH)

**M7. Money did not buy Windows Phone enough apps (type b).**
- Trade press, 16 June 2013: Microsoft ready to pay "$100,000 or more" for apps on Windows Phone. https://www.windowscentral.com/microsoft-pay-out-100000-get-developers-coding-windows-phone (FETCH). It is a report, not a Microsoft statement, and gives no total spend. Pair with M6 for the outcome.

**M8. Firefox OS (type b, weak).**
- December 2015: Mozilla's Ari Jaaksi said it could not "offer the best user experience possible". This does NOT name scale as the cause (the 2025 CMA submission in M6 does name developers).
- https://tollbit.theregister.com/2015/12/11/mozilla_leaves_mobile_os_android_looks_invincible (FETCH). The same article lists Tizen and BlackBerry as making little dent, without establishing why.

**M9. HarmonyOS (type b and counter-evidence).**
- Counterpoint Research, smartphone sales share Q3 2026. China: Android 60%, HarmonyOS 22%, iOS 18%. Global: Android 74%, iOS 21%, HarmonyOS 5%.
- https://www.counterpointresearch.com/insights/global-smartphone-os-market-share/ (FETCH)
- CMA 2025 para 6.81: Huawei lost Google services in May 2019; last new UK model early 2023; HarmonyOS has some traction in China (RAW).
- Reading: inside China, where Google Play was not the incumbent store (my background premise, not checked in a source here), a late entrant passed iOS. Outside China it did not. This is consistent with scale in apps mattering, but it is a natural experiment with many confounders (brand, home-market support, policy). It is NOT a causal estimate.

**M10. Switching rates (type c; persistence, not specific on its own).**
- CMA 2025 paras 6.37-6.39, consumer survey (2,851 users per FETCH): at last replacement 4% of iPhone users moved to Android and 85% did not consider it; 14% of Android users moved to iOS and 76% did not consider it; overall 9% switched.
- Paras 6.44-6.45: iOS to Android 2% premium (>£600), 5% (£301-600), 14% (£300 or less); Android to iOS 20%, 13%, 6%.
- Para 6.58-6.60 (FETCH): the CMA says satisfaction and barriers may both explain low switching and it cannot robustly separate them.
- Same report URL as M6 (RAW for 6.38-6.39 and 6.44-6.45).

**M11. Inertia estimate (type c).**
- Grzybowski, L., Elsas-Nicolle, A. (2021). "Estimating Consumer Inertia in Repeated Choices of Smartphones". *Journal of Industrial Economics* 69(1): 33-82. DOI 10.1111/joie.12239.
- 9,799 subscribers of one operator, July 2011 to December 2014: significant inertia; without switching costs Android and smaller systems would gain share from iOS. No magnitudes read.
- https://econpapers.repec.org/RePEc:bla:jindec:v:69:y:2021:i:1:p:33-82 (ABSTRACT ONLY)

**M12. Multi-homing and differentiation today (type d).**
- CMA 2025: all but one of 55 native app developers interviewed distribute on both stores; a Google-commissioned survey of 500 UK/EU developers has 80-90% using two or more stores (range redacted) (footnote 505, RAW). Developers do not generally prioritise Play over the App Store (6.92, RAW). The two serve distinct user groups (6.89-6.90, FETCH). Apple had 82% of buyers spending over £600 in 2024 (6.84, FETCH).
- Fully multi-homing developers mean app availability no longer separates the two leaders, which helps explain why neither runs away.

**M13. NS, do not use as evidence of increasing returns:** shares (Apple [50-60]%, Google [40-50]% in the UK), commissions of 30%, non-Google platforms under 1% of UK supply, Apple's WebKit requirement.

**Context (type a, cross-country, not a network-effect estimate).** Giachetti, C. (2026). "Rivalry enablers in ecosystems: The role of dominant operating system platform openness across diverse national contexts". *Long Range Planning* 59, 102620. DOI 10.1016/j.lrp.2026.102620. 190 countries, 2009-2019. It assumes network effects rather than testing them. https://cris.unibo.it/retrieve/handle/11585/1053350/a92adbdc-2b43-4047-bebc-86fc60c44ed7/Giachetti-2026_LRP.pdf (FETCH)

### Browsers

**B1. Regulator statement of the feedback (type a, not quantified).**
- CMA (2025), Mobile browsers and cloud gaming market investigation, final decision report, paras 2.110-2.112: more users of an engine makes sites more likely to be built for it, which attracts users; this disadvantages smaller engines and entrants.
- https://assets.publishing.service.gov.uk/media/67d1abd1a005e6f9841a1d94/Final_decision_report1.pdf (RAW)

**B2. Developers test the big browsers (type a, qualitative).**
- Jigsaw Research (2024) for the CMA: 47 UK developers interviewed in 2023, 13 re-interviewed 2024. Typically built for Chrome first, then checked Safari, sometimes others.
- https://assets.publishing.service.gov.uk/media/667d1936aec8650b100900af/Jigsaw_web_developer_qualitative_research_full_report.pdf (FETCH, first part only)
- CMA paraphrase (RAW, 2.112(a)): testing targets the largest browsers. Not representative.

**B3. A vendor changed code base because of compatibility (type b).**
- CMA 2.113(e): an unnamed vendor says web-compatibility network effects led it to change code base (names redacted). RAW, same URL as B1. Do NOT attribute this to Microsoft.

**B4. Microsoft's move to Chromium (type b, partial).**
- Joe Belfiore, Microsoft, 6 December 2018: aim to "create better web compatibility for our customers and less fragmentation of the web for all web developers"; also wider platform coverage and a simpler test matrix.
- https://blogs.windows.com/windowsexperience/2018/12/06/microsoft-edge-making-the-web-better-through-more-open-source-collaboration/amp/ (FETCH)
- The post as fetched does not say Edge lacked scale. Reading it as a network-effect exit is interpretation, although a firm with ample money giving up its own engine for compatibility is consistent with it.

**B5. Mozilla's account (type a/c, interested party).**
- When key services fail in a rival browser, users switch back (CMA 2.113(c), RAW). Mozilla keeps a dedicated web-compatibility team.
- https://assets.publishing.service.gov.uk/media/66d6d175c63bb34da0709f1f/Mozilla__WP_1__2___3_-_TO_BE_PUBLISHED.pdf (FETCH; no counts of broken sites)

**B6. Early browser war (types a, evidence on reversibility).**
- Bresnahan, T. F., Yin, P.-L. (2010). "Economic and Technical Drivers of Technology Choice: Browsers". NBER chapter in *Contributions in Memory of Zvi Griliches*, pp. 629-670 (also *Annales d'Économie et de Statistique* 79-80). No DOI seen. Distribution with new PCs mattered more than technical improvement for version and brand choice.
- https://ideas.repec.org/h/nbr/nberch/12249.html (ABSTRACT ONLY)
- Jenkins, M., Liu, P., Matzkin, R., McFadden, D. L. (2021). "The browser war: Analysis of Markov Perfect Equilibrium in markets with dynamic demand effects". *Journal of Econometrics* 222(1): 244-260. DOI 10.1016/j.jeconom.2020.07.034. Models tipping in Netscape vs Microsoft; authors say data are too noisy for results to be more than an illustration of method. Do not cite as evidence of network effects. https://econpapers.repec.org/RePEc:eee:econom:v:222:y:2021:i:1:p:244-260 (ABSTRACT ONLY)

## 3. Strongest evidence against

1. **Leaders were displaced.** Chrome passed Internet Explorer in May 2012: StatCounter 32.5% vs 32.1% month to 28 May. https://www.computerworld.com/article/1537141/chrome-to-take-world-s-top-browser-spot-for-may.html (FETCH; trade press). Android and iOS displaced Symbian and others (Giachetti 2026 narrates this; not tested). This is compatible with Arthur only if the leader's returns were weak or the entrant brought outside assets (distribution, a search or ad business, a new device category). I did not measure which.
2. **Network effect through apps is flat at large scale.** Elasticity about 0.02 (M4). Extra users attract little extra app value to either leader. The same paper says the effect is strong for small platforms, so it cuts both ways.
3. **Multi-homing is near universal among significant developers** (M12, M5), which weakens the app-based advantage of one leader over the other.
4. **More developers is not always better.** Boudreau, K. (2012). "Let a Thousand Flowers Bloom? An Early Look at Large Numbers of Software App Developers and Patterns of Innovation". *Organization Science* 23(5): 1409-1427. DOI 10.1287/orsc.1110.0678. Handheld platforms 1999-2004: more producers gave more variety, but crowding outweighed network effects for innovation incentives. https://econpapers.repec.org/RePEc:inm:ororsc:v:23:y:2012:i:5:p:1409-1427 (ABSTRACT ONLY)
5. **Low switching may be satisfaction** (CMA 6.58-6.60; Apple's argument).
6. **Browsers: compatibility may be a small cost.** Jigsaw respondents typically put it at 5-10% of their time (CMA 2.112(c)); all major engines broadly do well on compatibility tests (2.113(a)); Google argues Blink and Gecko are broadly compatible so there are no meaningful network effects on Android (2.113(b), interested party); ACT says frameworks reduce the disadvantage (2.113(d)). All RAW.
7. **HarmonyOS** reached 22% of Chinese smartphone sales (M9), so entry after losing Google is possible in at least one large market.

## 4. What I could not verify

- Any structural estimate of network effects for **Windows Phone**; no peer-reviewed structural estimate of iOS/Android network effects was opened. M1, M2, M4 are working papers (publication status of each not checked).
- A measured "more apps to more users" elasticity after 2014. All app-side data are old.
- **BlackBerry 10** and **Tizen**: no source establishing why they failed. **Amazon Fire Phone** write-down figures: not opened.
- Microsoft's own public post-mortem on Windows Phone (statements by its executives): not opened. Total amount Microsoft paid developers: not found.
- **US DOJ v. Apple**: not opened. No switching figures from it.
- **CMA 2022** switching percentages between iOS and Android: none in the passages read (it says users rarely switch). Its appendix on switching barriers was not opened.
- **Google's** October 2025 designation decision: not opened; all 2025 mobile figures are from the Apple decision.
- Any **measured** rate of sites breaking in Firefox or other minority engines, or of developers testing only in Chrome. webcompat.com data and MDN developer surveys were not examined.
- The Hal/HAL full text of Grzybowski and Elsas-Nicolle was blocked (bot protection).
- The request budget of 25-30 web calls was exceeded (about 55, plus 6 direct downloads), because long regulator PDFs needed several passes.
