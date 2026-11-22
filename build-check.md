# Build check

Date: 21 November 2026 (America/Chicago).

| Step | Check | Result |
| --- | --- | --- |
| 1 | Use the existing private repository | `first-test` is private. The existing setup file is preserved. |
| 2 | Bring in design and starting sources | All seven design parts and the four Part 6 starting files are present. Private names and contacts are removed; public evidence remains verifiable. Mock provenance is explicit. A fresh reviewer checked this step; the remaining environment name was generalized afterward. |
| 3a | Handbook | People, three agents, three skills, folders, quality rules, and human decisions match the design. |
| 3b | Agents | Three subagents have default-deny permissions, named input/output paths, no shell commands, and no outreach. Discovery cannot read the tracker or prepared evidence. Funding Reviewer cannot read the tracker. Tracker Reviewer cannot use the web. |
| 3c | Skills | Numbered rules match Part 3 word for word. Comparison ignored blank paragraph separators only. |
| 3d | Command | `/run` names all three agents, waits for handoffs, and stops for both human reviews. A fresh reviewer checked the complete Step 3 build. |

## OpenCode configuration check

OpenCode 1.19.6 was installed in a temporary tools folder outside the project. The following completed successfully from the project folder:

```text
opencode --version
opencode --pure debug agent prospect-finder
opencode --pure debug agent funding-reviewer
opencode --pure debug agent tracker-reviewer
opencode --pure debug skill
opencode --pure debug config
```

All three agents resolved as subagents. All three project skills were discovered. The command catalog contained `run`. The resolved permission rules were checked for allowed inputs and denied tracker, design, shell, source edits, private connector, and web access where applicable. YAML parsing and skill text comparisons passed.

These checks validate configuration loading and rule contents. They do not prove that a model completed `/run`, that a live tool denial fired, or that a human approved a row. The actual first-run record is in `run-note.md`.

Compatibility reference: https://opencode.ai/docs/migrate-v1/ . Supported V1 agent, command, and skill files remain supported; this project does not mix V1 and V2 agent fields.
