---
name: kitchen-clip
description: Make hyper-real, silent kitchen b-roll clips of Character 6 (Leanne) with the ASMR kitchen pipeline in ~/asmr-kitchen-pipeline (character picture + kitchen picture + a real video reference in Seedance 2.5 on Higgsfield, strongest-model judges, CapCut-style realism edit with grain). Use when Garreth types /kitchen-clip, asks for a new kitchen, cooking or ASMR clip of Character 6, wants a stopped shot retried, or asks to add a new shot or setting to the kitchen pipeline.
---

# Kitchen clip

This skill is the Character 6 kitchen project on top of the general method. Read `~/.claude/skills/realistic-ai-video/SKILL.md` first for the method, the prompt structure, judging and the finish; this file adds the project's own rules, files and shot history.

Makes 5 second, silent, fixed-camera, photoreal clips of Character 6 in her kitchen. Everything lives in `~/asmr-kitchen-pipeline`. This file gives the order of authority and the order of work. The config holds the exact text and numbers.

## 0. The gate (run this, don't just remember the rules)

On 2026-11-29 a whole round of meal videos came out "robotic stiff" because steps below were skipped under time pressure (no real performance reference, five clips made before the owner saw one, body-freezing prompt wording to patch other faults). His words: "i don't care about the judge bc its too late by then i care about how the video is made and you continually cutting corners." Memory: `kitchen-stiff-robotic`.

So this is enforced by a script, not by remembering to follow it: **`python3 scripts/gate.py check <shot_id> --prompt <file> --ref <real_ref.mp4|none> [--ref-reason "..."] --family <name>` must print `PASS` before any `generate_video` call for a real (non-test) clip.** It fails on:
- known freeze-language (chin pinned level, a hand parked "the whole clip" with no later move, "never turns" with no allowed range) — this is what every clip he rejected on 2026-11-29 has in common;
- any other HIGH lint from `config/known_issues.json`;
- no real video reference and no stated `--ref-reason` (a weak reference is worse than none, but "none" must be a decision, never a default from running out of time).

**`python3 scripts/gate.py batch <family> <n>`** must print `PASS` before generating more than one clip of the same family (e.g. all eight meals, or a retry batch). It fails until `python3 scripts/gate.py prove <family> "<his own words approving the proof clip>"` has been run. A judge pass is never a proof; only his own words are. Paste the gate's PASS/FAIL output into your working notes (STATE.md or the chat) so a skipped gate is visible, not quietly dropped.

## 1. Order of authority

When two rules disagree, the higher level wins. Say which level a rule comes from when you record a decision.

### Level 1: Garreth's own rules (always win)

- The shot is what he asked for. If he asked for her cooking, every clip shows real food being made; a failing judge may change how a shot is filmed (angle, framing, repairs), never what happens in it. If the asked-for shot keeps failing, tell him before changing the content.
- Camera angles vary from shot to shot (2026-11-22, "You should allow for some different camera angles"): side view at the range, three-quarter, over the shoulder, overhead on the pan or board, close on hands and food with her face in the top of frame, low counter-level, from across the island. Within one clip the camera still does not move: no pan, zoom or shake.
- The room is simple and open: no lamps, plain wall, three to five lived-in objects in a frame. Not spotless, not messy.
- Light has one source, the wide window, and is not perfect.
- Same woman and same kitchen in every clip.
- Nothing a judge failed is ever sent to him. Only finished clips that passed.
- Judges run on the strongest model (Agent model "fable") and never judge their own work. Makers and readers run as child agents on lower models (sonnet).
- Correct by one step on feedback, never to the other extreme.
- Messages to him are short: two lines and the one decision.

### Level 2: the guide he called gospel (`research/gospel/`)

**2a. The video reference (the key to realism).** Every clip gets one.
- Choose it: same format, same kind of shot, similar setting and light, real footage only (never an AI clip), the right performance.
- The one-question test: "If my video came out looking exactly like this one, would I be happy?"
- Tell Seedance, by tag, what to take: the filming style (camera look, how it is recorded, framing, lighting, colour, overall realism) and the performance (expressions, gestures, eye movement and blinking, small lively details).
- Tell it what to leave: the person's face, outfit and words. The character comes from @Image1.
- Pre-flight check against the guide's five common mistakes: a reference is attached; it is the same format as the clip wanted; the prompt says what it is for; it is not AI-made; it is called by its tag.

**2b. The image reference.** One strong, very realistic picture of her, whose only job is to show who she is. The scene comes from the prompt, the video reference, or a picture of the place. Made with the image-to-JSON method (`4_image_to_json_prompt.pdf`).

**2c. The cheaper workflow.** Test in draft mode at 480p, then finish only the winner: upscale to 1080p inside Higgsfield, raise to 50 fps with Topaz Interpolate, export at 60 fps.

**2d. The CapCut realism settings.** temp -3, tint 2, saturation -6, exposure -3, contrast 13, highlight -36, shadow 19, fade 7. Stored in `post.capcut_realism` with their ffmpeg translation. The CapCut numbers are the source of truth.

**2e. The bible** (`research/link-adriansolarzz-bible.md`): flaws designed in, skin with pores, lighting as its own sentence, a few named lived-in objects, test short, stop after two failed tries, light edit, the two-second test. Its camera shake is overruled by Level 1.

### Level 3: the official Seedance 2.5 documentation (`research/seedance-2-5-official-docs.md`)

- Tags are asset type plus number in upload order per type: @Image1, @Image2, @Video1.
- Prompt order: one line per asset saying what it gives and what to leave, then a one-sentence summary, then timed beats, then the details that stay the same, then sound. Positive wording. Under 1,000 words.
- A fixed camera is written "locked-off camera, static camera".
- Reference clips of 5 to 10 seconds work best.

### Level 4: what our own judges found (`video_stage.v3.lessons`, `KNOWLEDGE.md`)

- Seedance copies rings, nail polish, bracelets, tattoos and the exact movement from the reference person. Pick references with bare hands and arms doing only the movement wanted, and state bare hands in the prompt.
- With no start frame Seedance invents tools and food. Name one tool and one food and say they keep their size and shape.
- Write a blink and one glance as timed beats. Say she is already in place in the first frame.
- The Higgsfield `upscale_video` tool repaints the picture (cloth like plaster, hair like ink). It failed the judge.
- Flour on hands, dough, tongs and lifted food fail most often.
- Her head is often cut by the top edge; ask for "her whole head inside the frame with wall above her hair".

### Where Level 4 currently departs from Level 2 (tell Garreth when it matters)

- **Upscale.** The guide says upscale the winner inside Higgsfield. The `upscale_video` tool failed the judge. What passed instead: finalize the passed draft natively (the same `generate_video` call with the same prompt and medias, plus `draft_job_id` and resolution 1080p, 80 credits). It comes out as a new take with different motion, so it is judged from scratch.
- **Frame rate.** The guide says 50 fps with Topaz, then a 60 fps CapCut export. Neither tool can be run from here, and ffmpeg interpolation failed the judge (ghosted hands, pulsing grain). Clips are 24 fps.
- **CapCut.** His eight values are applied through an ffmpeg translation that the judge measured and passed, not through CapCut itself.

## Recurring issues log

`config/known_issues.json` lists every recurring fault with its cause and the prompt wording that fixes it. Before writing or changing a shot, read it. Every prompt goes through `python3 scripts/issues.py lint <prompt>` before a draft is made; a HIGH warning blocks it. Judges log each fault they see with `scripts/issues.py seen` and add new ones with `scripts/issues.py add`. `scripts/issues.py report` shows what keeps happening most.

## 2. Read first, every time

1. `STATE.md`: where things stand, which shots passed or are stopped.
2. `config/pipeline.json`: `kitchen`, `character.character_reference`, `video_stage.v3`, the shot in `shots[]` with its `v3` part, `post`, `judge`.
3. `research/gospel/README.md` and `5_cheaper_workflow.md`.

## 3. Order of work for one shot

1. **Shot text.** A new shot gets a `v3` part in `shots[]`: `summary`, `where`, `beats` (timed), `framing`. Apply Level 4.
2. **Real video reference.** A sonnet agent searches TikTok and Instagram (ScrapeCreators) and applies 2a plus the bare-hands rule, and looks for the PERFORMANCE (how a real person stands, shifts weight, moves her head and free hand), not only for the food action. Save under `refs/video/<shot_id>/` with a `refs.json` (source_url, what to take, what to ignore), record it in `shots[].v3.video_reference` and `refs/video/candidates.json`. A weak reference is worse than none: say so and stop; if you truly proceed with none, that is a `--ref-reason` for the gate, stated to the owner, never a silent default.
3. **Prompt.** `python3 scripts/pipeline.py prompt video3 <shot_id>`, saved as `videos_v4/<shot_id>/prompt_take_N.txt`. Run the pre-flight check in 2a. If a fix would pin her body in place (chin locked, a hand parked for the whole clip, all head movement banned), give her one small natural move instead — the gate below will catch the frozen wording if you don't.
3.5. **Gate.** `python3 scripts/gate.py check <shot_id> --prompt <that file> --ref <refs/video/.../ref_cut.mp4|none> --ref-reason "..." --family <shot family>` must print PASS. If it is the first clip of a new batch (more than one shot or more than one try planned), also run `python3 scripts/gate.py batch <family> <n>`; without a prior `prove`, make and show one clip before any more.
4. **Draft.** Upload the reference clip. `generate_video`: `seedance_2_5`, mode `omni_reference`, duration 5, 9:16, 480p, `draft: true`, `generate_audio: false`, `use_unlim: false`; medias in order: image_references = character picture job id, kitchen picture job id; video_references = the clip. 15 credits. On a generic "Something went wrong" error retry once unchanged. Make a half-second sheet, a dense sheet and a sheet of the reference.
5. **Judge the draft** (fable agent, `judge/video_review_brief.md`, every frame, review written to `judge/`). On a fail, apply its CHANGE lines or swap the reference and take again. Stop after two failed takes unless the judge names one small fix. A judge pass is not the finish line: the owner's own eye on the clip is what counts, and his first look at a new batch happens on one clip, not five (see the gate).
6. **Small repairs** are allowed on a draft with one local fault and a still camera (crop a strip, paint a line out of a few frames). The repaired file goes back to the judge.
7. **Finish.** For a clip that will be used, first finalize the passed draft natively at 1080p (see the departures above) and judge that new take; use the 480p draft itself only for tests or after a frame repair. Then `python3 scripts/pipeline.py post <clip> post_v4/<shot_id>/<name>_post.mp4`, then `share`. The edit applies the CapCut realism settings, temporal grain, a small off-centre reframe and a 0.25 s trim.
8. **Judge the finished file**, full checklist, grain measured in the share copy.
9. **Send** the share copy with `SendUserFile` only if it passed, with the score in one line.
10. **Record.** Update `video_stage.v3.passed_clips` or `stopped_shots`, add lessons with `python3 scripts/pipeline.py learn "<section>" tested "<text>"`, rewrite `STATE.md`.

## 4. A new kitchen or a new character

- Kitchen: edit a copy of `scenes/kitchen_b.json`, render with `python3 scripts/render_scene.py --scene <file> --view main --empty`, make the picture with GPT Image 2.6 as an edit of the current one plus the layout, and pass it through judge 1 (`judge/image_judge_brief.md`) first.
- Character: write the JSON from her best photos with the image-to-JSON method, generate with GPT Image 2.6 with her face photos as references, and check it is the same woman.
