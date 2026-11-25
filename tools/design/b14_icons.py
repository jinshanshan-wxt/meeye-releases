"""Batch 14 (t59u-t63u): Stop, AppOpsNext, PETKIT, Samsung Phone/Messages/Camera/Calendar(+1..31), Clash Meta recolours."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.environ.get("MEEYE_ROOT", os.path.abspath(os.path.join(HERE, "..", "..")))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
# Offline art regeneration only (not used by CI). Sources live under MEEYE_ROOT (refs/, apk/, decoded/ + resmap.json); output goes to the repo's icons/.
import re, json
import numpy as np, meeye_style as ms
from PIL import Image
from scipy import ndimage as ndi
from trace import mask_to_path
from recolor_pack import hexc, load, lum, split, interior, remap, grad_y
W=ROOT+os.sep; OUT=os.path.join(REPO,'icons')+os.sep; R=os.path.join(ROOT,'refs','r21')+os.sep
def vcentre(a):
    ys,xs=np.where(a>0.5); return ((xs.min()+xs.max()+1)/2+xs.mean()+.5)/2, ((ys.min()+ys.max()+1)/2+ys.mean()+.5)/2
def centred(body, defs='', tgt=(96.0,95.5), it=6, mode='visual'):
    """body(dx,dy)->svg. Returns (rgb, alpha, dx, dy) with the glyph visually centred (or bbox-centred)."""
    dx=dy=0.0
    for _ in range(it):
        a=ms.glyph_layer(body(dx,dy),defs)[1]
        if mode=='bbox':
            ys,xs=np.where(a>0.5); vx,vy=(xs.min()+xs.max()+1)/2,(ys.min()+ys.max()+1)/2
        else: vx,vy=vcentre(a)
        dx+=tgt[0]-vx; dy+=tgt[1]-vy
    rgb,a=ms.glyph_layer(body(dx,dy),defs); return rgb,a,dx,dy
def lin(id_,c0,c1,x2=0,y2=1): return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c0}"/><stop offset="1" stop-color="{c1}"/></linearGradient>'
def mask_path(mask, up=4, blur=0.6):
    d,bb=mask_to_path(mask,up=up,blur=blur); return d,bb
def placed(d, bb, size, fill, dx=0, dy=0, extra=''):
    x0,y0,x1,y1=bb; s=size/max(x1-x0,y1-y0); tx=96+dx-(x0+x1)/2*s; ty=96+dy-(y0+y1)/2*s
    return f'<path d="{d}" fill-rule="evenodd" fill="{fill}" {extra} transform="translate({tx:.3f} {ty:.3f}) scale({s:.5f})"/>'
def save(img,name): img.save(OUT+name+'.png'); return name
info={}

# ---------- 1. Stop (io.github.burakgon.stop) : official octagon-with-bar path, red gradient base ----------
STOP_D=re.search(r' d="([^"]+)"',open(R+'stop_icon.svg').read()).group(1)
def stop():
    body=lambda dx,dy: f'<g transform="translate({96+dx:.3f} {96+dy:.3f}) scale({100/55.432:.5f}) translate(-54 -54)"><path d="{STOP_D}" fill-rule="evenodd" fill="#fff"/></g>'
    rgb,a,dx,dy=centred(body,mode='bbox',tgt=(96,96))
    info['stop']=vcentre(a)
    return save(ms.render2(a,('#f2574f','#c4262c'),gtint='#f1f1f3',sh_alpha=0.25),'stop')

# ---------- 2. AppOpsNext (dev.izumi.appopsnext): t64u - based on the original App Ops gear (pack app_ops), not the shield ----------
def _gear_path():
    a=np.array(Image.open(W+'decoded/res/drawable-nodpi/app_ops.png').convert('RGBA')).astype(float)
    rgb=a[...,:3]; mx=rgb.max(-1); sat=(mx-rgb.min(-1))/np.maximum(mx,1)
    m=np.clip((0.40-sat)/0.25,0,1)*(a[...,3]>250)
    lab,n=ndi.label(m>0.5); sz=ndi.sum(m>0.5,lab,range(1,n+1)); g=lab==1+int(np.argmax(sz))
    full=ndi.binary_fill_holes(ndi.binary_dilation(g,iterations=1))
    m=np.maximum(m*ndi.binary_dilation(g,iterations=2),ndi.binary_erosion(full,iterations=2)*1.0)   # solid gear, switch holes filled
    d,_=mask_to_path(m,up=4,blur=0.6); return d          # pack gear outline, same size/position (192 px coords)
def _switch(x0,y0,w,on,track,knob,kh=20,th=12):
    cy=y0+kh/2; kx=x0+w-kh if on else x0
    return (f'<rect x="{x0}" y="{cy-th/2}" width="{w}" height="{th}" rx="{th/2}" fill="{track}"/>'
            f'<rect x="{kx+1.25}" y="{y0+1.25}" width="{kh-2.5}" height="{kh-2.5}" rx="{kh*0.38:.1f}" fill="{knob}" stroke="{track}" stroke-width="2.5"/>')
def appops(name, bg, gear_fill, defs, on_track, on_knob, off_track, off_knob):
    D=_gear_path()
    inner=_switch(79,71,38,True,on_track,on_knob)+_switch(75,101,38,False,off_track,off_knob)   # same spots as the pack's two switches
    body=lambda dx,dy: f'<g transform="translate({dx:.3f} {dy:.3f})"><path d="{D}" fill="{gear_fill}"/>{inner}</g>'
    rgb,a,dx,dy=centred(body,defs)
    info[name]=vcentre(a)
    return save(ms.render2(a,bg,glyph_rgb=rgb,sh_alpha=0.25),name)

# ---------- traced glyph helper (official raster -> vector path, shape unaltered) ----------
def sat_mask(path, lo=0.45, span=0.35, keep_largest=False):
    a=np.array(Image.open(path).convert('RGBA')).astype(float); rgb=a[...,:3]; mx=rgb.max(-1); sat=(mx-rgb.min(-1))/np.maximum(mx,1)
    m=np.clip((lo-sat)/span,0,1)*(a[...,3]>250)
    m=m*ndi.binary_erosion(a[...,3]>250,iterations=6)
    if keep_largest:
        lab,n=ndi.label(m>0.5); sizes=ndi.sum(m>0.5,lab,range(1,n+1)); k=1+int(np.argmax(sizes))
        keep=ndi.binary_dilation(lab==k,iterations=3); m=m*keep
    return m
def traced(name, mask, size, bg, fills, defs='', sh=0.25, tgt=(96.0,95.5), fill_holes=False):
    if fill_holes: mask=np.maximum(mask, ndi.binary_fill_holes(mask>0.5)*1.0)
    d,bb=mask_path(mask)
    body=lambda dx,dy: placed(d,bb,size,fills,dx,dy)
    rgb,a,dx,dy=centred(body,defs,tgt=tgt)
    info[name]=vcentre(a)
    return save(ms.render2(a,bg,glyph_rgb=rgb,sh_alpha=sh),name), (d,bb,dx,dy)

# ---------- 3. PETKIT (com.petkit.oversea): the old white-base icon = black dog head on white ----------
def petkit():
    m=sat_mask(R+'petkit_now.png')                           # dog silhouette (ear + eye are holes), identical shape to the old icon
    lab,n=ndi.label(m>0.5); keep=np.zeros_like(m,bool)
    for k in range(1,n+1):                                    # the ear band splits the head into 2 parts: keep both, drop the glare streak at the right edge
        ys,xs=np.where(lab==k)
        if len(xs)>2000 and xs.max()<470: keep|=lab==k
    m=m*ndi.binary_dilation(keep,iterations=3)
    return traced('petkit', m, 112, ('#ffffff','#e3e5e9'), 'url(#pk)', lin('pk','#2c2c2e','#070708'), sh=0.18)

# ---------- 4. Samsung Phone / Messages / Camera (One UI 8 icons from Galaxy Store) ----------
def phone():
    m=sat_mask(R+'dialer.png',lo=0.55,span=0.4,keep_largest=True)
    m=ndi.binary_closing(m>0.35,iterations=3)*1.0; m=ndi.binary_fill_holes(m)*1.0
    return traced('samsung_phone', m, 112, ('#19e04f','#0ba45a'), 'url(#ph)', lin('ph','#ffffff','#d6f6df'), sh=0.25)
def messages():
    m=sat_mask(R+'messaging.png',lo=0.6,span=0.45)
    m=(m>0.3)*1.0
    lab,n=ndi.label(m); sizes=ndi.sum(m,lab,range(1,n+1)); m=(lab==1+int(np.argmax(sizes)))*1.0
    m=ndi.binary_closing(m,iterations=2)*1.0
    return traced('samsung_messaging', m, 118, ('#23afff','#1975ff'), 'url(#ms)', lin('ms','#ffffff','#e1ecff'), sh=0.25)
def camera():
    defs=(lin('cb','#ffffff','#e6e7ea')+lin('cl','#2a2c31','#0b0c0e')+lin('cr','#55596a','#2b2e38')
          +'<radialGradient id="cp" cx="0.45" cy="0.4" r="0.7"><stop offset="0" stop-color="#3a3e4c"/><stop offset="1" stop-color="#0a0b0d"/></radialGradient>')
    def body(dx,dy):
        X=lambda v: v+dx; Y=lambda v: v+dy
        lx,ly=X(104),Y(97)
        import math
        a0,a1=math.radians(-160),math.radians(-95); r=22
        p0=(lx+r*math.cos(a0),ly+r*math.sin(a0)); p1=(lx+r*math.cos(a1),ly+r*math.sin(a1))
        return (f'<rect x="{X(40)}" y="{Y(56)}" width="112" height="82" rx="17" fill="url(#cb)"/>'
                f'<circle cx="{X(58)}" cy="{Y(73)}" r="6.5" fill="#ee3b3b"/>'
                f'<circle cx="{lx}" cy="{ly}" r="35" fill="url(#cl)"/>'
                f'<circle cx="{lx}" cy="{ly}" r="25.5" fill="url(#cr)"/>'
                f'<path d="M{p0[0]:.2f},{p0[1]:.2f} A{r},{r} 0 0 1 {p1[0]:.2f},{p1[1]:.2f}" stroke="#36c8ec" stroke-width="6" fill="none" stroke-linecap="butt"/>'
                f'<circle cx="{lx}" cy="{ly}" r="16" fill="url(#cp)"/>'
                f'<circle cx="{lx}" cy="{ly}" r="7.5" fill="#050506"/>')
    rgb,a,dx,dy=centred(body,defs,mode='bbox',tgt=(96,96))
    info['samsung_camera']=vcentre(a)
    return save(ms.render2(a,('#d9dce0','#999da4'),glyph_rgb=rgb,sh_alpha=0.22),'samsung_camera')

# ---------- 5. Samsung Calendar: teal header + date (dynamic set 1..31 + static) ----------
CAL_BG=('#ffffff','#e8eaed')
# t71u: follow the user's reference - flat red header with two white binder holes, white page; generic = month dot grid
CAL_RED='#f64447'; CAL_BG=('#ffffff','#eff0f2'); HDR_Y=76
def _cal_header():
    return (f'<rect x="-10" y="-10" width="212" height="{HDR_Y+10}" fill="{CAL_RED}"/>'
            f'<circle cx="66" cy="46" r="8" fill="#ffffff"/><circle cx="126" cy="46" r="8" fill="#ffffff"/>')
def _cal_render(body,name):
    rgb,a=ms.glyph_layer(body,'')
    return save(ms.render2(a,CAL_BG,glyph_rgb=rgb,sh_alpha=0.08,sh_sigma=3,sh_off=1.5),name)
def calendar(day, name):
    num=str(day)
    body=_cal_header()+(f'<text x="96" y="158" text-anchor="middle" font-family="Inter" font-weight="600" '
                        f'font-size="{74 if day<10 else 70}" letter-spacing="-3" fill="#3d3e42">{num}</text>')
    return _cal_render(body,name)
def cal_concepts():
    """t71u: generic no-date main icon from the user's reference (3 rows; row1 cols 2-4, row2 all four with col 2 red = today, row3 cols 1-3)."""
    xs=[54,82,110,138]; ys=[104,128,152]; dots=''
    rows=[[1,2,3],[0,1,2,3],[0,1,2]]
    for r,cols in enumerate(rows):
        for c in cols:
            col=CAL_RED if (r,c)==(1,1) else '#7a7a7a'
            dots+=f'<circle cx="{xs[c]}" cy="{ys[r]}" r="8.5" fill="{col}"/>'
    return _cal_render(_cal_header()+dots,'samsung_calendar')

# ---------- 6. Clash Meta: the pack's Clash cat (pixel-identical geometry) recoloured ----------
def clash_recolour(name, bg_dark, bg_light, cat_top, cat_bot):
    a=load(W+'decoded/res/drawable-nodpi/clash.png'); rgb=a[...,:3]; L=lum(rgb)
    inside=a[...,3]>250
    t0=np.clip((L-150)/60,0,1)*interior(a)
    bgest=split(a,t0); Lb=lum(bgest)
    t=np.clip((L-Lb)/np.maximum(lum(np.array([[[226,240,255]]]))[0,0]-Lb,20),0,1)*interior(a,4)
    t=np.maximum(t,(t0>0.98)*1.0)
    lo,hi=np.percentile(Lb[inside],1),np.percentile(Lb[inside],99.5)
    newbg=remap(Lb,lo,hi,hexc(bg_dark),hexc(bg_light))
    ys=np.where(t.max(1)>0.5)[0]
    cat=grad_y(hexc(cat_top),hexc(cat_bot),ys.min(),ys.max())*(0.93+0.07*np.clip((L-200)/55,0,1))[...,None]
    out=newbg*(1-t[...,None])+cat*t[...,None]
    Image.fromarray(np.dstack([np.clip(out,0,255),a[...,3]]).astype(np.uint8),'RGBA').save(OUT+name+'.png'); return name

if __name__=='__main__':
    import sys as _s; only=_s.argv[1:]
    if only:
        for f in only: exec(f)
        [print(k,v) for k,v in info.items()]; raise SystemExit
    stop()
    # t67u: AppOpsNext now reuses the pack's app_ops drawable (mapping only), no icon generated
    petkit(); phone(); messages(); camera()
    calendar(31,'samsung_calendar_date'); cal_concepts()
    for d in range(1,32): calendar(d,f'samsung_calendar_{d}')
    clash_recolour('clash_meta','#c25e00','#ffa630','#ffffff','#fff0dc')      # A: Meta orange (the whisker colour of the CMFA logo)
    clash_recolour('clash_meta_purple','#3b1fa8','#8a63ff','#ffffff','#ece6ff') # B: violet
    clash_recolour('clash_meta_teal','#04705e','#22d0b0','#ffffff','#dcfaf2')   # C: teal
    for k,v in info.items(): print(k,'vcentre (%.1f, %.1f)'%v)
