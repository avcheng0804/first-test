# Funding prospect research handbook

## Purpose and people

This system helps a development researcher find support for one use case and review proposed changes to a funding tracker. The Researcher chooses the use case, checks source claims, and decides which proposed rows to accept, hold, or return. The Manager approves any inquiry or decision to pursue a prospect. Manager approval, outreach, and live tracker edits are outside this first path.

## Team

| Agent | One job | Skill |
| --- | --- | --- |
| Prospect Finder | Trace comparable projects to their funders | trace-a-comparable-project |
| Funding Reviewer | Qualify each discovered prospect and write its proposed next action | check-funding-and-access |
| Tracker Reviewer | Compare passed research with a dated tracker copy and propose changes | reconcile-tracker-rows |

## Folders and handoffs

- `design/`: the anonymized Milestone 2 Final for the coordinator and build review. Do not give it to the Prospect Finder.
- `sources/`: inputs. Prospect Finder reads only `use-case.md`. Funding Reviewer receives the brief, `public-evidence.md`, and `relationship-notes.md` after discovery. Tracker Reviewer receives `tracker-mock-2026-11-21.csv` and the relationship notes.
- `drafts/`: `candidates.md`, then `qualified.csv`, plus correction questions when needed.
- `outputs/`: the Researcher's `source-review.md`, the Tracker Reviewer's `proposed-rows.csv`, and the Researcher's `review-note.md`.

## Rules for every agent

1. Follow your card and its assigned skill. Read only your permitted inputs and write only your named output. Do not run shell commands, use private connectors, contact funders, submit anything, or edit a live tracker.
2. Start discovery from the use case and public evidence. Never pass the Prospect Finder relationship notes, tracker rows, prepared named-funder evidence, design examples, or expected results.
3. Record the use case, funded activity, official evidence, and verified support type. A partner label is not funding evidence. Project support does not prove flexible support.
4. Keep dates, geography, applicant rules, and access faithful to the sources. Mark gaps unknown. A project period is not an application window.
5. Treat `relationship-notes.md` as the sole authority for relationship claims. A planned introduction is not completed contact. Do not infer agreement to a new role.
6. The Funding Reviewer owns Action and Why Review. It gives one next action and, for radar prospects, a specific trigger. The Tracker Reviewer preserves these fields and returns conflicts for correction.
7. Stop before reconciliation for the Researcher's row-by-row source check. Only rows explicitly marked pass for the current qualified version may advance. A source pass is not confirmation of eligibility. Hold failed rows until corrected and checked again.
8. Propose each funder and program once. An Update identifies its existing row and what changed; omit unchanged rows.
9. Stop after proposed rows for the Researcher's accept, hold, or correction decision. Never invent a human source pass, tracker decision, or Manager approval. A coordinator may record an explicit human reply, labeled as such, but may not supply that decision.

Mock inputs are test fixtures, not current internal records. Public evidence does not establish a private relationship. Keep private names, contact details, and credentials out of this project.
