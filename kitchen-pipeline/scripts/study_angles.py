"""Send one real cooking video to Gemini Flash on OpenRouter for a camera-angle study (Garreth, 2026-11-28:
base images for the kitchen at slightly different angles, from three reference videos he sent).
Usage: python3 scripts/study_angles.py <out.md> <video.mp4>   Key: OPENROUTER_API_KEY in ~/pm-dashboard/.env.local"""
import base64, json, os, pathlib, sys, urllib.request
MODEL = os.environ.get("STUDY_MODEL", "google/gemini-3.8-flash")
PROMPT = """You are studying one real cooking video so that a production team can set up the same camera positions in their own kitchen and take still pictures from them. Watch the whole video from start to finish. Report only what the video actually shows. Write in plain full sentences. If you cannot see something, say so instead of guessing.

1. Camera setups. List every distinct camera position in the video, in order. For each one give: the start and end time in seconds; where the camera stands relative to the cook and to the counter or stove (straight across the counter facing her, from her side, three-quarter, over her shoulder, directly overhead, and so on); the camera height (counter level, chest, eye level, above her head) and how far it tilts down; how close it is (hands only, hands and chest, waist up, the whole counter); whether the picture is upright 9:16; whether the camera is fixed or moves; what is in the foreground and what is in the background; where the main light comes from and how it falls on her and the food.
2. Her in the frame. For each setup: which parts of her show (is the face in frame, is the head cut by the top edge), where she sits in the frame (left, centre, right), what she wears, and her hands: any rings, nail polish, bracelets, a watch or tattoos.
3. The kitchen. Counters, stove, backsplash, walls, windows, the objects that are visible, how tidy it is, and the colours.
4. Food and tools in each setup.
5. Text on screen, captions, how often it cuts, and whether the sound is raw kitchen sound or music.
6. The best still frames. Give the three to six most useful moments for someone who wants to copy these camera angles: the exact time in seconds (one decimal) where the frame is clean (no motion blur, no text over the picture), and one line on which angle it shows.
7. What makes it read as real phone footage: exposure, colour, grain, focus and lens.

Do not suggest ideas or changes. Only describe this video."""
def key():
    for line in (pathlib.Path.home() / "pm-dashboard/.env.local").read_text().splitlines():
        if line.startswith("OPENROUTER_API_KEY="):
            return line.split("=", 1)[1].strip().strip('"').strip("'")
    raise SystemExit("no key")
out, vid = sys.argv[1:]
b64 = base64.b64encode(pathlib.Path(vid).read_bytes()).decode()
body = {"model": MODEL, "max_tokens": 12000, "messages": [{"role": "user", "content": [
    {"type": "text", "text": PROMPT}, {"type": "video_url", "video_url": {"url": f"data:video/mp4;base64,{b64}"}}]}]}
req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=json.dumps(body).encode(),
    headers={"Authorization": f"Bearer {key()}", "Content-Type": "application/json"})
with urllib.request.urlopen(req, timeout=900) as r:
    d = json.load(r)
if "choices" not in d:
    raise SystemExit(json.dumps(d)[:2000])
u = d.get("usage", {})
pathlib.Path(out).write_text(f"<!-- model {d.get('model')} | in {u.get('prompt_tokens')} out {u.get('completion_tokens')} | cost {u.get('cost')} -->\n\n{d['choices'][0]['message']['content']}\n")
print(out, u.get("prompt_tokens"), u.get("completion_tokens"), u.get("cost"))
