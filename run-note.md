# Run Note

## Input

What I put in, and where it came from: `sources/use-case.md` describes existing environmental data and analysis work for marine protection in the Balearic Islands. It comes from my Milestone 1 first-path case. Public funding evidence is real. `sources/relationship-notes.md` and `sources/tracker-mock-2026-11-21.csv` are labeled coursework fixtures, not private records or a recovered historical export. `sources/public-evidence.md` contains official source notes for qualification after discovery.

Prospect Finder received only the brief and its public research instructions. A separate Funding Reviewer received the completed candidates, brief, relationship notes, and prepared evidence. The tracker was withheld from both. The run used fresh Codex agents; the coordinator supplied each agent's permitted input text and saved the handoffs in this repository.

## Output

What came out, and the file name in outputs: `outputs/source-review.md` is the review packet for eight qualified rows, with official links, evidence limits, proposed actions, and pending human decisions. Discovery produced six candidate groups in `drafts/candidates.md`; qualification split two groups into distinct funders or programs in `drafts/qualified.csv`.

**Current stopping point:** the Researcher's source check. No human pass has been recorded, so Tracker Reviewer has not run. `outputs/proposed-rows.csv` and the final `outputs/review-note.md` do not yet exist. The full first path is not complete. This is an intentional human checkpoint, not a claimed end-to-end success.

During the assistant's source assessment, two qualification details were returned for correction: Aptenia's policy text could not be independently reopened, and Pleamar's single-entity applicant wording was ambiguous. Funding Reviewer corrected both. The initial CSV is preserved as `drafts/qualified-initial.csv`; the current review packet identifies the corrected file by SHA-256.

## How it did

These ratings describe the artifacts produced so far. A research-stage pass is not human approval or proof that the final proposed rows meet the standard.

| # | Quality standard | Pass or fail | What I saw |
| --- | --- | --- | --- |
| 1 | I can tell which use case surfaced each prospect, what activity the funder supports, and what kind of support I verified. | Pass, qualification stage | Every row names BALEARIC-01 and comparable funded work. Project grants, programme support, corporate funding, and the ITS service commission remain distinct. Flexible support stays unverified. |
| 2 | Each row links to official funding evidence and an access route, or marks the route unknown. Dates, geography, and applicant rules match the sources or stay unknown. | Pass after correction, qualification stage | Official links support the claims. Historical project periods are separate from application deadlines. The Aptenia row now records the retrieval conflict rather than presenting its policy page as independently reverified. The human source gate is still pending. |
| 3 | Each funder and program appears once. An update names the existing row and what I learned that changes it. | Fail, not yet tested end to end | Qualification has eight distinct funder/program rows, but no tracker comparison has occurred. The expected Marilles Add and Primat Update have not been produced or checked. |
| 4 | Every row says what I’d do next. For something I’m keeping on radar, it also says what I’m waiting for. | Pass, qualification stage | All eight rows contain Action and Why Review. Marilles, Mallorca Preservation, and Pleamar have proposed manager-reviewed inquiries; Primat has an internal introduction check. Other rows name a further source, successor call, eligible public route, or access trigger. These are recommendations only. |
| 5 | A partner role or introduction is marked confirmed only if the notes document that it happened. | Pass, qualification stage | Primat's planned introduction remains unconfirmed. The Marilles fixture does not become a commitment to a new proposal. The other rows do not infer applicant relationships from public project partnerships. Tracker-stage preservation remains untested. |

## One thing to fix

What went wrong or could be better: The qualification CSV is too dense for a quick human source check. The coordinator had to make a separate summary with the exact actions and key links before asking for a decision.

My guess, model or design: **Design.**

Why I think so: The Funding Reviewer card specifies a detailed CSV, but it does not define a short review view for the human checkpoint. In Milestone 4, I would add and test that handoff format while keeping the CSV as the full evidence record. I have not changed the skill rules for this run.

## Model

The model I ran it on: **OpenAI Codex agents in ChatGPT Work Mode.** The delegation tool did not expose the underlying model identifier, so no specific model version is claimed. This was not a DeepSeek or Lumen run and was not model inference inside OpenCode.

The project configuration was separately loaded in **OpenCode 1.19.6**: all three agents, all three skills, and `/run` were recognized. Those checks do not prove live tool denial or an OpenCode model run. The Codex execution followed the role and input restrictions through task instructions; OpenCode's permission engine did not enforce that execution. See `build-check.md` and `run-events.md`.
