#!/usr/bin/env python3
"""7 Days 7 Weeks 7 Months video (content type days_weeks_months_video, Character 6) renderer.

Three library clips of her back to back: N days after the divorce (before), N weeks (before,
working out), N months (after). Text sits on each clip for the whole clip:

  clip 1  the hook, two or three lines over her chest              ("9 days after he said he wanted a divorce")
  clip 2  a big label near the top ("9 weeks") and slide 2 low on the frame
  clip 3  a big label near the top ("9 months") and slide 3 low on the frame

No sound: the music is added when the video is posted (the row's music column).

  python3 render_dwm.py                      # rows in days_weeks_months_video waiting to render
  python3 render_dwm.py --batch DWM-20261228 # one batch
  python3 render_dwm.py DWM-202612282017-01  # these rows, even if already rendered
  python3 render_dwm.py --dry-run            # render to ./out/renders, no upload, no row changes

Rows come from the n8n workflow "7 Days 7 Weeks 7 Months Writer". Clips come from
character6_dwm_clips (bucket video-library). Finished files go to
kitchen-character/days-weeks-months-video/renders/<YYYY-MM-DD>/<content_id>.mp4; the row gets
video_url, render_status = rendered and rendered_at. Keys through common/env.

Look: the shared Character 6 text (common/slide_text.py: white Inter, black outline, soft
shadow), centred, no shift or tilt. Sizes and positions were measured off the first batch
(DWM-20261220), whose script was never saved to this repo; this file replaces it (2026-12-28).
"""
import argparse
import datetime as dt
import os
import re
import shutil
import subprocess
import sys

import requests
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)

from common import env  # noqa: E402
from common import slide_text as ST  # noqa: E402
from common.ffguard import run_ffmpeg_guarded  # noqa: E402

W, H, FPS = 1080, 1920, 24
TABLE = "days_weeks_months_video"
CLIPS = "character6_dwm_clips"
BUCKET = "kitchen-character"
PREFIX = "days-weeks-months-video"
CLIP_CACHE = os.path.join(HERE, "cache", "clips")

LINE = 1.24
HOOK = dict(weight="Bold", sizes=range(68, 55, -2), col=900, centre=418)        # over her chest
LABEL = dict(weight="Bold", size=96, centre=388)                                # "9 weeks"
BODY = dict(weight="SemiBold", sizes=range(64, 49, -2), col=1030, bottom=1545, max_lines=5)   # ends here, grows upward


def sb():
    url = env.require("SUPABASE_URL").rstrip("/")
    key = (env.get("SUPABASE_SERVICE_KEY") or env.get("SUPABASE_SERVICE_ROLE_KEY")
           or env.require("SUPABASE_ANON_KEY"))
    return url, {"apikey": key, "Authorization": f"Bearer {key}"}


def get(table, **params):
    url, h = sb()
    r = requests.get(f"{url}/rest/v1/{table}", headers=h, params=params, timeout=60)
    r.raise_for_status()
    return r.json()


def block(img, text, spec, max_lines=None):
    """Draw text centred on spec['centre'] (or ending at spec['bottom']), at the largest size that keeps it to max_lines."""
    d = ImageDraw.Draw(img)
    sizes = spec.get("sizes") or [spec["size"]]
    for size in sizes:
        f = ST.font(spec["weight"], size)
        lines = ST.wrap(d, text, f, spec.get("col", W - 120))
        if not max_lines or len(lines) <= max_lines:
            break
    else:
        raise ValueError(f"text needs {len(lines)} lines even at {sizes[-1]} px: {text[:60]}")
    asc, desc = f.getmetrics()
    step = round(f.size * LINE)
    height = step * (len(lines) - 1) + asc + desc
    top = spec["bottom"] - height if "bottom" in spec else spec["centre"] - height / 2
    ST.draw_lines(img, lines, f, round(top), step)
    return f.size, len(lines)


def overlays(row, base):
    """Three transparent PNGs, one per clip. Returns their paths and what was drawn."""
    info, paths = {}, []
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    info["hook"] = block(img, row["slide_1"].strip(), HOOK, max_lines=3)
    paths.append(base + "_1.png"); img.save(paths[-1])
    for n, (lab, txt) in enumerate(((row["slide_2_label"], row["slide_2"]), (row["slide_3_label"], row["slide_3"])), 2):
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        block(img, lab.strip(), LABEL)
        info[f"slide_{n}"] = block(img, txt.strip(), BODY, max_lines=BODY["max_lines"])
        paths.append(f"{base}_{n}.png"); img.save(paths[-1])
    return paths, info


def ffmpeg_bin():
    for c in (env.get("FFMPEG"), "ffmpeg"):
        if c and shutil.which(c):
            return shutil.which(c)
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def fetch_clip(clip):
    os.makedirs(CLIP_CACHE, exist_ok=True)
    local = os.path.join(CLIP_CACHE, clip["clip_key"] + ".mp4")
    if not os.path.exists(local):
        url = env.require("SUPABASE_URL").rstrip("/") + f"/storage/v1/object/public/{clip['storage_bucket']}/{clip['storage_path']}"
        with requests.get(url, stream=True, timeout=120) as r:
            r.raise_for_status()
            with open(local + ".part", "wb") as fh:
                for chunk in r.iter_content(1 << 20):
                    fh.write(chunk)
        os.replace(local + ".part", local)
    return local


def render(row, clips, dst):
    files = [fetch_clip(clips[row[k]]) for k in ("clip_days", "clip_weeks", "clip_months")]
    secs = [float(clips[row[k]]["duration_s"]) for k in ("clip_days", "clip_weeks", "clip_months")]
    pngs, info = overlays(row, dst[:-4])
    parts = []
    for i in range(3):
        parts.append(f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},"
                     f"setsar=1,fps={FPS}[b{i}];[b{i}][{i + 3}:v]overlay=0:0[v{i}]")
    parts.append("[v0][v1][v2]concat=n=3:v=1:a=0,format=yuv420p[v]")
    cmd = [ffmpeg_bin(), "-v", "error", "-y"]
    for f in files:
        cmd += ["-i", f]
    for p in pngs:
        cmd += ["-i", p]
    total = sum(secs)
    cmd += ["-filter_complex", ";".join(parts), "-map", "[v]", "-an",
            "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-profile:v", "high",
            "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart", dst]
    try:
        run_ffmpeg_guarded(cmd, dst, expected_seconds=total, verbose=False)
    finally:
        for p in pngs:
            if os.path.exists(p):
                os.remove(p)
    info["seconds"] = round(total, 2)
    return info


def probe(path):
    err = subprocess.run([ffmpeg_bin(), "-hide_banner", "-i", path], capture_output=True, text=True).stderr
    m = re.search(r"Video:.*?(\d{2,5})x(\d{2,5})", err)
    d = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err)
    if not m or not d:
        raise RuntimeError(f"could not read {path}")
    return int(m.group(1)), int(m.group(2)), int(d.group(1)) * 3600 + int(d.group(2)) * 60 + float(d.group(3))


def service():
    url = env.require("SUPABASE_URL").rstrip("/")
    key = (env.get("SUPABASE_SERVICE_KEY") or env.get("CAROUSEL_SUPABASE_SECRET_KEY")
           or env.get("SUPABASE_SERVICE_ROLE_KEY"))
    if not key:
        raise SystemExit("A service key is needed to upload and update rows (SUPABASE_SERVICE_KEY). "
                         "Use --dry-run to render without one.")
    return url, {"apikey": key, "Authorization": f"Bearer {key}"}


def upload(path, local):
    url, h = service()
    with open(local, "rb") as fh:
        r = requests.post(f"{url}/storage/v1/object/{BUCKET}/{path}", data=fh,
                          headers={**h, "Content-Type": "video/mp4", "x-upsert": "true"}, timeout=600)
    r.raise_for_status()
    return f"{url}/storage/v1/object/public/{BUCKET}/{path}"


def patch(row_id, body):
    url, h = service()
    r = requests.patch(f"{url}/rest/v1/{TABLE}", params={"id": f"eq.{row_id}"},
                       headers={**h, "Content-Type": "application/json", "Prefer": "return=minimal"},
                       json=body, timeout=60)
    r.raise_for_status()


def run_rows(a):
    params = dict(select="id,content_id,batch,slide_1,slide_2_label,slide_2,slide_3_label,slide_3,"
                         "clip_days,clip_weeks,clip_months,render_status", order="content_id")
    if a.ids:
        params["content_id"] = "in.(" + ",".join(f'"{i}"' for i in a.ids) + ")"
    else:
        if a.batch:
            params["batch"] = f"eq.{a.batch}"
        if not a.rerender:
            params["or"] = "(render_status.is.null,render_status.in.(pending,failed))"
    rows = get(TABLE, **params)[:a.limit]
    if not rows:
        print("nothing to render")
        return 0
    clips = {c["clip_key"]: c for c in get(CLIPS, select="clip_key,slot,storage_bucket,storage_path,duration_s")}
    day = dt.date.today().isoformat()
    out = os.path.join(HERE, "out", "renders")
    os.makedirs(out, exist_ok=True)
    failed = 0
    for row in rows:
        cid = row["content_id"]
        try:
            for k in ("clip_days", "clip_weeks", "clip_months"):
                if row[k] not in clips:
                    raise RuntimeError(f"{k} {row[k]} is not in {CLIPS}")
            dst = os.path.join(out, f"{cid}.mp4")
            info = render(row, clips, dst)
            w, h, secs = probe(dst)
            if (w, h) != (W, H) or abs(secs - info["seconds"]) > 0.4:
                raise RuntimeError(f"output is {w}x{h}, {secs:.2f}s; expected {W}x{H}, {info['seconds']}s")
            note = (f"{cid}: hook {info['hook'][1]} lines at {info['hook'][0]} px, slide 2 {info['slide_2'][1]} lines at "
                    f"{info['slide_2'][0]} px, slide 3 {info['slide_3'][1]} lines at {info['slide_3'][0]} px, {secs:.1f}s")
            if a.dry_run:
                print("rendered", note, "->", os.path.relpath(dst))
                continue
            vurl = upload(f"{PREFIX}/renders/{day}/{cid}.mp4", dst)
            patch(row["id"], dict(video_url=vurl, render_status="rendered", render_error=None,
                                  rendered_at=dt.datetime.now(dt.timezone.utc).isoformat()))
            print("rendered + uploaded", note)
        except Exception as e:
            failed += 1
            print(f"FAILED {cid}: {e}", file=sys.stderr)
            if not a.dry_run:
                try:
                    patch(row["id"], {"render_status": "failed", "render_error": str(e)[:500]})
                except Exception as e2:
                    print(f"  could not mark {cid} failed: {e2}", file=sys.stderr)
    print(f"done: {len(rows) - failed} rendered, {failed} failed")
    return 1 if failed else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("ids", nargs="*", help="content ids to render, even if already rendered")
    ap.add_argument("--batch")
    ap.add_argument("--rerender", action="store_true")
    ap.add_argument("--limit", type=int, default=100)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--env-file")
    a = ap.parse_args()
    if a.env_file:
        env.load(a.env_file)
    sys.exit(run_rows(a))


if __name__ == "__main__":
    main()
