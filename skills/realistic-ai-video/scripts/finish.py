#!/usr/bin/env python3
"""Finish a passed AI video draft so it reads as phone footage. No project needed.

  finish.py post  <in.mp4> <out.mp4> [--trim 0.25] [--zoom 1.04] [--grain 21] [--fps 24] [--size 1080x1920]
  finish.py share <in.mp4> <out.mp4> [--bitrate 17M]

post: plain Lanczos resize (never an AI upscale), small off-centre reframe, the CapCut realism grade
(temp -3, tint 2, saturation -6, exposure -3, contrast 13, highlight -36, shadow 19, fade 7, translated to ffmpeg
and checked by measurement), a 1 px chroma shift, temporal grain last, no sharpening, no audio.
share: a smaller copy that still keeps about three quarters of the grain. Judge grain on this file.
Needs ffmpeg on PATH or the imageio_ffmpeg Python package.
"""
import argparse, shutil, subprocess, sys

CURVE = "0/0.035 0.25/0.275 0.5/0.49 0.75/0.70 1/0.93"   # net tone curve; must stay the LAST tone step
SATURATION = 1.09                                          # the curve removes ~15% colour; nets ~0.93 of raw
GAINS = (0.994, 0.996, 1.006)                              # slightly cooler, slightly magenta


def ffmpeg():
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        sys.exit("ffmpeg not found: install ffmpeg or `pip install imageio-ffmpeg`.")


def post(a):
    W, H = (int(v) for v in a.size.lower().split("x"))
    sw, sh = int(round(W * a.zoom / 2) * 2), int(round(H * a.zoom / 2) * 2)
    mx, my = (sw - W) / 2.0, (sh - H) / 2.0
    ox, oy = min(mx, a.offset_x * W), max(-my, a.offset_y * H)
    vf = [
        "scale=%d:%d:flags=lanczos" % (sw, sh),
        "crop=%d:%d:%.2f:%.2f" % (W, H, mx + ox, my + oy),
        "eq=saturation=%.3f" % SATURATION,
        "colorchannelmixer=rr=%.3f:gg=%.3f:bb=%.3f" % GAINS,
        "curves=all='%s'" % CURVE,
        "rgbashift=rh=1:bh=-1",
        "noise=alls=%d:allf=t+u" % a.grain,
        "fps=%d" % a.fps,
        "format=yuv420p",
    ]
    subprocess.run([ffmpeg(), "-y", "-loglevel", "error", "-ss", str(a.trim), "-i", a.src, "-vf", ",".join(vf),
                    "-an", "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-movflags", "+faststart", a.dst], check=True)
    print("post ->", a.dst)


def share(a):
    n = int(a.bitrate.rstrip("M"))
    subprocess.run([ffmpeg(), "-y", "-loglevel", "error", "-i", a.src, "-an", "-c:v", "libx264", "-preset", "slow",
                    "-b:v", a.bitrate, "-maxrate", "%dM" % (n + 3), "-bufsize", "%dM" % (n * 2), "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", a.dst], check=True)
    print("share ->", a.dst)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("post"); p.add_argument("src"); p.add_argument("dst")
    p.add_argument("--trim", type=float, default=0.25); p.add_argument("--zoom", type=float, default=1.04)
    p.add_argument("--offset-x", dest="offset_x", type=float, default=0.012); p.add_argument("--offset-y", dest="offset_y", type=float, default=-0.019)
    p.add_argument("--grain", type=int, default=21); p.add_argument("--fps", type=int, default=24); p.add_argument("--size", default="1080x1920")
    s = sub.add_parser("share"); s.add_argument("src"); s.add_argument("dst"); s.add_argument("--bitrate", default="17M")
    a = ap.parse_args()
    post(a) if a.cmd == "post" else share(a)


if __name__ == "__main__":
    main()
