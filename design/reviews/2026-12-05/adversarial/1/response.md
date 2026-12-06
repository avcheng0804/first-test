# Independent whole-task adversarial review 1

Recommendation: **needs correction before the first revision-2 live pilot**.

The design preserves the original three jobs, the two Researcher decisions and the Manager's authority. It also makes several useful changes: current offers need not invent past awards, closed routes do not imply funder-wide exclusion, relationship development has its own outcome, and tracker patches preserve history. The board explains these distinctions well. The remaining problems concern how this design reaches the agents, what the gates actually check, and whether the host can resume and finish an honest run. They are more than missing production evidence.

I reviewed the frozen implementation in `/workspace/scratch/54f3b0c98406/first-test-original`, the neutral requirements, AGENTS.md, README, run command, all 12 agent cards, all three skills, helper, schema, config, tests, revision design, review protocol, board source, status record and original Milestone 2 design. I also read the original run note and build check and inspected both supplied board screenshots. I did not read council, synthesis or peer review reports, use the separate Claude project, delegate, edit the repository, or change Figma/GitHub.

All 51 files in the supplied frozen hash manifest still matched at the end of inspection. The 16 shipped unit tests passed in an isolated copy. I ran ten further synthetic counterexamples there. These demonstrate state and packet behavior only. They do not show that any funder, source, human decision or model execution is real.

Reproduction files:

- Script: `/workspace/scratch/54f3b0c98406/adversarial-1-copy/reproduce.py`
- Results: `/workspace/scratch/54f3b0c98406/adversarial-1-reproductions.json`
- Run: `python /workspace/scratch/54f3b0c98406/adversarial-1-copy/reproduce.py`

The script imports the copied test harness to make small synthetic runs, then exercises new inputs and failure cases. It does not use expected semantic fixture answers as evidence of research quality. All file references below are relative to the frozen implementation unless stated otherwise.

**1. High: supplied relationship evidence can bypass its source binding, and its checker cannot see the original safe note.**

Locations: `scripts/run_tools.py:175-179`, `240-254`, `412-416`, `549-553`, `570-577`.

There are two related breaks in the evidence chain.

First, `material_fp` binds original supplied notes only when an evidence record has `context_ref`. No validation requires that reference when `retrieval` is `supplied`. A Funding Reviewer can produce a supplied-note evidence record without it. The bundle passes validation, Source Checker can pass it as supplied, and both machine reviews and the human source gate can become current. A later change to the original supplied note then does not change the decision fingerprint.

The reproduction `supplied_evidence_without_context_binding` changes the offer evidence to `retrieval: supplied`, uses a safe-note locator and omits `context_ref`. After synthetic checks and a synthetic source decision, it corrects the original note to say no invitation was made. Results: `bundle_valid: true`, `fingerprint_unchanged: true`, `source_gate_still_current: true`. This is a failure to enforce an explicit structural handoff, not an attempt to make the CLI judge source truth.

Second, the Source Checker packet contains `context_result`, but not `context_input`. The card restricts the checker to that packet and public sources. Thus even a correctly bound reference leads it to the Context Researcher's extracted statement rather than the original safe note. In `source_checker_lacks_original_note`, the original note's canary is absent, while the derived record with `source_ids: [note-one]` is present. Fingerprinting a source does not make it available to the checker. Tracker packets also omit both context objects, despite the tracker skill's instruction to compare relationships against supplied context.

Consequence: an extraction error or a note correction can preserve an unsupported relationship conclusion and its approvals. The fresh review cannot independently compare a supplied fact with its original supplied source through its allowed input.

Repair: require a valid `context_ref` for supplied relationship evidence, resolve it to validated original source IDs, and include the relevant original safe records and extracted records in the authorized checker packet. Include necessary relationship context in tracker/reconciliation packets. Preserve the Finder boundary. Validate context records at ingestion rather than only when a later fingerprint happens to traverse them.

Verification: a supplied relationship record without a valid reference must fail; changing an original note must stale its dependent checks and gates; the checker must receive the actual safe note; unrelated decisions and public packets must remain unaffected. Test a planned introduction mistakenly extracted as completed and require the fresh checker to see enough input to detect it.

**2. High: the helper drops several required correction and discovery-recovery handoffs.**

Locations: `scripts/run_tools.py:407-435`, `627-652`; `.opencode/commands/run.md`, steps 4-7; `design/board-v2.md`, the source correction, substantive tracker conflict and discovery recovery handoffs.

The correction packet builder selects findings only by a narrow producing role. Funding Reviewer receives non-pass qualification/source reviews. It does not receive human correction events or substantive tracker/reconciliation findings. Tracker Reviewer receives reconciliation findings but not final human correction events. Finder receives coverage findings only, so a public gap found during qualification never reaches its next prepared packet. Qualification Reviewer also does not receive the source-check results promised by its card; its packet contains the cases and context but no review events.

`human_correction_lost` records an actual synthetic event with a unique correction token, then prepares Funding Reviewer. The token exists in `human-decisions.jsonl` and is absent from the owner packet. `qualification_gap_lost` records a material qualification finding owned by Prospect Finder, then prepares Finder. The public gap is absent and `correction_findings` is empty.

Consequence: an agent following its card cannot act on the human's requested repair or the missing search branch. Repeating it spends the bounded correction budget on the same inputs. A coordinator could improvise an extra prompt or hand-edit a packet, but that is not the documented, version-bound handoff provided by the helper. Giving Finder the whole qualification report would also breach the public-only boundary.

Repair: add explicit correction records with target/version, owner, reason, origin event and allowed audience. Route current human corrections and substantive reconciliation conflicts to Funding Reviewer; route clerical and final human patch corrections to Tracker Reviewer. Add a coordinator-approved public-gap record that safely projects a qualification finding into Finder input without private reasons or names. Include relevant source-check results in the qualification packet. Filter superseded findings rather than returning every historical non-pass forever.

Verification: exercise all return arrows with a unique token and inspect the destination packet. Test a human merge request, a final tracker correction, a tracker-discovered substantive conflict, and a post-qualification public search gap. Confirm Finder receives only approved public text and that the required fresh checks renew after repair.

**3. High: the run can appear finished while a passed decision has no tracker result; no-change and empty-result paths also lack a complete closeout.**

Locations: `scripts/run_tools.py:470-510`, `559-561`, `360-362`, `427-429`, `744-753`; `schemas/run-v2.schema.json`, `$defs.proposals`.

Tracker ingestion validates the proposals and unchanged records that happen to be returned. It does not require one disposition for every prepared decision. There is no defined held/conflict result in the envelope. Fresh reconciliation targets only proposals, and it cannot even be prepared when all results are unchanged. Status bases its terminal wording on the proposals that exist, without checking all passed decisions have been accounted for.

In `partial_reconciliation_closes`, both `d-offer` and `d-award` pass the synthetic source gate. Tracker Reviewer returns only the `d-offer` proposal, with no unchanged records. After that one proposal receives review and synthetic acceptance, status reports: `proposed content accepted or held as recorded; no live tracker write or Manager approval implied`. The other passed decision has no proposal, unchanged result or hold. The shipped full-path test contains the same omission and does not assert coverage of the prepared decisions.

A related honest no-result path is unsupported. In `honest_zero_result`, bounded discovery returns no candidates, Coverage Reviewer passes its limits, context records no useful facts and Funding Reviewer returns an empty case set. Status asks for `funding-reviewer` again. The system has no explicit completed, limited search outcome, so it can exhaust the correction limit instead of reporting what it learned. This matters because the design rightly rejects name quotas.

Consequence: a useful prospect can disappear after source approval, ambiguity can become silent omission, and an honest empty search or no-change run cannot be closed through the declared state model.

Repair: make reconciliation account for every prepared decision exactly once as proposal, unchanged or held conflict, with version-bound reason and evidence. Review unchanged/held classifications as part of the full reconciliation result. Preserve outstanding dispositions when processing subsets. Derive completion from all required decisions and dispositions. Add an explicit bounded-search completion record for no candidates, plus its checked limits.

Verification: reject a result that omits one selected decision; retain a visible unresolved disposition across subset runs; review and close an all-unchanged run; close an honest no-candidate run without inventing a prospect. Include these cases in the board/status closeout tests.

**4. High: retiring or merging a decision after a proposal exists leaves canonical state that status and resume cannot read.**

Locations: `scripts/run_tools.py:554-558`, `584-593`, `731-733`, `758-764`, `813-818`.

Funding Reviewer owns a replacement case bundle and may need to merge historical program decisions, a correction that occurred in the original run. The helper permits that replacement but leaves proposals pointing to removed decision IDs. It then calls `status` after saving the new state and clearing the active slot. Status dereferences the missing decision through `material_fp` and raises a missing-dependency error.

In `retired_decision_breaks_resume`, I created a proposal for `d-offer`, then submitted a Funding Reviewer correction that retired that case and kept `d-award`. Ingestion reported `Blocked('Missing dependency: d-offer')`. Inspection showed the new bundle had been committed and the old proposal remained. A subsequent `status` failed with the same error. This is a partially committed correction, not just a rejected bad output.

Consequence: a normal substantive correction can strand the run. The advertised `status`/resume path fails, and the host must edit canonical files by hand or reconstruct state to recover. The command reported failure even though part of the mutation happened.

Repair: handle decision retirement and supersession as a supported transaction. Archive and mark dependent proposals/gates stale before replacing cases; keep retired identifiers or explicit supersession records for history. Make status/render tolerate stale proposals whose target was retired. Perform all validation needed for a successful commit before clearing the role slot and returning success.

Verification: merge two historical decisions into one after proposals exist; retire an excluded duplicate; resume and render the run; show old proposals as retired/stale, keep unrelated approvals current, and require the new decision's affected checks. Inject a post-validation failure and confirm state is atomic or explicitly recoverable.

**5. Medium: documented applicant-specific invitations are unreachable through the normal CLI.**

Locations: `scripts/run_tools.py:106`, `188-191`, `554-556`, `865-871`, `915-919`; `schemas/run-v2.schema.json`, `$defs.need`.

The invitation validator correctly requires `need.applicant_id` and matching applicant/scope. However, `init` always constructs a need with only ID, brief text, revision and dependencies. There is no applicant-ID argument. `revise-need` changes only brief text and revision. Funding Reviewer must return the exact need and therefore cannot add the missing field, even if the brief and safe notes clearly establish the applicant.

`invitation_unreachable` shows that a normal initialized need has no `applicant_id` and a matching invitation record is rejected. The shipped invitation test adds the field directly to an in-memory bundle, which bypasses the live host input path and misses this gap.

Consequence: a valid documented invitation cannot be represented through the supported commands. A host must edit manifest/cases manually or downgrade an actionable route for a purely technical reason.

Repair: expose structured known applicant facts in `init` and a versioned need-update command. Keep unknown identity explicit. Do not weaken the invitation match rule.

Verification: initialize a run with a safe applicant ID, qualify a matching dated invitation through real ingestion, reject another applicant or scope, then change the applicant through the supported command and verify dependent gates become stale.

**6. Medium: a review marked pass can carry an unresolved material finding and still open the human gate.**

Locations: `scripts/run_tools.py:267-270`, `563-583`, `639-648`; `schemas/run-v2.schema.json`, `$defs.finding` and `$defs.review`.

The helper checks that `verdict` is one of three values and findings is a list. It treats `pass` as sufficient even when that list explicitly reports a material unresolved defect. This is a contradiction the code can detect without judging the underlying research.

In `material_finding_with_pass`, Qualification Reviewer returns `pass` plus a material eligibility finding with `disposition: unresolved`. Ingestion accepts it, the synthetic human source gate passes, and the human evidence view does not display the finding. Results include `gate_passed: true` and `finding_in_review_view: false`.

Consequence: inconsistent model output can bypass the documented rule that unresolved material findings hold the decision. The human may be asked to approve a record without being shown the checker’s recorded objection.

Repair: validate finding structure and disposition. A pass must have no unresolved material findings. A claimed resolved finding needs a disposition and verification record bound to the repaired version, with fresh review where required. Render current material objections and dissent beside the decision.

Verification: reject contradictory pass/unresolved outputs at every review stage. Accept a repaired version only after the relevant verification. Test malformed findings, carried-forward dissent and material findings that affect more than one decision.

**7. Medium: the prescribed human evidence view hides several decision fields the user is supposed to judge.**

Locations: `scripts/run_tools.py:768-781`, `792-804`; `.opencode/commands/run.md`, step 5; `design/revision-v2.md`, “What the person sees.”

The source-review view shows scope, Action, Why Review, evidence basis, links, unknowns and local claims. It does not show strategic value/reason, urgency/basis, the radar source/fallback date, or outcome-specific blocker/research question/internal-check fields as such. Some happen to be repeated in prose Actions; the contract does not require that duplication. Cross-case dependent claims are also not rendered by the loop over only the current case's claims.

`important_review_fields_hidden` renders the shipped valid fixture. The radar fallback date `2027-03-01`, radar program source, strategic-value reason and urgency basis are all absent from `source-review.md`. The Action refers to “the fallback date” without showing it. CSV includes some value/urgency JSON but not the full radar schedule, and the host is told to lead with the Markdown view.

Consequence: the displayed review scope can be narrower than the substantive fingerprint the human approves. The user cannot use the main view to compare urgency with value or see exactly when and where a radar decision should be revisited.

Repair: render every material outcome-specific field in plain language, including value, urgency, dates, provenance, independent-review limits and the relevant dependency claims regardless of their storage case. Keep the audit digest out of the main view. Derive the display from canonical fields rather than requiring optional repeated summaries.

Verification: render one valid instance of every outcome and compare the shown decision with the substantive record. Confirm the radar source/date, scope of an exclusion, invitation limits, internal question and urgent date are visible. Confirm shared or cross-case decisive claims cannot be hidden.

**Checks that work and should be retained**

The public Finder packet omits the tracker, supplied context and expected fixture answers in the tested path. The cards deny shell and broad reads, although actual enforcement remains a host/runtime question. Separate public discovery and context work is a sound boundary; the repairs above should not erase it.

Current official offers can be admitted without award history. The helper rejects an unverified lead as a current opportunity, requires a usable current route, requires an award record for verified-award admission, and requires scoped facts for exclusions. The prompts address the specific errors of inferring legal status from a university label, overextending service-area rules and treating an old grant as a new invitation. These are useful constraints. They do not establish that a live model will apply them well.

Dependency fingerprints already distinguish substantive Action changes from unchanged source claims and preserve unrelated decisions. Shared evidence changes propagate through declared dependencies. Tracker snapshot changes stale proposals without unnecessarily discarding the source gate. The missing context binding in finding 1 should be fixed within this design.

The tracker guard enforces exact owner Action/Why Review, existing Update targets, exact old values, meaningful patches and explicit owner-authorized supersession of protected historical fields. The history-preservation tests pass. There is no live write or outreach command.

Human events require an explicit choice, current fingerprint and provenance fields; fixture events cannot complete real gates. Required panel completion blocks positive human gates. Panel receipt validation enforces the 6 + 1 + 4 + 1 role sequence, fresh unique declared IDs, full nonempty report sets, declared peer separation, current fingerprint, reported opens and zero declared unresolved material findings. I did not find evidence that the frozen status pages claim a completed live revision-2 run. They remain conservative.

The board preserves the five named lanes and displays discovery recovery, context, independent source/reasoning checks, separate human gates, tracker history and Manager authority. The relationship and outcome detail panels make the intended distinctions understandable. Its correction and closeout arrows describe intended behavior that is not yet fully implemented, as findings 2-4 show. The “implementation in progress” label is appropriate at this freeze.

**Other limits and concerns, not established defects**

The helper is explicitly a host-managed protocol, not a model client. I do not treat the absence of an autonomous model API runner as a defect by itself. A capable host could execute the happy path with the available cards and ordinary helper commands. The packet gaps and unsupported correction states above are concrete barriers to carrying out the full documented workflow.

I did not try to prove that a hostile host could fabricate receipts or edit files. The contract openly disclaims such attestation. Nor do I claim that JSON schemas can prove a funding source, complete eligibility scope, a real professional connection or willingness to introduce. These remain source-review tasks. The report flags missing mechanically enforceable fields or unavailable evidence, rather than demanding semantic certainty from code.

Budgets are partly preconditions and partly ingestion checks. Rejected attributable outputs consume reported effort, missing usage blocks further dispatch, and role/correction/shared ceilings exist. The host must still compute remaining retrieval budget before external dispatch; the prepared packet contains policy ceilings, not an explicit per-invocation remaining allowance. I did not reproduce a completed run exceeding a declared budget. Adding a remaining-budget projection would reduce host error, but the primary defects above should come first.

The conditional panel's repair/resume path needs a live or staged host exercise. Material edits stale its receipt, which is safe. The helper does not prepare the panel-role slots or provide a detailed transition for preserving unaffected panel work after repairs. The host is told to do that work. I have not demonstrated false panel completion from an honest host, so I do not present this as a separate blocker. Test an actual accepted repair under the shared cost allowance before claiming the whole panel protocol works end to end.

The diagrams are long and require zoom, but that is a preference and usability-testing matter. The screenshots do show legible lanes, labels and detail panels. I did not infer a broken Figma link or original-board change from them.

**Remaining validation before a readiness claim**

After the repairs, rerun the 16 existing tests plus the counterexamples above and add full correction, no-change, no-result and subset-resume paths. Use a supplied-note mistake and a tracker substantive conflict so a checker must inspect actual input rather than echo a prepared expected answer. Exercise a panel with one material repair and preserve the complete raw reports and verified disposition.

Then run one real funding need with actual fresh workers and independently opened sources, safe context, a dated mock tracker and the true human stopping points. Record whether the worker permissions actually deny forbidden access. Evaluate useful supported next moves, missed routes, false exclusions, factual errors, retained history, review burden and cost. Compare with a single-agent run at the same total budget and repeat on a second need. Nothing in these synthetic results establishes discovery quality, practical time savings or full end-to-end effectiveness.
