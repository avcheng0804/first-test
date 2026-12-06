Independent adversarial review of original-system revision 2

Recommendation: **needs correction** before a live pilot is presented as a working end-to-end workflow. The design retains the three core roles, independent public discovery, two separate human gates and Manager authority. It makes useful distinctions between past awards, current offers, relationships and next actions. The board and status also state the limits of the current build. The main problems are in the handoffs and state accounting: several required return paths do not put the needed information in the next worker's packet; supplied facts can escape dependency binding; and completion can be reported while a passed decision has no reconciliation result.

This is a review of the whole frozen implementation, not of the separate Claude demo. I read the neutral task, handbook, README, command, all agent cards and three skills, helper, schema, configuration, contract, tests, revision design, review protocol, board source, status, original Milestone 2 design and relevant historical sources and run evidence. I did not read peer adversarial reports, council reports, design synthesis or the revision review report. I did not edit the repository, Figma or GitHub. The 51 paths in the supplied freeze file still match their hashes.

The repository root for path references below is `/workspace/scratch/54f3b0c98406/first-test-original`. Tests ran in `/workspace/scratch/54f3b0c98406/adversarial-3-temp`, with each harness run using its own temporary ROOT. All 16 supplied mechanics tests passed. I then ran twelve independent probes. These used synthetic records to test mechanics, not to establish funding facts or model quality. The probes and captured results are at:

- `/workspace/scratch/54f3b0c98406/adversarial-3-temp/probe.py`
- `/workspace/scratch/54f3b0c98406/adversarial-3-temp/probe-results.jsonl`
- `/workspace/scratch/54f3b0c98406/adversarial-3-temp/probe-extra.py`
- `/workspace/scratch/54f3b0c98406/adversarial-3-temp/probe-extra-results.jsonl`

Run those Python files to reproduce the observations. The output files contain pretty-printed JSON objects, one probe at a time.

**1. High priority: required corrections and fresh review evidence are absent from downstream packets.**

Paths: `scripts/run_tools.py:413-435`, `.opencode/commands/run.md:31-49`, `.opencode/commands/run.md:55`, `.opencode/agents/qualification-reviewer.md:31`, `design/board-v2.md:133-146`.

`prepare` gives Funding Reviewer only failed qualification and source-check events. It gives Tracker Reviewer only failed reconciliation events. Neither gets the actual human correction events. Finder gets only failed Coverage Reviewer events. A later Qualification Reviewer finding asking for a public search expansion has no supported packet handoff to Finder. Qualification Reviewer also receives no Source Checker events or observations, despite its card and the map telling it to inspect those results.

The probes demonstrate all three gaps:

- After `human(... gate='source', decision='needs_correction', reply='Needs correction: HUMAN_CORRECTION_CANARY current call excludes our applicant.')`, `status` correctly says `Funding Reviewer correction`. Yet `prepare(..., 'funding-reviewer')` produces no occurrence of that correction. The worker is told to correct a case without receiving the human's reason.
- After Qualification Reviewer returns a material finding owned by Prospect Finder containing `PUBLIC_RETRY_CANARY`, the new Finder packet has `correction_findings: []`. This is the recovery path needed when qualification rejects the useful set after an initially acceptable coverage check.
- Source Checker observations marked with `SOURCE_CHECK_OBSERVATION_CANARY` are absent from the Qualification Reviewer packet. That reviewer cannot inspect the fresh checker's actual observations, scope limits or discrepancies.

A host could patch these gaps by inventing extra handoff fields or placing full comments into dispatch prose, but that is neither the documented helper path nor the required packet-only worker boundary. Forwarding the raw qualification report to Finder would also risk exposing context. The missing safe retry handoff is especially important because weak discovery recovery was a stated reason for this revision.

Repair: add explicit version-bound correction and review inputs. Route source human corrections to Funding Reviewer; route tracker human corrections by owner; route substantive reconciliation findings to Funding Reviewer; include the actual current source-check results in qualification packets. For Finder, create a separate public retry request containing only the public need, public evidence and a scoped public gap. Record its origin without exposing internal reasons. Include only live findings or mark superseded ones clearly. Keep the existing input fingerprints over these contents.

Verification: replay each missing-handoff probe. The owner must receive the exact relevant correction; the public retry packet must contain the gap but no context canary or tracker content. Then run the correction through owner output, fresh checks and renewed human gate without host edits to canonical claims.

**2. High priority: supplied relationship facts are not reliably independently checkable or bound to their original notes.**

Paths: `scripts/run_tools.py:177-179`, `scripts/run_tools.py:240-254`, `scripts/run_tools.py:413-416`, `scripts/run_tools.py:549-553`, `scripts/run_tools.py:574-577`, `schemas/run-v2.schema.json:87-99`, `spec/run-contract-v2.md` paragraph beginning “For supplied facts”.

There are two linked defects.

First, Source Checker gets `context_result`, not the referenced safe `context_input` records. Context Researcher can return a shortened statement and source IDs. The checker then sees the author's extraction and the case evidence, but cannot inspect the actual supplied statement behind them within its permitted packet. In the probe, the original note contains the fixture canary, the evidence correctly references `ctx-one`, and the source-check packet still contains no original note. This does not meet independent verification of the extraction. It is separate from the honest limit that a private interaction cannot be proved from public research.

Second, `context_ref` is optional in both schema and validation. `material_fp` binds original notes only when that field happens to exist. A case evidence record can say `retrieval: 'supplied'` and `locator: 'note-one'`, omit `context_ref`, pass source checking as supplied evidence, and reach a human evidence pass. Changing the original note afterward leaves both the fingerprint and source pass current. The `supplied_without_context_ref` probe returns `true` for all three facts: unlinked supplied evidence passed, fingerprint unchanged after correction, and source pass still current.

This is an avoidable mechanical gap. The contract explicitly rejects copying a supplied relationship statement without its context reference, and the implementation already knows which evidence records claim to be supplied.

Repair: require a valid provenance link for supplied facts; validate Context Researcher IDs and source IDs on ingestion; include the exact referenced approved safe notes in Source Checker packets, with dates, status and provenance. Give Tracker Reviewer the necessary safe context records for relationship conflict checks as well. If some supplied evidence is not relationship context, define another explicit input reference type rather than leaving it unbound. Preserve the existing public Finder boundary.

Verification: a supplied record without a valid origin must fail before qualification can pass. A checker packet must contain the allowed original note, not just its summary. Changing a referenced source note must stale dependent claim checks, decisions and human gates, while leaving unrelated records current.

**3. High priority: reconciliation does not account for every selected decision and can report closure with work missing. No-change and empty-search endings are also incomplete.**

Paths: `scripts/run_tools.py:470-510`, `scripts/run_tools.py:559-561`, `scripts/run_tools.py:360-362`, `scripts/run_tools.py:720-753`, `schemas/run-v2.schema.json` definition `proposals`, `.opencode/commands/run.md:47-59`.

Tracker output is checked proposal by proposal. There is no check that each prepared decision has exactly one result: Add, Update, unchanged or a specific hold. The documented envelope has proposals and unchanged arrays but no defined hold record. Fresh reconciliation targets only proposals. Status then looks at the proposals that exist rather than the full set of required dispositions.

Reproducer: pass both `d-offer` and `d-award`, prepare Tracker Reviewer without a subset, return only the valid `d-offer` proposal and no unchanged records, pass reconciliation, then accept that one proposal. The helper accepts all steps. `status.next_required` becomes `proposed content accepted or held as recorded; no live tracker write or Manager approval implied`. Yet `d-award` has no proposal, unchanged result or hold. Its own decision status still says `reconciliation`. The global result contradicts that unfinished item. The existing full-path test also omits the second passed decision, so its success does not catch this defect.

For a no-change-only output, validation accepts the record, but `prepare reconciliation-reviewer` fails with `No proposed changes to review`. There is no fresh review target for the unchanged judgment or its match, even though the Reconciliation Reviewer is supposed to catch omitted unchanged rows and poor matching. Status offers `tracker-reviewer or inspect unchanged records`, not a resolved no-change outcome. An honest empty search similarly accepts an empty Funding Reviewer bundle but status keeps asking for Funding Reviewer; downstream review preparation requires at least one decision. A bounded search with no supported candidate is a legitimate result, not an instruction to invent a candidate or repeat forever.

Repair: record reconciliation dispositions for every prepared decision, including explicit holds and questions. Require complete, non-overlapping coverage of the selected scope. Bind unchanged and held results to the decision and snapshot and make them fresh-review targets where appropriate. Retain previously valid dispositions when processing a subset. Compute run closure from all decisions and dispositions. Add explicit bounded-empty and all-unchanged terminal states that keep research limits visible and do not fabricate a human acceptance of a nonexistent patch.

Verification: omission, duplicate disposition and mismatched no-change identity must block closure. Mixed Add/Update/unchanged/hold output must show each result. All-unchanged and empty-search paths must stop truthfully after the required checks. A later subset correction must not drop other accepted results.

**4. Medium priority: documented invitations cannot be entered through the supported need interface.**

Paths: `scripts/run_tools.py:106`, `scripts/run_tools.py:188-191`, `scripts/run_tools.py:556`, `scripts/run_tools.py:865-871`, `scripts/run_tools.py:915-918`, `schemas/run-v2.schema.json` definition `need`.

The invitation guard correctly requires `need.applicant_id`. But `init` constructs only `id`, `brief`, `revision` and `deps`; there is no applicant ID argument or structured-need input. `revise-need` changes only the text brief. Funding Reviewer must return the exact host need, so it cannot extract and add the applicant ID itself.

Reproducer: construct a documented invitation claim and matching route. Without the ID, validation fails with `invitation must match this applicant and route scope`. Add the ID to the Funding Reviewer output and ingestion fails with `Funding Reviewer cannot alter the public need`. Putting the name in the text brief does not populate the required field. The existing invitation test mutates an in-memory bundle directly, which bypasses this supported-run limitation.

Consequence: a legitimate documented invitation cannot reach the current-opportunity path without an undocumented manifest edit, even though invited opportunities are an explicit supported outcome. This is an input-interface defect, not a request to loosen invitation proof.

Repair: allow the host to set or revise a stable applicant identity as structured public-safe need data, with an explicit unknown state and dependency invalidation. Keep the exact-need and matching-scope checks.

Verification: complete an invitation case using only documented commands and host inputs. Test identity changes, wrong applicants and different program scopes as negative cases.

**5. Medium priority: a declared unresolved material finding can still produce a current pass and human advancement.**

Paths: `scripts/run_tools.py:267-270`, `scripts/run_tools.py:566-578`, `scripts/run_tools.py:639-646`, `schemas/run-v2.schema.json` definitions `review` and `finding`.

Review ingestion accepts any findings list alongside `verdict: 'pass'`. `reviewed` then considers only the verdict. A reviewer output with a correctly structured finding, `severity: 'material'`, and `disposition: 'unresolved'` is accepted as a pass. My probe then passed Qualification Reviewer and recorded an explicit fixture human evidence match. The resulting source pass was current.

A reviewer can make an internally inconsistent output without a hostile host. The code need not judge whether the source is true to catch a reviewer explicitly reporting an unresolved material problem. The prose rule says such a finding holds the affected decision.

Repair: define allowed finding states and reject inconsistent pass envelopes. A material finding needs a recorded disposition and evidence of verification before a current pass can consume it. If semantic judgment still belongs to the fresh checker, require that checker to provide a valid closure record, rather than accepting contradictory labels.

Verification: pass plus unresolved material finding must block. A minor observation may coexist with a pass. A resolved material finding must identify what changed and the actual verification record for the current version.

**6. Medium priority: incomplete or rejected council work is absent from the effort ledger.**

Paths: `scripts/run_tools.py:656-704`, `config/pilot-v2.json`, `design/review-protocol-v2.md:20-32`, `spec/run-contract-v2.md:192-200` and council receipt section.

Routine rejected invocations are counted, which is useful. Council invocations and their opens are recorded only after a fully valid completion receipt. If six members and a synthesizer have completed but later seats fail, the receipt is correctly rejected as incomplete, but the seven completed invocations and reported opens are not recorded. No documented per-seat panel ingestion command exists.

The `partial_panel_accounting` probe submits seven attributable fixture seats and five reported opens. It gets the expected incomplete-panel error. The persisted ledger remains zero council invocations and zero panel opens. A later attempt therefore has no mechanical cost history or reused-ID history from those completed seats. The limit is not that the CLI cannot observe external work. The host has provided the work records, but the CLI discards them when refusing completion.

Repair: separate recording work from clearing the panel blocker. Record and archive each attributable panel attempt, report, actual usage and terminal state as it occurs, including failed or stale work. A completion receipt should refer to that ledger and validate membership, fresh identity, ordering, current scope, findings and remaining budget. Keep an incomplete panel blocked.

Verification: partial, stale and rejected panels must consume the known effort and preserve identities. A later valid panel must include prior effort in its ceilings. Unreported usage should block further dispatch until accounted for, as it does for routine roles.

**Additional confirmed structural gap, lower priority than the six findings above.**

At `scripts/run_tools.py:192-195`, two relationship edges need only endpoint strings, a status, an observation date and an ID present in route dependencies. The validator does not require an event date or explicit unknown; it does not verify that `claim_id` names a claim; and it does not ensure that two edges share the same intermediary. A probe using Applicant → Intermediary and Different intermediary → Funder, with no event dates, passes validation. The source meaning and claimed willingness must still be judged by reviewers, but type, date-presence and route-continuity checks are possible without judging source truth. Tighten those checks and test valid direct and one-intermediary routes. I do not claim this probe establishes that an actual model would mistake those two edges for a useful introduction.

**What works and should be kept.**

The core workflow remains recognizable. Funding Reviewer owns Action and Why Review; Tracker Reviewer has no web; two distinct human decisions are required; Manager approval stays separate. The helper contains no outreach, submission or live-tracker writer. Existing historical inputs and outputs remain distinct from new run state.

The initial Finder payload excludes the supplied context, tracker and expected answers. Later discovery is append-only, and new discovery changes the coverage fingerprint. Coverage review must pass before context and qualification. Current official offers can qualify without an award history, with an explicit offered-support label in the CSV. There is no hard three-name cap. The semantic test specification covers the prior weak-demo failure modes without putting expected results into worker packets.

The code catches missing dependencies, cycles, duplicate record IDs, stale source and tracker fingerprints, exact Action/Why Review changes, wrong old patch values, empty patches and protected historical-field overwrites. A change to Action leaves unchanged source claims checked but invalidates qualification, human evidence approval and downstream proposal acceptance. Shared evidence invalidates all declared dependent decisions; unrelated closures can stay current. These existing tests passed.

Independent source checks need checks for every declared evidence dependency. Failed or cached retrieval cannot pass as a successful fresh public open. The helper records attributable rejected routine calls and their usage. Distinct invocation IDs, packet fingerprints, fixture/actual separation and pending human replies are checked. Panel completion rejects missing seats, reused identities, stale scope, peer access for generation members and declared unresolved material counts. These are useful checks, within the stated trust limit of host-reported receipts.

The README, revision design and status distinguish files/configuration, helper tests, live model operation, true human completion and proven utility. I found no claim that revision 2 has already completed useful live research. The historical run note keeps final acceptance pending. I did not independently rerun the reported OpenCode configuration-load check, so that remains a host-recorded result rather than my verified live tool-denial result.

The board source and screenshots keep the original five role lanes and clearly show owner corrections, public discovery recovery, separate source and tracker decisions, conditional council work, relationship limits and Manager authority. The detail panels explain the six attention outcomes and version changes well. The screenshots I inspected show readable labels at sufficient zoom and an explicit implementation-in-progress banner. The principal board problem is the gap between several drawn handoffs and the actual packets described above, not its visual presentation. I did not inspect the live board or independently prove that the original board node remained byte-identical.

**Limits, preferences and concerns that do not establish a defect.**

More fresh agents may share a wrong assumption, but reviewer count alone is not a reason to reject this implementation. The design states that limitation. Six whole-task proposals, separate adversarial review and two distinct synthesis roles are explicit in the protocol and cards. I did not evaluate the substance of the development council because those reports were outside this independent review's permitted inputs.

The standard-library helper does not itself call models or verify external executions. That is stated clearly, so the absence of a model API client is not a defect. A native host can dispatch the ordinary stages using these packets. Runtime council packet construction is a manual host task rather than a supported `prepare` role; this should remain visible in the status and should be exercised before calling it a smooth one-command capability.

Public-source accuracy, actual funding fit, legal applicant status, scope interpretation, whether an overlap matters, and whether an Action helps the Researcher are semantic questions. Passing structural tests cannot answer them. I did not browse live funding sources or make a legal eligibility judgment. No result here proves source truth or research utility.

The budget is a pilot choice. Its size is not an observed defect. `prepare` gives a full policy rather than a computed remaining allowance, while usage checks mostly occur after external work. The host is explicitly responsible for checking budget before dispatch. Adding remaining allowance to packets and status would reduce avoidable overspending, but I have not treated that usability improvement as a separate blocking finding. The incomplete-panel accounting finding concerns known supplied usage, not that general external-host limit.

The helper sends a same-case Tracker Reviewer more nondecision records than the selected dependency closure strictly needs, and its `source_approvals` filter can include historical events for a currently passed decision. These merit narrower packet tests. I have not demonstrated a resulting unauthorized tracker proposal from those facts alone.

**Required verification after repair.**

Run the existing suite and the independent counterexamples, with positive paths for the corrected cases. Exercise real host dispatch and tool permissions for one safe need before claiming the run works in OpenCode. Include a human source correction, a post-qualification public expansion, a supplied-note correction, a legitimate invitation, a no-change decision, a reconciliation hold and a partially failed council. Inspect the actual packets and rendered decision views at each stop.

Then conduct the planned live semantic evaluation with held-out source cases, the same-budget simpler baseline and a second funding need. Score supported useful next moves, missed routes, false exclusions, material errors, preserved history, review time and effort. Keep fixture answers out of worker packets. The current synthetic suite is a useful base for mechanics, but it does not yet support a claim that the revised system finds better funders or saves the Researcher's time.
