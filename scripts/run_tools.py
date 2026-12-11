#!/usr/bin/env python3
"""Packet, dependency, review and projection mechanics. No model client or live writes."""
import argparse
import copy
import csv
import hashlib
import io
import json
import os
import re
from pathlib import Path
import sys
from datetime import datetime, timezone
from urllib.parse import urldefrag

ROOT = Path(__file__).resolve().parents[1]
ROLES = ("prospect-finder", "coverage-reviewer", "context-researcher", "funding-reviewer",
         "source-checker", "qualification-reviewer", "tracker-reviewer", "reconciliation-reviewer")
OUTCOMES = {"current_opportunity", "relationship_development", "targeted_research", "radar", "hold", "exclude_scope"}
BASES = {"verified_award", "verified_current_offer", "unverified_lead"}
COLLECTIONS = ("funding_examples", "opportunities", "routes", "claims", "evidence", "decisions")
COLUMNS = ["Prospect ID", "Use Case", "Funder", "Opportunity", "Description & Fit", "Verified support type",
           "Source", "Access path", "Timing", "Unresolved requirements", "Relationship status", "Action", "Why Review"]
EXTRA = ["Evidence basis", "Outcome", "Strategic value", "Urgency", "Revisit trigger", "Review status"]
HISTORY = {"Opportunity", "Description & Fit", "Verified support type", "Recipient", "Amount", "Award date", "Project dates"}


class Blocked(ValueError):
    pass


def require(ok, message):
    if not ok:
        raise Blocked(message)


def now():
    return datetime.now(timezone.utc).isoformat()


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def source_resource(locator):
    """Count fetched resources, not anchors or passage labels on the same page."""
    match = re.match(r"https?://\S+", locator)
    return urldefrag(match.group(0).rstrip(";"))[0] if match else locator


def read(path):
    return json.loads(Path(path).read_text())


def inside(path, root):
    path, root = Path(path).resolve(), Path(root).resolve()
    require(path.is_relative_to(root), f"Path escapes permitted root: {path}")
    return path


def run_path(path):
    return inside(path, ROOT / "work" / "runs")


def store(run, name, value):
    path = inside(run / name, run)
    if path.exists() and read(path) != value:
        old = read(path)
        archive = inside(run / "revisions" / f"{path.stem}-{digest(old)}.json", run)
        archive.parent.mkdir(parents=True, exist_ok=True)
        if not archive.exists():
            archive.write_text(json.dumps(old, indent=2, ensure_ascii=False) + "\n")
    temporary = inside(run / (name + ".replace"), run)
    temporary.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")
    os.replace(temporary, path)


def append(run, name, value):
    path = inside(run / name, run)
    with path.open("a") as stream:
        stream.write(canonical(value) + "\n")


def events(run, name):
    path = inside(run / name, run)
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()] if path.exists() else []


def load(run):
    run = run_path(run)
    require(not (run / "pending-commit.json").exists(), "Interrupted commit: run recover before reading or resuming")
    return {name: read(inside(run / (name + ".json"), run)) for name in ("manifest", "discovery", "cases", "proposals")}


def recover(run):
    run = run_path(run)
    journal = inside(run / "pending-commit.json", run)
    require(journal.exists(), "No interrupted commit to recover")
    pending = read(journal)
    for name, value in pending["state"].items():
        store(run, name + ".json", value)
    for name, rows in pending["events"].items():
        path = inside(run / name, run)
        temporary = inside(run / (name + ".tmp"), run)
        temporary.write_text("".join(canonical(row) + "\n" for row in rows))
        os.replace(temporary, path)
    if pending.get("clear_slot"):
        slot = inside(ROOT / "work/active" / pending["clear_slot"], ROOT / "work/active")
        if (slot / "packet.json").exists():
            require(digest(read(slot / "packet.json")) == pending["packet_fingerprint"], "Recovery slot now belongs to different work")
            for name in ("output.json", "packet.json"):
                if (slot / name).exists():
                    inside(slot / name, ROOT / "work/active").unlink()
    journal.unlink()
    return {"recovered": True}


def commit(run, state, review_events=(), human_events=(), clear_slot=None, packet=None):
    """A durable journal makes all four files and event streams recoverable together."""
    # Host revisions may make old conclusions invalid. Keep a structurally sound,
    # inspectable stale state; owner ingestion revalidates all decision semantics.
    for key in index_records(state["cases"])[0]:
        closure(state["cases"], key)
    require(state["cases"]["need"] == state["manifest"]["public_need"], "Host and bundle need differ")
    data = {"state": state, "events": {"reviews.jsonl": events(run, "reviews.jsonl") + list(review_events), "human-decisions.jsonl": events(run, "human-decisions.jsonl") + list(human_events)}, "clear_slot": clear_slot, "packet_fingerprint": digest(packet) if packet else None}
    temporary = inside(run / "pending-commit.tmp", run)
    temporary.write_text(json.dumps(data, indent=2) + "\n")
    os.replace(temporary, inside(run / "pending-commit.json", run))
    return recover(run)


def retire_missing(state, replacement):
    old, new = decisions(state["cases"]), decisions(replacement)
    removed = set(old) - set(new)
    records = replacement.pop("retirements", [])
    require({x.get("decision_id") for x in records} == removed, "Removed decisions require exact explicit retirements")
    for record in records:
        require(record.get("reason") and set(record.get("superseded_by", [])) <= set(new), "Retirement needs reason and valid successor IDs")
        record.update({"prior_record": old[record["decision_id"]], "prior_fingerprint": material_fp(state, record["decision_id"]), "retired_at": now()})
        state["manifest"].setdefault("retirements", []).append(record)
    result = state["proposals"]
    for collection in ("proposals", "dispositions"):
        obsolete = [x for x in result.get(collection, []) if x["decision_id"] in removed]
        result[collection] = [x for x in result.get(collection, []) if x["decision_id"] not in removed]
        result.setdefault("obsolete", []).extend({"collection": collection, "record": x, "reason": "Decision retired", "at": now()} for x in obsolete)


def tracker_snapshot(path, date):
    path = inside(path, ROOT)
    with path.open(newline="") as stream:
        reader = csv.DictReader(stream)
        rows = list(reader)
        require("Row ID" in (reader.fieldnames or []), "Tracker requires Row ID column")
        require(len({r["Row ID"] for r in rows}) == len(rows), "Tracker Row IDs must be unique")
        return {"date": date, "source": str(path.relative_to(ROOT)), "columns": reader.fieldnames, "rows": rows}


def need_title(text, supplied=None):
    if supplied:
        return supplied
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return next((line.lstrip("# ") for line in lines if line.startswith("#")), lines[0] if lines else "Unnamed funding need")[:160]


def init(run, brief, tracker, capabilities, context=None, fixture=False, date=None, applicant_id=None, title=None):
    run = run_path(run)
    require(not run.exists(), "Run already exists; use its current state to resume")
    brief = inside(brief, ROOT)
    caps = read(capabilities)
    context_data = read(context) if context else {"availability": "not_supplied", "public_safe": True, "records": []}
    require(context_data.get("public_safe") is True, "Only scoped public-safe/redacted supplied context is supported")
    require(context_data.get("availability") in {"supplied", "mock", "unavailable", "not_supplied"}, "Invalid context availability")
    validate_context(context_data)
    policy = read(ROOT / "config/pilot-v2.json")
    need = {"id": "need", "title": need_title(brief.read_text(), title), "brief": brief.read_text(), "revision": 1, "deps": []}
    if applicant_id:
        need["applicant_id"] = applicant_id
    manifest = {"schema_version": 2, "created_at": now(), "fixture": fixture, "policy": policy,
                "public_need": need, "brief_source": str(brief.relative_to(ROOT)), "capabilities": caps,
                "tracker": tracker_snapshot(tracker, date or now()[:10]), "context_input": context_data,
                "context_result": None, "invocations": [], "panel_required": False, "panel": None}
    run.mkdir(parents=True)
    for name, data in (("manifest.json", manifest), ("discovery.json", {"batches": []}),
                       ("cases.json", {"need": need, "cases": []}), ("proposals.json", {"proposals": [], "dispositions": [], "obsolete": []})):
        store(run, name, data)
    for name in ("reviews.jsonl", "human-decisions.jsonl"):
        (run / name).touch()
    return status(run)


def index_records(bundle):
    records, owners, kinds = {}, {}, {}
    def add(record, kind, case=None):
        require(isinstance(record, dict) and record.get("id"), f"{kind} needs an id")
        require(record["id"] not in records, f"Duplicate record ID: {record['id']}")
        require(isinstance(record.get("deps", []), list), f"{record['id']}: deps must be an array")
        records[record["id"]], owners[record["id"]], kinds[record["id"]] = record, case, kind
    add(bundle["need"], "need")
    for record in bundle.get("shared_evidence", []):
        add(record, "evidence")
    for case in bundle["cases"]:
        require(case.get("id") and case.get("funder", {}).get("name"), "Case needs id and named funder")
        require(case["funder"].get("origin") in {"public_discovery", "existing_funder_review"}, "Funder origin required")
        for kind in COLLECTIONS:
            for record in case.get(kind, []):
                add(record, kind, case)
    return records, owners, kinds


def closure(bundle, target):
    records, _, _ = index_records(bundle)
    found, active = set(), set()
    def visit(key):
        require(key in records, f"Missing dependency: {key}")
        require(key not in active, f"Dependency cycle at {key}")
        if key in found:
            return
        active.add(key)
        for dep in records[key].get("deps", []):
            visit(dep)
        active.remove(key)
        found.add(key)
    visit(target)
    return found


def fingerprint(bundle, target):
    records, owners, kinds = index_records(bundle)
    keys = closure(bundle, target)
    if kinds[target] == "decisions":
        keys |= closure(bundle, bundle["need"]["id"])
    substance = {key: {k: v for k, v in records[key].items() if k not in {"revision", "rendering_revision"}} for key in sorted(keys)}
    substance["_owners"] = {key: owners[key]["funder"] for key in sorted(keys) if owners[key]}
    if owners[target]:
        substance["_funder"] = owners[target]["funder"]
    return digest(substance)


def decisions(bundle):
    return {d["id"]: d for c in bundle["cases"] for d in c.get("decisions", [])}


def validate_bundle(bundle):
    records, owners, kinds = index_records(bundle)
    for key in records:
        closure(bundle, key)
    for key, record in records.items():
        kind = kinds[key]
        if kind == "evidence":
            require(record.get("locator") and record.get("opened_at") and record.get("retrieval") in {"success", "failed", "cached", "supplied"}, f"{key}: evidence needs locator, opened_at and retrieval")
            require(record.get("passage") is not None, f"{key}: evidence needs passage or explicit empty passage")
            if record["retrieval"] == "supplied":
                require(record.get("context_ref"), f"{key}: supplied evidence requires context_ref to the original notes")
        if kind == "funding_examples":
            require(record.get("recipient") and record.get("activity") and record.get("support_type") and any(kinds[x] == "claims" for x in closure(bundle, key)), f"{key}: award needs recipient, activity, support type and a claim dependency")
        if kind == "claims":
            require(record.get("statement") and record.get("scope") and record.get("classification") in {"fact", "inference", "unknown"}, f"{key}: incomplete scoped claim")
            require("limits" in record, f"{key}: claim limits required")
            if record["classification"] != "unknown":
                require(any(kinds[x] == "evidence" for x in closure(bundle, key)), f"{key}: factual claim has no evidence dependency")
        if kind == "routes":
            if record.get("status") == "invited":
                require(record.get("invitation_claim") in record.get("deps", []), f"{key}: invited needs an invitation claim dependency")
                claim = records[record["invitation_claim"]]
                require(claim.get("claim_type") == "applicant_invitation" and bundle["need"].get("applicant_id") and claim.get("applicant") == bundle["need"]["applicant_id"] and claim.get("scope") == record.get("scope"), f"{key}: invitation must match this applicant and route scope")
            edges = record.get("edges", [])
            require(len(edges) <= 2, f"{key}: relationship route exceeds one intermediary")
            statuses = {"user_reported_grant", "past_grant", "current_grant", "contact", "planned_introduction", "completed_introduction", "overlap", "willingness", "explicit_invitation"}
            for edge in edges:
                require(edge.get("from") and edge.get("to") and edge.get("status") in statuses and edge.get("observed_at") and edge.get("event_date") and edge.get("claim_id") in record.get("deps", []) and kinds.get(edge["claim_id"]) == "claims", f"{key}: relationship edge needs a claim, allowed status, event date or explicit unknown")
            if edges:
                require(record.get("subject_id") == edges[0]["from"] and record.get("destination_id") == edges[-1]["to"], f"{key}: route endpoint mismatch")
                require(all(a["to"] == b["from"] for a, b in zip(edges, edges[1:])), f"{key}: disconnected relationship path")
                nodes = [edges[0]["from"]] + [edge["to"] for edge in edges]
                require(len(set(nodes)) == len(nodes), f"{key}: reversed or cyclic relationship path")
                if any(e["status"] in {"overlap", "planned_introduction"} for e in edges):
                    require(not record.get("usable") and record.get("status") != "invited", f"{key}: overlap/planned introduction does not establish usable access")
        if kind != "decisions":
            continue
        require(record.get("outcome") in OUTCOMES and record.get("evidence_basis") in BASES, f"{key}: invalid outcome/evidence basis")
        for field in ("Action", "Why Review", "scope"):
            require(isinstance(record.get(field), str) and record[field].strip(), f"{key}: missing {field}")
        require(isinstance(record.get("unknowns"), list), f"{key}: unknowns must be explicit")
        require(record.get("strategic_value", {}).get("reason"), f"{key}: strategic value needs reason")
        require(record.get("urgency", {}).get("basis"), f"{key}: urgency needs basis")
        if record["urgency"].get("level") == "urgent":
            require(record["urgency"].get("date"), f"{key}: urgency needs a verified date")
        deps = closure(bundle, key)
        require(any(kinds[x] == "claims" for x in deps), f"{key}: decision needs scoped claim dependencies")
        if record["evidence_basis"] == "verified_award":
            require(any(kinds[x] == "funding_examples" and records[x].get("recipient") and records[x].get("activity") and records[x].get("support_type") for x in deps), f"{key}: verified award needs recipient, activity and support type record")
        if record["evidence_basis"] == "verified_current_offer":
            offers = [records[x] for x in deps if kinds[x] == "opportunities" and records[x].get("status") in {"open", "rolling", "invited"}]
            require(any(o.get("status_checked_at") and o.get("funded_purpose") and o.get("terms") and o.get("route_id") in deps for o in offers), f"{key}: current offer needs current terms, purpose and route")
            require(record.get("funded_precedent") in {"verified", "unknown", "none_reported_by_source"}, f"{key}: current offer must distinguish award history")
        if record["outcome"] == "current_opportunity":
            require(record["evidence_basis"] != "unverified_lead", f"{key}: unverified lead cannot be a qualified current opportunity")
            opportunities = [records[x] for x in deps if kinds[x] == "opportunities" and records[x].get("status") in {"open", "rolling", "invited"} and records[x].get("status_checked_at")]
            require(any(o.get("route_id") in deps and records[o["route_id"]].get("status") in {"open", "rolling", "invited", "published_inquiry"} and records[o["route_id"]].get("usable") is True for o in opportunities), f"{key}: current opportunity requires current terms and a usable current route")
        for rid in deps:
            if kinds[rid] == "routes" and records[rid].get("status") == "invited":
                require(records[rid].get("scope") == record["scope"], f"{key}: invitation scope does not match decision")
        if record["outcome"] == "radar":
            require(all(record.get("revisit", {}).get(x) for x in ("trigger", "source", "fallback_date")), f"{key}: radar requires observable trigger, source and fallback date")
        if record["outcome"] == "targeted_research":
            require(record.get("research_question") and record.get("next_source"), f"{key}: targeted research needs a named fact and bounded next source")
        if record["outcome"] == "hold":
            require(record.get("blocker"), f"{key}: hold needs decisive blocker")
        if record["outcome"] == "exclude_scope":
            require(record.get("exclusion_scope") and record.get("exclusion_claim") in deps, f"{key}: exclusion needs scope and claim dependency")
            exclusion = records[record["exclusion_claim"]]
            require(kinds[record["exclusion_claim"]] == "claims" and exclusion.get("classification") == "fact" and exclusion.get("scope") == record["exclusion_scope"], f"{key}: exclusion cannot exceed the established fact scope or rely on unknown legal status")
        if record["outcome"] == "relationship_development":
            require(record.get("fit_reason") and record.get("internal_check"), f"{key}: relationship development needs fit and concrete internal check")
    return True


def policy(state):
    return digest(state["manifest"]["policy"])


def validate_context(supplied, result=None):
    require(supplied.get("public_safe") is True and supplied.get("availability") in {"supplied", "mock", "unavailable", "not_supplied"}, "Context must be explicitly safe and have declared availability")
    originals = supplied.get("records", [])
    require(isinstance(originals, list) and len({x.get("id") for x in originals}) == len(originals), "Original context IDs must be unique")
    for row in originals:
        require(all(row.get(k) for k in ("id", "statement", "source", "observed_at", "event_date", "status")) and isinstance(row.get("limits"), str), "Original context needs identity, attribution, observed/event date or unknown, status and limits")
    if result is not None:
        require(result.get("availability") == supplied["availability"] and isinstance(result.get("records"), list), "Context result may not invent retrieval availability")
        ids = {x["id"] for x in originals}
        require(len({x.get("id") for x in result["records"]}) == len(result["records"]), "Context extraction IDs must be unique")
        for row in result["records"]:
            require(all(row.get(k) for k in ("id", "statement", "source_ids", "observed_at", "event_date", "status")) and isinstance(row.get("limits"), str), "Context extraction lacks identity/provenance/date/status/limits")
            require(set(row["source_ids"]) <= ids, "Context extraction references missing original notes")


def context_projection(state, ids):
    records, _, _ = index_records(state["cases"])
    keys = set().union(*(closure(state["cases"], key) for key in ids)) if ids else set()
    refs = {records[key]["context_ref"] for key in keys if records[key].get("context_ref")}
    m = state["manifest"]
    extractions = [x for x in (m.get("context_result") or {}).get("records", []) if x["id"] in refs]
    originals = {sid for x in extractions for sid in x["source_ids"]}
    return {"availability": m["context_input"]["availability"], "extractions": extractions, "originals": [x for x in m["context_input"].get("records", []) if x["id"] in originals]}


def add_correction(state, event):
    owner = event.get("owner")
    require(owner in {"prospect-finder", "funding-reviewer", "tracker-reviewer", "context-researcher"}, "Correction owner must be an author role")
    require(event.get("message") and event.get("origin_event") and event.get("target_id") and event.get("fingerprint"), "Correction needs origin event, exact message and version-bound target")
    target = event["target_id"]
    expected = digest(state["manifest"]["context_input"]) if target == "context" else finding_fp(state, target)
    require(expected == event["fingerprint"], "Correction targets a stale or unknown artifact")
    if owner == "prospect-finder":
        require(event.get("public_safe") is True and event.get("host_approved") is True, "Finder recovery requires an explicitly host-approved public gap")
        require(target == "discovery", "Public retry must bind current public discovery")
    safe = {k: copy.deepcopy(v) for k, v in event.items()}
    safe.update({"id": event.get("id", "correction-" + digest(event)[:16]), "status": "open", "created_at": now(), "audience": "public" if owner == "prospect-finder" else "authorized_owner"})
    if owner != "prospect-finder":
        fallback = state["proposals"] if target == "reconciliation" else state["manifest"]["context_input"] if target == "context" else index_records(state["cases"])[0].get(target, state["cases"])
        safe["prior_artifact"] = copy.deepcopy(next((p for p in state["proposals"]["proposals"] if p["id"] == target), fallback))
    safe["affected_versions"] = copy.deepcopy(event.get("finding", {}).get("affected_versions", {target: event["fingerprint"]}))
    corrections = state["manifest"].setdefault("corrections", [])
    existing = next((x for x in corrections if x["id"] == safe["id"]), None)
    if existing:
        require(all(existing.get(k) == safe.get(k) for k in ("owner", "target_id", "fingerprint", "message", "origin_event")), "Correction ID already records a different request")
        return
    corrections.append(safe)


def correct(run, path):
    run = run_path(run)
    state = load(run)
    add_correction(state, read(path))
    commit(run, state)
    return status(run)


def update_context(run, path):
    run = run_path(run)
    state = load(run)
    supplied = read(path)
    validate_context(supplied)
    old_ids = {x["id"] for x in state["manifest"]["context_input"]["records"]}
    new_ids = {x["id"] for x in supplied["records"]}
    require(old_ids <= new_ids, "Retain original note IDs and mark withdrawal/correction explicitly; do not delete provenance")
    state["manifest"].update({"context_input": supplied, "context_pending": True})
    commit(run, state)
    return status(run)


def correction_packet(state, role):
    rows = [x for x in state["manifest"].get("corrections", []) if x["owner"] == role and x["status"] == "open"]
    if role == "prospect-finder":
        return [{k: x[k] for k in ("id", "message", "target_id", "fingerprint", "status")} for x in rows if x["audience"] == "public"]
    return rows


def project_tracker_envelopes(run, state, inputs, ids):
    """Every envelope follows the same selection boundary as the case records."""
    selected = set(ids)
    allowed = set().union(*(closure(state["cases"], key) for key in ids)) if ids else set()
    allowed |= {p["id"] for p in state["proposals"]["proposals"] if p["decision_id"] in selected}
    scope = {d["decision_id"] for d in state["proposals"].get("dispositions", [])}
    if scope and scope <= selected:
        allowed.add("reconciliation")
    def relevant(finding):
        versions = finding.get("affected_versions", {})
        if not versions or not set(versions) <= allowed:
            return False
        try:
            return all(finding_fp(state, key) == fp for key, fp in versions.items())
        except Blocked:
            return False
    projected = []
    for event in events(run, "reviews.jsonl"):
        if event["role"] != "reconciliation-reviewer" or event["verdict"] == "pass":
            continue
        findings = [copy.deepcopy(f) for f in event.get("findings", []) if relevant(f)]
        if findings:
            projected.append({"role": event["role"], "target_id": event["target_id"], "fingerprint": event["fingerprint"], "verdict": event["verdict"], "findings": findings, "audit_ref": {"agent_id": event["agent_id"], "recorded_at": event["recorded_at"]}})
    inputs["correction_findings"] = projected
    for field in ("corrections", "corrections_to_verify"):
        rows = []
        for row in inputs.get(field, []):
            if not set(row.get("affected_versions", {row["target_id"]: row["fingerprint"]})) <= allowed:
                continue
            item = copy.deepcopy(row)
            prior = item.get("prior_artifact", {})
            if "proposals" in prior:
                item["prior_artifact"] = {key: [x for x in prior.get(key, []) if x["decision_id"] in selected] for key in ("proposals", "dispositions")}
            rows.append(item)
        inputs[field] = rows
    approvals = {}
    for event in inputs.get("source_approvals", []):
        item = {key: event[key] for key in ("gate", "target_id", "decision", "mode", "reply_origin", "attribution", "observed_at", "host_event_ref", "fingerprint", "policy", "recorded_at") if key in event}
        item["reply"] = event.get("quote", event["reply"])
        item["displayed_scope"] = decisions(state["cases"])[event["target_id"]]["scope"]
        item["raw_reply_audit_ref"] = event["host_event_ref"]
        approvals[event["target_id"]] = item
    inputs["source_approvals"] = list(approvals.values())


def blocking_corrections(state, target, gate="source"):
    ds = decisions(state["cases"])
    proposals = {p["id"]: p for p in state["proposals"]["proposals"]}
    did = proposals[target]["decision_id"] if target in proposals else target
    records = index_records(state["cases"])[0]
    blocked = []
    for row in state["manifest"].get("corrections", []):
        if row["status"] == "verified" or row["owner"] == "prospect-finder":
            continue
        if gate == "source" and row["owner"] == "tracker-reviewer":
            continue
        matches = False
        for affected in row.get("affected_versions", {row["target_id"]: row["fingerprint"]}):
            matches |= affected in {target, did, "result_scope", "reconciliation"}
            if affected in proposals:
                matches |= proposals[affected]["decision_id"] == did
            if affected in records and did in ds:
                matches |= affected in closure(state["cases"], did)
            if affected == "context" and did in ds:
                matches |= bool(context_projection(state, [did])["originals"])
            for retirement in state["manifest"].get("retirements", []):
                matches |= affected == retirement["decision_id"] and did in retirement.get("superseded_by", [])
        if matches:
            blocked.append(row)
    return blocked


def resolve_corrections(state, packet, output):
    expected = {x["id"] for x in packet["inputs"].get("corrections", [])}
    resolutions = output.get("correction_resolutions", [])
    require({x.get("id") for x in resolutions} == expected and len(resolutions) == len(expected), "Owner must address every delivered correction exactly once")
    for resolution in resolutions:
        require(resolution.get("disposition") in {"addressed", "hold", "superseded"} and resolution.get("reason"), "Correction resolution needs disposition and reason")
        row = next(x for x in state["manifest"]["corrections"] if x["id"] == resolution["id"])
        row.update({"status": "awaiting_verification" if resolution["disposition"] != "hold" else "held", "owner_response": resolution, "responded_at": now()})


def verify_corrections(state, role, output):
    for verification in output.get("correction_verifications", []):
        row = next((x for x in state["manifest"].get("corrections", []) if x["id"] == verification.get("id")), None)
        require(row and row["status"] == "awaiting_verification", "Unknown or unsubmitted correction verification")
        expected_role = {"prospect-finder": "coverage-reviewer", "funding-reviewer": "qualification-reviewer", "tracker-reviewer": "reconciliation-reviewer", "context-researcher": "source-checker"}[row["owner"]]
        require(role == expected_role and verification.get("evidence"), "Correction requires its fresh responsible checker and evidence")
        target = verification.get("target_id")
        require(verification.get("fingerprint") == finding_fp(state, target), "Correction verification is stale")
        require(any(r["target_id"] == target and r["verdict"] == "pass" for r in output["reviews"]), "Correction closure needs a matching current passed review")
        finding = row.get("finding")
        if finding and finding["severity"] == "material":
            affected = set(row["affected_versions"])
            current = index_records(state["cases"])[0]
            for retired in state["manifest"].get("retirements", []):
                if retired["decision_id"] in affected:
                    affected.remove(retired["decision_id"])
                    affected.update(retired.get("superseded_by", []))
            if role == "qualification-reviewer":
                decision_targets = affected & set(decisions(state["cases"]))
                require(decision_targets <= {r["target_id"] for r in output["reviews"] if r["verdict"] == "pass"}, "Material correction verification omitted an affected decision")
            versions = {key: finding_fp(state, key) for key in affected if key in current or key in {"discovery", "result_scope", "reconciliation"} or key in {p["id"] for p in state["proposals"]["proposals"]}}
            state["manifest"].setdefault("finding_resolutions", {})[finding["id"]] = {"affected_versions": versions, "verification": verification, "recorded_at": now()}
        row.update({"status": "verified", "verification": verification, "verified_at": now()})


def material_fp(state, target):
    """Bind only supplied context records actually relied on by this target."""
    bundle, m = state["cases"], state["manifest"]
    records, _, _ = index_records(bundle)
    refs = {records[x]["context_ref"] for x in closure(bundle, target) if records[x].get("context_ref")}
    output = {x["id"]: x for x in (m.get("context_result") or {}).get("records", [])}
    supplied = {x["id"]: x for x in m["context_input"].get("records", [])}
    context = {}
    for ref in refs:
        require(ref in output, f"Missing material context record: {ref}")
        record = output[ref]
        require(record.get("source_ids"), f"{ref}: supplied context needs original source IDs")
        require(set(record["source_ids"]) <= set(supplied), f"{ref}: context source missing")
        context[ref] = {"record": record, "sources": {key: supplied[key] for key in record["source_ids"]}, "availability": m["context_input"]["availability"]}
    return digest({"record": fingerprint(bundle, target), "context": context})


def target_fp(state, role, target):
    if role == "coverage-reviewer":
        return digest({"need": state["manifest"]["public_need"], "discovery": state["discovery"]})
    if role == "reconciliation-reviewer":
        if target == "reconciliation":
            return digest({"result": {k: state["proposals"].get(k, []) for k in ("proposals", "dispositions")}, "tracker": state["manifest"]["tracker"], "decisions": {x["decision_id"]: material_fp(state, x["decision_id"]) for x in state["proposals"].get("dispositions", [])}})
        proposal = next((p for p in state["proposals"]["proposals"] if p["id"] == target), None)
        require(proposal, f"Unknown proposal {target}")
        return digest({"proposal": proposal, "tracker": state["manifest"]["tracker"], "decision": material_fp(state, proposal["decision_id"])})
    if target == "result_scope":
        return digest({"discovery": state["discovery"], "need": state["manifest"]["public_need"], "cases": {c["id"]: c["funder"] for c in state["cases"]["cases"]}, "decisions": {key: material_fp(state, key) for key in decisions(state["cases"])}, "closeout": state["cases"].get("closeout")})
    return material_fp(state, target)


def reviewed(run, state, role, target):
    mode = "fixture" if state["manifest"]["fixture"] else "actual"
    matching = [r for r in events(run, "reviews.jsonl") if r["role"] == role and r["target_id"] == target and r["fingerprint"] == target_fp(state, role, target) and r["policy"] == policy(state) and r.get("mode") == mode]
    return bool(matching and matching[-1]["verdict"] == "pass")


def panel_fingerprint(state):
    m = state["manifest"]
    return digest({"cases": state["cases"], "policy": policy(state), "context_input": m["context_input"], "context_result": m["context_result"]})


def prior_ids(manifest):
    return {x["agent_id"] for x in manifest["invocations"] + manifest.get("panel_invocations", [])}


def remaining_budget(manifest, role=None):
    cfg, calls = manifest["policy"], manifest["invocations"]
    routine = [x for x in calls if x.get("budget_class", "routine") == "routine"]
    repairs = [x for x in calls if x.get("budget_class") == "panel_repair"]
    panel_effort = manifest.get("panel_effort", {})
    opens = sum(x["usage"]["open_attempts"] for x in calls) + sum(x.get("open_attempts", 0) for x in panel_effort.values())
    queries = sum(x["usage"]["queries"] for x in calls) + sum(x.get("queries", 0) for x in panel_effort.values())
    result = {"routine_calls": max(0, cfg["routine_invocations"] - len(routine)), "total_calls": max(0, cfg["council"]["maximum_total_invocations"] - len(calls) - len(manifest.get("panel_invocations", []))), "panel_repair_calls": max(0, cfg["council"]["repair_invocations"] - len(repairs)), "shared_open_attempts": max(0, cfg["total_source_open_attempts"] - opens), "shared_queries": max(0, cfg["discovery"]["total_queries"] + cfg["qualification"]["queries"] + cfg["verification"]["queries"] - queries)}
    if role:
        stage = {"prospect-finder": "discovery", "coverage-reviewer": "coverage", "context-researcher": "context", "funding-reviewer": "qualification", "source-checker": "verification"}.get(role)
        used = [x for x in calls if x["role"] == role]
        limit = cfg.get(stage, {})
        result["role_open_attempts"] = max(0, min(result["shared_open_attempts"], limit.get("total_opens", limit.get("opens", 0)) - sum(x["usage"]["open_attempts"] for x in used)))
        result["role_queries"] = max(0, min(result["shared_queries"], limit.get("total_queries", limit.get("queries", 0)) - sum(x["usage"]["queries"] for x in used)))
    return result


def panel_current(state):
    manifest = state["manifest"]
    if not manifest["panel_required"]:
        return True
    panel = manifest.get("panel") or {}
    return panel.get("completed") is True and panel.get("fingerprint") == panel_fingerprint(state)


def gate_current(run, state, gate, target):
    role = "qualification-reviewer" if gate in {"source", "manager"} else "reconciliation-reviewer"
    fp = target_fp(state, role, target)
    matching = [e for e in events(run, "human-decisions.jsonl") if e["gate"] == gate and e["target_id"] == target and e["fingerprint"] == fp and e["policy"] == policy(state)]
    passed = {"source": "evidence_matches", "tracker": "accept", "manager": "approve"}[gate]
    return bool(matching and matching[-1]["decision"] == passed and (state["manifest"]["fixture"] or matching[-1]["mode"] == "real"))


def gate_state(run, state, gate, target):
    role = "reconciliation-reviewer" if gate == "tracker" else "qualification-reviewer"
    relevant = [e for e in events(run, "human-decisions.jsonl") if e["gate"] == gate and e["target_id"] == target]
    current = [e for e in relevant if e["fingerprint"] == target_fp(state, role, target) and e["policy"] == policy(state) and e["mode"] == ("fixture" if state["manifest"]["fixture"] else "real")]
    return current[-1]["decision"] if current else "stale" if relevant else "pending"


def source_ready(run, state, target):
    records, _, kinds = index_records(state["cases"])
    targets = [x for x in closure(state["cases"], target) if kinds[x] == "claims" and records[x]["classification"] != "unknown"]
    return all(reviewed(run, state, "source-checker", key) for key in targets)


def source_passed(run, state, target):
    return whole_result_current(run, state) and panel_current(state) and source_ready(run, state, target) and reviewed(run, state, "qualification-reviewer", target) and not open_findings(run, state, target) and not blocking_corrections(state, target) and gate_current(run, state, "source", target)


def whole_result_current(run, state):
    return reviewed(run, state, "coverage-reviewer", "discovery") and reviewed(run, state, "qualification-reviewer", "result_scope")


def finding_fp(state, target):
    role = "coverage-reviewer" if target == "discovery" else "reconciliation-reviewer" if target == "reconciliation" or target in {p["id"] for p in state["proposals"]["proposals"]} else "qualification-reviewer"
    return target_fp(state, role, target)


def validate_findings(state, review, history=()):
    for finding in review["findings"]:
        require(isinstance(finding, dict) and all(finding.get(k) for k in ("id", "requirement", "evidence_or_reproducer", "owner", "affected_versions")), "Finding needs identity, requirement, evidence, owner and affected versions")
        require(finding.get("severity") in {"material", "minor"} and finding.get("disposition") in {"open", "resolved", "accepted_minor"}, "Invalid finding lifecycle")
        require(not (finding["severity"] == "material" and finding["disposition"] == "open" and review["verdict"] == "pass"), "Pass contradicts an open material finding")
        versions = finding["affected_versions"]
        previous = [old for event in history for old in event.get("findings", []) if old.get("id") == finding["id"]]
        if previous:
            issued = previous[0]
            require(finding["requirement"] == issued["requirement"] and finding["owner"] == issued["owner"], "Finding ID belongs to another requirement or owner")
            if any(old["severity"] == "material" for old in previous):
                require(finding["severity"] == "material", "Issued material finding cannot be downgraded")
                required_targets = set().union(*(set(old["affected_versions"]) for old in previous if old["severity"] == "material"))
                for retired in state["manifest"].get("retirements", []):
                    if retired["decision_id"] in required_targets:
                        required_targets.remove(retired["decision_id"])
                        required_targets.update(retired.get("superseded_by", []))
                require(required_targets <= set(versions), "Material finding update dropped an affected target")
        require(isinstance(versions, dict) and all(finding_fp(state, key) == fp for key, fp in versions.items()), "Finding affected version is stale or unknown")
        require(isinstance(finding.get("residual_dissent"), str), "Finding must preserve explicit dissent text, including empty")
        if finding["disposition"] == "resolved":
            verification = finding.get("verification", {})
            require(verification.get("versions") == versions and verification.get("method") and verification.get("evidence"), "Resolved finding needs verification against every current affected version")
        if finding["severity"] == "material":
            require(finding["disposition"] != "accepted_minor", "Material finding cannot be waived as minor")
            require(review["verdict"] != "pass" or finding["disposition"] == "resolved", "Pass contradicts an open material finding")


def open_findings(run, state, target, gate="source"):
    latest = {}
    for review in events(run, "reviews.jsonl"):
        for finding in review.get("findings", []):
            if finding.get("id"):
                latest[finding["id"]] = {**finding, "review_role": review["role"]}
    result = []
    for finding in latest.values():
        if gate == "source" and finding.get("owner") == "tracker-reviewer" and finding["review_role"] == "reconciliation-reviewer":
            continue
        resolved = state["manifest"].get("finding_resolutions", {}).get(finding["id"])
        if resolved:
            try:
                if all(finding_fp(state, key) == fp for key, fp in resolved["affected_versions"].items()):
                    continue
            except Blocked:
                pass
        if finding.get("severity") == "material" and finding.get("disposition") != "resolved":
            for key, fp in finding.get("affected_versions", {}).items():
                if key in {target, "result_scope", "reconciliation", "discovery"}:
                    try:
                        if finding_fp(state, key) == fp:
                            result.append(finding)
                            break
                    except Blocked:
                        pass
    return result


def selection(state, selected=None):
    ids = list(decisions(state["cases"])) if not selected else selected
    require(set(ids) <= set(decisions(state["cases"])), "Unknown decision selection")
    return ids


def eligible_bundle(state, ids):
    bundle = copy.deepcopy(state["cases"])
    wanted = set().union(*(closure(state["cases"], key) for key in ids)) if ids else set()
    for case in bundle["cases"]:
        for kind in COLLECTIONS:
            case[kind] = [record for record in case.get(kind, []) if record["id"] in wanted and (kind != "decisions" or record["id"] in ids)]
    bundle["cases"] = [c for c in bundle["cases"] if any(c[k] for k in COLLECTIONS)]
    bundle["shared_evidence"] = [record for record in bundle.get("shared_evidence", []) if record["id"] in wanted]
    return bundle


def prerequisites(run, state, role, ids, budget_class="routine"):
    require(role in ROLES, "Unknown role")
    m = state["manifest"]
    require(not m.get("usage_blocker"), m.get("usage_blocker", ""))
    remaining = remaining_budget(m, role)
    require(remaining["total_calls"] > 0, "Total invocation ceiling reached")
    if budget_class == "panel_repair":
        require(m["panel_required"] and m.get("panel") and not panel_current(state) and role in {"source-checker", "funding-reviewer"} and remaining["panel_repair_calls"] > 0, "Panel repair invocation unavailable")
    else:
        require(budget_class == "routine" and remaining["routine_calls"] > 0, "Routine invocation ceiling reached")
    prior = sum(x["role"] == role and x.get("budget_class", "routine") == "routine" for x in m["invocations"])
    limit = m["policy"]["discovery"]["expansion_rounds"] if role == "prospect-finder" else m["policy"]["correction_cycles"]
    require(budget_class == "panel_repair" or prior <= limit, f"{role}: invocation/correction ceiling reached; hold unresolved work")
    require(m["capabilities"].get("fresh_agents") is True or m["fixture"], "Blocked: host has not declared fresh-agent dispatch capability")
    if role != "prospect-finder":
        require(state["discovery"]["batches"], "Discovery output is pending")
    if role in {"context-researcher", "funding-reviewer"}:
        require(reviewed(run, state, "coverage-reviewer", "discovery"), "Current coverage review is pending or failed")
    if role == "funding-reviewer":
        require(m["context_result"] is not None, "Context stage is pending (record unavailable/not supplied explicitly)")
        require(not m.get("context_pending"), "Changed original context awaits a fresh context extraction")
    if role in {"source-checker", "qualification-reviewer", "tracker-reviewer", "reconciliation-reviewer"}:
        validate_bundle(state["cases"])
        require(ids or role == "qualification-reviewer" and state["cases"].get("closeout"), "No decisions available for this stage")
    if role == "qualification-reviewer":
        require(reviewed(run, state, "coverage-reviewer", "discovery"), "Reopened discovery needs current coverage review")
        require(all(source_ready(run, state, key) for key in ids), "Independent decisive source checks are pending or stale")
    if role == "tracker-reviewer":
        require(panel_current(state), "Required council is unresolved or stale")
        bad = [key for key in ids if not source_passed(run, state, key)]
        require(not bad, f"Current evidence decisions are required for: {', '.join(bad)}")
    if role == "reconciliation-reviewer":
        validate_proposals(run, state)
        require(state["proposals"].get("dispositions"), "No reconciliation dispositions to review")


def contract(role):
    common = {"usage": {"queries": 0, "open_attempts": 0}, "limits": []}
    templates = {
        "prospect-finder": {"queries": [], "source_clusters": [], "candidates": [], "unverified_leads": [], "gaps": [], "limits": []},
        "context-researcher": {"availability": "not_supplied", "records": [], "limits": []},
        "funding-reviewer": {"need": "copy exact need from packet", "cases": []},
        "tracker-reviewer": {"input_scope": [], "proposals": [], "dispositions": []},
    }
    schema = read(ROOT / "schemas/run-v2.schema.json")
    kind = {"prospect-finder": "discovery", "context-researcher": "context", "funding-reviewer": "bundle", "tracker-reviewer": "proposals"}.get(role)
    output = {"type": "object", "required": ["result", "usage", "limits"] if kind else ["reviews", "usage", "limits"], "properties": {"usage": {"$ref": "#/$defs/usage"}, "limits": {"type": "array", "items": {"type": "string"}}}}
    output["properties"].update({"result": {"$ref": "#/$defs/" + kind}} if kind else {"reviews": {"type": "array", "items": {"$ref": "#/$defs/review"}}})
    correction_field = "correction_resolutions" if kind else "correction_verifications"
    output["properties"][correction_field] = {"type": "array", "items": {"$ref": "#/$defs/correction_resolution" if kind else "#/$defs/correction_verification"}}
    if role == "source-checker":
        output["properties"]["panel_repair_verification"] = {"$ref": "#/$defs/panel_repair_verification"}
    needed = {}
    def include(value):
        if isinstance(value, dict):
            if "$ref" in value:
                name = value["$ref"].split("/")[-1]
                if name not in needed:
                    needed[name] = schema["$defs"][name]
                    include(needed[name])
            for child in value.values():
                include(child)
        elif isinstance(value, list):
            for child in value:
                include(child)
    include(output)
    output.update({"$schema": schema["$schema"], "$defs": needed})
    template = {"result": templates[role], **common} if kind else {"reviews": [], **common}
    template[correction_field] = []
    return {"template": template, "json_schema": output, "instruction": "Write only the output object matching this schema. All required evidence/dependency/patch fields are described here. Never claim an unperformed open or human decision. No expected test answers are included."}


def prepare(run, role, selected=None, budget_class="routine", no_retrieval_reason=None):
    run = run_path(run)
    state = load(run)
    ids = selection(state, selected)
    if role == "tracker-reviewer" and selected is None:
        ids = [key for key in ids if source_passed(run, state, key)]
    if role == "reconciliation-reviewer":
        ids = [x["decision_id"] for x in state["proposals"].get("dispositions", [])]
    prerequisites(run, state, role, ids, budget_class)
    m = state["manifest"]
    slot = inside(ROOT / "work/active" / role, ROOT / "work/active")
    require(not (slot / "packet.json").exists() and not (slot / "output.json").exists(), "Role slot occupied; ingest it or use abandon to archive and clear it")
    inputs, targets = {}, {}
    if role in {"prospect-finder", "coverage-reviewer"}:
        inputs = {"need": m["public_need"], "discovery": state["discovery"]}
        if role == "coverage-reviewer":
            targets = {"discovery": target_fp(state, role, "discovery")}
    elif role == "context-researcher":
        inputs = {"need": m["public_need"], "discovery": state["discovery"], "supplied_context": m["context_input"]}
    elif role == "funding-reviewer":
        inputs = {"need": m["public_need"], "discovery": state["discovery"], "context": m["context_result"], "cases": state["cases"]}
        inputs["supplied_context"] = m["context_input"]
        inputs["discovery_fingerprint"] = target_fp(state, "coverage-reviewer", "discovery")
    elif role in {"source-checker", "qualification-reviewer"}:
        inputs = {"need": m["public_need"], "discovery": state["discovery"], "context": m["context_result"], "cases": state["cases"], "selected_decisions": ids}
        records, _, kinds = index_records(state["cases"])
        targets = {key: target_fp(state, role, key) for key in ids}
        if role == "source-checker":
            claims = set().union(*(closure(state["cases"], key) for key in ids))
            targets = {key: target_fp(state, role, key) for key in sorted(claims) if kinds[key] == "claims" and records[key]["classification"] != "unknown"}
        else:
            targets["result_scope"] = target_fp(state, role, "result_scope")
            inputs["source_checks"] = [r for r in events(run, "reviews.jsonl") if r["role"] == "source-checker" and r["target_id"] in records and r["fingerprint"] == material_fp(state, r["target_id"])]
        inputs["supplied_context"] = context_projection(state, list(decisions(state["cases"])))
        inputs["decision_fingerprints"] = {key: material_fp(state, key) for key in decisions(state["cases"])}
        inputs["result_scope_fingerprint"] = target_fp(state, "qualification-reviewer", "result_scope")
    else:
        inputs = {"cases": eligible_bundle(state, ids), "tracker": m["tracker"], "decisions": ids,
                  "source_approvals": [e for e in events(run, "human-decisions.jsonl") if e["gate"] == "source" and e["target_id"] in ids and e["fingerprint"] == material_fp(state, e["target_id"]) and e["decision"] == "evidence_matches" and gate_current(run, state, "source", e["target_id"])]}
        inputs["supplied_context"] = context_projection(state, ids)
        inputs["prior_reconciliation"] = state["proposals"]
        inputs["decision_fingerprints"] = {key: material_fp(state, key) for key in ids}
        inputs["tracker_fingerprint"] = digest(m["tracker"])
        if role == "reconciliation-reviewer":
            inputs["proposals"] = {k: state["proposals"].get(k, []) for k in ("proposals", "dispositions")}
            targets = {"reconciliation": target_fp(state, role, "reconciliation")}
    # Correction findings are role-scoped; Finder sees only public coverage findings.
    review_role = {"prospect-finder": "coverage-reviewer", "funding-reviewer": "qualification-reviewer", "tracker-reviewer": "reconciliation-reviewer"}.get(role)
    if review_role:
        inputs["correction_findings"] = [e for e in events(run, "reviews.jsonl") if e["role"] == review_role and e["verdict"] != "pass"]
        if role == "funding-reviewer":
            inputs["correction_findings"] += [e for e in events(run, "reviews.jsonl") if e["role"] == "source-checker" and e["verdict"] != "pass"]
    inputs["corrections"] = correction_packet(state, role)
    if m.get("fixture_public_sources"):
        require(m["fixture"] is True, "Offline public sources require a fixture run")
        if role in {"prospect-finder", "coverage-reviewer", "context-researcher", "funding-reviewer", "source-checker"}:
            inputs["fixture_public_sources"] = m["fixture_public_sources"]
    if role in {"tracker-reviewer", "reconciliation-reviewer"}:
        pids = {p["id"] for p in state["proposals"]["proposals"] if p["decision_id"] in ids}
        inputs["prior_reconciliation"] = {"proposals": [p for p in state["proposals"]["proposals"] if p["decision_id"] in ids], "dispositions": [d for d in state["proposals"].get("dispositions", []) if d["decision_id"] in ids]}
        inputs["corrections"] = [x for x in inputs["corrections"] if x["target_id"] in set(ids) | pids | {"reconciliation"}]
        inputs["source_approvals"] = list({e["target_id"]: e for e in inputs["source_approvals"]}.values())
    if budget_class == "panel_repair":
        roles = {x["agent_id"]: x["role"] for x in m.get("panel_invocations", [])}
        inputs["panel_repair"] = {"from_fingerprint": m["panel"]["original_fingerprint"], "current_fingerprint": panel_fingerprint(state), "material_finding_ids": m["panel"]["material_finding_ids"], "affected_decision_scope": m["panel"]["frozen_decision_ids"], "original_reports": [{"agent_id": key, "role": roles[key], "report_fingerprint": report["fingerprint"], "text": report["text"]} for key, report in m["panel"]["reports"].items()], "instruction": "Use the exact original findings, evidence, scope and rationale in these immutable reports. Check the current cases against them. If a listed finding cannot be located or its scope is unclear, hold the repair instead of inventing its meaning."}
        require(inputs["panel_repair"]["material_finding_ids"] and any(x["role"] == "final_synthesis" for x in inputs["panel_repair"]["original_reports"]), "Panel repair requires recorded material findings and the original final synthesis report")
    if role in {"coverage-reviewer", "source-checker", "qualification-reviewer", "reconciliation-reviewer"}:
        owner = {"coverage-reviewer": "prospect-finder", "source-checker": "context-researcher", "qualification-reviewer": "funding-reviewer", "reconciliation-reviewer": "tracker-reviewer"}[role]
        inputs["corrections_to_verify"] = [x for x in m.get("corrections", []) if x["status"] == "awaiting_verification" and x["owner"] == owner and (role != "reconciliation-reviewer" or x["target_id"] in set(ids) | pids | {"reconciliation"})]
    if role in {"tracker-reviewer", "reconciliation-reviewer"}:
        project_tracker_envelopes(run, state, inputs, ids)
    budget = remaining_budget(m, role)
    if role == "source-checker":
        public = {x for target in targets for x in closure(state["cases"], target) if kinds[x] == "evidence" and records[x]["retrieval"] != "supplied"}
        require(budget["role_open_attempts"] >= len({records[key]["locator"] for key in public}), "Insufficient remaining source-open budget for required fresh checks")
        require(not no_retrieval_reason or not public, "Required fresh public source checks cannot be waived as no-retrieval")
    if role == "prospect-finder":
        require(budget["role_queries"] > 0 and budget["role_open_attempts"] > 0, "Discovery has no remaining query/open budget")
    packet = {"run": str(run.relative_to(ROOT)), "role": role, "fixture": m["fixture"], "policy": m["policy"], "prepared_at": now(),
              "remaining_budget": budget, "budget_class": budget_class, "no_retrieval_reason": no_retrieval_reason,
              "inputs": inputs, "input_fingerprint": digest(inputs), "targets": targets, "output_contract": contract(role),
              "dispatch": {"required": "actual fresh agent", "status": "prepared_only", "output": f"work/active/{role}/output.json", "permissions": "instruction-based unless host separately verifies enforcement"}}
    if role == "source-checker":
        # Expose the same exact source identity that ingestion enforces. A prose
        # reminder alone left models guessing where fixture paths belonged.
        canonical = {key: records[key]["locator"] for target in targets
                     for key in closure(state["cases"], target) if kinds[key] == "evidence"}
        check = packet["output_contract"]["json_schema"]["$defs"]["check"]
        check["properties"]["evidence_id"]["enum"] = sorted(canonical)
        check["allOf"] = [
            {"if": {"properties": {"evidence_id": {"const": key}}},
             "then": {"properties": {"locator": {"const": locator}}}}
            for key, locator in sorted(canonical.items())
        ]
    slot.mkdir(parents=True, exist_ok=True)
    (slot / "packet.json").write_text(json.dumps(packet, indent=2, ensure_ascii=False) + "\n")
    return {"status": "prepared_only", "packet": str(slot / "packet.json"), "output": str(slot / "output.json"), "input_fingerprint": packet["input_fingerprint"], "packet_fingerprint": digest(packet)}


def check_usage(manifest, role, usage, budget_class="routine"):
    require(set(usage) >= {"queries", "open_attempts"}, "Invocation must report query and source-open attempts, including failures")
    require(all(isinstance(usage[k], int) and usage[k] >= 0 for k in ("queries", "open_attempts")), "Usage must be nonnegative integers")
    inv = manifest["invocations"]
    cfg = manifest["policy"]
    available = remaining_budget(manifest, role)
    require(available["panel_repair_calls" if budget_class == "panel_repair" else "routine_calls"] > 0 and available["total_calls"] > 0, "Invocation ceiling reached")
    require(usage["open_attempts"] <= available["shared_open_attempts"] and usage["queries"] <= available["shared_queries"], "Shared research attempt ceiling reached")
    stage = {"prospect-finder": "discovery", "coverage-reviewer": "coverage", "context-researcher": "context", "funding-reviewer": "qualification", "source-checker": "verification"}.get(role)
    if stage:
        previous = [x for x in inv if x["role"] == role]
        ceiling = cfg[stage]
        open_limit = ceiling.get("total_opens", ceiling.get("opens", 0))
        query_limit = ceiling.get("total_queries", ceiling.get("queries", 0))
        require(sum(x["usage"]["open_attempts"] for x in previous) + usage["open_attempts"] <= open_limit, f"{stage} open ceiling reached")
        require(sum(x["usage"]["queries"] for x in previous) + usage["queries"] <= query_limit, f"{stage} query ceiling reached")
        if role == "prospect-finder":
            require(len(previous) <= ceiling["expansion_rounds"], "Discovery expansion ceiling reached")
            prefix = "initial" if not previous else "expansion"
            require(usage["queries"] <= ceiling[prefix + "_queries"] and usage["open_attempts"] <= ceiling[prefix + "_opens"], "Discovery round ceiling reached")
    else:
        require(usage["queries"] == usage["open_attempts"] == 0, f"{role} has no retrieval budget; return evidence issues to the owner/source checker")
    if role != "prospect-finder" and budget_class == "routine":
        require(sum(x["role"] == role and x.get("budget_class", "routine") == "routine" for x in inv) <= cfg["correction_cycles"], f"{role}: correction ceiling reached; hold unresolved work")


def validate_proposals(run, state):
    ds = decisions(state["cases"])
    tracker = state["manifest"]["tracker"]
    rows = {r["Row ID"]: r for r in tracker["rows"]}
    dispositions = state["proposals"].get("dispositions", [])
    scoped = [d.get("decision_id") for d in dispositions]
    require(len(set(scoped)) == len(scoped), "Duplicate reconciliation disposition")
    proposals_by_id = {p["id"]: p for p in state["proposals"]["proposals"]}
    for item in dispositions:
        did = item.get("decision_id")
        valid_source = gate_current(run, state, "source", did) and source_ready(run, state, did) and whole_result_current(run, state) if item.get("kind") == "hold" and did in ds else did in ds and source_passed(run, state, did)
        require(valid_source, f"{did}: disposition source decision is pending/stale")
        require(item.get("decision_fingerprint") == material_fp(state, did) and item.get("tracker_fingerprint") == digest(tracker), f"{did}: stale disposition version")
        require(item.get("kind") in {"proposal", "unchanged", "hold"} and item.get("reason"), "Disposition needs kind and reason")
        if item["kind"] == "proposal":
            p = proposals_by_id.get(item.get("proposal_id"))
            require(p and p["decision_id"] == did, "Disposition must reference its matching proposal")
        elif item["kind"] == "unchanged":
            require(item.get("row_id") in rows, "Unchanged disposition needs an existing row")
            require(all(rows[item["row_id"]].get(f) == ds[did][f] for f in ("Action", "Why Review")), "Unchanged row disagrees with owner Action/Why Review")
        else:
            require(item.get("question") and item.get("owner") in {"funding-reviewer", "tracker-reviewer"}, "Held conflict needs exact question and responsible owner")
    require({d["proposal_id"] for d in dispositions if d["kind"] == "proposal"} == set(proposals_by_id), "Every proposal needs exactly one disposition")
    seen, targets = set(), set()
    for p in state["proposals"]["proposals"]:
        require(p.get("id") and p["id"] not in seen, "Missing/duplicate proposal ID")
        seen.add(p["id"])
        did = p.get("decision_id")
        require(did in ds and source_passed(run, state, did), f"{p['id']}: source decision is pending/stale")
        require(p.get("decision_fingerprint") == material_fp(state, did), f"{p['id']}: stale decision fingerprint")
        require(p.get("tracker_fingerprint") == digest(tracker), f"{p['id']}: stale tracker snapshot")
        require(p.get("Action") == ds[did]["Action"] and p.get("Why Review") == ds[did]["Why Review"], f"{p['id']}: Funding Reviewer owns exact Action and Why Review")
        require(p.get("kind") in {"Add", "Update"} and p.get("match_basis"), f"{p['id']}: kind and identity match basis required")
        require(did not in targets, f"{p['id']}: duplicate proposal for decision")
        target = p.get("target_row_id") if p["kind"] == "Update" else "new:" + did
        require(target and target not in targets, f"{p['id']}: missing/duplicate target")
        targets.add(target)
        targets.add(did)
        require(p["kind"] != "Update" or target in rows, f"{p['id']}: Update target does not exist")
        changes = p.get("changes")
        require(isinstance(changes, dict) and changes, f"{p['id']}: empty field changes")
        for field, change in changes.items():
            require(isinstance(change, dict) and set(change) >= {"old", "new", "reason", "decision_refs"} and change["reason"], f"{p['id']}/{field}: incomplete patch")
            require(did in change["decision_refs"], f"{p['id']}/{field}: missing source decision reference")
            require(change["old"] != change["new"], f"{p['id']}/{field}: empty change")
            expected = rows[target].get(field) if p["kind"] == "Update" else None
            require(change["old"] == expected, f"{p['id']}/{field}: old value does not match snapshot")
            if field in {"Action", "Why Review"}:
                require(change["new"] == ds[did][field], f"{p['id']}/{field}: substantive text changed")
            if p["kind"] == "Update" and field in HISTORY:
                approved = ds[did].get("historical_corrections", {}).get(field)
                require(approved and approved.get("old") == change["old"] and approved.get("new") == change["new"] and approved.get("supersession_reason") and approved.get("claim_id") in closure(state["cases"], did), f"{p['id']}/{field}: historical facts require Funding Reviewer supersession with evidence")
        after = dict(rows[target]) if p["kind"] == "Update" else {}
        after.update({k: v["new"] for k, v in changes.items()})
        require(all(after.get(f) == ds[did][f] for f in ("Action", "Why Review")), f"{p['id']}: resulting row must preserve current Action and Why Review")
    return True


def merge_reconciliation(run, state, result, ids):
    require(set(result.get("input_scope", [])) == set(ids) and len(result.get("input_scope", [])) == len(ids), "Reconciliation output must bind exact selected input scope")
    dispositions = result.get("dispositions", [])
    require({d.get("decision_id") for d in dispositions} == set(ids) and len(dispositions) == len(ids), "Each selected decision requires exactly one disposition")
    existing = state["proposals"]
    ds = decisions(state["cases"])
    retained = [d for d in existing.get("dispositions", []) if d["decision_id"] not in ids and d["decision_id"] in ds and d.get("decision_fingerprint") == material_fp(state, d["decision_id"]) and d.get("tracker_fingerprint") == digest(state["manifest"]["tracker"]) and (source_passed(run, state, d["decision_id"]) or d["kind"] == "hold")]
    keep = {d["decision_id"] for d in retained}
    obsolete = existing.get("obsolete", []) + [{"collection": key, "record": value, "reason": "Replaced or stale reconciliation disposition", "at": now()} for key in ("proposals", "dispositions") for value in existing.get(key, []) if value["decision_id"] not in keep]
    candidate = {"proposals": [p for p in existing["proposals"] if p["decision_id"] in keep] + result.get("proposals", []), "dispositions": retained + dispositions, "obsolete": obsolete}
    state["proposals"] = candidate
    validate_proposals(run, state)
    for item in dispositions:
        if item["kind"] == "hold":
            add_correction(state, {"owner": item["owner"], "target_id": item["decision_id"], "fingerprint": item["decision_fingerprint"], "message": item["question"], "origin_event": "reconciliation-disposition:" + digest(item)})


def _ingest(run, role, invocation_path, retry_rejected=None):
    run = run_path(run)
    state = load(run)
    m = state["manifest"]
    slot = inside(ROOT / "work/active" / role, ROOT / "work/active")
    packet = read(inside(slot / "packet.json", ROOT / "work/active"))
    output = read(inside(slot / "output.json", ROOT / "work/active"))
    invocation = read(invocation_path)
    require(packet["run"] == str(run.relative_to(ROOT)) and packet["role"] == role, "Packet belongs to another run/role")
    require(invocation.get("agent_id") and invocation.get("fresh") is True and invocation.get("dispatch_ref") and invocation.get("completed_at"), "Host invocation receipt needs fresh agent_id, dispatch_ref, completed_at")
    require(invocation.get("mode") == ("fixture" if m["fixture"] else "actual"), "Invocation mode does not match run; fixture execution cannot complete a real run")
    previous = next((x for x in m["invocations"] if x["agent_id"] == invocation["agent_id"]), None)
    budget_state = state
    if retry_rejected is not None:
        require(isinstance(retry_rejected, str) and retry_rejected.strip(), "Rejected revalidation requires a reason")
        require(previous and previous.get("disposition") == "rejected" and previous.get("role") == role,
                "Only a recorded rejected invocation can be revalidated")
        require(previous.get("packet_fingerprint") == digest(packet) and previous.get("output_fingerprint") == digest(output),
                "Revalidation requires the unchanged rejected packet and output")
        receipt_fields = ("agent_id", "fresh", "mode", "dispatch_ref", "completed_at", "packet_fingerprint")
        require(all(previous.get(k) == invocation.get(k) for k in receipt_fields) and
                previous.get("budget_class", "routine") == invocation.get("budget_class", "routine") and
                previous.get("usage") == output.get("usage"), "Revalidation requires the original receipt and usage")
        # The already charged invocation is checked once, then retained in place.
        budget_state = copy.deepcopy(state)
        budget_state["manifest"]["invocations"] = [x for x in budget_state["manifest"]["invocations"] if x["agent_id"] != invocation["agent_id"]]
    else:
        require(invocation["agent_id"] not in prior_ids(m), "Agent identity was reused; a fresh invocation is required")
    require(invocation.get("packet_fingerprint") == digest(packet), "Invocation does not bind the exact prepared packet")
    require(packet["policy"] == m["policy"], "Prepared policy is stale")
    if "fixture_public_sources" in packet["inputs"]:
        require(m["fixture"] is True and packet["inputs"]["fixture_public_sources"] == m.get("fixture_public_sources"),
                "Prepared fixture sources are stale or attached to a real run")
    ids = packet["inputs"].get("selected_decisions", packet["inputs"].get("decisions", selection(state)))
    budget_class = packet.get("budget_class", "routine")
    require(invocation.get("budget_class", "routine") == budget_class, "Invocation budget class does not match prepared packet")
    prerequisites(run, budget_state, role, ids, budget_class)
    for target, fp in packet["targets"].items():
        require(target_fp(state, role, target) == fp, f"Prepared target is stale: {target}")
    # Owners also bind actual inputs, including context/need/snapshot, before replacement.
    if "need" in packet["inputs"]:
        require(packet["inputs"]["need"] == m["public_need"], "Prepared need is stale")
    if "tracker" in packet["inputs"]:
        require(packet["inputs"]["tracker"] == m["tracker"], "Prepared tracker is stale")
    if "discovery" in packet["inputs"]:
        require(packet["inputs"]["discovery"] == state["discovery"], "Prepared discovery is stale")
    if role == "funding-reviewer":
        require(packet["inputs"]["cases"] == state["cases"] and packet["inputs"]["context"] == m["context_result"], "Prepared qualification input is stale")
    usage = output.get("usage", {})
    check_usage(budget_state["manifest"], role, usage, budget_class)
    require(not packet.get("no_retrieval_reason") or usage == {"queries": 0, "open_attempts": 0}, "No-retrieval correction reported retrieval work")
    reviews = []
    if role == "prospect-finder":
        result = output["result"]
        require(all(isinstance(result.get(k), list) for k in ("queries", "source_clusters", "candidates", "unverified_leads", "gaps", "limits")), "Discovery requires query/source/candidate/lead/gap/limit ledgers")
        require(len(result["queries"]) <= usage["queries"], "Discovery query ledger exceeds reported attempts")
        for candidate in result["candidates"]:
            require(candidate.get("id") and candidate.get("funder") and candidate.get("evidence_basis") in BASES and candidate.get("source_refs"), "Candidate needs identity, basis and source references")
        state["discovery"]["batches"].append({"batch": len(state["discovery"]["batches"]) + 1, "frozen_at": now(), "result": result, "invocation": invocation["agent_id"]})
    elif role == "context-researcher":
        result = output["result"]
        validate_context(m["context_input"], result)
        m["context_result"] = result
        m["context_pending"] = False
    elif role == "funding-reviewer":
        bundle = output["result"]
        require(bundle["need"] == m["public_need"], "Funding Reviewer cannot alter the public need")
        validate_bundle(bundle)
        if not decisions(bundle):
            closeout = bundle.get("closeout", {})
            require(closeout.get("outcome") == "bounded_no_result" and closeout.get("reason") and closeout.get("limits") and closeout.get("discovery_fingerprint") == target_fp(state, "coverage-reviewer", "discovery"), "Empty qualification needs explicit bounded no-result closeout and current discovery scope")
        retire_missing(state, bundle)
        state["cases"] = bundle
        for key in index_records(bundle)[0]:
            material_fp(state, key)
    elif role == "tracker-reviewer":
        merge_reconciliation(run, state, output["result"], ids)
    else:
        reviews = output.get("reviews")
        require(isinstance(reviews, list) and {x.get("target_id") for x in reviews} == set(packet["targets"]) and len(reviews) == len(packet["targets"]), "Review must address each exact prepared target once")
        records, _, kinds = index_records(state["cases"])
        for review in reviews:
            key = review["target_id"]
            require(review.get("fingerprint") == packet["targets"][key], f"{key}: review fingerprint mismatch")
            require(review.get("verdict") in {"pass", "needs_correction", "hold"} and isinstance(review.get("findings"), list), f"{key}: invalid review")
            validate_findings(state, review, events(run, "reviews.jsonl") + reviews)
            if role == "source-checker" and review["verdict"] == "pass":
                expected = {x for x in closure(state["cases"], key) if kinds[x] == "evidence"}
                opened = {x.get("evidence_id"): x for x in review.get("checked_sources", [])}
                require(expected <= set(opened), f"{key}: independent check omitted decisive evidence")
                for eid in expected:
                    check = opened[eid]
                    protected = records[eid].get("retrieval") == "supplied"
                    require(check.get("retrieval") == ("supplied" if protected else "success") and check.get("opened_at") and check.get("supported_scope") and check.get("observation") and check.get("locator") == records[eid]["locator"], f"{key}: failed/cache/unopened source cannot pass current independent verification")
            review.update({"role": role, "policy": policy(state), "input_fingerprint": packet["input_fingerprint"], "agent_id": invocation["agent_id"], "recorded_at": now(), "mode": invocation["mode"], "limits": review.get("limits", []) + output.get("limits", [])})
        if role == "source-checker":
            attempts = {source_resource(check.get("locator", "")) for review in reviews for check in review.get("checked_sources", []) if check.get("retrieval") in {"success", "failed"}}
            require(usage["open_attempts"] >= len(attempts), "Source checks exceed reported independent open attempts")
        for review in reviews:
            for finding in review["findings"]:
                if finding["disposition"] == "open" and (finding["severity"] == "material" or review["verdict"] != "pass") and finding["owner"] in {"funding-reviewer", "tracker-reviewer", "context-researcher"}:
                    state["manifest"].get("finding_resolutions", {}).pop(finding["id"], None)
                    target = next(iter(finding["affected_versions"]))
                    add_correction(state, {"owner": finding["owner"], "target_id": target, "fingerprint": finding["affected_versions"][target], "message": finding["evidence_or_reproducer"], "finding": finding, "origin_event": "finding:" + finding["id"] + ":" + invocation["agent_id"]})
        verify_corrections(state, role, output)
    if role in {"prospect-finder", "context-researcher", "funding-reviewer", "tracker-reviewer"}:
        resolve_corrections(state, packet, output)
    receipt = {**invocation, "role": role, "budget_class": budget_class, "usage": usage, "recorded_at": now(), "output_fingerprint": digest(output), "disposition": "ingested", "state_fingerprint": panel_fingerprint(state)}
    if output.get("panel_repair_verification"):
        require(budget_class == "panel_repair" and role == "source-checker", "Only fresh panel repair checker can report repair verification")
        receipt["panel_repair_verification"] = output["panel_repair_verification"]
    if retry_rejected is not None:
        receipt["revalidation"] = {"reason": retry_rejected, "recorded_at": now(), "previous_receipt": previous}
        m["invocations"][m["invocations"].index(previous)] = receipt
    else:
        m["invocations"].append(receipt)
    archive = inside(run / "revisions" / f"invocation-{len(m['invocations']):03d}-{digest(packet)[:12]}.json", run)
    archive.parent.mkdir(exist_ok=True)
    archive.write_text(json.dumps({"packet": packet, "output": output, "receipt": receipt}, indent=2, ensure_ascii=False) + "\n")
    commit(run, state, review_events=reviews, clear_slot=role, packet=packet)
    return status(run)


def ingest(run, role, invocation_path, retry_rejected=None):
    """Rejected observed attempts still consume invocation/retrieval budgets."""
    try:
        return _ingest(run, role, invocation_path, retry_rejected)
    except (Blocked, KeyError, TypeError, OSError, json.JSONDecodeError) as failure:
        if (run_path(run) / "pending-commit.json").exists():
            raise Blocked("Commit interrupted after recording intended state; use recover to finish, without re-dispatch") from failure
        try:
            run = run_path(run)
            state = load(run)
            m = state["manifest"]
            slot = inside(ROOT / "work/active" / role, ROOT / "work/active")
            packet, output, receipt = read(slot / "packet.json"), read(slot / "output.json"), read(invocation_path)
            usage = output.get("usage", {})
            attributable = (receipt.get("agent_id") and receipt.get("dispatch_ref") and receipt.get("completed_at") and
                            receipt.get("fresh") is True and receipt.get("mode") == ("fixture" if m["fixture"] else "actual") and
                            receipt.get("packet_fingerprint") == digest(packet) and packet.get("run") == str(run.relative_to(ROOT)) and
                            receipt["agent_id"] not in prior_ids(m))
            if attributable:
                usage_valid = all(isinstance(usage.get(k), int) and usage[k] >= 0 for k in ("queries", "open_attempts"))
                receipt.update({"role": role, "budget_class": packet.get("budget_class", "routine"), "usage": usage if usage_valid else {"queries": 0, "open_attempts": 0}, "usage_unreported": not usage_valid, "recorded_at": now(), "output_fingerprint": digest(output), "disposition": "rejected", "reason": str(failure)})
                m["invocations"].append(receipt)
                if not usage_valid:
                    m["usage_blocker"] = "Observed invocation did not report usable counts; host must account for it before more dispatch."
                store(run, "manifest.json", m)
                archive = run / "revisions" / f"rejected-{len(m['invocations']):03d}-{digest(packet)[:12]}.json"
                archive.parent.mkdir(exist_ok=True)
                archive.write_text(json.dumps({"packet": packet, "output": output, "receipt": receipt}, indent=2) + "\n")
        except (Blocked, KeyError, TypeError, OSError, json.JSONDecodeError):
            pass
        raise failure


def human(run, event_path):
    run = run_path(run)
    state = load(run)
    raw = read(event_path)
    require(raw.get("mode") == ("fixture" if state["manifest"]["fixture"] else "real"), "Fixture human events never complete a real gate")
    interactive = state["manifest"].get("review_mode") == "interactive"
    if interactive:
        require(raw.get("reply_origin") == "user", "Interactive demo requires an observed user reply; scripted replies are not allowed")
    for field in ("reply", "attribution", "host_event_ref", "observed_at"):
        require(isinstance(raw.get(field), str) and raw[field].strip(), f"Human record needs actual host-observed {field}")
    mappings = raw.get("mappings")
    require(mappings is None or isinstance(mappings, list) and mappings, "Explicit mapping must be nonempty")
    records, seen = [], set()
    for mapping in mappings if mappings is not None else [raw]:
        event = {**{k: v for k, v in raw.items() if k != "mappings"}, **mapping, "reply": raw["reply"]}
        if interactive:
            require(event.get("reply_origin") == "user", "A mapped demo decision cannot substitute a scripted reply")
        gate, target = event.get("gate"), event.get("target_id")
        require((gate, target) not in seen, "Duplicate human mapping target")
        seen.add((gate, target))
        choices = {"source": {"evidence_matches", "needs_correction", "hold", "pending"}, "tracker": {"accept", "hold", "needs_correction", "pending"}, "manager": {"approve", "decline", "hold", "pending"}}
        require(gate in choices and event.get("decision") in choices[gate] and event.get("displayed_scope"), "Invalid gate/decision or missing displayed scope")
        role = "reconciliation-reviewer" if gate == "tracker" else "qualification-reviewer"
        require(event.get("fingerprint") == target_fp(state, role, target), "Human decision applies to a stale or different displayed version")
        positive = event["decision"] in {"evidence_matches", "accept", "approve"}
        if mappings is not None:
            quote = mapping.get("quote", "")
            start = raw["reply"].find(quote) if quote else -1
            end = start + len(quote)
            require(start >= 0 and mapping.get("reason") and mapping.get("interpretation") in {"explicit_unconditional", "pending_ambiguity"}, "Host mapping needs exact quoted span, reason and explicit interpretation")
            require((start == 0 or raw["reply"][:start].rstrip().endswith(tuple(".;!?\n"))) and (end == len(raw["reply"]) or quote.rstrip().endswith(tuple(".;!?\n")) or raw["reply"][end:].lstrip().startswith(tuple(".;!?\n"))), "Mapping must quote the complete relevant clause, not trim away a condition")
            if positive:
                require(mapping["interpretation"] == "explicit_unconditional" and not re.search(r"\b(if|unless|until|provided|conditional|otherwise|not|cannot|pending|after|once)\b", quote, re.I), "Conditional, negated or ambiguous mapping cannot approve")
                label = mapping.get("target_label", target)
                names = {target}
                if gate != "tracker":
                    names.add(next(c["funder"]["name"] for c in state["cases"]["cases"] if target in {d["id"] for d in c.get("decisions", [])}))
                require(label in names and label in quote, "Mapped positive reply must identify the actual target by ID or funder name")
                mentions = re.compile(r"(?<!\w)" + re.escape(label) + r"(?!\w)")
                require(len(mentions.findall(raw["reply"])) == len(mentions.findall(quote)), "Mapped approval omits another clause about this target; record pending until conflict is resolved")
        elif positive:
            label = {"source": "evidence matches", "tracker": "accept", "manager": "approve"}[gate]
            normalized = raw["reply"].strip().casefold()
            normalized = normalized[:-1] if normalized.endswith(".") else normalized
            require(normalized == label, "Ambiguous reply cannot pass the exact-label shortcut; use explicit host mappings or pending")
        if positive:
            require(panel_current(state), "Required council is unresolved or stale")
            review_target = "reconciliation" if gate == "tracker" else target
            require(reviewed(run, state, role, review_target), f"{target}: current {role} pass is required")
            require(not open_findings(run, state, target, gate), "Unresolved material finding blocks this decision")
            require(not blocking_corrections(state, target, gate), "Delivered correction awaits owner response and current fresh verification")
            if gate == "source":
                require(whole_result_current(run, state) and source_ready(run, state, target), f"{target}: whole-result review or decisive source checks are missing/stale")
            if gate == "tracker":
                validate_proposals(run, state)
            if gate == "manager":
                require(source_passed(run, state, target), "Manager brief requires current evidence gate")
        if event["decision"] == "needs_correction":
            owner = event.get("correction_owner", "funding-reviewer" if gate == "source" else "tracker-reviewer")
            add_correction(state, {"owner": owner, "target_id": target, "fingerprint": event["fingerprint"], "message": event.get("quote", raw["reply"]), "origin_event": raw["host_event_ref"]})
        event.update({"policy": policy(state), "recorded_at": now(), "provenance_limit": "Host-observed attribution/mapping; structure cannot prove human intent, authorship or source opening."})
        records.append(event)
    commit(run, state, human_events=records)
    return status(run)


def refresh_usage_blocker(manifest):
    unknown = [x["agent_id"] for x in manifest["invocations"] if x.get("usage_unreported")]
    unknown += [key for key, value in manifest.get("panel_effort", {}).items() if value.get("usage_unreported")]
    if unknown:
        manifest["usage_blocker"] = "Unreported usage requires audited reconciliation: " + ", ".join(unknown)
    else:
        manifest.pop("usage_blocker", None)


def usage_reconcile(run, path):
    run = run_path(run)
    state = load(run)
    event = read(path)
    require(event.get("target_id") and event.get("reason") and event.get("host_event_ref"), "Usage reconciliation needs target, reason and actual host event")
    counts = event.get("usage", {})
    require(all(isinstance(counts.get(k), int) and counts[k] >= 0 for k in ("queries", "open_attempts")), "Usage reconciliation needs nonnegative actual counts")
    m = state["manifest"]
    target = next((x for x in m["invocations"] if x["agent_id"] == event["target_id"]), None)
    if target is not None:
        require(target.get("usage_unreported"), "Known usage cannot be silently rewritten")
        target.update({"usage": counts, "usage_unreported": False})
    else:
        target = m.get("panel_effort", {}).get(event["target_id"])
        require(target and target.get("usage_unreported"), "Unknown/unreconcilable usage target")
        target.update({**counts, "usage_unreported": False})
    m.setdefault("usage_reconciliations", []).append({**event, "recorded_at": now()})
    refresh_usage_blocker(m)
    commit(run, state)
    return status(run)


def panel(run, reason=None, complete=None, record=None):
    run = run_path(run)
    state = load(run)
    m = state["manifest"]
    current = panel_fingerprint(state)
    if not complete and not record:
        require(reason, "Panel requires a trigger reason")
        m["panel_required"] = True
        m["panel"] = {"reason": reason, "fingerprint": current, "original_fingerprint": current, "episode_id": "panel-" + digest({"time": now(), "scope": current})[:16], "required_at": now(), "completed": False,
                      "frozen_need": copy.deepcopy(m["public_need"]), "frozen_policy": policy(state), "frozen_decision_ids": sorted(decisions(state["cases"])), "reports": {}, "material_finding_ids": []}
        commit(run, state)
        return status(run)
    require(m["panel_required"] and m.get("panel"), "Record panel trigger before any receipt")
    episode = m["panel"]
    receipt = read(complete or record)
    steps = receipt.get("invocations", [])
    require(isinstance(steps, list), "Panel invocations must be an array")
    archive = inside(run / "revisions" / ("panel-receipt-" + digest(receipt) + ".json"), run)
    archive.parent.mkdir(exist_ok=True)
    archive.write_text(json.dumps(receipt, indent=2) + "\n")
    errors = []
    ordinary_ids = {x["agent_id"] for x in m["invocations"]}
    known = {x["agent_id"]: x for x in m.get("panel_invocations", [])}
    for step in steps:
        aid = step.get("agent_id")
        attributable = aid and step.get("dispatch_ref") and step.get("completed_at") and step.get("fresh") is True and step.get("mode") == ("fixture" if m["fixture"] else "actual")
        if not attributable:
            errors.append("Panel step lacks attributable fresh invocation provenance")
            continue
        if aid in ordinary_ids or aid in known and (known[aid]["episode_id"] != episode["episode_id"] or known[aid]["step_fingerprint"] != digest(step)):
            errors.append("Panel reused an author/member identity or rewrote its receipt")
            continue
        if aid not in known:
            saved = {**step, "episode_id": episode["episode_id"], "step_fingerprint": digest(step), "recorded_at": now()}
            m.setdefault("panel_invocations", []).append(saved)
            known[aid] = saved
        try:
            report = inside(run / step.get("report_path", ""), run)
            require(report.is_file() and report.read_text().strip(), "Council report is missing/empty")
            snapshot = {"path": str(report.relative_to(run)), "fingerprint": digest(report.read_text()), "text": report.read_text()}
            prior = episode["reports"].get(aid)
            require(not prior or prior == snapshot, "Previously recorded panel report changed")
            episode["reports"][aid] = snapshot
        except (Blocked, OSError) as exc:
            errors.append(str(exc))
    effort_id = receipt.get("attempt_id", episode["episode_id"])
    effort = m.setdefault("panel_effort", {}).setdefault(effort_id, {"open_attempts": 0, "queries": 0, "episode_id": episode["episode_id"]})
    require(effort["episode_id"] == episode["episode_id"], "Effort ID belongs to another panel")
    counts = {"open_attempts": receipt.get("additional_open_attempts"), "queries": receipt.get("additional_queries", 0)}
    valid_counts = all(isinstance(v, int) and v >= 0 for v in counts.values())
    if valid_counts:
        for key, value in counts.items():
            effort[key] = max(effort[key], value)
        effort["usage_unreported"] = False
    else:
        effort["usage_unreported"] = True
        errors.append("Panel usage is incomplete; known identities remain counted")
    episode["material_finding_ids"] = sorted(set(episode["material_finding_ids"]) | set(receipt.get("material_finding_ids", [])))
    if receipt.get("unresolved_material_findings", 0):
        episode["repair_required"] = True
    episode.update({"last_receipt": str(archive.relative_to(run)), "last_attempt_at": now(), "completed": False})
    refresh_usage_blocker(m)
    commit(run, state)  # Account observed effort before evaluating completion.
    if record:
        return {**status(run), "panel_attempt_errors": errors}
    try:
        require(not errors, "; ".join(errors))
        cfg = m["policy"]["council"]
        expected = ["member"] * cfg["members"] + ["synthesis"] + ["adversarial"] * cfg["adversarial_reviewers"] + ["final_synthesis"]
        require([x.get("role") for x in steps] == expected and len({x["agent_id"] for x in steps}) == len(steps), "Council needs independent members, synthesis, fresh adversarial reviews, different final synthesis in order")
        original = episode["original_fingerprint"]
        require(receipt.get("fingerprint") == original and all(x.get("packet_fingerprint") == original for x in steps), "Council packet is stale or does not bind the original frozen scope")
        members = [x["agent_id"] for x in steps[:cfg["members"]]]
        synth = steps[cfg["members"]]["agent_id"]
        adversarial = [x["agent_id"] for x in steps[cfg["members"] + 1:-1]]
        for step in steps:
            expected_peers = [] if step["role"] == "member" else members if step["role"] == "synthesis" else members + [synth] if step["role"] == "adversarial" else members + [synth] + adversarial
            require(set(step.get("received_reports", [])) == set(expected_peers), "Panel report handoff contains missing or forbidden peers")
        require(receipt.get("unresolved_material_findings") == 0 and receipt.get("resolution") and isinstance(receipt.get("dissent"), list), "Council completion needs resolved material findings, reasoned resolution and preserved dissent")
        if current != original or episode.get("repair_required"):
            repair = receipt.get("repair", {})
            require(repair.get("from_fingerprint") == original and repair.get("to_fingerprint") == current, "Changed panel scope needs a bound limited repair receipt")
            require(m["public_need"] == episode["frozen_need"] and policy(state) == episode["frozen_policy"] and sorted(decisions(state["cases"])) == episode["frozen_decision_ids"], "Panel repair cannot replace need, policy or decision set; new whole-task panel required")
            ids = repair.get("invocation_ids", [])
            recorded = [x for x in m["invocations"] if x["agent_id"] in ids]
            require(len(ids) == len(set(ids)) == len(recorded) == 3 and [x["agent_id"] for x in recorded] == ids and [x["role"] for x in recorded] == ["source-checker", "funding-reviewer", "source-checker"] and all(x.get("budget_class") == "panel_repair" and x["disposition"] == "ingested" for x in recorded), "Repair requires three ordered actual fresh evidence/owner/verification ingests")
            require(recorded[0]["state_fingerprint"] == original and recorded[1]["state_fingerprint"] == recorded[2]["state_fingerprint"] == current, "Repair invocations do not bind original and revised artifacts")
            verification = recorded[2].get("panel_repair_verification", {})
            require(verification.get("from_fingerprint") == original and verification.get("to_fingerprint") == current and verification.get("remaining_material_findings") == 0 and verification.get("reason") and set(verification.get("verified_findings", [])) >= set(episode["material_finding_ids"]), "Fresh repair verification must close all original material findings against revised scope")
            require(all(source_ready(run, state, key) for key in decisions(state["cases"])), "Repaired material sources remain unchecked")
        used_calls = len(m["invocations"]) + len(m.get("panel_invocations", []))
        used_opens = sum(x["usage"]["open_attempts"] for x in m["invocations"]) + sum(x["open_attempts"] for x in m.get("panel_effort", {}).values())
        used_queries = sum(x["usage"]["queries"] for x in m["invocations"]) + sum(x["queries"] for x in m.get("panel_effort", {}).values())
        require(used_calls <= cfg["maximum_total_invocations"] and used_opens <= m["policy"]["total_source_open_attempts"] and used_queries <= m["policy"]["discovery"]["total_queries"] + m["policy"]["qualification"]["queries"] + m["policy"]["verification"]["queries"], "Observed council work exceeded shared budget; completion held")
        require(not m.get("usage_blocker"), "Unknown usage must be reconciled")
        episode.update({"completed": True, "fingerprint": current, "receipt": receipt, "completed_at": now(), "failure": None})
    except Blocked as exc:
        episode["failure"] = str(exc)
        commit(run, state)
        raise
    commit(run, state)
    return status(run)


def validate(run, stage=None):
    state = load(run)
    require(state["cases"]["need"] == state["manifest"]["public_need"], "Cases and host public need differ")
    validate_bundle(state["cases"])
    if stage:
        role = {"source": "qualification-reviewer", "tracker": "tracker-reviewer", "acceptance": "reconciliation-reviewer"}.get(stage, stage)
        prerequisites(run_path(run), state, role, selection(state))
    if state["proposals"]["proposals"]:
        validate_proposals(run_path(run), state)
    return {"valid": True, "note": "Structural/dependency validation only; source truth and host/human provenance require review."}


def status(run):
    run = run_path(run)
    state = load(run)
    result = {"mode": "fixture" if state["manifest"]["fixture"] else "real", "review_mode": state["manifest"].get("review_mode", "scripted" if state["manifest"]["fixture"] else "interactive"), "dispatch": "host-managed; preparation is not execution", "invocations_recorded": len(state["manifest"]["invocations"]), "council_invocations_recorded": len(state["manifest"].get("panel_invocations", [])), "decisions": [], "proposals": []}
    result["remaining_budget"] = remaining_budget(state["manifest"])
    result["usage_blocker"] = state["manifest"].get("usage_blocker")
    ds = decisions(state["cases"])
    recon_review = bool(state["proposals"].get("dispositions")) and reviewed(run, state, "reconciliation-reviewer", "reconciliation")
    held = {d["decision_id"]: d for d in state["proposals"].get("dispositions", []) if d["kind"] == "hold" and d["decision_id"] in ds and d["decision_fingerprint"] == material_fp(state, d["decision_id"]) and d["tracker_fingerprint"] == digest(state["manifest"]["tracker"]) and recon_review and whole_result_current(run, state) and source_ready(run, state, d["decision_id"]) and reviewed(run, state, "qualification-reviewer", d["decision_id"]) and gate_current(run, state, "source", d["decision_id"]) and not open_findings(run, state, d["decision_id"], "tracker")}
    result["reviewed_holds"] = [{"decision_id": key, "owner": item["owner"], "question": item["question"], "reason": item["reason"], "resume": f"prepare {run.relative_to(ROOT)} {item['owner']}"} for key, item in held.items()]
    for key, dec in ds.items():
        ready = source_ready(run, state, key)
        checked = reviewed(run, state, "qualification-reviewer", key)
        passed = source_passed(run, state, key)
        choice = gate_state(run, state, "source", key)
        corrections = blocking_corrections(state, key)
        result["decisions"].append({"id": key, "name": next(c["funder"]["name"] for c in state["cases"]["cases"] if dec in c.get("decisions", [])), "outcome": dec["outcome"], "source_checks_current": ready, "qualification_current": checked, "evidence_gate_current": passed, "human_evidence_decision": choice, "next": "held by Researcher" if choice == "hold" else "owner correction or fresh correction verification: " + ", ".join(sorted({x['owner'] for x in corrections})) if corrections else "Funding Reviewer correction" if choice == "needs_correction" else "reconciliation" if passed else "human evidence decision" if ready and checked else "qualification review" if ready else "source check"})
        if key in held:
            result["decisions"][-1]["next"] = f"held conflict for {held[key]['owner']}: {held[key]['question']}"
    for p in state["proposals"]["proposals"]:
        current = p.get("decision_fingerprint") == material_fp(state, p["decision_id"]) and p.get("tracker_fingerprint") == digest(state["manifest"]["tracker"]) and source_passed(run, state, p["decision_id"])
        result["proposals"].append({"id": p["id"], "kind": p["kind"], "current": current, "review_current": current and reviewed(run, state, "reconciliation-reviewer", "reconciliation"), "human_tracker_decision": gate_state(run, state, "tracker", p["id"]) if current else "stale", "accepted": current and reviewed(run, state, "reconciliation-reviewer", "reconciliation") and gate_current(run, state, "tracker", p["id"])})
    result["dispositions"] = copy.deepcopy(state["proposals"].get("dispositions", []))
    result["retired_decisions"] = [{"id": r["decision_id"], "reason": r["reason"], "superseded_by": r.get("superseded_by", [])} for r in state["manifest"].get("retirements", [])]
    result["obsolete_proposals"] = state["proposals"].get("obsolete", [])
    result["corrections"] = [{"id": x["id"], "owner": x["owner"], "status": x["status"]} for x in state["manifest"].get("corrections", [])]
    passed = {d["id"] for d in result["decisions"] if d["evidence_gate_current"]}
    covered = {d["decision_id"] for d in result["dispositions"] if d["decision_id"] in ds and d.get("decision_fingerprint") == material_fp(state, d["decision_id"]) and d.get("tracker_fingerprint") == digest(state["manifest"]["tracker"])}
    result["missing_dispositions"] = sorted(passed - covered)
    if not panel_current(state):
        result["next_required"] = "required council completion; human advancement blocked"
    elif not state["discovery"]["batches"]:
        result["next_required"] = "prospect-finder"
    elif not reviewed(run, state, "coverage-reviewer", "discovery"):
        result["next_required"] = "coverage-reviewer (or bounded discovery correction)"
    elif state["manifest"]["context_result"] is None:
        result["next_required"] = "context-researcher"
    elif not ds:
        result["next_required"] = "bounded search complete with no qualified result; no human acceptance or tracker write implied" if state["cases"].get("closeout") and whole_result_current(run, state) else "qualification-reviewer for bounded no-result closeout" if state["cases"].get("closeout") else "funding-reviewer"
        result["bounded_closeout"] = state["cases"].get("closeout")
    elif any(not d["evidence_gate_current"] and d["human_evidence_decision"] != "hold" and d["id"] not in held for d in result["decisions"]):
        result["next_required"] = "complete source checks, qualification review, and explicit human evidence decisions for pending decisions"
    elif all(d["human_evidence_decision"] == "hold" for d in result["decisions"]):
        result["next_required"] = "all evidence decisions held; no reconciliation authorized"
    elif result["missing_dispositions"]:
        result["next_required"] = "tracker-reviewer: missing current dispositions for " + ", ".join(result["missing_dispositions"])
    elif not reviewed(run, state, "reconciliation-reviewer", "reconciliation"):
        result["next_required"] = "fresh reconciliation review of every proposal, unchanged record and held conflict"
    elif any(not p["accepted"] and p["human_tracker_decision"] != "hold" for p in result["proposals"]):
        result["next_required"] = "fresh reconciliation review and explicit human tracker decisions"
    elif held:
        result["next_required"] = "reviewed held ending; unresolved questions remain with their owners: " + "; ".join(f"{item['owner']}: {item['question']}" for item in held.values()) + ". Resume the named owner when the missing evidence or decision is available. No patch acceptance is implied for a hold."
    else:
        result["next_required"] = "all current inputs accounted for: proposed content accepted/held, unchanged records checked, conflicts held as recorded; no live tracker write or Manager approval implied"
    result["limits"] = {"source_truth": "not mechanically proven", "human_events": "host-observed attribution required", "fixture_completion": "never real human completion", "context": state["manifest"]["context_input"]["availability"]}
    return result


def fingerprints(run):
    state = load(run)
    records, _, kinds = index_records(state["cases"])
    return {"policy": policy(state), "tracker": digest(state["manifest"]["tracker"]), "panel": panel_fingerprint(state), "context": digest(state["manifest"]["context_input"]), "discovery": target_fp(state, "coverage-reviewer", "discovery"), "result_scope": target_fp(state, "qualification-reviewer", "result_scope"), "reconciliation": target_fp(state, "reconciliation-reviewer", "reconciliation"),
            "decisions": {key: material_fp(state, key) for key in decisions(state["cases"])},
            "claims": {key: material_fp(state, key) for key in records if kinds[key] == "claims"},
            "proposals": {p["id"]: target_fp(state, "reconciliation-reviewer", p["id"]) for p in state["proposals"]["proposals"]},
            "note": "Audit values for host receipts only; do not put digests in human review prompts."}


def display_row(bundle, case, decision, review_status):
    fields = decision.get("display", {})
    row = {column: fields.get(column, "") for column in COLUMNS}
    row.update({"Prospect ID": decision["id"], "Use Case": bundle["need"].get("title", bundle["need"]["id"]), "Funder": case["funder"]["name"], "Action": decision["Action"], "Why Review": decision["Why Review"], "Evidence basis": decision["evidence_basis"], "Outcome": decision["outcome"], "Strategic value": canonical(decision["strategic_value"]), "Urgency": canonical(decision["urgency"]), "Revisit trigger": decision.get("revisit", {}).get("trigger", ""), "Review status": review_status})
    records, _, kinds = index_records(bundle)
    material = [records[x] for x in closure(bundle, decision["id"])]
    if not row["Source"]:
        row["Source"] = "; ".join(x["locator"] for x in material if "locator" in x)
    if not row["Description & Fit"]:
        row["Description & Fit"] = decision["scope"]
    if not row["Unresolved requirements"]:
        row["Unresolved requirements"] = "; ".join(decision["unknowns"])
    if decision["evidence_basis"] == "verified_current_offer":
        row["Verified support type"] = "Offered support (not an award): " + (row["Verified support type"] or "see current terms")
    return row


def render(run):
    run = run_path(run)
    state = load(run)
    view = status(run)
    folder = inside(run / "views", run)
    folder.mkdir(exist_ok=True)
    rows, by_id = [], {}
    lines = ["# Evidence and next moves", "", "Synthetic fixture run." if state["manifest"]["fixture"] else "Host-recorded run. Preparation alone is not model execution.", "", "After checking these links, do the claims and their limits match? Choose Evidence matches, Needs correction, or Hold.", "", "This decision reviews the evidence record. It does not confirm eligibility, tracker inclusion, or contact."]
    if state["manifest"].get("review_mode") == "interactive":
        lines += ["", "Interactive demo: fictional data, with decisions supplied by the user. Scripted replies are disabled."]
    lines += ["", "## Funding need: " + state["cases"]["need"].get("title", "Unnamed funding need"), "", state["cases"]["need"]["brief"]]
    records, owners, kinds = index_records(state["cases"])
    for case in state["cases"]["cases"]:
        for decision in case.get("decisions", []):
            did = decision["id"]
            item = next(x for x in view["decisions"] if x["id"] == did)
            label = "Evidence matches (fixture)" if item["evidence_gate_current"] and state["manifest"]["fixture"] else "Evidence matches" if item["evidence_gate_current"] else item["human_evidence_decision"].replace("_", " ").capitalize()
            row = display_row(state["cases"], case, decision, label)
            rows.append(row)
            by_id[did] = row
            lines += ["", f"## {case['funder']['name']} · {decision.get('revision', 1)} · {decision['outcome']}", "", f"Scope: {decision['scope']}", "", f"Action: {decision['Action']}", "", f"Why review: {decision['Why Review']}", "", f"Evidence basis: {decision['evidence_basis']}. Review: {label}.", "", f"Sources: {row['Source']}", "", f"Unknowns: {row['Unresolved requirements'] or 'None recorded'}"]
            value, urgency = decision["strategic_value"], decision["urgency"]
            lines += ["", f"Strategic value: {value.get('level', 'unknown')}. Reason: {value['reason']}", f"Urgency: {urgency.get('level', 'unknown')}. Basis: {urgency['basis']}. Date: {urgency.get('date') or 'unknown'}"]
            for field, label_text in (("revisit", "Radar trigger/source/fallback date"), ("research_question", "Research question"), ("next_source", "Bounded next source"), ("blocker", "Hold blocker"), ("exclusion_scope", "Excluded scope only"), ("fit_reason", "Relationship funding fit"), ("internal_check", "Internal next check"), ("funded_precedent", "Funded precedent")):
                if field in decision:
                    value = decision[field]
                    lines += ["", f"{label_text}: " + ("; ".join(f"{k}: {v}" for k, v in value.items()) if isinstance(value, dict) else str(value))]
            for key in sorted(closure(state["cases"], did)):
                record = records[key]
                owner = owners[key]["funder"]["name"] if owners[key] else "Shared record"
                if kinds[key] == "claims":
                    lines += ["", f"Claim for {owner} ({record['classification']}; {record['scope']}): {record['statement']}", f"Limits: {record['limits']}"]
                    evidence_ids = [x for x in closure(state["cases"], key) if kinds[x] == "evidence"]
                    lines += ["Evidence mapping: " + "; ".join(records[x]["locator"] for x in sorted(evidence_ids))]
                    observations = [r for r in events(run, "reviews.jsonl") if r["role"] == "source-checker" and r["target_id"] == key and r["fingerprint"] == material_fp(state, key) and r["policy"] == policy(state) and r["mode"] == ("fixture" if state["manifest"]["fixture"] else "actual")]
                    if observations:
                        checked = observations[-1]
                        lines += [f"Fresh Source Checker review for current claim version {record.get('revision', 1)}: {checked['verdict']}; recorded {checked['recorded_at']}."]
                        for check in checked.get("checked_sources", []):
                            lines += [f"- Independent retrieval: {check['retrieval']}; source: {check['locator']}; opened/attempted: {check['opened_at']}. Observation: {check['observation']}. Supported scope/limits: {check['supported_scope']}."]
                        if checked.get("limits"):
                            lines += ["Fresh checker limits: " + "; ".join(checked["limits"])]
                elif kinds[key] == "evidence":
                    lines += ["", f"Source: {record['locator']}", f"Owner evidence record. Retrieval: {record['retrieval']}; opened/observed: {record['opened_at']}; source date: {record.get('source_date', 'unknown')}; event date: {record.get('event_date', 'unknown')}", f"Passage: {record['passage']}"]
                elif kinds[key] == "opportunities":
                    lines += ["", f"Opportunity for {owner}: {record['name']}; status: {record['status']}; checked: {record.get('status_checked_at', 'unknown')}.", f"Funded purpose: {record.get('funded_purpose', 'unknown')}", f"Canonical terms: {record.get('terms', 'unknown')}", f"Application dates: {record.get('application_dates', 'unknown')}"]
                elif kinds[key] == "funding_examples":
                    lines += ["", f"Funding example for {owner}: recipient {record['recipient']}; activity {record['activity']}; support {record['support_type']}; amount {record.get('amount', 'unknown')}; award date {record.get('award_date', 'unknown')}; project dates {record.get('project_dates', 'unknown')}."]
                elif kinds[key] == "routes":
                    lines += ["", f"Route for {owner}: {record['type']}; status: {record['status']}; scope: {record.get('scope', 'unknown')}"]
                    for edge in record.get("edges", []):
                        lines += [f"- {edge['from']} to {edge['to']}: {edge['status']}; event {edge['event_date']}; observed {edge['observed_at']}; evidence claim: {records[edge['claim_id']]['statement']}"]
            supplied = context_projection(state, [did])
            for original in supplied["originals"]:
                lines += ["", f"Supplied original ({original['source']}, observed {original['observed_at']}, event {original['event_date']}, status {original['status']}): {original['statement']}", f"Supplied limits: {original['limits']}"]
            for extraction in supplied["extractions"]:
                lines += [f"Context extraction ({extraction['status']}): {extraction['statement']}; limits: {extraction['limits']}"]
            for finding in open_findings(run, state, did, "all"):
                lines += ["", f"Open material finding: {finding['requirement']}; {finding['evidence_or_reproducer']}; owner: {finding['owner']}; dissent: {finding.get('residual_dissent', '')}"]
            for correction in state["manifest"].get("corrections", []):
                if correction["target_id"] == did and correction["status"] != "verified":
                    lines += ["", f"Correction ({correction['status']}, {correction['owner']}): {correction['message']}"]
    if state["cases"].get("closeout"):
        closeout = state["cases"]["closeout"]
        lines += ["", "## Bounded no-result closeout", "", closeout["reason"], "Limits: " + "; ".join(closeout["limits"])]
    def write_csv(name, columns, content):
        with (folder / name).open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=columns)
            writer.writeheader()
            writer.writerows(content)
    write_csv("qualified.csv", COLUMNS + EXTRA, rows)
    (folder / "source-review.md").write_text("\n".join(lines) + "\n")
    proposal_rows, patch_lines = [], ["# Proposed tracker changes", "", "Accept this proposed Add or Update, hold it, or request a correction?", "", "Acceptance records proposed content only. No live tracker write is made."]
    if state["manifest"].get("review_mode") == "interactive":
        patch_lines += ["", "Interactive demo: wait for the user's decision on each proposal. These decisions apply only to fictional data."]
    for p in state["proposals"]["proposals"]:
        row = {k: by_id[p["decision_id"]].get(k, "") for k in COLUMNS}
        detail = "; ".join(f"{field}: {change['old']} → {change['new']} ({change['reason']})" for field, change in p["changes"].items())
        row.update({"Proposed change": p["kind"], "Existing row ID": p.get("target_row_id", ""), "Change reason": p["match_basis"], "Field changes": detail})
        proposal_rows.append(row)
        item = next(x for x in view["proposals"] if x["id"] == p["id"])
        patch_lines += ["", f"## {row['Funder']} · {p['kind']}", "", f"Current: {item['current']}; fresh review: {item['review_current']}; accepted: {item['accepted']}", "", f"Action: {p['Action']}", "", f"Why review: {p['Why Review']}"]
        for field, change in p["changes"].items():
            patch_lines += ["", f"{field}", f"- Before: {change['old']}", f"- After: {change['new']}", f"- Reason: {change['reason']}"]
        if p["kind"] == "Update":
            previous = next((r for r in state["manifest"]["tracker"]["rows"] if r["Row ID"] == p["target_row_id"]), {})
            patch_lines += ["", "Retained fields:"] + [f"- {k}: {v}" for k, v in previous.items() if k not in p["changes"]]
    patch_lines += ["", "## Every selected input"]
    for item in state["proposals"].get("dispositions", []):
        name = by_id[item["decision_id"]]["Funder"]
        patch_lines += ["", f"{name}: {item['kind']}; {item['reason']}"]
        if item["kind"] == "unchanged":
            patch_lines += [f"Existing row: {item['row_id']}. No patch acceptance is inferred."]
        if item["kind"] == "hold":
            patch_lines += [f"Question: {item['question']}; owner: {item['owner']}."]
    for item in state["manifest"].get("retirements", []):
        patch_lines += ["", f"Retired decision: {item['decision_id']}; {item['reason']}; successors: {', '.join(item.get('superseded_by', [])) or 'none'}. Prior proposals and approvals remain in history."]
    write_csv("proposed-rows.csv", COLUMNS + ["Proposed change", "Existing row ID", "Change reason", "Field changes"], proposal_rows)
    (folder / "tracker-review.md").write_text("\n".join(patch_lines) + "\n")
    manager = ["# Manager decisions", "", "No approval is inferred and no message is sent."]
    for case in state["cases"]["cases"]:
        for d in case.get("decisions", []):
            if d.get("manager_step"):
                step = d["manager_step"]
                manager += ["", f"## {case['funder']['name']}", "", f"Proposed step: {d['Action']}", f"Exact question: {step.get('question', 'Not supplied')}", f"Route: {step.get('route', 'Not supplied')}", f"Remaining risk: {step.get('risk', 'Not supplied')}", f"Timing: {step.get('timing', 'Unknown')}", f"Evidence: {by_id[d['id']]['Source']}", f"Current Manager approval recorded: {gate_current(run, state, 'manager', d['id'])}"]
    (folder / "manager-review.md").write_text("\n".join(manager) + "\n")
    candidates = ["# Public discovery", ""]
    for batch in state["discovery"]["batches"]:
        candidates += [f"## Frozen batch {batch['batch']}", ""]
        for c in batch["result"]["candidates"]:
            candidates += [f"- {c['funder']}: {c['evidence_basis']}; {', '.join(c['source_refs'])}"]
        candidates += ["", "Limits: " + "; ".join(batch["result"]["limits"]), "Gaps: " + "; ".join(batch["result"]["gaps"]), ""]
    (folder / "candidates.md").write_text("\n".join(candidates))
    (folder / "status.md").write_text("# Run status\n\n" + view["next_required"] + "\n\nMode: " + view["mode"] + ". Invocations recorded: " + str(view["invocations_recorded"]) + ".\n\nNo live tracker edits or outreach.\n")
    return {"views": str(folder), "files": [p.name for p in sorted(folder.iterdir())]}


def abandon(run, role):
    run = run_path(run)
    slot = inside(ROOT / "work/active" / role, ROOT / "work/active")
    packet = read(inside(slot / "packet.json", ROOT / "work/active"))
    require(packet["run"] == str(run.relative_to(ROOT)), "Slot belongs to another run")
    data = {"packet": packet, "abandoned_at": now()}
    if (slot / "output.json").exists():
        data["output"] = read(inside(slot / "output.json", ROOT / "work/active"))
    archive = run / "revisions" / ("abandoned-" + digest(data) + ".json")
    archive.parent.mkdir(exist_ok=True)
    archive.write_text(json.dumps(data, indent=2) + "\n")
    for name in ("packet.json", "output.json"):
        if (slot / name).exists():
            (slot / name).unlink()
    return {"abandoned": role, "archived": str(archive)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("init")
    p.add_argument("run")
    for arg in ("brief", "tracker", "capabilities"):
        p.add_argument("--" + arg, required=True)
    p.add_argument("--context")
    p.add_argument("--date")
    p.add_argument("--fixture", action="store_true")
    p.add_argument("--applicant-id")
    p.add_argument("--need-title")
    for command in ("prepare", "ingest", "abandon"):
        p = sub.add_parser(command)
        p.add_argument("run")
        p.add_argument("role", choices=ROLES)
        if command == "prepare":
            p.add_argument("--decisions")
            p.add_argument("--budget-class", choices=("routine", "panel_repair"), default="routine")
            p.add_argument("--no-retrieval-reason")
        if command == "ingest":
            p.add_argument("--invocation", required=True)
            p.add_argument("--retry-rejected", metavar="REASON", help="Revalidate an unchanged rejected artifact and original receipt without redispatch or double charging")
    p = sub.add_parser("human")
    p.add_argument("run")
    p.add_argument("--event", required=True)
    for command in ("correct", "usage"):
        p = sub.add_parser(command)
        p.add_argument("run")
        p.add_argument("--event", required=True)
    p = sub.add_parser("context")
    p.add_argument("run")
    p.add_argument("--file", required=True)
    p = sub.add_parser("panel")
    p.add_argument("run")
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--reason")
    group.add_argument("--complete")
    group.add_argument("--record")
    for command in ("validate", "render", "status", "fingerprints", "recover"):
        p = sub.add_parser(command)
        p.add_argument("run")
        if command == "validate":
            p.add_argument("--stage")
    for command in ("tracker", "revise-need"):
        p = sub.add_parser(command)
        p.add_argument("run")
        p.add_argument("--file", required=True)
        p.add_argument("--date", default=now()[:10])
        if command == "revise-need":
            p.add_argument("--need-title")
            group = p.add_mutually_exclusive_group()
            group.add_argument("--applicant-id")
            group.add_argument("--clear-applicant-id", action="store_true")
    args = parser.parse_args()
    try:
        if args.command == "init":
            result = init(args.run, args.brief, args.tracker, args.capabilities, args.context, args.fixture, args.date, args.applicant_id, args.need_title)
        elif args.command == "prepare":
            result = prepare(args.run, args.role, args.decisions.split(",") if args.decisions else None, args.budget_class, args.no_retrieval_reason)
        elif args.command == "ingest":
            result = ingest(args.run, args.role, args.invocation, args.retry_rejected)
        elif args.command == "human":
            result = human(args.run, args.event)
        elif args.command == "correct":
            result = correct(args.run, args.event)
        elif args.command == "usage":
            result = usage_reconcile(args.run, args.event)
        elif args.command == "context":
            result = update_context(args.run, args.file)
        elif args.command == "panel":
            result = panel(args.run, args.reason, args.complete, args.record)
        elif args.command in {"tracker", "revise-need"}:
            run = run_path(args.run)
            state = load(run)
            if args.command == "tracker":
                state["manifest"]["tracker"] = tracker_snapshot(args.file, args.date)
            else:
                need = state["manifest"]["public_need"]
                need.update({"brief": inside(args.file, ROOT).read_text(), "revision": need["revision"] + 1})
                need["title"] = need_title(need["brief"], args.need_title)
                if args.applicant_id is not None:
                    need["applicant_id"] = args.applicant_id
                if args.clear_applicant_id:
                    need.pop("applicant_id", None)
                state["cases"]["need"] = need
            commit(run, state)
            result = status(run)
        else:
            result = {"validate": lambda: validate(args.run, args.stage), "render": lambda: render(args.run), "status": lambda: status(args.run), "fingerprints": lambda: fingerprints(args.run), "recover": lambda: recover(args.run), "abandon": lambda: abandon(args.run, args.role)}[args.command]()
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except (Blocked, KeyError, TypeError, OSError, json.JSONDecodeError) as exc:
        print(json.dumps({"blocked": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
