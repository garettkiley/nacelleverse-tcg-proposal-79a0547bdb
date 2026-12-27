
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from cards_data import CARDS
R=Path('/workspace/nacelleverse-tcg-proposal-79a0547bdb')
def costs(c):
    if c['ctype']=='Contender': return ('Starting Health', c['health']+' Health')
    return ('Cost', c['cost']+' · '+' / '.join(dict.fromkeys(c['gems'])))
cards=[]
for c in CARDS:
    cl, cv = costs(c)
    cards.append(dict(slug=c['slug'],name=c['name'],tier=c['tierName'],group=c['group'],rarity=c['rarity'],ctype=c['ctype'],role=c['sub'],costLabel=cl,cost=cv,
        left=c['attack']+' ATTACK',right=c['defense']+' DEFENSE',trigTitle=c['trigTitle'],text=c['text'],lore=c['loreNote'],world=c['world']))
notes=['Clean retro-comic frame with crisp iconography and full readability for everyday play.',
 'Unmistakable prismatic rainbow holo foil across the whole card face.',
 'Edge-to-edge official comic art breaking free of the art window.',
 'Hand-inked black and white comic treatment with a bold spot color.',
 'Mirrored liquid-chrome bezel with electric cyan and hot-magenta neon edge tubes.',
 'Deep-space nebula foil, golden constellations, and an ultraviolet filigree border.',
 'Full-bleed gleaming 24K gold foil, individually numbered 001/100.']
ladder=[dict(tier=c['tierName'].split(' · ')[0],name=c['tierName'].split(' · ')[1],note=n) for c,n in zip(CARDS,notes)]
phases=[
 dict(step=1,phase='Start of Turn + Expansion',title='Ready, Draw, Resource',summary='Start of Turn effects resolve. Then Ready your Engaged cards, draw 1 card, and place any card from your hand face-up into your Resource Zone for its color. Maxx 89 starts in the Contender Zone from turn 1.',zone='res',pips=1),
 dict(step=2,phase='Primary Phase',title='Shift the entire battlefield',summary='Play Volcan Rock over Chicago Highway to claim the single Clashground Zone, rewriting global combat rules and lighting up Affiliation Synergy across your mixed-world squad.',zone='ground',pips=2),
 dict(step=3,phase='Primary Phase',title='Toy-line action features',summary='Flip Double-Sided Adam Power into Lord Power, Attach the Dragonflyer to Prince Dargon, or set a Plutarkian Ambush Trap Accessory face-down in your Accessory Zone.',zone='acc',pips=3),
 dict(step=4,phase='Clash Phase',title='Attack, Counter, Obstruct, Clash Buff, Damage',summary='Engage Wrecker to attack. Sentinel obstructs with Interception, both players play Clash Buff Actions like Any Mission, Any Time, Any Place!, and Damage drives the opposing Contender toward 0 Health.',zone='clash',pips=4),
 dict(step=5,phase='End of Turn',title='Thresholds check, play passes',summary='End of Turn effects resolve. Contender Health thresholds decide which Contender abilities are active, and play passes to your opponent.',zone='contender',pips=5)]
(R/'data.js').write_text('window.NV_DATA='+json.dumps(dict(cards=cards,ladder=ladder,phases=phases),ensure_ascii=False)+';\n')
print('ok', len(cards))
