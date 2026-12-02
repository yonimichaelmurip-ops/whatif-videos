// 2 Des 2026 — Pagi (SAINS): Bagaimana jika matahari menjadi dua kali lebih besar atau kuat?
window.VIDEO_CHUNKS=[
 {s:1,label:'MATAHARI MAKIN TERANG',txt:'Matahari kita sebenarnya<br>pelan-pelan makin <b>terang</b>,',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:1,label:'MATAHARI MAKIN TERANG',txt:'sekitar <b>10 persen</b><br>setiap satu miliar tahun.',pose:{hands:'chin',eyes:'open',mouth:'talk'}},
 {s:2,label:'2X LEBIH KUAT',txt:'Sekarang bayangin terangnya<br>langsung <b>dua kali lipat</b>.',pose:{hands:'panic',eyes:'wide',mouth:'talk'}},
 {s:2,label:'2X LEBIH KUAT',txt:'Bumi menerima<br><b>dua kali energi</b> dari biasanya.',pose:{hands:'point',eyes:'wide',mouth:'talk'}},
 {s:3,label:'SISI UNTUNG',txt:'Sisi <b>untungnya</b>,',pose:{hands:'shrug',eyes:'open',mouth:'talk'}},
 {s:3,label:'SISI UNTUNG',txt:'<b>panel surya</b> menghasilkan listrik<br>jauh lebih banyak.',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:4,label:'SISI KACAU',txt:'Sisi <b>kacaunya</b>,',pose:{hands:'down',eyes:'wide',mouth:'talk',brow:'worry'}},
 {s:4,label:'SISI KACAU',txt:'<b>gelombang panas</b><br>jadi hal biasa,',pose:{hands:'down',eyes:'wide',mouth:'talk',sweat:1,brow:'worry'}},
 {s:4,label:'SISI KACAU',txt:'<b>es di kutub</b> mencair,',pose:{hands:'point',eyes:'wide',mouth:'talk',sweat:1,brow:'worry'}},
 {s:4,label:'SISI KACAU',txt:'dan <b>permukaan laut</b> naik.',pose:{hands:'panic',eyes:'wide',mouth:'talk',sweat:1,brow:'worry'}},
 {s:5,label:'EFEK RUMAH KACA',txt:'Lautan <b>menguap</b> lebih cepat,',pose:{hands:'point',eyes:'open',mouth:'talk',sweat:1}},
 {s:5,label:'EFEK RUMAH KACA',txt:'dan uap air itu ikut<br><b>memerangkap panas</b>.',pose:{hands:'chin',eyes:'open',mouth:'talk',sweat:1}},
 {s:5,label:'EFEK RUMAH KACA',txt:'Ilmuwan menyebutnya efek rumah kaca<br><b>tak terkendali</b>,',pose:{hands:'chin',eyes:'open',mouth:'talk'}},
 {s:5,label:'EFEK RUMAH KACA',txt:'yang diduga pernah terjadi<br>di <b>Venus</b>.',pose:{hands:'point',eyes:'wide',mouth:'talk'}},
 {s:6,label:'TENANG DULU',txt:'<b>Untungnya</b>,',pose:{hands:'shrug',eyes:'open',mouth:'talk'}},
 {s:6,label:'TENANG DULU',txt:'perubahan sebesar itu butuh waktu<br><b>miliaran tahun</b>.',pose:{hands:'down',eyes:'open',mouth:'talk'}},
 {s:7,label:'KAMU TIM MANA?',txt:'Kamu pilih <b>tim untung</b><br>atau <b>tim kacau</b>?',pose:{hands:'shrug',eyes:'open',mouth:'talk',cta:1}},
];
const _C=i=>window.VIDEO_CHUNKS[i];
function sky(id,a,b){return `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#${id})"/>`;}
function pill(x,y,txt,bg='#E53935',fs=32){const w=txt.length*fs*0.62+56;return `<rect x="${x-w/2}" y="${y-fs*0.95}" width="${w}" height="${fs*1.75}" rx="${fs*0.87}" fill="${bg}"/><text x="${x}" y="${y+fs*0.22}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="${fs}" fill="#fff">${txt}</text>`;}
window.VIDEO_SCENES={
 1:(t)=>{ // matahari makin terang pelan-pelan
   const u=clamp((t-_C(0).t0)/(_C(1).t1-_C(0).t0));
   let s=sky('p1','#0b1a3a','#1d3b6e')+stars(70,5,.7,1100);
   s+=yellowSun(540,480,lerp(150,175,u),t,1);
   const bx=240,by=760,bw=600;
   s+=`<rect x="${bx}" y="${by}" width="${bw}" height="34" rx="17" fill="#13203d" stroke="#fff" stroke-width="4"/><rect x="${bx+4}" y="${by+4}" width="${(bw-8)*lerp(0.5,0.55,u)}" height="26" rx="13" fill="#ffd23f"/>`;
   s+=`<text x="${bx}" y="${by-18}" font-family="Poppins" font-weight="700" font-size="28" fill="#fff">KECERAHAN MATAHARI</text>`;
   if(t>_C(1).t0) s+=`<g opacity="${clamp((t-_C(1).t0)/0.4)}">${pill(540,880-0,'+10% / 1 MILIAR TAHUN','#2E7D32',30)}</g>`;
   return s;},
 2:(t)=>{ // 2x lipat
   const g=ease(clamp((t-_C(2).t0)/1.4));
   let s=sky('p2',mix('#1d3b6e','#7a2a10',g),mix('#2a4d86','#e0702a',g))+stars(40,9,1-g,1000);
   s+=yellowSun(380,430,lerp(150,250,g),t,1);
   s+=earth(870,640,70,0);
   if(t>_C(3).t0){const a=clamp((t-_C(3).t0)/0.5);for(let i=0;i<3;i++){const y=560+i*70,ph=((t*1.2+i*0.3)%1);
     s+=`<g opacity="${a}"><line x1="${600+ph*120}" y1="${y}" x2="${700+ph*120}" y2="${y+20}" stroke="#ffd23f" stroke-width="12" stroke-linecap="round"/></g>`;}
     s+=`<g opacity="${a}">${pill(870,780,'2x ENERGI','#E53935',34)}</g>`;}
   else s+=`<g opacity="${g}"><text x="380" y="${430+12}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="120" fill="#b3261e" opacity=".85">2x</text></g>`;
   return s;},
 3:(t)=>{ // panel surya untung
   const u=clamp((t-_C(5).t0)/(_C(5).t1-_C(5).t0));
   let s=sky('p3','#ffb347','#ffe0a0')+yellowSun(860,260,110,t,1);
   s+=`<rect x="0" y="780" width="1080" height="1140" fill="#7cb342"/>`;
   // rumah dengan panel surya
   s+=`<rect x="330" y="560" width="420" height="260" fill="#f3e3c3" stroke="#5d4037" stroke-width="6"/><path d="M300 570 L540 400 L780 570Z" fill="#8d4f2b"/>`;
   for(let i=0;i<4;i++) s+=`<g transform="translate(${400+i*80},${470-i*0}) skewX(-20)"><rect x="0" y="${30+Math.abs(1.5-i)*0}" width="70" height="60" fill="#1e3a8a" stroke="#cfd8ff" stroke-width="3"/><path d="M0 30 H70 M35 0 V60" stroke="#cfd8ff" stroke-width="2" transform="translate(0,30)"/></g>`;
   s+=`<rect x="500" y="700" width="80" height="120" fill="#5d4037"/><rect x="380" y="620" width="80" height="70" fill="#9ad3ff" stroke="#5d4037" stroke-width="5"/><rect x="620" y="620" width="80" height="70" fill="#9ad3ff" stroke="#5d4037" stroke-width="5"/>`;
   // baterai terisi
   const bx=820,by=560;s+=`<rect x="${bx}" y="${by}" width="120" height="200" rx="14" fill="#fff" stroke="#1b1414" stroke-width="7"/><rect x="${bx+40}" y="${by-18}" width="40" height="18" rx="5" fill="#1b1414"/>`;
   const lv=lerp(0.25,1,ease(u));s+=`<rect x="${bx+10}" y="${by+10+(1-lv)*180}" width="100" height="${lv*180}" rx="8" fill="#43a047"/><text x="${bx+60}" y="${by+120}" text-anchor="middle" font-size="70" fill="#ffd23f" stroke="#1b1414" stroke-width="3">⚡</text>`;
   return s;},
 4:(t)=>{ // kacau: gelombang panas, es mencair, laut naik
   const c7=_C(7),c8=_C(8),c9=_C(9);
   let s=sky('p4','#b71c1c','#ff8a50')+yellowSun(540,300,150,t,1);
   for(let i=0;i<5;i++){const y=560+i*40;s+=`<path d="M${120} ${y} q40 ${-18+Math.sin(t*4+i)*6} 80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0" stroke="#fff" stroke-width="6" fill="none" opacity="${clamp((t-c7.t0)/0.4)*0.45}"/>`;}
   const melt=ease(clamp((t-c8.t0)/(c9.t1-c8.t0)));const sea=ease(clamp((t-c9.t0)/(c9.t1-c9.t0)));
   if(t>c8.t0-0.2){ // gunung es
     s+=`<path d="M${700} 820 L${760-0} ${lerp(640,760,melt)} L${830} ${lerp(600,740,melt)} L${900} ${lerp(680,780,melt)} L${960} 820Z" fill="#e8f6ff" stroke="#9cc9e8" stroke-width="5"/>`;
     for(let i=0;i<4;i++) s+=`<path d="M${770+i*50} ${780+((t*60+i*20)%50)} q-6 12 0 16 q6 -4 0 -16Z" fill="#4fc3f7" opacity="${melt}"/>`;
   }
   const sy=lerp(860,770,sea);
   s+=`<rect x="0" y="${sy}" width="1080" height="${1920-sy}" fill="#1565c0"/><path d="M0 ${sy} ${Array.from({length:14},(_,i)=>`q38 ${i%2?14:-14} 77 0`).join(' ')}" stroke="#90caf9" stroke-width="6" fill="none" transform="translate(${-((t*40)%77)},0)"/>`;
   if(t>c9.t0) s+=`<g opacity="${clamp((t-c9.t0)/0.3)}"><path d="M120 ${sy-30} v-90 m-22 22 l22 -22 l22 22" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/></g>`;
   return s;},
 5:(t)=>{ // penguapan + venus
   const c10=_C(10),c13=_C(13);const v=ease(clamp((t-c13.t0)/0.6));
   let s=sky('p5','#4a148c','#ef6c00');
   if(v<1){let g=`<rect x="0" y="900" width="1080" height="1020" fill="#1565c0"/>`;
     for(let i=0;i<10;i++){const x=120+i*90,ph=((t*0.8+rnd(i)*1)%1);g+=`<path d="M${x} ${880-ph*380} q-14 -20 0 -40 q14 -20 0 -40" stroke="#fff" stroke-width="7" fill="none" opacity="${(1-ph)*0.8}"/>`;}
     g+=`<path d="M120 330 q60 -80 140 -30 q60 -90 160 -20 q80 -60 160 10 q90 -40 150 30 q60 0 60 50 H120Z" fill="#cfd8dc" opacity=".95"/>`;
     if(t>_C(11).t0){for(let i=0;i<3;i++){const x=300+i*220,ph=((t*1.1+i*0.33)%1);g+=`<path d="M${x} ${420+ph*240} l30 -40 l30 40" stroke="#ff5252" stroke-width="10" fill="none" stroke-linecap="round" opacity="${1-ph}"/>`;}}
     s+=`<g opacity="${1-v}">${g}</g>`;}
   if(v>0){s+=`<g opacity="${v}"><circle cx="540" cy="520" r="${230*easeOutBack(v)}" fill="#e6b85c"/><circle cx="540" cy="520" r="${230*easeOutBack(v)}" fill="none" stroke="#c9902f" stroke-width="10"/><path d="M360 470 q180 -60 360 0 M340 560 q200 50 400 -10" stroke="#f3d58e" stroke-width="18" fill="none" opacity=".8"/>${pill(540,830,'VENUS ± 460°C','#E53935',34)}</g>`;}
   return s;},
 6:(t)=>{ // butuh miliaran tahun: jam pasir
   let s=sky('p6','#0d2b45','#20557a')+stars(60,77,.6,1000);
   const ux=540,uy=520,f=((t-_C(14).t0)*0.15)%1;
   s+=`<rect x="${ux-150}" y="${uy-250}" width="300" height="30" rx="10" fill="#8d6e63"/><rect x="${ux-150}" y="${uy+220}" width="300" height="30" rx="10" fill="#8d6e63"/>`;
   s+=`<path d="M${ux-120} ${uy-220} H${ux+120} Q${ux+110} ${uy-60} ${ux+12} ${uy} Q${ux+110} ${uy+60} ${ux+120} ${uy+220} H${ux-120} Q${ux-110} ${uy+60} ${ux-12} ${uy} Q${ux-110} ${uy-60} ${ux-120} ${uy-220}Z" fill="rgba(255,255,255,.18)" stroke="#fff" stroke-width="6"/>`;
   s+=`<path d="M${ux-100+f*60} ${uy-200+f*170} H${ux+100-f*60} L${ux+10} ${uy-10} H${ux-10}Z" fill="#ffd23f"/><path d="M${ux-100} ${uy+210} H${ux+100} L${ux+100-f*30} ${uy+200-f*110} Q${ux} ${uy+120-f*120} ${ux-100+f*30} ${uy+200-f*110}Z" fill="#ffd23f"/><line x1="${ux}" y1="${uy}" x2="${ux}" y2="${uy+200}" stroke="#ffd23f" stroke-width="4" stroke-dasharray="6 8" stroke-dashoffset="${-t*40}"/>`;
   if(t>_C(15).t0) s+=`<g opacity="${clamp((t-_C(15).t0)/0.4)}">${pill(540,850,'MILIARAN TAHUN','#2E7D32',36)}</g>`;
   return s;},
 7:(t)=>{ // pilih tim
   let s=sky('p7','#311b92','#e65100')+yellowSun(540,380,140,t,1);
   const a=easeOutBack(clamp((t-_C(16).t0)/0.5));
   s+=`<g transform="translate(300,700) scale(${a})"><rect x="-200" y="-70" width="400" height="140" rx="36" fill="#2E7D32" stroke="#fff" stroke-width="6"/><text x="0" y="16" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="44" fill="#fff">TIM UNTUNG 😎</text></g>`;
   s+=`<g transform="translate(780,700) scale(${a})"><rect x="-200" y="-70" width="400" height="140" rx="36" fill="#E53935" stroke="#fff" stroke-width="6"/><text x="0" y="16" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="44" fill="#fff">TIM KACAU 🔥</text></g>`;
   s+=`<text x="540" y="${720+Math.sin(t*3)*6}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="40" fill="#fff" stroke="#1b1414" stroke-width="3">VS</text>`;
   return s;},
};
