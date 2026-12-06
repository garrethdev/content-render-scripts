#!/usr/bin/env python3
"""Recurring issues log (config/known_issues.json).

  issues.py lint <prompt file> [...]   check prompts for wording that caused known faults; exit 1 if any HIGH warning
  issues.py seen <issue_id> <shot> <take> "<note>"   record a fault a judge saw
  issues.py add <issue_id> "<symptom>" "<cause>" "<fix>"   add a new recurring issue
  issues.py report                     counts per issue, most seen first
"""
import json, os, re, sys, datetime, fcntl, contextlib

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(HERE, "config", "known_issues.json")


@contextlib.contextmanager
def locked():
    # several judges write at once; hold a lock across read-modify-write
    with open(PATH + ".lock", "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        yield


def load():
    return json.load(open(PATH))


def save(d):
    json.dump(d, open(PATH, "w"), indent=1, ensure_ascii=False)


def lint(files):
    d = load(); bad = 0
    for f in files:
        text = open(f).read()
        hits = []
        for i in d["issues"]:
            for rule in i.get("lint", []):
                if ("missing" in rule and rule["missing"] not in text) or ("pattern" in rule and re.search(rule["pattern"], text)):
                    hits.append((i["severity"], i["id"], rule["warn"]))
        print("==", f, "OK" if not hits else "")
        for sev, iid, w in hits:
            print("  [%s] %s: %s" % (sev.upper(), iid, w))
            if sev in ("high", "critical"):
                bad += 1
    sys.exit(1 if bad else 0)


def seen(iid, shot, take, note):
  with locked():
    d = load()
    for i in d["issues"]:
        if i["id"] == iid:
            i["seen"].append({"shot": shot, "take": take, "note": note, "date": datetime.date.today().isoformat()})
            save(d); print("logged", iid, shot, take); return
    sys.exit("no issue %s; add it first with: issues.py add" % iid)


def add(iid, symptom, cause, fix):
  with locked():
    d = load()
    if any(i["id"] == iid for i in d["issues"]):
        sys.exit("exists: " + iid)
    d["issues"].append({"id": iid, "symptom": symptom, "cause": cause, "fix": fix, "lint": [], "severity": "medium", "seen": []})
    save(d); print("added", iid)


def report_md(out):
    d = load(); L = ["# Recurring issues log", "", "Generated from config/known_issues.json by scripts/issues.py report --md. Every prompt is checked against this list before a draft is made; judges add each fault they see.", "", "| Seen | Issue | What happens | Cause | Fix |", "|---|---|---|---|---|"]
    for i in sorted(d["issues"], key=lambda x: -len(x["seen"])):
        L.append("| %d | %s | %s | %s | %s |" % (len(i["seen"]), i["id"], i["symptom"], i["cause"], i["fix"]))
    open(out, "w").write("\n".join(L) + "\n"); print("wrote", out)


def report():
    if "--md" in sys.argv:
        return report_md(os.path.join(HERE, "ISSUES_LOG.md"))
    d = load()
    for i in sorted(d["issues"], key=lambda x: -len(x["seen"])):
        print("%3d  %-18s %s" % (len(i["seen"]), i["id"], i["symptom"][:90]))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    {"lint": lambda: lint(a[1:]), "seen": lambda: seen(*a[1:5]), "add": lambda: add(*a[1:5]), "report": report}[a[0]]()
