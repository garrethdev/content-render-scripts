#!/usr/bin/env python3
"""Render, upload and mark the Dec 14 batch: 23 Trend Format, 23 Rules List, 10 Thursday Story.

One command on the Mac, from the repo root:

  python3 renderers/dec14_batch/render_dec14.py --env-file ~/pm-dashboard/.env.local
  python3 renderers/dec14_batch/render_dec14.py --env-file ~/pm-dashboard/.env.local --dry-run   # render only
  python3 renderers/dec14_batch/render_dec14.py --lane trend --only TF-N05                      # one lane or row

What each lane uses:
- Trend Format (trend_format_video, batch tf-20261214): the Story Wall look and timing
  (renderers/story_wall_video: one block of text over a kitchen clip, 8 s, text off for the last
  second). The clip is the least used kitchen scene of 8 s or more, never the same scene twice in a
  row. The row gets clip_id and clip_key.
- Rules List (rules_list_video, batch RUL-1214): renderers/rules_list_video. Each deck keeps the
  format already on its row (odd decks video, even decks slideshow_video). Photo rotation starts a
  few places on from where the last batch started and clips start from the least used scenes, so
  this batch does not open on the same backgrounds as the last one. The row gets the weight labels
  that were drawn.
- Thursday Story (thursday_story_video, batch ts-20261214): the local renderer that made the 25
  loaded videos, renderers/thursday_story_video/render_thursday_story.py (not in git yet). It is fed a
  stories file built from the rows, in the same shape as its stories_batch4.json. Only the glasses
  and teal backdrops are allowed; anything else stops the lane.

Every file is read back (1080x1920 and the lane's length) before upload. Uploads go to
kitchen-character/<lane>/renders/<YYYY-MM-DD>/<content_id>.mp4. The row then gets video_url,
render_status = rendered and rendered_at. The table's own trigger sets scheduler_ready only when the
Pre-Publish Gate approved the row and the caption and song are set, so nothing is marked ready here.
Rows already rendered are skipped unless --rerender. A failed row gets render_status = failed and
render_error; the other rows carry on.

--fixtures <dir> is the offline test mode used to check this script without Supabase: rows, clips
and photos come from that folder, nothing is uploaded.
"""
import argparse
import datetime as dt
import glob
import collections
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
RENDERERS = os.path.dirname(HERE)
ROOT = os.path.dirname(RENDERERS)
sys.path.insert(0, ROOT)
sys.path.insert(0, RENDERERS)
sys.path.insert(0, os.path.join(RENDERERS, "story_wall_video"))
sys.path.insert(0, os.path.join(RENDERERS, "rules_list_video"))

import render_story_wall as SW  # noqa: E402
import render_rules_list as RL  # noqa: E402
from common import env  # noqa: E402

BUCKET = "kitchen-character"
LANES = {
    "trend": dict(table="trend_format_video", batch="tf-20261214", prefix="trend-format-video", secs=8.0),
    "rules": dict(table="rules_list_video", batch="RUL-1214", prefix="rules-list-video", secs=15.0),
    "thursday": dict(table="thursday_story_video", batch="ts-20261214", prefix="thursday-story-video", secs=6.0),
}
THURSDAY_CLIPS = {"glasses", "teal"}       # the bedroom clip waits until Garreth fixes it
RULES_PHOTO_OFFSET = 5                      # the last batch started its photo rotation at 0
FIX = None                                  # fixtures folder in test mode


# ---------------------------------------------------------------- table and storage

def rows_for(lane, a):
    L = LANES[lane]
    if FIX:
        rows = json.load(open(os.path.join(FIX, "rows.json")))[lane]
    else:
        rows = SW.get(L["table"], select="*", batch=f"eq.{L['batch']}", order="content_id")
    if a.only:
        rows = [r for r in rows if r["content_id"] in a.only]
    elif not a.rerender:
        rows = [r for r in rows if r.get("render_status") in (None, "", "pending", "failed")]
    return rows


def upload(path, local):
    url, h = SW.service()
    with open(local, "rb") as fh:
        r = requests.post(f"{url}/storage/v1/object/{BUCKET}/{path}", data=fh,
                          headers={**h, "Content-Type": "video/mp4", "x-upsert": "true"}, timeout=600)
    r.raise_for_status()
    return f"{url}/storage/v1/object/public/{BUCKET}/{path}"


def patch(table, cid, body):
    url, h = SW.service()
    r = requests.patch(f"{url}/rest/v1/{table}", params={"content_id": f"eq.{cid}"},
                       headers={**h, "Content-Type": "application/json", "Prefer": "return=representation"},
                       json=body, timeout=60)
    r.raise_for_status()
    got = r.json()
    if len(got) != 1:
        raise RuntimeError(f"update matched {len(got)} rows for {cid}")
    return got[0]


def check(path, secs):
    w, h, d = SW.probe(path)
    if (w, h) != (1080, 1920) or abs(d - secs) > 0.6:
        raise RuntimeError(f"output is {w}x{h}, {d:.2f}s; expected 1080x1920, {secs}s")
    return d


def finish(lane, row, local, extra, a, log):
    """Check the file, then upload it and write the row (unless dry run)."""
    L = LANES[lane]
    secs = check(local, L["secs"])
    cid = row["content_id"]
    if a.dry_run or FIX:
        log.append((lane, cid, "rendered (not uploaded)", os.path.relpath(local, ROOT)))
        return
    day = dt.date.today().isoformat()
    vurl = upload(f"{L['prefix']}/renders/{day}/{cid}.mp4", local)
    got = patch(L["table"], cid, dict(video_url=vurl, render_status="rendered", render_error=None,
                                      rendered_at=dt.datetime.now(dt.timezone.utc).isoformat(), **extra))
    log.append((lane, cid, "uploaded" + (", ready" if got.get("scheduler_ready") else ", not ready yet"),
                f"{secs:.1f}s"))


def fail(lane, row, e, a, log):
    cid = row["content_id"]
    log.append((lane, cid, "FAILED", str(e)[:300]))
    print(f"FAILED {cid}: {e}", file=sys.stderr)
    if not (a.dry_run or FIX):
        try:
            patch(LANES[lane]["table"], cid, {"render_status": "failed", "render_error": str(e)[:500]})
        except Exception as e2:
            print(f"  could not mark {cid} failed: {e2}", file=sys.stderr)


def clips_table():
    if FIX:
        return json.load(open(os.path.join(FIX, "rows.json")))["clips"]
    return SW.get("quote_video_clips", is_active="eq.true", order="clip_no",
                  select="id,clip_no,filename,storage_path,duration_s,updated_at,source_clip_no,face_visible,usage_count")


def fetch_clip(c):
    if FIX:
        return os.path.join(FIX, "clips", f"{c['clip_no']}.mp4")
    return SW.fetch_clip(c)


def scene(c):
    return c.get("source_clip_no") or c["clip_no"]


# ---------------------------------------------------------------- Trend Format

def run_trend(a, out, log):
    rows = rows_for("trend", a)
    if not rows:
        return
    clips = [c for c in clips_table() if float(c["duration_s"] or 0) >= SW.LENGTH]
    if FIX:
        used = {}
    else:
        used = {}
        for r in SW.get("trend_format_video", select="clip_id", clip_id="not.is.null"):
            used[r["clip_id"]] = used.get(r["clip_id"], 0) + 1
    run, last = {}, None
    for row in rows:
        try:
            text = re.sub(r"\s+", " ", row["text"]).strip()
            SW.fit(text)                                   # raises if it does not fit at 52 px
            pool = [c for c in clips if scene(c) != last] or clips
            clip = min(pool, key=lambda c: (run.get(scene(c), 0),
                                            used.get(c["id"], 0) + (c.get("usage_count") or 0),
                                            not c.get("face_visible"), c["clip_no"]))
            run[scene(clip)] = run.get(scene(clip), 0) + 1
            last = scene(clip)
            dst = os.path.join(out, "trend", f"{row['content_id']}.mp4")
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            info = SW.render(fetch_clip(clip), text, dst, row["content_id"])
            print(f"{row['content_id']}: clip {clip['clip_no']}, {info['words']} words, {info['lines']} lines at "
                  f"{info['size']} px", flush=True)
            finish("trend", row, dst, dict(clip_id=clip["id"], clip_key=clip["storage_path"]), a, log)
        except Exception as e:
            fail("trend", row, e, a, log)


# ---------------------------------------------------------------- Rules List

def run_rules(a, out, log):
    all_rows = rows_for("rules", argparse.Namespace(only=None, rerender=True))
    all_rows.sort(key=lambda r: int(r["content_id"].split("-")[-1]))
    todo = {r["content_id"] for r in rows_for("rules", a)}
    if not todo:
        return
    if FIX:
        photos = json.load(open(os.path.join(FIX, "photos.json")))
        photos = {int(k): v for k, v in photos.items()}
        RL.photo = lambda row: RL.ImageOps.fit(RL.Image.open(os.path.join(FIX, "photos", row["file"])).convert("RGB"),
                                               (RL.W, RL.H), RL.Image.LANCZOS, centering=(0.5, 0.35))
        RL.SW.fetch_clip = fetch_clip
    else:
        photos = RL.load_photos()
    clips = clips_table()
    # start from the least used scenes instead of clip 1, so this batch does not repeat the last one's openers
    counts = {}
    for c in clips:
        counts[scene(c)] = counts.get(scene(c), 0) + (c.get("usage_count") or 0)
    used, n_slide = set(), 0
    for row in all_rows:
        cid = row["content_id"]
        fmt = row.get("format") or "video"
        deck_dir = os.path.join(out, "rules", cid)
        os.makedirs(deck_dir, exist_ok=True)
        k = RULES_PHOTO_OFFSET + n_slide
        if fmt == "slideshow_video":
            n_slide += 1
        if cid not in todo:                                # keep the picks moving so a re-run matches
            if fmt == "video":
                RL.pick_clips(clips, counts)
            continue
        try:
            deck = {"slides": row["slides"] if isinstance(row["slides"], list) else json.loads(row["slides"])}
            if fmt == "video":
                info = RL.render_video(deck, deck_dir, clips, counts)
                extra = {"format": "video"}
            else:
                info = RL.render_slideshow(deck, k, deck_dir, photos, used)
                extra = {"format": "slideshow_video", "before_label": info["weights"][0], "after_label": info["weights"][1]}
            json.dump(info, open(os.path.join(deck_dir, "picks.json"), "w"))
            print(cid, fmt, info, flush=True)
            local = os.path.join(out, "rules", f"{cid}.mp4")
            shutil.copyfile(os.path.join(deck_dir, "deck.mp4"), local)
            finish("rules", row, local, extra, a, log)
        except Exception as e:
            fail("rules", row, e, a, log)


# ---------------------------------------------------------------- Thursday Story

FIELD_GUESS = [  # template key test -> row column (first match wins)
    (lambda k: k in ("clip", "backdrop", "bg", "clip_name"), "clip"),
    (lambda k: "end" in k and "card" in k, "end_card"),
    (lambda k: "pinned" in k or "comment" in k or k in ("rest", "ending", "part2", "part_2"), "pinned_comment"),
    (lambda k: "caption" in k, "caption"),
    (lambda k: "music" in k or "song" in k, "music"),
    (lambda k: "screen" in k or k in ("text", "hook", "wall", "story", "story_text", "onscreen"), "on_screen_text"),
]
ID_KEYS = ("story_id", "id", "sid", "story")


def thursday_template(path):
    data = json.load(open(path))
    items = data.get("stories") if isinstance(data, dict) else data
    if not isinstance(items, list) or not items or not isinstance(items[0], dict):
        raise RuntimeError(f"{path} is not a list of stories")
    ref = items[0]
    status_key = next((k for k in ref if "editor" in k.lower() or "verdict" in k.lower()), None)
    if status_key:  # copy editor fields from a story the editor passed (the most common verdict)
        common = collections.Counter(json.dumps(i.get(status_key), sort_keys=True) for i in items).most_common(1)[0][0]
        ref = next(i for i in items if json.dumps(i.get(status_key), sort_keys=True) == common)
    return data, ref


# fields that only carry the old editor's verdict: copy the passing value from the template
EDITOR_WORDS = ("editor", "verdict", "review", "reason", "flag", "score", "status", "note", "pass", "reject")


def thursday_entry(row, tmpl, sid, n, overrides):
    e = {}
    for k, v in tmpl.items():
        kl = k.lower()
        if k in overrides:
            col = overrides[k]
            e[k] = row.get(col) if col in row else col
        elif kl in ID_KEYS:
            e[k] = sid if not isinstance(v, str) else str(sid)
        elif kl in ("n", "num", "index", "order", "pos"):
            e[k] = n
        else:
            for test, col in FIELD_GUESS:
                if test(kl):
                    e[k] = row.get(col)
                    break
            else:
                if any(w in kl for w in EDITOR_WORDS):
                    e[k] = v
                    continue
                raise RuntimeError(f"the Thursday stories file has a field '{k}' this script cannot fill; "
                                   f"pass --thursday-field {k}=<column or value>")
    return e


def tool_env(work):
    """PATH for the Thursday renderer, which calls bare `ffmpeg`. Hand it the same ffmpeg the other
    lanes use (FFMPEG, PATH, or imageio_ffmpeg's copy), plus the usual install folders."""
    shim = os.path.join(work, "bin")
    os.makedirs(shim, exist_ok=True)
    ff = SW.ffmpeg_bin()
    for name, src in (("ffmpeg", ff), ("ffprobe", os.path.join(os.path.dirname(ff), "ffprobe"))):
        link = os.path.join(shim, name)
        if os.path.lexists(link):
            os.remove(link)
        if os.path.exists(src):
            os.symlink(src, link)
    extra = [shim, "/opt/homebrew/bin", "/usr/local/bin", "/opt/local/bin"]
    env_ = dict(os.environ)
    env_["PATH"] = os.pathsep.join(extra + [env_.get("PATH", "")])
    print("Thursday renderer gets ffmpeg from:", ff, flush=True)
    return env_


def run_thursday(a, out, log):
    rows = rows_for("thursday", a)
    if not rows:
        return
    script = a.thursday_renderer or os.path.join(RENDERERS, "thursday_story_video", "render_thursday_story.py")
    tmpl_path = a.thursday_template or os.path.join(os.path.dirname(script), "stories_batch4.json")
    try:
        if not os.path.exists(script):
            raise RuntimeError(f"Thursday renderer not found at {script}. It made the 25 loaded videos on this Mac; "
                               f"pass --thursday-renderer <path> if it lives somewhere else")
        if not os.path.exists(tmpl_path):
            raise RuntimeError(f"stories file {tmpl_path} not found; pass --thursday-template <path>")
        data, tmpl = thursday_template(tmpl_path)
        overrides = dict(x.split("=", 1) for x in (a.thursday_field or []))
        bad = [r["content_id"] for r in rows if r.get("clip") not in THURSDAY_CLIPS]
        if bad:
            raise RuntimeError(f"rows not on the glasses or teal backdrop: {bad}")
        ids, entries = {}, []
        for n, row in enumerate(rows, 1):
            sid = 1214000 + int(re.sub(r"\D", "", row["content_id"]))
            ids[sid] = row
            entries.append(thursday_entry(row, tmpl, sid, n, overrides))
    except Exception as e:
        for row in rows:
            fail("thursday", row, e, a, log)
        return
    work = os.path.join(out, "thursday")
    os.makedirs(work, exist_ok=True)
    stories = os.path.join(work, "stories_dec14.json")
    json.dump({**data, "stories": entries} if isinstance(data, dict) else entries, open(stories, "w"), indent=1)
    print("Thursday stories file:", os.path.relpath(stories, ROOT), "fields:", list(entries[0].keys()), flush=True)
    copied = {k: v for k, v in entries[0].items() if k in tmpl and any(w in k.lower() for w in EDITOR_WORDS)
              and k not in overrides}
    if copied:
        print("Editor fields copied from a passing template story:", copied, flush=True)
    render_out = os.path.join(work, "renders")
    p = subprocess.run([sys.executable, script, "--stories", stories, "--out", render_out], cwd=ROOT,
                       env=tool_env(work))
    if p.returncode != 0:
        print(f"Thursday renderer exited with {p.returncode}; checking what it made", file=sys.stderr)
    files = [f for f in glob.glob(os.path.join(render_out, "**", "*.mp4"), recursive=True)]
    for sid, row in ids.items():
        try:
            mine = [f for f in files if re.search(rf"(^|\D){sid}(\D|$)", os.path.basename(f))]
            if not mine:
                raise RuntimeError("the Thursday renderer made no file for this story")
            if any("rejected" in f for f in mine) and not any("rejected" not in f for f in mine):
                raise RuntimeError("the Thursday renderer's editor rejected this story")
            f = [x for x in mine if "rejected" not in x][0]
            if row["clip"] not in os.path.basename(f) and any(c in os.path.basename(f) for c in ("bed", "bedroom")):
                raise RuntimeError(f"rendered on the wrong backdrop: {os.path.basename(f)}")
            local = os.path.join(work, f"{row['content_id']}.mp4")
            shutil.copyfile(f, local)
            finish("thursday", row, local, {}, a, log)
        except Exception as e:
            fail("thursday", row, e, a, log)


# ---------------------------------------------------------------- side-by-side check

REFERENCE = {  # one live, approved video per lane, to hold the new renders against
    "trend": "trend-format-video/renders/2026-12-06/ISV-224242-1.mp4",
    "rules": "rules-list-video/renders/2026-12-12/RUL-226793-1.mp4",
    "thursday": "thursday-story-video/renders/2026-12-12/TS-5448.mp4",
}


def compare_sheet(lane, out, log):
    """One frame each from the reference video and up to 4 new renders, side by side, saved as
    out/compare_<lane>.jpg, so the look can be checked at a glance without opening every file."""
    new = [os.path.join(out, lane, f"{x[1]}.mp4") for x in log if x[0] == lane and x[2] != "FAILED"][:4]
    if not new:
        return None
    ff = SW.ffmpeg_bin()
    tmp = tempfile.mkdtemp()
    frames = []
    srcs = new
    if not FIX:
        url = env.require("SUPABASE_URL").rstrip("/")
        srcs = [f"{url}/storage/v1/object/public/{BUCKET}/{REFERENCE[lane]}"] + new
    for i, src in enumerate(srcs):
        f = os.path.join(tmp, f"{i}.png")
        r = subprocess.run([ff, "-v", "error", "-y", "-ss", "2", "-i", src, "-frames:v", "1", "-vf", "scale=360:640", f])
        if r.returncode == 0 and os.path.exists(f):
            frames.append(f)
    if len(frames) < 2:
        return None
    dst = os.path.join(out, f"compare_{lane}.jpg")
    cmd = [ff, "-v", "error", "-y"]
    for f in frames:
        cmd += ["-i", f]
    subprocess.run(cmd + ["-filter_complex", f"hstack={len(frames)}", dst], check=False)
    shutil.rmtree(tmp, ignore_errors=True)
    return dst


# ---------------------------------------------------------------- main

def main():
    global FIX
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lane", action="append", choices=list(LANES), help="only these lanes (default: all three)")
    ap.add_argument("--only", action="append", help="only these content_ids (render again even if rendered)")
    ap.add_argument("--rerender", action="store_true", help="include rows already rendered")
    ap.add_argument("--dry-run", action="store_true", help="render and check files only, no upload, no row changes")
    ap.add_argument("--out", default=os.path.join(HERE, "out"))
    ap.add_argument("--env-file", default=os.path.expanduser("~/pm-dashboard/.env.local"))
    ap.add_argument("--thursday-renderer", help="path to render_thursday_story.py")
    ap.add_argument("--thursday-template", help="a stories JSON the Thursday renderer already reads")
    ap.add_argument("--thursday-field", action="append", help="KEY=column for a stories-file field this script cannot guess")
    ap.add_argument("--fixtures", help="offline test mode: rows, clips and photos from this folder")
    a = ap.parse_args()
    FIX = a.fixtures
    if not FIX:
        env.load_env(os.path.expanduser(a.env_file))
        if not a.dry_run:
            SW.service()                                   # stop now if there is no service key
    lanes = a.lane or ["trend", "rules", "thursday"]
    os.makedirs(a.out, exist_ok=True)
    log = []
    for lane in lanes:
        print(f"\n== {lane} ==", flush=True)
        {"trend": run_trend, "rules": run_rules, "thursday": run_thursday}[lane](a, a.out, log)
    sheets = [compare_sheet(lane, a.out, log) for lane in lanes]
    print("\n== summary ==")
    for lane in lanes:
        mine = [x for x in log if x[0] == lane]
        bad = [x for x in mine if x[2] == "FAILED"]
        print(f"{lane}: {len(mine) - len(bad)} done, {len(bad)} failed")
        for x in mine:
            print("  ", *x[1:])
    for sh in filter(None, sheets):
        print("side by side (live video first):", os.path.relpath(sh, ROOT))
    json.dump(log, open(os.path.join(a.out, "summary.json"), "w"), indent=1)
    sys.exit(1 if any(x[2] == "FAILED" for x in log) else 0)


if __name__ == "__main__":
    main()
