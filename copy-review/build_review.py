#!/usr/bin/env python3
"""Build the copy review page for next week's Peptide Miracles content.

Usage: python3 build_review.py pieces.json insights.json out.html
pieces.json: list of {id, lane, hook, text, original, on_screen, comment, caption, note, video}
Decisions (approve / reject / note) are stored in the artifact's db, collection "reviews", one doc per piece id.
"""
import json, sys

pieces = json.load(open(sys.argv[1]))
insights = json.load(open(sys.argv[2]))
out = sys.argv[3]

def js(o):
    return json.dumps(o, ensure_ascii=False).replace("<", "\\u003c")

html = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Next week's copy review</title>
<meta name="claude:search" content="A review board for next week's short video copy, grouped by content type. Each piece shows its humanized text with Approve, Reject and a note box that save as you go. Counts per content type and last week's results sit at the top. Similar to a content approval queue or editorial review board.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@700;800&family=Red+Hat+Text:wght@400;500;700&display=swap" rel="stylesheet">
<style>
:root{color-scheme:dark;--bg:#0b1433;--card:#121d45;--line:#263468;--ink:#eef1fb;--mute:#a9b2d6;--blue:#3b4fd8;--teal:#4fc1c6;--yel:#f7e463;--red:#e8452c;--ok:#4fc1c6}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Red Hat Text",system-ui,sans-serif;overflow-x:clip}
main{max-width:1240px;margin:0 auto;padding:20px 16px 80px}
h1{font:800 clamp(30px,5vw,48px)/1.05 "Red Hat Display",sans-serif;margin:8px 0 6px}
h2{font:700 22px/1.2 "Red Hat Display",sans-serif;margin:28px 0 10px}
.sub{color:var(--mute);margin:0 0 18px;max-width:70ch}
.lanes{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:10px}
.lane{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px;cursor:pointer;text-align:left;color:var(--ink);font:inherit}
.lane[aria-pressed=true]{outline:2px solid var(--teal)}
.lane b{display:block;font:700 17px "Red Hat Display",sans-serif}
.lane .n{font:800 34px/1.1 "Red Hat Display",sans-serif}
.bar{height:8px;background:#1d2a5c;border-radius:4px;display:flex;overflow:hidden;margin-top:8px}
.bar i{display:block;height:100%}
.legend{color:var(--mute);font-size:13px;margin-top:6px}
.dot{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px;vertical-align:middle}
details.ins{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin-top:14px}
details.ins summary{cursor:pointer;font-weight:700}
.ins ul{margin:8px 0;padding-left:20px}.ins li{margin:4px 0}
.tools{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:22px 0 4px;position:sticky;top:0;background:var(--bg);padding:10px 0;z-index:2}
.tools button,.tools input{font:inherit;font-size:15px;min-height:44px;border-radius:10px;border:1px solid var(--line);background:var(--card);color:var(--ink);padding:0 14px}
.tools button[aria-pressed=true]{background:var(--blue);border-color:var(--blue)}
.tools input{flex:1 1 220px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,360px),1fr));gap:12px}
.card{background:var(--card);border:1px solid var(--line);border-left:5px solid var(--c);border-radius:12px;padding:14px;display:flex;flex-direction:column;gap:10px}
.card.approved{border-color:var(--ok);border-left-color:var(--ok)}
.card.rejected{opacity:.6;border-left-color:var(--red)}
.top{display:flex;justify-content:space-between;gap:8px;font-size:13px;color:var(--mute)}
.tag{font-weight:700;color:var(--c)}
.hook{font-weight:700;font-size:17px;line-height:1.35}
.txt{white-space:pre-wrap}
.lbl{font-size:13px;color:var(--mute);margin-bottom:2px}
.box{background:#0e1838;border-radius:8px;padding:10px}
.cap{color:var(--mute);font-size:15px}
.orig{font-size:14px;color:var(--mute)}
.orig summary{cursor:pointer}
.acts{display:flex;gap:8px;flex-wrap:wrap}
.acts button{font:inherit;font-weight:700;min-height:44px;flex:1 1 100px;border-radius:10px;border:1px solid var(--line);background:#0e1838;color:var(--ink);cursor:pointer}
.acts button.a[aria-pressed=true]{background:var(--ok);color:#0b1433;border-color:var(--ok)}
.acts button.r[aria-pressed=true]{background:var(--red);border-color:var(--red)}
textarea{font:inherit;font-size:16px;width:100%;min-height:60px;border-radius:8px;border:1px solid var(--line);background:#0e1838;color:var(--ink);padding:8px;resize:vertical}
.saved{font-size:12px;color:var(--teal);min-height:16px}
.warn{background:#3a1d1a;color:#ffd7cf;border-radius:10px;padding:10px 14px;margin-top:14px;display:none}
a{color:var(--teal)}
:focus-visible{outline:3px solid var(--yel);outline-offset:2px}
</style></head><body><main>
<h1>Next week's copy, ready for your review</h1>
<p class="sub">You approved Thursday Story, Trend Format and 11 of the Rules List pieces. The 12 Rules List pieces still to review were rewritten after your note on the pool hook. Everything went through the HIP humanizer. Approve, reject or leave a note; it saves as you go. Story Wall is not here because it is already loaded: 49 of the 50 new ones are rendered and passed the safety and quality checks.</p>
<div id="warn" class="warn"></div>
<div class="lanes" id="lanes"></div>
<details class="ins"><summary>What last week showed (Dec 5 to 11)</summary><div id="ins"></div></details>
<div class="tools" role="toolbar">
<button data-s="all" aria-pressed="true">All</button><button data-s="pending" aria-pressed="false">To review</button><button data-s="approved" aria-pressed="false">Approved</button><button data-s="rejected" aria-pressed="false">Rejected</button>
<input id="q" type="search" placeholder="Search copy" aria-label="Search copy">
</div>
<div class="grid" id="grid"></div>
</main>
<script>
{
const P = __PIECES__;
const INS = __INSIGHTS__;
const LANES = {thursday_story:{n:"Thursday Story",c:"#f7e463"},trend_format_video:{n:"Trend Format Video",c:"#4fc1c6"},rules_list_video:{n:"Rules List Video",c:"#e8452c"}};
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const st = {};  // id -> {status, note, v}
let lane = null, filt = "all", q = "", db = null, pending = false;

function laneCards(){
  const el = document.getElementById("lanes");
  el.innerHTML = Object.entries(LANES).map(([k,l]) => {
    const ps = P.filter(p => p.lane === k), n = ps.length;
    const a = ps.filter(p => st[p.id]?.status === "approved").length, r = ps.filter(p => st[p.id]?.status === "rejected").length;
    return `<button class="lane" data-l="${k}" aria-pressed="${lane===k}" style="--c:${l.c}"><b><span class="dot" style="background:${l.c}"></span>${l.n}</b><span class="n">${n}</span> pieces · need ${INS.need[k]}
      <span class="bar"><i style="width:${n?100*a/n:0}%;background:var(--ok)"></i><i style="width:${n?100*r/n:0}%;background:var(--red)"></i></span>
      <span class="legend">${a} approved · ${r} rejected · ${n-a-r} to review</span></button>`;
  }).join("");
}
function render(){
  const ql = q.toLowerCase();
  const list = P.filter(p => (!lane || p.lane === lane)
    && (filt === "all" || (filt === "pending" ? !st[p.id]?.status : st[p.id]?.status === filt))
    && (!ql || [p.hook,p.text,p.caption,p.on_screen,p.comment].join(" ").toLowerCase().includes(ql)));
  document.getElementById("grid").innerHTML = list.map(p => {
    const l = LANES[p.lane], s = st[p.id] || {};
    let body = "";
    if (p.on_screen) body += `<div><div class="lbl">On screen</div><div class="box txt">${esc(p.on_screen)}</div></div><div><div class="lbl">Pinned comment</div><div class="box txt">${esc(p.comment)}</div></div>`;
    else if (p.slides) body += `<div class="box">${p.slides.map((t,i)=>`<div class="txt">${i<3?(i+1)+". ":""}${esc(t)}</div>`).join("")}</div>`;
    else body += `<div class="txt">${esc(p.text)}</div>`;
    return `<article class="card ${s.status||""}" style="--c:${l.c}" data-id="${esc(p.id)}">
      <div class="top"><span class="tag">${l.n}</span><span>${esc(p.id)}${p.meta?" · "+esc(p.meta):""}</span></div>
      ${p.hook?`<div class="hook">${esc(p.hook)}</div>`:""}
      ${body}
      ${p.caption?`<div class="cap"><span class="lbl">Caption </span>${esc(p.caption)}</div>`:""}
      ${p.original?`<details class="orig"><summary>Before HIP</summary><div class="txt">${esc(p.original)}</div></details>`:""}
      ${p.flag?`<div class="orig">${esc(p.flag)}</div>`:""}
      ${p.video?`<a href="${esc(p.video)}">Rendered video</a>`:""}
      <div class="acts"><button class="a" aria-pressed="${s.status==="approved"}">Approve</button><button class="r" aria-pressed="${s.status==="rejected"}">Reject</button></div>
      <textarea aria-label="Note on ${esc(p.id)}" placeholder="Note">${esc(s.note||"")}</textarea><div class="saved"></div>
    </article>`;
  }).join("") || `<p class="sub">Nothing here.</p>`;
}
document.getElementById("ins").innerHTML = INS.html;
const queue = {};
async function save(id, patch, card){
  const cur = st[id] || {}; st[id] = {...cur, ...patch};
  const msg = card?.querySelector(".saved");
  if (!db){ if(msg) msg.textContent = "Not saved: sign in to claude.ai to keep decisions"; return; }
  queue[id] = (queue[id] || Promise.resolve()).then(async () => {
    try { await db.doc("reviews/" + id).set({status: st[id].status || null, note: st[id].note || "", lane: (P.find(p=>p.id===id)||{}).lane || "", at: new Date().toISOString()}); if(msg) msg.textContent = "Saved"; }
    catch(e){ if(msg) msg.textContent = "Could not save, try again"; }
  });
}
document.getElementById("grid").addEventListener("click", e => {
  const b = e.target.closest(".acts button"); if (!b) return;
  const card = b.closest(".card"), id = card.dataset.id, want = b.classList.contains("a") ? "approved" : "rejected";
  const next = st[id]?.status === want ? null : want;
  save(id, {status: next}, card);
  card.className = "card " + (next || "");
  card.querySelector(".a").setAttribute("aria-pressed", next === "approved");
  card.querySelector(".r").setAttribute("aria-pressed", next === "rejected");
  laneCards();
});
document.getElementById("grid").addEventListener("change", e => {
  if (e.target.tagName !== "TEXTAREA") return;
  const card = e.target.closest(".card"); save(card.dataset.id, {note: e.target.value}, card);
});
document.getElementById("lanes").addEventListener("click", e => {
  const b = e.target.closest(".lane"); if (!b) return; lane = lane === b.dataset.l ? null : b.dataset.l; laneCards(); render();
});
document.querySelector(".tools").addEventListener("click", e => {
  const b = e.target.closest("button[data-s]"); if (!b) return; filt = b.dataset.s;
  document.querySelectorAll(".tools button").forEach(x => x.setAttribute("aria-pressed", x === b)); render();
});
document.getElementById("grid").addEventListener("focusout", e => { if (pending && e.target.tagName === "TEXTAREA") { pending = false; setTimeout(render, 0); } });
document.getElementById("q").addEventListener("input", e => { q = e.target.value; render(); });
laneCards(); render();
const timer = setTimeout(() => { const w = document.getElementById("warn"); w.style.display = "block"; w.textContent = "Saved decisions have not loaded yet. Anything you click now is kept on this screen only until they do."; }, 10000);
(async () => {
  try {
    db = await window.claude?.use?.("db");
    if (!db) { clearTimeout(timer); const w = document.getElementById("warn"); w.style.display="block"; w.textContent = "Saving is off in this view. Open the page on claude.ai while signed in to keep your decisions."; return; }
    db.collection("reviews").onSnapshot(snap => {
      clearTimeout(timer); document.getElementById("warn").style.display = "none";
      for (const d of snap.docs){ const v = d.data(); if (document.activeElement?.closest?.(".card")?.dataset.id === d.id) continue; st[d.id] = {status: v.status || null, note: v.note || ""}; }
      laneCards();
      if (document.activeElement?.tagName === "TEXTAREA") pending = true; else render();
    }, () => { clearTimeout(timer); const w = document.getElementById("warn"); w.style.display="block"; w.textContent = "Could not load saved decisions."; });
  } catch(e) {}
})();
}
</script></body></html>"""

html = html.replace("__PIECES__", js(pieces)).replace("__INSIGHTS__", js(insights))
open(out, "w").write(html)
print("wrote", out, len(html))
