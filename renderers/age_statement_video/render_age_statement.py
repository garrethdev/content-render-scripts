#!/usr/bin/env python3
"""Age statement video (Character 6) renderer.

A clip of her working out with two screens of text over it, from one deck written by the
n8n writer age_statement_writer (6naTlw4w4z9zREP2):

  0 to 4 s   her age line ("I'M 43") large, and the tagline under it
             ("7 habits I stole from my aunt who's 61 and nobody ever believes it.")
  4 to 7.5 s the 7 habits as a list with keycap emoji numbers (Garreth, 2026-12-02: the video
             is about 7.5 s and the list stays 1.5 s longer than the first 2 s)

The footage keeps playing the whole time and loops back to its start if it is shorter than
the video. No backdrop, no shade, no grain added: clips come finished from post production.
The look is the treadmill clip Garreth approved on 2026-11-30, scaled to the Carousel Render
Blueprint's 1080 x 1920 frame and margins. Every value is in blueprint.json.

Normal use, from the tables (keys from --env-file ~/pm-dashboard/.env.local):

  python3 render_age_statement.py --env-file ~/pm-dashboard/.env.local
      renders every row of age_statement_video that the writer passed and that has no video yet
  python3 render_age_statement.py AS-222503-1 --env-file ...       one row (rendered again if done)
  python3 render_age_statement.py --batch as-222503 --env-file ... one writer run
  add --dry-run to render to ./out/renders only: no upload, no row or clip changes

Each row gets the least used active clip in character6_after_clips (the five finished exercise
clips Garreth deployed 2026-12-02; new active rows there join the rotation). The video is uploaded
to kitchen-character/age-statement-video/renders/<day>/<content_id>.mp4, and the row gets
video_url, clip_id, clip_key, render_status = rendered and rendered_at. The clip's usage_count
goes up by one and its last_used_at is set, so the next row gets a different clip.

Test mode, from a writer output file and local clips (nothing uploaded or saved):

  python3 render_age_statement.py --decks decks.json --clip a.mp4 --clip b.mp4 --out out/test
  python3 render_age_statement.py --decks decks.json --only AS-222149-1 --clip a.mp4
  python3 render_age_statement.py --decks decks.json --clip a.mp4 --include-failed

A deck needs age_line, the tagline and 7 habits. A deck that breaks the copy check (missing
habits, ampersand, em dash) is skipped and named, never rendered.
"""
import argparse
import datetime as dt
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
from common import slide_text as ST  # noqa: E402  (colour emoji only, e.g. the pepper in "🌶️tides")

BP = json.load(open(os.path.join(HERE, "blueprint.json")))
W, H, FPS = BP["canvas"]["w"], BP["canvas"]["h"], BP["canvas"]["fps"]
LENGTH, HOOK_UNTIL = BP["timing"]["length"], BP["timing"]["hook_until"]
TOP, BOTTOM, SIDE = BP["margins"]["top"], BP["margins"]["bottom"], BP["margins"]["side"]
COL = W - 2 * SIDE
FILL, OUTLINE = tuple(BP["colors"]["fill"]), tuple(BP["colors"]["outline"])
KEYCAPS = os.path.join(HERE, "assets")

_fonts = {}


def font(size):
    size = round(size)
    if size not in _fonts:
        if not os.path.exists(BP["font"]):
            raise SystemExit(f"font not found: {BP['font']}")
        _fonts[size] = ImageFont.truetype(BP["font"], size)
    return _fonts[size]


def measure(draw, s, f):
    """Width of a line with any colour emoji in it."""
    w = 0
    for kind, part in ST.runs(s):
        if kind == "text":
            w += draw.textlength(part, font=f)
        else:
            im = ST.emoji_image(part, f.size)
            w += (im.width + round(f.size * 0.06)) if im else 0
    return w


def wrap(draw, text, f, width):
    lines, cur = [], ""
    for word in text.split():
        t = f"{cur} {word}".strip()
        if cur and measure(draw, t, f) > width:
            lines.append(cur)
            cur = word
        else:
            cur = t
    return lines + ([cur] if cur else [])


def balanced(draw, text, f, width):
    """Wrap, then narrow the column as far as it goes without adding a line, so the tagline
    breaks into even lines instead of a long one and a stub."""
    n = len(wrap(draw, text, f, width))
    lo, hi = 1, width
    while lo < hi:
        mid = (lo + hi) // 2
        if len(wrap(draw, text, f, mid)) <= n:
            hi = mid
        else:
            lo = mid + 1
    return wrap(draw, text, f, hi)


def text(draw, xy, s, f, outline, anchor="la", img=None):
    """One line, white with a black outline. Colour emoji in the line are pasted in from the
    system emoji font. anchor: "la" left/top, "ma" centred/top, "mm" centred/middle."""
    if not ST.EMOJI_RE.search(s):
        draw.text(xy, s, font=f, fill=FILL, stroke_width=outline, stroke_fill=OUTLINE, anchor=anchor)
        return
    x, y = xy
    if anchor[0] == "m":
        x -= measure(draw, s, f) / 2
    if anchor[1] == "m":
        y -= f.size / 2
    asc, _ = f.getmetrics()
    gap = round(f.size * 0.06)
    for kind, part in ST.runs(s):
        if kind == "text":
            draw.text((x, y), part, font=f, fill=FILL, stroke_width=outline, stroke_fill=OUTLINE)
            x += draw.textlength(part, font=f)
        else:
            im = ST.emoji_image(part, f.size)
            if im:
                img.paste(im, (round(x + gap / 2), round(y + asc - im.height * 0.9)), im)
                x += im.width + gap


# ---------------------------------------------------------------- copy check
BANNED = re.compile(r"[&—–]")


def check(deck):
    problems = []
    if not str(deck.get("age_line") or "").strip():
        problems.append("no age line")
    if not str(deck.get("line") or "").strip():
        problems.append("no tagline")
    facts = deck.get("facts") or []
    if len(facts) != 7 or not all(str(x).strip() for x in facts):
        problems.append(f"{len(facts)} habits, needs 7")
    for s in [deck.get("age_line"), deck.get("line"), *facts]:
        if s and BANNED.search(str(s)):
            problems.append("ampersand or dash in: " + str(s)[:40])
    return problems


# ---------------------------------------------------------------- screens
def hook_png(deck, path):
    """Screen one: the age line, centred, and the tagline under it."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    a, t = BP["age_line"], BP["tagline"]
    fa, ft = font(a["size"]), font(t["size"])
    age = str(deck["age_line"]).strip().upper()
    text(d, (W / 2, a["center_y"]), age, fa, a["outline"], anchor="mm", img=img)
    lines = balanced(d, str(deck["line"]).strip(), ft, COL)
    step = round(t["size"] * t["line"])
    age_bottom = a["center_y"] + (fa.getbbox(age, anchor="mm")[3])
    y = max(t["top"], age_bottom + t["gap_below_age"])
    last = y + step * (len(lines) - 1) + t["size"]
    if last > H - BOTTOM:
        raise ValueError(f"tagline runs into the bottom {BOTTOM} px ({len(lines)} lines)")
    for i, ln in enumerate(lines):
        text(d, (W / 2, y + i * step), ln, ft, t["outline"], anchor="ma", img=img)
    img.save(path)
    return {"tagline_lines": len(lines)}


def keycap(n, size):
    im = Image.open(os.path.join(KEYCAPS, f"keycap_{n}.png")).convert("RGBA")
    return im.resize((size, size), Image.LANCZOS)


def list_layout(facts, size):
    L = BP["list"]
    f = font(size)
    d = ImageDraw.Draw(Image.new("RGBA", (W, H)))
    kc = round(size * L["keycap_scale"])
    tx = SIDE + kc + L["keycap_gap"]
    tw = W - SIDE - tx
    step = round(size * L["line"])
    items, y = [], L["top"]
    for i, fact in enumerate(facts):
        lines = wrap(d, str(fact).strip(), f, tw)
        items.append((i + 1, y, lines))
        y += step * (len(lines) - 1) + size + L["item_gap"]
    bottom = y - L["item_gap"]
    return f, kc, tx, step, items, bottom


def list_png(facts, path):
    """Screen two: the 7 habits with keycap numbers, left aligned in the blueprint column. The
    text shrinks 2 px at a time until the list ends above the bottom margin."""
    L = BP["list"]
    size = L["size"]
    while True:
        f, kc, tx, step, items, bottom = list_layout(facts, size)
        if bottom <= H - BOTTOM or size <= L["size_floor"]:
            break
        size -= 2
    if bottom > H - BOTTOM:
        raise ValueError(f"habits do not fit above the bottom {BOTTOM} px even at {size} px")
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for n, y, lines in items:
        cap = keycap(n, kc)
        img.paste(cap, (SIDE, round(y + (size - kc) / 2 + size * 0.08)), cap)
        for j, ln in enumerate(lines):
            text(d, (tx, y + j * step), ln, f, max(3, round(size * L["outline_ratio"])), img=img)
    img.save(path)
    return {"list_size": size, "list_bottom": bottom}


# ---------------------------------------------------------------- video
def ffmpeg_bin():
    for c in (os.environ.get("FFMPEG"), "ffmpeg"):
        if c and shutil.which(c):
            return shutil.which(c)
    for c in ("~/pm-dashboard/node_modules/ffmpeg-static/ffmpeg",):
        p = os.path.expanduser(c)
        if os.path.exists(p):
            return p
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def probe(path):
    err = subprocess.run([ffmpeg_bin(), "-hide_banner", "-i", path], capture_output=True, text=True).stderr
    m = re.search(r"Video:.*?(\d{2,5})x(\d{2,5})", err)
    dur = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err)
    if not m or not dur:
        raise RuntimeError(f"could not read {path}")
    return int(m.group(1)), int(m.group(2)), int(dur.group(1)) * 3600 + int(dur.group(2)) * 60 + float(dur.group(3))


def render(deck, clip, dst):
    hp, lp = dst[:-4] + "_hook.png", dst[:-4] + "_list.png"
    info = {**hook_png(deck, hp), **list_png(deck["facts"], lp)}
    v = BP["video"]
    fc = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},"
          f"setsar=1,fps={FPS}[b];"
          f"[b][1:v]overlay=0:0:enable='lt(t,{HOOK_UNTIL})'[h];"
          f"[h][2:v]overlay=0:0:enable='gte(t,{HOOK_UNTIL})',format=yuv420p[v]")
    cmd = [ffmpeg_bin(), "-v", "error", "-y",
           "-stream_loop", "-1", "-i", clip,            # the footage keeps playing and loops if short
           "-loop", "1", "-t", str(LENGTH), "-i", hp,
           "-loop", "1", "-t", str(LENGTH), "-i", lp,
           "-filter_complex", fc, "-map", "[v]", "-an", "-t", str(LENGTH),
           "-c:v", "libx264", "-preset", v["preset"], "-crf", str(v["crf"]), "-profile:v", "high",
           "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart", dst]
    try:
        run_ffmpeg_guarded(cmd, dst, expected_seconds=LENGTH, verbose=False)
    finally:
        for p in (hp, lp):
            if os.path.exists(p) and not os.environ.get("KEEP_PNG"):
                os.remove(p)
    w, h, secs = probe(dst)
    if (w, h) != (W, H) or abs(secs - LENGTH) > 0.25:
        raise RuntimeError(f"output is {w}x{h}, {secs:.2f}s; expected {W}x{H}, {LENGTH}s")
    return info


def load_decks(path):
    data = json.load(open(path))
    decks = data.get("decks", data) if isinstance(data, dict) else data
    for i, dk in enumerate(decks, 1):
        dk.setdefault("id", f"{os.path.splitext(os.path.basename(path))[0]}-{i}")
    return decks


# ---- table mode -------------------------------------------------------------------------------
TABLE, CLIPS = "age_statement_video", "character6_after_clips"
BUCKET, PREFIX = "kitchen-character", "age-statement-video"
CLIP_CACHE = os.path.join(HERE, "cache", "clips")
SONG_POOL = 10


def keys():
    url = env.require("SUPABASE_URL").rstrip("/")
    key = env.get("SUPABASE_SERVICE_KEY") or env.get("SUPABASE_SERVICE_ROLE_KEY")
    if not key:
        raise SystemExit("A service key is needed (SUPABASE_SERVICE_ROLE_KEY): both tables have no public access. "
                         "Pass --env-file ~/pm-dashboard/.env.local")
    return url, {"apikey": key, "Authorization": f"Bearer {key}"}


def get(table, **params):
    url, h = keys()
    r = requests.get(f"{url}/rest/v1/{table}", headers=h, params=params, timeout=60)
    r.raise_for_status()
    return r.json()


def patch(table, match, body):
    url, h = keys()
    r = requests.patch(f"{url}/rest/v1/{table}", params=match,
                       headers={**h, "Content-Type": "application/json", "Prefer": "return=minimal"},
                       json=body, timeout=60)
    r.raise_for_status()


def upload(path, local):
    url, h = keys()
    with open(local, "rb") as fh:
        r = requests.post(f"{url}/storage/v1/object/{BUCKET}/{path}", data=fh,
                          headers={**h, "Content-Type": "video/mp4", "x-upsert": "true"}, timeout=600)
    r.raise_for_status()
    return f"{url}/storage/v1/object/public/{BUCKET}/{path}"


def fetch_clip(clip):
    os.makedirs(CLIP_CACHE, exist_ok=True)
    ver = re.sub(r"\D", "", str(clip.get("updated_at") or ""))[:14] or "0"
    local = os.path.join(CLIP_CACHE, f"{ver}_{clip['filename']}")
    if not os.path.exists(local):
        with requests.get(clip["storage_path"] + "?v=" + ver, stream=True, timeout=180) as r:
            r.raise_for_status()
            with open(local + ".part", "wb") as fh:
                for chunk in r.iter_content(1 << 20):
                    fh.write(chunk)
        os.replace(local + ".part", local)
    return local


def next_clip(clips):
    """Least used first; ties go to the one used longest ago, then the lowest id."""
    return min(clips, key=lambda c: (c["usage_count"] or 0, c["last_used_at"] or "", c["id"]))


def run_rows(a):
    params = dict(select="id,content_id,batch,age_line,hook_text,habits,music,render_status,clip_id", order="content_id")
    if a.ids:
        params["content_id"] = "in.(" + ",".join(f'"{i}"' for i in a.ids) + ")"
    else:
        params["judge_passed"] = "eq.true"
        if a.batch:
            params["batch"] = f"eq.{a.batch}"
        if not a.rerender:
            params["or"] = "(render_status.is.null,render_status.eq.failed)"
    rows = get(TABLE, **params)[:a.limit]
    if not rows:
        print("nothing to render")
        return 0
    clips = get(CLIPS, is_active="eq.true", stage="eq.after", select="id,clip_key,filename,storage_path,duration_s,usage_count,last_used_at,updated_at")
    if not clips:
        raise SystemExit(f"no active clips in {CLIPS}")
    # The song is a name added at posting, as on Story Wall (Garreth, 2026-11-25: only the last 10
    # songs the trend refresh added). Least used in this table first, never the same twice in a row.
    songs = [f"{x['artist']} - {x['title']}" for x in get("music_library", select="artist,title", is_active="eq.true",
                                                         added_by="eq.music_trend_refresh",
                                                         order="created_at.desc", limit=SONG_POOL)]
    song_uses = {}
    for r in get(TABLE, select="music", music="not.is.null"):
        song_uses[r["music"]] = song_uses.get(r["music"], 0) + 1
    last_song = None
    day = dt.date.today().isoformat()
    out = os.path.join(HERE, "out", "renders")
    os.makedirs(out, exist_ok=True)
    failed = 0
    for row in rows:
        cid = row["content_id"]
        deck = {"id": cid, "age_line": row["age_line"], "line": row["hook_text"], "facts": row["habits"]}
        try:
            problems = check(deck)
            if problems:
                raise RuntimeError("copy check: " + "; ".join(problems))
            # A row rendered before keeps its clip, so a re-render only changes what was asked
            # and does not count as another use of the clip.
            same = next((c for c in clips if c["id"] == row.get("clip_id")), None)
            clip = same or next_clip(clips)
            dst = os.path.join(out, f"{cid}.mp4")
            info = render(deck, fetch_clip(clip), dst)
            note = (f"{cid}: clip {clip['clip_key']}, tagline {info['tagline_lines']} lines, "
                    f"habits at {info['list_size']} px")
            song = row.get("music")
            if not song and songs:
                fresh = [x for x in songs if x != last_song] or songs
                song = min(fresh, key=lambda x: (song_uses.get(x, 0), songs.index(x)))
                song_uses[song] = song_uses.get(song, 0) + 1
            last_song = song
            note += f", song {song}"
            now = dt.datetime.now(dt.timezone.utc).isoformat()
            if not same:
                clip["usage_count"] = (clip["usage_count"] or 0) + 1   # so the next row in this run gets another clip
                clip["last_used_at"] = now
            if a.dry_run:
                print("rendered", note, "->", os.path.relpath(dst))
                continue
            vurl = upload(f"{PREFIX}/renders/{day}/{cid}.mp4", dst)
            patch(TABLE, {"id": f"eq.{row['id']}"}, dict(
                video_url=vurl, clip_id=clip["id"], clip_key=clip["clip_key"], music=song,
                render_status="rendered", render_error=None, rendered_at=now))
            if not same:
                patch(CLIPS, {"id": f"eq.{clip['id']}"}, dict(usage_count=clip["usage_count"], last_used_at=now))
            print("rendered + uploaded", note, "->", vurl)
        except Exception as e:
            failed += 1
            print(f"FAILED {cid}: {e}", file=sys.stderr)
            if not a.dry_run:
                try:
                    patch(TABLE, {"id": f"eq.{row['id']}"}, {"render_status": "failed", "render_error": str(e)[:500]})
                except Exception as e2:
                    print(f"  could not mark {cid} failed: {e2}", file=sys.stderr)
    print(f"done: {len(rows) - failed} rendered, {failed} failed")
    return 1 if failed else 0


def run_file(a):
    os.makedirs(a.out, exist_ok=True)
    decks = load_decks(a.decks)
    if a.only:
        decks = [dk for dk in decks if dk["id"] in a.only]
    done = skipped = failed = 0
    for i, dk in enumerate(decks):
        if not a.include_failed and dk.get("pass") is False:
            skipped += 1
            print(f"skip {dk['id']}: the writer did not pass it")
            continue
        problems = check(dk)
        if problems:
            skipped += 1
            print(f"skip {dk['id']}: " + "; ".join(problems))
            continue
        clip = a.clip[i % len(a.clip)]
        dst = os.path.join(a.out, f"{dk['id']}.mp4")
        try:
            info = render(dk, clip, dst)
            done += 1
            print(f"rendered {dk['id']}: clip {os.path.basename(clip)}, tagline {info['tagline_lines']} lines, "
                  f"habits at {info['list_size']} px ending {info['list_bottom']} px -> {os.path.relpath(dst)}")
        except Exception as e:
            failed += 1
            print(f"FAILED {dk['id']}: {e}", file=sys.stderr)
    print(f"done: {done} rendered, {skipped} skipped, {failed} failed")
    return 1 if failed else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ids", nargs="*", help="table mode: content_id values to (re)render, e.g. AS-222503-1")
    ap.add_argument("--batch", help="table mode: only rows in this batch, e.g. as-222503")
    ap.add_argument("--rerender", action="store_true", help="table mode: include rows already rendered")
    ap.add_argument("--limit", type=int, default=50)
    ap.add_argument("--dry-run", action="store_true", help="table mode: render to ./out/renders only, change nothing")
    ap.add_argument("--env-file", help="e.g. ~/pm-dashboard/.env.local")
    ap.add_argument("--decks", help="test mode: the writer's output JSON instead of the table")
    ap.add_argument("--clip", action="append", help="test mode: a local finished clip; give several to rotate")
    ap.add_argument("--only", action="append", help="test mode: deck id(s) to render")
    ap.add_argument("--include-failed", action="store_true", help="test mode: also decks the writer did not pass")
    ap.add_argument("--out", default=os.path.join(HERE, "out", "test"))
    a = ap.parse_args()
    if a.env_file:
        env.load_env(os.path.expanduser(a.env_file))
    if a.decks:
        if not a.clip:
            ap.error("--decks needs at least one --clip")
        sys.exit(run_file(a))
    sys.exit(run_rows(a))


if __name__ == "__main__":
    main()
