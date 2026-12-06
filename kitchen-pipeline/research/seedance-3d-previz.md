# Seedance 2.0 / 2.5 with a 3D previz plus a character image: what sources show

Research date: 2026-11-21. Scope: how practitioners drive Seedance 2.0 and 2.5 (omni reference mode) with a rough 3D scene render and a character image together.

## How to read this

- Every claim carries its source. Engagement numbers are as seen on 2026-11-21.
- Quotes are short fragments of prompt wording. Longer prompts are paraphrased; follow the link for the full text.
- "Inference" marks my reading, not something a source states.
- Provenance: I read the sources in Q1, Q2 and the Reddit thread directly. The official BytePlus doc numbers in Q3, almost all of Q4, and the X sweep and repo details in Q1 and Q5 came from three delegated research passes. I did not re-open those pages myself.
- X search here is Google-indexed, so coverage of X is partial. Reply threads could not be fetched.
- Many write-ups are by vendors (Mitte, Flick, Higgsfield, 3D-Agent, DomoAI, OpenArt-sponsored video). They are flagged where used.

---

## 1. How people use 3D previz as a reference

### 1.1 The dominant pattern: render as reference video, look from images

Almost every source passes the 3D render as a **reference video** (`@video1`) and gets the look from one or more images.

| Source | Render goes in as | Look and identity come from |
|---|---|---|
| @reidhannaford, X, 2026-06-25, 4,528 likes / 541K views: https://x.com/reidhannaford/status/2070145120658137385 | Blender cube-and-mannequin clip, reference video | A Midjourney start image |
| Mitte blog on the same workflow, 2026-06-26 (vendor): https://mitte.ai/blog/how-to-use-blender-with-seedance-2 | `@video1` as camera motion reference | `@image1` named as start frame in the prompt |
| Flick guide by Jaime Yao, June 2026 (vendor): https://flick.art/blog/blender-ai-filmmaking | Blender clip as video reference in Omni Reference | First frame of the render, restyled by an image model, as start frame |
| AI Video School, YouTube, 2026-10-14, 51.5K views / 943 likes (OpenArt sponsored): https://www.youtube.com/watch?v=2QQTLDzAalw | Environment-only graybox video | Character sheet plus an environment reference image |
| Cyber Jungle, YouTube (date and views not captured): https://www.youtube.com/watch?v=3inS3sCunaA | Previz with camera move and a few anchor objects | Character sheets |
| @GeekCatX, X, 2026-09-08, 237 likes / 24.5K views: https://x.com/GeekCatX/status/2097368663661949104 | Blender grey model, 1280x720, 5 s, reference video | Character image plus style image |
| @leo_xiaolei, X article, 2026-11-19, 272 likes / 28.6K views: https://x.com/leo_xiaolei/status/2123305417698922927 | White-model video, reference video | Up to 5 images: character sheet, empty scene plate |
| @cellinlab, X, 2026-10-10, 538 likes / 63K views: https://x.com/cellinlab/status/2108867779021750318 | **Three.js** white-model stage, as video | Appearance reference images |
| Official Seedance 2.5 launch blog, 2026-07-31: https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5 | "Clay render" reference | `@Image` for character, scene, materials, lighting |

Other roles for the render, each less common:

- **Start frame only.** Higgsfield's hosted 3D scene builder ("3D Jutsu") sends a still render to Seedance 2.5 as the start frame, not the animated camera. Its own instructions describe the video as a paid generation "from one render, not a render of the keyed motion". (Higgsfield preset instructions, read via its connector on 2026-11-21.)
- **Restyled first frame plus the clip.** Flick and the Scenario Blender plugin tutorial both make a finished still of the previz's first frame, then send still and playblast together. Scenario: https://learn.scenario.com/mcp/first-session-with-scenario-mcp/article
- **Depth map.** @_OAK200 (X, 2026-07-19, 804 likes) uses a depth-map storyboard for composition with an image for look: https://x.com/_OAK200/status/2078916737895223698. @vladimircherner (X, 2026-11-17, 1 like) assigns a depth video to motion only: https://x.com/vladimircherner/status/2122483604903125437
- **End frame.** I found no source using the 3D render as an end frame.

Official support: Seedance 2.5 names clay render referencing as a feature. The launch blog says users can build spatial structure, poses, motion paths and camera angles "using textureless 3D models".

### 1.2 Prompt wording that ties the references together

- Mitte / Reid (Seedance 2.0): "Use @image1 as the clean start frame. Don't change anything about the frame." Then: "Use @video1 as a camera motion reference." The prompt then describes the action and repeats the camera move in words.
- Flick: "Reference the character's actions and camera language from @Video."
- Official 2.5 blog example: "Refer to @Clay Render 1 for camera movement, pacing, shot-size transitions, subject trajectory, and blocking." A second sentence gives `@Image 2` the character design, scene, materials and lighting.
- BytePlus 2.5 prompt guide: use the clay-model video as the only reference for camera, rhythm, trajectory and blocking, and "Do not reference its visual content." https://docs.byteplus.com/en/docs/ModelArk/seedance-2-5-prompt-guide
- BytePlus 2.0 prompt guide, the split closest to this pipeline: girl in `@Image 1` as main character, `@Image 2` as scene style, and "refer to the camera movement in @Video 1". https://docs.byteplus.com/en/docs/ModelArk/seedance-2-0-prompt-guide
- AI Video School (full prompt on https://aivideoschool.xyz/tutorials/blender-graybox-seedance-2-5-openart-workflow/): `@video1` "controls camera movement, framing, timing, character blocking, spatial relationships". It adds that terrain should "not replicate the sharp geometry of the previz video". `@image1` supplies identity and clothing; `@image2` supplies environment and "photographic treatment".
- varg-previz template (open source, see Q5): copy from `@video1` "ONLY the camera", the cut timing and the blocking, and "Do not copy its look: no flat grey shapes, no 3D render style".
- @leo_xiaolei (translated): the mannequins and geometry "only stand for position and action", do not copy their look. He also states which colour mannequin is which character.
- @GeekCatX: the prompt must say which grey block is what and "do not keep the grey-model texture" (不要保留灰模质感).
- Jimeng manual as summarised by @BiteyeCN (X, 2026-08-03, 19 likes): `@image1` locks identity and wardrobe, `@video1` is camera reference only. https://x.com/BiteyeCN/status/2084198339403210763
- Cyber Jungle: the previz is "camera movement and blocking reference only", later tightened to copy only the camera path.

### 1.3 What goes wrong, and what sources say fixed it

**The render's look leaks into the output.**
- Reddit, u/Roxas_yzf, r/Seedance_AI, 2026-10-30, score 8 / 21 comments: with a Blender render or sketch as a guide, "realism drops sharply", even when told to use it for composition only. https://www.reddit.com/r/Seedance_AI/comments/1xjbb6v/3d_guides_seem_to_hurt_realism_how_does_seedance/
- Same thread, u/imlo2 (says 2,500+ Seedance videos): room references tend to come out looking like 3D renders. Better luck with things made to look like a storyboard or "a few colored blocks".
- Same thread, u/sharktank123456: keep the render as low detail as possible. "Grey shaded (or clay shaded) renders work the best. No textures!"
- Same thread, u/jmbirn: "All of your references count", not only in the ways you ask.
- Same thread, u/Cheap_Success9781: only a lit location reference plus a character sheet gave "true realism"; clay renders dropped quality "massively".
- AI Video School: graybox plus character sheet alone gave geometric boulders and pyramid mountains. Adding a photoreal environment image fixed it.
- varg-previz tested lesson: with no image references the mannequin became a "toy" person despite the instruction. Every run needs an image reference for each character.
- @cellinlab: first rounds from the Three.js stage "looked like toys"; adding reference images fixed it.
- varg-previz: one run returned the previz itself re-encoded. Their fix was a greyscale reference plus a line that the result must not look like `@video1`.
- Code Video Model tech report: video models "tend to copy the flat appearance of the proxy video". https://code-video-model.github.io/

**The stand-in figure makes people move like puppets.**
- Cyber Jungle: with blocky figures in the previz, characters "move like puppets". Prompting for natural movement did not help. Removing the figures and keeping only camera move plus "object anchors" did.
- AI Video School credits that tip and renders an environment-only version.
- Noage Lab, YouTube, about 4.2K views (https://www.youtube.com/watch?v=EPYC8jQmWBg): tested Blender, Cinema 4D and Unreal clay scenes. Stiffness in the reference showed up in the result. Removing the leg animation so the body slides as one solid object gave a more convincing walk.
- A commenter on the AI Video School video (17 likes): make the figure "one single color" and describe the action in text.
- The opposite position also has support: @GeekCatX, @leo_xiaolei, varg-previz and CozyClay keep a grey figure and label it. CozyClay's guide: "Keep the figure grey so it invents the person". https://cozyclay.org/seedance-camera-control/

**Layout and background references.**
- u/imlo2: a strong background image "locks the model" to that view and can override the prompted camera. He reports 4 of 5 clips broken with background references versus about 1 of 5 with text plus character reference.
- u/Roxas_yzf's planned fix: make the strong image the first frame, and match it exactly to the first frame of the 3D video reference.
- @leo_xiaolei: a reference image showing a later story beat made the model play that beat early. He switched to empty scene plates.
- @GeekCatX: keep the ground and occluders in the previz.
- CozyClay: outlines, gizmos and the ground grid "can come back in the generation as an object".
- Higgsfield's tutorial (YouTube, about 927K views, vendor: https://www.youtube.com/watch?v=OiULPvTJ-0E) leaves a liquid scene blank in the blockout and lets the model fill it.

**Accuracy of the match.**
- @reidhannaford, 2026-06-29, 1,623 likes: Seedance "still isn't perfect at matching the reference but it's close". https://x.com/reidhannaford/status/2071595581508563168. Mitte reports he ran 16 takes and spliced two.
- varg-previz: cut timing, camera move and blocking held; framing came out looser, so they frame one size tighter.
- @leo_xiaolei: a looping walk cycle that snapped back in the previz became jump cuts in the output.
- @aiwarts (X article, 2026-08-18, 5 likes): the same prompt without the white-model video came back with the opposite shooting direction. https://x.com/aiwarts/status/2089710688151191773

**Clip length for the reference.**
- CozyClay: typically 3 to 5 seconds; longer references drift toward the end.
- Toonkit FAQ (vendor): 3 to 5 second simple moves are most reliable. https://toonkit.io/en/models/seedance-blender
- @GeekCatX: split camera moves longer than 5 to 8 seconds.
- varg-previz: runs of 4 to 11 seconds.
- Counter-examples at 17 to 30 seconds exist (@leo_xiaolei, AI Video School, Higgsfield), with more retakes reported.

### 1.4 Other models

- Flick says Kling O3 also follows a Blender motion reference in its Omni Reference, and that Wan 2.2 VACE takes depth and pose control video locally.
- The Blockout repo ships profiles for Seedance 2.0, Veo 3.1, Kling, LTX and Wan (Q5).
- I found no practitioner posts with results for Veo or Gemini Omni driven by a 3D previz.

---

## 2. Image as reference versus image as start frame

No source ran a controlled Seedance comparison of the two for realism. What exists:

**Start frame**
- HeyGen X article, 2026-04-06, 537 likes: with a first frame, the model reads the image "for composition and identity". https://x.com/HeyGen/status/2041295005462245471
- DomoAI (vendor): Image 1 as opening frame also fixes where the camera starts and where the light comes from. https://www.domoai.app/blog/seedance-2-5-character-consistency
- @maxxmalist, X, 2026-11-05: "it all comes down to a high-quality first frame". https://x.com/maxxmalist/status/2118413387097096309
- Flick: the character is locked into the start frame and carried through the clip.

**Reference image**
- u/siddomaxx, r/aivideos, 2026-04-16, score 5: the same reference image on every generation reduced drift more than any prompt technique. Close shots drift more visibly than medium or wide. https://www.reddit.com/r/aivideos/comments/1smtzb9/seedance_20_character_consistency_across_shots/
- u/InspectionLimp2595, r/VeniceAI, 2026-06-11, score 2: with a video reference and an image reference together, Seedance 2.0 followed the motion but sometimes ignored the face and body in the image. https://www.reddit.com/r/VeniceAI/comments/1u304wu/in_seedance_20_r2v_reference_images_such_as_the/
- u/jmbirn: lighting on a character sheet carries into the scene.
- u/ElasticAIGirl, r/seedance2pro, 2026-04-21, score 18: same prompt and seed; the no-reference version acted more naturally, the reference versions held identity better. https://www.reddit.com/r/seedance2pro/comments/1sraaig/do_reference_images_make_characters_worse_actors/
- BytePlus 2.0 prompt guide: use a headshot plus one full-body image; multi-view character images are "not recommended".
- DomoAI: a faces-only reference needs an exclusion clause or it fights the first frame. Their wording: "Do not recreate its framing, composition, or lighting."

**Caveats**
- DomoAI's "one anchor drifts, two anchors hold" evidence is a 152-take test on LTX-2.5 and MiniMax H3, not Seedance.
- CellCog (vendor): a static straight-on close-up reads as AI; side profile, medium-wide and hands-only shots read as footage. https://cellcog.ai/blog/seedance-2-5-face-likeness-character-consistency/
- u/Aggravating_Yam_5784, r/Seedance_AI, 2026-10-23, score 13: direct 1080p sometimes looked like a more refined version of the reference than an upgraded 480p draft. Unresolved in the thread. https://www.reddit.com/r/Seedance_AI/comments/1xdhfih/does_generating_seedance_25_directly_in_1080p/

Inference: sources agree that a start frame fixes composition, light and identity for the opening, and that a reference image is looser. None measured which one looks more real.

---

## 3. Limits that matter

### 3.1 Mode rule that affects this pipeline

BytePlus API doc: first-frame mode, first-and-last-frame mode and omni reference "are mutually exclusive scenarios and cannot be mixed". https://docs.byteplus.com/en/docs/ModelArk/create-video-generation-task-api

- Official workaround: name a reference image as the first or last frame in the prompt.
- Replicate's Seedance 2.0 page states the same exclusion. https://replicate.com/bytedance/seedance-2.0
- Inference: the "start frame plus video reference" setups on Mitte and Flick work this way underneath. Reid's prompt names `@image1` as the start frame in text, which fits.
- First-frame mode on 2.5 forces the output ratio to follow the image. Omni reference has no ratio constraint.

### 3.2 Numbers (official BytePlus docs unless noted)

| | Seedance 2.0 | Seedance 2.5 |
|---|---|---|
| Reference images | 1 to 9 | 1 to 30 (Flash: 10) |
| Reference videos | 3; each 2 to 15 s, 15 s total | 10 (Flash: 5); each 2 to 30 s, 30 s total |
| Reference audio | 3 | 10 |
| Output length | 4 to 15 s | 4 to 30 s |
| Output resolution | 480p, 720p; 1080p and 4K on top tier | 480p, 720p; 1080p and 4K on top tier |
| Aspect ratios | 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 | Same plus adaptive |

- Reference images: sides 300 to 6000 px, aspect 0.4 to 2.5, under 30 MB.
- Reference videos: mp4 or mov, 24 to 60 fps, sides 300 to 6000 px, up to 200 MB each.
- fal is tighter on 2.0: reference videos 50 MB total and roughly 480p to 720p; 12 files total. https://fal.ai/models/bytedance/seedance-2.0/reference-to-video/api
- Silent output: `generate_audio: false`. Default is true.
- Draft mode (2.5): 480p only, upgradable later. Cyber Jungle reports 450 credits versus 720 for the same work without drafts.
- Docs recommend 4 to 5 assets in total, not the full limit.
- Output fps is not stated in the docs read.
- A reference video adds cost: a commenter on the AI Video School video notes a 17 s previs made a 17 s clip expensive to re-roll.

### 3.3 Tags

- Numbering follows upload order, per type: `@Image1`, `@Video1`, `@Audio1`.
- BytePlus 2.0 guide writes "@Image 1"; 2.5 examples write "@Image1". Replicate uses "[Image1]".
- Docs warn that an unlabelled role lets the model borrow anything. Runway's guide says the same. https://runway.com/resources/seedance-2-0-prompt-guide

### 3.4 Face rule (a likely blocker for a photoreal woman reference)

- BytePlus: the 2.0 and 2.5 series "do not support directly uploading reference images/videos that contain real human faces". https://docs.byteplus.com/en/docs/ModelArk/seedance-portrait-asset-guide
- Allowed routes: preset digital characters, authorised real-person assets, and trusted outputs (Seedance 2.x videos, and Seedream 5.0 images from the same account within 30 days, unedited).
- The filter also catches AI-made faces. u/NAS-Daiquiri, r/Seedance_AI, 2026-11-18, score 6 / 28 comments: https://www.reddit.com/r/Seedance_AI/comments/1xz76d0/seedance_25_rejecting_fictional_aigenerated_faces/
- Hosts differ. u/jmbirn in that thread: fal blocks even semi-realistic people; Magnific, Beeble and Venice allowed his.
- u/Fresh-Resolution182, r/Seedance_AI, 2026-09-01, score 89: faint guide lines over the face got a rejected reference accepted. https://www.reddit.com/r/Seedance_AI/comments/1w47wif/testing_a_small_trick_for_better_character/

### 3.5 Failure modes

Documented by ByteDance (2.0 prompt guide FAQ):
- Subtitles cannot be fully prevented, and are more likely in portrait than landscape.
- Stray watermarks or logos can appear.
- Precise second-level timing is unstable on 2.0. One camera move per shot is advised.
- The 2.5 launch blog concedes room to improve on "physical plausibility of complex motions".

Reported by users:
- Hands in real footage: u/Practical_Low29, r/Seedance_AI, 2026-05-29, score 108: real footage exposes "finger count, knife angle, grip". A storyboard image fixed shot-to-shot changes. https://www.reddit.com/r/Seedance_AI/comments/1tqpp6o/
- Fingers: u/Key_Principle_5925, r/aivideos, 2026-09-30, score 56: 2.5 failed a finger-counting test. https://www.reddit.com/r/aivideos/comments/1wu62wr/same_reference_same_prompt_seedance_25_failed/
- Cooking steps: u/Few-Profession421, 2026-06-30, score 4: it will "blend, skip, and reorder steps". https://www.reddit.com/r/Seedance_AI/comments/1ujghfp/forced_seedance_to_cook_a_full_biryani_in_the/
- Unwanted music on 2.5: u/AIIO2_SPACESHIP, 2026-11-15, score 7 / 35 comments: about 80% of clips come back clean. https://www.reddit.com/r/Seedance_AI/comments/1xwzsdj/seedance_25_keeps_adding_faint_background_music/
- Slow motion: duplicate frames on slow-moving objects (u/sharktank123456, 2026-06-24, score 5). https://www.reddit.com/r/Seedance_AI/comments/1ueo038/seedance_20_duplicate_frames_or_nearly_identical/
- Output moderation on 2.5: one user reports 3 of 4 generations failing (2026-11-10, score 2). https://www.reddit.com/r/seedance/comments/1xsvc35/my_experience_in_sd25_frequent_failures_excessive/

Not found: Seedance-specific reports on knives cutting through food, pouring liquids, steam, or ingredients vanishing.

---

## 4. Prompt patterns credited for handheld, documentary, textured footage

Almost all evidence here is a poster's own clip plus their claim. No A/B tests.

**Wording credited for the look**
- videoai.me, Paul Grisel, 2026-04-08 (vendor): anchor "Filmed with iPhone", then "handheld shaky energy", a named light source such as "window light", one artifact, and "casual framing". https://videoai.me/blog/seedance-2-0-iphone-look
- u/Fresh-Resolution182, r/Seedance_AI, 2026-09-03, 45 up / 36 comments (2.5, 9:16): "constant subtle handheld tremor", "occasional autofocus hunting", "slight sensor noise", "No ring light or beauty lighting". A commenter still called the character "plastic". https://www.reddit.com/r/Seedance_AI/comments/1w5v1p6/
- @beechinour X article, 2026-08-06, 553 likes / 372K views: "no gimbal smoothing"; "the imperfections ARE the realism". https://x.com/beechinour/status/2085364884154560549
- Shoty (no author or engagement): "autofocus breathing, rolling shutter wobble, no color grading". https://www.shoty.ai/community/use-cases/realistic
- seedancemini gallery: "unprocessed iPhone handheld footage" with camera settings "set to auto". https://seedancemini.com/user-guide/seedance-2-0-mini-prompt
- u/Additional-Garage259, 2026-11-14, 2 up: "Describe the *footage*, not the device". Naming a phone on a tripod made the phone appear in shot. https://www.reddit.com/r/Seedance_AI/comments/1xrlfzt/

**Recording real motion instead of prompting it**
- @maxprokopp, X, 2026-06-29, 1,492 likes / 280K views: handheld shake is "hard to describe or prompt", so he records real phone motion in a staged 3D space and feeds it as the video reference. https://x.com/maxprokopp/status/2071658167453515933
- Reid hooked a phone to Blender as a virtual camera for the same reason; his post says Seedance "nailed the gritty handheld feel" (2026-06-26, 1,292 likes). https://x.com/reidhannaford/status/2070507963429671062
- Higgsfield's tutorial asks the agent to add subtle handheld sway to the Blender camera.

**Wording sources say to drop**
- videoai.me: "cinematic, polished, or professional" push toward studio gear.
- @maxxmalist, X, 2026-11-05, 430 likes: no general phrases like "high quality" or "cinematic". https://x.com/maxxmalist/status/2118433993486205051
- @jasonzhou1993 X article, 2026-09-15, 386 likes / 221K views: "4K, 8K, ultra detailed" gives an over-sharpened look (said of the image step). https://x.com/jasonzhou1993/status/2099837130927427989
- Counter-evidence: @Zyvex_0x, 2026-11-18, 1,089 likes / 5.57M views keeps an ARRI camera block inside a camcorder prompt. https://x.com/Zyvex_0x/status/2123082883556335933

**Look comes from the reference**
- CellCog: anything visible in a reference beats any "no X" in the prompt.
- @jakecastilloooo X article, 2026-10-07, 1,026 likes / 325K views: polished references feel unbelievable; start from a real UGC frame. https://x.com/jakecastilloooo/status/2107873317369581751
- Opposing: u/Fresh-Resolution182 says the look is mostly in the prompt.

**Silence and no text**
- API: `generate_audio: false` returns a silent video.
- Prompt lines seen: "No music, No logo, no text on screen" (videoai.me); "keep it subtitle-free" (BytePlus).
- u/dmdbGroup (1 up): negations are "a coin toss"; a positive line such as "only quiet room tone" works better.

**Kitchen prompts with results**
- u/mementomori2344323, r/Seedance_AI, 2026-08-26, 26 up / 21 comments (2.5, character reference, landscape): "autofocus briefly hunting between her face and the food"; a single warm pendant light; "correct knife grip with curled guiding fingers". No verdict from the poster. https://www.reddit.com/r/Seedance_AI/comments/1vytd7t/
- u/DataGirlTraining, 2026-07-29, 8 up (2.0, POV wok): limits visible hands to one and asks for slight natural handheld movement. https://www.reddit.com/r/seedance2pro/comments/1v9zt3o/
- The highest-engagement cooking prompt found is glossy anime, not handheld (@Goodmanprotocol, 2026-09-12, 4,908 likes / 10.5M views). https://x.com/Goodmanprotocol/status/2098845134326808734

---

## 5. Open source and shared previz-to-video tools

**Three.js based**
- **varg-previz** (vargHQ), MIT, 3 stars, last push 2026-11-03: https://github.com/vargHQ/code2video-templates/tree/master/varg-previz
  - Three.js r169 grey-box previz with a posable mannequin, no build step.
  - Exports clean clips (480 px short side, 24 fps, no HUD) and builds Seedance 2.5 requests with the clip as `@video1` and images as `@image1…`, 480p, audio off.
  - Ships the prompt template and tested lessons quoted in Q1.
- **CozyClay**, AGPL-3.0, 2,052 stars, pushed 2026-11-21: https://github.com/HaD0Yun/CozyClay
  - Three.js and react-three-fiber, in the browser.
  - Exports a keyframe pack: first and last frame, greybox clip, camera, prompt, plus depth and normal passes.
  - Guide: first frame for locked-off shots, reference clip for camera moves; "Do not describe the camera again in words". https://cozyclay.org/seedance-camera-control/
- **Blockout**, Apache-2.0, 199 stars (Electron and Three.js): https://github.com/wassermanproductions/blockout
  - Per shot: reference mp4, depth and normal passes, first and last stills, and a prompt file. Profiles for Seedance 2.0, Veo 3.1, Kling, LTX, Wan.
- **Code Video Model** (research), Apache-2.0, 785 stars: https://github.com/code-video-model/CodeVideoModel
  - A coding agent writes Three.js programs that render proxy videos; a video model follows the proxy while taking a reference image's look. Announced on X 2026-10-12, 576 likes: https://x.com/guocheng_qian/status/2109445639323140401
  - Uses MiniMax-H3 with a custom sampling schedule, not Seedance. Needs a CUDA GPU.
- **feicaiclub/previz**, MIT, 14 stars: Three.js white-model skill for coding agents; delivers HTML and PNG only.
- **bloomway-world-director**, MIT, 20 stars: Three.js blockout, no video-model handoff.

**Not Three.js**
- **film-space** (iPhone ARKit staging app), 236 stars, **no licence file**: https://github.com/maxprokopp/film-space. Records the staged scene with real handheld motion for use as a camera reference.
- **Scenario Blender plugin**, GPL-3.0, 1,066 stars; needs a paid Scenario key: https://github.com/scenario-labs/blender-plugin. Announced on X 2026-10-14, 3,776 likes: https://x.com/emmanuel_2m/status/2110342352665473156
- AI Video School's ChatGPT-plus-Blender review-room prompt and sample graybox: https://aivideoschool.xyz/tutorials/blender-graybox-seedance-2-5-openart-workflow/
- 3D-Agent (paid, vendor post): https://dev.to/glglgl/seedance-25-camera-control-block-out-ai-film-shots-in-blender-first-2i7f

---

## Gaps

- No source shows this exact job: silent 9:16 handheld kitchen b-roll from a 3D previz plus a photoreal character image.
- No controlled Seedance test of reference image versus start frame for realism or identity.
- No Seedance-specific reports on knives, pouring, steam or vanishing ingredients.
- Sources disagree on whether to keep a stand-in figure. The "remove it" camp and the "keep it grey and label it" camp both show working results.
- Sources disagree on realism cost. Launch-era X posts show strong results; the Reddit thread and two repos report the render's look leaking in.
- Whether a depth render beats a clay render was asked in the Reddit thread and not answered with a test.
- Reply threads on X (where several creators posted their full prompts) and the BytePlus 2.5 prompt guide's full text were not retrieved in full.
- Output fps for Seedance is not stated in the docs read.

---

## Ten most useful links

1. Official Seedance 2.5 launch blog, clay render reference and prompt examples: https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5
2. BytePlus Seedance 2.5 prompt guide, clay-model wording: https://docs.byteplus.com/en/docs/ModelArk/seedance-2-5-prompt-guide
3. BytePlus video task API doc, mode exclusivity and input limits: https://docs.byteplus.com/en/docs/ModelArk/create-video-generation-task-api
4. BytePlus portrait asset guide, the face rule: https://docs.byteplus.com/en/docs/ModelArk/seedance-portrait-asset-guide
5. Mitte write-up of the Blender workflow with the full prompt: https://mitte.ai/blog/how-to-use-blender-with-seedance-2
6. varg-previz, Three.js grey-box to Seedance 2.5 with tested lessons: https://github.com/vargHQ/code2video-templates/tree/master/varg-previz
7. CozyClay Seedance camera-control guide: https://cozyclay.org/seedance-camera-control/
8. Reddit thread "3D guides seem to hurt realism": https://www.reddit.com/r/Seedance_AI/comments/1xjbb6v/3d_guides_seem_to_hurt_realism_how_does_seedance/
9. AI Video School tutorial page with graybox video and full prompt: https://aivideoschool.xyz/tutorials/blender-graybox-seedance-2-5-openart-workflow/
10. @leo_xiaolei X article on a white-model anime episode, failures and fixes: https://x.com/leo_xiaolei/status/2123305417698922927
