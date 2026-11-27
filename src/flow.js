(function(){
"use strict";
const svg=document.getElementById('flowsvg'); if(!svg) return;
const NS='http://www.w3.org/2000/svg';
const L=[['icp','Your ICP','regions, industries, triggers'],['briefs','Product briefs','→ offer cards'],['crm','CRM','Salesforce or HubSpot · read only'],['clay','Clay','enrichment + research agent'],['zi','ZoomInfo / Apollo','company data, news'],['web','Web search','announcements, exchange notices']];
const R=[['mk','Marketer view','ranked list, list changes'],['am','Account manager brief','1–3 moves each'],['drafts','Checked drafts','addressed to roles'],['crmw','CRM task or note','only after approval'],['ft','Follow-through','what happened next']];
const SK=[['setup','Set up'],['clean','Clean'],['research','Research'],['score','Score'],['brief','Brief'],['review','Review']];
const EV=[
 {t:'Set up for your industry',src:[['icp','ICP: EU industrials'],['briefs','5 product briefs']],sk:['setup'],v:'ICP and 5 offer cards ready',tone:'ok',outs:[['mk','Setup shown']],log:'icp-setup and offer-cards turn your ICP and product briefs into the rules every later step uses.'},
 {t:'Monday: import and clean the list',src:[['crm','19 rows'],['clay','identity check']],sk:['clean'],v:'7 changes proposed',tone:'ask',gate:'Marketer approves',outs:[['mk','List changes']],log:'The list comes from the CRM. Clay checks who each company really is. 7 changes wait for the marketer.'},
 {t:'SKF',src:[['web','Vertevo lists 1 Dec']],sk:['research','score'],v:'Act now · 88',tone:'up',outs:[['mk','Ranked #1'],['am','Move for Alex']],log:'A dated public signal: the automotive spin-off lists on 1 Dec. Scored on fit, timing and reach.'},
 {t:'SKF: who to talk to, what to say',src:[['clay','role: Head of IT infra'],['briefs','approved claims']],sk:['brief','review'],v:'Draft checked',tone:'ok',gate:'Account manager decides',outs:[['drafts','Draft to a role'],['am','Ready to send']],log:'Clay suggests the role, never a name. The draft uses only approved claims and is never sent automatically.'},
 {t:'ABB',src:[['web','China blocks part of sale'],['zi','deal news']],sk:['research','score'],v:'Hold · wait',tone:'hold',outs:[['mk','Leave alone for now']],log:'The deal isn't settled yet: nothing to pitch until it is. The desk says wait.'},
 {t:'Feedback from sales',src:[['crm','Alex: meeting booked']],sk:['review'],v:'Outcome recorded',tone:'up',gate:'Marketer approves the CRM note',outs:[['ft','1 meeting'],['crmw','Task logged']],log:'Outcomes feed the follow-through view and next week\u2019s ranking. A CRM note is written only after approval.'}];
const TAG={ok:'Done',up:'Moved up',ask:'Needs approval',hold:'Held'};
const W=1100,NW=210,NH=62,HX=550,HY=258,el=(t,a,p)=>{const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);(p||svg).appendChild(e);return e;};
const ly=(i,n)=>{const gap=n===6?88:104,top=n===6?28:52;return top+i*gap;};
const defs=el('defs',{});const g=el('radialGradient',{id:'hubg'},defs);el('stop',{offset:'0%','stop-color':'#FFFFFF'},g);el('stop',{offset:'100%','stop-color':'#C9E9E3'},g);
const gl=el('filter',{id:'glow',x:'-50%',y:'-50%',width:'200%',height:'200%'},defs);el('feGaussianBlur',{stdDeviation:'14'},gl);
el('text',{x:16,y:16,class:'side'}).textContent='YOU GIVE IT · YOUR TOOLS';
el('text',{x:W-16,y:16,class:'side','text-anchor':'end'}).textContent='WHAT PEOPLE GET';
const P={},N={};
L.forEach(([id],i)=>{const y=ly(i,6)+NH/2;P[id]=el('path',{class:'in',d:`M${16+NW} ${y} C 360 ${y}, 380 ${HY}, ${HX-96} ${HY}`});});
R.forEach(([id],i)=>{const y=ly(i,5)+NH/2;P[id]=el('path',{class:'out',d:`M${HX+96} ${HY} C 720 ${HY}, 740 ${y}, ${W-16-NW} ${y}`});});
function node(id,t,s,x,y){const gg=el('g',{class:'node'});el('rect',{x,y,width:NW,height:NH,rx:12},gg);el('text',{x:x+14,y:y+26,class:'nt'},gg).textContent=t;el('text',{x:x+14,y:y+45,class:'ns'},gg).textContent=s;N[id]=gg;}
L.forEach(([id,t,s],i)=>node(id,t,s,16,ly(i,6)));R.forEach(([id,t,s],i)=>node(id,t,s,W-16-NW,ly(i,5)));
const hub=el('g',{class:'hub'});el('circle',{cx:HX,cy:HY,r:94,class:'halo',filter:'url(#glow)'},hub);el('circle',{cx:HX,cy:HY,r:78,class:'hubring'},hub);el('circle',{cx:HX,cy:HY,r:60,class:'hubcore'},hub);
el('text',{x:HX,y:HY-6,class:'ht'},hub).textContent='Claude';el('text',{x:HX,y:HY+13,class:'hs'},hub).textContent='Signal Desk';el('text',{x:HX,y:HY+28,class:'hs'},hub).textContent='agent · 8 skills';
const AG={},pw=84,ph=26,gx=8,sx=HX-(3*pw+2*gx)/2;
SK.forEach(([id,t],i)=>{const x=sx+(i%3)*(pw+gx),y=HY+110+Math.floor(i/3)*(ph+8);const gg=el('g',{class:'ag'});el('rect',{x,y,width:pw,height:ph,rx:6},gg);el('text',{x:x+pw/2,y:y+17},gg).textContent=t;AG[id]=gg;});
const verd=el('g',{class:'verdict',opacity:0});const vr=el('rect',{rx:8,height:32},verd);const vt=el('text',{},verd);
const gate=el('g',{class:'gate',opacity:0});const gr=el('rect',{rx:13,height:26},gate);const gt=el('text',{},gate);
const log=document.getElementById('fl-log'),tEl=document.getElementById('fl-t'),nEl=document.getElementById('fl-n');document.getElementById('fl-tot').textContent=EV.length;
const reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
let paused=false,skip=false,idx=0;
const sleep=ms=>new Promise(r=>{const t0=performance.now();let acc=0,last=t0;(function tick(now){now=now||performance.now();if(skip)return r();if(!paused)acc+=now-last;last=now;if(acc>=ms)return r();requestAnimationFrame(tick);})();});
function packet(text,cls){const gg=el('g',{class:'pkt '+(cls||'')});const r=el('rect',{rx:6,height:24},gg);const t=el('text',{x:10,y:16},gg);t.textContent=text;const w=Math.max(60,t.getComputedTextLength()+20);r.setAttribute('width',w);gg._w=w;return gg;}
function travel(pid,text,cls,ms){return new Promise(res=>{const path=P[pid];const len=path.getTotalLength();const pk=packet(text,cls);path.classList.add('on');let acc=0,last=null;
 (function f(ts){if(skip){pk.remove();path.classList.remove('on');return res();}if(last==null)last=ts;if(!paused)acc+=ts-last;last=ts;const k=Math.min(1,acc/ms);const e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;const p=path.getPointAtLength(cls==='outp'?len*e:len*e);pk.setAttribute('transform',`translate(${p.x-pk._w/2},${p.y-12})`);
 if(k<1)requestAnimationFrame(f);else{pk.remove();path.classList.remove('on');res();}})(performance.now());});}
function badge(grp,rect,txt,text,y,cls){txt.textContent=text;grp.setAttribute('class',cls);const w=txt.getComputedTextLength()+28;rect.setAttribute('width',w);rect.setAttribute('x',HX-w/2);rect.setAttribute('y',y);txt.setAttribute('x',HX);txt.setAttribute('y',y+(cls.includes('gate')?17:21));grp.setAttribute('opacity',1);}
function addLog(ev,i){const li=document.createElement('li');li.className='t-'+ev.tone;li.innerHTML='<span class="ftag"></span><span><b></b> · <span class="m"></span></span>';li.querySelector('.ftag').textContent=(i+1)+' · '+TAG[ev.tone];li.querySelector('b').textContent=ev.t;li.querySelector('.m').textContent=ev.log+(ev.gate?' Checkpoint: '+ev.gate+'.':'');const ph=log.querySelector('.ph');if(ph)ph.remove();log.prepend(li);while(log.children.length>4)log.lastChild.remove();}
function clear(){Object.values(N).forEach(n=>n.classList.remove('on'));Object.values(AG).forEach(a=>a.classList.remove('on'));hub.classList.remove('pulse');verd.setAttribute('opacity',0);gate.setAttribute('opacity',0);}
async function play(i){const ev=EV[i];clear();tEl.textContent=ev.t;nEl.textContent=i+1;
 ev.src.forEach(([s])=>N[s].classList.add('on'));
 await Promise.all(ev.src.map(([s,t])=>travel(s,t,'',1400)));
 hub.classList.add('pulse');
 for(const a of ev.sk){if(skip)break;AG[a].classList.add('on');await sleep(450);}
 badge(verd,vr,vt,ev.v,HY-138,'verdict v-'+ev.tone);await sleep(900);
 if(ev.gate){badge(gate,gr,gt,'✋ '+ev.gate,HY-100,'gate');await sleep(1100);}
 await Promise.all(ev.outs.map(([o,t])=>{N[o].classList.add('on');return travel(o,t,'outp',1400);}));
 addLog(ev,i);await sleep(1500);}
async function loop(){
 if(reduce){EV.forEach((ev,i)=>addLog(ev,i));tEl.textContent='Six events from this run';nEl.textContent=EV.length;return;}
 while(true){const sec=document.getElementById('v-ov');if(sec&&sec.hidden){await sleep(500);continue;}skip=false;await play(idx);idx=(idx+1)%EV.length;}}
const pb=document.getElementById('fl-play');pb.addEventListener('click',()=>{paused=!paused;pb.textContent=paused?'▶ Play':'Pause';});
document.getElementById('fl-next').addEventListener('click',()=>{skip=true;paused=false;pb.textContent='Pause';});
loop();
})();
