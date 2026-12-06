# Independent review protocol

This project keeps routine fresh stage checks and a distinct whole-task council. The coordinator dispatches both from `/run`; the Researcher does not have to invoke a separate skill.

## Routine run checks

Use a new context for Coverage Reviewer, Source Checker, Qualification Reviewer and Reconciliation Reviewer. Give each the actual allowed artifacts and sources for that stage. They do not inherit another reviewer's verdict as an answer key. Source Checker independently opens decisive evidence. Qualification Reviewer tests the full recommendation. Reconciliation Reviewer checks actual before/after changes.

Each material finding records its affected record/version, claim or behavior, evidence, consequence, owner, proposed repair and disposition. The owner corrects the work; a checker inspects the changed artifact or repeats the failing check. A remaining material issue holds the affected decision. Keep dissent where the evidence does not settle it. Do not create objections just to satisfy a role.

## When the full council runs

Trigger on an explicit request, a material policy/schema change that changes decisions, or a consequential unresolved choice after one correction. Examples include a broad exclusion removing the useful set, competing interpretations of access, or an unfamiliar funding mechanism requiring a new decision rule. A new location alone is not a trigger. A clearly evidenced relationship route alone is not a trigger.

Record the reason, frozen input scope, current budget and expected decision. Six members address the SAME whole task independently. They do not divide it into eligibility, geography and contacts. Analytical questions may differ, but every member must propose and justify a complete answer, alternative, uncertainty and failure test.

## Exact order

1. Freeze the need, relevant case set, evidence, constraints, original question and success criteria. Use a neutral packet. Retain source provenance and limits. Do not send private material to an unauthorized worker. Do not give expected fixture answers to workers.
2. Dispatch six fresh independent members. Keep their reports separate and hide peer outputs. Archive every substantive report and the actual execution identity. A missing/failed member stays visible; do not invent it or replace it with the host's response.
3. After all six reach a terminal state, invoke a fresh synthesizer. It reads the complete reports and underlying evidence. It selects by evidence and goal, not votes. Preserve meaningful disagreement and the strongest alternative. Incomplete membership means qualified synthesis, not a completed panel.
4. Prepare the actual resulting proposal or changed artifact. Dispatch four NEW adversarial reviewers. Each examines the whole proposal against the need, sources, constraints and failure cases. Do not use the original author, council members or synthesizer as adversarial seats. Do not replace artifact access with a host summary.
5. Invoke a different fresh final synthesizer after all four reports finish. It separates material defects, unsupported concerns, preferences and unresolved questions. State why a finding is accepted, rejected or held. Repetition is not corroboration.
6. Apply authorized repairs through the responsible owner. Verify accepted fixes in the actual final artifact, with a fresh checker or repeatable check as appropriate. Do not announce closure while a material finding remains. Preserve raw reports and both syntheses; record the host's dispositions separately.
7. Validate the completion receipt against the frozen inputs, required seats, distinct actual invocation identities, full reports, ordering and unresolved findings. Any changed material input needs affected review again. A valid receipt checks declared provenance and mechanics; it is not independent proof of model identity, source truth or human action.

Default: 6 council members + fresh synthesis + 4 adversarial members + different fresh synthesis = 12 invocations. The coordinator and author do not count. All may use the available host model; do not claim provider/model diversity. Use native fresh agents and the host's available permissions. Do not install another provider, purchase access or contact anyone as part of review.

The [pilot config](../config/pilot-v2.json) holds the shared research and invocation budgets. A full council does not multiply every source-open allowance by the member count. If needed, use one bounded shared evidence repair task, owner correction and fresh verification within the declared allowance. If capability or budget cannot support the commissioned panel, leave the blocker visible. Do not simulate independence or silently reduce membership.

## Host dispatch and records

Use the exact completion receipt and gate contract in [run-contract-v2.md](../spec/run-contract-v2.md). The host uses the `council-member`, `council-synthesizer`, `adversarial-reviewer` and `review-synthesizer` cards. Each reads `work/active/<role>/packet.json` and writes `output.json`. Invoke same-role members sequentially in fresh contexts: archive each complete `response_markdown` verbatim and clear the slot before preparing the next. The packet must carry actual authorized artifact contents and the full question. A native host with separately isolated per-seat slots may dispatch members concurrently. Fixed-slot reuse must not overlap. No member reads another member's output before synthesis. When the available runtime cannot constrain these boundaries, report procedural isolation and the actual limitation.

Record partial and rejected attempts through the contract as well as successful completion. Remaining effort must be checked before dispatch. A material correction keeps the original reports and uses the documented bounded repair transition, with its revised artifact and actual verification bound separately. It must not relabel old reports as reviews of new content.

A local helper never supplies model replies or a human decision. The coordinator records observable execution IDs, source accesses and human messages. Host-reported IDs and an `actor` label do not cryptographically establish independence or authorship. Fixture receipts must stay labeled as fixtures.

## This revision's actual design review

The development process used six independent whole-task design reports and a fresh synthesis. The raw reports and manifest are under [reviews/2026-12-05](reviews/2026-12-05/manifest.json). The implementation then receives four fresh whole-task adversarial reviews and a different fresh synthesis. Actual coverage, findings, repairs and remaining limits are recorded in [revision-v2-review.md](revision-v2-review.md).

The approach adapts the public [Council and Adversarial Review guidance](https://claudeblattman.com/starter-kit/occasional/) and its [source](https://github.com/chrisblattman/claudeblattman/tree/main/plugins/starter-kit-claude/skills). It does not claim to install that package, use its helper, reproduce its provider routing or certify model diversity. Independent reports, separate challenge, fresh synthesis and verified fixes are the principles applied here.
