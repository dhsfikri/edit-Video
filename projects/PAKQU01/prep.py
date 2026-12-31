"""PAKQU01: bina edit.json + transkrip dipercepat. Guna: prep.py <transkrip> <workdir>"""
import json,sys
from pathlib import Path
K=1.1
tr,wd=sys.argv[1:3]
t=json.load(open(tr))
fix={"Satu,":(5.87,6.37),"kesihatan.":(6.76,7.40),"Dua,":(14.70,15.10),"tenaga.":(15.12,15.50),"Abang":(0.25,0.74)}
for g in t["segments"]:
    for w in g["words"]:
        k=w["w"].strip()
        if k in fix: w["s"],w["e"]=fix[k]
        w["s"]/=K; w["e"]/=K
json.dump(t,open(wd+"/tr_fast.json","w"))
S=[("hook",.22,2.12,1,1.05),("hook2",2.42,4.1,1.12,1.16),("satu",5.8,6.42,1,1),("kesihatan",6.72,7.45,1.14,1.18),
("bila",8.05,10.07,1,1.04),("gula",10.27,11.72,1.1,1.14),("dua tenaga",14.67,15.58,1,1.03),("bangun",15.93,17.0,1.12,1.16),
("belum",17.22,18.65,1,1.04),("tiga",20.83,22.0,1,1.03),("marah",22.3,23.1,1.08,1.12),("simpan",23.3,24.55,1,1.03),
("jaga",25.42,26.35,1.15,1.2),("keluarga",26.5,28.3,1.3,1.4)]
e=dict(source=wd+"/fast.mov",transcript=wd+"/tr_fast.json",workdir=wd,rotate="none",fps=30,
 color="unsharp=5:5:0.5:3:3:0,eq=contrast=1.03:saturation=1.03",audio_extra="acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80",
 corrections={"cek":"cek"},segments=[dict(note=n,start=round(a/K,3),end=round(b/K,3),zoom=z,zoom_to=y,cy=.3) for n,a,b,z,y in S])
json.dump(e,open(Path(__file__).parent/"edit.json","w"),indent=1)
