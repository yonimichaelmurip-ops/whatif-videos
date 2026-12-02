// 2 Des 2026 — Siang (MISTERI): Bagaimana jika misteri panas korona matahari akhirnya terpecahkan?
window.VIDEO_CHUNKS=[
 {s:1,label:'MISTERI MATAHARI',txt:'Ini salah satu <b>misteri terbesar</b><br>soal matahari.',pose:{hands:'chin',eyes:'open',mouth:'talk'}},
 {s:1,label:'MISTERI MATAHARI',txt:'Permukaan matahari suhunya<br>sekitar <b>5.500 derajat</b> Celsius.',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:1,label:'MISTERI MATAHARI',txt:'Tapi lapisan terluarnya,<br>yang disebut <b>korona</b>,',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:1,label:'MISTERI MATAHARI',txt:'bisa mencapai lebih dari<br><b>satu juta derajat</b>.',pose:{hands:'panic',eyes:'wide',mouth:'talk',sweat:1}},
 {s:2,label:'KOK BISA?',txt:'<b>Aneh</b>, kan?',pose:{hands:'shrug',eyes:'wide',mouth:'talk',brow:'worry'}},
 {s:2,label:'KOK BISA?',txt:'Biasanya makin jauh dari sumber panas,<br>makin <b>dingin</b>.',pose:{hands:'chin',eyes:'open',mouth:'talk'}},
 {s:3,label:'PERBURUAN ILMUWAN',txt:'Ilmuwan sudah memburu jawabannya<br>selama <b>puluhan tahun</b>.',pose:{hands:'down',eyes:'open',mouth:'talk'}},
 {s:3,label:'PERBURUAN ILMUWAN',txt:'Wahana <b>Parker Solar Probe</b><br>bahkan dikirim untuk menembus korona.',pose:{hands:'point',eyes:'wide',mouth:'talk'}},
 {s:4,label:'DUGAAN TERKUAT',txt:'Dugaan terkuat:<br><b>medan magnet</b> matahari',pose:{hands:'chin',eyes:'open',mouth:'talk'}},
 {s:4,label:'DUGAAN TERKUAT',txt:'melepaskan energi lewat<br><b>ledakan-ledakan kecil</b>',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:4,label:'DUGAAN TERKUAT',txt:'yang jumlahnya <b>tak terhitung</b>.',pose:{hands:'shrug',eyes:'wide',mouth:'talk'}},
 {s:5,label:'KALAU TERPECAHKAN',txt:'Kalau misteri ini terpecahkan,',pose:{hands:'down',eyes:'open',mouth:'talk'}},
 {s:5,label:'KALAU TERPECAHKAN',txt:'kita mungkin bisa memprediksi<br><b>badai matahari</b> jauh lebih akurat.',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:6,label:'MENURUTMU?',txt:'Menurutmu, <b>apa penyebabnya</b>?',pose:{hands:'chin',eyes:'open',mouth:'talk',cta:1}},
];
const _C=i=>window.VIDEO_CHUNKS[i];
function sky(id,a,b){return `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#${id})"/>`;}
function pill(x,y,txt,bg='#E53935',fs=32){const w=txt.length*fs*0.62+56;return `<rect x="${x-w/2}" y="${y-fs*0.95}" width="${w}" height="${fs*1.75}" rx="${fs*0.87}" fill="${bg}"/><text x="${x}" y="${y+fs*0.22}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="${fs}" fill="#fff">${txt}</text>`;}
function corona(x,y,r,t,op=1){let s='';for(let i=0;i<22;i++){const a=i/22*2*Math.PI+Math.sin(t*0.7+i)*0.05,len=r*(1.5+0.5*Math.sin(t*1.3+i*1.7));
  s+=`<path d="M${x+Math.cos(a-0.05)*r} ${y+Math.sin(a-0.05)*r} Q${x+Math.cos(a)*len*1.05} ${y+Math.sin(a)*len*1.05} ${x+Math.cos(a+0.05)*r} ${y+Math.sin(a+0.05)*r}" fill="#ffe9c4" opacity="${0.22*op}"/>`;}
  return `<circle cx="${x}" cy="${y}" r="${r*1.9}" fill="#fff3d6" opacity="${0.10*op}"/><circle cx="${x}" cy="${y}" r="${r*1.4}" fill="#fff3d6" opacity="${0.16*op}"/>`+s;}
function thermo(x,y0,y1,lvl,col,label){return `<rect x="${x-26}" y="${y0}" width="52" height="${y1-y0}" rx="26" fill="#fff" stroke="#1b1414" stroke-width="7"/><rect x="${x-12}" y="${y0+16+(1-lvl)*(y1-y0-50)}" width="24" height="${lvl*(y1-y0-50)+34}" fill="${col}"/><circle cx="${x}" cy="${y1+16}" r="44" fill="${col}" stroke="#1b1414" stroke-width="7"/>`+(label?`<text x="${x}" y="${y0-22}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="34" fill="#fff" stroke="#1b1414" stroke-width="2">${label}</text>`:'');}
window.VIDEO_SCENES={
 1:(t)=>{ // permukaan vs korona
   let s=`<rect width="1080" height="1920" fill="#07060f"/>`+stars(90,21,.8,1150);
   const cor=ease(clamp((t-_C(2).t0)/0.8));
   s+=corona(380,480,150,t,cor)+yellowSun(380,480,150,t,1);
   if(t>_C(1).t0){const a=clamp((t-_C(1).t0)/0.4);s+=`<g opacity="${a}"><line x1="420" y1="520" x2="640" y2="640" stroke="#fff" stroke-width="4" stroke-dasharray="10 8"/>${pill(790,650,'PERMUKAAN ± 5.500°C','#ef6c00',28)}</g>`;}
   if(t>_C(2).t0){const a=clamp((t-_C(2).t0)/0.4);s+=`<g opacity="${a}"><line x1="520" y1="330" x2="700" y2="260" stroke="#fff" stroke-width="4" stroke-dasharray="10 8"/>${pill(820,250,'KORONA','#7b1fa2',30)}</g>`;}
   if(t>_C(3).t0){const a=easeOutBack(clamp((t-_C(3).t0)/0.4));s+=`<g transform="translate(820,360) scale(${a})">${pill(0,0,'> 1.000.000°C','#E53935',36)}</g>`;}
   return s;},
 2:(t)=>{ // aneh: api unggun analogi — makin jauh makin dingin
   let s=sky('s2','#1a237e','#3949ab');
   const k=ease(clamp((t-_C(5).t0)/0.6));
   // api unggun
   s+=`<path d="M440 820 L640 820 L600 860 L480 860Z" fill="#5d4037"/>`;
   for(let i=0;i<3;i++){const fl=Math.sin(t*9+i*2)*10;s+=`<path d="M${500+i*40} 820 q-30 -70 ${10+fl} -${150-i*20} q40 70 ${20-fl} ${150-i*20}Z" fill="${['#ff7043','#ffca28','#ff8f00'][i]}"/>`;}
   if(k>0){s+=`<g opacity="${k}">${thermo(320,520,760,0.85,'#E53935','DEKAT')}${thermo(860,520,760,0.25,'#42a5f5','JAUH')}</g>`;}
   s+=`<g opacity="${1-k}"><text x="540" y="${520+Math.sin(t*3)*8}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="200" fill="#ffd23f" stroke="#1b1414" stroke-width="6">?!</text></g>`;
   return s;},
 3:(t)=>{ // parker solar probe
   let s=`<rect width="1080" height="1920" fill="#07060f"/>`+stars(90,33,.8,1150);
   s+=corona(170,420,120,t,1)+yellowSun(170,420,120,t,1);
   const m=ease(clamp((t-_C(7).t0)/(_C(7).t1-_C(7).t0)));
   const px=lerp(900,420,m),py=lerp(700,470,m);
   s+=`<path d="M1000 760 Q700 760 ${px} ${py}" stroke="#90caf9" stroke-width="4" stroke-dasharray="12 10" fill="none" opacity=".7"/>`;
   s+=`<g transform="translate(${px},${py}) rotate(-25)"><rect x="-10" y="-46" width="20" height="92" fill="#cfd8dc"/><path d="M-60 -50 L-20 -50 L-20 50 L-60 50Z" fill="#eceff1" stroke="#90a4ae" stroke-width="4"/><rect x="10" y="-30" width="70" height="60" rx="6" fill="#455a64"/><rect x="80" y="-14" width="70" height="28" fill="#1e3a8a"/><rect x="-150" y="-14" width="70" height="28" fill="#1e3a8a" transform="translate(70,0) scale(-1,1) translate(-70,0)"/></g>`;
   if(t>_C(7).t0) s+=`<g opacity="${clamp((t-_C(7).t0)/0.4)}">${pill(760,280,'PARKER SOLAR PROBE (NASA)','#1565c0',28)}</g>`;
   else s+=`<g>${pill(760,280,'PULUHAN TAHUN','#455a64',30)}</g>`;
   return s;},
 4:(t)=>{ // medan magnet & ledakan kecil
   let s=`<rect width="1080" height="1920" fill="#120a05"/>`;
   s+=`<defs><radialGradient id="sf" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="#ffb300"/><stop offset="1" stop-color="#e65100"/></radialGradient></defs><path d="M0 760 Q540 640 1080 760 V1920 H0Z" fill="url(#sf)"/>`;
   const loops=ease(clamp((t-_C(8).t0)/0.6));
   for(let i=0;i<4;i++){const x=150+i*240,w=150,h=lerp(0,220+rnd(i)*120,loops);s+=`<path d="M${x} 730 C ${x} ${730-h} ${x+w} ${730-h} ${x+w} 730" stroke="#ff8a65" stroke-width="12" fill="none" opacity=".85"/><path d="M${x} 730 C ${x} ${730-h} ${x+w} ${730-h} ${x+w} 730" stroke="#ffe0b2" stroke-width="4" fill="none"/>`;}
   if(t>_C(9).t0){const n=t>_C(10).t0?40:12;for(let i=0;i<n;i++){const ph=((t*1.3+rnd(i+5))%1),x=60+rnd(i+11)*960,y=420+rnd(i+17)*320;
     s+=`<g transform="translate(${x},${y}) scale(${0.4+ph})" opacity="${1-ph}"><path d="M0 -22 L6 -6 L22 0 L6 6 L0 22 L-6 6 L-22 0 L-6 -6Z" fill="#fff59d"/></g>`;}}
   if(t>_C(10).t0) s+=`<g opacity="${clamp((t-_C(10).t0)/0.3)}">${pill(540,260,'NANOFLARE: LEDAKAN KECIL','#E53935',30)}</g>`;
   return s;},
 5:(t)=>{ // prediksi badai matahari
   let s=`<rect width="1080" height="1920" fill="#07060f"/>`+stars(80,41,.7,1100);
   s+=corona(200,430,110,t,1)+yellowSun(200,430,110,t,1)+earth(860,560,90,0);
   const a=clamp((t-_C(12).t0)/0.5);
   for(let i=0;i<4;i++){const ph=((t*0.6+i*0.25)%1);s+=`<path d="M${330+ph*400} ${360+i*40} q30 30 0 60" stroke="#ff7043" stroke-width="10" fill="none" opacity="${(1-ph)*0.8}"/>`;}
   s+=`<g opacity="${a}"><circle cx="860" cy="560" r="${130+Math.sin(t*4)*6}" fill="none" stroke="#3ddc84" stroke-width="10" stroke-dasharray="20 14"/>${pill(860,760,'PERINGATAN DINI','#2E7D32',30)}</g>`;
   return s;},
 6:(t)=>{ // penutup
   let s=`<rect width="1080" height="1920" fill="#0b0716"/>`+stars(80,51,.7,1100)+corona(540,470,170,t,1)+yellowSun(540,470,170,t,1);
   for(let i=0;i<5;i++){const x=[150,900,820,210,960][i],y=[360,320,760,780,560][i]+Math.sin(t*2+i)*14;s+=`<text x="${x}" y="${y}" font-family="Poppins" font-weight="700" font-size="${56+i*6}" fill="#fff" opacity=".85" stroke="#1b1414" stroke-width="3">?</text>`;}
   return s;},
};
