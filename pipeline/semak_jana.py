"""Semak video AI sebelum edit: gambar rapat + transkrip + nada suara (siapa sebenarnya bercakap).
Guna: python3 -I pipeline/semak_jana.py <video.mp4> <folder_output>
Hasil: s0.png, s1.png ... (4 gambar sesaat, 10s sehelai) dan transkrip.txt (masa, kebarangkalian, Hz setiap perkataan)."""
import subprocess, sys, wave
from pathlib import Path
import numpy as np

src, out = sys.argv[1], Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]))
wav = str(out / "a.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-ac", "1", "-ar", "16000", wav], check=True)
jobs = [subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-ss", str(k * 10), "-t", "10", "-i", src, "-vf", "fps=4,scale=250:-1,tile=10x4", "-frames:v", "1", str(out / f"s{k}.png")])
        for k in range(int(np.ceil((dur - .1) / 10)))]
with wave.open(wav) as w:
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768

def hz(s, e):
    o = []
    for i in range(int(s * 16000), max(int(e * 16000) - 800, int(s * 16000) + 1), 160):
        x = a[i:i + 800]
        if len(x) < 800: break
        x = x * np.hanning(800)
        if np.sqrt((x ** 2).mean()) < .02: continue
        r = np.correlate(x, x, "full")[799:]; k = 40 + r[40:228].argmax()
        if r[k] > .45 * r[0]: o.append(16000 / k)
    return round(float(np.median(o))) if o else 0

from faster_whisper import WhisperModel
m = WhisperModel("medium", device="cpu", compute_type="int8", cpu_threads=4)
segs, _ = m.transcribe(a, language="ms", word_timestamps=True, vad_filter=True, beam_size=5)
L = [f"{g.start:.2f}-{g.end:.2f}  {g.text.strip()}\n    " + " ".join(f"{x.word.strip()}[{x.start:.2f} p{x.probability:.2f} {hz(x.start, x.end)}Hz]" for x in g.words) for g in segs]
(out / "transkrip.txt").write_text("\n".join(L) + "\n"); print("\n".join(L))
if any(j.wait() for j in jobs): sys.exit("Gagal buat helaian gambar")
