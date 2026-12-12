// Attach our own rendered media to each post (Instagram stopped giving media_url for reels in early Nov).
const media = {};
for (const m of $('Our Media').all()) media[m.json.content_id] = m.json;
const out = [];
for (const it of $('Unjudged Posts').all()) {
  const p = it.json;
  if (!p.post_id) continue;
  const m = media[p.carousel_id] || {};
  out.push({ json: { ...p, media_url: m.media_url || null, media_urls: m.media_urls || null } });
}
return out;
