"""Extrait le texte et les images des pages rapatriées (archives/ancien-site/*.html, WordPress + Divi) :
archives/textes/<fichier>.json = {chemin, titre, auteur, html propre, images}. Les images sont rapatriées depuis la même
copie Wayback dans src/static/img/archives/<slug>/. On ne garde que les modules texte, image, vidéo et bouton de l'article ;
le texte n'est pas retouché : seules les balises de mise en forme de l'ancien site (span, style, div) sont retirées."""
import json, re, sys, time, hashlib, pathlib, urllib.request, urllib.parse, urllib.error
from bs4 import BeautifulSoup, NavigableString
ICI = pathlib.Path(__file__).resolve().parent
SRC, DEST, IMG = ICI / 'ancien-site', ICI / 'textes', ICI.parents[1] / 'src' / 'static' / 'img' / 'archives'
DEST.mkdir(exist_ok=True)
OK = {'p', 'h2', 'h3', 'h4', 'h5', 'ul', 'ol', 'li', 'blockquote', 'a', 'strong', 'em', 'b', 'i', 'u', 'br', 'img', 'code', 'pre',
      'table', 'thead', 'tbody', 'tr', 'td', 'th', 'sup', 'sub', 'hr'}
VIDE_OK = {'br', 'img', 'hr', 'td', 'th'}
idx = json.loads((SRC / 'index.json').read_text())
SANS_IMAGES = '--sans-images' in sys.argv


def image(url, ts, slug):
    slug = re.sub(r'(%[0-9a-fA-F]{2})+', '', slug).strip('-')  # pas de % dans un nom de dossier servi
    url = urllib.parse.urljoin('https://decouvrebitcoin.fr/', url)
    ext = pathlib.PurePosixPath(urllib.parse.urlparse(url).path).suffix.lower() or '.jpg'
    nom = hashlib.sha1(url.encode()).hexdigest()[:10] + ext
    f = IMG / slug / nom
    if not f.exists() and not SANS_IMAGES:
        f.parent.mkdir(parents=True, exist_ok=True)
        # la copie exacte d'abord, puis la même image en taille d'origine, puis sur l'autre domaine de l'ancien site
        plein = re.sub(r'-\d+x\d+(\.\w+)$', r'\1', url)
        autre = lambda u: u.replace('decouvrebitcoin.com', 'decouvrebitcoin.fr') if 'decouvrebitcoin.com' in u else u.replace('decouvrebitcoin.fr', 'decouvrebitcoin.com')
        essais = list(dict.fromkeys([url, plein, autre(url), autre(plein)]))
        for u in essais:
            for k in range(3):
                try:
                    d = urllib.request.urlopen(urllib.request.Request(f'https://web.archive.org/web/{ts}im_/{u}', headers={'User-Agent': 'Mozilla/5.0 (archive-fetch)'}), timeout=60).read()
                    f.write_bytes(d); time.sleep(1); break
                except urllib.error.HTTPError as x:
                    if x.code == 404: break  # pas de copie de cette adresse
                    time.sleep(6 * (k + 1))
                except Exception:
                    time.sleep(6 * (k + 1))
            if f.exists(): break
        else:
            print('  image manquante', url, flush=True); return None
    return f'img/archives/{slug}/{nom}' if (f.exists() or SANS_IMAGES) else None


def propre(noeud, ts, slug, images):
    for f in list(noeud.find_all('iframe')):  # une vidéo intégrée devient un lien
        v = re.search(r'youtube(?:-nocookie)?\.com/embed/([\w-]{11})', f.get('src') or f.get('data-src') or '')
        if v:
            p = BeautifulSoup(f'<p><a href="https://www.youtube.com/watch?v={v.group(1)}">Voir la vidéo sur YouTube ↗</a></p>', 'lxml').p
            f.replace_with(p)
    for t in list(noeud.find_all(True)):
        if t.name in ('script', 'style', 'svg', 'noscript', 'iframe', 'form', 'button'): t.decompose()
    for t in list(noeud.find_all(True)):
        if t.parent is None: continue
        if t.name == 'h1': t.name = 'h2'
        if t.name == 'h6': t.name = 'h5'
        if t.name not in OK: t.unwrap(); continue
        garde = {}
        if t.name == 'a' and t.get('href'):
            h = t['href'].strip()
            h = re.sub(r'^https?://web\.archive\.org/web/\d+[a-z_]*/', '', h)
            if h.startswith(('http', 'mailto:', '/', '#')): garde['href'] = h
        if t.name == 'img':
            src = t.get('data-src') or t.get('src') or ''
            src = re.sub(r'^https?://web\.archive\.org/web/\d+[a-z_]*/', '', src)
            loc = image(src, ts, slug) if src and not src.startswith('data:') else None
            if not loc: t.decompose(); continue
            images.append(loc)
            garde = {'src': '@P@' + loc, 'alt': (t.get('alt') or '').strip(), 'loading': 'lazy'}
            for k in ('width', 'height'):
                if (t.get(k) or '').isdigit(): garde[k] = t[k]
        if t.name in ('td', 'th'):
            for k in ('colspan', 'rowspan'):
                if t.get(k): garde[k] = t[k]
        t.attrs = garde
    for t in list(noeud.find_all('a')):
        if not t.get('href'): t.unwrap()
    # les coquilles vides laissées par l'éditeur de l'ancien site
    for _ in range(3):
        for t in list(noeud.find_all(True)):
            if t.name in VIDE_OK or t.parent is None: continue
            if not t.get_text(strip=True) and not t.find(['img', 'hr']): t.decompose()
    return noeud.decode_contents().strip()


def un(chemin, meta):
    s = BeautifulSoup((SRC / meta['fichier']).read_text(encoding='utf-8', errors='replace'), 'lxml')
    a = s.select_one('article .entry-content') or s.select_one('.entry-content')
    slug = meta['fichier'][:-5]
    titre = None
    h1 = a.find('h1')
    if h1: titre = ' '.join(h1.get_text(' ', strip=True).split()); h1.decompose()
    if not titre:
        titre = re.sub(r'\s*[-|–]\s*D[ée]couvre ?Bitcoin.*$', '', s.title.get_text(strip=True))
    blocs, images, auteurs = [], [], []
    for m in a.select('.et_pb_module'):
        if m.find_parent(class_='et_pb_module') is not None and m.find_parent(class_='et_pb_blog_grid_wrapper'): continue
        c = m.get('class') or []
        if 'et_pb_text' in c:
            inner = m.select_one('.et_pb_text_inner')
            if inner is not None:
                h = propre(inner, meta['copie'], slug, images)
                if h: blocs.append(h)
        elif 'et_pb_image' in c:
            h = propre(m, meta['copie'], slug, images)
            if '<img' in h: blocs.append('<figure>' + re.sub(r'^<a[^>]*>|</a>$', '', h) + '</figure>')
        elif 'et_pb_video' in c:
            f = m.find('iframe')
            v = re.search(r'youtube(?:-nocookie)?\.com/embed/([\w-]{11})', (f.get('src') or f.get('data-src') or '') if f else '')
            if v: blocs.append(f'<p><a href="https://www.youtube.com/watch?v={v.group(1)}">Voir la vidéo sur YouTube ↗</a></p>')
        elif 'et_pb_team_member' in c:
            nom = m.select_one('.et_pb_module_header'); role = m.select_one('.et_pb_member_position')
            if nom: auteurs.append(' · '.join(x.get_text(' ', strip=True) for x in (nom, role) if x and x.get_text(strip=True)))
            if '/la-librairie/' in chemin:  # une fiche de bitcoiner : son portrait et sa présentation sont le contenu
                for x in m.select('.et_pb_module_header, .et_pb_member_social_links'): x.decompose()
                h = propre(m, meta['copie'], slug, images)
                if h: blocs.append(h)
        elif 'et_pb_testimonial' in c:
            h = propre(m.select_one('.et_pb_testimonial_description_inner') or m, meta['copie'], slug, images)
            if h: blocs.append(f'<blockquote>{h}</blockquote>')
        elif any(x.startswith('et_pb_button_module') for x in c):
            b = m.find('a')
            if b and b.get('href') and b.get_text(strip=True):
                href = re.sub(r'^https?://web\.archive\.org/web/\d+[a-z_]*/', '', b['href'])
                blocs.append(f'<p><a href="{href}">{b.get_text(" ", strip=True)} →</a></p>')
    if not a.select('.et_pb_module'):  # un article d'avant l'éditeur Divi : tout le corps est le texte
        blocs = [propre(a, meta['copie'], slug, images)]
    out = {'chemin': chemin, 'titre': titre, 'auteurs': auteurs, 'copie': meta['copie'], 'images': images, 'html': '\n'.join(blocs)}
    (DEST / (slug + '.json')).write_text(json.dumps(out, ensure_ascii=False, indent=1))
    mots = len(re.sub(r'<[^>]+>', ' ', out['html']).split())
    print(f'{mots:6d} mots {len(images):3d} img  {chemin}  « {titre[:50]} »', auteurs[:1], flush=True)


for chemin, meta in idx.items():
    if (DEST / (meta['fichier'][:-5] + '.json')).exists() and '--tout' not in sys.argv: continue
    try: un(chemin, meta)
    except Exception as x: print('ECHEC', chemin, repr(x), flush=True)
