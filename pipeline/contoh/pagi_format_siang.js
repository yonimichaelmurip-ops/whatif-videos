// @style direct
// @style misteri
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
const EX=1300,EY=300;
window.MAP={
 moment:5, // "Bumi gelap gulita"
 themes:['matahari','matahari','nebula','matahari','nebula','malam','malam','malam','dingin','dingin','hutan','hutan','dingin','badai','matahari'],
 cams:[[60,0,1.35],[0,0,1.6],[650,150,0.5],[0,0,1.2],[650,150,0.55],[EX,EY,1.7],[EX,EY,0.85],[1300,0,0.45],[EX,EY,1.5],[EX,EY,1.9],[EX+180,EY-120,1.5],[EX-180,EY-120,1.5],[EX,EY,1.1],[EX,EY,0.95],[650,150,0.5]],
 draw(t,k,c){let s='';
  // MATAHARI: menyala sampai padam (k3), lalu siluet bertepi jingga
  const off=k<3?0:(k===3?ease(clamp((t-C(3).t0)/1.4)):1);
  if(off<1) s+=`<g opacity="${1-off}">`+MI.glow(0,0,70,'#ffc94a',c,t)+`</g>`;
  if(off>0) s+=MI.shadow(0,0,70,'#ff9e5e',c,off);
  if(k===0){s+=`<circle cx="${MI.sx(220,0)+0}" cy="0" r="0"/>`+`<circle cx="${MI.sx(210,c)}" cy="${MI.sy(0,c)}" r="${70*c.z}" fill="none" stroke="#9fb7ff" stroke-width="3" stroke-dasharray="12 10"/>`+MI.tag(210,0,'MENGHILANG? ✗','#9fb7ff',c,1,-120);}
  if(k===1) s+=MI.ring(0,0,70*c.z+30,'#ffc94a',c,t)+MI.tag(0,0,'MASIH ADA','#ffc94a',c,ap(t,1),-150);
  // BUMI + orbit
  const dkE=k<5?0:(k===5?ease(clamp((t-C(5).t0)/0.25)):1);
  if(k>=2){s+=`<ellipse cx="${MI.sx(0,c)}" cy="${MI.sy(0,c)}" rx="${1330*c.z}" ry="${520*c.z}" fill="none" stroke="#2b4a73" stroke-width="2" stroke-dasharray="8 10" transform="rotate(13 ${MI.sx(0,c)} ${MI.sy(0,c)})"/>`;
    if(dkE<1) s+=`<g opacity="${1-dkE}">`+MI.glow(EX,EY,34,'#4da3ff',c,t)+`</g>`;if(dkE>0) s+=MI.shadow(EX,EY,34,'#4da3ff',c,dkE);}
  if(k===2) s+=line(EX,EY,40,15,'#ff5a4a',c,ap(t,2,0.8),'4 0')+MI.tag(650,150,'GRAVITASI TETAP','#ff5a4a',c,ap(t,2),-60);
  if(k===3) s+=MI.tag(0,0,'PADAM · 24 JAM','#ff9e5e',c,ap(t,3),-150);
  if(k===4){const p=clamp((t-C(4).t0)/(C(4).t1-C(4).t0+0.3));const x=lerp(80,EX-40,p),y=lerp(18,EY-9,p);
    s+=line(80,18,EX-40,EY-9,'#2b4a73',c,1)+MI.glow(x,y,14,'#ffe9a8',c,t)+MI.tag(650,150,'8 MENIT 20 DETIK','#ffc94a',c,ap(t,4),-80);}
  if(k===5) s+=MI.tag(EX,EY,'GELAP GULITA','#4da3ff',c,ap(t,5),-110);
  if(k===6){for(let i=0;i<40;i++){const x=EX+(_h(i+3)-0.5)*1300,y=EY+(_h(i+9)-0.5)*900;s+=MI.glow(x,y,2.5+_h(i)*3,'#ffffff',c,t,i);}s+=MI.tag(EX,EY,'BINTANG TERLIHAT','#dfe9ff',c,ap(t,6),-150);}
  if(k===7){const f=1-ease(clamp((t-C(7).t0)/1.6));for(const [x,y,r,col,n] of [[EX+150,EY-90,12,'#d9dde6','BULAN'],[2100,-500,20,'#f0a35e','MARS'],[700,-450,18,'#e8d7a8','VENUS']]){
      if(f>0.02) s+=`<g opacity="${f}">`+MI.glow(x,y,r,col,c,t)+`</g>`;s+=MI.ring(x,y,26,'#9fb7ff',c,t,1-f)+MI.tag(x,y,n+' HILANG','#9fb7ff',c,1-f,-70);}}
  if(k===8){const temp=Math.round(15-12*clamp((t-C(8).t0)/1.2));s+=MI.tag(EX,EY,'SUHU '+temp+'°C ▼','#4dd0e1',c,ap(t,8),-120);}
  if(k===9) s+=MI.tag(EX-30,EY,'DARAT ▼ CEPAT','#ff9e5e',c,ap(t,9),-120)+MI.tag(EX+30,EY,'LAUT ▼ LAMBAT','#4dd0e1',c,ap(t,9,0.8),110);
  if(k===10) s+=icon('panel',EX+180,EY-120,100,'#4dd0e1',c,1-0.6*ap(t,10,1.5))+MI.tag(EX+180,EY-120,'PANEL SURYA · 0 W','#4dd0e1',c,ap(t,10),-90);
  if(k===11) s+=icon('leaf',EX-180,EY-120,100,'#7fe3a0',c,1-0.6*ap(t,11,1.5))+MI.tag(EX-180,EY-120,'FOTOSINTESIS ✗','#7fe3a0',c,ap(t,11),-90);
  if(k===12) s+=MI.tag(EX,EY,'BELUM BEKU','#4dd0e1',c,ap(t,12),-110);
  if(k===13){for(let i=0;i<5;i++){const a=t*1.1+i*1.25,R=(110+i*18)*c.z;const X=MI.sx(EX,c),Y=MI.sy(EY,c);
      s+=`<path d="M${X+Math.cos(a)*R} ${Y+Math.sin(a)*R} A${R} ${R} 0 0 1 ${X+Math.cos(a+1.1)*R} ${Y+Math.sin(a+1.1)*R}" fill="none" stroke="${i%2?'#4dd0e1':'#ff5a4a'}" stroke-width="5" stroke-linecap="round" opacity=".8"/>`;}
    s+=MI.tag(EX,EY,'CUACA KACAU','#ff5a4a',c,ap(t,13),-200);}
  if(k===14) s+=big('KAMU NGAPAIN?','#ffc94a',ap(t,14));
  return s;}
};
window.VIDEO_SCENES=MISTERI_SCENES(6);
