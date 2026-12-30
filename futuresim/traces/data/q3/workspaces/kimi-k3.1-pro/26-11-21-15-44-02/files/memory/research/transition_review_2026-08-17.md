# Transition review — August 17, 2026

A single genuine `next_day` occurred only after the frozen August 16 closure report had been read back and independent authentication recomputed its 16 current, 25 prior and 21 August 15 raw hashes. It does not modify the frozen record of zero August 16 forecast submissions.

Market now has **252 total / 131 active / 121 resolved**. Before inspecting or using current evidence, `initialize_2026-08-17.py` authenticated August 16's SHA-256 `73451ee4b6fc11301ad59f628c0ad8fab8e8a8f0f967d312d18e0b497f16fd3b`, all its recorded raw artifacts, and the older 25/21 historical chains. It filtered August 16's 134 forecasts by actual `is_resolved='False'` membership, removing exactly q163032, q292136 and q565579; no active qid was added. Initialized registry: 131 forecasts, SHA `9385c202466996fb565fc7f7d135babd9e40a8df6e8e5209444375fd8dd587d9`. Prior-chain report SHA `1a84fc00dcce005a7d21106f0ad3aa96a3ed2e025aa9311d49a30d047bbe1482`.

Supplied new results: q163032 Patrick Vieira, q292136 England, q565579 net exports. Cupboard/harness rounded views of Pakistan .09 and Wales .06, or private inventories .04, are not authority to overwrite the exact raw historical distributions .085/.055 and .045. These results certify historical positions and may not be transplanted into any still-active forecast. For example, Pool D's explicit August 19 fixtures were important pre-resolution context but do not reopen the resolved market or change an unrelated event.

Tomorrow's eight active questions are q160265, q970733, q246629, q984539, q418046, q720221, q844962 and q845687. The 16-scope adds q770763/q903565 (August 19), q916964/q855662/q225772/q764491/q846721 (August 20), and carried q875467. There were no other active questions with a nominal August 17 deadline after the transition.

The local corpus was rebuilt before any current forecasting action: **141,561 publications through August 17**, 160 future/undated rows excluded, zero future-published eligible rows. No native web or exhausted external-search quota was used. Two read-only research streams cover eight imminent and eight later/carried questions; no recommendation has been applied without parent read-back and source verification.

## Initialization recovery

The first setup attempt wrote the correctly filtered registry and historical verification, then failed a scope assertion because `not carried&imminent|later` accidentally included the `later` set under `not`. No forecast or receipt changed. The recovery wrote nothing different: it validates an existing initialized registry or verification JSON against the expected content and refuses mismatched overwrites, with the set expression corrected to `not carried&(imminent|later)`. An intervening edit also failed because its old text did not match; it changed no file. The completed setup then produced exactly 131 initialized forecasts and a 16-qid scope.

Cumulative performance supplied at arrival: **19.8% accuracy, .115 Brier Skill, TW 1653.84**. Research and forecast closure are pending; raw-file closure and a later `next_day` have not occurred as of this note.
