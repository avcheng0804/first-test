# Revision 2 review evidence

Date: 5 December 2026. This is a custom local Codex review, not a live funding run or a claim of model diversity.

- `task.md`: neutral task given to all six whole-task design members.
- `council/1` through `council/6`: complete independent reports.
- `design-synthesis.md`: different fresh design synthesis. The host changed the suggested runtime count to the user-requested six members and four adversaries.
- `adversarial-task.md`: shared neutral implementation review task.
- `adversarial/1` through `adversarial/4`: complete independent reports and original counterexample scripts/results. Scripts retain their original temporary workspace paths; the final regression suite is the portable verification entry point.
- `host-integration-observations.md`: separately labeled host findings, not extra independent seats.
- `frozen-sha256.json`: 51 reviewed file hashes, unchanged during all four independent reviews.
- `frozen-implementation.patch.gz`: exact reviewed implementation patch against original remote main `3696a134238df2e26a589e20b12763a472263cbf`. In a separate checkout at that commit, decompress it and apply with `git apply` to reproduce the artifact the reports assessed. This is an intentionally superseded pre-repair snapshot; use current root files for work.
- `adversarial-synthesis.md`: different fresh final synthesis; accepted findings remain open until verified repairs.
- `repair-round-1/`: the first repaired 53-file snapshot, fresh verification, counterexamples and 33-test log. The verifier found six further bounded defects; this is a retained pre-fix verdict.
- `repair-round-2/`: final independent verification, the eight preserved probe reruns and three added positive scenarios. All 54 reviewed file hashes matched; subsequent status-only edits have their pre-update texts retained here.
- `root-tests-final.txt`: root rerun of all 41 synthetic tests.
- `opencode-config-check.json`: actual configuration resolution for the revised 12 cards and project skills; no live permission-enforcement claim.
- `manifest.json`: actual report identities, hashes, phase status and later verification references.

The current disposition and readiness record is `../../revision-v2-review.md`. A completed review is not a passing verdict. The retained rejected verdicts show what changed; the round-two verification records the tested closure and remaining live-evaluation limits.
