---
id: Timmy-MAT-3EM-APRO-001
titre: "Algorithmique et programmation : séquences, conditions, boucles"
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, algorithmique, programmation, Scratch, Python, séquence, si-alors-sinon, boucle pour, boucle tant que, variables, vitesse de coupe]
ordre: 14
resume: Pensez à un nombre entre 1 et 100. Je peux le trouver en sept questions, à coup sûr. Avec un million de nombres, vingt questions suffisent. Ce cours apprend à donner des ordres précis à un ordinateur, à lui faire répéter une tâche et prendre une décision, puis à programmer ce tour.
---

> **Fil rouge 5 (logique et algorithmes)** · **Vient de** : [rotation](13-transformations-rotation.md), [équations](06-equations-calcul-litteral.md) · **Sert à** : [algorithmes, séquence et condition](../informatique-3eme/03-algorithmes-sequence-condition.md), [recherche et tri](../informatique-3eme/07-recherche-tri-algorithmes.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · algorithmique et programmation : séquences, variables, affectation, instructions conditionnelles, boucles bornées (pour) et non bornées (tant que), lecture/écriture

**À la fin de ce cours, vous saurez :**

- suivre une variable pas à pas (exercices 1 et 4) ;
- écrire une condition (exercice 2) ;
- choisir entre deux sortes de boucles (exercices 3 et 6) ;
- dessiner avec un programme (exercice 5) ;
- programmer une recherche efficace (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une recette pour quelqu'un qui prend tout au mot

Un **algorithme** est une liste d'instructions, dans un ordre précis, pour obtenir un résultat. Une recette de cuisine en est presque un. Mais un ordinateur ne devine rien : « ajoutez un peu de sel » ne veut rien dire pour lui.

Quand les instructions se suivent une par une, on parle de **séquence**. Changer l'ordre change souvent le résultat : mettre ses chaussettes, puis ses chaussures.

::: facile
Un algorithme est une recette très précise.
L'ordinateur suit les étapes dans l'ordre.
Il fait exactement ce qui est écrit.
:::

## La variable : une boîte avec une étiquette

Une **variable** garde une valeur en mémoire, par exemple un score. On peut la lire, ou la remplacer. L'instruction `score = score + 10` se lit : « prends le score, ajoute 10, et range le résultat dans la même boîte ».

Le signe = n'annonce donc pas une égalité, mais un **rangement**.

::: facile
La boîte s'appelle score.
Elle contient 50.
Je fais score = score + 10.
Elle contient maintenant 60.
:::

## Décider et répéter

- **Condition.** Si une phrase est vraie, on fait une action. Sinon, on en fait une autre.
- **Boucle « pour ».** On répète un nombre de fois **connu** : faire 10 pompes.
- **Boucle « tant que ».** On répète jusqu'à ce qu'une situation change, sans savoir combien de fois : remuer tant qu'il reste des grumeaux.

![Trois schémas : une séquence, une condition avec deux chemins, une boucle qui revient en arrière](img/blocs-trois.svg)

**Sur le schéma.**

- **Séquence.** Un seul chemin, de haut en bas.
- **Condition.** Deux chemins : un seul est suivi.
- **Boucle.** Le chemin remonte tant que la réponse est « oui ».
- **Interprétation.** Ces trois formes suffisent pour écrire n'importe quel programme.

::: facile
Si il pleut, je prends un parapluie.
Je répète 10 fois : c'est la boucle pour.
Je remue tant qu'il reste des grumeaux : c'est la boucle tant que.
:::

# Les formules

## Du français à Scratch et à Python

| En français | En Scratch | En Python |
|---|---|---|
| Ranger 5 dans a | mettre a à 5 | `a = 5` |
| Ajouter 1 à a | ajouter 1 à a | `a = a + 1` |
| Si … sinon | si … alors … sinon | `if` … `else` |
| Répéter 4 fois | répéter 4 fois | `for i in range(4)` |
| Répéter tant que | répéter jusqu'à ce que | `while` |

**Attention à une différence.** Scratch répète **jusqu'à** ce que la condition soit vraie. Python répète **tant que** la condition est vraie. Les deux phrases sont donc contraires : « jusqu'à a > 10 » correspond à « tant que a ≤ 10 ».

En Python, le décalage vers la droite indique ce qui se trouve **dans** la boucle ou dans la condition.

## Couper en deux

Un doublement répété grandit très vite. Dans l'autre sens, couper en deux répète la même idée : on élimine très vite.

**Ce que cela représente.**

- **Données.** On cherche un nombre parmi 100. Chaque question élimine au moins la moitié des nombres.
- **Résultat.** Après 6 questions, $100 \div 2^6 \approx 1{,}6$ : il reste au plus 1 nombre.
- **Interprétation.** Une septième proposition donne la réponse.

::: demonstration Sept propositions suffisent pour 100 nombres

**Données.** On cherche un nombre entier parmi $n$ nombres qui se suivent. On propose toujours le nombre du milieu. On nous répond « trouvé », « plus petit » ou « plus grand ».

**On cherche.** Le nombre de propositions qui suffit toujours, pour $n = 100$.

**Raisonnement.** Démonstration directe : on suit le nombre de possibilités qui restent.

**Étape 1, une proposition.** Le nombre du milieu est éliminé, ainsi que tout un côté. S'il y avait $n$ possibilités, il en reste au plus la moitié de $n$.

**Étape 2, répéter.** À partir de 100, il reste au plus 50, puis 25, puis 12, puis 6, puis 3, puis 1 possibilité. Cela fait 6 propositions.

**Étape 3, finir.** La septième proposition est la seule possibilité restante : elle est juste.

**Conclusion.** Sept propositions suffisent toujours. Ce résultat est lié aux puissances de 2 : $2^7 = 128$, plus grand que 100, alors que $2^6 = 64$ est trop petit.

**Source.** [Pierre-Alain Fouque, *Design and Analysis of Algorithm*, université de Rennes 1, partie « Recherche dichotomique », pages 53 et 54](https://www.di.ens.fr/~fouque/PolyAlgo.pdf) : la recherche par moitiés et son nombre de comparaisons.

:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    R["Rotation<br/>chapitre 13"] --> A["Algorithmique<br/>ce cours"]
    P["Puissances<br/>chapitre 3"] --> A
    A --> I["Algorithmes<br/>informatique, chapitre 3"]
    A --> T["Recherche et tri<br/>informatique, chapitre 7"]
```

- **Avant.** Tous les blocs « Python » des chapitres précédents sont des algorithmes. Vous pouvez maintenant les relire et les modifier.
- **Après.** Le cours d'[informatique](../informatique-3eme/03-algorithmes-sequence-condition.md) va plus loin : organigrammes, listes, tris.

# Exemple travaillé

**La situation.** Vous avez 35 € dans votre tirelire. Vous ajoutez 15 € chaque semaine. Vous voulez un vélo à 200 €. Combien de semaines faut-il attendre ?

**Étape 1, choisir les variables.** Une pour l'argent, une pour le nombre de semaines.

**Étape 2, choisir la boucle.** On ne connaît pas encore le nombre de répétitions. C'est donc une boucle « tant que ».

**Étape 3, écrire la condition.** On continue tant que l'argent est **inférieur** à 200.

**Étape 4, écrire ce qui se répète.** Ajouter 15 à l'argent, et 1 au nombre de semaines.

**Étape 5, suivre les premiers tours.** 35, puis 50, puis 65… Après 11 semaines, on a $35 + 11 \times 15 = 200$ €. On s'arrête.

**Étape 6, vérifier autrement.** L'équation $35 + 15x = 200$ donne $x = 11$. Les deux méthodes sont d'accord.

```python run
money, weeks = 35, 0
while money < 200:
    money = money + 15
    weeks = weeks + 1
print("semaines :", weeks)
print("argent :", money, "€")

money, weeks = 35, 0
while money < 200:
    money = money + 15
    weeks = weeks + 1
    if weeks % 4 == 0:
        money = money - 10
print("avec une sortie à 10 € toutes les 4 semaines :", weeks, "semaines")
```

La seconde version ajoute une condition. L'équation devient difficile à écrire, le programme change à peine : c'est là que l'ordinateur devient utile.

# Pièges classiques

> **Piège classique** : la boucle qui ne s'arrête jamais.
>
> **Copie fautive.** On répète « tant que argent < 200 », sans modifier l'argent.
>
> **Diagnostic.** La condition reste toujours vraie.
>
> **Correction.** On vérifie que la boucle change la variable de la condition.

> **Piège n°2** : lire = comme en maths.
>
> **Copie fautive.** « `a = a + 1` est impossible. »
>
> **Diagnostic.** En programmation, le signe = range une valeur dans une boîte.
>
> **Correction.** On calcule à droite, puis on range à gauche.

> **Piège n°3** : remettre le compteur à zéro dans la boucle.
>
> **Copie fautive.** « Mettre total à 0 » est placé **dans** la boucle.
>
> **Diagnostic.** À chaque tour, on oublie ce qui a été compté.
>
> **Correction.** On prépare les variables **avant** la boucle.

> **Piège n°4** : se tromper d'un tour.
>
> **Copie fautive.** « `range(1, 10)` va de 1 à 10. »
>
> **Diagnostic.** Python s'arrête juste avant le second nombre.
>
> **Correction.** Pour aller jusqu'à 10, on écrit `range(1, 11)`.

> **Piège n°5** : confondre l'angle de la figure et l'angle du lutin.
>
> **Copie fautive.** « Pour un triangle équilatéral, tourner de 60°. »
>
> **Diagnostic.** Le lutin avance tout droit : il tourne de l'angle **extérieur**.
>
> **Correction.** $360 \div 3 = 120°$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Suivre les boîtes

**Difficulté : 1/5**

**Énoncé.** On exécute dans l'ordre : `a = 5`, puis `b = a + 3`, puis `a = b - 2`. Que contiennent `a` et `b` à la fin ?

**Solution**

Après la première ligne, `a` vaut 5. Après la deuxième, `b` vaut 8. Après la troisième, `a` vaut 6. À la fin : **`a` = 6 et `b` = 8**. La boîte `b` n'a pas changé quand `a` a changé.

## Exercice 2 — La mention

**Difficulté : 2/5**

**Énoncé.** Un programme teste une note dans cet ordre : si elle est au moins 16, « très bien » ; sinon, si elle est au moins 14, « bien » ; sinon, si elle est au moins 12, « assez bien » ; sinon, « pas de mention ».

1. Qu'affiche-t-il pour 15 ? pour 12 ? pour 11,9 ?
2. Un élève écrit les tests dans l'ordre inverse, en commençant par « au moins 12 ». Que se passe-t-il pour 17 ?

**Solution**

1. « Bien », « assez bien », puis « pas de mention ».
2. Le premier test est vrai : il affiche « assez bien » et ne regarde pas la suite. L'**ordre** des tests compte.

## Exercice 3 — Additionner de 1 à 10

**Difficulté : 3/5**

**Énoncé.** On veut calculer 1 + 2 + 3 + … + 10.

1. Quelles variables faut-il ? Quelle sorte de boucle ?
2. Écrivez l'algorithme en français.
3. Suivez les quatre premiers tours.
4. Quel est le résultat ? Trouvez-le aussi de tête, en regroupant 1 et 10, 2 et 9, et ainsi de suite.

**Solution**

1. Un total et un compteur. On connaît le nombre de tours : une boucle « pour ».
2. Mettre total à 0. Pour n allant de 1 à 10, ajouter n au total. Afficher le total.
3. Le total vaut 1, puis 3, puis 6, puis 10.
4. Il y a 5 paires qui font 11 : **55**.

## Exercice 4 — Le programme de calcul

**Difficulté : 3/5**

**Énoncé.** Un programme Scratch fait ceci : demander un nombre ; ajouter 4 ; multiplier par 3 ; enlever le nombre de départ ; afficher le résultat.

1. Qu'affiche-t-il pour 5 ? pour −2 ?
2. Combien de variables faut-il, au moins ? Pourquoi ?
3. Écrivez le résultat avec $x$, puis réduisez.
4. Quel nombre faut-il donner pour obtenir 40 ?

**Solution**

1. $5 + 4 = 9$, $9 \times 3 = 27$, $27 - 5 = 22$. Pour −2 : 2, puis 6, puis 8.
2. **Deux** : une pour le calcul, une pour garder le nombre de départ. Sinon, on l'a perdu au moment de l'enlever.
3. $3(x + 4) - x = 3x + 12 - x = 2x + 12$.
4. $2x + 12 = 40$ donne $x = 14$.

## Exercice 5 — Le lutin dessinateur

**Difficulté : 3/5**

**Énoncé.** Un lutin exécute : « répéter 4 fois : avancer de 50, tourner de 90° ».

1. Que dessine-t-il ?
2. Modifiez le programme pour dessiner un triangle équilatéral, puis un hexagone régulier.
3. Donnez la règle pour un polygone régulier de $n$ côtés.
4. Que dessine « répéter 5 fois : avancer de 100, tourner de 144° » ? Combien de tours complets le lutin fait-il sur lui-même ?
5. Avec « répéter 360 fois : avancer de 1, tourner de 1° », qu'obtient-on presque ?

**Solution**

1. Un carré.
2. Triangle : 3 fois, 120°. Hexagone : 6 fois, 60°.
3. Le lutin fait un tour complet : il tourne de $360 \div n$ à chaque sommet.
4. $5 \times 144 = 720°$ : **deux** tours. Il dessine une étoile à 5 branches.
5. Presque un **cercle** : c'est un polygone à 360 côtés.

![Les dessins du lutin : carré avec 90 degrés, hexagone avec 60 degrés, étoile avec 144 degrés](img/blocs-lutin.svg)

**Sur le schéma.**

- **Carré et hexagone.** Le lutin fait un seul tour sur lui-même.
- **Étoile.** Il en fait deux.
- **Interprétation.** Le même programme donne des dessins très différents : seuls deux nombres changent.

## Exercice 6 — La vidéo qui fait le buzz

**Difficulté : 4/5**

**Énoncé.** Une vidéo a 300 vues le premier jour. Le nombre de vues double chaque jour.

1. Écrivez un algorithme qui trouve le nombre de jours nécessaires pour dépasser 1 million de vues par jour.
2. Suivez-le avec un tableau. Quel jour cela arrive-t-il ?
3. Un camarade a mis le compteur de jours à 0 au lieu de 1. Quelle erreur obtient-il ?
4. À ce rythme, dépasse-t-on un jour le nombre d'habitants de la Terre, environ 8 milliards ? Est-ce réaliste ?

**Solution**

1. Mettre vues à 300 et jour à 1. Tant que vues est inférieur ou égal à 1 000 000 : multiplier vues par 2, ajouter 1 à jour. Afficher jour.
2. 300, 600, 1 200, 2 400… Le 12e jour, on compte 614 400 vues. Le **13e jour**, 1 228 800.
3. Il trouve 12 au lieu de 13. Une erreur de **un** est la plus fréquente en programmation.
4. Oui, sur le papier : le 26e jour, on compte plus de 10 milliards de vues. En vrai, les gens finissent par se lasser. La boucle ne le sait pas.

## Exercice 7 — Deviner en sept coups (exercice pivot : algorithme)

**Difficulté : 5/5**

**Rappel.** $2^{10} = 1\,024$, soit environ mille. Donc $2^{20}$ vaut environ un million. Voir [puissances](03-puissances-prefixes-si-ecriture-scientifique.md).

**Énoncé.** Une amie pense à un entier entre 1 et 100. Vous proposez un nombre. Elle répond « trouvé », « c'est plus » ou « c'est moins ».

1. Vous proposez 1, puis 2, puis 3… Combien de propositions faut-il dans le pire des cas ?
2. Vous proposez 50, et elle répond « c'est plus ». Combien de nombres restent possibles ? Que proposez-vous ensuite ?
3. Écrivez l'algorithme. Utilisez deux variables, `bas` et `haut`, qui encadrent le nombre cherché.
4. Elle pense à 37. Suivez votre algorithme.
5. Combien de propositions suffisent pour un nombre entre 1 et 1 000 000 ?
6. Pourquoi cette méthode ne fonctionne-t-elle pas pour chercher un nom dans une liste mélangée ?

**Solution**

1. **100** : si elle pense à 100, on passe par tous les autres.

2. Il reste les nombres de 51 à 100 : 50 possibilités. On propose le milieu, **75**.

3. Mettre `bas` à 1 et `haut` à 100. Répéter :

    - proposer le milieu de `bas` et `haut`, arrondi à l'entier inférieur ;
    - si c'est trouvé, s'arrêter ;
    - si c'est plus, mettre `bas` à milieu + 1 ;
    - si c'est moins, mettre `haut` à milieu − 1.

4. 50 : moins. 25 : plus. 37 : **trouvé**, en trois propositions. On a eu de la chance.

5. $2^{20}$ dépasse un million, alors que $2^{19}$ vaut environ 524 000. **Vingt** propositions suffisent.

6. « C'est plus » n'élimine un côté que si la liste est **rangée**. Dans une liste mélangée, on ne sait pas où regarder. C'est une des raisons pour lesquelles on [trie](../informatique-3eme/07-recherche-tri-algorithmes.md) les données.

![La recherche de 73 entre 1 et 100 : à chaque proposition, la zone possible est divisée par deux](img/blocs-dichotomie.svg)

**Sur le schéma.**

- **Barre bleue.** Les nombres encore possibles.
- **Point orange.** Le nombre proposé.
- **Interprétation.** La barre raccourcit très vite, même si l'on part de très loin.

```python run
def guess(secret, high):
    low, tries = 1, []
    while low <= high:
        middle = (low + high) // 2
        tries.append(middle)
        if middle == secret:
            break
        if secret > middle:
            low = middle + 1
        else:
            high = middle - 1
    return tries


print("73 :", " puis ".join(str(n) for n in guess(73, 100)))
worst = max(len(guess(secret, 100)) for secret in range(1, 101))
print("pire des cas pour 100 :", worst, "propositions")
print("un million, on cherche 1 000 000 :",
      len(guess(1_000_000, 1_000_000)), "propositions")
```

**La leçon.** Un bon algorithme bat un ordinateur rapide. Avant de demander à la machine d'aller plus vite, on cherche une meilleure **idée**.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. On exécute `x = 4`, puis `x = x * 3`. Que contient `x` ?
2. Quelle boucle choisir pour lancer un dé jusqu'à obtenir 6 ?
3. De quel angle tourne le lutin pour dessiner un pentagone régulier ?
4. On propose toujours le milieu. Combien de propositions suffisent pour un nombre entre 1 et 15 ?
5. Cette question vient du chapitre 13. Que devient l'aire d'une figure après une rotation ?

**Solution**

1. **12.** À revoir : [La variable : une boîte avec une étiquette](#la-variable-une-boite-avec-une-etiquette).
2. **« Tant que »** : on ne connaît pas le nombre de lancers. À revoir : [Décider et répéter](#decider-et-repeter).
3. **72°**, car $360 \div 5 = 72$. À revoir : [l'exercice 5](#exercice-5-le-lutin-dessinateur).
4. **4** : il reste au plus 7, puis 3, puis 1 nombre. À revoir : [Couper en deux](#couper-en-deux).
5. **Elle ne change pas.** À revoir : [rotation](13-transformations-rotation.md).

## L'essentiel

- Un algorithme est une suite d'instructions précises, dans un ordre précis.
- Une variable est une boîte : on calcule à droite, on range à gauche.
- Une condition choisit un chemin. L'ordre des tests compte.
- Nombre de tours connu : boucle « pour ». Inconnu : boucle « tant que ».
- Dans une boucle « tant que », quelque chose doit changer à chaque tour.
- On suit un programme à la main, avec un tableau, pour trouver ses erreurs.
- Image mentale : le jeu du nombre caché. À chaque question, je jette la moitié des possibilités.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Suivre un programme | un tableau, une colonne par variable | Exercice 1 |
| Choisir entre plusieurs cas | si, sinon si, sinon | Exercice 2 |
| Répéter un nombre de fois connu | boucle « pour » | Exercice 3 |
| Traduire un programme de calcul | prendre une lettre | Exercice 4 |
| Dessiner un polygone | tourner de 360 ÷ n | Exercice 5 |
| Chercher vite dans une liste rangée | proposer le milieu | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Algorithmique et programmation*, ressource de mathématiques du cycle 4](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathalgorithmiqueetprogrammationnd551679pdf-77679.pdf) : objectifs, Scratch, projets.
- [Pierre-Alain Fouque, *Design and Analysis of Algorithm*, université de Rennes 1](https://www.di.ens.fr/~fouque/PolyAlgo.pdf) : la recherche par moitiés (niveau universitaire).

## Vidéos et liens

- [Scratch, le site officiel](https://scratch.mit.edu) : pour essayer les programmes de ce cours.
- [Vidéo — Mathlab : Scratch et programmation au brevet](https://youtu.be/cSTcSGRcaLY)
- [Vidéo — La prof Julie : comprendre un programme de calcul Scratch](https://youtu.be/hF47TsMsYa4)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
