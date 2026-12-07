# Prompts

Ce fichier sert à la page **Prompts** du site : elle rassemble tous les prompts qui ont servi à créer le site et ses cours, pour que chacun puisse les lire, les copier et les donner à une IA.

Un groupe par titre `## Nom`, puis une ligne par clé :

- `description` : une phrase qui présente le groupe ;
- `en-tête` : `garder` pour copier le fichier avec son en-tête `--- … ---` (les agents de Claude Code en ont besoin), `retirer` sinon (par défaut) ;
- `prompt` : un lien vers un fichier du dépôt, un par ligne ; le site prend le résumé dans son en-tête (`resume` ou `description`), sinon dans son premier paragraphe.

Le vérificateur (`tools/check_format.py`) contrôle ce format, que chaque fichier existe et qu'aucun prompt du dépôt n'est oublié (motifs `patterns` de la section `prompts` de `tools/format-rules.json`) : un nouvel agent ou un nouveau prompt de parcours doit être ajouté ici.

## Recréer le site

- description : Le prompt qui recrée ce site et son dépôt de cours en une seule requête, à remplir avec tes propres dépôts.
- prompt : [Créer un site de cours en une seule requête](informatique/prompt/site-cours-en-une-requete.md)

## Écrire un cours

- description : Les prompts à donner à une IA pour écrire un nouveau cours d'une matière, avec toutes ses règles de mise en page, et le gabarit du fichier à produire.
- prompt : [Prompt de rédaction des cours de maths](mathematiques/parcours/prompt-redaction-cours.md)
- prompt : [Gabarit de chapitre de maths](mathematiques/parcours/modele-chapitre.md)
- prompt : [Prompt de rédaction des cours de management de projet](management-de-projet/parcours/prompt-redaction-cours.md)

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
- prompt : [Guide de l'agent rédacteur de résistance des matériaux](guide-redaction/rdm/README.md)
- prompt : [Guide de l'agent éléments finis](guide-redaction/elements-finis/README.md)
- prompt : [Guide de l'agent humaniseur](guide-redaction/humaniseur/README.md)
- prompt : [Humaniser un cours en français](guide-redaction/humaniseur/fr.md)
- prompt : [Guide de l'agent texte français](guide-redaction/texte-fr/README.md)
- prompt : [Guide de l'agent lecture à voix haute](guide-redaction/lecture/README.md)
