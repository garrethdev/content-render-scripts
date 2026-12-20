#!/usr/bin/env python3
"""Unsent video (content type unsent_video, Character 6) renderer.

A 14.5 second video over two of her kitchen clips. A title stays on top the whole time. Their real
line arrives in a grey message bubble with one line of context under it, she types the reply she
wanted to send in the message field, deletes it, sends almost nothing (a blue bubble, "Delivered"),
and one line under it says where she is now. When the row has a last_incoming, that reply arrives
at the end. The look was copied from a reference reel Garreth picked (@oliviainthekitchen_,
"Texts with my MOTHER IN LAW") and approved on 2026-12-19: a dark mode iMessage crop on a black
strip under her face, one bubble at a time, white outlined Inter for the title and lines.

Two different kitchen scenes: the first runs under the thread until she sends (9 s, clip_no), the
second from the send to the end (5.5 s, clip_no_2), so the cut falls on a beat and no clip restarts.
Each keeps its own sound.

  python3 render_unsent.py                       # rows in unsent_video waiting to render
  python3 render_unsent.py --batch unsent-dec20  # one batch
  python3 render_unsent.py UN-0001 UN-0004       # these rows, even if already rendered
  python3 render_unsent.py --dry-run             # render to ./out/renders, no upload, no row changes
  python3 render_unsent.py --piece p.json --clip 1 --clip2 7 --out out/test   # test a piece, no table

Finished files go to kitchen-character/unsent-video/renders/<YYYY-MM-DD>/<content_id>.mp4; the row
gets video_url, render_status = rendered, rendered_at, clip_no and clip_no_2. Keys through
common/env (a service key is needed for the table and the upload), or --env-file.

Blueprint rules kept: 1080 x 1920, nothing above 230 px from the top, nothing in the bottom 430 px,
no ampersands or em dashes on screen, no dots, numbers, arrows, logos or handles.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

import requests
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)

from common import env  # noqa: E402
from common.ffguard import run_ffmpeg_guarded  # noqa: E402

W, H, FPS = 1080, 1920, 30
LENGTH = 14.5
TIMES = {"incoming": 0.3, "context": 2.4, "type": 4.2, "type_end": 6.9, "delete": 8.0,
         "delete_end": 8.6, "sent": 9.0, "now": 10.3, "last": 12.2}
CUT = TIMES["sent"]            # second clip starts when she sends
TOP_LIMIT, BOTTOM_LIMIT = 230, H - 430
BUCKET = "kitchen-character"
PREFIX = "unsent-video"
CLIP_CACHE = os.path.join(HERE, "cache", "clips")
# Kitchen scenes only. 39 (garden hose), 40 (green beans outdoors), 41 and 42 (yoga) are not kitchen;
# 14 to 27 are 5 s, too short.
NOT_KITCHEN = {39, 40, 41, 42}
# The two clips of one video must show the same outfit, or her shirt changes at the cut.
# White T-shirt: 1 to 13 and 36. Blue T-shirt: 28 to 33. 34, 35, 37, 38 and 43 are one-off outfits,
# so they have no partner and are not used here.
# 2 and 29 (honey yogurt) and 11 (smelling basil) bring her face down to where the title sits, so they are left out.
OUTFIT = {**{n: "white" for n in [1, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 36]}, **{n: "blue" for n in [28, 30, 31, 32, 33]}}

FONT_FILE = os.path.join(ROOT, "common", "fonts", "Inter.ttf")


def font(weight, size):
    f = ImageFont.truetype(FONT_FILE, size)
    f.set_variation_by_name(weight)
    return f


F_BUBBLE = font("Regular", 40)
F_LINE = font("Bold", 46)
F_TITLE = font("Bold", 58)
F_SMALL = font("Medium", 24)
IN_GREY, OUT_BLUE, STRIP = (38, 37, 42), (32, 148, 250), (0, 0, 0)
SX0, SX1 = 108, 972          # black strip, 80 percent of the width
SY = 1130                    # vertical centre of the strip
LH, PADX, PADY, MAXT = 49, 30, 20, 540
TITLE_Y = 790   # below her face in every kitchen clip (blueprint: kitchen text starts 800 px down); the reference reel's top title covered her face


def tidy(s):
    """Screen text: curly apostrophes and quotes, no ampersands, no dashes used as punctuation."""
    s = re.sub(r"\s+", " ", str(s or "")).strip()
    s = s.replace("&", "and").replace("\u2014", ",").replace("\u2013", ",").replace(" - ", ", ")
    s = s.replace("'", "\u2019")
    s = re.sub(r'(^|[\s(])"', "\\1\u201c", s)
    s = s.replace('"', "\u201d")
    return s


def wrap(text, f, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if f.getlength(trial) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def outlined(base, text, y, f, alpha, width=900, lh=64):
    lines = wrap(text, f, width)
    if alpha > 0 and lines:
        lay = layer()
        d = ImageDraw.Draw(lay)
        for i, line in enumerate(lines):
            x = (W - f.getlength(line)) / 2
            d.text((x, y + i * lh), line, font=f, fill=(255, 255, 255, int(255 * alpha)),
                   stroke_width=5, stroke_fill=(0, 0, 0, int(255 * alpha)))
        base.alpha_composite(lay)
    return lh * len(lines)


def strip_bubble(base, text, side, alpha, delivered=False):
    """One message bubble on the black strip, with a tail, like a cropped screenshot. Returns the strip's bottom."""
    lines = wrap(text, F_BUBBLE, MAXT)
    bw = int(max(F_BUBBLE.getlength(line) for line in lines)) + PADX * 2
    bh = LH * len(lines) + PADY * 2
    extra = 40 if delivered else 0
    y0 = SY - (bh + extra) // 2
    top, bottom = y0 - 10, y0 + bh + extra + 12
    if alpha <= 0:
        return bottom
    a = int(255 * alpha)
    lay = layer()
    d = ImageDraw.Draw(lay)
    d.rectangle([SX0, top, SX1, bottom], fill=STRIP + (a,))
    fill = (IN_GREY if side == "in" else OUT_BLUE) + (a,)
    x0 = SX0 + 34 if side == "in" else SX1 - 34 - bw
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=34, fill=fill)
    if side == "in":
        d.polygon([(x0 + 4, y0 + bh - 30), (x0 - 12, y0 + bh + 2), (x0 + 26, y0 + bh - 6)], fill=fill)
        d.ellipse([x0 - 30, y0 + bh - 36, x0 + 2, y0 + bh - 4], fill=STRIP + (a,))
    else:
        x1 = x0 + bw
        d.polygon([(x1 - 4, y0 + bh - 30), (x1 + 12, y0 + bh + 2), (x1 - 26, y0 + bh - 6)], fill=fill)
        d.ellipse([x1 - 2, y0 + bh - 36, x1 + 30, y0 + bh - 4], fill=STRIP + (a,))
    for i, line in enumerate(lines):
        d.text((x0 + PADX, y0 + PADY - 3 + i * LH), line, font=F_BUBBLE, fill=(255, 255, 255, a))
    if delivered:
        d.text((SX1 - 40 - F_SMALL.getlength("Delivered"), y0 + bh + 8), "Delivered", font=F_SMALL,
               fill=(142, 142, 147, a))
    base.alpha_composite(lay)
    return bottom


def strip_compose(base, text, alpha, cursor):
    """The message field on the black strip while she types. Returns the strip's bottom."""
    lines = wrap(text, F_BUBBLE, 700) if text else []
    n = max(1, len(lines))
    bh = LH * n + 30
    y0 = SY - bh // 2
    top, bottom = y0 - 16, y0 + bh + 16
    if alpha <= 0:
        return bottom
    a = int(255 * alpha)
    lay = layer()
    d = ImageDraw.Draw(lay)
    d.rectangle([SX0, top, SX1, bottom], fill=STRIP + (a,))
    d.rounded_rectangle([SX0 + 34, y0, SX1 - 34, y0 + bh], radius=36, outline=(72, 72, 76, a), width=3)
    if lines:
        for i, line in enumerate(lines):
            d.text((SX0 + 62, y0 + 12 + i * LH), line, font=F_BUBBLE, fill=(255, 255, 255, a))
        cx = SX0 + 62 + int(F_BUBBLE.getlength(lines[-1])) + 4
        cy = y0 + 12 + (len(lines) - 1) * LH
    else:
        d.text((SX0 + 62, y0 + 12), "iMessage", font=F_BUBBLE, fill=(110, 110, 116, a))
        cx, cy = SX0 + 56, y0 + 12
    if cursor:
        d.rectangle([cx, cy + 4, cx + 3, cy + 46], fill=OUT_BLUE + (a,))
    base.alpha_composite(lay)
    return bottom


def frame(p, t):
    """One transparent overlay frame at time t. One thing on the strip at a time."""
    im = layer()
    T = TIMES
    win = lambda start, end, d=0.25: ease((t - start) / d) * (1 - ease((t - end) / d))  # noqa: E731
    outlined(im, p["title"], TITLE_Y, F_TITLE, 1.0, width=820, lh=72)
    below = SY + 150
    if t < T["type"] - 0.2:
        below = strip_bubble(im, p["incoming"], "in", win(T["incoming"], T["type"] - 0.45)) + 34
        if p.get("context"):
            outlined(im, p["context"], below, F_LINE, win(T["context"], T["type"] - 0.45))
    elif t < T["sent"] - 0.1:
        draft = p["draft"]
        if t < T["type"]:
            shown = ""
        elif t < T["type_end"]:
            shown = draft[: int(len(draft) * (t - T["type"]) / (T["type_end"] - T["type"]))]
        elif t < T["delete"]:
            shown = draft
        elif t < T["delete_end"]:
            shown = draft[: int(len(draft) * (1 - (t - T["delete"]) / (T["delete_end"] - T["delete"])))]
        else:
            shown = ""
        typing = T["type"] <= t < T["delete_end"]
        strip_compose(im, shown, win(T["type"] - 0.2, T["sent"] - 0.35), typing or int(t * 2) % 2 == 0)
    elif t < T["last"] - 0.1 or not p.get("last_incoming"):
        if p.get("sent"):
            end = T["last"] - 0.35 if p.get("last_incoming") else 99
            below = strip_bubble(im, p["sent"], "out", win(T["sent"], end), delivered=True) + 34
        outlined(im, p["now"], below, F_LINE, win(T["now"], 99))
    else:
        below = strip_bubble(im, p["last_incoming"], "in", win(T["last"], 99)) + 34
        outlined(im, p["now"], below, F_LINE, 1.0)
    return im


def piece_from_row(row):
    p = _piece(row)
    for k in ("now", "draft", "incoming", "sent", "last_incoming"):
        if p[k]:
            p[k] = p[k][0].upper() + p[k][1:]
    return p


def _piece(row):
    return {k: tidy(row.get(src)) for k, src in [
        ("title", "title"), ("incoming", "incoming"), ("context", "context"), ("draft", "draft"),
        ("sent", "sent"), ("now", "now_line"), ("last_incoming", "last_incoming")]}


def check_layout(p):
    """The tallest moment must stay between the top limit and the caption zone."""
    title_bottom = TITLE_Y + 72 * len(wrap(p["title"], F_TITLE, 820))
    for text, side, deliv, line in [(p["incoming"], "in", False, p.get("context")),
                                    (p.get("sent") or "x", "out", True, p["now"]),
                                    (p.get("last_incoming") or "x", "in", False, p["now"])]:
        lines = wrap(text, F_BUBBLE, MAXT)
        bh = LH * len(lines) + PADY * 2 + (40 if deliv else 0)
        top = SY - bh // 2 - 10
        bottom = SY + bh // 2 + 12 + 34 + (64 * len(wrap(line, F_LINE, 900)) if line else 0)
        if top < title_bottom + 20:
            raise RuntimeError(f"bubble reaches the title ({len(lines)} lines)")
        if bottom > BOTTOM_LIMIT:
            raise RuntimeError(f"text runs into the caption zone (ends at {bottom} px)")
    if len(wrap(p["draft"], F_BUBBLE, 700)) > 4:
        raise RuntimeError("draft is longer than 4 lines")


def ffmpeg_bin():
    for c in (env.get("FFMPEG"), "ffmpeg"):
        if c and shutil.which(c):
            return shutil.which(c)
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def fetch_clip(clip):
    os.makedirs(CLIP_CACHE, exist_ok=True)
    ver = re.sub(r"\D", "", str(clip.get("updated_at") or ""))[:14] or "0"
    local = os.path.join(CLIP_CACHE, f"{ver}_{clip['filename']}")
    if not os.path.exists(local):
        with requests.get(clip["storage_path"] + "?v=" + ver, stream=True, timeout=120) as r:
            r.raise_for_status()
            with open(local + ".part", "wb") as fh:
                for chunk in r.iter_content(1 << 20):
                    fh.write(chunk)
        os.replace(local + ".part", local)
    return local


def render(p, clip_a, clip_b, dst):
    check_layout(p)
    ff = ffmpeg_bin()
    rest = LENGTH - CUT
    # Some kitchen clips have no sound; a silent stand-in keeps the cut and the audio track (music is added at post).
    src_a = "0:a" if has_audio(clip_a) else "3:a"
    src_b = "1:a" if has_audio(clip_b) else "4:a"
    base = (f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1,fps={FPS}")
    fc = (f"[0:v]trim=0:{CUT},setpts=PTS-STARTPTS,{base}[va];"
          f"[1:v]trim=0:{rest},setpts=PTS-STARTPTS,{base}[vb];"
          f"[{src_a}]atrim=0:{CUT},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo[aa];"
          f"[{src_b}]atrim=0:{rest},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo[ab];"
          f"[va][aa][vb][ab]concat=n=2:v=1:a=1[bg][a];"
          f"[bg][2:v]overlay=0:0:shortest=1,format=yuv420p[v]")
    cmd = [ff, "-v", "error", "-y", "-i", clip_a, "-i", clip_b,
           "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-f", "lavfi", "-t", str(LENGTH), "-i", "anullsrc=r=48000:cl=stereo",
           "-f", "lavfi", "-t", str(LENGTH), "-i", "anullsrc=r=48000:cl=stereo",
           "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", str(LENGTH),
           "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-profile:v", "high", "-pix_fmt", "yuv420p",
           "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        for n in range(int(LENGTH * FPS)):
            proc.stdin.write(frame(p, n / FPS).tobytes())
        proc.stdin.close()
    except BrokenPipeError:
        pass
    err = proc.stderr.read().decode(errors="replace")
    if proc.wait() != 0:
        raise RuntimeError("ffmpeg failed: " + err[-400:])


def has_audio(path):
    err = subprocess.run([ffmpeg_bin(), "-hide_banner", "-i", path], capture_output=True, text=True).stderr
    return "Audio:" in err


def probe(path):
    err = subprocess.run([ffmpeg_bin(), "-hide_banner", "-i", path], capture_output=True, text=True).stderr
    m = re.search(r"Video:.*?(\d{2,5})x(\d{2,5})", err)
    d = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err)
    if not m or not d:
        raise RuntimeError(f"could not read {path}")
    return int(m.group(1)), int(m.group(2)), int(d.group(1)) * 3600 + int(d.group(2)) * 60 + float(d.group(3))


def sb(service_only=False):
    url = env.require("SUPABASE_URL").rstrip("/")
    key = (env.get("SUPABASE_SERVICE_KEY") or env.get("CAROUSEL_SUPABASE_SECRET_KEY")
           or env.get("SUPABASE_SERVICE_ROLE_KEY"))
    if not key:
        if service_only:
            raise SystemExit("A service key is needed to read unsent_video, upload and update rows "
                             "(SUPABASE_SERVICE_KEY).")
        key = env.require("SUPABASE_ANON_KEY")
    return url, {"apikey": key, "Authorization": f"Bearer {key}"}


def get(table, service_only=False, **params):
    url, h = sb(service_only)
    r = requests.get(f"{url}/rest/v1/{table}", headers=h, params=params, timeout=60)
    r.raise_for_status()
    return r.json()


def upload(path, local):
    url, h = sb(True)
    with open(local, "rb") as fh:
        r = requests.post(f"{url}/storage/v1/object/{BUCKET}/{path}", data=fh,
                          headers={**h, "Content-Type": "video/mp4", "x-upsert": "true"}, timeout=600)
    r.raise_for_status()
    return f"{url}/storage/v1/object/public/{BUCKET}/{path}"


def patch(row_id, body):
    url, h = sb(True)
    r = requests.patch(f"{url}/rest/v1/unsent_video", params={"id": f"eq.{row_id}"},
                       headers={**h, "Content-Type": "application/json", "Prefer": "return=minimal"},
                       json=body, timeout=60)
    r.raise_for_status()


def kitchen_clips():
    clips = get("quote_video_clips", is_active="eq.true",
                select="clip_no,filename,storage_path,duration_s,updated_at", order="clip_no")
    return [c for c in clips if c["clip_no"] not in NOT_KITCHEN]


def dish(clip):
    """Same dish filmed twice (the blue shirt takes, t1/t2) counts as one scene."""
    # The blue shirt takes (01_blue_raw.mp4 ...) reuse the number of the dish they re-film.
    name = re.sub(r"\.mp4$", "", clip["filename"])
    if "_blue_raw" in name:
        return name.split("_")[0]
    num, rest = name.split("_", 1)
    rest = re.sub(r"_t\d$|_blue_raw$", "", rest)
    return num if int(num) <= 13 else rest


def assign_clips(rows, clips, used_counts):
    """Two different scenes per video, the least used first, spread by the content id."""
    clips = [c for c in clips if c["clip_no"] in OUTFIT]
    first = [c for c in clips if float(c["duration_s"]) >= CUT + 0.3]
    second = [c for c in clips if float(c["duration_s"]) >= LENGTH - CUT + 0.3]
    for row in rows:
        if row.get("clip_no") and row.get("clip_no_2"):
            continue
        h = int(hashlib.sha1(row["content_id"].encode()).hexdigest(), 16)
        order = lambda pool, salt: sorted(pool, key=lambda c: (used_counts.get(c["clip_no"], 0),  # noqa: E731
                                                               (h >> salt) % 97 * 1000 + c["clip_no"]))
        a = order(first, 0)[0]
        b = next(c for c in order(second, 8) if dish(c) != dish(a) and OUTFIT[c["clip_no"]] == OUTFIT[a["clip_no"]])
        row["clip_no"], row["clip_no_2"] = a["clip_no"], b["clip_no"]
        used_counts[a["clip_no"]] = used_counts.get(a["clip_no"], 0) + 1
        used_counts[b["clip_no"]] = used_counts.get(b["clip_no"], 0) + 1


def render_one(p, clip_a, clip_b, dst):
    check_and_render(p, fetch_clip(clip_a), fetch_clip(clip_b), dst)


def check_and_render(p, file_a, file_b, dst):
    render(p, file_a, file_b, dst)
    w, h, secs = probe(dst)
    if (w, h) != (W, H) or abs(secs - LENGTH) > 0.25:
        raise RuntimeError(f"output is {w}x{h}, {secs:.2f}s; expected {W}x{H}, {LENGTH}s")
    if not has_audio(dst):
        raise RuntimeError("output has no sound")


def run_rows(a):
    params = dict(select="id,content_id,batch,title,incoming,context,draft,sent,now_line,last_incoming,"
                         "clip_no,clip_no_2,render_status", order="content_id")
    if a.ids:
        params["content_id"] = "in.(" + ",".join(f'"{i}"' for i in a.ids) + ")"
    else:
        if a.batch:
            params["batch"] = f"eq.{a.batch}"
        if not a.rerender:
            params["or"] = "(render_status.is.null,render_status.in.(pending,failed))"
    rows = get("unsent_video", True, **params)[:a.limit]
    if not rows:
        print("nothing to render")
        return 0
    clips = {c["clip_no"]: c for c in kitchen_clips()}
    used = {}
    for r in get("unsent_video", True, select="clip_no,clip_no_2", render_status="eq.rendered"):
        for k in ("clip_no", "clip_no_2"):
            if r.get(k):
                used[r[k]] = used.get(r[k], 0) + 1
    assign_clips(rows, list(clips.values()), used)
    day = dt.date.today().isoformat()
    out = os.path.join(HERE, "out", "renders")
    os.makedirs(out, exist_ok=True)
    failed = 0
    for row in rows:
        cid = row["content_id"]
        try:
            ca, cb = clips.get(row["clip_no"]), clips.get(row["clip_no_2"])
            if not ca or not cb:
                raise RuntimeError(f"clip {row['clip_no']} or {row['clip_no_2']} is not an active kitchen clip")
            dst = os.path.join(out, f"{cid}.mp4")
            render_one(piece_from_row(row), ca, cb, dst)
            note = f"{cid}: clips {ca['clip_no']} then {cb['clip_no']}"
            if a.dry_run:
                print("rendered", note, "->", os.path.relpath(dst))
                continue
            vurl = upload(f"{PREFIX}/renders/{day}/{cid}.mp4", dst)
            patch(row["id"], dict(video_url=vurl, render_status="rendered", render_error=None,
                                  clip_no=ca["clip_no"], clip_no_2=cb["clip_no"],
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


def run_test(a):
    os.makedirs(a.out, exist_ok=True)
    row = json.load(open(a.piece))
    p = piece_from_row({**row, "now_line": row.get("now_line") or row.get("now")})
    dst = os.path.join(a.out, os.path.splitext(os.path.basename(a.piece))[0] + ".mp4")
    if a.clip_files:
        check_and_render(p, a.clip_files[0], a.clip_files[1], dst)
    else:
        clips = {c["clip_no"]: c for c in kitchen_clips()}
        render_one(p, clips[a.clip], clips[a.clip2], dst)
    print("rendered", dst)
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ids", nargs="*", help="content_id values to (re)render, e.g. UN-0001")
    ap.add_argument("--batch", help="only rows in this batch")
    ap.add_argument("--rerender", action="store_true", help="with --batch: include rows already rendered")
    ap.add_argument("--limit", type=int, default=50)
    ap.add_argument("--dry-run", action="store_true", help="render to ./out/renders only, no upload, no row changes")
    ap.add_argument("--piece", help="test mode: a JSON file with title, incoming, context, draft, sent, now, last_incoming")
    ap.add_argument("--clip", type=int, default=1, help="test mode: first clip number")
    ap.add_argument("--clip2", type=int, default=7, help="test mode: second clip number")
    ap.add_argument("--clip-files", nargs=2, help="test mode: two local clip files instead of clip numbers")
    ap.add_argument("--out", default=os.path.join(HERE, "out", "test"))
    ap.add_argument("--env-file")
    a = ap.parse_args()
    if a.env_file:
        env.load_env(a.env_file)
    sys.exit(run_test(a) if a.piece else run_rows(a))


if __name__ == "__main__":
    main()
