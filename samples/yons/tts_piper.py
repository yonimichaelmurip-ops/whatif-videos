"""Narasi offline (Piper, suara id_ID news_tts) per potongan -> narasi.wav + times.json (waktu tiap potongan).
python3 tts_piper.py narasi.json model.onnx out_dir [length_scale]"""
import json, subprocess, sys, wave, os
chunks = json.load(open(sys.argv[1])); model = sys.argv[2]; out = sys.argv[3]; ls = sys.argv[4] if len(sys.argv) > 4 else "0.95"
os.makedirs(out, exist_ok=True)
LEAD, GAP, TAIL = 0.35, 0.45, 1.2
rate, pcm, times, t = 22050, b"", [], 0.0
def silence(s): return b"\0\0" * int(s * rate)
pcm += silence(LEAD); t = LEAD
for i, c in enumerate(chunks):
    f = f"{out}/c{i}.wav"
    subprocess.run([sys.executable, "-m", "piper", "-m", model, "-f", f, "--length-scale", ls], input=c.encode(), check=True)
    w = wave.open(f); rate = w.getframerate(); d = w.readframes(w.getnframes()); w.close()
    dur = len(d) / 2 / rate
    times.append([round(t, 3), round(t + dur, 3)]); pcm += d; t += dur
    g = (2.6 if i == 1 else GAP) if i < len(chunks) - 1 else TAIL  # jeda 2,6 dtk setelah potongan 2 = momen seruput kopi
    pcm += silence(g); t += g
w = wave.open(f"{out}/narasi.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm); w.close()
json.dump({"times": times, "total": round(t, 3)}, open(f"{out}/times.json", "w"))
print(times, t)
