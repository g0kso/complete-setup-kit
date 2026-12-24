# 13. Setting up two computers

[Section 3](03-two-computers.md) explains the reasons and the rules; this section says what to do, in order. The machines are `PC-A` (main) and `PC-B` (helper). Set aside about an hour. The user approves program installs and permission screens; Claude prepares and checks.

## 0. Before you start

- Both machines should be on the same trusted local network.
- The setup on PC-A should already work on its own. Splitting a setup that does not work doubles the problem.
- **Four paths must be the same on both machines:** `<repo>`, `<plan>`, `<lock-root>`, `<method>`. The installed CLAUDE.md and skills write these paths out in full; if they differ, the gate and the templates cannot be found on PC-B. If the user names differ, choose paths outside the user folder.
- Leave PC-B's own keyboard plugged in for a while.

## 1. Tools on PC-B

Git, Python 3, Claude Code and the project's own tools, in **the same versions** as on PC-A. If versions differ, a test that passes on one machine fails on the other. Sign in to Claude Code separately on PC-B; session and credential files are not copied. Put this method repo on PC-B too, at the same `<method>` path.

## 2. Syncthing

1. Install [Syncthing](https://syncthing.net) on both machines and start it. The admin page opens only from that machine: `127.0.0.1:8384`. Do not expose this address to the network.
2. On PC-A choose "Add Remote Device" and enter PC-B's device ID. Approve the incoming request on PC-B. Do not post the ID in a public place.
3. If you want it to stay on the home network only, turn off global discovery and relaying in the settings.
4. If the firewall asks, permission is given **only for the private network** and only for this program. Syncthing uses ports 22000 (TCP, UDP) and 21027 (UDP). Giving this permission is the user's decision.
5. **Before sharing**, set up the ignore list on both machines: put [stignore.txt](../templates/stignore.txt) in the root of every folder to be synced, named `.stignore`. Scanning starts as soon as a folder is shared; a list added later does not take back a key that has already gone across.
6. The `<plan>` folder on PC-B should start empty (only `.stignore`). Do not merge two folders that both have content.
7. Add the folders:

| Folder | PC-A | PC-B |
|---|---|---|
| `<plan>` | Send & Receive | Send & Receive |
| `<plan>/outgoing-PC-A` | Send Only | Receive Only |
| `<plan>/outgoing-PC-B` | Receive Only | Send Only |
| `~/.claude/skills`, `~/.claude/agents` | Send Only | Receive Only |

   The `outgoing-` folders are synced separately, so they are excluded in the `<plan>` list. If PC-B already has skills of its own, make a copy of them first.
8. Turn on file versioning for `<plan>` on both sides ("Simple", 5 versions). It brings back a note deleted by mistake. It works only for changes that come from the other machine; it does not keep what you delete yourself, and it does not replace a backup.
9. Wait until both sides say "Up to Date". Do not go to the next step until `STATUS.md` shows up on PC-B.
10. The user chooses whether it starts automatically at login.

If the skills are specific to the project, there is no need to sync them; they are committed in `<repo>/.claude/` and arrive with `git`.

**Two buttons you do not press:** "Override Changes" and "Revert Local Changes". They replace or delete one side's files wholesale. First find out why the two sides differ.

## 3. PC-B's inbox and gate

On PC-B, after the sync has finished. This installs only its own inbox and the gate script; it stops if `STATUS.md` has not arrived.

```bash
cd "<method>"
python -I install.py --name <project> --machine PC-B --plan "<plan>" --lock "<lock-root>"
python -I install.py --name <project> --machine PC-B --plan "<plan>" --lock "<lock-root>" --apply
```

## 4. Test the sync

- PC-A writes a line to its inbox, PC-B writes `READ` to its own. Then the other way round.
- On PC-B, put a test file in `outgoing-PC-A`; it must not appear on PC-A. Then remove the file.
- Put one machine to sleep, write a line on the other, wake it up. The line must arrive, and no `sync-conflict` file may be created.
- `python -I "<method>/templates/health-check.py" "<plan>"` must finish without errors on both machines.

## 5. Move the repo to PC-B

On PC-A (Git Bash):

```bash
cd <repo>
git status --short
git bundle create <plan>/outgoing-PC-A/start.bundle --branches --tags HEAD
cd <plan>/outgoing-PC-A && sha256sum start.bundle > start.bundle.sha256
```

On PC-B:

```bash
cd <plan>/outgoing-PC-A && sha256sum -c start.bundle.sha256
git clone -b <main-branch> start.bundle <repo>
git -C <repo> status -sb
git -C <repo> rev-parse HEAD
```

The branch name must be `<main-branch>`, and the last line must match the tip on PC-A. These options are used instead of `--all` because `--all` also carries shelved work (the stash). Then install the dependencies and run the check command once from start to finish. If anything is red, write it down by name before work starts; otherwise the first work chat will take an old defect for its own mistake. Deliveries of ongoing jobs follow "Code delivery" in [section 3](03-two-computers.md).

## 6. One keyboard and mouse

1. Install [Deskflow](https://github.com/deskflow/deskflow) on both machines. The machine with the keyboard plugged in is the server, the other is the client.
2. On the server, arrange the screens as they are on the real desk: if PC-B is on the right, put it on the right.
3. Enter the server's name on the client, and on the first connection compare the fingerprint on both sides and approve it. Leave encryption on.
4. Set a size limit for clipboard sharing.

| Symptom | Check first |
|---|---|
| The mouse never crosses over | Is Scroll Lock on? It locks the mouse to one screen |
| It freezes after copying | Is there a large image on the clipboard? |
| It does not work in some windows only | Is the window running as administrator? Use that machine's own mouse for the moment |
| The process is running but there is no connection | The logs on both sides; the firewall rule after an update |

## 7. Organizing the second machine

1. Open a local organizer chat on PC-B; its ready-made message is in [first-messages.md](../templates/en/first-messages.md).
2. The first job is small and harmless: a review. The chain of inbox, branch, bundle and hash runs once from start to finish.

## 8. The heartbeat line

On each machine, a timer set up by the user runs every ten minutes:

```bash
python -I "<method>/templates/health-check.py" "<plan>" --beat PC-A    # on PC-A
python -I "<method>/templates/health-check.py" "<plan>" --beat PC-B    # on PC-B
```

The script writes its own `HEARTBEAT-<machine>.txt` file; it warns if the other machine's line is older than 30 minutes or missing. The first place to look is the machine whose line is stale: did it go to sleep, did the network drop, did the sync stop?

## Is the setup finished

- [ ] Inbox line and `READ` in both directions
- [ ] The repo tip on PC-B matches PC-A, and the check command has run
- [ ] A branch came from PC-B as a bundle, its hash matched, and it was merged on PC-A
- [ ] The health check has no errors on either machine
- [ ] With one machine off, the other keeps working
