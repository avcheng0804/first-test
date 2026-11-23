---
description: Run a small funding-research demo with three agents, a short review packet and explicit human source review.
argument-hint: "[live|replay]"
disable-model-invocation: true
---

# Funding research demo

Mode: $ARGUMENTS. Default to live. Accept only live or replay as the first word; treat any additional user text as run instructions, not shell arguments. Do not interpolate arbitrary user text into a command. Work inside claude-demo/.

Read AGENTS.md, inputs/appalachia.md and this command. Run `python3 scripts/demo.py check` first. If unavailable, explain the precise prerequisite. Never install tools during the meeting or bypass checks. Do not change the original coursework files.

## Start

1. State the chosen funding need in two sentences, including material unknowns. The user's invocation selects this demo brief for exploratory research. A missing budget or current applicant arrangement stays unknown; this demo cannot certify eligibility.
2. Run `python3 scripts/demo.py init` (or `init --mode replay`). Use the returned run folder and its run.json ID. Never reuse an old run folder or silently substitute saved research for live research.
3. If the user supplied current relationship facts in this conversation, save them with their source/date under private/relationship-notes.md and in this run's relationship-notes.md. Preserve existing notes and flag conflicts. Do not put names or facts into CLAUDE.md, AGENTS.md, the use-case brief, or the Prospect Finder's message. The context file is local and excluded from Git.
4. Read the three agent definitions. Dispatch fresh named subagents with only the specified inputs as task text. Do not use a fork, give them the parent conversation, or substitute a general agent with broader tools if a named agent fails to load. Explain a missing agent as a setup issue.

## Live research

5. Invoke prospect-finder with only the run ID, brief text, and budget of six searches and twelve opened pages, at most three funders. Save the returned JSON unchanged as candidates.json. If it finds no evidence, preserve that result and return a short explanation; do not invent prospects or continue to tracker proposals.
6. After candidates.json is saved, read the run's relationship-notes.md. Invoke funding-reviewer with the brief, candidates, relationship notes, today's actual date and a budget of six searches and twelve opened pages. Do not send it the tracker. Save its JSON as qualified.json.
7. Run `python3 scripts/demo.py validate RUN_FOLDER`. If the file is malformed, ask the same Funding Reviewer to correct it without changing supported claims. For inaccessible sources, tell the user which document/page is needed and offer to continue with the affected claim marked unknown.
8. Reopen the decisive official source(s) for each record in the coordinator. Check payee, grant amount and purpose, date, eligibility/access and any materially omitted requirement. Inspect PDF tables directly where possible. Use at most six source opens for this small check; if access or the budget prevents a decisive check, flag it for the user. Record your findings as assistant-source-check.md. This is an assistant assessment, not a human pass. Return errors to Funding Reviewer for one correction round; hold unresolved claims. Any new qualified version needs a fresh human pass.
9. Run `python3 scripts/demo.py packet RUN_FOLDER`. Show decision-brief.md and source-review.md. Summarize what was found, what the current relationship context changes, and what remains unknown. Distinguish a new name, a new angle and repeated information only to the extent supported by internal data.

## Replay fallback

For replay only, read examples/appalachia-2026-11-23/qualified.json, replace only its run_id with the new run ID, and save it as this run's qualified.json. Run packet. State prominently: **Recorded public-source research from 23 November 2026. No live research or Claude research run has occurred in this replay. Current private relationship facts are not part of this sample.** Do not present the sample as a source pass or a current recommendation. Stop here. Do not ask for or reuse approval of this replay as approval of new live research.

## Human source review

10. Stop and ask which IDs pass, need correction or should stay held. Show concrete evidence links and the current file SHA from the packet. Example reply format: `Pass P01 and P03. Hold P02.` The user can request corrections in ordinary language. Do not supply an answer or infer approval from silence. A source pass means claims are acceptable to carry forward, not that a grant is attainable or outreach is approved.
11. Record only the explicit reply in source-review.json, using the current qualified SHA and one decision for every record. Unmentioned rows are held, with a note in user_reply quoting the actual reply and stating that no pass was supplied. Format:

```json
{"qualified_sha256":"SHA_FROM_PACKET","decisions":[{"prospect_id":"P01","status":"pass","user_reply":"Exact user reply"},{"prospect_id":"P02","status":"hold","user_reply":"Exact user reply; no pass was supplied for P02"}]}
```

If any row needs correction, have Funding Reviewer revise it, rerun validation and packet generation, and obtain fresh review for the new file hash. Never carry old approvals to a changed file. Keep the old review as a dated history file before recording a new explicit reply.
12. Invoke tracker-reviewer with only the passed records, current review/hash, tracker.csv text and relationship notes. Do not give it prior examples, expected results or web access. Save its returned JSON as tracker-review.json. With no passed rows, save three empty arrays and explain that nothing advances.
13. Run `python3 scripts/demo.py propose RUN_FOLDER`. Show proposed-rows.csv and holds.md. Explain that the tracker is a mock and that Add means absent from that snapshot. Keep the human source check separate from final acceptance of proposed tracker changes.
14. Ask for final accept/hold/correct decisions only if the user wants to complete that review. Record an explicit reply in review-note.md. If no reply, say final decisions remain pending. Never edit a live tracker or contact a funder.

Close with the actual completed stages and filenames. For the Charlie demo, invite feedback on the usefulness of the summary, missing context, unnecessary research, and where human judgment should sit. Do not claim measured time savings or production reliability.
