---
id: Timmy-MAT-GRA-GPAR-001
titre: Parcourir un graphe en largeur et en profondeur
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, NSI, graphes, parcours en largeur, parcours en profondeur, file, pile, connexité, distance]
ordre: 3
resume: Pour explorer un réseau sans rien oublier, on suit une règle simple. En largeur, on avance couche par couche et on obtient les distances ; en profondeur, on va au bout d'un chemin avant de revenir, et on repère les cycles.
---

> **Fil rouge 6 (graphes & réseaux)** · **Vient de** : [chaînes, cycles et connexité](graphes-chaines-cycles-euler.md) · [algorithmique et boucles](../fil-5-algorithmique/algorithmique-boucles.md) (fil 5) · **Sert à** : [plus court chemin, Dijkstra](graphes-pondere-dijkstra.md) (Tle), [centralités et PageRank](graphes-centralite-pagerank.md) (Tle), [arbres couvrants et réseaux](graphes-applications-industrielles.md) (BUT)

> **Programme officiel** · Programme de numérique et sciences informatiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · algorithmes sur les graphes : parcourir un graphe en profondeur d'abord, en largeur d'abord ; repérer la présence d'un cycle ; chercher un chemin · programme de mathématiques expertes (même BO) : chaîne, longueur d'une chaîne, graphe connexe

# Ce que la notion représente

## Explorer un réseau sans rien oublier

<!-- zone-niveau explorer-reseau : Seconde → Terminale -->
::: niveau Seconde
Un technicien veut savoir quelles machines il peut atteindre depuis le magasin M. L'atelier compte 7 postes (M, A, B, C, D, E, K) reliés par 8 allées.

On dessine chaque poste par un point et chaque allée par un trait : ce dessin s'appelle un **graphe**, les points sont ses **sommets** et les traits ses **arêtes**.

Ce vocabulaire n'est pas au programme de Seconde : il sera défini en Terminale (option mathématiques expertes), et les parcours de ce cours sont étudiés en Terminale en NSI.

Sur un petit dessin, l'œil suffit. Sur un réseau de mille machines, il faut une méthode qui n'oublie aucun poste et n'en visite aucun deux fois. On tient une **liste d'attente** écrite sur une feuille, et on applique trois règles :

- **Départ.** On coche M comme **vu** et on l'écrit sur la liste d'attente.
- **Boucle.** On prend un poste en attente et on l'efface ; on écrit à sa place les postes reliés à lui qui ne sont pas encore cochés, et on les coche.
- **Fin.** Quand la liste d'attente est vide, tous les postes atteignables sont cochés.

C'est une **boucle non bornée**, comme celles du programme de Seconde : en Python, une boucle `while` répète la règle « Boucle » tant que la liste d'attente n'est pas vide (ranger cette liste dans une liste Python est une notion de Première).

On ne sait pas d'avance combien de tours elle fera ; elle s'arrête parce que chaque poste n'est écrit qu'une fois. Sur l'atelier, elle fait 7 tours, un par poste.

Tout dépend de l'ordre dans lequel on reprend les postes en attente. Il y a deux choix classiques, et ils donnent deux parcours très différents.
:::

::: niveau Première
Un technicien veut savoir quelles machines il peut atteindre depuis le magasin M. L'atelier compte 7 postes (M, A, B, C, D, E, K) reliés par 8 allées.

Ce réseau se dessine par des points (les postes) reliés par des traits (les allées) : c'est un **graphe**, dont les points sont les **sommets** et les traits les **arêtes**.

Les graphes ne sont pas au programme de Première : ils seront définis en Terminale (option mathématiques expertes), et leurs parcours sont étudiés en Terminale en NSI.

Sur un réseau de mille machines, il faut une méthode qui n'oublie aucun sommet et n'en visite aucun deux fois. On range les sommets en attente dans une **liste** Python, la notion nouvelle de l'algorithmique de Première :

- **Départ.** On marque M comme **vu**, et la liste d'attente vaut `["M"]`.
- **Boucle.** On supprime un sommet de la liste, et on y ajoute ses voisins pas encore vus, en les marquant vus.
- **Fin.** Quand la liste est vide, tous les sommets atteignables ont été vus.

La règle « Boucle » se répète dans une boucle `while len(attente) > 0:`, qui tourne tant que la liste n'est pas vide. Chaque sommet entre une seule fois dans la liste : sur l'atelier, la boucle fait 7 tours.

Tout dépend de l'élément qu'on supprime de la liste : le premier ou le dernier. Ces deux choix donnent deux parcours très différents.
:::

::: niveau Terminale
Un technicien veut savoir quelles machines il peut atteindre depuis le magasin. Sur un petit dessin, l'œil suffit. Sur un réseau de mille machines, il faut une méthode qui n'oublie aucun sommet et n'en visite aucun deux fois.

La méthode tient en trois règles :

- **Départ.** On marque le sommet de départ comme **vu**.
- **Boucle.** On prend un sommet en attente, et on met en attente ses voisins pas encore vus.
- **Fin.** Quand plus rien n'attend, tous les sommets atteignables ont été vus.

Tout dépend de l'ordre dans lequel on reprend les sommets en attente. Il y a deux choix classiques, et ils donnent deux parcours très différents.
:::

```mermaid
flowchart TB
    D["Départ :<br/>un sommet vu"] --> A["Sommets<br/>en attente"]
    A --> F["File : le plus ancien<br/>(en largeur)"]
    A --> P["Pile : le plus récent<br/>(en profondeur)"]
    F --> R1["Distances,<br/>plus court trajet"]
    P --> R2["Cycles,<br/>sortie de labyrinthe"]
```

::: facile
On veut visiter tous les sommets d'un grand réseau.
On marque chaque sommet déjà vu.
On met ses voisins en attente.
On s'arrête quand la liste d'attente est vide.
:::

## En largeur : couche par couche

<!-- zone-niveau couche-par-couche : Seconde → Terminale -->
::: niveau Seconde
Dans le **parcours en largeur**, on reprend toujours le poste en attente **le plus ancien**, celui qui a été écrit le premier sur la liste d'attente. On visite d'abord les postes reliés au départ, puis les postes reliés à ceux-là, et ainsi de suite.

Le parcours avance comme une onde autour d'un caillou jeté dans l'eau.

Ici, la **distance** n'est pas une longueur en mètres, comme la distance entre deux points d'un repère : c'est le plus petit **nombre d'allées** à suivre pour aller du départ à un poste.

Sur l'atelier, A et B sont reliés directement à M : distance 1. C et D demandent 2 allées, E en demande 3 et K en demande 4, par M → A → C → E → K.

Le parcours en largeur rencontre les postes dans cet ordre : d'abord la distance 0 (M), puis 1 (A, B), puis 2 (C, D), puis 3 (E), puis 4 (K).
:::

::: niveau Première
Dans le **parcours en largeur**, on supprime toujours le **premier** élément de la liste d'attente, le sommet en attente le plus ancien. On visite d'abord les voisins du départ, puis les voisins de ces voisins, et ainsi de suite.

Le parcours avance comme une onde autour d'un caillou jeté dans l'eau. La **distance** d'un sommet au départ n'est pas une longueur en mètres : c'est le plus petit nombre de liaisons à suivre pour l'atteindre. Quand on découvre un sommet $v$ depuis un sommet $u$, on note $d(v) = d(u) + 1$. Sur l'atelier, on obtient $d(M) = 0$, $d(A) = d(B) = 1$, $d(C) = d(D) = 2$, $d(E) = 3$ et $d(K) = 4$.

Le parcours en largeur rencontre les sommets par distance croissante : la liste des distances dans l'ordre de visite, `[0, 1, 1, 2, 2, 3, 4]`, ne diminue jamais.
:::

::: niveau Terminale
Dans le **parcours en largeur**, on reprend toujours le sommet en attente **le plus ancien**. On visite d'abord les voisins du départ, puis les voisins de ces voisins, et ainsi de suite.

Le parcours avance comme une onde autour d'un caillou jeté dans l'eau. La **distance** d'un sommet au départ est le plus petit nombre de liaisons à suivre pour l'atteindre. Le parcours en largeur rencontre les sommets par distance croissante.
:::

::: facile
Dans le **parcours en largeur**, on visite d'abord les voisins proches.
Ensuite, on visite les voisins des voisins.
On avance comme une vague dans l'eau.
Ce parcours donne la **distance** de chaque sommet au départ.
:::

## En profondeur : jusqu'au bout

<!-- zone-niveau jusqu-au-bout : Seconde → Terminale -->
::: niveau Seconde
Dans le **parcours en profondeur**, on reprend toujours le poste en attente **le plus récent**, le dernier écrit sur la liste d'attente. On s'enfonce le long d'un chemin aussi loin que possible. Bloqué, on revient au dernier carrefour qui offre une route nouvelle.

C'est la méthode de celui qui sort d'un labyrinthe en suivant un mur.

Depuis M, on va toujours vers le premier poste relié pas encore visité, dans l'ordre alphabétique, et on revient en arrière quand on est bloqué : on visite M, A, C, B, D, E, K.

Pour obtenir cet ordre avec la liste d'attente, on ne coche un poste qu'au moment où on le reprend, et on écrit les postes reliés à lui du dernier au premier dans l'ordre alphabétique ; un poste déjà coché qu'on reprend est simplement effacé.

Ce parcours ne donne pas les distances : B, relié directement à M, n'est visité qu'en 4e position.

En revanche, il repère les **boucles fermées** du réseau, qu'on appellera des **cycles** en Terminale. Arrivé en B, on trouve l'allée B–M qui ramène à M, déjà coché, alors qu'on venait de C : les allées M–A, A–C, C–B et B–M forment un tour qui revient à son point de départ.
:::

::: niveau Première
Dans le **parcours en profondeur**, on supprime toujours le **dernier** élément de la liste d'attente, le sommet en attente le plus récent. On s'enfonce le long d'un chemin aussi loin que possible. Bloqué, on revient au dernier carrefour qui offre une route nouvelle.

C'est la méthode de celui qui sort d'un labyrinthe en suivant un mur.

Depuis M, on va toujours vers le premier voisin pas encore visité, dans l'ordre alphabétique, et on revient en arrière quand on est bloqué : l'ordre de visite est M, A, C, B, D, E, K (c'est l'exercice 1).

Pour retrouver cet ordre avec la liste, on ne marque un sommet vu qu'au moment où on le supprime, et on ajoute ses voisins dans l'ordre alphabétique inverse ; un sommet déjà vu qu'on supprime est ignoré.

Ce parcours ne donne pas les distances : B est visité en 4e position alors que $d(B) = 1$.

Il repère bien les **cycles**, c'est-à-dire les chemins fermés qui reviennent à leur départ sans repasser par la même liaison (notion étudiée en Terminale, en NSI). En B, venu de C, la liaison B–M ramène vers M, déjà vu : elle ferme le cycle M, A, C, B.
:::

::: niveau Terminale
Dans le **parcours en profondeur**, on reprend toujours le sommet en attente **le plus récent**. On s'enfonce le long d'un chemin aussi loin que possible. Bloqué, on revient au dernier carrefour qui offre une route nouvelle.

C'est la méthode de celui qui sort d'un labyrinthe en suivant un mur. Elle ne donne pas les distances, mais elle repère bien les **cycles** : une liaison qui ramène vers un sommet déjà vu ferme une boucle.
:::

![1. En largeur depuis M : M à distance 0, A et B à 1, C et D à 2, E à 3, K à 4, explorés couche par couche. 2. En profondeur depuis M : ordre de visite M, A, C, B, D, E, K, on va au bout d'un chemin avant de revenir en arrière](img/par-idee.svg)

**Sur le schéma.**

- **Dessin 1.** Chaque couleur est une couche : M, puis A et B, puis C et D, puis E, puis K.
- **Dessin 2.** Les flèches orange suivent l'ordre n° 1 à n° 7 : M, A, C, B, D, E, K.
- **Interprétation.** Le même graphe, parcouru selon deux règles, donne deux ordres de visite différents.

::: facile
Dans le **parcours en profondeur**, on va le plus loin possible.
Quand on est bloqué, on revient en arrière.
C'est comme sortir d'un labyrinthe en suivant un mur.
Ce parcours trouve les **cycles**.
:::

## La file et la pile

<!-- zone-niveau file-pile : Seconde → Terminale -->
::: niveau Seconde
Les postes en attente sont écrits les uns après les autres, comme dans l'[algorithmique du fil 5](../fil-5-algorithmique/algorithmique-boucles.md). Il y a deux façons de les reprendre :

- **File.** On écrit les nouveaux à la fin et on reprend celui du début, comme à un guichet : le premier arrivé est le premier servi. Si B, C, D attendent dans cet ordre, B sort le premier.
- **Pile.** On pose les nouveaux sur le dessus et on reprend celui du dessus, comme une pile d'assiettes : le dernier arrivé est le premier servi. Si B, E, K ont été posés dans cet ordre, K sort le premier.

Les mots « file » et « pile » sont ceux du programme de NSI de Terminale.
:::

::: niveau Première
Les sommets en attente sont rangés dans une liste Python, comme dans l'[algorithmique du fil 5](../fil-5-algorithmique/algorithmique-boucles.md). On ajoute toujours à la fin, avec `attente.append(v)`, et la seule différence est l'élément qu'on supprime :

- **File.** On supprime le premier élément, avec `attente.pop(0)`, comme à un guichet : le premier arrivé est le premier servi. Avec `attente = ["B", "C", "D"]`, c'est B qui sort.
- **Pile.** On supprime le dernier élément, avec `attente.pop()`, comme une pile d'assiettes : le dernier arrivé est le premier servi. Avec `attente = ["B", "E", "K"]`, c'est K qui sort.

Les mots « file » et « pile » désignent des structures de données du programme de NSI de Terminale.
:::

::: niveau Terminale
Les sommets en attente sont rangés dans une **file** ou une **pile**, deux structures de données linéaires du programme de NSI de Terminale (partie « Structures de données ») :

- **File.** On ajoute à la fin et on retire au début, comme à un guichet : le premier arrivé est le premier servi.
- **Pile.** On ajoute et on retire au sommet, comme une pile d'assiettes : le dernier arrivé est le premier servi.

Le fil 5 n'étudie ni file ni pile : il apporte la boucle `while` de l'[algorithmique du fil 5](../fil-5-algorithmique/algorithmique-boucles.md), qui répète la règle « Boucle » tant que la file ou la pile n'est pas vide.

Attention à l'ordre de visite donné par la pile :

- **Avec les trois règles du début.** On marque un sommet vu dès qu'on l'empile, et on empile les voisins dans l'ordre alphabétique. La pile visite alors l'atelier dans l'ordre M, B, D, E, K, C, A : c'est bien un parcours en profondeur.
- **Ordre du schéma.** L'ordre M, A, C, B, D, E, K du schéma et de l'exercice 1 est celui de la version récursive, qui s'enfonce toujours dans le premier voisin jamais vu.
- **Pour le retrouver avec une pile.** On ne marque un sommet vu qu'au moment où on le retire, on empile ses voisins dans l'ordre alphabétique inverse, et on ignore un sommet déjà vu qu'on retire.
:::

![1. Une file : on ajoute à la fin et on retire au début, le premier arrivé est le premier servi (parcours en largeur). 2. Une pile : on ajoute et on retire au sommet, le dernier arrivé est le premier servi (parcours en profondeur)](img/par-file-pile.svg)

**Sur le schéma.**

- **Dessin 1.** B est entré le premier dans la file : il sortira avant C et D.
- **Dessin 2.** K est posé en dernier sur la pile : il sortira avant E et B.
- **Interprétation.** Changer la file en pile suffit à passer du parcours en largeur au parcours en profondeur.

::: facile
Une **file** marche comme une file d'attente.
Le 1er arrivé sort en 1er.
Une **pile** marche comme une pile d'assiettes.
Le dernier arrivé sort en 1er.
La file donne le parcours en largeur. La pile donne le parcours en profondeur.
:::

## Le vocabulaire

| Terme | Définition | Exemple à l'atelier |
|---|---|---|
| parcours | méthode qui visite chaque sommet atteignable une fois | recenser les machines reliées au magasin |
| sommet vu | sommet déjà rencontré, à ne plus remettre en attente | machine déjà inscrite sur la liste |
| file | on retire le plus ancien | la file d'attente au contrôle |
| pile | on retire le plus récent | une pile de bacs |
| distance | plus petit nombre de liaisons d'un sommet à un autre | nombre d'allées entre deux postes |
| composante connexe | morceau du graphe où tout est relié | groupe de machines encore câblées entre elles |

> **À retenir** : le parcours en largeur utilise une file et donne les distances au départ ; le parcours en profondeur utilise une pile (ou une fonction récursive) et repère les cycles. Les deux disent quels sommets sont atteignables.

# Les formules

## La distance se propage d'une couche à la suivante

Quand le parcours en largeur découvre un voisin $v$ en traitant le sommet $u$, il note :

$$d(v) = d(u) + 1$$

Le sommet $u$ devient le **prédécesseur** de $v$. Comme pour [Dijkstra](graphes-pondere-dijkstra.md), on lit le plus court trajet en remontant les prédécesseurs depuis l'arrivée.

::: demonstration Le parcours en largeur donne les vraies distances

**Données.** Un graphe, un départ $M$, la file du parcours en largeur.

**Raisonnement.** Démonstration directe : on suit l'ordre de la file, couche par couche.

Le départ est seul dans la file au début. Sa distance est nulle :

$$d(M) = 0$$

Les voisins de $M$ entrent ensuite dans la file. Ils sont à une liaison de $M$ :

$$d(v) = 0 + 1 = 1$$

Quand ces sommets sortent, ils font entrer leurs voisins encore jamais vus. Ces nouveaux sommets ne sont pas à distance 0 ou 1, sinon ils auraient déjà été vus. Une liaison les relie à un sommet de distance 1 :

$$d(w) = 1 + 1 = 2$$

La file reçoit tous les sommets de distance 1 avant le premier de distance 2. Elle les rend dans le même ordre, parce qu'une file sert le plus ancien d'abord.

On recommence couche par couche : un sommet découvert depuis la couche $k$, et jamais vu avant, est à la distance $k + 1$.

**Conclusion.** Le parcours en largeur traite les sommets par distance croissante, et la valeur $d(v) = d(u) + 1$ qu'il note est bien le plus petit nombre de liaisons de $M$ à $v$.

:::

## Le travail d'un parcours

Chaque sommet atteignable entre une seule fois en attente, puisqu'on ne remet jamais en attente un sommet vu. Quand il sort, on examine toutes les liaisons qui le touchent : son degré.

La [formule des degrés](graphes-modeles-relations.md) donne la somme des degrés. Pour un graphe connexe à $n$ sommets et $a$ arêtes, le nombre d'opérations élémentaires vaut :

$$N_{\text{opérations}} = n + 2a$$

**Ce que cela représente.**

- **Données.** Un graphe connexe à $n$ sommets et $a$ arêtes.
- **Méthode.** Un retrait par sommet, et un examen par bout d'arête : $\sum \deg(v) = 2a$.
- **Résultat.** $N_{\text{opérations}} = n + 2a$ : le travail est proportionnel à la taille du graphe.
- **Interprétation.** Un réseau dix fois plus grand demande environ dix fois plus de travail, pas cent fois.

## Repérer un cycle et la connexité

Deux usages du parcours reviennent sans cesse :

- **Connexité.** Le graphe est connexe quand le parcours lancé depuis un sommet en voit $n$.
- **Cycle.** Dans un graphe non orienté, une liaison vers un sommet déjà vu, autre que celui d'où l'on vient, ferme un cycle.

![1. Couches du parcours en largeur : un sommet u de la couche k fait entrer son voisin v jamais vu dans la couche k + 1, d(v) = d(u) + 1. 2. Détection d'un cycle : en B, venu de C, la liaison B-M mène à M déjà vu, autre que C : elle ferme le cycle M, A, C, B](img/par-formules.svg)

**Sur le schéma.**

- **Dessin 1.** La flèche orange fait passer de la couche $k$ à la couche $k + 1$ : $d(v) = d(u) + 1$.
- **Dessin 2.** En B, on vient de C ; la liaison rouge B–M mène à M, déjà vu.
- **Interprétation.** Le chemin orange et la liaison rouge forment la boucle M → A → C → B → M.

Pour la connexité, on compare le nombre de sommets vus au nombre total :

$$N_{\text{vus}} = n$$

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $d(v)$ | distance du départ au sommet $v$ | 4 allées du magasin au contrôle |
| $p(v)$ | prédécesseur de $v$ dans le parcours | $p(K) = E$ |
| $n$ | nombre de sommets | 7 postes |
| $a$ | nombre d'arêtes | 8 allées |
| $N_{\text{vus}}$ | nombre de sommets vus par le parcours | 7 si tout est relié |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    C["Chaînes, connexité<br/>(Tle)"] --> P["Parcours en largeur<br/>et en profondeur (Tle)"]
    B["Fil 5 : boucles (2nde),<br/>listes (1re)"] --> P
    P --> D["Dijkstra : poids<br/>sur les liaisons (Tle)"]
    P --> R["Centralités,<br/>PageRank (Tle)"]
```

Le [cours sur les chaînes](graphes-chaines-cycles-euler.md) définissait la connexité. Le parcours la **vérifie** sur un réseau trop grand pour être regardé. Le programme est une [boucle](../fil-5-algorithmique/algorithmique-boucles.md) `while` qui tourne tant que la file n'est pas vide.

Le maillon suivant donne une longueur à chaque liaison. Le parcours en largeur ne suffit plus : l'algorithme de [Dijkstra](graphes-pondere-dijkstra.md) le généralise, en reprenant le sommet en attente **le moins coûteux** au lieu du plus ancien. Les [centralités](graphes-centralite-pagerank.md) utilisent ensuite les distances pour trouver les sommets clés d'un réseau.

# Exemple travaillé

**Le plus court trajet en allées.** L'atelier compte sept postes. Les allées relient M–A, M–B, A–C, B–C, B–D, C–E, D–E et E–K. En combien d'allées au minimum va-t-on du magasin M au contrôle K, et par où ?

**Étape 1, ranger les voisins.** On écrit la liste des voisins de chaque poste, dans l'ordre alphabétique avec M en premier :

- **M.** A, B.
- **A et B.** A : M, C ; B : M, C, D.
- **C et D.** C : A, B, E ; D : B, E.
- **E et K.** E : C, D, K ; K : E.

**Étape 2, dérouler la file.** À chaque ligne, on retire le premier sommet de la file et on ajoute ses voisins jamais vus.

| File avant | Sommet retiré | Voisins nouveaux | Distances notées |
|---|---|---|---|
| M | M | A, B | $d(A) = d(B) = 1$ |
| A, B | A | C | $d(C) = 2$ |
| B, C | B | D (C est déjà vu) | $d(D) = 2$ |
| C, D | C | E | $d(E) = 3$ |
| D, E | D | aucun (E est déjà vu) | — |
| E | E | K | $d(K) = 4$ |
| K | K | aucun | — |

**Étape 3, remonter les prédécesseurs.** K a été découvert par E, E par C, C par A, A par M :

$$K \leftarrow E \leftarrow C \leftarrow A \leftarrow M$$

**Étape 4, vérifier.** Le trajet M → A → C → E → K emprunte 4 allées, et c'est bien la valeur notée :

$$d(K) = 4$$

Le parcours a vu les 7 postes : l'atelier est connexe.

```python run
from collections import deque

allees = [("M", "A"), ("M", "B"), ("A", "C"), ("B", "C"),
          ("B", "D"), ("C", "E"), ("D", "E"), ("E", "K")]
voisins = {}
for a, b in allees:
    voisins.setdefault(a, []).append(b)
    voisins.setdefault(b, []).append(a)

distance = {"M": 0}
predecesseur = {"M": None}
file = deque(["M"])
while file:
    u = file.popleft()                 # le plus ancien
    for v in sorted(voisins[u]):
        if v not in distance:          # jamais vu
            distance[v] = distance[u] + 1
            predecesseur[v] = u
            file.append(v)

trajet, s = [], "K"
while s is not None:
    trajet.insert(0, s)
    s = predecesseur[s]
print(distance)
print(" -> ".join(trajet), ":", distance["K"], "allées")
print("postes vus :", len(distance), "sur", len(voisins))
```

![Parcours en largeur depuis M : arbre orange M-A, M-B, A-C, B-D, C-E, E-K ; distances M 0, A 1, B 1, C 2, D 2, E 3, K 4 ; plus court trajet M, A, C, E, K en 4 liaisons ; B-C et D-E en pointillé ne servent pas](img/par-graphe-ex.svg)

**Sur le graphe.**

- **Couleurs.** Chaque couche de l'étape 2 a sa couleur, de M (vert, 0) à K (rouge, 4).
- **Flèches orange.** Elles relient chaque poste à son prédécesseur : 6 flèches pour 7 postes.
- **Trait épais.** Le trajet de l'étape 3, de longueur $d(K) = 4$.
- **Interprétation.** Les allées B–C et D–E, en pointillé, ne raccourcissent aucun trajet depuis M.

# Pièges classiques

> **Piège classique** : oublier de marquer un sommet comme vu au moment où on le met en attente. Il peut alors entrer deux fois dans la file, et sur un graphe avec un cycle, le programme ne s'arrête plus.

> **Piège n°2** : croire que le parcours en profondeur donne les distances. Dans l'exercice 1, il atteint B en quatrième position, par M → A → C → B, alors que B est voisin de M : $d(B) = 1$. Seul le parcours en largeur donne les distances.

> **Piège n°3** : appliquer le parcours en largeur à des liaisons de longueurs différentes. Il compte des liaisons, pas des mètres. Dès que les allées n'ont pas la même longueur, il faut l'algorithme de [Dijkstra](graphes-pondere-dijkstra.md).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — En profondeur, et les cycles

On reprend l'atelier de l'exemple, avec les mêmes listes de voisins.

1. Faire le parcours en profondeur depuis M, en prenant toujours le premier voisin jamais vu de la liste. Donner l'ordre de visite.
2. Quelles liaisons mènent à un sommet déjà vu, autre que celui d'où l'on vient ? Quels cycles ferment-elles ?

**Solution**

1. On part de M et on va en A, son premier voisin. De A, le premier voisin nouveau est C. De C, le premier voisin nouveau est B (A est déjà vu). De B, on va en D, puis de D en E, puis de E en K. L'ordre est M, A, C, B, D, E, K.

2. En B, la liaison B–M mène à M, déjà vu, et on ne vient pas de M : elle ferme le cycle M, A, C, B. En E, la liaison E–C mène à C, déjà vu, et on vient de D : elle ferme le cycle C, B, D, E.

::: demonstration

**Données.** Les listes de voisins de l'exemple ; un parcours en profondeur depuis M.

**Raisonnement.** Démonstration directe : on suit l'algorithme pas à pas, puis on compte les liaisons.

Le chemin suivi est la suite des descentes :

$$M \to A \to C \to B \to D \to E \to K$$

Ce chemin utilise 6 liaisons pour 7 sommets. Le graphe en a 8, donc il en reste :

$$8 - 6 = 2$$

Ce sont B–M et C–E. Chacune relie deux sommets déjà reliés par le chemin. Avec B–M, le trajet M → A → C → B revient en M :

$$M \to A \to C \to B \to M$$

Avec E–C, le trajet C → B → D → E revient en C :

$$C \to B \to D \to E \to C$$

**Conclusion.** L'ordre de visite est M, A, C, B, D, E, K, et les deux liaisons B–M et E–C ferment les cycles M, A, C, B et C, B, D, E.

:::

```python run
allees = [("M", "A"), ("M", "B"), ("A", "C"), ("B", "C"),
          ("B", "D"), ("C", "E"), ("D", "E"), ("E", "K")]
voisins = {}
for a, b in allees:
    voisins.setdefault(a, []).append(b)
    voisins.setdefault(b, []).append(a)
for s in voisins:
    voisins[s].sort(key="MABCDEK".index)

ordre, retours = [], []


def profondeur(u, venu_de):
    ordre.append(u)
    for v in voisins[u]:
        if v not in ordre:
            profondeur(v, u)          # on s'enfonce
        elif v != venu_de and (v, u) not in retours:
            retours.append((u, v))    # liaison vers un sommet déjà vu


profondeur("M", None)
print("ordre :", ", ".join(ordre))
print("liaisons qui ferment un cycle :", retours)
```

![Exercice 1 : parcours en profondeur depuis M, ordre M, A, C, B, D, E, K ; arbre orange M-A, A-C, C-B, B-D, D-E, E-K ; les arêtes B-M et E-C en rouge mènent à des sommets déjà vus : deux cycles M, A, C, B et C, B, D, E](img/par-graphe-ex1.svg)

**Sur le graphe.**

- **Numéros.** Ils donnent l'ordre de visite de la question 1, de n° 1 (M) à n° 7 (K).
- **Flèches orange.** Le chemin suivi en s'enfonçant, avec 6 liaisons.
- **Pointillés rouges.** Les liaisons B–M et E–C de la question 2.
- **Interprétation.** Chaque pointillé rouge ajouté au chemin orange forme une boucle : deux liaisons de trop, deux cycles.

## Exercice 2 — Un câble coupé dans le réseau de l'usine

Huit machines sont reliées par dix câbles : 1–2, 1–3, 2–3, 3–4, 4–5, 5–6, 6–7, 6–8, 7–8 et 4–7. Le serveur est branché sur la machine 1.

1. Le câble 4–7 est coupé. Le serveur atteint-il encore toutes les machines ?
2. Le câble 5–6 est coupé à son tour. Quelles machines sont isolées du serveur ?

**Solution**

1. On parcourt depuis 1 sans le câble 4–7. On atteint 2 et 3, puis 4 par 3, puis 5 par 4, puis 6 par 5, puis 7 et 8 par 6. Les 8 machines sont vues : le réseau reste connexe.

2. Sans 4–7 ni 5–6, le parcours depuis 1 voit 2, 3, 4 et 5, puis s'arrête : 5 n'a plus d'autre voisin. Seules 5 machines sont vues. Les machines 6, 7 et 8 forment un morceau à part : elles sont isolées du serveur.

::: demonstration

**Données.** Huit machines, dix câbles ; on retire 4–7, puis 5–6.

**Raisonnement.** Démonstration directe : on compare le nombre de sommets vus au nombre total.

Sans le câble 4–7, le parcours depuis 1 voit toutes les machines :

$$N_{\text{vus}} = 8 = n$$

Le réseau est connexe. Sans 4–7 ni 5–6, le parcours depuis 1 s'arrête à la machine 5 :

$$N_{\text{vus}} = 5 < 8$$

Le réseau n'est plus connexe. Le nombre de machines isolées est la différence :

$$8 - 5 = 3$$

Un parcours lancé depuis 6 voit 6, 7 et 8 : c'est le second morceau.

**Conclusion.** Après la coupure de 4–7, le réseau reste connexe ; après celle de 5–6, il se coupe en deux morceaux, et les machines 6, 7 et 8 sont isolées du serveur.

:::

```python run
from collections import deque

cables = [(1, 2), (1, 3), (2, 3), (3, 4), (4, 5),
          (5, 6), (6, 7), (6, 8), (7, 8), (4, 7)]


def vues_depuis(depart, liste):
    voisins = {m: [] for m in range(1, 9)}
    for a, b in liste:
        voisins[a].append(b)
        voisins[b].append(a)
    vues, file = {depart}, deque([depart])
    while file:
        u = file.popleft()
        for v in voisins[u]:
            if v not in vues:
                vues.add(v)
                file.append(v)
    return sorted(vues)


sans_47 = [c for c in cables if c != (4, 7)]
sans_47_56 = [c for c in sans_47 if c != (5, 6)]
print("sans 4-7 :", vues_depuis(1, sans_47))
print("sans 4-7 ni 5-6 :", vues_depuis(1, sans_47_56))
print("depuis 6 :", vues_depuis(6, sans_47_56))
```

![Exercice 2 : 1. Câble 4-7 coupé (croix rouge) : depuis la machine 1 on atteint encore les 8 machines par 4, 5, 6 : réseau connexe. 2. Câble 5-6 coupé aussi : deux morceaux, machines 1 à 5 en bleu, machines 6, 7, 8 en orange, injoignables depuis 1](img/par-graphe-ex2.svg)

**Sur le graphe.**

- **Dessin 1.** Malgré la croix sur 4–7, le chemin 4 → 5 → 6 relie encore les deux moitiés.
- **Dessin 2.** La seconde croix sur 5–6 coupe ce dernier chemin : le morceau orange 6, 7, 8 est isolé.
- **Interprétation.** Le câble 5–6 était devenu le seul passage : c'est lui qu'il fallait réparer en premier.

## Exercice 3 — Le trajet d'un chariot autonome (exercice pivot : logistique interne)

Un chariot autonome se déplace dans un atelier découpé en cases de 2 m, 6 colonnes sur 4 rangées. Il passe d'une case à une case voisine, en ligne ou en colonne. Les machines occupent les 3 cases du bas de la colonne 3 et les 3 cases du haut de la colonne 5.

Le chariot part de la case S, en bas à gauche, et doit livrer la case T, en haut à droite.

![Plan de l'atelier pour l'exercice 3 : 6 colonnes sur 4 rangées de cases de 2 m (12 m sur 8 m) ; une machine occupe le bas de la colonne 3, une autre le haut de la colonne 5 ; le chariot part de S en bas à gauche et livre T en haut à droite](img/par-atelier.svg)

1. Combien de déplacements au minimum ? Quelle distance parcourt-il ?
2. Une palette est posée sur la seule case libre de la colonne 3. Que doit signaler le chariot ?

**Solution**

1. Chaque case libre est un sommet, chaque passage entre deux cases voisines une liaison. Le parcours en largeur depuis S écrit la distance de chaque case. Il trouve 14 déplacements jusqu'à T, soit 28 m. Sans obstacle, en ligne et en colonne, il en faudrait 8 : les machines imposent un détour de 6 déplacements.

2. Avec la palette, la colonne 3 est entièrement bouchée. Le parcours depuis S ne voit que les 8 cases des colonnes 1 et 2 : T n'est jamais atteinte. Le chariot doit signaler qu'aucun trajet n'existe, au lieu de chercher sans fin.

::: demonstration

**Données.** Une grille de 6 × 4 cases de 2 m, 6 cases occupées, le départ S et l'arrivée T.

**Raisonnement.** Démonstration directe : le parcours en largeur donne la distance en déplacements, puis on convertit en mètres.

Le parcours note, pour chaque case découverte depuis la case $u$ :

$$d(v) = d(u) + 1$$

Il atteint T avec la valeur :

$$d(T) = 14$$

Chaque déplacement fait 2 m. La distance parcourue vaut :

$$L = 14 \times 2 = 28 \text{ m}$$

Sans machines, il faudrait 5 déplacements en ligne et 3 en colonne :

$$5 + 3 = 8$$

Le détour vaut donc :

$$14 - 8 = 6$$

Avec la palette, les cases libres sont $24 - 6 - 1 = 17$, mais le parcours n'en voit que 8 :

$$N_{\text{vus}} = 8 < 17$$

**Conclusion.** Le chariot livre T en 14 déplacements, soit 28 m ; si la palette bouche la colonne 3, T devient injoignable et le chariot doit le signaler.

:::

```python run
from collections import deque

LARGEUR, HAUTEUR, CASE = 6, 4, 2          # cases de 2 m
machines = {(2, 0), (2, 1), (2, 2), (4, 1), (4, 2), (4, 3)}
S, T = (0, 0), (5, 3)


def distances(obstacles):
    d, file = {S: 0}, deque([S])
    while file:
        x, y = file.popleft()
        for v in ((x + 1, y), (x, y + 1), (x - 1, y), (x, y - 1)):
            libre = 0 <= v[0] < LARGEUR and 0 <= v[1] < HAUTEUR and v not in obstacles
            if libre and v not in d:
                d[v] = d[(x, y)] + 1
                file.append(v)
    return d


d = distances(machines)
print("déplacements :", d[T], "soit", d[T] * CASE, "m")
avec_palette = distances(machines | {(2, 3)})
print("cases vues avec la palette :", len(avec_palette), "; T atteinte :", T in avec_palette)
```

![Exercice 3 : 1. Atelier de 6 cases sur 4, machines en gris ; chaque case porte sa distance au départ S ; le chariot atteint T en 14 déplacements par le chemin orange. 2. Une palette bloque la case du haut de la colonne 3 : les cases de droite n'ont plus de distance, T est injoignable](img/par-graphe-ex3.svg)

**Sur le graphe.**

- **Nombres.** Chaque case porte sa distance à S : 1, puis 2, et ainsi de suite jusqu'à 14 en T.
- **Cases orange.** Un plus court trajet : il monte par la colonne 2, passe en haut de la colonne 3 et redescend par la colonne 4.
- **Dessin 2.** La palette bouche le seul passage : les cases de droite gardent un tiret.
- **Interprétation.** Le parcours dit en même temps la longueur du trajet et s'il existe un trajet.

# Ce qu'il faut retenir

- Un parcours visite chaque sommet atteignable une seule fois : on marque un sommet comme vu dès qu'on le met en attente.
- En largeur, une file sert le sommet le plus ancien ; on obtient les distances.
  - $\boldsymbol{d(v) = d(u) + 1}$
- En profondeur, une pile (ou la récursivité) sert le plus récent ; une liaison vers un sommet déjà vu, autre que le précédent, ferme un cycle.
- Le graphe est connexe quand le parcours voit tous les sommets.
  - $\boldsymbol{N_{\text{vus}} = n}$
- Le travail est proportionnel à la taille du graphe.
  - $\boldsymbol{N_{\text{opérations}} = n + 2a}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver le trajet avec le moins de liaisons | parcours en largeur, $d(v) = d(u) + 1$ | Exemple travaillé |
| Retrouver le trajet lui-même | remonter les prédécesseurs | Exemple travaillé |
| Savoir si un réseau a des boucles | parcours en profondeur, liaison vers un sommet déjà vu | Exercice 1 |
| Savoir si tout est relié | comparer $N_{\text{vus}}$ et $n$ | Exercice 2 |
| Guider un robot dans une grille | une case = un sommet, parcours en largeur | Exercice 3 |
| Tenir compte de longueurs différentes | algorithme de Dijkstra | Pièges classiques |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Chaînes dans un graphe](https://youtu.be/88D9yWJAYYk)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Matrice d'adjacence associée à un graphe](https://youtu.be/JMBCVKiVsic)
- [Vidéos : parcours en largeur et en profondeur d'un graphe, NSI terminale (YouTube)](https://www.youtube.com/results?search_query=parcours+en+largeur+profondeur+graphe+NSI+terminale)
- [Vidéos : file et pile en Python (YouTube)](https://www.youtube.com/results?search_query=file+pile+python+NSI)
- [Programme de NSI de terminale, algorithmes sur les graphes (Éduscol, PDF)](https://eduscol.education.gouv.fr/sites/default/files/document/spe247annexe1158933pdf-89502.pdf)
- [Cours de graphes de CPGE : parcours en profondeur et en largeur, Dijkstra (SlideShare)](https://fr.slideshare.net/slideshow/cours-graphes1/94678181)
- [P. Leleux, Les technologies graphes, leurs applications et leurs outils, partie 1 (Smals Research, 2025)](https://www.smals.be/nl/content/les-technologies-graphes-leurs-applications-et-leurs-outils-un-tour-dhorizon-partie-1)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
