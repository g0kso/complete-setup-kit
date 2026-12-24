# Lock line

`<lock-folder>/owner.txt` is a single line:

```
<name> | <job> | <QUIET or LOAD> | <start> | <latest end>
```

| Field | Rule |
|---|---|
| `<name>` | Name of the chat that takes the lock. Same as the name given to the gate; contains no vertical bar |
| `<job>` | What is running, in a few words |
| `QUIET` / `LOAD` | `QUIET`: a measurement is running, light work waits too. `LOAD`: heavy work is running, light work may continue |
| `<start>` | Measured time |
| `<latest end>` | If it passes, the owner releases the lock or renews the line |

Queue file: `<lock-root>/queue/<unix-seconds>-<name>` (empty file)

When releasing: the queue file, then `owner.txt`, then the folder.
