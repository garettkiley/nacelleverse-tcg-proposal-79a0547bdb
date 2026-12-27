
import shutil, sys, json, io
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
R=Path('/workspace/nacelleverse-tcg-proposal-79a0547bdb'); Q=R/'qa_renders'; Q.mkdir(exist_ok=True)
URL=(R/'index.html').as_uri()
ENGINE=sys.argv[1] if len(sys.argv)>1 else 'chromium'
def save(png_bytes, name, maxw=None):
    im=Image.open(io.BytesIO(png_bytes)).convert('RGB')
    if maxw and im.width>maxw: im=im.resize((maxw,round(im.height*maxw/im.width)),Image.LANCZOS)
    q=86
    while True:
        b=io.BytesIO(); im.save(b,'JPEG',quality=q,optimize=True,progressive=True)
        if b.tell()<395_000 or q<40: break
        q-=6
    (Q/name).write_bytes(b.getvalue()); print('saved',name,im.size,b.tell()//1024,'KB q',q)
def prep(ctx):
    ctx.add_init_script("try{localStorage.setItem('coc_email','qa@example.com')}catch(e){}")
    ctx.route('**/*ntfy*/**', lambda r: r.abort()); ctx.route('**/*docs.google.com/forms*/**', lambda r: r.abort()); ctx.route('https://**', lambda r: r.abort() if 'ntfy' in r.request.url or 'docs.google.com/forms' in r.request.url else r.continue_())
def clean(pg,on=True):
    pg.evaluate("""(on)=>{document.querySelectorAll('.rv').forEach(e=>e.classList.add('in'));document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager');
      let s=document.getElementById('qa-hide');if(on&&!s){s=document.createElement('style');s.id='qa-hide';s.textContent='.nav,#progress{visibility:hidden!important}';document.head.appendChild(s);}if(!on&&s)s.remove();}""",on)
    pg.wait_for_timeout(900)
def audit(pg,label):
    pg.evaluate("""async()=>{for(let y=0;y<document.body.scrollHeight;y+=500){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,60));}window.scrollTo(0,0);}""")
    pg.wait_for_timeout(1500)
    res=pg.evaluate("""()=>{const imgs=[...document.images];const broken=imgs.filter(i=>i.complete&&i.naturalWidth===0).map(i=>i.getAttribute('src'));
      const fx=document.getElementById('fx');let lit=0;try{const c=fx.getContext('2d');const d=c.getImageData(0,0,fx.width,fx.height).data;for(let i=3;i<d.length;i+=4*7)if(d[i]>10)lit++;}catch(e){lit=-1}
      return {sw:document.documentElement.scrollWidth,iw:window.innerWidth,bodySW:document.body.scrollWidth,broken,imgs:imgs.length,anims:document.getAnimations().filter(a=>a.playState==='running').length,fxLit:lit,
      brandLeft:document.querySelector('.nav .brand img').getBoundingClientRect().left,brandW:document.querySelector('.nav .brand img').getBoundingClientRect().width,
      hudWorld:document.getElementById('hud-name').textContent,hudStep:document.getElementById('hud-step').textContent.slice(0,40)}}""")
    print(label, json.dumps(res))
with sync_playwright() as p:
    if ENGINE=='webkit':
        b=p.webkit.launch()
    else:
        b=p.chromium.launch(executable_path=shutil.which('google-chrome'),args=['--no-sandbox'])
    errs=[]
    # mobile
    mctx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=(ENGINE!='firefox'),has_touch=True,user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1')
    prep(mctx); pg=mctx.new_page(); pg.on('console',lambda m: errs.append('mobile '+m.text) if m.type=='error' else None); pg.on('requestfailed',lambda rq: errs.append('reqfail '+rq.url[:80])); pg.on('pageerror',lambda e: errs.append('mobile pageerror '+str(e)))
    pg.goto(URL,wait_until='load'); pg.wait_for_timeout(2500)
    save(pg.screenshot(),'v3_mobile_hero_nav.jpg',390*2)
    audit(pg,'MOBILE')
    hud_a=pg.evaluate("document.getElementById('hud-name').textContent+' | '+document.querySelector('.hud-phases button.on b').textContent")
    pg.wait_for_timeout(2400)
    hud_b=pg.evaluate("document.getElementById('hud-name').textContent+' | '+document.querySelector('.hud-phases button.on b').textContent")
    print('HUD auto-cycle', hud_a, '->', hud_b)
    clean(pg); el=pg.locator('#card-grid'); el.scroll_into_view_if_needed(); pg.wait_for_timeout(1800)
    save(el.screenshot(),'v3_mobile_cards.jpg',390*2)
    el=pg.locator('.skus'); el.scroll_into_view_if_needed(); pg.wait_for_timeout(1800)
    save(el.screenshot(),'v3_mobile_products.jpg',390*2)
    el=pg.locator('#hud'); el.scroll_into_view_if_needed(); pg.wait_for_timeout(800)
    pg.locator('#hud-worlds button').nth(3).tap(); pg.locator('#hud-phases button').nth(2).tap(); pg.locator('#hud-thr button').nth(1).tap(); pg.wait_for_timeout(700)
    save(el.screenshot(),'v3_mobile_hud.jpg',390*2)
    print('HUD tapped', pg.evaluate("document.getElementById('hud-name').textContent+' | '+document.querySelector('.hud-phases button.on b').textContent+' | HP '+document.getElementById('hud-hp').textContent+' | unlocked '+document.querySelectorAll('.hud-unlocks li.on').length"))
    el=pg.locator('#opportunity .stats'); el.scroll_into_view_if_needed(); pg.wait_for_timeout(1500)
    print('stats', pg.evaluate("[...document.querySelectorAll('.stat b')].map(b=>b.textContent).join(',')"))
    mctx.close()
    # desktop
    dctx=b.new_context(viewport={'width':1440,'height':900}); prep(dctx); pg=dctx.new_page()
    pg.on('console',lambda m: errs.append('desktop '+m.text) if m.type=='error' else None); pg.on('pageerror',lambda e: errs.append('desktop pageerror '+str(e)))
    pg.goto(URL,wait_until='load'); pg.wait_for_timeout(2500)
    audit(pg,'DESKTOP')
    shots=[]
    for sel in [None,'#cards','#products']:
        if sel: pg.evaluate(f"document.querySelector('{sel}').scrollIntoView()"); pg.wait_for_timeout(1800)
        shots.append(Image.open(io.BytesIO(pg.screenshot())).convert('RGB').resize((720,450),Image.LANCZOS))
    comp=Image.new('RGB',(720,1350)); [comp.paste(s,(0,i*450)) for i,s in enumerate(shots)]
    bb=io.BytesIO(); comp.save(bb,'PNG'); save(bb.getvalue(),'v3_desktop_overview.jpg')
    pg.evaluate("document.querySelector('#engine .hud').scrollIntoView({block:'center'})"); pg.wait_for_timeout(800)
    save(pg.screenshot(),'v3_desktop_hud.jpg',1440)
    b.close()
print('ERRORS', errs)
