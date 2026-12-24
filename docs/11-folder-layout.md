# 11. Folder layout

Everything has one known place, so chats do not waste time looking for files. The layout is split into six roots. They are separate for this reason: some travel with `git`, some travel by sync, and the others do not travel at all.

## Six roots

| Root | What it holds | How it travels |
|---|---|---|
| `<repo>` | Only code, tests and project rules | `git` |
| `<plan>` | Status, decisions, inbox, briefs, reports | Sync |
| `<trees>` | One worktree per chat | Does not travel, is recreated |
| `<lock-root>` | Heavy work lock, queue, gate script | Does not travel, separate on each machine |
| `<method>` | A copy of this repo: documents, templates | `git` or by hand; same path on both machines |
| `<big-data>` | Video, raw measurements, packages, transcripts, backups | By hand, comparing hashes |

## The whole tree

```
<repo>/
  CLAUDE.md                     rules every chat reads
  .claude/
    skills/<skill>/SKILL.md     project skills
    agents/<agent>.md           subagent definitions
  docs/COMMANDS.md              long command descriptions
  <source and test folders>

<plan>/
  STATUS.md                     front door: where we are right now
  PLAN.md                       jobs, order, status, change log
  DECISIONS.md                  numbered decisions
  SKILL-MAP.md                  which skill for which job
  LOG.md                        dated log, append-only
  USER-WORDS.md                 the user's words, verbatim
  INBOX-PC-A.md                 inbox written by PC-A
  INBOX-PC-B.md                 inbox written by PC-B
  HEARTBEAT-PC-A.txt            "I am alive" line, one per machine
  HANDOVER-<topic>.md           handover notes
  briefs/<job>.md               brief written before the chat is opened
  reports/<job>/                report, verdict, measurement table, small images
  outgoing-PC-A/                bundles delivered by PC-A
  outgoing-PC-B/                bundles delivered by PC-B
  setup/                        setup notes and scripts for both machines
  archive/<year-month>/         briefs and reports of closed jobs

<trees>/<job>/                  one branch, one chat
<trees>/gpt-<job>/              separate copy that GPT works in

<lock-root>/
  gate.py
  queue/                        heavy jobs waiting their turn
  heavy-lock/                   exists only while the lock is held

<big-data>/
  images/<job>/                 prompts/ refs/ candidates/ approved/ IMAGES.md
  recordings/  measurements/  packages/  transcripts/  backup/
```

Do not create all of it on day one. [install.py](../install.py) sets up only what is needed: `STATUS.md`, `DECISIONS.md`, `SKILL-MAP.md`, the inbox, `briefs/`, `reports/` and the gate script. The rest is created when first needed.

## Rules

- **The plan lives outside the code repo.** If the status note looks different on every code branch, nobody can know which one is right. Outside, there is a single copy and it does not wait for a commit.
- **Every trace of a job carries the same name.** The brief is `briefs/<job>.md`, the report `reports/<job>/`, the worktree `<trees>/<job>/`, the branch `work/<job>`. Anyone who knows the job name can find every part of it.
- **Job names are short and plain:** a sequence number and a topic, for example `014-login-form`. No non-ASCII characters and no spaces; some tools choke on them.
- **`STATUS.md` is the front door.** It does not hold long text, it points the way. If nothing links to a file, that file counts as lost.
- **Heavy files do not go into the plan.** Sync copies them to every machine. The report states only the path and the hash.
- **A finished job is not deleted, it moves to `archive/`.** Deletion happens on the user's word.
- **Write access is defined.** Only the main organizer writes to `STATUS.md`, `PLAN.md` and `DECISIONS.md`. Inside `reports/<job>/`, that job's chat writes the report and the independent reviewer writes the verdict.

## Claude Code's own folders

| Path | What |
|---|---|
| `~/.claude/skills/` | Skills seen by all projects on that machine |
| `~/.claude/agents/` | Subagents seen by all projects on that machine |
| `~/.claude/projects/<project>/memory/` | Persistent memory; the `MEMORY.md` index is here |
| `<repo>/.claude/` | Skills, agents and settings of this project only |

Skills and agents specific to the project are kept under `<repo>/.claude/` and committed. That way they reach the second computer and every worktree on their own.

## From one project to many

If you have more than one project, create one `<plan>` folder per project under a shared root. A rule that applies to all projects (such as the model and effort table) lives in **one** file at the shared root, and the projects link to it. A copied rule drifts apart within two weeks.

## How to tell it is working

- Give a job name; the chat should find the brief, the report and the branch without searching.
- [health-check.py](../templates/health-check.py) should find no `.git`, `.env` or conflict copy in the plan folder.
