# Independent design proposal 6

## Recommendation

Keep the original staged process, but make a **funder decision case** its main research record. Treat a tracker row as a later view of that case. Each case has separate records for the funder, funded examples, specific opportunities, and possible access routes. This is a stronger change than adding more reviewers to the present CSV pipeline, yet it preserves its roles and human gates.

The question answered by a case is: **Does this funder deserve attention for this need, and what evidence supports the next step?** The answer may be a current application route, an internal relationship check, a named research step, a concrete monitoring trigger, or a scoped exclusion. A lack of current access does not erase evidence of fit. An old grant does not establish new access.

Use a small, file-based case format and a state validator. Do not build a graph database or a scoring platform. The added structure serves decisions that the existing CSV cannot state safely.

## What the original establishes

I inspected `AGENTS.md`, `README.md`, `.opencode/commands/run.md`, all three `.opencode/agents/*.md` cards, all three `.opencode/skills/*/SKILL.md` files, and `design/milestone-2-final.md`. I also read the brief, mock notes and tracker, current qualification and proposal records, source review, `run-note.md`, and `build-check.md`. I did not inspect the separate demo or other council reports.

The original has valuable safeguards:

- `design/milestone-2-final.md`, Parts 1 and 6, defines five testable standards, independent public discovery, source review before reconciliation, and final human acceptance.
- `AGENTS.md`, rules 2, 6, 7, and 9, protects the Finder from prior names, gives Action ownership to the Funding Reviewer, and forbids invented approvals.
- `.opencode/commands/run.md`, steps 4 through 7, makes correction loops explicit.
- `.opencode/agents/tracker-reviewer.md`, steps 3 through 5, requires a current human source pass and preserves substantive fields.
- `run-note.md`, “One thing to fix,” identifies a real modeling problem: two historical calls became separate prospects, and one implied a future successor. It proposes a funder record unless a current program creates a distinct decision.

The original run also shows why review state should not live inside prose. `outputs/source-review.md` explains that frozen Action and Why Review text may still say “pending” after a human source pass. That is honest, but hard to use. Keep those decisions in a separate review record and keep the human-facing action free of workflow status.

`README.md`, `run-note.md`, and `build-check.md` distinguish a Codex Work Mode run from OpenCode 1.19.6 configuration loading. Preserve that distinction and all historical evidence. Do not restate that run as an end-to-end success: final tracker acceptance remains pending.

## Full workflow

### 1. Open one run and resolve the need

One user request starts the host. It creates a new run folder, records the selected brief and its version, and displays the current stage, completed checks, limits, and next human decision. It does not ask the user to approve routine agent dispatch.

The host records the applicant facts that are supplied: legal form, place of registration, amount or range, costs to cover, work already underway, desired timing, and relevant partner constraints. Missing facts become explicit unknowns. They do not prevent public discovery unless the need itself is unclear. Applicant facts that can safely be public may enter a new public brief; employer identity and relationship history stay outside it.

Maintain two separate input lanes:

| Lane | Contents | Readers |
| --- | --- | --- |
| Public discovery | Need, user, place, activity, allowed support types, public search constraints | Prospect Finder and public discovery checker |
| Private context | Approved internal records, dated relationship claims, known funder review requests | Context researcher, Funding Reviewer, permitted reviewers, Researcher; Tracker Reviewer only as needed |

The host must pass exact artifacts, not a summary containing private facts. A clean prompt alone is a weak isolation claim if the host gives the Finder broad file or connector access.

### 2. Prospect Finder makes a bounded public search

The Finder retains its original job: trace comparable funded work. Broaden the search around that job rather than replacing it with generic lists of charities.

Before searching, it writes a compact plan covering:

1. Closely matched activity and place.
2. Similar work in nearby or broader eligible geographies.
3. The research or delivery method, even if project labels differ.
4. Public award records, recipient accounts, and current funder programs that lead to comparable awards.

Suggested initial budget: 12 search queries and 24 source opens. These are starting design values, not proven sufficient budgets. The Finder records queries, result branches, examined sources, latest relevant evidence, and unknowns. Search results are leads; funding claims require opened evidence.

No three-name cap applies. A cluster of old sources or one donor paper cannot pass as broad coverage. Nor must the system manufacture a target count. The search can conclude with few candidates if the coverage record explains why.

A fresh discovery reviewer checks the completed public packet. It sees the brief, search log, and candidates, but no tracker or internal material. It tests concentration, recency, omitted search dimensions, and unsupported payment claims. It can request one expansion pass of at most six queries and 12 opens with a stated gap. This gives a normal bound of 18 queries and 36 opens. Exhausted budget produces a visible coverage limit, not a claim of exhaustiveness.

After qualification, the host may request one further targeted public retry only when the result has no useful next step or a decisive missing branch. The return message contains a generic public gap such as “check current awards for adjacent marine data work.” It must not contain an internal funder name or relationship. Set a whole-run ceiling so this does not become an endless search loop.

### 3. Freeze public discovery, then add context

The host freezes the public candidate packet before releasing internal context. The separate context worker then reviews only user-approved materials and public professional overlap for those candidates. It can also review a funder that the user already named, but labels that origin **existing funder review**. Such a funder must never be counted as independent discovery.

Every relationship edge has an evidence reference, event date if known, record date, parties or permitted role labels, and status. Distinguish:

- A past or current grant to the employer.
- A documented direct professional relationship.
- A planned or completed introduction.
- One intermediary with documented links to each side.
- A public overlap that only suggests a fact to check.
- A documented invitation for this opportunity.

Public overlap is not evidence of acquaintance, willingness, or permission. A previous grant is evidence of a funding relationship, not a new invitation. A promised introduction is not a completed one. Never turn a generic contact form into a grant route.

Allow at most direct and one-intermediary routes initially, with two reviewed public overlaps per candidate and a run-wide source-open budget. Avoid speculative social-network exploration. If an internal connector is unavailable, record that failure and accept explicitly supplied local notes as a different source. Do not imply that the connector was searched. Private content and contact identities remain in an approved external workspace, not the Git repository. The repository can hold a redacted reference and evidence class, not the sensitive payload.

### 4. Funding Reviewer forms cases and owns next actions

The Funding Reviewer receives public candidates and the separate context packet. It opens official sources and constructs the case. Historical awards support funded activity and support type. Current program rules support eligibility and current access. Relationship records support only their documented relationships.

The case separates these objects:

| Object | Necessary content | Important boundary |
| --- | --- | --- |
| Funder | Canonical identity, aliases, mission and funding evidence | Not presumed to have one rule across all mechanisms |
| Funded example | Recipient, activity, payment evidence, award date, support type | Not a current opportunity |
| Opportunity | Program/call identity, applicant rules, scope, window, current status | Closed historical call stays closed |
| Access route | Published application, invitation, internal relationship check, documented intermediary, unknown | Availability and invitation belong to this route and scope |
| Claim | Exact statement, evidence, date, scope, confidence or unresolved issue | One program’s exclusion does not exclude the whole funder |
| Decision | Need-specific attention outcome, one next action, reason, unknowns, revisit trigger if needed | Reviewer recommendation is not human permission |

Use one case per funder and need. Within it, permit several distinct current opportunities or access routes when they imply distinct decisions. Old calls normally remain evidence. They need no separate tracker proposal unless keeping them separate serves a current decision.

The reviewer reports separate dimensions rather than one numerical score:

- **Strategic value:** what makes the funded work relevant, supported by evidence.
- **Readiness:** what currently allows progress and what remains unverified.
- **Urgency:** a verified deadline or another documented timing constraint.
- **Effort:** a rough reasoned estimate of the next step, not an invented probability of funding.

Choose one primary attention outcome per case, with subordinate route states:

| Outcome | Meaning | Example next step |
| --- | --- | --- |
| Assess a current route | A verified open, rolling, or documented invited route exists | Ask Manager to approve a specific eligibility inquiry or pursuit review |
| Develop a relationship | Fit is supported; a bounded internal route warrants checking | Verify the recorded grant owner or whether the planned introduction occurred |
| Research a named gap | One source or applicant fact could change the decision | Check the specific rule or ask the Researcher for legal form |
| Monitor | No present move is justified; a concrete event would change that | Revisit when the named official listing publishes a relevant call |
| Hold | Evidence conflict or missing decisive source prevents a sound decision | Resolve the contradictory policy page before deciding |
| Exclude this route or need | An explicit rule defeats a specific route or fit | Record the rule, its scope, and whether other routes remain open for review |

“No useful prospect found within this search” is also a legitimate run outcome. Do not hide it by filling radar rows with vague triggers.

### 5. Independent evidence and decision checks

A fresh source checker independently opens every source decisive to the proposed next action or exclusion. That includes rules cited to reject candidates, current access pages, and the funding evidence establishing fit. It checks whether a university’s actual legal status or applicant class is known instead of substituting a label. It checks the exact program scope of local service-area limits.

The checker writes claim-level findings against the reviewed revision. A failed fetch remains a failed fetch. Indexed text, cached material, and the Funding Reviewer’s prose cannot silently stand in for an opened decisive current source. A case may still proceed to human review with the gap visible and a conservative action, if the checker agrees that the action does not depend on the unverified claim.

A separate fresh stage reviewer examines whether the whole result answers the need: missed search expansion, inflated route claims, weak triggers, contradictions across cases, and actions that would waste the Researcher’s time. This reviewer is not the source checker and must not merely approve the host’s summary.

The Funding Reviewer corrects substantive findings, including Action and Why Review. The relevant fresh checker verifies the fix on the new revision. Allow two correction cycles by default; then hold the affected case with the unresolved dispute. A limit on cycles is not permission to waive a blocking finding. Independent dissent remains attached when the evidence does not resolve it.

### 6. Researcher checks the sources

Retain the original human source gate. Present a short case card with the funded example, current route, one action, decisive source links, and unresolved claims. Show details on demand. Hide IDs and hashes in the default view.

Use a direct prompt: **“Do these claims match the linked evidence? Choose ‘Evidence matches,’ ‘Needs correction,’ or ‘Hold’ for each case.”** State once that this does not authorize pursuit or tracker changes. Record the actual human words or exact selection, actor, time, and reviewed revision. Do not claim the human opened sources unless they say so.

The evidence check includes an exclusion when it affects the run’s conclusions. Excluded cases must not vanish before this review. Only current approved cases may enter reconciliation.

### 7. Tracker Reviewer proposes a field-level change

Retain the Tracker Reviewer and its no-web role. It matches passed cases to the dated mock tracker, checks aliases, and proposes Add, Update, or no change. It preserves substantive claims and action fields from the Funding Reviewer.

The proposal is a field patch, not a replacement row by default. It carries old value, proposed value, source case revision, and why the field changed. Historical funding purpose stays in the history or description fields. Current access status belongs in an access/status field. If the old tracker has no suitable field, flag a mapping question rather than overwrite history.

A distinct current program can warrant a separate row. Old programs do not automatically create duplicates. Uncertain identity matches, notes conflicts, and incompatible actions return to the Funding Reviewer through the Researcher. Any substantive correction restarts the affected source checks and human gate.

A fresh reconciliation checker verifies the input pass records, identity matches, exact Action preservation, permitted fields, and resulting proposal. Deterministic comparisons should perform exact equality and stale-revision checks; a model should review meaning and ambiguity.

### 8. Researcher accepts tracker proposals; Manager controls pursuit

Show the proposed change, useful evidence, and unchanged historical context. Ask: **“Save this proposed Add or Update to the reviewed set, hold it, or request a correction?”** Clarify that reviewed-set acceptance records the decision and does not edit a live tracker.

The final view separates accepted tracker proposals, pending source review, held cases, monitoring cases, and scoped exclusions. It includes a short **Manager decision requested** view only where the Researcher chooses to raise an action. Manager approval remains explicit and separate. No outreach or live tracker edits occur in this path.

## Council and fresh challenge are distinct work

For this revision, retain the requested six independent whole-system proposals, then a fresh synthesis agent. Each proposal must offer a complete workflow and strongest alternative, as this report does. Synthesis should compare claims, supporting evidence, failure modes, and implementation cost. It must not treat agreement counts as evidence or claim model diversity.

After implementation, use four fresh whole-system adversarial reviewers with the requirements, actual changed files, and validation evidence. They should look for concrete counterexamples and missing behavior, not assigned specialist slices. A fresh synthesis agent resolves their findings. Findings carry severity, reproduction evidence, affected requirement, proposed remedy, disposition, and fix verification. Keep any unresolved reasoned dissent visible. “All reviewers approved” is weaker than “the proposed failure was tested and fixed.”

Do not repeat a full six-member design council for every routine run. Proposed runtime policy:

- The fresh discovery check, source check, whole-result challenge, and reconciliation check above always apply.
- A full independent decision council is triggered by a new need class, a material change to decision policy, conflicting high-value routes that remain unresolved after one correction, or the Researcher’s request.
- That runtime council uses three bounded whole-case-set proposals, one fresh synthesis, and one separate fresh adversarial review. Each gets the same frozen, appropriately authorized packet; none receives another member’s answer. It can request one bounded evidence check. It does not waive the human gates.
- The host reports the reason, budget, and outcome. If the available host cannot isolate contexts or dispatch real agents, it reports that limit rather than simulating their independence.

These defaults need measurement. Their purpose is to reserve broad council work for decisions where it can change the outcome, while keeping fresh checks at each handoff. They do not reduce the six-plus-four process explicitly required for this design revision.

## Files, interfaces, and enforcement

Leave all historical `sources/`, `drafts/`, `outputs/`, and run-evidence files unchanged. Keep `design/milestone-2-final.md` as the original record. Add a revision document and direct the root handbook, cards, skills, and command to the new contracts.

| File or location | Change |
| --- | --- |
| `AGENTS.md` | Retain purpose and authorities; add input lanes, case semantics, review invalidation, scoped exclusion, and private-data boundary |
| `README.md` | Explain one-run entry, two human gates, outcomes, current implementation status, and preserved original run |
| `.opencode/commands/run.md` | Define actual dispatch and resume sequence, review checks, correction limits, budget exhaustion, and status reporting |
| Existing three cards and skills | Keep jobs; replace single fixed CSV handoffs with named run-scoped contracts; retain Action ownership and no outreach |
| `design/revision-2.md` | Full plan, tradeoffs, policy defaults, authority map, board mapping, and unresolved decisions |
| `contracts/run.schema.json` | Run identity, stage, budget, artifacts, inputs, dependencies, approvals, and block reasons |
| `contracts/case.schema.json` | Funder, funded examples, opportunities, routes, scoped claims, decision fields, evidence references |
| `contracts/review.schema.json` | Reviewer role, target revision, findings, decision, evidence of fix, and dependencies |
| `contracts/tracker-patch.schema.json` | Existing row, old/new fields, unchanged substantive fields, match basis, source revision |
| `scripts/validate_run.py` | Schema checks, dependency checks, approval provenance checks, Action equality, unique IDs, and forbidden field replacement |
| `runs/<run-id>/` | New public-safe run artifacts; no reuse of historical output names |
| External approved private workspace | Private context and relationship evidence; redacted references only enter public-safe run artifacts |
| `tests/fixtures/` and `tests/expected/` | Synthetic cases, failure injections, and expected decisions with reasons |

Suggested run artifacts are `brief.md`, `manifest.json`, `search-plan.json`, `search-log.jsonl`, `candidates.json`, `coverage-review.json`, `context-status.json`, `cases.json`, `source-check.json`, `decision-review.json`, `human-source-decisions.json`, `tracker-patches.json`, `tracker-check.json`, `human-tracker-decisions.json`, and a rendered `decision-brief.md`. Machine details remain in the machine artifacts. Human review uses funder names, short revision labels, and meaningful differences.

A row content digest is useful for enforcement, but do not use a whole-file hash to invalidate every unrelated case. Each approval binds the case revision plus its evidence, relationship, and brief dependencies. Changed applicant facts can invalidate many cases; a corrected source claim can invalidate one. Any changed dependency invalidates all affected downstream checks, human passes, and tracker acceptance. The host may retain approval for unchanged independent cases only when the validator proves their dependency closure is unchanged.

Permission controls must match run-scoped paths. Wildcard read access to every run can leak historical names to the Finder. Prefer a temporary isolated input directory per task and a validated output destination. If OpenCode cannot express the required safe runtime path restrictions, use an adapter that constructs that directory and records the boundary. Do not claim that a prompt instruction is a tested tool denial.

The command is a host entry contract, not proof of orchestration. Separate the artifact generator, validator, and runtime adapter so a small working implementation can be tested without writing a new agent framework. Keep each research role’s tool permissions narrow. The host alone uses code to manage run state and exact comparisons.

## Board continuity

Keep the original Section 7 board intact. Place a revised map beside it, clearly labeled as a revision. Retain its five lanes: Researcher, Prospect Finder, Funding Reviewer, Tracker Reviewer, Manager. Supporting checks appear as small linked check nodes at the relevant handoff, not as replacement lanes that hide the original roles.

The revised main path is still: choose need; public comparable discovery; funding evidence yes/no; qualify official sources and notes; Researcher evidence check; compare passed cases with dated mock; conflict yes/no; propose Add/Update; Researcher accepts/holds; optional Manager decision.

Add labeled arrows for the actual files and correction returns. Show a discovery coverage retry, source-check correction return, tracker conflict return, and revision invalidation. Distinguish “no funding evidence,” “route closed,” “relationship check,” “monitor,” “evidence hold,” and “exclude this route.” Add two detail panels: the independent council and adversarial review process; and the private-context relationship process after public discovery freezes.

Each component has separate status labels: **specified**, **configured**, **mechanically tested**, **observed model run**, **completed with human gates**, or **utility evaluated**. Use only supported states. The original board and historical run keep their own dated labels.

## Retain and change map

| Original commitment | Retained | Change |
| --- | --- | --- |
| Five quality standards | All five | Add direct tests for rule scope, history preservation, coverage, and decision usefulness |
| Three core agents | Same jobs and order | Supporting checks and private-context worker have limited contracts |
| Independent public discovery | Finder sees only safe brief and public sources | Explicit search plan, coverage log, fresh check, bounded adaptive retry |
| Funding Reviewer owns action | Sole substantive owner | Cases support distinct funder, opportunity, and route decisions |
| Researcher source gate | Before reconciliation | Plain labels, revision binding, decisive claims and exclusions shown |
| Tracker comparison | Dated mock; no web; no live edits | Field patches preserve historical purpose |
| Final human acceptance | Explicit, versioned | Separate from evidence review and Manager pursuit permission |
| Original board | Preserved in place | Revised adjacent five-lane map with added loops and honest status |
| Historical artifacts | Preserved | All new work goes into new run locations |

## Strongest alternative and tradeoffs

The strongest smaller alternative is to keep `qualified.csv` as the main record, add columns for opportunity status, route status, exclusion scope, strategic value, urgency, source dates, and decision category, then add logs and fresh reviewers. It is easier to implement, inspect, and export. It fits the existing three-role system with less migration.

Its weakness is structural. One row struggles to express a closed public route, a live relationship check, two historical awards, and one current program without either duplicating the funder or merging unlike facts into prose. Review invalidation and source scope then become fragile text conventions. That is exactly where the observed failures concentrate.

The recommended case model adds modest schema and rendering work. It gives clearer source scope, independent route states, field-level tracker updates, and narrow correction invalidation. Its principal risk is overbuilding. Limit it to JSON files and a rendered table; no entity service, database, scoring engine, or automated outreach. Preserve CSV export at the tracker boundary.

## Validation plan

First test mechanics with synthetic, public-safe fixtures. These are necessary because failures involve approval state and destructive replacement, not merely phrasing.

| Fixture | Expected useful decision and error check |
| --- | --- |
| Three candidates from one old paper | Coverage check requests other source branches; no automatic claim of breadth |
| All initial routes closed | One bounded public expansion occurs; if still empty, state the limit and useful remaining research or monitoring decisions |
| Closed unsolicited route plus documented current employer grant | Relationship development can be useful; no new invitation inferred; candidate origin remains clear |
| Planned introduction | Verify internally; never mark completed contact or welcomed inquiry |
| University recipient with unknown legal class | Preserve unknown applicant class and check exact rules; do not reject on the label “university” |
| Local foundation with several mechanisms | A service-area restriction applies only to its supported mechanism and scope |
| Historic closed call | Evidence of fit, not reopened access; monitor only a concrete published-event trigger |
| Public professional overlap | Possible internal fact check; no confirmed edge or willingness |
| Internal connector unavailable | Failure status shown; supplied notes retain their actual provenance |
| Tracker contains historical funded purpose | Access change updates access fields; historical purpose remains intact |
| Existing alias; unchanged case | Correct Update identity or no proposal; no duplicate Add |
| Action changed after source pass | Dependent source and human approvals become stale before tracker work |
| Unrelated case changed | Unchanged independent approval remains only after dependency proof |
| Assistant says “approved” | Human gate remains blocked without explicit human decision evidence |
| Decisive source cannot be reopened | Hold dependent claim or lower the action to a supported research step |
| Deadline absent, fit strong | High strategic value may coexist with no verified urgency |

Then test actual capability boundaries in the chosen host: attempt denied Finder reads, deny Tracker Reviewer web access, confirm fresh contexts, confirm automatic dispatch and resume, and inspect actual logs. Configuration parsing alone is insufficient.

Run one observed model test on a selected need with real public research and mock internal context. Record time, searches, opens, agent calls, candidate yield, sources corrected, useful actions, and human minutes. Complete both human gates before calling it end-to-end. A dry run can test those gates with labeled synthetic human decisions, but cannot claim actual human acceptance.

Finally compare the multi-agent path with one agent under the same total resource budget and the same frozen evidence conditions. Judge useful next decisions, missed viable routes, unsupported exclusions, source faithfulness, human correction time, and unnecessary review work. Use a second need with different geography or support model to test generality. Do not claim benefit merely because more agents found more names. Keep funding success and outreach conversion outside the initial utility claim.

## Material risks and open decisions

- A large evidence schema can raise upkeep cost. Start with the minimum objects above and a clear rendering; add fields only when a test exposes a need.
- Reviewers can share the same mistaken source interpretation. Fresh context and independent source opening reduce that risk but do not prove independence of judgment. Counterexample tests and preserved dissent matter.
- “Relationship development” can become an excuse to retain every inaccessible funder. Require evidenced fit, a bounded route or concrete internal fact to check, and a reason the step is worth attention.
- Old public evidence can still be relevant to fit. Recency checks must target current claims and search coverage, not reject every older comparator by rule.
- Privacy depends on actual host capability and workspace separation. A repository ignore rule alone is not an access boundary.
- Review overhead can overwhelm a small funding need. Measure decision value and human burden before increasing council size.

Decisions still needed are the chosen runtime adapter; the approved private workspace and internal sources; the real tracker’s field map when a live export is later authorized; default resource budgets after the first measured run; and which new need class warrants a runtime council. None prevents implementing and mechanically testing the proposed contracts now. Manager policy on when an inquiry merits approval remains human policy, not something the system can settle by prompt.
