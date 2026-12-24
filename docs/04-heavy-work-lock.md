# 4. The heavy work lock and the gate

When several chats run tests on the same machine, two things break. Tests with a time limit turn red because of the load. Speed measurements also come out wrong, and nobody notices. The lock prevents both problems.

## Two kinds of work

| Kind | Examples | Rule |
|---|---|---|
| **Heavy** | Full test suite, end-to-end tests, build, packaging, speed measurement, big data processing | One job at a time; needs the lock |
| **Light** | Test of a single file, type check of a single package, short search, `git` command | Does not need the lock, but goes through the gate |

The chat doing the work does not decide whether it is light. The measure is simple: **every command that may take longer than one second goes through the gate.** That includes scripts that scan transcripts, file copies and creating worktrees. Reading files and writing text are free.

## The lock

The lock is the **existence** of a folder. Creating a folder is an atomic operation; if two chats try at the same time, only one succeeds. The gate script below looks for the lock in the `heavy-lock` folder next to itself; `<lock-folder>` = `<lock-root>/heavy-lock`. If you choose another place, put it in the `GATE_LOCK_DIR` environment variable.

Taking it (Git Bash):

```bash
mkdir "<lock-folder>" && printf '%s\n' '<name> | <job> | <QUIET or LOAD> | <start> | <latest end>' > "<lock-folder>/owner.txt"
```

Releasing it:

```bash
rm -f "<lock-root>/queue/<your-queue-file>"
python -I "<lock-root>/gate.py" heavy "<name>" && rm "<lock-folder>/owner.txt" && rmdir "<lock-folder>"
```

- If `mkdir` says "already exists", someone else has the lock. If it gives another error (for example, the lock root does not exist), the setup is wrong.
- `mkdir -p` is not used: it also succeeds when the folder already exists.
- Releasing goes through the gate with `heavy`; that way the cleanup step of a script that never got the lock does not remove someone else's lock.
- The lock is released by removing the folder. Writing "free" inside it is not releasing it.
- `rmdir` does not delete a folder that is not empty; this is the desired behavior. If there is a file inside that you do not recognize, do not touch it, write to the organizer.
- If a run is cut short, check the lock separately. A forgotten lock makes everyone wait.
- Nobody removes someone else's lock. If its owner's process looks dead, write to the organizer with the evidence.
- The lock path is outside the code repo and outside the synced folders; each machine has its own lock.

## The lock line

`owner.txt` is a single line with fields separated by `|` ([template](../templates/en/lock-line.md)). The third field tells the others what to do:

- `QUIET`: a measurement is running. Nobody except the lock owner starts even light work.
- `LOAD`: heavy work is running, but no measurement. Light work can continue.

Make this field a fixed word. For a long time we searched free text for words like "measurement", "speed" and "quiet"; every new spelling slipped through.

## The queue

If the lock is taken, those waiting drop an empty file into the `<lock-root>/queue/` folder: `<unix-seconds>-<name>`. The smallest number goes first.

- Only the one at the head of the queue takes the lock.
- When releasing, first remove your own queue file, then the lock.
- Priority is given only on the organizer's word and only for that run. A rerun of the priority job goes to the end of the queue; otherwise one job makes the others wait for hours.
- A single hold has an upper limit (starting point: 15 minutes). Long work is split into parts, and the lock is released after each part.
- Do not write work that needs two locks at once. Two jobs that take them in opposite order wait for each other forever. If both are needed, everyone takes them in the same order.

## The shared gate script

If every chat reads the lock in its own way, each makes a different mistake: it reads a truncated line, misses an upper-case letter, treats an error as "open". So there is a single script and everyone calls it. A small ready-made example: [templates/gate.py](../templates/gate.py).

```bash
python -I "<lock-root>/gate.py" light <name>    # may light work start
python -I "<lock-root>/gate.py" heavy <name>    # is the lock really mine
```

The output is one line: `OPEN` or `CLOSED: <reason>`. Exit code 0 means open, 1 means closed.

The three principles of the script:

1. **It only reads.** It does not touch the lock or the queue.
2. **If unsure, it says closed.** Empty file, unreadable line, unknown word, missing lock root: all closed.
3. **It is a moment in time.** A long script calls the gate again before each part; if it has closed, the script stops.

The check is tied to the command itself. Git Bash:

```bash
python -I "<lock-root>/gate.py" light <name> && <command>
```

PowerShell (5.1 has no `&&`):

```powershell
python -I "<lock-root>/gate.py" light <name>; if ($LASTEXITCODE -eq 0) { <command> }
```

## Silence during measurement

- The measuring chat takes the lock with `QUIET`, reads the machine's load itself before measuring, and writes it into the result.
- While the measurement runs, the line does not change and the lock does not pass to anyone else.
- A chat that skipped the gate reports it in the inbox with `SELF-REPORT`. The measuring chat discards the numbers from that interval. A self-report is not punished; a hidden violation costs more than a wrong number.
- Two runs that are compared are taken under the same conditions. If other work got into the interval of one of them, the difference is not evidence.

## What to do while it is closed

- Writing text, reading, briefs, planning and writing code continue.
- The lock is not polled in a tight loop. Join the queue, or leave a single background command that waits for the gate to open.
- Write in one line what you are waiting for. Work that is not in the queue does not wait silently.

## Keeping commands short

- Run independent test parts at the same time, side by side, as many as the machine can handle.
- Narrow set first, then the full set. If the narrow set is red, the full run is wasted.
- A long run goes in the background and ends with its own exit code. An `echo` added at the end of the script hides the real exit code.

## How to tell it works

- Place a trial lock that says `QUIET`. A light script must not start.
- While a long script is running, change the line to `QUIET`. It must stop at the next part.
- Empty the `owner.txt` file. The gate must say `CLOSED`.
