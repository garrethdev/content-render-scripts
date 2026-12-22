# Cloud render run (2026-12-22)

How the week of Dec 21 lanes were rendered in the cloud workspace with Garreth's Mac closed.
The workspace has no Supabase service key, so each lane's own table-mode code was run unchanged
with three swaps (`shim.py`):

- reads come from a snapshot pulled with SQL (`snap.py` turns the SQL result into JSON),
- row updates are recorded to `<lane>_patches.json` and applied afterwards with SQL,
- uploads go through the Supabase edge function `render-upload` (`up.py`, token in
  `RENDER_UPLOAD_TOKEN`), because the n8n upload webhook kept being switched off when the
  n8n instance ran out of memory.

| Lane | Driver | Rendered |
|---|---|---|
| Age Statement | `run_age.py` | 37 |
| Trend Format | `run_trend.py` | 14 |
| Story Wall v3 | `run_sw.py` (rows built from approved-copy/2026-12-19, then inserted) | 52 |
| Divorce Recovery | `run_dr.py` (rows from approved-copy/2026-12-17 inserted first, DRC-0238 to DRC-0243) | 6 |
| Thursday Story | `renderers/thursday_story_video/render_thursday_story.py` directly | 17 |

Notes from the run:
- Age Statement: the renderer picked any active clip, including the two "before" sofa clips
  activated for Thursday Story. Fixed here: it now asks for `stage=after` only.
- Age Statement: humanized habits run longer; 11 decks needed 34 or 36 px (floor was 38). The
  driver set the floor to 34 for this run; the blueprint is unchanged.
- Arial Rounded Bold (Age Statement) and the keycap PNGs are Mac-only and not committed.
- Divorce Recovery: SF Pro installed on Garreth's Mac 2026-12-22 and copied for the run, not committed. Run all decks in one call so least-used photo picks see each other.
