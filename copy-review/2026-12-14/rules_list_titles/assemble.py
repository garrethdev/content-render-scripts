"""Assemble the 23 rewritten Rules List pieces (last week winners pattern) from HIP execution 226867.
P = HIP pick, R = HIP runner-up, O = original draft, any other string = hand-picked final text."""
import json
P, R, O = "P", "R", "O"
CH = {
 "RL-W01": [R, O, R, O, O],
 "RL-W02": [O, O, P, P, P],
 "RL-W03": [O, P, O, P, O],
 "RL-W04": [R, R, R, O, P],
 "RL-W05": [O, O, O, P, O],
 "RL-W06": [O, O, R, R, R],
 "RL-W07": [R, O, R, P, P],
 "RL-W08": [P, R, O, P, O],
 "RL-W09": [O, O, P, P, P],
 "RL-W10": [O, R, R, O, P],
 "RL-W11": [R, O, P, R, O],
 "RL-W12": [P, O, O, "I'm 43. We're sharing jeans. She still takes my good pair.", P],
 "RL-W13": [P, P, P, R, P],
 "RL-W14": [R, R, R, O, O],
 "RL-W15": [R, O, P, O, O],
 "RL-W16": [R, O, O, O, P],
 "RL-W17": [O, P, O, R, P],
 "RL-W18": [O, P, R, R, O],
 "RL-W19": [O, O, O, O, O],
 "RL-W20": [R, R, R, P, P],
 "RL-W21": [O, R, P, R, O],
 "RL-W22": [R, O, O, O, O],
 "RL-W23": [R, O, P, O, P],
}
PARTS = ["rule1", "rule2", "rule3", "close", "caption"]
drafts = {d["id"]: d for d in json.load(open("drafts.json"))}
hip = {(o["id"], o["part"]): o for o in json.load(open("hip.json"))}

def pick(pid, part, c):
    o = hip[(pid, part)]
    if c == P: t = o.get("text_humanized") or o["text"]
    elif c == R: t = o.get("text_runner_up") or o["text"]
    elif c == O: t = o["text"]
    else: t = c
    t = t.strip()
    for q in ('"', "'"):
        if len(t) > 1 and t[0] == q and t[-1] == q and t.count(q) == 2:
            t = t[1:-1]
    return t, c

def summary(cs):
    n = {k: sum(1 for c in cs if c == k) for k in (P, R, O)}
    h = 5 - sum(n.values())
    pl = lambda k, w: f"{k} {w}" + ("" if k == 1 else "s")
    bits = [pl(n[P], "HIP pick"), pl(n[R], "runner-up")]
    if h: bits.append(f"{h} with a small fix")
    if n[O]: bits.append(f"{n[O]} kept as written")
    return ", ".join(bits)

pieces = []
for pid, cs in CH.items():
    got = [pick(pid, part, c) for part, c in zip(PARTS, cs)]
    src = {P: "HIP pick", R: "HIP runner-up", O: "kept my draft"}
    notes = []
    for part, (t, c) in zip(PARTS, got):
        notes.append(f"{part}: {src.get(c, 'HIP with a hand fix')}")
    slides = [f"{i}. {got[i-1][0]}" for i in (1, 2, 3)] + [got[3][0]]
    pieces.append({
        "id": pid, "lane": "rules_list_video", "hook": drafts[pid]["hook"],
        "slides": slides, "caption": got[4][0], "meta": "video, list title rewrite",
        "flag": "Headline rewritten as a list title, with the person and their words moved inside the rules. Through HIP: " + summary(cs) + ". Where HIP changed the meaning I used the runner-up or my draft.",
    })
s = json.dumps(pieces, ensure_ascii=False)
assert "&" not in s and "—" not in s and "–" not in s and " - " not in s, "dash or ampersand"
json.dump(pieces, open("final.json", "w"), indent=1, ensure_ascii=False)
print(len(pieces))
for p in pieces[:3]: print(json.dumps(p, indent=1, ensure_ascii=False))
