# Découvre Bitcoin : construire et vérifier le site statique.
#   make build      dist/ refait de zéro depuis src/ et donnees/
#   make verifie    parcourt dist/ dans Chromium (Playwright) : liens, console, débordement
#   make propre     efface dist/ et le cache d'images
# Entretien (rare) :
#   make contenu SOURCE=<dépôt bitcoin-educational-content>   ré-extrait donnees/contenu/
#   make compteurs  enregistre le nombre de cours, tutos et ressources (donnees/cours/compteurs.json)
#   make pictos     recopie donnees/pictos.py depuis la boîte à outils (PICTOS=<chemin de pictos.py> pour une autre source)
# PYTHON=... pour un autre interpréteur (Python 3.12 ou plus) ; PYTHON_PW=... pour celui qui a Playwright.
PYTHON ?= python3
PYTHON_PW ?= $(PYTHON)

.PHONY: build verifie propre contenu compteurs pictos version

version:
	@$(PYTHON) -c 'import sys; sys.exit(sys.version_info < (3, 12))' || { echo "Python 3.12 ou plus requis ($(PYTHON))"; exit 1; }

build: version
	@$(PYTHON) src/build/build.py > /dev/null
	@echo "dist/ : $$(find dist -name '*.html' | wc -l) pages"

verifie: build
	$(PYTHON_PW) outils/verifie.py

propre:
	rm -rf dist .cache

contenu: version
	@test -n "$(SOURCE)" || { echo "usage : make contenu SOURCE=<dépôt bitcoin-educational-content>"; exit 1; }
	$(PYTHON) outils/extraire-contenu.py "$(SOURCE)"

compteurs: version
	$(PYTHON) src/build/compteurs.py --enregistre

pictos:
	bash outils/sync-pictos.sh $(PICTOS)
