#!/usr/bin/env python3
"""Local funding-demo artifacts. No model calls, network access, or live writes."""
import argparse
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from datetime import date, datetime, timezone
from urllib.parse import urlsplit
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]
SAFE_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}\Z")
TEXT_FIELDS = ("use_case", "funder", "opportunity", "fit", "support_type", "funding_level",
               "access", "timing", "relationship", "action", "why_review")
HEADERS = ("Prospect ID", "Use Case", "Funder", "Opportunity", "Description & Fit",
           "Verified support type", "Funding level", "Source", "Access path", "Timing",
           "Unresolved requirements", "Relationship status", "Action", "Why Review",
           "Proposal", "Existing row ID", "What changed")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def read_file(path):
    require(not path.is_symlink() and path.is_file(), f"Missing or unsafe file: {path}")
    return path.read_bytes()


def read_json(path, raw=None):
    def unique_keys(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, f"Duplicate JSON key {key!r} in {path.name}")
            result[key] = value
        return result
    return json.loads(read_file(path) if raw is None else raw, object_pairs_hook=unique_keys)


def write_file(path, content, replace=False):
    """Publish a complete file atomically; never follow an existing symlink."""
    data = content.encode("utf-8") if isinstance(content, str) else content
    require(not path.is_symlink(), f"Unsafe output path: {path}")
    if path.exists() and not replace:
        require(read_file(path) == data, f"Refusing to overwrite {path.name}; use a new run")
        return
    fd, temporary = tempfile.mkstemp(prefix=".demo-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
        if replace:
            os.replace(temporary, path)
        else:
            os.link(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def init(root=ROOT, run_id=None, mode="live"):
    root = Path(root).resolve()
    run_id = run_id or datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ-") + uuid4().hex[:6]
    require(isinstance(run_id, str) and SAFE_ID.fullmatch(run_id), "Unsafe run ID")
    require(mode in ("live", "replay"), "Mode must be live or replay")
    runs = root / "runs"
    require(not runs.is_symlink(), "runs/ must not be a symlink")
    relationship = root / "private/relationship-notes.md"
    require(not relationship.is_symlink() and not relationship.parent.is_symlink(),
            "Private relationship notes must not use symlinks")
    if not relationship.exists():
        relationship = root / "inputs/relationship-notes-template.md"
    require(not (root / "inputs").is_symlink(), "inputs/ must not be a symlink")
    inputs = {"brief.md": read_file(root / "inputs/appalachia.md"),
              "tracker.csv": read_file(root / "inputs/tracker-mock.csv"),
              "relationship-notes.md": read_file(relationship)}
    runs.mkdir(exist_ok=True)
    run = runs / run_id
    require(not run.exists() and not run.is_symlink(), f"Run already exists: {run_id}")
    run.mkdir()
    for name, data in inputs.items():
        write_file(run / name, data)
    metadata = {"id": run_id, "created_utc": datetime.now(timezone.utc).isoformat(),
                "mode": mode, "state": "research"}
    write_file(run / "run.json", json.dumps(metadata, indent=2) + "\n")
    return run


def run_path(value, root=ROOT):
    path = Path(os.path.abspath(value))
    root = Path(root).resolve()
    require(".." not in Path(value).parts, "Parent traversal is not allowed")
    require(SAFE_ID.fullmatch(path.name) and path.parent == root / "runs",
            "RUN_DIR must be a direct child of this demo's runs/ directory")
    require(not path.parent.is_symlink() and not path.is_symlink() and path.is_dir(),
            "Run directory is missing or unsafe")
    return path


def validate(value, root=ROOT):
    run = run_path(value, root)
    metadata = read_json(run / "run.json")
    require(isinstance(metadata, dict) and metadata.get("id") == run.name,
            "run.json id does not match run directory")
    require(metadata.get("mode") in ("live", "replay"), "Invalid run mode")
    raw = read_file(run / "qualified.json")
    qualified = read_json(run / "qualified.json", raw)
    require(isinstance(qualified, dict) and qualified.get("run_id") == run.name,
            "qualified.json run_id does not match run directory")
    records = qualified.get("records")
    require(isinstance(records, list), "qualified.json records must be an array")
    seen = set()
    for record in records:
        require(isinstance(record, dict), "Every qualified record must be an object")
        rid = record.get("id")
        require(isinstance(rid, str) and re.fullmatch(r"P[0-9]{2}", rid), "Invalid prospect ID")
        require(rid not in seen, f"Duplicate prospect ID: {rid}")
        seen.add(rid)
        for field in TEXT_FIELDS:
            require(nonempty(record.get(field)), f"{rid}: {field} must be a nonempty string")
        require(isinstance(record.get("unknowns"), list) and
                all(nonempty(item) for item in record["unknowns"]), f"{rid}: invalid unknowns")
        sources = record.get("sources")
        require(isinstance(sources, list) and sources, f"{rid}: sources must be a nonempty array")
        for source in sources:
            require(isinstance(source, dict), f"{rid}: invalid source")
            url = source.get("url")
            require(isinstance(url, str), f"{rid}: invalid source URL")
            parsed = urlsplit(url)
            require(parsed.scheme in ("http", "https") and parsed.hostname and
                    not any(char.isspace() for char in url), f"{rid}: invalid source URL")
            require(nonempty(source.get("claim")), f"{rid}: missing source claim")
            checked = source.get("checked")
            require(isinstance(checked, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", checked),
                    f"{rid}: checked must be an ISO date")
            require(date.fromisoformat(checked) <= datetime.now(timezone.utc).date(),
                    f"{rid}: source checked date is in the future")
            require("locator" not in source or isinstance(source["locator"], str),
                    f"{rid}: invalid source locator")
    return run, metadata, records, hashlib.sha256(raw).hexdigest()


def markdown(value):
    return str(value).replace("|", "\\|").replace("\r", "").replace("\n", "<br>")


def packet(value, root=ROOT):
    run, metadata, records, digest = validate(value, root)
    intro = f"Run: {run.name}\n\nMode: {metadata['mode']}\n"
    if metadata["mode"] == "replay":
        intro += "\n**REPLAY: saved example, display only.**\n"
    brief = ["# Decision brief\n", intro,
             "Full evidence and review checklist: [source-review.md](source-review.md).\n",
             "| ID | Funder | Next action |", "| --- | --- | --- |"]
    for record in records:
        brief.append("| " + " | ".join(markdown(record[key]) for key in
                     ("id", "funder", "action")) + " |")
    review = ["# Source review: pending\n", intro, f"Qualified SHA-256: `{digest}`\n",
              "Only the user can pass a record. Record their exact reply in source-review.json.",
              "A source pass does not confirm eligibility or approve contact.\n"]
    for record in records:
        brief.append(f"\n## {record['id']}: {record['funder']}\n")
        for field, label in (("fit", "Fit"), ("funding_level", "Funding level"),
                             ("relationship", "Relationship")):
            brief.append(f"{label}: {record[field]}\n")
        unknowns = "Unknowns:\n\n" + ("\n".join("- " + item for item in record["unknowns"]) or "- None recorded")
        brief.append(unknowns)
        details = [f"\n## {record['id']}: {record['funder']}\n"]
        for field, label in (("use_case", "Use case"), ("opportunity", "Opportunity"),
                             ("fit", "Fit"), ("support_type", "Support type"),
                             ("funding_level", "Funding level"), ("access", "Access"),
                             ("timing", "Timing"), ("relationship", "Relationship"),
                             ("action", "Next action"), ("why_review", "Why review")):
            details.append(f"{label}: {record[field]}\n")
        details.append(unknowns)
        details.append("\nEvidence:\n")
        for source in record["sources"]:
            locator = f"\n\n  Locator: {source['locator']}" if source.get("locator") else ""
            details.append(f"- {source['url']}\n\n  Claim: {source['claim']}\n\n  Checked: {source['checked']}{locator}\n")
        review.extend(details + ["\n- [ ] Pass\n- [ ] Hold\n- [ ] Correct\n", "User reply: __pending__\n"])
    if not records:
        brief.append("\nNo qualified prospects. No rows may advance.")
        review.append("No qualified prospects to review.")
    write_file(run / "decision-brief.md", "\n".join(brief) + "\n", replace=True)
    write_file(run / "source-review.md", "\n".join(review) + "\n", replace=True)
    return run


def propose(value, root=ROOT):
    run, metadata, records, digest = validate(value, root)
    require(metadata["mode"] == "live", "Replay runs are display-only and cannot create proposals")
    by_id = {record["id"]: record for record in records}
    review = read_json(run / "source-review.json")
    require(isinstance(review, dict) and review.get("qualified_sha256") == digest,
            "Source review is stale or missing the exact qualified_sha256")
    decisions = review.get("decisions")
    require(isinstance(decisions, list), "Source review decisions must be an array")
    reviewed, passed = set(), set()
    for decision in decisions:
        require(isinstance(decision, dict), "Invalid source-review decision")
        rid = decision.get("prospect_id")
        require(isinstance(rid, str) and rid in by_id and rid not in reviewed,
                "Source review contains an unknown or repeated prospect ID")
        require(decision.get("status") in ("pass", "hold", "correct") and nonempty(decision.get("user_reply")),
                f"{rid}: status and explicit nonempty user_reply are required")
        reviewed.add(rid)
        if decision["status"] == "pass":
            passed.add(rid)
    require(reviewed == set(by_id), "Source review is missing prospect decisions")
    tracker_review = read_json(run / "tracker-review.json")
    require(isinstance(tracker_review, dict) and set(tracker_review) == {"proposals", "holds", "omitted"},
            "Tracker review requires only proposals, holds, and omitted")
    tracker = csv.DictReader(io.StringIO(read_file(run / "tracker.csv").decode("utf-8-sig"), newline=""))
    require(tracker.fieldnames is not None and set(("Tracker ID", "Funder", "Opportunity", "Action", "Notes")) <= set(tracker.fieldnames),
            "tracker.csv has missing columns")
    existing = set()
    for row in tracker:
        rid = row["Tracker ID"]
        require(nonempty(rid) and rid not in existing, "Tracker IDs must be nonempty and unique")
        existing.add(rid)
    partition, proposals, update_targets = set(), {}, set()
    for group in ("proposals", "holds", "omitted"):
        entries = tracker_review[group]
        require(isinstance(entries, list), f"{group} must be an array")
        for item in entries:
            keys = {"prospect_id", "proposal", "existing_row_id", "what_changed"} if group == "proposals" else {"prospect_id", "reason"}
            require(isinstance(item, dict) and set(item) == keys, f"Unexpected or missing fields in {group}")
            rid = item["prospect_id"]
            require(isinstance(rid, str) and rid in passed and rid not in partition,
                    "Tracker review must partition only passed IDs exactly once")
            partition.add(rid)
            if group == "proposals":
                require(item["proposal"] in ("Add", "Update") and nonempty(item["what_changed"]),
                        f"{rid}: invalid proposal or missing what_changed")
                require((item["proposal"] == "Add" and item["existing_row_id"] == "") or
                        (item["proposal"] == "Update" and isinstance(item["existing_row_id"], str) and item["existing_row_id"] in existing),
                        f"{rid}: Add needs an empty existing_row_id; Update needs a current tracker ID")
                if item["proposal"] == "Update":
                    require(item["existing_row_id"] not in update_targets,
                            "Two proposals cannot update the same tracker row")
                    update_targets.add(item["existing_row_id"])
                proposals[rid] = item
            else:
                require(nonempty(item["reason"]), f"{rid}: missing {group} reason")
    require(partition == passed, "Tracker review is missing passed IDs")
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(HEADERS)
    for record in records:
        rid = record["id"]
        if rid not in proposals:
            continue
        item = proposals[rid]
        sources = "\n".join(f"{source['url']} | {source['claim']} | checked {source['checked']}" +
                            (f" | {source['locator']}" if source.get("locator") else "") for source in record["sources"])
        writer.writerow([rid, record["use_case"], record["funder"], record["opportunity"], record["fit"],
                         record["support_type"], record["funding_level"], sources, record["access"], record["timing"],
                         "\n".join(record["unknowns"]), record["relationship"], record["action"], record["why_review"],
                         item["proposal"], item["existing_row_id"], item["what_changed"]])
    holds = ["# Held and omitted prospects\n", f"Qualified SHA-256: `{digest}`\n"]
    for decision in decisions:
        if decision["status"] != "pass":
            holds.append(f"- {decision['prospect_id']} | source {decision['status']}: {decision['user_reply']}")
    for group in ("holds", "omitted"):
        holds.extend(f"- {item['prospect_id']} | tracker {group}: {item['reason']}" for item in tracker_review[group])
    artifacts = {"proposed-rows.csv": output.getvalue(), "holds.md": "\n".join(holds) + "\n"}
    for name, content in artifacts.items():
        path = run / name
        require(not path.is_symlink() and (not path.exists() or read_file(path) == content.encode()),
                f"Refusing to overwrite {name}; use a new run")
    for name, content in artifacts.items():
        write_file(run / name, content)
    return run


def check(root=ROOT):
    require(sys.version_info >= (3, 9), "Python 3.9 or newer is required")
    root = Path(root)
    for name in ("inputs/appalachia.md", "inputs/tracker-mock.csv", "inputs/relationship-notes-template.md",
                 ".claude/commands/prospect-demo.md"):
        read_file(root / name)
    for role, allowed in (("prospect-finder", {"WebSearch", "WebFetch"}),
                          ("funding-reviewer", {"WebSearch", "WebFetch"}),
                          ("tracker-reviewer", {"Read"})):
        content = read_file(root / f".claude/agents/{role}.md").decode()
        parts = content.split("---", 2)
        require(len(parts) == 3 and not parts[0].strip(), f"{role}: missing frontmatter")
        matches = re.findall(r"^tools:\s*([^\n]*)$", parts[1], re.MULTILINE)
        require(len(matches) == 1, f"{role}: one inline tools declaration is required")
        actual = {tool.strip().strip("\"'") for tool in matches[0].strip().strip("[]").split(",")}
        require(actual == allowed, f"{role}: tools must be {', '.join(sorted(allowed))}")
    return root


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    start = commands.add_parser("init")
    start.add_argument("--run-id")
    start.add_argument("--mode", choices=("live", "replay"), default="live")
    commands.add_parser("check")
    for name in ("validate", "packet", "propose"):
        commands.add_parser(name).add_argument("run_dir")
    args = parser.parse_args(argv)
    try:
        if args.command == "init":
            print(init(run_id=args.run_id, mode=args.mode))
        elif args.command == "check":
            check()
            print("Static preflight passed. No Claude, GitHub, or live services were called.")
        elif args.command == "validate":
            run, _, records, digest = validate(args.run_dir)
            print(f"Valid: {run} ({len(records)} records; SHA-256 {digest})")
        else:
            print(globals()[args.command](args.run_dir))
    except (ValueError, OSError, TypeError, csv.Error) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
