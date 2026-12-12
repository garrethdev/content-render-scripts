// Read the model's JSON, check Garreth's copy rules, and fix the two mechanical ones (ampersands and dashes).
const req = $('Build Draft Request').item.json;
const r = $input.item.json;
let draft = null, error = null, model = r.model || null;
try {
  if (r.error) throw new Error(typeof r.error === 'string' ? r.error : JSON.stringify(r.error).slice(0, 300));
  const txt = r.choices?.[0]?.message?.content || '';
  const obj = JSON.parse(String(txt).replace(/^```json\s*|```\s*$/g, ''));
  draft = {};
  for (const f of req.fields) if (obj[f] != null) draft[f] = String(obj[f]);
  if (!Object.keys(draft).length) throw new Error('model returned none of the fields');
} catch (e) { error = String(e.message || e).slice(0, 300); }
const flags = [];
if (draft) {
  if (req.pick.remix_type === 'account_retry') {
    // a retry keeps the source copy; only the caption may change
    for (const [k, v] of Object.entries(req.source_copy || {})) if (k !== 'caption' && k !== 'story_id' && draft[k] == null) draft[k] = v;
  }
  for (const k of Object.keys(draft)) {
    let v = draft[k];
    if (/&/.test(v)) { v = v.replace(/\s*&\s*/g, ' and '); flags.push(k + ': ampersand replaced'); }
    if (/[–—]/.test(v)) { v = v.replace(/\s*[–—]\s*/g, ', '); flags.push(k + ': dash replaced'); }
    draft[k] = v;
  }
  for (const k of ['story_body', 'pinned_comment', 'caption']) if (draft[k] && /\?\s*$/.test(draft[k].trim())) flags.push(k + ': ends on a question, needs a look');
  for (const f of req.fields) if (!String(draft[f] ?? '').trim()) flags.push(f + ': empty, needs filling');
  if (req.fresh_story) draft.story_bank_id = req.fresh_story.id;
}
return { json: { ...req, body: undefined, draft, error, flags, model } };
