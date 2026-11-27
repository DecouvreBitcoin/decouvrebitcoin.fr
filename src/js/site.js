/* Découvre Bitcoin · prototype · le socle commun des pages intérieures (sans dépendance).
   Menu mobile, barre de lecture, nav pleine, apparitions, progression au défilement ([data-p]),
   formulaires de prototype (rien n'est envoyé). Sans JS, chaque page est complète. */
(() => {
  const calme = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const borne = (v) => Math.min(1, Math.max(0, v));
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  window.DB = { calme, borne, $, $$ };

  /* --- menu mobile --- */
  const nav = $('.nav'), burger = $('.burger');
  if (burger) {
    /* menu ouvert : le reste de la page devient inerte (le focus reste dans le menu) */
    const derriere = () => [...document.body.children].filter(el => el !== nav && !el.contains(nav) && el.tagName !== 'SCRIPT');
    const regle = (ouvert) => {
      burger.setAttribute('aria-expanded', ouvert);
      nav.classList.toggle('menu-ouvert', ouvert);
      derriere().forEach(el => { el.inert = ouvert; });
      /* et la page ne défile plus derrière */
      document.documentElement.classList.toggle('menu-verrou', ouvert);
    };
    burger.addEventListener('click', () => regle(burger.getAttribute('aria-expanded') !== 'true'));
    $$('.menu a').forEach(a => a.addEventListener('click', () => regle(false)));
    /* retour au bureau avec le menu ouvert : on le referme */
    matchMedia('(min-width: 901px)').addEventListener('change', e => { if (e.matches) regle(false); });
    addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('menu-ouvert')) { burger.click(); burger.focus(); } });
  }

  /* --- menus déroulants (Les 4 piliers, Nos contenus, À propos) : s'ouvrent au clic, un seul à la fois,
     se ferment dehors ou par Échap --- */
  const boutons = $$('.menu-bouton');
  /* sur mobile, le menu est un accordéon : la rubrique de la page en cours est ouverte, les autres repliées */
  const mobile = matchMedia('(max-width: 900px)');
  const depart = () => boutons.forEach(b => b.setAttribute('aria-expanded', mobile.matches && b.hasAttribute('data-actif')));
  depart(); mobile.addEventListener('change', depart);
  boutons.forEach(b => {
    /* sur bureau seulement : en accordéon, une rubrique reste ouverte tant qu'on ne la replie pas */
    const ferme = () => { if (!mobile.matches) b.setAttribute('aria-expanded', 'false'); };
    b.addEventListener('click', e => {
      e.stopPropagation();
      const ouvre = b.getAttribute('aria-expanded') !== 'true';
      boutons.forEach(x => x !== b && x.setAttribute('aria-expanded', 'false'));
      b.setAttribute('aria-expanded', ouvre);
    });
    document.addEventListener('click', e => { if (!b.parentNode.contains(e.target)) ferme(); });
    b.parentNode.addEventListener('keydown', e => { if (e.key === 'Escape' && !mobile.matches && b.getAttribute('aria-expanded') === 'true') { e.stopPropagation(); ferme(); b.focus(); } });
    b.parentNode.addEventListener('focusout', e => { if (!b.parentNode.contains(e.relatedTarget)) ferme(); });
  });

  /* --- formulaires de prototype : rien ne part --- */
  $$('form[data-proto]').forEach(form => form.addEventListener('submit', e => {
    e.preventDefault();
    const msg = $('.form-msg', form);
    const invalide = $$('input,textarea', form).find(c => !c.checkValidity());
    if (invalide) { if (msg) msg.textContent = 'Il manque un champ, ou l\'email n\'est pas valide.'; invalide.focus(); return; }
    form.classList.remove('envoye'); void form.offsetWidth; form.classList.add('envoye');
    if (msg) msg.textContent = form.dataset.proto + ' (Prototype : rien n\'a été envoyé.)';
  }));

  /* --- mobile : le sommaire d'une tête de page devient une rangée de puces qui reste sous l'en-tête --- */
  const som = $('.g-tete .g-sommaire, .ct-tete .g-sommaire');
  if (som && $$('a[href^="#"]', som).length > 1) {
    const tete = som.closest('section'), barre = document.createElement('nav');
    barre.className = 'puces-barre'; barre.setAttribute('aria-label', 'Sections de la page');
    const liens = $$('a[href^="#"]', som).map(a => {
      const l = document.createElement('a'); l.href = a.getAttribute('href'); l.textContent = ($('span', a) || a).textContent; barre.append(l); return l;
    });
    tete.after(barre); document.documentElement.classList.add('a-puces');
    if ('IntersectionObserver' in window) {
      const cibles = liens.map(l => document.getElementById(l.hash.slice(1))).filter(Boolean);
      const io = new IntersectionObserver(es => es.forEach(e => {
        if (!e.isIntersecting) return;
        liens.forEach(l => { const ici = l.hash === '#' + e.target.id; l.toggleAttribute('aria-current', ici); if (ici && barre.offsetParent) barre.scrollTo({ left: l.offsetLeft - 16, behavior: calme ? 'auto' : 'smooth' }); });
      }), { rootMargin: '-25% 0px -65% 0px' });
      cibles.forEach(c => io.observe(c));
    }
  }

  /* --- mobile : une longue liste du catalogue montre 4 lignes, le reste se déplie --- */
  $$('.ct-liste:not(.ct-liste-10)').forEach(ul => {
    const n = ul.children.length; if (n <= 5) return;
    const b = document.createElement('button'); b.type = 'button'; b.className = 'ct-plus'; b.textContent = `Tout voir (${n})`;
    ul.classList.add('replie'); ul.after(b);
    b.addEventListener('click', () => { ul.classList.remove('replie'); b.remove(); const li = ul.children[4]; const a = li && $('a', li); if (a) a.focus({ preventScroll: true }); });
  });

  /* --- Notre histoire : sur téléphone, la liste des projets est un menu déroulant --- */
  const choix = $('.her-choix');
  if (choix) {
    const tel = matchMedia('(max-width: 640px)');
    const pose = () => { choix.open = !tel.matches; };
    pose(); tel.addEventListener('change', pose);
  }

  /* --- apparitions --- */
  const vus = $$('.reveal,.glisse');
  if (calme || !('IntersectionObserver' in window)) vus.forEach(el => el.classList.add('vu'));
  else {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('vu'); io.unobserve(e.target); } }),
      { rootMargin: '0px 0px -10% 0px', threshold: 0.08 });
    vus.forEach(el => io.observe(el));
  }

  /* --- défilement : barre de lecture, nav pleine, et --p sur chaque [data-p] (0 → 1 en traversant l'écran) --- */
  const barre = $('.progression'), suivis = $$('[data-p]');
  const traverse = (el) => { const r = el.getBoundingClientRect(), h = innerHeight; return borne((h * 0.9 - r.top) / (h * 0.55 + r.height * 0.5)); };
  /* un schéma de Comprendre se dessine une fois, tout seul (0 → 1 en 1,1 s), dès qu'il est bien entré à l'écran :
     plus lié au défilement, pour ne jamais rester à moitié dessiné */
  const UNE_FOIS = '.pb-visu, .pb-courbe';  /* les schémas de Comprendre ; les rails (accueil, piliers, plan) suivent le défilement */
  suivis.forEach(el => { if (el.matches(UNE_FOIS)) el.style.setProperty('--p', '0'); });
  const joue = (el) => {
    el._joue = true;
    if (calme) { el.style.setProperty('--p', '1'); el.classList.add('plein'); return; }
    const t0 = performance.now(), duree = 1100;
    const pas = (t) => {
      const x = Math.min(1, (t - t0) / duree), p = 1 - Math.pow(1 - x, 3);
      el.style.setProperty('--p', p.toFixed(3));
      if (x < 1) requestAnimationFrame(pas); else el.classList.add('plein');
    };
    requestAnimationFrame(pas);
  };
  let attente = false;
  const maj = () => {
    attente = false;
    const doc = document.documentElement, y = scrollY;
    if (barre) barre.style.setProperty('--lecture', borne(y / Math.max(1, doc.scrollHeight - innerHeight)));
    if (nav) nav.classList.toggle('pleine', y > 40);
    suivis.forEach(el => {
      if (el.matches(UNE_FOIS)) { if (!el._joue && (calme || traverse(el) > 0.28)) joue(el); return; }
      const p = calme ? 1 : traverse(el); el.style.setProperty('--p', p.toFixed(3)); el.classList.toggle('plein', p > 0.98);
    });
    document.dispatchEvent(new CustomEvent('db:defile'));
  };
  const demande = () => { if (!attente) { attente = true; requestAnimationFrame(maj); } };
  addEventListener('scroll', demande, { passive: true });
  addEventListener('resize', demande);
  maj();
})();
