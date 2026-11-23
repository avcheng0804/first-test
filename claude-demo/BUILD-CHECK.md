# Demo build check

Checked 23 November 2026.

| Check | Result |
| --- | --- |
| Three Claude agent definitions and /prospect-demo command | Present. Static preflight checks role names, required files and the tool lists. |
| Source-review and output helper | 19 unit tests pass. Includes stale or missing reviews, missing user reply, duplicate IDs, action preservation, invalid tracker IDs, replay blocking, duplicate updates, path traversal, no overwrite and a concise packet with full source detail retained. |
| Recorded public research preview | Generated and inspected from the corrected Appalachian sample. Clearly labeled replay. No user approval or tracker acceptance created. |
| Relationship-context behavior | A fresh Codex worker applied the Funding Reviewer instructions to a fictional current-grant/closed-public-route case using supplied excerpts. It retained both facts, kept two historical grants separate, marked the new grant's terms unknown and proposed an internal check. This is one controlled reasoning check, not a Claude runtime test or a guarantee. |
| Claude CLI | Installed locally in the build environment and verified version 2.1.330. An attempted print-mode start detected project settings but could not run a model because this environment is not signed in. It also required interactive workspace trust before honoring allow rules. No trust setting was silently changed. |
| Full signed-in Claude rehearsal | Still required on the user's installation. Agent loading, live web tools, actual runtime permissions, command discovery and full model execution have not been verified here. |
| Live systems | No funder contacted, application submitted, live tracker edited or current private grant details committed. |

## Rehearsal exit conditions

- Launch from claude-demo/ and accept the ordinary workspace trust prompt after reviewing this repository.
- /prospect-demo appears and starts the selected brief.
- All three named roles load with their specified tools. Discovery receives no internal context.
- The live run produces a readable decision brief with sources and current context.
- It pauses before tracker reconciliation until the user gives a source decision.
- Changing the qualified file invalidates the old source pass.
- Proposed tracker fields preserve the research judgments and await final acceptance.
- Replay is clearly distinguished from live research and cannot generate tracker proposals.

Once this rehearsal passes, the demo can be shown to Charlie. Measuring whether it outperforms a normal Claude session belongs to the later system evaluation.
