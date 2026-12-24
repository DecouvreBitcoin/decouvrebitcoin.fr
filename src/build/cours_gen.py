#!/usr/bin/env python3
"""Contenus : /cours/, /tutos/, /ressources/ et les 3 cours fondamentaux hébergés (page du cours + une page par chapitre).

Source : l'extrait du dépôt de contenu `donnees/contenu/` (ou le dépôt complet, DB_CONTENU), plus `donnees/cours/catalogue-fr.json`
et `tutos-fr.json`. Les URL Plan ₿ Academy viennent de la table pba-links-fr.yml (via build.COURS / build.TUTOS), jamais inventées ;
les catégories suivent les routes du LMS (/fr/tutorials/<catégorie>, /fr/resources/<catégorie>).
Appelé par build.py : `pages()` rend une liste de (meta, corps) que build.py habille (tête, nav, pied) comme les fragments.
Les images (vignettes, images des chapitres, logos de tutos) sont réduites avec PIL dans dist/img/contenus/ et
dist/cours/<id>/img/ ; une image déjà réduite (dans .cache/) n'est pas refaite."""
import commun, compteurs
import json, re, shutil, sys
import yaml
import md

from commun import CACHE, CONTENU, DIST, FLECHE, GITHUB, e
RACINE = DIST
DONNEES = commun.DONNEES / 'cours'
GH = 'https://github.com/PlanB-Network/bitcoin-educational-content/tree/dev/'  # branche par défaut du dépôt : dev
PBA = 'https://planb.academy/fr/'
PEERTUBE = 'peertube.planb.academy'  # l'hôte du LMS (~/pba/lms/apps/academy/src/utils/misc.ts, PEERTUBE_HOST)
FONDAMENTAUX = ['btc101', 'btc102', 'scu101']  # Rogzy 20/11 : les trois pour débuter ; HIS 201 et LNP 201 restent au catalogue (PBA)
NIVEAUX = {'beginner': 'Débutant', 'intermediate': 'Intermédiaire', 'expert': 'Avancé', 'wizard': 'Expert'}

DEPOT_LIGNE = (f'<p class="ct-depot">{GITHUB}<span>Tout vient d’un dépôt ouvert : <a href="https://github.com/PlanB-Network/bitcoin-educational-content" rel="noopener">'
               'github.com/PlanB-Network/bitcoin-educational-content</a> · CC BY-SA 4.0</span></p>')

# ---------- images ----------
# tutos qu'on ne met pas en avant (voir le tri par likes plus bas)
PAS_EN_AVANT = {'wallet/coldcard-q'}

# Le site tutoie, Plan ₿ Academy vouvoie : l'objectif (goal) de ces cours est réécrit ici, au rendu, pour que la correction
# survive à la régénération du contenu (chaque lundi) et du catalogue (relecture du 20/12, point 4).
# cours : (texte de Plan ₿ Academy, texte du site). Si le texte d'origine change, le build le signale et garde l'original.
TUTOIEMENT = {
    'btc101': ('Découvrez les principes fondamentaux de Bitcoin, notamment sa valeur monétaire, les mineurs, les transactions et les portefeuilles.',
               'Découvre les principes fondamentaux de Bitcoin, notamment sa valeur monétaire, les mineurs, les transactions et les portefeuilles.'),
    'btc102': ('Découvrez comment acheter, sécuriser et gérer vos premiers bitcoins en toute autonomie.',
               'Découvre comment acheter, sécuriser et gérer tes premiers bitcoins en toute autonomie.'),
}

def but(cid, texte):
    """L'objectif d'un cours tel que le site l'affiche (TUTOIEMENT)."""
    if cid not in TUTOIEMENT: return texte
    avant, apres = TUTOIEMENT[cid]
    if texte.strip() == avant: return apres
    if texte.strip() != apres:
        print(f'  ! {cid} : l’objectif a changé chez Plan ₿ Academy, à retutoyer dans TUTOIEMENT (cours_gen.py) : {texte!r}', file=sys.stderr)
    return texte

def image_reduite(src, dest, largeur):
    """Réduit une image vers `dest` (webp, dans dist/) ; la réduction est gardée dans .cache/ (même chemin) et n'est refaite
    que si la source est plus récente. Rend (largeur, hauteur)."""
    from PIL import Image
    cache = CACHE / 'images' / dest.relative_to(DIST)
    cache.parent.mkdir(parents=True, exist_ok=True); dest.parent.mkdir(parents=True, exist_ok=True)
    if not (cache.exists() and cache.stat().st_mtime >= src.stat().st_mtime):
        with Image.open(src) as im:
            im.load()
            if im.mode not in ('RGB', 'RGBA'): im = im.convert('RGBA')
            if im.width > largeur: im = im.resize((largeur, round(im.height * largeur / im.width)), Image.LANCZOS)
            im.save(cache, 'WEBP', quality=72, method=6)
    shutil.copyfile(cache, dest)
    with Image.open(dest) as im: return im.size

# ---------- les cours fondamentaux : lecture du dépôt ----------
def lire_cours(cid):
    dossier = CONTENU / 'courses' / cid
    conf = yaml.safe_load((dossier / 'course.yml').read_text())
    brut = (dossier / 'fr.md').read_text()
    m = re.match(r'---\n(.*?)\n---\n', brut, re.S)
    tete = yaml.safe_load(m.group(1)); corps = brut[m.end():]
    intro, _, reste = corps.partition('\n+++\n')
    # découpe parties (#) et chapitres (##), en sautant les blocs de code
    parties, ch, dans_code = [], None, False
    for ligne in reste.split('\n'):
        if re.match(r'^\s*(```|~~~)', ligne): dans_code = not dans_code
        if not dans_code and re.match(r'^# (?!#)', ligne):
            parties.append({'titre': ligne[2:].strip(), 'chap': []}); ch = None; continue
        if not dans_code and re.match(r'^## (?!#)', ligne) and parties:
            ch = {'titre': ligne[3:].strip(), 'lignes': []}; parties[-1]['chap'].append(ch); continue
        if ch is not None: ch['lignes'].append(ligne)
    chapitres = []
    for pi, p in enumerate(parties):
        for ci, c in enumerate(p['chap']):
            txt = '\n'.join(c['lignes'])
            mid = re.search(r'<chapterId>([^<]+)</chapterId>', txt)
            vids = re.findall(r':::video id=([\w-]+):::', txt)
            special = next((k for k in ('isCourseReview', 'isCourseExam', 'isCourseConclusion') if f'<{k}>true' in txt), None)
            txt = re.sub(r'<(chapterId|partId|isCourseReview|isCourseExam|isCourseConclusion)>[^<]*</\1>', '', txt)
            txt = re.sub(r':::video id=([\w-]+):::', r'\n\n@@VIDEO \1@@\n\n', txt)
            c.update(id=mid.group(1) if mid else f'{pi}-{ci}', videos=vids, special=special, texte=txt,
                     partie=pi, num=f'{pi + 1}.{ci + 1}', n=len(chapitres) + 1)
            chapitres.append(c)
    # vidéos : course.yml relie l'id interne Plan ₿ Academy à un id par plateforme et par langue ; on ne prend QUE le français.
    # YouTube (fr) d'abord ; sinon PeerTube (fr), l'hôte du LMS (peertube.planb.academy) ; une vidéo dans une autre langue
    # n'est jamais montrée (bloc « bientôt »).
    yt, pt = {}, {}
    for v in conf.get('videos') or []:
        for x in v.get('youtube') or []:
            if isinstance(x, dict) and x.get('fr'):
                fr = str(x['fr']).strip()
                if re.fullmatch(r'[\w-]{11}', fr): yt[v['id']] = fr
                else: print(f'  ! {cid} : id YouTube invalide pour la vidéo {v["id"]} : {fr!r} (bloc d’attente)', file=sys.stderr)
        if v['id'] in yt: continue
        for x in v.get('peertube') or []:
            if isinstance(x, dict) and x.get('fr'):
                fr = str(x['fr']).strip()
                if re.fullmatch(r'[\w-]{16,40}', fr): pt[v['id']] = fr
                else: print(f'  ! {cid} : id PeerTube invalide pour la vidéo {v["id"]} : {fr!r} (bloc d’attente)', file=sys.stderr)
    # quiz
    quiz = {}
    for q in sorted((dossier / 'quizz').glob('*/question.yml')):
        fr = q.parent / 'fr.yml'
        if not fr.exists(): continue
        meta, t = yaml.safe_load(q.read_text()), yaml.safe_load(fr.read_text())
        if not t or not t.get('question') or not t.get('answer'): continue
        quiz.setdefault(meta.get('chapterId'), []).append({
            'q': str(t['question']).strip(), 'a': str(t['answer']).strip(),
            'f': [str(x).strip() for x in t.get('wrong_answers') or []], 'x': str(t.get('explanation') or '').strip()})
    titre_intro = re.search(r'^# (.+)$', intro, re.M)
    return {'id': cid, 'code': f'{cid[:3].upper()} {cid[3:]}', 'nom': tete['name'], 'but': but(cid, tete['goal']),
            'objectifs': tete.get('objectives') or [], 'intro_titre': titre_intro.group(1).strip() if titre_intro else '',
            'intro': re.sub(r'^# .+$', '', intro, count=1, flags=re.M).strip(),
            'niveau': NIVEAUX.get(conf.get('level'), conf.get('level', '')), 'heures': conf.get('hours'),
            'parties': parties, 'chapitres': chapitres, 'quiz': quiz, 'yt': yt, 'pt': pt, 'dossier': dossier}

# ---------- morceaux communs ----------
def tete_contenus(id_, tag, mots, lead, puces, depot=True, carres=True, sommaire=None):
    mots_html = ' '.join(f'<span class="mot"><span>{e(m)}</span></span>' for m in mots)
    return f'''<section class="g-tete sombre grain ct-tete" aria-labelledby="{id_}">
  <span class="hero-fil" aria-hidden="true"></span>
  <div class="w">
    <span class="tag g-tete-tag o">{tag}</span>
    <div class="cadre g-tete-cadre{'' if carres else ' sans-carres'}">
      {'<i></i><i></i><i></i><i></i>' if carres else ''}
      <h1 id="{id_}" class="titre h-xl">{mots_html}</h1>
    </div>
    <div class="ct-tete-bas{' ct-tete-som' if sommaire else ''}">
      <p class="lead">{lead}</p>
      {f'<ol class="g-sommaire hpi-sommaire ct-sommaire">{"".join(f"<li><a href=\"#{a}\"><b>{i + 1:02d}</b><span>{e(n)}</span></a></li>" for i, (a, n) in enumerate(sommaire))}</ol>' if sommaire else ''}
      {f'<ul class="ct-puces">{"".join(f"<li>{p}</li>" for p in puces)}</ul>' if puces else ''}
      {DEPOT_LIGNE if depot else ''}
    </div>
  </div>
</section>'''

def bandeau(courant):
    """Composant « Cours, tutos, ressources » en bas des 3 pages de contenus. Rogzy 21/11 : titre + phrase, rien d'autre
    (ni compteur, ni flèche, ni « tu es ici ») ; la page où l'on est = la carte sombre."""
    cartes = [('cours', 'cours/', 'Les cours', 'Le catalogue de nos cours sur Bitcoin.'),
              ('tutos', 'tutos/', 'Les tutos', 'Des guides et tutoriels pour tous les échanges et appareils.'),
              ('ressources', 'ressources/', 'Les ressources', 'Pour naviguer dans l’industrie en sécurité.')]
    h = []
    for cle, href, nom, txt in cartes:
        ici = cle == courant
        h.append(f'''      <a class="ct-bcarte{' sombre' if ici else ''}" href="@P@{href}"{' aria-current="page"' if ici else ''}>
        <b class="titre">{nom}</b>
        <span class="ct-bcarte-txt">{txt}</span>
      </a>''')
    # la page où l’on est en orange, les deux autres en noir (Rogzy 20/11)
    mots = [('cours', 'Cours,'), ('tutos', 'tutos,'), ('ressources', 'ressources.')]
    titre_bandeau = ' '.join(f'<span class="o">{m}</span>' if c == courant else m for c, m in mots)
    return f'''<section class="p-section ct-bandeau" aria-labelledby="t-bandeau">
  <div class="w">
    <span class="tag">D’autres contenus qui peuvent t’intéresser</span>
    <h2 id="t-bandeau" class="titre h-l ct-h2">{titre_bandeau}</h2>
    <div class="ct-bcartes">
{chr(10).join(h)}
    </div>
  </div>
</section>'''

def ld_page(nom, desc):
    return {"@context": "https://schema.org", "@type": "CollectionPage", "name": nom, "description": desc, "inLanguage": "fr-FR"}

# ---------- /cours/ ----------
THEMES = [('bitcoin', 'Bitcoin'), ('security', 'Sécurité'), ('mining', 'Minage'), ('social studies', 'Société et histoire'),
          ('business', 'Entreprise'), ('protocol', 'Protocole et code')]

def url_pba_cours(slug, COURS):
    if slug in COURS: return COURS[slug][1]
    print(f'  ! {slug} absent de pba-links-fr.yml : lien vers le catalogue Plan ₿ Academy', file=sys.stderr)
    return PBA + 'courses'

def fondamentaux():
    """Les 3 cours fondamentaux (lus dans le dépôt, vignettes réduites) : pour /cours/ et l'accueil."""
    fonds = []
    for cid in FONDAMENTAUX:
        c = lire_cours(cid)
        c['vign'] = image_reduite(c['dossier'] / 'assets' / 'thumbnail.webp', RACINE / 'img' / 'contenus' / f'{cid}.webp', 800)
        fonds.append(c)
    return fonds

def carte_cours_pba(cid, lien, auteur=None):
    """Composant « carte cours PBA » (Rogzy 21/11) : la carte des cours fondamentaux, pour un cours qui se suit sur
    Plan ₿ Academy. Vignette entière en haut (jamais recadrée), code + étiquette PBA, nom, objectif, méta, bouton.
    Tout est lu dans le dépôt de contenu (course.yml, fr.md, assets/thumbnail.webp)."""
    d = CONTENU / 'courses' / cid
    conf = yaml.safe_load((d / 'course.yml').read_text())
    tete = yaml.safe_load(re.match(r'---\n(.*?)\n---\n', (d / 'fr.md').read_text(), re.S).group(1))
    lv, hv = image_reduite(d / 'assets' / 'thumbnail.webp', RACINE / 'img' / 'contenus' / f'{cid}.webp', 800)
    code = re.sub(r'([a-z]+)(\d+)', lambda m: m.group(1).upper() + ' ' + m.group(2), cid)
    par = f'Par {e(auteur)} · ' if auteur else ''
    return f'''<article class="ct-fcarte ct-fcarte-pba">
  <a href="{lien}" class="ct-fcarte-img" rel="noopener" tabindex="-1" aria-hidden="true"><img src="@P@img/contenus/{cid}.webp" alt="" width="{lv}" height="{hv}" loading="lazy"></a>
  <div class="ct-fcarte-corps">
    <p class="ct-code">{e(code)} <span class="ct-tag-pba">Plan ₿ Academy</span></p>
    <h3 class="titre"><a href="{lien}" rel="noopener">{e(tete['name'])}</a></h3>
    <p class="ct-fcarte-but">{e(but(cid, tete['goal']))}.</p>
    <p class="ct-meta">{par}{conf['hours']} h · gratuit</p>
    <a class="btn btn-s" href="{lien}" rel="noopener"><span>Suivre le cours</span>{FLECHE}</a>
  </div>
</article>'''

def cartes_fondamentaux(fonds):
    cartes = []
    for c in fonds:
        cartes.append(f'''      <li class="ct-fcarte">
        <a href="@P@cours/{c['id']}/" class="ct-fcarte-img" tabindex="-1" aria-hidden="true"><img src="@P@img/contenus/{c['id']}.webp" alt="" width="{c['vign'][0]}" height="{c['vign'][1]}" loading="lazy"></a>
        <div class="ct-fcarte-corps">
          <p class="ct-code">{e(c['code'])} <span class="ct-tag-ici">Ici</span></p>
          <h3 class="titre"><a href="@P@cours/{c['id']}/">{e(c['nom'])}</a></h3>
          <p class="ct-fcarte-but">{e(c['but'])}</p>
          <p class="ct-meta">{c['heures']} h · gratuit · sans compte</p>
          <a class="btn btn-s" href="@P@cours/{c['id']}/"><span>Commencer</span>{FLECHE}</a>
        </div>
      </li>''')
    return cartes

def page_catalogue(cat, fonds, COURS):
    cours = cat['cours']; n = len(cours)
    cartes = cartes_fondamentaux(fonds)
    blocs = []
    for cle, nom in THEMES:
        lot = sorted((x for x in cours if x['theme'] == cle), key=lambda x: x['slug'])
        lignes = []
        for x in lot:
            ici = x['slug'] in FONDAMENTAUX
            href = f'@P@cours/{x["slug"]}/' if ici else url_pba_cours(x['slug'], COURS)
            tag = '<span class="ct-tag-ici">Ici</span>' if ici else '<span class="ct-tag-pba">PBA</span>'
            lignes.append(f'''        <li class="ct-ligne">
          <a class="ct-lien" href="{e(href)}"{'' if ici else ' rel="noopener"'}><span class="ct-code">{e(x['code'])}</span><span class="ct-txt"><b>{e(x['titre'])}</b><small>{e(x['but'])}</small></span><span class="ct-h">{x['heures']} h</span>{tag}</a>
          <a class="ct-gh" href="{GH}courses/{x['slug']}" rel="noopener" aria-label="{e(x['code'])} sur GitHub">{GITHUB}</a>
          <span class="ct-fl" aria-hidden="true">{FLECHE}</span>
        </li>''')
        blocs.append(f'''    <div class="ct-theme" id="cat-{cle.replace(' ', '-')}">
      <h3 class="ct-theme-t"><span class="titre">{nom}</span> <small>{len(lot)} cours</small></h3>
      <ul class="ct-liste">
{chr(10).join(lignes)}
      </ul>
    </div>''')
    assert sum(1 for x in cours if x['theme'] in dict(THEMES)) == n, 'un thème du catalogue n’est pas rangé'
    corps = f'''{tete_contenus('t-cours', 'Contenus · Les @NB_COURS@ cours', ['Nos', 'cours.'],
        # Rogzy 20/11 : vrai texte, plus de carrés ni de pastilles (le « tout est gratuit, open source » passe dans le texte)
        'Notre équipe a écrit et produit de nombreux cours pour couvrir un maximum d’aspects de Bitcoin. '
        'Tu trouveras ici le catalogue des @NB_COURS@ cours, tous gratuits et open source, à suivre depuis ce site '
        f'ou, idéalement, sur notre plateforme d’e-learning Plan ₿ Academy. Ils sont rangés en {len(THEMES)} catégories.',
        [], depot=False, carres=False, sommaire=[(f"cat-{c.replace(' ', '-')}", nm) for c, nm in THEMES])}

<section class="p-section ct-fonds" aria-labelledby="t-fonds">
  <div class="w">
    <span class="tag ct-tag-o">Ici, sur Découvre Bitcoin · gratuit · sans compte</span>
    <h2 id="t-fonds" class="titre h-l ct-h2">Les cours <span class="o">fondamentaux.</span></h2>
    <ul class="ct-fcartes">
{chr(10).join(cartes)}
    </ul>
  </div>
</section>

<section class="p-section ct-cat" aria-labelledby="t-cat">
  <div class="w">
    <span class="tag ct-tag-o">Sur Plan ₿ Academy · {n} cours en français</span>
    <h2 id="t-cat" class="titre h-l ct-h2">Tout le <span class="o">catalogue.</span></h2>
    <div class="ct-note">
      <p><b>Pour suivre ta progression, crée un compte sur notre plateforme d’e-learning Plan ₿ Academy</b> : tout le contenu reste gratuit, avec ou sans compte.</p>
      {DEPOT_LIGNE}
    </div>
{chr(10).join(blocs)}
  </div>
</section>

{bandeau('cours')}'''
    desc = f'Les {len(fonds)} cours fondamentaux à suivre ici, sans compte, et les {n} cours en français de Plan ₿ Academy, gratuits et open source.'
    meta = {"path": "cours/", "title": "Nos cours · Découvre Bitcoin", "desc": desc, "classe": "page-ct",
            "ariane": [["Accueil", ""], ["Nos cours", None]], "ld": ld_page('Nos cours', desc)}
    return meta, corps

# ---------- /tutos/ ----------
CAT_TUTOS = [('wallet', 'Portefeuilles'), ('computer-security', 'Sécurité informatique'), ('node', 'Nœuds'),
             ('exchange', "Plateformes d'échange"), ('privacy', 'Confidentialité'), ('mining', 'Minage'),
             ('business', 'Entreprise'), ('contribution', 'Contribuer')]

_LOGOS_PROJETS = None
def logo_tuto(chemin):
    """L'image d'un tuto, comme sur Plan ₿ Academy : son logo.webp, sinon le logo du projet qu'il présente
    (project_id de tutorial.yml → resources/projects/*/assets/logo.webp), sinon None (une lettre)."""
    global _LOGOS_PROJETS
    d = CONTENU / 'tutorials' / chemin
    if (d / 'assets' / 'logo.webp').exists(): return d / 'assets' / 'logo.webp'
    if _LOGOS_PROJETS is None:
        _LOGOS_PROJETS = {}
        for y in (CONTENU / 'resources' / 'projects').glob('*/project.yml'):
            m = re.search(r'^id:\s*(\S+)', y.read_text(), re.M)
            if m and (y.parent / 'assets' / 'logo.webp').exists(): _LOGOS_PROJETS[m.group(1)] = y.parent / 'assets' / 'logo.webp'
    t = d / 'tutorial.yml'
    m = re.search(r'^project_id:\s*(\S+)', t.read_text(), re.M) if t.exists() else None
    return _LOGOS_PROJETS.get(m.group(1)) if m else None

def page_tutos(tutos, TUTOS):
    total = sum(len(v) for v in tutos.values())
    blocs = []
    for cle, nom in CAT_TUTOS:
        lot = tutos[cle]; lignes = []
        for titre, desc, chemin in lot[:10]:  # 10 par catégorie, 5 sur mobile (Rogzy 20/11, variante B)
            logo = logo_tuto(chemin)
            if logo:
                nomf = chemin.replace('/', '-')
                w, h = image_reduite(logo, RACINE / 'img' / 'contenus' / 'tutos' / f'{nomf}.webp', 96)
                vis = f'<img src="@P@img/contenus/tutos/{nomf}.webp" alt="" width="{w}" height="{h}" loading="lazy">'
            else:
                vis = f'<span aria-hidden="true">{e(titre[:1])}</span>'
            lignes.append(f'''        <li class="ct-ligne ct-tuto">
          <a class="ct-lien" href="{e(TUTOS[chemin][1])}" rel="noopener"><span class="ct-logo">{vis}</span><span class="ct-txt"><b>{e(titre)}</b><small>{e(desc)}</small></span><span class="ct-tag-pba">PBA</span></a>
          <a class="ct-gh" href="{GH}tutorials/{chemin}" rel="noopener" aria-label="{e(titre)} sur GitHub">{GITHUB}</a>
          <span class="ct-fl" aria-hidden="true">{FLECHE}</span>
        </li>''')
        blocs.append(f'''    <div class="ct-theme" id="tcat-{cle}">
      <h2 class="ct-theme-t"><span class="titre">{nom}</span> <small>{len(lot)} tutos</small></h2>
      <ul class="ct-liste ct-liste-10">
{chr(10).join(lignes)}
      </ul>
      <a class="ct-voir" href="{PBA}tutorials/{cle}" rel="noopener">Voir les {len(lot)} tutos sur Plan ₿ Academy →</a>
    </div>''')
    # Rogzy 20/11 : « Les tutoriels », vrai texte, plus de carrés ni de pastilles, la ligne GitHub reste
    corps = f'''{tete_contenus('t-tutos', 'Contenus · Les @NB_TUTOS@ tutos', ['Les', 'tutoriels.'],
        'Nous répertorions ici la base de données de Plan ₿ Academy : @NB_TUTOS@ tutoriels sur des solutions de l’industrie, '
        'parmi lesquelles les portefeuilles les plus connus, les plateformes d’échange, des solutions de minage, de gestion de nœuds, '
        'd’e-commerce et de cybersécurité.', [], carres=False,
        sommaire=[(f'tcat-{c}', nm) for c, nm in CAT_TUTOS])}

<section class="p-section" aria-label="Les tutos par catégorie">
  <div class="w ct-tutos-b">
{chr(10).join(blocs)}
  </div>
</section>

{bandeau('tutos')}'''
    desc = f'{total} tutoriels en français, en {len(CAT_TUTOS)} catégories : portefeuilles, nœuds, sécurité, confidentialité, minage… Sur Plan ₿ Academy, gratuits.'
    meta = {"path": "tutos/", "title": "Les tutos · Découvre Bitcoin", "desc": desc, "classe": "page-ct",
            "ariane": [["Accueil", ""], ["Les tutos", None]], "ld": ld_page('Les tutos', desc)}
    return meta, corps, total

# ---------- /ressources/ ----------
# (dossier, nom, fichier qui porte le nom, clé du nom, exemples préférés : des dossiers réels du dépôt)
CAT_RES = [('glossary', 'Glossaire', 'fr.md', 'term', ['blockchain', 'utxo', 'seed', 'halving']),
           ('projects', 'Projets', 'project.yml', 'name', ['sparrow', 'mempool', 'umbrel', 'btcpay-server']),
           ('books', 'Livres', 'fr.yml', 'title', ['the-bitcoin-standard', 'the-blocksize-war', 'mastering-bitcoin', 'the-sovereign-individual']),
           ('conferences', 'Conférences', 'conference.yml', 'name', []),
           ('channels', 'Chaînes', 'channel.yml', 'name', []),
           ('podcasts', 'Podcasts', 'podcast.yml', 'name', []),
           ('papers', 'Articles de référence', 'paper.yml', 'title', ['bitcoin-whitepaper']),
           ('newsletters', 'Newsletters', 'newsletter.yml', 'title', []),
           ('movies', 'Films', 'movie.yml', 'title', [])]

def nom_ressource(dossier, fichier, cle):
    f = dossier / fichier
    if not f.exists() and fichier == 'fr.yml': f = dossier / 'en.yml'
    if not f.exists(): return None
    t = f.read_text()
    m = re.search(rf'^{cle}:\s*(.+)$', t, re.M)
    return m.group(1).strip().strip('"\'') if m else None

def page_ressources():
    cartes, comptes = [], {}
    for cat, nom, fichier, cle, pref in CAT_RES:
        base = CONTENU / 'resources' / cat
        dossiers = sorted(d for d in base.iterdir() if d.is_dir())
        comptes[cat] = len(dossiers)
        choix = [base / p for p in pref if (base / p).is_dir()] + dossiers
        noms = []
        for d in choix:
            n = nom_ressource(d, fichier, cle)
            if n and n not in noms: noms.append(n)
            if len(noms) == 4: break
        cartes.append((cat, nom, len(dossiers), noms))
    cartes.sort(key=lambda c: -c[2])
    h = ''.join(f'''      <li class="ct-rcarte">
        <h2><span class="ct-rn">{n}</span> <span class="titre">{e(nom)}</span></h2>
        <ul>{''.join(f'<li>{e(x)}</li>' for x in noms)}</ul>
        <p class="ct-rliens"><a class="ct-voir" href="{PBA}resources/{cat}" rel="noopener">Voir sur Plan ₿ Academy →</a><a class="ct-gh" href="{GH}resources/{cat}" rel="noopener" aria-label="{e(nom)} sur GitHub">{GITHUB}</a></p>
      </li>
''' for cat, nom, n, noms in cartes)
    # Rogzy 21/11 : après les 9 catégories, une dernière box = le Contenu éducateur de PBA (son lien, ses mots)
    import communautes_gen
    h += f'''      <li class="ct-rcarte ct-rcarte-edu">
        <h2><span class="titre">Contenu éducateur</span></h2>
        <p>Une base de données centralisée pour aider les membres.</p>
        <p class="ct-rliens"><a class="ct-voir" href="{communautes_gen.EDUCATEUR}" rel="noopener">Voir sur Plan ₿ Academy →</a></p>
      </li>
'''
    # Rogzy 20/11 : son texte, sans carrés ni pastilles. Le nombre est compté dans le dépôt (il disait « des dizaines de milliers »)
    total = sum(comptes.values()); nb_res = f'{total // 100 * 100:,}'.replace(',', '\u202f')
    corps = f'''{tete_contenus('t-res', 'Contenus · Les @NB_RES@ ressources', ['Les', 'ressources.'],
        'L’industrie du Bitcoin est en constante croissance. Avec plus de 15 ans de développement et d’entrepreneuriat derrière elle, '
        'de nombreuses ressources existent : sociétés, livres, chaînes YouTube, conférences, podcasts… C’est un monde à part entière. '
        f'Nous en avons recensé plus de {nb_res} dans la base de Plan ₿ Academy. '
        'Bonne découverte du sujet qui t’intéressera le plus.', [], carres=False)}

<section class="p-section" aria-label="Les ressources par catégorie">
  <div class="w">
    <ul class="ct-rcartes">
{h}    </ul>
  </div>
</section>

{bandeau('ressources')}'''
    desc = f'Le glossaire ({comptes["glossary"]} mots), {comptes["books"]} livres, des conférences, podcasts, films et articles de référence sur Bitcoin, rassemblés par Plan ₿ Academy.'
    meta = {"path": "ressources/", "title": "Les ressources · Découvre Bitcoin", "desc": desc, "classe": "page-ct",
            "ariane": [["Accueil", ""], ["Les ressources", None]], "ld": ld_page('Les ressources', desc)}
    return meta, corps

# ---------- un cours : sa page ----------
def mention(c):
    return f'''<div class="cp-mention"><div class="w">{GITHUB}<p>Ce cours tourne sur le LMS de Plan ₿ Academy · contenu Plan ₿ Network, open source sur <a href="{GH}courses/{c['id']}" rel="noopener">GitHub</a> (CC BY-SA 4.0)</p></div></div>'''

def page_cours(c, COURS):
    url = url_pba_cours(c['id'], COURS)
    nch = len(c['chapitres']); npa = len(c['parties'])
    tags = '<span class="cp-tag cp-tag-o">Ici · sans compte</span><span class="cp-tag">Gratuit</span>'
    prog = []
    for pi, p in enumerate(c['parties']):
        lis = ''.join(f'<li data-ch="{e(ch["id"])}"><a href="@P@cours/{c["id"]}/{ch["n"]}/"><span class="cp-num">{ch["num"]}</span> {e(ch["titre"])}</a></li>' for ch in p['chap'])
        prog.append(f'''      <details class="cp-partie"{' open' if pi < 2 else ''}>
        <summary><span class="cp-pn">{pi + 1:02d}</span><span class="titre">{e(p['titre'])}</span><span class="cp-pc">{len(p['chap'])} chapitre{'s' if len(p['chap']) > 1 else ''}</span><span class="cp-plus" aria-hidden="true"></span></summary>
        <ol>{lis}</ol>
      </details>''')
    vign = c['vign']
    nvid = sum(len(ch['videos']) for ch in c['chapitres']); nyt = sum(1 for ch in c['chapitres'] for v in ch['videos'] if v in c['yt'])
    npt = sum(1 for ch in c['chapitres'] for v in ch['videos'] if v in c['pt'])
    corps = f'''<section class="cp-tete sombre grain" aria-labelledby="t-cours">
  <div class="w cp-tete-in">
    <div class="cp-tete-g">
      @ARIANE@
      <p class="cp-tags">{tags}</p>
      <h1 id="t-cours" class="titre h-xl">{e(c['nom'])}</h1>
      <p class="cp-but">But : {e(c['but'][:1].lower() + c['but'][1:])}</p>
      <div class="cp-actions">
        <a class="btn" href="@P@cours/{c['id']}/1/" data-reprendre><span>Débuter le cours</span>{FLECHE}</a>
        <a class="cp-pba" href="{e(url)}" rel="noopener">Ou sur Plan ₿ Academy, avec un compte →</a>
      </div>
    </div>
    <div class="cp-info">
      <img src="@P@img/contenus/{c['id']}.webp" alt="" width="{vign[0]}" height="{vign[1]}">
      <dl>
        <div><dt>Code</dt><dd>{e(c['code'])}</dd></div>
        <div><dt>Niveau</dt><dd>{e(c['niveau'])}</dd></div>
        <div><dt>Durée</dt><dd>{c['heures']} h</dd></div>
        <div><dt>Contenu</dt><dd>{npa} parties · {nch} chapitres</dd></div>
        <div><dt>Vidéos</dt><dd>{vids_txt(nvid, nyt, npt)}</dd></div>
        <div><dt>Langue</dt><dd>Français</dd></div>
      </dl>
    </div>
  </div>
</section>

<section class="p-section cp-desc" aria-label="Le cours">
  <div class="w">
    <div class="cp-deux">
      <div>
        <span class="tag ct-tag-o">Description</span>
        <h2 class="titre h-m cp-h2">{e(c['intro_titre'])}</h2>
        <div class="cp-texte">{md.rendre(c['intro'])}</div>
      </div>
      <div>
        <span class="tag ct-tag-o">Objectifs</span>
        <ul class="cp-obj">{''.join(f'<li>{e(o)}</li>' for o in c['objectifs'])}</ul>
      </div>
    </div>
    <div class="cp-prog">
      <span class="tag ct-tag-o">Le programme · {npa} parties · {nch} chapitres</span>
      <p class="cp-suivi gris" data-suivi hidden></p>
{chr(10).join(prog)}
    </div>
  </div>
</section>

<section class="p-section sombre grain cp-exam" aria-labelledby="t-exam">
  <div class="w">
    <span class="tag o">Pour aller plus loin</span>
    <h2 id="t-exam" class="titre h-m">L'examen final et le certificat : sur Plan ₿ Academy, avec un compte.</h2>
    <a class="btn" href="{e(url)}" rel="noopener"><span>Voir {e(c['code'])} sur Plan ₿ Academy</span>{FLECHE}</a>
  </div>
</section>

{mention(c)}'''
    ld = {"@context": "https://schema.org", "@type": "Course", "name": c['nom'], "description": c['but'], "courseCode": c['code'],
          "inLanguage": "fr-FR", "isAccessibleForFree": True, "license": "https://creativecommons.org/licenses/by-sa/4.0/",
          "timeRequired": f"PT{c['heures']}H"}
    meta = {"path": f"cours/{c['id']}/", "title": f"{c['code']} · {c['nom']} · Découvre Bitcoin", "desc": c['but'],
            "classe": "page-cp", "js": ["cours.js"],
            "ariane": [["Accueil", ""], ["Nos cours", "cours/"], [c['code'], None]], "ld": ld}
    corps = corps.replace('<section class="cp-tete', f'<div data-cours="{c["id"]}" data-total="{nch}" hidden></div>\n<section class="cp-tete', 1)
    return meta, corps

def vids_txt(n, ny, np_=0):
    """Le décompte des vidéos sur la page du cours : YouTube, PeerTube, le reste « bientôt »."""
    parts = [x for x in (f'{ny} sur YouTube' if ny else '', f'{np_} sur PeerTube' if np_ else '') if x]
    reste = n - ny - np_
    if not parts: return 'Pas encore en vidéo en français'
    if reste == 0 and len(parts) == 1: return f'{n} vidéos, ' + parts[0].split(' ', 1)[1]
    return f'{n} vidéos : ' + ', '.join(parts) + (f', {reste} pas encore en français' if reste else '')

# ---------- un chapitre ----------
# ---------- un lien seul vers un tuto, dans un chapitre : une carte (logo, titre, description), comme sur le LMS (Rogzy 25/11) ----------
_TUTOS_PAR_CHEMIN = None
TUTO_SEUL = re.compile(r'<p><a href="(https://planb\.academy/(?:[a-z]{2}/)?tutorials/([a-z0-9-]+)/[a-z0-9-]+/([a-z0-9-]+?)-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})/?" rel="noopener">[^<]*</a></p>')

def carte_tuto(m):
    """Le paragraphe qui n'est qu'un lien vers un tuto connu devient une carte ; un tuto inconnu garde son lien."""
    global _TUTOS_PAR_CHEMIN
    if _TUTOS_PAR_CHEMIN is None:
        _TUTOS_PAR_CHEMIN = {x[2]: (x[0], x[1]) for lot in json.loads((DONNEES / 'tutos-fr.json').read_text()).values() for x in lot}
    url, cat, slug = m.groups(); chemin = f'{cat}/{slug}'
    if chemin not in _TUTOS_PAR_CHEMIN: return m.group(0)
    titre, desc = _TUTOS_PAR_CHEMIN[chemin]
    logo = logo_tuto(chemin); nomf = chemin.replace('/', '-')
    if logo:
        w, h = image_reduite(logo, RACINE / 'img' / 'contenus' / 'tutos' / f'{nomf}.webp', 96)
        vis = f'<img src="@P@img/contenus/tutos/{nomf}.webp" alt="" width="{w}" height="{h}" loading="lazy">'
    else:
        vis = f'<span class="ch-tuto-lettre" aria-hidden="true">{e(titre[:1])}</span>'
    return (f'<a class="ch-tuto" href="{e(url)}" rel="noopener">{vis}<span><small>Tuto · Plan ₿ Academy</small>'
            f'<b>{e(titre)}</b><span>{e(desc)}</span></span><i aria-hidden="true">→</i></a>')

def page_chapitre(c, ch, COURS):
    cid = c['id']; chs = c['chapitres']; N = len(chs); k = ch['n'] - 1
    partie = c['parties'][ch['partie']]
    utilises = []
    def image(src, alt):
        if not src.startswith('assets/'): return None
        f = c['dossier'] / src
        if not f.exists(): return None
        nom = src[len('assets/'):].replace('/', '-').rsplit('.', 1)[0] + '.webp'
        w, h = image_reduite(f, RACINE / 'cours' / cid / 'img' / nom, 1000)
        utilises.append(nom)
        alt = '' if alt.strip().lower() in ('image', 'img', '') else alt
        return f'<img src="@P@cours/{cid}/img/{nom}" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async">'
    texte = md.rendre(ch['texte'], image, decale=1)
    texte = TUTO_SEUL.sub(carte_tuto, texte)
    # les vidéos, à leur place dans le texte : YouTube (fr), sinon PeerTube (fr), en clic-pour-charger ; sinon le bloc d'attente
    def video(m):
        v = m.group(1); y = c['yt'].get(v); ptid = c['pt'].get(v)
        if y:
            return f'''<div class="ch-video ch-yt" data-video="{e(v)}" data-youtube="{e(y)}">
      <img src="https://i.ytimg.com/vi/{e(y)}/hqdefault.jpg" alt="" width="480" height="360" fetchpriority="high">
      <a class="ch-play" href="https://www.youtube.com/watch?v={e(y)}" rel="noopener" aria-label="Lire la vidéo du chapitre"><svg width="26" height="28" viewBox="0 0 26 28" aria-hidden="true"><path d="M0 0l26 14L0 28z" fill="currentColor"/></svg></a>
      <span class="ch-video-tag">Vidéo du chapitre · YouTube</span>
    </div>'''
        if ptid:
            return f'''<div class="ch-video ch-yt ch-pt" data-video="{e(v)}" data-peertube="{e(ptid)}">
      <a class="ch-play" href="https://{PEERTUBE}/w/{e(ptid)}" rel="noopener" aria-label="Lire la vidéo du chapitre"><svg width="26" height="28" viewBox="0 0 26 28" aria-hidden="true"><path d="M0 0l26 14L0 28z" fill="currentColor"/></svg></a>
      <span class="ch-video-tag">Vidéo du chapitre · PeerTube</span>
    </div>'''
        return ''  # pas de vidéo en français : pas de bloc (jamais « bientôt »)
    texte = re.sub(r'<p>@@VIDEO ([\w-]+)@@</p>', video, texte)
    if ch['special']:
        url = url_pba_cours(cid, COURS)
        txt = {'isCourseReview': 'Ton avis sur le cours se donne sur Plan ₿ Academy, avec un compte.',
               'isCourseExam': "L'examen final et le certificat : sur Plan ₿ Academy, avec un compte.",
               'isCourseConclusion': 'Le mot de la fin et les crédits du cours sont sur Plan ₿ Academy.'}[ch['special']]
        texte = f'''<div class="ch-ailleurs sombre"><p class="titre h-m">{txt}</p><a class="btn" href="{e(url)}" rel="noopener"><span>Voir {e(c['code'])} sur Plan ₿ Academy</span>{FLECHE}</a></div>'''
    # la frise : un segment par partie, proportionnel au nombre de chapitres
    frise = ''.join(f'<li class="{"en-cours" if i == ch["partie"] else ("fait" if i < ch["partie"] else "")}" style="flex:{len(p["chap"])}" title="Partie {i + 1} · {e(p["titre"])}"></li>' for i, p in enumerate(c['parties']))
    # quiz
    qs = c['quiz'].get(ch['id'], [])
    quiz = ''
    if qs:
        donnees = json.dumps(qs, ensure_ascii=False).replace('</', '<\\/')
        quiz = f'''<section class="ch-quiz" aria-labelledby="t-quiz" data-quiz>
      <script type="application/json" class="ch-quiz-data">{donnees}</script>
      <p class="tag ch-quiz-tag" id="t-quiz">Quiz · <span data-q-pos>{min(5, len(qs))} questions</span></p>
      <div class="ch-quiz-corps" aria-live="polite"><noscript><p>Le quiz demande JavaScript.</p></noscript></div>
    </section>'''
    prec = chs[k - 1] if k > 0 else None; suiv = chs[k + 1] if k + 1 < N else None
    nav = f'''<nav class="ch-nav" aria-label="Chapitres">
      {f'<a class="ch-prec" href="@P@cours/{cid}/{prec["n"]}/">← Précédent</a>' if prec else f'<a class="ch-prec" href="@P@cours/{cid}/">← Le cours</a>'}
      <button type="button" class="ch-fini" data-fini aria-pressed="false">Chapitre terminé</button>
      {f'<a class="btn ch-suiv" href="@P@cours/{cid}/{suiv["n"]}/"><span>Chapitre suivant : {e(suiv["titre"])}</span>{FLECHE}</a>' if suiv else f'<a class="btn ch-suiv" href="@P@cours/{cid}/"><span>Retour au cours</span>{FLECHE}</a>'}
    </nav>'''
    # mobile : la même navigation, fixée en bas de l'écran (précédent · programme · suivant)
    bas = f'''<nav class="ch-bas" aria-label="Navigation du chapitre">
    {f'<a href="@P@cours/{cid}/{prec["n"]}/" rel="prev">← Précédent</a>' if prec else f'<a href="@P@cours/{cid}/">← Le cours</a>'}
    <a href="#programme">Programme</a>
    {f'<a class="ch-bas-suiv" href="@P@cours/{cid}/{suiv["n"]}/" rel="next">Suivant →</a>' if suiv else f'<a class="ch-bas-suiv" href="@P@cours/{cid}/">Le cours →</a>'}
  </nav>'''
    # le programme à droite
    prog = []
    for pi, p in enumerate(c['parties']):
        lis = ''.join(f'<li data-ch="{e(x["id"])}"{" aria-current=\"page\"" if x is ch else ""}><a href="@P@cours/{cid}/{x["n"]}/"><i aria-hidden="true"></i>{e(x["titre"])}</a></li>' for x in p['chap'])
        prog.append(f'<details{" open" if pi == ch["partie"] else ""}><summary>{e(p["titre"])}</summary><ol>{lis}</ol></details>')
    corps = f'''<div class="ch-barre sombre" data-cours="{cid}" data-total="{N}" data-ch="{e(ch['id'])}">
  <div class="w ch-barre-in">
    <a class="ch-barre-cours" href="@P@cours/{cid}/"><span class="ct-tag-ici">{e(c['code'])}</span> <b>{e(c['nom'])}</b></a>
    <p>Chapitre {ch['n']} sur {N}<span class="ch-barre-plus"> · sans compte, ta progression reste dans ce navigateur</span></p>
  </div>
</div>

<div class="w ch-grille">
  <article class="ch-art">
    <ol class="ch-frise" aria-label="Partie {ch['partie'] + 1} sur {len(c['parties'])}">{frise}</ol>
    <p class="ch-partie">Partie {ch['partie'] + 1} · {e(partie['titre'])}</p>
    <h1 class="titre h-l ch-h1"><span class="ch-num">{ch['num']}</span> {e(ch['titre'])}</h1>
    <div class="ch-texte">
{texte}
    </div>
    {quiz}
    {nav}
  </article>
  <aside class="ch-prog" id="programme" aria-label="Le programme du cours">
    <p class="tag ct-tag-o">Le programme</p>
    {''.join(prog)}
  </aside>
</div>
{bas}

{mention(c)}'''
    meta = {"path": f"cours/{cid}/{ch['n']}/", "title": f"{ch['num']} {ch['titre']} · {c['code']} · Découvre Bitcoin",
            "desc": f"{c['code']}, {c['nom']} : chapitre {ch['n']} sur {N}, {ch['titre']}. Gratuit, sans compte.",
            "classe": "page-ch", "js": ["cours.js"],
            "ariane": [["Accueil", ""], ["Nos cours", "cours/"], [c['code'], f"cours/{cid}/"], [ch['titre'], None]]}
    return meta, corps, utilises

# ---------- tout ----------
def pages(COURS, TUTOS):
    if not (CONTENU / 'courses').is_dir():
        sys.exit(f'contenu absent : {CONTENU} (lancer outils/extraire-contenu.py, ou DB_CONTENU=<dépôt de contenu>)')
    cat = json.loads((DONNEES / 'catalogue-fr.json').read_text())
    tutos = json.loads((DONNEES / 'tutos-fr.json').read_text())
    # un cours ou un tuto dont le fr.md est resté en anglais n'est pas listé (Rogzy 20/11 : que du français)
    fr = set(compteurs.cours_fr())
    retires = [x['slug'] for x in cat['cours'] if x['slug'] not in fr]
    if retires: print(f'  ! catalogue : cours sans texte français retirés : {", ".join(retires)}', file=sys.stderr)
    cat['cours'] = [{**x, 'but': but(x['slug'], x['but'])} for x in cat['cours'] if x['slug'] in fr]
    tfr = set(compteurs.tutos_fr())
    for k in tutos:
        avant = len(tutos[k]); tutos[k] = [x for x in tutos[k] if x[2] in tfr]
        if len(tutos[k]) != avant: print(f'  ! tutos {k} : {avant - len(tutos[k])} sans texte français retiré(s)', file=sys.stderr)
    # l'ordre de Plan ₿ Academy : les plus aimés d'abord (likeCount, relevé dans son API publique, cours/tutos-likes.json)
    likes = json.loads((DONNEES / 'tutos-likes.json').read_text())
    for k in tutos: tutos[k].sort(key=lambda x: (-likes.get(x[2], 0), x[0].lower()))
    # jamais dans les 5 premiers d'une catégorie (ceux qu'on voit sur mobile), quel que soit le nombre de likes (Rogzy 22/11)
    for k in tutos:
        recule = [x for x in tutos[k][:5] if x[2] in PAS_EN_AVANT]
        if recule:
            reste = [x for x in tutos[k] if x not in recule]
            tutos[k] = reste[:5] + recule + reste[5:]
    fonds = []
    for cid in FONDAMENTAUX:
        c = lire_cours(cid)
        c['vign'] = image_reduite(c['dossier'] / 'assets' / 'thumbnail.webp', RACINE / 'img' / 'contenus' / f'{cid}.webp', 800)
        fonds.append(c)
    out = []
    out.append(page_catalogue(cat, fonds, COURS))
    m, corps, _ = page_tutos(tutos, TUTOS); out.append((m, corps))
    out.append(page_ressources())
    for c in fonds:
        out.append(page_cours(c, COURS))
        for ch in c['chapitres']:
            m, corps, _ = page_chapitre(c, ch, COURS); out.append((m, corps))
    return out
