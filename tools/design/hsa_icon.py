"""国家医保服务平台 (cn.hsa.app/cn.hsa.app.login.ui.SplashActivity): the official CHS mark and 中国医疗保障 wordmark, vector-traced
from the app's launcher PNG (shapes unaltered; skyline backdrop dropped), white on the official blue in Meeye style.
A (yibao) = CHS + 中国医疗保障 ; B (yibao_chs) = CHS mark only."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.environ.get("MEEYE_ROOT", os.path.abspath(os.path.join(HERE, "..", "..")))
# Offline art regeneration only (not used by CI). Sources live under MEEYE_ROOT (refs/, apk/ + resmap.json); output goes to icons/.
import numpy as np, meeye_style as ms
from PIL import Image
from trace import mask_to_path
SRC=os.path.join(ROOT,'refs','r16','hsa_launcher.png')
BG=('#45a5f9','#1c6ce4'); TINT='#dfeaff'
a=np.array(Image.open(SRC).convert('RGB')).astype(float)
m=np.clip((a.min(-1)-185)/50,0,1)                     # white glyphs only (light-blue skyline stays out)
def band(y0,y1):
    mm=np.zeros_like(m); mm[y0:y1]=m[y0:y1]; return mm
CHS,cb=mask_to_path(band(150,295),up=2,blur=0.6)
TXT,tb=mask_to_path(band(310,392),up=2,blur=0.6)
def vcentre(al):
    k=al>0.5; ys,xs=np.where(k); return ((xs.min()+xs.max()+1)/2+xs.mean()+.5)/2, ((ys.min()+ys.max()+1)/2+ys.mean()+.5)/2
def glyph(paths, s, dx, dy):
    return ''.join(f'<path d="{d}" fill-rule="evenodd" transform="translate({dx:.3f} {dy:.3f}) scale({s:.5f})"/>' for d in paths)
def make(paths, x0,y0,x1,y1, width):
    s=width/(x1-x0); dx=96-(x0+x1)/2*s; dy=96-(y0+y1)/2*s
    for _ in range(5):
        al=ms.glyph_alpha(glyph(paths,s,dx,dy)); ys,xs=np.where(al>0.5)
        dx+=95.5-(xs.min()+xs.max())/2; dy+=95.5-(ys.min()+ys.max())/2      # bbox-centred (symmetric wordmark block)
    al=ms.glyph_alpha(glyph(paths,s,dx,dy)); ys,xs=np.where(al>0.5)
    return ms.render2(al,BG,gtint=TINT,sh_alpha=0.22),(xs.min(),xs.max(),ys.min(),ys.max())
if __name__=='__main__':
    x0=min(cb[0],tb[0]); x1=max(cb[2],tb[2])
    im,bb=make([CHS,TXT],x0,cb[1],x1,tb[3],width=124); im.save(os.path.join(ROOT,'icons','yibao.png')); print('yibao bbox',bb)
    im,bb=make([CHS],cb[0],cb[1],cb[2],cb[3],width=124); im.save(os.path.join(ROOT,'icons','yibao_chs.png')); print('yibao_chs bbox',bb)
