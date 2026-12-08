# Context intake before a funding run

The coordinator should reconstruct the selected funding need from the organization's actual work before searching for funders. This is part of running the workflow, not homework for the Researcher. The three core agents and the human gates remain unchanged.

## 1. Read the underlying records

Use authorized connected sources when the host has them. Look in project designs, partner call notes, grant agreements and proposal narratives, recent team discussions, and relevant earlier conversations. Follow search results into the actual record. Search for the work, users, geography, partners and technical dependencies, not just foundation names. Check later replies and documents before treating an old plan as current.

Cover four areas:

| Area | Establish |
| --- | --- |
| Project design | Work proposed, intended outputs, place, timing, scope and what remains undecided |
| Partner demand | Who asked for what, the decision it would support, and whether a capability or commitment exists |
| Relationships | Completed meetings, earlier funding discussions, proposed/completed introductions, draft/sent outreach, invitations and grants |
| Delivery constraints | Existing obligations, budget gaps, shared costs, data access, dependencies and coordination with other asks |

Do not use opportunity trackers, outreach trackers, prospect spreadsheets or summary research maps as source evidence for this intake. They may later support tracker reconciliation. A current grant or partner relationship needs its underlying record when available. Search absence means not found within this search, not no relationship.

Keep raw private connector returns outside the repository. Retain only scoped, redacted excerpts in ignored working inputs. Keep enough of each original passage to distinguish a proposal from a completed event. Record the original source link, event date or unknown, read date, attribution and limits. A note quoting a third party is still that note's report. A public grant claim in a meeting note is not independently verified public award evidence.

## 2. Prepare two different inputs

The **public brief** tells Finder what work needs support, the users, geography, constraints, existing obligations and delivery dependencies. Remove internal funder names, contact history, private source links and confidential details. Generalize a dependency without changing its meaning. Do not omit a material constraint merely to keep the brief short. If it cannot safely be conveyed, hold the dependent work.

The **scoped context** retains source excerpts, relationship history, partner demand and unresolved outcomes for Context Researcher and Funding Reviewer. The current `public_safe: true` field attests that this material was reviewed for those authorized workers; it does not mean publication is authorized. Neither input grants permission to contact anyone.

Prioritize tasks rather than implying funding probabilities. A recent invitation, an older joint-fundraising conversation and a technically relevant partner are different findings. Record each as such. An existing relationship can enter as `existing_funder_review` even when public discovery did not find it. When the same funder appears in both paths, merge the funder decision and preserve both chains of evidence.

## 3. Check and export the intake

Use Python 3 and Git from the repository root:

```sh
python3 scripts/prepare_intake.py work/scoped-intake.json \
  --out work/pilot-inputs/new-need
```

The input uses version 1 and these fields:

| Field | Contents |
| --- | --- |
| `title` | The selected funding need |
| `public_brief` | `text`, `reviewed_for_discovery: true`, `reviewed_by`, and `limits` |
| `context` | Existing run context format: `public_safe`, `availability`, and original `records` |
| `retrieval` | `mode`, `performed_at`, `scope`, `limitations`, and actual source `reads` |
| `coverage` | Exactly the four areas above, using `project_design`, `partner_demand`, `relationships`, `delivery_constraints` |
| `blockers` | Facts or disclosure problems that prevent a useful, safe research scope; empty when none |
| `open_questions` | Remaining nonblocking questions, not invented answers |

Context originals retain `id`, `statement`, `source`, `observed_at`, `event_date`, `status` and `limits`. `source_excerpt` preserves the relevant original language. `evidence_kind`, `category` and `source_kind` can distinguish meeting notes, internal reports, partner demand and other records. Explicit tracker evidence tags are rejected; the host must also inspect the source itself because a misleading tag cannot be detected mechanically.

Each read has `id`, `service`, `locator`, `observed_at`, `status` (`success` or `failed`) and `record_ids`. Optional `error` records an access failure. Each reviewed coverage area names known `record_ids` and explains its coverage. An unavailable or irrelevant area has no record IDs and states why. A host-retrieved record must link to a successful read. These are host attestations, not independently authenticated connector receipts.

Retrieval modes are `host_retrieved`, `supplied`, `mock` and `unavailable`. Record unavailable tools honestly. A user-supplied document is not a connector read. If this intake projects a previous source-review pass, keep that pass's observation dates and state that the read list is reused; do not record a new read or a fresh check. A selected-source receipt need not list every exploratory query, but it must state that coverage and effort are incomplete. Do not use such a receipt to claim total research cost.

Successful export creates:

- `public-brief.md`: only the separately reviewed brief text.
- `context.json`: the scoped original context records.
- `intake-receipt.json`: input, coverage, retrieval and output audit information.
- `intake-review.md`: readable scope, gaps, source coverage and limitations.

The destination must be new and under ignored `work/`. The helper checks effective Git ignore rules for each output path. Git must be installed and this must be a Git checkout. Existing intake directories are not overwritten. Files are staged before the destination is published; a handled write or publish failure leaves no prepared destination. This is not a claim of crash durability or protection against concurrent hostile filesystem changes. A valid intake with blockers writes its review and receipt, exits nonzero and does not export runnable brief/context files. Invalid inputs fail validation. This helper does not retrieve sources, infer redactions, approve claims, dispatch models or modify the tracker.

This is a required coordinator procedure. It is not an automatic private connector client or a new enforcement hook in `run_tools.py`. After successful export, inspect the public file, then use the existing `init` command with the exported files. For a fictional smoke test, see `tests/fixtures/intake/`; its results cannot count as live research.

## 4. Review the decision, not just the fields

Use a fresh reviewer on the actual scoped input and exports before a substantive rerun. Check that the public brief carries the material constraints, each relationship claim matches its original excerpt, every proposed next step adds something to the documented history, and any regional component has a plausible scope. Check for duplicated candidates and unjustified assumptions about costs, invitations and partner commitments.

Routine owner and source checks still follow. A review of an intake is not a Source Checker pass, Researcher approval or Manager decision. The council remains conditional under the existing review protocol. Retrieving more context and preserving the existing boundaries does not itself replace that protocol or invent a council run.

Ask the user only for a genuinely blocking fact or judgment left after this work. Budget and partner priorities can stay explicitly unresolved during discovery. Before recommending a specific application or outreach, make the proposed action, scope and missing decision concrete.
