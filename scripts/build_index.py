
from pathlib import Path
from PIL import Image
R=Path('/workspace/nacelleverse-tcg-proposal-79a0547bdb')
for f in (R/'assets/packaging').glob('*.png'):
    Image.open(f).convert('RGB').save(f.with_suffix('.webp'),quality=84,method=6)
LOGOS=[('l_nintendo.svg','Nintendo',''),('l_sony.png','Sony',''),('l_wb.png','Warner Bros.','emblem'),('l_paramount.png','Paramount','emblem'),('l_capcom.png','Capcom',''),('l_konami.svg','Konami',''),
 ('logo_bandai.png','Bandai','emblem'),('l_toei.png','Toei Animation','emblem'),('l_crunchyroll.png','Crunchyroll',''),('l_studiocanal.png','StudioCanal',''),('logo_play_dark.png','Play! Pokemon','emblem'),('logo_lorcana.png','Disney Lorcana',''),
 ('g_onepiece.png','One Piece Card Game',''),('g_digimon.png','Digimon Card Game',''),('g_dbs.png','Dragon Ball Super Card Game',''),('logo_mha.png','My Hero Academia CCG','emblem'),('l_streetfighter.png','Street Fighter','emblem'),('l_alphaclash.png','Alpha Clash','emblem'),
 ('l_res.png','Rising Empire Studios','emblem'),('l_bossstage.png','Boss Stage',''),('l_uvsgames.png','UVS Games',''),('logo_jasco.png','Jasco Games',''),('l_cartamagica.png','Carta Magica','emblem'),('l_learn2spiel.png','Learn2Spiel','emblem')]
logos='\n'.join(f'        <div class="logo-tile{(" "+c) if c else ""}"><img src="assets/partners/{f}" alt="{a}" loading="lazy"></div>' for f,a,c in LOGOS)
sts=(Path('/workspace/slay-the-spire-tcg-pitch-deck/index.html')).read_text()
g0=sts.index('<div id="coc-gate"'); g1=sts.index('</script>',sts.index('<script id="coc-track-js">'))+len('</script>')
gate=sts[g0:g1]
rep=[('assets/official/logo-slay-the-spire.png','assets/official/nacelleverse-wordmark-web.png'),('alt="Slay the Spire"','alt="NacelleVerse"'),
 ('so Royal Authority Games can follow up','so Rising Empire Studios can follow up'),('Royal Authority Games &middot; Confidential','Rising Empire Studios &middot; Confidential'),
 ("var TOPIC='rag-sts-tcg-pitch-v1'","var TOPIC='res-nacelleverse-tcg-pitch-v2'"),
 ("var LABELS={top:'Hero / cover',opportunity:'The opportunity',engine:'The proposal',cards:'Cards',gameplay:'Gameplay',products:'Products',synergy:'Physical + digital',gtm:'Go-to-market',roadmap:'Roadmap',team:'Track record',contact:'Contact'};",
  "var LABELS={top:'Hero / cover',opportunity:'The opportunity',worlds:'The worlds',engine:'Clash System',cards:'Cards',gameplay:'Gameplay',products:'Products',synergy:'Cross-category synergy',gtm:'Go-to-market',roadmap:'Roadmap',team:'Leadership',contact:'Contact'};")]
for a,b in rep:
    assert a in gate, a
    gate=gate.replace(a,b)
t=(R/'_src/index.tpl.html').read_text()
t=t.replace('recruiting top-20 national classes','helping recruit top-20 national recruiting classes')
EMAIL='ridge@risingempirestudios.com'
html=t.replace('{{LOGOS}}',logos).replace('{{GATE}}',gate).replace('{{EMAIL}}',EMAIL)
(R/'index.html').write_text(html); print('index',len(html), 'gate ok', 'ntfy.adminforge.de' in html, html.count('logo-tile'))
