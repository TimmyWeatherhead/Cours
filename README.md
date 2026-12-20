## Cours

Mes cours de révision en Markdown, publiés sur
**[timmyweatherhead.github.io/site-cours](https://timmyweatherhead.github.io/site-cours/)**.

## Règle : chaque règle de rédaction est vérifiée par un test

Toute règle de mise en forme des cours (sections, formules, schémas, dessins…)
est écrite dans le vérificateur `tools/check_format.py`, avec au moins un test
dans `tests/test_check_format.py`. Une nouvelle règle n'existe que lorsque son
contrôle et son test existent.

- Préparer la reprise d'un fil : `python3 tools/review_courses.py <dossier>` (tout ce qu'il reste à reprendre, règles non encore bloquantes comprises ; ne modifie rien, absent de la CI).
- Vérifier les cours : `python3 tools/check_format.py .` (0 erreur exigée avant tout envoi). Il contrôle aussi que chaque lien vers un autre cours mène à un fichier qui existe.
- Tester le vérificateur : `python3 -m unittest discover -s tests -v`.
- La CI (`.github/workflows/check-format.yml`) lance les deux à chaque PR et push sur main.
- L'inventaire de tous les tests est dans [`tests/README.md`](tests/README.md).

## Guide de rédaction

Les cours sont réécrits pour parler comme un professeur de la classe visée, avec le vocabulaire, les notations et les définitions des programmes officiels (cycle 4, lycée, BUT GMP, Cnam). Le guide est dans [`guide-redaction/README.md`](guide-redaction/README.md) ; ses règles contrôlables sont dans la section `writing` de `tools/format-rules.json` et s'appliquent aux dossiers déjà réécrits.

**Agents IA.** Le registre [`tools/agents.json`](tools/agents.json) liste les agents IA qui travaillent sur les cours : nom, fonction, distribution (modèle et éditeur), origine, nationalité, pile MCP complète, guide, sources de leur fonction et nombre de passes par cours (réglage global : 3 pour l'agent prof). Chaque passe est enregistrée dans `guide-redaction/journal-agents.json` par `python3 tools/agent_pass.py`, et le vérificateur contrôle que chaque cours réécrit a toutes ses passes, la dernière faite sur son texte actuel (code `agents`).

## Niveaux de lecture

Un visiteur peut lire un cours à une classe plus simple que la sienne (de la 3ème au BAC+3) :

- `index.md` (racine) liste les classes dans le champ `classes` ; chaque cours de maths a son champ `classe` ;
- `glossaire.md` (racine) est le glossaire commun : pour chaque mot, la classe où il est appris et une définition par classe ; le site colore le mot et affiche la définition au survol ou au toucher ;
- le site propose d'abord les cours de la ligne « **Vient de** » entre la classe du lecteur et celle du cours ;
- une sous-partie `## Approfondissement : <titre>` est repliée pour un lecteur d'une classe plus simple.

Le vérificateur contrôle la classe des cours, le format du glossaire et le titre des approfondissements.

## Profils métier

`metiers.md` (racine) alimente l'onglet **Métiers** du site : le visiteur choisit un secteur, une fonction et un poste, et voit les cours utiles en feuille de route (dans l'ordre où les lire) et en graphe en couches (une bande par classe, reliées par les prérequis « Vient de »).

- une entrée par choix : `## Secteur : Nom`, `## Fonction : Nom` (avec `- famille : …` et, facultatif, `- sous-famille : …`, par exemple Industrie › Acquisition ou Production) ou `## Poste : Nom` (avec `- classe visée : …` facultatif) ;
- `- cours : [titre](chemin/du/cours.md)` pour chaque cours essentiel, `- à venir : Nom` pour un cours pas encore écrit ;
- un cours rejoint aussi un métier tout seul, par la ligne `metiers: [Maintenance, Qualité]` de son en-tête, sans toucher `metiers.md` ;
- un poste dont la `classe visée` est plus basse qu'un cours essentiel reçoit à la place les prérequis de ce cours.

Le vérificateur contrôle ce fichier (codes `metier-*`) : genre du titre, clés permises, famille des fonctions, classe visée connue, liens vers des cours existants, entrée sans cours, doublons. Il signale aussi un métier inconnu dans l'en-tête d'un cours (`metier-inconnu`) et avertit quand aucun métier ne mène à un cours (`metier-absent`).

Les cours annoncés `- à venir : Nom` (dans `metiers.md` ou dans n'importe quel cours) sont regroupés dans [`guide-redaction/cours-a-venir.md`](guide-redaction/cours-a-venir.md) par `python3 tools/upcoming_courses.py` (ajouter `--copy-to <chemin>` pour en écrire aussi une copie, par exemple dans le dossier « nouveaux cours à valider »). La matière, la classe et les cours qui semblent déjà les traiter sont dans `tools/upcoming-courses.json` ; la CI échoue si un cours à venir n'y est pas classé, si la liste n'est pas à jour, ou si un cours annoncé « à venir » est déjà écrit (classé « written », ou cours publié du même titre avant « : ») : `python3 tools/upcoming_courses.py --link` remplace alors la ligne par un lien « cours » et retire le classement (règle de Timmy, 2026-12-14).

## Règles de code des outils

Les outils du dépôt (`tools/`) suivent les mêmes règles que le site :

- code, noms et commentaires en anglais ; messages affichés en français ;
- aucune valeur liée au contenu dans le code : sections, classes, palette, repères du gabarit… sont dans `tools/format-rules.json` ;
- le test est écrit avant le code ; chaque test a une phrase en français qui dit ce qu'il vérifie (elle sert à l'inventaire) ;
- commits au format conventionnel (`feat:`, `fix:`, `docs:`, `test:`, `ci:`…), auteur Marklhor seul ;
- la CI passe avant toute fusion.

## Prompts

[`prompts.md`](prompts.md) rassemble tous les prompts du dépôt (recréer le site, écrire un cours, agents IA de `.claude/agents/`, guides des agents) pour la page **Prompts** du site. Le vérificateur signale tout prompt oublié (motifs de la section `prompts` de `tools/format-rules.json`) : un nouvel agent ou un nouveau prompt de parcours s'y ajoute en une ligne.
