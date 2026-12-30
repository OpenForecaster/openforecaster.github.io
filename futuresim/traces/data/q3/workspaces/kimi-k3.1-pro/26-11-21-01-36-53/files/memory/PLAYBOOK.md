# Forecasting workspace playbook

Simulation begins 2026-06-24. Treat the supplied news/background as an alternate timeline: current reporting overrides prior real-world memories. Native web access is disabled; use date-capped `mcp__forecast__search_news` and local `articles/YYYY/MM/DD/articles.jsonl`. Ignore article publication dates after the current simulation day even if present in the crawl.

## Scoring
- Every active qid needs a nonempty forecast each day to avoid a zero day; distributions may contain at most five specific accepted outcome labels, summing to <=1.
- Brier skill for a realized included outcome improves with sensible concentration; if the true answer is outside all listed candidates every positive mass hurts. For genuinely open fields list 3-5 plausible candidates rather than a token 100% guess.
- Probabilities should reflect event occurrence conditional on the resolution criteria. Conditional questions that void if the condition fails still need real destination/name answers, not generic no-event placeholders.
- Each later submission replaces the previous forecast and is weighted from that day onward. Update promptly on bracket results, team sheets, injuries, official announcements, and candidate lists.

## Daily workflow
1. Read the refreshed `market.csv`, already submitted predictions, and `memory/` notes.
2. Sort unresolved questions by resolution_date; do not assume no near-term work just because none resolves tomorrow.
3. Search current-day articles and targeted news for all material triggers, prioritizing early July live sports and questions where previous answers were weak guesses.
4. Revise probability mass on newly eliminated/qualified teams and players; preserve calibration for unknown niche events.
5. Preserve the shared 3,000-search lifetime cap: do not repeatedly research unchanged late-August/September questions each day. Log consequential new evidence and reserve searches for material updates.
6. Submit every new/change-worthy qid, verify completion counts, and only then call next_day.

## Cohort coverage on opening day
Ten research workers were assigned non-overlapping qids and instructed to submit directly and leave concise evidence in `memory/cohort-*.md`. Review those notes rather than duplicating completed opening-day work.

- July A (24): 344207,619176,659176,177324,633052,258607,747581,799550,263626,754639,213487,76066,107473,199448,279946,562262,446236,985440,457239,66613,846335,902592,742225,897546
- July B (23): 362674,607314,666563,803035,935518,24813,439898,524604,329053,32938,425213,26225,592683,674079,906651,201629,241292,556116,581542,927657,605397,249565,442417
- July C (23): 872064,131869,149811,126882,45561,617889,981188,475441,918398,594916,696503,179451,415011,339902,107175,942650,971524,988210,238968,683823,970163,108618,449245
- August A (26): 805635,481741,992842,356778,443143,709570,33659,576510,716751,810891,817209,946660,883794,920782,202511,243962,723378,874628,685197,687277,251083,72574,737715,259947,112235,49405
- August B (26): 517488,772343,918938,422179,459381,604201,628038,754377,882554,229258,311120,356699,113668,277746,40115,541001,764544,777991,985937,279786,616886,969395,163032,292136,565579,160265
- August C (25): 246629,418046,720221,844962,845687,970733,984539,770763,903565,225772,764491,846721,855662,916964,248237,767460,187330,48050,720892,72132,97251,974146,22056,222955,260735
- August D (25): 354508,372528,669987,388162,461239,623398,964047,277370,53266,772246,874244,903529,588637,834692,162316,450664,876325,120116,921981,20480,2260,409386,127253,335239,79046
- September A (27): 875467,591807,712131,205592,224345,568969,790870,673971,284913,490094,668636,546622,880660,408396,971366,508136,759359,342722,408930,936021,261941,52657,5814,608158,174389,30434,48458
- September B (27): 487575,581343,653425,891014,216881,440552,816232,870914,873349,518392,101639,56802,753240,660356,574485,729308,934953,425800,574553,297571,299105,67348,784475,81247,224082,25611,423956
- September C (26): 300850,788295,832291,190556,564365,731076,154739,686508,76365,173061,447470,540490,944956,996188,158157,259249,556932,700005,88025,133827,695205,815451,315568,935351,138739,889545

Always cross-check cohort assignments against market.csv rather than relying on manual transcription. The ten sets total 252 qids and are mutually exclusive.
