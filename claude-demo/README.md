# Funding research demo for Charlie

Run one funding need through the three roles on the coursework map. See the sources and proposed actions, make a source-review decision, then inspect proposed tracker changes.

The default example is Appalachian mining maps and impact summaries for public use. The input is exploratory: budget, timing and the applicant arrangement remain open. This demo does not promise new funders or ready-to-submit applications.

## Open it in Claude Code

Use a new folder so the original coursework copy stays separate:

```bash
git clone --branch claude-demo https://github.com/avcheng0804/first-test.git skytruth-prospect-demo
cd skytruth-prospect-demo/claude-demo
bash start-demo.sh
```

The private repository requires your GitHub access. The launcher checks Python 3.9+, Claude Code and sign-in, then starts Claude with no MCP connections. It does not install anything or open a browser login. If Claude is not installed, follow the [official quickstart](https://code.claude.com/docs/en/quickstart). If your organization manages Claude, use its approved sign-in and model settings.

In Claude Code, add any current relationship context as an ordinary message before the command:

> Save the following as local relationship context for the Funding Reviewer after discovery. Keep it out of the Prospect Finder's input: [your current facts, their date and any limits].

Then run:

```text
/prospect-demo live
```

Allow the displayed local input/output operations and public web research. Do not use `--dangerously-skip-permissions`. If a custom agent or command is missing, make sure Claude started in this folder and start a fresh session after downloading changes.

## What happens

1. The coordinator states the brief and creates a new run folder.
2. Prospect Finder searches public evidence without the tracker or relationship notes.
3. Funding Reviewer checks the candidates, current terms and relationship context.
4. The coordinator checks decisive sources and produces a short review packet.
5. You choose which records pass source review, need correction or remain held.
6. Tracker Reviewer proposes changes against the mock tracker. A helper copies the research fields unchanged into the CSV.
7. You decide whether to accept those proposals. Nothing edits a live tracker or contacts a funder.

The role tools are restricted: Finder and Funding Reviewer have web tools only; Tracker Reviewer has Read only and receives its permitted inputs as text. The coordinator has local file tools and the checked helper. These are demo controls, not a tested security boundary for an arbitrary sensitive workspace.

## Files to show

Each run is stored in its own `runs/<run-id>/` folder.

| File | What Charlie sees |
| --- | --- |
| `brief.md` | The work we want funded and the missing facts |
| `decision-brief.md` | Short findings, funding context, blockers and proposed next moves |
| `source-review.md` | Evidence links and the review checkpoint |
| `proposed-rows.csv` | Proposed Add/Update rows after your source pass |
| `holds.md` | Conflicts or rows that should not advance |

The underlying JSON files preserve the handoffs and exact review version. `runs/` and `private/` are excluded from Git. Local files are still available to your Claude session and subject to your organization's Claude settings.

An Add means missing from the mock tracker, not new to SkyTruth. Source approval, final acceptance and permission to approach a funder are separate decisions.

## Rehearse before the meeting

Run once on your signed-in Claude installation. Check that all three named agents load, public research works, the packet is readable, the run stops for your source decision and the proposed CSV preserves the actions. Check at least one decisive source yourself. Note rough elapsed time rather than promising a fixed demo duration in advance.

If web access or the live run fails during the meeting:

```text
/prospect-demo replay
```

This opens a clearly labeled public research snapshot from 23 November 2026. It shows the output format and stops. It does not perform new research, fabricate your approval or pretend Claude generated the earlier snapshot. Current private relationship context is absent from that recorded example.

## Use the Figma map

The [existing map](https://www.figma.com/board/HMRnk59AaP564zFWP57rn2?node-id=2080-950) still explains the three roles and human decisions. It labels the original Balearic case, while this demo uses the same path for Appalachia. See [BOARD-NOTES.md](BOARD-NOTES.md) for the small changes needed before presenting it as the current demo map.

## Local checks

```bash
python3 scripts/demo.py check
python3 -m unittest discover -s tests -v
```

See [BUILD-CHECK.md](BUILD-CHECK.md) for what was tested here and what still requires your Claude rehearsal. A successful demo does not yet establish that this method saves time or improves fundraising results.
