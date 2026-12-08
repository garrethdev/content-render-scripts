#!/usr/bin/env python3
"""Rules List renderer (Character 6). Content type rules_list_video.

A deck is a hook, three numbered things and a close: five slides, 3 seconds each, 15 seconds.
The renderer splits a batch in half in order. Odd decks become text over her kitchen clips
(format "video"), even decks become photo slides played as a video (format "slideshow_video").
Text is black TikTok Sans Bold in white rounded boxes and is never changed here.

  python3 render_rules_list.py --batch RUL-224857 --env-file ~/pm-dashboard/.env.local
  python3 render_rules_list.py --batch RUL-224857 --only RUL-224857-3 --force
  python3 render_rules_list.py --batch RUL-224857 --dry-run     # local files only

It writes <out>/<batch>/<content_id>/deck.mp4 and <out>/<batch>/manifest.json, then uploads each
video to kitchen-character/rules-list-video/renders/<YYYY-MM-DD>/<content_id>.mp4 and sets
video_url, format, render_status = rendered, rendered_at and clip_key on the row. A deck is
uploaded when it was rendered in this run or when its row has no video yet. The upload needs a
service key (SUPABASE_SERVICE_KEY). It does not touch posting or scheduler fields.

Pictures come only from rich-life-images/character-6/. The photo list is read fresh from
carousel_images on every run and each file is checked in storage, so a photo deleted on the
cleanup page is never used again.
"""
import argparse
import datetime
import json
import os
import subprocess
import sys

import requests
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "story_wall_video"))
import render_story_wall as SW  # noqa: E402  (table reads, clip cache, ffmpeg)
from common import env  # noqa: E402

W, H, SECS = 1080, 1920, 3.0
TOP, BOTTOM = 230, H - 430          # Carousel Render Blueprint: nothing above 230 px, text ends 430 px above the bottom
VIDEO_TEXT_TOP = 800                # her face sits above 770 px in every kitchen clip, so video text stays below it
FONT = os.environ.get("RULES_LIST_FONT", os.path.expanduser("~/Library/Fonts/TikTokSans[opsz,slnt,wdth,wght].ttf"))
FOLDER = "/rich-life-images/character-6/"
CACHE = os.path.join(HERE, "cache")
PREFIX = "rules-list-video"          # in the kitchen-character bucket, next to story-wall-video

# Photo picks are carousel_images ids, chosen by eye on 2026-12-08 from the fresh list.
# Each one shows her alone with her face in the top 45% of the 9:16 crop, so text at the bottom clears it.
HER_IDS = [135, 139, 132, 143, 199, 141, 133, 146, 170, 142]          # slide 1
BEFORE_IDS = [312, 313, 306, 307, 339, 340, 341, 402, 404, 405, 415, 416, 417, 441, 444, 447, 449, 466, 470, 473]
AFTER_IDS = [147, 148, 226, 159, 224, 153, 277, 261, 257, 241]             # no photo is in both lists
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def weights(k):
    # she starts near 200 and loses 30 to 60 over 3 to 6 months; the label comes from the deck's place so it never changes
    start = 192 + (k * 7) % 14
    gap = 3 + (k * 5) % 4
    loss = min(58, gap * 9 + 4 + (k * 3) % 6)
    m0 = (k * 5) % 6
    return f"{MONTHS[m0]} 2026 {start}lb", f"{MONTHS[m0 + gap]} 2026 {start - loss}lb"


def font(size):
    f = ImageFont.truetype(FONT, size)
    vals = []
    for a in f.get_variation_axes():
        nm = a["name"].decode() if isinstance(a["name"], bytes) else a["name"]
        vals.append(700 if "eight" in nm or nm == "wght" else a["default"])
    f.set_variation_by_axes(vals)
    return f


def wrap(d, text, f, maxw=820):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur]


def box(img, text, f, y):
    d = ImageDraw.Draw(img)
    lines = wrap(d, text, f)
    asc, desc = f.getmetrics()
    lh = int((asc + desc) * 1.08)
    padx, pady = 26, 10
    for i, l in enumerate(lines):
        w = d.textlength(l, font=f)
        x0 = (W - w) / 2 - padx
        yy = y + i * lh
        d.rounded_rectangle([x0, yy - pady, x0 + w + 2 * padx, yy + lh + pady - 6], radius=22, fill="white")
    for i, l in enumerate(lines):
        w = d.textlength(l, font=f)
        d.text(((W - w) / 2, y + i * lh), l, font=f, fill="black")
    return y + len(lines) * lh + pady


def height(text, f):
    d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    asc, desc = f.getmetrics()
    return len(wrap(d, text, f)) * int((asc + desc) * 1.08) + 10


def fit_text(slide, room):
    """The largest size (58 px hook, 46 px others, never below 34) whose boxes fit in `room` px."""
    size = 58 if slide["n"] == 1 else 46
    parts = [t for t in (slide.get("box1"), slide.get("box2")) if t]
    while True:
        f = font(size)
        total = sum(height(t, f) for t in parts) + 44 * (len(parts) - 1)
        if total <= room or size <= 34:
            return parts, f, total
        size -= 3


def label(img, text):
    # Blueprint weight label: bold 42 px, white with a drop shadow, 56 px from the left and 230 px from the top
    f = font(42)
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((58, 233), text, font=f, fill=(0, 0, 0, 150))
    img.paste(sh, (0, 0), sh)
    ImageDraw.Draw(img).text((56, 230), text, font=f, fill="white")


# ---------- photos ----------

def load_photos():
    rows = SW.get("carousel_images", select="id,image_url,stage,her_in_photo,has_subject,content",
                  filename="like.character-6-*", order="id", limit="1000")
    return {r["id"]: r for r in rows if FOLDER in (r.get("image_url") or "")}


def photo(row):
    """The photo fitted to 1080x1920, or None when the file is gone from storage."""
    url = row["image_url"]
    assert FOLDER in url, url
    if requests.head(url, timeout=30).status_code != 200:
        return None
    os.makedirs(CACHE, exist_ok=True)
    p = os.path.join(CACHE, os.path.basename(url))
    if not os.path.exists(p):
        open(p, "wb").write(requests.get(url, timeout=120).content)
    return ImageOps.fit(Image.open(p).convert("RGB"), (W, H), Image.LANCZOS, centering=(0.5, 0.35))


def pick(ids, k, photos, used):
    """First photo from the rotation, starting at k, that still exists and is not used in this batch yet
    when another is free."""
    order = [ids[(k + j) % len(ids)] for j in range(len(ids))]
    for allow_used in (False, True):
        for i in order:
            if i not in photos or (i in used and not allow_used):
                continue
            img = photo(photos[i])
            if img is None:
                continue
            used.add(i)
            return i, img
    raise RuntimeError("no usable photo left in the rotation")


def render_slideshow(deck, k, out, photos, used):
    n = len(deck["slides"])
    wts = deck.get("weights") or weights(k)
    middles = [i for i, r in photos.items() if not r["her_in_photo"] and not r["has_subject"]]
    picks, files = {}, []
    for s in deck["slides"]:
        j = s["n"]
        with_her = j in (1, n - 1, n)
        parts, f, total = fit_text(s, (BOTTOM - TOP) * 0.55)
        y = BOTTOM - total if with_her else int((TOP + BOTTOM) / 2 - total / 2)
        if j == 1:
            pid, img = pick(HER_IDS, k, photos, used)
        elif j == n - 1:
            pid, img = pick(BEFORE_IDS, k, photos, used)
        elif j == n:
            pid, img = pick(AFTER_IDS, k, photos, used)
        else:
            pid, img = pick(middles, k * 3 + j, photos, used)
        for t in parts:
            y = box(img, t, f, y) + 44
        if j == n - 1:
            label(img, wts[0])
        if j == n:
            label(img, wts[1])
        p = os.path.abspath(f"{out}/slide_{j:02d}.jpg")
        img.save(p, quality=92)
        files.append(p)
        picks[j] = pid
    lines = []
    for p in files:
        lines += [f"file '{p}'", f"duration {SECS}"]
    open(f"{out}/list.txt", "w").write("\n".join(lines))
    subprocess.run([SW.ffmpeg_bin(), "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{out}/list.txt",
                    "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "18", "-movflags", "+faststart",
                    f"{out}/deck.mp4"], check=True)
    return {"photos": picks, "weights": wts}


# ---------- kitchen clips ----------

def scene(c):
    return c.get("source_clip_no") or c["clip_no"]     # a blue-shirt clip is the same scene as its white original


def pick_clips(clips, counts):
    """Two different scenes for one video: a clip of 10 seconds or more under slides 1 to 3 (9 s) and a clip
    of 6 seconds or more under slides 4 and 5 (6 s). The change falls on a slide change, so no clip restarts.
    The least used scene in this batch goes first; when a scene comes round again its other shirt is used."""
    def best(pool, skip):
        pool = [c for c in pool if scene(c) != skip]
        return min(pool, key=lambda c: (counts.get(scene(c), 0), counts.get(c["clip_no"], 0), c["clip_no"]))
    a = best([c for c in clips if (c["duration_s"] or 0) >= 10], None)
    for c in (a,):
        counts[scene(c)] = counts.get(scene(c), 0) + 1
        counts[c["clip_no"]] = counts.get(c["clip_no"], 0) + 1
    b = best([c for c in clips if (c["duration_s"] or 0) >= 6.2], scene(a))
    counts[scene(b)] = counts.get(scene(b), 0) + 1
    counts[b["clip_no"]] = counts.get(b["clip_no"], 0) + 1
    return a, b


def render_video(deck, out, clips, counts):
    pngs = []
    for s in deck["slides"]:
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        parts, f, total = fit_text(s, BOTTOM - VIDEO_TEXT_TOP)
        y = int((VIDEO_TEXT_TOP + BOTTOM) / 2 - total / 2)
        for t in parts:
            y = box(img, t, f, y) + 44
        p = f"{out}/text_{s['n']:02d}.png"
        img.save(p)
        pngs.append(p)
    a, b = pick_clips(clips, counts)
    n = len(pngs)
    cut = SECS * (n - 2)
    total = SECS * n
    cmd = [SW.ffmpeg_bin(), "-v", "error", "-y", "-t", str(cut), "-i", SW.fetch_clip(a), "-t", str(total - cut), "-i", SW.fetch_clip(b)]
    for p in pngs:
        cmd += ["-loop", "1", "-t", str(total), "-i", p]
    prep = f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1,fps=30,format=yuv420p"
    fc = f"[0:v]{prep}[a];[1:v]{prep}[b];[a][b]concat=n=2:v=1:a=0[b0];"
    for i in range(n):
        fc += f"[b{i}][{i + 2}:v]overlay=0:0:enable='between(t,{i * SECS},{(i + 1) * SECS - 0.001})'[b{i + 1}];"
    fc += f"[b{n}]format=yuv420p[v]"
    cmd += ["-filter_complex", fc, "-map", "[v]", "-an", "-t", str(total), "-c:v", "libx264", "-preset", "slow", "-crf", "17",
            "-movflags", "+faststart", f"{out}/deck.mp4"]
    subprocess.run(cmd, check=True)
    return {"clips": [a["clip_no"], b["clip_no"]]}


def patch(content_id, body):
    url, h = SW.service()
    r = requests.patch(f"{url}/rest/v1/rules_list_video", params={"content_id": "eq." + content_id},
                       headers={**h, "Content-Type": "application/json", "Prefer": "return=minimal"},
                       json=body, timeout=60)
    r.raise_for_status()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", required=True)
    ap.add_argument("--env-file", default=os.path.expanduser("~/pm-dashboard/.env.local"))
    ap.add_argument("--out", default=os.path.join(HERE, "out"))
    ap.add_argument("--only", help="one content_id; its place in the batch still decides its format and picks")
    ap.add_argument("--force", action="store_true", help="render again even when deck.mp4 exists")
    ap.add_argument("--dry-run", action="store_true", help="render to local files only, no upload, no row changes")
    a = ap.parse_args()
    env.load_env(a.env_file)
    if not a.dry_run:
        SW.service()                # stop before rendering when the service key is missing
    day = datetime.date.today().isoformat()
    rows = SW.get("rules_list_video", select="content_id,hook_text,slides,caption,video_url,render_status",
                  batch="eq." + a.batch)
    rows.sort(key=lambda r: int(r["content_id"].split("-")[-1]))
    if not rows:
        sys.exit("no rows in batch " + a.batch)
    photos = load_photos()
    clips = SW.get("quote_video_clips", is_active="eq.true", order="clip_no",
                   select="clip_no,filename,storage_path,duration_s,updated_at,source_clip_no")
    counts, used, res = {}, set(), []
    for i, d in enumerate(rows):
        fmt = "video" if i % 2 == 0 else "slideshow_video"
        out = os.path.join(a.out, a.batch, d["content_id"])
        os.makedirs(out, exist_ok=True)
        skip = (a.only and a.only != d["content_id"]) or (os.path.exists(out + "/deck.mp4") and not a.force)
        # picks are made for every deck, also a skipped one, so a single re-render gets the same clips and photos
        if fmt == "video":
            info = {"clips": [c["clip_no"] for c in pick_clips(clips, counts)]} if skip else render_video(d, out, clips, counts)
        elif skip and os.path.exists(out + "/picks.json"):
            info = json.load(open(out + "/picks.json"))
            used.update(info["photos"].values())
        else:
            info = render_slideshow(d, i // 2, out, photos, used)
        json.dump(info, open(out + "/picks.json", "w"))
        item = {"content_id": d["content_id"], "format": fmt, "file": out + "/deck.mp4", **info}
        # a deck is saved when it was rendered in this run, or when its row has no video yet
        inscope = not (a.only and a.only != d["content_id"])
        if not a.dry_run and inscope and os.path.exists(out + "/deck.mp4") and (not skip or not d.get("video_url")):
            try:
                item["video_url"] = SW.upload(f"{PREFIX}/renders/{day}/{d['content_id']}.mp4", out + "/deck.mp4")
                patch(d["content_id"], dict(
                    video_url=item["video_url"], format=fmt, render_status="rendered", render_error=None,
                    rendered_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                    clip_key="+".join(str(n) for n in info["clips"]) if fmt == "video" else None))
            except Exception as e:
                item["upload_error"] = str(e)[:300]
                print("  upload failed:", item["upload_error"], flush=True)
        res.append(item)
        print(d["content_id"], fmt, info, item.get("video_url", ""), flush=True)
    json.dump(res, open(os.path.join(a.out, a.batch, "manifest.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
