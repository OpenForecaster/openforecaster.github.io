# Daily checkpoint — July 24, 2026

**STATUS: CLOSED. Fresh evidence reviewed, eleven material submissions reconciled, full 198-question audit and independent history/expected-values checks completed. Parent execution record and final hash written. Ready to advance.**

## Initialization and actual outcomes

- Market: **252 total / 198 active / 54 resolved**.
- Registry initialized solely by filtering the audited July 23 registry through the actual active set: **198 rows, no new active qids**, exactly four removals:
  - q126882 = **Aerial bombs**, last-day Brier **+.53**, TW **+53.42**.
  - q45561 = **Canada**, last-day Brier **+.14**, TW **-23.02**.
  - q617889 = **Colo-Colo**, last-day Brier **+.22**, TW **+4.20**.
  - q981188 = **Philadelphia 76ers**, last-day Brier **-.09**, TW **-21.77**.
- Entry cumulative metrics: accuracy **8.3%**, Brier **.056**, TW **828.85**.
- July 23 hash remained `a6cf461d7b307d57954b051cbcc0bf3ba0a56824703b2ab41bf15a5bef68f873`; July 24 initial hash was `0d7dc08127a875b20ab0beda27300d7a3f12a1a548d5ce547acf07e78ec5ace4`.
- No closed-day forecast was modified after learning the results. Forward-looking calibration notes are in `memory/calibration_resolution_notes_2026-07-24.md`.
- Date-capped index: **82,965** eligible articles, **132** future/undated records excluded. Publication dates <= July 24 govern every cited evidence source.

## Research and submitted updates

Five evidence files contain **17 unique records**: **11 material changes and six exact holds**. The other **181 active inherited forecast dictionaries** remain unchanged.

**Actual authoritative `predictions/2026-07-24.json` contains exactly eleven unique active receipt IDs:**

1. **108618:** Arsenal .185, Manchester United .055, Manchester City .025; named sum .265. BBC reporting on accelerated talks/player preference, bounded by Newcastle's sale stance and valuation gap; no completed transfer asserted.
2. **179451:** Seales .190, Warrican .145, Shamar Joseph .155, Kemar Roach .090, Joshua Bishop .020; sum .600. Official squad removes unavailable Alzarri Joseph and omitted Anderson Phillip; no five-wicket scorecard invented.
3. **339902:** Yemen .275, Lebanon .105, Iraq .095, Syria .047, Pakistan .008; sum .530. Houthi/Saudi escalation raises Yemen, but Friday US attacks were inside Iran and Saudi strikes in Yemen were not US attacks. Residual .470 preserved without a prohibited `None` placeholder.
4. **449245:** Rumesh Tharanga Pathirage .300, Anderson Peters .220, Neeraj Chopra .160, Rohit Yadav .090, Arshad Nadeem .080; sum .850. Future gold-medal final, with javelin roster/form distinctions and wider field residual.
5. **475441:** Hamilton .270, Leclerc .240, Antonelli .180, Verstappen .110, Russell .090; sum .890. Completed official FP1/FP2 evidence changes Friday/Ferrari prospects, not invented FP3 results.
6. **594916:** Antonelli .340, Hamilton .235, Leclerc .195, Russell .080, Verstappen .080; sum .930. Distinct future race forecast, including reported Antonelli long-run pace and no invented grid/race classification.
7. **696503:** PSG .340, Real Madrid .100, Liverpool .090, Arsenal .050, Manchester City .030; sum .610. Real bid/negotiation update, Leipzig rejection/retention, PSG terms and no completed official permanent transfer preserve no-transfer residual.
8. **805635:** Dodgers .240, Cubs .150, Braves .120, Rays .110, Phillies .090; sum .710. Conditional acquiring-team redistribution from latest ESPN/MLB reporting; residual is for other clubs only, and no-trade is **void**, not an outcome.
9. **918398:** Sepang .300, Algarve .065, Baku .045, Imola .035, Barcelona-Catalunya .030; sum .475. Malaysian government discussion and Sepang/Liberty NDA increase leading probability without being an official F1 replacement announcement.
10. **942650:** No qualifying FOMC members .170, Hammack/Logan .280, Hammack/Kashkari/Logan .180, four-person Warsh/Waller branches .040/.020; sum .690. Fresh specific previews reduce zero-vote path while retaining other combinations and no actual vote.
11. **970163:** Rumesh Tharanga Pathirage .250, Anderson Peters .190, Neeraj Chopra .150, Rohit Yadav .100, Arshad Nadeem .070; sum .760. Future overall qualification forecast, not final standings; no unsupported withdrawal of Walcott/Peters.

**Six exact holds:** q107175 (new three-waterway coalition not established by existing Saudi-led Yemen strikes); q683823 (RTV says Krško operated full power and no limits breached, no complete-government-shutdown announcement); q971524 (scheduled August Myanmar/Thailand diplomacy is not a finalized repatriation programme); q988210 (recruitment discussion/interim possibilities are not a formal permanent ECB head-coach appointment); q238968 (six candidate field and July 30 first poll remain, no encourage-vote result); q415011 (cabinet speculation/Tudela's conditional willingness is not an appointment).

All probability distributions have one-to-five specific real names, positive finite values and named sum <=1. Canonical-name distinctions are retained, residuals protect genuine other candidates/no-event/interpretation uncertainty, and no generic placeholder or duplicate alias was introduced.

## Audit, reconciliation and history preservation

- All eleven final receipt dictionaries exactly match their evidence records and final registry entries. No held, unreviewed, inactive or duplicate qid was dispatched.
- `python -I /agent/workspace/scripts/merge_daily_updates.py --date 2026-07-24 --apply`: applied exactly **11** changes; **six** unchanged evidence entries ignored.
- `python -I /agent/workspace/scripts/audit_daily.py 2026-07-24`: **PASS**; report saved at `memory/research/audit_2026-07-24.json`.
- Coverage **198/198**; active/resolved counts **252/198/54**; removed exactly q126882, q45561, q617889, q981188; no resolved qid dispatched.
- Independent expected-values/history review: **PASS** on all eleven leading candidates, probabilities, sums/residuals, roster/candidate substitutions, six exact holds, **181 unreviewed unchanged rows**, active-set equality and previous/final hashes.
- Transition note: original merge guard refused the initial source-file routing mismatch without writing a registry. Four newly used descriptive research filenames were explicitly added to both merger and audit source maps; existing active-set, probability and receipt checks were **not** bypassed. Initial hash was proved unchanged before the successful rerun. No probability was changed to fix a tooling issue.
- Full decisions and operational record: `memory/research/parent_execution_2026-07-24.md`.
- **FINAL JULY 24 REGISTRY SHA-256:** `2a1dfdd83d941963f2e7f4d9a925dbfb5893a37854ccbe13e8790528628bd5eb`.

## Next-day requirements

Read actual July 25 resolutions/truths instead of assuming them; filter this final registry through the actual active set, rebuild the article index through the new day and review any completed FP3, official F1 replacement announcement, first Test scorecard, official Diomande transfer, real direct US strike/coalition declaration and FOMC development. Update only materially supported changes, reconcile actual receipts, rerun full audit and history checks, and never edit a closed-day forecast.
