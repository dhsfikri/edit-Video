"""PAKQU04 "Sejam Dah Pancit". build.py prep <src 45s> <wd> | build.py final <wd>
Sumber = fail extend (0-30s versi 2 + 30-45s bahagian 2); masa kata bahagian 2 = +29.5."""
import json,sys
from pathlib import Path
H=Path(__file__).resolve().parent; SFX=H.parent/"PAKQU01"/"sfx"; X=29.5
A=[("Baru",.25,.6),("sejam",.6,.92),("drive,",.92,1.5),("bang.",1.5,1.75),("Dah",1.8,1.96),("pancit?",1.96,2.4),("Mana",2.88,3.18),("ada.",3.18,3.6),("Anak",3.68,3.9),("nak",3.9,4.02),("kencing.",4.02,4.5),
("Adik",5.02,5.3),("tak",5.3,5.54),("nak",5.54,5.78),("pun.",5.78,6.2),("Adik",6.84,7.18),("nak.",7.18,7.6),("Adik",7.94,8.24),("je",8.24,8.34),("tak",8.34,8.52),("tahu.",8.52,8.95),
("Dulu,",9.28,9.7),("KL",9.8,10.18),("ke",10.18,10.36),("Kelantan,",10.36,10.9),("sekali",10.94,11.22),("jalan",11.22,11.64),("je.",11.64,11.95),
("Start",12.95,13.2),("la",13.2,13.34),("ambil",13.34,13.48),("supplemen,",13.48,14.0),("bang.",14.0,14.3),("Cuba",14.72,14.98),("Safed",14.98,15.28),("Musli.",15.28,15.65)]
B=[("Siapa",1.65,2.38),("tu?",2.38,2.75),("Herba",4.39,4.75),("la,",4.75,4.95),("bang.",4.97,5.35),("Dah",5.8,6.13),("siap",6.13,6.41),("dalam",6.41,6.65),("paket",6.65,6.97),("ni.",6.97,7.25),
("Nak",7.55,7.83),("yang",7.83,7.99),("lebih",7.99,8.23),("mudah?",8.23,8.55),("Klik",8.84,8.99),("butang",8.99,9.25),("di",9.25,9.39),("bawah.",9.39,9.9),
("Ayah...",11.21,11.7),("sekarang",12.33,12.75),("adik",12.75,13.07),("nak",13.07,13.31),("kencing.",13.31,13.9)]
WORDS=A+[(w,round(s+X,2),round(e+X,2)) for w,s,e in B]
SEG=[("hook",.05,2.73,1,1.03),("ayah",2.77,4.73,1,1.03),("anak",4.78,6.43,1,1.03),("ayah2",6.48,9.02,1,1.04),("dulu",9.06,12.1,1,1.04),("rnr",12.17,15.95,1,1.05),
("siapa",30.3,33.15,1,1.06),("cta",33.25,39.85,1,1.03),("punch",40.2,44.95,1,1.05)]
if sys.argv[1]=="prep":
    src,wd=sys.argv[2:4]
    json.dump({"segments":[{"words":[dict(w=w,s=s,e=e) for w,s,e in WORDS]}]},open(wd+"/tr.json","w"),ensure_ascii=False)
    json.dump(dict(source=src,transcript=wd+"/tr.json",workdir=wd,rotate="none",fps=24,color="unsharp=5:5:0.4:3:3:0",audio_extra="acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80",
      segments=[dict(note=n,start=a,end=b,zoom=z,zoom_to=y,cx=.5,cy=.4) for n,a,b,z,y in SEG]),open(H/"edit.json","w"),indent=1)
else:
    wd=sys.argv[2]; c=json.load(open(wd+"/cuts.json")); W=json.load(open(wd+"/words.json")); o=[0]
    for s in c["segments"]: o.append(round(o[-1]+s["end"]-s["start"],3))
    _,ay,an,a2,du,rn,si,ct,pu,end=o
    at=lambda w,k="s":[x[k] for x in W if x["w"]==w][0]
    T=lambda t,x,k:[dict(t=round(t,3),text=x,k=k)]
    d=dict(duration=end,maxWords=3,subStyle="pop",subPos=[[0,1170],[ay,1320],[rn,1040],[si,1320],[ct,1165],[pu,1140]],flash=[],
      titles=[dict(start=0,end=ay,top=225,lines=[T(.02,"Dulu 8 jam steady. Sekarang...","script"),T(.1,"SEJAM DAH","box"),T(.2,"PANCIT","box")])],
      cta=dict(start=round(at("Klik"),3),text="Klik butang di bawah",top=1035),words=W)
    (H/"data.js").write_text("window.EDIT = "+json.dumps(d,ensure_ascii=False,indent=1)+";\n")
    x=[]
    def s(n,t,v): x.append(dict(src=str(SFX/(n+".wav")),at=round(max(t,0),3),vol=v))
    s("impact",at("pancit?")+.05,.25); s("pop",at("pun.","e")+.02,.4); s("pop",at("tahu.","e"),.3); s("whoosh",rn-.12,.25)
    s("tick",at("Musli.","e")+.1,.35); s("shimmer",at("paket"),.2); s("pop",at("Klik"),.4); s("pop",at("kencing.","e") if 0 else [w["e"] for w in W if w["w"]=="kencing."][-1]+.05,.45)
    json.dump(dict(base=wd+"/base.mov",out=wd+"/PAKQU04_draf_v1.mp4",fps=24,overlay=wd+"/overlay.mov",sfx=x),open(H/"compose.json","w"),indent=1)
    print(o)
