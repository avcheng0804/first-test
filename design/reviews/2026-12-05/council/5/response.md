# Council 5: revise the original system through bounded changes

## Recommendation

Keep the three-agent research path and both human gates. Add a small host-run state machine, evidence records, fresh checks, and a separate relationship step after public discovery. Present funders as the main decision unit, with programs and routes underneath. The result should answer: **Which funder merits my attention, why, and what is the next justified step?** A tracker proposal is a later product of that decision.

The original already has useful controls. Its weakness is not the lack of more role prompts. It lacks an explicit discovery completion rule, a model for funder versus call versus route, a bounded correction process, and a readable account of what each approval means. Strengthen those parts without replacing the project with a large framework.

This is a design proposal based on inspected files. I did not run models, browse funding sources, test code, or inspect another council report.

## What the original actually establishes

- `design/milestone-2-final.md`, Part 1, defines five durable standards: traceable need and support type; faithful official evidence and access; correct deduplication and updates; one next action and a radar trigger; no invented relationship agreement.
- Parts 2, 3, and 6 separate discovery, qualification, source review, reconciliation, and acceptance. The Manager approves an inquiry or pursuit. These are sound divisions of authority.
- `AGENTS.md`, rules 2, 6, 7, and 9, protects discovery from internal context, assigns Action to Funding Reviewer, requires current human source passes, and prohibits fabricated approvals.
- `.opencode/commands/run.md`, steps 4 through 7, supplies both human gates and correction loops. It is a command instruction, not evidence of an enforced runtime.
- `run-note.md`, “One thing to fix,” records a real design defect: two old Biodiversidad calls became separate prospects, and one action assumed a successor. The human correction moved them under one funder prospect. This suggests the new data model; it does not justify replacing the historical output.
- `README.md`, `run-note.md`, and `build-check.md` correctly distinguish the observed Codex Work Mode run from OpenCode 1.19.6 configuration loading. The original first path remains incomplete: four source-passed proposals await final tracker decisions; the consolidated Biodiversidad row awaits a fresh source check. Do not make that history appear completed by introducing V2.
- `outputs/source-review.md`, “Human decision and version scope,” demonstrates a useful principle: unchanged records can retain their specific decisions after a neighboring record changes. V2 should enforce this with dependencies rather than require every unaffected record to be approved again.

## Complete run workflow

### 1. Prepare one need and one bounded run

An explicit request to run a named brief is enough to select it. Ask only when the need itself is missing or incompatible. The host validates a public brief containing work, beneficiaries, place, support sought, and known applicant facts. Unknown applicant facts remain unknown. It records optional private context separately and gives Finder only the public brief.

The host declares the run budget, connector availability, tracker snapshot date, and input versions. It shows: “Researching public comparables,” “Checking funding and routes,” “Your source review is needed,” and so on. The host resumes the next authorized stage without asking the user to invoke agents manually. A missing browser, connector, or dispatch capability is a run condition, never a simulated success.

### 2. Run independent public discovery, then check its coverage

Prospect Finder starts with work already underway, as the original skill requires. Search several useful angles: comparable activity, beneficiaries, geographic fit, and support type. Use independent recipient accounts, official funder award records, and project acknowledgments. Several pages quoting one paper count as one source cluster. Search results are leads; decisive evidence must be opened.

Finder produces both candidate records and a coverage log. Each candidate must have a supported payment relationship, recipient, activity, date, source, and reason for comparison. Partner-only leads go into an unresolved lead log with a named next source to check, not into the qualified candidate list.

Use a bounded starting policy that can be tuned after tests: 12 queries and 24 opened pages initially, with at most two expansions of 6 queries and 12 opened pages each. These are effort limits, not target counts. Record work that could not be checked within the limit. Do not claim exhaustive coverage.

A fresh Discovery Reviewer checks the brief against the search cells, source concentration, recency, and discarded leads. One old source cluster or an unsearched relevant category requires targeted expansion while budget remains. A public-only retry brief may also be issued after qualification finds that no candidates support a useful near-term or relationship action. It describes public evidence gaps, not tracker history or private names. Finder may receive its own earlier public results and public exclusions; it must never receive private reasons for those exclusions.

Stop when relevant search cells have evidence or explicit limits and additional work yields no new useful route within the remaining budget. A small result can be honest; an unsupported claim that three names are sufficient cannot.

### 3. Add context after discovery has closed

A separate Context Reviewer reads only approved internal material and documented public professional overlaps. It produces a private relationship packet for Funding Reviewer. The scope starts at direct routes and routes through one intermediary. No bulk contact harvesting or speculative chains.

Every edge records parties, relation, evidence reference, observation date, event date if known, and status: documented active contact, historic contact, planned introduction, public overlap, or unknown. Unknown dates stay unknown. A shared board, event, or collaborator is an overlap; it is not proof of personal contact, willingness, or permission to introduce.

The packet distinguishes a recent grant to the employer from permission to seek a new award. It can justify “Check with the internal grant owner about current fit and any agreed follow-up.” It cannot justify “We have an invitation.” A closed unsolicited route limits that route; it does not erase a supported internal relationship route.

If private context surfaces a funder Finder did not find, add a separate **existing funder review** queue. Label its origin. Never count it as independent discovery, and never send it back to Finder as a seed. If a connector is unavailable, say so and offer supplied local notes as an explicit fallback. A user's reported fact can be recorded as user-supplied and dated, with its limits, rather than treated as connector-verified evidence.

No private packet enters the Git repository. Repo fixtures are synthetic or approved redactions. Public artifacts use role labels and opaque private references that are not valid public citations.

### 4. Qualify funders, opportunities, and routes

Funding Reviewer remains the sole author of Action and Why Review. It opens current official evidence and records comparable awards, verified support type, restrictions, applicant facts, access, timing, and unresolved requirements.

Use three separate concepts:

| Concept | Meaning | Rule |
| --- | --- | --- |
| Funder | Organization whose support merits assessment | One summary per funder and use case |
| Opportunity | A program or call with its own terms | Separate child decision only when it changes the action; old calls can remain evidence |
| Access route | Published application, invited route, internal relationship step, or unknown | Route status does not determine the whole funder's disposition |

A fourth record, a funding example, holds historical recipient, purpose, amount if known, support type, and date. Its purpose must not be overwritten by current access status. This is the simplest cure for the observed tracker error.

The decision view groups records into:

- **Current opportunity:** open, rolling, or invitation confirmed for this applicant. “Invitation-only” alone is not a confirmed invitation.
- **Relationship development:** a documented next internal step could clarify access or fit; manager authority still governs pursuit.
- **Radar:** no justified action now, with a concrete event to watch and a scheduled date to check that event. Do not promise an old call will reopen.
- **Hold:** a decisive conflict, missing fact, unavailable evidence, or review failure blocks a conclusion.
- **Exclude this route or use case:** an exact, current rule conflicts with a known applicant or project fact. Scope the exclusion to the mechanism the evidence covers.

Keep urgency separate from strategic value. Urgency needs a verified deadline or documented timing constraint. Strategic value follows comparable work, scale, support type, and fit. Give a brief evidence-based rationale, not a falsely precise score.

### 5. Check sources and decisions before asking the human

A fresh Source Checker independently opens every source that decides eligibility, access, deadline, support type, or exclusion. A copied URL or Funding Reviewer's summary is insufficient. It also checks whether a source's scope is being expanded beyond one program. An exclusion receives the same scrutiny as a recommendation.

A fresh qualification review then examines the whole need-to-action chain, source concentration, alternative routes, missing internal facts, and whether the result supports a useful decision. This review may share a runtime role template with Source Checker, but it must use a fresh context and produce its own artifact. The coordinator cannot substitute a favorable summary for either check.

Findings name the claim, evidence, material effect, owner, and proposed repair. Funding Reviewer corrects its records; Source Checker verifies source-related repairs. Limit ordinary correction to two rounds. A remaining material defect holds the affected record and is shown plainly. Reasoned disagreement stays in the review record; counting favorable reviewers does not resolve it.

The user's source screen now says: “Do these claims match the linked sources, with the stated gaps?” For each funder show its next action, key claims, decisive links, uncertainty, and review findings. Buttons or chat choices are **Claims match**, **Fix these claims**, or **Hold**. State once that this does not approve eligibility, tracker insertion, or contact. The host can record an explicit chat decision with attribution; it cannot invent the decision or claim that the user opened pages.

### 6. Reconcile only current human-passed records

Tracker Reviewer receives passed qualification records, their valid source decisions, the dated tracker snapshot, and the needed relationship notes. It has no web and no authority to rewrite substantive research. It identifies funder aliases and program identity, then proposes Add, Update, or no change.

Updates are field-level patches: old value, proposed value, reason, and evidence. Historical funding purpose is retained unless new evidence actually corrects that purpose. Access status goes into an access field. A conflict returns to Funding Reviewer through the host; any affected source decision becomes stale. No-change results stay in the audit log but do not create unnecessary tracker proposals.

A fresh reconciliation reviewer checks matching, patch semantics, preserved Action and Why Review, approval freshness, and accidental loss of history. Deterministic validators should do exact-preservation and stale-version checks; the reviewer handles meaning.

### 7. Accept proposed tracker changes, then leave pursuit to the Manager

The final screen asks: “Should this proposed change go into the tracker?” It shows Add or Update, the existing row when relevant, a short diff, the next action, and held questions. Choices are **Accept change**, **Hold**, or **Request correction**. This acceptance records the Researcher's decision; it does not edit the live tracker.

A separate Manager packet contains only accepted matters that need inquiry or pursuit approval, with the specific decision requested. Manager approval remains outside this run unless the project later receives explicit scope to record it. No external message is sent. The run ends as complete only when all required decisions exist; otherwise it reports “Awaiting source review,” “Awaiting tracker acceptance,” or “Completed with held records.”

## Files, interfaces, and enforcement

Make additive changes to the root working configuration. Preserve `sources/`, historical `drafts/`, historical `outputs/`, `run-note.md`, `run-events.md`, and `build-check.md` byte-for-byte. Preserve the original design as historical design. Put new run artifacts under `runs/<run-id>/`; do not overwrite the original run by adopting its old fixed output paths.

| File or interface | Purpose |
| --- | --- |
| `AGENTS.md` | Updated shared boundaries and authority, with no private or named regression examples |
| `.opencode/commands/run.md` | One-request host workflow, stage dispatch, resume, and human gates |
| Existing three agent cards and skills | Expand rules while preserving their three jobs and familiar terms |
| Added cards for discovery review, context review, source check, stage review | Narrow inputs and outputs; no open-ended delegation from worker agents |
| `design/system-v2.md` | Complete design, retain/change map, workflow, review policy, unresolved limits |
| `schemas/` | Compact JSON schemas for need, candidate, claim, route, assessment, review, proposal, human decision, and run manifest |
| `scripts/validate_run.py` | Standard-library checks for schema essentials, IDs, references, state transitions, exact field preservation, and decision dependencies |
| `scripts/prepare_stage.py` | Build minimal permitted input packets and fail if forbidden material is included |
| `tests/fixtures/` and `tests/test_run_contracts.py` | Synthetic cases and deterministic expected errors; isolated from agent inputs |
| `evaluation/` | Test plans, actual run records, evidence inventory, unresolved failures |

JSON should be the canonical machine handoff. Markdown decision cards and familiar `qualified.csv` and `proposed-rows.csv` remain generated views. A sprawling database or graph service is not needed. Keep the old 13 qualified columns in the export where useful, with explicit disposition, urgency, strategic-value rationale, and evidence references added. Claims and routes live in separate records to avoid stuffing every fact into one cell.

A minimal manifest records run status, input versions, host/runtime, role executions, output versions, review references, budget use, and open blockers. A human decision records actor, exact wording or selected option, scope, timestamp, reviewed content fingerprint, and attribution source. User screens show names and readable revision labels; hashes remain in the machine record.

Version invalidation follows dependencies. Changed public evidence invalidates the relevant source check, qualification review, human source decision, proposal, and final acceptance. Changed tracker state invalidates matching and final acceptance but need not invalidate unchanged public claims. Changed relationship facts invalidate dependent route/action claims. Changing one independent funder does not invalidate every other funder's decision. An exact byte match of unchanged records is a useful check, but a dependency change can invalidate an unchanged sentence too.

The host must enforce stage permissions through the real tool surface or isolated packets. Existing OpenCode permission patterns are configuration intent until exercised in that runtime. A prompt saying “do not read” is not a security test. If the available host cannot enforce file-level isolation, send only approved text into fresh contexts and record that this is procedural isolation. Do not claim OS-level sandboxing.

## Board continuity

Keep the original Section 7 board unchanged. Place the revised board beside it, with the same Researcher, Prospect Finder, Funding Reviewer, Tracker Reviewer, and Manager lanes. Attach checking tasks as named side panels within the lane they check, rather than replacing the five lanes with a confusing set of extra lanes.

Label each handoff with its file: public brief, candidates and coverage, private relationship packet, qualification and claims, source review, proposed patch, tracker decision, optional manager packet. Show loops from coverage failure to Finder, source failure to Funding Reviewer, tracker conflict to Funding Reviewer and source review, and final correction to its responsible stage. Branch visible outcomes into current opportunity, relationship step, radar, hold, and scoped exclusion.

Each diagram element carries an evidence status: **Specified**, **Implemented as prompt/config**, **Mechanically tested**, or **Observed model run**. Keep end-to-end completion and useful outcomes in a separate run summary. A side panel explains independent council generation and fresh adversarial review. Another illustrates direct and one-intermediary relationships without implying that public overlap establishes access.

## Design review and runtime review are different processes

This revision's design process is six independent whole-task proposals, then synthesis by a fresh agent. Preserve alternatives and reasons, not vote totals. After implementation, four fresh adversarial agents each inspect the whole implementation against the requirements and test evidence. A different fresh synthesis resolves the findings. Repairs receive verification tied to changed files and versions, and unresolved dissent remains visible.

Do not run that full design council on every funding search. Runtime review has specific triggers and a fixed budget: one discovery check, decisive-source checks, one fresh qualification review, one reconciliation review, and at most two correction rounds per stage. Add whole-run adversarial review when introducing a new domain, changing authority or schema, testing a new host, finding a material contradiction, or making an exclusion with broad effects. If budget is exhausted, hold the affected outcome. Six or nine voices are not evidence of quality.

## Retain/change map

| Original element | Retain | Change |
| --- | --- | --- |
| Five Part 1 quality standards | All five | Make them testable contracts and add coverage, provenance, and approval freshness |
| Three named agents | Jobs and ownership | Add bounded checks and a host that dispatches them |
| Comparable-project discovery | Public independence and payment evidence | Broader search cells, source-cluster checks, adaptive retry |
| Funding Reviewer's Action | Exclusive substantive authorship | Separate funder, call, route, urgency, and strategic value |
| Relationship notes authority | Evidence required for every claim | Support scoped approved retrieval with provenance and explicit fallback |
| Human source review | Required before reconciliation | Plain prompts and dependency-bound decisions |
| Add/Update proposals | No live tracker writes | Field patches, retained history, fresh semantic checks |
| Final Researcher acceptance | Required | Distinguish tracker acceptance from Manager approval |
| Original run evidence | Entire historical record | Add new run evidence; never retcon old statuses |

## Tests and honest evidence

Start with deterministic tests for wrong-stage dispatch, stale or absent human decisions, unauthorized packet fields, changed Action, duplicate identities, missing Update targets, and historical-field replacement. Inject a relationship or tracker sentinel and assert it never appears in Finder's packet. Test dependency changes as well as changed text. These tests validate the host and contracts, not research quality.

Use synthetic source fixtures to test expected useful decisions:

1. Three candidates from one old paper with two closed routes: coverage expansion occurs; no promise of a minimum final count.
2. A university recipient supports comparable work: no blanket “not a nonprofit” rejection; actual applicant wording and applicant facts decide eligibility.
3. A local foundation has one local-only mechanism and one wider program: exclusion stays scoped to the local mechanism.
4. Closed unsolicited applications plus a documented recent employer grant: recommend the supported internal clarification step; do not claim a new invitation.
5. Old call dates without a reopening notice: retain historical evidence under the funder; radar watches a published listing, not an invented successor.
6. Shared conference participation with one intermediary: label overlap, not introduction or willingness.
7. Tracker purpose plus new access status: preserve purpose, patch access.
8. Missing connector: report unavailable retrieval and retain unknowns; local notes are labeled fallback.
9. Correction after human pass: dependent approvals become stale; unaffected records remain usable only if dependencies also remain unchanged.
10. Unchanged evidence and Action: no tracker proposal.

Run an actual new public research test with the target host only after contracts pass. Record queries, opened sources, tools, runtime identity when exposed, budgets, reviewer findings, corrections, and the true human stopping point. A model run without both human decisions is a partial run. A test with synthetic approvals validates gate mechanics but is not a completed real human workflow.

Then compare against a single-agent run with the same brief, sources available at run time, research budget, and human gates. Measure useful justified next moves, missed known routes, unsupported exclusion, source fidelity, human corrections, and time spent reviewing. A separate evaluator should assess both without being told which architecture produced them where feasible. Repeat on a second need with different access patterns. Only those results can support a utility claim.

## Strongest alternative and remaining choices

The strongest alternative is one research agent with the same evidence schema, budgets, public/private split, and two human gates, plus a fresh source checker. It costs less, simplifies coordination, and may match this system on a narrow need. It also weakens the original division of responsibility and makes independent discovery harder to demonstrate once private context enters. Keep it as the comparison baseline rather than dismissing it in advance.

The main risks are review cost, false confidence from many reviewers, source access failures, semantic alias errors, and accidental private-data leakage through host prompts. Another risk is building a validator so large that the researcher cannot maintain it. Keep the executable layer small and focused on states, dependencies, and exact boundaries; leave research judgments explicit and reviewable.

Decisions still requiring real user or test evidence are the normal search budget, acceptable review burden, the private storage and approved connector scope, how many distinct programs the tracker should represent, and the Manager's threshold for pursuit. None prevents implementing the proposed structure. Start with declared defaults, preserve unknowns, and revise those defaults after observed runs rather than calling them established policy.
