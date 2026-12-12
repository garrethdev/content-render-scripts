import { workflow, node, trigger, splitInBatches, nextBatch, expr } from '@n8n/workflow-sdk';

const fromParent = trigger({ type: 'n8n-nodes-base.executeWorkflowTrigger', version: 1.1, config: { name: 'Called By Analysis Engine', parameters: { inputSource: 'passthrough' } } });
const manual = trigger({ type: 'n8n-nodes-base.manualTrigger', version: 1, config: { name: 'Run By Hand' } });

const settings = node({ type: 'n8n-nodes-base.set', version: 3.4, config: { name: 'Settings', executeOnce: true, parameters: { mode: 'manual', includeOtherFields: false, assignments: { assignments: [
  { id: 's1', name: 'model', value: 'gemini-2.5-flash', type: 'string' },
  { id: 's2', name: 'days_back', value: 8, type: 'number' },
  { id: 's3', name: 'max_posts', value: 30, type: 'number' }
] } } } });

const sb = { authentication: 'predefinedCredentialType', nodeCredentialType: 'supabaseApi' };
const sbCred = { supabaseApi: { id: 'EopK9rDuglrCdkiF', name: 'Supabase Peptide Miracles Production' } };

const unjudged = node({ type: 'n8n-nodes-base.httpRequest', version: 4.2, config: { name: 'Unjudged Posts', executeOnce: true, credentials: sbCred, parameters: { ...sb, method: 'GET', url: 'https://qlcmgxgwpzmiebzxflai.supabase.co/rest/v1/post_performance',
  sendQuery: true, queryParameters: { parameters: [
    { name: 'select', value: 'account,post_id,carousel_id,format,views,skip_rate,avg_watch_ms,caption_snippet' },
    { name: 'or', value: '(judged.is.null,judged.is.false)' },
    { name: 'posted_at', value: expr("gte.{{ $now.minus({days: $('Settings').first().json.days_back}).toISO() }}") },
    { name: 'carousel_id', value: 'not.is.null' },
    { name: 'order', value: 'views.desc' },
    { name: 'limit', value: expr("{{ $('Settings').first().json.max_posts }}") }
  ] }, options: {} } } });

const ourMedia = node({ type: 'n8n-nodes-base.httpRequest', version: 4.2, config: { name: 'Our Media', executeOnce: true, credentials: sbCred, parameters: { ...sb, method: 'GET', url: 'https://qlcmgxgwpzmiebzxflai.supabase.co/rest/v1/unified_posts',
  sendQuery: true, queryParameters: { parameters: [
    { name: 'select', value: 'content_id,media_url,media_urls' },
    { name: 'content_id', value: expr("in.({{ $('Unjudged Posts').all().map(i => '\"' + i.json.carousel_id + '\"').join(',') }})") }
  ] }, options: {} } } });

const joinMedia = node({ type: 'n8n-nodes-base.code', version: 2, config: { name: 'Join Media', parameters: { mode: 'runOnceForAllItems', language: 'javaScript', jsCode: "// Attach our own rendered media to each post (Instagram stopped giving media_url for reels in early Nov).\nconst media = {};\nfor (const m of $('Our Media').all()) media[m.json.content_id] = m.json;\nconst out = [];\nfor (const it of $('Unjudged Posts').all()) {\n  const p = it.json;\n  if (!p.post_id) continue;\n  const m = media[p.carousel_id] || {};\n  out.push({ json: { ...p, media_url: m.media_url || null, media_urls: m.media_urls || null } });\n}\nreturn out;\n" } } });

const loop = splitInBatches({ version: 3, config: { name: 'One Post At A Time', parameters: { batchSize: 1, options: {} } } });

const build = node({ type: 'n8n-nodes-base.code', version: 2, config: { name: 'Build Judge Request', parameters: { mode: 'runOnceForEachItem', language: 'javaScript', jsCode: "// Build Gemini request for one post. Downloads our own rendered media (public storage).\nconst SB = 'https://qlcmgxgwpzmiebzxflai.supabase.co/storage/v1/object/public/';\nconst p = $input.item.json;\nconst MAX = 18 * 1024 * 1024;\nconst parts = [];\nlet bytes = 0;\nasync function grab(url, mime) {\n  if (!url || !url.startsWith(SB)) throw new Error('media not in our storage: ' + url);\n  const buf = await this.helpers.httpRequest({ url, method: 'GET', encoding: 'arraybuffer', json: false, returnFullResponse: false });\n  const b = Buffer.from(buf);\n  bytes += b.length;\n  if (bytes > MAX) throw new Error('media too large for inline judge (' + bytes + ' bytes)');\n  parts.push({ inline_data: { mime_type: mime, data: b.toString('base64') } });\n}\nconst prompt = `You judge one short-form post for Peptide Miracles, a weight-loss and peptide brand for women over 40 (Character 6 persona, 43). Watch the media and return ONLY JSON with this shape:\n{\"hook\":{\"assessment\":\"...\",\"timing_note\":\"...\"},\"scores\":{\"hook_strength\":0-100,\"retention\":0-100,\"emotional_charge\":0-100,\"share_propensity\":0-100,\"virality\":0-100,\"cognitive_load\":0-100},\"weak_segments\":[{\"description\":\"...\"}],\"recommendations\":[\"...\"],\"verdict_summary\":\"...\",\"overall\":0-100}\nScore what is on screen: does the first 2 seconds stop a scroll, does the story hold to the end, is it believable and everyday, is it clearly about her weight. cognitive_load: higher means harder to read. Caption for context: ${JSON.stringify(p.caption_snippet || '')}`;\nlet error = null;\ntry {\n  if (p.media_url) await grab.call(this, p.media_url, 'video/mp4');\n  else if (Array.isArray(p.media_urls) && p.media_urls.length) {\n    for (const u of p.media_urls.slice(0, 7)) await grab.call(this, u, 'image/jpeg');\n  } else throw new Error('no media found for ' + p.carousel_id);\n} catch (e) { error = String(e.message || e); }\nconst request = { contents: [{ role: 'user', parts: [...parts, { text: prompt }] }], generationConfig: { responseMimeType: 'application/json', temperature: 0.2 } };\nreturn { json: { post: p, error, request: error ? null : request } };\n" } } });

const gemini = node({ type: 'n8n-nodes-base.httpRequest', version: 4.2, config: { name: 'Gemini Judge', onError: 'continueRegularOutput', retryOnFail: true, maxTries: 2, waitBetweenTries: 3000,
  credentials: { httpHeaderAuth: { id: 'NOB90BUvvKMAjmej', name: 'Gemini API Key' } },
  parameters: { authentication: 'genericCredentialType', genericAuthType: 'httpHeaderAuth', method: 'POST',
    url: expr("https://generativelanguage.googleapis.com/v1beta/models/{{ $('Settings').first().json.model }}:generateContent"),
    sendBody: true, specifyBody: 'json', jsonBody: expr("{{ JSON.stringify($json.request || {contents:[{role:'user',parts:[{text:'skip'}]}]}) }}"),
    options: { timeout: 120000 } } } });

const parse = node({ type: 'n8n-nodes-base.code', version: 2, config: { name: 'Parse Verdict', parameters: { mode: 'runOnceForEachItem', language: 'javaScript', jsCode: "// Turn the Gemini answer into the judge_breakdown shape the Analysis Engine wrote before.\nconst built = $('Build Judge Request').item.json;\nconst p = built.post;\nconst r = $input.item.json;\nconst model = $('Settings').first().json.model;\nlet breakdown, score = null, ok = false;\ntry {\n  if (built.error) throw new Error(built.error);\n  if (r.error) throw new Error(typeof r.error === 'string' ? r.error : JSON.stringify(r.error).slice(0, 300));\n  const txt = r.candidates?.[0]?.content?.parts?.map(x => x.text || '').join('') || '';\n  const v = JSON.parse(txt.replace(/^```json\\s*|```\\s*$/g, ''));\n  const s = v.scores || {};\n  score = Number.isFinite(v.overall) ? Math.round(v.overall) : Math.round(((s.hook_strength||0)+(s.retention||0)+(s.emotional_charge||0)+(s.share_propensity||0))/4);\n  breakdown = { ok: true, post_id: p.post_id, media_type: p.media_url ? 'video' : 'slides', hook: v.hook, scores: s, weak_segments: v.weak_segments || [], recommendations: v.recommendations || [], verdict_summary: v.verdict_summary, metadata: { judge: 'gemini', model, path: 'n8n_fallback' } };\n  ok = true;\n} catch (e) {\n  breakdown = { ok: false, error: String(e.message || e).slice(0, 500), metadata: { judge: 'gemini', model, path: 'n8n_fallback' } };\n}\nconst body = ok ? { judged: true, judge_score: score, judge_breakdown: breakdown } : { judge_breakdown: breakdown };\nreturn { json: { account: p.account, post_id: p.post_id, carousel_id: p.carousel_id, ok, judge_score: score, body } };\n" } } });

const save = node({ type: 'n8n-nodes-base.httpRequest', version: 4.2, config: { name: 'Save Verdict', onError: 'continueRegularOutput', credentials: sbCred, parameters: { ...sb, method: 'PATCH',
  url: expr("https://qlcmgxgwpzmiebzxflai.supabase.co/rest/v1/post_performance?account=eq.{{ encodeURIComponent($json.account) }}&post_id=eq.{{ $json.post_id }}"),
  sendHeaders: true, headerParameters: { parameters: [ { name: 'Prefer', value: 'return=minimal' } ] },
  sendBody: true, specifyBody: 'json', jsonBody: expr("{{ JSON.stringify($json.body) }}"), options: {} } } });

const summary = node({ type: 'n8n-nodes-base.code', version: 2, config: { name: 'Summary', parameters: { mode: 'runOnceForAllItems', language: 'javaScript', jsCode: "const r=[];for(let i=0;i<500;i++){let a;try{a=$('Parse Verdict').all(0,i);}catch(e){break;}if(!a||!a.length)break;r.push(...a.map(x=>x.json));}return [{json:{tried:r.length,judged:r.filter(x=>x.ok).length,failed:r.filter(x=>!x.ok).map(x=>({post_id:x.post_id,carousel_id:x.carousel_id,error:(x.body.judge_breakdown||{}).error}))}}];" } } });

export default workflow('da-fallback-judge', '[Deep Analytics] Fallback Judge (n8n Gemini)')
  .add(fromParent).to(settings)
  .add(manual).to(settings)
  .add(settings).to(unjudged).to(ourMedia).to(joinMedia)
  .to(loop.onDone(summary).onEachBatch(build.to(gemini).to(parse).to(save).to(nextBatch(loop))));
