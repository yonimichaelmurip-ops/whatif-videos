// GAYA MISTERI (slot siang): latar gelap, peta bintang dengan kamera terbang, siluet.
// Butuh styles/direct.js (aturan DIRECTED). Naskah: "// @style direct" lalu "// @style misteri".
// THE LOOK: tinta #04060c, grid #18324a, HUD #5f87b5, hangat #ffc94a, bahaya #ff5a4a, dingin #4dd0e1/#9fb7ff. Siluet hitam pekat + tepi bercahaya.
// THE ONE MOMENT: window.MAP.moment = indeks potongan narasi puncak (mis. nama misteri disebut).
// Dipakai setelah window.VIDEO_CHUNKS didefinisikan. Naskah adegan cukup mengisi window.MAP = {cams, draw}.
//  - cams[i] = [x, y, zoom] posisi kamera di peta untuk potongan narasi ke-i (kamera terbang antar posisi)
//  - draw(t, k) = isi peta (koordinat peta) saat potongan aktif ke-k; hud(t,k) = isi layar (koordinat layar)
(function(){
// LAYAR PENUH: pusat pandang kamera di tengah layar; bukit siluet di belakang badan Uncle Yons
const VX=540, VY=720;               // titik tengah pandangan kamera di layar (di atas subtitle)
const HORIZON=1640;                 // garis siluet bukit
window.MI={VX,VY,HORIZON,
  k(t){if(DR.inLoop(t)) return 0;const C=window.VIDEO_CHUNKS;let k=0;for(let i=0;i<C.length;i++) if(t>=C[i].t0-0.35) k=i;return k;},
  cam(t){const C=window.VIDEO_CHUNKS,cams=window.MAP.cams;let a,b,u;
    if(DR.inLoop(t)){a=cams[C.length-1];b=cams[0];u=DR.ars((t-DR.loopStart())/1.5);}   // PERFECT LOOP: kembali ke bidikan pertama
    else{const k=MI.k(t);b=cams[k];a=cams[Math.max(0,k-1)];u=k===0?1:DR.ars((t-(C[k].t0-0.35))/1.5);} // ANTICIPATION->RELEASE->SETTLE
    const z=Math.exp(lerp(Math.log(a[2]),Math.log(b[2]),u));
    const env=Math.sin(Math.PI*clamp(t/TIMELINE.total));  // goyangan halus, nol di awal & akhir agar loop mulus
    return {x:lerp(a[0],b[0],u)+Math.sin(t*0.23)*14/z*env, y:lerp(a[1],b[1],u)+Math.cos(t*0.19)*10/z*env, z:z*(1+0.02*Math.sin(t*0.3)*env)};},
  // titik peta -> layar
  sx(x,c){return VX+(x-c.x)*c.z;}, sy(y,c){return VY+(y-c.y)*c.z;},
  grid(c){let s='';const step=c.z<0.35?1000:250;const x0=Math.floor((c.x-VX/c.z)/step)*step,x1=c.x+VX/c.z,y0=Math.floor((c.y-VY/c.z)/step)*step,y1=c.y+(1920-VY)/c.z;
    for(let x=x0;x<=x1;x+=step){const X=MI.sx(x,c);s+=`<line x1="${X}" y1="0" x2="${X}" y2="1920" stroke="${MI.T.grid}" stroke-width="${x%1000===0?2:1}" opacity=".55"/>`;}
    for(let y=y0;y<=y1;y+=step){const Y=MI.sy(y,c);s+=`<line x1="0" y1="${Y}" x2="1080" y2="${Y}" stroke="${MI.T.grid}" stroke-width="${y%1000===0?2:1}" opacity=".55"/>`;}
    return s;},
  field(c,t,pc){let s='';// bintang latar; SMEAR FRAME: saat kamera melesat, bintang jadi garis searah gerak
    for(let i=0;i<520;i++){const x=(rnd(i+11)-0.5)*9000,y=(rnd(i+611)-0.5)*9000;const X=MI.sx(x,c),Y=MI.sy(y,c);
      if(X<-10||X>1090||Y<-10||Y>HORIZON+40) continue;const r=0.8+rnd(i+33)*2.2,op=0.35+0.5*rnd(i+5)*(0.7+0.3*Math.sin(t*2+i));
      const Xp=pc?MI.sx(x,pc):X,Yp=pc?MI.sy(y,pc):Y,d=Math.hypot(X-Xp,Y-Yp);
      s+=d>5?`<line x1="${X}" y1="${Y}" x2="${X+(Xp-X)*2.5}" y2="${Y+(Yp-Y)*2.5}" stroke="#dfe9ff" stroke-width="${r*1.6}" stroke-linecap="round" opacity="${op}"/>`
            :`<circle cx="${X}" cy="${Y}" r="${r}" fill="#dfe9ff" opacity="${op}"/>`;}
    return s;},
  galaxy(c,t){const op=clamp((0.32-c.z)/0.18);if(op<=0) return '';let s=`<g opacity="${op}">`;const gx=-2600,gy=1300;
    for(let arm=0;arm<3;arm++)for(let i=0;i<110;i++){const u=i/110,a=t*0.02+arm*2.094+u*5.0,R=150+u*3600;
      const x=gx+Math.cos(a)*R+(rnd(i+arm*200)-0.5)*260,y=gy+Math.sin(a)*R*0.62+(rnd(i+arm*300)-0.5)*200;
      s+=`<circle cx="${MI.sx(x,c)}" cy="${MI.sy(y,c)}" r="${(3+rnd(i+arm*90)*5)}" fill="${['#9fb7ff','#c9b6ff','#ffe2a8'][i%3]}" opacity="${0.25+0.5*(1-u)}"/>`;}
    s+=`<circle cx="${MI.sx(gx,c)}" cy="${MI.sy(gy,c)}" r="${600*c.z}" fill="#b7a6ff" opacity=".12"/><circle cx="${MI.sx(gx,c)}" cy="${MI.sy(gy,c)}" r="${250*c.z}" fill="#fff3d6" opacity=".25"/>`;
    return s+'</g>';},
  // bintang bercahaya (berwarna) di koordinat peta
  glow(x,y,r,col,c,t,ph=0){const X=MI.sx(x,c),Y=MI.sy(y,c),R=Math.max(3,r*c.z)*(1+0.05*Math.sin(t*3+ph));
    return `<circle cx="${X}" cy="${Y}" r="${R*3.2}" fill="${col}" opacity=".10"/><circle cx="${X}" cy="${Y}" r="${R*1.7}" fill="${col}" opacity=".22"/><circle cx="${X}" cy="${Y}" r="${R}" fill="${col}"/><circle cx="${X-R*.3}" cy="${Y-R*.3}" r="${R*.35}" fill="#fff" opacity=".6"/>`;},
  // siluet: benda hitam pekat dengan tepi bercahaya tipis
  shadow(x,y,r,rim,c,op=1){const X=MI.sx(x,c),Y=MI.sy(y,c),R=Math.max(4,r*c.z);
    return `<g opacity="${op}"><circle cx="${X}" cy="${Y}" r="${R*1.25}" fill="${rim}" opacity=".18"/><circle cx="${X}" cy="${Y}" r="${R+3}" fill="${rim}" opacity=".9"/><circle cx="${X-2}" cy="${Y+3}" r="${R}" fill="#010103"/></g>`;},
  tag(x,y,txt,col,c,op=1,dy=-70){const X=MI.sx(x,c),Y=MI.sy(y,c)+dy;const w=txt.length*17+44;
    return `<g opacity="${op}"><line x1="${MI.sx(x,c)}" y1="${MI.sy(y,c)-10}" x2="${X}" y2="${Y+20}" stroke="${col}" stroke-width="2"/><rect x="${X-w/2}" y="${Y-22}" width="${w}" height="44" rx="6" fill="#05070d" stroke="${col}" stroke-width="2"/><text x="${X}" y="${Y+9}" text-anchor="middle" font-family="DejaVu Sans Mono,monospace" font-weight="700" font-size="26" fill="${col}">${txt}</text></g>`;},
  ring(x,y,r,col,c,t,op=1){const X=MI.sx(x,c),Y=MI.sy(y,c),R=r+6*Math.sin(t*4);
    return `<g opacity="${op}"><circle cx="${X}" cy="${Y}" r="${R}" fill="none" stroke="${col}" stroke-width="3" stroke-dasharray="10 8"/><path d="M${X-R-14} ${Y}h18M${X+R-4} ${Y}h18M${X} ${Y-R-14}v18M${X} ${Y+R-4}v18" stroke="${col}" stroke-width="3"/></g>`;},
  hills(c,t){// siluet bukit + observatorium + orang kecil memandang langit (paralaks pelan mengikuti kamera)
    const px=-(c.x*0.02)%200;let s='';
    s+=`<path d="M${-60+px} ${HORIZON+40} Q 180 ${HORIZON-40} 380 ${HORIZON+10} T 760 ${HORIZON-10} T 1160 ${HORIZON+20} L1160 1920 L-60 1920Z" fill="${MI.T.h1}"/>`;
    s+=`<path d="M-60 ${HORIZON+80} Q 260 ${HORIZON+10} 520 ${HORIZON+70} T 1140 ${HORIZON+40} L1140 1920 L-60 1920Z" fill="${MI.T.h2}"/>`;
    // observatorium
    const ox=830+px*0.5,oy=HORIZON+14;
    s+=`<path d="M${ox-70} ${oy} v-60 a70 70 0 0 1 140 0 v60Z" fill="${MI.T.h2}"/><rect x="${ox-12}" y="${oy-132}" width="24" height="60" fill="${MI.T.h1}" transform="rotate(-25 ${ox} ${oy-75})"/>`;
    s+=`<path d="M${ox-70} ${oy-60} a70 70 0 0 1 140 0" fill="none" stroke="#2b4a73" stroke-width="2" opacity=".7"/>`;
    // orang kecil
    const hx=250+px*0.3,hy=HORIZON+18;
    s+=`<g fill="${MI.T.h2}"><circle cx="${hx}" cy="${hy-62}" r="11"/><path d="M${hx-10} ${hy-50} h20 l4 40 h-8 l-2 28 h-8 l-2 -28 h-8z"/></g>`;
    return s;},
  frame(svgInner,c,t,pc,tr){// latar + peta + konten + siluet + vignette
    let s=DR.wrap(MI.grid(c)+MI.galaxy(c,t)+MI.field(c,t,pc)+svgInner,tr==null?t:tr,window.MAP.moment,VX,VY,'#ffd9d0');
    s=`<defs><linearGradient id="thbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${MI.T.top}"/><stop offset="1" stop-color="${MI.T.bot}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#thbg)"/>`+s+DR.spotlight(VX,VY,820,0.45,'mspot');
    s+=`<defs><radialGradient id="vig" cx="50%" cy="24%" r="75%"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".85"/></radialGradient>
       <linearGradient id="fog" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${MI.T.fog}" stop-opacity="0"/><stop offset="1" stop-color="${MI.T.fog}" stop-opacity=".55"/></linearGradient></defs>`;
    s+=`<rect y="${HORIZON-260}" width="1080" height="300" fill="url(#fog)"/>`+MI.hills(c,t)+`<rect width="1080" height="1920" fill="url(#vig)"/>`;
    // HUD: koordinat kamera, sudut bidik
    const ra=((c.x/40+14.5)%24+24)%24,dec=-62-c.y/50;
    s+=`<text x="40" y="275" font-family="DejaVu Sans Mono,monospace" font-size="24" fill="#5f87b5">RA ${Math.floor(ra)}h ${String(Math.floor((ra%1)*60)).padStart(2,'0')}m · DEC ${dec.toFixed(1)}°</text>`;
    s+=`<text x="1040" y="275" text-anchor="end" font-family="DejaVu Sans Mono,monospace" font-size="24" fill="#5f87b5">ZOOM ×${c.z.toFixed(2)}</text>`;
    const b=`stroke="#5f87b5" stroke-width="3" fill="none" opacity=".8"`;
    s+=`<path d="M40 320 v-30 h30 M1040 320 v-30 h-30 M40 1260 v30 h30 M1040 1260 v30 h-30" ${b}/>`;
    return s;},
};

// WARNA MENGIKUTI ISI (keputusan user 3 Des 2026): format tetap, tapi latar/grid/bukit diberi warna gelap-dalam
// sesuai isi adegan. window.MAP.themes[i] = nama tema atau objek {top,bot,grid,fog,h1,h2} untuk potongan ke-i.
// Tanpa themes -> 'angkasa' (hitam-navy, seperti video siang 3 Des).
const TH={
  angkasa:{top:'#04060c',bot:'#04060c',grid:'#18324a',fog:'#0d2238',h1:'#06080f',h2:'#020306'},
  nebula: {top:'#120a26',bot:'#06040f',grid:'#2c2150',fog:'#2a1a4a',h1:'#0b0716',h2:'#040209'},
  matahari:{top:'#2c1306',bot:'#0f0703',grid:'#4d2a12',fog:'#5a2c0c',h1:'#160a04',h2:'#080402'},
  api:    {top:'#33100a',bot:'#120504',grid:'#5a2018',fog:'#6a2010',h1:'#170705',h2:'#080302'},
  malam:  {top:'#03050c',bot:'#020308',grid:'#121b30',fog:'#0a1428',h1:'#04060c',h2:'#010204'},
  dingin: {top:'#062633',bot:'#02111a',grid:'#0f4152',fog:'#0d3a4a',h1:'#041820',h2:'#020c10'},
  laut:   {top:'#03303a',bot:'#011820',grid:'#0b4c57',fog:'#0a4a55',h1:'#021c22',h2:'#010d11'},
  samudra:{top:'#06264a',bot:'#020f24',grid:'#123d6b',fog:'#0e3566',h1:'#04172e',h2:'#020a16'},
  hutan:  {top:'#0c2a18',bot:'#05140c',grid:'#1b4a2c',fog:'#184a2a',h1:'#071a0f',h2:'#030c07'},
  ladang: {top:'#2b240a',bot:'#121005',grid:'#4d4216',fog:'#4a3d12',h1:'#181405',h2:'#0a0802'},
  badai:  {top:'#1c1633',bot:'#0b0918',grid:'#352c5a',fog:'#322a55',h1:'#100c1f',h2:'#06050d'},
  keruh:  {top:'#1d2a22',bot:'#0c130f',grid:'#34473b',fog:'#33473a',h1:'#111a14',h2:'#070b09'},
  palung: {top:'#2a0a2e',bot:'#10041a',grid:'#4a1e52',fog:'#4a1a4e',h1:'#17061a',h2:'#09020c'},
};
window.MI_THEMES=TH;
const mixc=(a,b,u)=>{const h=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16));const A=h(a),B=h(b);u=Math.max(0,Math.min(1,u));return '#'+A.map((v,i)=>Math.round(v+(B[i]-v)*u).toString(16).padStart(2,'0')).join('');};
const thOf=x=>typeof x==='string'?(TH[x]||TH.angkasa):(x||TH.angkasa);
MI.th=(t)=>{const T=window.MAP.themes;if(!T) return TH.angkasa;const C=window.VIDEO_CHUNKS;let a,b,u;
  if(DR.inLoop(t)){a=thOf(T[C.length-1]);b=thOf(T[0]);u=ease(clamp((t-DR.loopStart())/1.2));}
  else{const k=MI.k(t);b=thOf(T[k]);a=thOf(T[Math.max(0,k-1)]);u=k===0?1:ease(clamp((t-(C[k].t0-0.35))/1.0));}
  const o={};for(const key in b) o[key]=mixc(a[key],b[key],u);return o;};
MI.T=TH.angkasa;
// semua adegan memakai peta yang sama, jadi peralihan antar adegan mulus (kamera terbang, bukan potong)
// ON TWOS: isi peta digambar ulang 15x/detik; kamera tetap halus 30 fps
window.MISTERI_SCENES=n=>{const o={};for(let i=1;i<=n;i++) o[i]=(t)=>{MI.T=MI.th(t);const c=MI.cam(t),pc=MI.cam(t-1/30),tq=DR.twos(t);const k=MI.k(t);return MI.frame(window.MAP.draw(tq,k,c),c,tq,pc,t);};return o;};
})();
