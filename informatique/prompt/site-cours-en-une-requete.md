---
titre: Créer un site de cours en une seule requête
niveau: intermediaire-avance
tags: [prompt, ia, claude-code, vue, site-statique, markdown]
ordre: 1
resume: Un prompt complet qui aurait permis de construire ce site de cours en une seule demande, et la façon dont il est construit.
---

# Pourquoi une seule requête

## L'idée

Ce site a été construit pas à pas, avec une validation à chaque étape. Ce cours rassemble toutes les décisions prises en chemin dans un seul prompt, qui permet de faire construire tout le site par une IA en une seule demande. Tout ce qui est propre à un compte GitHub est remplacé par des zones `{{...}}` à remplir : le même prompt sert donc pour d'autres dépôts.

Le prompt décrit le résultat attendu, pas les étapes. Il fixe le contrat de contenu, l'architecture, les pages, l'esthétique, la sécurité et le niveau de qualité, puis laisse l'IA découper le travail.

## Comment l'utiliser

1. Remplis chaque zone `{{...}}` du tableau ci-dessous, partout où elle apparaît dans le prompt. Un « Remplacer tout » dans ton éditeur suffit.
2. Ouvre une session d'agent de code (Claude Code par exemple) dans le dépôt du site, vide, avec le dépôt des cours placé au chemin indiqué.
3. Colle le prompt en une fois. L'IA travaille sans poser de question et termine par le compte rendu imposé.

Une zone laissée telle quelle n'arrête pas l'IA : elle prend l'exemple du tableau comme valeur par défaut et le signale dans « Décisions prises ».

## Ses limites

Une seule requête ne remplace pas les validations. Plusieurs choix du site (palette, interrupteur de thème, rythme du logo) sont nés de comparaisons visuelles. Le prompt les impose d'avance, alors qu'on les aurait peut-être faits autrement en les voyant.

# Le prompt complet

## Zones à remplir

| Zone | Ce qu'on y met | Exemple (valeur par défaut) |
| --- | --- | --- |
| `{{NOM_DU_SITE}}` | Nom affiché du site et des onglets | Cours |
| `{{COMPTE_GITHUB}}` | Ton compte ou ton organisation GitHub | TimmyWeatherhead |
| `{{DEPOT_SITE}}` | Nom du dépôt du site, aussi chemin de base de Pages | site-cours |
| `{{DEPOT_COURS}}` | Nom du dépôt des cours en Markdown | Cours |
| `{{CHEMIN_COURS}}` | Chemin du dépôt des cours vu depuis le dépôt du site | ../Cours |
| `{{BRANCHE}}` | Branche publiée des deux dépôts | main |
| `{{AUTEUR}}` | Auteur affiché dans les crédits | Timmy Weatherhead |
| `{{LICENCE_COURS}}` | Licence des cours | CC BY-SA 4.0 |
| `{{LICENCE_CODE}}` | Licence du code du site | MIT |
| `{{NIVEAUX}}` | Échelle des niveaux, du plus simple au plus avancé | Débutant, Intermédiaire, Avancé, Expert |
| `{{SECRET_PUBLICATION}}` | Nom du secret qui permet aux cours de republier le site | SITE_COURS_TOKEN |
| `{{VERSION_NODE}}` | Version de Node utilisée par la CI | 24 |

L'adresse du site se déduit des zones : `https://{{COMPTE_GITHUB}}.github.io/{{DEPOT_SITE}}/`, avec le compte en minuscules.

## Texte à copier

```text
# Mission : site statique de révision « {{DEPOT_SITE}} »

## Rôle et contexte

Tu es un développeur web senior, rigoureux sur la qualité, l'accessibilité et la sécurité.
Je suis développeur expérimenté mais débutant en web. Réponds-moi en français, en me tutoyant.

Cette demande est unique : réalise tout le travail en une fois, en autonomie, sans me poser
de question en cours de route. Ne t'arrête qu'une fois les critères d'acceptation remplis,
ou quand un blocage ne dépend que de moi ; dans ce cas, va le plus loin possible et
explique le blocage dans le compte rendu.

Paramètres du projet (zones {{...}}) :
- Nom du site : {{NOM_DU_SITE}}
- Compte GitHub : {{COMPTE_GITHUB}}
- Dépôt du site : https://github.com/{{COMPTE_GITHUB}}/{{DEPOT_SITE}} (dépôt courant, vide)
- Dépôt des cours : https://github.com/{{COMPTE_GITHUB}}/{{DEPOT_COURS}}, présent localement
  au chemin {{CHEMIN_COURS}} ; s'il est absent, clone-le à ce chemin s'il est public
- Branche publiée des deux dépôts : {{BRANCHE}}
- Adresse du site : https://{{COMPTE_GITHUB}}.github.io/{{DEPOT_SITE}}/ (compte en minuscules)
- Auteur : {{AUTEUR}} ; licence des cours : {{LICENCE_COURS}} ; licence du code : {{LICENCE_CODE}}
- Échelle des niveaux : {{NIVEAUX}}
- Secret de publication : {{SECRET_PUBLICATION}} ; Node {{VERSION_NODE}} en CI

Si une zone {{...}} est restée non remplie, prends la valeur d'exemple ci-dessus la plus
neutre (site-cours, Cours, ../Cours, main, MIT, CC BY-SA 4.0, Node LTS), continue, et
signale-le. L'ensemble des spécifications ci-dessous est impératif sauf mention contraire
« [souhaitable] ». Si une information manque ou est contradictoire, choisis l'option la
plus simple, applique-la, et liste-la dans le compte rendu sous « Décisions prises ».

## Objectif et critères d'acceptation

Construis, teste et prépare la publication d'un site statique de révision qui publie les
cours Markdown de {{DEPOT_COURS}}. La mission est terminée quand toutes ces conditions sont
vérifiées :

1. `npm run check` (lint, format, vue-tsc, tests) passe sans erreur.
2. `npm run build` produit un site complet à partir des cours présents dans
   {{CHEMIN_COURS}}, et `npm run content` génère le contenu sans avertissement (ou avec, si
   les cours sont imparfaits — voir contrat de contenu).
3. Les workflows GitHub Actions sont présents, épinglés par SHA, et prêts à être poussés ;
   je n'ai plus qu'à activer Pages et créer le secret {{SECRET_PUBLICATION}}.
4. Les tests couvrent : unitaire, intégration, accessibilité (axe sur chaque page),
   contraste AA des deux thèmes, CSP et épinglage des actions.
5. Un compte rendu en français est livré au format défini en fin de prompt.

## 1. Acteurs

- **Visiteur** : anonyme, sans compte. Ses réglages (thème, taille du texte) restent dans
  son navigateur (localStorage).
- **Admin** : {{AUTEUR}} seul, hors du site. Il écrit les cours avec Git ; la CI reconstruit
  et republie. Aucune page d'administration, aucun backend.

## 2. Contrat de contenu (dépôt {{DEPOT_COURS}})

- **Structure** : `matiere/chapitre/cours.md`. Matière et chapitre viennent des dossiers ;
  nom d'affichage dérivé du nom de dossier (minuscules, tirets, sans accents).
- **Un `.md` est un cours** exactement quand son front matter a une clé `titre`.
  `README.md` et tout `.md` sans titre sont ignorés et signalés dans le rapport.
- **Front matter** (YAML restreint : `clé: valeur`, entier, liste plate `[a, b]`) :
  - `titre` (obligatoire) ;
  - `tags`, `resume`, `serie` (versions d'un même cours dans un chapitre) ;
  - `niveau` : une valeur de l'échelle ou une plage `debutant-expert` (deux niveaux
    séparés par un tiret) ;
  - `ordre` (entier, tri) ; `brouillon: oui` (non publié) ;
  - `matiere` et `chapitre` (remplacent les dossiers).
- **`index.md`** est le seul nom réservé. À la racine du dépôt des cours :
  `nom`, `description`, `niveaux: [{{NIVEAUX}}]`, `auteur: {{AUTEUR}}`,
  `licence: {{LICENCE_COURS}}`. Dans un dossier : `nom`, `ordre`, `description`. Un niveau
  inconnu est ajouté en fin d'échelle ; un nom de niveau contenant un tiret est refusé
  (les plages utilisent le tiret) ; les niveaux se comparent après slugify. Si l'`index.md`
  racine manque, crée-le dans {{CHEMIN_COURS}} avec ces valeurs, sans toucher aux cours.
- **Lecture tolérante** : un cours imparfait apparaît quand même, accompagné d'un
  avertissement `{ code, line, detail }` (codes kebab-case en anglais). Champ inconnu =
  avertissement, jamais un refus.
- **Corps des cours** : chapitres en `#`, sections en `##`, sans numéros (le site
  numérote). Images dans `img/` à côté du cours. Blocs de code avec un langage ;
  `python run` marque un bloc exécutable (exécution plus tard, hors périmètre ici).
- **Aucune valeur liée au contenu dans le code** : matières, chapitres, titres, tags,
  niveaux, ordre, auteur et licence des cours viennent des fichiers. Ajouter un dossier de
  cours suffit à le faire apparaître.

## 3. Build du contenu (Node, au build, pas à la visite)

- `npm run content` lit {{CHEMIN_COURS}} et écrit dans `public/content` :
  - `catalog.json` (matières, chapitres, cours triés par ordre puis nom, avec `schemaVersion`) ;
  - `courses/<id>.json` (HTML rendu) ;
  - `media/<matiere>/<chapitre>/` (images) ;
  - un index de recherche.
- **Rendu** : markdown-it avec `html: false`, titres décalés, numérotés et ancrés de façon
  unique ; highlight.js au build ; liens relatifs vers un autre `.md` réécrits en route
  `/cours/...` ; images réécrites vers `media/`. KaTeX chargé en différé, seulement si au
  moins un cours de maths est présent.
- **Rapport de build** en français dans le journal et dans `build-report.json` (artefact
  CI) ; option `--strict` qui échoue s'il y a des avertissements.
- **Outil** `tools/clean-content.mjs` (modes simulation, `--write`, `--check`) qui nettoie
  les cours : sommaires manuels, lignes `:::`, échappements Pandoc, numéros de titres,
  fences. Il ignore `README.md` et `index.md`.

## 4. Pages et navigation (Vue Router, base `/{{DEPOT_SITE}}/`)

- **En-tête** fixe sur ordinateur, qui se cache en descendant sous 64rem et revient au
  focus : logo animé (voir §6), lien « `~/` Tous les cours », bouton « Recherche »,
  interrupteur de thème, bouton « Aa » de taille du texte.
- **Accueil « {{NOM_DU_SITE}} »** : matières (h2), chapitres, cours en cartes (titre +
  résumé). Toute la carte est cliquable avec un seul lien (le titre étendu par `::after`) ;
  survol et focus clavier sur toute la carte.
- **`/matiere/<matiere>`** : la même liste réduite à une matière, son nom en titre et dans
  l'onglet. Matière inconnue → « Cette matière n'existe pas. »
- **Barre latérale « Catalogue »** (bouton « Menu » sur mobile) : matières (liens vers
  leur page), chapitres en police code, cours. La page affichée est marquée
  (`aria-current`).
- **Page d'un cours** `/cours/<matiere>/<chapitre>/<cours>` : fil d'Ariane, titre, sommaire
  à droite qui suit la section lue, versions d'une même série, niveau, étiquettes
  cliquables, auteur et licence (lus dans `index.md`), « Pour aller plus loin » (cours
  précédent, suivant, autres du chapitre).
- **Blocs de code** : les lignes longues passent à la ligne dans le cadre
  (`white-space: pre-wrap`, `overflow-wrap: anywhere`) ; un bloc encore trop large défile
  au clavier. Chaque bloc a un bouton « Copier » en haut à droite qui met le code seul dans
  le presse-papiers, puis affiche « Copié » 2 s (ou « Échec de la copie »).
- **`/recherche`** : recherche plein texte MiniSearch, filtres matière, chapitre,
  étiquette et niveau reflétés dans l'adresse
  (`?q=&matiere=&chapitre=&etiquette=&niveau=`), extraits sans code.
- **Titre d'onglet** : « `<page> · {{NOM_DU_SITE}}` ».
- **Fraîcheur** : le contenu (`catalog.json`, cours, index) est demandé avec
  `cache: 'no-cache'`, pour qu'une recharge montre la dernière publication malgré le cache
  de 10 minutes de GitHub Pages.

## 5. Esthétique « Aurore × Terminal »

- Thème sombre par défaut, clair au choix. Contraste AA vérifié par des tests sur les
  variables CSS des deux thèmes.
- Inter pour la lecture, JetBrains Mono pour les touches de code, polices hébergées sur le
  site (@fontsource).
- **Touches de code** (décoratives, masquées aux lecteurs d'écran) : « `~/` » dans
  l'en-tête, « `$ cd` » dans le fil d'Ariane, « `##` » devant les h2, « `#` » devant les
  étiquettes, « `//` » dans les crédits. Pas de raccourci Ctrl K.
- Halo de couleur, grille discrète, verre dépoli sur l'en-tête (72 %, blur 16px), titres
  de page en dégradé texte → accent → violet, cartes avec lueur au survol, blocs de code
  arrondis.
- **Interrupteur de thème** : bouton rond qui glisse du soleil (sombre) à la lune (clair),
  centré dans son ovale (`box-sizing: border-box`), sans texte visible, `role="switch"`.
- **Taille du texte** : bouton « Aa » ouvrant un menu Petite / Normale / Grande.

## 6. Icône d'onglet et logo

- **Favicon** : un cube en fil de fer qui devient sphère, en dégradé accent → violet.
  13 images SVG générées par `npm run favicon`, animées en JS sur une boucle de 4 s ;
  pause quand l'onglet est caché, fixe si `prefers-reduced-motion`.
- **Logo de l'en-tête** : le même dessin en SVG inline, dans le lien vers l'accueil. Il
  garde chaque forme 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89 puis 144 secondes (suite de
  Fibonacci), change en 0,6 s, puis la suite recommence. Au survol, il prend l'autre
  forme, la garde tant que la souris reste, puis revient et reprend son cycle là où il
  s'était arrêté. Masqué aux lecteurs d'écran ; fixe si `prefers-reduced-motion`.

## 7. Sécurité (recommandations ANSSI)

- CSP stricte et `Referrer-Policy: same-origin` en balises meta, injectées au build par un
  plugin Vite : `default-src 'self'`, pas de `data:`, pas de script inline,
  `assetsInlineLimit: 0`.
- Actions GitHub épinglées par SHA (version en commentaire), `persist-credentials: false`,
  permissions minimales.
- Aucun jeton dans le code, dans les messages de commit ni dans ta réponse : le secret
  {{SECRET_PUBLICATION}} est créé par moi.

## 8. Architecture et qualité

- Vue 3, TypeScript strict, Vite, Vue Router, Vitest (jsdom), ESLint + Oxlint, Prettier.
  CSS pur avec variables. Pas de Pinia. Le moins de bibliothèques possible (hors celles
  nommées dans ce prompt).
- **DDD en couches** : contextes (catalog maintenant ; study et exercises plus tard),
  chacun avec domain, application, infrastructure, ui. Dépendances vers l'intérieur ;
  domain et application sans Vue ni API du navigateur ; un contexte n'importe jamais un
  autre. ESLint vérifie ces règles. Dossiers communs `src/shared`, `src/app`, `tools/`.
- Code en anglais, interface en français, glossaire français ↔ anglais dans
  `docs/glossary.md`, README en français, licence {{LICENCE_CODE}}.
- **Tests d'abord** (unitaires et d'intégration), y compris accessibilité (axe sur chaque
  page), contraste, CSP et épinglage des actions.
- `npm run check` = lint, format, vue-tsc, tests. Hook pre-commit qui le lance, hook
  commit-msg qui impose les Conventional Commits (en-tête ≤ 72 caractères). Fins de
  ligne LF.
- Mobile first, responsive, accessible (clavier, lecteur d'écran, `prefers-reduced-motion`,
  `forced-colors`).

## 9. CI et publication

- **ci.yml** (dépôt {{DEPOT_SITE}}) : Node {{VERSION_NODE}}, check, build en récupérant
  {{COMPTE_GITHUB}}/{{DEPOT_COURS}} à côté du site, `npm audit --omit=dev`, rapport de
  contenu en artefact. Dependabot mensuel et groupé.
- **deploy.yml** (dépôt {{DEPOT_SITE}}) : GitHub Pages à chaque push sur {{BRANCHE}},
  déclenchement manuel (« Run workflow »), et événement `repository_dispatch`
  « cours-updated ».
- **publish-site.yml** (dépôt {{DEPOT_COURS}}, fichier à me livrer prêt à copier) : envoie
  « cours-updated » à {{COMPTE_GITHUB}}/{{DEPOT_SITE}} à chaque push sur {{BRANCHE}}, avec le
  secret {{SECRET_PUBLICATION}} (jeton fin limité au dépôt du site, droit « Contents » en
  écriture, expiration un an).

## 10. Hors périmètre (ne pas implémenter)

Favoris, progression, annotations, export JSON ; exercices, quiz et flashcards ; export
PDF ; hors ligne (PWA) ; dépôt des cours privé ; exécution Python (Pyodide) ; mentions
légales ; mesure d'audience (jamais).

## Démarche attendue

1. Remplace d'abord mentalement chaque zone {{...}} par sa valeur, et vérifie leur
   cohérence (base Vue Router, adresse du site, noms des dépôts dans les workflows).
2. Explore {{CHEMIN_COURS}} pour connaître les cours réels avant d'écrire le build de
   contenu. Si le dépôt est absent ou vide, construis quand même tout le reste avec des
   données d'exemple clairement identifiées, et signale-le.
3. Suis l'ordre des sections : contrat de contenu → build de contenu → architecture →
   pages → esthétique → sécurité → CI. Les tests précèdent le code qu'ils valident.
4. Travaille par commits conventionnels, un par livrable cohérent, sur {{BRANCHE}} en local.
5. Ne pousse et ne publie rien toi-même : prépare tout, la mise en route finale m'appartient.

## Compte rendu (format imposé)

Termine par un compte rendu en français, en me tutoyant, avec ces sections :

1. **Ce qui est fait** — par section du prompt, avec les fichiers clés.
2. **Ce que tu as vérifié** — commandes exécutées et résultats (check, build, tests).
3. **Ce que tu n'as pas pu vérifier** — et pourquoi.
4. **Décisions prises** — chaque ambiguïté résolue, chaque zone {{...}} restée vide, et
   l'option retenue.
5. **Ce qu'il me reste à faire** — pousser les deux dépôts, activer GitHub Pages
   (source : GitHub Actions) sur {{DEPOT_SITE}}, créer le jeton fin et le secret
   {{SECRET_PUBLICATION}} dans {{DEPOT_COURS}}, copier `publish-site.yml` dans
   {{DEPOT_COURS}}, toute autre étape manuelle.
```

# Comment le prompt est construit

## Le résultat avant les étapes

Le prompt commence par ce qui doit exister à la fin : un site complet, testé et publié. Les étapes restent libres, mais les règles qui ne se négocient pas sont écrites : tests d'abord, `npm run check` vert, aucun contenu codé en dur.

## Les règles du contenu d'abord

Le contrat du dépôt `Cours` vient avant les pages. Tout le reste en dépend : un cours n'existe que s'il a un `titre`, et ajouter un dossier doit suffire à le publier.

## Des choix précis plutôt que des goûts

Chaque choix d'interface est écrit avec ses valeurs : 72 % et 16 px pour le verre dépoli, 0,6 s pour un changement de forme, la suite de Fibonacci jusqu'à 144 s. Une valeur précise évite une interprétation.

## Des zones à remplir

Les noms de compte, de dépôts, de branche, l'auteur et les licences sont des zones `{{...}}`, rassemblées en tête du prompt. Une zone oubliée n'arrête pas l'IA : elle prend la valeur par défaut et le signale, pour que la demande reste unique.

## Ce qui n'est pas demandé

La dernière section liste ce qui reste hors périmètre. Sans elle, une IA pourrait improviser des favoris, un export PDF ou une mesure d'audience que personne n'a validés.
