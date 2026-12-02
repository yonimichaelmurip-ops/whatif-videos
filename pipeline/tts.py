"""Versi Python dari SuaraAI Studio dengan setelan standar akun WHAT IF!
Bahasa Indonesia (Standar / Natural), pria, Arif (Informatif & Tenang) = voice "Charon", vibe Natural.

Pemakaian: GEMINI_API_KEY=... python3 tts.py narasi.txt keluaran.mp3
Butuh akses jaringan ke generativelanguage.googleapis.com.
"""
import base64, json, os, re, subprocess, sys, tempfile, time, urllib.request

MODEL = "gemini-2.5-flash-preview-tts"
VOICE = os.environ.get("TTS_VOICE", "Charon")  # Charon = Arif (standar); Fenrir = Raka (uji coba)
INSTRUCTION = ("Gunakan pelafalan Bahasa Indonesia yang fasih dan alami. "
               "Bacakan dengan nada natural, jelas, dan artikulasi sempurna:")


def tts_chunk(text, key):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
    body = {"contents": [{"parts": [{"text": f'{INSTRUCTION}\n\n"{text}"'}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOICE}}}}}
    req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", "x-goog-api-key": key})
    for delay in (1, 2, 4, 8, None):
        try:
            res = json.load(urllib.request.urlopen(req, timeout=120))
            part = res["candidates"][0]["content"]["parts"][0]["inlineData"]
            rate = int(re.search(r"rate=(\d+)", part["mimeType"]).group(1)) if "rate=" in part["mimeType"] else 24000
            return base64.b64decode(part["data"]), rate
        except urllib.error.HTTPError as e:
            if e.code in (400, 401, 403) or delay is None:
                raise SystemExit(f"Gemini menolak permintaan ({e.code}): {e.read()[:300]!r}")
        except Exception:
            if delay is None:
                raise
        time.sleep(delay)


def split(text, n=1500):
    if len(text) <= n:
        return [text]
    out, cur = [], ""
    for s in re.findall(r"[^.!?]+[.!?]+\S*|.+", text):
        if len(cur) + len(s) > n and cur:
            out.append(cur.strip()); cur = s
        else:
            cur += s
    return out + ([cur.strip()] if cur.strip() else [])


def main(src, dst):
    key = os.environ.get("GEMINI_API_KEY") or sys.exit("Isi GEMINI_API_KEY dulu.")
    text = open(src, encoding="utf-8").read().strip()
    pcm, rate = b"", 24000
    for c in split(text):
        data, rate = tts_chunk(c, key); pcm += data
    with tempfile.NamedTemporaryFile(suffix=".pcm", delete=False) as f:
        f.write(pcm)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", f.name,
                    "-c:a", "libmp3lame", "-b:a", "128k", dst], check=True)
    os.unlink(f.name)
    print(dst)


if __name__ == "__main__":
    main(*sys.argv[1:3])
