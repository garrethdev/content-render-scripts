# Approved copy on hold, 2026-12-17

Copy Garreth approved on the review board (https://claude.ai/artifact/WwAi6SsUf3j5w7A7hoJ94M) that is waiting for him to render. Nothing here is in a pipeline table yet, so no renderer or scheduler can pick it up.

| File | Lane | Rows | Loads into |
|---|---|---|---|
| `thursday_story_video.rows.json` | Thursday Story | 17 | `thursday_story_video` |
| `divorce_recovery_carousel.rows.json` | Divorce Recovery | 6 | `divorce_recovery_carousel` |

Each file is a JSON array of rows shaped for its table. Columns not listed take the table defaults.

- Thursday Story rows are not humanized.
- Divorce Recovery rows use the writer's own row mapping with hold on: `status` scripted, `render_status` review, `posting_status` Hold. Deck DR-229046-6 (the paddleboard story) was rejected and is left out. Captions are empty because the Caption Maker writes them.
- Age Statement (14 rows) is not here. Those rows are already in `age_statement_video`, batch `as-229039`, unrendered, no gatekeep status, not scheduler ready.

To release: insert each file's rows into its table, then render.
