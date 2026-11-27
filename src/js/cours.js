/* Découvre Bitcoin · les cours fondamentaux : progression dans le navigateur (localStorage, sans compte) et quiz.
   Clé : db-cours-<id> = {"fait": [chapterId…]}. Sans JS ou sans stockage, tout se lit quand même. */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const porteur = $('[data-cours]');
  if (!porteur) return;
  const cle = 'db-cours-' + porteur.dataset.cours;
  const lit = () => { try { const v = JSON.parse(localStorage.getItem(cle) || '{}'); return Array.isArray(v.fait) ? v : { fait: [] }; } catch (e) { return { fait: [] }; } };
  const ecrit = (v) => { try { localStorage.setItem(cle, JSON.stringify(v)); } catch (e) { /* stockage bloqué : tant pis */ } };
  const marque = () => {
    const fait = new Set(lit().fait);
    $$('li[data-ch]').forEach(li => li.classList.toggle('fait', fait.has(li.dataset.ch)));
    return fait;
  };

  /* page du cours : chapitres faits, et « Reprendre » si on a commencé */
  const fait = marque();
  const suivi = $('[data-suivi]');
  if (suivi && fait.size) {
    const total = +porteur.dataset.total;
    suivi.hidden = false;
    suivi.textContent = `Ta progression : ${Math.min(fait.size, total)} chapitre${fait.size > 1 ? 's' : ''} sur ${total} terminé${fait.size > 1 ? 's' : ''} (dans ce navigateur)`;
    const premier = $$('li[data-ch]').find(li => !fait.has(li.dataset.ch));
    const btn = $('[data-reprendre]');
    if (btn && premier) { btn.href = $('a', premier).href; $('span', btn).textContent = 'Reprendre le cours'; }
  }

  /* page d'un chapitre : « Chapitre terminé » */
  const ch = porteur.dataset.ch, bouton = $('[data-fini]');
  if (ch && bouton) {
    const maj = () => bouton.setAttribute('aria-pressed', lit().fait.includes(ch));
    maj();
    bouton.addEventListener('click', () => {
      const v = lit(), i = v.fait.indexOf(ch);
      if (i < 0) v.fait.push(ch); else v.fait.splice(i, 1);
      ecrit(v); maj(); marque();
    });
  }

  /* les vidéos : l'iframe (youtube-nocookie, ou PeerTube de Plan ₿ Academy) ne se charge qu'au clic ;
     sans JS, le lien ouvre la vidéo sur sa plateforme */
  $$('.ch-yt').forEach(bloc => $('.ch-play', bloc).addEventListener('click', ev => {
    ev.preventDefault();
    const f = document.createElement('iframe');
    f.src = bloc.dataset.peertube
      ? 'https://peertube.planb.academy/videos/embed/' + encodeURIComponent(bloc.dataset.peertube) + '?autoplay=1&warningTitle=0'
      : 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(bloc.dataset.youtube) + '?autoplay=1&rel=0';
    f.title = 'Vidéo du chapitre';
    f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    bloc.replaceChildren(f);
    f.focus();
  }));

  /* le quiz : jusqu'à 5 questions tirées au hasard, réponses mélangées, l'explication après chaque réponse */
  const zone = $('[data-quiz]');
  if (!zone) return;
  let toutes = [];
  try { toutes = JSON.parse($('.ch-quiz-data', zone).textContent); } catch (e) { return; }
  const corps = $('.ch-quiz-corps', zone), pos = $('[data-q-pos]', zone);
  const melange = (a) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const el = (tag, attrs = {}, txt) => { const n = document.createElement(tag); Object.assign(n, attrs); if (txt != null) n.textContent = txt; return n; };
  let serie, k, bons;
  const demarre = () => { serie = melange(toutes).slice(0, 5); k = 0; bons = 0; montre(); };
  const montre = () => {
    corps.replaceChildren();
    if (k >= serie.length) {
      pos.textContent = 'Résultat';
      corps.append(el('p', { className: 'ch-quiz-score' }, `${bons} sur ${serie.length}`),
        el('p', {}, bons === serie.length ? 'Tout juste.' : 'Relis le chapitre et retente ta chance quand tu veux.'));
      const bas = el('div', { className: 'ch-quiz-bas' });
      const r = el('button', { type: 'button', className: 'btn btn-s' }, 'Recommencer le quiz');
      r.addEventListener('click', () => { demarre(); $('button', corps)?.focus(); });
      bas.append(r); corps.append(bas);
      return;
    }
    const q = serie[k];
    pos.textContent = `Question ${k + 1} sur ${serie.length}`;
    const h = el('h2', {}, q.q);
    const choix = el('div', { className: 'ch-quiz-choix', role: 'group' });
    choix.setAttribute('aria-label', 'Réponses');
    melange([q.a, ...q.f]).forEach(rep => {
      const b = el('button', { type: 'button' }, rep);
      b.addEventListener('click', () => {
        const juste = rep === q.a; if (juste) bons++;
        $$('button', choix).forEach(x => { x.disabled = true; if (x.textContent === q.a) x.classList.add('juste'); });
        if (!juste) b.classList.add('faux');
        const x = el('div', { className: 'ch-quiz-x' });
        x.append(el('b', {}, juste ? 'Bonne réponse' : 'Pas tout à fait'), document.createTextNode(q.x || ''));
        const bas = el('div', { className: 'ch-quiz-bas' });
        const s = el('button', { type: 'button', className: 'btn btn-s' }, k + 1 < serie.length ? 'Question suivante' : 'Voir le résultat');
        s.addEventListener('click', () => { k++; montre(); });
        bas.append(s); corps.append(x, bas); s.focus();
      });
      choix.append(b);
    });
    corps.append(h, choix);
  };
  demarre();
})();
