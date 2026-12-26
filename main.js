(function(){
'use strict';
var D=window.NV_DATA||{cards:[],ladder:[],phases:[]};
var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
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
if(cv&&!reduce){var cx=cv.getContext('2d'),W=0,H=0,P=[],dpr=Math.min(2,window.devicePixelRatio||1);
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
var ids={img:'ci-img',tier:'ci-tier',rarity:'ci-rarity',name:'ci-name',role:'ci-role',cost:'ci-cost',left:'ci-left',right:'ci-right',tt:'ci-trig-t',tp:'ci-trig-p',lore:'ci-lore'},I={};
Object.keys(ids).forEach(function(k){I[k]=document.getElementById(ids[k]);});
function show(c,el){if(!c)return;I.img.src='assets/cards/'+c.slug+'.jpg';I.img.alt=c.name+' card';I.tier.textContent=c.tier.split(' · ')[1];I.rarity.textContent=c.rarity;I.name.textContent=c.name;I.role.textContent=c.role;I.cost.textContent=c.cost;I.left.textContent=c.left;I.right.textContent=c.right;I.tt.textContent=c.trigTitle;I.tp.textContent=c.text;I.lore.textContent=c.lore;
 grid.querySelectorAll('.tcard').forEach(function(t){t.classList.toggle('active',t===el);});}
var TC={'Standard':'#b9c3e6','Rainbow Holo Foil':'#3ad8ff','Borderless Full Art':'#2fa65a'},CC={'ink':'#ffffff','chrome':'#ff3dd8','cosmic':'#9f7bff','gold':'#ffd45a'};
if(grid){D.cards.forEach(function(c,i){var t=document.createElement('div');var kind=c.slug==='great-garloo'?'ink':c.slug==='vinnie'?'chrome':c.slug==='lord-power'?'cosmic':c.slug==='throttle-gold'?'gold':'';
 t.className='tcard rv'+(c.group==='Chase'?' chase':'');t.style.setProperty('--tc',TC[c.group]||CC[kind]||'#ffd45a');t.style.setProperty('--d',i%4);t.tabIndex=0;t.setAttribute('role','button');t.setAttribute('aria-label','Inspect '+c.name);
 t.innerHTML='<img src="assets/cards/web/'+c.slug+'.webp" alt="'+c.name+' sample card" loading="lazy" width="600" height="800"><span class="glare"></span><span class="tag">'+c.tier.split(' · ')[1].replace(' Variant Chase','').replace(' Foil Chase','').replace('24K Gold Serialized 001/100','24K Gold 001/100')+'</span>';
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
bindReveal();
})();
