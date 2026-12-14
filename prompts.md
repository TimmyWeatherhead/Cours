# Prompts

Ce fichier est le registre interne des prompts du dépôt : les agents et les guides dont ont besoin le vérificateur et l'action GitHub des agents. Il n'est plus publié sur le site (choix de Timmy, 13 décembre 2026) ; les autres prompts sont rangés hors ligne.

Un groupe par titre `## Nom`, puis une ligne par clé :

- `description` : une phrase qui présente le groupe ;
- `en-tête` : `garder` pour copier le fichier avec son en-tête `--- … ---` (les agents de Claude Code en ont besoin), `retirer` sinon (par défaut) ;
- `prompt` : un lien vers un fichier du dépôt, un par ligne.

Le vérificateur (`tools/check_format.py`) contrôle ce format, que chaque fichier existe et qu'aucun prompt du dépôt n'est oublié (motifs `patterns` de la section `prompts` de `tools/format-rules.json`) : un nouvel agent ou un nouveau prompt de parcours doit être ajouté ici.

## Écrire un cours

- description : Le guide de l'agent rédacteur pour écrire un cours de maths, avec toutes ses règles de mise en page, et le gabarit du fichier à produire.
- prompt : [Prompt de rédaction des cours de maths](mathematiques/parcours/prompt-redaction-cours.md)
- prompt : [Gabarit de chapitre de maths](mathematiques/parcours/modele-chapitre.md)

## Agents IA

- description : Les agents spécialisés de Claude Code qui écrivent, réécrivent et vérifient les cours. Chaque fichier se copie tel quel dans le dossier .claude/agents/ d'un projet ; il est généré depuis le registre tools/agents.json.
- en-tête : garder
- prompt : [Agent rédacteur](.claude/agents/redacteur.md)
- prompt : [Agent rédacteur de résistance des matériaux](.claude/agents/redacteur-rdm.md)
- prompt : [Agent éléments finis](.claude/agents/elements-finis.md)
- prompt : [Agent prof](.claude/agents/prof.md)
- prompt : [Agent sources](.claude/agents/sources.md)
- prompt : [Agent humaniseur](.claude/agents/humaniseur.md)
- prompt : [Agent texte français](.claude/agents/texte-fr.md)
- prompt : [Agent schémas](.claude/agents/schemas.md)
- prompt : [Agent vérificateur (calcul littéral)](.claude/agents/verificateur.md)
- prompt : [Agent vérificateur de Python](.claude/agents/verificateur-python.md)
- prompt : [Agent lecture à voix haute](.claude/agents/lecture.md)

## Guides des agents

- description : Les guides que lisent les agents avant de travailler : comment un cours doit parler, ce que chaque relecteur contrôle et les commandes qui le prouvent.
- prompt : [Guide de rédaction des cours](guide-redaction/README.md)
- prompt : [Ordonnancement et structure d'un cours pour l'affichage web](guide-redaction/ordonnancement-structure-cours-pour-affichage-web.md)
- prompt : [Gestionnaire des prompts de cours](guide-redaction/gestionnaire-des-prompts-cours.md)
- prompt : [Guide de l'agent rédacteur de résistance des matériaux](guide-redaction/rdm/README.md)
- prompt : [Guide de l'agent éléments finis](guide-redaction/elements-finis/README.md)
- prompt : [Guide de l'agent humaniseur](guide-redaction/humaniseur/README.md)
- prompt : [Humaniser un cours en français](guide-redaction/humaniseur/fr.md)
- prompt : [Guide de l'agent texte français](guide-redaction/texte-fr/README.md)
- prompt : [Guide de l'agent lecture à voix haute](guide-redaction/lecture/README.md)
