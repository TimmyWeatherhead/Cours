---
id: Timmy-INF-TLE-AGRA-001
titre: Arbres et graphes : représentations, parcours en profondeur et en largeur
niveau: expert
classe: Terminale
filiere: [lycée]
tags: [terminale, nsi, arbres, arbres binaires, graphes, matrice d'adjacence, liste d'adjacence, parcours DFS BFS]
ordre: 2
resume: Un arbre organise des données hiérarchisées (l'arborescence des exports de l'automate M221) ; un graphe modélise des liaisons (les convoyeurs entre les postes de la cellule de palettisation). On les représente par liste de fils, matrice d'adjacence ou liste d'adjacence, et on les parcourt en profondeur (DFS, avec une pile) ou en largeur (BFS, avec une file).
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [récursivité et pile d'appels](01-recursivite-modularite.md) · [piles, files et arbres en 1re](../informatique-premiere/04-structures-donnees-piles-files-arbres.md) · [graphes et Dijkstra en 1re](../informatique-premiere/07-graphes-parcours-dijkstra.md) · **Sert à** : [diviser pour régner et plus courts chemins](03-diviser-regner-plus-courts-chemins.md)

> **Programme officiel** · Programme de numérique et sciences informatiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · rubriques « Structures de données » et « Algorithmique » : arbres binaires (taille, hauteur, parcours), arbres binaires de recherche, implémentations d'un graphe, parcours en profondeur et en largeur

**À la fin de ce cours, vous saurez :**

- calculer la hauteur et la taille d'un arbre (exercices 1 et 2) ;
- représenter un graphe par une matrice ou une liste (exercices 3 et 4) ;
- parcourir un graphe en profondeur (exercice 5) ;
- trouver le nombre minimal de sauts (exercice 6) ;
- modéliser une cellule complète (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## L'arborescence des exports est un arbre

L'automate M221 exporte la production sous forme d'arborescence de dossiers : `production/2026-12-02/palette_2/colis`. Un **arbre** est une structure hiérarchique sans cycle : un nœud racine, des nœuds intermédiaires, et des feuilles (sans fils). Un **arbre binaire** est un arbre où chaque nœud a au plus deux fils, appelés fils gauche et fils droit.

La **hauteur** d'un arbre est ici son nombre de niveaux (la racine est au niveau 1). D'autres cours, dont celui de [première](../informatique-premiere/04-structures-donnees-piles-files-arbres.md), comptent les arêtes : leur hauteur vaut 1 de moins. Vérifiez toujours la convention de l'énoncé.

![Arbre binaire des postes : racine P, fils A et B, puis feuilles A1, A2 et B1 ; parcours préfixe P A A1 A2 B B1, hauteur 3 niveaux, 6 nœuds](img/02-arbre-postes.svg)

::: facile
Un arbre part d'une racine.
Chaque nœud peut avoir des fils.
Un nœud sans fils est une feuille.
La hauteur est le nombre d'étages.
:::

## Un graphe modélise les liaisons entre les postes de l'atelier

Dans la cellule de palettisation, les postes se relient par des convoyeurs : C1 (convoyeur d'entrée), C2, R (robot à ventouses), P (poste de palettisation), S (stockage).

Un **graphe** $G = (S, A)$ est un ensemble de **sommets** $S$ reliés par des **arêtes** $A$ ; une arête entre deux sommets signifie « on peut aller de l'un à l'autre ». Le **degré** d'un sommet est son nombre d'arêtes incidentes.

![Graphe de l'atelier : les 5 postes C1, C2, R, P, S reliés par 5 arêtes de convoyeur ; degré de P égal à 3, somme des degrés 10 = 2 fois le nombre d'arêtes](img/02-graphe-atelier.svg)

::: facile
Un arbre a une racine et des niveaux.

Un graphe relie des sommets par des arêtes.

Le degré d'un sommet est son nombre d'arêtes.

Les convoyeurs relient les postes de l'atelier.
:::

## Deux façons de parcourir : profondeur d'abord, puis largeur d'abord

Pour explorer un arbre ou un graphe, deux stratégies classiques. Le parcours en **profondeur** (DFS, « depth-first search ») descend le plus loin possible avant de revenir en arrière — il se programme naturellement par récursivité ou avec une **pile**.

Le parcours en **largeur** (BFS, « breadth-first search ») visite tous les voisins d'un sommet avant de passer au niveau suivant — il se programme avec une **file** (vue en [1re](../informatique-premiere/04-structures-donnees-piles-files-arbres.md)). Le BFS depuis un sommet donne les distances en nombre d'arêtes, utile pour trouver le poste le plus proche.

```mermaid
flowchart TB
    A["arbre ou graphe"] --> B["parcours en profondeur<br/>DFS avec une pile"]
    A --> C["parcours en largeur<br/>BFS avec une file"]
    B --> D["tout un chemin<br/>avant de revenir"]
    C --> E["niveau par niveau<br/>(distances en arêtes)"]
```

::: facile
En profondeur : on va au bout d'un chemin.
Puis on revient en arrière.
En largeur : on visite d'abord les voisins.
Puis on visite les voisins des voisins.
:::

> **À retenir** : un arbre est une hiérarchie sans cycle, un graphe un ensemble de sommets reliés par des arêtes. On parcourt l'un et l'autre en profondeur (pile, DFS) ou en largeur (file, BFS), et on choisit la représentation (matrice ou liste d'adjacence) selon la densité du graphe.

# Les formules

## Hauteur et nombre de nœuds d'un arbre binaire complet

Un arbre binaire **complet** de hauteur $h$ a tous ses niveaux remplis sauf peut-être le dernier, tassé à gauche. Son dernier niveau contient au plus $2^{h-1}$ nœuds.

Avec la convention « la racine est au niveau 1, la hauteur $h$ est le nombre de niveaux », un arbre binaire **plein** de hauteur $h$ contient exactement :

$$n = 2^{h} - 1 \quad \text{nœuds, donc inversement} \quad h = \log_2(n+1)$$

**Ce que cela représente.**

- **Données.** Un arbre binaire complet de $n = 15$ nœuds.
- **Méthode.** On compte les nœuds niveau par niveau : $1 + 2 + 4 + 8 = 15$.
- **Résultat.** $n = 15$ nœuds donnent $h = 4$ niveaux ($2^4 - 1 = 15$) ; inversement $h = \log_2(15+1) = 4$.
- **Interprétation.** La hauteur croît en $\log_2 n$ : même un milliard de nœuds ne fait que 30 niveaux, c'est pourquoi les arbres équilibrés sont si rapides à parcourir.

::: demonstration Nombre de nœuds d'un arbre binaire plein
**Données.** Un arbre binaire plein de hauteur $h$ (racine au niveau 1).

**On cherche.** Son nombre de nœuds $n$.

**Raisonnement.** Démonstration par récurrence.
**Étape 1, initialisation.** Pour $h = 1$, l'arbre est réduit à la racine : $n = 1 = 2^1 - 1$.
**Étape 2, hérédité.** Un arbre plein de hauteur $h$ a $2^{h-1}$ feuilles au niveau $h$ et deux sous-arbres pleins de hauteur $h-1$ : $n(h) = 2\,n(h-1) + 1$, d'où $n(h) = 2^h - 1$.

**Conclusion.** $n = 2^h - 1$ nœuds, donc $h = \log_2(n+1)$. Analyse d'unités : sans unité.

**Source.** [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf)
:::

## Les représentations d'un graphe et leur taille

Un graphe à $n$ sommets et $m$ arêtes se représente par une **matrice d'adjacence** $M$ de taille $n \times n$, ou par une **liste d'adjacence** (un tableau de $n$ listes de voisins) :

$$M_{ij} = \begin{cases} 1 & \text{si l'arête } (i,j) \text{ existe} \\ 0 & \text{sinon} \end{cases} \qquad T_{\text{matrice}} = n^2 \text{ bits} \qquad T_{\text{liste}} = \sum_{i=1}^{n} \deg(i) = 2m \text{ entrées}$$

**Ce que cela représente.**

- **Données.** Le graphe de l'atelier : $n = 5$ postes, $m = 5$ convoyeurs.
- **Méthode.** La matrice occupe $n^2$ cases ; la liste d'adjacence stocke chaque arête deux fois (une fois à chaque extrémité, graphe non orienté).
- **Résultat.** $T_{\text{matrice}} = 25$ bits contre $T_{\text{liste}} = 10$ entrées ; le degré de P vaut 3 et la somme des degrés vaut $10 = 2m$.
- **Interprétation.** Pour un graphe **creux** ($m \ll n^2$), la liste d'adjacence économise beaucoup de mémoire ; pour un graphe dense, la matrice rend le test « arête existe ? » immédiat. On compare ici des nombres de cases. En mémoire, une entrée de liste occupe plus de place qu'un bit.

::: demonstration La somme des degrés vaut 2m
**Données.** Un graphe non orienté à $n$ sommets et $m$ arêtes.

**On cherche.** $\sum_i \deg(i)$.

**Raisonnement.** Démonstration directe.
**Étape 1.** Chaque arête relie deux sommets distincts : elle contribue 1 au degré de chacun de ses deux extrémités.
**Étape 2.** En sommant les degrés, chaque arête est donc comptée exactement deux fois.

**Conclusion.** $\sum_{i=1}^{n} \deg(i) = 2m$. Analyse d'unités : sans unité.

**Source.** [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf)
:::

## Parcours DFS et BFS : complexité

Les deux parcours visitent chaque sommet une fois et parcourent chaque arête au plus deux fois (graphe non orienté) : leur complexité est la même, linéaire en sommets plus arêtes :

$$C_{\text{DFS}} = C_{\text{BFS}} = O(n + m)$$

**Ce que cela représente.**

- **Données.** Le graphe de l'atelier ($n = 5$, $m = 5$).
- **Résultat.** DFS depuis C1 : C1 → C2 → P → R → S ; BFS depuis C1 : C1 → C2 → R → P → S, avec les distances 0, 1, 1, 2, 3.
- **Interprétation.** Le BFS donne le plus petit nombre d'arêtes pour atteindre chaque poste : S est à 3 sauts de C1.

## L'arbre binaire de recherche (ABR)

Un **arbre binaire de recherche** respecte une propriété d'ordre en chaque nœud $x$. Les valeurs du sous-arbre gauche sont plus petites que $x$ :

$$y < x \ \text{ pour tout } y \text{ du sous-arbre gauche de } x$$

La seconde condition porte sur l'autre côté :

$$z > x \ \text{ pour tout } z \text{ du sous-arbre droit de } x$$

**Ce que cela représente.**

- **Données.** Les masses des colis triées : 12, 15, 18, 19, 22, 24, 31 kg.
- **Résultat.** L'arbre équilibré a pour racine 19. La recherche de 24 visite 19, puis descend à droite sur 24 : 2 nœuds suffisent. Au pire, elle en visite $h = \log_2(7+1) = 3$.
- **Interprétation.** C'est la structure qui rend la recherche dichotomique efficace sur des données triées en mémoire.

::: demonstration Recherche dans un ABR en O(h)
**Données.** Un ABR de hauteur $h$ contenant la valeur cherchée.

**On cherche.** Le nombre de comparaisons de la recherche.

**Raisonnement.** Démonstration directe.
**Étape 1.** À chaque nœud visité, la propriété d'ordre élimine tout un sous-arbre : on descend soit à gauche, soit à droite.
**Étape 2.** La hauteur diminue de 1 à chaque niveau : on atteint une feuille en au plus $h$ étapes.

**Conclusion.** La recherche réussie (ou l'insertion) coûte au plus $h$ comparaisons, soit $O(h)$ ; arbre équilibré : $O(\log n)$. Analyse d'unités : sans unité.

**Source.** [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf)
:::

| Symbole | Signification | Exemple atelier |
|---|---|---|
| $n$ | nombre de sommets ou de nœuds | 5 postes, 6 dossiers |
| $m$ | nombre d'arêtes | 5 convoyeurs |
| $h$ | hauteur d'un arbre (niveaux) | 3 niveaux pour 6 nœuds |
| $\deg(i)$ | degré du sommet $i$ | $\deg(P) = 3$ |
| $M_{ij}$ | matrice d'adjacence (0/1) | $M_{C1,C2} = 1$ |
| $T_{\text{matrice}}, T_{\text{liste}}$ | tailles des représentations | 25 bits contre 10 entrées |

## Le regard du Système international

Le Système international a 7 unités de base : le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol) et la candela (cd).

Ce chapitre utilise des longueurs en mètres, des durées en secondes et des énergies en joules : $1\,\text{J} = 1\,\text{kg}\cdot\text{m}^2\cdot\text{s}^{-2}$. Les tailles sont en bits, sans dimension ; un octet vaut 8 bits.

**Le trajet d'un colis sur le convoyeur.** Le convoyeur C1 de la cellule de palettisation fait $12\,\text{m}$ de long et avance à $0{,}5\,\text{m}/\text{s}$. Les deux données sont déjà en unités SI (m et m/s) ; on calcule le temps de trajet :

$$t = \frac{d}{v} = \frac{12\,\text{m}}{0{,}5\,\text{m}/\text{s}} = 24\,\text{s}$$

Le robot à ventouses, de puissance $250\,\text{W}$, saisit le colis pendant ces 24 s. Son énergie consommée vaut :

$$E = P \times t = 250\,\text{W} \times 24\,\text{s} = 6\,000\,\text{J} = 6\,\text{kJ}$$

Vérification : $6\,000\,\text{J} \div 24\,\text{s} = 250\,\text{W}$ ✓ et $24\,\text{s} \times 0{,}5\,\text{m}/\text{s} = 12\,\text{m}$ ✓ — les deux conversions bouclent. Si la vitesse avait été donnée en km/h ($1{,}8\,\text{km}/\text{h}$), il aurait fallu convertir **avant** : $1{,}8\,\text{km}/\text{h} = 1800\,\text{m} / 3600\,\text{s} = 0{,}5\,\text{m}/\text{s}$.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $n = 2^h - 1$ | $n$, $h$ sans unité | puissance de 2 moins 1 = entier ✓ |
| $T_{\text{matrice}} = n^2$ | sans unité (bits) | $n \times n$ cases ✓ |
| $\sum_i \deg(i) = 2m$ | sans unité | chaque arête comptée 2 fois ✓ |
| $C = O(n + m)$ | sans unité | sommets + arêtes ✓ |
| $t = d / v$ | $d$ en m, $v$ en m/s | $\text{m} \div (\text{m}/\text{s}) = \text{s}$ ✓ |
| $E = P \times t$ | $P$ en W, $t$ en s | $\text{W} \times \text{s} = \text{J}$ ✓ |

**Règle.** On n'additionne et on n'égale que des grandeurs de **même unité**. On convertit en unités du SI (m, s, kg, W, J) **avant** le calcul. Par exemple, $12\,\text{m} + 24\,\text{s}$ n'a pas de sens.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["ch. 1 : récursivité<br/>et pile d'appels"] --> B["arbres :<br/>parcours récursifs"]
    A --> C["graphes :<br/>matrice, liste"]
    B --> D["ch. 3 : diviser<br/>pour régner"]
    C --> E["ch. 3 : plus courts<br/>chemins (Dijkstra)"]
    D --> F["ch. 8 : calcul<br/>distribué"]
```

Au [chapitre 1](01-recursivite-modularite.md), la récursivité parcourt naturellement un arbre : chaque appel explore un sous-arbre. Ce chapitre donne les structures (arbres, graphes) et les deux parcours fondamentaux (DFS avec une pile, BFS avec une file).

Le [chapitre 3](03-diviser-regner-plus-courts-chemins.md) en fera des algorithmes de recherche et de plus courts chemins ; les [graphes de 1re](../informatique-premiere/07-graphes-parcours-dijkstra.md) avaient déjà posé les bases avec Dijkstra.

# Exemple travaillé

**Parcourir le graphe des postes de la cellule de palettisation depuis C1, en profondeur puis en largeur, et donner les distances en nombre de sauts.** Le graphe a 5 sommets (C1, C2, R, P, S) et 5 arêtes : C1–C2, C1–R, C2–P, R–P, P–S.

**Étape 1, construire la liste d'adjacence.** Chaque arête non orientée est ajoutée aux deux listes de voisins, triées pour un parcours déterministe.

**Étape 2, parcours en profondeur (DFS) avec une pile explicite.** On dépile le sommet, on le marque visité, on empile ses voisins non visités en ordre inverse :

```python run
postes = ["C1", "C2", "R", "P", "S"]
aretes = [("C1","C2"), ("C1","R"), ("C2","P"), ("R","P"), ("P","S")]
voisins = {p: [] for p in postes}
for a, b in aretes:
    voisins[a].append(b)
    voisins[b].append(a)
for p in postes:
    voisins[p].sort()

def dfs(depart):
    pile = [depart]
    visites = []
    while pile:
        sommet = pile.pop()
        if sommet in visites:
            continue
        visites.append(sommet)
        for v in reversed(voisins[sommet]):
            if v not in visites:
                pile.append(v)
    return visites

print("DFS depuis C1 :", dfs("C1"))
```

**Étape 3, parcours en largeur (BFS) avec une file, et distances.** On retire le sommet en tête de file et on enfile les voisins non visités ; la distance d'un sommet est celle de son père plus 1 :

```python run
from collections import deque

postes = ["C1", "C2", "R", "P", "S"]
aretes = [("C1","C2"), ("C1","R"), ("C2","P"), ("R","P"), ("P","S")]
voisins = {p: [] for p in postes}
for a, b in aretes:
    voisins[a].append(b)
    voisins[b].append(a)
for p in postes:
    voisins[p].sort()

def bfs(depart):
    file = [depart]
    visites = [depart]
    while file:
        sommet = file.pop(0)
        for v in voisins[sommet]:
            if v not in visites:
                visites.append(v)
                file.append(v)
    return visites

def bfs_distances(depart):
    dist = {depart: 0}
    file = deque([depart])
    while file:
        s = file.popleft()
        for v in voisins[s]:
            if v not in dist:
                dist[v] = dist[s] + 1
                file.append(v)
    return dist

print("BFS depuis C1 :", bfs("C1"))
print("distances depuis C1 :", bfs_distances("C1"))
```

**Étape 4, comparer les représentations.** La matrice d'adjacence occupe $n^2$ cases, la liste d'adjacence $2m$ entrées :

```python run
postes = ["C1", "C2", "R", "P", "S"]
aretes = [("C1","C2"), ("C1","R"), ("C2","P"), ("R","P"), ("P","S")]
n = len(postes)
mat = [[0]*n for _ in range(n)]
for a, b in aretes:
    i, j = postes.index(a), postes.index(b)
    mat[i][j] = 1
    mat[j][i] = 1
m = len(aretes)
for i, p in enumerate(postes):
    print(p, "degre", sum(mat[i]))
print("somme des degrés =", sum(sum(ligne) for ligne in mat), "= 2m =", 2*m)
print("matrice :", n*n, "bits ; liste :", 2*m, "entrees")
```

![Parcours du graphe de l'atelier depuis C1 : DFS C1, C2, P, R, S et BFS C1, C2, R, P, S ; distances BFS C2 = 1, R = 1, P = 2, S = 3 ; complexité O(n + m)](img/02-parcours.svg)

**Sur le schéma.**

- **Données lues.** DFS = [C1, C2, P, R, S] ; BFS = [C1, C2, R, P, S] ; distances : C2 à 1 saut, R à 1, P à 2 et S à 3.
- **Vérification du calcul.** Degrés : C1 = 2, C2 = 2, R = 2, P = 3, S = 1 ; somme = 10 = 2 × 5 ✓. Matrice 25 bits > liste 10 entrées ✓ (graphe creux).
- **Interprétation.** Le DFS plonge vers P avant de visiter R ; le BFS visite R au même niveau que C2 (1 saut), puis P (2 sauts), puis S (3 sauts). Le poste de stockage S est le plus éloigné de l'entrée C1 : 3 convoyeurs à traverser.

**Étape 5, interpréter pour l'atelier.** Tous les chemins vers S passent par P : une panne de P arrête tout. En revanche, si C2 tombe en panne, les colis passent encore par R, en 3 sauts aussi. Le graphe montre donc quel poste surveiller en premier.

# Pièges classiques

> **Piège classique** : lancer un parcours récursif (DFS) sur un grand arbre sans pile explicite. Au-delà d'environ 1000 appels, Python lève `RecursionError` ([chapitre 1](01-recursivite-modularite.md)). **Détection** : préférer la version itérative avec une pile explicite pour les grandes structures, et réserver la récursivité aux arbres de hauteur modérée.

> **Piège n°2** : choisir la matrice d'adjacence pour un graphe creux. Avec $n = 5$ postes, la matrice (25 bits) reste petite, mais avec $n = 10\,000$ postes et $m = 20\,000$ arêtes, elle occuperait $10^8$ bits , soit 12,5 Mo, contre $4 \times 10^4$ entrées pour la liste. **Détection** : comparer $n^2$ et $2m$ avant de choisir ; graphe creux → liste d'adjacence.

> **Piège n°3** : oublier de marquer les sommets visités dans un parcours de graphe. Sur un graphe avec cycle (C1–C2–P–R–C1 ici), le parcours boucle indéfiniment ou repasse sans cesse. **Détection** : toujours tester « déjà visité ? » avant d'empiler/enfiler, et le marquer au moment de la visite (ou de l'enfilage pour le BFS).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Hauteur d'un arbre binaire complet

**Difficulté : 1/5**

Un arbre binaire plein de hauteur $h$ contient $n = 2^h - 1$ nœuds. Donner la hauteur d'un arbre binaire complet de 15 nœuds, et le nombre de nœuds d'un arbre plein de hauteur 4. Vérifier en Python.

**Solution**

```python run
import math
n = 15
h = math.floor(math.log2(n + 1))
print("arbre de", n, "nœuds : hauteur", h)
print("arbre plein de hauteur 4 :", 2**4 - 1, "noeuds")
print("vérification : 1 + 2 + 4 + 8 =", 1 + 2 + 4 + 8)
```

$h = \log_2(16) = 4$ niveaux, et $2^4 - 1 = 15$ nœuds : les deux formules se répondent. Vérification : $1 + 2 + 4 + 8 = 15$ ✓.

::: demonstration Hauteur et nœuds d'un arbre complet
**Données.** $n = 2^h - 1$.

**On cherche.** $h$ en fonction de $n$.

**Raisonnement.** Démonstration directe.
**Étape 1.** $n + 1 = 2^h$, donc $h = \log_2(n+1)$, entier quand l'arbre est plein.

**Conclusion.** $h = \log_2(n+1)$ niveaux. Analyse d'unités : sans unité.

**Source.** [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf)
:::

## Exercice 2 — Parcours préfixe d'un arbre par liste de fils

**Difficulté : 2/5**

L'arbre des postes est donné par liste de fils : `{"P": ["A", "B"], "A": ["A1", "A2"], "B": ["B1"], "A1": [], "A2": [], "B1": []}`. Écrire la fonction récursive `parcours_prefixe` (on visite le nœud, puis chaque fils de gauche à droite) et donner l'ordre de visite depuis P, ainsi que la hauteur de l'arbre.

**Solution**

```python run
arbre = {"P": ["A", "B"], "A": ["A1", "A2"], "B": ["B1"], "A1": [], "A2": [],
         "B1": []}

def parcours_prefixe(arbre, racine):
    print(racine, end=" ")
    for fils in arbre[racine]:
        parcours_prefixe(arbre, fils)

parcours_prefixe(arbre, "P")
print()

def hauteur(arbre, racine):
    fils = arbre[racine]
    if not fils:
        return 1
    return 1 + max(hauteur(arbre, f) for f in fils)

print("hauteur :", hauteur(arbre, "P"), "niveaux ; nœuds :", len(arbre))
```

Ordre préfixe : P, A, A1, A2, B, B1. Hauteur : 3 niveaux (P → A → A1), 6 nœuds au total.

::: demonstration Hauteur d'un arbre par récursion
**Données.** Un arbre par liste de fils.

**On cherche.** Sa hauteur.

**Raisonnement.** Démonstration par récurrence.
**Étape 1.** Une feuille (liste de fils vide) a hauteur 1.
**Étape 2.** Un nœud de fils $f_1, \dots, f_k$ a pour hauteur $1 + \max$ des hauteurs de ses fils.

**Conclusion.** `hauteur(P) = 1 + max(hauteur(A), hauteur(B)) = 1 + 2 = 3`. Analyse d'unités : sans unité.

**Source.** [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf)
:::

## Exercice 3 — Matrice d'adjacence et degrés

**Difficulté : 3/5**

Construire la matrice d'adjacence du graphe de l'atelier (5 postes, arêtes C1–C2, C1–R, C2–P, R–P, P–S). Donner le degré de chaque poste et vérifier que la somme des degrés vaut $2m$. Quelle taille occupe la matrice ?

**Solution**

```python run
postes = ["C1", "C2", "R", "P", "S"]
aretes = [("C1","C2"), ("C1","R"), ("C2","P"), ("R","P"), ("P","S")]
n = len(postes)
mat = [[0]*n for _ in range(n)]
for a, b in aretes:
    i, j = postes.index(a), postes.index(b)
    mat[i][j] = 1
    mat[j][i] = 1
for i, p in enumerate(postes):
    print(p, "degre", sum(mat[i]))
m = len(aretes)
print("somme des degrés =", sum(sum(ligne) for ligne in mat), "= 2m =", 2*m)
print("taille de la matrice :", n*n, "bits")
```

Degrés : C1 = 2, C2 = 2, R = 2, P = 3, S = 1. Somme = 10 = 2 × 5 ✓. La matrice occupe $n^2 = 25$ bits.

::: demonstration Somme des degrés
**Données.** Graphe non orienté à $m$ arêtes.

**On cherche.** $\sum \deg(i)$.

**Raisonnement.** Démonstration directe.
**Étape 1.** Chaque arête a deux extrémités et compte 1 dans le degré de chacune.

**Conclusion.** La somme vaut $2m = 10$. Analyse d'unités : sans unité.

**Source.** [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf)
:::

## Exercice 4 — Liste d'adjacence et mémoire

**Difficulté : 3/5**

Construire la liste d'adjacence du même graphe et vérifier qu'elle contient $2m$ entrées au total. Comparer avec la matrice d'adjacence : quelle représentation choisir pour ce graphe creux ? Et pour un graphe de $n = 10\,000$ postes avec $m = 20\,000$ arêtes ?

**Solution**

```python run
postes = ["C1", "C2", "R", "P", "S"]
aretes = [("C1","C2"), ("C1","R"), ("C2","P"), ("R","P"), ("P","S")]
voisins = {p: [] for p in postes}
for a, b in aretes:
    voisins[a].append(b)
    voisins[b].append(a)
for p in postes:
    print(p, "->", sorted(voisins[p]))
m = len(aretes)
total = sum(len(v) for v in voisins.values())
print("liste :", total, "entrées = 2m =", 2*m)
print("matrice :", len(postes)**2, "bits")

n2, m2 = 10000, 20000
print("grand graphe : matrice", n2*n2, "bits =", str(n2*n2/8/1e6).replace(".", ","), "Mo ; liste",
      2*m2, "entrees")
```

La liste contient 10 entrées contre 25 bits pour la matrice : pour ce graphe creux ($m = 5 \ll n^2 = 25$), la liste est meilleure. Pour $n = 10\,000$, $m = 20\,000$ : la matrice occuperait $10^8$ bits = 12,5 Mo, contre 40 000 entrées pour la liste. À 8 octets par entrée, cela fait 0,32 Mo : la liste d'adjacence s'impose.

::: demonstration Choix de représentation
**Données.** $n$ sommets, $m$ arêtes.

**On cherche.** La représentation la plus compacte.

**Raisonnement.** Démonstration directe.
**Étape 1.** Matrice : $n^2$ cases, toujours. Liste : $2m$ entrées.
**Étape 2.** La liste gagne dès que $2m < n^2$, c'est-à-dire $m < n^2/2$ (graphe creux).

**Conclusion.** Graphe creux → liste d'adjacence ; graphe dense → matrice. Analyse d'unités : bits et entrées sans dimension SI.

**Source.** [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf)
:::

## Exercice 5 — DFS itératif avec pile explicite

**Difficulté : 4/5**

Réécrire le parcours en profondeur du graphe de l'atelier **sans récursivité**, avec une pile explicite, et donner l'ordre de visite depuis C1. Pourquoi cette version évite-t-elle le `RecursionError` sur un grand graphe ?

**Solution**

```python run
postes = ["C1", "C2", "R", "P", "S"]
aretes = [("C1","C2"), ("C1","R"), ("C2","P"), ("R","P"), ("P","S")]
voisins = {p: [] for p in postes}
for a, b in aretes:
    voisins[a].append(b)
    voisins[b].append(a)
for p in postes:
    voisins[p].sort()

def dfs(depart):
    pile = [depart]
    visites = []
    while pile:
        sommet = pile.pop()
        if sommet in visites:
            continue
        visites.append(sommet)
        for v in reversed(voisins[sommet]):
            if v not in visites:
                pile.append(v)
    return visites

print("DFS itératif depuis C1 :", dfs("C1"))
```

Ordre : [C1, C2, P, R, S]. La pile explicite vit dans le tas (mémoire dynamique), pas dans la pile d'appels de Python : sa taille n'est pas limitée à ~1000. Donc pas de `RecursionError` sur un grand graphe.

::: demonstration DFS itératif = DFS récursif
**Données.** Un graphe et sa liste d'adjacence triée.

**On cherche.** Montrer que la version à pile visite dans le même ordre que la version récursive.

**Raisonnement.** Démonstration directe.
**Étape 1.** La récursion empile implicitement les appels dans l'ordre inverse des fils pour les visiter de gauche à droite.
**Étape 2.** La pile explicite fait la même chose : on empile les voisins en ordre inverse (`reversed`) pour dépiler dans l'ordre direct.

**Conclusion.** Les deux parcours produisent la même séquence de visites. Analyse d'unités : sans unité.

**Source.** [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf)
:::

## Exercice 6 — BFS et distances en nombre de sauts

**Difficulté : 4/5**

Donner l'ordre de visite du BFS depuis C1 et les distances en nombre d'arêtes de chaque poste. Quel poste est le plus éloigné de C1 ? Si chaque convoyeur met 24 s à traverser (12 m à 0,5 m/s), quel est le délai d'approvisionnement de S depuis C1 ?

**Solution**

```python run
from collections import deque

def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

postes = ["C1", "C2", "R", "P", "S"]
aretes = [("C1","C2"), ("C1","R"), ("C2","P"), ("R","P"), ("P","S")]
voisins = {p: [] for p in postes}
for a, b in aretes:
    voisins[a].append(b)
    voisins[b].append(a)
for p in postes:
    voisins[p].sort()

def bfs(depart):
    file = [depart]
    visites = [depart]
    while file:
        sommet = file.pop(0)
        for v in voisins[sommet]:
            if v not in visites:
                visites.append(v)
                file.append(v)
    return visites

def bfs_distances(depart):
    dist = {depart: 0}
    file = deque([depart])
    while file:
        s = file.popleft()
        for v in voisins[s]:
            if v not in dist:
                dist[v] = dist[s] + 1
                file.append(v)
    return dist

print("BFS depuis C1 :", bfs("C1"))
d = bfs_distances("C1")
print("distances :", d)
print("S est à", d["S"], "sauts ; délai =", fr(d["S"] * 24.0, 0), "s")
```

BFS = [C1, C2, R, P, S] ; distances : C2 = 1, R = 1, P = 2, S = 3 sauts. S est le plus éloigné. Si l'on compte 24 s par saut, le délai depuis C1 est de 3 × 24 s = 72 s.

::: demonstration Le BFS donne les plus courts chemins en nombre d'arêtes
**Données.** Un graphe non pondéré et un sommet de départ.

**On cherche.** La distance minimale de chaque sommet.

**Raisonnement.** Démonstration par récurrence sur la distance.
**Étape 1.** Le départ est à distance 0.
**Étape 2.** Si un sommet est découvert depuis un sommet de distance $d$, sa distance est $d+1$ ; le BFS visite par niveaux croissants, donc la première découverte est la plus courte.

**Conclusion.** `dist[v]` = nombre minimal d'arêtes depuis le départ. Analyse d'unités : sans unité pour les sauts, secondes pour le délai.

**Source.** [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf)
:::

## Exercice 7 — Bilan de la cellule de palettisation : arbre + graphe + SI (exercice pivot : automatisme)

**Difficulté : 5/5**

La cellule de palettisation comprend un convoyeur C1 de 12 m à 0,5 m/s et un robot à ventouses de 250 W. Un automate M221 la pilote, et le poste de supervision range la production en arborescence.

On modélise la cellule par un arbre (les exports) et un graphe (les 5 postes C1, C2, R, P, S et leurs 5 convoyeurs).

![Bilan de la cellule de palettisation : 1. l'arbre des exports de l'automate M221 donne 6 colis. 2. le graphe des 5 postes donne S à 3 sauts de C1, matrice 25 bits contre liste 10 entrées. 3. le convoyeur fait 12 m à 0,5 m/s donc 24 s, et le robot consomme 250 W × 24 s = 6000 J](img/02-pivot-cellule.svg)

1. Compter les colis de l'arbre des exports par une fonction récursive.
2. Construire le graphe des postes, calculer les distances BFS depuis C1, et comparer les tailles matrice / liste d'adjacence.
3. Convertir la vitesse du convoyeur en SI si besoin, calculer le temps de trajet d'un colis sur 12 m, puis l'énergie du robot de 250 W pendant ce temps. Vérifier l'homogénéité.

**Rappel.** Au [chapitre 1](01-recursivite-modularite.md), la récursivité parcourt un arbre ou un dictionnaire imbriqué avec un cas de base. En [1re](../informatique-premiere/07-graphes-parcours-dijkstra.md), le parcours en largeur (BFS) donnait les distances en nombre d'arêtes ; il utilisait une file, structure premier entré, premier sorti (FIFO).

**Solution**

```python run
def fr(x, nd=1):
    return format(x, "." + str(nd) + "f").replace(".", ",")

arbo = {"2026-12-02": {"palette_2": 3, "palette_3": 1},
        "2026-12-03": {"palette_4": 2}}
def compter(arbre):
    total = 0
    for v in arbre.values():
        if isinstance(v, dict):
            total += compter(v)
        else:
            total += v
    return total
print("colis sur l'arbre :", compter(arbo))

from collections import deque
postes = ["C1", "C2", "R", "P", "S"]
aretes = [("C1","C2"), ("C1","R"), ("C2","P"), ("R","P"), ("P","S")]
voisins = {p: [] for p in postes}
for a, b in aretes:
    voisins[a].append(b)
    voisins[b].append(a)
def bfs_distances(depart):
    dist = {depart: 0}
    file = deque([depart])
    while file:
        s = file.popleft()
        for v in voisins[s]:
            if v not in dist:
                dist[v] = dist[s] + 1
                file.append(v)
    return dist
d = bfs_distances("C1")
print("distances depuis C1 :", d)
print("poste le plus loin : S a", d["S"], "sauts")
n = len(postes); m = len(aretes)
print("matrice :", n*n, "bits ; liste :", 2*m, "entrees")

print("convoyeur 12 m à 0,5 m/s :", fr(12/0.5, 0), "s")
print("énergie robot 250 W x 24 s =", fr(250.0*24.0, 0), "J")
```

1. L'arbre donne 6 colis (3 + 1 + 2) ✓.
2. Distances depuis C1 : C2 = 1, R = 1, P = 2, S = 3 ; matrice 25 bits contre liste 10 entrées, la liste gagne (graphe creux) ✓.
3. $0{,}5\,\text{m}/\text{s}$ est déjà en SI ; $t = 12\,\text{m} / 0{,}5\,\text{m}/\text{s} = 24\,\text{s}$ ; $E = 250\,\text{W} \times 24\,\text{s} = 6\,000\,\text{J} = 6\,\text{kJ}$. Homogénéité : $\text{m} \div \text{m}/\text{s} = \text{s}$ ✓ et $\text{W} \times \text{s} = \text{J}$ ✓.

::: demonstration Bilan arbre + graphe + grandeurs SI
**Données.** Arborescence de 6 colis, graphe à 5 sommets et 5 arêtes, convoyeur 12 m à 0,5 m/s, robot 250 W.

**On cherche.** Le bilan complet de la cellule.

**Raisonnement.** Démonstration directe.
**Étape 1.** La récursion sur l'arbre compte 3 + 1 + 2 = 6 colis.
**Étape 2.** Le BFS donne les distances 0, 1, 1, 2, 3 ; la liste d'adjacence (2m = 10 entrées) est plus compacte que la matrice ($n^2 = 25$ bits).
**Étape 3.** $t = d/v = 24\,\text{s}$ et $E = P \times t = 6\,000\,\text{J}$, homogène en SI.

**Conclusion.** Bilan : 6 colis, S à 3 sauts, 24 s de trajet, 6 kJ consommés par le robot. Analyse d'unités : J pour l'énergie, s pour le temps, sans unité pour les comptages.

**Source.** [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf)
:::

**Modéliser la cellule par un arbre et un graphe, c'est poser les bonnes représentations pour compter, acheminer et mesurer.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Combien de nœuds compte un arbre binaire plein de 4 niveaux ?
2. Que vaut la somme des degrés d'un graphe de 5 arêtes ?
3. Quelle structure utilise le parcours en largeur ?
4. Quand préférer une liste d'adjacence à une matrice ?
5. Où trouve-t-on les valeurs plus petites que la racine dans un arbre binaire de recherche ?

**Solution**

1. $2^4 - 1 = 15$. À revoir : [Hauteur et nombre de nœuds d'un arbre binaire complet](#hauteur-et-nombre-de-n-uds-d-un-arbre-binaire-complet).
2. $2 \times 5 = 10$. À revoir : [Exercice 3 — Matrice d'adjacence et degrés](#exercice-3-matrice-d-adjacence-et-degres).
3. Une file. À revoir : [Deux façons de parcourir : profondeur d'abord, puis largeur d'abord](#deux-facons-de-parcourir-profondeur-d-abord-puis-largeur-d-abord).
4. Quand le graphe a peu d'arêtes. À revoir : [Exercice 4 — Liste d'adjacence et mémoire](#exercice-4-liste-d-adjacence-et-memoire).
5. Dans le sous-arbre gauche. À revoir : [L'arbre binaire de recherche (ABR)](#l-arbre-binaire-de-recherche-abr).

## L'essentiel

- Un **arbre** est une hiérarchie sans cycle ; arbre binaire plein de hauteur $h$ :
  - $\boldsymbol{n = 2^h - 1}$ nœuds et $\boldsymbol{h = \log_2(n+1)}$ niveaux
- Un **graphe** $G = (S, A)$ se représente par matrice d'adjacence ou liste d'adjacence :
  - $\boldsymbol{T_{\text{matrice}} = n^2}$ bits et $\boldsymbol{T_{\text{liste}} = \sum_i \deg(i) = 2m}$ entrées
- **DFS** (pile, ou récursivité) et **BFS** (file) parcourent tout en :
  - $\boldsymbol{C = O(n + m)}$ ; le BFS donne les distances en nombre d'arêtes
- Un **ABR** ordonne ses nœuds : recherche en $O(h)$, soit $O(\log n)$ si équilibré.
- Image mentale : l'arbre des dossiers tombe de haut en bas (DFS), le graphe des convoyeurs se remplit niveau par niveau (BFS).
- En atelier : l'arbre des exports compte 6 colis, et le poste S est à 3 sauts de C1. Le convoyeur met 24 s, et le robot consomme 6 kJ pendant ce temps.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Représenter une hiérarchie | arbre (liste de fils) | Ce que la notion représente, exercice 2 |
| Représenter des liaisons | matrice $n^2$ bits ou liste $2m$ entrées | Les formules, exercices 3-4 |
| Parcourir en profondeur | DFS avec une pile, $O(n+m)$ | Exemple travaillé, exercice 5 |
| Parcourir en largeur, distances | BFS avec une file | Exemple travaillé, exercice 6 |
| Compter niveaux et nœuds | $n = 2^h - 1$, $h = \log_2(n+1)$ | Les formules, exercice 1 |
| Calculer un trajet et une énergie | $t = d/v$ en s, $E = P \times t$ en J | Le regard du Système international, exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/93/3/spe247_annexe_1158933.pdf) : arbres binaires, arbres binaires de recherche et graphes.
- [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf) : arbres et parcours.
- [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Basic Graph Algorithms », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf) : parcours en profondeur et en largeur.
- [Mathieu Sablik, *Graphes*, cours d'IUT, institut de mathématiques de Toulouse](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf) : vocabulaire des graphes et degrés.
- [Fondation Python, module *collections*, en français](https://docs.python.org/fr/3/library/collections.html) : files avec `deque`.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — arbres binaires et parcours, terminale NSI](https://www.youtube.com/results?search_query=arbres+binaires+parcours+prefixe+infixe+postfixe+NSI+terminale)
- [YouTube — graphes, matrice et liste d'adjacence, BFS DFS](https://www.youtube.com/results?search_query=graphes+matrice+liste+adjacence+BFS+DFS+python+cours)
- [YouTube — arbres binaires de recherche ABR](https://www.youtube.com/results?search_query=arbre+binaire+de+recherche+ABR+python+terminale)
