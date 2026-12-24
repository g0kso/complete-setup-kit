# 8. Skills, lessons and memory

Information reaches Claude in four ways. Each has its own place. If the same information sits in two places, one of them goes stale.

| Place | What it holds | When it is read |
|---|---|---|
| Project `CLAUDE.md` | Red lines, daily commands, pitfalls, folder map | In every chat, automatically |
| Skill | How to do a certain job | Loaded when the job comes up |
| Persistent memory | The user's preferences and corrections, state that files do not show | The index in every chat, a note when needed |
| Plan folder | Status, decisions, reports | When the brief points to it |

## Where skills live

- User level: `~/.claude/skills/<name>/SKILL.md`. Every chat on that computer sees it.
- Project level: `<project>/.claude/skills/<name>/SKILL.md`. Only chats opened in that folder see it.

Installing a skill at the wrong level is a silent mistake. Our installed skills went unused for a long time because the code chats were opened in a different folder. After installing, open a new chat in the folder where the work will happen and check that the skill shows up in the list. If you have two computers, check on both.

Documentation: [Claude Code documentation](https://code.claude.com/docs), "skills" section.

## Skills that come ready

[install.py](../install.py) puts these under `<repo>/.claude/skills/`. Their sources are in `templates/en/skills/`.

| Skill | When | What it does |
|---|---|---|
| `<project>-lessons` | At the start and at the delivery of every job | Shows past mistakes and how to check for them |
| `write-brief` | Before opening a new chat | Writes the brief, prepares the opening message |
| `review-branch` | When a branch is delivered | Does an independent review, writes the verdict |
| `save-record` | When a job ends, or before the context fills up | Applies the record-keeping order |

## Useful skills from outside

The list of all the public skills we use, with their original addresses: [skill catalog](14-skill-catalog.md). Their files are not in this repo; get them from the original source. The rules under "When you take a skill from outside" below apply to all of them.

Installing many skills is not a good thing. Two similar skills compete for the same job. Pick one per area and write it in the map.

## Skill map

An installed skill does not get used on its own. Which skill to load for which job is written down in advance ([template](../templates/en/skill-map.md)):

| Work area | Skills (in loading order) | Target version | Source | Installed on which machine |
|---|---|---|---|---|
| Every job | `<project>-lessons` | | in the project | `<machines>` |
| Reading code | `<code map skill>` | `<version>` | `<official link>` | `<machines>` |
| `<area>` | `<skill>` | `<version>` | `<official link>` | `<machines>` |

Procedure:

1. **In the brief.** The organizer writes the `Skills:` line at the top of the brief from the map. If the job touches more than one area, the sets for all of them are written.
2. **At the start of the job.** The chat loads the skills before its first decision. It reads only the section it needs.
3. **At delivery.** The `Skills loaded:` line is written, along with the reason for any that were not loaded.
4. **In review.** The two lines are compared. "I loaded it" is not enough; look for the skill call in the transcript.
5. **New skill.** A skill with no row in the map does not count as installed.

Loading is not using. Loading the code map skill and never running a query is the same as not loading it.

## When you take a skill from outside

- Take it only from its original repo and at a specific version. Avoid "improved" copies.
- Read the files before you install: is there a script, a network call, an executable file?
- Check the license. If you are going to copy it into your own repo, the license must allow it. If it does not, write only the name and the link.
- A skill written for an old version can mislead. Write the version it targets in the map.

## The lessons skill

Mistakes that really happened are collected in a single skill: `<project>-lessons`. Every job starts with it, and it is checked once more before delivery. Every lesson has three lines ([template](../templates/en/lesson.md)):

- **MISTAKE:** what happened, when, the evidence file.
- **RULE:** what to do from now on.
- **HOW TO CATCH IT:** a check you can run that shows the rule was broken.

The third line matters most. A lesson without a check is a good intention, and it gets forgotten.

At the top of the file there is a "your job → lessons to read" table. This way a chat reads its own area, not everything.

How to add one:

1. The work chat writes a `## LESSON` section in its delivery. If there was no mistake, it says "none".
2. Only **one** chat writes to the lessons file; the others propose.
3. To become a lesson, the mistake must have really happened, have evidence, and be able to recur in another job. A one-off defect is a bug record, not a lesson.
4. A mistake with the same root cause does not open a new lesson; it is added to the existing one.
5. When the file gets long (starting value: 150 lines), similar lessons are merged and old examples move to a separate file.

## Layout of the project CLAUDE.md

Every chat reads this file, so every line in it is expensive. Aim for one or two screens ([skeleton](../templates/en/project-CLAUDE.md)).

1. **A one-sentence description** and where the plan is.
2. **Red lines.** What is not done without the user's word.
3. **Rules.** Tests first, dependency direction, version pinning.
4. **Daily commands.** The command and a one-line description. Details are in a separate file; the chat looks there by searching for the name.
5. **Map.** Each folder and what it is.
6. **Common pitfalls.** The ones that have cost time more than once.

When a command or the architecture changes, the file is updated in the same commit. History, status and decision text do not go here.

## Persistent memory

Claude Code can keep a memory folder per project. How to organize it:

- **One file, one piece of information.** It has a short name and a one-line description.
- **`MEMORY.md` is only an index.** One line per note: the title and when it is needed. Content is not written here, or the index weighs down every chat.
- Correction notes have three parts: the rule, **why**, and how to apply it. A rule without a reason is applied wrongly at the first exception.
- The user's words and your interpretation are written separately.
- Write a date instead of "yesterday" or "next week".
- Before writing, check whether there is already a note on the same subject. If there is, update that one. A note that turns out to be wrong is deleted.
- Information that can be read from the repo, passwords, keys and data from other systems are not written to memory.

Memory describes the moment it was written. Before you use a file, command or number from a note, check that it is still valid. Memory belongs to one machine. A rule that two computers must share is not written to memory but to CLAUDE.md or the plan folder. Do not sync memory in both directions: when two machines write to the `MEMORY.md` index at the same time, you get a conflict copy.

## How to tell it is working

- In the transcripts of the last ten jobs, count how many of the skills named in the brief were really called.
- If the same mistake happened a second time, the lesson's "how to catch it" line is either missing or was not run.
