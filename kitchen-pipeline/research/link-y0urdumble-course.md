# Report: "How to build a 2.5D motion studio with Opus 5.5 (Full Course)" by Y0urDumble

Source: x.com/Y0urDumble/status/2115164938884862375 (article id 2115149367057256448), posted 2026-10-27. The article body sits in the ScrapeCreators JSON at article.article_results.result.content_state (blocks plus entityMap). All of it was read. This report only restates what the article says.

Caveats from the file:
- Block "09. The cut-out ri..." is cut off in the source, so that heading is truncated. Its body text is intact.
- The article states it does not know the real pipeline behind the reference channel (Ricks Clips). Everything below is the author's own open-source recipe for the same format.
- Embedded videos and images are not in the JSON as text, so any prompts shown only inside images are not captured.

## 1. The pipeline, step by step

Format being built: a vertical short, 1080x1920, 30 fps, 55-70 seconds. Flat 2D characters stand inside lit 3D sets ("2.5D"). One voice tells one true story.

Studio and tools named:
- Claude Code on Opus 5.5 (xhigh effort for a new episode, medium for fixes and re-renders).
- Blender 4.2+, driven by "MCP for Blender" (ahujasid/mcp-for-blender, installed with uv).
- LottieFiles/motion-design-skill (timing, easing, Disney's 12 principles).
- remotion-dev/skills (Remotion, assembles picture, captions and sound).
- openai-whisper (word-level timestamps).
- earshot (open-source MCP so an agent can listen to audio).
- ffmpeg / ffprobe, Poly Haven (CC0 HDRIs and textures), Wikipedia (story source), YouTube Studio retention graph.

Steps in order:
1. Analyze a reference as a format. Extract frames with ffmpeg (fps=2, scale 540 wide), then have Claude write REFERENCE.md: every cut with timestamp, what is 2D vs 3D per shot, camera move per shot, caption style, hook line and twist position. Each value is labelled MEASURED, ESTIMATED or DECISION. The prompt ends by asking for 5 decisions for an original episode.
2. Install only what the film needs (the Blender MCP, motion-design skill, Remotion skills, Whisper). The author says to read each repo before installing because skills are code.
3. Write house rules once in CLAUDE.md (format, story, look, banned list, review rule).
4. Story. Claude pitches 5 true stories with 2 sources each, the author picks one, Claude writes a 150-170 word script plus sources.md. The author says to check sources yourself and never fully hand that step off.
5. Script to shot list (shotlist.md). One shot per idea, 1.5-3 s each, with SET, CAMERA, CHARACTER, PROP, SOUND fields. 3-5 reusable sets per 65 s episode. Key beats are then written in global frame numbers at 30 fps.
6. Build sets in Blender through MCP in three passes: BLOCK, LIGHT, DRESS (details in section 2).
7. Build the hero prop as a real 3D object, with a 6-angle look sheet, then place it in the set.
8. Characters: Claude designs SVG parts and an expression sheet, exported as PNG at 2x, imported into Blender as planes on one rig.
9. Acting line per shot before animating (thought, anticipation, action, hold).
10. Voice: the author records it. Whisper gives word timestamps. Captions are built in Remotion from the JSON.
11. Sound: cues are written against picture events in frame numbers. earshot is used to listen to the mix and check it.
12. Review loop (section 4): contact sheet and phone sheet, critic pass, fix the 3 worst problems, re-render only those frames, repeat.
13. Export check with ffprobe (1080x1920, 30/1 fps, planned duration).
14. Package the loop as a Claude skill (cartoon-studio) so the next episode is one line.
15. Publish to YouTube, then use the YouTube Studio audience retention graph to find where people leave and fix that kind of shot next episode.

## 2. How the 3D sets are built and lit

- Tool: Blender, controlled by Claude through MCP for Blender. The MCP runs a small server inside Blender. Claude writes Blender Python itself. The MCP adds a `look` tool (shows Claude the viewport, a camera, a multi-angle sheet or an animation strip) and `search_assets` (pulls Poly Haven HDRIs and textures). The article calls `look` "the whole game" because the agent checks its own work.
- Who builds them: the agent (Opus 5.5 in Claude Code), not a human modeller. The author only reviews sheets.
- Three passes, stopping after each:
  - BLOCK: grey shapes for walls, throne, pillars, floor. All cameras from shotlist.md are placed. Claude uses `look` on each camera and sends a sheet.
  - LIGHT: one motivated key light (the windows), warm practicals (candles, torches), a Poly Haven HDRI for fill. Explicitly "no 3-point studio light". Stills from 3 cameras.
  - DRESS: materials with wear and variation, banners, carpet, small props. Depth of field on every camera, focused where the character will stand.
- Look rules (CLAUDE.md): one motivated key light, warm practicals, depth of field, materials with wear, nothing perfectly clean.
- Camera: cameras are placed per shot from the shot list. Moves are slow push-in or dolly with a stated reason. "No random drift, no constant orbit." Example numbers: a push-in scales 1.00 to 1.06 over 60 frames.
- Rendering: Blender renders at exactly 1080x1920 ("Never render bigger and crop"). Fixes are rendered from the command line, either one still (`blender -b episode.blend -o //review/still_ -f 1262`) or a frame range (`-s 1215 -e 1290 -a`).
- Hero prop: always real 3D. Real-world scale, bevelled edges, material with wear in crevices, 6-angle look sheet on a neutral floor, then placed in the set at a mark.
- Sets are reused: 3-5 sets for a 65 s episode, not 30.

## 3. How characters and sets are combined, and which model does what

- There is no separate image or video generation model in this course. No Midjourney, Flux, Veo, Sora or similar is named. Opus 5.5 does everything: story, script, shot list, SVG character art, Blender Python, Remotion code, review. Whisper does transcription. earshot lets the agent listen to audio and make sound (the article says "CPU only").
- Combination method: characters are flat images on planes inside the 3D set. In Blender, use Import Images as Planes with the Emit or Shadeless shader so set lights never shade them, plus a soft contact shadow under the feet so they sit on the floor. Characters "never get realistic shading".
- Character art: Opus draws separate SVG parts on transparent backgrounds (head, body, arms, legs, costume) in flat colour with one thick dark outline weight, no gradients, no textures. Expression sheet as separate files: eyes (neutral, wide, narrow, closed, side-look), mouth (closed, small open, wide open, frown, grin), extras (sweat drop, blush). Faces work like replacement animation, swapping eyes and mouths per beat. Exported as PNG at 2x and imported as planes on one rig.
- Hero props are the exception: full 3D, not planes.
- Remotion assembles final picture, captions and sound.
- Other repos pointed to for variants (not walked through): claymation in Blender, hand-painted 2D (p5.js + p5.brush, 31 acted emotions), "painted-animation" and kinetic skills, HeyGen hyperframes (HTML video), GSAP skills.

## 4. The review loop in detail

Who or what reviews:
- Opus 5.5 acts as critic, not author, with a prompt saying it did not make the video and is "the harshest animation director". The human (author) also reviews: watches at normal speed on a phone with sound on, then once more with eyes closed, and checks sources personally.
- earshot is used as "the ears of your review" for audio.
- During building, the Blender `look` tool lets the agent self-check viewports and sheets after each pass.

What it looks at (frames come to the reviewer, never a full export watched repeatedly):
- Contact sheet: one frame per second, tiled 8x9 at 240 px wide (review/contact.png).
- Phone test: one frame per 3 s, tiled 6x4 at 360 px wide (review/phone.png).

Checks in the critic prompt:
- Does every character sit on the floor (contact shadow)?
- Is any character lit like a 3D object?
- Does any shot last longer than 3 s without a new idea?
- Are captions readable at phone size?
- Is any claim on screen missing from sources.md?

Audio checklist (earshot prompt):
- Voice always on top, music under it.
- A sound only where something physical happens.
- No whoosh repeated more than twice.
- Music resolves on the final frame.

Other standing checks:
- CLAUDE.md "Review before I see anything": contact sheet, look at it, list every problem with a timestamp, fix the 3 worst, repeat.
- Banned list: centered title on gradient, corner labels, timecodes, frame borders, everything fading in, a whoosh on every cut, any number or claim not in sources.md.
- Export check with ffprobe: 1080x1920, 30/1 fps, planned duration.
- Sound hit alignment: find the hit on the waveform and offset the clip so the peak lands on the frame (a soft lead-in shifts the audible hit).
- Physics sanity: a ball falling about 30 cm takes roughly a quarter second, so 7-8 frames at 30 fps; slower reads as floaty.

How failures are fed back:
- Critic lists every problem with a timestamp, then fixes the 3 worst, re-renders only those seconds, shows a new sheet.
- Every correction has four fields: WHERE, PROBLEM (or what is wrong), CHANGE, KEEP (what must stay fixed). The worked example gives frame ranges, the exact frame the event should land on, and a KEEP list (camera push-in, cut frame, caption timing, every other shot). It also asks Claude to render stills at specific frames, a preview of the range, check in-between frames for jumps, and report changed files.
- Fix priority order: anything wrong or missing, then readability, then timing, then visual detail.
- Revisions are numeric ("Move the hit to 1260") so an agent cannot misread them.

How many rounds: no fixed number is given. The loop is "fix the 3 worst, repeat", run until approved.

## 5. Skills and config files

Files and what they hold:
- CLAUDE.md (project house rules): Format (1080x1920, 30 fps, 55-70 s, render at exact size, flat 2D in lit 3D, new shot per idea about every 2 s, camera rules), Story (true stories only, each claim sourced in sources.md, first line hook, last line pays off), Look (set lighting, material wear, character flat colour with outline and contact shadow), Banned list, Review-before-I-see-anything rule. Claude Code reads it every run. The article cites the Claude Code memory docs.
- REFERENCE.md: output of the reference analysis, with MEASURED / ESTIMATED / DECISION labels and a list of frames to verify.
- script.md: 150-170 word script.
- sources.md: a source for every factual claim. Also used as a review check.
- shotlist.md: the contract for everything downstream. Per shot: id, words covered, duration, SET, CAMERA (with reason), CHARACTER (pose, expression from expression sheet), PROP, SOUND.
- Cue list: sound cues written next to picture events by global frame number (example: ball drop frame 1254, frog hit 1262, eyes open 1266, final line 1920).
- Acting lines: per-shot thought / anticipation / action / hold.
- review/contact.png and review/phone.png: generated review sheets.
- Third-party skills installed: LottieFiles/motion-design-skill, remotion-dev/skills. MCP: mcp-for-blender, earshot.
- The author's own skill, `cartoon-studio` (saved at ~/.claude/skills/cartoon-studio/SKILL.md; the article says to call it with /motion-studio, a name mismatch in the article). It has frontmatter (name, description) and an 8-step Pipeline (pitch 5 stories and wait for pick; script plus sources and wait for OK; shotlist with 3-5 reusable sets; Blender sets BLOCK/LIGHT/DRESS with look sheets; hero prop, characters as SVG to planes with flat material and contact shadow; acting line then animate; voice, whisper, captions, mix checked with earshot; contact sheet plus phone test, critic pass, fix 3 worst, repeat) plus Hard rules (1080x1920, true claims only each in sources.md, never copy another channel's characters, designs or scripts).

How knowledge is kept between runs:
- The CLAUDE.md and the cartoon-studio SKILL.md carry the rules to every episode.
- Per-episode folder: script.md, sources.md, shotlist.md, the cue list and the approved export are kept together and used as the template for episode two.
- The author suggests timing each stage (story, sets, characters, animation, voice, sound, review) and learning from the YouTube retention graph.
- No automatic memory or learning store beyond these files is described.

## 6. Prompts (paraphrased structure, short quotes only)

1. Reference analysis prompt. Frame: analyze a video "as a format, not as content to copy". Steps: report size, fps and duration with ffprobe; open the extracted frames; save REFERENCE.md listing cuts with timestamp and frame, 2D vs 3D per shot, camera move and direction, caption style, hook line and twist. Label every value MEASURED / ESTIMATED / DECISION; name the exact frames to check when uncertain. Close with 5 decisions for an original episode. Warning: Claude's spatial estimates from images are approximate, check against the frame.
2. Story and script prompt. Find 5 true stories matching title patterns ("The [object] That..." and "Why [thing] Always..."). Per story: one line, why a 12-year-old and a 50-year-old would repeat it, 2 openable sources. Then for the chosen one write 150-170 words, one narrator, short sentences, line 1 is a hook with a promise, a twist around second 40, last line pays off the hook, plus sources.md.
3. Shot list prompt. Split script.md into one shot per idea, 1.5-3 s. Fields per shot: id/words/duration, SET, CAMERA with reason, CHARACTER with expression from the sheet, PROP (must be 3D), SOUND only if physical. "Reuse sets."
4. Set build prompt (in Blender via MCP). Three named passes, BLOCK, LIGHT, DRESS, with a deliverable (look sheet or stills) after each. Light spec: motivated key plus practicals plus HDRI fill. Render size fixed.
5. Hero prop prompt. Object with reference, real-world scale, bevels, worn material, 6-angle look sheet on neutral floor, then place at the mark.
6. Character prompt. Separate SVG parts on transparent backgrounds, expression sheet with listed eyes and mouths, flat colour and one thick outline weight, PNG at 2x, import as planes on one rig.
7. Acting prompt. Before animating, write an acting line per shot with thought, anticipation (eyes narrow "4 frames before anything else moves"), action tied to a word, hold of 10 frames. Rules: no idle bounce, every move starts with a look, swap mouths only on stressed words.
8. Caption prompt. Read the Whisper JSON, build a Remotion caption layer: 1-2 words at a time, cut on each word's start time, bold white with dark outline, centre-low in the 9:16 safe area, pop-in only on stressed words, then align every shot cut to its word.
9. Audio review prompt. Listen to the mix with earshot and check against shotlist.md: voice on top, physical sounds only, whoosh limit, music resolves on the final frame.
10. Critic prompt. Open both sheets; Claude "did not make this"; checks listed in section 4; list problems with timestamps; fix the 3 worst; re-render only those seconds; show the new sheet.
11. Scoped revision prompt. Fields: WHERE (frame range), PROBLEM (with frames), CHANGE (only the specific element, easing "ease-in (gravity), no bounce"), KEEP (list), then render specified stills and a preview, check in-between frames, report files.

Commands given: Whisper `--model small --word_timestamps True --output_format json`; ffmpeg frame extraction and tiling; Blender CLI single frame and range; ffprobe export check.

## 7. Numbers

- Reference video: 65 s, 27M views in 8 days (posted Oct 19 on YouTube); same channel (Ricks Clips) has other shorts at 13M, 10M and 10M views.
- Format: 1080x1920, 30 fps, 55-70 s episode, new shot about every 2 s (1.5-3 s per shot), 3-5 sets per episode, captions 1-2 words at a time, script 150-170 words, twist around 40 s.
- Review: contact sheet 1 fps, 240 px wide, 8x9 tile; phone sheet 1 fps per 3 s, 360 px wide, 6x4 tile; fix the 3 worst per round; shot over 3 s without a new idea is flagged.
- Timing examples: push-in 1.00 to 1.06 over 60 frames; ball fall 7-8 frames at 30 fps; anticipation 4 frames; hold 10 frames; music drops out 20 frames; 6-angle hero prop sheet.
- Character art exported at 2x; 5 expression/eye options, 5 mouth options, 2 extras.
- Reference frame extraction: fps=2, 540 px wide.
- Costs: none stated. Hours: none stated; the author only says to time your own job. The article says the tools are free.
- Post engagement from the JSON (not from the article text): about 1.13M views, 1,077 likes, 232 reposts, 3,339 bookmarks, 16 replies, 23 quotes.

## 8. Links the article points to

Repos (listed as checked on October 27, 2026):
- github.com/ahujasid/mcp-for-blender (Blender control)
- github.com/angrypenguinpng/blender-claymation-skill (claymation in Blender)
- github.com/LottieFiles/motion-design-skill (animation principles)
- github.com/greensock/gsap-skills (GSAP)
- github.com/remotion-dev/skills (video assembly; docs at remotion.dev/docs/ai/skills)
- github.com/heygen-com/hyperframes (HTML video framework)
- github.com/JohnHeibel/ClaudeAnimationBase (hand-painted 2D, p5.js + p5.brush)
- github.com/tuzhechen2005/opus-video-skills (painted and kinetic skills)
- github.com/Leonxlnx/earshot (sound for agents)
- github.com/openai/whisper (word timestamps)
- github.com/lemomo-ai/lemo-opuscar (59 film styles made in code)
- github.com/zhuyansen/awesome-claude-video-skills (180 video skills, graded)

Docs and references:
- https://en.wikipedia.org/wiki/Zhang_Heng (story source)
- https://platform.claude.com/docs/en/build-with-claude/vision
- https://code.claude.com/docs/en/memory
- https://polyhaven.com/license
- https://docs.blender.org/manual/en/latest/modeling/meshes/import_images_as_planes.html
- https://docs.blender.org/manual/en/latest/advanced/command_line/arguments.html
- https://ffmpeg.org/ffmpeg-filters.html and https://ffmpeg.org/ffprobe.html
- https://support.google.com/youtube/answer/1311392 (monetization policy)
- https://blog.youtube/news-and-events/disclosing-ai-generated-content/
- Embedded tweets (IDs only): 2102435511222890900, 2102458348511879448 (Alex Albert Blender demo), 2103515655760982273 (Claude account roundup).

Platform advice in the article (Part 9): study the grammar, never copy content; original episodes rather than templates because YouTube monetization targets mass-produced repetitive content; label content that could pass as real footage; keep facts sourced.
