---
titre: Arbres couvrants, coloration, couplages : les graphes au service de l'usine
niveau: avance
classe: BAC+2
tags: [but-gmp, graphes, arbre couvrant, Kruskal, coloration, couplage, affectation]
ordre: 5
resume: Trois questions d'usine, trois outils de graphes. Relier tous les postes au moindre coût (arbre couvrant, Kruskal), placer des essais incompatibles dans le moins de créneaux possible (coloration), affecter chaque opérateur à une machine qu'il sait conduire (couplage).
---

> **Fil rouge 6 (graphes & réseaux)** · **Vient de** : [ordonnancement, PERT](graphes-ordonnancement-pert.md) · [plus court chemin, Dijkstra](graphes-pondere-dijkstra.md) · **Sert à** : [programmation linéaire](programmation-lineaire.md) (BUT), conception de réseaux d'atelier, planification des ressources, affectation

# Ce que la notion représente

## Trois questions d'usine

Dans un atelier, on se pose souvent l'une de ces trois questions :

- **Câbler** : comment relier tous les postes au réseau électrique ou à l'air comprimé, en payant le moins de liaisons possible ?
- **Planifier sans conflit** : certains essais ne peuvent pas avoir lieu en même temps (même banc, même opérateur). Combien de créneaux faut-il au minimum ?
- **Affecter** : chaque opérateur sait conduire certaines machines. Peut-on donner une machine à chacun, sans qu'une machine ait deux opérateurs ?

Les trois se dessinent par un graphe, et chacune a son outil : l'**arbre couvrant**, la **coloration** et le **couplage**. Les trois suivent la même idée que Dijkstra : ne pas essayer toutes les combinaisons (il y en a vite des millions), mais suivre une méthode qui garantit une bonne réponse.

```mermaid
flowchart TB
    Q1["Câbler tous les postes<br/>au moindre coût"] --> O1["Arbre couvrant<br/>minimal (Kruskal)"]
    Q2["Essais<br/>incompatibles"] --> O2["Coloration<br/>(Welsh-Powell)"]
    Q3["Opérateurs<br/>et machines"] --> O3["Couplage<br/>maximum"]
```

## Un arbre : relier sans rien payer deux fois

Un **arbre** est un graphe connexe sans cycle. Connexe, parce que tous les postes doivent être reliés ; sans cycle, parce qu'un cycle veut dire que deux postes sont reliés par deux chemins : une des liaisons est en trop. Un **arbre couvrant** d'un graphe est un arbre qui passe par tous ses sommets en n'utilisant que ses arêtes. Parmi tous les arbres couvrants, on cherche celui dont la somme des poids est la plus petite : l'**arbre couvrant minimal**.

## Colorer : séparer ce qui ne va pas ensemble

On dessine un sommet par essai et une arête entre deux essais incompatibles. **Colorer** le graphe, c'est donner une couleur à chaque sommet de façon que deux sommets reliés n'aient jamais la même couleur. Une couleur est un créneau : tous les essais d'une même couleur peuvent avoir lieu ensemble. Le plus petit nombre de couleurs possible s'appelle le **nombre chromatique** $\chi(G)$ (la lettre grecque « khi »).

## Coupler : chacun sa machine

On dessine les opérateurs d'un côté, les machines de l'autre, et une arête quand un opérateur sait conduire une machine. Un **couplage** est un choix d'arêtes qui n'ont aucun sommet en commun : chaque opérateur a au plus une machine, chaque machine au plus un opérateur. On cherche le **couplage maximum**, celui qui a le plus d'arêtes.

| Terme | Définition | À l'atelier |
|---|---|---|
| arbre | graphe connexe sans cycle | réseau de câbles sans liaison en double |
| arbre couvrant minimal | arbre qui relie tous les sommets au poids total minimal | alimentation de tous les postes au moindre coût |
| coloration | une couleur par sommet, deux voisins jamais de même couleur | un créneau par essai, sans conflit |
| nombre chromatique $\chi$ | nombre minimal de couleurs | nombre minimal de créneaux |
| couplage | arêtes sans sommet commun | affectations opérateur-machine |

> **À retenir** : pour câbler au moindre coût, on cherche un arbre couvrant minimal (Kruskal) ; pour séparer des ressources incompatibles, on colore le graphe ; pour affecter sans conflit, on cherche un couplage maximum. Les trois remplacent l'essai de toutes les combinaisons par une méthode pas à pas.

# Les formules

## Un arbre à n sommets a n − 1 arêtes

Partons de $n$ postes isolés : il y a $n$ morceaux. Chaque arête qui ne crée pas de cycle relie deux morceaux différents et diminue leur nombre de 1. Pour arriver à un seul morceau, il faut donc exactement :

$$\text{arêtes d'un arbre} = n - 1$$

Une arête de plus relierait deux sommets déjà reliés : elle créerait un cycle. Une arête de moins laisserait deux morceaux.

**Ce que cela représente.** Le dessin 1 montre un arbre à 6 sommets et 5 arêtes. Dans le dessin 2, l'arête 4–6 ajoutée relie deux sommets déjà reliés par 4–3–5–6 : elle ferme le cycle orange. Dans le dessin 3, l'arête 3–5 retirée coupe l'arbre : {5, 6} n'est plus relié au reste.

![1. Un arbre à 6 sommets et 5 arêtes. 2. L'arête 4-6 ajoutée crée le cycle 3, 4, 6, 5 en orange. 3. L'arête 3-5 retirée isole les sommets 5 et 6](img/arb-arbre.svg)

## L'algorithme de Kruskal

Pour trouver l'arbre couvrant minimal, Joseph Kruskal (1956) propose une règle très simple :

1. trier les arêtes par poids croissant ;
2. les prendre dans cet ordre, et garder chaque arête qui **ne crée pas de cycle** avec celles déjà gardées ;
3. s'arrêter dès qu'on a $n - 1$ arêtes.

On peut montrer que l'arbre obtenu a le plus petit coût total possible : prendre à chaque étape la liaison la moins chère qui reste utile ne conduit jamais à une impasse.

**Ce que cela représente.** Le dessin déroule Kruskal sur 5 postes. À chaque étape, l'arête ajoutée est violette. À l'étape 3, l'arête A–B (4) relierait A et B, déjà reliés par A–C–B : elle est refusée (rouge). À l'étape 4, on a 4 arêtes pour 5 sommets : c'est fini.

![Kruskal en 4 étapes : 1. B-C (2) ajoutée ; 2. A-C et D-E (3) ajoutées ; 3. A-B (4) refusée car elle fermerait le cycle A, B, C ; 4. C-E (4) ajoutée, 4 arêtes, fin](img/arb-kruskal.svg)

## Les bornes du nombre chromatique

Deux encadrements permettent de savoir si une coloration est bonne. Si le graphe contient $k$ sommets tous reliés deux à deux (une **clique** de taille $k$), ils doivent avoir $k$ couleurs différentes. Et un sommet a au plus $\Delta$ voisins, où $\Delta$ est le plus grand degré du graphe : ses voisins utilisent au plus $\Delta$ couleurs, il en reste toujours une pour lui si on en a $\Delta + 1$. D'où :

$$k_{\text{clique}} \le \chi(G) \le \Delta + 1$$

**Ce que cela représente.** Dans le dessin 1, les trois essais E1, E2, E3 sont deux à deux incompatibles (un triangle, clique de taille 3) : il faut au moins 3 créneaux. Dans le dessin 2, le sommet V a 3 voisins : même s'ils prennent 3 couleurs différentes, une quatrième reste libre pour V.

![1. Triangle E1, E2, E3 : trois couleurs obligatoires. 2. Un sommet V de degré 3 : ses trois voisins prennent au plus trois couleurs, une quatrième reste libre](img/arb-coloration.svg)

La méthode de **Welsh et Powell** (1967) colore vite : on trie les sommets par degré décroissant ; on donne la couleur 1 au premier, puis à chaque sommet suivant qui n'est relié à aucun sommet déjà de couleur 1 ; on recommence avec la couleur 2 sur ceux qui restent, et ainsi de suite. Elle donne une bonne coloration, mais pas toujours la meilleure.

## Agrandir un couplage : la chaîne alternée

Un couplage semble parfois bloqué : un opérateur reste sans machine alors que toutes les machines qu'il sait conduire sont prises. On cherche alors une **chaîne alternée** : elle part d'un sommet libre, alterne arêtes hors couplage et arêtes du couplage, et finit sur un autre sommet libre. En **inversant** toutes ses arêtes (celles du couplage en sortent, les autres y entrent), on gagne une affectation :

$$|C'| = |C| + 1$$

où $|C|$ est le nombre d'arêtes du couplage. Le mathématicien Claude Berge a montré en 1957 qu'un couplage est maximum exactement quand il n'existe plus de chaîne alternée.

**Ce que cela représente.** Dans le dessin 1, seule l'arête y1–x1 est dans le couplage ; x0 et y2 sont libres. La chaîne x0 → y1 → x1 → y2 alterne hors couplage, dans le couplage, hors couplage. Dans le dessin 2, on l'a inversée : x0–y1 et x1–y2 entrent, y1–x1 sort. On passe de 1 à 2 arêtes.

![1. Chaîne x0, y1, x1, y2 : seule l'arête y1-x1 est dans le couplage, x0 et y2 sont libres. 2. Après inversion, x0-y1 et x1-y2 sont dans le couplage : 2 arêtes au lieu de 1](img/arb-couplage.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $n$ | nombre de sommets | 5 postes à alimenter |
| $n - 1$ | arêtes d'un arbre | 4 liaisons électriques |
| $\chi(G)$ | nombre chromatique | 3 créneaux d'essai |
| $k_{\text{clique}}$ | taille d'un groupe tout relié | 3 essais deux à deux incompatibles |
| $\Delta$ | plus grand degré | l'essai qui gêne le plus d'autres |
| $\lvert C \rvert$ | taille du couplage | nombre d'opérateurs affectés |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    D["Dijkstra :<br/>plus court (Tle)"] --> N["Arbres, coloration,<br/>couplages (BUT)"]
    P["PERT :<br/>ordonner (BUT)"] --> N
    B["Fil 5 : tri,<br/>boucles"] --> N
    N --> L["Programmation<br/>linéaire (BUT)"]
```

Kruskal ressemble à [Dijkstra](graphes-pondere-dijkstra.md) : il prend à chaque tour l'arête la moins chère qui reste utile. On appelle ces méthodes **gloutonnes** : elles font à chaque étape le meilleur choix du moment. Elle marche pour Kruskal ; pour la coloration et le couplage, un choix glouton peut bloquer, d'où les vérifications par les bornes et les chaînes alternées. Toutes reposent sur le tri et la boucle du [fil 5](../fil-5-algorithmique/algorithmique-boucles.md). L'[ordonnancement PERT](graphes-ordonnancement-pert.md) disait quand faire les tâches ; la coloration dit lesquelles peuvent être faites ensemble.

L'affectation des opérateurs mène à une question plus générale : répartir des ressources limitées (heures machine, matière, personnel) pour gagner le plus ou dépenser le moins. C'est la [programmation linéaire](programmation-lineaire.md), le maillon suivant, qui résout aussi les problèmes d'affectation avec des coûts.

# Exemple travaillé

**Alimenter 5 postes en électricité au moindre coût.** Les liaisons possibles entre les postes A, B, C, D, E et leurs coûts (en k€) sont : A–B = 4, A–C = 3, B–C = 2, B–D = 5, C–D = 6, C–E = 4, D–E = 3. Quel réseau construire ?

**Étape 1, trier les liaisons.** Par coût croissant : B–C (2), A–C (3), D–E (3), A–B (4), C–E (4), B–D (5), C–D (6).

**Étape 2, ajouter sans cycle.**

1. B–C (2) : B et C ne sont pas reliés, on la garde.
2. A–C (3) : A est isolé, on la garde.
3. D–E (3) : D et E sont isolés, on la garde.
4. A–B (4) : A et B sont déjà reliés par A–C–B. Elle fermerait un cycle : on la refuse.
5. C–E (4) : elle relie le morceau {A, B, C} au morceau {D, E}, on la garde.

On a 4 arêtes pour 5 postes, soit $5 - 1 = 4$ : on s'arrête. B–D et C–D ne sont même pas examinées.

**Étape 3, calculer le coût.**

$$2 + 3 + 3 + 4 = 12 \text{ k€}$$

**Étape 4, vérifier.** Le réseau a 4 arêtes = 5 − 1 ✓. Il est connexe : de A on atteint C, puis B et E, puis D ✓. Il n'a pas de cycle ✓. La liaison la plus chère, C–D (6 k€), est inutile : D est alimenté par E.

![1. Le réseau retenu en vert : B-C 2, A-C 3, D-E 3, C-E 4 ; A-B refusée en rouge pointillé ; B-D et C-D en gris. 2. Le tri des liaisons avec leur sort, total 2 + 3 + 3 + 4 = 12 k€](img/arb-graphe-ex.svg)

**Sur le graphe.** Les arêtes vertes sont les 4 liaisons gardées à l'étape 2, et leurs poids 2, 3, 3, 4 donnent les 12 k€ de l'étape 3. L'arête rouge en pointillé est A–B, refusée parce qu'elle fermerait le triangle A, B, C. Les arêtes grises B–D et C–D n'ont pas servi. On voit que tous les sommets sont touchés par une arête verte et qu'aucun cycle vert n'existe.

# Pièges classiques

> **Piège classique** : garder une arête qui crée un cycle. Dans l'exemple, garder A–B (4) en plus donnerait 5 arêtes et un coût de 16 k€ : on paie deux fois la liaison entre A, B et C. Avant de garder une arête, on vérifie que ses deux bouts ne sont pas déjà dans le même morceau.

> **Piège n°2** : croire que Welsh-Powell donne toujours le minimum. C'est une méthode rapide, pas une garantie. Sur un graphe en forme de « couronne » (deux rangées de sommets reliés en zigzag), un ordre malheureux peut donner 3 couleurs alors que 2 suffisent. On contrôle avec la borne de la clique : si l'on a trouvé autant de couleurs que la plus grande clique, on ne peut pas faire mieux.

> **Piège n°3** : s'arrêter quand l'affectation gloutonne bloque. Donner F à O1 et T à O2 laisse O3 sans machine, mais ce n'est pas le maximum. Une chaîne alternée (exercice 3) réaffecte O1 sur une autre machine et libère F pour O3. Un couplage n'est maximum que lorsqu'il n'y a plus de chaîne alternée.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Planifier des essais sur un banc

Cinq essais E1 à E5 doivent passer sur des bancs. Certains ne peuvent pas avoir lieu en même temps : E1–E2, E1–E3, E2–E3, E3–E4 et E4–E5.

1. Colorer le graphe des incompatibilités avec Welsh-Powell.
2. Combien de créneaux faut-il ? Est-ce le minimum ?

**Solution**

1. Les degrés sont E1 = 2, E2 = 2, E3 = 3, E4 = 2, E5 = 1. On trie par degré décroissant : E3, E1, E2, E4, E5.

   - Couleur 1 : E3 ; E1, E2 et E4 sont reliés à E3, on les saute ; E5 ne l'est pas : {E3, E5}.
   - Couleur 2 : E1 ; E2 est relié à E1, on le saute ; E4 ne l'est pas : {E1, E4}.
   - Couleur 3 : E2.

2. Il faut 3 créneaux. C'est le minimum : E1, E2, E3 forment un triangle, une clique de taille 3. La borne donne :

   $$3 \le \chi(G) \le \Delta + 1 = 4$$

   et on a trouvé 3 couleurs : on ne peut pas faire mieux.

![1. Graphe des incompatibilités : E1, E2, E3 en triangle, E3-E4, E4-E5 ; E3 et E5 en bleu, E1 et E4 en orange, E2 en vert. 2. Les créneaux : créneau 1 E3 et E5, créneau 2 E1 et E4, créneau 3 E2](img/arb-graphe-ex1.svg)

**Sur le graphe.** Chaque arête relie deux sommets de couleurs différentes : la coloration est correcte. Les trois couleurs du triangle E1, E2, E3 sont forcées, ce qui confirme le minimum de la question 2. E5 partage le créneau de E3, et E4 celui de E1, parce qu'ils ne sont pas reliés.

## Exercice 2 — Le prix d'une zone interdite

On reprend l'exemple, mais la liaison C–E est interdite : elle traverserait une zone de stockage.

1. Refaire Kruskal sans C–E.
2. Combien coûte cette contrainte ?

**Solution**

1. Liste triée sans C–E : B–C (2), A–C (3), D–E (3), A–B (4), B–D (5), C–D (6). On garde B–C, A–C, D–E ; A–B ferme le cycle A, B, C, on la refuse ; B–D relie {A, B, C} à {D, E}, on la garde. On a 4 arêtes : fini.

   $$2 + 3 + 3 + 5 = 13 \text{ k€}$$

2. La contrainte coûte :

   $$13 - 12 = 1 \text{ k€}$$

   B–D (5) remplace C–E (4). Le graphe chiffre le prix d'une contrainte d'implantation en quelques minutes.

![1. Réseau sans C-E (rouge pointillé, interdite) : B-C 2, A-C 3, D-E 3, B-D 5 en vert ; A-B refusée. 2. 12 k€ sans contrainte, 13 k€ avec : la zone coûte 1 k€](img/arb-graphe-ex2.svg)

**Sur le graphe.** La liaison C–E est en pointillé rouge : elle n'existe plus. Le réseau vert passe maintenant par B–D pour atteindre D et E, et la somme des poids verts, 2 + 3 + 3 + 5, fait 13. On compare avec le dessin de l'exemple : seule une arête a changé, celle qui reliait les deux morceaux.

## Exercice 3 — Affecter les opérateurs d'un îlot (exercice pivot : organisation de production)

Un îlot d'usinage a trois machines : une fraiseuse F, un tour T et un centre multi-axes M. Trois opérateurs sont présents : O1 (fraiseur) sait conduire F et M ; O2 (tourneur) sait conduire T et M ; O3 (polyvalent) sait conduire F et T.

![L'îlot d'usinage : fraiseuse F, tour T, centre multi-axes M ; O1 fraiseur sait conduire F et M, O2 tourneur T et M, O3 polyvalent F et T](img/arb-atelier.svg)

1. Dessiner le graphe opérateurs-machines.
2. Le chef d'équipe affecte d'abord O1 à F et O2 à T. Que se passe-t-il pour O3 ?
3. Trouver une chaîne alternée et en déduire une affectation des trois opérateurs.

**Solution**

1. Six arêtes : O1–F, O1–M, O2–T, O2–M, O3–F, O3–T. Chaque opérateur a le degré 2.

2. F et T sont prises, et O3 ne sait conduire que F et T : il reste sans machine. Le couplage a 2 arêtes, alors que M est libre.

3. On part de O3 (libre). Il est relié à F (hors couplage) ; F est affectée à O1 (dans le couplage) ; O1 est relié à M (hors couplage), et M est libre. La chaîne O3 → F → O1 → M est alternée. On l'inverse : O1–F sort, O3–F et O1–M entrent. Le nouveau couplage est O1 → M, O2 → T, O3 → F :

   $$|C'| = 2 + 1 = 3$$

   Les trois opérateurs travaillent, aucune machine n'en a deux. C'est le maximum, car il n'y a que 3 machines.

![1. Couplage glouton : O1-F et O2-T en orange, O3 bloqué en rouge ; chaîne alternée O3, F, O1, M en bleu pointillé. 2. Après inversion : O1-M, O2-T, O3-F en orange, trois affectations](img/arb-graphe-ex3.svg)

**Sur le graphe.** Dans le dessin 1, les arêtes orange sont l'affectation de la question 2, et O3 est en rouge : aucune de ses arêtes ne mène à une machine libre. La chaîne bleue en pointillé part de O3, passe par F et O1, et arrive à M. Dans le dessin 2, on a inversé cette chaîne : trois arêtes orange sans sommet commun. C'est la polyvalence de O1 (il sait conduire M) qui débloque l'îlot : le graphe montre où une formation rapporte le plus.

# Ce qu'il faut retenir

- Un arbre est connexe et sans cycle ; un arbre à $n$ sommets a $n - 1$ arêtes.
  - $\boldsymbol{\text{arêtes} = n - 1}$
- Kruskal trie les arêtes par poids croissant et garde chacune qui ne crée pas de cycle, jusqu'à $n - 1$ arêtes : on obtient le réseau le moins cher.
- Colorer un graphe sépare les ressources incompatibles ; le nombre de couleurs est encadré par la plus grande clique et le plus grand degré.
  - $\boldsymbol{k_{\text{clique}} \le \chi(G) \le \Delta + 1}$
- Un couplage affecte sans conflit ; une chaîne alternée inversée ajoute une affectation.
  - $\boldsymbol{\lvert C' \rvert = \lvert C \rvert + 1}$
- Les choix gloutons marchent pour Kruskal, mais peuvent bloquer en coloration et en couplage : on vérifie avec les bornes et les chaînes alternées.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Relier tous les postes au moindre coût | Kruskal : trier, refuser les cycles, $n - 1$ arêtes | Les formules |
| Vérifier un réseau | $n - 1$ arêtes, connexe, sans cycle | Exemple travaillé |
| Chiffrer une contrainte d'implantation | refaire Kruskal sans l'arête, comparer | Exercice 2 |
| Planifier des ressources incompatibles | Welsh-Powell, une couleur par créneau | Exercice 1 |
| Savoir si la coloration est minimale | comparer à la plus grande clique | Les formules |
| Affecter opérateurs et machines | couplage, puis chaînes alternées | Exercice 3 |

# Ressources et liens

- [Vidéos : arbre couvrant minimal, algorithme de Kruskal (YouTube)](https://www.youtube.com/results?search_query=arbre+couvrant+minimal+algorithme+de+kruskal)
- [Vidéos : coloration de graphe, algorithme de Welsh-Powell (YouTube)](https://www.youtube.com/results?search_query=coloration+graphe+welsh+powell)
- [Vidéos : couplage maximum et chaînes alternées (YouTube)](https://www.youtube.com/results?search_query=couplage+maximum+graphe+biparti+cha%C3%AEne+altern%C3%A9e)
- [D. Müller, introduction à la théorie des graphes : arbres, coloration, couplages (PDF)](https://www.apprendre-en-ligne.net/graphes/graphes.pdf)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
