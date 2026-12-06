# The V3 guide (gospel)

Garreth sent these four pages on 2026-11-21 with the words "This guy really makes great videos of the people that look realer than yours" and "Take this as gospel and it will help reformat what we have". They come from the same course as the bible in `research/link-adriansolarzz-bible.md` (the "V3 workflow" for Seedance 2.5). The original PDFs are in this folder. Where this guide and an older rule in the config disagree, this guide wins, except for Garreth's own rules (fixed camera, same woman, same kitchen, nothing a judge failed is sent to him).

## 1. The image reference (`1_image_reference.pdf`)

- The image reference has one job: to show Seedance who the character is.
- One strong, very realistic image of the character is enough. She does not need to be in the right pose or the right room in that image.
- The scene comes from the prompt, in one of three ways: describe it, attach a video reference that shows the setting and position, or attach an image of the background.
- Order of work: make the character as realistic as possible first, then place her anywhere.

What this changes for us: we used to build a finished still of her in the kitchen for every shot and animate that still. The guide says to give Seedance her face picture, a picture of the place, and a real video, and let Seedance build the shot.

## 2. The video reference blueprint (`2_video_reference_blueprint.pdf`)

- The rule: every generated video gets a real video reference in the exact style and format wanted.
- Why: a prompt can only describe footage, a reference shows it. Real footage carries small things that cannot be put into words.
- Seedance learns two things from it. How the video is filmed: camera look, how it is recorded (handheld or on a stand), framing, lighting, colour, overall realism. How the person performs: expressions, gestures, eye movement and blinking, head movement, posture, small shifts of the body, pace.
- How to choose it: same format, same kind of shot, similar setting and light, real footage only (never an AI video, it copies the mistakes), the right performance.
- The one-question test: "If my video came out looking exactly like this one, would I be happy?"
- What to tell Seedance: always call the video by its tag (@video1). Say what to take (the filming style and the performance) and what to leave (the person's face, outfit and words). The character comes from @image1.
- Common mistakes: no video reference, a reference in a different format, attaching it without saying what it is for, an AI video as the reference, not using the tag.
- The blueprint: decide the format, find a real video that matches, run the one-question test, attach it as @video1, tell Seedance to take the filming style and the performance, say the character comes from @image1, test in draft mode until it looks right, then upscale the winner.

What this changes for us: our Three.js layout clip was the wrong kind of video reference (a computer-made clip). Video references are now real kitchen footage, one per shot, kept in `refs/video/`.

## 3. Welcome to V3 (`3_welcome_to_v3.pdf`)

- Generate at 480p, upscale to 1080p inside Higgsfield, then raise the frame rate. Then the light realism edit (grain and so on) stays as before.

What this changes for us: no 1080p regeneration at 80 credits a clip. A passed 480p clip is upscaled in Higgsfield.

## 4. The image to JSON prompt (`4_image_to_json_prompt.pdf`)

- A long instruction that makes a model study one photo and write a single JSON prompt (under 18,000 characters, 9:16) detailed enough to recreate it without the photo: face feature by feature, hair down to baby hairs and flyaways, skin with pores and uneven tone, clothing, accessories, pose geometry, environment, lighting, camera (phone look, not studio), composition, colour, realism list, and a list of things to avoid.
- Its rules: describe what is seen, never beautify, never make the face more symmetrical or younger, keep the phone-camera look, no orange and teal grade.

How we use it: to make the one strong character image of Character 6. The JSON is written from her best library photo and saved in `refs/character-6/character_reference.json`.

## Garreth's notes that came with it (2026-11-21)

- "These are good but not great."
- "The room feels cloistered those lamps feel fake."
- "The backgrounds are too complex and come off fake."
- The Seedance research prompt he pasted (official documentation, the reference tags, no guessing) was run; the result is in `research/seedance-2-5-official-docs.md`.
