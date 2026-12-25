#!/usr/bin/env python3
"""Two new Character 6 formats from the Trends page (2026-12-24).

girl_to_girl: one big yellow question over a clip of her in the kitchen, after @rayleen.talks
  (815K views, a question that makes women answer in the comments). Her own answer is the
  pinned comment, posted separately. 8 seconds, text on the whole time, a dark shade on the clip.

the_text: a dark mode phone text thread on black, after @leftonread.daily (1M views). The
  messages appear one at a time, her side on the right in blue, the other person on the left in
  grey, the contact name at the top. The last message holds so it can be read twice.

  python3 render_batch2.py pieces.json out/          # render every piece in the file
  python3 render_batch2.py pieces.json out/ G2G-01   # only these ids

pieces.json is a list of {"id", "format", ...}. girl_to_girl needs "question" and "clip_url";
the_text needs "contact" and "messages" [{"from": "her"|"them", "text"}].

Fonts: SF Pro if SF_DIR points at a folder with SF-Pro-Text-Bold.otf, SF-Pro-Display-Semibold.otf
and SF-Pro-Display-Regular.otf (not in this repo, licence), otherwise Inter.
"""
import json
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
SF_DIR = os.environ.get("SF_DIR", "")
INTER = "/usr/share/fonts/opentype/inter"


def font(kind, size):
    sf = {"bold": "SF-Pro-Text-Bold.otf", "semibold": "SF-Pro-Display-Semibold.otf", "regular": "SF-Pro-Display-Regular.otf"}[kind]
    inter = {"bold": "Inter-Bold.otf", "semibold": "Inter-SemiBold.otf", "regular": "Inter-Regular.otf"}[kind]
    for p in (os.path.join(SF_DIR, sf) if SF_DIR else "", os.path.join(INTER, inter)):
        if p and os.path.exists(p):
            return ImageFont.truetype(p, size)
    raise FileNotFoundError("no font for " + kind)


def wrap(d, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if d.textlength(t, font=fnt) <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr[-800:])


# ---------------------------------------------------------------- girl to girl
YELLOW = (255, 214, 10)


def question_layer(text):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    size = 84
    while size > 52:
        fnt = font("bold", size)
        lines = wrap(d, text, fnt, 900)
        lh = int(size * 1.22)
        if len(lines) * lh <= 640:
            break
        size -= 4
    total = len(lines) * lh
    # below her face (this week's winners all show her face): block centred at 62% of the height
    y = min(int(H * 0.62) - total // 2, H - 470 - total)
    stroke = max(4, size // 14)
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    for i, ln in enumerate(lines):
        x = (W - d.textlength(ln, font=fnt)) / 2
        sd.text((x + 4, y + i * lh + 6), ln, font=fnt, fill=(0, 0, 0, 150), stroke_width=stroke, stroke_fill=(0, 0, 0, 150))
    img = Image.alpha_composite(img, shadow.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(img)
    for i, ln in enumerate(lines):
        x = (W - d.textlength(ln, font=fnt)) / 2
        d.text((x, y + i * lh), ln, font=fnt, fill=YELLOW + (255,), stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
    return img


def render_g2g(piece, dst, length=8.0):
    with tempfile.TemporaryDirectory() as tmp:
        ov = os.path.join(tmp, "q.png")
        question_layer(piece["question"]).save(ov)
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", piece["clip_url"], "-i", ov,
             "-filter_complex",
             f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,"
             "eq=brightness=-0.10:saturation=0.85[bg];[bg][1:v]overlay=0:0[v]",
             "-map", "[v]", "-t", str(length), "-an", "-c:v", "libx264", "-preset", "veryfast",
             "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", dst])


# ---------------------------------------------------------------- the text
BLUE, GREY, BG = (10, 132, 255), (38, 38, 40), (0, 0, 0)
BUB_MAX, PAD_X, PAD_Y, GAP, MARGIN = 800, 40, 26, 16, 36


def bubble_size(d, text, fnt):
    lines = wrap(d, text, fnt, BUB_MAX - 2 * PAD_X)
    lh = int(fnt.size * 1.25)
    w = max(d.textlength(l, font=fnt) for l in lines) + 2 * PAD_X
    return lines, int(w), len(lines) * lh + 2 * PAD_Y, lh


def thread_frames(piece):
    """One image per step: header plus the first k messages, the newest at the bottom of the
    visible area, older ones pushed up the way a phone scrolls."""
    fnt = font("regular", 56)
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    msgs = [m for m in piece["messages"] if str(m.get("text", "")).strip()]
    sized = [(m, *bubble_size(probe, m["text"], fnt)) for m in msgs]
    frames = []
    for k in range(1, len(sized) + 1):
        img = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(img)
        # messages, bottom aligned above the input bar
        shown = sized[:k]
        heights = [h for (_, _, _, h, _) in shown]
        bottom = H - 300
        total = sum(heights) + GAP * (len(shown) - 1)
        y = max(440, bottom - total)
        if bottom - total < 440:  # too many to fit: keep the newest, drop the oldest off the top
            y = bottom - total
        prev_from = None
        for (m, lines, w, h, lh) in shown:
            mine = m["from"] == "her"
            x = W - MARGIN - w if mine else MARGIN
            if y + h > 420:
                d.rounded_rectangle((x, y, x + w, y + h), radius=52, fill=BLUE if mine else GREY)
                for i, ln in enumerate(lines):
                    d.text((x + PAD_X, y + PAD_Y + i * lh - 4), ln, font=fnt, fill=(255, 255, 255))
            y += h + GAP
            prev_from = m["from"]
        if shown[-1][0]["from"] == "her" and k == len(sized):
            f_small = font("regular", 28)
            d.text((W - MARGIN - d.textlength("Delivered", font=f_small), y - 4), "Delivered", font=f_small, fill=(142, 142, 147))
        d.rectangle((0, 0, W, 402), fill=BG)
        # header: avatar circle, name, a thin rule
        cx, cy = W // 2, 230
        d.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill=(99, 99, 102))
        ini = (piece["contact"].strip()[:1] or "?").upper()
        f_ini = font("semibold", 64)
        d.text((cx - d.textlength(ini, font=f_ini) / 2, cy - 40), ini, font=f_ini, fill=(255, 255, 255))
        f_name = font("regular", 36)
        name = piece["contact"] + "  \u203a"
        d.text((cx - d.textlength(name, font=f_name) / 2, cy + 80), name, font=f_name, fill=(235, 235, 245))
        d.line((0, 400, W, 400), fill=(38, 38, 40), width=2)
        # input bar
        d.rounded_rectangle((140, H - 190, W - 40, H - 110), radius=40, outline=(58, 58, 60), width=3)
        d.text((180, H - 172), "iMessage", font=font("regular", 34), fill=(99, 99, 102))
        d.ellipse((36, H - 186, 108, H - 114), fill=(44, 44, 46))
        d.text((58, H - 180), "+", font=font("regular", 48), fill=(174, 174, 178))
        frames.append(img)
    return frames


def render_text(piece, dst, first=0.6, step=1.5, hold=3.2):
    frames = thread_frames(piece)
    with tempfile.TemporaryDirectory() as tmp:
        lst = os.path.join(tmp, "list.txt")
        with open(lst, "w") as f:
            black = os.path.join(tmp, "f000.png")
            Image.new("RGB", (W, H), BG).save(black)
            # the header shows first, alone, for a moment
            head = frames[0].copy()
            ImageDraw.Draw(head).rectangle((0, 420, W, H - 260), fill=BG)
            hp = os.path.join(tmp, "head.png"); head.save(hp)
            f.write(f"file '{hp}'\nduration {first}\n")
            for i, fr in enumerate(frames):
                p = os.path.join(tmp, f"f{i + 1:03d}.png"); fr.save(p)
                f.write(f"file '{p}'\nduration {hold if i == len(frames) - 1 else step}\n")
            f.write(f"file '{p}'\n")
        run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
             "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
             "-movflags", "+faststart", "-an", dst])


def main():
    pieces = json.load(open(sys.argv[1]))
    out = sys.argv[2]
    only = set(sys.argv[3:])
    os.makedirs(out, exist_ok=True)
    bad = 0
    for p in pieces:
        if only and p["id"] not in only:
            continue
        dst = os.path.join(out, p["id"] + ".mp4")
        try:
            (render_g2g if p["format"] == "girl_to_girl" else render_text)(p, dst)
            print("rendered", p["id"], dst)
        except Exception as e:
            bad += 1
            print("FAILED", p["id"], e, file=sys.stderr)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
