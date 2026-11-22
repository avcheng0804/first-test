<!-- Anonymized Markdown copy of the Milestone 2 Final read on 21 Nov 2026. Personal names are role labels. Public funder and recipient organization names remain so the real evidence can be checked. Skill rule text is unchanged. -->

# Milestone 2 Final: System Design

Name: Researcher

## Part 1: My outcome and standards

My system will produce: A table I can put next to my Development Opportunity Tracker spreadsheet after researching one use case. For each prospect, I want to see what the funder actually supports, how our work fits, where that information came from, and what I’d do with it.

It's for: Me, as the person doing the prospect research. My manager sees the things I think we could actually act on or need to discuss.

They'll use it to: I’ll use the table to decide what goes into my spreadsheet and what deserves a conversation. If I flag something for my manager, I want to be able to say what I found, why I think it’s worth our time, and what I need his call on.

It starts from these inputs: I give it one use case: who uses the work, where, and what needs funding. The Prospect Finder searches public funder and grantee sources without seeing my tracker or relationship notes. The Funding Reviewer checks the leads and reads the separate notes. I check its sources before the Tracker Reviewer compares the results with a dated tracker copy. Outside the approved environment, the first build uses a clearly labeled mock tracker.



| # | Quality standard | Covered by |
| --- | --- | --- |
| 1 | I can tell which use case surfaced each prospect, what activity the funder supports, and what kind of support I verified. | Prospect Finder and Funding Reviewer; I check the evidence |
| 2 | Each row links to official funding evidence and an access route, or marks the route unknown. Dates, geography, and applicant rules match the sources or stay unknown. | Funding Reviewer; I open the sources before reconciliation |
| 3 | Each funder and program appears once. An update names the existing row and what I learned that changes it. | Tracker Reviewer |
| 4 | Every row says what I’d do next. For something I’m keeping on radar, it also says what I’m waiting for. | Funding Reviewer writes Action; Tracker Reviewer flags conflicts; I decide |
| 5 | A partner role or introduction is marked confirmed only if the notes document that it happened. | Funding Reviewer and Tracker Reviewer; I resolve conflicts |



## Part 2: Agent cards

I choose the use case using what Tech, Impact, or a project partner has already told me. Before reconciliation, I open the Funding Reviewer’s sources and record pass or fixes for each row in source-review.md. A pass means the claims match the evidence and gaps stay unknown; it does not mean the prospect is eligible. Rows needing fixes go back to the Funding Reviewer. I then decide what goes into the tracker and what to raise with my manager. My manager approves any inquiry or decision to pursue a prospect.

## Agent 1: Prospect Finder



| Does the job of | Me, looking for funders for a particular piece of work. |
| --- | --- |
| Its one job | Find funders that have supported work comparable to the use case I picked. |
| Inputs | use-case.md, plus public project pages, grantee acknowledgments, and award announcements. No relationship notes or tracker. |
| Output | candidates.md for the Funding Reviewer. Each entry names the funder or program, the comparable work, who did it, and the page that connects them. |
| Allowed to | Read use-case.md, search public pages, and write candidates.md. No relationship notes, tracker access, commands, or contact with funders. |
| Standards it helps meet | 1 |
| Skills it uses | Trace a comparable project |



## Agent 2: Funding Reviewer



| Does the job of | Me, checking what a funder pays for and whether there is a plausible route in. |
| --- | --- |
| Its one job | Qualify each prospect against the work I want funded. |
| Inputs | use-case.md, completed candidates.md, relationship-notes.md, public-evidence.md, and its linked official award, guideline, and application pages. On a correction pass, also read the specific fixes in source-review.md or from the Tracker Reviewer. |
| Output | qualified.csv for my source check, then the Tracker Reviewer. Keep the use case, funder, opportunity, Description & Fit, verified support type, source URLs, access path, timing, Action, and Why Review. Put unresolved requirements beside the affected claim. |
| Allowed to | Read the brief, completed leads, relationship notes, and review feedback; open public sources; write qualified.csv. No tracker access, commands, submissions, or outreach. |
| Standards it helps meet | 1, 2, 4, 5 |
| Skills it uses | Check funding and access |



## Agent 3: Tracker Reviewer



| Does the job of | Me, comparing research with the rows I already maintain. |
| --- | --- |
| Its one job | Propose the changes that the new research warrants in my tracker. |
| Inputs | qualified.csv, source-review.md, the dated tracker copy, and relationship-notes.md. Process only rows that passed my source check. |
| Output | proposed-rows.csv for me, with Add or Update, an existing row ID for each update, and what changed. Keep Action and the evidence intact. Omit unchanged rows. Return conflicts as questions for correction instead of guessing. |
| Allowed to | Read only these inputs and write proposed-rows.csv or correction questions. No web, commands, live tracker edits, outreach, or authority to rewrite Action. |
| Standards it helps meet | 3, 4, 5 |
| Skills it uses | Reconcile tracker rows |



## Part 3: Skills

Research-log and earlier Part references below refer to my Milestone 1 Final. New rules also cite the feedback that prompted them.

## Skill 1: Trace a comparable project



| Used by | Prospect Finder |
| --- | --- |
| What it’s for | Find a reason to investigate a funder that goes beyond a shared interest in conservation. |
| Steps or rules | 1. Read the user, location, activity, and funding need in use-case.md. Use these as search terms.<br><br>2. Find organizations doing comparable work. Trace who paid for it through project pages, acknowledgments, and award notices.<br><br>3. Record the funder, recipient, funded activity, and official source URL. A partner label alone is not funding evidence; seek evidence of payment before listing a funder.<br><br>4. Finish candidates.md before any relationship-note or tracker comparison. The Prospect Finder never reads either file, so existing names cannot steer discovery. |
| Where the know-how came from | Rule 1: Milestone 1 research logs 1 and 4. Rules 2–3: log 6 and standard 1. Rule 4: Milestone 1 Parts 5 and 8, reinforced by the instructor’s draft feedback and Peer C’s critique. |



## Skill 2: Check funding and access



| Used by | Funding Reviewer |
| --- | --- |
| What it’s for | Decide what the evidence supports saying about a prospect. |
| Steps or rules | 1. Open an official award or grantee account for each lead. Record what was funded, who received it, the URL, and the link to the use case. Prioritize work already underway.<br><br>2. Record project support, flexible support, or unknown. A project grant alone does not establish flexible support.<br><br>3. Check current terms for geography, applicants, consortium needs, timing, and access. Mark gaps unknown. Read relationship-notes.md; confirm a role or introduction only when a dated note records agreement or completed contact.<br><br>4. Apply this provisional rule: when comparable support is verified, an inquiry route is published and usable, and no known rule excludes the use case, recommend asking my manager whether to approve an inquiry about an unresolved eligibility requirement. State the exact question. If the proposed route depends on an unconfirmed introduction, recommend checking internally whether it happened first. If fit or access still lacks evidence, name the next source to check; if no current step is available, keep it on radar with a specific review trigger. A known exclusion means do not pursue this use case. Use a verified deadline to set urgency; do not invent one.<br><br>5. Write one Action and a reason in Why Review. I make the final call. Correct any source or relationship conflict returned by me or the Tracker Reviewer, then resubmit the row for my source check. Unknown terms may remain unknown. |
| Where the know-how came from | Rule 1: Milestone 1 logs 1 and 6 and Part 8. Rule 2: standard 1. Rule 3: logs 3 and 5, standards 2 and 5, and Peer C’s critique. Rule 4: Milestone 1 Part 9’s inquiry example; Peer A’s and Peer B’s what-if questions. It is a design rule to test, not a policy my manager has approved. Rule 5: log 2, standard 4, Peer A’s Action-ownership question, and the instructor’s source-check feedback. |



## Skill 3: Reconcile tracker rows



| Used by | Tracker Reviewer |
| --- | --- |
| What it’s for | Show what I would change if I accepted the new research. |
| Steps or rules | 1. Read source-review.md and process only rows marked pass. Match funder and program against the dated tracker and other passed rows. Keep distinct programs separate.<br><br>2. Propose Add for a missing row. For Update, identify the existing row and the new evidence or action. Omit rows with no change.<br><br>3. Check claimed roles and introductions against relationship-notes.md, the sole source for those claims. A plan to ask is not a completed introduction. If the tracker or qualified row conflicts with the notes, hold that row and return the conflict to the Funding Reviewer through me; do not resolve it by assumption.<br><br>4. Preserve the Funding Reviewer’s Action and Why Review. If new tracker context makes either unclear or contradictory, return a specific question for correction and a fresh source check. I decide whether to accept the resulting proposal. |
| Where the know-how came from | Rules 1–2: Milestone 1 logs 2 and 6, standard 3, and the instructor’s source-check feedback. Rule 3: logs 5 and 6, standard 5, and Peer C’s note-location question. Rule 4: log 2, standard 4, Milestone 1 Part 7, and Peer A’s question about which agent owns Action. |



## Checks for the first run

The Balearic test will use a labeled mock of the pre-trial tracker state described in Milestone 1, not a claim to have recovered that historical export. Marilles is absent and should be an Add if the public evidence supports it. Primat is present and should be an Update if the search finds new funding evidence. The planned introduction stays unconfirmed. A later no-change test will check that identical evidence and action produce no proposal.

A later slick-analysis test will use Thalassa to check the inquiry rule. If the published route is current, comparable support is verified, and geography remains the only unresolved eligibility issue, the recommendation is to ask my manager whether an inquiry is worth making. This is an expected result, not a completed run or manager decision.

## Part 4: Sources



| Source | What’s in it | Read by | How it gets into the folder | Do I have it? |
| --- | --- | --- | --- | --- |
| use-case.md | One use, user, place, and funding need. No funder names or private relationship history. | Prospect Finder and Funding Reviewer; me | Write from the Balearic scope in Milestone 1 Part 8. | Yes. Written from the existing Balearic case on 21 Nov 2026. |
| public-evidence.md and linked official pages | Public project funding, award evidence, current terms, and any terms that remain unknown. | Funding Reviewer, after discovery; I check the links | Save URLs, access dates, and short source notes for qualification. Keep this named-funder file away from the Prospect Finder. | Yes. Five official pages checked and saved as source notes on 21 Nov 2026. |
| relationship-notes.md | Dated, labeled notes about roles and completed or planned contact. The sole source for relationship claims. | Funding Reviewer, after discovery; Tracker Reviewer; me | Use non-sensitive notes or a labeled mock. Keep names out of the discovery brief. | Yes. Labeled mock notes prepared on 21 Nov 2026 from the coursework case. |
| tracker-mock-2026-11-21.csv | Mock pre-trial funder/program rows with stable row IDs. Relationship details live in relationship-notes.md. | Tracker Reviewer; me | Reconstruct a minimal test fixture from Milestone 1 log 6. Do not call it a live or historical export. | Yes. Labeled mock CSV prepared on 21 Nov 2026; not a recovered export. |
| candidates.md | Leads with comparable activity, recipient, funding evidence, and URLs. | Funding Reviewer; me | Prospect Finder writes it during the run. | Run output, not a missing prerequisite. |
| qualified.csv and source-review.md | Qualified claims and proposed Action; my row-by-row source check with pass or specific fixes. | Tracker Reviewer; Funding Reviewer reads returned fixes; me | Funding Reviewer writes qualified.csv. I write source-review.md after checking the sources. | Run outputs, not missing prerequisites. |



## Part 5: My course board

View the System Map directly below Section 7 of my course board. Its orange shapes and arrows mark the first path, ending at my review of the proposed rows. Gray branches show other outcomes, corrections, and later manager decisions.

The first path ends with my review of proposed rows. The broader map also shows corrections and manager approval. The inquiry rule in Skill 2 now answers my earlier open question provisionally; I will test it and discuss its limits with my manager.



## Part 6: My first path

This follows the Balearic first version in Milestone 1, Part 8. The public use case is real; the tracker and relationship files are labeled mock inputs reconstructed from that earlier case.



| Field | My first path |
| --- | --- |
| The path | My Balearic use-case brief goes through independent discovery, funding qualification, my source check, and comparison with a mock pre-trial tracker to produce proposed Add/Update rows for my review. |
| Agents on this path | Prospect Finder, Funding Reviewer, and Tracker Reviewer, in that order. I run the source check between qualification and reconciliation. |
| Skills on this path | Trace a comparable project; Check funding and access; Reconcile tracker rows. |
| Sources on this path | Available now: use-case.md, relationship-notes.md, tracker-mock-2026-11-21.csv, and public-evidence.md with five verified official URLs. The Prospect Finder receives only the brief and public web access. The Funding Reviewer receives the evidence file and notes after discovery. candidates.md, qualified.csv, and source-review.md are created during the run and passed forward; they are not missing starting inputs. |
| Human decision on this path | I choose the use case. I open each source and mark the row pass or fixes in source-review.md. After reconciliation, I accept, hold, or return the proposed change and record why. A failed check stops that row until corrected. My manager’s approval of an inquiry is outside this first path. |
| Standards I'll check it against | 1, 2, 3, 4, and 5 from Part 1: use-case fit and support type; sources and access; correct Add/Update without duplicates; a specific next action; and no invented agreement or introduction. |
| Done when | One run produces proposed-rows.csv, source-review.md, and my short review-note.md. I check all five standards. Marilles should be an Add if the evidence supports it; Primat should be an Update for new funding evidence, with the introduction still unconfirmed. Primat’s contact form must not be treated as an open funding route. These are acceptance checks for Milestone 3, not results already obtained. |
| Leaving for later | The Thalassa case, the unchanged-row test, weekly scans, and use of a real tracker export. The first build handles corrections by pausing for me; automatic repeat loops wait. Manager inquiries, partner follow-up, outreach, and actual tracker edits remain human tasks after the proposed rows are reviewed. |

## Part 7: Feedback and what I changed

I used the feedback to clarify responsibilities, resolve the what-if questions, and make the first path visible. The changes below are in this final design.



| Feedback | From | What I changed, or why I didn't |
| --- | --- | --- |
| The System Map was missing from Section 7. | Instructor and Peer A | I filled the Agent System table and added a five-lane map below it. Every arrow is labeled. Agent checks and human decisions have branches, and the first path is orange. |
| A published route with unknown eligibility could lead to different next actions. | Peer A and Peer B | ## Skill 2 now uses a provisional rule: verified comparable support, a usable published route, and no known exclusion justify asking my manager whether to approve an inquiry about the missing requirement. Unconfirmed introductions require an internal check first. Other prospects get a named research step or review trigger. Only a verified deadline affects urgency. |
| The Tracker Reviewer could rewrite the Funding Reviewer’s Action. | Peer A | The Funding Reviewer owns Action. The Tracker Reviewer preserves it and holds rows with conflicts for correction. I make the final decision; my manager approves any inquiry. |
| Relationship notes had no clear home or access rule. | Peer C | I moved them into relationship-notes.md, available to Funding Reviewer after discovery and to Tracker Reviewer. I did not give both agents the whole tracker: only Tracker Reviewer needs it. The cards also make clear that Funding Reviewer writes qualified.csv and no agent edits the live tracker. |
| The Funding Reviewer was the only agent opening its sources. | Instructor | I added my own source check before reconciliation. source-review.md records pass or fixes for each row. Failed rows return for correction; a pass confirms the evidence is represented faithfully, including unknowns, rather than confirming eligibility. |
| Use Thalassa and a manager conversation to test the inquiry threshold. | Instructor | I defined the rule now but kept the first build on the Balearic case from Milestone 1. Thalassa remains a later test. After that run I will record whether I would raise it now or keep it on radar and why, then ask my manager for examples. I have not claimed that run or conversation happened. |

