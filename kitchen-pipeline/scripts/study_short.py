"""Send one real short (any subject, any place) to Gemini Flash on OpenRouter for a recreation study, with the light
source as its own section written so the answer drops straight into a picture prompt and a video prompt.
Usage: python3 scripts/study_short.py <out.md> <video.mp4>   Key: OPENROUTER_API_KEY in ~/pm-dashboard/.env.local
Garreth 2026-12-01: "remember the lighting" after a clip read as pasted on because no light source was named."""
import base64, json, os, pathlib, sys, urllib.request
MODEL = os.environ.get("STUDY_MODEL", "google/gemini-3.8-flash")
PROMPT = """You are studying one real phone video so that a production team can shoot the same kind of clip with their own person in their own location. Watch the whole video from start to finish, including the sound. Report only what the video actually shows. Write in plain full sentences. If you cannot see or hear something, say so instead of guessing.

A. The camera. Where is the phone and who holds it: in the person's own hand, held by someone else, propped on something, strapped on, or something else? Say what in the picture tells you that. Give its height, its tilt, how far it is from the person, and the lens look (normal, wide 0.5x, front camera).
B. How the camera moves. Is it still or moving? If moving, describe the motion: travel, bounce, sway, turns, how big and how regular. Does it ever stop or change speed?
C. What the background does. What passes through the frame, from which side to which and how fast? What stays put? Where is the horizon in the frame and does it move?
D. Framing. What parts of the person are in frame at the start, middle and end. Where the face sits in the frame and whether it stays there. Whether the head is ever cut by the top edge.
E. The person. What they do, in order, with the time of each action. Their pace, breathing, where they look, their expression, their hair and what it does, their clothes, anything on their hands or wrists.
F. Cuts and timing. List every cut with its time. Give the total length. Say whether any part is sped up or slowed down.
G. Text on screen: every caption with its time, position, font look and colour.
H. Sound: what you hear and when.
I. The look: colour, exposure, focus, grain, and anything that marks it as real phone footage.
J. The light source. This section matters most. Name the one main source (sun, window, lamp, sky) and where it is relative to the person AND to the camera: in front of them, behind them, or to one side, and which side as the viewer sees it (frame left or frame right), and how high (low, mid, high overhead). Then the evidence: which side of the face and body is brighter, where the shadows on the face sit (under the brows, nose, chin), whether there is a rim of light on the hair or shoulders, where the person's shadow falls on the ground and how long it is, which background surfaces are lit and which are in shadow, and what is blown out. Then say whether the light changes during the clip. Finish with one sentence in this exact form that a prompt writer can copy: "Light card: the <source> is <height>, <in front of / behind / to the side of> her, on frame <left/right>; her <face/front/back> is in <sun/open shade>; a rim on <where>; her shadow falls <direction> and is <length>; <what is blown out>."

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
