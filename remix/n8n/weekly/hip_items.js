// One HIP item per text field. Hooks, slide 1, end cards and names stay as written.
const SKIP = new Set(['hook_text', 'slide_1', 'end_card', 'sender_name', 'his_text', 'story_bank_id', 'story_text', 'story_id', 'age_line', 'habits_text']);
const out = [];
for (const it of $input.all()) {
  const x = it.json;
  if (!x.draft || x.pick.remix_type === 'account_retry') continue; // a retry posts the same copy, so HIP is skipped
  for (const [k, v] of Object.entries(x.draft)) {
    if (SKIP.has(k) || typeof v !== 'string' || !v.trim()) continue;
    out.push({ json: { id: x.remix_id, lane: x.target_lane, part: k, text: v } });
  }
}
return out.length ? out : [{ json: { id: 'none', lane: 'none', part: 'none', text: '' } }];
