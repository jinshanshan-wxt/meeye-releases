"""每日英语听力 (com.qianyan2.ting.en): official Play / launcher art (dial + blue sector + knob, dot, speaker grille), unaltered,
scaled into the Meeye squircle; the official rounded-rect edge is replaced by its own light-grey base extended outward."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.environ.get("MEEYE_ROOT", os.path.abspath(os.path.join(HERE, "..", "..")))
# Offline art regeneration only (not used by CI). Sources live under MEEYE_ROOT (refs/, apk/ + resmap.json); output goes to icons/.
import numpy as np, meeye_style as ms
from PIL import Image, ImageDraw, ImageFilter
SRC=os.path.join(ROOT,'refs','r13','play_ting.png')
def make(fill=0.84, out=None):
    art=Image.open(SRC).convert('RGBA').crop((6,6,506,506)); A=np.array(art).astype(float)
    # official base gradient: column strip just inside the edge, per row
    strip=A[:,14:26,:3]; prof=np.median(strip,axis=1)          # 500x3
    ys=np.arange(500); good=(ys>40)&(ys<460)
    k=np.polyfit(ys[good],prof[good].mean(-1),1)                  # linear vertical shading
    N=int(round(500/fill)); off=(N-500)//2
    yy=np.arange(N)-off; base=np.polyval(k,yy)
    tint=prof[good].mean(0)-prof[good].mean()                    # slight warm/cool tint of the official grey
    can=np.ones((N,N,3))*(base[:,None,None]+tint[None,None,:])
    # inset rounded-rect mask of the official art (drop its own edge/border), feathered
    m=Image.new('L',(500,500),0); ImageDraw.Draw(m).rounded_rectangle((10,10,489,489),radius=100,fill=255)
    m=np.array(m.filter(ImageFilter.GaussianBlur(4))).astype(float)[...,None]/255*(A[...,3:4]/255)
    reg=can[off:off+500,off:off+500]; can[off:off+500,off:off+500]=A[...,:3]*m+reg*(1-m)
    img=Image.fromarray(np.clip(can,0,255).astype(np.uint8),'RGB').convert('RGBA')
    res=ms.render_art(img,scale=1.0)
    if out: res.save(out)
    return res
if __name__=='__main__':
    make(out=os.path.join(ROOT,'icons','ting_en_old.png')); print('ok')
