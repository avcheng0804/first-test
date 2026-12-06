# Fresh verification of repaired revision 2

**Verdict: not yet ready for the bounded live pilot.** The repairs close much of the accepted ledger, and all 33 repository tests pass. Independent probes still find a blocked owner return path, a material-finding bypass, two ways to oversupply tracker packets, missing material review content, and an incomplete panel repair handoff. The held-conflict closeout is also narrower than the documented contract. These are small repairs to the current design, not a case for more roles or another architecture.

I inspected the repaired implementation independently of its repair mapping. I read the task, full accepted synthesis, current handbook, README, run command, cards, skills, contract, helper, schema definitions, policy, tests, design/review/status documents and board source. I inspected generated source and tracker views from synthetic runs. I did not change the original repository, board or GitHub, run live research, contact anyone or delegate. All 53 files in `repair-frozen-sha256.json` still match the freeze.

The isolated copy is `/workspace/scratch/54f3b0c98406/verify-repair-ORXcYi`. All reproduction code, outputs and synthetic run archives below are inside that copy. References to `scripts/run_tools.py` use the repaired frozen file's line numbers.

## Per-finding result

| Finding | Verdict | Actual evidence and remaining limit |
| --- | --- | --- |
| F01 supplied originals | **Closed mechanically** | `validate_bundle`, `validate_context`, `context_projection` and `material_fp` require and resolve supplied provenance, expose the original and extraction, and bind both to dependent fingerprints. My adapted missing-reference probe is rejected; the valid original-note canary reaches Source Checker. The repository regression changes an original, stales the affected fact/human gate, retains the unrelated gate and keeps the note from both public roles. This makes the contradiction checkable; it does not establish that a model will catch it. |
| F02 correction delivery | **Open** | Exact human source/patch requests and prior artifacts now reach their owners. The integrated test covers public retry, original-note correction, human correction, substantive tracker conflict and retirement. But a normal aggregate Reconciliation Reviewer finding prevents Tracker Reviewer from preparing its repair. Aggregate correction records are also excluded from its correction/verification packets. See V01. |
| F03 complete reconciliation/empty endings | **Limited** | Missing and duplicate dispositions fail. A subset retains the other result; all-unchanged results get fresh review. A checked empty result closes without a human event. My adapted omission is rejected. A freshly reviewed held conflict is retained but its main status sends the run back to generic source checks and human decisions instead of the promised explicit held ending. See V06. |
| F04 retirement and interrupted commit | **Closed for tested paths** | `retire_missing`, journaled `commit`/`recover`, and current-target status/render avoid deleted-target dereferences. The regression merges after acceptance, injects a second-file write failure, blocks mixed-state reads, recovers the exact ingest, then splits and renders. Unrelated approval survives; new decisions require gates. This is an exercised recovery point, not proof against every filesystem failure. |
| F05 material findings | **Open** | All four review stages reject pass plus an open material finding; malformed resolved versions fail. The multi-target fix test passes. However, a later report can reuse the ID as `minor/accepted_minor`, erase the prior material lifecycle, and release an affected decision without repair or verification. See V02. |
| F06 search/result scope | **Closed mechanically** | `result_scope` binds discovery, need, case identities, decision versions and empty closeout. Tracker dispatch stops after an expansion and after Coverage alone; whole-result Qualification must renew. Unchanged source facts and exact human events stay valid. My adapted competing-branch probe is blocked. Adding/removing decisions changes the same scope fingerprint. |
| F07 reachable invitation | **Closed mechanically** | The suite executes actual `init --applicant-id` and `revise-need --applicant-id` CLI commands in an isolated workspace, ingests the invited case, checks it and records the fixture gate. Revision stales the gate. Wrong applicant/scope remain rejected; worker need mutation remains forbidden. `--clear-applicant-id` is exposed and uses the same versioned host path. |
| F08 relationship path | **Closed mechanically** | Validator checks actual claim type, allowed status, explicit event date/unknown, endpoints, adjacency, no repeated node and at most two edges. Direct and two-edge positive paths pass; disconnected/reversed/wrong-endpoint/type/date/status/three-edge paths fail. My adapted original disconnected route, with all new required fields supplied, fails for disconnection. Overlap/planned introduction cannot become usable access. This does not prove a real connection. |
| F09 human review record | **Open** | All six outcomes, value/urgency, radar fallback, cross-case claims, originals and plain gates are now shown. But actual fresh-check retrieval failures are omitted while earlier owner retrieval is shown as success. Canonical opportunity terms and dates are also omitted. See V03. |
| F10 effort and panel repair | **Limited; panel handoff open** | Failed/partial panel costs and identities survive and count once; missing usage has an audited repair; remaining role/shared allowances are visible and exhausted Source Checker opens block dispatch. My rejected-panel replay records exactly 12 calls and 10 opens after resubmission. The supplied three-call test preserves 12 original reports, changes rationale, ingests three distinct repair calls, binds revised scope and resumes. Yet the permitted repair packets carry only material finding IDs, not the actual findings/report text. See V05. Thus the arithmetic/state transition works, but fresh allowed workers lack the repair task. |
| F11 selected tracker closure | **Open** | Canonical collections/shared evidence now filter to selected transitive dependencies, retaining real cross-case identity. The original unselected-record canary is absent. But unfiltered review envelopes and raw compound human replies expose unselected context. See V04. |
| F12 ordinary replies | **Closed for the stated mapping contract** | Exact-label shortcut rejects the original conditional prefix, bare `ok` and ellipsis. Compound pass/hold preserves raw text with explicit per-target quoted mappings; omissions stay pending; clipped/conditional/conflicting mappings fail. Host interpretation and identity remain trusted provenance limits, not an NLP guarantee. The raw-reply packet leak is assigned to F11, not a reason to discard the raw audit event. |

## Confirmed remaining defects

### V01 · P1 · A reconciliation finding blocks its own repair owner

**Reproduction:** `independent_probes.py`, `F02_reconciliation_return`. Start with two source-passed decisions and complete proposal/unchanged dispositions. The fresh Reconciliation Reviewer returns `needs_correction`, with a material finding owned by `tracker-reviewer`, `affected_versions` containing its prepared `reconciliation` fingerprint and the message `RECON_FIX_TOKEN`. Ingest succeeds and records an owner correction. Default Tracker Reviewer preparation fails with `No decisions available for this stage`. Explicitly selecting both decisions fails with `Current evidence decisions are required for: d-offer, d-award`.

**Cause:** `open_findings` treats `reconciliation` as a blocker for every source target (lines 562–575). `source_passed` uses that result (534–535); Tracker Reviewer requires source-passed inputs (629–632 and 675–676). Thus a clerical finding erases the dispatch prerequisite needed to fix it. In addition, lines 727 and 733 filter aggregate `reconciliation` corrections out because they accept only selected decision/proposal IDs. For aggregate corrections, `add_correction` also falls back to the case bundle as `prior_artifact`, rather than the reconciliation result (357).

**Smallest repair:** Scope clerical reconciliation findings to reconciliation/acceptance, while permitting their author to revise already source-approved inputs. Carry the relevant aggregate correction, prior disposition/patch set and fresh verification target through the owner loop. Keep unresolved material findings blocking final acceptance. Add an end-to-end failed reconciliation → owner correction → fresh reconciliation → human acceptance regression, without a new source approval for clerical changes.

### V02 · P1 · An open material finding can be downgraded away by ID

**Reproduction:** `F05_material_downgrade`. Start with two source-passed decisions. A Source Checker finding named `recon-issue` declares material/open and affects both current decision fingerprints. Both become blocked. A later fresh Source Checker report repeats the same ID and affected versions, changes severity to `minor`, disposition to `accepted_minor`, and verdict to `pass`, with no owner change and no verification. It is ingested. `source_passed(d-award)` becomes true and its open findings list is empty. `d-offer` remains blocked only by the one separately generated correction.

**Cause:** `validate_findings` checks only the submitted envelope, not its prior lifecycle (547–559). `open_findings` replaces history by finding ID (562–570). Ingestion creates the author correction only for `next(iter(affected_versions))` (around 929–935). Together these allow a later minor label to release another materially affected target.

**Smallest repair:** Preserve a finding's issued material severity and affected scope across updates. Require explicit current verification for closure of every materially affected target; do not let later minor entries supersede unresolved material history. Bind IDs/lifecycle to their actual finding, and retain all affected targets in the correction relation. Regression: repeat this exact downgrade and confirm neither decision advances until verified closure.

### V03 · P2 · The review view hides fresh failures and canonical offer fields

**Reproduction A:** `F09_fresh_source_failure_view`. Keep the owner's evidence at `retrieval: success`. Ingest a fresh Source Checker `hold` whose checked sources have `retrieval: failed` and observation `FRESH_SOURCE_FAILED_TOKEN: official server refused access`. Render. The source view contains `Retrieval: success`, but neither the failed attempt nor its observation.

**Reproduction B:** `F09_canonical_terms_view`. Through Funding Reviewer ingest, add canonical opportunity terms `CANONICAL_TERMS_TOKEN: award capped at 1000; equipment only` and `application_dates: CANONICAL_DATES_TOKEN: closes 2026-12-20`. Render. Both are absent from the main source view.

**Cause:** The rendering loop handles claims, owner evidence and routes, but not opportunities/funding examples or current `checked_sources` observations (1291–1316). The repository failure-view test changes the owner's evidence itself to failed, so it does not cover an independent failed attempt.

**Smallest repair:** Render the material canonical opportunity fields and relevant current checker observations with attribution, version, retrieval result and limits. Distinguish the owner's earlier successful retrieval from the fresh failure. Do not require duplication in an optional claim or display field. Keep the human gate wording and separate audit hashes already implemented.

### V04 · P2 · Tracker scope filtering misses review and human-event envelopes

**Reproduction A:** `F11_unselected_findings`. After reconciliation, create a current finding affecting only `d-award`, with text `UNSELECTED_PRIVATE_CONTEXT_TOKEN planned introduction to unrelated funder`. Prepare Tracker Reviewer for only `d-offer`. Its canonical case closure is correct, but `inputs.correction_findings` still contains the complete unselected finding/review envelope.

**Reproduction B:** `F11_compound_reply_scope`. Record the raw reply `Pass d-offer. Hold d-award because UNSELECTED_REPLY_CONTEXT_TOKEN describes a private route.` Map only the explicit first clause to d-offer. Prepare Tracker Reviewer for d-offer. Its `source_approvals[0].reply` exposes the whole raw reply, including the unselected context.

**Cause:** Line 720 copies all non-pass reconciliation reviews. The source approval selection at 709 filters events by target, but each event still contains the entire raw compound reply. The later filtering at 724–728 does not project either envelope's contents.

**Smallest repair:** Project relevant current findings and the selected approval mapping/quoted clause, with audit references. Keep the unchanged full reports/raw replies in host history. Apply the selected dependency boundary to every packet field, not only case collections. These probes establish packet oversupply, not an external disclosure or live tracker action.

### V05 · P2 · Panel repair workers receive IDs without the material issue

**Reproduction:** `F10_panel_finding_packet`. Record the original 12 reports with an unresolved `finding-one`; the final synthesis text says `MATERIAL_PANEL_TOKEN: The rationale incorrectly treats the offer as paying operating costs. Correct the material rationale and verify costs.` Prepare the allowed panel-repair Source Checker and Funding Reviewer packets. Neither contains that text or the report. Their panel input contains only from/current fingerprints and `material_finding_ids: ["finding-one"]`; owner corrections are empty.

**Cause:** Line 730 projects only identifiers. The reports are retained in the manifest, but the worker cards prohibit reading run archives. The documented bounded transition does not require a host `correct` event before preparing these calls. The synthetic successful repair supplies the intended change and verification directly from the harness, which knows facts absent from the worker packet.

**Smallest repair:** Include the accepted finding's exact requirement, evidence, affected scope and relevant original synthesis/report content in the authorized three-call packets, or require a concrete version-bound correction record before repair preparation and include it for both checkers. Keep original reports immutable and bind final verification to the revised artifact as now. Re-run the same three-call budget path with unique finding-body tokens visible at each required handoff. No extra panel seats are needed.

### V06 · P2 · A checked held disposition does not reach the documented held ending

**Reproduction:** `F03_held_end`. Reconcile d-offer to a version-bound hold with an exact question and Funding Reviewer owner; reconcile d-award to unchanged. Fresh Reconciliation Reviewer passes the complete result. The tracker view retains the hold and question, but `next_required` says `complete source checks, qualification review, and explicit human evidence decisions for pending decisions`, despite both existing human source replies and source checks being current.

**Cause:** The held disposition creates an open owner correction, so `source_passed` becomes false. Status handles that as generic pending source work at 1226–1227 before the explicit conflict-held ending at 1237.

**Smallest repair:** Distinguish a current, freshly reviewed terminal hold from absent work in status/closure. Report its unresolved question and owner, preserve the hold, and leave a clear resume path. Do not imply the conflict is resolved or invent patch acceptance. The current behavior is conservative rather than false approval, so this is a narrower closeout gap than V01/V02.

## Tests, artifacts and limits

Run from the isolated copy:

```sh
python3 -m unittest discover -s tests -v
python3 adapted_original_counterexamples.py
python3 independent_probes.py
```

- Repository suite: **33/33 passed** in 3.729 seconds, including the 19-invocation integrated path, actual CLI applicant inputs, recovery injection and three-call panel transition.
- Adapted original counterexamples: **9 probes**, saved in `adapted-original-results.json`. Setup/output envelopes were updated to the supported contract; the original missing disposition, unbound supplied fact, reopened scope, disconnected path, rejected-panel cost and conditional-prefix failures were not weakened.
- Independent focused probes: **8 probes**, saved in `independent-probe-results.json`; no unexpected exceptions. They confirm the six issues above, with two packet and two rendering variants. Code is `independent_probes.py`.
- Generated run evidence, packets and views: `probe-artifacts/<probe-name>/`. A separate accepted full path and its inspected source/tracker views are under `probe-artifacts/review-view-accepted/`.
- `python3 -m py_compile scripts/run_tools.py`, schema/config/fixture JSON parsing and `git diff --check` passed. The original 53-file freeze has zero mismatches.

The accepted synthetic tracker view shows before/after/reason, exact owner Action/Why Review, the retained historical equipment grant, and the unchanged second result with no inferred acceptance. The source view uses a readable need and explicit evidence question. Thus the core workflow and history-preservation remain recognizable. The board source and status page still say repairs/verification are in progress, which is accurate; I did not inspect the live board or claim its visual state changed.

These are synthetic mechanics. They do not prove actual model dispatch, OpenCode permission enforcement, public source truth, human intent or authorship, real review burden, funding utility or an advantage over a same-budget single agent. No outreach, live tracker write, real human completion or Manager approval occurred. After the bounded defects are repaired and the affected probes pass, the next justified claim can be readiness for a supervised live pilot with those stated limits.
