# Milestone 4 work plan

Started 8 December 2026. The instructor graded `3696a13`; this work started from the later version `f134bbd` already on GitHub.

## Steps and checks

1. Read the instructor's comments and check access to the same private repo. Keep the original run intact. Map each comment to a fix or a reason it remains open.
2. List the system's inputs. Make a small fictional version of each in the same format. Add one normal case and up to three tricky cases, each changing one thing. Check names, keys, columns and the file inventory.
3. Add an offline test command. Keep relationship notes and tracker rows out of discovery. Label all scripted replies as tests and keep the usual review steps.
4. Run the normal case and at least one tricky case with separate agents. Read the outputs against the five quality standards. Save failures, fix the instructions or handoffs, and rerun the affected stages.
5. Append the Revision Log. For each row, name the problem, whether it came from the model or design, the changed file, and the result after the fix.
6. Check the final files, run the automated tests, and merge the changes on GitHub. Confirm the submitted link points to that repo.

## Completed

- [x] Instructor feedback, graded version and repo access checked.
- [x] Fictional inputs match the required formats; every file is listed in the test README.
- [x] Normal and withdrawn-call runs completed, with failed attempts and reruns saved.
- [x] Eight revision rows cover the fixes and the blocked OpenCode check.
- [x] All 80 automated tests passed. Checks also covered private input separation and preservation of tracker history.
- [x] Changes merged and the repo link submitted to Canvas. Before submission, all 111 changed files matched the checked local copies and all 103 untouched files were preserved. See [the initial Milestone 4 pull request](https://github.com/avcheng0804/first-test/pull/1).

The tests used made-up data and scripted approvals. They did not approve real prospects, contact funders or change a live tracker. The live OpenCode comparison remains blocked by provider errors, as recorded in the log.
