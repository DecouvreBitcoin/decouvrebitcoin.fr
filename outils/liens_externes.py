"""Teste chaque lien externe du site construit (dist/). Rogzy 27/11 : « retire ceux qui vont nulle part ».
Verdicts : ok · mort (404/410, domaine disparu, connexion refusée, vidéo YouTube retirée) · douteux (403, 429, 5xx, délai :
le site refuse peut-être les robots ; jamais retiré sans un regard). Les liens vers decouvrebitcoin.fr sont jugés sur dist/
(la page existe-t-elle chez nous, ou une redirection), pas sur l'ancien site en ligne.
Usage : python3 outils/liens_externes.py [sortie.json]   → donnees/liens-externes-etat.json par défaut."""
import concurrent.futures as cf, json, pathlib, re, sys, urllib.parse
import httpx

RACINE = pathlib.Path(__file__).resolve().parent.parent
DIST = RACINE / 'dist'
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux aarch64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36',
      'Accept-Language': 'fr,en;q=0.8'}


def liens():
    out = {}
    for f in DIST.rglob('*.html'):
        for u in re.findall(r'href="(https?://[^"]+)"', f.read_text(encoding='utf-8', errors='replace')):
            u = u.replace('&amp;', '&')
            out.setdefault(u, set()).add(str(f.relative_to(DIST)))
    return out


def chez_nous(u):
    p = urllib.parse.unquote(urllib.parse.urlparse(u).path).strip('/')
    return (DIST / p / 'index.html').exists() or (DIST / p).is_file() or (p == '')


def youtube_id(u):
    m = re.search(r'(?:youtu\.be/|[?&]v=|/embed/|/shorts/)([\w-]{11})', u)
    return m.group(1) if m else None


def juge(u, c):
    h = urllib.parse.urlparse(u).netloc.lower()
    if h.endswith('decouvrebitcoin.fr'):
        return 'ok' if chez_nous(u) else 'mort', 'absent de dist/'
    vid = youtube_id(u) if 'youtu' in h else None
    try:
        if vid:
            r = c.get('https://www.youtube.com/oembed', params={'url': f'https://www.youtube.com/watch?v={vid}', 'format': 'json'})
            if r.status_code in (400, 404): return 'mort', f'vidéo retirée ({r.status_code})'
            if r.status_code == 401: return 'ok', 'vidéo non intégrable'
            return ('ok' if r.status_code < 400 else 'douteux'), str(r.status_code)
        r = c.get(u)
        s = r.status_code
        if s in (404, 410): return 'mort', str(s)
        if s < 400: return 'ok', str(s)
        return 'douteux', str(s)
    except httpx.ConnectError as x:
        return ('mort' if 'Name or service' in str(x) or 'nodename' in str(x) or 'refused' in str(x).lower() else 'douteux'), f'connexion : {x}'[:120]
    except Exception as x:
        return 'douteux', f'{type(x).__name__}'


def main():
    sortie = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else RACINE / 'donnees' / 'liens-externes-etat.json'
    ls = liens()
    res = {}
    with httpx.Client(headers=UA, follow_redirects=True, timeout=20) as c, cf.ThreadPoolExecutor(12) as ex:
        for u, v in zip(ls, ex.map(lambda u: juge(u, c), ls)):
            res[u] = {'verdict': v[0], 'detail': v[1], 'pages': sorted(ls[u])}
    sortie.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    n = {k: sum(1 for x in res.values() if x['verdict'] == k) for k in ('ok', 'mort', 'douteux')}
    print(f'{len(res)} liens : {n}')


if __name__ == '__main__':
    main()
