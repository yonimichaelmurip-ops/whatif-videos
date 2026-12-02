// 2 Des 2026 — Malam (IMAJINASI): Bagaimana jika matahari menjadi bagian terbesar dari kehidupan sehari-hari?
window.VIDEO_CHUNKS=[
 {s:1,label:'PUSAT HIDUPMU',txt:'Sebenarnya, matahari sudah<br>jadi <b>pusat hidupmu</b>,',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:1,label:'PUSAT HIDUPMU',txt:'cuma kamu <b>nggak sadar</b>.',pose:{hands:'shrug',eyes:'open',mouth:'talk'}},
 {s:2,label:'JAM BIOLOGIS',txt:'<b>Jam biologis</b> di tubuhmu<br>diatur oleh cahaya pagi.',pose:{hands:'chin',eyes:'open',mouth:'talk'}},
 {s:3,label:'MAKANANMU',txt:'Hampir semua <b>makanan</b> berasal dari tumbuhan<br>yang tumbuh karena sinar matahari,',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:3,label:'MAKANANMU',txt:'termasuk <b>pakan hewan ternak</b>.',pose:{hands:'down',eyes:'open',mouth:'talk'}},
 {s:4,label:'ENERGI DARI MASA LALU',txt:'Bahkan <b>minyak bumi</b> dan <b>batu bara</b>',pose:{hands:'point',eyes:'wide',mouth:'talk'}},
 {s:4,label:'ENERGI DARI MASA LALU',txt:'adalah sisa makhluk hidup<br>yang dulu <b>bergantung<br>pada matahari</b>.',pose:{hands:'chin',eyes:'open',mouth:'talk'}},
 {s:5,label:'BAYANGKAN...',txt:'Sekarang bayangin semuanya',pose:{hands:'shrug',eyes:'open',mouth:'talk'}},
 {s:5,label:'BAYANGKAN...',txt:'terang-terangan <b>diatur matahari</b>.',pose:{hands:'panic',eyes:'wide',mouth:'talk'}},
 {s:5,label:'DUNIA SURYA',txt:'<b>Jam kerja</b> ikut panjang hari.',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:5,label:'DUNIA SURYA',txt:'Listrik rumah datang dari<br><b>panel surya</b> di atap.',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:6,label:'KALENDER MATAHARI',txt:'<b>Kalender</b> dihitung dari posisi matahari,',pose:{hands:'chin',eyes:'open',mouth:'talk'}},
 {s:6,label:'KALENDER MATAHARI',txt:'seperti yang dulu dilakukan<br>banyak <b>peradaban kuno</b>.',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:7,label:'MENURUTMU?',txt:'Bagian mana yang <b>paling seru</b><br>menurutmu?',pose:{hands:'shrug',eyes:'open',mouth:'talk',cta:1}},
];
const _C=i=>window.VIDEO_CHUNKS[i];
function sky(id,a,b){return `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#${id})"/>`;}
function pill(x,y,txt,bg='#E53935',fs=32){const w=txt.length*fs*0.62+56;return `<rect x="${x-w/2}" y="${y-fs*0.95}" width="${w}" height="${fs*1.75}" rx="${fs*0.87}" fill="${bg}"/><text x="${x}" y="${y+fs*0.22}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="${fs}" fill="#fff">${txt}</text>`;}
function icon(x,y,e,r=58,bg='#fff'){return `<circle cx="${x}" cy="${y}" r="${r}" fill="${bg}" stroke="#1b1414" stroke-width="5"/><text x="${x}" y="${y+r*0.36}" text-anchor="middle" font-size="${r}">${e}</text>`;}
window.VIDEO_SCENES={
 1:(t)=>{ // matahari di tengah, ikon kehidupan mengorbit
   let s=sky('m1','#1a237e','#6a1b9a')+stars(60,3,.6,1000)+yellowSun(540,480,120,t,1);
   const em=['🍚','⏰','💡','🌱','🐄','🏠'];
   em.forEach((e,i)=>{const a=i/em.length*2*Math.PI+t*0.35,ap=clamp((t-_C(0).t0-i*0.15)/0.4);s+=`<g opacity="${ap}">${icon(540+Math.cos(a)*260,480+Math.sin(a)*230,e,48)}</g>`;});
   return s;},
 2:(t)=>{ // jam biologis: cahaya pagi ke kamar
   let s=sky('m2','#ffcc80','#ffe0b2');
   s+=`<rect x="0" y="0" width="1080" height="900" fill="#fff3e0"/><rect x="620" y="240" width="320" height="380" fill="#90caf9" stroke="#8d6e63" stroke-width="16"/><path d="M780 240 V620 M620 430 H940" stroke="#8d6e63" stroke-width="10"/>`;
   s+=`<circle cx="860" cy="330" r="50" fill="#ffd23f"/><path d="M620 620 L300 900 L900 900 L940 620Z" fill="#ffe082" opacity="${0.5+0.15*Math.sin(t*2)}"/>`;
   const r=Math.min(1,(t-_C(2).t0)/2.5);
   s+=`<circle cx="310" cy="430" r="140" fill="#fff" stroke="#1b1414" stroke-width="10"/><line x1="310" y1="430" x2="${310+Math.cos(-Math.PI/2+r*6)*95}" y2="${430+Math.sin(-Math.PI/2+r*6)*95}" stroke="#1b1414" stroke-width="10" stroke-linecap="round"/><line x1="310" y1="430" x2="310" y2="350" stroke="#E53935" stroke-width="12" stroke-linecap="round"/><circle cx="310" cy="430" r="12" fill="#1b1414"/>`;
   s+=`<circle cx="220" cy="290" r="40" fill="#E53935" stroke="#1b1414" stroke-width="8"/><circle cx="400" cy="290" r="40" fill="#E53935" stroke="#1b1414" stroke-width="8"/>`;
   return s;},
 3:(t)=>{ // makanan dari tumbuhan & ternak
   let s=sky('m3','#4fc3f7','#b3e5fc')+yellowSun(870,230,90,t,1)+`<rect x="0" y="700" width="1080" height="1220" fill="#7cb342"/>`;
   for(let i=0;i<7;i++){const x=120+i*70;s+=`<path d="M${x} 700 q-8 -60 0 -110 q10 50 0 110" fill="#c0ca33"/><circle cx="${x}" cy="${590+Math.sin(t*2+i)*3}" r="10" fill="#fbc02d"/>`;}
   for(let i=0;i<4;i++){const ph=((t*0.7+i*0.25)%1);s+=`<line x1="${860-ph*500}" y1="${300+ph*320}" x2="${830-ph*500}" y2="${330+ph*320}" stroke="#ffd23f" stroke-width="8" stroke-linecap="round" opacity="${1-ph}"/>`;}
   s+=`<g opacity="${clamp((t-_C(3).t0-0.6)/0.4)}">${icon(270,430,'🍚',70)}${icon(470,400,'🍞',60)}</g>`;
   if(t>_C(4).t0) s+=`<g opacity="${clamp((t-_C(4).t0)/0.4)}"><text x="780" y="${700+Math.sin(t*3)*4}" text-anchor="middle" font-size="190">🐄</text></g>`;
   return s;},
 4:(t)=>{ // fosil, minyak, batu bara
   let s=sky('m4','#8d6e63','#3e2723');
   s+=`<rect x="0" y="300" width="1080" height="120" fill="#7cb342"/><rect x="0" y="420" width="1080" height="160" fill="#a1887f"/><rect x="0" y="580" width="1080" height="160" fill="#795548"/><rect x="0" y="740" width="1080" height="200" fill="#4e342e"/>`;
   s+=yellowSun(900,160,70,t,1)+`<path d="M160 300 q20 -110 60 -120 q-10 60 10 120Z M260 300 q10 -80 50 -90 q-10 50 0 90Z" fill="#2e7d32"/>`;
   // fosil daun & tulang
   s+=`<path d="M200 500 q60 -50 120 0 q-60 40 -120 0Z M260 500 V470" stroke="#5d4037" stroke-width="5" fill="#bcaaa4"/><path d="M620 660 h120 M630 650 a10 10 0 1 0 0 20 M730 650 a10 10 0 1 1 0 20" stroke="#efebe9" stroke-width="10" fill="none" stroke-linecap="round"/>`;
   const a=clamp((t-_C(5).t0)/0.5);
   s+=`<g opacity="${a}"><path d="M300 790 q-40 60 0 90 q40 -30 0 -90Z" fill="#111" stroke="#666" stroke-width="3"/><text x="300" y="920" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="26" fill="#fff">MINYAK</text>`;
   for(let i=0;i<5;i++) s+=`<path d="M${700+i*36} ${830+((i%2)*12)} l20 -24 l24 10 l-6 26 l-26 6Z" fill="#212121" stroke="#555" stroke-width="2"/>`;
   s+=`<text x="780" y="920" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="26" fill="#fff">BATU BARA</text></g>`;
   if(t>_C(6).t0){for(let i=0;i<5;i++){const ph=((t*0.9+i*0.2)%1);s+=`<line x1="${900}" y1="${200}" x2="${900-ph*600+i*40}" y2="${200+ph*560}" stroke="#ffd23f" stroke-width="6" stroke-dasharray="14 12" opacity="${(1-ph)*0.8}"/>`;}}
   return s;},
 5:(t)=>{ // dunia surya: jam kerja ikut matahari + panel surya
   const g=ease(clamp((t-_C(7).t0)/1.0));
   let s=sky('m5',mix('#283593','#ff8f00',g),mix('#5c6bc0','#ffe082',g));
   s+=yellowSun(540,280,lerp(60,110,g),t,g);
   s+=`<rect x="0" y="760" width="1080" height="1160" fill="#5d4037"/>`;
   for(let i=0;i<5;i++){const x=40+i*210;s+=`<rect x="${x}" y="${560}" width="170" height="200" fill="#f5e6c8" stroke="#4e342e" stroke-width="5"/><path d="M${x-14} 566 L${x+85} 480 L${x+184} 566Z" fill="#8d4f2b"/>`;
     if(t>_C(10).t0-0.1) s+=`<g opacity="${clamp((t-_C(10).t0)/0.4)}"><g transform="translate(${x+30},${500}) skewX(-18)"><rect x="0" y="0" width="${110}" height="40" fill="#1e3a8a" stroke="#cfd8ff" stroke-width="3"/><path d="M36 0 V40 M73 0 V40" stroke="#cfd8ff" stroke-width="2"/></g></g>`;
     s+=`<rect x="${x+60}" y="660" width="50" height="100" fill="#5d4037"/>`;}
   if(t>_C(9).t0){const a=clamp((t-_C(9).t0)/0.4);s+=`<g opacity="${a}"><path d="M160 430 A380 260 0 0 1 920 430" stroke="#fff" stroke-width="6" stroke-dasharray="14 12" fill="none"/>${pill(220,450,'MULAI KERJA','#2E7D32',26)}${pill(860,450,'PULANG','#E53935',26)}</g>`;}
   return s;},
 6:(t)=>{ // kalender matahari & peradaban kuno
   let s=sky('m6','#ffb74d','#ffe0b2')+`<rect x="0" y="760" width="1080" height="1160" fill="#d7a86e"/>`;
   const r=210,cx=540,cy=440;
   s+=`<circle cx="${cx}" cy="${cy}" r="${r}" fill="#fff8e1" stroke="#6d4c41" stroke-width="10"/>`;
   const mon=['JAN','FEB','MAR','APR','MEI','JUN','JUL','AGU','SEP','OKT','NOV','DES'];
   mon.forEach((m,i)=>{const a=i/12*2*Math.PI-Math.PI/2;s+=`<text x="${cx+Math.cos(a)*(r-40)}" y="${cy+Math.sin(a)*(r-40)+9}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="24" fill="#6d4c41">${m}</text>`;});
   const a=t*0.6-Math.PI/2;s+=yellowSun(cx+Math.cos(a)*(r+50),cy+Math.sin(a)*(r+50),34,t,1)+`<line x1="${cx}" y1="${cy}" x2="${cx+Math.cos(a)*(r-80)}" y2="${cy+Math.sin(a)*(r-80)}" stroke="#E53935" stroke-width="8" stroke-linecap="round"/><circle cx="${cx}" cy="${cy}" r="14" fill="#6d4c41"/>`;
   if(t>_C(12).t0){const o=clamp((t-_C(12).t0)/0.5);s+=`<g opacity="${o}"><path d="M60 760 L200 600 L340 760Z" fill="#c49a5c" stroke="#8d6e3b" stroke-width="5"/><path d="M780 760 V640 M840 760 V620 M900 760 V640 M770 640 H860 M830 620 H910" stroke="#9e9e9e" stroke-width="22" stroke-linecap="square"/></g>`;}
   return s;},
 7:(t)=>{ // penutup
   let s=sky('m7','#4a148c','#ff8f00')+yellowSun(540,430,150,t,1);
   const em=['⏰','🍚','⚡','📅'];em.forEach((e,i)=>{const a=i/4*2*Math.PI+t*0.4;s+=icon(540+Math.cos(a)*300,430+Math.sin(a)*240,e,50);});
   return s;},
};
