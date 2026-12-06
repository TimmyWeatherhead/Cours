# Agent humaniseur

L'agent humaniseur relit les cours écrits par IA pour qu'ils se lisent comme ceux d'un vrai professeur. Il change la manière de dire, jamais ce qui est dit.

Il est inscrit au registre des agents, `tools/agents.json`, sous l'identifiant `humaniseur`.

## Sa place parmi les agents

L'ordre de passage sur un cours est fixé par le champ `after` du registre :

1. **Agent prof** (3 passes) : programme officiel, ton, vocabulaire, démonstrations.
2. **Agent humaniseur** (3 passes) : rythme, transitions, tics d'IA retirés.
3. **Vérificateurs** (calcul littéral, puis Python) : calculs refaits, démonstrations relues.

Le humaniseur peut corriger un cours après le prof sans que le prof repasse (`amends`). Les vérificateurs peuvent corriger après le humaniseur sans qu'il repasse.

## Les trois passes

- **Passe 1, tics.** Formules creuses, emphase, antithèses dramatiques, échauffements, récapitulatifs et traces de robot retirés, sans les remplacer par d'autres.
- **Passe 2, rythme.** Phrases de plus de 30 mots coupées, longueurs alternées, symétries cassées, transitions naturelles, un exemple concret à la place de chaque abstraction.
- **Passe 3, lecture à voix haute et fidélité.** Le texte relu comme le professeur le dirait en classe. Formules, nombres, code, liens et titres identiques.

## Les outils

Le rapport d'un cours : tics, phrases trop longues, paragraphes au rythme plat, lisibilité.

```bash
python3 tools/humanizer.py mathematiques/fil-3-trigonometrie/nombres-complexes.md
```

Le contrôle du sens, entre la version d'avant et celle d'après :

```bash
git show HEAD:mathematiques/fil-3-trigonometrie/nombres-complexes.md > /tmp/avant.md
python3 tools/humanizer.py --compare /tmp/avant.md mathematiques/fil-3-trigonometrie/nombres-complexes.md
```

L'enregistrement de chaque passe, une fois le cours relu :

```bash
python3 tools/agent_pass.py humaniseur mathematiques/fil-3-trigonometrie/nombres-complexes.md "Passe 1 : 2 antithèses retirées, 3 phrases coupées."
```

## Ce que vérifie `check_format.py`

Pour les dossiers listés dans `format-rules.json`, section `humanizer.folders` :

| Code | Gravité | Règle |
|---|---|---|
| `tic-ia` | erreur | aucune expression de la liste `tics` de la langue du cours |
| `tic-ia-frequent` | avertissement | un mot de la liste `watch` au plus `max_per_course` fois par cours |
| `phrase-longue` | erreur | aucune phrase de plus de 30 mots (une formule compte pour un mot) |
| `rythme` | avertissement | pas de paragraphe de 4 phrases ou plus aux longueurs presque égales |
| `agents` | erreur | les 3 passes du humaniseur, après toutes celles du prof |
| `sens-modifie` | erreur | chaque passe garde l'empreinte des invariants de la passe précédente |
| `langue` | erreur | la langue du cours a son guide |

Les invariants sont l'en-tête, les titres, les formules, les nombres, le code, les adresses des liens et les étiquettes de structure (« **Données.** », « **Conclusion.** »). `tools/agent_pass.py` enregistre leur empreinte à chaque passe.

## Les langues

La langue d'un cours est le champ `langue` de son en-tête, `fr` sinon. Chaque langue a :

- un guide dans ce dossier : [`fr.md`](fr.md) pour le français ;
- ses règles dans `format-rules.json`, sous `humanizer.languages.<langue>` : liste des tics, mots surveillés, longueur maximale des phrases, formule de lisibilité.

L'anglais et les autres langues viendront plus tard. Pour en ajouter une : écrire `<langue>.md` ici, ajouter sa section dans `humanizer.languages`, l'ajouter à `languages` dans le registre, et ses tests dans `tests/test_humanizer.py`.

## Sources

- Believemy, [Humaniser un texte IA : la méthode complète](https://believemy.com/fr/r/humaniser-un-texte-ia-la-methode-complete) : marqueurs de la machine, sept gestes de réécriture, phrases de moins de 25 mots, paragraphes de 60 mots au plus.
- JustDone, [Best AI humanizer](https://justdone.com/blog/ai/best-ai-humanizer) : restructurer plutôt que remplacer par des synonymes, garder le sens et la précision technique, travailler paragraphe par paragraphe.
- Pangram, [Guide pour repérer l'écriture IA](https://www.pangram.com/fr/blog/comprehensive-guide-to-spotting-ai-writing-patterns) : mots, structures, ton et répétitions typiques.
- P. Pillitteri, [9 signes de l'écriture IA](https://pasqualepillitteri.it/fr/news/11196/nouveau-em-dash-9-signes-ecriture-ia) : antithèse « ce n'est pas X, c'est Y », auto-applaudissement, tout par trois, récapitulatif final.
- [Mots typiques de l'IA à éviter](https://gpt-watermark-remover.com/fr/blog/mots-typiques-ia-eviter) : transitions creuses, intensificateurs, ouvertures de paragraphe en français.
- Direction interministérielle de la transformation publique, [langage clair](https://www.modernisation.gouv.fr/files/2024-04/support_presentation_webinaire_langageclair.pdf) : une idée par phrase, voix active, mots familiers, l'essentiel en tête.
- Kandel et Moles (1958), adaptation française de l'indice de Flesch, citée par [Quantifying French Document Complexity](https://arxiv.org/pdf/2208.12924).
