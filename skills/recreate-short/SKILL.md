---
name: recreate-short
description: Recreate a real short (TikTok, Reel, YouTube Short) with Character 6 in a new or matching place, as footage that reads as her own phone video. Fixed steps - download, Gemini study, light card, scene picture built from scratch with the light named, gated Seedance clip from that picture with the real short as the camera and performance reference, camera measurement, grain, send. Use when Garreth sends a short link and says redo this, recreate this, same backdrop, with char6 or Character 6, or asks for a selfie run, a yoga clip, a walk, a park or outdoor clip of her. For the kitchen project the kitchen-clip skill applies instead. Builds on realistic-ai-video.
---

# Recreate a short with Character 6

One real short in, one clip of her out. The method is the general one in `~/.claude/skills/realistic-ai-video/SKILL.md`; this file fixes the order and the two things that went wrong on 2026-12-01: an unnamed light source and a picture made by editing her into a real frame. Everything lives in `~/asmr-kitchen-pipeline`. Read `STATE.md` first for the last shots.

## His rules for these clips (always win)

- A plan or an estimate is not a go. Paid generation starts on his "go" or a plain instruction to redo or make it. Once he has said go, keep going through the picture and the clip and report after; do not stop to ask between them.
- One picture, then one clip. Show each as it lands with `SendUserFile`, a one-line caption, nothing he has to open elsewhere.
- Messages are short: two lines on what was done, the one decision for him, the balance.
- Her build is the current one (the character reference) unless he says "before". When he corrects, confirm back in one line and redo.
- Camera: static only when she is still. A running or walking shot needs the camera moving with her, measured against the real clip, never locked off.
- Videos are studied by Gemini, never by me watching the frames alone. I check the study against one frame.
- Nothing a judge or a measurement failed is sent. Say what failed and what changes.
- Never say "GeeLark". Write "and", never an ampersand.

## The light rule (2026-12-01, "remember the lighting")

Before any picture is generated, get the light card from the Gemini study (step 2, section J) and check it against one enlarged frame. The lake short's card, as the study read it and the frame confirmed:

```
Light card: the sun is high, behind the camera, on frame left; she stands in open shade under
a tree canopy, her face and front evenly lit by the sky with no rim and no hard shadows; her
shadow is a soft patch at her feet; the far building front, the camera side of the far trees
and the water surface are in sun and blown out.
```

The card is one source, a named side as the viewer sees it (frame left or frame right), its height, in front of or behind her or behind the camera, hard or soft, which side of her is lit, where her shadow falls and how long and how dense, the colour temperature (warm sun, cool shade), where the catchlights sit in her eyes, and what is blown out. These are the lighting fields of the image-to-JSON prompt (`~/.claude/skills/realistic-ai-video/references/image-to-json-prompt.md`), reduced to one sentence. The same card goes word for word into the picture prompt and the video prompt. The video prompt adds how the shadow moves with her ("stretches and shortens with the squat", "swings with each stride").

How to check the card against the frame, because my own read was wrong once (2026-12-01, I wrote "sun behind her" for the lake short): far surfaces lit on the side facing the camera plus an evenly lit subject with no rim means the sun is behind the camera; a dark front with a bright rim on hair and shoulders means the sun is behind her; one bright cheek and one dark cheek means the sun is to that side. The frame's evidence decides, then the card is written down in `STATE.md` with the reason. The clip he passed that day used "sun behind her", so a wrong card can still pass when it is carried through consistently; a card that is never written cannot.

Never edit her into a real frame of the short. Her figure comes out lit flat from the front, with no shadow on the ground, inside a scene that keeps its own light and grain, and he reads it as pasted on. The scene is generated whole, from text plus her character reference only. The real short is used for the study, the light card and as @Video1, not as the picture.

## Steps

### 1. Download the short

```bash
mkdir -p refs/video/<id> && cd refs/video/<id>
python3 -m yt_dlp --extractor-args "youtube:player_client=android" -o source.mp4 --write-info-json "<url>"
```

The default YouTube client fails with "The page needs to be reloaded"; the android client works. TikTok and Instagram links: ScrapeCreators returns the video URL, then `curl -L -o source.mp4`. Make `sheet.jpg` (one frame a second) and `frame_1s.png`. Upload the short to Higgsfield (`media_upload` for a presigned PUT, `curl -T`, `media_confirm` type video) and keep the media id in `refs.json` with the source URL and why this short is the reference (same format, same shot, same performance, real footage).

### 2. Gemini study

```bash
python3 scripts/study_short.py research/running/<id>.md refs/video/<id>/source.mp4
```

Sections A to J; J is the light source and ends with the light card line. Open `frame_1s.png` and check J against it: which side of her face is darker, where her shadow lies. Correct the card if Gemini is wrong, and say so in `STATE.md`. Costs about half a cent.

### Where the scene comes from (the V3 image reference page)

The guide's rule: the character picture has one job, to show who she is; the scene is set in the prompt, by the video reference, or by a picture of the place, and generating her straight into the exact scene is not what the method is built for. Our first-frame scene picture (step 3) is a departure from that, kept because a recreated short needs an exact opening frame (the mat, the phone on the grass). It is allowed only generated whole, from text plus her character reference, with the light card in the prompt; it passed with him that way and failed as a composite. When the opening frame does not need to be exact, follow the guide: character reference as @Image1, the place described or a place picture as @Image2, the real short as @Video1.

### 3. The scene picture, from scratch

GPT Image 2.6 through Higgsfield `generate_image`, `params`: `model gpt_image_2_6`, `aspect_ratio 9:16`, `quality high`, `resolution 2k`, `medias [{value: <character reference job id>, role: image_references}]`, `use_unlim false`. The character reference is `config/pipeline.json` → `character.character_reference.chosen` (try_2, job `fb2c225a-1270-42c6-a840-e2d1c147e007`). 2 credits. Prompt order (`plates/<shot>/prompt_full_scene_v1.txt` is the worked example):

1. "A real, unedited vertical phone photo, the first frame of a short video, taken by a phone <where, height, tilt, distance from the study>."
2. Who she is: take face, freckles, eyes, hair, earrings, chain and build from the reference image only; bare head, mid 40s.
3. The scene, built from scratch: the place, the foreground object (mat, railing), where she stands, full length with sky above her head, her clothes, her pose, her feet on the ground with the ground reacting.
4. The background from the study.
5. The light card, expanded: which parts of her are in shade and which carry the rim, where her shadow lies, which background surfaces are lit and which are blown out.
6. The look: ordinary phone camera, wide lens stretch, auto exposure for the bright scene, mild noise in her shade, no HDR glow, the same focus and grain over her and the background "as one photo taken in one moment", bare fingers, no text.

Check the picture before sending: the lit side and the rim match the card, her shadow is on the ground, her face is hers, bare hands, the whole head and both feet in frame. Save as `plates/<shot>/<name>.png`, make a 720 px jpg, send that.

### 4. The video prompt

`videos_v4/<shot>/prompt_sd10_t<N>.txt`, the worked example is `videos_v4/lake_yoga/prompt_sd10_t3_full.txt`:

- `@Image1` is the first frame, described, including "with the sun <where>"; keep everything in it including "the sun position and the light".
- `@Image2` shows who she is: face from @Image2 only.
- `@Video1` is the real short of a different woman: use it for the camera and the performance, listed; take none of her identity, listed (face, hair, clothes, body) and no text.
- One sentence: a 10 second single continuous take of ordinary phone footage at normal speed.
- Timed beats from the study, 0 to 3, 3 to 6, 6 to 10 seconds, with her body following each action. She is already in place in the first frame.
- Bare fingers; whole head and both feet inside the frame.
- Camera line. Still: "Locked-off camera, static camera: the phone lies still ... the frame does not move or shake". Moving with her: the real clip's numbers (section 6) in words, "rocks hard from side to side with her arm, roughly a third of the frame's width", "the horizon is never level".
- The light card again, "fixed for the whole clip ... exactly as in @Image1", plus how the shadow and rim move with her.
- Sound as in the short, no music, no speech, no text.

Lint words that fail: "smile" (write "the corners of her closed mouth lifting a little"), "swings" (write "bounces"). Then the gate:

```bash
python3 scripts/issues.py lint videos_v4/<shot>/prompt_sd10_tN.txt
python3 scripts/gate.py check <shot>_tN --prompt videos_v4/<shot>/prompt_sd10_tN.txt --ref refs/video/<id>/source.mp4 --family <shot>
```

### 5. The clip

Higgsfield `generate_video`, `params`: `model seedance_2_5`, `mode omni_reference`, the prompt text, `duration 10`, `aspect_ratio 9:16`, `resolution 480p`, `draft true`, `generate_audio false`, `use_unlim false`, `medias` in tag order: the picture job id and the character reference as `image_references`, the short's media id as `video_references`. 30 credits for 10 seconds, 15 for 5. Poll with `jobs_wait` (`jobs: [{index, job_id}]`, `timeout_seconds` 15); about four minutes.

### 6. Check before sending

```bash
FF=/Users/garreth/pm-dashboard/node_modules/ffmpeg-static/ffmpeg   # no ffmpeg or ffprobe on PATH
$FF -y -v quiet -i take.mp4 -vf "fps=1,scale=270:-2,tile=5x2" take_sheet.jpg
python3 scripts/measure_swing.py take.mp4 refs/video/<id>/source.mp4
python3 scripts/measure_face_drift.py take.mp4 refs/video/<id>/source.mp4
```

A still phone measures 0.0 px. A handheld shot is judged against the real clip's numbers (the East River selfie run: real 30/38 px swing, 35/46 px face travel; take 4 at 8/14 and 9/14 was accepted, take 3 at 16/22 was not far enough off to matter). On the sheet: the light stays where the card put it, her shadow moves with her, the rim stays on the same side, her face holds, hands bare, head and feet in frame, the action lands at its time. One local fault with a still camera can be repaired (crop, trim); anything else is a retake with one changed line. Stop after two failed takes and tell him.

### 7. Grain and send

```bash
$FF -y -v quiet -i take.mp4 -vf "noise=alls=24:allf=t+u" -c:v libx264 -preset slow -crf 21 -an -movflags +faststart share/<shot>_<date>/<name>_grain.mp4
```

He chose alls=24 ("more grain" after 16; the kitchen finish uses 21). crf 21 keeps a 10 s clip near 23 MB; crf 17 went over the 30 MB send limit. Send with `SendUserFile`, one-line caption, then two lines to him with the balance from `balance`.

### 8. Record

Append to `STATE.md`: the job ids, credits, what was measured, what he said. `python3 scripts/pipeline.py learn "<section>" tested "<lesson>"` for anything new. Keep the before and after versions side by side in the share folder when he changed his mind, so he can pair them.

## Files

- The written-up rule book for him and the team: the Claude Doc "AI Realism Guide: Images and Video", https://claude.ai/artifact/N8YCubuxxN4jGx2PdUjmMu, listed on the dashboard Resources page. Part 1 is the picture, Part 2 the clip; keep it in step with this skill when a rule changes.
- The V3 course pages he supplied 2026-12-01, as text: `~/.claude/skills/realistic-ai-video/references/v3-image-reference.md`, `v3-video-reference-blueprint.md`, `v3-welcome.md`, `image-to-json-prompt.md`.
- Worked examples: `plates/lake_yoga/prompt_full_scene_v1.txt`, `videos_v4/lake_yoga/prompt_sd10_t3_full.txt`, `videos_v4/east_river/prompt_sd10_t4.txt` (moving camera).
- Studies: `research/running/*.md`. Scripts: `scripts/study_short.py` (any short, light card), `scripts/study_running.py` (older, running only), `scripts/measure_swing.py`, `scripts/measure_face_drift.py`, `scripts/issues.py`, `scripts/gate.py`.
- Her "before" pictures, when he asks for her heavier build: Supabase `carousel_images` where `image_url ilike '%character-6%' and stage = 'before' and body_shown and her_in_photo`.
