"""App Answer carousel renderer (content type app_answer_carousel, Character 6).

Two slides, 1080 x 1920.

  1  a plain photo with one line in quotation marks: a thing people keep saying to her
  2  a screenshot of her app (My doses) with her one to three word answer on it

The app screen is drawn here in the app's own colours (royal purple, periwinkle, sky), so
the numbers on it can change per post. It is a stand-in for real screen exports: when the
designer exports the real "My doses" screen, swap draw_app() for those files.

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
import hashlib
import io
import json
import os
import random
import sys

import requests
from PIL import Image, ImageDraw, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from common import slide_text as ST  # noqa: E402

W, H = 1080, 1920
BUCKET = "rich-life-images"
UPLOAD_PREFIX = "app-answer/renders"
CACHE = os.path.expanduser("~/.cache/app_answer")

# the app's colours (PM Application redesign, Dec 2026)
PURPLE, PERI, SKY, INK = (92, 36, 165), (207, 211, 247), (236, 244, 254), (47, 38, 62)
MUTED, WHITE, LINE = (122, 114, 140), (255, 255, 255), (228, 232, 246)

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


def slide_app(piece, today):
    img, y = draw_app(piece.get("screen"), str(piece.get("value") or ""), today, piece["content_id"])
    d = ImageDraw.Draw(img)
    text, size = piece["answer"].strip(), ANSWER_PX
    while size > 56 and ST.measure(d, text, ST.font("Bold", size)) > 940:   # keep it on one line, inside its band
        size -= 4
    f = ST.font("Bold", size)
    ST.draw_lines(img, [text], f, y + (ANSWER_PX - size) // 2, size)
    return img


# ---------------------------------------------------------------- run
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pieces", required=True)
    ap.add_argument("--photos", required=True)
    ap.add_argument("--extras", required=True)
    ap.add_argument("--out", default="out")
    ap.add_argument("--upload", action="store_true")
    ap.add_argument("--date", help="YYYY-MM-DD shown in the app; default today")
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
    used, result = set(), []
    for p in pieces:
        cid = p["content_id"]
        photo = pick_photo(cid, pools, used)
        slides = [slide_remark(photo, p["remark"], cid), slide_app(p, today)]
        urls = []
        for i, im in enumerate(slides, 1):
            local = os.path.join(a.out, f"{cid}_slide_{i:02d}.jpg")
            im.save(local, quality=92)
            if a.upload:
                urls.append(up.upload(local, BUCKET, f"{UPLOAD_PREFIX}/{cid}/slide_{i:02d}.jpg"))
        result.append(dict(content_id=cid, photo=photo, slides=urls))
        print("rendered", cid, p.get("screen"), "|", p["remark"], "->", p["answer"], flush=True)
    json.dump(result, open(os.path.join(a.out, "result.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
