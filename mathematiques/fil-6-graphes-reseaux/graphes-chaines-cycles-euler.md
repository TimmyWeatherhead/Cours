---
id: Timmy-MAT-GRA-GCHA-001
titre: Chaînes, cycles et ponts de Königsberg : quand un parcours complet existe-t-il ?
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, graphes, chaîne, cycle, connexité, eulérien, matrice d'adjacence]
ordre: 2
resume: Suivre les arêtes sans lever le crayon. Une règle sur les degrés impairs dit, sans essayer, si une tournée peut passer une fois dans chaque allée. La matrice d'adjacence compte les trajets d'une longueur donnée.
---

> **Fil rouge 6 (graphes & réseaux)** · **Vient de** : [sommets, arêtes, degrés](graphes-modeles-relations.md) · [matrices et rotations](../fil-2-geometrie-vecteurs/matrices-rotations.md) (fil 2) · **Sert à** : [plus court chemin, Dijkstra](graphes-pondere-dijkstra.md), [ordonnancement, PERT](graphes-ordonnancement-pert.md) (BUT)

> **Programme officiel** · Programme de mathématiques expertes de terminale générale (BO spécial n° 8 du 25 juillet 2019) · graphes et matrices : chaîne, longueur d'une chaîne, graphe connexe, matrice d'adjacence, nombre de chemins de longueur $n$ lu dans $M^n$ (démonstration du programme) · la chaîne fermée est un complément de vocabulaire · l'« étude de graphes eulériens » n'est qu'un problème possible, hors contenus : la condition d'Euler est donnée en approfondissement, comme le cycle hamiltonien, absent du programme

**À la fin de ce cours, vous saurez :**

- suivre une chaîne, donner sa longueur et dire si un réseau est connexe (exercice 1) ;
- dire si une tournée peut passer une seule fois partout, et d'où partir (exercices 1, 2 et 6) ;
- compter des trajets avec les puissances d'une matrice (exercices 3 et 4) ;
- fermer une tournée au plus court en reprenant les bonnes allées (exercice 5) ;
- réduire les amorçages d'une découpe plasma (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Suivre les arêtes : chaînes et chaînes fermées

Dans le [cours précédent](graphes-modeles-relations.md), le graphe était une photo des relations. On le parcourt maintenant : on part d'un sommet, on suit une arête, puis une autre, et ainsi de suite.

```mermaid
flowchart TB
    G["Graphe :<br/>sommets, arêtes"] --> C["Chaîne :<br/>suivre les arêtes"]
    C --> L["Longueur :<br/>nombre d'arêtes"]
    C --> F["Chaîne fermée :<br/>retour au départ"]
    G --> X["Connexe :<br/>une chaîne partout"]
    G --> M["Matrice :<br/>le graphe en tableau"]
```

<!-- zone-niveau chaine-longueur : Seconde → Terminale -->
::: niveau Seconde
Imaginons le plan d'un atelier : chaque poste est un point (on dit un **sommet**), et chaque allée qui relie deux postes est une ligne (on dit une **arête**). Ce dessin de points et de lignes s'appelle un **graphe** ; il n'est pas au programme de Seconde, on l'étudie en Terminale, dans l'option mathématiques expertes.

Un trajet qui va de poste en poste en suivant les allées s'appelle une **chaîne**. Sa **longueur** est le nombre d'allées empruntées, pas le nombre de postes visités. Par exemple, le trajet P1 → P2 → P3 → P4 passe par 4 postes mais n'emprunte que 3 allées : sa longueur est 3.

Un trajet qui revient à son poste de départ s'appelle une **chaîne fermée**. Le trajet P1 → P2 → P3 → P1 est une chaîne fermée de longueur 3. Ce mot est un simple complément de vocabulaire : le programme de mathématiques expertes ne parle que de la chaîne et de sa longueur.

Une chaîne fermée qui ne reprend jamais deux fois la même allée s'appelle un **cycle** : P1 → P2 → P3 → P1 en est un, mais pas l'aller-retour P1 → P2 → P1. Le mot « cycle » est au programme de NSI de Terminale, pas à celui de mathématiques.
:::

::: niveau Première
Un **graphe** est un ensemble de points, les **sommets**, reliés par des lignes, les **arêtes** : par exemple les postes d'un atelier et les allées qui les relient. Les graphes ne sont pas au programme de Première ; on les étudie en Terminale, dans l'option mathématiques expertes.

Une **chaîne** est une suite de sommets dans laquelle deux sommets qui se suivent sont reliés par une arête. En Python, on peut la ranger dans une liste, par exemple `["P1", "P2", "P3", "P4"]`. Sa **longueur** est le nombre d'arêtes empruntées : une liste de 4 sommets donne une chaîne de longueur $4 - 1 = 3$.

Une chaîne dont le dernier sommet est égal au premier s'appelle une **chaîne fermée** : `["P1", "P2", "P3", "P1"]` est une chaîne fermée de longueur 3. Ce terme est un complément de vocabulaire, que le programme de mathématiques expertes ne cite pas.

Une chaîne fermée qui n'emprunte jamais deux fois la même arête s'appelle un **cycle** : `["P1", "P2", "P3", "P1"]` en est un, mais pas `["P1", "P2", "P1"]`, qui reprend l'arête P1–P2. Le cycle est au programme de NSI de Terminale, pas à celui de mathématiques.
:::

::: niveau Terminale
Ce trajet s'appelle une **chaîne**. Sa **longueur** est le nombre d'arêtes empruntées. Une chaîne qui revient à son sommet de départ s'appelle une **chaîne fermée**. Ce terme est un complément : le programme de mathématiques expertes ne cite que la chaîne et sa longueur.

Une chaîne fermée qui n'emprunte jamais deux fois la même arête s'appelle un **cycle**. P1 → P2 → P3 → P1 en est un. P1 → P2 → P1 n'en est pas un, car il reprend l'arête P1–P2. Le cycle est une notion du programme de NSI de Terminale, pas de celui de mathématiques expertes.
:::

![1. Une chaîne P1, P2, P3, P4 de longueur 3, en orange. 2. Une chaîne fermée P1, P2, P3, P1. 3. Un graphe non connexe : le triangle P1, P2, P3 et l'arête P4-P5 ne sont pas reliés](img/eul-chaine.svg)

**Sur le schéma.**

- **Dessin 1.** La chaîne P1 → P2 → P3 → P4 emprunte 3 arêtes : sa longueur est 3.
- **Dessin 2.** Le trajet P1 → P2 → P3 → P1 revient au départ : c'est une chaîne fermée de longueur 3.
- **Interprétation.** La longueur compte les arêtes, pas les sommets.

::: facile
On part d'un sommet.
On suit des arêtes l'une après l'autre.
Ce trajet s'appelle une **chaîne**.
Sa **longueur** est le nombre d'arêtes.
Si on revient au départ, la chaîne est **fermée**.
:::

## Pouvoir aller partout : la connexité

<!-- zone-niveau connexite : Seconde → Terminale -->
::: niveau Seconde
Un réseau d'allées est **connexe** quand on peut aller de n'importe quel poste à n'importe quel autre en suivant les allées, c'est-à-dire par une chaîne. Ce mot sera défini en Terminale, avec les graphes.

Dans le dessin 3, l'allée entre P3 et P4 a disparu. Les 5 postes forment alors deux morceaux séparés : le triangle P1, P2, P3 d'un côté, les postes P4 et P5 de l'autre.

Aucun trajet ne mène de P1 à P4. Pour un atelier, un réseau non connexe, c'est une zone qu'on ne peut pas atteindre depuis le magasin.
:::

::: niveau Première
Un graphe est **connexe** quand, quels que soient les deux sommets choisis, une chaîne les relie. Cette notion sera définie en Terminale, dans l'option mathématiques expertes.

Dans le dessin 3, l'arête P3–P4 a disparu. Les 5 sommets se partagent en deux morceaux : le triangle P1, P2, P3 et l'arête P4–P5.

Pour montrer qu'un graphe n'est pas connexe, un seul contre-exemple suffit : ici, aucune chaîne ne mène de P1 à P4. Pour un atelier, un réseau non connexe, c'est une zone qu'on ne peut pas atteindre depuis le magasin.
:::

::: niveau Terminale
Un graphe est **connexe** quand deux sommets quelconques sont toujours reliés par une chaîne.

Dans le dessin 3, l'arête P3–P4 a disparu. Le graphe est coupé en deux morceaux, et aucune chaîne ne mène de P1 à P4. Pour un atelier, un réseau non connexe, c'est une zone qu'on ne peut pas atteindre depuis le magasin.
:::

::: facile
On peut aller de chaque sommet à chaque autre sommet.
Alors le graphe est **connexe**.
Si une arête manque, le graphe peut être coupé en 2 morceaux.
:::

## Ranger un graphe dans un tableau : la matrice d'adjacence

<!-- zone-niveau matrice-adjacence : Seconde → Terminale -->
::: niveau Seconde
Pour qu'un ordinateur travaille sur un réseau, on le range dans un **tableau à double entrée**, comme un tableau croisé : une ligne et une colonne par poste. Dans la case de la ligne C et de la colonne A, on écrit 1 si une allée relie C et A, et 0 sinon.

Par exemple, pour les postes A, B, C, D reliés par les allées A–B, A–C, B–C et C–D, la ligne C contient 1, 1, 0, 1. Sa somme, $1 + 1 + 0 + 1 = 3$, est le nombre d'allées qui partent de C. Ce tableau s'appellera la **matrice d'adjacence** en Terminale, dans l'option mathématiques expertes, où l'on apprendra à multiplier ces tableaux pour **compter des trajets**.
:::

::: niveau Première
Pour qu'un ordinateur travaille sur un graphe, on le range dans un tableau carré, une ligne et une colonne par sommet.

En Python, c'est une liste de listes : pour les sommets A, B, C, D et les arêtes A–B, A–C, B–C, C–D, on écrit `M = [[0, 1, 1, 0], [1, 0, 1, 0], [1, 1, 0, 1], [0, 0, 1, 0]]`.

Le terme de la ligne $i$ et de la colonne $j$ vaut 1 si les sommets $i$ et $j$ sont reliés, 0 sinon.

La ligne de C, `M[2]`, a pour somme $1 + 1 + 0 + 1 = 3$ : c'est le nombre d'arêtes qui partent de C. Ce tableau s'appelle une **matrice d'adjacence** ; les matrices et leur produit sont au programme de Terminale, dans l'option mathématiques expertes, où ce produit sert à **compter des trajets**.
:::

::: niveau Terminale
Pour qu'un ordinateur travaille sur un graphe, on le range dans un tableau carré. On numérote les $n$ sommets. La **matrice d'adjacence** $M$ a $n$ lignes et $n$ colonnes, et son coefficient $m_{ij}$ dit si les sommets $i$ et $j$ sont adjacents.

Les matrices du [fil 2](../fil-2-geometrie-vecteurs/matrices-rotations.md) servaient à tourner des repères. Ici, le même produit de matrices va **compter des trajets**.
:::

::: facile
Un ordinateur range le graphe dans un tableau.
Ce tableau s'appelle la **matrice d'adjacence**.
On écrit 1 quand 2 sommets sont reliés.
On écrit 0 sinon.
Avec ce tableau, on compte les trajets.
:::

## Le vocabulaire

| Terme | Définition | Exemple à l'atelier |
|---|---|---|
| chaîne | suite de sommets reliés par des arêtes | un trajet entre deux postes |
| longueur d'une chaîne | nombre d'arêtes empruntées | nombre de travées parcourues |
| chaîne fermée (complément de vocabulaire) | chaîne qui revient à son départ | une tournée qui boucle |
| cycle (programme de NSI) | chaîne fermée qui n'emprunte jamais deux fois la même arête | une tournée sans repasser dans une travée |
| graphe connexe | une chaîne relie deux sommets quelconques | toutes les zones sont accessibles |
| matrice d'adjacence | tableau des 1 (adjacents) et des 0 | tableau des travées entre zones |
| chaîne eulérienne (approfondissement) | chaîne qui emprunte chaque arête une fois | une inspection de toutes les travées |

> **À retenir** : le coefficient $(i, j)$ de $M^n$ est le nombre de chaînes de longueur $n$ qui vont de $i$ à $j$. En approfondissement : une chaîne eulérienne existe quand le graphe est connexe et qu'il a 0 ou 2 sommets de degré impair.

# Les formules

## La matrice d'adjacence

Pour un graphe à $p$ sommets numérotés, le coefficient de la ligne $i$ et de la colonne $j$ vaut :

$$m_{ij} = \begin{cases} 1 & \text{si les sommets } i \text{ et } j \text{ sont adjacents} \\ 0 & \text{sinon} \end{cases}$$

![1. Graphe A, B, C, D avec les arêtes A-B, A-C, B-C, C-D. 2. Sa matrice d'adjacence, lignes A (0, 1, 1, 0), B (1, 0, 1, 0), C (1, 1, 0, 1), D (0, 0, 1, 0) ; sommes des lignes 2, 2, 3, 1, égales aux degrés](img/eul-matrice.svg)

::: demonstration La matrice est symétrique et ses lignes donnent les degrés

**Données.** Un graphe non orienté à $p$ sommets, sans boucle, avec au plus une arête entre deux sommets ; sa matrice d'adjacence $M$, de coefficients $m_{ij}$.

**On cherche.** Le lien entre $m_{ij}$ et $m_{ji}$, et la somme des coefficients d'une ligne.

**Raisonnement.** Démonstration directe : on revient à la définition de $m_{ij}$, qui vaut 1 quand $i$ et $j$ sont adjacents et 0 sinon.

**Étape 1, la symétrie.** L'arête entre $i$ et $j$ est la même que l'arête entre $j$ et $i$. Les deux coefficients valent donc 1 ensemble, ou 0 ensemble :

$$m_{ij} = m_{ji}$$

**Étape 2, la somme d'une ligne.** Dans la ligne $i$, chaque voisin de $i$ apporte 1, et chaque autre sommet apporte 0. La somme compte donc les voisins de $i$ :

$$\sum_{j} m_{ij} = \deg(i)$$

**Conclusion.** La matrice d'adjacence est symétrique, et la somme de la ligne $i$ est le degré du sommet $i$. C'est un contrôle rapide d'une matrice écrite à la main.

**Source.** [Mathieu Sablik, *Graphe et langage*, université de Toulouse, partie I.3.4, « Matrices d'adjacence », et partie I.2.3 pour le degré](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf)

:::

**Ce que cela représente.**

- **Données.** Dessin 1 : un graphe à 4 sommets ; dessin 2 : sa matrice $M$.
- **Méthode.** L'arête A–B donne $m_{AB} = 1$ et $m_{BA} = 1$, donc $m_{ij} = m_{ji}$ : la matrice est symétrique.
- **Résultat.** La somme de la ligne C vaut $1 + 1 + 0 + 1 = 3 = \deg(C)$.
- **Interprétation.** Chaque 1 orange est un bout d'arête ; la somme d'une ligne est le degré du sommet.

## Les puissances de M comptent les chaînes

Calculons le coefficient $(i, j)$ de $M^2 = M \times M$. Par la règle du produit de matrices :

$$\left(M^2\right)_{ij} = \sum_{k} m_{ik} \, m_{kj}$$

Le produit $m_{ik} \, m_{kj}$ vaut 1 seulement si $i$ est adjacent à $k$ **et** $k$ est adjacent à $j$. C'est le cas exactement quand $i \to k \to j$ est une chaîne de longueur 2. La somme compte donc ces chaînes.

Le même raisonnement, répété, donne la propriété du programme :

$$\left(M^n\right)_{ij} = \text{nombre de chaînes de longueur } n \text{ de } i \text{ à } j$$

::: demonstration Pourquoi M² compte les chaînes de longueur 2

**Données.** Un graphe à $p$ sommets et sa matrice d'adjacence $M$ ; deux sommets $i$ et $j$.

**Raisonnement.** Démonstration par récurrence : le cas des chaînes de longueur 2, puis le passage de la longueur $n - 1$ à la longueur $n$ par $M^n = M^{n-1} \times M$.

Le coefficient de $M^2$ est le produit de la ligne $i$ par la colonne $j$ :

$$\left(M^2\right)_{ij} = m_{i1} m_{1j} + m_{i2} m_{2j} + \dots + m_{ip} m_{pj}$$

Chaque facteur vaut 0 ou 1. Un produit $m_{ik} m_{kj}$ vaut donc 1 quand les deux facteurs valent 1 :

$$m_{ik} = 1 \quad \text{et} \quad m_{kj} = 1$$

Cela veut dire que $i$ est adjacent à $k$ et que $k$ est adjacent à $j$. Le trajet $i \to k \to j$ est alors une chaîne de longueur 2 qui passe par $k$.

Dans tous les autres cas, le produit vaut 0. La somme ajoute donc 1 pour chaque sommet intermédiaire $k$ possible.

Pour une longueur $n$ quelconque, on écrit $M^n = M^{n-1} \times M$ :

$$\left(M^n\right)_{ij} = \sum_{k} \left(M^{n-1}\right)_{ik} \, m_{kj}$$

Par hypothèse de récurrence, $\left(M^{n-1}\right)_{ik}$ est le nombre de chaînes de longueur $n - 1$ de $i$ à $k$. Multiplié par $m_{kj}$, il compte celles que l'on prolonge par l'arête de $k$ à $j$. Toute chaîne de longueur $n$ de $i$ à $j$ s'obtient ainsi d'une seule façon, avec pour $k$ son avant-dernier sommet.

**Conclusion.** $\left(M^2\right)_{ij}$ est le nombre de chaînes de longueur 2 de $i$ à $j$, et de proche en proche $\left(M^n\right)_{ij}$ est le nombre de chaînes de longueur $n$.

**Source.** [Mathieu Sablik, *Graphe et langage*, université de Toulouse, proposition II.1](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf)

:::

![1. Triangle A, B, C : chaînes de longueur 2 issues de A, A-B-A et A-C-A (2 chaînes vers A), A-C-B (1 chaîne vers B). 2. La matrice M² : 2 sur la diagonale, 1 ailleurs](img/eul-puissance.svg)

**Ce que cela représente.**

- **Données.** Le triangle A, B, C et sa matrice $M^2$ (dessin 2).
- **Méthode.** Une chaîne par sommet intermédiaire : $\left(M^2\right)_{AA} = m_{AB} m_{BA} + m_{AC} m_{CA} = 1 + 1$ (dessin 1).
- **Résultat.** Deux reviennent à A, une arrive en B : $\left(M^2\right)_{AA} = 2$ et $\left(M^2\right)_{AB} = 1$.
- **Interprétation.** Le calcul de la matrice et le comptage sur le dessin donnent les mêmes nombres.

## Approfondissement : la condition d'Euler (problème possible du programme, hors contenus)

### Les sept ponts de Königsberg

En 1736, les habitants de Königsberg se demandaient s'ils pouvaient faire une promenade qui traverse chacun des sept ponts de la ville une seule fois. La rivière sépare la rive nord A, la rive sud B, l'île C et la rive est D.

![1. Plan de Königsberg : rive nord A, rive sud B, île C et rive est D séparées par la rivière, 7 ponts en orange (deux entre A et C, deux entre B et C, un entre A et D, un entre B et D, un entre C et D). 2. Le graphe : A degré 3, B degré 3, C degré 5, D degré 3](img/eul-konigsberg.svg)

Le mathématicien Leonhard Euler ne garde que l'essentiel : une rive devient un sommet, un pont devient une arête (dessin 2). La question devient : existe-t-il une chaîne qui emprunte **chaque arête exactement une fois** ?

Une telle chaîne s'appelle une **chaîne eulérienne**. Euler a montré que la réponse tient en une phrase sur les degrés. C'est l'acte de naissance de la théorie des graphes.

```mermaid
flowchart TB
    K["Königsberg, 1736 :<br/>7 ponts, 4 rives"] --> G["Rive = sommet<br/>pont = arête"]
    G --> Q["Chaque arête<br/>une seule fois ?"]
    Q --> R["Compter les<br/>degrés impairs"]
    R --> O["0 ou 2 : oui"]
    R --> N["4 ou plus : non"]
```

### La condition

On note $N_{\text{impairs}}$ le nombre de sommets de degré impair. Un graphe connexe a une chaîne eulérienne si et seulement si :

$$N_{\text{impairs}} = 0 \quad \text{ou} \quad N_{\text{impairs}} = 2$$

Avec 2 sommets impairs, ce sont eux le départ et l'arrivée. Avec 0, la chaîne est fermée : elle revient au départ.

::: demonstration Pourquoi un sommet traversé a un degré pair

**Données.** Une chaîne eulérienne d'un graphe connexe : elle emprunte chaque arête une seule fois.

**Raisonnement.** Démonstration directe : chaque passage par un sommet utilise deux de ses arêtes, puis on traite à part le départ et l'arrivée.

Prenons un sommet $v$ qui n'est ni le départ ni l'arrivée. Chaque fois que la chaîne passe par $v$, elle y entre par une arête et en ressort par une autre.

Notons $p$ le nombre de passages par $v$. Chaque passage utilise 2 arêtes de $v$ :

$$\deg(v) = 2p$$

Le degré de $v$ est donc pair.

Le départ a une arête de sortie de plus, sans entrée. L'arrivée a une arête d'entrée de plus, sans sortie. Si le départ et l'arrivée sont distincts, leurs degrés valent :

$$\deg(\text{départ}) = 2p' + 1$$

De même pour l'arrivée :

$$\deg(\text{arrivée}) = 2p'' + 1$$

Ce sont les seuls sommets qui peuvent être impairs. Si la chaîne est fermée, le départ et l'arrivée se confondent et leurs deux arêtes « en plus » s'ajoutent : le degré est pair.

**Conclusion.** Un graphe qui a une chaîne eulérienne a 0 ou 2 sommets de degré impair. La réciproque (la chaîne existe dès que le graphe est connexe avec 0 ou 2 sommets impairs) est le théorème d'Euler, admis ici.

**Source.** [Mathieu Sablik, *Graphe et langage*, université de Toulouse, théorème II.4](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf)

:::

![1. Le sommet V traversé deux fois : deux arêtes vertes pour entrer, deux orange pour sortir, degré 4 pair. 2. La chaîne S, X, Y, T : S et T de degré 1 impair, X et Y de degré 2 pair](img/eul-condition.svg)

**Ce que cela représente.**

- **Données.** Dessin 1 : le sommet V traversé deux fois ; dessin 2 : la chaîne S → X → Y → T.
- **Méthode.** Chaque passage consomme une arête d'entrée et une de sortie : $\deg(V) = 2 \times 2$.
- **Résultat.** $\deg(V) = 4$ ; X et Y ont le degré 2, S et T le degré 1.
- **Interprétation.** Seuls le départ et l'arrivée peuvent être impairs.

Pour Königsberg, les degrés sont 3, 3, 5 et 3. Quatre sommets sont impairs :

$$N_{\text{impairs}} = 4$$

La promenade est impossible, quel que soit l'itinéraire essayé.

### Passer par chaque sommet : le cycle hamiltonien

Un technicien de maintenance ne cherche pas toujours à parcourir chaque travée. Souvent, il doit seulement **visiter chaque machine une fois** puis revenir à son point de départ. Les travées qu'il n'emprunte pas ne comptent pas.

Une chaîne fermée qui passe **une seule fois par chaque sommet** s'appelle un **cycle hamiltonien**. La question ressemble à celle d'Euler, mais elle est bien plus difficile :

- **Euler.** On regarde les degrés, et la réponse tombe en une ligne.
- **Hamilton.** Aucune règle simple n'est connue. Il faut essayer les ordres de visite, et leur nombre explose avec le nombre de sommets.

Pour $n$ sommets, un cycle fixé au départ laisse ranger les $n - 1$ autres sommets :

$$N_{\text{ordres}} = (n-1)!$$

Avec 10 machines, cela fait déjà $9! = 362\,880$ ordres à essayer. C'est pourquoi les logiciels de tournées utilisent des méthodes approchées.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $M$ | matrice d'adjacence | tableau des travées entre zones |
| $m_{ij}$ | 1 si $i$ et $j$ sont adjacents, 0 sinon | 1 s'il existe une travée de A à B |
| $M^n$ | puissance $n$ de $M$ | trajets en $n$ travées |
| $N_{\text{impairs}}$ | nombre de sommets de degré impair | 4 zones impaires dans le parc |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Sommets, arêtes,<br/>degrés (Tle)"] --> N["Chaînes, connexité,<br/>matrice (Tle)"]
    M["Matrices<br/>(fil 2)"] --> N
    N --> E1["Plus court chemin,<br/>Dijkstra"]
    N --> E2["Ordonnancement,<br/>PERT (BUT)"]
```

Le [cours précédent](graphes-modeles-relations.md) a établi la formule des degrés : le nombre de sommets impairs est toujours pair. Ce cours en fait un outil. Avec 0 ou 2 sommets impairs, une tournée complète existe.

Les [matrices du fil 2](../fil-2-geometrie-vecteurs/matrices-rotations.md) trouvent ici un second métier : le comptage de trajets.

Le maillon suivant pose une autre question : parmi toutes les chaînes d'un point à un autre, laquelle est **la plus courte** ? Chaque arête reçoit une longueur, et l'algorithme de [Dijkstra](graphes-pondere-dijkstra.md) trouve la réponse. Au BUT, l'[ordonnancement PERT](graphes-ordonnancement-pert.md) cherche au contraire la chaîne la plus longue : elle fixe la durée d'un projet.

# Exemple travaillé

**Inspecter toutes les travées d'un parc machines.** Un magasinier doit passer dans chaque travée d'un parc, en partant du magasin M et en y revenant. Les travées relient le magasin M et les zones A, B, C, D : M–A, M–B, A–B, A–C, B–C et C–D.

Peut-il tout parcourir sans repasser dans une travée ? Sinon, combien de travées doit-il refaire au minimum ?

**Étape 1, vérifier la connexité.** Depuis M, on atteint A et B, puis C par A, puis D par C. Tous les sommets sont atteignables : le graphe est connexe.

**Étape 2, compter les degrés.** M touche A et B : degré 2. A touche M, B, C : degré 3. B touche M, A, C : degré 3. C touche A, B, D : degré 3. D touche C : degré 1. On contrôle avec la formule des degrés :

$$2 + 3 + 3 + 3 + 1 = 12$$

$$2 \times 6 = 12 \quad ✓$$

**Étape 3, appliquer la condition d'Euler (approfondissement).** Quatre sommets sont impairs : A, B, C et D.

$$N_{\text{impairs}} = 4$$

Pas de chaîne eulérienne : le magasinier devra repasser au moins une fois dans une travée.

**Étape 4, choisir les travées à refaire.** Repasser dans une travée revient à la doubler dans le graphe : cela ajoute 1 au degré de ses deux bouts.

Pour rendre pairs les quatre sommets impairs, on les groupe par deux. A et B sont voisins, C et D aussi : on double A–B et C–D. Une travée doublée ne corrige que 2 sommets impairs sur 4 : il en faut au moins 2. Les nouveaux degrés sont tous pairs :

$$M = 2, \quad A = 4, \quad B = 4, \quad C = 4, \quad D = 2$$

**Étape 5, écrire la tournée.** Avec tous les degrés pairs, il existe une chaîne fermée qui part du magasin et y revient. On la construit pas à pas : M → A → B → A → C → D → C → B → M.

Elle emprunte 8 travées : les 6 du parc, plus A–B et C–D une seconde fois.

![1. Le parc : A, B, C, D sont impairs (orange), degrés A 3, B 3, C 3, D 1, M 2. 2. Les travées A-B et C-D doublées en pointillé ; la tournée numérotée de 1 à 8 : M, A, B, A, C, D, C, B, M](img/eul-graphe-ex.svg)

**Sur le graphe.**

- **Dessin 1.** Les quatre sommets impairs de l'étape 3 sont en orange.
- **Dessin 2.** Les deux arcs en pointillé sont les travées doublées de l'étape 4.
- **Numéros 1 à 8.** Ils suivent la tournée de l'étape 5 ; A–B porte 2 et 3, C–D porte 5 et 6.
- **Interprétation.** La tournée revient au magasin à l'étape 8, avec 2 travées refaites seulement.

# Pièges classiques

> **Piège classique** : confondre chaîne eulérienne et chaîne hamiltonienne. Une chaîne eulérienne passe par chaque **arête** une fois ; une chaîne hamiltonienne passe par chaque **sommet** une fois. Dans le triangle A, B, C, la chaîne A → B → C est hamiltonienne mais pas eulérienne (l'arête C–A n'est pas prise).

> **Piège n°2** : oublier la connexité. Deux triangles séparés ont six sommets de degré 2, donc aucun sommet impair. Pourtant aucune chaîne ne passe par toutes les arêtes : on ne peut pas sauter d'un triangle à l'autre. On vérifie toujours la connexité **avant** de compter les degrés.

> **Piège n°3** : compter les sommets au lieu des arêtes. La chaîne A → B → C passe par 3 sommets mais sa longueur est 2. C'est cette longueur que donne l'exposant $n$ de $M^n$.

> **Piège n°4** : croire que $M^n$ compte des trajets sans retour en arrière. Dans le triangle de l'exercice 3, $M^3$ annonce 3 chaînes de A à B, et A → B → A → B en fait partie : elle repasse sur la même arête. $M^n$ compte **toutes** les chaînes de longueur exactement $n$, même celles qui tournent en rond.

> **Piège n°5** : partir de n'importe quel sommet. Avec 2 sommets impairs, la chaîne eulérienne commence forcément à l'un et finit à l'autre. Dans l'exercice 1, partir de B, de degré 2, mène toujours à une impasse avant d'avoir pris les 5 arêtes. Le départ est libre seulement quand tous les degrés sont pairs.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Un carré et sa diagonale d'un seul trait

**Difficulté : 1/5**

**Énoncé.** On dessine un carré A, B, C, D et sa diagonale A–C. Le graphe a 4 sommets et 5 arêtes : A–B, B–C, C–D, D–A et A–C.

1. Le trajet A → B → C → D est-il une chaîne ? Quelle est sa longueur ? Est-il fermé ?
2. Donner le degré de chaque sommet.
3. Peut-on tracer la figure sans lever le crayon ni repasser sur un trait ? Si oui, d'où partir ?

**Solution**

1. **La chaîne.** Chaque pas suit une arête : A–B, B–C, puis C–D. C'est une chaîne de longueur 3. Elle part de A et finit en D : elle n'est pas fermée.
2. **Les degrés.** A touche B, D et C : degré 3. B touche A et C : degré 2. C touche B, D et A : degré 3. D touche C et A : degré 2.
3. **Le tracé.** Le graphe est connexe et a deux sommets impairs, A et C. Le tracé existe : on part de A et on arrive en C, par exemple A → B → C → D → A → C.

::: demonstration

**Données.** Arêtes A–B, B–C, C–D, D–A, A–C.

**On cherche.** La longueur de la chaîne A → B → C → D, les degrés, et un tracé qui prend chaque arête une fois.

**Raisonnement.** Démonstration directe : on compte les arêtes de la chaîne, puis les degrés ; la condition d'Euler dit si le tracé existe ; on vérifie enfin le tracé proposé.

**Étape 1, la longueur.** La chaîne A → B → C → D emprunte 3 arêtes : sa longueur vaut 3.

**Étape 2, les degrés.** On contrôle par la formule des degrés, où $a$ est le nombre d'arêtes :

$$\sum_{v} \deg(v) = 2a$$

Ici, $a = 5$ :

$$3 + 2 + 3 + 2 = 10 = 2 \times 5$$

**Étape 3, la condition d'Euler.** Le graphe est connexe, et seuls A et C sont impairs :

$$N_{\text{impairs}} = 2$$

Une chaîne eulérienne existe ; elle part d'un sommet impair et finit à l'autre.

**Étape 4, le contrôle du tracé.** A → B → C → D → A → C emprunte A–B, B–C, C–D, D–A, A–C : les 5 arêtes, chacune une fois.

**Conclusion.** A → B → C → D est une chaîne de longueur 3, non fermée ; la figure se trace d'un seul trait de A à C.

:::

```python run
ARETES = {("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("A", "C")}
TRACE = ["A", "B", "C", "D", "A", "C"]

degres = {s: sum(s in arete for arete in ARETES) for s in "ABCD"}
print(f"degrés : {degres}")
impairs = [s for s, d in degres.items() if d % 2 == 1]
print(f"sommets impairs : {', '.join(impairs)}")
pas = [frozenset(p) for p in zip(TRACE, TRACE[1:])]
chaque_arete_une_fois = len(pas) == len(set(pas)) == len(ARETES) and set(pas) == {frozenset(a) for a in ARETES}
print(f"tracé {' → '.join(TRACE)} : chaque arête une fois : {'oui' if chaque_arete_une_fois else 'non'}")
```

![Exercice 1 : carré A, B, C, D avec la diagonale A-C ; degrés A 3, B 2, C 3, D 2 ; deux sommets impairs A et C (orange) ; tracé d'un seul trait numéroté de 1 à 5 : A, B, C, D, A, C](img/eul-carre.svg)

**Sur le graphe.**

- **Sommets orange.** A et C ont le degré 3 : ce sont le départ et l'arrivée.
- **Numéros 1 à 5.** Ils suivent le tracé A → B → C → D → A → C ; la diagonale porte le dernier numéro.
- **Interprétation.** Partir de B ou de D bloquerait le crayon avant la fin : seuls les sommets impairs conviennent.

## Exercice 2 — Un huitième pont pour Königsberg

**Difficulté : 2/5**

On reprend le graphe des sept ponts : A et C sont reliés par deux ponts, B et C aussi, et un pont relie A–D, B–D et C–D.

1. Calculer le degré de chaque rive. La promenade est-elle possible ?
2. La ville construit un huitième pont entre B et D. La promenade devient-elle possible ? D'où partir ?

**Solution**

1. A touche deux ponts vers C et un vers D : degré 3. De même, B a le degré 3. C touche quatre ponts vers A et B et un vers D : degré 5. D touche A, B et C : degré 3. Quatre sommets impairs : la promenade est impossible.

2. Le nouveau pont ajoute 1 au degré de B et de D, qui passent à 4. Il reste deux sommets impairs, A et C. La promenade devient possible, de A à C : par exemple A → C → A → D → B → C → B → D → C.

::: demonstration

**Données.** Sept ponts : deux A–C, deux B–C, un A–D, un B–D, un C–D ; puis un huitième pont B–D.

**Raisonnement.** Raisonnement par disjonction de cas : avec sept ponts, puis avec le huitième pont, on compte les sommets de degré impair.

On contrôle par la formule des degrés, où $a$ est le nombre de ponts :

$$\sum_{v} \deg(v) = 2a$$

Avec 7 ponts, la somme des degrés vaut :

$$3 + 3 + 5 + 3 = 14$$

Le double du nombre de ponts donne la même valeur :

$$2 \times 7 = 14 \quad ✓$$

Les quatre degrés sont impairs :

$$N_{\text{impairs}} = 4$$

Le huitième pont ajoute 1 au degré de B et de D. Les degrés deviennent :

$$\deg(A) = 3, \quad \deg(B) = 4, \quad \deg(C) = 5, \quad \deg(D) = 4$$

On contrôle avec 8 arêtes :

$$3 + 4 + 5 + 4 = 16$$

Le double du nombre de ponts donne la même valeur :

$$2 \times 8 = 16 \quad ✓$$

Il reste deux sommets impairs, et le graphe est connexe :

$$N_{\text{impairs}} = 2$$

**Conclusion.** Avec sept ponts, la promenade est impossible ; avec le huitième pont B–D, elle existe et va de A à C.

:::

```python run
ponts = [("A", "C"), ("A", "C"), ("B", "C"), ("B", "C"), ("A", "D"), ("B", "D"), ("C", "D")]


def degres(aretes):
    return {v: sum(a.count(v) for a in aretes) for v in "ABCD"}


for liste in (ponts, ponts + [("B", "D")]):
    d = degres(liste)
    impairs = [v for v in d if d[v] % 2 == 1]
    print(d, "impairs :", impairs)

tournee = ["A", "C", "A", "D", "B", "C", "B", "D", "C"]
prises = sorted(tuple(sorted(p)) for p in zip(tournee, tournee[1:]))
print("chaque pont une fois :", prises == sorted(tuple(sorted(p)) for p in ponts + [("B", "D")]))
```

![1. Les sept ponts : A degré 3, B degré 3, C degré 5, D degré 3, quatre sommets impairs en orange, promenade impossible. 2. Avec un huitième pont B-D en violet : B et D passent au degré 4, il reste A et C impairs, promenade possible de A à C](img/eul-graphe-ex1.svg)

**Sur le graphe.**

- **Dessin 1.** Les quatre sommets sont orange : tous impairs, comme à la question 1.
- **Dessin 2.** L'arête violette est le huitième pont ; B et D deviennent bleus (degré 4).
- **Interprétation.** Seuls A et C restent orange : ce sont le départ et l'arrivée, et l'itinéraire prend les 8 ponts une fois chacun.

## Exercice 3 — Compter des trajets avec une matrice

**Difficulté : 3/5**

On reprend le triangle A–B, B–C, A–C.

1. Écrire sa matrice d'adjacence $M$, puis calculer $M^2$ et $M^3$.
2. Combien y a-t-il de chaînes de longueur 3 de A à B ? Les écrire toutes.

**Solution**

1. Chaque sommet est adjacent aux deux autres. On trouve 2 sur la diagonale de $M^2$ et 1 ailleurs, puis 2 sur la diagonale de $M^3$ et 3 ailleurs (calcul ci-dessous).

2. Le coefficient $(A, B)$ de $M^3$ vaut 3 : il y a **3 chaînes** de longueur 3 de A à B. Ce sont A → B → A → B, A → C → A → B et A → B → C → B.

::: demonstration

**Données.** Le triangle A, B, C, rangé dans l'ordre A, B, C.

**Raisonnement.** Démonstration directe : on calcule $M^2$ puis $M^3$ coefficient par coefficient, en utilisant la symétrie du triangle.

La règle du produit donne les coefficients de $M^2$, puis ceux de $M^3 = M^2 \times M$ :

$$\left(M^2\right)_{ij} = \sum_k m_{ik} \, m_{kj} \qquad \left(M^3\right)_{ij} = \sum_k \left(M^2\right)_{ik} \, m_{kj}$$

Chaque sommet est adjacent aux deux autres :

$$M = \begin{pmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{pmatrix}$$

**Le carré.** Les trois sommets jouent le même rôle : il suffit de deux coefficients.

- Ligne A par colonne A : $0 \times 0 + 1 \times 1 + 1 \times 1 = 2$. La diagonale vaut 2.
- Ligne A par colonne B : $0 \times 1 + 1 \times 0 + 1 \times 1 = 1$. Les autres coefficients valent 1.

$$M^2 = \begin{pmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}$$

**Le cube.** On multiplie les lignes de $M^2$ par les colonnes de $M$ :

- Ligne A par colonne A : $2 \times 0 + 1 \times 1 + 1 \times 1 = 2$. La diagonale vaut 2.
- Ligne A par colonne B : $2 \times 1 + 1 \times 0 + 1 \times 1 = 3$. Les autres coefficients valent 3.

$$M^3 = \begin{pmatrix} 2 & 3 & 3 \\ 3 & 2 & 3 \\ 3 & 3 & 2 \end{pmatrix}$$

**Conclusion.** $\left(M^3\right)_{AB} = 3$ : il y a 3 chaînes de longueur 3 de A à B.

:::

```python run
def produit(a, b):
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


M = [[0, 1, 1], [1, 0, 1], [1, 1, 0]]
M2 = produit(M, M)
M3 = produit(M2, M)
print("M² =", M2)
print("M³ =", M3)
print("chaînes de longueur 3 de A à B :", M3[0][1])
```

![Trois copies du triangle A, B, C, chacune avec une chaîne de longueur 3 de A à B numérotée 1, 2, 3 : A-B-A-B en bleu, A-C-A-B en violet, A-B-C-B en orange](img/eul-graphe-ex2.svg)

**Sur le graphe.**

- **Triangle bleu.** A → B → A → B.
- **Triangle violet.** A → C → A → B.
- **Triangle orange.** A → B → C → B.
- **Interprétation.** Les trois chaînes arrivent en B après 3 arêtes : le dessin et $\left(M^3\right)_{AB} = 3$ donnent le même nombre.

## Exercice 4 — Les trajets en deux travées

**Difficulté : 3/5**

**Énoncé.** Un chariot circule entre quatre zones A, B, C et D. Les travées sont A–B, A–C, B–C et C–D. On range les zones dans l'ordre A, B, C, D.

1. Écrire la matrice d'adjacence $M$.
2. Calculer $M^2$.
3. Combien de trajets de A à D en exactement 2 travées ? Les écrire.
4. Que lit-on sur la diagonale de $M^2$ ?

**Solution**

1. **La matrice.**

   $$M = \begin{pmatrix} 0 & 1 & 1 & 0 \\ 1 & 0 & 1 & 0 \\ 1 & 1 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{pmatrix}$$

2. **Le carré.** Ligne par colonne, on trouve :

   $$M^2 = \begin{pmatrix} 2 & 1 & 1 & 1 \\ 1 & 2 & 1 & 1 \\ 1 & 1 & 3 & 0 \\ 1 & 1 & 0 & 1 \end{pmatrix}$$

3. **De A à D.** Le coefficient $(A, D)$ de $M^2$ vaut 1 : un seul trajet, A → C → D.
4. **La diagonale.** Elle vaut 2, 2, 3 et 1 : ce sont les degrés. Un aller-retour en 2 travées part par une arête et revient par la même ; il y en a autant que d'arêtes au sommet.

::: demonstration

**Données.** La matrice $M$ ci-dessus, de terme $m_{ij}$.

**On cherche.** Le coefficient $(A, D)$ de $M^2$ et la diagonale de $M^2$.

**Raisonnement.** Démonstration directe : on applique la règle du produit, $\left(M^2\right)_{ij} = \sum_k m_{ik} m_{kj}$, puis la propriété du cours sur les chaînes de longueur 2.

**Étape 1, un coefficient de la diagonale.** Pour un sommet $i$, on a $m_{ki} = m_{ik}$ et $m_{ik}^2 = m_{ik}$, car $m_{ik}$ vaut 0 ou 1 :

$$\left(M^2\right)_{ii} = \sum_k m_{ik} \, m_{ki} = \sum_k m_{ik} = \deg(i)$$

**Étape 2, le coefficient $(A, D)$.** On multiplie la ligne de A par la colonne de D :

$$\left(M^2\right)_{AD} = 0 \times 0 + 1 \times 0 + 1 \times 1 + 0 \times 0 = 1$$

Le seul produit non nul passe par $k = C$ : la chaîne A → C → D.

**Étape 3, les valeurs.** La diagonale vaut donc $\deg(A) = 2$, $\deg(B) = 2$, $\deg(C) = 3$, $\deg(D) = 1$.

**Conclusion.** Il y a un seul trajet de A à D en 2 travées, A → C → D ; la diagonale de $M^2$ donne les degrés.

:::

```python run
ZONES = "ABCD"
M = [
    [0, 1, 1, 0],
    [1, 0, 1, 0],
    [1, 1, 0, 1],
    [0, 0, 1, 0],
]


def produit(a, b):
    taille = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(taille)) for j in range(taille)] for i in range(taille)]

m2 = produit(M, M)
for zone, ligne in zip(ZONES, m2):
    print(f"ligne {zone} de M² : {ligne}")
a, d = ZONES.index("A"), ZONES.index("D")
trajets = [f"A → {ZONES[k]} → D" for k in range(len(ZONES)) if M[a][k] and M[k][d]]
print(f"trajets de A à D en 2 travées : {m2[a][d]} ({', '.join(trajets)})")
print(f"diagonale : {[m2[i][i] for i in range(4)]} ; degrés : {[sum(l) for l in M]}")
```

![Exercice 4 : 1. graphe des zones A-B, A-C, B-C, C-D ; la seule chaîne de longueur 2 de A à D est A, C, D (vert). 2. La matrice M² : lignes A (2, 1, 1, 1), B (1, 2, 1, 1), C (1, 1, 3, 0), D (1, 1, 0, 1) ; diagonale 2, 2, 3, 1 égale aux degrés](img/eul-matrice-carre.svg)

**Sur le graphe.**

- **Travées vertes.** A–C puis C–D : le seul trajet de A à D en 2 travées.
- **Case verte.** Le coefficient $(A, D)$ de $M^2$ vaut 1, comme le compte du dessin.
- **Diagonale violette.** 2, 2, 3 et 1 : les degrés de A, B, C et D.
- **Interprétation.** Le 0 en $(C, D)$ dit qu'aucun trajet de 2 travées ne va de C à D : il faudrait un sommet voisin des deux.

## Exercice 5 — Nettoyer toutes les allées au plus court

**Difficulté : 4/5**

**Énoncé.** Une autolaveuse part du local M, doit passer dans toutes les allées d'un atelier, puis revenir en M. Les allées relient M, A, B et C : M–A (20 m), A–B (30 m), B–C (20 m), C–M (30 m) et A–C (40 m).

1. La tournée peut-elle passer une seule fois dans chaque allée ?
2. Quelles allées faut-il reprendre pour que la tournée soit possible, au plus court ? Quelle longueur totale ?
3. Écrire une tournée qui convient.
4. Si la machine n'avait pas besoin de revenir en M, quel serait le trajet le plus court ?

**Solution**

1. **Les degrés.** M : 2, A : 3, B : 2, C : 3. Deux sommets impairs, A et C : il existe une chaîne de A à C qui prend chaque allée une fois, mais pas de tournée fermée.
2. **Les allées à reprendre.** Il faut rendre A et C pairs : on repasse sur un chemin de A à C. Trois chemins : A–C (40 m), A–B–C (50 m), A–M–C (50 m). Le plus court est A–C. Total : $140 + 40 = 180$ m.
3. **La tournée.** M → A → C → A → B → C → M.
4. **Sans retour.** La chaîne eulérienne de A à C suffit : 140 m. Il faut alors amener la machine en A, et la reprendre en C.

::: demonstration

**Données.** Allées M–A 20 m, A–B 30 m, B–C 20 m, C–M 30 m, A–C 40 m.

**On cherche.** Les allées à reprendre pour une tournée fermée la plus courte possible, et sa longueur.

**Raisonnement.** Démonstration directe : une tournée fermée demande des degrés tous pairs. Reprendre un chemin de A à C ajoute 1 au degré de A et de C, et 2 aux sommets intermédiaires. On choisit le chemin le plus court.

**Étape 1, la formule.** On note $L$ la longueur de toutes les allées et $D$ celle du chemin repris. La tournée fermée mesure :

$$T = L + D$$

La longueur des allées vaut :

$$20 + 30 + 20 + 30 + 40 = 140 \text{ m}$$

**Étape 2, les sommets impairs.** On a $\deg(A) = 3$ et $\deg(C) = 3$ ; M et B ont le degré 2 :

$$N_{\text{impairs}} = 2$$

Une chaîne fermée exige $N_{\text{impairs}} = 0$ : la tournée telle quelle est impossible.

**Étape 3, les chemins de A à C.** Doubler un chemin de A à C rend A et C pairs, sans changer la parité des sommets intermédiaires. On compare :

$$\text{A–C} : 40 \text{ m} \qquad \text{A–B–C} : 30 + 20 = 50 \text{ m} \qquad \text{A–M–C} : 20 + 30 = 50 \text{ m}$$

**Étape 4, la tournée.** Avec A–C doublée, tous les degrés sont pairs. M → A → C → A → B → C → M emprunte chaque allée une fois et A–C deux fois :

$$20 + 40 + 40 + 30 + 20 + 30 = 180 \text{ m}$$

**Conclusion.** On reprend l'allée A–C : la tournée la plus courte mesure 180 m ; sans retour au local, 140 m suffisent, de A à C.

:::

```python run
ALLEES = {("M", "A"): 20, ("A", "B"): 30, ("B", "C"): 20, ("C", "M"): 30, ("A", "C"): 40}
TOURNEE = ["M", "A", "C", "A", "B", "C", "M"]


def longueur(a, b):
    return ALLEES.get((a, b)) or ALLEES[(b, a)]

total = sum(ALLEES.values())
degres = {s: sum(s in allee for allee in ALLEES) for s in "MABC"}
print(f"longueur des allées : {total} m ; degrés : {degres}")
chemins = {"A-C": longueur("A", "C"), "A-B-C": longueur("A", "B") + longueur("B", "C"), "A-M-C": longueur("A", "M") + longueur("M", "C")}
print(f"chemins de A à C : {chemins}")
parcours = sum(longueur(a, b) for a, b in zip(TOURNEE, TOURNEE[1:]))
print(f"tournée {' → '.join(TOURNEE)} : {parcours} m = {total} + {min(chemins.values())}")
```

![Exercice 5 : allées M-A 20 m, A-B 30 m, B-C 20 m, C-M 30 m, A-C 40 m ; A et C de degré 3 (orange) ; on repasse dans A-C (pointillé violet) : tournée M, A, C, A, B, C, M de 180 m](img/eul-allees.svg)

**Sur le graphe.**

- **Sommets orange.** A et C sont les deux sommets impairs de l'étape 2.
- **Pointillé violet.** L'allée A–C reprise : c'est le plus court des trois chemins de A à C.
- **Numéros 1 à 6.** Ils suivent la tournée ; A–C porte le 2 et le 3.
- **Interprétation.** On ne repasse pas au hasard : on double le chemin le plus court entre les deux sommets impairs.

## Exercice 6 — Une tournée d'inspection après travaux

**Difficulté : 4/5**

Le parc de l'exemple a été réaménagé : une nouvelle travée relie la zone D au magasin M en faisant le tour par le bas (plan ci-dessous). L'équipe de maintenance veut une tournée qui passe une fois dans chaque travée.

![Plan du parc vu de dessus : magasin M à gauche, zones A et B, zone C, zone D à droite ; travées M-A, M-B, A-B, A-C, B-C, C-D en gris et nouvelle travée D-M en violet qui fait le tour par le bas](img/eul-parc.svg)

1. Calculer les degrés avec la nouvelle travée D–M. La tournée est-elle possible ?
2. Pendant les travaux, la travée A–B est fermée. La tournée devient-elle possible ? D'où partir, où arriver ?
3. Donner une tournée qui convient.

**Solution**

1. Avec D–M, M touche A, B et D : degré 3. A, B et C gardent le degré 3. D touche C et M : degré 2. Quatre sommets impairs (M, A, B, C) : la tournée sans répétition est impossible. La nouvelle travée a rendu D pair mais M impair.

2. Sans A–B, A et B passent au degré 2. Il reste deux sommets impairs, M et C, et le graphe reste connexe : la tournée est possible, du magasin M vers la zone C.

3. On part de M et on avance sans s'enfermer : M → A → C → D → M → B → C. Les 6 travées ouvertes sont prises chacune une fois.

::: demonstration

**Données.** Travées M–A, M–B, A–B, A–C, B–C, C–D et D–M ; puis A–B fermée.

**Raisonnement.** Raisonnement par disjonction de cas : avec la travée D–M, puis sans la travée A–B, on compte les sommets de degré impair.

On contrôle par la formule des degrés, où $a$ est le nombre de travées :

$$\sum_{v} \deg(v) = 2a$$

Avec D–M, il y a 7 travées. Les degrés de M, A, B, C, D donnent :

$$3 + 3 + 3 + 3 + 2 = 14$$

Le double du nombre de travées donne la même valeur :

$$2 \times 7 = 14 \quad ✓$$

Quatre sommets sont impairs :

$$N_{\text{impairs}} = 4$$

La fermeture de A–B retire 1 au degré de A et de B. Les degrés deviennent :

$$\deg(M) = 3, \quad \deg(A) = 2, \quad \deg(B) = 2, \quad \deg(C) = 3, \quad \deg(D) = 2$$

On contrôle avec 6 travées :

$$3 + 2 + 2 + 3 + 2 = 12$$

Le double du nombre de travées donne la même valeur :

$$2 \times 6 = 12 \quad ✓$$

Il reste deux sommets impairs, M et C :

$$N_{\text{impairs}} = 2$$

**Conclusion.** Avec D–M, la tournée est impossible ; sans A–B, elle existe et va du magasin M à la zone C, par exemple M → A → C → D → M → B → C.

:::

```python run
travees = [("M", "A"), ("M", "B"), ("A", "B"), ("A", "C"), ("B", "C"), ("C", "D"), ("D", "M")]


def impairs(aretes):
    sommets = sorted({v for a in aretes for v in a})
    return [v for v in sommets if sum(a.count(v) for a in aretes) % 2 == 1]


print("avec D–M :", impairs(travees))
ouvertes = [a for a in travees if a != ("A", "B")]
print("sans A–B :", impairs(ouvertes))
tournee = ["M", "A", "C", "D", "M", "B", "C"]
prises = sorted(tuple(sorted(p)) for p in zip(tournee, tournee[1:]))
print("chaque travée une fois :", prises == sorted(tuple(sorted(a)) for a in ouvertes))
```

![1. Avec la travée D-M : M, A, B, C de degré 3 en orange, D de degré 2, quatre impairs, tournée impossible. 2. Sans la travée A-B (pointillé rouge) : M et C de degré 3, A, B, D de degré 2 ; tournée numérotée M, A, C, D, M, B, C](img/eul-graphe-ex3.svg)

**Sur le graphe.**

- **Dessin 1.** Quatre sommets orange, donc impairs, comme à la question 1.
- **Dessin 2.** La travée A–B fermée est en pointillé rouge ; il ne reste que M et C en orange.
- **Numéros 1 à 6.** Ils suivent la tournée de la question 3 : chaque travée ouverte porte un seul numéro.
- **Interprétation.** Chaque modification du réseau change les degrés : la maintenance refait le bilan à chaque fois.

## Exercice 7 — Découper un motif avec le moins d'amorçages (exercice pivot : découpe plasma)

**Difficulté : 5/5**

**Énoncé.** Une machine de découpe plasma découpe 600 fois par jour le motif ci-dessous. C'est un rectangle de 240 mm sur 100 mm, partagé en son milieu par une barre verticale et une barre horizontale.

À chaque fois que la torche s'allume, il faut un **amorçage** de 4 s. Entre deux traits, la torche éteinte se déplace « à vide », en ligne droite.

![Exercice 7 : motif découpé dans une tôle, rectangle de 240 mm sur 100 mm partagé par une barre verticale et une barre horizontale au milieu ; 9 points : coins NO, NE, SE, SO, milieux N, E, S, O et centre C ; 12 traits à découper, 1 020 mm en tout ; N, E, S, O ont 3 traits (orange)](img/eul-motif.svg)

Le programme actuel découpe d'abord le contour en partant du coin NO, et y revient. Il va à vide de NO à N, découpe la barre N–C–S, va à vide de S à O, puis découpe la barre O–C–E.

La découpe avance à 2 000 mm/min, le déplacement à vide à 10 000 mm/min. Une minute de machine coûte 1,50 €.

**Rappel.** Le [théorème de Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md) : dans un triangle rectangle, le carré de l'hypoténuse est égal à la somme des carrés des deux autres côtés.

**Rappel.** La [proportionnalité](../fil-1-linearite/proportionnalite-fonctions.md) : à vitesse constante, la durée est proportionnelle à la longueur parcourue, $t = L / v$.

1. Donner le degré de chaque point du motif. Peut-on tout découper d'un seul trait ?
2. Montrer qu'avec un seul déplacement à vide, bien choisi, deux traits de torche suffisent. Écrire le programme.
3. Calculer la longueur à vide de chaque programme.
4. Calculer le temps par pièce de chaque programme, puis le gain par jour en minutes et en euros. Faut-il payer 1 h de programmeur, à 55 €, pour changer de programme ?

**Solution**

1. **Les degrés.** Les quatre coins ont le degré 2, le centre C le degré 4, et les milieux N, E, S, O le degré 3. Quatre points impairs : un seul trait est impossible.
2. **Deux traits.** Un déplacement à vide de N à S agit comme une arête de plus : N et S deviennent pairs. Il reste deux points impairs, O et E : on part de O et on finit en E.

   Programme : O → NO → N → NE → E → C → N, à vide jusqu'à S, puis S → SO → O → C → S → SE → E.
3. **Longueurs à vide.** Programme actuel : NO–N vaut 120 mm, et S–O vaut $\sqrt{120^2 + 50^2} = 130$ mm, soit 250 mm. Programme d'Euler : N–S vaut 100 mm.
4. **Temps et gain.** La découpe de 1 020 mm prend 30,6 s dans les deux cas. Programme actuel : $30{,}6 + 1{,}5 + 3 \times 4 = 44{,}1$ s. Programme d'Euler : $30{,}6 + 0{,}6 + 2 \times 4 = 39{,}2$ s. Gain : 4,9 s par pièce, soit 49 min et 73,50 € par jour.

::: demonstration

**Données.** Rectangle de 240 mm sur 100 mm ; 12 traits ; amorçage 4 s ; découpe 2 000 mm/min ; vide 10 000 mm/min ; 600 pièces par jour ; 1,50 € la minute.

**On cherche.** Le nombre minimal de traits de torche, les longueurs à vide, le temps par pièce et le gain par jour.

**Raisonnement.** Démonstration directe : la condition d'Euler sur les degrés donne le nombre de traits ; Pythagore donne la distance à vide en biais ; la proportionnalité entre durée et longueur donne les temps.

**Étape 1, les formules.** Pour un motif de $a$ traits, la somme des degrés est connue. Le temps par pièce additionne la découpe $L$ à la vitesse $v$, le trajet à vide $L_0$ à la vitesse $v_0$, et $k$ amorçages de durée $t_a$ :

$$\sum_{s} \deg(s) = 2a \qquad T = \frac{L}{v} + \frac{L_0}{v_0} + k \, t_a$$

**Étape 2, les degrés.** Chaque milieu touche deux demi-côtés et une barre : degré 3. Le centre touche les quatre demi-barres : degré 4. Contrôle par la formule des degrés, avec 12 traits :

$$4 \times 2 + 4 + 4 \times 3 = 24 = 2 \times 12$$

**Étape 3, un seul trait est impossible.** Le motif a quatre points impairs :

$$N_{\text{impairs}} = 4$$

La condition d'Euler n'est pas remplie.

**Étape 4, deux traits suffisent.** Un déplacement à vide de N à S ajoute 1 au degré de N et de S, qui passent à 4. Il reste O et E impairs :

$$N_{\text{impairs}} = 2$$

Une chaîne de O à E prend chaque trait une fois, plus le passage à vide : elle se coupe en deux traits de torche. Le programme de la question 2 utilise les 12 traits, chacun une fois.

**Étape 5, les longueurs à vide.** De S (120 ; 0) à O (0 ; 50), le trajet est l'hypoténuse d'un triangle rectangle de côtés 120 mm et 50 mm :

$$d^2 = 120^2 + 50^2 = 14\,400 + 2\,500 = 16\,900$$

D'où $d = 130$ mm. Programme actuel : $120 + 130 = 250$ mm. Programme d'Euler : 100 mm.

**Étape 6, les durées.** La longueur découpée vaut $2 \times 240 + 2 \times 100 + 100 + 240 = 1\,020$ mm. Avec $t = L / v$ :

$$t_{\text{découpe}} = \frac{1\,020}{2\,000} \text{ min} = 0{,}51 \text{ min} = 30{,}6 \text{ s}$$

À vide : $250 / 10\,000 = 0{,}025$ min, soit 1,5 s ; et $100 / 10\,000 = 0{,}01$ min, soit 0,6 s.

**Étape 7, le temps par pièce.** Avec trois amorçages :

$$T_{\text{actuel}} = 30{,}6 + 1{,}5 + 12 = 44{,}1 \text{ s}$$

Avec deux amorçages seulement :

$$T_{\text{Euler}} = 30{,}6 + 0{,}6 + 8 = 39{,}2 \text{ s}$$

**Étape 8, le gain par jour.** Le gain vaut $44{,}1 - 39{,}2 = 4{,}9$ s par pièce. Pour 600 pièces : $600 \times 4{,}9 = 2\,940$ s, soit 49 min. À 1,50 € la minute :

$$49 \times 1{,}50 = 73{,}50 \text{ €}$$

**Conclusion.** Le motif demande au moins deux traits de torche. Le programme d'Euler gagne 4,9 s par pièce, soit 73,50 € par jour, plus que l'heure de programmation à 55 €.

:::

```python run
from math import hypot

CUT_LENGTH = 2 * 240 + 2 * 100 + 100 + 240   # mm
CUT_SPEED = 2000                              # mm/min
AIR_SPEED = 10000                             # mm/min
IGNITION = 4                                  # s par amorçage
PARTS_PER_DAY = 600
COST_PER_MINUTE = 1.50                        # €
PROGRAMMER = 55                               # € pour 1 h
SECONDS = 60


def fr(value):
    return f"{value:g}".replace(".", ",")


def euros(value):
    return f"{value:.2f}".replace(".", ",")


def part_time(air_length, ignitions):
    cut = CUT_LENGTH / CUT_SPEED * SECONDS
    air = air_length / AIR_SPEED * SECONDS
    return cut + air + ignitions * IGNITION

print(f"somme des degrés : {4 * 2 + 4 + 4 * 3} = 2 × 12")
current_air = 120 + hypot(120, 50)
euler_air = 100
current = part_time(current_air, 3)
euler = part_time(euler_air, 2)
print(f"à vide : actuel {fr(current_air)} mm, Euler {fr(euler_air)} mm")
print(f"temps par pièce : actuel {fr(current)} s, Euler {fr(euler)} s")
gain_minutes = PARTS_PER_DAY * (current - euler) / SECONDS
print(f"gain par jour : {fr(gain_minutes)} min, soit {euros(gain_minutes * COST_PER_MINUTE)} €")
print(f"reprogrammer ({PROGRAMMER} €) est rentable dès le premier jour : {'oui' if gain_minutes * COST_PER_MINUTE > PROGRAMMER else 'non'}")
```

![Exercice 7 : 1. programme actuel : contour depuis NO, déplacement à vide NO vers N (120 mm), barre N-C-S, déplacement à vide S vers O (130 mm), barre O-C-E ; 3 amorçages, 250 mm à vide. 2. Programme d'Euler : O, NO, N, NE, E, C, N, puis à vide N vers S (100 mm), puis S, SO, O, C, S, SE, E ; 2 amorçages, 100 mm à vide](img/eul-motif-programmes.svg)

**Sur le graphe.**

- **Cercles verts.** Chacun marque un amorçage : 3 pour le programme actuel, 2 pour celui d'Euler.
- **Pointillés rouges.** Les déplacements à vide : 120 mm et 130 mm d'un côté, 100 mm de l'autre.
- **Points orange.** N, E, S, O sont impairs ; le programme d'Euler part de O et finit en E, les deux restés impairs.
- **Interprétation.** Chaque paire de points impairs reliée à vide coûte un amorçage ; Euler dit combien il en faut au minimum.

**Décision : on paie l'heure de programmation à 55 € et on passe au programme d'Euler ; il gagne 4,9 s par pièce, soit 49 min et 73,50 € par jour.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Les questions 1 à 3 portent sur le même réseau : A–B, B–C, C–A et C–D.

1. Quelle est la longueur de la chaîne A → B → C → D ? Est-elle fermée ?
2. Peut-on passer une seule fois dans chaque allée, sans revenir au départ ? Si oui, d'où faut-il partir ?
3. On range les sommets dans l'ordre A, B, C, D. Écrivez la ligne de C dans la matrice d'adjacence. Que donne sa somme ?
4. Dans le seul triangle A–B, B–C et C–A, le coefficient de la ligne A et de la colonne B de $M^4$ vaut 5. Que compte ce nombre ?
5. Cette question vient du cours sur les modèles de graphes. Un élève trouve trois sommets de degré impair dans un réseau. Pourquoi s'est-il trompé ?

**Solution**

1. **Longueur 3, non fermée.** Elle emprunte trois allées, part de A et finit en D. À revoir : [Suivre les arêtes : chaînes et chaînes fermées](#suivre-les-aretes-chaines-et-chaines-fermees).
2. **Oui, en partant de C ou de D.** Les degrés de A, B, C et D sont 2, 2, 3 et 1. Le réseau est connexe et n'a que deux sommets impairs. À revoir : [la condition](#la-condition).
3. **(1 ; 1 ; 0 ; 1), de somme 3.** C'est le degré de C. À revoir : [La matrice d'adjacence](#la-matrice-d-adjacence).
4. **Les chaînes de longueur 4 qui vont de A à B.** Il y en a 5, y compris celles qui repassent par la même allée. À revoir : [Les puissances de M comptent les chaînes](#les-puissances-de-m-comptent-les-chaines).
5. **Le nombre de sommets impairs est toujours pair.** La somme des degrés vaut le double du nombre de liaisons. À revoir : [la formule des degrés](graphes-modeles-relations.md).

## L'essentiel

- Une chaîne est un trajet le long des arêtes ; sa longueur est son nombre d'arêtes ; une chaîne fermée revient au départ.
- Un graphe connexe permet d'aller de n'importe quel sommet à n'importe quel autre.
- La matrice d'adjacence range le graphe ; ses puissances comptent les chaînes.
  - $\boldsymbol{\left(M^n\right)_{ij} = \text{nombre de chaînes de longueur } n \text{ de } i \text{ à } j}$
- Approfondissement : une chaîne eulérienne prend chaque arête une fois ; elle existe si le graphe est connexe avec 0 ou 2 sommets impairs.
  - $\boldsymbol{N_{\text{impairs}} \in \{0 \,;\, 2\}}$
- Pour une tournée impossible, on double des arêtes entre sommets impairs voisins, deux par deux.
- Approfondissement : un cycle hamiltonien passe une fois par chaque sommet ; aucune règle simple ne dit s'il existe.
  - $\boldsymbol{N_{\text{ordres}} = (n-1)!}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Savoir si on peut aller partout | chercher une chaîne entre chaque couple (connexité) | Ce que la notion représente |
| Ranger un graphe pour l'ordinateur | matrice d'adjacence $M$ | Les formules |
| Tracer une figure d'un seul trait | partir d'un des 2 sommets impairs | Exercice 1 |
| Compter les trajets de longueur $n$ | coefficient de $M^n$ | Exercice 3 |
| Lire les degrés dans $M^2$ | diagonale de $M^2$ | Exercice 4 |
| Savoir si un parcours complet existe | connexe et 0 ou 2 sommets impairs | Approfondissement |
| Choisir le départ et l'arrivée | les 2 sommets impairs | Exercice 6 |
| Fermer une tournée au plus court | doubler le plus court chemin entre les 2 sommets impairs | Exercice 5 |
| Réduire les amorçages d'une découpe | un déplacement à vide par paire de sommets impairs en trop | Exercice 7 |
| Rendre une tournée possible | doubler une arête entre deux sommets impairs | Exemple travaillé |
| Visiter chaque machine une fois | cycle hamiltonien, essais d'ordres de visite | Approfondissement |

# Ressources et liens

## Sources du cours

- [Mathieu Sablik, *Graphe et langage*, université de Toulouse](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf) : preuves « La matrice est symétrique et ses lignes donnent les degrés », « Pourquoi M² compte les chaînes de longueur 2 », « Pourquoi un sommet traversé a un degré pair ».

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Chaîne eulérienne](https://youtu.be/5Pe7LegHvBc)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Appliquer le théorème d'Euler](https://youtu.be/DFqQUcINSa8)
- [Yvan Monka, les graphes (PDF)](https://www.maths-et-tiques.fr/telech/GraphesTESL1.pdf)
- [Annuaire des sites de mathématiques (cours, exercices, annales)](../parcours/ressources.md)
