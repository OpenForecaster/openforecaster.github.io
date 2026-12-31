# FutureSim Trace Viewer

Static viewer for official FutureSim leaderboard traces.

The deployed page defaults to 2026 Q3 and can switch between three static data
roots:

- 2026 Q3: `futuresim/traces/data/q3/`
- 2026 Q2: `futuresim/traces/data/q2/`
- 2026 Q1: `futuresim/traces/data/`

Each root contains a manifest, per-day raw trace shards, workspace history, and
summary overlays. The day shards are gzip-compressed
(`runs/<agent>/<run>/<date>.json.gz`) and the viewer decompresses them in the
browser. Q1 is generated from `official_runs_complete` with
`scripts/build_futuresim_official_trace_data.sh`. Q3 is generated from the 25
leaderboard runs, 23 of them in `clean_runs_Q3v8`, with:

```bash
scripts/build_futuresim_q3_trace_data.sh
```

GPT 6.3 Astra's two runs are not in `clean_runs_Q3v8` yet. Both ran in one go
in `exa_runs_Q3v8`, with the Haiku 5.5 answer matcher where every other run had
DeepSeek V3.2, and the leaderboard scores them from copies rescored with
DeepSeek V3.2 (`exa_runs_Q3v8_rescored_deepseek_v32`). The script puts each
of them together in a temporary folder of links, its agent folder from where it
ran and its scores from the rescored copy, so the viewer's trajectory chart
shows the leaderboard's scores. Their harness states the first day a second
time ("Simulation advanced to 2026-06-24") ten minutes into it, and the first
prompt's day is never taken to be before the run's start.

In a Claude Code transcript the day changes at the result of a `next_day`
call ("Day advanced to <date>"). The same sentence quoted anywhere else, in a
note the agent reads back or in the summary a compaction writes, can only move
the day forward. Kimi K3.1 Pro keeps notes on its day transitions, and before
this rule a note read back on a later day put that day's work under the note's
day; it also moved 822 entries of Inkling 2 Small r00, whose day text was
redone for the 24 days that changed.

A `next_day` call that fails, with the forecast server's "Expecting value"
error or because the tool is missing from a turn, leaves the day where it is.
A result too long for Claude Code, which the agent gets as a
`<persisted-output>` note with a preview, still counts as a `next_day` result.
Before these two rules every failed call moved the day one ahead, and the work
up to the next successful call went under the next day. The next successful
call names the day after the one the failure happened on, so the server had
not moved. These two rules and the one above moved entries under the right
day in 17 published runs:
- Q1: DeepSeek V4 Pro r00 (2) and r02 (128), GLM 5.1 r00 (2), Opus 4.6 r01
  (26), Opus 4.7 r00 (4) and r01 (10), Opus 4.8 r01 (3).
- Q2: GLM 5.2 r03 (2), DeepSeek V4 Flash 0731 r02 (2) and r03 (58).
- Q3: Opus 5.5 r00 (30), DeepSeek V4.1 Flash 1017 r01 (2), GLM 5.3 Flash r00
  (4) and r02 (2), Inkling 2 Small r00 (4), Kimi K3.1 Pro r01 (301) and r02
  (224).

Kimi K3.1 Pro and Opus 5.5 kept working for a while after a failed call. The
Q1 runs were not rebuilt, because a build today cuts long text fields, which
the published Q1 shards do not. Their published entries were moved to the new
days instead, and the rule-based summaries were redone for the days that
changed. Q2's written summaries were rewritten for the eight days that
changed. Q3's day text was redone for the 20 days that changed. The workspace
export files what the agent wrote under the day it wrote it, so it was redone
for the three runs where that changed: DeepSeek V4 Pro r02 in Q1, and Kimi
K3.1 Pro r01 and r02 in Q3. In Q2 DeepSeek V4 Flash 0731 r03 the tool was
missing for three turns. The harness then moved the simulation to 2026-06-07
between two turns without a word in the transcript, so 18 entries from the
turn after that are under 2026-06-06. The simulator's record (`actions.jsonl`)
dates that turn's forecast to 2026-06-07.

That one script writes the shards, the workspaces and the summaries. Q3 starts
on `2026-06-24` and caps raw text fields at 10,000 characters, as Q2 does. It
differs from Q1 and Q2 in seven ways:

- Codex, Muse and Antigravity runs are read from their session logs
  (`codex_sessions/`, `muse_sessions/`, `agy_conversations/`) by
  `scripts/futuresim_session_logs.py`, not from stdout. Their sub-agents make
  many of the forecasts and stdout does not have them. Each event from a
  sub-agent carries its name in `subagent`. Codex stores the text of messages
  between agents encrypted, so the viewer shows a placeholder for those.
  Antigravity (Gemini) calls are shown the way the other harnesses' are: a
  call to the forecast server as that tool, a shell command as Bash, and the
  result of a command that finished in the background with the call that
  started it.
- A run's id is the name of its timestamp folder. The two Inkling 2 Small runs
  were started in the same second, so their ids also carry the seed
  (`26-11-16-16-51-30-r00`). Each run's entry in the manifest records its
  folder as `source_run`, which is how the workspace export finds it.
- The workspace export covers `AGENTS.md`, `predictions/` and `memory/` and
  skips any file larger than 1 MB, as for Q1 and Q2. Q3 adds a cap
  (`--max-data-bytes 30000000`) on the files in `memory/` that are not
  Markdown: when the ones under 1 MB still add up to more than 30 MB, the run
  is exported with its Markdown notes and predictions only. Three runs are
  over the cap, with search results and article scans: GPT 6.1 Sol r00 (209 MB
  in files under 1 MB), GPT 6.1 Sol r01 (260 MB) and GLM 5.3 Flash r05
  (30.06 MB). Two more lose one file each, an article database of 1.4 GB
  (Gemini 4 Carbon r00, Gemini 4 Neon r01), and Kimi K3.1 Pro loses the article
  scans over 1 MB of r01 (four files, 20.6 MB) and r03 (one, 1.3 MB). A run's
  workspace manifest records
  the count and size of everything that was
  left out under `data_files_left_out`, and the viewer shows that next to the
  file count. Markdown is exempt because most agents write their notes in it,
  but the file type is a weak sign of what a note is: the Gemini runs keep
  their state, daily plans and model scripts as JSON and Python (28 MB for
  Gemini 4 Neon r00), which is why the cap is not lower. A file's date is the
  one in its name, or else in its folder's name
  (`memory/daily_batches/2026-07-09/`); the viewer lists a dated file from
  that day on and an undated one on every day.
- Each run's entry in the manifest has `tokens`: the input, cached-input and
  output tokens of the run's own agent (`main`), of the agents it started
  (`subagents`) and of the model calls the harness made by itself (`other`,
  which is Muse's reminder sessions). Codex and Muse runs also have
  `reasoning_output`, the part of the output that was reasoning; the other
  harnesses do not log it. Each day of a run has `tokens` too, summed over the
  three, for the model calls made while that simulation day was open. The
  run's `model_calls` says how many requests to the model each of the three
  made, the ones that compact the context included. Claude Code logs such a
  request as a marker without its tokens and reports them only in the total a
  process prints when it exits. Six runs had compactions in a process that
  was stopped before that (Claude Opus 5.5 r00 and r01, Inkling 2 Small r00,
  and all three Kimi K3.1 Pro runs, with 40 to 75 each):
  their `tokens` leave those compactions out, and `uncounted_compactions` says
  how many they are and how many tokens of context they summarised.
  `scripts/build_futuresim_run_usage.py` reads all of it from the session logs
  (for Claude Code, `claude_config/projects/`) the way
  `analysis/src/q3_v8_output_tokens.py` in the simulator's repository counts
  output tokens, and its header says what each number includes. The viewer
  shows the totals and the model calls under Run Activity, a day's tokens in
  the day's header, and output tokens per day as a third metric of the
  trajectory chart. Q1 and Q2 have no token counts, because only stdout was
  kept for those runs: Codex's reports the usage of the first turn only, and
  Claude Code's carries the output count from the start of each message, not
  its end.
- Each run's entry also has `wall_clock`, from the same script: `seconds` is
  the time from the run's first log record to its last, without the gap before
  each restart. Six runs were interrupted and restarted in a new session (GPT
  6.1 Sol r00 and r01 twice, DeepSeek V4.1 Flash 1017 r00, r01 and r02 and
  Kimi K3.1 Pro r01 once).
  Their folders hold nothing between the last record before a restart and the
  restart's first record, when the run was stopped or doing work on a day that
  the restart redid, so that gap is not counted; `restarts` and
  `restart_wait_seconds` say how many there were and how long. Elsewhere no
  run is silent for more than eight minutes, except Kimi K3.1 Pro: its longest
  silences, which are counted, are 13 minutes (r01), 8.5 (r02) and 10 (r03).
- The agents ran in a sandbox (`/agent/workspace`) on a shared cluster, so a
  cluster path in their tool output belongs to someone else's job. The build
  passes `--hide-host-paths`: a line of tool output that names a cluster path
  (`/lustre/…`, `/fast/…`, `/is/cluster/…`, `/scratch/…`, `/home/<account>/…`)
  is replaced by a note saying how many lines were left out. Do not use this
  option for Q1 or Q2, whose agents worked directly in a cluster folder.
- The summaries get their segments, counts and sample forecasts from
  `scripts/build_futuresim_trace_summaries.py`, as for Q1, run with
  `--join-short`. A segment ends where the acting agent changes, a sub-agent's
  segments are labelled with its name, and a stretch of up to three entries
  with no research or forecasts (a hand-off to a sub-agent, a closing remark)
  is folded into its neighbour. The day titles and segment labels, which are
  what the viewer shows, were then written by a language model from a digest of
  each day. They are kept in `scripts/futuresim_q3_summary_text/`, one file per
  run, and the build script puts them on a run only if its segments are still
  the ones the text was written for.

To redo the Q3 titles and labels after the traces change:

```bash
python3 scripts/futuresim_trace_summary_text.py digest \
  --data-dir futuresim/traces/data/q3 --market-csv <run>/market.csv --out <digests>
# have a model write one JSONL line per day into <text>, as the script's header describes
python3 scripts/futuresim_trace_summary_text.py apply \
  --data-dir futuresim/traces/data/q3 --text <text> --keep scripts/futuresim_q3_summary_text
```

Q2 is generated from the 19 selected `Q2results` runs with:

```bash
scripts/build_futuresim_q2_trace_data.sh
```

Q2 starts on `2026-03-25`; keep that explicit start date when regenerating
Codex shards because those stdout records do not carry reliable day-transition
dates. Q2 raw text fields are capped at 10,000 characters so the published site
stays below GitHub Pages' 1 GB limit. After generating new summary overlays, place them in
`data/q2/summaries/`, align their dates and `trace_path` values with the Q2
manifest, and refresh `data/q2/summaries/index.json`.

With all three periods the built site is about 665 MB, of which the day shards
are 413 MB (Q1 60, Q2 116, Q3 237) and the Q3 workspaces 149 MB. GitHub Pages
allows 1 GB, which its deploy step counts as 1,073,741,824 bytes. Check the
size of a Jekyll build before adding more trace data.

Q1 and Q2 were first published with plain JSON shards (260 MB and 549 MB). They
were compressed in place with `scripts/gzip_futuresim_trace_shards.py`, which
renames each shard in the manifest and in the summaries' `trace_path` and
changes nothing else, and their build scripts pass `--gzip` since then. The
viewer tells a compressed shard by its first two bytes, not by its name, so it
also reads plain JSON from another data host.

Every build leaves these out of the traces. The rules are in
`scripts/futuresim_trace_masks.py`:

- A listing of the job's environment variables (`env`, `printenv`) is left out
  whole.
- The rows of a process listing (`ps`, `pgrep`, `top`) are left out. On a
  shared node they are mostly other people's jobs, and the agent's own rows
  cannot be told apart from them, so those go too.
- A line of tool output that names the cluster's file server (its address, in
  `df` or `mount`) is left out.
- An entry of a listing of Claude Code's projects folder (`~/.claude/projects`)
  is left out: a line of tool output that is only a project folder's name, or
  only a path into the projects folder. The folder holds one folder for every
  place the account has run Claude Code in, so most entries are other runs'.
- A home folder on someone's own computer loses the name: `/Users/<name>/…`
  becomes `/Users/[redacted]/…`, in commands and messages as well as in output.
  So does an account's folder on the cluster, `/home/<name>` and
  `/fast/<name>` (also under `/lustre` and `/is/cluster`): the runs' own
  folders are under one, so is the simulator's checkout, which Python names in
  every traceback that passes through its packages, and some agents print the
  home folder they run in. Claude Code names folders of its own after such a
  path (`~/.claude/projects/-lustre-fast-fast-<name>-…`), and the name goes
  there too. `/home/user`, `/home/claude`, `/home/agent` and `/home/ubuntu` are
  the agents' guesses at their own home, not accounts, and stay. The workspace
  export does the same to the files it copies and to the folder it records
  each workspace came from (`workspace_source` in the workspace's manifest).
- In a row of `ls -l`, an owner or group that the cluster knows by name
  becomes `[redacted]`. Numeric ids, `root` and `nobody` stay.

A note such as `[18 lines left out: processes on the shared cluster]` stands
where lines were left out. The published shards were built before these rules
existed, and `scripts/mask_futuresim_trace_shards.py` applied them in place
(43 events in 30 shards, over two passes). The account folders were added in
December 2026 and changed 2,884 events in 1,217 shards, seven summaries and
the 68 workspace manifests; until then the two account names behind these runs
were in the clear 5,453 times, mostly in the runs' own paths. The script looks
at the summaries and workspace manifests as well as the shards, since they
quote the agents' text. Run it without `--write` to list what a new rule would
change in published data.

Every build also puts `[redacted]` in place of an API key, and the workspace
export does the same in the files it copies: `sk-` and 20 or more letters and
digits, `sk-` and a provider's prefix (`sk-proj-`, `sk-ant-api03-`,
`sk-or-v1-`), or a value given to a name with api, token or key in it
(`EXA_API_KEY=…`). Until December 2026 the rule also took `sk-` inside a word
and values of digits only, so it hid parts of news URLs: `elon-musk-…` became
`elon-mu[redacted]`, and so did `at-risk-of-…`, `/sk-hynix-…` and a news
site's `?key=2026…` article id. That text was put back from the runs. Q2 and
Q3 were rebuilt, and a file was replaced only where a build with the old rule
gave the published file byte for byte: 244 shards in Q2; 382 shards, 170
workspace files and one summary in Q3. Q1's 27 such URLs, in 18 shards of GPT
5.5 and Qwen 3.6 Plus, were looked up in the runs' stdout one by one. A name
with key in it that is given a long value is still taken for a key when it is
not one: MSN links end in `?gemSnapshotKey=…`, and five lines of the agents'
Python have `key=vals.__getitem__` and the like. The rebuild also found one Q2
shard that had missed the home-folder rule above (GPT 5.5 r01 on 2026-03-25,
four events); it is masked now.

The "Download trace" button beside the run selector saves the selected run as
one zip (`futuresim-<period>-<agent>-<seed>.zip`): a `README.txt`, `run.json`
(the run's entry in the manifest, without `workspace`) and `days/<date>.json`
for every day. The viewer builds the zip in the browser from the day shards,
because a second copy of every run would not fit the size limit. A gzip shard's
deflate stream, CRC and length are what a zip entry stores, so each shard goes
in as it is and nothing is unpacked or recompressed. That relies on a shard
being a single gzip member, which is how the build scripts write them. The
largest run is 36 MB zipped (GPT 5.6 Sol r00 in Q2, 170 MB unpacked). The
workspace files are not in the zip.

The "Download all <period> traces" button in the page header does the same for
every run of the selected period (`futuresim-<period>-traces.zip`): one
`README.txt` that lists the runs, then a folder `<agent>-<seed>/` for each run
with its `run.json` and `days/`. The zips are 237 MB for Q3 (809 MB unpacked),
117 MB for Q2 (521 MB) and 61 MB for Q1 (241 MB), and the browser holds the
whole zip in memory until it is saved. Only one zip is made at a time, so both
buttons are off while either one works.

The raw legacy trajectory browser is linked from the page header through
`window.FSIM_RAW_TRACE_URL` in `config.js`.

The FutureSim landing page leaderboard reads `data/leaderboard.json`. This file
is precomputed by `scripts/build_futuresim_leaderboard_data.py` from the same
official runs, using daily per-question prediction snapshots and matcher cache
files to bootstrap over both seeds and question IDs. When adding or replacing a
model/run in the trace visualizer, rerun:

```bash
scripts/build_futuresim_official_trace_data.sh
```

This refreshes the trace shards/manifest, the `workspaces/` memory and
prediction exports, and the bootstrapped `leaderboard.json`. GitHub Pages is
static, so the deployed visualizer reads the JSON committed to this repo unless
`window.FSIM_TRACE_DATA_BASE` is explicitly changed to point at another static
host.

Example local sample generation:

```bash
python scripts/build_futuresim_trace_viewer_data.py \
  --output futuresim/traces/data \
  --max-days 1 \
  --max-events-per-day 160 \
  --run 'Fable 5|fable-5|claude-fable-5|Claude Code|r00|/fast/sgoel/forecasting/current_sim/final_runs_v37/claude_code_aljazeeraQ12026v37_fable5_activemem2_r00_restart/26-06-12-12-16-48/agents/minimalHarness_claude-fable-5_001/claude_code_stdout.jsonl'
```

For deployment, generate without `--max-days` / `--max-events-per-day`, upload
the output directory, and set `window.FSIM_TRACE_DATA_BASE` in `config.js`.
