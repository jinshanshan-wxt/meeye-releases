"""t42u: keep the pack's own DiDi / Speedtest artwork (glyph, position, shading, layout pixel-identical) and only recolour to the official palettes."""
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
def hexc(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in (0,2,4)],float)
def load(p): return np.array(Image.open(p).convert('RGBA')).astype(float)
def lum(c): return c[...,0]*.299+c[...,1]*.587+c[...,2]*.114
def split(a, t):
    """t = glyph weight (0 bg .. 1 glyph). Returns bg estimate (glyph pixels inpainted from nearest bg)."""
    rgb=a[...,:3]; bgmask=(t<0.03)&(a[...,3]>0)
    idx=ndi.distance_transform_edt(~bgmask,return_distances=False,return_indices=True)
    bg=rgb[idx[0],idx[1]]
    return ndi.gaussian_filter(bg,(1.2,1.2,0))*(~bgmask)[...,None]+bg*bgmask[...,None]
def interior(a, inset=7):
    return ndi.binary_erosion(a[...,3]>250, iterations=inset)
def remap(L, lo, hi, c_lo, c_hi):
    u=np.clip((L-lo)/max(hi-lo,1e-6),0,1)[...,None]; return c_lo+(c_hi-c_lo)*u
def grad_y(top, bot, y0, y1, H=192, W=192):
    u=np.clip((np.arange(H)-y0)/(y1-y0),0,1)[:,None,None]; return np.broadcast_to(top+(bot-top)*u,(H,W,3))

def didi(src, dst):
    a=load(src); rgb=a[...,:3]; mx=rgb.max(-1); sat=(mx-rgb.min(-1))/np.maximum(mx,1)
    t0=np.clip((0.72-sat)/0.36,0,1)*interior(a)         # rough: whitish glyph vs saturated orange base
    bg=split(a,t0); Lb=lum(bg); inside=a[...,3]>250
    bs=(bg.max(-1)-bg.min(-1))/np.maximum(bg.max(-1),1)   # local base saturation -> linear unmixing for clean anti-aliased edges
    t=np.clip((bs-sat)/np.maximum(bs-0.32,0.2),0,1)*interior(a,5)
    t=np.maximum(t,(t0>0.98)*1.0)                         # glyph core stays solid; unmixing only refines the edges
    lo,hi=np.percentile(Lb[inside],2),np.percentile(Lb[inside],99.5)
    newbg=remap(Lb,lo,hi,hexc('#d3d7df'),hexc('#ffffff'))  # orange base luminance -> white base (shadow/rim shading kept)
    Lg=lum(rgb); gl=np.clip((Lg-150)/105,0,1)[...,None]   # glyph's own top-light/bottom-pink shading
    org=grad_y(hexc('#ff7a1c'),hexc('#fe5200'),45,150)
    newg=org*(0.9+0.1*gl)
    out=newbg*(1-t[...,None])+newg*t[...,None]
    Image.fromarray(np.dstack([np.clip(out,0,255),a[...,3]]).astype(np.uint8),'RGBA').save(dst)

def speedtest(src, dst):
    a=load(src); rgb=a[...,:3]; mx=rgb.max(-1); sat=(mx-rgb.min(-1))/np.maximum(mx,1); L=lum(rgb)
    t0=np.clip((L-150)/70,0,1)*np.clip((0.45-sat)/0.3,0,1)*interior(a)   # rough: white/mint gauge + needle
    bg=split(a,t0); Lb=lum(bg); inside=a[...,3]>250
    t=np.clip((L-Lb)/np.maximum(235-Lb,20),0,1)*interior(a,5)          # linear unmixing against the local base
    t=np.maximum(t,(t0>0.98)*1.0)
    lo,hi=np.percentile(Lb[inside],1),np.percentile(Lb[inside],99.5)
    newbg=remap(Lb,lo,hi,hexc('#0e0f1c'),hexc('#3a3c58'))   # teal tones (incl. inner disc, shadow, rim) -> official navy tones
    newg=np.broadcast_to(hexc('#ffffff'),rgb.shape)*(0.94+0.06*np.clip((L-200)/55,0,1))[...,None]
    out=newbg*(1-t[...,None])+newg*t[...,None]
    Image.fromarray(np.dstack([np.clip(out,0,255),a[...,3]]).astype(np.uint8),'RGBA').save(dst)

if __name__=='__main__':
    # Offline art regeneration only (not used by CI). MEEYE_ROOT/refs/r12 holds the pack's original
    # didi / speedtest PNGs (same bytes as the APK's didi_old / speedtest_old); output goes to icons/.
    import os
    HERE=os.path.dirname(os.path.abspath(__file__))
    ROOT=os.environ.get("MEEYE_ROOT", os.path.abspath(os.path.join(HERE, "..", "..")))
    R=os.path.join(ROOT,"refs","r12"); OUT=os.path.join(ROOT,"icons")
    didi(os.path.join(R,"pack_didi.png"), os.path.join(OUT,"didi.png"))
    speedtest(os.path.join(R,"pack_speedtest.png"), os.path.join(OUT,"speedtest.png"))
    print('ok')
