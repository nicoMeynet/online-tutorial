# Brief de rédaction — un nouveau tutoriel

À donner (avec une courte consigne : sujet, matière, niveau, titre, étapes, liens) à quiconque écrit une
nouvelle page, personne ou sous-agent. Il résume les règles que suivent toutes les pages du site.
Les règles générales sont dans `CLAUDE.md` ; ce fichier détaille ce qu'il faut pour écrire la page.

## Public et ton
- Élèves d'environ 11 à 16 ans de **Suisse romande**, HarmoS 8H–11H, plus quelques « avant-goûts du
  secondaire II ». Français, tutoiement, phrases courtes, exemples concrets, pas de jargon sans explication.
- Contexte suisse : niveaux HarmoS (8H, 9H, 10H, 11H, secondaire I / II — jamais 6ᵉ…3ᵉ, collège, lycée,
  brevet), francs (« 12,50 fr. »), lieux suisses (Genève, Lausanne, Léman, CFF, Alpes…), règles et chiffres
  suisses, septante/nonante. Ressources d'aide en texte seulement : Pro Juventute 147, police 117,
  pompiers 118, urgences 144/112, Tox Info Suisse 145, OFCS (ncsc.admin.ch).
- Neutre sur la politique et la religion : croyances attribuées (« pour les bouddhistes… »), débats présentés
  par « les uns… d'autres… », pas de noms de partis, pas de dessin de Dieu ni des prophètes.
- Personnes, magasins et marques inventés ; aucune vraie entreprise comme exemple d'arnaque ou de produit.
  Les pages pratiques (argent, assurances, logement…) disent qu'elles ne sont pas des conseils.

## Faits
- Chaque nombre, date et règle doit être juste. Vérifier sur des sources officielles ou fiables (admin.ch,
  OFS, OFSP, AFC, OFROU, HLS, swisstopo, encyclopédies) ; mettre l'année à côté des chiffres qui changent.
  En cas de doute : nuancer (« environ », « vers le XVIIᵉ siècle ») ou ne pas le dire. Ne jamais inventer.
- Tous les calculs sont faits par le script de la page (entiers, fractions exactes ou BigInt si possible)
  et vérifiés avant la livraison.

## Format (strict, « format source »)
- Pas de doctype/html/head/body. Le fichier commence par `<title>…</title>`, puis les metas et les polices
  Google Fonts copiées d'une page voisine, UN `<style>`, exactement UN `<main class="page">…</main>`
  contenant UN `<footer>` (« Fiche de révision · <titre> »), puis UN `<script>` en IIFE.
- Reprendre l'aspect et les composants d'une page récente de la même matière (fond cahier, marge rouge,
  variables sur `:root`, mode sombre écrit deux fois : `@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {…} }`
  et `:root[data-theme="dark"] {…}`), avec sa propre couleur d'accent.
- Pas de JS externe, pas d'image externe, pas de fetch, pas de formulaire envoyé, pas de lien vers
  d'autres sites ; rien de ce qu'on tape n'est envoyé ni gardé. SVG ou canvas dans la page, JS sans
  bibliothèque. Dans une chaîne JS entre apostrophes droites, utiliser l'apostrophe typographique ’.
- NE PAS ajouter de navigation, de lien vers l'accueil, de bouton Partager ni de date : `tools/liens.py`
  s'en charge.
- Citer les autres tutoriels en texte simple, exactement « le tutoriel sur X » (2 à 5 fois) ; liens.py
  en fait des liens quand X est dans sa liste TOPICS.

## Contenu
- En-tête : eyebrow « Tutoriel de <matière> · niveau … », h1, chapeau de 2–3 phrases, petit SVG.
- 10 à 12 étapes, eyebrows « Étape N · … », chacune avec un h2, un texte court, et au moins 7 vrais
  widgets interactifs sur la page (curseurs avec boutons − et +, choix au doigt, machines pas à pas,
  simulations).
- « Les idées reçues », « Le savais-tu ? », un quiz d'EXACTEMENT 8 questions avec le balisage des pages
  voisines (`ol.quiz > li`, classes de retour `fb ok` / `fb no` — progress.js lit le score),
  « À toi de jouer » (6 exercices en `<details>`), puis une section dont l'eyebrow est exactement
  « À retenir » avec une `.box` de lignes `<span>• …</span>` (fiches.py et le bouton Imprimer s'en servent),
  puis le pied de page.

## Interactions
- Téléphone d'abord (iPhone 393 px) et beau sur 1440–1920 px : pas de défilement horizontal, cibles
  d'au moins 44 px, textes des SVG d'au moins 12 px environ sur téléphone, grands tableaux dans un
  conteneur `overflow-x:auto`.
- Tout doit se faire au doigt : glisser est un bonus, jamais le seul moyen ; taper au clavier est facultatif.
- Jeux « une carte à la fois » : reprendre le moteur `makeSorter` d'une page récente. Le grand compteur
  montre la carte en cours (« Question 3 / 8 ») et n'avance qu'avec Suivant/Précédent ; le score est sur
  une petite ligne ; pas de Suivant sur la dernière carte ; encadré `.sorter-end` avec le score à la fin
  (encadré d'avertissement s'il reste des cartes).
- Pas-à-pas : Précédent / Suivant / Recommencer, Suivant caché à la dernière étape, état « terminé » clair.
- Animations : requestAnimationFrame, en pause hors écran, image fixe et bouton « Lancer » sous
  prefers-reduced-motion. Dessins lourds seulement quand on arrive dessus.
- Exposer les données et fonctions de la page sur `window.__<court>` (documenté en tête du script).

## Livraison
Écrire le fichier dans `drafts/<slug>.html` ; ensuite on lance tools/build.sh, tools/add_page.py et
tools/rebuild.sh, et on teste la page à 393 px et à 1440 px avant tout commit.
