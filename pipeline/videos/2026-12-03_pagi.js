// 3 Des 2026 — Pagi (SAINS): Apa yang terjadi jika matahari berhenti berfungsi selama satu hari?
window.VIDEO_CHUNKS=[
 {s:1,label:'BUKAN MENGHILANG',txt:'Ini beda dengan<br>matahari <b>menghilang</b>.',pose:{hands:'shrug',eyes:'open',mouth:'talk'}},
 {s:1,label:'BUKAN MENGHILANG',txt:'Matahari <b>masih ada</b>,',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:1,label:'BUKAN MENGHILANG',txt:'dan <b>gravitasinya</b> tetap<br>menahan Bumi di orbit.',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:1,label:'MATAHARI PADAM',txt:'Ia cuma <b>berhenti bersinar</b><br>selama satu hari.',pose:{hands:'chin',eyes:'open',mouth:'talk',brow:'worry'}},
 {s:2,label:'8 MENIT KEMUDIAN',txt:'<b>Delapan menit</b> setelah padam,',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:2,label:'8 MENIT KEMUDIAN',txt:'Bumi <b>gelap gulita</b>.',pose:{hands:'panic',eyes:'wide',mouth:'talk',sweat:1}},
 {s:2,label:'LANGIT SIANG',txt:'<b>Bintang</b> terlihat jelas<br>di siang hari,',pose:{hands:'point',eyes:'wide',mouth:'talk'}},
 {s:2,label:'LANGIT SIANG',txt:'tapi <b>bulan dan planet</b><br>ikut hilang dari langit.',pose:{hands:'shrug',eyes:'open',mouth:'talk',brow:'worry'}},
 {s:3,label:'SUHU TURUN',txt:'Jam demi jam,<br><b>suhu turun</b>.',pose:{hands:'hug',eyes:'wide',mouth:'talk',shiver:1,brow:'worry'}},
 {s:3,label:'DARAT VS LAUT',txt:'<b>Daratan</b> mendingin lebih cepat<br>daripada <b>lautan</b>.',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:4,label:'TANPA CAHAYA',txt:'<b>Panel surya</b> mati,',pose:{hands:'shrug',eyes:'open',mouth:'talk',brow:'worry'}},
 {s:4,label:'TANPA CAHAYA',txt:'dan <b>tumbuhan</b> berhenti<br>membuat makanan.',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:5,label:'SATU HARI SAJA',txt:'Satu hari memang <b>belum cukup</b><br>untuk membekukan Bumi,',pose:{hands:'chin',eyes:'open',mouth:'talk'}},
 {s:5,label:'SATU HARI SAJA',txt:'tapi sudah cukup untuk<br>membuat <b>cuaca kacau</b>.',pose:{hands:'panic',eyes:'wide',mouth:'talk',sweat:1}},
 {s:6,label:'MENURUTMU?',txt:'Kamu bakal <b>ngapain</b> hari itu?',pose:{hands:'shrug',eyes:'open',mouth:'talk',cta:1}},
];
const _C=i=>window.VIDEO_CHUNKS[i];
function sky(id,a,b){return `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#${id})"/>`;}
function pill(x,y,txt,bg='#E53935',fs=32){const w=txt.length*fs*0.62+56;return `<rect x="${x-w/2}" y="${y-fs*0.95}" width="${w}" height="${fs*1.75}" rx="${fs*0.87}" fill="${bg}"/><text x="${x}" y="${y+fs*0.22}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="${fs}" fill="#fff">${txt}</text>`;}
function deadSun(x,y,r){return `<circle cx="${x}" cy="${y}" r="${r}" fill="#2a2320" stroke="#4e342e" stroke-width="6"/><circle cx="${x-r*0.3}" cy="${y-r*0.25}" r="${r*0.18}" fill="#3e2f2a"/><circle cx="${x+r*0.35}" cy="${y+r*0.2}" r="${r*0.12}" fill="#3e2f2a"/>`;}
function thermo(x,y0,y1,lvl,col,label){return `<rect x="${x-26}" y="${y0}" width="52" height="${y1-y0}" rx="26" fill="#fff" stroke="#1b1414" stroke-width="7"/><rect x="${x-12}" y="${y0+16+(1-lvl)*(y1-y0-50)}" width="24" height="${lvl*(y1-y0-50)+34}" fill="${col}"/><circle cx="${x}" cy="${y1+16}" r="44" fill="${col}" stroke="#1b1414" stroke-width="7"/>`+(label?`<text x="${x}" y="${y0-22}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="34" fill="#fff" stroke="#1b1414" stroke-width="2">${label}</text>`:'');}
window.VIDEO_SCENES={
 1:(t)=>{ // matahari tetap ada, orbit tetap, lalu padam
   const off=ease(clamp((t-_C(3).t0)/0.9));
   let s=`<rect width="1080" height="1920" fill="${mix('#0d1b4a','#030308',off)}"/>`+stars(80,7,.7,1100);
   s+=`<ellipse cx="540" cy="560" rx="420" ry="170" fill="none" stroke="#90caf9" stroke-width="4" stroke-dasharray="14 10" opacity=".7"/>`;
   const a=t*0.6,ex=540+Math.cos(a)*420,ey=560+Math.sin(a)*170;
   s+=`<g opacity="${1-off}">`+yellowSun(540,560,120,t,1)+`</g><g opacity="${off}">`+deadSun(540,560,120)+`</g>`;
   if(t>_C(2).t0&&t<_C(3).t1){const g=clamp((t-_C(2).t0)/0.4);s+=`<line x1="540" y1="560" x2="${ex}" y2="${ey}" stroke="#ffd23f" stroke-width="6" stroke-dasharray="8 10" opacity="${g}"/>`;}
   s+=earth(ex,ey,48,0);
   if(t<_C(1).t0) s+=`<g transform="translate(540,330)"><text x="0" y="0" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="40" fill="#fff">HILANG?</text><line x1="-90" y1="-14" x2="90" y2="-14" stroke="#E53935" stroke-width="8"/></g>`;
   else if(t<_C(2).t0) s+=pill(540,330,'MASIH ADA','#2E7D32',34);
   else if(t<_C(3).t0) s+=pill(540,330,'GRAVITASI TETAP','#1565c0',34);
   else s+=pill(540,330,'BERHENTI BERSINAR 24 JAM','#E53935',32);
   return s;},
 2:(t)=>{ // 8 menit, gelap, bintang di siang hari, bulan & planet hilang
   let s=`<rect width="1080" height="1920" fill="#020206"/>`;
   const st=clamp((t-_C(6).t0)/0.6);
   s+=stars(140,19,0.25+0.75*st,1100);
   if(t<_C(5).t0){const k=clamp((t-_C(4).t0)/(_C(4).t1-_C(4).t0));
     s+=`<rect x="190" y="420" width="700" height="44" rx="22" fill="#263238"/><rect x="190" y="420" width="${700*k}" height="44" rx="22" fill="#ffd23f"/>`;
     s+=`<text x="540" y="380" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="70" fill="#fff" stroke="#1b1414" stroke-width="3">⏱ ${Math.min(8,Math.floor(k*8))}:00</text>`;
     s+=pill(540,560,'CAHAYA TERAKHIR MENUJU BUMI','#ef6c00',28);}
   else{
     s+=`<circle cx="540" cy="640" r="150" fill="#0b1630" stroke="#1e3a5f" stroke-width="5"/><path d="M450 600 q40 -40 90 -10 q30 40 -20 60 q-50 10 -70 -50Z" fill="#14241a"/>`;
     if(t>_C(7).t0){const g=clamp((t-_C(7).t0)/0.8);
       s+=`<g opacity="${1-g}"><circle cx="880" cy="330" r="52" fill="#eceff1"/><circle cx="200" cy="360" r="20" fill="#ffb74d"/><circle cx="780" cy="470" r="14" fill="#e57373"/></g>`;
       s+=`<g opacity="${g}">${pill(540,330,'BULAN & PLANET TAK TERLIHAT','#455a64',28)}</g>`;}
     else if(t>_C(6).t0) s+=`<g opacity="${st}"><circle cx="880" cy="330" r="52" fill="#eceff1"/><circle cx="200" cy="360" r="20" fill="#ffb74d"/><circle cx="780" cy="470" r="14" fill="#e57373"/>${pill(540,260,'BINTANG DI SIANG HARI','#5e35b1',30)}</g>`;
     else s+=pill(540,330,'GELAP GULITA','#212121',36);}
   return s;},
 3:(t)=>{ // suhu turun, darat vs laut
   let s=sky('p3','#020212','#0d1b2a')+stars(70,31,.6,700);
   const d=ease(clamp((t-_C(8).t0)/(_C(9).t1-_C(8).t0)));
   s+=`<path d="M0 640 L520 640 L520 860 L0 860Z" fill="${mix('#5d4037','#b3e5fc',d*0.8)}"/><path d="M520 650 Q560 640 600 650 T680 650 T760 650 T840 650 T920 650 T1000 650 T1080 650 V860 H520Z" fill="#0d47a1"/>`;
   if(t>_C(9).t0){const g=clamp((t-_C(9).t0)/0.4);
     s+=`<g opacity="${g}">${thermo(260,320,540,lerp(0.6,0.15,d),'#42a5f5','DARAT')}${thermo(800,320,540,lerp(0.6,0.45,d),'#ef6c00','LAUT')}</g>`;}
   else{const lv=lerp(0.75,0.25,d);s+=thermo(540,300,560,lv,'#42a5f5','');
     s+=`<text x="770" y="440" font-family="Poppins" font-weight="800" font-size="64" fill="#90caf9" stroke="#1b1414" stroke-width="3">${Math.round(lerp(27,10,d))}°C</text>`;}
   return s;},
 4:(t)=>{ // panel surya mati, tumbuhan berhenti fotosintesis
   let s=`<rect width="1080" height="1920" fill="#06060c"/>`+stars(60,43,.5,800);
   s+=`<g transform="translate(140,460)"><path d="M0 120 L300 120 L360 0 L60 0Z" fill="#1a237e" stroke="#9fa8da" stroke-width="5"/><line x1="100" y1="0" x2="40" y2="120" stroke="#9fa8da" stroke-width="3"/><line x1="160" y1="0" x2="120" y2="120" stroke="#9fa8da" stroke-width="3"/><line x1="230" y1="0" x2="200" y2="120" stroke="#9fa8da" stroke-width="3"/><line x1="300" y1="0" x2="280" y2="120" stroke="#9fa8da" stroke-width="3"/><rect x="160" y="120" width="20" height="120" fill="#78909c"/></g>`;
   s+=`<g transform="translate(320,360)"><circle r="44" fill="#fff" stroke="#1b1414" stroke-width="5"/><text y="16" text-anchor="middle" font-size="48">🔌</text><line x1="-30" y1="-30" x2="30" y2="30" stroke="#E53935" stroke-width="9"/></g>`;
   if(t>_C(11).t0){const g=clamp((t-_C(11).t0)/0.5),dr=g*25;
     s+=`<g opacity="${g}"><rect x="760" y="560" width="14" height="190" fill="#558b2f"/>`+
       `<g transform="translate(767,600) rotate(${-40+dr})"><path d="M0 0 C40 -50 120 -40 150 0 C110 30 40 30 0 0Z" fill="#7cb342"/></g>`+
       `<g transform="translate(767,660) rotate(${200-dr})"><path d="M0 0 C40 -50 120 -40 150 0 C110 30 40 30 0 0Z" fill="#7cb342"/></g>`+
       `<path d="M720 750 h100 l-15 70 h-70Z" fill="#8d6e63"/>${pill(780,360,'FOTOSINTESIS BERHENTI','#2E7D32',28)}</g>`;}
   return s;},
 5:(t)=>{ // satu hari: belum beku, tapi cuaca kacau
   let s=sky('p5','#0b1020','#263238')+stars(40,53,.4,600);
   s+=earth(540,560,170,0.15);
   if(t>_C(13).t0){const g=clamp((t-_C(13).t0)/0.4);
     for(let i=0;i<3;i++){const x=330+i*200+Math.sin(t*2+i)*14,y=360+(i%2)*40;
       s+=`<g opacity="${g}"><ellipse cx="${x}" cy="${y}" rx="110" ry="54" fill="#546e7a"/><ellipse cx="${x+40}" cy="${y-30}" rx="70" ry="50" fill="#607d8b"/>`+
       (Math.sin(t*7+i*3)>0.6?`<path d="M${x} ${y+40} l-20 50 h24 l-20 60 l50 -80 h-26 l18 -30Z" fill="#ffd23f"/>`:'')+`</g>`;}
     s+=`<g opacity="${g}">${pill(540,800,'CUACA KACAU','#E53935',34)}</g>`;}
   else s+=pill(540,800,'24 JAM ≠ BUMI BEKU','#1565c0',32);
   return s;},
 6:(t)=>{ // penutup
   let s=`<rect width="1080" height="1920" fill="#06060f"/>`+stars(90,61,.8,1100)+deadSun(540,500,130);
   s+=`<circle cx="540" cy="500" r="${160+Math.sin(t*3)*6}" fill="none" stroke="#ffd23f" stroke-width="6" stroke-dasharray="16 14"/>`;
   for(let i=0;i<5;i++){const x=[150,900,820,210,960][i],y=[360,320,760,780,560][i]+Math.sin(t*2+i)*14;s+=`<text x="${x}" y="${y}" font-family="Poppins" font-weight="700" font-size="${56+i*6}" fill="#fff" opacity=".85" stroke="#1b1414" stroke-width="3">?</text>`;}
   return s;},
};
