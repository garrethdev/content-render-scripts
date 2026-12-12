"""Assemble the 23 fresh Rules List pieces from HIP execution 226832.
P = HIP pick, R = HIP runner-up, O = original draft, any other string = hand-picked final text."""
import json
P, R, O = "P", "R", "O"
CH = {
 "RL-N01": ["I still grab my old size without thinking. Then I'm standing in the fitting room in pants that could fit two of me.", R, P, P, O],
 "RL-N02": [P, R, R, R, R],
 "RL-N03": ["No longer afraid of the scale in the hall. I used to take off my shoes, earrings, and watch.", P, R, "I'm 48. I wish I'd been allowed to ask questions back then.", P],
 "RL-N04": [R, R, P, P, P],
 "RL-N05": [R, P, R, O, O],
 "RL-N06": ["All of my jeans stopped fitting at once. I had to wear leggings to work for three weeks.", P, P, R, P],
 "RL-N07": [P, P, P, R, R],
 "RL-N08": [P, R, "I ate my kids' leftovers while I cleared the table. It was like a whole second dinner each night.", P, P],
 "RL-N09": [P, O, R, P, R],
 "RL-N10": [R, R, R, P, R],
 "RL-N11": [P, O, R, O, P],
 "RL-N12": [R, R, O, R, P],
 "RL-N13": [R, O, R, R, R],
 "RL-N14": ["Someone tells you that you look amazing and you wonder how bad you looked before.", P, O, P, R],
 "RL-N15": ["I used to need a nap after grocery shopping. Last week I did groceries, laundry, and the school pickup.", P, O, R, O],
 "RL-N16": ["The scale can stop for weeks and then drop all at once. I almost quit three times in those weeks.", R, R, O, R],
 "RL-N17": [O, R, O, R, O],
 "RL-N18": [P, "First time I'd been measured in 10 years, and the woman told me I'd been wrong for years.", R, R, O],
 "RL-N19": [P, R, O, P, P],
 "RL-N20": ["She used to make my plate at her house. Now she watches me make it and says nothing, and somehow that's louder.", O, P, R, R],
 "RL-N21": [R, O, P, R, O],
 "RL-N22": [P, R, R, P, P],
 "RL-N23": [R, "I tried on a regular one piece and stayed in the fitting room for ten minutes just looking.", R, R, R],
}
PARTS = ["rule1", "rule2", "rule3", "close", "caption"]
drafts = {d["id"]: d for d in json.load(open("drafts_rules.json"))}
hip = {(o["id"], o["part"]): o for o in json.load(open("hip_rl.json"))}

def pick(pid, part, c):
    o = hip[(pid, part)]
    if c == P: t = o.get("text_humanized") or o["text"]
    elif c == R: t = o.get("text_runner_up") or o["text"]
    elif c == O: t = o["text"]
    else: t = c
    return t.strip().strip('"').strip("'"), c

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
        "slides": slides, "caption": got[4][0], "meta": "video, new hook",
        "flag": "New hook, never used before. Through HIP: " + summary(cs) + ". Where HIP changed the meaning I used the runner-up or my draft.",
    })
s = json.dumps(pieces, ensure_ascii=False)
assert "&" not in s and "—" not in s and "–" not in s and " - " not in s, "dash or ampersand"
json.dump(pieces, open("final_rules_new.json", "w"), indent=1, ensure_ascii=False)
print(len(pieces))
for p in pieces[:3]: print(json.dumps(p, indent=1, ensure_ascii=False))
