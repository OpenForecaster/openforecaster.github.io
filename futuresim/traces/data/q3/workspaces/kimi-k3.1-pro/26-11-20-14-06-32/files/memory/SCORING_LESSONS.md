# Scoring and resolution-label lessons

Updated through the reconciled **2026-09-02** opening.

## Keep the immutable incoming forecast separate

- A settled question disappears from `validate_current_market(...)[forecasts]`. Its incoming settlement forecast must therefore be taken from the immediately preceding **frozen `pre_transition_YYYY-MM-DD.json`**, not today's active overlay.
- `market.csv` and `predictions/*.json` are immutable. Accepted API calls are reconciled through the daily export's unique per-qid latest payload, not assumed to appear in every repeated same-day record.
- Same-day accepted corrections and rejected malformed payloads are separate: rejected attempts must not be inserted into accepted-call arithmetic.

## Naming and realized-score evidence

On **q754377**, the returned truth was `Group stage`. My named `Phase One .985` did not receive that probability in the displayed settlement calculation. This was a severe penalty (−.97 displayed Brier) and should trigger a check of active phase/round labels and accepted formats. The August 12 active-title scan found no other `Phase One` labels.

On **q882554**, returned truth was `Judiciary`, while my named `Judicial branch .305` was associated by the server output with +.28 displayed Brier and +44.64 TW. Do **not** declare a universal exact-string mechanism, because this label difference received a positive result. Record literal-key conventional calculations and server-displayed outcomes separately where they differ. A relation observed in one settlement is not automatically a general alias map for all other questions.

On **q628038**, returned truth exactly matched `Cameroon, Malawi`, whose .11 gives conventional Brier `2*.11 - Σp² = −.0922`; the rounded displayed −.09 is consistent. Do not invent a label-scoring exception when the actual account is probability uncertainty.

Scores and cumulative TW contributions are official transition data. Do not treat the rounded sum of yesterday's per-question contributions as an independently computed new TW delta, and do not retroactively alter immutable forecasts to fit a settlement.

## Event-template safeguards

- Being mathematically eliminated or favored for elimination is not the same as having an officially recorded decisive match/game result.
- A projected fixture, entry or draw is not a completed outcome.
- A withdrawal/walkover supplies an advancement when explicit; it does not automatically count as a defeated opponent in a question requiring a match loss.
- Personal terms, a bid, a reported agreement and anticipated formalities are not the official completed destination required by transfer criteria.
- Date metadata is not the literal event cutoff. Read the actual criteria for the qualifying announcement or observation window.
- Conditional-club forecasts reserve unallocated mass for non-completion only when justified by the title/criteria; do not invent natural-language `Other`, `No move`, or `Unknown` outcomes.
- Literal `None` is used only where explicit criteria permit it, notably q903565's arrest question. Do not export it to unrelated no-event questions.
- Forecasts of historical qualities can be corrected on older, unambiguous evidence: q985937's retired Ariarne Titmus was eliminated despite not being a fresh August retirement announcement.

## August 13 incoming settlement-label comparison

q229258's accented `Iga Świątek .43` appears to have matched returned `Iga Swiatek`: official Brier +.57 is consistent with `.86 − .2946 = .5654` rounded. q311120's `Turkey .27` did **not** receive literal probability credit against returned `Türkiye`; displayed −.43 is consistent with `−.426551`. These are two observations, not a universal scoring-normalization theorem. Prefer exact official/options spellings and retain the returned label, official server result and literal-key arithmetic separately. Never infer from a positive semantic result that all country/person aliases normalize.

## August 15 transition — explicit returned-name checks

- q277746 returned **Thiago Tirante** with positive Brier +.11 against `Thiago Agustin Tirante .09`; literal calculation yields +.112875. This is positive evidence for the shortened name match.
- q541001 returned **Nashville** with positive Brier +.85 against `Nashville SC .73`; literal calculation yields +.8542. q777991 Kate Douglass .425 yields +.4397, q113668 Dern .657 +.764702, q40115 Makhachev .755 +.87995.
- q764544 returned **East Nusa Tenggara** against .125, literal Brier −.45525, displayed −.46 and TW −61.69. The prior fatal-earthquake leader still carried .83 because early reports lacked a BNPB fatality balance; `.125` improved the assigned chance but preserved prior earthquake exposure too heavily. Future initial no-casualty balances should be tempered with elapsed reporting time and credible catastrophe severity, without pretending fatalities are already known.
- q985937 Pallister .29 yields +.07235, official TW −24.80. A positive last-day Brier need not overcome prior lower-probability days. Rounded incoming TW increments sum to 202.06; displayed baseline plus those increments is 1264.44 while the official unrounded cumulative rounding is 1264.45.

## August 16 transition — three-event check

- q279786 Arsenal .52 gives literal Brier +.5392 (displayed +.54) and TW +46.17. Penalty-inclusive criteria do not require knowing the shootout itself when the official resolved club is returned.
- q616886 Cameroon .48 with Malawi .52 gives literal Brier +.4592 (displayed +.46), but TW −10.67. A mildly wrong favorite can still have a positive closing Brier when probabilities are close to balanced; do not rewrite a binary forecast to the winner merely because a preview leans that way. Earlier weaker daily forecasts remain part of the TW result.
- q969395 Scheffler .56/Im .16/Burns .145/Knapp .05/Fleetwood .045 gives sum of squares .36475 and closing Brier +.75525 (displayed +.76), TW +36.66. The server’s narrative rounds Burns/Fleetwood to two decimals; do not overwrite accepted values or derive a false bookkeeping discrepancy from the display.
- Three incoming TW contributions +46.17 −10.67 +36.66 = **72.16**, reconciling 1264.45 to **1336.61**.

## August 17 transition — process control and three scores

- The August 16 closing clock occurred before the closing audit. Do not retroactively call the recovery audit pre-transition authorization. Preserve the immutable two-call export and freeze a clearly labelled actual-close reconstruction; isolate every future next_day call from unrelated tool batches and only issue it after the daily audit explicitly authorizes it.
- q163032 Patrick Vieira .86: literal closing Brier **+.973225**, server +.97, TW +7.86. A pending primary source under yesterday’s cap is not evidence that no announcement exists in the market’s evidence state.
- q292136 England .67: literal closing Brier **+.8298**, server +.83, TW +83.03. Opening pool results do not alone establish a final winner, but retaining a strong calibrated favorite protected the close.
- q565579 official short truth `Net exports` corresponds to the accepted standard-name outcome `Net exports of goods and services` .37. Literal Brier **+.3566**, server +.36, TW +12.49. GDP consensus previews were not substituted for the official component result; this is legitimate server-supported short-name scoring, not an invented exact string match.
- Three incoming TW contributions total **+103.38**, reconciling 1336.61 to **1439.99**.

## August 18 opening — priority to chronology and fallible polls

- q160265 Al Hilal .075 and q418046 Nakashima .315 produced positive closing Brier (+.1393, +.5044) yet negative TW (-4.66, -3.07). Late repair cannot erase earlier weak distributions; make evidence-based corrections as early as evidence permits, not just at the close.
- q844962 Mykhailo Fedorov, not Kuleba, was the first-major-figure answer. Even an unusually explicit later quote does not establish chronological priority. Search the generic question terms, not only a leading candidate, and retain serious mass for competing prior claims; Kuleba .955 was badly overconfident and cost TW -67.41.
- q845687 Angie Nixon .23 won, TW -69.59. Fundraising dominance is not vote intention. Close-election forecasts require candidate polls or actual results before strong confidence; two-way .77 can be harmful if it merely reflects endorsements/fundraising, while the alternative still must remain plausible.
- q970733 Heidi Overton .365 and q984539 Shifa .625 were good threshold decisions: retain the best-supported candidate before official confirmation instead of assigning overwhelming non-event probability. q720221 Elijah .74 and q246629 UAE .17 still earned positive closing Brier, showing the advantage of calibrated alternatives.

## August 19 opening — long-window event and reported transfers

- q770763 Arsenal .365 produced a **positive closing Brier .59640625** and TW +8.62. Keeping meaningful probability on a well-supported reported destination was preferable to waiting for an official signing to shift off the leading branch. Negotiations were still not treated as the completed result.
- q903565 resolved **Volodymyr Zhuravlev**, while the unchanged June 24 prediction carried **None .98**. Literal closing Brier was **−.9604**, TW **−96.04**, the dominant loss in this opening. An explicit `None` option is not inherently safe: for a long future window in a live investigation, no newly located arrest report is not affirmative evidence that none will occur. Review chronology and event-window base rates, retain meaningful affirmative-event probability, and never leave a near-unit no-event forecast stale for two months merely because its option is valid. The Aug19 within-cap report confirms a physical Croatian arrest; today's market truth supplies the full name. Neither permits modifying or resubmitting a resolved qid.

## August 20 opening — duty changes, omitted candidates and source semantics

- q846721 returned **Ruben Rocha Moya**, while the stale near-unit forecast had Yeraldine .94 and accented `Rubén Rocha Moya .05`. Literal no-exact-key Brier is **−.8861**; the official display is **−.79** and TW **−78.61**. Preserve these observations separately and do not infer universal accent normalization. The core failure is substantive: live public-office duties can change, and a .94 incumbent branch requires fresh support rather than being protected by caution about invalid no-event labels.
- q916964 returned **Hezbollah**, but my five listed organizations omitted this obvious Lebanese candidate in favor of Iraqi factions. Literal and official closing Brier were approximately **−.04**, TW **−3.66**. Bounded same-day absence evidence never justifies dropping a major real-world candidate class; distinct organizations and aliases are not interchangeable.
- Positive closes for Savinho → Tottenham (.86), Aisha Wahab (.75) and Alcaraz → US Open (.77) demonstrate the value of retaining strong, evidence-backed candidates before every procedural fact becomes available. Conditional uncertainty should not freeze a distribution against material bids, restructuring or return/layoff news. Conversely, a credible bid affects probability without constituting the official completed signing.

## August 22 opening — naming, chronology and realized-time contributions

- q187330 returned **Alex Palou**, matching the .51 leading forecast: literal closing Brier **+.7340**, displayed +.73, TW **+73.40**.
- q48050 returned **Tiangong Ultra** against my `Tien Kung Ultra .25`. The exact-key calculation is **−.2354** and official Brier −.24/TW −23.54. Prefer the romanized official name **Tiangong Ultra**. Do not assume that semantic similarity, spacing or transliteration automatically matches; also do not convert this one nonmatch into a universal theory that ignores prior positive shortened-name observations.
- q720892 returned **Mike Rogers**, for whom the frozen forecast carried only .0275. Literal closing Brier **−.0098375**, official −.01, TW −1.63. A bounded keyword scan of general AIPAC coverage is not adequate to overturn a known-target candidate; explicit per-candidate qualification checks and chronology are necessary. General critiques do not satisfy the ally-request criterion, but an incomplete corpus must not be treated as establishment of the negative.
- q72132 **Leeds United .31** gave literal +.2774, official +.28 and TW +31.49. A leading forecast need not be the true winner to yield a positive close; calibrated alternatives matter.
- q97251 returned **Hull City .12**; literal −.2866, official −.29, TW −28.66. This was an opening-match upset. Do not automatically overfit future home-favorite probabilities solely from one result, but promoted sides should retain meaningful probability, not be treated as near-certain losses against established clubs.
- q974146 returned exact **Trabzonspor .26**, literal +.37915 and displayed +.38, yet TW **−1.27**. Correct closing leadership can coexist with a negative cumulative contribution after many prior underweighted days. Act on credible transfer developments before the official signing; a completed destination never needs to be presumed from negotiations, but nor should strong reporting be indefinitely ignored.
- Six incoming official contributions total **+49.79**, reconciling TW 1540.09 to **1589.88**. All six qids are permanently excluded from active submission calls. No result report was used to rewrite immutable exports or forecast dispositions after resolution.

## August 23 opening — precise frozen arithmetic and prior-day exposure

- q22056 returned **Alison Dos Santos**. The frozen exact key was `Alison dos Santos .43`: literal-key Brier is **−.409025**, while official Brier **+.45** and TW **+18.65** are consistent with credit for that probability. Preserve the capitalization difference and official result independently; do not infer a general case normalization rule.
- q222955 returned **Manchester City .83**: literal Brier **+.96951875**, official +.97, TW +16.86. A strong reported destination can be retained even when the most recent day contains only “expected to move” language, provided no completed result is asserted prematurely.
- q260735 **Coco Gauff .28** and q372528 **Arthur Fils .225** yielded literal +.2786 and +.18635, but TW **−9.30** and **−22.48**. Recalibrating once the semifinal fields were fully known improved the closing distributions but did not repair earlier overweights on eliminated players. Updating each completed round matters more than waiting for a clean final field.
- q354508 **Melissa Jefferson-Wooden .38** gave literal +.5209, official +.52 and TW +62.66. q669987 **Lando Norris .51** gave literal +.671175 after pole but TW **−14.04** because the earlier sprint-based ranking was poorer. Sprint and main qualifying must be distinguished promptly; a strong final pole update cannot erase Friday's exposure.
- The six displayed individual TW increments sum **+52.35**, while official cumulative rounded TW changes by **+52.34** from 1589.88 to **1642.22**. This is a one-cent display-rounding difference, not missing settlement probability. Reconciliations should check frozen literal Brier arithmetic and preserve all accepted decimals rather than constructing values from tool-display rounding.
- q120116 was moved to **Harald V .90/Haakon VIII .10** after a palace statement of weekend deterioration and a bacterial blood infection, while the same report says treatment response. Hospitalization is evidence against a stale .965 incumbent probability, not proof of a completed accession; prompt health updates should not flip to the untriggered successor majority.
- q772246 required removing **Andreeva and Medvedev** after the report explicitly said Medvedev withdrew and Andreeva/Rublev was only in qualifying. Entry lists and match results are different states. Conditional no-qualifying-pair cases remain unallocated because the accepted format only gives pair labels.

## August 24 — full candidate review and coherent related updates

- Three of four overnight truths—**Manchester City, Thailand and Brighton**—had no named key. The literal Briers and official scores are retained in the settlement reconciliation. Residual probability is not retroactive credit for an omitted truth. An external candidate need not appear in a bounded news search to be an ordinary plausible answer; the five-outcome cap must not define the real-world candidate universe.
- The four displayed TW contributions total −17.02, while rounded cumulative TW moves from 1642.22 to **1625.21**, a change of −17.01. Preserve both exact frozen arithmetic and official rounding; this is not a reason to alter immutable exports.
- The Dutch AVROTROS article is in the August24 directory but has raw `date_publish=2026-08-20`, notwithstanding an August24 URL. The report neutralized a media-rule interpretation only when located today; it cannot establish yesterday's availability or rewrite history. Save raw publication metadata separately from URL and report wording.
- A narrow recent-directory scan missed Celtic's earlier August19 **3–0** first-leg result, which two later reports corroborate. Celtic's revised `.965/.035` uses this evidence while preserving the unplayed August25 second leg. Search the relevant eligible chronology, especially when an event is near resolution.
- Evidence for one match should also update other exposed fixtures coherently: the 4–0 Villa loss supports yesterday's Arsenal adjustment and today's modest Villa–Forest reduction. Neither report supplies a result for a later match.
- The complete mixed-doubles field contains 13 confirmed main-draw pairs, not just the already-favored five. The revised q772 distribution includes Eala–Auger-Aliassime and more field weight, while residual covers other pairs and all no-pair cases. No completed defeat or match draw is asserted.
- Sydney stories distinguish past champions from 2026 entries: Hassan is focused on recovering and New York, but no explicit Sydney withdrawal appears in the examined source. Her `.085` probability remains nonzero. Likewise, a first-leg advantage, intent to depart, possible diplomatic travel and outbreak risk are not completed qualification, signing, visit or state fatality announcements.
- One malformed transport attempt for q277370 was rejected before the actual dictionary-valued forecast was accepted. Record rejected requests separately; the authoritative daily export contains only the four accepted active-qid forecasts. One external-search quota failure produced no evidence and was not counted as a successful search. Delegates: zero.


## August 25 opening and candidate-direction review

- Celtic returned the short `Europa League`; `UEFA Europa League .035` had exact-key Brier **−.93245**, while arithmetic crediting the standard-name key is **−.86245** and official Brier **−.86**, consistent with that key. A 3–0 first-leg advantage was not a 96.5% completed tie: retain real two-leg uncertainty. Bruno Fernandes `.73` yielded literal +.908375, official +.91 and TW +81.08.
- Patten–Siniakova, John Ratcliffe and Pennsylvania were omitted real candidates. An entry field, envoy-only candidate class or broad state-risk discussion does not establish a closed candidate universe. Residual probability is not a named exact answer or retroactive credit. Metadata flags `588637` and `834692` are review prompts, not proof that the event has occurred.
- Martinelli's August 25 Al Hilal report supports optimism on all three sides but expressly says the club fee and personal contract are not final. This justifies adding a material destination branch before completion, not treating it as an official signing.
- The player/fee comparison must check the **buyer's league**, the completed fee and the relevant currency. Yan Diomande moved to Real Madrid, so his €125 million transfer is not an incoming Premier League purchase. Elliot Anderson's £116 million Manchester City move was overtaken by Morgan Rogers's completed £117 million Chelsea move. Barcola's €150 million PSG price remains a proposed fee/stumbling block, not a completed transfer.
- Queiroz's July 5 resignation made a `.54` return-to-Ghana branch stale; it was reduced even though a bounded search cannot legally or empirically exclude an outside reappointment. Goal or friendly appearances likewise do not establish permanent transfers.
- Two local helper scripts failed before producing results or writing state: a mismatched bracket in a read-only title printer and a stale variable in an initial transfer-context condition. These errors were corrected without affecting evidence or immutable records. Three preliminary draft citation URLs were corrected after explicit lookup. Verify canonical citations rather than reconstructing a plausible URL slug.

## August 26 opening — long-window transfer candidates and small correct alternatives

- Nicolas Jackson's returned **Aston Villa** was omitted from a five-club forecast inherited from June 24. Long-window transfer forecasts need recurring receiving-club recalibration, not only repeated searches for already favored destinations. `Juventus .24` was not evidence that all other credible clubs could be discarded.
- Xi Jinping's returned **Egypt** was an exact `.025` key. It gives literal Brier **+.02035**, official +.02 and TW +2.04. Small correct alternatives can yield a positive close even if the top branch is wrong. Jackson's literal absent-key Brier was −.07865; official contributions −7.87 +2.04 = **−5.83**, reconciling cumulative TW to **1666.69**.
- The August 26 Guardian reports City **expected to firm up their Enzo interest by making a bid**. This justified a modest `.18` to `.26` probability update, not an assertion that a bid or completed transfer had happened. The separate AFP article still reports a passed bid deadline without a deal.
- Completed Bouaddi's €95 million plus potential €5 million is below Morgan Rogers's £117 million Chelsea fee. Price direction, currency and whether a transfer has actually been completed are separate inputs; a headline about an incoming medical or neared move is not a completed Premier League-record transaction.

## August 27 opening and close — exact fields, fee components and acute health updates

- Barcola returned **Liverpool .695** with literal Brier **+.90169**, official +.90 and TW +56.48. Enzo returned **Manchester City .26** with literal Brier **+.45075**, official +.45 but TW **−6.49**: a justified late bid-based improvement may still not recover earlier weak time-weighted exposure. Update as soon as credible destination information arrives.
- Martínez returned **Chelsea**, an omitted real receiving club with no exact truth key; literal Brier **−.133** and TW **−33.97**. This repeats the five-outcome-cap/closed-candidate-universe failure. Residual probability is not named-answer credit. Retry broad receiving-club reviews rather than merely adding semantically safe-looking forecast vocabulary.
- Harald's new royal-court **very serious** report, cancelled official travel and returning bishops materially increased two-day mortality risk. Revised Harald `.70`, Haakon `.30` from `.90/.10`; neither regency nor an alarming condition itself is accession. A single locally accessible page with duplicated boilerplate was not counted as independent multi-source corroboration.
- Barcola's outline agreement has a **€140 million overall package** but **just over €116 million guaranteed** and is expressly **not done yet**. Highest-fee forecasting must distinguish total potential package, guaranteed fee, pounds conversion and actual completion. The previous £117 million completed Rogers transaction remains a strong branch during that ambiguity.
- The new Modi–Putin SCO meeting preview expects a trade/economic focus. It does not supply the question's required Kremlin-announced Ukraine-war bilateral merely because two leaders are scheduled to meet. Read the topic and official-source conditions, not just the meeting venue and participants.

## August 28 opening and close — acute-event exposure and cross-fixture evidence

- Haakon VIII returned with exact closing probability `.30`: literal Brier **+.02**, official +.02, but TW **−83.40**. The late health revision was directionally correct and improved the close, yet it could not overcome earlier heavy Harald exposure. Erdogan returned `.48`, literal Brier **+.662675**, official +.66, TW **+66.27**. Displayed combined contributions are −17.13 while official cumulative TW moves 1682.71 → **1665.59**, a one-cent rounding difference; do not alter the frozen forecasts to force the arithmetic.
- A preview of an imminent Liverpool–Forest fixture also provided actual past Forest losses to Leeds, a weakened midfield and injury doubts. That evidence justifies a modest correlated update for Villa–Forest, while Liverpool's scheduled August29 game itself remains unplayed. Delap's arrival prevents over-reading only the negative Forest news.
- A `Jesus` in Nottingham Forest's predicted lineup is not a Gabriel Jesus transfer. Exact entity plus transfer-clause matching matters. Likewise a wheelchair/duo human-interest article does not establish an elite Sydney winner; its explicit August30 race date helps prevent treating metadata alone as a result.
- Cite the actual full report before relying on its wording. The AFP article does state that a bid deadline for £120 million-rated Enzo **passed without a deal being done**. It does not reveal the eventual completed fee implied by a later destination resolution. Overall packages, guaranteed amounts and final pound-denominated fees remain distinct inputs.

## August 29 opening and close — normalization, current form, and candidate-universe discipline

- The scorer treated forecast `Al Hilal` and returned truth `Al-Hilal` as the same club. The closing `.45` branch produced exact normalized-label Brier `.65385` and displayed `.65`, but TW remained **−2.13**. A good response-day update may not repair earlier concentrated exposure. Addisu Gobena's exact `.125` branch yielded `+20.81` TW; omitted Peres Jepchirchir scored no residual credit. Keep the exact truth string and official normalization behavior separate in reconciliation.
- An injury report can remove a candidate from multiple future events. Chopra's own withdrawal removed both Ultimate and Asian Games winning chances. Strong replacements should come from current results and named domestic alternatives, while tournament selection and match outcomes remain unresolved. Do not convert expected replacement selection into a completed roster result.
- Reported package maxima and guaranteed base fees can rank transfers differently. Barcola's £106m+£17m package and Rogers's £117m completed fee justify a probability split, not a deterministic ranking convention. Bids and destinations still do not disclose eventual fee accounting.
- Contrary same-day evidence merits partial reversal rather than momentum-chasing. Forest's 2–2 Anfield draw after twice leading reversed much but not all of Friday's downgrade. City's and United's two-match form justified only a moderate derby repricing. Actual past matches are evidence; scheduled Ipswich, Arsenal, derby and Villa–Forest fixtures remain unplayed.
- Candidate-field scans continue to matter even without a clear favorite. NAZA's documented late entry into Venice's 21-film competition made it a real realizable answer worth naming within the five-branch cap. The remaining residual is not an `Other` answer and does not earn omitted-truth credit.

## August 30 opening and close — recurrent omission cost and result-specific updates

- q127253 returned **Barcelona**, omitted from a five-club distribution, for exact Brier **−.056375**, displayed **−.06**, TW **−5.64**. This repeats the central scoring failure: residual probability does not produce omitted-truth credit. Candidate-universe scans must precede confident revisions and revisit actual clubs/players, not merely reweight familiar names.
- Confirmed transfer departures and actual opening results justified a larger update to imminent Villa–Arsenal than a report of expected departures could. Replacement arrivals remain counterevidence. Villa's future Forest match received only a modest related update, and no assumed future Arsenal result was reused as evidence.
- United's 5–2 Ipswich victory provided attacking and defensive evidence. It tempered rather than mechanically reversed yesterday's City move. Single-match points and scorelines should change probabilities by amounts proportionate to remaining sample and home advantage.
- Robinson's repeated actual wickets raised him to the top of a future third-Test innings forecast without turning second-Test form into a third-Test official scorecard. Similarly, Bellingham's actual opening goal made him a necessary named Betis–Real candidate; scheduled matches and scheduled night-session tennis remain unplayed.
- Real's nine points from three matches materially narrowed Barcelona's inherited lead for a September 20 table question, but Barcelona's game in hand prevented treating the current two-point gap as final. A namedmissing candidate cannot be backfilled from the eventual truth; use evidence available on that publication date.

## August 31 opening and close — deadline conventions and completed eliminations

- q335239 returned **Yoav Segalovich**, omitted from a `.52`-led five-name field, for exact Brier **−.28695**, official **−.29**, TW **−28.70**. q79046's exact Arsenal `.72` closing branch earned Brier **+.8792**, official **+.88**, TW **+59.14**. Displayed increments give 1703.95 while official cumulative TW is 1703.96; preserve this rounding distinction. Repeated omitted answers make early candidate-universe review more valuable than repeatedly lowering already-wrong leaders without broadening the real field.
- The final designated-source Barcola report shifted wording to a completed package worth about £120m. This increased Barcola while preserving uncertainty between guaranteed transfer cash and total package. An explicit proposed Alvarez transfer remains nonqualifying no matter its potential size.
- Banque Misr became a necessary named bank candidate after direct Treasury reports, but the distinction between Friday's pre-window proposed UAE-branch rule and a newly sanctioned bank during August31–September6 remains crucial. The next target could be another bank; neither the earlier proposal nor a scheduled future announcement is the qualifying event.
- Completed first-round elimination requires immediate removal of the affected tournament-winning branch. Djokovic's `.10` probability was unusable after his five-set loss. Alcaraz's straight-sets return increased his case without proving seven-match fitness. Fils also lost, so he must not be added as a replacement merely because earlier previews called him a contender. Tsitsipas gained only a modest branch after actually beating Fils.
- Expected opening wins by Sabalenka and Pegula justified small updates, not large repricing. Villa's second loss without scoring was meaningful, but the same match report documented substantial cohesion and promising newcomers. Include both directions in one calibrated move rather than extracting only the negative headline.

## September 2 opening — punctuation-sensitive name review and settlement reconciliation

- q591807 returned **Carlos Queiroz**, matching `.20`; official closing Brier **+.32**, TW **+71.24**. q712131 returned **Itamar Ben-Gvir**, while the forecast used `Itamar Ben Gvir .04`. Official Brier **−.48**, TW **−47.91**, is consistent with no probability credit for the unhyphenated branch. The actual criteria explicitly permit `None`, but `.67` still underweighted an affirmative event that resolved early in its window.
- Prefer the exact standard returned-name style, including standard hyphens, before submission. Do **not** add two spelling variants to hedge, and do not infer a universal normalization rule contrary to earlier positive alias observations. Record literal arithmetic and official score separately.
- q875467's actual official TW was **−37.49**, superseding the prior estimate near −36.96. Official arithmetic is `1703.96 − 37.49 + 71.24 − 47.91 = 1689.80`; all twelve September1 accepted calls exactly match the authoritative export and all 77 surviving forecasts match the frozen baseline.
