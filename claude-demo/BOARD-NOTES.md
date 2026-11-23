# Small map changes for the Charlie demo

Keep the existing five lanes and three agent roles. The current Section 7 is a useful account of the original prototype. These changes have been prepared but not applied to Figma.

1. Change the title to **Funding prospect research**. Add **Demo case: Appalachian mining maps** as a subtitle. The original Balearic run can remain as an example elsewhere on the board.
2. Replace the orange legend's **first path to build** with **path demonstrated**. Do not use that color to imply every run or human decision is complete.
3. Expand the initial brief box: work, users, amount/timing if known, applicant/partner role and exclusions. Mark the current brief as exploratory where those facts are missing.
4. Keep relationship context as a separate input to Funding Reviewer after discovery. Label it **current grants, invitations and relationship notes, with source/date**. An ongoing grant and a closed unsolicited route can both be true.
5. Add **decision-brief.md + source-review.md** beside the existing qualification output. Keep the human source-check diamond. The coordinator now does an assistant check to help prepare that review; it does not replace the user's decision.
6. Rename the dated mock tracker input **dated tracker snapshot (mock for demo)**. The script copies research fields into proposed-rows.csv after Tracker Reviewer's proposed decisions. This changes file handling, not who owns the judgment.
7. Keep manager pursuit approval below the demonstrated research path. Add a one-round correction limit for the demo, with unresolved source issues held for the user.

The current live map was inspected on 23 November. It already has labeled handoffs, a funding-evidence check, human source review, conflict returns and final decisions. The proposed independent checker from the broader system assessment is not a fourth agent in this demo. The coordinator supplies the extra source assessment.

## A short walkthrough

“I start with one piece of work we want funded. The first agent traces comparable funded projects. The second checks the funders' terms and our relationship context. I review the claims, and the last agent proposes changes to a tracker copy. The summary is what I want your feedback on: does it give you a useful next decision, and what context or judgment is missing?”

Useful questions for Charlie:

- Is the funding need specific enough to guide the research?
- Does the summary tell you why a prospect deserves attention?
- What current relationship context would change the next action?
- Which judgments should stay with us, and which checks are repetitive enough to automate?

The demo is meant to get feedback on this workflow. Comparison with a normal Claude session and proof of time saved are later work.
