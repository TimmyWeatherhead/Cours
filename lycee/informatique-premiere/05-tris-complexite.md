---
id: Timmy-INF-1RE-TCOM-001
titre: Algorithmes de tri et complexité : du O(n²) au O(n log n)
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, nsi, tris, complexité, O(n log n), sélection, insertion, fusion, rapide, dichotomie]
ordre: 5
resume: Trier une liste de colis par masse, c'est choisir un algorithme : tri par sélection et par insertion en O(n²), tri fusion et tri rapide en O(n log n) en moyenne, recherche dichotomique en O(log n). La notation grand O compare les coûts quand n devient grand.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [recherche, tris et complexité en 2de](../informatique-seconde/08-algorithmes-recherche-tri-complexite.md) · [piles, files, arbres et parcours](04-structures-donnees-piles-files-arbres.md) · **Sert à** : [algorithmes gloutons](06-algorithmes-gloutons.md) · [graphes et plus courts chemins](07-graphes-parcours-dijkstra.md)

> **Programme officiel** · Programme de spécialité mathématiques de première générale (BO n° 14 du 2 avril 2026) · partie « Algorithmique et programmation » : listes, boucles, et fonctions pour comparer des croissances

> **Au-delà du programme** · les tris par sélection et par insertion sont au programme de numérique et sciences informatiques (NSI) de première. Le tri fusion, exemple de « diviser pour régner », est au programme de NSI de terminale.

**À la fin de ce cours, vous saurez :**

- trier à la main par sélection et par insertion (exercices 1 et 2) ;
- chercher dans une liste triée (exercice 3) ;
- programmer le tri fusion et le tri rapide (exercices 4 et 6) ;
- comparer la croissance de deux coûts (exercice 5) ;
- choisir un tri pour un besoin réel (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Trier les colis de la palette par masse

Pour charger une palette de manière stable, on pose les colis **les plus lourds en bas** : il faut donc trier les colis par masse décroissante avant de les déposer. En seconde, nous avons vu la recherche dichotomique ($O(\log n)$) et des tris simples ; ici nous comparons les algorithmes de tri et leur **coût** quand la liste grandit.

Un algorithme de tri transforme une liste non triée en liste triée. Son **coût** se mesure en nombre d'opérations (comparaisons, échanges) — ou en temps mesuré. Quand la liste passe de $n$ à $2n$ éléments, combien de temps en plus ? C'est la **complexité** qui répond.

::: facile
Trier, c'est ranger du plus petit au plus grand.

Le coût d'un tri dépend de la taille de la liste.

Si la liste double, certains tris doublent leur temps.

D'autres le quadruplent : ils sont plus lents.
:::

## La notation grand O

On note $f(n) = O(g(n))$ (« f est en grand O de g ») quand $f(n)$ ne dépasse pas $c \times g(n)$ à partir d'un certain rang, pour une constante $c > 0$ :

$$f(n) = O(g(n)) \ \text{ équivaut à }\  \exists c > 0,\ \exists n_0,\ \forall n \geq n_0,\ f(n) \leq c\,g(n)$$

**Ce que cela représente.**

- **Interprétation.** La notation O garde seulement le **terme dominant** : $3n^2 + 50n + 1000 = O(n^2)$. Elle prédit le comportement quand $n$ devient grand : on ne compte pas les détails (constantes), seulement la forme de la courbe.

| Algorithme | Complexité moyenne | Pire cas |
|---|---|---|
| recherche dichotomique (liste triée) | $O(\log n)$ | $O(\log n)$ |
| tri par sélection | $O(n^2)$ | $O(n^2)$ |
| tri par insertion | $O(n^2)$ | $O(n^2)$ (liste inversée) |
| tri fusion | $O(n \log n)$ | $O(n \log n)$ |
| tri rapide (quicksort) | $O(n \log n)$ | $O(n^2)$ (pivot mal choisi) |
| tri Python `sorted` (Timsort) | $O(n \log n)$ | $O(n \log n)$ |

![Comparaison des tris : sélection et insertion en O(n²), fusion et rapide en O(n log n), dichotomie en O(log n) ; à n = 64 : log₂ 64 = 6, 64, 64 log₂ 64 = 384, 64² = 4096 opérations](img/05-tris.svg)

::: facile
Le grand O décrit une vitesse de croissance.
$O(n)$ : le travail double quand la liste double.
$O(n^2)$ : le travail est multiplié par 4 quand la liste double.
On garde seulement le terme le plus grand.
:::

> **À retenir** : la complexité en grand O prédit le temps quand la liste grandit. Trier en $O(n \log n)$ (fusion, rapide, `sorted`) bat largement le $O(n^2)$ (sélection, insertion) dès que $n$ dépasse quelques dizaines.

# Les formules

## Le nombre de comparaisons des tris

Le tri par **sélection** parcourt la liste pour trouver le minimum, le place en tête, recommence : environ $\frac{n(n-1)}{2}$ comparaisons, soit $O(n^2)$ :

$$C_{\text{sélection}}(n) = \frac{n(n-1)}{2} = O(n^2)$$

Le tri **fusion** coupe la liste en deux, trie chaque moitié (récursivement), puis fusionne : à chaque niveau de récursion, $n$ éléments sont traités, et il y a $\log_2 n$ niveaux :

$$C_{\text{fusion}}(n) = O(n \log_2 n)$$

**Ce que cela représente.**

- **Données.** $n = 8$ colis à trier.
- **Méthode.** Sélection : $\frac{8 \times 7}{2} = 28$ comparaisons. Fusion : $8 \times \log_2 8 = 8 \times 3 = 24$ comparaisons (ordre de grandeur).
- **Résultat.** Pour $n = 1\,000$ : sélection $\approx 5 \times 10^5$ ; fusion $\approx 10^4$ — 50 fois moins.
- **Interprétation.** Dès que $n$ dépasse quelques dizaines, $n \log n$ l'emporte largement sur $n^2$.

::: demonstration Somme des comparaisons du tri par sélection
**Données.** Une liste de $n$ éléments.

**On cherche.** Le nombre de comparaisons du tri par sélection.

**Raisonnement.** Démonstration directe.
**Étape 1.** Premier passage : on compare le 1ᵉʳ élément aux $n-1$ autres pour trouver le minimum → $n-1$ comparaisons.
**Étape 2.** Deuxième passage : $n-2$ comparaisons, etc., jusqu'à 1.
**Étape 3, somme.** $C(n) = (n-1) + (n-2) + \dots + 1 = \frac{n(n-1)}{2}$.

**Conclusion.** $C(n) = \frac{n(n-1)}{2} = O(n^2)$ (terme dominant $\frac{n^2}{2}$). Analyse d'unités : sans unité (un nombre d'opérations).

**Source.** [Pierre-Alain Fouque, *Design and Analysis of Algorithm*, université de Rennes 1, 2020](https://www.di.ens.fr/~fouque/PolyAlgo.pdf)
:::

## La récurrence du tri fusion

Le tri fusion suit la récurrence $T(n) = 2\,T(n/2) + O(n)$ (deux moitiés + la fusion) :

$$T(n) = 2\,T\!\left(\frac{n}{2}\right) + c\,n \ \text{ donc }\  T(n) = O(n \log_2 n)$$

**Ce que cela représente.**

- **Données.** $T(1) = 0$ (une liste de 1 élément est triée).
- **Méthode.** L'arbre de récursion a $\log_2 n$ niveaux ; chaque niveau coûte $c\,n$ (la fusion de toutes les sous-listes).
- **Résultat.** $T(n) = c\,n \times \log_2 n$.
- **Interprétation.** « Diviser pour régner » : couper en deux divise le travail, et la fusion linéaire donne le $n \log n$.

![Échelle verticale logarithmique : pour n de 1 à 64, O(log n), O(n), O(n log n) et O(n²) ; à n = 64 : 6, 64, 384 et 4096 opérations — la courbe n² s'envole](img/05-complexites.svg)

## La dichotomie : O(log n)

Dans une liste **triée** de $n$ éléments, la recherche dichotomique coupe l'intervalle en deux à chaque étape ([chapitre 8 de 2de](../informatique-seconde/08-algorithmes-recherche-tri-complexite.md)) :

$$C_{\text{dichotomie}}(n) = \lfloor \log_2 n \rfloor + 1 = O(\log n)$$

En Python, le module `bisect` fournit cette recherche : `bisect.bisect_left(liste_triee, x)` renvoie la position d'insertion de $x$.

| Symbole | Signification | Exemple atelier |
|---|---|---|
| $n$ | nombre d'éléments (colis) | 1 000 colis à trier |
| $O(g(n))$ | coût dominé par $g(n)$ quand $n$ grand | $O(n \log n)$ pour `sorted` |
| $\log_2 n$ | nombre de coupures en deux | $\log_2 1024 = 10$ |
| $C(n)$ | nombre de comparaisons | $\frac{n(n-1)}{2}$ en sélection |
| `bisect_left(l, x)` | position de $x$ dans la liste triée $l$ | chercher la masse 22 kg |

## Le regard du Système international

Les grandeurs de ce chapitre se lisent en unités du SI (BIPM, [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units)) : 7 unités de base. Le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol), la candela (cd).

Ici, les nombres de comparaisons $C(n)$ sont **sans unité** ; seuls les temps de tri mesurés au chronomètre se convertissent en secondes : $1\,\text{ms} = 10^{-3}\,\text{s}$.

**Le tri tient-il la cadence du convoyeur ?** Le tri par insertion de $n = 1\,000$ colis est chronométré à $450\,\text{ms}$ sur le PC de supervision de la cellule. La cadence du convoyeur est d'un colis toutes les $0{,}5\,\text{s}$. On convertit **avant** de comparer :

$$450\,\text{ms} = 450 \times 10^{-3}\,\text{s} = 0{,}450\,\text{s} < 0{,}500\,\text{s} \;✓$$

Vérification : $0{,}450\,\text{s} \times 1000 = 450\,\text{ms}$ ✓ — le tri tient bien la cadence.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $C_{\text{sélection}}(n) = \frac{n(n-1)}{2} = O(n^2)$ | sans unité (comparaisons) | $(n-1) + (n-2) + \dots + 1 = \frac{n(n-1)}{2}$ ✓ |
| $C_{\text{fusion}}(n) = O(n \log_2 n)$ | sans unité | $n$ éléments par niveau × $\log_2 n$ niveaux ✓ |
| $T(n) = 2\,T(n/2) + c\,n \ \text{ donc }\  O(n \log_2 n)$ | sans unité (opérations) | à chaque niveau, les moitiés totalisent $n$ éléments ✓ |
| $C_{\text{dichotomie}}(n) = \lfloor \log_2 n \rfloor + 1 = O(\log n)$ | sans unité | $\log_2 1024 = 10$ → 11 comparaisons ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : $450\,\text{ms} < 0{,}5$ n'a pas de sens sans conversion. Une donnée qui arrive dans une autre unité (ms, h, mm…) se convertit dans l'unité de la formule **avant** tout calcul — jamais après.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : dichotomie<br/>O(log n), tris O(n²)"] --> B["1re : tri fusion<br/>O(n log n) (ch. 5)"]
    B --> C["1re : tri rapide<br/>(ch. 5)"]
    C --> D["1re : gloutons<br/>(ch. 6)"]
    B --> E["1re : graphes, Dijkstra<br/>(ch. 7)"]
    D --> E
```

[En 2de](../informatique-seconde/08-algorithmes-recherche-tri-complexite.md), la dichotomie cherchait en $O(\log n)$ dans une liste triée, et les tris vus étaient en $O(n^2)$. Ce chapitre donne les tris efficaces en $O(n \log n)$ (fusion, rapide, `sorted`), qui rendent le tri de grandes tables (les colis de la cellule de palettisation) instantané. [Le chapitre 6](06-algorithmes-gloutons.md) changera de point de vue : non plus trier, mais choisir localement le meilleur choix à chaque étape. [Le chapitre 7](07-graphes-parcours-dijkstra.md) appliquera ces idées aux graphes (plus courts chemins avec Dijkstra).

# Exemple travaillé

**Trier par masse décroissante les 8 colis d'une palette de la cellule, et comparer le nombre de comparaisons du tri par sélection et du tri `sorted`.** Masses (en kg) : $[18, 22, 19, 24, 18, 21, 20, 23]$.

**Étape 1, écrire le tri par sélection avec compteur.**

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

masses = [18, 22, 19, 24, 18, 21, 20, 23]
n = len(masses)

# tri par sélection décroissant, avec compteur de comparaisons
liste = list(masses)
comp = 0
for i in range(n - 1):
    imax = i
    for j in range(i + 1, n):
        comp += 1
        if liste[j] > liste[imax]:
            imax = j
    liste[i], liste[imax] = liste[imax], liste[i]
print("tri par sélection :", liste)
print("comparaisons :", comp, "= n(n-1)/2 =", n * (n - 1) // 2)

# tri Python (Timsort, O(n log n))
triee = sorted(masses, reverse=True)
print("sorted (Timsort) :", triee)
print("même résultat :", liste == triee)
```

**Étape 2, lire le résultat.** Les deux tris donnent $[24, 23, 22, 21, 20, 19, 18, 18]$ kg. Le tri par sélection a fait $\frac{8 \times 7}{2} = 28$ comparaisons, exactement la formule.

**Étape 3, comparer les coûts théoriques pour n = 1000.**

```python run
import math

def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

n = 1000
print("n =", n)
print("sélection : n(n-1)/2 =", fr(n * (n - 1) / 2, 0), "comparaisons ~ O(n²)")
print("fusion/sorted : n log2 n =", fr(n * math.log2(n), 0),
      "comparaisons ~ O(n log n)")
print("dichotomie : log2 n =", fr(math.log2(n), 1), "comparaisons ~ O(log n)")
ratio = (n * (n - 1) / 2) / (n * math.log2(n))
print("rapport des deux nombres =", fr(ratio, 1))
```

**Étape 4, interpréter.** Pour 1 000 colis : ~500 000 comparaisons en sélection contre ~10 000 en fusion — le tri efficace est 50 fois moins cher. C'est pourquoi `sorted` (Timsort, $O(n \log n)$) est le tri à utiliser en pratique.

![Les 8 masses triées par ordre décroissant : 24, 23, 22, 21, 20, 19, 18, 18 kg ; le tri par sélection a fait 28 comparaisons = 8×7/2, le tri fusion environ 8 log₂ 8 = 24](img/05-exemple-tri.svg)

**Sur le schéma.**

- **Lecture.** La barre la plus longue (haut) vaut 24 kg, la plus courte 18 kg ; deux colis à 18 kg (ex æquo en bas) ✓.
- **Vérification.** 24 > 23 > 22 > 21 > 20 > 19 > 18 = 18 : l'ordre décroissant est respecté ✓ ; somme = 165 kg, identique avant et après tri ✓.
- **Interprétation.** Sur la palette, on posera d'abord le colis de 24 kg (en bas), puis 23 kg, etc. : la palette est stable, les lourds en dessous.

**Étape 5, mesurer le temps réel.** Avec `datetime` (module autorisé), on mesure la durée de `sorted` sur 100 000 masses. La durée affichée varie d'une exécution à l'autre, seuls le nombre d'éléments et les extrêmes sont fixes :

```python run
import datetime
import random

random.seed(1)
masses = [random.randint(5, 40) for _ in range(100000)]
t0 = datetime.datetime.now()
triee = sorted(masses, reverse=True)
t1 = datetime.datetime.now()
duree_ms = (t1 - t0).total_seconds() * 1000
print("100 000 colis triés en moins de 10 s :", duree_ms < 10000,
      "(la durée exacte varie à chaque exécution)")
print("premier =", triee[0], "kg ; dernier =", triee[-1], "kg ; n =",
      len(triee))
```

# Pièges classiques

> **Piège classique** : croire que « plus rapide sur petite liste » veut dire « meilleur algorithme ». Le tri par insertion est très bon sur quelques dizaines d'éléments, et Timsort l'emploie d'ailleurs sur de petits morceaux, mais en $O(n^2)$ il perd dès que $n$ grandit. **Détection** : comparer les complexités en grand O, pas un seul chronométrage.

> **Piège n°2** : oublier que le tri rapide a un pire cas en $O(n^2)$. Si le pivot est toujours le plus petit élément (liste déjà triée et pivot = premier), chaque partition ne retire qu'un élément. **Détection** : choisir le pivot au hasard (avec graine) ou médian ; en pratique, `sorted` (Timsort) évite ce piège.

> **Piège n°3** : rechercher dans une liste NON triée avec la dichotomie. `bisect` exige une liste triée ; sinon le résultat est faux sans erreur. **Détection** : trier d'abord (`sorted`), puis chercher — ou utiliser la recherche séquentielle en $O(n)$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Tri par sélection

**Difficulté : 1/5**

Trier par sélection (croissant) la liste `[5, 3, 8, 1]`, en comptant les comparaisons. Résultat et nombre de comparaisons ?

**Solution**

Passages : min de [5,3,8,1] = 1 → [1,3,8,5] (3 comparaisons). Min de [3,8,5] = 3 → [1,3,8,5] (2) ; min de [8,5] = 5 → [1,3,5,8] (1). Total 6 = 4×3/2 ✓.

```python run
def tri_selection(liste):
    l = list(liste)
    comp = 0
    for i in range(len(l) - 1):
        imin = i
        for j in range(i + 1, len(l)):
            comp += 1
            if l[j] < l[imin]:
                imin = j
        l[i], l[imin] = l[imin], l[i]
    return l, comp

res, comp = tri_selection([5, 3, 8, 1])
print("tri par sélection :", res, "en", comp, "comparaisons (= 4*3/2 =",
      4 * 3 // 2, ")")
```

::: demonstration
**Données.** Une liste de $n = 4$ éléments.

**On cherche.** Le résultat du tri par sélection et son coût.

**Raisonnement.** Démonstration directe : à chaque passage $i$, on cherche le minimum du reste (pass $i$ : $n-1-i$ comparaisons).

**Conclusion.** Résultat $[1, 3, 5, 8]$ ; coût $\sum_{i=0}^{n-2}(n-1-i) = \frac{n(n-1)}{2} = 6 = O(n^2)$. Analyse d'unités : sans unité.

**Source.** [Pierre-Alain Fouque, *Design and Analysis of Algorithm*, université de Rennes 1, 2020](https://www.di.ens.fr/~fouque/PolyAlgo.pdf)
:::

## Exercice 2 — Tri par insertion

**Difficulté : 2/5**

Trier par insertion la liste `[5, 3, 8, 1]`. Principe : on insère chaque élément à sa place dans la partie déjà triée. Combien de comparaisons dans le pire cas (liste inversée) pour $n$ éléments ?

**Solution**

Insertion : on part de [5] ; 3 s'insère avant 5 → [3,5] ; 8 après → [3,5,8] ; 1 avant tout → [1,3,5,8]. Pire cas (liste inversée) : $\frac{n(n-1)}{2}$ comparaisons, soit $O(n^2)$.

```python run
def tri_insertion(liste):
    l = list(liste)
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

res, comp = tri_insertion([5, 3, 8, 1])
print("tri par insertion :", res, "en", comp, "comparaisons")
res2, comp2 = tri_insertion([8, 5, 3, 1])
print("pire cas [8, 5, 3, 1] :", res2, "en", comp2, "comparaisons (= 4*3/2 =",
      4 * 3 // 2, ")")
```

::: demonstration
**Données.** Une liste de $n$ éléments en ordre inverse.

**On cherche.** Le nombre de comparaisons du tri par insertion.

**Raisonnement.** Démonstration directe : le $i$-ème élément doit traverser les $i-1$ précédents (pire cas), donc $\sum_{i=1}^{n-1} i = \frac{n(n-1)}{2}$.

**Conclusion.** Pire cas en $O(n^2)$ ; meilleur cas (liste déjà triée) en $O(n)$. Analyse d'unités : sans unité.

**Source.** [Pierre-Alain Fouque, *Design and Analysis of Algorithm*, université de Rennes 1, 2020](https://www.di.ens.fr/~fouque/PolyAlgo.pdf)
:::

## Exercice 3 — Dichotomie avec bisect

**Difficulté : 3/5**

Dans la liste triée des masses `[18, 18, 19, 20, 21, 22, 23, 24]` (kg), utiliser `bisect.bisect_left` pour trouver la position d'insertion de 22 kg. Combien de comparaisons fait la dichotomie pour $n = 8$ ? Rappeler la formule $\lfloor \log_2 n \rfloor + 1$.

**Solution**

`bisect_left(liste, 22)` renvoie 5 (22 s'insère à l'index 5, avant le 22 existant). Dichotomie : $\lfloor \log_2 8 \rfloor + 1 = 3 + 1 = 4$ comparaisons au plus.

```python run
import bisect
import math

masses = [18, 18, 19, 20, 21, 22, 23, 24]
pos = bisect.bisect_left(masses, 22)
print("position de 22 kg dans", masses, ": index", pos)
print("dichotomie pour n = 8 : au plus floor(log2 8) + 1 =",
      math.floor(math.log2(8)) + 1, "comparaisons")
```

::: demonstration
**Données.** Une liste triée de $n$ éléments, une valeur $x$.

**On cherche.** Le nombre de comparaisons de la dichotomie.

**Raisonnement.** Démonstration directe : chaque étape compare $x$ au milieu et garde une moitié ; après $k$ étapes, il reste $\lceil n / 2^k \rceil$ éléments.
**Étape 2.** On s'arrête quand il reste 1 élément : $n / 2^k \leq 1 \ \text{ équivaut à }\  k \geq \log_2 n$.

**Conclusion.** $k = \lfloor \log_2 n \rfloor + 1 = O(\log n)$ comparaisons. Analyse d'unités : sans unité.

**Source.** [Pierre-Alain Fouque, *Design and Analysis of Algorithm*, université de Rennes 1, 2020](https://www.di.ens.fr/~fouque/PolyAlgo.pdf)
:::

## Exercice 4 — Tri fusion

**Difficulté : 3/5**

Implémenter le tri fusion (diviser, trier chaque moitié, fusionner) sur `[38, 27, 43, 3, 9, 82, 10]`. Quelle est sa complexité ? Pourquoi dit-on « diviser pour régner » ?

**Solution**

```python run
def fusion(a, b):
    i = j = 0
    res = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            res.append(a[i])
            i += 1
        else:
            res.append(b[j])
            j += 1
    res.extend(a[i:])
    res.extend(b[j:])
    return res

def tri_fusion(liste):
    n = len(liste)
    if n <= 1:
        return liste
    milieu = n // 2
    return fusion(tri_fusion(liste[:milieu]), tri_fusion(liste[milieu:]))

donnees = [38, 27, 43, 3, 9, 82, 10]
print("tri fusion :", tri_fusion(donnees))
print("complexite : O(n log n) — log2(7) niveaux de coupe environ")
```

Résultat : `[3, 9, 10, 27, 38, 43, 82]`. Complexité $O(n \log n)$ à chaque niveau (la fusion est linéaire).

::: demonstration
**Données.** Une liste de $n$ éléments.

**On cherche.** La complexité du tri fusion.

**Raisonnement.** Démonstration par récurrence : $T(n) = 2T(n/2) + cn$.
**Étape 1.** L'arbre de récursion a $\log_2 n$ niveaux.
**Étape 2.** Chaque niveau fusionne au total $n$ éléments (coût $cn$).

**Conclusion.** $T(n) = cn \log_2 n = O(n \log n)$. Analyse d'unités : sans unité.

**Source.** [Pierre-Alain Fouque, *Design and Analysis of Algorithm*, université de Rennes 1, 2020](https://www.di.ens.fr/~fouque/PolyAlgo.pdf)
:::

## Exercice 5 — n² contre n log n, mesurés

**Difficulté : 4/5**

Pour $n = 10, 100, 1000, 10000$, calculer $\frac{n(n-1)}{2}$ (sélection) et $n \log_2 n$ (fusion). Puis mesurer le temps réel de `sorted` sur 100 000 entiers avec `datetime`, et de la recherche séquentielle du maximum (boucle) pour comparer.

**Solution**

```python run
import datetime
import math
import random

def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

print("n | n(n-1)/2 (O(n²)) | n log2 n (O(n log n)) | rapport")
for n in (10, 100, 1000, 10000):
    c2 = n * (n - 1) / 2
    cnl = n * math.log2(n)
    print(n, "|", fr(c2, 0), "|", fr(cnl, 0), "| x", fr(c2 / cnl, 1))

random.seed(1)
donnees = [random.randint(0, 100000) for _ in range(100000)]
t0 = datetime.datetime.now()
triee = sorted(donnees)
t1 = datetime.datetime.now()
duree_trie = (t1 - t0).total_seconds() * 1000
print("sorted(100 000) termine en moins de 10 s :", duree_trie < 10000)
print("premier =", triee[0], "; dernier =", triee[-1])

t0 = datetime.datetime.now()
le_max = max(donnees)
t1 = datetime.datetime.now()
duree_max = (t1 - t0).total_seconds() * 1000
print("max par boucle (O(n)) :", le_max, "; termine en moins de 1 s :",
      duree_max < 1000)
```

Le rapport des deux nombres vaut environ 1{,}4 pour $n = 10$ et environ 376 pour $n = 10\,000$ : le $O(n^2)$ explose.

::: demonstration
**Données.** $n$ éléments.

**On cherche.** Le rapport $\frac{n^2}{n \log_2 n}$.

**Raisonnement.** Démonstration directe : $\frac{n^2}{n \log_2 n} = \frac{n}{\log_2 n} \xrightarrow[n \to \infty]{} \infty$.

**Conclusion.** Quand $n$ grandit, $n^2$ domine $n \log n$ : aucun facteur constant ne peut compenser. Analyse d'unités : sans unité.

**Source.** [Pierre-Alain Fouque, *Design and Analysis of Algorithm*, université de Rennes 1, 2020](https://www.di.ens.fr/~fouque/PolyAlgo.pdf)
:::

## Exercice 6 — Tri rapide

**Difficulté : 4/5**

Implémenter le tri rapide (quicksort) : choisir un pivot, partitionner (plus petits à gauche, plus grands à droite), trier récursivement. Le tester sur `[10, 7, 8, 9, 1, 5]`. Montrer que le pire cas (pivot = dernier élément, liste déjà triée) donne $O(n^2)$.

**Solution**

```python run
def quicksort(liste, comp):
    if len(liste) <= 1:
        return liste
    pivot = liste[-1]
    petits = [x for x in liste[:-1] if x <= pivot]
    grands = [x for x in liste[:-1] if x > pivot]
    comp[0] += len(liste) - 1
    return quicksort(petits, comp) + [pivot] + quicksort(grands, comp)

comp = [0]
res = quicksort([10, 7, 8, 9, 1, 5], comp)
print("quicksort [10, 7, 8, 9, 1, 5] =", res, "en", comp[0], "comparaisons")

# pire cas : liste déjà triée, pivot = dernier élément (le plus grand)
comp2 = [0]
res2 = quicksort(list(range(1, 9)), comp2)
print("pire cas (triée, pivot dernier) :", res2, "en", comp2[0],
      "comparaisons = 7+6+...+1 =", 8 * 7 // 2)
```

Pire cas : chaque partition ne retire que le pivot → $\frac{n(n-1)}{2} = O(n^2)$ comparaisons.

::: demonstration
**Données.** Une liste de $n$ éléments, pivot $p$.

**On cherche.** La récurrence du quicksort.

**Raisonnement.** Démonstration directe.
**Étape 1.** Moyenne : le pivot partage en deux moitiés égales → $T(n) = 2T(n/2) + O(n)$ → $O(n \log n)$.
**Étape 2.** Pire cas : pivot extrême → $T(n) = T(n-1) + O(n)$ → $T(n) = \frac{n(n-1)}{2} = O(n^2)$.

**Conclusion.** Quicksort : $O(n \log n)$ en moyenne, $O(n^2)$ au pire (pivot mal choisi). Analyse d'unités : sans unité.

**Source.** [Pierre-Alain Fouque, *Design and Analysis of Algorithm*, université de Rennes 1, 2020](https://www.di.ens.fr/~fouque/PolyAlgo.pdf)
:::

## Exercice 7 — Charger la palette de la cellule : les lourds en bas (exercice pivot : tri)

**Difficulté : 5/5**

La cellule de palettisation doit charger une palette de 8 colis de manière stable : **les plus lourds en bas**. Les masses (kg) mesurées par l'automate M221 : `[18, 22, 19, 24, 18, 21, 20, 23]`. Le convoyeur amène les colis dans cet ordre.

![Chargement de la palette : 1. le convoyeur amène les 8 colis dans l'ordre mesuré (18, 22, 19, 24, 18, 21, 20, 23 kg). 2. on trie par masse décroissante (sorted, O(n log n)). 3. on pose d'abord le plus lourd (24 kg) en bas de la palette, puis 23, 22, …, 18 kg en haut](img/05-pivot-palette.svg)

1. Trier les masses par ordre décroissant avec `sorted(..., reverse=True)` et afficher la liste triée.
2. Vérifier la stabilité du chargement : la somme des masses doit être conservée (165 kg) et le max en premier.
3. Mesurer le temps de `sorted` sur 1 000 000 de masses aléatoires (graine fixée) avec `datetime`. Comparer avec le tri par sélection sur 1 000 masses seulement, car il est trop lent sur 1 000 000.

**Rappel.** [Le chapitre 4](04-structures-donnees-piles-files-arbres.md) a posé la file du convoyeur (FIFO) ; ici on ajoute le tri avant chargement. La complexité du tri par sélection ($O(n^2)$) et celle de `sorted` ($O(n \log n)$) ont été démontrées dans « Les formules » ; en 2de, [le chapitre 8](../informatique-seconde/08-algorithmes-recherche-tri-complexite.md) avait vu la dichotomie en $O(\log n)$.

**Solution**

1–3. Le programme :

```python run
import datetime
import random

def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

masses = [18, 22, 19, 24, 18, 21, 20, 23]
triee = sorted(masses, reverse=True)
print("ordre de chargement (du bas vers le haut) :", triee, "kg")
print("somme conservée :", sum(triee), "kg =", sum(masses),
      "kg ; max en premier :", triee[0] == max(masses))

# mesure : sorted sur 1 000 000 (O(n log n)) — on affiche un booleen, pas la duree (elle varie)
random.seed(1)
grosses = [random.randint(5, 40) for _ in range(1000000)]
t0 = datetime.datetime.now()
triees = sorted(grosses, reverse=True)
t1 = datetime.datetime.now()
duree_sorted = (t1 - t0).total_seconds()
print("sorted(1 000 000) termine en moins de 10 s :", duree_sorted < 10)
print("plus lourd :", triees[0], "kg ; plus léger :", triees[-1], "kg")

# mesure : tri par sélection sur 1 000 (O(n²)) — trop lent au-delà
petites = grosses[:1000]
t0 = datetime.datetime.now()
for i in range(len(petites) - 1):
    imax = i
    for j in range(i + 1, len(petites)):
        if petites[j] > petites[imax]:
            imax = j
    petites[i], petites[imax] = petites[imax], petites[i]
t1 = datetime.datetime.now()
duree_sel = (t1 - t0).total_seconds()
print("sélection(1 000) termine en moins de 1 s :", duree_sel < 1)
print("comparaisons sélection(1 000) =", 1000 * 999 // 2,
      "; extrapolé à 1 000 000 (x 10^6 en n²) :", 1000 * 999 // 2 * 10**6,
      "comparaisons")
```

**Interprétation.** `sorted` trie 1 000 000 de colis en quelques centaines de millisecondes. Le tri par sélection sur 1 000 éléments seul prend déjà quelques dizaines de millisecondes, et son coût en $n^2$ le rend inutilisable à grande échelle.

::: demonstration
**Données.** $n = 8$ masses, puis mesures à $n = 10^6$.

**On cherche.** L'ordre de chargement et le coût du tri.

**Raisonnement.** Démonstration directe.
**Étape 1.** `sorted(masses, reverse=True)` donne $[24, 23, 22, 21, 20, 19, 18, 18]$ ; la somme 165 kg est conservée (le tri permute, ne modifie pas).
**Étape 2.** Le chargement pose d'abord 24 kg (bas de palette), puis les autres par ordre décroissant : la palette est stable (centre de gravité bas).
**Étape 3.** Coût : `sorted` en $O(n \log n)$ (~$2 \times 10^7$ opérations pour $10^6$) ; sélection en $O(n^2)$ (~$5 \times 10^{11}$) — inutilisable.

**Conclusion.** Ordre de chargement : 24, 23, 22, 21, 20, 19, 18, 18 kg (du bas vers le haut) ; `sorted` est le bon outil. Analyse d'unités : masses en kg, temps en ms.

**Source.** [Pierre-Alain Fouque, *Design and Analysis of Algorithm*, université de Rennes 1, 2020](https://www.di.ens.fr/~fouque/PolyAlgo.pdf)
:::

**Trier avant de charger, c'est choisir le bon algorithme : en O(n log n), un million de colis se trient en quelques dixièmes de seconde.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Combien de comparaisons fait le tri par sélection sur 10 éléments ?
2. Un tri en $O(n^2)$ prend 1 s pour 1 000 éléments. Combien pour 2 000 ?
3. Quel est le coût du tri fusion ?
4. Quand le tri rapide devient-il lent ?
5. Quelle condition la dichotomie exige-t-elle ?

**Solution**

1. $10 \times 9 / 2 = 45$. À revoir : [Le nombre de comparaisons des tris](#le-nombre-de-comparaisons-des-tris).
2. Environ 4 s. À revoir : [La notation grand O](#la-notation-grand-o).
3. $O(n \log n)$, dans tous les cas. À revoir : [La récurrence du tri fusion](#la-recurrence-du-tri-fusion).
4. Quand le pivot est toujours le plus petit ou le plus grand. À revoir : [Pièges classiques](#pieges-classiques).
5. Une liste triée. À revoir : [Exercice 3 — Dichotomie avec bisect](#exercice-3-dichotomie-avec-bisect).

## L'essentiel

- Tri par sélection et insertion : $O(n^2)$ comparaisons, simples mais lents :
  - $\boldsymbol{C_{\text{sélection}}(n) = \dfrac{n(n-1)}{2} = O(n^2)}$
- Tri fusion et tri rapide : $O(n \log n)$ en moyenne (rapide : $O(n^2)$ au pire cas) ; `sorted` (Timsort) en $O(n \log n)$ :
  - $\boldsymbol{T(n) = 2\,T(n/2) + cn \ \text{ donc }\  O(n \log_2 n)}$
- Recherche dichotomique dans une liste triée (module `bisect`) :
  - $\boldsymbol{C_{\text{dichotomie}}(n) = \lfloor \log_2 n \rfloor + 1 = O(\log n)}$
- Notation : $f(n) = O(g(n))$ garde le terme dominant ; comparer $n^2$ et $n \log n$ : $\frac{n^2}{n\log_2 n} = \frac{n}{\log_2 n} \to \infty$ :
  - $\boldsymbol{\dfrac{n^2}{n \log_2 n} = \dfrac{n}{\log_2 n} \xrightarrow[n \to \infty]{} \infty}$
- Toujours préférer `sorted` (ou `list.sort`) à un tri maison en $O(n^2)$ dès que $n$ dépasse ~100.
- Image mentale : la courbe $n^2$ s'envole, la courbe $n \log n$ reste sage.
- En atelier GMP : trier les colis par masse décroissante pour charger la palette (lourds en bas, centre de gravité bas).

# Récapitulatif / antisèche

| Ce que je veux faire | Algorithme / code | Complexité | Section |
|---|---|---|---|
| Trier une petite liste simple | tri par sélection / insertion | $O(n^2)$ | Exercices 1–2 |
| Chercher dans une liste triée | `bisect.bisect_left` | $O(\log n)$ | Exercice 3 |
| Trier efficacement | `sorted(liste)` (Timsort) | $O(n \log n)$ | Exemple travaillé |
| Diviser pour régner | tri fusion récursif | $O(n \log n)$ | Exercice 4 |
| Comparer les coûts | $\frac{n(n-1)}{2}$ vs $n \log_2 n$ | — | Exercice 5 |
| Partitionner autour d'un pivot | quicksort | $O(n \log n)$ moy., $O(n^2)$ pire | Exercice 6 |
| Charger une palette stable | tri décroissant des masses | $O(n \log n)$ | Exercice 7 (pivot) |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de première générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SP1-MEN-22-1-2019/26/8/spe633_annexe_1063268.pdf) : tris par sélection et par insertion, dichotomie.
- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/93/3/spe247_annexe_1158933.pdf) : méthode « diviser pour régner ».
- [Pierre-Alain Fouque, *Design and Analysis of Algorithm*, université de Rennes 1, 2020](https://www.di.ens.fr/~fouque/PolyAlgo.pdf) : tri fusion, tri rapide et récurrences.
- [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf) : algorithmes de tri.
- [Fondation Python, *Guide pour le tri*, en français](https://docs.python.org/fr/3/howto/sorting.html) : tri en Python.
- [Fondation Python, module *bisect*, en français](https://docs.python.org/fr/3/library/bisect.html) : recherche dans une liste triée.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — complexité O(n²) O(n log n) O(log n) expliquée, première NSI](https://www.youtube.com/results?search_query=complexite+O(n%C2%B2)+O(n+log+n)+O(log+n)+expliquee+NSI)
- [YouTube — tri fusion et tri rapide en Python, première NSI](https://www.youtube.com/results?search_query=tri+fusion+tri+rapide+Python+cours+NSI+premiere)
