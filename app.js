(function(){
  const navLinks = [...document.querySelectorAll("#nav a")];
  const sections = navLinks.map(a => document.querySelector(a.getAttribute("href"))).filter(Boolean);
  const nav = document.getElementById("nav");
  const prog = document.getElementById("prog");

  function syncNav(){
    const scrollTop = window.scrollY || document.documentElement.scrollTop;
    const maxScroll = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
    if (prog) prog.style.width = Math.min(100, (scrollTop / maxScroll) * 100) + "%";

    let activeIdx = -1;
    const y = scrollTop + 140;
    sections.forEach((sec, i) => { if (sec.offsetTop <= y) activeIdx = i; });
    navLinks.forEach((a, i) => {
      const on = i === activeIdx;
      a.classList.toggle("on", on);
      if (on && window.innerWidth <= 768 && nav) {
        nav.scrollTo({ left: Math.max(0, a.offsetLeft - nav.clientWidth / 2 + a.offsetWidth / 2), behavior: "smooth" });
      }
    });
  }
  window.addEventListener("scroll", syncNav, { passive: true });
  window.addEventListener("resize", syncNav, { passive: true });
  syncNav();
})();
/* ===== V6: motion ===== */
(function(){
  const root = document.documentElement;
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const fine = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

  /* 3D tilt + foil sheen */
  if (fine && !reduce) {
    const imgs = document.querySelectorAll(".cards7 figure > img, .chase8 figure > img");
    imgs.forEach(img => {
      const wrap = document.createElement("span");
      wrap.className = "tilt";
      img.parentNode.insertBefore(wrap, img);
      wrap.appendChild(img);
      const sheen = document.createElement("span");
      sheen.className = "sheen";
      sheen.setAttribute("aria-hidden", "true");
      wrap.appendChild(sheen);

      let raf = 0, px = 0.5, py = 0.5;
      const apply = () => {
        raf = 0;
        const rx = (0.5 - py) * 14;
        const ry = (px - 0.5) * 16;
        wrap.style.transform = "perspective(900px) rotateX(" + rx.toFixed(2) + "deg) rotateY(" + ry.toFixed(2) + "deg) scale3d(1.025,1.025,1.025)";
        wrap.style.setProperty("--mx", (px * 100).toFixed(1) + "%");
        wrap.style.setProperty("--my", (py * 100).toFixed(1) + "%");
      };
      wrap.addEventListener("pointerenter", () => wrap.classList.add("is-tilting"));
      wrap.addEventListener("pointermove", e => {
        const r = wrap.getBoundingClientRect();
        px = Math.min(1, Math.max(0, (e.clientX - r.left) / r.width));
        py = Math.min(1, Math.max(0, (e.clientY - r.top) / r.height));
        if (!raf) raf = requestAnimationFrame(apply);
      });
      wrap.addEventListener("pointerleave", () => {
        if (raf) { cancelAnimationFrame(raf); raf = 0; }
        wrap.classList.remove("is-tilting");
        wrap.style.transform = "";
      });
    });
  }

  /* Scroll reveals */
  const revealSel = [
    ".cover-copy > *", ".cover-fan-wrap", ".cover-points > div",
    ".sec-head", ".lead-h", ".lead",
    ".split-art", ".quotes blockquote", ".vision", ".cols3 > div",
    ".world", ".cards7 figure", ".cards7-cut", ".chase-head > *", ".chase8 figure",
    ".product-hero > *", ".skus > *", ".promo-row",
    ".op-main", ".ledger", ".team > div", ".advisors > div", ".partners",
    ".deal > div", ".contact",
    ".cut", ".cut-barn-pair"
  ].join(",");
  const items = [...document.querySelectorAll(revealSel)];
  const showAll = () => items.forEach(el => el.classList.add("in"));

  if (!reduce && "IntersectionObserver" in window) {
    root.classList.add("rv-on");
    items.forEach(el => {
      el.classList.add("rv");
      const sibs = el.parentNode ? [...el.parentNode.children].filter(c => c.classList && c.classList.contains("rv")) : [];
      const idx = Math.max(0, sibs.indexOf(el));
      if (idx > 0) el.style.setProperty("--rvd", Math.min(idx, 6) * 0.07 + "s");
    });
    try {
      const io = new IntersectionObserver((entries) => {
        entries.forEach(en => {
          if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
        });
      }, { rootMargin: "0px 0px -8% 0px", threshold: 0.06 });
      items.forEach(el => io.observe(el));
      /* Safety: anything already in view is shown right away */
      requestAnimationFrame(() => {
        items.forEach(el => {
          const r = el.getBoundingClientRect();
          if (r.top < window.innerHeight && r.bottom > 0) el.classList.add("in");
        });
      });
      /* Safety: if printing or jumping via anchors, never leave content hidden */
      window.addEventListener("beforeprint", showAll);
      /* Safety: scroll fallback reveals anything at or above the viewport even if the observer misses it */
      let rvTick = false;
      const rvFallback = () => {
        rvTick = false;
        const limit = window.innerHeight * 1.02;
        items.forEach(el => { if (!el.classList.contains("in") && el.getBoundingClientRect().top < limit) el.classList.add("in"); });
      };
      window.addEventListener("scroll", () => { if (!rvTick) { rvTick = true; requestAnimationFrame(rvFallback); } }, { passive: true });
      window.addEventListener("resize", rvFallback, { passive: true });
      window.addEventListener("load", () => setTimeout(rvFallback, 1200));
      window.addEventListener("hashchange", () => setTimeout(() => {
        items.forEach(el => { const r = el.getBoundingClientRect(); if (r.top < window.innerHeight && r.bottom > 0) el.classList.add("in"); });
      }, 700));
    } catch (e) {
      showAll();
      root.classList.remove("rv-on");
    }
  }

  /* Subtle parallax on desktop character cutouts */
  if (!reduce && window.innerWidth > 1000) {
    const cuts = [...document.querySelectorAll("#universe > .cut, #promos > .cut, #licensing > .cut, .cut-barn-pair, .cards7-cut")];
    let ticking = false;
    const update = () => {
      ticking = false;
      if (window.innerWidth <= 1000) { cuts.forEach(c => c.style.translate = ""); return; }
      const vh = window.innerHeight;
      cuts.forEach((c, i) => {
        const host = c.closest("section") || c;
        const r = host.getBoundingClientRect();
        if (r.bottom < -200 || r.top > vh + 200) return;
        const progress = (r.top + r.height / 2 - vh / 2) / vh; /* ~ -1..1 */
        const depth = c.classList.contains("cards7-cut") ? 26 : 40 + (i % 3) * 8;
        c.style.translate = "0 " + (-progress * depth).toFixed(1) + "px";
      });
    };
    const onScroll = () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } };
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll, { passive: true });
    update();
  }
})();
