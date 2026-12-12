# Load SQL for the Dec 14 batch

Run against Supabase with execute_sql on 2026-12-12. Rows go in unrendered, with scheduler_ready false, so nothing can post until they are rendered and gated.

- sql_thu.sql: 10 rows, thursday_story_video, batch ts-20261214 (TS-N01..N10). Glasses backdrop: N01, N03, N05, N07, N09. Teal: N02, N04, N06, N08, N10. Nothing on the bedroom clip.
- sql_trend.sql: 23 rows, trend_format_video, batch tf-20261214 (TF-N01..N23).
- sql_rules2.sql: 23 rows, rules_list_video, batch RUL-1214 (RUL-1214-01..23), odd rows video, even rows slideshow_video.

Old decks RUL-226793 and RUL-226796 stay unapproved (gatekeep_status null).

To make them ready: render each row with its lane renderer, upload to kitchen-character/<lane>/renders/<date>/<id>.mp4, set video_url and render_status 'rendered', then run the usual gatekeep and quality pass, which sets gatekeep_status 'approved' and scheduler_ready true.
