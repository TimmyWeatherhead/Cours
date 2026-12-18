---
id: Timmy-INF-PYT-BPYT-001
titre: Les boucles en Python
niveau: debutant
classe: BAC+1
tags: [but-gmp, python, algorithmique, boucles, for, while, range, BUT GMP]
ordre: 0
resume: Répéter des instructions en Python avec la boucle bornée for (et range) et la boucle non bornée while, puis cumuler une somme dans une boucle, sur des exemples d'atelier.
---

> **Fil rouge Python** · **Vient de** : [algorithmique et boucles](../../mathematiques/fil-5-algorithmique/algorithmique-boucles.md) (Seconde, côté mathématiques) · **Sert à** : [programmation orientée objet](poo.md), [dichotomie](../../mathematiques/fil-5-algorithmique/dichotomie.md), [moindres carrés](../../mathematiques/fil-5-algorithmique/moindres-carres.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource « Informatique » de première année : programmer un calcul en Python ; vocabulaire du lycée (programme de seconde, partie algorithmique et programmation) : variable, affectation, boucle bornée, boucle non bornée ; repère : fiche F116 « Informatique générale » (langage structuré) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021

# Ce que la notion représente

## Répéter le même geste

À l'atelier, un opérateur répète souvent le même geste : percer 40 trous, mesurer chaque pièce d'un lot, retirer des vis du stock jusqu'au seuil de commande. Écrire 40 fois la même instruction serait long et source d'erreurs.

Une **boucle** est une instruction qui fait exécuter plusieurs fois un même bloc d'instructions. Chaque exécution du bloc s'appelle un **tour** de boucle (on dit aussi une **itération**).

En Python, le bloc répété est le **corps de la boucle** : ce sont les lignes **décalées** (indentées de 4 espaces) sous la ligne qui finit par deux-points `:`.

::: facile
Une **boucle** répète des instructions.
Chaque répétition est un **tour** de boucle.
En Python, les lignes répétées sont décalées vers la droite.
:::

## Deux boucles, deux situations

Python a deux boucles, avec le vocabulaire du programme de seconde :

- la **boucle bornée** `for` (« pour ») : on connaît **à l'avance** le nombre de tours ;
- la **boucle non bornée** `while` (« tant que ») : on répète **tant qu'**une condition est vraie, sans savoir d'avance combien de tours il faudra.

Une boucle manipule des **variables**. Donner une valeur à une variable s'appelle une **affectation** : `total = total + t` se lit « `total` prend la valeur `total + t` ». Ce n'est pas une équation : Python calcule d'abord la partie droite, puis range le résultat dans la variable de gauche.

> **À retenir** : nombre de tours connu, boucle bornée `for` ; arrêt sur une condition, boucle non bornée `while`.

::: facile
Python a 2 boucles.
La boucle `for` sert quand on connaît le nombre de tours.
La boucle `while` répète tant qu'une condition est vraie.
Elle s'arrête quand la condition devient fausse.
:::

# Les règles

## La boucle bornée `for` et la fonction `range`

La forme la plus courante répète un bloc $n$ fois :

```python
for i in range(5):
    print(i)
```

Ce programme affiche 0, 1, 2, 3 et 4, un nombre par ligne. La variable `i` est la **variable de boucle** : elle prend une nouvelle valeur à chaque tour.

`range` fournit les entiers parcourus par la boucle. Sa dernière borne est toujours **exclue** :

| Écriture | Entiers parcourus | Nombre de tours |
|---|---|---|
| `range(n)` | $0, 1, \dots, n - 1$ | $n$ |
| `range(a, b)` | $a, a + 1, \dots, b - 1$ | $b - a$ |
| `range(a, b, p)` | $a, a + p, a + 2p, \dots$, tant que l'entier est strictement inférieur à $b$ (pas $p > 0$) | dépend du pas $p$ |

Une boucle `for` parcourt aussi directement les éléments d'une **liste**. Une liste est une suite de valeurs écrites entre crochets, séparées par des virgules :

```python
times = [42, 38, 45, 40, 35]   # temps d'usinage, en secondes
for t in times:
    print(t)
```

**Ce que cela représente.**

- **Données.** La liste `times` (« temps », en anglais) contient $n = 5$ valeurs.
- **Méthode.** La boucle fait un tour par élément : la variable `t` vaut $t_1 = 42$, puis $t_2 = 38$, …, puis $t_5 = 35$.
- **Résultat.** Le corps de la boucle est exécuté $n = 5$ fois, une fois par élément.
- **Interprétation.** On n'a pas besoin de connaître la longueur de la liste : la boucle s'arrête seule au dernier élément.

::: facile
`range(5)` donne les nombres 0, 1, 2, 3 et 4.
Le dernier nombre est 4, et pas 5.
La boucle `for` peut aussi lire une liste.
Elle fait 1 tour pour chaque valeur de la liste.
:::

## La boucle non bornée `while`

La boucle `while` répète son corps **tant que** sa condition est vraie. Elle teste la condition **avant** chaque tour :

```python
n = 1
while n < 100:
    n = n * 2
print(n)
```

Ce programme affiche 128. On le vérifie avec un **tableau d'état** : une ligne par tour, une colonne par variable.

| Tour | `n` avant le tour | Test `n < 100` | `n` après le tour |
|---|---|---|---|
| 1 | 1 | vrai | 2 |
| 2 | 2 | vrai | 4 |
| 3 | 4 | vrai | 8 |
| 4 | 8 | vrai | 16 |
| 5 | 16 | vrai | 32 |
| 6 | 32 | vrai | 64 |
| 7 | 64 | vrai | 128 |
| fin | 128 | faux | la boucle s'arrête |

**Ce que cela représente.**

- **Données.** On part de $n = 1$ et chaque tour double $n$.
- **Méthode.** Après $k$ tours, $n = 2^k$ ; on continue tant que $2^k < 100$.
- **Résultat.** $2^6 = 64 < 100$ et $2^7 = 128 \geq 100$ : la boucle fait 7 tours et s'arrête sur $n = 128$.
- **Interprétation.** La boucle `while` rend la **première** valeur qui ne vérifie plus la condition : elle dépasse la cible 100.

Le corps d'une boucle `while` doit **modifier** une variable de la condition. Sinon la condition reste vraie et la boucle ne s'arrête jamais : c'est une **boucle infinie**.

::: facile
La boucle `while` teste une condition avant chaque tour.
Ici, `n` double à chaque tour.
La boucle s'arrête à 128, car 128 dépasse 100.
Le corps de la boucle doit changer `n`.
Sinon, la boucle tourne sans fin.
:::

## Cumuler dans une boucle

Pour additionner des valeurs, on utilise une variable d'**accumulation** (un « accumulateur »). La règle tient en trois temps :

1. **initialiser avant** la boucle : `total = 0` ;
2. **cumuler dans** la boucle : `total = total + t` ;
3. **lire après** la boucle : `print(total)`.

Reste à choisir la boucle. Tout dépend de ce qu'on sait du nombre de tours avant de commencer :

| Je veux | Boucle | Pourquoi |
|---|---|---|
| traiter chaque pièce d'un lot | `for` sur la liste | le lot a une taille connue |
| répéter $n$ fois une action | `for i in range(n)` | $n$ est connu |
| atteindre une cible, un seuil | `while condition` | on ne sait pas combien de tours il faudra |

::: facile
Pour faire une somme, on utilise un **accumulateur**.
Avant la boucle, on le met à 0.
Dans la boucle, on lui ajoute chaque valeur.
Après la boucle, on lit le résultat.
:::

# Exemple travaillé

**Temps total d'un lot.** Un tour à commande numérique usine un lot de 5 pièces. Les temps relevés sont 42 s, 38 s, 45 s, 40 s et 35 s. Quel est le temps total d'usinage et le temps moyen par pièce ?

**Étape 1, choisir la boucle.** Le lot a 5 pièces, rangées dans une liste : c'est une boucle bornée `for`.

**Étape 2, initialiser avant, cumuler dedans, lire après.**

```python run
times = [42, 38, 45, 40, 35]    # seconds per part
total = 0                       # before the loop
for t in times:                 # one turn per part
    total = total + t           # inside the loop
print("total :", total, "s")    # after the loop
mean = total / len(times)
print("moyenne :", mean, "s")
```

La fonction `len` donne le nombre d'éléments de la liste, ici 5. Donc `total / len(times)` donne le temps moyen, rangé dans la variable `mean` (« moyenne »). Le symbole `/` donne toujours un nombre décimal : Python affiche `40.0`, avec un point à la place de la virgule.

**Étape 3, suivre la variable.** Le tableau d'état donne `total` après chaque tour :

| Tour | `t` | `total` après le tour |
|---|---|---|
| 1 | 42 | 42 |
| 2 | 38 | 80 |
| 3 | 45 | 125 |
| 4 | 40 | 165 |
| 5 | 35 | 200 |

**Étape 4, vérifier à la main.**

:::: calcul Temps total et temps moyen
- [3] Le temps total $T$ est la somme des $n = 5$ temps $t_1, \dots, t_5$ :

  $$T = t_1 + t_2 + t_3 + t_4 + t_5$$

- [4] On additionne de gauche à droite : $42 + 38 = 80$, puis $80 + 45 = 125$, puis $125 + 40 = 165$, puis $165 + 35 = 200$.
- [2] Application numérique :

  $$T = 42 + 38 + 45 + 40 + 35 = 200 \text{ s}$$

- [3] La [moyenne](../../mathematiques/fil-4-statistiques/statistiques-descriptives.md) est le total divisé par le nombre de pièces :

  $$\bar{t} = \frac{T}{n}$$

- [4] Contrôle : les écarts des cinq temps à 40 s valent $+2$, $-2$, $+5$, $0$ et $-5$, de somme nulle, comme il se doit pour une moyenne.
- [1] Résultat, le temps moyen par pièce :

  $$\bar{t} = \frac{200}{5} = 40 \text{ s}$$

::::

**Ce que cela représente.**

- **Données.** Cinq temps d'usinage, en secondes.
- **Méthode.** L'accumulateur suit $T_k = T_{k-1} + t_k$, avec $T_0 = 0$.
- **Résultat.** $T_5 = 200$ s et $\bar{t} = 40$ s.
- **Interprétation.** Le programme fonctionne pour un lot de 5 ou de 500 pièces : seule la liste change.

::: facile
La machine usine 5 pièces.
Le temps total est de 200 secondes.
Chaque pièce prend 40 secondes en moyenne.
:::

# Pièges classiques

> **Piège classique** : la borne de `range`. `range(1, 10)` s'arrête à 9, pas à 10. Pour parcourir les entiers de 1 à 10, on écrit `range(1, 11)`. Pour vérifier, on fait tourner la boucle à la main sur un petit cas, par exemple `range(1, 4)`, qui donne 1, 2, 3.

> **Piège n°2** : la boucle infinie. Dans `while n < 100:`, si le corps ne modifie pas `n`, la condition reste vraie indéfiniment. Il faut donc que chaque tour rapproche la variable de la sortie. On évite aussi d'attendre une égalité exacte (`while x != 20:`) : la variable peut sauter par-dessus la valeur.

> **Piège n°3** : initialiser au mauvais endroit. Si `total = 0` est écrit **dans** la boucle, l'accumulateur est remis à zéro à chaque tour, et l'exemple affiche 35 au lieu de 200. Même erreur pour la lecture. Si `print(total)` est décalé, il entre dans la boucle : on voit défiler 5 totaux intermédiaires au lieu du seul total.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La somme des entiers de 1 à 10

Écrire une boucle qui calcule la somme des entiers de 1 à 10. Résultat attendu : 55.

**Solution**

1. **Choisir la boucle.** On connaît les entiers à parcourir, de 1 à 10 : c'est une boucle bornée `for`, avec `range(1, 11)` puisque la borne 11 est exclue.
2. **Écrire le programme.** On initialise avant, on cumule dedans, on lit après :

   ```python
   total = 0
   for i in range(1, 11):
       total = total + i
   print(total)
   ```

3. **Suivre la variable.** `total` vaut successivement 1, 3, 6, 10, 15, 21, 28, 36, 45, 55. Le programme affiche 55.

Avec `range(1, 10)`, la boucle s'arrêterait à 9 et afficherait 45 : c'est le piège de la borne exclue.

::: demonstration

**Données.** L'algorithme : $s \leftarrow 0$, puis pour $i$ allant de 1 à 10, $s \leftarrow s + i$.

**On cherche.** La valeur de $s$ en fin d'algorithme.

**Raisonnement.** Démonstration directe : on écrit la somme calculée par la boucle, puis on la calcule en regroupant les termes deux à deux.

**Étape 1, la somme calculée.** La boucle bornée fait un tour pour chaque entier $i$ de 1 à 10. Chaque tour ajoute $i$ à $s$, qui vaut 0 au départ. Donc :

$$s = 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 + 10$$

**Étape 2, le calcul.** On associe le premier et le dernier terme, puis le deuxième et l'avant-dernier, et ainsi de suite :

:::: calcul Somme des entiers de 1 à 10
- [4] L'addition est commutative et associative : on peut changer l'ordre des termes et les regrouper.
- [3] On forme 5 paires : $(1 + 10)$, $(2 + 9)$, $(3 + 8)$, $(4 + 7)$, $(5 + 6)$.
- [4] Chaque paire vaut $11$ : $1 + 10 = 11$, $2 + 9 = 11$, $3 + 8 = 11$, $4 + 7 = 11$, $5 + 6 = 11$.
- [2] Les 10 termes forment 5 paires de somme 11 :

  $$s = 5 \times 11$$

- [1] Résultat :

  $$s = 55$$

::::

**Contrôle par la formule.** La somme des entiers de 1 à $n$ vaut $\dfrac{n(n + 1)}{2}$ ([démonstration de la formule](https://www.demonstrations-mathematiques.com/sommes-usuelles/), par la même idée de paires). Pour $n = 10$ :

$$s = \frac{10 \times 11}{2} = 55$$

**Conclusion.** En fin d'algorithme, $s = 55$ : la boucle calcule bien la somme des entiers de 1 à 10.

:::

```python run
LAST = 10                          # last integer of the sum
total = 0
for i in range(1, LAST + 1):       # range(1, 11): 11 is excluded
    total = total + i
print("somme de 1 à", LAST, ":", total)
pair_count = LAST // 2             # 5 pairs
pair_sum = 1 + LAST                # each pair is worth 11
print("paires :", pair_count * pair_sum)
print("formule n(n + 1)/2 :", LAST * (LAST + 1) // 2)
wrong_total = 0
for i in range(1, LAST):           # range(1, 10): stops at 9
    wrong_total = wrong_total + i
print("avec range(1, 10) :", wrong_total)
```

## Exercice 2 — Combien de tours ?

On reprend le programme :

```python
n = 1
while n < 100:
    n = n * 2
print(n)
```

1. Combien de tours fait la boucle, et que vaut `n` à la fin ?
2. Que devient le résultat si la condition est `n <= 128` ?

**Solution**

1. **Suivre `n`.** `n` vaut 1, puis 2, 4, 8, 16, 32, 64 : tous inférieurs à 100, donc la boucle continue. Au 7e tour, `n` vaut 128, et le test `128 < 100` est faux : la boucle s'arrête après **7 tours**, avec `n = 128`.
2. **Changer la condition.** Avec `n <= 128`, le test `128 <= 128` est vrai : la boucle fait un 8e tour et s'arrête sur `n = 256`. Le symbole `<` ou `<=` change le nombre de tours.

::: demonstration

**Données.** $n \leftarrow 1$, puis tant que $n < 100$, $n \leftarrow 2n$.

**On cherche.** Le nombre de tours et la valeur finale de $n$.

**Raisonnement.** Démonstration directe : on exprime $n$ après $k$ tours, puis on teste la condition aux deux tours qui encadrent l'arrêt.

**Étape 1, la valeur après $k$ tours.** Au départ, $n = 1 = 2^0$. Chaque tour multiplie $n$ par 2 : les valeurs successives de $n$ forment une [suite géométrique](../../mathematiques/fil-1-linearite/suites-limites.md) de premier terme 1 et de raison 2. Donc après $k$ tours :

$$n = 2^k$$

**Étape 2, les deux tours qui encadrent l'arrêt.**

:::: calcul Arrêt de la boucle
- [3] La boucle fait un tour de plus tant que $2^k < 100$.
- [4] La raison 2 est supérieure à 1, donc la suite $2^k$ est croissante : si $2^6 < 100$, alors $2^k < 100$ pour tout $k \leq 6$, et la boucle ne s'arrête pas avant.
- [4] Pour $k = 6$, on calcule $2^6 = 2 \times 2 \times 2 \times 2 \times 2 \times 2 = 64$.
- [2] On compare à 100 :

  $$2^6 = 64 < 100$$

- [4] La condition est vraie : la boucle fait un 7e tour. Pour $k = 7$, on calcule $2^7 = 2 \times 64 = 128$.
- [1] On compare à 100 ; la condition est fausse, la boucle s'arrête :

  $$2^7 = 128 \geq 100$$

::::

**Étape 3, la condition `n <= 128`.** La suite est croissante et $2^7 = 128 \leq 128$ : la condition est vraie pour $k = 0, 1, \dots, 7$, et le 8e tour donne $2^8 = 256$. Or $256 > 128$, donc la boucle s'arrête.

**Conclusion.** La boucle fait 7 tours et s'arrête avec $n = 128$ ; avec la condition `n <= 128`, elle fait 8 tours et s'arrête avec $n = 256$.

:::

```python run
n = 1
turns = 0
while n < 100:
    n = n * 2
    turns = turns + 1
print("n < 100 :", turns, "tours, n =", n)
n = 1
turns = 0
while n <= 128:
    n = n * 2
    turns = turns + 1
print("n <= 128 :", turns, "tours, n =", n)
```

## Exercice 3 — Le seuil de réapprovisionnement (exercice pivot : gestion de stock)

**Énoncé.** Un magasin d'atelier a 500 vis en stock. Le poste de montage en prélève 35 par heure. On passe commande de vis dès que le stock passe **sous** 100 vis (voir aussi la [gestion des stocks](../../mathematiques/fil-6-graphes-reseaux/gestion-stocks-wilson.md)).

1. Écrire la boucle qui compte les heures jusqu'à ce que le stock passe sous 100 vis.
2. Après combien d'heures faut-il commander, et que reste-t-il en stock ?
3. Même question si le poste prélève 40 vis par heure.

**Solution**

1. **La boucle.** On ne sait pas d'avance combien d'heures il faudra : c'est une boucle non bornée `while`. On continue tant que le stock est **supérieur ou égal** à 100 :

   ```python
   stock = 500
   hours = 0
   while stock >= 100:
       stock = stock - 35
       hours = hours + 1
   print(hours, stock)
   ```

2. **Le résultat.** Après 11 heures, il reste $500 - 35 \times 11 = 115$ vis : ce n'est pas encore sous 100. Après 12 heures, il en reste 80. Il faut commander **après 12 heures**, avec **80 vis** en stock.
3. **Avec 40 vis par heure.** Après 10 heures, il reste exactement 100 vis : ce n'est pas **sous** 100, la boucle continue. Après 11 heures, il en reste 60. Avec `while stock > 100:`, la boucle se serait arrêtée une heure trop tôt.

::: demonstration

**Données.** Stock initial 500 vis ; 35 vis prélevées par heure ; on commande dès que le stock est strictement inférieur à 100 vis.

**On cherche.** Le plus petit nombre entier d'heures $k$ tel que le stock passe sous 100 vis, et le stock à cet instant.

**Raisonnement.** Démonstration directe : on exprime le stock après $k$ heures, on résout l'inéquation du premier degré, puis on prend le plus petit entier solution.

**Étape 1, le stock après $k$ heures.** Chaque heure retire 35 vis, donc après $k$ heures :

$$S = 500 - 35k$$

**Étape 2, l'inéquation.** Le stock diminue à chaque heure, donc la boucle s'arrête au premier entier $k$ tel que $S < 100$. On résout cette inéquation :

:::: calcul Résolution de 500 − 35k < 100
- [3] On part de l'inéquation :

  $$500 - 35k < 100$$

- [4] On soustrait 500 des deux membres ; le sens de l'inégalité ne change pas :

  $$-35k < 100 - 500$$

- [4] On calcule le membre de droite :

  $$-35k < -400$$

- [3] On divise les deux membres par $-35$, qui est négatif : le sens de l'inégalité change.

  $$k > \frac{400}{35}$$

- [4] On simplifie la fraction par 5, puis on donne une valeur approchée :

  $$\frac{400}{35} = \frac{80}{7} \approx 11{,}43$$

- [4] On encadre la fraction sans valeur approchée : $7 \times 11 = 77 < 80$ et $80 < 84 = 7 \times 12$, donc $11 < \dfrac{80}{7} < 12$.
- [2] On obtient $k > \dfrac{400}{35} = \dfrac{80}{7}$, avec $11 < \dfrac{80}{7} < 12$. Le nombre d'heures est un entier : le plus petit entier strictement supérieur à $\dfrac{80}{7}$ est 12.
- [1] Résultat :

  $$k = 12$$

::::

**Étape 3, le stock restant.** On remplace $k$ par 12 :

$$S = 500 - 35 \times 12 = 500 - 420 = 80$$

Contrôle par un autre chemin : il faut retirer plus de $500 - 100 = 400$ vis. Or 11 heures en retirent $35 \times 11 = 385$, moins de 400, et 12 heures en retirent $35 \times 12 = 420$, plus de 400. Les unités sont cohérentes : des vis par heure multipliées par des heures donnent des vis.

**Étape 4, avec 40 vis par heure.** Le stock vaut $500 - 40k$, et on résout de la même façon :

:::: calcul Résolution de 500 − 40k < 100
- [3] On part de l'inéquation :

  $$500 - 40k < 100$$

- [4] On soustrait 500 des deux membres ; le sens de l'inégalité ne change pas :

  $$-40k < -400$$

- [4] On divise les deux membres par $-40$, qui est négatif : le sens de l'inégalité change.
- [2] On obtient une inégalité stricte, donc $k = 10$ n'est pas solution :

  $$k > 10$$

- [1] Résultat, le plus petit entier strictement supérieur à 10 :

  $$k = 11$$

::::

Pour $k = 10$, le stock vaut exactement 100 vis :

$$500 - 40 \times 10 = 100$$

Or $100 < 100$ est faux : on ne commande pas encore. Pour $k = 11$ :

$$500 - 40 \times 11 = 60$$

Et $60 < 100$ : on commande après 11 heures.

**Conclusion.** Il faut commander après 12 heures, avec 80 vis en stock ; à 40 vis par heure, après 11 heures, avec 60 vis en stock.

:::

```python run
from fractions import Fraction

INITIAL_STOCK = 500                # screws
REORDER_LEVEL = 100                # order when the stock is below this
RATES = (35, 40)                   # screws per hour, each > 0: loop ends
for screws_per_hour in RATES:
    stock = INITIAL_STOCK
    hours = 0
    while stock >= REORDER_LEVEL:
        stock = stock - screws_per_hour
        hours = hours + 1
    print(screws_per_hour, "vis/h : commande après", hours, "h,",
          "stock", stock, "vis")
screws_to_remove = INITIAL_STOCK - REORDER_LEVEL   # 400 screws
first_rate = RATES[0]                              # 35 screws per hour
bound = Fraction(screws_to_remove, first_rate)     # 400/35 = 80/7
print(screws_to_remove, "/", first_rate, "=", bound,
      "≈", round(float(bound), 2))
whole_hours = screws_to_remove // first_rate       # 11
print("encadrement :", whole_hours, "<", bound, "<", whole_hours + 1)
print("plus petit entier k :", whole_hours + 1, "h")
```

**Ce que cela représente.**

- **Données.** Stock $S_0 = 500$ vis, prélèvement de 35 vis par heure, seuil de 100 vis.
- **Méthode.** La boucle calcule $S_k = S_{k-1} - 35$ tant que $S_{k-1} \geq 100$ : le test porte sur le stock avant le tour.
- **Résultat.** $S_{11} = 115$ et $S_{12} = 80 < 100$ : commande après 12 h.
- **Interprétation.** La boucle et l'inéquation donnent la même heure. Le symbole `>=` traduit la consigne « passe sous 100 » : on continue tant que le stock n'est pas passé dessous.

# Ce qu'il faut retenir

- Une boucle répète un bloc d'instructions, le corps de la boucle, décalé de 4 espaces.
- Boucle bornée `for` quand le nombre de tours est connu, boucle non bornée `while` quand on s'arrête sur une condition.
- `range(a, b)` parcourt les entiers de $a$ à $b - 1$ : la borne $b$ est exclue.
- `while condition:` teste la condition avant chaque tour ; le corps doit la faire devenir fausse.
- Pour cumuler : initialiser avant, cumuler dedans, lire après.
- Le choix entre `<` et `<=` fixe le nombre de tours : on le vérifie sur le tour où la boucle s'arrête.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil Python | Section |
|---|---|---|
| Répéter $n$ fois une action | `for i in range(n):` | Les règles |
| Parcourir les entiers de $a$ à $b$ | `for i in range(a, b + 1):` | Piège classique, exercice 1 |
| Traiter chaque élément d'une liste | `for x in values:` | Exemple travaillé |
| Répéter jusqu'à un seuil | `while condition:` | Exercices 2 et 3 |
| Cumuler une somme | `total = 0`, puis `total = total + x` dans la boucle | Exemple travaillé |
| Suivre un programme à la main | tableau d'état, une ligne par tour | Les règles |

# Ressources et liens

- [Documentation officielle de Python : les instructions `for` et `while`, et la fonction `range`](https://docs.python.org/fr/3/tutorial/controlflow.html)
- [Algorithmique et boucles, côté mathématiques (Seconde)](../../mathematiques/fil-5-algorithmique/algorithmique-boucles.md)
- [Programmation orientée objet en Python](poo.md)
