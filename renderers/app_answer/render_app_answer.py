"""App Answer carousel renderer (content type app_answer_carousel, Character 6).

Two slides, 1080 x 1920.

  1  a plain photo with one line in quotation marks: a thing people keep saying to her
  2  a screenshot of her app (My doses) with her one to three word answer on it

Slide 2 comes as a picture for every piece, and for some pieces also as a short video
(a phone screen recording look): the app's first screens slide past, then her doses screen,
then the answer lands. A piece gets the video when its screen is "onboarding", when it has
"video": true, or by the --video-share chance. Each video piece gets three files:
  slide_02.jpg   the last frame, so the plain two picture post always exists
  slide_02.mp4   the app video alone (Instagram can mix pictures and video in one post)
  full.mp4       the remark photo held, then the app video, as one clip (TikTok picture
                 posts cannot hold a video, so TikTok gets this one)

THE SCAN SHOT (screen "scan", the main one now). Slide 2 is the app's scan screen: the outline
figure with her starting answers pinned around it (age, weight, height, BMI, weekly shot), and
her line typed across it at a slant, for example "60lbs lighter and freeee!". The figure is
assets/scan_figure.jpg, taken from the app design; fonts/ holds Jost and Playfair, which the
design uses.

SWAPPING IN REAL SCREENS. The app screens are drawn here in the app's own colours so the
numbers can change per post. They are stand-ins. To use real exports, pass --screens with a
JSON file: {"welcome": "url or path", "word": "...", "options": "...", "my_doses": "..."}.
Any screen named there is used as it is (1080 x 1920); the rest are still drawn. With a real
my_doses picture the numbers on it are fixed, so set "answer_y": {"doses": 1300, ...} too.

Which part of the screen the answer points at:
  doses     the list of logged doses and the week count
  feeling   "How are you feeling?" with one choice selected
  reminder  the reminder row (Fridays at 8:00 AM)
  left      doses left and the Reorder button
The answer gets its own clear band right under (for the reminder, right above) that part, so
it never covers the numbers it is pointing at.

Run:
  python render_app_answer.py --pieces pieces.json --photos photos.json \
      --extras extras.json --out out/ [--upload] [AA-001 AA-004]

  pieces.json  [{"content_id", "remark", "screen", "value", "answer"}]
  photos.json  rows of carousel_images for Character 6 (image_url, image_type, has_subject, content, framing)
  extras.json  [{"image_url", "kind": "nature" | "food"}]  photos with no person in them

With --upload it needs RENDER_UPLOAD_TOKEN and the shared uploader (up.py) on the path.
Nothing here holds a key.
"""
import argparse
import datetime as dt
import shutil
import subprocess
import hashlib
import io
import json
import os
import random
import sys

import requests
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from common import slide_text as ST  # noqa: E402

W, H = 1080, 1920
BUCKET = "rich-life-images"
UPLOAD_PREFIX = "app-answer/renders"
CACHE = os.path.expanduser("~/.cache/app_answer")

# the app's colours (PM Application canvas as of 2026-12-28: blue, Playfair headings, Jost text).
# PURPLE and PERI keep their old names; they are the app's main blue and its light blue now.
PURPLE, PERI, SKY, INK = (15, 86, 166), (201, 223, 246), (236, 244, 254), (31, 45, 61)
MUTED, WHITE, LINE = (125, 146, 170), (255, 255, 255), (220, 229, 239)
BLUE_TOP, BLUE_END = (42, 114, 194), (13, 78, 152)
FONTS = os.path.join(HERE, "fonts")
SCAN_FIGURE = os.path.join(HERE, "assets", "scan_figure.jpg")
START_LB, HEIGHT_IN = 200, 65          # where she started, and 5 ft 5 in

NOT_ALONE = ("friend", "two women", "two-person", "another", "a man", "man's", "family", "group",
             "husband", "bridal", "kids", "daughter", "son ")
EXTRA_CHANCE = 0.55          # how often slide 1 is a photo with no person in it
REMARK_PX, ANSWER_PX = 64, 92


def seeded(key):
    return random.Random(int(hashlib.sha1(str(key).encode()).hexdigest()[:8], 16))


def load(url):
    os.makedirs(CACHE, exist_ok=True)
    p = os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest() + ".img")
    if not os.path.exists(p):
        r = requests.get(url, timeout=120)
        r.raise_for_status()
        with open(p, "wb") as fh:
            fh.write(r.content)
    return ImageOps.exif_transpose(Image.open(p)).convert("RGB")


def cover(img):
    return ImageOps.fit(img, (W, H), Image.LANCZOS, centering=(0.5, 0.4))


def build_pools(photos, extras):
    def ok(p):
        text = f"{p.get('content') or ''} {p.get('framing') or ''}".lower()
        return (p.get("image_url") and p.get("has_subject") and p.get("image_type") == "After"
                and "story-basis" in p["image_url"] and not any(w in text for w in NOT_ALONE))
    return {"her": [p["image_url"] for p in photos if ok(p)],
            "extra": [e["image_url"] for e in extras if e.get("image_url")]}


def pick_photo(cid, pools, used):
    rnd = seeded(cid)
    pool = pools["extra"] if (rnd.random() < EXTRA_CHANCE and pools["extra"]) else pools["her"]
    fresh = [u for u in pool if u not in used] or pool
    url = rnd.choice(fresh)
    used.add(url)
    return url


# ---------------------------------------------------------------- slide 1
def slide_remark(photo_url, remark, cid):
    img = cover(load(photo_url))
    d = ImageDraw.Draw(img)
    f = ST.font("SemiBold", REMARK_PX)
    lines = ST.wrap(d, "\u201c" + remark.strip().strip('"\u201c\u201d') + "\u201d", f, 860)
    step = round(REMARK_PX * 1.22)
    top = seeded(cid + "y").randint(560, 820)
    ST.draw_lines(img, lines, f, top, step)
    return img


# ---------------------------------------------------------------- slide 2
def rr(d, box, r, fill, outline=None, width=0):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def last_friday(today):
    return today - dt.timedelta(days=(today.weekday() - 4) % 7)


def draw_app(screen, value, today, cid):
    """The My doses screen. Returns the image and the y the answer should sit at."""
    rnd = seeded(cid + "app")
    img = Image.new("RGB", (W, H), SKY)
    d = ImageDraw.Draw(img)
    F = ST.font
    fri = last_friday(today)
    week = int(value) if screen == "doses" and str(value).isdigit() else rnd.randint(11, 24)
    left = int(value) if screen == "left" and str(value).isdigit() else rnd.randint(2, 4)
    feel = value if screen == "feeling" and value in ("Great", "Good", "Okay", "Rough") else "Good"
    mins = [rnd.choice((2, 5, 8, 12, 20)) for _ in range(4)]

    # status bar and title
    d.text((64, 44), "9:41", font=F("SemiBold", 36), fill=INK)
    for i in range(4):
        d.rounded_rectangle((880 + i * 16, 74 - 8 - i * 6, 890 + i * 16, 74), radius=3, fill=INK)
    rr(d, (960, 48, 1016, 76), 8, None, INK, 3)
    d.rectangle((966, 54, 1002, 70), fill=INK)
    d.text((64, 150), "My doses", font=F("Bold", 76), fill=INK)

    GAP, ZONE = 40, 150          # space between sections; the answer's own band
    zone_after = {"left": "card", "feeling": "feeling", "doses": "recent", "reminder": "recent"}.get(screen, "recent")
    where = None

    # top card: this week's dose
    y = 280
    rr(d, (48, y, 1032, y + 360), 44, PURPLE)
    d.text((96, y + 42), "Semaglutide, weekly shot", font=F("Medium", 36), fill=PERI)
    d.text((96, y + 98), "Dose logged", font=F("Bold", 68), fill=WHITE)
    d.text((96, y + 188), f"Today \u00b7 {fri:%A, %b} {fri.day}", font=F("Regular", 36), fill=PERI)
    d.text((96, y + 236), f"Logged today at 8:{mins[0]:02d} AM", font=F("Regular", 36), fill=PERI)
    d.ellipse((880, y + 40, 984, y + 144), fill=WHITE)
    d.line((908, y + 94, 926, y + 114, 958, y + 72), fill=PURPLE, width=10, joint="curve")
    d.line((96, y + 296, 984, y + 296), fill=(126, 78, 190), width=2)
    d.text((96, y + 308), f"{left} dose{'s' if left != 1 else ''} left", font=F("SemiBold", 34), fill=WHITE)
    tw = d.textlength("Reorder", font=F("SemiBold", 32))
    rr(d, (984 - tw - 56, y + 304, 984, y + 350), 23, WHITE)
    d.text((984 - tw - 28, y + 308), "Reorder", font=F("SemiBold", 32), fill=PURPLE)
    y += 360
    if zone_after == "card":
        where, y = y + 22, y + ZONE
    y += GAP

    # feeling
    d.text((64, y), "This week", font=F("Bold", 44), fill=INK)
    y += 68
    rr(d, (48, y, 1032, y + 216), 40, WHITE)
    d.text((96, y + 34), "How are you feeling?", font=F("SemiBold", 38), fill=INK)
    x = 96
    for name in ("Great", "Good", "Okay", "Rough"):
        w = d.textlength(name, font=F("SemiBold", 34)) + 72
        on = name == feel
        rr(d, (x, y + 106, x + w, y + 178), 36, PURPLE if on else SKY)
        d.text((x + 36, y + 120), name, font=F("SemiBold", 34), fill=WHITE if on else INK)
        x += w + 20
    y += 216
    if zone_after == "feeling":
        where, y = y + 22, y + ZONE
    y += GAP

    # recent doses
    d.text((64, y), "Recent doses", font=F("Bold", 44), fill=INK)
    wk = f"Week {week}"
    ww = d.textlength(wk, font=F("SemiBold", 32)) + 48
    rr(d, (1032 - ww, y, 1032, y + 54), 27, PERI)
    d.text((1032 - ww + 24, y + 8), wk, font=F("SemiBold", 32), fill=PURPLE)
    y += 72
    rr(d, (48, y, 1032, y + 300), 40, WHITE)
    for i in range(3):
        ry = y + i * 100
        day = fri - dt.timedelta(days=7 * i)
        d.ellipse((96, ry + 30, 136, ry + 70), fill=PURPLE)
        d.line((106, ry + 51, 113, ry + 59, 126, ry + 42), fill=WHITE, width=5, joint="curve")
        d.text((164, ry + 28), f"{day:%A, %b} {day.day}", font=F("Medium", 36), fill=INK)
        t = f"8:{mins[i]:02d} AM"
        d.text((984 - d.textlength(t, font=F("Regular", 34)), ry + 30), t, font=F("Regular", 34), fill=MUTED)
        if i < 2:
            d.line((96, ry + 100, 984, ry + 100), fill=LINE, width=2)
    y += 300
    if zone_after == "recent":
        where, y = y + 22, y + ZONE
    y += GAP

    # reminder
    rr(d, (48, y, 1032, y + 144), 40, WHITE)
    d.text((96, y + 24), "Reminder", font=F("Regular", 32), fill=MUTED)
    d.text((96, y + 68), "Fridays at 8:00 AM", font=F("SemiBold", 40), fill=INK)
    rr(d, (872, y + 42, 984, y + 102), 30, PURPLE)
    d.ellipse((930, y + 48, 978, y + 96), fill=WHITE)

    # tab bar
    d.rectangle((0, 1740, W, H), fill=WHITE)
    d.line((0, 1740, W, 1740), fill=LINE, width=2)
    for i, name in enumerate(("Home", "Shop", "My doses")):
        cx = 180 + i * 360
        on = name == "My doses"
        d.ellipse((cx - 22, 1772, cx + 22, 1816), fill=PURPLE if on else None, outline=PURPLE if on else MUTED, width=4)
        f = F("SemiBold" if on else "Regular", 28)
        d.text((cx - d.textlength(name, font=f) / 2, 1830), name, font=f, fill=PURPLE if on else MUTED)
    return img, where


def status_bar(d):
    d.text((64, 44), "9:41", font=ST.font("SemiBold", 36), fill=INK)
    for i in range(4):
        d.rounded_rectangle((880 + i * 16, 74 - 8 - i * 6, 890 + i * 16, 74), radius=3, fill=INK)
    rr(d, (960, 48, 1016, 76), 8, None, INK, 3)
    d.rectangle((966, 54, 1002, 70), fill=INK)


def button(d, y, label):
    rr(d, (64, y, 1016, y + 132), 66, PURPLE)
    f = ST.font("SemiBold", 44)
    d.text((540 - d.textlength(label, font=f) / 2, y + 38), label, font=f, fill=WHITE)


def draw_welcome():
    img = Image.new("RGB", (W, H), SKY)
    d = ImageDraw.Draw(img)
    status_bar(d)
    d.text((64, 170), "Welcome", font=ST.font("Medium", 38), fill=MUTED)
    rr(d, (48, 260, 1032, 1180), 56, PERI)
    y = 360
    for line, col in (("You\u2019ve tried", INK), ("the diets.", PURPLE), ("The shakes.", PURPLE), ("The apps.", PURPLE)):
        d.text((104, y), line, font=ST.font("Bold", 112), fill=col)
        y += 150
    y = 1250
    for line in ("This time, start with what fits you.", "A few short questions, then up to", "3 options with real monthly prices."):
        d.text((64, y), line, font=ST.font("Regular", 44), fill=INK)
        y += 62
    button(d, 1560, "Find my options")
    return img


WORDS = ("Strong", "Calm", "Confident", "Myself", "Free", "Joy", "Energy", "Proud", "Glow", "Rested",
         "Peace", "Steady", "Hope", "Brave", "Light", "Active", "Ready", "Ease", "Alive", "Happy")


def draw_word(picked):
    img = Image.new("RGB", (W, H), SKY)
    d = ImageDraw.Draw(img)
    status_bar(d)
    d.text((64, 150), "Back", font=ST.font("Medium", 38), fill=PURPLE)
    d.text((64, 270), "What does losing", font=ST.font("Bold", 84), fill=INK)
    d.text((64, 370), "weight mean to you?", font=ST.font("Bold", 84), fill=INK)
    x, y, f = 64, 560, ST.font("SemiBold", 46)
    for wd in WORDS:
        w = d.textlength(wd, font=f) + 96
        if x + w > 1016:
            x, y = 64, y + 136
        on = wd == picked
        rr(d, (x, y, x + w, y + 104), 52, PURPLE if on else WHITE)
        d.text((x + 48, y + 24), wd, font=f, fill=WHITE if on else INK)
        x += w + 24
    button(d, 1560, "Next")
    return img


def draw_options():
    img = Image.new("RGB", (W, H), SKY)
    d = ImageDraw.Draw(img)
    status_bar(d)
    d.text((64, 150), "Results", font=ST.font("Medium", 38), fill=MUTED)
    d.text((64, 250), "3 options that fit", font=ST.font("Bold", 84), fill=INK)
    d.text((64, 350), "your answers", font=ST.font("Bold", 84), fill=INK)
    d.text((64, 480), "A doctor makes the final call.", font=ST.font("Regular", 40), fill=MUTED)
    y = 590
    for i, (name, kind) in enumerate((("Weekly shot", "Lowest first-year cost"), ("Weekly shot", "More that fit"), ("Daily pill", "Once a day"))):
        top = i == 0
        rr(d, (48, y, 1032, y + 300), 44, PURPLE if top else WHITE)
        d.text((96, y + 44), kind, font=ST.font("Medium", 34), fill=PERI if top else MUTED)
        d.text((96, y + 100), name, font=ST.font("Bold", 64), fill=WHITE if top else INK)
        d.text((96, y + 196), "See monthly price", font=ST.font("Regular", 38), fill=PERI if top else MUTED)
        rr(d, (792, y + 180, 984, y + 250), 35, WHITE if top else PURPLE)
        d.text((838, y + 192), "Open", font=ST.font("SemiBold", 36), fill=PURPLE if top else WHITE)
        y += 332
    return img


def app_font(family, size, weight):
    """Jost (text) or Playfair (headings), the fonts the app design uses."""
    f = ImageFont.truetype(os.path.join(FONTS, family + ".ttf"), size)
    try:
        f.set_variation_by_axes([weight] if family == "Jost" else [120, 100, weight])
    except Exception:
        pass
    return f


def chip(img, x, y, label, value, right=False):
    """One of the scan screen's blue tags. x is its left edge, or its right edge when right=True."""
    d = ImageDraw.Draw(img)
    fl, fv = app_font("Jost", 30, 400), app_font("Jost", 52, 500)
    w = int(max(d.textlength(label.upper(), font=fl) + 8, d.textlength(value, font=fv)) + 72)
    h = 134
    if right:
        x -= w
    grad = Image.new("RGB", (w, h))
    gd = ImageDraw.Draw(grad)
    for i in range(h):
        t = i / (h - 1)
        a, b2, u = (BLUE_TOP, PURPLE, t / 0.62) if t < 0.62 else (PURPLE, BLUE_END, (t - 0.62) / 0.38)
        gd.line((0, i, w, i), fill=tuple(round(a[k] + (b2[k] - a[k]) * u) for k in range(3)))
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius=9, fill=255)
    img.paste(grad, (int(x), int(y)), mask)
    d.text((x + 36, y + 20), label.upper(), font=fl, fill=(226, 238, 251))
    d.text((x + 36, y + 58), value, font=fv, fill=WHITE)


def draw_scan(screens=None, weight=START_LB):
    """The app's scan screen ("Reading your answers"): the outline figure with her answers pinned around it."""
    real = real_screen(screens, "scan")
    if real is not None:
        return real
    img = Image.new("RGB", (W, H), SKY)
    src = (screens or {}).get("scan_figure") or SCAN_FIGURE
    fig = load(src) if str(src).startswith("http") else Image.open(src).convert("RGB")
    fw = 980
    fh = round(fig.height * fw / fig.width)
    fig = fig.resize((fw, fh), Image.LANCZOS)
    edge = Image.new("L", (fw, fh), 255)                      # soften the picture's edges into the screen colour
    ed = ImageDraw.Draw(edge)
    for i in range(70):
        v = round(255 * i / 70)
        ed.rectangle((i, i, fw - 1 - i, fh - 1 - i), outline=v)
    img.paste(fig, ((W - fw) // 2, 200), edge)
    d = ImageDraw.Draw(img)
    fh1 = app_font("Playfair", 92, 500)
    for i, line in enumerate(("READING YOUR", "ANSWERS")):
        d.text((W / 2 - d.textlength(line, font=fh1) / 2, 92 + i * 98), line, font=fh1, fill=INK)
    bmi = weight * 703 / (HEIGHT_IN * HEIGHT_IN)
    chip(img, 44, 500, "Age", "40 to 49")
    chip(img, 44, 782, "Weight", f"{weight} lb")
    chip(img, 44, 1450, "Prefers", "Weekly shot")
    chip(img, W - 44, 622, "Height", "5 ft 5 in", right=True)
    chip(img, W - 44, 872, "BMI", f"{bmi:.1f}", right=True)
    return img


def tilted(img, text, cid, y=1225):
    """Her line across the screen at a slant, like text she typed over a screenshot."""
    rnd = seeded(cid + "tilt")
    angle = rnd.choice((-9, -8, -7, -6, 6, 7, 8))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    size = 104
    while True:
        f = ST.font("Bold", size)
        lines = ST.wrap(d, text, f, 900)
        if len(lines) <= 2 or size <= 72:
            break
        size -= 6
    step = round(size * 1.16)
    ST.draw_lines(layer, lines, f, H // 2 - step * len(lines) // 2, step)
    layer = layer.rotate(angle, resample=Image.BICUBIC, center=(W // 2, H // 2))
    out = img.convert("RGBA")
    out.alpha_composite(layer, (0, y - H // 2))
    return out.convert("RGB")


def real_screen(screens, name):
    """A real export for this screen when --screens names one, else None."""
    src = (screens or {}).get(name)
    if not src:
        return None
    im = load(src) if str(src).startswith("http") else ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    return ImageOps.fit(im, (W, H), Image.LANCZOS)


def put_answer(img, text, y):
    img = img.copy()
    d = ImageDraw.Draw(img)
    size = ANSWER_PX
    while size > 56 and ST.measure(d, text, ST.font("Bold", size)) > 940:   # keep it on one line, inside its band
        size -= 4
    ST.draw_lines(img, [text], ST.font("Bold", size), y + (ANSWER_PX - size) // 2, size)
    return img


def app_frames(piece, today, screens=None):
    """(the doses screen without the answer, the same with it, the onboarding screens before it)."""
    cid, screen = piece["content_id"], piece.get("screen")
    if screen == "scan":
        base = draw_scan(screens)
        return base, tilted(base, piece["answer"].strip(), cid), []
    zone = "doses" if screen == "onboarding" else screen
    real = real_screen(screens, "my_doses")
    if real is not None:
        base, y = real, int(((screens or {}).get("answer_y") or {}).get(zone, 1300))
    else:
        base, y = draw_app(zone, str(piece.get("value") or ""), today, cid)
    final = put_answer(base, piece["answer"].strip(), y)
    lead = []
    if screen == "onboarding":
        word = seeded(cid + "word").choice(("Free", "Calm", "Myself", "Ready", "Steady", "Proud"))
        lead = [real_screen(screens, "welcome") or draw_welcome(),
                real_screen(screens, "word") or draw_word(word),
                real_screen(screens, "options") or draw_options()]
    return base, final, lead


def ffmpeg(args):
    subprocess.run([shutil.which("ffmpeg") or "ffmpeg", "-v", "error", "-y"] + args, check=True)


def make_video(stills, dst, tmp):
    """stills: [(image, seconds, how it arrives)], how = "cut" | "slide" | "pop". One 30 fps clip, silent track."""
    os.makedirs(tmp, exist_ok=True)
    ins, T = [], 0.3
    for i, (im, secs, _) in enumerate(stills):
        f = os.path.join(tmp, f"s{i}.png")
        im.save(f)
        ins += ["-loop", "1", "-t", f"{secs + T:.2f}", "-i", f]
    parts = [f"[{i}:v]fps=30,format=yuv420p,setsar=1[v{i}]" for i in range(len(stills))]
    cur, at = "v0", stills[0][1]
    for i in range(1, len(stills)):
        how = stills[i][2]
        tr, d = {"slide": ("slideleft", T), "pop": ("fade", 0.12), "cut": ("fade", 0.05)}[how]
        parts.append(f"[{cur}][v{i}]xfade=transition={tr}:duration={d}:offset={at - d:.2f}[x{i}]")
        cur, at = f"x{i}", at + stills[i][1]
    n = len(stills)
    ffmpeg(ins + ["-f", "lavfi", "-t", f"{at:.2f}", "-i", "anullsrc=r=44100:cl=stereo",
                  "-filter_complex", ";".join(parts), "-map", f"[{cur}]", "-map", f"{n}:a", "-t", f"{at:.2f}",
                  "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30",
                  "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", dst])
    return at


def wants_video(piece, share):
    if piece.get("screen") == "onboarding" or piece.get("video"):
        return True
    return seeded(piece["content_id"] + "video").random() < share


def slide_app(piece, today, screens=None):
    return app_frames(piece, today, screens)[1]


# ---------------------------------------------------------------- run
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pieces", required=True)
    ap.add_argument("--photos", required=True)
    ap.add_argument("--extras", required=True)
    ap.add_argument("--out", default="out")
    ap.add_argument("--upload", action="store_true")
    ap.add_argument("--date", help="YYYY-MM-DD shown in the app; default today")
    ap.add_argument("--screens", help="JSON file naming real app screen exports to use instead of the drawn ones")
    ap.add_argument("--video-share", type=float, default=0.25, help="chance a non onboarding piece also gets the app video")
    ap.add_argument("ids", nargs="*")
    a = ap.parse_args()
    pieces = json.load(open(a.pieces))
    if a.ids:
        pieces = [p for p in pieces if p["content_id"] in a.ids]
    pools = build_pools(json.load(open(a.photos)), json.load(open(a.extras)))
    today = dt.date.fromisoformat(a.date) if a.date else dt.date.today()
    os.makedirs(a.out, exist_ok=True)
    if a.upload:
        import up
    screens = json.load(open(a.screens)) if a.screens else None
    used, result = set(), []
    for p in pieces:
        cid = p["content_id"]
        photo = pick_photo(cid, pools, used)
        first = slide_remark(photo, p["remark"], cid)
        base, final, lead = app_frames(p, today, screens)
        files = {"slide_01.jpg": first, "slide_02.jpg": final}
        local = {}
        for name, im in files.items():
            local[name] = os.path.join(a.out, f"{cid}_{name}")
            im.save(local[name], quality=92)
        if wants_video(p, a.video_share):
            tmp = os.path.join(a.out, "_tmp", cid)
            app = [(im, 1.5, "slide" if i else "cut") for i, im in enumerate(lead)]
            app += [(base, 1.1, "slide" if lead else "cut"), (final, 3.2, "pop")]
            local["slide_02.mp4"] = os.path.join(a.out, f"{cid}_slide_02.mp4")
            make_video(app, local["slide_02.mp4"], tmp)
            local["full.mp4"] = os.path.join(a.out, f"{cid}_full.mp4")
            app[0] = (app[0][0], app[0][1], "cut")
            make_video([(first, 2.6, "cut")] + app, local["full.mp4"], tmp)
            shutil.rmtree(tmp, ignore_errors=True)
        urls = {}
        if a.upload:
            for name, path in local.items():
                urls[name] = up.upload(path, BUCKET, f"{UPLOAD_PREFIX}/{cid}/{name}")
        result.append(dict(content_id=cid, photo=photo, files=sorted(local), urls=urls))
        print("rendered", cid, p.get("screen"), "video" if "full.mp4" in local else "pictures", "|", p["remark"], "->", p["answer"], flush=True)
    json.dump(result, open(os.path.join(a.out, "result.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
