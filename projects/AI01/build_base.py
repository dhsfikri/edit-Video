#!/usr/bin/env python3
"""AI01: cantum 2 klip AVG Bot jadi A-roll 1080x1920 (buang 'CTA' & 'tag dia').
Guna: python3 build_base.py KLIP_UTAMA.mp4 words.json KLIP_CTA.mp4 words_cta.json DIR"""
import json, subprocess, sys
f1, w1, f2, w2, out = sys.argv[1:6]
SEGS = [(0, 0.15, 7.85, 1.0), (0, 8.50, 11.35, 1.07), (0, 12.24, 15.10, 1.0), (1, 10.62, 19.95, 1.0)]  # klip, mula, tamat, zoom
WD = [json.load(open(w1)), json.load(open(w2))]
fc, off, words = [], 0.0, []
for i, (k, a, b, z) in enumerate(SEGS):
    d = b - a
    fc.append(f"[{k}:v]trim={a}:{b},setpts=PTS-STARTPTS,scale={round(1080*z/2)*2}:{round(1920*z/2)*2}:flags=lanczos,"
              f"crop=1080:1920:(iw-1080)/2:(ih-1920)*0.9,unsharp=5:5:0.4,setsar=1,fps=24[v{i}]")
    fc.append(f"[{k}:a]loudnorm=I=-14:TP=-2:LRA=9,aresample=48000,atrim={a}:{b},asetpts=PTS-STARTPTS,"
              f"afade=t=in:d=0.02,afade=t=out:st={d-0.03:.3f}:d=0.03,aformat=channel_layouts=stereo[a{i}]")
    for w in WD[k]:
        if w["w"].strip(",").upper() == "CTA": continue
        if a <= (w["s"] + w["e"]) / 2 <= b:
            words.append({"w": w["w"], "s": round(max(w["s"], a) - a + off, 3), "e": round(min(w["e"], b) - a + off, 3)})
    off += d
n = len(SEGS)
fc.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f1, "-i", f2, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", f"{out}/base2.mov"], check=True)
json.dump({"total": round(off, 3), "words": words}, open(f"{out}/tl2.json", "w"), ensure_ascii=False)
print(off, " ".join(f"{w['w']}@{w['s']}" for w in words))
