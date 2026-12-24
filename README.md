# Complete Setup Kit

### for Claude Code: many chats, two computers, one tower

**English** · [Türkçe](README.tr.md)

**Everything you need to run a project with many Claude Code chats: skills, subagents, records, backup, a second computer and GPT.** One command installs the core.

| In the kit | |
|---|---|
| **Installed by one command** | 4 skills, 4 subagents, a `CLAUDE.md` skeleton, status, decision and inbox files, a skill map, the heavy-work gate |
| **Ready to run or copy** | verified backup, health check, first messages for 9 kinds of chat, brief, review and image templates |
| **Set up by following a guide** | second computer with shared files, keyboard and mouse; GPT (Codex) as a second pair of eyes; 132 public skills with links |
| **Explained** | 16 short chapters, in English and Turkish |

One chat is easy. With six, two of them edit the same file, one works from yesterday's plan, one says "done" without running the tests, and the measurement you were waiting for is ruined because another chat started a build.

The chats are not the problem. Nobody is in the tower. This kit is the tower: roles, files, skills and small scripts that let many chats work on one project, on one or two computers.

```
                      YOU                 own the airline, have the last word
                       |
                   THE TOWER              one organizer chat: decides, writes no code
                 /     |     \
            flight   flight   flight      one chat, one job, own branch
                 \     |     /
                  THE RUNWAY              one heavy job at a time
                       |
                  INSPECTION              a chat that did not write the work
                       |
                  MAIN BRANCH
```

## How the airport works

| At the airport | Here | File or folder |
|---|---|---|
| Tower | The organizer chat. Gives numbered decisions | `DECISIONS.md` |
| Flight plan | The brief a chat gets before it starts | `briefs/` |
| Flight | A work chat with its own branch and folder | git worktree |
| Radio | One inbox per computer, one line per message | `INBOX-PC-A.md` |
| Runway | The lock for heavy work: tests, builds, measurements | `heavy-lock/` |
| Holding pattern | The queue in front of the lock | `queue/` |
| Inspection | An independent chat: ACCEPT, CONDITIONAL or REJECT | `reports/` |
| Flight log | The state a new chat reads to carry on | `STATUS.md` |
| Black box | A backup that is verified when it is made | `backup.py` |
| Incident reports | Mistakes we made and the rule each one left | [chapter 9](docs/09-mistakes.md) |
| Second airport | Your other computer | [chapter 13](docs/13-two-computer-setup.md) |

The airport is only for remembering the idea. The chapters use the plain words: organizer, work chat, lock, record.

## Before and after

| Without a tower | With one |
|---|---|
| Two chats change the same file | Each job lists the files it may write, on its own branch |
| "Done", but nobody checked | "Done" and "verified" are separate words; proof is a test line |
| The chat that wrote the code approves it | A chat that did not write it gives the verdict |
| A build starts in the middle of a measurement | `gate.py` answers `OPEN` or `CLOSED` before anything heavy |
| The context fills up and the plan is gone | A new chat reads `STATUS.md` and carries on |
| The most expensive model does everything | Collecting, building and deciding go to different models |

## One job, start to finish

1. You tell the organizer what you want.
2. `/write-brief` turns it into a flight plan: goal, allowed files, a measurable finish line, the model.
3. A new chat does the job on its own branch. Before the tests it asks the gate.
4. It leaves one line in the inbox and a report with what it did **not** verify.
5. Another chat runs `/review-branch` and writes a verdict.
6. The branch is merged and `/save-record` updates the log.

## What is inside

| Part | Where |
|---|---|
| One-command installer; never overwrites a file | [install.py](install.py) |
| Four ready skills: records, briefs, branch review, lessons | [templates/en/skills/](templates/en/skills/) |
| Four subagents: builder, reviewer, light reviewer, test runner | [templates/en/agents/](templates/en/agents/) |
| Ready first messages for nine kinds of chat | [first-messages.md](templates/en/first-messages.md) |
| Two computers: Syncthing, Deskflow, code delivery, step by step | [chapter 13](docs/13-two-computer-setup.md) |
| Scripts: heavy-work gate, health check, verified backup | [gate.py](templates/gate.py), [health-check.py](templates/health-check.py), [backup.py](templates/backup.py) |
| Which job goes to which model, step by step | [chapter 7](docs/07-models-and-effort.md) |
| Every public skill we used, with original links | [chapter 14](docs/14-skill-catalog.md) |
| Making, versioning, approving and archiving images | [chapter 15](docs/15-images.md) |
| Connecting GPT (Codex) as a second reviewer and extra hands | [chapter 16](docs/16-connecting-gpt.md) |
| Real process mistakes and the rules they led to | [chapter 9](docs/09-mistakes.md) |

## Who it is for

- People who work alone but have several chats busy at the same time.
- People whose chats break each other's work, run on stale information, or say "done" when it is not.
- People who want to put a second computer to work.

If your job fits in a single chat, you do not need this. Take only the [project CLAUDE.md skeleton](templates/en/project-CLAUDE.md) and the [record order](docs/05-record-keeping.md).

## Five core ideas

1. **Decisions come from one place.** Chats do the work and bring proposals. One organizer makes the binding decisions and numbers them.
2. **Chats forget, files stay.** Status, decisions and deliveries go into files. A new chat must be able to continue by reading files alone.
3. **The author does not review.** A chat that did not write the change looks at every change.
4. **"Done" and "verified" are different words.** Work without proof is written down as "not verified".
5. **The machine is shared.** Heavy work queues up; nobody loads the machine while something is being measured.

## Quick start

**You need:** Claude Code, Git 2.38 or later, Python 3. On Windows also Git Bash (comes with Git). These steps are for one computer; add the second one with [chapter 13](docs/13-two-computer-setup.md) once the setup runs smoothly.

1. **Pick four places.** `<method>`: your copy of this repo; keep it somewhere permanent, because installed files point to it. `<repo>`: your project. `<plan>`: status, decisions, inbox and reports; a new folder outside the repo. `<lock-root>`: where the heavy-work lock lives; outside the repo and outside synced folders.
2. **Try it first.** The command lists what it would write and writes nothing (`python3` on macOS and Linux):

   ```bash
   cd "<method>"
   python -I install.py --name my-app --machine PC-A --repo "<repo>" --plan "<plan>" --lock "<lock-root>" --backup "<backup>"
   ```

   `<backup>` is a folder on another disk; leave `--backup` out if you do not have one yet.

3. **Install.** Run the same command with `--apply`. Existing files are left alone; if the project already has a `CLAUDE.md`, copy what you need from the [skeleton](templates/en/project-CLAUDE.md) yourself.
4. **Fill in CLAUDE.md.** Red lines first, then your check command. Delete the lines for parts you did not set up. Then commit; files that are not committed do not exist in separate worktrees.
5. **Try the gate.** `python -I "<lock-root>/gate.py" light test` must say `OPEN`. Do not create the `heavy-lock` folder by hand: its existence means "the lock is taken".
6. **Give access to the folders.** `<plan>`, `<lock-root>` and `<method>` are outside the project, so chats will ask for permission. Add only these three, plus the backup folder if you gave one: `claude --add-dir "<plan>" "<lock-root>" "<method>"` or `permissions.additionalDirectories` in settings. Do not switch permissions off altogether.
7. **Open the organizer.** A new chat in the project; its [first message](templates/en/first-messages.md) is ready. Typing `/` should show `save-record`, `write-brief` and `review-branch`.
8. **Give the first job.** The organizer writes a brief with `write-brief`, a separate chat does the job, a third chat reviews it with `review-branch`. If the verdict is ACCEPT, the branch is merged and recorded with `save-record`.

Once this works, add the rest in order: heavy-work queue, lessons, skill map, follow-up chat, GPT, second computer. Do not use everything on day one; each part solves a problem caused by its absence.

## Map

| Path | What |
|---|---|
| [docs/01-architecture-and-roles.md](docs/01-architecture-and-roles.md) | Roles, who decides what, "one head" |
| [docs/02-communication.md](docs/02-communication.md) | Inbox, decision numbers, status file, handover |
| [docs/03-two-computers.md](docs/03-two-computers.md) | File sync, one keyboard and mouse, splitting work, code delivery |
| [docs/04-heavy-work-lock.md](docs/04-heavy-work-lock.md) | Heavy and light work, lock, queue, gate script |
| [docs/05-record-keeping.md](docs/05-record-keeping.md) | End-of-job record, interim record, transcripts, archive, backup |
| [docs/06-review-and-scanning.md](docs/06-review-and-scanning.md) | Full scan, independent review, verdict file |
| [docs/07-models-and-effort.md](docs/07-models-and-effort.md) | Which job on which model, effort, usage limits |
| [docs/08-skills-and-memory.md](docs/08-skills-and-memory.md) | Skill map, lessons, CLAUDE.md, persistent memory |
| [docs/09-mistakes.md](docs/09-mistakes.md) | Real process mistakes and their rules |
| [docs/10-templates.md](docs/10-templates.md) | Which template when, and how to fill it in |
| [docs/11-folder-layout.md](docs/11-folder-layout.md) | The whole folder tree, what lives where |
| [docs/12-opening-chats.md](docs/12-opening-chats.md) | Kinds of chats, opening order, handover, closing |
| [docs/13-two-computer-setup.md](docs/13-two-computer-setup.md) | Setting up the second computer step by step |
| [docs/14-skill-catalog.md](docs/14-skill-catalog.md) | Skill catalog and how to install |
| [docs/15-images.md](docs/15-images.md) | Image brief, folders, choice, acceptance, paid tools |
| [docs/16-connecting-gpt.md](docs/16-connecting-gpt.md) | Connecting GPT, giving it work, testing the result |
| [templates/](templates/) | Templates, skills, subagents (`en/`, `tr/`) and shared scripts |

## Glossary

| Word | Meaning |
|---|---|
| The user | The human who owns the project. Has the last word. |
| Organizer | The chat that hands out work and decides. Writes no code. |
| Work chat | A chat that does one job. |
| Independent reviewer | A chat that did not write the work and only reviews. |
| Decision | A binding sentence, numbered and written down by the organizer. |
| Verdict | The reviewer's result: ACCEPT, CONDITIONAL or REJECT. |
| Merge chat | The chat that brings branches into the main branch. |
| Base | The commit the job was built on; where the branch split off. |
| Tip | The last commit of a branch. |
| Merge tip | The current commit where merged branches come together. |
| Lock | The folder that shows heavy work holds the machine (`heavy-lock`). If it exists, the lock is taken. |
| Method folder | The copy of this repo on your computer (`<method>`). |
| Worktree | A separate folder of the same repo with its own branch (git worktree). |
| Lock root | The folder that holds the lock, the queue and the gate script. Always exists. |

## What we checked, and what we did not

- **Checked:** the installer, gate, health check and backup were run in throwaway folders on Windows, including a restore. A chat that did not write them reviewed the scripts and tried to break them; what it found was fixed.
- **Checked:** every link in the skill catalog opened on 24 December 2026.
- **Not checked:** macOS and Linux. The Codex commands follow the official docs but were not run for this repo.
- **Not measured:** how much faster you will be. We have no number, so we give none.

## Making it yours

- File names and numbers (15 minutes, 60 percent) are starting values. Measure in your own project and change them.
- Commands marked `bash` are for Git Bash, those marked `powershell` for PowerShell.
- Every `<like this>` is a place for you to fill in.
- Claude Code's commands and settings change. Current information: [Claude Code docs](https://code.claude.com/docs).

## License

[MIT](LICENSE): use it, change it, share it; keep the license text. The skills listed in chapter 14 belong to their authors and have their own licenses.

This is an independent project. It is not a product of Anthropic or OpenAI and is not affiliated with them.
