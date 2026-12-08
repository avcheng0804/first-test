---
description: Run the revised original funding workflow with fresh checks and two clear human decisions.
---

Run this funding task: $ARGUMENTS

Act as coordinator. Read AGENTS.md, spec/run-contract-v2.md, config/pilot-v2.json and design/review-protocol-v2.md. Use the helper's documented CLI and output contracts. Invoke real named subagents in fresh contexts; do not simulate their roles in your response. The helper prepares and validates files, not model calls.

## 1. Select the need and prepare a new run

An explicit request for a named brief is selection. Do not ask again. Follow `spec/context-intake-v2.md` before asking the person to reconstruct available organizational context. If authorized connectors are available, search actual project designs, partner meeting notes, grant/proposal documents and relevant discussions. Trace promising search hits to source records. Do not use opportunity or prospect trackers as the evidence base. Record four areas: project design, partner demand, relationships and delivery constraints. Keep actual statements separate from proposals, old contacts and unknown outcomes. If the funding need itself remains missing, ask for it. Other missing facts can remain unknown while public discovery begins. Show the need, scope, effort limits, actual available tools, context mode and current stage in plain language.

Write a scoped intake and run `python3 scripts/prepare_intake.py INPUT --out work/pilot-inputs/<unique-id>`. Inspect its review and exported public brief. Blockers stop the export; open questions do not become invented facts. The required host step is not an automatic connector client or an enforcement hook in `run_tools.py`.

Use a new run under ignored `work/runs/<unique-id>/`. Do not overwrite any historical source or output. Use `init` with the exported public brief, dated tracker, capabilities and exported safe context. Keep the intake receipt beside the run inputs. Set a known public-safe applicant ID through the supported host input; do not ask a worker to alter the need. Use the supported `context` or `revise-need` command when the person corrects those inputs. For the original example, keep its relationship notes and tracker labeled mock. Do not import historical source passes into this run. The host alone performs authorized connector reads; research workers and helpers cannot retrieve private records.

Record useful user and retrieved context with provenance even when public research did not rediscover the funder. Finder's brief needs the work, users, constraints, existing obligations and delivery dependencies, expressed without internal prospect names, contact history, source links or confidential details. Do not copy relationship context into it. Check the actual public packet before dispatch. If an input cannot safely be passed, hold that dependent work and state the limit.

## 2. Discover and review coverage

Run `prepare RUN prospect-finder`. Read its dispatch request and invoke @prospect-finder with only its prepared packet path and public-safe instructions. Wait for its output. Record the actual invocation and reported work, then `ingest` it. A missing agent/tool is a blocked stage, not an invitation to impersonate the worker.

Prepare and invoke @coverage-reviewer in a fresh context. It checks the complete public need, ledger and candidate set. Send specific public gaps back to Finder within the configured expansion allowance. Repeat the affected check after correction. Do not use a name quota. Preserve failed searches and coverage limits. Freeze the completed public batch before context joins.

## 3. Add scoped context and qualify

Prepare/invoke/ingest @context-researcher. It reads the host's scoped source excerpts or labeled mocks plus bounded public professional evidence, not private connectors. Preserve the exact provenance and date of each source and the difference between planned and completed actions. Add relationship-led and user-named funders under `existing_funder_review`, never as independent public discovery. If a public candidate matches a relationship-led route, merge at the funder level while preserving both provenance chains. Do not count the name twice or call a recovered relationship new.

Then prepare/invoke/ingest @funding-reviewer. It owns the canonical case bundle, all substantive claims, Action and Why Review. It opens official sources and distinguishes verified awards from verified current offers, funder from opportunity from route, and strategy from urgency. It does not receive the tracker.

## 4. Independently check sources and decisions

Prepare/invoke/ingest @source-checker in a new context. Require actual independent opens of decisive sources, including exclusions, with access failures visible. Then prepare/invoke/ingest @qualification-reviewer in another new context to challenge the complete evidence-to-action reasoning and omissions.

Route factual and Action errors to Funding Reviewer, then recheck affected claims and conclusions. Record returned issues with the documented `correct` contract, including the exact relevant human reply or finding, affected version, owner and prior artifact. Route coverage gaps through a separately approved public-only retry request for Finder; never forward the private qualification report. Reopened discovery blocks advancement until coverage and whole-result qualification are current. Respect the shared effort budget and correction limit. Hold unresolved material findings. Do not mark a review complete because an artifact exists or agents agree.

If a runtime council trigger applies, record it and follow design/review-protocol-v2.md before advancement. The council is independent whole-task generation, followed by fresh synthesis and a separate fresh adversarial stage. Do not substitute routine specialist checks for it. Record complete reports, actual invocation IDs, missing seats, disagreement and verified repairs. Record partial or rejected panel attempts and their effort even when the panel cannot complete. Use the documented bounded repair transition for a changed artifact; retain the original reports. Validate the completion receipt; no unsupported clearing of a panel blocker.

## 5. Stop for the Researcher's source decision

Validate and render the current packet. Lead with useful next moves and limits, grouped by funder. Show all outcomes, including holds and scoped exclusions, with decisive links and unknowns. Keep hashes out of the main chat. Point to the readable source-review view and show its key content directly so the person does not need to find local files.

Ask: **After checking these links, do the claims and their limits match? For each funder, choose Evidence matches, Needs correction, or Hold.** Explain once that this concerns the evidence record, not eligibility, tracker insertion or contacting anyone. Do not preselect or suggest an approval reply.

Record only the explicit reply using the `human` event contract, exact displayed scope/revision and attribution. Keep the raw reply unchanged. An exact label can use the shortcut; for ordinary or compound replies record an explicit target/choice mapping, relevant quoted span and reason. Conditional, conflicting or ambiguous statements stay pending. Never convert a prefix into approval. Resolve names to unambiguous decision IDs; ask only if ambiguous. Omitted records stay pending/held. Never claim the person opened links unless they say so. A source correction returns to Funding Reviewer and the affected fresh checks and human gate. Do not advance stale approvals.

## 6. Reconcile passed decisions and check the patches

Prepare @tracker-reviewer for the explicitly passed current subset. It receives the dated snapshot, exact passed decisions and necessary context, with no web. Require exactly one current disposition for every selected decision, then ingest its Add/Update field patches, no-change results and holds. Preserve other valid dispositions across subset runs. Fresh reconciliation checks the whole disposition set even if no patch is proposed. Run deterministic validation and then fresh @reconciliation-reviewer on the actual before/after records.

Return clerical patches to Tracker Reviewer. Return substantive conflicts to Funding Reviewer and renewed dependent source checks and human approval. If a scoped tracker fact is needed as new evidence, preserve its row/date and provenance in a safe attributed context record before qualification; keep the general tracker out of Funding Reviewer input. Preserve Action, Why Review, historical purpose and unrelated fields. Do not compress a prior funded activity into a new access status. Re-run only what changed and what depends on it.

## 7. Stop for final tracker acceptance

Render the proposed changes with funder name, Add/Update, existing row, old/new fields, reason, evidence, next action and retained history. Ask: **Accept this proposed change, hold it, or request a correction?** This is separate from the source decision. It records accepted proposed content; it does not edit the live tracker.

Record only explicit replies, bound to the proposal and dated snapshot. Never invent final acceptance. If the person requests a correction, return it to the correct owner and repeat affected checks and gates.

## 8. Close or resume honestly

Run `status` and render the actual state. Report accepted proposals, holds, exclusions, no-change records, pending decisions, unfinished research and search limits. Do not announce closure while a passed decision has no disposition. A checked bounded search with no supported results can close with its limits; do not invent a prospect or a human acceptance of a nonexistent patch. If a commit was interrupted, use the documented `recover` path before continuing. A missing human decision means waiting at that gate. On resume, inspect existing state and validate dependencies; do not rerun unchanged valid work or inherit stale approvals.

Where a supported Action needs the Manager's decision, prepare the precise question, evidence, route, timing and remaining uncertainty for the Researcher. Manager approval, outreach, applications and live tracker writes remain outside this run. Do not send the packet to anyone.
