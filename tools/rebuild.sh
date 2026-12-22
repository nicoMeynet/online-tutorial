#!/usr/bin/env bash
# Régénère tout ce qui dépend des pages, jusqu'à ce que plus rien ne change.
# Ordre : parcours -> fiches -> accueil -> liens (liens pose les badges que les autres relisent).
# usage : PYTHON=python3.12 bash tools/rebuild.sh   (Python 3.10 ou plus)
# Sous Windows, liens.py échoue parfois avec « Errno 22 Invalid argument » (verrou de fichier) : la boucle recommence.
set -u
R="$(cd "$(dirname "$0")/.." && pwd)"
PY="${PYTHON:-python3}"
cd "$R"
prev=""
for i in 1 2 3 4 5; do
  for t in parcours fiches accueil liens; do
    "$PY" "tools/$t.py" >/dev/null || echo "attention : tools/$t.py a échoué (nouvel essai au tour suivant)"
  done
  sum=$(cat ./*.html tools/dates.json | md5sum | cut -d' ' -f1)
  echo "tour $i : $sum"
  [ "$sum" = "$prev" ] && { echo "stable"; exit 0; }
  prev="$sum"
done
echo "pas stable après 5 tours : voir les messages ci-dessus"; exit 1
