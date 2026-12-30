# September 14 later-sports review

Reviewed exactly the **17 qids** in `scope_later_sports_2026-09-14.json`, using each question's full `market.csv` resolution criteria and the scope's authoritative `current_forecast`, not lagging raw market cells. Fresh local research used `python -I /agent/workspace/local_search.py TERMS --crawl-date 2026-09-14 --max-date 2026-09-14 --max 5 --chars 5000`, with AND terms throughout. Every named candidate and generic event/action alias was checked; decision passages, rather than headlines alone, were read. No `--any` or older discovery search was needed. The scoped opening and September 13 accepted calls were used only to prevent duplicate credit. All cited sources have `date_publish <= 2026-09-14`; bounded non-discovery is not a claim of worldwide absence.

**Final disposition: 16 HOLD + 1 PROPOSED UPDATE = 17.** HOLDs preserve every scoped branch and residual exactly. Residuals account for unlisted alternatives and are not answer options. The one proposal responds to a newly completed basketball quarterfinal field and the Philippines' resulting elimination; it does not recredit Korea–Japan, a previous cup/race, Pathirage's completed 91.09m title, or a preview.

## Per-qid decisions

### 1. q574485 — HOLD

**Full scoped map retained exactly:** `{"Hania El Hammamy":0.85,"Amina Orfi":0.125,"Nour ElSherbini":0.012,"Olivia Weaver":0.002,"Nouran Gohar":0.001}`. Listed sum **0.990**; **0.010 unlisted residual**, unchanged. **Delta: 0.000 on every branch and residual.**

All five exact player names, ranking pairings, PSA variants and broad squash searches found no new official ranking, relevant result, injury, withdrawal or eligibility change. The lone broad-squash hit was culinary, not sport. The criterion is the **official PSA women's world rankings dated September 21**, not an Asian Games singles medal, team event or ranking inferred from an earlier tournament. **Sources:** no qualifying target-ranking URL located in the bounded search.

### 2. q729308 — HOLD

**Full scoped map retained exactly:** `{"Nike":0.985,"Adidas":0.004,"Under Armour":0.004,"Puma":0.002,"On":0.001}`. Listed sum **0.996**; **0.004 unlisted residual**, unchanged. **Delta: 0.000 on every branch and residual.**

Mbappe was paired with all five brands and with sponsor, sponsorship, sportswear, deal and brand-signing aliases. No announced principal personal sportswear switch was found. Fresh Ballon d'Or discussion concerns football performance and contains no sponsorship announcement; club results and club kit supply cannot satisfy the criterion. With no fresh qualifying switch evidence, the incumbent-sponsor map remains intact rather than being moved speculatively. **Non-sponsor source read:** https://www.aljazeera.com/sports/2026/9/14/lamine-yamal-says-he-deserves-ballon-dor-but-mbappe-his-main-rival (**date_publish 2026-09-14**).

### 3. q67348 — PROPOSED UPDATE

**Proposed JSON:**
```json
{"China":0.241,"South Korea":0.205,"Japan":0.157,"Iran":0.084}
```
Listed sum **0.687**; explicit **0.313 unlisted residual** for Chinese Taipei, Bahrain, Jordan, Saudi Arabia and any other unlisted alternative not individually represented. Total including residual **1.000**. The residual is not an outcome and does not make eliminated teams bronze-live.

**Exact deltas from the authoritative scope:** China **0.200→0.241 (+0.041)**; Philippines **0.170→removed (-0.170)**; South Korea **0.170→0.205 (+0.035)**; Japan **0.130→0.157 (+0.027)**; Iran **0.070→0.084 (+0.014)**; unlisted residual **0.260→0.313 (+0.053)**.

The September 14 Korea Times report states that the preliminary round has **wrapped up**, China routed the Philippines **105–61**, China finished first overall at **+128**, and the complete eight-team quarterfinal field comprises China, South Korea, Iran, Japan, Chinese Taipei, Bahrain, Jordan and Saudi Arabia. The Philippines is therefore not merely weakened: it is outside the knockout field and cannot reach the semifinal/bronze path. Removing its 0.170 branch and proportionally renormalizing the surviving mass by **1/0.83**, rounded to 0.001, produces the proposal above. This credits the new elimination consequence once; the 44-point margin and +128 differential are not assigned an additional discretionary bonus. Korea's already-credited 100–83 September 13 win over Japan receives **no second credit**, and the bronze match itself remains unplayed. Four specific finite positive outcomes sum **0.687 <= 1.0**.

**Update source, full decision passage read:** https://www.koreatimes.co.kr/sports/20260914/korea-to-face-jordan-in-mens-basketball-quarterfinals-at-asiad (**date_publish 2026-09-14**).

### 4. q784475 — HOLD

**Full scoped map retained exactly:** `{"Likina Amebaw":0.19,"Fotyen Tesfay":0.16,"Agnes Ngetich":0.13,"Hellen Obiri":0.08,"Joyciline Jepkosgei":0.08}`. Listed sum **0.640**; **0.360 unlisted residual**, unchanged. **Delta: 0.000 on every branch and residual.**

All five runners, surname aliases, Copenhagen, Road Running Championships and half-marathon searches found no new target entrant, withdrawal, injury, official field or completed individual women's race. The only fresh half-marathon context located concerns Indian **man** Gulveer Singh's training and Asian Games track-distance prospects; it is not the Copenhagen women's half marathon and names none of the target candidates. It supplies no basis for changing this distribution. **Non-target source read:** https://www.hindustantimes.com/sports/others/asian-games-gulveer-singh-and-how-to-last-the-distance-101789382039875.html (**date_publish 2026-09-14**).

### 5. q224082 — HOLD

**Full scoped map retained exactly:** `{"Yu Yiting":0.66,"Yu Zidi":0.19,"Mio Narita":0.08,"Mana Ishikawa":0.025}`. Listed sum **0.955**; **0.045 unlisted residual**, unchanged. **Delta: 0.000 on every branch and residual.**

Yu Yiting, Yu Zidi, Narita and Ishikawa were individually checked together with `200m individual medley`, `200m medley`, generic individual medley and Asian Games swimming aliases. No fresh entrant, availability, qualifying development or final result for the **women's 200m individual medley** was found. No 400m medley, other swimmer or non-Asian competition is substituted for the target. **Sources:** no qualifying target-event URL located.

### 6. q300850 — HOLD

**Full scoped map retained exactly:** `{"Yu Zidi":0.65,"Mio Narita":0.15,"Ke Wenxi":0.105,"Chang Mohan":0.045,"Yu Yiting":0.02}`. Listed sum **0.970**; **0.030 unlisted residual**, unchanged. **Delta: 0.000 on every branch and residual.**

All five swimmers and both 400m medley phrasings, plus broad swimming coverage, yielded no new target entry, injury, withdrawal, current result or final. The criterion is specifically the Asian Games **women's 400m individual medley gold**, not the separate 200m event or another competition. No material fresh evidence supports movement among Yu Zidi, Narita, Ke, Chang or Yu Yiting. **Sources:** no qualifying target-event URL located.

### 7. q832291 — HOLD

**Full scoped map retained exactly:** `{"Ri Song-gum":0.52,"Hou Zhihui":0.16,"Xiang Linxiang":0.08,"Mirabai Chanu":0.07,"Jiang Huihua":0.06}`. Listed sum **0.890**; **0.110 unlisted residual**, unchanged. **Delta: 0.000 on every branch and residual.**

Ri, Hou, Xiang, Chanu and Jiang, 49kg pairings and broad weightlifting searches produced no new 49kg entrant, lift, injury, withdrawal or result. Generic North Korea delegation coverage mentions weightlifting without identifying the target class or changing a listed athlete's availability; it cannot justify transferring residual mass to an unnamed/class-unspecified athlete. Chanu's existing entry and the actual future competition receive no duplicate or preview-based credit. **Sources:** no qualifying class-specific URL located.

### 8. q190556 — HOLD

**Full scoped map retained exactly:** `{"Shin Ohashi":0.71,"Yu Hanaguruma":0.075,"Qin Haiyang":0.07,"Wang Junteng":0.035,"Ippei Watanabe":0.025}`. Listed sum **0.915**; **0.085 unlisted residual**, unchanged. **Delta: 0.000 on every branch and residual.**

Ohashi, Hanaguruma, Qin, Wang and Watanabe were individually searched along with `200m breaststroke`, `200-metre breaststroke`, generic breaststroke and Asian Games swimming. No fresh candidate development or result was found. The unresolved **men's 200m breaststroke final** must not be inferred from a different sex, distance, medley, para event or another meet. **Sources:** no qualifying target-event URL located.

### 9. q686508 — HOLD

**Full scoped map retained exactly:** `{"Puripol Boonson":0.46,"Shuhei Tada":0.14,"Naoki Nishioka":0.12,"Yoshihide Kiryu":0.07}`. Listed sum **0.790**; **0.210 unlisted residual**, unchanged. **Delta: 0.000 on every branch and residual.**

All four athletes, Asian Games 100m/sprint aliases and a broad `100m` search found no new entry, injury, withdrawal, candidate performance or target final. Generic numeric and Asian Games distance-running hits do not concern these sprinters or the **men's 100m**. Separate Ultimate Championships results and track-distance previews are not imported into this Asian Games final distribution. **Sources:** no qualifying target-event URL located.

### 10. q944956 — HOLD

**Full scoped map retained exactly:** `{"Munich":0.49,"KölnRheinRuhr":0.39,"Berlin":0.12}`. Listed sum **1.000**; **residual 0.000**, unchanged. **Delta: 0.000 on every branch and residual.**

DOSB and selection, both KölnRheinRuhr/KolnRheinRuhr spellings, Cologne/Rhine-Ruhr, Munich/Olympics, Berlin/Olympics and Germany/2036 aliases found no official domestic candidate announcement or material candidate-specific development. A Berlin international basketball report is unrelated. IOC host speculation or a city merely appearing in Olympic coverage would not satisfy the required **DOSB domestic selection during 2026**. **Sources:** no qualifying selection URL located.

### 11. q996188 — HOLD

**Full scoped map retained exactly:**
[...truncated]