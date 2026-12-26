---
id: Timmy-INF-1RE-SDON-001
titre: Piles, files, arbres et parcours de structures en mémoire
niveau: avance
classe: Première
filiere: [lycée]
tags: [premiere, nsi, structures de données, pile, file, arbre, parcours, LIFO, FIFO]
ordre: 4
resume: En mémoire, on organise les données en structures : la pile (dernier entré, premier sorti — LIFO), la file (premier entré, premier sorti — FIFO, comme le convoyeur), et l'arbre (hierarchie de décisions, parcourue en préfixe, infixe, postfixe ou en largeur). Python les réalise avec list, collections.deque et des dictionnaires.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [listes, dictionnaires, tuples en 2de](../informatique-seconde/02-python-listes-dictionnaires-tuples.md) · [SQL : agrégats et groupes](03-sql-agregats-groupes.md) · **Sert à** : [tris et complexité](05-tris-complexite.md) · [graphes et plus courts chemins](07-graphes-parcours-dijkstra.md)

> **Programme officiel** · Programme de spécialité mathématiques de première générale (BO n° 14 du 2 avril 2026) · partie « Algorithmique et programmation » : listes en Python, fonctions, boucles

> **Au-delà du programme** · les piles, les files et les arbres sont au programme de numérique et sciences informatiques (NSI) de terminale. Ce cours les prépare dès la première avec un exemple d'atelier.

**À la fin de ce cours, vous saurez :**

- prévoir l'ordre de sortie d'une pile (exercice 1) ;
- prévoir l'ordre de sortie d'une file (exercice 2) ;
- parcourir un arbre (exercices 3 et 4) ;
- calculer la taille et la hauteur d'un arbre (exercice 5) ;
- programmer une décision et une simulation (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier), relisez ce qui manque, puis finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## La pile : dernier entré, premier sorti (LIFO)

Une **pile** (stack) fonctionne comme une pile d'assiettes : on pose (`push`) et on retire (`pop`) **par le même côté**, le dessus. Le dernier élément entré est le premier sorti : c'est la règle **LIFO** (Last In, First Out).

Dans la cellule de palettisation, la pile des palettes terminées fonctionne ainsi : la dernière palette posée sur le transpalette est la première évacuée. En Python, une `list` fait pile : `p.append(x)` empile, `p.pop()` dépile (retire et renvoie le dernier élément).

```python run
pile = []
for palette in ("palette 1", "palette 2", "palette 3"):
    pile.append(palette)
    print("on empile", palette, "→ pile :", pile)
while pile:
    print("on dépile :", pile.pop())
```

::: facile
Une pile de livres a un seul côté utile : le dessus.
On pose un livre dessus.
On reprend celui du dessus.
Le dernier posé sort le premier.
:::

## La file : premier entré, premier sorti (FIFO)

Une **file** (queue) fonctionne comme la file d'attente au guichet — ou comme le **convoyeur** de la cellule : le premier colis arrivé est le premier traité. C'est la règle **FIFO** (First In, First Out).

On ajoute (`enqueue`) à l'arrière et on retire (`dequeue`) à l'avant. En Python, `collections.deque` est fait pour cela : `d.append(x)` ajoute à droite, `d.popleft()` retire à gauche.

```python run
from collections import deque

file_convoyeur = deque()
for colis in ("colis 101", "colis 102", "colis 104"):
    file_convoyeur.append(colis)
    print("arrivee", colis, "→ file :", list(file_convoyeur))
while file_convoyeur:
    print("le robot prend :", file_convoyeur.popleft())
```

::: facile
Une pile, c'est une pile d'assiettes.

On pose et on retire par le dessus.

Le dernier arrivé repart le premier (lifo).

Une file, c'est le convoyeur de l'atelier.

Le premier arrivé part le premier (fifo).
:::

## L'arbre : une hiérarchie de décisions

Un **arbre** organise les données en niveaux : un **nœud** racine, des nœuds fils, des feuilles (sans fils). Un **arbre binaire** a au plus 2 fils par nœud (gauche et droite). L'arbre de décision du robot à ventouses est binaire : « masse > 20 kg ? » — oui → ventouse forte (dépression plus grande, en Pa) ; non → ventouse standard.

```python run
arbre = {
    "question": "masse > 20 kg ?",
    "oui": {"action": "ventouse forte (pression 80 kPa)", "fils": []},
    "non": {"action": "ventouse standard (pression 60 kPa)", "fils": []},
}
for masse in (18, 24):
    branche = "oui" if masse > 20 else "non"
    print("colis de", masse, "kg →", arbre[branche]["action"])
```

![À gauche une pile (LIFO : on empile et on dépile par le dessus ; sortie : palette 3, 2, 1). Au centre une file (FIFO : entrée à droite, sortie à gauche ; le convoyeur : 101, 102, 104 sortent dans l'ordre). À droite un arbre binaire de décision : « masse > 20 kg ? » oui/non](img/04-pile-file-arbre.svg)

::: facile
Un arbre commence par une racine.
Chaque question ouvre deux branches.
On suit une branche selon la réponse.
Au bout, on trouve une feuille : la décision.
:::

> **À retenir** : pile = LIFO (par le dessus), file = FIFO (par l'avant), arbre = hiérarchie parcourue nœud par nœud ; en Python : `list.append/pop`, `collections.deque`, dictionnaires emboîtés.

# Les formules

## Pile et file : les opérations et leur ordre

Pour une pile $P$ et une file $F$, après les opérations successives « ajouter $a_1$, puis $a_2$, puis $a_3$ » :

$$\text{pile : } \texttt{pop}(P) = a_3 \text{ (dernier entré, premier sorti)} \qquad \text{file : } \texttt{dequeue}(F) = a_1 \text{ (premier entré, premier sorti)}$$

**Ce que cela représente.**

- **Données.** Trois palettes empilées dans l'ordre 1, 2, 3 ; trois colis arrivés dans l'ordre 101, 102, 104 sur le convoyeur.
- **Méthode.** La pile ne connaît que son sommet ; la file connaît sa tête et sa queue.
- **Résultat.** Dépiler donne 3, 2, 1 ; retirer de la file donne 101, 102, 104.
- **Interprétation.** L'ordre de sortie dépend de la structure, pas de l'ordre d'arrivée : LIFO inverse, FIFO conserve.

::: demonstration LIFO : la pile inverse l'ordre
**Données.** Une pile vide $P$ et des éléments $a_1, a_2, \dots, a_n$ empilés dans cet ordre.

**On cherche.** L'ordre de sortie des $n$ dépilements.

**Raisonnement.** Démonstration par récurrence sur $n$.
**Étape 1, initialisation.** Pour $n = 1$ : on empile $a_1$, on dépile $a_1$ — l'ordre de sortie est $(a_1)$ ✓.
**Étape 2, hérédité.** Supposons la propriété vraie au rang $n-1$. On empile $a_1, \dots, a_{n-1}$ (la pile contient $a_1$ en bas, $a_{n-1}$ en haut), puis on empile $a_n$ : le sommet est $a_n$. Le premier `pop` renvoie $a_n$. Les $n-1$ dépilements suivants suivent l'hypothèse de récurrence sur la pile restante : $(a_{n-1}, \dots, a_1)$.

**Conclusion.** L'ordre de sortie est $(a_n, a_{n-1}, \dots, a_1)$ : la pile inverse l'ordre d'entrée. Analyse d'unités : sans unité.

**Source.** [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf)
:::

## Les arbres : nœuds, hauteur, taille

Un arbre $A$ a une **racine**, des **nœuds** et des **feuilles**. Sa **taille** $|A|$ est son nombre de nœuds, sa **hauteur** $h(A)$ le nombre maximal d'arêtes entre la racine et une feuille :

$$|A| = 1 + |A_g| + |A_d| \qquad h(A) = 1 + \max\big(h(A_g), h(A_d)\big)$$

(où $A_g$ et $A_d$ sont les sous-arbres gauche et droit, vides pour une feuille ; un arbre vide a pour taille 0 et, par convention, pour hauteur $-1$).

**Ce que cela représente.**

- **Données.** L'arbre de décision du robot : racine « masse > 20 kg ? », deux feuilles « ventouse forte » et « ventouse standard ».
- **Méthode.** Taille = 1 (racine) + 1 (feuille oui) + 1 (feuille non) = 3 nœuds ; hauteur = 1 + max(0, 0) = 1.
- **Résultat.** $|A| = 3$, $h(A) = 1$. Un arbre binaire de hauteur $h$ a au plus $2^{h+1} - 1$ nœuds.
- **Interprétation.** La hauteur commande le nombre d'étapes d'une décision : ici, une seule question suffit.

::: demonstration Taille d'un arbre binaire
**Données.** Un arbre binaire $A$ de sous-arbres gauche $A_g$ et droit $A_d$.

**On cherche.** $|A|$ en fonction de $|A_g|$ et $|A_d|$.

**Raisonnement.** Démonstration directe.
**Étape 1.** Les nœuds de $A$ sont la racine, ceux de $A_g$, ceux de $A_d$ : ces trois ensembles sont disjoints.
**Étape 2.** Donc $|A| = 1 + |A_g| + |A_d|$ (les sous-arbres vides ont taille 0).

**Conclusion.** La taille se calcule récursivement : feuille → 1, sinon 1 + tailles des fils. Analyse d'unités : sans unité.

**Source.** [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf)
:::

## Les quatre parcours d'un arbre binaire

Pour visiter tous les nœuds d'un arbre binaire, quatre ordres classiques :

| Parcours | Ordre de visite | Utilisation |
|---|---|---|
| **préfixe** (racine, gauche, droite) | $A$ avant ses fils | copier l'arbre, notation préfixe |
| **infixe** (gauche, racine, droite) | $A$ entre ses fils | expressions arithmétiques |
| **postfixe** (gauche, droite, racine) | $A$ après ses fils | évaluer une expression, libérer la mémoire |
| **en largeur** (niveau par niveau) | du haut vers le bas | plus court chemin en nombre de nœuds |

$$\text{préfixe}(A) = A,\ \text{préfixe}(A_g),\ \text{préfixe}(A_d)$$

![Les quatre parcours sur l'arbre (A ; B, C ; D, E) : préfixe A B D E C, infixe D B E A C, postfixe D E B C A, largeur A B C D E](img/04-parcours.svg)

| Symbole | Signification | Exemple atelier |
|---|---|---|
| LIFO / FIFO | dernier entré premier sorti / premier entré premier sorti | pile de palettes / convoyeur |
| $A_g$, $A_d$ | sous-arbre gauche / droit | branche oui / non de la décision |
| $\|A\|$, $h(A)$ | taille (nb de nœuds), hauteur | 3 nœuds, hauteur 1 |
| préfixe, infixe, postfixe, largeur | ordres de parcours | préfixe pour copier l'arbre |

## Le regard du Système international

Les grandeurs de ce chapitre se lisent en unités du SI (BIPM, [unités de base](https://www.bipm.org/fr/measurement-units/si-base-units)) : 7 unités de base. Le mètre (m), le kilogramme (kg), la seconde (s), l'ampère (A), le kelvin (K), la mole (mol), la candela (cd).

Ici, les tailles $\|A\|$ et hauteurs $h(A)$ sont **sans unité** (des nombres de nœuds et d'arêtes). Seules les durées de passage des colis sur le convoyeur se mesurent en secondes ($\text{s}$, unité de base).

**Compter les colis d'une journée de convoyage.** L'automate M221 cadence le convoyeur de la cellule de palettisation : un colis toutes les $500\,\text{ms}$. La journée de production dure $8\,\text{h}$. On convertit **avant** de diviser :

$$500\,\text{ms} = 500 \times 10^{-3}\,\text{s} = 0{,}500\,\text{s} \qquad 8\,\text{h} = 8 \times 3600\,\text{s} = 28\,800\,\text{s}$$

$$N = \frac{28\,800\,\text{s}}{0{,}500\,\text{s}} = 57\,600 \text{ colis} \;✓$$

Vérification : $\text{s} / \text{s}$ = sans unité, le quotient est bien un nombre de colis ; et $57\,600 \times 0{,}500\,\text{s} = 28\,800\,\text{s} = 8\,\text{h}$ ✓.

**Tableau d'homogénéité des formules du chapitre.**

| Formule | Grandeurs et unités | Vérification d'homogénéité |
|---|---|---|
| `pop(P)` = dernier élément entré (LIFO) | sans unité (éléments) | ordre de sortie inversé, aucune unité à additionner ✓ |
| `dequeue(F)` = premier élément entré (FIFO) | sans unité (éléments) | ordre de sortie conservé ✓ |
| $\|A\| = 1 + \|A_g\| + \|A_d\|$ | sans unité (nœuds) | $1 + 3 + 2 = 6$ nœuds : nombre + nombre = nombre ✓ |
| $h(A) = 1 + \max\big(h(A_g), h(A_d)\big)$ | sans unité (arêtes) | $1 + \max(1, 2) = 3$ ✓ |
| arbre binaire de hauteur $h$ : $\|A\| \leq 2^{h+1} - 1$ | sans unité | $2^{h+1} - 1$ nœuds au plus ✓ |
| parcours préfixe, infixe, postfixe, largeur | sans unité | un ordre de visite, pas de calcul d'unité ✓ |

**Règle.** On ne peut additionner ou égaler que des grandeurs de **même unité** : $3\,\text{m} + 2\,\text{s}$ n'a pas de sens, et $500\,\text{ms}$ ne se divise pas par $8\,\text{h}$. Une donnée qui arrive dans une autre unité (ms, h, mm…) se convertit dans l'unité de la formule **avant** tout calcul — jamais après.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["2de : listes,<br/>dictionnaires"] --> B["1re : pile (list)<br/>et file (deque)"]
    B --> C["1re : arbres binaires<br/>et 4 parcours (ch. 4)"]
    C --> D["1re : tris et<br/>complexité (ch. 5)"]
    C --> E["1re : graphes et<br/>Dijkstra (ch. 7)"]
```

En seconde, [le chapitre 2](../informatique-seconde/02-python-listes-dictionnaires-tuples.md) donnait la liste et le dictionnaire, à plat.

Ce chapitre organise ces briques en structures : pile et file pour les files d'attente (le convoyeur), arbre pour les décisions (le choix de la ventouse). [Le chapitre 5](05-tris-complexite.md) mesurera le coût de ces structures et des tris ; [le chapitre 7](07-graphes-parcours-dijkstra.md) généralisera l'arbre au graphe (réseau de la cellule, routage).

# Exemple travaillé

**Simuler une minute de la cellule de palettisation.** Événements dans l'ordre : arrivée des colis 101 (18 kg), 102 (22 kg), 104 (24 kg) sur le convoyeur (file).

Le robot prend le premier colis arrivé, décide de la ventouse avec son arbre binaire, le dépose sur la palette 2. Quand la palette est pleine, elle est empilée (pile) puis évacuée.

**Étape 1, les structures.** `file_convoyeur` (deque), `arbre` (dict), `pile_palettes` (list).

**Étape 2, dérouler la simulation en Python.**

```python run
from collections import deque

def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

file_convoyeur = deque()
pile_palettes = []
arbre = {
    "question": "masse > 20 kg ?",
    "oui": "ventouse forte (80 kPa)",
    "non": "ventouse standard (60 kPa)",
}

arrivees = [("colis 101", 18), ("colis 102", 22), ("colis 104", 24)]
for nom, masse in arrivees:
    file_convoyeur.append((nom, masse))
print("file du convoyeur :", [c[0] for c in file_convoyeur])

palette_courante = []
while file_convoyeur:
    nom, masse = file_convoyeur.popleft()
    branche = "oui" if masse > 20 else "non"
    print(nom, "(", fr(masse, 0), "kg ) →", arbre[branche])
    palette_courante.append(nom)
print("palette 2 remplie avec :", palette_courante, "→ on l'empile")
pile_palettes.append("palette 2")
print("pile des palettes :", pile_palettes)
print("évacuation (dépile) :", pile_palettes.pop())
```

**Étape 3, lire le résultat.** Les colis sont traités dans l'ordre d'arrivée (101, 102, 104) : la file conserve l'ordre FIFO ✓. Le choix de la ventouse vient de l'arbre : 101 (18 kg) → standard ; 102 (22 kg) et 104 (24 kg) → forte. La palette 2, pleine, est empilée puis dépilée : LIFO ✓.

![Déroulement de la minute : 1. file du convoyeur (101, 102, 104). 2. arbre de décision appliqué : 101 → standard, 102 et 104 → forte. 3. palette 2 empilée puis évacuée (pile : dernier entré, premier sorti)](img/04-exemple-minute.svg)

**Sur le schéma.**

- **Lecture.** La file sort 101, 102, 104 dans l'ordre d'arrivée ; l'arbre envoie 18 kg à « non » et 22, 24 kg à « oui » ✓.
- **Vérification.** 18 ≤ 20 donc branche « non » ✓ ; 22 > 20 et 24 > 20 donc branche « oui » ✓.
- **Interprétation.** La cellule combine les trois structures : file pour attendre, arbre pour décider, pile pour stocker les palettes finies.

**Étape 4, interpréter pour l'atelier.** Le convoyeur (file) garantit l'ordre de traitement des colis — essentiel pour la traçabilité. La pile des palettes finies évacue d'abord la dernière produite (la plus récente, celle qui est accessible en premier).

# Pièges classiques

> **Piège classique** : utiliser une `list` comme file avec `pop(0)`. `pop(0)` retire le premier élément, mais décale tous les autres : coût $O(n)$. Pour une file, utiliser `collections.deque` et `popleft()`, en $O(1)$. **Détection** : ne jamais appeler `pop(0)` sur une grande liste.

> **Piège n°2** : confondre parcours préfixe et postfixe. Sur l'arbre (A ; B, C ; D, E) : préfixe = A B D E C (la racine en premier), postfixe = D E B C A (la racine en dernier). **Détection** : se demander « la racine est-elle visitée avant, entre, ou après ses fils ? »

> **Piège n°3** : appeler `pop()` sur une pile vide. Python lève `IndexError: pop from empty list` : le programme plante. **Détection** : tester `while pile:` (faux si vide) avant de dépiler, comme dans la simulation.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Pile de palettes

**Difficulté : 1/5**

On empile successivement les palettes 1, 2, 3 dans une pile (list). Dans quel ordre sortent-elles avec `pop()` ? Écrire le code et prévoir la sortie avant de l'exécuter.

**Solution**

L'ordre de sortie est 3, 2, 1 (LIFO : dernier entré, premier sorti).

```python run
pile = []
for p in (1, 2, 3):
    pile.append(p)
print("pile :", pile)
sortie = []
while pile:
    sortie.append(pile.pop())
print("ordre de sortie :", sortie)
```

::: demonstration
**Données.** Une pile $P$ et $n$ éléments empilés $a_1, \dots, a_n$.

**On cherche.** Le premier élément dépilé.

**Raisonnement.** Démonstration directe : `append` pose sur le dessus, `pop` retire le dessus ; après les $n$ empilements, le dessus est $a_n$.

**Conclusion.** Le premier `pop()` renvoie $a_n$, le dernier entré. Analyse d'unités : sans unité.

**Source.** [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf)
:::

## Exercice 2 — File du convoyeur

**Difficulté : 2/5**

Trois colis arrivent sur le convoyeur dans l'ordre 101, 102, 104. Le robot les retire un par un. Dans quel ordre les traite-t-il avec une `deque` ? Pourquoi `list.pop(0)` serait-il moins efficace ?

**Solution**

Ordre de traitement : 101, 102, 104 (FIFO). `deque.popleft()` est en $O(1)$ ; `list.pop(0)` décale toute la liste, en $O(n)$.

```python run
from collections import deque

file = deque()
for c in (101, 102, 104):
    file.append(c)
ordre = []
while file:
    ordre.append(file.popleft())
print("ordre de traitement (FIFO) :", ordre)
```

::: demonstration
**Données.** Une file $F$ avec $n$ éléments $a_1, \dots, a_n$ ajoutés dans cet ordre.

**On cherche.** L'ordre de retrait.

**Raisonnement.** Démonstration directe : `append` ajoute à la queue, `popleft` retire à la tête ; la tête est $a_1$, puis $a_2$, etc.

**Conclusion.** L'ordre de sortie est $(a_1, \dots, a_n)$ : la file conserve l'ordre d'entrée. Analyse d'unités : sans unité.

**Source.** [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf)
:::

## Exercice 3 — Parcours préfixe d'un arbre

**Difficulté : 3/5**

Soit l'arbre binaire : racine A, fils gauche B (feuille D à gauche, feuille E à droite), fils droit C. Donner le parcours **préfixe** (racine, gauche, droite), et l'écrire en Python récursif.

**Solution**

Préfixe : A, B, D, E, C.

```python run
arbre = {
    "v": "A",
    "g": {"v": "B", "g": {"v": "D", "g": None, "d": None},
          "d": {"v": "E", "g": None, "d": None}},
    "d": {"v": "C", "g": None, "d": None},
}

def prefixe(a):
    if a is None:
        return []
    return [a["v"]] + prefixe(a["g"]) + prefixe(a["d"])

print("préfixe :", prefixe(arbre))
```

::: demonstration
**Données.** Un arbre binaire $A$ de sous-arbres $A_g$, $A_d$.

**On cherche.** La définition du parcours préfixe.

**Raisonnement.** Démonstration directe par définition récursive.
**Étape 1.** Si $A$ est vide, le parcours est la liste vide.
**Étape 2.** Sinon, on visite la racine, puis le sous-arbre gauche, puis le droit : préfixe$(A) = [A] +$ préfixe$(A_g) +$ préfixe$(A_d)$.

**Conclusion.** préfixe(A, B(D, E), C) = A, B, D, E, C. Analyse d'unités : sans unité.

**Source.** [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf)
:::

## Exercice 4 — Parcours en largeur

**Difficulté : 3/5**

Avec le même arbre (A ; B, C ; D, E sous B), donner le parcours **en largeur** (niveau par niveau, de gauche à droite). L'écrire en Python avec une file (`deque`).

**Solution**

En largeur : A, B, C, D, E (niveau 0 : A ; niveau 1 : B, C ; niveau 2 : D, E).

```python run
from collections import deque

arbre = {
    "v": "A",
    "g": {"v": "B", "g": {"v": "D", "g": None, "d": None},
          "d": {"v": "E", "g": None, "d": None}},
    "d": {"v": "C", "g": None, "d": None},
}

def largeur(racine):
    file = deque([racine])
    ordre = []
    while file:
        noeud = file.popleft()
        ordre.append(noeud["v"])
        if noeud["g"] is not None:
            file.append(noeud["g"])
        if noeud["d"] is not None:
            file.append(noeud["d"])
    return ordre

print("en largeur :", largeur(arbre))
```

::: demonstration
**Données.** Un arbre $A$.

**On cherche.** Le parcours en largeur.

**Raisonnement.** Démonstration directe.
**Étape 1.** On met la racine dans une file.
**Étape 2.** Tant que la file est non vide : on retire le nœud en tête, on le visite, on ajoute ses fils (gauche puis droite) à la queue.

**Conclusion.** Les nœuds sont visités niveau par niveau, de gauche à droite : A, B, C, D, E. Analyse d'unités : sans unité.

**Source.** [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf)
:::

## Exercice 5 — Taille, hauteur et nombre maximal de nœuds

**Difficulté : 4/5**

Un arbre binaire a pour hauteur $h = 3$ (4 niveaux). Combien de nœuds a-t-il au maximum ? Donner la formule $2^{h+1} - 1$, l'appliquer, et écrire en Python une fonction `taille` récursive sur l'arbre de l'exercice 3.

**Solution**

Maximum : $2^{3+1} - 1 = 15$ nœuds. L'arbre de l'exercice 3 a taille 5 et hauteur 2 (A → B → D : 2 arêtes).

```python run
def taille(a):
    if a is None:
        return 0
    return 1 + taille(a["g"]) + taille(a["d"])

def hauteur(a):
    if a is None:
        return -1
    return 1 + max(hauteur(a["g"]), hauteur(a["d"]))

arbre = {
    "v": "A",
    "g": {"v": "B", "g": {"v": "D", "g": None, "d": None},
          "d": {"v": "E", "g": None, "d": None}},
    "d": {"v": "C", "g": None, "d": None},
}
print("taille :", taille(arbre), "; hauteur :", hauteur(arbre))
h = 3
print("arbre complet de hauteur", h, ": au plus", 2 ** (h + 1) - 1, "nœuds")
```

::: demonstration
**Données.** Un arbre binaire complet de hauteur $h$.

**On cherche.** Son nombre maximal de nœuds.

**Raisonnement.** Démonstration par récurrence.
**Étape 1, initialisation.** $h = 0$ : un seul nœud (la racine), et $2^{0+1} - 1 = 1$ ✓.
**Étape 2, hérédité.** Au rang $h$, le niveau $h$ comporte au plus $2^h$ nœuds ; le total est $\sum_{k=0}^{h} 2^k = 2^{h+1} - 1$ (somme des puissances de 2).

**Conclusion.** Un arbre binaire de hauteur $h$ a au plus $2^{h+1} - 1$ nœuds. Analyse d'unités : sans unité.

**Source.** [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf)
:::

## Exercice 6 — Arbre de décision du robot

**Difficulté : 4/5**

Le robot à ventouses de la cellule décide sa pression par un arbre à 3 niveaux : « masse > 20 kg ? » puis, si oui, « masse > 23 kg ? » → 90 kPa, sinon 80 kPa. Si non → 60 kPa. Construire l'arbre en Python (dict) et appliquer aux colis de 18, 22, 24 kg. Quelles pressions (en kPa) ?

**Solution**

```python run
def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

arbre = {
    "question": "masse > 20 kg ?",
    "oui": {
        "question": "masse > 23 kg ?",
        "oui": {"pression_kpa": 90},
        "non": {"pression_kpa": 80},
    },
    "non": {"pression_kpa": 60},
}

def decide(a, masse):
    noeud = a
    while "question" in noeud:
        seuil = 20 if noeud["question"].startswith("masse > 20") else 23
        noeud = noeud["oui"] if masse > seuil else noeud["non"]
    return noeud["pression_kpa"]

for masse in (18, 22, 24):
    print("colis de", fr(masse, 0), "kg → pression", decide(arbre, masse),
          "kPa =", fr(decide(arbre, masse) * 1000, 0), "Pa")
```

Résultat : 18 kg → 60 kPa (60 000 Pa) ; 22 kg → 80 kPa (80 000 Pa) ; 24 kg → 90 kPa (90 000 Pa).

::: demonstration
**Données.** Un arbre de décision binaire, une valeur $x$.

**On cherche.** La feuille atteinte.

**Raisonnement.** Démonstration directe : à chaque nœud interne, on compare $x$ au seuil et on descend à gauche ou à droite ; on s'arrête à une feuille.

**Conclusion.** Le chemin suivi est unique (un seul fils par comparaison) : la décision est déterministe. Analyse d'unités : pression en Pa (1 kPa = 1000 Pa).

**Source.** [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf)
:::

## Exercice 7 — Simulation complète de la cellule de palettisation (exercice pivot : structures de données)

**Difficulté : 5/5**

On simule la cellule de palettisation (convoyeur, robot à ventouses, automate M221) avec trois structures. La **file** des colis sur le convoyeur, l'**arbre** de décision de la ventouse, la **pile** des palettes terminées.

Séquence d'événements : arrivée de 101 (18 kg), 102 (22 kg), 104 (24 kg) ; le robot traite chaque colis (file) et décide (arbre). Une palette est pleine à 2 colis, puis empilée ; à la fin, on dépile les palettes.

![La cellule et les trois structures : 1. convoyeur = file (101, 102, 104). 2. arbre de décision (masse > 20 kg ? → 80 ou 60 kPa). 3. pile des palettes finies (palette 2 puis palette 3 ; dépile : 3 d'abord)](img/04-pivot-simulation.svg)

1. Écrire le programme Python complet (deque, dict, list) qui déroule la séquence et affiche chaque étape.
2. Quel est l'ordre de traitement des colis ? Quelle pression pour chaque colis ?
3. Dans quel ordre les palettes finies sont-elles évacuées ?

**Rappel.** En seconde, [le chapitre 2](../informatique-seconde/02-python-listes-dictionnaires-tuples.md) donnait `list` (append, pop) et le dictionnaire ; `collections.deque` ajoute la file efficace (`popleft`). La règle LIFO de la pile a été démontrée dans « Les formules ».

**Solution**

1–3. Le programme (les sorties répondent aux questions 2 et 3) :

```python run
from collections import deque

def fr(x, nd=0):
    return format(x, "." + str(nd) + "f").replace(".", ",")

file_convoyeur = deque()
pile_palettes = []
arbre = {
    "question": "masse > 20 kg ?",
    "oui": {"pression_kpa": 80},
    "non": {"pression_kpa": 60},
}

# 1. arrivées sur le convoyeur (file FIFO)
for nom, masse in (("colis 101", 18), ("colis 102", 22), ("colis 104", 24)):
    file_convoyeur.append((nom, masse))

# 2. le robot traite les colis dans l'ordre d'arrivée, une palette = 2 colis
palette_courante = []
num_palette = 1
while file_convoyeur:
    nom, masse = file_convoyeur.popleft()
    branche = "oui" if masse > 20 else "non"
    print(nom, fr(masse, 0), "kg →", arbre[branche]["pression_kpa"], "kPa")
    palette_courante.append(nom)
    if len(palette_courante) == 2:
        pile_palettes.append(("palette " + str(num_palette),
            list(palette_courante)))
        print("  palette", num_palette, "pleine :", palette_courante,
              "→ empilée")
        palette_courante = []
        num_palette += 1
if palette_courante:
    pile_palettes.append(("palette " + str(num_palette),
        list(palette_courante)))
    print("  palette", num_palette, "incomplète :", palette_courante,
          "→ empilée")

# 3. évacuation des palettes (pile LIFO)
print("pile des palettes :", [p[0] for p in pile_palettes])
while pile_palettes:
    p = pile_palettes.pop()
    print("évacuation de", p[0], "avec", p[1])
```

Réponses : ordre de traitement 101, 102, 104 (FIFO) ; pressions 60, 80, 80 kPa ; évacuation palette 3 (incomplète, avec 104) d'abord, puis palette 2 (LIFO).

::: demonstration
**Données.** File $F$ de 3 colis, arbre $A$ de décision, pile $P$ de palettes.

**On cherche.** L'ordre de traitement, les décisions, l'ordre d'évacuation.

**Raisonnement.** Démonstration directe.
**Étape 1.** La file traite les colis dans l'ordre d'arrivée : 101, 102, 104 (FIFO).
**Étape 2.** L'arbre envoie chaque masse vers la feuille : 18 ≤ 20 → 60 kPa ; 22 > 20 et 24 > 20 → 80 kPa.
**Étape 3.** Les palettes pleines (2 colis) sont empilées : palette 2 (101, 102), puis palette 3 (104). La pile évacue en commençant par le sommet : palette 3 d'abord (LIFO).

**Conclusion.** Traitement FIFO (101, 102, 104), décisions (60, 80, 80 kPa), évacuation LIFO (palette 3 puis palette 2). Analyse d'unités : pressions en kPa (1 kPa = 1000 Pa).

**Source.** [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf)
:::

**La cellule de palettisation se programme comme un enchaînement de structures : la file du convoyeur garantit l'ordre, l'arbre décide, la pile évacue.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. On empile 5, 7, 9. Que renvoie le premier `pop()` ?
2. On enfile 5, 7, 9. Que renvoie le premier `popleft()` ?
3. Combien de nœuds au plus dans un arbre binaire de hauteur 2 ?
4. Dans un parcours préfixe, quand visite-t-on la racine ?
5. Pourquoi éviter `pop(0)` sur une longue liste ?

**Solution**

1. 9. À revoir : [La pile : dernier entré, premier sorti (LIFO)](#la-pile-dernier-entre-premier-sorti-lifo).
2. 5. À revoir : [La file : premier entré, premier sorti (FIFO)](#la-file-premier-entre-premier-sorti-fifo).
3. $2^3 - 1 = 7$. À revoir : [Exercice 5 — Taille, hauteur et nombre maximal de nœuds](#exercice-5-taille-hauteur-et-nombre-maximal-de-n-uds).
4. En premier. À revoir : [Les quatre parcours d'un arbre binaire](#les-quatre-parcours-d-un-arbre-binaire).
5. Python doit décaler tous les autres éléments. À revoir : [Pièges classiques](#pieges-classiques).

## L'essentiel

- Pile = **LIFO** (dernier entré, premier sorti) : `list.append` / `list.pop` :
  - $\boldsymbol{\texttt{pop}(P) = a_n}$ après empilement de $a_1, \dots, a_n$
- File = **FIFO** (premier entré, premier sorti) : `collections.deque`, `append` / `popleft` (en $O(1)$, jamais `list.pop(0)`) :
  - $\boldsymbol{\texttt{dequeue}(F) = a_1}$
- Arbre binaire : taille et hauteur récursives :
  - $\boldsymbol{|A| = 1 + |A_g| + |A_d|}$ · $\boldsymbol{h(A) = 1 + \max(h(A_g), h(A_d))}$ · au plus $\boldsymbol{2^{h+1} - 1}$ nœuds
- Parcours : préfixe (racine, gauche, droite), infixe, postfixe (racine en dernier), en largeur (niveau par niveau, avec une file) :
  - $\boldsymbol{\text{préfixe}(A) = A,\ \text{préfixe}(A_g),\ \text{préfixe}(A_d)}$
- Toujours tester `while pile:` avant `pop()` (pile vide = erreur).
- Image mentale : pile d'assiettes, file du convoyeur, arbre de décision.
- En atelier GMP : file des colis sur le convoyeur, arbre de choix de la ventouse (pression en Pa), pile des palettes finies (automate M221).

# Récapitulatif / antisèche

| Ce que je veux faire | Structure / code | Section |
|---|---|---|
| Empiler / dépiler (LIFO) | `pile.append(x)` / `pile.pop()` | Exercice 1 |
| File d'attente (FIFO) | `deque` + `append` / `popleft` | Exercice 2 |
| Parcours préfixe | récursif : racine, gauche, droite | Exercice 3 |
| Parcours en largeur | file de nœuds à visiter | Exercice 4 |
| Taille et hauteur d'un arbre | fonctions récursives | Exercice 5 |
| Arbre de décision | dict emboîtés + boucle while | Exercice 6 |
| Simulation complète | file + arbre + pile | Exercice 7 (pivot) |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de numérique et sciences informatiques de terminale générale*, annexe, 2019](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/93/3/spe247_annexe_1158933.pdf) : listes, piles, files et arbres.
- [Claude Bocage et Frédéric Boulanger, *Structures de données et algorithmes*, CentraleSupélec, 2012](https://wdi.centralesupelec.fr/boulanger/downloads/FISDA/PolyFISDA.pdf) : structures de données et parcours.
- [Fondation Python, module *collections*, en français](https://docs.python.org/fr/3/library/collections.html) : files avec `deque`.
- [Fondation Python, *Le tutoriel Python*, « Structures de données », en français](https://docs.python.org/fr/3/tutorial/datastructures.html) : listes utilisées comme des piles.
- [Bureau international des poids et mesures, *Le Système international d'unités*, 9e édition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf) : unités utilisées dans ce cours.

## Vidéos et liens

- [YouTube — piles et files en Python (LIFO, FIFO), première NSI](https://www.youtube.com/results?search_query=pile+file+Python+LIFO+FIFO+deque+cours+NSI)
- [YouTube — arbres binaires et parcours préfixe infixe postfixe, première NSI](https://www.youtube.com/results?search_query=arbre+binaire+parcours+prefixe+infixe+postfixe+NSI+premiere)
