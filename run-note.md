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
