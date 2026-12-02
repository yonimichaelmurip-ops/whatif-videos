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
const _C=i=>window.VIDEO_CHUNKS[i];
function pill(x,y,txt,bg='#E53935',fs=32){const w=txt.length*fs*0.62+56;return `<rect x="${x-w/2}" y="${y-fs*0.95}" width="${w}" height="${fs*1.75}" rx="${fs*0.87}" fill="${bg}"/><text x="${x}" y="${y+fs*0.22}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="${fs}" fill="#fff">${txt}</text>`;}
function star(x,y,r,col){return `<circle cx="${x}" cy="${y}" r="${r*1.9}" fill="${col}" opacity=".15"/><circle cx="${x}" cy="${y}" r="${r}" fill="${col}"/><circle cx="${x-r*0.3}" cy="${y-r*0.3}" r="${r*0.3}" fill="#fff" opacity=".5"/>`;}
function nebula(){return `<ellipse cx="540" cy="560" rx="460" ry="240" fill="#6a1b9a" opacity=".25"/><ellipse cx="480" cy="520" rx="300" ry="160" fill="#ad1457" opacity=".18"/>`;}
window.VIDEO_SCENES={
 1:(t)=>{ // kembaran? -> gugus -> pasangan bintang
   let s=`<rect width="1080" height="1920" fill="#08061a"/>`+stars(90,5,.8,1100)+nebula();
   if(t<_C(1).t0){s+=yellowSun(400,560,100,t,1);s+=`<circle cx="700" cy="560" r="100" fill="none" stroke="#fff" stroke-width="6" stroke-dasharray="16 12"/><text x="700" y="595" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="100" fill="#ffd23f" stroke="#1b1414" stroke-width="4">?</text>`;}
   else if(t<_C(2).t0){const g=easeOutBack(clamp((t-_C(1).t0)/0.6));for(let i=0;i<14;i++){const x=540+(rnd(i+3)-0.5)*560*g,y=560+(rnd(i+9)-0.5)*360*g;s+=star(x,y,14+rnd(i)*14,['#fff59d','#ffcc80','#90caf9','#ef9a9a'][i%4]);}s+=pill(540,300,'LAHIR BERKELOMPOK','#5e35b1',32);}
   else{const a=t*1.4;s+=`<ellipse cx="540" cy="560" rx="200" ry="70" fill="none" stroke="#90caf9" stroke-width="3" stroke-dasharray="10 8"/>`;
     s+=star(540+Math.cos(a)*200,560+Math.sin(a)*70,46,'#ffd54f')+star(540-Math.cos(a)*200,560-Math.sin(a)*70,38,'#ff8a65');s+=pill(540,300,'BINTANG BERPASANGAN','#1565c0',32);}
   return s;},
 2:(t)=>{ // matahari & saudara-saudaranya, lalu terpisah
   let s=`<rect width="1080" height="1920" fill="#08061a"/>`+stars(90,15,.8,1100)+nebula();
   const sp=ease(clamp((t-_C(4).t0)/(_C(4).t1-_C(4).t0)));
   for(let i=0;i<9;i++){const a=i/9*2*Math.PI+0.3,R=lerp(90+rnd(i)*50,520,sp);const x=540+Math.cos(a)*R,y=560+Math.sin(a)*R*0.55;
     s+=`<g opacity="${1-sp*0.5}">`+star(x,y,18+rnd(i+2)*10,['#ffcc80','#90caf9','#ef9a9a','#fff59d'][i%4])+`</g>`;}
   s+=yellowSun(540,560,60,t,1);
   s+=pill(540,300,sp>0.05?'TERPISAH MILIARAN TAHUN LALU':'SAUDARA-SAUDARA MATAHARI',sp>0.05?'#ef6c00':'#2E7D32',28);
   return s;},
 3:(t)=>{ // Nemesis: bintang gelap melempar komet
   let s=`<rect width="1080" height="1920" fill="#050208"/>`+stars(70,25,.6,1100);
   const g=ease(clamp((t-_C(6).t0)/0.7));
   s+=`<g opacity="${0.25+0.75*g}">`+redStar(820,360,70,1,t)+`</g>`;
   if(t>_C(6).t0) s+=`<g opacity="${g}">${pill(820,520,'NEMESIS?','#8e0000',34)}</g>`;
   s+=earth(230,700,80,0);
   if(t>_C(7).t0){for(let i=0;i<3;i++){const ph=((t-_C(7).t0)*0.45+i*0.33)%1,x=lerp(760,280,ph),y=lerp(420,680,ph)+(i-1)*40;
     s+=`<path d="M${x} ${y} L${x+130} ${y-60}" stroke="#b3e5fc" stroke-width="${14-i*3}" stroke-linecap="round" opacity="${0.6*(1-ph)+0.2}"/><circle cx="${x}" cy="${y}" r="16" fill="#e1f5fe"/>`;}
     s+=pill(540,300,'KOMET → KEPUNAHAN MASSAL','#E53935',30);}
   else if(t<_C(6).t0) s+=`<text x="540" y="420" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="120" fill="#ef5350" stroke="#1b1414" stroke-width="5">!!</text>`;
   return s;},
 4:(t)=>{ // survei WISE: tidak ditemukan
   let s=`<rect width="1080" height="1920" fill="#060a18"/>`+stars(90,35,.8,1100);
   const sw=(t*0.5)%1;
   s+=`<g transform="translate(220,560) rotate(-20)"><rect x="-70" y="-50" width="160" height="100" rx="12" fill="#cfd8dc" stroke="#1b1414" stroke-width="5"/><circle cx="90" cy="0" r="46" fill="#37474f" stroke="#1b1414" stroke-width="5"/><rect x="-130" y="-20" width="60" height="40" fill="#1e3a8a"/></g>`;
   s+=`<path d="M300 520 L1080 ${300+sw*80} L1080 ${700+sw*80} Z" fill="#80deea" opacity=".12"/>`;
   s+=pill(220,700,'WISE (NASA)','#1565c0',28);
   if(t>_C(9).t0){const g=easeOutBack(clamp((t-_C(9).t0)/0.5));s+=`<g transform="translate(780,420) scale(${g})">`+redStar(0,0,50,0.5,t)+`<line x1="-90" y1="-90" x2="90" y2="90" stroke="#E53935" stroke-width="16" stroke-linecap="round"/><line x1="90" y1="-90" x2="-90" y2="90" stroke="#E53935" stroke-width="16" stroke-linecap="round"/></g>`+pill(780,600,'TIDAK DITEMUKAN','#E53935',30);}
   else s+=`<text x="780" y="460" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="110" fill="#fff" opacity="${0.5+0.5*Math.sin(t*5)}">?</text>`;
   return s;},
 5:(t)=>{ // galaksi: saudara-saudara tersebar
   let s=`<rect width="1080" height="1920" fill="#05040f"/>`+stars(110,45,.8,1100);
   const rot=t*0.08;
   for(let arm=0;arm<2;arm++)for(let i=0;i<60;i++){const u=i/60,a=rot+arm*Math.PI+u*4.2,R=30+u*420;const x=540+Math.cos(a)*R,y=560+Math.sin(a)*R*0.5;
     s+=`<circle cx="${x}" cy="${y}" r="${2+rnd(i+arm*70)*4}" fill="${['#e1bee7','#bbdefb','#fff9c4'][i%3]}" opacity="${0.4+0.5*(1-u)}"/>`;}
   s+=`<circle cx="540" cy="560" r="50" fill="#fff8e1" opacity=".7"/>`;
   const sx=540+Math.cos(rot+2.2)*260,sy=560+Math.sin(rot+2.2)*130;
   s+=yellowSun(sx,sy,18,t,1);
   if(t>_C(11).t0){const g=clamp((t-_C(11).t0)/0.5);for(let i=0;i<5;i++){const a=rot+i*1.3+0.5,R=150+rnd(i+70)*260,x=540+Math.cos(a)*R,y=560+Math.sin(a)*R*0.5;
     s+=`<g opacity="${g}"><circle cx="${x}" cy="${y}" r="${20+Math.sin(t*4+i)*4}" fill="none" stroke="#ffd23f" stroke-width="5"/><circle cx="${x}" cy="${y}" r="7" fill="#ffcc80"/></g>`;}
     s+=`<g opacity="${g}">${pill(540,290,'SAUDARA MATAHARI?','#ef6c00',32)}</g>`;}
   return s;},
 6:(t)=>{ // penutup: dua teori
   let s=`<rect width="1080" height="1920" fill="#0b0716"/>`+stars(80,51,.7,1100);
   s+=yellowSun(300,520,90,t,1)+star(300+Math.cos(t)*150,520+Math.sin(t)*60,26,'#ffcc80')+pill(300,700,'SAUDARA','#2E7D32',30);
   s+=redStar(780,520,60,1,t)+pill(780,700,'NEMESIS','#8e0000',30);
   s+=`<text x="540" y="560" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="60" fill="#fff" stroke="#1b1414" stroke-width="3">VS</text>`;
   return s;},
};
