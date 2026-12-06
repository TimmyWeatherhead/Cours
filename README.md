## Cours

Mes cours de révision en Markdown, publiés sur
**[timmyweatherhead.github.io/site-cours](https://timmyweatherhead.github.io/site-cours/)**.

## Règle : chaque règle de rédaction est vérifiée par un test

Toute règle de mise en forme des cours (sections, formules, schémas, dessins…)
est écrite dans le vérificateur `tools/check_format.py`, avec au moins un test
dans `tests/test_check_format.py`. Une nouvelle règle n'existe que lorsque son
contrôle et son test existent.

- Vérifier les cours : `python3 tools/check_format.py .` (0 erreur exigée avant tout envoi). Il contrôle aussi que chaque lien vers un autre cours mène à un fichier qui existe.
- Tester le vérificateur : `python3 -m unittest discover -s tests -v`.
- La CI (`.github/workflows/check-format.yml`) lance les deux à chaque PR et push sur main.
- L'inventaire de tous les tests est dans [`tests/README.md`](tests/README.md).

## Niveaux de lecture

Un visiteur peut lire un cours à une classe plus simple que la sienne (de la 3ème au BAC+3) :

- `index.md` (racine) liste les classes dans le champ `classes` ; chaque cours de maths a son champ `classe` ;
- `glossaire.md` (racine) est le glossaire commun : pour chaque mot, la classe où il est appris et une définition par classe ; le site colore le mot et affiche la définition au survol ou au toucher ;
- le site propose d'abord les cours de la ligne « **Vient de** » entre la classe du lecteur et celle du cours ;
- une sous-partie `## Approfondissement : <titre>` est repliée pour un lecteur d'une classe plus simple.

Le vérificateur contrôle la classe des cours, le format du glossaire et le titre des approfondissements.

## Règles de code des outils

Les outils du dépôt (`tools/`) suivent les mêmes règles que le site :

- code, noms et commentaires en anglais ; messages affichés en français ;
- aucune valeur liée au contenu dans le code : sections, classes, palette, repères du gabarit… sont dans `tools/format-rules.json` ;
- le test est écrit avant le code ; chaque test a une phrase en français qui dit ce qu'il vérifie (elle sert à l'inventaire) ;
- commits au format conventionnel (`feat:`, `fix:`, `docs:`, `test:`, `ci:`…), auteur Marklhor seul ;
- la CI passe avant toute fusion.
