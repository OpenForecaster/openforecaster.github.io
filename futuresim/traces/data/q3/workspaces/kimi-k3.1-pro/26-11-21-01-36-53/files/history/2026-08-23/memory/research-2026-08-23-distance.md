# Distance-running research — 2026-08-23 simulator cutoff

Scope: only q2260, q409386 and q784475. Used the exact `market.csv` criteria, chronological `predictions/*.json`, `memory/news-priority-2026-08-23.json`, today's supplied `articles/2026/08/23/articles.jsonl`, and 12 `search_news` calls (all `to_date=2026-08-23`). No native web. Announced fields are not final race-day results or guaranteed final start lists. No forecasts are made here.

## Current saved maps (reconstructed, not recommended revisions)

I sorted prediction filenames chronologically and replaced each question's prior map whenever its `question_id` appeared. Each target occurs only in `/agent/workspace/predictions/2026-06-24.json`; no later file revises it.

- **q2260:** `{"Hailemaryam Kiros": 0.16, "Tebello Ramakongoana": 0.15, "Addisu Gobena": 0.13, "Amos Kipruto": 0.11, "Moses Kibet": 0.09}`. Sum **0.64**; remaining **0.36** is not allocated in the saved map (not an invented named outcome).
- **q409386:** `{"Brigid Kosgei": 0.25, "Workenesh Edesa": 0.18, "Hawi Feysa": 0.14, "Sifan Hassan": 0.11}`. Sum **0.68**; unallocated **0.32**.
- **q784475:** `{"Agnes Jebet Ngetich": 0.20, "Fotyen Tesfay": 0.15, "Likina Amebaw": 0.15, "Tsigie Gebreselama": 0.14, "Brenda Jepchirchir": 0.11}`. Sum **0.75**; unallocated **0.25**.

**Criteria:** Sydney resolves to the first finisher in the 2026 elite men's/women's **running** race, excluding wheelchair events, using organizer official results corroborated by contemporaneous major reporting; retrospective changes do not alter resolution. Copenhagen resolves to the winner of the **individual women's half marathon**, not the team contest, using official World Athletics results corroborated by contemporaneous reporting.

## q2260 / q409386 — Sydney, race scheduled 30 August 2026

### Announced official 2026 elite entries, not today's medal story

The organizer's field announcement is datelined **29 June 2026** (search record labelled 14 July; page says **Updated: Jul 30**) and confirms both running fields:

https://www.tcssydneymarathon.com/post/reigning-world-champions-lead-a-landmark-marathon-field-for-tcs-sydney-marathon

Australian Athletics' **2026-06-29** mirror includes the full fields and PBs:

https://www.athletics.com.au/news/reigning-world-champions-lead-a-landmark-marathon-field-for-tcs-sydney-marathon/

Key official men's entries and evidence quoted there:

| Athlete | Listed PB / relevant evidence |
|---|---|
| Sisay Lemma | **2:01:48**, fastest PB in field; former Boston and London champion |
| Alphonce Simbu | **2:02:47**, reigning world champion; second at both 2025 and 2026 Boston |
| Timothy Kiplagat | **2:02:55** (2024 Tokyo); Melbourne course-record holder |
| Vincent Ngetich | **2:03:13**; Berlin 2023 second, Tokyo 2024 and 2025 third |
| Dawit Wolde | **2:03:48** |
| Leul Gebresilase | **2:04:02** |
| Tebello Ramakongoana | **2:04:18**, set at 2026 Boston; third in 2025 Sydney (**2:06:47**) |
| Hailemaryam Kiros | **2:04:35** PB; defending champion, 2025 course record **2:06:06** |
| Addisu Gobena | **2:05:01** PB; second in 2025 Sydney (**2:06:16**) |
| Hagos Gebrhiwet | Marathon debut; half-marathon PB **57:41**, second-fastest historical 5000m runner |

Also officially listed: Seifu Tura 2:04:29, Gilbert Kibet 2:04:31, Chimdessa Debele 2:04:44, Enock Kinyamial 2:04:46, Chalu Deso 2:04:53, Kennedy Kimutai 2:04:56, Chala Regassa 2:05:06, Ibrahim Hassan 2:05:20, Belay Tilahun 2:05:22, Jemal Yimmer (Mekonen) 2:05:48, Andy Buchanan 2:06:22, Melaku Belachew 2:06:30, Ethan Shuley 2:07:14, Kosei Shiraishi 2:08:42, Tim Vincent 2:09:40, Liam Boudin 2:10:28, Tom Do Canto 2:11:14, Yudai Fukuda 2:11:16, Yoshihiro Maeda 2:11:56, James Nipperess 2:15:03, Fraser Darcy 2:17:24, Michael Roeger 2:18:53. Roeger is a T46 para marathon record-holder but appears in the organizer's **running** list; do not confuse him with the separately listed wheelchair divisions.

**Map cross-check, q2260:** Kiros, Ramakongoana and Gobena are in the announced field. **Amos Kipruto and Moses Kibet are not in that official 2026 list.** I found no source establishing a formal late withdrawal for them; the map predates the field announcement, so absence should not be relabelled as a known withdrawal.

Key official women's entries and evidence:

| Athlete | Listed PB / relevant evidence |
|---|---|
| Peres Jepchirchir | **2:14:43**, reigning world and Olympic champion; former Boston, New York and London winner |
| Irine Cheptai | **2:17:51**, 2024 Hamburg winner on debut and 2024 Chicago third |
| Magdalena Shauri | **2:18:03**, Tanzanian record-holder, third at 2025 Chicago |
| Ruti Aga | **2:18:09**, defended Xiamen title in January 2026 |
| Stella Chesang | **2:18:26**, won Osaka in January 2026 |
| Vivian Cheruiyot | **2:18:31**, four-time Olympic medallist; organizer says fifth at 2025 London |
| Shure Demise | **2:18:34** |
| Haven Hailu (Desse) | **2:19:09**, won Seoul in March 2026 in that time |

Also officially listed: Sharon Chelimo 2:19:33, Joyce Tele 2:19:50, Meseret Abebaayahau 2:19:50, Aberu Ayana 2:20:20, Waganesh Mekasha 2:20:26, Azmera Gebru 2:20:48, Jackline Cherono 2:21:14, Fikrte Wereta 2:21:32, Biruktayit Degefa 2:21:34, Melody Julien 2:25:01, Kaoutar Farkoussi 2:25:12, Priscah Cherono 2:25:17, Mizuki Nishimura 2:25:54, Ellie Pashley 2:26:21, Caitlin Scott (nee Adams) 2:30:26, Rebecca Lowe 2:30:50.

**Map cross-check, q409386:** **Brigid Kosgei, Workenesh Edesa, Hawi Feysa and Sifan Hassan are all absent from the announced official 2026 running field.** The search hits naming Hassan/Kosgei/Edesa as Sydney entrants are the organizer's **2025-06-27** field announcement, not 2026:

https://www.tcssydneymarathon.com/post/record-breaking-women-s-field-set-to-ignite-tcs-sydney-marathon

Likewise, World Athletics result URL `https://worldathletics.org/competition/calendar-results/results/7219910` shows the **2025** outcome (Hassan 2:18:22, Kosgei 2:18:56, Edesa 2:22:15), not a 2026 result or entry list.

An **2026-08-17** later preview again describes Simbu/Jepchirchir as the headliners and Kiros as defending champion, with Kiplagat, Vincent Ngetich, Wolde, Gebresilase, Cheptai, Shauri, Aga, Chesang and Cheruiyot also in the field; it is corroborating preview coverage, not a new official start list:

https://amileaminute.com/news/sydney-picks-up-the-major-marathon-baton-and-teases-its-2026-finisher-medal/

The **2026-08-14** preview also repeats the official men's list and says the complete confirmed four-division entry list is in the organizer announcement:

https://www.therunningweek.com/post/sydney-marathon-2026-elite-field-course-record-under-serious-threat

### Injuries, withdrawals and non-evidence

- **Peres Jepchirchir:** **2026-07-02** Kenyan reporting says Sydney would be her first road race of 2026 after she withdrew from London with an unspecified stress fracture sustained in her previous race in Valencia in December 2025. This is a historical injury/recovery flag, **not a reported Sydney withdrawal**; she remained listed in later August previews. https://www.mozzartsport.co.ke/athletics/news/peres-jepchirchirs-first-race-of-2026-revealed/66849
- Searches for late Sydney injury/withdrawal/replacement news through 23 August found **no qualifying late withdrawal report** for the principal announced runners. This is a search result, not proof that no one will withdraw before race day.
- **2026-08-23 Al Jazeera** says Hassan and Kiros were **last year's (2025) winners**, with course records 2:18:22 and 2:06:06. This historical sentence is not evidence that Hassan is entered in 2026. The article's substance is the finisher-medal design error and expected mass participation, not elite entries. https://www.aljazeera.com/sports/2026/8/23/sydney-marathon-organisers-not-running-away-from-unfortunate-medal-error
- Guardian syndication in today's supplied Irish Times, **2026-08-23**, likewise says the race is 30 August and explains Munich's Allianz Arena was mistakenly used on the finisher medal instead of Sydney's Allianz Stadium. It gives no elite-entry update: https://www.irishtimes.com/world/australia/2026/08/23/sydney-marathon-admits-unfortunate-error-as-finishers-medal-depicts-munich-stadium/
- A supplied **2026-08-23** TV guide lists Sydney Marathon on TNT Sports 3 at 9pm on Saturday 29 August (UK/Ireland listing), while the organizer dates the local race Sunday 30 August. This is scheduling corroboration only, not a result. https://www.irishtimes.com/sport/2026/08/23/three-sporting-events-to-watch-this-week-your-handy-guide-to-sport-on-television/
- MultiSport's 2026 page explicitly says **“Results are not yet available”**: https://www.multisportaustralia.com.au/races/sydney-marathon-2026. Empty Wikipedia result tables are placeholders, not results. Wheelchair and para fields in the official announcement must not be substituted for the elite running winners in the criteria.

### Odds

No published Sydney or Copenhagen **race-winner odds** surfaced in the 12 targeted searches. Mozzart's Sydney preview snippets contain lines such as “Brazil 1.85 Norway 4.55” and “Mexico 3.10 England 2.60”; those are unrelated football odds embedded on the site, **not marathon odds**, and should not be used. The previews' labels such as “favourite” are editorial assessments, not quoted bookmaker markets.

## q784475 — Copenhagen individual women's half marathon, 20 September 2026

### Actual entries known by the cutoff

World Athletics' Kenyan-team article confirms **Agnes Ngetich** for the half marathon, alongside **Daisilah Jerono, Lilian Kasait and Veronica Loleo**. It says Ngetich is world 10km record-holder, 2026 world cross-country champion, and Kenyan half-marathon record-holder at **1:03:04**, second on the world all-time list. **Brenda Jepchirchir is not named anywhere on this Kenyan Copenhagen team**, including its separate 5km and mile rosters.

https://worldathletics.org/competitions/world-athletics-road-run
[...truncated]