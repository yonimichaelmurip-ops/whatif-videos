// GAYA IMAJINASI (slot malam): warna cerah, objek berubah bentuk, skala dilebih-lebihkan.
// Butuh styles/direct.js (aturan DIRECTED). Naskah: "// @style direct" lalu "// @style imajinasi".
// THE LOOK: gradasi permen 2 warna per potongan (atas terang, bawah lebih dalam), garis tinta tebal #1b1414,
//           satu "hero" berwajah yang terus berubah bentuk, stiker miring berbayang. Latar statis (sinar tidak berputar).
// THE ONE MOMENT: window.ART.moment = indeks potongan narasi twist/puncak.
// Naskah cukup mengisi window.ART = {bg:[[atas,bawah],...], hero:[{shape,col,x,y,R,face},...], draw(t,k,h)}
//  - bg[i], hero[i] = keadaan untuk potongan narasi ke-i. Peralihan antar potongan selalu berupa MORPH (bentuk, warna, ukuran, posisi).
//  - draw(t,k,h) = elemen tambahan; h = keadaan hero saat ini (x,y,R) agar elemen lain bisa menempel.
(function(){
const N=72, INK='#1b1414';
const hx=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16));
const mixc=(a,b,u)=>{const A=hx(a),B=hx(b);return '#'+A.map((v,i)=>Math.round(v+(B[i]-v)*Math.max(0,Math.min(1,u))).toString(16).padStart(2,'0')).join('');};
const angd=(a,b)=>{let d=Math.abs(a-b)%(2*Math.PI);return d>Math.PI?2*Math.PI-d:d;};
const SH={
  circle:()=>1,
  sun:(a,t)=>0.84+0.28*Math.pow(Math.abs(Math.cos(6*a+t*0.6)),8),
  wild:(a,t)=>0.9+0.22*Math.sin(5*a+t*4)+0.12*Math.sin(9*a-t*6),       // matahari "berubah drastis"
  diatom:(a,t)=>0.82+0.16*Math.cos(8*a+t*0.8),
  blob:(a,t)=>1+0.12*Math.sin(3*a+t*1.6)+0.07*Math.sin(5*a-t*2.1),
  sick:(a,t)=>0.92+0.07*Math.sin(4*a+t*7)+0.05*Math.sin(11*a-t*9),
  fish:(a)=>{const e=1/Math.sqrt(Math.cos(a)**2/1.25**2+Math.sin(a)**2/0.6**2);const d=angd(a,Math.PI);
             return Math.max(e*0.92,0.55+1.05*Math.exp(-Math.pow((d-0.42)/0.18,2)))*(d<0.42?Math.max(0.55,d/0.42):1);},
  star:(a,t)=>0.6+0.4*Math.pow(Math.abs(Math.cos(2.5*a+t*0.5)),3),
};
window.IM={INK,mixc,
  k(t){if(DR.inLoop(t)) return 0;const C=window.VIDEO_CHUNKS;let k=0;for(let i=0;i<C.length;i++) if(t>=C[i].t0-0.25) k=i;return k;},
  // ANTICIPATION -> RELEASE -> SETTLE untuk setiap peralihan; di ekor video menuju keadaan awal (PERFECT LOOP)
  u(t,k,d=0.8){const C=window.VIDEO_CHUNKS;if(DR.inLoop(t)) return DR.ars((t-DR.loopStart())/d);return k===0?1:DR.ars((t-(C[k].t0-0.25))/d);},
  hero(t){const C=window.VIDEO_CHUNKS,k=IM.k(t),H=window.ART.hero,loop=DR.inLoop(t);
    const b0=loop?{...H[0],to:null,col2:null}:H[k],a0=loop?H[H.length-1]:H[Math.max(0,k-1)];
    const a={...a0,shape:a0.to||a0.shape,col:a0.col2||a0.col};let b=b0;const u=IM.u(t,k),uc=Math.min(1,Math.max(0,u));
    let A=a,B=b,mu=uc,col=mixc(a.col,b.col,uc);
    if(uc>=1&&b0.to){const p=ease(Math.min(1,Math.max(0,(t-C[k].t0)/Math.max(0.6,(C[k].t1-C[k].t0)))));A=b0;B={...b0,shape:b0.to};mu=p;col=mixc(b0.col,b0.col2||b0.col,p);}
    // anticipation: hero mengkerut sedikit sebelum melesat (u<0 = fase tarik mundur)
    const R=Math.max(4,lerp(a.R,b.R,Math.max(0,u)))*(u<0?1+u*1.6:1);
    return {k,a:A,b:B,u:mu,x:lerp(a.x,b.x,u),y:lerp(a.y,b.y,u),R,col,face:uc<0.5?a.face:b.face};},
  path(cx,cy,R,fa,fb,u,t,sy=1){let p=[];for(let i=0;i<N;i++){const a=i/N*2*Math.PI;const r=lerp(fa(a,t),fb(a,t),u)*R;p.push([cx+Math.cos(a)*r,cy+Math.sin(a)*r*sy]);}
    const m=i=>{const A=p[(i+N)%N],B=p[(i+1)%N];return [(A[0]+B[0])/2,(A[1]+B[1])/2];};
    let d=`M${m(-1)[0].toFixed(1)} ${m(-1)[1].toFixed(1)}`;for(let i=0;i<N;i++){const q=m(i);d+=` Q${p[i][0].toFixed(1)} ${p[i][1].toFixed(1)} ${q[0].toFixed(1)} ${q[1].toFixed(1)}`;}return d+'Z';},
  drawHero(t,h){const bob=Math.sin(t*2.2)*10;const y=h.y+bob,{x,R}=h;
    const d=IM.path(x,y,R,SH[h.a.shape],SH[h.b.shape],h.u,t);
    let s=`<path d="${d}" fill="${INK}" transform="translate(10 12)" opacity=".25"/><path d="${d}" fill="${h.col}" stroke="${INK}" stroke-width="${Math.max(4,Math.min(10,R/22))}" stroke-linejoin="round"/>`;
    s+=`<ellipse cx="${x-R*0.35}" cy="${y-R*0.38}" rx="${R*0.22}" ry="${R*0.12}" fill="#fff" opacity=".45" transform="rotate(-30 ${x-R*0.35} ${y-R*0.38})"/>`;
    if(h.face) s+=IM.face(x+(h.b.shape==='fish'&&h.u>0.5?R*0.45:0),y-R*0.05,R*(h.b.shape==='fish'&&h.u>0.5?0.55:1),h.face,t);
    return s;},
  face(x,y,R,mood,t){const e=R*0.16,dx=R*0.3,blink=(Math.sin(t*1.3)>0.985)?0.15:1;
    const pup=mood==='panic'?0.45:0.55,ey=y-R*0.12;let s='';
    for(const sx of [-1,1]) s+=`<ellipse cx="${x+sx*dx}" cy="${ey}" rx="${e}" ry="${e*1.15*blink}" fill="#fff" stroke="${INK}" stroke-width="${Math.max(2,R/45)}"/><circle cx="${x+sx*dx+e*0.15}" cy="${ey+e*0.15}" r="${e*pup}" fill="${INK}"/>`;
    const my=y+R*0.28,mw=R*0.28;
    if(mood==='happy') s+=`<path d="M${x-mw} ${my-R*0.05} Q${x} ${my+R*0.22} ${x+mw} ${my-R*0.05}" fill="none" stroke="${INK}" stroke-width="${Math.max(3,R/30)}" stroke-linecap="round"/>`;
    else if(mood==='sad') s+=`<path d="M${x-mw} ${my+R*0.1} Q${x} ${my-R*0.12} ${x+mw} ${my+R*0.1}" fill="none" stroke="${INK}" stroke-width="${Math.max(3,R/30)}" stroke-linecap="round"/>`;
    else s+=`<ellipse cx="${x}" cy="${my}" rx="${R*0.12}" ry="${R*0.16*(0.8+0.2*Math.sin(t*12))}" fill="${INK}"/>`;
    if(mood==='panic'||mood==='sad') s+=`<path d="M${x+R*0.62} ${y-R*0.5} q${R*0.08} ${R*0.14} 0 ${R*0.2} q-${R*0.08} -${R*0.06} 0 -${R*0.2}Z" fill="#7fd8ff" stroke="${INK}" stroke-width="2"/>`;
    return s;},
  bg(t){const k=IM.k(t),B=window.ART.bg,loop=DR.inLoop(t),b=B[k],a=loop?B[B.length-1]:B[Math.max(0,k-1)],u=Math.min(1,Math.max(0,IM.u(t,k,0.9)));
    const top=mixc(a[0],b[0],u),bot=mixc(a[1],b[1],u);
    let s=`<defs><linearGradient id="imbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${top}"/><stop offset=".5" stop-color="${bot}"/><stop offset="1" stop-color="${mixc(bot,'#120b2e',0.22)}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#imbg)"/>`;
    // sinar komik berputar pelan
    s+=`<g transform="translate(540 760) rotate(8)" opacity=".13">`;for(let i=0;i<16;i++) s+=`<path d="M0 0 L${Math.cos(i/16*6.283)*1400} ${Math.sin(i/16*6.283)*1400} L${Math.cos((i+0.5)/16*6.283)*1400} ${Math.sin((i+0.5)/16*6.283)*1400}Z" fill="#fff"/>`;s+='</g>';
    // konfeti melayang
    for(let i=0;i<26;i++){const x=(rnd(i+5)*1080+Math.sin(t*0.7+i)*30),y=((rnd(i+50)*1980+t*(25+rnd(i)*30))%1980)-60,r=8+rnd(i+9)*14,rot=t*60*(rnd(i+3)-0.5)+i*40;
      const col=['#ffffff','#fff3a0','#b8fff1','#ffd0f0'][i%4];
      s+=i%3===0?`<circle cx="${x}" cy="${y}" r="${r*0.6}" fill="${col}" opacity=".55"/>`:(i%3===1?`<rect x="${x-r/2}" y="${y-r/4}" width="${r}" height="${r/2}" rx="${r/4}" fill="${col}" opacity=".55" transform="rotate(${rot} ${x} ${y})"/>`:`<path d="M${x-r} ${y} q${r/2} -${r} ${r} 0 t${r} 0" fill="none" stroke="${col}" stroke-width="5" stroke-linecap="round" opacity=".55" transform="rotate(${rot} ${x} ${y})"/>`);}
    return s;},
  // label tebal miring ala stiker
  sticker(x,y,txt,bg,fs=40,rot=-4,g=1){const w=txt.length*fs*0.64+60;return `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${g})"><rect x="${-w/2+8}" y="${-fs*0.9+8}" width="${w}" height="${fs*1.8}" rx="${fs*0.5}" fill="${INK}"/><rect x="${-w/2}" y="${-fs*0.9}" width="${w}" height="${fs*1.8}" rx="${fs*0.5}" fill="${bg}" stroke="${INK}" stroke-width="5"/><text y="${fs*0.33}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="${fs}" fill="#fff" stroke="${INK}" stroke-width="6" paint-order="stroke fill">${txt}</text></g>`;},
  person(x,y,h,shirt='#2d98da',mood='open',t=0){const r=h*0.17;let s=`<g stroke="${INK}" stroke-width="${Math.max(2,h/60)}" stroke-linejoin="round">`;
    s+=`<rect x="${x-h*0.2}" y="${y-h*0.62}" width="${h*0.4}" height="${h*0.5}" rx="${h*0.16}" fill="${shirt}"/><rect x="${x-h*0.15}" y="${y-h*0.16}" width="${h*0.12}" height="${h*0.16}" rx="${h*0.04}" fill="#3d3d6b"/><rect x="${x+h*0.03}" y="${y-h*0.16}" width="${h*0.12}" height="${h*0.16}" rx="${h*0.04}" fill="#3d3d6b"/>`;
    s+=`<circle cx="${x}" cy="${y-h*0.62-r*0.9}" r="${r}" fill="#ffcf9e"/></g>`;
    return s+IM.face(x,y-h*0.62-r*0.9,r,mood,t);},
};
// SMEAR FRAME: jejak hero yang memanjang saat ia melesat/membesar cepat
IM.smear=(t,h,hp)=>{const d=Math.hypot(h.x-hp.x,h.y-hp.y),dr=Math.abs(h.R-hp.R);if(d<18&&dr<18) return '';
  let s='';for(let i=1;i<=2;i++){const f=i/3,x=lerp(h.x,hp.x,f*1.6),y=lerp(h.y,hp.y,f*1.6),R=lerp(h.R,hp.R,f*1.6);
    s+=`<path d="${IM.path(x,y,R,SH[h.a.shape],SH[h.b.shape],h.u,t)}" fill="${h.col}" opacity="${0.35-i*0.12}"/>`;}
  if(d>=18){const ang=Math.atan2(hp.y-h.y,hp.x-h.x);for(let i=-2;i<=2;i++){const ox=Math.cos(ang+Math.PI/2)*i*h.R*0.35,oy=Math.sin(ang+Math.PI/2)*i*h.R*0.35;
    s+=`<line x1="${h.x+ox+Math.cos(ang)*h.R}" y1="${h.y+oy+Math.sin(ang)*h.R}" x2="${h.x+ox+Math.cos(ang)*(h.R+d*2.2)}" y2="${h.y+oy+Math.sin(ang)*(h.R+d*2.2)}" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".6"/>`;}}
  return s;};
// LAYAR PENUH: naskah digambar di "zona desain" (x 0–1080, y 230–860) lalu diperbesar 1,3x ke y 290–1110,
// sehingga animasi mengisi layar dan latar tetap penuh sampai bawah (di belakang subtitle & Uncle Yons).
IM.ST={s:1.3,y0:230,Y0:290};
IM.map=(x,y)=>[540+(x-540)*IM.ST.s,IM.ST.Y0+(y-IM.ST.y0)*IM.ST.s];
IM.stage=svg=>`<g transform="translate(540 ${IM.ST.Y0}) scale(${IM.ST.s}) translate(-540 ${-IM.ST.y0})">${svg}</g>`;
// ON TWOS: semua gambar diperbarui 15x/detik; hentakan THE ONE MOMENT memakai waktu asli
window.IMAJINASI_SCENES=n=>{const o={};for(let i=1;i<=n;i++) o[i]=(t)=>{const tq=DR.twos(t),h=IM.hero(tq),hp=IM.hero(tq-1/15);
  let s=window.ART.draw(tq,h.k,h)+(h.R>6?IM.smear(tq,h,hp)+IM.drawHero(tq,h):'')+(window.ART.front?window.ART.front(tq,h.k,h):'');
  const [fx,fy]=IM.map(h.x,h.y);
  s=IM.bg(tq)+DR.wrap(IM.stage(s),t,window.ART.moment,fx,fy)+DR.spotlight(fx,fy,820,0.28,'ispot');  // WHERE THE EYE GOES: sorotan pada hero
  return s;};return o;};
})();
