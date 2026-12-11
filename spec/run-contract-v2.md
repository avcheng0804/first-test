# Run contract, revision 2

This contract applies to new runs. Original sources, drafts, outputs and recorded run evidence remain history. The Python helper uses only the standard library. It prepares packets, ingests host-observed outputs, checks declared dependencies, records attributed replies and renders review views. It does not dispatch models, fetch sources, authenticate people, send messages or write a live tracker. Receipts are host records, not independent proof that an external action occurred.

## State, slots and recovery

A run lives under `work/runs/<name>/`. Six files hold current state: `manifest.json`, `discovery.json`, `cases.json`, `reviews.jsonl`, `human-decisions.jsonl` and `proposals.json`. The manifest contains the public need, dated tracker snapshot, scoped safe context, policy, host capabilities, invocation/effort records, corrections, retirements and council state. Discovery batches append with frozen provenance. Cases are one nested bundle. Review and human events retain their history. Proposals contain active patches, one disposition per processed decision, and obsolete prior results.

Prior JSON states and complete packet/output/receipt records are archived in `revisions/`. `views/` files are generated projections, never another editable source of truth. Run files remain under ignored `work/`; raw private connector dumps are not supported. The host may retrieve authorized primary records and prepare scoped excerpts through [context intake](context-intake-v2.md). Supplied context must be explicitly public-safe or redacted for the authorized worker audience, not published. Workers receive fixed `work/active/<role>/packet.json` and write only `output.json`. They do not read run directories, expected test answers, private accounts or shell tools.

A successful ingest validates its prospective result, writes a recovery journal, commits current files and event streams, archives the invocation, then clears its role slot. If interrupted, commands report the pending commit instead of reading mixed state. Run `recover RUN` to finish that exact journal and slot clear, without redispatch. Rejected attributable work still consumes reported budget and remains in its slot; `abandon RUN ROLE` archives and clears that slot. Resolved paths must remain under allowed roots, including output and report paths. Path checks and packets reduce leakage; they are not OS isolation or proof of permission enforcement.

## Initialize and dispatch

First complete the host intake procedure in [context intake](context-intake-v2.md). The standalone intake helper validates supplied structure, provenance references and packet separation; it does not fetch records or establish source truth. It is a required coordinator procedure, not a new `run_tools.py` initialization gate. Use its exported public brief and context as the inputs below; preserve the intake receipt privately. Existing runs retain their original inputs and decisions.

From the repository root, record the active host's actual capabilities. Do not declare an unavailable capability true:

```json
{"fresh_agents":true,"web":true,"host":"actual host and runtime","enforcement":"instruction-based"}
```

Optional safe context:

```json
{
  "public_safe":true,
  "availability":"supplied",
  "records":[{
    "id":"note-1",
    "statement":"The user reports an existing grant; no new invitation is recorded.",
    "source":"Dated user statement, redacted",
    "observed_at":"2026-12-06",
    "event_date":"unknown",
    "status":"user_reported_grant",
    "limits":"Underlying grant record has not been supplied."
  }]
}
```

Availability is `supplied`, `mock`, `unavailable` or `not_supplied`. An unavailable connector is never reported as successful retrieval. Each original needs identity, attribution, statement, observation date, event date or explicit `unknown`, status and limits. Use stable source IDs and retain withdrawn/corrected originals as explicit records.

```sh
python3 scripts/run_tools.py init work/runs/pilot \
  --brief sources/use-case.md \
  --tracker sources/tracker-mock-2026-11-21.csv --date 2026-11-21 \
  --capabilities work/host-capabilities.json --context work/safe-context.json \
  --need-title 'Balearic monitoring support' --applicant-id applicant-role-1
python3 scripts/run_tools.py prepare work/runs/pilot prospect-finder
```

Omit context when none is supplied. Omit applicant ID when unknown. `--need-title` is optional; otherwise the helper derives a readable title from the brief's first heading or line. The stable need node ID stays separate from this display title. `--fixture` declares a synthetic run; it never establishes actual human completion.

| Role | Authorized content and prerequisite |
| --- | --- |
| `prospect-finder` | Public need, public batches, coverage findings and explicit host-approved public gap projections; no context or tracker |
| `coverage-reviewer` | Full public need, ledger and candidates; requires discovery |
| `context-researcher` | Passed public discovery and safe supplied originals; no tracker |
| `funding-reviewer` | Passed discovery, context originals/extractions, current cases and exact owner correction requests; no general tracker |
| `source-checker` | Actual cases and their necessary original context/extractions; independently checks material factual claims |
| `qualification-reviewer` | Whole need, discovery/case set, current source-check observations and pending owner fixes to verify |
| `tracker-reviewer` | Selected currently passed decisions, only their dependency closures and original identities, necessary safe context, current approvals, dated tracker, prior relevant proposals/corrections |
| `reconciliation-reviewer` | Complete active disposition set and patches, their authorized research and actual dated tracker; includes unchanged records and held conflicts |

`prepare RUN ROLE --decisions d-1,d-2` selects a subset where supported. Tracker preparation without this flag selects current passed decisions. A reviewer packet contains actual authorized artifacts, not a coordinator summary. Each packet embeds the complete relevant output definitions in `output_contract.json_schema` and a skeleton in `output_contract.template`; no separate schema-file read permission is needed. Workers write the matching output object, not the contract wrapper.

Preparation prints `packet_fingerprint` and marks `prepared_only`. The host then performs an actual fresh invocation and records:

```json
{
  "agent_id":"actual fresh session ID",
  "fresh":true,
  "mode":"actual",
  "dispatch_ref":"actual host tool/session event",
  "completed_at":"2026-12-06T12:00:00Z",
  "packet_fingerprint":"copy prepare.packet_fingerprint",
  "budget_class":"routine"
}
```

```sh
python3 scripts/run_tools.py ingest work/runs/pilot prospect-finder --invocation work/receipt.json
python3 scripts/run_tools.py status work/runs/pilot
python3 scripts/run_tools.py prepare work/runs/pilot coverage-reviewer
```

Fixture receipts use `mode: "fixture"`. Agent identities must be fresh across ordinary and council work. Outputs include `usage: {"queries":0,"open_attempts":0}` and `limits`. Failed opens count. The host records actual reported attempts, not fabricated token or billing data. Packets/status show remaining role/shared query/open and call allowances. A Source Checker cannot prepare required public opens when its remaining allowance is too small. A justified writing-only correction can use `prepare ... --no-retrieval-reason 'reason'`; its output must report zero retrieval. This flag cannot waive a required fresh source check.

Source-check observations retain the exact canonical evidence locator; put extra passage details in a separate field. The minimum open-count guard counts distinct fetched URLs, ignoring fragments and whitespace-separated passage labels. It does not replace the reported actual attempt count, which includes repeated and failed opens.

After a validator defect is fixed, the host may revalidate an unchanged rejected output with `ingest RUN ROLE --invocation ORIGINAL_RECEIPT --retry-rejected 'reason'`. This does not dispatch an agent. The packet, output, original receipt and usage must match the recorded rejected invocation exactly. All current prerequisites, targets, source checks and budgets run again. A successful revalidation retains the original rejection and consumes the already-recorded effort once. Changed artifacts require a new fresh invocation; accepted invocations cannot be replayed. Do not use this path to change evidence, skip a failed check, or invent extra retrieval.

## Canonical cases, context and scopes

`cases.json` contains `need`, optional `shared_evidence`, and `cases`. Each case holds a stable ID, funder identity/origin, funding examples, opportunities, routes, claims, evidence and decisions. The full fields are specified in `schemas/run-v2.schema.json`. Python adds dependency/stage/budget/patch guards; it does not run a general JSON Schema engine or establish source truth.

Material records have globally unique IDs and `deps`. Missing references and cycles fail. A decision fingerprint binds substantive content, its transitive dependency closure, need and owning funder identities, including referenced cross-case records. Revision/render labels alone do not change substance. All review/human gates bind the run policy. A review of a claim stays current when only Action changes; the affected qualification/human/proposal gates become stale. Shared-source changes affect every dependent decision; unrelated fact and human records stay valid.

`retrieval: "supplied"` requires `context_ref`, resolving to a validated Context Researcher extraction whose nonempty `source_ids` resolve to actual original notes. Extraction records include statement, dates/unknown, status and limits. Fingerprints bind extraction and original content. Authorized owner/checker/tracker packets carry the necessary safe originals as well as extraction text, so a mistaken completed-introduction claim can be compared against an original planned introduction. Finder and Coverage never receive either. Use `context RUN --file SAFE.json` to revise notes; retain old IDs and mark their correction/withdrawal. Context Researcher must produce a current extraction before Funding Reviewer resumes.

Two verified admission bases are supported. `verified_award` needs evidence-linked recipient, activity and actual support type. `verified_current_offer` needs authoritative current open/rolling/invited terms, purpose, check date and a route; explicitly record `funded_precedent` as verified, unknown or none reported by source. An offer is not an award. `unverified_lead` cannot become a current opportunity. A current opportunity needs a usable current opportunity/route even when historical awards supply its funding basis. Applicant eligibility is never inferred from an open offer. A usable route supporting `current_opportunity` must use the exact status `open`, `rolling`, `invited` or `published_inquiry`; explanations belong in separate limits fields. A published call-specific question route does not establish a missing application form.

Outcomes are `current_opportunity`, `relationship_development`, `targeted_research`, `radar`, `hold`, and `exclude_scope`. Each has owner-written Action/Why Review, scope, evidence basis, strategic value/reason, separate urgency/basis/date, unknowns and dependencies. Radar needs observable trigger/source/fallback date. Research needs question/next source. Hold needs blocker. Exclusion needs a factual claim whose scope matches the excluded scope. Relationship development needs funding fit and a concrete internal check.

An invitation must match host-owned `need.applicant_id` and the route/decision scope. `init --applicant-id`, `revise-need --applicant-id` and `revise-need --clear-applicant-id` make this state reachable without worker changes to the need. Relationship routes with edges require subject/destination IDs and one direct edge or two contiguous edges through one intermediary. Each edge has a real claim reference, allowed status, observation date and event date/unknown. Wrong endpoints, reversed/disconnected/cyclic paths, more than two edges, and non-claim references fail. Overlap or a planned introduction does not establish usable access or invitation.

Qualification review has both selected decision targets and `result_scope`, binding the actual discovery batches, case identities, decision set/versions and any empty closeout. Reopened discovery blocks onward movement until current Coverage and whole-result Qualification reviews. This does not erase unchanged source evidence or human replies. After fresh scope review confirms unchanged decisions, their unchanged approvals remain usable.

For an empty result, Funding Reviewer emits a current `closeout`:

```json
{"outcome":"bounded_no_result","reason":"No qualified result within the declared search.","limits":["Bounded coverage; no exhaustive claim"],"discovery_fingerprint":"copy packet.inputs.discovery_fingerprint"}
```

A fresh Qualification review of `result_scope` can then close the bounded search without inventing a candidate, patch or human acceptance. There is no Source Checker task when no factual decision claims exist.

## Reviews, findings and correction loops

Review output:

```json
{
  "reviews":[{
    "target_id":"copy one prepared target ID",
    "fingerprint":"copy its prepared fingerprint",
    "verdict":"pass",
    "findings":[],
    "checked_sources":[{
      "evidence_id":"evidence-1","retrieval":"success",
      "opened_at":"2026-12-06T12:00:00Z",
      "locator":"https://example.org/official-source",
      "supported_scope":"Exact mechanism/applicant/place/cost/period supported",
      "observation":"What the fresh checker actually found"
    }]
  }],
  "correction_verifications":[],
  "usage":{"queries":0,"open_attempts":1},
  "limits":[]
}
```

Every prepared target appears exactly once. Source Checker actually opens every decisive evidence dependency of factual/inference claims. Failed/cache access cannot pass as independent current verification. Supplied notes use `retrieval: "supplied"`, not fake web retrieval. Conservative research can rely on an explicitly unknown claim without claiming an unread fact is verified.

Findings have stable `id`, requirement, `affected_versions` map, evidence/reproducer, severity, author-role owner, disposition and residual dissent. Dispositions are `open`, `resolved`, or `accepted_minor`. A pass with an open material finding fails. Resolution requires `verification: {"versions":{...},"method":"...","evidence":"..."}` against all current affected versions. Material findings cannot be waived as minor. Current open findings block every named affected decision and remain visible. An issued finding ID retains its requirement, owner, material severity and every affected target. Later updates cannot downgrade it to minor or drop part of its scope. Fresh verification of the associated correction records closure for all affected current versions. Clerical reconciliation findings owned by Tracker Reviewer block reconciliation and acceptance, while preserving the source-approved inputs needed for that author to repair the result. These are consistency checks, not automated factual judgment.

Human correction requests, held tracker conflicts and open reviewer findings create small version-bound correction records with exact message/finding, origin event, target version, owner, prior artifact, audience and lifecycle. Funding Reviewer receives substantive conflicts; Tracker Reviewer receives clerical patch requests and the prior proposal. Qualification sees current source-check results. Owners return a top-level `correction_resolutions` entry for each delivered request:

```json
{"id":"copy correction ID","disposition":"addressed","reason":"What changed in the affected artifact"}
```

`addressed`/`superseded` means awaiting verification, not closed. `hold` stays explicit. The responsible fresh checker closes it using a matching passed current target:

```json
{"id":"copy correction ID","target_id":"result_scope","fingerprint":"copy current target fingerprint","evidence":"Exact changed artifact inspected and result"}
```

Use Coverage `discovery`, Qualification `result_scope`, Reconciliation `reconciliation`, or a relevant Source Checker claim for context corrections. Open/awaiting owner corrections block positive dependent gates. Aggregate reconciliation requests carry the exact prior disposition/patch result and return to Tracker Reviewer, then the fresh Reconciliation Reviewer. Retired target requests remain associated with their successors. A material correction relation retains all affected targets, not just its first display target.

Public recovery is a separate host-approved projection. The host records only a safe public missing branch for Finder:

```json
{
  "owner":"prospect-finder","target_id":"discovery",
  "fingerprint":"copy fingerprints.discovery",
  "message":"Search this specific missing public branch within remaining limits.",
  "origin_event":"actual host assessment event",
  "public_safe":true,"host_approved":true
}
```

```sh
python3 scripts/run_tools.py correct work/runs/pilot --event work/public-gap.json
```

Finder receives only the public message/target/version, never the private explanation, qualification report or tracker context. The same `correct` command supports explicit authorized-owner requests with owner, target, version, message and origin. Do not forward private findings wholesale to public discovery.

## Complete reconciliation, retirement and human gates

Render human views and read audit values separately:

```sh
python3 scripts/run_tools.py render work/runs/pilot
python3 scripts/run_tools.py fingerprints work/runs/pilot
```

Views show readable need/funder names, scope, owner Action/Why Review, value versus urgency, every outcome-specific field, the full relied-on claim closure with owning identities/source mapping, retrieval failures, supplied originals, limits and current objections. The view distinguishes owner retrieval records from the latest current independent Source Checker observations, including failed attempts, supported limits and review date. It also renders canonical opportunity purpose, terms/application dates and funding-example amounts/periods without requiring duplicate display prose. Digests stay in audit output. The evidence question is: “After checking these links, do the claims and their limits match? Choose Evidence matches, Needs correction, or Hold.” This does not approve eligibility, tracker inclusion or contact.

Exact-label event after an actual observed reply:

```json
{
  "mode":"real","gate":"source","target_id":"decision-1",
  "decision":"evidence_matches","reply":"Evidence matches",
  "attribution":"Researcher, actual user reply",
  "host_event_ref":"actual conversation event","observed_at":"2026-12-06T12:30:00Z",
  "displayed_scope":"Exact displayed heading, mechanism and claim version",
  "fingerprint":"copy fingerprints.decisions[decision-1] for the displayed version"
}
```

`human RUN --event FILE` appends the actual reply. Exact positive shortcuts are only “Evidence matches”, “Accept”, or “Approve”, with optional final period. No permissive “... for ...” prefix exists. Bare “ok”, conditional or ambiguous approval stays pending.

Longer ordinary/compound replies use explicit host mappings. The raw reply remains unchanged; each mapping carries its complete relevant quoted clause, named target, choice, exact displayed version, interpretation and reason:

```json
{
  "mode":"real","reply":"Pass decision-1. Hold decision-2.",
  "attribution":"Researcher","host_event_ref":"actual conversation event","observed_at":"2026-12-06T12:30:00Z",
  "mappings":[
    {"gate":"source","target_id":"decision-1","decision":"evidence_matches","quote":"Pass decision-1.","interpretation":"explicit_unconditional","reason":"Explicit named source choice","displayed_scope":"First displayed decision","fingerprint":"its exact displayed fingerprint"},
    {"gate":"source","target_id":"decision-2","decision":"hold","quote":"Hold decision-2.","interpretation":"explicit_unconditional","reason":"Explicit named hold","displayed_scope":"Second displayed decision","fingerprint":"its exact displayed fingerprint"}
  ]
}
```

Omissions remain pending. A positive mapping must name the real decision ID or funder name (`target_label` may select the latter), quote the complete clause, and be explicitly unconditional. Conditional/negated terms and clipped conditions fail. `pending_ambiguity` records unresolved intent. Tracker packets carry only the selected quoted approval clause and an audit reference, along with the target/version and attribution. The unchanged full raw reply remains in host history. Findings, correction records and prior-result envelopes are also projected to the selected dependency scope; a full-scope aggregate correction is delivered only with its full authorized selected scope. This is a conservative host mapping protocol, not a general language parser; it cannot prove intent or authorship. Gate choices are source `evidence_matches/needs_correction/hold/pending`; tracker `accept/needs_correction/hold/pending`; Manager `approve/decline/hold/pending`. Tracker correction defaults to Tracker Reviewer; use `correction_owner: "funding-reviewer"` for a substantive conflict.

For a recorded demonstration, `/run-demo CASE` prepares fictional inputs with `prepare_test_run.py --interactive`. The manifest keeps `fixture: true` and adds `review_mode: interactive`. Events must still use `mode: fixture`, but must also declare `reply_origin: user` and contain the actual observed reply and conversation reference. Missing or scripted origins are rejected, including mapping overrides. The coordinator must stop for each review; a source approval does not fill in tracker acceptance. These user decisions concern fictional data only. The origin field is a host declaration, not proof of authorship. Ordinary `/run-test` runs keep scripted fixture replies for repeatable testing.

Tracker output must account for every selected input exactly once:

```json
{
  "result":{
    "input_scope":["decision-1","decision-2"],
    "proposals":[{"id":"proposal-1","kind":"Update","target_row_id":"ROW-1","decision_id":"decision-1","decision_fingerprint":"copy packet value","tracker_fingerprint":"copy packet value","match_basis":"Evidence of the same funder/mechanism","Action":"Exact Funding Reviewer Action","Why Review":"Exact Funding Reviewer Why Review","changes":{"Access path":{"old":"Exact old value","new":"Current reviewed access text","reason":"What changed","decision_refs":["decision-1"]}}}],
    "dispositions":[
      {"decision_id":"decision-1","decision_fingerprint":"copy packet value","tracker_fingerprint":"copy packet value","kind":"proposal","proposal_id":"proposal-1","reason":"Current change needed"},
      {"decision_id":"decision-2","decision_fingerprint":"copy packet value","tracker_fingerprint":"copy packet value","kind":"unchanged","row_id":"ROW-2","reason":"Exact current owner content already present"}
    ]
  },
  "correction_resolutions":[],"usage":{"queries":0,"open_attempts":0},"limits":[]
}
```

A held disposition instead has `kind: "hold"`, exact `question`, author `owner`, reason and both fingerprints. It becomes an explicit correction handoff. Add uses null old values and no target; Update needs an existing target and every exact old value. Resulting rows must retain exact owner Action/Why Review; include their patches when old values differ. The example's single access patch therefore applies only when those owner fields already match. All unchanged rows also need exact current owner text and an existing identity match, checked freshly. Missing/duplicate dispositions, duplicate/empty patches, missing targets, stale inputs and changed owner text fail.

Subset replacement retains other current dispositions. Replaced/stale results remain obsolete history; they do not satisfy completion. Reconciliation review always targets the whole `reconciliation` result, including unchanged records and holds, even with zero patches. Status computes missing work from all current required decisions, not merely returned proposals. An unchanged/held disposition never implies acceptance of a nonexistent patch. A current freshly reviewed held disposition reaches an explicit held ending with its unresolved owner, question and resume command. That ending is withheld while any other decision still needs review or a disposition. It does not resolve the held conflict; the named owner can resume its existing correction path.

Protected historical fields include Opportunity, Description & Fit, Verified support type, Recipient, Amount, Award date and Project dates. Access changes normally belong in Access path or a dated new field. Actual historical errors require Funding Reviewer `historical_corrections` with old/new, supersession reason and dependent evidence claim, followed by renewed human evidence approval. Prior tracker snapshots remain archived.

After fresh reconciliation, show before/after/reason, retained history and exact owner text. Ask: “Accept this proposed Add or Update, hold it, or request a correction?” Tracker events bind the proposal fingerprint from audit output. Acceptance records proposed content only. Manager approval separately binds the current action/dependencies and sends nothing. Optional `manager_step` fields generate its brief.

When Funding Reviewer removes/merges/splits a decision, its output bundle must include one `retirements` entry per removed ID: `{"decision_id":"old","reason":"why","superseded_by":["new"]}`. New IDs must exist. The host retains prior decisions/events, moves dependent results to obsolete history, and makes new decisions require their own gates. Status, rendering and fingerprints operate on current records and report retirements without dereferencing deleted targets.

## Panel effort and a limited material repair

The adjustable pilot uses six independent whole-task members, one fresh synthesis, four new whole-task adversarial reviewers and a different fresh final synthesis: 12 calls. Routine calls cap at 24; a limited repair adds at most three calls; all observed work caps at 39. Research opens share the 114-attempt ceiling. These counts are pilot settings, not quality proof or model diversity.

```sh
python3 scripts/run_tools.py panel work/runs/pilot --reason user_request
python3 scripts/run_tools.py fingerprints work/runs/pilot
```

The host freezes the authorized whole task and actually performs the panel. The helper does not dispatch it. Record partial/unsuccessful work promptly with `panel RUN --record RECEIPT.json`. `--complete` also accounts attributable effort before assessing completion. Known identities, report snapshots and cumulative effort survive partial/stale/unresolved receipts; completion stays blocked. Identical receipts are idempotent. Reused author IDs, rewritten receipts or altered recorded reports cannot become fresh seats.

```json
{
  "fingerprint":"original frozen panel fingerprint",
  "attempt_id":"stable cumulative effort ID for this episode",
  "invocations":[],
  "additional_open_attempts":0,"additional_queries":0,
  "unresolved_material_findings":0,"material_finding_ids":[],
  "resolution":"Evidence-based resolution and verified fixes","dissent":[]
}
```

`additional_*` counts are cumulative for one effort ID, not a new charge on each resend. Omitted effort ID defaults to the episode. Use a different explicit ID only for separate additional effort. Missing counts block more dispatch until `usage RUN --event FILE` records target effort/agent ID, actual `usage` counts, reason and host event reference. Known usage cannot be silently rewritten.

The completion receipt lists 12 ordered invocations: six `member`, `synthesis`, four `adversarial`, `final_synthesis`. Each has:

```json
{"role":"member","agent_id":"actual fresh ID","fresh":true,"mode":"actual","dispatch_ref":"actual host event","completed_at":"2026-12-06T13:00:00Z","packet_fingerprint":"original frozen panel fingerprint","report_path":"revisions/panel/member-1.md","received_reports":[]}
```

Members receive no peers; synthesis receives all six member IDs; each adversarial receives those six plus the first synthesizer, without adversarial peers; final synthesis receives all eleven earlier reports. Reports must exist, be nonempty and remain inside the run. Complete text is snapshotted. No required panel permits positive human gates or tracker preparation until current completion.

A bounded material repair preserves the original 12 reports instead of silently claiming they reviewed changed content. First record their unresolved finding IDs. Then perform exactly three actual fresh ingests using `prepare ... --budget-class panel_repair`: Source Checker evidence check of the original artifact, Funding Reviewer correction, and a new Source Checker verification of the revised artifact. Each invocation receipt also declares `budget_class: "panel_repair"`. Each of the three repair packets includes the immutable original report bodies, including final synthesis, named material finding IDs and affected decision scope. Preparation requires that original final synthesis and named findings to be recorded. Workers must use the exact issue, evidence and scope in those reports; unclear or missing issue content remains held. The final checker outputs:

```json
{"from_fingerprint":"original panel scope","to_fingerprint":"revised scope","verified_findings":["finding-1"],"remaining_material_findings":0,"reason":"Which changed material claims/rationale were inspected"}
```

Put that object in top-level `panel_repair_verification` alongside its actual review output. The completion receipt retains the original 12 steps/fingerprint and adds:

```json
{"repair":{"from_fingerprint":"original panel scope","to_fingerprint":"current revised scope","invocation_ids":["actual evidence-check ID","actual owner-correction ID","actual fresh-verification ID"]}}
```

The helper checks those real recorded ordered ingests, distinct identities, original/revised state fingerprints, all original material finding IDs and fresh current source checks. Repair cannot change the need, policy or decision set; those require a new whole-task panel within remaining limits. Ordinary qualification and human gates still renew for changed decisions. This receipt mechanism verifies recorded transitions, not the truth of a host claim or the quality of the reasoning.

## Resume and evidence level

`validate RUN` checks current declared structures/dependencies; `--stage ROLE` checks stage prerequisites. `tracker RUN --file CSV --date YYYY-MM-DD` stores a new snapshot. `revise-need RUN --file PUBLIC.md` revises the public need and optional title/applicant ID. These host revisions may leave old conclusions stale and inspectable until their owner repairs them; they do not silently rewrite research. `context`, `correct`, `usage`, `recover`, `abandon`, `fingerprints`, `render` and `status` support the remaining explicit transitions above. Never fix run state by changing a worker's substantive claims yourself.

`python3 -m unittest discover -s tests -v` runs synthetic mechanics, including accepted adversarial counterexamples, successful corrections, every disposition type, retirement/commit recovery, original-note provenance, whole-result scope, actual CLI invitation inputs, relationship continuity, readable material views, mapped replies and failed/partial/repaired panel effort. One integrated path covers public retry, original-note correction, human correction, tracker substantive conflict, mixed dispositions, retirement and resume within 19 synthetic ordinary invocations. Semantic evaluation specifications in `tests/fixtures/v2/decision-regressions.json` never enter role packets. No mechanical pass establishes live model execution, source truth, actual human completion, outreach authorization or proven utility. A bounded supervised live pilot and later equal-budget comparisons remain separate evidence.
