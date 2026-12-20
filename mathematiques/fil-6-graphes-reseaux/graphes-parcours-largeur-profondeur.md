---
id: Timmy-MAT-GRA-GPAR-001
titre: Parcourir un graphe en largeur et en profondeur
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, NSI, graphes, parcours en largeur, parcours en profondeur, file, pile, connexité, distance]
ordre: 3
metiers: [Approvisionnement et logistique, Automatisme, Maintenance]
resume: Pour explorer un réseau sans rien oublier, on suit une règle simple. En largeur, on avance couche par couche et on obtient les distances ; en profondeur, on va au bout d'un chemin avant de revenir, et on repère les cycles.
---

> **Fil rouge 6 (graphes & réseaux)** · **Vient de** : [chaînes, cycles et connexité](graphes-chaines-cycles-euler.md) · [algorithmique et boucles](../fil-5-algorithmique/algorithmique-boucles.md) (fil 5) · **Sert à** : [plus court chemin, Dijkstra](graphes-pondere-dijkstra.md) (Tle), [centralités et PageRank](graphes-centralite-pagerank.md) (Tle), [arbres couvrants et réseaux](graphes-applications-industrielles.md) (BUT)

> **Programme officiel** · Programme de numérique et sciences informatiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · algorithmes sur les graphes : parcourir un graphe en profondeur d'abord, en largeur d'abord ; repérer la présence d'un cycle ; chercher un chemin · programme de mathématiques expertes (même BO) : chaîne, longueur d'une chaîne, graphe connexe

**À la fin de ce cours, vous saurez :**

- parcourir un réseau en largeur et lire la distance de chaque sommet au départ (exercices 1 et 4) ;
- parcourir un réseau en profondeur et repérer ses cycles (exercices 2 et 5) ;
- dire si un réseau est en un seul morceau, même après une coupure (exercice 3) ;
- guider un chariot dans un atelier et choisir l'emplacement de son dépôt (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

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

C'est une **boucle non bornée**, comme celles du programme de Seconde. En Python, une boucle `while` répète la règle « Boucle » tant que la liste d'attente n'est pas vide. Ranger cette liste dans une liste Python est une notion de Première.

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

Ici, la **distance** ne se compte pas en mètres, comme entre deux points d'un repère. On compte le plus petit **nombre d'allées** à suivre pour aller du départ à un poste.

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

Depuis M, on va toujours vers le premier poste relié pas encore visité, dans l'ordre alphabétique. Quand on est bloqué, on revient en arrière. On visite M, A, C, B, D, E, K.

Pour obtenir cet ordre avec la liste d'attente, on change deux habitudes :

- **Cocher plus tard.** On ne coche un poste qu'au moment où on le reprend. S'il est déjà coché, on l'efface simplement.
- **Écrire à l'envers.** On écrit les postes reliés à lui du dernier au premier, dans l'ordre alphabétique.

Ce parcours ne donne pas les distances : B, relié directement à M, n'est visité qu'en 4e position.

En revanche, il repère les **boucles fermées** du réseau, qu'on appellera des **cycles** en Terminale. On arrive en B en venant de C, et l'allée B–M ramène à M, déjà coché. Les allées M–A, A–C, C–B et B–M forment donc un tour qui revient à son point de départ.
:::

::: niveau Première
Dans le **parcours en profondeur**, on supprime toujours le **dernier** élément de la liste d'attente, le sommet en attente le plus récent. On s'enfonce le long d'un chemin aussi loin que possible. Bloqué, on revient au dernier carrefour qui offre une route nouvelle.

C'est la méthode de celui qui sort d'un labyrinthe en suivant un mur.

Depuis M, on va toujours vers le premier voisin pas encore visité, dans l'ordre alphabétique. Quand on est bloqué, on revient en arrière. L'ordre de visite est M, A, C, B, D, E, K : c'est l'exercice 2.

Pour retrouver cet ordre avec la liste, on ne marque un sommet vu qu'au moment où on le supprime. On ajoute ses voisins dans l'ordre alphabétique inverse. Un sommet déjà vu qu'on supprime est ignoré.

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

Le fil 5 n'étudie ni file ni pile. Il apporte la boucle `while` de l'[algorithmique](../fil-5-algorithmique/algorithmique-boucles.md), qui répète la règle « Boucle » tant que la file ou la pile n'est pas vide.

Attention à l'ordre de visite donné par la pile :

- **Avec les trois règles du début.** On marque un sommet vu dès qu'on l'empile, et on empile les voisins dans l'ordre alphabétique. La pile visite alors l'atelier dans l'ordre M, B, D, E, K, C, A : c'est bien un parcours en profondeur.
- **Ordre du schéma.** L'ordre M, A, C, B, D, E, K du schéma et de l'exercice 2 est celui de la version récursive, qui s'enfonce toujours dans le premier voisin jamais vu.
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

**Données.** Un graphe connexe, un départ $M$ et la file du parcours en largeur. On note $\delta(v)$ la vraie distance de $M$ à $v$, c'est-à-dire le plus petit nombre de liaisons, et $d(v)$ la valeur notée par le parcours.

**On cherche.** À montrer que $d(v) = \delta(v)$ pour tout sommet $v$.

**Raisonnement.** Démonstration par récurrence : on avance d'une couche à la suivante. La propriété au rang $k$ est : « à un moment, les sommets vus sont ceux de distance au plus $k$, leur valeur $d$ est juste, et la file contient exactement ceux de distance $k$ ».

**Étape 1, le départ.** Au début, seul $M$ est vu, il est seul dans la file, et $d(M) = \delta(M) = 0$. La propriété est vraie au rang 0.

**Étape 2, un sommet découvert est bien placé.** On suppose la propriété vraie au rang $k$. La file sert le plus ancien d'abord : tous les sommets de distance $k$ sortent avant les nouveaux. L'un d'eux, $u$, fait entrer un voisin $v$ jamais vu.

:::: calcul La distance du sommet découvert
- [3] $v$ n'est pas encore vu, donc sa distance dépasse $k$ :

  $$\delta(v) \geq k + 1$$

- [4] On peut aller de $M$ à $u$, puis prendre la liaison de $u$ à $v$ :

  $$\delta(v) \leq \delta(u) + 1 = k + 1$$

- [1] Les deux inégalités donnent l'égalité, et c'est la valeur notée :

  $$\delta(v) = k + 1 = d(u) + 1 = d(v)$$

::::

**Étape 3, aucun sommet n'est oublié.** Soit $w$ un sommet de distance $k + 1$. Sur un plus court trajet de $M$ à $w$, l'avant-dernier sommet est à la distance $k$ : il était dans la file. Quand il sort, il fait entrer $w$, si $w$ n'est pas déjà vu.

La file contient alors exactement les sommets de distance $k + 1$ : la propriété passe au rang suivant.

**Conclusion.** Le parcours en largeur traite les sommets par distance croissante, et la valeur $d(v) = d(u) + 1$ qu'il note est bien le plus petit nombre de liaisons de $M$ à $v$.

**Source.** [Anne Benoit, *Algorithmique 2*, ENS de Lyon, partie 2.2.2, théorème « Validité de BFS »](https://graal.ens-lyon.fr/~abenoit/algo2/PolyAlgo2AB.pdf)

:::

## Le travail d'un parcours

Chaque sommet atteignable entre une seule fois en attente, puisqu'on ne remet jamais en attente un sommet vu. Quand il sort, on examine toutes les liaisons qui le touchent : son degré.

La [formule des degrés](graphes-modeles-relations.md) donne la somme des degrés. Pour un graphe connexe à $n$ sommets et $a$ arêtes, le nombre d'opérations élémentaires vaut :

$$N_{\text{opérations}} = n + 2a$$

::: demonstration Compter les opérations d'un parcours

**Données.** Un graphe connexe à $n$ sommets et $a$ arêtes, rangé en listes de voisins.

**On cherche.** Le nombre $N$ d'opérations élémentaires : un retrait par sommet, un examen par voisin.

**Raisonnement.** Démonstration directe : on compte le travail fait pour un sommet, puis on additionne.

**Étape 1, un sommet.** Le sommet $v$ est marqué à son entrée : il n'entre qu'une fois, donc il ne sort qu'une fois. À sa sortie, on examine ses $\deg(v)$ voisins. Son travail vaut $1 + \deg(v)$.

**Étape 2, tous les sommets.** Le graphe est connexe, donc chacun des $n$ sommets est atteint. On additionne, en séparant les deux termes :

$$N = \sum_{v} \big(1 + \deg(v)\big) = n + \sum_{v} \deg(v)$$

**Étape 3, la formule des degrés.** La somme des degrés vaut le double du nombre d'arêtes :

$$N = n + 2a$$

**Conclusion.** Un parcours complet demande $n + 2a$ opérations élémentaires : son travail est proportionnel à la taille du graphe.

**Source.** [Anne Benoit, *Algorithmique 2*, ENS de Lyon, partie 2.2.2, « Complexité linéaire »](https://graal.ens-lyon.fr/~abenoit/algo2/PolyAlgo2AB.pdf)

:::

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

::: demonstration Le parcours repère la connexité et les cycles

**Données.** Un graphe non orienté à $n$ sommets, avec au plus une liaison entre deux sommets, et un parcours lancé depuis $M$. Chaque sommet vu, sauf $M$, a un prédécesseur : celui qui l'a fait découvrir.

**On cherche.** À justifier les deux tests : la connexité et la présence d'un cycle.

**Raisonnement.** Raisonnement par disjonction de cas : on traite la connexité, puis le cycle dans les deux sens.

**Cas 1, la connexité.** Le parcours voit tous les sommets reliés à $M$ par une chaîne, et seulement eux. S'il en voit $n$, deux sommets quelconques sont reliés en passant par $M$ : le graphe est connexe. S'il en voit moins, un sommet n'a aucune chaîne vers $M$ :

$$N_{\text{vus}} < n$$

Le graphe n'est alors pas connexe.

**Cas 2, une liaison vers un sommet déjà vu.** On est en $x$, et une liaison mène à $y$, déjà vu, sans que l'un soit le prédécesseur de l'autre. En remontant les prédécesseurs, $x$ et $y$ sont déjà reliés par une chaîne qui n'utilise pas cette liaison. La chaîne et la liaison forment un cycle.

**Cas 3, un cycle est toujours repéré.** On prend un cycle parmi les sommets vus, et $x$ son dernier sommet découvert. Ses deux voisins dans le cycle ont été vus avant lui. Un seul au plus est son prédécesseur : l'autre est relié à $x$ par une liaison du cas 2.

**Conclusion.** Le graphe est connexe exactement quand le parcours voit ses $n$ sommets. Il a un cycle, parmi les sommets vus, exactement quand une liaison mène à un sommet déjà vu. Ce sommet ne doit être ni le prédécesseur, ni un sommet découvert depuis là.

**Source.** [Anne Benoit, *Algorithmique 2*, ENS de Lyon, partie 2.2.4, « Applications des parcours »](https://graal.ens-lyon.fr/~abenoit/algo2/PolyAlgo2AB.pdf)

:::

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

> **Piège n°2** : croire que le parcours en profondeur donne les distances. Dans l'exercice 2, il atteint B en quatrième position, par M → A → C → B, alors que B est voisin de M : $d(B) = 1$. Seul le parcours en largeur donne les distances.

> **Piège n°3** : appliquer le parcours en largeur à des liaisons de longueurs différentes. Il compte des liaisons, pas des mètres. Dès que les allées n'ont pas la même longueur, il faut l'algorithme de [Dijkstra](graphes-pondere-dijkstra.md).

> **Piège n°4** : lire l'ordre de visite comme un trajet. Dans l'exercice 1, l'ordre est M, A, B, C, D, mais aucune allée ne relie A à B : le chariot ne peut pas suivre cette liste. Le trajet se lit en remontant les **prédécesseurs** depuis l'arrivée : D, C, A, M.

> **Piège n°5** : confondre la file et la pile. Une file sert le plus ancien d'abord, une pile le plus récent. Le même programme donne un parcours en largeur avec une file, et un parcours en profondeur avec une pile : un seul mot changé, et les distances deviennent fausses.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les couches autour du magasin

**Difficulté : 1/5**

**Énoncé.** Cinq postes sont reliés par des allées : M–A, M–B, A–C, B–C et C–D. Les voisins sont rangés dans l'ordre alphabétique, avec M en premier.

1. Faire le parcours en largeur depuis M. Donner l'ordre de visite.
2. Donner la distance de chaque poste à M, en nombre d'allées.
3. Donner un trajet le plus court de M à D.

**Solution**

1. **L'ordre.** M fait entrer A et B dans la file. A fait entrer C. B n'apporte rien de nouveau, car C est déjà vu. C fait entrer D. L'ordre est M, A, B, C, D.
2. **Les distances.** $d(M) = 0$ ; $d(A) = d(B) = 1$ ; $d(C) = 2$ ; $d(D) = 3$.
3. **Le trajet.** D a été découvert par C, C par A, A par M : M → A → C → D, en 3 allées.

::: demonstration

**Données.** Allées M–A, M–B, A–C, B–C, C–D ; départ M.

**On cherche.** La distance de chaque poste à M et un plus court trajet de M à D.

**Raisonnement.** Démonstration directe : on déroule la file et on note $d(v) = d(u) + 1$ à chaque découverte, puis on remonte les prédécesseurs.

**Étape 1, les découvertes.** Le départ est à la distance $d(M) = 0$.

:::: calcul Les distances, couche par couche
- [3] M découvre A et B :

  $$d(A) = d(B) = d(M) + 1$$

- [3] A découvre C ; B ne découvre rien, car C est déjà vu :

  $$d(C) = d(A) + 1$$

- [4] On remplace $d(A)$ par son expression :

  $$d(C) = d(M) + 2$$

- [3] C découvre D :

  $$d(D) = d(C) + 1 = d(M) + 3$$

- [1] Avec $d(M) = 0$, on lit les distances :

  $$d(A) = d(B) = 1 \qquad d(C) = 2 \qquad d(D) = 3$$

::::

**Étape 2, les prédécesseurs.** D a été découvert par C, C par A, et A par M.

**Conclusion.** Le plus court trajet de M à D compte 3 allées : M → A → C → D.

:::

```python run
from collections import deque

VOISINS = {"M": ["A", "B"], "A": ["M", "C"], "B": ["M", "C"], "C": ["A", "B", "D"], "D": ["C"]}
DEPART, ARRIVEE = "M", "D"

distance = {DEPART: 0}
predecesseur = {}
file = deque([DEPART])
ordre = []
while file:
    sommet = file.popleft()
    ordre.append(sommet)
    for voisin in VOISINS[sommet]:
        if voisin not in distance:
            distance[voisin] = distance[sommet] + 1
            predecesseur[voisin] = sommet
            file.append(voisin)
print(f"ordre de visite : {', '.join(ordre)}")
print(f"distances : {distance}")
trajet = [ARRIVEE]
while trajet[-1] != DEPART:
    trajet.append(predecesseur[trajet[-1]])
print(f"trajet : {' → '.join(reversed(trajet))}, {distance[ARRIVEE]} allées")
```

![Exercice 1 : parcours en largeur depuis M ; liaisons M-A, M-B, A-C, B-C, C-D ; distances d(M) = 0, d(A) = d(B) = 1, d(C) = 2, d(D) = 3 ; trajet le plus court M, A, C, D en vert](img/par-couches-simple.svg)

**Sur le graphe.**

- **Couleurs.** Une couleur par couche : M seul en couche 0, A et B en couche 1, C en 2, D en 3.
- **Allées vertes.** Le trajet M → A → C → D retrouvé par les prédécesseurs.
- **Interprétation.** Passer par B donne un autre trajet de même longueur ; le parcours garde le premier trouvé.

## Exercice 2 — En profondeur, et les cycles

**Difficulté : 2/5**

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

**Conclusion.** L'ordre de visite est M, A, C, B, D, E, K. La liaison B–M ferme le cycle M, A, C, B, et la liaison E–C ferme le cycle C, B, D, E.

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

![Exercice 2 : parcours en profondeur depuis M, ordre M, A, C, B, D, E, K ; arbre orange M-A, A-C, C-B, B-D, D-E, E-K ; les arêtes B-M et E-C en rouge mènent à des sommets déjà vus : deux cycles M, A, C, B et C, B, D, E](img/par-graphe-ex1.svg)

**Sur le graphe.**

- **Numéros.** Ils donnent l'ordre de visite de la question 1, de n° 1 (M) à n° 7 (K).
- **Flèches orange.** Le chemin suivi en s'enfonçant, avec 6 liaisons.
- **Pointillés rouges.** Les liaisons B–M et E–C de la question 2.
- **Interprétation.** Chaque pointillé rouge ajouté au chemin orange forme une boucle : deux liaisons de trop, deux cycles.

## Exercice 3 — Un câble coupé dans le réseau de l'usine

**Difficulté : 3/5**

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

**Conclusion.** Après la coupure de 4–7, le réseau reste connexe. Après celle de 5–6, il se coupe en deux morceaux : les machines 6, 7 et 8 sont isolées du serveur.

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

![Exercice 3 : 1. Câble 4-7 coupé (croix rouge) : depuis la machine 1 on atteint encore les 8 machines par 4, 5, 6 : réseau connexe. 2. Câble 5-6 coupé aussi : deux morceaux, machines 1 à 5 en bleu, machines 6, 7, 8 en orange, injoignables depuis 1](img/par-graphe-ex2.svg)

**Sur le graphe.**

- **Dessin 1.** Malgré la croix sur 4–7, le chemin 4 → 5 → 6 relie encore les deux moitiés.
- **Dessin 2.** La seconde croix sur 5–6 coupe ce dernier chemin : le morceau orange 6, 7, 8 est isolé.
- **Interprétation.** Le câble 5–6 était devenu le seul passage : c'est lui qu'il fallait réparer en premier.

## Exercice 4 — Combien de sauts jusqu'au capteur le plus loin ?

**Difficulté : 3/5**

**Énoncé.** Un serveur, branché sur le capteur 1, interroge six capteurs reliés par sept liaisons : 1–2, 1–3, 2–4, 3–4, 4–5, 5–6 et 3–6. Un message met 1 saut pour passer d'un capteur à un voisin. Les voisins sont rangés dans l'ordre croissant.

1. Faire le parcours en largeur depuis 1 : ordre de visite et nombre de sauts jusqu'à chaque capteur.
2. Combien d'opérations élémentaires demande ce parcours ?
3. Le cahier des charges impose au plus 2 sauts. Est-il respecté ? On ajoute la liaison 3–5 : que devient le capteur 5 ?

**Solution**

1. **Le parcours.** 1 fait entrer 2 et 3. 2 fait entrer 4. 3 fait entrer 6, car 4 est déjà vu. 4 fait entrer 5. 6 et 5 n'apportent rien. Ordre : 1, 2, 3, 4, 6, 5. Sauts : 1 pour 2 et 3 ; 2 pour 4 et 6 ; 3 pour 5.
2. **Le travail.** Avec $n = 6$ et $a = 7$ : $N_{\text{opérations}} = 6 + 2 \times 7 = 20$.
3. **Le cahier des charges.** Le capteur 5 est à 3 sauts : il n'est pas respecté. Avec 3–5, le capteur 3 découvre 5 : $d(5) = 1 + 1 = 2$. Tous les capteurs sont alors à 2 sauts au plus.

::: demonstration

**Données.** Liaisons 1–2, 1–3, 2–4, 3–4, 4–5, 5–6, 3–6 ; $n = 6$, $a = 7$.

**On cherche.** Le nombre de sauts de chaque capteur, le travail du parcours, et l'effet de la liaison 3–5.

**Raisonnement.** Démonstration directe : le parcours en largeur donne les vraies distances, $d(v) = d(u) + 1$ ; la formule du travail donne le nombre d'opérations.

**Étape 1, les couches.** Le capteur 1 découvre 2 et 3. Le capteur 2 découvre 4, et le capteur 3 découvre 6. Le capteur 4 découvre 5.

:::: calcul Les distances depuis le capteur 1
- [3] Le départ donne la première couche :

  $$d(2) = d(3) = d(1) + 1$$

- [4] La couche suivante part de 2 et de 3 :

  $$d(4) = d(2) + 1 \qquad d(6) = d(3) + 1$$

- [3] Le capteur 5 est découvert par 4 :

  $$d(5) = d(4) + 1$$

- [1] Avec $d(1) = 0$ :

  $$d(2) = d(3) = 1 \qquad d(4) = d(6) = 2 \qquad d(5) = 3$$

::::

**Étape 2, la liaison 3–5.** Le capteur 3 sort de la file avant le capteur 4, et 5 devient son voisin. La nouvelle distance de 5 vaut $d(3) + 1$, soit 2. Les autres distances ne changent pas, car aucune n'empruntait le capteur 5.

**Étape 3, le travail, sans la liaison 3–5.**

$$N_{\text{opérations}} = n + 2a = 6 + 2 \times 7 = 20$$

**Conclusion.** Sans la liaison 3–5, le capteur 5 est à 3 sauts et le cahier des charges n'est pas tenu ; avec elle, le plus loin est à 2 sauts.

:::

```python run
from collections import deque

LIAISONS = [(1, 2), (1, 3), (2, 4), (3, 4), (4, 5), (5, 6), (3, 6)]
SERVEUR = 1
SAUTS_MAX = 2


def sauts(liaisons):
    voisins = {}
    for a, b in liaisons:
        voisins.setdefault(a, []).append(b)
        voisins.setdefault(b, []).append(a)
    distance = {SERVEUR: 0}
    file = deque([SERVEUR])
    while file:
        capteur = file.popleft()
        for voisin in sorted(voisins[capteur]):
            if voisin not in distance:
                distance[voisin] = distance[capteur] + 1
                file.append(voisin)
    return distance

for nom, liaisons in (("réseau actuel", LIAISONS), ("avec 3-5", LIAISONS + [(3, 5)])):
    d = sauts(liaisons)
    pire = max(d.values())
    print(f"{nom} : ordre {list(d)} ; sauts {d} ; au plus {SAUTS_MAX} : {'oui' if pire <= SAUTS_MAX else 'non'}")
print(f"opérations : {len(sauts(LIAISONS)) + 2 * len(LIAISONS)}")
```

![Exercice 4 : réseau de capteurs 1-2, 1-3, 2-4, 3-4, 4-5, 5-6, 3-6 ; distances depuis le serveur 1 : capteurs 2 et 3 à 1 saut, 4 et 6 à 2 sauts, 5 à 3 sauts ; la liaison ajoutée 3-5 (pointillé violet) ramène le capteur 5 à 2 sauts](img/par-capteurs.svg)

**Sur le graphe.**

- **Couleurs.** Une couleur par nombre de sauts : bleu pour 1, vert pour 2, orange pour le capteur 5, à 3 sauts.
- **Pointillé violet.** La liaison 3–5 : elle place le capteur 5 juste derrière le capteur 3.
- **Interprétation.** Pour raccourcir le pire cas, on relie le capteur le plus loin à un capteur proche du serveur.

## Exercice 5 — Les tuyaux qu'on peut fermer

**Difficulté : 4/5**

**Énoncé.** Un compresseur C alimente cinq postes P1 à P5 par six tuyaux : C–P1, C–P2, P1–P3, P2–P3, P3–P4 et P4–P5. Pour une maintenance, on veut fermer un tuyau sans priver aucun poste d'air.

1. Faire le parcours en profondeur depuis C, en prenant toujours le premier voisin jamais vu (ordre C, P1, P2, P3, P4, P5). Donner l'ordre de visite.
2. Quelle liaison mène à un sommet déjà vu, autre que celui d'où l'on vient ? Quel cycle ferme-t-elle ?
3. Quels tuyaux peut-on fermer ? Lesquels sont critiques ?

**Solution**

1. **L'ordre.** C → P1 → P3. De P3, le premier voisin nouveau est P2. En P2, il ne reste rien de nouveau : on revient en P3, puis on descend en P4 et en P5. Ordre : C, P1, P3, P2, P4, P5.
2. **Le cycle.** En P2, venu de P3, la liaison P2–C mène à C, déjà vu : elle ferme le cycle C, P1, P3, P2.
3. **Les tuyaux.** Fermer un tuyau du cycle laisse l'autre côté du cycle : on peut fermer C–P1, P1–P3, P3–P2 ou P2–C. Fermer P3–P4 prive P4 et P5 ; fermer P4–P5 prive P5 : ces deux tuyaux sont critiques.

::: demonstration

**Données.** $n = 6$ sommets et $a = 6$ tuyaux ; le parcours en profondeur depuis C.

**On cherche.** Les cycles du réseau et les tuyaux dont la fermeture coupe un poste.

**Raisonnement.** Démonstration directe : le parcours en profondeur utilise une liaison par sommet découvert ; les liaisons restantes ferment chacune un cycle ; on teste ensuite la connexité sans chaque tuyau.

**Étape 1, les liaisons de descente.** Le parcours découvre 5 sommets après C, avec une liaison chacun :

$$n - 1 = 5 \text{ liaisons}$$

**Étape 2, les liaisons en plus.** Il reste $a - (n - 1) = 6 - 5 = 1$ liaison : P2–C. Elle mène à C déjà vu, et ferme le cycle C, P1, P3, P2.

**Étape 3, un tuyau du cycle.** Si on ferme P1–P3, l'air passe encore par C → P2 → P3. De même pour les trois autres tuyaux du cycle : le parcours depuis C voit toujours les 6 sommets.

**Étape 4, un tuyau hors du cycle.** Sans P3–P4, le parcours depuis C voit C, P1, P2, P3 :

$$N_{\text{vus}} = 4 < 6$$

Sans P4–P5, il voit 5 sommets sur 6.

**Conclusion.** Les quatre tuyaux du cycle peuvent être fermés un par un ; P3–P4 et P4–P5 sont critiques, car aucun autre chemin ne mène à P4 ou à P5.

:::

```python run
TUYAUX = [("C", "P1"), ("C", "P2"), ("P1", "P3"), ("P2", "P3"), ("P3", "P4"), ("P4", "P5")]
COMPRESSEUR = "C"


def voisins(tuyaux):
    liste = {}
    for a, b in tuyaux:
        liste.setdefault(a, []).append(b)
        liste.setdefault(b, []).append(a)
    return {s: sorted(v) for s, v in liste.items()}


def profondeur(tuyaux, depart):
    liste = voisins(tuyaux)
    vus = []

    def explorer(sommet):
        vus.append(sommet)
        for voisin in liste.get(sommet, []):
            if voisin not in vus:
                explorer(voisin)

    explorer(depart)
    return vus

print(f"ordre en profondeur : {', '.join(profondeur(TUYAUX, COMPRESSEUR))}")
postes = len(voisins(TUYAUX))
print(f"liaisons en plus de n - 1 : {len(TUYAUX) - (postes - 1)}")
for tuyau in TUYAUX:
    reste = [t for t in TUYAUX if t != tuyau]
    vus = len(profondeur(reste, COMPRESSEUR))
    print(f"fermer {tuyau[0]}-{tuyau[1]} : {vus} sommets alimentés sur {postes} → {'possible' if vus == postes else 'critique'}")
```

![Exercice 5 : réseau d'air comprimé, compresseur C et postes P1 à P5 ; tuyaux C-P1, C-P2, P1-P3, P2-P3, P3-P4, P4-P5 ; ordre du parcours en profondeur 1 à 6 : C, P1, P3, P2, P4, P5 ; le tuyau P2-C mène à C déjà vu et ferme le cycle C, P1, P3, P2 (violet) ; P3-P4 et P4-P5 sont des tuyaux critiques (orange) : en fermer un prive d'air P5](img/par-air-comprime.svg)

**Sur le graphe.**

- **Numéros de visite.** Ils suivent le parcours en profondeur : C, P1, P3, P2, puis P4 et P5.
- **Cycle violet.** C'est le cycle fermé par la liaison P2–C ; chacun de ses tuyaux a un remplaçant.
- **Tuyaux orange.** P3–P4 et P4–P5 n'ont aucun remplaçant : les fermer coupe des postes.
- **Interprétation.** Un tuyau est fermable quand il appartient à un cycle ; sinon, c'est un point fragile du réseau.

## Exercice 6 — Le trajet d'un chariot autonome

**Difficulté : 4/5**

Un chariot autonome se déplace dans un atelier découpé en cases de 2 m, 6 colonnes sur 4 rangées. Il passe d'une case à une case voisine, en ligne ou en colonne. Les machines occupent les 3 cases du bas de la colonne 3 et les 3 cases du haut de la colonne 5.

Le chariot part de la case S, en bas à gauche, et doit livrer la case T, en haut à droite.

![Plan de l'atelier pour l'exercice 6 : 6 colonnes sur 4 rangées de cases de 2 m (12 m sur 8 m) ; une machine occupe le bas de la colonne 3, une autre le haut de la colonne 5 ; le chariot part de S en bas à gauche et livre T en haut à droite](img/par-atelier.svg)

1. Combien de déplacements au minimum ? Quelle distance parcourt-il ?
2. Une palette est posée sur la seule case libre de la colonne 3. Que doit signaler le chariot ?

**Solution**

1. Chaque case libre est un sommet, chaque passage entre deux cases voisines une liaison. Le parcours en largeur depuis S écrit la distance de chaque case. Il trouve 14 déplacements jusqu'à T, soit 28 m. Sans obstacle, en ligne et en colonne, il en faudrait 8 : les machines imposent un détour de 6 déplacements.

2. Avec la palette, la colonne 3 est entièrement bouchée. Le parcours depuis S ne voit que les 8 cases des colonnes 1 et 2 : T n'est jamais atteinte. Le chariot doit signaler qu'aucun trajet n'existe, au lieu de chercher sans fin.

::: demonstration

**Données.** Une grille de 6 × 4 cases de côté $\ell = 2$ m, 6 cases occupées, le départ S et l'arrivée T, à 5 cases en ligne et 3 en colonne.

**On cherche.** La longueur du trajet, le détour imposé par les machines, et l'effet de la palette.

**Raisonnement.** Démonstration directe : le parcours en largeur donne la distance en déplacements, puis on convertit en mètres.

**Étape 1, les formules.** On note $x$ et $y$ les écarts entre S et T, en cases.

:::: calcul La longueur et le détour
- [3] Pour chaque case $v$ découverte depuis la case $u$, le parcours note :

  $$d(v) = d(u) + 1$$

- [4] Chaque déplacement mesure $\ell$. La longueur du trajet vaut :

  $$L = \ell \, d(T)$$

- [3] Sans machines, un trajet en ligne et en colonne demande $x + y$ déplacements. Le détour vaut :

  $$e = d(T) - (x + y)$$

- [1] Le parcours atteint T avec $d(T) = 14$. On remplace :

  $$L = 2 \times 14 = 28 \text{ m} \qquad e = 14 - (5 + 3) = 6$$

::::

**Étape 2, la palette.** Il reste $24 - 6 - 1 = 17$ cases libres, mais le parcours n'en voit que 8 :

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

![Exercice 6 : 1. Atelier de 6 cases sur 4, machines en gris ; chaque case porte sa distance au départ S ; le chariot atteint T en 14 déplacements par le chemin orange. 2. Une palette bloque la case du haut de la colonne 3 : les cases de droite n'ont plus de distance, T est injoignable](img/par-graphe-ex3.svg)

**Sur le graphe.**

- **Nombres.** Chaque case porte sa distance à S : 1, puis 2, et ainsi de suite jusqu'à 14 en T.
- **Cases orange.** Un plus court trajet : il monte par la colonne 2, passe en haut de la colonne 3 et redescend par la colonne 4.
- **Dessin 2.** La palette bouche le seul passage : les cases de droite gardent un tiret.
- **Interprétation.** Le parcours dit en même temps la longueur du trajet et s'il existe un trajet.

## Exercice 7 — Où placer le dépôt du chariot ? (exercice pivot : logistique interne)

**Difficulté : 5/5**

**Énoncé.** Un chariot livre les sept postes de l'atelier de l'exemple. Les allées relient M–A, M–B, A–C, B–C, B–D, C–E, D–E et E–K ; chacune mesure 15 m. Chaque livraison est un aller-retour depuis le dépôt du chariot, par le plus court trajet. Le dépôt est aujourd'hui en M ; on peut le déplacer en C ou en E.

![Exercice 7 : atelier de 7 postes ; allées M-A, M-B, A-C, B-C, B-D, C-E, D-E, E-K, chacune de 15 m ; livraisons par jour : M 6, A 10, B 6, C 12, D 4, E 8, K 10 ; emplacements candidats pour le dépôt du chariot : M, C et E (violet)](img/par-depot.svg)

Le chariot roule à 1 m/s, et une heure de chariot coûte 40 €. Déplacer le dépôt coûte 2 400 €.

**Rappel.** La [moyenne pondérée](../fil-4-statistiques/statistiques-descriptives.md) : chaque valeur compte autant de fois que son effectif : on divise la somme des $n_i x_i$ par la somme des effectifs $n_i$.

**Rappel.** La [proportionnalité](../fil-1-linearite/proportionnalite-fonctions.md) : à vitesse constante, la durée est proportionnelle à la distance.

1. Faire le parcours en largeur depuis M, depuis C, puis depuis E. Donner les distances, en allées.
2. Pour chaque emplacement, calculer la somme des distances pondérées par les livraisons, puis la distance moyenne d'une livraison.
3. En déduire la distance parcourue par jour pour chaque emplacement.
4. Combien de temps et d'argent le meilleur emplacement fait-il gagner par jour ? En combien de jours le déplacement est-il remboursé ?

**Solution**

1. **Les distances.** Depuis M : A et B à 1, C et D à 2, E à 3, K à 4. Depuis C : A, B, E à 1 ; M, D, K à 2. Depuis E : C, D, K à 1 ; A, B à 2 ; M à 3.
2. **Les sommes pondérées.** Il y a 56 livraisons par jour. Depuis M : 112, soit 2 allées en moyenne. Depuis C : 64, soit environ 1,14. Depuis E : 76, soit environ 1,36.
3. **Les distances par jour.** Un aller-retour sur une allée fait 30 m. Depuis M : $30 \times 112 = 3\,360$ m. Depuis C : 1 920 m. Depuis E : 2 280 m.
4. **Le gain.** Le dépôt en C économise $3\,360 - 1\,920 = 1\,440$ m par jour, soit 1 440 s, ou 24 min. À 40 € l'heure : 16 € par jour. Le déplacement est remboursé en $2\,400 / 16 = 150$ jours.

::: demonstration

**Données.**

- **Atelier.** Allées de $\ell = 15$ m ; chariot à $v_c = 1$ m/s.
- **Livraisons par jour $n_v$.** M 6, A 10, B 6, C 12, D 4, E 8, K 10.
- **Coûts.** Heure de chariot $h = 40$ € ; déplacement du dépôt $I = 2\,400$ €.

**On cherche.** La distance parcourue par jour pour chaque dépôt, le gain du meilleur et le temps de remboursement.

**Raisonnement.** Démonstration directe : le parcours en largeur donne les vraies distances $d(v)$ ; la distance par jour est une somme pondérée par les livraisons ; durée et coût sont proportionnels à la distance.

**Étape 1, les formules.**

:::: calcul De la distance en allées au remboursement
- [3] Pour un dépôt donné, on compte les allées livraison par livraison, et on divise par le nombre de livraisons pour la moyenne :

  $$S = \sum_v n_v \, d(v) \qquad \bar{d} = \frac{S}{\sum_v n_v}$$

- [4] Chaque allée est faite à l'aller et au retour :

  $$D = 2 \ell \, S$$

- [3] Passer du dépôt M au dépôt C économise une distance, donc un temps :

  $$t = \frac{D_M - D_C}{v_c}$$

- [1] Le gain par jour et le nombre de jours de remboursement valent :

  $$G = h \, t \qquad J = \frac{I}{G}$$

::::

**Étape 2, les distances depuis C.** C découvre A, B et E ; A découvre M, B découvre D, E découvre K :

$$d(A) = d(B) = d(E) = 1 \qquad d(M) = d(D) = d(K) = 2$$

**Étape 3, la somme pondérée depuis C.**

$$S_C = 6 \times 2 + 10 \times 1 + 6 \times 1 + 12 \times 0 + 4 \times 2 + 8 \times 1 + 10 \times 2 = 64$$

Le même calcul donne $S_M = 112$ et $S_E = 76$. Il y a 56 livraisons par jour, donc la moyenne depuis C vaut :

$$\bar{d}_C = \frac{64}{56} \approx 1{,}14 \text{ allée}$$

**Étape 4, la distance par jour.**

$$D_M = 30 \times 112 = 3\,360 \text{ m} \qquad D_C = 30 \times 64 = 1\,920 \text{ m}$$

**Étape 5, le gain.** Le chariot économise 1 440 m. À 1 m/s, cela fait 1 440 s, soit 24 min, ou 0,4 h :

$$G = 40 \times 0{,}4 = 16 \text{ € par jour}$$

**Étape 6, le remboursement.**

$$J = \frac{2\,400}{16} = 150 \text{ jours}$$

**Conclusion.** Le dépôt en C réduit la distance de 3 360 m à 1 920 m par jour. Il fait gagner 24 min et 16 € par jour : le déplacement est remboursé en 150 jours.

:::

```python run
from collections import deque

ALLEES = [("M", "A"), ("M", "B"), ("A", "C"), ("B", "C"), ("B", "D"), ("C", "E"), ("D", "E"), ("E", "K")]
LIVRAISONS = {"M": 6, "A": 10, "B": 6, "C": 12, "D": 4, "E": 8, "K": 10}
ALLEE = 15                # m
VITESSE = 1               # m/s
COUT_HEURE = 40           # €
DEPLACEMENT = 2400        # €
CANDIDATS = ["M", "C", "E"]
SECONDES_PAR_HEURE = 3600


def fr(value):
    return f"{value:,.2f}".replace(",", " ").replace(".", ",").replace(",00", "")


def distances(depart):
    voisins = {}
    for a, b in ALLEES:
        voisins.setdefault(a, []).append(b)
        voisins.setdefault(b, []).append(a)
    d = {depart: 0}
    file = deque([depart])
    while file:
        poste = file.popleft()
        for voisin in sorted(voisins[poste]):
            if voisin not in d:
                d[voisin] = d[poste] + 1
                file.append(voisin)
    return d

total = sum(LIVRAISONS.values())
metres = {}
for depot in CANDIDATS:
    d = distances(depot)
    somme = sum(LIVRAISONS[p] * d[p] for p in LIVRAISONS)
    metres[depot] = 2 * ALLEE * somme
    print(f"dépôt en {depot} : somme {somme}, moyenne {fr(somme / total)} (en allées), {fr(metres[depot])} m par jour")
meilleur = min(metres, key=metres.get)
gain_s = (metres["M"] - metres[meilleur]) / VITESSE
gain_euros = gain_s / SECONDES_PAR_HEURE * COUT_HEURE
print(f"meilleur : {meilleur} ; gain {fr(gain_s / 60)} min et {fr(gain_euros)} € par jour")
print(f"remboursé en {fr(DEPLACEMENT / gain_euros)} jours")
```

![Exercice 7 : distance parcourue par jour selon l'emplacement du dépôt ; somme pondérée des distances en allées : M 112, C 64, E 76 ; distance aller-retour de 30 m par allée : M 3 360 m, C 1 920 m, E 2 280 m ; C est le meilleur emplacement](img/par-depot-graphe.svg)

**Sur le graphe.**

- **Barres bleues.** Le dépôt en M, à un bout de l'atelier, fait parcourir 3 360 m par jour ; en E, 2 280 m.
- **Barre verte.** Le dépôt en C, à 2 allées au plus de chaque poste, ne demande que 1 920 m.
- **Sommes.** Elles pondèrent chaque distance par le nombre de livraisons : le poste C, livré 12 fois, compte beaucoup.
- **Interprétation.** Le meilleur dépôt est proche des postes les plus livrés, pas forcément au milieu du plan.

**Décision : on déplace le dépôt en C ; le chariot roule 1 440 m de moins par jour, et les 2 400 € du déplacement sont remboursés en 150 jours.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Les questions 1 et 2 portent sur le même réseau : A–B, A–C, B–D, C–D et D–E. Les voisins sont rangés dans l'ordre alphabétique.

1. Faites le parcours en largeur depuis A. À quelle distance de A se trouvent D et E ?
2. Faites le parcours en profondeur depuis A, en prenant toujours le premier voisin jamais vu. Donnez l'ordre de visite.
3. Un parcours lancé depuis le serveur voit 9 machines sur 12. Que peut-on dire du réseau, et combien de machines sont isolées du serveur ?
4. Les allées d'un atelier mesurent de 5 à 60 mètres. Le parcours en largeur donne-t-il le trajet le plus court en mètres ? Justifiez.
5. Cette question vient du cours sur les modèles de graphes. Quatre postes ont pour degrés 3, 2, 2 et 1. Combien y a-t-il de liaisons ?

**Solution**

1. **D est à 2 liaisons, E à 3.** A découvre B et C, B découvre D, puis D découvre E. À revoir : [En largeur : couche par couche](#en-largeur-couche-par-couche).
2. **A, B, D, C, E.** Depuis D, le premier voisin jamais vu est C. C n'a rien de nouveau : on revient en D, puis on va en E. À revoir : [En profondeur : jusqu'au bout](#en-profondeur-jusqu-au-bout).
3. **Le réseau n'est pas connexe, et 3 machines sont isolées.** Le parcours voit tout ce qui est relié au serveur, et rien d'autre. À revoir : [Repérer un cycle et la connexité](#reperer-un-cycle-et-la-connexite).
4. **Non.** Il compte les allées, pas les mètres : deux longues allées peuvent être pires que trois courtes. À revoir : le piège n°3 dans [Pièges classiques](#pieges-classiques).
5. **4 liaisons.** La somme des degrés vaut 8, et chaque liaison y est comptée deux fois. À revoir : [la formule des degrés](graphes-modeles-relations.md).

## L'essentiel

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
| Écrire les couches et les distances | file, $d(v) = d(u) + 1$ | Exercice 1 |
| Savoir si un réseau a des boucles | parcours en profondeur, liaison vers un sommet déjà vu | Exercice 2 |
| Savoir si tout est relié | comparer $N_{\text{vus}}$ et $n$ | Exercice 3 |
| Vérifier un nombre de sauts maximal | plus grande distance du parcours en largeur | Exercice 4 |
| Trouver les liaisons critiques | celles qui n'appartiennent à aucun cycle | Exercice 5 |
| Guider un robot dans une grille | une case = un sommet, parcours en largeur | Exercice 6 |
| Placer un dépôt | somme des distances pondérées par les livraisons | Exercice 7 |
| Tenir compte de longueurs différentes | algorithme de Dijkstra | Pièges classiques |

# Ressources et liens

## Sources du cours

- [Anne Benoit, *Algorithmique 2*, ENS de Lyon](https://graal.ens-lyon.fr/~abenoit/algo2/PolyAlgo2AB.pdf) : preuves « Le parcours en largeur donne les vraies distances », « Compter les opérations d'un parcours », « Le parcours repère la connexité et les cycles ».

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Chaînes dans un graphe](https://youtu.be/88D9yWJAYYk)
- [Programme de NSI de terminale, algorithmes sur les graphes (Éduscol, PDF)](https://eduscol.education.gouv.fr/sites/default/files/document/spe247annexe1158933pdf-89502.pdf)
- [P. Leleux, Les technologies graphes, leurs applications et leurs outils, partie 1 (Smals Research, 2025)](https://www.smals.be/nl/content/les-technologies-graphes-leurs-applications-et-leurs-outils-un-tour-dhorizon-partie-1)
- [Annuaire des sites de mathématiques (cours, exercices, annales)](../parcours/ressources.md)
