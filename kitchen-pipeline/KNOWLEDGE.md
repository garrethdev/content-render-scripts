# Knowledge log

What this pipeline has learned, newest at the bottom of each section. Every entry says where it came from:

- **decided** means Garreth said it.
- **tested** means it was run here and the result is in `runs/`.
- **research** means a source said it and it has not been tested here. The source is in `research/`.
- **assumption** means nobody has checked it yet.

## Decisions (2026-11-21)

- decided: the woman is Character 6. Her photo library is the identity source.
- decided: the five links Garreth sent are method references (agent-built 3D sets, review loops), not a look. Summaries are in `research/link-*.md`.
- decided: a finished clip is silent b-roll for the story lane. No sound is generated.
- decided: tests run at the lowest output. On Higgsfield that is 480p for Seedance.
- decided: the pipeline order is image, then a Three.js replica of the scene, then Seedance with both, then post-production, then a judge that scores the output against `config/pipeline.json`.
- decided (2026-11-21): the look comes from her library kitchen photos. The kitchen is the wood and amber tile one. The scene replica is built in Three.js.
- decided (2026-11-21): Garreth named library photos 14, 15 and 17 as her best. Read as ids 139, 140 and 193. Child agents on lower models do the reading and reviewing.
- decided (2026-11-21): image models are GPT Image 2.6 and Seedream. Garreth said the comparison sheets were wasting time. Do not send more model comparisons.
- decided (2026-11-21): Garreth set seven settings: overhead cast iron pot of bubbling tomatoes, kneading dough, wiping flour off her face, washing her hands, side view cooking meat, slicing vegetables, lightly dancing. They are in the config as shots. I picked zucchini and red bell pepper, chicken thighs for the meat, and put the sink under the window.
- decided (2026-11-21): no camera movement. Garreth: 'still motion shots no camera movement'. The camera is fixed in every shot; the layout clips, the prompt and post-production all hold it still.
- decided (2026-11-21): Garreth rejected the first seven stills: add small imperfections to the backdrop, give the light a source and make it less perfect, add a leafy green to the pasta sauce. Two visual judge agents: judge 1 after each image (light source, backdrop imperfections, same woman), judge 2 after each clip.
- decided (2026-11-21): Garreth on master plate 1: 'you got the light source down but not the imperfection. Look at real images, look at how kitchens really look. The stuff on the fridge is good.' Every zone now gets fridge-level human traces, and two real kitchen photos go in as references.
- decided (2026-11-21): plate 2 rejected: 'This looks ridiculous. You took what I said to the absolute extreme.' Small imperfections means a clean, tidy kitchen with a handful of small flaws. Plate 3 is an edit of plate 1.
- decided (2026-11-21): Garreth: take the adriansolarzz guide as the bible (research/link-adriansolarzz-bible.md; config 'bible'). Prompts now follow its eight blocks, each shot names three to five objects, flaws are designed into her, the edit is lighter. One conflict: the guide wants a micro-shake, he said no camera movement; the camera stays fixed until he answers.
- decided (2026-11-21): Garreth on the three passed clips (pot, washing hands, cooking meat): 'These are much better.' The room-first, master-plate, bible-prompt, strongest-judge route is the one that worked.
- decided (2026-11-21): 2026-11-21 Garreth on the five passed clips: 'good but not great. The room feels cloistered those lamps feel fake. The backgrounds are too complex and come off fake.' He sent four pages of the V3 guide (research/gospel/) and said 'Take this as gospel'. New method: one strong character picture (image-to-JSON method), a kitchen picture, and a REAL video reference per shot; draft tests; winners finalized or upscaled in Higgsfield. The Three.js layout clip was the wrong kind of video reference (computer-made).
- decided (2026-11-21): 2026-11-21 Garreth on the first clip made the guide's way (slice_vegetables): 'These are much better'. Method v3 (character picture + kitchen picture + real video reference, draft, plain resize finish) is the default. Passed and sent: slice_vegetables 7.1, wash_hands 7.9.
- decided (2026-11-21): 2026-11-21 Garreth: 'Lets focus more on really good looking food' (burrata Short, ASMR meal prep video, meal prep screenshot; notes in research/link-food-videos.md). First food-first clip food_burrata passed at 7.6 on take 3 after a trim, crop and ring repair. Lessons: one action per clip; never write the words jewellery or rings in a prompt; with her face out of frame Seedance can still give the wrong hand (take 4 read as a man's).
- tested (2026-11-21): 2026-11-21 food batch of ten ('Run 10 of them keep them short'): passed and sent: dressing over salad 7.5, balsamic over caprese 7.5 (her face in frame), honey over yogurt 7.5 (3.5 s), lemon over salmon 7.1, sauce simmering 7.4 (stabilised). Stopped: salt on steak, eggs frying, salmon searing, soup ladle, roasted vegetables. Pours by one hand over a finished dish are the reliable food shot; no-hand cooking shots play as stills. New prompt mode shots[].v3.hands_only.

## Environment (this Mac)

- tested: ffmpeg 7.1 is at `~/Library/Python/3.9/lib/python/site-packages/imageio_ffmpeg/binaries/ffmpeg-macos-aarch64-v7.1`. There is no ffmpeg on PATH and no Homebrew.
- tested: Python 3.9 has PIL, numpy and OpenCV. Python 3.11 is at `~/.local/bin/python3.11`. There is no YAML library, so the config is JSON.
- tested: Google Chrome is installed, so the Three.js scene can be rendered headless without installing anything.
- tested: Higgsfield (Ultra plan, 8,093 credits on 2026-11-21) offers Seedance 2.0 and 2.5, Gemini Omni Flash 1.2, Nano Banana 2.1 and Pro, GPT Image 2.6, FLUX 3, Seedream 5 Pro, Soul 2.0 and Kling Image 4.0. Midjourney is not on Higgsfield.

## Character 6 references

- tested: six kitchen photos are saved in `refs/character-6/`. Library ids 139, 140, 168, 187, 193 and 429.
- tested: her photos show two kitchens. One is white with a steel fridge (139, 140, 429). The other has pale wood cabinets, a steel hood, amber tile and a marble island with copper pendants (168, 187, 193). The config uses the second as `kitchen_a` for now because it has more surface texture.

## Lessons carried over from the Character 4 kitchen clips

- tested (Supabase `kitchen_character_clips` notes): clips were rejected when a prop changed between shots (a closed brown pot against an open green pot) and when two takes had the same framing and gesture. The room geography was locked by hand (she exits camera left). The Three.js scene is meant to hold props and geography steady so this is not checked by eye.

## Image models

(waiting on research and the bake-off)
- tested (2026-11-21): round 1, one prompt, three library references, 1k (images/bakeoff_01). GPT Image 2.6 had the most surface texture but a fuller face. Nano Banana 2.1 was closest to the library face and kitchen but smoother. Seedream 5 Pro had strong skin and off-centre framing but changed the hood. FLUX 3 was clean and smooth. Kling Image 4.0 aged her. Nano Banana Pro left her hair down. Soul 2.0 drew a different woman.
- tested (2026-11-21): a request for nano_banana_pro came back labelled nano_banana_2 by Higgsfield.
- tested (2026-11-21): round 1 review findings per model: Nano Banana 2.1 dead centre and square to camera; Nano Banana Pro knife in left hand, flat guide hand; GPT Image 2.6 passed with notes (parsley over-minced, neckline sags); FLUX 3 guide fingertips at the blade tip, face too young and smooth; Seedream 5 Pro wide-angle distortion and a chimney hood; Kling Image 4.0 blade resting on a heap, extra ring, recessed ceiling light.
- research (2026-11-21): no source picks a winner or tests cooking and hands (research/image-models.md). Nano Banana is named most for a phone-photo look, GPT Image tops blind votes but is reported waxy and over-detailed by some, Seedream is praised for skin. Midjourney is on V8.2 with an Edit Model in place of Omni Reference.
- tested (2026-11-21): a loose action line gives wrong hands in every model. Name each hand, what it grips, and where the blade stands. Name what is on the counter. Name how the hair is tied. These are now in the config.
- tested (2026-11-21): round 3 with the grip spelled out: the flat guiding hand was fixed in all four, the upright blade in one of four. images/round_03/0_gpt_a.png passed review and is the approved still for chop_herbs.
- research (2026-11-21): study of 21 real home kitchen photos (research/real-kitchens.md): real kitchens have things on the counters, outlets on the backsplash, ceiling fittings in view, a wide-angle phone view and edges that cut things off; window light is often blown with the room darker and warm; flat even light appeared only in empty kitchens. kitchen.lived_in_details and look.lighting were rewritten from it.
- tested (2026-11-21): master plate from the Three.js empty-room view plus a library kitchen photo: one of three tries kept every fixture where the layout has it and passed judge 1 (plates/main_try_1.png). Naming the window as the one source and the lamps as off gave a blown window, sun patches and a dimmer far side. The wear list came through (dish rack, fridge papers, open door, crooked towel).
- tested (2026-11-21): one master plate as the kitchen reference keeps the room the same across all seven settings: in the 16 stills made from plate 1 (images_v2/all_tries_sheet.jpg) the window, sink and dish rack, range and hood, fridge with papers, pendants and coffee maker sit in the same places, the light comes from the window in every shot, the pot is a real pot with basil, and the water runs from the tap. These stills use the rejected too-tidy plate, so they are a consistency test only.
- tested (2026-11-21): master plate 2 with the zone list and two real kitchens as references: every zone now shows use and the light source held, but judge 1 says it reads as set-dressed (a prop in every zone, evenly spaced, HDR look) and no try passed the physical gate cleanly (cable ending in mid-air, bottle fused to the tap, garbled text). Closest: plates/main_v2_try_3.png.
- tested (2026-11-21): plate 3 as an edit of plate 1 with ten small changes: one of three tries passed every gate on the strongest judge (plates/main_v3_try_1.png). The other two failed on a doubled fridge handle, a cable merging into another cord and a giant thumbprint. An edit also quietly cleans the room, so check what it removed.
- tested (2026-11-21): round v3 on the strongest judge: 4 of 7 settings passed (knead_dough, wash_hands, cook_meat_side, light_dance). Failures: a doubled island in six of nine island stills, a leaning blade and flat fingers when slicing, the wrong arm when wiping flour, a shadowless pot from above. Ponytail height, neckline, jeans and pendant drifted between stills.
- tested (2026-11-21): round v4: all seven settings now have a still that passed judge 1 on the strongest model with the bible checklist (images_v4/approved_sheet.jpg). One of three tries passed for each of pot_overhead, wipe_flour, slice_vegetables. Remaining drift between stills: ponytail height, one scoop neckline, one pair of near-black jeans, pendant colour.
- tested (2026-11-21): round v5: light_dance got a passing closer still (images_v5/light_dance/try_1.png, she fills 52 percent of the frame height). knead_dough had no pass in three tries: the bare lightly floured hands worked in one try but the island wrapped around her hip. One more stills round with a straight island edge spelled out.
- tested (2026-11-21): knead_dough round v6: none of three stills passed (right hands with a wrong island, or a right island with filmed-over hands). Kneading is stopped; the judge suggests editing the hands of try 2 to match try 1 as the only route left.

## Seedance and the 3D scene

(waiting on research and the first test)
- tested (2026-11-21): scripts/render_scene.py renders a 5 second, 540x960, 24 fps layout clip of kitchen_a in headless Chrome in under a minute. Port 8765 was taken on this Mac, so pass --port.
- research (2026-11-21): the linked python-frames video was Blender 5.2 headless with EEVEE driven by one prompt, graded in numpy and ffmpeg. It is stylised, not photoreal (research/link-lexnlin-python-frames.md).
- tested (2026-11-21): a 5 second 480p silent Seedance 2.5 omni reference clip is quoted at 15 credits.
- tested (2026-11-21): first test, three 480p clips of chop_herbs (videos/test_01): Higgsfield accepted her face, identity and kitchen held, the grey layout look did not leak, and the layout camera drift came through. Still as reference, still as start image, figure and no figure all gave near-identical results.
- tested (2026-11-21): review of test 1 (judge/review_video_test_01.md): A 6.8, B 6.7, C 6.3, pass mark 7. All failed on weak chopping motion. Set-up A (references plus figure layout) followed the camera best. Motion must be written as separate strokes with a size and a rate.
- tested (2026-11-21): fixed camera works: with a static layout clip and the tripod wording, the background difference between first and last frame fell from 34.7 to 5.6 (mean absolute pixel difference, top third of frame). videos/test_03/try3_fixed.mp4.
- tested (2026-11-21): Seedance queue time varies a lot: the first three 480p clips took about 4 minutes, the next two took 15 to 20 minutes.
- tested (2026-11-21): fixed-camera chop_herbs passed judge 2 at 7.4: visible strokes, whole blade in view, pile grows, background regions differ by 1.3 to 1.9 between first and last frame (noise level).
- tested (2026-11-21): Seedance 2.5 with a fixed-camera layout clip kept the camera still in all seven 480p clips (under 2 pixels of shift first to last), so the layout clip plus the camera sentence in the prompt works; one caveat is pot_overhead, where the clip opened wider than the approved still.
- tested (2026-11-21): Clear single-motion shots held up best: the profile wash_hands (7.5), chicken turn (7.4) and zucchini slicing with one cut per second and a stated lift height (7.2) all kept hands, tools and the kitchen whole.
- tested (2026-11-21): Big arm moves broke: wipe_flour swept the whole forearm across the face with a limp smeared hand and leaned her body toward the camera (5.6), and knead_dough smeared the hands during the lift and changed the dough shape (6.4).
- tested (2026-11-21): light_dance repeated one two-second sway cycle twice with no half turn, so a sequence of different moves needs each move named with its own timing.
- tested (2026-11-21): motion test on the seven rejected stills: camera fixed in all seven. Passed: wash_hands 7.5, cook_meat_side 7.4, slice_vegetables 7.2, pot_overhead 7.0. Failed: light_dance 6.8 (sway looped), knead_dough 6.4 (hands smeared on lift), wipe_flour 5.6 (forearm swept the face). Motion lines in the config were rewritten from these.
- tested (2026-11-21): first four setting clips all failed judge 2 on the strongest model with the bible checklist: knead_dough 6.9 (mouth open as if talking), wash_hands 7.0 (head cut at the brows, tighter than the still), cook_meat_side 7.3 (a ring appeared on her hand), light_dance 6.2 (no spoon, looked into the lens, ponytail moved). Camera shift was 0 to 1 px in all four. Post repeated every fifth frame at 30 fps; now 24 fps.
- tested (2026-11-21): pot_overhead take 1 PASSED judge 2 at 7.6 (first setting clip to pass). wipe_flour 6.3 failed (wrong arm, forearm over her nose and mouth). slice_vegetables 5.9 failed (rounds stuck to a leaning blade). Neither failed clip opened on its still.
- tested (2026-11-21): take 2 results: wash_hands PASSED 7.4, cook_meat_side PASSED 7.6. knead_dough failed twice (6.2: hands like rubber gloves, dough changes shape) and light_dance failed twice (7.0: a small sway, not a dance, one fixed smile). Both are killed under the two-tries rule pending Garreth. Camera shift 0 px in all.
- tested (2026-11-21): wipe_flour take 2 failed (6.2: still the wrong arm, copied from the stand-in figure in the layout clip; glove-like hand) and slice_vegetables take 2 failed (7.3: knife fixed, but the clip opened wider than its still and showed a different fridge). Final count after two takes each: 3 of 7 passed (pot_overhead, wash_hands, cook_meat_side). The layout clip helps the stills keep one room but can mislead Seedance on pose and framing.
- tested (2026-11-21): third takes with the still as the start frame and no layout clip: slice_vegetables PASSED 7.4, wipe_flour failed 6.2 (glove-like floured hand). Judge 2: dropping the layout clip helped, both clips held the still's view, pose and correct arm. This is now the default video set-up; the Three.js room is used for the master plate and the stills.
- tested (2026-11-21): light_dance take 3 PASSED 7.1 from a closer still as the start frame: hips move about half her shoulder width and she turns once to the range. First batch ends with 5 of 7 settings passed at 480p; wipe_flour and knead_dough are stopped.
- research (2026-11-21): Official Seedance 2.5 docs read in full 2026-11-21 (research/seedance-2-5-official-docs.md). Tags: asset type + number in upload order per type (@Image1, @Video1, @Audio1); one line per asset saying what it gives and what to leave. Limits: 30 images, 10 videos, 10 audio; reference videos 2 to 30 s, 30 s total; recommended 5 to 10 s. Prompt order: asset mapping, one-sentence summary, shot or timestamp lines, constant details; under 1,000 words; positive wording; fixed camera is written 'locked-off camera' or 'static camera'. Officially, real human faces in reference images and videos are blocked on ByteDance's own API; whether Higgsfield blocks them was not documented and is being tested. Higgsfield has draft mode (draft true, then draft_job_id to finalize).
- tested (2026-11-21): Real reference clips pulled 2026-11-21 into refs/video/ (candidates.json). Good: slice_vegetables cand_7, cook_meat_side cand_9. Usable but imperfect: knead_dough cand_7, light_dance cand_12. Weak: pot_overhead cand_2 (hand-held, 4.6 s), wash_hands cand_4 (hands only). Nothing found for wipe_flour.

## Post-production

(waiting on research and the first real clip)
- tested (2026-11-21): first review of the post chain: vignette PI/5.5 was too dark (corners luma 87 against 185), blacks near crushed, grain 9 invisible at phone size, negative unsharp made the 480p upscale softer. Now vignette PI/9, black lift 0.04, grain 15, unsharp +0.15.
- tested (2026-11-21): the crf 18 master with grain is 56 MB for 5 seconds. Send and judge the 6 Mbps share copy (pipeline.py share); files over 30 MB do not reach his phone.
- tested (2026-11-21): vignette measured too dark at both PI/5.5 and PI/9; it is now off.
- tested (2026-11-21): The Higgsfield AI upscale repaints a draft (plaster shirt, inked hair); finish with a plain Lanczos resize. Settings that passed: no sharpening, grain 21, share copy at 17M (keeps about 74 percent of the grain), reframe offset_y -0.019. Small frame repairs (crop a strip, paint out a ring on a few frames) are allowed but the file must go back to the judge.
- tested (2026-11-21): CapCut realism settings from Garreth (temp -3, tint 2, saturation -6, exposure -3, contrast 13, highlight -36, shadow 19, fade 7) are in post.capcut_realism. Translation that passed: eq saturation 1.09, small channel gains, then one net curve as the LAST tone step (0/0.035 0.25/0.275 0.5/0.49 0.75/0.70 1/0.93). Running contrast after the curve crushed the fade and failed. Native 1080p finalize of a draft (draft_job_id, 80 credits) looks more real than the resized draft but is a new take. ffmpeg 60 fps interpolation failed.

## Judge

(waiting on model access)
- research (2026-11-21): the linked 2.5D course reviews with tile sheets instead of full video, one frame per second plus a phone-size sheet, and writes each fix as WHERE, PROBLEM, CHANGE, KEEP (research/link-y0urdumble-course.md).
- research (2026-11-21): the linked content factory article gives no pipeline spec. Its one usable rule: after each failure, write the lesson down as a rule so the next run starts with it (research/link-rileybrown-content-factory.md).
- tested (2026-11-21): round 1 review (judge/review_bakeoff_01.md): the reviewer failed six of seven images. The face sheet sent to Garreth held the Soul 2.0 face, a different woman, next to real candidates with no rejected tag. Rule: a sheet for a person shows only candidates that passed identity, or tags the rest REJECTED, and faces are cropped to the same scale.
- tested (2026-11-21): round 2 review (judge/review_bakeoff_02.md): all six failed. In every image the guiding hand lay flat on the parsley and most blades were tilted or lying flat. Face match ranking: GPT Image 2.6 (8), FLUX 3 (8), Kling Image 4.0 (7), Nano Banana 2.1 (6), Nano Banana Pro (6), Seedream 5 Pro (5).
- tested (2026-11-21): the stills agent judged its own seven images and passed them all; Garreth found many errors (different kitchen per shot, water from nowhere, skillet for a pot, flat light, spotless room). Makers no longer judge.
- decided (2026-11-21): Garreth: 'your vision model is supposed to be able to catch this, use a better model before wasting my time.' Judges now run on the strongest model. Hard rule: nothing a judge has failed is sent to him. The judge had failed plate 2 and I sent it anyway.
- decided (2026-11-21): Garreth: 'Bake in his rules into the QA validator but no on the camera shake.' The guide's rules are now a YES/NO checklist in both judges (config judge.bible_checklist); one NO fails. The camera stays fixed: that is final.


## video_stage.v3.lessons

- tested (2026-11-28): Seedance 2.5 refuses a reference video shorter than 2 seconds (error 422: reference videos must be between 2 and 30 seconds). For a reference shot under 2 s, slow it to just over 2 s and write 'at normal real-time speed' in the prompt.
- tested (2026-11-28): A reference clip with a cut inside it gives a draft with the same jump (apple_chopsticks_jar take 1, 2026-11-28). Find the cuts first (frame difference over about 40 on a 90x160 grey copy) and give Seedance one unbroken piece.
- tested (2026-11-28): Wan 3.0 copied the reference cook's forearm and finger tattoos onto her even though the prompt said bare plain skin (apple_honey_jar wan_take_1, 2026-11-28); Seedance kept the arms bare from the same prompt and reference. With Wan, give a reference with bare arms, or no video reference and the motion in text. Wan 3.0 was better than Seedance on motion and on an already-mixed jar (apple_chopsticks_jar: 3.5 clean seconds against 1.8).
- tested (2026-11-28): Wan 3.0 on Higgsfield (2026-11-28 quotes): 480p and 720p both cost 7.5 credits for 5 s, 1080p costs 15, Prime 480p 12.5. Test at 720p, since it is the same price and the crops come out sharper. Wan added an unasked ending in the last half second of both honey takes; ask for 6 s and cut the last second.
- tested (2026-11-29): Wan 3 10 s from a start frame (2026-11-29, 8 meals): camera stays fixed, room, top and identity hold, but her lids drop to the lash line once she moves (6 of 8), and she stares into the lens when lifting food toward camera or eating. Pulling meat apart turned into pale noodles; counted items (rolls) and tools changed. Output is 30 fps.
- tested (2026-11-29): Seedance 2.5 omni_reference with role start_image (2026-11-29): the echo put the start image under reference_images and frame 1 was a new picture (top colour and food state changed), so start_image did not pin the first frame. Eyes: only a first frame with clearly visible irises (apple) kept them; head-down frames gave no iris all clip. The reference clip's tool (slotted spatula) and toss leaked into the flatbread draft.
- tested (2026-12-01): A real workout short whose performer wears bangles and has a foot tattoo leaks both onto Character 6 through @Video1 even when the prompt lists them as not to take (deck_getup take 1, 2026-12-01). Pick or crop references with bare wrists and feet, or drop @Video1 for a simple move.
- tested (2026-12-01): For a move that ends standing (roll to stand), the first frame must leave room above her standing height; a seated first frame framed tight cut her head off at every stand (deck_getup take 2, 2026-12-01). Seedance also invents a watch unless the prompt says no watch and no fitness tracker on the wrists.
- tested (2026-12-01): When he says a workout clip looks too perfect, writing named flaws into the beats works in one take: a failed first roll and a second rock, a shallow squat with knees drifting in, uneven arms, heels lifting and a balance step on standing (deck_getup take 3, 2026-12-01).

## image_stage

- tested (2026-11-29): Changing only her outfit works as a GPT Image 2.6 edit of the passed frame (Image 1 = frame, Image 2 = character): face, eyes, hands, food and room held in 8 of 8. Ribbed knit came out garbled (ribs forking into a cable scribble); ask for plain smooth jersey or cotton. Stripes waver a little and may crawl in video.

## outdoor first frame

- tested (2026-12-01): Build the whole scene from scratch and name the sun side and shadow direction in the picture and video prompts; editing her into a real frame lit her flat and she read as pasted on (lake yoga 2026-12-01).