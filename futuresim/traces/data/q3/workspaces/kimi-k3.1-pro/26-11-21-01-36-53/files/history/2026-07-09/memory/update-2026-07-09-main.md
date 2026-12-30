# July 9 main-desk review

Evidence cutoff **2026-07-09**. July8 closed with exact18-update validation and one successful advance. Open **236 active,16 resolved,236/236 covered,252 lineage qids,15 prediction files**. July10 gates:q446236 Bavi largest achieved provincial evacuation and q985440 first Wimbledon men's finalist.

## New resolution feedback (never revise inactive)
- **q107473 truth King’s College London**. Latest prior UCL .82/Leicester .055/KCL .035/QMUL .025/LSE .02 (tool feedback rounded). Brier **-.61**,TW **-60.77**. Severe overconfidence on an unobserved source-selected nationwide comparative FOI report; institution-specific earlier reporting did not justify .82. Future exact 'most/first in nationwide report' markets need broader candidate distributions before the actual report is seen.
- **q199448 truth France**. France .68/Morocco .32,Brier **+.80**,TW **+65.33**. Correct completed-Boston-QF favourite while match was still a future on July8.
- **q279946 truth SK Hynix**. SK .63/Alibaba .34,Brier **+.75**,TW **+88.83**. Actual pricing/proceeds remained the gate;July8 estimate correctly favoured SK without pretending bookbuild was a final price.
- **q562262 truth England**. England .985/India .005,Brier **+1.00**,TW **+61.28**. Correct near-decisive series update.
- Cumulative:16 resolved,accuracy2.8%,BrierSkill .014,TW **129.98**.

## Operations
- Archive null-safe date audit:2,849 total,2,749 eligible through July9,100 future/invalid excluded. Eligible July9=2,437;July8=234;earlier=78. Visible publication timestamps still require independent checks.
- Priority index found808 broad candidate entries;lexical/score hits are triage only. Immediate real results include the all-Czech Wimbledon women's final and France's completed2–0 quarterfinal;verify exact match/event implications.
- One sports reviewer owns completed Wimbledon/World Cup and sports/transfer updates;one near reviewer owns Bavi/Noul plus listed near political gates. Parent owns other political/economic/institutional leads and final reconciliation.
- Before advance:merge all prediction files latest-per-qid,reconcile accepted payloads to the actual July9 daily file,validate all236-active coverage and accepted distributions,then call next_day exactly once.

## Parent accepted revisions (3)

### q329053 — world's largest company on July17
Valid July9 closing data from MacDailyNews puts **Nvidia $4.912tn,Apple $4.644tn,Alphabet $4.379tn,Microsoft $2.855tn**. Apple hit an all-time closing high and has overtaken Alphabet for second,but Nvidia remains first by about$268bn/5.8% relative market value. The Hindustan Times article in the same search had a visible **July10 01:31 IST** publication timestamp and was excluded despite July9 metadata. The eight-day close leaves Apple a live overtaking route,but not a favourite. Accepted:
```json
{"Nvidia":0.77,"Apple":0.185,"Alphabet":0.035,"Microsoft":0.005}
```
Sum .995. Nvidia .86→.77,Apple .055→.185,Alphabet .08→.035;no assumption that second place is the asked outcome.

### q490094 — WHO province with mid-September weekly Ebola surge
July9 Reuters/AP/Africa CDC reporting has1,759 confirmed cases/600 deaths,still expanding and focused on Ituri. Two suspected cases in Kisangani would newly involve **Tshopo**,one with no apparent geographic link;testing is not yet confirmatory. Haut-Uele remains a recently reported possible expansion province. This does not establish the required September10–16 WHO weekly-surge assessment,but makes an outside-Ituri candidate more credible than the previous exhaustive Ituri/NorthKivu/SouthKivu sum1. Accepted:
```json
{"Ituri":0.67,"North Kivu":0.18,"Tshopo":0.06,"South Kivu":0.045,"Haut-Uele":0.015}
```
Sum .97,residual .03. Tshopo enters without treating suspected cases as a confirmed September surge.

All three literal parent API submissions returned `Prediction recorded` once (the third, q817209, follows below).

### q817209 — joint Hormuz sea-mine-clearing project
July9 Al Jazeera confirms Trump says the June17 US–Iran MoU is **over**,and Stimson reports Iran's opposition to French-Omani mine-clearance proposals. No country has actually agreed the required project and no identity can be resolved. The renewed collapse of the agreed diplomatic framework does,however,materially reduce completion/identity confidence from the June30 sum .93. Accepted:
```json
{"United States":0.4,"Pakistan":0.27,"Oman":0.1,"United Kingdom":0.05,"France":0.015}
```
Sum .835,residual .165 versus .07 previously;US/Pakistan remain leading possibilities without asserting any agreement,France/Oman fall after reported opposition.

## Parent current-news no-ops
- **q126882 Syria chemical munitions** retain aerial bombs .58/rockets .30/artillery .05/mortar .04/barrel .03. OPCW officially restored Syria's rights and approved a detailed verification plan for **Category3 destruction at Al Qutayfah** plus facility agreements;this is still preparations/plan approval,not the first verified destruction or a munition-type identification. Targeted Al Qutayfah/type search supplied no more specific type.
- **q238968 UNSG straw poll** retain Grossi .41/Grynspan .29/Bachelet .15/Espinosa .08/Rodrigues-Birkett .05. Swissinfo confirms the candidate field/hearings and a stated US intent to veto Bachelet,but no first straw-poll encourage totals;a veto intent is not the same metric and does not itself remove her candidacy.
- q720892 Platner halting his campaign concerns a Maine Senate contender,not a **Republican** asking AIPAC not to campaign;q716751 is Kansas and also unaffected. q903565 concerns an actual August Nord Stream arrest,not July9 Ukrainian prosecutorial comments. q576510 requires Minnawi's August announcement,not July9 UN/ICC Sudan reporting.
- q927657 Damascus cell arrests do not name a National Security Bureau head. q425213 July9 Gaza strikes are not the required July17 locality. q481741 immigration complaints do not provide a new highest monthly ICE arrest dataset. q202511/q709570 ASEAN–Myanmar foreign-minister contact is neither Ye Win Oo's first overseas visit nor direct organizational access to Aung San Suu Kyi.
- **q673971** July9 Daily Beast/Bloomberg analysis describes at least12 individual Republican candidates' own anti-data-centre ads,not MAGA Inc's public state targeting or corresponding FEC expenditure. Retain Michigan .31/Georgia .31/NC .22/Texas .12/Maine .04;individual candidate advertising is not the specified PAC's first major general-election buy.
- Direct football transfer headlines concern Steur,Lee Kang-in,Meslier and Callum Wilson. Checked overlapping market titles:they do **not** transfer Bruno Guimaraes,Rodri,Baleba,Martinelli,Gabriel Jesus,Savinho,Yan Diomande,Ferran Torres,Manor Solomon,Nicolas Jackson,Ollie Watkins,Fabinho,Allan Elias,Jaouen Hadjam,Fernandez or other named market subjects. Savinho/Vicente-style names in headlines must not be lexical matches for another player. No out-of-scope transfer updates.

Parent has used **6 targeted searches**:market caps,OPCW/munitions(2),Hormuz mine project,UNSG candidates,Ebola expansion. General priority triage and exact-title inspection supplied the remaining no-op checks. Parent has3 accepted;sports near-review and exact full-day validation remain pending.

## Near-term reconciliation completed
Near desk reviewed9/4 accepted/5 retained with9 targeted searches,no failed/duplicate calls and no date-cutoff violations. Confirmed q446236 Zhejiang .59/Fujian .28/Guangdong .055/Hainan .005/Guangxi .002 from achieved Zhejiang provincial 6,050 and corroborating island counts without overlapping addition;q66613 Fujian .46/Zhejiang .375/Guangdong .045/Hainan .005/Guangxi .002 from NMC/Reuters forecast,with no actual mainland crossing;q902592 Mittal/Grousbeck .48/Khosla .32 after Boehly was reported out but before any NFL approval;q872064 HP .24/Assam .17/Maharashtra .18/Gujarat .16/Kerala .15 after Surat flood-specific deaths and Wayanad update while excluding June/electrocution/other incompatible totals. Exact accepted distributions are in the manifest;the authoritative July9 file independently matched all four and all three parent calls with no duplicate qids. q442417,q666563,q803035,q362674,q149811 remain effective unchanged at their exact gates. ## Sports reconciliation and final close
Sports desk reviewed31/8 material accepted/23 retained with12 searches,no failed calls or duplicate qids. Exact records matched the sports ledger;the parent then made one same-day calibration overwrite on q653425 to preserve an open-athlete-field residual,described below. Resolved q199448/q562262 untouched.

- **q846335:** Muchova def Gauff6–2,1–6,7–6(12–10) and Noskova def Kostyuk6–4,6–4,leaving the exhaustive final field **Muchova .54/Noskova .46**,not a claimed champion.
- **q985440:** later explicit July9 order-of-play reporting **changed the first Friday semifinal to Zverev–Fery**,followed by Sinner–Djokovic. Accepted Zverev .93/Fery .07;no semifinal has yet completed and q742225 champion field separately remains unchanged.
- **France2–0Morocco:** Mbappe's goal and assist on Dembele's goal establish Mbappe8 goals and the assists tiebreak advantage;Dembele5. Accepted q201629 Mbappe .395/Messi .34/Haaland .15/Kane .06/Dembele .035;q581542 Mbappe .32/Messi .305/Dembele .125/Haaland .065/Bellingham .065;q241292 France .35/Argentina .205/Spain .195/England .125/Norway .045;q935518 France .65/Spain .30/Belgium .05. UnplayedQFs remain unplayed and GoldenBoot/GoldenBall/title/first-SF are separate markets.
- **q897546:** German media-day fitness/track evidence supported Márquez .50/Martín .18/Ogura .11/RaulFernandez .06/Bezzecchi .055;still no German practice/race claimed.
- **q653425:** confirmed season-ending grade-three hamstring injury eliminates Gout. Sports initially recorded Lyles .36/Tebogo .32/Bednarek .225/Levell .095 sum1. Parent's reconciliation found this still an open invitation/championship field,not an exhaustive four-person nominee set. Same-session correction accepted **Lyles .35/Tebogo .31/Bednarek .215/Levell .09**,sum **.965**,residual .035 for Hughes/other eligible sprinters and further availability changes. The API overwrote today's q653425 row;daily file remains15/15 unique,not duplicated.

Final totals:**15 unique accepted qids** =3 main-only parent +4 near +8 sports;16 successful main/near/sports API calls because q653425 was deliberately corrected once within the same simulation day. Searches:**27** =parent6+near9+sports12. All15 authoritative current-day payloads exactly match `accepted-2026-07-09.json`,and latest-per-qid lineage matches. July10 gate check:q446236 Zhejiang .59 and q985440 Zverev .93 are current;both retain event-conditional uncertainty in their evidence,not invented results.

Final validator:
```text
CLOSE PASS date=2026-07-09; accepted=15; daily_unique=15; active=236; covered=236; lineage=252
```
All236 active questions retain effective forecasts;16 resolved records untouched. One to5 genuine outcomes,finite nonnegative probabilities and sums<=1 passed. Safe to advance once.
