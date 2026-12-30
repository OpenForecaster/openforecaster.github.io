# Daily checkpoint — 2026-09-04 (post-audit, pre-transition)

## Market, resolved outcomes and review scope

- Market: **252 total / 73 active / 179 resolved**. The four September 3→4 resolutions were q205592 **Sugar**, q224345 **Malaysia**, q568969 **Troy Parrott**, q790870 **Golden Global Bank**. No new active questions appeared.
- Initialization authenticated September 3 closure `ec4e665fc12644b2d12b80a423c937f305e630e6bac538591135ebd7b7f54383`, carried **73 valid active forecasts**, found no September 4 receipts, and generated **29 scoped questions**, including q673971 as the only **September 5-priority** question. Corpus: **191,867 records**; excluded future/undated **260**; future-index **0**.
- All 29 questions received explicit adjudication. Broad search, focused awards/venue search and remaining questions search remain preserved as bounded evidence, not proof of the absence of an unindexed event. **21 complete source bodies and 47 exact quotations** passed authentication.
- The September 5-priority **MAGA Inc.** question remains an explicit hold: CBS reports Securing American Greatness’s nationwide Trump-centered ad and MAGA Inc.’s $827,000 donation to Graham, not MAGA Inc.’s first state-specific general-election advertising commitment. America PAC’s Texas/Maine/Ohio/etc. printing spending is a different entity.

## Seven submitted material changes

- **q216881 Emmy comedy:** Hacks **.43**, Widow’s Bay **.16**, Shrinking **.08**, The Bear **.065**, Margo’s Got Money Troubles **.055**, other actual nominees **.20 residual**. The Comeback was not a comedy-series nominee and was removed. Hacks has 24 nominations for its final season; Widow’s Bay has 19 as the leading new program.
- **q284913 La Liga leader:** Barcelona **.62**, Real Madrid **.345**, Atlético **.015**, Betis **.015**, Villarreal **.005**. Before Betis beat Madrid 1–0, Barcelona already led Madrid on goal difference with both on nine points. Madrid is now three behind; its remaining potential recovery and other teams’ possible interruption remain priced rather than resolving the September 20 table early.
- **q440552 Emmy drama actress:** Rhea Seehorn **.48**, Keri Russell **.13**, Zendaya **.12**, Chase Infiniti **.065**, Carrie Coon **.035**. These are the five nominees; Kathy Bates was not in that category’s nominee list. Seehorn has Golden Globe/Critics Choice success and contemporaneous early-favourite support.
- **q668636 Italian GP:** Antonelli **.055**, Russell **.285**, Hamilton **.16**, Norris **.255**, Leclerc **.125**, other drivers **.12 residual**. Russell was fastest across Friday practice, Ferrari led FP1 with Leclerc and had a power-unit upgrade, and Norris said pace needed work. Antonelli’s back-grid penalty remains priced. Qualifying can still supersede this estimate tomorrow.
- **q873349 Emmy drama:** The Pitt **.43**, Pluribus **.235**, Slow Horses **.055**, Paradise **.06**, A Knight of the Seven Kingdoms **.05**, other actual nominees **.17 residual**. The Pitt is defending champion with 25 nominations; Pluribus has 18.
- **q891014 men’s US Open champion:** Alcaraz **.365**, Zverev **.225**, Shelton **.125**, Medvedev **.07**, Karen Khachanov **.04**, other live players **.175 residual**. Auger-Aliassime has been eliminated and was removed. Zverev survived a second consecutive five-setter; Khachanov earned named coverage. Alcaraz, Shelton, Fritz, Cobolli, Medvedev and the remaining live field continue to be tracked.
- **q971366 England bowling:** Ollie Robinson **.40**, Josh Tongue **.25**, Gus Atkinson **.17**, Jofra Archer **.15**, Sam Cook **.03**, other live squad possibilities **receipt residual**. Brydon Carse is expressly absent from the third-Test squad and was removed. Sonny Baker retained his squad place; no completed first innings exists yet.

## Holds and criteria worth rechecking tomorrow

- **Men’s furthest U.S. player and women’s champion:** Fritz and Tien advanced strongly; Sabalenka to the last 16, Gauff, Świątek, Rybakina and Andreeva also advanced. Named contenders remain live, so another repricing based only on survival is not automatically justified. Pegula and other live women remain in the residual.
- **Ebola:** one new Kayna/North Kivu case after four cases there since mid-May is not WHO’s required future weekly provincial assessment. It will matter if the September 10–16 window confirms sustained local growth.
- **Venice:** ovation and press reception are not a Special Jury Prize award. **Brazil:** de Moraes/Mendonça’s dispute is not an Andrei Rodrigues suspension order.
- **Monza’s next-day effect on Spain:** practice results are team-form evidence, not a Madrid classification, and Italy’s grid penalty is not carried automatically into Spain. q48458 therefore held after yesterday’s substantive Norris correction.
- **Javelin, 200m, 5,000m, Mayun, census, court, diplomacy, Okinawa, sponsorship, UEFA, orbital weapons, fuel stations, Manchester derby and Villa–Forest:** no new qualifying field, physical-control change, formal proposal, judgment, venue, election result, front-of-shirt announcement, host announcement, already-deployed weapons acknowledgment, repeated direct fuel-station sequence, derby result or intervening Villa–Forest result was established.

## Genuine receipts and audit

- `predictions/2026-09-04.json`: exactly **seven genuine receipts**, in q216881, q284913, q440552, q668636, q873349, q891014, q971366 order. SHA-256: `ba0d3118d4b28e12e79574c43ecb0b9ff89050fa1d023c64e54458b562a79164`.
- Reconciled registry SHA-256: `25a04916b5516b8ef33b8dffc5f5de9bf86be3210fc40b155498fdd568ff3428`; 66 active forecasts unchanged.
- Parent review SHA-256: `9f846f4c5292a925bad7cfd141df3a5a749454ad00a20bbd1fc367a4106ce039`; sources SHA-256: `21dc5ef559ec228e1711515f27aa53aaaeb17062a72d921441d2fdb9d7f1b358`.
- Broad search SHA-256: `4f126f9fc7cb96dfe0dd246d179c514dc9caaa8d7bf11968b431e65026c4ee6a`; awards/venue search SHA-256: `e8d13605ef48fd14fff290d4c2b0418e8e7cd638066e1f1639a4e30660fa9e71`.
- Strict audit **PASS**: 73 active / 179 resolved / seven receipts / seven changes / 66 unchanged. SHA-256: `3b5e82ae1f4d0ed2d55e4a7dc1b689d6d451375798a969ad12e0e72aaebddf64`.
- A separate one-shot closure must verify the frozen September 3 chain, 73 valid forecast memberships, exact actual-receipt equality, all 29 rationales, 21 full sources and 47 quotations, 191,867-record corpus cap, and absence of September 5 receipts/articles. No September 4 `next_day` call has occurred.
