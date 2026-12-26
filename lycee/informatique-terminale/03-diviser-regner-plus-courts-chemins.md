---
id: Timmy-INF-TLE-DREG-001
titre: Diviser pour régner, plus courts chemins (Dijkstra, Bellman-Ford, Floyd-Warshall)
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, nsi, diviser pour régner, tri fusion, Dijkstra, Bellman-Ford, Floyd-Warshall, plus courts chemins, tas]
ordre: 3
resume: La méthode « diviser pour régner » coupe un problème en deux moitiés, résout chaque moitié, puis combine (tri fusion, O(n log n)). Sur un graphe pondéré, les plus courts chemins se calculent avec Dijkstra (poids positifs, tas), Bellman-Ford (poids quelconques) ou Floyd-Warshall (tous sommets vers tous) ; dans la cellule de palettisation, on trouve le chemin C1 → C2 → P → S = 17 m.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [arbres et graphes, parcours](02-arbres-graphes.md) · [graphes et Dijkstra en 1re](../informatique-premiere/07-graphes-parcours-dijkstra.md) · **Sert à** : [calcul distribué et big data](08-calcul-distribue-big-data.md)

> **Programme officiel** · Programme de numérique et sciences informatiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · rubriques « Algorithmique » (méthode « diviser pour régner », tri fusion) et « Architectures matérielles, systèmes d'exploitation et réseaux » (lien entre le routage et la recherche de chemin dans un graphe)

> **Au-delà du programme** · les algorithmes de Dijkstra, de Bellman-Ford et de Floyd-Warshall sont ceux des réseaux et du transport. Leur preuve et leur programmation vont plus loin que ce programme.

**À la fin de ce cours, vous saurez :**

- programmer le tri fusion et compter ses comparaisons (exercice 1) ;
- reconnaître la méthode « diviser pour régner » (exercice 2) ;
- dérouler Dijkstra à la main (exercice 3) ;
- choisir entre trois algorithmes de plus court chemin (exercices 4 et 5) ;
- recalculer un trajet après une panne (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Diviser, régner, combiner

La méthode **diviser pour régner** (« divide and conquer ») résout un problème en trois temps. **Diviser** : couper le problème en sous-problèmes indépendants, souvent deux moitiés. **Régner** : résoudre chaque sous-problème, par récursivité ou directement s'il est petit. **Combiner** : assembler les solutions partielles.

Le tri fusion en est l'exemple canonique : couper la liste en deux, trier chaque moitié, puis fusionner les deux moitiés triées.

![Tri fusion de 8 masses : division récursive en deux moitiés sur 3 niveaux (hauteur log2 8), puis fusion de retour ; 17 comparaisons pour n = 8, complexité O(n log n)](img/03-diviser-regner.svg)

## Un graphe pondéré pour les convoyeurs de l'atelier

Dans la cellule de palettisation, chaque convoyeur entre deux postes a une longueur en mètres. Depuis C1 : 6 m vers C2 et 8 m vers R. Depuis C2 : 3 m vers R et 4 m vers P. Enfin, R–P mesure 5 m et P–S mesure 7 m.

On obtient un **graphe pondéré** : chaque arête porte un poids (ici une distance en m). Le **plus court chemin** entre deux postes est le chemin dont la somme des poids est minimale.

::: facile
Un problème se coupe en 2 moitiés.

On trie chaque moitié à part.

On fusionne les 2 moitiés triées.

Sur le graphe, on cherche le chemin le plus court.
:::

## Trois algorithmes de plus courts chemins

- **Dijkstra** : depuis un sommet de départ, on traite toujours le sommet non fixé de plus petite distance provisoire, grâce à un **tas** (structure de file de priorité, vue avec `heapq`). Poids positifs seulement ; complexité $O((n+m)\log n)$.
- **Bellman-Ford** : on relâche toutes les arêtes $n-1$ fois ; accepte les poids négatifs et détecte les cycles de poids négatif ; complexité $O(n \times m)$.
- **Floyd-Warshall** : on fait passer tous les sommets intermédiaires $k$ un par un ; donne la matrice des distances entre **tous** les couples de sommets ; complexité $O(n^3)$.

```mermaid
flowchart TB
    A["graphe pondéré<br/>n sommets, m arêtes"] --> B{"poids tous positifs ?"}
    B -- "oui, un départ" --> C["Dijkstra<br/>O((n+m) log n)"]
    B -- "non, un départ" --> D["Bellman-Ford<br/>O(n m)"]
    A --> E["tous vers tous"]
    E --> F["Floyd-Warshall<br/>O(n³)"]
```

::: facile
Dijkstra part d'un seul poste.
Il traite toujours le poste le plus proche.
Bellman-Ford accepte des nombres négatifs.
Floyd-Warshall calcule toutes les distances à la fois.
:::

> **À retenir** : diviser pour régner donne des algorithmes en $O(n \log n)$ (tri fusion) quand le combine coûte $O(n)$. Sur un graphe pondéré, Dijkstra (tas, poids ≥ 0), Bellman-Ford (poids quelconques) et Floyd-Warshall (tous couples) calculent les plus courts chemins.

# Les formules

## La récurrence du diviser pour régner

Si un algorithme divise un problème de taille $n$ en $a$ sous-problèmes de taille $n/b$, avec un combine en $O(n^d)$, sa complexité vérifie :

$$T(n) = a\,T\!\left(\frac{n}{b}\right) + O(n^d)$$

Pour le tri fusion ($a = 2$, $b = 2$, $d = 1$) :

$$T(n) = 2\,T\!\left(\frac{n}{2}\right) + O(n) \quad \ \text{ donc }\  \quad T(n) = O(n \log_2 n)$$

**Ce que cela représente.**

- **Données.** Une liste de $n = 8$ masses à trier.
- **Méthode.** On coupe en deux moitiés (2 appels sur $n/2$), on fusionne en parcourant les deux moitiés ($O(n)$).
- **Résultat.** 17 comparaisons pour ces 8 masses, contre $8 \times 7 / 2 = 28$ pour un tri par sélection ; la hauteur de récursion vaut $\log_2 8 = 3$.
- **Interprétation.** Chaque niveau de l'arbre de récursion coûte $O(n)$ au total, et il y a $\log_2 n$ niveaux : d'où le $n \log n$.

::: demonstration Complexité du tri fusion
**Données.** $T(n) = 2\,T(n/2) + O(n)$, $T(1) = O(1)$.

**On cherche.** $T(n)$.

**Raisonnement.** Démonstration par récurrence (déploiement de l'arbre de récursion).
**Étape 1, arbre de récursion.** Niveau $k$ : $2^k$ appels sur des problèmes de taille $n/2^k$, chacun combiné en $O(n/2^k)$ : le niveau coûte $O(n)$ au total.
**Étape 2, nombre de niveaux.** Jusqu'aux feuilles ($n/2^k = 1$) : $k = \log_2 n$ niveaux.

**Conclusion.** $T(n) = O(n) \times \log_2 n = O(n \log n)$. Analyse d'unités : sans unité (un nombre d'opérations).

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Shortest Paths », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/08-sssp.pdf)
:::

## Dijkstra : la relation de relâchement

Notons $d(s)$ la distance provisoire de $s$ au départ. Quand on traite un sommet $u$ fixé, on **relâche** chaque arête $(u, v)$ de poids $w$ :

$$d(v) \leftarrow \min\big(d(v),\; d(u) + w\big)$$

**Ce que cela représente.**

- **Données.** Le graphe de l'atelier, départ C1.
- **Méthode.** Tas des distances provisoires ; on extrait le minimum, on fixe $d$, on relâche ses voisins.
- **Résultat.** $d(C2) = 6$, $d(R) = 8$, $d(P) = 10$, $d(S) = 17$ m ; chemin C1 → C2 → P → S.
- **Interprétation.** À la fin, $d(v)$ est la longueur du plus court chemin de la source à $v$ (poids positifs).

![Graphe pondéré de l'atelier avec Dijkstra depuis C1 : distances C2 = 6, R = 8, P = 10, S = 17 m ; plus court chemin C1 → C2 → P → S = 6 + 4 + 7 = 17 m tracé en vert](img/03-dijkstra.svg)

::: demonstration Correction de Dijkstra (poids positifs)
**Données.** Un graphe pondéré à poids positifs, une source $s$.

**On cherche.** Montrer qu'à la fixation d'un sommet $u$, $d(u)$ est définitive.

**Raisonnement.** Démonstration par l'absurde.
**Étape 1, hypothèse.** Soit $u$ le premier sommet fixé avec une distance $d(u)$ trop grande. Un chemin plus court vers $u$ existe donc. Notons $x$ le premier sommet non encore fixé de ce chemin.
**Étape 2, contradiction.** Le sommet placé avant $x$ est fixé et correct, donc $d(x)$ est déjà exacte. Les poids sont positifs, donc $d(x)$ ne dépasse pas la longueur de ce chemin, qui est inférieure à $d(u)$. Le tas aurait alors extrait $x$ avant $u$ : c'est contradictoire.

**Conclusion.** Tout sommet fixé a sa distance définitive : l'algorithme est correct. Analyse d'unités : $d$ en m ici, sans unité en général.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Shortest Paths », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/08-sssp.pdf)
:::

## Bellman-Ford et Floyd-Warshall

Bellman-Ford relâche **toutes** les arêtes, $n-1$ fois de suite : après $k$ tours, $d(v)$ vaut le plus court chemin utilisant au plus $k$ arêtes. Floyd-Warshall pose $d_{ij}^{(k)}$ = plus court chemin de $i$ à $j$ dont les sommets intermédiaires sont parmi $\{1, \dots, k\}$ :

$$d_{ij}^{(k)} = \min\Big(d_{ij}^{(k-1)},\; d_{ik}^{(k-1)} + d_{kj}^{(k-1)}\Big)$$

**Ce que cela représente.**

- **Données.** Le graphe de l'atelier ($n = 5$, $m = 6$).
- **Résultat.** Les trois algorithmes donnent $d(C1, S) = 17$ m, $d(C1, P) = 10$ m, $d(R, S) = 12$ m.
- **Interprétation.** Bellman-Ford tolère les poids négatifs sur un graphe orienté (et détecte un cycle négatif si une distance baisse encore au $n$-ième tour). Floyd-Warshall calcule toute la matrice $n \times n$ en $O(n^3)$, pratique pour peu de sommets.

## Complexités comparées

$$C_{\text{Dijkstra}} = O((n+m)\log n) \qquad C_{\text{Bellman-Ford}} = O(n\,m) \qquad C_{\text{Floyd-Warshall}} = O(n^3)$$

| Symbole | Signification | Exemple atelier |
|---|---|---|
| $n$, $m$ | sommets, arêtes | 5 postes, 6 convoyeurs |
| $w$ | poids d'une arête (m) | C2–P : 4 m |
| $d(v)$ | distance au départ | $d(S) = 17\,\text{m}$ |
| $T(n)$ | coût d'un algorithme récursif | $O(n \log n)$ pour le tri fusion |
| $d_{ij}^{(k)}$ | distance Floyd-Warshall | $d_{C1,S} = 17\,\text{m}$ |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd). Ce chapitre manipule des longueurs en mètres (poids des arêtes), des vitesses en m/s et des énergies en joules (unités dérivées : $1\,\text{m}/\text{s}$ pour une vitesse, $1\,\text{J} = 1\,\text{W}\cdot\text{s}$).

**Le trajet d'un colis de C1 à S.** Le plus court chemin C1 → C2 → P → S mesure $17\,\text{m}$ ; le convoyeur avance à $0{,}5\,\text{m}/\text{s}$ (déjà en SI). Le temps de trajet vaut :

$$t = \frac{d}{v} = \frac{17\,\text{m}}{0{,}5\,\text{m}/\text{s}} = 34\,\text{s}$$

Le robot à ventouses (250 W) accompagne le colis sur ce trajet ; son énergie vaut :

$$E = P \times t = 250\,\text{W} \times 34\,\text{s} = 8\,500\,\text{J} = 8{,}5\,\text{kJ}$$

Vérification : $8\,500\,\text{J} \div 34\,\text{s} = 250\,\text{W}$ ✓ et $34\,\text{s} \times 0{,}5\,\text{m}/\text{s} = 17\,\text{m}$ ✓. Si le convoyeur C2–P tombe en panne, le chemin devient C1 → R → P → S = 20 m, soit 40 s et $10\,000\,\text{J}$. La conversion en SI se fait **avant** le calcul, jamais après.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $T(n) = 2\,T(n/2) + O(n)$ | sans unité (nombre d'opérations) | opérations + opérations ✓ |
| $T(n) = O(n \log n)$ | sans unité | $n \times$ sans unité ✓ |
| $d(v) = \min(d(v), d(u) + w)$ | $d$ et $w$ en m | m + m = m, min de mètres ✓ |
| $C = O((n+m)\log n)$ | sans unité | sommets + arêtes ✓ |
| $t = d / v$ | $d$ en m, $v$ en m/s | $\text{m} \div \text{m}/\text{s} = \text{s}$ ✓ |
| $E = P \times t$ | $P$ en W, $t$ en s | $\text{W} \times \text{s} = \text{J}$ ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité**. Les poids du graphe sont en m, la vitesse en m/s, le temps en s, l'énergie en J. On convertit avant tout calcul (par exemple km/h → m/s en divisant par 3,6).

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["ch. 2 : arbres<br/>et graphes"] --> B["diviser pour régner<br/>(tri fusion)"]
    A --> C["graphe pondéré<br/>de l'atelier"]
    B --> D["ch. 8 : MapReduce<br/>divise les données"]
    C --> E["Dijkstra, Bellman-Ford,<br/>Floyd-Warshall"]
    E --> F["ch. 7 : routage<br/>des paquets (réseaux)"]
```

Au [chapitre 2](02-arbres-graphes.md), vous avez parcouru des graphes non pondérés (BFS/DFS). Ici, les arêtes portent des poids (les longueurs de convoyeurs) et l'on cherche non plus « atteindre » mais « au moindre coût » : c'est le problème du [plus court chemin](../informatique-premiere/07-graphes-parcours-dijkstra.md), que Dijkstra résout depuis un départ.

Le diviser pour régner, lui, généralise la récursivité du [chapitre 1](01-recursivite-modularite.md) : il servira encore au [calcul distribué](08-calcul-distribue-big-data.md) (MapReduce divise les données entre machines).

# Exemple travaillé

**Trouver le plus court chemin de C1 à S dans le graphe pondéré de l'atelier avec Dijkstra, et comparer avec Bellman-Ford et Floyd-Warshall.** Arêtes (en m) : C1–C2 : 6, C1–R : 8, C2–R : 3, C2–P : 4, R–P : 5, P–S : 7.

**Étape 1, initialiser.** $d(C1) = 0$, les autres à l'infini ; tas = [(0, C1)] ; prédécesseurs à `None`.

**Étape 2, dérouler Dijkstra (tas avec `heapq`).** On extrait le minimum, on le fixe, on relâche ses voisins :

```python run
import heapq

postes = ["C1", "C2", "R", "P", "S"]
aretes = [("C1","C2",6), ("C1","R",8), ("C2","R",3), ("C2","P",4), ("R","P",5),
          ("P","S",7)]
voisins = {p: [] for p in postes}
for a, b, w in aretes:
    voisins[a].append((b, w))
    voisins[b].append((a, w))

def dijkstra(depart):
    dist = {p: float("inf") for p in postes}
    dist[depart] = 0
    precedent = {p: None for p in postes}
    tas = [(0, depart)]
    while tas:
        d, s = heapq.heappop(tas)
        if d > dist[s]:
            continue
        for v, w in voisins[s]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                precedent[v] = s
                heapq.heappush(tas, (nd, v))
    return dist, precedent

dist, prec = dijkstra("C1")
print("distances depuis C1 (m) :", dist)
chemin = []
s = "S"
while s is not None:
    chemin.append(s)
    s = prec[s]
chemin.reverse()
print("plus court chemin C1 → S :", " → ".join(chemin), "=", dist["S"], "m")
```

**Étape 3, vérifier avec Bellman-Ford et Floyd-Warshall.**

```python run
postes = ["C1", "C2", "R", "P", "S"]
aretes = [("C1","C2",6), ("C1","R",8), ("C2","R",3), ("C2","P",4), ("R","P",5),
          ("P","S",7)]

def bellman_ford(depart):
    dist = {p: float("inf") for p in postes}
    dist[depart] = 0
    for _ in range(len(postes) - 1):
        for a, b, w in aretes:
            if dist[a] + w < dist[b]:
                dist[b] = dist[a] + w
            if dist[b] + w < dist[a]:
                dist[a] = dist[b] + w
    return dist

print("Bellman-Ford depuis C1 :", bellman_ford("C1"))

n = len(postes)
INF = float("inf")
d = [[INF]*n for _ in range(n)]
for i in range(n):
    d[i][i] = 0
for a, b, w in aretes:
    i, j = postes.index(a), postes.index(b)
    d[i][j] = min(d[i][j], w)
    d[j][i] = min(d[j][i], w)
for k in range(n):
    for i in range(n):
        for j in range(n):
            if d[i][k] + d[k][j] < d[i][j]:
                d[i][j] = d[i][k] + d[k][j]
print("d(C1, S) Floyd-Warshall =", d[postes.index("C1")][postes.index("S")],
      "m")
print("d(C1, P) =", d[postes.index("C1")][postes.index("P")], "m ; d(R, S) =",
      d[postes.index("R")][postes.index("S")], "m")
```

**Étape 4, lire les résultats.** Les trois algorithmes donnent $d(C1, S) = 17$ m, via C1 → C2 → P → S (6 + 4 + 7). Bellman-Ford confirme : C2 = 6, R = 8, P = 10, S = 17. Floyd-Warshall donne en plus $d(R, S) = 12$ m (R → P → S = 5 + 7).

![Déroulement de Dijkstra depuis C1 (sommet traité, distances en m : C2 = 6, R = 8, P = 10, S = 17, chemin C1 → C2 → P → S = 17 m) et comparatif des complexités : Dijkstra O((n+m) log n), Bellman-Ford O(n m), Floyd-Warshall O(n³)](img/03-exemple.svg)

**Sur le schéma.**

- **Données lues.** Distances finales C1 0 m, C2 6 m, R 8 m, P 10 m et S 17 m ; chemin C1 → C2 → P → S.
- **Vérification du calcul.** 6 + 4 + 7 = 17 ✓ ; chemins concurrents : C1 → R → P → S = 8 + 5 + 7 = 20 > 17 ✓ ; C1 → C2 → R → P → S = 6 + 3 + 5 + 7 = 21 > 17 ✓.
- **Interprétation.** Dijkstra a fixé les sommets par distances croissantes (0, 6, 8, 10, 17) ; le tas garantit ce choix en $O((n+m)\log n)$.

**Étape 5, interpréter pour l'atelier.** Un colis met $t = 17\,\text{m} / 0{,}5\,\text{m}/\text{s} = 34\,\text{s}$ pour aller de l'entrée C1 au stockage S, et le robot consomme $E = 250\,\text{W} \times 34\,\text{s} = 8\,500\,\text{J} = 8{,}5\,\text{kJ}$ sur ce trajet (voir [le regard du Système international](#le-regard-du-systeme-international)).

# Pièges classiques

> **Piège classique** : appliquer Dijkstra à un graphe avec un poids négatif. L'algorithme repose sur « le minimum du tas est définitif », faux avec des poids négatifs : le résultat peut être faux. **Détection** : dès qu'un poids peut être négatif (remise, coût signé), utiliser Bellman-Ford.

> **Piège n°2** : oublier le test `if d > dist[s]: continue` dans Dijkstra. Sans lui, le résultat reste juste, mais on retraite des sommets avec d'anciennes distances, et on perd du temps. **Détection** : ce test garantit qu'on ne fixe chaque sommet qu'une fois, avec sa distance définitive.

> **Piège n°3** : confondre diviser pour régner et récursivité simple. Toute récursion n'est pas du diviser pour régner. Les sous-problèmes doivent être **indépendants** et bien plus petits, en général de taille moitié. Le calcul naïf de Fibonacci ne convient pas : ses deux appels refont le même travail. D'où la mémoïsation du [chapitre 1](01-recursivite-modularite.md). **Détection** : écrire la récurrence $T(n) = a\,T(n/b) + O(n^d)$ et vérifier $a$, $b$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Tri fusion sur les masses

**Difficulté : 1/5**

Écrire en Python le tri fusion (diviser en deux moitiés, trier, fusionner) et l'appliquer aux masses [24, 12, 31, 18, 22, 15, 19, 27] kg. Combien de comparaisons la fusion effectue-t-elle pour $n = 8$ ? Quelle est la complexité ?

**Solution**

```python run
comparaisons = [0]

def fusion(g, d):
    resultat = []
    i = j = 0
    while i < len(g) and j < len(d):
        comparaisons[0] += 1
        if g[i] <= d[j]:
            resultat.append(g[i]); i += 1
        else:
            resultat.append(d[j]); j += 1
    resultat.extend(g[i:])
    resultat.extend(d[j:])
    return resultat

def tri_fusion(liste):
    if len(liste) <= 1:
        return liste
    milieu = len(liste) // 2
    return fusion(tri_fusion(liste[:milieu]), tri_fusion(liste[milieu:]))

import math

def fr(x, nd=2):
    return format(x, "." + str(nd) + "f").replace(".", ",")

masses = [24, 12, 31, 18, 22, 15, 19, 27]
tri = tri_fusion(masses)
print("tri :", tri)
print("comparaisons :", comparaisons[0], "pour n =", len(masses),
      "; n log2 n =", fr(len(masses) * math.log2(len(masses)), 1))
```

Résultat : [12, 15, 18, 19, 22, 24, 27, 31], 17 comparaisons pour ces 8 masses (contre 28 pour un tri par sélection) ; complexité $O(n \log n)$.

::: demonstration Pourquoi O(n log n)
**Données.** $T(n) = 2\,T(n/2) + O(n)$.

**On cherche.** $T(n)$.

**Raisonnement.** Démonstration directe (niveaux de l'arbre).
**Étape 1.** Chaque niveau de l'arbre de récursion coûte $O(n)$ au total (somme des tailles des sous-problèmes).
**Étape 2.** Il y a $\log_2 n$ niveaux jusqu'aux feuilles.

**Conclusion.** $T(n) = O(n \log n)$. Analyse d'unités : sans unité.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Shortest Paths », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/08-sssp.pdf)
:::

## Exercice 2 — Compter par diviser pour régner

**Difficulté : 2/5**

Les palettes de la cellule contiennent respectivement 3, 1 et 2 colis. Écrire une fonction `compter_diviser(palettes)` qui rend la somme en coupant la liste en deux jusqu'à une seule palette, et donner le résultat. Quelle est la hauteur de récursion pour 3 palettes ?

**Solution**

```python run
def compter_diviser(palettes):
    if len(palettes) == 1:
        return palettes[0]
    milieu = len(palettes) // 2
    return compter_diviser(palettes[:milieu]) + compter_diviser(palettes[milieu:])

print("colis par diviser pour régner :", compter_diviser([3, 1, 2]))
```

Résultat : 6 colis. Hauteur de récursion : 2 niveaux (la liste [3, 1, 2] se coupe en [3] et [1, 2], puis [1, 2] en [1] et [2]).

::: demonstration Le combine est une addition
**Données.** Une liste de $n$ palettes.

**On cherche.** La somme des colis.

**Raisonnement.** Démonstration par récurrence.
**Étape 1.** Cas de base : une palette, on renvoie son nombre de colis.
**Étape 2.** Cas général : somme des deux moitiés, combine en $O(1)$ (une addition).

**Conclusion.** $T(n) = 2\,T(n/2) + O(1) = O(n)$ ; la hauteur vaut $\lceil \log_2 n \rceil$. Analyse d'unités : colis sans unité.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Shortest Paths », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/08-sssp.pdf)
:::

## Exercice 3 — Dijkstra pas à pas sur l'atelier

**Difficulté : 3/5**

On reprend le graphe de l'atelier, avec les longueurs du début du cours. Dérouler Dijkstra depuis C1 **à la main** : donner l'ordre de fixation des sommets et les distances finales. Puis vérifier en Python.

**Solution**

Ordre de fixation : C1 (0) → C2 (6) → R (8) → P (10) → S (17). Ces valeurs sont les distances finales, en mètres.

```python run
import heapq

postes = ["C1", "C2", "R", "P", "S"]
aretes = [("C1","C2",6), ("C1","R",8), ("C2","R",3), ("C2","P",4), ("R","P",5),
          ("P","S",7)]
voisins = {p: [] for p in postes}
for a, b, w in aretes:
    voisins[a].append((b, w))
    voisins[b].append((a, w))

def dijkstra(depart):
    dist = {p: float("inf") for p in postes}
    dist[depart] = 0
    tas = [(0, depart)]
    fixe = []
    while tas:
        d, s = heapq.heappop(tas)
        if d > dist[s]:
            continue
        fixe.append((s, d))
        for v, w in voisins[s]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(tas, (d + w, v))
    return fixe, dist

fixe, dist = dijkstra("C1")
print("ordre de fixation :", fixe)
print("distances finales (m) :", dist)
```

::: demonstration Ordre de fixation croissant
**Données.** Dijkstra avec un tas, poids positifs.

**On cherche.** L'ordre dans lequel les sommets sont fixés.

**Raisonnement.** Démonstration directe.
**Étape 1.** Le tas donne toujours le sommet non fixé de plus petite distance provisoire.
**Étape 2.** Quand on relâche, seules des distances provisoires baissent ; le prochain minimum est au moins égal au courant.

**Conclusion.** Les sommets sont fixés par distances croissantes : 0, 6, 8, 10, 17. Analyse d'unités : m pour les distances.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Shortest Paths », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/08-sssp.pdf)
:::

## Exercice 4 — Bellman-Ford et détection de cycle négatif

**Difficulté : 3/5**

Appliquer Bellman-Ford depuis C1 sur le graphe de l'atelier (mêmes arêtes). Combien de tours de boucle faut-il au plus ? Si l'on ajoute une arête R–C2 de poids −10 m (remise fictive), que se passe-t-il au $n$-ième tour ? Pourquoi parle-t-on de cycle de poids négatif ?

**Solution**

```python run
postes = ["C1", "C2", "R", "P", "S"]
aretes = [("C1","C2",6), ("C1","R",8), ("C2","R",3), ("C2","P",4), ("R","P",5),
          ("P","S",7)]

def bellman_ford(depart, aretes):
    dist = {p: float("inf") for p in postes}
    dist[depart] = 0
    for _ in range(len(postes) - 1):
        for a, b, w in aretes:
            if dist[a] + w < dist[b]:
                dist[b] = dist[a] + w
            if dist[b] + w < dist[a]:
                dist[a] = dist[b] + w
    return dist

print("Bellman-Ford depuis C1 :", bellman_ford("C1", aretes))

aretes_neg = aretes + [("R","C2",-10)]
d = bellman_ford("C1", aretes_neg)
# un tour de plus : si une distance baisse encore, il y a un cycle de poids négatif
baisse = False
for a, b, w in aretes_neg:
    if d[a] + w < d[b] or d[b] + w < d[a]:
        baisse = True
print("avec R-C2 a -10 m, baisse au tour n :", baisse,
      "(cycle C2 → R → C2 de poids 3 - 10 = -7 m)")
```

Il faut au plus $n - 1 = 4$ tours (tout plus court chemin simple a au plus $n-1$ arêtes). Avec l'arête négative R–C2 (−10 m), le cycle C2 → R → C2 pèse $3 + (-10) = -7\,\text{m}$ : chaque tour diminue la distance, il n'y a plus de plus court chemin.

Bellman-Ford le détecte par une baisse au $n$-ième tour. Dans un graphe non orienté, une seule arête négative suffit d'ailleurs : un aller-retour de R à C2 pèse déjà $-20\,\text{m}$.

::: demonstration Bellman-Ford termine en n-1 tours
**Données.** Graphe à $n$ sommets sans cycle négatif.

**On cherche.** Pourquoi $n-1$ tours suffisent.

**Raisonnement.** Démonstration par récurrence.
**Étape 1.** Après $k$ tours, $d(v)$ vaut le poids d'un plus court chemin d'au plus $k$ arêtes.
**Étape 2.** Un plus court chemin simple a au plus $n-1$ arêtes (sinon il répète un sommet, donc un cycle, de poids ≥ 0 sans cycle négatif).

**Conclusion.** Après $n-1$ tours, $d(v)$ est définitive ; au tour $n$, aucune baisse ne doit plus se produire. Analyse d'unités : m pour les poids.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Shortest Paths », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/08-sssp.pdf)
:::

## Exercice 5 — Floyd-Warshall : matrice complète

**Difficulté : 4/5**

Calculer la matrice des plus courts chemins entre tous les postes avec Floyd-Warshall, et donner $d(C1, S)$, $d(R, S)$, $d(C2, S)$. Pourquoi cette matrice est-elle utile pour la supervision de la cellule (panne d'un convoyeur) ?

**Solution**

```python run
postes = ["C1", "C2", "R", "P", "S"]
aretes = [("C1","C2",6), ("C1","R",8), ("C2","R",3), ("C2","P",4), ("R","P",5),
          ("P","S",7)]
n = len(postes)
INF = float("inf")
d = [[INF]*n for _ in range(n)]
for i in range(n):
    d[i][i] = 0
for a, b, w in aretes:
    i, j = postes.index(a), postes.index(b)
    d[i][j] = min(d[i][j], w)
    d[j][i] = min(d[j][i], w)
for k in range(n):
    for i in range(n):
        for j in range(n):
            if d[i][k] + d[k][j] < d[i][j]:
                d[i][j] = d[i][k] + d[k][j]
print("postes :", postes)
for i, p in enumerate(postes):
    print(p, "->", [d[i][j] for j in range(n)])
print("d(C1,S) =", d[0][4], "m ; d(R,S) =", d[2][4], "m ; d(C2,S) =", d[1][4],
      "m")
```

$d(C1, S) = 17$ m, $d(R, S) = 12$ m, $d(C2, S) = 11$ m (C2 → P → S = 4 + 7). Une fois la matrice calculée, chaque distance se lit directement. Après la panne d'un convoyeur, on retire l'arête et on relance le calcul pour les 5 postes.

::: demonstration Récurrence de Floyd-Warshall
**Données.** $d_{ij}^{(0)}$ = poids de l'arête $(i,j)$ (ou $\infty$).

**On cherche.** $d_{ij}^{(k)}$.

**Raisonnement.** Démonstration par récurrence sur $k$.
**Étape 1.** $k = 0$ : seuls les chemins directs sont autorisés.
**Étape 2.** Au rang $k$, un chemin de $i$ à $j$ passe ou non par $k$ : d'où le min de la formule.

**Conclusion.** Après $k = n$, $d_{ij}^{(n)}$ est le plus court chemin de $i$ à $j$. Analyse d'unités : m. Complexité $O(n^3)$.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Shortest Paths », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/08-sssp.pdf)
:::

## Exercice 6 — Panne d'un convoyeur : recalcul du plus court chemin

**Difficulté : 4/5**

Le convoyeur C2–P tombe en panne. Recalculer avec Dijkstra le plus court chemin de C1 à S sans cette arête. Convertir en SI : quel temps de trajet à 0,5 m/s, et quelle énergie consommée par le robot de 250 W ?

**Solution**

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

import heapq
postes = ["C1", "C2", "R", "P", "S"]
toutes = [("C1","C2",6), ("C1","R",8), ("C2","R",3), ("C2","P",4), ("R","P",5),
          ("P","S",7)]
sans_c2p = [a for a in toutes if a[:2] != ("C2","P")]

def dijkstra(aretes, depart):
    voisins = {p: [] for p in postes}
    for a, b, w in aretes:
        voisins[a].append((b, w)); voisins[b].append((a, w))
    dist = {p: float("inf") for p in postes}
    dist[depart] = 0
    tas = [(0, depart)]
    while tas:
        d, s = heapq.heappop(tas)
        if d > dist[s]:
            continue
        for v, w in voisins[s]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(tas, (d + w, v))
    return dist

d = dijkstra(sans_c2p, "C1")["S"]
print("d(C1,S) sans C2-P :", d, "m")
print("temps :", fr(d/0.5, 0), "s ; énergie :", fr(250.0 * d/0.5, 0), "J")
```

Sans C2–P, le chemin devient C1 → R → P → S = 8 + 5 + 7 = 20 m. Temps : $t = 20\,\text{m} / 0{,}5\,\text{m}/\text{s} = 40\,\text{s}$ ; énergie : $E = 250\,\text{W} \times 40\,\text{s} = 10\,000\,\text{J} = 10\,\text{kJ}$. Homogénéité : m ÷ (m/s) = s ✓, W × s = J ✓.

::: demonstration Panne = arête retirée, puis relance
**Données.** Graphe pondéré, panne du convoyeur C2–P.

**On cherche.** Le nouveau plus court chemin C1 → S.

**Raisonnement.** Démonstration directe.
**Étape 1.** Retirer l'arête C2–P (poids 4 m) du graphe.
**Étape 2.** Les chemins restants vers S passent par P : C1 → R → P → S = 20 m ou C1 → C2 → R → P → S = 6 + 3 + 5 + 7 = 21 m.

**Conclusion.** Le minimum vaut 20 m (via R), soit 40 s et 10 kJ. Analyse d'unités : m, s, J.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Shortest Paths », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/08-sssp.pdf)
:::

## Exercice 7 — Bilan complet de la cellule de palettisation (exercice pivot : automatisme)

**Difficulté : 5/5**

La cellule de palettisation comprend un convoyeur C1 de 12 m à 0,5 m/s, un robot à ventouses de 250 W et un automate M221.

On veut trier les masses des 7 colis de la journée par tri fusion. On veut aussi le plus court chemin de C1 à S, sans panne puis avec le convoyeur C2–P en panne. On en déduit le temps de trajet et l'énergie du robot.

![Pivot cellule de palettisation : 1. tri fusion des masses 24 12 31 18 22 15 19 → 12 15 18 19 22 24 31 en O(n log n). 2. Dijkstra C1 → S = 17 m normalement, 20 m si C2-P en panne. 3. grandeurs SI : t = d/v = 34 s ou 40 s, E = 250 W × t = 8500 J ou 10000 J](img/03-pivot-cellule.svg)

1. Trier [24, 12, 31, 18, 22, 15, 19] kg par tri fusion ; donner le résultat et la complexité.
2. Calculer $d(C1, S)$ avec toutes les arêtes, puis sans l'arête C2–P (panne) ; comparer avec Bellman-Ford.
3. Convertir : temps de trajet à 0,5 m/s et énergie du robot de 250 W, dans les deux cas. Vérifier l'homogénéité.

**Rappel.** Au [chapitre 2](02-arbres-graphes.md), le BFS donnait les distances en nombre d'arêtes sur un graphe **non pondéré**. Ici les arêtes portent des mètres, c'est Dijkstra (ou Bellman-Ford) qui donne les distances pondérées. La récursivité du tri fusion vient du [chapitre 1](01-recursivite-modularite.md).

**Solution**

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

def fusion(g, d):
    res = []
    i = j = 0
    while i < len(g) and j < len(d):
        if g[i] <= d[j]:
            res.append(g[i]); i += 1
        else:
            res.append(d[j]); j += 1
    res.extend(g[i:]); res.extend(d[j:])
    return res

def tri_fusion(liste):
    if len(liste) <= 1:
        return liste
    m = len(liste) // 2
    return fusion(tri_fusion(liste[:m]), tri_fusion(liste[m:]))

print("masses triées :", tri_fusion([24, 12, 31, 18, 22, 15, 19]))

import heapq
postes = ["C1", "C2", "R", "P", "S"]

def dijkstra(aretes, depart):
    voisins = {p: [] for p in postes}
    for a, b, w in aretes:
        voisins[a].append((b, w)); voisins[b].append((a, w))
    dist = {p: float("inf") for p in postes}
    dist[depart] = 0
    tas = [(0, depart)]
    while tas:
        d, s = heapq.heappop(tas)
        if d > dist[s]:
            continue
        for v, w in voisins[s]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(tas, (d + w, v))
    return dist

toutes = [("C1","C2",6), ("C1","R",8), ("C2","R",3), ("C2","P",4), ("R","P",5),
          ("P","S",7)]
sans_c2p = [a for a in toutes if a[:2] != ("C2","P")]
d_normal = dijkstra(toutes, "C1")["S"]
d_panne = dijkstra(sans_c2p, "C1")["S"]
print("d(C1,S) normal :", d_normal, "m →", fr(d_normal/0.5, 0), "s →",
      fr(250.0 * d_normal/0.5, 0), "J")
print("d(C1,S) sans C2-P :", d_panne, "m →", fr(d_panne/0.5, 0), "s →",
      fr(250.0 * d_panne/0.5, 0), "J")
```

1. Tri fusion : [12, 15, 18, 19, 22, 24, 31] kg en $O(n \log n)$ ✓.
2. Normal : $d(C1, S) = 17$ m (C1 → C2 → P → S) ; panne de C2–P : $d = 20$ m (C1 → R → P → S). Bellman-Ford donnait les mêmes 17 m ✓.
3. Normal : $t = 17 / 0{,}5 = 34\,\text{s}$, $E = 250 \times 34 = 8\,500\,\text{J} = 8{,}5\,\text{kJ}$ ; panne : $t = 40\,\text{s}$, $E = 10\,000\,\text{J} = 10\,\text{kJ}$. Homogénéité : $\text{m} \div \text{m}/\text{s} = \text{s}$ ✓, $\text{W} \times \text{s} = \text{J}$ ✓ ; vérification inverse : $8\,500\,\text{J} / 34\,\text{s} = 250\,\text{W}$ ✓.

::: demonstration Bilan diviser pour régner + plus courts chemins + SI
**Données.** 7 masses, graphe à 5 postes et 6 arêtes (m), vitesse 0,5 m/s, robot 250 W.

**On cherche.** Le bilan complet de la cellule.

**Raisonnement.** Démonstration directe.
**Étape 1.** Le tri fusion divise la liste de 7 masses en deux jusqu'aux singletons, puis combine : $O(n \log n)$.
**Étape 2.** Dijkstra fixe C1 (0), C2 (6), R (8), P (10), S (17) : $d(C1,S) = 17$ m ; sans C2–P, 20 m via R.
**Étape 3.** Conversion SI avant calcul : $t = d/v$ en s, $E = P \times t$ en J, homogène.

**Conclusion.** Bilan : masses triées en $O(n \log n)$ ; 17 m → 34 s → 8,5 kJ (normal), 20 m → 40 s → 10 kJ (panne). Analyse d'unités : kg pour les masses, m, s, J.

**Source.** [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Shortest Paths », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/08-sssp.pdf)
:::

**Le tri fusion range les masses en O(n log n). Dijkstra trouve le trajet le plus court en mètres. Les unités du SI donnent ensuite les secondes et les joules.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelles sont les trois étapes de « diviser pour régner » ?
2. Quel est le coût du tri fusion ?
3. Quelle condition Dijkstra exige-t-il sur les poids ?
4. Quel algorithme donne toutes les distances entre tous les postes ?
5. Le convoyeur C2–P tombe en panne. Que devient le trajet de C1 à S ?

**Solution**

1. Diviser, régner, combiner. À revoir : [Diviser, régner, combiner](#diviser-regner-combiner).
2. $O(n \log n)$. À revoir : [La récurrence du diviser pour régner](#la-recurrence-du-diviser-pour-regner).
3. Aucun poids négatif. À revoir : [Pièges classiques](#pieges-classiques).
4. Floyd-Warshall. À revoir : [Exercice 5 — Floyd-Warshall : matrice complète](#exercice-5-floyd-warshall-matrice-complete).
5. 20 m par R, au lieu de 17 m. À revoir : [Exercice 6 — Panne d'un convoyeur : recalcul du plus court chemin](#exercice-6-panne-d-un-convoyeur-recalcul-du-plus-court-chemin).

## L'essentiel

- **Diviser pour régner** : diviser en $a$ sous-problèmes de taille $n/b$, combiner en $O(n^d)$ :
  - $\boldsymbol{T(n) = a\,T(n/b) + O(n^d)}$ ; tri fusion : $\boldsymbol{T(n) = 2\,T(n/2) + O(n) = O(n \log n)}$
- **Dijkstra** (poids ≥ 0, un départ, tas `heapq`) : relâchement $\boldsymbol{d(v) \leftarrow \min(d(v), d(u) + w)}$, complexité $\boldsymbol{O((n+m)\log n)}$
- **Bellman-Ford** (poids quelconques) : $n-1$ tours sur toutes les arêtes, $\boldsymbol{O(n\,m)}$, détecte les cycles négatifs.
- **Floyd-Warshall** (tous vers tous) : $\boldsymbol{d_{ij}^{(k)} = \min(d_{ij}^{(k-1)}, d_{ik}^{(k-1)} + d_{kj}^{(k-1)})}$, $\boldsymbol{O(n^3)}$.
- Image mentale : le tri fusion coupe comme une guillotine et recolle proprement ; Dijkstra allume les postes du plus proche au plus loin, comme une onde.
- En atelier GMP : tri des masses en $O(n \log n)$. Chemin C1 → C2 → P → S = 17 m, soit 34 s à 0,5 m/s et 8,5 kJ pour le robot de 250 W.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trier efficacement une liste | tri fusion, $T(n) = 2T(n/2) + O(n) = O(n \log n)$ | Les formules, exercice 1 |
| Compter en coupant en deux | diviser pour régner, combine $O(1)$ | Exercice 2 |
| Plus court chemin, poids ≥ 0, un départ | Dijkstra + tas, $O((n+m)\log n)$ | Exemple travaillé, exercice 3 |
| Poids négatifs, détection de cycle | Bellman-Ford, $O(n m)$ | Exercice 4 |
| Distances entre tous les postes | Floyd-Warshall, $O(n^3)$ | Exercice 5 |
| Recalculer après une panne | retirer l'arête, relancer Dijkstra | Exercice 6, exercice 7 (pivot) |
| Convertir distance → temps → énergie | $t = d/v$ en s, $E = P \times t$ en J | Le regard du Système international |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/93/3/spe247_annexe_1158933.pdf) : méthode « diviser pour régner » et tri fusion.
- [Pierre-Alain Fouque, *Design and Analysis of Algorithm*, université de Rennes 1, 2020](https://www.di.ens.fr/~fouque/PolyAlgo.pdf) : tri fusion et récurrences.
- [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Shortest Paths », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/08-sssp.pdf) : Dijkstra et Bellman-Ford.
- [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « All-Pairs Shortest Paths », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/09-apsp.pdf) : distances entre tous les sommets.
- [Fondation Python, module *heapq*, en français](https://docs.python.org/fr/3/library/heapq.html) : file de priorité `heapq`.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — tri fusion diviser pour régner, terminale NSI](https://www.youtube.com/results?search_query=tri+fusion+diviser+pour+regner+complexite+NSI+terminale)
- [YouTube — algorithme de Dijkstra avec tas, plus court chemin](https://www.youtube.com/results?search_query=algorithme+dijkstra+tas+heapq+plus+court+chemin+python+cours)
- [YouTube — Bellman-Ford et Floyd-Warshall expliqués](https://www.youtube.com/results?search_query=bellman+ford+floyd+warshall+algorithmes+plus+courts+chemins+cours)
