"""Whose Side carousel renderer.

Six cards in the Divorce Recovery card look: a photo with white text boxes.

Which photo goes on which card:
  1      cover photo of her
  2 to 4 her "before" photos, with one or two swapped for a nature or food photo
         so the deck is not only pictures of her
  5      her now, the older real-looking set (story-basis After)
  6      her now at full length, same set

Run:
  python render_whose_side.py --decks decks.json --photos photos.json \
      --extras extras.json --out out/ [--upload] [WS-001 WS-004]

  decks.json   [{"content_id": "WS-001", "cards": ["...", six lines]}]
  photos.json  rows of carousel_images for Character 6
               (image_url, image_type, has_subject, content, framing)
  extras.json  [{"image_url": "...", "kind": "nature" | "food"}]
               the pre-assigned photos with no person in them

With --upload it needs RENDER_UPLOAD_TOKEN and the shared uploader (up.py) on
the path. Nothing here holds a key.
"""
import argparse
import json
import os
import random
import re
import sys

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "divorce_recovery"))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import render_divorce_recovery as R  # noqa: E402

STORAGE = "https://qlcmgxgwpzmiebzxflai.supabase.co/storage/v1/object/public/rich-life-images/"
COVERS = STORAGE + "character-6/divorce-recovery-covers/manifest.json"
UPLOAD_PREFIX = "whose-side/renders"

# Photos of her now that do not fit a divorced woman on her own.
NOW_SKIP = ("husband hugs", "bridal shop", "clear blue sky")
FULL_BODY = ("mirror_selfie", "taken_by_family", "taken_by_friend")
# Cards that may carry a nature or food photo. Cards 1, 5 and 6 are always her.
EXTRA_SLOTS = (2, 3, 4)
SECOND_EXTRA_CHANCE = 0.4


def build_pools(photos, extras):
    def alone(p):
        text = f"{p.get('content') or ''} {p.get('framing') or ''}".lower()
        return not any(w in text for w in R.NOT_ALONE)

    her = [p for p in photos if p.get("image_url") and p.get("has_subject") and p.get("framing") != "object"]
    now = [p for p in her if p.get("image_type") == "After" and "story-basis" in p["image_url"]
           and not any(s in (p.get("content") or "") for s in NOW_SKIP)]
    pools = {
        "covers": [c["public_url"] for c in requests.get(COVERS, timeout=30).json()["covers"]],
        # The alone check is for "before" only: it would drop the photos of her now
        # that were taken by family or a friend, which are the full length ones.
        "before": [p["image_url"] for p in her if p.get("image_type") == "Before" and alone(p)],
        "now": [p["image_url"] for p in now],
        "now_full": [p["image_url"] for p in now if p.get("framing") in FULL_BODY],
        "nature": [e["image_url"] for e in extras if e.get("kind") == "nature"],
        "food": [e["image_url"] for e in extras if e.get("kind") == "food"],
    }
    for k, v in pools.items():
        if not v:
            raise SystemExit(f"Photo pool '{k}' is empty.")
    return pools


class Picker:
    """Least-used first, so decks in one batch do not repeat the same photos."""

    def __init__(self, seed):
        self.rng = random.Random(seed)
        self.use = {}

    def pick(self, pool, taken=()):
        cands = [u for u in pool if u not in taken] or list(pool)
        low = min(self.use.get(u, 0) for u in cands)
        u = self.rng.choice([c for c in cands if self.use.get(c, 0) == low])
        self.use[u] = self.use.get(u, 0) + 1
        return u


def pick_deck(cid, pools, picker):
    rng = random.Random("ws-extra-" + cid)
    extra_slots = [rng.choice(EXTRA_SLOTS)]
    if rng.random() < SECOND_EXTRA_CHANCE:
        extra_slots.append(rng.choice([s for s in EXTRA_SLOTS if s != extra_slots[0]]))
    picks, taken = {}, set()

    def take(n, pool):
        picks[n] = picker.pick(pool, taken)
        taken.add(picks[n])

    take(1, pools["covers"])
    for n in EXTRA_SLOTS:
        if n in extra_slots:
            # Alternate nature and food across the batch, nature first.
            kind = "nature" if sum(picker.use.get(u, 0) for u in pools["nature"]) <= \
                sum(picker.use.get(u, 0) for u in pools["food"]) else "food"
            take(n, pools[kind])
        else:
            take(n, pools["before"])
    take(6, pools["now_full"])
    take(5, pools["now"])
    return picks


def render_deck(cid, cards, picks, out_dir):
    out = os.path.join(out_dir, cid)
    os.makedirs(out, exist_ok=True)
    files = []
    for n, text in enumerate(cards, 1):
        text = re.sub(r"^\d+\.\s*", "", text)
        img = R.fit(R.load_image(picks[n]))
        top = R.TOP_SLOT if n == 1 else R.place_text(img, text)
        img = R.draw_block(img, text, top, R.slot_move(cid, n, top))
        path = os.path.join(out, f"slide_{n:02d}.jpg")
        img.convert("RGB").save(path, "JPEG", quality=92)
        files.append(path)
    return files


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--decks", required=True)
    ap.add_argument("--photos", required=True)
    ap.add_argument("--extras", required=True)
    ap.add_argument("--out", default="out")
    ap.add_argument("--upload", action="store_true")
    ap.add_argument("only", nargs="*")
    a = ap.parse_args()

    decks = json.load(open(a.decks))
    pools = build_pools(json.load(open(a.photos)), json.load(open(a.extras)))
    picker = Picker("whose-side")
    results = {}
    for d in decks:
        cid = d["content_id"]
        picks = pick_deck(cid, pools, picker)  # picked for every deck so a rerun of one keeps the same photos
        if a.only and cid not in a.only:
            continue
        files = render_deck(cid, d["cards"], picks, a.out)
        urls = []
        if a.upload:
            import up
            urls = [up.upload(f, "rich-life-images", f"{UPLOAD_PREFIX}/{cid}/{os.path.basename(f)}") for f in files]
        results[cid] = {"picks": {str(k): v for k, v in picks.items()}, "files": files, "urls": urls}
        json.dump(results, open(os.path.join(a.out, "results.json"), "w"), indent=1)
        print(cid, flush=True)


if __name__ == "__main__":
    main()
