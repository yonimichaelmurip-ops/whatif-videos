// @style direct
// @style imajinasi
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
const C=i=>window.VIDEO_CHUNKS[i];
const ap=(t,i,d=0.5)=>Math.max(0,Math.min(1,(t-C(i).t0+0.2)/d));
const pop=(t,i,d=0.5)=>easeOutBack(ap(t,i,d));
window.ART={
 moment:2, // THE ONE MOMENT: "justru makhluk paling kecil"
 bg:[['#ffb35c','#ff3d7f'],['#ffc46b','#ff6f61'],['#b39bff','#6c5ce7'],['#5ff2cf','#1fa2ff'],['#5ff2cf','#1fa2ff'],['#7ef7d8','#18b6ff'],
     ['#9fb3b0','#5b7c8a'],['#58c4ff','#2b5bff'],['#58c4ff','#3a2bff'],['#ffe45c','#ff9f43'],['#b14bff','#4a00e0'],['#b14bff','#4a00e0'],['#ff5fa2','#ffb72b']],
 hero:[
  {shape:'sun',to:'wild',col:'#ffd23f',col2:'#ff4fa3',x:540,y:520,R:250,face:'panic'},
  {shape:'wild',col:'#ff4fa3',x:880,y:330,R:85,face:'panic'},
  {shape:'wild',col:'#ff4fa3',x:900,y:320,R:60,face:'panic'},
  {shape:'diatom',col:'#7dff9b',x:540,y:520,R:210,face:'happy'},
  {shape:'blob',col:'#9cff6b',x:540,y:520,R:240,face:'happy'},
  {shape:'blob',col:'#7dff9b',x:330,y:560,R:130,face:'happy'},
  {shape:'sick',col:'#a8b5a2',x:540,y:520,R:170,face:'sad'},
  {shape:'fish',col:'#ffa94d',x:540,y:520,R:150,face:'sad'},
  {shape:'fish',col:'#7b5cff',x:470,y:500,R:330,face:'panic'},
  {shape:'wild',col:'#ff6b6b',x:880,y:330,R:80,face:'panic'},
  {shape:'blob',col:'#00f5d4',x:760,y:400,R:110,face:'happy'},
  {shape:'blob',col:'#00f5d4',x:860,y:440,R:100,face:'happy'},
  {shape:'star',col:'#ffd23f',x:540,y:520,R:230,face:'panic'},
 ],
 draw(t,k,h){let s='';const S=IM.sticker;
  if(k===0&&!DR.inLoop(t)){const g=ap(t,0,1.2);for(let i=0;i<3;i++){const r=270+i*80+((t*120)%80);s+=`<circle cx="540" cy="520" r="${r}" fill="none" stroke="#fff" stroke-width="${10-i*3}" opacity="${0.5*(1-i/3)*g}"/>`;}}
  if(k===1||k===2){const sh=k===1?pop(t,1,0.6):1-ease(Math.min(1,(t-C(2).t0)/0.9))*0.93;const x=k===1?400:lerp(400,170,1-sh);
     s+=IM.person(x,800,560*sh,'#2d98da',k===1?'open':'panic',t);
     if(k===1) s+=S(x+220,330,'MANUSIA?','#2d98da',44,-6,pop(t,1));
     if(k===2){const g=pop(t,2,0.6);s+=`<g transform="translate(620 520) scale(${g})"><circle r="200" fill="#e9fff4" stroke="${IM.INK}" stroke-width="12"/><rect x="130" y="130" width="60" height="170" rx="20" fill="#ff7a59" stroke="${IM.INK}" stroke-width="8" transform="rotate(-45 160 215)"/>`+
       `<path d="${IM.path(0,0,46,()=>1,(a,tt)=>0.82+0.16*Math.cos(8*a+tt),1,t)}" fill="#7dff9b" stroke="${IM.INK}" stroke-width="5"/>`+IM.face(0,0,46,'happy',t)+`</g>`+S(620,250,'PALING KECIL!','#ff3d7f',38,4,g);}}
  if(k>=3&&k<=5){const g=pop(t,3,0.7);s+=`<circle cx="540" cy="520" r="${330*g}" fill="#e9fff8" opacity=".35" stroke="#fff" stroke-width="16"/>`;
     for(let i=0;i<7;i++){const a=t*0.5+i*0.9,R=280+20*Math.sin(t+i),x=540+Math.cos(a)*R*0.9,y=520+Math.sin(a)*R*0.75;
       s+=`<path d="${IM.path(x,y,22+rnd(i)*14,(a2,tt)=>0.8+0.18*Math.cos(6*a2+tt),(a2,tt)=>1+0.15*Math.sin(3*a2+tt*2),(Math.sin(t*1.5+i)+1)/2,t)}" fill="${['#7dff9b','#c6ff6b','#6bffd8'][i%3]}" stroke="${IM.INK}" stroke-width="4" opacity="${g}"/>`;}
     if(k===3) s+=S(540,765,'FITOPLANKTON','#00b894',46,-3,pop(t,3));
     if(k===4) s+=S(540,765,'MIKROSKOPIS','#00b894',46,3,pop(t,4))+S(830,280,'×1.000','#ff3d7f',40,8,pop(t,4,0.4));
     if(k===5){for(let i=0;i<6;i++){const ph=((t-C(5).t0)*0.35+i/6)%1,x=500+i*90+Math.sin(t*2+i)*20,y=lerp(760,250,ph),r=lerp(25,70+i*6,ph);
        s+=`<g opacity="${(1-ph)*1.2}"><circle cx="${x}" cy="${y}" r="${r}" fill="#fff" fill-opacity=".35" stroke="#fff" stroke-width="5"/><text x="${x}" y="${y+r*0.35}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="${r*0.9}" fill="#fff">O₂</text></g>`;}
       s+=S(700,765,'½ OKSIGEN BUMI!','#ff3d7f',44,-4,pop(t,5));}}
  if(k===6){s+=S(540,765,'TERGANGGU...','#57606f',46,-3,pop(t,6));for(let i=0;i<5;i++){const y=380+i*70;s+=`<path d="M${300+i*120} ${y} l20 30 l-15 10 l25 35" stroke="#2f3542" stroke-width="6" fill="none" opacity="${ap(t,6)*0.6}"/>`;}}
  if(k===7){s+=S(540,765,'LAPAR!','#ff7f50',50,4,pop(t,7));for(let i=0;i<3;i++) s+=`<path d="M${750+i*30} ${430+i*40} q20 -15 40 0 t40 0" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" opacity="${0.5+0.5*Math.sin(t*6+i)}"/>`;}
  if(k===8){const g=pop(t,8,0.5);s+=S(300,260,'IKAN BESAR','#7b5cff',38,-6,g);}
  if(k===9){const dro=ease(ap(t,9,2.2));s+=`<rect y="640" width="1080" height="1400" fill="#c8a04a"/><path d="M0 640 Q 270 610 540 640 T 1080 640" fill="#b08a3a"/>`;
     for(let i=0;i<9;i++){const x=80+i*115,lean=dro*(40+rnd(i)*30),col=IM.mixc('#4cd137','#a0702a',dro);
       s+=`<path d="M${x} 760 Q ${x} 620 ${x+lean} ${560+dro*90}" stroke="${IM.INK}" stroke-width="14" fill="none"/><path d="M${x} 760 Q ${x} 620 ${x+lean} ${560+dro*90}" stroke="${col}" stroke-width="8" fill="none"/>`+
          `<ellipse cx="${x+lean}" cy="${545+dro*95}" rx="20" ry="42" fill="${IM.mixc('#ffd32a','#8d6e3f',dro)}" stroke="${IM.INK}" stroke-width="5" transform="rotate(${dro*60} ${x+lean} ${545+dro*95})"/>`;}
     s+=S(420,330,'GAGAL PANEN!','#e1b12c',46,-5,pop(t,9));
     s+=`<g transform="translate(210 470)"><ellipse rx="110" ry="22" fill="#f6c453" stroke="${IM.INK}" stroke-width="6"/><path d="M-60 0 Q-55 -70 0 -72 Q55 -70 60 0Z" fill="#f6c453" stroke="${IM.INK}" stroke-width="6"/><rect x="-58" y="-22" width="116" height="16" fill="#e84118"/></g>`;}
  if(k===10||k===11){// laut dalam neon: cerobong panas + cacing tabung
     for(let i=0;i<20;i++){const x=rnd(i+400)*1080,y=rnd(i+500)*800,r=3+rnd(i)*4;s+=`<circle cx="${x}" cy="${y}" r="${r}" fill="#9dfcff" opacity="${0.3+0.5*Math.sin(t*3+i)**2}"/>`;}
     s+=`<rect y="840" width="1080" height="1200" fill="#2a0f4d"/><path d="M0 850 Q 270 820 540 850 T 1080 845 L1080 900 L0 900Z" fill="#3d1a63"/><path d="M300 860 L360 520 Q390 480 420 520 L480 860Z" fill="#3d1a63" stroke="${IM.INK}" stroke-width="8"/><ellipse cx="390" cy="510" rx="44" ry="16" fill="#ff9f43" stroke="${IM.INK}" stroke-width="6"/>`;
     for(let i=0;i<8;i++){const ph=((t*0.6+i/8)%1);const r=20+ph*60;s+=`<circle cx="${390+Math.sin(t*2+i)*30*ph}" cy="${500-ph*330}" r="${r}" fill="#ff9f43" opacity="${0.45*(1-ph)}"/>`;}
     for(let i=0;i<6;i++){const x=540+i*55,sw=Math.sin(t*2+i)*18;s+=`<path d="M${x} 860 Q ${x+sw} 760 ${x+sw*1.4} ${700+i%2*30}" stroke="${IM.INK}" stroke-width="20" fill="none" stroke-linecap="round"/><path d="M${x} 860 Q ${x+sw} 760 ${x+sw*1.4} ${700+i%2*30}" stroke="#f5f6fa" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="${x+sw*1.4}" cy="${690+i%2*30}" r="18" fill="#ff3f6c" stroke="${IM.INK}" stroke-width="5"/>`;}
     if(k===10) s+=S(390,300,'CELAH PANAS LAUT DALAM','#7158e2',36,-4,pop(t,10));
     if(k===11){const g=pop(t,11);s+=`<g transform="translate(150 400) scale(${g})">`+`<circle r="70" fill="#ffd23f" stroke="${IM.INK}" stroke-width="7"/><path d="M-80 -80 L80 80" stroke="#ff3f34" stroke-width="18" stroke-linecap="round"/></g>`+S(520,300,'TAK BUTUH MATAHARI','#00b894',34,4,g);}}
  if(k===12){for(let i=0;i<5;i++){const a=t*1.2+i*1.256,x=540+Math.cos(a)*360,y=520+Math.sin(a)*230;s+=`<path d="${IM.path(x,y,52,()=>1,(a2,tt)=>1+0.12*Math.sin(5*a2+tt*6),0.7,t)}" fill="${['#ffd32a','#7bed9f','#70a1ff','#ff6b81','#eccc68'][i]}" stroke="${IM.INK}" stroke-width="6"/>`+IM.face(x,y,52,'panic',t+i);}}
  return s;},
 front(t,k,h){if(k===12){const g=pop(t,12);return `<text x="540" y="${560}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="${190*g}" fill="#fff" stroke="${IM.INK}" stroke-width="12" paint-order="stroke fill" opacity=".0">@</text>`+IM.sticker(540,770,'TAG TEMANMU!','#ff3d7f',48,-4,g);}
  if(k===8){let s='';const half=C(8).t0+(C(8).t1-C(8).t0)*0.35;if(t>half){const q=easeOutBack(Math.min(1,(t-half)/0.5));s+=`<g transform="translate(870 720) scale(${q})">`+IM.person(0,0,230,'#ff4757','panic',t)+`</g>`+IM.sticker(830,420,'LALU... KITA!','#ff4757',42,6,q);}return s;}
  if(k===0&&!DR.inLoop(t)) return IM.sticker(540,770,'BERUBAH DRASTIS!','#ff3d7f',48,-4,pop(t,0,0.6));return '';},
};
window.VIDEO_SCENES=IMAJINASI_SCENES(6);
