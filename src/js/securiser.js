/* Sécuriser · « Choisis ta sécurité » : des onglets (un niveau = un panneau). Flèches haut/bas/gauche/droite. */
(() => {
  const zone = document.querySelector('[data-niveaux]');
  if (!zone) return;
  const tabs = [...zone.querySelectorAll('[role="tab"]')];
  const choisis = (t, focus) => {
    tabs.forEach(b => {
      const on = b === t;
      b.setAttribute('aria-selected', on);
      b.tabIndex = on ? 0 : -1;
      document.getElementById(b.getAttribute('aria-controls')).classList.toggle('on', on);
    });
    if (focus) t.focus();
  };
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => choisis(t));
    t.addEventListener('keydown', e => {
      const d = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
      if (d) { e.preventDefault(); choisis(tabs[(i + d + tabs.length) % tabs.length], true); }
    });
  });
})();
