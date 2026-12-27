
import sys, shutil, html, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from cards_data import CARDS, PROP, GEM
from playwright.sync_api import sync_playwright
from PIL import Image
R = Path('/workspace/nacelleverse-tcg-proposal-79a0547bdb')
OUT = R/'assets/cards'; WEB = OUT/'web'; OUT.mkdir(parents=True, exist_ok=True); WEB.mkdir(parents=True, exist_ok=True)
ART = (R/'assets/art').as_uri(); FONTS = (R/'fonts').as_uri(); RES = (R/'assets/res/res-logo.png').as_uri()
KWS = ['Close Combat.','Superspeed.','Breakthrough','Interception','Undisputed','Flight','Ambush','Safeguard','Temper']
def rules(t):
    t = html.escape(t)
    for trig in ['Trigger - Attack:','Trigger - Enter:','Counter - Trap:']:
        t = t.replace(trig, '<b>'+trig+'</b>')
    for kw in KWS:
        t = t.replace(kw, '<b class="kw">'+kw+'</b>')
    t = re.sub(r'(^|\. )(Engage \d resources?:)', lambda m: m.group(1)+'<b>'+m.group(2)+'</b>', t)
    return t

HEX = '''<svg viewBox="0 0 200 200" class="bsvg"><defs>
<linearGradient id="hr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="RIM1"/><stop offset=".5" stop-color="RIM2"/><stop offset="1" stop-color="RIM3"/></linearGradient>
<radialGradient id="hf" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="FILL1"/><stop offset="1" stop-color="FILL2"/></radialGradient></defs>
<polygon points="100,4 183,52 183,148 100,196 17,148 17,52" fill="url(#hr)"/>
<polygon points="100,20 169,60 169,140 100,180 31,140 31,60" fill="url(#hf)" stroke="rgba(0,0,0,.6)" stroke-width="4"/>
<polygon points="100,28 161,64 100,64 39,64" fill="rgba(255,255,255,.16)"/></svg>'''
ATK = '''<svg viewBox="0 0 200 200" class="bsvg"><defs>
<linearGradient id="ar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="RIM1"/><stop offset=".5" stop-color="RIM2"/><stop offset="1" stop-color="RIM3"/></linearGradient>
<radialGradient id="af" cx=".45" cy=".35" r=".8"><stop offset="0" stop-color="#ff7a3a"/><stop offset=".6" stop-color="#b8261a"/><stop offset="1" stop-color="#3a0806"/></radialGradient></defs>
<circle cx="100" cy="100" r="96" fill="url(#ar)"/><circle cx="100" cy="100" r="80" fill="url(#af)" stroke="rgba(0,0,0,.6)" stroke-width="4"/>
<path d="M100 28 L114 80 L168 70 L124 104 L150 156 L100 124 L50 156 L76 104 L32 70 L86 80 Z" fill="rgba(255,230,180,.16)"/></svg>'''
DEF = '''<svg viewBox="0 0 200 200" class="bsvg"><defs>
<linearGradient id="dr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="RIM1"/><stop offset=".5" stop-color="RIM2"/><stop offset="1" stop-color="RIM3"/></linearGradient>
<radialGradient id="df" cx=".45" cy=".35" r=".8"><stop offset="0" stop-color="#5fb4ff"/><stop offset=".6" stop-color="#1f4f9a"/><stop offset="1" stop-color="#07152e"/></radialGradient></defs>
<path d="M100 4 L186 30 L180 112 C172 150 140 178 100 196 C60 178 28 150 20 112 L14 30 Z" fill="url(#dr)"/>
<path d="M100 22 L170 42 L165 110 C158 140 132 162 100 177 C68 162 42 140 35 110 L30 42 Z" fill="url(#df)" stroke="rgba(0,0,0,.6)" stroke-width="4"/></svg>'''
def rim(svg, tier, c):
    if tier=='gold': a,b,d=('#fff6c9','#e0ac2e','#6b4205')
    elif tier=='chrome': a,b,d=('#ffffff','#9aa7b8','#2a3340')
    elif tier=='ink': a,b,d=('#ffffff','#d9d9d9','#111111')
    else: a,b,d=('#f4f7ff','#aab6c8','#34404f')
    return svg.replace('RIM1',a).replace('RIM2',b).replace('RIM3',d).replace('FILL1',c[2]).replace('FILL2',c[0])

CSS = r'''
@font-face{font-family:Bangers;src:url(FONTS/Bangers-Regular.ttf)}
@font-face{font-family:Russo;src:url(FONTS/RussoOne-Regular.ttf)}
@font-face{font-family:Barlow;src:url(FONTS/BarlowCondensed-ExtraBold.ttf);font-weight:800}
@font-face{font-family:Barlow;src:url(FONTS/BarlowCondensed-SemiBold.ttf);font-weight:600}
@font-face{font-family:Inter;src:url('FONTS/Inter-VariableFont_opsz,wght.ttf');font-weight:100 900}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1200px;height:1600px;background:transparent;overflow:hidden}
.card{position:relative;width:1200px;height:1600px;border-radius:54px;overflow:hidden;background:#0a0f24;font-family:Inter,sans-serif}
.base{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 0%,var(--c1) 0%,#0a0f24 55%),#0a0f24}
.dots{position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.09) 2.2px,transparent 2.6px);background-size:18px 18px;mix-blend-mode:screen}
.inner{position:absolute;inset:18px;border-radius:40px;border:6px solid var(--c2);box-shadow:inset 0 0 0 3px rgba(0,0,0,.55),0 0 0 3px rgba(0,0,0,.6)}
.art{position:absolute;left:50px;top:50px;width:1100px;height:950px;border-radius:26px;overflow:hidden;z-index:1;box-shadow:0 0 0 6px #070a18,0 0 0 10px var(--c2),0 14px 30px rgba(0,0,0,.6)}
.art img{width:100%;height:100%;object-fit:cover;display:block}
.art.fig{background:radial-gradient(circle at 50% 42%,var(--b1) 0%,var(--b2) 45%,var(--b3) 100%)}
.art.fig .burst{position:absolute;inset:-40%;background:repeating-conic-gradient(from 0deg at 50% 50%,rgba(255,255,255,.14) 0 6deg,rgba(255,255,255,0) 6deg 14deg)}
.art.fig .hd{position:absolute;inset:0;background-image:radial-gradient(rgba(0,0,0,.28) 3px,transparent 3.5px);background-size:16px 16px}
.art.fig img{position:absolute;left:50%;bottom:-10px;transform:translateX(-50%);width:auto;height:92%;object-fit:contain;filter:drop-shadow(0 24px 30px rgba(0,0,0,.55))}
.full .art{left:0;top:0;width:1200px;height:1600px;border-radius:0;box-shadow:none}
.full .shade{position:absolute;left:0;right:0;bottom:0;height:760px;z-index:2;background:linear-gradient(0deg,rgba(5,7,18,.96) 0%,rgba(5,7,18,.86) 42%,rgba(5,7,18,.35) 78%,rgba(5,7,18,0))}
.full .topshade{position:absolute;left:0;right:0;top:0;height:260px;z-index:2;background:linear-gradient(180deg,rgba(5,7,18,.55),rgba(5,7,18,0))}
.bdg{position:absolute;z-index:6;width:170px;height:170px;filter:drop-shadow(0 8px 14px rgba(0,0,0,.7))}
.bsvg{position:absolute;inset:0;width:100%;height:100%}
.bdg .v{position:absolute;left:0;right:0;top:40px;text-align:center;font-family:Russo;font-size:64px;line-height:1;color:#fff;text-shadow:0 3px 0 rgba(0,0,0,.65),0 0 14px rgba(0,0,0,.5)}
.bdg .v.sm{font-size:44px;top:50px}
.bdg .l{position:absolute;left:0;right:0;top:112px;text-align:center;font-family:Barlow;font-weight:800;font-size:22px;letter-spacing:.14em;color:#fff;opacity:.92}
.cost{left:36px;top:36px;width:184px;height:184px}
.cost .v{top:44px;font-size:70px}.cost .l{top:120px}
.atk{left:36px;bottom:36px}.def{right:36px;bottom:36px}
.pill{position:absolute;z-index:6;right:54px;top:62px;height:76px;padding:0 34px;border-radius:40px;display:flex;align-items:center;gap:12px;background:linear-gradient(180deg,var(--c2),var(--c1));border:4px solid rgba(255,255,255,.85);box-shadow:0 8px 16px rgba(0,0,0,.55);font-family:Barlow;font-weight:800;font-size:32px;letter-spacing:.12em;color:#fff;text-shadow:0 2px 0 rgba(0,0,0,.5)}
.pill i{width:16px;height:16px;border-radius:50%;background:var(--c3);box-shadow:0 0 10px var(--c3)}
.serial{position:absolute;z-index:6;right:54px;top:152px;padding:8px 22px;border-radius:12px;font-family:Russo;font-size:34px;letter-spacing:.06em;color:#3a2404;background:linear-gradient(135deg,#fff7cf,#e6b53a 45%,#fff1b0 60%,#b9801c);border:3px solid #fff3c0;box-shadow:0 6px 14px rgba(0,0,0,.5)}
.title{position:absolute;z-index:5;left:70px;right:70px;top:1016px;height:104px;border-radius:20px;display:flex;align-items:center;justify-content:center;background:linear-gradient(180deg,#1a2148,#0b1030);border:4px solid var(--c2);box-shadow:0 10px 22px rgba(0,0,0,.55),inset 0 2px 0 rgba(255,255,255,.15)}
.title h1{font-family:Bangers;font-weight:400;font-size:74px;letter-spacing:.04em;color:#fff;line-height:1;white-space:nowrap;text-shadow:3px 3px 0 #000,0 0 18px rgba(0,0,0,.5)}
.sub{position:absolute;z-index:5;left:0;right:0;top:1132px;display:flex;justify-content:center}
.sub span{padding:8px 26px;border-radius:24px;background:rgba(6,9,24,.88);border:2.5px solid var(--c3);font-family:Barlow;font-weight:800;font-size:26px;letter-spacing:.12em;color:var(--c3)}
.rules{position:absolute;z-index:5;left:90px;right:90px;top:1196px;height:200px;border-radius:18px;padding:20px 30px;display:flex;align-items:center;background:rgba(240,244,255,.95);border:3px solid rgba(0,0,0,.35);box-shadow:0 8px 18px rgba(0,0,0,.45)}
.rules p{font-family:Inter;font-weight:500;font-size:31px;line-height:1.3;color:#10142a}
.rules b{font-weight:800;color:#0a0f24}.rules b.kw{color:#b8261a}
.foot{position:absolute;z-index:5;left:230px;right:230px;bottom:86px;text-align:center;font-family:Barlow;font-weight:800;font-size:25px;letter-spacing:.16em;color:#fff;opacity:.92;text-shadow:0 2px 4px #000}
.foot2{bottom:48px;font-weight:600;font-size:21px;letter-spacing:.12em;opacity:.75;display:flex;align-items:center;justify-content:center;gap:10px}
.foot2 img{height:30px}
.full .title{background:linear-gradient(180deg,rgba(20,26,70,.82),rgba(8,12,36,.88));backdrop-filter:blur(4px)}
.full .rules{background:rgba(240,244,255,.93)}
/* Rainbow holo */
.holo{position:absolute;inset:0;z-index:7;pointer-events:none;mix-blend-mode:color-dodge;opacity:.36;
 background:repeating-linear-gradient(115deg,#ff3d6e 0%,#ffb43a 6%,#f9ff5a 12%,#3dffa8 18%,#3ad8ff 24%,#7a5cff 30%,#ff3dd8 36%,#ff3d6e 42%)}
.holo2{position:absolute;inset:0;z-index:7;pointer-events:none;mix-blend-mode:overlay;opacity:.55;background:linear-gradient(125deg,rgba(255,255,255,0) 28%,rgba(255,255,255,.95) 40%,rgba(255,255,255,0) 52%),repeating-radial-gradient(circle at 30% 20%,rgba(255,255,255,.0) 0 10px,rgba(255,255,255,.18) 10px 12px)}
.sparkle{position:absolute;inset:0;z-index:8;pointer-events:none;background-image:radial-gradient(#fff 1.4px,transparent 2px),radial-gradient(#fff 1px,transparent 1.6px);background-size:90px 110px,57px 63px;background-position:0 0,30px 20px;mix-blend-mode:overlay;opacity:.6}
/* Comic ink */
.ink .art{background:radial-gradient(circle at 50% 35%,#303034 0%,#141418 75%)}
.ink .art img{filter:grayscale(1) contrast(1.85) brightness(1.08);object-fit:contain;object-position:50% 10%;transform:translateY(98px) scale(1.08);transform-origin:center top;-webkit-mask-image:linear-gradient(180deg,transparent 0%,#000 12%,#000 100%);mask-image:linear-gradient(180deg,transparent 0%,#000 12%,#000 100%)}
.ink .art::after{content:'';position:absolute;inset:0;background-image:radial-gradient(rgba(0,0,0,.52) 2.2px,transparent 2.7px);background-size:12px 12px;mix-blend-mode:multiply;opacity:.52}
.ink .base{background:#f4efe2}
.ink .spot{position:absolute;inset:0;z-index:2;pointer-events:none;background:linear-gradient(160deg,rgba(230,40,40,.0) 44%,rgba(230,40,40,.48) 100%);mix-blend-mode:multiply}
.ink .panel{position:absolute;inset:26px;z-index:3;border:12px solid #0b0b0b;border-radius:30px;box-shadow:inset 0 0 0 6px #f4efe2,inset 0 0 0 10px #0b0b0b}
.ink .title{background:#fff;border:6px solid #000;box-shadow:10px 10px 0 #e02828}
.ink .title h1{color:#0b0b0b;text-shadow:3px 3px 0 #ffd33a}
.ink .sub span{background:#0b0b0b;color:#ffd33a;border-color:#ffd33a}
.ink .rules{background:#fffdf5;border:5px solid #000;box-shadow:8px 8px 0 #000}
.ink .inkstamp{position:absolute;z-index:6;left:50px;top:234px;padding:6px 16px;background:#e02828;color:#fff;border:4px solid #000;font-family:Bangers;font-size:30px;letter-spacing:.06em;transform:rotate(-4deg);box-shadow:5px 5px 0 #000}
/* Neon chrome — mirrored liquid-chrome + 80s synthwave neon */
.chrome .art img{filter:saturate(1.22) contrast(1.24) brightness(1.04) hue-rotate(-10deg)}
.chrome .chromesheen{position:absolute;inset:0;z-index:3;pointer-events:none;mix-blend-mode:screen;opacity:.58;
 background:linear-gradient(122deg,rgba(255,255,255,0) 14%,rgba(220,248,255,.55) 23%,rgba(255,255,255,.92) 27%,rgba(0,245,255,.32) 31%,rgba(255,255,255,0) 39%,rgba(255,42,212,.22) 62%,rgba(255,255,255,.68) 67%,rgba(255,255,255,0) 74%)}
.chrome .chromeframe{position:absolute;inset:0;z-index:4;pointer-events:none;border-radius:54px;border:36px solid transparent;
 background:linear-gradient(135deg,#ffffff 0%,#586780 14%,#f5f9ff 26%,#1e2738 42%,#ffffff 54%,#6b7c96 70%,#eef6ff 84%,#3a475e 94%,#ffffff 100%) border-box;-webkit-mask:linear-gradient(#000 0 0) padding-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude}
.chrome .neon{position:absolute;inset:34px;z-index:4;border-radius:26px;pointer-events:none;box-shadow:inset 0 0 0 5px #ff2ad4,inset 0 0 36px 8px rgba(255,42,212,.82),0 0 0 5px #00f5ff,0 0 36px 8px rgba(0,245,255,.88)}
.chrome .scan{position:absolute;inset:0;z-index:3;pointer-events:none;background:repeating-linear-gradient(0deg,rgba(0,0,0,.22) 0 2px,rgba(255,255,255,.04) 2px 5px);mix-blend-mode:multiply}
.chrome .shade{background:linear-gradient(0deg,rgba(6,8,20,.96) 0%,rgba(12,14,34,.88) 44%,rgba(12,14,34,.32) 78%,rgba(12,14,34,0))}
.chrome .title{background:linear-gradient(135deg,rgba(220,235,255,.22),rgba(14,18,40,.92) 38%,rgba(28,12,56,.94) 100%);border:4px solid #e6f6ff;box-shadow:0 0 28px rgba(0,245,255,.85),inset 0 0 20px rgba(255,42,212,.45)}
.chrome .title h1{color:#ffffff;text-shadow:0 0 18px #ff2ad4,0 0 34px rgba(0,245,255,.75),3px 3px 0 #000}
.chrome .sub span{background:rgba(8,12,30,.92);color:#7cf7ff;border-color:#ff2ad4;box-shadow:0 0 14px rgba(255,42,212,.55)}
.chrome .rules{background:linear-gradient(160deg,rgba(18,24,44,.9),rgba(8,11,26,.95));border:3.5px solid #00f5ff;box-shadow:0 0 26px rgba(0,245,255,.45),inset 0 0 22px rgba(255,42,212,.28)}
.chrome .rules p{color:#edf6ff}.chrome .rules b{color:#5cf4ff}.chrome .rules b.kw{color:#ff6be8}
.chrome .foot{color:#c9f6ff}
/* Cosmic variant — deep-space galaxy/nebula foil + starry obsidian rules panel */
.cosmic .art img{filter:saturate(1.26) contrast(1.16) brightness(.96)}
.cosmic .nebula{position:absolute;inset:0;z-index:2;pointer-events:none;mix-blend-mode:screen;
 background:radial-gradient(ellipse at 18% 18%,rgba(148,58,255,.68),rgba(0,0,0,0) 48%),radial-gradient(ellipse at 86% 30%,rgba(20,218,255,.58),rgba(0,0,0,0) 46%),radial-gradient(ellipse at 54% 72%,rgba(255,58,200,.42),rgba(0,0,0,0) 52%),radial-gradient(ellipse at 32% 52%,rgba(255,210,96,.24),rgba(0,0,0,0) 40%)}
.cosmic .stars{position:absolute;inset:0;z-index:3;pointer-events:none;
 background-image:radial-gradient(#fff 1.8px,transparent 2.5px),radial-gradient(#b8e8ff 1.3px,transparent 2px),radial-gradient(#ffe49e 2.4px,transparent 3.4px),radial-gradient(#f0b8ff 1.5px,transparent 2.2px);
 background-size:110px 130px,64px 74px,195px 185px,140px 160px;background-position:0 0,32px 24px,75px 95px,15px 60px;mix-blend-mode:screen;opacity:.95}
.cosmic .constellation{position:absolute;inset:0;z-index:3;pointer-events:none;opacity:.45}
.cosmic .irid{position:absolute;inset:0;z-index:4;pointer-events:none;border-radius:54px;
 box-shadow:inset 0 0 0 12px rgba(242,202,102,.92),inset 0 0 0 22px rgba(124,62,255,.92),inset 0 0 0 26px rgba(64,232,255,.88),inset 0 0 64px 20px rgba(98,38,220,.68)}
.cosmic .shade{background:linear-gradient(0deg,rgba(7,6,24,.97) 0%,rgba(16,10,48,.88) 44%,rgba(16,10,48,.34) 78%,rgba(16,10,48,0))}
.cosmic .title{background:linear-gradient(180deg,rgba(54,22,124,.92),rgba(10,8,40,.95));border:4px solid #f0c966;box-shadow:0 0 28px rgba(140,90,255,.85),inset 0 0 18px rgba(240,201,102,.32)}
.cosmic .title h1{color:#fff7e0;text-shadow:0 0 18px #8c5eff,3px 3px 0 #000}
.cosmic .sub span{background:rgba(12,8,38,.92);color:#ffe49e;border-color:#9f7bff;box-shadow:0 0 14px rgba(140,90,255,.55)}
.cosmic .rules{background:radial-gradient(ellipse at 18% 18%,rgba(66,28,142,.9),rgba(9,8,30,.95) 72%);border:3.5px solid #f0c966;box-shadow:0 0 28px rgba(140,90,255,.58),inset 0 0 22px rgba(30,220,255,.22)}
.cosmic .rules p{color:#f2f4ff}.cosmic .rules b{color:#ffd97a}.cosmic .rules b.kw{color:#6eeeff}
.cosmic .cosstamp{position:absolute;z-index:6;left:244px;top:66px;padding:7px 20px;border-radius:30px;background:linear-gradient(90deg,#3d1896,#146cc8);border:3px solid #f0c966;color:#fff7e0;font-family:Russo;font-size:26px;letter-spacing:.1em;box-shadow:0 0 20px rgba(140,90,255,.85)}
.cosmic .foot{color:#e2d8ff}
/* 24K gold */
.gold .art img{filter:sepia(1) saturate(2.6) hue-rotate(-12deg) brightness(1.02) contrast(1.18)}
.gold .goldwash{position:absolute;inset:0;z-index:2;pointer-events:none;mix-blend-mode:soft-light;background:linear-gradient(135deg,#fff3b0 0%,#d49a22 30%,#fff7d6 48%,#b8791a 66%,#ffe58a 100%)}
.gold .goldsheen{position:absolute;inset:0;z-index:7;pointer-events:none;mix-blend-mode:overlay;opacity:.8;background:linear-gradient(118deg,rgba(255,255,255,0) 30%,rgba(255,250,220,.95) 42%,rgba(255,255,255,0) 54%),linear-gradient(118deg,rgba(255,255,255,0) 62%,rgba(255,240,190,.6) 68%,rgba(255,255,255,0) 74%)}
.gold .goldgrain{position:absolute;inset:0;z-index:7;pointer-events:none;opacity:.35;mix-blend-mode:overlay;background-image:repeating-linear-gradient(90deg,rgba(255,255,255,.25) 0 1px,rgba(0,0,0,.08) 1px 3px)}
.gold .shade{background:linear-gradient(0deg,rgba(40,24,2,.94) 0%,rgba(60,36,4,.78) 42%,rgba(60,36,4,.25) 78%,rgba(60,36,4,0))}
.gold .title{background:linear-gradient(180deg,rgba(255,236,160,.96),rgba(214,158,40,.96));border:4px solid #fff6cc;box-shadow:0 10px 24px rgba(0,0,0,.55),0 0 30px rgba(255,214,110,.7)}
.gold .title h1{color:#3a2404;text-shadow:0 2px 0 rgba(255,250,220,.8)}
.gold .sub span{background:rgba(40,24,2,.9);color:#ffe58a;border-color:#ffe58a}
.gold .rules{background:rgba(255,248,222,.95);border-color:#b8801c}
.gold .foot{color:#ffe9a6}

/* ===== v3 Clash System CR 8.0 card anatomy ===== */
.bdg,.cost,.atk,.def,.inkstamp,.cosstamp{display:none!important}
.ink .art img{transform:translateY(130px) scale(1.0);-webkit-mask-image:linear-gradient(180deg,transparent 0%,rgba(0,0,0,.6) 3%,#000 7%,#000 100%);mask-image:linear-gradient(180deg,transparent 0%,rgba(0,0,0,.6) 3%,#000 7%,#000 100%)}
.tr{position:absolute;z-index:6;right:44px;top:44px;display:flex;flex-direction:column;align-items:center;gap:10px;filter:drop-shadow(0 8px 14px rgba(0,0,0,.65))}
.banner{height:66px;padding:0 34px;display:flex;align-items:center;justify-content:center;font-family:Russo;font-size:34px;letter-spacing:.16em;color:#fff;text-shadow:0 2px 0 rgba(0,0,0,.6);
 background:linear-gradient(180deg,var(--c2),var(--c1));border:4px solid rgba(255,255,255,.9);border-radius:14px;clip-path:polygon(16px 0,100% 0,calc(100% - 16px) 100%,0 100%)}
.med{position:relative;width:168px;height:168px}
.med svg{position:absolute;inset:0;width:100%;height:100%}
.med .n{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:Russo;font-size:80px;line-height:1;color:#fff;text-shadow:0 4px 0 rgba(0,0,0,.65),0 0 18px rgba(0,0,0,.5);padding-bottom:4px}
.gems{display:flex;gap:12px;margin-top:-2px}
.gem{width:38px;height:38px;transform:rotate(45deg);border:3px solid #fff;border-radius:6px;box-shadow:0 0 12px rgba(0,0,0,.6),inset 0 0 8px rgba(255,255,255,.5)}
.aff{height:46px;padding:0 20px;border-radius:24px;display:flex;align-items:center;gap:10px;background:rgba(6,9,24,.86);border:3px solid var(--c3);font-family:Barlow;font-weight:800;font-size:24px;letter-spacing:.12em;color:#fff;white-space:nowrap}
.aff i{width:14px;height:14px;border-radius:50%;background:var(--c3);box-shadow:0 0 10px var(--c3)}
.rules{top:1190px;height:232px;padding:16px 30px 16px 64px;flex-direction:column;justify-content:center;gap:12px;align-items:stretch}
.rules .rw{display:flex;align-items:center;gap:16px}
.rules .rw p{flex:1}
.thr{flex:0 0 76px;height:76px;margin-left:-104px;display:flex;align-items:center;justify-content:center;font-family:Russo;font-size:34px;color:#fff;text-shadow:0 2px 0 rgba(0,0,0,.6);
 clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%);background:linear-gradient(180deg,#fff,#9aa7bf);position:relative}
.thr::before{content:'';position:absolute;inset:5px;clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%);background:radial-gradient(circle at 40% 30%,#ff8a4a,#b8261a 60%,#3a0806)}
.thr.t2::before{background:radial-gradient(circle at 40% 30%,#ffe07a,#c78a14 60%,#4a2a02)}
.thr span{position:relative}
.rules.clash{padding-left:34px}
.stat{position:absolute;z-index:6;left:40px;bottom:38px;width:476px;height:120px;border-radius:62px;display:flex;overflow:hidden;border:5px solid #eef3ff;box-shadow:0 10px 20px rgba(0,0,0,.6),inset 0 0 0 3px rgba(0,0,0,.5)}
.stat>div{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1}
.stat .a{background:radial-gradient(circle at 40% 30%,#ff7a3a,#b8261a 62%,#3a0806)}
.stat .d{background:radial-gradient(circle at 60% 30%,#5fb4ff,#1f4f9a 62%,#07152e);border-left:4px solid #eef3ff}
.stat b{font-family:Russo;font-weight:400;font-size:62px;color:#fff;text-shadow:0 3px 0 rgba(0,0,0,.6)}
.stat b.sm{font-size:46px}
.stat small{font-family:Barlow;font-weight:800;font-size:23px;letter-spacing:.16em;color:#fff;margin-top:4px}
.meta{position:absolute;z-index:6;right:44px;bottom:40px;width:600px;display:flex;flex-direction:column;align-items:flex-end;gap:6px;font-family:Barlow;font-weight:800;color:#fff;text-shadow:0 2px 4px #000}
.meta .m1{font-size:30px;letter-spacing:.14em;display:flex;align-items:center;gap:12px}
.meta .m1 i{width:22px;height:22px;transform:rotate(45deg);background:var(--c2);border:3px solid #fff;border-radius:4px}
.meta .m2{font-size:24px;letter-spacing:.14em;opacity:.92}
.meta .m3{font-weight:600;font-size:19px;letter-spacing:.1em;opacity:.75;display:flex;align-items:center;gap:8px}
.meta .m3 img{height:26px}
.foot{display:none}
.serial{right:auto;left:50%;top:930px;transform:translateX(-50%);font-size:36px;padding:8px 26px}
/* tier variants of the new anatomy */
.foil .banner{background:linear-gradient(115deg,#ff3d6e,#ffb43a,#3dffa8,#3ad8ff,#7a5cff,#ff3dd8)}
.fullart .banner{background:linear-gradient(180deg,#2fa65a,#0f3a22)}
.ink .banner{background:#fff;color:#0b0b0b;border-color:#000;text-shadow:2px 2px 0 #ffd33a}
.ink .aff{background:#0b0b0b;border-color:#ffd33a;color:#ffd33a}
.ink .meta{color:#0b0b0b;text-shadow:none}.ink .meta .m1 i{background:#e02828;border-color:#000}
.ink .stat{border-color:#000;box-shadow:8px 8px 0 #000}.ink .stat .d{border-left-color:#000}
.chrome .banner{background:linear-gradient(135deg,#ffffff,#8796ad 30%,#f2f7ff 50%,#4a586e 72%,#e8f1ff);color:#0b1020;text-shadow:0 1px 0 #fff;border-color:#00f5ff;box-shadow:0 0 22px #ff2ad4}
.chrome .stat{border-color:#e6f6ff;box-shadow:0 0 26px rgba(0,245,255,.8),0 10px 20px rgba(0,0,0,.6)}
.chrome .aff{border-color:#ff2ad4;box-shadow:0 0 14px rgba(255,42,212,.7)}
.chrome .meta{color:#c9f6ff}
.cosmic .banner{background:linear-gradient(90deg,#3d1896,#146cc8);border-color:#f0c966;box-shadow:0 0 22px rgba(140,90,255,.9)}
.cosmic .stat{border-color:#f0c966;box-shadow:0 0 26px rgba(140,90,255,.85),0 10px 20px rgba(0,0,0,.6)}
.cosmic .aff{border-color:#f0c966}
.cosmic .meta{color:#efe6ff}
.gold .banner{background:linear-gradient(135deg,#fff7cf,#e6b53a 45%,#fff1b0 60%,#b9801c);color:#3a2404;text-shadow:0 1px 0 rgba(255,250,220,.8);border-color:#fff3c0}
.gold .stat{border-color:#ffe58a;box-shadow:0 0 26px rgba(255,214,110,.75),0 10px 20px rgba(0,0,0,.6)}
.gold .aff{border-color:#ffe58a;color:#ffe58a}
.gold .meta{color:#ffe9a6}
'''

FIT = '''<script>
(async()=>{await document.fonts.ready;await new Promise(r=>setTimeout(r,300));
const h=document.querySelector('.title h1');let s=74;while(h.scrollWidth>h.parentElement.clientWidth-60&&s>40){s-=2;h.style.fontSize=s+'px'}
const box=document.querySelector('.rules');const ps=box.querySelectorAll('p');let f=31;
const over=()=>box.scrollHeight>box.clientHeight+1;
while(over()&&f>21){f-=1;ps.forEach(p=>p.style.fontSize=f+'px')}
document.body.dataset.ready=1})();</script>'''

MED = '''<svg viewBox="0 0 200 200"><defs>
<linearGradient id="mr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="RIM1"/><stop offset=".5" stop-color="RIM2"/><stop offset="1" stop-color="RIM3"/></linearGradient>
<radialGradient id="mf" cx=".4" cy=".3" r=".8"><stop offset="0" stop-color="FILL1"/><stop offset="1" stop-color="FILL2"/></radialGradient></defs>
<circle cx="100" cy="100" r="96" fill="url(#mr)"/><circle cx="100" cy="100" r="80" fill="url(#mf)" stroke="rgba(0,0,0,.6)" stroke-width="4"/>
<path d="M40 86 A62 62 0 0 1 160 86 Z" fill="rgba(255,255,255,.14)"/></svg>'''
COSTFILL = ('#ff8a5a','#7a1010')

def card_html(c):
    col = PROP[c['pill']]; t = c['tier']
    full = t in ('fullart','chrome','gold','ink','cosmic')
    fig = c.get('fig')
    bgv = c.get('bg',('#fff','#888','#000'))
    art = f'<div class="art{" fig" if fig else ""}" style="--b1:{bgv[0]};--b2:{bgv[1]};--b3:{bgv[2]}">' + ('<div class="burst"></div><div class="hd"></div>' if fig else '') + f'<img src="{ART}/{c["art"]}" style="object-position:{c["pos"]}"></div>'
    layers = ''
    if full: layers += '<div class="topshade"></div><div class="shade"></div>'
    if t=='foil': layers += '<div class="holo"></div><div class="holo2"></div><div class="sparkle"></div>'
    if t=='ink': layers = '<div class="spot"></div><div class="panel"></div><div class="shade" style="height:600px;background:linear-gradient(0deg,rgba(244,239,226,.9),rgba(244,239,226,0))"></div>'
    if t=='chrome': layers += '<div class="scan"></div><div class="chromesheen"></div><div class="chromeframe"></div><div class="neon"></div>'
    if t=='cosmic': layers += '<div class="nebula"></div><div class="stars"></div><svg class="constellation" viewBox="0 0 1200 1600"><g stroke="#ffd97a" stroke-width="2" fill="#fff7d6" opacity=".7"><line x1="120" y1="260" x2="260" y2="190"/><line x1="260" y1="190" x2="380" y2="280"/><circle cx="120" cy="260" r="5"/><circle cx="260" cy="190" r="6"/><circle cx="380" cy="280" r="4"/><line x1="880" y1="210" x2="1040" y2="280"/><line x1="1040" y1="280" x2="960" y2="410"/><circle cx="880" cy="210" r="5"/><circle cx="1040" cy="280" r="6"/><circle cx="960" cy="410" r="4"/><circle cx="180" cy="840" r="5"/><line x1="180" y1="840" x2="96" y2="960"/><circle cx="96" cy="960" r="4"/><circle cx="1060" cy="790" r="5"/><line x1="1060" y1="790" x2="1110" y2="920"/><circle cx="1110" cy="920" r="4"/></g></svg><div class="irid"></div>'
    if t=='gold': layers += '<div class="goldwash"></div><div class="goldsheen"></div><div class="goldgrain"></div><div class="sparkle" style="opacity:.75"></div>'
    frame = '' if full else '<div class="base"></div><div class="dots"></div><div class="inner"></div>'
    if t=='ink': frame = '<div class="base"></div>'
    serial = '<div class="serial">SERIALIZED 001/100</div>' if t=='gold' else ''
    aff = f'<div class="aff"><i></i>{c["pill"]}</div>'
    if c['ctype']=='Contender':
        tr = f'<div class="tr"><div class="banner">CONTENDER</div><div class="med">{rim(MED,t,col)}<div class="n">{c["health"]}</div></div>{aff}</div>'
    else:
        g0 = GEM[c['gems'][0]]
        cost = rim(HEX,t,(COSTFILL[1],None,COSTFILL[0])) if c['gems'][0]=='Red' else rim(HEX,t,(g0[2],None,g0[0]))
        gems = ''.join(f'<div class="gem" style="background:radial-gradient(circle at 35% 30%,{GEM[g][0]},{GEM[g][1]} 60%,{GEM[g][2]})"></div>' for g in c['gems'])
        tr = f'<div class="tr"><div class="med">{cost}<div class="n">{c["cost"]}</div></div><div class="gems">{gems}</div>{aff}</div>'
    rows = ''
    k = 0
    for th, tx in c['abilities']:
        badge = ''
        if th:
            k += 1; badge = f'<div class="thr{" t2" if k==2 else ""}"><span>{th}</span></div>'
        rows += f'<div class="rw">{badge}<p>{rules(tx)}</p></div>'
    rcls = 'rules' + ('' if c['ctype']=='Contender' else ' clash')
    sm = ' class="sm"' if len(c['attack'])>3 else ''
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS.replace('FONTS',FONTS)}</style></head><body>
<div class="card {'full ' if full else ''}{t}" style="--c1:{col[0]};--c2:{col[1]};--c3:{col[2]}">
 {frame}{art}{layers}
 {tr}{serial}
 <div class="title"><h1>{html.escape(c['name'])}</h1></div>
 <div class="sub"><span>{html.escape(c['sub'].upper())}</span></div>
 <div class="{rcls}">{rows}</div>
 <div class="stat"><div class="a"><b{sm}>{c['attack']}</b><small>ATTACK</small></div><div class="d"><b>{c['defense']}</b><small>DEFENSE</small></div></div>
 <div class="meta"><div class="m1"><i></i>{c['ctype'].upper()} · {c['pill']}</div><div class="m2">{c['num']} · {c['rarity'].upper()}</div><div class="m3"><img src="{RES}">RISING EMPIRE STUDIOS · © THE NACELLE COMPANY</div></div>
</div>{FIT}</body></html>'''

tmp = R/'_src/cardhtml'; tmp.mkdir(parents=True, exist_ok=True)
only = sys.argv[1:]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=shutil.which('google-chrome'), args=['--no-sandbox','--allow-file-access-from-files'])
    pg = b.new_page(viewport={'width':1200,'height':1600}, device_scale_factor=1)
    for c in CARDS:
        if only and c['slug'] not in only: continue
        f = tmp/(c['slug']+'.html'); f.write_text(card_html(c))
        pg.goto(f.as_uri()); pg.wait_for_selector('body[data-ready="1"]', state='attached', timeout=20000); pg.wait_for_timeout(200)
        png = OUT/(c['slug']+'.png')
        pg.screenshot(path=str(png), omit_background=True)
        im = Image.open(png).convert('RGBA')
        bg = Image.new('RGB', im.size, (255,255,255)); bg.paste(im, mask=im.split()[3])
        bg.save(OUT/(c['slug']+'.jpg'), quality=90, optimize=True)
        im.save(OUT/(c['slug']+'.webp'), quality=88, method=6)
        im.resize((600,800), Image.LANCZOS).save(WEB/(c['slug']+'.webp'), quality=86, method=6)
        png.unlink(); print('rendered', c['slug'])
    b.close()
