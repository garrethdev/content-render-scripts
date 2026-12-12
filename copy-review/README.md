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
