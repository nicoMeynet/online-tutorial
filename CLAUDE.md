# CLAUDE.md

Site de tutoriels interactifs en français pour le secondaire I de Suisse romande (HarmoS 8H–11H, avec quelques « avant-goûts du secondaire II »). Publié sur GitHub Pages : https://nicomeynet.github.io/online-tutorial/

Tout est en français, y compris les messages de commit, les commentaires de code et les réponses à l'auteur.

## Principes

- **Une page = un tutoriel = un seul fichier HTML autonome** : CSS et JavaScript dans la page, aucune dépendance ni étape de build. Seules ressources externes : les polices Google Fonts. Les seuls fichiers partagés sont `progress.js`, `share.js`, les icônes et `manifest.webmanifest`, insérés par `tools/liens.py`.
- Rien n'est envoyé à un serveur : la progression reste dans le `localStorage` (clé `tutoriels-progression-v1`).
- Doit marcher sur téléphone comme sur ordinateur, en mode clair et sombre (`prefers-color-scheme`), et rester accessible (`aria-label` sur les SVG, `aria-live` sur les zones de résultat).
- Nom de fichier : le titre en minuscules, sans accents, mots séparés par des tirets, article compris (`la-trigonometrie-dans-tous-les-triangles.html`, `l-integrale.html`).

## Style rédactionnel

- On tutoie l'élève. Phrases courtes, vocabulaire simple, exemples concrets et suisses (Léman, Lausanne, carte Dufour, francs, CFF…).
- Nombres à la française : virgule décimale (0,866), espace pour les milliers, « ≈ » devant une valeur arrondie. Apostrophe typographique ’ et guillemets « » dans le texte.
- Dire quand les nombres d'une situation sont inventés.
- Les infos suisses qui changent (votations, taux de référence, primes, AVS…) doivent être exactes et datées : les vérifier à la source au moment de l'écriture.

## Structure d'un tutoriel

Prendre comme modèle un tutoriel récent de la même matière (par ex. `la-trigonometrie-dans-tous-les-triangles.html`) et garder la même organisation :

1. `<head>` : `lang="fr"`, viewport, polices, un bloc `<style>` avec les variables `:root` (papier, encre, couleur d'accent propre au tutoriel) et leur version sombre.
2. `header.hero` : un petit SVG illustratif, l'eyebrow « Tutoriel de maths · 11H », le `h1`, un paragraphe `.lead` et une note `.soft` sur le mode d'emploi.
3. Une suite de `<section>` « Étape N · … » avec une `h2`, chacune avec au moins une manipulation interactive (curseurs avec boutons − et +, SVG dessiné en JS, boutons, verdict en `aria-live`).
4. Selon le sujet : problèmes concrets, « Vrai ou faux ? », « Petites curiosités », histoire.
5. **Quiz** : `<ol class="quiz" id="quiz">`, avec un retour `.fb.ok` / `.fb.no`. `progress.js` lit ces classes pour enregistrer le score : ne pas les renommer.
6. **Exercices** : des `<details>` dont la correction s'ouvre au clic.
7. **À retenir** : `<section data-fiche>`. C'est ce qui sort sur la fiche imprimable et dans `fiches.html`.
8. `<footer>Fiche de révision · Titre</footer>`, puis un seul `<script>` en IIFE. On y expose des fonctions de test sur `window.__nomcourt` (documentées en commentaire en tête du script), pour vérifier les calculs depuis la console.

Les liens vers les autres tutoriels s'écrivent « le tutoriel sur <a class="tlink" href="…">… </a> ».

### Blocs générés : ne pas les modifier à la main

Tout ce qui se trouve entre `<!--ticons-->`, `<!--tnav-->`, `<!--tprint-->` et `<!--tmaj-->` (et leurs balises fermantes), ainsi que `<style id="tnav-css">`, est réécrit par les scripts. On ne les écrit pas dans une nouvelle page : `liens.py` les ajoute.

## Ajouter un tutoriel (checklist)

1. Écrire la page `nouveau-tutoriel.html`.
2. Sur l'accueil de la matière (`maths.html`, `physique.html`, `biologie.html`, `numerique.html`, `religions.html`, `geographie.html` ou `francais.html`) :
   - ajouter la carte `<a class="card" …>` dans la bonne catégorie, avec symbole, niveau (`<span class="lvl">`) et description courte. **La position de la carte fixe l'ordre précédent/suivant** ;
   - augmenter à la main les compteurs : « N tutoriels interactifs » dans le header, `id="count"` et le `<span class="n">` de la catégorie ;
   - ajouter les mots-clés de recherche (sans accents) dans l'objet JS en bas de la page.
   La citoyenneté et l'histoire sont dans `geographie.html`.
   Une nouvelle matière doit être ajoutée dans les listes de matières de `accueil.py`, `difficulte.py`, `fiches.py`, `liens.py`, `parcours.py` et `progress.js` (voir le commit qui ajoute la biologie).
3. `tools/difficulte.py` : ajouter le slug dans `DIFF` (1 facile, 2 moyen, 3 difficile).
4. `tools/parcours.py` : placer le slug dans un ou plusieurs `TRACKS`, et dans `PRE` s'il a un prérequis important.
5. `tools/liens.py` : ajouter dans `TOPICS` les expressions qui doivent devenir un lien vers la page (« la loi des sinus », …). Le script les trie lui-même, de la plus longue à la plus courte.
6. `README.md` : ajouter une ligne dans le tableau de la matière.
7. Lancer les scripts (ci-dessous), puis relire le diff : les tutoriels voisins changent seulement dans leur navigation précédent/suivant.

## Scripts (`tools/`)

Il faut **Python 3.10 ou plus**, à cause de `write_text(newline=…)`. Sur ce Mac, utiliser `python3.12` : le `/usr/bin/python3` système est en 3.9 et échoue.

À lancer dans cet ordre, depuis la racine, après tout ajout ou toute modification :

```bash
python3.12 tools/parcours.py && python3.12 tools/accueil.py && python3.12 tools/fiches.py && python3.12 tools/liens.py
```

- `difficulte.py` : la source unique des niveaux. Il est importé par les autres scripts, qui posent les badges sur les cartes et les pages.
- `parcours.py` → `parcours.html` (Mon parcours).
- `accueil.py` → `index.html` (les matières seulement) et `a-propos.html` (recherche globale, outils, progression).
- `fiches.py` → `fiches.html` (toutes les sections « À retenir »).
- `liens.py` : la navigation, les liens `tlink`, les icônes, les scripts partagés et le bouton Imprimer de chaque page. Il appelle `maj.py`.
- `maj.py` : la date « Dernière mise à jour » et le copyright. La date ne change que si le contenu de la page change (empreinte gardée dans `tools/dates.json`, à committer).

Les scripts sont idempotents : relancés sur un dépôt propre, ils ne produisent aucun diff.

## Vérifier

Ouvrir la page dans le navigateur (mobile et ordinateur, clair et sombre). Contrôler :
- que la console n'a pas d'erreur ;
- que les calculs sont justes, avec les hooks `window.__…` ;
- que le quiz, les exercices et le bouton « Imprimer la fiche » marchent.

Pas de framework de test.

## Commits

Un commit par tutoriel, en français, avec la page et tous les fichiers régénérés :

```
Ajoute « Titre du tutoriel » (catégorie)

Résumé du contenu en une ou deux lignes : les étapes et les
interactions principales.
```

Pour une mise à jour d'actualité : `Mise à jour : …`.
