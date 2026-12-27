
import sys, io
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,str(Path(__file__).parent)); from cards_data import CARDS
Image.MAX_IMAGE_PIXELS=None
R=Path('/workspace/nacelleverse-tcg-proposal-79a0547bdb'); Q=R/'qa_renders'; T=R/'_src/qa'; Q.mkdir(exist_ok=True)
F=lambda s: ImageFont.truetype(str(R/'fonts/RussoOne-Regular.ttf'),s)
BG=(12,16,38)
def header(W,title,sub=''):
    h=Image.new('RGB',(W,90 if sub else 64),BG); d=ImageDraw.Draw(h); d.text((24,14),title,font=F(30),fill=(255,212,90))
    if sub: d.text((24,54),sub,font=F(18),fill=(185,195,230))
    return h
def stack(parts,W):
    H=sum(p.height for p in parts); S=Image.new('RGB',(W,H),BG); y=0
    for p in parts: S.paste(p,(0,y)); y+=p.height
    return S
def save(im,name,cap=440*1000):
    for q in range(88,40,-4):
        b=io.BytesIO(); im.save(b,'JPEG',quality=q,optimize=True,progressive=True)
        if b.tell()<cap: (Q/name).write_bytes(b.getvalue()); print(name,b.tell()//1024,'KB q',q,im.size); return
    im=im.resize((int(im.width*.85),int(im.height*.85)),Image.LANCZOS); save(im,name,cap)
def rgba_on(im,bg=BG):
    im=im.convert('RGBA'); b=Image.new('RGBA',im.size,bg+(255,)); b.alpha_composite(im); return b.convert('RGB')
# 1 packaging
W=1600; g=Image.new('RGB',(W,1200),BG)
for i,n in enumerate(['sku-booster-pack','sku-booster-box','sku-starter-decks','sku-collector-box']):
    im=Image.open(R/'assets/packaging'/(n+'.png')).convert('RGB').resize((800,600),Image.LANCZOS); g.paste(im,((i%2)*800,(i//2)*600))
save(stack([header(W,'NacelleVerse TCG v2 · 4 Photorealistic 3D Studio Packaging SKUs','Booster Pack · 24-Pack Open-Tray Display · RoboForce + Biker Mice Starter Decks · Collector Launch Box (official NacelleVerse art only)'),g],W),'v2-packaging-4skus_send.jpg')
# 2 cards zoom (native 1200x1600 detail crops)
rows=[]
for c in CARDS:
    im=rgba_on(Image.open(R/'assets/cards'/(c['slug']+'.webp')))
    top=im.crop((0,0,1200,250)); bot=im.crop((0,990,1200,1600))
    row=Image.new('RGB',(1200,860),BG); row.paste(top,(0,0)); row.paste(bot,(0,250))
    row=row.resize((600,430),Image.LANCZOS); lab=Image.new('RGB',(600,34),BG); ImageDraw.Draw(lab).text((8,6),c['tierName'],font=F(18),fill=(58,216,255)); rows.append(stack([lab,row],600))
W=1800; grid=Image.new('RGB',(W,((len(rows)+2)//3)*464),BG)
for i,r_ in enumerate(rows): grid.paste(r_,((i%3)*600,(i//3)*464))
save(stack([header(W,'NacelleVerse TCG v2 · Card Detail Zoom (native 1200x1600 crops)','Uniform badge geometry: top-left hex, top-right property pill, title plate, subtype capsule, rules box, ATK / DEF-HP badges, footer'),grid],W),'v2-cards-zoom_send.jpg')
# 3 cards full + code insert
W=1800; cw=420; ch=560; grid=Image.new('RGB',(W,2*(ch+60)+20),BG); d=ImageDraw.Draw(grid)
items=[(c['slug'],c['tierName']) for c in CARDS]
for i,(s,t) in enumerate(items):
    im=Image.open(R/'assets/cards'/(s+'.webp')).convert('RGBA').resize((cw,ch),Image.LANCZOS)
    x=20+(i%4)*445; y=10+(i//4)*(ch+60); grid.paste(im,(x,y),im); d.text((x,y+ch+10),t.split(' · ')[1],font=F(17),fill=(255,212,90))
v=Image.open(R/'_src/voucher-card.png').convert('RGBA'); v=v.resize((int(v.width*(ch+40)/v.height),ch+40),Image.LANCZOS)
x=20+3*445; y=10+(ch+60); grid.paste(v,(x-20,y-20),v); d.text((x,y+ch+10),'2.5x3.5 Crossover Collector Code insert',font=F(17),fill=(255,212,90))
save(stack([header(W,'NacelleVerse TCG v2 · One Card Per Rarity Tier (7 tiers) + Code Insert Card','Standard · Rainbow Holo Foil · Borderless Full Art · Comic Ink · Neon Chrome · Cosmic Variant · Full-Bleed 24K Gold 001/100'),grid],W),'v2-cards-full_send.jpg')
# 4/5 overviews
def overview(name,gate,full,cols,colw,title):
    g=Image.open(T/gate).convert('RGB'); f=Image.open(T/full).convert('RGB')
    s=colw/f.width; f=f.resize((colw,int(f.height*s)),Image.LANCZOS)
    h=(f.height+cols-1)//cols
    gw=colw; gs=g.resize((gw,int(g.height*gw/g.width)),Image.LANCZOS)
    W=(cols+1)*(colw+12)+12; H=max(h,gs.height)+20; S=Image.new('RGB',(W,H),BG); dd=ImageDraw.Draw(S)
    S.paste(gs,(12,10))
    for i in range(cols): S.paste(f.crop((0,i*h,colw,min(f.height,(i+1)*h))),(12+(i+1)*(colw+12),10))
    save(stack([header(W,title,'Panel 1: email entry gate · Panels 2+: unlocked full page, top to bottom'),S],W),name)
overview('v2-desktop-overview_send.jpg','desktop-gate.png','desktop-full.png',5,380,'NacelleVerse TCG v2 · Desktop 1440x900')
overview('v2-mobile-overview_send.jpg','mobile-gate.png','mobile-full.png',7,250,'NacelleVerse TCG v2 · Mobile 393x852')
