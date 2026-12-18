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
