// 3 Des 2026 — Malam (IMAJINASI): Siapa yang paling terdampak jika matahari berubah drastis?
window.VIDEO_CHUNKS=[
 {s:1,label:'SIAPA PALING KENA?',txt:'Kalau matahari <b>berubah drastis</b>,',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:1,label:'SIAPA PALING KENA?',txt:'kamu mungkin mengira<br>yang paling menderita<br>adalah <b>manusia</b>.',pose:{hands:'chin',eyes:'open',mouth:'talk'}},
 {s:1,label:'SIAPA PALING KENA?',txt:'Padahal yang pertama kena<br>justru <b>makhluk paling kecil</b>.',pose:{hands:'shrug',eyes:'wide',mouth:'talk'}},
 {s:2,label:'FITOPLANKTON',txt:'<b>Fitoplankton</b>,',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:2,label:'FITOPLANKTON',txt:'tumbuhan <b>mikroskopis</b> di laut,',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:2,label:'FITOPLANKTON',txt:'menghasilkan sekitar<br><b>setengah oksigen</b> di Bumi<br>dan jadi dasar<br><b>rantai makanan</b> laut.',pose:{hands:'chin',eyes:'wide',mouth:'talk'}},
 {s:3,label:'RANTAI MAKANAN',txt:'Kalau mereka <b>terganggu</b>,',pose:{hands:'down',eyes:'open',mouth:'talk',brow:'worry'}},
 {s:3,label:'RANTAI MAKANAN',txt:'<b>ikan kecil</b> kelaparan,',pose:{hands:'point',eyes:'open',mouth:'talk',brow:'worry'}},
 {s:3,label:'RANTAI MAKANAN',txt:'lalu <b>ikan besar</b>,<br>lalu <b>kita</b>.',pose:{hands:'panic',eyes:'wide',mouth:'talk',sweat:1,brow:'worry'}},
 {s:4,label:'DI DARAT',txt:'Di darat, <b>petani</b> langsung<br>merasakannya lewat<br><b>gagal panen</b>.',pose:{hands:'shrug',eyes:'open',mouth:'talk',brow:'worry'}},
 {s:5,label:'PALING AMAN?',txt:'Sementara itu, hewan di sekitar <b>celah panas laut dalam</b><br>mungkin <b>paling aman</b>,',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:5,label:'PALING AMAN?',txt:'karena sumber makanannya<br><b>tidak bergantung</b> pada matahari.',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:6,label:'TAG TEMANMU!',txt:'<b>Tag teman</b> yang menurutmu<br>bakal <b>paling panik</b>!',pose:{hands:'point',eyes:'wide',mouth:'talk',cta:1}},
];
const _C=i=>window.VIDEO_CHUNKS[i];
function sky(id,a,b){return `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#${id})"/>`;}
function pill(x,y,txt,bg='#E53935',fs=32){const w=txt.length*fs*0.62+56;return `<rect x="${x-w/2}" y="${y-fs*0.95}" width="${w}" height="${fs*1.75}" rx="${fs*0.87}" fill="${bg}"/><text x="${x}" y="${y+fs*0.22}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="${fs}" fill="#fff">${txt}</text>`;}
function fish(x,y,sz,col,dir=1){return `<g transform="translate(${x},${y}) scale(${dir*sz},${sz})"><ellipse cx="0" cy="0" rx="60" ry="30" fill="${col}" stroke="#1b1414" stroke-width="4"/><path d="M-55 0 L-95 -28 L-95 28Z" fill="${col}" stroke="#1b1414" stroke-width="4"/><circle cx="32" cy="-8" r="7" fill="#1b1414"/></g>`;}
function plankton(x,y,r,t,i){const w=Math.sin(t*2+i)*6;return `<g transform="translate(${x+w},${y}) rotate(${i*40+t*20})"><circle r="${r}" fill="#66bb6a" opacity=".85"/><circle r="${r*0.45}" fill="#c5e1a5"/><path d="M${-r} 0 L${-r*1.6} ${-r*0.4} M${r} 0 L${r*1.6} ${r*0.4}" stroke="#a5d6a7" stroke-width="3"/></g>`;}
function icon(x,y,e,r=58,bg='#fff'){return `<circle cx="${x}" cy="${y}" r="${r}" fill="${bg}" stroke="#1b1414" stroke-width="5"/><text x="${x}" y="${y+r*0.36}" text-anchor="middle" font-size="${r}">${e}</text>`;}
window.VIDEO_SCENES={
 1:(t)=>{ // manusia? bukan — makhluk paling kecil
   let s=sky('n1','#1a0f2e','#4a148c')+stars(50,3,.5,700)+yellowSun(540,330,80,t,1);
   if(t<_C(2).t0){const g=clamp((t-_C(1).t0)/0.4);s+=`<g opacity="${t>_C(1).t0?g:0}">${icon(540,600,'🧍',110)}${pill(540,780,'MANUSIA?','#455a64',32)}</g>`;}
   else{const g=easeOutBack(clamp((t-_C(2).t0)/0.6));
     s+=`<g opacity=".35">${icon(300,600,'🧍',80)}</g><line x1="230" y1="530" x2="370" y2="670" stroke="#E53935" stroke-width="10"/>`;
     s+=`<g transform="translate(700,600) scale(${g})"><circle r="130" fill="#e3f2fd" stroke="#1b1414" stroke-width="7"/>`+plankton(-40,-20,22,t,1)+plankton(40,30,18,t,2)+plankton(10,-60,14,t,3)+`</g><rect x="790" y="700" width="30" height="110" rx="12" fill="#5d4037" transform="rotate(-40 805 755)"/>`;
     s+=pill(700,820,'MAKHLUK PALING KECIL','#2E7D32',28);}
   return s;},
 2:(t)=>{ // fitoplankton: setengah oksigen, dasar rantai makanan
   let s=sky('n2','#4fc3f7','#01579b');
   s+=`<path d="M0 300 Q135 280 270 300 T540 300 T810 300 T1080 300 V1920 H0Z" fill="#0277bd" opacity=".6"/>`;
   for(let i=0;i<18;i++) s+=plankton(80+rnd(i+1)*920,360+rnd(i+30)*440,12+rnd(i+60)*16,t,i);
   if(t>_C(5).t0){const g=clamp((t-_C(5).t0)/0.5);
     for(let i=0;i<8;i++){const ph=((t*0.4+rnd(i+90))%1),x=120+rnd(i+80)*840,y=lerp(780,280,ph);s+=`<g opacity="${g*(1-ph)}"><circle cx="${x}" cy="${y}" r="22" fill="#fff" opacity=".85"/><text x="${x}" y="${y+9}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="24" fill="#0277bd">O₂</text></g>`;}
     s+=`<g opacity="${g}">${pill(540,250,'± 50% OKSIGEN BUMI','#2E7D32',32)}</g>`;}
   else if(t>_C(4).t0) s+=pill(540,250,'TUMBUHAN MIKROSKOPIS','#2E7D32',30);
   return s;},
 3:(t)=>{ // rantai makanan runtuh
   let s=sky('n3','#0277bd','#002f6c');
   const steps=[_C(6).t0,_C(7).t0,_C(8).t0,lerp(_C(8).t0,_C(8).t1,0.55)];
   const dim=k=>t>steps[k]?0.35:1;
   const xs=[160,400,660,900];
   for(let i=0;i<3;i++) s+=`<path d="M${xs[i]+70} 560 L${xs[i+1]-80} 560" stroke="#fff" stroke-width="6" marker-end="url(#ar)"/>`;
   s=`<defs><marker id="ar" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#fff"/></marker></defs>`+s;
   s+=`<g opacity="${t>steps[0]?0.4:1}">`+plankton(160,540,26,t,1)+plankton(130,590,18,t,2)+plankton(190,600,16,t,3)+`</g>`;
   s+=`<g opacity="${dim(1)}">`+fish(400,560,0.7,'#ffb74d')+`</g>`;
   s+=`<g opacity="${dim(2)}">`+fish(660,560,1.15,'#4fc3f7')+`</g>`;
   s+=icon(900,560,'🧍',70);
   for(let k=0;k<4;k++){if(t>steps[k]){const x=k===0?160:xs[k];const g=easeOutBack(clamp((t-steps[k])/0.4));s+=`<g transform="translate(${x},420) scale(${g})"><circle r="34" fill="#E53935" stroke="#1b1414" stroke-width="4"/><text y="14" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="40" fill="#fff">!</text></g>`;}}
   s+=pill(540,300,'EFEK DOMINO','#E53935',32);
   return s;},
 4:(t)=>{ // petani gagal panen
   let s=sky('n4','#ffb74d','#ff7043')+yellowSun(860,320,70,t,1);
   s+=`<path d="M0 640 Q540 600 1080 640 V860 H0Z" fill="#8d6e63"/>`;
   const dr=ease(clamp((t-_C(9).t0)/(_C(9).t1-_C(9).t0)));
   for(let i=0;i<9;i++){const x=90+i*110,col=mix('#7cb342','#a1887f',dr),bend=dr*35*(i%2?1:-1);
     s+=`<path d="M${x} 760 Q${x+bend*0.3} 700 ${x+bend} ${640+dr*40}" stroke="${col}" stroke-width="10" fill="none" stroke-linecap="round"/><ellipse cx="${x+bend}" cy="${630+dr*40}" rx="14" ry="26" fill="${mix('#fbc02d','#6d4c41',dr)}"/>`;}
   s+=icon(260,470,'👨‍🌾',70);
   if(t>_C(9).t0){s+=`<g opacity="${clamp((t-_C(9).t0)/0.4)}">${pill(620,460,'GAGAL PANEN','#E53935',34)}</g>`;}
   return s;},
 5:(t)=>{ // celah panas laut dalam
   let s=sky('n5','#01203f','#000814');
   s+=`<path d="M0 760 Q300 700 540 760 T1080 740 V1920 H0Z" fill="#263238"/>`;
   s+=`<path d="M470 770 L500 600 L580 600 L610 770Z" fill="#37474f" stroke="#1b1414" stroke-width="4"/>`;
   for(let i=0;i<6;i++){const ph=((t*0.5+i/6)%1);s+=`<circle cx="${540+Math.sin(t*2+i)*24}" cy="${590-ph*300}" r="${30+ph*40}" fill="#546e7a" opacity="${0.6*(1-ph)}"/>`;}
   for(let i=0;i<7;i++){const x=380+i*55,h=50+rnd(i)*40;s+=`<rect x="${x}" y="${770-h}" width="14" height="${h}" fill="#eceff1"/><rect x="${x-3}" y="${770-h-16}" width="20" height="20" rx="8" fill="#E53935"/>`;}
   if(t>_C(10).t0) s+=fish(250,660,0.6,'#b39ddb')+`<g opacity="${clamp((t-_C(10).t0)/0.4)}">${pill(540,300,'CELAH PANAS LAUT DALAM','#1565c0',30)}</g>`;
   if(t>_C(11).t0){const g=clamp((t-_C(11).t0)/0.4);s+=`<g opacity="${g}"><circle cx="880" cy="440" r="70" fill="#fff" stroke="#1b1414" stroke-width="5"/>`+yellowSun(880,440,34,t,1)+`<line x1="830" y1="390" x2="930" y2="490" stroke="#E53935" stroke-width="10"/></g><g opacity="${g}">${pill(540,390,'TANPA MATAHARI','#2E7D32',28)}</g>`;}
   return s;},
 6:(t)=>{ // penutup: tag teman
   let s=`<rect width="1080" height="1920" fill="#1a0f2e"/>`+stars(70,61,.6,1100);
   const em=['😱','😨','🙀','😵'];
   for(let i=0;i<4;i++){const x=[220,860,300,800][i],y=[360,340,700,680][i]+Math.sin(t*3+i)*12;s+=icon(x,y,em[i],62);}
   s+=`<text x="540" y="580" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="120" fill="#ffd23f" stroke="#1b1414" stroke-width="5">@</text>`;
   return s;},
};
