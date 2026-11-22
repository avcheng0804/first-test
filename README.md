# Funding prospect research

A first path from a real Balearic marine-protection brief to proposed funding-tracker changes. The public use case is real. Relationship notes and the tracker are labeled mock fixtures.

## Run in OpenCode

The project files were loaded and checked with OpenCode **1.19.6**. They use the V1 format required by the assignment. Select an available model in your own OpenCode setup, restart OpenCode from this project folder, then enter:

```text
/run the Balearic brief in sources/use-case.md
```

The command calls Prospect Finder, Funding Reviewer, and Tracker Reviewer in order. It pauses for the Researcher's source check before reconciliation and for the Researcher's final review afterward. Read the linked official sources before approving a row. Approvals apply only to the qualified version reviewed.

## What is here

- `design/milestone-2-final.md`: anonymized design, including all five quality standards.
- `AGENTS.md`: shared handbook with no named-funder examples.
- `.opencode/`: three agent files, three skills, and `/run`.
- `sources/`: the brief, public source notes, mock relationship notes, and mock tracker.
- `drafts/`: agent work in progress.
- `outputs/`: source-review status and finished run artifacts as they become available.
- `run-note.md`: the observed result, quality checks, limitation, and actual model/runtime.

The recorded first run uses fresh Codex agents in ChatGPT Work Mode, at the Researcher's request. It is not an OpenCode model run. OpenCode loaded the configuration; the Codex run followed the same role instructions and handoffs. The OpenCode permission engine was not enforcing the Codex agents' tool access.

## Current run status

Four source-passed records produced three Adds and one Update in `outputs/proposed-rows.csv`. The consolidated Fundación Biodiversidad record awaits a fresh source check; Craghoppers is held and the government prospect is excluded. Final tracker acceptance remains pending. See `outputs/source-review.md` and `run-note.md`.

## Privacy and scope

Private people use role labels. Personal contacts, private document links, and employer identifiers are removed. Public funder and recipient organization names and official URLs remain so the evidence can be checked. The mock files are not an export of a live or historical tracker. No live tracker change, funder contact, or Manager approval is part of this run.

`hello.md` is the pre-existing setup file and is preserved.
