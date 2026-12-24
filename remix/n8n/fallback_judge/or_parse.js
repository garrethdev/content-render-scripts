// Turn the judge answer into the judge_breakdown shape the Analysis Engine wrote before.
const built = $('Build Judge Request').item.json;
const p = built.post;
const r = $input.item.json;
const model = $('Settings').first().json.model;
let breakdown, score = null, ok = false;
try {
  if (built.error) throw new Error(built.error);
  if (r.error) throw new Error(typeof r.error === 'string' ? r.error : JSON.stringify(r.error).slice(0, 300));
  let txt = r.choices?.[0]?.message?.content || '';
  if (Array.isArray(txt)) txt = txt.map(x => x.text || '').join('');
  const m = String(txt).match(/\{[\s\S]*\}/);
  const v = JSON.parse(m ? m[0] : txt);
  const s = v.scores || {};
  score = Number.isFinite(Number(v.overall)) ? Math.round(Number(v.overall)) : Math.round(((s.hook_strength||0)+(s.retention||0)+(s.emotional_charge||0)+(s.share_propensity||0))/4);
  breakdown = { ok: true, post_id: p.post_id, media_type: p.media_url ? 'video' : 'slides', hook: v.hook, scores: s, weak_segments: v.weak_segments || [], recommendations: v.recommendations || [], verdict_summary: v.verdict_summary, metadata: { judge: 'openrouter', model, path: 'n8n_fallback' } };
  ok = true;
} catch (e) {
  breakdown = { ok: false, error: String(e.message || e).slice(0, 500), metadata: { judge: 'openrouter', model, path: 'n8n_fallback' } };
}
const body = ok ? { judged: true, judge_score: score, judge_breakdown: breakdown } : { judge_breakdown: breakdown };
return { json: { account: p.account, post_id: p.post_id, carousel_id: p.carousel_id, ok, judge_score: score, body } };
