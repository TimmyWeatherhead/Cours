---
id: Timmy-MAT-GRA-GAPP-001
titre: Arbres couvrants, coloration, couplages : les graphes au service de l'usine
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, graphes, arbre couvrant, Kruskal, coloration, couplage, affectation]
ordre: 7
resume: Trois questions d'usine, trois outils de graphes. Relier tous les postes au moindre coût (arbre couvrant, Kruskal), placer des essais incompatibles dans le moins de créneaux possible (coloration), affecter chaque opérateur à une machine qu'il sait conduire (couplage).
---

> **Fil rouge 6 (graphes & réseaux)** · **Vient de** : [ordonnancement, PERT](graphes-ordonnancement-pert.md) · [plus court chemin, Dijkstra](graphes-pondere-dijkstra.md) · **Sert à** : [programmation linéaire](programmation-lineaire.md) (BUT), conception de réseaux d'atelier, planification des ressources, affectation

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.08 et R4.07 « Organisation et pilotage industriel » (semestres 3 et 4, 2e année), à la suite de R2.09 (semestre 2) ; situations professionnelles : implantation d'une ligne de production, planification et ordonnancement · les arbres couvrants, la coloration et les couplages viennent de la recherche opérationnelle : ils outillent cette ressource et sont traités ici en approfondissement

**À la fin de ce cours, vous saurez :**

- relier des postes au moindre coût avec Kruskal (exercice 1) ;
- chiffrer le prix d'une contrainte d'implantation (exercice 3) ;
- ranger des essais ou des lots dans le moins de créneaux possible (exercices 2 et 4) ;
- débloquer une affectation avec une chaîne alternée (exercices 5 et 6) ;
- comparer deux câblages à partir d'un plan (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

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

::: facile
Dans un atelier, on se pose 3 questions.
Comment relier tous les postes pour le moins cher ?
Combien de créneaux faut-il pour des essais qui se gênent ?
Comment donner 1 machine à chaque opérateur ?
Un graphe aide à répondre à chaque question.
:::

## Un arbre : relier sans rien payer deux fois

<!-- zone-niveau arbre-couvrant : Terminale → BAC+2 -->
::: niveau Terminale
Dans l'exemple travaillé, cinq postes A, B, C, D, E peuvent être reliés par sept liaisons. Leurs coûts, en k€, sont : A–B = 4, A–C = 3, B–C = 2, B–D = 5, C–D = 6, C–E = 4, D–E = 3.

On représente la situation par un graphe : un sommet par poste, une arête par liaison possible. Le coût écrit sur l'arête s'appelle son **poids**, comme dans le cours sur [Dijkstra](graphes-pondere-dijkstra.md).

Au programme de mathématiques expertes, un graphe est **connexe** quand deux sommets quelconques sont reliés par une chaîne. Le réseau construit doit être connexe : sinon un poste reste sans courant.

Une chaîne qui revient à son point de départ sans reprendre deux fois la même arête, comme A → B → C → A, s'appelle un **cycle**. Ce mot n'est pas au programme de mathématiques expertes ; il est employé en NSI de Terminale.

Un cycle signale une liaison payée pour rien : A et B sont déjà reliés par A–C–B, construire aussi A–B (4 k€) n'alimente aucun poste de plus.

Un **arbre** est un graphe connexe sans cycle. Attention : en NSI, un arbre a une racine et des feuilles ; ici, aucun sommet n'a de rôle particulier.

Un **arbre couvrant** est un arbre qui touche tous les postes en n'utilisant que des liaisons possibles. L'**arbre couvrant minimal** est celui dont la somme des poids est la plus petite : ici $2 + 3 + 3 + 4 = 12$ k€, alors que construire les sept liaisons coûterait 27 k€.

Les arbres couvrants ne sont au programme d'aucun enseignement de Terminale : ce cours les présente en 2e année de BUT GMP.
:::

::: niveau BAC+1
On représente le réseau par un graphe : un sommet par poste, une arête par liaison possible, et le coût de la liaison écrit sur l'arête, son **poids**. Dans l'exemple travaillé, il y a 5 postes A, B, C, D, E et 7 liaisons possibles, de 2 à 6 k€.

Le réseau retenu doit être **connexe** : depuis chaque poste, on atteint tous les autres en suivant des liaisons. Il doit aussi être **sans cycle**.

Un cycle est une chaîne fermée qui ne reprend pas deux fois la même arête, comme A → B → C → A. Sur ce cycle, A et B sont reliés directement et aussi par C : une liaison est payée pour rien.

Un **arbre** est un graphe connexe sans cycle. Un **arbre couvrant** d'un graphe est un arbre qui passe par tous ses sommets en n'utilisant que ses arêtes. Ce petit réseau en a déjà 21, qui coûtent de 12 à 19 k€. L'**arbre couvrant minimal** est celui dont la somme des poids est la plus petite, ici 12 k€.

Le programme du BUT GMP cite, parmi les situations professionnelles, « définir l'implantation d'une ligne de production » : relier les postes au moindre coût en fait partie. La méthode qui trouve l'arbre minimal sans essayer les 21 (Kruskal) est vue dans ce cours, en 2e année.
:::

::: niveau BAC+2
Un **arbre** est un graphe connexe sans cycle. Connexe, parce que tous les postes doivent être reliés ; sans cycle, parce qu'un cycle relie deux postes par deux chemins : une des liaisons est en trop.

Un **arbre couvrant** d'un graphe est un arbre qui passe par tous ses sommets en n'utilisant que ses arêtes. Parmi tous les arbres couvrants, on cherche celui dont la somme des poids est la plus petite : l'**arbre couvrant minimal**.
:::

::: facile
Un **arbre** relie tous les sommets.
Il est sans boucle.
Chaque câble sert donc une seule fois.
On cherche l'arbre le moins cher : l'**arbre couvrant minimal**.
:::

## Colorer : séparer ce qui ne va pas ensemble

<!-- zone-niveau coloration : Terminale → BAC+2 -->
::: niveau Terminale
Dans l'exercice 2, cinq essais E1 à E5 doivent passer sur des bancs. Certains ne peuvent pas avoir lieu en même temps : E1 et E2, E1 et E3, E2 et E3, E3 et E4, E4 et E5.

On dessine un sommet par essai et une arête entre deux essais incompatibles : le graphe est d'ordre 5 et a 5 arêtes.

**Colorer** ce graphe, c'est donner une couleur à chaque sommet de façon que deux sommets adjacents n'aient jamais la même couleur. Une couleur est un créneau : les essais d'une même couleur passent ensemble. Par exemple, E3 et E5 ne sont pas adjacents : ils peuvent partager un créneau.

E1, E2 et E3 sont adjacents deux à deux : ils forment un graphe complet à 3 sommets, et il leur faut 3 couleurs différentes. Trois couleurs suffisent : {E3, E5}, {E1, E4}, {E2}. Le plus petit nombre de couleurs possible s'appelle le **nombre chromatique**, noté $\chi(G)$ (la lettre grecque « khi ») : ici $\chi(G) = 3$.

Le programme de mathématiques expertes contient les sommets adjacents, le degré, l'ordre et le graphe complet, mais pas la coloration. Ce cours la présente en 2e année de BUT GMP.
:::

::: niveau BAC+1
On dessine un sommet par essai et une arête entre deux essais incompatibles (même banc, même opérateur). **Colorer** le graphe, c'est donner une couleur à chaque sommet de façon que deux sommets reliés n'aient jamais la même couleur. Une couleur est un créneau : tous les essais d'une même couleur peuvent avoir lieu ensemble.

Dans l'exercice 2, les essais E1, E2 et E3 sont incompatibles deux à deux : il faut au moins 3 créneaux. Trois suffisent : {E3, E5}, {E1, E4} et {E2}. Le plus petit nombre de couleurs possible s'appelle le **nombre chromatique** $\chi(G)$ (la lettre grecque « khi ») : ici $\chi(G) = 3$.

Le programme du BUT GMP cite, parmi les situations professionnelles, « gérer une ligne de production (planification et ordonnancement) ». La coloration est un outil de recherche opérationnelle pour cette planification ; ce cours la présente en 2e année.
:::

::: niveau BAC+2
On dessine un sommet par essai et une arête entre deux essais incompatibles. **Colorer** le graphe, c'est donner une couleur à chaque sommet de façon que deux sommets reliés n'aient jamais la même couleur.

Une couleur est un créneau : tous les essais d'une même couleur peuvent avoir lieu ensemble. Le plus petit nombre de couleurs possible s'appelle le **nombre chromatique** $\chi(G)$ (la lettre grecque « khi »).
:::

::: facile
Chaque essai est un sommet.
On relie 2 essais qui se gênent.
On donne une couleur à chaque sommet.
2 sommets reliés ont des couleurs différentes.
Une couleur correspond à un créneau.
:::

## Coupler : chacun sa machine

<!-- zone-niveau couplage : Terminale → BAC+2 -->
::: niveau Terminale
Dans l'exercice 6, trois opérateurs O1, O2, O3 se partagent trois machines F, T, M. On dessine les opérateurs d'un côté et les machines de l'autre. Une arête relie un opérateur à une machine qu'il sait conduire : O1–F, O1–M, O2–T, O2–M, O3–F, O3–T. Chaque opérateur a le degré 2.

Affecter, c'est choisir des arêtes qui n'ont aucun sommet en commun : un opérateur n'a qu'une machine, une machine n'a qu'un opérateur. Un tel choix d'arêtes s'appelle un **couplage** ; on cherche celui qui a le plus d'arêtes, le **couplage maximum**.

Ici, O1–M, O2–T, O3–F a 3 arêtes : tout le monde travaille. Parmi les $3! = 6$ façons de répartir les 3 opérateurs sur les 3 machines, 2 seulement respectent ce que chacun sait conduire. Ce sont O1–F, O2–M, O3–T et O1–M, O2–T, O3–F.

Donner à chacun la première machine libre peut bloquer : O1 sur F, puis O2 sur T, laisse O3 sans machine. Les élèves de NSI y reconnaîtront un algorithme glouton (vu en Première) qui ne donne pas ici le meilleur résultat.

Les couplages ne sont au programme d'aucun enseignement de Terminale : ce cours les présente en 2e année de BUT GMP.
:::

::: niveau BAC+1
On dessine les opérateurs d'un côté, les machines de l'autre, et une arête quand un opérateur sait conduire une machine. Chaque arête va donc d'un groupe à l'autre : on dit que le graphe est **biparti**.

Un **couplage** est un choix d'arêtes qui n'ont aucun sommet en commun : chaque opérateur a au plus une machine, chaque machine au plus un opérateur. On cherche le **couplage maximum**, celui qui a le plus d'arêtes.

Dans l'îlot de l'exercice 6, O1 sait conduire F et M, O2 sait conduire T et M, O3 sait conduire F et T. Le couplage O1–M, O2–T, O3–F a 3 arêtes : il est maximum, puisqu'il n'y a que 3 machines.

L'affectation « au premier venu » (O1 sur F, puis O2 sur T) n'a que 2 arêtes et laisse O3 sans machine ; la suite du cours montre comment la débloquer avec une chaîne alternée.
:::

::: niveau BAC+2
On dessine les opérateurs d'un côté, les machines de l'autre, et une arête quand un opérateur sait conduire une machine. Un **couplage** est un choix d'arêtes qui n'ont aucun sommet en commun : chaque opérateur a au plus une machine, chaque machine au plus un opérateur. On cherche le **couplage maximum**, celui qui a le plus d'arêtes.
:::

| Terme | Définition | À l'atelier |
|---|---|---|
| arbre | graphe connexe sans cycle | réseau de câbles sans liaison en double |
| arbre couvrant minimal | arbre qui relie tous les sommets au poids total minimal | alimentation de tous les postes au moindre coût |
| coloration | une couleur par sommet, deux voisins jamais de même couleur | un créneau par essai, sans conflit |
| nombre chromatique $\chi$ | nombre minimal de couleurs | nombre minimal de créneaux |
| couplage | arêtes sans sommet commun | affectations opérateur-machine |

> **À retenir** : pour câbler au moindre coût, on cherche un arbre couvrant minimal (Kruskal). Pour séparer des ressources incompatibles, on colore le graphe. Pour affecter sans conflit, on cherche un couplage maximum. Les trois remplacent l'essai de toutes les combinaisons par une méthode pas à pas.

::: facile
On dessine les opérateurs d'un côté.
On dessine les machines de l'autre côté.
On relie un opérateur aux machines qu'il sait conduire.
Un **couplage** donne 1 machine à chaque opérateur, au plus.
:::

# Les formules

## Un arbre à n sommets a n − 1 arêtes

Un arbre à $n$ sommets a exactement $n - 1$ arêtes :

$$\text{arêtes d'un arbre} = n - 1$$

::: demonstration Pourquoi un arbre à n sommets a n − 1 arêtes

**Données.** Un arbre à $n$ sommets ; on pose ses arêtes une à une sur les $n$ postes. Aucune ne crée de cycle, puisque l'arbre n'en a pas.

**Raisonnement.** Démonstration directe : chaque arête sans cycle réunit deux morceaux, jusqu'à n'en laisser qu'un.

Au départ, les $n$ postes sont isolés. Le nombre de morceaux vaut :

$$N_0 = n$$

Une arête qui ne crée pas de cycle relie deux morceaux différents. En effet, dans un même morceau, une chaîne relierait déjà ses deux bouts, et l'arête fermerait un cycle. Chaque arête retire donc 1 morceau ; après $a$ arêtes, il en reste :

$$N_a = n - a$$

Un arbre est connexe : il forme un seul morceau. On cherche $a$ tel que :

$$n - a = 1$$

On isole $a$ :

$$a = n - 1$$

**Conclusion.** Un arbre à $n$ sommets a $n - 1$ arêtes ; une arête de plus fermerait un cycle, une de moins laisserait deux morceaux.

**Source.** [Mathieu Sablik, *Graphe et langage*, université de Toulouse, propositions III.1 et III.3](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf)

:::

**Ce que cela représente.**

- **Données.** Dessin 1 : un arbre à 6 sommets.
- **Méthode.** On compte les arêtes : $6 - 1 = 5$.
- **Résultat.** Dessin 2 : avec $5 + 1 = 6$ arêtes, 4–6 ferme le cycle 3, 4, 6, 5 ; dessin 3 : avec $5 - 1 = 4$ arêtes, {5, 6} est coupé du reste.
- **Interprétation.** $n - 1$ est le seul nombre d'arêtes qui relie tout sans rien payer deux fois.

![1. Un arbre à 6 sommets et 5 arêtes. 2. L'arête 4-6 ajoutée crée le cycle 3, 4, 6, 5 en orange. 3. L'arête 3-5 retirée isole les sommets 5 et 6](img/arb-arbre.svg)

## L'algorithme de Kruskal

Pour trouver l'arbre couvrant minimal, Joseph Kruskal (1956) propose une règle très simple :

1. trier les arêtes par poids croissant ;
2. les prendre dans cet ordre, et garder chaque arête qui **ne crée pas de cycle** avec celles déjà gardées ;
3. s'arrêter dès qu'on a $n - 1$ arêtes.

L'arbre obtenu a le plus petit coût total possible. Prendre à chaque étape la liaison la moins chère qui reste utile ne conduit jamais à une impasse.

::: demonstration Pourquoi Kruskal donne l'arbre le moins cher

**Données.** Un graphe connexe à $n$ sommets, dont chaque arête $e$ a un coût $w(e)$. Kruskal donne l'arbre $K$.

**On cherche.** À montrer qu'aucun arbre couvrant ne coûte moins que $K$.

**Raisonnement.** Démonstration directe : on part d'un arbre de coût minimal et on le transforme en $K$, une arête à la fois, sans jamais augmenter le coût.

**Étape 1, la première différence.** Soit $M$ un arbre couvrant de coût minimal. S'il est égal à $K$, c'est fini. Sinon, on suit les choix de Kruskal jusqu'à la première arête $a$ qui n'est pas dans $M$.

**Étape 2, l'arête à retirer.** On ajoute $a$ à $M$ : cela ferme un cycle. Ce cycle contient une arête $b$ qui n'est pas dans $K$, car $K$ n'a pas de cycle.

**Étape 3, la comparaison.** Les arêtes gardées avant $a$ sont toutes dans $M$, comme $b$ : elles ne forment pas de cycle avec $b$. Kruskal pouvait donc prendre $b$, et il a pris $a$. Comme il trie par coût croissant :

$$w(a) \le w(b)$$

**Étape 4, l'échange.** On remplace $b$ par $a$ dans $M$. On coupe le cycle sans isoler personne : on garde un arbre couvrant $M'$.

:::: calcul Le coût après l'échange

- [3] On retire $b$ et on ajoute $a$ :

  $$W(M') = W(M) - w(b) + w(a)$$

- [4] L'étape 3 donne le signe de l'écart :

  $$w(a) - w(b) \le 0$$

- [1] Le coût n'a donc pas augmenté :

  $$W(M') \le W(M)$$

::::

$M$ était minimal, donc $M'$ l'est aussi. Il a une arête de plus en commun avec $K$. On recommence : après au plus $n - 1$ échanges, on arrive à $K$.

**Conclusion.** $K$ coûte autant qu'un arbre de coût minimal : Kruskal donne le réseau le moins cher.

**Source.** [Mathieu Sablik, *Graphe et langage*, université de Toulouse, partie V.1.3, « Algorithme de Kruskal », proposition V.2](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf)

:::

**Ce que cela représente.**

- **Données.** 5 postes ; à chaque étape, l'arête ajoutée est violette.
- **Méthode.** Arêtes triées $2 \le 3 = 3 \le 4$ ; à l'étape 3, A–B (4) relierait A et B, déjà reliés par A–C–B : elle est refusée (rouge).
- **Résultat.** Étape 4 : $5 - 1 = 4$ arêtes, c'est fini.
- **Interprétation.** Le tri par poids croissant fait passer les liaisons bon marché en premier.

![Kruskal en 4 étapes : 1. B-C (2) ajoutée ; 2. A-C et D-E (3) ajoutées ; 3. A-B (4) refusée car elle fermerait le cycle A, B, C ; 4. C-E (4) ajoutée, 4 arêtes, fin](img/arb-kruskal.svg)

## Les bornes du nombre chromatique

Deux bornes permettent de savoir si une coloration est bonne. On note $k_{\text{clique}}$ la taille du plus grand groupe de sommets reliés deux à deux (une **clique**) et $\Delta$ le plus grand degré du graphe :

$$k_{\text{clique}} \le \chi(G) \le \Delta + 1$$

::: demonstration Les deux bornes du nombre chromatique

**Données.** Un graphe $G$ ; une clique de $k$ sommets ; le plus grand degré $\Delta$.

**Raisonnement.** Démonstration directe : une clique impose une couleur par sommet, et une coloration gloutonne n'utilise jamais plus de $\Delta + 1$ couleurs.

Dans une clique, deux sommets quelconques sont reliés : ils ont des couleurs différentes. Les $k$ sommets demandent donc $k$ couleurs :

$$\chi(G) \ge k$$

On colore ensuite les sommets un par un avec $\Delta + 1$ couleurs. Un sommet a au plus $\Delta$ voisins, qui bloquent au plus $\Delta$ couleurs. Le nombre de couleurs libres pour lui vaut au moins :

$$(\Delta + 1) - \Delta = 1$$

Il reste toujours une couleur, donc $\Delta + 1$ couleurs suffisent :

$$\chi(G) \le \Delta + 1$$

**Conclusion.** $k_{\text{clique}} \le \chi(G) \le \Delta + 1$ : si une coloration utilise autant de couleurs que la plus grande clique, elle est minimale.

**Source.** [Mathieu Sablik, *Graphe et langage*, université de Toulouse, chapitre IV, coloriage : clique et proposition IV.2](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf)

:::

**Ce que cela représente.**

- **Données.** Dessin 1 : un triangle E1, E2, E3 ; dessin 2 : un sommet V de degré 3.
- **Méthode.** Le triangle est une clique : $k_{\text{clique}} = 3$ ; les voisins de V bloquent au plus $\Delta = 3$ couleurs.
- **Résultat.** Il faut au moins 3 créneaux ; avec $\Delta + 1 = 4$ couleurs, une reste libre pour V.
- **Interprétation.** La clique donne le plancher, le plus grand degré le plafond.

![1. Triangle E1, E2, E3 : trois couleurs obligatoires. 2. Un sommet V de degré 3 : ses trois voisins prennent au plus trois couleurs, une quatrième reste libre](img/arb-coloration.svg)

La méthode de **Welsh et Powell** (1967) colore vite :

1. trier les sommets par degré décroissant ;
2. donner la couleur 1 au premier, puis à chaque sommet suivant qui n'est relié à aucun sommet déjà de couleur 1 ;
3. recommencer avec la couleur 2 sur ceux qui restent, et ainsi de suite.

Elle donne une bonne coloration, mais pas toujours la meilleure.

## Agrandir un couplage : la chaîne alternée

Un couplage semble parfois bloqué : un opérateur reste sans machine alors que toutes les machines qu'il sait conduire sont prises.

On cherche alors une **chaîne alternée** : elle part d'un sommet libre, alterne arêtes hors couplage et arêtes du couplage, et finit sur un autre sommet libre. En **inversant** ses arêtes (celles du couplage en sortent, les autres y entrent), on gagne une affectation :

$$|C'| = |C| + 1$$

où $|C|$ est le nombre d'arêtes du couplage. Le mathématicien Claude Berge a montré en 1957 qu'un couplage est maximum exactement quand il n'existe plus de chaîne alternée.

::: demonstration Inverser une chaîne alternée gagne une arête

**Données.** Un couplage $C$ : un ensemble d'arêtes où chaque sommet sert au plus une fois. On note $|C|$ son nombre d'arêtes.

**On cherche.** L'effet d'une chaîne alternée entre deux sommets libres, et ce qui se passe quand il n'y en a plus.

**Raisonnement.** Raisonnement par disjonction de cas : on suppose d'abord qu'une chaîne alternée existe, puis qu'aucune n'existe.

**Cas 1, une chaîne existe.** Elle commence et finit par une arête hors du couplage, puisque ses deux bouts sont libres. Les arêtes alternent : s'il y en a $m$ dans le couplage, il y en a $m + 1$ en dehors.

On inverse la chaîne. Un sommet intérieur touchait une arête du couplage, il en touche toujours une seule : il change juste de partenaire. Les deux bouts étaient libres, ils servent maintenant une fois. Le résultat $C'$ est donc un couplage :

$$|C'| = |C| - m + (m + 1) = |C| + 1$$

**Cas 2, un couplage plus grand existe.** Soit $D$ un couplage avec plus d'arêtes que $C$. On garde les arêtes qui sont dans un seul des deux. Chaque sommet en touche au plus deux, une de chaque : elles forment des chaînes et des cycles où $C$ et $D$ alternent.

Un cycle contient autant d'arêtes de $C$ que de $D$. Comme $D$ en a plus au total, une chaîne contient plus d'arêtes de $D$ que de $C$. Elle commence et finit par une arête de $D$ : ses bouts sont libres pour $C$. C'est une chaîne alternée.

**Conclusion.** Une chaîne alternée gagne une arête. Et s'il n'en reste aucune, aucun couplage ne fait mieux : $C$ est maximum.

**Source.** [Frédéric Havet, *Matching in Graphs*, Inria Sophia Antipolis, chapitre 6, théorème de Berge (1957) (en anglais)](https://www-sop.inria.fr/members/Frederic.Havet/Cours/matching.pdf)

:::

**Ce que cela représente.**

- **Données.** Dessin 1 : seule l'arête y1–x1 est dans le couplage ; x0 et y2 sont libres.
- **Méthode.** La chaîne x0 → y1 → x1 → y2 a 2 arêtes hors couplage et 1 dedans ; on l'inverse : $|C'| = |C| - 1 + 2$.
- **Résultat.** x0–y1 et x1–y2 entrent, y1–x1 sort : $|C'| = 1 + 1 = 2$.
- **Interprétation.** Une chaîne alternée a une arête de plus hors du couplage que dedans : l'inverser en gagne une.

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

Kruskal ressemble à [Dijkstra](graphes-pondere-dijkstra.md) : il prend à chaque tour l'arête la moins chère qui reste utile. On appelle ces méthodes **gloutonnes** : elles font à chaque étape le meilleur choix du moment.

Le choix glouton marche pour Kruskal. Pour la coloration et le couplage, il peut bloquer : on vérifie alors avec les bornes et les chaînes alternées. Toutes ces méthodes reposent sur le tri et la boucle du [fil 5](../fil-5-algorithmique/algorithmique-boucles.md).

L'[ordonnancement PERT](graphes-ordonnancement-pert.md) disait quand faire les tâches ; la coloration dit lesquelles peuvent être faites ensemble.

L'affectation des opérateurs mène à une question plus générale : répartir des ressources limitées (heures machine, matière, personnel) pour gagner le plus ou dépenser le moins. C'est la [programmation linéaire](programmation-lineaire.md), le maillon suivant, qui résout aussi les problèmes d'affectation avec des coûts.

# Exemple travaillé

**Alimenter 5 postes en électricité au moindre coût.** Voici les liaisons possibles entre les postes et leurs coûts, en k€ :

- **Depuis A.** A–B = 4, A–C = 3.
- **Depuis B.** B–C = 2, B–D = 5.
- **Depuis C et D.** C–D = 6, C–E = 4, D–E = 3.

Quel réseau construire ?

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

**Sur le graphe.**

- **Arêtes vertes.** Les 4 liaisons gardées à l'étape 2 : $2 + 3 + 3 + 4 = 12$ k€.
- **Arête rouge en pointillé.** A–B, refusée parce qu'elle fermerait le triangle A, B, C.
- **Arêtes grises.** B–D et C–D n'ont pas servi.
- **Interprétation.** Tous les sommets touchent une arête verte et aucun cycle vert n'existe : c'est un arbre couvrant.

# Pièges classiques

> **Piège classique** : garder une arête qui crée un cycle. Dans l'exemple, garder A–B (4) en plus donnerait 5 arêtes et un coût de 16 k€ : on paie deux fois la liaison entre A, B et C. Avant de garder une arête, on vérifie que ses deux bouts ne sont pas déjà dans le même morceau.

> **Piège n°2** : croire que Welsh-Powell donne toujours le minimum. C'est une méthode rapide, pas une garantie : sur un graphe en « couronne » (deux rangées reliées en zigzag), un ordre malheureux donne 3 couleurs alors que 2 suffisent. Si l'on a autant de couleurs que la plus grande clique, on ne peut pas faire mieux.

> **Piège n°3** : s'arrêter quand l'affectation gloutonne bloque. Donner F à O1 et T à O2 laisse O3 sans machine, mais ce n'est pas le maximum. Une chaîne alternée (exercice 3) réaffecte O1 sur une autre machine et libère F pour O3. Un couplage n'est maximum que lorsqu'il n'y a plus de chaîne alternée.

> **Piège n°4** : relier chaque poste à son voisin le moins cher, et s'arrêter là. Dans l'exemple, cela donne B–C, A–C et D–E : trois liaisons bon marché, mais deux morceaux, {A, B, C} et {D, E}, sans courant de l'un à l'autre. On compte les arêtes : il en faut $n - 1$, ici 4.

> **Piège n°5** : croire que l'arbre couvrant minimal donne les trajets les plus courts. Il rend minimal le **total** des liaisons. Dans l'exemple, l'arbre relie A à B par C, pour un coût de 5, alors que la liaison directe coûte 4. Pour le trajet entre deux postes, il faut [Dijkstra](graphes-pondere-dijkstra.md).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Relier quatre postes

**Difficulté : 1/5**

**Énoncé.** On doit relier quatre postes P, Q, R et S par des câbles. Les liaisons possibles et leurs coûts, en k€, sont : P–Q = 5, P–R = 2, Q–R = 3, Q–S = 4 et R–S = 6.

1. Combien d'arêtes aura le réseau le moins cher ?
2. Appliquer Kruskal. Quel est le coût du réseau ?

**Solution**

1. **Le nombre d'arêtes.** Le réseau le moins cher est un arbre à 4 sommets : $4 - 1 = 3$ arêtes.
2. **Kruskal.** Par coût croissant : P–R (2), Q–R (3), Q–S (4), P–Q (5), R–S (6). On garde P–R, puis Q–R, puis Q–S : on a 3 arêtes, on s'arrête. Coût : $2 + 3 + 4 = 9$ k€.

::: demonstration

**Données.** Cinq liaisons possibles entre 4 postes, de coûts 5, 2, 3, 4 et 6 k€.

**On cherche.** L'arbre couvrant de coût minimal.

**Raisonnement.** Démonstration directe : on applique Kruskal, en refusant toute arête qui fermerait un cycle, jusqu'à $n - 1$ arêtes.

**Étape 1, le tri.** $2 \le 3 \le 4 \le 5 \le 6$ : P–R, Q–R, Q–S, P–Q, R–S.

**Étape 2, les trois premières.** P–R relie deux postes isolés ; Q–R ajoute Q ; Q–S ajoute S. Aucune ne ferme de cycle.

**Étape 3, l'arrêt.** On a $n - 1 = 3$ arêtes : P–Q et R–S ne sont pas examinées. Elles fermeraient d'ailleurs un cycle : P et Q sont déjà reliés par R.

**Étape 4, le coût.**

$$2 + 3 + 4 = 9 \text{ k€}$$

**Conclusion.** Le réseau le moins cher utilise P–R, Q–R et Q–S, pour 9 k€.

:::

```python run
LIAISONS = {("P", "Q"): 5, ("P", "R"): 2, ("Q", "R"): 3, ("Q", "S"): 4, ("R", "S"): 6}

morceau = {p: p for p in "PQRS"}


def chef(poste):
    while morceau[poste] != poste:
        poste = morceau[poste]
    return poste

gardees = []
for (a, b), cout in sorted(LIAISONS.items(), key=lambda item: item[1]):
    if chef(a) != chef(b):
        morceau[chef(a)] = chef(b)
        gardees.append((a, b, cout))
    if len(gardees) == len(morceau) - 1:
        break
print("gardées :", ", ".join(f"{a}-{b} ({c})" for a, b, c in gardees))
print(f"coût : {sum(c for _, _, c in gardees)} k€")
```

![Exercice 1 : postes P, Q, R, S ; liaisons P-Q 5, P-R 2, Q-R 3, Q-S 4, R-S 6 (k€) ; Kruskal garde P-R, Q-R, Q-S (vert), refuse P-Q et R-S (pointillé rouge) ; coût 9 k€](img/arb-kruskal-simple.svg)

**Sur le graphe.**

- **Arêtes vertes.** Les trois liaisons gardées : elles relient les quatre postes sans boucle.
- **Pointillés rouges.** P–Q et R–S fermeraient un cycle avec les arêtes vertes.
- **Interprétation.** La liaison P–Q, plus directe, coûte plus cher que le passage par R.

## Exercice 2 — Planifier des essais sur un banc

**Difficulté : 2/5**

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

::: demonstration

**Données.** Incompatibilités E1–E2, E1–E3, E2–E3, E3–E4, E4–E5.

**Raisonnement.** Démonstration directe : l'encadrement par la clique et le degré maximal, puis une coloration qui atteint la borne basse.

On compte les arêtes qui touchent chaque essai :

$$\deg(E1) = 2, \quad \deg(E2) = 2, \quad \deg(E3) = 3, \quad \deg(E4) = 2, \quad \deg(E5) = 1$$

Le plus grand degré vaut donc :

$$\Delta = 3$$

E1, E2 et E3 sont reliés deux à deux : c'est une clique de taille 3. L'encadrement s'écrit :

$$3 \le \chi(G) \le 3 + 1 = 4$$

Welsh-Powell donne les classes {E3, E5}, {E1, E4} et {E2}. Aucune classe ne contient deux essais reliés : c'est une coloration à 3 couleurs, donc $\chi(G) \le 3$. Avec $\chi(G) \ge 3$ :

$$\chi(G) = 3$$

**Conclusion.** Il faut 3 créneaux, et c'est le minimum fixé par le triangle E1, E2, E3.

:::

```python run
conflicts = [("E1", "E2"), ("E1", "E3"), ("E2", "E3"),
             ("E3", "E4"), ("E4", "E5")]
tests = ["E1", "E2", "E3", "E4", "E5"]
neighbours = {test: set() for test in tests}
for first, second in conflicts:
    neighbours[first].add(second)
    neighbours[second].add(first)
degree = {test: len(neighbours[test]) for test in tests}
order = sorted(tests, key=lambda test: degree[test], reverse=True)

colour_of = {}
colour = 0
while len(colour_of) < len(tests):
    colour += 1
    for test in order:
        if test in colour_of:
            continue
        taken_colours = {colour_of.get(other) for other in neighbours[test]}
        if colour not in taken_colours:
            colour_of[test] = colour

slots = {slot: [test for test in tests if colour_of[test] == slot]
         for slot in range(1, colour + 1)}
print("ordre :", order)
print("créneaux :", slots)
```

![1. Graphe des incompatibilités : E1, E2, E3 en triangle, E3-E4, E4-E5 ; E3 et E5 en bleu, E1 et E4 en orange, E2 en vert. 2. Les créneaux : créneau 1 E3 et E5, créneau 2 E1 et E4, créneau 3 E2](img/arb-graphe-ex1.svg)

**Sur le graphe.**

- **Arêtes.** Chacune relie deux sommets de couleurs différentes : la coloration est correcte.
- **Triangle E1, E2, E3.** Ses trois couleurs sont forcées, ce qui confirme le minimum.
- **Interprétation.** E5 partage le créneau de E3, et E4 celui de E1, parce qu'ils ne sont pas reliés.

## Exercice 3 — Le prix d'une zone interdite

**Difficulté : 3/5**

On reprend l'exemple, mais la liaison C–E est interdite : elle traverserait une zone de stockage.

1. Refaire Kruskal sans C–E.
2. Combien coûte cette contrainte ?

**Solution**

1. Liste triée sans C–E : B–C (2), A–C (3), D–E (3), A–B (4), B–D (5), C–D (6). On garde B–C, A–C et D–E. A–B ferme le cycle A, B, C : on la refuse. B–D relie {A, B, C} à {D, E} : on la garde. On a 4 arêtes : fini.

   $$2 + 3 + 3 + 5 = 13 \text{ k€}$$

2. La contrainte coûte :

   $$13 - 12 = 1 \text{ k€}$$

   B–D (5) remplace C–E (4). Le graphe chiffre le prix d'une contrainte d'implantation en quelques minutes.

::: demonstration

**Données.** Liaisons sans C–E : B–C 2, A–C 3, D–E 3, A–B 4, B–D 5, C–D 6 ; 5 postes.

**Raisonnement.** Démonstration directe : l'algorithme de Kruskal sans l'arête interdite, puis on compare au réseau sans contrainte.

On note $w_e$ le coût d'une arête $e$. Le coût d'un arbre $A$, et le prix de la contrainte entre l'arbre libre $A$ et l'arbre contraint $A'$, valent :

$$W_A = \sum_{e \in A} w_e \qquad \Delta W = W_{A'} - W_A$$

Un arbre couvrant a $5 - 1 = 4$ arêtes. Kruskal garde B–C, A–C, D–E, refuse A–B qui ferme le cycle A, B, C, puis garde B–D. Le coût vaut :

$$2 + 3 + 3 + 5 = 13$$

Sans contrainte, le réseau coûtait 12 k€. L'écart vaut :

$$13 - 12 = 1$$

**Conclusion.** Sans C–E, le réseau le moins cher coûte 13 k€ : la zone interdite coûte 1 k€.

:::

```python run
def kruskal(vertices, links):
    parent = {vertex: vertex for vertex in vertices}

    def root(vertex):
        while parent[vertex] != vertex:
            vertex = parent[vertex]
        return vertex

    kept = []
    for cost, start, end in sorted(links):
        start_root = root(start)
        end_root = root(end)
        if start_root != end_root:
            parent[start_root] = end_root
            kept.append((start, end, cost))
    return kept


links = [(4, "A", "B"), (3, "A", "C"), (2, "B", "C"), (5, "B", "D"),
         (6, "C", "D"), (4, "C", "E"), (3, "D", "E")]
FORBIDDEN = ("C", "E")
links_without_ce = [link for link in links if link[1:] != FORBIDDEN]

networks = (("avec C–E", links), ("sans C–E", links_without_ce))
for label, network in networks:
    tree = kruskal("ABCDE", network)
    total_cost = sum(cost for _, _, cost in tree)
    print(label, ":", tree, "->", total_cost, "k€")
```

![1. Réseau sans C-E (rouge pointillé, interdite) : B-C 2, A-C 3, D-E 3, B-D 5 en vert ; A-B refusée. 2. 12 k€ sans contrainte, 13 k€ avec : la zone coûte 1 k€](img/arb-graphe-ex2.svg)

**Sur le graphe.**

- **Pointillé rouge.** La liaison C–E n'existe plus.
- **Réseau vert.** Il passe par B–D pour atteindre D et E : $2 + 3 + 3 + 5 = 13$ k€.
- **Interprétation.** Seule l'arête qui reliait les deux morceaux a changé.

## Exercice 4 — Ranger six lots dans des fournées

**Difficulté : 3/5**

**Énoncé.** Six lots de pièces L1 à L6 doivent passer au four de traitement thermique. Certains lots ne peuvent pas cuire ensemble (alliages ou températures différents) : L1–L2, L1–L3, L1–L4, L2–L3, L3–L4, L4–L5, L5–L6 et L2–L6. Chaque fournée regroupe des lots compatibles.

1. Donner les degrés et la borne haute $\Delta + 1$.
2. Trouver une clique de 3 lots. Qu'en déduit-on ?
3. Colorer avec Welsh-Powell. Combien de fournées faut-il ?

**Solution**

1. **Les degrés.** L1, L2, L3 et L4 ont le degré 3 ; L5 et L6 le degré 2. Donc $\Delta + 1 = 4$ : 4 fournées suffisent toujours.
2. **La clique.** L1, L2 et L3 sont incompatibles deux à deux : il faut au moins 3 fournées.
3. **Welsh-Powell.** Ordre : L1, L2, L3, L4, L5, L6. Fournée 1 : L1, puis L5. Fournée 2 : L2, puis L4. Fournée 3 : L3, puis L6. Trois fournées, le minimum.

::: demonstration

**Données.** Huit incompatibilités entre six lots.

**On cherche.** Le nombre chromatique $\chi(G)$ et une répartition en fournées.

**Raisonnement.** Démonstration directe : les bornes $k_{\text{clique}} \le \chi(G) \le \Delta + 1$ encadrent la réponse ; une coloration en 3 couleurs atteint la borne basse.

**Étape 1, l'encadrement.** La clique {L1, L2, L3} a 3 sommets et $\Delta = 3$ :

$$3 \le \chi(G) \le 4$$

**Étape 2, la couleur 1.** L1 la prend. L2, L3, L4 sont voisins de L1 ; L5 ne l'est pas : il la prend. L6 est voisin de L5 : non.

**Étape 3, la couleur 2.** L2 la prend. L3 est voisin de L2 ; L4 ne l'est pas : il la prend. L6 est voisin de L2 : non.

**Étape 4, la couleur 3.** L3 la prend, puis L6, qui n'est pas voisin de L3.

**Étape 5, le contrôle.** Chaque incompatibilité relie deux couleurs différentes : par exemple L4–L5 (2 et 1) et L5–L6 (1 et 3).

**Conclusion.** $\chi(G) = 3$ : trois fournées suffisent, {L1, L5}, {L2, L4} et {L3, L6}, et on ne peut pas faire moins.

:::

```python run
INCOMPATIBLES = [("L1", "L2"), ("L1", "L3"), ("L1", "L4"), ("L2", "L3"),
                 ("L3", "L4"), ("L4", "L5"), ("L5", "L6"), ("L2", "L6")]

voisins = {}
for a, b in INCOMPATIBLES:
    voisins.setdefault(a, set()).add(b)
    voisins.setdefault(b, set()).add(a)
ordre = sorted(voisins, key=lambda lot: (-len(voisins[lot]), lot))
print(f"ordre de Welsh-Powell : {', '.join(ordre)} ; Δ + 1 = {max(len(v) for v in voisins.values()) + 1}")
couleur = {}
numero = 0
while len(couleur) < len(voisins):
    numero += 1
    for lot in ordre:
        if lot not in couleur and all(couleur.get(v) != numero for v in voisins[lot]):
            couleur[lot] = numero
for k in range(1, numero + 1):
    print(f"fournée {k} : {', '.join(l for l in ordre if couleur[l] == k)}")
print(f"coloration valide : {'oui' if all(couleur[a] != couleur[b] for a, b in INCOMPATIBLES) else 'non'}")
```

![Exercice 4 : six lots L1 à L6 ; incompatibilités L1-L2, L1-L3, L1-L4, L2-L3, L3-L4, L4-L5, L5-L6, L2-L6 ; coloration en 3 fournées : bleu {L1, L5}, orange {L2, L4}, vert {L3, L6} ; triangle L1, L2, L3 : il faut au moins 3 fournées](img/arb-fours.svg)

**Sur le graphe.**

- **Couleurs.** Une couleur par fournée ; aucun trait ne relie deux lots de même couleur.
- **Triangle L1, L2, L3.** Ses trois lots ont trois couleurs différentes : c'est la clique qui impose 3 fournées.
- **Interprétation.** La borne haute dit 4 fournées, la clique dit 3 ; Welsh-Powell atteint 3, donc c'est optimal.

## Exercice 5 — Une chaîne alternée plus longue

**Difficulté : 4/5**

**Énoncé.** Quatre opérateurs O1 à O4 doivent tenir quatre postes P1 à P4. O1 sait tenir P1 et P2 ; O2 seulement P1 ; O3 P2 et P3 ; O4 P3 et P4. Le chef d'équipe affecte d'abord O1 à P1, O3 à P2 et O4 à P3.

1. Pourquoi O2 reste-t-il sans poste ?
2. Trouver une chaîne alternée qui part de O2.
3. L'inverser et donner l'affectation obtenue. Est-elle la meilleure possible ?

**Solution**

1. **Le blocage.** O2 ne sait tenir que P1, déjà pris par O1. P4 reste libre, mais O2 ne sait pas le tenir.
2. **La chaîne.** O2 → P1 (hors couplage) → O1 (dans le couplage) → P2 (hors) → O3 (dans) → P3 (hors) → O4 (dans) → P4 (hors), qui est libre.
3. **L'inversion.** Les 4 arêtes hors couplage y entrent, les 3 du couplage en sortent : O2–P1, O1–P2, O3–P3, O4–P4. Les 4 opérateurs ont un poste : on ne peut pas faire mieux.

::: demonstration

**Données.** Compétences O1 : P1, P2 ; O2 : P1 ; O3 : P2, P3 ; O4 : P3, P4. Couplage de départ $C$ = {O1–P1, O3–P2, O4–P3}, donc $|C| = 3$.

**On cherche.** Un couplage de 4 arêtes.

**Raisonnement.** Démonstration directe : on construit une chaîne alternée d'un sommet libre à un autre ; l'inverser ajoute une arête au couplage, d'après le théorème de Berge.

**Étape 1, les sommets libres.** O2 n'est dans aucune arête de $C$, ni P4.

**Étape 2, la chaîne.** On part de O2 par une arête hors de $C$, et on revient chaque fois par l'arête de $C$ du poste atteint :

- **La chaîne.** O2 → P1 → O1 → P2 → O3 → P3 → O4 → P4.
- **Hors de $C$.** O2–P1, O1–P2, O3–P3 et O4–P4 : 4 arêtes.
- **Dans $C$.** P1–O1, P2–O3 et P3–O4 : 3 arêtes.

**Étape 3, l'inversion.**

$$|C'| = |C| - 3 + 4 = 3 + 1 = 4$$

**Étape 4, le maximum.** Il n'y a que 4 opérateurs : un couplage ne peut pas dépasser 4 arêtes.

**Conclusion.** L'affectation O2–P1, O1–P2, O3–P3, O4–P4 occupe tous les opérateurs ; elle est maximale.

:::

```python run
SAIT = {"O1": ["P1", "P2"], "O2": ["P1"], "O3": ["P2", "P3"], "O4": ["P3", "P4"]}
DEPART = {"O1": "P1", "O3": "P2", "O4": "P3"}


def augmenter(couplage, operateur, vus):
    """Cherche une chaîne alternée depuis l'opérateur libre."""
    for poste in SAIT[operateur]:
        if poste in vus:
            continue
        vus.add(poste)
        titulaire = next((o for o, p in couplage.items() if p == poste), None)
        if titulaire is None or augmenter(couplage, titulaire, vus):
            couplage[operateur] = poste
            return True
    return False

couplage = dict(DEPART)
print(f"départ : {len(couplage)} affectations ; libre : {', '.join(o for o in SAIT if o not in couplage)}")
for operateur in SAIT:
    if operateur not in couplage:
        augmenter(couplage, operateur, set())
print("après la chaîne :", ", ".join(f"{o}-{p}" for o, p in sorted(couplage.items())))
print(f"{len(couplage)} affectations sur {len(SAIT)} opérateurs")
```

![Exercice 5 : opérateurs O1 à O4, postes P1 à P4 ; compétences O1 : P1, P2 ; O2 : P1 ; O3 : P2, P3 ; O4 : P3, P4. 1. Affectation gloutonne O1-P1, O3-P2, O4-P3 (vert) : O2 reste seul. 2. Chaîne alternée O2, P1, O1, P2, O3, P3, O4, P4 inversée : O2-P1, O1-P2, O3-P3, O4-P4, quatre affectations](img/arb-affectation.svg)

**Sur le graphe.**

- **Dessin 1.** Trois traits verts ; O2 (violet) et P4 (orange) n'ont pas de trait vert.
- **Dessin 2.** La chaîne inversée : chaque opérateur glisse d'un poste vers le bas, et O2 prend P1.
- **Interprétation.** La chaîne traverse tout l'îlot : un seul opérateur bloqué peut obliger à déplacer tous les autres.

## Exercice 6 — Affecter les opérateurs d'un îlot

**Difficulté : 4/5**

Un îlot d'usinage a trois machines : une fraiseuse F, un tour T et un centre multi-axes M. Trois opérateurs sont présents : O1 (fraiseur) sait conduire F et M ; O2 (tourneur) sait conduire T et M ; O3 (polyvalent) sait conduire F et T.

![L'îlot d'usinage : fraiseuse F, tour T, centre multi-axes M ; O1 fraiseur sait conduire F et M, O2 tourneur T et M, O3 polyvalent F et T](img/arb-atelier.svg)

1. Dessiner le graphe opérateurs-machines.
2. Le chef d'équipe affecte d'abord O1 à F et O2 à T. Que se passe-t-il pour O3 ?
3. Trouver une chaîne alternée et en déduire une affectation des trois opérateurs.

**Solution**

1. Six arêtes : O1–F, O1–M, O2–T, O2–M, O3–F, O3–T. Chaque opérateur a le degré 2.

2. F et T sont prises, et O3 ne sait conduire que F et T : il reste sans machine. Le couplage a 2 arêtes, alors que M est libre.

3. On part de O3 (libre). Il est relié à F (hors couplage) ; F est affectée à O1 (dans le couplage) ; O1 est relié à M (hors couplage), et M est libre.

   La chaîne O3 → F → O1 → M est alternée. On l'inverse : O1–F sort, O3–F et O1–M entrent. Le nouveau couplage est O1 → M, O2 → T, O3 → F :

   $$|C'| = 2 + 1 = 3$$

   Les trois opérateurs travaillent, aucune machine n'en a deux. C'est le maximum, car il n'y a que 3 machines.

::: demonstration

**Données.** Arêtes O1–F, O1–M, O2–T, O2–M, O3–F, O3–T ; couplage de départ $C = \{O1–F, O2–T\}$.

**Raisonnement.** Démonstration directe : une chaîne alternée augmente le couplage d'une arête, et le nombre de machines borne sa taille.

Le couplage de départ a 2 arêtes :

$$|C| = 2$$

La chaîne O3 → F → O1 → M part de O3 (libre) et finit en M (libre). Elle a 2 arêtes hors de $C$ (O3–F, O1–M) et 1 arête de $C$ (F–O1).

L'inversion retire 1 arête et en ajoute 2 :

$$|C'| = 2 - 1 + 2 = 3$$

Un couplage ne peut pas avoir plus d'arêtes qu'il n'y a de machines :

$$|C'| \le 3$$

**Conclusion.** Le couplage O1 → M, O2 → T, O3 → F a 3 arêtes : il est maximum.

:::

```python run
can_drive = {"O1": ["F", "M"], "O2": ["T", "M"], "O3": ["F", "T"]}
operator_of = {}


def assign(operator, visited):
    """Give a machine to operator, moving others along an alternating chain."""
    for machine in can_drive[operator]:
        if machine not in visited:
            visited.add(machine)
            is_free = machine not in operator_of
            if is_free or assign(operator_of[machine], visited):
                operator_of[machine] = operator
                return True
    return False


for operator in ("O1", "O2", "O3"):
    assign(operator, set())

machine_of = {operator: machine for machine, operator in operator_of.items()}
print(dict(sorted(machine_of.items())))
print("affectations :", len(operator_of))
```

![1. Couplage glouton : O1-F et O2-T en orange, O3 bloqué en rouge ; chaîne alternée O3, F, O1, M en bleu pointillé. 2. Après inversion : O1-M, O2-T, O3-F en orange, trois affectations](img/arb-graphe-ex3.svg)

**Sur le graphe.**

- **Dessin 1.** Les arêtes orange sont l'affectation de la question 2 ; O3, en rouge, n'a aucune arête vers une machine libre.
- **Chaîne bleue en pointillé.** Elle part de O3, passe par F et O1, et arrive à M.
- **Dessin 2.** La chaîne inversée : trois arêtes orange sans sommet commun.
- **Interprétation.** La polyvalence de O1 (il sait conduire M) débloque l'îlot : le graphe montre où une formation rapporte le plus.

## Exercice 7 — Câbler l'atelier depuis l'armoire (exercice pivot : implantation)

**Difficulté : 5/5**

**Énoncé.** Une armoire électrique G doit alimenter cinq machines A, B, C, D et E. Le plan donne leurs positions dans un repère en mètres. Les câbles vont en ligne droite, sous le plancher technique, et coûtent 45 € le mètre posé.

![Exercice 7 : plan de l'atelier, repère en mètres ; armoire G (0 ; 0) ; machines A (3 ; 4), B (9 ; 4), C (9 ; 12), D (0 ; 12), E (15 ; 12) ; câble à 45 € le mètre, boîte de dérivation à 150 €](img/arb-plan.svg)

Deux solutions sont possibles. L'**étoile** tire un câble de G vers chaque machine. L'**arbre** relie les machines entre elles ; chaque machine où le courant repart vers une autre demande une boîte de dérivation à 150 €.

**Rappel.** La [distance dans un repère orthonormé](../fil-2-geometrie-vecteurs/reperes-vecteurs.md) : $AB = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}$, conséquence du [théorème de Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md).

1. Calculer les longueurs de l'étoile, puis son coût.
2. Calculer les distances utiles entre points, puis appliquer Kruskal aux 6 points. Quel arbre obtient-on ?
3. Combien de boîtes de dérivation faut-il ? Quel est le coût de l'arbre ?
4. Quelle solution retenir ?

**Solution**

1. **L'étoile.** $GA = 5$, $GB = \sqrt{97} \approx 9{,}85$, $GC = 15$, $GD = 12$ et $GE = \sqrt{369} \approx 19{,}21$ m. Total : 61,06 m, soit $61{,}06 \times 45 \approx 2\,747{,}62$ €.
2. **Kruskal.** Les plus petites distances sont GA = 5, AB = 6, CE = 6, BC = 8, AD $= \sqrt{73} \approx 8{,}54$, CD = 9. On garde GA, AB, CE, BC et AD : 5 arêtes pour 6 points, on s'arrête. Longueur : 33,54 m.
3. **Les boîtes et le coût.** Le courant repart de A (vers B et D), de B (vers C) et de C (vers E) : 3 boîtes. Coût : $33{,}54 \times 45 + 3 \times 150 \approx 1\,959{,}48$ €.
4. **Le choix.** L'arbre coûte environ 788 € de moins que l'étoile, boîtes comprises.

::: demonstration

**Données.** G (0 ; 0), A (3 ; 4), B (9 ; 4), C (9 ; 12), D (0 ; 12), E (15 ; 12) ; 45 € par mètre ; 150 € par boîte.

**On cherche.** Le coût de l'étoile et celui de l'arbre de Kruskal.

**Raisonnement.** Démonstration directe : la formule de la distance donne le poids de chaque liaison ; Kruskal donne l'arbre de longueur minimale ; les degrés donnent le nombre de boîtes.

**Étape 1, les formules.** La distance entre deux machines $M$ et $N$ suit le théorème de Pythagore :

$$MN = \sqrt{(x_N - x_M)^2 + (y_N - y_M)^2}$$

Un réseau de longueur $L$ avec $b$ boîtes, à $p$ euros le mètre et $q$ euros la boîte, coûte :

$$K = p \, L + q \, b$$

**Étape 2, deux distances de l'étoile.**

$$GB = \sqrt{9^2 + 4^2} = \sqrt{97} \approx 9{,}85 \qquad GE = \sqrt{15^2 + 12^2} = \sqrt{369} \approx 19{,}21$$

Avec $GA = 5$, $GC = \sqrt{81 + 144} = 15$ et $GD = 12$, l'étoile mesure $5 + 9{,}85 + 15 + 12 + 19{,}21 \approx 61{,}06$ m.

**Étape 3, le tri des liaisons.** Parmi les 15 paires, les plus courtes sont, en mètres : GA 5, AB 6, CE 6, BC 8, AD 8,54 et CD 9. Pour AD, le calcul est :

$$\sqrt{(0 - 3)^2 + (12 - 4)^2} = \sqrt{73} \approx 8{,}54$$

**Étape 4, Kruskal.** GA, AB et CE ne ferment aucun cycle. BC relie {G, A, B} à {C, E}. AD ajoute D. On a $6 - 1 = 5$ arêtes : on s'arrête.

**Étape 5, la longueur de l'arbre.**

$$5 + 6 + 6 + 8 + \sqrt{73} \approx 33{,}54 \text{ m}$$

**Étape 6, les boîtes.** Une machine de degré 2 ou plus dans l'arbre renvoie le courant : A (degré 3), B (degré 2) et C (degré 2). D et E sont des feuilles. Il faut 3 boîtes.

**Étape 7, les coûts.**

$$33{,}54 \times 45 + 3 \times 150 \approx 1\,509{,}48 + 450 = 1\,959{,}48 \text{ €}$$

L'étoile coûte $61{,}06 \times 45 \approx 2\,747{,}62$ €.

**Conclusion.** L'arbre de Kruskal, de 33,54 m avec 3 boîtes, coûte 1 959,48 € contre 2 747,62 € pour l'étoile : il fait économiser environ 788 €.

:::

```python run
from itertools import combinations
from math import dist

POINTS = {"G": (0, 0), "A": (3, 4), "B": (9, 4), "C": (9, 12), "D": (0, 12), "E": (15, 12)}
CABLE = 45          # € par mètre posé
BOX = 150           # € par boîte de dérivation
SOURCE = "G"


def fr(value):
    return f"{value:,.2f}".replace(",", " ").replace(".", ",")

star = sum(dist(POINTS[SOURCE], POINTS[m]) for m in POINTS if m != SOURCE)
print(f"étoile : {fr(star)} m, {fr(star * CABLE)} €")

edges = sorted((dist(POINTS[a], POINTS[b]), a, b) for a, b in combinations(POINTS, 2))
group = {p: p for p in POINTS}


def root(p):
    while group[p] != p:
        p = group[p]
    return p

tree = []
for length, a, b in edges:
    if root(a) != root(b):
        group[root(a)] = root(b)
        tree.append((a, b, length))
length = sum(l for _, _, l in tree)
degree = {p: sum(p in (a, b) for a, b, _ in tree) for p in POINTS}
boxes = [p for p in POINTS if p != SOURCE and degree[p] >= 2]
cost = length * CABLE + len(boxes) * BOX
print("arbre :", ", ".join(f"{a}{b} {fr(l)}" for a, b, l in tree))
print(f"longueur {fr(length)} m ; boîtes en {', '.join(boxes)} ; coût {fr(cost)} €")
print(f"économie : {fr(star * CABLE - cost)} €")
```

![Exercice 7 : 1. arbre de Kruskal : G-A 5 m, A-B 6 m, C-E 6 m, B-C 8 m, A-D 8,54 m, total 33,54 m, boîtes de dérivation en A, B et C ; 1 959,48 €. 2. Étoile depuis G : 5 + 9,85 + 15 + 12 + 19,21 = 61,06 m ; 2 747,62 €](img/arb-plan-graphe.svg)

**Sur le graphe.**

- **Arbre vert.** Les 5 liaisons de Kruskal ; les machines orange A, B et C portent une boîte.
- **Étoile bleue.** Cinq câbles partent de G ; celui de E, le plus long, mesure 19,21 m.
- **Interprétation.** L'arbre profite de la proximité des machines entre elles ; l'étoile repart chaque fois de l'armoire.

**Décision : on câble l'atelier selon l'arbre de Kruskal, pour 1 959,48 € ; il économise environ 788 € par rapport à l'étoile, boîtes de dérivation comprises.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Les questions 1 et 2 portent sur quatre postes. Les liaisons possibles coûtent, en k€ : A–B = 1, B–C = 2, A–C = 3, C–D = 5 et B–D = 6.

1. Quelles liaisons Kruskal garde-t-il, et quel est le coût total ?
2. Pourquoi refuse-t-il A–C, alors qu'elle coûte moins cher que C–D ?
3. Quatre essais sont incompatibles deux à deux. Combien de créneaux faut-il au minimum ?
4. Un opérateur reste sans machine : toutes celles qu'il sait conduire sont prises. Que cherche-t-on avant de conclure ?
5. Cette question vient du cours sur l'ordonnancement. Deux essais demandent le même banc, et l'un des deux a de la marge. Lequel décale-t-on ?

**Solution**

1. **A–B, B–C et C–D, pour 1 + 2 + 5 = 8 k€.** Quatre postes demandent 4 − 1 = 3 liaisons. À revoir : [L'algorithme de Kruskal](#l-algorithme-de-kruskal).
2. **Elle fermerait un cycle.** A et C sont déjà reliés par B. Construire A–C ne relierait aucun poste de plus. À revoir : [Un arbre à n sommets a n − 1 arêtes](#un-arbre-a-n-sommets-a-n-1-aretes).
3. **Quatre créneaux.** Les quatre essais forment une clique : chacun a sa propre couleur. À revoir : [Les bornes du nombre chromatique](#les-bornes-du-nombre-chromatique).
4. **Une chaîne alternée.** Elle part de l'opérateur libre et finit sur une machine libre. L'inverser donne une affectation de plus. À revoir : [Agrandir un couplage](#agrandir-un-couplage-la-chaine-alternee).
5. **Celui qui a de la marge.** Décaler une tâche critique retarderait la fin du projet. À revoir : [ordonnancement et PERT](graphes-ordonnancement-pert.md).

## L'essentiel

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
| Relier quelques postes au moindre coût | Kruskal sur une petite liste | Exercice 1 |
| Chiffrer une contrainte d'implantation | refaire Kruskal sans l'arête, comparer | Exercice 3 |
| Planifier des ressources incompatibles | Welsh-Powell, une couleur par créneau | Exercice 2 |
| Prouver qu'une coloration est minimale | clique de même taille | Exercice 4 |
| Savoir si la coloration est minimale | comparer à la plus grande clique | Les formules |
| Affecter opérateurs et machines | couplage, puis chaînes alternées | Exercice 6 |
| Débloquer une affectation | chaîne alternée longue, inversée | Exercice 5 |
| Câbler depuis un plan | distances par Pythagore, puis Kruskal | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Mathieu Sablik, *Graphe et langage*, université de Toulouse](https://www.math.univ-toulouse.fr/~msablik/CoursIUT/Graphe/GrapheNotes.pdf) : preuves « Pourquoi un arbre à n sommets a n − 1 arêtes », « Pourquoi Kruskal donne l'arbre le moins cher », « Les deux bornes du nombre chromatique ».
- [Frédéric Havet, *Matching in Graphs*, Inria Sophia Antipolis (en anglais)](https://www-sop.inria.fr/members/Frederic.Havet/Cours/matching.pdf) : preuve « Inverser une chaîne alternée gagne une arête ».

## Vidéos et liens

- [D. Müller, introduction à la théorie des graphes : arbres, coloration, couplages (PDF)](https://www.apprendre-en-ligne.net/graphes/graphes.pdf)
- [Annuaire des sites de mathématiques (cours, exercices, annales)](../parcours/ressources.md)
