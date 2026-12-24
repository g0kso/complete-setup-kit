---
name: write-brief
description: Writes a brief and prepares the opening message before a new work chat is opened. Use when asked to "give this job to another chat", "open a chat" or "write a brief". Does not do the job itself.
argument-hint: "<job name>"
---

# Write a brief

1. **Is it needed?** If the job will be finished in a few tool calls, do not write a brief; say so.
2. **Gather.** `<plan>/STATUS.md`, the related decisions and `<plan>/SKILL-MAP.md`. Do not read the source code end to end.
3. **Overlap.** Does the "Jobs in progress" table have a job that writes to the same files? If so, queue this one and write why.
4. **Base.** Take the merge tip from `STATUS.md` and compare it with `git rev-parse <main branch>`. Copy the commit ID from command output, do not type it by hand.
5. **Write.** `<plan>/briefs/<job>.md` in the format of `<method>/templates/en/task-brief.md`. The user's words verbatim; interpretation in a separate sentence. From the map, the skills of every row the job touches.
6. **Test it.** Could someone who knows nothing about it write their first command? Can every item of the done measure be measured? Does it say what not to do? If the answer to any of the three is "no", the brief is not finished.
7. **Hand it over.** The opening line for the user: chat name, model, effort, folder and first message ("Read `<plan>/briefs/<job>.md` and carry it out").

If the job produces two separate deliveries, write two briefs.
