# Independent design proposal 2

## Recommendation

Keep the three core agents and two human gates. Add a bounded discovery review, a separate context pass, and fresh checks of source claims and tracker proposals. Build around a case-specific decision record, not a flat list of funders. Each decision should answer: what is worth attention, which next step is supported, what is still unknown, and who must decide.

The main failure to prevent is a plausible but wrong next step. More names, more agents, or more citations do not prevent that on their own. A strong funder can have no open call. A closed call can coexist with a documented relationship worth checking. A current grant can establish a relationship without granting permission for another request. An existing tracker description can contain valuable funding evidence that must survive an access-status update.

This proposal is a design, not a claim that the revised system has run. I inspected the original files only. I did not inspect another council report or the separate demo.

## What the original already gets right

The following should remain visible in the revised system:

- One Researcher-selected need starts the run. Public discovery receives the brief without tracker or relationship context.
- Prospect Finder traces comparable funded work. Funding Reviewer qualifies it and owns Action and Why Review. Tracker Reviewer proposes changes and cannot alter those substantive fields.
- Official funding evidence is distinct from a partner label. Project support does not establish flexible support.
- Unknowns remain unknown. A project period is not an application window.
- Researcher source review precedes reconciliation. Final tracker acceptance remains a separate Researcher decision. Manager approval is required before inquiry or pursuit.
- Failed checks return to the owner for correction. Unchanged tracker rows produce no proposal.

These commitments appear in `AGENTS.md` rules 2–9, all three agent cards, `design/milestone-2-final.md` Part 1 standards, Part 2, and the three Part 3 skills. The original standards should remain acceptance criteria, with more specific checks added beneath them.

The original run also demonstrated useful care: its `run-note.md` and `run-events.md` distinguish Codex execution from OpenCode configuration loading and preserve the changed Biodiversidad row as pending. Retain that honesty. Do not rewrite the old artifacts to make the new design look previously tested.

## Model the decision before the workflow

Use separate records for the following concepts. JSON can be the canonical interchange; keep CSV as a human-friendly export.

| Record | Meaning | Required distinctions |
| --- | --- | --- |
| Funder | The funding organization | Stable identity and aliases; no implied active call |
| Funding evidence | A documented award or funded activity | Recipient, activity, support type, amount if supported, award/project dates, sources; not current access |
| Opportunity | A specific program or call | Mechanism, cycle if known, eligibility scope, verified access state, terms and dates; historic calls stay historic |
| Route | A possible way to reach the relevant funding decision | Public application, published inquiry, invitation, direct relationship, one-intermediary route, or unknown; route usability is separately evidenced |
| Claim | A proposition used in the decision | Source, locator, retrieval date, scope, fact/inference/unknown, and verification status |
| Decision | A recommendation for this funding need | Funder plus optional opportunity and route references, fit, unknowns, strategic value, urgency, outcome, Action, Why Review |

A tracker view should usually show one funder-level decision. Create a separate program decision when a verified program creates a distinct choice, application route, eligibility question, or deadline. Two old awards from different mechanisms can support one funder decision without becoming two purported opportunities. Keep their terms separate in the evidence records. This directly resolves the ambiguity described in `run-note.md` under “One thing to fix,” without abandoning Part 1 standard 3.

Do not reduce priority to a single invented score. Show strategic value, evidence strength, access confidence, likely effort if known, and urgency separately. A deadline can make an otherwise weak prospect urgent without making it valuable. Strong fit and a useful relationship can deserve attention without any immediate deadline.

Use explicit outcomes:

| Outcome | Evidence required | Example next move |
| --- | --- | --- |
| Current opportunity to assess | Current official open/rolling terms and plausible applicable fit | Prepare the eligibility/cost questions needed before a manager pursuit decision |
| Inquiry worth manager review | Verified comparable support, a usable published inquiry route, no demonstrated applicable exclusion, and a specific unresolved question | Ask the Manager whether to approve that inquiry |
| Relationship development | Documented relevant direct/one-intermediary route or a precise internal fact to check | Check internally whether the grant contact or planned introduction is still usable |
| Radar | Useful funding evidence, but no justified current move | Revisit a named official source when a stated event occurs, with a dated fallback review |
| Research hold | A decisive claim is missing, contradictory, stale, or inaccessible | Resolve the named fact from the named source or person before deciding |
| Exclude this route or opportunity | Verified applicable exclusion, checked against known applicant and work facts | Set aside the named mechanism for this need; preserve the reason and evidence |

A funder-wide exclusion needs funder-wide evidence. A local service area on one grant scheme cannot silently exclude every scheme. If applicant legal status is unknown, the result is an unresolved eligibility question, not a finding that the applicant fails. A university's eligibility must be checked under the actual rule and entity facts; institution type alone is not a finding that it is outside every nonprofit category.

A closed unsolicited route is one route state. It does not establish that no relationship route exists. Conversely, a relationship cannot waive published restrictions or create a new invitation. Record both facts without forcing them into one binary eligible/ineligible field.

## Complete run plan

### 1. Start and establish boundaries

A request to run a named brief is enough to start. The host creates a new run manifest, copies or references the chosen public-safe brief, records the date and budget, checks tool availability, and shows the current stage. Do not ask the Researcher to repeat an already explicit choice.

The intake captures the work, beneficiaries, place, costs, requested support type, timing, and applicant facts known to the Researcher. Missing amount or legal status should narrow the confidence of later recommendations rather than halt useful discovery. Ask only when a missing fact blocks the next required decision.

Identify whether relationship context is absent, supplied as a mock, supplied as local notes, or available through a user-approved source. Record that status. The host must not claim it searched internal records when a connector was unavailable. A user statement such as “this foundation just gave our employer a grant” should become an attributed context fact for later review, with its event date or date uncertainty, rather than vanish because it was not in a fixture.

Keep real private context outside the repository. Pass the Finder only the public brief and its public instructions in a fresh context. If the host cannot restrict file/tool access, say the separation is instruction-based. Do not describe a clean task prompt as a tested sandbox.

### 2. Public discovery with a coverage plan

Prospect Finder searches independently from the selected need. Require a small coverage ledger covering activity, geography, recipient/applicant analogues, and support type. Search across independent source origins: official award/program records, recipient/project accounts, and other credible leads that can be traced to funding evidence. An old paper can be useful, but it cannot be the entire search strategy.

A proposed initial budget is eight search formulations and twenty source opens, with the same amount reserved for one adaptive expansion. Treat these as configurable starting limits for evaluation, not validated optimal counts. Do not require a target number of names. Preserve a historical comparator when useful, and seek recent funding/access evidence separately. Record publication/event dates and retrieval dates rather than imposing one crude age cutoff.

For each lead, record the comparable activity, recipient, funding link, source origin, and why the lead fits the need. Keep unverified leads in a clearly separate research queue. They must not become qualified funders because a result page listed their logo.

A fresh discovery reviewer checks the ledger and candidate set for concentrated origins, stale-only evidence, missing search axes, narrow keyword choices, and unsupported funding attribution. The reviewer sees no tracker or relationship material. It returns specific gaps and reasons, not “find five more.”

Use the reserved expansion when coverage is weak or later public qualification leaves no credible current route and substantial search gaps remain. Retry from missing search axes or other public evidence. Do not send private relationship findings, internal names, or tracker outcomes back to the Finder. Public qualification feedback must use an allowlisted, public-only handoff.

Stop when the budget is exhausted, the main gaps have been tested with little useful new evidence, or the coverage reviewer accepts the scoped search. Report what remains unsearched. None of these conditions proves completeness.

### 3. Add context after independent discovery

Freeze and record the independent discovery output before opening internal context. A Context Mapper then looks only for evidence relevant to the discovered candidates, plus any funders the user explicitly asked to review. Label the latter “existing-funder review”; do not count them as discoveries.

Initially permit documented direct and one-intermediary routes only. Approved internal records may establish a grant, completed contact, a planned introduction, or a relationship owner. Public professional sources may establish a board role, employment role, named collaboration, or other overlap. Each edge records its endpoints, evidence, event date if known, observed date, source type, and status.

Use distinct statuses for planned introduction, completed introduction, documented past contact, current grant relationship, public professional overlap, and explicit invitation. “Same board” is an overlap, not proof these people know one another or will introduce the applicant. A grant relationship is not a new solicitation invitation. Unknown willingness remains unknown.

Search scope comes from the approved source list and named candidate organizations. Do not expand into unrestricted contact mining. Store real names, raw records, private links, and email addresses only in the private run area. Public-safe exports can use role labels and evidence references. If a required record cannot be accessed, return a concrete internal check; do not simulate retrieval. Local notes are a valid stated fallback.

A separate Context Mapper is useful because it makes the discovery barrier and retrieval status legible. It need not become a large relationship intelligence product. It can initially consume supplied notes only, with connector retrieval marked proposed until implemented and tested.

### 4. Qualification and a fresh evidence check

Funding Reviewer receives completed candidates, the brief, public evidence, and the scoped context packet, but no tracker. It writes each case-specific decision and its Action and Why Review. Every decisive claim should have a source reference next to the claim. Keep workflow status out of Action text so “pending source check” does not persist inside an accepted action.

A fresh Source Checker independently opens the decisive official sources, including those used to exclude a route. It checks funding attribution, support type, applicable eligibility scope, current access, deadline versus project dates, and the distinction between source facts and analyst inference. It checks relationship claims against their approved evidence basis within the private boundary, or explicitly records that a human must resolve an inaccessible internal claim.

Search snippets, cached text, or a previous agent's quotation can locate a source; they do not establish that a current official page was opened. When retrieval fails, report exactly what could and could not be verified. A historical source can still support a historical claim.

The check must also ask whether the proposed Action follows from the evidence and whether an exclusion has been scoped too broadly. This is a full qualification review, not a citation count. It should be given the brief and full decision set, not only a coordinator summary.

Return defects to Funding Reviewer. On revision, the fresh checker reopens the changed decisive sources and verifies the fix. Limit each stage to two correction attempts by default; then hold the affected records with the unresolved finding. Unaffected records may advance. Never resolve a persistent disagreement by majority vote.

### 5. Researcher source gate

Show a concise decision card for each record: funder, supported activity, current route, suggested next step, decisive sources, unresolved facts, and any exclusion or hold reason. A detail panel can show the full claim ledger.

Ask: “Does this record describe these sources faithfully? Confirm source accuracy, request these fixes, or hold it.” Explain that this confirms the record, not eligibility or permission to contact the funder. The Researcher retains the original responsibility to check sources. The agent check makes this work easier; it does not replace it.

Use funder names and short revision labels in the interface. Keep machine digests in the audit artifact. Batch replies are acceptable only when the Researcher explicitly names the displayed records or clearly approves the displayed set. Preserve the exact human reply and its scope. Do not infer approval of omitted rows or claim the person opened every URL merely because they approved a row.

Return corrections to Funding Reviewer, repeat affected checks, and show the changed claims. Source-reviewed exclusions and holds remain in the run summary so a false negative cannot disappear from view just because it is not a proposed tracker addition.

### 6. Reconcile and check the change set

Tracker Reviewer receives only source-approved records at their approved revisions, the dated tracker snapshot, and necessary relationship evidence. It performs entity matching, preserves substantive qualified content, and proposes Add/Update field patches. An uncertain match is a conflict, not a guessed merge.

Updates should show old value, proposed value, and reason for change. Preserve historical funded activity and amounts unless an explicit correction disproves them. Update access in the access field. If a legacy tracker mixes funding purpose and access in one text field, return a request to Funding Reviewer to draft a safe merged replacement, or propose a separate column. Do not let Tracker Reviewer silently compress the old description into “closed to requests.”

Mechanically verify that Action, Why Review, claims, and evidence match approved versions. A fresh stage reviewer checks identity matching, omitted unchanged rows, loss of historical content, stale source approvals, and the meaning of each proposed field change. It must see the actual input rows and proposed patches, not a coordinator description of them.

If tracker context changes the correct recommendation, return that record to Funding Reviewer. The new recommendation needs renewed source checking and the Researcher source gate before another proposal.

### 7. Researcher tracker decision and Manager handoff

The second question is different: “Add or update this record in the proposed tracker set, hold it, or request a correction?” Show what changes and what remains as historical evidence. Record the explicit answer against the exact proposal revision and tracker snapshot. Acceptance does not authorize an inquiry, application, message, or live edit.

Finish with a short attention list grouped by decision outcome, the accepted proposed changes, held questions, and a manager discussion packet where useful. For each proposed inquiry or pursuit, that packet states why it deserves time, the exact question or proposed step, and the unresolved risk. The Manager remains the approval authority. No outreach or live tracker write occurs in this scope.

A run ends honestly at a human gate when the next required decision is missing. The host should show “Waiting for source decisions on these records,” not silently stop or claim completion.

## Review records, dependencies, and boundary checks

Each artifact records run ID, schema version, revision, producer, allowed input manifest, and source retrieval dates. Each review binds to the exact semantic record digest and its evidence/context dependencies. Human-facing labels can be “Funder A, revision 3.”

| Change | Required invalidation |
| --- | --- |
| Funding, access, eligibility, relationship claim, Action, or Why Review changes | Invalidate affected machine review, human source approval, tracker proposal, and final acceptance |
| A shared decisive source or relationship fact changes | Invalidate every dependent decision, including records not directly edited |
| Tracker snapshot changes | Re-run reconciliation and final acceptance; return to qualification if the new context changes substance |
| Identity merge or split changes record scope | Recheck affected qualification, source decisions, and proposals |
| Formatting only changes | Preserve approvals if canonical semantic content and dependencies are identical |
| Unrelated record changes | Preserve unaffected approvals; do not use whole-file hashes to force irrelevant re-review |

Store human decisions separately from assistant verification. Only the host's human-reply path may create a human decision event. If the implementation merely checks a JSON `actor` field, report that as schema validation, not proof of human authorship. Keep attribution, original reply, displayed revision, and interpretation. Ambiguous replies pause that record.

The orchestrator may dispatch, validate, and show state. It must not repair substantive claims in its summary or override a source reviewer. It can transcribe a human decision and record why a reviewer finding was resolved, with supporting evidence. Verification must inspect the revised artifact.

## Concrete, manageable changes

Preserve `sources/`, `drafts/`, `outputs/`, `run-note.md`, `run-events.md`, `build-check.md`, and `design/milestone-2-final.md` as historical evidence. Add a clearly dated revision design beside them. Update root runtime instructions for future runs without rewriting what happened in the first run.

| File or group | Change |
| --- | --- |
| `AGENTS.md` | Define record types, role boundaries, private input isolation, scoped exclusions, review invalidation, and retained human/Manager authorities |
| `README.md` | Explain one-request operation, supported hosts, true current build/test status, new run locations, and the two distinct human questions |
| `.opencode/commands/run.md` | Automatic role dispatch, stage-state reporting, fresh reviews, bounded retries, version checks, and explicit stopping states |
| Existing three cards and skills | Broader discovery ledger; typed qualification and action rules; patch-based reconciliation and history preservation |
| New support cards | Context Mapper; Source Checker; Stage Reviewer, with fresh invocation and narrow permitted inputs per stage |
| `design/revision-v2.md` | Whole workflow, rationale, budgets, outcomes, limits, and unresolved choices |
| `design/review-policy-v2.md` | Development council, runtime review triggers, finding resolution, and dissent handling |
| `schemas/run-v2.schema.json` | Brief, claim, entity/opportunity/route, decision, review, proposal, and state contracts |
| `scripts/validate_run.py` | Deterministic checks for schemas, required evidence, legal transitions, digests, stale approvals, preserved fields, duplicate identities, and update patches |
| `tests/fixtures/v2/` and `tests/test_run_v2.py` | Synthetic regression cases and meaningful failure checks without exposing expected results to Finder |
| `design/board-v2.md` and status ledger | Board specification, file/handoff labels, and evidence for built/tested/proposed badges |

Use new run directories rather than overwriting the first run files. Real private run roots should live outside the repository; commit only sanitized fixtures and safe public artifacts when appropriate. Git ignore rules are a backstop, not the privacy design.

Do not build a large workflow engine first. A thin host dispatcher, typed files, and a validator are enough for an initial revision. The host must invoke actual separate agents. If no task/subagent capability exists, it should report that limitation rather than role-play a multi-agent run. A command prompt that describes dispatch is an implementation of instructions, not proof that dispatch works.

## Whole-task council and adversarial review

For this revision, six independent council members should each receive the same whole task and original evidence, without peer answers. A fresh synthesis agent then compares the proposals, selects an integrated design, documents important alternatives, and states why it accepted or rejected disputed ideas. Counts do not establish quality, and no model diversity should be claimed unless recorded.

After implementation, four fresh adversarial reviewers should each examine the whole revised workflow, artifacts, tests, and likely failure scenarios. They should not be restricted to assigned specialties. Give them the user goal, original standards, implementation, and evidence; do not give them a coordinator summary as their only basis. Then a separate fresh synthesis agent resolves findings by evidence and impact.

Track each material finding with the violated goal, concrete failure example, affected artifact, required correction, owner, and verification evidence. Preserve reasoned dissent where evidence does not settle a design choice. Require verification of fixes in the actual files. Neither a vote nor a coordinator's assertion closes a blocker.

Do not run this full development council on every routine prospect search. Runtime reviews have concrete purposes: discovery coverage, independently checked qualification, and safe reconciliation. Expand to a whole-run fresh challenge when the run introduces a new applicant/need type, material contradictory evidence, a novel relationship route, or repeated failures in a stage. Use fixed budget caps and report unresolved findings when the cap is reached.

## Board design

Keep the original Section 7 board intact. Put the revised board beside it with the same five lanes: Researcher, Prospect Finder, Funding Reviewer, Tracker Reviewer, Manager. Place added checking/context roles as small labeled checks within the relevant lanes or as attached detail panels, not as replacements for the original people.

The main path should show brief selection, discovery plus coverage check, context plus qualification, independent source check, Researcher source decision, reconciliation plus change review, Researcher tracker decision, and optional Manager approval. Label arrows with actual handoff filenames or artifact names. Draw correction arrows back to the owner and the discovery expansion loop back to Finder. Show the separate outcomes for current opportunity, relationship development, radar, hold, and exclusion. Make the Manager gate visibly downstream of a recommendation, not a synonym for source approval.

Use a legend with separate statuses: specified in design, implemented in prompts/config, mechanically checked, observed model execution, complete human-gated run, and utility evaluated. A component may have more than one status; the board must not use a single “done” color for all of them. Show the old first-run evidence as historical, not as a v2 test.

Detail panels should explain the independent council and fresh review process, the direct/one-intermediary relationship model, and the approval invalidation rule. Keep hashes and raw identifiers in linked details, not on the main decision path.

## Strongest alternative

The strongest simpler alternative keeps only the three core agents, gives Funding Reviewer a structured relationship note form, and adds one fresh whole-run reviewer before the first human gate. Deterministic checks handle tracker diffs. This reduces orchestration and context-transfer errors and may be a better long-term choice if evaluation finds no benefit from separate support stages.

Its cost is weaker localization of failure. A reviewer may notice poor discovery only after qualification is complete. Context may be omitted or overloaded inside Funding Reviewer. A single final review may skim excluded prospects or accept a plausible access narrative without rebuilding it from sources. The recommended design pays for separate review checkpoints where those failures arise, but reuses one Stage Reviewer card and avoids a standing multi-agent council per run.

A flat research spreadsheet with strict instructions is not the strongest alternative: it preserves the very ambiguity between past funding, program eligibility, relationship, and current access that caused the observed errors.

## Test plan and useful expected decisions

Start with deterministic synthetic fixtures, then controlled model runs. Do not use successful parser checks as evidence of useful discovery.

| Scenario | Expected useful decision and checks |
| --- | --- |
| All initial leads derive from one old paper | Coverage review flags concentration; bounded expansion searches another axis/source origin; report limits if no better evidence appears |
| Three leads all fail current access | No fixed three-name finish; one budgeted public expansion when gaps remain; no forced replacement names |
| Unsolicited requests closed, current employer grant documented | Preserve closed public route and documented grant relationship; recommend an internal relationship-owner check, not exclusion or assumed invitation |
| Planned introduction only | Record unconfirmed completion; next step checks internally; never claim contact or willingness |
| Shared board membership | Record public overlap; no invented interpersonal edge or introduction willingness |
| Service area belongs to one program | Exclude or hold that mechanism only; do not generalize to other mechanisms without evidence |
| University recipient and nonprofit criterion | Inspect actual criterion/entity facts; unknown remains unknown; no categorical rejection from the word university |
| Old call with future project dates | Historical evidence only; no open-call label and no predicted reopening; radar points to official new-call publication |
| Conflicting or inaccessible current official page | Keep historical evidence if supported; hold the decisive current claim or name the human check; no false successful retrieval |
| Access status changes on an existing tracker row | Preserve historical funding activity and amount; show a field-level access update |
| Tracker alias and two programs | Match aliases carefully; keep truly distinct current decisions separate; uncertain identity becomes a conflict |
| Identical new record | No Add/Update proposal |
| Changed Action after human source approval | Approval becomes stale; no reconciliation or final acceptance until reviewed again |
| Shared source changes two decisions | Both dependent approvals become stale, even if only one record was edited |
| Missing human reply or assistant-only review | Remain waiting; no fabricated source approval, tracker acceptance, or Manager approval |
| Private sentinel in context/tracker | Sentinel absent from Finder payload, public artifacts, logs, and repository output; test real tool denial separately if claimed |
| Connector unavailable | Explicit unavailable status; supplied local note used only with clear provenance; no claim of successful internal search |

Run unit checks for the invariant failures above. Then do a controlled model run on the original need with mock context, logging actual dispatch, input boundaries, source retrieval outcomes, review findings, corrections, time, and costs. Test the human gates with explicit provided fixture decisions; label that as simulated human-gate testing. A real complete run requires the Researcher's actual source and final decisions.

Later compare this revised workflow against a single-agent workflow with the same brief, sources, tools, time/token budget, and withheld expected answers. Have an independent evaluator assess useful next moves, unsupported claims, missed plausible routes, false exclusions, history preservation, and human review effort. Do not judge by candidate count. Repeat on a second funding need that changes geography or applicant constraints, so success is not just overfitting the Balearic case.

## Material risks and unresolved decisions

1. **Review burden can exceed research value.** The two human gates are required, but the source check can be presented in concise cards with explicit batch scope. Measure review time. Do not respond by hiding exclusions or removing evidence.
2. **Structured records can create false precision.** Unknown dates and inferred links must remain first-class states. An identifier or schema does not verify a claim.
3. **A fresh context is not independence of evidence.** Reviewers can still share the same narrow source. Require reopening decisive sources and seeking scoped contradictions, not simply changing agent names.
4. **Access isolation may be weaker than the design.** Test actual host capabilities before claiming enforcement. Do not load private records into shared contexts on the strength of a prompt alone.
5. **Relationship research can spread without helping a decision.** Limit it to approved sources, candidate organizations, and direct/one-intermediary routes until utility justifies expansion.
6. **Caps can stop useful work.** A capped run should provide a useful bounded result and list unresolved search gaps, not certify exhaustion. The initial budget needs empirical calibration.
7. **Manager policy remains provisional.** The original inquiry threshold is explicitly a design rule to test in `design/milestone-2-final.md` Part 3, Skill 2. Keep it provisional until the Manager defines examples and authority limits.

Decisions still needed are the default run budget, supported host for the first real v2 execution, exact safe location for real private inputs, what connector scopes the user wants to permit, and the legacy tracker export shape. None blocks writing the revised design, cards, schemas, validator, fixtures, or board specification. Do not ask for those decisions before making the concrete revision reviewable.
