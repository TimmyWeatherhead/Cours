---
id: Timmy-MAT-GRA-GMOD-001
titre: Modéliser des relations avec des graphes : sommets, arêtes, degrés
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, maths expertes, graphes, sommets, arêtes, degrés, modélisation]
ordre: 1
resume: Un graphe remplace de longues phrases par des points et des traits. En comptant les traits qui touchent chaque point, on repère l'élément central d'un atelier ou d'un montage, et on vérifie un comptage en deux secondes.
---

> **Fil rouge 6 (graphes & réseaux)** · **Point de départ du fil** · voisin de [algorithmique et boucles](../fil-5-algorithmique/algorithmique-boucles.md) (fil 5) · **Sert à** : [chaînes, cycles et parcours eulériens](graphes-chaines-cycles-euler.md) (Tle), [plus court chemin, Dijkstra](graphes-pondere-dijkstra.md) (Tle), [ordonnancement, PERT](graphes-ordonnancement-pert.md) (BUT)

> **Programme officiel** · Programme de mathématiques expertes de terminale générale (BO spécial n° 8 du 25 juillet 2019) · graphes et matrices : graphe, sommets, arêtes, exemple du graphe complet ; sommets adjacents, degré, ordre d'un graphe ; matrice d'adjacence d'un graphe ; graphe orienté pondéré (chaînes de Markov) ; modéliser une situation par un graphe · arcs et graphes orientés : vocabulaire du programme de NSI de terminale (BO spécial n° 8 du 25 juillet 2019) · les graphes ne figurent pas aux programmes de seconde et de première (BO n° 14 du 2 avril 2026) : ce cours ouvre donc le fil en terminale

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
Le **degré** d'un sommet est le nombre d'arêtes qui le touchent (notion de Terminale, option mathématiques expertes). Dans le dessin 2, P3 a le degré 3 (P1, P2, M), P1 et P2 ont le degré 2, M le degré 1, et P5 le degré 0 : c'est un **sommet isolé**.

Dans un graphe à 5 sommets, un sommet a au plus 4 voisins, donc un degré compris entre 0 et 4.

Plus le degré est grand, plus le sommet compte : si P3 s'arrête, 3 des 4 arêtes du graphe disparaissent avec lui. À l'inverse, M, de degré 1, ne tient au reste que par la seule arête P3–M : ce lien est fragile.
:::

::: niveau Terminale
Le **degré** d'un sommet est le nombre d'arêtes qui le touchent. Dans le dessin 2, P3 a le degré 3 (P1, P2, M), P1 et P2 ont le degré 2, M le degré 1, et P5 le degré 0 : c'est un **sommet isolé**.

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
On remplace alors le trait par une **flèche**, de P1 vers P2 pour le convoyeur : la flèche montre le seul sens possible. En Terminale, cette flèche s'appellera un **arc** (mot de la spécialité NSI), et un graphe fait de flèches un **graphe orienté** (spécialité NSI, et option mathématiques expertes pour les chaînes de Markov).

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

On écrit 1 dans une case quand les deux postes sont reliés, 0 sinon. Chacune des 4 liaisons est écrite deux fois (ligne P1 et colonne P2, puis ligne P2 et colonne P1) : il y a 8 cases à 1 et 17 cases à 0.

Un très grand réseau compte des millions de postes, mais chacun n'a que quelques voisins : son tableau est presque entièrement rempli de 0. Les logiciels ne gardent alors que la liste des liaisons qui existent. En Terminale (option mathématiques expertes), ce tableau s'appellera une **matrice** ; les informaticiens appellent **matrice creuse** une matrice presque pleine de zéros.
:::

::: niveau Première
Un logiciel range le graphe dans un tableau carré, le **tableau d'adjacence** : une ligne et une colonne par sommet, et dans la case (ligne $i$, colonne $j$), 1 si les sommets $i$ et $j$ sont reliés, 0 sinon.

Pour l'atelier, $5 \times 5 = 25$ cases ; chacune des 4 arêtes donne deux cases à 1, symétriques par rapport à la diagonale, soit 8 cases à 1 et 17 cases à 0, c'est-à-dire 68 % de zéros.

Un très grand réseau compte des millions de sommets, mais chaque sommet n'a que quelques voisins : la part de zéros s'approche alors de 100 %. Les logiciels ne gardent que la liste des liaisons qui existent. En Terminale (option mathématiques expertes), ce tableau s'appelle la **matrice d'adjacence** ; les informaticiens appellent **matrice creuse** une matrice presque pleine de zéros.
:::

::: niveau Terminale
Un très grand réseau compte des millions de sommets, mais chaque sommet n'a que quelques voisins. Sa **matrice d'adjacence** (une ligne et une colonne par sommet, 1 à la ligne $i$ et à la colonne $j$ si les sommets $i$ et $j$ sont reliés, 0 sinon) est donc presque entièrement remplie de zéros.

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

Additionnons les degrés de tous les sommets. Chaque arête a **deux bouts**, et chaque bout est posé sur un sommet : une arête ajoute donc 1 au degré de chacun de ses deux sommets, soit 2 à la somme. D'où :

$$\sum_{\text{sommets}} \deg(v) = 2 \times \text{nombre d'arêtes}$$

Le symbole $\sum$ (« somme ») veut dire qu'on additionne $\deg(v)$ pour tous les sommets $v$ du graphe.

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

Toujours en terminale, les [chaînes et cycles](graphes-chaines-cycles-euler.md) suivent les arêtes les unes après les autres : le nombre de sommets de degré impair dira si une tournée de contrôle peut passer partout sans repasser. Le [plus court chemin](graphes-pondere-dijkstra.md) ajoute une longueur à chaque arête. Au BUT, l'[ordonnancement PERT](graphes-ordonnancement-pert.md) oriente les arêtes pour planifier des tâches.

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

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Compter les arêtes sans dessiner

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

## Exercice 2 — Relier tous les postes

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

## Exercice 3 — Le graphe des liaisons d'un montage (exercice pivot : conception mécanique)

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

**Raisonnement.** Démonstration directe : on compte les degrés, on contrôle par la formule des degrés, puis le degré maximal 3 désigne la pièce pivot $S_2$, et le degré 1 de $S_4$ montre que $S_4$ est isolée si on retire $S_2$.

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

# Ce qu'il faut retenir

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
| Compter les liaisons d'un groupe complet | $\frac{n(n-1)}{2}$ | Exercice 2 |
| Repérer l'élément central | degré maximal, seul passage vers d'autres | Exemple travaillé |
| Modéliser un montage | une arête par contact entre pièces | Exercice 3 |
| Représenter une relation à sens unique ou chiffrée | arc (flèche), poids sur la liaison | Orienter et pondérer |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Appliquer la propriété de la somme des degrés](https://youtu.be/gznmzmzjBsQ)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Matrice d'adjacence associée à un graphe](https://youtu.be/JMBCVKiVsic)
- [Vidéos : introduction aux graphes, sommets, arêtes et degrés (YouTube)](https://www.youtube.com/results?search_query=graphe+sommet+ar%C3%AAte+degr%C3%A9+cours)
- [Vidéos : la formule des degrés, lemme des poignées de main (YouTube)](https://www.youtube.com/results?search_query=lemme+des+poign%C3%A9es+de+main+graphe)
- [Vidéos : graphe complet et nombre d'arêtes (YouTube)](https://www.youtube.com/results?search_query=graphe+complet+nombre+d%27ar%C3%AAtes)
- [D. Müller, Introduction à la théorie des graphes (PDF)](https://www.apprendre-en-ligne.net/graphes/graphes.pdf)
- [P. Leleux, Les technologies graphes, leurs applications et leurs outils, partie 1 (Smals Research, 2025)](https://www.smals.be/nl/content/les-technologies-graphes-leurs-applications-et-leurs-outils-un-tour-dhorizon-partie-1)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
