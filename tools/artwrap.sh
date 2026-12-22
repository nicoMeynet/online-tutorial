#!/usr/bin/env bash
# Facultatif : copie autonome d'un brouillon au format source, pour un artefact claude.ai.
# usage : bash tools/artwrap.sh drafts/<slug>.html "2 à 4 phrases simples qui décrivent la page"
#   -> écrit drafts/artifact/index.html (doctype + <meta name="claude:search">), prêt à publier.
# Le site n'en a pas besoin : un artefact sert seulement d'aperçu à partager.
SRC="$1"; OUT="$(dirname "$SRC")/artifact/index.html"; mkdir -p "$(dirname "$OUT")"
n=$(grep -n '<main class="page">' "$SRC" | cut -d: -f1); t=$(grep -n '</title>' "$SRC" | head -1 | cut -d: -f1)
{ printf '<!DOCTYPE html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'; head -n $t "$SRC"; printf '<meta name="claude:search" content="%s">\n' "$2"; sed -n "$((t+1)),$((n-1))p" "$SRC"; printf '</head>\n<body>\n'; tail -n +$n "$SRC"; printf '</body>\n</html>\n'; } > "$OUT"; echo "$OUT"
