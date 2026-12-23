# CLAUDE.md

Site de tutoriels interactifs en français pour le secondaire I de Suisse romande (HarmoS 8H–11H, avec quelques « avant-goûts du secondaire II »), pensé pour un ado de 13 ans qui le lit surtout sur téléphone. Publié sur GitHub Pages depuis la branche `main`, racine du dépôt : https://nicomeynet.github.io/online-tutorial/ (compte GitHub `nicoMeynet`, dépôt public `nicoMeynet/online-tutorial`). Ce qui est sur `main` est en ligne.

154 tutoriels en 7 matières : maths (75), physique-chimie (22), numérique (18), histoire-géo-citoyenneté (13), religions (11), biologie (8), français (7).

Tout est en français, y compris les messages de commit, les commentaires de code et les réponses à l'auteur.

## Règles de travail

- **Committer et pousser seulement quand l'auteur le demande** (« pousse », « Yes, push it »). Après un « pousse quand c'est prêt », pousser dès que le travail est testé, sans redemander.
- Pas de numéro de version : la date « Dernière mise à jour » de chaque page est gérée par `tools/maj.py`.
- Tenir `README.md` à jour (une ligne par tutoriel) et ce fichier quand une règle change.
- Si l'auteur demande un sujet qui existe déjà, montrer ce que la page couvre et proposer « nouvelle page complémentaire » ou « enrichir l'existante » (jusqu'ici il a toujours choisi une nouvelle page).
- Ne jamais mettre de clé, mot de passe ou donnée personnelle dans le dépôt.

## Principes

- **Une page = un tutoriel = un seul fichier HTML autonome** : CSS et JavaScript dans la page, aucune dépendance ni étape de build. Seules ressources externes : les polices Google Fonts. Les seuls fichiers partagés sont `progress.js`, `share.js`, les icônes et `manifest.webmanifest`, insérés par `tools/liens.py`.
- Rien n'est envoyé à un serveur : la progression reste dans le `localStorage` (clés `tutoriels-progression-v1` et `tutoriels-parcours-v1`). Pas de compte, pas de statistiques, pas de requête externe, pas de lien vers d'autres sites.
- Doit marcher sur téléphone comme sur ordinateur, en mode clair et sombre (`prefers-color-scheme`), et rester accessible (`aria-label` sur les SVG, `aria-live` sur les zones de résultat).
- Nom de fichier : le titre en minuscules, sans accents, mots séparés par des tirets, article compris (`la-trigonometrie-dans-tous-les-triangles.html`, `l-integrale.html`).

## Style rédactionnel

- On tutoie l'élève. Phrases courtes, vocabulaire simple, exemples concrets et suisses (Léman, Lausanne, carte Dufour, francs, CFF…). Niveaux HarmoS (8H…11H, secondaire I/II), jamais « brevet », « collège » ou « lycée » ; septante, nonante.
- Nombres à la française : virgule décimale (0,866), espace pour les milliers, « ≈ » devant une valeur arrondie. Apostrophe typographique ’ et guillemets « » dans le texte (dans une chaîne JS entre apostrophes droites, seulement ’).
- Personnes, magasins et marques inventés, et dire quand les nombres d'une situation sont inventés. Ressources d'aide en texte seulement (Pro Juventute 147, 117, 118, 144, 112, Tox Info 145, OFCS).
- Neutre sur la religion et la politique (« les uns… d'autres… », croyances attribuées, pas de dessin de Dieu ni des prophètes). Les pages pratiques (argent, assurances, logement, impôts) disent qu'elles ne sont pas des conseils.
- Les infos suisses qui changent (votations, taux de référence, primes, AVS…) doivent être exactes et datées : les vérifier à la source officielle au moment de l'écriture et recalculer chaque exemple.

## Structure d'un tutoriel

Prendre comme modèle un tutoriel récent de la même matière (par ex. `la-trigonometrie-dans-tous-les-triangles.html`) et garder la même organisation (règles détaillées pour un rédacteur ou un sous-agent : `tools/WRITER-BRIEF.md`) :

1. `<head>` : `lang="fr"`, viewport, polices, un bloc `<style>` avec les variables `:root` (papier, encre, couleur d'accent propre au tutoriel) et leur version sombre.
2. `header.hero` : un petit SVG illustratif, l'eyebrow « Tutoriel de maths · 11H », le `h1`, un paragraphe `.lead` et une note `.soft` sur le mode d'emploi.
3. 10 à 12 `<section>` « Étape N · … » avec une `h2`, et au moins une manipulation interactive par étape (curseurs avec boutons − et +, SVG dessiné en JS, boutons, verdict en `aria-live`). Tout doit se faire au doigt : glisser est un bonus, jamais le seul moyen.
4. Selon le sujet : problèmes concrets, idées reçues (« Vrai ou faux ? »), « Le savais-tu ? », histoire.
5. **Quiz** : exactement 8 questions, `<ol class="quiz" id="quiz">`, retour `.fb.ok` / `.fb.no`. `progress.js` lit ces classes pour enregistrer le score : ne pas les renommer.
6. **Exercices** : 6 `<details>` dont la correction s'ouvre au clic.
7. **À retenir** : `<section data-fiche>`. C'est ce qui sort sur la fiche imprimable et dans `fiches.html`.
8. `<footer>Fiche de révision · Titre</footer>`, puis un seul `<script>` en IIFE. On y expose des fonctions de test sur `window.__nomcourt` (documentées en commentaire en tête du script).

- Jeux « une carte à la fois » (moteur `makeSorter`) : le grand compteur montre la carte en cours (« Question 3 / 8 ») et n'avance qu'avec Suivant/Précédent ; le score est sur une petite ligne ; pas de Suivant sur la dernière carte ; encadré de fin `.sorter-end` avec le score. Pas-à-pas : Précédent / Suivant / Recommencer, Suivant caché à la dernière étape, état « terminé ».
- Animations : `requestAnimationFrame`, en pause hors écran, image fixe sous `prefers-reduced-motion`. Les dessins lourds (canvas) se font quand on arrive dessus.

Les liens vers les autres tutoriels s'écrivent « le tutoriel sur <a class="tlink" href="…">… </a> » ; dans une nouvelle page, écrire seulement « le tutoriel sur X » : `liens.py` pose le lien si X est dans `TOPICS`.

### Blocs générés : ne pas les modifier à la main

Tout ce qui se trouve entre `<!--ticons-->`, `<!--tnav-->`, `<!--tprint-->` et `<!--tmaj-->` (et leurs balises fermantes), ainsi que `<style id="tnav-css">`, est réécrit par les scripts. On ne les écrit pas dans une nouvelle page : `liens.py` les ajoute.

## Décisions de conception (à garder sauf avis contraire de l'auteur)

- `index.html` ne montre que les matières (léger sur téléphone) ; le reste est dans `a-propos.html`. Accueils de matière compacts (h1 + nombre de tutoriels), sans menu des matières : seulement « ← Accueil » et Partager.
- Un bouton « Imprimer la fiche » par tutoriel (dans « À retenir ») ; `fiches.html` est encore généré mais plus lié.
- Bouton Partager (`share.js`) : toujours l'adresse publique GitHub Pages.
- Chaque tutoriel a un badge de difficulté (`difficulte.py`) et une place dans un parcours (`parcours.py`).
- Pied de page : « Dernière mise à jour : <date> · © 2026 Nicolas Meynet ».
- Logo : livre ouvert sur bleu nuit #1f2a5c, valable pour toutes les matières.

## Ajouter un tutoriel (checklist)

1. Écrire la page `nouveau-tutoriel.html` (page complète), ou un brouillon au « format source » dans `drafts/` (sans doctype/head/body, voir `tools/WRITER-BRIEF.md`) puis `bash tools/build.sh drafts/nouveau-tutoriel.html`. Ne jamais lancer `build.sh` sur une page existante.
2. Inscrire la page partout, à la main ou avec `tools/add_page.py` (remplir son dictionnaire `PAGES`, puis `python3.12 tools/add_page.py <slug>`) :
   - sur l'accueil de la matière (`maths.html`, `physique.html`, `biologie.html`, `numerique.html`, `religions.html`, `geographie.html` ou `francais.html`) : la carte `<a class="card" …>` dans la bonne catégorie (**sa position fixe l'ordre précédent/suivant**), les compteurs (« N tutoriels interactifs », `id="count"`, `<span class="n">` de la catégorie) et les mots-clés de recherche (sans accents). La citoyenneté et l'histoire sont dans `geographie.html` ;
   - `tools/difficulte.py` (`DIFF` : 1 facile, 2 moyen, 3 difficile) ;
   - `tools/parcours.py` (un ou plusieurs `TRACKS`, et `PRE` s'il y a un prérequis important) ;
   - `tools/liens.py` (`TOPICS` : les expressions qui deviennent un lien, avec ' et ’) ;
   - `README.md` (une ligne dans le tableau de la matière).
   Une nouvelle matière doit être ajoutée dans les listes de matières de `accueil.py`, `difficulte.py`, `fiches.py`, `liens.py`, `parcours.py` et `progress.js` (voir le commit qui ajoute la biologie).
3. Lancer les scripts (ci-dessous), puis relire le diff : les tutoriels voisins changent seulement dans leur navigation précédent/suivant.

## Scripts (`tools/`)

Il faut **Python 3.10 ou plus**, à cause de `write_text(newline=…)`. Sur le Mac, utiliser `python3.12` : le `/usr/bin/python3` système est en 3.9 et échoue.

À lancer depuis la racine, après tout ajout ou toute modification :

```bash
PYTHON=python3.12 bash tools/rebuild.sh
```

`rebuild.sh` enchaîne `parcours.py`, `fiches.py`, `accueil.py` et `liens.py` jusqu'à ce que le résultat ne change plus (sous Windows, `liens.py` échoue parfois avec « Errno 22 » à cause d'un verrou de fichier : le script recommence).

- `difficulte.py` : la source unique des niveaux, importée par les autres scripts.
- `parcours.py` → `parcours.html` (Mon parcours).
- `accueil.py` → `index.html` (les matières seulement) et `a-propos.html` (recherche globale, outils, progression).
- `fiches.py` → `fiches.html` (toutes les sections « À retenir »).
- `liens.py` : la navigation, les liens `tlink`, les badges, les icônes, les scripts partagés et le bouton Imprimer de chaque page. Il appelle `maj.py`.
- `maj.py` : la date « Dernière mise à jour » et le copyright. La date ne change que si le contenu de la page change (empreinte gardée dans `tools/dates.json`, à committer).
- `add_page.py`, `build.sh` : voir la checklist. `artwrap.sh` : copie autonome d'un brouillon pour un artefact claude.ai (facultatif).

Les scripts sont idempotents : relancés sur un dépôt propre, ils ne produisent aucun diff (sous Windows, seules les fins de ligne peuvent différer).

## Vérifier

Prévisualisation locale : `.claude/launch.json` (« online-tutorial », `python -m http.server 8775` à la racine). Avant chaque push, ouvrir les pages touchées à **393 px** (iPhone, aussi 375) et **1440 px** (aussi 1920), en clair et en sombre. Contrôler :
- pas de défilement horizontal, rien qui déborde, pas de NaN ni « undefined » ;
- que la console n'a pas d'erreur ;
- que les calculs sont justes, avec les hooks `window.__…` ;
- que le quiz a 8 questions, que chaque « Suivant » disparaît à la fin, que les exercices et « Imprimer la fiche » marchent.

Pas de framework de test.

## Pas encore vérifié sur du vrai matériel

- Rien n'a été testé sur un vrai iPhone (seulement l'émulation 375/393 px) : glisser au doigt, son Web Audio (`les-maths-et-la-musique.html`), animations de `l-algorithmique.html`, impression des fiches.

## Contenus datés à mettre à jour

- `la-retraite-en-suisse.html`, `le-budget-et-l-argent-de-poche.html` : chiffres 2027 (rente 1 280–2 560 fr., 3a 7 373 / 36 864 fr., seuil LPP 23 040 fr., taux minimal LPP 2 %, cotisation minimale 541 fr.). Le taux LPP est revu chaque automne, les rentes en général tous les deux ans.
- `le-logement-et-le-loyer.html` : taux de référence de décembre 2026 ; prochaine publication de l'OFL début mars 2027.
- `l-assurance-maladie-en-suisse.html` : primes 2027 ; nouvelles primes fin septembre 2027.
- `les-impots-en-suisse.html` : barème IFD, TVA et péréquation 2027 ; restent datés de 2026 : budget fédéral (compte 2024 / budget 2026), huiles minérales, taxe d'exemption.
- `les-hypotheques.html` : taux BNS du 10 décembre 2026 ; prochain examen en mars 2027.
- `le-permis-de-conduire-en-suisse.html` : règles 2027, mais émoluments neuchâtelois 2026.
- `le-budget-et-l-argent-de-poche.html` : taux maximal des crédits (10 % / 12 %) de 2026, valeur 2027 pas trouvée.

## Idées pas encore faites

- Vecteurs : « Vecteurs et forces » (« Le produit scalaire » est fait).
- « Approcher une racine à la main », « Enquêtes et sondages », « Le hasard et les jeux », « Lire et interpréter des graphiques ».
- Enrichir les pages plus anciennes et courtes (fractions, pourcentages, fonctions, puissances…). Continuer la biologie.
- Les anciennes copies d'artefacts claude.ai appartiennent à l'ancien compte ; en refaire est facultatif.

## Commits

Un commit par tutoriel, en français, avec la page et tous les fichiers régénérés :

```
Ajoute « Titre du tutoriel » (catégorie)

Résumé du contenu en une ou deux lignes : les étapes et les
interactions principales.
```

Pour une mise à jour d'actualité : `Mise à jour : …`. Terminer par la ligne `Co-Authored-By` habituelle.
