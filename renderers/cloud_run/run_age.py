import json, os, sys, argparse
sys.path.insert(0, "/home/claude/crs-main/renderers/age_statement_video"); sys.path.insert(0, "/home/claude/crs-main")
import render_age_statement as R
import shim, up
S = json.load(open("/home/claude/overnight/age_snap.json"))
rec = shim.Recorder("age")
def get(table, **p):
    if table == R.TABLE and p.get("music") == "not.is.null": return S["music"]
    if table == R.TABLE:
        rows = S["rows"]
        if "content_id" in p:
            ids = [x.strip('"') for x in p["content_id"][4:-1].split(",")]; rows = [r for r in rows if r["content_id"] in ids]
        return rows
    if table == R.CLIPS: return S["clips"]
    if table == "music_library": return S["songs"]
    raise KeyError(table)
R.BP["font"] = "/home/claude/overnight/fonts/Arial Rounded Bold.ttf"
R.BP["list"]["size_floor"] = 34  # 2026-12-22: humanized habits run longer; 11 decks need 34 or 36 px
R.get = get
R.patch = rec.patch
R.upload = lambda path, local: up.upload(local, R.BUCKET, path)
ap = argparse.Namespace(ids=sys.argv[1:], batch=None, rerender=False, limit=100, dry_run=False)
sys.exit(R.run_rows(ap))
