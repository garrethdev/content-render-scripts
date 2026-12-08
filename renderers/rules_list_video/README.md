# Rules List renderer (Character 6)

Content type `rules_list_video`, table `rules_list_video`. A deck is a hook, three numbered
things and a close: five slides, 3 seconds each, one 15 second 1080x1920 video. The copy comes
from the n8n writer and is never changed here.

```bash
pip install -r requirements.txt
python3 render_rules_list.py --batch RUL-224857 --env-file ~/pm-dashboard/.env.local
python3 render_rules_list.py --batch RUL-224857 --only RUL-224857-3 --force
python3 render_rules_list.py --batch RUL-224857 --dry-run
```

The renderer splits a batch in half, in order: odd decks are text over her kitchen clips
(`video`), even decks are photo slides played as a video (`slideshow_video`).

- **Text:** black TikTok Sans Bold in white rounded boxes, 58 px on the hook and 46 px on the
  other slides, shrinking to 34 px at most. Nothing above 230 px, text ends 430 px above the bottom.
- **Video half:** two different kitchen scenes from `quote_video_clips`. A clip of 10 seconds or
  more runs under slides 1 to 3 and a clip of 6 seconds or more under slides 4 and 5, so the
  change falls on a slide change and no clip restarts. The least used scene in the batch goes
  first, and a scene that comes round again uses its other shirt. Text stays below 800 px,
  under her face in every clip.
- **Slideshow half:** slide 1 is her, slides 2 and 3 are no-person pictures, slide 4 is a before
  photo and slide 5 an after photo, each with a weight label ("Jan 2026 192lb") top left. The
  photo ids in the script were picked by eye: her alone, face in the top 45% of the crop, so the
  bottom text clears it. No photo repeats inside a batch of 20.
- **Pictures** come only from `rich-life-images/character-6/`. The list is read fresh from
  `carousel_images` on every run and each file is checked in storage first.
- **Font:** `~/Library/Fonts/TikTokSans[opsz,slnt,wdth,wght].ttf`, or set `RULES_LIST_FONT`.

It writes `out/<batch>/<content_id>/deck.mp4` and `out/<batch>/manifest.json` (format, clips or
photo ids per deck), then uploads each video to
`kitchen-character/rules-list-video/renders/<YYYY-MM-DD>/<content_id>.mp4` and sets `video_url`,
`format`, `render_status = rendered`, `rendered_at` and `clip_key` on the row. A deck is uploaded
when it was rendered in this run or when its row has no video yet. The upload needs a service key
(`SUPABASE_SERVICE_KEY`). `--dry-run` keeps everything local. Posting and scheduler fields are
never touched. Not built yet: music.
