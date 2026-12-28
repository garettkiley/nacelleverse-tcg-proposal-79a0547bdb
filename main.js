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
var ids={cl:'ci-cost-l',img:'ci-img',tier:'ci-tier',rarity:'ci-rarity',name:'ci-name',role:'ci-role',cost:'ci-cost',left:'ci-left',right:'ci-right',tt:'ci-trig-t',tp:'ci-trig-p'},I={};
Object.keys(ids).forEach(function(k){I[k]=document.getElementById(ids[k]);});
function show(c,el){if(!c)return;I.img.src='assets/cards/web/'+c.slug+'.webp?v='+(c.slug==='moo-montana-ink'?'v10-moo-20261228':'v7-20261228');I.cl.textContent=c.costLabel;I.img.alt=c.name+' card';I.tier.textContent=c.tier.split(' · ')[1];I.rarity.textContent=c.rarity;I.rarity.hidden=(c.rarity===c.tier.split(' · ')[1]);I.name.textContent=c.name;I.role.textContent=c.role;I.cost.textContent=c.cost;I.left.textContent=c.left;I.right.textContent=c.right;I.tt.textContent=c.trigTitle;I.tp.textContent=c.text+(c.back?' Reverse, '+c.back.name+': '+c.back.text:'');var B=document.getElementById('ci-img-b'),FW=document.getElementById('ci-faces'),WR=document.getElementById('ci-wrap');if(B){B.hidden=!c.back;FW.hidden=!c.back;WR.classList.toggle('dual',!!c.back);if(c.back){B.src='assets/cards/web/'+c.back.slug+'.webp?v='+(c.back.slug==='moo-montana-ink'?'v10-moo-20261228':'v7-20261228');I.right.textContent=c.right;I.left.textContent=c.left.replace(' ATTACK','')+' // '+c.back.left;}}
 grid.querySelectorAll('.tcard').forEach(function(t){t.classList.toggle('active',t===el);});}
var TC={'Standard':'#b9c3e6','Rainbow Holo Foil':'#3ad8ff','Mythic':'#ff7a3d'},CC={'ink':'#ffffff','chrome':'#5ad8ff','cosmic':'#5ab0ff','gold':'#ffd45a'};
if(grid){D.cards.forEach(function(c,i){var t=document.createElement('div');var kind=/Ink/.test(c.tier)?'ink':/Chrome/.test(c.tier)?'chrome':/Cosmic/.test(c.tier)?'cosmic':/Gold/.test(c.tier)?'gold':'';
 t.className='tcard rv'+(c.group==='Chase'?' chase':'');t.style.setProperty('--tc',TC[c.group]||CC[kind]||'#ffd45a');t.style.setProperty('--d',i%4);t.tabIndex=0;t.setAttribute('role','button');t.setAttribute('aria-label','Inspect '+c.name);
 t.innerHTML='<img src="assets/cards/web/'+c.slug+'.webp?v='+(c.slug==='moo-montana-ink'?'v10-moo-20261228':'v7-20261228')+'" alt="'+c.name+' sample card" loading="lazy" width="600" height="800">'+(c.back?'<img class="face-b" src="assets/cards/web/'+c.back.slug+'.webp?v='+(c.back.slug==='moo-montana-ink'?'v10-moo-20261228':'v7-20261228')+'" alt="'+c.back.name+' reverse face" loading="lazy" width="600" height="800"><span class="dual-tag">Double-Sided</span>':'')+'<span class="shine'+(kind?' s-'+kind:(c.group==='Rainbow Holo Foil'?' s-foil':(c.group==='Borderless Full Art'?' s-full':' s-std')))+'" style="--sd:'+(i*0.55).toFixed(2)+'s"></span><span class="glare"></span><span class="tag">'+c.tier.split(' · ')[1].replace(' Variant Chase','').replace(' Foil Chase','').replace('24K Gold Serialized 01/25','24K Gold 01/25').replace(' Chase','')+'</span>';
 t.addEventListener('click',function(){show(c,t);if(window.innerWidth<900)document.getElementById('card-inspector').scrollIntoView({behavior:reduce?'auto':'smooth',block:'start'});});
 t.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();show(c,t);}});
 t.addEventListener('pointermove',function(e){var r=t.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;t.classList.add('tilting');t.style.transform='rotateY('+((x-0.5)*18).toFixed(2)+'deg) rotateX('+((0.5-y)*18).toFixed(2)+'deg) translateZ(10px)';t.style.setProperty('--gx',(x*100)+'%');t.style.setProperty('--gy',(y*100)+'%');});
 t.addEventListener('pointerleave',function(){t.classList.remove('tilting');t.style.transform='';});
 grid.appendChild(t);});
 var g=D.cards.filter(function(c){return c.slug==='throttle-mythic';})[0];show(g||D.cards[0],grid.querySelector('[aria-label="Inspect Throttle"]'));}
var lad=document.getElementById('ladder'),lc=['#b9c3e6','#3ad8ff','#ff7a3d','#ffffff','#5ad8ff','#ffd45a'];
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
if(fx&&fx.getContext){var fc=fx.getContext('2d'),fw=0,fh=0,fd=Math.min(2,window.devicePixelRatio||1),S=[],Z=[],K=[],last=0,nextStreak=3500;
 function fsize(){fw=window.innerWidth;fh=window.innerHeight;fx.width=Math.round(fw*fd);fx.height=Math.round(fh*fd);fc.setTransform(fd,0,0,fd,0,0);}
 fsize();window.addEventListener('resize',fsize);
 var FC=['255,212,90','58,216,255','255,61,216','255,255,255','159,123,255'];
 var NS=fw<700?40:70;for(var i=0;i<NS;i++)S.push({x:Math.random()*fw,y:Math.random()*fh,z:Math.random()*0.9+0.25,c:FC[i%5],ph:Math.random()*6.28});
 function streak(){var fromLeft=Math.random()<0.5;Z.push({x:fromLeft?-40:fw*(0.3+Math.random()*0.7),y:Math.random()*fh*0.55,vx:(fromLeft?1:-1)*(6+Math.random()*4),vy:2.2+Math.random()*2,life:0,c:FC[Math.floor(Math.random()*3)]});}
 function spark(){K.push({x:Math.random()*fw,y:fh+10,vx:(Math.random()-0.5)*0.6,vy:-(0.6+Math.random()*1.1),life:0,max:160+Math.random()*120,c:FC[Math.floor(Math.random()*3)]});}
 function ftick(t){var dt=Math.min(50,t-(last||t));last=t;var k=dt/16.7*calm;fc.clearRect(0,0,fw,fh);
  for(var i=0;i<S.length;i++){var p=S[i];p.y+=0.35*p.z*k;p.x+=0.08*p.z*k;p.ph+=0.05*k;if(p.y>fh+4){p.y=-4;p.x=Math.random()*fw;}if(p.x>fw+4)p.x=-4;
   var a=0.22+0.38*Math.abs(Math.sin(p.ph)),r=p.z*1.7;fc.fillStyle='rgba('+p.c+','+a.toFixed(3)+')';fc.beginPath();fc.arc(p.x,p.y,r,0,6.283);fc.fill();
   if(p.z>1.0){fc.fillStyle='rgba('+p.c+','+(a*0.18).toFixed(3)+')';fc.beginPath();fc.arc(p.x,p.y,r*3.2,0,6.283);fc.fill();}}
  nextStreak-=dt*calm;if(nextStreak<=0){streak();nextStreak=6500+Math.random()*5500;}
  for(var j=Z.length-1;j>=0;j--){var s=Z[j];s.x+=s.vx*k;s.y+=s.vy*k;s.life+=k;var g=fc.createLinearGradient(s.x,s.y,s.x-s.vx*16,s.y-s.vy*16);g.addColorStop(0,'rgba(255,255,255,.95)');g.addColorStop(0.25,'rgba('+s.c+',.8)');g.addColorStop(1,'rgba('+s.c+',0)');
   fc.strokeStyle=g;fc.lineWidth=1.6;fc.lineCap='round';fc.globalAlpha=0.55;fc.beginPath();fc.moveTo(s.x,s.y);fc.lineTo(s.x-s.vx*16,s.y-s.vy*16);fc.stroke();
   fc.fillStyle='rgba(255,255,255,.95)';fc.beginPath();fc.arc(s.x,s.y,1.7,0,6.283);fc.fill();fc.globalAlpha=1;if(s.life>140||s.x<-300||s.x>fw+300||s.y>fh+100)Z.splice(j,1);}
  if(Math.random()<0.035*calm)spark();
  for(var m=K.length-1;m>=0;m--){var q=K[m];q.x+=q.vx*k;q.y+=q.vy*k;q.life+=k;var al=Math.max(0,1-q.life/q.max);fc.fillStyle='rgba('+q.c+','+(al*0.85).toFixed(3)+')';fc.fillRect(q.x,q.y,2,2);if(al<=0)K.splice(m,1);}
  requestAnimationFrame(ftick);}
 requestAnimationFrame(ftick);}
bindReveal();
})();

/* alternate art showcase */
(function(){var g=document.getElementById('alt-grid');var D=window.NV_DATA||{};if(!g||!D.alts)return;D.alts.forEach(function(c){var f=document.createElement('figure');f.className='alt rv';f.innerHTML='<img src="assets/cards/web/'+c.slug+'.webp?v='+(c.slug==='moo-montana-ink'?'v10-moo-20261228':'v7-20261228')+'" alt="'+c.name+' '+c.tier+'" loading="lazy" width="600" height="800"><figcaption>'+c.tier.split(' · ')[1]+'</figcaption>';g.appendChild(f);});})();
