"""PAKQU05 "Nak Makan Macam Mana?". build.py prep <p1+p2 38s> <wd> | build.py final <wd>   (bahagian 2 = +18.0s)"""
import json,sys
from pathlib import Path
H=Path(__file__).resolve().parent; SFX=H.parent/"PAKQU01"/"sfx"; X=18.0
A=[("Pak",.27,.48),("Qu",.48,.66),("ni,",.66,.95),("nak",1.17,1.32),("makan",1.32,1.54),("macam",1.54,1.74),("mana?",1.74,2.08),
("Ha,",2.72,3.2),("ramai",3.28,3.48),("silap",3.48,3.78),("ni",3.78,3.92),("bang.",3.92,4.2),("Ingat",4.58,4.94),("telan",4.94,5.28),("hari",5.28,5.5),("ni,",5.5,5.9),("esok",6.02,6.3),("terus",6.3,6.5),("boleh",6.5,6.74),("tarik",6.74,6.94),("ikan",6.94,7.12),("paus?",7.12,7.42),
("Tak",7.98,8.12),("bang.",8.12,8.48),("Ni",8.78,8.92),("herba,",8.92,9.36),("bukan",9.38,9.66),("magik.",9.66,9.98),
("Senang",10.65,11.05),("je.",11.1,11.32),("Sebiji,",11.88,12.48),("dua",12.77,13.06),("hari",13.06,13.26),("sekali.",13.26,13.7),("Satu",14.2,14.45),("pek",14.45,14.74),("sepuluh",14.76,15.02),("biji,",15.02,15.34),("cukup",15.55,15.86),("dua",15.86,16.0),("puluh",16.0,16.14),("hari.",16.14,16.4)]
B=[("Dalam",.38,.68),("sebiji",.68,1.08),("tu",1.08,1.26),("ada",1.26,1.42),("Tongkat",1.42,1.72),("Ali,",1.72,2.25),("Ginseng",2.32,2.66),("dengan",2.66,2.9),("Safed",2.9,3.2),("Musli.",3.2,3.6),("Tak",3.64,3.76),("payah",3.76,3.92),("rebus.",3.92,4.36),
("Macam",4.92,5.08),("memancing",5.08,5.54),("la",5.54,5.72),("bang.",5.72,6.02),("Baru",6.08,6.24),("baling",6.24,6.58),("sekali,",6.58,6.92),("takkan",6.94,7.16),("terus",7.16,7.32),("nak",7.32,7.46),("dapat.",7.46,7.85),("Kena",7.9,8.06),("sabar.",8.06,8.46),
("Tapi",8.86,9.02),("kalau",9.02,9.18),("bang",9.18,9.3),("ada",9.3,9.48),("makan",9.48,9.66),("ubat,",9.66,9.98),("tanya",10.38,10.54),("doktor",10.54,10.86),("dulu.",10.86,11.17),
("Nak",11.9,12.14),("cuba?",12.14,12.5),("Klik",13.05,13.22),("butang",13.22,13.46),("di",13.46,13.6),("bawah.",13.6,13.9),("Ha...",18.5,18.95),("sabar.",19.2,19.7)]
W0=A+[(w,round(s+X,2),round(e+X,2)) for w,s,e in B]
SEG=[("hook",.2,2.28,1,1.06,.3),("silap",2.66,7.5,1,1.06,.4),("magik",7.88,10.08,1,1.07,.4),("dos",10.55,16.55,1,1.05,.35),("herba",18.3,22.42,1,1.04,.4),("pancing",22.6,26.55,1,1.05,.4),("ubat",26.78,29.25,1,1.05,.4),("cta",29.82,31.95,1.06,1.1,.3),("joran",32.8,37.95,1,1,.4)]
if sys.argv[1]=="prep":
    src,wd=sys.argv[2:4]
    json.dump({"segments":[{"words":[dict(w=w,s=s,e=e) for w,s,e in W0]}]},open(wd+"/tr.json","w"),ensure_ascii=False)
    json.dump(dict(source=src,transcript=wd+"/tr.json",workdir=wd,rotate="none",fps=24,color="unsharp=5:5:0.4:3:3:0",audio_extra="acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80",
      segments=[dict(note=n,start=a,end=b,zoom=z,zoom_to=y,cx=.5,cy=c) for n,a,b,z,y,c in SEG]),open(H/"edit.json","w"),indent=1)
else:
    wd=sys.argv[2]; c=json.load(open(wd+"/cuts.json")); W=json.load(open(wd+"/words.json")); o=[0]
    for s in c["segments"]: o.append(round(o[-1]+s["end"]-s["start"],3))
    si,mg,ds,hb,pc,ub,ct,jr,end=o[1:]
    at=lambda w,n=0,k="s":[x[k] for x in W if x["w"]==w][n]
    d=dict(duration=end,words=W,
      hook=dict(end=si),paus=dict(t=at("tarik"),end=mg),magik=dict(t=at("bukan"),end=ds),
      dos=dict(biji=at("Sebiji,"),hari=at("dua",0),pek=at("sepuluh"),cukup=at("cukup"),end=hb),
      herba=dict(t=at("Tongkat")-.22,n=[at("Tongkat"),at("Ginseng"),at("Safed")],end=at("Tak",-1)-.02),
      sabar=dict(t=at("Kena"),end=ub),cta=dict(t=at("Klik"),small=jr),wipe=[si,at("Tongkat")-.22,jr],
      hide=[[0,si],[at("tarik")-.02,mg],[at("bukan")-.02,ds],[at("Sebiji,")-.02,hb],[at("Tongkat")-.25,at("Tak",-1)-.02],[at("Kena")-.02,ub],[at("Klik")-.02,jr]],
      subPos=[[0,1345,530],[mg,1330],[jr,1110]])
    (H/"data.js").write_text("window.EDIT = "+json.dumps(d,ensure_ascii=False,indent=1)+";\n")
    x=[]
    def s(n,t,v): x.append(dict(src=str(SFX/(n+".wav")),at=round(max(t,0),3),vol=v))
    s("impact",.02,.25); s("impact",.3,.3)
    for t in d["wipe"]: s("whoosh",t-.2,.3)
    s("pop",d["paus"]["t"],.35); s("impact",d["magik"]["t"]+.05,.25)
    for t in (d["dos"]["biji"],d["dos"]["hari"],d["dos"]["cukup"]): s("pop",t,.4)
    for i in range(10): s("tick",d["dos"]["pek"]+i*.05,.16)
    for t in d["herba"]["n"]: s("impact",t,.22)
    s("pop",d["sabar"]["t"],.35); s("pop",d["cta"]["t"],.4); s("tick",d["cta"]["t"]+.45,.4)
    json.dump(dict(base=wd+"/base.mov",out=wd+"/PAKQU05_draf_v1.mp4",fps=24,overlay=wd+"/overlay.mov",sfx=x),open(H/"compose.json","w"),indent=1)
    print(o)
