# 10. Templates

The English templates are in `templates/en/`, the Turkish ones in `templates/tr/`; the scripts are shared. [install.py](../install.py) puts most of them in place (`--lang en`, the default). Fill in every spot written `<like this>`. A section that does not apply is marked "none" or "not applicable". It is not silently deleted, because the reader could not tell whether it is missing or unnecessary.

| Template | When | Who fills it in | Where it goes |
|---|---|---|---|
| [project-CLAUDE.md](../templates/en/project-CLAUDE.md) | Once, at the start of the project | The user and the organizer | `<project>/CLAUDE.md` |
| [status.md](../templates/en/status.md) | At the start of the project; then at every record | Organizer | `<plan>/STATUS.md` |
| [decisions.md](../templates/en/decisions.md) | At the start of the project; then at every decision | Main organizer | `<plan>/DECISIONS.md` |
| [inbox.md](../templates/en/inbox.md) | At the start of the project; one per machine | All chats append | `<plan>/INBOX-<machine>.md` |
| [task-brief.md](../templates/en/task-brief.md) | Before every chat is opened | Organizer | `<plan>/briefs/<job>.md` |
| [review-verdict.md](../templates/en/review-verdict.md) | At the end of every review | Independent reviewer | `<plan>/reports/<job>/` |
| [handover.md](../templates/en/handover.md) | When a chat fills up or a role changes | The one handing over | `<plan>/HANDOVER-<topic>.md` |
| [lesson.md](../templates/en/lesson.md) | When a mistake happens | The work chat proposes, the lesson writer adds | The `<project>-lessons` skill |
| [skill-map.md](../templates/en/skill-map.md) | When the first skill is installed | Organizer | `<plan>/SKILL-MAP.md` |
| [lock-line.md](../templates/en/lock-line.md) | When setting up the heavy work lock | Whoever takes the lock | `<lock-folder>/owner.txt` |
| [gate.py](../templates/gate.py) | When setting up the heavy work lock | Used unchanged | `<lock-root>/gate.py` |
| [first-messages.md](../templates/en/first-messages.md) | When any chat is opened | Whoever opens it | First message of the new chat |
| [image-brief.md](../templates/en/image-brief.md) | Before an image is generated | Organizer; the chat that generates it adds the prompt | `<plan>/briefs/<job>.md` |
| [gpt-task.md](../templates/en/gpt-task.md) | Before work is given to GPT | Organizer or work chat | `<plan>/briefs/<job>-gpt.md` |
| [skills/](../templates/en/skills/) | Once, at the start of the project | `install.py`; the lesson writer grows the lessons | `<repo>/.claude/skills/` |
| [agents/](../templates/en/agents/) | Once, at the start of the project | `install.py` | `<repo>/.claude/agents/` |
| [stignore.txt](../templates/stignore.txt) | When setting up the second computer | The user | Root of the synced folder, as `.stignore` |
| [backup.py](../templates/backup.py) | In every end-of-job record; takes a real backup once a week | Used unchanged | Runs from where it is |
| [health-check.py](../templates/health-check.py) | Regularly, on both machines | Used unchanged | Runs from where it is |

## A good brief

The work chat does not know what you know; it sees only the brief. Go through these five questions before you send it:

1. If someone who knows nothing about this read the brief, could they write their first command?
2. Can every item in the definition of done be measured?
3. Does it say what **not** to do?
4. Are the user's words there verbatim?
5. Does it name the approaches that were tried and did not work?

If the brief is long, the job is big. Split the job instead of shortening the text.

## A good verdict

- The decision is clear from the first line.
- An organizer who reads only the first section can make the right decision.
- "What I did not run" is not empty.
- Someone else gets the same number with the command in the "Reproducing" section.

## A good handover note

- The new chat can take its first step without asking the old one anything.
- Information that is not verified is under a separate heading.
- File paths are written in full, and commit hashes are copied from command output.

## Changing a template

Templates are alive too. If the same section stays empty for several jobs in a row, remove it. If the same information keeps missing from deliveries, add a section. Write the change as one line in the decision list, or chats will work with different formats.

## Before you share

A filled-in template is no longer a template: it carries personal names, paths, computer names and the user's words. If you update this repo from your own project and share it, include only the blank version and search for: project name, personal names, email addresses, user folder paths, IP addresses, long random strings, real decision numbers, dated inbox lines.
