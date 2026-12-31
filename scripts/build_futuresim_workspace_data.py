#!/usr/bin/env python3
"""Export small workspace artifacts for the static FutureSim trace viewer."""

from __future__ import annotations

import argparse
import glob
import gzip
import json
import re
import shutil
from pathlib import Path
from typing import Any

from futuresim_trace_masks import without_account_names


# A workspace path in a trace has lost the account name (futuresim_trace_masks.py):
# /lustre/fast/fast/[redacted]/forecasting/.../workspace.
WORKSPACE_RE = re.compile(r"(/(?:[A-Za-z0-9_./-]|\[redacted\])+?/workspace)")
# An API key: "sk-" and a run of 20 or more letters and digits, or "sk-" and a provider's prefix
# ("sk-proj-", "sk-ant-api03-", "sk-or-v1-"); or a value given to a name with api, token or key in it.
# "sk-" inside a word is not a key: news URLs have "elon-musk-...", "at-risk-of-..." and
# "/sk-hynix-...". Nor is a value of digits only, such as a news site's "?key=20260706..." article id.
SECRET_RE = re.compile(
    r"(?i)((?<![A-Za-z0-9])sk-(?:(?:proj|svcacct|admin|or-v\d+|ant-[a-z]+\d*)-[A-Za-z0-9_-]{20,}|[A-Za-z0-9_]{20,}[A-Za-z0-9_-]*)"
    r"|[A-Za-z0-9_-]*(?:api|token|key)[A-Za-z0-9_-]*[=:](?=[0-9.-]*[A-Za-z_])[A-Za-z0-9_.-]{16,})"
)
DATE_RE = re.compile(r"(20\d{2}[-_]\d{2}[-_]\d{2})")
MAX_FILE_BYTES = 1_000_000


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=Path("futuresim/traces/data"))
    parser.add_argument(
        "--workspace-root",
        action="append",
        type=Path,
        default=[Path("/lustre/fast/fast/sgoel/forecasting/current_sim/final_runs_v37")],
    )
    parser.add_argument(
        "--root-first",
        action="store_true",
        help="Look under --workspace-root before the workspace paths that appear in the trace. "
        "A stitched run needs this: its trace also names the workspaces of the segments it was stitched from.",
    )
    parser.add_argument(
        "--max-data-bytes",
        type=int,
        default=0,
        help="Per run, for the files under memory/ that are not Markdown notes. One larger than 1 MB is never "
        "exported, with or without this option. When the others add up to more than this, leave them out as well, "
        "so that the run keeps its Markdown notes and predictions. The run's workspace manifest records how many "
        "files were left out. 0 (the default) sets no cap and records nothing.",
    )
    args = parser.parse_args()

    manifest_path = args.data_dir / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    out_root = args.data_dir / "workspaces"
    if out_root.exists():
        shutil.rmtree(out_root)
    out_root.mkdir(parents=True)

    for run in manifest["runs"]:
        workspace = find_workspace(args.data_dir, run, args.workspace_root, args.root_first)
        if not workspace:
            run.pop("workspace", None)
            continue
        workspace_manifest = export_workspace(args.data_dir, out_root, run, workspace, args.max_data_bytes)
        run["workspace"] = {
            "manifest_path": workspace_manifest["path"],
            "file_count": workspace_manifest["file_count"],
            "memory_file_count": workspace_manifest["memory_file_count"],
            "prediction_file_count": workspace_manifest["prediction_file_count"],
        }

    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def find_workspace(data_dir: Path, run: dict[str, Any], roots: list[Path], root_first: bool = False) -> Path | None:
    def under_roots() -> Path | None:
        # A manifest written before runs recorded their folder only has the id, which is the
        # folder's name there.
        run_folder = run.get("source_run") or f"*/{run['run_id']}"
        for root in roots:
            for path in root.glob(f"{run_folder}/agents/*/workspace"):
                if path.exists():
                    return path
        return None

    if root_first:
        found = under_roots()
        if found:
            return found

    for day in run.get("days", []):
        text = read_shard(data_dir / day["path"])
        for match in WORKSPACE_RE.findall(text):
            path = unmasked_path(match)
            if path:
                return path

    return under_roots()


def unmasked_path(text: str) -> Path | None:
    """The folder a path from a trace names, if it exists. A masked account name is looked up as
    a wildcard, and taken only when one folder fits."""
    if "[redacted]" not in text:
        return Path(text) if Path(text).exists() else None
    found = glob.glob(glob.escape(text).replace(glob.escape("[redacted]"), "*"))
    return Path(found[0]) if len(found) == 1 else None


def read_shard(path: Path) -> str:
    """The text of a day shard, which the trace builder may have written gzip-compressed."""
    if path.suffix == ".gz":
        return gzip.decompress(path.read_bytes()).decode("utf-8", errors="ignore")
    return path.read_text(encoding="utf-8", errors="ignore")


def is_data_file(rel: Path) -> bool:
    """A file under memory/ that is not a Markdown note: a search dump, a scan result, a script."""
    return rel.parts[0] == "memory" and rel.suffix.lower() != ".md"


def export_workspace(
    data_dir: Path, out_root: Path, run: dict[str, Any], workspace: Path, max_data_bytes: int = 0
) -> dict[str, Any]:
    run_root = out_root / run["agent_slug"] / run["run_id"]
    files_root = run_root / "files"
    files = []
    sources = workspace_files(workspace)
    left_out: dict[str, int] | None = None
    hidden = is_data_file
    if max_data_bytes:
        data_files = [source for source in sources if is_data_file(source.relative_to(workspace))]
        # A file over the per-file limit (a database, a scan of every article) is not exported in
        # any case, so it does not count towards the cap. One such file would otherwise hide a
        # run's small files: its state, its plans, the scripts it wrote.
        skip = [source for source in data_files if source.stat().st_size > MAX_FILE_BYTES]
        if sum(source.stat().st_size for source in data_files if source not in skip) > max_data_bytes:
            skip = data_files
        else:
            hidden = {source.relative_to(workspace) for source in skip}.__contains__
        if skip:
            left_out = {"file_count": len(skip), "bytes": sum(source.stat().st_size for source in skip)}
            sources = [source for source in sources if source not in skip]
    for source in sources:
        if source.stat().st_size > MAX_FILE_BYTES:
            continue
        rel = source.relative_to(workspace)
        target = files_root / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        copy_redacted(source, target)
        files.append({
            "label": str(rel),
            "kind": file_kind(rel),
            "date": file_date(rel),
            "size": target.stat().st_size,
            "path": str(target.relative_to(data_dir)),
            "source": "final_workspace",
        })

    history = export_trace_workspace_versions(data_dir, files_root, run, workspace)
    if left_out:
        # Files left out of the export are left out of its day-by-day history too.
        for item in history:
            if hidden(Path(item["label"])):
                (data_dir / item["path"]).unlink()
        history = [item for item in history if not hidden(Path(item["label"]))]
    files.extend(history)
    files.sort(key=lambda item: (item["kind"] != "memory", item["date"] or "9999-99-99", item["label"]))
    payload = {
        "agent_slug": run["agent_slug"],
        "agent_name": run["agent_name"],
        "run_id": run["run_id"],
        "seed_label": run.get("seed_label", ""),
        "workspace_source": without_account_names(str(workspace)),
        "files": files,
    }
    if left_out:
        payload["data_files_left_out"] = left_out
    path = run_root / "manifest.json"
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {
        "path": str(path.relative_to(data_dir)),
        "file_count": len(files),
        "memory_file_count": sum(1 for item in files if item["kind"] == "memory"),
        "prediction_file_count": sum(1 for item in files if item["kind"] == "predictions"),
    }


def workspace_files(workspace: Path) -> list[Path]:
    files = []
    agents = workspace / "AGENTS.md"
    if agents.is_file():
        files.append(agents)
    for dirname in ["memory", "predictions"]:
        root = workspace / dirname
        if root.exists():
            # Python's bytecode cache is not the agent's work, and git ignores it, so the site
            # would list files it does not have.
            files.extend(path for path in root.rglob("*") if path.is_file() and "__pycache__" not in path.parts)
    return files


def export_trace_workspace_versions(data_dir: Path, files_root: Path, run: dict[str, Any], workspace: Path) -> list[dict[str, Any]]:
    versions: dict[Path, str] = {}
    written_by_day: dict[tuple[str, Path], str] = {}
    meta_by_day: dict[tuple[str, Path], dict[str, Any]] = {}

    for day in sorted(run.get("days", []), key=lambda item: item["date"]):
        shard = data_dir / day["path"]
        if not shard.exists():
            continue
        payload = json.loads(read_shard(shard))
        for event in payload.get("events", []):
            for block in event.get("blocks", []):
                if block.get("type") != "tool_use":
                    continue
                rel = tool_file_path(block, workspace)
                if rel is None:
                    continue
                content = apply_file_tool(block, versions.get(rel))
                if content is None or len(content.encode("utf-8", errors="replace")) > MAX_FILE_BYTES:
                    continue
                versions[rel] = content
                written_by_day[(day["date"], rel)] = content
                meta_by_day[(day["date"], rel)] = {
                    "event_idx": event.get("idx"),
                    "tool": block.get("name") or "tool",
                }

    files = []
    for (date, rel), content in sorted(written_by_day.items(), key=lambda item: (item[0][0], str(item[0][1]))):
        target = files_root / "history" / date / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(SECRET_RE.sub("[redacted]", without_account_names(content)), encoding="utf-8")
        meta = meta_by_day[(date, rel)]
        files.append({
            "label": str(rel),
            "kind": file_kind(rel),
            "date": date,
            "size": target.stat().st_size,
            "path": str(target.relative_to(data_dir)),
            "source": "trace_history",
            "event_idx": meta["event_idx"],
            "tool": meta["tool"],
        })
    return files


def tool_file_path(block: dict[str, Any], workspace: Path) -> Path | None:
    input_data = block.get("input") or {}
    raw = input_data.get("file_path") or input_data.get("path")
    if not raw:
        return None
    path = Path(str(raw))
    if path.is_absolute():
        try:
            rel = path.relative_to(workspace)
        except ValueError:
            value = str(path)
            rel = virtual_workspace_path(value)
            if rel is None:
                return None
    else:
        rel = path
    if rel.is_absolute() or ".." in rel.parts:
        return None
    if not workspace_file_allowed(rel):
        return None
    return rel


def virtual_workspace_path(path: str) -> Path | None:
    for marker in ["/workspace/", "/home/user/"]:
        if marker in path:
            rel = Path(path.split(marker, 1)[1])
            if workspace_file_allowed(rel):
                return rel
    return None


def workspace_file_allowed(path: Path) -> bool:
    return path == Path("AGENTS.md") or (path.parts and path.parts[0] in {"memory", "predictions"})


def apply_file_tool(block: dict[str, Any], current: str | None) -> str | None:
    name = str(block.get("name") or "").lower()
    input_data = block.get("input") or {}
    if name == "write" and isinstance(input_data.get("content"), str):
        return input_data["content"]
    if name == "edit":
        return apply_edit(current, input_data)
    if name == "multiedit":
        content = current
        for edit in input_data.get("edits") or []:
            content = apply_edit(content, edit)
            if content is None:
                return None
        return content
    return None


def apply_edit(current: str | None, edit: dict[str, Any]) -> str | None:
    if current is None:
        return None
    old = edit.get("old_string")
    new = edit.get("new_string")
    if not isinstance(old, str) or not isinstance(new, str):
        return None
    if edit.get("replace_all"):
        return current.replace(old, new)
    if old not in current:
        return None
    return current.replace(old, new, 1)


def copy_redacted(source: Path, target: Path) -> None:
    text = source.read_text(encoding="utf-8", errors="replace")
    target.write_text(SECRET_RE.sub("[redacted]", without_account_names(text)), encoding="utf-8")


def file_kind(path: Path) -> str:
    first = path.parts[0] if path.parts else ""
    if first in {"memory", "predictions"}:
        return first
    return "workspace"


def file_date(path: Path) -> str:
    """The date in a file's name, or else in the nearest folder that has one (memory/batches/2026-07-09/world.json)."""
    for part in reversed(path.parts):
        match = DATE_RE.search(part)
        if match:
            return match.group(1).replace("_", "-")
    return ""


if __name__ == "__main__":
    main()
