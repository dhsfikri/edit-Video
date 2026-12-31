"""PAKQU03 versi 1 "Kawan Aku Lah" (tanpa produk). build.py prep <src> <wd> | build.py final <wd>"""
import json,sys
from pathlib import Path
H=Path(__file__).resolve().parent; SFX=H.parent/"PAKQU01"/"sfx"
WORDS=[("Weh,",.68,1.08),("nak",1.08,1.22),("tanya.",1.22,1.65),("Kawan",2.05,2.3),("aku",2.3,2.45),("lah...",2.45,2.7),("Kenapa",3.2,3.46),("kawan",3.46,3.72),("kau?",3.72,3.98),
("Dengan",4.72,4.94),("bini",4.94,5.24),("dia...",5.24,5.64),("baru",5.94,6.14),("start,",6.14,6.5),("enjin",6.55,6.8),("dah",6.8,6.98),("mati.",6.98,7.4),
("Dah",8.7,8.84),("jumpa",8.84,9.06),("doktor?",9.06,9.4),("Dia",9.52,9.7),("malu.",9.7,10.1),("Jom,",10.3,10.48),("aku",10.48,10.62),("teman.",10.62,10.98),("Kawan",11.06,11.22),("aku",11.22,11.36),("pun",11.36,11.44),("nak",11.44,11.54),("pergi.",11.54,11.8),
("Kawan",13.62,13.98),("aku",13.98,14.16),("pun",14.16,14.3),("sama.",14.3,14.7),("Kawan",15.8,16.05),("saya",16.05,16.24),("pun,",16.24,16.38),("bang.",16.38,16.6),
("Ramai",18.94,19.15),("jugak",19.15,19.36),("eh...",19.36,19.6),("kawan",19.95,20.24),("kita.",20.24,20.5),
("Kalau",23.48,23.72),("kawan",23.72,24.04),("kau",24.04,24.22),("pun",24.22,24.42),("sama...",24.42,24.78),("klik",25.0,25.14),("butang",25.14,25.38),("kat",25.38,25.54),("bawah.",25.54,25.9),("Kita",25.96,26.12),("sembang,",26.12,26.42),("man",26.42,26.55),("to",26.55,26.64),("man.",26.64,26.84)]
# nota, mula, tamat, zoom, zoom_to, cx, cy
SEG=[("hook",.55,4.15,1,1.03,.4,.3),("enjin",4.58,7.55,1.0,1.04,.3,.3),("doktor",8.55,13.0,1.12,1.18,.5,.3),("din",13.5,14.95,1.4,1.43,1.0,.3),
("pekerja",15.6,17.2,1.0,1.0,.5,.3),("ramai",18.75,21.3,1.3,1.33,0,.28),("cta",23.36,26.95,1.0,1.0,.5,.3),("teh",27.7,30.0,1.0,1.03,.5,.4)]
if sys.argv[1]=="prep":
    src,wd=sys.argv[2:4]
    json.dump({"segments":[{"words":[dict(w=w,s=s,e=e) for w,s,e in WORDS]}]},open(wd+"/tr.json","w"),ensure_ascii=False)
    json.dump(dict(source=src,transcript=wd+"/tr.json",workdir=wd,rotate="none",fps=24,color="unsharp=5:5:0.4:3:3:0",audio_extra="acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80",
      segments=[dict(note=n,start=a,end=b,zoom=z,zoom_to=y,cx=cx,cy=cy) for n,a,b,z,y,cx,cy in SEG]),open(H/"edit.json","w"),indent=1)
else:
    wd=sys.argv[2]; c=json.load(open(wd+"/cuts.json")); W=json.load(open(wd+"/words.json")); o=[0]
    for s in c["segments"]: o.append(round(o[-1]+s["end"]-s["start"],3))
    _,en,dk,dn,pk,rm,ct,th,end=o
    at=lambda w,n=0:[x["s"] for x in W if x["w"]==w][n]
    T=lambda t,x,k:[dict(t=round(t,3),text=x,k=k)]
    titles=[dict(start=0,end=en,top=1050,lines=[T(.05,"Masalah","script"),T(.12,"“KAWAN AKU”","box")]),
     dict(start=rm,end=ct,top=235,lines=[T(rm+.05,"Hampir","script"),T(rm+.1,"1 DALAM 3","box"),T(rm+.35,"lelaki Malaysia","script")]),
     dict(start=th,end=99,top=250,lines=[T(th+.08,"Sembang","script"),T(th+.15,"MAN TO MAN","box")])]
    d=dict(duration=end,subPos=[[0,1320]],maxWords=3,subStyle="pop",titles=titles,flash=[],cta=dict(start=round(at("klik"),3),text="Klik butang di bawah",top=1210),words=W)
    (H/"data.js").write_text("window.EDIT = "+json.dumps(d,ensure_ascii=False,indent=1)+";\n")
    x=[]
    def s(n,t,v): x.append(dict(src=str(SFX/(n+".wav")),at=round(max(t,0),3),vol=v))
    s("pop",.1,.3); s("impact",at("mati."),.3)
    s("pop",at("pergi.")+.32,.4); s("pop",at("sama.")+.42,.4); s("pop",at("bang.")+.26,.45)
    s("tick",rm+.1,.35); s("swish",ct-.1,.25); s("pop",at("klik"),.35); s("impact",th+.12,.3)
    json.dump(dict(base=wd+"/base.mov",out=wd+"/PAKQU03_draf_v1.mp4",fps=24,overlay=wd+"/overlay.mov",sfx=x),open(H/"compose.json","w"),indent=1)
    print(o)
