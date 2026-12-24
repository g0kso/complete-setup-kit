# 2. Communication

Chats do not see each other's conversations. The app's chat-to-chat messages are fast, but they leave no trace and do not reach the other computer. So the main channel is files; a message only serves to say "look at the file".

## Files

| File | What it holds | Who writes | How |
|---|---|---|---|
| `INBOX-<machine>.md` | News, deliveries, questions | All chats on that machine | One line, only at the end |
| `DECISIONS.md` | Numbered decisions | Main organizer only | Append only |
| `STATUS.md` | Where we are now | Main organizer only | Top block is refreshed |
| `PLAN.md` | All jobs, their order, change log | Main organizer only | Row is updated |
| `LOG.md` | Dated work log | Main organizer only | Append only |
| `SKILL-MAP.md` | Skill map | Main organizer only | Row is updated |
| `briefs/<job>.md` | Task brief | The organizer who gives the brief | One file per job |
| `USER-WORDS.md` | The user's words, verbatim | Follow-up chat; if there is none, the main organizer | Append only |
| `reports/<job>/` | Long report, table, verdict | Work chat writes the report, independent reviewer writes the verdict | Each file has one author |
| `HANDOVER-<topic>.md` | Handover note | The chat handing over | Once |

It is clear who may write to each file. Nobody else writes to a single-author file; they put their suggestion in the inbox. The local organizer's status lives in a separate file: `STATUS-<machine>.md`.

The machine in the inbox name is the machine that **writes**. Everyone writes to their own machine's inbox and reads all inboxes.

## The inbox line

Format:

```
- <date time> · <from> → <to> · <TYPE> · <result, file path>
```

| Type | When |
|---|---|
| STARTED | Job taken, brief read |
| READY | There is a delivery (not code) |
| BRANCH WRITTEN | Code delivery: branch, tip, base, tests not run |
| REVIEW | The independent reviewer's verdict |
| NEW BASE | The merge tip moved forward; new branches start here |
| DECISION NEEDED | Waiting for a decision; the proposal is in the line |
| DECISION (pending approval) | A local, reversible decision was made; objections are possible |
| INFO | News that affects someone else's work |
| CORRECTION | An earlier line was wrong; it says which one |
| BRANCH MERGED | The branch is in the main branch; tests not run are named |
| SKIPPED | A job that hit a red line was skipped; the reason is written |
| SELF-REPORT | A chat reports that it broke a rule itself |
| READ | The incoming line was received, and what will be done is stated |

Rules:

1. **Append only at the end.** Old lines are not changed or deleted. If one is wrong, write a new CORRECTION line.
2. **One line.** Details go into the report file, and the line carries its path. A line that grows long does not get read.
3. **The time is measured.** Read the system clock right before writing the line. If you did not measure it, write "time not measured". In a long turn, a chat's guess of the time drifts.
4. **The commit ID is copied.** No ID is written without seeing the command output. An ID typed by hand or from memory can point to a commit that does not exist.
5. **Read the last lines before writing.** Do not ask again a question that has already been answered.
6. **Numbers come from the raw file.** A number carried over from a note or another message loses track of what it counts.

When you add a line from the shell, watch the character encoding. The default of old Windows PowerShell can corrupt non-ASCII characters; state UTF-8 explicitly:

```powershell
$time = Get-Date -Format 'dd.MM HH:mm'
Add-Content -Path '<plan>/INBOX-<machine>.md' -Encoding utf8 -Value "- $time · <from> → <to> · READY · <result>"
```

## READ

Writing a line does not mean it was read. When the other side receives the line, it writes `READ` to its own machine's inbox and adds what it will do. If a line stays unanswered for two watch intervals, the author asks; they do not assume "it must have been read".

The same goes for a "stop" message. A "stop" that was sent does not mean the work has stopped. Nobody writes "stopped" until they see the other side's answer or a measurement showing that the work really stopped.

## Decision numbers

- Decisions come from a single list with increasing numbers: `D-<no>`.
- A decision carries: number, date, topic, the decision itself, its basis, and what it changes.
- A changed decision is not deleted. The new decision says "replaces `D-<old>`".
- Briefs, deliveries and verdict files refer to a decision by its number; they do not rewrite its text. A rewritten decision turns into a different decision over time.
- Before working from an old number, look for a newer decision on the same topic.

## The user's words

- They are written in quotation marks, **verbatim**. Typos are not fixed, long statements are not summarized.
- "Our reading" can be added on a separate line below. The reading and the words are never mixed.
- When the user asks "why?", that is not a decision. Answer it; do not cancel the work.
- When the user asks "can we do this?", it is usually a request. If you are not sure, clarify in one line; do not treat it as a mere question and shelve it.

## The status file

`STATUS.md` is the front door of the project. A new chat reads it first. The top block does not exceed 40 lines ([template](../templates/en/status.md)):

- last update (measured time)
- jobs in progress and their owners
- result of the last check
- waiting on the user
- next job and reading order
- blockers

"Done" and "verified" are written separately. Details that become outdated move down; they are not deleted.

## The handover note

It is written when a chat fills up or a role changes hands ([template](../templates/en/handover.md)). A good handover note tells the new chat three things: what exists, what is half done, and what cannot be trusted. Approaches that were tried and failed are written down too; otherwise the new chat tries the same approach again.

## The inbox watcher

A chat opened with a light model reads the inbox at a regular interval (starting point: 15 minutes) and forwards each line to its owner.

- It keeps the number of the last line it read in a file.
- It forwards the line verbatim and does not summarize.
- If there is no new line, it writes nothing.
- It has an end time. When the time is up, it tells the organizer that it has stopped. The organizer restarts it in the same turn; otherwise incoming decisions do not reach their owners.
- A chat waiting for a decision does not rely on the watcher alone. Before big steps it also checks the end of the inbox itself.

## Say little

The user does not want long texts from many chats. At the end of a turn, a work chat states the result in one or two sentences; the details are in the file. News for the user comes from a single place, the follow-up chat: finished work, blocked work, decisions expected from the user.
