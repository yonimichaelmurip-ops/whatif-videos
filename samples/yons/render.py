"""Render sampel WHAT IF! gaya baru (soft 3D + kinetic caption) dengan Uncle Yons dari pipeline/engine.html (tidak diubah).
python3 render.py narasi.json <dir hasil tts_piper.py> out.mp4 [--stills 1,9,30]
Butuh: narasi.wav + times.json dari tts_piper.py (atau MP3 lain + times.json buatan sendiri).
"""
import json, os, subprocess, sys, wave
import numpy as np
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30


def amp_env(wav_path):
    w = wave.open(wav_path); rate = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768; w.close()
    hop = rate // FPS; n = len(x) // hop
    rms = np.sqrt(np.mean(x[: n * hop].reshape(n, hop) ** 2, axis=1))
    rms = rms / (np.percentile(rms[rms > 0.01], 90) + 1e-6)
    return [round(float(min(1.2, v)), 3) for v in rms]


def music(total, times, out, rate=44100):
    """Bed musik ambient lembut (akor sinus + arpeggio) + whoosh di tiap pergantian adegan."""
    t = np.arange(int(total * rate)) / rate
    chords = [[220.0, 277.18, 329.63, 415.30], [196.0, 246.94, 293.66, 369.99], [174.61, 220.0, 261.63, 329.63], [196.0, 246.94, 329.63, 392.0]]
    y = np.zeros_like(t)
    seg = 7.5
    for k, ch in enumerate(chords * 3):
        a, b = k * seg, (k + 1) * seg + 1.5
        m = (t >= a) & (t < b)
        if not m.any():
            continue
        tt = t[m] - a
        env = np.minimum(1, tt / 1.2) * np.minimum(1, (b - a - tt) / 1.5)
        for f in ch:
            y[m] += env * (0.5 * np.sin(2 * np.pi * f * tt) + 0.15 * np.sin(2 * np.pi * f * 2 * tt)) / len(ch)
        # arpeggio pluck lembut
        for j in range(int(seg * 4)):
            st = j * 0.25
            pm = (tt >= st) & (tt < st + 0.6)
            f = ch[j % 4] * 2
            y[np.where(m)[0][pm]] += 0.18 * np.exp(-(tt[pm] - st) * 7) * np.sin(2 * np.pi * f * (tt[pm] - st))
    y *= 0.22
    rnd = np.random.default_rng(1)
    for a, _ in times[1:]:
        s = int((a - 0.45) * rate); L = int(0.6 * rate)
        if s < 0 or s + L > len(y):
            continue
        nz = rnd.standard_normal(L)
        nz = np.convolve(nz, np.ones(24) / 24, mode="same")
        env = np.sin(np.linspace(0, np.pi, L)) ** 2
        y[s:s + L] += 0.25 * nz * env
    y = np.clip(y, -1, 1)
    w = wave.open(out, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
    w.writeframes((y * 32767).astype(np.int16).tobytes()); w.close()


def open_page(p, chunks, times, total, amp):
    b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/opt/pw-browsers/chromium"), args=["--no-sandbox"])
    pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    eng = open(os.path.join(HERE, "..", "..", "pipeline", "engine.html")).read()
    i0 = eng.index("// ---------- CHARACTER"); i1 = eng.index("// ---------- SCENES")
    pg.add_init_script("window.YONS_SRC=" + json.dumps(eng[i0:i1]) + ";")
    pg.add_init_script(f"window.CHUNKS={json.dumps(chunks)};window.TIMES={json.dumps(times)};window.TOTAL={total};window.AMP={json.dumps(amp)};")
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto("file://" + os.path.join(HERE, "engine.html"))
    pg.evaluate("document.fonts.load('800 80px Baloo').then(()=>document.fonts.load('600 40px Fredoka'))")
    pg.evaluate("render(0)")
    if errs:
        sys.exit("JS error: " + "; ".join(errs))
    return b, pg, errs


def main(narasi, tdir, dst, stills=None):
    chunks = json.load(open(narasi))
    tj = json.load(open(os.path.join(tdir, "times.json")))
    times, total = tj["times"], tj["total"]
    wav = os.path.join(tdir, "narasi.wav")
    amp = amp_env(wav)
    work = dst + ".parts"; os.makedirs(work, exist_ok=True)
    with sync_playwright() as p:
        b, pg, errs = open_page(p, chunks, times, total, amp)
        if stills:
            for t in stills:
                pg.evaluate(f"render({t})")
                pg.screenshot(path=f"{work}/still_{t}.jpg", type="jpeg", quality=88)
            b.close()
            if errs:
                print("JS error:", errs)
            return
        n = int(total * FPS)
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                               "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", f"{work}/v.mp4"], stdin=subprocess.PIPE)
        for fr in range(n):
            pg.evaluate(f"render({fr / FPS})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
            if fr % 150 == 0:
                print("frame", fr, "/", n, flush=True)
        ff.stdin.close(); ff.wait()
        b.close()
        if errs:
            sys.exit("JS error: " + "; ".join(errs))
    music(total, times, f"{work}/music.wav")
    # pasca-proses: bloom lembut + grain film + vinyet (tampilan "soft 3D")
    vf = ("[0:v]format=gbrp,split[a][b];[b]scale=270:480,gblur=sigma=5,eq=brightness=-0.12:contrast=1.6,scale=1080:1920[g];"
          "[a][g]blend=all_mode=screen:all_opacity=0.35,format=yuv420p,noise=alls=6:allf=t,vignette=PI/6[v]")
    af = "[1:a]aresample=44100,volume=1.6[n];[2:a]volume=0.55[m];[n][m]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.95[a]"
    for crf in ("23", "26", "29", "32"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{work}/v.mp4", "-i", wav, "-i", f"{work}/music.wav",
                        "-filter_complex", vf + ";" + af, "-map", "[v]", "-map", "[a]", "-t", str(total),
                        "-c:v", "libx264", "-preset", "slow", "-crf", crf, "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", dst], check=True)
        if os.path.getsize(dst) < 8e6:
            break
    print("OK", dst, total, os.path.getsize(dst))


if __name__ == "__main__":
    st = None
    if "--stills" in sys.argv:
        st = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")]
    main(sys.argv[1], sys.argv[2], sys.argv[3], st)
