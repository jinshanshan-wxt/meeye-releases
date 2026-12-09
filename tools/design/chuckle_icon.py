"""Chuckle for Twitter/X (app.jjyy.chuckle): the app's own bird (official adaptive-icon foreground paths, shapes unaltered),
restyled for Meeye: soft gradient fills, pack squircle/rim/shadow. A = warm cream base (official), B = Twitter blue base."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.environ.get("MEEYE_ROOT", os.path.abspath(os.path.join(HERE, "..", "..")))
# Offline art regeneration only (not used by CI). Sources live under MEEYE_ROOT (refs/, apk/ + resmap.json); output goes to icons/.
import json
import numpy as np, meeye_style as ms
P=json.load(open(os.path.join(ROOT,'refs','r15','chuckle_paths.json')))   # body, beak, eye, eye-glint, wing (108 viewport)
DEFS=('<radialGradient id="cb" cx="0.40" cy="0.30" r="0.80"><stop offset="0" stop-color="#fff4a8"/><stop offset="0.55" stop-color="#ffe35a"/><stop offset="1" stop-color="#f5c632"/></radialGradient>'
      '<linearGradient id="ck" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6bd72"/><stop offset="1" stop-color="#df9a48"/></linearGradient>'
      '<linearGradient id="cw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#efcc36"/><stop offset="1" stop-color="#e0b51f"/></linearGradient>')
FILL=['url(#cb)','url(#ck)','#15161a','#ffffff','url(#cw)']
def body(dx,dy,s):
    g=''.join(f'<path d="{p["d"]}" fill="{f}"/>' for p,f in zip(P,FILL))
    return f'<g transform="translate({dx:.3f} {dy:.3f}) scale({s:.5f})">{g}</g>'
def vcentre(a):
    m=a>0.5; ys,xs=np.where(m); return ((xs.min()+xs.max()+1)/2+xs.mean()+.5)/2, ((ys.min()+ys.max()+1)/2+ys.mean()+.5)/2
def make(bg, width=126, sh=0.22):
    # bird extent in the 108 viewport ~ x 30.3..82.1
    s=width/51.8; dx=96-56.2*s; dy=96-54.2*s
    for _ in range(5):
        a=ms.glyph_layer(body(dx,dy,s),DEFS)[1]; vx,vy=vcentre(a); dx+=96-vx; dy+=95.5-vy
    rgb,a=ms.glyph_layer(body(dx,dy,s),DEFS)
    ys,xs=np.where(a>0.5)
    return ms.render2(a,bg,glyph_rgb=rgb,sh_alpha=sh), (xs.min(),xs.max(),ys.min(),ys.max()), vcentre(a)
CREAM=('#fffdf5','#f4ead0'); BLUE=('#38a9f5','#0d84d8')
if __name__=='__main__':
    for n,bg,sh in [('chuckle',CREAM,0.20)]:
        im,bb,vc=make(bg,sh=sh); im.save(os.path.join(ROOT,'icons',f'{n}.png')); print(n,'bbox',bb,'vcentre',vc)
