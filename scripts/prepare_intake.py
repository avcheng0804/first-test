#!/usr/bin/env python3
"""Validate a scoped coordinator intake and prepare files in a new work/ folder.

The host retrieves and scopes source material before calling this helper. It does
not retrieve sources, sanitize prose, verify source truth, or record human gates.
The public brief review is an assertion supplied by the caller, not a new approval.

Version 1 requires title, public_brief, context, retrieval, coverage, blockers,
and open_questions. See tests/fixtures/intake/scoped-mock.json for a fictional
example. Context records retain the run_tools original-context fields verbatim.
Optional record strings: source_excerpt, evidence_kind, category, source_kind.
Optional read strings: source_kind, error. Unknown fields are rejected to keep
this boundary scoped; raw connector responses are not accepted here.
Git must be installed and the repository must already exist. Effective ignore
rules are checked before writing, and completed files are published together.

CLI exit codes: 0 = prepared, 1 = blockers (review and receipt only), 2 = invalid
input or filesystem error. This helper never initializes or advances a run.
"""
import argparse
import copy
from datetime import date, datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import uuid


ROOT = Path(__file__).resolve().parents[1]
COVERAGE = ("project_design", "partner_demand", "relationships", "delivery_constraints")
RECORD_FIELDS = {"id", "statement", "source", "observed_at", "event_date", "status", "limits"}
RECORD_OPTIONAL = {"source_excerpt", "evidence_kind", "category", "source_kind"}
LIMITS = [
    "Checks cover structure, declared modes, and record links only.",
    "Public safety is a supplied review attestation; prose is not semantically sanitized.",
    "Read receipts are host assertions, not independent proof of retrieval or source truth.",
    "No claim of complete coverage, current relationship permission, or human approval is made.",
]


class IntakeError(ValueError):
    """A scoped intake or output location is invalid."""


def require(condition, message):
    if not condition:
        raise IntakeError(message)


def obj(value, path, required, optional=()):
    require(isinstance(value, dict), f"{path} must be an object")
    missing, extra = set(required) - set(value), set(value) - set(required) - set(optional)
    require(not missing, f"{path} is missing fields: {', '.join(sorted(missing))}")
    require(not extra, f"{path} has unknown fields: {', '.join(sorted(extra))}")


def text(value, path, allow_empty=False):
    require(isinstance(value, str) and (allow_empty or bool(value.strip())),
            f"{path} must be a {'possibly empty ' if allow_empty else 'nonempty '}string")


def strings(value, path):
    require(isinstance(value, list), f"{path} must be an array")
    for i, item in enumerate(value):
        text(item, f"{path}[{i}]")


def timestamp(value, path, allow_unknown=False):
    text(value, path)
    if allow_unknown and value == "unknown":
        return
    try:
        if len(value) == 10:
            date.fromisoformat(value)
        else:
            datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        raise IntakeError(f"{path} must be an ISO date or datetime" +
                          (" or 'unknown'" if allow_unknown else "")) from None


def unique_ids(values, path):
    strings(values, path)
    require(len(set(values)) == len(values), f"{path} contains duplicate IDs")


def reject_tracker_tags(row, fields, path):
    for field in fields:
        value = row.get(field, "")
        if re.search(r"(?:^|[^a-z0-9])(?:opportunity|prospect)[\s_-]+tracker(?:$|[^a-z0-9])", value, re.IGNORECASE):
            raise IntakeError(f"{path}.{field}: opportunity/prospect trackers are not intake evidence")


def validate(data):
    """Validate without rewriting statements, statuses, dates, or source claims."""
    obj(data, "intake", {"version", "title", "public_brief", "context", "retrieval",
                         "coverage", "blockers", "open_questions"})
    require(type(data["version"]) is int and data["version"] == 1, "version must be 1")
    text(data["title"], "title")
    brief = data["public_brief"]
    obj(brief, "public_brief", {"text", "reviewed_for_discovery", "reviewed_by", "limits"})
    text(brief["text"], "public_brief.text")
    require(brief["reviewed_for_discovery"] is True,
            "public_brief.reviewed_for_discovery must be true (supplied review attestation required)")
    text(brief["reviewed_by"], "public_brief.reviewed_by")
    strings(brief["limits"], "public_brief.limits")
    strings(data["blockers"], "blockers")
    strings(data["open_questions"], "open_questions")

    context = data["context"]
    obj(context, "context", {"public_safe", "availability", "records"})
    require(context["public_safe"] is True, "context.public_safe must be true for scoped/redacted inputs")
    require(context["availability"] in ("supplied", "mock", "unavailable", "not_supplied"),
            "Invalid context.availability")
    require(isinstance(context["records"], list), "context.records must be an array")
    ids = set()
    for i, record in enumerate(context["records"]):
        path = f"context.records[{i}]"
        obj(record, path, RECORD_FIELDS, RECORD_OPTIONAL)
        for key, value in record.items():
            text(value, f"{path}.{key}", allow_empty=key == "limits")
        require(record["id"] not in ids, f"{path}.id duplicates an original record ID")
        ids.add(record["id"])
        timestamp(record["observed_at"], f"{path}.observed_at")
        timestamp(record["event_date"], f"{path}.event_date", allow_unknown=True)
        reject_tracker_tags(record, ("source", "source_kind", "evidence_kind", "category"), path)
    if context["availability"] in ("unavailable", "not_supplied"):
        require(not ids, "Unavailable or not_supplied context cannot contain records")

    retrieval = data["retrieval"]
    obj(retrieval, "retrieval", {"mode", "performed_at", "scope", "limitations", "reads"})
    pairs = {"host_retrieved": ("supplied", "unavailable"), "supplied": ("supplied", "not_supplied"),
             "mock": ("mock",), "unavailable": ("unavailable",)}
    require(isinstance(retrieval["mode"], str) and retrieval["mode"] in pairs, "Invalid retrieval.mode")
    require(context["availability"] in pairs[retrieval["mode"]],
            "retrieval.mode and context.availability disagree")
    timestamp(retrieval["performed_at"], "retrieval.performed_at")
    text(retrieval["scope"], "retrieval.scope")
    strings(retrieval["limitations"], "retrieval.limitations")
    require(isinstance(retrieval["reads"], list), "retrieval.reads must be an array")
    read_ids, grounded = set(), set()
    for i, read in enumerate(retrieval["reads"]):
        path = f"retrieval.reads[{i}]"
        obj(read, path, {"id", "service", "locator", "observed_at", "status", "record_ids"},
            {"source_kind", "error"})
        for key in ("id", "service", "locator", "status", "source_kind", "error"):
            if key in read:
                text(read[key], f"{path}.{key}")
        require(read["id"] not in read_ids, f"{path}.id duplicates a read ID")
        read_ids.add(read["id"])
        timestamp(read["observed_at"], f"{path}.observed_at")
        require(read["status"] in ("success", "failed"), f"{path}.status must be success or failed")
        unique_ids(read["record_ids"], f"{path}.record_ids")
        require(set(read["record_ids"]) <= ids, f"{path}.record_ids references unknown records")
        reject_tracker_tags(read, ("source_kind", "service", "locator"), path)
        if read["status"] == "success":
            grounded.update(read["record_ids"])
        if retrieval["mode"] == "unavailable":
            require(read["status"] == "failed", "Unavailable retrieval cannot claim successful reads")
    if retrieval["mode"] == "host_retrieved":
        require(bool(retrieval["reads"]), "host_retrieved requires actual host read receipts")
        require(ids <= grounded, "Every host_retrieved context record needs a successful read receipt")
    if context["availability"] in ("unavailable", "not_supplied"):
        require(bool(retrieval["limitations"]), "Missing context needs a specific retrieval limitation")

    obj(data["coverage"], "coverage", COVERAGE)
    for category in COVERAGE:
        path, coverage = f"coverage.{category}", data["coverage"][category]
        obj(coverage, path, {"status", "record_ids", "reason"})
        require(coverage["status"] in ("reviewed", "unavailable", "not_relevant"),
                f"{path}.status must be reviewed, unavailable, or not_relevant")
        unique_ids(coverage["record_ids"], f"{path}.record_ids")
        require(set(coverage["record_ids"]) <= ids, f"{path}.record_ids references unknown records")
        text(coverage["reason"], f"{path}.reason", allow_empty=coverage["status"] == "reviewed")
        if coverage["status"] == "reviewed":
            require(bool(coverage["record_ids"]), f"{path}: reviewed coverage needs actual record IDs")
        else:
            require(not coverage["record_ids"], f"{path}: nonreviewed coverage cannot claim record IDs")
    return data


def review_markdown(data, status):
    """Render the private coordinator review, never a discovery packet."""
    lines = [f"# Intake review: {data['title']}", "", f"Preparation status: **{status}**.",
             f"Retrieval mode: `{data['retrieval']['mode']}`. Context availability: `{data['context']['availability']}`.",
             "", "This review contains scoped context and source locators. Keep it out of public discovery packets.",
             "", "## Boundaries", ""]
    lines.extend(f"- {item}" for item in LIMITS)
    lines += ["", "## Blockers", ""]
    lines.extend(f"- {item}" for item in data["blockers"] or ["None declared."])
    if data["blockers"]:
        lines += ["", "No public-brief.md or context.json was exported. Resolve blockers in a new intake and output folder."]
    lines += ["", "## Public discovery brief", "",
              f"Review attestation supplied by: {data['public_brief']['reviewed_by']}.", "",
              data["public_brief"]["text"], "", "Brief review limits:", ""]
    lines.extend(f"- {item}" for item in data["public_brief"]["limits"] or ["None supplied."])
    lines += ["", "## Coverage", ""]
    for category, coverage in data["coverage"].items():
        lines += [f"- {category}: **{coverage['status']}**; records: {', '.join(coverage['record_ids']) or 'none'}."]
        if coverage["reason"]:
            lines += [f"  Reason: {coverage['reason']}"]
    lines += ["", "## Open questions and missing nonblocking context", ""]
    open_items = list(data["open_questions"]) + [
        f"{category}: {coverage['reason']}" for category, coverage in data["coverage"].items()
        if coverage["status"] == "unavailable"
    ]
    lines.extend(f"- {item}" for item in open_items or ["None declared; completeness is not established."])
    lines += ["", "## Retrieval record", "", f"Performed at: {data['retrieval']['performed_at']}.",
              f"Scope: {data['retrieval']['scope']}", "", "Retrieval limitations:", ""]
    lines.extend(f"- {item}" for item in data["retrieval"]["limitations"] or ["None supplied; coverage is still bounded by the stated scope."])
    for read in data["retrieval"]["reads"]:
        lines += ["", f"### Read {read['id']}", "", f"- Service: {read['service']}",
                  f"- Locator: {read['locator']}", f"- Observed: {read['observed_at']}",
                  f"- Status: {read['status']}", f"- Records: {', '.join(read['record_ids']) or 'none'}"]
        for key in ("source_kind", "error"):
            if key in read:
                lines.append(f"- {key}: {read[key]}")
    lines += ["", "## Original scoped records", ""]
    if not data["context"]["records"]:
        lines.append("No context records supplied.")
    for record in data["context"]["records"]:
        lines += [f"### {record['id']}", "", record["statement"], "",
                  f"- Source: {record['source']}", f"- Observed: {record['observed_at']}",
                  f"- Event date: {record['event_date']}", f"- Status (unchanged): {record['status']}",
                  f"- Limits: {record['limits'] or 'None supplied.'}"]
        for key in sorted(RECORD_OPTIONAL):
            if key in record:
                lines.append(f"- {key}: {record[key]}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def no_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON field: {key}")
        result[key] = value
    return result


def require_git_ignored(root, paths):
    """Ask Git about effective rules, including negations and tracked paths."""
    try:
        repository = subprocess.run(["git", "-C", str(root), "rev-parse", "--show-toplevel"],
                                    capture_output=True, text=True, check=False)
        require(repository.returncode == 0 and Path(repository.stdout.strip()).resolve() == root,
                "Output root must be an existing Git repository; no repository is initialized here")
        names = [str(path.relative_to(root)) for path in paths]
        result = subprocess.run(["git", "-C", str(root), "check-ignore", "--stdin", "-z"],
                                input="\0".join(names) + "\0", capture_output=True, text=True, check=False)
    except OSError as exc:
        raise IntakeError(f"Cannot check effective Git ignore rules: {exc}") from exc
    require(result.returncode in (0, 1), "Git could not check effective ignore rules")
    ignored = set(result.stdout.rstrip("\0").split("\0"))
    require(set(names) <= ignored,
            "Every intake output must be ignored by effective Git rules; check .gitignore and tracked paths")


def prepare(input_path, output_path, *, repo_root=None):
    """Prepare one new destination; optional repo_root makes local tests isolated.

    Relative output paths are resolved from repo_root, while input paths follow
    the caller's working directory. Existing destinations, even empty ones, fail.
    """
    root = Path(repo_root or ROOT).resolve()
    work = root / "work"
    require(work.resolve() == work, "work/ must not be a symlink")
    requested = Path(output_path)
    requested = requested if requested.is_absolute() else root / requested
    require(not requested.exists() and not requested.is_symlink(), "Output destination already exists; choose a new name")
    destination = requested.resolve()
    require(destination != work and destination.is_relative_to(work), "Output must be a new directory under repository work/")
    # Reject aliased ancestors as well as direct escapes so the location is stable.
    require(requested.absolute() == destination, "Output path cannot contain symlinks or parent-directory traversal")

    raw = Path(input_path).read_bytes()
    data = validate(json.loads(raw.decode("utf-8"), object_pairs_hook=no_duplicate_keys))
    status = "blocked" if data["blockers"] else "prepared"
    exports = [] if data["blockers"] else ["public-brief.md", "context.json"]
    receipt = {"version": 1, "prepared_at": datetime.now(timezone.utc).isoformat(), "status": status,
               "input_sha256": hashlib.sha256(raw).hexdigest(), "exports": exports,
               "validation_limits": list(LIMITS), "intake": copy.deepcopy(data)}
    stage = destination.parent / (".intake-staging-" + uuid.uuid4().hex)
    names = ["intake-receipt.json", "intake-review.md", *exports]
    require_git_ignored(root, [folder / name for folder in (destination, stage) for name in names])
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Reserve an absent destination so another helper cannot replace old output.
    destination.mkdir(exist_ok=False)
    staged = committed = False
    try:
        stage.mkdir(exist_ok=False)
        staged = True
        (stage / "intake-receipt.json").write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        (stage / "intake-review.md").write_text(review_markdown(data, status), encoding="utf-8")
        if not data["blockers"]:
            (stage / "context.json").write_text(json.dumps(data["context"], indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            (stage / "public-brief.md").write_text(data["public_brief"]["text"], encoding="utf-8")
        # All files are complete before the requested location exposes success.
        os.replace(stage, destination)
        committed = True
    finally:
        if not committed:
            if staged:
                shutil.rmtree(stage)
            # Only remove our empty reservation; never delete someone else's files.
            try:
                destination.rmdir()
            except OSError:
                pass
    return receipt


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("input", type=Path, help="Scoped, redacted intake JSON prepared by the host")
    parser.add_argument("--out", required=True, type=Path, help="New destination under repository work/ (relative paths use repository root)")
    args = parser.parse_args(argv)
    try:
        receipt = prepare(args.input, args.out)
    except (IntakeError, OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f"Intake not prepared: {exc}", file=sys.stderr)
        return 2
    if receipt["status"] == "blocked":
        print("Intake blocked. Review and receipt saved; no runnable brief or context exported.")
        return 1
    print("Intake prepared. Review and receipt saved; public-brief.md and context.json exported. No run started.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
