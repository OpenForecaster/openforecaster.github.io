#!/usr/bin/env python3
"""Build static FutureSim trace-viewer data from harness stdout JSONL files.

A run's source is usually its `<backend>_stdout.jsonl`. It can instead be the run's
`codex_sessions`, `muse_sessions` or `agy_conversations` directory: those session logs also hold
the sub-agents' work, which stdout leaves out (see futuresim_session_logs.py).
"""

from __future__ import annotations

import argparse
import csv
import gzip
import json
import re
import shutil
from collections import Counter, defaultdict
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Any

from futuresim_session_logs import is_session_log, read_session_log
from futuresim_trace_masks import mask_blocks


START_SIM_DATE = date(2025, 12, 24)
DAY_ADVANCED_RE = re.compile(r"Day advanced to (20\d{2}-\d{2}-\d{2})")
# The result of a next_day call starts with the sentence, on its own or as {"result": "..."}. A result
# over Claude Code's size limit is saved to a file, and the agent gets a note that starts with
# "<persisted-output>" and ends with a preview of the result.
NEXT_DAY_RESULT_RE = re.compile(
    r'\s*(?:<persisted-output>.*?Preview \(first 2KB\):\s*)?(?:\{"result":\s*")?Day advanced to 20\d{2}-\d{2}-\d{2}',
    re.S,
)
# An API key: "sk-" and a run of 20 or more letters and digits, or "sk-" and a provider's prefix
# ("sk-proj-", "sk-ant-api03-", "sk-or-v1-"); or a value given to a name with api, token or key in it.
# "sk-" inside a word is not a key: news URLs have "elon-musk-...", "at-risk-of-..." and
# "/sk-hynix-...". Nor is a value of digits only, such as a news site's "?key=20260706..." article id.
SECRET_RE = re.compile(
    r"(?i)((?<![A-Za-z0-9])sk-(?:(?:proj|svcacct|admin|or-v\d+|ant-[a-z]+\d*)-[A-Za-z0-9_-]{20,}|[A-Za-z0-9_]{20,}[A-Za-z0-9_-]*)"
    r"|[A-Za-z0-9_-]*(?:api|token|key)[A-Za-z0-9_-]*[=:](?=[0-9.-]*[A-Za-z_])[A-Za-z0-9_.-]{16,})"
)
DROP_KEYS = {"thinking", "signature"}
MAX_STRING_CHARS = 20000
GZIP_SHARDS = False
HIDE_HOST_PATHS = False


def main() -> None:
    global MAX_STRING_CHARS, GZIP_SHARDS, HIDE_HOST_PATHS
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument(
        "--run",
        action="append",
        default=[],
        metavar="AGENT|SLUG|MODEL|HARNESS|SEED|PATH",
        help="Run spec. Example: 'Fable 5|fable-5|claude-fable-5|Claude Code|r00|/path/claude_code_stdout.jsonl'",
    )
    parser.add_argument("--max-days", type=int, default=0, help="Optional sample-data limit.")
    parser.add_argument("--max-events-per-day", type=int, default=0, help="Optional sample-data limit.")
    parser.add_argument("--max-source-events", type=int, default=0, help="Optional per-run parse limit for local previews.")
    parser.add_argument("--max-string-chars", type=int, default=MAX_STRING_CHARS, help="Maximum stored length for one raw text field.")
    parser.add_argument("--gzip", action="store_true", help="Write the day shards gzip-compressed, as <date>.json.gz (about a third of the size).")
    parser.add_argument(
        "--hide-host-paths",
        action="store_true",
        help="Leave out lines of tool output that name a path on the shared cluster. For runs whose agents "
        "work in a sandbox (/agent/workspace): there, such a path belongs to someone else's job.",
    )
    args = parser.parse_args()
    MAX_STRING_CHARS = args.max_string_chars
    GZIP_SHARDS = args.gzip
    HIDE_HOST_PATHS = args.hide_host_paths

    if not args.run:
        raise SystemExit("Pass at least one --run spec.")

    args.output.mkdir(parents=True, exist_ok=True)
    runs = []
    for spec, run_id in zip(args.run, unique_run_ids(args.run)):
        run = build_run(spec, args.output, args.max_days, args.max_events_per_day, args.max_source_events, run_id)
        if run["days"]:
            runs.append(run)

    manifest = {
        "version": 1,
        "created_at_utc": datetime.now(UTC).isoformat(),
        "runs": runs,
    }
    write_json(args.output / "manifest.json", manifest)


def run_folder(spec: str) -> Path:
    """The run's own folder. Its source is <simulation>/<timestamp>/agents/<agent>/<source>."""
    return parse_source_segments(parse_run_spec(spec)[5])[-1][0].parents[2]


def unique_run_ids(specs: list[str]) -> list[str]:
    """Each run's id: the name of its timestamp folder.

    The viewer finds a run by its agent and id. Two runs of one agent that were started in the same
    second have the same folder name, so those get their seed label added to it.
    """
    keys = [(parse_run_spec(spec)[1], run_folder(spec).name) for spec in specs]
    shared = {key for key, count in Counter(keys).items() if count > 1}
    return [f"{key[1]}-{parse_run_spec(spec)[4]}" if key in shared else key[1] for spec, key in zip(specs, keys)]


def build_run(
    spec: str, output: Path, max_days: int, max_events_per_day: int, max_source_events: int = 0, run_id: str = ""
) -> dict[str, Any]:
    agent_name, agent_slug, model, harness, seed_label, source = parse_run_spec(spec)
    source_segments = parse_source_segments(source)
    final_source_path = source_segments[-1][0]

    folder = run_folder(spec)
    run_id = run_id or folder.name
    run_label = run_id
    harness_name = harness_condition(harness, folder / "config.json")
    harness_slug = slugify(harness_name)
    run_dir = output / "runs" / agent_slug / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    days = defaultdict(list)
    turn = 0
    event_idx = 0
    forecast_history: dict[str, dict[str, float]] = {}
    process_calls: dict[str, bool] = {}

    for segment_index, (source_path, segment_start) in enumerate(source_segments):
        segment_end = (
            source_segments[segment_index + 1][1]
            if segment_index + 1 < len(source_segments)
            else None
        )
        current_day = segment_start
        pending_next_day = False
        next_day_calls: set[str] = set()
        if is_session_log(source_path):
            # The session log states each record's simulation day, so nothing is inferred here.
            records, notes = read_session_log(source_path, segment_start)
            for note in notes:
                print(f"{run_id}: {note}")
            for record in records:
                if segment_end and date.fromisoformat(record.day) >= segment_end:
                    break
                if max_source_events and event_idx >= max_source_events:
                    break
                current_day = date.fromisoformat(record.day)
                event = normalize_event(record.raw, event_idx, record.day, turn, process_calls)
                if record.subagent:
                    event["subagent"] = record.subagent
                event_idx += 1
                annotate_forecast_history(event, forecast_history)
                if should_keep_event(event):
                    if event["kind"] == "assistant":
                        turn += 1
                        event["turn"] = turn
                    days[record.day].append(event)
            continue
        with source_path.open(encoding="utf-8") as handle:
            for line in handle:
                if segment_end and current_day >= segment_end:
                    break
                if max_source_events and event_idx >= max_source_events:
                    break
                if not line.strip():
                    continue
                raw = json.loads(line)
                event = normalize_event(raw, event_idx, current_day.isoformat(), turn, process_calls)
                event_idx += 1
                annotate_forecast_history(event, forecast_history)
                for block in event["blocks"]:
                    if block.get("type") == "tool_use" and "next_day" in block.get("name", ""):
                        pending_next_day = True
                        next_day_calls.add(block.get("id"))

                if should_keep_event(event):
                    if event["kind"] == "assistant":
                        turn += 1
                        event["turn"] = turn
                    days[current_day.isoformat()].append(event)

                advanced = DAY_ADVANCED_RE.search(line)
                # An agent that keeps notes on its day transitions quotes old ones when it reads them
                # back (Kimi K3.1 Pro). A quote can only move the day forward; a next_day result can
                # also move it back, past a day the fallback below counted too early.
                if advanced and (
                    date.fromisoformat(advanced.group(1)) > current_day or is_next_day_result(event)
                ):
                    current_day = date.fromisoformat(advanced.group(1))
                    pending_next_day = False
                elif pending_next_day and event_has_tool_result(event):
                    # A next_day call that failed (an error from the forecast server, or the tool
                    # missing for a while) leaves the day where it was.
                    if is_failed_call(event, next_day_calls):
                        pending_next_day = False
                    elif "When your memory updates are complete" not in line:
                        current_day += timedelta(days=1)
                        pending_next_day = False
                if max_days and len(days) > max_days:
                    break
        if max_days and len(days) > max_days:
            break

    metrics = read_metrics(folder / "daily_metrics.csv")
    if metrics:
        final_metric_date = max(
            (date.fromisoformat(row["date"]) for row in metrics if row.get("date")),
            default=None,
        )
        if final_metric_date and current_day >= final_metric_date:
            for row in metrics:
                if row.get("date"):
                    days.setdefault(row["date"], [])

    day_items = []
    run_tool_counts: dict[str, int] = defaultdict(int)
    for day_key in sorted(days):
        if max_days and len(day_items) >= max_days:
            break
        events = days[day_key]
        truncated = False
        if max_events_per_day and len(events) > max_events_per_day:
            events = events[:max_events_per_day]
            truncated = True
        shard = {
            "agent_slug": agent_slug,
            "agent_name": agent_name,
            "model": model,
            "harness": harness,
            "seed_label": seed_label,
            "run_id": run_id,
            "sim_date": day_key,
            "events": events,
            "truncated": truncated,
        }
        shard_path = run_dir / (f"{day_key}.json.gz" if GZIP_SHARDS else f"{day_key}.json")
        write_json(shard_path, shard, gzipped=GZIP_SHARDS)
        for name, count in tool_counts(events).items():
            run_tool_counts[name] += count
        compactions = count_compactions(events)
        day_items.append({
            "date": day_key,
            "path": str(shard_path.relative_to(output)),
            "event_count": count_actions(events),
            "tool_call_count": count_tool_calls(events),
            "forecast_count": count_forecasts(events),
            "compaction_count": compactions,
            "truncated": truncated,
        })

    if not day_items:
        run_dir.rmdir()
    elif sum(day["tool_call_count"] for day in day_items) == 0:
        archive_dir = output / "archive" / agent_slug / run_id
        if archive_dir.exists():
            shutil.rmtree(archive_dir)
        archive_dir.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(run_dir), archive_dir)
        day_items = []

    return {
        "agent_name": agent_name,
        "agent_slug": agent_slug,
        "model": model,
        "harness": harness,
        "harness_name": harness_name,
        "harness_slug": harness_slug,
        "seed_label": seed_label,
        "run_id": run_id,
        "run_label": run_label,
        # Where the run is under the folder of runs. The workspace export looks it up by this.
        "source_run": f"{folder.parent.name}/{folder.name}",
        "source_filename": final_source_path.name,
        "tool_counts": dict(sorted(run_tool_counts.items(), key=lambda item: (-item[1], item[0]))),
        "compaction_count": sum(day["compaction_count"] for day in day_items),
        "metrics": metrics,
        "days": day_items,
    }


def parse_run_spec(spec: str) -> tuple[str, str, str, str, str, str]:
    parts = spec.split("|")
    if len(parts) != 6:
        raise SystemExit("--run must have 6 pipe-separated fields: AGENT|SLUG|MODEL|HARNESS|SEED|PATH")
    return tuple(part.strip() for part in parts)  # type: ignore[return-value]


def parse_source_segments(spec: str) -> list[tuple[Path, date]]:
    segments = []
    for raw_segment in spec.split(";"):
        segment = raw_segment.strip()
        if not segment:
            continue
        path_text, _, start_text = segment.partition("@")
        source_path = Path(path_text)
        if not source_path.exists():
            raise SystemExit(f"Missing trace source: {source_path}")
        start_day = date.fromisoformat(start_text) if start_text else START_SIM_DATE
        segments.append((source_path, start_day))
    if not segments:
        raise SystemExit("Run source path is empty.")
    return segments


def read_metrics(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    metrics = []
    with path.open(encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            metrics.append({
                "date": row.get("date", ""),
                "brier_skill_score": parse_float(row.get("avg_brier")),
                "top1_accuracy": parse_float(row.get("accuracy")),
            })
    return metrics


def harness_condition(cli: str, path: Path) -> str:
    cli_name = cli_label(cli)
    if not path.exists():
        return f"{cli_name} - Base"
    config = json.loads(path.read_text(encoding="utf-8"))
    sim_name = str(config.get("sim_name") or "")
    config_path = str(config.get("config") or "")
    text = f"{sim_name} {config_path}".lower()
    parts = []
    if "activemem2" in text or "active_mem2" in text:
        parts.append("Active memory 2")
    if "ultracode" in text:
        parts.append("Ultracode")
    defaults = config.get("defaults") if isinstance(config.get("defaults"), dict) else {}
    handholding = config.get("handholding_version") or defaults.get("handholding_version")
    if handholding:
        parts.append(f"Handholding {handholding}")
    elif "handholding_v3" in text:
        parts.append("Handholding v3")
    if "v3_prompt" in text:
        parts.append("V3 prompt")
    if "netiso" in text:
        parts.append("Net-isolated")
    if "safe" in text:
        parts.append("Safe")
    condition = " + ".join(dict.fromkeys(parts)) if parts else "Base"
    return f"{cli_name} - {condition}"


def cli_label(value: str) -> str:
    labels = {
        "claude code": "Claude Code",
        "codex": "Codex",
        "opencode": "OpenCode",
        "open code": "OpenCode",
    }
    return labels.get(value.lower(), value)


def slugify(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-") or "default"


def parse_float(value: Any) -> float | None:
    if value in {None, ""}:
        return None
    return float(value)


def normalize_event(
    raw: dict[str, Any], idx: int, sim_date: str, turn: int, process_calls: dict[str, bool]
) -> dict[str, Any]:
    kind = str(raw.get("type") or "event")
    payload = raw.get("payload") if isinstance(raw.get("payload"), dict) else {}
    message = raw.get("message") if isinstance(raw.get("message"), dict) else {}
    item = raw.get("item") if isinstance(raw.get("item"), dict) else {}
    part = raw.get("part") if isinstance(raw.get("part"), dict) else {}
    role = str(message.get("role") or raw.get("role") or "")
    blocks = normalize_blocks(message.get("content")) if message else []

    if is_compaction_event(raw):
        event_kind = "compaction"
        blocks = [{"type": "compaction", "text": compaction_preview(raw)}]
    elif kind == "response_item" and payload:
        event_kind, role, blocks = normalize_codex_payload(payload)
    elif kind == "assistant" or role == "assistant":
        event_kind = "assistant"
    elif kind == "user":
        event_kind = "user"
    elif kind == "system":
        event_kind = "system"
        blocks = [{"type": "system", "text": system_preview(raw)}]
    elif kind == "result":
        event_kind = "result"
        blocks = [{"type": "system", "text": system_preview(raw)}]
    elif item:
        event_kind, blocks = normalize_codex_item(item)
        role = "assistant" if event_kind == "assistant" else role
    elif part:
        event_kind, blocks = normalize_opencode_part(kind, part)
        role = "assistant" if event_kind == "assistant" else role
    else:
        event_kind = kind
        if not blocks:
            blocks = [{"type": "system", "text": compact_text(raw)}]

    mask_blocks(blocks, process_calls, HIDE_HOST_PATHS)

    return {
        "idx": idx,
        "turn": turn,
        "kind": event_kind,
        "subtype": raw.get("subtype", ""),
        "role": role,
        "sim_date": sim_date,
        "time": event_time(raw),
        "session": raw.get("session_id") or raw.get("sessionID") or item.get("session_id") or part.get("sessionID") or payload.get("session_id") or "",
        "preview": preview_from_blocks(blocks),
        "blocks": blocks,
    }


def should_keep_event(event: dict[str, Any]) -> bool:
    blocks = event["blocks"]
    if event["kind"] == "compaction":
        return True
    if any(block.get("type") == "tool_result" for block in blocks):
        return True
    if event["kind"] != "assistant":
        return False
    return any(
        block.get("type") == "tool_use"
        or (block.get("type") == "text" and str(block.get("text", "")).strip())
        for block in blocks
    )


def normalize_blocks(content: Any) -> list[dict[str, Any]]:
    if isinstance(content, str):
        text = clean_string(content)
        return [{"type": "text", "text": text}] if text.strip() else []
    if not isinstance(content, list):
        return []

    blocks = []
    for part in content:
        if not isinstance(part, dict):
            continue
        part_type = part.get("type")
        if part_type in {"text", "input_text", "output_text"}:
            text = clean_string(str(part.get("text", "")))
            if text.strip():
                blocks.append({"type": "text", "text": text})
        elif part_type == "tool_use":
            blocks.append({
                "type": "tool_use",
                "id": str(part.get("id", "")),
                "name": str(part.get("name", "")),
                "input": sanitize(part.get("input", {})),
            })
        elif part_type == "tool_result":
            blocks.append({
                "type": "tool_result",
                "tool_use_id": str(part.get("tool_use_id", "")),
                "content": tool_result_text(part),
                "is_error": bool(part.get("is_error", False)),
            })
    return blocks


def normalize_codex_payload(payload: dict[str, Any]) -> tuple[str, str, list[dict[str, Any]]]:
    payload_type = payload.get("type")
    role = str(payload.get("role") or "")
    if payload_type == "message":
        if role == "assistant":
            return "assistant", role, normalize_blocks(payload.get("content"))
        return "user", role, normalize_blocks(payload.get("content"))
    if payload_type == "function_call":
        return "assistant", "assistant", [{
            "type": "tool_use",
            "id": str(payload.get("call_id") or ""),
            "name": str(payload.get("name") or "tool"),
            "input": sanitize(parse_json_maybe(payload.get("arguments", {}))),
        }]
    if payload_type == "function_call_output":
        return "tool_result", "tool", [{
            "type": "tool_result",
            "tool_use_id": str(payload.get("call_id") or ""),
            "content": clean_string(str(payload.get("output") or "")),
            "is_error": False,
        }]
    return "system", role, []


def normalize_codex_item(item: dict[str, Any]) -> tuple[str, list[dict[str, Any]]]:
    item_type = item.get("type")
    if item_type == "agent_message":
        return "assistant", [{"type": "text", "text": clean_string(str(item.get("text", "")))}]
    if item_type in {"mcp_tool_call", "tool_call"}:
        tool_name = item.get("tool") or item.get("name") or "tool"
        call_id = str(item.get("id", ""))
        blocks = []
        if item.get("status") == "in_progress" or item.get("result") is None and not item.get("error"):
            blocks.append({
                "type": "tool_use",
                "id": call_id,
                "name": str(tool_name),
                "input": sanitize(item.get("arguments", item.get("input", {}))),
            })
            return "assistant", blocks
        blocks.append({
            "type": "tool_result",
            "tool_use_id": call_id,
            "content": tool_result_text({"content": item.get("result") or item.get("error") or ""}),
            "is_error": bool(item.get("error")),
        })
        return "tool_result", blocks
    if item_type == "command_execution":
        blocks = [{
            "type": "tool_use",
            "id": str(item.get("id", "")),
            "name": "Bash",
            "input": {"command": clean_string(str(item.get("command", "")))},
        }]
        if item.get("aggregated_output"):
            blocks.append({
                "type": "tool_result",
                "tool_use_id": str(item.get("id", "")),
                "content": clean_string(str(item.get("aggregated_output", ""))),
                "is_error": bool(item.get("exit_code")),
            })
        return "assistant", blocks
    return "system", [{"type": "system", "text": compact_text(item)}]


def normalize_opencode_part(kind: str, part: dict[str, Any]) -> tuple[str, list[dict[str, Any]]]:
    if part.get("type") == "text":
        return "assistant", [{"type": "text", "text": clean_string(str(part.get("text", "")))}]
    if part.get("type") == "tool":
        state = part.get("state") if isinstance(part.get("state"), dict) else {}
        call_id = str(part.get("callID") or part.get("id") or "")
        tool_name = str(part.get("tool") or state.get("title") or "tool")
        if kind == "tool_use" or state:
            blocks = [{
                "type": "tool_use",
                "id": call_id,
                "name": tool_name,
                "input": sanitize(state.get("input", {})),
            }]
            if state.get("status") in {"completed", "error"} or state.get("output") or state.get("error"):
                blocks.append({
                    "type": "tool_result",
                    "tool_use_id": call_id,
                    "content": clean_string(str(state.get("output") or state.get("error") or "")),
                    "is_error": state.get("status") == "error" or bool(state.get("error")),
                })
            return "assistant", blocks
    return "system", [{"type": "system", "text": compact_text(part)}]


def tool_result_text(part: dict[str, Any]) -> str:
    content = part.get("content", "")
    if isinstance(content, str):
        return clean_string(content)
    return clean_string(compact_text(content, limit=MAX_STRING_CHARS))


def annotate_forecast_history(event: dict[str, Any], history: dict[str, dict[str, float]]) -> None:
    for block in event["blocks"]:
        if block.get("type") != "tool_use" or "submit_forecasts" not in str(block.get("name", "")):
            continue
        input_data = block.get("input") if isinstance(block.get("input"), dict) else {}
        qid = str(input_data.get("question_id") or "")
        outcomes = input_data.get("outcomes")
        if not qid or not isinstance(outcomes, dict):
            continue
        current = {str(name): float(prob) for name, prob in outcomes.items() if isinstance(prob, int | float)}
        if qid in history:
            input_data["previous_outcomes"] = history[qid]
        history[qid] = current


def is_compaction_event(raw: dict[str, Any]) -> bool:
    return raw.get("type") == "compacted" or raw.get("subtype") == "compact_boundary"


def compaction_preview(raw: dict[str, Any]) -> str:
    metadata = raw.get("compact_metadata") if isinstance(raw.get("compact_metadata"), dict) else {}
    if metadata:
        trigger = metadata.get("trigger") or "auto"
        pre_tokens = metadata.get("pre_tokens")
        post_tokens = metadata.get("post_tokens")
        if isinstance(pre_tokens, int) and isinstance(post_tokens, int):
            return f"Context compacted ({trigger}): {pre_tokens:,} -> {post_tokens:,} tokens"
        return f"Context compacted ({trigger})"

    payload = raw.get("payload") if isinstance(raw.get("payload"), dict) else {}
    history = payload.get("replacement_history") if isinstance(payload.get("replacement_history"), list) else []
    if history:
        return f"Context compacted: replaced {len(history)} prior messages"
    return "Context compacted"


def sanitize(value: Any) -> Any:
    if isinstance(value, dict):
        return {key: sanitize(val) for key, val in value.items() if key not in DROP_KEYS}
    if isinstance(value, list):
        return [sanitize(item) for item in value]
    if isinstance(value, str):
        return clean_string(value)
    return value


def parse_json_maybe(value: Any) -> Any:
    if not isinstance(value, str):
        return value
    try:
        return json.loads(value)
    except json.JSONDecodeError:
        return value


def clean_string(value: str) -> str:
    if len(value) > MAX_STRING_CHARS:
        value = value[:MAX_STRING_CHARS] + "\n[...truncated]"
    return SECRET_RE.sub("[redacted]", value)


def event_time(raw: dict[str, Any]) -> str:
    ts = raw.get("timestamp") or raw.get("ts")
    if not ts:
        return ""
    try:
        parsed = datetime.fromisoformat(str(ts).replace("Z", "+00:00"))
    except ValueError:
        return str(ts)
    return parsed.strftime("%H:%M:%S")


def compact_text(value: Any, limit: int = 1200) -> str:
    if isinstance(value, str):
        text = value
    else:
        text = json.dumps(value, ensure_ascii=False, sort_keys=True)
    text = text.replace("\u001b", "")
    return text if len(text) <= limit else text[: limit - 15] + "\n[...truncated]"


def system_preview(raw: dict[str, Any]) -> str:
    if raw.get("subtype") == "init":
        tools = raw.get("tools") if isinstance(raw.get("tools"), list) else []
        model = raw.get("model", "")
        return f"Session started. Model: {model}. Tools: {len(tools)}."
    return compact_text(raw)


def preview_from_blocks(blocks: list[dict[str, Any]]) -> str:
    for block in blocks:
        if block["type"] == "text" and block.get("text"):
            return str(block["text"])[:220]
        if block["type"] == "compaction" and block.get("text"):
            return str(block["text"])[:220]
        if block["type"] == "tool_use":
            return f"{block.get('name', 'tool')} {compact_text(block.get('input', {}), 180)}"
    return ""


def event_has_tool_result(event: dict[str, Any]) -> bool:
    return any(block.get("type") == "tool_result" for block in event["blocks"])


def is_failed_call(event: dict[str, Any], calls: set[str]) -> bool:
    """Whether the event is the error result of one of the given tool calls."""
    return any(
        block.get("type") == "tool_result" and block.get("is_error") and block.get("tool_use_id") in calls
        for block in event["blocks"]
    )


def is_next_day_result(event: dict[str, Any]) -> bool:
    for block in event["blocks"]:
        if block.get("type") != "tool_result":
            continue
        content = block.get("content")
        if isinstance(content, list):
            content = "".join(part.get("text", "") for part in content if isinstance(part, dict))
        if isinstance(content, str) and NEXT_DAY_RESULT_RE.match(content):
            return True
    return False


def count_tool_calls(events: list[dict[str, Any]]) -> int:
    return sum(1 for event in events for block in event["blocks"] if block.get("type") == "tool_use")


def count_actions(events: list[dict[str, Any]]) -> int:
    return sum(
        1
        for event in events
        if event["kind"] == "assistant" and any(block.get("type") != "tool_result" for block in event["blocks"])
    )


def count_forecasts(events: list[dict[str, Any]]) -> int:
    return sum(
        1
        for event in events
        for block in event["blocks"]
        if block.get("type") == "tool_use" and "submit_forecasts" in block.get("name", "")
    )


def count_compactions(events: list[dict[str, Any]]) -> int:
    return sum(1 for event in events if event["kind"] == "compaction")


def tool_counts(events: list[dict[str, Any]]) -> dict[str, int]:
    counts: dict[str, int] = defaultdict(int)
    for event in events:
        for block in event["blocks"]:
            if block.get("type") == "tool_use":
                counts[str(block.get("name") or "tool")] += 1
    return counts


def write_json(path: Path, payload: Any, gzipped: bool = False) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if gzipped:
        text = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        # mtime=0 keeps the bytes the same from one build to the next.
        path.write_bytes(gzip.compress(text.encode("utf-8"), compresslevel=9, mtime=0))
        return
    text = json.dumps(payload, ensure_ascii=False, indent=2)
    path.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
