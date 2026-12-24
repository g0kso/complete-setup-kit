# 6. Scanning and review

There are two separate jobs. A **review** looks at a single change before it is merged. A **full scan** looks at the whole product to find existing bugs. In both, the chat that looks does not write code.

## Independent review

Authors cannot see their own assumptions. The reviewing chat must not have written the work, must not treat the result in the delivery as evidence, and must produce the numbers itself.

### Steps

1. **Pin down what is being reviewed.** Write down the branch, the tip commit and the base commit. Compare the tip with the ID in the inbox.
2. **Trial merge.** The branch is tried on the **current merge tip**, not on its own base. Two branches that are green on their own can be red together. Git Bash; the first command needs Git 2.38 or later:

   ```bash
   git merge-tree --write-tree <merge-tip> <branch>     # any conflicts? does not touch files
   git worktree add --detach <temp-folder> <merge-tip>
   git -C <temp-folder> merge --no-commit --no-ff <branch>
   ```

3. **Reproduce a known number.** Get the result of an earlier delivery again with the same test setup. If it does not match, the test setup is wrong; no new result is written.
4. **Read the diff.** Do not look only at the changed lines; find every place that reads that field.
5. **Run the tests.** The branch's tests, tests that use the changed shared file, and tests that expect the old text or number.
6. **Remove the rule.** The mutation step below.
7. **Four-column comparison.** Base (where the branch split off), branch, merge tip (without the branch), trial merge (with the branch in it). Before saying "there is a regression", measure the base with the same input too; the defect may not come from the branch.
8. **Write the verdict.** Together with what you did not run.

### Does the test really protect

A green test proves that it protects a rule only if it turns red when the rule is broken. In a temporary copy, the reviewer removes each part of the fix **one at a time**:

| Removed part | Tests that turn red | Real effect |
|---|---|---|
| None (control run) | Must be 0 | |
| The whole fix | | |
| Only `<part>` | | |

- A part whose removal turns no test red is a finding: a test gap.
- The test must fail with the message of its own assertion. A test that fails with a compile error is not evidence.
- If every test fails after the break, the break is wrong.
- If the tool caches transformed files, turn the cache off for the removal run; otherwise the break leaks into the next run.
- Removal is done only in a temporary copy.

### How to read numbers

- **"0 failed" is a result only together with "passed > 0".** A run that opens no tests also says "0 failed".
- The number is read from the test tool's **JSON output**, not from the screen.
- Delete the old JSON before the run. If the run never starts, the old result is taken for a new one.
- `<command> | tail` returns the exit code of `tail`. Take the exit code right after the command.
- Write down the number of skipped tests too. An assertion skipped because the environment is missing something does not count as passed.
- A test that fails on a timeout under load is rerun alone on an idle machine and named in the verdict. The time limit is not raised.

### The verdict file

[Template](../templates/en/review-verdict.md). The first line is the verdict:

| Verdict | Meaning |
|---|---|
| **ACCEPT** | No product defect; there may be small suggestions |
| **CONDITIONAL** | Merged once the written conditions are met; conditions are itemized and measurable |
| **REJECT** | There is a defect; how to trigger it is written down |

Then:

- **The three worst numbers.** The worst case, not the average. Next to each number stand its conditions and its value on the base.
- **Findings.** Severity, file and line, how it is triggered, what the user sees, suggestion. "I saw it in the code" and "I saw it by running" are written separately.
- **What I did not run.** Never left empty. This is where the reader learns what they cannot rely on.
- **Reproduction.** The command and the test setup folder.

### How many rounds

- A fix commit is reviewed too, but only the diff of the fix.
- If only low-severity findings remain, the round closes; the low ones go on the list.
- If the second attempt at the same defect also fails, there is no third. First the cause is measured, then the organizer decides.

## Thresholds and expectations do not change

**No threshold, expected result, recording or assertion is changed to make a test pass.**

- If an expectation really has to change, run the whole related set first and then make a list: file, line, old, new, reason. The organizer approves the list.
- An approved change is a separate commit and the last one. A line that is not on the approved list does not change.
- A known defect is not deleted. It is marked as "expected red", and a second test that holds **today's value** is placed next to it; otherwise nobody notices if the defect grows.
- The source of an expected number is written next to it: which measurement, which decision.
- Loosening a check so that it also accepts bad input is not a fix.

## Full bug and logic scan

Done at regular intervals and after big merges. It is read-only.

1. **Limit the scope by path.** Not file by file, but along the path the user takes: startup, setup, main task, result, exit, reopening.
2. **Read the old findings first.** A known finding is not written again.
3. **Look for these along the path:**
   - a waiting or error state with no way out
   - input dropped without telling the user why (silent rejection)
   - data that gets corrupted or lost when interrupted
   - a time limit that does not work under the slowest real conditions
   - a defect fixed on one screen but still present on another that uses the same code
   - a swallowed error, a result that confuses "0" with "could not be measured"
   - behavior that two branches changed together
4. **Write every finding in the same format:** file and line, how it is triggered, what the user sees, severity, whether it was seen by running or in the code.
5. **Let a second reviewer filter.** Scans also produce false alarms. Another chat tries to disprove each finding; those that survive go on the list.
6. **Leave no finding without an owner.** Every finding goes to a job, to the "later" list, or to the "will not fix" list with a reason.

To keep it short, a scan can be split into areas and run side by side. The areas do not overlap, each chat writes its own report, and one chat combines them.

## Merging

- Branches are taken in order, one at a time. For every topic it stays clear which commit to revert.
- **All tests** run on the merged result. Running only the folder the branch touched misses the places that use that code.
- The "BRANCH MERGED" message names the test groups that were not run.
