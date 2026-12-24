// Put HIP output back on each draft and shape the remix_queue rows. Nothing here posts anything.
const s = $('Settings').first().json;
const drafts = $('Parse Draft').all().map(i => i.json);
const hip = {};
try { for (const h of $('HIP Humanizer').all()) { const j = h.json; if (j && j.id) (hip[j.id] ||= {})[j.part] = j; } } catch (e) {}
const bad = t => /[&–—]/.test(t || '');
// HIP capitalizes; these two lanes are written in lowercase.
const LOWER = new Set(['divorce_recovery', 'thursday_story_video']);
const rows = drafts.map(d => {
  const hz = {};
  const final = d.draft ? { ...d.draft } : null;
  if (final) for (const [k, h] of Object.entries(hip[d.remix_id] || {})) {
    let use = h.humanize?.changed && h.text_humanized && !bad(h.text_humanized) ? h.text_humanized : h.text;
    if (LOWER.has(d.target_lane)) use = use.toLowerCase();
    hz[k] = { used: use, original: h.text, humanized: h.text_humanized ?? null, runner_up: h.text_runner_up ?? null, note: h.humanize?.note ?? (h.error ? 'HIP failed, kept original' : null) };
    final[k] = use;
  }
  const p = d.pick;
  return {
    week_end: s.week_end, remix_id: d.remix_id, remix_type: p.remix_type,
    source_carousel_id: p.carousel_id, source_content_type: p.content_type, target_content_type: d.target_lane,
    pick_reason: p.reason,
    source_metrics: { account: p.account, views: p.views, fb_views: p.fb_views, skip_rate: p.skip_rate, avg_watch_s: p.avg_watch_s, hook_idx: p.hook_idx, watch_idx: p.watch_idx, reach_x: p.reach_x, judge_score: p.judge_score, model: d.model, flags: d.flags, error: d.error },
    draft: final || { error: d.error || 'no draft' },
    draft_humanized: hz,
    status: 'pending_review'
  };
});
return [{ json: { rows, count: rows.length, drafted: rows.filter(r => !r.draft.error).length } }];
