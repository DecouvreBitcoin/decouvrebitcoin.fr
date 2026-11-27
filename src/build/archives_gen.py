"""Les archives, par catégorie (Rogzy 22/11) : /archives/ (le sommaire) puis une page par type,
/archives/articles/, /archives/podcasts/, /archives/videos/. Les pages de projet (Notre histoire) y renvoient.

Sources (dossier donnees/archives/) :
- articles.json : les 42 articles de l'ancien site (date, titre, adresse d'origine, thème) ;
- flux-principal.xml, flux-replay.xml : les deux flux RSS publics des podcasts (anchor.fm), relevés le 23/11/2026 ;
- conferences.json : les interventions filmées de Rogzy (conférences, tables rondes), reprises de rogzy.org le 27/11/2026 ;
- <liste>.json : les listes publiques de la chaîne YouTube, relevées le 23/11/2026 (yt-dlp --flat-playlist, titres en français).
  Une vidéo masquée par YouTube n'a pas de titre : elle n'est pas listée. La liste « Tutoriels » ne se relève pas (erreur YouTube).
Les cours en vidéo ne sont pas ici : ils vivent dans /cours/.
Même composant de liste partout (.ar-item) ; archives.js filtre et cherche. Sans JS : la liste complète.
"""
import html
import json
import re
import urllib.parse
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

from commun import DONNEES, FLECHE, e

SRC = DONNEES / 'archives'
MOIS = ['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.']
THEMES = [('salvador', 'Salvador et voyages'), ('lightning', 'Lightning'), ('noeuds', 'Nœuds'), ('minage', 'Minage'),
          ('liberte', 'Vie privée et liberté'), ('reflexions', 'Réflexions'), ('actu', 'Annonces et actus')]
PODCASTS = [('ligne-orange', 'La Ligne Orange', 'LO'), ('entonnoir', "L'Entonnoir du Bitcoin", 'EDB')]
SERIES = [('interviews', 'Interviews', 'interviews'), ('faq', 'FAQ', 'faq'), ('aventure', 'Notre aventure', 'aventure'),
          ('serieux', 'Sujets sérieux', 'serieux'), ('maxi', 'Bitcoin MAXI', 'maxi'), ('librairie', 'La Librairie Bitcoin', 'librairie'),
          ('monnaie', 'Ré-inventons la monnaie', 'monnaie'), ('fiscalite', 'Fiscalité 2021', 'fiscalite'),
          ('recap', '5 min Recap', 'recap'), ('vlog', 'Vlog', 'vlog')]
# les liens d'écoute : dépôt de contenu, resources/podcasts/decouvrebitcoin*/podcast.yml
ECOUTE = [('Le podcast sur Fountain', 'https://fountain.fm/show/igUS9EHCOv0I1pGgDuWC'),
          ('Sur Apple Podcasts', 'https://podcasts.apple.com/fr/podcast/d%C3%A9couvrebitcoin/id1588897400'),
          ('Les replays sur Apple Podcasts', 'https://podcasts.apple.com/fr/podcast/decouvrebitcoin-replay/id1693844092')]


def _duree(s):
    m = round((s or 0) / 60)
    if m < 60: return f'{max(m, 1)} min'
    return f'{m // 60} h {m % 60:02d}'


def _liste(groupes):
    """groupes = [(clé, nom, fichier)] → [(clé, nom, [vidéos])], une vidéo ne sort qu'une fois (sa première liste)."""
    vus, out = set(), []
    for cle, nom, f in groupes:
        vs = []
        for x in json.loads((SRC / f'{f}.json').read_text())['entries']:
            if not x or not x.get('title') or x['id'] in vus: continue
            vus.add(x['id'])
            vs.append(x)
        out.append((cle, nom, vs))
    return out


LIBRAIRIE = [('textes', 'Textes', '/la-librairie/articles/'), ('bitcoiners', 'Bitcoiners', '/la-librairie/bitcoiners/')]


def _textes():
    """Les pages rapatriées de l'ancien site (archives/extrait.py) : chemin d'origine → {titre, html, auteurs…}."""
    d = SRC / 'textes'
    xs = {x['chemin']: x for x in (json.loads(f.read_text()) for f in sorted(d.glob('*.json')))} if d.exists() else {}
    return {c: x for c, x in xs.items() if c not in RETIRES}


# pages de l'ancien site qu'on ne rapatrie pas : Univers Bitcoin = une ligne et un quiz mort (Rogzy 27/11)
RETIRES = {'/la-librairie/bitcoiners/univers-bitcoin/'}


def _chemin(url):
    return url.replace('https://decouvrebitcoin.fr', '')


def librairie():
    """Les 9 pages de la librairie de l'ancien site : date d'après archives-analyse.md, titre d'après la page rapatriée."""
    t = _textes()
    lignes = re.findall(r'^\| `(/la-librairie/[^`]+)` \| (.*?) \| (\d{4}-\d\d-\d\d) \|', (SRC / 'archives-analyse.md').read_text(), re.M)
    out = []
    for chemin, titre, date in lignes:
        if chemin not in t: continue
        titre = re.sub(r'^Article - |\s*-\s*$', '', titre).strip()
        cle, nom = next((c, n) for c, n, pre in LIBRAIRIE if chemin.startswith(pre))
        out.append({'chemin': chemin, 'titre': e(titre), 'date': date, 'theme': cle, 'nom': nom})
    return sorted(out, key=lambda x: x['date'], reverse=True)


def articles():
    return json.loads((SRC / 'articles.json').read_text())


EMISSIONS = [('ligne-orange', 'La Ligne Orange', r'ligne orange'), ('entonnoir', "L'Entonnoir du Bitcoin", r'entonnoir|EDB'),
             ('spacekek', 'SpaceKek', r'space ?kek'), ('checksum', 'Checksum', r'checksum'), ('lectures', 'Lectures audio', r'audiobo'),
             ('autres', 'Interviews et cours', r'')]


def podcasts():
    """Les épisodes des deux flux publics (flux-principal.xml, flux-replay.xml : anchor.fm, relevés le 23/11/2026),
    du plus récent au plus ancien : un lien par épisode (sa page Spotify), sa date, son émission d'après le titre."""
    vus, eps = set(), []
    for f in ('principal', 'replay'):
        for i in ET.parse(SRC / f'flux-{f}.xml').getroot().find('channel').findall('item'):
            t = ' '.join(i.findtext('title').split())
            if t.lower() in vus: continue
            vus.add(t.lower())
            cle, nom = next((c, n) for c, n, r in EMISSIONS if re.search(r, t, re.I))
            eps.append({'titre': t, 'url': i.findtext('link'), 'date': parsedate_to_datetime(i.findtext('pubDate')), 'cle': cle, 'nom': nom})
    eps.sort(key=lambda x: x['date'], reverse=True)
    return eps


def _yt_podcasts():
    return {x['id'] for _, _, vs in _liste(PODCASTS) for x in vs}


def videos():
    # un épisode de podcast rangé aussi dans une série reste côté podcasts
    pris = _yt_podcasts()
    return [(c, n, [x for x in vs if x['id'] not in pris]) for c, n, vs in _liste(SERIES)]


def conferences():
    xs = json.loads((SRC / 'conferences.json').read_text(encoding='utf-8'))['talks']
    return sorted(xs, key=lambda x: x['date'], reverse=True)


FORMATS = [('talk', 'Conférences'), ('panel', 'Tables rondes')]
UN_FORMAT = {'talk': 'conférence', 'panel': 'table ronde'}


def chiffres():
    return {'articles': len(articles()), 'librairie': len(librairie()), 'podcasts': len(podcasts()), 'videos': sum(len(v) for _, _, v in videos()),
            'conferences': len(conferences())}


CATS = [('articles', 'Articles', 'article', 'articles'), ('podcasts', 'Podcasts', 'épisode', 'épisodes'), ('videos', 'Vidéos', 'vidéo', 'vidéos'),
        ('conferences', 'Conférences', 'intervention', 'interventions'),
        ('librairie', 'Librairie', 'texte', 'textes')]


def _cats(courant):
    n = chiffres()
    return ('<nav class="ar-cats" aria-label="Les catégories d\'archives">'
            + ''.join(f'<a href="@P@archives/{c}/"{" aria-current=\"page\"" if c == courant else ""}>{nom} <small>{n[c]}</small></a>' for c, nom, _, _ in CATS if n[c])
            + '</nav>')


def _tete(tag, mots, lead, courant=None):
    h1 = ' '.join(f'<span class="mot"><span>{m}</span></span>' for m in mots)
    return f'''<section class="g-tete sombre grain" aria-labelledby="t-ar">
  <span class="hero-fil" aria-hidden="true"></span>
  <div class="w">
    @ARIANE@
    <span class="tag g-tete-tag">{tag}</span>
    <div class="cadre g-tete-cadre sans-carres">
      <h1 id="t-ar" class="titre h-xl">{h1}</h1>
    </div>
    <div class="g-tete-bas">
      <p class="lead">{lead}</p>
    </div>
    {_cats(courant) if courant else ""}
  </div>
</section>'''


def _outils(cherche, filtres, sing, plur, label):
    b = '<button type="button" data-f="" aria-pressed="true">Tout</button>' + ''.join(
        f'<button type="button" data-f="{c}" aria-pressed="false">{e(n)}</button>' for c, n in filtres)
    return f'''<div class="ar-outils reveal">
      <label class="ar-cherche"><span class="sr">Chercher</span><input type="search" placeholder="{e(cherche)}" autocomplete="off"></label>
      <div class="ar-filtres" role="group" aria-label="{label}">{b}</div>
      <p class="ar-compte gris" aria-live="polite" data-un="{sing}" data-plusieurs="{plur}"></p>
    </div>'''


def _corps(tete, outils, items, avant=''):
    return f'''{tete}

<section class="p-section grain" aria-labelledby="t-liste">
  <div class="w">
    <h2 id="t-liste" class="sr">La liste</h2>
    {avant}
    {outils}
    <ol class="ar-liste">
        {items}
    </ol>
  </div>
</section>'''


def _video(x, cle, nom, verbe):
    return (f'<li class="ar-item" data-theme="{cle}"><a href="https://www.youtube.com/watch?v={x["id"]}" rel="noopener">'
            f'<time>{_duree(x.get("duration"))}</time><b>{e(x["title"].replace("\'\'", "\'"))}</b>'
            f'<span class="ar-theme">{e(nom)}</span><em>{verbe} ↗</em></a></li>')


def _meta(chemin, titre, desc, ariane, js=("archives.js",)):
    return {"path": chemin, "title": f"{titre} · Découvre Bitcoin", "desc": desc, "classe": "page-ar", "js": list(js),
            "ariane": [["Accueil", ""]] + ariane}


def _mois(date):
    an, mo, _ = date.split('-')
    return f'{MOIS[int(mo) - 1]} {an}'


def _item(chemin, url_ancienne, date, titre, theme, nom, textes):
    """Une ligne de liste : vers notre page si le texte est rapatrié, sinon vers l'adresse d'origine."""
    href = '@P@' + chemin.lstrip('/') if chemin in textes else url_ancienne
    return (f'<li class="ar-item" data-theme="{theme}"><a href="{href}"{"" if chemin in textes else " rel=\"noopener\""}><time datetime="{date}">{_mois(date)}</time>'
            f'<b>{titre}</b><span class="ar-theme">{e(nom)}</span><em>Lire l\'archive {"→" if chemin in textes else "↗"}</em></a></li>')


def _page_texte(x, titre, date, cat, cat_nom, nom_theme, connus):
    """Un ancien texte, à son adresse d'origine. Le texte est celui de l'ancien site, sans retouche."""
    corps = x['html']
    # un lien vers un autre texte rapatrié reste chez nous
    corps = re.sub(r'href="https?://(?:www\.)?decouvrebitcoin\.fr(/[^"#?]*)', lambda m: f'href="@P@{m.group(1).lstrip("/")}' if m.group(1) in connus else m.group(0), corps)
    net = lambda t: re.sub(r'\W+', '', html.unescape(t)).lower()
    if x['titre'] and net(x['titre']) != net(titre) and net(titre) not in net(x['titre']):
        corps = f'<h2>{e(x["titre"])}</h2>\n' + corps
    par = f'<p class="gris">Par {e(", ".join(a.split(" · ")[0] for a in x["auteurs"]))}.</p>' if x['auteurs'] else ''
    chemin = urllib.parse.unquote(x['chemin'].lstrip('/'))
    clair = html.unescape(titre)
    meta = {"path": chemin, "title": f"{clair} · Archives · Découvre Bitcoin",
            "desc": f"{clair} : un texte de l'ancien site Découvre Bitcoin, publié en {_mois(date)}, gardé en archive.", "classe": "page-ar page-ar-texte",
            "ariane": [["Accueil", ""], ["Les archives", "archives/"], [cat_nom, f"archives/{cat}/"], [clair, None]]}
    return meta, f'''<section class="g-tete sombre grain" aria-labelledby="t-ar">
  <span class="hero-fil" aria-hidden="true"></span>
  <div class="w">
    @ARIANE@
    <span class="tag g-tete-tag">Archive · {e(nom_theme)} · {_mois(date)}</span>
    <h1 id="t-ar" class="titre h-l ar-titre">{titre}</h1>
    <div class="g-tete-bas">
      <p class="lead">Un texte de l'ancien site, gardé tel qu'il a été publié. Il est daté : certains outils ont changé depuis.</p>
      {par}
    </div>
  </div>
</section>

<section class="p-section grain">
  <div class="w">
    <article class="ch-texte ar-texte">
{corps}
    </article>
    <p class="ar-retour"><a href="@P@archives/{cat}/">← {e(cat_nom)} en archive</a></p>
  </div>
</section>'''


def pages():
    n = chiffres()
    arts, pods, vids = articles(), podcasts(), videos()
    noms = dict(THEMES)

    # le sommaire
    portes = [('articles', 'Les articles', "Les textes de l'ancien site, de 2021 à 2023 : le Salvador, Lightning, les nœuds, le minage."),
              ('podcasts', 'Les podcasts', "La Ligne Orange, L'Entonnoir du Bitcoin, SpaceKek, Checksum : un lien par épisode."),
              ('videos', 'Les vidéos', 'Interviews, FAQ, bilans, vlogs : les séries de la chaîne YouTube, hors cours.'),
              ('conferences', 'Les conférences', "Sur scène : Surfin' Bitcoin, Adopting Bitcoin, BTC Prague, Plan ₿ Forum, en vidéo."),
              ('librairie', 'La librairie', 'Les textes fondateurs traduits et les portraits de bitcoiners.')]
    portes = [x for x in portes if n[x[0]]]
    unites = {c: p for c, _, _, p in CATS}
    cartes = ''.join(
        f'<li><a class="ar-porte glisse" href="@P@archives/{c}/"><b class="titre">{n[c]}</b><span class="tag">{unites[c]}</span>'
        f'<strong class="titre">{e(t)}</strong><p>{e(d)}</p>{FLECHE}</a></li>' for c, t, d in portes)
    yield (_meta('archives/', 'Les archives : articles, podcasts et vidéos',
                 "Ce que Découvre Bitcoin a publié avant sa refonte, rangé par type : les articles de l'ancien site, les podcasts, les vidéos de la chaîne.",
                 [["Les archives", None]], js=()),
           _tete(f'{n["articles"]} articles · {n["podcasts"]} épisodes · {n["videos"]} vidéos · {n["conferences"]} conférences',
                 ['Les', 'archives.'],
                 'Ce que Découvre Bitcoin a publié avant sa refonte, rangé par type. Tout est daté : certains outils ont changé depuis. '
                 'Pour apprendre aujourd\'hui, passe par les guides.')
           + f'''

<section class="p-section grain" aria-labelledby="t-cat">
  <div class="w">
    <h2 id="t-cat" class="sr">Les catégories</h2>
    <ul class="ar-portes reveal">{cartes}</ul>
  </div>
</section>''')

    # les articles
    textes = _textes()
    connus = set(textes)
    its = [_item(_chemin(a['url']), a['url'], a['date'], a['titre'], a['theme'], noms[a['theme']], textes) for a in arts]
    yield (_meta('archives/articles/', 'Les archives : les anciens articles',
                 "Les anciens articles de Découvre Bitcoin (2021-2023), archivés à leur adresse d'origine : le Salvador, Lightning, les nœuds, le minage, la vie privée.",
                 [["Les archives", "archives/"], ["Les articles", None]]),
           _corps(_tete(f'{n["articles"]} articles · 2021 – 2023 · archivés', ['Les', 'articles.'],
                        "Les articles de l'ancien site, gardés à leur adresse d'origine. Ils sont datés : certains outils ont changé depuis.", 'articles'),
                  _outils('Chercher : Lightning, Salvador, nœud…', THEMES, 'article', 'articles', 'Filtrer par thème'),
                  '\n        '.join(its)))

    # les podcasts
    its = [f'<li class="ar-item" data-theme="{x["cle"]}"><a href="{e(x["url"])}" rel="noopener"><time datetime="{x["date"]:%Y-%m-%d}">{MOIS[x["date"].month - 1]} {x["date"].year}</time>'
           f'<b>{e(x["titre"])}</b><span class="ar-theme">{e(x["nom"])}</span><em>Écouter ↗</em></a></li>' for x in pods]
    emissions = [(c, nom) for c, nom, _ in EMISSIONS if any(x['cle'] == c for x in pods)]
    ans = sorted({x['date'].year for x in pods})
    ecoute = ('<div class="ar-ecoute reveal">' + ''.join(f'<a class="btn btn-s" href="{u}" rel="noopener"><span>{e(t)}</span>{FLECHE}</a>' for t, u in ECOUTE) + '</div>')
    yield (_meta('archives/podcasts/', 'Les archives : les podcasts',
                 "Tous les épisodes des podcasts de Découvre Bitcoin, un lien par épisode : La Ligne Orange, L'Entonnoir du Bitcoin, SpaceKek, Checksum.",
                 [["Les archives", "archives/"], ["Les podcasts", None]]),
           _corps(_tete(f'{n["podcasts"]} épisodes · {ans[0]} – {ans[-1]}', ['Les', 'podcasts.'],
                        "La Ligne Orange, les interviews. L'Entonnoir du Bitcoin, l'hebdo du dimanche. SpaceKek, le live technique. Chaque épisode a son lien.", 'podcasts'),
                  _outils('Chercher : Lightning, minage, Salvador…', emissions, 'épisode', 'épisodes', 'Filtrer par émission'),
                  '\n        '.join(its), ecoute))

    # les vidéos
    its = [_video(x, c, nom, 'Voir') for c, nom, vs in vids for x in vs]
    yield (_meta('archives/videos/', 'Les archives : les vidéos',
                 "Les vidéos de la chaîne Découvre Bitcoin, hors cours : interviews, FAQ, bilans, vlogs, par série.",
                 [["Les archives", "archives/"], ["Les vidéos", None]]),
           _corps(_tete(f'{n["videos"]} vidéos · {len([1 for _, _, v in vids if v])} séries', ['Les', 'vidéos.'],
                        'Les séries de la chaîne YouTube, hors cours : interviews, FAQ, bilans, vlogs. Les cours en vidéo sont dans le catalogue.', 'videos'),
                  _outils('Chercher : Salvador, fiscalité, nœud…', [(c, nom) for c, nom, v in vids if v], 'vidéo', 'vidéos', 'Filtrer par série'),
                  '\n        '.join(its)))

    # les conférences
    cs = conferences()
    def _date(d):
        return _mois(d + '-01') if len(d) == 7 else d
    its = [f'<li class="ar-item" data-theme="{x["kind"]}"><a href="{e(x["url"])}" rel="noopener"><time datetime="{x["date"]}">{_date(x["date"])}</time>'
           f'<b>{e(x["title"])}</b><span class="ar-theme">{e(x["where"])} · {UN_FORMAT[x["kind"]]} · {x["lang"]}</span><em>Voir ↗</em></a></li>' for x in cs]
    ans = sorted({x['date'][:4] for x in cs})
    yield (_meta('archives/conferences/', 'Les archives : les conférences',
                 "Les interventions filmées de Rogzy pour Découvre Bitcoin et Plan ₿ : conférences et tables rondes, de Surfin' Bitcoin à San Salvador.",
                 [["Les archives", "archives/"], ["Les conférences", None]]),
           _corps(_tete(f'{n["conferences"]} interventions · {ans[0]} – {ans[-1]}', ['Les', 'conférences.'],
                        "Sur scène, en français, en anglais et en espagnol : Surfin' Bitcoin, Adopting Bitcoin, BTC Prague, Bitcoin Atlantis, Plan ₿ Forum. Chaque intervention a sa vidéo.", 'conferences'),
                  _outils('Chercher : Prague, éducation, Salvador…', FORMATS, 'intervention', 'interventions', 'Filtrer par format'),
                  '\n        '.join(its)))

    # la librairie
    lib = librairie()
    if lib:
        its = [_item(x['chemin'], '', x['date'], x['titre'], x['theme'], x['nom'], textes) for x in lib]
        yield (_meta('archives/librairie/', 'Les archives : la librairie',
                     "La librairie de l'ancien site Découvre Bitcoin : des textes fondateurs traduits (le White Paper, les manifestes) et des portraits de bitcoiners.",
                     [["Les archives", "archives/"], ["La librairie", None]]),
               _corps(_tete(f'{len(lib)} textes · 2021 – 2022', ['La', 'librairie.'],
                            "Les textes fondateurs traduits (le White Paper, les manifestes) et les portraits de bitcoiners de l'ancien site.", 'librairie'),
                      _outils('Chercher : manifeste, White Paper…', [(c, nom) for c, nom, _ in LIBRAIRIE], 'texte', 'textes', 'Filtrer par type'),
                      '\n        '.join(its)))

    # les textes eux-mêmes, à leur adresse d'origine
    for a in arts:
        x = textes.get(_chemin(a['url']))
        if x: yield _page_texte(x, a['titre'], a['date'], 'articles', 'Les articles', noms[a['theme']], connus)
    for l in lib:
        yield _page_texte(textes[l['chemin']], l['titre'], l['date'], 'librairie', 'La librairie', l['nom'], connus)
