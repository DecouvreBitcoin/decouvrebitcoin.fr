/* La grande FAQ : recherche, filtres par thème, et la question visée par l'ancre, ouverte. */
(() => {
  const $ = (s, c = document) => c.querySelector(s), $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const fqs = $$('.fq'), themes = $$('.fq-theme'), champ = $('#fq-q'), compte = $('.fq-compte'), vide = $('.fq-vide');
  let filtre = '';
  const norm = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[\u00a0\u202f]/g, ' ');
  const filtrer = () => {
    const mots = norm(champ.value.trim()).split(/\s+/).filter(Boolean); let n = 0;
    fqs.forEach(f => {
      const ok = (!filtre || f.dataset.theme === filtre) && mots.every(m => norm(f.textContent).includes(m));
      f.hidden = !ok; if (ok) n++;
    });
    themes.forEach(t => t.hidden = !$$('.fq:not([hidden])', t).length);
    compte.textContent = n === fqs.length ? `${n} questions` : `${n} sur ${fqs.length}`;
    vide.hidden = n > 0;
  };
  champ.addEventListener('input', filtrer);
  $$('.fq-filtres button').forEach(b => b.addEventListener('click', () => {
    $$('.fq-filtres button').forEach(x => x.classList.toggle('on', x === b)); filtre = b.dataset.f; filtrer();
  }));
  if (location.hash) { const f = $(location.hash); if (f && f.tagName === 'DETAILS') f.open = true; }
  filtrer();

})();
