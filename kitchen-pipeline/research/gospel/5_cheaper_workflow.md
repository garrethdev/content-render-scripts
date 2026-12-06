# The new cheaper Seedance 2.5 workflow (pasted by Garreth 2026-11-21, "These two", with the Video Reference Blueprint again)

1. Generate in draft mode (480p). Test as many versions as needed.
2. Upscale the winner to 1080p inside Higgsfield.
3. Raise the frame rate to 50 fps: Fal AI, Topaz Interpolate, target 50, everything else default. (50 and not 60 because it is cheaper and looks the same.)
4. Bring the clip into CapCut and export at 60 fps, as in the V1 post-production lessons (we do not have those lessons; the CapCut realism edits, which likely include his grain settings, are in them).

Where our pipeline stands against it (2026-11-21):
- Step 1: done this way.
- Step 2: the Higgsfield `upscale_video` tool (bytedance, ugc preset) repainted the picture and the judge failed it. Being tested instead: finalizing the draft natively with `draft_job_id` at 1080p, which is probably what "upscale the winner inside Higgsfield" means.
- Step 3: not in the pipeline. No Fal AI access in this session. Clips are 24 fps.
- Step 4: not in the pipeline. CapCut cannot be driven from here; export is ffmpeg at 24 fps.
