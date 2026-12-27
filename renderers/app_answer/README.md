# App Answer carousel

Two slides. Slide 1: a photo with a remark people say to her, in quotes. Slide 2: her app
(My doses) with a one to three word answer.

- Writer: n8n workflow "App Answer Writer v1" (hAi9sUfXbBqKD8D1). Run settings: count, note.
- Table: app_answer_carousel (Supabase).
- Render: `python render_app_answer.py --pieces pieces.json --photos photos.json --extras extras.json --out out/ --upload`
- The app screen is drawn in code to match the redesign colours. Swap draw_app() for real
  screen exports when the designer has them.
- Not yet: reading pieces from the table, lane registration, scheduler wiring.
