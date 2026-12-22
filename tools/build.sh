#!/usr/bin/env bash
# Transforme un NOUVEAU tutoriel écrit au « format source » en page du site, puis ajoute les parties générées.
#
# Format source : pas de doctype/html/head/body. Le fichier commence par <title>, puis les metas, les polices,
# un seul <style>, exactement un <main class="page"> ... </main>, puis un seul <script> en IIFE.
#
# usage : bash tools/build.sh drafts/<slug>.html
#   -> écrit <dépôt>/<slug>.html (doctype + head + body) et lance tools/liens.py dessus.
#
# Seulement pour une nouvelle page. Pour modifier une page existante, éditer <dépôt>/<slug>.html
# puis lancer tools/rebuild.sh (liens.py enlève et remet ses propres parties, on peut le relancer).
set -e
SRC="$1"
R="$(cd "$(dirname "$0")/.." && pwd)"
PY="${PYTHON:-python3}"
[ -f "$SRC" ] || { echo "fichier introuvable : $SRC"; exit 1; }
[ "$(grep -c '<main class="page">' "$SRC")" = "1" ] || { echo "il faut exactement un <main class=\"page\">"; exit 1; }
n=$(grep -n '<main class="page">' "$SRC" | cut -d: -f1)
OUT="$R/$(basename "$SRC")"
{
  printf '<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
  head -n $((n-1)) "$SRC"
  printf '</head>\n<body>\n'
  tail -n +$n "$SRC"
  printf '</body>\n</html>\n'
} > "$OUT"
echo "écrit $OUT ($(wc -l < "$OUT") lignes)"
"$PY" "$R/tools/liens.py" "$(basename "$SRC")"
