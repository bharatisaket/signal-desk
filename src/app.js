(function(){
"use strict";
const D=window.DESK, $=(s,r)=>(r||document).querySelector(s), $$=(s,r)=>Array.from((r||document).querySelectorAll(s));
const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const A=Object.fromEntries(D.accounts.map(a=>[a.id,a])), OFF=Object.fromEntries(D.seller.offers.map(o=>[o.id,o]));
const STL={act:'Act now',engage:'Engage',nurture:'Nurture',hold:'Hold'};
const MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
const fd=d=>{const [y,m,dd]=d.split('-');return `${+dd} ${MON[m-1]} ${y}`};
// storage (per-viewer convenience only)
const KEY='signal-desk-v1'; let S={hyg:{},out:{},am:'alex'};
try{const j=JSON.parse(localStorage.getItem(KEY)||'null'); if(j) S=Object.assign(S,j);}catch(e){}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S));}catch(e){}};
const stTag=a=>`<span class="st ${a.stage}">${STL[a.stage]}</span>`;
const dots=n=>`<span class="dots" aria-label="${n} of 5">${[1,2,3,4,5].map(i=>`<i class="${i<=n?'on':''}"></i>`).join('')}</span>`;
const amName=id=>(D.team.ams.find(x=>x.id===id)||{}).name||'';

/* ---------- views ---------- */
function show(v){ $$('.view').forEach(x=>x.hidden=x.id!=='v-'+v); $$('.tabs button').forEach(b=>b.setAttribute('aria-current',b.dataset.v===v?'page':'false')); window.scrollTo({top:0}); }
document.addEventListener('click',e=>{const b=e.target.closest('[data-v]'); if(b){show(b.dataset.v); if(b.dataset.step) step(b.dataset.step);}});

/* ---------- marketer ---------- */
const ranked=()=>D.accounts.slice().sort((a,b)=>(a.stage==='hold')-(b.stage==='hold')||b.prio-a.prio);
let filt='all', mode='table';
function renderRank(){
  const rows=ranked().filter(a=>filt==='all'||a.stage===filt);
  $('#rank-body').innerHTML=rows.map((a,i)=>`<tr class="r" data-open="${a.id}" tabindex="0"><td class="mono">${a.stage==='hold'?'–':i+1}</td>
   <td><span class="an">${esc(a.name)}</span><span class="sub">${esc(a.sector)}</span></td><td>${stTag(a)}</td>
   <td><span class="prio">${a.stage==='hold'?'—':a.prio}</span></td>
   <td><div class="mix" title="fit ${a.fit} · timing ${a.timing} · reach ${a.reach}"><i class="f" style="width:${a.fit*D.policy.weights.fit*1.2}px"></i><i class="t" style="width:${a.timing*D.policy.weights.timing*1.2}px"></i><i class="r" style="width:${a.reach*D.policy.weights.reach*1.2}px"></i></div></td>
   <td class="mono">${fd(a.latest)}</td><td><span class="why">${esc(a.why_now)}</span></td><td class="small">${esc(amName(a.am))}</td></tr>`).join('');
  $$('#rank-chips button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.f===filt));
}
function renderMap(){
  const W=900,H=520,P=56, x=v=>P+(v-30)/(100-30)*(W-2*P), y=v=>H-P-(v-30)/(100-30)*(H-2*P);
  let s=`<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Accounts by fit and timing">`;
  s+=`<rect x="${x(70)}" y="${y(100)}" width="${x(100)-x(70)}" height="${y(70)-y(100)}" fill="var(--accent-soft)" rx="8"/>`;
  s+=`<line x1="${P}" y1="${H-P}" x2="${W-P}" y2="${H-P}" stroke="var(--line)"/><line x1="${P}" y1="${P}" x2="${P}" y2="${H-P}" stroke="var(--line)"/>`;
  s+=`<text x="${W/2}" y="${H-16}" text-anchor="middle" fill="var(--muted)" font-size="13">Fit →</text><text x="18" y="${H/2}" fill="var(--muted)" font-size="13" transform="rotate(-90 18 ${H/2})" text-anchor="middle">Timing →</text>`;
  s+=`<text x="${x(99)}" y="${y(98)}" text-anchor="end" fill="var(--accent)" font-size="12" font-weight="600">Strong fit, right now</text>`;
  D.accounts.forEach(a=>{const cx=x(a.fit),cy=y(a.timing),c=a.stage==='hold'?'var(--amber)':a.stage==='act'?'var(--ink)':a.stage==='engage'?'var(--accent)':'var(--muted)';
    s+=`<g data-open="${a.id}" style="cursor:pointer"><circle cx="${cx}" cy="${cy}" r="${7+a.reach/14}" fill="${c}" opacity=".9"/><text x="${cx+12}" y="${cy+4}" font-size="12.5" fill="var(--ink)">${esc(a.name)}</text></g>`;});
  $('#map').innerHTML=s+'</svg>';
}
function renderHyg(){
  const n=D.hygiene.filter(h=>!S.hyg[h.row]).length;
  $('#hyg').innerHTML=D.hygiene.map(h=>{const ok=!!S.hyg[h.row];return `<li class="${ok?'ok':''}"><div><span class="act ${h.action}">${h.action==='merge'?'Merge':'Remove'}</span><b>${esc(h.row)}</b>${h.into?` → ${esc(A[h.into].name)}`:''}<p class="small muted">${esc(h.why)} ${h.src?`<a href="${h.src}" target="_blank" rel="noopener">Source</a>`:''}</p></div>
   <button class="btn sm ${ok?'ghost':'primary'}" data-hyg="${esc(h.row)}">${ok?'Undo':'Approve'}</button></li>`}).join('');
  $$('.n-hyg').forEach(e=>e.textContent=n); $('#need-hyg').classList.toggle('ok',n===0);
}
function renderProgs(){
  $('#progs').innerHTML=D.programmes.map(p=>{const f=p.covers.filter(id=>['act','engage'].includes(A[id].stage)).length;return `<div class="prog"><span class="lab">${esc(OFF[p.offer].name)}</span><h3>${esc(p.name)}</h3><p class="small">${esc(p.what)}</p>
   <div class="accs">${p.covers.map(id=>`<button class="tag link" data-open="${id}" style="font-weight:500;text-decoration:none">${esc(A[id].name)}</button>`).join('')}</div><p class="small muted">${p.covers.length} accounts, ${f} in focus.</p></div>`}).join('');
}
const OUT={meeting:'Meeting booked',replied:'Replied',noreply:'No reply yet',notnow:'Not now'};
function renderFT(){
  const rows=D.moves.map(m=>{const o=S.out[m.id];return `<tr><td>${esc(amName(m.am))}</td><td><button class="link" data-open="${m.acc}">${esc(A[m.acc].name)}</button></td><td class="small">${esc(m.title)}</td><td><span class="oc ${o||'open'}">${o?OUT[o]:'Not picked up'}</span></td></tr>`}).join('');
  $('#ft').innerHTML=`<table class="ft"><thead><tr><th>Account manager</th><th>Account</th><th>Move</th><th>Outcome</th></tr></thead><tbody>${rows}</tbody></table>`;
  const done=D.moves.filter(m=>S.out[m.id]).length, meet=D.moves.filter(m=>S.out[m.id]==='meeting').length;
  $('#ft-sum').textContent=`${done} of ${D.moves.length} moves acted on · ${meet} meeting${meet===1?'':'s'} booked`;
  $$('.n-wait').forEach(e=>e.textContent=D.moves.length-done);
}
function step(id){ $$('.stabs button').forEach(b=>b.setAttribute('aria-selected',b.dataset.s===id)); $$('[data-sp]').forEach(p=>p.hidden=p.dataset.sp!==id); }
document.addEventListener('click',e=>{
  const c=e.target.closest('#rank-chips button'); if(c){filt=c.dataset.f; renderRank();}
  const m=e.target.closest('[data-mode]'); if(m){mode=m.dataset.mode; $$('[data-mode]').forEach(b=>b.setAttribute('aria-pressed',b===m)); $('#tblwrap').hidden=mode!=='table'; $('#map').hidden=mode!=='map';}
  const s=e.target.closest('.stabs button'); if(s) step(s.dataset.s);
  const h=e.target.closest('[data-hyg]'); if(h){const r=h.dataset.hyg; S.hyg[r]=!S.hyg[r]; save(); renderHyg();}
  const g=e.target.closest('[data-go-step]'); if(g){show('mk'); step(g.dataset.goStep);}
  const o=e.target.closest('[data-open]'); if(o && !e.target.closest('a')){openDossier(o.dataset.open);}
});
document.addEventListener('keydown',e=>{if(e.key==='Enter'){const r=e.target.closest&&e.target.closest('tr[data-open]'); if(r) openDossier(r.dataset.open);} if(e.key==='Escape') $('#modal').hidden=true;});

/* ---------- account brief (shared by modal and AM panel) ---------- */
function briefHTML(a,withDraft){
  const mv=D.moves.find(m=>m.acc===a.id);
  let h=`<div class="bh"><h3>${esc(a.name)}</h3>${stTag(a)}${a.stage!=='hold'?`<span class="muted small">priority ${a.prio}</span>`:''}<span class="muted small">· ${esc(amName(a.am))}</span></div>
  <p class="small muted">${esc(a.sector)}</p>`;
  if(a.hold) h+=`<div class="card" style="border-color:var(--amber);background:var(--amber-soft)"><span class="lab" style="color:var(--amber)">Hold outreach</span><p class="small">${esc(a.hold_why)}</p></div>`;
  h+=`<div><span class="lab">Why now <span class="ai">✦ AI</span></span><p class="whyb">${esc(a.why_now)}</p></div>
  <div><span class="lab">Evidence · public, dated</span><ul class="sigs">${a.signals.map(s=>`<li><span class="sd">${fd(s.date)}</span> <span class="pill ${s.strength}">${esc(s.type)}</span><br>${esc(s.text)} <a href="${s.src}" target="_blank" rel="noopener">${esc(s.src_t)}</a></li>`).join('')}</ul></div>
  <div><span class="lab">Where ${esc(D.seller.name)} fits <span class="ai">✦ AI</span></span><ul class="offs">${a.offers.map(o=>`<li><div class="oh"><span>${esc(OFF[o.id].name)}</span>${dots(o.score)}</div><span class="muted">${esc(o.why)}</span></li>`).join('')}</ul></div>
  <div><span class="lab">Score</span><p class="small">Fit ${a.fit} · Timing ${a.timing} · Reach ${a.reach} → <b>${a.stage==='hold'?'held':a.prio}</b> <span class="muted">(${Math.round(D.policy.weights.fit*100)}/${Math.round(D.policy.weights.timing*100)}/${Math.round(D.policy.weights.reach*100)} weights, policy ${D.policy.version})</span></p></div>`;
  if(a.talk.length) h+=`<div><span class="lab">Questions to open with <span class="ai">✦ AI</span></span><ol class="tp">${a.talk.map(t=>`<li>${esc(t)}</li>`).join('')}</ol></div>`;
  h+=`<div><span class="lab">Way in</span><p class="small">${esc(a.way_in)}</p></div>`;
  if(withDraft && mv) h+=draftHTML(mv);
  return h;
}
function draftHTML(m){
  return `<div class="draft" id="draft-${m.id}"><span class="lab">Draft email <span class="ai">✦ AI</span> · checked, never sent automatically</span>
   <input aria-label="To" value="${esc(m.draft.to)}" data-dfield="to"><input aria-label="Subject" value="${esc(m.draft.subject)}" data-dfield="subject">
   <textarea aria-label="Body" data-dfield="body">${esc(m.draft.body)}</textarea>
   <ul class="checks" data-checks></ul><div class="row"><button class="btn sm primary" data-copy="${m.id}">Copy email</button><span class="note" data-copied></span></div></div>`;
}
function runChecks(box){
  const body=$('[data-dfield="body"]',box).value, subj=$('[data-dfield="subject"]',box).value;
  const words=body.split(/\s+/).filter(Boolean).length, ph=(body+subj).match(/\[[^\]]+\]/g)||[];
  const ck=[[!/[\w.+-]+@[\w-]+\.[\w.]+/.test(body)&&!/\+?\d[\d ]{8,}/.test(body),'No personal contact data'],
   [ph.length===0, ph.length?`Fill in ${ph.join(', ')}`:'Placeholders filled'],
   [words<=160,`Short enough to read (${words} words)`],[(body.match(/\?/g)||[]).length===1,'One clear ask'],
   [!/(guarantee|best in class|world[- ]leading|cheapest)/i.test(body),'No unsupported claims']];
  $('[data-checks]',box).innerHTML=ck.map(([ok,t])=>`<li class="${ok?'ok':'warn'}">${ok?'✓':'!'} ${esc(t)}</li>`).join('');
}
document.addEventListener('input',e=>{const b=e.target.closest('.draft'); if(b) runChecks(b);});
document.addEventListener('click',e=>{const c=e.target.closest('[data-copy]'); if(!c) return; const b=c.closest('.draft');
  const t=`To: ${$('[data-dfield="to"]',b).value}\nSubject: ${$('[data-dfield="subject"]',b).value}\n\n${$('[data-dfield="body"]',b).value}`;
  const done=()=>{$('[data-copied]',b).textContent='Copied. Paste it into your email; nothing was sent.';};
  try{navigator.clipboard.writeText(t).then(done,done);}catch(err){done();}});
function openDossier(id){ $('#modal-body').innerHTML=briefHTML(A[id],false); $('#modal').hidden=false; $('#modal .x').focus(); }
$('#modal').addEventListener('click',e=>{ if(e.target.id==='modal'||e.target.closest('.x')) $('#modal').hidden=true; });

/* ---------- account manager ---------- */
let selAcc=null;
function renderAM(){
  const am=S.am, mv=D.moves.filter(m=>m.am===am), others=D.accounts.filter(a=>a.am===am&&!mv.some(m=>m.acc===a.id));
  $('#am-sel').value=am;
  const card=(m)=>{const a=A[m.acc], s=a.signals[0], o=S.out[m.id];
    return `<li class="fc ${o?'doneit':''}" data-acc="${a.id}" id="fc-${m.id}"><div class="mvs"><span class="mvn">Move ${m.n}</span><b>${esc(m.title)}</b><span>${esc(m.why)}</span></div>
    <div class="fh"><b>${esc(a.name)}</b>${stTag(a)}<span class="mono">${fd(s.date)}</span></div>
    <p class="fsig">${esc(s.text)} <a href="${s.src}" target="_blank" rel="noopener">${esc(s.src_t)}</a></p>
    <div class="fbtn"><button class="btn sm ${o?'':'primary'}" data-done="${m.id}">${o?'✓ '+OUT[o]:'Done'}</button><button class="btn sm" data-draft="${a.id}">Draft email</button></div>
    <div class="pick" data-pick="${m.id}" hidden><span class="small muted">What happened?</span>${Object.entries(OUT).map(([k,v])=>`<button class="btn sm" data-out="${k}" data-m="${m.id}">${v}</button>`).join('')}</div></li>`};
  const other=a=>a.hold?`<li class="fc holdc" data-acc="${a.id}"><div class="fh"><b>${esc(a.name)}</b>${stTag(a)}<span class="mono">${fd(a.latest)}</span></div><p class="fsig">${esc(a.hold_why)}</p></li>`
   :`<li class="fc" data-acc="${a.id}"><div class="fh"><b>${esc(a.name)}</b>${stTag(a)}<span class="mono">${fd(a.latest)}</span></div><p class="fsig">${esc(a.why_now)}</p></li>`;
  $('#feed').innerHTML=mv.map(card).join('')+`<li class="fdiv">Also on your list</li>`+others.sort((a,b)=>(b.hold?1:0)-(a.hold?1:0)||b.prio-a.prio).map(other).join('');
  const left=mv.filter(m=>!S.out[m.id]).length; $('#am-left').textContent=left?`${left} of ${mv.length} moves to do`:`All ${mv.length} moves done`;
  if(!selAcc||A[selAcc].am!==am) selAcc=mv[0].acc; selectAcc(selAcc,false);
}
function selectAcc(id,scroll){ selAcc=id; $$('#feed .fc').forEach(c=>c.classList.toggle('sel',c.dataset.acc===id));
  $('#am-brief').innerHTML=briefHTML(A[id],true); const d=$('#am-brief .draft'); if(d) runChecks(d);
  if(scroll && window.innerWidth<980) $('#am-brief').scrollIntoView({behavior:'smooth',block:'start'}); }
document.addEventListener('click',e=>{
  if(!e.target.closest('#v-am')) return;
  const dn=e.target.closest('[data-done]'); if(dn){const p=$(`[data-pick="${dn.dataset.done}"]`); p.hidden=!p.hidden; return;}
  const oc=e.target.closest('[data-out]'); if(oc){S.out[oc.dataset.m]=oc.dataset.out; save(); renderAM(); renderFT(); return;}
  const dr=e.target.closest('[data-draft]'); if(dr){selectAcc(dr.dataset.draft,false); const d=$('#am-brief .draft'); if(d) d.scrollIntoView({behavior:'smooth',block:'center'}); return;}
  const fc=e.target.closest('#feed .fc'); if(fc && !e.target.closest('a,button')) selectAcc(fc.dataset.acc,true);
});
$('#am-sel').addEventListener('change',e=>{S.am=e.target.value; save(); selAcc=null; renderAM();});

/* ---------- voice briefs ---------- */
const P=$('#player'), AU=new Audio(); let VB=null, curSeg=-1;
function vplay(id){ const v=D.voice&&D.voice[id]; if(!v) return; VB=v; curSeg=-1; AU.src=v.src; AU.currentTime=0;
  $('.pt',P).textContent=v.title; P.hidden=false; AU.play().catch(()=>{$('.cap',P).textContent='Press play to start the brief.';}); }
function vstop(){ AU.pause(); P.hidden=true; $$('.vhl').forEach(x=>x.classList.remove('vhl')); VB=null; }
AU.addEventListener('timeupdate',()=>{ if(!VB) return; const t=AU.currentTime; $('.bar i',P).style.width=(100*t/VB.dur)+'%';
  const i=VB.segs.findIndex(s=>t>=s.s&&t<s.e); if(i<0) return; const sg=VB.segs[i];
  const c=sg.caps.find(c=>t>=c.s&&t<c.e)||sg.caps[0]; $('.cap',P).textContent=c.t;
  if(i!==curSeg){ curSeg=i; if(sg.view){ if(sg.view==='am'&&sg.am){S.am=sg.am; renderAM();} show(sg.view); if(sg.step) step(sg.step); if(sg.acc) selectAcc(sg.acc,false); }
    $$('.vhl').forEach(x=>x.classList.remove('vhl')); const el=sg.sel&&$(sg.sel); if(el){ el.classList.add('vhl'); el.scrollIntoView({behavior:'smooth',block:'center'}); } } });
AU.addEventListener('ended',()=>{ setTimeout(vstop,800); });
document.addEventListener('click',e=>{ const b=e.target.closest('[data-vplay]'); if(b){ vplay(b.dataset.vplay==='am'?S.am:b.dataset.vplay); } if(e.target.closest('#vstop')) vstop(); if(e.target.closest('#vpause')){ if(AU.paused) AU.play(); else AU.pause(); $('#vpause').textContent=AU.paused?'Play':'Pause'; } });

/* ---------- init ---------- */
renderRank(); renderMap(); renderHyg(); renderProgs(); renderFT(); renderAM(); step('rank'); show(location.hash==='#am'?'am':location.hash==='#mk'?'mk':'ov');
})();
