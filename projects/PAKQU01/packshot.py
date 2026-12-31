"""Packshot produk 1080x1920. Guna: packshot.py <gambar> <out.mp4> <saat>"""
import cv2,sys,subprocess,numpy as np
im=cv2.imread(sys.argv[1]);h,w=im.shape[:2];n=int(float(sys.argv[3])*30)
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-c:v","libx264","-crf","12","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-vf","scale=out_color_matrix=bt709",sys.argv[2]],stdin=subprocess.PIPE)
for i in range(n):
    t=i/30; z=1+.05*t/(n/30)+.35*np.exp(-t*14)
    s=1920/h*z; M=np.float32([[s,0,540-s*(w*.519)],[0,s,960-s*h/2]])
    f=cv2.warpAffine(im,M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    p.stdin.write(f.tobytes())
p.stdin.close();sys.exit(p.wait())
