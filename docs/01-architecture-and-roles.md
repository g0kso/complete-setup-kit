# 1. Architecture and roles

A single long chat fills up, slows down and forgets old decisions. In this setup the work is split into small pieces, and each piece runs in a clean chat. Chats cannot see each other, so roles and files provide the link between them.

## Overview

```
                     THE USER
                   /         \
       FOLLOW-UP CHAT     ORGANIZER ── decisions, status
       (talks, watches)   (assigns, decides)
                                |
          +-----------+---------+----------+
          |           |                    |
      work chat   work chat       independent reviewer
          |           |                    |
          +-----------+-> branch + delivery --> verdict
                                |
                           MERGE CHAT --> main branch
```

## Roles

| Role | Does | Does not |
|---|---|---|
| **Organizer** | Splits the work, writes briefs, sets the order, makes decisions, numbers them, keeps the status file | Write code, run tests, do long scans; run work through subagents inside its own chat |
| **Work chat** | Does one job, writes its tests, delivers its branch | Widen the scope, approve its own work, merge into the main branch on its own decision |
| **Independent reviewer** | Tests someone else's branch, writes a verdict | Change product code, review what it wrote itself |
| **Merge chat** | Takes branches in order, tests the merged result, announces the new tip | Write new features, turn a red test green by changing the expectation |
| **Follow-up chat** | Talks to the user, collects the news, records the user's words verbatim | Make decisions, interpret the user's words and write that down as a decision |
| **Inbox watcher** | Reads the inbox regularly, forwards each line to its owner | Summarize a line and change its meaning, open jobs |

In a small project one chat can take two roles. Only one pair has to stay separate: **the author and the reviewer.**

The smallest setup is three chats: an organizer, one work chat, one independent reviewer. If there is no separate merge chat, the work chat merges the branch and runs all tests, but only after the verdict is ACCEPT and the organizer has approved in writing. Add the follow-up chat when the user starts getting news from more than one place. The inbox watcher becomes necessary with a second computer or with more than five chats.

## There is one boss

If two organizers decide on the same topic, there are two truths, and the work chats cannot know which one to follow.

- Only the **main organizer** makes binding decisions. Decision numbers come only from its list.
- The second computer can have a **local organizer**. It decides local matters such as order, file locations and assignment. For scope, acceptance criteria and test expectations it writes to the main organizer.
- When the local organizer gets stuck, it does not stop. It continues with work that does not depend on the decision, and asks its question in one line together with its own proposal.
- Whichever chat the user talks to, the user's word counts. That chat writes the words **verbatim** to the inbox, and the main organizer puts them on record.

## Who decides what

| Topic | Who decides |
|---|---|
| Deleting, paying, opening accounts, publishing, pushing to a remote | The user, in explicit words |
| What the product will be, growing the scope, shipping with a known defect | The user |
| Choosing a look | The user; the options are shown in the same message |
| Order of work, acceptance criteria, changes to thresholds and test expectations | Main organizer |
| Taking in a branch | Merge chat, with the independent reviewer's verdict in hand |
| Method, file locations, how the test is built | Work chat; it states them in the delivery |

## The reversibility test

If chats stop at every small question, hours are lost. If they never ask, that is dangerous too. One question separates the two cases: **can this step be undone?**

- If it can be undone and it is local: choose the narrowest solution, apply it, write "DECISION (pending approval)", continue.
- If it cannot be undone, or it leaves the machine: stop and ask the user. Move on to other work while you wait.
- Work that hits a red line is written down as "SKIPPED", and you move on to the next job. Nobody works around the line.

## Rules for opening chats

Steps, types and ready-made first messages: [section 12](12-opening-chats.md).

- One chat, one job. When the job is done, open a clean chat for the next one. A chat whose context is still useful can be given the continuation of the same topic.
- Two chats never write to the same files at the same time. Chats that write code side by side use separate worktrees ([git worktree](https://git-scm.com/docs/git-worktree)).
- A chat gets a plain name that the user can find in the list: first the job, then the role.
- Model and effort are written down explicitly ([section 7](07-models-and-effort.md)).
- No chat is opened before its brief is written ([template](../templates/en/task-brief.md)).

## The path of a job

1. The organizer splits the work and writes the brief. The brief contains the repo path, the base commit, the boundaries and the definition of done.
2. The work chat checks the base. If it is not the same commit as in the brief, it stops and writes that down.
3. Test first, then code. Delivery: branch, tip commit, tests that were run and tests that were **not run**.
4. The independent reviewer tries the branch on the merge tip and writes a verdict ([section 6](06-review-and-scanning.md)).
5. The merge chat takes the branch, runs all tests on the merged result and announces the new tip.
6. The organizer updates the status ([section 5](05-record-keeping.md)).

## How to tell it works

- Close a random chat. If a new one can continue the job just by reading the files, the setup is in place.
- The answer to "who decided this?" is a decision number. If the answer is "I think we talked about it in some chat", the record is incomplete.
