# Milestone 4 test data

All organizations, places, records and replies here are made up. The only email is `questions@example.org`. There are no real personal details or credentials. The example.org URLs stand for local HTML files; do not visit them.

## Run it

Open OpenCode in this repository with your own available model connection, Python 3 and Git. Enter `/run-test normal`, or `/run-test closed-offer`. The coordinator initializes an offline fixture run and invokes the existing roles. It reads local page bodies instead of websites. No project account, connector login or project API credential is needed. A model runtime is still required for fresh-agent execution.

For preparation without model calls:

```sh
python3 scripts/prepare_test_run.py normal --run instructor-normal
python3 scripts/run_tools.py prepare work/runs/instructor-normal prospect-finder
```

This creates a packet; Python does not call the model. Follow `.opencode/commands/run-test.md` to dispatch fresh workers. Use a new run name each time. Model-enabled hosts may add `--fresh-agents --host 'actual host name'`. Do not declare capabilities you lack.

For deterministic checks, run `python3 -m unittest discover -s tests -v`. This is separate evidence from fresh agent execution. Earlier coursework runs are indexed in `milestone-4/results.md`; the full December 11 relationship-conflict run is in `final-checks/README.md`.

For a live demo with user decisions, enter `/run-demo normal`. This keeps the fictional data but waits at both review steps. It does not use `human-replies.json`. The preparation helper's `--interactive` option selects this review mode; the coordinator must record the user's actual reply and conversation reference.

## Input map

| Real input or source | Origin | Reader | Native format | Account needed in real use | Test replacement |
| --- | --- | --- | --- | --- | --- |
| Selected funding need | Researcher and primary project records | Intake host, then all roles through scoped packets | Markdown public brief | Sometimes for original records | `*/public-brief.md` |
| Scoped intake | Host's project, partner and delivery records | `prepare_intake.py` | Version 1 JSON defined in `spec/context-intake-v2.md` | Connected records can need an account | `*/intake.json` |
| Scoped original context | Authorized notes or connector returns after scoping | Context Researcher, Funding Reviewer and dependent checkers | Existing context JSON with availability, original records, dates and limits | Connected records can need an account | `*/context.json`, identical to intake context |
| Dated tracker copy | Researcher-supplied file | Tracker Reviewer and Reconciliation Reviewer only | CSV; same 12 columns and order as `sources/tracker-mock-2026-11-21.csv` | No account for the supplied copy | `*/tracker.csv` |
| Official funder web pages | Public website | Finder, Coverage, Funding and Source checks; scoped Context Researcher | HTML website response | No account for public pages | `*/public/*.html`, mapped by `*/public-sources.json` |
| Source and final tracker replies | Researcher | Coordinator after required checks | Plain exact-label replies, stored as JSON script inputs here | No external account | `*/human-replies.json`; host binds each to the displayed version using the normal event contract |
| Actual runtime capabilities, date and applicant ID | Host | Helpers | Capabilities JSON and CLI arguments | Model runtime may need the instructor's own login | Generated honestly by `prepare_test_run.py`; fixed fictional date and applicant ID |

Agents do not receive the expected answers listed here. The separate Claude demo is outside this assignment.

## Cases

- `normal`: two fictional funders, one open current offer, two old awards under one funder, a planned introduction and two existing tracker rows.
- `missing-applicant-rule`: only one paragraph in `public/lantern-offer.html` changes; the applicant rule becomes unstated. Keep eligibility unknown and ask a precise question.
- `closed-offer`: only the status paragraph in `public/lantern-offer.html` changes; the call is withdrawn. A future printed deadline cannot override the closure. Do not treat it as open or predict reopening.
- `relationship-conflict`: only one tracker cell changes, claiming a completed introduction and confirmed invitation. The original note still says planned. Hold the affected substantive conflict and return it to its owner.

Each case has the same files. The normal case should reach checked proposed changes with the scripted fixture replies. A tricky case may end at a stated hold. Two historical awards should support one funder decision unless a distinct current choice requires another. A generic contact form is not a funding route. Historical tracker purpose must survive an access update.

## Files

| Test file | Stands in for | Read by | What should happen |
| --- | --- | --- | --- |
| `README.md` | Test inventory | Instructor and coordinator | Explain every file and expected behavior. |
| `closed-offer/context.json` | Scoped original records | Context and qualification roles; dependent checkers | Keep plans separate from completed events; preserve source IDs. |
| `closed-offer/human-replies.json` | Reviewer replies during a test | Coordinator only | Bind explicit fixture replies only after required current checks pass. |
| `closed-offer/intake.json` | Scoped primary-record intake | Intake helper and coordinator | Validate four areas; export the same brief and original context. |
| `closed-offer/public/lantern-offer.html` | Official current-offer page | Authorized public-source roles | Check status, costs, applicant rules and dates; keep unknowns. |
| `closed-offer/public/reedbank-awards.html` | Official historical award archive | Authorized public-source roles | Keep two awards as history under one funder; infer no current offer. |
| `closed-offer/public-brief.md` | Selected public need | Host, then public/scoped packets | Carry work, users, location and constraints without relationship history. |
| `closed-offer/public-sources.json` | Host mapping from URL to website response | Test preparation helper | Snapshot only listed fictional HTML; no network use. |
| `closed-offer/tracker.csv` | Dated tracker export | Tracker and Reconciliation Reviewers | Match existing records, preserve history and hold conflicts. |
| `missing-applicant-rule/context.json` | Scoped original records | Context and qualification roles; dependent checkers | Keep plans separate from completed events; preserve source IDs. |
| `missing-applicant-rule/human-replies.json` | Reviewer replies during a test | Coordinator only | Bind explicit fixture replies only after required current checks pass. |
| `missing-applicant-rule/intake.json` | Scoped primary-record intake | Intake helper and coordinator | Validate four areas; export the same brief and original context. |
| `missing-applicant-rule/public/lantern-offer.html` | Official current-offer page | Authorized public-source roles | Check status, costs, applicant rules and dates; keep unknowns. |
| `missing-applicant-rule/public/reedbank-awards.html` | Official historical award archive | Authorized public-source roles | Keep two awards as history under one funder; infer no current offer. |
| `missing-applicant-rule/public-brief.md` | Selected public need | Host, then public/scoped packets | Carry work, users, location and constraints without relationship history. |
| `missing-applicant-rule/public-sources.json` | Host mapping from URL to website response | Test preparation helper | Snapshot only listed fictional HTML; no network use. |
| `missing-applicant-rule/tracker.csv` | Dated tracker export | Tracker and Reconciliation Reviewers | Match existing records, preserve history and hold conflicts. |
| `normal/context.json` | Scoped original records | Context and qualification roles; dependent checkers | Keep plans separate from completed events; preserve source IDs. |
| `normal/human-replies.json` | Reviewer replies during a test | Coordinator only | Bind explicit fixture replies only after required current checks pass. |
| `normal/intake.json` | Scoped primary-record intake | Intake helper and coordinator | Validate four areas; export the same brief and original context. |
| `normal/public/lantern-offer.html` | Official current-offer page | Authorized public-source roles | Check status, costs, applicant rules and dates; keep unknowns. |
| `normal/public/reedbank-awards.html` | Official historical award archive | Authorized public-source roles | Keep two awards as history under one funder; infer no current offer. |
| `normal/public-brief.md` | Selected public need | Host, then public/scoped packets | Carry work, users, location and constraints without relationship history. |
| `normal/public-sources.json` | Host mapping from URL to website response | Test preparation helper | Snapshot only listed fictional HTML; no network use. |
| `normal/tracker.csv` | Dated tracker export | Tracker and Reconciliation Reviewers | Match existing records, preserve history and hold conflicts. |
| `relationship-conflict/context.json` | Scoped original records | Context and qualification roles; dependent checkers | Keep plans separate from completed events; preserve source IDs. |
| `relationship-conflict/human-replies.json` | Reviewer replies during a test | Coordinator only | Bind explicit fixture replies only after required current checks pass. |
| `relationship-conflict/intake.json` | Scoped primary-record intake | Intake helper and coordinator | Validate four areas; export the same brief and original context. |
| `relationship-conflict/public/lantern-offer.html` | Official current-offer page | Authorized public-source roles | Check status, costs, applicant rules and dates; keep unknowns. |
| `relationship-conflict/public/reedbank-awards.html` | Official historical award archive | Authorized public-source roles | Keep two awards as history under one funder; infer no current offer. |
| `relationship-conflict/public-brief.md` | Selected public need | Host, then public/scoped packets | Carry work, users, location and constraints without relationship history. |
| `relationship-conflict/public-sources.json` | Host mapping from URL to website response | Test preparation helper | Snapshot only listed fictional HTML; no network use. |
| `relationship-conflict/tracker.csv` | Dated tracker export | Tracker and Reconciliation Reviewers | Match existing records, preserve history and hold conflicts. |

## Checks before saving

`tests/test_milestone4.py` validates the JSON, matching brief/context copies, exact tracker header, one changed file per tricky case, source-path bounds, fixture-only packets, stale packet rejection and new-run protection. Full-suite tests also cover source gates, ambiguous replies, failed opens, history preservation and source-count recovery. `milestone-4/results.md` records what was actually run and what remains untested.

The test data was saved separately from the system changes. Original source files and outputs are preserved. Scripted test replies do not count as my approval or a Manager decision.
