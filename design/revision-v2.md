# Revised funding research system

Revision date: 5 December 2026. This updates the original project. It does not revise the recorded coursework results or the separate Claude demo.

The goal stays close to the original: find support for one funding need, show what the evidence supports, and propose tracker changes for the Researcher to review. The more useful framing is: **Which funders deserve attention for this need, and what evidence supports the next move?**

## What stays and what changes

| Original part | Revision |
| --- | --- |
| Researcher selects one use case | Keep it. A request to run a named brief is enough. Missing optional facts remain unknown. |
| Prospect Finder searches without the tracker | Keep that boundary. Add a coverage plan, source-origin log, current official offers and bounded retries. |
| Funding Reviewer checks official evidence and notes | Keep that job and Action ownership. Separate past funding, current opportunities and routes. |
| Researcher checks the sources | Keep this gate. Add independent source and reasoning checks before it. |
| Tracker Reviewer compares a dated copy | Keep its no-web role. Propose old/new field changes that preserve history. |
| Researcher accepts or holds the proposals | Keep this separate decision. It remains a proposal, not a live write. |
| Manager approves inquiry or pursuit | Keep this authority. Neither source review nor tracker acceptance substitutes for it. |
| Original five-lane map | Preserve it. Put the revised map beside it, with linked detail panels and explicit status. |

The main data change separates four kinds of record. A funder is an organization. An opportunity is a particular program or call. An access route is a way to apply, inquire or check a relationship. A historical award is evidence. These facts can coexist without overwriting one another. The canonical case file keeps them separate; readable tables are generated from it.

Two old closed calls can support one broader funder prospect. Two current programs with distinct terms and next steps can warrant separate decisions. A closed public route does not erase a documented relationship. A recent grant does not create a new invitation.

## The run, in order

1. **Prepare the need.** Record the work, users, place, support sought, timing, known applicant facts and unknowns. Separate the public brief from safe relationship notes. Record actual capabilities and limits.
2. **Discover.** Search comparable funded work and current official offers across relevant sources. A new official call can be relevant before its first awards; mark its funded precedent unknown. Partner logos and broad mission statements remain unverified leads.
3. **Check coverage.** A fresh reviewer checks the whole public search. One paper copied across several pages is one source origin. Request a specific missing branch within the budget; do not demand more names just to fill a table.
4. **Add context and qualify.** After discovery freezes, extract scoped relationship facts and review explicitly named existing funders. Funding Reviewer checks official terms and writes the next actions. Existing-funder review is labeled separately from public discovery.
5. **Check evidence and reasoning.** A fresh Source Checker opens decisive evidence, including exclusions. A different fresh Qualification Reviewer tests whether the complete result answers the need. Return errors to the owner and verify the fixes. Public discovery can expand again through an approved public-only request when a concrete gap remains. A new search batch or changed case set renews the whole-result review while retaining unchanged evidence checks.
6. **Researcher source decision.** Show what is supported, what is unknown and the next action. Ask whether the claims match the linked evidence. Keep technical fingerprints in the audit record.
7. **Reconcile and check changes.** Tracker Reviewer matches passed decisions to the dated copy and proposes precise field changes. Each passed input gets an explicit proposal, unchanged result or hold. Code checks completeness, freshness and exact preservation; a fresh reviewer checks meaning, matching and lost history, including no-change results.
8. **Researcher tracker decision.** Show before, after and why. Ask whether to accept the proposed change, hold it or request a correction. Record the actual reply.
9. **Prepare any Manager question.** State the proposed step, evidence, route, timing and unresolved risk. The Researcher chooses what to raise. The system does not send it or approve pursuit.

A failed check returns to the agent that owns the work. Changed evidence, context, Action or dependencies makes affected approvals stale. A changed tracker requires reconciliation and final acceptance again. Unrelated unchanged decisions need not restart. The next owner receives the actual correction and prior affected artifact. Consolidated decisions and old proposals remain visible as history. A checked search with no supported results can close with its limits. The exact implementation and limits are in the [run contract](../spec/run-contract-v2.md).

## What the person sees

| Outcome | Meaning |
| --- | --- |
| Current opportunity | A verified open/rolling route or documented invitation exists; eligibility gaps remain visible. |
| Relationship development | Funding fit supports a specific worthwhile internal check or documented route. |
| Targeted research | A named source or internal fact could resolve one useful question. |
| Radar | Relevant fit, no justified move now, and a named event/source plus review date. |
| Hold | A decisive conflict, missing fact or failed check blocks the recommendation. |
| Scoped exclusion | An applicable rule rules out the stated mechanism or route for this need. |

Each card shows the funder, why it matters, what is possible now, what is unknown, one next action and decisive evidence. Urgency is separate from strategic value. A deadline can be urgent without making a weak fit valuable. No probability of receiving a grant is invented.

The source question is about faithful evidence. The tracker question is about a proposed record change. The Manager question is about pursuit. Keep all three distinct and use ordinary words.

## Relationship research starts small

The implemented input mode is supplied public-safe/redacted notes or mocks. A user-reported recent grant is useful context and should not be dropped because it was absent from a public search. Preserve its source and uncertainty. A fresh checker compares the extraction with the actual safe original, and changing that original renews the dependent checks.

A route can be direct or pass through one intermediary. Each edge needs evidence, an event date or explicit unknown, and a status. Two edges must join through the same intermediary and match the route endpoints. Shared board membership, employment or a donor collaborative can identify an overlap to check. It does not prove acquaintance, willingness to introduce or an invitation. A planned introduction stays planned until documented as completed.

Live internal searches and raw private ingestion remain later work. Missing connectors are reported as unavailable. No agent contacts anyone. Real private records stay outside the project; ignore rules alone are not a privacy boundary.

## Rigorous review without splitting a council into tasks

Routine stage checks catch errors at the handoff where they occur. A council is different: each member independently tackles the complete problem and offers a reasoned approach, alternatives and tradeoffs. A fresh agent synthesizes those reports. Separate fresh adversarial members then challenge the whole proposed resolution; another fresh agent synthesizes their findings.

For a triggered full council, use six independent members and four fresh adversarial reviewers, with the two fresh synthesis roles. This retains the user's requested depth. It overrides the synthesis report's cheaper three-plus-two runtime suggestion. Counts are adjustable cost choices, not proof of quality. Full councils are triggered by an explicit request or a material unresolved policy/strategy choice; routine rows keep fresh stage checks without automatically repeating the full council. See the [review protocol](review-protocol-v2.md).

Every material finding needs evidence, an owner, a disposition and verification against the changed artifact. Keep reasoned dissent. Agreement or a coordinator's summary does not close a defect.

## The five original quality standards

| Original standard | How the revision retains it |
| --- | --- |
| Trace need, activity and support type | Record awarded support versus a current offer explicitly; never invent an award history. |
| Official evidence, faithful terms and known/unknown access | Scoped claims, direct source checks, retrieval limits and human source review. |
| One funder/program decision, correct Add/Update | Case grouping, separate current choices, identity checks and field patches. |
| One next action and radar trigger | Funding Reviewer ownership, outcome-specific requirements and plain review cards. |
| No invented agreement or introduction | Dated context provenance, edge-level evidence, unknown willingness and separate Manager authority. |

## What this revision does not prove

Prompt/config files can load without a successful model run. Mechanical tests can pass while research is poor. Fresh reviewers can share a mistaken assumption. The old Balearic run is not a revision-2 result.

The next live test should use one real need, safe context and a dated mock tracker, record actual source retrieval and true human stopping points, and then compare against a simpler single-agent run at the same total budget. Repeat on a second need. Judge useful supported next moves, missed routes, false exclusions, material errors, preserved history, review time and cost. Do not judge success by name count or reviewer count.

The [status record](revision-v2-status.md) separates built files, mechanical checks, model exercises and untested capabilities. The [six independent reports and fresh synthesis](reviews/2026-12-05/manifest.json) retain the design reasoning and alternatives.
