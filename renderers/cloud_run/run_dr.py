import json, os, sys, io, re, datetime as dt
os.environ["DR_SF_DIR"] = "/home/claude/overnight/sf"
sys.path.insert(0, "/home/claude/crs-main/renderers/divorce_recovery"); sys.path.insert(0, "/home/claude/crs-main")
import render_divorce_recovery as R
import shim, up
R.SF_DIR = "/home/claude/overnight/sf"
R._public = lambda path: f"https://qlcmgxgwpzmiebzxflai.supabase.co/storage/v1/object/public/{R.BUCKET}/{path}"
S = json.load(open("/home/claude/overnight/dr_snap.json"))
src = json.load(open("/home/claude/overnight/dr.json"))
ids = ["DRC-0238", "DRC-0239", "DRC-0240", "DRC-0241", "DRC-0242", "DRC-0243"]
rows = []
for cid, x in zip(ids, src):
    r = dict(x); r["carousel_id"] = cid; r["caption"] = r.get("caption") or x["deck"].get("caption"); rows.append(r)
rec = shim.Recorder("dr")
def fetch_pools():
    import requests
    covers = [c["public_url"] for c in requests.get(R._public(R.COVER_MANIFEST), timeout=30).json()["covers"]]
    photos = [p for p in S["photos"] if p.get("image_url")]
    text = lambda p: f"{p.get('content') or ''} {p.get('framing') or ''}".lower()
    alone = lambda p: not any(w in text(p) for w in R.NOT_ALONE)
    after = [p for p in photos if p.get("image_type") == "After" and alone(p)]
    return {"covers": covers, "after": [p["image_url"] for p in after],
            "wallpaper": [p["image_url"] for p in after if any(w in text(p) for w in R.WALLPAPER_PREFER)],
            "after_wide": [p["image_url"] for p in after if not any(w in text(p) for w in R.TOO_CLOSE)],
            "after_wide_pref": [p["image_url"] for p in after if not any(w in text(p) for w in R.TOO_CLOSE) and any(w in text(p) for w in R.WIDE_PREFER)],
            "before": [p["image_url"] for p in photos if p.get("image_type") == "Before" and alone(p)],
            "scenery": [R._public(n) for n in S["scenery"]], "contacts": [R._public(n) for n in S["contacts"]]}
def fetch_usage():
    usage = {}
    def count(v):
        if isinstance(v, dict): [count(x) for x in v.values()]
        elif isinstance(v, str): usage[v] = usage.get(v, 0) + 1
    for s in S["usage"]: count(s or {})
    return usage
R.fetch_pools = fetch_pools
R.fetch_usage = fetch_usage
R.fetch_rows = lambda carousel_id=None, batch=None, all_rows=False, limit=50: [r for r in rows if not carousel_id or r["carousel_id"] == carousel_id]
R.patch_row = lambda cid, payload: rec.patch("divorce_recovery_carousel", {"carousel_id": "eq." + cid}, payload)
def upload_slide(img, cid, idx):
    p = f"/home/claude/overnight/out/dr/{cid}"; os.makedirs(p, exist_ok=True)
    f = f"{p}/slide_{idx:02d}.jpg"; img.save(f, "JPEG", quality=R.JPEG_QUALITY)
    return up.upload(f, R.BUCKET, f"{R.RENDER_PREFIX}/{cid}/slide_{idx:02d}.jpg")
R.upload_slide = upload_slide
sys.argv = ["x", "--upload"] + (["--carousel", sys.argv[1]] if len(sys.argv) > 1 else [])
R.main()
