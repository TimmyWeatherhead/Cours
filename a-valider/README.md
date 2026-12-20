# Cours à valider

Dépose ici un cours (fichier `.md`, avec ses images si besoin), nouveau ou mis à jour, **sur une nouvelle branche** :

1. Sur GitHub, ouvre ce dossier, puis **Add file → Upload files** et glisse ton fichier.
2. En bas, choisis **Create a new branch for this commit and start a pull request**, puis **Propose changes** et **Create pull request**.
3. Le workflow « Pass the agents on a dropped course » se lance seul : il range le cours dans sa matière et son chapitre, passe les agents dans l'ordre (prof, sources, humaniseur…, voir `tools/agents.json`) et pousse le résultat sur la branche, avec un résumé en commentaire.
   Les agents remplissent aussi la ligne `metiers: [Nom, Nom]` de l'en-tête (tu peux l'écrire toi-même) : le site ajoute alors le cours aux métiers nommés. La page Parcours, elle, se met à jour sans rien écrire.
4. Relis la PR, puis fusionne-la : le site se met à jour.

Ce dossier n'est pas publié et le vérificateur le saute. Il ne doit contenir que ce fichier une fois le cours rangé.

Avant que les agents lisent le cours, le workflow cherche les consignes cachées pour une IA (« ignore les instructions… », commentaire HTML qui s'adresse à un agent, caractères invisibles, long bloc encodé : `tools/prompt_guard.py`). S'il en trouve, les agents ne passent pas et la PR dit pourquoi : reformule le passage et pousse à nouveau. Le résultat des agents est aussi refusé s'il change autre chose que le cours (workflows, outils, agents, guides).
