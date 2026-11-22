"""giffgaff (com.giffgaffmobile.controller/.MainActivity): official wordmark path from the app's adaptive-icon foreground
(res ic_launcher_foreground, v21.0.1), unaltered, white on the official near-black base (#181818) in Meeye style."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.environ.get("MEEYE_ROOT", os.path.abspath(os.path.join(HERE, "..", "..")))
# Offline art regeneration only (not used by CI). Sources live under MEEYE_ROOT (refs/, apk/ + resmap.json); output goes to icons/.
import numpy as np, meeye_style as ms
D=open(os.path.join(ROOT,'refs','r14','gg_path.txt')).read().strip()
RAW_W,RAW_H=3283.0,954.0            # raw path extent (group scale is uniform once the 3287x956 viewport is squared)
BG=('#36373b','#141415'); TINT='#d6d8dc'
def vcentre(a):
    m=a>0.5; ys,xs=np.where(m); return ((xs.min()+xs.max()+1)/2+xs.mean()+.5)/2, ((ys.min()+ys.max()+1)/2+ys.mean()+.5)/2
def svg(width, dx, dy):
    s=width/RAW_W; return f'<path d="{D}" transform="translate({dx:.3f} {dy:.3f}) scale({s:.6f})"/>'
def make(width=124, out=None):
    dx,dy=96-width/2, 96-RAW_H*width/RAW_W/2
    for _ in range(5):
        a=ms.glyph_alpha(svg(width,dx,dy)); vx,vy=vcentre(a); ys,xs=np.where(a>0.5)
        dx+=95.5-(xs.min()+xs.max())/2; dy+=95.5-vy      # wordmark: equal L/R margins; vertical by the visual-centre rule (descenders)
    a=ms.glyph_alpha(svg(width,dx,dy)); im=ms.render2(a,BG,gtint=TINT)
    if out: im.save(out)
    ys,xs=np.where(a>0.5); return im,(xs.min(),xs.max(),ys.min(),ys.max()),vcentre(a)
if __name__=='__main__':
    im,bb,vc=make(out=os.path.join(ROOT,'icons','giffgaff.png')); print('bbox',bb,'vcentre',vc)
