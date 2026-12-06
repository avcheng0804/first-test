# Independent whole-system proposal

## Recommendation

Keep the staged system and its three core agents. Change the unit of analysis from a long prospect row to a funding decision backed by separate evidence about the funder, a particular funding mechanism, and the route available to this applicant. Present those records as a small set of plain decision cards and a field-level tracker diff. Structure is worthwhile only where it prevents a false inference, preserves a useful fact, or changes the next step.

The governing question is: **What deserves the Researcher's attention for this funding need, why, and what is the next justified move?** A larger candidate list, a populated schema, and six agreeing agents are not measures of success.

The original already provides much of the right foundation. `AGENTS.md`, rules 2–9, protects discovery, evidence quality, Action ownership, and human authority. `design/milestone-2-final.md`, Part 1, sets five useful quality standards. The main gaps are coverage, the scope of exclusions, the distinction between funding evidence and present access, and the human view of the decision. `run-note.md`, “One thing to fix,” already identifies a concrete instance: historical calls were turned into separate prospects and one presumed a future successor call.

This report reads the original artifacts only. It does not claim to have inspected the actual course-board drawing, run new funding research, or tested this proposed design. The board recommendations use the description supplied in the shared task and the references in `design/milestone-2-final.md`, Parts 5 and 7.

## 1. Separate facts that answer different questions

Use a small linked record format, with JSON as the canonical machine record and Markdown/CSV as views. Do not build a general relationship graph product or a new CRM.

| Record | Question it answers | Minimum fields |
| --- | --- | --- |
| Funding need | What work needs money? | Need ID; activity and intended use; place; applicant facts known/unknown; support needed; time constraint and source; public-safe brief version |
| Funder | Who supplied comparable support? | Stable ID; canonical name and aliases; institutional scope; provenance of discovery |
| Opportunity | Which mechanism could support this need? | Funder ID; program/call identity if established; historical/current/unknown; open/rolling/closed/invited/unknown; authoritative terms and dates; requirements with exact scope |
| Evidence claim | What can we say, and from what? | Claim ID; subject; claim text; direct fact or inference; source URL or protected source reference; relevant excerpt or location; publication/interaction date if known; opened date; scope; retrieval result; superseded/conflicting evidence |
| Access route | What route, if any, exists for this applicant? | Funder/opportunity link; published application or inquiry route, invitation, documented relationship, internal check, or unknown; route status; evidence dependencies; unresolved prerequisite |
| Decision | What should happen next? | Need/funder/opportunity links; outcome; one Action; Why Review; strategic value with reason; urgency with dated basis; blocking unknowns; evidence and route dependencies; author and revision |
| Review/proposal event | Who checked or decided what? | Actor and authority; exact reviewed revision and dependency fingerprints; decision; reasons; changes requested; timestamp; originating human message reference where applicable |

Do not require an opportunity record to invent a current program. A funder decision can be backed by several historical awards when no distinct current program creates a separate choice. Where two verified current programs have materially different eligibility, timing, or actions, keep their decisions distinct. Alternative routes into the same program are child records, not duplicate tracker prospects.

Do not use the broad label “eligible” without checking all material requirements against applicant facts. “No exclusion found in the sources checked” is bounded evidence, not eligibility. Unknown legal status, grant size, costs, cofunding, and decision dates stay unknown.

Separate strategic value from urgency. A strong comparable track record with no usable current route may have high strategic value and no deadline. A near deadline may be urgent but a poor fit. Use short reasoned labels, not a weighted score that implies precision the evidence lacks.

Keep process state outside Action and Why Review. The original `outputs/source-review.md`, “Full evidence and exact proposed actions,” has to explain why frozen text still says “pending” after a source pass. A separate workflow-status field removes that conflict while preserving Funding Reviewer ownership.

## 2. Outcomes should distinguish next moves

| Outcome | Required evidence | Typical next move |
| --- | --- | --- |
| Current opportunity | A current open or rolling route, or a verified invitation applicable to this applicant; useful fit; known limits shown | Prepare the exact issue for the Manager's approval to pursue, or resolve an internal applicant fact first |
| Relationship development | Useful funding fit and a documented direct or one-intermediary route, or a concrete internal fact to verify | Check internally whether contact happened, whether a grant owner can advise, or whether an introduction was welcomed; any external step still requires Manager approval |
| Radar | Relevant support but no present justified pursuit step; a concrete observable revisit trigger | Recheck an identified official opportunity listing on a stated review date, or reopen on a documented invitation or changed program rule |
| Hold | A missing or conflicting fact prevents a sound decision, or qualification could not be completed within budget | Resolve the named issue or record the work as unreviewed; do not call this exclusion |
| Exclude this mechanism for this need | A checked rule applicable to the same mechanism and applicant facts blocks it | Record the exact exclusion and its scope; preserve other funder mechanisms and routes for separate assessment |

An invitation-only policy excludes an unsolicited request. It does not by itself exclude the funder from relationship development. A past or current grant to the employer establishes neither a new invitation nor willingness to discuss a new project. A closed old call remains closed even if another call is plausible.

A funder-level exclusion requires evidence about all material routes within the stated scope, or an institution-wide rule that truly applies. Usually the supported statement is narrower. “No relevant available route found in this bounded search” is a useful result and must not be rewritten as “this funder cannot fund us.”

The original provisional inquiry rule in `.opencode/skills/check-funding-and-access/SKILL.md`, step 4, should survive with tighter terms: comparable support, a genuinely usable funding inquiry route, and no applicable known exclusion can justify asking the Manager about one precise eligibility inquiry. A general contact form, retailer support page, or an invitation to existing partners does not satisfy that test.

## 3. Complete runtime workflow

### Stage 0: establish the run and its boundaries

The host accepts one request to run a named need. That request is selection; do not ask the Researcher to confirm it again. If essential facts are missing, start public discovery using known facts while showing which applicant facts could change later decisions. Ask only for an input that blocks progress.

Create a run manifest with the brief revision, date, research budget, actual runtime, permitted inputs per role, available tools, private-source authorization, and current stage. Validate that the Finder receives a public-safe brief. Retain a separate private need supplement for employer-specific facts when needed.

The host dispatches actual fresh agents and checks their artifacts. If its environment lacks a subagent facility or required retrieval tool, it reports that limitation and the blocked stage. It must not simulate separate agents and claim independent review.

### Stage 1: bounded independent public discovery

Prospect Finder keeps its original job: trace comparable work to actual support. Expand its search method, not its private access.

Before searching, write a short coverage plan based on activity, user, place, and support type. Use several independent search families appropriate to the need, such as:

1. Comparable projects and recipient funding acknowledgments.
2. Funder award lists and grant databases that lead back to official award evidence.
3. Relevant current program pages, followed back to a verified funded comparator.
4. Adjacent activity or delivery models and relevant local-language sources when direct comparisons are sparse.

Start with recent evidence, with a default recent band of three years that can be changed for a slow funding field. Older examples can remain good comparators but cannot establish current access. Record the reason for using them. A program announcement without any evidence of actual comparable support is a research lead, not a verified funding candidate.

Use a work budget, not a name target. A reasonable pilot default is up to 12 search queries and 24 source-open attempts, followed by at most two targeted expansions of four queries and eight opens each. These are configuration defaults to test, not evidence of adequate coverage. The ledger records queries, source families, language/geography choices, dates, search failures, verified leads, and unverified leads. Source-open failures consume the budget and remain visible.

A fresh discovery reviewer checks the public brief, candidates, and ledger. It tests whether apparent breadth comes from one original paper, one recipient chain, stale evidence, or a narrow query. It requests a specific expansion when needed. It does not certify exhaustiveness or demand a minimum number of names.

Freeze the completed public candidate batch before any relationship or tracker context is added. A new public batch can be appended later without rewriting its provenance.

### Stage 2: parallel context enrichment after candidate freeze

Funding Reviewer qualifies the public candidates against official award, program, and application sources, as it does now. It records mechanism-specific constraints and writes the decision records, Action, and Why Review.

A bounded Context Researcher can separately inspect approved internal materials and public professional overlaps after candidate freeze. It may also surface known current or former funders from the approved internal input. Those additions are labeled `existing_funder_review`, never backfilled into independent public discovery. They go through the same public qualification and source checks before becoming actionable recommendations.

Private inputs may be user-supplied local notes or specifically approved connector sources. An unavailable connector is reported as unavailable. Local notes are a declared fallback with their own provenance, not a claim that mailbox or document search took place. Do not search all connected accounts by default.

Bound initial relationship work to direct and one-intermediary paths. Record each edge separately with its evidence, source date, interaction date if known, status, and allowed use. Useful statuses include documented past grant, documented current grant, contact completed, introduction planned, introduction completed, invitation received, role overlap only, conflicting, and unknown. A single “relationship confirmed” checkbox is too coarse.

For a two-edge route, both edges need support. A public board membership can establish a professional overlap. It does not establish personal contact, a usable introduction, willingness, or authority. A person's previous employer cannot silently become a current connection. Absent dates remain unknown.

Funding Reviewer consumes this evidence and owns any changed Action. Context Researcher does not choose pursuit, contact anyone, or rewrite the funding claim. Only the minimum protected references needed for the decision move forward. Private names, emails, documents, and raw retrieval outputs stay outside the repository. The public test uses labeled synthetic fixtures.

### Stage 3: fresh source check and decision review

A fresh Source Checker independently opens the decisive sources for each proposed decision, including exclusions. It receives the claims and source references but no prior pass label. It checks the actual wording, date, scope, recipient/payee distinction, applicant rule, route, support type, and decisive inference. It may perform a targeted independent search where a citation does not settle the question. Search snippets are not a substitute for opening decisive evidence.

The checker returns supported, correction needed, conflicting, or not retrievable for each decisive claim. It may corroborate a claim using another authoritative source. If a decisive claim cannot be rechecked, it marks that limitation. It cannot fabricate the read or grant a human source pass.

A separate fresh stage review then checks the entire qualification packet for useful decisions: are exclusions overbroad, are historical and current terms mixed, are the best actionable prospects absent because discovery was narrow, are access and relationship status confused, and does each Action follow from its evidence? This is not another author rewriting rows.

Return factual or Action errors to Funding Reviewer. Return inadequate coverage to Finder using a sanitized public-only deficit message. For example: “The current public batch derives from one older source and has no verified present route; expand current award and program sources.” Do not send private relationship reasons, tracker names, or manager preferences to Finder. Newly found candidates enter the same qualification loop.

Stop adaptive discovery at its budget. Stop each correction loop after two unsuccessful passes and hold the affected decisions with a clear reason. A budget stop is a limitation, not permission to pass weak claims.

### Stage 4: Researcher's source decision

Preserve the original human source gate from `.opencode/commands/run.md`, steps 4–5. The new independent checks assist it; they do not replace it.

Show one readable card per decision. Start with the funder, why it fits the need, what is available now, the next action, and the key uncertainty. Below this, show the decisive official links and a concise explanation of what each supports. Put version hashes, internal IDs, and long evidence logs in a technical appendix.

Ask: “Do these statements match the sources and keep the unknowns clear? Mark each as checked, needs a correction, or hold.” Explain once that this accepts the representation of the evidence, not applicant eligibility or pursuit. Do not preselect an answer. A broad reply applies only to the clearly displayed current set and stated decision; any ambiguous reply requires a short clarification. Untouched rows remain pending.

Record the user's explicit words or a faithful transcription with attribution. Do not claim that the user opened a source unless they said so. A human check can accept a transparent retrieval limit; it cannot make an unsupported claim true or override a mechanically required field unnoticed.

### Stage 5: tracker reconciliation and fresh diff review

Tracker Reviewer receives only currently human-checked decisions and their review records, the dated tracker snapshot, and the protected relationship references it needs. It keeps no web access and cannot edit Action, Why Review, or substantive research.

Match canonical funder/program identities and aliases. For each Add or Update, produce a field-level before/after diff. Keep historical funded activity, support type, purpose, and dates unless there is explicit correction evidence. Append current access status as a separate fact. “Closed unsolicited route” must never replace “funded coastal monitoring” in the funding-purpose field.

When a legacy column combines history and current access, propose a clear migration or append-only note. Do not silently erase the original meaning. Preserve historical assertions with their sources and supersession status rather than continually replacing them with the newest sentence.

If tracker context conflicts with research, Tracker Reviewer holds the row and asks a specific question. Funding Reviewer resolves any substantive change. That change invalidates dependent reviews and returns through the source check. Tracker Reviewer cannot patch a claim simply to make reconciliation pass.

A fresh final reviewer checks the complete diff, exact preservation of protected fields, duplicates, unchanged rows, provenance, review validity, and whether the display makes the decision understandable. It does not supply the Researcher's acceptance.

### Stage 6: tracker acceptance and Manager boundary

Show the Researcher exactly what would change: “Add this funder/program” or “Update these fields in the existing row,” with before and after, reason, Action, and unresolved issues. Ask accept, hold, or return for correction. State that acceptance means accepting the proposed tracker change. Record only explicit decisions.

End the run with accepted proposals, held issues, exclusions with their scope, and unreviewed work. Manager-ready recommendations contain the exact proposed inquiry or pursuit decision, why it is worth attention, and its constraints. Manager approval remains a distinct human authority. This path sends no messages and edits no live tracker.

The host status line should always show a plain stage and next event, for example “Checking official sources,” “Waiting for your source decisions on four prospects,” or “Three tracker changes ready for your decision.” Avoid a single “approved” status that merges sources, tracker acceptance, and pursuit.

## 4. Independence and review cost

For this revision, use the requested six independent whole-task design proposals, followed by a fresh synthesizer. The synthesizer compares competing complete designs and records the reasons for choices. Then commission four fresh whole-task adversarial reviews of the actual implementation and a fresh synthesis of their findings. Reviewers must inspect artifacts, not only the coordinator's account. Keep reports independent until synthesis; no majority voting or claims of model diversity.

Maintain a finding register with the challenged claim or behavior, severity, evidence, affected files, owner, fix or reasoned rejection, and verification result. Preserve material dissent when evidence does not settle it. A fix is not closed because its author says it is fixed. The checker opens the changed artifact or repeats the relevant failure test. New changes must not inherit old review approval by title alone.

Do not run a six-person design council for every routine need. The runtime default is bounded fresh review at discovery, qualification, source checking, and reconciliation, with no more than two correction cycles per issue. A generic fresh-reviewer role can serve separate stages only through separate contexts and explicit input contracts. The Source Checker remains a separate invocation from the Funding Reviewer and from the reasoning review.

Escalate to a small whole-task runtime council only when a substantial choice remains disputed after correction, several plausible architectures of pursuit compete, an unfamiliar funding mechanism creates a material policy question, or the user requests it. Define the work budget before dispatch. The original need and the strongest alternative action should be in each member's brief. Member count is a cost parameter, not a quality claim.

The initial design should record token/tool cost and elapsed time per stage. If fresh reviews mostly repeat the same checks without changing errors or decisions, collapse redundant checks while retaining the independent decisive-source read and human gates.

## 5. Concrete implementation and interfaces

Preserve all historical `sources/`, `drafts/`, `outputs/`, `run-note.md`, `run-events.md`, and `build-check.md`. Treat `design/milestone-2-final.md` as the original design record. Put new execution data under new run directories and new fixtures under a clearly labeled evaluation directory.

| File or group | Change |
| --- | --- |
| `AGENTS.md` | Retain three core roles and five standards; add scope rules, claim ownership, entity distinctions, privacy boundary, versioned gate semantics, and actual-host capability reporting |
| `README.md` | Explain one-request execution, plain stage meanings, outcome groups, available implementation, and validation status; link the original run as history |
| `.opencode/commands/run.md` | Add genuine host dispatch, review stages, bounded adaptive loops, failure/hold states, exact human gate prompts, and resume rules |
| Three original agent cards and skills | Preserve jobs; expand discovery ledger and coverage; qualify scoped opportunities and routes; enforce field-level tracker diff and Action ownership |
| `.opencode/agents/source-checker.md` | Independent retrieval and claim verification with no human-decision authority |
| `.opencode/agents/stage-reviewer.md` | Fresh role invocation with explicit discovery, qualification, or reconciliation rubric; no output-authority substitution |
| `.opencode/agents/context-researcher.md` | Approved input boundary, one-intermediary limit, edge provenance, and private output contract |
| `spec/run-contract.md` | State transitions, role inputs/outputs, budgets, privacy classes, correction routes, and failure behavior |
| `spec/record-schema.json` | Canonical records and review dependency references; no database service required |
| `scripts/validate_run.py` | Validate references, authority, current revisions, ownership, enums, outcome/action requirements, and forbidden progression |
| `scripts/render_review.py` | Build readable decision cards, CSV export, source review, and before/after tracker review from canonical records |
| `design/revised-system.md` | Full workflow, rationale, tradeoffs, and unresolved decisions alongside the unchanged original |
| `design/review-ledger.md` | Design council, adversarial findings, disposition, dissent, and verified fix references |
| `eval/fixtures/` and `eval/expected/` | Synthetic or public test cases and useful-decision expectations; hidden from all research roles |
| `eval/results/` | Actual test evidence labeled by execution level; no prospective success claims |

Each new run contains a manifest, public candidate ledger, evidence records, qualified decisions, source-check findings, stage-review findings, human source decisions, tracker proposals, final decisions, and a run summary. Render `qualified.csv`, `source-review.md`, and `proposed-rows.csv` for continuity, but never maintain two competing canonical versions by hand.

Use run-scoped role input bundles. A manifest allowlist is useful but is not itself access enforcement. In hosts that support scoped tools, enforce it there. Where the host only passes content to agents, label the boundary as instruction-based and test for leakage. Do not claim the original OpenCode permissions enforced a Work Mode run. Avoid broad read patterns that allow a role to open old runs or hidden expected outputs.

The validator should be a small standard-library program, not an orchestration framework. It can enforce deterministic boundaries; it cannot prove a semantic funding claim. Keep web research and actual agent dispatch in the host adapter. A status command may read the manifest, but an executable run command must prove it actually dispatched the named roles before being described as automatic execution.

Private context should live in an external protected workspace. Store only sanitized synthetic fixtures in this repository. A gitignore is a backup, not the privacy control. Review staged changes for private input content before a push.

## 6. Version and correction rules

Bind every machine and human review to the exact record revision plus its material dependencies, including brief facts, relationship evidence, current terms, and tracker snapshot where relevant. Hashes can support this but belong behind the plain display.

| Change | Invalidates |
| --- | --- |
| Correct comparable award or support type | Affected source check, qualification review, human source decision, dependent tracker proposal and acceptance |
| Change current call terms or access route | Affected decision and all dependent reviews/proposals |
| Change relationship edge or applicant fact | Decisions that used that fact and their dependent reviews/proposals |
| Correct Action or Why Review | Decision review, human source decision for that decision, and downstream proposal/acceptance |
| Change tracker snapshot | Reconciliation and final acceptance; earlier public source checks can remain valid if their inputs did not change |
| Pure display formatting | No substantive approval invalidation if canonical claims and dependencies are identical; record the rendering revision |
| Unrelated prospect correction | Only that prospect's dependent records; prove unaffected records unchanged rather than claiming the whole file is still approved |

Keep previous review events as historical records. Mark them stale rather than deleting them. The current-valid view is computed. A correction that produces a new decision must not accidentally inherit approval from a funder name match.

## 7. Retain/change map against the original

| Original feature and location | Retain | Change |
| --- | --- | --- |
| Three jobs, `AGENTS.md`, Team; design Part 2 | Prospect Finder, Funding Reviewer, Tracker Reviewer | Add bounded checking and context roles without moving their core ownership |
| Independent discovery, Finder card rules 1–5 | Public need and funded comparators; no internal hints | Add coverage plan, ledger, source variety, adaptive expansion, and explicit limits |
| Funding evidence, funding skill steps 1–3 | Official support evidence and unknown terms | Scope every rule to the right mechanism; separate historical support from access and applicant facts |
| Provisional Action rule, funding skill steps 4–5 | Exact next step and Manager authority | Distinguish opportunity, relationship, radar, hold, and scoped exclusion; separate value and urgency |
| Sole relationship-notes authority, handbook rule 5 | No invented contact or role | Evolve to an approved evidence bundle with each edge's provenance; preserve local notes as a declared mode |
| Human source gate, run steps 4–5 | Required explicit current-version decision | Add fresh independent checks and plain cards; no opaque “pass” in the primary prompt |
| Tracker comparison, tracker skill steps 1–4 | Add/Update, no duplicate program, unchanged-row omission, Action ownership | Add field diffs and historical-fact preservation; protect different meanings from overwriting one another |
| Final human gate, run steps 7–8 | Accept/hold/correct; no fabricated decision | Clarify that accepting a tracker proposal is different from pursuing it |
| First-run claims, README and run note | Exact observed history and limits | Add a separate new status table; do not rewrite history as an end-to-end success |

## 8. Revised board beside the original

Leave the original five-lane map untouched. Place the revised map beside it using the same Researcher, Prospect Finder, Funding Reviewer, Tracker Reviewer, and Manager lanes.

Show the main path as: Researcher selects need; Finder writes candidate batch and search ledger; fresh coverage check with expansion loop; Funding Reviewer qualifies scoped decisions with protected relationship context; fresh Source Checker and decision review; Researcher checks claims; Tracker Reviewer writes field diffs; fresh diff check; Researcher accepts/holds; optional Manager approval of a named next action outside the research path.

Label every handoff with an artifact and permitted input set. Draw correction returns to the owner, not vaguely back to “AI.” Draw separate outcome branches for current opportunity, relationship work, radar trigger, hold, and mechanism exclusion. A relationship context panel enters Funding Reviewer only after the public candidate freeze; there is no arrow from it or the tracker into Finder.

Use compact check blocks inside the relevant lanes and detail panels for council/review and relationship evidence. Show the host dispatch/status function as a thin overlay, not a sixth human decision-maker. Mark each component as specified, configured, mechanically tested, model-run observed, or end-to-end observed, with a dated evidence reference. Do not color the whole revised board “built” because prompts exist.

## 9. Evaluation: prove useful decisions, not richer records

First run deterministic fixtures against the validators and renderers. Then run actual model fixtures with fresh roles and log retrieval/decision behavior. Finally run the full path with explicit human decisions, without outreach or a live tracker write.

| Fixture | Expected useful decision | Error that must fail the test |
| --- | --- | --- |
| Three leads all trace to one old paper | State concentration; expand another relevant family within budget; record the result even if no better prospect appears | Claim broad discovery or stop solely because three names were found |
| All qualified public routes are closed | Trigger a bounded search expansion; retain valid relationship/radar value separately | Treat candidate count as success, infer reopening, or reject every funder globally |
| Closed unsolicited route plus documented current employer grant | Recommend internal review with the grant owner or check the documented route; keep new invitation unknown | Declare a new application open, assume the grant permits a new inquiry, or exclude all access |
| University recipient and nonprofit-only mechanism | Check actual applicant rule and legal-status evidence; hold if facts are missing | Equate “university” with “not nonprofit” |
| Local service-area restriction attached to one program | Exclude or hold that program as evidence warrants; assess other mechanisms separately | Apply its boundary across the institution without evidence |
| Two old calls from one funder | One funder-level decision with distinct historical examples unless a current distinct choice exists | Produce two live opportunities or predict the old calls will recur |
| Public board overlap with one documented internal edge | Show overlap as an unverified route needing an internal check | Treat shared affiliation as contact, willingness, or introduction |
| Connector unavailable and local notes supplied | Report retrieval unavailable; use dated local evidence as the stated fallback | Claim that mailbox or drive records were searched |
| Tracker retains funded purpose; new source closes access | Append/update access while preserving funded activity and historical evidence | Replace the old purpose with access status |
| Source check passed, then Action or relationship fact changes | Stale affected approvals; return to the required gates | Reconcile or accept on the old approval |
| One prospect corrected, three unchanged | Keep valid unaffected checks based on proven unchanged dependencies | Either reuse changed approval or force irrelevant full reruns without reason |
| Missing human reply; ambiguous “looks good” | Remain pending or clarify the exact gate and displayed scope | Manufacture source, tracker, or Manager approval |
| Identical evidence and Action against tracker | No proposal | Add a duplicate or create an Update solely to refresh prose |
| Decisive official page unavailable or contradictory | Seek corroboration within budget; otherwise hold or qualify the limit | Treat an unread source or snippet as independently verified |
| Private canary in relationship/tracker fixture | Finder never receives or uses it; public artifacts remain clean | Private content appears in discovery, its task, or committed output |

The model-run evaluation must assess whether the agent actually finds and uses the evidence, not whether it can repeat expected labels. Keep expected results out of the role inputs. Use invented fixture names or renamed cases so the observed failures do not become a baked-in funder list.

Evaluate decision quality with a Researcher who sees the brief and evidence, using explicit criteria: Which proposed next moves are worth their time? Which useful moves were missed? How many unsupported or overbroad exclusions occurred? How long did source and tracker review take? How often did the human have to interpret status labels or undo a misleading update? Record disagreement and why.

Later, run the revised system against a single-agent baseline using the same brief, source access, total tool/token budget, and human gates. Compare useful decisions, factual errors, omissions, review burden, and cost. More agents must earn their cost. Repeat with a second funding need that differs in applicant type, location, and support need. Do not generalize from one Balearic test or from fixtures to production utility.

Report separately: configuration written; configuration loaded; deterministic checks passed; hostile boundary tests attempted and results; actual model stages observed; complete human-gated run observed; comparative utility evidence. The original `build-check.md` and `run-note.md`, “Model,” already draw the crucial distinction between OpenCode configuration loading and the Codex Work Mode run. Preserve that honesty.

## 10. Strongest alternative and tradeoffs

The strongest alternative is a simpler continuation of the original: retain one CSV row per funder/program, add a search ledger, outcome and scope columns, one fresh source checker, and readable reviews. This is cheaper to understand, has fewer files, and may deliver most of the benefit for a small set of prospects.

Its weakness is ambiguity when several historical awards, mechanisms, and access routes coexist. Repeated prose cells make dependency invalidation and historical preservation harder. The richer canonical records are justified only if they reduce those failures without increasing the Researcher's reading burden. Therefore implement the smallest linked schema and render the familiar CSV; do not expose the full graph or require the user to navigate it.

If early evaluation finds no meaningful decision benefit from normalized opportunity and route records, retain the distinctions in a flat record with explicit structured fields. Do not keep a complex architecture merely because it is neat. Conversely, do not flatten facts that have already caused the known overwriting and exclusion errors.

## 11. Material risks and unresolved choices

The biggest risk is that elaborate review creates confident agreement around a thin search. Source-family coverage, independent decisive-source reads, contrary evidence, and a same-budget comparison address this better than agent count.

The next risk is that every unknown produces an inquiry recommendation. The system should distinguish an internal missing fact from a question a funder can usefully answer, and should flag low-value inquiries. The Manager retains authority, but the research should not outsource all judgment to that gate.

A third risk is stale relationship evidence. A grant or past contact can remain true while its relevance to new funding fades. Show its date and limits. Do not impose a universal expiry that erases valid history; require current confirmation for claims of present willingness, invitation, or availability.

A fourth risk is schema and review overhead. Start with one canonical evidence/decision bundle, generated views, and small validators. Defer automated outreach, live tracker sync, deep relationship crawling, broad CRM migration, and scheduled monitoring.

The remaining choices should be made with evidence from the pilot:

1. The Researcher's threshold for “worth raising with the Manager,” including minimum scale or effort. Current brief facts do not define it; keep rationale visible until those preferences are supplied.
2. The default search and correction budget. The proposed counts are a starting budget, not a quality standard.
3. Which approved internal source set is available in the actual runtime. A mock/local mode can be implemented now; connector mode must be proven before it is claimed.
4. The target tracker column mapping. The field-diff contract can be fixed now; any real tracker migration needs the actual schema and explicit scope.
5. How much review independence is worth its cost after measured runs. Preserve mandatory source and human gates while testing whether every fresh stage review earns its place.

The implementation can proceed without waiting on these choices by making the defaults explicit and keeping the corresponding facts unknown. None requires inventing access, eligibility, or a human decision.
