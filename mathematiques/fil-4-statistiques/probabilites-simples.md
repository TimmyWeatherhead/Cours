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

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 10 du 5 mars 2026) · probabilités : expérience aléatoire, issue, événement, événement contraire, relation P(A ∪ B) + P(A ∩ B) = P(A) + P(B), fréquence et simulation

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

Le programme l'écrit sous la forme :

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

## Exercice 1 — Deux défauts qui ne se cumulent pas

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
print("P(T) =", float(pT), " P(L) =", float(pL))
print("P(T ∪ L) =", float(pT + pL), " P(bonne) =", float(1 - pT - pL), " décompte :", (total - T - L), "/", total)
```

![Une grille de 25 × 10 cases représentant 250 vis : 8 orange (tête abîmée) et 15 bleues (trop longues), aucune case des deux couleurs ; défectueuse 23/250 = 0,092, bonne 227/250 = 0,908](img/prob-graphe-ex1.svg)

**Sur le graphe.**

- **Cases colorées.** Aucune case n'a deux couleurs : les deux défauts n'arrivent jamais ensemble.
- **Cases blanches.** Les 227 cases blanches sont les vis bonnes.
- **Interprétation.** Les événements sont incompatibles : on peut additionner 8 et 15.

## Exercice 2 — Deux défauts qui se cumulent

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
print("diamètre seul :", D - DR, " rugosité seule :", R - DR)
print("P(D ∪ R) =", (D + R - DR) / total, " décompte :", (D - DR) + (R - DR) + DR, "pièces")
```

![Une grille de 12 × 10 cases représentant 120 pièces : 6 orange (diamètre seul), 3 bleues (rugosité seule), 3 violettes (les deux) ; P(D ou R) = 9/120 + 6/120 − 3/120 = 12/120 = 0,1](img/prob-graphe-ex2.svg)

**Sur le graphe.**

- **Cases colorées.** On compte 12 cases : 6 orange, 3 bleues et 3 violettes.
- **Interprétation.** Les cases violettes ont les deux défauts : ce sont celles que la formule retire une fois.

## Exercice 3 — Combien de temps produire pour livrer la commande ? (exercice pivot : production)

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
print(f"durée : {t:.4f} h = {int(t)} h {int(minutes)} min {round((minutes % 1) * 60)} s")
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
print("P(bonne) =", p, " en 7 h :", round(cadence * 7 * p), "pièces bonnes")
print("N =", round(commande / p, 1), " durée :", round(2843 / cadence, 3), "h")
```

![Pièces bonnes attendues B(t) = 394 t de 0 à 8 h, avec la commande de 2 800 en pointillé rouge ; zoom de 6,8 à 7,3 h : à 7 h, 2 758 pièces bonnes, 42 sous la commande ; la droite coupe 2 800 à t = 7,107 h, environ 7 h 07](img/prob-graphe-ex3.svg)

**Sur le graphe.**

- **Vue de la journée.** La droite semble toucher la commande à 7 h : l'écart de 42 pièces est invisible.
- **Zoom.** Il agrandit la zone de 6,8 à 7,3 h : à 7 h, la droite est à 2 758, sous la ligne rouge.
- **Interprétation.** La droite ne coupe la ligne rouge qu'à 7,107 h, soit 7 h 07.

**Décision : on lance 2 843 pièces et on prolonge la production de 7 minutes (7 h 07 au lieu de 7 h) ; sinon, il manquera en moyenne 42 pièces bonnes à la livraison.**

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
| Calculer une probabilité simple | favorables ÷ possibles | Les formules |
| Passer par le contraire | $P(\bar{A}) = 1 - P(A)$ | Exemple travaillé |
| Combiner deux défauts incompatibles | additionner | Exercice 1 |
| Combiner deux défauts qui se cumulent | additionner, retirer $P(A \cap B)$ | Exercice 2 |
| Prévoir un nombre moyen | nombre de tirages × probabilité | Exemple travaillé |
| Dimensionner une production | quantité voulue ÷ P(bonne) | Exercice 3 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Probabilités : tout le cours en vidéo](https://youtu.be/dvx_O37gfyY)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Utiliser un arbre pondéré](https://youtu.be/dQPd9njK5ZA)
- [YouTube — probabilités, 3ème](https://www.youtube.com/results?search_query=probabilit%C3%A9s+3%C3%A8me+cours)
- [YouTube — réunion et intersection d'événements, 3ème](https://www.youtube.com/results?search_query=probabilit%C3%A9+r%C3%A9union+intersection+3%C3%A8me)
- [YouTube — loi des grands nombres, fréquence et probabilité](https://www.youtube.com/results?search_query=loi+des+grands+nombres+fr%C3%A9quence+probabilit%C3%A9+seconde)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
