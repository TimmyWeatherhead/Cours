---
id: Timmy-MAT-GRA-GPON-001
titre: Graphes pondérés et plus court chemin : l'algorithme de Dijkstra
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, graphes, graphe pondéré, plus court chemin, Dijkstra, algorithme]
ordre: 4
resume: Quand chaque liaison a une longueur, un temps ou un coût, l'algorithme de Dijkstra trouve le trajet le moins cher en remplissant un tableau, tour après tour. Le plus court chemin n'est pas toujours le plus direct.
---

> **Fil rouge 6 (graphes & réseaux)** · **Vient de** : [chaînes, cycles et connexité](graphes-chaines-cycles-euler.md) · [algorithmique et boucles](../fil-5-algorithmique/algorithmique-boucles.md) (fil 5) · **Sert à** : [ordonnancement, PERT](graphes-ordonnancement-pert.md) (BUT), [arbres couvrants et réseaux](graphes-applications-industrielles.md) (BUT)

> **Programme officiel** · Programme de mathématiques expertes de terminale générale (BO spécial n° 8 du 25 juillet 2019) · graphes et matrices : chaîne et longueur d'une chaîne (nombre d'arêtes), graphe orienté pondéré associé à une chaîne de Markov ; programme de spécialité (même BO) · algorithmique : boucle, liste · le graphe pondéré par des distances, la longueur d'une chaîne comme somme des poids, le plus court chemin et l'algorithme de Dijkstra n'y figurent pas, ni au programme de numérique et sciences informatiques (même BO), qui demande seulement de chercher un chemin : ce cours est un approfondissement, qui prépare le PERT du BUT

**À la fin de ce cours, vous saurez :**

- dérouler l'algorithme de Dijkstra dans un tableau et lire le chemin (exercices 1 et 2) ;
- dire quand il se trompe, à cause d'un poids négatif (exercice 3) ;
- refaire un trajet quand une allée ferme ou qu'un passage est imposé (exercices 4 et 5) ;
- programmer le trajet le plus rapide d'une machine (exercice 6) ;
- choisir un trajet quand une durée dépend du hasard (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Des arêtes qui ont un poids

<!-- zone-niveau aretes-poids : Seconde → Terminale -->
::: niveau Seconde
Dans un atelier, le magasin M et les postes A, B, C, D et le contrôle K sont reliés par des allées. Les allées n'ont pas toutes la même longueur : du magasin au poste A, il y a 3 m ; au poste B, 6 m.

On fait un plan simplifié : un point par poste, un trait par allée, et on écrit la longueur de l'allée sur son trait. Ce nombre s'appelle le **poids** de l'allée. Il peut être une distance (ici en m), un temps ou un coût en euros ; il est toujours positif ou nul.

Un tel dessin s'appelle un **graphe pondéré** : les points sont des **sommets**, les traits des **arêtes**. Les graphes ne sont pas au programme de Seconde ; ils sont étudiés en Terminale, dans l'option mathématiques expertes. Pour ce cours, il suffit de lire le dessin comme un plan.
:::

::: niveau Première
Dans un atelier, le magasin M et les postes A, B, C, D et le contrôle K sont reliés par des allées. Les allées n'ont pas toutes la même longueur : du magasin au poste A, il y a 3 m ; au poste B, 6 m.

On fait un plan simplifié : un point par poste, un trait par allée, et on écrit la longueur de l'allée sur son trait : c'est le **poids** de l'allée. Il peut être une distance, un temps ou un coût en euros ; il est toujours positif ou nul.

En Python, les huit allées tiennent dans une **liste** : chaque élément donne les deux extrémités de l'allée et sa longueur, par exemple `[("M", "A", 3), ("M", "B", 6), ("A", "B", 2), ...]`.

Un tel dessin s'appelle un **graphe pondéré** : les points sont des **sommets**, les traits des **arêtes**. Les graphes ne sont pas au programme de Première ; ils sont étudiés en Terminale, dans l'option mathématiques expertes. Pour ce cours, il suffit de lire le dessin comme un plan.
:::

::: niveau Terminale
Dans les cours précédents, une arête existait ou n'existait pas. Dans un atelier, les allées n'ont pas toutes la même longueur : du magasin au poste A, il y a 3 m ; au poste B, 6 m.

On écrit ce nombre sur l'arête : c'est son **poids**. Un graphe dont les arêtes portent un poids s'appelle un **graphe pondéré**. Le poids peut être une distance, un temps ou un coût en euros ; ici, il est toujours positif ou nul.
:::

![1. Plan de l'atelier : magasin M, postes A, B, C, D et contrôle K, reliés par des allées de 1 à 6 m. 2. Le graphe pondéré : M-A 3, M-B 6, A-B 2, A-C 5, B-C 1, B-D 4, C-K 2, D-K 3](img/dij-pondere.svg)

<!-- zone-niveau longueur-chaine : Seconde → Terminale -->
::: niveau Seconde
Un **trajet** va de poste en poste en suivant des allées. Sa longueur est la **somme** des longueurs des allées traversées. Par exemple, le trajet M → A → B → C → K mesure $3 + 2 + 1 + 2 = 8$ m.

La question naturelle est : quel est le trajet le moins long de M à K ?
:::

::: niveau Première
Un **trajet** va de poste en poste en suivant des allées. Sa longueur est la **somme** des poids des allées traversées.

Pour le trajet M → A → B → C → K, les poids forment la liste `[3, 2, 1, 2]` et `sum([3, 2, 1, 2])` donne $3 + 2 + 1 + 2 = 8$ m.

En Terminale, dans l'option mathématiques expertes, un tel trajet s'appellera une **chaîne**, et sa longueur y sera son nombre d'arêtes : 4 pour M → A → B → C → K. Dans ce cours, « longueur » a un autre sens : la somme des poids, ici 8 m.

La question naturelle est : quel est le trajet le moins long de M à K ?
:::

::: niveau Terminale
Au programme de mathématiques expertes, la **longueur d'une chaîne** est son nombre d'arêtes : la chaîne M → A → B → C → K a pour longueur 4.

Dans ce cours, sur un graphe pondéré, la longueur d'une chaîne est la **somme des poids** de ses arêtes : $3 + 2 + 1 + 2 = 8$ m. C'est toujours ce second sens que « longueur » a dans la suite.

La question naturelle est : quel est le trajet le moins long de M à K ?
:::

::: facile
Les allées d'un atelier ont des longueurs différentes.
On écrit la longueur sur chaque arête.
Ce nombre s'appelle le **poids**.
On cherche le trajet le plus court.
:::

## Le plus court n'est pas le plus direct

<!-- zone-niveau plus-court-direct : Seconde → Terminale -->
::: niveau Seconde
Sur le dessin, l'allée M–B (6 m) semble le moyen le plus rapide d'atteindre B. Pourtant le détour M → A → B ne fait que $3 + 2 = 5$ m : le chemin direct n'est pas toujours le plus court.

De M à K, sans repasser deux fois par le même poste, il y a 7 trajets. Le plus court fait 8 m : M → A → B → C → K. Le plus long fait 16 m : M → A → C → B → D → K. Ici, on peut encore tous les écrire.

Mais dès qu'il y a quelques postes de plus, il en existe des dizaines, puis bien davantage : les essayer tous à la main devient impossible. Il faut une **méthode**, c'est-à-dire un **algorithme**, qui trouve à coup sûr le meilleur trajet sans tout essayer.
:::

::: niveau Première
Sur le dessin, l'allée M–B (6 m) semble le moyen le plus rapide d'atteindre B. Pourtant le détour M → A → B ne fait que $3 + 2 = 5$ m : le chemin direct n'est pas toujours le plus court.

De M à K, sans repasser deux fois par le même poste, il y a 7 trajets. Leurs longueurs, en mètres, forment la liste `[8, 9, 10, 12, 13, 15, 16]`. Son plus petit élément est 8. Ici, on peut encore tous les écrire.

Mais le nombre de trajets grandit très vite avec le nombre de postes : les énumérer devient impossible. Il faut un **algorithme** qui trouve à coup sûr le meilleur trajet sans tout essayer.
:::

::: niveau Terminale
Sur le dessin, l'allée M–B (6 m) semble le moyen le plus rapide d'atteindre B. Pourtant le détour M → A → B ne fait que 3 + 2 = 5 m.

Essayer tous les trajets à la main devient vite impossible : il en existe des dizaines dès qu'il y a quelques postes. Il faut une **méthode** qui trouve à coup sûr le meilleur, sans tout essayer.
:::

::: facile
Le chemin direct peut être plus long.
Un détour peut être plus court.
Essayer tous les chemins prend trop de temps.
Il faut une **méthode**.
:::

## La marée de certitude

<!-- zone-niveau maree-certitude : Seconde → Terminale -->
::: niveau Seconde
L'algorithme d'Edsger Dijkstra (1959) avance comme une marée qui monte depuis le départ. Chaque poste reçoit un **coût provisoire** : la plus petite longueur trouvée jusqu'ici pour y aller depuis M. Au début, M vaut 0 et les autres postes valent $\infty$ (« pas encore atteint »).

C'est une **boucle non bornée** (`while`), comme au cours sur les boucles : **tant qu'il reste** des postes non visités, on fait un tour.

- **Choisir.** On prend le poste non visité qui a le plus petit coût provisoire ; son coût devient **définitif**.
- **Mettre à jour.** Pour chaque voisin, on compare son coût à « coût du poste choisi + longueur de l'allée », et on garde le plus petit. Au deuxième tour, on choisit A (3) ; B valait 6, mais $3 + 2 = 5$ est plus petit : B prend la valeur 5.

La zone des coûts définitifs grandit d'un poste à chaque tour.
:::

::: niveau Première
L'algorithme d'Edsger Dijkstra (1959) avance comme une marée qui monte depuis le départ. Chaque sommet reçoit un **coût provisoire** : la plus petite longueur trouvée jusqu'ici depuis M. Au début, M vaut 0 et les autres valent $\infty$ (« pas encore atteint »).

C'est une boucle non bornée : **tant qu'il reste** des sommets non visités, on fait un tour.

- **Choisir.** On prend le sommet non visité de plus petit coût provisoire ; son coût devient **définitif**.
- **Mettre à jour.** Pour chaque voisin, on compare son coût à « coût du sommet choisi + poids de l'arête » et on garde le plus petit. Au deuxième tour, on choisit A (3) ; on écrit l'affectation $\text{coût}(B) \leftarrow 5$, car $3 + 2 = 5 < 6$.

La zone des coûts définitifs grandit d'un sommet à chaque tour.
:::

::: niveau Terminale
L'algorithme d'Edsger Dijkstra (1959) avance comme une marée qui monte depuis le départ. Au début, on connaît un seul coût sûr : celui du départ, 0.

À chaque tour, on choisit le sommet non encore visité dont le coût provisoire est **le plus petit**. On déclare ce coût **définitif**, puis on regarde si passer par ce sommet améliore ses voisins. La zone des coûts définitifs grandit d'un sommet à chaque tour.
:::

![Quatre tours de Dijkstra depuis M : après le tour 1, M est vert (0), A et B sont orange (3 et 6) ; au tour 2, A devient vert, B descend à 5 et C vaut 8 ; au tour 3, B devient vert, C descend à 6 et D vaut 9 ; au tour 4, C devient vert et K vaut 8](img/dij-maree.svg)

```mermaid
flowchart TB
    S["Départ : coût 0<br/>les autres : ∞"] --> T["Choisir le plus petit<br/>coût non visité"]
    T --> U["Le marquer visité :<br/>coût définitif"]
    U --> V["Mettre à jour<br/>ses voisins"]
    V --> W{"Reste-t-il<br/>des sommets ?"}
    W -->|"oui"| T
    W -->|"non"| F["Tableau final :<br/>tous les plus courts"]
```

::: facile
La méthode de **Dijkstra** part du départ.
À chaque tour, elle prend le sommet le plus proche.
Sa distance devient sûre.
Elle avance comme la mer qui monte.
:::

## Le vocabulaire

| Terme | Rôle | Dans le tableau |
|---|---|---|
| poids $w$ | longueur, temps ou coût d'une arête | lu sur le graphe |
| coût provisoire | meilleur coût trouvé jusqu'ici | un nombre dans la colonne du sommet |
| sommet visité | son coût est définitif | case en gras, on n'y touche plus |
| prédécesseur | le sommet d'où l'on arrive au meilleur coût | noté entre parenthèses |
| tour (itération) | un passage dans la boucle | une ligne du tableau |

> **À retenir** : Dijkstra est une boucle qui choisit à chaque tour le sommet non visité le moins cher, le déclare définitif, puis met à jour ses voisins. Elle ne marche qu'avec des poids positifs ou nuls, et le chemin se lit à la fin en remontant les prédécesseurs.

# Les formules

## La mise à jour d'un voisin

Quand on vient de marquer le sommet $S$, on regarde chacun de ses voisins $V$ non visités. Passer par $S$ pour atteindre $V$ coûte le coût de $S$ plus le poids de l'arête $S$–$V$. Si c'est mieux que le coût provisoire de $V$, on le remplace :

$$\text{coût}(V) \leftarrow \min\big(\text{coût}(V) \,;\, \text{coût}(S) + w(S, V)\big)$$

La flèche $\leftarrow$ veut dire « prend la valeur », comme une affectation en Python. Si le minimum a changé, le **prédécesseur** de $V$ devient $S$ : on note d'où vient le meilleur chemin.

::: demonstration La mise à jour garde le meilleur chemin connu

**Données.** Un graphe à poids positifs ou nuls, un départ $M$. On note $c(V)$ le coût provisoire de $V$ : c'est le coût d'un chemin connu de $M$ à $V$, ou $\infty$ si on n'en connaît aucun. On note $\delta(V)$ le coût du plus court chemin.

**On cherche.** À montrer que la mise à jour ne perd jamais un bon chemin et n'annonce jamais un coût impossible.

**Raisonnement.** Démonstration directe : on compare les deux seuls chemins connus vers $V$, l'ancien et celui qui passe par $S$.

**Étape 1, le chemin par $S$.** On suit le chemin connu de $M$ à $S$, puis l'arête de $S$ à $V$. Les poids s'additionnent :

$$c_S(V) = c(S) + w(S, V)$$

**Étape 2, on garde le moins cher.** L'ancien chemin coûte $c(V)$, le nouveau $c_S(V)$. Le nouveau coût provisoire $c'(V)$ est le plus petit des deux :

$$c'(V) = \min\big(c(V) \,;\, c(S) + w(S, V)\big)$$

**Étape 3, le coût reste celui d'un vrai chemin.** Dans les deux cas, $c'(V)$ est le coût d'un chemin qui existe. Or aucun chemin ne coûte moins que le plus court :

$$\delta(V) \leq c'(V) \leq c(V)$$

**Conclusion.** Un coût provisoire ne peut que baisser, et il ne descend jamais sous la vraie valeur $\delta(V)$. S'il l'atteint, il ne change plus.

**Source.** [Anne Benoit, *Algorithmique 2*, ENS de Lyon, partie 2.4.2, « Relaxation » et « Propriété du majorant »](https://graal.ens-lyon.fr/~abenoit/algo2/PolyAlgo2AB.pdf)

:::

**Ce que cela représente.**

- **Données.** S est visité avec le coût 5 ; V a le coût provisoire 8 par un autre chemin ; l'arête S–V pèse 1.
- **Méthode.** On compare l'ancien coût au passage par S : $\text{coût}(V) = \min(8 \,;\, 5 + 1)$.
- **Résultat.** $\min(8 \,;\, 6) = 6$ : V prend le coût 6 et le prédécesseur S.
- **Interprétation.** Un coût provisoire ne peut que baisser, jamais monter.

![1. S visité avec le coût 5, V au coût provisoire 8 par un ancien chemin, arête S-V de poids 1. 2. Le calcul min(8 ; 5 + 1) = 6 : V prend le coût 6 et le prédécesseur S](img/dij-maj.svg)

$$\min(8 \,;\, 5 + 1) = \min(8 \,;\, 6) = 6$$

## Pourquoi un sommet marqué est définitif

Le sommet non visité le moins cher a un coût **définitif** : aucun autre chemin ne fera mieux. Cette propriété, vraie à chaque tour, s'appelle l'**invariant** de l'algorithme. C'est elle qui le rend juste.

::: demonstration Pourquoi le sommet le moins cher est définitif

**Données.** À un tour donné, B est le sommet non visité de plus petit coût provisoire $c_B$ ; tous les poids sont positifs ou nuls.

**Raisonnement.** Démonstration directe : tout autre chemin sort de la zone visitée par un sommet de coût au moins $c_B$, et les poids positifs ne font qu'ajouter.

Prenons un autre chemin de M à B. Il part de la zone visitée et doit en sortir par un premier sommet non visité, noté $C$.

Le coût provisoire de $C$ est au moins celui de B, sinon on aurait choisi $C$ :

$$c_C \geq c_B$$

La partie du chemin de M à $C$ coûte au moins $c_C$. En effet, le sommet qui précède $C$ est visité. Quand on l'a marqué, la mise à jour a donné à $C$ un coût au plus égal à celui de ce passage.

La suite du chemin, de $C$ à B, ajoute une somme de poids $r$ positive ou nulle :

$$r \geq 0$$

Le coût de ce chemin est donc au moins :

$$c_C + r \geq c_B + 0 = c_B$$

**Conclusion.** Aucun chemin ne coûte moins que $c_B$ : le coût de B est définitif.

**Source.** [Anne Benoit, *Algorithmique 2*, ENS de Lyon, partie 2.4.2, « Dijkstra », paragraphe « Correction »](https://graal.ens-lyon.fr/~abenoit/algo2/PolyAlgo2AB.pdf)

:::

**Ce que cela représente.**

- **Données.** La zone visitée (verte) contient M (0) et A (3) ; B vaut 5 et C vaut 8.
- **Méthode.** Un chemin vers B qui sort par C coûte au moins $c_C + r$, avec $c_C = 8$ et $r \geq 0$.
- **Résultat.** $c_C + r \geq 8 > 5 = c_B$ : le détour coûte plus, le coût 5 de B est définitif.
- **Interprétation.** La marée ne redescend jamais : un sommet marqué ne change plus.

![Zone visitée en vert contenant M (0) et A (3) ; B, le moins cher des non-visités, vaut 5 ; C vaut 8 ; un autre chemin vers B passant par C coûterait au moins 8, plus que 5](img/dij-invariant.svg)

C'est aussi pourquoi un poids **négatif** casse tout : une arête négative pourrait faire baisser un coût déjà déclaré définitif (exercice 3).

## Remonter les prédécesseurs

À la fin, chaque sommet $V$ a un prédécesseur $p(V)$. Le plus court chemin du départ $M$ à $V$ se lit **à l'envers** :

$$V \leftarrow p(V) \leftarrow p\big(p(V)\big) \leftarrow \cdots \leftarrow M$$

::: demonstration Remonter les prédécesseurs donne bien un plus court chemin

**Données.** Le tableau final de Dijkstra depuis $M$, avec des poids positifs ou nuls. On note $c(V)$ le coût définitif de $V$, et $p(V)$ le sommet marqué lors de la dernière amélioration de $c(V)$.

**On cherche.** À montrer que la remontée depuis $V$ s'arrête en $M$, et que le chemin lu coûte $c(V)$.

**Raisonnement.** Démonstration directe : on suit l'ordre dans lequel les sommets ont été marqués, puis on additionne les poids.

**Étape 1, la remontée s'arrête.** Quand $p(V)$ améliore $V$, $p(V)$ vient d'être marqué, et $V$ ne l'est pas encore. Chaque pas mène donc à un sommet marqué plus tôt. Les sommets sont en nombre fini, et seul $M$ n'a pas de prédécesseur : la remontée finit en $M$, sans repasser deux fois au même endroit.

**Étape 2, le coût du chemin lu.** On écrit une égalité par arête, puis on additionne.

:::: calcul Du coût définitif à la somme des poids
- [3] La dernière amélioration de $V$ a utilisé le coût de $p(V)$, déjà définitif :

  $$c(V) = c\big(p(V)\big) + w\big(p(V), V\big)$$

- [4] On recommence avec $U = p(V)$ : son coût se décompose de la même façon.

  $$c(V) = c\big(p(U)\big) + w\big(p(U), U\big) + w(U, V)$$

- [1] On continue jusqu'à $M$, dont le coût est nul. Il reste la somme des poids des arêtes $e$ du chemin :

  $$c(V) = \sum_{e} w(e)$$

::::

**Conclusion.** Le chemin lu à l'envers va de $M$ à $V$ et son coût est $c(V)$, le plus petit possible : c'est un plus court chemin.

**Source.** [Anne Benoit, *Algorithmique 2*, ENS de Lyon, partie 2.4.2, « Propriété de sous-graphe prédécesseur »](https://graal.ens-lyon.fr/~abenoit/algo2/PolyAlgo2AB.pdf)

:::

**Ce que cela représente.**

- **Données.** Les prédécesseurs de l'exemple : $p(A) = M$, $p(B) = A$, $p(C) = B$, $p(D) = B$, $p(K) = C$.
- **Méthode.** Chaque sommet $V$ autre que M garde l'arête $V$–$p(V)$ ; par exemple $p(K) = C$ donne l'arête C–K.
- **Résultat.** $6 - 1 = 5$ arêtes relient les 6 sommets sans cycle : c'est un **arbre** issu de M, l'arbre des plus courts chemins.
- **Interprétation.** Les arêtes M–B, A–C et D–K ne servent à aucun plus court chemin.

![Arbre des plus courts chemins depuis M en orange : M-A, A-B, B-C, B-D, C-K ; coûts définitifs M 0, A 3, B 5, C 6, D 9, K 8 ; les arêtes M-B, A-C, D-K restent grises](img/dij-arbre.svg)

## Les cousins de Dijkstra

Les logiciels de logistique cherchent chaque jour des plus courts chemins. Le poids d'un arc peut y être une distance, une durée ou un coût en euros. Deux variantes de Dijkstra y sont courantes.

- **Bellman-Ford.** Il accepte les poids négatifs, comme une remise, tant qu'aucun circuit n'a un poids total négatif. Il applique la mise à jour à **tous** les arcs, et recommence $n - 1$ fois pour $n$ sommets. Il est plus lent, mais il ne déclare rien définitif trop tôt.
- **A\*** (« A étoile »). Il ajoute à chaque coût une estimation $h(V)$ de ce qui reste à parcourir, par exemple la distance à vol d'oiseau jusqu'au but. Il explore d'abord les sommets qui vont dans la bonne direction : c'est l'idée des GPS.

Le sommet choisi par A\* à chaque tour est celui qui rend le plus petit :

$$\text{coût}(V) + h(V)$$

Avec $h(V) = 0$ pour tout sommet, A\* redevient exactement Dijkstra. Pour que A\* trouve bien le plus court chemin, il faut deux conditions. L'estimation $h(V)$ ne doit jamais dépasser le coût réel du reste du trajet. Et un sommet déjà visité doit pouvoir être repris si son coût baisse.

::: demonstration Pourquoi A* trouve le plus court chemin

**Données.** Des poids positifs ou nuls, un départ $M$, un but $B$. On note $c(V)$ le coût provisoire, $r(V)$ le coût réel du meilleur trajet de $V$ à $B$, et $h(V)$ l'estimation, avec $0 \leq h(V) \leq r(V)$. Un sommet dont le coût baisse redevient « à visiter ».

**On cherche.** À montrer que, quand A\* choisit $B$, son coût $c(B)$ est le plus petit possible, noté $c^*$.

**Raisonnement.** Démonstration par l'absurde : on suppose que A\* choisit $B$ avec un coût trop grand, $c(B) > c^*$.

**Étape 1, un sommet oublié.** On suit un plus court chemin de $M$ à $B$. On prend son premier sommet $V$ encore à visiter. Les sommets qui le précèdent ont été visités avec leur coût exact, donc la mise à jour a donné à $V$ son coût exact.

**Étape 2, les deux priorités.** On compare ce que A\* calcule pour $V$ et pour $B$.

:::: calcul La priorité de V et celle du but
- [3] Le coût exact de $V$ et le reste du chemin redonnent le plus petit coût :

  $$c(V) + r(V) = c^*$$

- [4] L'estimation ne dépasse pas le reste réel :

  $$c(V) + h(V) \leq c(V) + r(V) = c^*$$

- [3] Au but, il ne reste rien à parcourir : $r(B) = 0$, donc $h(B) = 0$.

  $$c(B) + h(B) = c(B)$$

- [1] Par hypothèse, $c(B)$ dépasse $c^*$ :

  $$c(V) + h(V) < c(B) + h(B)$$

::::

**Étape 3, la contradiction.** La priorité de $V$ est plus petite que celle de $B$ : A\* aurait choisi $V$ avant $B$.

**Conclusion.** Quand A\* choisit le but, son coût est le plus petit possible. Une estimation trop grande, elle, peut cacher le bon chemin.

**Source.** [*Introduction to Artificial Intelligence*, cours CS 188, université de Californie à Berkeley, note 2, théorème d'optimalité de A\* (en anglais)](https://inst.eecs.berkeley.edu/~cs188/archive/fa22/assets/notes/cs188-fa22-note02.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $w(S, V)$ | poids de l'arête $S$–$V$ | 1 m entre B et C |
| $\text{coût}(V)$ | meilleur coût connu de $M$ à $V$ | 5 m pour aller en B |
| $\leftarrow$ | « prend la valeur » | le coût de C passe de 8 à 6 |
| $\min(a \,;\, b)$ | le plus petit des deux nombres | $\min(8 \,;\, 6) = 6$ |
| $p(V)$ | prédécesseur de $V$ | $p(K) = C$ |
| $\infty$ | sommet pas encore atteint | K au début |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Chaînes, cycles,<br/>connexité (Tle)"] --> N["Dijkstra :<br/>plus court chemin (Tle)"]
    B["Fil 5 :<br/>boucles (2nde)"] --> N
    N --> E1["PERT : chemin<br/>critique (BUT)"]
    N --> E2["Arbres couvrants,<br/>réseaux (BUT)"]
```

Le cours sur les [chaînes](graphes-chaines-cycles-euler.md) demandait si un trajet existe ; on demande maintenant lequel coûte le moins. Dijkstra est une [boucle](../fil-5-algorithmique/algorithmique-boucles.md) `while` du fil 5 avec une règle de choix précise. La [dichotomie](../fil-5-algorithmique/dichotomie.md) cherchait en **coupant** l'intervalle ; Dijkstra cherche en **étendant** la zone sûre. Deux façons de remplacer les essais au hasard par une méthode.

Au BUT, l'[ordonnancement PERT](graphes-ordonnancement-pert.md) lit un graphe orienté de tâches et cherche le chemin **le plus long** : c'est lui qui fixe la durée du projet. Les [arbres couvrants](graphes-applications-industrielles.md) cherchent, eux, le réseau le moins cher qui relie tous les postes, une autre façon de minimiser.

# Exemple travaillé

**Acheminer un lot du magasin au contrôle.** On reprend l'atelier du dessin, avec ses huit allées en mètres :

- **Depuis M.** M–A = 3, M–B = 6.
- **Depuis A et B.** A–B = 2, A–C = 5, B–C = 1, B–D = 4.
- **Vers K.** C–K = 2, D–K = 3.

Quel est le plus court trajet de M à K ?

**Étape 1, initialiser.** Le départ M a le coût 0 ; tous les autres ont le coût $\infty$ (pas encore atteints).

**Étape 2, dérouler les tours.** À chaque tour, on marque le plus petit coût non visité, puis on met à jour ses voisins. Chaque case donne coût (prédécesseur) ; le nombre en gras est le prochain sommet à marquer.

| Tour | M | A | B | C | D | K | Marqué |
|---|---|---|---|---|---|---|---|
| 0 | **0** | ∞ | ∞ | ∞ | ∞ | ∞ | — |
| 1 | 0 | **3 (M)** | 6 (M) | ∞ | ∞ | ∞ | M |
| 2 | 0 | 3 (M) | **5 (A)** | 8 (A) | ∞ | ∞ | A |
| 3 | 0 | 3 (M) | 5 (A) | **6 (B)** | 9 (B) | ∞ | B |
| 4 | 0 | 3 (M) | 5 (A) | 6 (B) | 9 (B) | **8 (C)** | C |
| 5 | 0 | 3 (M) | 5 (A) | 6 (B) | 9 (B) | 8 (C) | K |

Le détail des mises à jour :

1. Tour 1 : on marque M. Ses voisins : A = 0 + 3 = 3 et B = 0 + 6 = 6.
2. Tour 2 : A (3) est le plus petit. B s'améliore, car $\min(6 \,;\, 3 + 2) = 5$ ; C = 3 + 5 = 8.
3. Tour 3 : B (5) est le plus petit. C s'améliore, car $\min(8 \,;\, 5 + 1) = 6$ ; D = 5 + 4 = 9.
4. Tour 4 : C (6) est le plus petit. K = 6 + 2 = 8.
5. Tour 5 : K (8) est plus petit que D (9) : on marque K, c'est fini pour lui. Passer par D donnerait 9 + 3 = 12, plus que 8.

**Étape 3, remonter les prédécesseurs.** K vient de C, C de B, B de A, A de M :

$$K \leftarrow C \leftarrow B \leftarrow A \leftarrow M$$

Le chemin est M → A → B → C → K.

**Étape 4, vérifier.** On additionne les poids du chemin :

$$3 + 2 + 1 + 2 = 8 \text{ m} \quad ✓$$

C'est bien le coût final de K. On compare avec le trajet « direct » M → B → C → K : 6 + 1 + 2 = 9 m, plus long.

```python run
poids = {("M", "A"): 3, ("M", "B"): 6, ("A", "B"): 2, ("A", "C"): 5,
         ("B", "C"): 1, ("B", "D"): 4, ("C", "K"): 2, ("D", "K"): 3}
voisins = {}
for (a, b), w in poids.items():
    voisins.setdefault(a, []).append((b, w))
    voisins.setdefault(b, []).append((a, w))

cout = {s: float("inf") for s in voisins}
pred = {s: None for s in voisins}
cout["M"] = 0
visites = set()
while len(visites) < len(voisins):
    s = min((v for v in voisins if v not in visites), key=lambda v: cout[v])
    visites.add(s)                      # coût de s définitif
    for v, w in voisins[s]:
        if v not in visites and cout[s] + w < cout[v]:
            cout[v], pred[v] = cout[s] + w, s

chemin, s = [], "K"
while s is not None:
    chemin.insert(0, s)
    s = pred[s]
print(cout)
print(" -> ".join(chemin), ":", cout["K"], "m")
```

Le programme affiche les coûts M 0, A 3, B 5, C 6, D 9, K 8 et le chemin `M -> A -> B -> C -> K : 8 m`, comme le tableau.

![Le graphe de l'atelier avec les coûts définitifs (M 0, A 3, B 5, C 6, D 9, K 8) ; le chemin M, A, B, C, K en orange, 3 + 2 + 1 + 2 = 8 m ; l'allée directe M-B reste grise](img/dij-graphe-ex.svg)

**Sur le graphe.**

- **Nombres verts.** Ce sont les coûts de la dernière ligne du tableau.
- **Chemin orange.** Il suit les prédécesseurs de l'étape 3 ; ses poids donnent $3 + 2 + 1 + 2 = 8$.
- **Allée grise M–B.** Elle semblait directe, mais le détour par A amène en B pour 5.
- **Interprétation.** Le plus court n'est pas le plus direct.

# Pièges classiques

> **Piège classique** : marquer les sommets dans l'ordre du dessin au lieu du plus petit coût. Si l'on marque M, puis A, puis C (« sur la route »), C reste à 8 et K à 10 : on rate le passage par B qui donne 8. Le sommet marqué est **toujours** le plus petit coût non visité.

> **Piège n°2** : oublier un voisin qui a déjà un coût. Au tour 2, B vaut déjà 6. Sans la comparaison à 3 + 2 = 5, B reste à 6. Ensuite, C passe à 7 au lieu de 6, et K à 9 au lieu de 8. On examine **tous** les voisins non visités.

> **Piège n°3** : appliquer Dijkstra avec des poids négatifs. Un sommet déclaré définitif pourrait encore baisser, et l'algorithme le rate (exercice 3). Un temps ou une distance n'est jamais négatif ; un coût avec une remise peut l'être, et il faut alors un autre algorithme (Bellman-Ford).

> **Piège n°4** : s'arrêter dès que le but reçoit un coût. Dans l'exercice 6, le point P reçoit 9 s au tour 2, mais ce coût est provisoire : il descend à 6 s au tour suivant. On s'arrête quand le but est **marqué**, pas quand il apparaît dans le tableau.

> **Piège n°5** : prendre à chaque pas l'arête la moins chère. Dans l'exercice 6, en partant de O, cette règle donne O → B → A → C → P, soit 7 s, alors que O → B → A → P ne prend que 6 s. Dijkstra compare des coûts **depuis le départ**, pas des arêtes isolées.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Un premier tableau de Dijkstra

**Difficulté : 1/5**

**Énoncé.** Un graphe a quatre sommets S, A, B, T et cinq arêtes pondérées : S–A = 4, S–B = 1, B–A = 2, A–T = 1 et B–T = 6.

1. Dérouler l'algorithme de Dijkstra depuis S.
2. Donner le plus court chemin de S à T et sa longueur.

**Solution**

1. **Le tableau.** Chaque case donne coût (prédécesseur).

   | Tour | S | A | B | T | Marqué |
   |---|---|---|---|---|---|
   | 1 | 0 | 4 (S) | **1 (S)** | ∞ | S |
   | 2 | 0 | **3 (B)** | 1 (S) | 7 (B) | B |
   | 3 | 0 | 3 (B) | 1 (S) | **4 (A)** | A |
   | 4 | 0 | 3 (B) | 1 (S) | 4 (A) | T |

2. **Le chemin.** T vient de A, A de B, B de S : S → B → A → T, de longueur 4.

::: demonstration

**Données.** S–A = 4, S–B = 1, B–A = 2, A–T = 1, B–T = 6 ; départ S.

**On cherche.** Le coût final de T et son chemin.

**Raisonnement.** Démonstration directe : à chaque tour, on marque le plus petit coût non visité et on met à jour ses voisins par $\min(\text{coût}(V) \,;\, \text{coût}(S) + w)$.

**Étape 1, on marque S.** A reçoit 4 et B reçoit 1.

**Étape 2, on marque B (1).** A s'améliore, et T reçoit $1 + 6 = 7$ :

$$\min(4 \,;\, 1 + 2) = 3$$

**Étape 3, on marque A (3).** T s'améliore :

$$\min(7 \,;\, 3 + 1) = 4$$

**Étape 4, on marque T (4) et on vérifie.** Les poids du chemin S → B → A → T donnent :

$$1 + 2 + 1 = 4$$

**Conclusion.** Le plus court chemin de S à T est S → B → A → T, de longueur 4 ; l'arête directe S–A, de poids 4, n'en fait pas partie.

:::

```python run
POIDS = {("S", "A"): 4, ("S", "B"): 1, ("B", "A"): 2, ("A", "T"): 1, ("B", "T"): 6}
DEPART, ARRIVEE = "S", "T"

voisins = {}
for (a, b), w in POIDS.items():
    voisins.setdefault(a, []).append((b, w))
    voisins.setdefault(b, []).append((a, w))
cout = {s: float("inf") for s in voisins}
pred = {}
cout[DEPART] = 0
visites = set()
while len(visites) < len(voisins):
    s = min((v for v in voisins if v not in visites), key=lambda v: cout[v])
    visites.add(s)
    for v, w in voisins[s]:
        if v not in visites and cout[s] + w < cout[v]:
            cout[v], pred[v] = cout[s] + w, s
chemin = [ARRIVEE]
while chemin[-1] != DEPART:
    chemin.append(pred[chemin[-1]])
print(f"coûts : {cout}")
print(f"chemin : {' → '.join(reversed(chemin))}, longueur {cout[ARRIVEE]}")
```

![Exercice 1 : graphe pondéré S-A 4, S-B 1, B-A 2, A-T 1, B-T 6 ; coûts finaux S 0, B 1, A 3, T 4 ; plus court chemin S, B, A, T de longueur 4 (vert)](img/dij-simple.svg)

**Sur le graphe.**

- **Sous chaque sommet.** Son coût final et son prédécesseur, lus dans la dernière ligne du tableau.
- **Arêtes vertes.** Le chemin S → B → A → T, de poids $1 + 2 + 1 = 4$.
- **Interprétation.** Le détour par B est plus court que l'arête directe S–A : le plus court n'est pas le plus direct.

## Exercice 2 — Lire tous les chemins dans le tableau final

**Difficulté : 2/5**

On reprend la dernière ligne du tableau de l'exemple : M 0, A 3 (M), B 5 (A), C 6 (B), D 9 (B), K 8 (C).

1. Quel est le plus court chemin de M à D, et sa longueur ?
2. Un seul tableau donne-t-il les plus courts chemins de M vers tous les postes ?

**Solution**

1. On remonte les prédécesseurs à partir de D : D vient de B, B de A, A de M.

   $$D \leftarrow B \leftarrow A \leftarrow M$$

   Le chemin est M → A → B → D. Sa longueur :

   $$3 + 2 + 4 = 9 \text{ m} \quad ✓$$

   C'est bien le coût de D dans le tableau.

2. Oui. Le tableau final donne le coût minimal de M vers **chaque** sommet, et les prédécesseurs donnent chaque chemin. Les chemins vers D et vers K partagent le même début M → A → B. Un seul passage de l'algorithme suffit pour tout le réseau au départ de M.

::: demonstration

**Données.** Dernière ligne du tableau : $p(A) = M$, $p(B) = A$, $p(C) = B$, $p(D) = B$, $p(K) = C$.

**Raisonnement.** Démonstration directe : on remonte les prédécesseurs, puis la somme des poids retrouve le coût final.

On remonte les prédécesseurs à partir de D :

$$p(D) = B, \quad p(B) = A, \quad p(A) = M$$

Le chemin, lu à l'endroit, est M → A → B → D. On additionne ses poids :

$$w(M, A) + w(A, B) + w(B, D) = 3 + 2 + 4$$

On calcule :

$$3 + 2 + 4 = 9$$

Cette somme est égale au coût final de D : $\text{coût}(D) = 9$.

**Conclusion.** Le plus court chemin de M à D est M → A → B → D, de longueur 9 m ; le même tableau donne aussi tous les autres chemins.

:::

```python run
pred = {"M": None, "A": "M", "B": "A", "C": "B", "D": "B", "K": "C"}
poids = {("M", "A"): 3, ("A", "B"): 2, ("B", "D"): 4, ("B", "C"): 1, ("C", "K"): 2}


def chemin(fin):
    liste = []
    while fin is not None:
        liste.insert(0, fin)
        fin = pred[fin]
    return liste


for but in ("D", "K"):
    c = chemin(but)
    longueur = sum(poids[(a, b)] for a, b in zip(c, c[1:]))
    print(" -> ".join(c), ":", longueur, "m")
```

![Le graphe de l'atelier : chemin vers D en bleu (M-A-B-D, 9 m) ; chemin vers K : tronc commun M-A-B puis B-C-K en orange (8 m)](img/dij-graphe-ex1.svg)

**Sur le graphe.**

- **Chemin bleu.** M → A → B → D : $3 + 2 + 4 = 9$, le coût écrit à côté de D.
- **Chemin orange.** Même tronc M → A → B, puis B → C → K : $5 + 1 + 2 = 8$.
- **Interprétation.** Les deux chemins se séparent en B : C et D ont tous deux B pour prédécesseur.

## Exercice 3 — Quand un poids est négatif

**Difficulté : 3/5**

Un graphe **orienté** (chaque arête a un sens) a trois liaisons : S → A de coût 2, S → B de coût 3 et B → A de coût −2. Ce coût négatif est une remise accordée si l'on passe par B.

1. Appliquer Dijkstra depuis S. Quel coût trouve-t-on pour A ?
2. Quel est le vrai plus court chemin de S à A ? Pourquoi Dijkstra se trompe-t-il ?

**Solution**

1. Tour 1 : on marque S (0) ; A = 2, B = 3. Tour 2 : A (2) est le plus petit, on le marque : son coût 2 est déclaré définitif. Tour 3 : on marque B (3). Son voisin A est déjà marqué : on ne le met plus à jour. Dijkstra annonce A = 2.

2. Le chemin S → B → A coûte :

   $$3 + (-2) = 1$$

   C'est moins que 2 : Dijkstra s'est trompé. L'invariant supposait qu'un chemin passant par B (coût 3) coûte au moins 3 ; avec un poids négatif après B, ce n'est plus vrai.

::: demonstration

**Données.** Arcs S → A (2), S → B (3), B → A (−2).

**Raisonnement.** Démonstration directe : un contre-exemple : le chemin S → B → A coûte moins que le coût déclaré définitif, car l'hypothèse $r \geq 0$ tombe.

Au tour 2, A est marqué avec le plus petit coût provisoire :

$$\text{coût}(A) = \min(2 \,;\, 3) = 2$$

Le chemin S → B → A additionne ses deux poids :

$$w(S, B) + w(B, A) = 3 + (-2)$$

On calcule :

$$3 + (-2) = 1$$

On compare au coût déclaré définitif :

$$1 < 2$$

La démonstration de l'invariant utilisait $r \geq 0$ ; ici, la suite du chemin après B vaut $r = -2 < 0$.

**Conclusion.** Le vrai plus court chemin S → B → A coûte 1, et Dijkstra annonce 2 : avec un poids négatif, l'invariant tombe.

:::

```python run
arcs = {"S": [("A", 2), ("B", 3)], "B": [("A", -2)], "A": []}
cout = {"S": 0, "A": float("inf"), "B": float("inf")}
visites = set()
while len(visites) < len(cout):
    s = min((v for v in cout if v not in visites), key=lambda v: cout[v])
    visites.add(s)
    for v, w in arcs[s]:
        if v not in visites and cout[s] + w < cout[v]:
            cout[v] = cout[s] + w
print("Dijkstra : A =", cout["A"])
print("chemin S -> B -> A :", 3 + (-2))
```

![Graphe orienté S vers A (2), S vers B (3), B vers A (−2). 1. Dijkstra marque A au coût 2 au deuxième tour et ne le corrige plus. 2. Le vrai plus court chemin S, B, A coûte 3 − 2 = 1](img/dij-graphe-ex2.svg)

**Sur le graphe.**

- **Dessin 1.** L'arête orange S → A est le chemin retenu par Dijkstra, avec le coût 2.
- **Dessin 2.** Le chemin S → B → A, en orange puis rouge, coûte $3 - 2 = 1$.
- **Interprétation.** L'arête rouge négative fait baisser un coût que l'algorithme croyait définitif.

## Exercice 4 — Une allée fermée pour travaux

**Difficulté : 3/5**

**Énoncé.** Les allées d'un atelier relient cinq postes. Voici leurs durées de parcours, en minutes :

- **Depuis M.** M–A = 2, M–B = 5.
- **Depuis A.** A–B = 2, A–C = 6.
- **Depuis B et C.** B–C = 3, B–D = 7, C–D = 2.

1. Dérouler Dijkstra depuis M. Quel est le plus court trajet de M à D ?
2. L'allée B–C est fermée pour travaux. Refaire le calcul. Combien de temps perd-on ?

**Solution**

1. **Toutes les allées ouvertes.**

   | Tour | M | A | B | C | D | Marqué |
   |---|---|---|---|---|---|---|
   | 1 | 0 | **2 (M)** | 5 (M) | ∞ | ∞ | M |
   | 2 | 0 | 2 (M) | **4 (A)** | 8 (A) | ∞ | A |
   | 3 | 0 | 2 (M) | 4 (A) | **7 (B)** | 11 (B) | B |
   | 4 | 0 | 2 (M) | 4 (A) | 7 (B) | **9 (C)** | C |

   Trajet : M → A → B → C → D, en 9 min.

2. **Sans B–C.** Au tour 3, B ne met plus C à jour : C garde 8 (A). Au tour 4, on marque C, et D passe de 11 à $8 + 2 = 10$. Trajet : M → A → C → D, en 10 min. On perd 1 min.

::: demonstration

**Données.** Les sept allées et leurs durées ; puis les mêmes sans B–C.

**On cherche.** La durée du plus court trajet de M à D, avec et sans B–C.

**Raisonnement.** Démonstration directe : on applique la mise à jour de Dijkstra tour par tour, puis on contrôle chaque résultat en additionnant les poids du chemin.

**Étape 1, la formule.** Quand on marque $S$, le coût de son voisin $V$ devient :

$$c'(V) = \min\big(c(V) \,;\, c(S) + w(S, V)\big)$$

**Étape 2, avec B–C.** Les mises à jour qui comptent sont :

$$\text{coût}(B) = \min(5 \,;\, 2 + 2) = 4 \qquad \text{coût}(C) = \min(8 \,;\, 4 + 3) = 7$$

Puis D s'améliore par C :

$$\text{coût}(D) = \min(11 \,;\, 7 + 2) = 9$$

**Étape 3, sans B–C.** C ne peut être atteint que par A :

$$\text{coût}(C) = 2 + 6 = 8$$

Puis D se calcule par C ou par B :

$$\text{coût}(D) = \min(4 + 7 \,;\, 8 + 2) = 10$$

**Étape 4, le contrôle.** M → A → C → D vaut $2 + 6 + 2 = 10$ min ; M → A → B → D vaut $2 + 2 + 7 = 11$ min.

**Conclusion.** Le trajet passe de 9 min à 10 min : la fermeture de B–C coûte 1 min par trajet.

:::

```python run
ALLEES = {("M", "A"): 2, ("M", "B"): 5, ("A", "B"): 2, ("A", "C"): 6,
          ("B", "C"): 3, ("B", "D"): 7, ("C", "D"): 2}
DEPART, ARRIVEE = "M", "D"


def dijkstra(allees):
    voisins = {}
    for (a, b), w in allees.items():
        voisins.setdefault(a, []).append((b, w))
        voisins.setdefault(b, []).append((a, w))
    cout = {s: float("inf") for s in voisins}
    pred = {}
    cout[DEPART] = 0
    visites = set()
    while len(visites) < len(voisins):
        s = min((v for v in voisins if v not in visites), key=lambda v: cout[v])
        visites.add(s)
        for v, w in voisins[s]:
            if v not in visites and cout[s] + w < cout[v]:
                cout[v], pred[v] = cout[s] + w, s
    chemin = [ARRIVEE]
    while chemin[-1] != DEPART:
        chemin.append(pred[chemin[-1]])
    return cout[ARRIVEE], " → ".join(reversed(chemin))

avant = dijkstra(ALLEES)
apres = dijkstra({k: w for k, w in ALLEES.items() if k != ("B", "C")})
print(f"toutes ouvertes : {avant[1]}, {avant[0]} min")
print(f"B-C fermée : {apres[1]}, {apres[0]} min ; perte {apres[0] - avant[0]} min")
```

![Exercice 4 : 1. allées M-A 2, M-B 5, A-B 2, A-C 6, B-C 3, B-D 7, C-D 2 (minutes) ; plus court chemin M, A, B, C, D de 9 min. 2. Allée B-C fermée (rouge) : plus court chemin M, A, C, D de 10 min](img/dij-travaux.svg)

**Sur le graphe.**

- **Dessin 1.** Le trajet vert M → A → B → C → D ; les nombres bleus sont les coûts finaux.
- **Dessin 2.** L'allée B–C, en pointillé rouge, est fermée ; le trajet vert passe par A–C.
- **Coût de D.** Il passe de 9 à 10.
- **Interprétation.** Une fermeture ne change que les coûts des sommets atteints par l'allée fermée : A et B gardent 2 et 4.

## Exercice 5 — Passer obligatoirement par le contrôle

**Difficulté : 4/5**

**Énoncé.** Un lot doit aller du poste S au poste T, en passant obligatoirement par le poste de contrôle Q. Les durées, en minutes, sont : S–A = 2, S–B = 4, A–T = 5, B–T = 4, A–Q = 3, B–Q = 2 et Q–T = 4.

1. Quel est le plus court trajet de S à T, sans contrainte ?
2. Pourquoi le seul tableau de Dijkstra depuis S ne suffit-il pas pour le trajet par Q ?
3. Trouver le plus court trajet de S à T qui passe par Q. Combien coûte le passage au contrôle ?

**Solution**

1. **Sans contrainte.** Dijkstra depuis S donne A = 2, B = 4, Q = 5 (par A) et T = 7 (par A) : S → A → T, en 7 min.
2. **Le tableau ne suffit pas.** Il donne les trajets qui **partent** de S. Il donne bien S → Q, mais pas la suite de Q à T.
3. **Par Q.** Le trajet se coupe en deux : de S à Q, puis de Q à T. Dijkstra depuis S donne 5 min jusqu'à Q, par S → A → Q. Dijkstra depuis Q donne 4 min jusqu'à T, par l'arête Q–T. Total : 9 min, par S → A → Q → T. Le contrôle coûte 2 min.

::: demonstration

**Données.** Les sept arêtes et leurs durées ; le passage par Q est imposé.

**On cherche.** Le plus court trajet de S à T qui passe par Q.

**Raisonnement.** Démonstration directe : un trajet par Q est un trajet de S à Q suivi d'un trajet de Q à T. Sa durée est la plus petite quand chacun des deux morceaux est le plus court possible.

**Étape 1, de S à Q.** Les deux candidats sont :

$$\text{S–A–Q} : 2 + 3 = 5 \qquad \text{S–B–Q} : 4 + 2 = 6$$

Dijkstra depuis S confirme $d(S, Q) = 5$.

**Étape 2, de Q à T.** Dijkstra depuis Q marque B (2), puis A (3), puis T :

$$d(Q, T) = \min(4 \,;\, 2 + 4 \,;\, 3 + 5) = 4$$

**Étape 3, le total.**

$$d(S, Q) + d(Q, T) = 5 + 4 = 9$$

**Étape 4, le coût du contrôle.** Sans contrainte, $d(S, T) = 7$. L'écart vaut $9 - 7 = 2$ min.

**Conclusion.** Le plus court trajet par Q est S → A → Q → T, en 9 min, soit 2 min de plus que S → A → T.

:::

```python run
DUREES = {("S", "A"): 2, ("S", "B"): 4, ("A", "T"): 5, ("B", "T"): 4,
          ("A", "Q"): 3, ("B", "Q"): 2, ("Q", "T"): 4}


def dijkstra(depart):
    voisins = {}
    for (a, b), w in DUREES.items():
        voisins.setdefault(a, []).append((b, w))
        voisins.setdefault(b, []).append((a, w))
    cout = {s: float("inf") for s in voisins}
    cout[depart] = 0
    visites = set()
    while len(visites) < len(voisins):
        s = min((v for v in voisins if v not in visites), key=lambda v: cout[v])
        visites.add(s)
        for v, w in voisins[s]:
            if v not in visites and cout[s] + w < cout[v]:
                cout[v] = cout[s] + w
    return cout

depuis_s = dijkstra("S")
depuis_q = dijkstra("Q")
print(f"sans contrainte : d(S, T) = {depuis_s['T']} min")
par_q = depuis_s["Q"] + depuis_q["T"]
print(f"par Q : d(S, Q) + d(Q, T) = {depuis_s['Q']} + {depuis_q['T']} = {par_q} min")
print(f"coût du contrôle : {par_q - depuis_s['T']} min")
```

![Exercice 5 : graphe S-A 2, S-B 4, A-T 5, B-T 4, A-Q 3, B-Q 2, Q-T 4 ; sans contrainte, S, A, T de longueur 7 (pointillé gris) ; en passant par le poste de contrôle Q : S, A, Q (5) puis Q, T (4), longueur 9 (vert)](img/dij-point-impose.svg)

**Sur le graphe.**

- **Pointillé gris.** L'arête A–T du trajet sans contrainte, S → A → T en 7 min.
- **Arêtes vertes.** Le trajet par Q : S → A → Q, puis Q → T.
- **Poste violet.** Q, le passage imposé.
- **Interprétation.** Un passage imposé coupe le problème en deux plus courts chemins, qu'on additionne.

## Exercice 6 — Le trajet le plus rapide d'une fraiseuse

**Difficulté : 4/5**

Une fraiseuse à commande numérique doit aller de l'origine O au point de contrôle P sans toucher les brides. Voici les trajets possibles et leurs durées, en secondes :

- **Depuis O.** O–A = 4, O–B = 2.
- **Depuis B.** B–A = 1, B–P = 7.
- **Depuis A et C.** A–P = 3, A–C = 2, C–P = 2.

![Table de la fraiseuse vue de dessus : pièce brute bleue, deux brides hachurées, origine O, points A, B, C et point de contrôle P ; trajets en pointillé violet avec leurs durées : O-A 4 s, O-B 2 s, B-A 1 s, A-P 3 s, B-P 7 s, A-C 2 s, C-P 2 s](img/dij-cn.svg)

1. Dérouler Dijkstra depuis O.
2. Quel trajet programmer, et combien de temps prend-il ?
3. Le trajet direct O → A et le passage par C sont-ils utiles ?

**Solution**

1. Le tableau, avec coût (prédécesseur) :

   | Tour | O | A | B | C | P | Marqué |
   |---|---|---|---|---|---|---|
   | 0 | **0** | ∞ | ∞ | ∞ | ∞ | — |
   | 1 | 0 | 4 (O) | **2 (O)** | ∞ | ∞ | O |
   | 2 | 0 | **3 (B)** | 2 (O) | ∞ | 9 (B) | B |
   | 3 | 0 | 3 (B) | 2 (O) | **5 (A)** | 6 (A) | A |
   | 4 | 0 | 3 (B) | 2 (O) | 5 (A) | **6 (A)** | C |
   | 5 | 0 | 3 (B) | 2 (O) | 5 (A) | 6 (A) | P |

   - Tour 2 : on marque B (2). A s'améliore, car $\min(4 \,;\, 2 + 1) = 3$, et P = 2 + 7 = 9.
   - Tour 3 : on marque A (3). P s'améliore, car $\min(9 \,;\, 3 + 3) = 6$, et C = 3 + 2 = 5.
   - Tour 4 : on marque C (5). Passer par C donnerait 5 + 2 = 7 pour P, moins bien que 6.

2. On remonte depuis P : P vient de A, A de B, B de O. Le trajet est O → B → A → P :

   $$2 + 1 + 3 = 6 \text{ s} \quad ✓$$

3. Non. Le trajet direct O → A (4 s) est battu par O → B → A (3 s). Le passage par C donne O → B → A → C → P = 2 + 1 + 2 + 2 = 7 s, une seconde de plus.

   Sur 500 pièces, le bon trajet fait gagner 500 s par rapport au passage par C.

::: demonstration

**Données.** Durées en s : O–A 4, O–B 2, B–A 1, A–P 3, B–P 7, A–C 2, C–P 2.

**Raisonnement.** Démonstration directe : on compare les coûts des chemins concurrents vers A puis vers P.

Chaque comparaison applique la mise à jour du cours :

$$c'(V) = \min\big(c(V) \,;\, c(S) + w(S, V)\big)$$

On compare les deux façons d'atteindre A :

$$\min(4 \,;\, 2 + 1) = 3$$

On compare les deux façons d'atteindre P à partir de B et de A :

$$\min(2 + 7 \,;\, 3 + 3) = 6$$

Le passage par C, marqué avec le coût 5, donnerait pour P :

$$5 + 2 = 7$$

On compare au coût déjà trouvé :

$$7 > 6$$

Le gain sur une série de 500 pièces vaut :

$$500 \times (7 - 6) = 500 \text{ s}$$

**Conclusion.** Le trajet à programmer est O → B → A → P, en 6 s ; le direct O → A et le passage par C sont plus lents.

:::

```python run
duree = {("O", "A"): 4, ("O", "B"): 2, ("B", "A"): 1, ("A", "P"): 3,
         ("B", "P"): 7, ("A", "C"): 2, ("C", "P"): 2}
voisins = {}
for (a, b), w in duree.items():
    voisins.setdefault(a, []).append((b, w))
    voisins.setdefault(b, []).append((a, w))
cout = {s: float("inf") for s in voisins}
pred = {s: None for s in voisins}
cout["O"] = 0
visites = set()
while len(visites) < len(voisins):
    s = min((v for v in voisins if v not in visites), key=lambda v: cout[v])
    visites.add(s)
    for v, w in voisins[s]:
        if v not in visites and cout[s] + w < cout[v]:
            cout[v], pred[v] = cout[s] + w, s
trajet, s = [], "P"
while s is not None:
    trajet.insert(0, s)
    s = pred[s]
print(cout)
print(" -> ".join(trajet), ":", cout["P"], "s")
```

![Graphe des trajets avec les coûts définitifs O 0, B 2, A 3, C 5, P 6 ; le trajet le plus rapide O, B, A, P en orange, 2 + 1 + 3 = 6 s](img/dij-graphe-ex3.svg)

**Sur le graphe.**

- **Coûts verts.** Ce sont ceux de la dernière ligne du tableau.
- **Trajet orange.** O → B → A → P : $2 + 1 + 3 = 6$, le coût de P.
- **Arêtes grises.** O–A, que l'on croirait direct, et le détour A → C → P, plus lent d'une seconde.
- **Interprétation.** Le dessin confirme la réponse à la question 3.

## Exercice 7 — Éviter la porte coupe-feu ? (exercice pivot : logistique interne)

**Difficulté : 5/5**

**Énoncé.** Un chariot autonome porte des outils du magasin M à la presse P, 40 fois par jour. Les durées des trajets, en secondes, sont : M–A = 40, M–B = 30, A–P = 45, B–C = 20, C–P = 25 et A–C = 15.

Sur le trajet B–C, une porte coupe-feu est fermée 3 fois sur 10 ; quand elle est fermée, le chariot attend 60 s qu'elle s'ouvre.

![Exercice 7 : trajets du chariot en secondes : M-A 40, M-B 30, A-P 45, B-C 20, C-P 25, A-C 15 ; une porte coupe-feu sur B-C (rouge), fermée 3 fois sur 10, qui fait attendre 60 s](img/dij-porte.svg)

**Rappel.** L'[espérance](../fil-4-statistiques/probabilites-conditionnelles-binomiale.md) d'une variable aléatoire est la moyenne de ses valeurs pondérées par leurs probabilités : c'est sa valeur moyenne sur un grand nombre d'essais.

**Rappel.** Les [inéquations du premier degré](../fil-5-algorithmique/equations-calcul-litteral.md) : on isole l'inconnue en faisant la même opération des deux côtés ; diviser par un nombre positif garde le sens de l'inégalité.

1. Sans tenir compte de la porte, dérouler Dijkstra depuis M. Quel trajet le chariot prend-il ?
2. On note $X$ la durée du trajet B–C. Donner sa loi, puis son espérance.
3. Refaire Dijkstra avec la durée moyenne de B–C. Quel trajet est le plus rapide en moyenne ?
4. Pour quelles probabilités $p$ de porte fermée le trajet par B reste-t-il le meilleur ? Combien de temps le bon choix fait-il gagner par jour ?

**Solution**

1. **Sans la porte.** Dijkstra marque M, puis B (30), A (40), C (50 par B), P (75 par C). Trajet : M → B → C → P, en 75 s.
2. **La durée de B–C.** $X$ vaut 20 s avec la probabilité 0,7, et 80 s avec la probabilité 0,3. Son espérance vaut $E(X) = 20 \times 0{,}7 + 80 \times 0{,}3 = 38$ s.
3. **Avec la durée moyenne.** C passe par A : $40 + 15 = 55$ s, moins que $30 + 38 = 68$ s. P vaut alors $55 + 25 = 80$ s. Trajet : M → A → C → P, en 80 s en moyenne, contre 93 s par B.
4. **Le seuil et le gain.** Par B, la durée moyenne vaut $75 + 60p$. Elle reste au plus 80 s si $p \leqslant 1/12 \approx 0{,}083$. Avec $p = 0{,}3$, le bon trajet gagne 13 s par voyage, soit 520 s, environ 8 min 40 s, par jour.

::: demonstration

**Données.**

- **Durées en secondes.** M–A 40, M–B 30, A–P 45, B–C 20, C–P 25, A–C 15.
- **Porte.** Fermée avec la probabilité $p = 0{,}3$ ; attente $a = 60$ s.
- **Cadence.** 40 trajets par jour.

**On cherche.** Le trajet de plus petite durée moyenne, le seuil de $p$ et le gain par jour.

**Raisonnement.** Démonstration directe : on remplace la durée aléatoire de B–C par son espérance, ce qui donne des poids positifs ; Dijkstra s'applique alors, et l'inéquation compare les deux meilleurs trajets.

**Étape 1, les formules.** Le coût d'un voisin $V$ du sommet marqué $S$ suit la mise à jour du cours. La durée de B–C vaut $t$ si la porte est ouverte, et $t + a$ si elle est fermée, avec la probabilité $p$ :

$$c'(V) = \min\big(c(V) \,;\, c(S) + w(S, V)\big)$$

L'espérance de cette durée $X$ vaut :

$$E(X) = t(1 - p) + (t + a)p = t + a \, p$$

**Étape 2, Dijkstra sans la porte.** Les mises à jour décisives sont :

$$\text{coût}(C) = \min(30 + 20 \,;\, 40 + 15) = 50 \qquad \text{coût}(P) = \min(40 + 45 \,;\, 50 + 25) = 75$$

**Étape 3, l'espérance de $X$.** $X$ prend deux valeurs, $20$ et $20 + 60 = 80$ :

$$E(X) = 20 \times 0{,}7 + 80 \times 0{,}3 = 14 + 24 = 38 \text{ s}$$

**Étape 4, Dijkstra avec 38 s sur B–C.** C est mis à jour par A :

$$\text{coût}(C) = \min(30 + 38 \,;\, 40 + 15) = 55$$

Puis P :

$$\text{coût}(P) = \min(40 + 45 \,;\, 55 + 25) = 80$$

**Étape 5, la moyenne du trajet par B.** Par linéarité de la moyenne :

$$30 + 38 + 25 = 93 \text{ s}$$

**Étape 6, le seuil.** Pour une probabilité $p$, la durée moyenne par B vaut $30 + (20 + 60p) + 25 = 75 + 60p$. Elle ne dépasse pas les 80 s du trajet par A si :

$$75 + 60p \leqslant 80 \quad \text{soit} \quad 60p \leqslant 5$$

On divise par 60, un nombre positif :

$$p \leqslant \frac{5}{60} = \frac{1}{12} \approx 0{,}083$$

**Étape 7, le gain.** Avec $p = 0{,}3$, on gagne $93 - 80 = 13$ s par trajet :

$$40 \times 13 = 520 \text{ s} \approx 8{,}7 \text{ min par jour}$$

**Conclusion.** Dès que la porte est fermée plus d'une fois sur 12, le trajet M → A → C → P est le plus rapide en moyenne. Avec $p = 0{,}3$, il fait gagner 13 s par trajet et 520 s par jour.

:::

```python run
DUREES = {("M", "A"): 40, ("M", "B"): 30, ("A", "P"): 45, ("B", "C"): 20, ("C", "P"): 25, ("A", "C"): 15}
DOOR = ("B", "C")
P_CLOSED = 0.3
WAIT = 60                # s
TRIPS_PER_DAY = 40
START, END = "M", "P"


def fr(value):
    return f"{value:g}".replace(".", ",")


def dijkstra(durees):
    voisins = {}
    for (a, b), w in durees.items():
        voisins.setdefault(a, []).append((b, w))
        voisins.setdefault(b, []).append((a, w))
    cout = {s: float("inf") for s in voisins}
    pred = {}
    cout[START] = 0
    visites = set()
    while len(visites) < len(voisins):
        s = min((v for v in voisins if v not in visites), key=lambda v: cout[v])
        visites.add(s)
        for v, w in voisins[s]:
            if v not in visites and cout[s] + w < cout[v]:
                cout[v], pred[v] = cout[s] + w, s
    chemin = [END]
    while chemin[-1] != START:
        chemin.append(pred[chemin[-1]])
    return cout[END], " → ".join(reversed(chemin))

nominal_time, nominal_path = dijkstra(DUREES)
print(f"sans la porte : {nominal_path}, {nominal_time} s")
open_time = DUREES[DOOR]
expected = open_time * (1 - P_CLOSED) + (open_time + WAIT) * P_CLOSED
print(f"E(X) = {fr(round(expected, 6))} s")
moyennes = dict(DUREES)
moyennes[DOOR] = expected
best_time, best_path = dijkstra(moyennes)
via_b = DUREES[("M", "B")] + expected + DUREES[("C", "P")]
print(f"en moyenne : {best_path}, {fr(round(best_time, 6))} s ; par B : {fr(round(via_b, 6))} s")
print(f"seuil : p ≤ {fr(round((best_time - nominal_time) / WAIT, 3))}")
print(f"gain par jour : {fr(round(TRIPS_PER_DAY * (via_b - best_time), 6))} s")
```

![Exercice 7 : durée moyenne d'un trajet selon la probabilité p que la porte soit fermée, de 0 à 0,5 ; par B et C : 75 + 60p (orange) ; par A et C : 80 s (vert) ; par A direct : 85 s (gris) ; égalité en p = 1/12 ≈ 0,083 ; pour p = 0,3 : 93 s contre 80 s](img/dij-porte-graphe.svg)

**Sur le graphe.**

- **Droite orange.** La durée moyenne par B monte de 60 s quand $p$ passe de 0 à 1 : c'est l'attente multipliée par la probabilité.
- **Droite verte.** Le trajet par A et C ne passe pas la porte : 80 s, quel que soit $p$.
- **Point violet.** Les deux droites se croisent en $p = 1/12$.
- **Point orange.** Avec $p = 0{,}3$, le trajet par B prend 93 s en moyenne.
- **Interprétation.** Le trajet le plus court sur le plan n'est le meilleur que si la porte est presque toujours ouverte.

**Décision : on programme le trajet M → A → C → P ; avec une porte fermée 3 fois sur 10, il gagne 13 s par trajet en moyenne, soit 520 s par jour.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Les questions 1 à 3 portent sur le même réseau, en minutes : S–A = 5, S–B = 2, B–A = 1, A–T = 4 et B–T = 8.

1. Quel sommet marque-t-on juste après S ? Quel coût prend alors A ?
2. Quel est le plus court trajet de S à T, et combien de temps dure-t-il ?
3. Après le marquage de B, T a le coût 10. Peut-on s'arrêter là ? Justifiez.
4. Une remise donne un coût de −3 € à une liaison. Peut-on utiliser Dijkstra ? Que fait-on ?
5. Cette question vient du cours sur les parcours. Dans quel cas un simple parcours en largeur suffit-il pour trouver le plus court trajet ?

**Solution**

1. **On marque B, et A passe à 3.** B a le plus petit coût, 2. Passer par B donne 2 + 1 = 3, mieux que 5. À revoir : [La mise à jour d'un voisin](#la-mise-a-jour-d-un-voisin).
2. **S → B → A → T, en 7 minutes.** A, marqué avec le coût 3, donne à T le coût 3 + 4 = 7. À revoir : [Remonter les prédécesseurs](#remonter-les-predecesseurs).
3. **Non.** Le coût 10 est provisoire : il descend à 7 au tour suivant. On s'arrête quand T est marqué. À revoir : le piège n°4 dans [Pièges classiques](#pieges-classiques).
4. **Non, on prend Bellman-Ford.** Un coût négatif peut faire baisser un sommet déjà marqué. À revoir : [Les cousins de Dijkstra](#les-cousins-de-dijkstra).
5. **Quand toutes les liaisons ont la même longueur.** Il suffit alors de compter les liaisons. À revoir : [parcours en largeur et en profondeur](graphes-parcours-largeur-profondeur.md).

## L'essentiel

- Un graphe pondéré porte un poids positif sur chaque arête. Dans ce cours, la longueur d'une chaîne est la somme de ses poids.
- Dijkstra marque à chaque tour le plus petit coût non visité, puis met à jour ses voisins.
  - $\boldsymbol{\text{coût}(V) \leftarrow \min\big(\text{coût}(V) \,;\, \text{coût}(S) + w(S, V)\big)}$
- Un sommet marqué a un coût définitif, parce que les poids sont positifs ou nuls.
- Le chemin se lit en remontant les prédécesseurs, du but vers le départ.
  - $\boldsymbol{V \leftarrow p(V) \leftarrow p\big(p(V)\big) \leftarrow \cdots \leftarrow M}$
- Un seul tableau donne les plus courts chemins vers tous les sommets ; le plus court n'est pas toujours le plus direct.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver le trajet le moins cher | tableau de Dijkstra | Exemple travaillé |
| Choisir le sommet suivant | plus petit coût non visité | Ce que la notion représente |
| Mettre à jour un voisin | $\min(\text{coût}(V) \,;\, \text{coût}(S) + w)$ | Les formules |
| Dérouler un premier tableau | marquer le plus petit coût, mettre à jour ses voisins | Exercice 1 |
| Reconstruire le chemin | remonter les prédécesseurs | Exercice 2 |
| Obtenir tous les trajets d'un départ | un seul tableau complet | Exercice 2 |
| Savoir si Dijkstra s'applique | poids tous positifs ou nuls | Exercice 3 |
| Tenir compte d'une allée fermée | retirer l'arête et refaire le tableau | Exercice 4 |
| Imposer un point de passage | $d(S, Q) + d(Q, T)$, deux tableaux | Exercice 5 |
| Choisir un trajet aux durées aléatoires | remplacer chaque durée par son espérance | Exercice 7 |
| Traiter des poids négatifs | Bellman-Ford : mise à jour de tous les arcs, $n - 1$ fois | Les cousins de Dijkstra |
| Aller plus vite vers un but connu | A\* : plus petit $\text{coût}(V) + h(V)$ | Les cousins de Dijkstra |

# Ressources et liens

## Sources du cours

- [Anne Benoit, *Algorithmique 2*, ENS de Lyon](https://graal.ens-lyon.fr/~abenoit/algo2/PolyAlgo2AB.pdf) : preuves « La mise à jour garde le meilleur chemin connu », « Pourquoi le sommet le moins cher est définitif », « Remonter les prédécesseurs donne bien un plus court chemin ».
- [*Introduction to Artificial Intelligence*, cours CS 188, université de Californie à Berkeley, 2022 (en anglais)](https://inst.eecs.berkeley.edu/~cs188/archive/fa22/assets/notes/cs188-fa22-note02.pdf) : preuve « Pourquoi A* trouve le plus court chemin ».

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Graphes pondérés](https://youtu.be/ZEiOWcqX7S4)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Trouver le plus court chemin avec l'algorithme de Dijkstra](https://youtu.be/rHylCtXtdNs)
- [Maths-cours, algorithme de Dijkstra étape par étape](https://www.maths-cours.fr/methode/algorithme-de-dijkstra-etape-par-etape/)
- [P. Leleux, Les technologies graphes : plus court chemin, Dijkstra, A*, Bellman-Ford (Smals Research, 2025)](https://www.smals.be/nl/content/les-technologies-graphes-leurs-applications-et-leurs-outils-un-tour-dhorizon-partie-1)
- [Annuaire des sites de mathématiques (cours, exercices, annales)](../parcours/ressources.md)
