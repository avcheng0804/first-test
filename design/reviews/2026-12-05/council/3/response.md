# Independent whole-system proposal 3

## Recommendation

Keep the three core jobs and both human gates. Make the unit of decision a funder with one or more distinct opportunities and access routes. Add a bounded discovery loop, a separate context pass, independent source checks, fresh stage review, and explicit return paths. The useful result is a short list of next moves backed by evidence, plus a clear account of why other leads are held, monitored, or excluded.

The present design already has sound controls: independent discovery, an owner for Action and Why Review, row-level source review, no invented introductions, and final human acceptance. Its main gap is what happens when a stage yields too little useful work or a claim fails. A linear handoff can faithfully pass along a weak search. A source check can correct one bad row while leaving the lack of useful prospects untouched. The revised process needs both row correction and whole-run recovery.

This report proposes a design. It does not claim any new runtime behavior or successful research run. I inspected the original project only and did not inspect another council report or the separate demo implementation.

## Evidence from the original

All paths below are relative to `first-test-original/`.

| Inspected source | What to retain or repair |
| --- | --- |
| `AGENTS.md`, Purpose, Folders and handoffs, rules 2–9 | Keep discovery isolation, evidence fidelity, ownership of Action, current-version human gates, no fabricated approval, and no live edits. Expand the relationship-note rule into a controlled context package without treating public overlap as a private relationship. |
| `.opencode/commands/run.md`, steps 1–8 | Preserve named subagent dispatch and the two explicit stops. Add checkable handoff contracts, fresh checking, automatic correction loops, coverage recovery, and stage state. |
| `.opencode/agents/prospect-finder.md`, rules 1–6, and `trace-a-comparable-project/SKILL.md`, rules 1–4 | Keep comparable funding as an evidence threshold. Add source variety, search accounting, and bounded expansion. Do not impose a fixed candidate quota. |
| `.opencode/agents/funding-reviewer.md`, rules 4–6, and `check-funding-and-access/SKILL.md`, rules 3–5 | Separate opportunity, funder, route, urgency, and strategic value. Narrow exclusion scope. Keep one next action per decision and the Funding Reviewer's ownership. |
| `.opencode/agents/tracker-reviewer.md`, rules 3–5, and `reconcile-tracker-rows/SKILL.md`, rules 1–4 | Keep stale-approval blocking and exact substantive-field preservation. Add field-level updates, preserved history, and a fresh reconciliation check. |
| `design/milestone-2-final.md`, Parts 1–4 and 6 | Retain all five quality standards, their provenance, and the original first path. The historical design belongs beside a proposed revision, not beneath an unmarked rewrite. |
| `design/milestone-2-final.md`, Parts 5 and 7 | Retain the original five-lane map. The revised board must show loops and handoff files, not merely extra role names. |
| `run-note.md`, One thing to fix | The funder/program distinction already failed in the original run. Historical awards can support a broader funder decision without implying a future call. |
| `outputs/source-review.md`, Human decision and version scope | Preserve explicit attribution and row-level approval carry-forward only when the complete approved dependency set is unchanged. Its existing wording correctly avoids claiming that every source was opened. |
| `README.md`, Run in OpenCode and Current run status; `build-check.md`, OpenCode configuration check | Keep the distinction between a Codex run and configuration loading in OpenCode 1.19.6. The recorded run has pending human decisions and is not a completed end-to-end test. |

## What the result must mean

A funder is an organization. An opportunity is a particular program, call, or funding mechanism. A route is a way to seek access or learn whether access is possible. They are linked objects, not interchangeable fields.

Use one funder decision card when its next move is the same across historical awards. Use separate opportunity decisions when verified current programs have different eligibility, timing, or actions. Preserve each historical award as evidence with its own terms. Do not merge program restrictions into funder-wide policy. Multiple routes can remain visible beneath the same decision, including a closed public route and a possible relationship route.

| Decision category | Evidence needed | Next move |
| --- | --- | --- |
| Current opportunity | Verified open or rolling route, or a documented current invitation; fit and terms stated with unknowns | Prepare a specific internal decision for the Manager, including any unresolved eligibility question. No contact is sent. |
| Relationship development | Verified fit plus a documented direct or one-intermediary path, with its limits | Verify a named missing fact internally, or seek the Manager's decision on a supported next step. An overlap alone supports research, not outreach. |
| Radar | Fit worth retaining, no supported immediate move, and a concrete observable event or dated check | Revisit at the published trigger, or on a stated date to check a named official source. No prediction that an old call will reopen. |
| Research hold | A material missing, conflicting, inaccessible, or stale source blocks a useful decision | State the exact fact, evidence owner, and bounded next research step. |
| Excluded for this route/use case | An applicable official rule or documented human decision supports exclusion | Record the scope and source. Keep other routes or programs open unless the rule also applies to them. |

An invitation-only policy is a route status. It is not by itself a funder exclusion. A grant to the employer is relationship evidence. It does not establish a new invitation. A university recipient is evidence about that award; it is not proof that the program excludes nonprofit applicants or proof of the applicant's legal status. A service-area restriction applies only to the mechanism the source actually governs.

Each decision also has separate urgency and strategic-value fields. Urgency derives from a verified deadline or a dated dependency. Strategic value derives from fit, support type, scale where known, and credible access evidence. Do not hide these judgments inside a numerical score. A strong strategic prospect may have no immediate deadline.

## Complete workflow

### 0. Start and isolate inputs

The Researcher asks for one run against a named funding need. That request selects the brief; do not ask again. The host checks that the brief states work, users, place, funding need, and known applicant constraints. Missing information need not stop discovery if it can remain an explicit unknown. A missing choice of funding need does stop dependent work.

Create a run manifest with run date, brief revision, allowed inputs by role, budget, runtime, and output locations. The host makes a public discovery package that excludes tracker rows, known-funder lists, relationship history, expected answers, and design examples. Private input locations stay outside version control. A context manifest records which user-approved materials are available without copying private content into the repository.

### 1. Independent public discovery

The Prospect Finder searches from the funding need and comparable activity. It traces funded projects through recipients, official award records, current funder portfolios, and credible project accounts. Search across more than one plausible branch: close activity matches, adjacent methods or delivery models, place-based support, and relevant support types. Branches are selected from the need, not imposed as universal funder categories.

Record search date, query, source class, relevant result, evidence age, and unresolved gaps. A single old paper can start a trail but cannot be the only basis for declaring the search complete. A partner-only lead remains a lead needing funding evidence and cannot silently become a qualified candidate. The output includes candidates, rejected discovery leads with reasons, and a coverage note.

Suggested initial budget: up to 12 search queries and 20 source openings, then up to two expansion rounds of 6 queries and 10 openings each. These are proposed defaults to test, not quality guarantees. Stop early for diminishing useful evidence; do not fill a quota. If the budget ends, report what remains uncovered. Search success is varied relevant evidence and useful decisions, not a target number of names.

### 2. Fresh discovery review and return loop

A fresh reviewer receives the public brief, search log, candidates, and cited public sources. It does not receive private context or expected fixture names. It tests whether the search became anchored on one source, omitted a plausible branch, relied on stale evidence without current follow-up, or confused a partner with a funder.

The reviewer issues specific findings tied to artifacts and evidence. The host returns actionable search gaps to the Finder within the remaining budget. The reviewer checks the corrected submission. If the limit is reached, the finding remains visible as a limitation. A coordinator cannot turn a weak search into a pass by summarizing it.

### 3. Context and relationship pass after discovery

Freeze the first independent candidate set before introducing context. A separate context role reads only user-approved internal material and relevant public professional sources. It prepares a private context package for the Funding Reviewer. It may also identify existing funders from approved records for a separate, explicitly labeled existing-funder review. Those entries must never be represented as discoveries by the Finder.

Each relationship edge records the parties or private role labels, relationship type, dated source, date of the underlying event where known, last checked date, status, and limits. Distinguish past grant, active grant, direct contact, planned introduction, completed introduction, public overlap, expressed willingness, and current invitation. Unknown interaction dates remain unknown.

Initial scope is direct relationships and one intermediary. A public professional overlap can suggest who might know whom, but cannot establish a connection, willingness, or permission to contact. Do not crawl multi-hop personal networks. Do not send messages. If a connector is unavailable, report that fact and use supplied local notes only when their provenance and limits are explicit. No fake retrieval and no private data committed to the repository.

This pass creates a view of what is documented. The Funding Reviewer still owns the inference about what to do next. The relationship package is not a source of automatic eligibility or permission.

### 4. Funding qualification

The Funding Reviewer receives the public brief, completed discovery, approved context package, and any existing-funder review entries. It does not receive the tracker. It opens official funding and access sources, separates past awards from current rules, and writes the decision records and claim ledger.

Every material claim states its scope: funder, program, call, route, applicant, place, or period. Each claim links to the supporting evidence and records verified, unknown, disputed, or inaccessible status. Prioritize qualification using evident fit and usefulness, then log unfinished candidates if the run budget prevents full review. Do not silently drop the remainder or claim comprehensive qualification.

The reviewer writes one next action and Why Review for each decision, including who must act, the exact question or task, and the evidence that makes it worth doing. It may recommend an internal check or a Manager decision, but cannot approve either itself.

### 5. Fresh source and decision review

A fresh source checker independently opens every decisive source used to support funding, current access, restrictions, exclusion, and claimed opportunity status. It must also check negative claims, since a false rejection can be more harmful than a weak recommendation. Public checks do not verify private facts. An authorized fresh check of the private evidence package validates claimed relationship edges and dates without exposing them publicly.

The checker records what it actually opened, when, the relevant passage, whether it supports the scoped claim, and retrieval failures. It does not merely read the Funding Reviewer's summaries. A second fresh stage-review context evaluates the complete qualification submission: whether evidence supports the category, action, urgency, and strategic judgment; whether omissions matter; and whether a route restriction was generalized.

The Funding Reviewer resolves findings or records reasoned disagreement with evidence. The fresh reviewer verifies the fix. Any unresolved material finding holds the affected decision. At most two automated correction cycles per stage are proposed initially; then escalate a specific unresolved question to the Researcher. This bound must never become permission to wave a finding through.

If qualification removes most apparently useful routes or exposes source concentration that discovery missed, the host starts an adaptive discovery round if budget remains. Return only public, need-based gaps to the Finder. Do not send private funder names, relationship facts, or tracker history. Zero useful results may be an honest outcome, but it needs a visible coverage and budget account.

### 6. Human source gate

Show plain decision cards: funder and opportunity, reason to pay attention, what the evidence proves, what remains unknown, source links, relationship limits, suggested next move, and any unresolved reviewer concern. Put hashes and technical identifiers in a collapsed audit section or machine files.

Ask a precise question: “Does this card state the evidence and its limits correctly? Confirm this evidence summary, request these corrections, or hold it.” Explain that this does not approve contact or decide tracker inclusion. A human may confirm the summary without independently opening every link; record exactly what they did and do not embellish it.

Only explicit human confirmation for the current decision revision may pass. Missing replies are pending. Corrections return to the Funding Reviewer, then the affected independent checks and this gate. Other unchanged decisions may proceed only if their full dependencies remain unchanged.

### 7. Reconciliation and fresh check

The Tracker Reviewer receives only human-confirmed decisions, their approval records, the dated tracker snapshot, and the relevant relationship facts. It matches funder and opportunity identity, preserves substantive fields, and proposes Add or a field-level Update. It reports unchanged decisions separately without proposing a change.

An Update shows old value, proposed value, source, and reason. Historical funded activity is retained when current access changes. If the old schema mixes them in one cell, propose a migration or append a dated access note; do not replace historical funding purpose with access status. Do not overwrite unrelated tracker content merely because it is absent from the new research.

A fresh reconciliation reviewer checks identity, duplicates, field preservation, the human gate, tracker snapshot version, and update scope. Semantic conflicts return through the Researcher to the Funding Reviewer. The Tracker Reviewer cannot repair the underlying Action or funding claims. Its own clerical errors return to it, then to fresh reconciliation review.

### 8. Human tracker gate and Manager handoff

Show the proposed change and its practical effect. Ask: “Include this change in the proposed tracker update, hold it, or request a correction?” Record the reply and reason against the proposal revision. This is acceptance of a proposed change, not an edit to the live tracker.

For accepted decisions that merit pursuit, produce a short Manager brief: proposed step, why now, evidence, remaining risk, resource need, and the specific approval sought. The Manager remains the authority to approve inquiry or pursuit. A task ending at research review can mark this handoff ready without asking for a Manager decision in the same run. No outreach or live tracker write occurs.

### 9. Close honestly

Return accepted proposals, pending human decisions, held findings, exclusions by scope, unchanged records, radar triggers, and coverage limits. Distinguish “research complete, awaiting source review,” “source review complete, awaiting tracker review,” and “proposals accepted, Manager decision pending.” A radar card is a documented trigger, not a scheduled monitoring service unless the user separately requests scheduling.

## Review architecture and cost

The one-time design exercise uses six independent whole-task proposals, then a fresh synthesis. The synthesizer compares reasoning against requirements and evidence, records choices and dissent, and does not use a vote count as justification. After implementation, four fresh agents critique the whole design and implementation independently, followed by a fresh synthesis. Those reviewers inspect the resulting files, state machine, test evidence, and user decision screens. They should receive the requirements and artifacts, not council reports presented as an answer key.

Every material finding has an owner, affected artifact/version, severity, claim, evidence, proposed remedy, resolution, and fresh verification. “Disagree” is an available resolution only with evidence and an explicit consequence. A dissent log preserves unresolved alternative interpretations. Synthesis does not erase findings merely to produce a unified story.

Do not rerun a six-member council for every ordinary prospect. A normal run uses fresh stage review contexts and a fresh source checker, with two correction attempts per stage. Trigger a fresh whole-run adversarial review when there is a new operating policy, a changed evidence schema, a material unresolved reviewer disagreement, a new kind of access inference, or a failed regression. A new model/runtime requires calibration and targeted boundary tests before claims of equivalent behavior.

The host records tool and model-call cost, retries, sources checked, and human time. Stop at the declared budget and label unfinished work. Use the first pilot to set practical token/time bounds; the suggested search limits above are only starting defaults. Do not sacrifice a decisive check to fit a budget and still label its row verified.

## Files and interfaces

Keep the old recorded run untouched. Write new run data under `runs/<run-id>/` and keep private context outside the repository. Keep all historical `sources/`, `drafts/`, `outputs/`, `run-note.md`, `run-events.md`, and `build-check.md` intact. The new docs can link to them as prior evidence.

| File or interface | Owner and contents |
| --- | --- |
| Updated `AGENTS.md` | Shared roles, public/private boundary, ownership, review contracts, human authority, and immutable history policy. |
| Updated three existing cards and skills | Retain names and jobs; expand their inputs and permitted run-output paths to the new contract. Resolve all old hardcoded-path conflicts. |
| Updated `.opencode/commands/run.md` | Host dispatch sequence, stage state, budget, return loops, human stops, and honest error handling. |
| New helper cards | Context researcher, source checker, and stage reviewer. Fresh invocation for each review; constrained inputs by stage. No outreach. |
| `design/revision-v2.md` | Complete revised design, retain/change map, outcomes, board content, tradeoffs, and status matrix. |
| `specs/run-contract.md` and JSON schemas | Canonical record definitions, state transitions, allowed input manifests, dependency rules, and testable invariants. Keep these small enough to maintain. |
| `runs/<id>/manifest.json` | Input references and revisions, actual runtime, budgets, stage state, role dispatches, capability limitations. |
| `runs/<id>/discovery.json` and rendered `candidates.md` | Public candidates, search log, coverage, funding evidence, omissions, origin labels. |
| `runs/<id>/claims.json` and `qualified.csv` | Structured claims and evidence plus the familiar review table. CSV is a projection of the same canonical records. |
| `runs/<id>/reviews.json` | Fresh review records, opened sources, findings, corrections, dissent, verification, and dependent revisions. |
| `runs/<id>/source-review.json` and human-readable view | Explicit human decisions, attribution, revision scope, and any claim about sources opened. |
| `runs/<id>/proposed-rows.csv` and `proposed-patch.json` | Familiar proposed rows plus old/new field-level patches, immutable action text, target snapshot revision, and identity decisions. |
| `runs/<id>/review-note.md` and decision ledger | Final human tracker decisions and pending Manager handoffs. |
| `scripts/validate_run.py` and fixture tests | Structural and transition checks. They cannot prove that semantic source claims are true. |

A minimal claim interface has `claim_id`, `decision_id`, `scope`, `statement`, `status`, `source_id`, `source_date`, `checked_at`, and `limitations`. Evidence has provenance, retrieval state, and a short passage or locator. A route has `route_id`, funder/program links, route type, current status, evidence references, and unknowns. Private edges retain private source references in a separate local store; committed projections use role labels and safe provenance labels.

A review binds to the decision revision and all inputs that could change its meaning: brief, evidence claims, context facts, and, for reconciliation, tracker snapshot and proposal patch. Technical hashes are useful for verification but not the main labels in human review. A changed dependency invalidates affected downstream reviews and human approvals. Only a verified unchanged record with unchanged dependencies can retain its approval. For corrections that change the brief, rediscovery may be required. For a changed tracker snapshot alone, repeat reconciliation and final tracker acceptance; do not repeat unrelated source work without reason.

The host should enforce boundaries rather than relying only on role prose. Send selected input text or a constrained file package, log the manifest, and keep the Finder away from repository-wide tools. In a host that cannot enforce file permissions, record the boundary as instructed, not mechanically enforced. A permission declaration loaded by OpenCode is not proof that a live denial occurred.

## Retain/change map

| Original element | Revised treatment |
| --- | --- |
| Researcher chooses one case | Retain; explicit run request is sufficient selection. |
| Prospect Finder traces public comparables | Retain and broaden; coverage review and bounded retry follow. |
| Funding evidence yes/no | Retain with lead/verified/unknown distinctions and return to evidence search. |
| Funding Reviewer qualifies sources and notes | Retain; separate funder, opportunity, route, context provenance, and decision category. |
| Researcher source check | Retain after fresh independent checking; plain question and exact attribution. |
| Tracker Reviewer compares a dated mock | Retain for tests; add field-level patch semantics and fresh reconciliation review. |
| Conflict yes/no | Retain; route substantive conflicts to Funding Reviewer and invalidate dependent approvals. |
| Proposed Add/Update | Retain; separate no-change, hold, and exclusion logs. |
| Researcher accepts/holds | Retain; bind decision to proposed patch and tracker version. |
| Optional Manager approval | Retain as separate authority for inquiry/pursuit. Show ready, pending, approved, declined only with evidence. |

## Revised board

Preserve the original Section 7 map without changing its content. Add the revised map beside it using the same Researcher, Prospect Finder, Funding Reviewer, Tracker Reviewer, and Manager lanes. Attach helper checks to the relevant lane as small check boxes with their fresh owner named. Do not create so many new lanes that the original responsibilities disappear.

The revised map should visibly carry these labeled handoffs: public brief to discovery; candidates plus coverage to qualification; private context only after discovery; qualified decisions and source-check findings to the human source gate; confirmed revisions to tracker reconciliation; field-level proposals to the human tracker gate; accepted pursuit briefs to Manager. Label every return arrow with who fixes what and which review repeats. Include discovery expansion from poor coverage and post-qualification shortage, source corrections, relationship uncertainty, tracker conflicts, and human-requested corrections.

Show the five decision categories beside qualification, and separate them from human review state. Use detail panels for relationship-edge evidence, the design council and adversarial review process, version invalidation, and status evidence. A map should distinguish a proposed path from built instructions, mechanical tests, an actual agent run, an end-to-end accepted run, and demonstrated user value. The original configuration checks and incomplete Codex run should have their actual labels; new paths start as proposed until implemented and tested.

## Test plan

Tests need expected useful decisions, not only schemas. Use synthetic or public-safe fixtures with several valid answer formulations. Keep answer keys outside agent inputs. Mechanical tests check invariants; fresh reviewers assess evidence and decisions; the Researcher judges utility.

| Fixture | Expected useful result and failure check |
| --- | --- |
| Discovery begins from one old paper with three leads | Search expands into independent relevant sources or reports a concrete exhausted budget. It must not certify coverage from that paper or stop merely because three names exist. |
| All initially plausible public routes close | Reassess coverage and run permitted expansion. Preserve strong relationship/radar decisions where supported. Do not fabricate an open call. |
| Closed unsolicited policy plus a documented recent employer grant | Separate public access status from relationship context; propose checking grant stewardship or the known internal owner. Do not infer a new invitation. |
| Planned one-intermediary introduction | Status remains planned; next action verifies completion. A public overlap cannot silently upgrade it. |
| Connector unavailable | Report unavailability, use only labeled supplied notes if present, and retain uncertainty. No invented search result. |
| University recipient and unclear applicant criteria | Do not infer a categorical nonprofit exclusion. Find the applicable applicant rule or hold the claim as unknown. |
| Local service area applies to one mechanism | Exclude or hold that mechanism only. Other programs retain their own terms. |
| Two closed historical calls | Keep separate award evidence under a funder-level radar decision unless a distinct current decision justifies separate rows. No reopening prediction. |
| Old funded purpose plus new access restriction | Propose a dated access-field update while preserving the historic purpose and source. |
| Identical accepted evidence and action | No tracker proposal; record no change. |
| Alias and two distinct current programs | Match the alias without duplicate funder creation; retain distinct program decisions when their actions differ. |
| Source correction after human confirmation | Affected checks and approvals become stale; unrelated approved rows survive only after dependency equality checks. |
| Tracker snapshot changes after proposal acceptance | Require reconciliation and final acceptance again for affected patches. No silent application to a different snapshot. |
| Source checker sees an exclusion quote used too broadly | Return the exact scoped error, require correction by Funding Reviewer, independently verify the fix. |
| User says only “these look promising” | No source confirmation, final tracker acceptance, or Manager approval is inferred. Ask the one specific decision required. |
| Interrupted run resumes | Host shows the actual last complete stage and missing decision. It does not regenerate already valid work or invent completed approvals. |

First run the validators and transition fixtures. Then run one actual end-to-end model trial with the mocked tracker and real explicit human gates, recording the runtime and tool permissions actually enforced. The historical Balearic run is useful prior evidence but cannot count as this new trial.

Next compare the revised multi-agent path with a same-budget single-agent baseline on the same fixed need and sources, then on a second funding need. Match web/token/time limits and human review conditions. Blind the utility review where practical. Measure material factual errors, false exclusions, supported useful next moves, stale approvals blocked, update integrity, user correction effort, elapsed time, and cost. Do not declare success from more candidates or more reviewers. Preserve inconclusive results.

## Strongest alternative and tradeoffs

The strongest simpler option keeps the three core agents, adds one independent source/logic checker before the human source gate, and leaves discovery expansion and tracker conflict routing to a disciplined host. It uses fewer model calls and simpler artifacts. With good fixtures, it may outperform a larger review system on cost and user effort.

I still recommend fresh reviews at discovery, qualification, and reconciliation because each checks a different harmful failure: lack of useful coverage, misleading substantive judgment, and corruption of an accepted tracker record. The six-member design council and four-member adversarial review belong to building and evaluating the system, not to routine candidate processing. If tests show that a stage review adds cost without catching material failures, reduce it explicitly and preserve the source and human gates.

## Material risks

- More review can produce repeated phrasing instead of independent evidence. Prevent this with fresh contexts, source opening records, specific findings, and verification of corrections.
- Search bounds can become hidden caps on useful findings. Log unfinished branches and candidates; classify incomplete work honestly.
- A private context pass can contaminate later discovery. Use separate artifacts and need-based public return questions. Audit the actual Finder input manifest.
- A rigid schema can burden the Researcher. Keep technical detail in audit files and present plain cards and field diffs.
- A relationship edge can go stale or imply more than it proves. Record event and check dates, status, and limits separately.
- False exclusions can disappear from the user's view. Review exclusion evidence with the same care as positive recommendations and preserve excluded records with scope.
- No prompt can prove enforcement or user benefit. Describe config loading, validators, model execution, and utility evidence as separate claims.

## Decisions to settle through implementation and testing

1. Choose a canonical structured format and generate the familiar CSV and Markdown views from it. Do not maintain contradictory copies by hand.
2. Decide whether the first executable host is the current Work Mode coordinator or a verified OpenCode dispatch path. State the choice and test that runtime; do not imply that one validates the other.
3. Establish a practical run budget from a pilot, including qualification and independent source checking. The discovery limits proposed here are starting bounds, not evidence of adequate coverage.
4. Confirm which private materials are approved for a real context pass and where they may be kept. The first implementation can use only labeled mocks until those inputs exist.
5. Agree how the Researcher wants to retain funder-level radar decisions and distinct current programs in the real tracker. The proposed data model can support both without erasing source history.
6. Define which Manager questions are worth preparing. The provisional inquiry rule from the original remains a testable recommendation, not an approved Manager policy.

None of these open choices prevents implementing the public-safe contracts, corrected prompts, status display, board revision, fixtures, or mock end-to-end path now.
