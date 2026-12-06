# Independent whole-task adversarial review 2

Recommendation: **needs correction before a revision-2 live pilot is treated as a trustworthy execution of the documented workflow**. The direction is sound, and the limits are stated with care. Several handoffs and completion checks do not yet implement that direction. These are concrete mechanics failures, not a demand for more agents or a claim that synthetic sources establish research quality.

This review covers the original implementation frozen in `/workspace/scratch/54f3b0c98406/first-test-original`. I read the neutral task, handbook, README, command, every agent card and skill, helper, schema, config, spec, tests, revision design, review protocol, board source, status, original Milestone 2 design, and relevant historical run evidence. I inspected the main board screenshot. I did not read council proposals, design syntheses, peer adversarial reports, or the separate Claude implementation. I made no repository, Figma or GitHub edits and used no other agents.

All 51 files in `/workspace/scratch/54f3b0c98406/adversarial-frozen-sha256.json` still matched at my verification. All mutation tests ran in an isolated copy at `/workspace/scratch/54f3b0c98406/adversarial2-lab`, with each scenario creating its own temporary run. The existing 16 tests pass there. The independent reproducer and exact observed results are:

- `/workspace/scratch/54f3b0c98406/adversarial2-lab/reproduce.py`
- `/workspace/scratch/54f3b0c98406/adversarial2-lab/results.json`

Run `python /workspace/scratch/54f3b0c98406/adversarial2-lab/reproduce.py` to repeat the counterexamples. It reuses the existing fixture harness to reach states, then changes the particular input under test. It does not use expected semantic answers as proof of quality.

All relative references below are under the frozen repository. P1 means a material gap in the claimed review or completion controls. P2 means a supported path or audit behavior needs repair before relying on it.

## Material findings

### 1. P1: A passed decision can vanish from reconciliation while the run reports completion

**Location:** `scripts/run_tools.py:470` to `510`, `559` to `561`, `720` to `753`; `schemas/run-v2.schema.json:1079` to `1117`.

**Trigger:** Two decisions receive current human source passes. Tracker Reviewer receives both, then returns a proposal for only the first and an empty `unchanged` list. Reconciliation Reviewer passes the existing proposal. The human accepts it.

**Observed:** In `dropped_reconciliation_decision`, the source-passed IDs are `d-offer` and `d-award`; only `d-offer` appears in a proposal; `unchanged` is empty. The helper reports:

> proposed content accepted or held as recorded; no live tracker write or Manager approval implied

`d-award` has no recorded matching result, hold, correction request or no-change outcome. The existing full-path test itself takes this incomplete path, which is why passing that test does not establish complete reconciliation.

**Cause and consequence:** Validation checks the proposals that happen to exist. It does not check that every prepared decision has exactly one disposition. The proposal contract has no defined held/conflict collection, despite the Tracker Reviewer card requiring those outcomes. Status checks acceptance only for existing proposals. A useful funder can silently disappear, and unresolved matching work can look complete. No actual tracker write occurs, but the research result is incomplete without saying so.

**Repair:** Store the reconciliation batch's selected decision IDs and require exactly one current disposition per selected decision: proposal, unchanged, hold, or substantive conflict. Bind each to the decision and tracker versions. Include holds and no-change outcomes in fresh reconciliation review and human-readable status. Track decisions not yet reconciled across partial batches. Test two passed decisions with one missing, all-unchanged results, and a conflict with no patch. None should report full completion until its disposition is explicit.

### 2. P1: Supplied context can lose both its original evidence and its invalidation link

**Location:** `scripts/run_tools.py:177` to `179`, `240` to `254`, `413` to `416`, `549` to `553`, `570` to `577`; `spec/run-contract-v2.md:125`.

There are two connected failures.

**Original evidence missing from the checker packet:** Source Checker receives the Context Researcher's extracted result and Funding Reviewer's case evidence, but does not receive the original scoped supplied records. `original_context_not_in_checker_packet` adds a correctly referenced supplied claim to a decision. Its packet contains `source_ids: ["note-one"]`, but not the original note's distinctive text. A worker restricted to its packet cannot compare the extraction against the actual supplied statement. For a local redacted note, opening the invented locator `safe-note:note-one` on the web cannot fix this.

**Missing reference accepted:** `validate_bundle` accepts `retrieval: "supplied"` without a `context_ref`. `material_fp` binds only references that happen to be declared. In `supplied_evidence_unbound`, I add a supplied existing-grant claim as a material dependency of an otherwise unchanged official-offer decision, omit `context_ref`, run the synthetic source and qualification checks, and record the fixture source pass. I then correct the original supplied note to say no grant exists. The decision fingerprint is unchanged and `source_passed` remains true. The spec explicitly says a supplied fact without that reference is not a valid handoff, but code accepts it.

**Consequence:** A fresh checker can be limited to another worker's paraphrase, and correction of the actual note need not invalidate an approved decision that relies on it. This is a provenance defect that can be checked structurally. It does not require software to determine whether the grant is real.

**Repair:** Require every supplied evidence record to resolve to a current context output record and its original input records. Validate unique IDs and source references when ingesting context, not only when a later fingerprint happens to traverse them. Include the minimal relevant original safe records and provenance in Source Checker, Funding Reviewer and authorized tracker/reconciliation packets. Keep these records out of Finder and Coverage Reviewer packets. Test both altered extraction versus original and original-note correction. The checker must see the mismatch, and dependent approvals must become stale.

### 3. P1: The correction and recovery loops lose the information the next worker needs

**Location:** `scripts/run_tools.py:407` to `435`; `.opencode/commands/run.md`, steps 4 to 7; `.opencode/agents/qualification-reviewer.md`; `.opencode/agents/tracker-reviewer.md`.

**Demonstrated human correction failures:**

- Record a source decision of `needs_correction` with a specific exact reply. Prepare Funding Reviewer. In `human_source_correction_lost`, the reply is absent and `correction_findings` is empty.
- Record a tracker decision of `needs_correction` with a specific patch request. Prepare Tracker Reviewer. In `human_tracker_correction_lost`, the reply and previous proposal are both absent and `correction_findings` is empty.

Only failed machine reviews are included by the correction-packet builder. Human events are never routed back to either owner. The tracker correction packet also omits the proposal the person was correcting.

**Demonstrated discovery recovery failure:** Qualification Reviewer records a material public coverage gap owned by Prospect Finder. Prepare Finder. In `qualification_recovery_gap_lost`, the named gap is absent, because Finder receives only Coverage Reviewer events. The public-only recovery arrow in the board has no prepared-packet implementation for this path.

**Other missing review context visible in code:** Qualification Reviewer is instructed to inspect source-check findings, but its packet has no source review events. Funding Reviewer gets failed source/qualification events, but not a defined safe conflict handoff from Tracker Reviewer or Reconciliation Reviewer. Reconciliation findings go to Tracker Reviewer regardless of substantive ownership. A host may notice and improvise these transfers, but the provided artifact and helper do not make those transfers reproducible, version-bound, or privacy-safe.

**Consequence:** The next fresh worker may repeat the same output without ever seeing the problem. Bounded correction attempts can be consumed without a real chance to fix it. Post-qualification discovery can repeat the original search. This defeats the purpose of fresh independent workers, who lack conversational context by design.

**Repair:** Add typed, version-bound correction requests with owner, originating event, actual message/finding, affected record and prior artifact. Route human corrections to the responsible owner. Include the previous proposal for tracker repair. Route substantive tracker conflicts to Funding Reviewer using only the needed fact, without exposing the full tracker. Add an explicit public-only recovery-request object that the host sanitizes before Finder dispatch; do not forward an entire private qualification report. Include current source-check observations in the qualification packet. Test correction information in every return path and canary-test the public recovery packet for private names/reasons.

### 4. P1: A `pass` verdict overrides an explicit unresolved material finding

**Location:** `scripts/run_tools.py:267` to `270`, `566` to `578`, `639` to `650`.

**Trigger:** A fresh review returns `verdict: "pass"` together with a finding whose `severity` is `material` and `disposition` is `unresolved`.

**Observed:** `pass_with_unresolved_material_finding` ingests a qualification review that says the call does not fund the requested cost, leaves it unresolved, and nevertheless has a pass verdict. The helper accepts it, permits the fixture human source decision, and returns `source_passed = true`.

**Cause and consequence:** Review validation checks only that findings is a list. Current-review logic checks only the verdict. No field of any finding controls advancement. A contradictory worker response therefore clears exactly the barrier intended to hold unresolved material errors. Human review remains useful, but a human saying the evidence matches should not silently waive a recorded unresolved qualification defect.

**Repair:** Validate finding structure and disposition. Reject contradictory pass output or calculate a blocked result whenever a material finding lacks an accepted, version-bound resolution and required verification. Preserve the finding and route it to its owner. Apply the rule to coverage, source, qualification and reconciliation reviews. Test unresolved material findings with pass, legitimate minor findings, and a repaired material finding with changed-artifact verification. This is a consistency check, not a demand that code prove the finding is true.

### 5. P2: Removing or consolidating a decision after reconciliation breaks resume after partially committing the change

**Location:** `scripts/run_tools.py:554` to `558`, `584` to `593`, `731` to `733`, `758` to `764`, `813` to `818`.

**Trigger:** Create and accept a proposal, then have Funding Reviewer remove its decision during a substantive correction or funder-level consolidation. Stable IDs are useful, but a system that groups obsolete decisions must also handle retirement.

**Observed:** `retire_decision_breaks_resume` removes `d-offer` through Funding Reviewer ingest. Ingest raises `Blocked: Missing dependency: d-offer`. However, the new case bundle has already been saved, the invocation says `ingested`, and the role slot has already been cleared. The old proposal still points to the deleted decision. Calling status again produces the same error instead of showing a stale or retired proposal. Rendering and proposal fingerprints also assume the referenced decision still exists.

**Consequence:** A normal correction can leave state that cannot be summarized or resumed through the documented status path. The caller sees rejection even though the substantive replacement was committed. This is particularly relevant to the original user-requested consolidation of historical calls.

**Repair:** Model retired/superseded decision IDs explicitly or invalidate and archive dependent proposals before committing the new case bundle. Keep historical human events as history. Make ingest transactional with respect to validation and status, and make status/render tolerate dangling historical references by displaying them as retired/stale. Test removal, merging two decisions into one, split decisions, and restoring a previous revision. Never require direct manual JSON repair for a supported correction.

### 6. P2: A documented invitation cannot be entered through the supported need commands

**Location:** `scripts/run_tools.py:97` to `110`, `188` to `191`, `554` to `556`, `900` to `917`; `schemas/run-v2.schema.json:29`; `spec/run-contract-v2.md:129`.

**Trigger:** The brief identifies the applicant and a genuine invitation, so Funding Reviewer authors an invited route with a matching applicant-specific invitation claim.

**Observed:** `init` creates a need containing only `id`, `brief`, `revision` and `deps`. It has no option to set `applicant_id`. `revise-need` only changes the brief and revision. An invited route requires a nonempty `need.applicant_id`. In `invited_route_unreachable_from_initialized_need`, an otherwise matched invited route fails with “invitation must match this applicant and route scope.” Letting Funding Reviewer add the missing ID then fails with “Funding Reviewer cannot alter the public need.”

**Consequence:** The invitation identity rule is sensible but unreachable through the documented helper path. Tests pass because the invitation unit test edits an in-memory bundle's need directly, rather than building that need through `init` or `revise-need`. A host must discover an undocumented manual state edit to support this promised outcome.

**Repair:** Add an authorized structured need input or an explicit applicant identity option/update command, using a safe role/organization ID. Bind changes to the need fingerprint and renew affected decisions. Test init, qualification, source check, human gate and resume for an applicant-specific invitation through public CLI commands. Retain the rejection for another applicant or scope.

### 7. P2: Unsuccessful panels disappear from the invocation and retrieval budget

**Location:** `scripts/run_tools.py:656` to `704`, especially the completion check at `696` before recording usage at `701` to `703`; compare the rejected routine-invocation accounting at `596` to `624`.

**Trigger:** A real panel completes its 12 invocations but correctly reports one unresolved material finding. The host submits its complete attributable receipt with ten additional source opens.

**Observed:** `rejected_panel_costs_disappear` submits the synthetic equivalent. Completion is rejected, correctly, but the manifest records zero panel invocations and zero opens. All twelve completed calls and ten reported opens disappear from the budget. The same applies to many other rejected panel receipts.

**Consequence:** The shared 39-call/114-open ceiling and fresh-ID accounting do not include failed panels. A host following manifest totals could repeat panels beyond the stated bounds or reuse a previously submitted agent ID. The host can track costs elsewhere, but then the helper's declared accounting is incomplete and does not match the ordinary rejected-output behavior.

**Repair:** Separate attributable work accounting from panel-completion acceptance. Archive each observed attempt, identity, report and reported usage even when findings remain open or the packet becomes stale. Completion should remain blocked, with costs retained. Missing usable usage should block further dispatch pending reconciliation. Test an unresolved panel, a stale panel, a partial panel, repeated receipt submission without double-counting, and a fresh second attempt against the remaining budget.

### 8. P2: The source review view omits material claims outside the decision's home case

**Location:** `scripts/run_tools.py:768` to `804`, especially `802` to `804`; cross-case dependencies are explicitly supported at `321` to `333`.

**Trigger:** A decision relies on a claim stored under another case. This is a supported bundle shape and the fingerprint includes that claim.

**Observed:** `cross_case_claim_hidden_in_human_view` adds `c-award` from the second case to the first decision's dependencies. The rendered first decision includes the cross-case source URL, but not the claim text or its limits. Rendering loops only through the home case's claims, despite calculating the full closure for source URLs.

**Consequence:** A human approval binds material content that was not displayed in the decision card. The person cannot tell which claim from the linked page the decision uses or what limits attach to it. The mismatch is mechanical and does not depend on whether a source is accurate.

**Repair:** Render the full dependency closure's relevant claims with their owning identity, scope, limits and per-claim source links. Also expose the structured fields that matter to the promised attention decision: urgency and reason, strategic value and reason, radar trigger/source/date, decisive retrieval failures and current review findings. Some of those fields exist in CSV, but are absent from the main source-review view that the command tells the host to show. Test a cross-case shared claim and a radar record with a fallback date. Keep technical fingerprints in audit files.

### 9. P2: Two edge records are accepted as a route even when they do not form one

**Location:** `scripts/run_tools.py:192` to `195`; `schemas/run-v2.schema.json:258` to `297`.

**Trigger:** A route contains `applicant -> intermediary-A` and `intermediary-B -> funder`, with valid-looking statuses and references. These are two unrelated overlaps, not a route through one intermediary.

**Observed:** `relationship_route_topology` is accepted by `validate_bundle`. Both edges lack an event date or explicit unknown. The validator only checks a maximum array length and nonempty fields. It also does not check that `claim_id` resolves to a claim type rather than another dependency type.

**Consequence:** The mechanical boundary enforces at most two edge objects, but not the promised direct/one-intermediary route. Semantic reviewers still need to establish what an edge means. Connectivity, claim-reference type and explicit unknown dates do not require semantic judgment.

**Repair:** Give relationship routes explicit subject and destination identities. Check a direct edge or a contiguous two-edge path with one intermediate identity, scoped endpoints and actual claim references. Require event date or the literal unknown state. Distinguish unjoined public overlap leads from a documented route. Test the disconnected path, three edges, reversed edges, a valid direct route, a valid one-intermediary route, and a public overlap that carries no willingness claim.

## Checks that work and should be retained

The three core roles remain recognizable. Funding Reviewer owns substantive claims and Action/Why Review; Tracker Reviewer is denied web tools in its card; no helper command sends messages, submits an application or changes a live tracker. Manager authority remains distinct. The board preserves the five named lanes and has explicit human gates, correction loops, outcomes and status limits.

The public packet constructor keeps supplied context and tracker data out of Finder and Coverage Reviewer packets. The existing canary tests pass, and inspection found no expected test answers embedded in the public contract. The restriction is honestly described as a payload/host-permission boundary, not OS isolation. Keeping that candor matters.

Current-offer admission works without past awards in the checked mechanics. The case schema separates funders, award evidence, opportunities, routes, claims and decisions. Basic guards reject an unverified current opportunity, an unusable route, unscoped exclusions, missing radar triggers, dependency cycles and missing references. A university label is not hard-coded as a legal finding. The prompts correctly state that closed unsolicited access is scoped and that a current grant does not imply an invitation.

Declared evidence, Action and tracker changes invalidate the expected dependent approvals in the existing tests. Changing Action preserves unchanged source checks while staling qualification and human approval. Shared evidence affects its dependent closures. Unrelated decisions stay current when their declared dependencies are unchanged. The missing supplied-reference and retired-decision cases above are gaps around that useful foundation.

Tracker patch checks preserve exact Action/Why Review, reject wrong old values and missing targets, and protect historical fields unless Funding Reviewer supplies a substantive correction. A failed source open cannot be passed off as a successful current independent open. Rejected ordinary outputs consume their reported attempts. Human fixture events cannot complete a real run. Ambiguous generic “looks good” does not satisfy the positive-gate parser. Council receipts require the configured role order, distinct IDs, full reports, frozen fingerprints and different synthesis invocations.

The README, status page and board distinguish configured prompts, mechanics, live model operation, true human decisions and proven utility. They do not claim a revision-2 live research run or final human acceptance. I found no basis to accuse them of claiming semantic evaluation success. “Implementation in progress” is consistent with the frozen review stage, although it must be updated only after fixes and review closure are evidenced.

## Whole-workflow assessment and remaining limits

The original goal is represented well in the design: present supported next moves, keep urgency separate from strategic value, allow relationship development and radar, broaden public discovery, and preserve historical purpose. The main risk is at the handoffs. Extra fresh workers cannot compensate for missing source records, dropped human corrections or a status calculation that ignores unfinished decisions.

The council protocol remains a host instruction rather than a model runner. That is stated and acceptable for this implementation level. I did not test a live OpenCode model, runtime permission enforcement, actual council dispatch, fresh source retrieval, or real human replies. A correct receipt cannot attest to those external acts. My tests establish the listed state-machine behavior only.

I did not test legal-status truth, the relevance of real funding offers, the completeness of public search, whether a public overlap is useful, or whether the user would save time. The semantic regression file is an evaluation plan, not evidence of success. No web lookups were needed to establish these code defects.

Before accepting the next build, rerun the existing tests plus the counterexamples, exercise ordinary corrections and partial reconciliation through the CLI, and complete a supervised one-need research run with safe context and a dated mock tracker. Record actual dispatch, source attempts, unavailable tools, source decisions and final acceptance separately. Then run the planned equal-budget simpler baseline and second need. Judge supported useful moves, false exclusions, missed routes, preserved history, human review burden and total effort.

I have no supported objection to the requested six council members and four adversaries as a user preference. I also have no evidence that those counts improve utility. No majority vote, model-diversity claim, source-truth claim or end-to-end success claim follows from this review.
