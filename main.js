(function(){
'use strict';
var D=window.NV_DATA||{cards:[],ladder:[],phases:[]};
var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;var calm=reduce?0.45:1;
var tog=document.getElementById('nav-toggle'),mnav=document.getElementById('mobile-nav');
if(tog)tog.addEventListener('click',function(){var o=mnav.classList.toggle('open');tog.setAttribute('aria-expanded',o?'true':'false');});
if(mnav)mnav.addEventListener('click',function(e){if(e.target.tagName==='A'){mnav.classList.remove('open');tog.setAttribute('aria-expanded','false');}});
var prog=document.getElementById('progress');
function onScroll(){var h=document.documentElement;var p=h.scrollTop/Math.max(1,h.scrollHeight-h.clientHeight);if(prog)prog.style.width=(p*100).toFixed(2)+'%';}
window.addEventListener('scroll',onScroll,{passive:true});onScroll();
function bindReveal(){var els=document.querySelectorAll('.rv:not(.in)');
 if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('in');});return;}
 var io=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target);}});},{rootMargin:'0px 0px -8% 0px',threshold:0.08});
 els.forEach(function(e){io.observe(e);});}
/* starfield */
var cv=document.getElementById('stars');
if(cv){var cx=cv.getContext('2d'),W=0,H=0,P=[],dpr=Math.min(2,window.devicePixelRatio||1);
 function size(){W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;cx.setTransform(dpr,0,0,dpr,0,0);}
 size();window.addEventListener('resize',size);
 var N=window.innerWidth<700?50:110,cols=['255,212,90','58,216,255','255,61,216','255,255,255'];
 for(var i=0;i<N;i++)P.push({x:Math.random(),y:Math.random(),z:Math.random()*0.8+0.2,c:cols[i%4],ph:Math.random()*6.28});
 (function tick(){cx.clearRect(0,0,W,H);
  for(var i=0;i<P.length;i++){var p=P[i];p.y-=0.0006*p.z;p.ph+=0.03;if(p.y<-0.02){p.y=1.02;p.x=Math.random();}
   var a=0.35+0.45*Math.abs(Math.sin(p.ph)),r=p.z*2.2;cx.fillStyle='rgba('+p.c+','+a+')';cx.beginPath();cx.arc(p.x*W,p.y*H,r,0,6.283);cx.fill();}
  requestAnimationFrame(tick);})();}
/* cards */
var grid=document.getElementById('card-grid');
var ids={cl:'ci-cost-l',img:'ci-img',tier:'ci-tier',rarity:'ci-rarity',name:'ci-name',role:'ci-role',cost:'ci-cost',left:'ci-left',right:'ci-right',tt:'ci-trig-t',tp:'ci-trig-p',lore:'ci-lore'},I={};
Object.keys(ids).forEach(function(k){I[k]=document.getElementById(ids[k]);});
function show(c,el){if(!c)return;I.img.src='assets/cards/'+c.slug+'.jpg?v=3';I.cl.textContent=c.costLabel;I.img.alt=c.name+' card';I.tier.textContent=c.tier.split(' · ')[1];I.rarity.textContent=c.rarity;I.name.textContent=c.name;I.role.textContent=c.role;I.cost.textContent=c.cost;I.left.textContent=c.left;I.right.textContent=c.right;I.tt.textContent=c.trigTitle;I.tp.textContent=c.text;I.lore.textContent=c.lore;
 grid.querySelectorAll('.tcard').forEach(function(t){t.classList.toggle('active',t===el);});}
var TC={'Standard':'#b9c3e6','Rainbow Holo Foil':'#3ad8ff','Borderless Full Art':'#2fa65a'},CC={'ink':'#ffffff','chrome':'#ff3dd8','cosmic':'#9f7bff','gold':'#ffd45a'};
if(grid){D.cards.forEach(function(c,i){var t=document.createElement('div');var kind=c.slug==='great-garloo'?'ink':c.slug==='vinnie'?'chrome':c.slug==='lord-power'?'cosmic':c.slug==='throttle-gold'?'gold':'';
 t.className='tcard rv'+(c.group==='Chase'?' chase':'');t.style.setProperty('--tc',TC[c.group]||CC[kind]||'#ffd45a');t.style.setProperty('--d',i%4);t.tabIndex=0;t.setAttribute('role','button');t.setAttribute('aria-label','Inspect '+c.name);
 t.innerHTML='<img src="assets/cards/web/'+c.slug+'.webp?v=3" alt="'+c.name+' sample card" loading="lazy" width="600" height="800"><span class="shine'+(kind?' s-'+kind:(c.group==='Rainbow Holo Foil'?' s-foil':(c.group==='Borderless Full Art'?' s-full':' s-std')))+'" style="--sd:'+(i*0.55).toFixed(2)+'s"></span><span class="glare"></span><span class="tag">'+c.tier.split(' · ')[1].replace(' Variant Chase','').replace(' Foil Chase','').replace('24K Gold Serialized 001/100','24K Gold 001/100')+'</span>';
 t.addEventListener('click',function(){show(c,t);if(window.innerWidth<900)document.getElementById('card-inspector').scrollIntoView({behavior:reduce?'auto':'smooth',block:'start'});});
 t.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();show(c,t);}});
 t.addEventListener('pointermove',function(e){var r=t.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;t.classList.add('tilting');t.style.transform='rotateY('+((x-0.5)*18).toFixed(2)+'deg) rotateX('+((0.5-y)*18).toFixed(2)+'deg) translateZ(10px)';t.style.setProperty('--gx',(x*100)+'%');t.style.setProperty('--gy',(y*100)+'%');});
 t.addEventListener('pointerleave',function(){t.classList.remove('tilting');t.style.transform='';});
 grid.appendChild(t);});
 var g=D.cards.filter(function(c){return c.slug==='throttle-gold';})[0];show(g||D.cards[0],grid.querySelector('[aria-label="Inspect Throttle"]'));}
var lad=document.getElementById('ladder'),lc=['#b9c3e6','#3ad8ff','#2fa65a','#ffffff','#ff3dd8','#9f7bff','#ffd45a'];
if(lad)D.ladder.forEach(function(r,i){var d=document.createElement('div');d.className='rung rv';d.style.setProperty('--c',lc[i]);d.style.setProperty('--d',i);d.innerHTML='<small>'+r.tier.toUpperCase()+'</small><b>'+r.name+'</b><p>'+r.note+'</p>';lad.appendChild(d);});
/* gameplay */
var ph=D.phases||[],cur=0,auto=null,$=function(id){return document.getElementById(id);};var dots=$('b-dots');
if(dots)ph.forEach(function(p,i){var b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Step '+p.step);b.addEventListener('click',function(){stop();go(i);});dots.appendChild(b);});
function go(i){if(!ph.length)return;cur=(i+ph.length)%ph.length;var p=ph[cur];$('b-step').textContent='STEP '+p.step+' / 0'+ph.length;$('b-phase').textContent=p.phase.toUpperCase();$('b-title').textContent=p.title;$('b-cap').textContent=p.summary;
 var pips=$('pips');pips.innerHTML='';for(var k=1;k<=5;k++){var e=document.createElement('i');if(k<=p.pips)e.className='on';pips.appendChild(e);}
 document.querySelectorAll('.zone').forEach(function(z){var n=z.getAttribute('data-z');z.classList.toggle('on',n===p.zone||(p.zone==='clash'&&n==='contender'));});
 dots.querySelectorAll('button').forEach(function(b,j){b.classList.toggle('on',j===cur);});}
function stop(){if(auto){clearInterval(auto);auto=null;}}
if($('b-prev')){$('b-prev').addEventListener('click',function(){stop();go(cur-1);});$('b-next').addEventListener('click',function(){stop();go(cur+1);});}
go(0);
if(!reduce&&ph.length&&'IntersectionObserver' in window){var bo=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting&&!auto)auto=setInterval(function(){go(cur+1);},6000);else if(!x.isIntersecting)stop();});},{threshold:0.35});bo.observe($('board'));}

/* full-viewport cosmic fx layer: drifting stars + shooting streaks + neon sparks (always on) */
var fx=document.getElementById('fx');
if(fx&&fx.getContext){var fc=fx.getContext('2d'),fw=0,fh=0,fd=Math.min(2,window.devicePixelRatio||1),S=[],Z=[],K=[],last=0,nextStreak=600;
 function fsize(){fw=window.innerWidth;fh=window.innerHeight;fx.width=Math.round(fw*fd);fx.height=Math.round(fh*fd);fc.setTransform(fd,0,0,fd,0,0);}
 fsize();window.addEventListener('resize',fsize);
 var FC=['255,212,90','58,216,255','255,61,216','255,255,255','159,123,255'];
 var NS=fw<700?70:130;for(var i=0;i<NS;i++)S.push({x:Math.random()*fw,y:Math.random()*fh,z:Math.random()*0.9+0.25,c:FC[i%5],ph:Math.random()*6.28});
 function streak(){var fromLeft=Math.random()<0.5;Z.push({x:fromLeft?-40:fw*(0.3+Math.random()*0.7),y:Math.random()*fh*0.55,vx:(fromLeft?1:-1)*(6+Math.random()*4),vy:2.2+Math.random()*2,life:0,c:FC[Math.floor(Math.random()*3)]});}
 function spark(){K.push({x:Math.random()*fw,y:fh+10,vx:(Math.random()-0.5)*0.6,vy:-(0.6+Math.random()*1.1),life:0,max:160+Math.random()*120,c:FC[Math.floor(Math.random()*3)]});}
 function ftick(t){var dt=Math.min(50,t-(last||t));last=t;var k=dt/16.7*calm;fc.clearRect(0,0,fw,fh);
  for(var i=0;i<S.length;i++){var p=S[i];p.y+=0.35*p.z*k;p.x+=0.08*p.z*k;p.ph+=0.05*k;if(p.y>fh+4){p.y=-4;p.x=Math.random()*fw;}if(p.x>fw+4)p.x=-4;
   var a=0.35+0.55*Math.abs(Math.sin(p.ph)),r=p.z*1.7;fc.fillStyle='rgba('+p.c+','+a.toFixed(3)+')';fc.beginPath();fc.arc(p.x,p.y,r,0,6.283);fc.fill();
   if(p.z>1.0){fc.fillStyle='rgba('+p.c+','+(a*0.18).toFixed(3)+')';fc.beginPath();fc.arc(p.x,p.y,r*3.2,0,6.283);fc.fill();}}
  nextStreak-=dt*calm;if(nextStreak<=0){streak();nextStreak=1400+Math.random()*1600;}
  for(var j=Z.length-1;j>=0;j--){var s=Z[j];s.x+=s.vx*k;s.y+=s.vy*k;s.life+=k;var g=fc.createLinearGradient(s.x,s.y,s.x-s.vx*16,s.y-s.vy*16);g.addColorStop(0,'rgba(255,255,255,.95)');g.addColorStop(0.25,'rgba('+s.c+',.8)');g.addColorStop(1,'rgba('+s.c+',0)');
   fc.strokeStyle=g;fc.lineWidth=2.4;fc.lineCap='round';fc.beginPath();fc.moveTo(s.x,s.y);fc.lineTo(s.x-s.vx*16,s.y-s.vy*16);fc.stroke();
   fc.fillStyle='rgba(255,255,255,.95)';fc.beginPath();fc.arc(s.x,s.y,2.4,0,6.283);fc.fill();if(s.life>140||s.x<-300||s.x>fw+300||s.y>fh+100)Z.splice(j,1);}
  if(Math.random()<0.10*calm)spark();
  for(var m=K.length-1;m>=0;m--){var q=K[m];q.x+=q.vx*k;q.y+=q.vy*k;q.life+=k;var al=Math.max(0,1-q.life/q.max);fc.fillStyle='rgba('+q.c+','+(al*0.85).toFixed(3)+')';fc.fillRect(q.x,q.y,2,2);if(al<=0)K.splice(m,1);}
  requestAnimationFrame(ftick);}
 requestAnimationFrame(ftick);}
/* stat count-ups */
var cnt=document.querySelectorAll('.stat b[data-n]');
if(cnt.length&&'IntersectionObserver' in window){var co=new IntersectionObserver(function(en){en.forEach(function(x){if(!x.isIntersecting)return;co.unobserve(x.target);var el=x.target,n=+el.getAttribute('data-n'),t0=performance.now(),dur=1100;el.classList.add('counting');
 (function step(t){var p=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-p,3);var v=n===0?Math.round((1-e)*9):Math.round(e*n);el.textContent=v;if(p<1)requestAnimationFrame(step);else{el.textContent=n;el.classList.remove('counting');el.classList.add('pop');}})(t0);});},{threshold:0.5});
 cnt.forEach(function(e){co.observe(e);});}
/* interactive Clash System HUD: 7 worlds, live phases, Contender Health thresholds */
var NVW=[
 {id:'roboforce',n:'RoboForce',c:'Maxx 89',col:'White / Red',hex:'#2f7de1',syn:'RoboForce Clash cards Ready faster and swarm in tempo: every Ready Clash card powers the next attack.',u:['Once per turn, an attacking RoboForce Clash card gets +1 ATTACK.','Engage 2 resources: Ready target RoboForce Clash card.','Your RoboForce Clash cards gain Breakthrough.']},
 {id:'bikermice',n:'Biker Mice from Mars',c:'Throttle',col:'Red / White',hex:'#d9452b',syn:'Ride-and-strike aggression: the first Accessory you Attach each turn costs 1 less, and Superspeed riders hit right away.',u:['The first Accessory you Attach each turn costs 1 less.','Trigger - Attack: With an Accessory attached, draw 1 card.','Your Clash cards with an Accessory attached gain Superspeed.']},
 {id:'sectaurs',n:'Sectaurs',c:'Prince Dargon',col:'Green / White',hex:'#2fa65a',syn:'Bonded steeds: Attach Weapons and Relics to Sectaurs Clash cards for +2 ATTACK and Flight.',u:['Attach a Weapon or Relic: that card gets +2 ATTACK.','Sectaurs Clash cards with an Accessory attached gain Flight.','Your Sectaurs Clash cards gain Safeguard.']},
 {id:'powerlords',n:'Power Lords',c:'Adam Power // Lord Power',col:'Blue / White',hex:'#8a4fe0',syn:'Double-Sided control: flip into Lord Power and shut down Traps with Counter - Trap.',u:['Engage 3 resources: flip to Lord Power and Ready him.','Lord Power gains Undisputed.','Counter - Trap: Negate target Trap, then draw 1 card.']},
 {id:'moomesa',n:'C.O.W.-Boys of Moo Mesa',c:'Marshal Moo Montana',col:'White / Red',hex:'#e0a02a',syn:'Frontier justice: Ambush Clash cards strike first, and Safeguard deputies protect the posse.',u:['Your first Ambush Clash card each turn costs 1 less.','Your Clash cards gain Safeguard while Engaged.','Trigger - Enter: Ready target Clash card you control.']},
 {id:'garloo',n:'The Great Garloo',c:'The Great Garloo',col:'Green / White',hex:'#1fb8b0',syn:'The ultimate crossover: include cards from any NacelleVerse affiliation in your deck.',u:['Include cards from any NacelleVerse affiliation.','With 2+ affiliations in play, your Clash cards gain Interception.','Your Clash cards from 3+ affiliations get +1 DEFENSE.']},
 {id:'barnyard',n:'Barnyard Commandos',c:'Sergeant Woolly Pullover',col:'Red / Black',hex:'#d99a1e',syn:'Farmyard firepower: Close Combat squads deal direct damage to Engaged Clash cards.',u:['Your R.A.M.S. Clash cards gain Close Combat.','Trigger - Attack: Deal 2 damage to target Engaged Clash card.','Your Clash cards gain Temper.']}];
var PH=[{n:'Expansion',s:'Ready · Draw · Resource',d:'Ready your Engaged cards, draw 1 card, and place any card face-up as a resource for its color.'},
 {n:'Primary',s:'Clash · Action · Accessory · Clashground',d:'Play Clash cards, Actions, Accessories, and a Clashground. Attach Weapons and Relics.'},
 {n:'Clash',s:'Attack · Counter · Obstruct · Clash Buff · Damage',d:'Engage attackers, answer with Counters, obstruct, trade Clash Buff Actions, then deal Damage.'},
 {n:'End of Turn',s:'Effects resolve · play passes',d:'End of Turn effects resolve, Contender Health thresholds check, and play passes.'}];
var TH=[30,20,10];
var hw=$('hud-worlds'),hpz=$('hud-phases'),hth=$('hud-thr');
if(hw&&hpz&&hth){var wi=0,pi=0,hi=0,hudAuto=null,hudTouched=false;
 NVW.forEach(function(w,i){var b=document.createElement('button');b.type='button';b.setAttribute('role','tab');b.style.setProperty('--wc',w.hex);b.textContent=w.n.replace('C.O.W.-Boys of Moo Mesa','Moo Mesa').replace('Biker Mice from Mars','Biker Mice').replace('The Great Garloo','Garloo').replace('Barnyard Commandos','Barnyard');b.addEventListener('click',function(){take();wi=i;render(true);});hw.appendChild(b);});
 PH.forEach(function(p,i){var b=document.createElement('button');b.type='button';b.innerHTML='<b>'+p.n+'</b><small>'+p.s+'</small>';b.addEventListener('click',function(){take();pi=i;render();});hpz.appendChild(b);});
 TH.forEach(function(t,i){var b=document.createElement('button');b.type='button';b.textContent=t;b.setAttribute('aria-label','Set Contender Health to '+t);b.addEventListener('click',function(){take();hi=i;render();});hth.appendChild(b);});
 function take(){if(hudTouched)return;hudTouched=true;if(hudAuto){clearInterval(hudAuto);hudAuto=null;}$('hud-hint').textContent='You are in control · tap to explore';$('hud').classList.add('manual');}
 function render(swap){var w=NVW[wi];var hud=$('hud');hud.style.setProperty('--wc',w.hex);
  hw.querySelectorAll('button').forEach(function(b,j){b.classList.toggle('on',j===wi);b.setAttribute('aria-selected',j===wi?'true':'false');});
  hpz.querySelectorAll('button').forEach(function(b,j){b.classList.toggle('on',j===pi);b.classList.toggle('done',j<pi);});
  hth.querySelectorAll('button').forEach(function(b,j){b.classList.toggle('on',j===hi);});
  var img=$('hud-img');if(swap||img.getAttribute('data-w')!==w.id){img.classList.remove('flip');void img.offsetWidth;img.classList.add('flip');img.src='assets/worlds/'+w.id+'.webp';img.alt=w.c;img.setAttribute('data-w',w.id);}
  $('hud-aff').textContent=w.n;$('hud-name').textContent=w.c;$('hud-colors').textContent='Contender · '+w.col;$('hud-syn').textContent=w.syn;
  $('hud-step').innerHTML='<b>'+PH[pi].n+' Phase</b> '+PH[pi].d;
  $('hud-hp').textContent=TH[hi];$('hud-bar').style.width=(TH[hi]/30*100)+'%';
  var ul=$('hud-unlocks');ul.innerHTML='';w.u.forEach(function(t,j){var li=document.createElement('li');li.className=j<=hi?'on':'';li.innerHTML='<i>'+TH[j]+'</i><span>'+t+'</span>';ul.appendChild(li);});}
 function tickHud(){pi++;if(pi>=PH.length){pi=0;hi=(hi+1)%TH.length;wi=(wi+1)%NVW.length;render(true);}else render();}
 render(true);
 hudAuto=setInterval(function(){if(!hudTouched)tickHud();},reduce?3600:2200);}
bindReveal();
})();
