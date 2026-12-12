# Copy review

Weekly copy review board for Peptide Miracles (Character 6).

- `build_review.py pieces.json insights.json out.html` builds the review page. Approve, reject and notes save to the page's own database (collection `reviews`, one document per piece id).
- Each week's folder holds the drafts (before HIP), the HIP results (`pieces.json`) and last week's insights.
- Copy is humanized with the n8n sub-workflow `TEST - HIP Humanizer` (pyuhELyCRbWg36cv), called by a batch workflow (week of 2026-12-14: `TEST - HIP Next Week Copy (Dec 14)`, BIBubNY9AKXIz1nM).
- Trend Format: only the body after the hook goes through HIP; the hook is the trend line and stays as written.
- Thursday Story: the whole story goes through HIP, then it is split into the on-screen part (ends on a cliffhanger plus a "rest of story below" line) and the pinned comment.

## Week of 2026-12-14
- Review page: claude.ai artifact "Next week's copy review". Decisions live in its database, collection `reviews`.
- `pieces.json` is exactly what the page shows: 10 Thursday Story, 23 Trend Format, 23 Rules List (Rules List was written and rendered by the lane writer, not HIP).
- `assemble_*.py` record which HIP try was kept for each piece and every hand fix after HIP.
- `page_test.js` checks the page with a stand-in database: `node copy-review/page_test.js <index.html> <path to jsdom>`.

## Dec 12 update: Rules List new hooks
Today's 23 rendered Rules List decks (RUL-226793, RUL-226796) reused hooks that were already posted, so the review page now shows 23 new pieces (RL-N01 to RL-N23) instead. `2026-12-14/rules_new/` holds the drafts, the HIP output (execution 226832) and `assemble_rules_new.py`, which records for each line whether it uses the HIP pick, the runner-up, the original or a small hand fix. Thursday cards now name their backdrop. Run the page test with `node page_test.js <index.html> <path to jsdom>`.

## Dec 12 update 2: Rules List rewrite on last week's winners
Garreth found the first Rules List hooks flat. `2026-12-14/rules_rewrite/` holds 23 rewrites (RL-W01 to RL-W23), each built on one moment the way last week's top Story Walls were: a named person, their exact words, a bystander who said nothing, and a proof that isn't the scale. Quotes were checked against posted Rules List, Story Wall, Thursday and Trend copy. HIP execution 226852; `assemble.py` records the pick for each line. Waiting on his approval before anything is loaded or rendered.

## Dec 12 update 3: 12 Rules List fixes
Garreth flagged hooks that aren't clearly about her weight (the pool one). All 23 were checked against three tests: a reader sees at once it's about her weight, the list follows from the moment, and it fits the lane brief (what happens with people after a woman over 40 loses weight, from the Rules List writer's system prompt). 12 failed and were rewritten (`fixes_drafts.json`, HIP execution 226857, `assemble_fixes.py`). The other 11 were approved by Garreth.

## Dec 12 update 4: list-title headlines
Garreth found story headlines bridged into the list ("What I learned:", "Rules since:") forced. All 23 Rules List pieces now have headlines that read as the title of the list, like the lane's posted decks, with the person and quote moved inside the rules. `2026-12-14/rules_list_titles/` (HIP execution 226867). All 23 wait on his approval.
