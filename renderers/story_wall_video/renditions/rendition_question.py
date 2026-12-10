"""Story Wall rendition question_end (Garreth picked it 2026-11-28): the usual 8 second video, but for the last
second the story is replaced by one short question to the viewer, in the same text look.
Usage: python3 rendition_question.py <renderer dir> <content_id> <question> <out.mp4>"""
import sys, os, subprocess
rdir, cid, question, out = sys.argv[1:5]
sys.path.insert(0, rdir)
import render_story_wall as R
R.env.load_env(os.path.expanduser('~/pm-dashboard/.env.local'))
LENGTH, TEXT_OFF = R.LENGTH, R.TEXT_OFF
row = R.get("story_wall_posts", select="story_text,clip_no", content_id=f"eq.{cid}")[0]
clip = R.get("quote_video_clips", select="clip_no,filename,storage_path,duration_s,updated_at", clip_no=f"eq.{row['clip_no']}")[0]
if float(clip["duration_s"]) < LENGTH:
    raise SystemExit(f"clip {row['clip_no']} is shorter than {LENGTH} s")
src = R.fetch_clip(clip)
txt, q = out[:-4] + "_text.png", out[:-4] + "_question.png"
info = R.overlay(row["story_text"], txt, cid)
R.overlay(question, q, cid)
W, H, FPS = R.W, R.H, R.FPS
vf = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1,fps={FPS}[b];"
      f"[b][1:v]overlay=0:0:enable='lt(t,{TEXT_OFF})'[t];[t][2:v]overlay=0:0:enable='gte(t,{TEXT_OFF})',format=yuv420p[v]")
subprocess.run([R.ffmpeg_bin(), "-v", "error", "-y", "-i", src, "-loop", "1", "-t", str(LENGTH), "-i", txt,
                "-loop", "1", "-t", str(LENGTH), "-i", q, "-filter_complex", vf, "-map", "[v]", "-an", "-t", str(LENGTH),
                "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-profile:v", "high", "-pix_fmt", "yuv420p",
                "-r", str(FPS), "-movflags", "+faststart", out], check=True)
w, h, secs = R.probe(out)
print(f"{cid}: {w}x{h}, {secs:.2f} s, {info['words']} words at {info['size']} px, shade {round(info['shade'] * 100)}%, question: {question}")
