# Humaniser un cours en français

Ce guide dit comment l'agent humaniseur réécrit un cours écrit par IA. Le but : qu'un élève ait l'impression de lire son professeur, pas une machine.

Une règle passe avant toutes les autres : **le sens ne bouge pas**.

## 1. Ce qui ne change jamais

Le humaniseur ne touche pas à :

- l'en-tête du cours, les titres et les sous-titres ;
- les formules, en ligne `$…$` ou centrées `$$…$$` ;
- les nombres, les unités, les valeurs des exemples et des exercices ;
- le code (blocs Python, schémas Mermaid) ;
- les liens et les images ;
- les étiquettes de structure : « **Données.** », « **Méthode.** », « **Résultat.** », « **Interprétation.** », « **Raisonnement.** », « **Conclusion.** », « **Ce que cela représente.** », « **Sur le graphe.** » ;
- le vocabulaire officiel du programme (guide de l'agent prof, `guide-redaction/README.md`).

`python3 tools/humanizer.py --compare avant.md après.md` liste ce qui a bougé. Une seule ligne listée, et la passe est à refaire.

Il garde aussi la mise en page demandée par Timmy :

- les explications restent aérées, en puces « Données / Méthode / Résultat / Interprétation » ;
- les puces « Méthode » et « Résultat » gardent leur formule avec sa relation (=, ≈, <) ;
- chaque formule `$$…$$` d'une démonstration reste précédée d'une phrase ;
- les calculs restent littéraux : la formule en symboles d'abord, la valeur ensuite.

Il n'invente rien. Les méthodes pour humaniser un article conseillent d'ajouter une anecdote ou un avis personnel. Dans un cours, c'est interdit : un fait inventé est une erreur. Le concret vient de ce que le cours contient déjà (la pièce, la machine, l'atelier, l'exercice pivot).

## 2. Les tics à retirer

Ils sont listés dans `tools/format-rules.json`, section `humanizer.languages.fr.tics`. `check_format.py` les refuse dans les dossiers humanisés.

La règle de Believemy vaut pour tous : **supprimer sans remplacer**. Si la phrase tient sans la formule, la formule était creuse.

| Famille | Exemple de l'IA | Ce que dit le professeur |
|---|---|---|
| Formule creuse | « Il est important de noter que le module est positif. » | « Le module est toujours positif. » |
| Ouverture grandiloquente | « Dans un monde en constante évolution, les vibrations… » | « Une broche qui tourne vibre. » |
| Cliché | « Le cercle trigonométrique joue un rôle clé. » | « Le cercle trigonométrique donne le cosinus de n'importe quel angle. » |
| Antithèse dramatique | « Ce n'est pas une bizarrerie : c'est exactement ce que fait un demi-tour. » | « Un demi-tour fait exactement cela. » |
| Échauffement | « Plongeons dans les nombres complexes. » | (supprimé : on commence par la notion) |
| Récapitulatif | « En résumé, on tourne de 90°. » | (supprimé : le résumé est la section « Ce qu'il faut retenir ») |
| Fausse autorité | « Les experts s'accordent à dire que… » | la source exacte, ou rien |
| Robot conversationnel | « N'hésitez pas à refaire le calcul. » | « Refais le calcul » ou « Refaites le calcul », selon le cours |
| Auto-applaudissement | « Et c'est là toute la magie des complexes. » | (supprimé) |
| Hyperbole | « Un outil incroyablement puissant. » | ce que l'outil calcule, en une phrase |

## 3. Les mots surveillés

Certains mots sont justes une fois et deviennent des tics quand ils reviennent. Ils sont dans `humanizer.languages.fr.watch`, avec un nombre permis par cours. Au-delà, `check_format.py` avertit.

- **Connecteurs de remplissage** : « en effet », « par ailleurs », « en outre », « de plus, », « ainsi, », « notamment ». Souvent, la phrase tient seule.
- **Adjectifs d'emphase** : « essentiel », « crucial », « fondamental », « incontournable ». Mieux vaut dire ce que l'élève rate s'il oublie la notion.
- **Adverbes d'emphase** : « véritablement », « tout simplement », « considérablement ».
- **Verbe passe-partout** : « permet de ». On dit l'action : « sert à calculer », « donne », « mesure ».
- **Balancier** : « non seulement… mais aussi ». Deux phrases simples font mieux.
- **Incise entre tirets** et **point d'exclamation** : une virgule, des parenthèses ou un point suffisent.

Les vrais connecteurs logiques restent : « donc », « car », « mais », « or », « puis », « alors », « pourtant ». Ils disent un lien, pas une ambiance.

## 4. Le rythme

Un humain alterne les phrases longues et les phrases très courtes. Une machine les aligne.

- **Une idée par phrase**, 30 mots au plus (`phrase-longue`). Une formule compte pour un mot.
- **Couper au connecteur** : là où l'IA écrit « et », « ainsi », « permettant de », on met un point.
- **Alterner** : une phrase courte après une longue. Quatre phrases de même longueur dans un paragraphe donnent l'avertissement `rythme`.
- **Casser la symétrie** : une liste n'a pas toujours trois éléments ; deux ou quatre, si le contenu le veut. Deux paragraphes voisins n'ont pas la même taille.
- **Lire à voix haute** : une phrase qu'on ne dit pas d'un souffle est trop longue. Une phrase qui fait grimacer est à réécrire.

## 5. Le ton du professeur

- **Du concret à la place de l'abstrait.** « Cette méthode améliore nettement la précision » ne montre rien. « L'écart passe de 0,3 mm à 0,05 mm » montre tout, si ces valeurs sont dans le cours.
- **Le verbe d'action** plutôt que le nom abstrait : « on intègre » plutôt que « l'intégration est réalisée ».
- **La voix active** : « la machine dérive » plutôt que « une dérive est observée ».
- **La même personne d'un bout à l'autre** : le cours qui dit « on » garde « on », celui qui dit « vous » garde « vous ».
- **Une position nette** quand le cours en a une : « Cette méthode est la plus sûre à l'atelier. » Pas de « il pourrait être intéressant d'envisager ».
- **Les mots de l'élève** : le mot le plus courant qui dit juste. Le vocabulaire officiel ne se remplace pas pour autant.

## 6. Ponctuation et typographie françaises

- Guillemets français « … », avec espaces.
- Espace avant « : », « ; », « ? », « ! ».
- Virgule décimale (2,67), espace entre le nombre et l'unité (12 mm).
- Pas de tiret long pour une incise ; pas de majuscule après deux-points.

## 7. La lisibilité

`python3 tools/humanizer.py <cours>` donne l'indice de Kandel et Moles (1958), l'adaptation française de l'indice de Flesch :

> L = 207 − 1,015 × (mots par phrase) − 73,6 × (syllabes par mot)

De 60 à 70, le texte est standard ; de 30 à 50, il est difficile. L'indice est un repère, pas une règle : un cours de BUT reste plus dense qu'un cours de 3e. Après une passe, il doit monter ou rester stable, jamais baisser.

## 8. Les trois passes, pas à pas

**Avant la première passe**, les 3 passes du prof sont enregistrées et commitées. Copier la version d'avant :

```bash
git show HEAD:<cours> > /tmp/avant.md
```

**Passe 1, tics.**

- Lancer `python3 tools/humanizer.py <cours>` et traiter chaque `tic-ia` et `tic-ia-frequent`.
- Chercher aussi ce que l'outil ne voit pas : répétitions d'une même idée, conclusions qui recopient l'introduction.
- Enregistrer : `python3 tools/agent_pass.py humaniseur <cours> "Passe 1 : …"`.

**Passe 2, rythme.**

- Couper chaque `phrase-longue`, varier chaque `rythme`.
- Remplacer les abstractions par le concret du cours, casser les symétries.
- Enregistrer la passe 2.

**Passe 3, lecture à voix haute et fidélité.**

- Relire tout le cours comme si on le disait en classe, au niveau de l'élève.
- `python3 tools/humanizer.py --compare /tmp/avant.md <cours>` : aucune ligne.
- `python3 tools/check_format.py .` : aucune erreur.
- Enregistrer la passe 3.

Le constat de chaque passe dit ce qui a changé, en chiffres : « 3 antithèses retirées, 5 phrases coupées, indice 48 → 55 ».

## 9. Un exemple

Avant (texte d'IA) :

> Ce n'est pas une bizarrerie : c'est exactement ce que fait un demi-tour. Aucun nombre réel n'a un carré négatif, mais un nombre qui **tourne** le peut.

Après :

> Un demi-tour fait exactement cela. Aucun nombre réel n'a un carré négatif. Un nombre qui **tourne**, si.

Rien n'a changé dans le sens. L'antithèse a disparu, la longue phrase est coupée, et la dernière phrase, très courte, porte l'idée.
