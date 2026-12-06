# Independent whole-task adversarial review 4

Recommendation: **needs correction** before a live revision-2 pilot is described as executable through the documented workflow.

The design addresses the original discovery and decision problems well. It keeps the three core agents, the two Researcher gates, Manager authority, the original history, and the five-lane board. It adds useful distinctions between awards, offers, routes and outcomes. The current status pages are candid about what has not run. The main defects are in the connections between these parts: omitted decisions can disappear at completion; human corrections do not reach the owner; relationship checks cannot inspect the original safe notes; a supported invitation cannot enter through the CLI; and a normal decision replacement can break resume after committing state.

These are demonstrated mechanics and packet defects. They are not claims that any real funder was misjudged. No source truth, real agent execution, real human approval or research effectiveness was tested.

## Scope and method

I read the neutral requirements in `system-revision-task.md`, the full handbook, README, `/run` command, all 12 agent cards, all three skills, config, schema, helper, tests, revision design, review protocol, status, board source, original milestone design and historical run/source material. I inspected both supplied board screenshots. I did not read peer reviews, council reports, the design synthesis, or the separate Claude implementation. I did not delegate or edit the repository, Figma or GitHub.

All 51 files in the freeze manifest still matched their supplied SHA-256 values after this review. Git status also showed no changes to the historical sources, drafts, outputs, milestone, run note, run events or build check.

I copied scripts/config/schemas/spec/tests to the unique directory `/workspace/scratch/54f3b0c98406/adversarial4-sandbox`. I ran the existing suite there: **16 tests passed**. I then wrote separate counterexample probes there. Each probe uses a fresh temporary root and the public synthetic mechanics fixture as setup. Expected semantic answers were not treated as proof of quality or included in role packets. The probes use the real helper functions, with no altered validator or prerequisite logic.

Reproduce all counterexamples with:

```sh
cd /workspace/scratch/54f3b0c98406/adversarial4-sandbox
python3 probes.py
```

Full output is saved in `adversarial4-sandbox/probe-results.jsonl` (a stream of formatted JSON objects). All code locations below are relative to `/workspace/scratch/54f3b0c98406/first-test-original` and refer to the frozen revision.

## Material findings

### 1. High: reconciliation can omit an approved decision and still reach the completion message

**Locations:** `scripts/run_tools.py:470` (`validate_proposals`), especially lines 506-510; lines 559-561 (tracker ingestion); lines 744-753 (completion status). The unchanged-only problem is at lines 360-362 and 427-429. The proposal schema at `schemas/run-v2.schema.json` defines proposals and unchanged records, but no required per-input disposition or hold result.

**Trigger and evidence:** Probe `missing_tracker_disposition` passes both `d-offer` and `d-award` through the source gate. Tracker Reviewer receives both, but returns only a proposal for `d-offer`, with an empty unchanged array. Ingestion, fresh reconciliation and tracker acceptance all succeed. Status then says:

```text
passed: [d-offer, d-award]
covered: [d-offer]
next_required: proposed content accepted or held as recorded; no live tracker write or Manager approval implied
```

`d-award` has no proposal, unchanged result, conflict or hold. This is also present in the supplied full-path test, which asserts acceptance of the one proposal without checking coverage of the second passed decision.

Probe `unchanged_cannot_be_reviewed` submits a valid unchanged record for a selected decision whose existing Action and Why Review match. Fresh Reconciliation Reviewer cannot be prepared: `No proposed changes to review`. Status stays at `tracker-reviewer or inspect unchanged records`.

**Consequence:** Useful prospects can vanish after human review. An all-unchanged result cannot receive the promised independent check, and there is no clear completed state for it. A no-change decision can be as consequential as an Update, especially if matching is wrong.

**Repair:** Bind each tracker result to its prepared decision set and require exactly one explicit disposition for each selected decision: proposal, unchanged or held conflict. Preserve these dispositions when processing subsets. Give unchanged and held results review targets and freshness bindings. Derive completion from coverage of all passed decisions and current reviewed dispositions, not only the proposal array. Add tests for an omitted decision, all unchanged, a held match conflict and partial subset processing.

### 2. High: correction and discovery recovery requests are not delivered through the prepared packets

**Locations:** `scripts/run_tools.py:430-435` (feedback selection), lines 413-414 (Funding Reviewer packet), lines 407-410 (Finder packet), and lines 627-653 (human events). These conflict with `.opencode/commands/run.md` steps 4-7 and the return loops drawn in `design/board-v2.md`.

**Trigger and evidence:** In `missing_human_correction`, the Researcher records `needs_correction` with the exact reply, “The offer is for equipment only. Correct the monitoring-cost claim.” Preparing Funding Reviewer yields `correction_findings: []`; the reply is absent from the packet.

In `missing_public_recovery`, Qualification Reviewer records a material finding owned by Prospect Finder: “Search the missing public university-recipient branch before stopping.” Preparing Finder yields no such request and an empty correction-findings array. Finder receives only failed Coverage Reviewer events, even when the post-qualification request is entirely public-safe.

The same code has no route from human tracker corrections to Tracker Reviewer, or from tracker/reconciliation substantive findings to Funding Reviewer. Tracker Reviewer has no defined held-conflict output channel either.

**Consequence:** The fresh worker that must fix the issue cannot see it. The coordinator would have to improvise an extra instruction or edit the generated packet outside the documented handoff. That makes the claimed automatic correction loop incomplete and undermines resume: the decisive information is stored in one log but is not connected to the next task.

**Repair:** Add explicit, versioned correction tasks with origin, exact relevant reply/finding, affected target, owner and resolution state. Include current relevant human and reviewer requests in the owner's prepared packet. Provide a separate public recovery object that can be checked for privacy before passing to Finder; do not forward the whole private qualification review. Route tracker substance to Funding Reviewer and clerical matters to Tracker Reviewer. Test all four directions with canaries and a real prepare/ingest loop.

### 3. High: supplied relationship facts can bypass original-source checking and dependency invalidation

**Locations:** `scripts/run_tools.py:240-254` (`material_fp`), lines 412-426 (context contents of role packets), lines 549-553 (context ingestion), lines 175-186 (evidence checks), and lines 570-577 (supplied source verification). The contract's “Canonical case and dependency semantics” promises references to original supplied records.

**Trigger and evidence:** `missing_original_context` shows that Source Checker gets Context Researcher's extracted record and its `source_ids`, but not the original supplied note. The original safe-note canary is absent. The checker card denies archive access, so the ID is not a retrievable original source under the prepared permissions. Tracker Reviewer gets neither the context result nor original note; its packet keys are cases, tracker, decisions, approvals, fingerprints and correction findings.

In `unbound_supplied_fact`, an evidence record has `retrieval: supplied`, a safe-note locator and a passage, but no `context_ref`. `validate_bundle` accepts it. Source Checker can return a supplied-source pass. Changing the original note from a reported grant to “there was no grant” leaves the decision fingerprint unchanged.

**Consequence:** A Context Researcher extraction error cannot be checked against the original note by the fresh checker. Tracker Reviewer cannot perform the promised conflict check against the supplied relationship record. More seriously, the explicit supplied-evidence marker does not force the dependency link, so corrected notes can leave approvals current. This is a detectable structural omission, not the unavoidable problem of inferring missing semantic dependencies from arbitrary prose.

**Repair:** Require `context_ref` for supplied facts and validate it when ingesting Funding Reviewer output. Validate unique context IDs and valid source IDs at context ingestion. Include the exact required original safe input records and extraction records in Source Checker and qualification packets, and necessary scoped relationship records in tracker packets. Keep them out of Finder and Coverage Reviewer. Add a test in which the Context Researcher mistranscribes a planned introduction and the fresh checker can inspect and correct the original. Add a mutation test proving changes to the original note stale all dependent gates.

### 4. High: retiring or consolidating a decision after a proposal exists commits a state that breaks resume

**Locations:** `scripts/run_tools.py:554-558` (owner replacement), lines 584-593 (commit, slot clearing, then status), lines 731-733 (`status` assumes every proposal decision still exists), lines 758-764 (`fingerprints`), and lines 813-814 (`render`).

**Trigger and evidence:** `retired_decision_resume` creates a current proposal for `d-offer`, then Funding Reviewer replaces that decision with a new consolidated decision ID. There is no invalid dependency inside the new bundle. Ingestion writes the new bundle and records the invocation as `ingested`, then fails while generating status:

```text
ingest_result: Blocked: Missing dependency: d-offer
resume_status_result: Blocked: Missing dependency: d-offer
last_receipt_disposition: ingested
owner_output_cleared: true
```

**Consequence:** A normal consolidation, withdrawal or replacement cannot be resumed through the documented status route. The old proposal is neither marked retired/stale nor moved to history. The host sees an error even though the change was committed and its output slot was cleared. This is particularly relevant to the original Biodiversidad consolidation regression.

**Repair:** Treat removed decision IDs as explicit retirements and archive or mark their proposals obsolete before replacing the bundle. Make status, fingerprints and views robust to obsolete targets. Validate the complete prospective state before writing or clearing slots, then commit atomically. Keep the accepted correction even when an old proposal is retired, with a readable status explaining the required new checks. Test consolidation after proposal and after acceptance, including resume and an unrelated unchanged decision.

### 5. Medium: applicant-specific invitations are unreachable through the supported CLI

**Locations:** `scripts/run_tools.py:106` (need construction), lines 188-191 (invitation guard), lines 555-556 (exact need ownership), lines 865-871 (init arguments), and lines 915-919 (`revise-need`). The `need` schema allows `applicant_id`, but neither command populates it.

**Trigger and evidence:** In `unreachable_invitation`, an evidence-backed invitation claim names the known applicant and its route scope. The helper rejects it because the host need has no `applicant_id`: `invitation must match this applicant and route scope`. Adding the applicant ID in Funding Reviewer's bundle is rejected: `Funding Reviewer cannot alter the public need`. `revise-need` only replaces brief text and increments revision, so placing identity in the brief does not populate the required field.

**Consequence:** One of the advertised current-opportunity paths cannot be represented in a normal documented run. The passing unit test sets `applicant_id` directly on a fixture before calling `validate_bundle`, so it does not test the actual host path.

**Repair:** Add a host-owned structured need input or explicit applicant-ID argument to init/revise-need. Preserve unknown when not supplied. Renew affected reviews when it changes. Test the full CLI path with a matching invitation, another applicant's invitation and a mismatched scope.

### 6. Medium: reopened discovery does not invalidate the whole-result qualification gate

**Locations:** `scripts/run_tools.py:257-264` (`target_fp`), lines 305-312 (source readiness/pass), lines 347-359 (prerequisites), and lines 538-539 (ingest input check).

**Trigger and evidence:** `stale_coverage_advancement` source-passes two decisions, then appends a new public discovery batch with an unresolved gap. The coverage fingerprint is stale as expected. Yet `source_passed(d-offer)` remains true and `prepare tracker-reviewer` succeeds. The qualification fingerprint binds only a decision and its declared dependencies, although Qualification Reviewer is supposed to assess the complete result and omissions.

**Consequence:** The workflow can advance after discovery has been reopened but before its new coverage and whole-result implications are reviewed. Old evidence facts need not be discarded, but the prior assessment that the result answers the need is no longer an assessment of the current result.

**Repair:** Separate per-decision evidence validity from whole-result coverage/qualification validity. Record the public batch set and case-set scope reviewed. Block affected advancement during reopened discovery, then explicitly determine which decisions remain unaffected after current coverage and qualification checks. Retain valid claim checks. Test adding a newly discovered competing opportunity and an unrelated expansion, not only changing an existing Action.

### 7. Medium: an explicit unresolved material finding can coexist with a pass and clear the source gate

**Locations:** `scripts/run_tools.py:267-270` (`reviewed` trusts verdict only), lines 566-578 (review ingestion), and lines 639-646 (positive human gate). The finding schema already has severity, disposition and verification fields.

**Trigger and evidence:** `unresolved_finding_pass` ingests a Qualification Reviewer output whose verdict is `pass` but whose findings include `severity: material`, `disposition: unresolved`, and a conflicting-terms explanation. After an explicit fixture human “Evidence matches” event, `source_passed` is true.

**Consequence:** The structured material-finding record does not actually hold the decision. A contradictory model output can silently select the permissive branch, despite the rule that unresolved material findings block progression. This does not require deciding whether the source is true; the output contradicts itself in machine-readable fields.

**Repair:** Reject a pass with unresolved material findings, or define a clear finding lifecycle and compute clearance from it. A resolved material finding should name the changed version and fix verification. Test pass-plus-open-material-finding, resolved findings without verification, and a minor nonblocking dissent. Do not force reviewers to invent findings.

### 8. Medium: the main human source-review view omits fields that make a recommendation useful and reviewable

**Locations:** `scripts/run_tools.py:768-782` (`display_row`) and lines 792-804 (`source-review.md` rendering). The run command directs the host to lead from this view.

**Trigger and evidence:** `hidden_decisive_view_fields` renders the supplied checked cases. The source-review Markdown contains none of the radar trigger text, trigger source, fallback date, strategic-value reason or urgency basis. All five probe checks return false. The radar Action refers to a fallback date that the person is not shown. The CSV includes some additional fields but also omits the radar source and fallback date.

The same loop prints only claims stored under the current case, although the dependency machinery supports material claims in another case. It does not render the full relied-on claim closure.

**Consequence:** The human can be asked to approve a fingerprint that includes key terms they were not shown. The headline improvement, deciding which funders merit attention and when, is weakened at the point of use. The board promises value, urgency, outcome limits and visible next moves, but the generated view is a narrower projection.

**Repair:** Render strategic value/reason, urgency/basis/date, and the fields required for each outcome: radar trigger/source/date; research question/next source; hold blocker; exclusion scope; relationship internal check and route provenance. Include all relied-on claims, wherever stored, with source-to-claim mapping. Keep audit hashes separate. Test field visibility from canonical data rather than asserting only that a heading exists.

### 9. Medium: budget checks occur after dispatch; prepared packets do not state remaining allowance

**Locations:** `scripts/run_tools.py:336-343` (prepare prerequisites), lines 436-438 (packet policy), lines 444-467 (`check_usage`, called at ingestion), and lines 540-541. `config/pilot-v2.json` sets cumulative role limits.

**Trigger and evidence:** `spent_budget_prepare` submits a legitimate synthetic source-check output reporting 30 open attempts, exhausting the verification role's total allowance. A second Source Checker prepare succeeds. The packet still shows `verification: {queries: 6, opens: 30}` and contains no remaining-budget value or prior usage. This probe changes only the synthetic output's usage before ingestion, not helper enforcement.

**Consequence:** The fresh worker cannot distinguish a full allowance from an exhausted one. A host that follows prepare output can incur another real invocation and source opens before ingestion rejects them. The contract tells the host to stop before dispatch, but the helper does not make that instruction actionable at the dispatch handoff. Failed work remains counted, which is good, but does not recover the spend.

**Repair:** Compute remaining shared and role budgets before preparation and place them in the packet. Block dispatch that requires an independent open when none remains. Include a supported accounting correction path for missing usage rather than requiring a manifest edit. Add tests that exhaust a role and the shared budget and then attempt preparation, plus a permitted no-retrieval correction.

## Checks that work and should remain

- The public Finder and Coverage packets omit supplied context, tracker material and expected semantic answers. Finder and Coverage receive the same public need. The entry mode checks the `public_safe` flag and labels mock/unavailable/not-supplied context. This is useful payload separation; the docs correctly avoid claiming OS isolation.
- The core three roles remain distinct. Funding Reviewer owns Action and Why Review. Tracker Reviewer and Reconciliation Reviewer have no web in their cards. No helper command sends messages, submits applications or writes a live tracker.
- Current official offers can qualify without past awards. The validator requires a current opportunity and usable route, distinguishes funded precedent, rejects an unverified current opportunity, and labels offered support as offered in the generated CSV.
- Scoped exclusion, radar trigger, targeted-research and hold requirements are materially better than a single eligible/rejected label. Exact exclusion scope and unknown legal status receive useful structural checks. Interpretation of real geography, legal form, source recency and scope remains a reviewer task.
- Exact Action/Why Review, old values, existing update targets and protected historical fields have effective guards. The existing suite demonstrates that current access cannot replace an old funded-purpose field without an owner-authored evidence-linked correction.
- For correctly declared dependencies, Action changes invalidate affected downstream review and human gates while retaining unchanged source checks. Shared evidence affects its dependent decisions and leaves unrelated decisions current. Snapshot changes stale proposals without discarding source evidence.
- Fresh-source passes require every declared evidence dependency, a matching locator and a successful open or explicit supplied-note check. Failed/cached opens do not pass. Failed attributable invocations remain recorded and count against limits.
- Real and fixture provenance are kept separate. Human replies remain pending when ambiguous; source approval and tracker acceptance are distinct. A human event cannot silently override a stale fingerprint. Manager approval has its own gate and sends nothing.
- Panel receipts enforce the declared 6 + synthesis + 4 + different synthesis role order, distinct IDs, report existence, scope fingerprint and peer-report sets. An incomplete or stale required panel blocks positive human advancement. This is structural bookkeeping, not proof of independent reasoning or real execution.
- Path-root checks, role-slot occupancy, archive creation and several symlink escapes are tested. The helper has no model client and says so.

## Board, host usability and honest status

The main screenshot retains all five original lane names and visibly shows the two Researcher gates, the source and qualification checks, recovery, owner correction, reconciliation and Manager authority. The detail screenshot explains two-edge relationships, the six-member and four-adversary protocol, distinct outcomes and dependent invalidation. I saw no clipped card labels in these screenshots. The map is large and needs zooming, but that is a presentation tradeoff rather than a defect finding.

The board and status page say implementation is in progress and no revision-2 live run has occurred. README preserves the original four passed records, pending final acceptance and Biodiversidad recheck. Those are honest limits. The frozen board can describe intended behavior, but its recovery, context and version claims should not become a “tested” badge until the findings above are repaired.

An ordinary happy path can be assembled by a capable host from the CLI contracts. It is not yet a complete one-request workflow at corrections and no-change results. The host must also construct runtime council packets manually: the four council role cards are not choices in `prepare` or `ingest`, and no panel packet builder is supplied. The docs label council execution host-managed, so I do not treat absence of an automatic model client as a defect. A manual host dry run should still be required before calling that path operational.

## Unproven concerns and preferences, separate from findings

- I did not find evidence that six council members improve research quality over fewer members or over a single agent at the same budget. The design correctly makes no such measured claim. Changing the count is not a repair for the packet and state defects above.
- I did not test actual OpenCode permission enforcement. Configured denials and past configuration loading are not evidence that a live worker cannot access an unintended file or connector. The status page makes that distinction.
- A determined trusted host can fabricate receipts, event text or report contents. The project explicitly excludes attestation of those external acts. I have not reported this admitted trust boundary as a code defect.
- Schema validation is not run at ingestion; selected manual guards implement only part of it. There are further structural cases worth testing, such as connected two-edge routes, valid edge claim types, required event dates and required open-attempt ledgers. I have not inferred real bad research from their absence or added untested allegations to the material list.
- Runtime panel repair after a frozen case changes needs a practical exercise. The same frozen fingerprint is required on all 12 steps and on completion, while the protocol permits a changed resolution and bounded repairs. It is not clear how to preserve the first reports, bind reviews to a revised artifact and complete within the 12-plus-three allowance. I did not run that flow, so this is an unresolved contract question rather than a demonstrated finding.
- I would prefer more descriptive human outcome labels than enum strings and a compact attention summary before detail. Those are usability preferences. The missing required decision fields in finding 8 are the material issue.

## Remaining verification and release criterion

Repair and repeat the counterexamples, then add a complete safe synthetic path that includes a public discovery retry, a corrected original context note, a human correction, a held tracker conflict, all-unchanged completion, decision consolidation and resume. Test the invitation through the CLI rather than by editing a Python fixture. Verify that unaffected decisions remain current where justified.

Next, run one actual funding need with fresh workers, safe supplied context and a dated mock tracker. Capture actual packets, opens, receipts, costs and both true human stopping points. Check the full result for missed alternatives, false broad exclusions, mistaken invitations and preserved history. Keep semantic expected answers evaluator-only. Then compare against a simpler single-agent run at the same budget and repeat on a second need.

The current project is a useful design and a substantial mechanics prototype. After the listed corrections, it can be judged for a bounded live pilot. This review does not establish production readiness or useful real funding results.
