# July 20 focused evidence desk

Evidence cutoff: **2026-07-20 inclusive**. Owned only **q249565** and **q442417**. Read both full current rows in `market.csv` and reviewed all prediction archives chronologically before writing. Latest-wins starting points were q249565 July 19: Drapatyi .30 / Biletskyi .24 / Budanov .18 / Hnatov .06 / Zaluzhnyi .02 (sum .80, residual .20), and q442417 June 24: Guangdong .38 / Hainan .22 / Fujian .18 / Zhejiang .08 / Guangxi .05 (sum .91, residual .09). Used **10 date-capped MCP news searches** plus local articles; no native web or `next_day`; no market/prediction file was manually edited.

## q249565 — accepted material update

**Result: one successful API write.** Payload:

```json
{"question_id":"249565","outcomes":{"Mykhailo Drapatyi":0.50,"Andrii Biletskyi":0.18,"Oleh Apostol":0.06,"Volodymyr Horbatiuk":0.035,"Ihor Obolenskyi":0.025}}
```

Sum **.80**, residual **.20** for the wider reported field, including prior named candidates no longer separately listed under the five-outcome cap. API receipt: `Prediction recorded for question 249565` with that exact map.

- Exact gate rechecked: a **formal permanent presidential appointment** of the successor; temporary/acting roles do not count. Both questions remained active and unresolved immediately before submission.
- July 20 Bloomberg-sourced reporting identifies **Drapatyi as the leading contender**, says one source expects him to be chosen, and Ukrainska Pravda's sources were reported as mostly betting on him. But another source expressly said there was **no final decision**, and the shortlist contained **11 candidates**. This supports a substantial rise, not a resolved/near-certain outcome: https://meduza.io/en/news/2026/07/21/zelensky-reviews-11-candidates-to-replace-ukraine-s-commander-in-chief-oleksandr-syrsky-bloomberg-reports (published July 20, 9:15 pm) and https://nv.ua/ukr/ukraine/events/zvilnennya-sirskogo-drapatiy-ye-golovnim-pretendentom-na-posadu-golovkoma-50625889.html .
- LIGA.net's presidential-office/government sources and follow-up reporting support **Biletskyi, Apostol and Obolenskyi** as actual candidates; Bloomberg also lists **Horbatiuk**. These newly explicit candidates replace less-supported prior named shares rather than being treated as appointed: https://news.liga.net/ua/politics/news/zelenskyy-hotuie-vidstavku-syrskoho-dzherela-nazvaly-kandydativ-na-posadu-holovkoma-zsu and https://english.nv.ua/nation/zelenskyy-weighs-syrskyi-dismissal-as-11-possible-successors-emerge-50625797.html .
- This was **not** an appointment observation. The General Staff formally denied that Syrskii and Hnatov had been removed and said both continued in their posts; it emphasized that removal requires a presidential decree. A presidential adviser also said not to expect appointments that evening. Consultations/interviews and rumors were therefore not counted as a permanent appointment: https://english.nv.ua/nation/syrskyi-remains-commander-in-chief-of-the-armed-forces-of-ukraine-general-staff-responds-to-rumors-50625847.html and https://thepage.ua/ua/news/op-lytvyn-syrskyy-pryznachennya-ne-sohodni-protesty-deadlayn-24-lypnya .

## q442417 — no-submit retain

Retained without an API call:

```json
{"Guangdong":0.38,"Hainan":0.22,"Fujian":0.18,"Zhejiang":0.08,"Guangxi":0.05}
```

Sum **.91**, residual **.09**.

- Exact gate rechecked: the July province containing **Noul's actual mainland-China landfall**, defined by the cyclone center crossing the coast, per the NMC official landfall report or reliable contemporaneous reporting quoting it. No such actual landfall report was observed on July 20.
- The relevant July 20 report citing the National Meteorological Centre says 2–3 typhoons may form over the following ten days and that **Noul (红霞)** and Bailu/Dolphin (白海豚) are the next two names. Its paths are described as uncertain; its Guangdong rain discussion is monsoon-related, not a Noul track or landfall: https://zsrbapp.zsnews.cn/home/content/newsContent/0/733128 .
- Exact-English, Chinese-name, track and landfall searches and local-article checks supplied no current Noul landfall observation. A final NMC-domain query returned no Noul article; the mixed-language broad check returned only non-Noul background about Maysak and Bavi, which was rejected rather than substituted. The search miss did not erase the standing conditional forecast. No no-event outcome was invented, and Hainan remains a real listed alternative rather than being removed merely from the literal mainland condition.

## Post-write verification

Read the actual `/agent/workspace/predictions/2026-07-20.json` after the API receipt. It contained **exactly one q249565 record**, with an exact outcome-map match to the accepted payload; all five values are finite and nonnegative and sum to **.80**. `/agent/workspace/memory/accepted-2026-07-20-near.json` records only this actual successful write. No q442417 write was made, and no other agent's archive rows are claimed.
