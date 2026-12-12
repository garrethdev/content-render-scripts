"""Assemble the 23 rewritten Rules List pieces (last week winners pattern) from HIP execution 226852.
P = HIP pick, R = HIP runner-up, O = original draft, any other string = hand-picked final text."""
import json
P, R, O = "P", "R", "O"
CH = {
 "RL-W01": [R, O, P, R, O],
 "RL-W02": [O, O, O, P, O],
 "RL-W03": [P, O, O, R, O],
 "RL-W04": [R, O, P, "47. The membership expired unused. The jeans I wore before having kids zip again.", R],
 "RL-W05": [R, R, P, P, O],
 "RL-W06": [R, O, P, "I'm 48. At the last party I sat on the couch between both of my skinny aunts, with plenty of room left.", O],
 "RL-W07": [R, P, P, R, P],
 "RL-W08": [R, "My kids learned more from what I did than what I said. My daughter asked me after if her swimsuit was okay too.", O, P, O],
 "RL-W09": [O, O, O, R, P],
 "RL-W10": [R, O, P, O, P],
 "RL-W11": [R, P, O, P, O],
 "RL-W12": [P, R, R, "I'm 43. We did the big slide twice last Saturday.", O],
 "RL-W13": [R, R, O, P, R],
 "RL-W14": [O, P, P, R, R],
 "RL-W15": [P, R, P, R, P],
 "RL-W16": [O, O, P, R, O],
 "RL-W17": [P, P, O, R, P],
 "RL-W18": [O, O, R, O, O],
 "RL-W19": [R, O, P, O, O],
 "RL-W20": [O, P, R, O, O],
 "RL-W21": [R, O, P, P, O],
 "RL-W22": [P, R, P, "I'm 44 and did a cannonball this summer. My son rated it a 9.", O],
 "RL-W23": [O, R, R, O, P],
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
        "slides": slides, "caption": got[4][0], "meta": "video, rewrite on last week's winners",
        "flag": "Built like last week's winners: a named person, their exact words, someone who said nothing, and a proof that isn't the scale. Checked against posted Rules List and Story Wall copy. Through HIP: " + summary(cs) + ". Where HIP changed the meaning I used the runner-up or my draft.",
    })
s = json.dumps(pieces, ensure_ascii=False)
assert "&" not in s and "—" not in s and "–" not in s and " - " not in s, "dash or ampersand"
json.dump(pieces, open("final.json", "w"), indent=1, ensure_ascii=False)
print(len(pieces))
for p in pieces[:3]: print(json.dumps(p, indent=1, ensure_ascii=False))
