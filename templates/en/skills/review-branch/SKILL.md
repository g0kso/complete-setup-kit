---
name: review-branch
description: Reviews a branch written by another chat as an independent reviewer and writes a verdict file (ACCEPT, CONDITIONAL, REJECT). Use when asked to "review this branch" or "give a verdict". Do not use if you wrote the branch yourself.
argument-hint: "<branch> <brief path>"
---

# Review a branch

If you wrote this branch, stop and say so: the author cannot review it. Do not change product code, do not merge, do not `git push`.

1. **Identity.** Do the branch tip and the common ancestor match the line in the inbox? If not, stop.
2. **Read.** The brief, `<project>-lessons`, then the diff: `git diff <base>...<branch>`. Read the opinion of the chat that wrote it last.
3. **Scope.** Does the diff contain files that are not in the brief? Is there a changed test expectation or threshold, and where is the permission for it?
4. **Try it merged.** Merge it with the merge tip in a separate, temporary worktree. A branch that is green on its own is not enough.
5. **Run.** Lock and gate first. Write by name which suites you ran and which you **did not run**. Passed, failed and skipped separately.
6. **Remove the rule.** In the temporary worktree, remove each part of the fix one at a time. If no test turns red, that part is not being tested; write a finding.
7. **Look for the worst.** Look at the three worst cases, not the average.
8. **Verdict.** In the format of `<method>/templates/en/review-verdict.md`, under `<plan>/reports/<job>/`. Every finding has the file and line, the step that triggers it, and the effect the user sees.
9. **Notify.** One line to the inbox: `REVIEW · <job> · <verdict> · <file path>`.

Something you cannot prove is not a finding; write it separately as a "suspicion".
