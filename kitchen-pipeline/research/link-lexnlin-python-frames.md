# LexnLin "every frame is python" video: what it shows and how it was made

Source post: https://x.com/LexnLin/status/2119558994352304202 (Leon Lin, posted 2026-11-08 22:33 UTC; text: "this might be the best thing i've built with opus 5.5 / every frame is python, no 3D assets were used"; 2,446 likes, 129k views and 120 replies at the time of fetch). The video is 36.5 s, 1920x1080, 16:9.

## What the video shows

Based on the contact sheet (12 frames, /Users/garreth/asmr-kitchen-pipeline/refs/links/lexnlin/frames/sheet.jpg). I did not open the single frames f00 to f11 or the video file itself, so this is a read of low-resolution thumbnails.

- **Sequence:** near-black opening, then a mechanical montage (gear teeth, a spinning wheel with a brass hub), a dark garage-like space with a teal-silver hypercar on a wet floor, a car on a rain-dark road with a red tail light, a red-lit car driving through a misty landscape, a car in a red-rock canyon, a soft white haze dissolve, then a stylised temple scene with a clock and clouds, a desk with a cutting mat, a pocket watch and a postcard of the temple, a close-up of an open pocket watch on blue gear-printed paper, and a dim title card that reads roughly "...MENT" over gears.
- **Subject:** a futuristic hypercar (the main recurring object), clockwork and gears, a pocket watch, and an architectural temple with a clock tower.
- **Style:** stylised CG, not photoreal. Materials look plausibly physical (wet reflections, bloom, soft haze, shallow depth of field), but the environments are clearly synthetic, with simple geometry and flat-looking sky and foliage. The temple reads as a low-poly or illustrated 3D scene, not a claymation or live-action image.
- **Lighting:** mostly low-key. Warm rim or key light on metal, teal and cool blue fills, saturated red tail lights and red rock as accents, and volumetric fog or haze in the car scenes.
- **Textures:** polished metal, wet asphalt, brass and gear teeth, paper and mat surfaces on the desk.
- **Camera:** smooth dolly and orbit moves on the car, a push-in on the wheel, motion blur on the fast car shots, and a handheld-feeling close-up on the pocket watch.
- **Framing:** the frames have black bars top and bottom, so the picture is a cinematic crop inside the 16:9 file.

## The method as the author describes it

Two posts by the author, both on 2026-11-08:

1. **Original post** (https://x.com/LexnLin/status/2119558994352304202): "every frame is python, no 3D assets were used."

2. **Self-reply with the breakdown** (https://x.com/LexnLin/status/2119558997162287560, 22:33:39 UTC, a reply to the original, quoting https://x.com/Ror_Fly/status/2107210846673977423). Its full text, as returned by the note-tweet field:
   - "opus 5.5 xhigh ultracode, one prompt and some slight steering"
   - "Blender 5.2 running headless, EEVEE"
   - "the edit, color grade and sound mix are code too (numpy + ffmpeg)"
   - "I used this as a reference for the car scene: [the Ror_Fly post]"
   - "apply creative transitions and generated images of the 3d temple and the gears"
   - "used my /cook skill (on my github)"

What this tells us, reported as the author's own words:
- **Renderer:** Blender 5.2, run headless, using the EEVEE engine. The author does not say whether the scene is built with Blender's Python API (bpy); that is a guess, but it is the usual way to drive headless Blender from code.
- **Edit, grade and audio:** numpy and ffmpeg, all written as code.
- **Authoring:** a single Claude Opus 5.5 run at "xhigh" effort with one prompt and light steering, driven by a "/cook" skill that the author has on GitHub.
- **Car reference:** the car scene used the Ror_Fly post as a visual reference. That post's text describes a different workflow (Three.js blocking references, Seedance and Midjourney), so it is context for the car look, not the author's method.

Tension in the sources: the original post says "every frame is python, no 3D assets were used," while the reply says "generated images of the 3d temple and the gears" were applied. This may mean the temple and gears are generated images layered in, not rendered in Blender. Not resolved by the sources.

Not described by the author: ray marching, a software rasteriser, shaders, material and lighting setup, render time per frame or in total, and whether any AI image model was used beyond the reply's wording.

## Code or repo links

- Author's GitHub profile: github.com/Leonxlnx/ (from the author's bio, returned in the post data). I did not open it.
- The "/cook skill (on my github)" is named, but the post text does not include a repo URL. I could not confirm which repo holds it. Not verified.
- No repository for the video itself was linked in the posts I read.

## Other posts checked

- The handle timeline (last ~100 popular posts, returned as 5) had no posts between 2026-11-08 and 2026-11-15 besides the two above. Newest returned: 2026-11-20.
- Searches surfaced the two 2026-11-08 posts only. No other follow-up post explaining the method was found in the search results.
- Replies to the original (120 at fetch time) could not be read: the available tools return the tweet, not its reply thread. The 3 replies to the self-reply and any reply-thread answers from the author are unknown.

## What is unknown

- Exact Blender scene setup, lighting and materials, render time per frame or in total, and whether the car, temple and gears are Blender geometry or generated images.
- Whether the "/cook" skill is public, and its repo name.
- Whether the author shared code, a repo or a prompt in the replies to the original post.
- Whether the "generated images" note means any AI image model was used in the final frames.
- Whether the frames I read from the contact sheet match the full-resolution video (the description above is from thumbnails).

Credits used on ScrapeCreators for this task: 6 calls (1 per call).
