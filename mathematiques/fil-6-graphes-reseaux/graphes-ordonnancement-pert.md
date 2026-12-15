---
id: Timmy-MAT-GRA-GORD-001
titre: Graphes orientés et ordonnancement : PERT et chemin critique
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, graphe orienté, ordonnancement, PERT, chemin critique, marge, planification]
ordre: 6
resume: Quand certaines tâches doivent finir avant que d'autres commencent, le graphe des tâches donne la date de fin du projet, la marge de chaque tâche et le chemin critique, la chaîne de tâches où le moindre retard décale la livraison.
---

> **Fil rouge 6 (graphes & réseaux)** · **Vient de** : [plus court chemin, Dijkstra](graphes-pondere-dijkstra.md) · [chaînes et cycles](graphes-chaines-cycles-euler.md) · **Sert à** : [arbres couvrants, coloration, affectation](graphes-applications-industrielles.md), [cycle en cascade et chemin critique](../../management-de-projet/fil-1-predictif/waterfall-chemin-critique.md) (management de projet), planification d'atelier

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · 2e année ; ressources R3.08 et R4.07 « Organisation et pilotage industriel » (semestres 3 et 4), à la suite de R2.09 (semestre 2) ; situation professionnelle « gérer une ligne de production (planification et ordonnancement) » ; repère : fiche F233 « Conduite et gestion de projet » du PPN du DUT GMP (2010)

# Ce que la notion représente

## Des flèches qui imposent un ordre

Pour livrer un réducteur, il faut usiner le carter, le traiter thermiquement, usiner l'arbre, recevoir les roulements, assembler, puis faire les essais.

<!-- zone-niveau fleches-ordre : Terminale → BAC+2 -->
::: niveau Terminale
On ne peut pas assembler avant d'avoir le carter traité, ni traiter le carter avant de l'avoir usiné. Ces contraintes « finir avant de commencer » vont **dans un seul sens** : on les dessine par des flèches.

- **En maths expertes.** Un graphe est formé de sommets reliés par des arêtes, qui n'ont pas de sens. Des flèches n'y apparaissent que pour les chaînes de Markov, où la flèche d'un état vers un autre porte une probabilité.
- **Ici.** Chaque sommet est une tâche avec sa durée : la case B porte 6 jours, la case D porte 2 jours. La flèche de B vers D se lit « B doit être finie pour que D commence » ; une flèche de D vers B dirait le contraire, et serait fausse.
- **Le mot juste.** En NSI de Terminale, un graphe dont les liaisons ont un sens s'appelle un **graphe orienté**, et ses flèches des **arcs** : c'est le vocabulaire de ce cours, repris en BUT.
:::

::: niveau BAC+1
On ne peut pas assembler avant d'avoir le carter traité, ni traiter le carter avant de l'avoir usiné. Ces contraintes « finir avant de commencer » ont un **sens** : on les dessine par des flèches.

On modélise le projet par un **graphe orienté** : les sommets sont les tâches, et chaque liaison orientée, appelée **arc**, va d'une tâche vers une tâche qui doit attendre sa fin.

L'arc B → D, de l'usinage du carter (6 jours) vers le traitement thermique (2 jours), traduit une **contrainte d'antériorité** : D ne commence qu'une fois B finie. La liste de ces contraintes est le tableau des antériorités du projet : D après B ; E après A, C et D ; F après E.
:::

::: niveau BAC+2
On ne peut pas assembler avant d'avoir le carter traité, ni traiter le carter avant de l'avoir usiné. Ces contraintes « finir avant de commencer » ont un **sens** : on les dessine par des flèches.

Un graphe dont les arêtes ont un sens s'appelle un **graphe orienté** ; ses arêtes s'appellent des **arcs**. Ici, chaque case est une tâche avec sa durée, et chaque arc dit « la tâche de départ doit être finie pour que celle d'arrivée commence ».
:::

![Réseau des tâches du réducteur : A réception 1 j, B usinage carter 6 j, C usinage arbre 4 j partent du début ; D traitement 2 j après B ; E assemblage 3 j après A, C et D ; F essais 1 j après E ; puis la fin](img/pert-reseau.svg)

Ce réseau est la méthode **PERT** (Program Evaluation and Review Technique), créée en 1958 pour planifier le programme de sous-marins Polaris. On le dessine ici avec les tâches dans les cases (on dit aussi méthode des potentiels) ; certains manuels mettent les tâches sur les flèches, le calcul est le même.

::: facile
Un projet a plusieurs tâches.
Certaines tâches doivent finir avant d'autres.
On dessine une flèche entre ces tâches.
On obtient un **réseau** de tâches.
:::

## Ce que le réseau calcule

<!-- zone-niveau trois-questions : Terminale → BAC+2 -->
::: niveau Terminale
Le réseau répond à trois questions, avec seulement des additions et des comparaisons :

- **Quand le projet peut-il finir au plus tôt ?** L'assemblage E attend trois tâches : A finit au jour 1, C au jour 4 et D au jour 6 + 2 = 8. E ne commence qu'au jour 8, le plus grand des trois nombres, et le projet finit au jour 8 + 3 + 1 = 12.
- **Quelle tâche peut prendre du retard ?** C finit au jour 4 alors que E n'en a besoin qu'au jour 8 : elle a 8 − 4 = 4 jours de **jeu**. Ce jeu s'appelle une **marge** ; ce mot de la planification n'est pas au programme de Terminale, on le retrouve en BUT GMP.
- **Où faut-il surveiller ?** B, D, E et F n'ont aucun jeu : elles s'enchaînent sans pause du jour 0 au jour 12. Cette suite s'appelle le **chemin critique** (encore un mot de la planification, absent du programme de Terminale) : un jour de retard sur l'une d'elles retarde d'un jour la livraison.
:::

::: niveau BAC+1
Le réseau répond à trois questions :

- **Date au plus tôt.** Une tâche commence quand toutes celles qui la précèdent sont finies : E attend A (fin au jour 1), C (fin au jour 4) et D (fin au jour 8), elle débute donc au jour 8. En propageant ces dates de gauche à droite, on obtient la durée minimale du projet, 12 jours.
- **Marge.** Une tâche qui finit avant que la suite en ait besoin dispose d'une **marge** : C finit au jour 4 et E ne commence qu'au jour 8, d'où 4 jours de marge ; A en a 8 − 1 = 7.
- **Chemin critique.** Les tâches sans marge, B, D, E et F, forment un chemin du début à la fin : le **chemin critique**. Tout retard sur l'une d'elles retarde la livraison.
:::

::: niveau BAC+2
Le réseau répond à trois questions :

- **Quand le projet peut-il finir au plus tôt ?** L'assemblage E attend trois tâches ; il ne commence qu'à la fin de la plus tardive. En propageant ces attentes de gauche à droite, on obtient la date de fin.
- **Quelle tâche peut prendre du retard ?** Certaines tâches finissent bien avant que la suite en ait besoin : elles ont du **jeu**, une **marge**.
- **Où faut-il surveiller ?** Les tâches sans marge forment une chaîne du début à la fin : le **chemin critique**. Le moindre retard sur une de ces tâches retarde la livraison.
:::

```mermaid
flowchart TB
    R["Réseau des tâches<br/>et durées"] --> T["Dates au plus tôt<br/>(on avance : max)"]
    T --> F["Date de fin<br/>du projet"]
    F --> L["Dates au plus tard<br/>(on recule : min)"]
    L --> M["Marges =<br/>tard − tôt"]
    M --> C["Chemin critique :<br/>marges nulles"]
```

::: facile
Le réseau donne la date de fin la plus tôt.
Il montre les tâches qui ont de la **marge**.
Il montre aussi les tâches sans marge.
Ces tâches forment le **chemin critique**.
Un retard sur ce chemin retarde tout le projet.
:::

## Le chemin le plus long

<!-- zone-niveau chemin-le-plus-long : Terminale → BAC+2 -->
::: niveau Terminale
Le cours du fil sur l'algorithme de [Dijkstra](graphes-pondere-dijkstra.md) cherchait le chemin **le plus court** ; cet algorithme n'est pas au programme de Terminale. Ici, c'est l'inverse : la date de fin est fixée par la suite de tâches dont la **somme des durées** est la plus grande.

- **Les trois suites.** A → E → F dure 1 + 3 + 1 = 5 jours, C → E → F dure 4 + 3 + 1 = 8 jours et B → D → E → F dure 6 + 2 + 3 + 1 = 12 jours.
- **Le plus long.** Le projet ne peut pas finir avant 12 jours : le chemin critique est le chemin **le plus long**.
- **Attention.** En maths expertes, la longueur d'une chaîne est son nombre d'arêtes ; ici, on additionne des durées, pas des flèches.
- **Sans boucle.** Aucune suite de flèches ne doit revenir à son point de départ : si D attendait E et E attendait D, aucune des deux ne pourrait commencer. Une telle boucle s'appelle un **cycle** en NSI de Terminale.
:::

::: niveau BAC+1
L'algorithme de [Dijkstra](graphes-pondere-dijkstra.md) cherche le chemin **le plus court** dans un graphe pondéré. Ici, le poids d'un chemin est la somme des durées de ses tâches, et la date de fin est fixée par le chemin de poids **maximal**.

B → D → E → F dure 6 + 2 + 3 + 1 = 12 jours, contre 8 jours pour C → E → F et 5 jours pour A → E → F.

Ce chemin de durée maximale est le chemin critique. Le problème n'a de sens que si le graphe orienté est **sans circuit** (sans cycle orienté) : une tâche ne peut pas attendre sa propre fin.

On peut alors ranger les tâches dans un ordre compatible avec tous les arcs, par exemple A, B, C, D, E, F, et calculer les dates dans cet ordre.
:::

::: niveau BAC+2
Avec Dijkstra, on cherchait le chemin **le plus court**. Ici, la date de fin est fixée par la chaîne de tâches dont la durée totale est **la plus longue** : tant qu'elle n'est pas finie, le projet ne l'est pas.

Le chemin critique est donc le plus long chemin du début à la fin. Pour qu'il ait un sens, le graphe ne doit pas avoir de cycle : une tâche ne peut pas attendre sa propre fin.
:::

::: facile
Le projet finit avec la chaîne de tâches la plus longue.
Le chemin critique est donc le **chemin le plus long**.
Le réseau doit être sans boucle.
:::

## Le vocabulaire

| Terme | Signification | À l'atelier |
|---|---|---|
| tâche | une opération avec une durée | usinage, traitement, contrôle |
| arc | contrainte « finir avant de commencer » | ordre de la gamme |
| date au plus tôt | début le plus tôt possible d'une tâche | planning serré |
| date au plus tard | début le plus tard sans retarder la fin | dernier moment pour lancer |
| marge | retard possible sans décaler la fin | souplesse du planning |
| chemin critique | chaîne de tâches à marge nulle | là où agir en priorité |

> **À retenir** : le chemin critique est le chemin le plus long du début à la fin du réseau ; sa durée est la durée du projet. Il passe par les tâches à marge nulle, où le moindre retard décale la livraison ; les autres tâches ont du jeu.

# Les formules

## Les dates au plus tôt : le max en avançant

Une tâche $Y$ ne peut commencer que lorsque **toutes** les tâches $X$ qui la précèdent (les arcs $X \to Y$) sont finies. La tâche $X$ finit à sa date de début plus sa durée $d(X)$. On prend donc la plus grande de ces fins :

$$t_{\text{tôt}}(Y) = \max_{X \to Y} \big( t_{\text{tôt}}(X) + d(X) \big)$$

Les tâches sans prédécesseur commencent à 0. On calcule de gauche à droite, dans l'ordre des flèches. La date de fin du projet est la plus grande fin de tâche.

**Ce que cela représente.**

- **Données.** L'assemblage E attend A (fin à 1), C (fin à 4) et D (fin à 8).
- **Méthode.** On prend la plus grande des trois fins : $t_{\text{tôt}}(E) = \max(0 + 1 \,;\, 0 + 4 \,;\, 6 + 2)$.
- **Résultat.** $t_{\text{tôt}}(E) = 8$.
- **Interprétation.** Les flèches vertes convergent vers E : c'est la plus tardive qui décide.

![Dates au plus tôt en vert : A, B, C à 0 ; D à 6 ; E à max(0 + 1 ; 0 + 4 ; 6 + 2) = 8 ; F à 11 ; fin du projet à 12 jours](img/pert-tot.svg)

## Les dates au plus tard : le min en reculant

On part maintenant de la date de fin et on recule. Une tâche $X$ doit être finie avant que **chacune** de ses tâches suivantes $Y$ ne doive commencer. Elle doit donc finir au plus tard à la plus petite de leurs dates au plus tard, et commencer $d(X)$ plus tôt :

$$t_{\text{tard}}(X) = \min_{X \to Y} \big( t_{\text{tard}}(Y) \big) - d(X)$$

Les tâches sans suivante doivent finir à la date de fin du projet.

**Ce que cela représente.**

- **Données.** La fin du projet est à 12 ; les nombres violets se remplissent de droite à gauche.
- **Méthode.** F doit finir à 12 : $t_{\text{tard}}(F) = 12 - 1 = 11$ ; puis $t_{\text{tard}}(E) = 11 - 3 = 8$.
- **Résultat.** A, C et D doivent être finies à 8 : $t_{\text{tard}}(C) = 8 - 4 = 4$.
- **Interprétation.** On recule depuis la fin : chaque tâche hérite de l'échéance de sa suivante la plus pressée.

![Dates au plus tard en violet, calculées en reculant depuis 12 : F 11, E 8, D 6, C 4, A 7, B 0 ; les marges s'écrivent en bas de chaque case](img/pert-tard.svg)

## La marge et le chemin critique

La **marge** d'une tâche est l'écart entre son début au plus tard et son début au plus tôt :

$$m(X) = t_{\text{tard}}(X) - t_{\text{tôt}}(X)$$

C'est le nombre de jours dont la tâche peut glisser sans retarder la fin du projet (si les autres tâches restent à l'heure). Le chemin critique est formé des tâches de marge nulle :

$$\text{chemin critique} = \{X : m(X) = 0\}$$

**Ce que cela représente.**

- **Données.** Le diagramme de Gantt place chaque tâche sur un axe des jours.
- **Méthode.** Les marges se lisent comme des écarts : $m(A) = 7 - 0 = 7$ et $m(B) = 0 - 0 = 0$.
- **Résultat.** Les tâches orange B, D, E, F, de marge nulle, s'enchaînent sans trou de 0 à 12 : $6 + 2 + 3 + 1 = 12$.
- **Interprétation.** La barre hachurée après A et C est leur marge, le jeu dont elles disposent.

![Diagramme de Gantt : B usinage carter de 0 à 6, D traitement de 6 à 8, E assemblage de 8 à 11, F essais de 11 à 12 en orange ; A réception de 0 à 1 suivie de 7 jours de marge hachurée ; C usinage arbre de 0 à 4 suivi de 4 jours de marge](img/pert-gantt.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $X \to Y$ | $X$ doit finir avant que $Y$ commence | usinage carter → traitement |
| $d(X)$ | durée de la tâche $X$ | 6 jours d'usinage |
| $t_{\text{tôt}}(X)$ | début au plus tôt | l'assemblage au jour 8 |
| $t_{\text{tard}}(X)$ | début au plus tard | l'arbre au plus tard au jour 4 |
| $m(X)$ | marge de la tâche | 4 jours pour l'arbre |
| $\max$, $\min$ | plus grand, plus petit | on avance avec max, on recule avec min |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    D["Dijkstra :<br/>plus court (Tle)"] --> N["PERT : chemin<br/>le plus long (BUT)"]
    C["Chaînes,<br/>sans cycle (Tle)"] --> N
    N --> A["Arbres couvrants,<br/>affectation (BUT)"]
    N --> M["Management de projet :<br/>chemin critique"]
```

PERT reprend la mécanique de [Dijkstra](graphes-pondere-dijkstra.md) : on propage des dates sommet par sommet. Mais on prend le **max** au lieu du min, parce qu'une tâche attend toutes celles qui la précèdent. La remontée des dates au plus tard ressemble à la remontée des prédécesseurs.

Il faut un graphe sans cycle, comme on l'a vu avec les [chaînes et cycles](graphes-chaines-cycles-euler.md) : un cycle de tâches serait une attente sans fin.

Le cours [cycle en cascade et chemin critique](../../management-de-projet/fil-1-predictif/waterfall-chemin-critique.md) applique ce calcul à un projet entier, avec le coût de chaque jour gagné.

Le maillon suivant, les [applications industrielles des graphes](graphes-applications-industrielles.md), cherche d'autres optimums : relier tous les postes au moindre coût, planifier sans conflit, affecter les opérateurs.

# Exemple travaillé

**Le réducteur à livrer.** Les tâches et leurs durées (en jours) sont :

- A réception des roulements et de la roue (1) ;
- B usinage du carter (6) ;
- C usinage de l'arbre (4) ;
- D traitement thermique du carter (2, après B) ;
- E assemblage (3, après A, C et D) ;
- F essais au banc (1, après E).

Quand peut-on livrer, et quelles tâches surveiller ?

**Étape 1, les dates au plus tôt.** A, B et C n'ont pas de prédécesseur : elles commencent à 0. Puis, dans l'ordre des flèches :

$$t_{\text{tôt}}(D) = t_{\text{tôt}}(B) + d(B) = 0 + 6 = 6$$

$$t_{\text{tôt}}(E) = \max\big(t_{\text{tôt}}(A) + d(A) \,;\, t_{\text{tôt}}(C) + d(C) \,;\, t_{\text{tôt}}(D) + d(D)\big) = \max(0 + 1 \,;\, 0 + 4 \,;\, 6 + 2) = 8$$

$$t_{\text{tôt}}(F) = t_{\text{tôt}}(E) + d(E) = 8 + 3 = 11$$

Le projet finit au plus tôt à :

$$t_{\text{tôt}}(F) + d(F) = 11 + 1 = 12 \text{ jours}$$

**Étape 2, les dates au plus tard.** On recule depuis 12. F n'a pas de suivante : $t_{\text{tard}}(F) = 12 - 1 = 11$. Puis :

$$t_{\text{tard}}(E) = t_{\text{tard}}(F) - d(E) = 11 - 3 = 8$$

$$t_{\text{tard}}(D) = t_{\text{tard}}(E) - d(D) = 8 - 2 = 6$$

$$t_{\text{tard}}(C) = t_{\text{tard}}(E) - d(C) = 8 - 4 = 4$$

$$t_{\text{tard}}(A) = t_{\text{tard}}(E) - d(A) = 8 - 1 = 7$$

$$t_{\text{tard}}(B) = t_{\text{tard}}(D) - d(B) = 6 - 6 = 0$$

**Étape 3, les marges.** On soustrait les deux dates de chaque tâche :

| Tâche | tôt | tard | marge |
|---|---|---|---|
| A réception | 0 | 7 | 7 |
| B usinage carter | 0 | 0 | **0** |
| C usinage arbre | 0 | 4 | 4 |
| D traitement | 6 | 6 | **0** |
| E assemblage | 8 | 8 | **0** |
| F essais | 11 | 11 | **0** |

**Étape 4, le chemin critique.** Les tâches de marge nulle sont B, D, E et F. Elles forment la chaîne B → D → E → F, dont la durée est bien celle du projet :

$$6 + 2 + 3 + 1 = 12 \text{ jours} \quad ✓$$

On vérifie que c'est le plus long chemin : A → E → F dure 1 + 3 + 1 = 5 jours et C → E → F dure 4 + 3 + 1 = 8 jours, moins que 12.

**Étape 5, conclure pour l'atelier.** Tout retard sur l'usinage du carter, le traitement, l'assemblage ou les essais décale la livraison. La réception peut glisser d'une semaine (7 jours de marge), l'usinage de l'arbre de 4 jours.

![Réseau complet : chaque case porte la date au plus tôt en vert, au plus tard en violet et la marge ; B, D, E, F en orange avec marge 0 forment le chemin critique de 12 jours ; A a 7 jours de marge, C en a 4](img/pert-graphe-ex.svg)

**Sur le graphe.**

- **Cases.** Chacune reprend le tableau de l'étape 3 : date au plus tôt en vert, au plus tard en violet, marge en dessous.
- **Cases orange.** B, D, E, F ont deux nombres égaux ; les flèches orange les relient du début à la fin.
- **Cases A et C.** 0 et 7 pour A, 0 et 4 pour C : leurs marges sont 7 et 4.
- **Interprétation.** Le chemin critique se voit d'un coup d'œil : là où tôt = tard.

# Pièges classiques

> **Piège classique** : prendre le min en avançant. Une tâche commence quand **toutes** ses tâches précédentes sont finies, pas la première. Avec le min, l'assemblage commencerait au jour 1, alors que le carter ne sort du traitement qu'au jour 8 : on assemblerait sans carter. On avance avec le **max**, on recule avec le **min**.

> **Piège n°2** : confondre le chemin le plus long en durée et en nombre de tâches. C'est la **somme des durées** qui compte. Trois contrôles d'un jour, en parallèle de B et D, dureraient 3 jours, moins que les 8 jours de B → D : cette chaîne ne serait pas critique malgré ses 3 tâches.

> **Piège n°3** : croire que deux tâches qui se suivent ont chacune leur marge. Si X puis Y, sur une branche non critique, ont chacune 4 jours de marge, ce sont **les mêmes** 4 jours. Si X prend 4 jours de retard, Y n'a plus aucune marge. Après chaque retard, on refait le calcul des dates.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Qui fixe le début de l'assemblage ?

Deux tâches arrivent à l'assemblage : M dure 10 jours et commence au jour 0 ; N dure 3 jours et ne peut commencer qu'au jour 6.

1. Quand l'assemblage peut-il commencer ?
2. Quelle tâche est critique ? Quelle est la marge de l'autre ?

**Solution**

1. M finit à 10 et N finit à 6 + 3 = 9. L'assemblage attend les deux :

   $$t_{\text{tôt}}(\text{assemblage}) = \max(0 + 10 \,;\, 6 + 3) = \max(10 \,;\, 9) = 10$$

2. M fixe la date : elle est critique. N pourrait finir au jour 10 au lieu de 9 sans rien changer : sa marge est de 1 jour.

   $$m(N) = \big(t_{\text{tôt}}(\text{assemblage}) - d(N)\big) - t_{\text{tôt}}(N) = (10 - 3) - 6 = 1$$

::: demonstration

**Données.** M : début 0, durée 10 ; N : début au plus tôt 6, durée 3.

**Raisonnement.** Démonstration directe : la date au plus tôt est le maximum des fins des tâches précédentes, puis la date au plus tard donne la marge.

L'assemblage attend la fin des deux tâches :

$$t_{\text{tôt}}(\text{assemblage}) = \max(0 + 10 \,;\, 6 + 3)$$

On calcule les deux fins :

$$\max(10 \,;\, 9) = 10$$

N doit finir au plus tard à 10, donc commencer au plus tard à :

$$t_{\text{tard}}(N) = 10 - 3 = 7$$

On en déduit la marge de N :

$$m(N) = t_{\text{tard}}(N) - t_{\text{tôt}}(N) = 7 - 6 = 1$$

**Conclusion.** L'assemblage commence au jour 10, fixé par M, qui est critique ; N a 1 jour de marge.

:::

```python run
fin_m = 0 + 10
fin_n = 6 + 3
debut_assemblage = max(fin_m, fin_n)
marge_n = (debut_assemblage - 3) - 6
print("début de l'assemblage :", debut_assemblage)
print("marge de N :", marge_n, "jour")
```

![Gantt : M de 0 à 10 en orange, N de 6 à 9 en bleu suivie d'un jour de marge hachuré, l'assemblage démarre à 10 ; trait rouge à max(10 ; 9) = 10](img/pert-graphe-ex1.svg)

**Sur le graphe.**

- **Barre M.** Elle finit au jour 10 : le trait rouge tombe à son bout, et l'assemblage commence là.
- **Barre N.** Elle finit au jour 9 ; la hachure qui la suit mesure 1 jour, la marge de la question 2.
- **Interprétation.** Avec 2 jours de retard, N dépasserait le trait rouge et l'assemblage reculerait.

## Exercice 2 — Un retard sur le carter ou sur l'arbre ?

Dans le réducteur de l'exemple, deux incidents sont possibles.

1. L'usinage du carter B prend 7 jours au lieu de 6. Quand livre-t-on ?
2. L'usinage de l'arbre C prend 7 jours au lieu de 4. Quand livre-t-on ?

**Solution**

1. B est critique. On refait les dates au plus tôt : D commence à 7 et finit à 9 ; E commence à $\max(1 \,;\, 4 \,;\, 9) = 9$ ; F commence à 12 ; la fin passe à :

   $$9 + 3 + 1 = 13 \text{ jours}$$

   La livraison glisse d'un jour : un jour de retard sur une tâche critique est un jour de retard sur le projet.

2. C a une marge de 4 jours. Avec 7 jours, C finit au jour 7, avant D qui finit au jour 8 : E commence toujours à $\max(1 \,;\, 7 \,;\, 8) = 8$ et la fin reste à 12 jours. Les 3 jours de retard sont absorbés par la marge, et il reste 1 jour de marge à C.

::: demonstration

**Données.** A 1 j, B 6 j, C 4 j, D 2 j (après B), E 3 j (après A, C, D), F 1 j (après E) ; marge de C égale à 4.

**Raisonnement.** Raisonnement par disjonction de cas : un retard sur la tâche critique B, puis un retard sur la tâche C qui a de la marge.

Avec B à 7 jours, D commence à 7. E attend A, C et D :

$$t_{\text{tôt}}(E) = \max(0 + 1 \,;\, 0 + 4 \,;\, 7 + 2) = 9$$

On ajoute les durées de E et de F :

$$9 + 3 + 1 = 13$$

Avec C à 7 jours, B garde 6 jours. E attend toujours la plus tardive des trois fins :

$$t_{\text{tôt}}(E) = \max(0 + 1 \,;\, 0 + 7 \,;\, 6 + 2) = 8$$

On ajoute les durées de E et de F :

$$8 + 3 + 1 = 12$$

Le retard de C, de $7 - 4 = 3$ jours, consomme une partie de sa marge $m(C) = 4$ :

$$m'(C) = m(C) - (7 - 4) = 4 - 3 = 1$$

**Conclusion.** Un jour de retard sur B, critique, retarde la livraison à 13 jours ; trois jours de retard sur C sont absorbés et la livraison reste à 12 jours.

:::

```python run
def fin_projet(a, b, c, d, e, f):
    debut_e = max(a, c, b + d)
    return debut_e + e + f


print("référence :", fin_projet(1, 6, 4, 2, 3, 1), "jours")
print("B à 7 jours :", fin_projet(1, 7, 4, 2, 3, 1), "jours")
print("C à 7 jours :", fin_projet(1, 6, 7, 2, 3, 1), "jours")
```

![1. Gantt avec B à 7 jours : B, D, E, F décalés, fin à 13 jours. 2. Gantt avec C à 7 jours : C finit à 7, avant D (8), la fin reste à 12 jours, il reste un jour de marge hachuré après C](img/pert-graphe-ex2.svg)

**Sur le graphe.**

- **Dessin 1.** La barre B s'allonge d'un jour et pousse D, E et F : le trait rouge de fin passe de 12 à 13.
- **Dessin 2.** La barre C va jusqu'au jour 7, mais E attend D qui finit à 8 : le trait rouge reste à 12.
- **Hachure après C.** Elle est réduite à 1 jour.
- **Interprétation.** Le chemin critique dicte les priorités de l'atelier.

## Exercice 3 — Livrer en 10 jours au lieu de 12 (exercice pivot : gestion de production)

Le client veut son réducteur en 10 jours. Le bureau des méthodes peut sous-traiter le traitement thermique (D passe de 2 à 1 jour, pour 400 €) et faire des heures supplémentaires sur l'usinage du carter (B gagne 1 jour pour 800 €, au plus 2 jours).

![Coupe du réducteur : le carter (tâches B et D), l'arbre (tâche C), les roulements et la roue reçus (tâche A) ; encadré : E assemblage 3 j, F essais au banc 1 j, délai demandé 10 jours au lieu de 12](img/pert-reducteur.svg)

1. Pourquoi ne servirait-il à rien d'accélérer l'usinage de l'arbre C ?
2. Quelle est la façon la moins chère de gagner 2 jours ?
3. Peut-on descendre à 9 jours ? À quel prix, et quelle tâche devient alors presque critique ?

**Solution**

1. C n'est pas sur le chemin critique (marge 4). La raccourcir libère du jeu, mais l'assemblage attend toujours le carter : la fin reste à 12 jours.

2. On ne gagne qu'en raccourcissant le chemin critique B → D → E → F. Le jour le moins cher est D (400 €) : B + D passe de 8 à 7 jours, la fin à 11 jours.

   Il reste à gagner un jour sur B (800 €) : B + D passe à 6 jours, toujours plus que C (4 jours), et la fin passe à :

   $$5 + 1 + 3 + 1 = 10 \text{ jours}$$

   Coût total :

   $$400 + 800 = 1\,200 \text{ €}$$

   L'autre façon, 2 jours sur B, coûterait 1 600 €.

3. Un second jour sur B (800 €) donne B + D = 5 jours et une fin à 9 jours, pour 2 000 € au total. C dure 4 jours : sa marge n'est plus que de 1 jour.

   Gagner un jour de plus (8 jours) demanderait de raccourcir encore la branche du carter, ce que les deux options ne permettent plus : C deviendrait alors critique, à égalité avec le carter, et descendre plus bas demanderait d'accélérer aussi C. Le chemin critique se déplace quand on le comprime, et chaque jour gagné coûte de plus en plus cher.

::: demonstration

**Données.** B 6 j (gain au plus 2 j, 800 € par jour), D 2 j (gain 1 j, 400 €), C 4 j, A 1 j, E 3 j, F 1 j.

**Raisonnement.** Raisonnement par disjonction de cas : on compare les plans de réduction pour 10 jours, puis pour 9 jours.

La durée du projet est celle de la plus longue branche avant E, plus E et F :

$$T = \max\big(d(A) \,;\, d(C) \,;\, d(B) + d(D)\big) + d(E) + d(F)$$

Pour gagner 2 jours, il faut que $d(B) + d(D)$ passe de 8 à 6 jours, puisque A (1 jour) et C (4 jours) restent en dessous. D ne peut gagner qu'un jour : il n'y a que deux plans, D et un jour sur B, ou deux jours sur B.

Avec D réduit à 1 jour et B réduit à 5 jours :

$$T = \max(1 \,;\, 4 \,;\, 5 + 1) + 3 + 1 = 10$$

Le coût de ce plan est :

$$400 + 800 = 1\,200 \text{ €}$$

Avec B réduit à 4 jours et D gardé à 2 jours, on obtient aussi 10 jours :

$$T = \max(1 \,;\, 4 \,;\, 4 + 2) + 3 + 1 = 10$$

mais pour un coût plus élevé :

$$2 \times 800 = 1\,600 \text{ €} > 1\,200 \text{ €}$$

Pour 9 jours, il faut $d(B) + d(D) = 5$ : seul le plan qui pousse les deux options au maximum y arrive. Avec B réduit à 4 jours et D à 1 jour, le maximum vaut toujours la branche du carter :

$$T = \max(1 \,;\, 4 \,;\, 4 + 1) + 3 + 1 = 9$$

Le coût passe à :

$$400 + 2 \times 800 = 2\,000 \text{ €}$$

La marge de C devient l'écart entre les deux branches :

$$m(C) = \big(d(B) + d(D)\big) - d(C) = (4 + 1) - 4 = 1$$

**Conclusion.** Le plan le moins cher pour 10 jours coûte 1 200 € (D puis un jour sur B) ; 9 jours coûtent 2 000 €, et C n'a plus qu'1 jour de marge.

:::

```python run
def duree(a, b, c, d, e, f):
    return max(a, c, b + d) + e + f


plans = [("rien", 6, 2, 0), ("D", 6, 1, 400), ("D + 1 j sur B", 5, 1, 1200),
         ("D + 2 j sur B", 4, 1, 2000)]
for nom, b, d, cout in plans:
    print(f"{nom:15} : {duree(1, b, 4, d, 3, 1)} jours pour {cout} €")
```

![1. Courbe de la durée du projet en fonction de la dépense : 12 jours pour 0 €, 11 jours pour 400 €, 10 jours pour 1 200 €, 9 jours pour 2 000 €. 2. Gantt à 10 jours : B 5 j puis D 1 j, C 4 j avec 2 jours de marge, E et F jusqu'au jour 10](img/pert-graphe-ex3.svg)

**Sur le graphe.**

- **Dessin 1.** Il relie les plans calculés : le premier jour coûte 400 €, chacun des suivants 800 €.
- **Point vert.** L'objectif de 10 jours pour 1 200 € (question 2).
- **Dessin 2.** Le Gantt à 10 jours : B (5 j) puis D (1 j) en orange jusqu'au jour 6, C (4 j) suivi de 2 jours de marge.
- **Interprétation.** La branche du carter reste critique, mais l'arbre n'est plus loin derrière.

# Ce qu'il faut retenir

- Un graphe orienté de tâches porte les contraintes « finir avant de commencer » ; il ne doit pas avoir de cycle.
- Les dates au plus tôt se calculent en avançant avec le max.
  - $\boldsymbol{t_{\text{tôt}}(Y) = \max_{X \to Y} \big( t_{\text{tôt}}(X) + d(X) \big)}$
- Les dates au plus tard se calculent en reculant avec le min.
  - $\boldsymbol{t_{\text{tard}}(X) = \min_{X \to Y} t_{\text{tard}}(Y) - d(X)}$
- La marge est le retard possible d'une tâche sans décaler la fin.
  - $\boldsymbol{m(X) = t_{\text{tard}}(X) - t_{\text{tôt}}(X)}$
- Le chemin critique, plus long chemin du réseau, relie les tâches de marge nulle ; pour finir plus tôt, on raccourcit ses tâches, en commençant par la moins chère, puis on recalcule.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Savoir quand une tâche peut commencer | max des fins des tâches précédentes | Les formules |
| Connaître la durée du projet | plus grande fin de tâche | Exemple travaillé |
| Savoir le dernier moment pour lancer une tâche | min des dates au plus tard suivantes, moins la durée | Les formules |
| Savoir ce qui peut attendre | marge = tard − tôt | Exercice 2 |
| Trouver les tâches à surveiller | marge nulle : chemin critique | Exemple travaillé |
| Raccourcir le projet | comprimer les tâches critiques, la moins chère d'abord | Exercice 3 |

# Ressources et liens

- [Vidéos : méthode PERT, dates au plus tôt et au plus tard (YouTube)](https://www.youtube.com/results?search_query=m%C3%A9thode+PERT+date+au+plus+t%C3%B4t+au+plus+tard)
- [Vidéos : chemin critique et marges, exercice corrigé (YouTube)](https://www.youtube.com/results?search_query=chemin+critique+marge+totale+exercice+corrig%C3%A9)
- [Vidéos : diagramme de Gantt et ordonnancement d'atelier (YouTube)](https://www.youtube.com/results?search_query=diagramme+de+gantt+ordonnancement+atelier)
- [Wikipédia, chemin critique](https://fr.wikipedia.org/wiki/Chemin_critique)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
