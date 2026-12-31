"""PAKQU02 (POV tangga, v11a). build.py prep <src> <wd> | build.py final <wd>"""
import json,sys
from pathlib import Path
H=Path(__file__).parent; SFX=H.resolve().parent/"PAKQU01"/"sfx"
WORDS=[("Haih...",1.95,2.5),("Aku",3.2,3.55),("ni",3.55,3.69),("baru",3.69,3.87),("35",3.87,4.5),("kot,",4.5,5.0),("takkan",5.25,5.5),("dah",5.5,5.65),("semput?",5.65,6.1),
("Nah,",7.15,7.5),("cuba",7.5,7.75),("ni.",7.75,8.0),("Pak",8.5,8.68),("Qu.",8.68,8.93),("Aku",9.2,9.42),("amalkan",9.42,9.87),("je",9.87,9.99),("ni.",9.99,10.2),("Dalam",10.28,10.45),("ni",10.45,10.57),("ada",10.57,10.73),("Tongkat",10.73,11.03),("Ali,",11.03,11.35),("Ginseng",11.6,12.07),("dengan",12.07,12.4),("Safed",12.4,12.75),("Musli.",12.75,13.15),
("Oh,",13.68,14.1),("takyah",14.1,14.65),("bancuh-bancuh",14.65,15.4),("kan?",15.4,15.8),
("Okay,",18.1,18.45),("ngam.",18.45,18.95),("Aku",19.1,19.45),("ni",19.45,19.65),("memilih",19.65,20.05),("sikit",20.05,20.3),("kalau",20.3,20.5),("bab",20.5,20.66),("masuk",20.66,20.88),("badan.",20.88,21.3),
("Grab",21.95,22.2),("offer",22.2,22.48),("hari",22.48,22.7),("ni.",22.7,22.95),("Tak",22.98,23.2),("menyesal",23.2,23.65),("la!",23.65,23.9)]
if sys.argv[1]=="prep":
    src,wd=sys.argv[2:4]
    json.dump({"segments":[{"words":[dict(w=w,s=s,e=e) for w,s,e in WORDS]}]},open(wd+"/tr.json","w"),ensure_ascii=False)
    segs=[("mengeluh",1.92,6.25,1.0,1.04),("kawan",7.1,10.24,1.0,1.03),("herba",10.24,13.2,1.08,1.1),("bancuh",13.62,15.92,1.0,1.02),("ngam",18.06,21.38,1.0,1.04),("offer",21.9,24.95,1.05,1.08)]
    json.dump(dict(source=src,transcript=wd+"/tr.json",workdir=wd,rotate="none",fps=24,color="unsharp=5:5:0.4:3:3:0",audio_extra="acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80",
      segments=[dict(note=n,start=a,end=b,zoom=z,zoom_to=y,cy=.3) for n,a,b,z,y in segs]),open(H/"edit.json","w"),indent=1)
else:
    wd=sys.argv[2]; c=json.load(open(wd+"/cuts.json")); W=json.load(open(wd+"/words.json"))
    o=[0]
    for s in c["segments"]: o.append(round(o[-1]+s["end"]-s["start"],3))
    k,hb,bn,ng,of,end=o[1:]
    at=lambda w,n=0:[x["s"] for x in W if x["w"]==w][n]
    chip=lambda t,x:[dict(t=round(t,3),text=x,k="chip")]
    fr=lambda t:round(round(t*24)/24,4)
    q=[fr(at("Tongkat")-.04),fr(at("Ginseng")-.06),fr(at("Safed")-.04),fr(bn)]
    HERB=[("TONGKAT ALI",q[0],q[1]),("GINSENG",q[1],q[2]),("SAFED MUSLI",q[2],q[3])]
    titles=[dict(start=0,end=k,top=270,lines=[[dict(t=.03,text="HAIH...",k="big")],[dict(t=at("baru"),text="BARU 35 KOT!",k="box")]]),
     *[dict(start=q,end=r,top=235,lines=[[dict(t=q+.04,text=x,k="box")]]) for x,q,r in HERB],
     dict(start=bn,end=ng,top=330,align="left",lines=[chip(at("bancuh-bancuh"),"Dah siap"),chip(at("bancuh-bancuh")+.15,"dalam kapsul")]),
     dict(start=ng,end=at("memilih")+.1,top=225,lines=[[dict(t=ng+.05,text="Herba tradisional",k="chip"),dict(t=ng+.35,text="Bersih",k="chip")]]),
     dict(start=of,end=30,bottom=1010,lines=[[dict(t=at("offer"),text="OFFER HARI NI",k="box")]])]
    for x in W:
        if x["w"]=="bancuh-bancuh": x["br"]=1
    pos=[[0,1320],[bn,960],[ng,310],[at("ngam.")+.3,600],[at("sikit"),1000],[of,1115]]
    d=dict(duration=end,subPos=pos,maxWords=3,subStyle="pop",titles=titles,flash=[k],cta=dict(start=round(at("la!"),3),text="Klik link di bawah",top=1040),words=W)
    (H/"data.js").write_text("window.EDIT = "+json.dumps(d,ensure_ascii=False,indent=1)+";\n")
    x=[]
    def s(n,t,v): x.append(dict(src=str(SFX/(n+".wav")),at=round(max(t,0),3),vol=v))
    s("impact",0,.3);s("pop",at("baru"),.35);s("whoosh",k-.2,.4)
    s("swish",at("Nah,")+.1,.25);s("pop",at("Pak"),.3)
    for z in q[:3]: s("swish",z-.1,.3);s("pop",z+.04,.35)
    s("swish",bn-.1,.25);s("pop",at("bancuh-bancuh"),.3)
    s("whoosh",ng-.2,.3);s("tick",ng+.05,.35);s("tick",ng+.35,.35)
    s("riser",of-.6,.2);s("impact",at("offer"),.5);s("pop",at("la!"),.35);s("shimmer",at("la!"),.25)
    json.dump(dict(base=wd+"/base.mov",out=wd+"/PAKQU02_draf_v1.mp4",fps=24,broll=[dict(src=wd+f"/{n}.mp4",start=q[i],dur=round(q[i+1]-q[i],4)) for i,n in enumerate(["tongkat","ginseng","safed"])],overlay=wd+"/overlay.mov",sfx=x),open(H/"compose.json","w"),indent=1)
    print(o)
