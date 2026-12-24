"""Installs the method into a project. Never overwrites a file, never deletes anything.

Try first (only lists):
  python -I install.py --name <project> --machine PC-A --repo <repo> --plan <plan> --lock <lock-root> [--backup <backup>]
Then run the same command with --apply. For Turkish files add --lang tr.

On the second computer leave out --repo: only that machine's inbox and the gate script are installed.
The plan folder must be synced first.
Does not go online, does not change settings or permissions, does not commit.
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
T = os.path.join(HERE, "templates")
SHARED = ("gate.py",)


def inside(child, parent):
    c, p = (os.path.normcase(os.path.realpath(x)) for x in (child, parent))
    try:
        return os.path.commonpath([c, p]) == p
    except ValueError:
        return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True)
    ap.add_argument("--machine", default="PC-A")
    ap.add_argument("--repo")
    ap.add_argument("--plan", required=True)
    ap.add_argument("--lock", required=True)
    ap.add_argument("--backup", help="where backup.py puts its dated folders; best on another disk")
    ap.add_argument("--lang", choices=("en", "tr"), default="en")
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()

    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a.name):
        ap.error("--name must be lowercase letters, digits and dashes, for example my-app")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", a.machine):
        ap.error("--machine may contain only letters, digits, - and _")
    if a.repo and not os.path.isdir(a.repo):
        ap.error("--repo folder not found: " + a.repo)
    if a.repo and (inside(a.plan, a.repo) or inside(a.lock, a.repo)):
        ap.error("--plan and --lock must be outside the code repo")
    if a.repo and inside(a.repo, a.plan):
        ap.error("--repo cannot be inside the plan folder; the plan is synced, the code repo is not")
    if not a.repo and not os.path.isfile(os.path.join(a.plan, "STATUS.md")):
        ap.error("no STATUS.md in the plan. On first install give --repo; on the second computer finish syncing first")
    if inside(a.lock, a.plan) or inside(a.plan, a.lock):
        ap.error("--plan and --lock must be separate folders; the plan is synced, the lock is not")

    for x in (a.repo, a.plan):
        if a.backup and x and inside(a.backup, x):
            ap.error("--backup must be outside the repo and the plan")

    def p(x):
        return os.path.abspath(x).replace("\\", "/")

    values = {"<project>": a.name, "<proje>": a.name, "<machine>": a.machine, "<makine>": a.machine,
              "<plan>": p(a.plan), "<lock-root>": p(a.lock), "<kilit-kökü>": p(a.lock),
              "<method>": p(HERE), "<yöntem>": p(HERE)}
    if a.repo:
        values.update({"<repo>": p(a.repo), "<depo>": p(a.repo)})
    if a.backup:
        values.update({"<backup>": p(a.backup), "<yedek>": p(a.backup)})
    src_root = os.path.join(T, a.lang)

    jobs = [("inbox.md", a.plan, "INBOX-%s.md" % a.machine), ("gate.py", a.lock, "gate.py")]
    if a.repo:
        jobs += [("status.md", a.plan, "STATUS.md"), ("decisions.md", a.plan, "DECISIONS.md"),
                 ("skill-map.md", a.plan, "SKILL-MAP.md"), ("project-CLAUDE.md", a.repo, "CLAUDE.md")]
        for s in sorted(os.listdir(os.path.join(src_root, "skills"))):
            target = a.name + "-lessons" if s == "lessons" else s
            jobs.append(("skills/%s/SKILL.md" % s, a.repo, ".claude/skills/%s/SKILL.md" % target))
        for g in sorted(os.listdir(os.path.join(src_root, "agents"))):
            jobs.append(("agents/" + g, a.repo, ".claude/agents/" + g))

    made = kept = 0
    for src, root, rel in jobs:
        dst = os.path.join(root, *rel.split("/"))
        if os.path.lexists(dst):
            kept += 1
            print("EXISTS, untouched  " + p(dst))
            continue
        made += 1
        print(("WROTE              " if a.apply else "would write        ") + p(dst))
        if a.apply:
            with open(os.path.join(T if src in SHARED else src_root, *src.split("/")), encoding="utf-8") as f:
                text = f.read()
            if not src.endswith(".py"):
                for k, v in values.items():
                    text = text.replace(k, v)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(dst, "x", encoding="utf-8", newline="\n") as f:
                f.write(text)
    if a.apply:
        for d in ("briefs", "reports") if a.repo else ():
            os.makedirs(os.path.join(a.plan, d), exist_ok=True)
        os.makedirs(os.path.join(a.lock, "queue"), exist_ok=True)

    print("\nnew %d, existing %d" % (made, kept))
    if not a.apply:
        print("Nothing was written. To write, add --apply to the same command.")
    elif a.repo:
        if kept:
            print("Existing files were not touched; add what you need from templates/ yourself.")
        if not a.backup:
            print("No --backup given: write the backup folder in .claude/skills/save-record/SKILL.md, step 9.")
        print("Next: fill in the <...> places in CLAUDE.md, then commit.")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
