
import sys, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, str(Path(__file__).parent))
from cards_data import CARDS
R=Path('/workspace/nacelleverse-tcg-proposal-79a0547bdb'); A=R/'assets'; W=A/'worlds'; W.mkdir(exist_ok=True); BG=A/'bg'
def cover(src,size,pos=(.5,.5)):
    im=Image.open(src).convert('RGB'); tw,th=size; s=max(tw/im.width,th/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    x=int((im.width-tw)*pos[0]); y=int((im.height-th)*pos[1]); return im.crop((x,y,x+tw,y+th))
for n,src,pos in [('roboforce','maxx89.jpg',(.5,.3)),('bikermice','bikermice-trio.jpg',(.5,.35)),('sectaurs','dargon.jpg',(.5,.2)),('powerlords','powerlords.jpg',(.5,.3)),('moomesa','moomesa.jpg',(.55,.5)),('garloo','garloo.jpg',(.5,.3))]:
    cover(A/'art'/src,(720,900),pos).save(W/(n+'.webp'),quality=84,method=6)
# Barnyard Commandos tile: the two official figure renders on a comic burst backdrop
im=Image.new('RGB',(720,900)); d=ImageDraw.Draw(im)
for r in range(700,0,-4):
    t=r/700; c=(int(255*(1-t)+90*t),int(150*(1-t)+24*t),int(50*(1-t)+14*t)); d.ellipse((360-r,420-r,360+r,420+r),fill=c)
im=im.convert('RGBA')
for fn,x,h in [('hyondahog.png',-40,640),('woolly.png',300,660)]:
    f=Image.open(A/'art'/fn).convert('RGBA'); s=h/f.height; f=f.resize((round(f.width*s),h),Image.LANCZOS); im.alpha_composite(f,(x,900-h-20))
im.convert('RGB').save(W/'barnyard.webp',quality=84,method=6)
cover(A/'art'/'nv0-wrap.jpg',(1600,1100),(.5,.35)).save(BG/'hero.webp',quality=80,method=6)
cover(A/'art'/'roboforce-team.jpg',(1600,1000),(.5,.4)).filter(ImageFilter.GaussianBlur(1)).save(BG/'city.webp',quality=70,method=6)
cover(A/'art'/'powerlords.jpg',(1600,1000),(.5,.15)).filter(ImageFilter.GaussianBlur(1)).save(BG/'space.webp',quality=70,method=6)
cover(A/'art'/'dargon.jpg',(1600,1000),(.5,.1)).filter(ImageFilter.GaussianBlur(1)).save(BG/'symbion.webp',quality=70,method=6)
cover(A/'art'/'bikermice-trio.jpg',(1600,1000),(.5,.3)).filter(ImageFilter.GaussianBlur(1)).save(BG/'highway.webp',quality=70,method=6)
im=Image.open(A/'official/nacelleverse-wordmark.png'); im.thumbnail((1400,400),Image.LANCZOS); im.save(A/'official/nacelleverse-wordmark-web.png',optimize=True)
im=Image.open(A/'res/res-logo.png'); im.thumbnail((600,600),Image.LANCZOS); im.save(A/'res/res-logo-web.png',optimize=True)
# favicon from the RES logo
im=Image.open(A/'res/res-logo.png').convert('RGBA'); im.thumbnail((128,128)); im.save(A/'res/favicon.png')
cards=[dict(slug=c['slug'],name=c['name'],tier=c['tierName'],group=c['group'],rarity=c['rarity'],role=c['type'],cost=' '.join(c['cost']),left=' '.join(c['left']),right=' '.join(c['right']),trigTitle=c['trigTitle'],text=c['text'],lore=c['loreNote'],world=c['world']) for c in CARDS]
ladder=[dict(tier=c['tierName'].split(' · ')[0],name=c['tierName'].split(' · ')[1],note=n) for c,n in zip(CARDS,[
 'Clean frame with crisp iconography and full readability for everyday play.',
 'Unmistakable prismatic rainbow foil across the whole card face.',
 'Edge-to-edge official comic art breaking free of the art window.',
 'Hand-inked black and white comic treatment with a bold spot color.',
 'Mirror chrome frame with neon edge glow and scanline sheen.',
 'Starfield and nebula foil with an iridescent cosmic border.',
 'Full-bleed gleaming 24K gold foil, individually numbered 001/100.'])]
phases=[
 dict(step=1,phase='Expansion Phase',title='Any card is fuel',summary='Ready your board, draw 1 card, and place any card from your hand face-up into your Resource Zone for its Color. Maxx 89 and Throttle start in the Contender Zone from Turn 1.',zone='res',pips=2),
 dict(step=2,phase='Primary Phase',title='Shift the entire battlefield',summary='Play Volcan Rock over Chicago Highway to claim the single Clashground Zone, rewriting global combat rules and triggering Crossover bonuses across your mixed-world squad.',zone='ground',pips=3),
 dict(step=3,phase='Primary Phase',title='Toy-line action features',summary='Flip Double-Sided Adam Power into Lord Power, Tele-Bond Dragonflyer onto Prince Dargon, or set a Plutarkian Ambush face-down in your Accessory Zone.',zone='acc',pips=4),
 dict(step=4,phase='6-Step Clash Phase',title='Attack, Obstruct, Clash Buff',summary='Engage Wrecker to clash with the Volcan line. Sentinel intercepts with Obstruct, both players drop Clash Buffs like Any Mission, Any Time, Any Place!, and you drive the opposing Contender to 0 Health.',zone='clash',pips=5)]
(R/'data.js').write_text('window.NV_DATA='+json.dumps(dict(cards=cards,ladder=ladder,phases=phases),ensure_ascii=False)+';\n')
print('ok', len(cards))
