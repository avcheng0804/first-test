# Response to Milestone 3 feedback

The comments were read in Canvas on 8 December 2026. The instructor confirmed that he graded version **3696a13**.

| Feedback | Change or reason left open | Check |
| --- | --- | --- |
| Keep undecided rows on hold, and make each approval apply only to the version reviewed. | These rules remain in `AGENTS.md`, `.opencode/commands/run.md` and `scripts/run_tools.py`. | The automated tests passed for changed records, unclear replies and separation of test approvals from real ones. |
| Use one funder row unless a distinct current program needs a different decision. | Rule 4 in `AGENTS.md` and rule 2 in `.opencode/skills/check-funding-and-access/SKILL.md` group past awards under the funder. | Both runs kept Reedbank's two old awards under one decision. Neither assumed a new call would open. |
| Run the Balearic example in OpenCode and compare its stops and proposals. | Attempted in OpenCode 1.19.6, but the provider returned service and usage-limit errors before any model output. | Still open. [The saved attempt](opencode-check.json) records the failure. The Codex tests do not prove OpenCode's permissions work. |
| Decide whether the extra source check belongs in the workflow and give it its own role. | Kept it. `.opencode/agents/source-checker.md` defines its access; stage 4 in `.opencode/commands/run.md` places it before human source review. | Separate Source Checkers read the original fictional pages and notes in both runs. |
| Make the translated-name match repeatable. | `.opencode/skills/reconcile-tracker-rows/SKILL.md` now requires evidence that both names refer to the same organization. | A [focused test](alias-test/README.md) updated the supported match and held a pair that only had similar names. |

The [Revision Log](../run-note.md#revision-log) gives the reasons for each change. The [results](results.md) separate completed tests from the remaining OpenCode check.
