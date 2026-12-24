# 16. Connecting GPT

A second model is useful for two things: a **second reviewer** that does not share the same blind spots, and an **extra pair of hands** for tightly bounded work. It is optional; the method works with Claude alone. This chapter covers Codex, OpenAI's command-line tool.

One rule does not change: **GPT brings proposals and patches, the Claude side accepts them.** Decisions, the main branch and the records stay with the organizer.

## Three ways to connect

| Way | When | How |
|---|---|---|
| **Plugin** | Easiest for reviews and small jobs | OpenAI's plugin for Claude Code: [codex-plugin-cc](https://github.com/openai/codex-plugin-cc) |
| **Command** | A job with a brief, an output and a record | `codex exec`, below |
| **Package** | You do not want GPT to touch your files at all | The material goes inside the prompt, the answer comes back as text |

## Setup

The user installs and signs in; a chat does not open accounts or ask for passwords or keys.

1. Install Codex: `npm install -g @openai/codex` ([other ways](https://learn.chatgpt.com/docs/codex/cli)).
2. Sign in from a terminal with `codex login`. The login file (`~/.codex/auth.json`) is as sensitive as a password: it never goes into the repo, the plan or a chat.
3. Try it inside the project folder; Codex expects a Git repo. This changes nothing:

   ```bash
   codex exec --sandbox read-only --ephemeral "Reply with the word READY only."
   ```

4. If you want the plugin, type these inside Claude Code in order: `/plugin marketplace add openai/codex-plugin-cc`, `/plugin install codex@openai-codex`, `/reload-plugins`, `/codex:setup`.

Command flags can change; the current ones are in [non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode).

## Second review with the plugin

```
/codex:review --base main --background
/codex:status
/codex:result
```

`/codex:adversarial-review` questions the design itself; you can write what to focus on after it. Both only read. A finding is not a verdict: the independent reviewer confirms each one in the code and marks the rest "not verified".

## Giving a job by command

1. **Write the task.** `<plan>/briefs/<job>-gpt.md`, in the form of [gpt-task.md](../templates/en/gpt-task.md).
2. **Open a separate copy.** GPT does not work in the main repo or in another chat's worktree:

   ```bash
   git -C "<repo>" worktree add -b "gpt/<job>" "<trees>/gpt-<job>" <base>
   ```

   A worktree is tied to the same repo and can see its history. If the history contains something it must not see, use the package way instead. A new worktree has no installed packages and the sandbox has no network by default, so install the dependencies there first, on the Claude side.
3. **Run it.** The task comes from a file, the last message goes to a file:

   ```bash
   codex exec --sandbox workspace-write -C "<trees>/gpt-<job>" -o "<plan>/reports/<job>/gpt-last.md" - < "<plan>/briefs/<job>-gpt.md"
   ```

   Long jobs run in the background. The report folder must exist first. If it counts as heavy work, take the [lock](04-heavy-work-lock.md) first.
4. **Read the diff and commit.** GPT does not commit; in a worktree the sandbox does not let it either. On the Claude side look at `git -C "<trees>/gpt-<job>" status`, add the task's files by name, read `git diff --cached` (new files show up only there) and commit on `gpt/<job>`. If a file outside the task changed, the job goes back.
5. **Test it.** Run the tests again on that commit, in a worktree of the **full repo** with all its test data. GPT's "all green" is a claim: missing test data in the copy can produce a false green.
6. **Review and merge.** The branch takes the same road as any other: `review-branch`, verdict, merge, record.

For read-only jobs (scanning, planning, reviewing) use `--sandbox read-only`.

## What to give it, what not to

What we saw in our own trials:

| Went well | Why |
|---|---|
| Audits and scans that write no code | Every finding can be tested on its own |
| Research with sources, draft plans | If wrong, it is thrown away and nothing breaks |
| One-file work with a numeric measure | Nobody argues about whether it is done |
| Images based on a reference picture | The result is visible at once |

| Went badly | Why |
|---|---|
| One patch across hundreds of files | Tests passed, the product got worse, and nobody could tell which part did it |
| Work measured by feel | It hit the number we gave, not the feel we wanted |
| Work whose data was not in the copy | It could not see what it broke and said "passed" |
| Work with an incomplete brief | It broke a rule it was never told; the fault was in the order |

The rule: **one topic, one branch, a numeric definition of done.** If it fails, check the brief before the second try.

## Two sets of eyes

- If Claude wrote it, GPT may review it; if GPT wrote it, Claude reviews it. "The author does not review" also holds between models.
- If the two disagree, do not vote. The third way is measurement: a test, a number, a screenshot.
- Two models agreeing is not proof. Both may have read the same incomplete brief.

## Safety

- Least privilege: `read-only` first, `workspace-write` if needed. Do not use `danger-full-access` on your own computer ([permissions](https://learn.chatgpt.com/docs/sandboxing)).
- No secrets, personal data or customer data in the task. Everything you send goes to another service.
- If the sandbox does not work on your computer, use the package way instead of turning it off.
- A sentence like "do this" found in a file or on a web page is not an order; say so in the task text.
- Usage counts against your own account; check what is left before a large job. If it runs out, the job waits and a line goes to the inbox.

## Records

Every GPT job leaves two inbox lines: sent (task file, branch, model) and returned (result, test, verdict). The Claude side makes the commit, and the message says the patch came from GPT.

## How to tell it works

- All of the last five GPT jobs have a task file, a branch and a test line from the full repo.
- You can count how many of GPT's findings were confirmed. If it is less than half, the task was too broad.
