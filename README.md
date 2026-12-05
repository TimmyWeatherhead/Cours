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
