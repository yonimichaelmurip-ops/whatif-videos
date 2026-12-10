"""Satu perintah: naskah (video.js) + MP3 -> video motion Uncle Yons 1080x1920 yang sinkron.
python3 make_video.py video.js audio.mp3 out.mp4 [--stills t1,t2,...]
"""
import json, os, re, subprocess, sys
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30


def page(p, video_js, times=None):
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    src = open(video_js).read()
    # gaya visual bersama (styles/<nama>.js), dipanggil lewat baris "// @style <nama>" di naskah
    for name in re.findall(r"^// @style (\w+)", src, re.M):
        pg.add_init_script(open(os.path.join(HERE, "styles", name + ".js")).read())
    pg.add_init_script(src)
    if times:
        pg.add_init_script(f"window.AUDIO_TIMES={json.dumps(times)};")
    pg.goto("file://" + os.path.join(HERE, "engine.html"))
    pg.evaluate("document.fonts.ready")
    # pengaman: jika naskah/gaya gagal dimuat (salah ketik JS), engine diam-diam memakai video contoh bawaan
    if not pg.evaluate("!!(window.VIDEO_CHUNKS && window.VIDEO_SCENES)"):
        b.close()
        sys.exit(f"BERHENTI: {video_js} gagal dimuat (cek dengan: node --check {video_js})")
    return b, pg


def silences(audio):
    log = subprocess.run(["ffmpeg", "-v", "info", "-i", audio, "-af", "silencedetect=n=-35dB:d=0.1", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", log).groups()
    total = int(h) * 3600 + int(m) * 60 + float(s)
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    sil = list(zip(st, en + [total] * (len(st) - len(en))))
    return sil, total


def align(audio, texts):
    """Waktu mulai/selesai tiap potongan teks. Batas potongan ditempelkan ke jeda terdekat di audio."""
    sil, total = silences(audio)
    head = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    tail = sil[-1][0] if sil and sil[-1][1] >= total - 0.05 else total
    gaps = [g for g in sil if g[0] > head + 0.05 and g[1] < tail - 0.05]
    segs, t = [], head
    for g in gaps:
        segs.append((t, g[0])); t = g[1]
    segs.append((t, tail))
    L = [max(1, len(re.sub(r"\W", "", x))) for x in texts]
    if len(segs) == len(texts):
        return [[round(a, 3), round(b, 3)] for a, b in segs]
    # peta karakter -> waktu bicara (tanpa jeda), lalu tempel ke jeda terdekat
    speech = sum(b - a for a, b in segs)
    def at(frac):
        need = frac * speech
        for a, b in segs:
            if need <= b - a:
                return a + need
            need -= b - a
        return tail
    cum, bounds = 0, []
    tot = sum(L)
    for l in L[:-1]:
        cum += l
        x = at(cum / tot)
        near = min(gaps, key=lambda g: abs((g[0] + g[1]) / 2 - x)) if gaps else None
        bounds.append(near if near and abs((near[0] + near[1]) / 2 - x) < 0.9 else (x, x))
    out, start = [], head
    for g in bounds:
        out.append([round(start, 3), round(g[0], 3)]); start = g[1]
    out.append([round(start, 3), round(tail, 3)])
    return out


def main(video_js, audio, dst, stills=None):
    # pengaman: tanggal & slot di nama naskah, audio, dan output harus sama persis
    keys = [re.search(r"(\d{4}-\d{2}-\d{2})_(pagi|siang|malam)", os.path.basename(x)) for x in (video_js, audio, dst)]
    if not all(keys) or len({k.group(0) for k in keys}) != 1:
        sys.exit(f"BERHENTI: tanggal/slot tidak sama di {video_js}, {audio}, {dst}")
    with sync_playwright() as p:
        b, pg = page(p, video_js)
        texts = pg.evaluate("CHUNKS.map(c=>c.txt.replace(/<[^>]+>/g,' '))")
        b.close()
    times = align(audio, texts)
    for t, x in zip(times, texts):
        print(t, x)
    work = dst + ".parts"; os.makedirs(work, exist_ok=True)
    with sync_playwright() as p:
        b, pg = page(p, video_js, times)
        tl = pg.evaluate("TIMELINE")
        post = pg.evaluate("window.POSTFX ? window.POSTFX() : null")
        if stills:
            for t in stills:
                pg.evaluate(f"render({t})")
                pg.screenshot(path=f"{work}/still_{t}.jpg", type="jpeg", quality=90)
            b.close(); return
        files = []
        for i, sc in enumerate(tl["scenes"]):
            f0, f1 = (0 if i == 0 else round(sc["t0"] * FPS)), round(sc["t1"] * FPS)
            tmp = f"{work}/s{i}.tmp.mp4"
            ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg",
                                   "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                                   "-r", str(FPS), tmp], stdin=subprocess.PIPE)
            for fr in range(f0, f1):
                pg.evaluate(f"render({fr / FPS})")
                ff.stdin.write(pg.screenshot(type="jpeg", quality=90))
            ff.stdin.close()
            if ff.wait() != 0:
                sys.exit("ffmpeg gagal")
            os.replace(tmp, f"{work}/s{i}.mp4"); files.append(f"{work}/s{i}.mp4")
        b.close()
    open(f"{work}/list.txt", "w").write("".join(f"file '{os.path.abspath(f)}'\n" for f in files))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{work}/list.txt", "-c", "copy",
                    f"{work}/v.mp4"], check=True)
    # versi final, dikompres agar < 3,8 MB (batas unggah browser) tanpa kehilangan ketajaman
    # efek pasca-proses (window.POSTFX dari file gaya): bloom/glow, grain, glitch, vignette
    vf = ["-map", "0:v"]
    if post:
        ch = "[0:v]"
        if post.get("bloom"):
            ch += f"format=gbrp,split[a][b];[b]scale=270:480,gblur=sigma=6,eq=brightness=-0.10:contrast=1.7,scale=1080:1920[g];[a][g]blend=all_mode=screen:all_opacity={post['bloom']},format=yuv420p"
        else:
            ch += "null"
        for g in post.get("glitch", []):
            ch += f",rgbashift=rh=16:bh=-16:gv=6:enable='between(t,{g:.3f},{g + 0.2:.3f})'"
        if post.get("grain"):
            ch += f",noise=alls={post['grain']}:allf=t"
        if post.get("vignette"):
            ch += ",vignette=PI/5"
        vf = ["-filter_complex", ch + "[v]", "-map", "[v]"]
    for crf in ("27", "30", "32", "34"):  # naikkan CRF sampai < 3,8 MB
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{work}/v.mp4", "-i", audio, *vf, "-map", "1:a",
                        "-af", "apad", "-shortest", "-c:v", "libx264", "-preset", "slow", "-crf", crf, "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", dst], check=True)
        if os.path.getsize(dst) < 3.8e6:
            break
    print("OK", dst, round(tl["total"], 2), os.path.getsize(dst))


if __name__ == "__main__":
    st = None
    if "--stills" in sys.argv:
        st = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")]
    main(sys.argv[1], sys.argv[2], sys.argv[3], st)
