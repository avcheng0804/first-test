# Synthesis for revision 2 of the original funding research system

## Decision and scope

Build a small revision of the original three-agent system. Keep Prospect Finder, Funding Reviewer, and Tracker Reviewer, the Researcher's source and tracker decisions, and the Manager's authority over inquiry or pursuit. Add bounded discovery recovery, a separate context packet, fresh checks, and version-bound field patches. The main product is an evidence-backed decision about a funder for this need. The familiar tracker table remains a generated view.

This synthesis read all six complete reports and the original handbook, README, command, three cards, three skills, `design/milestone-2-final.md`, `run-note.md`, `build-check.md`, and public brief. It selects rules for their fit to the user goal and observed failure modes, not the number of reports that proposed them. It makes no claim of a new research run, live permission enforcement, or proven utility.

Change only the original repository. Preserve `sources/`, historical `drafts/`, historical `outputs/`, `run-note.md`, `run-events.md`, `build-check.md`, and `design/milestone-2-final.md` byte-for-byte. New documentation must distinguish original history from revision 2. Do not inspect or adapt the separate demo. No outreach or live tracker changes belong to this work.

Implement prompts and host-side packet preparation, validation, rendering, and status now. Use the available OpenCode 1.19.6 binary to check configuration loading. Do not add a model API client or claim that configuration loading proves live dispatch. The host contract requires actual fresh agents; if the active host cannot dispatch them, it must report that stage as blocked. Public-safe or redacted scoped supplied notes and mocks are the first context mode. Raw private connector ingestion remains proposed or unavailable until its scope and handling are tested.

## A shared assumption that needs changing

All six proposals place comparable funded work at the centre of discovery. Some make a past award mandatory for every admitted candidate. That would miss a useful, newly announced official call with no award history. The user asks which funders deserve attention for a specific need. A current, concrete funding offer can answer that question without proving a prior award.

Keep comparable awards as the main discovery method, but admit two distinct evidence bases:

| Evidence basis | Admission rule | Permitted claim |
| --- | --- | --- |
| `verified_award` | An opened official award, funder record, or authoritative recipient account connects funder, recipient, and comparable funded activity | The funder supported that activity and verified support type |
| `verified_current_offer` | An opened authoritative current program/call names the funder, funded purpose or costs, a real application or inquiry route, and sufficient terms to assess relevance; current status is checked | The funder currently offers this support; prior comparable awards are unverified or absent |
| `unverified_lead` | Mission match, partner logo, vague announcement, unverified status, or a missing decisive funding link | A lead to investigate; no qualified funding or access claim |

A new official call may advance through qualification and human review with `funded_precedent=unknown` or `none_reported_by_source`. Do not call it a proven funding track record. Do not infer applicant eligibility from an open call. An old call with no successor notice cannot use the second basis.

This is a deliberate extension of Finder's job and skill, not a claim that the original already allowed it. Original Part 1 standards 1 and 2 require traceable need, support type, official funding evidence, and faithful access claims. Preserve those purposes and make the future wording explicit about **awarded support versus an announced offer**. Keep the historical standard text unchanged. The provisional inquiry rule can use either verified comparable support or directly applicable current official terms; both still need a usable inquiry route, an exact question, and no established applicable exclusion. A general contact page alone does not pass.

## Small data model, familiar human view

Use one canonical JSON case bundle with nested records. Do not build an entity service, graph database, scoring engine, or CRM. A case groups one funder and one need. It contains historical examples, opportunities, routes, claims, and one or more decisions. A separate decision is justified only when a current mechanism creates a different material choice, timing, eligibility question, or action. Old calls normally remain historical evidence under the funder. Alternative routes need not become duplicate tracker rows.

| Record | Essential content |
| --- | --- |
| Need | Public-safe activity, users, place, support sought, known applicant facts, unknowns, revision |
| Funder | Canonical identity, aliases, origin: public discovery or existing-funder review |
| Funding example | Recipient, actual activity/purpose, support type, award/project dates, source claim references |
| Opportunity | Program/call identity, current or historical status, exact rules and scope, application dates, evidence basis |
| Route | Published application/inquiry, invitation, internal check, direct/intermediary relationship, or unknown; status and evidence dependencies |
| Claim | Statement, subject/scope, fact/inference/unknown, evidence reference, material limits, decisive-for references |
| Evidence | Source or protected reference, passage/locator, source/event dates if known, opened date, retrieval result, content revision |
| Decision | Outcome, Action, Why Review, strategic value and reason, urgency and dated basis, unknowns, dependency references |

Keep workflow state out of Action and Why Review. Their owner remains Funding Reviewer. `outputs/source-review.md` and the reports identify why frozen phrases such as “pending source check” cause confusion after a pass.

Use six attention outcomes: `current_opportunity`, `relationship_development`, `targeted_research`, `radar`, `hold`, `exclude_scope`. An inquiry worth a Manager decision is an Action within a relevant outcome, not a new authority state. Targeted research requires a named fact and bounded next source or internal question; hold means a decisive unresolved blocker. Radar requires a named observable trigger/source and a fallback review date. A recorded date is not an installed monitoring service. Empty radar labels must not conceal a search with no useful result.

Strategic value and urgency remain separate reasoned fields. Do not invent a funding probability or weighted score. “Invited” requires a documented invitation to this applicant for the relevant scope. “Invitation-only” is a policy state. An existing grant does not create a new invitation. A scoped rule excludes only the supported mechanism, route, applicant class, place, costs, or period. Unknown legal form cannot support rejection. A university recipient does not establish that universities are outside nonprofit categories or that another applicant is eligible.

Render `qualified.csv` with the original 13 columns, followed by Evidence basis, Outcome, Strategic value, Urgency, Revisit trigger, and Review status. Mark offered support as offered, never as an award. Render `proposed-rows.csv` with the existing proposal columns plus field-change detail. These are projections, not separately editable truth.

## Runtime path and authority

1. **Prepare.** An explicit named-need request starts the run. Record date, brief, budgets, actual host capabilities, allowed inputs, tracker snapshot, and context availability. Missing amount or legal status remains unknown unless it prevents the next decision. The host builds the public packet before consulting private context. It shows stage, completed work, limits, and the next human decision.
2. **Discover.** Finder searches public sources across relevant activity, geography, recipient analogues, methods, and support types. Include recipient/award evidence and current official funding offers. Log queries, source origins, dates, funding basis, unverified leads, failures, and gaps. Multiple pages repeating one paper count as one source cluster. No fixed number of names ends the search.
3. **Check coverage.** A fresh public-only Stage Reviewer checks the full brief, ledger, and candidates. It requests a specific missing branch or reports a bounded limitation. Finder corrects within the expansion budget. Freeze each completed public batch before context joins; later public batches append their provenance rather than rewriting the first batch.
4. **Add context, then qualify.** Context Researcher reads only supplied or approved scoped material. It can add explicitly labelled existing-funder review entries, including a funder named by the user. Those are not public discoveries. Funding Reviewer receives the frozen public batch and context, but no tracker, opens official sources, and writes the cases and Actions.
5. **Check evidence and decisions.** A fresh Source Checker independently opens every source decisive to each next move or exclusion. It records actual retrieval and supported scope. A separate fresh qualification review checks the whole result against the need, including omissions, poor actions, and false exclusions. Neither is the author or a coordinator summary. Return substance to Funding Reviewer; verify fixes. A failed retrieval cannot support a claim of independent current verification. It may support a conservative research action that does not depend on the unread claim, with the limit visible.
6. **Recover discovery where useful.** If qualification leaves no useful public route or exposes a missed public branch, request another bounded expansion when a concrete gap remains. Send only the public need, public findings, and missing branch. Do not leak private names or relationship reasons back to Finder. Closure of every route alone does not justify endless search or fabricated replacement names.
7. **Human source gate.** Present every decision, including scoped exclusions and holds. Ask: “After checking these links, do the claims and their limits match? Choose Evidence matches, Needs correction, or Hold.” Explain that this reviews the evidence record, not eligibility, tracker inclusion, or contact. Record the actual reply and displayed scope. Do not claim the person opened sources unless they say so. Missing and ambiguous decisions remain pending. Only current explicitly passed decisions can reach reconciliation.
8. **Reconcile and check.** Tracker Reviewer receives only those decisions, their current gate records, the dated tracker, and necessary context. It has no web and cannot rewrite research. It proposes Add, Update, or no change using field patches and identity evidence. A fresh reconciliation review checks the actual input rows and patches. Clerical defects return to Tracker Reviewer. Substantive conflicts return to Funding Reviewer and affected source checks and human approval.
9. **Human tracker gate.** Ask: “Accept this proposed Add or Update, hold it, or request a correction?” Show before, after, why, Action, and retained historical facts. Acceptance means accepted proposed content, with no live write. Record the exact patch version and tracker snapshot. End with accepted proposals, holds, exclusions, unchanged records, unfinished work, and search limits.
10. **Manager boundary.** Prepare a concise Manager brief where the next Action calls for inquiry or pursuit: exact step/question, evidence, route, remaining risk, and timing. No Manager decision is inferred. No message is sent. Any later recorded Manager approval binds the exact action and material dependencies; changed substance needs a new decision.

## Relationship scope and privacy

The initial mode consumes public-safe or redacted scoped supplied notes and mocks, including dated user statements with their actual provenance. An unavailable connector is reported as unavailable; local notes never masquerade as successful internal retrieval. Approved connector work can be added later without changing the contracts.

Permit documented direct routes and one intermediary. Record each edge's parties or private role labels, type, source, event date if known, observed date, and status: user-reported grant, documented past/current grant, contact, planned/completed introduction, overlap, willingness, or explicit invitation. Both links in a two-edge route need evidence. Public board membership, employment, or collaboration proves only the stated overlap. It does not prove acquaintance, willingness, authority, or an introduction.

A relationship-development decision needs relevant funding fit plus a concrete worthwhile internal check or supported route. It is not a place to retain every inaccessible funder. A closed unsolicited policy and a recent employer grant can coexist; the supported action may be to check with the internal grant owner, with no new invitation assumed.

Real private material stays outside the repository. First committed tests use synthetic names and notes. The host gives each agent the least permitted packet; expected test results are never role inputs. Packets and path validation reduce leakage but do not prove OS isolation. If tools cannot enforce boundaries, label them instruction-based and test actual payloads for canaries. Never describe a loaded OpenCode permission declaration as a live denial or as enforcement of a Work Mode run.

## Adjustable pilot defaults

These are explicit ceilings to make the first build usable. They are not validated quality thresholds and do not force spending or result counts. Store them in one configuration file and report actual use. Failed fetches consume source-open attempts. Cache/quotation use is labelled and never counted as a successful independent open.

| Work | Pilot default |
| --- | --- |
| Initial discovery | 12 queries, 24 source-open attempts |
| Discovery expansion | At most 2 rounds, each up to 4 queries and 8 opens; combined discovery maximum 20 queries/40 opens |
| Coverage review | Up to 6 independent opens across the run |
| Funding qualification | Up to 30 opens and 6 targeted queries across all decisions and corrections |
| Source verification | Up to 30 opens and 6 targeted queries across all decisions and corrections |
| Context | Supplied scoped notes plus at most 8 public opens, at most 2 overlap leads per funder, depth at most 2 edges |
| Correction loops | At most 2 correction cycles per stage/affected submission; then hold the unresolved part |
| Routine agent invocations | Plan for 8 initial invocations; hard ceiling 24 including normal corrections and expansion |
| Runtime council when triggered | 3 whole-task proposals, fresh synthesis, 2 fresh whole-task adversarial reviews, fresh final synthesis; 7 extra invocations |
| Council evidence repair allowance | At most 1 additional independent evidence check and 1 owner correction plus fresh verification; 3 extra invocations; reuse unspent research limits |

The ordinary open ceiling is therefore 114, allocated as above, rather than an unlimited allowance for each role. Unspent capacity can be reassigned by the host only with an explicit recorded budget revision within that total. A council does not silently multiply the research budget. Token/cost fields are optional when the host exposes them; never fabricate usage. No decisive check is waived to fit a cap. Log unqualified candidates and blocked decisions; process a supported subset and show what remains.

Do not impose a universal expiry on old awards. Search recent sources first where useful and record the newest evidence found; historical evidence may remain valid history. Verify current access at run time, with dates and limits. Test whether these budgets and reviewer counts earn their cost.

## Council generation and adversarial challenge are distinct

Routine discovery, source, qualification, and reconciliation checks are not the runtime council. They have specific handoff tasks. A runtime council, when triggered, must contain independent members who each address the **whole need, complete case set, alternatives, omissions, and next-move policy**. Do not rename specialist reviewers as council members.

Trigger it on the user's request; a material policy/schema change affecting decisions; or a consequential unresolved conflict after one correction, such as broad exclusion of the useful set or competing access interpretations. A new domain triggers it when material decision rules are unfamiliar, not for every new geographic word. A documented relationship being the only route does not alone require a council if the evidence and action are clear.

Freeze an authorized packet. The three members receive the same whole task and evidence, not peer outputs or prior approval labels. A fresh synthesizer receives their complete reports and chooses by evidence, cost, and user goal, preserving meaningful dissent. Then two new adversarial members each challenge the full proposed resolution and evidence. A different fresh synthesis resolves those findings. No member should be the author, an earlier member, or the earlier synthesizer for that review episode. Extra retrieval is a bounded shared evidence task, not six separate searches. These invocations must be real and logged; if unavailable, mark the exception unresolved rather than simulating independence.

The current development process remains the user-authorized **six independent designs plus fresh synthesis**, implementation, **four fresh whole-task adversarial reviews plus fresh synthesis**. Runtime defaults do not replace that custom process. Each material finding records affected requirement/version, evidence or reproducer, severity, owner, disposition, verification, and residual dissent. Closure requires inspection or a repeated failure test on the fixed artifact. A coordinator's statement and a vote count do not close a finding.

## Exact version gates and patch semantics

Use canonical JSON serialization with stable key order. A decision fingerprint includes its substantive record and transitive material dependency fingerprints: need/applicant facts, evidence claims, opportunity terms, and context facts. A review also binds its stage input set and policy version. Stable funder names or revision labels are not sufficient. Archive old snapshots and append review events; compute current validity rather than deleting history.

Source checks can remain valid for unchanged claim dependencies when only Action changes, but qualification review and human source approval must be renewed. All dependent tracker proposals and acceptance become stale. This avoids repeating unrelated retrieval while preventing an old evidence check from approving a new conclusion.

| Change | Must become stale |
| --- | --- |
| Award, support type, eligibility, route, relationship fact, or shared source meaning changes | Affected claim checks, affected decisions and qualification review, human source approvals, proposals, tracker acceptance |
| Action or Why Review changes | Qualification review, human source approval for that decision, dependent proposal and acceptance; any newly relied-on claim also needs source checking |
| Identity merge/split or decision scope changes | Affected decision and downstream checks; reconfirm relevant evidence scope |
| Tracker snapshot changes | Reconciliation, proposal checks, tracker acceptance; source work only if substance is affected |
| Unrelated decision changes | Its dependency closure only; prove other dependencies unchanged |
| Formatting changes only | No substantive invalidation if canonical content/dependencies match; record rendering revision |

For an Update, store existing row ID, match basis, target snapshot fingerprint, and per-field `old`, `new`, reason, and source decision references. Application to a mock requires every old value and the target snapshot to match. Store the prior record; do not erase it. Historical purpose, recipient, support type, amount, and dates cannot be replaced by current access text. Correcting actual historical error requires Funding Reviewer evidence, renewed source approval, explicit supersession, and a visible patch. If the legacy field mixes meanings, Funding Reviewer drafts an append or migration; Tracker Reviewer cannot invent a substantive merged sentence. Default to preserving the existing field and proposing a separate access field or dated note for review.

Reject missing Update targets, duplicate proposals, empty changes, stale decisions, changed Action/Why Review, missing exclusion scope, empty radar trigger, and claimed invitation without the required evidence reference. Structural checks cannot prove the truth of a source or whether a human acted. Human events need actual host-observed reply attribution and exact displayed scope; an `actor: human` JSON field is not proof. Synthetic decisions work only in a declared fixture mode and never count as completed real human gates.

## Alternatives and unresolved tests

The strongest smaller option uses the same contracts and two human gates with the three original agents, one fresh source/logic checker, and host-managed discovery and patch checks. Reports 2, 3, and 4 favour variants of this cost-saving alternative; report 4 also permits one checker to combine source and qualification reasoning. Use separate fresh source and whole-result reviews initially because a correct quotation can still support a poor next move, and a thin candidate universe may escape row checks. Compare the merged-check version later at equal total budget; do not make separate reviews permanent on faith.

A flat CSV remains simpler for small cases, but the observed lost history and mixed call/route claims are reasons to use nested JSON and generate the sheet. Do not normalize beyond what preserves these distinctions and approval dependencies. The single-agent plus fresh-checker design from report 5 remains a valid same-budget baseline, not an assumed inferior option.

The shared mandatory-award assumption is rejected for verified current offers, as explained above. A strict award-only discovery variant is still useful for comparison: measure whether it misses actionable first-cycle programs and whether the broader variant admits vague announcements. No report or synthesis establishes the Manager's staff-time threshold, best budget, actual connector scope, or utility. Keep those as pilot questions, not reasons to delay the concrete build.

## Board content beside the untouched original

Populate the new revision area at `2094:1067`, preserving the original Section 7 diagram. Retain five lanes: Researcher, Prospect Finder, Funding Reviewer, Tracker Reviewer, Manager. Main handoffs are public brief → discovery and coverage → cases with context → source checks and human evidence gate → passed decisions plus dated tracker → field patches and fresh review → human tracker acceptance → optional Manager decision. Put helper checks inside or attached to the responsible stage, not replacement lanes.

Label files on arrows and draw four return loops: coverage to Finder; source/action corrections to Funding Reviewer; tracker substance conflicts back through qualification and source review; clerical patch fixes to Tracker Reviewer. Show separate outcome labels for current opportunity, relationship check, targeted research, radar, hold, and scoped exclusion. At discovery, distinguish verified award, verified current offer, and unverified lead instead of pretending every offer already has a recipient.

Use detail panels for the whole-task council followed by fresh adversarial review, and for the private direct/one-intermediary context path after public freeze. Show configured, mechanically tested, observed model execution, human-gated completion, and utility evidence as separate statuses with references. At this stage the new research behavior is specified/configured, not observed. Actual board creation alone does not prove runtime behavior.

## Build interfaces and priorities

Implement one compact contract and a few tools, not a workflow framework.

| Path | Build now |
| --- | --- |
| `AGENTS.md`, `README.md` | Future-run authorities, evidence bases, boundaries, history policy, clear operation/status language |
| `.opencode/commands/run.md` | Real named-agent dispatch contract, packets, stage/resume rules, checks, budget stops, exact human prompts; no simulated agent execution |
| Existing three cards and skills | Preserve jobs; change fixed old output paths to prepared stage packet/output paths; include two discovery evidence bases and patch ownership |
| Support instructions | Context Researcher, Source Checker, Stage Reviewer; one explicit whole-task council/review protocol with separate author, synthesis, adversarial, final-synthesis invocations |
| `design/revision-v2.md` | This scoped design, original-standard mapping, alternatives, defaults, board content |
| `spec/run-contract-v2.md`, `schemas/run-v2.schema.json` | Compact canonical contract, stage requirements, field meanings, fingerprints, review invalidation |
| `config/pilot-v2.json` | The adjustable budgets and runtime council triggers/counts above |
| `scripts/run_tools.py` | Standard-library `init`, `prepare`, `validate`, `render`, and `status`; no model API client |
| `tests/fixtures/v2/`, `tests/test_run_v2.py` | Synthetic success/failure cases, expected decisions, gate and preservation checks |
| `design/revision-v2-review.md`, `design/revision-v2-status.md` | Findings, verified fixes, preserved dissent, test evidence and untested claims |

Keep new canonical run files to: `manifest.json`, `discovery.json`, `cases.json`, `reviews.jsonl`, `human-decisions.jsonl`, and `proposals.json`. The manifest references the public brief and dated tracker snapshot. Put protected context outside the repository, exposing only safe reference/status fields when needed. Archive immutable changed snapshots under `revisions/`; do not maintain several competing current copies. Generate candidates, qualified CSV, decision brief/source-review view, proposed-row CSV, and tracker-review view from those records.

`prepare(stage, run)` validates prerequisites and emits an exact input packet, output contract, and dispatch request. Use fixed ignored paths `work/active/<role>/packet.json` and `work/active/<role>/output.json`, so each OpenCode card can read only its packet and write only its output. Host archives outputs into run state, then clears each role slot before the next fresh invocation. Never grant `**/runs/**` access. A reviewer packet contains the actual authorized artifacts it must inspect, not just a coordinator summary. Reusing a role slot is acceptable only after archiving and clearing it; council peers must never receive previous peer output. The host owns preparation and archival, while workers have no shell or broad file reads. The host invokes a real fresh agent, records invocation/capability evidence, validates its output, and moves to the next stage or correction. Packet preparation is not execution. `validate(run, stage)` fails with a specific blocker and affected decision IDs. `render(run)` shows names, revision labels, claims, limits, and diffs; digests remain in audit files. `status(run)` states what actually completed and the next required action. Reject output paths outside the configured run root and packet paths whose resolved targets escape the permitted input roots.

Minimum interface fields are deliberately small:

- Every canonical record: `id`, `revision`, `kind`, `producer`, `payload`, and `depends_on` as `{id, revision, digest}` references. The host computes digests; an agent-supplied digest is not trusted.
- Review event: `id`, `stage`, `invocation_id`, `targets`, `dependencies`, `verdict`, and `findings`. Each finding has severity, affected record, evidence, requested repair, disposition, and verifier reference.
- Human event: `id`, `gate` (`source` or `tracker`), `origin` (`observed_user_reply` or `synthetic_fixture`), reply text/reference, timestamp, displayed targets/dependencies, and per-target decision. Only the host records these from actual replies; workers cannot write this file.
- Proposal: `id`, `revision`, `decision_ref`, `source_approval_ref`, `operation`, `existing_row_id`, `snapshot_digest`, `match_basis`, and `changes` with old/new/reason/source references. Adds have no existing target; Updates require one.
- Manifest: schema/policy version, run mode, public brief reference, approved context mode, tracker reference, budget/usage, actual dispatch log, capability limits, artifact revisions, and derived stage/blockers. Do not store an unqualified global `approved=true` flag.

Stage prerequisites are exact: qualification requires a frozen public batch and a completed coverage verdict, even when the verdict records remaining limits. Human source review requires current source checks and qualification review, or an explicit held decision with the unresolved finding visible. Reconciliation filters to decisions with explicit current human source passes and no unresolved blocking finding. Tracker acceptance requires current reconciliation review and the exact patch/snapshot. An excluded or held decision can be reviewed as a conclusion; a hold does not become a usable opportunity. Batch-level review binds the complete reviewed set so new decisions cannot silently inherit it. Unchanged decision approvals may survive only when their full dependency closure and applicable policy are unchanged; newly added or affected decisions get the necessary fresh review.

Priorities in order:

1. **Correct contracts and role instructions.** Two funding bases; scope and ownership; public/private packets; exact human states; history-preserving patches. Check every old fixed-path reference for conflict. Record historical-file hashes before edits.
2. **Implement and test mechanics.** Validate per-decision dependencies, synthetic versus real human events, stale approvals, private canaries, exact Action preservation, old-value/snapshot checks, and generated human views. Test resume and pending states. Keep semantic errors distinct from structural validation.
3. **Exercise decision regressions.** One old source cluster and closed routes; new official call with no prior awards; vague announcement; university/legal-status mistake; one-program service area; old call without successor; current employer grant plus closed unsolicited route; planned introduction; public overlap; unavailable connector; inaccessible decisive source; history-preserving access update; no-change row; changed shared source; one changed versus unrelated unchanged case; ambiguous human reply. Each fixture states supported useful moves and forbidden claims. Expected answers stay outside role packets.
4. **Verify the build and review it.** Load configs in OpenCode 1.19.6 and report that exact test level. Run meaningful mechanical tests. Inspect staged changes for historical mutation and private material. Complete the authorized four independent whole-task implementation reviews and fresh synthesis; fix and verify material findings. Populate the revised board with honest status.
5. **Separate later evidence.** A real research run must log actual dispatch, opens, limits, cost when available, and true human stopping points. Only both actual human gates establish full-path completion. Then compare at the same total budget with a single-agent baseline, test a second need, and measure useful next moves, missed routes, false exclusions, source fidelity, preserved history, and human review time. None of these results is claimed by this implementation plan.
