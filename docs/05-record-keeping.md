# 5. Record-keeping

Records exist so that a new chat can take over the work without any conversation. A long record does not get read, an incomplete record is useless. So there are two sizes of record.

| | Interim record | End-of-job record |
|---|---|---|
| When | While the job is half done, before the context fills up | When the job is done |
| Steps | 1, 2 and "where it stopped" (step 4 is the organizer's) | All |
| Size | A three-line "where it stopped" | Short; files that did not change are not touched |

**Who does it:** The work chat does steps 1, 2 and 3. The main organizer does steps 4, 5 and 6, based on the work chat's delivery. The author of the user-words file does step 7. In step 8 the work chat proposes a lesson and the lessons author adds it. The main organizer starts step 9. For an interim record, the work chat writes "where it stopped" into its own report and leaves one line in the inbox; it does not touch `STATUS.md`.

"Save the record" means **only the record**. No new job, research or fix is started.

## End-of-job record, in order

**1. Test evidence.** The project's single check command runs. The result is one line: measured time, passed, failed, skipped. If it is red, nobody writes "done"; the job stays "in progress" and the name of the first failure goes into the status.

**2. Commit.** First look at the changed files: is there a secret key, `.env*`, personal data, a big file? Then add only the files of this job. The message states the job name and what was done. The commit ID is copied from the command output. Pushing to a remote is a separate decision, and it belongs to the user.

**3. Code graph.** If you use a tool that maps the code, update it now; that way the next chat asks the map instead of searching for files. It runs when the machine is idle, and its output does not go into the repo. If there is no such tool, skip the step.

**4. Status file.** This is the most important step. The top block is refreshed: now, last test line, waiting on the user, next, where it stopped, blockers.

**5. Plan.** The job's row in `PLAN.md` is updated: waiting, in progress, with the user, done, and the date. If the plan changed, the change goes into the change log with its reason. A change that widens the scope is not written without asking the user.

**6. Log.** A dated block at the end of `LOG.md`:

```markdown
## <date> · <job name>
- Done: <with file paths>
- Decision: <decision numbers>
- Test: <line from step 1> · commit: <short ID>
- Not verified: <list or "none">
- Waiting: <who, what>
```

**7. The user's words.** New decisions and statements of direction made during this job are written with their date and **verbatim**. No summarizing, no correcting.

**8. Lessons and memory.** If a new mistake happened, write a lesson ([section 8](08-skills-and-memory.md)). If not, skip the step.

**9. Backup.** Taken and verified if the last one is more than a week old or a major phase has ended ([below](#backup)). Otherwise skipped.

**10. Short report.** A few lines to the user: what is finished, what is not verified, what is expected from them.

This sequence is available as a ready-made skill: [save-record](../templates/en/skills/save-record/SKILL.md). Once installed, it runs with `/save-record`.

## What "done" means

The definition of done is written in the brief before the work starts. Every item is tied to evidence: a test name, a measurement file, a screenshot.

- An item without evidence is written as "not verified".
- A subagent saying "done" is not evidence. Numbers and tests are reproduced in the chat that gave the job.
- An item marked "not measured" is not left open. Either it gets measured or it becomes a job with a known owner.

## When to make an interim record

- When the chat's context is about 60 percent full (half, for the organizer). Work does not continue in a full chat.
- If the computer is about to be shut down or the user is taking a break.
- Right before a risky change.

"Where it stopped" is three lines: the last finished step, the next step, and information that is at hand but not yet recorded.

## Chat transcript

The transcript is the full text of the chat. Sometimes the reason for a decision exists only there.

- Take the transcript only of a chat whose work is really finished. The transcript of a running chat is incomplete.
- The transcript goes into a dated folder, and the hash (SHA-256) of the copy is compared with the original.
- Transcripts **never** go into the repo or outside. They contain paths, personal statements and sometimes secret values.
- When searching a transcript, do not use a pattern with unbounded repetition; it can hang on a file with very long single lines. Search for a fixed word.

## A finished chat

1. Is its work really finished? Look at its delivery, not at its last message: was the branch merged, did the verdict arrive, is there an open question?
2. Open points in the delivery are tied to a job. They do not disappear with the chat.
3. The transcript is taken, `STATUS.md` and the plan are updated.
4. The chat is archived. "Save" is not permission to archive; the two are requested separately.
5. A chat is deleted only on the user's explicit word. Branches and worktrees are not deleted automatically.

If several chats are closed together, make a single list: chat, its job, its delivery, whether it was merged, what is still open.

## Backup

Syncing is not a backup: a deleted file is deleted on the other machine too. A remote repo only holds what was committed and pushed. Backup is a separate step, and it is part of the end-of-job record.

```bash
python -I "<method>/templates/backup.py" --repo "<repo>" --plan "<plan>" --to "<big-data>/backup"
```

[backup.py](../templates/backup.py) looks for the newest intact backup of the same repo and plan, so several projects can share one folder. If it is younger than seven days it skips; if older it takes a new one and verifies it, so you can call it in every end-of-job record. At the end of a major phase, run it with `--force`. It never deletes anything.

| What | How | How it is verified |
|---|---|---|
| Code | `repo.bundle`: all branches, tags and the latest shelved work (stash) | `git bundle verify` in an empty repo and a comparison of the branch list |
| Plan folder | `plan.zip`, dated | File list and content checksum |
| Hash of both | `SHA256.txt`; written last, without it the backup is unfinished | Computed again wherever it is copied |
| Raw data that cannot be regenerated | By hand, a second copy | File count and hash |
| Transcripts, approved images | By hand, together with `<big-data>` | File count and hash |

- **3-2-1:** three copies, two separate physical disks, one of them somewhere else. With two computers the easiest way is to copy the dated folder to the other machine's disk. Two partitions of one disk count as one disk.
- **Uncommitted work is not in the backup.** The script prints a `WARN` for each worktree. Make an interim record first.
- **Also not included:** ignored files such as `.env`, submodule contents, Git LFS files, links and empty folders in the plan, and `node_modules`, `.git`, `.stversions` and `__pycache__` inside the plan. The script warns about what it finds, except empty folders; copy what you need by hand.
- **A backup is private too.** It carries the plan and the code; do not put it anywhere public. A bundle taken with `--all` contains the stash, so it is not given to others; delivery bundles are made as in [chapter 13](13-two-computer-setup.md).
- **The script does not delete old backups.** When space runs low, make a list and let the user choose. Keep the last four and the end of every major phase.

**Restore drill**, once a month and right after setup. A backup that has never been opened does not count:

```bash
git clone "<backup>/<date>/repo.bundle" "<empty-folder>/repo"
git -C "<empty-folder>/repo" fsck
python -m zipfile -e "<backup>/<date>/plan.zip" "<empty-folder>/plan"
```

Then give a new chat only the path of the restored `STATUS.md`; if it can carry on, the backup works.

## Bulk changes and deletion

- Before a job that changes many files at once, take a snapshot of the folder; compare the result with the snapshot.
- Moving is three steps: copy, compare counts and hashes in both directions, then remove the source.
- Before deleting, scan for links (junction, symlink) **inside** the folder at every level. A link can point to a folder that must not be deleted.

## How to tell it works

Give a new chat only the path to `STATUS.md` and ask "where do we stand?". If it answers correctly, the record is good enough. Anything it leaves out shows that one of the record steps was skipped.
