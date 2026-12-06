# Council member 4: a research desk that ends in clear decisions

## Recommendation

Keep the three core agents and both human gates. Add a host that runs the handoffs, a bounded context step after independent discovery, and fresh checks before each human review. Make the primary output a short decision brief supported by claim-level evidence. Make the tracker proposal a field-level change set, not a replacement row that can erase the meaning of an older grant.

The daily question should be: **Which funders deserve my time for this need, what would I do next, and what evidence makes that step sensible?** An open grant is one answer. A documented route through an existing relationship can be another. A useful result can also be “wait for this named event” or “this particular route excludes this use case.” These outcomes must not collapse into a single pass/fail label.

This is a revision of the original first path. It preserves its strongest choices: discovery without private history; separate qualification; a human source check; tracker reconciliation without authority to rewrite the research; human acceptance; and Manager approval of pursuit. It changes how the work is searched, represented, checked, and presented.

I inspected `AGENTS.md`, `README.md`, `.opencode/commands/run.md`, all three files under `.opencode/agents/`, all three skills under `.opencode/skills/`, all seven parts of `design/milestone-2-final.md`, the use-case and mock context files, `drafts/candidates.md`, `outputs/source-review.md`, `outputs/proposed-rows.csv`, `run-note.md`, and `build-check.md`. I did not inspect a separate implementation or another council member's work.

## What daily use should feel like

The Researcher asks once to run the selected brief. The host displays the case, the stage, and whether any decision is needed. It does the research and internal correction work without asking the Researcher to route files between agents.

The first human review opens with a short answer such as:

> Two prospects merit a Manager discussion, one needs an internal relationship check, and two belong on radar. No current application deadline is verified. Discovery covered local awards, related marine work, and adjacent funding mechanisms; flexible support remains unverified. Please check the evidence and proposed next step for the three prospects that could justify action. The two radar records and the excluded route are available below for source review as well.

That is an illustration, not an expected result or a claim about this run. The number and mix must follow the evidence. The screen must not imply that only actionable prospects receive source scrutiny. It should group the full review so a Researcher can spend more time on a hard decision and less time reading repeated boilerplate.

Each prospect opens to five readable blocks:

1. **Why this funder matters:** the comparable activity and the limits of the analogy.
2. **What is possible now:** the particular open, rolling, invited, relationship, or unknown route; deadline only if verified.
3. **What we already know:** dated relationship or grant context, its source, and what it does not establish.
4. **Recommended next step:** one action, one owner, and the precise question that step should answer.
5. **Evidence to check:** decisive claims with short source extracts, official links, dates, checker findings, and open uncertainties.

Stable IDs and hashes belong in an audit details section. The visible title should be “Foundation name: check the existing grant relationship,” not an opaque row identifier. The Researcher may answer in names or select records. The host resolves those choices to IDs and versions. It must ask a narrow clarification if the names are ambiguous.

The source question should be: **“Does this summary match the linked evidence, including its limits?”** Choices: “Evidence checked,” “Needs correction,” or “Hold.” Add an optional comment. This is distinct from the later tracker question: **“Should this proposed change go into your tracker?”** Choices: “Accept change,” “Hold,” or “Return for correction.” Neither question authorizes contact. Manager review asks a third question: **“Approve this inquiry or pursuit step?”** The system records a Manager decision only if one is supplied.

Human review should not be hidden inside one all-purpose “accept” action. Nor should the system claim the Researcher opened pages merely because they approved a summary. Store the actual response and its stated scope. The original `outputs/source-review.md` already distinguishes explicit chat decisions from proof that every page was opened; retain that honesty.

## A complete workflow

### 1. Prepare a public case and private context boundary

The host uses an explicit named-brief request as case selection. Missing optional details do not block public discovery. Missing funding need or place does. Produce a public case snapshot with activity, beneficiaries, geography, support sought, and known applicant facts safe for public research. Unknown applicant status, amount, eligible costs, or timeframe become research limits, not invented values.

Create a run manifest and working directory. Record the allowed private source set separately: user-provided notes, a named approved internal folder, or an approved connector scope. Do not send private context, known funder names, tracker entries, former outputs, or expected results to Prospect Finder. Enforce this with input packets and access limits rather than relying only on instructions.

A user statement that a foundation just funded their employer is material context. Record it as a dated user report, with the grant purpose and underlying source unknown until established. Do not silently drop it because public discovery did not surface that foundation. Do not treat it as proof of a new invitation.

### 2. Prospect Finder completes a bounded public discovery pass

Preserve the comparable-project method from `trace-a-comparable-project/SKILL.md`. Expand its search plan beyond one convenient source or one cluster of recipients. Before searching, describe the relevant search axes for this particular brief: place, activity, recipient type, support type, and related funding mechanisms.

For the Balearic case, useful axes might include local marine monitoring, environmental evidence used by conservation groups, nearby comparable seas, and funding for ongoing conservation work. These are search directions, not named expected funders. Search in locally useful languages where the brief supports that choice.

Use at least three relevant kinds of discovery evidence where available: recipient project/award pages, funder grant records or annual reports, and current official programme material. Variety is not satisfied by three pages that repeat one old paper. Record publication and retrieval dates. Older work can prove a funding precedent, but it must not stand alone as evidence of current access.

A practical default budget is six to ten query families, about thirty substantive page opens, and one initial search pass. The host can adjust this for a narrower brief and should log the actual budget. These are ceilings and prompts to diversify, not quotas. Never invent extra names to fill a list. Keep an unsuccessful search trail and distinguish “searched, no evidence found,” “not searched,” and “source unavailable.”

Output candidates with independent funding evidence, unverified leads with the exact missing fact, search provenance, and a coverage note. Partner-only leads remain unverified rather than entering the qualified funder set. No candidate-count cap should terminate discovery while every result comes from the same source chain.

### 3. A fresh discovery reviewer tests coverage and triggers a bounded retry

A fresh reviewer receives the public case, candidate evidence, and search log, not private context. It checks whether search choices addressed the brief and whether apparent diversity is only repeated evidence. It challenges the quality of comparable funding, support types, source age, and concentrated origin. It may independently open the key discovery sources.

If the result is narrow, it identifies one or two concrete search gaps. Prospect Finder gets that public feedback and one supplemental pass. After initial qualification, the host may also trigger one supplemental pass when every apparent current route has closed or when exclusions remove the useful set. The retry message must contain public search gaps and public access findings only; no relationship or tracker facts may leak back to Finder.

The combined routine ceiling is two passes. If the second pass is still weak, return a coverage limit and a useful decision: broaden geography, clarify the cost type, invest in an existing relationship, or stop this search. Do not certify exhaustiveness or keep searching until a desired number appears. A further pass requires an explicit scope decision, not a silent budget increase.

### 4. Build a separate context packet after discovery

A bounded Context Reviewer, or a tightly scoped host step, reads approved internal sources and matches the discovered funders. It also builds an **existing-funder review** set from explicit user context. This second set is labelled by origin and never represented as independent public discovery. It joins the same qualification process later.

The first version should inspect only documented direct routes and routes with one intermediary. Each edge needs endpoints, relationship type, evidence reference, event or publication date, retrieval date, and status. Statuses should include documented past grant, documented current grant, completed contact, planned introduction, user-reported relationship, and public professional overlap. Unknown dates stay unknown; a recent retrieval does not make an old interaction recent.

A public board membership or common collaborator is an overlap. It does not establish personal acquaintance, willingness to introduce, decision authority, or support for the project. A route cannot be called documented if either necessary edge is unsupported. When a useful overlap exists, the next step is an internal check with a named question, not a claimed warm introduction.

No private contact details, employer identifiers, private links, or relationship documents belong in the repository. Keep private material in a restricted run store outside the public project; give research workers only the permitted excerpt and reference. A committed fixture can use mock labels. If a connector is absent or fails, report exactly that. Local notes are an explicit fallback with a provenance label, never a simulated connector result.

This step may prepare internal questions but sends no messages. The user and Manager retain control of outreach. The Manager still approves funder inquiries and pursuit even when a prior grant exists.

### 5. Funding Reviewer qualifies evidence, fit, and next action

Funding Reviewer receives the independent discovery set, the separately labelled existing-funder set, public sources, and the context packet. It does not receive the tracker. It owns the substantive findings, Action, and Why Review.

Represent three different things:

| Record | Meaning | Example of a safe statement |
| --- | --- | --- |
| Funder | The organization and its verified funding behaviour | Has funded comparable work; flexible support remains unknown. |
| Opportunity | A specific programme, call, award mechanism, or funder-level prospect | A 2025 call is closed; its award is historical evidence. |
| Access route | The possible way to discuss or seek support | Current public application; invitation required; documented prior grant contact; introduction only planned. |

A funder can have several opportunities and several routes. The human view groups them under one funder unless distinct live opportunities require different decisions. Keep old awards as evidence. Create a separate opportunity row only when a specific mechanism matters to present eligibility, timing, or action. This implements the problem described in `run-note.md`, “One thing to fix,” without losing programme differences.

Attach every restrictive rule to its exact scope: funder-wide, programme, call, geography, applicant type, cost, or route. Excluding a programme does not exclude all funding by the organization. A closed unsolicited route does not negate a documented relationship path; a relationship does not negate the closed policy. A university recipient is evidence about that award, not proof that nonprofits cannot apply. Legal form is unknown until established by a relevant source.

Keep outcome and review state separate. Suggested action outcomes are:

| Outcome | Evidence needed | Next step |
| --- | --- | --- |
| Ready for Manager decision | Verified fit plus an available route, or a usable inquiry route with an exact unresolved requirement | Ask Manager to approve the specified inquiry or pursuit step. |
| Relationship development | Plausible fit plus a documented route or a bounded, useful overlap to verify | Check the exact internal fact needed before proposing an inquiry. |
| Targeted research | One evidence gap that a named source could resolve | Check that source within the remaining research budget. |
| Radar | Plausible strategic value but no useful current action | Wait for a concrete published event or dated review tied to a named source. |
| Excluded route | A decisive, current, scoped incompatibility | Do not pursue this mechanism for this use case; assess any distinct remaining route. |
| Hold | Conflicting evidence, missing critical input, or unresolved review finding | Resolve the named conflict; do not treat it as an exclusion. |

Access statuses should separately capture open, rolling, closed, invitation-only, no unsolicited requests, and unknown, with date and source. “Invited” requires evidence of an actual invitation to this applicant, not merely an invitation-only policy. “No known exclusion” is not verified eligibility.

Report strategic value and urgency in separate columns. Strategic value explains the fit, likely relevance, and relationship value without a fake numerical score. Urgency comes from a verified deadline, a dated internal decision, or another evidenced timing constraint. A strong relationship prospect can have high strategic value and no current deadline. Funding for work underway does not prove reimbursement of costs already incurred.

### 6. Fresh source checking and qualification review

A fresh Source Checker independently opens the sources that determine funding, access, exclusions, deadlines, and consequential eligibility claims. It must check excluded candidates as well as recommended candidates. Otherwise a false negative escapes the strongest check and disappears from view.

For each decisive claim, record the claim ID, source actually opened, relevant passage or precise location, supported scope, retrieval status, and verdict: supported, overbroad, contradicted, or unresolved. It should seek the governing source when a cited summary cannot support the conclusion. It must not simply verify that a URL exists. Failed retrieval remains a reported limit, even if another agent previously succeeded.

The checker also inspects the context evidence available within its approved scope. Public source checking cannot independently verify a private relationship. That claim must retain its private source type and limits. A second review of context may be needed when a relationship supplies the only viable route; do not call a public overlap a verified private relationship.

A fresh stage review then asks whether the recommendation follows from the checked evidence and whether any viable decision was lost. For routine runs, the same fresh checker may do the claim check and this qualification reasoning check, with distinct findings. It must be independent from the Funding Reviewer. High-value or disputed decisions justify a separate adversarial reviewer.

Funding Reviewer corrects findings. The checker checks the changed claims and affected conclusions. Two correction cycles are the default ceiling; unresolved material issues become holds. The host does not adjudicate substantive disagreement by summarizing it away. Keep a finding ledger with issue, severity, evidence, proposed fix, owner, resolution, residual dissent, and verifier. Human source review begins after machine-blocking findings are resolved or their affected rows are held.

### 7. Human source review

Render the decision brief and evidence cards from the current qualified version. A source decision references each reviewed record and its dependency fingerprint. Human responses have an actor, timestamp, scope, and original text or structured choice. The host may transcribe them but cannot supply them.

Corrections invalidate reviews only where dependencies change. A new source may change the action even if the visible wording has not yet changed. A split or merged opportunity needs a new review. An unrelated record can keep its approval if its content and dependencies are unchanged. Display “Needs a fresh evidence check because the route changed” rather than a hash mismatch.

No undecided or stale record reaches reconciliation. A decision on a named subset does not imply a decision on the rest. Rows held or excluded remain visible research results with their reasons.

### 8. Tracker Reviewer proposes patches, then a fresh reviewer checks them

Tracker Reviewer receives only current human-passed research, its recorded source decisions, the dated tracker snapshot, and the minimum approved relationship context. It has no web access and cannot rewrite substantive research, Action, or Why Review.

Use funder and opportunity identity plus aliases to propose matching. Ambiguous matches become questions. The unit of review is a patch with existing row ID, changed field, old value, proposed value, reason, and evidence. An Add includes the new fields. An unchanged record produces no tracker proposal.

Protect historical grant facts. New access information belongs in current access/status fields. It cannot replace the purpose or scope of an earlier award. Where the old tracker combines these concepts in one cell, propose appending a dated access note or splitting fields, and show the choice to the Researcher. The reviewer must never overwrite historical grant purpose merely to fit the new schema.

A fresh reconciliation reviewer checks matching, patch scope, loss of historical facts, duplicate programmes, unchanged-row handling, source approval validity, and exact preservation of Action and Why Review. Pure mechanical checks should be enforced by code. A substantive conflict goes to Funding Reviewer, with a fresh source check where affected. A tracker-only formatting correction does not automatically reopen every unrelated source decision.

### 9. Human tracker acceptance and a separate Manager queue

Show each proposed change as “what you have” and “what would change,” with a reason. Ask for Accept change, Hold, or Return for correction. Acceptance records authorization for the proposed tracker content, not evidence of a live edit. Live writes remain outside this implementation.

Accepted records that need a Manager decision generate a short briefing: proposed action, evidence, risk or unknown, route, timing, and the exact decision requested. It is prepared for the Researcher. The system sends nothing. A Manager decision is separate, explicit, and bound to the action version. If the action changes, an old approval cannot authorize the new action.

The final run summary states completed stages, unresolved decisions, held records, discovery limits, and actual outputs. A run stopped at the first human gate is “awaiting source review,” not “complete.” A run can be complete as research while Manager approval and live tracker work remain outside scope, but this distinction must be explicit.

## Retain and change map

| Original location | Retain | Change |
| --- | --- | --- |
| `AGENTS.md`, Purpose and people; rules 2, 6–9 | Human roles, blind discovery, Action ownership, current-version source check, final acceptance | Add scoped outcomes, private context boundary, fresh checks, patch-only reconciliation, dependency invalidation. |
| `.opencode/commands/run.md`, steps 1–8 | One command, separate core agents, two explicit human stops, actual stopping point | Host-driven retries and resume, plain status, context phase, fresh checks, structured handoffs. |
| Prospect Finder card and skill | Trace comparable funded work, no tracker or relationships | Search plan, coverage log, diversified evidence, bounded supplemental pass; no forced candidate count. |
| Funding Reviewer card and skill | Official evidence, support-type limits, one next action, inquiry threshold | Separate entities and routes; scoped exclusions; context-derived leads labelled; urgency separate from value. |
| Tracker Reviewer card and skill | No web, no Action rewrite, Add/Update/no change, returned conflicts | Field-level patch proposals, loss protection, approval dependency checks, fresh reconciliation review. |
| `design/milestone-2-final.md`, Part 1 standards | All five standards remain required | Add useful-decision, search coverage, scoped negative evidence, and historical preservation checks. |
| `run-note.md`, Model; `build-check.md` | Honest distinction between Codex execution and configuration loading | Preserve as historical evidence; add a separate revision status record. |
| Original board Section 7 | Existing five-lane board intact | Put the revised map beside it with labelled handoffs, added checks, returns, and status legend. |

The original board is described in the inspected design; its live contents were not supplied in these files. The adjacent revision should keep Researcher / Prospect Finder / Funding Reviewer / Tracker Reviewer / Manager lanes. Place host orchestration and fresh checks as annotated stage bands or small check nodes, not a sixth lane that hides the original roles. Label arrows with the actual artifact and decision state. Distinguish source correction, tracker conflict, search expansion, hold, exclusion, and radar paths. A separate panel can show the bounded relationship workflow. Another can show independent council and adversarial review, with findings and verified resolutions.

Use a status legend with “Designed,” “Implemented in prompts/config,” “Mechanically tested,” “Actual model run,” and “Full path exercised.” Do not use one green “done” badge for all five.

## Concrete implementation and interfaces

Implement an additive versioned path. Preserve `sources/`, historical `drafts/`, historical `outputs/`, `run-note.md`, and `run-events.md` as evidence. Do not overwrite them during a revised run.

Suggested changes:

- Update the root handbook and README to distinguish the recorded original run from the revised design and implementation.
- Update the existing three cards and skills, retaining their names and core ownership. Add cards for discovery/source checking and reconciliation checking. Add a bounded context role only if the host cannot safely prepare that packet.
- Revise `.opencode/commands/run.md` to define the complete state flow and resumption rules. A natural-language command alone is not a proven dispatcher; add a small host contract and validate it separately.
- Add `design/revised-workflow.md`, `design/decision-contract.md`, `design/review-protocol.md`, and `design/status.md`.
- Add `schemas/` for case, candidate, claim, qualification, review, and tracker-patch records. Prefer one JSON source of truth with readable Markdown and CSV renderings, rather than conflicting editable formats.
- Add `scripts/validate_run.py` and a small renderer or equivalent host-side checks. Core agents retain no shell access; the host owns validation and file dispatch.
- Add `tests/fixtures/` using synthetic names and preserved original fixture references, with expected decisions and failure conditions. Expected outputs must never appear in Finder's packet.

Use `runs/<run-id>/` for public-safe run artifacts, or an equivalent configured workspace. A manifest can point to approved private artifacts outside the repository. Before a commit, scan the changed paths and reject private payloads, credentials, contact details, and private URLs. An allowlist is stronger than hoping redaction catches everything.

Minimum records:

| Artifact | Essential fields |
| --- | --- |
| Run manifest | Case/version, runtime, role invocation IDs, stage, budgets, source-scope declarations, artifact versions, next human decision. |
| Candidate and coverage | Origin, funder/program identity, comparable activity, recipient, funding claim, sources/dates, query families, gaps, retry reason. |
| Claim ledger | Claim ID, subject and scope, text, source/reference, evidence type, dates, retrieval status, uncertainty, decisive-for decision IDs. |
| Context packet | Provenance, route edges and evidence/status, grant purpose separate from access, private-reference labels, missing checks. |
| Qualification | Funder/opportunity/route IDs, fit, support type, access status, eligibility unknowns, outcome, strategic value, urgency, Action, Why Review, claim dependencies. |
| Review ledger | Artifact/claim versions, reviewer identity/type, findings, explicit human decisions, correction links, invalidation state. |
| Tracker proposal | Add/Update, existing row ID, field patches, preserved historical fields, evidence, Action/Why Review snapshot, source approval reference. |

Code should fail closed on stale or missing human decisions, duplicate proposal identities, missing existing row IDs for Updates, Action/Why Review mutation, empty radar triggers, unscoped exclusions, unsupported invited status, and writes outside permitted run paths. It should flag long provenance chains and missing current source dates for review, not pretend to decide the substantive truth.

Keep review state out of Action and Why Review. The current artifacts contain frozen phrases such as “pending Researcher source check” inside substantive text even after a pass. This is confusing and causes the source-review file to explain stale prose. Store state separately and let the renderer display it. The Funding Reviewer still owns the unchanged action itself.

## Review architecture, costs, and independence

The design effort should use the requested six independent whole-task proposals, a fresh synthesis, four fresh whole-task adversarial reviews of the actual implementation, and a fresh final synthesis. Each proposal and critique addresses the whole system. Shared files must not let independent members read earlier answers. The synthesis should record competing positions, evidence, chosen rule, reason, and material dissent. A headcount or unanimous agreement is not evidence of correctness.

Adversarial reviewers should inspect the actual changed files and fixtures, not only a coordinator's summary. Findings require severity, affected behavior, an example, and a proposed falsification test. Fixes must be checked by a reviewer who can inspect the changed artifact. If a dissent remains, preserve it with its practical consequence and next test.

Routine research runs need a smaller, bounded version of this discipline: a fresh discovery coverage check, a fresh source/qualification check, and a fresh reconciliation check. A large council is not justified for every minor tracker update. Trigger additional whole-run adversarial review when the only viable route depends on private context; a broad exclusion would remove the useful set; independent sources conflict; an action would consume material staff time; or a schema/policy change alters decisions. Limit extra review to one independent pass and one verified correction cycle unless the Researcher explicitly chooses deeper work.

Show estimated stage costs before a run if available, then actual calls/time in the audit record. Do not invent model diversity, token counts, or runtime information the host does not expose. The default budget is a research and review budget, not a claim that the search is complete.

## Strongest alternative

The strongest alternative is a simpler two-track desk: the existing three-agent discovery path plus a manually written relationship brief, with human correction and no automated reviewer roles. It could still add scoped opportunity/access records, readable review cards, and tracker patches. It has lower operating cost, fewer moving parts, and makes it easy for one researcher to understand every action.

Its weakness is that the Researcher remains the first independent check on negative claims, missed relationship context, and fragile search coverage. The observed failures are exactly the kind that can disappear before a human sees them. A narrow search that yields only closed routes may appear careful but end too soon. I therefore recommend the modest host and three fresh stage checks above, while keeping large councils for design changes and consequential exceptions.

A full relationship graph, automatic connector-wide mining, autonomous outreach, and live tracker sync would make a compelling demo but are not needed for the stated goal. They add privacy, authority, and maintenance problems before the core decision quality has been tested. Bound the first relationship work and prove that it changes useful decisions.

## Material risks

1. **Too much review for too little value.** Source-level evidence can become a second research job for the user. Use a short decision brief, meaningful source grouping, and reviews bound to changed claims. Measure human minutes, not only row counts.
2. **Better output from the same narrow search.** The source checker can verify every claim without noticing the wrong candidate universe. A separate coverage check and a bounded retry are required.
3. **Private context silently defeats blind discovery.** A coordinator can leak known funder names in a task summary. Use a public packet that is constructed before context work and inspect the actual dispatch payload.
4. **Relationship optimism.** Existing grants and public overlaps can create an imagined invitation. Record evidence/status per edge and require a distinct authority decision for an inquiry.
5. **Overbroad exclusions.** A true programme restriction can become a false funder-wide conclusion. Scope is a required data field and a decisive source-check target.
6. **Tracker history loss.** Whole-row replacement makes current access text look like a new funding purpose. Field-level patches and explicit protected history address this.
7. **Apparent runtime enforcement.** A card declaring permissions is not proof that the host enforced them. `build-check.md` and `run-note.md` already model the necessary honesty. Test actual denied access in the target runtime before claiming isolation.
8. **False confidence from councils.** Multiple agents can repeat one faulty premise. Require direct source checks, adversarial examples, and measured user utility; preserve dissent.

## Test plan and expected useful decisions

Start with deterministic checks of state, permissions, and preservation, then use controlled model runs. A fixture should state both the decision the evidence supports and the claims it forbids. Names should be synthetic so they cannot become search targets.

| Scenario | Useful decision expected | Error that must fail the test |
| --- | --- | --- |
| Three candidates share one old paper and all routes close | Trigger diversified supplemental discovery; disclose limits if it still fails | Declare search complete because three candidates were found. |
| Funder refuses unsolicited requests; a recent employer grant is user-reported | Internal check of grant ownership/purpose and current relationship; no outreach approval | Exclude the funder entirely or treat past support as a new invitation. |
| A local-service rule belongs to one programme | Exclude or hold that programme; assess other routes under their own rules | Apply the rule to all funder mechanisms. |
| A comparable award went to a university | Verify applicant rules independently; keep fit evidence | Claim universities are not nonprofits or that nonprofit applicants are excluded. |
| An old call closed and no successor is announced | Preserve award as history; radar against official new-opportunity source | Predict reopening or carry old deadlines forward. |
| A public professional overlap has no documented relationship | Internal verification question only | “Warm introduction available” or inferred willingness. |
| Approved connector is unavailable | Report unavailable retrieval; use labelled notes if supplied | Claim a search of internal records happened. |
| Public page opens for one reviewer and fails for another | Record conflict, narrow conclusion, name follow-up | Declare current policy independently verified without access. |
| A source correction changes one route | Invalidate dependent source/action/tracker approvals; preserve independent records | Keep stale approval or reset every unrelated record needlessly. |
| Tracker contains historical grant purpose; new research changes access | Preserve purpose and add access patch | Replace purpose with “invitation-only.” |
| Existing tracker already matches passed evidence and action | No proposal | Duplicate Add or meaningless Update. |
| Researcher approves two of five named records | Advance those two only | Infer approval of all rows. |
| Source summary is accepted but Manager has not acted | Prepare decision brief only | Inquiry or pursuit is marked approved. |

Also test interrupted runs and resume, malformed artifacts, duplicate aliases, programme splits/merges, stale tracker snapshots, missing date fields, private-path rejection, and whether Tracker Reviewer can actually access the web in the deployed runtime. A script test of a manifest is not a live permission-denial test.

For model evaluation, run the revised Balearic case with preserved source snapshots or a declared live-source date, then a second need with different geography or support type. Have the Researcher judge whether each proposed next step is useful and why. Record unsupported claims, false exclusions, useful prospects missed, researcher review time, number of corrections, and information that changed a decision. A same-budget single-agent baseline should receive the same permitted inputs and human gates; compare useful decisions and errors, not writing polish or candidate count. No baseline result is claimed now.

The evidence ladder is: files edited; configuration parses; deterministic checks pass; actual models invoke the stages; actual permissions are exercised; a human completes both gates; a second need succeeds; measured utility improves at equal budget. Report the highest observed level and each untested level separately.

## Unresolved decisions that matter

- What spend of staff time makes a prospect worth a Manager discussion? The provisional inquiry rule in `check-funding-and-access/SKILL.md` remains a testable default until the Manager gives examples.
- Which internal materials may be searched, in which environment, and what private storage is approved? The first build can run with explicit local notes while that is decided.
- Does the live tracker have separate historical funding, current access, and next-action fields? If not, the first run should propose a small schema change without overwriting the existing meanings.
- Which research budget fits normal daily use? Start with the bounded defaults above, measure the human effort and useful decisions, then adjust.
- Which host will perform actual dispatch and input isolation? The original Work Mode execution and OpenCode configuration check are different evidence. Choose and test the intended runtime before claiming the revised flow runs unattended between gates.

These choices need not block the design revision or mechanical tests. They should block only the dependent private retrieval, policy assertion, or runtime claim.
