# App Answer carousel

Two slides. Slide 1: a photo with a remark people say to her, in quotes. Slide 2: her app
(My doses) with a one to three word answer.

- Writer: n8n workflow "App Answer Writer v1" (hAi9sUfXbBqKD8D1). Run settings: count, note.
- Table: app_answer_carousel (Supabase).
- Render: `python render_app_answer.py --pieces pieces.json --photos photos.json --extras extras.json --out out/ --upload`
- App screens are drawn in code as stand-ins. Pass `--screens screens.json` to use real exports
  (welcome, word, options, my_doses); see the top of the script.
- Some pieces also get a video of the app (onboarding screens, then her doses, then the answer):
  slide_02.mp4 for Instagram, full.mp4 (photo then app) for TikTok. slide_02.jpg is always made.
- Not yet: reading pieces from the table, lane registration, scheduler wiring.
