#!/usr/bin/env python3
"""Render the Three.js room with headless Chrome.

  render_scene.py <shot_id>                 5 second layout clip for a setting, plus first and mid frames
  render_scene.py <shot_id> --no-figure     the same without the stand-in figure
  render_scene.py <shot_id> --still         one frame only (fast), for checking a camera
  render_scene.py --view plan               a view of the whole room from "views" in the scene file
  render_scene.py --view main --empty       the empty room (fixtures only), the base for a master plate
  render_scene.py --all-stills              one frame for every setting plus the room views

Output goes to scenes/out/. A small local server hands the page to Chrome and receives each frame back.
"""
import argparse
import http.server
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCENES = os.path.join(ROOT, "scenes")
OUT = os.path.join(SCENES, "out")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pipeline import ffmpeg_path  # noqa: E402


def grab(query, timeout=180):
    """Open the scene page with this query string and return the folder of frames it sent back."""
    frames_dir = tempfile.mkdtemp(prefix="scene_frames_")
    done = threading.Event()

    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kw):
            super().__init__(*args, directory=SCENES, **kw)

        def log_message(self, *args):
            pass

        def do_POST(self):
            n = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(n)
            if self.path.startswith("/frame/"):
                idx = int(self.path.rsplit("/", 1)[1])
                with open(os.path.join(frames_dir, "f%05d.png" % idx), "wb") as f:
                    f.write(body)
            elif self.path == "/done":
                done.set()
            self.send_response(200)
            self.end_headers()

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)  # port 0 = any free port
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    profile = tempfile.mkdtemp(prefix="scene_chrome_")
    url = "http://127.0.0.1:%d/kitchen.html?%s&upload=1" % (port, query)
    chrome = subprocess.Popen([CHROME, "--headless=new", "--user-data-dir=" + profile, "--no-first-run",
                               "--hide-scrollbars", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", url],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    ok = done.wait(timeout=timeout)
    chrome.terminate()
    try:
        chrome.wait(timeout=10)
    except subprocess.TimeoutExpired:
        chrome.kill()
    srv.shutdown()
    shutil.rmtree(profile, ignore_errors=True)
    count = len([f for f in os.listdir(frames_dir) if f.endswith(".png")])
    if not ok or count == 0:
        sys.exit("Scene render failed for '%s': %d frames arrived, done=%s" % (query, count, ok))
    return frames_dir, count


def render_view(scene, view, w, h, empty=False):
    frames_dir, _ = grab("scene=%s&view=%s&w=%d&h=%d&props=%d" % (scene, view, w, h, 0 if empty else 1))
    dst = os.path.join(OUT, "%s_room_%s%s.png" % (os.path.splitext(scene)[0], view, "_empty" if empty else ""))
    shutil.copy(os.path.join(frames_dir, "f00000.png"), dst)
    shutil.rmtree(frames_dir, ignore_errors=True)
    print("room view ->", dst)
    return dst


def render_shot(scene, shot_id, w, h, fps, sec, mono=False, figure=True, still=False):
    q = "scene=%s&shot=%s&w=%d&h=%d&fps=%d&sec=%s&mono=%d&figure=%d" % (
        scene, shot_id, w, h, fps, (1.0 / fps) if still else sec, 1 if mono else 0, 1 if figure else 0)
    frames_dir, count = grab(q)
    stem = "%s_%s%s%s" % (os.path.splitext(scene)[0], shot_id, "_mono" if mono else "", "" if figure else "_nofig")
    first = os.path.join(OUT, stem + "_first.png")
    shutil.copy(os.path.join(frames_dir, "f00000.png"), first)
    if still:
        shutil.rmtree(frames_dir, ignore_errors=True)
        print("still ->", first)
        return first
    mp4 = os.path.join(OUT, stem + ".mp4")
    subprocess.run([ffmpeg_path(), "-y", "-loglevel", "error", "-framerate", str(fps), "-i",
                    os.path.join(frames_dir, "f%05d.png"), "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", mp4], check=True)
    shutil.copy(os.path.join(frames_dir, "f%05d.png" % (count // 2)), os.path.join(OUT, stem + "_mid.png"))
    shutil.rmtree(frames_dir, ignore_errors=True)
    print("%d frames -> %s" % (count, mp4))
    return mp4


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("shot_id", nargs="?")
    ap.add_argument("--scene", default="kitchen_a.json")
    ap.add_argument("--view")
    ap.add_argument("--all-stills", action="store_true")
    ap.add_argument("--still", action="store_true")
    ap.add_argument("--empty", action="store_true", help="with --view: fixtures only, for master plates")
    ap.add_argument("--mono", action="store_true")
    ap.add_argument("--no-figure", action="store_true")
    ap.add_argument("--w", type=int, default=540)
    ap.add_argument("--h", type=int, default=960)
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--sec", type=float, default=5)
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    if a.all_stills:
        with open(os.path.join(SCENES, a.scene)) as f:
            sc = json.load(f)
        render_view(a.scene, "plan", 900, 1000)
        render_view(a.scene, "wide", 1280, 800)
        for sid in sc["shots"]:
            render_shot(a.scene, sid, a.w, a.h, a.fps, a.sec, still=True)
    elif a.view:
        render_view(a.scene, a.view, 900 if a.view == "plan" else 1200, 1000 if a.view == "plan" else 800, empty=a.empty)
    elif a.shot_id:
        render_shot(a.scene, a.shot_id, a.w, a.h, a.fps, a.sec, mono=a.mono, figure=not a.no_figure, still=a.still)
    else:
        ap.error("give a shot id, --view or --all-stills")


if __name__ == "__main__":
    main()
