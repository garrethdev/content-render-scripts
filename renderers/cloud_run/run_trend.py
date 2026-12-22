import json, os, sys, argparse
sys.path.insert(0, "/home/claude/crs-main/renderers/dec14_batch")
import render_dec14 as D
import shim, up
S = json.load(open("/home/claude/overnight/trend_snap.json"))
rec = shim.Recorder("trend")
def get(table, **p):
    if table == "trend_format_video" and p.get("clip_id") == "not.is.null": return S["used"] or []
    if table == "trend_format_video": return S["rows"]
    if table == "quote_video_clips": return S["clips"]
    raise KeyError(table)
D.SW.get = get
D.LANES["trend"]["batch"] = "isv-229045"
D.upload = lambda path, local: up.upload(local, D.BUCKET, path)
def patch(table, cid, body):
    rec.patch(table, {"content_id": "eq." + cid}, body); return {}
D.patch = patch
only = sys.argv[1:] or None
a = argparse.Namespace(only=only, rerender=False, dry_run=False)
out = "/home/claude/overnight/out"; log = []
D.run_trend(a, out, log)
for l in log: print(*l)
