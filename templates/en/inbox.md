# Inbox: <machine>

Only chats on `<machine>` write to this file; everyone reads it.

- Add only at the end, one line at a time. Old lines are not changed or deleted.
- Measure the time right before writing the line. If it was not measured, write "time not measured".
- Copy the commit ID from command output.
- Details go in the report; the line holds its path.
- A wrong line is fixed with a new CORRECTION line.

Types: STARTED · READY · BRANCH WRITTEN · REVIEW · NEW BASE · DECISION NEEDED · DECISION (pending approval) · INFO · CORRECTION · BRANCH MERGED · SKIPPED · SELF-REPORT · READ

General format:

`- <day time> · <from> → <to> · <TYPE> · <result, file path>`

Code delivery:

`- <day time> · <from> → <to> · BRANCH WRITTEN · <branch> @ <tip> · base <base> · <bundle file> · SHA-256 <hash> · not run: <test groups>`

Decision request:

`- <day time> · <from> → <to> · DECISION NEEDED · <question> · my suggestion: <suggestion> · <file path> · meanwhile: <ongoing work>`

---

<!-- lines go below this rule -->
