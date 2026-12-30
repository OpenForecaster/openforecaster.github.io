# Politics/near evidence — simulator 2026-08-25

Research artifact only. No forecasts, accepted manifests, `market.csv`, predictions, or simulator state were changed. Options below are the full saved-name maps, with residual mass noted separately; the CSV has no separate `options` list. Criteria windows control over nominal CSV `resolution_date` fields: in particular, q712131 runs September 1–7 and the q880660 “None” test runs through September 30.

## Live-map reconstruction and search ledger

Chronological replay of `/agent/predictions/*.json` gives the following saved maps. `/agent/workspace/memory/accepted-2026-08-25.json` contains **none** of these seven qids, so it changes none of them.

| QID | Exact saved map (last dated archive) | Residual |
|---|---|---:|
| q335239 | **Waleed Taha .60; Iman Khatib-Yasin .10; Yasser Hujirat .08; Walid al-Hawashla .06** (`2026-06-24.json`) | .16 |
| q712131 | **Gila Gamliel .33; Israel Katz .27; Bezalel Smotrich .11; Itamar Ben-Gvir .08; Amichai Eliyahu .05** (`2026-06-24.json`) | .16 |
| q591807 | **Carlos Queiroz .58; Desmond Ofei .24; Kwesi Appiah .07; Hervé Renard .04; Slaven Bilić .025** (`2026-08-22.json`) | .045 |
| q673971 | **Michigan .31; Georgia .31; North Carolina .22; Texas .12; Maine .04** (`2026-06-24.json`) | 0 |
| q408396 | **Lawful permanent resident .85** (`2026-06-24.json`) | .15 |
| q342722 | **Ilyas Kherbouch .76; Khyan M. .21; Bakary .03** (`2026-06-24.json`) | 0 |
| q880660 | **André Mendonça .25; Dias Toffoli .18; Edson Fachin .17; Alexandre de Moraes .10; Cristiano Zanin .05** (`2026-06-24.json`) | .25 |

**Exactly 17/17 capped `search_news` calls used**, every one with `to_date=2026-08-25`: q335239 1; q712131 2; q591807 4; q673971 3; q408396 2; q342722 2; q880660 3. They returned 104 chunks in total, including duplicates and off-target chunks. The last Ghana appointment query returned zero articles. A separate completed `python -I` scan of all **3,166** supplied August 25 JSONL bodies found only a secondary Daily Beast mention of MAGA Inc.’s South Carolina spending among these topics; absence from that one bundle is not treated as evidence that an event did not occur. Sources below are dated contemporaneous reports returned by the capped index, not independently browsed web pages. Native web access was not used. Court orders, FEC source filings, party minutes, the Federal Register and GFA announcements were not independently retrieved; thus negative findings are limited to the searched coverage, not proof of nonexistence.

## q335239 — Raam’s second-ranked candidate

**Gate:** public naming by Raam/Mansour Abbas by September 5; planned candidacy suffices. Do not infer number two from party leadership.

- **The qualifying selection has already been reported.** Ynet, August 22, says the **28th Raam national conference in Tayibe selected the list**: Mansour Abbas first, **Walid Taha second**, Walid al-Huashla third, Iman Khatib-Yasin fourth (reserved women’s slot), and Yasser Hajirat fifth. Only positions six onward were left to the executive committee. https://www.ynetnews.com/article/mnpvs6cf0
- Israel National News, August 22, independently reports the United Arab List conference’s choices in the same order, spelling the second candidate **Walid Taha** and third **Waleed Khalil Alhwashla**. https://www.israelnationalnews.com/flashes/692189
- JFeed, August 22, also calls these the conference-approved **top five**. Possible future addition of independent Yoav Segalovitz and later executive decisions about lower slots do not turn Taha’s already announced second-place selection into mere speculation. https://www.jfeed.com/news-israel/palestinian-statehood-recognition

**Implication / unchanged?** Saved **Waleed Taha** is the same person as the reported “Walid Taha” spelling variant, not a different candidate. This was an actual party-conference selection, not assuming Abbas’s leadership made him second. The leading answer is now directly established within the deadline; mechanically leaving its probability at the stale **.60** is not evidence-responsive, even though the map picked the correct person.

## q712131 — named whole-Gaza removal plan, September 1–7

**Gate:** during that future week, a serving cabinet minister must publicly introduce an **explicitly named plan for removing Gaza’s Palestinian population from the territory**. General migration rhetoric or local evacuations do not qualify. “None” is expressly accepted only if no qualifying announcement occurs by the end of that window.

- Israel National News, June 29: Innovation, Science and Technology Minister and security-cabinet member **Gila Gamliel** said she had prepared and submitted a political initiative for **“voluntary emigration from the Strip”**; she mentioned a Defense Ministry directorate and Mossad involvement. https://www.israelnationalnews.com/news/429371
- Al Jazeera, June 29, reports the rebranding as **“Free Movement Plan”** and describes official interest in removing as many Gazans as possible. That language is not the same as sourced wording expressly covering **the entire** Palestinian population. https://www.aljazeera.net/news/2026/6/29/%d9%85%d9%86-%d8%a7%d9%84%d9%87%d8%ac%d8%b1%d8%a9-%d8%a7%d9%84%d8%b7%d9%88%d8%b9%d9%8a%d8%a9-%d8%a5%d9%84%d9%89-%d8%ad%d8%b1%d9%8a%d8%a9-%d8%a7%d9%84%d9%85%d8%b1%d9%88%d8%b1
- Israel National News, July 31, reports Gamliel saying the next government would **advance** the voluntary-emigration plan she says she first presented early in the war. This is prior/planned rhetoric, outside September 1–7, not an in-window unveiling. https://www.israelnationalnews.com/news/431063
- Jerusalem Post, June 30, adds that interagency meetings remained preliminary and no agency had finally been assigned leadership, cautioning against treating implementation claims as completed policy. https://www.jpost.com/israel-news/article-900998

**Implication / unchanged?** These reports make Gamliel a substantiated named-plan baseline, but **no qualifying first-week-of-September event can yet exist**, and the retrieved wording does not settle the “entire population” requirement. No fresh August unveiling was found. Do not resolve to Gamliel from the June/July plan, or to “None” from the nominal date/future absence. Her saved lead is directionally understandable; unchanged exact weights are only a cautious stale placeholder, not confirmation of an imminent qualifying event.

## q591807 — Ghana coach for September 21–October 6

**Gate:** first GFA appointment **after August 1 and before the window**, permanent **or interim**, officially announced and corroborated. Prior caretaker experience and current shortlists do not qualify.

- **Material adverse update after the saved map:** Ghana Sports Page, August 24, quotes GFA Executive Council member **Gideon Fosu** confirming negotiations for the next coach. It says Ghana is currently without a substantive head coach because **Carlos Queiroz’s short deal expired**, extension talks broke down over demands, and Fosu will announce the next coach later. No name was announced. https://ghanasportspage.com/2026/08/24/carlos-queiroz-is-not-black-stars-head-coach-new-coach-to-be-announced-soon/
- GhanaWeb’s August 24 account of the same Fosu comments says the GFA is negotiating terms with **several coaches**, without identifying an appointee; it is less categorical about expiry than the Ghana Sports Page account but agrees there is no completed new appointment. https://www.ghanaweb.com/GhanaHomePage/SportsArchive/GFA-ExCo-member-gives-update-on-appointment-of-new-Black-Stars-coach-2049081
- Pulse Ghana, August 20, explains the now-superseded favorable evidence: the GFA unanimously **recommended** retaining Queiroz, but a new contract still required Sports Ministry approval and negotiation. Recommendation was never itself an appointment. https://www.pulse.com.gh/story/gfa-makes-decision-on-carlos-queirozs-future-as-black-stars-coach-2026082008115256965
- GhanaWeb, August 12, identifies **Desmond Ofei**, Queiroz’s assistant, as a leading internal **candidate** if there is no extension. His earlier temporary charge for a Mexico friendly is background only, not an appointment after August 1 for this window. The report also says no GFA consensus existed and external discussions were ongoing. https://www.ghanaweb.com/GhanaHomePage/SportsArchive/Desmond-Ofei-set-to-replace-Carlos-Queiroz-as-Black-Stars-coach-2047426

**Implication / unchanged?** **No**: the August 22 Queiroz-led weights are stale in light of August 24 expiry/failed-extension reporting. Ofei is the only clearly named active internal alternative located, but is not appointed. Searches did not locate fresh substantive support for Appiah, Renard or Bilić as actual negotiations/appointments; do not promote them from the old map alone. No August 24–25 appointment article was returned by the final exact query, but that limited absence does not preclude an imminent interim or permanent appointment.

## q673971 — MAGA Inc.’s first major general-election buy

**Gate:** an actual MAGA Inc. general-election advertising commitment, publicly announced with corresponding FEC filing. Prior primary expenditure, polling, other PACs, and undesignated future spending do not qualify.

- Associated Press via ABC News 4, published August 24/indexed August 25: MAGA Inc. spent **$827,000+ on texts and calls for Darline Graham in South Carolina’s Republican Senate runoff**, according to federal filings. This is real new spending, but expressly **primary/runoff GOTV**, not a general-election ad buy. https://abcnews4.com/news/local/maga-inc-spends-827k-to-back-darline-graham-on-final-day-of-gop-senate-runoff-donald-trump-midterm-elections-south-carolina
- CNN, August 15, reports Trump approved future help for November Republicans; one source floated about **$30 million** for a first tranche while another said the amount was not final. The retrieved report names no target state or actual adve
[...truncated]