---
id: Timmy-INF-2DE-AREC-001
titre: Algorithmes — recherche séquentielle et dichotomie, tris, complexité
niveau: intermediaire
classe: Seconde
filiere: [lycée]
tags: [seconde, SNT, algorithme, recherche séquentielle, dichotomie, tri par sélection, tri par insertion, complexité]
ordre: 8
resume: Rechercher dans une liste : parcours séquentiel (n comparaisons) ou dichotomie sur liste triée (log2 n étapes). Trier : sélection (n(n-1)/2 comparaisons) ou insertion. La complexité compte les opérations : O(n), O(log n), O(n²).
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [équations : remonter une formule à la main](../../college/mathematiques-3eme/06-equations-calcul-litteral.md) · [listes (ch. 2)](02-python-listes-dictionnaires-tuples.md) · [tables CSV/JSON (ch. 7)](07-donnees-structurees-csv-json-tables.md) · [programmation M221 en 3e](../../college/technologie-3eme/09-programmation-robotique.md) · **Sert à** : NSI de 1re (diviser pour régner, tris efficaces, graphes)

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · partie « Algorithmique et programmation » : boucles, conditions, listes, variation d'un nombre d'étapes

> **Au-delà du programme** · la recherche dichotomique, les tris et leur coût appartiennent au programme de NSI de première. Ce cours les prépare avec de petites listes.

**À la fin de ce cours, vous saurez :**

- chercher une valeur en parcourant une liste (exercice 1) ;
- chercher en coupant la liste en deux (exercice 2) ;
- trier par sélection et par insertion (exercices 3 et 4) ;
- compter les comparaisons (exercice 5) ;
- comparer des durées de calcul (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## La recherche séquentielle : on balaie tout

Pour chercher $x$ dans une liste, on parcourt les éléments un par un jusqu'à trouver : au pire **$n$ comparaisons** (liste de $n$ éléments). Simple, mais coûteux sur les grandes listes.

## La dichotomie : couper en deux (liste triée)

Sur une liste **triée**, on compare $x$ au **milieu** : si le milieu est trop grand, $x$ est dans la moitié gauche, sinon à droite. On coupe l'intervalle en deux à chaque étape : au plus $\lfloor \log_2 n \rfloor + 1$ étapes. Pour $n = 100$ : 7 étapes maximum.

![Dichotomie de 37 dans 1..100 : (1..100) → milieu 50 trop grand → (1..49) → milieu 25 trop petit → (26..49) → milieu 37 trouvé en 3 étapes](img/08-dichotomie.svg)

::: facile
Séquentielle : on balaie, au pire n comparaisons.
Dichotomie (liste triée) : on coupe en deux, 7 étapes au plus pour 100 valeurs.
Trier d'abord, chercher ensuite plus vite.
:::

## Les tris : sélection et insertion

**Tri par sélection** : à chaque étape, on cherche le **minimum** du reste et on l'échange avec la première place du reste. Coût : $(n-1) + (n-2) + \dots + 1 = n(n-1)/2$ comparaisons, toujours (même si déjà trié). **Tri par insertion** : on insère chaque élément à sa place dans la partie déjà triée ; au pire cas (liste inversée), même coût $n(n-1)/2$, mais rapide si presque triée.

::: facile
Trier, c'est ranger dans l'ordre.
Le tri par sélection cherche le plus petit, puis le suivant.
Le tri par insertion range chaque élément à sa place.
C'est le geste du joueur qui trie ses cartes.
:::

# Les formules

| Algorithme | Comparaisons (pire cas) | Complexité | Condition |
|---|---|---|---|
| Recherche séquentielle | $n$ | $O(n)$ | aucune |
| Dichotomie | $\lfloor \log_2 n \rfloor + 1$ | $O(\log n)$ | liste **triée** |
| Tri par sélection | $n(n-1)/2$ | $O(n^2)$ | aucune |
| Tri par insertion (pire cas) | $n(n-1)/2$ | $O(n^2)$ | rapide si presque triée |
| Temps de calcul | $t = n_{op} / f$ | — | $f$ = opérations/s |

## Le regard du Système international

- Un algorithme s'exécute dans le **temps** : durée en secondes (s, unité de base du SI). À $f = 10^8$ opérations/s, une recherche séquentielle sur $n = 10^6$ éléments prend $t = 10^6 / 10^8 = 0{,}01\,\text{s}$ ; une dichotomie sur $n = 10^9$ prend 30 étapes, soit $3 \times 10^{-7}\,\text{s} = 0{,}3\,\text{µs}$ (BIPM : https://www.bipm.org/fr/measurement-units/si-base-units).
- Tableau d'homogénéité :

| Formule | Vérification | Résultat |
|---|---|---|
| $t = n_{op} / f$ | 1 / (1/s) | s ✓ |
| comparaisons sélection $= \sum_{k=1}^{n-1} k = n(n-1)/2$ | 1 | sans unité ✓ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["3e maths ch. 6 : résoudre<br/>une équation à la main"] --> B["2de SNT : recherche, tris,<br/>complexité (ch. 8)"]
    C["Listes (ch. 2)"] --> B
    D["Tables CSV/JSON (ch. 7)"] --> B
    B --> E["NSI 1re : diviser pour régner,<br/>tris efficaces, graphes"]
```

En 3e, « remonter une formule » résolvait un problème à la main ([chapitre 6](../../college/mathematiques-3eme/06-equations-calcul-litteral.md)). Quand on ne peut plus le faire à la main, un **algorithme** le fait par essais ou par encadrement — c'est exactement la dichotomie. Ce chapitre donne les algorithmes de base sur les listes (chapitre 2) et les tables (chapitre 7).

# Exemple travaillé

**Trier puis chercher dans [14, 9, 16, 11, 8, 13].** Trier par sélection en comptant les comparaisons et les échanges ; puis chercher 11 par dichotomie dans la liste triée, et par séquentielle dans la liste de départ.

**Étape 1, tri par sélection pas à pas.** On cherche le minimum du reste et on l'échange. On place 8 en tête (5 comparaisons), 9 déjà bien placé (4), 11 en 3ᵉ position (3), 13 en 4ᵉ (2), 14 en 5ᵉ (1).

**Étape 2, le bilan.** Liste triée : $[8, 9, 11, 13, 14, 16]$ ; comparaisons $= 5 + 4 + 3 + 2 + 1 = 15 = \dfrac{6 \times 5}{2}$ ; échanges $= 3$.

**Étape 3, la dichotomie de 11.** Milieu de la triée = index 2 = 11 : **trouvé en 1 comparaison**.

**Étape 4, la séquentielle de 11.** Dans la liste de départ, 11 est en 4ᵉ position : **4 comparaisons**.

```python run
def tri_selection(l):
    l = list(l)
    comp = 0
    ech = 0
    for i in range(len(l) - 1):
        imin = i
        for j in range(i + 1, len(l)):
            comp += 1
            if l[j] < l[imin]:
                imin = j
        if imin != i:
            l[i], l[imin] = l[imin], l[i]
            ech += 1
    return l, comp, ech
def dicho(l, x):
    lo, hi = 0, len(l) - 1
    comp = 0
    while lo <= hi:
        comp += 1
        mid = (lo + hi) // 2
        if l[mid] == x:
            return mid, comp
        if l[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1, comp
def sequentielle(l, x):
    for i, v in enumerate(l):
        if v == x:
            return i, i + 1
    return -1, len(l)
liste = [14, 9, 16, 11, 8, 13]
triee, comp, ech = tri_selection(liste)
print("tri par sélection :", triee, "; comparaisons =", comp, "; échanges =",
      ech)
pos, c = dicho(triee, 11)
print("dichotomie de 11 dans la triée : index", pos, "en", c, "comparaison")
pos, c = sequentielle(liste, 11)
print("séquentielle de 11 dans la liste de départ : index", pos, "en", c,
      "comparaisons")
```

**Étape 5, interpréter.** Sur 6 éléments, la différence semble faible (4 vs 1) ; sur $n = 1000$, elle devient 1000 vs 10 — le graphe le montre.

![Comparaisons selon n : séquentielle = n (droite), dichotomie : une dizaine d'étapes au plus ; pour n = 100 : 100 contre 7 ; tri par sélection : 499 500 comparaisons pour n = 1000](img/08-graphe-complexite.svg)

**Sur le graphe.**

- **Droite bleue.** La séquentielle croît en ligne droite : $n$ comparaisons pour une liste de $n$.
- **Courbe verte.** La dichotomie croît très lentement : $\lfloor \log_2 n \rfloor + 1$ (7 pour 100, 10 pour 1000).
- **Interprétation.** Le tri par sélection, lui, coûte $n(n-1)/2$ : 499 500 comparaisons pour $n = 1000$ — d'où les tris plus malins de la spécialité NSI.

# Pièges classiques

> **Piège classique** : dichotomie sur une liste non triée. Résultat faux ou manqué. **Détection** : trier **avant** de chercher en dichotomie.

> **Piège n°2** : oublier le +1 / -1. Sans `lo = mid + 1` et `hi = mid - 1`, la boucle `while lo <= hi` ne progresse pas : boucle infinie. **Détection** : l'intervalle doit rétrécir à chaque étape.

> **Piège n°3** : compter les échanges au lieu des comparaisons. La complexité compte les **comparaisons** (le tri par sélection en fait toujours $n(n-1)/2$, même si peu d'échanges). **Détection** : un compteur par comparaison.

> **Piège n°4** : croire que « tri par sélection » est rapide si la liste est déjà triée. Non : il balaie toujours tout le reste, $n(n-1)/2$ comparaisons. **Détection** : le coût ne dépend pas de l'ordre initial.

> **Piège n°5** : comparer des coûts sans l'échelle. 4 comparaisons vs 1, c'est peu ; mais $10^6$ vs 20, c'est décisif. **Détection** : ramener au temps de calcul $t = n_{op}/f$ (en s).

# Exercices corrigés

Essayez chaque exercice avant de lire la solution.

## Exercice 1 (×1) — Recherche séquentielle

Chercher 8 dans `[14, 9, 16, 11, 8, 13]` : à quel index, en combien de comparaisons ?

**Solution.** 8 est le 5ᵉ élément (index 4) : **5 comparaisons**.

```python run
liste = [14, 9, 16, 11, 8, 13]
x = 8
for i, v in enumerate(liste):
    if v == x:
        print("8 trouvé à l'index", i, "en", i + 1, "comparaisons")
        break
```

::: demonstration
**Données.** Liste de $n$ éléments, valeur $x$ à la position $p$ (1-based).

**On cherche.** Le nombre de comparaisons.

**Raisonnement.** Démonstration directe : on balaie de gauche à droite ; on s'arrête à la première occurrence : $p$ comparaisons (pire cas $n$ si absent).

**Conclusion.** Coût $\leq n$, complexité $O(n)$. Analyse d'unités : sans unité.
:::

## Exercice 2 (×2) — Dichotomie pas à pas

Chercher 37 dans `list(range(1, 101))` par dichotomie : détailler les étapes.

**Solution.** [1..100] milieu 50 trop grand → [1..49] milieu 25 trop petit → [26..49] milieu 37 : **trouvé en 3 étapes** (index 36 ; au plus $\lfloor \log_2 100 \rfloor + 1 = 7$).

```python run
plage = list(range(1, 101))
x = 37
lo, hi = 0, len(plage) - 1
etapes = 0
while lo <= hi:
    etapes += 1
    mid = (lo + hi) // 2
    print("étape", etapes, ": intervalle", plage[lo], "..", plage[hi],
          "; milieu", plage[mid])
    if plage[mid] == x:
        print("37 trouvé à l'index", mid, "en", etapes, "étapes")
        break
    if plage[mid] < x:
        lo = mid + 1
    else:
        hi = mid - 1
```

::: demonstration
**Données.** Liste triée de $n$ éléments, valeur $x$.

**On cherche.** Le nombre d'étapes.

**Raisonnement.** Démonstration directe : à chaque étape, l'intervalle est divisé par 2 : après $k$ étapes, il reste $\leq n / 2^k$ éléments ; la recherche se termine au plus tard quand $n / 2^k < 1$, c'est-à-dire $k > \log_2 n$. Le plus petit entier $k$ qui convient est $\lfloor \log_2 n \rfloor + 1$, où $\lfloor x \rfloor$ est la partie entière de $x$.

**Conclusion.** Au plus $\lfloor \log_2 n \rfloor + 1$ étapes, complexité $O(\log n)$. Analyse d'unités : sans unité.
:::

## Exercice 3 (×2) — Tri par sélection de 5 éléments

Trier `[5, 3, 4, 1, 2]` par sélection ; compter comparaisons et échanges.

**Solution.** [1, 3, 4, 5, 2] → [1, 2, 4, 5, 3] → [1, 2, 3, 5, 4] → [1, 2, 3, 4, 5] ; comparaisons $= 4 + 3 + 2 + 1 = 10$ ; échanges $= 4$.

```python run
def tri_selection(l):
    l = list(l)
    comp = 0
    ech = 0
    for i in range(len(l) - 1):
        imin = i
        for j in range(i + 1, len(l)):
            comp += 1
            if l[j] < l[imin]:
                imin = j
        if imin != i:
            l[i], l[imin] = l[imin], l[i]
            ech += 1
    return l, comp, ech
l, comp, ech = tri_selection([5, 3, 4, 1, 2])
print("tri de [5, 3, 4, 1, 2] :", l, "; comparaisons =", comp, "; échanges =",
      ech)
```

::: demonstration
**Données.** Liste de $n$ éléments.

**On cherche.** Le coût du tri par sélection.

**Raisonnement.** Démonstration directe : étape $i$ : on cherche le min parmi les $n - i$ restants, soit $n - i - 1$ comparaisons. Total : $\sum_{i=0}^{n-2} (n - i - 1) = \sum_{k=1}^{n-1} k = \dfrac{n(n-1)}{2}$.

**Conclusion.** $O(n^2)$ comparaisons, quel que soit l'ordre initial. Analyse d'unités : sans unité.
:::

## Exercice 4 (×3) — Tri par insertion

Trier `[14, 9, 16, 11, 8]` par insertion ; compter les comparaisons.

**Solution.** [9, 14, 16, 11, 8] → [9, 14, 16, 11, 8] (16 bien placé) → [9, 11, 14, 16, 8] → [8, 9, 11, 14, 16] ; comparaisons $= 1 + 1 + 3 + 4 = 9$.

```python run
def tri_insertion(l):
    l = list(l)
    comp = 0
    for i in range(1, len(l)):
        x = l[i]
        j = i - 1
        while j >= 0:
            comp += 1
            if l[j] > x:
                l[j + 1] = l[j]
                j -= 1
            else:
                break
        l[j + 1] = x
    return l, comp
l, comp = tri_insertion([14, 9, 16, 11, 8])
print("tri par insertion de [14, 9, 16, 11, 8] :", l, "; comparaisons =", comp)
```

::: demonstration
**Données.** Liste de $n$ éléments.

**On cherche.** Le coût du tri par insertion (pire cas).

**Raisonnement.** Démonstration directe : pire cas (liste inversée) : le $i$-ème élément parcourt $i$ positions, soit $i$ comparaisons. Total : $\sum_{i=1}^{n-1} i = \dfrac{n(n-1)}{2}$.

**Conclusion.** $O(n^2)$ au pire cas, mais $O(n)$ si la liste est déjà triée. Analyse d'unités : sans unité.
:::

## Exercice 5 (×3) — Complexité pour n = 1000

Combien de comparaisons au pire cas pour $n = 1000$ : séquentielle, dichotomie, tri par sélection ?

**Solution.** Séquentielle : 1000. Dichotomie : $\lfloor \log_2 1000 \rfloor + 1 = 10$. Tri par sélection : $1000 \times 999 / 2 = 499500$.

```python run
import math
n = 1000
print("n = 1000 : séquentielle =", n, "; dichotomie <=",
      math.floor(math.log2(n)) + 1, "; tri sélection = n(n-1)/2 =",
      n * (n - 1) // 2)
```

::: demonstration
**Données.** Taille $n$.

**On cherche.** Les trois coûts.

**Raisonnement.** Démonstration directe : séquentielle : $n$ ; dichotomie : $\lfloor \log_2 n \rfloor + 1$ ; sélection : $n(n-1)/2$.

**Conclusion.** $O(n)$, $O(\log n)$, $O(n^2)$. Analyse d'unités : sans unité.
:::

## Exercice 6 (×4, pivot SI inter-matières : durée) — Temps de calcul

Un processeur fait $f = 100000000$ opérations/s (soit $10^8$). Temps d'une recherche séquentielle sur $n = 10^6$ ? D'une dichotomie sur $n = 10^9$ ? ($t = n_{op}/f$, en secondes.)

**Solution.** Séquentielle : $t = 10^6 / 10^8 = 0{,}01\,\text{s}$. Dichotomie : 30 étapes ($\lfloor \log_2 10^9 \rfloor + 1 = 30$), $t = 30 / 10^8 = 3 \times 10^{-7}\,\text{s} = 0{,}3\,\text{µs}$.

```python run
import math
def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")
f = 1e8
print("à", int(f), "opérations/s : séquentielle sur n = 10^6 ->",
      fr(10 ** 6 / f, 2), "s ; dichotomie sur n = 10^9 ->",
      math.floor(math.log2(10 ** 9)) + 1, "étapes ->",
      fr((math.floor(math.log2(10 ** 9)) + 1) / f * 1e6, 1), "microsecondes")
```

::: demonstration
**Données.** $n_{op}$ opérations, fréquence $f$ (opérations/s).

**On cherche.** $t$.

**Raisonnement.** Démonstration directe : $t = n_{op} / f$ ; conversion µs : $1\,\text{µs} = 10^{-6}\,\text{s}$.

**Conclusion.** $0{,}01\,\text{s}$ contre $0{,}3\,\text{µs}$ : la dichotomie est ~ 33 000 fois plus rapide ici. Analyse d'unités : 1/(1/s) = s ✓.
:::

## Exercice 7 (×5, généralisation) — Ordres de grandeur

Donner littéralement les coûts : séquentielle, dichotomie, tri par sélection, pour une liste de $n$ ; les afficher pour $n = 10, 100, 1000, 10^6$. Quelle stratégie adopter pour chercher dans une grande table ?

**Solution.** $O(n)$, $O(\log n)$, $O(n^2)$ ; il faut **trier d'abord** (une fois), puis chercher par dichotomie (à chaque fois). Valeurs : $n = 10$ → 10, 4, 45 ; $n = 100$ → 100, 7, 4950 ; $n = 1000$ → 1000, 10, 499500 ; $n = 10^6$ → 1 000 000, 20, 499 999 500 000 (séquentielle, dichotomie, sélection).

```python run
import math
def nb_comp_seq(n):
    return n
def nb_comp_dicho(n):
    return math.floor(math.log2(n)) + 1
def nb_comp_selection(n):
    return n * (n - 1) // 2
for n in (10, 100, 1000, 10 ** 6):
    print("n =", n, ": seq", nb_comp_seq(n), "; dicho", nb_comp_dicho(n),
          "; sélection", nb_comp_selection(n))
```

::: demonstration
**Données.** Taille $n$.

**On cherche.** Les fonctions de coût.

**Raisonnement.** Démonstration directe : définitions : séquentielle balaie ($n$) ; dichotomie coupe ($\log_2 n$) ; sélection balaie le reste à chaque étape ($n(n-1)/2$).

**Conclusion.** Coûts ci-dessus ; stratégie : trier une fois, dichotomie ensuite. Analyse d'unités : sans unité.
:::

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelle condition la dichotomie exige-t-elle ?
2. Combien d'étapes au plus pour chercher parmi 1 000 valeurs triées ?
3. Combien de comparaisons fait le tri par sélection sur 6 éléments ?
4. Quel tri profite d'une liste presque triée ?
5. Quand vaut-il la peine de trier avant de chercher ?

**Solution**

1. La liste doit être triée. À revoir : [La dichotomie : couper en deux (liste triée)](#la-dichotomie-couper-en-deux-liste-triee).
2. 10, car $2^{10} = 1\,024$ dépasse 1 000. À revoir : [Exercice 5 (×3) — Complexité pour n = 1000](#exercice-5-3-complexite-pour-n-1000).
3. $6 \times 5 / 2 = 15$. À revoir : [Exemple travaillé](#exemple-travaille).
4. Le tri par insertion. À revoir : [Les tris : sélection et insertion](#les-tris-selection-et-insertion).
5. Quand on cherche plusieurs fois dans la même liste. À revoir : [Exercice 7 (×5, généralisation) — Ordres de grandeur](#exercice-7-5-generalisation-ordres-de-grandeur).

## L'essentiel

- **Séquentielle** : au pire $n$ comparaisons, $O(n)$ — marche sur toute liste.
- **Dichotomie** : liste **triée**, au plus $\lfloor \log_2 n \rfloor + 1$ étapes, $O(\log n)$ — 37 dans 1..100 en 3 étapes.
- **Tri par sélection** : $n(n-1)/2$ comparaisons (toujours), $O(n^2)$ ; [14, 9, 16, 11, 8, 13] → 15 comparaisons, 3 échanges.
- **Tri par insertion** : $O(n^2)$ au pire cas, rapide si presque triée.
- **Complexité** : compter les opérations ; temps de calcul $t = n_{op}/f$ en secondes (SI).

# Récapitulatif / antisèche

| Algorithme | Coût (pire cas) | Complexité | À retenir |
|---|---|---|---|
| Recherche séquentielle | $n$ | $O(n)$ | 8 dans la liste → 5 comparaisons |
| Dichotomie | $\lfloor \log_2 n \rfloor + 1$ | $O(\log n)$ | liste triée d'abord ; 37 dans 1..100 → 3 étapes |
| Tri par sélection | $n(n-1)/2$ | $O(n^2)$ | 6 éléments → 15 comparaisons, 3 échanges |
| Tri par insertion | $n(n-1)/2$ | $O(n^2)$ | [14, 9, 16, 11, 8] → 8 comparaisons |
| Temps de calcul | $t = n_{op}/f$ | — | 10⁶ op à 10⁸ op/s → 0,01 s |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de première générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/26/8/spe633_annexe_1063268.pdf) : recherche dichotomique, tris, coût d'un algorithme.
- [Pierre-Alain Fouque, *Design and Analysis of Algorithm*, université de Rennes 1, 2020](https://www.di.ens.fr/~fouque/PolyAlgo.pdf) : recherche dichotomique et tris.
- [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf) : algorithmes de tri.
- [Fondation Python, *Le tutoriel Python*, « Structures de données », en français](https://docs.python.org/fr/3/tutorial/datastructures.html) : listes en Python.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens
