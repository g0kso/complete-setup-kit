---
name: <project>-lessons
description: Mistakes that happened in this project and the rules that prevent them from happening again. Load when starting any job and before saying "done" or "BRANCH WRITTEN".
---

# Lessons: <project>

**How to use:** When starting a job, read the lessons for your area. Before delivery, apply the "HOW TO CATCH IT" line of those same lessons to your own work and write the result in the delivery.

| Your job | Read |
|---|---|
| Every job | 1, 2, 3 |
| <area> | <lesson numbers> |

### 1. The green test proved nothing

- **MISTAKE:** The test stayed green even with the fix removed; it never reached the code that was fixed.
- **RULE:** The test for a fix must be seen red without the fix.
- **HOW TO CATCH IT:** Temporarily undo the fix and run the test. If it does not turn red, the test is not evidence.

### 2. The base was assumed

- **MISTAKE:** The commit in the brief and the tip of the worktree were different; the work was written on top of old code.
- **RULE:** The first command is `git rev-parse HEAD`, and its output is compared with the brief.
- **HOW TO CATCH IT:** Does the delivery state the base and the tip, and does `git merge-base` give the base in the brief?

### 3. An item marked "not measured" got in

- **MISTAKE:** The delivery said "not measured", and it was merged without anyone asking.
- **RULE:** Every "not measured" and "not verified" is either measured or becomes a job with a named owner.
- **HOW TO CATCH IT:** Before merging, search the report for these two phrases.

## Adding a lesson

1. The work chat writes `## LESSON` in its delivery; if there was no mistake, it says "none".
2. Only one chat writes to this file. Format: MISTAKE, RULE, HOW TO CATCH IT.
3. The mistake must have happened, have evidence and be repeatable in another job.
4. A mistake with the same root cause is added to the existing lesson. When the file passes 150 lines, lessons are merged.
