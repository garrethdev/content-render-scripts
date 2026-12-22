# Thursday Story video

Character 6 lying back, looking up at a wall of text that tells the start of a breakup story,
ending on an end card ("(rest of story in comments)" and variations). The rest of the story
goes in the pinned comment. Format copied from @thursdaydating's TikTok 7378115094678424864.

- Clips: two Character 6 before clips in Supabase (`character6_after_clips` rows 8 and 9,
  stage before, age_group old), stored under `kitchen-character/character6-before-clips/`.
- Text: Story Wall look (common/slide_text.py), in the wall space above her head, sized to fit.
- Stories: `stories_batch4.json` (40 drafts from the story agent; 3 the editor rejected are
  rendered into `editor_rejected/`).

Run: `python3 renderers/thursday_story_video/render_thursday_story.py --stories renderers/thursday_story_video/stories_batch4.json --out <folder>`
