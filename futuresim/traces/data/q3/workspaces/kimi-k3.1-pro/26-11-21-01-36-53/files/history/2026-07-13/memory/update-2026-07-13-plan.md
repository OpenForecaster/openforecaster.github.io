# July 13 desk ownership

Evidence cutoff 2026-07-13 inclusive. All accepted writes must be checked before close. No age-only refresh, no native web, no prediction-record edit.

- Open: 227 active /25 resolved; all227 covered;252 lineage qids;19 dated prediction files. q362674 resolved BrentTaylor (Brier+.92,TW+91.74,cumulative449.57).
- Sports: original36 active qids in `update-2026-07-12-sports.md` (includes q935518/q607314/q439898/q524604/q981188/q617889, excludes q988210/q163032) plus q45561,q449245,q970163,q26225,q450664,q875467. Highest priority four July14 gates includes sports q607314/q935518. Use actual starting lineups/injury/selection/appointment news,not previews as played events. Correction: q449245/q970163 are men's javelin final/qualification,not women's gymnastics;Whitlock only affects q45561.
- Near/events: previous14 except resolved q362674 =13: q666563,q803035,q988210,q163032,q872064,q817209,q442417,q107175,q339902,q149811,q425213,q772343,q683823. Add q490094,q56802,q720892:16 total. q607314 is sports,q935518 is sports. Parent owns no near writes.
- Parent: q329053 and cross-desk reconciliation only. Does not duplicate q981188/q617889 (sports) or q988210/q163032 (near).
- Expected final validator: `python -I /agent/workspace/scripts/validate_daily_close.py --today 2026-07-13 --expected /agent/workspace/memory/accepted-2026-07-13.json`; required227/227,252 lineage,20 prediction files.
- Only after exact close call next_day exactly once.

## Completed July13 audit
- Final sports scope46 =43 initial +q108618/q160265/q770763 late. Final sports:12 updates,34 no-ops,17 searches,12 accepted calls. No q988210/q163032 writes.
- Final day:18 unique updates =2 parent +4 near +12 sports;43 valid targeted searches;18 API calls;0 failed forecast submissions across desks. 20 prediction files,252 lineage qids.
- Exact final close passed: `CLOSE PASS date=2026-07-13; accepted=18; daily_unique=18; active=227; covered=227; lineage=252`.
- Full completed reconciliation in `update-2026-07-13-main.md`. This checklist is no longer pending.
