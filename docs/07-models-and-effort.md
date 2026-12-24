# 7. Models and effort

Doing every job with the strongest model burns through your usage limit fast. Doing every job with the lightest model makes you do the same job twice. What decides the choice is not the type of job but **the cost of getting it wrong**.

## Three questions

1. If it goes wrong, can it be undone, and is it easy to notice?
2. Does it need judgment, or just applying a rule?
3. How many steps? If it is one or two tool calls, do not open a separate chat or subagent. Do it where you are.

## Which job on which model

Model names change over time, so the table is built on classes. Current names and features: [Claude Code documentation](https://code.claude.com/docs).

| Class | Today's example | Jobs |
|---|---|---|
| **Decision** | Fable | Splitting work, ordering, decisions, synthesis; design that is expensive to reverse; visual direction |
| **Build** | Opus | Code, tests, debugging, independent review, measurement method, merging |
| **Simple and watching** | Sonnet | Scanning, lists, tables, processing records, inbox watching, follow-up chat |
| **Very narrow** | Haiku | Reducing long test output to a short result |

- Product code and verdicts never go below the build class. The exceptions are in the table below.
- A count that feeds a decision is done in two separate chats. If the numbers differ, check with a third method.
- A light model's finding is a suggestion. It is checked against its source before it enters a decision.
- The method also works if you use a single model. In that case, change only the effort.

## Fine tuning: job by job

The steps of one job are split across classes. This split saves the most: **collect on the cheap model, judge on the expensive one.**

| Job | Light (Sonnet) | Build (Opus) | Decision (Fable) |
|---|---|---|---|
| **Research** | Finds and reads sources, writes them to a file with quotes and links | Verifies at the source any claim that feeds a decision | Reads only the summary and decides |
| **Code** | Only two exceptions: unit tests for existing code, measurement scripts | All product code and debugging | Writes none; picks the architectural direction |
| **Review** | First pass on a small, low-risk diff | Independent review and verdict | Decides when two verdicts differ |
| **Counting, measuring** | First count, filling in tables | Second count and the measurement method | Whether a threshold changes |
| **Records** | Enters them in the log, plan and lists | Produces the line of evidence | Writes the text of the decision |
| **Images** | File names, index, contact sheet | Generates and corrects | Picks the direction |
| **Scanning** | Collects findings file by file | Reproduces every finding | Sets the priorities |

Working rules:

- **Long reading stays out of the main chat.** The researching chat writes to a file and returns at most ten lines and a path. More tokens are saved here than by the choice of model.
- **Do not open a subagent for a small job.** Every new agent reads the rules and files from scratch. One of ours, opened for four small edits, spent about 120 thousand tokens. One or two steps: do them where you are. Three or more mechanical steps go to the light model.
- **A job that fails twice moves up one class.** Fix the brief first. If the second try also fails, do not start a third with the same model.
- **Moving down is also a rule.** Try a job one class lower once its method is settled and its result is easy to check; the build class checks the first three deliveries.
- **If unsure, start high.** A cheap job done wrong costs as much as two jobs.
- **Running code is not a model's job.** Tests, builds, counts and format checks run as scripts; only the result line goes to the model.

Model and effort are set in three places: `/model` and `/effort` in the chat, the `model:` and `effort:` lines at the top of the subagent file, and the "Model / effort" line in the brief. If they disagree, trust what is actually running, not what is written.

## Effort

Effort is how much the model thinks about a job. State it explicitly in the brief. If you do not, the chat opens with the application's default (which varies by model) and nobody notices.

| Effort | When |
|---|---|
| `low`, `medium` | Inbox watching, formatting fixes, clear single-file jobs |
| `high` | **Our default.** Code, tests, decisions, record-keeping |
| `xhigh` | Independent review, full scan, bugs with an unknown cause, changes to the shared core |
| `max` | One very narrow and very hard question; not used in long sessions |

- Raising effort does not make up for an incomplete brief. If the result is bad, look at the brief first.
- If the chat that starts another chat runs at lower effort, the requested effort may not be applied. Once the new chat is open, check which model and effort it is really running with.

## The organizer does not run jobs

The organizer is a long-lived chat in the decision class. Having it write code, run reviews or read long reports is expensive in two ways: it spends the strong model on mechanical work, and it fills up the organizer's context.

- The job goes to a separate build chat with a brief. That chat writes the report and the inbox line.
- The organizer gets back one or two lines and a file path. It reads only the first section of the report.
- If a new chat cannot be opened, the job goes to a suitable idle chat. It is not run inside the organizer.
- When its context is half full, the organizer records the status, writes a handover note and hands its place to a clean organizer.

## Subagent or separate chat

| Subagent | Separate chat |
|---|---|
| The result is needed in this turn | The job finishes on its own and you want to follow it |
| It will read many files and bring back a short answer | It will have its own branch and delivery |
| The user does not need to talk to it | The user may step in and steer it |

A task given to a subagent always states: the goal, the files it may write, what it must not do, the definition of done, and the form of the reply (a file path and at most ten bullet points). Two agents never write to the same file.

Ready-made definitions are in `templates/en/agents/`; model and effort are written in the file:

| Agent | Model, effort | Job |
|---|---|---|
| [builder](../templates/en/agents/builder.md) | opus, `high` | A narrow code job and its test |
| [reviewer](../templates/en/agents/reviewer.md) | opus, `xhigh` | Independent review of a risky change |
| [reviewer-light](../templates/en/agents/reviewer-light.md) | sonnet, `medium` | First review of a small diff |
| [test-runner](../templates/en/agents/test-runner.md) | haiku | Running tests and returning a short result |

## Keeping context cheap

- Ask the code map or the index first, then read only the line range you need.
- Read at most four files at the start: status, brief, the related decision, CLAUDE.md.
- Long output goes to a file; a summary line comes to the chat.
- Independent tool calls are made at the same time.
- Small records are collected and processed together.

## When the usage limit runs low

Plan before the limit runs out, because work that is cut off halfway gets done twice.

| Usage (starting value) | What to do |
|---|---|
| 85 percent | One-line notice to the organizer |
| 88 percent | No new large job starts; running jobs finish their turn and save their records |
| 90 percent | One line to the user, who decides whether to continue |

Work is shifted in this order:

1. **Jobs that suit a light model** move to a light model: lists, record-keeping, watching.
2. **Jobs that need no model** are moved up: test runs, measurements, builds, backups. These can also run on the other machine.
3. **Jobs that need a decision** are collected and decided in one session when the limit renews. Pending decisions are listed in one file.
4. **Unfinished jobs** get an interim record.

Switching machines does not increase your usage limit; it only shares the machine load. When the limit renews, go over the timers and end times set during the restricted days. A forgotten end time silently keeps a watcher off.

## Do not let the machine sit idle

The brief for the next job is written before the current job ends. Keep at least one job ready that does not depend on the user's word. When a machine is idle, the reason is usually not a lack of work but a chat silently waiting for an answer.

## How to tell it is working

- If you see source code in the organizer's context, work is running in the wrong place.
- If review findings are always of the same kind, the build effort is too low or the brief is too weak.
- If a light model's work is often redone, that job is in the wrong class.
