"""Story Wall rendition: before_after_flash (Garreth, 2026-11-28).

Puts two photos of Character 6 (before, after) on the rendered Story Wall video for a brief flash,
placed naturally: the bare photos, no border, side by side with a gap between them, each a couple
of degrees off straight and not quite level (Garreth, 2026-11-28: no white border, keep them separate).
Usage: python3 flash.py <in.mp4> <before.jpg> <after.jpg> <out.mp4> [start_s] [length_s]
"""
import sys, subprocess
from PIL import Image, ImageFilter
import imageio_ffmpeg

W, H = 1080, 1920

def print_of(path, width=410, ratio=1.25):
    im = Image.open(path).convert("RGB")
    w, h = im.size
    if h / w > ratio:  # tall photo: crop to 4:5, keep the top (her face)
        nh = int(w * ratio); top = int((h - nh) * 0.25); im = im.crop((0, top, w, top + nh))
    im = im.resize((width, int(width * im.size[1] / im.size[0])), Image.LANCZOS)
    return im.convert("RGBA")

def place(canvas, card, cx, cy, angle):
    rot = card.rotate(angle, resample=Image.BICUBIC, expand=True)
    shadow = Image.new("RGBA", rot.size, (0, 0, 0, 0))
    shadow.putalpha(rot.split()[3].point(lambda a: int(a * 0.25)))
    shadow = shadow.filter(ImageFilter.GaussianBlur(14))
    x, y = int(cx - rot.size[0] / 2), int(cy - rot.size[1] / 2)
    canvas.alpha_composite(shadow, (x + 10, y + 16))
    canvas.alpha_composite(rot, (x, y))

def overlay_png(before, after, out_png):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    place(c, print_of(before), 272, 930, 2.0)
    place(c, print_of(after), 808, 955, -1.5)
    c.save(out_png)

if __name__ == "__main__":
    src, before, after, out = sys.argv[1:5]
    start = float(sys.argv[5]) if len(sys.argv) > 5 else 4.3
    length = float(sys.argv[6]) if len(sys.argv) > 6 else 0.7
    png = out[:-4] + "_flash.png"
    overlay_png(before, after, png)
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    end = start + length
    subprocess.run([ff, "-y", "-loglevel", "error", "-i", src, "-i", png, "-filter_complex",
                    f"[0:v][1:v]overlay=0:0:enable='between(t,{start},{end})'[v]", "-map", "[v]", "-an",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out],
                   check=True)
    print("ok", out, f"flash {start}-{end}s")
