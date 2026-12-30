# 2026-07-08 targeted review

Reviewed exactly the nine assigned active questions. **7/7 changed forecasts were accepted on the first call**, using **7/9 shared searches**. Saved the full audit to `/agent/workspace/memory/review_2026-07-08_worldcup.md`.

**Accepted payloads**
- `457239`: `{"Argentina":0.723,"Switzerland":0.277}`
- `935518`: `{"France":0.56,"Spain":0.333,"Morocco":0.056,"Belgium":0.051}`
- `439898`: `{"Argentina":0.427,"England":0.374,"Norway":0.131,"Switzerland":0.068}`
- `592683`: `{"Spain":0.206,"Argentina":0.148,"England":0.135,"France":0.101,"Norway":0.113}`
- `201629`: `{"Lionel Messi":0.387,"Kylian Mbappe":0.355,"Erling Haaland":0.106,"Harry Kane":0.095,"Ousmane Dembele":0.017}`
- `241292`: `{"France":0.32,"Spain":0.191,"Argentina":0.183,"England":0.16,"Norway":0.056}`
- `581542`: `{"Kylian Mbappe":0.31,"Lionel Messi":0.284,"Erling Haaland":0.107,"Harry Kane":0.095,"Michael Olise":0.077}`

**Unchanged**
- `199448`: `France 0.767 / Morocco 0.233`; the fresh pairwise de-vig differed by only about 0.0055, so no cosmetic resubmission.
- `524604`: No official FIFA final-referee appointment. Egypt’s complaint and Tello’s quarterfinal assignment do not qualify.

All match, semifinal, and champion pools contain only legal survivors. Champion residual explicitly covers **Morocco, Belgium, and Switzerland**. Dembele remains Boot’s fifth name on **4 goals/2 assists**; Oyarzabal, Bellingham, Lukaku, De Ketelaere, and other live candidates retain residual access. Belgium’s match-by-match record supports **Lukaku on four goals**, notwithstanding conflicting three-/five-goal summaries.

Material uncertainties: direct Argentina prices vary by book; third-place probabilities use the explicitly documented neutral conversion model; Golden Ball retains substantial Bellingham/unlisted-player residual. No post-July 8 source or future match result was used, and `next_day` was not called.
