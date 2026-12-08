# Milestone 4 results

Test date: 8 December 2026. Graded baseline: `3696a13`. Implementation starting point: `f134bbd`. The current original workflow was tested, with historical coursework preserved.

**Normal and withdrawn-call runs completed through checked tracker proposals and scripted fixture acceptance. All 80 automated tests pass.** The OpenCode live run remains blocked by its provider's service/usage errors. That limit is recorded in the Revision Log, not counted as a successful run.

## What actually ran

| Check | Execution | Observed result |
| --- | --- | --- |
| Normal case | 12 actual fresh Codex role invocations, including 3 rejected attempts | One current Lantern call and one Reedbank relationship decision. One Add for the distinct current call and one Update to the existing Reedbank row. Both passed independent reconciliation and scripted fixture acceptance. |
| Withdrawn-call case | 10 actual fresh Codex role invocations, including 1 rejected attempt | Lantern's call was excluded only within its withdrawn scope, despite the future printed deadline. Reedbank remained a relationship decision. One scoped Add and one Update passed reconciliation and fixture acceptance. No current opportunity was claimed. |
| Alias check | One actual fresh Tracker Reviewer; upstream events seeded by a deterministic fixture | Supported bilingual identity became an Update; a similar-name pair without identity evidence was held. This was a focused role test, not another full model run. |
| Intake review | Independent reviewer inspected original inputs/exports, then rechecked revised files | Found a lost approval condition. Revised public briefs preserve proposed work, unagreed delivery and approval requirements. No relationship leakage found. |
| Regression suite | Python unittest, 80 tests | All passed. Covers existing workflow safeguards plus fixture format, one-change cases, source boundaries, stale packets and literal source constraints. |
| OpenCode | `/run` attempted on the Balearic brief in 1.19.6; configuration also inspected | Provider returned Service Unavailable, then Free usage limit reached. No model output or role dispatch completed. `/run` and `/run-test` load; configuration is not proof of live permission enforcement. |
| Other two tricky cases | Input/format and preparation checks | Both initialize as fixture runs and differ from normal in one file. No fresh full model run is claimed for them. |

The 22 full-run role attempts used fresh Codex sessions in ChatGPT Work Mode. The host recorded each returned agent identifier and bound its receipt to the prepared packet. The tool did not expose a specific underlying model version. There were zero web queries or live website fetches. The reported 18 normal and 14 withdrawn-case source inspections count fictional page bodies inspected across roles, including rejected work; they are not internet requests. No token-cost or timing advantage is claimed.

## Quality standards

| Standard | Normal result | Withdrawn-call result |
| --- | --- | --- |
| Trace each prospect to the need, funded activity and support type | Pass: current offered support stays distinct from historical awards; restricted support is not called flexible. | Pass: old awards retain their purpose; the withdrawn offer is not treated as an award. |
| Keep evidence, routes, dates and eligibility faithful | Pass after reruns: missing form target and registration remain unknown. | Pass after rerun: closure overrides the retained deadline; exclusion stays limited to this call. |
| Avoid duplicate records and identify changes | Pass: two old Reedbank awards support one decision. Distinct Lantern call Add preserves MOCK-101; Reedbank Update names MOCK-102 and old/new values. | Pass: scoped excluded-call Add preserves the historical equipment row. Independent reviewer found no duplicate scope. |
| Give each decision a supported next action | Pass: confirm internal readiness for Lantern; recheck the possible Reedbank introduction. | Pass: do not pursue the withdrawn call; recheck the Reedbank introduction internally. No successor is predicted. |
| Do not invent relationships or permission | Pass: planned introduction stays uncompleted; no invitation, Manager approval or outreach claimed. | Pass: same relationship limits hold. |

Both final states account for all selected decisions, with no missing dispositions. No existing historical tracker field was overwritten. The tracker files in test-data were not edited by the runs. All source/acceptance events use `mode: fixture` and the fictional script attribution; none represents the user's approval. No Manager event or live tracker write occurred.

## Failures and fixes

The preserved rejected attempts are part of the evidence. The normal run first failed on a prose route status, then an expanded source locator, then a mismatch between fixture source routing and the Qualification Reviewer's zero-retrieval policy. The withdrawn run failed on a paraphrased exclusion-scope field. The contract, role instructions and fixture routing were fixed; fresh workers reran the affected stages. The host did not rewrite the rejected outputs into passes.

The public-brief correction changed the need revision, so both cases received fresh coverage review before continuing. Source and tracker gates still used the current content fingerprints. See the eight rows at the bottom of [run-note.md](../run-note.md#revision-log).

## Evidence and reproduction

- [Input inventory and commands](../test-data/README.md)
- [Plan](plan.md) and [instructor feedback map](feedback.md)
- [Normal readable source view](runs/normal/views/source-review.md) and [tracker view](runs/normal/views/tracker-review.md)
- [Withdrawn-call source view](runs/closed-offer/views/source-review.md) and [tracker view](runs/closed-offer/views/tracker-review.md)
- [Run counts and final validation](run-summary.json), [automated test output](checks.txt), [OpenCode attempt](opencode-check.json), [alias check](alias-test/README.md), and [intake review](intake-review.md)
- `runs/*/invocations/` contains the actual prepared packets, raw outputs and host receipts, including rejected attempts. `evidence-index.json` records file sizes and SHA-256 values.

Run `python3 -m unittest discover -s tests -v` for deterministic checks. Use `/run-test normal` or `/run-test closed-offer` in a working model host for fresh model runs; use unique run names. The Python helpers prepare and validate files but do not call models. Outputs may vary across fresh models and require the same checks.

## Limits

These runs establish behavior on a small fictional corpus, not real-world funding quality or comprehensive discovery. Worker separation in Codex was instruction-based. Two earlier workers disclosed preliminary path/filename checks outside the narrow read procedure; neither reported unauthorized file contents. Their disclosures remain in raw outputs. Later dispatches named exact permitted paths and allowed bounded recovery from truncated reads. No OS isolation or OpenCode enforcement claim is made.

The live Balearic OpenCode comparison needs an available model connection before it can be completed. No real source decisions, real final tracker acceptance, live records, outreach or applications were supplied by these tests. The original Milestone 3 pending decisions remain pending.
