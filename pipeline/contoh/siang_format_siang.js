// @style direct
// @style misteri
// 3 Des 2026 — Siang (MISTERI): Bagaimana jika matahari dulu punya kembaran yang hilang?
window.VIDEO_CHUNKS=[
 {s:1,label:'KEMBARAN MATAHARI?',txt:'Bagaimana jika matahari dulu<br>punya <b>kembaran</b>?',pose:{hands:'chin',eyes:'open',mouth:'talk'}},
 {s:1,label:'BINTANG BERKELOMPOK',txt:'Kebanyakan bintang<br>lahir <b>berkelompok</b>,',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:1,label:'BINTANG BERKELOMPOK',txt:'dan banyak yang hidup<br><b>berpasangan</b>.',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:2,label:'SAUDARA MATAHARI',txt:'Jadi sebagian ilmuwan<br>menduga matahari juga<br>lahir bersama<br><b>saudara-saudaranya</b>,',pose:{hands:'chin',eyes:'open',mouth:'talk'}},
 {s:2,label:'SAUDARA MATAHARI',txt:'lalu <b>terpisah</b><br>miliaran tahun lalu.',pose:{hands:'shrug',eyes:'open',mouth:'talk'}},
 {s:3,label:'TEORI NEMESIS',txt:'Ada juga teori<br>yang <b>lebih seram</b>:',pose:{hands:'down',eyes:'wide',mouth:'talk',brow:'worry'}},
 {s:3,label:'TEORI NEMESIS',txt:'bintang kembar tersembunyi<br>bernama <b>Nemesis</b>,',pose:{hands:'point',eyes:'wide',mouth:'talk'}},
 {s:3,label:'TEORI NEMESIS',txt:'yang konon melempar <b>komet</b><br>ke Bumi dan memicu<br><b>kepunahan massal</b>.',pose:{hands:'panic',eyes:'wide',mouth:'talk',sweat:1,brow:'worry'}},
 {s:4,label:'DICEK TELESKOP',txt:'Tapi survei teleskop<br>luar angkasa <b>WISE</b><br>tidak menemukan bintang<br>seperti itu di sekitar kita.',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:4,label:'DICEK TELESKOP',txt:'Jadi Nemesis kemungkinan<br>besar <b>tidak ada</b>.',pose:{hands:'shrug',eyes:'open',mouth:'talk'}},
 {s:5,label:'MASIH DI LUAR SANA',txt:'Tapi <b>saudara-saudara</b> matahari?',pose:{hands:'chin',eyes:'open',mouth:'talk'}},
 {s:5,label:'MASIH DI LUAR SANA',txt:'Mungkin <b>masih ada</b> di luar sana,',pose:{hands:'point',eyes:'wide',mouth:'talk'}},
 {s:5,label:'MASIH DI LUAR SANA',txt:'tersebar di <b>galaksi</b>.',pose:{hands:'point',eyes:'open',mouth:'talk'}},
 {s:6,label:'MENURUTMU?',txt:'Kamu percaya <b>teori yang mana</b>?',pose:{hands:'shrug',eyes:'open',mouth:'talk',cta:1}},
];
const C=i=>window.VIDEO_CHUNKS[i];
const ap=(t,i,d=0.5)=>clamp((t-C(i).t0+0.25)/d);
const _h=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x);};
const SIB=[...Array(9)].map((_,i)=>({a:i/9*2*Math.PI+0.4,r:120+_h(i)*90,col:['#ffcc80','#90caf9','#ef9a9a','#fff59d'][i%4],far:[(_h(i+40)-0.5)*5200-1200,(_h(i+80)-0.5)*3000+600]}));
const NX=1500,NY=-700;
window.MAP={
 moment:6, // THE ONE MOMENT: "bernama Nemesis"
 themes:['nebula','nebula','nebula','matahari','matahari','api','api','api','dingin','dingin','nebula','nebula','nebula','angkasa'],
 cams:[[70,0,1.5],[0,0,0.8],[-420,180,1.6],[0,0,0.95],[0,0,0.42],[1050,-480,0.7],[NX,NY,1.25],[750,-350,0.38],[600,-250,0.2],[NX,NY,0.9],[-700,400,0.11],[-1300,700,0.075],[-1500,750,0.065],[750,-330,0.4]],
 draw(t,k,c){let s='';
  // matahari selalu ada di (0,0)
  s+=MI.glow(0,0,46,'#ffc94a',c,t)+(k>=10&&k<13?MI.tag(0,0,'MATAHARI','#ffc94a',c,1,-60):'');
  if(k===0){s+=`<circle cx="${MI.sx(170,c)}" cy="${MI.sy(0,c)}" r="${46*c.z}" fill="#010103" stroke="#9fb7ff" stroke-width="3" stroke-dasharray="12 10"/>`+
     `<text x="${MI.sx(170,c)}" y="${MI.sy(0,c)+26}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="80" fill="#9fb7ff">?</text>`+MI.tag(170,0,'KEMBARAN?','#9fb7ff',c,1,-110);}
  if(k===1||k===2){for(let i=0;i<16;i++){const g=ease(ap(t,1,0.9));const x=(rnd(i+3)-0.5)*620*g,y=(rnd(i+9)-0.5)*420*g;s+=MI.glow(x,y,10+rnd(i)*10,['#fff59d','#ffcc80','#90caf9','#ef9a9a'][i%4],c,t,i);}
     s+=MI.tag(0,-150,'GUGUS BINTANG','#9fb7ff',c,ap(t,1)*(k===1?1:0.4),-40);}
  if(k===2){const a=t*1.6;s+=MI.glow(-420+Math.cos(a)*70,180+Math.sin(a)*28,22,'#ffd54f',c,t)+MI.glow(-420-Math.cos(a)*70,180-Math.sin(a)*28,17,'#ff8a65',c,t,1)+MI.ring(-420,180,140,'#9fb7ff',c,t)+MI.tag(-420,180,'BERPASANGAN','#9fb7ff',c,ap(t,2),-130);}
  if(k===3||k===4){const sp=k===4?ease(clamp((t-C(4).t0)/(C(4).t1-C(4).t0))):0;
     for(const [i,b] of SIB.entries()){const R=lerp(b.r,b.r+900+rnd(i+7)*700,sp),x=Math.cos(b.a)*R,y=Math.sin(b.a)*R*0.7;
       if(sp>0) s+=`<line x1="${MI.sx(Math.cos(b.a)*b.r,c)}" y1="${MI.sy(Math.sin(b.a)*b.r*0.7,c)}" x2="${MI.sx(x,c)}" y2="${MI.sy(y,c)}" stroke="${b.col}" stroke-width="2" stroke-dasharray="6 8" opacity=".5"/>`;
       s+=MI.glow(x,y,14,b.col,c,t,i);}
     s+=k===3?MI.tag(0,0,'SAUDARA MATAHARI','#ffc94a',c,ap(t,3),-120):MI.tag(0,0,'TERPISAH','#ff9e5e',c,ap(t,4),-110);}
  // Nemesis: siluet bintang gelap
  if(k>=5&&k<=9||k===13){const op=k===9?1-ease(clamp((t-C(9).t0)/0.8))*0.85:(k===5?ap(t,5,1.2)*0.7:1);
     s+=MI.shadow(NX,NY,90,'#ff3b2f',c,op);
     if(k>=6&&k<9) s+=MI.tag(NX,NY,'NEMESIS?','#ff5a4a',c,k===6?ap(t,6):1,-150*Math.min(1,c.z*1.2)-40);}
  if(k===5){s+=`<rect width="1080" height="1920" fill="#3a0000" opacity="${0.25*ap(t,5,1)}"/>`;}
  if(k===7){s+=MI.glow(60,40,14,'#3d8bff',c,t)+MI.tag(60,40,'BUMI','#7fb2ff',c,1,60);
     for(let i=0;i<3;i++){const ph=((t-C(7).t0)*0.42+i*0.33)%1,x=lerp(NX-60,120,ph)+(i-1)*120,y=lerp(NY+60,40,ph)+(i-1)*80;const X=MI.sx(x,c),Y=MI.sy(y,c);
       s+=`<path d="M${X} ${Y} L${X+90} ${Y-56}" stroke="#b3e5fc" stroke-width="${10-i*2}" stroke-linecap="round" opacity="${0.8*(1-ph)+0.2}"/><circle cx="${X}" cy="${Y}" r="9" fill="#e1f5fe"/>`;}
     s+=MI.tag(750,-350,'KOMET → KEPUNAHAN?','#ff5a4a',c,ap(t,7),-200);}
  if(k===8){// pemindaian WISE: garis sapuan melintasi peta
     const u=((t-C(8).t0)*0.5)%1,Y=lerp(300,1350,u);
     s+=`<rect x="0" y="${Y-50}" width="1080" height="50" fill="#4dd0e1" opacity=".10"/><line x1="0" y1="${Y}" x2="1080" y2="${Y}" stroke="#4dd0e1" stroke-width="3" opacity=".8"/>`;
     s+=`<text x="540" y="345" text-anchor="middle" font-family="DejaVu Sans Mono,monospace" font-weight="700" font-size="30" fill="#4dd0e1">SURVEI WISE · MEMINDAI LANGIT</text>`;}
  if(k===9){const g=easeOutBack(clamp((t-C(9).t0-0.3)/0.5));const X=MI.sx(NX,c),Y=MI.sy(NY,c);
     s+=`<g transform="translate(${X} ${Y}) scale(${g})"><circle r="120" fill="none" stroke="#ff5a4a" stroke-width="4" stroke-dasharray="14 10"/><path d="M-70 -70 L70 70 M70 -70 L-70 70" stroke="#ff5a4a" stroke-width="14" stroke-linecap="round"/></g>`+MI.tag(NX,NY,'TIDAK DITEMUKAN','#ff5a4a',c,g,-170);}
  if(k>=10&&k<=12){for(const [i,b] of SIB.entries()){const op=k===10?0:(k===11?ap(t,11):1);
     s+=MI.ring(b.far[0],b.far[1],22,'#ffc94a',c,t+i,op);}
     if(k===12) s+=MI.tag(-1500,750,'TERSEBAR DI GALAKSI','#ffc94a',c,ap(t,12),-260);
     if(k===10) s+=MI.tag(0,0,'SAUDARA-SAUDARANYA?','#ffc94a',c,ap(t,10),-140);}
  if(k===13){const g=ease(ap(t,13,0.6));const fake={x:0,y:0,z:1};
     s+=`<rect width="1080" height="1920" fill="#04060c" opacity="${0.85*g}"/>`;
     s+=`<g opacity="${g}">`+MI.tag(-250,-20,'SAUDARA','#ffc94a',fake,1,125)+MI.glow(-250,-20,62,'#ffc94a',fake,t)+MI.glow(-250+Math.cos(t*1.5)*120,-20+Math.sin(t*1.5)*40,18,'#ffcc80',fake,t,2)
       +MI.tag(250,-20,'NEMESIS','#ff5a4a',fake,1,125)+MI.shadow(250,-20,70,'#ff3b2f',fake,1)
       +`<text x="540" y="${MI.VY-20+25}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="76" fill="#fff">VS</text></g>`;}
  return s;}
};
window.VIDEO_SCENES=MISTERI_SCENES(6);
