
import shutil, io, urllib.request
from pathlib import Path
from PIL import Image, ImageFilter, ImageOps
import numpy as np
R=Path('/workspace/nacelleverse-tcg-proposal-79a0547bdb'); A=R/'assets'
RA=Path('/workspace/nacelleverse-deck/real_art'); FA=Path('/workspace/nacelleverse-deck/fresh_art')
def flat(im, bg=(8,10,24)):
    im=im.convert('RGBA'); b=Image.new('RGBA',im.size,bg+(255,)); b.alpha_composite(im); return b.convert('RGB')
def up(im, minw=1300):
    if im.width<minw:
        s=minw/im.width; im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.6,percent=70,threshold=2))
    return im
def save_art(src, name, crop=None, minw=1300):
    im=Image.open(src); im=flat(im)
    if crop: im=im.crop(crop)
    im=up(im,minw); im.save(A/'art'/name,quality=92,optimize=True); print('art',name,im.size)
save_art(RA/'virgin_roboforce.webp','maxx89.jpg')
save_art(RA/'virgin_roboforce2.webp','roboforce-team.jpg')
save_art(RA/'virgin_bikermice_weaver.webp','bikermice-trio.jpg')
save_art(RA/'virgin_bikermice_bisley.webp','throttle-bisley.jpg')
save_art(RA/'virgin_sectaurs.webp','dargon.jpg')
save_art(RA/'virgin_powerlords.webp','powerlords.jpg')
save_art(RA/'crops/garloo.webp','garloo.jpg')
save_art(RA/'virgin_nv0_wrap.webp','nv0-wrap.jpg',crop=(0,540,1400,2153),minw=1400)
save_art(FA/'moo_cover_d_full.png','moomesa.jpg',minw=1080)
# barnyard official figure renders keep alpha
for s,n in [('barnyard_woolly_pullover.webp','woolly.png'),('barnyard_hy_ondahog.webp','hyondahog.png')]:
    im=Image.open(FA/s).convert('RGBA'); bb=im.getbbox(); im=im.crop(bb); im.thumbnail((1400,1400),Image.LANCZOS); im.save(A/'art'/n,optimize=True); print('fig',n,im.size)
# NacelleVerse masthead wordmark extracted from official NacelleVerse #0 wraparound cover (Oni Press)
src=Image.open(RA/'virgin_nv0_wrap.webp').convert('RGB'); box=(88,90,1300,305)
reg=np.asarray(src.crop(box)).astype(np.float32)
mx=reg.max(2); mn=reg.min(2); lum=reg.mean(2); sat=(mx-mn)
a=np.clip((lum-175)/50,0,1)*np.clip((70-sat)/40,0,1)
al=Image.fromarray((a*255).astype('uint8')).filter(ImageFilter.MedianFilter(3))
wm=Image.new('RGBA',al.size,(255,255,255,0)); wm.putalpha(al); bb=wm.getbbox(); wm=wm.crop(bb)
wm=wm.resize((wm.width*2,wm.height*2),Image.LANCZOS); wm.save(A/'official/nacelleverse-wordmark.png'); print('wordmark',wm.size)
# official Nacelle Company horizontal logo
u='https://www.nacellecompany.com/wp-content/uploads/sites/3/2020/10/nacelle-company-official-horizontal-logo-1024x371.png'
try:
    d=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read(); Image.open(io.BytesIO(d)).save(A/'official/nacelle-company-logo.png'); print('nacelle logo ok')
except Exception as e: print('nacelle logo fail',e)
shutil.copy2('/workspace/slides/rag-company-deck/assets_opt/res-logo.png', A/'res/res-logo.png')
C=Path('/workspace/slay-the-spire-tcg-pitch-deck/assets/rag/color')
for f in C.iterdir():
    if f.name!='logo_play.png': shutil.copy2(f, A/'partners'/f.name)
print('partners',len(list((A/'partners').iterdir())))
