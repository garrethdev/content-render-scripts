"""Send one real cooking video to Gemini Flash on OpenRouter for a shot-by-shot recreation study (Garreth, 2026-11-28:
base images for the kitchen at slightly different angles, from three reference videos he sent).
Usage: python3 scripts/study_angles.py <out.md> <video.mp4>   Key: OPENROUTER_API_KEY in ~/pm-dashboard/.env.local"""
import base64, json, os, pathlib, sys, urllib.request
MODEL = os.environ.get("STUDY_MODEL", "google/gemini-3.8-flash")
PROMPT = """You are studying the ASMR sound of one real short-form cooking video so that a production team can understand exactly how its sound works. Listen to the whole video from start to finish with full attention on the audio, and watch it to tie each sound to what happens on screen. Report only what the video actually shows and what you actually hear. Write in plain full sentences. If you cannot hear or see something clearly, say so instead of guessing.

A. Sound timeline. Go through the video second by second in short segments. For each segment give the time range, what is on screen (the action, the food, the tool, the hands, the camera framing and any cut), and every sound you hear in it: what makes it, how close and loud it is, its texture (crisp, wet, sticky, crunchy, sizzling, tapping, scraping and so on), and whether it lines up exactly with a visible action.

B. Layers. List every separate layer of sound in the video (food sounds, tool sounds, surface sounds, room tone, voice, music, any added effects). For each, say where it appears, how loud it sits against the others, and whether it sounds recorded live with the picture or added or sweetened afterwards. Say plainly whether there is any music, any voice or speech, any text read aloud.

C. Recording. Describe how the sound seems to be captured: how close the microphone is, whether it sounds like a phone or a dedicated microphone, how much room echo there is, whether background noise is removed, whether levels are boosted or compressed, whether any sound is louder than it would be in real life.

D. Timing and pace. Describe how the cuts and actions are timed to the sounds: how long each action is held, whether sounds start on a cut, whether there are pauses or silences, and how the rhythm changes through the video.

E. What carries it. From what you heard and saw, say which sounds are the strongest moments in the video and why they stand out (loudness, closeness, contrast with silence, timing). Keep this to the video itself.

F. Facts. Total length, number of shots, the food and dishes shown, the setting, whether a person's face or only hands are shown, and any on-screen text word for word."""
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
