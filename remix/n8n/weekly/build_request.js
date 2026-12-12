// Turn each weekly pick into a drafting request. Rules come from Garreth's copy rules and the remix spec.
const s = $('Settings').first().json;
const rows = $input.all().map(i => i.json).filter(r => r && r.pick);
if (!rows.length) throw new Error('remix_sources returned no picks for week ending ' + s.week_end);
const LANES = {
  story_wall_video: { fields: ['hook_text', 'story_body', 'caption'], style: 'Normal sentence case. hook_text is one short first sentence that stops a scroll. story_body is 50 to 80 words that follow the hook, first person, plain and concrete.' },
  divorce_recovery: { fields: ['hook_text', 'slide_1', 'slide_2', 'slide_3', 'slide_4', 'slide_5', 'slide_6', 'slide_7', 'sender_name', 'his_text', 'caption'], style: 'Lowercase, texting voice, one emoji at most per slide. slide_1 equals hook_text and stays under 12 words so it never gets cut off. slide_6 mentions walking and that she is on a peptide now, said casually. sender_name is the ex\'s first name, his_text is a short text from him.' },
  thursday_story_video: { fields: ['on_screen_text', 'end_card', 'pinned_comment', 'caption'], style: 'Lowercase. on_screen_text starts with "i\'m telling my best friend" and is 50 to 70 words that stop at a cliffhanger. end_card is exactly "(rest of story below)" or "(end of story pinned)". pinned_comment is 50 to 80 words that finish the story.' },
  age_statement_video: { fields: ['caption'], style: 'Keep the video as it is. Only the caption.' }
};
const RETELL = { story_wall_video: 'thursday_story_video', thursday_story_video: 'story_wall_video', age_statement_video: 'story_wall_video' };
const RULES = [
  'Write for women over 40 who lost weight after a hard relationship. Peptide Miracles brand. Everyday, believable, specific details.',
  'Never use an ampersand or any dash between words or clauses (no em dash, no en dash). Use commas or periods.',
  'Stories end naturally on a concrete moment. No closing lesson line, no closing question, and no caption that ends in a question.',
  'Do not copy the source word for word unless told to. Keep any number or fact you take from a source exactly as written.',
  'Return ONLY a JSON object with the requested fields as strings.'
];
let retellFlip = 0;
return rows.map((r, idx) => {
  const p = r.pick, src = r.source_copy || {}, fresh = r.fresh_story || null;
  const srcLane = p.content_type;
  let target = srcLane, task;
  if (p.remix_type === 'account_retry') {
    task = 'This post did well on Facebook or held viewers but got no reach on its Instagram account, so the SAME post goes to a newer account. Keep every field exactly as the source, except rewrite the caption if it ends in a question or breaks a rule. Otherwise keep the caption too.';
  } else if (p.remix_type === 'improve') {
    task = 'This post got big views but watch time trails the lane. Keep the same story and facts, but tighten it: cut slow or dense lines in the first seconds, make the hook sharper, and land the ending on one concrete moment.';
  } else if (p.remix_type === 'hook') {
    task = 'People stopped scrolling on this hook. Write a NEW post in the same lane that reuses the SHAPE of the source hook (its sentence pattern and kind of opening), but tells the fresh story below, not the source story. Take facts only from the fresh story.';
  } else {
    target = srcLane === 'divorce_recovery' ? (retellFlip++ % 2 ? 'story_wall_video' : 'thursday_story_video') : (RETELL[srcLane] || 'story_wall_video');
    task = 'People watched this story to the end. Retell the SAME story in a different format (' + target + '), with a fresh angle and new wording. Keep its facts.';
  }
  const lane = LANES[target] || LANES.story_wall_video;
  const prompt = [
    'You write short-form copy for Peptide Miracles.',
    'Rules:', ...RULES.map(x => '- ' + x),
    'Task: ' + task,
    'Target format: ' + target + '. Fields: ' + lane.fields.join(', ') + '. ' + lane.style,
    'Source post ' + p.carousel_id + ' (' + srcLane + '): ' + JSON.stringify(src),
    fresh ? 'Fresh story (story bank ' + fresh.id + '): ' + JSON.stringify({ title: fresh.title, text: fresh.text, best_line: fresh.best_line }) : ''
  ].filter(Boolean).join('\n');
  const remix_id = 'RMX-' + s.week_end + '-' + String(p.pick_rank).padStart(2, '0');
  // OpenRouter tries the models in order, so the backup model takes over if the first one fails.
  const body = { models: [s.draft_model, s.backup_model], temperature: 0.7, response_format: { type: 'json_object' }, messages: [{ role: 'user', content: prompt }] };
  return { json: { remix_id, pick: p, source_copy: src, fresh_story: fresh, target_lane: target, fields: lane.fields, body } };
});
