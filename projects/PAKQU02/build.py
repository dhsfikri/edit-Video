"""PAKQU02 (POV tangga). Guna: build.py prep <src> <transkrip> <wd>  |  build.py final <wd>"""
import json,sys
from pathlib import Path
H=Path(__file__).parent; SFX=H.resolve().parent/"PAKQU01"/"sfx"
if sys.argv[1]=="prep":
    src,tr,wd=sys.argv[2:5]
    t=json.load(open(tr)); fix={"kursi":"kerusi.","ni":None,"Park":"Pak","Q":"Qu.","tradisional":"tradisional.","pula":"pulak","tu":"tu.","bawah":"bawah.","baru":"Baru","tingkat":"tingkat,","dulu":"Dulu","nah":"Nah","bersih":"Bersih","bahan":"Bahan","nak":"Nak","klik":"Klik"}
    for g in t["segments"]:
        for w in g["words"]:
            k=w["w"].strip()
            w["w"]=fix.get(k) or k
            if k=="ni": w["w"]="ni?" if "offer" in g["text"] else "ni."
    json.dump(t,open(wd+"/tr.json","w"))
    segs=[("tangga",.25,4.75),("kawan",5.05,9.4),("herba",10.75,14.35),("cta",15.05,18.95)]
    json.dump(dict(source=src,transcript=wd+"/tr.json",workdir=wd,rotate="none",fps=30,color="unsharp=5:5:0.45:3:3:0",audio_extra="acompressor=threshold=-20dB:ratio=2:attack=5:release=80",
      segments=[dict(note=n,start=a,end=b,zoom=1.0) for n,a,b in segs]),open(H/"edit.json","w"),indent=1)
else:
    wd=sys.argv[2]; c=json.load(open(wd+"/cuts.json")); W=json.load(open(wd+"/words.json"))
    o=[0]
    for s in c["segments"]: o.append(round(o[-1]+s["end"]-s["start"],3))
    b,h,k,end=o[1:5]; PACK=2.2; P0=int((end-.04)*30)/30; T=P0+PACK
    titles=[dict(start=0,end=b,top=235,lines=[[dict(t=.03,text="POV: umur 38,",k="bold")],[dict(t=.2,text="LIF ROSAK",k="box")]]),
      dict(start=h,end=k,top=235,lines=[[dict(t=h+.1,text="Bahan",k="bold"),dict(t=h+.25,text="TRADISIONAL",k="box")],[dict(t=h+.8+i*.35,text=x,k="chip") for i,x in enumerate(["Tongkat Ali","Ginseng","Safed Musli"])]]),
      dict(start=k,end=30,top=235,lines=[[dict(t=k+.25,text="OFFER HARI NI",k="box")]])]
    d=dict(duration=round(T,3),maxWords=3,subStyle="pop",subsEnd=P0-.03,titles=titles,flash=[b,h,k,P0],cta=dict(start=k+1.9,text="Klik link di bawah",top=365),words=W)
    (H/"data.js").write_text("window.EDIT = "+json.dumps(d,ensure_ascii=False,indent=1)+";\n")
    x=[]
    def s(n,at,v): x.append(dict(src=str(SFX/(n+".wav")),at=round(max(at,0),3),vol=v))
    s("pop",.03,.35);s("impact",.2,.35)
    for t in(b,h,k): s("whoosh",t-.2,.35)
    s("pop",h+.25,.3)
    for i in range(3): s("tick",h+.8+i*.35,.4);s("pop",h+.8+i*.35,.2)
    s("pop",k+.25,.35);s("pop",k+1.9,.35);s("riser",P0-.7,.25);s("impact",P0,.6);s("shimmer",P0+.1,.3)
    json.dump(dict(base=wd+"/base.mov",out=wd+"/PAKQU02_draf_v1.mp4",fps=30,insert=dict(at=round(P0-.02,3),dur=round(T-end,3)),
      broll=[dict(src=wd+"/pack.mp4",start=P0,dur=PACK+.4)],overlay=wd+"/overlay.mov",sfx=x),open(H/"compose.json","w"),indent=1)
    print(o,T)
