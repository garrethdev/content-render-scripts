import json, sys, argparse
sys.path.insert(0, "/home/claude/crs-main/renderers/story_wall_video"); sys.path.insert(0, "/home/claude/crs-main")
import render_story_wall as R
import shim, up
ROWS = json.load(open("/home/claude/overnight/sw_rows.json"))
CLIPS = json.load(open("/home/claude/overnight/sw_snap.json"))["clips"]
rec = shim.Recorder("sw")
done = {x["match"]["id"][3:] for x in rec.items if x["body"].get("render_status") == "rendered"}
def get(table, **p):
    if table == "story_wall_posts":
        rows = [r for r in ROWS if r["id"] not in done]
        if "content_id" in p:
            ids = [x.strip('"') for x in p["content_id"][4:-1].split(",")]; rows = [r for r in rows if r["content_id"] in ids]
        return rows
    if table == "quote_video_clips": return CLIPS
    raise KeyError(table)
R.get = get
R.patch = lambda row_id, body: rec.patch("story_wall_posts", {"id": "eq." + row_id}, body)
R.upload = lambda path, local: up.upload(local, R.BUCKET, path)
a = argparse.Namespace(ids=sys.argv[1:], batch=None, rerender=False, limit=int(__import__("os").environ.get("LIMIT", "100")), dry_run=False)
sys.exit(R.run_rows(a))
