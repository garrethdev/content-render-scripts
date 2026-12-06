---
name: realistic-ai-video
description: Make AI video that reads as real phone footage, with Seedance 2.5 on Higgsfield: any subject (a person, food, a product, a room, a talking head, b-roll). Covers the character picture, the real video reference, the official prompt structure, draft testing, strongest-model judges, small frame repairs, and the CapCut-style realism finish with grain. Use when Garreth asks for a realistic or hyper-real AI video or clip, UGC-style footage, wants an AI clip to look less fake, asks how to prompt Seedance or use @Image1 / @Video1 references, asks to judge or QA a generated clip, or asks to finish, grade or add grain to one. For the Character 6 kitchen clips specifically, the `kitchen-clip` skill adds that project's files on top of this one.
---

# Realistic AI video

How to get a short AI clip that a person scrolling past takes for real phone footage. Learned on Seedance 2.5 through Higgsfield over one long build (2026-11-21); the method is not tied to any subject. Files beside this one hold the detail:

- `references/guide-notes.md` and `references/guide-cheaper-workflow.md`: the V3 guide Garreth called gospel.
- `references/image-to-json-prompt.pdf` and `.md`: the guide's prompt for turning one photo into a detailed JSON image prompt. Its lighting fields (source, direction, height, softness, shadow direction and density, rim, fill, colour temperature, catchlights) are the fields of the light card.
- `references/v3-image-reference.md`, `references/v3-video-reference-blueprint.md`, `references/v3-welcome.md`: the V3 course pages Garreth supplied on 2026-12-01, as text. The image reference page: one strong image of the character, the scene set by the prompt, a video reference or a place picture, never by generating the character into the exact scene. The blueprint: every video gets a real reference, the one-question test, the example wording, the five mistakes.
- The written rule book for him and the team: the Claude Doc "AI Realism Guide: Images and Video", https://claude.ai/artifact/N8YCubuxxN4jGx2PdUjmMu, on the dashboard Resources page. Keep it in step with this file.
- `references/seedance-2-5-official-docs.md`: the official Seedance 2.5 documentation, read in full, with what is not documented.
- `references/example-video-judge-brief.md`, `references/example-image-judge-brief.md`: working judge briefs from the kitchen project, to adapt.
- `scripts/finish.py`: the realism finish as one command, no project needed.

## 1. Order of authority

When two rules disagree, the higher level wins. Record which level a decision came from.

1. **The owner's own rules for this project.** Ask for them or read them from the project's notes before anything else. Garreth's standing ones: nothing a judge failed is ever shown to him; judges run on the strongest model and never judge their own work; makers and readers run as child agents on lower models; correct by one step on feedback, never to the other extreme; short status messages.
2. **The guide** (`references/guide-notes.md`).
3. **The official model documentation** (`references/seedance-2-5-official-docs.md`).
4. **What our own judges measured** (section 6). This level can overrule a guide step only on measured evidence, and the departure is told to the owner.

## 2. The method in one paragraph

Make one very realistic picture of the subject. Find a real video that already looks the way the clip should look. Give Seedance the subject picture, optionally a picture of the place, and the real video, and say by tag what each one is for. Test at 480p in draft mode until a judge passes a take. Finish only the winner. Add the realism grade and grain last.

## 3. The three inputs

### The subject picture (@Image1)
- Its one job is to show who or what the subject is. Pose and background in it do not matter.
- For a person, build it with the image-to-JSON method: study the best photos feature by feature (pores, freckles, asymmetry, flyaway hairs, real age), never beautify, phone-camera look, then generate from the JSON with the photos attached so identity holds.
- A picture with a person already wearing something (a ring, a watch) will carry it into every clip. Make the picture show exactly what should persist.

### The place picture (@Image2, optional)
- One picture of the room or setting keeps it the same across clips.
- What reads as fake in a background: lamps and fittings that look placed, a busy wall, too many objects, a dim closed-in room, a spotless room. What reads as real: plain wall, open space, one light source, three to five lived-in objects, small flaws.

### The light, named before anything is generated
- Read the light off the real reference first and write a light card: the one source, its side as the viewer sees it (frame left or frame right), its height, in front of or behind the subject, which side of the subject is lit, where the shadow falls and how long, what is blown out. `scripts/study_short.py` in the kitchen project asks Gemini for it as section J.
- The same card goes word for word into the picture prompt and the video prompt. A prompt that only says "side light" leaves the model to guess, and the guess was flat front light with no shadow.
- Never edit the subject into a real frame to make the first picture. The figure keeps its own light and grain and reads as pasted on (lake yoga, 2026-12-01). Generate the whole scene from text plus the subject reference, with the card in it. The `recreate-short` skill has the full order.

### The real video reference (@Video1), the key to realism
- Every clip gets one. Real footage only, never an AI or computer-made clip.
- Same format, same kind of shot, similar setting and light, the right performance, 5 to 10 seconds with no cut inside, no captions or logos, camera behaving the way the clip should (fixed if the clip is fixed).
- The one-question test: "If my clip came out looking exactly like this one, would the owner be happy?"
- **Seedance copies more than style.** It copies rings, nail polish, watches, bracelets, tattoos and the exact movement of the person in the reference. Choose a reference whose person has none of what the subject should not have and who does only the movement wanted. A weak reference is worse than none: say so and stop.
- If the reference has cuts, expect a hidden cut in the result.

## 4. The prompt

Order (official guide): asset mapping, one-sentence summary, timed beats, constant details, sound. Positive wording. Under 1,000 words. Tags are asset type plus number in upload order per type: @Image1, @Image2, @Video1, @Audio1.

```
@Image1 is <the subject>. Take <exactly what to take> from @Image1 and keep it the same from the first frame to the last. <What in the picture is only there to show the subject.>
@Image2 is <the place>. The video happens here: <the few things that define it>. <Where the subject is in it.>
@Video1 is real phone footage. Use @Video1 as the reference for how this video is filmed: the camera look, the way it is recorded, the framing, the lighting, the color grading and the overall realism. Also take the natural performance from @Video1: <pace, movement, small lively details>. Apply it to <the subject> from @Image1. The <person, face, outfit, place, objects> come from @Image1, @Image2 and this text, never from @Video1.
A <N> second, single continuous take of ordinary phone footage: <one-sentence summary>.
<Timed beats: "0 to 2 seconds: ... 2 to 4 seconds: ...">
<Framing in one or two sentences, or "Framed as in @Video1".>
<Camera: "Locked-off camera, static camera: ..." or the movement wanted, one move per shot.>
<Lighting as its own sentence: the light card, one source, named side (frame left or right), height, in front or behind, which side of the subject is lit, where the shadow falls, and how the shadow and rim move with the action.>
<Skin or surface texture as its own sentence.>
<Anti-polish: "a casual phone video filmed at home, natural colour, ordinary exposure".>
<Consistency: what stays the same from first frame to last.>
Silent video. No subtitles.
```

Rules that came from failed takes:
- **One action per clip.** Two actions in a row produced a hidden reset between them and a different hand.
- **Say what is there, never what is not.** Writing "no rings" or "jewellery" put a ring on the hand. Write "her fingers and wrists are bare skin".
- **Start in place.** "She is already at the sink with her hands under the water in the first frame; nobody enters or leaves the frame."
- **Name each tool and food once and say it keeps its size, shape and colour.** With no start frame the model invents them.
- **Liquids:** "a thin unbroken thread falls from the bottle mouth for the whole pour; it is transparent; it stays where it lands; the last frame shows more of it than any earlier frame."
- **Faces:** write a blink at about 2 seconds and one small glance with only the eyes as timed beats, or the face holds one expression. Ask for "her whole head inside the frame with wall above her hair".
- **Hands with no face in frame** can come out as someone else's (a man's, or decades older). Describe the hand: age, skin tone, smooth back.
- **Hands-only shots:** leave every face, eye and room line out of the prompt. A prompt that said "her face is out of frame" and then described her face and the whole kitchen grew a face in two clips and pulled the camera back to the wall in four. Describe only the hand and the surface the dish sits on.
- **Give the clip an action that makes motion.** Food cooking with no hand (searing, frying, roasting) came out as a still photo. A pour or drizzle by one hand over a dish that is already made passed four times out of five.
- **Do not use a reference that shows the same subject as the shot.** Two fried eggs as the reference for two fried eggs came back as the reference's own eggs redrawn. Use the same kind of shot with a different subject.

## 5. Order of work

1. Collect the owner's rules for the project and write them where they survive a lost context.
2. Read the light off the real reference and write the light card (section 3). Then make or choose the subject picture and the place picture, generated whole with the card in the prompt, never the subject edited into a real frame. Judge them (image judge) before any video uses them.
3. Write the shot: summary, where, timed beats, framing.
4. Find the real video reference with a child agent (ScrapeCreators TikTok and Instagram search, download, contact sheet, scene detection, close check of the hands). Apply section 3.
5. Pre-flight against the guide's five common mistakes: a reference is attached; same format as the clip wanted; the prompt says what it is for; it is not AI-made; it is called by its tag.
6. Draft: Higgsfield `generate_video`, model `seedance_2_5`, mode `omni_reference`, duration 5, the aspect ratio wanted, resolution 480p, `draft: true`, `generate_audio: false` for silent clips, `use_unlim: false`; medias `image_references` in tag order, then `video_references`. About 15 credits. On a generic "Something went wrong" error, retry once unchanged. A job id from an earlier generation works as a media value.
7. Make sheets for the judge: a frame every half second, twelve consecutive frames from the busiest second, and the same half-second sheet of the reference.
8. Judge the draft (section 7). On a fail, apply the judge's CHANGE lines or swap the reference and take again. Stop a shot after two failed takes unless the judge names one small fix.
9. Repair instead of retaking when a take fails on one local fault: crop a strip, trim the start or the end, paint a small thing out of a few frames, or, for a camera drift of a few pixels, stabilise every frame to frame 1 (track static features only, per-frame field warp, then crop). The repaired file goes back to the judge.
10. Finish (section 8), judge the finished file, and only then show it.
11. Record what passed, what was stopped and why, and any new lesson.

## 6. What our judges measured (Level 4)

- Real faces in reference videos are not blocked on Higgsfield, although the official ByteDance API documents a block.
- The Higgsfield `upscale_video` tool (bytedance, ugc preset) repaints the picture: cloth like plaster, hair like inked lines, freckles thinned. Do not use it.
- Finalizing a passed draft natively (the same `generate_video` call with the same prompt and medias, plus `draft_job_id` and resolution 1080p, 80 credits) looks plainly more real than a resized draft. It is a new render with different motion, so it is judged from scratch, and a fault that was repaired in the draft can come back.
- A plain Lanczos resize of the 480p draft is acceptable at phone size and is the route for repaired drafts.
- ffmpeg motion interpolation to 60 fps fails: ghosted hands, pulsing grain. Stay at 24 fps unless a Topaz result exists and has been judged. If interpolating, do it before grain.
- Kneading dough, flour on hands, tongs, lifted food and dancing were the hardest actions. Pours, simmering, rinsing and slicing passed.

Departures from the guide to tell the owner about: the guide says upscale inside Higgsfield, then 50 fps in Topaz, then a 60 fps CapCut export. We use native finalize or a plain resize, 24 fps, and an ffmpeg translation of the CapCut settings.

## 7. Judging

- A fable agent that did not make the clip. Give it the brief, the clip, the sheets, the reference sheet, the prompt and the subject picture. Adapt `references/example-video-judge-brief.md`.
- It must extract and look at every frame, measure instead of guess (pixel shift of a background patch for camera movement, luma of grain on a plain wall, tool length across strokes), and answer a YES or NO checklist where one NO fails the clip: real skin, plain light with a source, simple background, camera as asked, a blink and a change of expression, nothing copied from the reference person, same subject as the picture, objects that keep their size, the edit, and the two-second test (would a stranger scroll past it as ordinary footage, or squint?).
- Report format: PASS or FAIL, a weighted score against a pass mark of 7, then problems worst first as WHERE / PROBLEM / CHANGE / KEEP, with CHANGE written as what the next prompt or reference should do.
- Ask it which faults show at playback and which only frame by frame, and whether a trim, crop or small paint job would pass the take.
- Judges make mistakes too: one passed a draft with a ring in six frames. A second pass over repaired files is normal.
- The judge's verdict is the gate. A failed file is never shown, with or without caveats.

## 8. The finish

`python3 scripts/finish.py post <draft.mp4> <out_post.mp4>` then `python3 scripts/finish.py share <out_post.mp4> <out_share.mp4>`.

What it does, in order: trims 0.25 s from the start; plain Lanczos resize to 1080x1920; a small off-centre reframe (zoom 1.04); the CapCut realism grade; a 1 px chroma shift; temporal grain; 24 fps; no audio; no sharpening.

The CapCut realism settings (the owner's source of truth): temp -3, tint 2, saturation -6, exposure -3, contrast 13, highlight -36, shadow 19, fade 7.

Their ffmpeg translation, checked by measurement: `eq=saturation=1.09`, `colorchannelmixer=rr=0.994:gg=0.996:bb=1.006`, then one net curve as the LAST tone step: `curves=all='0/0.035 0.25/0.275 0.5/0.49 0.75/0.70 1/0.93'`. Running contrast after the curve crushed the faded blacks and failed. Accept when the darkest 0.1 percent sits at luma 7 to 10 (for a clip that has true black), raw luma 24 lands at 28 or more, the mean is within 5 percent of raw, and colour is 0.92 to 0.95 of raw.

Grain: `noise=alls=21:allf=t+u`, new every frame, added last. The share copy at 17 Mbps keeps about three quarters of it; aim for about 3 luma of temporal noise on a plain wall in the share copy. Grain should be invisible when the picture is shrunk to 390 px wide and read as fine texture at full size, never as a filter.

## 9. Costs and limits (Higgsfield, November 2026)

- Draft at 480p, 5 s: 15 credits. Native 1080p finalize: 80 credits. GPT Image 2.6 picture: about 3 credits.
- Seedance 2.5 takes up to 30 images, 10 videos and 10 audio clips; reference videos 2 to 30 s each; output 4 to 30 s at 24 fps.
- Expect roughly two to four drafts per passed clip, and some shots that never pass with the references available.
