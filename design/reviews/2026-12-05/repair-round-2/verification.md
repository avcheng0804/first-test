# Repair verification, round two

**Verdict: ready for a bounded supervised live pilot, with the stated execution and evidence limits.** V01–V06 are closed for the reviewed contracts and tested paths. The eight preserved failure probes now show the required behavior, the affected positive loops complete, and all 41 repository tests pass. I found no remaining material defect in this targeted re-verification. This updates the round-one verdict; it is not a production-readiness claim.

I used a new isolated copy at `/workspace/scratch/54f3b0c98406/verify-repair-round2-RXzxLc`. I inspected the actual helper changes, new regressions, contract changes, prepared packets, raw audit records and generated source/tracker views. I did not edit the original repository, board or GitHub. All **54 files** in `/workspace/scratch/54f3b0c98406/repair-round-2-frozen-sha256.json` still match. The review stayed within V01–V06 and their affected return paths.

## V01–V06 closure evidence

| Issue | Result | Independent evidence |
| --- | --- | --- |
| **V01: reconciliation repair blocked** | **Closed** | The exact aggregate `RECON_FIX_TOKEN` probe now prepares Tracker Reviewer with the correction and the actual prior proposal/disposition set. The author changes the matching record, the fresh Reconciliation Reviewer verifies the correction, and tracker acceptance succeeds. The raw event log contains only the original two source approvals, so no needless source reapproval was used. The correction ends `verified`. Code now separates clerical reconciliation objections from source gates, retains aggregate requests, and verifies them against the new result. |
| **V02: material severity downgrade** | **Closed** | The same downgrade ingest now fails with `Issued material finding cannot be downgraded`. Both affected decisions remain blocked; the correction preserves both target versions. My additional positive check rejects a fresh Qualification verification that selects only one of the two affected decisions, then accepts the complete fresh verification and renewed human decisions. The repository test also rejects a finding update that drops a target. |
| **V03: hidden fresh failures and terms** | **Closed** | The exact failed-open probe now renders `Independent retrieval: failed`, its observation, current claim review/date and supported limits, while labeling the earlier success as `Owner evidence record`. The canonical terms and application-date tokens appear in the main source view. I inspected these generated views. The new suite also covers checker limits and historical award amount/project dates. |
| **V04: unselected envelope leakage** | **Closed for the accepted packet cases** | Both original canaries are absent from the d-offer-only tracker packet. The unrelated finding remains in `reviews.jsonl`; the exact complete compound reply remains in `human-decisions.jsonl`. The selected approval packet contains only `Pass d-offer.` with an audit reference. Relevant aggregate corrections still reach the author, as shown by V01. The projection now applies to finding/correction/prior-result envelopes as well as canonical case records. |
| **V05: panel repair lacked issue text** | **Closed** | The original packet probe now exposes the material issue text. In a separate full three-call exercise, **all three** packets contained all 12 immutable original report bodies, the exact independent issue text and affected decision scope. The owner changed the rationale; the final fresh checker received the revised scope plus the unchanged originals. Completion retained 12 panel calls, consumed exactly three repair calls, left zero repair allowance and preserved the report snapshots byte for byte. Fresh Qualification and both human source gates then resumed. |
| **V06: held ending obscured** | **Closed for the accepted ending/resume cases** | The original mixed hold/unchanged probe reaches an explicit reviewed held ending with the unresolved question and named owner. My additional loop confirms that another pending human decision prevents this ending, then that a missing disposition prevents it. Once the other disposition receives fresh review, the hold ending is available. Resuming its owner, renewing affected Qualification/human review and reconciling again produces an accepted proposal and no remaining reviewed hold. No acceptance is invented for the earlier hold. |

The main changed code is in `scripts/run_tools.py`: `project_tracker_envelopes` at line 396, correction binding/verification at 441 and 478, finding lifecycle checks at 608, stage-aware findings at 636, panel report projection at 814, held-ending status at 1279–1330, and rendering at 1364 onward. The new contract describes these same behaviors. The `/run` clarification about preserving a needed tracker fact as safe attributed context keeps Funding Reviewer evidence tied to original provenance without adding the general tracker to its input.

The preserved V02 probe originally expected the old defective ingest to succeed. I retained that original script as `independent_probes_original.py`. The rerun script changes only its handling of the now-expected `Blocked` result and checks that both targets remain blocked. The failure input and all other seven probes are unchanged.

## Overall F01–F12 disposition

These dispositions combine the full round-one review with this targeted verification and the complete current suite.

| Finding | Current disposition |
| --- | --- |
| F01 supplied-original provenance/checkability | Closed mechanically; original/extraction dependencies and authorized projections remain covered. |
| F02 correction delivery | Closed for the documented owner loops, including aggregate clerical reconciliation repair. |
| F03 complete dispositions and honest endings | Closed mechanically, including subset preservation, no-change, bounded empty result and reviewed held ending/resume. |
| F04 retirement and commit recovery | Closed for tested retirement/merge/split and injected recovery paths; not a proof against every filesystem failure. |
| F05 material finding consistency | Closed for tested lifecycle and multi-target correction/verification paths. |
| F06 search/whole-result scope | Closed mechanically; changed scope renews whole-result review while unchanged source facts remain valid. |
| F07 applicant invitation inputs | Closed mechanically through the supported CLI and applicant/scope guards. |
| F08 relationship continuity | Closed mechanically for direct/two-edge topology, claim type, status and date/unknown guards. |
| F09 readable material review | Closed for the required outcomes, claim closures, supplied originals, independent observations, opportunity terms/dates and funding history. |
| F10 effort and bounded panel repair | Closed mechanically for recorded attempt accounting, remaining allowances and the complete three-call repair handoff. |
| F11 selected tracker packets | Closed for the accepted canonical and envelope leakage cases, with raw audit history retained. |
| F12 raw ordinary replies and explicit mapping | Closed for the strict shortcut and documented host-mapping contract; human intent remains a host provenance limit. |

## Results and preserved artifacts

From the isolated copy:

```sh
python3 -m unittest discover -s tests -v
python3 independent_probes.py
python3 round2_positive_checks.py
```

- **41/41 repository tests passed** in 4.648 seconds. Full output: `round2-suite.log`.
- **Eight preserved probes** show fixed behavior. Results: `independent-probe-results.json`; synthetic states/packets/views: `probe-artifacts/`.
- **Three additional independent positive scenarios passed**: all-target verification, complete three-call panel repair, and held-ending/pending/missing/resume. Results: `round2-positive-results.json`; full run evidence: `positive-artifacts/`.
- Compilation, schema/config/fixture JSON parsing and `git diff --check` passed. The 54-file original freeze has zero mismatches.

I inspected the resumed tracker view: it shows plain acceptance wording, exact owner Action/Why Review, before/after/reason, preserved historical equipment funding and the unchanged second result. The source view distinguishes current independent failure from owner retrieval history and shows the canonical offer terms. Hashes remain outside the main human review text.

These are synthetic mechanics using the actual helper. They do not prove model dispatch, OpenCode tool enforcement, public source truth, real relationship strength, human intent/authorship, review burden, funding utility or superiority to a same-budget alternative. The three panel repair ingests are distinct fixture invocations, not live model calls. No outreach, live tracker change, actual human completion or Manager approval occurred. The appropriate next step is the already proposed supervised pilot with a real need, fresh workers, safe supplied context, a dated mock tracker and genuine human stopping points, followed by the separate comparison and second-need evaluation.
