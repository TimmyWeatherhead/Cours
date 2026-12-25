---
id: Timmy-NSI-3EM-TRI-007
titre: Rechercher et trier : les algorithmes classiques
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, nsi, recherche linéaire, tri par sélection, complexité, nombre d'opérations, boucle]
ordre: 7
resume: Retrouver un contact, classer des scores, chercher un mot : un ordinateur passe son temps à chercher et à trier. Il existe plusieurs façons de faire, et certaines sont des milliers de fois plus rapides. Ce cours en compare trois, avec des cartes, un jeu de devinette et un compteur de comparaisons.
---

> **Fil rouge 5 (logique et algorithmique)** · **Vient de** : [boucles et variables](04-boucles-variables.md), [données et tableaux](06-donnees-structurees-csv-tableaux.md) · **Sert à** : [objets programmables](08-objets-programmables-capteurs-actionneurs.md), [réseaux et objets communicants](09-reseaux-web-objets-communicants.md), [algorithmique en mathématiques](../mathematiques-3eme/14-algorithmique-programmation.md)

> **Programme officiel** · Programme de technologie du cycle 4, classe de 3e (BO n° 9 du 29 février 2024) · algorithmique et programmation : parcourir et traiter une liste, instructions conditionnelles et itératives

> **Au-delà du programme** · Le tri par sélection et le comptage des opérations préparent le lycée. En 3ème, on trie avec un tableur et on parcourt une liste.

**À la fin de ce cours, vous saurez :**

- chercher dans une liste, une case à la fois (exercice 1) ;
- trier à la main par sélection, et trouver la valeur du milieu (exercices 2 et 4) ;
- reconnaître quand on peut chercher en coupant en deux (exercices 3 et 7) ;
- compter les comparaisons pour choisir une méthode (exercices 5 et 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Chercher une case à la fois

Vous avez un trousseau de dix clés, et une seule ouvre la porte. Vous essayez la première, puis la deuxième, et ainsi de suite. Avec de la chance, c'est la première. Au pire, c'est la dernière.

Cette méthode s'appelle la **recherche linéaire**. Elle marche toujours, même si tout est en désordre. Chaque essai est une **comparaison** : « est-ce la bonne ? ».

::: facile
On regarde les cases 1 par 1.
On s'arrête quand on a trouvé.
Avec 10 clés, il faut 10 essais au pire.
:::

## Chercher en coupant en deux

Cherchez « lapin » dans un dictionnaire en papier. Vous n'allez pas lire chaque page depuis le début. Vous ouvrez au milieu. Le mot est avant ? Vous oubliez toute la seconde moitié. Puis vous recommencez avec ce qui reste.

C'est la **recherche dichotomique**, un mot grec qui veut dire « couper en deux ». Elle a une condition : la liste doit être **triée**. Sans ordre, « avant » et « après » ne veulent rien dire.

::: facile
On regarde au milieu.
On garde la bonne moitié.
On recommence.
La liste doit être **triée**.
:::

## Trier comme un joueur de cartes

Vous avez des cartes en désordre sur la table. Vous cherchez la plus petite et vous la mettez en premier. Puis vous cherchez la plus petite parmi celles qui restent, et vous la mettez en deuxième. C'est le **tri par sélection**.

![Quatre étapes du tri de 7, 3, 9, 2, 5 : à chaque étape, la plus petite carte restante échange sa place avec la première carte non triée](img/tri-cartes.svg)

**Sur le schéma.**

- **Cartes vertes.** Elles sont à leur place, et ne bougeront plus.
- **Carte orange.** La plus petite de celles qui restent.
- **Interprétation.** À chaque étape, une carte de plus est rangée. Après quatre étapes, la cinquième est forcément à sa place.

::: facile
On cherche la plus petite carte.
On la met devant.
On recommence avec les autres cartes.
:::

## Compter le travail

Quelle méthode est la plus rapide ? On pourrait prendre un chronomètre. Mais le résultat dépendrait de l'ordinateur. On compte donc les **comparaisons**, comme on compte les pas pour comparer deux chemins.

Avec dix éléments, la différence est minuscule. Avec un million, elle devient énorme.

::: facile
On compte les comparaisons.
Moins de comparaisons, c'est plus rapide.
La différence se voit sur les longues listes.
:::

# Les formules

## Une case à la fois : n comparaisons au pire

Dans une liste de $n$ éléments, la recherche linéaire fait au plus $n$ comparaisons. Pour 1 000 noms, c'est 1 000 au pire.

## Couper en deux : dix questions pour mille

Avec $q$ questions, la recherche dichotomique retrouve un élément dans une liste triée de $n$ éléments, où :

$$n = 2^q - 1$$

| Questions | Taille de la liste |
|---|---|
| 1 | 1 |
| 3 | 7 |
| 7 | 127 |
| 10 | 1 023 |
| 20 | 1 048 575 |

**Ce que cela représente.**

- **Données.** On cherche un nom dans une liste triée de $n = 1\,000$ noms.
- **Résultat.** Avec 9 questions, on couvre 511 noms : pas assez. Avec 10, on couvre $2^{10} - 1 = 1\,023$ noms. Il faut **10 questions** au pire.
- **Interprétation.** Une question de plus, et la liste peut doubler. C'est la même force que dans la feuille pliée du [chapitre 4](04-boucles-variables.md).

::: demonstration La taille que l'on peut fouiller avec q questions

**Données.** Une liste triée. Chaque question porte sur l'élément du milieu. La réponse est « trouvé », « avant » ou « après ».

**On cherche.** La plus grande taille de liste possible avec $q$ questions.

**Raisonnement.** Démonstration directe : on ajoute une question à la fois.

**Étape 1, une question.** Elle suffit pour une liste d'un seul élément : $2^1 - 1 = 1$.

**Étape 2, une question de plus.** La première question traite l'élément du milieu. Il reste une moitié à gauche et une à droite. Chacune doit pouvoir être fouillée avec les questions qui restent. La nouvelle taille est donc deux fois l'ancienne, plus 1.

**Étape 3, dérouler.** On obtient 1, puis $2 \times 1 + 1 = 3$, puis $2 \times 3 + 1 = 7$, puis 15, 31, 63, 127. Ajoutons 1 à chaque nombre : 2, 4, 8, 16, 32, 64, 128. Ce sont les puissances de 2, car doubler puis ajouter 1 fait doubler le nombre suivant :

$$n + 1 = 2^q$$

**Conclusion.** $n = 2^q - 1$, un nombre d'éléments, sans unité.

**Source.** [Pierre-Alain Fouque, *Design and Analysis of Algorithm*, université de Rennes 1, partie « Recherche dichotomique », p. 53 et 54](https://www.di.ens.fr/~fouque/PolyAlgo.pdf) : la recherche dichotomique et son nombre de comparaisons.

:::

## Trier par sélection

Pour trier $n$ éléments, le tri par sélection fait toujours $C$ comparaisons :

$$C = \frac{n \times (n - 1)}{2}$$

**Ce que cela représente.**

- **Données.** Un jeu de $n = 32$ cartes.
- **Résultat.** $C = \dfrac{32 \times 31}{2} = 496$ comparaisons.
- **Interprétation.** Pour deux fois plus de cartes, il faut environ quatre fois plus de comparaisons.

::: demonstration Le nombre de comparaisons du tri par sélection

**Données.** Une liste de $n$ éléments, triée par sélection.

**On cherche.** Le nombre $C$ de comparaisons.

**Raisonnement.** Démonstration directe : on additionne les comparaisons de chaque étape.

**Étape 1, la première étape.** Pour trouver le plus petit de $n$ éléments, on garde le premier en main et on le compare aux $n - 1$ autres.

**Étape 2, les suivantes.** Il reste un élément de moins à chaque fois : $n - 2$ comparaisons, puis $n - 3$, jusqu'à 1. Donc :

$$C = (n - 1) + (n - 2) + \dots + 2 + 1$$

**Étape 3, compter avec un dessin.** On dessine cette somme en escalier. Deux escaliers identiques s'emboîtent et forment un rectangle de $n$ cases sur $n - 1$. Un seul escalier en est la moitié :

$$C = \frac{n \times (n - 1)}{2}$$

![Deux escaliers de 4, 3, 2 et 1 cases s'emboîtent en un rectangle de 5 sur 4](img/tri-escalier.svg)

**Conclusion.** Le nombre de comparaisons dépend seulement de $n$, et non du désordre de départ. C'est un nombre sans unité.

**Source.** [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, p. 15 et 16](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf) : le tri par sélection et son nombre de comparaisons.

:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    B["Boucles<br/>chapitre 4"] --> R["Rechercher et trier<br/>ce cours"]
    D["Tableaux<br/>chapitre 6"] --> R
    R --> O["Objets programmables<br/>chapitre 8"]
    R --> L["Algorithmes plus rapides<br/>lycée"]
```

- **Avant.** Au [chapitre 6](06-donnees-structurees-csv-tableaux.md), le tableur triait pour vous. Ici, on regarde comment il peut s'y prendre.
- **Après.** Au lycée, vous verrez des tris bien plus rapides, et la preuve qu'ils ne se trompent jamais.

# Exemple travaillé

**La situation.** Sami pense à un nombre entre 1 et 100. À chaque proposition, il répond « plus grand », « plus petit » ou « gagné ». Son nombre est 42. Trouvons-le en coupant toujours en deux.

**Étape 1, choisir le milieu.** Entre 1 et 100, le milieu est 50. On prend toujours $(\text{début} + \text{fin}) \div 2$, sans la partie après la virgule.

**Étape 2, jouer.**

| Question | Il reste | Je propose | Réponse |
|---|---|---|---|
| 1 | 1 à 100 | 50 | plus petit |
| 2 | 1 à 49 | 25 | plus grand |
| 3 | 26 à 49 | 37 | plus grand |
| 4 | 38 à 49 | 43 | plus petit |
| 5 | 38 à 42 | 40 | plus grand |
| 6 | 41 à 42 | 41 | plus grand |
| 7 | 42 | 42 | gagné |

![Sept barres de plus en plus courtes : l'intervalle passe de 1 à 100, puis 1 à 49, 26 à 49, 38 à 49, 38 à 42, 41 à 42, et enfin 42](img/tri-moities.svg)

**Sur le schéma.**

- **Barre bleue.** Les nombres encore possibles.
- **Trait orange.** Le nombre proposé, au milieu de la barre.
- **Interprétation.** À chaque question, plus de la moitié des nombres disparaît.

**Étape 3, vérifier que c'est normal.** Avec 7 questions, on peut fouiller jusqu'à $2^7 - 1 = 127$ nombres. Pour 100 nombres, 7 questions suffisent donc toujours.

**Étape 4, comparer.** En essayant 1, puis 2, puis 3, il aurait fallu 42 questions.

```python run
def halving_search(secret, start, end):
    questions = 0
    while start <= end:
        middle = (start + end) // 2
        questions = questions + 1
        if middle == secret:
            return questions
        if middle < secret:
            start = middle + 1
        else:
            end = middle - 1
    return questions


print("pour 42 :", halving_search(42, 1, 100), "questions")
worst = max(halving_search(number, 1, 100) for number in range(1, 101))
print("au pire, de 1 à 100 :", worst, "questions")
```

# Pièges classiques

> **Piège classique** : couper en deux une liste en désordre.
>
> **Copie fautive.** On cherche 3 dans 8, 3, 5, 9, 1. Le milieu est 5, donc on part à gauche.
>
> **Diagnostic.** Ici, on trouve 3 par chance. Mais si l'on cherche 1, on part aussi à gauche, alors qu'il est à droite.
>
> **Correction.** On trie d'abord, ou l'on cherche une case à la fois.

> **Piège n°2** : juger une méthode sur un coup de chance.
>
> **Copie fautive.** « J'ai trouvé du premier coup, ma méthode est la meilleure. »
>
> **Diagnostic.** Un seul essai ne prouve rien.
>
> **Correction.** On compare les méthodes dans le **pire** des cas.

> **Piège n°3** : écraser une valeur au lieu de l'échanger.
>
> **Copie fautive.** On copie la plus petite carte à la première place.
>
> **Diagnostic.** La carte qui s'y trouvait est perdue, et la plus petite est là deux fois.
>
> **Correction.** On **échange** les deux cartes.

> **Piège n°4** : croire que deux fois plus long prend deux fois plus de temps.
>
> **Copie fautive.** « 10 cartes demandent 45 comparaisons, donc 20 cartes en demandent 90. »
>
> **Diagnostic.** Il y a deux fois plus d'étapes, et chacune est plus longue.
>
> **Correction.** $20 \times 19 \div 2 = 190$, soit environ quatre fois plus.

> **Piège n°5** : trier pour une seule recherche.
>
> **Copie fautive.** On trie 1 000 photos pour en retrouver une.
>
> **Diagnostic.** Le tri coûte près de 500 000 comparaisons. Une recherche simple en coûte 1 000 au pire.
>
> **Correction.** On trie seulement si l'on va chercher souvent. Voir l'exercice 6.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Une case à la fois

**Difficulté : 1/5**

**Énoncé.** On cherche dans la liste 5, 3, 8, 1, en partant de la gauche.

1. Combien de comparaisons pour trouver 8 ?
2. Et pour trouver 1 ?
3. Et pour savoir que 7 n'y est pas ?

**Solution**

1. On compare avec 5, 3, puis 8 : **3 comparaisons**.
2. Il est en dernier : **4 comparaisons**.
3. Il faut tout regarder : **4 comparaisons**. L'absence est toujours le pire cas.

## Exercice 2 — Trier quatre cartes

**Difficulté : 2/5**

**Énoncé.** Triez 7, 3, 9, 2 par sélection.

1. Écrivez la liste après chaque étape.
2. Comptez les comparaisons.
3. Combien en faudrait-il si les cartes étaient déjà triées ?

**Solution**

1. Étape 1 : le plus petit est 2, on l'échange avec 7. On obtient 2, 3, 9, 7. Étape 2 : le plus petit du reste est 3, déjà en place. Étape 3 : le plus petit de 9 et 7 est 7. On obtient **2, 3, 7, 9**.
2. $3 + 2 + 1 = 6$, et la formule donne bien $4 \times 3 \div 2 = 6$.
3. **6 aussi.** Le tri par sélection ne remarque pas que tout est déjà rangé.

## Exercice 3 — Peut-on couper en deux ?

**Difficulté : 2/5**

**Énoncé.** Dites si l'on peut utiliser la recherche dichotomique. Sinon, que faire ?

1. Trouver le numéro 57 dans une rue, côté impair.
2. Retrouver une chaussette bleue dans un tiroir.
3. Retrouver la page 212 d'un livre.
4. Retrouver la page d'un livre où l'on a vu un certain dessin.

**Solution**

1. **Oui.** Les numéros se suivent dans l'ordre.
2. **Non.** Le tiroir est en désordre : on regarde une chaussette à la fois.
3. **Oui.** Les pages sont numérotées dans l'ordre.
4. **Non.** Une page au hasard ne dit pas si le dessin est avant ou après. Il faut feuilleter.

## Exercice 4 — La valeur du milieu

**Difficulté : 3/5**

**Énoncé.** Cinq amis comparent leur argent de poche du mois : 5 €, 20 €, 8 €, 10 €, 50 €.

1. Triez ces sommes. Quelle est la **médiane**, c'est-à-dire la valeur du milieu ?
2. Calculez la moyenne.
3. Laquelle décrit le mieux un ami ordinaire ?

**Solution**

1. 5, 8, **10**, 20, 50. La médiane est 10 € : deux amis ont moins, deux ont plus.
2. $5 + 20 + 8 + 10 + 50 = 93$, et $93 \div 5 = 18{,}60$ €.
3. **La médiane.** La moyenne est tirée vers le haut par un seul ami qui reçoit 50 €. Trois amis sur cinq ont bien moins que 18,60 €.

Voir les [statistiques](../mathematiques-3eme/08-statistiques.md).

## Exercice 5 — Le tournoi

**Difficulté : 3/5**

**Énoncé.** Dans un tournoi, chaque équipe rencontre toutes les autres une seule fois.

1. Combien de matchs y a-t-il avec 5 équipes ?
2. Expliquez pourquoi la formule du tri par sélection donne la réponse.
3. Combien de matchs avec 10 équipes ? Avec 20 ? Par combien le nombre est-il multiplié ?

**Solution**

1. La première équipe joue 4 matchs. La deuxième en joue 3 nouveaux, puis 2, puis 1 : $4 + 3 + 2 + 1 = 10$ matchs.
2. C'est la même somme. Dans le tri, chaque élément est « rencontré » par les autres de la même façon.
3. $10 \times 9 \div 2 = 45$ et $20 \times 19 \div 2 = 190$. Avec deux fois plus d'équipes, il y a $190 \div 45 \approx 4{,}2$ fois plus de matchs.

```python run
for teams in (5, 10, 20, 40):
    matches = teams * (teams - 1) // 2
    print(teams, "équipes :", matches, "matchs")
```

## Exercice 6 — Faut-il trier d'abord ?

**Difficulté : 4/5**

**Énoncé.** Une bibliothèque a 1 000 fiches en désordre. Une recherche une par une coûte jusqu'à 1 000 comparaisons. Dans des fiches triées, elle en coûte 10.

1. Combien coûte le tri par sélection ?
2. On fait une seule recherche. Vaut-il mieux trier ?
3. Combien de comparaisons gagne-t-on à chaque recherche si les fiches sont triées ?
4. À partir de combien de recherches le tri devient-il rentable, dans le pire des cas ?

**Solution**

1. $1\,000 \times 999 \div 2 = 499\,500$ comparaisons.
2. **Non.** On ferait 499 510 comparaisons au lieu de 1 000.
3. $1\,000 - 10 = 990$ comparaisons gagnées à chaque fois.
4. $499\,500 \div 990 \approx 504{,}5$. À partir de **505 recherches**, le tri est rentable. Une bibliothèque les fait en quelques jours.

```python run
sorting = 1000 * 999 // 2
searches = 0
unsorted_cost, sorted_cost = 0, sorting
while sorted_cost >= unsorted_cost:
    searches = searches + 1
    unsorted_cost = unsorted_cost + 1000
    sorted_cost = sorted_cost + 10
print("coût du tri :", sorting)
print("rentable à partir de", searches, "recherches")
```

## Exercice 7 — Le premier carton trop lourd (exercice pivot : contrôle de qualité)

**Difficulté : 5/5**

**Rappel.** On peut couper en deux dès que la réponse à une question permet d'éliminer une moitié. Pour les puissances de 2, voir [le binaire et l'octet](01-binaire-octet-conversions.md) : $2^{10} = 1\,024$.

**Énoncé.** Une machine remplit 1 000 cartons, numérotés dans l'ordre. À un moment, elle se dérègle. Avant, tous les cartons sont bons. À partir de ce moment, tous sont trop lourds. On sait que le dernier est trop lourd. Une pesée prend 30 secondes.

1. On pèse les cartons un par un depuis le premier. Le premier mauvais est le numéro 640. Combien de temps faut-il ?
2. On pèse le carton 500 : il est bon. Que sait-on ? Quel carton peser ensuite ?
3. Combien de pesées suffisent, quel que soit le numéro cherché ?
4. Combien de temps gagne-t-on ?
5. Un collègue dit : « il y a parfois un carton lourd par hasard, au milieu des bons ». La méthode marche-t-elle encore ?

**Solution**

1. On fait 640 pesées : $640 \times 30 = 19\,200$ secondes, soit **5 heures et 20 minutes**.

2. Si le 500 est bon, tous ceux d'avant le sont aussi. Le premier mauvais est entre **501 et 1 000**. On pèse le milieu : le **750**.

3. Chaque pesée répond « bon » ou « trop lourd » et divise par 2 le nombre de cartons possibles. Après 10 pesées, on peut distinguer $2^{10} = 1\,024$ cas. **10 pesées** suffisent pour 1 000 cartons.

4. $10 \times 30 = 300$ secondes, soit **5 minutes** au lieu de 5 heures et 20 minutes.

![Les 1 000 cartons sur une ligne : verts jusqu'à 639, rouges à partir de 640 ; les pesées se rapprochent du 640 en quelques essais](img/tri-pesees.svg)

**Sur le schéma.**

- **Zone verte.** Les cartons bons. **Zone rouge.** Les cartons trop lourds.
- **Points numérotés.** Les premières pesées : 500, 750, 625, 688, 657.
- **Interprétation.** Les pesées encadrent la limite, de plus en plus près. Les suivantes sont trop proches pour être dessinées.

5. **Non.** La méthode suppose une seule limite, avec tous les bons d'un côté. Un carton lourd isolé pourrait nous envoyer du mauvais côté. Il faudrait alors tout peser, ou peser plusieurs cartons voisins à chaque essai.

```python run
FIRST_BAD = 640


def is_too_heavy(number):
    return number >= FIRST_BAD


start, end = 1, 1000
weighed = []
while start < end:
    middle = (start + end) // 2
    weighed.append(middle)
    if is_too_heavy(middle):
        end = middle
    else:
        start = middle + 1
print("premier carton trop lourd :", start)
print("pesées :", len(weighed), weighed)
```

Changez `FIRST_BAD` : le nombre de pesées ne dépasse jamais 10.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle condition faut-il pour chercher en coupant en deux ?
2. Une liste triée contient 60 noms. Combien de questions suffisent ?
3. Triez 4, 1, 3 par sélection. Quelle est la liste après la première étape ?
4. Combien de comparaisons pour trier 6 éléments par sélection ?
5. Cette question vient du chapitre 6. Quelle formule de tableur compte les cellules égales à 0, de C2 à C9 ?

**Solution**

1. **La liste doit être triée.** À revoir : [Chercher en coupant en deux](#chercher-en-coupant-en-deux).
2. **6**, car $2^6 - 1 = 63$ et 63 dépasse 60. À revoir : [Couper en deux](#couper-en-deux-dix-questions-pour-mille).
3. **1, 4, 3.** Le plus petit, 1, échange sa place avec 4. À revoir : [Trier comme un joueur de cartes](#trier-comme-un-joueur-de-cartes).
4. **15**, car $6 \times 5 \div 2 = 15$. À revoir : [Trier par sélection](#trier-par-selection).
5. `=NB.SI(C2:C9;0)`. À revoir : [données et tableaux](06-donnees-structurees-csv-tableaux.md).

## L'essentiel

- La recherche linéaire regarde une case à la fois. Elle marche sur toutes les listes.
- La recherche dichotomique coupe en deux. Elle demande une liste triée. Avec $q$ questions, elle fouille jusqu'à :
  - $\boldsymbol{n = 2^q - 1}$
- Le tri par sélection place le plus petit, puis recommence avec le reste :
  - $\boldsymbol{C = \dfrac{n \times (n - 1)}{2}}$
- On compare les méthodes en comptant les comparaisons, dans le pire des cas.
- Image mentale : le dictionnaire. On ne le lit pas, on l'ouvre au milieu.

# Récapitulatif / antisèche

| Ce que je veux faire | Méthode | Comparaisons pour 1 000 éléments |
|---|---|---|
| Chercher dans une liste en désordre | une case à la fois | 1 000 au pire |
| Chercher dans une liste triée | couper en deux | 10 au pire |
| Trier une petite liste | sélection | 499 500 |
| Trouver la valeur du milieu | trier, puis regarder au centre | celles du tri |
| Compter les rencontres de $n$ équipes | $n \times (n - 1) \div 2$ | 499 500 matchs |
| Trouver le début d'un dérèglement | couper en deux | 10 pesées |

# Ressources et liens

## Sources du cours

- [Pierre-Alain Fouque, *Design and Analysis of Algorithm*, université de Rennes 1, 2020](https://www.di.ens.fr/~fouque/PolyAlgo.pdf) : recherche linéaire et recherche dichotomique, p. 53 et 54.
- [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf) : tri par sélection, p. 15 et 16.
- [Programmes et ressources du cycle 4 (éduscol)](https://eduscol.education.gouv.fr/4362/enseigner-au-cycle-4)

## Vidéos et liens

- [Vidéo — mrjaillet1 : le tri par sélection](https://youtu.be/8u3Yq-5DTN8)
- [Vidéo — Bouillon de culture numérique : la recherche dichotomique](https://youtu.be/p-r_7UMwPTo)
- [Vidéo — Yvan Monka : comprendre la dichotomie (lycée)](https://youtu.be/V7mlMCSrq1U)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
