# 12. Opening chats

Opening a chat is easy; opening the right chat with the right information takes work. This section covers the order, the first message for each type, and closing. Ready-made messages: [first-messages.md](../templates/en/first-messages.md).

## Ask first: is a separate chat needed

- If it will be done in a few tool calls, do not open one. Do it where you are.
- If you need the result in this turn, use a subagent.
- If it will have its own branch, its own delivery or a conversation with the user, open a separate chat.
- If it continues the same topic, give it to the old chat. If that chat's context is full, open a new one with a handover note.

## Opening order

1. **Brief.** Write `<plan>/briefs/<job>.md`. No chat is opened without a brief.
2. **Conflict.** Is another chat writing to this job's files? If so, the job is queued.
3. **Place.** If it will write code, it gets its own worktree. If it will only read, no worktree is needed.
4. **Name, model, effort.** All three are stated explicitly.
5. **First message.** Give the path of the brief; do not paste the brief into the message. That keeps one file that is current and can be read later.
6. **Opening check.** The first thing the chat does is state its model and effort, its folder, its branch and its base commit. If they do not match the brief, it stops.
7. **Record.** The organizer adds a row to the "Jobs in progress" table in `STATUS.md`.

From the terminal:

```bash
cd <repo>
git worktree add -b work/<job> <trees>/<job> <base>
cd <trees>/<job>
claude --name "<job> · build" --model opus --effort high --add-dir "<plan>" "<lock-root>" "<method>"
```

`claude --worktree <job>` is a shortcut for the same thing; it creates the worktree under `<repo>/.claude/worktrees/` and names the branch `worktree-<job>`. In the desktop app, you pick the folder, model and effort on the new chat screen. A new worktree has no dependencies; the first job is to install them.

## Chat types

| Type | Example name | Model, effort | Worktree | Lifetime |
|---|---|---|---|---|
| Organizer | `ORG · <project>` | decision, `high` | none | Long; hands over when its context is half full |
| Work | `014-login-form · build` | build, `high` | its own | Until the job is done |
| Independent reviewer | `014-login-form · review` | build, `xhigh` | separate, temporary | Until the verdict |
| Merge chat | `MERGE · <project>` | build, `high` | merge worktree | Long |
| Scan | `SCAN · <topic>` | simple, `high` | none | Until the report |
| Follow-up | `FOLLOW-UP · <project>` | simple, `medium` | none | Long |
| Inbox watcher | `INBOX · <machine>` | simple, `low` | none | Until the set time |

The name is what the user looks for in the list. Write the job first, then the role. Do not leave a chat named "New chat 7".

## Who opens chats

- The organizer opens a new job, or gives the user a ready-made message.
- A work chat does not open new chats on its own; it writes what it needs to the inbox.
- The chat that wrote the work does not open the independent reviewer. If it did, it would pass its own view along.
- If one chat starts another, check the real model and effort of the chat that was opened. The requested effort may not have been applied.

## How many chats at once

The number is set not by the machine but by **how many you can keep track of**.

- To start: one organizer, two work chats, one reviewer.
- If unanswered lines are piling up in the inbox, do not open a new chat; clear the backlog first.
- Two jobs run side by side only if their files are separate. Two chats on the same file do not speed things up; you pay it back at the merge.
- Heavy tests queue up anyway ([section 4](04-heavy-work-lock.md)). More chats do not make tests faster.

## Talking to a running chat

- A small correction is written in the same chat. Anything that changes the scope goes into the brief first, and then the chat is told "the brief changed, read this section".
- A "stop" message does not count as stopped until the chat replies. If the chat is inside a long command, it sees the message later.
- Information goes from one chat to another as an inbox line and a file path. Text moved by copy and paste goes stale.

## Handover

When the context is 60 percent full (half full for the organizer) or the role changes:

1. The old chat writes the [handover note](../templates/en/handover.md) and commits the work it has in hand.
2. The new chat is opened with the path of the handover note.
3. In its first message, the new chat writes three lines: "right now, next step, what I do not know".
4. The old chat confirms this and stops. Two chats never hold the same role at the same time.

## Closing

The delivery was accepted, open items were attached to another job, and `STATUS.md` was updated: only then is the chat archived. Details: [section 5, "A finished chat"](05-record-keeping.md).

## How to tell it is working

- Looking at the chat list, you can tell each one's job and role from its name.
- The first message of a newly opened chat is not a question but a first command running on the right branch.
