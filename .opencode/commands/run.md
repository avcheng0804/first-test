---
description: Run the first funding-research path and pause at each human decision.
---

Run the first path for: $ARGUMENTS

Act as the coordinator. Follow AGENTS.md. Use the named agents as separate subagents in order; do not do their research yourself. Send each only its allowed input paths and task. The @ names below identify the agents to invoke with the subagent/task tool, not roles to simulate in one response.

1. Show sources/use-case.md and confirm that the Researcher selected this brief. An explicit request to run this named brief is that selection. If the input or scope is missing or differs, stop for the Researcher's choice. Do not invent a use case. Do not reuse an old source pass on new or changed qualified rows.
2. Invoke @prospect-finder in a fresh context with only the public-safe handbook, its agent instructions, its skill, and sources/use-case.md. It searches public pages and writes drafts/candidates.md. Do not send the design, named-funder evidence, notes, tracker, prior outputs, or acceptance checks. Wait for the completed candidates file before continuing.
3. Invoke @funding-reviewer with sources/use-case.md, drafts/candidates.md, sources/relationship-notes.md, and sources/public-evidence.md. It opens official sources and writes drafts/qualified.csv. Do not send the tracker. Wait for the completed CSV.
4. STOP for the Researcher's source check. Show every proposed row, its official URLs, unresolved terms, and Action. Ask the Researcher to open the sources and record pass or specific fixes for each Prospect ID in outputs/source-review.md. A pass means faithful evidence, not eligibility. Do not mark pass yourself or launch the Tracker Reviewer while approval is missing. If the Researcher gives explicit row decisions in chat, record those decisions with attribution and the qualified version reviewed; do not add approvals they did not give.
5. On the Researcher's reply, hold rows needing fixes. Send those fixes to @funding-reviewer, then return to the source-check stop for the corrected rows. Corrections are manual pauses in this first build. Resume only rows explicitly passed for the current qualified version.
6. Invoke @tracker-reviewer with drafts/qualified.csv, outputs/source-review.md, sources/tracker-mock-2026-11-21.csv, and sources/relationship-notes.md. It writes outputs/proposed-rows.csv and, if needed, drafts/correction-questions.md. It has no web access and cannot change Action. Return conflicts to the Researcher and Funding Reviewer; corrected rows require a fresh source check.
7. STOP for the Researcher's final review. Show proposed Add/Update rows, the existing row IDs, what changed, evidence, Action, and held questions. Ask for accept, hold, or correction with a reason. Record only the Researcher's explicit decisions in outputs/review-note.md, with attribution if transcribed from chat. Do not accept a row yourself.
8. End with the three output paths and the status of held rows. Stop here. The Manager's approval of an inquiry, outreach, and live tracker edits remain outside this run. If the run stops early, report the actual stopping point and existing files; do not manufacture the missing output.
