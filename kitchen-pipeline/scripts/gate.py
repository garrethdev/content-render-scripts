#!/usr/bin/env python3
"""The kitchen video gate. Run before every generate_video call for a real (non-test) clip.
A FAIL means do not call generate_video. This script does not call Higgsfield; it only
checks the inputs a real video needs, so skipping it is the only way to skip a step,
and skipping it is now visible: every run is logged to config/gate_log.jsonl.

  gate.py check <shot_id> --prompt <file> --ref <video_file|none> --family <name>
      Checks one shot is ready to generate. Exits 0 on PASS, 1 on FAIL.
      --ref none is allowed only with --ref-reason "<why no real reference exists>".

  gate.py batch <family> <n>
      Checks whether n clips of the same family (e.g. "meal8") may be generated in
      one go. Exits 1 unless the family already has a proof (see `prove`), in which
      case n may be anything; without a proof, n must be 1.

  gate.py prove <family> "<owner's own words approving the proof clip>"
      Records that the owner has seen and approved one clip of this family. Only
      after this may `batch` allow more than 1 at a time. Takes the owner's quote,
      not a judge score: a judge pass is never proof.

  gate.py log
      Prints the run log, most recent first.
"""
import json, os, sys, re, datetime, argparse

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(HERE, "config", "gate_state.json")
LOG = os.path.join(HERE, "config", "gate_log.jsonl")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import issues as issues_mod  # scripts/issues.py


def load_state():
    if os.path.exists(STATE):
        return json.load(open(STATE))
    return {"families": {}}


def save_state(d):
    json.dump(d, open(STATE, "w"), indent=1)


def log(event):
    event["ts"] = datetime.datetime.now().isoformat(timespec="seconds")
    with open(LOG, "a") as f:
        f.write(json.dumps(event) + "\n")


def lint_prompt(path):
    d = issues_mod.load()
    text = open(path).read()
    hits = []
    for i in d["issues"]:
        for rule in i.get("lint", []):
            if ("missing" in rule and rule["missing"] not in text) or \
               ("pattern" in rule and re.search(rule["pattern"], text)):
                hits.append((i["severity"], i["id"], rule["warn"]))
    return hits


def check(args):
    problems = []
    if not os.path.exists(args.prompt):
        problems.append(f"no such prompt file: {args.prompt}")
    else:
        hits = lint_prompt(args.prompt)
        for sev, iid, warn in hits:
            if sev in ("high", "critical"):
                problems.append(f"lint [{iid}]: {warn}")

    if args.ref and args.ref.lower() != "none":
        if not os.path.exists(args.ref):
            problems.append(f"--ref given but file does not exist: {args.ref}")
        else:
            refs_json = os.path.join(os.path.dirname(args.ref), "refs.json")
            if not os.path.exists(refs_json):
                problems.append(
                    f"a real video reference needs its refs.json beside it "
                    f"(source_url, what to take, what to ignore): expected {refs_json}"
                )
    else:
        if not args.ref_reason:
            problems.append(
                "no real video reference given (--ref none) and no --ref-reason: "
                "a weak reference is worse than none, but 'none' must be a stated "
                "decision, never a default"
            )

    result = "PASS" if not problems else "FAIL"
    print(f"gate check {args.shot_id}: {result}")
    for p in problems:
        print(" -", p)
    log({"cmd": "check", "shot_id": args.shot_id, "prompt": args.prompt,
         "ref": args.ref, "ref_reason": args.ref_reason, "result": result,
         "problems": problems})
    sys.exit(0 if result == "PASS" else 1)


def batch(args):
    st = load_state()
    fam = st["families"].get(args.family)
    if args.n <= 1:
        result, reason = "PASS", "single clip"
    elif fam and fam.get("proof"):
        result, reason = "PASS", f"family proven: {fam['proof']}"
    else:
        result, reason = "FAIL", (
            f"family '{args.family}' has no proof yet; generate 1, show the owner, "
            f"and run 'gate.py prove {args.family} \"<his words>\"' before making more"
        )
    print(f"gate batch {args.family} x{args.n}: {result} ({reason})")
    log({"cmd": "batch", "family": args.family, "n": args.n, "result": result, "reason": reason})
    sys.exit(0 if result == "PASS" else 1)


def prove(args):
    st = load_state()
    st["families"].setdefault(args.family, {})["proof"] = args.quote
    st["families"][args.family]["proved_at"] = datetime.datetime.now().isoformat(timespec="seconds")
    save_state(st)
    print(f"recorded proof for '{args.family}': {args.quote!r}")
    log({"cmd": "prove", "family": args.family, "quote": args.quote})


def show_log(args):
    if not os.path.exists(LOG):
        print("(no runs yet)"); return
    lines = open(LOG).read().splitlines()
    for line in reversed(lines[-50:]):
        e = json.loads(line)
        print(e["ts"], e["cmd"], {k: v for k, v in e.items() if k not in ("ts", "cmd")})


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="action", required=True)

    c = sub.add_parser("check")
    c.add_argument("shot_id")
    c.add_argument("--prompt", required=True)
    c.add_argument("--ref", required=True, help="path to a real reference video, or 'none'")
    c.add_argument("--ref-reason", default="")
    c.add_argument("--family", default="")
    c.set_defaults(func=check)

    b = sub.add_parser("batch")
    b.add_argument("family")
    b.add_argument("n", type=int)
    b.set_defaults(func=batch)

    p = sub.add_parser("prove")
    p.add_argument("family")
    p.add_argument("quote")
    p.set_defaults(func=prove)

    sub.add_parser("log").set_defaults(func=show_log)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
