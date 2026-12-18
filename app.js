(function(){
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var rv = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function(es){
      es.forEach(function(e){
        if (e.isIntersecting) {
          e.target.classList.add('in');
          io.unobserve(e.target);
        }
      });
    }, {threshold: 0.08});
    rv.forEach(function(el){ io.observe(el); });
  } else {
    rv.forEach(function(el){ el.classList.add('in'); });
  }

  var links = [].slice.call(document.querySelectorAll('#nav a'));
  var prog = document.getElementById('prog');
  var secs = [].slice.call(document.querySelectorAll('section[data-nav]'));

  function onScroll(){
    var h = document.documentElement;
    prog.style.width = (h.scrollTop / (h.scrollHeight - h.clientHeight || 1) * 100) + '%';
    var cur = -1;
    secs.forEach(function(s){
      if (s.getBoundingClientRect().top < 150) cur = +s.getAttribute('data-nav');
    });
    links.forEach(function(a, i){ a.classList.toggle('on', i === cur); });
    if (cur >= 0 && links[cur]) {
      var a = links[cur], n = a.parentNode;
      if (a.offsetLeft < n.scrollLeft || a.offsetLeft + a.offsetWidth > n.scrollLeft + n.clientWidth) {
        n.scrollTo({left: a.offsetLeft - 20, behavior: 'smooth'});
      }
    }
  }
  window.addEventListener('scroll', onScroll, {passive: true});
  onScroll();

  var gal = document.getElementById('gal');
  var fan = document.getElementById('fan');
  var lb = document.getElementById('lb');
  var li = document.getElementById('lbimg');
  var lc = document.getElementById('lbcap');
  var list = [], idx = 0;

  function show(i){
    idx = (i + list.length) % list.length;
    var e = list[idx];
    li.src = e.getAttribute('data-src');
    li.alt = e.getAttribute('data-name') + ' card';
    lc.innerHTML = e.getAttribute('data-name') + ' · <span>' + e.getAttribute('data-type') + '</span>';
    li.style.transform = '';
  }
  function openLb(scope, el){
    list = [].slice.call(scope.querySelectorAll('[data-src]'));
    show(list.indexOf(el));
    lb.classList.add('open');
    document.body.style.overflow = 'hidden';
  }
  function closeLb(){
    lb.classList.remove('open');
    document.body.style.overflow = '';
  }

  [gal, fan].forEach(function(sc){
    if (!sc) return;
    sc.addEventListener('click', function(ev){
      var el = ev.target.closest('[data-src]');
      if (el) openLb(sc, el);
    });
  });

  lb.querySelector('.x').onclick = closeLb;
  lb.querySelector('.pv').onclick = function(e){ e.stopPropagation(); show(idx - 1); };
  lb.querySelector('.nx').onclick = function(e){ e.stopPropagation(); show(idx + 1); };
  lb.addEventListener('click', function(e){ if (e.target === lb) closeLb(); });
  document.addEventListener('keydown', function(e){
    if (!lb.classList.contains('open')) return;
    if (e.key === 'Escape') closeLb();
    if (e.key === 'ArrowRight') show(idx + 1);
    if (e.key === 'ArrowLeft') show(idx - 1);
  });

  if (!reduce) {
    li.addEventListener('mousemove', function(e){
      var r = li.getBoundingClientRect();
      var x = (e.clientX - r.left) / r.width - 0.5;
      var y = (e.clientY - r.top) / r.height - 0.5;
      li.style.transform = 'rotateY(' + (x * 14) + 'deg) rotateX(' + (-y * 14) + 'deg)';
    });
  }
  li.addEventListener('mouseleave', function(){ li.style.transform = ''; });
})();
