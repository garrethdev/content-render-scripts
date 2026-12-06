# Seedance 2.5: what the official documentation says

Researched on 2026-11-21. Every finding below names its source and labels it OFFICIAL (ByteDance, Volcengine, BytePlus, Dreamina or Jimeng), PLATFORM (Higgsfield) or THIRD PARTY. Where no official source answers a question, this report says "not documented" instead of guessing. The pages were read in full in a browser, not from search snippets.

## Sources read

| Label | Source | Notes |
| --- | --- | --- |
| OFFICIAL | BytePlus ModelArk, "Dreamina Seedance 2.5 series prompt guide": https://docs.byteplus.com/en/docs/ModelArk/seedance-2-5-prompt-guide (Markdown copy at https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seedance-2-5-prompt-guide.md) | Last updated 2026-11-19. This is the main 2.5 prompting document. |
| OFFICIAL | BytePlus ModelArk, "Dreamina Seedance 2.5 series tutorial": https://docs.byteplus.com/en/docs/ModelArk/seedance-2-5 | Last updated 2026-11-19. Task types, limits, formats, output specs. |
| OFFICIAL | BytePlus ModelArk API reference, "Create a video generation task": https://ai.byteplus.com/ark/region:ap-southeast-1/docs/create-video-generation-task-api.md | Every request parameter, roles, file limits. |
| OFFICIAL | BytePlus ModelArk, "Video generation tutorial": https://ai.byteplus.com/ark/region:ap-southeast-1/docs/video-generation-tutorial.md | Capability table with frame rate. |
| OFFICIAL | BytePlus ModelArk, "Dreamina Seedance 2.0 series prompt guide": https://docs.byteplus.com/en/docs/ModelArk/seedance-2-0-prompt-guide | The 2.5 guide says subject, motion, audio and style reference usage is "consistent with Seedance 2.0" and points here. |
| OFFICIAL | BytePlus ModelArk, "Create portrait videos with Dreamina Seedance models": https://docs.byteplus.com/en/docs/ModelArk/seedance-portrait-asset-guide | Real-face rules. |
| OFFICIAL | BytePlus ModelArk, "Error codes": https://ai.byteplus.com/ark/region:ap-southeast-1/docs/error-codes.md | Moderation error names. |
| OFFICIAL | BytePlus ModelArk, "Digital character library" and "Copyright and Portrait Feature Usage Rules" (avatar-library.md, copyright_and_portrait_feature_usage_rules.md under the same docs host) | Preset characters and licensed portrait rules. |
| OFFICIAL | Volcengine Ark (Chinese), "Doubao Seedance 2.5 系列提示词指南": https://docs.volcengine.com/docs/ark/seedance-2-5-prompt-guide?lang=zh | Read and translated. It matches the BytePlus English guide section for section. |
| OFFICIAL | ByteDance Feishu document linked from the Volcengine guide as "Seedance 2.5 系列提示词模板", titled "Seedance 2.5 提示词撰写指南" (last updated Sep 21): https://bytedance.larkoffice.com/docx/OsiUdR1OxoDqvnxsK8LczYx7nPd | Read and translated. It holds the detailed templates. Some nested template blocks did not render in the browser, so a few templates are incomplete in my copy. |
| OFFICIAL (marketing) | Dreamina (CapCut), "Seedance 2.5 Prompt Guide", dated 2026-10-24: https://dreamina.capcut.com/seedance/seedance-2-5-prompt | A promotional page on ByteDance's Dreamina site. It is less precise than the ModelArk docs. |
| OFFICIAL (marketing) | Dreamina (CapCut), "Dreamina Video Reference FAQ", dated 2026-09-30: https://dreamina.capcut.com/ai-video/ai-video-reference-inputs-faq | Says to use the labels shown in your workspace. |
| PLATFORM | Higgsfield MCP tool `models_explore`, action `get`, model_id `seedance_2_5` (called 2026-11-21) | This is how the pipeline actually calls the model. |
| PLATFORM | Higgsfield, "Seedance 2.5 Prompt Guide": https://higgsfield.ai/enterprise-help-center/platform/seedance-prompt-guides | An English re-host of the ByteDance Feishu writing guide. |
| PLATFORM | Higgsfield help, "How to Use Seedance on Higgsfield": https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-use-seedance | Plan limits and the in-app @ picker. |
| PLATFORM | Higgsfield blog, "Seedance 2.5 on Higgsfield in 2026": https://higgsfield.ai/blog/seedance-2-5-on-higgsfield-2026 and "Higgsfield CLI": https://higgsfield.ai/blog/higgsfield-cli | Pricing and CLI flags. |

Third-party guides (fal.ai, Luma, Atlas Cloud, dev.to and others) turned up in searches. I did not use them as sources for any rule below, because the official pages answered the same questions.

One naming note: BytePlus calls the model "Dreamina Seedance 2.5" (model ID `dreamina-seedance-2-5-260628`), and Volcengine calls it "Doubao Seedance 2.5". There is also a cheaper "Seedance 2.5 flash" (`dreamina-seedance-2-5-flash-261115`) with lower limits. Higgsfield's `seedance_2_5` is described by Higgsfield as "Seedance 2.5", and Higgsfield does not say which upstream model ID it calls. Whether it is the full model or flash is not documented. Its limits (30 images, 10 videos, 10 audio) match the full model.

Most 2.5 rules are documented for 2.5 directly, so this report rarely has to fall back on 2.0 pages. Where a rule comes only from a 2.0 page, it is marked "(2.0 page)".

## 1. Reference tags

### What the official docs say the tag is

There is no strict, machine-parsed tag syntax in the official documentation. The rule is stated as a naming convention. The portrait guide (OFFICIAL, seedance-portrait-asset-guide) says: "Prompts must reference assets in the format asset type + number, where the number is the sorting order of the asset among assets of the same type in the request body." Its example says "The beauty influencer in Image 1" is correct, and writing the asset ID ("asset-2026**** is a beauty influencer") is incorrect.

The 2.5 tutorial's prompt rules (OFFICIAL, seedance-2-5) say: "Use @Image 1, @Video 1, and @Audio 1 to refer to reference assets. Specify what each asset provides, such as appearance, action, or timbre, and what should not be referenced."

The 2.5 prompt guide (OFFICIAL) says: "The numbering should correspond to the upload order of the assets, such as Image 1 / Video 1 / Audio 1, and each asset should be explicitly bound in the text prompt."

### Spellings that appear in official examples

The official pages use many spellings side by side, and none of them is marked as the only correct one:

- `@Image1`, `@Video1` through `@Video6` (no space, capital first letter), in the 2.5 tutorial's cURL examples and the API reference example.
- `@Image 1`, `@Video 1` (with a space), in the 2.5 tutorial's prompt rules and edit/extend examples, and in the pixel-art keyframe example ("@Image 1 to @Image 6").
- `@video1`, `@image1` (all lowercase), in the 2.5 prompt guide's task table ("Add small animals to @video1; replace the character in @video1 with @image1").
- `Image 1`, `Video 2`, `Audio 1` with no @ at all, throughout the 2.5 prompt guide's mapping examples.
- `<Image 1>`, `[Image 1]`, `[Video 1]`, `<video1>`, and `<2pic>` style tokens, in the 2.5 guide's FAQ and 3D clay-model examples.
- `@Image1` with "Storyboard @Image1, bedroom @Image2" style bindings in the storyboard example.
- Chinese forms on the Volcengine page and Feishu guide: `@图片1`, `@视频1`, `@音频1`, `图 1`, `图片 1`, `视频 1`, `音频 1`, and `img1-2` (for example "img1-2 是人物 1，对应音频 1").

Whether upper or lower case, or a space before the number, changes how the model reads the tag is not documented. The official examples mix all of them, which suggests the model reads them as natural language, but the docs never say so.

### How numbering maps to upload order

Numbering counts within each media type, in the order the items appear in the request's `content` array. Image 1 is the first image, Video 1 is the first video, and Audio 1 is the first audio clip (OFFICIAL, portrait guide: "the sorting order of the asset among assets of the same type in the request body"). The 2.5 tutorial's cookie example confirms this: one image followed by six videos is referred to as @Image1 and @Video1 to @Video6.

The 2.5 guide's FAQ "Incorrect character-to-reference mapping" (OFFICIAL) adds that you should upload reference assets in the order the subjects first appear in the video, and renumber the prompt to match, because mismatched order caused the first character on screen to be replaced by another referenced character.

The 2.0 guide's face FAQ (OFFICIAL, 2.0 page) adds: "Place important assets first: The more an asset requires precise reference, the earlier it should be placed in the prompt."

When assets are passed by asset ID (`asset://...`), you must still refer to them as Image N or Video N in the prompt. The model cannot link an asset ID written in the prompt to the asset (OFFICIAL, 2.0 prompt guide and portrait guide).

How Higgsfield's `start_image` and `end_image` roles count toward Image N numbering is not documented by Higgsfield or ByteDance. The Higgsfield tool only says that image_references, start_image and end_image share a cap of 30.

### How to write them in a sentence

The official guides give these patterns:

- Give each asset one job, and say what it provides. "Refer to the action of casting the spell in Video 1 and the wrap-around camera movement in Video 2." "Refer to Image 1 for lighting and filters." (OFFICIAL, 2.5 prompt guide)
- For several subjects, list the bindings one by one. "Images 1-2 are Character 1 and correspond to Audio 1; Images 3-4 are Character 2 and correspond to Audio 2." "Image 1 depicts the protagonist John and uses the voice timbre from Audio 1." (OFFICIAL, 2.5 prompt guide)
- Say what not to take from an asset. The Feishu writing guide (OFFICIAL, translated) gives the template "@图片1用于<主体>的<外貌、服装、结构或材质>" ("@Image1 is used for the <subject>'s <appearance, clothing, structure or material>"), and the example "@图片1用于<陶艺师>的五官、发型和深绿色围裙，不采用图片背景" ("@Image1 is used for the potter's face, hair and dark green apron; do not use the image's background"). It gives "@图片2 ... 不采用图中人物" ("do not use the people in the image") and "@视频1用于双手拉坯... 不采用视频中的人物身份、服装和场景" ("@Video1 is used for the hand motions and rhythm; do not use the identity, clothing or setting of the person in the video").
- Bind each named subject to its own asset on its own line. The Feishu guide says not to write "@Image1 to @Image4 define four characters respectively", because that does not say which image is which character.
- When several images are views of one object, say so and say the output has only one of it: "四张图片共同定义同一盏折叠台灯，成片中始终只有一盏折叠台灯" ("the four images together define the same folding lamp; there is only ever one lamp in the video") (OFFICIAL, Feishu guide).
- Define a subject once, then use the same label every time. "Define the woman wearing a red dress and a straw hat in Image 1 as Subject 1", or the form "Zhang San@Image 1" each time the subject appears (OFFICIAL, 2.0 page).
- Do not put the mapping only inside the picture. Writing "John" on an image and then "John is at school" in the prompt "can easily cause character confusion or duplication" (OFFICIAL, 2.5 prompt guide).
- If the reference is already exact, just point to it instead of re-describing it: "Strictly refer to the actions and camera movements in Video 1, and keep the sequence consistent with the video" (OFFICIAL, 2.5 prompt guide).
- For edit and extend tasks, name the video directly ("<Video_N>") and do not write "reference <Video_N>", or the task may be read as a reference task (OFFICIAL, 2.0 page).

### What happens with untagged files

Not documented. No official page says what the model does with an uploaded file that the prompt never mentions. The guides only say not to let the model guess: the Feishu guide says "不要让模型自行判断多份素材分别对应哪个人物、道具或场景" ("do not let the model decide on its own which asset is which person, prop or scene"). Dreamina's FAQ (OFFICIAL marketing) says not to assume two general reference images will become the start and end frames.

## 2. Limits

### Number of reference files (OFFICIAL, 2.5 tutorial, 2.5 prompt guide and API reference)

| Model | Images | Videos | Audio clips | Total |
| --- | --- | --- | --- | --- |
| Seedance 2.5 | 30 | 10 | 10 | 50 |
| Seedance 2.5 flash | 10 | 5 | 5 | 20 |
| Seedance 2.0 series | 9 | 3 | 3 | 15 |

For first-frame tasks the limit is 1 image, and for first-and-last-frame tasks it is 2 images (OFFICIAL, API reference).

### Images (OFFICIAL, 2.5 tutorial and API reference)

- Input as a URL, a Base64 string (`data:image/<format>;base64,...`, format in lowercase), or an asset ID (`asset://<ID>`).
- Formats: jpeg, png, webp, bmp, tiff, gif, heic, heif.
- Aspect ratio (width divided by height) between 0.4 and 2.5.
- Width and height each between 300 and 6000 pixels. The Feishu guide also says each image should be no larger than 4K.
- Each image under 30 MB. The whole request body must not exceed 64 MB, and Base64 should not be used for large files.
- JPGs with non-standard chroma subsampling can fail with an HTTP 400 decode error. The fix is `ffmpeg -i in.jpg -pix_fmt yuvj420p out.jpg` or converting to PNG (OFFICIAL, 2.5 prompt guide FAQ).
- If a high-resolution AI-generated image is used as a reference, fingerprint-like textures can appear in grass and foliage. The workaround is to resize the image so it is no larger than the output resolution (OFFICIAL, 2.5 prompt guide FAQ).

### Videos (OFFICIAL, 2.5 tutorial and API reference)

- Input as a URL or an asset ID. Base64 is not listed for video.
- Formats: mp4 (H.264 or H.265 video, AAC or MP3 audio) and mov (H.264 or H.265 video, AAC, MP3 or PCM audio).
- Input resolution: 480p, 720p, 1080p or 4K.
- Each video 2 to 30 seconds for normal tasks, and 4 to 30 seconds for video editing tasks.
- All videos together must not exceed 30 seconds.
- Aspect ratio between 0.4 and 2.5, width and height each 300 to 6000 pixels, and total pixels between 407,696 (614 x 664) and 8,847,360 (4096 x 2160).
- Each video at most 200 MB.
- Frame rate between 24 and 60 fps.

### Audio (OFFICIAL, 2.5 tutorial and API reference)

- Input as a URL, a Base64 string (`data:audio/<format>;base64,...`), or an asset ID.
- Formats: wav and mp3.
- Each clip 2 to 30 seconds, and all clips together at most 30 seconds.
- Each clip at most 15 MB, with the same 64 MB request body limit.

### Recommended amounts, which are lower than the limits (OFFICIAL, 2.5 prompt guide)

- Subject images: 1 to 8 subjects work best. 9 to 12 can be tried with lower stability.
- Subject audio or video references: 1 to 5 subjects, and 5 to 10 seconds of input, work best.
- For more than 5 subjects, single-view images are more stable. If several views are needed, use separate images instead of one image holding several views.
- Video editing: source videos under 20 seconds, and 1 to 5 reference images, work best.
- Multi-panel storyboards: 15 panels or fewer, preferably stick figures or line art with no text.
- The 2.0 guide (OFFICIAL, 2.0 page) says not to use the full asset limit. It recommends 4 to 5 assets in total: 1 to 2 character images, 1 scene image, 1 camera movement video and 1 audio clip. This advice is not repeated on the 2.5 pages.

### Output (OFFICIAL, 2.5 tutorial, API reference, video generation tutorial)

- Duration: 4 to 30 whole seconds, or -1 to let the model choose. The ModelArk default for 2.5 is -1. For video editing, duration must be -1 and follows the source video.
- The returned `duration` field equals total frames divided by 24, rounded down.
- `frames` (fractional-second control) is only supported on Seedance 1.0 pro and pro fast, not on 2.5.
- Resolution: 480p and 720p (8-bit color), 1080p and 4k (10-bit color, H.265/HEVC). The default is 720p. Flash only supports 480p and 720p.
- Pixel sizes for 9:16: 480 x 854 at 480p, 720 x 1280 at 720p, 1080 x 1920 at 1080p, 2160 x 3840 at 4k.
- Aspect ratios: 21:9, 16:9, 4:3, 1:1, 3:4, 9:16, and adaptive (the default). The 2.5 prompt guide also says 2.5 "can support any output aspect ratio between [0.4, 2.5] by controlling the input assets", meaning locked tasks (edit, extend, first frame) follow the input's shape.
- Frame rate: 24 fps for all Seedance models, including 2.5 (OFFICIAL, video generation tutorial capability table).
- Output format: mp4 (default) or mov. The mov output uses H.264, yuv444p chroma and PCM audio, and is recommended for editing and extension input and output.
- Audio in 2.0 and later outputs is always stereo.
- Output video URLs are kept for 24 hours and can be downloaded at most 100 times. Task IDs last 7 days, and draft task IDs last 14 days (created after 2026-10-28).
- Rate limits for an individual user: 180 requests per minute and 3 concurrent tasks below 4K; 15 per minute and 1 concurrent task at 4K.

## 3. Input modes

### The documented task types (OFFICIAL, 2.5 tutorial and API reference)

1. **Text-to-video.** Only a text prompt. Ratio and duration have no special rules.
2. **First frame.** One image with `role` set to `first_frame` (or no role). Ratio must be `adaptive`, and the output keeps the first image's aspect ratio. Duration can be set.
3. **First and last frame.** Two images with roles `first_frame` and `last_frame`. Ratio must be `adaptive`. If the two images differ in aspect ratio, the last frame is stretched (2.5 prompt guide) or cropped (API reference), so use the same aspect ratio for both. The two images can be identical.
4. **Omni reference**, which the model splits into three sub-tasks based on the prompt:
   - **Reference-to-video.** At least one `reference_image`, `reference_video` or `reference_audio`. No special ratio or duration rules. Seedance 2.5 accepts audio-only references, while 2.0 does not.
   - **Video editing.** At least one `reference_video` and a prompt with editing intent. Ratio must be `adaptive`, duration must be -1, and the source must be 4 to 30 seconds.
   - **Video extension.** At least one `reference_video` and a prompt with extension intent. Ratio must be `adaptive`; duration can be set.
5. **Draft.** Only on full Seedance 2.5, not flash. `draft=true` makes a 480p preview. A second call with the draft task ID renders the final at 1080p or 4k and reuses the prompt, assets, seed, audio setting, ratio and duration.

The API parameter `omni_reference_task_type` (values `auto`, `reference`, `edit`, `extend`) tells the API which sub-task you intend, so it can reject a bad configuration at submit time. The model still decides from the prompt, and if its decision differs from your setting, the task fails with `InvalidParameter.TaskTypeMismatch`. A wrong ratio or duration for the detected task fails with `InvalidParameter.TaskTypeConstraint`.

The 2.5 prompt guide also groups tasks as "locked" (edit, first/last frame, extend: the input sits on the output timeline and fixes the aspect ratio, and for edits the duration) and "unlocked" (reference tasks, storyboards, keyframes: inputs are only semantic references).

### Can a first frame be combined with reference images and videos in one request?

**On the ModelArk API, not with the `first_frame` role.** The API reference (OFFICIAL) says: "Image-to-video (first frame), image-to-video (first and last frames), and omni reference-to-video (including reference images, videos, and audio) are mutually exclusive scenarios and cannot be mixed."

**The documented workaround is to write it in the prompt.** The same API note says you can name a reference image as the first or last frame in the prompt to get a "first/last frame + omni references" effect, but if the frames must match exactly, use the first/last frame mode instead. The 2.5 prompt guide says the `reference_image` method "does not lock the output video's aspect ratio. The generated video will be similar to the first-frame and last-frame reference images, but may not match them exactly." Its examples are "Image 1 is the first frame." and "Image 3 is the first frame, and Image 5 is the last frame."

The Feishu writing guide (OFFICIAL, translated) goes further. It says that in the multimodal reference mode you can write in the first sentence that @Image1 is the first frame and @Image2 the last frame without switching modes, that "the system locks the output ratio to the first frame's shape", and that the other reference images can still define people, props, scenes and materials. It says to describe each anchor image separately, not "Image 1 and Image 2 are the first and last frames". This statement that the ratio is locked contradicts the English prompt guide, which says the reference_image method does not lock the ratio. The docs do not resolve this.

The 3D clay-model example in the 2.5 prompt guide also mixes one video with ten images and writes "(first-frame reference: <2pic>)" in the prompt, which is an example of the prompt-based method.

**On Higgsfield**, the tool reports that `start_image` and `end_image` roles are allowed only in `omni_reference` mode, and that they share the 30-image cap with `image_references`. This means Higgsfield lets you send a start image together with reference images and videos in one call. How Higgsfield passes that start image to ByteDance (as a true `first_frame` role, which ModelArk says cannot be mixed with references, or as a reference image named in the prompt) is not documented. Whether a Higgsfield start image locks the output aspect ratio is also not documented.

## 4. What a video reference can be used for

All of these are documented on official pages, with the wording they recommend.

- **Motion (action, expression).** "Refer to the [Motion Description] from [Video N] to generate [Scene Description], keeping the motion details consistent." (2.0 page template; the 2.5 guide says reference usage is the same as 2.0.) Example: "Refer to the character movements and shot language in Video 1 to create a fight scene..."
- **Camera movement.** "Refer to the [Camera Movement Description] from [Video N] to generate [Scene Description], keeping the scene consistent." (2.0 page.) 2.5 example: "the wrap-around camera movement in Video 2."
- **Effects.** "Refer to the [Special effects description] from [Video N] to generate [Scene description], keeping the special effects consistent." (2.0 page.)
- **Style.** The 2.5 capability table lists "Style image/video reference". The 2.0 omni pattern is "Reference <Action/Camera_movement/Style/Sound_effect> in <Video_N> to generate..."
- **Subject identity and voice.** The 2.5 table lists "Subject audio and video reference" for a person's look and voice.
- **Composition, rhythm and impact.** The 2.5 cookie example uses "referring to the composition of @Video1", "the motion and camera movement of @Video2", "the impact of @Video3".
- **3D clay-model (white model) previsualization.** A rough geometric video supplies motion, paths, camera, cuts and lighting, and images supply the real look. Wording: "Refer to the camera movement and motion in [Video 1]...", or to also take lighting, "Refer to the lighting changes, camera movement, and motion in [Video 1]..." Map each model piece to a subject: "Map the man in gray clothing from [Image 1] to the red model in [Video 1]". A fine clay model is re-rendered: "Render Video 1." (2.5 prompt guide.)
- **Editing an existing video.** Trigger words must appear: "edit video, add, insert, remove, delete, modify, replace, change to, or similar wording." Examples: "Add small animals to @video1; replace the character in @video1 with @image1; remove the background music from @video1." Say the scope and the change from A to B, and use timestamps for part of the clip: "Change the man's action from drinking coffee to mopping the floor from 4-6 seconds in Video 1, and leave the rest of the content unchanged." (2.5 prompt guide.) The Feishu guide says to define the source video as the only master: "@视频1是唯一编辑母版" ("@Video1 is the only editing master"). Audio can be edited the same way: "编辑@视频1，只移除原有背景音乐，保留人物对白、口型、环境声和动作音效" ("edit @Video1, only remove the original background music, keep dialogue, lip movement, ambience and action sounds").
- **Extending a video.** Trigger words: "extend forward, extend backward, continue, continue from, extend the story, or similar wording." Examples: "Extend @video1 backward: the character from @image1 falls from the sky..."; "Extend @Video 1 by 5 seconds. A bee flies in and lands on the flower." Use mov for input and output. (2.5 prompt guide and tutorial.) The Feishu guide says that when extending after the clip, describe the continued state of the last frame first ("延长片段的第一个画面直接承接@视频1的尾帧", "the first frame of the extension directly continues @Video1's last frame"), and when extending before the clip, describe what happens first and then write the source's first frame as the clear end state.
- **Seamless transition between two videos.** "Seamlessly connect [Video 1] and [Video 2]. At the end of [Video 1], the camera should quickly fly upward..." (2.5 prompt guide.)
- **One-click video from many assets.** "Turn all images into a one-click video..." with an optional reference video for editing rhythm (2.5 prompt guide).
- **Audio translation and lip sync** of an existing video: "Translate the spoken dialogue in the video into Chinese, with no subtitles. Precisely adjust the lip movements to match the translated speech, while keeping everything else unchanged." (2.5 prompt guide.)

Warnings from the official pages: subtitles inside a reference video can override a no-subtitle instruction, so use clean reference videos (2.5 FAQ). Editing output may be up to about 0.3 to 0.4 seconds shorter than the input unless the input frame count is 8n+1 (2.5 FAQ and tutorial). Very complex tasks that mix references and edits are unstable and should be split into two passes (2.5 FAQ).

## 5. Prompt structure

### Recommended structure and length

- **Basic formula (OFFICIAL, 2.5 tutorial):** "subject + action/event + scene and environment + visual style + camera movement/shot cuts + sound"; unnecessary parts may be omitted. The Feishu guide gives the same formula and a four-line template: subject in a setting doing the main action; the visual style; the shot size, angle, camera move or cut; and the sounds.
- **2.5 prompt guide layout (OFFICIAL):** first map every asset by number and purpose; then a one-sentence summary ("Subject + Location + Event + Genre/Style + Camera movement"); then the detailed plot as a shot list or a timeline; then closing notes on anything that stays constant, such as camera angle, camera movement, setting, sound and mood. The panda example in the guide follows this layout.
- **2.0 advanced formula (OFFICIAL, 2.0 page):** "precise subject + action details + scene/environment + lighting & color tone + camera movement + visual style + image quality + constraints."
- **Length (OFFICIAL, API reference):** "no more than 500 Chinese characters or 1,000 English words. Lengthy text will lead to scattered information, and the model may ignore details." The 2.0 page also says not to paste a whole script.
- Generation settings (duration, ratio) belong in the API or page settings, not in the prompt (OFFICIAL, Feishu guide).
- For long clips, split the story into stages, give each stage one main change, and write the visible end state of each stage (OFFICIAL, Feishu guide).
- Prompt languages for 2.5: English, Chinese, Spanish, Indonesian, Portuguese, Japanese, Malay, Thai, Arabic, Vietnamese and Korean (OFFICIAL, API reference and tutorial).
- ByteDance publishes a prompt-optimizing skill: `npx --yes skills@latest add "https://arkdocs-en.tos-ap-southeast-1.volces.com/skills/" --skill sd25-pe --yes`, then `/sd25-pe <prompt>` (OFFICIAL, 2.5 prompt guide).

### Camera, including a fixed, locked-off camera

- Basic terms can be written directly: shot sizes (extreme wide, wide, medium, medium close-up, close-up), moves (push in, pull out, pan, track, follow, orbit, dive, pull back, tilt up, handheld shake) and angles (low angle, overhead, first-person). Popular techniques like one-shot, dolly zoom, aerial, FPV, bullet time, handheld and speed ramp can also be written directly. Niche terms should be written as "term + descriptive explanation", for example a rack focus spelled out (OFFICIAL, 2.5 prompt guide).
- Use only one camera move per shot. Asking for push, pull, pan and move together "will increase image instability" (OFFICIAL, 2.0 page).
- **Fixed camera.** There is no prompt keyword reserved for it, but the official 2.5 examples use these phrases: "locked-off camera" ("[Wide shot, locked-off camera, eye-level, rule-of-thirds composition]"), "locked-off medium two-shot", "locked-off low-angle shot", "static camera" ("Use a low-angle POV close to the blades of grass with a static camera"), and "Macro insert shot, locked-off camera". The Chinese pages use "固定镜头" (fixed shot), "固定机位" (fixed camera position), "固定中景" (fixed medium shot) and "固定广角构图" (fixed wide composition). The 2.0 page lists "fixed shot" and "fixed camera position" among standard terms. The panda example writes "The framing remains mostly stable" for a near-locked shot.
- **The `camera_fixed` API parameter does not apply to 2.5.** The API reference says it is supported only on Seedance 1.0 pro and 1.0 pro fast, that "Reference-image scenarios are not supported", and that even there "the actual result is not guaranteed." Higgsfield does not expose it for seedance_2_5.
- Whether "locked-off camera" holds perfectly still in 2.5 output is not documented. The docs only show it used in example prompts.

### Motion and action

- Prefer general descriptions of action, and only spell out the few memorable actions; do not repeat the same action (OFFICIAL, 2.5 prompt guide).
- Describe expressions with descriptive sentences, not idioms (OFFICIAL, 2.5 prompt guide).
- (2.0 page) Name the body part and the size, speed and force of each move ("slowly raise a hand"). Prefer slow, gentle, continuous small movements over sprints and jumps. Describe how one action flows into the next. Show emotion through physical detail (for example sadness as "lowering the head, shoulders trembling slightly").
- The Feishu guide says to pick 2 to 4 clear visible signs for one emotional change, such as eyes, brows, mouth, breathing or hands.
- Strong emotional words like "fanatical" can make the eyes glow; use neutral words and add "normal human eyes; no glowing eyes" (OFFICIAL, 2.5 FAQ).

### Lighting and style

- Describe light, color, material and texture under visual style (OFFICIAL, Feishu guide). Official examples include "natural lighting and shadows", "sunlight filters through the trees from the upper left", "White balance 4000K, teal-and-amber color grade, 35mm, shallow depth of field, film grain".
- A reference image can carry lighting: "Refer to Image 1 for lighting and filters" (OFFICIAL, 2.5 prompt guide).
- Lens values (aperture, focal length, shutter) can be written, but describing the visible result is clearer than a number alone (OFFICIAL, Feishu guide).
- (2.0 page) Quality words such as "HD, rich details, cinematic texture, natural colors, soft lighting", and explicit style words to stop drift toward live action or away from it.
- Seedance 2.5 and 2.0 have different looks from the same input. To keep the 2.0 look, extend a 2.0 output with 2.5 and mov output (OFFICIAL, 2.5 FAQ).

### Timing and shot lists

- Seedance 2.5 responds to whole-second timestamps. Seedance 2.0 did not, and only followed shot numbers (OFFICIAL, 2.5 prompt guide "Differences from Seedance 2.0"). The 2.0 page itself says timing like "0–3 seconds" is unstable on 2.0.
- Use either "Shot N" or timestamps, with 1-second units (OFFICIAL, 2.5 prompt guide).
- Accepted forms: intervals ("0-3 seconds...3-7 seconds...7-15 seconds" or "[1s-4s]....[4s-8s]"), time points ("At the 2-second mark..."), and relative time ("After 3 seconds...", "The frame freezes for 1 second after...").
- Keep intervals continuous with no gaps, such as "0-3s... 5-6s...". Too little in an interval lets the model improvise; too much causes extra cuts or skipped plot. Do not use timestamps for rapid repeats such as "shake your head three times per second."
- Timestamps are a time budget, not frame-exact cut points; actions may land slightly early or late (OFFICIAL, Feishu guide "使用边界").
- For transitions, name both the moment and the method: "At the 5-second mark, the camera quickly transitions leftward using a left wipe combined with a natural dissolve."

### Negative instructions ("do not")

The 2.5 prompt guide (OFFICIAL) says: "Use positive descriptions whenever possible. Negative constraints are supported for subtitles and audio control, such as 'no subtitles' and 'no BGM.'" Its "Negative control" section lists only two areas:

- Subtitles: "Do not add subtitles." / "No subtitles."
- Audio, separately for sound effects, music and dialogue: "No BGM; generate only environmental sounds and action sounds." / "No audio."

The Feishu guide says the same thing and adds that besides sound and subtitles, limits should be used only for asset roles, edit scope and content that might be carried over by mistake from a reference. The visual content itself should be described positively.

Even so, the official example prompts use many other negatives: "normal human eyes; no glowing eyes", "no duplicated people", "no dissolve transitions", "Do not generate duplicate versions of a character or a twin effect", "No subtitles, watermarks, logos, garbled text", "Do not change the shot structure", "No stuttering, no flickering", and a "[Strictly exclude]" list in the storyboard example. The 2.0 page lists "do not generate a logo" and "do not generate a watermark" as constraint words. How reliably these other negatives work is not documented. The guide only states support for subtitles and audio.

The guide also says negatives do not always work: subtitles can still appear and "cannot currently be eliminated completely", and "no BGM" can still produce music (OFFICIAL, 2.5 FAQ).

### Special characters for sound and text (OFFICIAL, 2.5 tutorial and Feishu guide)

- `()` for music, for example "(soft piano music in the background)".
- `<>` for sound effects, for example "<a bell rings in the distance>".
- `{}` for dialogue, for example "{Hello, welcome back}". State the language before non-Chinese dialogue.
- `【】` for subtitles in the 2.5 docs. The 2.0 page used `[]` for subtitles instead. This is a difference between the two pages.

## 6. Real people's faces and content checks

- **Blocked inputs.** "Seedance 2.5 series does not support directly uploading reference images or videos containing real human faces." (OFFICIAL, 2.5 tutorial, API reference and portrait guide.) The documented error codes are `InputImageSensitiveContentDetected.PrivacyInformation` ("the input image may contain a real person") and `InputVideoSensitiveContentDetected.PrivacyInformation` (OFFICIAL, error codes). There is no matching "real person" code for audio.
- **Three allowed routes (OFFICIAL, portrait guide):**
  1. Preset digital characters from the platform library, passed as `asset://<ID>`.
  2. Trusted outputs: face-containing videos made by Seedance 2.5 or 2.0 on the same ModelArk account (from 2026-03-11), their returned last-frame images (from 2026-04-16), and Seedream 5.0 lite, pro or flash text-to-image outputs (from 2026-04-16). Each is trusted for 30 days from creation. Only original, unedited files on the same account and platform count. Compressing or forwarding the file may break the trust check. Trust only applies when face moderation is triggered, and outputs can still fail output moderation.
  3. Authorized real-person assets, after real-person verification and the person's authorization, added to the asset library and passed as `asset://<ID>`.
- **Other content checks (OFFICIAL, error codes):** separate sensitive-content errors exist for input text, image, video and audio, and for output image, video and audio. There are "PolicyViolation" codes for possible copyright problems in inputs and outputs, and an output "DeepFake" code for counterfeit documents.
- **Celebrity look-alikes (OFFICIAL, 2.0 page):** the face FAQ says ID drift can make a character "resemble a celebrity and be blocked during review". The fix it gives is a separate close-up headshot plus a full-body photo, defined in the prompt ("<Subject 1> facial features reference image 1 (headshot), makeup and styling reference image 2 (full-body photo)").
- **Licensed portrait materials (OFFICIAL, copyright and portrait rules):** content made with licensed portraits is reviewed and can be blocked; it must not be used in political, sensitive or reputation-damaging contexts, or to make deepfakes of public figures.
- **Higgsfield (PLATFORM):** the help page says that for a real person you should "train a Soul ID first and create the Element from its portraits." Whether Higgsfield's seedance_2_5 applies ByteDance's real-face input block, or which of the three ByteDance routes it uses, is not documented by Higgsfield.

What exactly counts as a "real human face" (for example a photoreal AI-generated face from another model, a face in profile, or a partly visible face) is not documented. Only the three trusted routes above are named.

## 7. Audio

- **Switching it off.** The API parameter `generate_audio` (default true) controls it. `false` gives "a silent video" (OFFICIAL, API reference). The official "generate multiple consecutive videos" example for Seedance 2.5 sets `generate_audio=False` (OFFICIAL, video generation tutorial). On Higgsfield the parameter is `generate_audio`, boolean, default true (PLATFORM, models_explore).
- **Prompt-level control** when audio is on: "No audio.", "No BGM; generate only environmental sounds and action sounds." If music still appears, list every music word (music, background music, BGM, score, instrumental, melody, synth effects, ambient pad) and repeat the audio rule at the start and end of the prompt, or strip non-vocal audio afterwards (OFFICIAL, 2.5 FAQ).
- Water, wave and echo instructions can cause bubbling or whistling artifacts; removing them helps (OFFICIAL, 2.5 FAQ).
- Narration can leave a click at the end of the clip; regenerate or fade the audio out (OFFICIAL, 2.0 page).
- **Credits.** Higgsfield says the sound toggle does not change the credit cost (PLATFORM, help page). Whether ModelArk bills silent output differently is not documented in the pages I read.
- **@Audio1 use (OFFICIAL).** Audio references are role `reference_audio`, type `audio_url`. They can carry music, melody, dialogue, voice, tone or timbre (2.5 capability table). Wording examples: "Image 1 depicts the protagonist John and uses the voice timbre from Audio 1"; 2.0 pattern "Reference the timbre in <Audio_N> to generate..."; and "Use the low, thick, warm, and finely grainy middle-aged male voice of @Audio 1 to say" (2.0 FAQ, which says to describe the voice in words as well and to keep the lines close to the reference's tone). Seedance 2.5 accepts audio-only references; 2.0 needs at least one image or video with audio. Put dialogue in double quotes or `{}`.
- Whether `generate_audio=false` combined with an @Audio reference is allowed, and what the reference audio does in a silent output, is not documented.

## 8. Other documented features

- Up to 30 seconds in one take, with multi-shot cuts inside it (OFFICIAL, 2.5 tutorial).
- Native speech in 11 languages, with lip sync (OFFICIAL, 2.5 tutorial).
- Keyframe sequences: "Use Images 1 to 7 in order as keyframes" as the first sentence, which follows the images more strictly than a multi-panel storyboard (OFFICIAL, 2.5 prompt guide).
- Multi-panel storyboards as a loose plot reference (OFFICIAL, 2.5 prompt guide).
- On-screen text, slogans and speech bubbles (2.0 page). For exact spelling, spell the word letter by letter or supply the text as an image (OFFICIAL, 2.5 FAQ). The Feishu guide says text, signs and product specs that must be exact should be made in post.
- `return_last_frame=true` returns the last frame as a jpeg with no watermark, at the video's size, to chain clips (OFFICIAL, API reference).
- `watermark` (default false on ModelArk) adds an "AI Generated" mark in the lower right.
- `seed` exists in the API, but the API reference lists it as supported only on Seedance 1.0 pro and pro fast. The draft-mode table does list seed among the values a final render reuses. Whether seed controls 2.5 output is not clearly documented.
- `callback_url`, `execution_expires_after` (default 172,800 seconds), `priority`, `service_tier` (2.5 only supports `default`, not `flex`).
- C2PA content credentials are embedded by default in eligible outputs (OFFICIAL, llms.txt index entry for the C2PA guide; I did not read that page in full).
- Duplicate "twin" characters and too many people: describe each person and their image binding, add a global rule against duplicates, use single-person photos (OFFICIAL, 2.0 page). On 2.0, more than 4 reference people lowered stability.

## 9. The Higgsfield seedance_2_5 model, as reported by the tool (PLATFORM)

Result of `models_explore` with action "get" and model_id "seedance_2_5", called 2026-11-21:

- Description: "Seedance 2.5 text-to-video, multimodal omni-reference generation, video edit, and video extension." Provider: Bytedance.
- `mode`: `t2v` (default, prompt only), `omni_reference` (image, video or audio references), `video_edit` (edits one reference video; billed by that video's duration; duration and aspect_ratio are ignored), `video_extension` (extends a reference video; aspect_ratio is ignored and the output follows the extended video).
- `duration`: whole number, 4 to 30, default 5.
- `resolution`: `480p`, `720p`, `1080p`, `4k`; default `720p`.
- `generate_audio`: boolean, default true.
- `bitrate_mode`: `standard` (default) or `high`. This is a Higgsfield setting with no counterpart in the ModelArk API.
- `extension_mode`: `backward` or `forward`; required for video_extension and not allowed otherwise.
- `draft`: boolean, default false; makes a 480p draft that can be finalized within seven days.
- `draft_job_id`: a completed draft to finalize at the chosen resolution; the final renders the draft's full duration and is billed for it, and duration is ignored.
- Media roles: `start_image` (first frame, omni_reference mode only), `end_image` (last frame, omni_reference mode only), `image_references` (array, max 30 across image_references, start_image and end_image), `video_references` (array, max 10), `audio_references` (array, max 10).
- `aspect_ratios`: auto, 21:9, 16:9, 4:3, 1:1, 3:4, 9:16.
- Tags: text-to-video, reference, identity, audio-reference, video-reference, video-edit, video-extension, 480p, 720p, 1080p, unlim. 4k is in the resolution options but not in the tags.
- Unlimited generations: supported by the model, but not available on this account at the time of the call.

Differences between Higgsfield and ModelArk, as documented on each side:

- Higgsfield has no `first_frame`-only mode; start and end images live inside `omni_reference`. ModelArk keeps first/last frame separate and says it cannot be mixed with references.
- Higgsfield's default duration is 5 seconds; ModelArk's 2.5 default is -1 (model chooses). Whether Higgsfield accepts -1 is not documented; the tool says 4 to 30.
- Higgsfield's "auto" ratio appears to correspond to ModelArk's "adaptive", but Higgsfield does not say so.
- Higgsfield does not expose `output_format` (mov), `return_last_frame`, `seed`, `watermark` or `omni_reference_task_type`. Its draft finalize window is seven days, while ModelArk says draft IDs now last 14 days.
- Higgsfield's help page says Seedance 2.5 goes up to 1080p on the Pro and Plus plans, while the tool lists 4k. Which plans get 4k is not documented in what I read.
- Higgsfield's blog lists prices for a 10-second clip: 30 credits at 480p, 70 at 720p, 160 at 1080p, 280 at 4K. The CLI blog showed a 5-second 1080p clip costing 80 credits, or 15 as a draft.
- The Higgsfield CLI blog says `--mode omni_reference` is required for a start image or reference images, because the default text-only mode does not accept media.
- In the Higgsfield web app, you type @ in the prompt and pick the uploaded reference, and its examples use "@Image 1" and "@Image1" (PLATFORM, help and blog pages). How the MCP tool's role arrays are numbered into Image N for the prompt is not documented.

## 10. Not documented

These questions have no answer in any official page I read. Higgsfield pages did not answer them either, unless noted.

1. Whether the tag's case or spacing matters (`@image1` vs `@Image1` vs `@Image 1` vs `Image 1`). Official examples mix all of them, and no page defines one parsing rule.
2. What the model does with an uploaded file that the prompt never mentions.
3. How Higgsfield numbers `start_image` and `end_image` relative to `image_references` when you write Image N, and whether a start image counts as Image 1.
4. How Higgsfield passes `start_image` to ByteDance (as a true first frame or as a reference image named in the prompt), and whether it locks the output aspect ratio.
5. Whether, with the reference_image method, naming "@Image1 is the first frame" locks the output aspect ratio. The English prompt guide says it does not; the Chinese Feishu guide says it does.
6. Whether "locked-off camera", "static camera" or "fixed camera position" produces a fully still camera in 2.5. They are used in official examples, but no page states their effect. The `camera_fixed` parameter is documented only for Seedance 1.0.
7. Whether negative statements other than subtitles and audio ("no duplicated people", "do not change the shot structure", "no glowing eyes", "no zoom") work reliably. They appear in official examples, but the guide only states support for subtitles and audio.
8. Whether `seed` affects Seedance 2.5 output. The API lists seed only for Seedance 1.0, but the draft table reuses it.
9. What exactly counts as a "real human face" for the input block: for example photoreal AI faces from models other than Seedance and Seedream 5.0, partial faces, hands-only shots, or faces seen from behind.
10. Whether Higgsfield applies ByteDance's real-face input block to seedance_2_5, and which ByteDance portrait route Higgsfield uses.
11. Whether `generate_audio=false` can be combined with audio references, and what the references do then.
12. Whether silent output is billed differently on ModelArk.
13. Which upstream ModelArk model ID Higgsfield's seedance_2_5 calls (full or flash), and which Higgsfield plans can use 4k.
14. Whether Higgsfield accepts duration -1 (model chooses) or "adaptive" by that name.
15. Any output frame rate other than 24 fps (none is documented; 24 fps is the only documented output rate).
16. A maximum or minimum prompt length enforced by Higgsfield. The only documented guidance is ModelArk's recommendation of at most 500 Chinese characters or 1,000 English words.
