"""Ce que tous les générateurs partagent : les chemins du dépôt, l'échappement HTML et deux petits SVG.

Chemins (tous relatifs au dépôt, rien de propre à une machine) :
- SRC = src/ (build/, pages/, css/, js/, static/) ; DONNEES = donnees/ (ce que les générateurs lisent) ;
- DIST = dist/, la sortie (variable DB_DIST pour la mettre ailleurs) ;
- CONTENU = donnees/contenu/, l'extrait du dépôt de contenu Plan ₿ Network (variable DB_CONTENU pour lire le dépôt complet) ;
- CACHE = .cache/, les images déjà réduites (un build propre ne les refait pas ; DB_CACHE pour le mettre ailleurs).
"""
import html, os, pathlib

BUILD = pathlib.Path(__file__).resolve().parent
SRC = BUILD.parent
DEPOT = SRC.parent
PAGES, CSS, JS, STATIQUE = SRC / 'pages', SRC / 'css', SRC / 'js', SRC / 'static'
DONNEES = DEPOT / 'donnees'
DIST = pathlib.Path(os.environ.get('DB_DIST') or DEPOT / 'dist').resolve()
CONTENU = pathlib.Path(os.environ.get('DB_CONTENU') or DONNEES / 'contenu').resolve()
CACHE = pathlib.Path(os.environ.get('DB_CACHE') or DEPOT / '.cache').resolve()
SITE = 'https://decouvrebitcoin.fr/'

e = lambda s: html.escape(str(s), quote=True)

FLECHE = '<svg class="fl" width="16" height="12" viewBox="0 0 18 14" aria-hidden="true"><path d="M0 7h16M10 1l6 6-6 6" stroke="currentColor" stroke-width="2.4" fill="none"/></svg>'
GITHUB = ('<svg class="ic-gh" width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>')
