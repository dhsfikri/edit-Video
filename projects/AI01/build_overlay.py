"""Guna: python3 build_overlay.py DIR overlay.html"""
import json,sys
S=sys.argv[1]; t=json.load(open(f"{S}/tl2.json")); W=[]
fix={"threads?":"Threads?","Threads.":"Threads.","seller,":"Seller,","Azam":"azam","slow.":"slow?","minggu":"Minggu","sale":"sale","Code":"Kod","Early":"EARLY","Bird":"BIRD,"}
for w in t["words"]:
    if w["w"]=="-book": W[-1].update(w="ebook",e=w["e"]); continue
    W.append({**w,"w":fix.get(w["w"],w["w"])})
at=lambda x:next(w["s"] for w in W if w["w"]==x)
for w,n in zip(W[[w["w"] for w in W].index("ebook"):][1:3],("Sale","Pertama")): w["w"]=n
cta=at("Cara")-0.1; T=t["total"]
E=dict(duration=T,series="TIPS JUALAN",episode="02",hookEnd=5.05,go="Link di bio",cta=cta,code=at("Kod")-0.05,price=at("RM12.")-0.5,
 cards=[dict(n=1,kw="TAHUN BARU",t=6.75,end=9.2,line="Tahun baru, semua orang ada azam baru.",q="Seller, azam jualan awak apa?"),
        dict(n=2,kw="BALIK SEKOLAH",t=9.7,end=12.0,line="Duit mak ayah laju keluar minggu ni.",q="Sale awak naik ke slow?"),
        dict(n=3,kw="IShowSpeed",t=12.55,end=cta,line="Datang sekejap, satu negara bercakap.",q="Ada sehari je nak promote,<br>awak post apa?")],words=W)
open(f"{S}/ov/data.js","w").write("window.EDIT="+json.dumps(E,ensure_ascii=False)+";")
open(f"{S}/ov/index.html","w").write(open(sys.argv[2]).read().replace("__D__",str(T)))
print(cta,E["code"],E["price"],T)
