"""Backs up the code repo and the plan folder, then verifies the copies. Deletes no backup.

Usage:  python -I backup.py --repo <repo> --plan <plan> --to <backup-folder> [--max-age 7] [--force]
  --max-age  skip when this project's newest backup is intact and younger than this many days
  --force    back up now, whatever the age

Writes one dated folder: repo.bundle, plan.zip, SHA256.txt. SHA256.txt is written last,
so a folder without it is an unfinished backup. Several projects may share one --to folder.

Not included: uncommitted, untracked and ignored files, submodule contents, Git LFS files,
symbolic links and empty folders in the plan, and these folders inside the plan:
.git, .stversions, node_modules, __pycache__. Whatever is found is listed as WARN.

Exit code: 0 fine or skipped, 1 backup failed, 2 wrong usage
"""
import argparse
import hashlib
import os
import subprocess
import sys
import tempfile
import time
import zipfile

SKIP = {".git", ".stversions", "node_modules", "__pycache__"}
FILES = ("repo.bundle", "plan.zip")


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise RuntimeError("git %s: %s" % (args[0], r.stderr.strip()))
    return r.stdout


def real(path):
    return os.path.normcase(os.path.realpath(path)).replace("\\", "/")


def inside(child, parent):
    return (real(child) + "/").startswith(real(parent).rstrip("/") + "/")


def existing(path):
    path = os.path.abspath(path)
    while not os.path.isdir(path):
        parent = os.path.dirname(path)
        if parent == path:
            raise RuntimeError("drive not found: " + path)
        path = parent
    return path


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def intact(folder, source):
    """True when the folder is a finished, undamaged backup of the same repo and plan."""
    try:
        with open(os.path.join(folder, "SHA256.txt"), encoding="utf-8") as f:
            lines = f.read().splitlines()
        if lines[0] != source:
            return False
        want = dict(reversed(x.split("  ", 1)) for x in lines[1:])
        return set(want) == set(FILES) and all(digest(os.path.join(folder, n)) == want[n] for n in FILES)
    except (OSError, ValueError, IndexError):
        return False


def fail_walk(err):
    raise err


def save_repo(repo, target):
    if not git(repo, "for-each-ref", "--count=1").strip():
        raise RuntimeError("the repo has no commits yet; nothing to back up")
    if git(repo, "rev-parse", "--is-shallow-repository").strip() == "true":
        raise RuntimeError("shallow clone; run 'git fetch --unshallow' first")
    for line in git(repo, "worktree", "list", "--porcelain").splitlines():
        if line.startswith("worktree ") and os.path.isdir(line[9:]):
            status = git(line[9:], "status", "--porcelain", "-uall", "--ignored=matching").splitlines()
            dirty = sum(not x.startswith("!!") for x in status)
            if dirty:
                print("WARN  not in the backup, %d uncommitted file(s): %s" % (dirty, line[9:]))
            if len(status) > dirty:
                print("WARN  not in the backup, %d ignored item(s) such as .env: %s" % (len(status) - dirty, line[9:]))
    if os.path.exists(os.path.join(repo, ".gitmodules")):
        print("WARN  submodule contents are not in the backup")
    attributes = os.path.join(repo, ".gitattributes")
    if os.path.isfile(attributes):
        with open(attributes, encoding="utf-8", errors="replace") as f:
            if "filter=lfs" in f.read():
                print("WARN  Git LFS files are not in the backup, only their pointers")
    refs = {tuple(x.split(" ", 1)) for x in git(repo, "show-ref").splitlines()}
    git(repo, "bundle", "create", target, "--all")
    kept = {tuple(x.split(" ", 1)) for x in git(repo, "bundle", "list-heads", target).splitlines()}
    if refs - kept:
        raise RuntimeError("%d ref(s) missing from the bundle" % len(refs - kept))
    # An empty repo has none of the objects, so this fails if the bundle cannot stand alone.
    with tempfile.TemporaryDirectory(prefix="backup-check-") as empty:
        git(empty, "init", "-q", "--bare")
        git(empty, "bundle", "verify", target)
    return len(refs)


def save_plan(plan, target):
    names = []
    with zipfile.ZipFile(target, "x", zipfile.ZIP_DEFLATED, strict_timestamps=False) as z:
        for base, dirs, files in os.walk(plan, onerror=fail_walk):
            for d in list(dirs):
                path = os.path.join(base, d)
                if d in SKIP or os.path.islink(path):
                    dirs.remove(d)
                    print("WARN  not in the backup, skipped folder: " + path)
            for name in files:
                path = os.path.join(base, name)
                if os.path.islink(path):
                    print("WARN  not in the backup, link: " + path)
                    continue
                names.append(os.path.relpath(path, plan).replace(os.sep, "/"))
                z.write(path, names[-1])
    with zipfile.ZipFile(target) as z:
        bad = z.testzip()
        if bad or sorted(z.namelist()) != sorted(names):
            raise RuntimeError("plan.zip does not match the folder: %s" % bad)
    return len(names)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--to", required=True)
    ap.add_argument("--max-age", type=float, default=7)
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()
    for x in (a.repo, a.plan):
        if not os.path.isdir(x):
            ap.error("folder not found: " + x)
        if inside(a.to, x):
            ap.error("--to must be outside the repo and the plan")

    place = existing(a.to)
    source = "repo %s | plan %s" % (real(a.repo), real(a.plan))
    if not a.force and os.path.isdir(a.to):
        for d in sorted(os.listdir(a.to), reverse=True):
            mark = os.path.join(a.to, d, "SHA256.txt")
            if not os.path.isfile(mark):
                continue
            age = (time.time() - os.path.getmtime(mark)) / 86400
            if age < a.max_age and intact(os.path.join(a.to, d), source):
                print("SKIP  newest intact backup is %.1f days old: %s" % (age, d))
                return 0

    if os.stat(place).st_dev in (os.stat(a.repo).st_dev, os.stat(a.plan).st_dev):
        print("WARN  same drive as the original; keep a second copy on another physical disk")
    folder = os.path.join(a.to, time.strftime("%Y-%m-%d-%H%M%S"))
    os.makedirs(folder)
    refs = save_repo(a.repo, os.path.abspath(os.path.join(folder, FILES[0])))
    count = save_plan(a.plan, os.path.join(folder, FILES[1]))
    lines = [source + "\n"] + ["%s  %s\n" % (digest(os.path.join(folder, n)), n) for n in FILES]
    with open(os.path.join(folder, "SHA256.txt"), "x", encoding="utf-8", newline="\n") as f:
        f.writelines(lines)
    print("OK    %s | refs %d | plan files %d" % (folder, refs, count))
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    try:
        sys.exit(main())
    except (OSError, RuntimeError, zipfile.BadZipFile) as e:
        print("ERROR %s" % e)
        sys.exit(1)
