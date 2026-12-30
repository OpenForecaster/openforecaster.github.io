# International-official decisions review — 2026-07-13

Scope: active qids `666563`, `927657`, `126882`, `605397` only. All four `market.csv` rows were checked and had `is_resolved=False`. Information cutoff: 2026-07-13. No later-dated or undated material was used.

## Submission result

- **Accepted payloads: none.**
- `mcp__forecast__submit_forecasts` was not called: the searches supplied no material evidence for changing any current active forecast, and protocol forbids same-value/cosmetic submissions.
- Forecast-submission tool errors: none (no calls made).
- All four forecasts remain active and carry forward automatically.

## Unchanged qids and dated evidence

### q666563 — senior Chinese official holding talks with Jo Yong Won in Pyongyang

**Unchanged:** `{"Zhao Leji":0.64,"Liu Haixing":0.16,"Wang Yi":0.08,"Cai Qi":0.03}`; residual `0.09`.

- The Pyongyang Times item published **2026-07-02**, sourced to KCNA, describes a **June 30 Chinese Embassy reception** hosted by Chinese Ambassador **Wang Yajun**. **Jo Yong Won** attended in his DPRK/WPK capacity. An earlier round-table exchanged party-building experience; this does not identify Zhao Leji, Liu Haixing, Wang Yi, Cai Qi, or another senior Chinese official holding the required talks with Jo.
- Korea Herald/Korean reports published **2026-07-01** likewise describe Jo attending the embassy anniversary event and do not report a qualifying Chinese delegation or bilateral talks with Jo.
- No search result identified the required exact Chinese counterpart, talks with Jo Yong Won, Pyongyang venue, and July 1–15 date under the KCNA-as-reported-by-Reuters criterion. The embassy reception is not a substitute for that event, and no ranking change is justified by seniority or the earlier June summit.

### q927657 — July head of Syria’s National Security Bureau

**Unchanged:** `{"Anas Khattab":0.55,"Hussein al-Salama":0.18,"Abdul Qader al-Tahhan":0.12}`; residual `0.15`.

- The targeted SANA/Syrian-government query returned no articles.
- A Progress Center for Policies article published **2026-07-01** discusses General Intelligence Director **Hussein al-Salama's June 29–30 UN conference participation** and says he was appointed head of the **General Intelligence Directorate on 2025-05-03**, succeeding Anas Khattab. That is a different office and an older appointment, not a July 2026 Syrian-government/SANA announcement naming a National Security Bureau head.
- No qualifying appointee, full-name spelling variant, or official July announcement was found. Acting or related intelligence/security roles cannot resolve this question.

### q126882 — munition in first completed OPCW-verified destruction operation since 2014

**Unchanged:** `{"Rockets":0.39,"Aerial bombs":0.37}`; residual `0.24`.

- The OPCW’s official release of **2026-07-09** says the Executive Council **approved a detailed plan** for verification of destruction of Category 3 chemical weapons at **Al Qutayfah**, approved facility agreements for Al Qutayfah and Homs, and welcomed preparations for destruction. It frames these as the framework for the **next phase**, not as a completed verified destruction operation or confirmation of a destroyed munition type.
- AP on **2026-07-09** similarly reports approval of **plans** to destroy recently declared stockpile at Al Qutayfah.
- UN Meetings Coverage and the UK statement of **2026-06-04** concern identification/discovery of previously undeclared munitions. The UN report mentions recovered rockets of the Ghouta type and states that the discovered elements **need to be declared and destroyed under OPCW verification**. The UK statement mentions identification of aerial bombs and rockets. Neither is evidence that either type had already undergone the required completed verified destruction operation.
- Consequently, identification, preparations, and plans leave both listed munition types live and do not support a probability revision.

### q605397 — first country targeted by first Section 338 invocation

**Unchanged:** `{"Brazil":0.06,"Canada":.045,"France":0.03,"India":0.025,"Vietnam":0.012}`; residual `0.828`.

- An Elliott Davis review published **2026-06-24** describes the Section 122 surcharge, which it says expires **2026-07-24**, and Section 301 expansion: USTR findings dated **2026-06-02**, proposed duties, comments due July 6, and hearings beginning July 7. It does not announce an invocation of Section 338 or identify a Section 338 target.
- A Baker Tilly review published **2026-06-26** discusses Sections 122, 232, and 301, not a Section 338 measure.
- No result confirmed actual Trump-administration reliance on **Section 338 of the Tariff Act of 1930**, an announced qualifying tariff measure, or a targeted country. General tariff activity under other authorities is insufficient.

## Actual search ledger (7 calls; no search-tool errors)

1. q666563, range 2026-07-01..2026-07-13: `KCNA Reuters "Jo Yong Won" Chinese official talks Pyongyang July 2026 Zhao Leji Liu Haixing delegation` — 7 article chunks; only embassy/anniversary material relevant to Jo.
2. q927657, range 2026-07-01..2026-07-13: `SANA Syrian government appointed head "National Security Bureau" July 2026 Anas Khattab Hussein al-Salama Abdul Qader al-Tahhan` — **no articles found** (empty result, not a tool error).
3. q126882, range 2026-06-01..2026-07-13: `OPCW verified completed destruction operation Syria chemical munitions rockets aerial bombs UN Security Council July 2026` — 5 chunks; discoveries plus July 9 plans, no completed operation.
4. q605397, range 2026-06-01..2026-07-13: `Trump administration invoked invocation "Section 338" "Tariff Act of 1930" tariffs country announced July 2026` — 2 chunks; other tariff authorities only.
5. q666563, range 2026-07-02..2026-07-13: `North Korea China delegation Pyongyang "Jo Yong-won" "talks" Chinese official July 2026` — 2 chunks, both July 2 reproductions of the June 30 embassy reception/round-table report.
6. q927657, range 2026-06-24..2026-07-13: `Syria National Security Bureau head appointment July 2026 SANA Anas Khattab security agencies` — 1 chunk; July 1 General Intelligence report, not the required bureau appointment.
7. q126882, range 2026-07-09..2026-07-13: `OPCW Al Qutayfah Category 3 destruction completed verified munition destroyed Syria July 2026 rockets bombs` — 7 chunks; official plan and derivative reporting, no completed verified destruction.

`next_day` was not called. No shared read-only files were modified.
