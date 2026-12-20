# Unsent video renderer (`unsent_video`, Character 6)

A 14.5 second reel over her kitchen clips. Their real line about her weight arrives in a grey
message bubble, she types the reply she wanted to send, deletes it, sends almost nothing, then one
line shows where she is now. Format approved by Garreth on 2026-12-19; look copied from a reel he
picked (dark mode iMessage crop on a black strip, bold outlined title).

## Run

```
python3 render_unsent.py --dry-run          # render waiting rows to ./out/renders, change nothing
python3 render_unsent.py                    # render, upload, update rows
python3 render_unsent.py --batch unsent-dec20
python3 render_unsent.py UN-0001 --rerender
python3 render_unsent.py --piece p.json --clip-files a.mp4 b.mp4 --out out/test   # test, no table, no keys
```

Needs `SUPABASE_URL` and `SUPABASE_SERVICE_KEY` (through `common/env`, or `--env-file`).

## Where things come from and go

- Rows: `unsent_video`, written by the n8n workflow "Unsent Writer" (saves ready pieces on Hold).
- Clips: `quote_video_clips`, kitchen scenes in one outfit per video (white T-shirt 1 to 13 and 36, blue T-shirt 28 to 33; 2, 11 and 29 put her face under the title and 39 to 42 are not kitchen, so those are left out). Two different
  scenes per video: the first runs until she sends (9 s, needs 9.3 s or more), the second to the end
  (5.5 s). The same dish filmed twice counts as one scene. Least used clips go first.
  Clips with no sound get a silent track; music is added at posting.
- Output: `kitchen-character/unsent-video/renders/<date>/<content_id>.mp4`; the row gets
  `video_url`, `render_status = rendered`, `rendered_at`, `clip_no`, `clip_no_2`.

## Layout

- 1080 x 1920, 30 fps, H.264, AAC.
- Title from 790 px down so it stays under her face in every clip; message strip centred at 1130 px.
- Nothing in the bottom 430 px. A piece that would cross into it, or reach the title, fails with
  `render_status = failed` and the reason in `render_error`.
- Straight quotes become curly ones; ampersands and dashes never reach the screen.
- Font: Inter from `common/fonts/Inter.ttf` (Regular for bubbles, Bold for title and lines).
