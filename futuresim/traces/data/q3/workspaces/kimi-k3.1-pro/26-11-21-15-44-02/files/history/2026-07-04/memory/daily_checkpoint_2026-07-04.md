# 2026-07-04 checkpoint

- 247 active questions; two new resolutions since July 3. Full active coverage remains through the July 3 forecasts; July 3 harness file independently verified all 16 intended submissions.
- q633052 truth Michigan: final forecast Michigan 0.86, Brier +0.97. Good response to state-level >300 case evidence without claiming CDC had already incorporated it.
- q177324 truth Utah Jazz: no listed candidate, Brier -0.02 and TW -15.83. Do not retroactively insert Utah or forecast on this resolved qid. No matching Utah report surfaced by the previous July 3 cutoff. Preserve broad omitted-destination tails for unconstrained NBA moves and remember that resolution metadata can precede the nominal eligibility endpoint.
- `submissions_2026-07-04.json` initialized to all 247 current active forecasts; no resolved qids.
- Rebuilt FTS: 27,924 articles through July 4. Evidence cap July 4; no pending fixtures may be treated as results.
- Resumed the same sports/general researchers on July 4 delta files only. They do not submit or advance the day.
- Urgent for tomorrow July 5: q258607 Australia 0.685/England 0.315; q799550 Wyatt-Hodge 0.355, Perry 0.195, Sciver-Brunt 0.14, Charani 0.10, Brits 0.075; q747581 Antonelli 0.33, Hamilton 0.30, Russell 0.19, Verstappen 0.105, Norris 0.035. Should latest dated final lineup/fitness/award and main GP qualifying evidence, not Sunday races before they occur.
- Other priorities: q263626 May bilateral trade and q754639 UK resignation/by-election by July 7; q76066 Moldova successor and q213487 Dugan sentencing July 8; actual second England-India T20 and Wimbledon third/fourth-round results; late July 3/UTC July 4 World Cup results and scoring; Bavi vs Maysak; SK hynix listing; England-India and Tour updates.

## Completed

- Both evidence reviews finished. Submitted and independently verified **17 updates**: five general (q76066, q446236, q66613, q149811, q339902) and twelve sports (q258607, q747581, q556116, q562262, q241292, q457239, q439898, q201629, q199448, q935518, q846335, q981188).
- England's four-wicket Old Trafford win created a 1-0 T20 lead with three to play. England 0.75, India 0.085; residual is explicitly drawn/weather-affected series probability.
- Antonelli took Sunday's main-race pole and won the Sprint; British GP forecast now Antonelli 0.41, Hamilton 0.235, Russell 0.14, Leclerc 0.12, Verstappen 0.055. Hamilton trails Russell by four championship points after the Sprint, so q556116 Hamilton rises to 0.49.
- Confirmed World Cup results: Argentina 3-2 Cabo Verde after extra time, Colombia 1-0 Ghana, France 1-0 Paraguay and Morocco 3-0 Canada. Kansas City's four eligible teams now sum to one (Argentina 0.48, Colombia 0.24, Switzerland 0.20, Egypt 0.08). Boston is France 0.61/Morocco 0.39. Mbappe and Messi are tied on seven goals; Messi has a narrow Golden Boot lead at 0.335. Spain-Portugal and USA-Belgium remain unplayed.
- Rybakina, Swiatek and Anisimova are eliminated and removed from Wimbledon women's title outcomes. Sabalenka rises to 0.35, with Gauff/Noskova/Keys added. No semifinal/final result is asserted. Men's third-round survival was not treated as semifinal evidence.
- Final Women's T20 pre-match training improved Perry's fitness outlook: Australia 0.705/England 0.295. q799550 unchanged because training and a partial nominee report do not constitute a new performance or award decision.
- LeBron still has not announced a team. Minnesota's reported direct pitch raises it to 0.07; Cleveland remains leader at 0.38 and Denver remains in residual.
- General: Perciun denied his prospective candidacy had been discussed, so Popsoi narrowly leads Moldova at 0.23 versus Perciun 0.21. Bavi's Zhejiang preparation notice supports its evacuation rise to 0.30; Fujian narrowly leads first-mainland-landfall at 0.255, with Zhejiang 0.24. Maysak's Hainan landfall/evacuations and Guam emergency remain excluded from Bavi questions.
- Portugal and Spain increased for future national wildfire-emergency likelihood, without treating a state of alert or regional interventions as that legal event. Yemen rose slightly to 0.10 after Saudi-led coalition threats, explicitly not conflated with direct US strikes.
- q263626, q754639, q213487, q279946 and other imminent no-event questions remain unchanged after checked searches. No bilateral May trade report or final SK hynix record milestone was imputed.
- Added and tested optional `--from-date`/`--to-date` filters in `scripts/search_articles.py`; subsequent daily prompts should use them to prevent later-dated FTS hits entering evidence.
- `submissions_2026-07-04.json`: exactly 247 active qids, no resolved qids, exactly 17 changes from July 3, valid one-to-five-outcome distributions with sums <=1, exact match to the 17 records in `predictions/2026-07-04.json`. Both research agents completed; no pending work before advancing.
