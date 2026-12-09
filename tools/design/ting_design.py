"""每日英语听力 redesign (t47u): vector glyphs inspired by the official dial (track ring, blue quarter arc 12->3 o'clock,
knob with marker, blue dot, speaker grille). Meeye squircle via render2."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.environ.get("MEEYE_ROOT", os.path.abspath(os.path.join(HERE, "..", "..")))
# Offline art regeneration only (not used by CI). Sources live under MEEYE_ROOT (refs/, apk/ + resmap.json); output goes to icons/.
import math
import numpy as np, meeye_style as ms
from PIL import Image
WHITEBG=('#ffffff','#e4e8f0'); C=96.0
def P(r,a,cx=C,cy=C):  # a: degrees clockwise from 12 o'clock
    t=math.radians(a); return cx+r*math.sin(t), cy-r*math.cos(t)
def sector(r0,r1,a0,a1,cx=C,cy=C):
    large=1 if (a1-a0)%360>180 else 0
    x0,y0=P(r1,a0,cx,cy); x1,y1=P(r1,a1,cx,cy); x2,y2=P(r0,a1,cx,cy); x3,y3=P(r0,a0,cx,cy)
    return f'M{x0:.2f},{y0:.2f}A{r1},{r1} 0 {large} 1 {x1:.2f},{y1:.2f}L{x2:.2f},{y2:.2f}A{r0},{r0} 0 {large} 0 {x3:.2f},{y3:.2f}Z'
def ring(r0,r1,cx=C,cy=C):
    return f'M{cx-r1},{cy}a{r1},{r1} 0 1 0 {2*r1},0a{r1},{r1} 0 1 0 {-2*r1},0ZM{cx-r0},{cy}a{r0},{r0} 0 1 1 {2*r0},0a{r0},{r0} 0 1 1 {-2*r0},0Z'
def grille(cx,cy,n=3,step=5.2,r=1.5,fill='#c3cad6'):
    s=''
    for i in range(-n,n+1):
        for j in range(-n,n+1):
            if (i*i+j*j)<=n*n+1: s+=f'<circle cx="{cx+i*step:.2f}" cy="{cy+j*step:.2f}" r="{r}" fill="{fill}"/>'
    return s
BLUE='<linearGradient id="bl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a9cff"/><stop offset="1" stop-color="#0a6fe0"/></linearGradient>'
KNOB='<linearGradient id="kn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#e9edf3"/></linearGradient>'
TRK='<linearGradient id="tk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6eaf0"/><stop offset="1" stop-color="#d8dde6"/></linearGradient>'
KSH='<radialGradient id="ks" cx="0.5" cy="0.56" r="0.5"><stop offset="0.80" stop-color="#1f3350" stop-opacity="0.16"/><stop offset="1" stop-color="#1f3350" stop-opacity="0"/></radialGradient>'

def variant_a():
    """A: white base; light track ring with a blue quarter arc (12->3 o'clock), white knob + blue marker pointing at the arc end;
    small blue dot top-left and a grille cluster bottom-right on the diagonal (balanced)."""
    R0,R1=40,56
    s=f'<path d="{ring(R0,R1)}" fill="url(#tk)" fill-rule="evenodd"/>'
    s+=f'<path d="{sector(R0,R1,0,90)}" fill="url(#bl)"/>'
    s+=f'<circle cx="{C}" cy="{C+1.6}" r="38" fill="url(#ks)"/>'
    s+=f'<circle cx="{C}" cy="{C}" r="31" fill="url(#kn)" stroke="#d3d9e2" stroke-width="1"/>'
    s+=f'<rect x="{C+15}" y="{C-2.6}" width="13" height="5.2" rx="2.6" fill="url(#bl)"/>'
    s+=f'<circle cx="38" cy="38" r="5.2" fill="url(#bl)"/>'+grille(152,152,n=3,step=3.9,r=1.2,fill='#bcc4d1')
    return s, BLUE+KNOB+TRK+KSH, WHITEBG
def variant_b():
    """B: official blue gradient base; translucent white track, solid white quarter arc, white knob with blue marker."""
    R0,R1=40,56
    s=f'<path d="{ring(R0,R1)}" fill="#ffffff" fill-opacity="0.26" fill-rule="evenodd"/>'
    s+=f'<path d="{sector(R0,R1,0,90)}" fill="#ffffff"/>'
    s+=f'<circle cx="{C}" cy="{C+1.8}" r="38" fill="url(#ks)"/>'
    s+=f'<circle cx="{C}" cy="{C}" r="31" fill="url(#kn)"/>'
    s+=f'<rect x="{C+15}" y="{C-2.6}" width="13" height="5.2" rx="2.6" fill="url(#bl)"/>'
    s+=f'<circle cx="38" cy="38" r="5.2" fill="#ffffff"/>'+grille(152,152,n=3,step=3.9,r=1.2,fill='#ffffff').replace('fill="#ffffff"/>','fill="#ffffff" fill-opacity="0.45"/>')
    return s, BLUE+KNOB+KSH.replace('#1f3350','#03306a').replace('0.16','0.17'), ('#2b93f5','#0670dc')
def variant_c():
    """C: white base, headphones: the band is the dial's track arc with the blue progress segment, two blue ear cups,
    and a small knob with marker in the middle (listening + dial)."""
    R0,R1=46,58; cy=C+10
    s=f'<path d="{sector(R0,R1,-118,118,C,cy)}" fill="url(#tk)"/>'
    s+=f'<path d="{sector(R0,R1,0,90,C,cy)}" fill="url(#bl)"/>'
    for sx in (-1,1):
        x=C+sx*52
        s+=f'<rect x="{x-11}" y="{cy-6}" width="22" height="40" rx="10" fill="url(#bl)"/>'
    s+=f'<circle cx="{C}" cy="{cy+1.6}" r="27" fill="url(#ks)"/>'
    s+=f'<circle cx="{C}" cy="{cy}" r="21" fill="url(#kn)" stroke="#d3d9e2" stroke-width="1"/>'
    s+=f'<rect x="{C+9}" y="{cy-2.3}" width="9.5" height="4.6" rx="2.3" fill="url(#bl)"/>'
    return s, BLUE+KNOB+TRK+KSH, WHITEBG

def vcentre(a):
    m=a>0.5; ys,xs=np.where(m); return ((xs.min()+xs.max()+1)/2+xs.mean()+.5)/2, ((ys.min()+ys.max()+1)/2+ys.mean()+.5)/2
def build(fn, centre=True):
    s,defs,bg=fn()
    dx=dy=0.0
    if centre:
        for _ in range(4):
            g=f'<g transform="translate({dx:.3f},{dy:.3f})">{s}</g>'; a=ms.glyph_layer(g,defs)[1]
            vx,vy=vcentre(a); dx+=96.0-vx; dy+=95.5-vy
    g=f'<g transform="translate({dx:.3f},{dy:.3f})">{s}</g>'
    rgb,a=ms.glyph_layer(g,defs)
    return ms.render2(a,bg,glyph_rgb=rgb,sh_alpha=0.22 if bg==WHITEBG else 0.25), (dx,dy), a
if __name__=='__main__':
    for n,f,c in [('ting_en',variant_b,False)]:   # variant B was picked (A / C kept for reference)
        im,d,a=build(f,c); im.save(os.path.join(ROOT,'icons',f'{n}.png')); print(n,'shift',d,'vcentre',vcentre(a))
