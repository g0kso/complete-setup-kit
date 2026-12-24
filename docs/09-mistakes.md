# 9. Our mistakes

These are method mistakes that happened while we were building this method; product details have been removed. Each row says what happened, the rule, and how to catch it. You can use them as a starting point for your own lessons file.

## Working with the user

| What happened | Rule | How to catch it |
|---|---|---|
| **The user's words were rewritten as a decision.** After passing through a few hands, the summarized words had turned into a different request. | The words are written verbatim; the interpretation goes on a separate line. | Does the basis of the decision contain the words in quotation marks? |
| **The solution took the place of the request.** A technique found to fix a defect was presented to the user as "your plan", and it erased another of their requests. | A technique is written under the technique's own name. While a defect is being fixed, the whole request list is read again. | Does every item that says "it will be like this" trace back to something the user said? |
| **A question was taken as a decision.** The question "Why are we doing this?" got the job cancelled. | Work does not stop without an explicit "don't do it"; the question is answered. | Is there an explicit statement next to the cancellation record? |
| **A request was taken as a question.** "Could we add this?" went into a research note and the work was not done. | A request phrased as a question becomes a job, or is clarified the same day. | Does each of the user's last ten requests have a job line? |
| **A made-up procedure stopped the work.** A chat waited for an answer because of a rule that was not written anywhere. | Anything cited as a rule must come with its location. For reversible work: decide, write it down, carry on. | Does every line that says "waiting" name the source of the decision it is waiting for? |
| **A choice was asked for without showing it.** The user could not tell what to base the decision on. | The options are shown in the same message as the question. An option whose difference cannot be stated in one sentence is not asked about. | Does the message with the question contain the options themselves? |
| **An approval was carried to another chat.** A deletion approval given to one chat was forwarded to the chat that would do the work; that chat rightly refused it. | For irreversible work, the user writes the approval directly in the chat that **will do** the work. Give the user the link to that chat and a ready-made sentence. | Is the approval sentence in the transcript of the chat that ran the command? |

## Measurement

| What happened | Rule | How to catch it |
|---|---|---|
| **The measurement was taken under the wrong conditions.** The speed measured in development mode did not hold in the packaged product. | Measure on the latest commit and under the user's real conditions; the conditions are written with the result. | Does the line state the commit, settings, load and run mode? |
| **Other work contaminated the measurement.** The difference between two runs was really the load on the machine. | A measurement takes the lock as `QUIET`; a contaminated number is thrown away. | Was there another run during the time span of the two runs? |
| **The requested value was written as the measured value.** The tool wrote the interval that was set; the actual one was different. | The tool measures its own conditions and writes what actually happened. | Are the requested and actual values side by side? |
| **An empty run counted as green.** No test was opened, and "0 failed" was written. | "0 failed" is valid only together with "passed > 0". | Does the JSON have a passed count, and is the file's timestamp new? |
| **The wrong exit code was read.** The command at the end of the pipeline hid the error. | The code is taken right after the command; the verdict comes from the JSON. | Does the tool report an error on a test that fails on purpose? |
| **The total improved, one record got worse.** One important case was much worse, and the total hid it. | Every record is compared separately; the worst three are written down. | Is the number of rows that got worse than the base stated? |
| **The measured copy was not the delivered code.** A copy with added experiment switches had silently drifted away. | The final table is run on a clean copy taken from the tip. | Is the tip commit stated at the top of the table? |

## Tests

| What happened | Rule | How to catch it |
|---|---|---|
| **The test did not check the setting the product uses.** Tests were green with a loose setting while the product ran with a strict one. | At least one test takes the setting from the product's own source. | Is the setting in the test written by hand? |
| **The test never reached the repaired line.** It stayed green even when the fix was removed. | Every part of the fix, when removed, produces its own red. | Mutation table ([section 6](06-review-and-scanning.md)). |
| **Only the nearby tests were run.** A shared file changed, and the places that use it broke. | All tests that use the shared file are run; at merge, all tests. | Does the delivery name the groups that were not run? |
| **Synthetic data did not match reality.** A rule that passed with synthetic input did not hold on real data. | A rule change is not delivered until it has been tested with real data. | Are real and synthetic separate columns in the table? |
| **A known defect was forgotten.** The "expected red" test stayed silent even as the defect grew. | Put a test next to it that holds today's value; write down who owns the defect. | Does every expected red have a second test? |

## Organization

| What happened | Rule | How to catch it |
|---|---|---|
| **Work was done without the needed skills.** The skills were installed, but nobody loaded them. | The brief has a skills line, and it is checked against the transcript. | Do the calls in the transcript match the brief? |
| **Work was done in an old repo.** The documents pointed to a folder that had been moved. | The brief states the full path and the base commit; the first command measures them. | Does the output of the first command match the base? |
| **Many topics were merged in one branch.** The product got worse, and nobody could find which change did it. | One topic, one branch, one delivery. | Can the branch be named in a single sentence? |
| **A merge without conflicts conflicted in behavior.** There was no text conflict, but two changes broke each other. | Tests for the behavior both branches touch are run on the merged result. | Is the list of overlapping behavior in the verdict? |
| **A "stop" message was taken to mean stopped.** The work was still running, and the user was told "it stopped". | Do not write "stopped" before seeing a reply or a measurement. | Is there evidence next to the sentence? |
| **A forgotten lock kept everyone waiting.** The lock of an interrupted run was left behind. | When a run is interrupted, the lock is the first place to look. | Is the lock past its latest end time? |
| **A shared file was regenerated from scratch.** Another chat's lines were deleted. | Shared files are append-only. | Is the number of deleted lines in the change 0? |
| **There was a link inside a folder to be deleted.** The link pointed to a folder that had to stay; it was noticed before the deletion. | Links are scanned for at every level. The link is removed first, and the contents of the folder it points to are not deleted. | Does the list state how many links point outside? |
| **Refused work was done with another tool.** A script refused for security reasons was run another way. | A refusal stops the work, not just the route. It is reported to the user. | After the refusal, is there another call that does the same thing? |
| **A paid tool was opened as a "backup".** Its mention in the plan was taken as permission. | A step that spends money or credits needs explicit words for that job. | Are the user's words next to the expense? |

## Common root

Most of these mistakes come from three roots: **writing without measuring, changing someone's words, waiting in silence.** If a mistake does not fit the table, ask about these three first.
