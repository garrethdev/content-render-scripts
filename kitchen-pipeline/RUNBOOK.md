# Runbook: how one setting goes from the room to a finished clip

The `bible` section of the config and `research/link-adriansolarzz-bible.md` govern every step. Makers run on a lower model; judges run on the strongest model and never judge their own work. Nothing a judge has failed goes to Garreth.

Read `config/pipeline.json` first. This file gives the exact calls. Tools named here are the Higgsfield connector tools (load them with ToolSearch: `media_upload`, `media_confirm`, `generate_image_batch`, `generate_video`, `jobs_wait`).

## 1. Layout from the room
```
python3 scripts/render_scene.py <shot_id> --still      # one frame: scenes/out/kitchen_a_<shot_id>_first.png
python3 scripts/render_scene.py <shot_id>              # 5 s clip:  scenes/out/kitchen_a_<shot_id>.mp4
```
Upload both to Higgsfield: `media_upload` with `files: [{filename, content_type}]`, then for each returned `upload_url` run `curl -s -o /dev/null -w "%{http_code}" -X PUT -H "Content-Type: <type>" --data-binary @<file> '<upload_url>'` (retry on a 5xx), then `media_confirm` with the media ids and `type` image or video.

## 2. Still
Prompt: `python3 scripts/pipeline.py prompt image <shot_id>`.
`generate_image_batch`, one request per try, each with:
- `model: gpt_image_2_6`, `aspect_ratio: "9:16"`, `resolution: "1k"`, `quality: "high"`, `use_unlim: false`
- `medias`, all with role `image_references`, in this order: face photo 14, face photo 15, the master plate of the kitchen (by its Higgsfield job id, config kitchen.master_plates), the layout frame. For a setting with no person: the master plate, the layout frame. The Higgsfield media ids of the three library photos are in the config under `reference_material.identity_photos.higgsfield_media_ids`.
Make two tries per setting, three when a knife is in the shot. Wait with `jobs_wait` (groups of 12 at most, 15 s timeout, repeat until all are done). Download each `result_url` with curl to `images/<shot_id>/try_N.png`.

## 3. Review the stills
A child agent on a lower model follows `judge/image_judge_brief.md`, writes `judge/review_<shot_id>_stills.md`, and names the best try. Record it in the config under `image_stage.approved_stills.<shot_id>` with the file, the Higgsfield job id and the one-line review. If none passes, change the prompt line the review points at (in the config, not by hand), and try again. Two rounds at most.

## 4. Clip
Prompt: `python3 scripts/pipeline.py prompt video <shot_id>` (the still is the start frame; `--with-layout` gives the older wording that used the Three.js clip).
`generate_video` with `model: seedance_2_5`, `mode: "omni_reference"`, `duration: 5`, `resolution: "480p"`, `aspect_ratio: "9:16"`, `generate_audio: false`, `use_unlim: false`, and `medias`:
- role `start_image`: the approved still (its Higgsfield job id works as the value)
- role `image_references`: face photo 15 (leave out for a shot with no person)
- no `video_references`. The Three.js layout clip misled Seedance on pose and framing; the room does its job at the still stage.
About 15 credits at 480p (80 at 1080p). The queue takes anywhere from 4 to 45 minutes. Download the `result_url` to `videos/<shot_id>/take_N.mp4`.

## 5. Post-production and review
```
python3 scripts/pipeline.py post videos/<shot_id>/take_N.mp4 post/<shot_id>/take_N_post.mp4
```
A child agent follows `judge/video_review_brief.md` on the raw clip and the post version and writes `judge/review_<shot_id>_video.md`. Fix the three worst problems and re-run this setting only. Two failed tries kills the shot (bible), then report.

## 6. Keep the records
`python3 scripts/pipeline.py record <stage> <shot_id> key=value ...` after every generation, `python3 scripts/pipeline.py learn "<section>" <decided|tested|research|assumption> "<text>"` for anything learned, and rewrite `STATE.md` when a step finishes.
