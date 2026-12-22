"""Thursday Story video renderer (Character 6 "rest of story in comments" format).

Puts the on-screen part of each story over one of the two Character 6 before clips:
white Inter SemiBold, black outline, soft dark shade, in the wall space above her head,
with the end card on its own last line. Clips are pulled from Supabase storage.

  python3 renderers/thursday_story_video/render_thursday_story.py \
      --stories renderers/thursday_story_video/stories_batch4.json --out <folder> [--only 52828]

Each story row: story_id, clip (teal | glasses | bed), end_card, on_screen, caption, comment.
"""
import argparse, json, os, subprocess, sys, urllib.request, csv, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
from common import slide_text as ST
from PIL import Image, ImageDraw, ImageFilter

BASE = "https://qlcmgxgwpzmiebzxflai.supabase.co/storage/v1/object/public/kitchen-character/character6-before-clips/"
CLIPS = {  # name: (file, bottom of the text zone as a share of the height: just above her hair)
    "teal": ("c6_before_old_teal_lookup_01.mp4", 0.45),
    "glasses": ("c6_before_old_glasses_lookup_01.mp4", 0.33),
    "bed": ("c6_before_old_bed_rollaway_01.mp4", 0.52),
}
W, H, TOP, COL, LINE, SHADE = 1080, 1920, 150, 920, 1.18, 0.28

def clip_path(name, cache):
    f = os.path.join(cache, CLIPS[name][0])
    if not os.path.exists(f):
        os.makedirs(cache, exist_ok=True); urllib.request.urlretrieve(BASE + CLIPS[name][0], f)
    return f

def overlay(text, end, bottom_frac, path):
    dr = ImageDraw.Draw(Image.new("RGB", (W, H))); bottom = int(bottom_frac * H)
    for size in range(68, 38, -2):
        f = ST.font("SemiBold", size)
        lines = ST.wrap(dr, text, f, COL) + ST.wrap(dr, end, f, COL)
        step = round(size * LINE); asc, desc = f.getmetrics()
        height = step * (len(lines) - 1) + asc + desc
        if height <= bottom - TOP: break
    top = TOP + max(0, (bottom - TOP - height) / 2)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    wid = max(ST.measure(dr, l, f) for l in lines); pad = 60
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).rounded_rectangle([(W - wid) / 2 - pad, top - pad, (W + wid) / 2 + pad, top + height + pad], radius=pad, fill=int(255 * SHADE))
    img.putalpha(m.filter(ImageFilter.GaussianBlur(40)))
    ST.draw_lines(img, lines, f, top, step); img.save(path)
    return size, height <= bottom - TOP

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--stories", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--only", nargs="*"); a = ap.parse_args()
    rows = json.load(open(a.stories)); report = []
    cache = os.path.expanduser("~/.cache/thursday_story_clips")   # source clips, downloaded once
    tmp = tempfile.mkdtemp(prefix="thursday_story_")               # overlays stay out of the output folder
    for r in rows:
        if a.only and str(r["story_id"]) not in a.only: continue
        sub = "editor_rejected" if r.get("editor_status") == "rejected" else "ready"
        os.makedirs(os.path.join(a.out, sub), exist_ok=True)
        ov = os.path.join(tmp, f"ov_{r['story_id']}.png")
        size, fits = overlay(r["on_screen"], r["end_card"], CLIPS[r["clip"]][1], ov)
        fn = os.path.join(a.out, sub, f"{r['n']:02d}_{r['story_id']}_{r['clip']}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", clip_path(r["clip"], cache), "-i", ov, "-filter_complex",
                        "[0:v]scale=1080:1920:flags=lanczos[b];[b][1:v]overlay=0:0", "-r", "24", "-c:v", "libx264",
                        "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-an", "-movflags", "+faststart", fn], check=True)
        report.append({**{k: r[k] for k in ("n", "story_id", "clip", "editor_status", "end_card", "on_screen", "caption", "comment")}, "text_px": size, "fits": fits, "file": os.path.relpath(fn, a.out)})
        print(r["n"], r["story_id"], r["clip"], sub, size, "fits" if fits else "TOO LONG", flush=True)
    with open(os.path.join(a.out, "render_report.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(report[0].keys())); w.writeheader(); w.writerows(report)

if __name__ == "__main__":
    main()
