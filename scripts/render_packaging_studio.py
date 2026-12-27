
import base64, shutil, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path("/workspace/nacelleverse-tcg-proposal-79a0547bdb")
FACES = ROOT / "_src/pkg_faces"
OUT = ROOT / "assets/packaging"
FACES.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)

def data_uri(path: Path) -> str:
    ext = path.suffix.lower().lstrip(".")
    mime = "image/jpeg" if ext in ("jpg", "jpeg") else f"image/{ext}"
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"

LOGO = data_uri(ROOT / "assets/official/nacelleverse-wordmark.png")
A = lambda n: data_uri(ROOT / "assets/art" / n)

FONTS_CSS = """
* { box-sizing:border-box; margin:0; padding:0; }
body { background:#070b1c; overflow:hidden; font-family:'Barlow Condensed',sans-serif; }
.lock { display:flex; flex-direction:column; align-items:center; }
.lock img { display:block; height:auto; filter:drop-shadow(0 6px 0 rgba(0,0,0,.85)) drop-shadow(0 10px 18px rgba(0,0,0,.8)); }
.lock .tcg { margin-top:10px; padding:6px 24px; border-radius:999px; background:linear-gradient(180deg,#ff5a2a,#c21f3a);
  border:2.5px solid #fff; box-shadow:0 4px 14px rgba(0,0,0,.8); font-family:'Russo One',sans-serif; letter-spacing:.2em; color:#fff; white-space:nowrap; }
.crimp { position:absolute; left:0; right:0; height:44px;
  background:repeating-linear-gradient(90deg,rgba(255,255,255,.3) 0 3px,rgba(0,0,0,.3) 3px 6px),linear-gradient(180deg,#c9d4e8,#59627a); }
.age { padding:2px 9px; border-radius:4px; border:1.5px solid rgba(255,255,255,.75); color:#fff; }
.hd { position:absolute; inset:0; background-image:radial-gradient(rgba(255,255,255,.08) 2px,transparent 2.5px); background-size:16px 16px; }
.burst { position:absolute; inset:-40%; background:repeating-conic-gradient(from 0deg at 50% 50%,rgba(255,255,255,.10) 0 6deg,rgba(255,255,255,0) 6deg 14deg); }
.bang { font-family:'Bangers',sans-serif; letter-spacing:.06em; color:#fff; text-shadow:4px 4px 0 #000, 0 0 16px rgba(0,0,0,.6); }
"""

def lock(w=320, fs=15):
    return f'<div class="lock"><img src="{LOGO}" style="width:{w}px"><div class="tcg" style="font-size:{fs}px">TRADING CARD GAME</div></div>'

def shot(page, html, w, h, name):
    page.set_viewport_size({"width": w, "height": h})
    page.set_content(f"<!doctype html><html><head><meta charset='utf-8'><style>{FONTS_CSS}</style></head><body>{html}</body></html>", wait_until="load")
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(150)
    page.screenshot(path=str(FACES / name))

DARK = "rgba(7,11,28"
def render_2d_faces(page):
    packs = [("pack-queen-bee.png", A("maxx89.jpg"), "50% 22%", "#2f7de1"), ("pack-eater.png", A("bikermice-trio.jpg"), "50% 30%", "#d9452b"), ("pack-eye.png", A("dargon.jpg"), "50% 20%", "#2fa65a")]
    for fname, art, pos, acc in packs:
        html = f"""<div style="position:relative;width:600px;height:920px;overflow:hidden;background:#070b1c">
          <img src="{art}" style="position:absolute;left:0;top:200px;width:600px;height:720px;object-fit:cover;object-position:{pos};filter:saturate(1.15) contrast(1.05)">
          <div style="position:absolute;left:0;right:0;top:0;height:380px;background:linear-gradient(180deg,{DARK},.97) 0%,{DARK},.75) 50%,{DARK},0))"></div>
          <div style="position:absolute;left:0;right:0;top:0;height:300px;overflow:hidden;opacity:.5"><div class="burst"></div></div>
          <div style="position:absolute;left:0;right:0;bottom:0;height:300px;background:linear-gradient(0deg,{DARK},.97) 0%,{DARK},.7) 50%,{DARK},0))"></div>
          <div style="position:absolute;left:0;top:0;bottom:0;width:14px;background:{acc}"></div><div style="position:absolute;right:0;top:0;bottom:0;width:14px;background:{acc}"></div>
          <div class="crimp" style="top:0"></div><div class="crimp" style="bottom:0"></div>
          <div style="position:absolute;top:78px;left:0;right:0;display:flex;justify-content:center">{lock(470,17)}</div>
          <div style="position:absolute;left:0;right:0;bottom:92px;display:flex;flex-direction:column;align-items:center;gap:10px">
            <div class="bang" style="font-size:58px">BOOSTER PACK</div>
            <div style="display:flex;gap:14px;align-items:center;font-weight:800;font-size:20px;letter-spacing:.16em;color:#fff"><span>12 CARDS PER PACK</span><span class="age">AGES 8+</span></div>
          </div></div>"""
        shot(page, html, 600, 920, fname)

    decks = [("solar", A("roboforce-team.jpg"), "50% 30%", "ROBOFORCE", "#2f7de1"), ("seeker", A("throttle-bisley.jpg"), "50% 30%", "BIKER MICE FROM MARS", "#d9452b")]
    for slug, art, pos, title, acc in decks:
        front = f"""<div style="position:relative;width:640px;height:940px;overflow:hidden;background:#070b1c">
          <img src="{art}" style="position:absolute;left:0;right:0;top:220px;width:100%;height:720px;object-fit:cover;object-position:{pos}">
          <div style="position:absolute;left:0;right:0;top:0;height:340px;background:linear-gradient(180deg,{DARK},.96),{DARK},0))"></div>
          <div style="position:absolute;left:0;right:0;bottom:0;height:400px;background:linear-gradient(0deg,{DARK},.98) 0%,{DARK},.78) 55%,{DARK},0))"></div>
          <div style="position:absolute;inset:14px;border:4px solid {acc};border-radius:12px;box-shadow:inset 0 0 0 2px rgba(255,255,255,.5)"></div>
          <div style="position:absolute;top:64px;left:0;right:0;display:flex;justify-content:center">{lock(500,18)}</div>
          <div style="position:absolute;left:0;right:0;bottom:150px;display:flex;justify-content:center">
            <div class="bang" style="padding:8px 34px;border-radius:14px;background:linear-gradient(90deg,#070b1c,{acc},#070b1c);border:3px solid #fff;font-size:44px;white-space:nowrap">{title}</div></div>
          <div style="position:absolute;left:0;right:0;bottom:100px;text-align:center;font-family:'Russo One',sans-serif;font-size:24px;letter-spacing:.2em;color:#fff">STARTER DECK</div>
          <div style="position:absolute;left:0;right:0;bottom:44px;display:flex;justify-content:center;gap:16px;align-items:center;font-weight:800;font-size:20px;letter-spacing:.14em;color:#fff"><span>50-CARD READY-TO-PLAY DECK</span><span class="age">AGES 8+</span></div>
        </div>"""
        shot(page, front, 640, 940, f"deck-{slug}-front.png")
        side = f"""<div style="position:relative;width:220px;height:940px;overflow:hidden;background:#070b1c;display:flex;align-items:center;justify-content:center">
          <img src="{art}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos};filter:brightness(.4)">
          <div style="position:absolute;left:0;top:0;bottom:0;width:10px;background:{acc}"></div>
          <div class="bang" style="position:relative;writing-mode:vertical-rl;transform:rotate(180deg);font-size:40px;white-space:nowrap">{title}</div>
          <div style="position:absolute;bottom:30px;left:0;right:0;text-align:center"><span class="age" style="font-weight:800;font-size:15px">AGES 8+</span></div></div>"""
        shot(page, side, 220, 940, f"deck-{slug}-side.png")

    key = A("nv0-wrap.jpg")
    header = f"""<div style="position:relative;width:1200px;height:760px;overflow:hidden;background:#070b1c">
      <img src="{key}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 40%;filter:saturate(1.1)">
      <div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 30%,rgba(0,0,0,.05),rgba(0,0,0,.6) 78%)"></div>
      <div style="position:absolute;left:0;right:0;top:0;height:300px;background:linear-gradient(180deg,{DARK},.85),{DARK},0))"></div>
      <div style="position:absolute;top:60px;left:0;right:0;display:flex;justify-content:center">{lock(780,26)}</div>
      <div class="bang" style="position:absolute;left:0;right:0;bottom:56px;text-align:center;font-size:84px">BOOSTER DISPLAY</div></div>"""
    shot(page, header, 1200, 760, "box-header.png")
    def strips(arts, w, h, skew=70):
        n=len(arts); seg=w/n; out=''
        for i,(src,pos) in enumerate(arts):
            x0=i*seg; x1=(i+1)*seg
            l0=0 if i==0 else x0+skew/2; l1=w if i==n-1 else x1+skew/2
            b0=0 if i==0 else x0-skew/2; b1=w if i==n-1 else x1-skew/2
            poly=f"polygon({l0}px 0,{l1}px 0,{b1}px {h}px,{b0}px {h}px)"
            out+=f'<div style="position:absolute;inset:0;clip-path:{poly}"><img src="{src}" style="position:absolute;left:{max(0,x0-120)}px;top:0;width:{seg+240}px;height:{h}px;object-fit:cover;object-position:{pos};filter:saturate(1.3) contrast(1.08)"></div>'
            if i>0:
                out+=f'<div style="position:absolute;inset:0;clip-path:polygon({x0+skew/2-5}px 0,{x0+skew/2+5}px 0,{x0-skew/2+5}px {h}px,{x0-skew/2-5}px {h}px);background:#05070f"></div>'
        return out
    xover=[(A("bikermice-trio.jpg"),"50% 30%"),(A("roboforce-team.jpg"),"50% 35%"),(A("dargon.jpg"),"50% 20%"),(A("powerlords.jpg"),"50% 30%")]
    glow = "radial-gradient(ellipse 46% 60% at 50% 44%,rgba(7,11,28,.86),rgba(7,11,28,.55) 55%,rgba(7,11,28,0) 100%)"
    front = f"""<div style="position:relative;width:1200px;height:440px;overflow:hidden;background:#070b1c">
      {strips(xover,1200,440)}
      <div style="position:absolute;inset:-40%;opacity:.55;mix-blend-mode:overlay"><div class="burst"></div></div>
      <div style="position:absolute;inset:0;background:{glow}"></div>
      <div style="position:absolute;left:0;right:0;bottom:0;height:120px;background:linear-gradient(0deg,rgba(7,11,28,.95),rgba(7,11,28,0))"></div>
      <div style="position:absolute;inset:14px;border:6px solid transparent;border-radius:12px;background:linear-gradient(135deg,#fff7cf,#e6b53a 30%,#fff1b0 50%,#b9801c 70%,#ffe58a) border-box;-webkit-mask:linear-gradient(#000 0 0) padding-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude"></div>
      <div style="position:absolute;top:66px;left:0;right:0;display:flex;justify-content:center">{lock(640,21)}</div>
      <div style="position:absolute;left:0;right:0;bottom:40px;display:flex;justify-content:center;gap:22px;align-items:center;font-weight:800;font-size:32px;letter-spacing:.14em;color:#fff;text-shadow:0 3px 6px #000"><span>24 BOOSTER PACKS &middot; 12 CARDS PER PACK</span><span class="age" style="font-size:22px;background:rgba(7,11,28,.7)">AGES 8+</span></div></div>"""
    shot(page, front, 1200, 440, "box-front.png")
    sideart=[(A("moomesa.jpg"),"55% 40%"),(A("garloo.jpg"),"50% 25%")]
    side = f"""<div style="position:relative;width:800px;height:440px;overflow:hidden;background:#070b1c">
      {strips(sideart,800,440)}
      <div style="position:absolute;inset:0;background:{glow}"></div>
      <div style="position:absolute;left:0;right:0;bottom:0;height:130px;background:linear-gradient(0deg,rgba(7,11,28,.95),rgba(7,11,28,0))"></div>
      <div style="position:absolute;inset:14px;border:5px solid #e6b53a;border-radius:12px"></div>
      <div style="position:absolute;top:70px;left:0;right:0;display:flex;justify-content:center">{lock(500,18)}</div>
      <div style="position:absolute;left:0;right:0;bottom:46px;text-align:center;font-weight:800;font-size:26px;letter-spacing:.16em;color:#fff;text-shadow:0 3px 6px #000">24 BOOSTER PACKS</div></div>"""
    shot(page, side, 800, 440, "box-side.png")

    feast = A("powerlords.jpg")
    coll = f"""<div style="position:relative;width:1200px;height:760px;overflow:hidden;background:#070b1c">
      <img src="{feast}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 28%">
      <div style="position:absolute;left:0;right:0;top:0;height:320px;background:linear-gradient(180deg,{DARK},.9),{DARK},0))"></div>
      <div style="position:absolute;left:0;right:0;bottom:0;height:320px;background:linear-gradient(0deg,{DARK},.98),{DARK},0))"></div>
      <div style="position:absolute;inset:16px;border:4px solid #ffd45a;border-radius:12px;box-shadow:inset 0 0 0 2px rgba(255,255,255,.5)"></div>
      <div style="position:absolute;top:50px;left:0;right:0;display:flex;justify-content:center">{lock(680,23)}</div>
      <div class="bang" style="position:absolute;left:0;right:0;bottom:112px;text-align:center;font-size:84px">COLLECTOR LAUNCH BOX</div>
      <div style="position:absolute;left:0;right:0;bottom:58px;display:flex;justify-content:center;gap:18px;align-items:center;font-weight:800;font-size:24px;letter-spacing:.18em;color:#ffe58a"><span>COLLECTOR EDITION</span><span class="age">AGES 8+</span></div></div>"""
    shot(page, coll, 1200, 760, "collector-front.png")
    cside = f"""<div style="position:relative;width:280px;height:760px;overflow:hidden;background:#070b1c;display:flex;align-items:center;justify-content:center">
      <img src="{feast}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:20% 40%;filter:brightness(.42)">
      <div class="bang" style="position:relative;writing-mode:vertical-rl;transform:rotate(180deg);font-size:44px;white-space:nowrap">COLLECTOR LAUNCH BOX</div></div>"""
    shot(page, cside, 280, 760, "collector-side.png")
    print("faces rendered")

THREE_JS = (Path(__file__).parent/"vendor/three.min.js").read_text()

STUDIO_HTML = """<!doctype html>
<html>
<head>
<meta charset="utf-8" />
<style>
  html, body { margin:0; padding:0; width:1200px; height:900px; overflow:hidden; background:#08121c; }
  canvas { display:block; width:1200px; height:900px; }
</style>
<script>
""" + THREE_JS + """
</script>
</head>
<body>
<canvas id="c" width="1200" height="900"></canvas>
<script>
const canvas = document.getElementById('c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
renderer.setSize(1200, 900, false);
renderer.setPixelRatio(1);
renderer.outputEncoding = THREE.sRGBEncoding;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.18;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;

// Procedural Studio Softbox Environment Map for genuine specular foil & UV-gloss reflections!
function makeStudioEnvMap() {
  const pmrem = new THREE.PMREMGenerator(renderer);
  const envScene = new THREE.Scene();
  envScene.background = new THREE.Color(0x0b1622);
  // Overhead warm softbox
  const box1 = new THREE.Mesh(new THREE.PlaneGeometry(14, 6), new THREE.MeshBasicMaterial({ color: 0xfff5e0, side: THREE.DoubleSide }));
  box1.position.set(2, 8, 4); box1.lookAt(0, 0, 0); envScene.add(box1);
  // Left cool fill strip
  const box2 = new THREE.Mesh(new THREE.PlaneGeometry(4, 10), new THREE.MeshBasicMaterial({ color: 0x7de0ff, side: THREE.DoubleSide }));
  box2.position.set(-9, 3, 4); box2.lookAt(0, 0, 0); envScene.add(box2);
  // Right warm rim strip
  const box3 = new THREE.Mesh(new THREE.PlaneGeometry(3, 9), new THREE.MeshBasicMaterial({ color: 0xffd27a, side: THREE.DoubleSide }));
  box3.position.set(9, 4, -5); box3.lookAt(0, 0, 0); envScene.add(box3);
  const rt = pmrem.fromScene(envScene, 0.04);
  pmrem.dispose();
  return rt.texture;
}
const studioEnv = makeStudioEnvMap();

const loader = new THREE.TextureLoader();
function loadTex(url) {
  return new Promise((res, rej) => {
    loader.load(url, t => {
      t.encoding = THREE.sRGBEncoding;
      t.anisotropy = 16;
      res(t);
    }, undefined, rej);
  });
}

// Realistic metallic foil crimp + subtle soft diagonal foil creasing bump map
function makeCrimpBump() {
  const cv = document.createElement('canvas');
  cv.width = 512; cv.height = 512;
  const ctx = cv.getContext('2d');
  ctx.fillStyle = '#808080';
  ctx.fillRect(0, 0, 512, 512);
  // Soft vertical belly curvature + subtle foil pinch creases near seals
  const g = ctx.createLinearGradient(0, 0, 512, 0);
  g.addColorStop(0, '#626262'); g.addColorStop(0.22, '#8b8b8b'); g.addColorStop(0.5, '#9d9d9d'); g.addColorStop(0.78, '#878787'); g.addColorStop(1, '#626262');
  ctx.fillStyle = g;
  ctx.fillRect(0, 28, 512, 456);
  // Subtle diagonal foil tension creases near top & bottom crimp
  for (let i = 0; i < 14; i++) {
    const x = 36 + i * 34;
    ctx.strokeStyle = (i % 2 === 0) ? 'rgba(255,255,255,0.12)' : 'rgba(0,0,0,0.12)';
    ctx.lineWidth = 4;
    ctx.beginPath(); ctx.moveTo(x, 28); ctx.lineTo(x + (x < 256 ? 18 : -18), 86); ctx.stroke();
    ctx.beginPath(); ctx.moveTo(x, 484); ctx.lineTo(x + (x < 256 ? 18 : -18), 426); ctx.stroke();
  }
  // Crisp vertical metallic crimp teeth top & bottom
  for (let x = 0; x < 512; x += 5) {
    ctx.fillStyle = (x % 10 === 0) ? '#ffffff' : '#242424';
    ctx.fillRect(x, 0, 2.5, 28);
    ctx.fillRect(x, 484, 2.5, 28);
  }
  const tex = new THREE.CanvasTexture(cv);
  tex.wrapS = THREE.ClampToEdgeWrapping;
  tex.wrapT = THREE.ClampToEdgeWrapping;
  return tex;
}
const crimpBump = makeCrimpBump();

function makeBackdropTex(c1, c2, glowHex) {
  const cv = document.createElement('canvas');
  cv.width = 1200; cv.height = 900;
  const ctx = cv.getContext('2d');
  const bg = ctx.createRadialGradient(600, 380, 30, 600, 420, 820);
  bg.addColorStop(0, '#1d2468'); bg.addColorStop(0.38, '#141942'); bg.addColorStop(1, '#090d24');
  ctx.fillStyle = bg; ctx.fillRect(0, 0, 1200, 900);
  function glow(x, y, r, c) { const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, c); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, 1200, 900); }
  glow(40, 300, 560, 'rgba(58,216,255,0.30)');
  glow(1160, 320, 560, 'rgba(255,61,216,0.28)');
  glow(600, -60, 520, 'rgba(255,212,90,0.20)');
  glow(600, 430, 520, glowHex);
  let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 170; i++) { const x = rnd() * 1200, y = rnd() * 600, r = rnd() * 1.6 + 0.3; ctx.fillStyle = 'rgba(255,255,255,' + (0.25 + rnd() * 0.55) + ')'; ctx.beginPath(); ctx.arc(x, y, r, 0, 6.283); ctx.fill(); }
  // reflective acrylic floor + faint synthwave grid
  const fl = ctx.createLinearGradient(0, 610, 0, 900);
  fl.addColorStop(0, 'rgba(140,150,255,0.16)'); fl.addColorStop(0.12, 'rgba(60,70,170,0.10)'); fl.addColorStop(1, 'rgba(9,13,36,0.0)');
  ctx.fillStyle = fl; ctx.fillRect(0, 610, 1200, 290);
  const hl = ctx.createLinearGradient(0, 0, 1200, 0);
  hl.addColorStop(0, 'rgba(58,216,255,0)'); hl.addColorStop(0.3, 'rgba(58,216,255,0.45)'); hl.addColorStop(0.5, 'rgba(255,255,255,0.55)'); hl.addColorStop(0.7, 'rgba(255,61,216,0.45)'); hl.addColorStop(1, 'rgba(255,61,216,0)');
  ctx.fillStyle = hl; ctx.fillRect(0, 612, 1200, 2);
  ctx.strokeStyle = 'rgba(255,61,216,0.10)'; ctx.lineWidth = 1.5;
  for (let i = -12; i <= 12; i++) { ctx.beginPath(); ctx.moveTo(600 + i * 40, 614); ctx.lineTo(600 + i * 190, 900); ctx.stroke(); }
  for (let k = 1; k < 7; k++) { const y = 614 + Math.pow(k / 7, 1.8) * 286; ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(1200, y); ctx.stroke(); }
  const tex = new THREE.CanvasTexture(cv);
  tex.encoding = THREE.sRGBEncoding;
  return tex;
}

function createPillowedPack(frontTex, w = 2.0, h = 3.15, depth = 0.28) {
  const segX = 32, segY = 44;
  const group = new THREE.Group();

  function buildFace(sign) {
    const geom = new THREE.PlaneGeometry(w, h, segX, segY);
    const pos = geom.attributes.position;
    for (let i = 0; i < pos.count; i++) {
      const x = pos.getX(i);
      const y = pos.getY(i);
      const nx = x / (w / 2);
      const ny = y / (h / 2);
      const absY = Math.abs(ny);
      let z = 0;
      if (absY < 0.87) {
        const ty = absY / 0.87;
        const archX = Math.cos(nx * Math.PI * 0.5);
        const archY = Math.cos(ty * Math.PI * 0.5);
        // Add subtle organic foil wave
        const ripple = Math.sin(nx * 6.0) * 0.008 * (1 - absY);
        z = Math.pow(Math.max(0, archX), 0.52) * Math.pow(Math.max(0, archY), 0.40) * (depth * 0.5) + ripple;
      } else {
        z = 0.010;
      }
      pos.setZ(i, sign * z);
    }
    if (sign < 0) {
      const idx = geom.index;
      for (let i = 0; i < idx.count; i += 3) {
        const b = idx.getX(i + 1), c = idx.getX(i + 2);
        idx.setX(i + 1, c); idx.setX(i + 2, b);
      }
    }
    geom.computeVertexNormals();
    const mat = sign > 0
      ? new THREE.MeshPhysicalMaterial({
          map: frontTex,
          bumpMap: crimpBump,
          bumpScale: 0.022,
          envMap: studioEnv,
          envMapIntensity: 0.85,
          metalness: 0.28,
          roughness: 0.24,
          clearcoat: 0.82,
          clearcoatRoughness: 0.16,
        })
      : new THREE.MeshStandardMaterial({ color: 0x0e1722, metalness: 0.55, roughness: 0.35 });
    const mesh = new THREE.Mesh(geom, mat);
    mesh.castShadow = true;
    mesh.receiveShadow = true;
    return mesh;
  }

  group.add(buildFace(1));
  group.add(buildFace(-1));
  return group;
}

function setupScene(c1, c2, glowHex) {
  const scene = new THREE.Scene();
  scene.background = makeBackdropTex(c1, c2, glowHex);
  scene.environment = studioEnv;

  const camera = new THREE.PerspectiveCamera(31, 1200 / 900, 0.1, 100);

  const hemi = new THREE.HemisphereLight(0xe5f5ff, 0x162432, 0.72);
  scene.add(hemi);

  const key = new THREE.DirectionalLight(0xfff6e5, 1.38);
  key.position.set(5.5, 9.5, 7.5);
  key.castShadow = true;
  key.shadow.mapSize.width = 2048;
  key.shadow.mapSize.height = 2048;
  key.shadow.camera.near = 1; key.shadow.camera.far = 30;
  const d = 7;
  key.shadow.camera.left = -d; key.shadow.camera.right = d;
  key.shadow.camera.top = d; key.shadow.camera.bottom = -d;
  key.shadow.bias = -0.0005;
  key.shadow.radius = 6;
  scene.add(key);

  const fill = new THREE.DirectionalLight(0x7be0ff, 0.48);
  fill.position.set(-7, 4.5, 5);
  scene.add(fill);

  const rim = new THREE.DirectionalLight(0xffd27a, 0.68);
  rim.position.set(-2, 6, -8);
  scene.add(rim);

  // Soft studio ground reflection + contact shadow catcher
  const floorGeo = new THREE.PlaneGeometry(40, 40);
  const floorMat = new THREE.ShadowMaterial({ opacity: 0.56 });
  const floor = new THREE.Mesh(floorGeo, floorMat);
  floor.rotation.x = -Math.PI / 2;
  floor.position.y = 0;
  floor.receiveShadow = true;
  scene.add(floor);

  return { scene, camera };
}

window.renderSKU = async function(sku, baseUrl) {
  if (sku === 'booster_pack') {
    const { scene, camera } = setupScene('#2a1414', '#0d0607', 'rgba(255, 120, 70, 0.24)');
    const [tBee, tEater, tEye] = await Promise.all([
      loadTex(baseUrl + '/pack-queen-bee.png'),
      loadTex(baseUrl + '/pack-eater.png'),
      loadTex(baseUrl + '/pack-eye.png'),
    ]);

    const pLeft = createPillowedPack(tEye, 2.05, 3.22, 0.28);
    pLeft.position.set(-1.35, 1.72, -0.35);
    pLeft.rotation.set(-0.04, 0.22, 0.16);
    scene.add(pLeft);

    const pRight = createPillowedPack(tEater, 2.05, 3.22, 0.28);
    pRight.position.set(1.38, 1.72, -0.35);
    pRight.rotation.set(-0.04, -0.22, -0.16);
    scene.add(pRight);

    const pMid = createPillowedPack(tBee, 2.15, 3.38, 0.34);
    pMid.position.set(0, 1.85, 0.28);
    pMid.rotation.set(-0.06, 0.05, 0.0);
    scene.add(pMid);

    camera.position.set(0.0, 2.55, 8.2);
    camera.lookAt(0, 1.75, 0);
    renderer.render(scene, camera);
    return 'ok';
  }

  if (sku === 'booster_box') {
    const { scene, camera } = setupScene('#1f1a24', '#0a080c', 'rgba(244, 190, 90, 0.20)');
    const [tHeader, tFront, tSide, tBee, tEater, tEye] = await Promise.all([
      loadTex(baseUrl + '/box-header.png'),
      loadTex(baseUrl + '/box-front.png'),
      loadTex(baseUrl + '/box-side.png'),
      loadTex(baseUrl + '/pack-queen-bee.png'),
      loadTex(baseUrl + '/pack-eater.png'),
      loadTex(baseUrl + '/pack-eye.png'),
    ]);

    const boxGroup = new THREE.Group();
    const W = 4.6, H = 1.48, D = 3.05, wall = 0.09;

    const goldMat = new THREE.MeshPhysicalMaterial({ color: 0xe3b13c, envMap: studioEnv, envMapIntensity: 0.9, metalness: 0.72, roughness: 0.24, clearcoat: 0.5 });
    const darkCardMat = new THREE.MeshStandardMaterial({ color: 0x0b151e, roughness: 0.65, metalness: 0.15 });
    const frontMat = new THREE.MeshPhysicalMaterial({ map: tFront, envMap: studioEnv, envMapIntensity: 0.55, roughness: 0.26, metalness: 0.12, clearcoat: 0.68, clearcoatRoughness: 0.18 });
    const sideMat = new THREE.MeshPhysicalMaterial({ map: tSide, envMap: studioEnv, envMapIntensity: 0.55, roughness: 0.26, metalness: 0.12, clearcoat: 0.68, clearcoatRoughness: 0.18 });

    const trayFloor = new THREE.Mesh(new THREE.BoxGeometry(W, 0.08, D), darkCardMat);
    trayFloor.position.set(0, 0.04, 0);
    trayFloor.castShadow = true; trayFloor.receiveShadow = true;
    boxGroup.add(trayFloor);

    const frontWall = new THREE.Mesh(new THREE.BoxGeometry(W, H, wall), [goldMat, goldMat, goldMat, goldMat, frontMat, darkCardMat]);
    frontWall.position.set(0, H / 2, D / 2 - wall / 2);
    frontWall.castShadow = true; frontWall.receiveShadow = true;
    boxGroup.add(frontWall);

    const leftWall = new THREE.Mesh(new THREE.BoxGeometry(wall, H, D), [darkCardMat, sideMat, goldMat, goldMat, goldMat, goldMat]);
    leftWall.position.set(-W / 2 + wall / 2, H / 2, 0);
    leftWall.castShadow = true; leftWall.receiveShadow = true;
    boxGroup.add(leftWall);

    const rightWall = new THREE.Mesh(new THREE.BoxGeometry(wall, H, D), [sideMat, darkCardMat, goldMat, goldMat, goldMat, goldMat]);
    rightWall.position.set(W / 2 - wall / 2, H / 2, 0);
    rightWall.castShadow = true; rightWall.receiveShadow = true;
    boxGroup.add(rightWall);

    const backWall = new THREE.Mesh(new THREE.BoxGeometry(W, H, wall), darkCardMat);
    backWall.position.set(0, H / 2, -D / 2 + wall / 2);
    backWall.castShadow = true;
    boxGroup.add(backWall);

    const hW = W, hH = 2.68;
    const shape = new THREE.Shape();
    const hw = hW / 2;
    shape.moveTo(-hw, 0);
    shape.lineTo(-hw, 0.52);
    shape.lineTo(-hw + 0.24, 0.52);
    shape.lineTo(-hw + 0.24, hH - 0.30);
    shape.quadraticCurveTo(-hw + 0.24, hH, -hw + 0.58, hH);
    shape.lineTo(hw - 0.58, hH);
    shape.quadraticCurveTo(hw - 0.24, hH, hw - 0.24, hH - 0.30);
    shape.lineTo(hw - 0.24, 0.52);
    shape.lineTo(hw, 0.52);
    shape.lineTo(hw, 0);
    shape.closePath();

    const extrudeGeom = new THREE.ExtrudeGeometry(shape, { depth: 0.08, bevelEnabled: true, bevelThickness: 0.025, bevelSize: 0.025, bevelSegments: 3 });
    const posAttr = extrudeGeom.attributes.position;
    const uvAttr = extrudeGeom.attributes.uv;
    for (let i = 0; i < posAttr.count; i++) {
      uvAttr.setXY(i, (posAttr.getX(i) + hw) / hW, posAttr.getY(i) / hH);
    }
    const headerFaceMat = new THREE.MeshPhysicalMaterial({ map: tHeader, envMap: studioEnv, envMapIntensity: 0.55, roughness: 0.24, metalness: 0.1, clearcoat: 0.68, clearcoatRoughness: 0.18 });
    const headerMesh = new THREE.Mesh(extrudeGeom, [headerFaceMat, goldMat]);
    headerMesh.position.set(0, H - 0.02, -D / 2);
    headerMesh.castShadow = true; headerMesh.receiveShadow = true;
    boxGroup.add(headerMesh);

    const colTex = [tEye, tBee, tEater];
    const colX = [-1.42, 0.0, 1.42];
    for (let c = 0; c < 3; c++) {
      for (let r = 0; r < 8; r++) {
        const pack = createPillowedPack(colTex[c], 1.32, 2.02, 0.15);
        const zPos = -D / 2 + 0.34 + r * 0.32;
        pack.position.set(colX[c], 1.24, zPos);
        pack.rotation.set(-0.22, 0, 0);
        boxGroup.add(pack);
      }
    }

    boxGroup.rotation.y = 0.44;
    boxGroup.position.set(0.05, 0.0, 0.0);
    scene.add(boxGroup);

    camera.position.set(0.0, 4.15, 10.6);
    camera.lookAt(0.0, 1.85, 0.0);
    renderer.render(scene, camera);
    return 'ok';
  }

  if (sku === 'starter_decks') {
    const { scene, camera } = setupScene('#141c2c', '#070a12', 'rgba(110, 170, 255, 0.20)');
    const [tSolF, tSolS, tSekF, tSekS] = await Promise.all([
      loadTex(baseUrl + '/deck-solar-front.png'),
      loadTex(baseUrl + '/deck-solar-side.png'),
      loadTex(baseUrl + '/deck-seeker-front.png'),
      loadTex(baseUrl + '/deck-seeker-side.png'),
    ]);

    const topMat = new THREE.MeshPhysicalMaterial({ color: 0x162230, envMap: studioEnv, envMapIntensity: 0.7, metalness: 0.25, roughness: 0.25, clearcoat: 0.8 });
    const darkBack = new THREE.MeshStandardMaterial({ color: 0x0b121c, roughness: 0.5 });

    function makeTuckBox(fTex, sTex) {
      const fMat = new THREE.MeshPhysicalMaterial({ map: fTex, envMap: studioEnv, envMapIntensity: 0.62, roughness: 0.20, metalness: 0.12, clearcoat: 0.85, clearcoatRoughness: 0.14 });
      const sMat = new THREE.MeshPhysicalMaterial({ map: sTex, envMap: studioEnv, envMapIntensity: 0.58, roughness: 0.22, metalness: 0.14, clearcoat: 0.78, clearcoatRoughness: 0.16 });
      const geo = new THREE.BoxGeometry(2.22, 3.26, 0.78);
      const mesh = new THREE.Mesh(geo, [sMat, sMat, topMat, darkBack, fMat, darkBack]);
      mesh.castShadow = true; mesh.receiveShadow = true;
      return mesh;
    }

    const dSolar = makeTuckBox(tSolF, tSolS);
    dSolar.position.set(-1.32, 1.63, 0.38);
    dSolar.rotation.y = 0.48;
    scene.add(dSolar);

    const dSeeker = makeTuckBox(tSekF, tSekS);
    dSeeker.position.set(1.28, 1.63, -0.25);
    dSeeker.rotation.y = -0.46;
    scene.add(dSeeker);

    camera.position.set(0.0, 2.35, 8.6);
    camera.lookAt(0, 1.62, 0);
    renderer.render(scene, camera);
    return 'ok';
  }

  if (sku === 'collector_box') {
    const { scene, camera } = setupScene('#231530', '#0b0710', 'rgba(255, 208, 110, 0.24)');
    const [tCollF, tCollS, tCardGold, tCardHero] = await Promise.all([
      loadTex(baseUrl + '/collector-front.png'),
      loadTex(baseUrl + '/collector-side.png'),
      loadTex(baseUrl + '/card-gold.png'),
      loadTex(baseUrl + '/card-solar.png'),
    ]);

    const topMat = new THREE.MeshPhysicalMaterial({ color: 0x162230, envMap: studioEnv, envMapIntensity: 0.7, metalness: 0.3, roughness: 0.25, clearcoat: 0.8 });
    const goldEdge = new THREE.MeshPhysicalMaterial({ color: 0xe3b13c, envMap: studioEnv, envMapIntensity: 0.9, metalness: 0.72, roughness: 0.24, clearcoat: 0.6 });
    const darkBack = new THREE.MeshStandardMaterial({ color: 0x0a131c, roughness: 0.5 });
    const fMat = new THREE.MeshPhysicalMaterial({ map: tCollF, envMap: studioEnv, envMapIntensity: 0.62, roughness: 0.20, metalness: 0.12, clearcoat: 0.85, clearcoatRoughness: 0.14 });
    const sMat = new THREE.MeshPhysicalMaterial({ map: tCollS, envMap: studioEnv, envMapIntensity: 0.58, roughness: 0.22, metalness: 0.14, clearcoat: 0.78, clearcoatRoughness: 0.16 });

    const box = new THREE.Mesh(new THREE.BoxGeometry(4.15, 2.65, 1.04), [sMat, sMat, topMat, darkBack, fMat, darkBack]);
    box.position.set(-0.82, 1.325, -0.10);
    box.rotation.y = 0.38;
    box.castShadow = true; box.receiveShadow = true;
    scene.add(box);

    const cMat1 = new THREE.MeshPhysicalMaterial({ map: tCardHero, envMap: studioEnv, envMapIntensity: 0.75, roughness: 0.18, metalness: 0.18, clearcoat: 0.92, transparent: true });
    const c1 = new THREE.Mesh(new THREE.BoxGeometry(1.18, 1.65, 0.03), [goldEdge, goldEdge, goldEdge, goldEdge, cMat1, darkBack]);
    c1.position.set(2.15, 0.86, 0.32);
    c1.rotation.set(-0.08, -0.26, -0.11);
    c1.castShadow = true;
    scene.add(c1);

    const cMat2 = new THREE.MeshPhysicalMaterial({ map: tCardGold, envMap: studioEnv, envMapIntensity: 0.85, roughness: 0.16, metalness: 0.24, clearcoat: 0.95, transparent: true });
    const c2 = new THREE.Mesh(new THREE.BoxGeometry(1.22, 1.71, 0.03), [goldEdge, goldEdge, goldEdge, goldEdge, cMat2, darkBack]);
    c2.position.set(1.62, 0.88, 0.68);
    c2.rotation.set(-0.08, -0.16, 0.05);
    c2.castShadow = true;
    scene.add(c2);

    camera.position.set(0.15, 2.35, 9.4);
    camera.lookAt(0.15, 1.28, 0.05);
    renderer.render(scene, camera);
    return 'ok';
  }
};
</script>
</body>
</html>"""

def main():
    shutil.copy2(ROOT / "assets/cards/throttle-gold.jpg", FACES / "card-gold.png")
    shutil.copy2(ROOT / "assets/cards/maxx-89.jpg", FACES / "card-solar.png")
    (FACES / "studio.html").write_text(STUDIO_HTML)

    class Handler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(FACES), **kwargs)
        def log_message(self, *args):
            pass

    srv = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()

    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path=shutil.which("google-chrome"),
            args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-webgl", "--ignore-gpu-blocklist"],
        )
        page = browser.new_page(viewport={"width": 1200, "height": 900}, device_scale_factor=1)
        page.on("pageerror", lambda e: print("PAGEERROR:", e))

        render_2d_faces(page)

        page.set_viewport_size({"width": 1200, "height": 900})
        page.goto(f"http://127.0.0.1:{port}/studio.html", wait_until="networkidle")

        for sku, out_name in [
            ("booster_pack", "sku-booster-pack.png"),
            ("booster_box", "sku-booster-box.png"),
            ("starter_decks", "sku-starter-decks.png"),
            ("collector_box", "sku-collector-box.png"),
        ]:
            res = page.evaluate(f"window.renderSKU('{sku}', 'http://127.0.0.1:{port}')")
            page.wait_for_timeout(150)
            page.screenshot(path=str(OUT / out_name))
            print(f"Rendered {out_name}: {res}")

        browser.close()
    srv.shutdown()

if __name__ == "__main__":
    main()
