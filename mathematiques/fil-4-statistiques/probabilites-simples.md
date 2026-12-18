---
id: Timmy-MAT-STA-PSIM-001
titre: Probabilités simples : quantifier le hasard d'un lot
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, probabilités, cas favorables, événement contraire, rebut, lot]
ordre: 2
resume: Calculer la probabilité d'un événement à partir d'un décompte (taux de rebut, tirage au hasard dans un lot), passer par l'événement contraire, combiner deux défauts, et relier probabilité et fréquence observée.
---

> **Fil rouge 4 (incertitude & statistiques)** · **Vient de** : [statistiques descriptives](statistiques-descriptives.md) · **Sert à** : [probabilités conditionnelles et loi binomiale](probabilites-conditionnelles-binomiale.md), [estimation et tests](estimation-tests-hypothese.md), [fiabilité](fiabilite.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · probabilités : expérience aléatoire, issue, événement, événement contraire, fréquence et simulation ; la relation P(A ∪ B) + P(A ∩ B) = P(A) + P(B) est au programme de 3e à partir de la rentrée 2028

# Ce que la notion représente

## Une proportion annoncée à l'avance

Un lot de 200 pièces contient 4 pièces défectueuses. On prend une pièce au hasard.

- **Expérience aléatoire.** On connaît tous les résultats possibles, sans savoir lequel sortira.
- **Issues.** Ce sont ces résultats possibles : ici, les 200 pièces.
- **Équiprobabilité.** Toutes les pièces ont la même chance d'être tirées.
- **Événement.** « La pièce est défectueuse » est un événement, réalisé par 4 issues.
- **Probabilité.** C'est la part des pièces défectueuses dans le lot : 4 sur 200, soit 0,02 ou 2 %.

Une probabilité est donc une proportion, mais annoncée **avant** le tirage. Elle est toujours comprise entre 0 (l'événement est impossible) et 1 (il est certain).

::: facile
Un lot a 200 pièces.
4 pièces ont un défaut.
On prend 1 pièce au hasard.
La chance d'avoir une pièce avec un défaut est 4 sur 200.
Cette chance s'appelle une **probabilité**.
Une probabilité est toujours entre 0 et 1.
:::

## L'événement contraire

Tirer une pièce conforme, c'est exactement « ne pas tirer une défectueuse » : c'est l'**événement contraire**, noté $\bar{A}$ quand l'événement est noté $A$. Ces deux événements se partagent tout le lot : leurs probabilités s'additionnent pour faire 1. Quand un événement est compliqué à compter, on compte souvent son contraire.

::: facile
Avoir une pièce bonne est le **contraire** d'avoir une pièce avec un défaut.
Les 2 probabilités font 1 ensemble.
On calcule l'une avec l'autre : 1 moins l'autre.
:::

## Deux défauts qui peuvent se cumuler

Une pièce peut avoir un défaut de diamètre ($A$), un défaut de rugosité ($B$), ou les deux.

- **Réunion.** « Au moins un des deux défauts » est l'événement $A \cup B$, qui se lit « $A$ ou $B$ ».
- **Intersection.** « Les deux défauts » est l'événement $A \cap B$, qui se lit « $A$ et $B$ ».
- **Attention.** Pour « au moins un défaut », on ne peut pas simplement additionner : les pièces qui ont les deux défauts seraient comptées deux fois. On les retire une fois.

::: facile
Une pièce peut avoir 2 défauts.
« Au moins 1 défaut » s'écrit $A \cup B$.
« Les 2 défauts » s'écrit $A \cap B$.
Attention : on compte 1 seule fois les pièces avec les 2 défauts.
:::

## Fréquence observée et probabilité

Statistiques et probabilités regardent la même chose dans deux sens :

- **En arrière : la fréquence.** Sur 500 pièces contrôlées, 12 étaient défectueuses, soit une fréquence de 0,024 ([statistiques](statistiques-descriptives.md)).
- **En avant : la probabilité.** La prochaine pièce a une probabilité 0,024 d'être défectueuse.
- **Le lien.** Quand on répète l'expérience un grand nombre de fois, la fréquence observée **se stabilise** autour de la probabilité. On peut **simuler** l'expérience (tableur, programme) pour le voir.
- **Plus tard.** En terminale, ce résultat s'appellera la **loi des grands nombres**.

```mermaid
flowchart TB
    L["Lot : toutes<br/>les issues possibles"] --> F["Compter les issues<br/>favorables"]
    F --> P["P(A) = favorables<br/>÷ possibles"]
    P --> C["Contraire :<br/>1 − P(A)"]
    P --> U["A ∪ B :<br/>retirer A ∩ B"]
    P --> G["Beaucoup de tirages :<br/>fréquence ≈ P(A)"]
```

> **À retenir** : une probabilité est une proportion de cas favorables, toujours entre 0 et 1. Un événement et son contraire totalisent 1.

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

$$P(\bar{A}) = 1 - P(A)$$

**Ce que cela représente.**

- **Données.** Le dessin montre le lot de 200 pièces, une case par pièce ; 4 cases rouges sont défectueuses.
- **Méthode.** Les cases rouges sont les issues favorables, les blanches l'événement contraire : $4 + 196 = 200$.
- **Résultat.** On compte les cases :

  $$P(\text{défectueuse}) = \frac{4}{200} = 0{,}02$$

  $$P(\text{conforme}) = \frac{196}{200} = 0{,}98 = 1 - 0{,}02$$

- **Interprétation.** Un événement et son contraire se partagent toutes les issues : leurs probabilités font 1.

![Une grille de 20 × 10 cases représentant 200 pièces, dont 4 rouges (défectueuses) et 196 blanches (conformes) ; P(défectueuse) = 4/200 = 0,02 et P(conforme) = 196/200 = 0,98](img/prob-grille.svg)

## Probabilité de « A ou B »

Le programme de 3e de la rentrée 2028 l'écrit sous la forme :

$$P(A \cup B) + P(A \cap B) = P(A) + P(B)$$

ce qui donne, pour la probabilité de « $A$ ou $B$ » :

$$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$

Si $A$ et $B$ ne peuvent pas être réalisés en même temps (événements **incompatibles**), $A \cap B$ ne contient aucune issue, $P(A \cap B) = 0$, et on additionne simplement.

**Ce que cela représente.**

- **Données.** Lot de 100 pièces : 5 ont un défaut de diamètre, 3 un défaut de rugosité, une seule a les deux.
- **Méthode.** On note $A$ : « défaut de diamètre », $B$ : « défaut de rugosité ». Sur la grille, $1$ case violette ($A \cap B$), $5 - 1 = 4$ orange ($A$ seul), $3 - 1 = 2$ bleues ($B$ seul).
- **Résultat.** La case violette est comptée dans $A$ et dans $B$, on la retire une fois : $5 + 3 - 1 = 7$ pièces à défaut.
- **Interprétation.** C'est exactement ce que fait la formule : $P(A) + P(B) - P(A \cap B)$.

$$P(\text{au moins un défaut}) = \frac{5}{100} + \frac{3}{100} - \frac{1}{100} = \frac{7}{100}$$

Il y a bien 7 cases colorées.

![Une grille de 10 × 10 cases : 4 orange (défaut de diamètre seul), 2 bleues (rugosité seule), 1 violette (les deux) ; P(au moins un défaut) = 5/100 + 3/100 − 1/100 = 7/100](img/prob-reunion.svg)

## Fréquence et probabilité

Si l'on répète $n$ fois la même expérience et que $A$ se produit $k$ fois, la **fréquence** de $A$ est le quotient de $k$ par $n$. Quand $n$ devient grand, elle se stabilise autour de $P(A)$.

**Ce que cela représente.**

- **Données.** Une **simulation** : chaque pièce est défectueuse avec la probabilité 0,024.
- **Méthode.** Après $n$ pièces dont $k$ défectueuses, on trace la fréquence $f_n = k/n$, pour $n = 1, 2, \ldots, 5\,000$.
- **Résultat.** $f_{10} = 1/10 = 0{,}1$, quatre fois trop ; puis $f_{50} = 0{,}020$, $f_{500} = 0{,}024$ et $f_{5\,000} = 0{,}0224$.
- **Interprétation.** Les écarts à 0,024 se resserrent. Sur un petit lot, la fréquence observée peut être très loin de la probabilité.

![Fréquence des pièces défectueuses en fonction du nombre de pièces (échelle logarithmique de 1 à 5 000) : la courbe monte à 0,14 au début, passe par 0,1 à 10 pièces, 0,02 à 50, 0,024 à 500 et 0,0224 à 5 000, de plus en plus près de la droite 0,024](img/prob-frequence.svg)

```python run
import random
random.seed(3)
defect = 0
for n in range(1, 5001):
    defect += random.random() < 0.024
    if n in (10, 50, 500, 5000):
        print(f"après {n:5d} pièces : {defect:3d} défectueuses, fréquence {defect / n:.4f}")
```

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $P(A)$ | probabilité de l'événement $A$ | probabilité qu'une pièce soit hors tolérance |
| issues possibles | tous les résultats, de même chance | les 200 pièces du lot |
| $\bar{A}$ | événement contraire, « non $A$ » | la pièce est conforme |
| $A \cap B$ | intersection, « $A$ et $B$ » : les deux à la fois | défaut de diamètre et de rugosité |
| $A \cup B$ | réunion, « $A$ ou $B$ » : au moins l'un des deux | pièce à reprendre |
| fréquence $k \div n$ | proportion observée sur $n$ essais | taux de rebut mesuré |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Statistiques :<br/>fréquences observées"] --> N["Probabilités<br/>simples"]
    N --> C["Probabilités<br/>conditionnelles"]
    N --> B["Loi binomiale :<br/>n tirages"]
    B --> E["Estimation, tests<br/>(BUT)"]
    C --> F["Fiabilité : R(t)<br/>(BUT)"]
```

Les [statistiques descriptives](statistiques-descriptives.md) donnent des fréquences ; ce chapitre les transforme en probabilités pour prévoir.

- **En première.** La [suite](probabilites-conditionnelles-binomiale.md) répond à deux questions. Que devient une probabilité quand on sait déjà quelque chose (le lot vient de la machine 2) ? Combien de pièces défectueuses dans un échantillon de 20 ?
- **Au BUT.** [L'estimation](estimation-tests-hypothese.md) déduit la probabilité de la fréquence observée ; la [fiabilité](fiabilite.md) calcule la probabilité qu'une machine fonctionne encore après $t$ heures.

# Exemple travaillé

**Sur 500 pièces contrôlées, 12 sont hors tolérance. On prend une pièce au hasard dans ce lot.**

**Étape 1, la probabilité qu'elle soit hors tolérance.** Les 500 pièces ont la même chance d'être tirées ; 12 sont favorables :

$$P(\text{défectueuse}) = \frac{12}{500} = 0{,}024 = 2{,}4\ \%$$

**Étape 2, la probabilité qu'elle soit conforme.** C'est l'événement contraire :

$$P(\text{conforme}) = 1 - 0{,}024 = 0{,}976 = 97{,}6\ \%$$

**Étape 3, le nombre moyen attendu sur 20 pièces.** Si la production garde ce taux, un échantillon de 20 pièces contient en moyenne

$$20 \times 0{,}024 = 0{,}48 \text{ pièce défectueuse}$$

**Étape 4, interpréter.** 0,48 n'est pas un nombre de pièces qu'on peut trouver dans un lot précis : un lot de 20 contiendra 0, 1, 2… défectueuses. C'est une **moyenne** sur beaucoup de lots de 20. Le chapitre suivant ([loi binomiale](probabilites-conditionnelles-binomiale.md)) donnera la probabilité de chaque cas.

![Une grille de 25 × 20 cases représentant 500 pièces, dont 12 rouges ; une barre empilée 97,6 % conformes et 2,4 % défectueuses ; sur 20 pièces, 0,48 défectueuse en moyenne](img/prob-graphe-ex.svg)

**Sur le graphe.**

- **Cases rouges.** Les 12 défectueuses sont dispersées dans les 500 : on ne sait pas où tombera la prochaine.
- **Barre de droite.** Elle partage le lot : 97,6 % de conformes et 2,4 % de défectueuses.
- **Interprétation.** Les deux parts font 100 % : c'est la règle de l'événement contraire.

# Pièges classiques

> **Piège classique** : inverser la fraction. Une probabilité supérieure à 1 (ou à 100 %) est toujours fausse : on a divisé les issues possibles par les favorables. La formule est $\frac{\text{favorables}}{\text{possibles}}$.

> **Piège n°2** : additionner les probabilités de deux défauts qui peuvent se cumuler. « P(diamètre) = 0,05 et P(rugosité) = 0,03, donc P(défaut) = 0,08 » est faux si une pièce peut avoir les deux défauts : il faut retirer $P(A \cap B)$, la probabilité d'avoir les deux.

> **Piège n°3** : prendre un nombre attendu pour une certitude. Avec $P = 0{,}024$, un lot de 20 pièces ne contient jamais « 0,48 pièce défectueuse » : il en contient 0, 1 ou plus. Le nombre attendu est une moyenne sur beaucoup de lots.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Un roulement pris au hasard

**Difficulté : 1/5**

**Énoncé.** Un bac du magasin contient 40 roulements : 24 roulements de type 6204, 10 de type 6205 et 6 de type 6206. Un technicien en prend un au hasard, sans regarder.

1. Quelle est la probabilité qu'il prenne un 6204 ?
2. Quelle est la probabilité qu'il ne prenne pas un 6204 ?
3. Vérifier ce résultat en comptant les 6205 et les 6206.

**Solution**

1. **Un 6204.** Il y a 24 issues favorables sur 40 : $P(6204) = 24 / 40 = 0{,}6$.
2. **Pas un 6204.** C'est l'événement contraire : $1 - 0{,}6 = 0{,}4$.
3. **Vérification.** Les roulements qui ne sont pas des 6204 sont $10 + 6 = 16$, et $16 / 40 = 0{,}4$.

::: demonstration

**Données.** 40 roulements, tous ayant la même chance d'être pris : 24 de type 6204, 10 de type 6205, 6 de type 6206.

**On cherche.** $P(6204)$ et la probabilité de l'événement contraire.

**Raisonnement.** Démonstration directe : on compte les issues favorables, puis on applique la règle de l'événement contraire.

**Étape 1, un 6204.** Les issues sont équiprobables :

$$P(6204) = \frac{24}{40} = 0{,}6$$

**Étape 2, l'événement contraire.** « Ne pas prendre un 6204 » est le contraire de « prendre un 6204 » :

$$P(\overline{6204}) = 1 - 0{,}6 = 0{,}4$$

**Étape 3, la vérification.** Les issues favorables au contraire sont les 6205 et les 6206 :

$$\frac{10 + 6}{40} = \frac{16}{40} = 0{,}4$$

**Conclusion.** $P(6204) = 0{,}6$ et la probabilité de ne pas prendre un 6204 vaut 0,4 ; les deux calculs concordent.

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
print(f"en comptant les 6205 et les 6206 : {fr(p_other)} ; égal : {'oui' if p_other == 1 - p_6204 else 'non'}")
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

   $$P(\text{bonne}) = 1 - 0{,}092 = 0{,}908 = 90{,}8\ \%$$

   Vérification par le décompte : $8 + 15 = 23$ vis défectueuses, $250 - 23 = 227$ bonnes, et

   $$\frac{227}{250} = 0{,}908$$

::: demonstration

**Données.** 250 vis équiprobables ; 8 à tête abîmée (événement $T$), 15 trop longues (événement $L$) ; aucune n'a les deux défauts.

**On cherche.** $P(T)$, $P(L)$, $P(T \cup L)$ et la probabilité d'une vis bonne.

**Raisonnement.** Démonstration directe : la formule « favorables sur possibles », puis l'incompatibilité et l'événement contraire.

**Étape 1.** Par la formule « favorables sur possibles » :

$$P(T) = \frac{8}{250} = 0{,}032$$

De même pour $L$ :

$$P(L) = \frac{15}{250} = 0{,}06$$

**Étape 2.** $T$ et $L$ sont incompatibles, donc $P(T \cap L) = 0$ et :

$$P(T \cup L) = 0{,}032 + 0{,}06 = 0{,}092$$

**Étape 3.** « La vis est bonne » est l'événement contraire de $T \cup L$ :

$$1 - 0{,}092 = 0{,}908$$

**Conclusion.** $P(T) = 0{,}032$, $P(L) = 0{,}06$, la probabilité d'une vis défectueuse est 0,092 et celle d'une vis bonne 0,908.

:::

```python run
from fractions import Fraction
T, L, total = 8, 15, 250
pT, pL = Fraction(T, total), Fraction(L, total)
print(f"P(T) = {float(pT)} ; P(L) = {float(pL)}".replace(".", ","))
print(f"P(T ∪ L) = {float(pT + pL)} ; P(bonne) = {float(1 - pT - pL)} ; décompte : {total - T - L} / {total}".replace(".", ","))
```

![Une grille de 25 × 10 cases représentant 250 vis : 8 orange (tête abîmée) et 15 bleues (trop longues), aucune case des deux couleurs ; défectueuse 23/250 = 0,092, bonne 227/250 = 0,908](img/prob-graphe-ex1.svg)

**Sur le graphe.**

- **Cases colorées.** Aucune case n'a deux couleurs : les deux défauts n'arrivent jamais ensemble.
- **Cases blanches.** Les 227 cases blanches sont les vis bonnes.
- **Interprétation.** Les événements sont incompatibles : on peut additionner 8 et 15.

## Exercice 3 — Deux défauts qui se cumulent

**Difficulté : 3/5**

Sur 120 pièces, 9 ont un défaut de diamètre, 6 un défaut de rugosité, et 3 ont les deux.

1. Combien de pièces ont un défaut de diamètre **seul** ? de rugosité seul ?
2. Calculer la probabilité qu'une pièce prise au hasard ait au moins un défaut.

**Solution**

1. **Défauts seuls.** Les 3 pièces aux deux défauts font partie des 9 et des 6 : diamètre seul $9 - 3 = 6$, rugosité seule $6 - 3 = 3$.

2. **Au moins un défaut.**

   $$P(D \cup R) = \frac{9}{120} + \frac{6}{120} - \frac{3}{120} = \frac{12}{120} = 0{,}1$$

   Vérification : $6 + 3 + 3 = 12$ pièces ont au moins un défaut. Additionner $9 + 6 = 15$ aurait compté les 3 pièces aux deux défauts deux fois.

::: demonstration

**Données.** 120 pièces équiprobables ; 9 ont un défaut de diamètre ($D$), 6 un défaut de rugosité ($R$), 3 ont les deux.

**On cherche.** Les défauts seuls et $P(D \cup R)$.

**Raisonnement.** Démonstration directe : la relation entre réunion et intersection, puis un contrôle par décompte.

**Étape 1.** Les 3 pièces de $D \cap R$ sont comptées dans les 9 et dans les 6 : diamètre seul $9 - 3 = 6$ pièces, rugosité seule $6 - 3 = 3$ pièces.

**Étape 2.** D'après la relation $P(D \cup R) + P(D \cap R) = P(D) + P(R)$ :

$$P(D \cup R) = \frac{9}{120} + \frac{6}{120} - \frac{3}{120}$$

Les fractions ont le même dénominateur : on calcule $9 + 6 - 3 = 12$.

$$P(D \cup R) = \frac{12}{120} = 0{,}1$$

**Étape 3.** Contrôle par le décompte : $6 + 3 + 3 = 12$ pièces ont au moins un défaut.

**Conclusion.** 6 pièces ont un défaut de diamètre seul, 3 un défaut de rugosité seul, et $P(D \cup R) = 0{,}1$.

:::

```python run
D, R, DR, total = 9, 6, 3, 120
print(f"diamètre seul : {D - DR} ; rugosité seule : {R - DR}")
print(f"P(D ∪ R) = {(D + R - DR) / total} ; décompte : {(D - DR) + (R - DR) + DR} pièces".replace(".", ","))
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
3. Calculer la probabilité de « la pièce vient de M2 ou elle est défectueuse », avec la formule du cours, puis en comptant les pièces.

**Solution**

1. **Défectueuse.** Il y a $6 + 8 = 14$ pièces défectueuses : $P(D) = 14 / 200 = 0{,}07$.
2. **M1 et défectueuse.** 6 pièces sur 200 : $6 / 200 = 0{,}03$.
3. **M2 ou défectueuse.** $P(M_2) = 80 / 200 = 0{,}4$ et $P(M_2 \cap D) = 8 / 200 = 0{,}04$. La formule donne $0{,}4 + 0{,}07 - 0{,}04 = 0{,}43$. En comptant : les 80 pièces de M2 et les 6 défectueuses de M1 font 86 pièces, et $86 / 200 = 0{,}43$.

::: demonstration

**Données.** 200 pièces : M1 en a produit 120, dont 6 défectueuses ; M2 en a produit 80, dont 8 défectueuses.

**On cherche.** $P(D)$, $P(M_1 \cap D)$ et $P(M_2 \cup D)$.

**Raisonnement.** Démonstration directe : on compte les issues favorables, puis on applique la relation $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.

**Étape 1, une pièce défectueuse.** Les défectueuses des deux machines s'ajoutent :

$$P(D) = \frac{6 + 8}{200} = \frac{14}{200} = 0{,}07$$

**Étape 2, M1 et défectueuse.** Seules les 6 défectueuses de M1 conviennent :

$$P(M_1 \cap D) = \frac{6}{200} = 0{,}03$$

**Étape 3, la formule.** Les événements $M_2$ et $D$ ont 8 pièces en commun :

$$P(M_2 \cup D) = P(M_2) + P(D) - P(M_2 \cap D) = 0{,}4 + 0{,}07 - 0{,}04 = 0{,}43$$

**Étape 4, le comptage.** Une pièce de $M_2 \cup D$ vient de M2 (80 pièces) ou est une défectueuse de M1 (6 pièces) :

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
- **Bloc vert.** Les 80 pièces de M2, défectueuses comprises.
- **Interprétation.** Pour « M2 ou défectueuse », on prend tout le bloc vert et les 6 cases rouges de M1 : les 8 rouges de M2 ne sont comptées qu'une fois.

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
4. **Sans remise.** Après une bonne, il reste 7 bonnes sur 9 pièces : $0{,}8 \times 7 / 9 = 56 / 90 \approx 0{,}622$. La probabilité diminue.

::: demonstration

**Données.** 10 pièces, dont 8 bonnes et 2 défectueuses ; deux tirages successifs, d'abord avec remise, puis sans remise.

**On cherche.** La probabilité de deux bonnes pièces, celle d'au moins une défectueuse, puis la probabilité de deux bonnes sans remise.

**Raisonnement.** Démonstration directe : on lit les chemins de l'arbre, en multipliant les probabilités des branches, puis on passe par l'événement contraire.

**Étape 1, les branches.** Avec remise, le bac est le même aux deux tirages :

$$P(B) = \frac{8}{10} = 0{,}8 \qquad P(D) = \frac{2}{10} = 0{,}2$$

**Étape 2, deux bonnes.** La probabilité d'un chemin est le produit des probabilités de ses branches :

$$P(B\text{-}B) = 0{,}8 \times 0{,}8 = 0{,}64$$

**Étape 3, au moins une défectueuse.** C'est l'événement contraire de $B$-$B$ :

$$1 - 0{,}64 = 0{,}36$$

Contrôle avec les trois autres chemins : $0{,}16 + 0{,}16 + 0{,}04 = 0{,}36$.

**Étape 4, sans remise.** Après une bonne pièce, il reste 9 pièces, dont 7 bonnes :

$$P(B\text{-}B) = \frac{8}{10} \times \frac{7}{9} = \frac{56}{90} \approx 0{,}622$$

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
print(f"avec remise : B-B {fr(both_good)} ; au moins une D {fr(1 - both_good)}")
other_paths = 2 * p_good * (1 - p_good) + (1 - p_good) ** 2
print(f"contrôle par les trois autres chemins : {fr(other_paths)}")
without = p_good * Fraction(GOOD - 1, total - 1)
print(f"sans remise : B-B ≈ {fr(without, 3)} ; plus petit : {'oui' if without < both_good else 'non'}")
```

![Exercice 5 : arbre des deux tirages avec remise dans un bac de 10 pièces dont 2 défectueuses ; chaque branche : bonne B avec 0,8, défectueuse D avec 0,2 ; issues B-B : 0,64, B-D : 0,16, D-B : 0,16, D-D : 0,04 ; au moins une D : 1 − 0,64 = 0,36](img/ps-arbre.svg)

**Sur le graphe.**

- **Branches.** Chaque nœud se partage en $B$ (0,8) et $D$ (0,2) : la pièce remise, le bac ne change pas.
- **Bout des chemins.** On multiplie le long de chaque chemin : les quatre résultats font $0{,}64 + 0{,}16 + 0{,}16 + 0{,}04 = 1$.
- **Interprétation.** Trois chemins sur quatre contiennent un $D$ : il est plus court de calculer $1 - 0{,}64$.

## Exercice 6 — Combien de temps produire pour livrer la commande ?

**Difficulté : 4/5**

**Énoncé.** Une presse produit 400 pièces par heure, avec un taux de rebut de 1,5 %. Le client commande 2 800 pièces bonnes, à livrer en fin de journée. L'équipe travaille 7 heures.

1. Quelle est la probabilité qu'une pièce soit bonne ?
2. Combien de pièces bonnes peut-on espérer en 7 heures ? La commande est-elle tenue ?
3. Combien de pièces faut-il lancer, et pendant combien de temps faut-il produire ?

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

   $$t = \frac{2\,843}{400} \approx 7{,}107 \text{ h}$$

   soit 7 h 06 min 27 s, qu'on arrondit au-dessus : 7 h 07.

   Le graphe montre les pièces bonnes attendues, $B(t) = 400 \times 0{,}985 \times t = 394\,t$.

```python run
import math
cadence, rebut, commande = 400, 0.015, 2800
p_bonne = 1 - rebut
print(f"en 7 h : {cadence * 7 * p_bonne:.0f} pièces bonnes attendues")
N = math.ceil(commande / p_bonne)
t = N / cadence
minutes = (t - int(t)) * 60
print(f"pièces à lancer : {N}")
print(f"durée : {t:.4f} h = {int(t)} h {int(minutes)} min {round((minutes % 1) * 60)} s".replace(".", ","))
```

::: demonstration

**Données.** 400 pièces par heure ; probabilité de rebut 0,015 ; commande de 2 800 pièces bonnes ; 7 heures de travail.

**On cherche.** La probabilité d'une pièce bonne, le nombre moyen de pièces bonnes en 7 h, le nombre de pièces à lancer et la durée.

**Raisonnement.** Démonstration directe : l'événement contraire donne la probabilité d'une pièce bonne, d'où l'effectif moyen, le nombre à lancer et la durée.

**Étape 1.** « Bonne » est l'événement contraire de « rebut » : $P(\text{bonne}) = 1 - 0{,}015 = 0{,}985$.

**Étape 2.** En 7 h, on produit $400 \times 7 = 2\,800$ pièces, soit en moyenne $2\,800 \times 0{,}985 = 2\,758$ pièces bonnes, 42 de moins que la commande.

**Étape 3.** On cherche $N$ tel que $N \times 0{,}985 = 2\,800$ :

$$N = \frac{2\,800}{0{,}985} \approx 2\,842{,}6$$

donc on lance 2 843 pièces.

**Étape 4.** Durée de production :

$$t = \frac{2\,843}{400} = 7{,}1075 \text{ h}$$

et $0{,}1075 \times 60 = 6{,}45$ min, soit 7 h 06 min 27 s, qu'on arrondit au-dessus : 7 h 07.

**Conclusion.** $P(\text{bonne}) = 0{,}985$ ; 7 h ne donnent en moyenne que 2 758 pièces bonnes ; il faut lancer 2 843 pièces et produire environ 7 h 07.

:::

```python run
cadence, rebut, commande = 400, 0.015, 2800
p = 1 - rebut
print(f"P(bonne) = {p} ; en 7 h : {round(cadence * 7 * p)} pièces bonnes".replace(".", ","))
print(f"N = {round(commande / p, 1)} ; durée : {round(2843 / cadence, 3)} h".replace(".", ","))
```

![Pièces bonnes attendues B(t) = 394 t de 0 à 8 h, avec la commande de 2 800 en pointillé rouge ; zoom de 6,8 à 7,3 h : à 7 h, 2 758 pièces bonnes, 42 sous la commande ; la droite coupe 2 800 à t = 7,107 h, environ 7 h 07](img/prob-graphe-ex3.svg)

**Sur le graphe.**

- **Vue de la journée.** La droite semble toucher la commande à 7 h : l'écart de 42 pièces est invisible.
- **Zoom.** Il agrandit la zone de 6,8 à 7,3 h : à 7 h, la droite est à 2 758, sous la ligne rouge.
- **Interprétation.** La droite ne coupe la ligne rouge qu'à 7,107 h, soit 7 h 07.

**Décision : on lance 2 843 pièces et on prolonge la production de 7 minutes (7 h 07 au lieu de 7 h) ; sinon, il manquera en moyenne 42 pièces bonnes à la livraison.**

## Exercice 7 — Choisir le fournisseur de joints (exercice pivot : achats)

**Difficulté : 5/5**

**Énoncé.** Un atelier monte 10 000 joints par an. Un joint défectueux, découvert après montage, coûte 25 € de reprise. Deux fournisseurs sont en concurrence.

- **Fournisseur A.** 0,40 € le joint, livraison gratuite.
- **Fournisseur B.** 0,44 € le joint, plus 300 € de frais fixes par an.

Pour estimer leurs taux de défauts, le contrôle a examiné 5 lots de 1 000 joints de chaque fournisseur.

![Exercice 7, les relevés : défauts trouvés dans 5 lots de 1 000 joints de chaque fournisseur ; A : 14, 9, 12, 11, 14 (moyenne A : 12) ; B : 4, 6, 5, 7, 3 (moyenne B : 5)](img/ps-fournisseurs.svg)

**Rappel.** Les [statistiques descriptives](statistiques-descriptives.md) : la moyenne d'une série est la somme des valeurs divisée par leur nombre.

**Rappel.** Les [fonctions affines](../fil-1-linearite/proportionnalite-fonctions.md) : $f(n) = a\,n + b$ se représente par une droite ; deux droites se coupent à l'abscisse où les deux fonctions sont égales.

1. Calculer le nombre moyen de défauts par lot de 1 000 joints pour chaque fournisseur. En déduire une estimation de la probabilité qu'un joint soit défectueux.
2. Pour $n$ joints, combien de joints défectueux peut-on attendre en moyenne ? En déduire le coût annuel prévu, achat et reprises : montrer que $C_A(n) = 0{,}70\,n$ et $C_B(n) = 0{,}565\,n + 300$.
3. À partir de combien de joints par an le fournisseur B devient-il moins cher ?
4. Quel fournisseur choisir pour 10 000 joints par an ?

**Solution**

1. **Taux de défauts.** Pour A, $(14 + 9 + 12 + 11 + 14) / 5 = 12$ défauts par lot, donc $P(\text{défaut}) \approx 12 / 1\,000 = 0{,}012$. Pour B, $(4 + 6 + 5 + 7 + 3) / 5 = 5$, donc $P \approx 0{,}005$.
2. **Coûts.** On attend en moyenne $0{,}012\,n$ joints défectueux chez A, qui coûtent $25 \times 0{,}012\,n = 0{,}30\,n$ € : $C_A(n) = 0{,}40\,n + 0{,}30\,n = 0{,}70\,n$. Chez B, $25 \times 0{,}005\,n = 0{,}125\,n$, donc $C_B(n) = 0{,}44\,n + 0{,}125\,n + 300 = 0{,}565\,n + 300$.
3. **Seuil.** $0{,}70\,n = 0{,}565\,n + 300$ donne $n = 300 / 0{,}135 \approx 2\,222$. Au-delà de 2 222 joints par an, B est moins cher.
4. **Choix.** Pour 10 000 joints : $C_A = 7\,000$ € et $C_B = 5\,950$ €. On choisit B, qui fait économiser 1 050 € par an.

::: demonstration

**Données.** 10 000 joints par an ; reprise d'un joint défectueux : 25 € ; A : 0,40 € le joint ; B : 0,44 € le joint et 300 € de frais fixes ; défauts sur 5 lots de 1 000 joints : A : 14, 9, 12, 11, 14 ; B : 4, 6, 5, 7, 3.

**On cherche.** Les taux de défauts estimés, les fonctions de coût $C_A$ et $C_B$, le seuil où elles sont égales, puis le choix pour 10 000 joints.

**Raisonnement.** Démonstration directe : moyenne des relevés, nombre moyen attendu, puis résolution d'une équation du premier degré.

**Étape 1, les taux.** On calcule la moyenne des défauts par lot, puis on divise par 1 000 :

$$\bar{x}_A = \frac{14 + 9 + 12 + 11 + 14}{5} = \frac{60}{5} = 12 \qquad \bar{x}_B = \frac{4 + 6 + 5 + 7 + 3}{5} = \frac{25}{5} = 5$$

On estime donc $p_A = 0{,}012$ et $p_B = 0{,}005$.

**Étape 2, le coût de A.** Sur $n$ joints, on attend en moyenne $p_A\,n$ joints défectueux, chacun repris pour 25 € :

$$C_A(n) = 0{,}40\,n + 25 \times 0{,}012\,n = 0{,}40\,n + 0{,}30\,n = 0{,}70\,n$$

**Étape 3, le coût de B.** On ajoute les frais fixes de 300 € :

$$C_B(n) = 0{,}44\,n + 25 \times 0{,}005\,n + 300 = 0{,}565\,n + 300$$

**Étape 4, le seuil.** Les deux coûts sont égaux quand :

$$0{,}70\,n = 0{,}565\,n + 300$$

On retranche $0{,}565\,n$ aux deux membres :

$$0{,}135\,n = 300$$

On divise par 0,135 :

$$n = \frac{300}{0{,}135} \approx 2\,222{,}2$$

Pour $n$ plus grand, $C_A(n) - C_B(n) = 0{,}135\,n - 300 > 0$ : B est moins cher.

**Étape 5, les 10 000 joints.** On calcule les images de 10 000 :

$$C_A(10\,000) = 7\,000 \text{ €} \qquad C_B(10\,000) = 5\,650 + 300 = 5\,950 \text{ €}$$

**Conclusion.** $p_A \approx 0{,}012$ et $p_B \approx 0{,}005$ ; B devient moins cher au-delà de 2 222 joints par an. Pour 10 000 joints, B coûte 5 950 € contre 7 000 € pour A.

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
    print(f"{name} : taux ≈ {fr(rate, 3)} ; C(n) = {fr(slopes[name], 3)} n + {s['fixed']}")
threshold = SUPPLIERS["B"]["fixed"] / (slopes["A"] - slopes["B"])
print(f"B moins cher au-delà de {fr(threshold, 1)} joints")
print(f"pour {fr(YEARLY_SEALS, 0)} joints : A {fr(costs['A'], 0)} €, B {fr(costs['B'], 0)} €")
```

![Exercice 7 : coût annuel prévu, en euros, en fonction du nombre n de joints ; A : 0,70 n (droite orange, passe par l'origine) ; B : 0,565 n + 300 (droite bleue) ; les droites se coupent pour n ≈ 2 222 joints ; pour 10 000 joints, A coûte 7 000 € et B 5 950 €](img/ps-fournisseurs-graphe.svg)

**Sur le graphe.**

- **Droite orange.** Le coût de A est proportionnel au nombre de joints : la droite passe par l'origine.
- **Droite bleue.** Le coût de B part de 300 €, ses frais fixes, mais monte moins vite.
- **Point violet.** Les droites se croisent vers 2 222 joints ; à droite de ce point, la droite bleue est sous l'orange.
- **Interprétation.** Le joint le moins cher à l'achat n'est pas le moins cher au total : ses défauts coûtent 0,30 € par joint en reprises.

**Décision : on choisit le fournisseur B ; pour 10 000 joints par an, il coûte 5 950 € au lieu de 7 000 €, soit 1 050 € d'économie.**

# Ce qu'il faut retenir

- Probabilité d'un événement, toujours entre 0 et 1 :
  - $\boldsymbol{P(A) = \frac{\text{favorables}}{\text{possibles}}}$
  - $\boldsymbol{P(\bar{A}) = 1 - P(A)}$
- Au moins un de deux événements :
  - $\boldsymbol{P(A \cup B) + P(A \cap B) = P(A) + P(B)}$
  - simple addition seulement si $\boldsymbol{A}$ et $\boldsymbol{B}$ sont incompatibles
- Sur un grand nombre d'essais, la fréquence observée se stabilise autour de la probabilité.
- Image mentale : colorier les cases favorables dans la grille de toutes les issues.
- En GMP : taux de rebut, pièces à reprendre, dimensionnement d'une production.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une probabilité simple | favorables ÷ possibles | Les formules, exercice 1 |
| Passer par le contraire | $P(\bar{A}) = 1 - P(A)$ | Exemple travaillé, exercices 1 et 5 |
| Combiner deux défauts incompatibles | additionner | Exercice 2 |
| Combiner deux défauts qui se cumulent | additionner, retirer $P(A \cap B)$ | Exercices 3 et 4 |
| Enchaîner deux tirages | arbre : multiplier le long d'un chemin | Exercice 5 |
| Prévoir un nombre moyen | nombre de tirages × probabilité | Exemple travaillé, exercice 7 |
| Dimensionner une production | quantité voulue ÷ P(bonne) | Exercice 6 |
| Comparer deux fournisseurs | coût affine : achat + reprises attendues | Exercice 7 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Probabilités : tout le cours en vidéo](https://youtu.be/dvx_O37gfyY)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Utiliser un arbre pondéré](https://youtu.be/dQPd9njK5ZA)
- [YouTube — probabilités, 3ème](https://www.youtube.com/results?search_query=probabilit%C3%A9s+3%C3%A8me+cours)
- [YouTube — réunion et intersection d'événements, 3ème](https://www.youtube.com/results?search_query=probabilit%C3%A9+r%C3%A9union+intersection+3%C3%A8me)
- [YouTube — loi des grands nombres, fréquence et probabilité](https://www.youtube.com/results?search_query=loi+des+grands+nombres+fr%C3%A9quence+probabilit%C3%A9+seconde)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
