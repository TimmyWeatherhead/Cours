# Agent lecture à voix haute

Le site lit les cours à voix haute : bouton « $ écouter » sous « $ réviser », puis un lecteur flottant avec une barre de progression à faire glisser. On choisit une voix de femme, d'homme ou une autre voix de synthèse, et la vitesse. La voix est calculée dans le navigateur du visiteur, avec Piper, eSpeak NG et ONNX Runtime Web servis par le site. Aucun autre site n'est contacté.

## Ce que fait l'agent

1. **Les voix** : il tient à jour le registre des voix du site, `config/voices.json` du dépôt site-cours (réservé à l'admin). Il ne propose qu'une voix dont la licence libre est **prouvée** :
   - la fiche officielle de la voix (`MODEL_CARD`) donne une licence de la liste acceptée (CC0, CC BY 4.0, CC BY-SA 4.0) ;
   - la voix est **entraînée de zéro** sur ces données. Une voix « affinée » à partir d'une autre garde une part de l'autre voix : elle est refusée tant que la licence de cette voix de base n'est pas prouvée ;
   - la révision des fichiers est figée : un fichier ne peut pas changer sous le même nom.

   Ces contrôles sont automatiques (`npm run voices -- check` dans site-cours), avec leurs tests. Ils tournent à chaque PR et avant chaque publication. Le genre affiché (Femme, Homme) est aussi vérifié : la CI mesure la hauteur de chaque voix sur une phrase lue.
2. **La passe sur un cours** (facultative) : l'agent relit le cours comme un auditeur qui ne voit pas la page.
   - Sigles, abréviations et symboles hors formule doivent rester compréhensibles à l'oral ; sinon, il propose une écriture qui se lit bien (par exemple « numéro 2 » plutôt que « n° 2 » quand le guide du texte français le permet).
   - Formules : elles sont lues en mots à partir de KaTeX (carré, cube, puissance, fraction, racine, indice). Une formule écrite en texte simple, hors `$…$`, est signalée.
   - Une information donnée seulement par un dessin ou une couleur doit aussi être dite dans le texte ou dans la légende.

   L'agent ne change jamais le sens : formules, nombres, code, liens et titres restent identiques.

## Sources refusées et pourquoi (vérifié le 2026-12-06)

- **Voix de films** : la bande-son est protégée par le droit d'auteur, et la voix d'une personne est protégée comme un attribut de sa personnalité.
- **Musely, Speechify** : ce sont des services commerciaux à compte. Leurs pages disent que l'audio généré appartient à l'utilisateur, mais leurs conditions ne disent rien d'une redistribution, et aucun contrôle automatique ne peut le prouver.
- **La Sonothèque, no-copyright-music et banques de sons** : bruitages et musique, pas des voix.
- **Voix Piper françaises exclues** : siwis (base hifi_tts_92, dont l'entraînement n'est pas publié), upmc (affinée depuis lessac, licence de recherche Blizzard 2013), gilles et mls_1840 (affinées depuis Ryan, CC BY-NC-SA 4.0), tom (AGPLv3).
- **Voix retenue** : `fr_FR-mls-medium`, du jeu Multilingual LibriSpeech, tiré des livres audio LibriVox (CC BY 4.0, entraînée de zéro, 125 lecteurs).
