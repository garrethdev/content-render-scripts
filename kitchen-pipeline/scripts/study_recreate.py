"""Send one real cooking video to Gemini Flash on OpenRouter for a shot-by-shot recreation study (Garreth, 2026-11-28:
base images for the kitchen at slightly different angles, from three reference videos he sent).
Usage: python3 scripts/study_angles.py <out.md> <video.mp4>   Key: OPENROUTER_API_KEY in ~/pm-dashboard/.env.local"""
import base64, json, os, pathlib, sys, urllib.request
MODEL = os.environ.get("STUDY_MODEL", "google/gemini-3.8-flash")
PROMPT = """You are studying one real cooking video so that a production team can recreate it shot for shot with their own cook in their own kitchen. Each shot will be remade as its own short clip, so they need every shot described exactly. Watch the whole video from start to finish, including the sound. Report only what the video actually shows. Write in plain full sentences. If you cannot see or hear something, say so instead of guessing.

A. Shot list. List EVERY shot in order (a new shot starts at every cut). Number them. For each shot give:
- start and end time in seconds, to one decimal, and the length;
- the camera: where it stands relative to the cook and the counter or stove, its height, how far it tilts down, how close it is, and whether it is fixed or hand-held and moving;
- what is in the frame at the first frame of the shot: which parts of the cook show, where each hand is and what it holds, every object and food item and where it sits in the frame;
- the action, movement by movement, in the order it happens (which hand, what it does, to what), and what the food does (falls, pours, sizzles, spreads);
- whether her face is in the shot, where she looks, and her expression;
- anything on her hands or arms in this shot: rings, nail polish, a watch, bracelets, tattoos, long sleeves;
- the sound in this shot (chopping, sizzling, pouring, crunch, speech, music, silence);
- whether the shot is sped up, slowed down or real time.
B. The structure. In order: what the first two seconds show and why a viewer would keep watching; how the steps are sequenced; what the last shot is. Give the number of shots, the average shot length, the shortest and the longest.
C. The repeating shot types. Group the shots into the few camera setups they come from (for example: across the counter waist up; side view at the stove; steep close-up down onto the board or bowl; food held up to the lens). For each type: which shot numbers use it, how much of the running time it takes, and the one cleanest example of it (shot number and a time range of 4 to 8 seconds where the camera is steady, the action is continuous and there is no text on the picture).
D. The food and the tools, in the order they appear, and how the food looks at each stage (colour, texture, wetness, steam, gloss).
E. The look: light direction and quality in each setup, colour, exposure, focus, lens distortion, grain, and anything that marks it as real phone footage.
F. Text on screen: every caption with its time, position, font look and colour.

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
