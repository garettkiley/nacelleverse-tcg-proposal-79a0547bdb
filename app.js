(function(){
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var rv = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function(es){
      es.forEach(function(e){
        if (e.isIntersecting) {
          e.target.classList.add("in");
          io.unobserve(e.target);
        }
      });
    }, {threshold: 0.08});
    rv.forEach(function(el){ io.observe(el); });
  } else {
    rv.forEach(function(el){ el.classList.add("in"); });
  }

  var links = [].slice.call(document.querySelectorAll("#nav a"));
  var prog = document.getElementById("prog");
  var secs = [].slice.call(document.querySelectorAll("section[data-nav]"));

  function onScroll(){
    var h = document.documentElement;
    if (prog) prog.style.width = (h.scrollTop / (h.scrollHeight - h.clientHeight || 1) * 100) + "%";
    var cur = -1;
    secs.forEach(function(s){
      if (s.getBoundingClientRect().top < 150) cur = +s.getAttribute("data-nav");
    });
    links.forEach(function(a, i){ a.classList.toggle("on", i === cur); });
    if (cur >= 0 && links[cur]) {
      var a = links[cur], n = a.parentNode;
      if (a.offsetLeft < n.scrollLeft || a.offsetLeft + a.offsetWidth > n.scrollLeft + n.clientWidth) {
        n.scrollTo({left: Math.max(0, a.offsetLeft - n.clientWidth / 2 + a.offsetWidth / 2), behavior: "smooth"});
      }
    }
  }
  window.addEventListener("scroll", onScroll, {passive: true});
  onScroll();

  var gal = document.getElementById("gal");
  var fan = document.getElementById("fan");
  var lb = document.getElementById("lb");
  var li = document.getElementById("lbimg");
  var lc = document.getElementById("lbcap");
  var list = [], idx = 0;

  function show(i){
    idx = (i + list.length) % list.length;
    var e = list[idx];
    li.src = e.getAttribute("data-src");
    li.alt = e.getAttribute("data-name") + " card";
    lc.innerHTML = e.getAttribute("data-name") + " · <span>" + e.getAttribute("data-type") + "</span>";
    li.style.transform = "";
  }
  function openLb(scope, el){
    list = [].slice.call(scope.querySelectorAll("[data-src]"));
    show(list.indexOf(el));
    lb.classList.add("open");
    document.body.style.overflow = "hidden";
  }
  function closeLb(){
    lb.classList.remove("open");
    document.body.style.overflow = "";
  }

  [gal, fan].forEach(function(sc){
    if (!sc) return;
    sc.addEventListener("click", function(ev){
      var el = ev.target.closest("[data-src]");
      if (el) openLb(sc, el);
    });
  });
  var anat = document.querySelector(".anat-card");
  if (anat && gal) {
    anat.style.cursor = "pointer";
    anat.addEventListener("click", function(){
      var img = anat.querySelector("img");
      if (!img) return;
      list = [{getAttribute: function(k){ return k==="data-src"?img.getAttribute("src"):k==="data-name"?"Maxx 89, RoboForce Vanguard":"Contender · RoboForce"; }}];
      show(0);
      lb.classList.add("open");
      document.body.style.overflow = "hidden";
    });
  }

  lb.querySelector(".x").onclick = closeLb;
  lb.querySelector(".pv").onclick = function(e){ e.stopPropagation(); show(idx - 1); };
  lb.querySelector(".nx").onclick = function(e){ e.stopPropagation(); show(idx + 1); };
  lb.addEventListener("click", function(e){ if (e.target === lb) closeLb(); });
  document.addEventListener("keydown", function(e){
    if (!lb.classList.contains("open")) return;
    if (e.key === "Escape") closeLb();
    if (e.key === "ArrowRight") show(idx + 1);
    if (e.key === "ArrowLeft") show(idx - 1);
  });

  if (!reduce) {
    li.addEventListener("mousemove", function(e){
      var r = li.getBoundingClientRect();
      var x = (e.clientX - r.left) / r.width - 0.5;
      var y = (e.clientY - r.top) / r.height - 0.5;
      li.style.transform = "rotateY(" + (x * 14) + "deg) rotateX(" + (-y * 14) + "deg)";
    });
  }
  li.addEventListener("mouseleave", function(){ li.style.transform = ""; });

  /* Mobile Cover Card Carousel: centered Maxx 89 default + live dots & counter */
  var fanDots = document.getElementById("fanDots");
  var fanMeta = document.getElementById("fanMeta");
  if (fan && fanDots && fanMeta) {
    var cards = [].slice.call(fan.querySelectorAll(".c"));
    var dots = cards.map(function(c, i){
      var b = document.createElement("button");
      b.type = "button";
      b.className = "fdot" + (i === 2 ? " on" : "");
      b.setAttribute("aria-label", "View " + c.getAttribute("data-name"));
      b.addEventListener("click", function(){
        var targetLeft = c.offsetLeft - (fan.clientWidth - c.clientWidth) / 2;
        fan.scrollTo({left: targetLeft, behavior: "smooth"});
      });
      fanDots.appendChild(b);
      return b;
    });

    function syncFan(){
      if (window.innerWidth > 768) return;
      var mid = fan.scrollLeft + fan.clientWidth / 2;
      var best = 0, bestD = 1e9;
      cards.forEach(function(c, i){
        var cm = c.offsetLeft + c.clientWidth / 2;
        var d = Math.abs(cm - mid);
        if (d < bestD) { bestD = d; best = i; }
      });
      cards.forEach(function(c, i){ c.classList.toggle("active", i === best); });
      dots.forEach(function(d, i){ d.classList.toggle("on", i === best); });
      var activeCard = cards[best];
      if (activeCard) {
        fanMeta.innerHTML = "<b>" + activeCard.getAttribute("data-name") + "</b><span>" + (best + 1) + " / " + cards.length + " · Swipe or tap to zoom</span>";
      }
    }

    function centerHero(){
      if (window.innerWidth <= 768 && cards[2]) {
        var c = cards[2];
        fan.scrollLeft = c.offsetLeft - (fan.clientWidth - c.clientWidth) / 2;
        syncFan();
      }
    }
    var stTimer;
    fan.addEventListener("scroll", function(){
      clearTimeout(stTimer);
      syncFan();
      stTimer = setTimeout(syncFan, 80);
    }, {passive: true});
    window.addEventListener("resize", centerHero);
    setTimeout(centerHero, 60);
  }
})();
