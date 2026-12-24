"""Shared gate: may heavy or light work start right now?

Usage:      python -I gate.py light|heavy <name>
Output:     OPEN  or  CLOSED: <reason>      Exit code: 0 open, 1 closed

Lock folder: "heavy-lock" next to this file, or the GATE_LOCK_DIR environment variable.
owner.txt:   <name> | <job> | QUIET or LOAD | <start> | <latest end>

Read only. Says CLOSED whenever it is not sure.
"""
import os
import sys

LOCK_DIR = os.environ.get("GATE_LOCK_DIR") or os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "heavy-lock"
)


def lock_exists():
    root = os.path.dirname(os.path.abspath(LOCK_DIR))
    if not os.path.isdir(root):
        raise ValueError("lock root not found; the path may be wrong")
    try:
        os.lstat(LOCK_DIR)
    except FileNotFoundError:
        return False
    return True


def read_owner():
    with open(os.path.join(LOCK_DIR, "owner.txt"), encoding="utf-8-sig") as f:
        lines = f.read().splitlines()
    fields = [p.strip() for p in lines[0].split("|")] if lines else []
    if len(fields) != 5 or not fields[0]:
        raise ValueError("owner.txt line does not have 5 fields")
    return fields


def decide(kind, name):
    """Return the reason it is closed; empty text means open."""
    if not lock_exists():
        return "" if kind == "light" else "no lock taken"
    owner, job, mode = read_owner()[:3]
    if kind == "heavy":
        return "" if owner == name else f"lock held by someone else: {owner}, {job}"
    if mode == "LOAD" or (mode == "QUIET" and owner == name):
        return ""
    if mode == "QUIET":
        return f"quiet requested: {owner}, {job}"
    return f"unknown mode: {mode!r}"


def main(argv):
    if len(argv) != 3 or argv[1] not in ("light", "heavy") or not argv[2].strip():
        reason = "usage: gate.py light|heavy <name>"
    else:
        try:
            reason = decide(argv[1], argv[2].strip())
        except Exception as e:
            reason = f"could not read the lock ({type(e).__name__}: {e})"
    print("CLOSED: " + reason if reason else "OPEN")
    return 1 if reason else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(sys.argv))
