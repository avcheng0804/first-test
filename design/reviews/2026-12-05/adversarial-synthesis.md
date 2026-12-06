# Fresh synthesis of the four adversarial reviews

**Verdict: needs correction before the documented revision-2 workflow is treated as ready for a live pilot.** The design is suitable to retain. The defects are in concrete packets, gates, and state transitions. They do not call for another architecture, more agents, or a change to the three core roles and five board lanes. Continue the authorized original-system repairs and publication work; this verdict does not request another permission gate. Claude adaptation remains later work.

This is a pre-repair resolution. Every accepted finding below remains **open** until its stated checks pass against the changed artifact. An intended fix, passing old tests, or host assurance cannot close it.

## Evidence and attribution

I read both neutral task files and every word of `adversarial-1.md` through `adversarial-4.md`. I inspected the frozen helper, contract, relevant schema definitions, all cards and skills, handbook, README, command, config, tests, revision design, review protocol, board source, status and original milestone. I checked all 51 frozen hashes: no mismatches. I did not edit the implementation, Figma or GitHub, and did not delegate.

I read the raw reproduction results and checked their causes in the code. In a separate copy, the 16 existing tests passed. My six further synthetic checks reproduced both host observations, reopened-discovery advancement, rejected-panel cost loss, and disconnected relationship edges. Those checks are at `synthesis-verification/synthesis_probes.py`, with results in `synthesis-verification/synthesis-probe-results.json`. They test mechanics only. I did not independently rerun every reviewer's probe or perform live research.

References below use **R1 §1** to mean finding 1 in `adversarial-1.md`, and likewise R2, R3 and R4. **H1/H2** are the separately labeled entries in `root-integration-observations.md`. They are host observations, not independent seats or extra votes. Repository paths are relative to `/workspace/scratch/54f3b0c98406/first-test-original`; line numbers refer to the frozen files.

## Accepted repair ledger

P1 findings can lose approved work, bypass a material gate, break an essential correction, or strand state. P2 findings are narrower but still need repair for the claimed supported paths. All code/schema/contract repairs belong to the original-system maintainer. Runtime substantive changes remain Funding Reviewer's responsibility; tracker clerical changes remain Tracker Reviewer's.

### F01 · P1 · Bind supplied evidence to originals and make it checkable

**Sources:** R1 §1; R2 §2; R3 §2; R4 §3. **Locations:** `scripts/run_tools.py:175`, `:240`, `:412`, `:549`, `:570`; schema `$defs.evidence` and `$defs.context_record`; `spec/run-contract-v2.md`, “For supplied facts”.

**Requirement and trigger:** A supplied claim needs original provenance, independent checking and dependent invalidation. `retrieval: supplied` without `context_ref` passes; correcting its original note leaves approval current. Even a valid reference does not put the original note in Source Checker's allowed packet. Tracker lacks the context needed for its promised conflict check.

**Accept:** Require a supplied-evidence reference that resolves through a validated context record to valid original source IDs. Validate context identity/provenance at ingestion. Put the needed safe originals and extraction records in authorized owner/checker/tracker packets, with dates, attribution and limits. Keep them out of public discovery packets. If another supplied input type is supported, give it an explicit origin reference.

**Close when:** Missing/bad references fail; a planned introduction mistranscribed as completed is visible to the checker against the actual original; changing an original note stales dependent checks and gates; unrelated decisions remain current; Finder and Coverage canaries stay absent.

### F02 · P1 · Deliver every correction to its owner

**Sources:** R1 §2; R2 §3; R3 §1; R4 §2. **Locations:** `scripts/run_tools.py:407-435`, `:627-653`; `.opencode/commands/run.md`, steps 4-7; Qualification and Tracker Reviewer cards; `design/board-v2.md`, return handoffs.

**Requirement and trigger:** Fresh workers need the actual current correction. Human source/tracker requests, substantive tracker conflicts, post-qualification public gaps, and source-check observations are missing from the packets that need them. A fresh worker cannot repair an unseen problem.

**Accept:** Add a small version-bound correction record: origin event, target/version, owner, relevant exact message or finding, prior artifact, allowed audience and resolution state. Route substance to Funding Reviewer and clerical patches to Tracker Reviewer. Include the prior proposal for tracker correction and current source-check results for Qualification Reviewer. Use a separate host-approved public-gap projection for Finder. Do not forward a private qualification report. Retire or mark superseded requests.

**Close when:** Unique tokens traverse every return arrow, including human merge/patch requests and tracker substantive conflicts, through prepare, correction ingest, fresh checking and renewed human decision. Public retry contains the gap but no private context, tracker text or internal reason.

### F03 · P1 · Account for every reconciliation input and honest empty endings

**Sources:** R1 §3; R2 §1; R3 §3; R4 §1. **Locations:** `scripts/run_tools.py:360-362`, `:427-429`, `:470-510`, `:559-561`, `:720-753`; schema `$defs.proposals`; run command steps 6-8.

**Requirement and trigger:** No passed decision may disappear. Two passed inputs and one returned proposal currently reach the completion message. All-unchanged results cannot receive fresh reconciliation review. A checked empty search loops back to Funding Reviewer.

**Accept:** Bind a reconciliation result to its selected input scope and require exactly one disposition per selected decision: proposal, unchanged, or held conflict/question. Bind every disposition to decision and snapshot versions. Review the complete disposition set, including no-change matching and holds. Preserve other current dispositions across subset replacements. Derive closure from all required decisions. Add an explicit checked bounded-search/no-result outcome with limits. Do not infer a nonexistent patch acceptance.

**Close when:** Missing/duplicate dispositions fail; mixed and all-unchanged results receive fresh review; a hold stays explicit; subset correction retains other results; a bounded empty search closes truthfully without an invented prospect. Replace the existing “full path” assertion that overlooks the second passed decision.

### F04 · P1 · Retire decisions without corrupting resume

**Sources:** R1 §4; R2 §5; R4 §4. **Locations:** `scripts/run_tools.py:554-558`, `:584-593`, `:731-733`, `:758-764`, `:813-818`.

**Requirement and trigger:** Owner consolidation and withdrawal must preserve history and support resume. Replacing a decision after a proposal exists commits the replacement, marks the invocation ingested, clears its slot, then fails on the old proposal's missing dependency. Status fails again.

**Accept:** Record retirement/supersession and archive or mark dependent proposals obsolete before replacement. Keep old human events as history. Validate the prospective state before commit/slot clearing. Make a multi-file commit atomic or explicitly recoverable; status/render must tolerate retired historical targets.

**Close when:** Merge, retire and split decisions after proposal and acceptance; status, fingerprints, render and resume work; obsolete proposals are identified; new affected decisions need fresh checks; unrelated current decisions survive. An injected commit failure must leave old valid state or a supported recovery path, never a false rejection after an unexplained partial commit.

### F05 · P1 · Do not let a verdict erase its own material finding

**Sources:** R1 §6; R2 §4; R3 §5; R4 §7. **Locations:** `scripts/run_tools.py:267-270`, `:566-578`, `:639-650`; schema `$defs.finding` and `$defs.review`; `design/review-protocol-v2.md`.

**Requirement and trigger:** Unresolved material findings hold affected work. A `pass` plus `severity: material, disposition: unresolved` currently clears the gate.

**Accept:** Validate finding shape and allowed lifecycle. Reject contradictory pass envelopes, or compute a blocked state from open material findings. A resolution needs its affected version, disposition and required verification against that version. Preserve dissent and display current objections. This is consistency checking, not automated source-truth judgment.

**Close when:** Every review stage rejects pass-plus-open-material and malformed closure records; a minor nonblocking observation can pass; material repair clears only after current verification; findings affecting several decisions hold all affected targets.

### F06 · P2 · Bind whole-result review to its actual search and case scope

**Source:** R4 §6. **Locations:** `scripts/run_tools.py:257-264`, `:305-312`, `:347-359`, `:538-539`; Qualification Reviewer card and revision design step 5.

**Requirement and trigger:** Qualification checks omissions across the whole result. A new public batch stales Coverage review, but old source passes remain sufficient to prepare Tracker Reviewer. My probe confirmed that bypass.

**Accept:** Add a result-scope binding for the discovery batch set and reviewed case/decision set. Block onward advancement while reopened scope awaits current coverage and whole-result qualification. Keep per-claim evidence validity separate. Once the current scope check establishes which decisions are unaffected, preserve their unchanged source facts and human decisions; do not force needless reopening of every source.

**Close when:** New competing and unrelated search expansions both stop premature tracker dispatch. Current whole-result review can distinguish affected from unaffected decisions, with only necessary gates renewed. Adding/removing a decision cannot silently inherit a review of a different set.

### F07 · P2 · Make a valid invitation reachable through host inputs

**Sources:** R1 §5; R2 §6; R3 §4; R4 §5. **Locations:** `scripts/run_tools.py:106`, `:188-191`, `:554-556`, `:865-871`, `:915-919`; schema `$defs.need`.

**Requirement and trigger:** Documented applicant-specific invitations are supported. Validation requires `need.applicant_id`, but init/revise-need cannot supply it and Funding Reviewer cannot add it.

**Accept:** Expose a host-owned safe applicant identifier through documented init and versioned need revision. Preserve unknown when absent. Do not weaken applicant/scope matching or let a worker rewrite the host need.

**Close when:** A complete invited case passes through actual CLI inputs, ingest, checks and resume; another applicant or scope fails; changing the applicant through the supported command stales affected approvals. An in-memory fixture mutation is insufficient.

### F08 · P2 · Validate a relationship path as a path

**Sources:** R2 §9; R3 “Additional confirmed structural gap”; R4 lists this as untested. **Locations:** `scripts/run_tools.py:192-195`; schema `$defs.edge` and `$defs.route`; relationship sections in handbook, design and board.

**Requirement and trigger:** Direct/one-intermediary routes require connected evidenced edges and event dates or explicit unknown. Two disconnected edges currently pass, as my probe confirmed. `claim_id` need not resolve to a claim type.

**Accept:** Use scoped route subject/destination identities and check one direct edge or two contiguous edges through one intermediary. Require actual claim references, allowed statuses and event date/unknown. Store disconnected public overlaps as leads, not an established route. No graph service is needed.

**Close when:** Disconnected/reversed/wrong-endpoint/three-edge paths and wrong record types fail; valid direct and two-edge routes pass. Public overlap still conveys no willingness or invitation. These guards do not prove that a real relationship exists.

### F09 · P2 · Show the material record the human is approving

**Sources:** R1 §7; R2 §8; R4 §8, plus F05 findings visibility. **Locations:** `scripts/run_tools.py:768-804`; run command step 5; `design/revision-v2.md`, “What the person sees”.

**Requirement and trigger:** Approval binds displayed substance. The Markdown omits value/reason, urgency/basis/date, outcome-specific fields, and cross-case relied-on claims. A radar action refers to an unseen fallback date.

**Accept:** Render canonical outcome fields: value, urgency, radar trigger/source/date, research question/next source, hold blocker, exclusion scope, relationship internal check and route provenance. Render the full relied-on claim closure with owning identity, source mapping, limits, current findings and retrieval failures. Keep audit hashes separate. Avoid relying on optional duplicated prose.

**Close when:** One valid instance of each outcome and a cross-case claim shows all material terms in the main review view. Human review can distinguish fit from urgency, scope from funder-wide exclusion, and supplied reports from verified public facts.

### F10 · P2 · Count unsuccessful panels and disclose the remaining budget before dispatch

**Sources:** R2 §7; R3 §6; R4 §9. R1/R3 treat pre-dispatch projection more cautiously. **Locations:** `scripts/run_tools.py:336-343`, `:436-467`, `:596-624`, `:656-704`; `config/pilot-v2.json`; contract budget and council sections.

**Requirement and trigger:** All observed work consumes the shared ceiling. A supplied incomplete/unresolved panel receipt is rejected before any cost or identities are recorded. My unresolved-panel probe lost 12 calls and 10 opens. Separately, R4 exhausted 30 Source Checker opens and still prepared another packet showing the full allowance.

**Accept:** Separate attributable attempt accounting from completion acceptance. Archive known panel work, reports, identities, usage and failure state even when incomplete, stale or unresolved; completion stays blocked. Make recording idempotent. Compute remaining role/shared query/open/call allowances for packets/status and check them before preparation. Permit a justified no-retrieval correction when allowed; do not dispatch a required fresh-open task with no allowance. Provide an audited way to reconcile missing usage.

**Close when:** Partial/rejected/stale panels consume known effort exactly once; repeated receipts do not double-count or allow reused identities; exhausted routine/shared budgets block incompatible dispatch; no-retrieval corrections remain possible. No test here establishes actual external overspending.

### F11 · P2 · Limit tracker packets to selected dependency closures

**Source:** H1, separately supported by R3's packet-scope concern. **Locations:** `scripts/run_tools.py:321-333`, `:422-426`; contract role-input table.

**Requirement and trigger:** Tracker receives current passed decisions and necessary records only. `eligible_bundle` removes unselected decisions but retains every other record in their home case. My canary reproduced this. Cross-case dependencies are supported and must remain available.

**Accept H1:** Filter every collection, including shared evidence, to the selected transitive closure; retain necessary need/funder identity and referenced cross-case records with their proper provenance. Include only current relevant source-approval events. Combine this with F01's necessary safe context projection.

**Close when:** Unrelated same-case and shared/cross-case canaries are absent; genuinely referenced cross-case claims/evidence and identities remain; other unpassed decisions stay absent. This is a proven packet-contract defect, not proof of an unauthorized live tracker change.

### F12 · P2 · Preserve ordinary replies without trusting a permissive prefix

**Source:** H2 only, assessed as a host finding. **Locations:** `scripts/run_tools.py:627-653`, especially `:640-642`; README “ordinary words”; run command step 5; contract “Human gates”.

**Requirement and trigger:** Preserve the actual reply and record only its explicit scope. The historical form `Pass P01 and P02. Hold P03.` is rejected. Conversely my conditional reply, `Evidence matches for Synthetic Aurora Fund only if the offer is extended; otherwise hold.`, clears the gate through prefix matching.

**Accept H2:** Retain a strict exact-label shortcut. For longer/compound replies, support an explicit host mapping to each target, decision, relevant quoted span, displayed version, reason and original event reference. Keep the raw reply unchanged. A conditional, conflicting or ambiguous statement remains pending until resolved. Do not build a broad automatic natural-language approval parser.

**Close when:** A clear compound pass/hold maps correctly with omissions pending; conditional/negated/ambiguous replies cannot pass through the shortcut; bare `ok` still cannot approve; wrong targets and stale versions fail; audit preserves exact words. Structural checks still cannot prove human intent or authorship.

## Disagreements and limits retained

- **Budget severity:** R1 and R3 describe remaining-budget projection as a host usability improvement, while R4 supplies a reproducible exhausted-role dispatch. The contract assigns pre-dispatch judgment to the host, so this is not evidence that actual spending exceeded a cap. Still, the packet gives a fresh worker a misleading usable allowance. F10 accepts the small handoff repair. Lost known panel costs are a separate demonstrated accounting defect.
- **Relationship guard confidence:** R4 declined to promote untested topology concerns. R2/R3 supplied counterexamples; I reproduced the disconnected path and inspected the missing type/date checks. F08 is accepted on that evidence, with no claim about real connection quality.
- **Discovery validity:** R3 correctly notes that append-only batches change the coverage fingerprint. R4 correctly finds that this does not block later advancement. F06 preserves valid evidence while renewing the whole-result assessment. A blanket invalidation of all old facts would be unnecessary.
- **Packet scope:** R3 did not demonstrate an unauthorized proposal from extra records. H1 likewise proves oversupply, not a live harmful action. F11 has that narrower scope.
- **Host-managed execution:** The lack of a model API client is not a defect. The command can direct a capable host. Manual council packet construction and actual permission enforcement remain untested execution limits, not reasons to expand the helper into an agent platform.
- **Council repairs:** R1/R4 flag, but do not reproduce, tension between one frozen fingerprint on all twelve receipts and material corrections within three extra invocations. Keep this open as a contract/execution question. During F10's staged exercise, perform one material correction, retain original reports, bind verification to the revised artifact and show how the receipt can close within the budget. If it cannot, report a panel hold and repair that narrow transition. Do not assume fixing accounting resolves it.
- **Presentation and quality:** Board size/zoom and enum labels are preferences. Missing material review fields are defects. No evidence establishes that six/four reviewers outperform fewer reviewers or a same-budget single agent. The requested counts remain; repetition is not corroboration.

## Minimal coordinated repair sequence

1. **Stabilize state and reconciliation:** F04 and F03, together with the needed envelope/schema changes. Establish retirements, complete dispositions, subset preservation and honest empty closeout before altering downstream status logic.
2. **Repair evidence and correction packets:** F01, F02 and F11. Reuse one scoped dependency/provenance projection and a small correction record; keep Finder's separate public recovery projection explicit. No private input reaches public discovery.
3. **Repair gates and supported inputs:** F05, F06, F07 and F08. Add only the required finding consistency, result-scope, applicant and edge checks. Preserve valid per-claim reviews and Funding Reviewer ownership.
4. **Repair effort and human interaction:** F10, F09 and F12. Make remaining allowances visible, account for failed work, show canonical material fields and record explicit raw-reply mappings. Update contract, cards and `/run` to match the actual helper.
5. **Verify the coordinated result:** Run existing tests, all accepted counterexamples and positive repair paths in isolated copies. Add one integrated scenario with public retry, original-note correction, human correction, tracker substantive conflict, mixed/unchanged dispositions, retirement and resume. Exercise panel failure/accounting plus one actual material repair. Record each finding's changed files, test evidence and remaining dissent. Only then update review/status documents and relevant board status/handoffs to the evidence level attained. Preserve the original board and historical run artifacts.

No new council is required to implement this ledger. A fresh checker or repeatable regression can verify a repair; a coordinator summary cannot substitute for inspecting the changed artifact. The existing history-preservation, exact Action/Why Review, source-open, fixture/real, dependency, path and role-boundary checks should remain.

After mechanical closure, the appropriate next claim is **ready for a bounded supervised live pilot, with limits**, not production ready. Run one real funding need with fresh workers, actual source attempts, safe supplied context, a dated mock tracker and true human stopping points. Record actual permission behavior and costs. Evaluate supported next moves, missed alternatives, false exclusions, invitation errors, preserved history and human review burden. Then conduct the same-budget single-agent comparison and second need. This synthesis proves none of those results. No outreach, live tracker write, fabricated source approval, final acceptance or Manager decision is authorized or implied by it.
