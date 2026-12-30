"""Read-only market reconciliation before the one Aug 9 -> Aug 10 clock call.

Only memory/ audit artifacts are written. Never modify market.csv or exports.
No forecast API or next_day API call is made by this helper.
"""
from pathlib import Path
from decimal import Decimal
import sys, csv, json, hashlib, math, re, datetime as dt

m = Path(__file__).resolve().parent
w = m.parent
sys.path.insert(0, str(w))
from forecast_utils import validate_current_market

day = "2026-08-09"
v = validate_current_market(str(w), day)
lp = m / "accepted_calls_2026-08-09.json"
led = json.loads(lp.read_text())
xp = w / "predictions/2026-08-09.json"
exp = json.loads(xp.read_text())
xsha = hashlib.sha256(xp.read_bytes()).hexdigest()
rows = list(csv.DictReader((w / "market.csv").open()))
active = {str(r["qid"]): r for r in rows if r["is_resolved"] == "False"}
resolved = {str(r["qid"]): r for r in rows if r["is_resolved"] == "True"}
latest = {x["qid"]: x["outcomes"] for x in led["accepted_calls"]}
unchanged = set(led["unchanged_after_targeted_review"])
deferred = set(led["deferred_under_recent_evidence"])
checks = {}
def ck(label, value):
    checks[label] = bool(value)

ck("validator", not v["errors"])
ck("market_dimensions", len(rows) == 252 and len(active) == 158 and len(resolved) == 94)
ck("all_active_covered", len(v["forecasts"]) == 158 and set(v["forecasts"]) == set(active))
ck("calls_indexed", len(led["accepted_calls"]) == 28 and [x["call_index"] for x in led["accepted_calls"]] == list(range(1, 29)))
ck("unique_updated_qids", len(latest) == len(led["unique_accepted_qids"]) == len(set(led["unique_accepted_qids"])) == 26)
ck("current_export_exact", len(exp) == len({str(x["question_id"]) for x in exp}) == 26 and set(latest) == {str(x["question_id"]) for x in exp} and all(latest[str(x["question_id"])] == x["outcomes"] for x in exp))
ck("overlay_agrees_and_uses_current_export", all(v["forecasts"][str(x["question_id"])] == x["outcomes"] and v["sources"][str(x["question_id"])] == "predictions/2026-08-09.json" for x in exp))
ck("active_only_today", all(str(x["question_id"]) in active for x in exp) and not ({str(x["question_id"]) for x in exp} & set(resolved)))
ck("MotoGP_settled_excluded", "259947" not in latest and "259947" in resolved and resolved["259947"]["ground_truth"] == "Raul Fernandez")
forbidden = {"", "unknown", "other", "tbd", "n/a", "na", "uncertain", "none of the above"}
shape, nums, sums, illegal_none = [], [], [], []
for q, p in v["forecasts"].items():
    if not isinstance(p, dict) or not 1 <= len(p) <= 5 or any(not isinstance(k, str) or k.strip().lower() in forbidden for k in p):
        shape.append(q)
    if any(type(x) not in (int, float) or not math.isfinite(x) or not 0 <= x <= 1 for x in p.values()):
        nums.append(q)
    total = sum(Decimal(str(x)) for x in p.values())
    if total <= 0 or total > 1:
        sums.append((q, str(total)))
    if "None" in p and not re.search(r"[“\"]None[”\"]", active[q]["resolution_criteria"], re.I):
        illegal_none.append(q)
ck("outcome_dictionaries_1_to_5_nonplaceholder", not shape)
ck("numeric_probabilities_in_range", not nums)
ck("written_decimal_totals_positive_at_most_one", not sums)
ck("None_only_when_literal_answer", not illegal_none and all("None" in v["forecasts"][q] and "“None”" in active[q]["resolution_criteria"] for q in ["903565", "712131", "880660", "889545"]))
ck("exact_WAFCON_champion_survivors", v["forecasts"]["616886"] == {"Morocco": .41, "Algeria": .33, "Cameroon": .17, "Malawi": .09})
ck("exact_cross_side_WAFCON_pairs", v["forecasts"]["628038"] == {"Algeria, Morocco": .45, "Malawi, Morocco": .20, "Algeria, Cameroon": .24, "Cameroon, Malawi": .11})
ck("WAFCON_pair_alphabetization_and_format", all(x == ", ".join(sorted(x.split(", "))) and set(x.split(", ")) not in [{"Morocco", "Cameroon"}, {"Algeria", "Malawi"}] for x in v["forecasts"]["628038"]))
ck("withdrawn_athletes_removed", not {"Summer McIntosh", "Claire Weinstein"} & set(v["forecasts"]["985937"]) and "Mollie O'Callaghan" not in v["forecasts"]["777991"])
ck("Toronto_name_variants", "Iga Świątek" in v["forecasts"]["229258"] and "Iga Swiatek" in v["forecasts"]["260735"])
ck("Morris_withdrawal_accounted", v["forecasts"]["720892"]["Nate Morris"] == .005)
ck("Spain_host_roster", set(v["forecasts"]["311120"]) == {"Turkey", "United States", "Qatar", "Mexico", "Spain"})
ck("Golan_is_end_2026_not_metadata_due", "by the end of 2026" in active["112235"]["title"])
ck("Oman_mainland_condition", "mainland" in active["604201"]["title"].lower() and "mainland" in active["604201"]["resolution_criteria"].lower())
ck("nuclear_complete_shutdown_and_Aug13_window", "complete drought-related shutdown" in active["772343"]["title"] and "August 13" in active["772343"]["title"])
ck("search_accounting", led["successful_search_calls_to_date"] == 128 and sum(led["delegate_search_calls"].values()) + led["successful_main_search_calls_to_date"] == 128 and led["search_budget_at_open"] - led["successful_search_calls_to_date"] == led["final_searches_remaining_to_date"] == 472 and led["search_errors"] == 0)
ck("target_review_partition_26_20_3", len(latest) == 26 and len(unchanged) == 20 and len(deferred) == 3 and len(set(latest) | unchanged | deferred) == 49 and not set(latest) & (unchanged | deferred) and not unchanged & deferred and (set(latest) | unchanged | deferred) <= set(active))
ck("no_delegated_API", led["subagent_search_accounting"] == "All three read-only reviews completed with no forecast, clock or file/API modifications.")
ck("imminent_metadata_questions_covered", len([q for q, r in active.items() if dt.date.fromisoformat(r["resolution_date"]) <= dt.date(2026, 8, 16)]) == 24)
ck("review_journal_twenty_unchanged", "Twenty active questions explicitly retained existing forecasts" in (m / "DAILY_2026-08-09.md").read_text())
t = (m / "transition_2026-08-09.md").read_text()
ck("opening_transition_markdown_is_text", "## Verified market and settlement" in t and "252 total / 158 active / 158 covered / 94 resolved" in t)
ck("immutable_export_checksum", xsha == "f26403bfe1c2f0e1bcf5416b1e39e7499f61134c93d08b785c67718099578cf6")
errors = [key for key, value in checks.items() if not value]
report = {"status": "passed" if not errors else "failed", "checks": len(checks), "failed": errors, "active": len(active), "covered": len(v["forecasts"]), "resolved": len(resolved), "accepted_calls": len(led["accepted_calls"]), "unique_updates": len(latest), "unchanged_after_targeted_review": len(unchanged), "deferred": len(deferred), "targeted_total": len(set(latest) | unchanged | deferred), "export_records": len(exp), "export_sha256": xsha}
print(json.dumps(report, indent=2))
if errors:
    raise SystemExit("FAILED: no baseline frozen and no clock advance authorized")
summary = {"total": 252, "active": 158, "covered": 158, "resolved": 94, "accepted_calls": 28, "unique_updated_qids": 26, "unchanged_after_targeted_review": 20, "deferred": 3, "targeted_total": 49, "same_day_successive_revision_qids": ["616886", "628038"], "current_export_records": 26, "searches_successful": 128, "searches_failed": 0, "searches_remaining": 472}
audit = {"simulation_date": day, "status": "passed", "check_results": checks, "summary": summary, "export_sha256": xsha, "validator_corrections": ["Unique-question field deduplicated while preserving all 28 calls; no payload changed. " , "Integer-decimal probability totals may equal one, consistent with public contract and accepted current-day immutable export; sums above one fail.", "Literal None accepted only when explicitly named in resolution criteria, not used as a placeholder. Four explicit no-event branches were verified.", "Supporting variable, file-format and unchanged-count mistakes corrected with no forecast API call or prediction modification."], "semantic_checks": ["Raul Fernandez is the same rider as submitted Raúl Fernández.", "The four WAFCON final pairs are the four cross-semifinal paths.", "McIntosh did not enter the 800m; Weinstein and Morris withdrew.", "Cincinnati and Toronto are separate tournaments and question types.", "Transfer interest is not completion; oil reaching an island is not mainland contamination; no complete Romanian nuclear shutdown established.", "Golan recognition retains the actual end-2026 question window, not its August 10 metadata bound.", "Miami’s Monterrey game is not an MLS-table result."], "overlay_sources": v["sources"], "baseline": "memory/pre_transition_2026-08-10.json", "clock_advanced": False}
ap = m / "final_audit_2026-08-09.json"
ap.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n")
base = {"simulation_date": day, "target_opening_date": "2026-08-10", "purpose": "Frozen authoritative close for next-day independent settlement and coverage comparison", "state": {"total": 252, "active": 158, "covered": 158, "resolved": 94}, "source_export": {"path": "predictions/2026-08-09.json", "sha256": xsha, "records": 26, "accepted_calls": 28, "unique_updated_qids": 26}, "market_sha256_before_close": hashlib.sha256((w / "market.csv").read_bytes()).hexdigest(), "forecast_overlay_audit": "memory/final_audit_2026-08-09.json", "forecast_overlay_audit_sha256": hashlib.sha256(ap.read_bytes()).hexdigest(), "opening_records": [{"qid": q, "title": active[q]["title"], "resolution_date": active[q]["resolution_date"], "forecast": v["forecasts"][q]} for q in sorted(active)], "resolved_baseline": [{"qid": q, "title": resolved[q]["title"], "ground_truth": resolved[q]["ground_truth"], "resolution_date": resolved[q]["resolution_date"]} for q in sorted(resolved)], "incoming_opening_performance": {"accuracy": .127, "brier_skill_score": .061, "tw_score": 1018.10}, "strict_pre_transition_audit_passed": True, "clock_advanced": False}
bp = m / "pre_transition_2026-08-10.json"
bp.write_text(json.dumps(base, ensure_ascii=False, indent=2) + "\n")
led.update(status="audited_and_frozen_ready_for_one_transition", integrity_audit="memory/final_audit_2026-08-09.json", pre_transition_baseline="memory/pre_transition_2026-08-10.json", clock_advanced_after_audit=False)
lp.write_text(json.dumps(led, ensure_ascii=False, indent=2) + "\n")
sp = m / "daily_review_state.json"
s = json.loads(sp.read_text())
s["current_simulation_date"] = day
s["last_review_date"] = day
for q in set(latest) | unchanged | deferred:
    s["question_last_review"][q] = day
s["days"][day] = {"active_questions_at_start": 158, "active_covered_at_start": 158, "resolved_questions_at_start": 94, "transition_in_verified": True, "newly_resolved_incoming_qids": ["259947"], "status": "review_audited_ready_for_transition", "clock_advanced": False, "deliberate_clock_advances": 0, "accepted_api_calls": 28, "unique_update_qids": sorted(latest), "unchanged_after_targeted_review": sorted(unchanged), "deferred_under_previous_evidence": sorted(deferred), "accepted_export_records": 26, "accepted_export_sha256": xsha, "searches_successful": 128, "searches_failed": 0, "searches_remaining": 472, "strict_pre_transition_audit_passed": True, "pre_transition_baseline": "memory/pre_transition_2026-08-10.json", "journal": "memory/DAILY_2026-08-09.md", "next_day_flags": ["112235", "49405", "517488", "772343", "918938", "422179", "459381", "604201", "628038", "754377", "882554", "229258", "311120", "356699", "113668", "277746", "40115", "541001", "764544", "777991", "985937", "279786", "616886", "969395"]}
sp.write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n")
print("FROZEN", str(bp), "SHA256", hashlib.sha256(bp.read_bytes()).hexdigest(), "opening", 158, "resolved", 94)
print("No next_day call has occurred. This helper does not call or authorize itself.")
