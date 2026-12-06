# Guide by Adrian Solarz: How to Make AI UGC Look Like NATURAL iPhone Footage

Source: https://x.com/adriansolarzz/status/2124158004287209619 (an X Article, read through ScrapeCreators v1_twitter_tweet). Everything below is what the guide says. Items marked (inference) are mine.

## 1. What the post is
- Author: Adrian Solarz (@adriansolarzz), blue-verified, account created 22 Nov 2024, about 8,353 followers. His bio points to EchoUGC (echougc.com) and one other link.
- Posted: Sat 21 Nov 2026, 15:08 UTC. The tweet body is only the article link.
- Engagement at read time: 233 views, 4 likes, 1 repost, 0 replies, 7 bookmarks, 0 quotes. (Very early; the numbers are tiny and say nothing about the guide's quality.)
- Title: "How to Make AI UGC Look Like NATURAL iPhone Footage (2027)".
- Claim: the workflow "got a lot easier in the last few months", so this is an updated guide. The enabling changes it names: GPT Image 2.6 (released 4 Nov, with saved likenesses) and Seedance 2.5 (holds a character far better than 2.0, about 30 seconds in one pass, native audio). Because the clip is long and has audio, "every mistake in your prompt shows up for 30 seconds instead of 5".
- The guide is for talking-head UGC ads (a woman filming herself on a phone in a bedroom, product shown later). It ends with a pitch for the author's product, EchoUGC. It is NOT about a silent, fixed-camera clip; several of its rules (handheld shake, speech, script, captions, trending audio) conflict with the kitchen pipeline's brief (see section 8 notes).

## 2. The full method, in order
Step 1. Study a real video first (no tool).
- Find a real UGC video in the niche that feels completely natural. Watch it 5 times and write down: where the phone is (handheld, propped on a shelf, on the dashboard); how close the face is; what is in the background; where the light comes from; how the person moves (leaning in, looking away, touching hair); how they talk (pauses, restarts, filler words).
- Purpose: learn what "real" looks like in the niche so prompts describe something specific, not "a generic idea of a person talking". Output: this reference drives everything after.

Step 2. Build the creator in GPT Image 2.6.
- Design with flaws: "a woman in her 20s" gives "the most average stock face ever generated". Write imperfections in.
- Save the likeness under a short name; from then on every image uses an @mention and "the face doesn't drift". (Saved likeness is a GPT Image 2.6 feature; no settings given.)
- Build the first frame: the video starts from an image, so make that image look like the first frame of a real phone video (prompt in section 3).
- In: text prompt (and @mention of the saved creator). Out: a still image used as the Seedance reference/first frame.

Step 3. Seedance 2.5 prompt, always the same 8 blocks in this order: skin texture, anti-polish, lighting, clutter, camera motion, emotional arc, consistency anchor, exclusions. The creator image is passed as @Image1. Full template in section 3.

Step 4. Write a script that sounds spoken (rewrite prompt in section 3). Show the product only after the 8 second mark.

Step 5. Test before paying for 30 seconds. Generate a 2 second test; check face, skin, motion; fix the prompt before the full clip. After 2 failed attempts at a shot, kill it. Plan on 6 to 8 takes to get one worth posting. Use cheap models for rough concept tests.

Step 6. The edit (2 to 3 minutes per video; the prompt gets "around 90%", the edit the last 10%). Details in section 6.

Step 7. The 2 second test on a person who does not know it is AI (section 7).

Then a product pitch for EchoUGC, a "Mistakes" list and an 8-line "Short Version".

## 3. Prompts and realism instructions

### 3a. Creator portrait prompt (GPT Image 2.6)
Structure, in order: "Photorealistic portrait of a woman, 28"; hair (dark brown, messy bun, loose strands); face marks (light freckles on nose and cheeks, slightly uneven eyebrows, a small mark on the chin, no makeup except a little mascara); clothing with a flaw (faded grey crewneck, small stain near the collar); camera (iPhone front camera, arm's length, slightly above eye level, a little off-center); light (soft daylight from a window on her left, natural shadows on the right side of the face); skin ("visible pores around the nose"); negation ("Not a model. Not a professional photo."); background (slightly messy bedroom, out of focus).
Key phrases: "Realistic skin texture with visible pores"; "Not a model. Not a professional photo."; "Light from 1 side only".
The author says the work is done by: freckles, uneven eyebrows, a small mark; a stain on the shirt; off-center framing; light from one side only. "Every one of those is something a real photo has and a render doesn't."

### 3b. First-frame prompt (GPT Image 2.6, uses @[CREATOR])
Structure: pose and phone placement (sitting on the edge of an unmade bed, phone propped on a stack of books at chest height, filming herself); clutter list (clothes over a chair, charger cable on the nightstand, half-empty water glass, hair tie on the duvet); light ("Warm late-afternoon light through blinds from camera-left, soft stripes of shadow on the wall"); camera ("Phone camera quality, slight wide-angle distortion, framing a little too low. Realistic skin texture.").
Author's comment: "Clutter is the most underrated part"; "A clean room reads as a film set"; a charger cable and a hair tie read as an actual bedroom.

### 3c. The 8 Seedance 2.5 blocks (with the author's reasoning)
1. Skin texture. Without it: "smooth, waxy skin that reads as AI in half a second". Text: "Realistic skin texture, visible pores around the nose and cheeks, natural slight unevenness, no filter quality."
2. Anti-polish. Kills the cinematic look; "Telling the model what it should NOT look like carries more weight than describing what it should." Text: "Handheld phone camera feel, casual framing, filmed in a real environment, not a professional set, not cinematic, no color grading."
3. Lighting. Give it its own sentence, "never a word in a list": direction, softness, shadows, how skin looks under it. Example: "Soft warm window light from camera-left, natural shadows across the face, no harsh highlights, skin lit without overexposure."
4. Clutter. Describe the room in specific objects (example: clothes on the chair, charger cable on the nightstand, water glass on the side table, slightly unmade bed). In the template: 3 to 5 specific objects.
5. Camera motion. "Locked-off framing is what production cameras give you. Phones move." Text: "Subtle handheld motion like a propped-up phone, slight micro-shake, occasional tiny reframe, no static locked-off shot."
6. Emotional arc. Without one you get flat delivery for the whole clip, "the fastest way to lose people" on 30 s. Example: tired and a bit annoyed at the start, curious in the middle, relieved at the end, small expression changes, glances away from the camera once while thinking.
7. Consistency anchor. 2.5 holds a character much better than 2.0 but lock it anyway: "Keep her exact appearance from @Image1, no drift, no face changes, no flickering."
8. Exclusions. "Seedance adds things you never asked for", and since 2.5 makes audio natively, exclusions matter more. Text: "No background music, no ambient noise, no text on screen, no captions, no logos, no watermarks."

### 3d. Full Seedance template (order as given)
"@Image1 is the creator. [SCENE]" then skin line; then handheld/not-cinematic line; then [LIGHTING]; then [CLUTTER 3 to 5 objects]; then the micro-shake line ("no static framing"); then [EMOTIONAL ARC]; then `She says: "[SCRIPT]"`; then the consistency line; then the exclusions line ("No background music, no ambient noise, no text on screen, no captions, no logos"). (The template omits "watermarks" and "no color grading"; the block list includes them.)

### 3e. Script rewrite prompt (any text model; model not named)
Structure: "Rewrite this script so it sounds like a real person talking to their phone, not reading." Add 2 or 3 filler words, 1 small restart, at least 1 specific detail (a number, a time, a place); use contractions; vary sentence length; name the product once, maybe twice; remove ad words; keep under 30 seconds spoken; then "Script: [PASTE]".

### 3f. Every realism instruction the author gives, collected
- Camera: iPhone front camera at arm's length, slightly above eye level, a little off-center; phone propped chest height; "slight wide-angle distortion, framing a little too low"; handheld feel, casual framing; micro-shake and occasional tiny reframe; not locked off.
- Lens: only "slight wide-angle distortion". No focal length, f-stop or lens model is given.
- Light: one main source from one side (window, camera-left or her left); natural shadows on the far side of the face; warm late-afternoon light through blinds with striped shadows; no harsh highlights; no overexposure; never even lighting.
- Skin: visible pores around nose and cheeks, slight unevenness, freckles, a small mark, no filter quality, no smooth/waxy skin.
- Texture and imperfection: uneven eyebrows, loose hair strands, stain on a faded shirt, clutter (clothes, charger cable, water glass, hair tie, unmade bed).
- Grain: low-intensity grain added in the edit; subtle or it looks like a filter.
- Colour: warm iPhone grade, soft contrast; "Skip anything that looks color graded"; prompt says "no color grading".
- Avoid: cinematic look, professional set, model/professional-photo look, clean room, perfect symmetrical face, even light, flat expression, text/captions/logos/watermarks/music in the model output.

## 4. Consistency
- Character: build once in GPT Image 2.6 with flaws, save the likeness, refer by @mention in every image. Face is held across shots that way.
- Video: pass the image as @Image1; the template opens with "@Image1 is the creator" and ends with the "Keep her exact appearance from @Image1, no drift, no face changes, no flickering" line. The author says 2.5 holds character "much better than 2.0" but still recommends the anchor.
- Wardrobe: only one example (faded grey crewneck with a stain). No wardrobe-continuity rules given.
- Room and props: the first-frame prompt names the clutter objects, and the Seedance clutter block repeats the same objects (clothes on chair, charger cable on nightstand, water glass, unmade bed). (Inference: that repetition is how the room stays matched between still and video; the author does not state it as a rule.)
- No 3D room replica, depth map or multiple reference images are mentioned. Only one reference image (@Image1).

## 5. Video generation
- Model: Seedance 2.5. Native audio. About 30 seconds in one pass (author says "around 30 seconds in 1 pass").
- Mode: image-to-video from the still ("Your video starts from an image"). The guide does not distinguish reference-image versus first-frame mode; it calls the image both the "first frame" and "@Image1". Resolution, aspect ratio, seed, and other settings are not given.
- Duration: 30 s final; 2 s test first.
- Motion wording: "Subtle handheld motion like a propped-up phone, slight micro-shake, occasional tiny reframe".
- Camera wording: "Handheld phone camera feel, casual framing"; wanted framing "a little too low", slight wide-angle distortion.
- Audio: model generates speech from `She says: "..."`; the exclusions line asks for no background music or ambient noise; trending audio is added afterwards at low volume (section 6).
- Product timing: bring the product in after 8 seconds.

## 6. Post-production
Order as written: (a) add a little shake (light shake effect, low intensity, because AI footage is smoother than a phone); (b) add grain (low intensity); (c) warm iPhone grade with soft contrast; (d) cut the first frame so the video starts mid-movement; (e) native TikTok/Instagram captions, not designed templates; (f) trending audio quietly under the voice (helps TikTok distribution). No tool names, software, or numeric settings are given. No upscaling is mentioned.

## 7. Review and iteration
- 2 s test generation first: check face, skin, motion; change the prompt before paying for the full clip.
- Kill a shot that still fails after 2 attempts.
- Expect 6 to 8 takes for one postable clip.
- Final check: show it to someone who does not know it is AI, ask "Would you scroll past this or watch it?", and watch their face for the first 2 seconds. A squint means something is off, usually one of: skin too smooth, eyes do not blink naturally, room too clean, voice sounds read, light too even. Go back to the step that controls that part (skin: block 1 and portrait prompt; eyes: not addressed; room: clutter; voice: script step; light: lighting block). No vision-model judge or automated review is described.

## 8. Rules, warnings, mistakes
The author's "Mistakes That Get AI UGC Noticed": perfect faces (no freckles, symmetrical); clean rooms; even lighting ("1 main light source and shadows on the other side"); locked-off camera; flat delivery (30 s of one expression); written scripts; fancy captions.
Other warnings: "A woman in her 20s" gives a stock face; do not list lighting as a single word; do not show the product before 8 s; do not generate full 30 s takes on every idea; do not use color-graded looks; keep grain subtle. Closing line: the difference between UGC that converts and UGC that gets scrolled past is "whether you pull the model off its defaults every single time".
Fit note for the kitchen pipeline (inference): the guide asks for handheld shake, speech, captions and trending audio; the pipeline's brief is silent and fixed-camera, so those items do not transfer directly. The skin, anti-polish, single-source light, clutter, consistency-anchor, exclusions and review items do.

## 9. Numbers
- Seedance 2.5: about $0.168 per second; a 30 s take about $5.
- LTX 2.3: about $0.01 per second. Kling 3.0: about $0.10 per second. Plan: cheap models for concept tests, Seedance 2.5 only for the final.
- 2 s test; kill after 2 failed attempts; 6 to 8 takes per postable clip; edit 2 to 3 minutes per video; product after 8 s; script under 30 s.
- GPT Image 2.6 released 4 November. Watch the reference real video 5 times.
- EchoUGC claims: a finished ad in under 10 minutes from one product photo; trained on the author's own ads and organic content that "done billions of views and 12x ROAS" (unverified marketing claim).

## 10. Links and tools
GPT Image 2.6 (creator and first frame, saved likeness with @mention); Seedance 2.5 (video); LTX 2.3 and Kling 3.0 (cheap tests); unnamed shake/grain/grade/trim editor; TikTok and Instagram native captions; trending sounds; EchoUGC (echougc.com; Talking, Demo, Unboxing ad modes). The only link is echougc.com. The article body has no other links or embedded media.

## 11. Images
- g01.jpg (/Users/garreth/asmr-kitchen-pipeline/refs/links/adriansolarzz/g01.jpg, 1200x480, the article cover): a collage of eight TikTok thumbnails of a "Pranking my Italian" AI-video series, plus an iMessage screenshot. Overlay captions (English with an Italian flag): "Pranking my Italian Dad ICE is here for him" (7.2M), "...Mom I called ICE" (5.1M), "...Dad I called ICE" (1.1M), "...Brother ICE pulled up" (680.4K), "...Dad I wrecked his car" (1.4M), "...Brother I got arrested" (902.7K), "...Dad fake warrant" (734.2K), "Telling my Italian Dad it was a prank" (2.3M). View counts are boxed in red. Frames show a man or woman in dark hoodies standing in a hallway or car, a wrecked car, a sleeping man, a police officer in a kitchen, an embrace on a sofa. Right panel: an iMessage thread with "Dad", a photo of an officer with handcuffs, the sent text "He's here", and replies in Italian ("ANGELO!!!", "MA CHE CAZZO FAI", "MI HAI FATTO VENIRE UN INFARTO", "NON È DIVERTENTE") and "tell your mother right now". The cover is social proof for the author's approach; the guide text does not explain it. (The prank concept is unrelated to the kitchen pipeline.)

## 12. Not retrieved
- The article has no inline images or video; only the cover was available.
- No threads, replies or follow-ups from the author: the profile tweet pull (100 most popular posts) held no post about this guide, and the post had 0 replies.
- No video transcript (none attached).
- Not given by the guide: Seedance resolution, aspect ratio, reference mode, seed or other settings; GPT Image 2.6 settings; editing software and numeric shake/grain values; any vision-model judge setup.
- Claim figures (billions of views, 12x ROAS) and model prices were not independently verified.
