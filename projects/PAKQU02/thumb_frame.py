"""Frame thumbnail PAKQU02: tulisan kecil paket diganti dari gambar paket sebenar. thumb_frame.py <frame 6.6s> <out>"""
import sys,cv2,numpy as np
from pathlib import Path
f=cv2.imread(sys.argv[1]); r=cv2.imread(str(Path(__file__).parent/"rujukan/sachet-pakqu.jpg"))
P=[((280,930),(1212,885)),((765,758),(1812,793)),((290,1013),(1218,972)),((776,940),(1792,1010)),((298,1130),(1192,1108)),((820,1055),(1818,1150))]
d=np.float32([(x/3+240,y/3+720) for (x,y),_ in P]); k=1440/1320; s=np.float32([((x-1020)*k,y*k) for _,(x,y) in P])
H,_=cv2.findHomography(s,d); h,w=f.shape[:2]
W=cv2.warpPerspective(r,H,(w,h),flags=cv2.INTER_AREA)
poly=np.float32([((x-1020)*k,y*k) for x,y in [(1172,930),(1832,945),(1832,1158),(1172,1122)]]).reshape(-1,1,2)
m=np.zeros((h,w),np.uint8); cv2.fillConvexPoly(m,cv2.perspectiveTransform(poly,H).astype(np.int32),255)
hi=lambda a: np.percentile(a[m>0].astype(np.float32),75,axis=0)
W=np.clip(W.astype(np.float32)*(hi(f)/hi(W)),0,255)
a=(cv2.GaussianBlur(m,(0,0),2.2)/255.)[...,None]
cv2.imwrite(sys.argv[2],(f*(1-a)+W*a).astype(np.uint8))
