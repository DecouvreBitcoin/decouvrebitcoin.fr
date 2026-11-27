#!/bin/bash
# Recopie la bibliothèque de pictos et d'illustrations depuis la boîte à outils (sa source unique) dans donnees/pictos.py.
# Usage : bash outils/sync-pictos.sh [chemin de pictos.py]   (par défaut ~/boite-a-outils/illustrations/pictos.py)
set -euo pipefail
SRC="${1:-$HOME/boite-a-outils/illustrations/pictos.py}"
DEST="$(cd "$(dirname "$0")/.." && pwd)/donnees/pictos.py"
[ -f "$SRC" ] || { echo "source introuvable : $SRC"; exit 1; }
{
  echo "# COPIE de boite-a-outils/illustrations/pictos.py (la source unique des pictos, aussi pour le Figma)."
  echo "# Ne pas éditer ici : modifier la source, puis relancer outils/sync-pictos.sh."
  cat "$SRC"
} > "$DEST"
echo "donnees/pictos.py recopié depuis $SRC"
