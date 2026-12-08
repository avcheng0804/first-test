# Milestone 4 results

Tested on 8 December 2026. **The normal and withdrawn-call cases passed their final checks. All 80 automated tests also passed.** The live OpenCode run failed before model output because of provider errors.

## The two runs

Both used separate Codex agents in ChatGPT Work Mode. All inputs were made up, including the local HTML pages and scripted approval replies. Those replies were marked `fixture`, meaning test data. They were not my source or tracker decisions.

| Case | Agent attempts | Rejected attempts | Final result |
| --- | --- | --- | --- |
| Normal | 12 | 3 | Lantern's open call led to an internal readiness check. Reedbank's past awards and possible introduction led to a relationship check. |
| Withdrawn call | 10 | 1 | Lantern's call was excluded because it had been withdrawn, despite its future printed deadline. Reedbank's relationship check remained. |

Each run produced one Add and one Update. Both proposals passed separate reconciliation review before the scripted acceptance. The Add kept the new Lantern call separate from its old equipment grant. The Update preserved Reedbank's historical fields. Every selected decision had a recorded result.

## Check against the quality standards

| Standard | Normal case | Withdrawn-call case |
| --- | --- | --- |
| Show why the prospect fits and what support was verified. | Passed. The current offer stayed separate from past awards. Restricted funding was not called flexible. | Passed. Old awards stayed historical; the withdrawn call was not treated as an award. |
| Keep sources, access, dates and eligibility accurate. | Passed after fixes. Registration was still unverified, and the missing application-form link stayed unknown. | Passed after a fix. Withdrawal overrode the printed deadline and applied only to that call. |
| Avoid duplicates and identify what changed. | Passed. Reedbank's two old awards supported one decision. The Update named the existing row and its changes. | Passed. Review confirmed that the withdrawn call and historical equipment grant were different records. |
| Give each result a supported next step. | Passed. Check readiness for Lantern and whether the Reedbank introduction idea has progressed. | Passed. Do not pursue the withdrawn call; check the possible Reedbank introduction internally. |
| Keep relationship claims within the notes. | Passed. An introduction idea did not become a completed introduction or invitation. | Passed. The same limits held. |

## What needed fixing

The normal run failed first on a route status written in prose, then on a changed source reference, then on source access given to a reviewer whose rules allowed no new retrieval. The withdrawn-call run failed because the model reworded a field that had to match its source claim exactly. The instructions and handoffs were fixed, and new agents reran those stages. The rejected outputs remain in the record.

An independent intake review also caught a lost approval condition: the brief made proposed work sound agreed. The briefs were corrected and rechecked. Both runs then received a new coverage review before proceeding. The [Revision Log](../run-note.md#revision-log) names the files changed for each fix.

## Other checks

- **80 automated tests passed.** They cover input formats, one-change cases, restricted inputs, changed records, approvals, source checks and recovery from failed work.
- **The name-matching test passed.** A separate Tracker Reviewer updated a supported bilingual name match and held an unsupported similar-name pair. Earlier approvals were supplied as test data for this focused test.
- **The other two tricky cases passed input and preparation checks.** They did not receive full model runs.
- **OpenCode remains untested in use.** Version 1.19.6 loaded `/run` and `/run-test`, but the Balearic `/run` attempt returned “Service Unavailable” and “Free usage limit reached.” No agent completed work there, so there is no result to compare with Milestone 3.

The 22 role attempts in the two full runs inspected 18 fictional pages in the normal case and 14 in the withdrawn-call case, counting repeated inspections across agents and rejected attempts. They made no live web requests. The host saved each agent's identifier and exact input. It did not expose the underlying model version.

These are small fictional tests, not evidence of how well the system finds real funding. Codex workers followed access instructions; OpenCode did not enforce their access. Two early workers reported extra path or filename checks, but neither reported reading unauthorized file contents. Those reports remain saved. No real tracker, outreach or Milestone 3 approval changed.

## Files and commands

- [Test inputs and inventory](../test-data/README.md)
- [Plan](plan.md), [feedback response](feedback.md) and [intake review](intake-review.md)
- [Normal source review](runs/normal/views/source-review.md) and [tracker review](runs/normal/views/tracker-review.md)
- [Withdrawn-call source review](runs/closed-offer/views/source-review.md) and [tracker review](runs/closed-offer/views/tracker-review.md)
- [Run counts](run-summary.json), [test output](checks.txt), [OpenCode attempt](opencode-check.json) and [name-matching test](alias-test/README.md)

The detailed source views and `runs/*/invocations/` files are the saved test evidence. They include the original inputs, model outputs, rejected attempts and execution records. [The file index](evidence-index.json) records their sizes and hashes so changes can be detected.

Run `python3 -m unittest discover -s tests -v` for the automated checks. Use `/run-test normal` or `/run-test closed-offer` in a working model host for a new model run. Choose a new run name each time. The Python helpers do not call models, and a new model run may produce different results.
