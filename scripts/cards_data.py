
# 7 sample cards on the Clash System (CR 8.0 card anatomy), synced to the NacelleVerse game design doc.
# One card per rarity tier: Standard, Rainbow Holo Foil, Borderless Full Art, Comic Ink, Neon Chrome, Cosmic Variant, 24K Gold 001/100.
# Art is 100% official Nacelle / Oni Press art. Card types: Contender, Clash, Action, Accessory (Trap is an Accessory subtype), Clashground.
PROP = {  # affiliation colors (dark, mid, light)
 'ROBOFORCE':('#0b2a55','#2f7de1','#9fd0ff'), 'BIKER MICE':('#4a0f0f','#d9452b','#ffb07a'), 'SECTAURS':('#0f3a22','#2fa65a','#a8f0b0'),
 'POWER LORDS':('#2a1250','#8a4fe0','#dcc2ff'), 'BARNYARD COMMANDOS':('#3a2a08','#d99a1e','#ffe08a'), 'NACELLEVERSE':('#0b3a3a','#1fb8b0','#9ff5ee')}
GEM = {'Red':('#ff6a5a','#c21f1f','#4a0606'), 'White':('#ffffff','#cfd6e6','#6b7486'), 'Green':('#8ff0a4','#22a050','#063a18'), 'Blue':('#9fd0ff','#2f7de1','#0b2a55')}
CARDS = [
 dict(slug='woolly-pullover', name='Sergeant Woolly Pullover', tier='standard', tierName='Tier 01 · Standard', group='Standard',
      pill='BARNYARD COMMANDOS', ctype='Clash', sub='Clash · R.A.M.S. · Red', rarity='Uncommon', num='GNV-088/180',
      cost='3', gems=['Red'], attack='4', defense='3',
      abilities=[(None,'Close Combat.'),(None,'Trigger - Attack: You may engage 1 Red resource. If you do, deal 2 damage to target Engaged Clash card.')],
      art='woolly.png', fig=True, bg=('#ff9a3c','#c2331b','#3a0d08'), pos='50% 50%', trigTitle='R.A.M.S. Bazooka', loreNote='The R.A.M.S. sheep commando brings Barnyard Commandos firepower to aggressive Red decks.', world='Barnyard Commandos'),
 dict(slug='maxx-89', name='Maxx 89', tier='foil', tierName='Tier 02 · Rainbow Holo Foil', group='Rainbow Holo Foil',
      pill='ROBOFORCE', ctype='Contender', sub='Contender · RoboForce Commander · White / Red', rarity='Super Rare', num='GNV-001/180',
      health='25', attack='3', defense='3',
      abilities=[('25','Once per turn, when a RoboForce Clash card you control attacks, it gets +1 ATTACK until end of turn.'),('15','Engage 2 resources: Ready target RoboForce Clash card. Then put the top card of your deck into Oblivion.')],
      art='maxx89.jpg', pos='50% 30%', trigTitle='RoboForce Rally', loreNote='The RoboForce commander anchors White and Red tempo decks, straight from the Oni Press RoboForce comics and the Tubi animated series.', world='RoboForce'),
 dict(slug='prince-dargon', name='Prince Dargon', tier='fullart', tierName='Tier 03 · Borderless Full Art', group='Borderless Full Art',
      pill='SECTAURS', ctype='Contender', sub='Contender · Heir of Prosperon · Green / White', rarity='Super Rare', num='GNV-004/180',
      health='25', attack='3', defense='4',
      abilities=[('25','Whenever you Attach a Weapon or Relic to Prince Dargon or a Sectaurs Clash card you control, that card gets +2 ATTACK until end of turn.'),('15','Sectaurs Clash cards you control with an Accessory attached gain Flight.')],
      art='dargon.jpg', pos='50% 22%', trigTitle='Tele-Bond', loreNote='Son of King Markor, Dargon rides his telepathically bonded insectoid steed in defense of the Shining Realm of Symbion.', world='Sectaurs'),
 dict(slug='great-garloo', name='The Great Garloo', tier='ink', tierName='Tier 04 · Comic Ink Variant Chase', group='Chase',
      pill='NACELLEVERSE', ctype='Contender', sub='Contender · Last Son of Larlon · Green / White', rarity='Chase', num='GNV-006/180',
      health='30', attack='4', defense='5',
      abilities=[('30','You may include cards from any NacelleVerse affiliation in your deck.'),('20','While you have Clash cards from 2 or more affiliations in play, your Clash cards gain Interception.')],
      art='garloo.jpg', pos='50% 30%', trigTitle='Cosmic Bridge', loreNote='The giant from the lost planet Larlon becomes the ultimate crossover Contender, in a hand-inked comic treatment.', world='The Great Garloo'),
 dict(slug='vinnie', name='Vinnie', tier='chrome', tierName='Tier 05 · Neon Chrome Foil Chase', group='Chase',
      pill='BIKER MICE', ctype='Clash', sub='Clash · Daredevil of Mars · Red', rarity='Chase', num='GNV-032/180',
      cost='3', gems=['Red','Red'], attack='4', defense='3',
      abilities=[(None,'Superspeed.'),(None,'Trigger - Attack: While an Accessory is attached to Vinnie, he gains Breakthrough until end of turn.')],
      art='bikermice-trio.jpg', pos='62% 40%', trigTitle='Superspeed Ride', loreNote='The Martian daredevil rides with Throttle and Modo in a mirror-chrome and neon chase treatment.', world='Biker Mice from Mars'),
 dict(slug='lord-power', name='Adam Power // Lord Power', tier='cosmic', tierName='Tier 06 · Cosmic Variant Chase', group='Chase',
      pill='POWER LORDS', ctype='Contender', sub='Contender · Double-Sided · Blue / White', rarity='Chase', num='GNV-003/180',
      health='25', attack='2 // 4', defense='4',
      abilities=[('25','Engage 3 resources: If The Power Jewel is in play, flip to Lord Power and Ready him.'),('15','Lord Power gains Undisputed. Counter - Trap: Engage 1 resource to negate target Trap, then draw 1 card.')],
      art='powerlords.jpg', pos='50% 30%', trigTitle='Power Shift', loreNote='A cosmic starfield variant of the Double-Sided Contender, capturing the classic two-sided Power Lords figure transformation.', world='Power Lords'),
 dict(slug='throttle-gold', name='Throttle', tier='gold', tierName='Tier 07 · 24K Gold Serialized 001/100', group='Chase',
      pill='BIKER MICE', ctype='Contender', sub='Contender · Martian Freedom Fighter · Red / White', rarity='Serialized', num='GNV-002/180',
      health='25', attack='4', defense='3',
      abilities=[('25','The first Accessory you Attach each turn costs 1 less.'),('15','Trigger - Attack: If Throttle has an Accessory attached, draw 1 card.')],
      art='throttle-bisley.jpg', pos='50% 30%', trigTitle='Ride Ready', loreNote='The Biker Mice from Mars leader headlines the flagship chase: a full-bleed gleaming 24K gold foil, individually numbered 001/100.', world='Biker Mice from Mars'),
]
for c in CARDS:
    c['text'] = ' '.join((f'Health {t}: ' if t else '') + x for t, x in c['abilities'])
    c['type'] = c['sub']
