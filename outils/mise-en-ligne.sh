#!/usr/bin/env bash
# La bascule : decouvrebitcoin.fr sert la refonte (branche refonte-2026) au lieu de la page d'attente de main.
#   bash outils/mise-en-ligne.sh            bascule, puis attend la publication et contrôle le site en ligne
#   bash outils/mise-en-ligne.sh --retour   retour arrière : Pages resservira main (la page d'attente) en une minute
# Demande gh connecté avec les droits admin sur le dépôt. Ne touche ni au DNS ni à main.
set -euo pipefail
REPO=DecouvreBitcoin/decouvrebitcoin.fr
BRANCHE=refonte-2026
DOMAINE=decouvrebitcoin.fr
cd "$(dirname "$0")/.."

if [ "${1:-}" = --retour ]; then
  gh api -X PUT "repos/$REPO/pages" -f build_type=legacy -f 'source[branch]=main' -f 'source[path]=/' -f cname="$DOMAINE" >/dev/null
  gh variable set PUBLIER_REFONTE --body non -R "$REPO"
  gh api -X PATCH "repos/$REPO" -f default_branch=main >/dev/null
  echo "Retour arrière fait : Pages sert main (page d'attente). Contrôle : curl -s https://$DOMAINE/ | grep -o '<title>[^<]*'"
  exit 0
fi

# 1. Garde-fous : la branche publiée est celle d'ici, et les mentions légales sont complètes.
git fetch -q origin "$BRANCHE"
if grep -q 'à renseigner' src/pages/90-mentions-legales.html || git show "origin/$BRANCHE:src/pages/90-mentions-legales.html" | grep -q 'à renseigner'; then
  echo "Refusé : le directeur de la publication est encore « à renseigner » dans src/pages/90-mentions-legales.html." >&2
  echo "Le remplir, commiter et pousser sur $BRANCHE, puis relancer." >&2
  exit 1
fi

# 2. La branche a le droit de publier sur l'environnement github-pages (seule main l'avait).
if ! gh api "repos/$REPO/environments/github-pages/deployment-branch-policies" --jq '.branch_policies[].name' | grep -qx "$BRANCHE"; then
  gh api -X POST "repos/$REPO/environments/github-pages/deployment-branch-policies" -f name="$BRANCHE" -f type=branch >/dev/null
fi
# 3. Le workflow a le droit de publier (variable lue par .github/workflows/pages.yml).
gh variable set PUBLIER_REFONTE --body oui -R "$REPO"
# 4. Pages prend sa source dans GitHub Actions (au lieu de la branche main), même domaine, HTTPS forcé.
gh api -X PUT "repos/$REPO/pages" -f build_type=workflow -f cname="$DOMAINE" -F https_enforced=true >/dev/null
# 5. refonte-2026 devient la branche par défaut : GitHub ne lance les crons (contenu.yml, chaque lundi) et les
#    « Run workflow » que depuis la branche par défaut. main garde la page d'attente pour le retour arrière.
gh api -X PATCH "repos/$REPO" -f default_branch="$BRANCHE" >/dev/null
# 6. Construire et publier.
gh workflow run pages.yml --ref "$BRANCHE" -R "$REPO"
sleep 8
RUN=$(gh run list -R "$REPO" --workflow pages.yml --branch "$BRANCHE" --limit 1 --json databaseId --jq '.[0].databaseId')
gh run watch "$RUN" -R "$REPO" --exit-status
# 7. Contrôle en ligne.
sleep 30
titre=$(curl -fsS "https://$DOMAINE/" | grep -o '<title>[^<]*' || true)
echo "Accueil : $titre"
curl -fsS "https://$DOMAINE/" | grep -q 'name="robots" content="noindex"' && echo "ATTENTION : noindex encore servi (cache ?)" || echo "noindex : absent"
for u in /mentions-legales/ /contact/ /le-bitcoin-au-salvador/ /sitemap.xml; do
  echo "$(curl -s -o /dev/null -w '%{http_code}' "https://$DOMAINE$u") $u"
done
