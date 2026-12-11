# Final recording walkthrough

Use a new run on `test-data/normal`. The demo must start during the recording; saved test outputs are preparation evidence only.

## Before recording

- Open this repo in the host you will use. Check that the model connection works and note the displayed model name.
- In OpenCode, rehearse `/run-demo normal`. Use a different new run name for the recording.
- If OpenCode still cannot connect, use Codex and ask: "Follow `.opencode/commands/run-demo.md` with the normal case in this repo. Start a new run and wait for my actual source and tracker decisions." The December 11 OpenCode attempt stopped at a provider usage limit before any worker ran.
- Keep the slides, project folder and model session ready. Close unrelated apps and tabs and turn on Do Not Disturb. Check that no credentials or real personal records are visible.
- The input uses fictional funders and a coastal mapping project. Expected results are a supported next step for an open call and a cautious check of a possible introduction. A fresh run may vary; check what it actually produces.

## During the recording

1. Present the nine slides, about five minutes in total, then switch to the project without ending the recording.
2. Show `AGENTS.md`, `.opencode/agents/`, `.opencode/skills/` and `.opencode/commands/`. Explain the three main jobs and the separate reviewers.
3. Open `test-data/normal/public-brief.md`. Show the proposed work, the approval condition and the missing facts.
4. Enter `/run-demo normal`. Say which host and model are in use. If the model name is unavailable, state that.
5. As each agent finishes, open its `work/active/<role>/output.json`. The coordinator saves earlier handoffs in `work/runs/<run-name>/revisions/`. These are the current system's handoff files; the old `drafts/` folder belongs to Milestone 3.
6. At source review, read the displayed evidence, actions and unknowns alongside the original local HTML pages in `test-data/normal/public/`. These are fictional sources, not live websites. Give your own choice for each funder: evidence matches, needs correction, or hold. Do not read a prewritten approval script.
7. At tracker review, inspect each Add or Update and the retained historical fields. Decide whether to accept, hold or request a correction. This is a separate decision and does not write to a live tracker.
8. Open the final views under `work/runs/<run-name>/views/`. Check all five standards below out loud. If the run stops earlier, show the actual stop and explain it.
9. Explain one remaining limit and whether it comes from the model or design. Use what the run shows. If OpenCode is unavailable and you use Codex, explain that its role access limits come from instructions. Treat the missing enforcement check as a host/design limitation.

For the Codex fallback, the limit is: "OpenCode hit its provider usage limit before the agents started. This run uses Codex, where the roles follow access instructions. I have not demonstrated OpenCode enforcing those restrictions."

## Five output checks

- Can I tell why each funder fits and what support the evidence establishes?
- Do the sources support the access route, dates and eligibility claims, with missing facts left unknown?
- Are there duplicate records, and does each Update identify what changed while keeping grant history?
- Does each decision have a supported next step, including a trigger for anything kept on radar?
- Does a proposed introduction stay separate from completed contact, an invitation or permission?

## Explaining the source-reference fix

The clearer agent card helps the model copy references correctly. The code check is the backstop I would keep across models: it rejects a reference that differs from the evidence record. Matching the reference does not prove that the source itself is true.

## Submission

The final needs one screen-and-voice recording: slides followed by a fresh run. Upload it with link-viewing enabled and test playback in a private browser window. Submit the video link and this repo link in Canvas. The repo remains private with instructor access; do not publish it just to match the video's sharing setting.
