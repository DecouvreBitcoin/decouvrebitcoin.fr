/* Découvre Bitcoin · prototype · les archives (articles, podcasts, vidéos) : filtre + recherche, dans le navigateur. Sans JS : la liste complète. */
(() => {
  const { $, $$ } = window.DB;
  const items = $$('.ar-item'), champ = $('.ar-cherche input'), compte = $('.ar-compte');
  const boutons = $$('.ar-filtres button');
  let theme = '';
  const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[\u00a0\u202f]/g, ' ');
  const applique = () => {
    const q = norm(champ.value.trim()); let n = 0;
    items.forEach((li, k) => {
      const ok = (!theme || li.dataset.theme === theme) && (!q || norm(li.textContent).includes(q));
      li.hidden = !ok;
      if (ok) { li.style.setProperty('--k', n); li.classList.remove('entre'); void li.offsetWidth; li.classList.add('entre'); n++; }
    });
    compte.textContent = n + ' ' + (n > 1 ? compte.dataset.plusieurs : compte.dataset.un);
  };
  boutons.forEach(b => b.addEventListener('click', () => { theme = b.dataset.f; boutons.forEach(x => x.setAttribute('aria-pressed', x === b)); applique(); }));
  champ.addEventListener('input', applique);
  /* un lien peut ouvrir la page sur un filtre : /archives/articles/#minage */
  const voulu = boutons.find(b => b.dataset.f && b.dataset.f === location.hash.slice(1));
  if (voulu) { theme = voulu.dataset.f; boutons.forEach(x => x.setAttribute('aria-pressed', x === voulu)); }
  applique();
})();
