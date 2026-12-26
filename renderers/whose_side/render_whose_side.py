"""Whose Side sample render: six cards in the Divorce Recovery card look (her photos, white text boxes)."""
import json, os, sys, re, random
os.environ["DR_SF_DIR"] = "/home/claude/overnight/sf"
sys.path.insert(0, "/home/claude/crs-main/renderers/divorce_recovery"); sys.path.insert(0, "/home/claude/crs-main")
import render_divorce_recovery as R
R.SF_DIR = "/home/claude/overnight/sf"
R._public = lambda path: f"https://qlcmgxgwpzmiebzxflai.supabase.co/storage/v1/object/public/{R.BUCKET}/{path}"
S = json.load(open("/home/claude/overnight/dr_snap.json"))
src = open("/home/claude/overnight/run_dr1226.py").read()
exec(src[src.index("def fetch_pools"):src.index("R.fetch_pools = fetch_pools")])
pools, usage = fetch_pools(), fetch_usage()
KINDS = {2: "before", 3: "before", 4: "before", 5: "after_wide", 6: "after"}
decks = [x for x in json.load(open("/home/claude/nextweek/per/batch.json")) if x["type"] == "Whose Side"]
want = sys.argv[1:]
import up
res = {}
for i, x in enumerate(decks):
    cid = "WS-%03d" % (i + 1)
    if want and cid not in want: continue
    cards = [re.sub(r"^\d+\.\s*", "", l) for l in x["text"].split("\n")]
    picks = R.pick_images(cid, pools, usage, KINDS)
    for u in picks.values():
        if isinstance(u, str): usage[u] = usage.get(u, 0) + 1
    out = f"/home/claude/overnight/out/ws/{cid}"; os.makedirs(out, exist_ok=True)
    for n, text in enumerate(cards, 1):
        img = R.fit(R.load_image(picks[str(n)]))
        top = R.TOP_SLOT if n == 1 else R.place_text(img, text)
        img = R.draw_block(img, text, top, R.slot_move(cid, n, top))
        img.convert("RGB").save(f"{out}/slide_{n:02d}.jpg", "JPEG", quality=92)
    urls = [up.upload(f"{out}/slide_{n:02d}.jpg", "rich-life-images", f"whose-side/renders/{cid}/slide_{n:02d}.jpg") for n in range(1, len(cards) + 1)]
    res[cid] = dict(story_id=x["story_id"], cards=cards, caption=x.get("caption"), reviewer=x.get("reviewer"), urls=urls, picks=picks)
    json.dump(res, open("/home/claude/overnight/ws_res.json", "w"))
    print(cid, x["story_id"], [len(c) for c in cards], flush=True)
