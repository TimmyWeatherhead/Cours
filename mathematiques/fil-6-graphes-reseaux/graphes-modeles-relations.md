---
titre: Modéliser des relations avec des graphes : sommets, arêtes, degrés
niveau: debutant
classe: Seconde
tags: [seconde, graphes, sommets, arêtes, degrés, modélisation]
ordre: 1
resume: Un graphe remplace de longues phrases par des points et des traits. En comptant les traits qui touchent chaque point, on repère l'élément central d'un atelier ou d'un montage, et on vérifie un comptage en deux secondes.
---

> **Fil rouge 6 (graphes & réseaux)** · **Point de départ du fil** · voisin de [algorithmique et boucles](../fil-5-algorithmique/algorithmique-boucles.md) (fil 5) · **Sert à** : [chaînes, cycles et parcours eulériens](graphes-chaines-cycles-euler.md) (Tle), [plus court chemin, Dijkstra](graphes-pondere-dijkstra.md) (Tle), [ordonnancement, PERT](graphes-ordonnancement-pert.md) (BUT)

# Ce que la notion représente

## Des points et des traits à la place des phrases

« Le poste 1 envoie des pièces au poste 2 et au poste 3, le poste 2 échange avec le poste 3, le poste 3 alimente le magasin, le poste 5 travaille seul. » Cette phrase est exacte, mais il faut la relire trois fois pour voir qui dépend de qui.

Un **graphe** dit la même chose en un dessin. Chaque **objet** devient un **point**, qu'on appelle un **sommet**. Chaque **relation** entre deux objets devient un **trait** qui les relie, qu'on appelle une **arête**. D'un coup d'œil, on voit qui est relié à qui, qui est central et qui est isolé.

```mermaid
flowchart TB
    S["Objets du système<br/>(postes, pièces)"] --> V["Sommets<br/>(points)"]
    R["Relations entre objets<br/>(passages, contacts)"] --> A["Arêtes<br/>(traits)"]
    V --> G["Graphe"]
    A --> G
    G --> D["Degrés : qui est<br/>central, qui est isolé"]
```

## Seules comptent les liaisons

Un graphe n'est pas un plan à l'échelle. Dans le dessin 1 ci-dessous, les postes sont placés comme dans l'atelier. Dans le dessin 2, on les a déplacés librement : P3 est en haut, le magasin M est à droite. C'est pourtant **le même graphe**, parce que les liaisons sont les mêmes : P1–P2, P1–P3, P2–P3 et P3–M.

![1. Plan de l'atelier : postes 1, 2, 3, magasin et poste 5, avec les passages P1-P2, P1-P3, P2-P3, P3-magasin. 2. Le même graphe redessiné : P3 en haut, M à droite, P5 isolé de degré 0](img/rel-atelier.svg)

On déplace les sommets pour rendre le dessin **lisible** (moins de croisements), jamais pour changer le sens. Un plan de métro fonctionne ainsi : les distances y sont fausses, mais les correspondances sont exactes.

## Le degré : combien de liaisons touchent un sommet

Le **degré** d'un sommet est le nombre d'arêtes qui le touchent. Dans le dessin 2, P3 a le degré 3 (P1, P2, M), P1 et P2 ont le degré 2, M le degré 1, et P5 le degré 0 : c'est un **sommet isolé**.

Le degré mesure l'importance d'un sommet dans le système. Un poste de degré élevé échange avec beaucoup d'autres : s'il s'arrête, beaucoup de flux s'arrêtent avec lui. Un sommet de degré 1 ne tient au reste que par un seul lien : ce lien est fragile.

## Le vocabulaire

| Terme | Définition | Exemple à l'atelier |
|---|---|---|
| sommet | un objet du système | un poste, une machine, une pièce |
| arête | une liaison entre deux sommets | un passage, un flux de pièces, un contact |
| degré d'un sommet | nombre d'arêtes qui le touchent | nombre de postes voisins |
| sommet isolé | sommet de degré 0 | le poste 5, relié à personne |
| graphe complet | tous les sommets reliés deux à deux | chaque poste communique avec chaque autre |

> **À retenir** : un graphe, ce sont des sommets et des arêtes, rien d'autre. La position des points sur la feuille n'a aucun sens ; seule la liste des liaisons définit le graphe.

# Les formules

## La formule des degrés

Additionnons les degrés de tous les sommets. Chaque arête a **deux bouts**, et chaque bout est posé sur un sommet : une arête ajoute donc 1 au degré de chacun de ses deux sommets, soit 2 à la somme. D'où :

$$\sum_{\text{sommets}} \deg(v) = 2 \times \text{nombre d'arêtes}$$

Le symbole $\sum$ (« somme ») veut dire qu'on additionne $\deg(v)$ pour tous les sommets $v$ du graphe.

**Ce que cela représente.** Dans le dessin 1, chaque point orange est un bout d'arête. Compter les degrés, c'est compter les points orange sommet par sommet ; compter les arêtes, c'est compter les traits. Il y a toujours deux fois plus de points orange que de traits.

![1. Graphe A, B, C, D, E à 6 arêtes, chaque bout d'arête marqué d'un point orange : 12 bouts. 2. Tableau : deg(A) = 2, deg(B) = 3, deg(C) = 3, deg(D) = 3, deg(E) = 1, somme 12 = 2 × 6 arêtes](img/rel-degres.svg)

Le calcul du dessin 2 :

$$2 + 3 + 3 + 3 + 1 = 12$$

$$2 \times 6 = 12 \quad ✓$$

Cette formule sert surtout de **contrôle** : si la somme des degrés ne vaut pas le double du nombre d'arêtes, on s'est trompé en comptant.

## Le nombre de sommets de degré impair est pair

La somme des degrés vaut $2 \times$ (nombre d'arêtes) : c'est un nombre **pair**. Or une somme de nombres est paire seulement si elle contient un nombre pair de termes impairs. Donc :

$$\text{nombre de sommets de degré impair} = \text{nombre pair}$$

**Ce que cela représente.** Dans le dessin 1 ci-dessous, ajouter l'arête orange U–V fait passer U de 2 à 3 (il devient impair) et V de 1 à 2 (il devient pair) : une arête change toujours la parité de **deux** sommets à la fois, et le nombre de sommets impairs reste pair. Le dessin 2 montre la conséquence : aucun graphe ne peut avoir les degrés 1, 2, 2, 2, car leur somme 7 est impaire.

![1. Graphe U, V, W, X : l'arête orange U-V fait passer U de 2 à 3 et V de 1 à 2. 2. Degrés 1, 2, 2, 2 : somme 7 impaire, aucun graphe possible](img/rel-impairs.svg)

Cette remarque prépare le cours suivant : on verra qu'un parcours qui emprunte toutes les arêtes une seule fois dépend justement du nombre de sommets de degré impair (0 ou 2).

## Le nombre d'arêtes d'un graphe complet

Dans un graphe complet à $n$ sommets, chaque sommet est relié aux $n - 1$ autres : il a le degré $n - 1$. La somme des degrés vaut donc $n(n - 1)$, et la formule des degrés donne le nombre d'arêtes :

$$\text{arêtes} = \frac{n(n-1)}{2}$$

On divise par 2 parce que l'arête P1–P2 a été comptée deux fois : une fois depuis P1, une fois depuis P2.

**Ce que cela représente.** Le dessin montre les graphes complets à 3, 4, 5 et 6 sommets. Le nombre d'arêtes grimpe vite : 3, 6, 10, 15. Chaque nouveau sommet apporte autant d'arêtes qu'il y avait déjà de sommets.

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
    P["Compter, dénombrer<br/>(collège)"] --> N["Sommets, arêtes,<br/>degrés (2nde)"]
    N --> E1["Chaînes, cycles,<br/>eulérien (Tle)"]
    N --> E2["Plus court chemin,<br/>Dijkstra (Tle)"]
    E2 --> E3["Ordonnancement,<br/>PERT (BUT)"]
    F5["Fil 5 :<br/>algorithmique"] --> E2
```

Ce cours est le point de départ du fil 6. Il ne demande que de savoir compter, mais il change la façon de regarder un système : on ne décrit plus les objets un par un, on dessine **leurs relations**. Le [fil 5](../fil-5-algorithmique/algorithmique-boucles.md) fait tourner des calculs sur des nombres ; le fil 6 raisonne sur des liaisons. Les deux se rejoignent quand un algorithme parcourt un graphe.

En Terminale, les [chaînes et cycles](graphes-chaines-cycles-euler.md) suivent les arêtes les unes après les autres : le nombre de sommets de degré impair dira si une tournée de contrôle peut passer partout sans repasser. Le [plus court chemin](graphes-pondere-dijkstra.md) ajoute une longueur à chaque arête. Au BUT, l'[ordonnancement PERT](graphes-ordonnancement-pert.md) oriente les arêtes pour planifier des tâches.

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

**Sur le graphe.** Les degrés écrits sous chaque sommet sont ceux de l'étape 2 : leur somme 12 vaut bien 2 × 6 arêtes. L'arête orange D–E est la seule à toucher E, d'où son degré 1. Le dessin montre ce que la liste des échanges cachait : D est le poste à surveiller en priorité, car sa panne isole E. Le degré seul ne suffit pas à le voir (B, C et D ont le même) : il faut regarder **où** passent les liaisons.

# Pièges classiques

> **Piège classique** : oublier une arête en comptant un degré. Dans l'exemple, compter « B touche A et D » donne 2 au lieu de 3, et la somme des degrés tombe à 11, un nombre impair : c'est forcément faux. Méthode sûre : pointer chaque arête au crayon, la cocher, et vérifier la somme avec la formule des degrés.

> **Piège n°2** : croire que la position des sommets a un sens. Dans le dessin de l'atelier, P3 est au centre ; dans le graphe redessiné, il est en haut à gauche. Ce n'est pas lui qui a changé, c'est le dessin. Deux graphes sont identiques quand leurs **listes de liaisons** sont identiques, même si les dessins ne se ressemblent pas.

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

2. On part du sommet de plus haut degré. V5 doit avoir 4 voisins : on le relie à V1, V2, V3 et V4. V1 a alors son degré 1. V4 doit avoir le degré 3 : il lui manque 2 liaisons, on le relie à V2 et V3, qui atteignent chacun le degré 2. On a tracé 4 + 2 = 6 arêtes ✓.

3. La somme vaudrait $1 + 2 + 2 + 2 = 7$, un nombre impair. Or la somme des degrés est toujours paire (le double du nombre d'arêtes). Un tel graphe **n'existe pas**.

![1. Graphe à 5 sommets : V5 relié à V1, V2, V3, V4 (arêtes violettes), V4 relié à V2 et V3 (arêtes bleues) ; degrés 1, 2, 2, 3, 4. 2. Le compte : 1 + 2 + 2 + 3 + 4 = 12, arêtes = 12 / 2 = 6](img/rel-graphe-ex1.svg)

**Sur le graphe.** On retrouve les degrés demandés en comptant les traits qui touchent chaque point : 4 pour V5, 3 pour V4 (V5, V2, V3), 2 pour V2 et V3, 1 pour V1. Les 4 arêtes violettes et les 2 bleues font bien les 6 arêtes calculées à la question 1.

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

![Six postes P1 à P6 reliés deux à deux par 15 arêtes violettes ; un septième poste P7 relié aux six par 6 arêtes orange en pointillé, total 21](img/rel-graphe-ex2.svg)

**Sur le graphe.** Chaque sommet de l'hexagone a 5 traits violets : la somme des degrés vaut $6 \times 5 = 30$, soit 15 arêtes. Le poste P7 apporte 6 traits orange, un vers chaque poste. On voit pourquoi le nombre de liaisons grimpe si vite : chaque nouveau poste en ajoute autant qu'il y a déjà de postes.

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

3. L'arbre S2 a le plus grand degré (3) : c'est la **pièce pivot**. Si on le retire, la poulie S4 n'est plus reliée à rien : elle ne tient que par l'arbre. La gamme de montage s'organise donc autour de l'arbre : on monte roulements et joint sur lui, puis on l'insère dans le carter, et on finit par la poulie.

4. En partant du carter, on peut rejoindre l'arbre par deux chemins : par les roulements, ou par le joint. Les deux chemins doivent « tomber juste » au même endroit : les cotes du carter, des roulements, du joint et de l'arbre doivent être compatibles. C'est une **chaîne de cotes** fermée, étudiée dans le fil 7.

![1. Graphe des liaisons : S1 carter, S3 roulements, S2 arbre, S5 joint forment un cycle en pointillé orange ; S4 poulie est reliée seulement à S2. 2. Degrés : 2, 3, 2, 1, 2, somme 10 = 2 × 5 liaisons](img/rel-graphe-ex3.svg)

**Sur le graphe.** Les cinq arêtes sont les cinq contacts de la coupe. La somme des degrés lue dans le tableau, 10, vaut bien 2 × 5. Le cycle orange est la boucle de la question 4 : deux chemins mènent du carter à l'arbre. L'arête noire S2–S4 est la seule à toucher la poulie (degré 1) : on voit que retirer S2 isolerait S4, comme dit à la question 3.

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

# Ressources et liens

- [Vidéos : introduction aux graphes, sommets, arêtes et degrés (YouTube)](https://www.youtube.com/results?search_query=graphe+sommet+ar%C3%AAte+degr%C3%A9+cours)
- [Vidéos : la formule des degrés, lemme des poignées de main (YouTube)](https://www.youtube.com/results?search_query=lemme+des+poign%C3%A9es+de+main+graphe)
- [Vidéos : graphe complet et nombre d'arêtes (YouTube)](https://www.youtube.com/results?search_query=graphe+complet+nombre+d%27ar%C3%AAtes)
- [D. Müller, Introduction à la théorie des graphes (PDF)](https://www.apprendre-en-ligne.net/graphes/graphes.pdf)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
