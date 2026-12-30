# 2026-06-29 targeted review

Saved the full review to `/agent/workspace/memory/review_2026-06-29_motor.md`.

Used **8 shared news searches**, all capped to June 29. No Austrian/Assen baselines were redone, and no Silverstone/Sachsenring sessions were assumed.

### Accepted revisions

**897546 — German MotoGP winner**, sum **0.95**:
```json
{"question_id":"897546","outcomes":{"Marc Marquez":0.45,"Jorge Martin":0.17,"Ai Ogura":0.13,"Marco Bezzecchi":0.14,"Fabio Di Giannantonio":0.06}}
```

**259947 — British MotoGP main-race winner**, sum **0.84**:
```json
{"question_id":"259947","outcomes":{"Marc Márquez":0.15,"Marco Bezzecchi":0.2,"Jorge Martín":0.22,"Fabio Di Giannantonio":0.1,"Ai Ogura":0.17}}
```

The material change was Aprilia’s report that Bezzecchi’s **CT and X-rays were negative**, with hospital discharge and return home. Only his probabilities changed; yesterday’s competitive baselines were retained.

### Unchanged; no no-change submissions

- **747581** — retained Antonelli .32, Russell .28, Hamilton .15, Verstappen .15, Piastri .04.
- **556116** — retained Russell .55, Hamilton .31, Antonelli .07, Leclerc .02, Norris .01.
- **918398** — retained Istanbul Park .26, Algarve International Circuit .07, Imola Circuit .025.

No new material F1 penalties, injuries, or withdrawals were found. Acosta had no newer official withdrawal or medical clearance. Formula1.com searches found no qualifying post-May-1 Bahrain replacement announcement; the returned Istanbul announcement concerns **2027**, not the 2026 replacement.

Key sources are linked in the saved review, including Aprilia’s medical statement via [Motorsport.com](https://de.motorsport.com/motogp/news/aprilia-liefert-update-zu-marco-bezzecchi-nach-heftigem-assen-sturz-26062805/3448798/) and [June 29 corroboration](https://www.ilmessaggero.it/en/high_speed_surprises_and_near_misses_at_the_dutch_gp-9620165.html).

**Both submissions succeeded; no errors, retries, or duplicate calls. No other qids touched and no `next_day` call.**
