# Sports desk ledger — 2026-07-17

## Scope, evidence cutoff, and result

- Evidence cutoff **2026-07-17 inclusive**. Used **24 targeted `search_news` calls**, all date-capped; no native web and no `next_day`. Screened the local priority file's **65 July 17 sports rows / 60 deduplicated leads across 29 qids** with local `python -I`; keyword false matches were ignored.
- Current read-only `market.csv` plus chronological latest-wins across every prediction file confirmed **40 active sports questions**, blank ground truths and effective forecasts. Excluded resolved **q32938** (Lucas Herbert; never resubmitted) and **q524604, q329053, q425213**. Off-desk/parent/near qids were not claimed.
- **1 accepted update + 39 retains = 40 reviewed.** One submission call, one success, zero failures or duplicate writes. Accepted-only manifest: `/agent/workspace/memory/accepted-2026-07-17-sports.json`.

## Accepted q443143 — actual Washington field

The official WTA July 2 field identifies **Elina Svitolina** as projected top seed and lists **Marta Kostyuk, Naomi Osaka, Diana Shnaider, Iva Jovic, Jasmine Paolini, Anna Kalinskaya, Madison Keys, Leylah Fernandez**, plus the rest of a 20-player direct-entry group; four qualifiers and four wild cards remain open. Tennishead's July 16 follow-up says **Emma Raducanu is absent from the Washington entry list** as well as Canada/Cincinnati after her lower-leg stress fracture. Victoria Mboko was not in the published direct-entry group, but remains possible only through residual wildcard/qualifier coverage, not as a credited named entrant.

The update replaces the two stale named non-direct entrants with actual top contenders and preserves meaningful probability for the rest of the 28-player draw. No draw or completed match has been invented. Accepted exactly:

`{"Elina Svitolina":0.22,"Marta Kostyuk":0.23,"Naomi Osaka":0.15,"Leylah Fernandez":0.13,"Iva Jovic":0.1}` (sum **.83**, residual **.17**).

## Four July 18 gates — all prospective and retained

| qid | Retained exact forecast | July 17 evidence and disposition |
|---|---|---|
| **26225** | Arsenal .62 / Chelsea .11 / Manchester United .075 / Bayern Munich .06 / Tottenham Hotspur .03 (sum .895) | ESPN/Romano and Daily Mail describe accelerated/direct talks; FootballTransfers describes an expected first £105m bid versus Villa's roughly £130m request and says a sizeable gap remains. BBC confirms Villa bought possible replacement Johan Manzambi for just over £50m. These support, but do not materially exceed, yesterday's Arsenal move. **No official completed permanent Rogers transfer**, no fabricated no-transfer outcome. |
| **592683** | France .64 / England .36 | Saliba (back) and backup Brice Samba (calf) are unavailable for France; Jordan Henderson (wrist) is out for England, Reece James is doubtful/likely rested, and Rice is expected to be managed. Mbappe is expected to start, but every listed XI is still projected. No official final lineup, goal or result exists. Friday's direct FanDuel third-place prices **−215/+172** de-vig to **.6499/.3501**, essentially the existing market read; no material injury-driven rewrite. ET/pens remain included. |
| **674079** | Dricus du Plessis .70 / Kamaru Usman .30 | Witnessed Oklahoma City official weigh-in results: **du Plessis 185.5 lb, Usman 186 lb**, both making the non-title middleweight limit. The Paycom Center main event remains intact. Other fighters' misses do not affect this bout. One current −250/+190 snapshot and Kalshi 67/33 remain broadly consistent with the prior. **No fight has occurred and no winner is declared**; a successful weigh-in alone does not justify a change. |
| **906651** | Hicham El Guerrouj .90 / Josh Kerr .07 / Yared Nuguse .015 / Hobbs Kessler .006 / Ethan Strand .003 (sum .994) | Full field includes Kerr, Nuguse, Kessler, Strand, **Nathan Green** and others; **Cole Hocker and Jakob Ingebrigtsen are not entered**. New Brooks detail confirms the approved custom Hyperion 222 and suit, two planned pacers (Kidder/Rudolf) and Wavelight, not a performance. Kerr still needs **2.21 seconds off 3:45.34** to beat **3:43.13**, with a 3:42 target. No July 18 race or new record is fabricated. |

## Other material reviews retained

- **241292 Spain .59 / Argentina .41:** Yamal and Porro trained separately Thursday as load management; RFEF/Reuters expected both available. Same-day laSexta reported both back training and fit. FanDuel trophy −150/+130 de-vigs to about **.58/.42**, close to the current split. No confirmed absence or final result. Mirror/L'Équipe/TOI snippets carrying July 18 timestamps were not used as evidence despite appearing in searches.
- **201629 Golden Boot:** retain Messi .62 / Mbappe .36 / Kane .01 / Bellingham .005 / Dembele .002. FIFA itself confirms **Messi 8 goals/4 assists**, and USA Today's current table confirms Mbappe **8/3**, Kane/Bellingham **6/1** and Dembele/Oyarzabal **5 goals**. Third-place goals count and assists then minutes break ties. The new Al Jazeera article was inspected, but its contradictory Messi 3-assist/Dembele 6-goal table was rejected against FIFA and corroborated tables. Mbappe's expected start is not an actual goal.
- **581542 Golden Ball:** retain Messi .86 / Rodri .06 / Yamal .02 / Oyarzabal .015 / Mbappe .01. Al Jazeera describes the media vote and contenders but supplies no new vote result or direct price to supersede the fresh odds already incorporated.
- **981188 LeBron:** retain Warriors .38 / Cavaliers .35 / 76ers .13 / Heat .10 / Timberwolves .025 (sum .985). CBS confirms **no public team choice**. Current Warriors 39/Cavaliers 35 and related snapshots support the existing split; recruitment and commissioner scheduling pressure are not a choice.
- **805635 Skubal:** retain Braves .28 / Cubs .23 / Rays .18 / Dodgers .13 / Astros .06 (sum .88). ESPN's newest conditional group is again Dodgers/Cubs/Braves/Rays, while Heyman retains Braves among the strongest. No completed trade; Tigers skepticism changes event conditionality, not a reason to invent a no-trade outcome. Residual covers other suitors.
- **855662 Alcaraz:** retain Cincinnati .80 / US Open .13 / DC .005 / Los Cabos .001. July 17 stories repeat entry/intended return subject to medical clearance, without a new personal statement superseding that plan. Entry is not actual participation.
- **556116 Russell .76 / Hamilton .24:** current points **Antonelli 179, Russell 154, Hamilton 147, Leclerc 108**. Russell's maximum 25-point gain can only tie Antonelli, who holds the wins tiebreak; Leclerc cannot reach Hamilton's post-race second-place total. Thus Russell/Hamilton remain the exhaustive outcomes. Verstappen FP1 fastest/Hamilton second and Antonelli FP2 fastest are practice results, not Belgian race points or Hungarian final practice.
- **449245, 970163:** retain both Pathirage/Nadeem/Chopra/Peters/Walcott distributions. ESPN's full Indian squad confirms Chopra plus Rohit Yadav and Yash Vir Singh as actual javelin entrants; that nomination news does not create a new performance/fitness adjustment. Genuine residual covers the wider field.
- **108618, 160265, 770763, 875467, 617889, 450664:** no completed own-player move or new largest fee. Manzambi's just-over-£50m incoming Villa deal does not beat Elliot Anderson's reported £116m benchmark. Preparing a Konsa offer is not a completed Konsa move.
- **45561, 131869, 920782, 179451, 971366:** no new completed gymnastics result, first series fifty, second Test result, opening-Test five-wicket haul, or third-Test Pakistan first innings. Rohit stories and Sobers obituaries were unrelated keyword matches.
- **668636, 447470, 594916, 48458, 475441, 669987:** Belgian practice is not a result in these future races/sessions; no transfer of evidence across questions.
- **653425, 354508:** no material own-event final field, withdrawal or performance. Kerr's London mile coverage is unrelated.
- **891014, 277746, 372528, 418046:** Cincinnati's entry list confirms Sinner/Zverev/Alcaraz/Djokovic and others, but no match fitness, draw or conditional opponent is established. No extra title/opponent rewrite beyond q855662's intended-return update yesterday.
- **608158, 260735:** retain existing women's US Open/Cincinnati distributions. Raducanu's absence changes q443143's actual named field; it does not justify arbitrary changes to these named contenders without a new draw/result.
- **259947:** no material British MotoGP main-race result, entry or prognosis. Pittsburgh Vintage Grand Prix leads were irrelevant.

The 39 retained qids are exactly **241292, 26225, 556116, 592683, 674079, 906651, 981188, 805635, 855662, 201629, 581542, 449245, 970163, 108618, 160265, 770763, 875467, 617889, 450664, 45561, 131869, 920782, 179451, 971366, 668636, 447470, 594916, 48458, 475441, 669987, 653425, 354508, 891014, 277746, 372528, 418046, 608158, 260735, 259947**.

## Twenty-four-search ledger

1. Rogers completed transfer versus bids/talks. 2. France–England injuries and XIs. 3. UFC official weigh-in/bout status. 4. London mile full field, pacing and shoe. 5. New Al Jazeera awards article. 6. Yamal/Porro availability and final prices. 7. LeBron actual choice and current odds. 8. FIFA official Messi assist corroboration. 9. France–England direct third-place prices. 10. Skubal actual-trade status/suitors. 11. Alcaraz personal-plan versus entry. 12. Belgian practice/current points. 13. Completed-transfer and Manzambi check. 14. Broad cricket result check (no articles). 15. Exact FIFA Dembele-table follow-up (no articles). 16. Commonwealth javelin entries/fitness. 17. Commonwealth gymnastics selection/withdrawals (no articles). 18. West Indies–Pakistan exact scorecards (no articles). 19. India–Zimbabwe first-fifty/schedule check (no articles). 20. Tennis/athletics/MotoGP own-event leads. 21. Initial exact DC full-field search (no articles). 22. Golden Boot corroborated current tables. 23. Raducanu Washington absence follow-up. 24. Official WTA Washington full field.

## Authoritative reconciliation

At reconciliation `/agent/workspace/predictions/2026-07-17.json` had **2 unique qids total**: the accepted sports **q443143** row and other-desk/near **q988210**, which is not claimed in the sports manifest. The actual q443143 payload exactly matches the accepted-only sports manifest above and occurs once. All probabilities are real, finite, nonnegative, with 1–5 genuine outcome names and sum ≤1.

No manual edit was made to `market.csv` or anything under `predictions/`; no Git activity, parent close, retrospective resolution edits, or `next_day` call.
