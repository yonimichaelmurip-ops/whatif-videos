// ================= captions (per-word timing from audio) & labels =================
const GR=TJ.groups;const capEl=document.getElementById('cap');
function caption(t,y){capEl.style.top=y+'px';const g=GR.find(x=>t>=x.t0-0.04&&t<x.t1+0.04);if(!g){capEl.innerHTML='';return;}
 const u=clamp((t-g.t0+0.04)/0.14);capEl.style.opacity=sm(u).toFixed(2);capEl.style.transform=`translateY(${((1-eo(u))*12).toFixed(1)}px)`;
 capEl.innerHTML=g.w.map(x=>`<span class="${t>=x.t-0.04?'on':''}${x.k?' k':''}">${x.w}</span>`).join(' ');}
const labEl=document.getElementById('labels');
function labels(list){let svg='';labEl.innerHTML=list.map(l=>{const a=l.a.toFixed(2);
   if(l.b===undefined&&l.kind===undefined&&l.lx===undefined){const m=/<span[^>]*>([AB])<\/span>/.exec(l.t);
   if(m)return `<div class="ch" style="top:${l.y-30}px;opacity:${a}"><i>${m[1]}</i>${l.t.replace(m[0],'')}</div>`;
   return `<div class="hud" style="left:${l.x}px;top:${l.y}px;opacity:${a};transform:translate(-50%,-50%);text-align:center"><div class="b" style="margin:0;${l.c?'color:#F2D9A6':''}">${l.t}</div></div>`;}
if(l.kind==='acc')return `<div class="acc" style="left:${l.x}px;top:${l.y}px;opacity:${a}">${l.t}</div>`;
 if(l.kind==='ch')return `<div class="ch" style="top:${l.y}px;opacity:${a}">${l.t}</div>`;
 if(l.lx!==undefined){const ex=l.x+(l.right?-14:-14),ey=l.y+18;svg+=`<g opacity="${a}"><line x1="${l.lx}" y1="${l.ly}" x2="${l.x-14}" y2="${l.y+16}" stroke="#E8DCC0" stroke-opacity="0.6" stroke-width="1.6"/><circle cx="${l.lx}" cy="${l.ly}" r="7" fill="none" stroke="#E8DCC0" stroke-width="1.6"/><circle cx="${l.lx}" cy="${l.ly}" r="2.5" fill="#E8DCC0"/></g>`;}
 return `<div class="hud" style="left:${l.x}px;top:${l.y}px;opacity:${a}"><div class="s">${l.t}</div>${l.b?`<div class="b" style="${l.c?'color:'+l.c:''}">${l.b}</div>`:''}</div>`;}).join('');
 document.getElementById('hov').innerHTML=svg;}
function proj(v,cam){cam.updateMatrixWorld();const p=v.clone().project(cam);return {x:(p.x*0.5+0.5)*W,y:(-p.y*0.5+0.5)*H};}

