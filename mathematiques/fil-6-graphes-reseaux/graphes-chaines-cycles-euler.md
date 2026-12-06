---
titre: Chaînes, cycles et ponts de Königsberg : quand un parcours complet existe-t-il ?
niveau: intermediaire
classe: Terminale
tags: [terminale, graphes, chaîne, cycle, connexité, eulérien, matrice d'adjacence]
ordre: 2
resume: Suivre les arêtes sans lever le crayon. Une règle sur les degrés impairs dit, sans essayer, si une tournée peut passer une fois dans chaque allée. La matrice d'adjacence compte les trajets d'une longueur donnée.
---

> **Fil rouge 6 (graphes & réseaux)** · **Vient de** : [sommets, arêtes, degrés](graphes-modeles-relations.md) · [matrices et rotations](../fil-2-geometrie-vecteurs/matrices-rotations.md) (fil 2) · **Sert à** : [plus court chemin, Dijkstra](graphes-pondere-dijkstra.md), [ordonnancement, PERT](graphes-ordonnancement-pert.md) (BUT)

# Ce que la notion représente

## Suivre les arêtes : chaînes et cycles

Dans le [cours précédent](graphes-modeles-relations.md), le graphe était une photo des relations. On le parcourt maintenant : on part d'un sommet, on suit une arête, puis une autre, et ainsi de suite. Ce trajet s'appelle une **chaîne**. Sa **longueur** est le nombre d'arêtes empruntées. Une chaîne qui revient à son point de départ s'appelle un **cycle**.

![1. Une chaîne P1, P2, P3, P4 de longueur 3, en orange. 2. Un cycle P1, P2, P3, P1. 3. Un graphe non connexe : le triangle P1, P2, P3 et l'arête P4-P5 ne sont pas reliés](img/eul-chaine.svg)

Dans le dessin 1, la chaîne P1 → P2 → P3 → P4 emprunte 3 arêtes. Dans le dessin 2, le trajet P1 → P2 → P3 → P1 revient au départ : c'est un cycle.

## Pouvoir aller partout : la connexité

Un graphe est **connexe** quand on peut relier n'importe quels deux sommets par une chaîne. Dans le dessin 3, l'arête P3–P4 a disparu : le graphe est coupé en deux morceaux, et aucune chaîne ne mène de P1 à P4. Pour un atelier, un réseau non connexe, c'est une zone qu'on ne peut pas atteindre depuis le magasin.

## Les sept ponts de Königsberg

En 1736, les habitants de Königsberg se demandaient s'ils pouvaient faire une promenade qui traverse chacun des sept ponts de la ville une seule fois. La rivière sépare la rive nord A, la rive sud B, l'île C et la rive est D.

![1. Plan de Königsberg : rive nord A, rive sud B, île C et rive est D séparées par la rivière, 7 ponts en orange (deux entre A et C, deux entre B et C, un entre A et D, un entre B et D, un entre C et D). 2. Le graphe : A degré 3, B degré 3, C degré 5, D degré 3](img/eul-konigsberg.svg)

Le mathématicien Leonhard Euler a eu l'idée de ne garder que l'essentiel : une rive devient un sommet, un pont devient une arête (dessin 2). La question devient : existe-t-il une chaîne qui emprunte **chaque arête exactement une fois** ? Une telle chaîne s'appelle **chaîne eulérienne**. Euler a montré que la réponse est non, et que la raison tient en une phrase sur les degrés. C'est l'acte de naissance de la théorie des graphes.

```mermaid
flowchart TB
    K["Königsberg, 1736 :<br/>7 ponts, 4 rives"] --> G["Rive = sommet<br/>pont = arête"]
    G --> Q["Chaque arête<br/>une seule fois ?"]
    Q --> R["Compter les<br/>degrés impairs"]
    R --> O["0 ou 2 : oui"]
    R --> N["4 ou plus : non"]
```

## Le vocabulaire

| Terme | Définition | Exemple à l'atelier |
|---|---|---|
| chaîne | suite de sommets reliés par des arêtes | un trajet entre deux postes |
| longueur d'une chaîne | nombre d'arêtes empruntées | nombre de travées parcourues |
| cycle | chaîne qui revient à son départ | une tournée qui boucle |
| graphe connexe | une chaîne relie tous les couples de sommets | toutes les zones sont accessibles |
| chaîne eulérienne | chaîne qui emprunte chaque arête une fois | une inspection de toutes les travées |

> **À retenir** : une chaîne eulérienne existe quand le graphe est connexe et qu'il a 0 ou 2 sommets de degré impair. Avec 2 sommets impairs, ce sont eux le départ et l'arrivée ; avec 0, la chaîne est un cycle qui revient au départ.

# Les formules

## La condition d'Euler

Suivons une chaîne eulérienne. Chaque fois qu'elle **traverse** un sommet, elle y entre par une arête et en ressort par une autre : chaque passage « consomme » 2 arêtes du sommet. Un sommet seulement traversé a donc un degré pair. Seuls le départ et l'arrivée font exception : le départ a une arête de sortie sans entrée, l'arrivée une arête d'entrée sans sortie. D'où la condition :

$$\text{chaîne eulérienne} \iff \text{connexe et } N_{\text{impairs}} \in \{0 \,;\, 2\}$$

où $N_{\text{impairs}}$ est le nombre de sommets de degré impair. Le symbole $\iff$ veut dire « si et seulement si » : la condition est nécessaire (le raisonnement ci-dessus) et suffisante (Euler a montré qu'on peut toujours construire la chaîne quand elle est remplie).

**Ce que cela représente.** Dans le dessin 1, le sommet V est traversé deux fois : deux arêtes vertes pour entrer, deux orange pour sortir, degré 4. Dans le dessin 2, la chaîne S → X → Y → T traverse X et Y (degré 2, pair) ; seuls S et T, départ et arrivée, ont un degré impair.

![1. Le sommet V traversé deux fois : deux arêtes vertes pour entrer, deux orange pour sortir, degré 4 pair. 2. La chaîne S, X, Y, T : S et T de degré 1 impair, X et Y de degré 2 pair](img/eul-condition.svg)

Pour Königsberg, les degrés sont 3, 3, 5 et 3 :

$$N_{\text{impairs}} = 4$$

La promenade est impossible, quel que soit l'itinéraire essayé.

## La matrice d'adjacence

Pour qu'un ordinateur travaille sur un graphe, on le range dans un tableau carré. Pour un graphe à $n$ sommets numérotés, la **matrice d'adjacence** $M$ a $n$ lignes et $n$ colonnes :

$$m_{ij} = \begin{cases} 1 & \text{si les sommets } i \text{ et } j \text{ sont reliés} \\ 0 & \text{sinon} \end{cases}$$

**Ce que cela représente.** Le dessin montre un graphe à 4 sommets et sa matrice. Chaque 1 orange est une arête : A–B donne un 1 en ligne A, colonne B, et un autre en ligne B, colonne A. La matrice est donc **symétrique**. La somme d'une ligne est le degré du sommet.

![1. Graphe A, B, C, D avec les arêtes A-B, A-C, B-C, C-D. 2. Sa matrice d'adjacence, lignes A (0, 1, 1, 0), B (1, 0, 1, 0), C (1, 1, 0, 1), D (0, 0, 1, 0) ; sommes des lignes 2, 2, 3, 1, égales aux degrés](img/eul-matrice.svg)

Contrôle sur la ligne C :

$$1 + 1 + 0 + 1 = 3 = \deg(C) \quad ✓$$

## Les puissances de M comptent les chaînes

Calculons le coefficient $(i, j)$ de $M^2 = M \times M$. Par la règle du produit de matrices :

$$\left(M^2\right)_{ij} = \sum_{k} m_{ik} \, m_{kj}$$

Le produit $m_{ik} \, m_{kj}$ vaut 1 seulement si $i$ est relié à $k$ **et** $k$ est relié à $j$, c'est-à-dire si $i \to k \to j$ est une chaîne de longueur 2. La somme compte donc ces chaînes. Plus généralement, le coefficient $(i, j)$ de $M^p$ compte les chaînes de longueur $p$ qui vont de $i$ à $j$.

**Ce que cela représente.** Pour le triangle A, B, C, le dessin 1 montre les chaînes de longueur 2 qui partent de A : deux reviennent à A (par B ou par C), une seule arrive en B (par C). Ce sont exactement les coefficients 2 et 1 de la première ligne de $M^2$ (dessin 2).

![1. Triangle A, B, C : chaînes de longueur 2 issues de A, A-B-A et A-C-A (2 chaînes vers A), A-C-B (1 chaîne vers B). 2. La matrice M² : 2 sur la diagonale, 1 ailleurs](img/eul-puissance.svg)

Les matrices du [fil 2](../fil-2-geometrie-vecteurs/matrices-rotations.md) servaient à tourner des repères ; ici, le même calcul **compte des trajets**.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $N_{\text{impairs}}$ | nombre de sommets de degré impair | 4 zones impaires dans le parc |
| $\iff$ | si et seulement si | la condition d'Euler marche dans les deux sens |
| $M$ | matrice d'adjacence | tableau des travées entre zones |
| $m_{ij}$ | 1 si $i$ et $j$ sont reliés, 0 sinon | 1 s'il existe une travée de A à B |
| $M^p$ | puissance $p$ de $M$ | trajets en $p$ travées |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Sommets, arêtes,<br/>degrés (2nde)"] --> N["Chaînes, cycles,<br/>eulérien (Tle)"]
    M["Matrices<br/>(fil 2, Tle)"] --> N
    N --> E1["Plus court chemin,<br/>Dijkstra (Tle)"]
    N --> E2["Ordonnancement,<br/>PERT (BUT)"]
```

En Seconde, la [formule des degrés](graphes-modeles-relations.md) montrait déjà que le nombre de sommets impairs est pair. Ce cours en fait un outil : 0 ou 2 sommets impairs, et une tournée complète existe. Les [matrices du fil 2](../fil-2-geometrie-vecteurs/matrices-rotations.md) trouvent ici un second métier, le comptage de trajets.

Le maillon suivant pose une autre question : parmi toutes les chaînes d'un point à un autre, laquelle est **la plus courte** ? Chaque arête reçoit alors une longueur ou un coût, et l'algorithme de [Dijkstra](graphes-pondere-dijkstra.md) trouve la réponse. Au BUT, l'[ordonnancement PERT](graphes-ordonnancement-pert.md) cherche au contraire la chaîne la plus longue d'un graphe orienté : elle fixe la durée d'un projet.

# Exemple travaillé

**Inspecter toutes les travées d'un parc machines.** Un magasinier doit passer dans chaque travée d'un parc. Les travées relient le magasin M et les zones A, B, C, D : M–A, M–B, A–B, A–C, B–C et C–D. Peut-il tout parcourir sans repasser dans une travée ? Sinon, combien de travées doit-il refaire au minimum ?

**Étape 1, vérifier la connexité.** Depuis M, on atteint A et B, puis C par A, puis D par C : tous les sommets sont atteignables. Le graphe est connexe.

**Étape 2, compter les degrés.** M touche A et B : degré 2. A touche M, B, C : degré 3. B touche M, A, C : degré 3. C touche A, B, D : degré 3. D touche C : degré 1. On contrôle avec la formule des degrés :

$$2 + 3 + 3 + 3 + 1 = 12 = 2 \times 6 \quad ✓$$

**Étape 3, appliquer la condition d'Euler.** Il y a quatre sommets impairs : A, B, C et D.

$$N_{\text{impairs}} = 4$$

Pas de chaîne eulérienne : le magasinier devra repasser au moins une fois dans une travée.

**Étape 4, choisir les travées à refaire.** Repasser dans une travée revient à la doubler dans le graphe : cela ajoute 1 au degré de ses deux bouts. Pour rendre pairs les quatre sommets impairs, il faut les grouper par deux et doubler une travée entre chaque paire. A et B sont voisins, C et D aussi : on double A–B et C–D. Il faut au moins 2 travées doublées, puisqu'une travée doublée ne corrige que 2 sommets impairs sur 4. Les nouveaux degrés sont tous pairs :

$$M = 2, \quad A = 4, \quad B = 4, \quad C = 4, \quad D = 2$$

**Étape 5, écrire la tournée.** Avec tous les degrés pairs, il existe un cycle qui part du magasin et y revient. On le construit pas à pas : M → A → B → A → C → D → C → B → M. Il emprunte 8 travées : les 6 du parc, plus A–B et C–D une seconde fois.

![1. Le parc : A, B, C, D sont impairs (orange), degrés A 3, B 3, C 3, D 1, M 2. 2. Les travées A-B et C-D doublées en pointillé ; la tournée numérotée de 1 à 8 : M, A, B, A, C, D, C, B, M](img/eul-graphe-ex.svg)

**Sur le graphe.** Le dessin 1 montre les quatre sommets impairs de l'étape 3 en orange. Dans le dessin 2, les deux arcs en pointillé sont les travées doublées de l'étape 4. Les numéros 1 à 8 suivent la tournée de l'étape 5 : chaque trait est emprunté une fois, et les deux travées doublées (2 et 3, puis 5 et 6) deux fois. On revient bien au magasin à l'étape 8.

# Pièges classiques

> **Piège classique** : confondre chaîne eulérienne et chaîne hamiltonienne. Une chaîne eulérienne passe par chaque **arête** une fois ; une chaîne hamiltonienne passe par chaque **sommet** une fois. Dans le triangle A, B, C, la chaîne A → B → C est hamiltonienne mais pas eulérienne (l'arête C–A n'est pas prise). La règle des degrés impairs ne vaut que pour les chaînes eulériennes.

> **Piège n°2** : oublier la connexité. Deux triangles séparés ont six sommets de degré 2, donc aucun sommet impair, et pourtant aucune chaîne ne passe par toutes les arêtes : on ne peut pas sauter d'un triangle à l'autre. On vérifie toujours la connexité **avant** de compter les degrés.

> **Piège n°3** : croire qu'un sommet impair empêche le parcours. Une chaîne A → B → C dans une ligne A–B–C a deux sommets impairs (A et C, degré 1) et elle est eulérienne. Le parcours n'est impossible qu'à partir de 4 sommets impairs. Avec 2, il faut seulement partir de l'un et arriver à l'autre.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Un huitième pont pour Königsberg

On reprend le graphe des sept ponts : A et C sont reliés par deux ponts, B et C aussi, et un pont relie A–D, B–D et C–D.

1. Calculer le degré de chaque rive. La promenade est-elle possible ?
2. La ville construit un huitième pont entre B et D. La promenade devient-elle possible ? D'où partir ?

**Solution**

1. A touche deux ponts vers C et un vers D : degré 3. De même, B a le degré 3. C touche quatre ponts vers A et B et un vers D : degré 5. D touche A, B et C : degré 3. Contrôle :

   $$3 + 3 + 5 + 3 = 14 = 2 \times 7 \quad ✓$$

   Quatre sommets impairs : la promenade est impossible.

2. Le nouveau pont ajoute 1 au degré de B et de D, qui passent à 4. Il reste deux sommets impairs, A (degré 3) et C (degré 5). Contrôle :

   $$3 + 4 + 5 + 4 = 16 = 2 \times 8 \quad ✓$$

   La promenade devient possible : elle part de A et finit en C (ou l'inverse). Par exemple : A → C → A → D → B → C → B → D → C.

![1. Les sept ponts : A degré 3, B degré 3, C degré 5, D degré 3, quatre sommets impairs en orange, promenade impossible. 2. Avec un huitième pont B-D en violet : B et D passent au degré 4, il reste A et C impairs, promenade possible de A à C](img/eul-graphe-ex1.svg)

**Sur le graphe.** Dans le dessin 1, les quatre sommets sont orange : tous impairs, comme calculé à la question 1. Dans le dessin 2, l'arête violette est le huitième pont : B et D deviennent bleus (degré 4, pair). Seuls A et C restent orange, et ce sont le départ et l'arrivée de la promenade. On peut vérifier l'itinéraire de la question 2 en suivant les arêtes : il en prend 8, chacune une fois.

## Exercice 2 — Compter des trajets avec une matrice

On reprend le triangle A–B, B–C, A–C.

1. Écrire sa matrice d'adjacence $M$, puis calculer $M^2$ et $M^3$.
2. Combien y a-t-il de chaînes de longueur 3 de A à B ? Les écrire toutes.

**Solution**

1. Chaque sommet est relié aux deux autres :

   $$M = \begin{pmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{pmatrix}$$

   Le coefficient $(A, A)$ de $M^2$ est le produit de la ligne A par la colonne A :

   $$0 \times 0 + 1 \times 1 + 1 \times 1 = 2$$

   et le coefficient $(A, B)$ est le produit de la ligne A par la colonne B :

   $$0 \times 1 + 1 \times 0 + 1 \times 1 = 1$$

   Par symétrie, on obtient :

   $$M^2 = \begin{pmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}$$

   On calcule ensuite $M^3 = M^2 \times M$. Coefficient $(A, B)$ : ligne A de $M^2$ par colonne B de $M$ :

   $$2 \times 1 + 1 \times 0 + 1 \times 1 = 3$$

   Coefficient $(A, A)$ :

   $$2 \times 0 + 1 \times 1 + 1 \times 1 = 2$$

   $$M^3 = \begin{pmatrix} 2 & 3 & 3 \\ 3 & 2 & 3 \\ 3 & 3 & 2 \end{pmatrix}$$

2. Le coefficient $(A, B)$ de $M^3$ vaut 3 : il y a **3 chaînes** de longueur 3 de A à B. Ce sont A → B → A → B, A → C → A → B et A → B → C → B.

![Trois copies du triangle A, B, C, chacune avec une chaîne de longueur 3 de A à B numérotée 1, 2, 3 : A-B-A-B en bleu, A-C-A-B en violet, A-B-C-B en orange](img/eul-graphe-ex2.svg)

**Sur le graphe.** Chaque triangle montre une des chaînes trouvées, avec ses arêtes numérotées dans l'ordre. Elles arrivent toutes en B après 3 arêtes. On n'en trouve pas d'autre : la deuxième arête doit revenir vers A ou aller vers C, et la troisième doit finir en B. Le calcul de $M^3$ et le dessin donnent bien le même nombre, 3.

## Exercice 3 — Une tournée d'inspection après travaux (exercice pivot : maintenance)

Le parc de l'exemple a été réaménagé : une nouvelle travée relie la zone D au magasin M en faisant le tour par le bas (plan ci-dessous). L'équipe de maintenance veut une tournée qui passe une fois dans chaque travée.

![Plan du parc vu de dessus : magasin M à gauche, zones A et B, zone C, zone D à droite ; travées M-A, M-B, A-B, A-C, B-C, C-D en gris et nouvelle travée D-M en violet qui fait le tour par le bas](img/eul-parc.svg)

1. Calculer les degrés avec la nouvelle travée D–M. La tournée est-elle possible ?
2. Pendant les travaux, la travée A–B est fermée. La tournée devient-elle possible ? D'où partir, où arriver ?
3. Donner une tournée qui convient.

**Solution**

1. Avec D–M, M touche A, B et D : degré 3. A, B et C gardent le degré 3. D touche C et M : degré 2. Contrôle :

   $$3 + 3 + 3 + 3 + 2 = 14 = 2 \times 7 \quad ✓$$

   Quatre sommets impairs (M, A, B, C) : la tournée sans répétition est impossible. La nouvelle travée a rendu D pair mais a rendu M impair.

2. Sans A–B, A et B perdent chacun une arête et passent au degré 2. Les degrés deviennent M = 3, A = 2, B = 2, C = 3, D = 2. Contrôle :

   $$3 + 2 + 2 + 3 + 2 = 12 = 2 \times 6 \quad ✓$$

   Il reste deux sommets impairs, M et C, et le graphe est toujours connexe : la tournée est possible, du magasin M vers la zone C.

3. On part de M et on avance en évitant de s'enfermer : M → A → C → D → M → B → C. Les 6 travées ouvertes sont prises chacune une fois.

![1. Avec la travée D-M : M, A, B, C de degré 3 en orange, D de degré 2, quatre impairs, tournée impossible. 2. Sans la travée A-B (pointillé rouge) : M et C de degré 3, A, B, D de degré 2 ; tournée numérotée M, A, C, D, M, B, C](img/eul-graphe-ex3.svg)

**Sur le graphe.** Le dessin 1 reprend la question 1 : quatre sommets orange, donc impairs. Dans le dessin 2, la travée A–B fermée est en pointillé rouge ; il ne reste que deux sommets orange, M et C, le départ et l'arrivée. Les numéros 1 à 6 suivent la tournée de la question 3 : chaque travée ouverte porte un seul numéro, et la tournée finit bien en C. Leçon pour la maintenance : chaque modification du réseau change les degrés, il faut refaire le bilan à chaque fois.

# Ce qu'il faut retenir

- Une chaîne est un trajet le long des arêtes ; un cycle revient au départ ; un graphe connexe permet d'aller partout.
- Une chaîne eulérienne prend chaque arête une fois ; elle existe si le graphe est connexe avec 0 ou 2 sommets impairs.
  - $\boldsymbol{N_{\text{impairs}} \in \{0 \,;\, 2\}}$
- Avec 2 sommets impairs, ils sont le départ et l'arrivée ; avec 0, la tournée revient au départ.
- Pour une tournée impossible, on double des arêtes entre sommets impairs voisins, deux par deux.
- La matrice d'adjacence range le graphe ; ses puissances comptent les chaînes.
  - $\boldsymbol{\left(M^p\right)_{ij} = \text{nombre de chaînes de longueur } p \text{ de } i \text{ à } j}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Savoir si on peut aller partout | chercher une chaîne entre chaque couple (connexité) | Ce que la notion représente |
| Savoir si un parcours complet existe | connexe et 0 ou 2 sommets impairs | Les formules |
| Choisir le départ et l'arrivée | les 2 sommets impairs | Exercice 3 |
| Rendre une tournée possible | doubler une arête entre deux sommets impairs | Exemple travaillé |
| Ranger un graphe pour l'ordinateur | matrice d'adjacence $M$ | Les formules |
| Compter les trajets de longueur $p$ | coefficient de $M^p$ | Exercice 2 |

# Ressources et liens

- [Vidéos : les ponts de Königsberg et les graphes eulériens (YouTube)](https://www.youtube.com/results?search_query=ponts+de+K%C3%B6nigsberg+graphe+eul%C3%A9rien)
- [Vidéos : chaîne eulérienne, théorème d'Euler, terminale maths expertes (YouTube)](https://www.youtube.com/results?search_query=cha%C3%AEne+eul%C3%A9rienne+th%C3%A9or%C3%A8me+euler+maths+expertes)
- [Vidéos : matrice d'adjacence et nombre de chemins (YouTube)](https://www.youtube.com/results?search_query=matrice+d%27adjacence+nombre+de+chemins+puissance)
- [Yvan Monka, les graphes (PDF)](https://www.maths-et-tiques.fr/telech/GraphesTESL1.pdf)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
