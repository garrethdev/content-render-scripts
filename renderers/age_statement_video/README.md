# Age statement video (Character 6)

A clip of her working out with two screens of text over it:

| Time | On screen |
|---|---|
| 0 to 4 s | "I'M 43" large, the tagline under it ("7 habits I stole from my aunt who turned 65 and still looks 40.") |
| 4 to 7.5 s | the 7 habits, keycap emoji numbers, left aligned (on screen 1.5 s longer since 2026-12-02) |

The footage plays the whole time and loops if it is short. No backdrop, no shade, no grain: clips come finished from post production.

## How the three parts connect

1. **Writer.** The n8n workflow `age_statement_writer` (6naTlw4w4z9zREP2) writes decks, judges them and saves every deck that passed as a row in the Supabase table `age_statement_video`: `content_id` (AS-<execution>-<n>), `batch` (as-<execution>), `age_line`, `hook_text` (the tagline), `habits` (7), `habits_text` (the 7 with keycap numbers), `caption`, judge scores. Writer code: `~/asmr-kitchen-pipeline/writers/habits_hook_writer.n8n.js`.
2. **Clips.** The table `character6_after_clips` holds the five finished exercise clips (treadmill, East River run, lake warm-up, glute kickbacks, pool deck), 480 x 854, 10 s, in storage at `kitchen-character/character6-after-clips/`.
3. **Renderer.** This script takes each passed row with no video yet, gives it the least used active clip, renders, uploads to `kitchen-character/age-statement-video/renders/<day>/<content_id>.mp4`, writes `video_url`, `clip_id`, `clip_key`, `render_status = rendered` and `rendered_at` on the row, and adds one to the clip's `usage_count`.

## Running it

```bash
python3 render_age_statement.py --env-file ~/pm-dashboard/.env.local                  # every passed row without a video
python3 render_age_statement.py --batch as-222503 --env-file ~/pm-dashboard/.env.local  # one writer run
python3 render_age_statement.py AS-222503-1 --env-file ~/pm-dashboard/.env.local        # one row, again if done
python3 render_age_statement.py --dry-run --env-file ~/pm-dashboard/.env.local          # render locally, change nothing
```

Both tables have no public access, so the service key is needed (`SUPABASE_SERVICE_ROLE_KEY` in the env file). A row that fails is marked `render_status = failed` with the reason in `render_error`, and is picked up again on the next run.

Test mode without the tables: `--decks decks.json --clip a.mp4 [--clip b.mp4] [--only ID] [--include-failed]` renders a writer output file over local clips into `out/test`. `KEEP_PNG=1` keeps the two overlay images.

## The look

Every value is in `blueprint.json`. It is the treadmill clip Garreth approved on 2026-11-30 (Arial Rounded Bold, white with a black outline, keycap numbers, no backdrop), scaled from 480 x 854 to 1080 x 1920, inside the Carousel Render Blueprint's margins: nothing above 230 px, nothing in the bottom 430 px, 84 px sides. The list starts at 50 px and shrinks 2 px at a time to fit, never below 38 px.

The keycap emoji are drawn once into `assets/keycap_1.png` to `keycap_9.png` with macOS text rendering, because Pillow here has no complex text layout and cannot draw keycap sequences.

## Posting

Wired on 2026-12-02 (migration `wire_age_statement_video`): registry row at 2 a week, Character 6 allowed list, ready trigger, `unified_posts` and `v_scheduler_pool` branches, and a Pre-Publish Gate filter. The renderer picks the song (least used of the 10 newest `music_trend_refresh` songs, never the same twice in a row). A row reaches stock once the gate approves it.

Still to do by hand: the Smart Scheduler MEDIA list entry for `age_statement_video` (`video_url`), in the n8n editor.
