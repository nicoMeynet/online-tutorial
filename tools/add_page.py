"""Inscrit un nouveau tutoriel partout où le site en a besoin.

Modifie, sans rien casser si on le relance (idempotent) :
- l'accueil de la matière (maths.html, physique.html, biologie.html, numerique.html, religions.html,
  geographie.html, francais.html) : la carte dans la catégorie choisie, le compteur de la catégorie,
  le nombre de tutoriels, les mots-clés de recherche ;
- tools/liens.py : les expressions « le tutoriel sur X » qui deviennent des liens ;
- tools/difficulte.py : la difficulté (1 facile, 2 moyen, 3 difficile) ;
- tools/parcours.py : la page dans un parcours (après une page donnée) et ses prérequis ;
- README.md : une ligne du tableau, après la ligne d'une page donnée.

Remplir PAGES ci-dessous (une entrée par nouvelle page), mettre la page à la racine du dépôt
(tools/build.sh le fait pour un brouillon au format source), puis :
    python3.12 tools/add_page.py <slug> [<slug> ...]
    PYTHON=python3.12 bash tools/rebuild.sh
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# slug: dict(
#   landing   = accueil de la matière,
#   cat       = id de la <section class="cat" id="..."> sur cet accueil,
#   after     = carte, ligne du README et mot-clé après lesquels insérer ("<slug>.html"), ou None = fin de la catégorie,
#   sym, level, title, desc   = ce qu'affiche la carte (desc : environ 150 caractères au plus),
#   keywords  = mots-clés de recherche, en minuscules et sans accents,
#   diff      = 1, 2 ou 3,
#   track     = (id du parcours dans TRACKS de tools/parcours.py, slug après lequel insérer) ou None,
#   pre       = liste des slugs prérequis (peut être vide),
#   topics    = expressions X de « le tutoriel sur X » qui doivent pointer ici (avec ' et ’),
# )
PAGES = {
    # Exemple (page déjà en ligne, gardée comme modèle) :
    "la-trigonometrie-dans-tous-les-triangles": dict(
        landing="maths.html", cat="geometrie", after="le-cercle-trigonometrique.html",
        sym="△", level="11H → secondaire II", title="La trigonométrie dans tous les triangles",
        desc="Sans angle droit : l'aire avec un sinus, la loi des sinus et son cas ambigu, Al-Kashi, "
             "choisir le bon outil et la triangulation de la carte Dufour.",
        keywords="trigonometrie triangle quelconque loi des sinus loi des cosinus al-kashi aire sinus "
                 "cas ambigu triangulation carte dufour mesurer distance hauteur",
        diff=3, track=("brevet", "le-cercle-trigonometrique"), pre=["la-trigonometrie"],
        topics=["la trigonométrie dans tous les triangles", "la loi des sinus", "la loi des cosinus"],
    ),
}

KEY_LINE = re.compile(r'^    "[a-z0-9-]+\.html": "', re.M)


def edit(rel, fn):
    p = ROOT / rel
    t = p.read_text(encoding="utf-8")
    n = fn(t)
    if n != t:
        p.write_text(n, encoding="utf-8", newline="\n")
        print("  modifié :", rel)


def landing(slug, d):
    def fn(t):
        if f'href="{slug}.html"' in t:
            return t
        card = (f'      <a class="card" href="{slug}.html"><span class="top"><span class="sym">{d["sym"]}</span>'
                f'<span class="tags"><span class="lvl">{d["level"]}</span></span></span>'
                f'<strong>{d["title"]}</strong><span class="d">{d["desc"]}</span></a>\n')
        i = t.index(f'<section class="cat" id="{d["cat"]}"')
        end = t.index("</section>", i)
        if d.get("after"):
            a = t.index(f'      <a class="card" href="{d["after"]}">', i)
            j = t.index("\n", a) + 1
        else:
            j = t.rindex("    </div>", i, end)
        t = t[:j] + card + t[j:]
        m = re.compile(r'<span class="n">(\d+) tutoriels?</span>').search(t, i)
        t = t[:m.start()] + f'<span class="n">{int(m.group(1)) + 1} tutoriels</span>' + t[m.end():]
        t = re.sub(r'(<span class="count" id="count">)(\d+)( tutoriels?)',
                   lambda m: f"{m.group(1)}{int(m.group(2)) + 1} tutoriels", t, count=1)
        key = f'    "{slug}.html": "{d["keywords"]}",\n'
        anchor = f'    "{d["after"]}":' if d.get("after") else None
        if anchor and anchor in t:
            k = t.index("\n", t.index(anchor)) + 1
        else:
            k = KEY_LINE.search(t).start()
        return fix_commas(t[:k] + key + t[k:])
    edit(d["landing"], fn)


def fix_commas(t):
    """Dans « var keys = { … }; », une virgule après chaque ligne sauf la dernière (le bloc doit rester du JSON valide,
    accueil.py le lit avec json.loads)."""
    m = re.search(r"(var keys = \{\n)(.*?)(\n\s*\};)", t, re.S)
    if not m:
        return t
    lines = [l.rstrip().rstrip(",") for l in m.group(2).split("\n") if l.strip()]
    body = ",\n".join(lines)
    return t[:m.start(2)] + body + t[m.end(2):]


def tools(slug, d):
    def liens(t):
        add = [f'    ("{ph}", "{slug}.html"),' for ph in d["topics"] if f'    ("{ph}", "{slug}.html"),' not in t]
        return t.replace("TOPICS = [\n", "TOPICS = [\n" + "\n".join(add) + "\n", 1) if add else t
    edit("tools/liens.py", liens)

    def dif(t):
        return t if f'"{slug}":' in t else t.replace("DIFF = {\n", f'DIFF = {{\n    "{slug}": {d["diff"]},\n', 1)
    edit("tools/difficulte.py", dif)

    def par(t):
        if d.get("track") and f'"{slug}"' not in t:
            tid, aft = d["track"]
            i = t.index(f'("{tid}",')
            k = t.index(f'"{aft}"', i) + len(f'"{aft}"')
            t = t[:k] + f', "{slug}"' + t[k:]
        if d.get("pre") and f'    "{slug}": [' not in t:
            t = t.replace("PRE = {\n", "PRE = {\n    \"%s\": [%s],\n" % (slug, ", ".join(f'"{x}"' for x in d["pre"])), 1)
        return t
    edit("tools/parcours.py", par)


def readme(slug, d):
    def fn(t):
        if f"({slug}.html)" in t:
            return t
        lines = t.split("\n")
        after = d.get("after")
        idx = [k for k, l in enumerate(lines) if l.startswith("| [")]
        hit = [k for k in idx if after and f"({after})" in lines[k]]
        i = hit[0] if hit else idx[-1]
        lines.insert(i + 1, f"| [{d['title']}]({slug}.html) | {d['desc']} |")
        return "\n".join(lines)
    edit("README.md", fn)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for slug in sys.argv[1:]:
        d = PAGES[slug]
        print(slug)
        landing(slug, d); tools(slug, d); readme(slug, d)
