# Wimbledon / Bavi review — simulated 2026-07-09

## Scope and outcome

Cutoff: **2026-07-09**, using the simulated date rather than runtime. Scope exactly **985440, 742225, 846335, 446236, 66613**. Read the complete multiline `market.csv` rows, resolution criteria, current predictions and `is_resolved=False` flags; the July 9 daily brief and agent protocol; July 8 tennis/cricket and Bavi/official-rotation notes; and date-safe July 9 local articles. No other qid was forecast and `next_day` was not called.

- **Accepted material updates, exactly one submission call each:** **985440, 846335, 446236, 66613**.
- **Unchanged, no call:** **742225**.
- **Shared `mcp__forecast__search_news` calls: 10/10**, every call explicitly `to_date=2026-07-09`; free July 9 local-article discovery/read was additional.
- **News-search errors: 0; submission errors/retries: 0.** One domain-restricted query returned `No articles found` (negative retrieval, not an error). One free direct article-fetch attempt was blocked with HTTP 403, so no text from that failed fetch was used.
- Excluded future-dated/undated future-result material. In particular, a returned Sina URL carrying timestamp **2026-07-10 00:38** was excluded despite its search-record display date. Search-returned July 9 previews of already-played matches were treated only as pre-match material, not mistaken for results.

## Exact accepted submissions

### 985440 — winner of first completed men's semifinal

Old:
```json
{"Alexander Zverev":0.423,"Jannik Sinner":0.396,"Novak Djokovic":0.104,"Arthur Fery":0.077}
```
New, two-name exhaustive field for the first pairing, sum **1.000**:
```json
{"question_id":"985440","outcomes":{"Alexander Zverev":0.846,"Arthur Fery":0.154}}
```
Exact accepted result:
```text
Prediction recorded for question 985440: {'Alexander Zverev': 0.846, 'Arthur Fery': 0.154}
```

**Actual scheduling finding:** Friday July 10 Centre Court starts with **Arthur Fery–Alexander Zverev at 1:30 p.m. BST**, followed by **Jannik Sinner–Novak Djokovic**. There is no completed men's semifinal yet.

- [The Independent, July 9, 20:07 BST](https://www.independent.co.uk/sport/tennis/arthur-fery-wimbledon-scheduling-semi-final-b3012215.html) says the Fery–Zverev semi-final was moved ahead of Djokovic–Sinner and starts at 1:30 p.m.; the latter follows around 5 p.m. It explains the reversal of the usual top-half-first convention, additional Djokovic recovery time and broadcast considerations.
- [The Standard, July 9](https://www.standard.co.uk/sport/tennis/wimbledon-order-of-play-fery-djokovic-sinner-b1289415.html): Centre Court 1:30 p.m., Fery–Zverev then Sinner–Djokovic.
- [ESPN, July 9, 19:39](https://www.espn.com.sg/tennis/story/_/id/49313202/wimbledon-2026-does-arthur-fery-play-next-chances-alexander-zverev-how-watch-semifinal): Fery–Zverev is first at 1:30 p.m., before Sinner–Djokovic. [Gazzetta, July 9, 15:42](https://www.gazzetta.it/Tennis/atp/slam/wimbledon/09-07-2026/wimbledon-a-che-ora-sinner-djokovic-programma-venerdi-10-luglio.shtml), [Puntodebreak, July 9, 14:14](https://www.puntodebreak.com/en/2026/07/09/schedule-and-where-to-watch-the-mens-semifinals-of-wimbledon-2026) and [UbiTennis, July 9, 21:03](https://www.ubitennis.net/2026/07/wimbledon-daily-preview-the-gentlemens-semifinals-2/) independently agree; UbiTennis links to Friday's full order of play.

A targeted `site:wimbledon.com` search did not surface the original official OOP, so the direct-official-document claim is **not** made. Instead, the consistent post-release contemporary reports above replace yesterday's neutral schedule allocation. The earlier BBC MediaCentre snippet saying the order was yet to be confirmed was not allowed to override the later explicit reports.

These are the same two players whose July 8 FanDuel semifinal prices were **Zverev -780 / Fery +520**, yielding no-vig **.846046/.153954**, carried in the July 8 review. Now that this pair is scheduled first, its field is normalized to **Zverev .846 / Fery .154**. Sinner and Djokovic remain live champion candidates but cannot win the first scheduled semifinal, so they are omitted from this resolution-specific field. No ranking-derived pairing, equal-time invention, unplayed result or assumed winner was used.

### 846335 — women's Wimbledon champion

Old:
```json
{"Karolina Muchova":0.28,"Coco Gauff":0.26,"Marta Kostyuk":0.26,"Linda Noskova":0.2}
```
New, only the two completed-semifinal survivors, sum **1.000**:
```json
{"question_id":"846335","outcomes":{"Karolina Muchova":0.531,"Linda Noskova":0.469}}
```
Exact accepted result:
```text
Prediction recorded for question 846335: {'Karolina Muchova': 0.531, 'Linda Noskova': 0.469}
```

**Completed Thursday results, both verified:**
- **Karolina Muchova defeated Coco Gauff 6-2, 1-6, 7-6(12-10)** in 2h35, saving a match point. [Reuters/Straits Times, July 9](https://www.straitstimes.com/sport/tennis/muchova-topples-gauff-in-thriller-to-reach-wimbledon-final-for-first-time); [AFP/Khaleej Times, July 9](https://www.khaleejtimes.com/sports/tennis/muchovas-heroics-sink-gauff-to-seal-all-czech-wimbledon-final-with-noskova); [BBC, July 9](https://www.bbc.com/sport/tennis/articles/c74yk1qp4dko).
- **Linda Noskova defeated Marta Kostyuk 6-4, 6-4** in Thursday's second semifinal. The same AFP/BBC reports establish completion. [Official WTA final preview, July 9](https://www.wtatennis.com/news/4532779/linda-noskova-vs-karolina-muchova-everything-to-know-about-the-wimbledon-final) also lists both full results and all prior rounds.

Therefore **Gauff and Kostyuk are eliminated and removed**, not left in explicit or residual mass. **Muchova–Noskova** is the final; no champion is assumed.

[MiCasino's July 9 final preview](https://blog.micasino.com/karolina-muchova-vs-linda-noskova-pronostico-tenis-wta-final-wimbledon-cuotas-datos-apuestas-recomendadas/) gives decimal prices **Muchova 1.77 / Noskova 2.00**. Their no-vig normalization is **.530591/.469409**, rounded to **.531/.469**. This also fits Sports Mole's July 9 analysis favoring Muchova's variety/final experience while acknowledging Noskova's three straight-set wins and 76% first-serve points in her semifinal.

### 446236 — province with most reported actual Bavi evacuees by July 11

Old, sum **.867**, residual **.133**:
```json
{"Zhejiang":0.52,"Fujian":0.32,"Jiangsu":0.025,"Guangdong":0.001,"Hainan":0.001}
```
New, sum **.937**, residual **.063**:
```json
{"question_id":"446236","outcomes":{"Zhejiang":0.62,"Fujian":0.29,"Jiangsu":0.025,"Guangdong":0.001,"Hainan":0.001}}
```
Exact accepted result:
```text
Prediction recorded for question 446236: {'Zhejiang': 0.62, 'Fujian': 0.29, 'Jiangsu': 0.025, 'Guangdong': 0.001, 'Hainan': 0.001}
```

**Actual completed, Bavi-specific numerical evidence:**
- [China News Service via JWView, July 9, 20:55](https://www.jwview.com/jingwei/html/07-09/678607.shtml): by **July 9 at 09:00**, Shengsi County had **evacuated more than 9,000 tourists**; Wenzhou maritime and other authorities had organized the safe evacuation of **more than 2,000 people from Nanji and Beiji islands**. These are geographically distinct actual local counts, not orders. They materially supersede the earlier picture based only on more than 3,000 remote-island evacuees. The older 3,000+ is **not added** to the new local figures because it may overlap.
- [CCTV via Jiemian/NetEase, July 9, 13:39](https://c.m.163.com/news/a/L1DAIARQ0534A4SC.html) independently confirms **9,000+ tourists cumulatively evacuated from Shengsi by 9 a.m.**, with the planned July 10 ferry shutdown kept separate from the completed count.
- A Wenzhou local report, returned July 9, says **1,925 Nanji tourists had completed evacuation** and aquaculture workers had left. The broader 2,000+ Nanji/Beiji authority figure is used instead of double-counting these overlapping details.

**What does not qualify as a completed numerical total:**
- [CCTV/21财经, July 9, 13:00](https://m.21jingji.com/article/20260709/herald/91155654cd74cfa1efb42afa04ea2149.html): 4,973 fishing vessels had returned at Fuding, but **783 people were due to leave by July 10 at noon**. That is a deadline, not a completed province total. Individual boat crews already ashore are unquantified and cannot be converted to 783.
- Fujian aquaculture/fishing deadlines, boats moved to safe water, response-level upgrades and central relief supplies are not person counts. [Xinhua, July 9, 20:20](https://www.news.cn/local/20260709/f08e3bf4076e425c9df3a798694a0bc2/c.html) establishes actual preparations but no numerical provincial total. [Jiangsu provincial party/Xinhua Daily, July 9](https://www.zgjssw.gov.cn/yaowen/202607/t20260709_8582483.shtml) describes inspection and preparation, not an actual evacuation count. The July 9 multi-province report contains Guangdong/Jiangsu orders but no qualifying total; no Bavi-specific Hainan total was found.
- Guangxi's approximately **130,000** flood displacements are from **Maysak**, a different storm, and are excluded. The July 9 RFI/china.com passages explicitly place those figures in Maysak flood response.

Zhejiang improves **.52 -> .62** on the sharp, verified increase in completed Bavi-specific local counts. Fujian retains substantial **.29** probability because major mandatory transfers remain due before resolution and current official tracking threatens Fujian directly, but no completed numeric provincial leader is inferred from orders. Jiangsu/Guangdong/Hainan retain their small original allocations; residual **.063** covers other provinces or a higher subsequently reported actual total rather than inventing a current numeric count.

### 66613 — province of Bavi's first mainland-China landfall during July

Old, sum **.844**, residual **.156**:
```json
{"Zhejiang":0.52,"Fujian":0.3,"Jiangsu":0.02,"Liaoning":0.003,"Guangdong":0.001}
```
New, sum **.944**, residual **.056**:
```json
{"question_id":"66613","outcomes":{"Fujian":0.56,"Zhejiang":0.36,"Jiangsu":0.02,"Liaoni
[...truncated]