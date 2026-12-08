---
name: reconcile-tracker-rows
description: Propose precise tracker changes while preserving approved research and historical facts.
---

1. Process only decisions passed by the Researcher for their current content and dependency fingerprints. Missing, stale or assistant-only decisions block reconciliation. Read the exact dated tracker snapshot supplied, not any live tracker.
2. Match funder and distinct current opportunity identities, with aliases and evidence. Ambiguous identity is a hold. Historical awards can support one funder-level decision; different current actions can warrant separate program decisions.
3. Propose Add only for a missing record. For Update name the existing row, matching basis, exact old/new fields and reason. Omit unchanged records from patches and record their explicit version-bound unchanged disposition. Every selected input needs exactly one proposal, unchanged disposition or hold; omissions do not count as no change. Preserve unrelated content.
4. Preserve approved Action, Why Review and evidence exactly. Keep historical purpose, recipient, amount, support type and dates. Current access goes in an access field. If a legacy field mixes meanings, request a Funding Reviewer-authored migration or propose a separate field; do not erase history. Historical factual corrections require evidence, explicit supersession and renewed source review.
5. Check relationship conflicts against the supplied context. A planned introduction remains planned. If tracker facts change the right substantive action, hold the row and return the exact conflict to Funding Reviewer through the coordinator. Revised substance needs fresh dependent checks and human source approval.
6. Return the complete dispositions and patches for a fresh reconciliation review and the Researcher's separate accept/hold/correct decision. No web, live edit, outreach or invented acceptance.

For translated names, abbreviations or spelling variants, identify the same legal funder from the approved case's aliases and supporting identity evidence (for example, an official bilingual name or a shared authoritative organization identifier). State both names and the evidence in `match_basis`. Do not merge on translated words, spelling similarity or a shared place alone. If the approved bundle lacks identity evidence, use an explicit hold and a specific identity question for Funding Reviewer. Do not use web access to solve the ambiguity yourself. An established alias maps to the existing row, so it does not create a duplicate Add.
