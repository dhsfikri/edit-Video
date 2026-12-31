"""B-roll herba dari penjanaan 2 (crop elak sachet salah). broll.py <src> <outdir>"""
import cv2,sys,subprocess,numpy as np
src,out=sys.argv[1:3]
K=720/230  # koordinat crop dalam unit lebar 230
SH=[("tongkat",12.5,(40,14,186),(48,38,166)),("ginseng",13.5,(0,0,230),(38,42,192)),("safed",14.4,(48,199,118),(55,205,108))]
c=cv2.VideoCapture(src)
for n,t,a,b in SH:
    c.set(cv2.CAP_PROP_POS_MSEC,t*1000); ok,f=c.read(); assert ok
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","24","-i","-","-vf","unsharp=5:5:0.6,noise=alls=5:allf=t,scale=out_color_matrix=bt709","-c:v","libx264","-crf","12","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",f"{out}/{n}.mp4"],stdin=subprocess.PIPE)
    for i in range(30):
        u=i/29; x,y,w=[(p0+(p1-p0)*u)*K for p0,p1 in zip(a,b)]
        x+=2*np.sin(i/5); s=1080/w
        x=min(max(x,0),720-w); y=min(max(y,0),1280-w*16/9)
        p.stdin.write(cv2.warpAffine(f,np.float32([[s,0,-x*s],[0,s,-y*s]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).tobytes())
    p.stdin.close();p.wait()
