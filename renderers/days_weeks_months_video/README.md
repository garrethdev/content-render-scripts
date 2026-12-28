# 7 Days 7 Weeks 7 Months video

Content type `days_weeks_months_video` (Character 6). Three library clips back to back with text on each:
the hook ("9 days after he said he wanted a divorce"), then "9 weeks" with slide 2, then "9 months" with slide 3.

- Rows: written by the n8n workflow "7 Days 7 Weeks 7 Months Writer" into `days_weeks_months_video`.
- Clips: `character6_dwm_clips` (bucket `video-library`), picked by the writer (`clip_days`, `clip_weeks`, `clip_months`).
- Output: 1080x1920, 24 fps, about 14 seconds, no sound (music is added when it posts).
- Upload: `kitchen-character/days-weeks-months-video/renders/<date>/<content_id>.mp4`.

```
python3 render_dwm.py --batch DWM-20261228      # rows waiting to render
python3 render_dwm.py --dry-run                 # render only, no upload, no row changes
```

The first batch (DWM-20261220) was rendered by a script that was never saved here. This one was rebuilt on
2026-12-28 from those finished videos; sizes and positions were matched against DWM-202612200621-05.
