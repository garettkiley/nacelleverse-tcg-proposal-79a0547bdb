
# Real 2.5x3.5 (1200x1680) collector companion code insert card mockup. Official NacelleVerse #0 art; sample QR encodes nothing.
import shutil, base64, random
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
R=Path('/workspace/nacelleverse-tcg-proposal-79a0547bdb')
def du(p): return 'data:image/%s;base64,%s'%('png' if p.suffix=='.png' else 'jpeg', base64.b64encode(p.read_bytes()).decode())
ART=du(R/'assets/art/nv0-wrap.jpg'); RES=du(R/'assets/res/res-logo.png'); WM=du(R/'assets/official/nacelleverse-wordmark.png')
random.seed(11); N=25; cells=[]
def finder(x,y):
    return [(x+i,y+j) for i in range(7) for j in range(7) if i in(0,6) or j in(0,6) or (2<=i<=4 and 2<=j<=4)]
fixed=set(finder(0,0)+finder(N-7,0)+finder(0,N-7)); reserved=set()
for (a,b) in [(0,0),(N-7,0),(0,N-7)]:
    for i in range(-1,8):
        for j in range(-1,8): reserved.add((a+i,b+j))
for i in range(N):
    for j in range(N):
        if (i,j) in fixed or ((i,j) not in reserved and random.random()<.48): cells.append((i,j))
QR='<svg viewBox="-2 -2 %d %d" width="250" height="250" shape-rendering="crispEdges"><rect x="-2" y="-2" width="%d" height="%d" fill="#fff"/>%s</svg>'%(N+4,N+4,N+4,N+4,''.join('<rect x="%d" y="%d" width="1" height="1" fill="#0a0f24"/>'%c for c in cells))
H=f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}} html,body{{width:1360px;height:1840px;background:transparent}}
.wrap{{position:absolute;left:80px;top:60px;width:1200px;height:1680px;border-radius:56px;overflow:hidden;background:#0a0f24;box-shadow:0 34px 70px rgba(0,0,0,.55),0 10px 20px rgba(0,0,0,.45),0 0 0 2px rgba(255,255,255,.1)}}
.bleed{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 0%,#2f4bb0,#0a0f24 60%)}}
.dots{{position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.08) 2.2px,transparent 2.6px);background-size:18px 18px}}
.border{{position:absolute;inset:20px;border-radius:40px;border:8px solid #ff5a2a;box-shadow:inset 0 0 0 3px #0a0f24,0 0 0 3px #0a0f24}}
.art{{position:absolute;left:54px;top:54px;width:1092px;height:930px;border-radius:24px;overflow:hidden;box-shadow:0 0 0 6px #070a18,0 0 0 10px #ffd45a}}
.art img{{width:100%;height:100%;object-fit:cover;object-position:50% 12%}}
.wm{{position:absolute;left:0;right:0;top:96px;display:flex;justify-content:center}} .wm img{{width:640px;filter:drop-shadow(0 5px 0 #000) drop-shadow(0 8px 16px rgba(0,0,0,.8))}}
.title{{position:absolute;left:54px;right:54px;top:1004px;height:106px;border-radius:18px;display:flex;align-items:center;justify-content:center;background:linear-gradient(180deg,#1a2148,#0b1030);border:4px solid #ff5a2a;font-family:Bangers;font-size:70px;letter-spacing:.04em;color:#fff;text-shadow:3px 3px 0 #000}}
.sub{{position:absolute;left:0;right:0;top:1124px;text-align:center;font-family:'Barlow Condensed';font-weight:800;font-size:28px;letter-spacing:.2em;color:#ffd45a}}
.strip{{position:absolute;left:54px;right:54px;top:1178px;height:330px;border-radius:20px;background:#f4f1e8;border:4px solid #0a0f24;display:flex;align-items:center;gap:36px;padding:0 36px}}
.strip .qr{{flex:none;border:4px solid #0a0f24;border-radius:8px;overflow:hidden;line-height:0}}
.strip .txt{{font-family:'Barlow Condensed';color:#10142a}}
.strip small{{display:block;font-weight:800;font-size:26px;letter-spacing:.2em;color:#c21f3a}}
.strip .code{{margin:10px 0 14px;padding:10px 18px;border:3px dashed #10142a;border-radius:10px;font-family:'Courier New',monospace;font-weight:700;font-size:50px;letter-spacing:.06em;background:#fff;white-space:nowrap}}
.strip p{{font-family:Inter;font-weight:500;font-size:25px;line-height:1.32}}
.foot{{position:absolute;left:0;right:0;bottom:56px;display:flex;justify-content:center;align-items:center;gap:16px;font-family:'Barlow Condensed';font-weight:800;font-size:24px;letter-spacing:.2em;color:#fff}}
.foot img{{height:54px}}
.sheen{{position:absolute;inset:0;pointer-events:none;mix-blend-mode:soft-light;opacity:.5;background:linear-gradient(120deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.9) 45%,rgba(255,255,255,0) 60%)}}
</style></head><body><div class="wrap"><div class="bleed"></div><div class="dots"></div><div class="border"></div>
<div class="art"><img src="{ART}"></div><div class="wm"><img src="{WM}"></div>
<div class="title">Crossover Collector Code</div>
<div class="sub">COLLECTOR COMPANION INSERT · 1 PER BOOSTER PACK</div>
<div class="strip"><div class="qr">{QR}</div><div class="txt"><small>SCAN OR ENTER CODE</small><div class="code">NV-0001-SAMPLE</div><p>Register your pulls and unlock exclusive NacelleVerse digital collector badges and crossover promo offers. Subject to Nacelle approval.</p></div></div>
<div class="foot"><img src="{RES}">RISING EMPIRE STUDIOS · SAMPLE ONLY</div><div class="sheen"></div></div></body></html>'''
f=R/'_src/voucher.html'; f.write_text(H)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=shutil.which('google-chrome'),args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1360,'height':1840}); pg.goto(f.as_uri()); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500)
    pg.screenshot(path=str(R/'_src/voucher-card.png'), omit_background=True); b.close()
im=Image.open(R/'_src/voucher-card.png'); im.save(R/'assets/cards/web/code-card.webp',quality=88,method=6)
im.resize((680,920),Image.LANCZOS).save(R/'assets/cards/web/code-card-sm.webp',quality=86,method=6); print(im.size)
