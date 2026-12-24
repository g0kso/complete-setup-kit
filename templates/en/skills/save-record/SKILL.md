---
name: save-record
description: The project's record-keeping sequence. Use when the user says "save the record" or "save", when a job is finished, or before the context fills up. Only keeps records, does not start new work.
argument-hint: "[partial | full]"
---

# Record-keeping

Only keep records. Do not start new work, research or fixes. Read the latest state of each file before editing it. If `PLAN.md`, `LOG.md` or `USER-WORDS.md` does not exist yet, create it with a single heading.

- **partial** (job unfinished, context about to fill up): steps 1, 2 and "where it stopped".
- **full** (job finished): all steps. Do not touch a file that has not changed.

**What is your role?** If you are a work chat, do not write to `STATUS.md`, `PLAN.md` or `LOG.md`: do steps 1, 2 and 3, suggest a lesson if there was a new mistake (step 8), and write the result to the report in `<plan>/reports/<job>/` and one line to the inbox. If you are the organizer, continue from step 4.

1. **Test evidence.** This is heavy work: take the lock first, and `gate.py heavy <name>` must say OPEN. Run the check command. One line: measured time, passed, failed, skipped. If it is red, the job stays "in progress"; write the name of the first error.
2. **Commit.** Check with `git status --short`: are there keys, `.env*`, personal data or large files? Add only this job's files, by name. Do not `git push`.
3. **Code map.** Update it if the tool is installed and the machine is idle; otherwise skip.
4. **`<plan>/STATUS.md`.** Top block: right now, last check, waiting on the user, next, where it stopped, blockers, not verified.
5. **`<plan>/PLAN.md`.** The job's row: waiting, in progress, with the user, done, and the date.
6. **`<plan>/LOG.md`.** A dated block at the end: what was done, decision numbers, test line, commit, not verified, pending.
7. **`<plan>/USER-WORDS.md`.** New words from the user on decisions and direction, dated and verbatim. If there is a follow-up chat, it writes to this file.
8. **Lessons and memory.** If there was a new mistake, suggest it as a lesson. If not, skip.
9. **Backup.** The organizer, or a chat it assigns: `python -I "<method>/templates/backup.py" --repo "<repo>" --plan "<plan>" --to "<backup>"`. It skips by itself if there is a recent backup. Add `--force` at the end of a major phase. Write any `WARN` and `ERROR` lines in the report.
10. **Report.** At most five lines to the user: what is finished, what is not verified, what is needed from them.

"Done" and "verified" are written separately. The word "save" is not permission to archive, delete or publish.
