# Weekly remix rules (Peptide Miracles)

Runs Saturday 9am ET over the 7 days before (Instagram posts, IG plus FB views). Picks 10 to 15 source posts, drafts a remix for each, and queues them for review. Nothing posts or schedules without approval.

## Numbers used
- Lane medians: middle skip rate and middle watch time of the post's own content type that week.
- hook_idx = lane skip median / post skip rate (higher is better).
- watch_idx = post avg watch / lane watch median.
- reach_x = post views / the account's 28 day median views.
- fb_views from fb_post_performance. Judge score (deep analytics) breaks ties.

## Types, in this order, each source used once
1. Account retry (up to 4): reach_x 1.5 or less, and either hook_idx 1.25+ with watch_idx 1.0+, or 5,000+ FB views. Same post, newer account. Copy unchanged except a caption that breaks a rule.
2. Make it better (up to 3): 5,000+ views and watch_idx under 1.5. Same story, tighter opening and ending.
3. Reuse the hook (up to 3): hook_idx 1.6+, 1,000+ views, not a rendition (.01). New story from the story bank in the same hook shape.
4. Retell the story (up to 4): watch_idx 1.8+, 1,000+ views. Same story in another format (Story Wall to Thursday Story, Divorce Recovery alternates Thursday Story and Story Wall).
- Under 10 picks: add the best remaining by hook_idx times watch_idx, both 1.2+, 500+ views.
- Retired lanes are never picked (kitchen quote, viral theories, journey 3 slide, comparison).

## Copy rules
- No ampersands, no em or en dashes, no closing question, stories end on a concrete moment.
- HIP humanizer on every text field except hooks, slide 1, end cards and names. A retry skips HIP.
- If HIP changes a fact, use its runner-up or the draft. Divorce Recovery and Thursday Story stay lowercase; Thursday Story keeps its "i'm telling my best friend" opener.

## Where it lives
- Supabase: remix_candidates(week_end), remix_sources(week_end), table remix_queue.
- n8n: [Content] Weekly Remix Drafts (review only).

## Loading and rendering a week

`remix/2026-12-12/` holds the first week: `final.json` (the 12 approved remixes), `gen_load.py` and the SQL it wrote. New pieces go into their lanes with batch `rmx-<date>`, unrendered and not ready. Retries copy the live video with a new caption and stay on Hold until they are placed on a different account, because the scheduler can't avoid the original one.

Render a batch on the Mac with `python3 renderers/weekly_remix/render_remix.py --batch rmx-<date> --thursday-renderer <path to render_thursday_story.py>`. The usual gatekeep pass then approves each piece, and the scheduler trigger marks it ready.
