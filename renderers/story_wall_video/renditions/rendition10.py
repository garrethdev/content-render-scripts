"""Story Wall rendition before_after_flash, 10 second cut (Garreth, 2026-11-28: "hold the pictures up longer
and remove the text, extend the video out by 2 seconds").

Timeline: story text 0 to 6.5 s; before and after photos alone (no text, no shade) 6.5 to 8.5 s; the story
text comes back briefly for the end, 8.5 to 10.0 s (Garreth: "the text should come back on briefly at the end"). Same text look and shade as the renderer (its overlay()).
Usage: python3 rendition10.py <renderer dir> <content_id> <clip_no> <before> <after> <out.mp4>
"""
import sys, os, subprocess
rdir, cid, clip_no, before, after, out = sys.argv[1:7]
sys.path.insert(0, rdir)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_story_wall as R
import flash
R.env.load_env(os.path.expanduser('~/pm-dashboard/.env.local'))
LENGTH, PIC_ON, PIC_OFF, TEXT_OFF = 10.0, 6.5, 8.5, 10.0
row = R.get("story_wall_posts", select="story_text", content_id=f"eq.{cid}")[0]
clip = R.get("quote_video_clips", select="clip_no,filename,storage_path,duration_s,updated_at", clip_no=f"eq.{clip_no}")[0]
if float(clip["duration_s"]) < LENGTH:
    raise SystemExit(f"clip {clip_no} is shorter than {LENGTH} s")
src = R.fetch_clip(clip)
txt, pics = out[:-4] + "_text.png", out[:-4] + "_pics.png"
info = R.overlay(row["story_text"], txt, cid)
flash.overlay_png(before, after, pics)
W, H, FPS = R.W, R.H, R.FPS
vf = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1,fps={FPS}[b];"
      f"[b][1:v]overlay=0:0:enable='lt(t,{PIC_ON})+gte(t,{PIC_OFF})'[t];"
      f"[t][2:v]overlay=0:0:enable='between(t,{PIC_ON},{PIC_OFF})',format=yuv420p[v]")
subprocess.run([R.ffmpeg_bin(), "-v", "error", "-y", "-i", src, "-loop", "1", "-t", str(LENGTH), "-i", txt,
                "-loop", "1", "-t", str(LENGTH), "-i", pics, "-filter_complex", vf, "-map", "[v]", "-an", "-t", str(LENGTH),
                "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high", "-pix_fmt", "yuv420p",
                "-r", str(FPS), "-movflags", "+faststart", out], check=True)
w, h, secs = R.probe(out)
print(f"{cid}: {w}x{h}, {secs:.2f} s, {info['words']} words at {info['size']} px, shade {round(info['shade'] * 100)}%")
