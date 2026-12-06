# Image models for photoreal, textured kitchen stills with a locked face

Research date: 2026-11-21. Use case: a woman in her mid 40s cooking in an ordinary home kitchen (hands, food, steam, skin, fabric, worn surfaces), face matched to a reference photo, stills later used as Seedance references.

## How to read this report

- This report states what sources say. It does not add picks of my own. Anything I worked out myself is marked **(inference)**.
- Engagement is written as likes / reposts / replies / bookmarks / views, taken from the post data on 2026-11-21.
- **Read level.** "Direct" means I read the post or page text myself. "Helper" means a helper agent read it and reported back, and I did not re-open it. Helper items are marked.
- **I read text, not pictures.** No image in any post was inspected visually. Where a post is listed as showing realism, that is the author's claim or the commenters' verdict, not mine.
- **Search limits.** The X search tool finds posts through Google's index, so very recent posts and replies inside threads are often missing. Several comparison threads gave no verdict in the part that could be read.
- **Bias flags.** Many sources sell access to the models, are the model maker, carry a paid-promotion flag, or hold a creator-partner role (CPP). These are flagged each time.

### Model names have moved since the brief was written

| Name in the brief | What sources show is current | Source |
|---|---|---|
| Midjourney latest, omni and character reference | V8.2 became default on 2026-07-24. An Edit Model added 2026-08-27 replaced Omni Reference, Character Reference and Retexture, and takes up to 4 reference images. | https://www.teamday.ai/blog/best-ai-image-models-2026 , https://www.mage.space/blog/best-ai-image-generators-for-creators , https://www.reddit.com/r/midjourney/comments/1w3li3v/ (helper) |
| Nano Banana 2 / 2.1 / Pro | Nano Banana 2.1 went GA on 2026-10-06 and Nano Banana 2 was deprecated the same day. Nano Banana Pro (gemini-3-pro-image) remains the higher tier. | https://www.teamday.ai/blog/best-ai-image-models-2026 |
| GPT Image 2.x | GPT Image 2.5 (2026-09-08) and GPT Image 2.6 (2026-11-04), each in two versions: Flare (fast) and Sunburst (quality). | https://www.flixly.ai/blog/gpt-image-2-6-vs-best-image-models , https://www.eachlabs.ai/blog/best-ai-image-generation-models-2026 |
| FLUX 2 / FLUX 3 | FLUX 3 Image launched 2026-10-01. | https://x.com/bfl_ai/status/2105734605621825738 |
| Seedream 4.5 / 5 | Seedream 5.0 Pro (2026-07-08), then Seedream 5.5 (2026-11-09). | https://x.com/ByteDanceSeed_/status/2119720475068920181 |
| Higgsfield Soul 2.0 | Still the current Soul version in every source found. A post dated 2026-02-20 says it had just launched. | https://x.com/Samann_ai/status/2024852836106874983 |
| Kling Image 4.0 | Launched 2026-11-17, four days before this report. | https://x.com/fal/status/2122712197163876760 |

---

## 1. Findings per model

### 1.1 Nano Banana Pro and Nano Banana 2.1 (Google)

**Realism and texture**

- A same-prompt test with a brief very close to this use case ("a woman in her mid-40s" bakery owner holding a tray, natural window light, flour on her apron, realistic hands) found that Nano Banana 2 and Grok Imagine Image 2.0 "made the most convincing photographs", with real skin texture, flour and believable hands. The test ran in September 2026 on Nano Banana 2, and the authors say they had not re-run it on 2.1. Source: Teamday blog (vendor, sells access), updated 2026-10-29, https://www.teamday.ai/blog/best-ai-image-models-2026 . Direct.
- @flowersslop, 2026-09-08, 1,064 / 13 / 92 / 399 / 132K: ran GPT Image 2.5 and Nano Banana Pro with the same references and the same prompt, and prefers Nano Banana Pro because GPT's output has a hyper-detailed thumbnail look. https://x.com/flowersslop/status/2097417415931892084 . Direct for the post and numbers. The helper's fuller reading adds that GPT landed closer to the reference face while Nano Banana Pro only approximated it but read as a normal iPhone photo.
- @maxxmalist, 2026-11-05, 430 / 37 / 24 / 1,133 / 49K: a UGC video workflow that says to make the reference image in Nano Banana Pro and not GPT Image 2, because it is not over-polished, then run Seedance 2.5 in reference mode. His bio sells an AI ads course. https://x.com/maxxmalist/status/2118433993486205051 . Post and numbers direct; the model reasoning is from the helper's reading of the full text.
- @jasonzhou1993, 2026-09-15, 386 / 35 / 27 / 1,198 / 221K (article): ran one JSON prompt across five models and found Gemini 3 Pro the most realistic, while GPT Image 2.5 kept a doll-face pattern in the eyes. He built the tool used in the article. https://x.com/jasonzhou1993/status/2099837130927427989 . Helper. **(inference)** "Gemini 3 Pro" here is Nano Banana Pro, since Teamday gives its model id as gemini-3-pro-image.
- YouTube comparison (sponsored by OpenArt, one shot per prompt): on an old-fisherman portrait Nano Banana Pro was judged best with Seedream 5.5 close. The reviewer also says Nano Banana Pro sometimes looks 3D-rendered. https://www.youtube.com/watch?v=58_wM5TwJyc . Helper.
- r/GeminiAI, 2026-11-04, 67 upvotes: Nano Banana 2.1 vs 2 vs Pro portraits showed no plastic skin on any; Pro had the best window light and 2.1 looked most candid. The top comment (15 votes) called the improvement negligible. https://www.reddit.com/r/GeminiAI/comments/1xnqtrf/ . Helper.
- Against: @LiamEtherson, 2026-11-12, 85 / 80 / 76 / 52 / 31K, says Nano Banana gave over-sharpened hair clumps and stock-photo contrast next to Seedream 5.5 in harsh sun. https://x.com/LiamEtherson/status/2120816429599474119 . Helper. Pexo (vendor, no own test) says 2.1 can look slightly over-smoothed. https://pexo.ai/blog/best-realistic-ai-image-generators-9262

**Face identity from a reference**

- For: ImagineArt's review (vendor) reads ByteDance's own chart as putting Seedream 5.5 behind Nano Banana 2.1 on image-to-image realism (minus 6.18%), and recommends Nano Banana 2.1 where a real face must stay identical. https://www.imagine.art/insights/seedream-5-5-review . Direct for the excerpt.
- For: Fuser (vendor, search excerpt only) says Nano Banana Pro gave the closest likeness to a reference face in its test. https://fuser.studio/articles/nano-banana-2-1-vs-nano-banana-2-vs-pro . Helper.
- For: @studio_yebisu, 2026-11-20, 405 / 33 / 12 / 737 / 108K, lists Nano Banana Pro as the pick for keeping a character across serial edits. https://x.com/studio_yebisu/status/2123715571573538899 . Helper.
- Against: Higgsfield's own test (vendor) says Nano Banana Pro changed the character's look in all 20 takes. https://x.com/higgsfield_ai/status/2122879631791673778 , 997 / 307 / 56 / 732 / 301K. Direct.
- Against: @MervinPraison, 2026-11-10, 5 / 1 / 5 / 1 / 516: over 15 small edits in a row, Nano Banana Pro changed 44.2% of the photo without being asked. One run only. https://x.com/MervinPraison/status/2120149511414653154 . Direct.
- Against: a chained-edit drift test on r/OpenArtOfficial (vendor subreddit, 5 upvotes) scored Nano Banana 2.1 at 0.39 face match after ten edits, where 1.0 is the same face and a different woman scores 0.28. https://www.reddit.com/r/OpenArtOfficial/comments/1xui2k4/ . Helper.
- Against: r/generativeAI, 2026-11-10: the poster says Nano Banana loses likeness on new angles. https://www.reddit.com/r/generativeAI/comments/1xsixo7/ . Helper.
- Method reported to help: @NotjustRen00, 2026-10-26, 269 / 28 / 1 / 254 / 23K (article): upload all references for one full-body image, generate later shots in the same chat, and always attach that full-body image as the character reference. https://x.com/NotjustRen00/status/2114642871269896322 . Helper.

**Specs reported:** Nano Banana 2.1 takes up to 14 reference images and outputs 1K, 2K and 4K, at about $0.034 per 1K image. Nano Banana Pro costs $0.134 to $0.24. Source: Teamday.

### 1.2 GPT Image 2.5 and 2.6 (OpenAI)

**Realism and texture**

- Leaderboards: on the LMArena text-to-image board (2026-11-02 snapshot) OpenAI holds the top five places. Source: Flixly (vendor), https://www.flixly.ai/blog/gpt-image-2-6-vs-best-image-models . Artificial Analysis says GPT Image 2.5 Flare leads 5 of 9 capabilities, with its largest leads in Knowledge, Material and Physics: https://x.com/ArtificialAnlys/status/2098477744581668911 , 2026-09-11, 7 / 0 / 1 / 2 / 677. Direct. These boards measure overall blind preference, not skin realism alone.
- Flixly's four-prompt test (vendor, first result only): on an elderly fisherman portrait GPT Image 2.6 Sunburst had "the most texture in the skin, stubble and wool". Direct.
- r/GeminiAI four-portrait test, 2026-11-11, 28 upvotes, 102 comments: the poster judged GPT Image 2.6 least AI-looking (uneven tone, pores, natural hands). The comments disagreed: the top comment (102 votes) picked Midjourney V8.2, the second (83 votes) said GPT Image 2.6 looked the most AI, and replies named an over-sharpened mosaic pattern and a signature noise. https://www.reddit.com/r/GeminiAI/comments/1xtfr1v/ . Helper.
- The same pattern is reported elsewhere: the sponsored YouTube test saw a checker pattern on beard and coat, flat light and wax-like skin from GPT Image 2.6 wherever detail was dense; r/ChatGPT (2026-09-24) calls repeating noise a known issue in GPT Image 2 and 2.5. https://www.reddit.com/r/ChatGPT/comments/1wp6wd0/ . Helper.
- r/ArtificialInteligence, 2026-11-14, 0 upvotes: at 200% zoom GPT Image 2.6 kept pores, freckles and light grain where Seedream 5.5 was smoother. The author links a reseller in another post. https://www.reddit.com/r/ArtificialInteligence/comments/1xvrinp/ . Helper.
- @0xROAS says the difference between Soul 2.0 and GPT Image 2.6 for character images "is day and night" in Soul's favour (see 1.5). Direct.
- @studio_yebisu ranks GPT Image 2.6 as still the strongest image model overall. Helper.

**Face identity from a reference**

- For: Flixly (vendor) generated six keyframes from one reference; 2.6 and 2.5 Sunburst kept the face, freckles and an eyebrow scar, while 2.0 lost the scar and slimmed the face. Their method was to pass the same reference every shot and name the fixed details in each prompt. https://www.flixly.ai/blog/gpt-image-2-6-vs-2-5-vs-2-0 . Helper.
- For: the r/ArtificialInteligence test above says GPT Image 2.6 repeated a beauty mark and freckles across six scenes while Seedream 5.5 drifted.
- For: practitioners use it for the identity step. @abxxai (GPT Image 2.5 character sheets), @simonecanciello (GPT Image 2.5 avatar and turnaround sheet), @0xROAS (GPT Image 2 for every change after the first frame), @apob_ai (vendor; GPT Image 2.0 first frame). See section 3.
- Against: the r/OpenArtOfficial drift test scored GPT Image 2.6 Sunburst 0.33 and Flare 0.28 after ten chained edits. Higgsfield's test says GPT Image 2.6 changed the character in all 20 takes. @MervinPraison measured 41.4% unrequested change over 15 edits.
- **(inference)** The "for" results are single generations from one fixed reference. The "against" results are long chains of edits on the previous output. The sources do not test the same thing.

### 1.3 Seedream 5.0 Pro and 5.5 (ByteDance)

**Realism and texture**

- Maker claim: Seedream 5.5 has more natural lighting, materials and skin textures. https://x.com/ByteDanceSeed_/status/2119720475068920181 , 2026-11-09, 1,444 / 151 / 75 / 527 / 413K. Dreamina's launch post says natural skin "without a greasy or artificial look": https://x.com/dreamina_ai/status/2119751497282125949 , 415 / 184 / 192 / 73 / 149K. Direct. All published benchmarks are ByteDance's own (ImagineArt).
- @EmirAILab, 2026-11-10, 123 / 51 / 22 / 8 / 38K: says Seedream 5.5 beat GPT Image 2.6 and Nano Banana 2.1 on lighting, skin pores and fabric. The post calls its own images a "concept preview". https://x.com/EmirAILab/status/2120163581673230500 . Direct. Sponsorship not stated.
- @jeffrey_dalyop_, 2026-11-11, 10 / 2 / 2 / 6 / 2.9K: same prompt against GPT Image 2.5; says Seedream 5.5 had more natural skin and a more defined cardigan knit. https://x.com/jeffrey_dalyop_/status/2120569415536128307 . Direct.
- Sponsored YouTube test: Seedream 5.5 won most tests and looked more real but plainer. One error was floating chopsticks. Helper.
- Against: @lyraxana, 2026-11-09, 329 / 10 / 27 / 55 / 24K, says you can feel "GPT Image distillation" in 5.5. https://x.com/lyraxana/status/2119716289581334969 . Direct.
- Against: @MervinPraison says that in his blind realism test ByteDance's older model looked the most real to him. Direct.
- Against: the 200% crop test on Reddit found 5.5 smoother with fewer pores than GPT Image 2.6. Teamday's September test called Seedream 5.0 Lite's skin the smoothest and least realistic of eight. The r/GeminiAI poster found Seedream 5.0 Pro's face slightly too clean.
- r/AI_UGC_Marketing, 2026-09-24, 83 upvotes: uses a Seedream 5.0 Pro close-up as the base still and warns that over-smoothed stills get worse when animated. https://www.reddit.com/r/AI_UGC_Marketing/comments/1wp156n/ . Helper.

**Face identity and editing**

- @MervinPraison: 6.8% unrequested change over 15 edits for Seedream 5.5, against 83.8% for Seedream 5.0 Pro. ImagineArt (vendor) measured about three times less drift than 5.0 Pro.
- @craftian_keskin, 2026-11-11, 15 / 0 / 4 / 5 / 3.3K: 15 consecutive edits against Nano Banana 2.1, praising 5.5's consistency at about $0.02 per image. https://x.com/craftian_keskin/status/2120537261875810727 . Direct.
- The sponsored YouTube test says 5.5 kept a real man's likeness best in a selfie-to-headshot task. The Reddit six-scene test says its face shape and hair colour drift. ByteDance's own chart puts it behind Nano Banana 2.1 on image-to-image realism.
- @simonecanciello uses it for UGC stills from a character sheet at $0.01 to $0.03 per image (section 3).
- Limits reported by ImagineArt: 2K maximum, and it sometimes adds unrequested text.

**Seedream 4.5:** no test from the last four months mentions it. It is two versions behind.

### 1.4 Midjourney V8.2

- r/GeminiAI four-portrait test: the poster said V8.2 was the most polished and ignored the candid brief, yet the top comment (102 votes) said it looked the least AI and a photographer agreed. Several commenters spotted a finger merging into a cup. Helper.
- r/midjourney, 2026-08-07, 11 upvotes: V8.2 reported to give plastic skin and hair compared with V8.1 on the same prompt. https://www.reddit.com/r/midjourney/comments/1vhmxy2/ . Helper.
- Pixmax (vendor, 2026-09-22): V8.2 keeps the aesthetic lead and is weaker on prompt fidelity. https://www.pixmax.ai/blog/midjourney-ai-image-model-review.html . Pexo (vendor): cinematic look, with Raw mode for plainer realism.
- Identity: the Edit Model takes up to 4 references. One r/midjourney user (4 votes) found it confusing with poor results. No test of it holding a real face was found.
- A Facebook post (33 views) describes adding skin texture to a Midjourney V8.2 image with Nano Banana 2 as an edit pass. Helper.
- Pipeline fact: Midjourney has no public API (Teamday).
- On X, no photoreal comparison that includes V8.2 was found. Posts found use it for stylised base images (@beechinour, @ElevenCreative).

### 1.5 Higgsfield Soul 2.0

- @0xROAS, 2026-11-14, 169 / 9 / 3 / 357 / 20K (article, "here's how to make hyper realistic images in 2026"): Soul 2.0 is one of his main models "for start frame or character generation only". He says Soul is great at faces and not that great at other environments and details, so every later change is made in GPT Image 2. He also says Soul 2.0 "doesnt take reference characteristics", meaning it does not copy the reference person's likeness. He says the post is not sponsored and pitches his own paid community. His example prompt is a woman sitting in an ordinary apartment kitchen, framed as an iPhone UGC frame. https://x.com/0xROAS/status/2121648738967921140 . Direct.
- Higgsfield's blog (maker, search excerpt): Soul 2.0 with Soul ID holds one face without drift, has an editorial look and a 2K maximum. https://higgsfield.ai/blog/soul-2-vs-nano-banana-pro . Helper.
- r/generativeAI, 2026-11-10, 3 upvotes: Soul 2.0 avatar likeness is impressive, with little control over pose and lighting. Helper.
- @nateherk, 2026-09-18, 69 / 9 / 6 / 151 / 38K (article): compared Soul 2, Grok Imagine 2.0, GPT Image 2.5 and another model through the Higgsfield API and preferred GPT Image 2.5, with no reason given. https://x.com/nateherk/status/2100741874029838636 . Helper.
- The only side by side found against Nano Banana Pro is from a Higgsfield creator partner and gives no verdict: https://x.com/Samann_ai/status/2024852836106874983 , 2026-02-20, 39 / 8 / 12 / 24 / 12.5K. Direct.

### 1.6 Kling Image 4.0

- Launch claims (maker and hosts): photorealistic lighting, lifelike textures, native 8K, up to 10 visually consistent images from one prompt. https://x.com/fal/status/2122712197163876760 , 2026-11-17, 131 / 11 / 17 / 38 / 15K. Press release: https://finance.yahoo.com/technology/ai/articles/kling-ai-launches-kling-image-163300875.html . Direct.
- @ozansihay, 2026-11-17, 73 / 0 / 18 / 47 / 15K: ten scenarios with identical prompts in Kling 4.0, GPT Image 2.6, Nano Banana 2.1 and Seedream 5.5 (an elderly portrait, a coffee splash, a product shot and more). The readable post names no winner. https://x.com/ozansihay/status/2122761984521486659 . Direct.
- @igus_ai, 2026-11-17, 116 / 4 / 5 / 4 / 34K: crops from one 8K portrait showing iris, lashes and lip texture, stated as no upscaling. https://x.com/igus_ai/status/2122770564054179896 . Direct.
- @HeyZoyaKhan, 2026-11-17, 257 / 37 / 12 / 83 / 65K: five examples with prompts. The post carries X's paid-promotion flag. https://x.com/HeyZoyaKhan/status/2122728752895725981 . Direct.
- Independent review (YouTube, via r/KLING, 2026-11-19): photorealism "iffy", drifts painterly, skin polished and inconsistent, hands looked real, and one edit changed a face. https://www.youtube.com/watch?v=2Hh-QJY2Grg . Helper.
- @batesbn, 2026-11-17, 4 / 0 / 2 / 0 / 262: thinks Nano Banana still looks better than the new Kling. https://x.com/batesbn/status/2122779530129526894 . Direct.
- The model is four days old. Almost all posts are launch-week praise.

### 1.7 FLUX 2 and FLUX 3

- FLUX 3 Image launch: multi-turn edits without changing other pixels, up to 4K, up to 10 references, open weights to follow. https://x.com/bfl_ai/status/2105734605621825738 , 2026-10-01, 4,587 / 456 / 205 / 2,500 / 511K. Direct.
- Older test, older model: Elser (vendor, June 2026) found Flux 2 Pro best for hands, skin pores and film grain, winning 45% of a 20-person blind vote, but keeping a face in only 60 to 70% of eight images. https://www.elser.ai/blog/gpt-image-2-vs-flux-vs-nano-banana . Direct.
- Pexo (vendor, no own test) names FLUX 3 its pick for skin texture, hands and fine-tuning.
- r/StableDiffusion disagrees: in a skin test thread (2026-11-04, 49 upvotes) Z-Image was called best for realism and FLUX 3 was dismissed; another thread calls FLUX 3 worse than Krea 2 plus an identity-edit LoRA. https://www.reddit.com/r/StableDiffusion/comments/1xnuxez/ , https://www.reddit.com/r/StableDiffusion/comments/1x6w9pp/ . Helper.
- Flixly (vendor) says FLUX 3 came close to the top models at a fraction of the price. Artificial Analysis ranked FLUX 3 Image 13th in October 2026 (via Pexo).
- On X, no practitioner realism test of FLUX 3 was found.

### 1.8 Other models that sources say match or beat the candidates

- **MiniMax H3 Image** (open model, November 2026). Arena: top open model in multi-image edit, tied with Nano Banana 2 and Nano Banana Pro. https://x.com/arena/status/2121071949841596620 , 2026-11-13, 264 / 9 / 29 / 65 / 27K. @jun_song calls it the most realistic on a shared night-selfie prompt: https://x.com/jun_song/status/2120517153225052176 , 109 / 2 / 8 / 33 / 10K (helper). @Lazzy_soul reports a 4K portrait in 10 seconds with visible pores: https://x.com/Lazzy_soul/status/2120574314118549723 , 48 / 5 / 7 / 8 / 29K. @Tech2Wild: wins on realism against Qwen Image 2.1 but "not a sweep": https://x.com/Tech2Wild/status/2120201346888732960 , 114 / 5 / 12 / 60 / 12K. Direct for the last three. A vendor account says Seedream 5.5 won the same selfie prompt: https://x.com/EvoLinkAi/status/2120924589413069030 .
- **Krea 2.** r/StableDiffusion (2026-11-07, 26 upvotes): hard to beat for realism, but biased toward glamour faces (45 votes on that criticism). https://www.reddit.com/r/StableDiffusion/comments/1xq6gif/ . Also named for stills in r/generativeAI. Helper.
- **Z-Image.** Called best for realism in the r/StableDiffusion skin test (9 votes). Helper.
- **Grok Imagine Image 2.0.** Tied with Nano Banana 2 for the most convincing photograph in Teamday's mid-40s bakery test. Direct.
- **Meta Muse Image.** The only model in Teamday's test that obeyed "candid" (she looks off camera, mid-task), at $0.01 per image. Direct.
- **Ideogram.** Ideogram 4.5 held a face best in the chained-edit drift test (0.93). Ideogram 4.6 launched 2026-11-19 with a maker claim of "dramatically better realism and texture detail": https://x.com/ideogram_ai/status/2123461101224624402 , 950 / 134 / 124 / 395 / 102K. Direct for the launch post.
- **A trained character LoRA.** Several Reddit replies say a trained LoRA still holds identity better than any reference image. Helper.
- **The video model as the still generator.** Higgsfield (vendor) generated a frozen 4-second Seedance 2.5 shot, upscaled it with Topaz and exported a frame, and reports the character stayed on-model in 10 of 10 takes where both image models drifted in 20 of 20. Their stated caveat: one scene, judged by their own team. Direct.

---

## 2. Prompt phrases and settings that sources credit for realism

Quotes are kept to a few words. Everything else is paraphrased.

**Say where the photo came from, not that it is realistic**

- @ViralOps_ (2026-10-09, 39 / 3 / 2 / 90 / 5K): images look fake because everything is too perfect. Name the kind of photo (a frame from a phone video, a casual photo by a friend), describe an ordinary person, ask for a moment and not a pose, and keep lighting uneven and framing casual. https://x.com/ViralOps_/status/2108572050864644571
- @0xROAS's kitchen prompt frames the image as a paused frame from an amateur phone video, names a front-camera focal length of about 26mm, deep depth of field and slight motion blur on a moving hand, and ends with a list that rules out cinematic lighting, studio equipment, background blur and beauty filters. Closing phrase: "unretouched everyday texture".
- r/Seedance_AI (2026-09-20, 71 upvotes), top reply: drop the word photorealism and the skin-texture words, and prompt a candid phone photo. https://www.reddit.com/r/Seedance_AI/comments/1wlke8z/ (helper)

**Skin and texture lines**

- @alex_prompter (2026-09-01, 64 / 6 / 6 / 82 / 11K): "Natural skin texture, visible pores, no smoothing". He also says to name where the light comes from and to give a lens. https://x.com/alex_prompter/status/2094760945457463730
- @abxxai (Sep 9 thread, 2,688 / 245 / 136 / 4,570 / 393K): character-sheet prompts end with "no retouching, no beauty filter". https://x.com/abxxai/status/2097698694296686623 (helper)
- @simonecanciello (2026-11-16, 185 / 12 / 4 / 227 / 11K): "realistic skin texture, and subtle smartphone grain". https://x.com/simonecanciello/status/2122379633723068525
- @NotjustRen00: "restrained digital sharpening" and "subtle photographic grain" (helper).
- @johnAGI168 (Higgsfield CPP, 22 / 3 / 0 / 18 / 2.5K): fine visible pores, peach fuzz, subsurface scattering, 35mm film grain. https://x.com/johnAGI168/status/2122194802343075968

**Camera and era**

- @abxxai: an "early-2000s point-and-shoot digicam" with harsh on-camera flash, CCD tones and digital noise (helper).
- @tealdog2 (0 likes, 618 views), Midjourney: names a compact camera, 24mm, f/2.0, harsh on-camera flash, grainy digital texture, then `--raw --stylize 600 --hd`. https://x.com/tealdog2/status/2119495506510664073
- @ozansihay's test prompts name real cameras, lenses and film stock (helper).

**Words to avoid**

- @jasonzhou1993: "4K, 8K, ultra detailed" produce an HDR, over-sharpened look (helper).
- Pexo: avoid "perfect" and "flawless"; name light, lens, texture and imperfection.
- r/ChatGPT: long negative lists may make GPT Image's repeating noise worse (helper).

**Identity lines**

- @alex_prompter: "Keep my face, bone structure, skin tone and hairstyle exactly recognizable".
- @simonecanciello's turnaround sheet: six views (full body front, side, back and close-up front, side, back) on a clean grey background, with "Strictly keep 100% of face, hair, body, clothing". https://x.com/simonecanciello/status/2120237536836518377 (145 / 10 / 6 / 260 / 12K)
- Flixly: pass the same reference every time and name the fixed details (freckles, a scar) in each prompt.
- @abxxai: repeat the wardrobe line word for word to stop outfit changes; mismatched light between sheets makes characters look pasted in (helper).
- @withchiay (34 / 5 / 9 / 82 / 8.8K): one clean face image plus a separate headless outfit image worked; a combined sheet confused the model, and over-detailed prompts gave stiff people. https://x.com/withchiay/status/2121331322962563459 (helper)

**Settings reported**

| Model | Setting | Source |
|---|---|---|
| GPT Image 2.6 | Sunburst for quality and repeated edits, Flare for drafts; quality levels run up to High and Maximum | Flixly; https://x.com/RobotCleopatra/status/2123389576668434565 |
| GPT Image 2.5 edit | Up to 16 reference images | https://oakgen.ai/blog/best-ai-image-generators-by-use-case |
| Nano Banana 2.1 | Up to 14 reference images; 1K, 2K, 4K | Teamday |
| FLUX 3 Image | Up to 10 references; up to 4K | @bfl_ai |
| Seedream 5.5 | 2K maximum | ImagineArt |
| Higgsfield Soul 2.0 | 2K maximum; image-to-image used for the first frame | Higgsfield blog; @0xROAS |
| Kling Image 4.0 | Native 8K; up to 10 consistent images per prompt | fal |
| Midjourney V8.2 | Raw mode for plainer realism; Edit Model takes up to 4 references | Pexo; r/midjourney |

---

## 3. Multi-model workflows people describe

1. **Soul 2.0 for the face, GPT Image for everything else.** @0xROAS: find a reference image, have an LLM write the prompt, generate the character or start frame in Soul 2.0 image-to-image, then make all scene changes in GPT Image 2 because it locks the character well in image-to-image and handles rooms and details better. https://x.com/0xROAS/status/2121648738967921140
2. **Nano Banana Pro reference image, then Seedance 2.5 reference mode.** @maxxmalist: find a real UGC video as a style reference, build the reference image in Nano Banana Pro, then Seedance 2.5, with Wan 3.0 as a cheaper option. His quoted post says to spend at least half the time on the first frame. https://x.com/maxxmalist/status/2118433993486205051
3. **GPT Image 2.5 character sheets and location still, then Seedance 2.5.** @abxxai: a four-panel sheet per person and one location image; Seedance takes the location image as the exact first frame and the sheets as face and identity only. Carries #DreaminaCPP. https://x.com/abxxai/status/2097698694296686623 (helper)
4. **Character sheet plus product plus background, composed in Seedream 5.5.** @simonecanciello: three references (character sheet, product, background) in one prompt for a smartphone-style photo; video in Wan 3.0. https://x.com/simonecanciello/status/2122379633723068525 . An earlier post of his used GPT Image 2.5 for the avatar: https://x.com/simonecanciello/status/2117697567098331419 (801 / 57 / 56 / 1,959 / 125K, helper).
5. **Nano Banana Pro for the face pass, GPT Image 2 and Seedream 5.0 Pro for the wider frame.** r/generativeAI, 2026-07-31, 46 upvotes. https://www.reddit.com/r/generativeAI/comments/1vbljo7/ (helper)
6. **One face, a four-view sheet, reused as reference.** @k1rallik, 2026-10-05, 1,446 / 152 / 46 / 4,725 / 5.0M: ChatGPT Images or Nano Banana 2 for stills, Nano Banana Pro for hard angles. https://x.com/k1rallik/status/2107119249621676069 (helper)
7. **Texture pass on a Midjourney image.** A Facebook post describes adding skin texture to a Midjourney V8.2 image using Nano Banana 2 as the editor. Low reach (33 views). (helper)
8. **Seedance as its own still generator.** Higgsfield: generate a frozen 4-second shot from the reference sheets in Seedance 2.5, upscale with Topaz, export one frame. https://x.com/higgsfield_ai/status/2122879631791673778
9. **Lock everything before video.** @HBCoop_, 2026-11-16, 9 / 0 / 2 / 1 / 272: a character sheet for each person, an image of each location, and the lighting for each time of day, because the video model copies these images. https://x.com/HBCoop_/status/2122373201296798151

**Seedance-specific notes from these sources**

- @jasonzhou1993: Seedance 2.5 refuses hyper-real reference faces by default, so the character must be registered as an asset (helper).
- @beechinour (553 / 44 / 16 / 1,678 / 372K): use a character sheet with three face angles and an environment sheet with two or three angles, 4 to 10 references per prompt, and include a face-stability line in every prompt. https://x.com/beechinour/status/2085364884154560549 (helper)
- r/AI_UGC_Marketing: over-smoothed stills get worse once animated (helper).
- Reference capacity: Seedance 2.0 takes up to 9 image references (https://x.com/magnific/status/2095240435774140770); Seedance 2.5 is described as taking up to 50 multimodal references (https://x.com/AGTPinsights/status/2120735865152421955).

---

## 4. Reference posts and creators

Selected because the post text, the prompt or the comments describe hyper-real, textured output. I did not look at the images.

| # | Post | Date and engagement | What it shows |
|---|---|---|---|
| 1 | https://x.com/0xROAS/status/2121648738967921140 | 2026-11-14, 169 / 9 / 3 / 357 / 20K | Soul 2.0 start frame of a woman in an ordinary apartment kitchen, iPhone UGC style, with the full prompt. |
| 2 | https://x.com/abxxai/status/2097698694296686623 | 2026-09-09, 2,688 / 245 / 136 / 4,570 / 393K | Digicam-flash character sheets in GPT Image 2.5 carried into Seedance 2.5. |
| 3 | https://x.com/abxxai/status/2117621038951563313 | 2026-11-03, 1,359 / 116 / 99 / 2,792 / 146K | Realistic AI character video with a workflow thread (replies not recovered). |
| 4 | https://x.com/flowersslop/status/2097417415931892084 | 2026-09-08, 1,064 / 13 / 92 / 399 / 132K | GPT Image 2.5 beside Nano Banana Pro on the same references and prompt. |
| 5 | https://x.com/maxxmalist/status/2118433993486205051 | 2026-11-05, 430 / 37 / 24 / 1,133 / 49K | UGC talking video built from a Nano Banana Pro first frame. |
| 6 | https://x.com/simonecanciello/status/2122379633723068525 | 2026-11-16, 185 / 12 / 4 / 227 / 11K | Seedream 5.5 smartphone-style UGC photos from a character sheet. |
| 7 | https://x.com/simonecanciello/status/2117697567098331419 | 2026-11-03, 801 / 57 / 56 / 1,959 / 125K | iPhone-selfie avatar in GPT Image 2.5 and a six-view turnaround sheet. |
| 8 | https://x.com/jasonzhou1993/status/2099837130927427989 | 2026-09-15, 386 / 35 / 27 / 1,198 / 221K | One JSON prompt across five models, with the failure modes named. |
| 9 | https://x.com/ozansihay/status/2122761984521486659 | 2026-11-17, 73 / 0 / 18 / 47 / 15K | Four-model grids across ten scenarios, including an elderly portrait and a coffee splash. |
| 10 | https://x.com/EmirAILab/status/2120163581673230500 | 2026-11-10, 123 / 51 / 22 / 8 / 38K | Seedream 5.5, GPT Image 2.6 and Nano Banana 2.1 on pores, fabric and golden-hour light. |
| 11 | https://x.com/igus_ai/status/2122770564054179896 | 2026-11-17, 116 / 4 / 5 / 4 / 34K | Unedited crops from a Kling Image 4.0 8K portrait. |
| 12 | https://x.com/LiamEtherson/status/2120816429599474119 | 2026-11-12, 85 / 80 / 76 / 52 / 31K | Seedream 5.5 skin with pores and stray hair in harsh sun, against Nano Banana. |
| 13 | https://x.com/VibeEverything/status/2120470052919271610 | 2026-11-11, 54 / 8 / 6 / 95 / 15K | The night handheld-selfie prompt that several accounts reused as a realism test. |
| 14 | https://x.com/EvoLinkAi/status/2120924589413069030 | 2026-11-12, 8 / 1 / 4 / 2 / 841 | That prompt in Seedream 5.5, MiniMax H3, GPT Image 2.6 Flare and Nano Banana 2.1 (vendor). |
| 15 | https://x.com/Lazzy_soul/status/2120574314118549723 | 2026-11-11, 48 / 5 / 7 / 8 / 29K | MiniMax H3 Image 4K portrait with pores and small imperfections. |
| 16 | https://x.com/NotjustRen00/status/2114642871269896322 | 2026-10-26, 269 / 28 / 1 / 254 / 23K | Nano Banana 2.1 flow that keeps one face across shots in the same chat. |
| 17 | https://x.com/dreamydigiarts/status/2108475052437983290 | 2026-10-09, 86 / 7 / 1 / 85 / 7.9K | Nano Banana 2.1 image of a woman in her 40s whose prompt names skin imperfections. |
| 18 | https://www.reddit.com/r/GeminiAI/comments/1xtfr1v/ | 2026-11-11, 28 upvotes, 102 comments | Four portraits from four models, with a comment thread arguing over which looks least AI. |
| 19 | https://www.teamday.ai/blog/best-ai-image-models-2026 | Updated 2026-10-29 | Eight models on a mid-40s woman holding a tray of croissants, with full-size files linked. |
| 20 | https://www.youtube.com/watch?v=58_wM5TwJyc | November 2026, views not captured | Seedream 5.5, GPT Image 2.6 and Nano Banana Pro on portraits and a selfie-to-headshot (sponsored). |

---

## 5. Where the evidence is thin or conflicting

**Thin**

- **Nothing tests this exact subject.** No source compares models on cooking, food, steam or hands at work. Hands are mentioned in three places only (the r/GeminiAI test, the June Elser test, the Kling review). The single test with a woman in her mid 40s is Teamday's bakery prompt, and it used Nano Banana 2, which has since been replaced.
- **Faces in tests are mostly young.** Nearly every portrait prompt found describes a woman in her 20s. Skin texture on a mid-40s face is close to untested.
- **Sample sizes are small.** Most comparisons are one prompt and one shot per model.
- **The newest models are days old.** Kling Image 4.0 (four days), Ideogram 4.6 (two days), Seedream 5.5 (twelve days), GPT Image 2.6 (seventeen days). Their coverage is mostly launch-week posts.
- **Midjourney V8.2, FLUX 3 and Seedream 4.5** have almost no practitioner realism posts on X in this window.
- **Soul 2.0** has one detailed practitioner source (@0xROAS) and no independent side by side with a verdict.
- **Missing verdicts.** The threads from @techhalla (Nano Banana 2.1 vs GPT Image 2.5, 20 prompts, paid-promotion flag) and @ozansihay could be read only at the root post, which names no winner.
- **Bias.** Most blog comparisons come from platforms that sell access to the models. Several X accounts are creator partners or run paid communities. Maker benchmarks (ByteDance, Kling, Higgsfield) are their own.
- **No visual check.** I did not inspect any image, so nothing here confirms a realism claim.

**Conflicting**

1. **GPT Image 2.6 skin.** Two Reddit testers say it shows the most real pores. Commenters in the same thread, a sponsored video and an r/ChatGPT thread report a mosaic or checker pattern and waxy skin. @flowersslop calls the look hyper-detailed.
2. **Seedream 5.5 skin.** ByteDance and several X posters say it is the most natural. A 200% crop test says it is smoother than GPT Image 2.6, and @lyraxana says it carries a GPT Image look.
3. **Seedream 5.5 identity.** The sponsored video says it kept a real face best. A Reddit test says it drifts more than GPT Image 2.6. ByteDance's own chart puts it behind Nano Banana 2.1 on image-to-image.
4. **Nano Banana identity.** Three vendor blogs and @studio_yebisu recommend it for keeping a face. Higgsfield, @MervinPraison, the drift test and Reddit users report drift. One vendor says Pro holds likeness better than 2.1.
5. **Nano Banana realism.** @flowersslop and @maxxmalist say Pro reads as a real phone photo. @LiamEtherson says Nano Banana is over-sharpened next to Seedream 5.5.
6. **Best first-frame model.** Soul 2.0 (@0xROAS), Nano Banana Pro (@maxxmalist, @flowersslop, @jasonzhou1993), GPT Image 2.5 (@abxxai, @simonecanciello, @nateherk), GPT Image 2.6 (@studio_yebisu), Seedream 5.5 (@simonecanciello's later posts).
7. **Soul 2.0 and likeness.** @0xROAS says it does not carry the reference person's likeness. Higgsfield says Soul ID holds one face. These may describe two different features. **(inference)**
8. **Midjourney V8.2.** The most-upvoted comment in the Reddit test found it the most photo-like. r/midjourney users report plastic skin, and the test's own poster said it ignored the candid brief.
9. **FLUX 3.** One vendor names it best for skin texture. r/StableDiffusion commenters reject it in favour of Z-Image and Krea 2.
10. **Kling Image 4.0.** The maker and launch posts claim photographic realism. The one independent review found it inconsistent.
11. **Prompt wording.** Several sources say to ask for visible pores. A Reddit reply and @jasonzhou1993 say detail words push the image toward an over-sharpened look.
12. **Character sheet format.** A single multi-view sheet (@abxxai, @simonecanciello) against separate face and outfit files (@withchiay).
