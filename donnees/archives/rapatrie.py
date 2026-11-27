"""Rapatrie les anciens articles et la librairie depuis la Wayback Machine (archive.org) : la dernière copie 200 de chaque page,
brute (id_), dans archives/ancien-site/<slug>.html + index.json (adresse, date de la copie). Doucement : une page à la fois."""
import json, re, time, pathlib, urllib.request, urllib.parse
ICI = pathlib.Path(__file__).parent
DEST = ICI / 'ancien-site'
urls = [a['url'].replace('https://decouvrebitcoin.fr', '') for a in json.loads((ICI / 'articles.json').read_text())]
urls += sorted(set(re.findall(r'`(/la-librairie/[^`]+)`', (ICI.parent / 'redirections.md').read_text())))
def get(u, n=4):
    for k in range(n):
        try:
            return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (archive-fetch)'}), timeout=60).read()
        except Exception as x:
            err = x; time.sleep(8 * (k + 1))
    raise err
idx = json.loads((DEST / 'index.json').read_text()) if (DEST / 'index.json').exists() else {}
for p in urls:
    if p in idx: continue
    try:
        q = 'https://web.archive.org/cdx/search/cdx?output=json&filter=statuscode:200&limit=-3&fl=timestamp,original&url=' + urllib.parse.quote('decouvrebitcoin.fr' + p, safe='')
        rows = json.loads(get(q))[1:]
        ts, orig = rows[-1]
        h = get(f'https://web.archive.org/web/{ts}id_/{orig}')
        nom = p.strip('/').replace('/', '__') + '.html'
        (DEST / nom).write_bytes(h)
        idx[p] = {'fichier': nom, 'copie': ts, 'octets': len(h)}
        (DEST / 'index.json').write_text(json.dumps(idx, ensure_ascii=False, indent=1))
        print('ok', p, ts, len(h), flush=True)
    except Exception as x:
        print('ECHEC', p, x, flush=True)
    time.sleep(2)
print('fini', len(idx), '/', len(urls))
