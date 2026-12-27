
# Extracts the official NACELLEVERSE masthead from the official Oni Press NacelleVerse #0 wraparound cover art.
# The bottoms of the N and A are covered by the robot in the cover illustration, so those letter strokes are continued straight to the shared baseline.
from pathlib import Path
from PIL import Image, ImageFilter
import numpy as np
from scipy import ndimage
R=Path('/workspace/nacelleverse-tcg-proposal-79a0547bdb')
src=Image.open('/workspace/nacelleverse-deck/real_art/virgin_nv0_wrap.webp').convert('RGB')
reg=np.asarray(src.crop((88,90,1300,305))).astype(np.float32)
lum=reg.mean(2); sat=reg.max(2)-reg.min(2)
m=(lum>222)&(sat<42)
m=ndimage.binary_opening(m,iterations=1); m=ndimage.binary_closing(m,iterations=2)
H,W=m.shape
colbase=[np.where(m[:,x])[0].max() for x in range(300,900) if m[:,x].any()]
base=int(np.median(colbase)); print('base',base)
m[base+1:,:]=False
Y0=164
m[Y0:,:232]=False
for y in range(Y0,base+1):
    m[y,17:54]=True; m[y,76:113]=True
    a=int(round(50+(y-124)*0.31)); m[y,a:113]=True
    ol=int(round(135-(y-164)*0.153)); orr=int(round(220+(y-164)*0.153))
    if y<168: m[y,ol:orr+1]=True
    else:
        il=int(round(170-(y-140)*0.1)); ir=int(round(184+(y-140)*0.1))
        m[y,ol:il+1]=True; m[y,ir:orr+1]=True
lab,n=ndimage.label(m); sizes=ndimage.sum(m,lab,range(1,n+1))
m=np.isin(lab,[i+1 for i,s in enumerate(sizes) if s>900]); m=ndimage.binary_fill_holes(m)
al=Image.fromarray((m*255).astype('uint8')).resize((W*3,H*3),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.1))
al=al.point(lambda v:0 if v<90 else (255 if v>170 else int((v-90)*255/80)))
wm=Image.new('RGBA',al.size,(255,255,255,0)); wm.putalpha(al); wm=wm.crop(wm.getbbox()); wm.save(R/'assets/official/nacelleverse-wordmark.png'); print(wm.size)
