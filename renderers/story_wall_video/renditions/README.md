# Story Wall renditions

Second versions of a rendered Story Wall video. Moved here 2026-12-10 from `~/story-research/story-wall-renditions/tools` on Garreth's Mac, where they were the only copy.

| Rendition | Script | What it does |
|---|---|---|
| `question_end` | `rendition_question.py <renderer dir> <content_id> <question> <out.mp4>` | Usual 8 s video; for the last second the story is replaced by one short question to the viewer, same text look. Best result so far: SW-036.01, 54K (original 2.8K). |
| `before_after_flash` (10 s) | `rendition10.py <renderer dir> <content_id> <clip_no> <before> <after> <out.mp4>` | Story text 0 to 6.5 s, before and after photos alone 6.5 to 8.5 s, text back 8.5 to 10 s. |
| `before_after_flash` (short) | `flash.py <in.mp4> <before> <after> <out.mp4> [start] [length]` | Flashes the two photos over an already rendered video (default 4.3 s for 0.7 s). Also imported by `rendition10.py`. |

`<renderer dir>` is `renderers/story_wall_video`. Both table scripts read `~/pm-dashboard/.env.local` for the service key.

`photos/` holds the Character 6 before and after photos used so far (`sheet.jpg` is a contact sheet).

These scripts write the video file only. Uploading it and adding the `story_wall_posts` row (content_id `SW-NNN.01`, `rendition`, `rendition_of`) is still a separate step.
