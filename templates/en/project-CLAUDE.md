# <project>

<!-- Delete the line of any part you have not set up yet: gate, lessons skill, COMMANDS.md. -->

<One sentence: what it is, who it is for.> Plan and status: `<plan>/STATUS.md`. Detailed commands: `docs/COMMANDS.md` (do not read it end to end, search for the name).

## Red lines

- Deleting, paying, opening accounts, publishing and `git push` happen only on the user's explicit word.
- Secret keys, `.env*` and personal data do not enter the repo.
- Thresholds, expected results and assertions are not changed to make a test pass.
- A denied action is not retried by another route.
- <project specific>

## Rules

- `<check command>` is the first and last step of every job. While it is red, no new work starts and nobody writes "done".
- Test first, then code.
- A result without evidence is written as "not verified".
- Gate before any command longer than one second: `python -I "<lock-root>/gate.py" light <name>`
- Heavy command (the full check command, a build, a measurement): take the lock first, then `gate.py heavy <name>`; release the lock when finished. Procedure: `<method>/docs/04-heavy-work-lock.md`
- The `<project>-lessons` skill when starting a job and before delivery. `write-brief` for briefs, `review-branch` for reviews, `save-record` for record-keeping.
- Dependency direction: <which layer depends on which>
- Versions are pinned; upgrades go in a separate commit.

## Daily commands

| Command | What it does |
|---|---|
| `<check command>` | <types, format, tests> |
| `<single test command>` | |
| `<run command>` | |

## Map

| Folder | What |
|---|---|
| `<folder>` | |

## Common traps

- <something that has cost time more than once, and the right way>
