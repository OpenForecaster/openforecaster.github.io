# July 21 event-criteria desk

Evidence cutoff: **2026-07-21 inclusive**. Exact owned scope: **q149811, q683823, q339902, q415011, q126882**. All five `market.csv` rows were read in full and rechecked immediately before submission: all were active (`is_resolved=False`) with blank ground truth. No other qid was submitted. Used **12 date-capped news searches** returning 41 chunks, plus local July 20–21 articles and prior local evidence notes; no native web and no `next_day`.

Initialized `/agent/workspace/memory/accepted-2026-07-21-near.json` as `{}` before research. It now contains exactly the two successful writes below. No market or prediction file was manually edited.

## Prediction lineage and literal gates

All 26 pre-existing daily prediction archives were examined chronologically before research; latest-wins starting points were:

| qid | Prediction lineage | Latest pre-review distribution | Exact gate rechecked |
|---|---|---|---|
| q149811 | Jun 24, Jul 8, Jul 13, Jul 15 | Portugal .86 / France .04 / Greece .025 / Spain .015 / Turkey .005; sum .945 | A **national-government national emergency because of wildfires**, July 1–25, in an official announcement or reliable reporting by July 25; regional/local declarations alone do not qualify. The nominal CSV resolution date July 23 does not erase the July 25 criteria language. |
| q683823 | Jun 24 | Slovenia .48 / Bulgaria .20 / Hungary .18 / Romania .08 / Netherlands .06; sum 1 | Government announcement July 1–August 2 of a **complete shutdown of the sole operating nuclear plant specifically because drought reduced river cooling water**. Announcement suffices; output reduction alone does not. |
| q339902 | Jun 24 | Iraq .40 / Yemen .30 / Syria .13 / Lebanon .09 / None .08; sum 1 | Physical U.S. participation in unilateral or joint strikes on Iran-aligned armed groups in a country **outside Iran**, July 22–29 inclusive. Contemporaneous Al Jazeera reporting is the source of truth, supported where available by official military statements. Threats/proposals/diplomacy are insufficient; **None** is an explicitly allowed outcome. |
| q415011 | Jun 24, Jul 8 | Carlos Espá .36 / Hugo de Zela Martínez .16 / Carlos Octavio Saco-Vértiz Tudela .15 / Carlos José Pareja Ríos .075 / Néstor Popolizio .055; sum .80 | Person **officially appointed foreign minister in the incoming administration's first cabinet**, announced by July 31; speculation does not resolve. Candidate probabilities can nevertheless move before the formal appointment when substantive evidence changes. |
| q126882 | Jun 24 | aerial bombs .58 / rockets .30 / artillery shells .05 / mortar bombs .04 / barrel bombs .03; sum 1 | Munition type actually destroyed in Syria's **first OPCW-verified chemical-munitions destruction operation since 2014**, as reported to the UNSC by September 3. Discovery, a plan, preparations, or historical sarin bombs alone do not supply the completed operation/report. |

## Accepted material update — q683823

### Accepted payload

```json
{"question_id":"683823","outcomes":{"Slovenia":0.52,"Bulgaria":0.25,"Hungary":0.11,"Romania":0.06,"Netherlands":0.06}}
```

Sum **1.0**, five real listed outcomes, all finite and nonnegative. API receipt: `Prediction recorded for question 683823` with that exact map.

### Evidence and reasoning

- **July 20, Paks plant operator:** Communications director Dr. Antal Kovács said the record-low Danube was an operational rather than safety issue, had not threatened production, and that the plant could continue operating even if the water level were two metres below Friday's level. Only small heat-efficiency effects were described. This is direct plant-operator evidence against treating the low river level as an imminent government plan for a complete plant shutdown: https://www.teol.hu/helyi-kozelet/2026/07/duna-paksi-atomeromu-vizallas .
- **July 21, independent expert discussion:** Attila Aszódi described difficult conditions and said pumps/turbines would be taken down progressively; a single turbine shutdown was close under his account but a complete plant shutdown required a further 25–30 cm fall beyond that stage. This remains a conditional technical description, not a shutdown announcement, and is less probative than the operator's direct assurance: https://www.atv.hu/belfold/20260721/paks-atomeromu-duna-vizszint/ .
- **July 21, Cernavodă:** Both reactors were operating at nominal power. Irrigation restrictions and controlled Olt/Argeș reservoir releases were explicitly intended to preserve minimum cooling/electricity-generation flows. These are mitigation measures, not plans to close Romania's sole nuclear plant: https://www.libertatea.ro/stiri/dunarea-cel-mai-mic-debit-30-ani-restrictii-irigatii-centrala-cernavoda-5823515 .
- The July 21 Netherlands drought Level 2 national water shortage contained no qualifying Borssele full-shutdown plan: https://www.cnn.com/2026/07/21/climate/netherlands-drought-water-crisis-europe-heat .

The fresh operator assurance materially reduced Hungary **.18 → .11** and normal output at Cernavodă modestly reduced Romania **.08 → .06**. The reallocated mass went to the standing Slovenia/Bulgaria alternatives (.48 → .52 and .20 → .25); the drought reporting itself was **not** counted as a qualifying shutdown announcement.

## Accepted material update — q339902

### Accepted payload

```json
{"question_id":"339902","outcomes":{"Iraq":0.36,"Yemen":0.37,"Syria":0.10,"Lebanon":0.05,"None":0.12}}
```

Sum **1.0**, five real outcomes including the explicitly typed `None`, all finite and nonnegative. API receipt: `Prediction recorded for question 339902` with that exact map.

### Evidence and reasoning

- **July 20, Houthi escalation:** The Iran-aligned Houthis announced an immediate maritime embargo/blockade against Saudi Arabia. Reuters reporting also said the Saudi-led coalition vowed a forceful response and began ship-protection measures. This is a material new escalation path into the July 22–29 window, but neither the Houthi announcement nor a Saudi/coalition response is itself a U.S. strike: https://www.al-monitor.com/originals/2026/07/houthis-announce-saudi-naval-blockade-threatening-new-front-us-iran-war and https://apnews.com/article/yemen-saudi-arabia-maritime-embargo-fd7c4a3911f7eee18251483fc8af768c .
- **July 20 local Al Jazeera article:** The blockade was effective immediately in the Houthis' announcement, but implementation and any return to shipping attacks were uncertain. Their confrontation was with Saudi Arabia/the Saudi-led coalition, not yet a reported U.S. physical strike: https://www.aljazeera.com/news/2026/7/20/yemens-houthis-declare-naval-blockade-of-saudi-arabia-what-to-know .
- **July 21 Al Jazeera follow-up:** Saudi Arabia promised necessary measures to protect its ships, while how the Houthis would enforce the blockade remained unclear. This confirms escalation risk without converting Saudi defensive measures into U.S. participation: https://www.aljazeera.com/news/2026/7/21/saudi-condemns-houthi-blockade-how-will-the-rest-of-the-world-be-impacted .
- **July 21 Trump statement:** Trump said the U.S. would “take care of things” **if** the Houthis impose a blockade, explicitly adding that so far it had not happened. This strengthens conditional Yemen risk but remains a threat rather than a qualifying operation: https://thehill.com/homenews/administration/5980851-trump-red-sea-houthi-blockade/ .
- **Counterweights:** Reporting continued to identify the latest U.S. targets as military sites **inside Iran**, which do not qualify, and described a mediator proposal for a ten-day ceasefire: https://www.cnbc.com/2026/07/21/us-iran-war-trump-hormuz-houthis.html . Iraqi militia threats and Iraqi disarmament contacts likewise did not show a new U.S. strike; Lebanese withdrawal/disarmament implementation remained a competing de-escalation path: https://www.criticalthreats.org/analysis/iran-update-evening-special-report-july-20-2026-6a5eb8a651505 . The U.S. death in Iraq occurred during controlled detonation of a downed Iranian drone, not a reported Iran-aligned-group attack in Iraq.

The blockade and conditional U.S. warning materially raised Yemen **.30 → .37**, narrowly above Iraq **.40 → .36** rather than crowding out its established militia-strike base. Syria and Lebanon were reduced to .10 and .05. `None` increased **.08 → .12** because blockade implementation remained uncertain, current U.S. attacks were inside Iran, and ceasefire diplomacy was active. No current strike was counted and no out-of-window event was substituted.

## No-submit retain — q149811

Retained exactly:

```json
{"Portugal":0.86,"France":0.04,"Greece":0.025,"Spain":0.015,"Turkey":0.005}
```

Sum **.945**, residual **.055**.

- The July 20–21 Portugal-specific declaration search returned no article; it supplied no new national declaration or stronger authoritative qualification judgment, not proof that the prior event did not happen.
- **July 21 Greece:** National civil-protection services went on alert and selected regions entered Red Code for July 22. This is readiness/mobilization for forecast fire risk, not a newly reported declaration of a nationwide wildfire emergency by the national government: https://www.in.gr/2026/07/21/greece/synagermos-stin-politiki-prostasia-logo-akraiou-kindynou-pyrkagias-poies-perioxes-mpainoun-se-katastasi-red-code/ .
- **July 21 Spain:** EFE and COPE described severe fires, regional level elevations, evacuations and UME involvement, but not a new nationwide emergency declaration: https://efe.com/espana/2026-07-21/evolucion-diferentes-incendiosespana/ and https://www.cope.es/actualidad/espana/noticias/mapa-real-incendios-forestales-afectan-espana-comunidad-provincia-20260721_3408516.html .
- **July 20 France:** Firefighting near Vidauban and Fontainebleau did not establish a national declaration: https://www.dw.com/en/forest-fires-are-keeping-europe-on-edge/g-78038595 .
- The standing Portugal rationale was not reinvented: the July 2 national government declared `situação de alerta` throughout mainland Portugal for July 3–6 because of rural-fire risk and invoked the Civil Protection legal framework: https://portugal.gov.pt/gc25/comunicacao/comunicados/governo-declara-situacao-de-alerta-em-todo-o-territorio-continental- . July 2 Xinhua quoted the interior minister explaining that such an alert triggers emergency legislation and described exceptional emergency measures: https://english.news.cn/europe/20260702/606f941e07264856a29aca008bf72d1c/c.html . This supports retaining .86 rather than demanding the separate constitutional `estado de emergência`.

No meaningful fresh probability shift was established, so mere elapsed time near the nominal gate did not trigger a resubmission.

## No-submit retain — q415011

Retained exactly:

```json
{"Carlos Espá":0.36,"Hugo de Zela Martínez":0.16,"Carlos Octavio Saco-Vértiz Tudela":0.15,"Carlos José Pareja Ríos":0.075,"Néstor Popolizio":0.055}
```

Sum **.80**, residual **.20** for the wider possible field.

- **July 20 La República:** Espá remained among the `voceados` for foreign minister; his press team did not answer and Espá himself declined to confirm or deny the speculation. The reported corroborating facts—his meeting with Fujimori and Carla Mares on the transition team—were already part of the July 8 revision rationale, so repetition did not justify another independent probability increase: https://larepublica.pe/politica/2026/07/20/luis-galarreta-rafael-belaunde-y-elmer-cuba-entre-los-voceados-para-ser-parte-del-nuevo-gabinete-fujimorista-hnews-1469136 .
- **July 19 El Comercio:** The columnist called Espá a very probable chancellor and referred to potential ministers as already designated while also acknowledging possible last-minute changes. This is not an official cabinet announcement and does not convert the shortlist into an appointment: https://elcomercio.pe/politica/el-club-de-los-veintitantos-una-cronica-de-fernando-vivas-sobre-el-gabinete-que-perfila-keiko-fujimori-tlcnota-noticia/ .
- **July 20 inauguration logistics:** Current foreign minister Carlos Pareja presented the July 27–29 official schedule to Fujimori. That confirms the July 28 transition timetable, not Pareja's appointment to the incoming cabinet or Espá's formal selection: https://larepublica.pe/politica/2026/07/20/cancilleria-confirma-a-milei-kast-noboa-y-felipe-vi-entre-los-invitados-a-la-juramentacion-de-keiko-fujimori-hnews-511600 .

The first cabinet was still prospective and no official foreign-minister appointment was observed. The updated reporting did not add enough beyond the July 8 Espá/transition evidence to merit a write.

## No-submit retain — q126882

Retained exactly:

```json
{"aerial bombs":0.58,"rockets":0.30,"artillery shells":0.05,"mortar bombs":0.04,"barrel bombs":0.03}
```

Sum **1.0**.

- **July 9 OPCW primary statement:** The Executive Council approved a detailed verification plan for Category 3 destruction at Al Qutayfah and facility agreements for Al Qutayfah/Homs. It described **preparations for destruction activities** and a framework for the next phase, not an already completed verified destruction operation or a munition-type report to the UNSC: https://www.opcw.org/media-centre/news/2026/07/executive-council-reinstates-rights-and-privileges-syria-under-chemical .
- **July 9 AP:** Previously undeclared chemical bombs and rockets had been found and Syria was willing to destroy stockpiles. Discovery and willingness still do not identify what was destroyed in the first qualifying operation: https://apnews.com/article/syria-chemical-weapons-opcw-ae5758b9dca006ff8a15acb78d23f358 .
- **July 21 UN meetings index:** The Security Council Syria meeting listing supplied no substantive confirmation of a completed first operation or munition type: https://press.un.org/en/blog/sc16418 .

Searches through July 21 found the approved plan and preparations but no qualifying completed operation/report. No event was inferred from the plan, and the historical discovery of bombs/rockets did not by itself justify changing the munition distribution.

## Search ledger

| # | Topic / query focus | Inclusive date cap | Returned chunks |
|---|---|---|---:|
| 1 | Portugal plus France/Greece/Spain/Turkey national wildfire emergency | Jul 19–21 | 5 |
| 2 | Krško/Kozloduy/Paks/Cernavodă/Borssele complete drought-shutdown plans | Jul 19–21 | 3 |
| 3 | U.S. strikes on Iran-aligned groups in Iraq/Yemen/Syria/Lebanon | Jul 19–21 | 10 |
| 4 | Peru first cabinet/foreign minister Carlos Espá official appointment | Jul 19–21 | 2 |
| 5 | OPCW Syria first verified destruction/munition/UNSC | Jul 19–21 | 1 |
| 6 | Portuguese native-language national emergency/calamity/contingency declaration | Jul 20–21 | 0 |
| 7 | Paks complete-shutdown official/operator plans | Jul 20–21 | 1 |
| 8 | Pentagon retaliation/joint U.S. strikes and Houthi blockade | Jul 20–21 | 9 |
| 9 | Official Fujimori chancellor appointment across current candidate names | Jul 20–21 | 1 |
| 10 | OPCW-domain Syria destruction operations | Jul 1–21 | 1 |
| 11 | Hungarian native-language complete Paks shutdown/drought plans | Jul 20–21 | 2 |
| 12 | Al Qutayfah destruction start/completion and July 21 UNSC reporting | Jul 9–21 | 6 |

Local `/agent/workspace/articles/2026/07/20/articles.jsonl` and `/agent/workspace/articles/2026/07/21/articles.jsonl` were also checked, including the Al Jazeera blockade explainer and Saudi-response material. No post-July-21 evidence was used.

## Exact accepted manifest and archive reconciliation

`/agent/workspace/memory/accepted-2026-07-21-near.json` contains exactly:

```json
{
  "339902": {"Iraq":0.36,"Yemen":0.37,"Syria":0.10,"Lebanon":0.05,"None":0.12},
  "683823": {"Slovenia":0.52,"Bulgaria":0.25,"Hungary":0.11,"Romania":0.06,"Netherlands":0.06}
}
```

After both API receipts, the actual `/agent/workspace/predictions/2026-07-21.json` was read programmatically. For **each of q339902 and q683823 separately**: exactly **one** archive row was present; its outcome map exactly matched the accepted payload and manifest; all values were finite/nonnegative; there were five outcomes; sum was **1.0**. q149811, q415011, and q126882 were not submitted today. No other agent's rows are claimed as this desk's writes.
