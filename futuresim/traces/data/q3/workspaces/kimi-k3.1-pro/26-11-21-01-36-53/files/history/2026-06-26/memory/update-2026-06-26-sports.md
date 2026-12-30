# Sports forecast review — 2026-06-26

## Scope and audit

Reviewed only the assigned active qids: **241292, 199448, 457239, 935518, 439898, 592683, 201629, 581542, 258607, 799550, 562262, 747581, 985440, 742225, 846335**. Read their refreshed `market.csv` titles, current `my_prediction` distributions, and exact resolution criteria, plus the June 25 World Cup/sports memory. Evidence is capped at **2026-06-26** and comes from the local June 26 corpus and date-capped MCP searches.

**Submitted and accepted (8):** 199448, 241292, 201629, 581542, 562262, 985440, 742225, 846335.

**Reviewed but unchanged; not resubmitted (7):** 457239, 935518, 439898, 592683, 258607, 799550, 747581.

**Failures:** none. The submission API confirmed each changed distribution verbatim. Every changed forecast has at most five specific accepted outcomes and a listed sum of at most 1. Unlisted mass remains for other live teams/players and, for q985440, unresolved semifinal-order uncertainty. No `next_day` call and no edit to `market.csv` or prediction files.

## Accepted forecast changes

### 199448 — Boston World Cup quarterfinal winner

Submitted (sum **0.820**):

- France: **0.205 -> 0.325**
- Germany: **0.285 -> 0.250**
- Netherlands: **0.170 retained**
- Morocco: **0.070 -> 0.075**
- Norway: **0.050 removed from this branch**

France beat Norway **4–1**, finished Group I with nine points and ten goals scored, and is now the confirmed Group I winner entering **match 77**. Norway is Group I runner-up and plays Ivory Coast in **match 78**, so Norway does **not** feed Boston quarterfinal match 97. This is a branch correction, not a claim that Norway is eliminated from the tournament.

The Netherlands beat Tunisia **3–1**, finished Group F first with seven points, and plays Morocco in **match 75**. Match 90, comprising match 73 (South Africa–Canada) and match 75 (Netherlands–Morocco), remains one side of Boston match 97. Germany in match 74 and France in match 77 feed match 89 on the other side. France's perfect group record and attack justify the increase; Germany retains substantial support but some mass moves to France after the contrasting last group performances. South Africa, Canada, and possible third-place round-of-32 opponents remain live in the unlisted field.

### 241292 — World Cup champion

Submitted (sum **0.612**):

- France: **0.150 -> 0.170**
- Argentina: **0.155 retained**
- Spain: **0.125 retained**
- England: **0.095 retained**
- Portugal: **0.067 retained**

France's nine-point group win, ten goals, and additional scoring depth from Ousmane Dembele support a modest title upgrade and move France just above Argentina. The result also corroborates the already observed market tendency to rate France above Argentina. No unsupported wholesale model replacement was made: the other four Opta-anchored estimates remain unchanged, and Brazil/Netherlands/other contenders stay in unlisted field mass.

### 201629 — Golden Boot

Submitted (sum **0.820**):

- Lionel Messi: **0.325 -> 0.305**
- Kylian Mbappe: **0.205 -> 0.190**
- Ousmane Dembele: **new at 0.120**
- Erling Haaland: **0.115 -> 0.105**
- Vinicius Junior: **0.100 retained**
- Deniz Undav: **0.045 returned to unlisted field mass**

Corroborated scoring table after the match: **Messi 5; Mbappe, Vinicius, Dembele and Haaland 4**. Dembele's first-half hat-trick (minutes 7, 20 and 32) puts him in the leading chasing group and requires an explicit top-five slot. Mbappe did not score but supplied the passes for Dembele's first two goals, so his reduction is limited; assists are also the first FIFA tiebreaker. Haaland was rested along with nine other Norway starters; reporting explicitly says this was rotation, **not an injury**. Undav remains live on three goals with two assists, and Harry Kane/other scorers remain in the open field rather than being treated as eliminated.

### 581542 — Golden Ball

Submitted (sum **0.740**):

- Lionel Messi: **0.310 -> 0.300**
- Kylian Mbappe: **0.165 -> 0.155**
- Lamine Yamal: **0.115 retained**
- Ousmane Dembele: **new at 0.090**
- Vinicius Junior: **0.080 retained**
- Harry Kane: **0.070 returned to unlisted field mass**

Dembele is not only newly level with Mbappe, Vinicius and Haaland on four goals; his hat-trick drove France to a perfect group campaign and supplies a material tournament-best-player case. His Golden Ball probability remains below his Golden Boot probability because the award depends on overall influence and team success rather than goals alone. Kane is not eliminated and remains live in the unlisted field.

### 562262 — England–India T20 series winner

Submitted (sum **1.000**):

- India: **0.63 -> 0.58**
- England: **0.37 -> 0.42**

Ireland beat India by **34 runs** in Belfast, Ireland's first men's international win over India. Ireland recovered from 51/4 to 182/9; India was dismissed for 148 despite Abhishek Sharma's fast fifty. India used much of its likely touring core, while Ireland was without Paul Stirling, Mark Adair, Josh Little and Curtis Campher. Vaibhav Sooryavanshi was left out. Support-bowling execution, catching and impatient batting were exposed, and new captain Shreyas Iyer made only 3.

This is a five-point correction rather than an overreaction to one T20 upset: India remains world champion, Harshit Rana took 3/24 on his injury return, Abhishek retained excellent form, and the second Ireland match precedes the five-match England series. The earlier known absences of Bumrah, Siraj, Hardik Pandya, Chakravarthy and Suryakumar Yadav were already reflected in the prior rather than double-counted as new injuries.

### 985440 — first Wimbledon men's finalist

Submitted (sum **0.890**):

- Jannik Sinner: **0.360 -> 0.620**
- Novak Djokovic: **0.100 -> 0.155**
- Félix Auger-Aliassime: **0.040 -> 0.055**
- Daniil Medvedev: **new at 0.045**
- Alexander Zverev: **0.085 -> 0.015**
- Ben Shelton: **0.035 returned to unlisted field mass**

The criterion is the winner of the **first men's semifinal completed**, not simply any finalist or the champion. The June 26 draw puts Sinner, Djokovic, Auger-Aliassime and Sinner's seeded quarterfinal opponent Medvedev in the **top half**; Zverev and Shelton are in the **bottom half**. Djokovic and Sinner can meet in a top-half semifinal, while Djokovic's projected earlier path includes Joao Fonseca/Rublev and Auger-Aliassime. The new distribution therefore concentrates explicit mass on the top-half candidates rather than retaining a draw-neutral allocation.

Both semifinals are scheduled back-to-back on Centre Court on July 10, but reporting reviewed today says the detailed daily order of play is not officially confirmed until the preceding evening. Accordingly, bottom-half candidates were **not asserted impossible**: Zverev retains a small tail and Shelton remains in unlisted mass, along with Medvedev-adjacent/top-half alternatives such as Tommy Paul. This preserves schedule uncertainty while responding materially to the now-known draw. qid 742225 below answers a different criterion and does not receive this first-semifinal branching treatment.

### 742225 — Wimbledon men's champion

Submitted (sum **0.885**):

- Jannik Sinner: **0.610 -> 0.590**
- Novak Djokovic: **0.140 -> 0.110**
- Alexander Zverev: **0.090 -> 0.100**
- Taylor Fritz: **0.050 retained**
- Ben Shelton: **0.030 -> 0.035**

For the championship, both halves remain relevant. Sinner and Djokovic are modestly reduced because they now share a half and Djokovic has a difficult projected route. Zverev benefits from avoiding both until the final, but the increase is only one point: he is seeded for a hard quarterfinal against Fritz, has lost their last five tour meetings including Halle, and still has limited Wimbledon second-week history. Fritz's opener against Jack Draper also discourages an upgrade. Shelton shares the bottom half and receives a small increase; Medvedev, Auger-Aliassime, De Minaur, Tiafoe, Cobolli and others remain in unlisted field mass.

No new Sinner withdrawal was claimed. June 26 reporting repeats recent Roland Garros physical concerns and skipped warm-ups, but also says he is rested and has practised at Wimbledon; Alcaraz's known wrist absence was already in the prior.

### 846335 — Wimbledon women's champion

Submitted (sum **0.775**):

- Aryna Sabalenka: **0.210 retained**
- Elena Rybakina: **0.180 -> 0.190**
- Mirra Andreeva: **0.160 -> 0.145**
- Iga Swiatek: **0.150 -> 0.140**
- Coco Gauff: **0.080 -> 0.090**

The official draw's projected quarterfinals are **Sabalenka–Andreeva**, **Pegula–Gauff**, **Svitolina–Swiatek**, and **Anisimova–Rybakina**. Sabalenka and Andreeva therefore cannot both reach the semifinal; Andreeva is reduced modestly after her prior form-based increase. Rybakina is on the opposite half from both and gains slightly, while retaining the already known hip/form risk rather than inventing a new injury.

Swiatek has a potentially awkward early path through Taylor Townsend, then Karolina Pliskova/Tereza Valentova and possibly Serena Williams or Alexandra Eala, before a projected Svitolina/Navarro-section quarterfinal. Serena has not played competitive singles since 2022, so her return is a path complication, not grounds to crown her or sharply penalize Swiatek. Sabalenka's early opener is a qualifier and possible third-round opponent Emma Raducanu has a reported shin concern, offsetting some of the later Andreeva-quarter difficulty; her probability is retained. Pegula and all other entrants remain in unlisted mass.

## Unchanged forecasts and checks

### 457239 — Kansas City quarterfinal winner

Retained: **Argentina 0.435, Colombia 0.215, Portugal 0.120, Switzerland 0.045, Uruguay 0.035** (sum **0.850**). No corroborated completed Group K Portugal–Colombia result or Group H Uruguay–Spain result was found by cutoff. The live/schedule coverage still listed Uruguay–Spain among Friday's later fixtures, while pre-match reporting described it as decisive. No branch was guessed
[...truncated]