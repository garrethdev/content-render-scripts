# Dec 14 batch: render, upload, mark

One command renders the 56 approved pieces for the week of Dec 14 on the Mac, uploads them and
updates their rows: 23 Trend Format (`tf-20261214`), 23 Rules List (`RUL-1214`) and 10 Thursday
Story (`ts-20261214`).

From your content-render-scripts folder (it leaves your current branch and unsaved work alone):

```bash
git fetch origin claude/copy-review-dec14 && git worktree add ../dec14-render FETCH_HEAD && python3 ../dec14-render/renderers/dec14_batch/render_dec14.py --thursday-renderer "$PWD/renderers/thursday_story_video/render_thursday_story.py"
```

Add `--dry-run` to render and check the files without uploading. `--lane trend|rules|thursday`
and `--only <content_id>` narrow it. Rows already rendered are skipped, so running it again only
picks up what failed.

- **Trend Format:** the Story Wall look (one block of text over a kitchen clip, 8 s, text off for
  the last second), least used kitchen scene first, never the same scene twice in a row.
- **Rules List:** `renderers/rules_list_video`, keeping each row's format. Photos start a few
  places on from the last batch and clips from the least used scenes.
- **Thursday Story:** the local renderer that made the 25 loaded videos, fed a stories file built
  from the rows in the same shape as its `stories_batch4.json`. Glasses and teal only; any other
  backdrop stops the lane.
- **Ready:** the script never sets `scheduler_ready`. Each table's trigger sets it once the
  Pre-Publish Gate has approved the row and the video, caption and song are in.
- **Check:** every file must be 1080x1920 and the lane's length before upload. At the end it saves
  `out/compare_<lane>.jpg`, a frame from a live video of that lane next to frames from the new ones.

Offline test (no Supabase): `--fixtures <dir>` with `rows.json`, `photos.json`, `clips/<n>.mp4`
and `photos/<file>`, plus `RULES_LIST_FONT` pointing at TikTok Sans. All 56 rendered and passed
the checks that way on 2026-12-12.
