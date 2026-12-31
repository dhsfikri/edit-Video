"""PAKQU01: words.json -> data.js + compose.json. Guna: build.py <workdir>"""
import json,sys
from pathlib import Path
wd=sys.argv[1];H=Path(__file__).parent
W=json.load(open(wd+"/words.json"));END=16.767
def T(a,b,lines,bottom=1290,**k): return dict(start=a,end=b,bottom=bottom,lines=[[dict(t=t,text=x,k=c) for t,x,c in l] for l in lines],**k)
titles=[T(0,3.39,[[(.05,"DAH MASUK","bold"),(.25,"35?","box")],[(1.85,"CEK 3 BENDA NI","bold")]]),
 T(3.39,5.75,[[(3.42,"1","num"),(3.97,"KESIHATAN","box")]]),
 T(7.987,11.183,[[(8.0,"2","num"),(8.34,"TENAGA","box")]]),
 T(11.183,14.13,[[(11.2,"3","num"),(11.6,"CARA FIKIR","box")]]),
 T(14.13,END,[[(14.18,"JAGA DIRI","bold")],[(15.12,"UNTUK","bold"),(15.4,"KELUARGA","box")]]),
 dict(start=END,end=30,top=235,lines=[[dict(t=END+.25,text="KENALI PAK QU",k="bold")]])]
checks=dict(top=1020,end=7.987,items=[dict(t=5.8,text="Darah tinggi"),dict(t=6.72,text="Gula"),dict(t=7.33,text="Kolesterol")])
d=dict(duration=19.75,maxWords=3,subsEnd=END-.03,titles=titles,checks=checks,flash=[3.39,7.987,11.183,14.13,END],
 cta=dict(start=END+.6,text="Follow untuk info lanjut",top=345),words=W)
(H/"data.js").write_text("window.EDIT = "+json.dumps(d,ensure_ascii=False,indent=1)+";\n")
x=[]
def s(n,at,v): x.append(dict(src=str(H.resolve()/"sfx"/(n+".wav")),at=round(max(at,0),3),vol=v))
s("impact",0,.5);s("pop",.25,.35);s("swish",1.7,.3);s("pop",1.85,.35)
for t in(3.39,7.987,11.183,14.13): s("whoosh",t-.2,.4);s("impact",t,.35)
for t in(3.97,8.34,11.6,15.4): s("pop",t,.35)
for t in(5.8,6.72,7.33): s("tick",t,.4);s("pop",t,.25)
for t in(4.676,8.86,12.262,12.974): s("swish",t-.1,.25)
s("swish",10.02,.35)
s("riser",END-.7,.3);s("impact",END,.7);s("shimmer",END+.2,.3);s("pop",END+.6,.4)
json.dump(dict(base=wd+"/base.mov",out=wd+"/PAKQU01_draf_v1.mp4",fps=30,insert=dict(at=16.75,dur=2.95),
 broll=[dict(src=wd+"/kasut.mp4",start=10.133,dur=.7),dict(src=wd+"/pack.mp4",start=END,dur=3.4)],
 overlay=wd+"/overlay.mov",sfx=x),open(H/"compose.json","w"),indent=1)
