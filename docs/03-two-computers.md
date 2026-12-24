# 3. Two computers

A second computer gives you two things: heavy work runs side by side, and review happens on a different machine from the author's. The price is synchronization. In this section the machines are called `PC-A` (main) and `PC-B` (helper). Setup steps: [section 13](13-two-computer-setup.md).

## Division of work

| | PC-A | PC-B |
|---|---|---|
| Decisions | Main organizer | Local organizer; local decisions only |
| Main branch | **Merged only here** | Does not merge; delivers branches |
| Final check, packaging, speed measurement | Yes | Trial run only |
| Independent review | Branches coming from PC-B | Branches coming from PC-A |
| Long scans, research, drafts | | Yes |

A job is owned by one machine. If it changes hands, that is written to the inbox; the two machines never do the same job without knowing about each other. Speed measurements are always taken on the same machine, because numbers from two machines cannot be compared.

## File synchronization

Tool: [Syncthing](https://syncthing.net). It synchronizes files directly between the two computers.

| Folder | Synced? | Why |
|---|---|---|
| Plan folder (status, decisions, inboxes, reports) | Yes, both ways | Shared memory of both sides |
| Delivery folder `outgoing-<machine>/` | Yes, **send only** | A delivered file must not change on the other side |
| Skills and agent definitions | Yes, one way | Single source; the other side is a copy |
| Code repo and `.git` folder | **No** | A half-synced repo gets corrupted; code travels with `git` |
| Worktrees, dependencies, build output | No | Many files, can be regenerated |
| Lock folder | No | Each machine's load is its own |
| Keys, session and identity files, `.env*` | **No** | Syncing multiplies secrets |
| Big raw data | No | Carried by hand with its hash when needed |

"Send only" is a folder type in Syncthing (Send Only). If the other side is also set to "receive only" (Receive Only), changes made there do not spread back.

Rules:

- **One inbox per machine.** Only PC-A writes to `INBOX-PC-A.md`, only PC-B writes to `INBOX-PC-B.md`. If two machines write to one file at the same time, a conflict copy appears and lines get lost.
- Search regularly for files with `sync-conflict` in their name. If one appears, merge the two copies by hand, then find the cause.
- The ignore list (`.stignore`) is not synced; it is set up separately on both machines.
- Synchronization is not a backup. A file deleted on one side is deleted on the other side too.
- An incoming file is not used before it has fully arrived. Compare its hash first.
- After setup, test both directions with one line each: PC-A writes, PC-B answers `READ`; then the other way round.

## Code delivery: branch, bundle file, hash

PC-B does not touch the main branch. It delivers its branch as a single-file [git bundle](https://git-scm.com/docs/git-bundle).

The branch must be committed first; a bundle file does not carry uncommitted changes. On PC-B (Git Bash):

```bash
git rev-parse <branch>
git bundle create <delivery>/<job>.bundle <base>..<branch>
git bundle verify <delivery>/<job>.bundle
cd <delivery> && sha256sum <job>.bundle > <job>.bundle.sha256
```

Then to the inbox: `BRANCH WRITTEN · <branch> @ <tip> · base <base> · <file> · SHA-256 <hash> · not run: <list>`.

On PC-A (Git Bash):

```bash
cd <delivery> && sha256sum -c <job>.bundle.sha256
cd <repo> && git bundle verify <delivery>/<job>.bundle
git fetch <delivery>/<job>.bundle <branch>:refs/heads/incoming/<job>
git rev-parse incoming/<job>
```

- The bundle file carries only the commits after `<base>`. If the receiving side does not have the base, `verify` says so; ask first for a bundle that contains the base.
- The output of the last command must match the tip in the inbox.
- After merging, PC-A sends the new merge tip back the same way and writes "NEW BASE" to the inbox. New branches start from there; a branch in progress is not moved to the new tip (not rebased) unless necessary.

If there is a private remote that both sides trust, `git push` can replace this step. The decision to push to a remote belongs to the user.

## One keyboard and mouse

Tool: [Deskflow](https://github.com/deskflow/deskflow). The keyboard and mouse of one computer also control the other one when the pointer crosses the screen edge.

- The machine with the keyboard and mouse plugged in is the server, the other one is the client.
- Both machines are on the same trusted local network, and connection encryption stays on.
- Put a size limit on clipboard sharing. For us, copying text caused no problems; the connection broke when a large screenshot was copied, and the most likely cause was the unlimited clipboard.
- Do not pass passwords or keys through the clipboard.
- **Limit:** Windows opens the administrator approval prompt and the lock screen on a separate, protected desktop. The shared mouse and keyboard may not reach it. Keep a wired keyboard next to the second machine.

> There are settings that move the approval prompt out of the protected desktop, or that run the client with administrator rights. Both lower your protection: a fake approval window can no longer be told apart from the real one. They are not recommended here. Doing it is the user's own decision; if it is done, note the old value. Turning off the firewall is not a solution either.

## The watchdog

The second machine can drop out silently. A small watchdog script does two things:

- It checks whether synchronization and keyboard sharing are working. It is not enough that the process exists; it checks whether it is **connected**.
- It regularly writes an "I am alive" line to the plan folder: measured time, connection state, free disk space.

[health-check.py](../templates/health-check.py) does the second job. The other machine looks at the time of this file. If the time is old, look for the problem there first. The user sets up the watchdog; a chat does not add a program that runs at startup without the user knowing.

## Disk and backup

- Two partitions of the same disk do not count as two backups. If the disk fails, both are lost together.
- The main backup lives on the other machine's disk or on an external disk, and is verified by hash.
- Worktrees take up space quickly. Set a lower limit for free space; when you fall below it, make a list and ask the user before deleting anything.

## How to tell it works

- Turn PC-B off for an hour. If work on PC-A does not stop, and PC-B finds where it left off from the inbox when it comes back, the setup is solid.
- Open a bundle file from PC-B in a clean clone. The tip must match the ID in the inbox.
