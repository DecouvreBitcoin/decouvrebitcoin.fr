/* Découvre Bitcoin · prototype · « Pourquoi Bitcoin » : la bascule banque / Bitcoin, la grille des sats, le compteur. */
(() => {
  const { $, $$, calme } = window.DB;

  /* --- ta banque ou Bitcoin : une bascule (sans JS, les deux colonnes restent visibles) --- */
  const cmp = $('[data-compare]');
  if (cmp) {
    cmp.classList.add('bascule-on'); cmp.dataset.cote = 'banque';
    $$('.pb-bascule button', cmp).forEach(b => b.addEventListener('click', () => {
      cmp.dataset.cote = b.dataset.cote;
      $$('.pb-bascule button', cmp).forEach(x => x.setAttribute('aria-pressed', x === b));
    }));
  }

  /* --- 1 bitcoin = 100 000 000 sats : une grille de 100 carrés qui se fend --- */
  const g = $('.pb-sats-grille');
  if (g) for (let i = 0; i < 100; i++) { const s = document.createElement('i'); s.style.setProperty('--i', i); g.appendChild(s); }

  /* --- 21 000 000 : le compteur monte quand il entre à l'écran --- */
  const c = $('.pb-compteur');
  if (c && !calme && 'IntersectionObserver' in window) {
    const cible = +c.dataset.cible, fmt = n => n.toLocaleString('fr-FR').replace(/ | /g, ' ');
    c.textContent = '0';
    const io = new IntersectionObserver(es => { if (!es[0].isIntersecting) return; io.disconnect();
      const t0 = performance.now(), d = 1800;
      const pas = t => { const k = Math.min(1, (t - t0) / d), e = 1 - Math.pow(1 - k, 3); c.textContent = fmt(Math.round(cible * e)); if (k < 1) requestAnimationFrame(pas); };
      requestAnimationFrame(pas); }, { threshold: .6 });
    io.observe(c);
  }
})();
