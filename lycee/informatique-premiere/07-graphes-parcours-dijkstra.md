---
id: Timmy-INF-1RE-GPAR-001
titre: Graphes, parcours et plus courts chemins (Dijkstra)
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, nsi, graphes, parcours, BFS, DFS, Dijkstra, plus court chemin, tas]
ordre: 7
resume: Un graphe modélise des relations : sommets et arêtes (le réseau de la cellule de palettisation, les déplacements d'un chariot). On le parcourt en largeur (BFS, file) ou en profondeur (DFS, pile), et l'algorithme de Dijkstra trouve le plus court chemin pondéré grâce à un tas (heapq), en O((n+m) log n).
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [tris et complexité](05-tris-complexite.md) · [piles, files, arbres](04-structures-donnees-piles-files-arbres.md) · [algorithmes gloutons](06-algorithmes-gloutons.md) · **Sert à** : [réseaux, routage, protocoles](09-reseaux-routage-protocoles.md) · [architecture matérielle et OS](08-architecture-materielle-os.md)

> **Programme officiel** · Programme de spécialité mathématiques de première générale (BO n° 14 du 2 avril 2026) · partie « Algorithmique et programmation » : listes, boucles, fonctions en Python

> **Au-delà du programme** · les graphes et leurs parcours sont au programme de numérique et sciences informatiques (NSI) de terminale. Ce cours les prépare dès la première avec un exemple d'atelier. L'algorithme de Dijkstra éclaire les protocoles de routage étudiés la même année.

**À la fin de ce cours, vous saurez :**

- compter les arêtes d'un graphe (exercice 1) ;
- parcourir un graphe en largeur et en profondeur (exercices 2 et 3) ;
- trouver un cycle et des composantes connexes (exercice 4) ;
- calculer un plus court chemin (exercices 5 et 7) ;
- estimer le coût du calcul (exercice 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un graphe, c'est des sommets reliés par des arêtes

Dans la cellule de palettisation, les équipements sont reliés : l'automate M221 dialogue avec les capteurs du convoyeur, le robot à ventouses et l'IHM (interface homme-machine). Ces liaisons forment un **graphe** : des **sommets** (les équipements) reliés par des **arêtes** (les câbles réseau).

Un graphe peut être **non orienté** (lien dans les deux sens) ou **orienté** (flèche), **pondéré** (chaque arête a un poids : longueur en m, temps en ms, coût en €).

```python run
# graphe non orienté de la cellule, en liste d'adjacence
reseau = {
    "M221": ["convoyeur", "robot", "IHM"],
    "convoyeur": ["M221", "capteur_vitesse", "robot"],
    "robot": ["M221", "convoyeur", "capteur_pression"],
    "IHM": ["M221"],
    "capteur_vitesse": ["convoyeur"],
    "capteur_pression": ["robot"],
}
for sommet, voisins in reseau.items():
    print(sommet, "->", voisins, "(degre", len(voisins), ")")
print("nombre de sommets :", len(reseau))
```

En Python, une **liste d'adjacence** (dictionnaire de listes) ou une **matrice d'adjacence** (tableau $n \times n$) représentent le graphe. La liste d'adjacence est compacte quand le graphe est peu dense.

![Le graphe du réseau de la cellule : 6 sommets (M221, IHM, convoyeur, robot, capteur_vitesse, capteur_pression) et 6 arêtes non orientées ; liste d'adjacence à droite ; degrés : M221, convoyeur, robot = 3, les autres = 1 ; somme des degrés = 12 = 2 × 6](img/07-graphe.svg)

::: facile
Un graphe, c'est des points reliés par des traits.

Les points s'appellent des sommets.

Les traits s'appellent des arêtes.

Ici, les sommets sont les machines de la cellule.

Les arêtes sont les câbles entre elles.
:::

## Parcourir un graphe : en largeur (BFS) et en profondeur (DFS)

Pour explorer un graphe depuis un sommet de départ, deux stratégies :

- **en largeur (BFS)** : on visite d'abord tous les voisins (niveau 1), puis les voisins des voisins (niveau 2)… avec une **file** (`deque`) — comme la propagation d'une onde ;
- **en profondeur (DFS)** : on avance le plus loin possible, puis on revient en arrière (recule) — avec une **pile** ou la récursion.

Le BFS donne le plus court chemin **en nombre de sauts** ; le DFS sert à détecter des cycles, parcourir un labyrinthe, etc.

![BFS contre DFS depuis M221 sur le réseau de la cellule : BFS (file) visite M221, puis convoyeur, robot, IHM (niveau 1), puis les deux capteurs (niveau 2) ; DFS (pile) plonge M221, convoyeur, capteur_vitesse, robot, capteur_pression, IHM](img/07-parcours.svg)

::: facile
Le parcours en largeur visite d'abord les voisins.
Puis il visite les voisins des voisins.
Le parcours en profondeur suit un chemin jusqu'au bout.
Puis il revient au dernier carrefour.
:::

> **À retenir** : graphe = sommets + arêtes, représenté en liste d'adjacence ; BFS (file) explore par niveaux, DFS (pile/récursion) plonge d'abord ; Dijkstra (tas `heapq`) trouve les plus courts chemins pondérés.

# Les formules

## Liste d'adjacence et matrice d'adjacence

Pour $n$ sommets et $m$ arêtes, la liste d'adjacence occupe $O(n + m)$ cases ; la matrice d'adjacence $A$ occupe $O(n^2)$ cases, avec $A_{ij} = 1$ (ou le poids) si l'arête $(i, j)$ existe :

$$A_{ij} = \begin{cases} 1 \text{ (ou } w_{ij}\text{)} & \text{si arête } (i,j) \\ 0 & \text{sinon} \end{cases} \qquad \sum_{i<j} A_{ij} = m$$

**Ce que cela représente.**

- **Données.** Le réseau de la cellule : 6 sommets, 6 arêtes.
- **Méthode.** Liste d'adjacence : 6 clés + 12 voisins au total. Matrice 6×6 = 36 cases, dont 12 non nulles.
- **Résultat.** La liste d'adjacence est plus compacte ici (graphe peu dense) ; la matrice rend le test « y a-t-il une arête ? » immédiat en $O(1)$.
- **Interprétation.** Choisir la représentation selon les opérations : parcours → liste d'adjacence ; test d'arête fréquent → matrice.

## Le parcours en largeur (BFS)

Depuis une source $s$, le BFS attribue à chaque sommet sa **distance en nombre de sauts** $d(v)$ :

$$d(s) = 0 \qquad d(v) = 1 + \min_{u \text{ voisin de } v} d(u)$$

**Ce que cela représente.**

- **Données.** Le réseau de la cellule, source M221.
- **Méthode.** File initialisée avec M221 (d = 0) ; on dépile, on visite, on enfile les voisins non vus avec d+1.
- **Résultat.** M221 : 0 ; convoyeur, robot, IHM : 1 ; capteur_vitesse, capteur_pression : 2.
- **Interprétation.** L'IHM est à 1 saut de l'automate : la liaison est directe.

::: demonstration Le BFS visite par niveaux croissants
**Données.** Un graphe non orienté connexe, une source $s$.

**On cherche.** Montrer que le BFS attribue bien la distance minimale en sauts.

**Raisonnement.** Démonstration par récurrence sur la distance $k$.
**Étape 1, initialisation.** $d(s) = 0$ ✓.
**Étape 2, hérédité.** Supposons tous les sommets de distance $\leq k$ correctement placés. Un sommet $v$ de distance $k+1$ a un voisin $u$ de distance $k$.

Quand $u$ est dépilé (au niveau $k$), $v$ est enfilé avec $d(v) = k+1$ s'il n'a pas été vu avant. Il ne peut pas l'être avec une valeur plus petite, sinon sa distance serait $\leq k$.

**Conclusion.** $d(v)$ = distance minimale en nombre de sauts. Analyse d'unités : sans unité (un nombre de sauts).

**Source.** [Mathieu Sablik, *Graphes*, cours d'IUT, institut de mathématiques de Toulouse](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf)
:::

## L'algorithme de Dijkstra

Pour un graphe **pondéré à poids positifs**, Dijkstra calcule la distance minimale depuis une source $s$ avec un **tas** (min-heap, `heapq` en Python) :

$$d(s) = 0 \qquad d(v) = \min_{u \to v} \big(d(u) + w_{uv}\big)$$

À chaque étape, on extrait du tas le sommet de plus petite distance provisoire (il est **définitif**), et on **relâche** ses voisins : si $d(u) + w_{uv} < d(v)$, on met à jour. Complexité : $O((n + m) \log n)$ avec le tas.

![Dijkstra sur le réseau pondéré de la cellule (poids en ms) : M221 = 0 ; IHM = 5 ms, convoyeur = 12 ms, robot = 20 ms ; puis capteur_vitesse = 15 ms, capteur_pression = 25 ms ; le tas valide les sommets par distance croissante](img/07-dijkstra.svg)

| Symbole | Signification | Exemple atelier |
|---|---|---|
| $G = (S, A)$ | graphe : sommets $S$, arêtes $A$ | réseau de la cellule |
| $d(v)$ | distance minimale depuis la source | 15 ms pour capteur_vitesse |
| $w_{uv}$ | poids de l'arête $u \to v$ | 12 ms, ou 3 m |
| tas (heapq) | file de priorité pour Dijkstra | `heappush` / `heappop` |
| BFS / DFS | parcours en largeur / profondeur | ordre de visite des sommets |

## Le regard du Système international

Les grandeurs de ce chapitre se lisent en unités du SI (BIPM, [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units)) : 7 unités de base. Le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol), la candela (cd).

Ici, les poids $w_{uv}$ du graphe s'expriment en secondes ($\text{s}$) — le superviseur de la cellule les affiche en ms, à convertir — ou en mètres ($\text{m}$) pour des longueurs de câble. Les distances en sauts du BFS sont sans unité.

**Dijkstra sur le réseau de la cellule, poids en millisecondes.** Le superviseur mesure la liaison automate M221 → robot à $20\,\text{ms}$. On convertit en secondes **avant** de lancer Dijkstra :

$$w = 20\,\text{ms} = 20 \times 10^{-3}\,\text{s} = 0{,}020\,\text{s}$$

$$d(\text{robot}) = \min_{u \to v}\big(d(u) + w_{uv}\big) = 0\,\text{s} + 0{,}020\,\text{s} = 0{,}020\,\text{s} \;✓$$

Vérification : $0{,}020\,\text{s} \times 1000 = 20\,\text{ms}$ ✓ — s + s = s, l'homogénéité est respectée.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| $A_{ij} = 1$ (ou $w_{ij}$) | sans unité, ou poids dans l'unité $U$ | 0/1 sans dimension ; poids en s en SI ✓ |
| $\sum_{i<j} A_{ij} = m$ | sans unité | décompte des arêtes = $m$ ✓ |
| $d(s) = 0$, $d(v) = 1 + \min_{u \text{ voisin de } v} d(u)$ (BFS) | sauts, sans unité | $1 + 0 = 1$ saut ✓ |
| $d(v) = \min_{u \to v}\big(d(u) + w_{uv}\big)$ (Dijkstra) | $d$, $w$ en s (SI) | s + s = s : convertir les ms en s avant le calcul ✓ |
| complexité $O((n + m) \log n)$ | sans unité (opérations) | chaque sommet sort du tas une fois ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : $0\,\text{s} + 20\,\text{ms}$ n'a pas de sens sans conversion. Une donnée qui arrive dans une autre unité (ms, m, mm…) se convertit dans l'unité de la formule **avant** tout calcul — jamais après.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Arbres binaires<br/>(ch. 4)"] --> B["Graphes généraux<br/>(ch. 7)"]
    B --> C["BFS (file) / DFS<br/>(pile) (ch. 7)"]
    C --> D["Dijkstra + tas<br/>O((n+m) log n) (ch. 7)"]
    D --> E["Routage réseau :<br/>plus courts chemins (ch. 9)"]
    B --> F["Architecture, OS<br/>(ch. 8)"]
```

[Le chapitre 4](04-structures-donnees-piles-files-arbres.md) organisait les données en arbre (hiérarchie) ; ici le graphe généralise : un sommet peut avoir plusieurs « pères » (pas de racine unique). BFS réutilise la **file**, DFS la **pile** ou la récursion. [Le chapitre 8](08-architecture-materielle-os.md) montrera le matériel qui fait tourner ces algorithmes ; [le chapitre 9](09-reseaux-routage-protocoles.md) appliquera Dijkstra au **routage** des paquets dans un réseau.

# Exemple travaillé

**Quel est le plus court chemin (en temps) entre l'automate M221 et le capteur de pression du robot à ventouses ?** Réseau pondéré (poids en ms) :

```text
M221 —12— convoyeur —3— capteur_vitesse
M221 —20— robot —5— capteur_pression
M221 —5— IHM
convoyeur —8— robot
```

**Étape 1, écrire le graphe pondéré en Python (liste d'adjacence avec poids).**

```python run
import heapq

def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

graphe = {
    "M221": [("convoyeur", 12), ("robot", 20), ("IHM", 5)],
    "convoyeur": [("M221", 12), ("capteur_vitesse", 3), ("robot", 8)],
    "robot": [("M221", 20), ("capteur_pression", 5), ("convoyeur", 8)],
    "IHM": [("M221", 5)],
    "capteur_vitesse": [("convoyeur", 3)],
    "capteur_pression": [("robot", 5)],
}

def dijkstra(g, source):
    n = len(g)
    dist = {s: float("inf") for s in g}
    dist[source] = 0
    prec = {s: None for s in g}
    tas = [(0, source)]
    vus = set()
    while tas:
        d, u = heapq.heappop(tas)
        if u in vus:
            continue
        vus.add(u)
        for v, w in g[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                prec[v] = u
                heapq.heappush(tas, (dist[v], v))
    return dist, prec

dist, prec = dijkstra(graphe, "M221")
for s in sorted(dist):
    print(s, ":", fr(dist[s], 0), "ms")

# chemin de M221 à capteur_pression
chemin = []
s = "capteur_pression"
while s is not None:
    chemin.append(s)
    s = prec[s]
chemin.reverse()
print("chemin :", " → ".join(chemin), "=", fr(dist["capteur_pression"], 0),
      "ms")
```

**Étape 2, dérouler Dijkstra à la main.** Initialisation : M221 = 0, les autres = $\infty$. On valide M221 (0) et on relâche : IHM = 5, convoyeur = 12, robot = 20. Tas : (5, IHM), (12, convoyeur), (20, robot).

On valide IHM (5) : pas de voisin utile. On valide convoyeur (12) : capteur_vitesse = 15, robot = min(20, 12+8=20) = 20. On valide capteur_vitesse (15) : rien de mieux. On valide robot (20) : capteur_pression = 25. On valide enfin capteur_pression (25).

**Étape 3, lire le résultat.** Distances : M221 = 0, IHM = 5 ms, convoyeur = 12 ms, capteur_vitesse = 15 ms, robot = 20 ms, capteur_pression = 25 ms. Chemin : M221 → convoyeur → robot → capteur_pression (12 + 8 + 5 = 25 ms), ou M221 → robot → capteur_pression (20 + 5 = 25 ms) : deux chemins de même longueur 25 ms.

![Réseau pondéré de la cellule et distances de Dijkstra depuis M221 : IHM 5 ms, convoyeur 12 ms, capteur_vitesse 15 ms, robot 20 ms, capteur_pression 25 ms (deux chemins équivalents)](img/07-exemple-dijkstra.svg)

**Sur le schéma.**

- **Lecture.** Le capteur de pression est à 25 ms de M221 ; le chemin direct M221 → robot → capteur_pression fait 20 + 5 = 25 ms ✓.
- **Vérification.** L'autre chemin M221 → convoyeur → robot → capteur_pression fait 12 + 8 + 5 = 25 ms ✓ : égalité, les deux sont optimaux.
- **Interprétation.** Aucun chemin ne fait moins de 25 ms : passer par l'IHM (5 ms) ne mène nulle part ailleurs.

**Étape 4, interpréter pour l'atelier.** La supervision de la pression de ventouse (en Pa) atteint l'automate en 25 ms : c'est le temps de trajet du message. Il s'ajoute au temps de calcul de l'automate. Si la cellule exige un trajet de moins de 10 ms, il faudra un câble direct M221 ↔ capteur_pression.

# Pièges classiques

> **Piège classique** : lancer Dijkstra sur un graphe avec des poids **négatifs**. Dijkstra suppose $w \geq 0$ ; avec un poids négatif, une distance « définitive » peut diminuer ensuite → résultat faux. **Détection** : si des poids négatifs existent, utiliser Bellman-Ford ($O(nm)$).

> **Piège n°2** : confondre BFS et Dijkstra. Le BFS compte les **sauts** (arêtes non pondérées) ; Dijkstra additionne les **poids**. Sur un graphe pondéré, le chemin en moins de sauts n'est pas le plus court en temps. **Détection** : arêtes avec des poids → Dijkstra ; arêtes sans poids → BFS suffit.

> **Piège n°3** : oublier de vérifier `if u in vus: continue` dans Dijkstra. Sans ce test, un sommet peut être traité plusieurs fois (le tas contient des distances obsolètes) : le résultat reste souvent juste, mais le coût augmente. **Détection** : marquer un sommet comme vu à l'extraction du tas, pas à l'insertion.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Degrés et nombre d'arêtes

**Difficulté : 1/5**

On reprend le graphe non orienté de la cellule : M221, convoyeur, robot, IHM, capteur_vitesse, capteur_pression. Ses arêtes sont M221–convoyeur, M221–robot, M221–IHM, convoyeur–capteur_vitesse, convoyeur–robot, robot–capteur_pression. Donner le degré de chaque sommet et le nombre total d'arêtes $m$. Vérifier que $\sum \deg(v) = 2m$.

**Solution**

Degrés : M221 = 3, convoyeur = 3, robot = 3, IHM = 1, capteur_vitesse = 1, capteur_pression = 1. Somme = 12 = 2×6 → $m = 6$ arêtes.

```python run
reseau = {
    "M221": ["convoyeur", "robot", "IHM"],
    "convoyeur": ["M221", "capteur_vitesse", "robot"],
    "robot": ["M221", "convoyeur", "capteur_pression"],
    "IHM": ["M221"],
    "capteur_vitesse": ["convoyeur"],
    "capteur_pression": ["robot"],
}
degres = {s: len(v) for s, v in reseau.items()}
print("degrés :", degres)
print("somme des degrés =", sum(degres.values()), "= 2m → m =",
      sum(degres.values()) // 2, "arêtes")
```

::: demonstration
**Données.** Un graphe non orienté $G = (S, A)$.

**On cherche.** La relation entre degrés et nombre d'arêtes.

**Raisonnement.** Démonstration directe : chaque arête {u, v} contribue 1 au degré de u et 1 à celui de v.

**Conclusion.** $\sum_{v \in S} \deg(v) = 2m$. Analyse d'unités : sans unité.

**Source.** [Mathieu Sablik, *Graphes*, cours d'IUT, institut de mathématiques de Toulouse](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf)
:::

## Exercice 2 — Parcours en largeur (BFS)

**Difficulté : 2/5**

Faire le BFS du réseau de la cellule depuis M221 : donner l'ordre de visite et la distance (en sauts) de chaque sommet. Implémenter avec une `deque`.

**Solution**

Ordre : M221 (0), puis convoyeur, robot, IHM (1), puis capteur_vitesse, capteur_pression (2).

```python run
from collections import deque

reseau = {
    "M221": ["convoyeur", "robot", "IHM"],
    "convoyeur": ["M221", "capteur_vitesse", "robot"],
    "robot": ["M221", "convoyeur", "capteur_pression"],
    "IHM": ["M221"],
    "capteur_vitesse": ["convoyeur"],
    "capteur_pression": ["robot"],
}

def bfs(g, source):
    dist = {source: 0}
    file = deque([source])
    ordre = []
    while file:
        u = file.popleft()
        ordre.append((u, dist[u]))
        for v in g[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                file.append(v)
    return ordre, dist

ordre, dist = bfs(reseau, "M221")
for s, d in ordre:
    print(s, "visité a", d, "saut(s)")
```

::: demonstration
**Données.** Graphe non orienté connexe, source $s$.

**On cherche.** L'ordre et les distances du BFS.

**Raisonnement.** Démonstration directe : la file garantit que les sommets de distance $k$ sont traités avant ceux de distance $k+1$ (FIFO).

**Conclusion.** L'ordre de visite est par niveaux croissants ; $d(v)$ = nombre minimal de sauts. Analyse d'unités : sauts.

**Source.** [Mathieu Sablik, *Graphes*, cours d'IUT, institut de mathématiques de Toulouse](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf)
:::

## Exercice 3 — Parcours en profondeur (DFS)

**Difficulté : 3/5**

Faire le DFS du même réseau depuis M221 (voisins pris dans l'ordre de la liste). Donner l'ordre de visite. L'implémenter en récursif.

**Solution**

DFS récursif : M221 → convoyeur → capteur_vitesse (retour) → robot → capteur_pression (retour) → (M221 déjà vu) → IHM. Ordre : M221, convoyeur, capteur_vitesse, robot, capteur_pression, IHM.

```python run
reseau = {
    "M221": ["convoyeur", "robot", "IHM"],
    "convoyeur": ["M221", "capteur_vitesse", "robot"],
    "robot": ["M221", "convoyeur", "capteur_pression"],
    "IHM": ["M221"],
    "capteur_vitesse": ["convoyeur"],
    "capteur_pression": ["robot"],
}

def dfs(g, source):
    vus = []
    def explore(u):
        vus.append(u)
        for v in g[u]:
            if v not in vus:
                explore(v)
    explore(source)
    return vus

print("DFS depuis M221 :", dfs(reseau, "M221"))
```

::: demonstration
**Données.** Graphe $G$, source $s$.

**On cherche.** La définition du DFS.

**Raisonnement.** Démonstration directe : on visite un sommet, puis on explore récursivement chaque voisin non vu ; la pile des appels joue le rôle de pile explicite.

**Conclusion.** Le DFS plonge le long d'une branche avant de revenir (backtracking). Analyse d'unités : sans unité.

**Source.** [Mathieu Sablik, *Graphes*, cours d'IUT, institut de mathématiques de Toulouse](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf)
:::

## Exercice 4 — Composantes connexes et cycle

**Difficulté : 3/5**

1. Donner les composantes connexes du graphe suivant : {a–b, b–c, d–e} (deux composantes : {a, b, c} et {d, e}). 2. Sur le graphe de la cellule, y a-t-il un cycle ? Lequel ?

**Solution**

1. Deux composantes connexes : {a, b, c} et {d, e}. 2. Oui : M221 – convoyeur – robot – M221 est un cycle de longueur 3.

```python run
g1 = {"a": ["b"], "b": ["a", "c"], "c": ["b"], "d": ["e"], "e": ["d"]}

def composantes(g):
    vus = set()
    comps = []
    for s in g:
        if s not in vus:
            comp = []
            pile = [s]
            vus.add(s)
            while pile:
                u = pile.pop()
                comp.append(u)
                for v in g[u]:
                    if v not in vus:
                        vus.add(v)
                        pile.append(v)
            comps.append(sorted(comp))
    return comps

print("composantes de g1 :", composantes(g1))

reseau = {
    "M221": ["convoyeur", "robot", "IHM"],
    "convoyeur": ["M221", "capteur_vitesse", "robot"],
    "robot": ["M221", "convoyeur", "capteur_pression"],
    "IHM": ["M221"],
    "capteur_vitesse": ["convoyeur"],
    "capteur_pression": ["robot"],
}
print("composantes du réseau :", composantes(reseau),
      "(une seule : le graphe est connexe)")
print("cycle M221-convoyeur-robot-M221 : 3 arêtes referment la boucle")
```

::: demonstration
**Données.** Un graphe non orienté $G$.

**On cherche.** Ses composantes connexes.

**Raisonnement.** Démonstration directe : un parcours (DFS ou BFS) depuis un sommet visite exactement sa composante connexe ; on recommence depuis chaque sommet non vu.

**Conclusion.** Les composantes forment une partition des sommets. Analyse d'unités : sans unité.

**Source.** [Mathieu Sablik, *Graphes*, cours d'IUT, institut de mathématiques de Toulouse](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf)
:::

## Exercice 5 — Dijkstra sur un petit graphe pondéré

**Difficulté : 4/5**

Le graphe est pondéré (poids en m) et non orienté. Ses arêtes sont : A–B (4), A–C (2), B–C (1), B–D (5), C–D (8), C–E (10), D–E (2), D–F (6), E–F (3). Calculer les distances depuis A avec Dijkstra (tas) et donner le plus court chemin A → F.

**Solution**

Distances depuis A : A = 0, C = 2, B = 3 (par C), D = 8 (par B), E = 10 (par D), F = 13 (par E). Le plus court chemin est A → C → B → D → E → F, soit $2 + 1 + 5 + 2 + 3 = 13$ m. Par D directement, on trouve $8 + 6 = 14$ m : c'est plus long.

```python run
import heapq

g = {
    "A": [("B", 4), ("C", 2)],
    "B": [("A", 4), ("C", 1), ("D", 5)],
    "C": [("A", 2), ("B", 1), ("D", 8), ("E", 10)],
    "D": [("B", 5), ("C", 8), ("E", 2), ("F", 6)],
    "E": [("C", 10), ("D", 2), ("F", 3)],
    "F": [("D", 6), ("E", 3)],
}

def dijkstra(g, source):
    dist = {s: float("inf") for s in g}
    dist[source] = 0
    prec = {s: None for s in g}
    tas = [(0, source)]
    vus = set()
    while tas:
        d, u = heapq.heappop(tas)
        if u in vus:
            continue
        vus.add(u)
        for v, w in g[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                prec[v] = u
                heapq.heappush(tas, (dist[v], v))
    return dist, prec

dist, prec = dijkstra(g, "A")
for s in sorted(dist):
    print(s, "=", dist[s], "m")
chemin = []
s = "F"
while s is not None:
    chemin.append(s)
    s = prec[s]
print("chemin A → F :", " → ".join(reversed(chemin)), "=", dist["F"], "m")
```

::: demonstration
**Données.** Graphe pondéré à poids positifs, source $s$.

**On cherche.** La correction de Dijkstra.

**Raisonnement.** Démonstration par récurrence sur le nombre de sommets validés.
**Étape 1.** Le premier sommet extrait du tas est $s$ avec $d(s) = 0$ ✓.
**Étape 2, hérédité.** Soit $u$ le prochain sommet extrait, de distance provisoire minimale. Un autre chemin vers $u$ quitte forcément les sommets validés par un sommet $x$ encore dans le tas. La distance de $x$ est au moins égale à celle de $u$. Les poids étant positifs, la suite du chemin ne peut que l'allonger : $d(u)$ est définitive.

**Conclusion.** Dijkstra calcule les distances minimales. Analyse d'unités : m (poids en mètres).

**Source.** [Mathieu Sablik, *Graphes*, cours d'IUT, institut de mathématiques de Toulouse](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf)
:::

## Exercice 6 — Complexité de Dijkstra

**Difficulté : 4/5**

Avec un tas (`heapq`), chaque sommet est inséré au plus une fois par arête entrante et extrait une fois : combien d'opérations de tas au total, et quelle complexité $O((n+m)\log n)$ ? Comparer avec une implémentation sans tas (recherche du minimum linéaire) en $O(n^2 + m)$.

**Solution**

Avec tas : au plus $2m$ insertions et $n$ extractions, chaque opération en $O(\log n)$ → $O((n + m) \log n)$. Sans tas : à chaque étape, on cherche le min parmi $n$ sommets en $O(n)$, $n$ fois → $O(n^2 + m)$ (la matrice d'adjacence va avec).

Pour un graphe dense ($m \approx n^2$), $O(n^2)$ sans tas est parfois meilleur ; pour un graphe creux (réseau de la cellule : $m \ll n^2$), le tas gagne largement.

```python run
import heapq
import math

def cout_tas(n, m):
    return (n + m) * math.ceil(math.log2(n + 1))

def cout_sans_tas(n, m):
    return n * n + m

for n, m in ((6, 6), (1000, 3000), (10000, 30000)):
    print("n =", n, ", m =", m, ": tas ~", cout_tas(n, m), "ops ; sans tas ~",
          cout_sans_tas(n, m), "ops")
```

::: demonstration
**Données.** Graphe à $n$ sommets, $m$ arêtes.

**On cherche.** La complexité de Dijkstra avec tas.

**Raisonnement.** Démonstration directe.
**Étape 1.** Chaque arête provoque au plus une relâche → une insertion dans le tas : $O(m \log n)$.
**Étape 2.** Chaque sommet est extrait au plus une fois : $O(n \log n)$.

**Conclusion.** $O((n + m) \log n)$. Analyse d'unités : sans unité (nombre d'opérations).

**Source.** [Mathieu Sablik, *Graphes*, cours d'IUT, institut de mathématiques de Toulouse](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf)
:::

## Exercice 7 — Plus court chemin dans le réseau de la cellule de palettisation (exercice pivot : graphes)

**Difficulté : 5/5**

Le réseau industriel de la cellule de palettisation relie : automate M221, IHM de supervision, convoyeur, robot à ventouses, capteur de vitesse, capteur de pression. Liaisons (non orientées, poids = temps de transmission en ms) : M221–IHM : 5 ; M221–convoyeur : 12 ; M221–robot : 20 ; convoyeur–capteur_vitesse : 3 ; convoyeur–robot : 8 ; robot–capteur_pression : 5.

![Le réseau de la cellule de palettisation : M221 au centre, relié à l'IHM (5 ms), au convoyeur (12 ms) et au robot (20 ms) ; le convoyeur au capteur de vitesse (3 ms) et au robot (8 ms) ; le robot au capteur de pression (5 ms). Plus court chemin M221 → capteur_pression : 25 ms (deux chemins équivalents)](img/07-pivot-reseau.svg)

1. Donner le graphe (liste d'adjacence pondérée). Combien de sommets, d'arêtes ?
2. Faire le BFS depuis M221 : distances en nombre de sauts.
3. Faire Dijkstra depuis M221 : distances en ms, et le plus court chemin vers chaque sommet. Y a-t-il plusieurs chemins optimaux vers capteur_pression ?

**Rappel.** [Le chapitre 4](04-structures-donnees-piles-files-arbres.md) a posé la file (BFS) et la pile (DFS) ; [le chapitre 6](06-algorithmes-gloutons.md) a présenté les algorithmes gloutons. Dijkstra en est un : il valide le sommet le plus proche, comme on prenait le plus gros billet.

**Solution**

1. 6 sommets, 6 arêtes (liste d'adjacence pondérée dans le code).
2. BFS : M221 = 0 saut ; IHM, convoyeur, robot = 1 ; capteur_vitesse, capteur_pression = 2.
3. Dijkstra : IHM = 5 ms ; convoyeur = 12 ms ; capteur_vitesse = 15 ms ; robot = 20 ms ; capteur_pression = 25 ms. Deux chemins optimaux vers capteur_pression : M221→robot→capteur_pression (20+5 = 25) et M221→convoyeur→robot→capteur_pression (12+8+5 = 25).

```python run
import heapq
from collections import deque

def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

g = {
    "M221": [("IHM", 5), ("convoyeur", 12), ("robot", 20)],
    "IHM": [("M221", 5)],
    "convoyeur": [("M221", 12), ("capteur_vitesse", 3), ("robot", 8)],
    "capteur_vitesse": [("convoyeur", 3)],
    "robot": [("M221", 20), ("convoyeur", 8), ("capteur_pression", 5)],
    "capteur_pression": [("robot", 5)],
}
n = len(g)
m = sum(len(v) for v in g.values()) // 2
print("sommets :", n, "; arêtes :", m)

# BFS : distances en sauts
def bfs(g, source):
    dist = {source: 0}
    file = deque([source])
    while file:
        u = file.popleft()
        for v, _w in g[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                file.append(v)
    return dist

d_sauts = bfs(g, "M221")
print("BFS (sauts) :", {k: d_sauts[k] for k in sorted(d_sauts)})

# Dijkstra : distances en ms + prédécesseurs
def dijkstra(g, source):
    dist = {s: float("inf") for s in g}
    dist[source] = 0
    prec = {s: [] for s in g}
    tas = [(0, source)]
    vus = set()
    while tas:
        d, u = heapq.heappop(tas)
        if u in vus:
            continue
        vus.add(u)
        for v, w in g[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                prec[v] = [u]
                heapq.heappush(tas, (dist[v], v))
            elif d + w == dist[v]:
                prec[v].append(u)
    return dist, prec

dist, prec = dijkstra(g, "M221")
for s in sorted(dist):
    print("Dijkstra :", s, "=", fr(dist[s], 0), "ms via", prec[s])
print("capteur_pression : deux chemins optimaux (25 ms) via",
      prec["capteur_pression"])
```

::: demonstration
**Données.** Réseau de la cellule, 6 sommets, 6 arêtes, poids en ms positifs.

**On cherche.** Les distances minimales depuis M221.

**Raisonnement.** Démonstration directe (Dijkstra, exercice 5) : on valide par distance croissante ; les poids positifs garantissent la définitivité.
**Étape 1.** BFS : distances en sauts (0, 1, 1, 1, 2, 2).
**Étape 2.** Dijkstra : IHM 5, convoyeur 12, capteur_vitesse 15, robot 20, capteur_pression 25 ms.
**Étape 3.** capteur_pression a deux prédécesseurs à 20 ms (robot via 20, ou convoyeur+robot à 12+8) : deux chemins de 25 ms.

**Conclusion.** Distances : 0, 5, 12, 15, 20, 25 ms ; le plus court chemin vers le capteur de pression vaut 25 ms. Analyse d'unités : ms (1 ms = 10⁻³ s, unité SI de base la seconde).

**Source.** [Mathieu Sablik, *Graphes*, cours d'IUT, institut de mathématiques de Toulouse](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf)
:::

**Dans le réseau de la cellule, le plus court chemin se calcule avec Dijkstra : ici 25 ms pour atteindre le capteur de pression.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Un graphe a 5 arêtes. Combien vaut la somme des degrés ?
2. Quelle structure le parcours en largeur utilise-t-il ?
3. Que compte le parcours en largeur ?
4. Quelle condition Dijkstra impose-t-il aux poids ?
5. Quel sommet Dijkstra valide-t-il à chaque étape ?

**Solution**

1. $2 \times 5 = 10$. À revoir : [Exercice 1 — Degrés et nombre d'arêtes](#exercice-1-degres-et-nombre-d-aretes).
2. Une file. À revoir : [Le parcours en largeur (BFS)](#le-parcours-en-largeur-bfs).
3. Le nombre d'arêtes, appelées aussi sauts. À revoir : [Pièges classiques](#pieges-classiques).
4. Ils sont positifs ou nuls. À revoir : [L'algorithme de Dijkstra](#l-algorithme-de-dijkstra).
5. Le plus proche du départ parmi ceux qui restent. À revoir : [L'algorithme de Dijkstra](#l-algorithme-de-dijkstra).

## L'essentiel

- Graphe $G = (S, A)$ : sommets, arêtes ; représentations : **liste d'adjacence** ($O(n+m)$) ou **matrice** ($O(n^2)$) :
  - $\boldsymbol{\sum_{v \in S} \deg(v) = 2m}$
- **BFS** (file `deque`) : parcours par niveaux, distance en sauts $d(v) = 1 + \min d(u)$ ; **DFS** (pile ou récursion) : on plonge d'abord.
- **Dijkstra** (tas `heapq`, poids $\geq 0$) : plus courts chemins pondérés :
  - $\boldsymbol{d(v) = \min_{u \to v} (d(u) + w_{uv})}$ · complexité $\boldsymbol{O((n+m)\log n)}$
- Pièges : poids négatifs → Bellman-Ford ; graphe pondéré → Dijkstra (pas BFS) ; sommet validé une seule fois (`vus`).
- Image mentale : BFS = onde qui s'étend, DFS = on avance jusqu'au bout puis on revient, Dijkstra = on valide le plus proche d'abord.
- En atelier GMP : réseau de la cellule de palettisation (M221, IHM, convoyeur, robot, capteurs) ; plus court chemin = temps de transmission en ms.

# Récapitulatif / antisèche

| Ce que je veux faire | Algorithme / code | Complexité | Section |
|---|---|---|---|
| Degrés, arêtes | $\sum \deg(v) = 2m$ | $O(n+m)$ | Exercice 1 |
| Parcours par niveaux | BFS + `deque` | $O(n+m)$ | Exercice 2 |
| Parcours en profondeur | DFS récursif | $O(n+m)$ | Exercice 3 |
| Composantes connexes | DFS depuis chaque sommet non vu | $O(n+m)$ | Exercice 4 |
| Plus court chemin pondéré | Dijkstra + `heapq` | $O((n+m)\log n)$ | Exercice 5 |
| Comparer les coûts | tas vs recherche linéaire | $O((n+m)\log n)$ vs $O(n^2+m)$ | Exercice 6 |
| Réseau de la cellule | BFS + Dijkstra | $O((n+m)\log n)$ | Exercice 7 (pivot) |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/93/3/spe247_annexe_1158933.pdf) : graphes, parcours et chemins.
- [Mathieu Sablik, *Graphes*, cours d'IUT, institut de mathématiques de Toulouse](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf) : parcours et plus courts chemins.
- [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Basic Graph Algorithms », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/05-graphs.pdf) : parcours en largeur et en profondeur.
- [Jeff Erickson, *Algorithms*, université de l'Illinois, chapitre « Shortest Paths », en anglais](https://jeffe.cs.illinois.edu/teaching/algorithms/book/08-sssp.pdf) : algorithme de Dijkstra.
- [Fondation Python, module *heapq*, en français](https://docs.python.org/fr/3/library/heapq.html) : tas en Python.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — graphes BFS DFS en Python, première NSI](https://www.youtube.com/results?search_query=parcours+graphe+BFS+DFS+Python+deque+cours+NSI+premiere)
- [YouTube — algorithme de Dijkstra expliqué avec tas, première NSI](https://www.youtube.com/results?search_query=algorithme+Dijkstra+tas+heapq+explique+NSI+premiere)
