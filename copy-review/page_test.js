// End to end check of the review page logic with a stand-in db.
const { JSDOM } = require(process.argv[3]);
const fs = require('fs');
const html = fs.readFileSync(process.argv[2], 'utf8');
const store = {}; let listener = null; const writes = [];
const fakeDb = {
  doc: (p) => ({ set: async (v) => { writes.push([p, v]); store[p.split('/')[1]] = v; setTimeout(() => listener && listener({ docs: Object.entries(store).map(([id, d]) => ({ id, data: () => d })) }), 5); } }),
  collection: () => ({ onSnapshot: (cb) => { listener = cb; setTimeout(() => cb({ docs: [{ id: 'TF-N02', data: () => ({ status: 'rejected', note: 'too long' }) }] }), 5); } })
};
const dom = new JSDOM(html, { runScripts: 'dangerously', pretendToBeVisual: true,
  beforeParse(w) { w.claude = { use: async () => fakeDb }; } });
const w = dom.window, d = w.document;
const ok = (c, m) => { if (!c) { console.log('FAIL', m); process.exitCode = 1; } else console.log('ok  ', m); };
setTimeout(async () => {
  const cards = d.querySelectorAll('.card');
  ok(cards.length === 56, 'all 56 pieces render (' + cards.length + ')');
  ok(d.querySelectorAll(".lane").length === 3, "3 content type tiles");
  const tf2 = d.querySelector('.card[data-id="TF-N02"]');
  ok(tf2 && tf2.classList.contains('rejected'), 'saved decision loads from db (TF-N02 rejected)');
  ok(tf2.querySelector('textarea').value === 'too long', 'saved note loads');
  // approve one
  d.querySelector('.card[data-id="TS-N01"] .a').click();
  await new Promise(r => setTimeout(r, 30));
  ok(writes.some(([p, v]) => p === 'reviews/TS-N01' && v.status === 'approved' && v.lane === 'thursday_story'), 'Approve writes to db with its content type');
  ok(d.querySelector('.card[data-id="TS-N01"]').classList.contains('approved'), 'card shows approved');
  // toggle off
  d.querySelector('.card[data-id="TS-N01"] .a').click();
  await new Promise(r => setTimeout(r, 30));
  ok(writes.at(-1)[1].status === null, 'second click clears the decision');
  // note
  const ta = d.querySelector('.card[data-id="RL-N01"] textarea');
  ta.value = 'swap rule 2'; ta.dispatchEvent(new w.Event('change', { bubbles: true }));
  await new Promise(r => setTimeout(r, 30));
  ok(writes.some(([p, v]) => p === 'reviews/RL-N01' && v.note === 'swap rule 2'), 'note saves');
  // rules list swap
  d.querySelector('.lane[data-l="rules_list_video"]').click();
  ok(d.querySelectorAll('.card').length === 23, 'Rules List filter shows 23');
  ok(!d.body.innerHTML.includes('RUL-2267'), 'old repeat decks are gone');
  ok(d.querySelector('.card[data-id="RL-N23"]') && d.querySelector('.card[data-id="RL-N23"]').textContent.includes('Swimsuit'), 'new Rules List card shows its hook');
  d.querySelector('.lane[data-l="rules_list_video"]').click();
  ok((d.querySelector('.card[data-id="TS-N05"]')||{}).textContent.includes('glasses backdrop'), 'Thursday card names its backdrop');
  // filters
  d.querySelector('.lane[data-l="trend_format_video"]').click();
  ok(d.querySelectorAll('.card').length === 23, 'Trend Format filter shows 23');
  d.querySelector('.lane[data-l="trend_format_video"]').click();
  d.querySelector('button[data-s="rejected"]').click();
  ok(d.querySelectorAll('.card').length === 1, 'Rejected filter shows 1');
  d.querySelector('button[data-s="all"]').click();
  const q = d.getElementById('q'); q.value = 'warden'; q.dispatchEvent(new w.Event('input'));
  ok(d.querySelectorAll('.card').length === 1, 'search finds the warden story');
  q.value = ''; q.dispatchEvent(new w.Event('input'));
  const ts = d.querySelector('.card[data-id="TS-N07"]').textContent;
  ok(ts.includes('Pinned comment') && ts.includes('(rest of story below)'), 'Thursday card shows on-screen part and pinned comment');
  ok(!/[—–]/.test(d.querySelector('#grid').textContent), 'no em or en dashes in the copy');
  ok(!/ & /.test(d.querySelector('#grid').textContent), 'no ampersands in the copy');
  console.log('lane tiles:', [...d.querySelectorAll('.lane .legend')].map(e => e.textContent).join(' | '));
}, 200);
