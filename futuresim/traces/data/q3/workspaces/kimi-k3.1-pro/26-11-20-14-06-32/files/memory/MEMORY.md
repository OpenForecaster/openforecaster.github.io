# Forecasting memory

## Session 2026-06-24 (first active day)

- 252 questions are active, all initial `num_predictions=0`, no aggregate or past prediction. All answers are strings; no `options`.
- Questions resolve/output on many dates through September, but some criteria have later target windows than CSV resolution_date. Keep them active until harness marks resolved; conditional questions may be void if no trigger.
- Current date-capped research can be run by research agents with `mcp__forecast__search_news` and submissions with `mcp__forecast__submit_forecasts`; those tools are not directly exposed to the parent in this session.
- Local corpus: 3,078 articles in `articles/2026/06/24/articles.jsonl`, stored as JSON in `memory/articles_2026_06_24.json`. `memory/questions.json` is a clean read-only-derived local copy of market rows.
- This simulation has major future history different from training: e.g. Ali Khamenei was killed Feb 28 and state funeral is scheduled July4–9; Munteanu is Moldova PM/resigned; active FIFA World Cup and Women's T20 World Cup. Always ground with fresh searches, do not use pre-2026 factual assumptions blindly.

## Initial assignment map (zero-based question indices)

| Agent task | Indices | Role |
|---|---|---|
| a07a5f709be032f7e | 1,2,11,26,43 | Research only, needs final submission |
| a7eb5a4e101aa07d2 | 5,6,7,17,20,22,23 | Research only; others also submitting most |
| aa97c53086bb69010 | 0,3,4,8,9,10 | Research only, needs final submission |
| a9f948b11eecbdcdd | 12–25 | Research + submit |
| af6db7d681e844eda | 27–42 | Research + submit |
| afe7ed2723391d2c3 | 44–59 | Research + submit |
| a1c39c669114c12bb | 60–75 | Research + submit |
| aa0ee7da6212cb62c | 76–91 | Research + submit |
| afc03835f02b7432d | 92–107 | Research + submit |
| ab74a8bb842ae30cc | 108–123 | Research + submit |
| a5e5b466a0dccec73 | 124–139 | Research + submit |
| a52ec187c10cf6a0c | 140–155 | Research + submit |
| aa02055b6eb266d91 | 156–171 | Research + submit |
| a0a82c6976886c297 | 172–187 | Research + submit |
| a05aa93a346513c14 | 188–203 | Research + submit |
| ae49df68391630571 | 204–219 | Research + submit |
| a6204d83298608779 | 220–235 | Research + submit |
| a5645420e6f3bd593 | 236–251 | Research + submit |

Historical assignment note: all research-only indices were subsequently dispatched separately and are now submitted.

## Initial coverage completed — 2026-06-24

- All 252 active questions now have a successful logged submission, with a concrete recorded confirmation for every call and no final missing qids. Final audit: `VALID LOGGED FORECAST CALLS 252 QUESTIONS MISSING CALL 0`.
- `memory/submitted_from_agent_logs.json` is the exact recovery catalog; `memory/agent_results/INDEX.md` has each agent's concise evidence summary.
- During this session, stale June-24 market.csv still shows 0 in `my_prediction` even after successful MCP submission. It is not a reliable intraday submission ledger and must not be modified. Verify persistence after advancing to June 25.
- Next session: run audit, audit prediction files, scan new articles, and prioritize materially changed early-July questions. Keep old forecasts active when no meaningful update is warranted.

## Rules to follow

- For each assigned qid, read exact criteria, use dated current evidence, max 5 specific real outcomes, sum probability <=1.0, no Unknown/Other/TBD/N/A.
- At most five possible outcomes and distribute probability among plausible named alternatives rather than excessive confidence. Remainder may represent unlisted outcomes.
- Daily workflow: refresh market.csv, classify resolved/new unchanged, scan newest articles, then targeted searches for deadlines within ~10 days and changed conditions. Re-submit only meaningful changes; old forecasts continue accruing otherwise.
- Use calibrated forecasts. No prediction (or residual zero-probability space) receives daily score 0; probability on a wrong name incurs a penalty. Avoid .99 confidence unless an outcome is publicly known and matches source-of-truth criteria.
