# VERDICT: <ACCEPT | CONDITIONAL | REJECT>

<One or two sentences of reasoning. If CONDITIONAL, the conditions, numbered and measurable.>

- **Job:** <name> · **branch:** <branch> @ <tip>
- **Base:** <commit ID> · **merge tip it was tried on:** <commit ID> · **conflicts:** <yes / no>
- **Reviewer:** <chat; did not write the work> · **date, time:** <measured>
- **Skills loaded:** <list>

## Three worst numbers

| Measure and its condition | Base | Branch | Merge tip (without the branch) | Trial merge |
|---|---|---|---|---|
| <worst> | | | | |
| <second> | | | | |
| <third> | | | | |

## Test setup check

Known number reproduced: <which one, expected, actual>

## Findings

### <no>. <severity: high | medium | low> · <type> · <short name>

- **Where:** <file:line>
- **How it is triggered:** <steps>
- **What the user sees:** <effect>
- **How it was seen:** <by running | in the code>
- **Suggestion:** <fix or test>

## With the rule removed

| Part removed | Tests that turned red | Real effect |
|---|---|---|
| None (control) | | |
| <part> | | |

## Tests

| Suite | Passed | Failed | Skipped | JSON file |
|---|---|---|---|---|
| <suite> | | | | |

## What I did not run

- <suite or condition, and why>

## Reproducing

```
<command>
```

Test setup folder: <path>
