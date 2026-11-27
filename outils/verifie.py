#!/usr/bin/env python3
"""Parcourt le site construit (dist/) dans un vrai navigateur : liens internes cassés, erreurs console, débordement horizontal.

Sert dist/ sur 127.0.0.1 (un port libre, `python -m http.server` du même Python) le temps du parcours, puis l'arrête.
Demande Playwright et Chromium pour CE Python : `pip install playwright && python -m playwright install chromium`.
Usage : make verifie   (ou : python3 outils/verifie.py [--captures DOSSIER] [page ...])
Sans page : crawl complet depuis l'accueil, plus /404.html, en 1440 et en 390 px de large.
Variable DB_DIST : vérifier une autre sortie que dist/. Code de sortie 1 s'il y a un souci.
"""
import contextlib, os, pathlib, socket, subprocess, sys, time, urllib.request
from playwright.sync_api import sync_playwright

DIST = pathlib.Path(os.environ.get('DB_DIST') or pathlib.Path(__file__).resolve().parents[1] / 'dist').resolve()


@contextlib.contextmanager
def serveur(racine):
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0)); port = s.getsockname()[1]
    proc = subprocess.Popen([sys.executable, '-m', 'http.server', str(port), '--bind', '127.0.0.1', '--directory', str(racine)],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    base = f'http://127.0.0.1:{port}/'
    try:
        for _ in range(50):
            try:
                urllib.request.urlopen(base, timeout=1); break
            except OSError:
                time.sleep(0.1)
        else:
            sys.exit('le serveur local ne répond pas')
        yield base
    finally:
        proc.terminate(); proc.wait(timeout=10)


def parcours(base, args, captures):
    a_voir = [base + a.lstrip('/') for a in args] if args else [base, base + '404.html']
    crawl = not args
    vus, casses, soucis = set(), [], []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for nom, vp in (('d', {'width': 1440, 'height': 900}), ('m', {'width': 390, 'height': 844})):
            ctx = b.new_context(viewport=vp)
            file = list(a_voir); faits = set()
            while file:
                url = file.pop(0).split('#')[0]
                if url in faits: continue
                faits.add(url)
                pg = ctx.new_page(); errs = []
                pg.on('console', lambda m: m.type == 'error' and errs.append(m.text))
                pg.on('requestfailed', lambda r: errs.append('ÉCHEC ' + r.url))
                r = pg.goto(url, wait_until='networkidle')
                if not r or r.status != 200: casses.append((url[len(base) - 1:], r.status if r else None)); pg.close(); continue
                pg.wait_for_timeout(400)
                for y in range(0, pg.evaluate('document.documentElement.scrollHeight'), 700):
                    pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(60)
                pg.wait_for_timeout(300)
                sw = pg.evaluate('document.documentElement.scrollWidth')
                chemin = url[len(base) - 1:]
                if sw > vp['width']: soucis.append(f'{nom} {chemin} : défilement horizontal ({sw}px)')
                for e in errs: soucis.append(f'{nom} {chemin} : {e}')
                if captures:
                    slug = chemin.strip('/').replace('/', '-').replace('.html', '') or 'accueil'
                    pg.evaluate('scrollTo(0,0)'); pg.wait_for_timeout(1600)
                    pg.screenshot(path=str(captures / f'{nom}-{slug}.png'))
                if crawl:
                    for h in pg.eval_on_selector_all('a[href]', 'as => as.map(a => typeof a.href === "string" ? a.href : new URL(a.href.baseVal, location.href).href)'):
                        h = h.split('#')[0]
                        if h.startswith(base) and h not in faits: file.append(h)
                vus.add(chemin)
                pg.close()
            ctx.close()
        b.close()
    return vus, casses, soucis


def main():
    args = sys.argv[1:]
    captures = None
    if '--captures' in args:
        i = args.index('--captures'); captures = pathlib.Path(args[i + 1]); del args[i:i + 2]
        captures.mkdir(parents=True, exist_ok=True)
    if not (DIST / 'index.html').exists(): sys.exit(f'rien à vérifier dans {DIST} : lancer make build')
    with serveur(DIST) as base:
        vus, casses, soucis = parcours(base, args, captures)
    print(f'{len(vus)} pages vues')
    for c in sorted(set(casses), key=str): print('CASSÉ', c)
    for s in soucis: print('SOUCI', s)
    if casses or soucis: sys.exit(1)
    print('OK : 0 lien cassé, 0 erreur console, 0 débordement')


if __name__ == '__main__':
    main()
