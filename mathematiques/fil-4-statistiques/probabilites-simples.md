---
id: Timmy-MAT-STA-PSIM-001
titre: Probabilités simples : quantifier le hasard d'un lot
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, probabilités, cas favorables, événement contraire, rebut, lot]
metiers: [Qualité, Qualité fournisseurs, Achats industriels]
ordre: 2
resume: Une probabilité dit, avant de tirer au hasard, quelle chance a un événement d'arriver. On la calcule en comptant les cas favorables. Elle sert à prévoir le nombre de pièces à jeter dans une production, ou à comparer deux fournisseurs.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Vient de** : [statistiques descriptives](statistiques-descriptives.md) · **Sert à** : [probabilités conditionnelles et loi binomiale](probabilites-conditionnelles-binomiale.md), [estimation et tests](estimation-tests-hypothese.md), [fiabilité](fiabilite.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · probabilités : vocabulaire, événements certains, impossibles et contraires, lien entre fréquence et probabilité ; la réunion, l'intersection et les expériences à deux épreuves arrivent en 4e à la rentrée 2027, la relation P(A ∪ B) + P(A ∩ B) = P(A) + P(B) et la simulation en 3e à la rentrée 2028

**À la fin de ce cours, vous saurez :**

- calculer la probabilité d'un événement et de son contraire (exercices 1 et 2) ;
- calculer la probabilité d'avoir au moins un défaut sur deux (exercices 2, 3 et 4) ;
- lire un arbre pour deux tirages de suite (exercice 5) ;
- prévoir un nombre moyen, puis décider d'une production ou d'un achat (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une proportion annoncée à l'avance

Vous lancez un dé : avant qu'il s'arrête, vous savez déjà que le 6 a une chance sur six de sortir. À l'atelier, on fait le même calcul avec des pièces.

Un **lot**, c'est-à-dire un groupe de pièces fabriquées ensemble, contient 200 pièces, dont 4 sont défectueuses. On prend une pièce au hasard.

- **Expérience aléatoire.** On connaît tous les résultats possibles, sans savoir lequel sortira.
- **Issues.** Ce sont ces résultats possibles : ici, les 200 pièces.
- **Équiprobabilité.** Toutes les pièces ont la même chance d'être tirées : les issues sont **équiprobables**.
- **Événement.** « La pièce est défectueuse » est un événement, réalisé par 4 issues.
- **Probabilité.** C'est la part des pièces défectueuses dans le lot : 4 sur 200, soit 0,02 ou 2 %.

Quand toutes les issues ont la même chance, une probabilité est donc une proportion, mais annoncée **avant** le tirage. Elle est toujours comprise entre 0 (l'événement est **impossible**) et 1 (il est **certain**).

::: facile
Un lot a 200 pièces.
4 pièces ont un défaut.
On prend 1 pièce au hasard.
La chance d'avoir une pièce avec un défaut est 4 sur 200.
Cette chance s'appelle une **probabilité**.
Une probabilité est toujours entre 0 et 1.
:::

## L'événement contraire

Une pièce sans défaut est dite **conforme**. Tirer une pièce conforme, c'est exactement « ne pas tirer une défectueuse » : c'est l'**événement contraire**, noté $\bar{A}$ quand l'événement est noté $A$. Ces deux événements se partagent tout le lot : leurs probabilités s'additionnent pour faire 1. Quand un événement est compliqué à compter, on compte souvent son contraire.

::: facile
Avoir une pièce bonne est le **contraire** d'avoir une pièce avec un défaut.
Les 2 probabilités font 1 ensemble.
On calcule l'une avec l'autre : 1 moins l'autre.
:::

## Deux défauts qui peuvent se cumuler

Une pièce peut avoir un défaut de diamètre ($A$), un défaut de rugosité ($B$), ou les deux. La **rugosité** décrit les petites bosses d'une surface : une surface trop rugueuse gratte sous le doigt.

- **Réunion.** « Au moins un des deux défauts » est l'événement $A \cup B$, qui se lit « $A$ ou $B$ ». Ce « ou » accepte aussi les pièces qui ont les deux.
- **Intersection.** « Les deux défauts » est l'événement $A \cap B$, qui se lit « $A$ et $B$ ».
- **Attention.** Pour « au moins un défaut », on ne peut pas simplement additionner : les pièces qui ont les deux défauts seraient comptées deux fois. On les retire une fois.

::: facile
Une pièce peut avoir 2 défauts.
« Au moins 1 défaut » s'écrit $A \cup B$.
« Les 2 défauts » s'écrit $A \cap B$.
Attention : on compte 1 seule fois les pièces avec les 2 défauts.
:::

## Fréquence observée et probabilité

Statistiques et probabilités regardent la même production dans deux sens :

- **En arrière : la fréquence.** Sur 500 pièces contrôlées, 12 étaient défectueuses, soit une fréquence de 0,024 ([statistiques](statistiques-descriptives.md)).
- **En avant : la probabilité.** Si la machine ne change pas, on **estime** que la prochaine pièce sera défectueuse avec une probabilité proche de 0,024.
- **Le lien.** Quand on répète l'expérience un grand nombre de fois, la fréquence observée **se stabilise** autour de la probabilité. On peut **simuler** l'expérience (tableur, programme) pour le voir.
- **Plus tard.** Au lycée, ce résultat s'appellera la **loi des grands nombres**.

```mermaid
flowchart TB
    L["Lot : toutes<br/>les issues possibles"] --> F["Compter les issues<br/>favorables"]
    F --> P["P(A) = favorables<br/>÷ possibles"]
    P --> C["Contraire :<br/>1 − P(A)"]
    P --> U["A ∪ B :<br/>retirer A ∩ B"]
    P --> G["Beaucoup de tirages :<br/>fréquence ≈ P(A)"]
```

> **À retenir** :
>
> - **Probabilité.** Quand les issues ont la même chance, c'est la part des cas favorables, toujours entre 0 et 1.
> - **Contraire.** Les probabilités d'un événement et de son contraire font 1 ensemble.

::: facile
On contrôle beaucoup de pièces.
On compte la part de pièces avec un défaut : c'est la **fréquence**.
Avec beaucoup de pièces, la fréquence devient proche de la probabilité.
On peut le voir avec un programme.
:::

# Les formules

## Probabilité d'un événement et de son contraire

Quand toutes les issues ont la même chance :

$$P(A) = \frac{\text{nombre d'issues favorables}}{\text{nombre d'issues possibles}}$$

L'événement contraire a pour probabilité :

$$P(\bar{A}) = 1 - P(A)$$

- $P(A)$ : la probabilité de l'événement $A$ ;
- issues favorables : celles qui réalisent $A$ ;
- $\bar{A}$ (« $A$ barre ») : l'événement contraire de $A$.

Par exemple, avec un dé équilibré, la probabilité d'obtenir 6 vaut $1 / 6$, et celle de ne pas l'obtenir $1 - 1 / 6 = 5 / 6$.

La seconde formule reste vraie même si les issues n'ont pas toutes la même chance.

**Ce que cela représente.**

- **Données.** Le dessin montre le lot de 200 pièces, une case par pièce ; 4 cases rouges sont défectueuses.
- **Méthode.** Les cases rouges sont les issues favorables, les blanches l'événement contraire : $4 + 196 = 200$.
- **Résultat.** On compte les cases rouges :

  $$P(\text{défectueuse}) = \frac{4}{200} = 0{,}02$$

  Puis les cases blanches :

  $$P(\text{conforme}) = \frac{196}{200} = 0{,}98 = 1 - 0{,}02$$

- **Interprétation.** Un événement et son contraire se partagent toutes les issues : leurs probabilités font 1.

![Une grille de 20 × 10 cases représentant 200 pièces, dont 4 rouges (défectueuses) et 196 blanches (conformes) ; P(défectueuse) = 4/200 = 0,02 et P(conforme) = 196/200 = 0,98](img/prob-grille.svg)

::: demonstration Un événement et son contraire

**Données.** Une expérience qui a $N$ issues, toutes de même chance ; un événement $A$ réalisé par $a$ de ces issues.

**On cherche.** $P(A)$, puis $P(\bar{A})$.

**Raisonnement.** Démonstration directe : on partage la probabilité totale en parts égales, puis on compte les issues.

**Étape 1, la probabilité d'une issue.** Les probabilités de toutes les issues ont pour somme 1. Les $N$ issues ont la même chance, donc chacune a la probabilité $\frac{1}{N}$.

**Étape 2, la probabilité de $A$.** On additionne les probabilités des $a$ issues qui réalisent $A$ :

$$P(A) = a \times \frac{1}{N} = \frac{a}{N}$$

C'est le nombre d'issues favorables divisé par le nombre d'issues possibles.

**Étape 3, l'événement contraire.** Les autres issues, au nombre de $N - a$, réalisent $\bar{A}$ :

$$P(\bar{A}) = \frac{N - a}{N}$$

On sépare la fraction en deux :

$$P(\bar{A}) = \frac{N}{N} - \frac{a}{N} = 1 - P(A)$$

**Conclusion.** La probabilité d'un événement est la part des issues favorables. Celle de son contraire est le complément à 1. Une probabilité est un nombre sans unité, entre 0 et 1.

**Source.** [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014, « Définitions », propriété (ii), et « Cas élémentaire : équiprobabilité »](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf)

:::

## Probabilité de « A ou B »

Pour deux événements $A$ et $B$ d'une même expérience :

$$P(A \cup B) + P(A \cap B) = P(A) + P(B)$$

On en tire la probabilité de « $A$ ou $B$ » :

$$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$

- $A \cup B$ : au moins l'un des deux événements est réalisé ;
- $A \cap B$ : les deux événements sont réalisés à la fois.

Si $A$ et $B$ ne peuvent pas être réalisés en même temps (événements **incompatibles**), $A \cap B$ ne contient aucune issue. Alors $P(A \cap B) = 0$, et on additionne simplement.

**Ce que cela représente.**

- **Données.** Lot de 100 pièces : 5 ont un défaut de diamètre, 3 un défaut de rugosité, une seule a les deux.
- **Méthode.** On note $A$ : « défaut de diamètre », $B$ : « défaut de rugosité ». Sur la grille, $1$ case violette ($A \cap B$), $5 - 1 = 4$ orange ($A$ seul), $3 - 1 = 2$ bleues ($B$ seul).
- **Résultat.** La case violette est comptée dans $A$ et dans $B$, on la retire une fois : $5 + 3 - 1 = 7$ pièces à défaut.
- **Interprétation.** C'est exactement ce que fait la formule : $P(A) + P(B) - P(A \cap B)$.

$$P(\text{au moins un défaut}) = \frac{5}{100} + \frac{3}{100} - \frac{1}{100} = \frac{7}{100}$$

Il y a bien 7 cases colorées.

![Une grille de 10 × 10 cases : 4 orange (défaut de diamètre seul), 2 bleues (rugosité seule), 1 violette (les deux) ; P(au moins un défaut) = 5/100 + 3/100 − 1/100 = 7/100](img/prob-reunion.svg)

::: demonstration Compter la réunion sans compter deux fois

**Données.** Une expérience qui a $N$ issues de même chance. L'événement $A$ est réalisé par $a$ issues et l'événement $B$ par $b$ issues. Parmi elles, $c$ issues réalisent les deux à la fois.

**On cherche.** Le lien entre $P(A \cup B)$, $P(A \cap B)$, $P(A)$ et $P(B)$.

**Raisonnement.** Démonstration directe : on sépare les issues en trois groupes qui n'ont rien en commun, puis on les compte.

**Étape 1, trois groupes.** Les issues qui réalisent $A$ ou $B$ se rangent ainsi :

- celles qui réalisent $A$ seulement : il y en a $a - c$ ;
- celles qui réalisent $B$ seulement : il y en a $b - c$ ;
- celles qui réalisent les deux : il y en a $c$.

**Étape 2, compter la réunion.** On additionne les trois groupes :

$$(a - c) + (b - c) + c = a + b - c$$

**Étape 3, passer aux probabilités.** On divise chaque nombre par $N$ :

$$P(A \cup B) = \frac{a}{N} + \frac{b}{N} - \frac{c}{N}$$

On reconnaît les trois probabilités :

$$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$

**Étape 4, l'écriture du programme.** On ajoute $P(A \cap B)$ aux deux membres :

$$P(A \cup B) + P(A \cap B) = P(A) + P(B)$$

**Conclusion.** Les issues communes sont comptées dans $A$ et dans $B$ : on les retire une fois. Si $A$ et $B$ sont incompatibles, $c$ est nul et on additionne simplement. Ces probabilités sont des nombres sans unité.

**Source.** [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014, « Définitions », propriété (iv)](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf)

:::

## Deux tirages de suite

On tire une pièce, puis une seconde. Un **arbre** montre tous les cas : une branche par résultat, avec sa probabilité. Une suite de deux branches s'appelle un **chemin**.

On multiplie les probabilités le long d'un chemin. Pour deux bonnes pièces :

$$P(\text{bonne, puis bonne}) = \frac{b}{N} \times \frac{b'}{N'}$$

- $b$ sur $N$ : les bonnes pièces dans le bac au premier tirage ;
- $b'$ sur $N'$ : les bonnes pièces dans le bac au second tirage, quand la première était bonne.

**Avec remise**, on remet la première pièce : le bac ne change pas. **Sans remise**, on la garde : il y a une pièce de moins, et une bonne de moins.

Quand plusieurs chemins conviennent, on additionne leurs probabilités : deux chemins différents sont incompatibles.

::: demonstration Deux tirages de suite : pourquoi on multiplie

**Données.** Un bac contient $N$ pièces de même chance, dont $b$ bonnes. Quelle que soit la première pièce tirée, le second tirage se fait parmi $N'$ pièces de même chance. Si la première était bonne, $b'$ d'entre elles sont bonnes.

**On cherche.** La probabilité de tirer deux bonnes pièces.

**Raisonnement.** Démonstration directe : on compte les couples possibles, puis les couples favorables.

**Étape 1, les couples possibles.** Chaque premier tirage peut être suivi de $N'$ seconds tirages. Il y a $N \times N'$ couples, tous de même chance.

**Étape 2, les couples favorables.** Chaque bonne pièce au premier tirage peut être suivie de $b'$ bonnes pièces. Il y a $b \times b'$ couples favorables.

**Étape 3, la probabilité.** On divise, puis on sépare la fraction en un produit :

$$\frac{b \times b'}{N \times N'} = \frac{b}{N} \times \frac{b'}{N'}$$

**Conclusion.** La probabilité de ce chemin est le produit des probabilités de ses deux branches. Le même décompte marche pour les autres chemins. C'est un nombre sans unité.

**Source.** [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014, « Probabilités conditionnelles » et « Événements indépendants »](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf)

:::

**Ce que cela représente.**

- **Données.** Un bac de 4 pièces, dont 3 bonnes (1, 2 et 3) et 1 défectueuse (4). On en tire deux de suite.
- **Méthode.** Chaque case du dessin est un couple : la ligne donne le premier tirage, la colonne le second. Les cases vertes sont les couples de bonnes pièces : $3 \times 3 = 9$ avec remise, et $3 \times 2 = 6$ sans remise.
- **Résultat.** Avec remise, 9 couples sur 16 :

  $$\frac{3}{4} \times \frac{3}{4} = \frac{9}{16} = 0{,}5625$$

  Sans remise, 6 couples sur 12 :

  $$\frac{3}{4} \times \frac{2}{3} = \frac{6}{12} = 0{,}5$$

- **Interprétation.** Sans remise, on ne peut pas tirer deux fois la même pièce : les 4 cases grises disparaissent, dont 3 étaient favorables.

![Deux grilles de 4 × 4 couples pour un bac de 3 bonnes pièces et 1 défectueuse. Avec remise : 9 cases vertes sur 16, soit 3/4 × 3/4 = 9/16. Sans remise : la diagonale est grise, il reste 6 cases vertes sur 12, soit 3/4 × 2/3 = 6/12](img/ps-couples.svg)

## Fréquence et probabilité

On répète $n$ fois la même expérience, toujours dans les mêmes conditions. Si l'événement $A$ se produit $k$ fois, sa **fréquence** est le quotient $k / n$.

Quand $n$ devient grand, la fréquence se stabilise autour de $P(A)$. Ce résultat est admis au collège. Il se démontre après le bac : c'est la [loi des grands nombres, démontrée dans le cours de Laurent Tournier, université Paris 13](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf).

**Ce que cela représente.**

- **Données.** Une **simulation** : chaque pièce est défectueuse avec la probabilité 0,024.
- **Méthode.** Après $n$ pièces dont $k$ défectueuses, on trace la fréquence $k / n$, pour $1 \le n \le 5\,000$.
- **Résultat.** Après 10 pièces, la fréquence est environ quatre fois trop grande : $1 / 10 = 0{,}1$. Après 50 pièces, $1 / 50 = 0{,}02$. Après 500 pièces, $12 / 500 = 0{,}024$. Après 5 000 pièces, $112 / 5\,000 = 0{,}0224$.
- **Interprétation.** Les grands écarts disparaissent, mais la fréquence continue de bouger un peu. À 500 pièces, elle tombe juste par hasard. Sur un petit lot, elle peut être très loin de la probabilité.

![Fréquence des pièces défectueuses en fonction du nombre de pièces (échelle logarithmique de 1 à 5 000) : la courbe monte à 0,14 au début, passe par 0,1 à 10 pièces, 0,02 à 50, 0,024 à 500 et 0,0224 à 5 000, de plus en plus près de la droite 0,024](img/prob-frequence.svg)

```python run
import random

PROBABILITY = 0.024
CHECKPOINTS = (10, 50, 500, 5000)

random.seed(3)
defective = 0
for n in range(1, 5001):
    defective += random.random() < PROBABILITY
    if n in CHECKPOINTS:
        frequency = f"{defective / n:.4f}".replace(".", ",")
        print(f"{n} pièces, défectueuses : {defective}, fréquence {frequency}")
```

## Le nombre moyen attendu

On répète $n$ fois une expérience où $A$ a la probabilité $p$. En moyenne, $A$ se produit $M$ fois :

$$M = n \times p$$

- $n$ : le nombre de répétitions, par exemple le nombre de pièces ;
- $p$ : la probabilité de l'événement à chaque répétition ;
- $M$ : le **nombre moyen attendu**, une moyenne sur un très grand nombre de séries.

Par exemple, en 60 lancers d'un dé équilibré, on obtient en moyenne $60 \times 1 / 6 = 10$ fois le 6.

::: demonstration Pourquoi on multiplie n par p

**Données.** Une série compte $n$ répétitions de la même expérience, où $A$ a la probabilité $p$. On fait $s$ séries, avec $s$ très grand. En tout, $A$ se produit $K$ fois.

**On cherche.** Le nombre moyen de réalisations de $A$ par série.

**Raisonnement.** Démonstration directe : on exprime la moyenne par série avec la fréquence de $A$ sur toutes les séries réunies.

:::: calcul De la fréquence au nombre moyen
- [3] La moyenne par série est le total divisé par le nombre de séries :

  $$M = \frac{K}{s}$$

- [4] On multiplie en haut et en bas par $n$, puis on isole le facteur $n$ :

  $$\frac{K}{s} = \frac{n \times K}{n \times s} = n \times \frac{K}{n \times s}$$

- [3] En tout, on a fait $n \times s$ répétitions. Le dernier quotient est donc la fréquence de $A$. Elle se stabilise autour de $p$ quand $s$ devient grand.
- [1] La moyenne par série se stabilise autour de :

  $$M = n \times p$$

::::

**Conclusion.** Le nombre moyen attendu est le nombre de répétitions multiplié par la probabilité. Il se compte en réalisations de $A$, par exemple en pièces.

**Source.** [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014, « Loi binomiale de paramètres n et p »](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf) pour le résultat.

:::

**Ce que cela représente.**

- **Données.** Une machine donne une pièce défectueuse avec la probabilité 0,02. On fabrique 1 000 pièces.
- **Méthode.** On multiplie le nombre de pièces par la probabilité : $M = n \times p$.
- **Résultat.** $M = 1\,000 \times 0{,}02 = 20$ pièces défectueuses en moyenne.
- **Interprétation.** Un jour, on en trouvera 17, un autre 23 : seule la moyenne sur beaucoup de jours se rapproche de 20.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $P(A)$ | probabilité de l'événement $A$ | probabilité qu'une pièce soit hors tolérance |
| issues possibles | tous les résultats, de même chance | les 200 pièces du lot |
| $\bar{A}$ | événement contraire, « non $A$ » | la pièce est conforme |
| $A \cap B$ | intersection, « $A$ et $B$ » : les deux à la fois | défaut de diamètre et de rugosité |
| $A \cup B$ | réunion, « $A$ ou $B$ » : au moins l'un des deux | pièce à reprendre |
| fréquence $k \div n$ | proportion observée sur $n$ essais | part de pièces jetées sur une journée |
| $M$ | nombre moyen attendu sur $n$ essais | pièces à jeter prévues par jour |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Statistiques :<br/>fréquences observées"] --> N["Probabilités<br/>simples"]
    N --> C["Probabilités<br/>conditionnelles"]
    N --> B["Loi binomiale :<br/>n tirages"]
    B --> E["Estimation, tests<br/>(BUT)"]
    C --> F["Fiabilité : R(t)<br/>(BUT)"]
```

Les [statistiques descriptives](statistiques-descriptives.md) donnent des fréquences, observées après coup. Ce cours s'en sert pour estimer des probabilités, donc pour prévoir.

- **Au lycée.** La [suite](probabilites-conditionnelles-binomiale.md) répond à deux questions. Que devient une probabilité quand on sait déjà quelque chose (le lot vient de la machine 2) ? Combien de pièces défectueuses dans un échantillon de 20 ?
- **Au BUT.** L'[estimation](estimation-tests-hypothese.md) dit à quel point on peut se fier à une fréquence observée. La [fiabilité](fiabilite.md) calcule la probabilité qu'une machine fonctionne encore après $t$ heures.

# Exemple travaillé

**Prendre une pièce dans un lot contrôlé.** Sur les 500 pièces d'un lot, 12 sont hors tolérance : leur cote sort des limites du plan. Elles sont donc défectueuses. On prend une pièce au hasard dans ce lot.

**Étape 1, la probabilité qu'elle soit hors tolérance.** Les 500 pièces ont la même chance d'être tirées ; 12 sont favorables :

$$P(\text{défectueuse}) = \frac{12}{500} = 0{,}024 = 2{,}4\ \%$$

**Étape 2, la probabilité qu'elle soit conforme.** C'est l'événement contraire :

$$P(\text{conforme}) = 1 - 0{,}024 = 0{,}976 = 97{,}6\ \%$$

**Étape 3, le nombre moyen attendu sur 20 pièces.** La machine continue à produire. Si elle garde ce taux, 20 nouvelles pièces contiennent en moyenne

$$M = 20 \times 0{,}024 = 0{,}48 \text{ pièce défectueuse}$$

**Étape 4, interpréter.** 0,48 n'est pas un nombre de pièces qu'on peut trouver dans un lot précis : un lot de 20 contiendra 0, 1, 2… défectueuses. C'est une **moyenne** sur beaucoup de lots de 20. Le cours suivant ([loi binomiale](probabilites-conditionnelles-binomiale.md)) donnera la probabilité de chaque cas.

![Une grille de 25 × 20 cases représentant 500 pièces, dont 12 rouges ; une barre empilée 97,6 % conformes et 2,4 % défectueuses ; sur 20 pièces, 0,48 défectueuse en moyenne](img/prob-graphe-ex.svg)

**Sur le graphe.**

- **Cases rouges.** Les 12 défectueuses sont dispersées dans les 500 : on ne sait pas où tombera la prochaine.
- **Barre de droite.** Elle partage le lot : 97,6 % de conformes et 2,4 % de défectueuses.
- **Interprétation.** Les deux parts font 100 % : c'est la règle de l'événement contraire.

# Pièges classiques

> **Piège classique** : diviser par le mauvais nombre.
>
> - **Copie fautive.** « Le lot a 4 pièces défectueuses et 196 bonnes, donc $P = 4 / 196$. »
> - **Diagnostic.** On a comparé les défectueuses aux bonnes. On divise par **toutes** les issues possibles.
> - **Correction.** $P = 4 / 200 = 0{,}02$. Et si vous trouvez plus que 1, comme $200 / 4 = 50$, la fraction est à l'envers.

> **Piège n°2** : additionner deux défauts qui peuvent se cumuler.
>
> - **Copie fautive.** « P(diamètre) = 0,05 et P(rugosité) = 0,03, donc P(au moins un défaut) = 0,08. »
> - **Diagnostic.** Les pièces qui ont les deux défauts sont comptées deux fois.
> - **Correction.** On retire $P(A \cap B)$. Si une pièce sur 100 a les deux défauts : $0{,}05 + 0{,}03 - 0{,}01 = 0{,}07$.

> **Piège n°3** : prendre un nombre moyen pour une certitude.
>
> - **Copie fautive.** « $1\,000 \times 0{,}02 = 20$, donc il y aura exactement 20 pièces défectueuses. »
> - **Diagnostic.** 20 est une moyenne sur beaucoup de lots de 1 000 pièces.
> - **Correction.** On écrit « en moyenne 20 pièces ». Un lot précis en contiendra un peu plus ou un peu moins.

> **Piège n°4** : oublier que le bac change après un tirage sans remise.
>
> - **Copie fautive.** « 8 bonnes pièces sur 10, donc deux bonnes sans remise : $0{,}8 \times 0{,}8 = 0{,}64$. »
> - **Diagnostic.** Après une bonne pièce, il reste 7 bonnes pièces sur 9, et non 8 sur 10.
> - **Correction.** On recompte le bac avant chaque tirage : $8 / 10 \times 7 / 9 = 56 / 90 \approx 0{,}622$.

> **Piège n°5** : juger une machine sur un petit échantillon.
>
> - **Copie fautive.** « Une pièce défectueuse sur 10 : la probabilité d'un défaut est 0,1. »
> - **Diagnostic.** Sur 10 pièces, la fréquence peut être très loin de la probabilité. Dans la simulation du cours, elle valait aussi 0,1 alors que la probabilité était 0,024.
> - **Correction.** On contrôle beaucoup plus de pièces avant de conclure.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Un roulement pris au hasard

**Difficulté : 1/5**

**Énoncé.** Un bac du magasin contient 40 roulements, des bagues à billes qui aident un axe à tourner. Il y a 24 roulements de type 6204, 10 de type 6205 et 6 de type 6206. Un technicien en prend un au hasard, sans regarder.

1. Quelle est la probabilité qu'il prenne un 6204 ?
2. Quelle est la probabilité qu'il ne prenne pas un 6204 ?
3. Vérifier ce résultat en comptant les 6205 et les 6206.

**Solution**

1. **Un 6204.** Il y a 24 issues favorables sur 40 : $P(6204) = 24 / 40 = 0{,}6$.
2. **Pas un 6204.** C'est l'événement contraire : $1 - 0{,}6 = 0{,}4$.
3. **Vérification.** Les roulements qui ne sont pas des 6204 sont $10 + 6 = 16$, et $16 / 40 = 0{,}4$.

::: demonstration

**Données.** 40 roulements, tous ayant la même chance d'être pris : 24 de type 6204, 10 de type 6205, 6 de type 6206.

**On cherche.** La probabilité de prendre un 6204 et celle de l'événement contraire.

**Raisonnement.** Démonstration directe : on compte les issues favorables, puis on applique la règle de l'événement contraire.

**Étape 1, les formules.** On note $A$ l'événement « prendre un 6204 », réalisé par $a$ roulements sur $N$. Les issues sont équiprobables :

$$P(A) = \frac{a}{N}$$

« Ne pas prendre un 6204 » est l'événement contraire :

$$P(\bar{A}) = 1 - P(A)$$

**Étape 2, un 6204 en nombres.** On remplace :

$$\frac{24}{40} = 0{,}6$$

**Étape 3, le contraire en nombres.**

$$1 - 0{,}6 = 0{,}4$$

**Étape 4, la vérification.** Les issues favorables au contraire sont les 6205 et les 6206 :

$$\frac{10 + 6}{40} = \frac{16}{40} = 0{,}4$$

**Conclusion.** La probabilité de prendre un 6204 vaut 0,6 et celle de ne pas en prendre un vaut 0,4 ; les deux calculs concordent.

:::

```python run
from fractions import Fraction

BEARINGS = {"6204": 24, "6205": 10, "6206": 6}


def fr(value):
    return f"{float(value):.1f}".replace(".", ",")


total = sum(BEARINGS.values())
p_6204 = Fraction(BEARINGS["6204"], total)
p_other = Fraction(BEARINGS["6205"] + BEARINGS["6206"], total)
print(f"P(6204) = {fr(p_6204)} ; contraire : {fr(1 - p_6204)}")
same = "oui" if p_other == 1 - p_6204 else "non"
print(f"en comptant les 6205 et les 6206 : {fr(p_other)} ; égal : {same}")
```

![Exercice 1 : le bac de 40 roulements, une case par roulement : 6204 : 24 (bleu), 6205 : 10 (vert), 6206 : 6 (orange) ; total : 40 ; P(6204) = 0,6](img/ps-roulements.svg)

**Sur le graphe.**

- **Cases bleues.** Les 24 roulements 6204 occupent un peu plus de la moitié du bac.
- **Cases vertes et orange.** Les 16 autres forment l'événement contraire.
- **Interprétation.** Les deux parts se partagent tout le bac : leurs probabilités, 0,6 et 0,4, font 1.

## Exercice 2 — Deux défauts qui ne se cumulent pas

**Difficulté : 2/5**

Un lot de 250 vis contient 8 vis à tête abîmée et 15 vis trop longues. Aucune vis n'a les deux défauts.

1. Quelle est la probabilité qu'une vis prise au hasard ait la tête abîmée ? Qu'elle soit trop longue ?
2. Quelle est la probabilité qu'elle soit défectueuse (au moins un défaut) ? Qu'elle soit bonne ?

**Solution**

1. **Chaque défaut.**

   $$P(\text{abîmée}) = \frac{8}{250} = 0{,}032 \qquad P(\text{trop longue}) = \frac{15}{250} = 0{,}06$$

2. **Au moins un défaut.** Les défauts ne se cumulent pas (événements incompatibles) : on additionne.

   $$P(\text{défectueuse}) = 0{,}032 + 0{,}06 = 0{,}092$$

   « Bonne » est l'événement contraire :

   $$P(\text{bonne}) = 1 - 0{,}092 = 0{,}908 = 90{,}8\ \%$$

   Vérification par le décompte : $8 + 15 = 23$ vis défectueuses, $250 - 23 = 227$ bonnes, et

   $$\frac{227}{250} = 0{,}908$$

::: demonstration

**Données.** 250 vis équiprobables ; 8 à tête abîmée (événement $T$), 15 trop longues (événement $L$) ; aucune n'a les deux défauts.

**On cherche.** $P(T)$, $P(L)$, $P(T \cup L)$ et la probabilité d'une vis bonne.

**Raisonnement.** Démonstration directe : la formule « favorables sur possibles », puis l'incompatibilité et l'événement contraire.

**Étape 1, les formules.** Sur $N$ vis, $t$ réalisent $T$ et $l$ réalisent $L$ :

$$P(T) = \frac{t}{N} \qquad P(L) = \frac{l}{N}$$

Aucune vis n'a les deux défauts : $T$ et $L$ sont incompatibles, donc les probabilités s'additionnent :

$$P(T \cup L) = P(T) + P(L)$$

« La vis est bonne », événement noté $B$, est le contraire de $T \cup L$ :

$$P(B) = 1 - P(T \cup L)$$

**Étape 2, chaque défaut en nombres.**

$$\frac{8}{250} = 0{,}032 \qquad \frac{15}{250} = 0{,}06$$

**Étape 3, une vis défectueuse en nombres.**

$$0{,}032 + 0{,}06 = 0{,}092$$

**Étape 4, une vis bonne en nombres.**

$$1 - 0{,}092 = 0{,}908$$

**Conclusion.** $P(T) = 0{,}032$, $P(L) = 0{,}06$, la probabilité d'une vis défectueuse est 0,092 et celle d'une vis bonne 0,908.

:::

```python run
DAMAGED = 8      # screws with a damaged head
TOO_LONG = 15    # screws that are too long
TOTAL = 250


def fr(value):
    return f"{value:.3f}".replace(".", ",")


faulty = DAMAGED + TOO_LONG
good = TOTAL - faulty
print(f"P(T) = {fr(DAMAGED / TOTAL)} ; P(L) = {fr(TOO_LONG / TOTAL)}")
print(f"P(T ∪ L) = {fr(faulty / TOTAL)} ; P(bonne) = {fr(good / TOTAL)}")
print(f"décompte : {good} bonnes vis sur {TOTAL}")
```

![Une grille de 25 × 10 cases représentant 250 vis : 8 orange (tête abîmée) et 15 bleues (trop longues), aucune case des deux couleurs ; défectueuse 23/250 = 0,092, bonne 227/250 = 0,908](img/prob-graphe-ex1.svg)

**Sur le graphe.**

- **Cases colorées.** Aucune case n'a deux couleurs : les deux défauts n'arrivent jamais ensemble.
- **Cases blanches.** Les 227 cases blanches sont les vis bonnes.
- **Interprétation.** Les événements sont incompatibles : on peut additionner 8 et 15.

## Exercice 3 — Deux défauts qui se cumulent

**Difficulté : 3/5**

Sur 120 pièces, 9 ont un défaut de diamètre, 6 un défaut de rugosité, et 3 ont les deux.

1. Combien de pièces ont seulement un défaut de diamètre ? Seulement un défaut de rugosité ?
2. Calculer la probabilité qu'une pièce prise au hasard ait au moins un défaut.

**Solution**

1. **Défauts seuls.** Les 3 pièces aux deux défauts font partie des 9 et des 6 : diamètre seul $9 - 3 = 6$, rugosité seule $6 - 3 = 3$.

2. **Au moins un défaut.**

   $$P(D \cup R) = \frac{9}{120} + \frac{6}{120} - \frac{3}{120} = \frac{12}{120} = 0{,}1$$

   Vérification : $6 + 3 + 3 = 12$ pièces ont au moins un défaut. Additionner $9 + 6 = 15$ aurait compté les 3 pièces aux deux défauts deux fois.

::: demonstration

**Données.** 120 pièces équiprobables ; 9 ont un défaut de diamètre ($D$), 6 un défaut de rugosité ($R$), 3 ont les deux.

**On cherche.** Le nombre de pièces qui ont un seul des deux défauts, puis $P(D \cup R)$.

**Raisonnement.** Démonstration directe : la relation entre réunion et intersection, puis un contrôle par décompte.

**Étape 1, la formule.** Les pièces qui ont les deux défauts sont comptées dans $D$ et dans $R$. On les retire une fois :

$$P(D \cup R) = P(D) + P(R) - P(D \cap R)$$

**Étape 2, les défauts seuls.** Les 3 pièces de $D \cap R$ sont comptées dans les 9 et dans les 6 : diamètre seul $9 - 3 = 6$ pièces, rugosité seule $6 - 3 = 3$ pièces.

**Étape 3, la réunion en nombres.** Les trois fractions ont le même dénominateur :

$$\frac{9}{120} + \frac{6}{120} - \frac{3}{120} = \frac{12}{120} = 0{,}1$$

**Étape 4, le contrôle.** Par le décompte, $6 + 3 + 3 = 12$ pièces ont au moins un défaut : c'est le même numérateur.

**Conclusion.** 6 pièces ont un défaut de diamètre seul, 3 un défaut de rugosité seul, et $P(D \cup R) = 0{,}1$.

:::

```python run
DIAMETER = 9     # parts with a diameter fault
ROUGHNESS = 6    # parts with a roughness fault
BOTH = 3         # parts with both faults
TOTAL = 120

only_diameter = DIAMETER - BOTH
only_roughness = ROUGHNESS - BOTH
faulty = only_diameter + only_roughness + BOTH
probability = (DIAMETER + ROUGHNESS - BOTH) / TOTAL
print(f"diamètre seul : {only_diameter} ; rugosité seule : {only_roughness}")
print(f"P(D ∪ R) = {probability:.1f}".replace(".", ","))
print(f"décompte : {faulty} pièces")
```

![Une grille de 12 × 10 cases représentant 120 pièces : 6 orange (diamètre seul), 3 bleues (rugosité seule), 3 violettes (les deux) ; P(D ou R) = 9/120 + 6/120 − 3/120 = 12/120 = 0,1](img/prob-graphe-ex2.svg)

**Sur le graphe.**

- **Cases colorées.** On compte 12 cases : 6 orange, 3 bleues et 3 violettes.
- **Interprétation.** Les cases violettes ont les deux défauts : ce sont celles que la formule retire une fois.

## Exercice 4 — Deux machines, un seul bac

**Difficulté : 3/5**

**Énoncé.** Deux machines versent leurs pièces dans le même bac. En fin de poste, le bac contient 200 pièces : 120 viennent de la machine M1, dont 6 défectueuses, et 80 de la machine M2, dont 8 défectueuses. On prend une pièce au hasard.

1. Calculer la probabilité de l'événement $D$ : « la pièce est défectueuse ».
2. Calculer la probabilité que la pièce vienne de M1 et soit défectueuse.
3. Calculer la probabilité de « la pièce vient de M2 ou elle est défectueuse » (ou les deux), avec la formule du cours, puis en comptant les pièces.

**Solution**

1. **Défectueuse.** Il y a $6 + 8 = 14$ pièces défectueuses : $P(D) = 14 / 200 = 0{,}07$.
2. **M1 et défectueuse.** 6 pièces sur 200 : $6 / 200 = 0{,}03$.
3. **M2 ou défectueuse.** $P(M_2) = 80 / 200 = 0{,}4$ et $P(M_2 \cap D) = 8 / 200 = 0{,}04$. La formule donne $0{,}4 + 0{,}07 - 0{,}04 = 0{,}43$. En comptant : les 80 pièces de M2 et les 6 défectueuses de M1 font 86 pièces, et $86 / 200 = 0{,}43$.

::: demonstration

**Données.** 200 pièces : M1 en a produit 120, dont 6 défectueuses ; M2 en a produit 80, dont 8 défectueuses.

**On cherche.** $P(D)$, $P(M_1 \cap D)$ et $P(M_2 \cup D)$.

**Raisonnement.** Démonstration directe : on compte les issues favorables, puis on applique la relation entre réunion et intersection.

**Étape 1, les formules.** On note $d_1$ et $d_2$ les nombres de défectueuses des deux machines, sur $N$ pièces. Les défectueuses s'ajoutent :

$$P(D) = \frac{d_1 + d_2}{N}$$

Pour « M1 et défectueuse », seules les défectueuses de M1 conviennent :

$$P(M_1 \cap D) = \frac{d_1}{N}$$

Pour « M2 ou défectueuse », on retire une fois les pièces communes :

$$P(M_2 \cup D) = P(M_2) + P(D) - P(M_2 \cap D)$$

**Étape 2, une défectueuse en nombres.**

$$\frac{6 + 8}{200} = \frac{14}{200} = 0{,}07$$

**Étape 3, M1 et défectueuse en nombres.**

$$\frac{6}{200} = 0{,}03$$

**Étape 4, M2 ou défectueuse en nombres.** M2 a fait 80 pièces sur 200, soit 0,4. Les deux événements ont 8 pièces en commun, soit 0,04 :

$$0{,}4 + 0{,}07 - 0{,}04 = 0{,}43$$

**Étape 5, le comptage.** On compte les 80 pièces de M2, puis les 6 défectueuses de M1 :

$$\frac{80 + 6}{200} = \frac{86}{200} = 0{,}43$$

**Conclusion.** $P(D) = 0{,}07$, $P(M_1 \cap D) = 0{,}03$ et $P(M_2 \cup D) = 0{,}43$ ; la formule et le comptage concordent.

:::

```python run
from fractions import Fraction

MACHINES = {"M1": (120, 6), "M2": (80, 8)}  # (parts, defective)


def fr(value):
    return f"{float(value):.2f}".replace(".", ",")


total = sum(n for n, _ in MACHINES.values())
p_d = Fraction(sum(d for _, d in MACHINES.values()), total)
p_m1_d = Fraction(MACHINES["M1"][1], total)
p_m2 = Fraction(MACHINES["M2"][0], total)
p_m2_d = Fraction(MACHINES["M2"][1], total)
by_formula = p_m2 + p_d - p_m2_d
by_count = Fraction(MACHINES["M2"][0] + MACHINES["M1"][1], total)
print(f"P(D) = {fr(p_d)} ; P(M1 et D) = {fr(p_m1_d)}")
print(f"P(M2 ou D) : formule {fr(by_formula)}, comptage {fr(by_count)}")
```

![Exercice 4 : 200 pièces, une case par pièce ; M1 : 120 pièces, 6 défectueuses (rouge) ; M2 : 80 pièces, 8 défectueuses ; défectueuses : 6 + 8 = 14 ; M2 ou défectueuse : 80 + 6 = 86 ; 86/200 = 0,43](img/ps-machines.svg)

**Sur le graphe.**

- **Cases rouges.** Les 14 défectueuses : 6 dans le bloc de M1, 8 dans celui de M2.
- **Bloc de droite.** Les 80 pièces de M2 : 72 bonnes en vert et 8 défectueuses en rouge.
- **Interprétation.** Pour « M2 ou défectueuse », on prend tout le bloc de M2 et les 6 cases rouges de M1. Les 8 rouges de M2 ne sont comptées qu'une fois.

## Exercice 5 — Deux pièces tirées l'une après l'autre

**Difficulté : 4/5**

**Énoncé.** Un bac contient 10 pièces, dont 2 défectueuses. Un contrôleur prend une pièce au hasard, note si elle est bonne ($B$) ou défectueuse ($D$), puis la remet dans le bac. Il recommence une seconde fois.

1. Construire l'arbre des deux tirages et indiquer la probabilité de chaque branche.
2. Calculer la probabilité que les deux pièces soient bonnes.
3. En déduire la probabilité qu'au moins une des deux pièces soit défectueuse.
4. Le contrôleur ne remet plus la première pièce dans le bac. La probabilité que les deux pièces soient bonnes augmente-t-elle ou diminue-t-elle ?

**Solution**

1. **Arbre.** À chaque tirage, $P(B) = 8 / 10 = 0{,}8$ et $P(D) = 2 / 10 = 0{,}2$, car la pièce est remise.
2. **Deux bonnes.** On multiplie les probabilités le long du chemin $B$-$B$ : $0{,}8 \times 0{,}8 = 0{,}64$.
3. **Au moins une défectueuse.** C'est le contraire de « deux bonnes » : $1 - 0{,}64 = 0{,}36$.
4. **Sans remise.** Après une bonne, il reste 7 bonnes sur 9 pièces : $8 / 10 \times 7 / 9 = 56 / 90 \approx 0{,}622$. La probabilité diminue.

::: demonstration

**Données.** 10 pièces, dont 8 bonnes et 2 défectueuses ; deux tirages successifs, d'abord avec remise, puis sans remise.

**On cherche.** La probabilité de deux bonnes pièces, celle d'au moins une défectueuse, puis la probabilité de deux bonnes sans remise.

**Raisonnement.** Démonstration directe : on lit les chemins de l'arbre, en multipliant les probabilités des branches, puis on passe par l'événement contraire.

**Étape 1, les formules avec remise.** Le bac contient $b$ bonnes pièces sur $N$. Il est le même aux deux tirages, donc les deux branches « bonne » ont la même probabilité $p$ :

$$p = \frac{b}{N}$$

La probabilité d'un chemin est le produit de ses branches. Pour l'événement $A$, « deux bonnes pièces » :

$$P(A) = p \times p = p^2$$

« Au moins une défectueuse » est l'événement contraire :

$$P(\bar{A}) = 1 - P(A)$$

**Étape 2, la formule sans remise.** Après une bonne pièce, il reste $N - 1$ pièces, dont $b - 1$ bonnes. Pour l'événement $S$, « deux bonnes pièces sans remise » :

$$P(S) = \frac{b}{N} \times \frac{b - 1}{N - 1}$$

**Étape 3, avec remise en nombres.** Une pièce est bonne avec la probabilité $8 / 10 = 0{,}8$ et défectueuse avec la probabilité 0,2. Pour deux bonnes :

$$0{,}8 \times 0{,}8 = 0{,}64$$

Pour au moins une défectueuse :

$$1 - 0{,}64 = 0{,}36$$

Contrôle avec les trois autres chemins : $0{,}16 + 0{,}16 + 0{,}04 = 0{,}36$.

**Étape 4, sans remise en nombres.** Il reste 9 pièces, dont 7 bonnes :

$$\frac{8}{10} \times \frac{7}{9} = \frac{56}{90} \approx 0{,}622$$

**Conclusion.** Avec remise, deux bonnes : 0,64, au moins une défectueuse : 0,36. Sans remise, deux bonnes : environ 0,622, un peu moins, car la première bonne pièce n'est plus dans le bac.

:::

```python run
from fractions import Fraction

GOOD, DEFECTIVE = 8, 2


def fr(value, digits=2):
    return f"{float(value):.{digits}f}".replace(".", ",")


total = GOOD + DEFECTIVE
p_good = Fraction(GOOD, total)
both_good = p_good * p_good
at_least_one = 1 - both_good
print(f"avec remise : B-B {fr(both_good)} ; une D ou plus {fr(at_least_one)}")
other_paths = 2 * p_good * (1 - p_good) + (1 - p_good) ** 2
print(f"contrôle par les trois autres chemins : {fr(other_paths)}")
without = p_good * Fraction(GOOD - 1, total - 1)
smaller = "oui" if without < both_good else "non"
print(f"sans remise : B-B ≈ {fr(without, 3)} ; plus petit : {smaller}")
```

![Exercice 5 : arbre des deux tirages avec remise dans un bac de 10 pièces dont 2 défectueuses ; chaque branche : bonne B avec 0,8, défectueuse D avec 0,2 ; issues B-B : 0,64, B-D : 0,16, D-B : 0,16, D-D : 0,04 ; au moins une D : 1 − 0,64 = 0,36](img/ps-arbre.svg)

**Sur le graphe.**

- **Branches.** Chaque nœud se partage en $B$ (0,8) et $D$ (0,2) : la pièce remise, le bac ne change pas.
- **Bout des chemins.** On multiplie le long de chaque chemin : les quatre résultats font $0{,}64 + 0{,}16 + 0{,}16 + 0{,}04 = 1$.
- **Interprétation.** Trois chemins sur quatre contiennent un $D$ : il est plus court de calculer $1 - 0{,}64$.

## Exercice 6 — Combien de temps produire pour livrer la commande ?

**Difficulté : 4/5**

**Énoncé.** Une presse produit 400 pièces par heure, avec un taux de rebut de 1,5 % : c'est la part de pièces ratées, que l'on jette. Le client commande 2 800 pièces bonnes, à livrer en fin de journée. L'équipe travaille 7 heures.

1. Quelle est la probabilité qu'une pièce soit bonne ?
2. Combien de pièces bonnes peut-on espérer en 7 heures ? La commande est-elle tenue ?
3. Combien de pièces faut-il lancer pour en obtenir 2 800 bonnes en moyenne ? Pendant combien de temps faut-il produire ?
4. Avec ce nombre de pièces, est-on sûr de livrer la commande ?

![Une presse produit 400 pièces par heure avec 1,5 % de rebut ; l'équipe travaille 7 heures ; le client commande 2 800 pièces bonnes à livrer en fin de journée](img/prob-pivot.svg)

**Solution**

1. **Pièce bonne.** C'est le contraire de « rebut » :

   $$P(\text{bonne}) = 1 - 0{,}015 = 0{,}985$$

2. **En 7 heures.** On produit $400 \times 7 = 2\,800$ pièces, dont on peut attendre en moyenne

   $$2\,800 \times 0{,}985 = 2\,758 \text{ pièces bonnes}$$

   Il en manque 42 : produire 2 800 pièces ne suffit pas pour livrer 2 800 pièces bonnes.

3. **Pièces à lancer.** Il faut $N$ pièces telles que $N \times 0{,}985 = 2\,800$ :

   $$N = \frac{2\,800}{0{,}985} \approx 2\,842{,}6 \text{, soit } 2\,843 \text{ pièces}$$

   À 400 pièces par heure, cela demande

   $$t = \frac{2\,843}{400} = 7{,}1075 \text{ h}$$

   soit 7 h 06 min 27 s, qu'on arrondit au-dessus : 7 h 07.

   Le graphe montre les pièces bonnes attendues, $B(t) = 400 \times 0{,}985 \times t = 394\,t$.

4. **Pas sûr.** 2 800 est une moyenne. Certains jours, la presse fait un peu plus de rebuts que prévu, et la commande est incomplète. La simulation plus bas montre que cela arrive souvent.

::: demonstration

**Données.** 400 pièces par heure ; probabilité de rebut 0,015 ; commande de 2 800 pièces bonnes ; 7 heures de travail.

**On cherche.** La probabilité d'une pièce bonne, le nombre moyen de pièces bonnes en 7 h, le nombre de pièces à lancer et la durée.

**Raisonnement.** Démonstration directe : l'événement contraire donne la probabilité d'une pièce bonne, d'où le nombre moyen de pièces bonnes, le nombre à lancer et la durée.

**Étape 1, les pièces bonnes.** On note $r$ la probabilité d'un rebut. « Bonne » est l'événement contraire de « rebut » :

$$P(\text{bonne}) = 1 - r$$

Sur $N$ pièces lancées, le nombre moyen de pièces bonnes est :

$$M = N \times P(\text{bonne})$$

**Étape 2, les pièces à lancer et la durée.** Pour obtenir $M$ pièces bonnes en moyenne, on divise par $P(\text{bonne})$, qui n'est pas nul :

$$N = \frac{M}{P(\text{bonne})}$$

À la cadence $c$, en pièces par heure, la durée est :

$$t = \frac{N}{c}$$

**Étape 3, les pièces bonnes en nombres.** Une pièce est bonne avec la probabilité $1 - 0{,}015 = 0{,}985$. En 7 h, on produit $400 \times 7 = 2\,800$ pièces :

$$2\,800 \times 0{,}985 = 2\,758$$

C'est 42 pièces de moins que la commande.

**Étape 4, les pièces à lancer en nombres.**

$$\frac{2\,800}{0{,}985} \approx 2\,842{,}6$$

On lance donc 2 843 pièces.

**Étape 5, la durée en nombres.**

$$\frac{2\,843}{400} = 7{,}1075 \text{ h}$$

Et $0{,}1075 \times 60 = 6{,}45$ min, soit 7 h 06 min 27 s, qu'on arrondit au-dessus : 7 h 07.

**Conclusion.** Une pièce est bonne avec la probabilité 0,985. En 7 h, on n'obtient en moyenne que 2 758 pièces bonnes. Pour en obtenir 2 800 en moyenne, il faut lancer 2 843 pièces et produire environ 7 h 07.

:::

```python run
import math
import random

PARTS_PER_HOUR = 400
SCRAP = 0.015
ORDER = 2800
DAYS = 200

good = 1 - SCRAP
launched = math.ceil(ORDER / good)
seconds = round(launched / PARTS_PER_HOUR * 3600)
minutes = seconds // 60
print(f"en 7 h : {PARTS_PER_HOUR * 7 * good:.0f} pièces bonnes en moyenne")
print(f"pièces à lancer : {launched}")
print(f"durée : {minutes // 60} h {minutes % 60} min {seconds % 60} s")

# Chaque jour, on tire au hasard le sort de chaque pièce lancée.
random.seed(1)
short_days = 0
for _ in range(DAYS):
    scrapped = sum(random.random() < SCRAP for _ in range(launched))
    short_days += launched - scrapped < ORDER
print(f"commande incomplète : {short_days} jours sur {DAYS}")
```

Dans cette simulation, avec 2 843 pièces par jour, la commande est incomplète 80 jours sur 200, soit 40 % des jours. Le [cours suivant](probabilites-conditionnelles-binomiale.md) donne l'outil exact, la loi binomiale. Elle sert à choisir combien de pièces ajouter par sécurité.

![Pièces bonnes attendues B(t) = 394 t de 0 à 8 h, avec la commande de 2 800 en pointillé rouge ; zoom de 6,8 à 7,3 h : à 7 h, 2 758 pièces bonnes, 42 sous la commande ; la droite coupe 2 800 à t = 7,107 h, environ 7 h 07](img/prob-graphe-ex3.svg)

**Sur le graphe.**

- **Vue de la journée.** La droite semble toucher la commande à 7 h : l'écart de 42 pièces est invisible.
- **Zoom.** Il agrandit la zone de 6,8 à 7,3 h : à 7 h, la droite est à 2 758, sous la ligne rouge.
- **Interprétation.** La droite ne coupe la ligne rouge qu'à 7,107 h, soit 7 h 07.

**Décision : on prévoit au moins 2 843 pièces, soit 7 h 07 de production au lieu de 7 h. On compte les pièces bonnes avant d'arrêter la presse, et on continue s'il en manque.**

## Exercice 7 — Choisir le fournisseur de joints (exercice pivot : achats)

**Difficulté : 5/5**

**Énoncé.** Un atelier monte 10 000 joints par an. Ce sont les pièces souples qui empêchent les fuites. Chaque joint défectueux est découvert après montage. Il faut alors démonter et recommencer : cette **reprise** coûte 25 €. Deux fournisseurs sont en concurrence.

- **Fournisseur A.** 0,40 € le joint, livraison gratuite.
- **Fournisseur B.** 0,44 € le joint, plus 300 € de frais fixes par an.

Pour estimer leurs taux de défauts, c'est-à-dire la part de joints défectueux, le contrôle a examiné 5 lots de 1 000 joints de chaque fournisseur.

![Exercice 7, les relevés : défauts trouvés dans 5 lots de 1 000 joints de chaque fournisseur ; A : 14, 9, 12, 11, 14 (moyenne A : 12) ; B : 4, 6, 5, 7, 3 (moyenne B : 5)](img/ps-fournisseurs.svg)

**Rappel.** Les [statistiques descriptives](statistiques-descriptives.md) : la moyenne d'une série est la somme des valeurs divisée par leur nombre.

**Rappel.** Les [fonctions affines](../fil-1-linearite/proportionnalite-fonctions.md) : $f(n) = a\,n + b$ se représente par une droite ; deux droites se coupent à l'abscisse où les deux fonctions sont égales.

1. Calculer le nombre moyen de défauts par lot de 1 000 joints pour chaque fournisseur. En déduire une estimation de la probabilité qu'un joint soit défectueux.
2. Pour $n$ joints, combien de joints défectueux peut-on attendre en moyenne ? En déduire le coût annuel prévu, achat et reprises : montrer que $C_A(n) = 0{,}70\,n$ et $C_B(n) = 0{,}565\,n + 300$.
3. À partir de combien de joints par an le coût prévu est-il plus bas chez B ?
4. Quel fournisseur choisir pour 10 000 joints par an ?

**Solution**

1. **Taux de défauts.** Pour A, $(14 + 9 + 12 + 11 + 14) / 5 = 12$ défauts par lot, donc $P(\text{défaut}) \approx 12 / 1\,000 = 0{,}012$. Pour B, $(4 + 6 + 5 + 7 + 3) / 5 = 5$, donc $P \approx 0{,}005$.
2. **Coûts.** On attend en moyenne $0{,}012\,n$ joints défectueux chez A, qui coûtent $25 \times 0{,}012\,n = 0{,}30\,n$ € : $C_A(n) = 0{,}40\,n + 0{,}30\,n = 0{,}70\,n$. Chez B, $25 \times 0{,}005\,n = 0{,}125\,n$, donc $C_B(n) = 0{,}44\,n + 0{,}125\,n + 300 = 0{,}565\,n + 300$.
3. **Seuil.** $0{,}70\,n = 0{,}565\,n + 300$ donne $n = 300 / 0{,}135 \approx 2\,222{,}2$. Le nombre de joints est entier : B est moins cher à partir de 2 223 joints par an.
4. **Choix.** Pour 10 000 joints : $C_A = 7\,000$ € et $C_B = 5\,950$ €. On choisit B, qui fait économiser 1 050 € par an.

::: demonstration

**Données.** L'atelier monte 10 000 joints par an, et la reprise d'un joint défectueux coûte 25 €.

- **Fournisseur A.** 0,40 € le joint ; défauts dans 5 lots de 1 000 joints : 14, 9, 12, 11 et 14.
- **Fournisseur B.** 0,44 € le joint et 300 € de frais fixes ; défauts : 4, 6, 5, 7 et 3.

**On cherche.** Les taux de défauts estimés, les fonctions de coût $C_A$ et $C_B$, le seuil où elles sont égales, puis le choix pour 10 000 joints.

**Raisonnement.** Démonstration directe : moyenne des relevés, nombre moyen attendu, puis résolution d'une équation du premier degré.

**Étape 1, le taux et le coût.** On note $\bar{x}$ le nombre moyen de défauts par lot et $L$ la taille d'un lot. Le taux de défauts $p$ est estimé par :

$$p = \frac{\bar{x}}{L}$$

Sur $n$ joints, on attend en moyenne $p\,n$ joints défectueux, chacun repris pour $r$ euros. Avec un prix unitaire $u$ et des frais fixes $F$, le coût total est :

$$C(n) = u\,n + r\,p\,n + F = (u + r\,p)\,n + F$$

**Étape 2, le seuil.** On note $k = u + r\,p$ le coût complet d'un joint, $k_A$ pour A et $k_B$ pour B. Seul B a des frais fixes.

:::: calcul La quantité où les deux coûts sont égaux
- [3] Les deux coûts sont égaux quand :

  $$k_A\,n = k_B\,n + F$$

- [4] On retranche $k_B\,n$ aux deux membres, puis on met $n$ en facteur :

  $$(k_A - k_B)\,n = F$$

- [1] Ici $k_A > k_B$, donc on peut diviser par leur différence :

  $$n = \frac{F}{k_A - k_B}$$

::::

Au-delà de ce **seuil**, $(k_A - k_B)\,n$ dépasse $F$ : B est moins cher.

**Étape 3, les taux en nombres.** On calcule le nombre moyen de défauts par lot, pour A puis pour B :

$$\frac{14 + 9 + 12 + 11 + 14}{5} = \frac{60}{5} = 12 \qquad \frac{4 + 6 + 5 + 7 + 3}{5} = \frac{25}{5} = 5$$

On divise par 1 000 : les taux estimés sont 0,012 pour A et 0,005 pour B.

**Étape 4, les coûts complets en nombres.** Un joint A revient à $0{,}40 + 25 \times 0{,}012 = 0{,}70$ €. Un joint B revient à $0{,}44 + 25 \times 0{,}005 = 0{,}565$ €, plus les 300 € de frais fixes.

**Étape 5, le seuil en nombres.**

$$\frac{300}{0{,}70 - 0{,}565} = \frac{300}{0{,}135} \approx 2\,222{,}2$$

Le premier nombre entier au-dessus du seuil est 2 223.

**Étape 6, les 10 000 joints.** Pour A, puis pour B :

$$10\,000 \times 0{,}70 = 7\,000 \text{ €} \qquad 10\,000 \times 0{,}565 + 300 = 5\,950 \text{ €}$$

**Conclusion.** Les taux estimés sont 0,012 pour A et 0,005 pour B, d'où $C_A(n) = 0{,}70\,n$ et $C_B(n) = 0{,}565\,n + 300$, en euros. B est moins cher à partir de 2 223 joints par an. Pour 10 000 joints, B coûte 5 950 € contre 7 000 € pour A.

:::

```python run
YEARLY_SEALS = 10_000
REWORK_COST = 25        # € per defective seal
LOT_SIZE = 1000
SUPPLIERS = {
    "A": {"price": 0.40, "fixed": 0, "defects": [14, 9, 12, 11, 14]},
    "B": {"price": 0.44, "fixed": 300, "defects": [4, 6, 5, 7, 3]},
}


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


slopes, costs = {}, {}
for name, s in SUPPLIERS.items():
    rate = sum(s["defects"]) / len(s["defects"]) / LOT_SIZE
    slopes[name] = s["price"] + REWORK_COST * rate
    costs[name] = slopes[name] * YEARLY_SEALS + s["fixed"]
    line = f"C(n) = {fr(slopes[name], 3)} n + {s['fixed']}"
    print(f"{name} : taux ≈ {fr(rate, 3)} ; {line}")
threshold = SUPPLIERS["B"]["fixed"] / (slopes["A"] - slopes["B"])
print(f"B moins cher au-delà de {fr(threshold, 1)} joints")
print(f"pour {fr(YEARLY_SEALS, 0)} joints :")
for name, cost in costs.items():
    print(f"  {name} : {fr(cost, 0)} €")
```

![Exercice 7 : coût annuel prévu, en euros, en fonction du nombre n de joints ; A : 0,70 n (droite orange, passe par l'origine) ; B : 0,565 n + 300 (droite bleue) ; les droites se coupent pour n ≈ 2 222 joints ; pour 10 000 joints, A coûte 7 000 € et B 5 950 €](img/ps-fournisseurs-graphe.svg)

**Sur le graphe.**

- **Droite orange.** Le coût de A est proportionnel au nombre de joints : la droite passe par l'origine.
- **Droite bleue.** Le coût de B part de 300 €, ses frais fixes, mais monte moins vite.
- **Point violet.** Les droites se croisent vers 2 222 joints ; à droite de ce point, la droite bleue est sous l'orange.
- **Interprétation.** Le joint le moins cher à l'achat n'est pas le moins cher au total : chez A, les défauts ajoutent 0,30 € par joint en reprises.

Ces coûts reposent sur des taux **estimés** avec 5 000 joints par fournisseur. On les recalcule après les premières livraisons.

**Décision : on choisit le fournisseur B. Pour 10 000 joints par an, le coût prévu est de 5 950 € au lieu de 7 000 €, soit 1 050 € d'économie.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un sac contient 3 jetons rouges et 9 jetons bleus, identiques au toucher. On en tire un au hasard. Quelle est la probabilité de tirer un jeton rouge ? Un jeton qui n'est pas rouge ?
2. Dans une classe de 25 élèves, 12 font du sport en club, 8 font de la musique et 5 font les deux. On en choisit un au hasard. Quelle est la probabilité qu'il fasse au moins une activité ?
3. On lance un dé équilibré deux fois de suite.
   - **Question a.** Quelle est la probabilité d'obtenir deux fois 6 ?
   - **Question b.** Quelle est la probabilité d'obtenir au moins un 6 ?
4. Tom lance une pièce de monnaie 10 fois et obtient 7 fois pile. Il affirme : « La probabilité d'obtenir pile avec cette pièce est 0,7. » A-t-il raison ? Justifiez en une phrase.
5. Cette question vient du cours sur les statistiques descriptives. Cinq lots contiennent 3, 8, 4, 10 et 5 pièces défectueuses. Calculez la moyenne et la médiane.

**Solution**

1. **0,25 et 0,75.** Il y a 12 jetons en tout : 3 divisé par 12 donne 0,25, et le contraire vaut 1 moins 0,25. À revoir : [Probabilité d'un événement et de son contraire](#probabilite-d-un-evenement-et-de-son-contraire).
2. **0,6.** 12 plus 8 moins 5 font 15 élèves, et 15 divisé par 25 donne 0,6. Sans retirer les 5 élèves communs, on trouverait 0,8. À revoir : [Probabilité de « A ou B »](#probabilite-de-a-ou-b).
3. **1 chance sur 36, puis 11 chances sur 36.** À revoir : [Deux tirages de suite](#deux-tirages-de-suite).
   - **Réponse a.** Un sixième fois un sixième donne un trente-sixième, environ 0,028.
   - **Réponse b.** Le contraire est « aucun 6 » : cinq sixièmes fois cinq sixièmes, soit 25 sur 36. Il reste 11 sur 36, environ 0,31.
4. **Non.** 0,7 est une fréquence observée sur 10 lancers seulement : elle peut être loin de la probabilité. À revoir : [Fréquence et probabilité](#frequence-et-probabilite).
5. **Moyenne 6, médiane 5.** La somme vaut 30, divisée par 5. Rangées, les valeurs sont 3, 4, **5**, 8 et 10. À revoir : [Statistiques descriptives](statistiques-descriptives.md).

## L'essentiel

- Quand les issues ont la même chance, une probabilité est la part des cas favorables, entre 0 et 1 :
  - $\boldsymbol{P(A) = \dfrac{\text{favorables}}{\text{possibles}}}$
- Un événement et son contraire :
  - $\boldsymbol{P(\bar{A}) = 1 - P(A)}$
- Au moins un de deux événements :
  - $\boldsymbol{P(A \cup B) + P(A \cap B) = P(A) + P(B)}$
- On additionne sans rien retirer seulement si les deux événements sont incompatibles.
- Deux tirages de suite : on multiplie le long d'un chemin de l'arbre. Sans remise, le bac change.
- Sur un grand nombre d'essais, la fréquence observée se stabilise autour de la probabilité.
- Le nombre moyen attendu sur un grand nombre de séries :
  - $\boldsymbol{M = n \times p}$
- À quoi cela sert : prévoir les pièces à jeter, régler la durée d'une production, comparer deux fournisseurs.
- Image mentale : colorier les cases favorables dans la grille de toutes les issues.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une probabilité simple | favorables ÷ possibles | Les formules, exercice 1 |
| Passer par le contraire | $P(\bar{A}) = 1 - P(A)$ | Exemple travaillé, exercices 1, 5 et 6 |
| Combiner deux défauts incompatibles | additionner | Exercice 2 |
| Combiner deux défauts qui se cumulent | additionner, retirer $P(A \cap B)$ | Exercices 3 et 4 |
| Enchaîner deux tirages | arbre : multiplier le long d'un chemin | Les formules, exercice 5 |
| Obtenir « au moins un » en deux tirages | 1 − probabilité de « aucun » | Exercice 5 |
| Relier fréquence et probabilité | faire beaucoup d'essais ou simuler | Les formules |
| Prévoir un nombre moyen | $M = n \times p$ | Exemple travaillé, exercices 6 et 7 |
| Dimensionner une production | quantité voulue ÷ P(bonne) | Exercice 6 |
| Comparer deux fournisseurs | coût affine : achat + reprises attendues | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf) : preuves de toutes les formules du cours et énoncé de la loi des grands nombres. C'est un cours d'université, plus difficile que celui-ci.

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Probabilités, tout le cours de troisième](https://youtu.be/CBtj0nLx-N4)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer une probabilité avec l'événement contraire, troisième](https://youtu.be/3u_yFS-xiHc)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Utiliser un arbre pondéré, troisième, pour experts](https://youtu.be/CQk-yzdeUzQ)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Probabilités, le cours de seconde pour aller plus loin](https://youtu.be/dvx_O37gfyY)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Utiliser un arbre pondéré, seconde](https://youtu.be/dQPd9njK5ZA)
- [YouTube — probabilités, 3ème](https://www.youtube.com/results?search_query=probabilit%C3%A9s+3%C3%A8me+cours)
- [YouTube — réunion et intersection d'événements, 3ème](https://www.youtube.com/results?search_query=probabilit%C3%A9+r%C3%A9union+intersection+3%C3%A8me)
- [YouTube — loi des grands nombres, fréquence et probabilité](https://www.youtube.com/results?search_query=loi+des+grands+nombres+fr%C3%A9quence+probabilit%C3%A9+seconde)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
