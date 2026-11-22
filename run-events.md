# First-run record

Date: 21 November 2026 (America/Chicago). This is a Codex execution, not an OpenCode model session.

| Stage | Input and action | Observed artifact/status |
| --- | --- | --- |
| Brief selection | The assignment continues the Balearic first path chosen in the Milestone 2 Final. | `sources/use-case.md`, BALEARIC-01. |
| Discovery | Fresh Prospect Finder received the brief, its role, the public-safe handbook, and exact skill rules as task text. No tracker, relationship notes, prepared funder evidence, design examples, or prior chat was supplied. | `drafts/candidates.md`: six candidate groups from public research. |
| Qualification | A separate fresh Funding Reviewer received the completed candidate records, brief, relationship notes, and prepared public evidence as task text, plus its role and exact skill rules. A follow-up clarified spacing in that transport copy. No tracker was supplied. | `drafts/qualified-initial.csv`: eight rows from six candidate groups; two groups split into distinct funders or programs. |
| Assistant source assessment | The coordinator opened the official sources. It returned an Aptenia retrieval-status conflict and ambiguous Pleamar applicant wording to the Funding Reviewer. | `drafts/source-check-feedback.md`; no human pass. |
| Correction | The same Funding Reviewer corrected its two rows and preserved the other six. | `drafts/qualified.csv`, SHA-256 `f8a182839eeb905bc90bfc76cc7810f73d472cecd0368c7cf4bffbb662bb9a89`. |
| Human source gate | The coordinator showed all eight rows, sources, limitations, and exact proposed actions to the Researcher and asked for pass or fixes. | `outputs/source-review.md`: awaiting the explicit human decision. Tracker Reviewer has not been invoked. |

The coordinator copied permitted input content into each fresh task because this runner differs from OpenCode. The agents were instructed to use public web tools and write only their named artifact, without local file reads or shell commands. OpenCode's permission engine was not active for this run. This record does not claim a sandbox-enforced access test.

The Prospect Finder reported six web-tool calls containing eight search queries and 19 opens across 15 official URLs, followed by one file write. Its artifact preserves the search trail and evidence limits. The exact deployment model ID was not exposed by the delegation tool.

The Funding Reviewer reported ten public-web calls containing 15 searches, 42 open/click attempts and 11 finds, then one artifact write. The correction pass used one patch with no new web call. It reported no shell, local reads, private connectors, delegation, outreach, submissions, or tracker access. These are the agents' reported tool counts, not OpenCode telemetry.

The coordinator independently opened official sources for the forthcoming review. One large Marilles PDF exceeded the web reader's size limit; the coordinator retrieved the same official PDF and checked the cited funding entry locally. This is an assistant source assessment, not the Researcher's approval. Human decisions will be recorded only after an explicit reply.
