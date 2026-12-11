# Run Note

## Input

What I put in, and where it came from: `sources/use-case.md` describes existing environmental data and analysis work for marine protection in the Balearic Islands. It comes from my Milestone 1 first-path case. Public funding evidence is real. `sources/relationship-notes.md` and `sources/tracker-mock-2026-11-21.csv` are labeled coursework fixtures, not private records or a recovered historical export. `sources/public-evidence.md` contains official source notes for qualification after discovery.

Prospect Finder received only the brief and its public research instructions. A separate Funding Reviewer received the completed candidates, brief, relationship notes, and prepared evidence. The tracker was withheld from both. After my source-review reply, a fresh Tracker Reviewer received only the four passed records, their recorded source decisions, the mock tracker, and relationship notes. The coordinator supplied each agent's permitted input text and saved the handoffs in this repository.

## Output

What came out, and the file name in outputs: `outputs/proposed-rows.csv` contains three Adds (Marilles, Mallorca Preservation, Aptenia) and one Update (Primat, existing row MOCK-001). All 13 qualified fields were preserved exactly, including Action, Why Review, evidence, and unknowns. `outputs/source-review.md` records my source decisions and the corrected Biodiversidad row still awaiting review.

Discovery produced six candidate groups. Qualification first produced eight funder/program records. During the assistant's source assessment, Funding Reviewer corrected Aptenia's policy retrieval status and Pleamar's single-entity applicant wording. During my source review, I passed four rows, rejected the government prospect, and requested one funder-level Biodiversidad entry instead of two old-call entries. Craghoppers was not addressed and remains held. The Funding Reviewer consolidated Biodiversidad and kept both awards as historical evidence, without predicting that a call would reopen. The current qualification file has seven records; held and excluded records remain research history, not proposed tracker changes.

**Current stopping points:** the consolidated Biodiversidad row needs a fresh source check, and the four tracker proposals still need my final accept, hold, or correction decisions. `outputs/review-note.md` has not been created because no final tracker decisions have been supplied. The full first path is not complete. No inquiry, live tracker edit, or Manager approval occurred.

The first qualification is preserved in `drafts/qualified-initial.csv`; the version I reviewed before consolidation is `drafts/qualified-before-human-correction.csv`. The source-review file identifies the current qualified version and explains why my four passes still apply: those records did not change.

## How it did

These ratings cover the four proposed records and the observed correction process. They do not mean I have accepted the tracker proposals or confirmed eligibility. The corrected Biodiversidad row has not passed its new source check.

| # | Quality standard | Pass or fail | What I saw |
| --- | --- | --- | --- |
| 1 | I can tell which use case surfaced each prospect, what activity the funder supports, and what kind of support I verified. | Pass for the four proposals | Each proposal retains BALEARIC-01, comparable funded activity, and the verified support type. Flexible support stays unknown. The excluded service commission is absent from proposed rows. |
| 2 | Each row links to official funding evidence and an access route, or marks the route unknown. Dates, geography, and applicant rules match the sources or stay unknown. | Pass after correction for the four proposals | Official links and unknowns carried through unchanged. Historical project periods stay separate from application deadlines. Aptenia retains its policy retrieval conflict and unverified current access. The four rows received a human source pass; the changed Biodiversidad row remains pending. |
| 3 | Each funder and program appears once. An update names the existing row and what I learned that changes it. | Pass for the four proposals | Three missing prospects are Adds. Primat matches the existing name alias in MOCK-001 and is an Update with new funding evidence and access limits. No duplicate Primat Add is proposed. Two old Biodiversidad call records were consolidated at my request, but the new row is held before reconciliation. |
| 4 | Every row says what I’d do next. For something I’m keeping on radar, it also says what I’m waiting for. | Pass for the four proposals; Biodiversidad correction pending | Marilles and Mallorca Preservation propose asking my manager about an eligibility inquiry. Primat first checks the planned introduction internally. Aptenia waits for usable policy/access evidence or a documented invitation. Biodiversidad now monitors the funder's published opportunities rather than a presumed reopening; that revision still needs my source check. |
| 5 | A partner role or introduction is marked confirmed only if the notes document that it happened. | Pass for the four proposals | Primat's introduction stays unconfirmed. Marilles' existing collaboration does not become agreement to a new proposal. The Tracker Reviewer preserved the relationship limits and found no conflict with the mock notes. |

## One thing to fix

What went wrong or could be better: The Funding Reviewer treated two closed Fundación Biodiversidad calls as separate prospects. One action waited for a specific successor call without evidence that it would appear. I wanted one broader funder prospect, supported by those past awards. I caught this in source review and returned it for correction.

My guess, model or design: **Design.**

Why I think so: The instructions say to keep distinct programs separate, but they do not explain when a historical program should serve as evidence within a broader funder prospect. In Milestone 4, I would test a rule that uses one funder row unless a verified current program creates a distinct decision or action. Past awards would remain evidence, and an old call would not become a prediction about future access. The skill rules have not been changed for this run; the specific correction came from my source-review decision.

## Model

The model I ran it on: **OpenAI Codex agents in ChatGPT Work Mode.** The delegation tool did not expose the underlying model identifier, so no specific model version is claimed. This was not a DeepSeek or Lumen run and was not model inference inside OpenCode.

The project configuration was separately loaded in **OpenCode 1.19.6**: all three agents, all three skills, and `/run` were recognized. Those checks do not prove live tool denial or an OpenCode model run. The Codex execution followed the role and input restrictions through task instructions; OpenCode's permission engine did not enforce that execution. See `build-check.md` and `run-events.md`.

## Revision Log

Log run on 2026-12-08 from version 3696a13

This is the version my instructor graded. The log covers changes since then, including the earlier revision-2 work and the new tests. Codex made these revisions and ran the tests at my request. The model/design calls below are based on the saved failures and reruns.

The new inputs were all made up. Website pages were local HTML files, and scripted review replies were labeled `fixture`. They were not my approvals. The [test results](milestone-4/results.md) explain what ran and what is still unfinished.

| # | What broke | Model or design | What I changed | Result after running again |
| --- | --- | --- | --- | --- |
| 1 | Two closed calls from one funder became separate prospects. One action also assumed a new call would open. | Design: the rule did not say when old calls should count as evidence for one funder. | `AGENTS.md` rule 4 and `.opencode/skills/check-funding-and-access/SKILL.md` rule 2 now group past awards unless a distinct current program needs a separate decision. | Both runs kept Reedbank's two past awards under one decision. Neither invented a new call or current application route. |
| 2 | The coordinator checked sources even though that step was missing from the workflow. | Design: the check had no assigned role or access rules. | Added the role in `.opencode/agents/source-checker.md` and placed it before human review in stage 4 of `.opencode/commands/run.md`. | Separate Source Checkers read the original test pages and notes. The final normal check passed eight targets; the withdrawn-call check passed six. |
| 3 | The system matched a translated funder name once, but had no rule for doing it again. | Design: the matching skill did not explain how to handle names in different languages. | `.opencode/skills/reconcile-tracker-rows/SKILL.md` now requires evidence that both names mean the same organization. Similar names alone are not enough. | A separate Tracker Reviewer updated the supported match and held the unproved Trust/Foundation pair. Earlier approvals were supplied as test data for this focused test. See `milestone-4/alias-test/`. |
| 4 | The public brief made proposed work sound agreed and left out the approval condition. | Design: the summary lost a limit from the original note. | `.opencode/commands/run-test.md` now requires an intake check before discovery. Corrected `test-data/*/public-brief.md` and the matching `intake.json` files to retain the approval condition. | The reviewer re-read the corrected briefs and found the issue resolved. Both runs then passed a new coverage check. The original notes stayed the same. |
| 5 | The model used prose for a route status and reworded an exclusion field that had to match exactly. | Design: the output instructions did not explain the required values. | `schemas/run-v2.schema.json`, `.opencode/skills/check-funding-and-access/SKILL.md` and `spec/run-contract-v2.md` now give the allowed status values and exact-copy rule. | New attempts passed validation. The withdrawn call stayed excluded without excluding the whole funder. Eligibility and form details stayed unknown where evidence was missing. |
| 6 | The Source Checker added paths and notes to source references it had been told to copy exactly. | Model: the instruction was clear, but the output changed the references. | Clarified `.opencode/agents/source-checker.md`. In `scripts/run_tools.py`, the output rules now require each source reference to match its original text. | A new checker returned the exact references and passed all eight normal-case targets. An automated test checks that the required reference also updates when the source changes. |
| 7 | The test setup gave the Qualification Reviewer pages to read even though its rules allowed no new source retrieval. | Design: the inputs and access rules did not match. | Fixed the page routing in `scripts/run_tools.py`. `AGENTS.md`, `/run-test` and `.opencode/agents/qualification-reviewer.md` now make that access limit clear. | The first attempt reported two page inspections and was rejected. New reviews passed with no retrieval. Automated checks keep those pages out of qualification and tracker inputs. |
| 8 | The OpenCode permissions and the requested comparison with the Balearic run were still untested. | Design: the earlier tests used a different host. The current block is provider access. | Tried `/run` in OpenCode 1.19.6 with the Balearic brief and mock inputs. Saved the errors in `milestone-4/opencode-check.json`. | **Still unfinished.** The provider returned Service Unavailable, then Free usage limit reached, before model output. Loading the settings does not show whether the permissions work during a run. |

The rejected outputs are saved alongside the successful reruns. The original Milestone 3 note and its pending source and tracker decisions remain unchanged.

## Final preparation, December 11

| # | What needed work | Model or design | Change | Check |
| --- | --- | --- | --- | --- |
| 9 | The repeatable tests use scripted replies, but the recorded demo needs my actual source and tracker decisions. | Design: the demo needed a separate review mode. | Added `/run-demo`, `--interactive` preparation, and a required user-origin field. The coordinator must wait at each review step and preserve my actual words. | All 84 tests pass. New checks reject scripted, stale and conditional approvals and keep source review separate from tracker acceptance. CLI preparation records no approvals. The live interactive recording is still to be done. |
| 10 | OpenCode still needed a fresh normal-case attempt before the final. | Host/provider limit: no worker ran, so this does not establish a model or permission-rule failure. | Retried `/run-test normal` in OpenCode 1.19.6 on an isolated fictional test copy. Added the fallback and its access limits to `final-demo.md`. | The provider returned Free usage limit reached. No worker output or tool event was observed. Stopped the command after the errors; permission enforcement remains unverified. See `final-checks/opencode-check.json`. |

The full relationship-conflict test also ran through all eight fresh roles. Both tracker reviewers caught the unsupported completion and invitation claim. The final review held the batch and returned the conflict to Funding Reviewer; a scripted acceptance attempt was blocked. This met the case's expected stop, so no relationship rule was changed to force it through. See [the run evidence](final-checks/README.md). OpenCode permission enforcement remains unverified.
