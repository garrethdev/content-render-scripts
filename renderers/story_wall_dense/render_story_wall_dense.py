#!/usr/bin/env python3
"""Story Wall Dense (test format, Character 6) renderer.

An 8 second close-up selfie clip of her looking stunned, with a long holiday "UPDATE:" story
(110 to 150 words) packed into the top half of the screen. The text stays on the whole time and
is too dense to finish in one watch, so people watch again. Her face, in the lower half, stays clear.

Built for the Dec 2026 test of the "wall of text over a shocked selfie" format.

  python3 render_story_wall_dense.py jobs.json --out out/renders

jobs.json is a list of {"content_id", "text", "clip"} where clip is a local mp4 path.
Prints one JSON line per finished video.

Look: the shared Character 6 text (common/slide_text.py: white Inter, black outline, soft
shadow), centred, in a 1000 px column between 170 px from the top and the band bottom
(BAND_BOTTOM, above her face). The opener ("CHRISTMAS UPDATE:") sits on its own line.
The size is the largest from 46 down to 34 px that fits. A soft dark wash over the top of
the frame keeps white text readable on a bright ceiling.
"""
import argparse
import json
import os
import re
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)

from common import slide_text as ST  # noqa: E402
from common.ffguard import run_ffmpeg_guarded  # noqa: E402

W, H, FPS = 1080, 1920, 30
LENGTH = 8.0
TOP = 170
BAND_BOTTOM = int(os.environ.get("BAND_BOTTOM", "900"))
COL = 1000
WEIGHT = "SemiBold"
SIZES = range(46, 33, -1)
LINE = 1.2
WASH = 0.38            # darkest point of the top wash
OPENER = re.compile(r"^([A-Z][A-Z' ]*UPDATE:)\s*")


def layout(text):
    text = re.sub(r"\s+", " ", text).strip()
    m = OPENER.match(text)
    head, body = (m.group(1), text[m.end():]) if m else ("", text)
    d = ImageDraw.Draw(Image.new("RGB", (W, H)))
    for size in SIZES:
        f = ST.font(WEIGHT, size)
        lines = ([head] if head else []) + ST.wrap(d, body, f, COL)
        step = round(size * LINE)
        asc, desc = f.getmetrics()
        height = step * (len(lines) - 1) + asc + desc
        if height <= BAND_BOTTOM - TOP:
            return f, lines, step, height
    raise ValueError(f"too long for the band even at {SIZES[-1]} px ({len(text.split())} words)")


def overlay(text, path):
    f, lines, step, height = layout(text)
    solid, fade = TOP + height, 160
    col = Image.new("L", (1, H), 0)
    col.putdata([int(255 * WASH * (1.0 if y < solid else max(0.0, 1 - (y - solid) / fade))) for y in range(H)])
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    img.putalpha(col.resize((W, H)))
    ST.draw_lines(img, lines, f, TOP, step)
    img.save(path)
    return dict(size=f.size, lines=len(lines), words=len(text.split()), text_bottom=TOP + height)


def render(clip, text, dst):
    ovp = dst[:-4] + "_overlay.png"
    info = overlay(text, ovp)
    vf = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},"
          f"setsar=1,fps={FPS}[b];[b][1:v]overlay=0:0,format=yuv420p[v]")
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", clip, "-loop", "1", "-t", str(LENGTH), "-i", ovp,
           "-filter_complex", vf, "-map", "[v]", "-an", "-t", str(LENGTH),
           "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-profile:v", "high",
           "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart", dst]
    try:
        run_ffmpeg_guarded(cmd, dst, expected_seconds=LENGTH, verbose=False)
    finally:
        if os.path.exists(ovp):
            os.remove(ovp)
    return info


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("jobs")
    ap.add_argument("--out", default=os.path.join(HERE, "out", "renders"))
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    bad = 0
    for j in json.load(open(a.jobs)):
        dst = os.path.join(a.out, j["content_id"] + ".mp4")
        try:
            info = render(j["clip"], j["text"], dst)
            print(json.dumps(dict(content_id=j["content_id"], file=dst, **info)), flush=True)
        except Exception as e:
            bad += 1
            print(json.dumps(dict(content_id=j["content_id"], error=str(e))), flush=True)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
