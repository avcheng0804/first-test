# Funding prospect research

This project researches one funding need and asks which funders deserve attention, why, and what to do next. It retains the original Prospect Finder, Funding Reviewer and Tracker Reviewer, with separate human source review and tracker acceptance.

Revision 2 adds broader public discovery, current official calls, scoped relationship evidence, independent checks and tracker field changes that preserve funding history. It groups results as current opportunities, relationship development, targeted research, radar, holds or scoped exclusions.

## Start here

- [What changed and why](design/revision-v2.md)
- [Current build and test status](design/revision-v2-status.md)
- [Original and revised board](design/board-v2.md)
- [Independent council and adversarial review](design/review-protocol-v2.md)
- [Data and command contracts](spec/run-contract-v2.md)
- [Gather project and relationship context](spec/context-intake-v2.md)

## Milestone 4

Start with [fictional test inputs](test-data/README.md), [the plan](milestone-4/plan.md), [feedback response](milestone-4/feedback.md), and [observed test results](milestone-4/results.md). `/run-test normal` runs the same roles against local fictional website responses. The [Revision Log](run-note.md#revision-log) records changes and rerun results. Scripted fixture replies do not count as real human approvals.

## Use the original project in OpenCode

OpenCode needs an available model connection, local Python 3 and Git. The intake helper uses Git to check that its private output paths are ignored. The current checks use Python 3.12.16 and OpenCode 1.19.6. Start OpenCode **from this repository folder**. In its chat, enter:

```text
/run research the brief in sources/use-case.md using the labeled mock notes and tracker
```

That existing brief is the Balearic coursework example. For another need, give the coordinator a different public-safe brief with the work, users, place, support sought, timing and known applicant facts. The project is not limited to the Mediterranean. Do not put real private relationship material into this repository.

The coordinator first gathers the selected need's project and partnership context from authorized connected sources or supplied records, then prepares the run and invokes separate agents. It does not ask you to remember facts that are available in those records. Public discovery receives a separately reviewed brief; relationship history joins at qualification. You do not launch each agent or skill. The command is a host instruction, not a standalone background service or connector client. See the status page for what has actually been exercised in OpenCode.

The first stop asks whether the claims match the linked evidence, including the unknowns. The second asks whether to accept the proposed tracker changes. You can reply with funder names and ordinary words. Omitted or unclear decisions remain pending. Your exact words are kept separately from the host's per-funder interpretation; a conditional statement cannot pass just because it starts with an approval word. Neither stop approves contact with a funder, and no live tracker is edited.

Every source-passed decision receives an explicit tracker proposal, unchanged result or hold. A checked empty search can end without invented prospects. Corrections, consolidation and interrupted saves have supported resume paths.

The helper CLI prepares, checks and renders files. It **does not call a model**. Technical IDs and fingerprints stay in audit records; the review views show funder names, evidence, next actions and before/after changes.

## Original run preserved

The [Milestone 2 design](design/milestone-2-final.md), historical `sources/`, `drafts/`, `outputs/`, [events](run-events.md) and [build check](build-check.md) are unchanged. The historical [run note](run-note.md) text is preserved, with the Milestone 4 Revision Log appended. Four source-passed records produced three Adds and one Update; final tracker acceptance remains pending. The consolidated Biodiversidad record awaits a fresh source check. These are historical statuses, not results of revision 2.

That original run used fresh Codex agents in ChatGPT Work Mode. OpenCode 1.19.6 loaded its configuration; it did not perform that model run or enforce the Codex workers' access. New configuration and helper tests do not turn it into a completed live evaluation.

The separate Claude demo is unchanged. Adaptation to Claude comes later. `hello.md` remains the original setup file.
