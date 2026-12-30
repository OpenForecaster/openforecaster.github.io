# September 13 later-sports review

Reviewed exactly the **17 active qids** in `scope_later_sports_2026-09-13.json` against their full resolution criteria and authoritative opening forecasts. Fresh work used bounded `python -I /agent/workspace/local_search.py ... --crawl-date 2026-09-13 --max-date 2026-09-13 --max 5 --chars 5000` searches, covering every named candidate and event aliases. Narrow older checks were limited to Pathirage duplicate-credit control and the otherwise unspecified Song Kuk-hyang weightlifting class; their publication cap was also **2026-09-13**. Full decision-relevant passages were read, not headlines alone. Every cited canonical URL was prevalidated against the local article record and has `date_publish <= 2026-09-13`. Non-discovery in this bounded corpus is not a claim of worldwide absence.

**Disposition: 15 HOLD + 2 PROPOSED UPDATE = 17.** Every HOLD exactly preserves the full opening distribution and numeric residual, with zero branch and residual delta. Residuals are accounting for unlisted real alternatives, never generic answer options. Completed group games and current form elsewhere are not mislabeled as Asian Games medals, target rankings, future fixtures, or target-final results.

## Per-qid decisions

### 1. q574485 — HOLD

**Opening map retained exactly:** `{"Hania El Hammamy":0.85,"Amina Orfi":0.125,"Nour ElSherbini":0.012,"Olivia Weaver":0.002,"Nouran Gohar":0.001}`. Listed sum **0.990**; **0.010 unlisted residual**. **Delta: 0.000 everywhere.**

All five named players, PSA/squash and broad squash searches returned no September 13 ranking, result, injury, withdrawal, or eligibility update. The criterion remains the official **women's PSA ranking dated September 21**, not an Asian Games singles event, a men's field, team squash, or an existing ranking inferred from previews. **Sources:** no qualifying target-event URL located.

### 2. q729308 — HOLD

**Opening map retained exactly:** `{"Nike":0.985,"Adidas":0.004,"Under Armour":0.004,"Puma":0.002,"On":0.001}`. Listed sum **0.996**; **0.004 unlisted residual**. **Delta: 0.000 everywhere.**

Paired Mbappe searches with Nike, Adidas, Under Armour, Puma, sponsor, sponsorship, and sportswear were all empty. Fresh Mbappe football text includes Ethan Mbappe's Lille goal and reporting on Kylian's club performance, but no announcement by Kylian or a brand changes his **principal personal sportswear sponsorship** by September 18. A brother, club kit supplier, match result, or non-sportswear endorsement cannot trigger a change to the incumbent-sponsor map. **Sources:** no qualifying sponsorship URL located.

### 3. q67348 — PROPOSED UPDATE

**Proposed JSON:**
```json
{"China":0.20,"Philippines":0.17,"Japan":0.13,"South Korea":0.17,"Iran":0.07}
```
Listed sum **0.740**; explicit **0.260 unlisted residual** for Qatar, Taiwan and every other real country not separately named. Total including residual **1.000**.

**Numeric delta:** China **0.20→0.20 (0.00)**; Philippines **0.17→0.17 (0.00)**; Japan **0.14→0.13 (-0.01)**; South Korea **0.14→0.17 (+0.03)**; Iran **0.07→0.07 (0.00)**; residual **0.28→0.26 (-0.02)**.

Korea completed its final men's Group A game on **September 13**, beating Japan **100–83** at Aichi International Arena. Both were already quarterfinalists, but this result made Korea group winner/top seed and Japan second. Lee Jung-hyun scored 25 with five three-pointers and seven assists; Jang Jae-seok added 18 and eight rebounds. The companion report verifies Japan led 42–40 at halftime before Korea won the second half **60–41**, giving direct comparative and route evidence rather than just a headline. This supports a modest bronze-path improvement for Korea and small decline for Japan, while retaining Japan as a live quarterfinalist. It does **not** recredit Korea's earlier 82–66 Saudi Arabia or 102–48 Indonesia games, nor assign an unreported Japan–Saudi score. China, Philippines and Iran had no new team-specific report; Qatar and Taiwan likewise had none. Group qualification is not a bronze result: quarterfinals remain Wednesday, semifinals Friday, and the bronze match September 20. The modest move keeps five real positive outcomes, sum **0.740 <= 1.0**, and leaves a substantial residual.

**Update sources, full passages read:** https://www.koreatimes.co.kr/sports/20260913/korea-defeats-japan-to-top-group-in-mens-basketball (**date_publish 2026-09-13**); https://www.koreatimes.co.kr/sports/20260913/korea-basketball-coach-praises-team-for-timely-effort-in-win-over-japan (**date_publish 2026-09-13**).

### 4. q784475 — HOLD

**Opening map retained exactly:** `{"Likina Amebaw":0.19,"Fotyen Tesfay":0.16,"Agnes Ngetich":0.13,"Hellen Obiri":0.08,"Joyciline Jepkosgei":0.08}`. Listed sum **0.640**; **0.360 unlisted residual**. **Delta: 0.000 everywhere.**

All five runners and the target race were checked. Amebaw won the World Ultimate **track 5,000m** in a tactical **14:30.36**, which is current elite-form evidence, but not the individual women's Copenhagen **half marathon**, a road race more than four times as long. It gives no new injury, withdrawal, entrant, course, team-competition or half-marathon result information for her or for Tesfay, Ngetich, Obiri or Jepkosgei. Given Amebaw's existing 19% leading branch and the lack of comparative half-marathon evidence, this single different-distance result is not sufficient to redistribute the field. **Non-target form source read:** https://www.aljazeera.com/sports/2026/9/13/jefferson-wooden-bednarek-complete-ultimate-championship-sprint-doubles (**date_publish 2026-09-13**).

### 5. q224082 — HOLD

**Opening map retained exactly:** `{"Yu Yiting":0.66,"Yu Zidi":0.19,"Mio Narita":0.08,"Mana Ishikawa":0.025}`. Listed sum **0.955**; **0.045 unlisted residual**. **Delta: 0.000 everywhere.**

All four swimmers, both medley aliases and broad Asian Games swimming coverage produced no new injury, withdrawal, entry change, qualifying performance or result in the **women's 200m individual medley**. Different medley distances and old form context remain uncredited; no 400m or non-Asian event is substituted for the target final. **Sources:** no qualifying target-event URL located.

### 6. q300850 — HOLD

**Opening map retained exactly:** `{"Yu Zidi":0.65,"Mio Narita":0.15,"Ke Wenxi":0.105,"Chang Mohan":0.045,"Yu Yiting":0.02}`. Listed sum **0.970**; **0.030 unlisted residual**. **Delta: 0.000 everywhere.**

All five candidates and the **women's 400m individual medley** were independently rechecked, along with broad Asian Games swimming coverage. No new field, availability, injury, withdrawal, form result or Asian Games final was found. Yu Yiting's or Yu Zidi's 200m credentials are not mechanically transferred, and no foreign swimmer's separate competition is imported. **Sources:** no qualifying target-event URL located.

### 7. q832291 — HOLD

**Opening map retained exactly:** `{"Ri Song-gum":0.52,"Hou Zhihui":0.16,"Xiang Linxiang":0.08,"Mirabai Chanu":0.07,"Jiang Huihua":0.06}`. Listed sum **0.890**; **0.110 unlisted residual**. **Delta: 0.000 everywhere.**

Ri, Hou, Xiang, Chanu, Jiang and 49kg variants produced no new report or lifting result. Broad weightlifting coverage names North Korea's Song Kuk-hyang as pursuing another women's weightlifting gold but supplies **no weight class**; the narrow older lookup found no additional class-confirming article before the cutoff. Therefore this item cannot establish that she belongs to the 49kg field or justify moving the residual. Chanu's already-credited entry receives no duplicate benefit, and the actual competition remains future. **Non-class-specific source read:** https://www.koreatimes.co.kr/sports/20260913/nk-to-begin-asian-games-campaign-with-womens-football-match (**date_publish 2026-09-13**).

### 8. q190556 — HOLD

**Opening map retained exactly:** `{"Shin Ohashi":0.71,"Yu Hanaguruma":0.075,"Qin Haiyang":0.07,"Wang Junteng":0.035,"Ippei Watanabe":0.025}`. Listed sum **0.915**; **0.085 unlisted residual**. **Delta: 0.000 everywhere.**

Ohashi, Hanaguruma, Qin, Wang and Watanabe, both target-distance phrasings, broad breaststroke and Asian Games swimming searches produced no fresh candidate development or result. There is no basis to substitute a women's, para, 100m, medley or non-Asian event for the **men's 200m breaststroke** final, which remains unplayed. **Sources:** no qualifying target-event URL located.

### 9. q686508 — HOLD

**Opening map retained exactly:** `{"Puripol Boonson":0.46,"Shuhei Tada":0.14,"Naoki Nishioka":0.12,"Yoshihide Kiryu":0.07}`. Listed sum **0.790**; **0.210 unlisted residual**. **Delta: 0.000 everywhere.**

All four named candidates were checked and produced no fresh injury, withdrawal, entry or performance update. Kenneth (also reported as Kenny) Bednarek won the World Ultimate **men's 200m in 19.52**, after winning its **100m in 9.85** a day earlier. Sunday's new title is explicitly the 200m championship, not the separate future Asian Games men's 100m race. Bednarek is an American non-Asian competitor and is not inserted into this map; neither his performance nor those of Seville, Tebogo or other non-Asian sprinters changes the Boonson/Tada/Nishioka/Kiryu branches. **Non-target sources read:** https://www.aljazeera.com/sports/2026/9/13/jefferson-wooden-bednarek-complete-ultimate-championship-sprint-doubles (**date_publish 2026-09-13**); https://www.straitstimes.com/sport/jefferson-wooden-bednarek-pocket-300000-after-sprint-doubles-in-budapest (**date_publish 2026-09-13**).

### 10. q944956 — HOLD

**Opening map retained exactly:** `{"Munich":0.49,"KölnRheinRuhr":0.39,"Berlin":0.12}`. Listed sum **1.000**; no residual. **Delta: 0.000 everywhere.**

DOSB, both KölnRheinRuhr spellings, Munich, Berlin and Germany/2036/Olympics searches found no fresh official domestic selection or material candidate change. No international IOC-host speculation or unrelated German item substitutes for the required DOSB actor, selection action and 2026 window. **Sources:** no qualifying target-event URL located.

### 11. q996188 — HOLD

**Opening map retained exactly:** `{"YUUKI":0.64,"Kang Dong-shin":0.28}`. Listed sum **0.920**; **0.080 unlisted residual** for other real competitors. **Delta: 0.000 everywhere.**

Puyo Puyo Champions, Puyo variants, YUUKI, Kang, and broad esports/e-sports searches found no target entrant, injury, withdrawal, qualification result or completed final. General gaming-business and community esports references are not evidence about this specific Asian Games puzzle-game title, and a future medal event is not treated as won. **Sources:** no qualifying target-event URL located.

### 12. q259249 — HOLD

**Opening map retained exactly:** `{"Quarterfinals":0.35,"Round of 16":0.25,"Semifinals":0.2,"Final":0.14,"Round of 32":0.06}`. Listed sum **1.000**; no residual. **Delta: 0.000 everywhere.**

PV Sindhu, P. V. Sindhu and Pusarla searches separately returned zero reports. Broad badminton items covered an Asian **U17** junior champion, men's and women's Vietnam Open finalists, injuries to Jason Teh, para-badminton and entertainment references. None supplies Sindhu's availability, individual Asian Games draw or completed round; Teh's men's singles outcomes and another Indian woman's result cannot be transferred. Team competition and unplayed individual rounds remain excluded. **Sources:** no qualifying Sindhu URL located.

### 13. q556932 — HOLD

**Opening map retained exactly:** `{"Sivasangari Subramaniam":0.71,"Satomi Watanabe":0.21,"Anahat Singh":0.04,"Aira Azman":0.02}`. Listed sum **0.980**; **0.020 unlisted residual**. **Delta: 0.000 everywhere.**

All four named players, women's singles, Asian Games squash, PSA/squash and broad squash searches found no fresh entry, injury, withdrawal, draw, form result or target final. No men's singles, team, doubles or future PSA-ranking item is imported into this women-only Asian Games singles field. **Sources:** no qualifying target-event URL located.

### 14. q700005 — HOLD

**Opening map retained exactly:** `{"Ng Eain Yow":0.52,"Abhay Singh":0.24,"Veer Chotrani":0.085,"Ryunosuke Tsukue":0.025}`. Listed sum **0.870**; **0.130 unlisted residual**. **Delta: 0.000 everywhere.**

Ng, Abhay, Chotrani, Tsukue, men's singles, Asian Games squash and broad squash searches returned no new field, injury, withdrawal, draw, match result or final. No evidence from women's singles, PSA rankings, team or doubles play is substituted for the men's singles outcome. **Sources:** no qualifying target-event URL located.

### 15. q695205 — PROPOSED UPDATE

**Proposed JSON:**
```json
{"Rumesh Tharanga Pathirage":0.80,"Arshad Nadeem":0.16,"Rohit Yadav":0.02,"Yashvir Singh":0.013,"Sachin Yadav":0.005}
```
Listed sum **0.998**; explicit **0.002 unlisted residual** for every other real eligible men's javelin competitor. Total including residual **1.000**.

**Numeric delta:** Rumesh Tharanga Pathirage **0.77→0.80 (+0.03)**; Arshad Nadeem **0.19→0.16 (-0.03)**; Rohit Yadav **0.02→0.02 (0.000)**; Yashvir Singh **0.013→0.013 (0.000)**; Sachin Yadav **0.005→0.005 (0.000)**; residual **0.002→0.002 (0.000)**.

On September 13, Sri Lanka's Rumesh Pathirage completed the **men's World Athletics Ultimate Championship javelin**, winning with a final-round **91.09m**. Al Jazeera's full report verifies that this continued his unbeaten season and that he beat Anderson Peters (**86.18m**), Julian Weber (**85.89m**) and Keshorn Walcott (**82.41m**); Reuters independently reports the 91.09m win by almost five metres. This is the same athlete, sex and discipline as q695205, so it is material elite form before the Asian Games final even though it is not itself the Asian Games result. A three-point increase is deliberately modest because the opening 77% already incorporated an exceptional season. The narrow older check showed his September 6 Diamond League title at 89.04m and earlier 92.62m/92.07m throws; those historical facts are **not recredited**, only the newly completed September 13 title is credited once. Exact searches found no fresh Arshad Nadeem, Rohit Yadav, Yashvir Singh or Sachin Yadav performance, injury, withdrawal or entry update. Nadeem's branch change is normalization around the principal alternative, not a claim that he competed or lost to Pathirage directly. The other three branches and uncertainty for unlisted entrants remain unchanged. Five finite positive specific outcomes sum **0.998 <= 1.0**.

**Update sources, full passages read:** https://www.aljazeera.com/sports/2026/9/13/jefferson-wooden-bednarek-complete-ultimate-championship-sprint-doubles (**date_publish 2026-09-13**); https://www.straitstimes.com/sport/dos-santos-delivers-again-as-sedjati-springs-800m-surprise-in-budapest (**date_publish 2026-09-13**). **Narrow older duplicate-credit check:** https://www.hindustantimes.com/sports/others/rumesh-pathirages-glorious-run-in-2026-continues-becomes-first-sri-lankan-to-win-diamond-league-final-101788658812047.html (**date_publish 2026-09-06**).

### 16. q815451 — HOLD

**Opening map retained exactly:** `{"France":0.46,"Italy":0.27,"Belgium":0.15,"Türkiye":0.12}`. Listed sum **1.000**; no residual. **Delta: 0.000 everywhere.**

Nations League, exact Group A1 and the candidate field were rechecked. September 13 reporting concerns Ireland squad availability and Marcel Sabitzer's break from Austria, plus fixtures involving Israel and Kosovo; none establishes an official **Group A1** standing, a September 28 result, or candidate-specific France/Italy/Belgium/Türkiye information. UEFA tiebreakers remain inapplicable until all matches in the specified window have concluded. **Sources:** no qualifying Group A1 URL located.

### 17. q889545 — HOLD

**Opening map retained exactly:** `{"Japan":0.32,"South Korea":0.25,"Uzbekistan":0.1,"None":0.06,"Saudi Arabia":0.05}`. Listed sum **0.780**; **0.220 unlisted residual** for North Korea and every other real unlisted opponent. **Delta: 0.000 everywhere.**

The September 13 North Korea report states only that its **men's football team will play China on Wednesday**. This is a future fixture, not a completed result, and the article's actual completed-event/contextual paragraphs overwhelmingly concern women's football. No Chinese men's defeat or bracket elimination was reported anywhere in the target searches, so no opposing country currently satisfies the actor/action condition “ends China's gold-medal bid.” Even a future group loss would need established elimination consequences. **None 0.06** remains the specific criterion-permitted outcome only if China wins gold, not a generic no-event label. **Future-fixture source read:** https://www.koreatimes.co.kr/sports/20260913/nk-to-begin-asian-games-campaign-with-womens-football-match (**date_publish 2026-09-13**).

## Accounting, proposal validation, and local-source checks

**17 reviewed = 15 HOLD + 2 PROPOSED UPDATE; 17 unique scoped qids, 0 duplicate qids and 0 omitted/unreviewed qids.**

- **q67348 proposal:** five specific finite positive outcomes; listed sum **0.740 <= 1.0**; separate **0.260 residual**, fully explained. Exact deltas and two canonical September 13 result URLs supplied.
- **q695205 proposal:** five specific finite positive outcomes; listed sum **0.998 <= 1.0**; separate **0.002 residual**, fully explained. Exact deltas and two canonical September 13 form-result URLs supplied; older context is dated September 6 and explicitly not recredited.
- **15 HOLDs:** complete opening maps and numeric residuals preserved exactly; no branch or residual changed.
- **No forbidden generic answer outcomes** were introduced. “None” appears only as q889545's rule-permitted China-wins-gold branch; residual is never an answer option.
- All decision-relevant full passages and cited local publication dates were checked through **2026-09-13**. Today's other completed tournaments remain non-medal evidence only, with no sex, distance, team/individual, PSA-versus-Asian-Games, or game-title transfer.

This is a **parent proposal only for independent verification**. No forecast was submitted, no `forecast/next_day` or MCP news tool was used, and no subagent was launched. No market, immutable baseline/history, prior-day prediction/review, current ledger, or scope file was modified; only this requested September 13 reviewer file was created.
