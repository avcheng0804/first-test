# Funding prospect research

This system takes one funding need and researches which funders might support it, what the evidence says, and what to do next. It has three main jobs: find prospects, assess them, and propose tracker changes. Separate reviewers check the work. I make the source and tracker decisions.

## Final preparation

- [December 11 checks](final-checks/README.md): the full relationship-conflict run caught the contradiction and stopped acceptance; all 84 automated tests pass.
- [Recording walkthrough](final-demo.md): use `/run-demo normal` for a fresh run that waits for my two decisions. The command is prepared and its gates are tested; the live recording remains to be done.

The December 11 OpenCode retry reached the provider but returned a free-usage limit before any worker ran. Its permission enforcement is still unverified. The walkthrough includes the Codex fallback and the limit to explain in the recording.

## Milestone 4

- [Revision Log](run-note.md#revision-log): what broke, what changed, and what happened on the next run.
- [Test data](test-data/README.md): one normal case and three tricky cases, all made up.
- [Test results](milestone-4/results.md): two full fictional runs, 80 passing automated tests, and the remaining limits.
- [Work plan](milestone-4/plan.md) and [response to instructor feedback](milestone-4/feedback.md).

The model runs used Codex in ChatGPT Work Mode. The OpenCode attempt stopped at provider errors, so its live permission checks and comparison with the original run remain unfinished. Test approvals were scripted and labeled as such.

## Run the tests

Open OpenCode from this repository folder with an available model connection, Python 3 and Git. Enter:

```text
/run-test normal
```

Or use `/run-test closed-offer` for the withdrawn-call case. These commands use local, fictional HTML pages. The instructor does not need my accounts or keys. The [test README](test-data/README.md) lists the inputs and explains the other cases.

For the recorded final demo, use `/run-demo normal`. It runs fresh agents on the same fictional inputs and waits for my source and tracker decisions. Scripted approvals are disabled. See [the recording walkthrough](final-demo.md).

The Python helpers prepare and check files. They do not call a model. To run the automated checks:

```sh
python3 -m unittest discover -s tests -v
```

## Run a funding search

For the original Balearic coursework example, enter:

```text
/run research the brief in sources/use-case.md using the labeled mock notes and tracker
```

For another need, supply the work, intended users, place, support sought, timing and known applicant facts. The coordinator gathers context from authorized records, then sends each agent only the inputs it needs. Discovery gets a public brief; relationship notes join later. Keep private records outside this repository.

The first review asks whether the claims match their sources. The second asks whether to accept the proposed tracker changes. Replies can use funder names and ordinary words. Anything omitted or unclear stays pending. Neither review approves outreach, and the system does not edit a live tracker.

The current system can return opportunities, relationship checks, research questions, items to watch, holds or specific exclusions. It groups old awards under a funder unless a distinct current program needs a separate decision. Tracker proposals preserve the purpose of past grants.

## Project files

- [Design changes](design/revision-v2.md) and [build status](design/revision-v2-status.md)
- [Workflow board](design/board-v2.md)
- [Independent design review](design/review-protocol-v2.md)
- [Data and command rules](spec/run-contract-v2.md)
- [Project and relationship intake](spec/context-intake-v2.md)

## Original run

The [Milestone 2 design](design/milestone-2-final.md), `sources/`, `drafts/`, `outputs/`, [run events](run-events.md) and [build check](build-check.md) are preserved. The Milestone 4 log is appended to the original [run note](run-note.md).

In Milestone 3, four source-approved records produced three Adds and one Update. Those proposals still need my final tracker decision. The combined Biodiversidad record still needs a new source check. The fictional tests do not approve any of that earlier work.

The separate Claude demo and `hello.md` are unchanged.
