"""SFX sintetik (tiada isu hak cipta) -> projects/PAKQU01/sfx/"""
import numpy as np,wave
from pathlib import Path
R=48000;O=Path(__file__).parent/"sfx";rng=np.random.default_rng(3)
T=lambda d:np.arange(int(d*R))/R
def save(n,x):
    x=np.atleast_2d(x); x=np.vstack([x,x]) if len(x)==1 else x
    x=x/np.abs(x).max()*.8
    w=wave.open(str(O/(n+".wav")),"wb");w.setnchannels(2);w.setsampwidth(2);w.setframerate(R)
    w.writeframes((x.T*32767).astype("<i2").tobytes());w.close()
def sweep(x,f):   # low-pass berubah-ubah, dua peringkat
    y=np.zeros_like(x);a=b=0.
    k=1-np.exp(-2*np.pi*f/R)
    for i in range(len(x)):
        a+=k[i]*(x[i]-a); b+=k[i]*(a-b); y[i]=a-b*.6
    return y
def whoosh(d):
    t=T(d);u=t/d;f=300+5500*np.sin(np.pi*u)**2
    y=sweep(rng.standard_normal(len(t)),f)*np.sin(np.pi*u**.8)**2
    return np.vstack([y*np.cos(u*np.pi/2)**.5,y*np.sin(u*np.pi/2)**.5])
save("whoosh",whoosh(.38));save("swish",whoosh(.2))
t=T(.12);save("pop",np.sin(2*np.pi*np.cumsum(380+900*np.exp(-t*60))/R)*np.exp(-t*38)*np.minimum(t/.002,1))
t=T(.05);save("tick",(np.sin(2*np.pi*2400*t)+.4*rng.standard_normal(len(t)))*np.exp(-t*140))
t=T(.7);save("impact",np.sin(2*np.pi*np.cumsum(48+110*np.exp(-t*22))/R)*np.exp(-t*6)+.35*sweep(rng.standard_normal(len(t)),900*np.exp(-t*8)+80)*np.exp(-t*14))
t=T(.7);u=t/.7;save("riser",sweep(rng.standard_normal(len(t)),200+6000*u**2)*u**2.2*np.minimum((.7-t)/.02,1))
t=T(1.4);save("shimmer",sum(np.where(t>i*.06,np.sin(2*np.pi*f*(t-i*.06))*np.exp(-np.maximum(t-i*.06,0)*4.5),0) for i,f in enumerate([1046.5,1318.5,1568,2093])))
