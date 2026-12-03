// DIRECTED: 7 aturan arahan visual yang dipakai SEMUA gaya (misteri, imajinasi, sains).
// Muat paling awal dengan baris "// @style direct" di naskah, sebelum baris gaya lainnya.
//
// 1. THE LOOK      — tiap gaya punya palet tetap (lihat DIRECTION di file gayanya). Jangan pakai warna di luar palet.
// 2. ANTICIPATION  — setiap gerakan besar: tarik mundur sedikit (anticipation) -> lepas cepat melewati target (release)
//                    -> kembali tenang di target (settle). Pakai DR.ars(u), bukan ease biasa.
// 3. WHERE THE EYE GOES — satu titik fokus per potongan narasi. Sorotan (spotlight) mengikuti fokus itu,
//                    tepi layar lebih gelap, dan ruang kosong dibiarkan kosong (jangan diisi hiasan).
// 4. WHAT TO AVOID — tidak ada elemen di zona subtitle (y 860–1100) atau zona karakter (kiri bawah);
//                    maksimal 2 stiker/label sekaligus; tidak ada teks tambahan selain kata kunci; tidak ada kedip
//                    cepat selain di THE ONE MOMENT; latar tidak boleh berputar/berubah tiap frame (file membengkak).
// 5. THE ONE MOMENT— satu puncak per video (moment = indeks potongan narasi): kilatan 2 frame, hentakan zoom,
//                    getaran singkat, lalu tenang. Hanya satu kali.
// 6. SMEAR FRAME   — saat objek/kamera bergerak cepat, gambar jejak yang memanjang searah gerak (1–3 frame saja).
//    ON TWOS       — gambar animasi objek diperbarui 15x per detik (tiap 2 frame) agar terasa seperti animasi
//                    tangan; kamera, subtitle, dan karakter tetap halus 30 fps.
// 7. A PERFECT LOOP— di ekor video, semua kembali ke komposisi frame pertama, sehingga saat video
//                    diputar ulang tidak terasa ada sambungan.
(function(){
window.DR={
  FPS:30,
  twos(t){return Math.floor(t*15+1e-6)/15;},
  // anticipation -> release -> settle (u: 0..1)
  ars(u){u=Math.max(0,Math.min(1,u));
    if(u<0.2) return -0.07*Math.sin(u/0.2*Math.PI/2);
    if(u<0.68){const v=(u-0.2)/0.48;return -0.07+(1.06+0.07)*(1-Math.pow(1-v,3));}
    const v=(u-0.68)/0.32;return 1.06-0.06*(v<.5?2*v*v:1-Math.pow(-2*v+2,2)/2);},
  C(){return window.VIDEO_CHUNKS;},
  last(){const C=DR.C();return C[C.length-1];},
  // mulai fase loop: setelah kalimat terakhir selesai
  loopStart(){return DR.last().t1+0.3;},
  inLoop(t){return t>=DR.loopStart();},
  // THE ONE MOMENT: hentakan di awal potongan ke-m
  moment(t,m){if(m==null) return {s:1,flash:0,x:0,y:0};const t0=DR.C()[m].t0,d=t-t0;
    if(d<0||d>0.9) return {s:1,flash:0,x:0,y:0};
    const flash=d<2/30?0.85:(d<4/30?0.35:0);
    const s=1+0.09*Math.exp(-d*6)*Math.cos(d*14);
    const sh=d<0.3?(1-d/0.3)*14:0;
    return {s,flash,x:Math.sin(d*97)*sh,y:Math.cos(d*71)*sh};},
  wrap(svg,t,m,cx=540,cy=480,flashCol='#ffffff'){const M=DR.moment(t,m);
    let s=`<g transform="translate(${cx+M.x} ${cy+M.y}) scale(${M.s}) translate(${-cx} ${-cy})">${svg}</g>`;
    if(M.flash>0) s+=`<rect width="1080" height="1920" fill="${flashCol}" opacity="${M.flash}"/>`;
    return s;},
  spotlight(x,y,r,strength=0.55,id='spot'){return `<defs><radialGradient id="${id}" gradientUnits="userSpaceOnUse" cx="${x}" cy="${y}" r="${r}"><stop offset=".35" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="${strength}"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#${id})"/>`;},
};
})();
