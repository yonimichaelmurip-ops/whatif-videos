// @style direct
// @style misteri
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
const ap=(t,i,d=0.5)=>clamp((t-C(i).t0+0.25)/d);
const _h=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x);};
// SILUET IKON di koordinat peta: bentuk hitam pekat + tepi bercahaya + halo (sama seperti Nemesis di video siang)
const ICON={
 person:'<circle cx="0" cy="-36" r="15"/><path d="M-22 -16 Q0 -24 22 -16 L26 30 L10 30 L8 50 L-8 50 L-10 30 L-26 30Z"/>',
 fish:'<path d="M-40 0 Q-10 -26 26 -8 L46 -24 L42 0 L46 24 L26 8 Q-10 26 -40 0Z"/>',
 leaf:'<path d="M0 -46 Q34 -10 0 46 Q-34 -10 0 -46Z"/>',
 panel:'<path d="M-44 -24 L44 -24 L34 22 L-34 22Z"/><rect x="-4" y="22" width="8" height="24"/>',
 farm:'<path d="M-46 30 h92 v8 h-92Z"/><path d="M-34 30 v-34 M-17 30 v-40 M0 30 v-36 M17 30 v-42 M34 30 v-34" stroke-width="6"/>',
 vent:'<path d="M-30 46 L-12 -30 Q0 -40 12 -30 L30 46Z"/>',
 cell:'<circle r="22"/>',
};
function icon(name,x,y,size,rim,c,op=1,squash=1){const X=MI.sx(x,c),Y=MI.sy(y,c),k=Math.max(0.15,size*c.z/100);
  return `<g opacity="${op}" transform="translate(${X} ${Y}) scale(${k} ${k*squash})"><g fill="${rim}" stroke="${rim}" stroke-width="10" opacity=".22" transform="scale(1.25)">${ICON[name]}</g><g fill="#010103" stroke="${rim}" stroke-width="3.5">${ICON[name]}</g></g>`;}
function line(x1,y1,x2,y2,col,c,p=1,dash='10 10'){if(p<=0) return '';const xe=lerp(x1,x2,p),ye=lerp(y1,y2,p);return `<line x1="${MI.sx(x1,c)}" y1="${MI.sy(y1,c)}" x2="${MI.sx(xe,c)}" y2="${MI.sy(ye,c)}" stroke="${col}" stroke-width="3" stroke-dasharray="${dash}" opacity=".8"/>`;}
function big(txt,col,op){return `<text x="540" y="${MI.VY+330}" text-anchor="middle" font-family="DejaVu Sans Mono,monospace" font-weight="700" font-size="64" fill="${col}" opacity="${op}">${txt}</text>`;}
const HX=1200,HY=200,PX=1250,PY=900,FX=1750,FY=650,BX=2250,BY=380,TX=550,TY=1050,VX2=2350,VY2=1500;
window.MAP={
 moment:2, // "justru makhluk paling kecil"
 themes:['api','nebula','laut','laut','laut','laut','keruh','samudra','samudra','ladang','palung','palung','nebula'],
 cams:[[0,0,1.35],[HX,HY,1.5],[PX,PY,2.6],[PX,PY,2.2],[PX,PY,3.2],[PX,PY,1.6],[PX,PY,1.6],[FX,FY,1.6],[1700,450,0.55],[TX,TY,1.5],[VX2,VY2,1.4],[1200,750,0.33],[1200,700,0.32]],
 draw(t,k,c){let s='';
  // matahari yang "berubah drastis": warna berdenyut emas <-> merah
  const w=k===0&&!DR.inLoop(t)?0.5+0.5*Math.sin(t*5):0;s+=MI.glow(0,0,70,w>0.5?'#ff6a4a':'#ffc94a',c,t);
  if(k===0) s+=MI.ring(0,0,70*c.z+30,'#ff5a4a',c,t)+MI.tag(0,0,'BERUBAH DRASTIS?','#ff5a4a',c,1,-150);
  // simpul-simpul peta (selalu ada, terlihat saat kamera mundur)
  const sick=k>=6?ease(clamp((t-C(6).t0)/1)):0;
  s+=icon('person',HX,HY,120,'#9fb7ff',c);
  for(let i=0;i<9;i++){const x=PX+(_h(i+5)-0.5)*90+Math.sin(t*1.5+i)*6,y=PY+(_h(i+15)-0.5)*70+Math.cos(t*1.3+i)*6;s+=MI.glow(x,y,6+_h(i)*4,sick>0.5?'#8a9a8f':'#7fe3a0',c,t,i);}
  s+=icon('fish',FX,FY,100,'#4dd0e1',c)+icon('fish',BX,BY,210,'#9fb7ff',c)+(k===9?'':icon('farm',TX,TY,150,'#ffc94a',c))+icon('vent',VX2,VY2,150,'#ff9e5e',c);
  // rantai makanan: garis antar simpul
  if(k>=7){s+=line(PX,PY,FX,FY,'#4dd0e1',c,k===7?ap(t,7,0.8):1)+line(FX,FY,BX,BY,'#9fb7ff',c,k===8?ap(t,8,0.5):(k>8?1:0))+line(BX,BY,HX+40,HY,'#ff5a4a',c,k===8?clamp(ap(t,8,1)*2-1):(k>8?1:0));}
  if(k===1) s+=MI.tag(HX,HY,'MANUSIA?','#9fb7ff',c,ap(t,1),-120);
  if(k===2) s+=MI.ring(PX,PY,70,'#7fe3a0',c,t)+MI.tag(PX,PY,'PALING KECIL','#7fe3a0',c,ap(t,2),-90);
  if(k===3) s+=MI.tag(PX,PY,'FITOPLANKTON','#7fe3a0',c,ap(t,3),-80);
  if(k===4){const X=MI.sx(PX-40,c),Y=MI.sy(PY+60,c);s+=`<path d="M${X} ${Y} h${40*c.z}" stroke="#7fe3a0" stroke-width="4"/>`+MI.tag(PX,PY,'MIKROSKOPIS','#7fe3a0',c,ap(t,4),-70);}
  if(k===5){for(let i=0;i<6;i++){const ph=((t-C(5).t0)*0.35+i/6)%1,x=PX-60+i*24,y=lerp(PY+20,PY-140,ph);s+=`<g opacity="${1-ph}">${MI.glow(x,y,4+ph*8,'#dfe9ff',c,t)}</g>`;}
    s+=MI.tag(PX,PY,'±50% OKSIGEN BUMI','#dfe9ff',c,ap(t,5),-100);}
  if(k===6) s+=`<rect width="1080" height="1920" fill="#3a0000" opacity="${0.22*sick}"/>`+MI.tag(PX,PY,'TERGANGGU','#ff5a4a',c,ap(t,6),-80);
  if(k===7) s+=MI.tag(FX,FY,'IKAN KECIL LAPAR','#4dd0e1',c,ap(t,7),-90);
  if(k===8) s+=MI.tag(BX,BY,'IKAN BESAR','#9fb7ff',c,ap(t,8),-130)+MI.tag(HX,HY,'LALU KITA','#ff5a4a',c,clamp(ap(t,8,1)*2-1),-120);
  if(k===9) s+=icon('farm',TX,TY,150,'#ff5a4a',c,1,1-0.35*ap(t,9,1.5))+MI.tag(TX,TY,'GAGAL PANEN','#ffc94a',c,ap(t,9),-110);
  if(k===10||k===11){for(let i=0;i<6;i++){const ph=((t*0.5)+i/6)%1;s+=`<g opacity="${(1-ph)*0.7}">${MI.glow(VX2+Math.sin(t*2+i)*10,VY2-60-ph*220,8+ph*14,'#ff9e5e',c,t)}</g>`;}
    if(k===10) s+=MI.tag(VX2,VY2,'CELAH PANAS LAUT DALAM','#ff9e5e',c,ap(t,10),-140);
    else{s+=line(40,20,VX2-40,VY2-60,'#ff5a4a',c,1,'6 12');const X=MI.sx((40+VX2)/2,c),Y=MI.sy((20+VY2)/2,c);
      s+=`<path d="M${X-22} ${Y-22} L${X+22} ${Y+22} M${X+22} ${Y-22} L${X-22} ${Y+22}" stroke="#ff5a4a" stroke-width="7" stroke-linecap="round"/>`+MI.tag(VX2,VY2,'TAK BUTUH MATAHARI','#ff9e5e',c,ap(t,11),-120);}}
  if(k===12) s+=big('TAG TEMANMU!','#ffc94a',ap(t,12));
  return s;}
};
window.VIDEO_SCENES=MISTERI_SCENES(6);
