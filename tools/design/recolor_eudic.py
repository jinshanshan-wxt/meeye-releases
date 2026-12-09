"""t48u: recolour the pack's eudic_dictionary to ting_en (B)'s blue, keeping its artwork pixel-identical otherwise.
Each pixel is modelled as a*bg_eudic(y) + w*white (least squares over RGB) and rebuilt as a*bg_ting(y) + w*white."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.environ.get("MEEYE_ROOT", os.path.abspath(os.path.join(HERE, "..", "..")))
# Offline art regeneration only (not used by CI). Sources live under MEEYE_ROOT (refs/, apk/ + resmap.json); output goes to icons/.
import numpy as np
from PIL import Image
def hexc(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in (0,2,4)],float)
TING=('#2b93f5','#0670dc'); GRAD_Y=(8,146)            # ting_en bg (meeye_style.render2 gradient)
def ting_bg(H=192):
    t=np.clip((np.arange(H)-GRAD_Y[0])/(GRAD_Y[1]-GRAD_Y[0]),0,1)[:,None]; return hexc(TING[0])+(hexc(TING[1])-hexc(TING[0]))*t
EUDIC=('#34adff','#2385ff')                               # measured pack eudic_dictionary bg: same render2-style gradient, y 8..146
def eudic_bg(a=None):
    t=np.clip((np.arange(192)-GRAD_Y[0])/(GRAD_Y[1]-GRAD_Y[0]),0,1)[:,None]; return hexc(EUDIC[0])+(hexc(EUDIC[1])-hexc(EUDIC[0]))*t, None
def recolour(src,dst):
    a=np.array(Image.open(src).convert('RGBA')).astype(float); rgb=a[...,:3]
    be,_=eudic_bg(a); bt=ting_bg()
    B=be[:,None,:].repeat(192,1); W=np.full(3,255.0)
    # solve p = x*B + w*W per pixel (2 unknowns, 3 eq.)
    BB=(B*B).sum(-1); BW=(B*W).sum(-1); WW=(W*W).sum(); pB=(rgb*B).sum(-1); pW=(rgb*W).sum(-1)
    det=BB*WW-BW*BW; x=(pB*WW-pW*BW)/det; w=(BB*pW-BW*pB)/det
    out=x[...,None]*bt[:,None,:]+w[...,None]*W
    res=out+(rgb-(x[...,None]*B+w[...,None]*W))         # keep the model residual (exact shading detail)
    Image.fromarray(np.dstack([np.clip(res,0,255),a[...,3]]).round().astype(np.uint8),'RGBA').save(dst)
if __name__=='__main__':
    import json; m=json.load(open(os.path.join(ROOT,'resmap.json')))
    src=os.path.join(ROOT,'apk')+os.sep+m['eudic_dictionary'][0]
    a=np.array(Image.open(src).convert('RGBA')).astype(int); be,_=eudic_bg()
    print('eudic bg model vs pixels (x=30):',[(y,np.round(be[y]).astype(int).tolist(),a[y,30,:3].tolist()) for y in (30,60,96,130,150)])
    print('ting bg y=8 / 96 / 183:',[np.round(ting_bg()[y]).astype(int).tolist() for y in (8,96,183)])
    recolour(src,os.path.join(ROOT,'icons','eudic_dictionary.png')); print('ok')
