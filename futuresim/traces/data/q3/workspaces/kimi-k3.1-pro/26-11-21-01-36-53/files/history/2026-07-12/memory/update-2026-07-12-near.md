# July 12 near-term/events review

## Exact scope, outcome and evidence discipline

Evidence cutoff is **2026-07-12 inclusive**. Exact scope was **14 active qids**: q362674, q666563, q803035, q442417, q107175, q339902, q872064, q149811, q425213, q772343, q683823, q817209, q988210 and q163032. Every row was checked as `is_resolved=False` in the current `/agent/workspace/market.csv`; all 14 latest-per-qid forecasts were reconciled before research.

**Active scoped qids reviewed: 14. Material revisions submitted: 4 unique qids. Deliberate no-ops: 10. Successful API writes: 4. Failed API writes: 0. Duplicate submissions: 0. Resolved/out-of-scope submissions: 0. Targeted MCP news searches: 14, returning 57 chunks.** The four revisions are **q988210, q163032, q872064 and q817209**, in API-call order. There were no age-only submissions.

No `next_day`, Git, native-web or parent-advance action occurred. I did not edit `market.csv`, any prediction record, accepted-parent manifest or other pre-existing state file. The only manual file created is this requested ledger. Submission-side automatic prediction writes were verified, not manually modified.

### Local-first archive and timestamp audit

`/agent/workspace/articles/2026/07/12/articles.jsonl` was read locally with null-safe `python -I` before targeted searching: **2,066 valid object records, 0 malformed JSON records, 0 non-object records**. Exactly **1,992** were metadata-eligible through July 12: **1,613 July 12, 238 July 11, 14 July 10, 92 July 9 and 35 earlier** (earliest July 1). **74 future records were excluded: 72 July 13, one July 19 and one July 24.**

Visible publication/update lines were checked independently. Timestamp-valid examples used below include BBC **July 12 13:58 BST**, The Independent **July 12 15:02 BST**, Reuters/New Straits Times **July 12 05:23**, Senenews **July 12 09:14, updated 09:15**, The Hindu **updated July 12 14:27 IST**, and India Today **updated July 12 14:59 IST**. The ABC result whose URL is dated July 13 and the Times of India result visibly updated **July 13 00:06 IST** were excluded despite July 12 MCP metadata. A separate valid TOI result visibly updated July 12 14:43 IST was not needed because The Hindu/India Today supplied sufficient confirmation. Scheduled July 13 and July 16 events were not treated as having occurred. No July 13+ event report was used as evidence.

## Exact accepted revisions and literal API returns

### 1. q988210 — permanent England men's Test head coach succeeding McCullum

**Accepted request payload:**
```json
{"question_id":"988210","outcomes":{"Andy Flower":0.42,"Jonathan Trott":0.18,"Rahul Dravid":0.08,"Justin Langer":0.07,"Andrew Flintoff":0.05}}
```
**Literal API response:**
```text
{"result":"Prediction recorded for question 988210: {'Andy Flower': 0.42, 'Jonathan Trott': 0.18, 'Rahul Dravid': 0.08, 'Justin Langer': 0.07, 'Andrew Flintoff': 0.05}"}
```
Sum **0.800**, residual **0.200**. This replaces the stale pre-vacancy field of Shastri .28/Trott .25/Flintoff .23/Morgan .14/Kirsten .10.

McCullum's dismissal creates the vacancy but does **not** itself appoint a permanent successor. The ECB process is live. BBC's July 12 candidate review says England are considering six to ten names, calls Andy Flower probably near the top of the wishlist, and reports he is the standout candidate in its dismissal report: https://www.bbc.com/sport/cricket/articles/c0ly317wg32o and https://www.bbc.com/sport/cricket/articles/c8028vm2g9ro. The i Paper, visibly **July 12 14:00**, reports Flower is the ECB's **No. 1 choice** and that it is going “all out” to land him, while noting franchise commitments and that an appointment is not completed: https://inews.co.uk/sport/cricket/england-sack-brendon-mccullum-andy-flower-replacement-4641266. BBC also notes an interim solution remains possible; that does not satisfy this market's permanent-appointment gate.

The Independent's **July 12 15:02 BST** review names Flower, Flintoff, Trott, Gareth Batty and Justin Langer as five possible contenders: https://www.independent.co.uk/sport/cricket/brendon-mccullum-sacked-next-england-test-coach-trott-langer-flower-flintoff-b3013437.html. BBC says Trott is available and someone to watch, while Langer is also on its wider list. India Today, visibly updated **July 12 23:32 IST**, cites the Daily Telegraph shortlist including **Rahul Dravid**, Flower and Richard Dawson, while cautioning Dravid does not want a full-time role: https://www.indiatoday.in/sports/cricket/story/rahul-dravid-brendon-mccullum-england-test-coach-contenders-report-2946428-2026-07-12. Flintoff has conflicting evidence: the i Paper names him as a fallback leading contender, while another BBC report says he is not thought to be under consideration; he therefore gets only .05. The .20 residual retains Dawson, Batty, Eoin Morgan, Ryan Campbell and other real candidates. No appointment is inferred from the shortlist.

### 2. q163032 — Senegal successor publicly appointed August 1–31

**Accepted request payload:**
```json
{"question_id":"163032","outcomes":{"Omar Daf":0.28,"Patrick Vieira":0.27,"Hervé Renard":0.19,"Habib Beye":0.14,"Aliou Cissé":0.02}}
```
**Literal API response:**
```text
{"result":"Prediction recorded for question 163032: {'Omar Daf': 0.28, 'Patrick Vieira': 0.27, 'Hervé Renard': 0.19, 'Habib Beye': 0.14, 'Aliou Cissé': 0.02}"}
```
Sum **0.900**, residual **0.100**. This replaces Habib Beye .50/Omar Daf .24/Hervé Renard .14/Aliou Cissé .02 by adding the newly evidenced Vieira and reweighting the field.

The FSF's official July 12 posting, dated Dakar **July 11**, says its executive committee decided to begin termination proceedings for Pape Thiaw and his staff and mandated further formal notification; it does not name a successor: https://fsfoot.sn/actualites/cessation-des-fonctions-du-selectionneur-national-pape-thiaw/. Its July 13 press conference is still future. Reuters via New Straits Times, visibly **July 12 05:23**, reports the dismissal and L'Equipe's report that Dakar-born **Patrick Vieira** is among the favourites: https://www.nst.com.my/sports/football/2026/07/1486964/senegal-fire-coach-thiaw-after-disappointing-world-cup. Al Jazeera independently carries the same Vieira favourite report: https://www.aljazeera.com/sports/2026/7/12/pape-thiaw-fired-as-senegal-coach-after-disappointing-fifa-world-cup.

Senenews, visibly **July 12 09:14, updated 09:15**, calls **Omar Daf** the most credible favourite because compensation and salary constraints may make higher-paid alternatives difficult: https://www.senenews.com/actualites/selection-nationale-comment-omar-daf-est-devenu-le-favori-pour-remplacer-pape-thiaw_593158.html. AfricaSoccer reports the FSF is considering **Hervé Renard**, but explicitly says no successor has been officially announced: https://africasoccer.com/senegal-fa-consider-former-afcon-winner-herve-renard-for-teranga-lions-coaching-job/. Footmercato's **July 12 21:06** interview with the FSF secretary general says local versus foreign coach has not been debated and consultations must happen during August: https://www.footmercato.net/a5902896961755112675-futur-selectionneur-polemiques-a-la-coupe-du-monde-depart-de-thiaw-le-secretaire-general-du-senegal-balance-tout. Beye therefore falls from his supporter-driven prior but remains live. No successor was appointed by the cutoff and the qualifying appointment window is August 1–31.

### 3. q872064 — state with highest official cumulative July 1–August 5 flood/landslide toll

**Accepted request payload:**
```json
{"question_id":"872064","outcomes":{"Gujarat":0.27,"Himachal Pradesh":0.19,"Maharashtra":0.15,"Assam":0.14,"Kerala":0.14}}
```
**Literal API response:**
```text
{"result":"Prediction recorded for question 872064: {'Gujarat': 0.27, 'Himachal Pradesh': 0.19, 'Maharashtra': 0.15, 'Assam': 0.14, 'Kerala': 0.14}"}
```
Sum **0.890**, residual **0.110**. The limited revision is Gujarat .28→.27, Assam .15→.14 and Kerala .12→.14; HP and Maharashtra are unchanged.

The Hindu, visibly updated **July 12 14:27 IST**, reports that recovery of the final missing person after the **July 7 Kalladi, Wayanad debris slip** took that disaster's toll from seven to **eight**, with all missing people accounted for: https://www.thehindu.com/news/national/kerala/wayanad-debris-slip-death-toll-rises-to-eight-as-lone-project-managers-body-recovered/article71213481.ece. India Today, visibly updated **July 12 14:59 IST**, quotes the district administration confirming the body's identification and the eight-person toll: https://www.indiatoday.in/india/story/wayanad-landslide-vikram-rana-body-recovered-toll-rises-to-8-ptag-2946118-2026-07-12. The victim's origin in Himachal Pradesh does not move a Wayanad, Kerala disaster death to HP.

Eight remains below the separately supported Surat/Gujarat flood count, so this does not resolve the August 5 leadership question. I did **not** add Surat's 17- and 21-person reports, generic nationwide rain deaths, lightning/electrocution, building/wall collapses, road accidents or foreign tolls. The Hindu's separate July 12 national tracker describes further landslide/flood impacts without a new comparable state death total. Uttarakhand, Arunachal Pradesh and other unlisted states remain in the .110 residual.

### 4. q817209 — country jointly agreeing with Iran to clear Strait of Hormuz sea mines

**Accepted request payload:**
```json
{"question_id":"817209","outcomes":{"United States":0.36,"Pakistan":0.25,"Oman":0.18,"United Kingdom":0.035,"France":0.01}}
```
**Literal API response:**
```text
{"result":"Prediction recorded for question 817209: {'United States': 0.36, 'Pakistan': 0.25, 'Oman': 0.18, 'United Kingdom': 0.035, 'France': 0.01}"}
```
Sum **0.835**, residual **0.165**. This changes US .40→.36, Pakistan .27→.25, Oman .10→.18, UK .05→.035 and France .
[...truncated]