---
id: Timmy-MAT-GRA-GMOD-001
titre: Modéliser des relations avec des graphes : sommets, arêtes, degrés
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, mathématiques expertes, graphes, sommets, arêtes, degrés, modélisation]
ordre: 1
resume: Un graphe remplace de longues phrases par des points et des traits. En comptant les traits qui touchent chaque point, on repère l'élément central d'un atelier ou d'un montage, et on vérifie un comptage en deux secondes.
---

> **Fil rouge 6 (graphes & réseaux)** · **Point de départ du fil** · voisin de [algorithmique et boucles](../fil-5-algorithmique/algorithmique-boucles.md) (fil 5) · **Sert à** : [chaînes, cycles et parcours eulériens](graphes-chaines-cycles-euler.md) (Tle), [plus court chemin, Dijkstra](graphes-pondere-dijkstra.md) (Tle), [ordonnancement, PERT](graphes-ordonnancement-pert.md) (BUT)

> **Programme officiel** · Programme de mathématiques expertes de terminale générale (BO spécial n° 8 du 25 juillet 2019) · graphes et matrices : graphe, sommets, arêtes, exemple du graphe complet ; sommets adjacents, degré, ordre d'un graphe ; matrice d'adjacence d'un graphe ; graphe orienté pondéré (chaînes de Markov) ; modéliser une situation par un graphe · arcs et graphes orientés : vocabulaire du programme de NSI de terminale (BO spécial n° 8 du 25 juillet 2019) · les graphes ne figurent pas aux programmes de seconde et de première (BO n° 14 du 2 avril 2026) : ce cours ouvre donc le fil en terminale

**À la fin de ce cours, vous saurez :**

- transformer une liste d'échanges en graphe et compter les degrés (exercices 1 et 6) ;
- trouver le nombre de liaisons sans dessiner, et vérifier un comptage (exercices 2 et 5) ;
- compter les liaisons d'un graphe complet (exercice 3) ;
- lire un réseau dans une matrice d'adjacence (exercice 4) ;
- choisir le câblage d'un atelier entre graphe complet et étoile (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Des points et des traits à la place des phrases

« Le poste 1 envoie des pièces au poste 2 et au poste 3, le poste 2 échange avec le poste 3, le poste 3 alimente le magasin, le poste 5 travaille seul. » Cette phrase est exacte, mais il faut la relire trois fois pour voir qui dépend de qui.

<!-- zone-niveau definition-graphe : Seconde → Terminale -->
::: niveau Seconde
Les graphes ne sont pas au programme de Seconde : on les étudie en Terminale, dans l'option mathématiques expertes. L'idée se comprend pourtant tout de suite.

On dessine un **point** par poste : P1, P2, P3, le magasin M et P5, soit 5 points. Puis on trace un **trait** entre deux postes chaque fois qu'ils échangent des pièces : P1–P2, P1–P3, P2–P3 et P3–M, soit 4 traits. P5 reste seul, sans trait.

Ce dessin s'appelle un **graphe**. Chaque point s'appelle un **sommet**, chaque trait une **arête**. Il remplace la phrase de départ : d'un coup d'œil, on voit que P3 touche trois postes et que P5 n'est relié à personne.
:::

::: niveau Première
Les graphes ne sont pas au programme de Première : ils arrivent en Terminale, dans l'option mathématiques expertes. Le principe est simple.

On se donne un ensemble d'**objets**, ici les 5 postes P1, P2, P3, M et P5. Chaque objet est représenté par un point, appelé **sommet**. Chaque **relation** entre deux objets, ici « échanger des pièces », est représentée par un trait entre leurs deux points, appelé **arête**.

On obtient 5 sommets et 4 arêtes : P1–P2, P1–P3, P2–P3 et P3–M. Ce dessin s'appelle un **graphe**. Une arête relie toujours **deux** sommets, et l'ordre ne compte pas : P1–P2 et P2–P1 désignent la même arête. D'un coup d'œil, on voit qui est relié à qui, qui est central et qui est isolé.
:::

::: niveau Terminale
Un **graphe** dit la même chose en un dessin. Chaque **objet** devient un **point**, qu'on appelle un **sommet**. Chaque **relation** entre deux objets devient un **trait** qui les relie, qu'on appelle une **arête**. D'un coup d'œil, on voit qui est relié à qui, qui est central et qui est isolé.
:::

```mermaid
flowchart TB
    S["Objets du système<br/>(postes, pièces)"] --> V["Sommets<br/>(points)"]
    R["Relations entre objets<br/>(passages, contacts)"] --> A["Arêtes<br/>(traits)"]
    V --> G["Graphe"]
    A --> G
    G --> D["Degrés : qui est<br/>central, qui est isolé"]
```

::: facile
Une longue phrase décrit des liens entre des postes.
Un **graphe** montre ces liens avec un dessin.
Chaque objet devient un point : un **sommet**.
Chaque lien devient un trait : une **arête**.
:::

## Seules comptent les liaisons

Un graphe n'est pas un plan à l'échelle. Dans le dessin 1 ci-dessous, les postes sont placés comme dans l'atelier. Dans le dessin 2, on les a déplacés librement : P3 est en haut, le magasin M est à droite. C'est pourtant **le même graphe**, parce que les liaisons sont les mêmes : P1–P2, P1–P3, P2–P3 et P3–M.

![1. Plan de l'atelier : postes 1, 2, 3, magasin et poste 5, avec les passages P1-P2, P1-P3, P2-P3, P3-magasin. 2. Le même graphe redessiné : P3 en haut, M à droite, P5 isolé de degré 0](img/rel-atelier.svg)

On déplace les sommets pour rendre le dessin **lisible** (moins de croisements), jamais pour changer le sens. Un plan de métro fonctionne ainsi : les distances y sont fausses, mais les correspondances sont exactes.

::: facile
On peut déplacer les points du dessin.
Le graphe reste le même.
Seuls les liens comptent.
C'est comme un plan de métro.
:::

## Le degré : combien de liaisons touchent un sommet

<!-- zone-niveau degre-sommet : Seconde → Terminale -->
::: niveau Seconde
Pour chaque point du dessin 2, on compte les traits qui partent de lui. Ce nombre s'appelle le **degré** du sommet (un mot du programme de Terminale, option mathématiques expertes ; rien à voir avec le degré d'une équation ou d'un angle).

- **P3.** Trois traits, vers P1, P2 et M : degré 3.
- **P1 et P2.** Deux traits chacun : degré 2.
- **M.** Un seul trait, vers P3 : degré 1.
- **P5.** Aucun trait : degré 0. On dit que P5 est un **sommet isolé**.

Le degré dit l'importance d'un poste. P3, de degré 3, échange avec trois postes : s'il s'arrête, trois flux s'arrêtent avec lui. M, de degré 1, ne tient au reste que par un seul trait : si ce lien casse, le magasin est coupé de tout.
:::

::: niveau Première
Le **degré** d'un sommet est le nombre d'arêtes qui le touchent (notion de Terminale, option mathématiques expertes). Dans le dessin 2, P3 a le degré 3, avec trois voisins : P1, P2 et M. P1 et P2 ont le degré 2, M le degré 1. P5 a le degré 0 : c'est un **sommet isolé**.

Dans un graphe à 5 sommets, un sommet a au plus 4 voisins, donc un degré compris entre 0 et 4.

Plus le degré est grand, plus le sommet compte : si P3 s'arrête, 3 des 4 arêtes du graphe disparaissent avec lui. À l'inverse, M, de degré 1, ne tient au reste que par la seule arête P3–M : ce lien est fragile.
:::

::: niveau Terminale
Le **degré** d'un sommet est le nombre d'arêtes qui le touchent. Dans le dessin 2, P3 a le degré 3, avec trois voisins : P1, P2 et M. P1 et P2 ont le degré 2, M le degré 1. P5 a le degré 0 : c'est un **sommet isolé**.

Le degré mesure l'importance d'un sommet dans le système. Un poste de degré élevé échange avec beaucoup d'autres : s'il s'arrête, beaucoup de flux s'arrêtent avec lui. Un sommet de degré 1 ne tient au reste que par un seul lien : ce lien est fragile.
:::

::: facile
On compte les arêtes qui touchent un sommet.
Ce nombre s'appelle le **degré**.
Un sommet avec un grand degré est important.
S'il s'arrête, beaucoup de liens s'arrêtent aussi.
:::

## Orienter et pondérer les arêtes

Dans un atelier, deux postes voisins échangent souvent dans les deux sens. Ailleurs, une relation a un sens. Un site web peut renvoyer vers un autre sans que l'autre le cite en retour. Un convoyeur ne transporte les pièces que du poste 1 vers le poste 2.

<!-- zone-niveau graphe-oriente-pondere : Seconde → Terminale -->
::: niveau Seconde
On remplace alors le trait par une **flèche**, de P1 vers P2 pour le convoyeur : la flèche montre le seul sens possible. En Terminale, cette flèche s'appellera un **arc**, mot de la spécialité NSI. Un graphe fait de flèches sera un **graphe orienté**, en NSI comme en mathématiques expertes.

On peut aussi écrire un nombre sur chaque trait, comme on écrit une probabilité sur chaque branche d'un **arbre pondéré** en Seconde. Ici, le nombre n'est pas une probabilité : c'est une distance, une durée, un coût ou un débit. On l'appelle le **poids** de la liaison, et le graphe est un **graphe pondéré**.
:::

::: niveau Première
On dessine alors une flèche, qu'on appelle un **arc** : l'arc P1 → P2 du convoyeur n'est pas l'arc P2 → P1, l'ordre des deux sommets compte, comme dans un couple $(P_1 ; P_2)$. Un graphe dont les liaisons sont des arcs est un **graphe orienté**.

Ces deux mots sont du vocabulaire de Terminale : « arc » et « graphe orienté » en spécialité NSI, « graphe orienté » aussi en option mathématiques expertes, pour les chaînes de Markov.

Un graphe dont les liaisons portent un nombre est un **graphe pondéré**, comme un arbre pondéré porte une probabilité sur chaque branche. Ici, le nombre, appelé **poids**, n'est pas une probabilité : il peut être une distance, une durée, un coût ou un débit.
:::

::: niveau Terminale
On dessine alors une flèche, qu'on appelle un **arc** (mot du programme de NSI ; le programme de mathématiques expertes parle de graphe orienté pour les chaînes de Markov). Un graphe dont les liaisons sont des arcs est un **graphe orienté**.

Un graphe dont les liaisons portent un nombre est un **graphe pondéré** : ce nombre, le **poids**, peut être une distance, une durée, un coût ou un débit.
:::

Les réseaux qu'étudient les entreprises sont souvent les deux à la fois. Dans un réseau de transport, chaque arc a un sens et une durée. Dans un réseau social, un abonnement a un sens et un nombre de messages échangés. Le [cours sur Dijkstra](graphes-pondere-dijkstra.md) cherche le plus court chemin dans un graphe pondéré.

<!-- zone-niveau matrice-creuse : Seconde → Terminale -->
::: niveau Seconde
Un logiciel ne voit pas le dessin : il range le graphe dans un tableau à double entrée, un peu comme un tableau croisé d'effectifs. Pour l'atelier, on met les 5 postes en lignes et les mêmes 5 postes en colonnes, soit $5 \times 5 = 25$ cases.

On écrit 1 dans une case quand les deux postes sont reliés, 0 sinon. Chacune des 4 liaisons est écrite deux fois. P1–P2 se trouve ligne P1 et colonne P2, puis ligne P2 et colonne P1. Il y a donc 8 cases à 1 et 17 cases à 0.

Un très grand réseau compte des millions de postes, mais chacun n'a que quelques voisins : son tableau est presque entièrement rempli de 0. Les logiciels ne gardent alors que la liste des liaisons qui existent. En Terminale (option mathématiques expertes), ce tableau s'appellera une **matrice** ; les informaticiens appellent **matrice creuse** une matrice presque pleine de zéros.
:::

::: niveau Première
Un logiciel range le graphe dans un tableau carré, le **tableau d'adjacence**, avec une ligne et une colonne par sommet. À la ligne $i$ et à la colonne $j$, il écrit 1 si les sommets $i$ et $j$ sont reliés, 0 sinon.

L'atelier demande $5 \times 5 = 25$ cases. Chacune des 4 arêtes donne deux cases à 1, symétriques par rapport à la diagonale. Il y a 8 cases à 1 et 17 cases à 0, soit 68 % de zéros.

Un très grand réseau compte des millions de sommets, mais chaque sommet n'a que quelques voisins : la part de zéros s'approche alors de 100 %. Les logiciels ne gardent que la liste des liaisons qui existent. En Terminale (option mathématiques expertes), ce tableau s'appelle la **matrice d'adjacence** ; les informaticiens appellent **matrice creuse** une matrice presque pleine de zéros.
:::

::: niveau Terminale
Un très grand réseau compte des millions de sommets, mais chaque sommet n'a que quelques voisins. Sa **matrice d'adjacence** a une ligne et une colonne par sommet. Elle porte 1 à la ligne $i$ et à la colonne $j$ si les sommets $i$ et $j$ sont reliés, 0 sinon. Elle est donc presque entièrement remplie de zéros.

Les logiciels ne gardent alors que la liste des liaisons qui existent : on parle de **matrice creuse**.
:::

::: facile
Parfois, un lien va dans 1 seul sens.
On dessine alors une flèche : un **arc**.
Le graphe est **orienté**.
Parfois, on écrit un nombre sur chaque lien.
Le graphe est **pondéré**.
:::

## Le vocabulaire

| Terme | Définition | Exemple à l'atelier |
|---|---|---|
| sommet | un objet du système | un poste, une machine, une pièce |
| arête | une liaison entre deux sommets | un passage, un flux de pièces, un contact |
| degré d'un sommet | nombre d'arêtes qui le touchent | nombre de postes voisins |
| sommet isolé | sommet de degré 0 | le poste 5, relié à personne |
| graphe complet | tous les sommets reliés deux à deux | chaque poste communique avec chaque autre |
| arc | liaison qui a un sens, dessinée par une flèche | un convoyeur du poste 1 vers le poste 2 |
| graphe orienté | graphe dont les liaisons sont des arcs | le circuit des pièces dans l'atelier |
| graphe pondéré | graphe dont chaque liaison porte un nombre, son poids | les temps de trajet entre les postes |

> **À retenir** : un graphe, ce sont des sommets et des arêtes, rien d'autre. La position des points sur la feuille n'a aucun sens ; seule la liste des liaisons définit le graphe.

# Les formules

## La formule des degrés

Additionnons les degrés de tous les sommets. Chaque arête a **deux bouts**, et chaque bout est posé sur un sommet. Une arête ajoute donc 1 au degré de chacun de ses deux sommets, soit 2 à la somme. D'où :

$$\sum_{\text{sommets}} \deg(v) = 2 \times \text{nombre d'arêtes}$$

Le symbole $\sum$ (« somme ») veut dire qu'on additionne $\deg(v)$ pour tous les sommets $v$ du graphe.

::: demonstration La somme des degrés vaut deux fois le nombre d'arêtes

**Données.** Un graphe sans boucle, de sommets $v$ et à $a$ arêtes. On appelle **bout** l'endroit où une arête touche un sommet, et $B$ le nombre total de bouts.

**On cherche.** Le lien entre la somme des degrés et $a$.

**Raisonnement.** Démonstration directe : on compte les bouts de deux façons, sommet par sommet, puis arête par arête.

**Étape 1, sommet par sommet.** Le sommet $v$ porte $\deg(v)$ bouts, un par arête qui le touche. En additionnant sur tous les sommets :

$$B = \sum_{v} \deg(v)$$

**Étape 2, arête par arête.** Chaque arête relie deux sommets différents : elle a deux bouts. Les $a$ arêtes donnent :

$$B = 2a$$

**Étape 3, on rapproche.** Les deux comptages portent sur les mêmes bouts :

$$\sum_{v} \deg(v) = 2a$$

**Conclusion.** Dans tout graphe sans boucle, la somme des degrés est égale au double du nombre d'arêtes.

**Source.** [Mathieu Sablik, *Graphe et langage*, université de Toulouse, théorème I.1, « Lemme de la poignée de main »](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf)

:::

**Ce que cela représente.**

- **Données.** Dessin 1 : un graphe à 6 arêtes ; chaque bout d'arête est marqué d'un point orange.
- **Méthode.** Les points orange comptés sommet par sommet donnent $\sum \deg(v)$, les traits donnent $a$, et chaque trait porte deux points : $\sum \deg(v) = 2a$.
- **Résultat.** $12$ points orange pour $6$ traits, soit $12 = 2 \times 6$.
- **Interprétation.** Chaque trait porte deux points : il y a toujours deux fois plus de bouts que d'arêtes.

![1. Graphe A, B, C, D, E à 6 arêtes, chaque bout d'arête marqué d'un point orange : 12 bouts. 2. Tableau : deg(A) = 2, deg(B) = 3, deg(C) = 3, deg(D) = 3, deg(E) = 1, somme 12 = 2 × 6 arêtes](img/rel-degres.svg)

Le calcul du dessin 2 :

$$2 + 3 + 3 + 3 + 1 = 12$$

$$2 \times 6 = 12 \quad ✓$$

Cette formule sert surtout de **contrôle** : si la somme des degrés ne vaut pas le double du nombre d'arêtes, on s'est trompé en comptant.

## Le nombre de sommets de degré impair est pair

La somme des degrés vaut $2 \times$ (nombre d'arêtes) : c'est un nombre **pair**. Or une somme de nombres est paire seulement si elle contient un nombre pair de termes impairs. Donc :

$$\text{nombre de sommets de degré impair} = \text{nombre pair}$$

::: demonstration Pourquoi les sommets de degré impair vont par deux

**Données.** Un graphe à $a$ arêtes ; $N$ sommets ont un degré impair, les autres un degré pair.

**On cherche.** La parité de $N$.

**Raisonnement.** Démonstration directe : on sépare la somme des degrés en deux parties, puis on compare leurs parités.

**Étape 1, deux parties.** On note $S_p$ la somme des degrés pairs et $S_i$ la somme des degrés impairs. La formule des degrés donne :

$$S_p + S_i = 2a$$

**Étape 2, la partie impaire est paire.** Une somme de nombres pairs est paire : on écrit $S_p = 2k$. On isole $S_i$ :

$$S_i = 2a - 2k = 2(a - k)$$

**Étape 3, on compte les termes impairs.** Chaque degré impair s'écrit « deux fois un entier, plus 1 ». On additionne les $N$ degrés impairs, et on note $m$ la somme de ces entiers :

$$S_i = 2m + N$$

**Étape 4, on isole $N$.** Les deux écritures de $S_i$ donnent :

$$N = 2(a - k) - 2m = 2(a - k - m)$$

**Conclusion.** $N$ est le double d'un entier : le nombre de sommets de degré impair est toujours pair.

**Source.** [Mathieu Sablik, *Graphe et langage*, université de Toulouse, corollaire I.2](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf)

:::

**Ce que cela représente.**

- **Données.** Dessin 1 : on ajoute l'arête orange U–V. Dessin 2 : on demande les degrés 1, 2, 2, 2.
- **Méthode.** $\deg(U) : 2 \to 3$ et $\deg(V) : 1 \to 2$ ; une arête change la parité de **deux** sommets à la fois.
- **Résultat.** Dessin 2 : $1 + 2 + 2 + 2 = 7$, une somme impaire, donc aucun graphe possible.
- **Interprétation.** Le nombre de sommets de degré impair reste toujours pair.

![1. Graphe U, V, W, X : l'arête orange U-V fait passer U de 2 à 3 et V de 1 à 2. 2. Degrés 1, 2, 2, 2 : somme 7 impaire, aucun graphe possible](img/rel-impairs.svg)

Cette remarque prépare le cours suivant : on verra qu'un parcours qui emprunte toutes les arêtes une seule fois dépend justement du nombre de sommets de degré impair (0 ou 2).

## Le nombre d'arêtes d'un graphe complet

Dans un graphe complet à $n$ sommets, chaque sommet est relié aux $n - 1$ autres : il a le degré $n - 1$. La somme des degrés vaut donc $n(n - 1)$, et la formule des degrés donne le nombre d'arêtes :

$$\text{arêtes} = \frac{n(n-1)}{2}$$

On divise par 2 parce que l'arête P1–P2 a été comptée deux fois : une fois depuis P1, une fois depuis P2.

::: demonstration Compter les arêtes d'un graphe complet

**Données.** Un graphe complet à $n$ sommets : deux sommets différents sont toujours reliés par une seule arête.

**On cherche.** Son nombre d'arêtes $a$.

**Raisonnement.** Démonstration directe : on applique la formule des degrés, déjà démontrée, à des degrés tous égaux.

**Étape 1, le degré d'un sommet.** Un sommet est relié à tous les autres, mais pas à lui-même :

$$\deg(v) = n - 1$$

**Étape 2, la somme des degrés.** Elle contient $n$ termes égaux :

$$\sum_{v} \deg(v) = n(n - 1)$$

**Étape 3, la formule des degrés.** Cette somme vaut aussi $2a$ :

$$2a = n(n - 1)$$

On divise par 2 :

$$a = \frac{n(n - 1)}{2}$$

**Conclusion.** Un graphe complet à $n$ sommets a $\dfrac{n(n-1)}{2}$ arêtes. Ce nombre est toujours entier : de deux entiers qui se suivent, l'un est pair.

**Source.** [Mathieu Sablik, *Graphe et langage*, université de Toulouse, partie I.4.3 pour la définition du graphe complet et théorème I.1 pour la somme des degrés](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf)

:::

**Ce que cela représente.**

- **Données.** Les graphes complets à 3, 4, 5 et 6 sommets.
- **Méthode.** On compte les arêtes avec $a = \dfrac{n(n-1)}{2}$.
- **Résultat.** $a_3 = 3$, $a_4 = 6$, $a_5 = 10$ et $a_6 = 15$.
- **Interprétation.** Chaque nouveau sommet apporte autant d'arêtes qu'il y avait déjà de sommets.

![Graphes complets : 3 sommets et 3 arêtes, 4 sommets et 6 arêtes, 5 sommets et 10 arêtes, 6 sommets et 15 arêtes](img/rel-complet.svg)

Pour 5 sommets :

$$\frac{5 \times 4}{2} = 10$$

C'est le même calcul que « combien de matchs dans un championnat où chacun rencontre chacun une fois ».

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $v$ | un sommet | le poste 3 |
| $\deg(v)$ | degré du sommet $v$ | 3 voisins pour le poste 3 |
| $\sum$ | somme sur tous les sommets | total des degrés de la ligne |
| $n$ | nombre de sommets | 6 postes |
| $\frac{n(n-1)}{2}$ | arêtes d'un graphe complet | 15 liaisons pour 6 postes |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Compter, dénombrer<br/>(collège)"] --> N["Sommets, arêtes,<br/>degrés (Tle)"]
    N --> E1["Chaînes, cycles,<br/>eulérien (Tle)"]
    N --> E2["Plus court chemin,<br/>Dijkstra (Tle)"]
    E2 --> E3["Ordonnancement,<br/>PERT (BUT)"]
    F5["Fil 5 :<br/>algorithmique"] --> E2
```

Ce cours est le point de départ du fil 6. Il ne demande que de savoir compter, mais il change la façon de regarder un système : on ne décrit plus les objets un par un, on dessine **leurs relations**.

Le [fil 5](../fil-5-algorithmique/algorithmique-boucles.md) fait tourner des calculs sur des nombres ; le fil 6 raisonne sur des liaisons. Les deux se rejoignent quand un algorithme parcourt un graphe.

Toujours en terminale, les [chaînes et cycles](graphes-chaines-cycles-euler.md) suivent les arêtes les unes après les autres. Le nombre de sommets de degré impair dira si une tournée de contrôle peut passer partout sans repasser. Le [plus court chemin](graphes-pondere-dijkstra.md) ajoute une longueur à chaque arête. Au BUT, l'[ordonnancement PERT](graphes-ordonnancement-pert.md) oriente les arêtes pour planifier des tâches.

# Exemple travaillé

**Les échanges de pièces d'une ligne de production.** Cinq postes A, B, C, D et E s'échangent des pièces. Les échanges sont : A–B, A–C, B–C, B–D, C–D et D–E. On veut savoir quel poste est le plus important pour la ligne.

**Étape 1, dessiner le graphe.** Un sommet par poste, une arête par échange. On place A, B et C en triangle, D à droite de B et C, puis E au bout : aucune arête ne se croise.

**Étape 2, compter les degrés.** On pointe chaque arête qui touche le sommet :

- A touche B et C : degré 2 ;
- B touche A, C et D : degré 3 ;
- C touche A, B et D : degré 3 ;
- D touche B, C et E : degré 3 ;
- E touche D : degré 1.

**Étape 3, vérifier avec la formule des degrés.** On additionne les degrés, puis on compare au double du nombre d'arêtes :

$$2 + 3 + 3 + 3 + 1 = 12$$

$$2 \times 6 = 12 \quad ✓$$

Le comptage est juste. La somme est paire, et il y a 4 sommets de degré impair (B, C, D, E), un nombre pair comme prévu.

**Étape 4, lire le graphe.** B, C et D ont tous le degré 3. Mais D a un rôle à part : c'est le **seul** passage vers E. Si B tombe en panne, A peut encore passer par C pour atteindre D. Si D tombe en panne, E est coupé de tout.

![Graphe de la ligne : A-B, A-C, B-C, B-D, C-D, D-E ; degrés A 2, B 3, C 3, D 3, E 1 ; l'arête D-E est le seul passage vers E](img/rel-graphe-ex.svg)

**Sur le graphe.**

- **Degrés.** Ceux écrits sous chaque sommet sont ceux de l'étape 2 : $2 + 3 + 3 + 3 + 1 = 12 = 2 \times 6$.
- **Arête orange.** D–E est la seule arête qui touche E, d'où son degré 1.
- **Interprétation.** B, C et D ont le même degré, mais seule la panne de D isole E : il faut regarder **où** passent les liaisons.

# Pièges classiques

> **Piège classique** : oublier une arête en comptant un degré. Dans l'exemple, compter « B touche A et D » donne 2 au lieu de 3, et la somme des degrés tombe à 11, un nombre impair : c'est forcément faux. Méthode sûre : pointer chaque arête au crayon, la cocher, et vérifier la somme avec la formule des degrés.

> **Piège n°2** : croire que la position des sommets a un sens. Dans le dessin de l'atelier, P3 est au centre ; dans le graphe redessiné, il est en haut à gauche. C'est le dessin qui a changé, pas le graphe : deux graphes sont identiques quand leurs **listes de liaisons** sont identiques.

> **Piège n°3** : compter deux fois les arêtes d'un graphe complet. Pour 6 postes, « chacun se relie à 5 autres » donne $6 \times 5 = 30$, mais l'arête P1–P2 est comptée depuis P1 et depuis P2. Le bon nombre est $30 / 2 = 15$. Contrôle rapide avec 3 postes : un triangle a 3 arêtes, et $3 \times 2 / 2 = 3$ ✓.

> **Piège n°4** : croire qu'une somme de degrés paire suffit. Avec 4 postes, les degrés 3, 3, 1 et 1 ont une somme paire, 8. Pourtant les deux postes de degré 3 touchent tous les autres : chacun a au moins 2 voisins, et le degré 1 est impossible. La parité écarte des cas, rien de plus.

> **Piège n°5** : oublier un sommet isolé. Un poste relié à personne n'apparaît dans aucune liaison, mais il fait partie du graphe : son degré vaut 0. Si on construit la liste des sommets à partir des liaisons, on le perd, et le nombre $n$ de sommets est faux. On écrit d'abord la liste des sommets, puis celle des arêtes.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le réseau de quatre machines

**Difficulté : 1/5**

**Énoncé.** Quatre machines A, B, C et D sont reliées par des câbles réseau : A–B, A–C, B–C et C–D.

1. Dessiner le graphe du réseau.
2. Donner le degré de chaque machine.
3. Vérifier la formule des degrés.
4. Quelle machine, si elle tombe en panne, coupe D du reste du réseau ?

**Solution**

1. **Le graphe.** Quatre sommets A, B, C, D et quatre arêtes : A–B, A–C, B–C et C–D.
2. **Les degrés.** A touche B et C : degré 2. B touche A et C : degré 2. C touche A, B et D : degré 3. D touche C : degré 1.
3. **Contrôle.** $2 + 2 + 3 + 1 = 8$ et $2 \times 4 = 8$ ✓.
4. **Le point fragile.** D n'a qu'un voisin, C. Si C tombe en panne, D est isolé.

::: demonstration

**Données.** Sommets A, B, C, D ; arêtes A–B, A–C, B–C, C–D, donc $a = 4$.

**On cherche.** Le degré de chaque sommet, le contrôle de la somme, et le sommet dont la panne isole D.

**Raisonnement.** Démonstration directe : on compte les arêtes qui touchent chaque sommet, puis on compare la somme au double du nombre d'arêtes.

**Étape 1, la formule du contrôle.** La somme des degrés vaut le double du nombre $a$ d'arêtes :

$$\sum_{v} \deg(v) = 2a$$

**Étape 2, les degrés.**

$$\deg(A) = 2 \qquad \deg(B) = 2 \qquad \deg(C) = 3 \qquad \deg(D) = 1$$

**Étape 3, les deux côtés.** La somme des degrés vaut :

$$2 + 2 + 3 + 1 = 8$$

Le double du nombre d'arêtes vaut :

$$2 \times 4 = 8$$

Les deux nombres sont égaux : le comptage est juste.

**Étape 4, le voisin de D.** Comme $\deg(D) = 1$, D a un seul voisin : C. Sans C, D n'a plus d'arête.

**Conclusion.** Les degrés sont 2, 2, 3 et 1 ; la panne de C isole D.

:::

```python run
CABLES = [("A", "B"), ("A", "C"), ("B", "C"), ("C", "D")]
MACHINES = ["A", "B", "C", "D"]

degres = {m: sum(m in cable for cable in CABLES) for m in MACHINES}
for machine, degre in degres.items():
    print(f"degré de {machine} : {degre}")
somme = sum(degres.values())
print(f"somme : {somme} ; 2 × câbles : {2 * len(CABLES)} ; juste : {'oui' if somme == 2 * len(CABLES) else 'non'}")
voisins_de_d = [m for cable in CABLES if "D" in cable for m in cable if m != "D"]
print(f"voisins de D : {', '.join(voisins_de_d)}")
```

![Exercice 1 : réseau de 4 machines ; câbles A-B, A-C, B-C, C-D ; degrés A 2, B 2, C 3, D 1 ; somme 8 = 2 × 4 câbles ; le câble C-D est le seul vers D](img/rel-reseau-machines.svg)

**Sur le graphe.**

- **Triangle bleu.** A, B et C sont reliés deux à deux : chacun a deux voisins dans le triangle.
- **Arête orange.** C–D est le seul câble qui touche D.
- **Somme.** $2 + 2 + 3 + 1 = 8$, le double des 4 câbles.
- **Interprétation.** C a le plus grand degré, et c'est aussi le seul passage vers D.

## Exercice 2 — Compter les arêtes sans dessiner

**Difficulté : 2/5**

Un graphe a 5 sommets de degrés 1, 2, 2, 3 et 4.

1. Combien a-t-il d'arêtes ?
2. Dessiner un graphe qui a exactement ces degrés.
3. Un graphe à 4 sommets peut-il avoir les degrés 1, 2, 2 et 2 ?

**Solution**

1. On additionne les degrés :

   $$1 + 2 + 2 + 3 + 4 = 12$$

   La formule des degrés donne le nombre d'arêtes :

   $$\text{arêtes} = \frac{12}{2} = 6$$

2. On part du sommet de plus haut degré. V5 doit avoir 4 voisins : on le relie à V1, V2, V3 et V4 ; V1 a alors son degré 1.

   V4 doit avoir le degré 3 : on le relie aussi à V2 et V3, qui atteignent le degré 2. On a tracé $4 + 2 = 6$ arêtes ✓.

3. La somme vaudrait $1 + 2 + 2 + 2 = 7$, un nombre impair. Or la somme des degrés est toujours paire (le double du nombre d'arêtes). Un tel graphe **n'existe pas**.

::: demonstration

**Données.** Cinq sommets de degrés $1, 2, 2, 3, 4$ ; puis quatre sommets de degrés $1, 2, 2, 2$.

**Raisonnement.** Démonstration par l'absurde : la formule des degrés donne le nombre d'arêtes du premier graphe ; si le second existait, la somme de ses degrés, 7, vaudrait $2a$ et serait paire.

Notons $a$ le nombre d'arêtes. La formule des degrés s'écrit :

$$\sum \deg(v) = 2a$$

On remplace par les degrés donnés :

$$1 + 2 + 2 + 3 + 4 = 2a$$

On calcule la somme :

$$12 = 2a$$

On divise par 2 :

$$a = 6$$

Pour les degrés $1, 2, 2, 2$, la somme vaut :

$$1 + 2 + 2 + 2 = 7$$

Une somme de degrés vaut $2a$, donc elle est paire. Or $7$ est impair : aucun entier $a$ ne vérifie $2a = 7$.

**Conclusion.** Le premier graphe a 6 arêtes ; un graphe de degrés 1, 2, 2, 2 n'existe pas.

:::

```python run
degres = [1, 2, 2, 3, 4]
print(f"somme = {sum(degres)} ; arêtes = {sum(degres) // 2}")
aretes = [("V5", "V1"), ("V5", "V2"), ("V5", "V3"), ("V5", "V4"), ("V4", "V2"), ("V4", "V3")]
deg = {v: sum(v in a for a in aretes) for v in ["V1", "V2", "V3", "V4", "V5"]}
print(deg)
print(f"1 + 2 + 2 + 2 = {1 + 2 + 2 + 2} : paire ? {(1 + 2 + 2 + 2) % 2 == 0}")
```

![1. Graphe à 5 sommets : V5 relié à V1, V2, V3, V4 (arêtes violettes), V4 relié à V2 et V3 (arêtes bleues) ; degrés 1, 2, 2, 3, 4. 2. Le compte : 1 + 2 + 2 + 3 + 4 = 12, arêtes = 12 / 2 = 6](img/rel-graphe-ex1.svg)

**Sur le graphe.**

- **Degrés.** On compte les traits de chaque point : 4 pour V5, 3 pour V4 (V5, V2, V3), 2 pour V2 et V3, 1 pour V1.
- **Couleurs.** 4 arêtes violettes et 2 bleues.
- **Interprétation.** On retrouve les 6 arêtes calculées à la question 1.

## Exercice 3 — Relier tous les postes

**Difficulté : 3/5**

Six postes doivent tous pouvoir communiquer deux à deux par une liaison directe.

1. Combien faut-il de liaisons ?
2. On ajoute un septième poste, relié lui aussi à tous les autres. Combien de liaisons en plus ?
3. Vérifier le total avec la formule du graphe complet.

**Solution**

1. Chaque poste se relie aux 5 autres, et chaque liaison est comptée deux fois :

   $$\frac{6 \times 5}{2} = 15 \text{ liaisons}$$

2. Le nouveau poste se relie aux 6 postes existants : **6 liaisons en plus**, soit 15 + 6 = 21 au total.

3. Avec $n = 7$ :

   $$\frac{7 \times 6}{2} = 21 \quad ✓$$

::: demonstration

**Données.** Un graphe complet à $n$ sommets, avec $n = 6$ puis $n = 7$.

**Raisonnement.** Démonstration directe : chaque sommet a $n - 1$ voisins, puis la formule des degrés donne le nombre d'arêtes.

Chaque sommet est relié aux $n - 1$ autres, donc la somme des degrés vaut :

$$\sum \deg(v) = n(n-1)$$

La formule des degrés donne le nombre $a_n$ d'arêtes :

$$a_n = \frac{n(n-1)}{2}$$

Pour $n = 6$ :

$$a_6 = \frac{6 \times 5}{2} = 15$$

Pour $n = 7$ :

$$a_7 = \frac{7 \times 6}{2} = 21$$

La différence compte les liaisons du septième poste :

$$a_7 - a_6 = 21 - 15 = 6$$

**Conclusion.** Il faut 15 liaisons pour 6 postes, puis 6 de plus, soit 21, pour 7 postes.

:::

```python run
from itertools import combinations
for n in (6, 7):
    aretes = list(combinations(range(1, n + 1), 2))
    print(f"n = {n} : {len(aretes)} liaisons ; formule {n * (n - 1) // 2}")
```

![Six postes P1 à P6 reliés deux à deux par 15 arêtes violettes ; un septième poste P7 relié aux six par 6 arêtes orange en pointillé, total 21](img/rel-graphe-ex2.svg)

**Sur le graphe.**

- **Hexagone.** Chaque sommet a 5 traits violets : $6 \times 5 = 30$ bouts, soit 15 arêtes.
- **Poste P7.** Il apporte 6 traits orange, un vers chaque poste.
- **Interprétation.** Chaque nouveau poste ajoute autant de liaisons qu'il y a déjà de postes : le total grimpe vite.

## Exercice 4 — Lire une matrice d'adjacence

**Difficulté : 3/5**

**Énoncé.** Cinq robots R1 à R5 d'une cellule échangent des données. Le tableau ci-dessous est la matrice d'adjacence du réseau : le 1 à la ligne $i$ et à la colonne $j$ signifie que les robots $i$ et $j$ sont reliés.

$$M = \begin{pmatrix} 0 & 1 & 1 & 0 & 0 \\ 1 & 0 & 1 & 1 & 0 \\ 1 & 1 & 0 & 1 & 1 \\ 0 & 1 & 1 & 0 & 1 \\ 0 & 0 & 1 & 1 & 0 \end{pmatrix}$$

1. Pourquoi la matrice est-elle symétrique, avec des 0 sur la diagonale ?
2. Donner le degré de chaque robot.
3. Combien le réseau a-t-il de liaisons ? Les écrire.
4. Quel robot est relié à tous les autres ?

**Solution**

1. **Symétrie.** Une liaison entre R1 et R2 relie aussi R2 à R1 : le 1 apparaît à la ligne 1, colonne 2, et à la ligne 2, colonne 1. Un robot n'est pas relié à lui-même : la diagonale ne porte que des 0.
2. **Degrés.** Le degré d'un robot est la somme de sa ligne : 2, 3, 4, 3 et 2.
3. **Liaisons.** La somme des degrés vaut 14, donc il y a $14 / 2 = 7$ liaisons. Au-dessus de la diagonale, on lit : R1–R2, R1–R3, R2–R3, R2–R4, R3–R4, R3–R5 et R4–R5.
4. **Robot central.** R3 a le degré 4, soit les 4 autres robots : il est relié à tous.

::: demonstration

**Données.** La matrice $M$ ci-dessus, de terme $m_{ij}$ à la ligne $i$ et à la colonne $j$.

**On cherche.** Les degrés, le nombre $a$ de liaisons et le robot relié à tous.

**Raisonnement.** Démonstration directe : chaque 1 d'une ligne $i$ marque un voisin du robot $i$ ; on additionne la ligne pour avoir le degré, puis on applique la formule des degrés.

**Étape 1, le degré est la somme d'une ligne.**

$$\deg(R_i) = \sum_{j=1}^{5} m_{ij}$$

Ligne par ligne : $\deg(R_1) = 2$, $\deg(R_2) = 3$, $\deg(R_3) = 4$, $\deg(R_4) = 3$, $\deg(R_5) = 2$.

**Étape 2, la somme des degrés.**

$$2 + 3 + 4 + 3 + 2 = 14$$

**Étape 3, la formule des degrés.** On remplace dans $\sum \deg(v) = 2a$ :

$$14 = 2a \quad \text{donc} \quad a = 7$$

**Étape 4, le robot relié à tous.** Un robot relié aux 4 autres a le degré $5 - 1 = 4$. Seul R3 a le degré 4.

**Conclusion.** Les degrés sont 2, 3, 4, 3 et 2 ; le réseau a 7 liaisons ; R3 est relié à tous les autres robots.

:::

```python run
ROBOTS = ["R1", "R2", "R3", "R4", "R5"]
M = [
    [0, 1, 1, 0, 0],
    [1, 0, 1, 1, 0],
    [1, 1, 0, 1, 1],
    [0, 1, 1, 0, 1],
    [0, 0, 1, 1, 0],
]

taille = len(ROBOTS)
symetrique = all(M[i][j] == M[j][i] for i in range(taille) for j in range(taille))
print(f"matrice symétrique : {'oui' if symetrique else 'non'}")
degres = [sum(ligne) for ligne in M]
for robot, degre in zip(ROBOTS, degres):
    print(f"degré de {robot} : {degre}")
liaisons = [f"{ROBOTS[i]}-{ROBOTS[j]}" for i in range(taille) for j in range(i + 1, taille) if M[i][j]]
print(f"{sum(degres)} / 2 = {len(liaisons)} liaisons : {', '.join(liaisons)}")
centraux = [r for r, d in zip(ROBOTS, degres) if d == taille - 1]
print(f"relié à tous : {', '.join(centraux)}")
```

![Exercice 4 : 1. matrice d'adjacence des robots R1 à R5, sommes des lignes 2, 3, 4, 3, 2, total 14. 2. Graphe : R1-R2, R1-R3, R2-R3, R2-R4, R3-R4, R3-R5, R4-R5, soit 7 liaisons ; R3 est relié aux 4 autres](img/rel-matrice.svg)

**Sur le graphe.**

- **Matrice.** Les cases violettes sont les 1 ; la colonne « somme » donne les degrés.
- **Graphe.** Chaque 1 au-dessus de la diagonale devient une arête : 7 en tout.
- **Arêtes violettes.** Ce sont les 4 liaisons de R3, une vers chaque autre robot.
- **Interprétation.** La matrice et le dessin portent la même information ; la matrice se lit sans rien dessiner.

## Exercice 5 — Sept robots, combien de voisins ?

**Difficulté : 4/5**

**Énoncé.** Un fabricant veut relier 7 robots de façon que chaque robot échange avec exactement le même nombre $k$ d'autres robots, pour répartir la charge.

1. Est-ce possible avec $k = 3$ ?
2. Avec $k = 4$, combien faut-il de liaisons ?
3. Proposer un réseau qui marche avec $k = 4$.

**Solution**

1. **$k = 3$.** La somme des degrés vaudrait $7 \times 3 = 21$, un nombre impair. Or elle vaut toujours le double du nombre de liaisons. C'est **impossible**.
2. **$k = 4$.** La somme vaut $7 \times 4 = 28$, donc il faut $28 / 2 = 14$ liaisons.
3. **Construction.** On place les robots en cercle. Chacun se relie à ses deux voisins immédiats, puis aux deux robots situés deux places plus loin. Chaque robot a ainsi 4 voisins.

::: demonstration

**Données.** $n = 7$ robots, tous de degré $k$.

**On cherche.** Si $k = 3$ est possible, le nombre $a$ de liaisons pour $k = 4$, et un réseau qui convient.

**Raisonnement.** Démonstration par l'absurde pour $k = 3$ : si le réseau existait, la formule des degrés imposerait $21 = 2a$. Démonstration directe pour $k = 4$, puis une construction qu'on vérifie.

**Étape 1, la formule des degrés.** Les 7 robots ont le même degré $k$ :

$$\sum \deg(v) = 7k = 2a$$

**Étape 2, le cas $k = 3$.** On aurait $21 = 2a$. Un double est pair ; 21 est impair. Aucun entier $a$ ne convient : le réseau n'existe pas.

**Étape 3, le cas $k = 4$.**

$$28 = 2a \quad \text{donc} \quad a = 14$$

**Étape 4, la construction.** On numérote les robots de 1 à 7 en cercle. Le robot $i$ est relié aux robots $i \pm 1$ et $i \pm 2$, en comptant après 7 à partir de 1. Ces 4 robots sont distincts entre eux et différents de $i$, car $7 > 4$. Chaque robot a donc le degré 4.

**Étape 5, le contrôle.** Le cercle des voisins immédiats donne 7 liaisons, celui des robots à deux places en donne 7 autres : $7 + 7 = 14$ ✓.

**Conclusion.** Avec 3 voisins chacun, c'est impossible ; avec 4 voisins, il faut 14 liaisons, et le réseau en cercle de l'étape 4 convient.

:::

```python run
ROBOTS = 7
SAUTS = (1, 2)          # voisins immédiats, puis deux places plus loin

for k in (3, 4):
    somme = ROBOTS * k
    possible = somme % 2 == 0
    print(f"k = {k} : somme {somme}, {'possible' if possible else 'impossible (somme impaire)'}")

liaisons = {tuple(sorted((i, (i + s) % ROBOTS))) for i in range(ROBOTS) for s in SAUTS}
degres = [sum(i in liaison for liaison in liaisons) for i in range(ROBOTS)]
print(f"réseau en cercle : {len(liaisons)} liaisons ; degrés {degres}")
print(f"tous de degré 4 : {'oui' if set(degres) == {4} else 'non'}")
```

![Exercice 5 : 7 robots R1 à R7 placés en cercle ; chacun relié à ses 2 voisins immédiats (7 liaisons bleues) et aux 2 robots situés deux places plus loin (7 liaisons violettes) ; chaque robot a le degré 4 ; total 7 × 4 / 2 = 14 liaisons](img/rel-robots.svg)

**Sur le graphe.**

- **Heptagone bleu.** Chaque robot touche ses deux voisins immédiats : 7 liaisons.
- **Étoile violette.** Chaque robot touche les deux robots situés deux places plus loin : 7 liaisons de plus.
- **Degrés.** Chaque sommet porte 2 traits bleus et 2 violets : degré 4.
- **Interprétation.** Avec un nombre impair de robots, le degré commun doit être pair ; c'est pourquoi 3 était impossible.

## Exercice 6 — Le graphe des liaisons d'un montage

**Difficulté : 4/5**

Un ensemble se monte à partir de cinq pièces : le carter S1, l'arbre S2, les roulements S3, la poulie S4 et le joint à lèvre S5. Dans la coupe ci-dessous, les contacts sont : carter–roulements, arbre–roulements, arbre–poulie, carter–joint et arbre–joint.

![Coupe du montage : le carter S1 (hachuré gris) porte deux roulements S3 (orange) et un joint à lèvre S5 (violet) ; l'arbre S2 (bleu) traverse roulements et joint ; la poulie S4 (verte) est en bout d'arbre](img/rel-montage.svg)

1. Dessiner le graphe des liaisons (une arête par contact).
2. Donner le degré de chaque pièce et vérifier la formule des degrés.
3. Quelle pièce est au centre du montage ? Que se passe-t-il dans le graphe si on la retire ?
4. Le graphe contient une boucle : carter, roulements, arbre, joint, puis retour au carter. Que signifie cette boucle pour la fabrication ?

**Solution**

1. Cinq sommets et cinq arêtes : S1–S3, S3–S2, S2–S4, S1–S5 et S5–S2.

2. Les degrés sont S1 = 2 (S3, S5), S2 = 3 (S3, S4, S5), S3 = 2, S4 = 1 et S5 = 2. On vérifie :

   $$2 + 3 + 2 + 1 + 2 = 10$$

   $$2 \times 5 = 10 \quad ✓$$

3. L'arbre S2 a le plus grand degré (3) : c'est la **pièce pivot**. Si on le retire, la poulie S4 n'est plus reliée à rien : elle ne tient que par l'arbre.

   La gamme de montage s'organise donc autour de l'arbre : on monte roulements et joint sur lui, on l'insère dans le carter, puis on finit par la poulie.

4. En partant du carter, on peut rejoindre l'arbre par deux chemins : par les roulements, ou par le joint. Les deux chemins doivent « tomber juste » au même endroit : les cotes du carter, des roulements, du joint et de l'arbre doivent être compatibles. C'est une **chaîne de cotes** fermée, étudiée dans le fil 7.

::: demonstration

**Données.** Pièces S1 à S5 ; contacts S1–S3, S3–S2, S2–S4, S1–S5, S5–S2, donc $a = 5$ arêtes.

**Raisonnement.** Démonstration directe : on compte les degrés et on les contrôle par la formule des degrés. Le plus grand degré désigne la pièce pivot ; un degré 1 signale une pièce tenue par une seule autre.

Le contrôle repose sur la formule des degrés :

$$\sum_{v} \deg(v) = 2a$$

On compte les degrés sommet par sommet :

$$\deg(S_1) = 2 \qquad \deg(S_2) = 3 \qquad \deg(S_3) = 2 \qquad \deg(S_4) = 1 \qquad \deg(S_5) = 2$$

On additionne :

$$2 + 3 + 2 + 1 + 2 = 10$$

On compare au double du nombre d'arêtes :

$$2a = 2 \times 5 = 10$$

Les deux nombres sont égaux : le comptage est juste.

Le seul voisin de $S_4$ est $S_2$, car $\deg(S_4) = 1$. Retirer $S_2$ laisse donc $S_4$ sans arête.

**Conclusion.** L'arbre $S_2$, de degré maximal 3, est la pièce pivot ; sans lui, la poulie $S_4$ est isolée.

:::

```python run
contacts = [("S1", "S3"), ("S3", "S2"), ("S2", "S4"), ("S1", "S5"), ("S5", "S2")]
pieces = ["S1", "S2", "S3", "S4", "S5"]
deg = {p: sum(p in a for a in contacts) for p in pieces}
print(deg, "somme =", sum(deg.values()), "= 2 x", len(contacts))
sans_arbre = [a for a in contacts if "S2" not in a]
print("voisins de S4 sans l'arbre :", [a for a in sans_arbre if "S4" in a])
```

![1. Graphe des liaisons : S1 carter, S3 roulements, S2 arbre, S5 joint forment un cycle en pointillé orange ; S4 poulie est reliée seulement à S2. 2. Degrés : 2, 3, 2, 1, 2, somme 10 = 2 × 5 liaisons](img/rel-graphe-ex3.svg)

**Sur le graphe.**

- **Arêtes.** Ce sont les cinq contacts de la coupe ; la somme des degrés du tableau vaut $10 = 2 \times 5$.
- **Cycle orange.** C'est la boucle de la question 4 : deux chemins mènent du carter à l'arbre.
- **Arête S2–S4.** C'est la seule qui touche la poulie (degré 1).
- **Interprétation.** Retirer S2 isolerait S4, comme dit à la question 3.

## Exercice 7 — Câbler les armoires d'un atelier (exercice pivot : réseau industriel)

**Difficulté : 5/5**

**Énoncé.** Un atelier compte 6 armoires de commande A1 à A6 à relier par un réseau. Un câble posé coûte 150 €. Deux plans sont possibles. Plan 1 : un câble direct entre chaque paire d'armoires. Plan 2 : chaque armoire reliée par un câble à un commutateur central S, qui coûte 900 €.

![Exercice 7 : 1. six armoires A1 à A6 reliées deux à deux, graphe complet de 15 câbles à 150 € posés. 2. Les mêmes six armoires reliées en étoile à un commutateur S à 900 € : 6 câbles, degré de S égal à 6, degré de chaque armoire égal à 1](img/rel-armoires.svg)

**Rappel.** Les [fonctions affines](../fil-1-linearite/proportionnalite-fonctions.md) : un coût de la forme $b + an$ part de $b$ et augmente de $a$ à chaque unité de plus.

**Rappel.** Le [second degré](../fil-1-linearite/polynomes-second-degre.md) : l'équation $ax^2 + bx + c = 0$, avec $\Delta = b^2 - 4ac > 0$, a deux solutions $\dfrac{-b \pm \sqrt{\Delta}}{2a}$.

1. Plan 1 : combien de câbles ? Quel coût ?
2. Plan 2 : donner le degré de S et celui d'une armoire, vérifier la formule des degrés, puis calculer le coût.
3. Pour $n$ armoires, écrire le coût de chaque plan. Jusqu'à combien d'armoires le plan 1 est-il le moins cher ?
4. Si le commutateur tombe en panne, que devient le réseau du plan 2 ? On envisage de doubler le commutateur : deux commutateurs, et chaque armoire reliée aux deux. Quel coût ? Quel plan retenir pour 6 armoires ?

**Solution**

1. **Plan 1.** C'est un graphe complet à 6 sommets : $6 \times 5 / 2 = 15$ câbles, soit $15 \times 150 = 2\,250$ €.
2. **Plan 2.** S touche les 6 armoires : degré 6. Chaque armoire touche S seul : degré 1. La somme $6 + 6 \times 1 = 12$ vaut bien $2 \times 6$ câbles. Coût : $900 + 6 \times 150 = 1\,800$ €.
3. **Pour $n$ armoires.** Plan 1 : $75n(n - 1)$ €. Plan 2 : $900 + 150n$ €. L'égalité donne $n^2 - 3n - 12 = 0$, de solution positive $n \approx 5{,}27$. Le plan 1 est le moins cher jusqu'à 5 armoires.
4. **Panne et doublement.** Si S tombe, toutes les armoires passent au degré 0 : plus aucune liaison. Avec deux commutateurs : $2 \times 900 + 12 \times 150 = 3\,600$ €.

::: demonstration

**Données.** $n$ armoires ; un câble posé coûte $c = 150$ € ; un commutateur coûte $K = 900$ €.

**On cherche.** Le coût de chaque plan, le nombre d'armoires à coût égal, l'effet d'une panne de S et le coût du commutateur doublé.

**Raisonnement.** Démonstration directe : on compte les câbles avec les formules du cours, on écrit les coûts en symboles, on résout l'équation de leur égalité, puis on remplace.

**Étape 1, les coûts.** Le plan 1 est un graphe complet : il a $\dfrac{n(n-1)}{2}$ câbles. Le plan 2 a un commutateur et un câble par armoire. Le plan doublé a deux commutateurs et deux câbles par armoire :

$$C_1(n) = c \, \frac{n(n-1)}{2}$$

Les deux plans en étoile donnent des fonctions affines :

$$C_2(n) = K + c \, n \qquad C_3(n) = 2K + 2c \, n$$

**Étape 2, l'égalité des coûts.**

:::: calcul Le nombre d'armoires à coût égal
- [3] On écrit que les deux coûts sont égaux :

  $$c \, \frac{n(n-1)}{2} = K + c \, n$$

- [4] On multiplie les deux membres par $\dfrac{2}{c}$, qui est positif :

  $$n^2 - n = \frac{2K}{c} + 2n$$

- [3] On regroupe tout à gauche :

  $$n^2 - 3n - \frac{2K}{c} = 0$$

- [4] Le discriminant est positif :

  $$\Delta = (-3)^2 + 4 \times \frac{2K}{c} = 9 + \frac{8K}{c}$$

- [1] Le produit des racines est négatif : une seule est positive.

  $$n_0 = \frac{3 + \sqrt{\Delta}}{2}$$

::::

La différence $C_1(n) - C_2(n)$ est un trinôme dont le coefficient de $n^2$ est positif. Elle est négative entre les racines : le plan 1 coûte moins tant que $n < n_0$.

**Étape 3, les valeurs.** Avec $c = 150$ € et $K = 900$ €, $\Delta = 9 + 48 = 57$ :

$$n_0 = \frac{3 + \sqrt{57}}{2} \approx 5{,}27$$

Le plan 1 coûte moins jusqu'à 5 armoires ; dès 6, il coûte plus. Pour 6 armoires :

$$C_1(6) = 150 \times 15 = 2\,250 \text{ €} \qquad C_2(6) = 900 + 900 = 1\,800 \text{ €}$$

Le commutateur doublé coûte :

$$C_3(6) = 1\,800 + 1\,800 = 3\,600 \text{ €}$$

**Étape 4, le contrôle par les degrés.** Dans le plan 2, S a le degré 6 et chaque armoire le degré 1. La somme des degrés vaut bien le double des 6 câbles :

$$6 + 6 \times 1 = 12$$

**Étape 5, la panne de S.** Toutes les arêtes du plan 2 touchent S. Retirer S retire les 6 arêtes : chaque armoire passe au degré 0.

**Conclusion.** Pour 6 armoires : 2 250 € en graphe complet, 1 800 € en étoile, 3 600 € en étoile doublée. L'étoile simple tombe entière avec son commutateur ; dans le graphe complet, une panne d'armoire ou de câble ne coupe aucune autre liaison.

:::

```python run
from math import sqrt

CABINETS = 6
CABLE = 150         # € par câble posé
SWITCH = 900        # € par commutateur


def fr(value):
    return f"{value:,.2f}".replace(",", " ").replace(".", ",").removesuffix(",00")


def complete_cost(n):
    return CABLE * n * (n - 1) // 2


def star_cost(n, switches=1):
    return switches * (SWITCH + CABLE * n)

print(f"plan 1 : {CABINETS * (CABINETS - 1) // 2} câbles, {fr(complete_cost(CABINETS))} €")
print(f"plan 2 : {CABINETS} câbles, {fr(star_cost(CABINETS))} €")
print(f"degrés du plan 2 : S {CABINETS}, armoires 1 ; somme {CABINETS + CABINETS} = 2 × {CABINETS}")
delta = 3 ** 2 + 4 * 12
print(f"Δ = {delta} ; coûts égaux pour n = {fr((3 + sqrt(delta)) / 2)}")
for n in range(4, 8):
    moins_cher = "plan 1" if complete_cost(n) < star_cost(n) else "plan 2"
    print(f"n = {n} : plan 1 {fr(complete_cost(n))} €, plan 2 {fr(star_cost(n))} € → {moins_cher}")
print(f"étoile doublée : {fr(star_cost(CABINETS, switches=2))} €")
```

![Exercice 7 : coût du câblage selon le nombre n d'armoires, de 2 à 8 ; graphe complet 75n(n − 1) (bleu) ; étoile 900 + 150n (orange) ; égalité en n ≈ 5,27 ; pour 6 armoires : 2 250 € contre 1 800 € ; étoile doublée 1 800 + 300n : 3 600 € (violet)](img/rel-armoires-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** Le graphe complet : son coût suit une parabole, car le nombre de câbles grandit comme $n^2$.
- **Droite orange.** L'étoile : 900 € de commutateur, puis 150 € par armoire.
- **Point vert.** Les coûts se croisent en $n \approx 5{,}27$ : jusqu'à 5 armoires, le graphe complet coûte moins.
- **Points en $n = 6$.** 2 250 € en complet, 1 800 € en étoile, 3 600 € en étoile doublée.
- **Interprétation.** La sûreté contre une panne coûte 450 € avec le graphe complet, contre 1 800 € en doublant le commutateur.

**Décision : on câble les 6 armoires en graphe complet, pour 2 250 €.** C'est 450 € de plus que l'étoile, mais la panne d'un câble ou d'une armoire n'isole pas les autres. C'est aussi 1 350 € de moins que l'étoile doublée.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Quatre robots sont reliés par R1–R2, R1–R3, R1–R4 et R2–R3. Donnez le degré de chaque robot, puis contrôlez le total.
2. Un réseau compte 5 postes, et chacun est relié à exactement 2 autres. Combien y a-t-il de liaisons ?
3. Un élève dessine trois postes de degré 1 et deux postes de degré 2, sans autre poste. Son comptage est-il possible ? Justifiez.
4. Huit armoires doivent être reliées deux à deux par un câble direct. Combien faut-il de câbles ?
5. Un convoyeur va du poste A au poste B en 12 secondes, sans retour possible. Quels deux mots décrivent un graphe fait de telles liaisons ?

**Solution**

1. **Degrés 3, 2, 2 et 1.** La somme vaut 8, le double des 4 liaisons : le comptage est bon. À revoir : [La formule des degrés](#la-formule-des-degres).
2. **5 liaisons.** La somme des degrés vaut 5 fois 2, soit 10, et on la divise par 2. À revoir : [La formule des degrés](#la-formule-des-degres).
3. **Non.** Trois postes ont un degré impair, or leur nombre est toujours pair. La somme, 7, est d'ailleurs impaire. À revoir : [Le nombre de sommets de degré impair est pair](#le-nombre-de-sommets-de-degre-impair-est-pair).
4. **28 câbles.** Chacune des 8 armoires touche 7 câbles, et chaque câble est compté deux fois : 56 divisé par 2. À revoir : [Le nombre d'arêtes d'un graphe complet](#le-nombre-d-aretes-d-un-graphe-complet).
5. **Orienté et pondéré.** La liaison a un sens, et elle porte une durée. À revoir : [Orienter et pondérer les arêtes](#orienter-et-ponderer-les-aretes).

## L'essentiel

- Un graphe, ce sont des sommets (les objets) et des arêtes (les relations) ; la position des points n'a pas de sens.
- Le degré d'un sommet est le nombre d'arêtes qui le touchent ; la somme des degrés vaut le double du nombre d'arêtes.
  - $\boldsymbol{\sum \deg(v) = 2 \times \text{arêtes}}$
- Le nombre de sommets de degré impair est toujours pair.
- Un graphe complet à $n$ sommets a $\frac{n(n-1)}{2}$ arêtes.
  - $\boldsymbol{\text{arêtes} = \dfrac{n(n-1)}{2}}$
- Un sommet de degré élevé est central ; un sommet qui est le seul passage vers d'autres est un point fragile.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Compter les arêtes sans dessiner | $\sum \deg(v) = 2 \times$ arêtes | Les formules |
| Vérifier un comptage de degrés | la somme doit être paire et valoir 2 × arêtes | Exemple travaillé |
| Savoir si des degrés sont possibles | nombre pair de degrés impairs | Les formules |
| Lire les degrés d'un petit réseau | compter les arêtes de chaque sommet | Exercice 1 |
| Compter les liaisons d'un groupe complet | $\frac{n(n-1)}{2}$ | Exercice 3 |
| Lire une matrice d'adjacence | degré = somme de la ligne | Exercice 4 |
| Savoir si tous les sommets peuvent avoir le même degré $k$ | $n \times k$ doit être pair | Exercice 5 |
| Repérer l'élément central | degré maximal, seul passage vers d'autres | Exemple travaillé |
| Modéliser un montage | une arête par contact entre pièces | Exercice 6 |
| Choisir entre graphe complet et étoile | $c$ le prix d'un câble, $K$ celui du centre : comparer $c\,\frac{n(n-1)}{2}$ et $K + c\,n$, puis la panne du centre | Exercice 7 |
| Représenter une relation à sens unique ou chiffrée | arc (flèche), poids sur la liaison | Orienter et pondérer |

# Ressources et liens

## Sources du cours

- [Mathieu Sablik, *Graphe et langage*, université de Toulouse](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf) : preuves « La somme des degrés vaut deux fois le nombre d'arêtes », « Pourquoi les sommets de degré impair vont par deux », « Compter les arêtes d'un graphe complet ».

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Appliquer la propriété de la somme des degrés](https://youtu.be/gznmzmzjBsQ)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Matrice d'adjacence associée à un graphe](https://youtu.be/JMBCVKiVsic)
- [D. Müller, Introduction à la théorie des graphes (PDF)](https://www.apprendre-en-ligne.net/graphes/graphes.pdf)
- [P. Leleux, Les technologies graphes, leurs applications et leurs outils, partie 1 (Smals Research, 2025)](https://www.smals.be/nl/content/les-technologies-graphes-leurs-applications-et-leurs-outils-un-tour-dhorizon-partie-1)
- [Annuaire des sites de mathématiques (cours, exercices, annales)](../parcours/ressources.md)
