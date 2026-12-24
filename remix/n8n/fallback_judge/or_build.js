// Build the judge request for one post. Media comes from our own public storage (Instagram stopped giving media_url for reels in early Nov).
const SB = 'https://qlcmgxgwpzmiebzxflai.supabase.co/storage/v1/object/public/';
const p = $input.item.json;
const model = $('Settings').first().json.model;
const prompt = `You judge one short-form post for Peptide Miracles, a weight-loss and peptide brand for women over 40 (Character 6 persona, 43). Watch the media and return ONLY JSON with this shape:
{"hook":{"assessment":"...","timing_note":"..."},"scores":{"hook_strength":0-100,"retention":0-100,"emotional_charge":0-100,"share_propensity":0-100,"virality":0-100,"cognitive_load":0-100},"weak_segments":[{"description":"..."}],"recommendations":["..."],"verdict_summary":"...","overall":0-100}
Score what is on screen: does the first 2 seconds stop a scroll, does the story hold to the end, is it believable and everyday, is it clearly about her weight. cognitive_load: higher means harder to read. Caption for context: ${JSON.stringify(p.caption_snippet || '')}`;
const content = [];
let error = null;
if (p.media_url && p.media_url.startsWith(SB)) content.push({ type: 'video_url', video_url: { url: p.media_url } });
else if (Array.isArray(p.media_urls) && p.media_urls.length) {
  for (const u of p.media_urls.slice(0, 7)) if (String(u).startsWith(SB)) content.push({ type: 'image_url', image_url: { url: u } });
}
if (!content.length) error = 'no media found in our storage for ' + p.carousel_id;
content.push({ type: 'text', text: prompt });
const request = { model, messages: [{ role: 'user', content }], response_format: { type: 'json_object' }, temperature: 0.2 };
return { json: { post: p, error, request: error ? null : request } };
