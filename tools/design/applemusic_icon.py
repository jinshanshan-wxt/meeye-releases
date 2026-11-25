"""Apple Music (com.apple.android.music), t57u: the 2025 official icon went black-on-white.
apple_music      = the pack's OWN artwork (glyph, position, shading pixel-identical), recoloured: white base, glossy black note.
apple_music_new  = alternate: same palette, but the new official note shape (app 7.0.3 monochrome vector, verbatim)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.environ.get("MEEYE_ROOT", os.path.abspath(os.path.join(HERE, "..", "..")))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
# Offline art regeneration only (not used by CI). Sources live under MEEYE_ROOT (refs/, apk/, decoded/ + resmap.json); output goes to the repo's icons/.
import json
import numpy as np, meeye_style as ms
from PIL import Image
from scipy import ndimage as ndi
from trace import mask_to_path
from recolor_pack import hexc, load, lum, split, interior, remap, grad_y
BASE=('#ffffff','#e2e4e9')      # light base (top -> shaded bottom)
NOTE=('#4a4b50','#0b0b0d')      # glossy black note, lighter top -> near-black bottom

def recolour(src, dst, vector=False):
    """Pack art -> black/white. Soft per-pixel unmixing (no threshold, no re-trace): every pixel is modelled as
    pink-base*(1-t) + white-note*t, with both colours estimated locally, so the pack's own anti-aliasing is kept."""
    a=load(src); rgb=a[...,:3]; mx=rgb.max(-1); sat=(mx-rgb.min(-1))/np.maximum(mx,1)
    inside=a[...,3]>250
    core_n=(sat<0.12)&inside                                       # unambiguous note pixels
    core_b=(sat>0.70)&inside                                       # unambiguous pink-base pixels
    core_n=ndi.binary_erosion(core_n,iterations=1); core_b=ndi.binary_erosion(core_b,iterations=1)
    def fill(mask):                                                # nearest-core colour field, lightly smoothed
        idx=ndi.distance_transform_edt(~mask,return_distances=False,return_indices=True)
        f=rgb[idx[0],idx[1]]; return ndi.gaussian_filter(f,(1.0,1.0,0))*(~mask)[...,None]+f*mask[...,None]
    N=fill(core_n); B=fill(core_b)
    v=N-B; t=((rgb-B)*v).sum(-1)/np.maximum((v*v).sum(-1),1.0)
    t=np.clip(t,0,1)*inside
    if vector:                                                     # optional: the traced-vector variant (apple_music_vector)
        tu=t; dpath,_=mask_to_path(tu,up=4,blur=0.5,thresh=0.5); t=ms.glyph_alpha(f'<path d="{dpath}" fill-rule="evenodd"/>')
    # base: pack light squircle template + the pack art's own glyph drop shadow (from the pink base luminance)
    tpl=np.array(ms.render2(np.zeros((192,192)),BASE,glyph_rgb=np.zeros((192,192,3)),sh_alpha=0)).astype(float)
    Lb=lum(B); inn=interior(a,3); far=inn&~ndi.binary_dilation(t>0.2,iterations=14)
    yy,xx=np.mgrid[0:192,0:192]; A=np.c_[np.ones(far.sum()),yy[far],xx[far],yy[far]**2]
    cf=np.linalg.lstsq(A,Lb[far],rcond=None)[0]; ref=cf[0]+cf[1]*yy+cf[2]*xx+cf[3]*yy**2
    shade=np.where(inn,np.clip(Lb/np.maximum(ref,1),0.55,1),1.0); shade=1-(1-shade)*0.75
    newbg=tpl[...,:3]*shade[...,None]
    ys=np.where(t.max(1)>0.5)[0]
    Ln=lum(N); gl=np.clip((Ln-170)/85,0,1)[...,None]               # note's own light shading -> gloss
    note=grad_y(hexc(NOTE[0]),hexc(NOTE[1]),ys.min(),ys.max())*(0.85+0.15*gl)
    out=newbg*(1-t[...,None])+note*t[...,None]
    Image.fromarray(np.dstack([np.clip(out,0,255),tpl[...,3]]).astype(np.uint8),'RGBA').save(dst)
    return t

D=open(os.path.join(ROOT,'refs','r17','am_note_path.txt')).read().strip()
X0,X1,Y0,Y1=556.0,1154.8,497.3,1300.0
def body(dx,dy,s): return f'<g transform="translate({dx:.3f} {dy:.3f}) scale({s:.5f})"><path d="{D}" fill="#fff"/></g>'
def vcentre(a):
    ys,xs=np.where(a>0.5); return ((xs.min()+xs.max()+1)/2+xs.mean()+.5)/2, ((ys.min()+ys.max()+1)/2+ys.mean()+.5)/2
def new_shape(dst, height=100, bg=None, pink=False):
    bg=bg or BASE
    s=height/(Y1-Y0); dx=96-(X0+X1)/2*s; dy=96-(Y0+Y1)/2*s
    for _ in range(6):
        a=ms.glyph_alpha(body(dx,dy,s)); vx,vy=vcentre(a); dx+=96-vx; dy+=95.5-vy
    a=ms.glyph_alpha(body(dx,dy,s)); ys,xs=np.where(a>0.5)
    yy=np.arange(192)[:,None].repeat(192,1).astype(float); u=np.clip((yy-ys.min())/(ys.max()-ys.min()),0,1)
    if pink: ms.render2(a,bg,gtint='#f1f1f4',sh_alpha=0.22).save(dst)     # t56u pink redesign: white note on pink
    else:
        g=ms.lerp(hexc(NOTE[0]),hexc(NOTE[1]),u)
        ms.render2(a,bg,glyph_rgb=g,sh_alpha=0.18).save(dst)
    return (xs.min(),xs.max(),ys.min(),ys.max()),vcentre(a)
if __name__=='__main__':
    m=json.load(open(os.path.join(ROOT,'resmap.json')))
    t=recolour(os.path.join(ROOT,'apk')+'/'+m['apple_music'][0],os.path.join(REPO,'icons')+'/apple_music.png')
    print('main glyph vcentre',vcentre(t))
    recolour(os.path.join(ROOT,'apk')+'/'+m['apple_music'][0],os.path.join(REPO,'icons')+'/apple_music_vector.png',vector=True)
    print('apple_music_new',new_shape(os.path.join(REPO,'icons')+'/apple_music_new.png'))
    # t62u: the user wants the pink versions back as extras (not mapped)
    print('apple_music_pink_new',new_shape(os.path.join(REPO,'icons')+'/apple_music_pink_new.png',bg=('#fb5c74','#fa233b'),pink=True))
    print('apple_music_red_new',new_shape(os.path.join(REPO,'icons')+'/apple_music_red_new.png',bg=('#f5254e','#f01a37'),pink=True))
