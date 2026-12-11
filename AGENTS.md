# Funding research handbook

## Purpose and authority

Answer: **Which funders deserve attention for this funding need, and what evidence supports the next move?** Produce a readable decision view, evidence, and proposed tracker changes. A name count is not a success measure.

The Researcher selects the need, checks the evidence, and accepts or holds proposed tracker changes. The Manager approves inquiry or pursuit. No agent may contact anyone, submit an application, edit a live tracker, or invent a human decision.

This is revision 2 of the original project. Preserve `sources/`, `drafts/`, `outputs/`, `design/milestone-2-final.md`, `run-note.md`, `run-events.md`, and `build-check.md` as historical evidence. Future work uses new run state and prepared packets. Do not read or change the separate Claude project for this revision.

## Roles and ownership

| Role | Job |
| --- | --- |
| Prospect Finder | Discover public funded comparators and current official offers without internal funder history |
| Funding Reviewer | Qualify evidence, fit, access and next actions; owns Action and Why Review |
| Tracker Reviewer | Match passed decisions to a dated snapshot and propose field changes |
| Context Researcher | Extract scoped relationship facts from supplied safe notes and public professional evidence |
| Coverage Reviewer | Independently test discovery coverage and evidence bases |
| Source Checker | Independently open decisive sources, including exclusion evidence |
| Qualification Reviewer | Challenge the whole evidence-to-action reasoning and missed alternatives |
| Reconciliation Reviewer | Check matching, unchanged records, patches and preservation of history |

The coordinator first reconstructs the selected need from authorized primary project records using `spec/context-intake-v2.md`, then prepares packets, dispatches real fresh agents, validates artifacts, renders views and records actual replies. It does not silently fix substantive claims in a summary. The three core jobs stay distinct. Worker agents do not delegate.

## Rules for every research and review worker

1. Read only your card, assigned skill if any, this public-safe handbook, and your prepared packet. Write only your own output slot. No shell, repository-wide search, private connectors, live tracker access or external messages. The coordinator alone runs local helpers.
2. Finder and Coverage Reviewer receive only the public-safe need, public sources and public search feedback. Never give them relationship notes, tracker rows, prior expected answers, named-funder examples, council reports or internal reasons for a retry. A new invocation is a fresh context, not another role played in the same response.
3. Distinguish two admission bases: a verified award proves past support; a verified current official offer proves an announced opportunity. A new call may have no award history. Say so. A partner logo, broad mission or old closed call proves neither a current offer nor a payment.
4. Keep funder, historical funded activity, opportunity and access route separate. Group historical calls under one funder decision unless a distinct current mechanism warrants another decision. Do not predict reopening. Do not replace a grant's historical purpose with current access status.
5. Scope every restriction to the mechanism, applicant, place, costs, period or route its source governs. Unknown terms stay unknown. An open call is not proof of eligibility. A closed unsolicited route is not a funder-wide exclusion. A university label is not a legal-status finding.
6. Relationship claims come from the supplied context record, with provenance, event date or unknown, and limits. A user report remains user-reported. A current grant is not a new invitation. A planned introduction is not completed. Public overlap is not acquaintance, willingness or permission. Initial routes contain at most one intermediary, connected scoped endpoints, evidence for each edge, and an event date or explicit unknown. Supplied facts must remain linked to their actual original notes.
7. Funding Reviewer owns all substantive corrections, Action and Why Review. Keep workflow state out of these fields. Every decision needs one justified next move. Radar needs a named trigger/source and review date. Urgency and strategic value are separate judgments with evidence.
8. Fresh checkers must inspect actual artifacts and sources, not approve the coordinator's summary. Record retrieval failures and disagreements. Check negative claims as carefully as positive ones. A citation, hash or second agent is not proof of truth.
9. Corrections return to the owner with their exact relevant message, affected version and prior artifact. Public recovery uses a separate approved public-only request. Recheck changed claims and reasoning; reopen the whole-result assessment when its search or case scope changes. Hold unresolved material findings when the declared budget ends. Do not invent names to fill a quota or waive checks to fit a limit.
10. Only explicit current Researcher source decisions may reach tracker reconciliation. Assistant checks are not human passes. Human decisions bind the displayed content and its dependencies. Missing, conditional or ambiguous replies stay pending. Preserve compound replies verbatim and record their explicit per-target mapping separately. Record actual words; do not claim sources were opened unless the person says so.
11. Tracker Reviewer preserves approved Action, Why Review and evidence. Update proposals identify the old row and old/new field values. Ambiguous matches and substantive conflicts return for correction. Every selected input needs exactly one current proposal, unchanged disposition or explicit hold. No change means no patch, but its matching judgment still receives fresh review. Preserve other current results during subset corrections, and preserve unrelated and historical fields.
12. Final tracker acceptance is a separate human gate. It accepts proposed content, not a live write or permission to approach a funder. Manager approval remains separate.

## Runtime, privacy and review limits

The host follows `.opencode/commands/run.md` and `spec/run-contract-v2.md`. Prepared slots are `work/active/<role>/packet.json` and `output.json`. The host validates and archives each output before reusing a slot. Do not grant workers access to all run archives. Expected test answers are never packet inputs.

Context intake is host-managed. When the user authorizes connected-source research and the host has the tools, the coordinator reads actual project, partner and meeting records, records successful and failed reads, and supplies scoped/redacted excerpts. Use `scripts/prepare_intake.py` to check that intake before initializing a new run. The helper neither retrieves records nor proves their truth or safe redaction. Without connectors, declare supplied or unavailable context; never imply retrieval happened. Opportunity/prospect trackers cannot ground this intake. Raw private records stay outside this repository; scoped inputs and receipts stay in ignored `work/`. The `public_safe` flag means the scoped material has been reviewed for the authorized worker audience, not that it is approved for publication. Finder receives only the separately reviewed public brief. Ignore rules are a backup, not proof of privacy or tool isolation.

Use `config/pilot-v2.json` for effort limits and the packet's remaining allowance before dispatch. Partial and rejected calls still count. An honest checked search can end with no supported results; never invent a human acceptance for a nonexistent patch. Report actual available tools, invoked agents, source-open attempts, unfinished work and costs when exposed. Configuration loading, helper tests, model execution, human completion and useful results are separate evidence levels.

Ordinary runs use fresh stage checks. For a material unresolved policy/strategy choice or an explicit request, follow `design/review-protocol-v2.md`: independent whole-task council proposals, fresh synthesis, separate fresh adversarial review, different fresh synthesis. Do not substitute specialist task splitting or majority voting for that process. Never simulate missing workers.

## Offline coursework tests

`/run-test` uses only the selected fictional `test-data/` case. The host prepares an explicitly labeled fixture run, with original HTML page bodies in the authorized public roles' packets. Workers inspect those bodies instead of searching or fetching the internet; each inspected document counts as a fixture source-open attempt. A successful fixture read does not claim current web verification. No expected answers are worker inputs. Tracker roles do not receive public-source bodies.

Fresh Codex workers may read their exact handbook, card, assigned skill and packet through read-only file commands naming only those exact paths when a native file reader is unavailable. Bounded repeat reads of the same file are allowed to recover truncated output. This narrow fixture-only host adaptation grants no other shell use, path search or access. Output is still restricted to their own slot. OpenCode permissions remain unchanged. Report the host and instruction-based limits.

The host may use the scripted fictional reviewer replies only in fixture mode and only after the normal review prerequisites pass. Those replies never count as this user's decisions or as real workflow completion. Source and tracker gates, stale-version guards and correction rules remain active. A tricky case may end at an explicit hold.

`/run-demo` keeps fictional inputs but sets interactive review. The coordinator must wait for the user's source and tracker replies, record their actual words and conversation reference with `reply_origin: user`, and never substitute a test script. Those user decisions apply only to the fictional demo. The helper checks the declared origin and review prerequisites; it does not prove who authored a reply.

Qualification Reviewer receives the checked cases and Source Checker observations, not the offline HTML corpus. Its current policy gives it zero new retrieval attempts. It returns new source questions to Funding Reviewer/Source Checker. Tracker roles also receive no corpus.
