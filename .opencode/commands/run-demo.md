---
description: Run a fictional case for a live demo and wait for the user's two review decisions.
---

Run the named case in test-data: $ARGUMENTS. Default: normal. This is a new model run for a live demonstration, not a replay of saved outputs.

Read AGENTS.md, run-test.md and run.md. Use the offline intake and research procedure from run-test.md, with these required differences:

1. Prepare a new unique run with `python3 scripts/prepare_test_run.py CASE --run UNIQUE_NAME --fresh-agents --host "ACTUAL_HOST" --interactive`. Use --fresh-agents only if the host can actually invoke separate workers. State the model shown by the host; if its identity is unavailable, say so. Keep fictional-data mode on.
2. Obtain the fresh intake check, then perform the same discovery, context, qualification and independent review stages. Show each stage's saved output as it finishes. Do not borrow a prior run's findings or approvals.
3. Do not read or use `human-replies.json`. When source checks and qualification pass, render the current source-review view. Show the funders, evidence, next actions and unknowns, along with the original local HTML pages from the selected case's `public/` folder. These pages are the fictional sources; do not open their example.org addresses as live evidence. Ask the source-review question from step 5 of run.md. Wait for the user's reply. Do not suggest or prefill approval.
4. Record only the observed reply, with `mode: fixture`, `reply_origin: user`, exact words, actual conversation reference, attribution and the current displayed fingerprint. The data is fictional even though the person is making the decision. The helper rejects missing or scripted reply origins in this mode. It still cannot prove authorship; the coordinator must observe the actual response. Apply the usual rules for incomplete, conditional or changed decisions.
5. Reconcile only decisions the user passed. After independent reconciliation, show the proposed changes and wait again for the user's accept, hold or correction reply. Record it with the same user-origin fields. Do not fill in omitted decisions.
6. At the end, check the output against the five quality standards and state what remains unfinished. A pending user decision or unresolved conflict is a valid stopping point. Nothing is written to a live tracker and no funder is contacted.

If the host or model cannot start, report the actual error and stop. Do not present an earlier output as this demo's result. When resuming, use the same run only for its unfinished stage and verify its current state first.
