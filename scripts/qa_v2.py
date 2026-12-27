
import shutil, json, re
from urllib.parse import parse_qs
from pathlib import Path
from playwright.sync_api import sync_playwright
R=Path('/workspace/nacelleverse-tcg-proposal-79a0547bdb'); TMP=R/'_src/qa'; TMP.mkdir(parents=True,exist_ok=True)
URL=(R/'index.html').as_uri()
BANNED=[r'godpack',r'altered',r'ada hayden',r'2011 ada',r'20-minute',r'20 minute',r'zero ai',r'no ai\b',r'\bai[- ]generated',r'\u2014',r'royalt',r'\bmg\b',r'minimum guarantee',r'wholesale',r'msrp',r'sell-off',r'sell off',r'\bsla\b',r'\$4\.99',r'pledge',r'resale',r'secondary market',r'aftermarket',r'investment',r'appreciat',r'high-value',r'when finalized',r'set 1\b',r'\b2027\b',r'rarity ladder',r'demon',r'satan',r'occult',r'\bhell\b',r'cult of dred',r'star trek',r'dredd',r'kickstarter campaigns',r'successful kickstarter',r'6 successful',r'private proposal',r'40%',r'45%',r'multi-year',r'royal authority']
def audit(text):
    hits=[]
    for b in BANNED:
        for m in re.finditer(b,text,re.I): hits.append((b,text[max(0,m.start()-40):m.end()+40].replace('\n',' ')))
    return hits
res={}
src=(R/'index.html').read_text()+(R/'data.js').read_text()
res['source_banned']=audit(re.sub(r'<script id="coc-track-js">.*?<\/script>','',src,flags=re.S))
with sync_playwright() as p:
    br=p.chromium.launch(executable_path=shutil.which('google-chrome'),args=['--no-sandbox','--allow-file-access-from-files'])
    for name,vp,mob in [('desktop',{'width':1440,'height':900},False),('mobile',{'width':393,'height':852},True)]:
        ctx=br.new_context(viewport=vp,device_scale_factor=1,is_mobile=mob,has_touch=mob)
        posts=[]
        def h(route):
            posts.append(route.request.post_data or ''); route.fulfill(status=200,body='')
        ctx.route(re.compile(r'.*(ntfy\.adminforge\.de|docs\.google\.com/forms).*'),h)
        pg=ctx.new_page(); errs=[]
        pg.on('pageerror',lambda e: errs.append('pageerror: '+str(e)))
        pg.on('console',lambda m: errs.append('console.'+m.type+': '+m.text) if m.type=='error' else None)
        pg.on('requestfailed',lambda r: errs.append('requestfailed: '+r.url) if 'ntfy.adminforge' not in r.url and 'docs.google.com/forms' not in r.url else None)
        pg.goto(URL,wait_until='load'); pg.wait_for_timeout(1200)
        g=dict(visible=pg.evaluate("!document.getElementById('coc-gate').hidden"),locked=pg.evaluate("document.documentElement.classList.contains('coc-locked')"))
        g['logo_offset']=pg.evaluate("(()=>{const r=document.querySelector('#coc-gate .coc-logo').getBoundingClientRect();return Math.round((r.left+r.right)/2-window.innerWidth/2)})()")
        g['gate_text']=pg.evaluate("document.getElementById('coc-gate').innerText")
        pg.screenshot(path=str(TMP/f'{name}-gate.png'))
        pg.click('#coc-gate .coc-btn'); pg.wait_for_timeout(150); g['err_empty']=pg.evaluate("document.querySelector('#coc-gate .coc-err').textContent")
        pg.fill('#coc-gate input[type=email]','qa-check@example.com'); pg.click('#coc-gate .coc-btn'); pg.wait_for_timeout(150); g['err_noconsent']=pg.evaluate("document.querySelector('#coc-gate .coc-err').textContent")
        pg.check('#coc-gate input[name=consent]'); pg.click('#coc-gate .coc-btn'); pg.wait_for_timeout(1500)
        g['unlocked']=pg.evaluate("document.getElementById('coc-gate').hidden && !document.documentElement.classList.contains('coc-locked')")
        g['stored']=pg.evaluate("localStorage.getItem('coc_email')")
        g['tracking_posts']=len(posts); g['payload_encrypted']=all((parse_qs(x).get('entry.931489162') or [x])[0].startswith('v1.') for x in posts) if posts else None
        hgt=pg.evaluate('document.documentElement.scrollHeight'); y=0
        while y<hgt:
            pg.evaluate(f'window.scrollTo(0,{y})'); pg.wait_for_timeout(110); y+=vp['height']//2; hgt=pg.evaluate('document.documentElement.scrollHeight')
        pg.evaluate("document.querySelectorAll('.rv').forEach(e=>e.classList.add('in'))")
        pg.evaluate('window.scrollTo(0,0)'); pg.wait_for_timeout(1400)
        broken=pg.evaluate("Array.from(document.images).filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.getAttribute('src'))")
        nimg=pg.evaluate('document.images.length')
        ov=pg.evaluate('Math.max(document.documentElement.scrollWidth,document.body.scrollWidth)-window.innerWidth')
        wide=pg.evaluate("Array.from(document.querySelectorAll('body *')).filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&(r.right>window.innerWidth+1||r.left<-1)&&getComputedStyle(e).position!=='fixed'&&!e.closest('.hero-bg,.hero-burst,.s,.contact-bg,.fan,#coc-gate,.hero')}).slice(0,8).map(e=>e.tagName+'.'+e.className)")
        txt=pg.evaluate('document.body.innerText')
        q=[l for l in txt.split('\n') if '?' in l]
        cen=pg.evaluate("""Array.from(document.querySelectorAll('.lockup .vlogo,.res-center img,footer img')).map(e=>{const r=e.getBoundingClientRect();return [e.className||e.tagName, Math.round((r.left+r.right)/2 - window.innerWidth/2)]})""")
        pg.screenshot(path=str(TMP/f'{name}-full.png'),full_page=True)
        res[name]=dict(gate=g,errors=errs,broken=broken,images=nimg,overflow_px=ov,wide=wide,banned=audit(txt),question_lines=q,logo_centering=cen,page_height=pg.evaluate('document.documentElement.scrollHeight'))
        ctx.close()
    br.close()
(TMP/'qa.json').write_text(json.dumps(res,indent=1))
for k in ('desktop','mobile'):
    d=res[k]; g=d['gate']
    print(k,'gate',g['visible'],g['locked'],'logo_off',g['logo_offset'],'errs',repr(g['err_empty']),repr(g['err_noconsent']),'unlocked',g['unlocked'],'posts',g['tracking_posts'],'enc',g['payload_encrypted'])
    print('  gate_text:',g['gate_text'].replace('\n',' | ')[:300])
    print('  js_errors',len(d['errors']),d['errors'][:3],'broken',len(d['broken']),d['broken'][:3],'images',d['images'],'overflow',d['overflow_px'],'wide',d['wide'])
    print('  banned',d['banned'][:5],'qmarks',d['question_lines'][:3],'centering',d['logo_centering'],'h',d['page_height'])
print('source_banned',res['source_banned'][:6])
