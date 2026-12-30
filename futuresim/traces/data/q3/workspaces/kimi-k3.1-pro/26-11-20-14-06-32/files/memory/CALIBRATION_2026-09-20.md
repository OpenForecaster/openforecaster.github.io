# Calibration — 2026-09-20

- Immutable opening verified from `pre_transition_2026-09-20.json`: 29 active and 223 resolved.
- New official outcomes and authoritative maps are preserved in the transition baseline; below-listed outcomes do not authorize editing history.

- **67348** resolved to **Iran**; previous forecast: `{"Iran": 0.5, "Japan": 0.3, "China": 0.2}`.
- **297571** resolved to **Atletico Madrid**; previous forecast: `{"Real Madrid": 0.46, "Atletico Madrid": 0.29, "Draw": 0.25}`.
- **81247** resolved to **The Left**; previous forecast: `{"The Left": 0.36, "CDU": 0.31, "AfD": 0.22, "Alliance 90/The Greens": 0.05, "SPD": 0.04}`.
- **784475** resolved to **Agnes Ngetich**; previous forecast: `{"Likina Amebaw": 0.19, "Fotyen Tesfay": 0.16, "Agnes Ngetich": 0.13, "Hellen Obiri": 0.08, "Joyciline Jepkosgei": 0.08}`.
- **299105** resolved to **Oil and gas**; previous forecast: `{"Manufacturing": 0.61, "Oil and gas extraction": 0.15, "Water and electricity supply": 0.1, "Industry and mining": 0.09, "Agriculture": 0.03}`.

- Latest official cumulative metrics: **accuracy 34.9%, Brier Skill Score 0.188, TW-score 2619.29**. The five new outcomes produced mixed results: Iran, The Left and Agnes Ngetich were named winning branches; Atletico Madrid beat Real Madrid .46; the Iranian GDP answer resolved to Oil and gas rather than Manufacturing .61. These outcomes remain history and must not be retrofitted into other forecasts.
- A positive day's Brier skill score does not imply positive time-weighted score. The Berlin outcome's daily BSS was positive, but its older forecast history yielded a negative reported TW-score. Do not confuse short-horizon calibration with cumulative history.
- The first market initialization used an inappropriate unchanged-market hash comparison across five expected resolutions. The actual flags later reconciled to 29 active and 223 resolved. A later scope-building duplicate was caught before files were created. Priority assignment now precedes all remaining-scope construction, with union/sum/per-qid coverage assertions. No forecast or immutable input was modified by those failed checks.
- The local helper defaults to AND across separate terms. Exact zero results are not worldwide absence; direct raw corpus filtering is used as a complementary bounded check. Current September 20 direct checks exposed Yu Zidi's fresh gold that overly restrictive priority searches expected to locate as a medley report. Different swimming events remain distinct.
- Wikipedia-style roster labels and official-sector name abbreviations can differ. The Iran outcome `Oil and gas` was held under the longer `Oil and gas extraction` branch, but that does not mean its 15% probability should have become certainty without a qualifying official sector table.
- Past surprises and TW-score history do not justify arbitrary amendments to unrelated active forecasts. Dates and bounded non-discovery are not completed outcomes.
- No 2026-09-20 closing transition has been called.
