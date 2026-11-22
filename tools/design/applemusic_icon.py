"""Apple Music (com.apple.android.music), t57u: the 2025 official icon went black-on-white.
apple_music      = the pack's OWN artwork (glyph, position, shading pixel-identical), recoloured: white base, glossy black note.
apple_music_new  = alternate: same palette, but the new official note shape (app 7.0.3 monochrome vector, verbatim)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.environ.get("MEEYE_ROOT", os.path.abspath(os.path.join(HERE, "..", "..")))
# Offline art regeneration only (not used by CI). Sources live under MEEYE_ROOT (refs/, apk/ + resmap.json); output goes to icons/.
import json
import numpy as np, meeye_style as ms
from PIL import Image
from scipy import ndimage as ndi
from recolor_pack import hexc, load, lum, split, interior, remap, grad_y
BASE=('#ffffff','#e2e4e9')      # light base (top -> shaded bottom)
NOTE=('#4a4b50','#0b0b0d')      # glossy black note, lighter top -> near-black bottom

def recolour(src, dst):
    a=load(src); rgb=a[...,:3]; mx=rgb.max(-1); sat=(mx-rgb.min(-1))/np.maximum(mx,1)
    t0=np.clip((0.55-sat)/0.35,0,1)*interior(a)                 # whitish note vs saturated pink base
    bg=split(a,t0); Lb=lum(bg); inside=a[...,3]>250
    bs=(bg.max(-1)-bg.min(-1))/np.maximum(bg.max(-1),1)
    t=np.clip((bs-sat)/np.maximum(bs-0.2,0.2),0,1)*interior(a,5)   # linear unmixing for clean AA edges
    t=np.maximum(t,(t0>0.98)*1.0)
    # base: the pack's standard light squircle (same template as chatgpt/didi), plus the pack art's own glyph drop shadow
    tpl=np.array(ms.render2(np.zeros((192,192)),BASE,glyph_rgb=np.zeros((192,192,3)),sh_alpha=0)).astype(float)
    inn=interior(a,3); far=inn&~ndi.binary_dilation(t0>0.2,iterations=14)
    yy,xx=np.mgrid[0:192,0:192]; A=np.c_[np.ones(far.sum()),yy[far],xx[far],yy[far]**2]
    cf=np.linalg.lstsq(A,Lb[far],rcond=None)[0]; ref=cf[0]+cf[1]*yy+cf[2]*xx+cf[3]*yy**2   # smooth pink base, no glyph shadow
    shade=np.where(inn&~(t0>0.5),np.clip(Lb/np.maximum(ref,1),0.55,1),1.0)
    shade=1-(1-shade)*0.75                                       # pink->white: keep the shadow but a touch softer
    newbg=tpl[...,:3]*shade[...,None]
    ys=np.where(t.max(1)>0.5)[0]
    Lg=lum(rgb); gl=np.clip((Lg-170)/85,0,1)[...,None]          # note's own light shading -> gloss
    note=grad_y(hexc(NOTE[0]),hexc(NOTE[1]),ys.min(),ys.max())*(0.85+0.15*gl)
    out=newbg*(1-t[...,None])+note*t[...,None]
    Image.fromarray(np.dstack([np.clip(out,0,255),tpl[...,3]]).astype(np.uint8),'RGBA').save(dst)
    return t

D=open(os.path.join(ROOT,'refs','r17','am_note_path.txt')).read().strip()
X0,X1,Y0,Y1=556.0,1154.8,497.3,1300.0
def body(dx,dy,s): return f'<g transform="translate({dx:.3f} {dy:.3f}) scale({s:.5f})"><path d="{D}" fill="#fff"/></g>'
def vcentre(a):
    ys,xs=np.where(a>0.5); return ((xs.min()+xs.max()+1)/2+xs.mean()+.5)/2, ((ys.min()+ys.max()+1)/2+ys.mean()+.5)/2
def new_shape(dst, height=100):
    s=height/(Y1-Y0); dx=96-(X0+X1)/2*s; dy=96-(Y0+Y1)/2*s
    for _ in range(6):
        a=ms.glyph_alpha(body(dx,dy,s)); vx,vy=vcentre(a); dx+=96-vx; dy+=95.5-vy
    a=ms.glyph_alpha(body(dx,dy,s)); ys,xs=np.where(a>0.5)
    yy=np.arange(192)[:,None].repeat(192,1).astype(float); u=np.clip((yy-ys.min())/(ys.max()-ys.min()),0,1)
    g=ms.lerp(hexc(NOTE[0]),hexc(NOTE[1]),u)
    ms.render2(a,BASE,glyph_rgb=g,sh_alpha=0.18).save(dst)
    return (xs.min(),xs.max(),ys.min(),ys.max()),vcentre(a)
if __name__=='__main__':
    m=json.load(open(os.path.join(ROOT,'resmap.json')))
    t=recolour(os.path.join(ROOT,'apk')+os.sep+m['apple_music'][0],os.path.join(ROOT,'icons','apple_music.png'))
    print('main glyph vcentre',vcentre(t))
    print('apple_music_new',new_shape(os.path.join(ROOT,'icons','apple_music_new.png')))
