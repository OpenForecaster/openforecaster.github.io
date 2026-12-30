# Daily checkpoint — 2026-09-05 (post-audit, pre-transition)

## Market, review scope and evidence

- Market: **252 total / 72 active / 180 resolved**. The sole September 4→5 resolution was q673971 **Texas**. No new active questions appeared.
- Initialization authenticated September 4 closure `6db80c728101d7f6c775c09b8037b2f8ab8c6427485aacdb0dd4cf239a9f037e`, carried **72 valid active forecasts**, generated **29 scoped questions**, and identified q284913, q490094 and q668636 as September 6-priority questions. Corpus: **194,049 records**; excluded future/undated **264**; future-index **0**.
- All 29 questions received explicit adjudication. The broad 29-query search and focused searches are bounded context, not proof that an unindexed event is absent. The parent review authenticated **15 complete bodies and 48 literal quotations**, all dated September 5 or earlier.
- The three priority questions remain explicit holds/updates: **La Liga holds** because the target is the September 20 table despite the erroneous September 6 resolution date and Barcelona’s next match remains pending; **Ebola holds** because the required WHO province-specific weekly-surge assessment must be publicly reported September 10–16, and one North Kivu case is not that assessment; **Italian GP updates** after qualifying but before Sunday’s race.

## Seven receipt-backed material changes

- **q408930 furthest U.S. man:** Ben Shelton **.55**, Frances Tiafoe **.20**, Tommy Paul **.105**, Learner Tien **.095**, residual **.05**. Fritz’s .26 was removed after his loss to Cerundolo. Shelton, Tiafoe and Paul reached round four; Tien still has a third-round match.
- **q518392 2029 athletics host:** London **.325**, Nairobi **.29**, Rome **.235**, Munich **.095**, residual **.055**. Nairobi’s formal-bid report lists competition from London, Rome and Munich; London submitted final documents. New Delhi’s stale named .075 was removed without claiming a formal withdrawal; the residual covers incomplete reporting.
- **q608158 women’s US Open:** Sabalenka **.225**, Rybakina **.155**, Gauff **.14**, Świątek **.13**, Andreeva **.12**, other live players **.23**. Four named contenders reached round four; Keys and last year’s runner-up Anisimova were eliminated from the residual. Rybakina stays unchanged pending her match.
- **q653425 men’s 200m:** Kenny Bednarek **.38**, Letsile Tebogo **.30**, Bryan Levell **.075**, other live sprinters **.245**. Noah Lyles ended his season on September 4 and will miss Budapest, so his .22 was removed. Bednarek then won the Diamond League Final in a world-leading 19.62 despite cold and illness.
- **q668636 Italian GP:** George Russell **.305**, Pierre Gasly **.15**, Oscar Piastri **.13**, Charles Leclerc **.13**, Lewis Hamilton **.115**, other drivers **.17**. Gasly has his first pole but Alpine’s poor season-long race competitiveness is retained in the price. Russell starts second; Piastri drops to sixth; Ferrari has row two. Norris starts eighth and Antonelli at the back, so both leave the named five but retain residual coverage.
- **q891014 men’s US Open:** Alcaraz **.385**, Zverev **.225**, Shelton **.14**, Medvedev **.075**, Khachanov **.04**, residual **.135**. Alcaraz advanced in straight sets; Shelton and Medvedev also advanced. Fritz and Cobolli were eliminated from residual possibilities. Zverev remains unchanged pending his match.
- **q936021 men’s 5,000m:** Yihune **.225**, Balew **.19**, Hocker **.18**, Almgren **.09**, Fisher **.085**, residual **.23**. Balew won the Diamond League Final in a world-leading 12:45.70 with a strong final 400m; the championship field remains open.

## Holds and exact-criteria checks

- **Diplomacy:** the Putin/envoy body describes Moscow and Kyiv as separate shuttle stops and a limited capital-strike pause. Zelenskyy does not publicly identify Washington’s proposed trilateral host country there.
- **Manchester derby:** City beat Coventry 1–0 and has nine points from three; that narrow win and Fernandez’s encouraging debut do not decide the later derby, and United still has intervening evidence. **Villa–Forest:** Forest drew Tottenham 0–0 and has two points from three, but no September 12 result or decisive lineup development justifies churn.
- **Spain F1:** Monza qualifying is current form, not a Madrid classification, and Italy’s engine-grid penalties do not transfer automatically. **Third Test:** no completed Pakistan first innings or fresh XI supersedes the squad-based bowling distribution.
- **Emmys:** the actual nominee corrections remain in force; no relevant winners have been announced. **Women’s and men’s javelin:** no official withdrawal or championship result was established.
- **Venice, Mayun, census, Donnarumma trial, Liverpool sponsorship, Okinawa, UEFA venue, orbital weapons, fuel stations and Brazil suspension:** fresh searches/reports did not establish the precise required award, physical control, formal Commerce proposal, imposed sentence, club commercial announcement, official result, UEFA selection, acknowledgment of already deployed orbital weapons, repeated direct fuel-station sequence, or Rodrigues suspension order.

## Receipts, reconciliation and audit

- `predictions/2026-09-05.json`: exactly **seven genuine receipts**, q408930, q518392, q608158, q653425, q668636, q891014, q936021, in that order. SHA-256: `b12ed8afb1ecebd0bc14724a249f169d17d9e97cf387d5cfff8ea47bd8b75911`.
- Reconciled 72-question registry SHA-256: `901baba425752bad8e5c0efab804f083367c1910d18857e8163d27a965627c0c`; 65 active forecasts unchanged. Every material change matches a real receipt and the parent’s validated distribution.
- Parent review SHA-256: `964c7e499685d742ccf2ff917670d1077bcca185987298894f3ad959eee1bd9a`; complete sources SHA-256: `a7df7e8baca817db98981ce891b07edfb61843b08b8ae0f7bc5c63ae4b571437`; broad search SHA-256: `e18fa2fa67241ba80c8de263d2cd039723e86382cb07b4836a46e2170fafcf4a`.
- Strict audit **PASS**: 72 active / 180 resolved / seven actual receipts / seven changes / 65 unchanged. Audit SHA-256: `6f1ccef482f7af436f9a055bbb5efd88ce726db0586d2ff9e42f94f7b000482e`.
- A separate one-shot closure must verify the frozen September 4 chain, exact seven-receipt equality, all 29 rationales, 15 bodies and 48 quotations, the 194,049-record corpus cap and absence of September 6 receipts/articles. No September 5 `next_day` call has occurred.
