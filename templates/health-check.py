"""Health check for the plan folder. Fixes nothing, deletes nothing.

Usage:     python -I health-check.py <plan> [--beat <machine>] [--stale <minutes>]
  --beat   writes an "alive" line to HEARTBEAT-<machine>.txt (the only file it writes)
  --stale  warns when the other machine's line is older than this (default 30)

Exit code: 0 no errors, 1 errors found, 2 wrong usage
"""
import argparse
import os
import re
import shutil
import sys
import time

NEEDED = ("STATUS.md", "DECISIONS.md")
SECRET = re.compile(r"^(\.env(\..+)?|auth\.json|\.credentials\.json|.+\.(pem|key))$", re.I)


def fail_walk(err):
    raise err


def scan(plan):
    errors, count = [], 0
    for base, dirs, files in os.walk(plan, onerror=fail_walk):
        rel = os.path.relpath(base, plan)
        if ".git" in dirs or ".git" in files:
            errors.append("code repo inside the synced folder: " + rel)
        dirs[:] = [d for d in dirs if d not in (".git", ".stversions", "node_modules")]
        for name in files:
            count += 1
            where = os.path.normpath(os.path.join(rel, name))
            if ".sync-conflict-" in name:
                errors.append("conflict copy: " + where)
            if SECRET.match(name):
                errors.append("possible secret: " + where)
    return errors, count


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("plan")
    ap.add_argument("--beat")
    ap.add_argument("--stale", type=float, default=30)
    a = ap.parse_args()
    if not os.path.isdir(a.plan):
        print("ERROR plan folder not found: " + a.plan)
        return 2
    if a.beat and not re.fullmatch(r"[A-Za-z0-9_-]+", a.beat):
        print("ERROR machine name may contain only letters, digits, - and _")
        return 2

    errors, count = scan(a.plan)
    warnings = []
    names = os.listdir(a.plan)
    errors += ["missing file: " + n for n in NEEDED if n not in names]
    if not any(re.fullmatch(r"INBOX-.+\.md", n) for n in names):
        errors.append("no inbox file: INBOX-<machine>.md")

    free = shutil.disk_usage(a.plan)
    if free.free < free.total * 0.10:
        warnings.append("free disk space below 10 percent")

    now = time.time()
    if a.beat:
        line = "%s | %s | free disk %d GB | errors %d\n" % (
            time.strftime("%Y-%m-%d %H:%M:%S"), a.beat, free.free // 10**9, len(errors))
        with open(os.path.join(a.plan, "HEARTBEAT-%s.txt" % a.beat), "w", encoding="utf-8") as f:
            f.write(line)
    inboxes = {n[6:-3] for n in names if re.fullmatch(r"INBOX-[A-Za-z0-9_-]+\.md", n)}
    if a.beat or len(inboxes) > 1:
        for m in sorted(inboxes - {a.beat}):
            if "HEARTBEAT-%s.txt" % m not in names:
                warnings.append(m + " has never written an alive line")
    for n in sorted(names):
        m = re.fullmatch(r"HEARTBEAT-([A-Za-z0-9_-]+)\.txt", n)
        if m and m.group(1) != a.beat:
            age = (now - os.path.getmtime(os.path.join(a.plan, n))) / 60
            if age > a.stale:
                warnings.append("%s silent for %d minutes" % (m.group(1), age))

    for e in errors:
        print("ERROR " + e)
    for w in warnings:
        print("WARN  " + w)
    print("files checked %d, errors %d, warnings %d" % (count, len(errors), len(warnings)))
    return 1 if errors else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
