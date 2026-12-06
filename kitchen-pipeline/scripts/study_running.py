"""Send one real cooking video to Gemini Flash on OpenRouter for a shot-by-shot recreation study (Garreth, 2026-11-28:
base images for the kitchen at slightly different angles, from three reference videos he sent).
Usage: python3 scripts/study_running.py <out.md> <video.mp4>   Key: OPENROUTER_API_KEY in ~/pm-dashboard/.env.local"""
import base64, json, os, pathlib, sys, urllib.request
MODEL = os.environ.get("STUDY_MODEL", "google/gemini-3.8-flash")
PROMPT = """You are studying one real phone video of a woman running outside so that a production team can shoot the same kind of clip with their own runner in their own location. Watch the whole video from start to finish, including the sound. Report only what the video actually shows. Write in plain full sentences. If you cannot see or hear something, say so instead of guessing.

A. The camera. Where is the phone and who holds it: in her own hand pointed back at herself, held by someone running in front of or behind her, propped on something she runs past, strapped to her, or something else? Say what in the picture tells you that. Give its height, its tilt, how far it is from her, and the lens look (normal, wide 0.5x, front camera).
B. How the camera moves. Is it still or moving? If moving, describe the motion: forward travel, bounce with her stride (how big, how regular), arm sway, turns. Does it ever stop or change speed?
C. What the background does. Do things pass through the frame (posts, railings, trees, people, buildings)? From which side to which, and how fast? What stays put? Where is the horizon in the frame and does it move?
D. Framing. What parts of her are in frame at the start, middle and end: head, shoulders, chest, waist, legs. Where does her face sit in the frame and does it stay there? Is her head ever cut by the top edge?
E. Her. Her pace, her breathing, where she looks (lens, ahead, down), her expression, her hair and what it does, her clothes, anything on her hands or wrists.
F. Cuts and timing. List every cut with its time. Give the total length. Say whether any part is sped up or slowed down.
G. Text on screen: every caption with its time, position, font look and colour.
H. Sound: what you hear (breathing, footfalls, wind, traffic, music, speech) and when.
I. The look: light direction and quality, colour, exposure, focus, grain, and anything that marks it as real phone footage.

Do not suggest ideas or changes. Only describe this video."""
def key():
    for line in (pathlib.Path.home() / "pm-dashboard/.env.local").read_text().splitlines():
        if line.startswith("OPENROUTER_API_KEY="):
            return line.split("=", 1)[1].strip().strip('"').strip("'")
    raise SystemExit("no key")
out, vid = sys.argv[1:]
b64 = base64.b64encode(pathlib.Path(vid).read_bytes()).decode()
body = {"model": MODEL, "max_tokens": 24000, "messages": [{"role": "user", "content": [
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
