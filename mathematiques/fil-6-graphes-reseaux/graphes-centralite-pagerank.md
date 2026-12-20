---
id: Timmy-MAT-GRA-GCEN-001
titre: Mesurer l'importance d'un sommet : centralités et PageRank
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, maths expertes, graphes, centralité, intermédiarité, proximité, PageRank, chaîne de Markov]
ordre: 5
metiers: [Maintenance, Approvisionnement et logistique, Bases de données]
resume: Quel poste placer au centre, quelle machine protéger en priorité, quelle fiche technique afficher en premier ? Trois mesures de centralité et l'idée du PageRank répondent avec des distances et une matrice.
---

> **Fil rouge 6 (graphes & réseaux)** · **Vient de** : [parcours en largeur et en profondeur](graphes-parcours-largeur-profondeur.md) · [plus court chemin, Dijkstra](graphes-pondere-dijkstra.md) · **Sert à** : [arbres couvrants et réseaux](graphes-applications-industrielles.md) (BUT), [bases de données orientées graphe](../../informatique/bases-de-donnees/bases-orientees-graphe.md) (informatique)

> **Programme officiel** · Programme de mathématiques expertes de terminale générale (BO spécial n° 8 du 25 juillet 2019) · graphes et matrices : graphe orienté pondéré, chaîne de Markov, matrice de transition, distribution invariante · les mesures de centralité n'y figurent pas : elles sont données en approfondissement

**À la fin de ce cours, vous saurez :**

- calculer le degré et la proximité d'un sommet, et choisir le poste le plus central (exercice 1) ;
- calculer une intermédiarité et trouver un passage obligé (exercices 2, 4 et 6) ;
- classer des fiches liées entre elles avec une matrice de transition et le PageRank (exercices 3 et 5) ;
- choisir la machine à protéger, en croisant sa place dans le réseau et son risque de panne (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Tous les sommets ne se valent pas

<!-- zone-niveau reseau-atelier : Seconde → Terminale -->
::: niveau Seconde
On dessine l'atelier comme un plan : chaque poste (M, A, B, C, D, E, K) est un point, et chaque allée qui relie deux postes est un trait. Il y a 8 allées : M–A, M–B, A–C, B–C, B–D, C–E, D–E et E–K.

Certains postes comptent plus que d'autres : une machine en panne peut bloquer tout l'atelier, ou ne gêner personne. Une page web peut être lue par des millions de lecteurs, ou par aucun.

Ce plan fait de points et de traits n'est pas au programme de Seconde. Il s'appellera un **graphe** en Terminale, dans l'option mathématiques expertes : les postes y seront des **sommets**.
:::

::: niveau Première
On dessine l'atelier comme un plan : chaque poste (M, A, B, C, D, E, K) est un point, et chacune des 8 allées qui relient deux postes est un trait. Certains postes comptent plus que d'autres : une machine en panne peut bloquer tout l'atelier, ou ne gêner personne.

Ce plan de points et de traits n'est pas au programme de Première : on l'étudie en Terminale, dans l'option mathématiques expertes, sous le nom de **graphe**. Les postes y sont des **sommets**, et un réseau de pages web liées en est un autre exemple.
:::

::: niveau Terminale
Dans un réseau, certains sommets comptent plus que d'autres. Une machine en panne peut bloquer tout l'atelier, ou ne gêner personne. Une page web peut être lue par des millions de lecteurs, ou par aucun.
:::

<!-- zone-niveau trois-centralites : Seconde → Terminale -->
::: niveau Seconde
Mesurer cette importance s'appelle la **centralité**. « Important » peut vouloir dire trois choses, et chacune se compte sur le plan :

- **Nombre de voisins.** On compte les allées qui partent du poste. B, C et E en ont 3 ; K n'en a qu'une.
- **Proximité.** La distance entre deux postes est le plus petit nombre d'allées à suivre. Depuis C, on atteint A, B et E en 1 allée, puis M, D et K en 2 allées : 9 allées en tout pour 6 postes.
- **Passage obligé.** On regarde si le poste est sur le trajet le plus court des autres. Pour aller de K vers M, A, B, C ou D, on passe toujours par E.

En moyenne, C est donc à 1,5 allée de chaque poste, le plus proche de tous :

$$\frac{9}{6} = 1{,}5$$

En comptant toutes les paires de postes, E est le plus souvent traversé (score ≈ 5,83), juste devant C (5,5). En Terminale (mathématiques expertes), le nombre de voisins s'appellera le **degré** et le passage obligé l'**intermédiarité**.
:::

::: niveau Première
Mesurer cette importance s'appelle la **centralité**. Il n'y a pas une seule mesure, car « important » peut vouloir dire trois choses :

- **Nombre de voisins.** B, C et E sont reliés directement à 3 postes ; K à un seul.
- **Proximité.** La distance de deux postes est le plus petit nombre d'allées qui les relie. Les distances de C aux 6 autres postes sont 1, 1, 1, 2, 2 et 2 ; leur somme vaut 9.
- **Passage obligé.** On compte les trajets les plus courts entre deux autres postes qui passent par le poste. Les 5 trajets de K vers M, A, B, C et D passent tous par E.

La distance moyenne de C aux autres postes est la plus petite de l'atelier : C est le plus proche de tous.

$$\bar{d} = \frac{9}{6} = 1{,}5$$

Avec toutes les paires, E obtient un score de passage ≈ 5,83, juste devant C (5,5). En Terminale (mathématiques expertes), le nombre de voisins s'appelle le **degré** et le passage obligé l'**intermédiarité**.
:::

::: niveau Terminale
Mesurer cette importance s'appelle la **centralité**. Il n'y a pas une seule mesure, car « important » peut vouloir dire trois choses :

- **Degré.** Le sommet a beaucoup de voisins directs.
- **Proximité.** Le sommet est proche de tous les autres.
- **Intermédiarité.** Le sommet est sur le chemin des autres : il sert de passage.
:::

```mermaid
flowchart TB
    R["Réseau :<br/>sommets, liaisons"] --> D["Degré :<br/>nombre de voisins"]
    R --> P["Proximité :<br/>distances aux autres"]
    R --> I["Intermédiarité :<br/>passages obligés"]
    R --> PR["PageRank :<br/>lecteur au hasard"]
```

![Trois regards sur l'atelier : 1. degré, B, C et E ont 3 voisins ; 2. proximité, C est le plus proche de tous (somme des distances 9) ; 3. intermédiarité, E est sur le plus de plus courts chemins des autres (≈ 5,83), devant C (5,5)](img/cen-idee.svg)

**Sur le schéma.**

- **Dessin 1.** Trois postes ont 3 voisins : B, C et E.
- **Dessin 2.** C est le plus proche de tous : la somme de ses distances aux autres vaut 9.
- **Dessin 3.** E est le passage le plus fréquent, juste devant C.
- **Interprétation.** Les trois mesures ne désignent pas le même poste : il faut choisir celle qui répond à la question posée.

::: facile
Certains sommets sont plus importants que d'autres.
On mesure cette importance : c'est la **centralité**.
Le **degré** compte les voisins.
La **proximité** regarde la distance aux autres sommets.
L'**intermédiarité** regarde si le sommet est un passage.
:::

## Le lecteur au hasard : l'idée du PageRank

<!-- zone-niveau lecteur-au-hasard : Seconde → Terminale -->
::: niveau Seconde
Les moteurs de recherche ont rendu célèbre une quatrième mesure, pour des pages reliées par des liens à sens unique. Un lecteur arrive sur une page, puis clique au hasard sur un des liens de cette page, et ainsi de suite. Au bout d'un long moment, la part du temps passée sur chaque page est son **PageRank**.

Exemple avec les trois fiches de l'exercice 3 : F1 renvoie vers F2 et F3, F2 vers F3, F3 vers F1. Un lecteur sur F1 choisit F2 ou F3 avec la même chance : la probabilité d'aller sur F2 sachant qu'il est sur F1 vaut $P_{F1}(F2) = \frac{1}{2}$. Sur F2 ou F3, il suit l'unique lien.

Imaginons 1 000 lecteurs : 400 sur F1, 200 sur F2 et 400 sur F3. Chacun clique une fois :

- **Vers F1.** Les 400 lecteurs de F3 arrivent : 400 lecteurs.
- **Vers F2.** La moitié des 400 lecteurs de F1 arrive : 200 lecteurs.
- **Vers F3.** L'autre moitié de F1 et les 200 lecteurs de F2 arrivent : $200 + 200 = 400$ lecteurs.

La répartition 400 ; 200 ; 400 ne change pas d'un clic à l'autre : les parts 0,4 ; 0,2 ; 0,4 sont le PageRank des trois fiches. F2, qui ne reçoit que la moitié des lecteurs de F1, est deux fois moins lue.

En Terminale, dans l'option mathématiques expertes, on rangera ces probabilités dans un tableau de nombres, une **matrice**. La répartition qui ne bouge plus s'appellera la **distribution invariante**.
:::

::: niveau Première
Les moteurs de recherche ont rendu célèbre une quatrième mesure, pour des pages reliées par des liens à sens unique. Un lecteur arrive sur une page, puis clique au hasard sur un des liens de cette page, et ainsi de suite. Au bout d'un long moment, la part du temps passée sur chaque page est son **PageRank**.

Exemple avec les trois fiches de l'exercice 3 : F1 renvoie vers F2 et F3, F2 vers F3, F3 vers F1. Chaque clic est une épreuve, décrite par un arbre pondéré : $P_{F1}(F2) = P_{F1}(F3) = \frac{1}{2}$, $P_{F2}(F3) = 1$ et $P_{F3}(F1) = 1$.

Le lecteur part d'une fiche choisie au hasard, chacune avec la probabilité $\frac{1}{3}$. Après un clic, la formule des probabilités totales donne pour F3 :

$$P(F3) = \frac{1}{3} \times \frac{1}{2} + \frac{1}{3} \times 1 = \frac{1}{2}$$

De même, $P(F2) = \frac{1}{6}$ et $P(F1) = \frac{1}{3}$. On recommence clic après clic : les probabilités se rapprochent de 0,4 ; 0,2 ; 0,4. Cette répartition ne bouge plus : avec 0,4 sur F1 et 0,2 sur F2, F3 reçoit encore 0,4.

$$0{,}4 \times \frac{1}{2} + 0{,}2 \times 1 = 0{,}4$$

Ces parts sont le PageRank des trois fiches. En Terminale, dans l'option mathématiques expertes, ces calculs deviendront un produit par une **matrice de transition**, et la répartition stable s'appellera la **distribution invariante**.
:::

::: niveau Terminale
Les moteurs de recherche ont rendu célèbre une quatrième mesure, pour les graphes orientés. Un lecteur arrive sur une page, puis clique au hasard sur un des liens de cette page, et ainsi de suite.

Au bout d'un long moment, on regarde la part du temps qu'il a passée sur chaque page. Une page vers laquelle pointent beaucoup de pages, elles-mêmes souvent visitées, reçoit une grande part. Cette part est le **PageRank** de la page.
:::

Les articles de Smals Research cités en ressources rappellent que ces mesures servent bien au-delà du web. On les utilise en logistique, pour la détection de fraude, en biologie ou pour recommander des documents.

::: facile
Un lecteur clique au hasard sur des liens.
Il va de page en page pendant longtemps.
On regarde le temps passé sur chaque page.
Une page souvent visitée est importante.
C'est l'idée du **PageRank**.
:::

## Le vocabulaire

| Terme | Définition | Exemple à l'atelier |
|---|---|---|
| centralité | mesure de l'importance d'un sommet | le poste à surveiller en priorité |
| centralité de degré | nombre de voisins, rapporté au maximum possible | poste qui échange avec beaucoup d'autres |
| proximité | inverse de la distance moyenne aux autres sommets | bon emplacement pour un magasin |
| intermédiarité | nombre de plus courts trajets qui passent par le sommet | cellule de transfert entre deux îlots |
| matrice de transition | probabilités de passer d'un sommet à un autre | lien d'une fiche vers une autre |
| distribution invariante | parts du temps qui ne changent plus d'une étape à l'autre | classement des fiches techniques |

> **À retenir** : le degré compte les voisins, la proximité mesure l'éloignement moyen, l'intermédiarité compte les passages obligés. Le PageRank est la distribution invariante d'une marche au hasard sur un graphe orienté.

# Les formules

## Degré et proximité

Pour un graphe connexe à $n$ sommets, le degré est rapporté au plus grand degré possible, $n - 1$ :

$$C_D(v) = \frac{\deg(v)}{n - 1}$$

La proximité utilise les distances $d(v, w)$ données par le [parcours en largeur](graphes-parcours-largeur-profondeur.md). Plus leur somme est petite, plus le sommet est proche de tous :

$$C_P(v) = \frac{n - 1}{\displaystyle\sum_{w \ne v} d(v, w)}$$

::: demonstration Pourquoi ces deux centralités restent entre 0 et 1

**Données.** Un graphe connexe à $n$ sommets, avec $n \geq 2$ et au plus une liaison entre deux sommets.

**On cherche.** Les valeurs possibles de $C_D(v)$ et de $C_P(v)$, et le sens de $C_P(v)$.

**Raisonnement.** Démonstration directe : on encadre le degré, puis la somme des distances.

**Étape 1, le degré.** Le graphe est connexe, donc $v$ a au moins un voisin ; il en a au plus $n - 1$, tous les autres :

$$0 < \deg(v) \leq n - 1$$

On divise par $n - 1$ : la centralité de degré est entre 0 et 1.

$$0 < C_D(v) \leq 1$$

**Étape 2, la proximité.** On note $\bar{d}(v)$ la moyenne des distances de $v$ aux $n - 1$ autres sommets.

:::: calcul La proximité est l'inverse de la distance moyenne
- [3] La distance moyenne est la somme des distances divisée par leur nombre :

  $$\bar{d}(v) = \frac{1}{n - 1} \sum_{w \ne v} d(v, w)$$

- [4] On prend l'inverse et on reconnaît la proximité :

  $$\frac{1}{\bar{d}(v)} = \frac{n - 1}{\sum_{w \ne v} d(v, w)} = C_P(v)$$

- [1] Deux sommets différents sont au moins à une liaison l'un de l'autre : $\bar{d}(v) \geq 1$. Donc :

  $$0 < C_P(v) \leq 1$$

::::

**Conclusion.** Les deux centralités sont entre 0 et 1. Elles valent 1 ensemble, exactement quand $v$ est voisin de tous les autres.

**Source.** [Lada Adamic, *Centrality*, cours CS224W, université Stanford, diapositives sur le degré et la proximité normalisés, pour les définitions (en anglais)](https://snap.stanford.edu/class/cs224w-2015/slides/02-centrality.pdf)

:::

**Ce que cela représente.**

- **Données.** Un graphe connexe à $n$ sommets ; les distances de $v$ aux $n - 1$ autres.
- **Méthode.** La distance moyenne est $\bar{d} = \dfrac{1}{n-1}\sum d(v, w)$, et $C_P(v) = \dfrac{1}{\bar{d}}$.
- **Résultat.** $C_P(v) = 1$ quand $v$ est voisin de tous ; $C_P(v)$ est petit quand $v$ est au bout du réseau.
- **Interprétation.** Deux nombres entre 0 et 1, faciles à comparer d'un sommet à l'autre.

## L'intermédiarité

Pour deux sommets $s$ et $t$, on note $\sigma_{st}$ le nombre de plus courts chemins de $s$ à $t$, et $\sigma_{st}(v)$ le nombre de ceux qui passent par $v$. L'intermédiarité de $v$ additionne, sur toutes les paires qui ne contiennent pas $v$, la part des plus courts chemins qui passent par $v$ :

$$B(v) = \sum_{\{s, t\}} \frac{\sigma_{st}(v)}{\sigma_{st}}$$

Quand chaque paire n'a qu'un plus court chemin, $B(v)$ compte simplement les paires dont le trajet passe par $v$.

::: demonstration La somme des intermédiarités

**Données.** Un graphe connexe ; pour chaque paire $\{s, t\}$, ses $\sigma_{st}$ plus courts chemins, tous de longueur $d(s, t)$.

**On cherche.** La somme des intermédiarités de tous les sommets.

**Raisonnement.** Démonstration directe : on compte de deux façons les sommets intermédiaires, paire par paire, puis sommet par sommet.

**Étape 1, une paire.** Un plus court chemin de longueur $d(s, t)$ passe par $d(s, t) + 1$ sommets. Sans ses deux bouts, il en reste $d(s, t) - 1$.

**Étape 2, le double comptage.**

:::: calcul Du total par paire au total par sommet
- [3] Pour une paire, on additionne sur tous les sommets $v$ le nombre de chemins qui passent par $v$. Chaque chemin est compté une fois par sommet intermédiaire :

  $$\sum_{v} \sigma_{st}(v) = \sigma_{st} \, \big(d(s, t) - 1\big)$$

- [4] On divise par $\sigma_{st}$, qui n'est pas nul :

  $$\sum_{v} \frac{\sigma_{st}(v)}{\sigma_{st}} = d(s, t) - 1$$

- [1] On additionne sur toutes les paires. Rangé sommet par sommet, le membre de gauche est la somme des intermédiarités :

  $$\sum_{v} B(v) = \sum_{\{s, t\}} \big(d(s, t) - 1\big)$$

::::

**Conclusion.** On additionne les intermédiarités de tous les sommets d'un côté, et la distance moins 1 de toutes les paires de l'autre. Les deux sommes sont égales : c'est un contrôle rapide d'un calcul à la main.

**Source.** [Lada Adamic, *Centrality*, cours CS224W, université Stanford, diapositive « Betweenness », pour la définition (en anglais)](https://snap.stanford.edu/class/cs224w-2015/slides/02-centrality.pdf)

:::

## La matrice de transition et le PageRank

Dans un graphe orienté, le lecteur sur la page $i$ suit au hasard un de ses $\ell_i$ liens sortants. La **matrice de transition** $P$ a pour coefficient :

$$p_{ij} = \frac{1}{\ell_i} \text{ si la page } i \text{ renvoie vers } j, \quad p_{ij} = 0 \text{ sinon}$$

La ligne $\pi_n$ donne la probabilité d'être sur chaque page à l'étape $n$. Une étape de plus revient à multiplier par $P$, comme dans le cours de [mathématiques expertes](graphes-chaines-cycles-euler.md) sur les puissances de matrices :

$$\pi_{n+1} = \pi_n \, P$$

Le PageRank est la **distribution invariante** : la ligne $\pi$ dont les coefficients ont pour somme 1 et qui vérifie :

$$\pi = \pi \, P$$

Les moteurs ajoutent un **facteur d'amortissement** $d$, souvent $0{,}85$. À chaque étape, le lecteur suit un lien avec la probabilité $d$, ou saute sur une page quelconque :

$$\pi = \frac{1 - d}{n} + d \, \pi \, P$$

::: demonstration La marche au hasard et son équilibre

**Données.** Un graphe orienté à $n$ pages, où chaque page $i$ a $\ell_i \geq 1$ liens sortants ; sa matrice de transition $P$ ; un facteur $d$ avec $0 \leq d < 1$. Pour éviter la confusion avec $n$, on note $k$ le numéro de l'étape.

**On cherche.** À justifier $\pi_{k+1} = \pi_k \, P$, et à montrer que l'équation avec amortissement a au plus une solution.

**Raisonnement.** Démonstration directe : les probabilités totales donnent une étape de la marche, puis on compare deux solutions de l'équation.

**Étape 1, les lignes de $P$.** La ligne $i$ contient $\ell_i$ coefficients égaux à $\dfrac{1}{\ell_i}$ :

$$\sum_{j} p_{ij} = \ell_i \times \frac{1}{\ell_i} = 1$$

**Étape 2, une étape de la marche.** Pour être sur $j$ à l'étape $k + 1$, le lecteur était sur une page $i$, puis a suivi le lien vers $j$. La formule des probabilités totales donne :

$$\pi_{k+1}(j) = \sum_{i} \pi_k(i) \, p_{ij}$$

C'est le coefficient $j$ du produit $\pi_k \, P$. Si la marche se stabilise, la ligne limite vérifie $\pi = \pi \, P$.

**Étape 3, l'amortissement.** On suppose que deux lignes $\pi$ et $\pi'$ vérifient l'équation avec amortissement.

:::: calcul Deux solutions sont forcément égales
- [3] On soustrait les deux équations ; le terme $\dfrac{1 - d}{n}$ disparaît :

  $$\pi - \pi' = d \, (\pi - \pi') \, P$$

- [4] On note $e_i$ l'écart $|\pi(i) - \pi'(i)|$. La valeur absolue d'une somme ne dépasse pas la somme des valeurs absolues :

  $$e_j \leq d \sum_{i} e_i \, p_{ij}$$

- [4] On additionne sur $j$. Chaque ligne de $P$ a pour somme 1 :

  $$\sum_{j} e_j \leq d \sum_{i} e_i$$

- [1] Les deux sommes sont le même nombre $E$, positif ou nul. Comme $d < 1$ :

  $$(1 - d) \, E \leq 0 \quad \text{donc} \quad E = 0$$

::::

Le même calcul montre qu'à chaque étape l'écart à l'équilibre est multiplié par $d$ au plus : la marche avec amortissement converge.

**Conclusion.** $P$ fait passer d'une étape à la suivante, et le facteur d'amortissement garantit un seul équilibre : le classement ne dépend pas de la page de départ.

**Source.** [Ana Busic, *PageRank et les chaînes de Markov*, Inria Paris et ENS, cours 3, « Algorithme PageRank »](https://www.di.ens.fr/~busic/mar/cours/MAR_2018_cours3.pdf)

:::

![1. Trois fiches techniques liées : F1 renvoie vers F2 et F3 (probabilité 1/2 chacune), F2 vers F3 (1), F3 vers F1 (1). 2. Part du temps passé par le lecteur au hasard sur chaque fiche : F1 0,4 ; F2 0,2 ; F3 0,4](img/cen-marcheur.svg)

**Sur le schéma.**

- **Dessin 1.** F1 a deux liens sortants : chacun a la probabilité $\frac{1}{2}$. F2 et F3 n'en ont qu'un : probabilité 1.
- **Dessin 2.** Les parts de temps 0,4 ; 0,2 ; 0,4, calculées à l'exercice 3.
- **Interprétation.** F2 ne reçoit que la moitié des visites de F1 : elle est deux fois moins lue que F1 et F3.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $C_D(v)$ | centralité de degré | $\frac{3}{6} = 0{,}5$ pour le poste C |
| $d(v, w)$ | distance en liaisons | 4 allées de M à K |
| $C_P(v)$ | proximité | $\frac{6}{9} \approx 0{,}67$ pour C |
| $\sigma_{st}$ | nombre de plus courts chemins de $s$ à $t$ | 2 trajets de même longueur |
| $B(v)$ | intermédiarité | 12 pour la cellule X |
| $P$, $\pi$ | matrice de transition, distribution invariante | $\pi = (0{,}4 \,;\, 0{,}2 \,;\, 0{,}4)$ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Parcours en largeur :<br/>distances (Tle)"] --> C["Centralités,<br/>PageRank (Tle)"]
    M["Matrices,<br/>puissances (Tle)"] --> C
    C --> A["Réseaux d'usine,<br/>arbres (BUT)"]
    C --> BD["Bases orientées<br/>graphe (info)"]
```

Le [parcours en largeur](graphes-parcours-largeur-profondeur.md) donne les distances ; la proximité et l'intermédiarité ne sont que des façons de les additionner. Le PageRank reprend la [matrice d'adjacence](graphes-chaines-cycles-euler.md), divise chaque ligne par le nombre de liens et cherche la ligne qui ne bouge plus.

Ces mesures sont rangées dans les [bases de données orientées graphe](../../informatique/bases-de-donnees/bases-orientees-graphe.md), qui les calculent sur des millions de sommets. Au BUT, les [réseaux d'usine](graphes-applications-industrielles.md) cherchent à relier tous les postes au moindre coût : la centralité dit ensuite quels postes protéger.

# Exemple travaillé

**Où placer le magasin de l'atelier ?** On reprend l'atelier du cours sur les parcours : allées M–A, M–B, A–C, B–C, B–D, C–E, D–E et E–K. On veut placer le magasin au poste le plus proche de tous.

**Étape 1, les distances.** Le parcours en largeur depuis chaque poste donne ses distances aux six autres. Depuis C, par exemple :

- **À distance 1.** A, B et E.
- **À distance 2.** M, D et K.

La somme des distances de C vaut :

$$1 + 1 + 1 + 2 + 2 + 2 = 9$$

**Étape 2, les sommes de tous les postes.** On fait de même depuis chaque poste :

| Poste | M | A | B | C | D | E | K |
|---|---|---|---|---|---|---|---|
| degré | 2 | 2 | 3 | 3 | 2 | 3 | 1 |
| somme des distances | 13 | 12 | 10 | 9 | 11 | 10 | 15 |

**Étape 3, la proximité.** Avec $n = 7$, la proximité de C vaut :

$$C_P(C) = \frac{6}{9} \approx 0{,}67$$

C'est la plus grande. B et E arrivent ensuite, puis le poste K, au bout, ferme la marche :

$$C_P(B) = C_P(E) = \frac{6}{10} = 0{,}6 \qquad C_P(K) = \frac{6}{15} = 0{,}4$$

**Étape 4, conclure.** Trois postes ont le plus grand degré, 3 : le degré ne départage pas B, C et E. La proximité choisit C. Placé en C, le magasin est en moyenne à 1,5 allée de chaque poste :

$$\bar{d} = \frac{9}{6} = 1{,}5$$

```python run
from collections import deque

allees = [("M", "A"), ("M", "B"), ("A", "C"), ("B", "C"),
          ("B", "D"), ("C", "E"), ("D", "E"), ("E", "K")]
voisins = {}
for a, b in allees:
    voisins.setdefault(a, []).append(b)
    voisins.setdefault(b, []).append(a)


def distances(depart):
    d, file = {depart: 0}, deque([depart])
    while file:
        u = file.popleft()
        for v in voisins[u]:
            if v not in d:
                d[v] = d[u] + 1
                file.append(v)
    return d


n = len(voisins)
for poste in "MABCDEK":
    somme = sum(distances(poste).values())
    print(poste, "degré", len(voisins[poste]), "somme", somme,
          "proximité", round((n - 1) / somme, 2))
```

![Exemple : l'atelier, chaque poste avec son degré et sa somme des distances ; C a la plus petite somme, 9, donc la plus grande proximité 6/9 ≈ 0,67 : on y place le magasin ; K, au bout, a la somme 15](img/cen-graphe-ex.svg)

**Sur le graphe.**

- **Étiquettes.** Chaque poste porte son degré et sa somme des distances, comme le tableau de l'étape 2.
- **Poste orange.** C, avec la plus petite somme, 9.
- **Interprétation.** C est au milieu du dessin, à deux allées au plus de chaque poste.

# Pièges classiques

> **Piège classique** : croire qu'un sommet de petit degré est sans importance. Dans l'exercice 6, la cellule X n'a pas plus de voisins que la machine A2, mais tous les trajets entre les deux îlots passent par elle.

> **Piège n°2** : compter deux fois une paire dans l'intermédiarité. La paire $\{s, t\}$ et la paire $\{t, s\}$ sont la même : on compte chaque paire une seule fois, sans le sommet $v$ lui-même.

> **Piège n°3** : oublier qu'une ligne de la matrice de transition a pour somme 1. Une page avec trois liens donne $\frac{1}{3}$ à chacun, pas 1 : sinon le lecteur au hasard « se multiplie » à chaque clic.

> **Piège n°4** : oublier les pages sans lien sortant. Leur ligne dans $P$ serait nulle, et la somme des probabilités baisserait à chaque étape : le lecteur « disparaît ». On remplace cette ligne par $\frac{1}{n}$ partout : arrivé dans une impasse, le lecteur repart d'une page au hasard.

> **Piège n°5** : comparer les intermédiarités de deux réseaux de tailles différentes. $B(v)$ grandit avec le nombre de paires. On divise d'abord par le nombre de paires qui ne contiennent pas $v$, soit $\frac{(n-1)(n-2)}{2}$ : on obtient la part des trajets, entre 0 et 1.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le poste au centre de l'étoile

**Difficulté : 1/5**

**Énoncé.** Cinq postes sont reliés par cinq liaisons : C–A, C–B, C–D, C–E et A–B.

1. Calculer la centralité de degré $C_D$ de chaque poste.
2. Calculer la proximité $C_P$ de C, de A et de D.
3. Quel poste est le plus central ?

**Solution**

1. **Degrés.** Avec $n = 5$, on divise le degré par $n - 1 = 4$. C a 4 voisins : $C_D = 1$. A et B en ont 2 : $C_D = 0{,}5$. D et E en ont 1 : $C_D = 0{,}25$.
2. **Proximités.** C est voisin de tous : somme des distances 4, $C_P = 4 / 4 = 1$. A : distances 1, 1, 2, 2, somme 6, $C_P = 4 / 6 \approx 0{,}67$. D : distances 1, 2, 2, 2, somme 7, $C_P = 4 / 7 \approx 0{,}57$.
3. **Le plus central.** C a la plus grande valeur pour les deux mesures.

::: demonstration

**Données.** $n = 5$ sommets ; liaisons C–A, C–B, C–D, C–E, A–B.

**On cherche.** $C_D$ et $C_P$ des postes.

**Raisonnement.** Démonstration directe : on applique les deux formules du cours, avec les distances lues sur le graphe.

**Étape 1, le degré de C.**

$$C_D(C) = \frac{\deg(C)}{n - 1} = \frac{4}{4} = 1$$

**Étape 2, les autres degrés.** $C_D(A) = C_D(B) = 2 / 4 = 0{,}5$ et $C_D(D) = C_D(E) = 1 / 4 = 0{,}25$.

**Étape 3, la proximité de A.** A est à 1 de B et de C, à 2 de D et de E :

$$C_P(A) = \frac{4}{1 + 1 + 2 + 2} = \frac{4}{6} \approx 0{,}67$$

**Étape 4, la proximité de D.** D est à 1 de C, à 2 de A, B et E :

$$C_P(D) = \frac{4}{1 + 2 + 2 + 2} = \frac{4}{7} \approx 0{,}57$$

**Conclusion.** C a $C_D = 1$ et $C_P = 1$ : c'est le poste le plus central.

:::

```python run
from collections import deque

LIAISONS = [("C", "A"), ("C", "B"), ("C", "D"), ("C", "E"), ("A", "B")]

voisins = {}
for a, b in LIAISONS:
    voisins.setdefault(a, []).append(b)
    voisins.setdefault(b, []).append(a)
n = len(voisins)


def distances(depart):
    d = {depart: 0}
    file = deque([depart])
    while file:
        s = file.popleft()
        for v in voisins[s]:
            if v not in d:
                d[v] = d[s] + 1
                file.append(v)
    return d

for poste in sorted(voisins):
    cd = len(voisins[poste]) / (n - 1)
    cp = (n - 1) / sum(distances(poste).values())
    print(f"{poste} : C_D = {cd:.2f} ; C_P = {cp:.2f}".replace(".", ","))
```

![Exercice 1 : cinq postes ; liaisons C-A, C-B, C-D, C-E, A-B ; centralité de degré C 1, A et B 0,5, D et E 0,25 ; proximité C 1, A et B 0,67, D et E 0,57](img/cen-etoile.svg)

**Sur le graphe.**

- **Poste violet.** C touche les 4 autres : ses deux centralités valent 1, le maximum.
- **Postes du haut.** A et B ont une liaison de plus que D et E : leurs deux valeurs sont plus grandes.
- **Interprétation.** Ici, degré et proximité donnent le même classement ; ce n'est pas toujours le cas.

## Exercice 2 — Le poste du milieu d'une ligne

**Difficulté : 2/5**

Cinq postes sont en ligne : P1–P2, P2–P3, P3–P4 et P4–P5.

1. Calculer l'intermédiarité de chaque poste.
2. On ajoute une liaison directe P2–P4. Que devient l'intermédiarité de P3 ?

**Solution**

1. Chaque paire n'a qu'un trajet. P3 est sur le trajet des paires {P1, P4}, {P1, P5}, {P2, P4} et {P2, P5} : $B(P3) = 4$. P2 est sur le trajet de {P1, P3}, {P1, P4} et {P1, P5} : $B(P2) = 3$. Par symétrie, $B(P4) = 3$. Les bouts P1 et P5 ne sont sur aucun trajet : $B = 0$.

2. Avec P2–P4, le trajet de P2 à P4 prend la liaison directe. Plus aucun plus court trajet ne passe par P3 : $B(P3) = 0$. P2 et P4 gardent 3.

::: demonstration

**Données.** Cinq postes en ligne ; puis la liaison P2–P4 en plus.

**Raisonnement.** Démonstration directe : on compte les paires, puis on contrôle avec la somme des intermédiarités.

**Étape 1, le contrôle.** On range les paires de la ligne selon leur distance $k$ : il y en a $m_k$ à la distance $k$.

:::: calcul La somme des intermédiarités de la ligne
- [3] On part de la formule du cours :

  $$\sum_{v} B(v) = \sum_{\{s, t\}} \big(d(s, t) - 1\big)$$

- [4] Les $m_k$ paires à la distance $k$ apportent chacune $k - 1$ :

  $$\sum_{v} B(v) = \sum_{k} m_k \, (k - 1)$$

- [1] La ligne a 4 paires à distance 1, 3 à distance 2, 2 à distance 3 et 1 à distance 4 :

  $$4 \times 0 + 3 \times 1 + 2 \times 2 + 1 \times 3 = 10$$

::::

Les intermédiarités trouvées donnent bien le même total :

$$0 + 3 + 4 + 3 + 0 = 10$$

**Étape 2, la liaison en plus.** Avec la liaison P2–P4, le trajet de P2 à P4 a pour longueur 1 au lieu de 2. Aucun sommet n'est entre P2 et P4 :

$$\sigma_{P2\,P4}(P3) = 0$$

Les trajets de P1 et P2 vers P4 et P5 passent par la liaison directe. Ceux qui touchent P3 l'ont pour bout, et ne comptent pas pour lui.

**Conclusion.** Sur la ligne, les intermédiarités valent 0, 3, 4, 3, 0, et P3 est le poste du milieu ; avec la liaison P2–P4, P3 tombe à 0.

:::

```python run
from collections import deque
from itertools import combinations


def intermediarites(liaisons):
    voisins = {}
    for a, b in liaisons:
        voisins.setdefault(a, []).append(b)
        voisins.setdefault(b, []).append(a)

    def chemins(depart):              # distances et nombres de plus courts chemins
        d, nb, file = {depart: 0}, {depart: 1}, deque([depart])
        while file:
            u = file.popleft()
            for v in voisins[u]:
                if v not in d:
                    d[v], nb[v] = d[u] + 1, 0
                    file.append(v)
                if d[v] == d[u] + 1:
                    nb[v] += nb[u]
        return d, nb

    info = {s: chemins(s) for s in voisins}
    B = {v: 0 for v in voisins}
    for s, t in combinations(voisins, 2):
        (ds, ns), (dt, nt) = info[s], info[t]
        for v in voisins:
            if v not in (s, t) and ds[v] + dt[v] == ds[t]:
                B[v] += ns[v] * nt[v] / ns[t]
    return B


ligne = [("P1", "P2"), ("P2", "P3"), ("P3", "P4"), ("P4", "P5")]
print(intermediarites(ligne))
print(intermediarites(ligne + [("P2", "P4")]))
```

![Exercice 2 : 1. Cinq postes en ligne P1 à P5 : intermédiarités 0, 3, 4, 3, 0 ; P3 est au milieu de 4 trajets. 2. Avec la liaison directe P2-P4 (violet) : P3 tombe à 0, P2 et P4 gardent 3](img/cen-graphe-ex1.svg)

**Sur le graphe.**

- **Dessin 1.** P3, en orange, a la plus grande intermédiarité : $B = 4$.
- **Dessin 2.** La liaison violette contourne P3 : $B(P3) = 0$.
- **Interprétation.** Un raccourci retire son rôle de passage au poste qu'il contourne.

## Exercice 3 — Classer trois fiches techniques

**Difficulté : 3/5**

Un intranet de maintenance compte trois fiches. F1 renvoie vers F2 et F3, F2 renvoie vers F3, et F3 renvoie vers F1.

1. Écrire la matrice de transition $P$.
2. Calculer la distribution invariante $\pi$.
3. Partir de $\pi_0 = \left(\frac{1}{3} \,;\, \frac{1}{3} \,;\, \frac{1}{3}\right)$ et calculer quelques étapes. Que remarque-t-on ?

**Solution**

1. F1 a deux liens : $\frac{1}{2}$ vers F2 et $\frac{1}{2}$ vers F3. F2 et F3 ont un lien chacun :

   $$P = \begin{pmatrix} 0 & \frac{1}{2} & \frac{1}{2} \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{pmatrix}$$

2. La distribution invariante est $\pi = (0{,}4 \,;\, 0{,}2 \,;\, 0{,}4)$ : F1 et F3 sont les fiches les plus lues, F2 deux fois moins.

3. Les étapes oscillent : $\pi_1 = \left(\frac{1}{3} \,;\, \frac{1}{6} \,;\, \frac{1}{2}\right)$, $\pi_2 = \left(\frac{1}{2} \,;\, \frac{1}{6} \,;\, \frac{1}{3}\right)$… À l'étape 8, on lit $\pi_8 \approx (0{,}396 \,;\, 0{,}208 \,;\, 0{,}396)$, déjà proche de $\pi$.

::: demonstration

**Données.** La matrice $P$ ; on cherche $\pi = (a \,;\, b \,;\, c)$ avec $\pi = \pi P$ et $a + b + c = 1$.

**On cherche.** La distribution invariante $\pi$.

**Raisonnement.** Démonstration directe : on écrit le système, on exprime $b$ et $c$ en fonction de $a$, puis on utilise la somme.

**Étape 1, les équations.** Seule F3 renvoie vers F1, et F2 ne reçoit que la moitié des visites de F1.

:::: calcul Les trois coordonnées
- [3] La première colonne de $P$ donne la première coordonnée :

  $$a = c$$

- [3] La deuxième colonne donne :

  $$b = \frac{1}{2} \, a$$

- [4] La somme des coordonnées vaut 1. On remplace $b$ et $c$ :

  $$a + \frac{1}{2} \, a + a = 1$$

- [4] On regroupe les termes en $a$ :

  $$\frac{5}{2} \, a = 1$$

- [1] On divise par $\dfrac{5}{2}$, puis on en déduit $b$ et $c$ :

  $$a = \frac{2}{5} = 0{,}4 \qquad b = 0{,}2 \qquad c = 0{,}4$$

::::

**Étape 2, la vérification.** La troisième colonne redonne $c$ :

$$\frac{1}{2} \times 0{,}4 + 1 \times 0{,}2 = 0{,}4$$

**Conclusion.** La distribution invariante est $\pi = (0{,}4 \,;\, 0{,}2 \,;\, 0{,}4)$ : à long terme, le lecteur passe 40 % du temps sur F1, 20 % sur F2 et 40 % sur F3.

:::

```python run
from fractions import Fraction

P = [[0, Fraction(1, 2), Fraction(1, 2)],
     [0, 0, 1],
     [1, 0, 0]]


def etape(pi):
    return [sum(pi[i] * P[i][j] for i in range(3)) for j in range(3)]


pi = [Fraction(1, 3)] * 3
for n in range(1, 9):
    pi = etape(pi)
    print(n, [round(float(x), 3) for x in pi])

invariante = [Fraction(2, 5), Fraction(1, 5), Fraction(2, 5)]
print("pi P = pi :", etape(invariante) == invariante)

d = 0.85                                   # facteur d'amortissement
pr = [1 / 3] * 3
for _ in range(100):
    pr = [(1 - d) / 3 + d * x for x in etape(pr)]
print("avec amortissement :", [round(x, 2) for x in pr])
```

Avec l'amortissement $d = 0{,}85$, le programme donne $\pi \approx (0{,}39 \,;\, 0{,}21 \,;\, 0{,}40)$ : le classement ne change presque pas.

![Exercice 3 : parts de F1 (bleu), F2 (violet) et F3 (orange) de l'étape 0 à l'étape 8 en partant de 1/3 partout ; elles oscillent puis se rapprochent de 0,4 ; 0,2 ; 0,4 (pointillés)](img/cen-graphe-ex2.svg)

**Sur le graphe.**

- **Étape 0.** Les trois courbes partent de $\frac{1}{3}$.
- **Courbes bleue et orange.** F1 et F3 s'échangent la première place, puis se resserrent autour de 0,4.
- **Courbe violette.** F2 oscille autour de 0,2.
- **Interprétation.** Les oscillations s'amortissent : la suite $(\pi_n)$ se rapproche de la distribution invariante.

## Exercice 4 — Deux plus courts chemins

**Difficulté : 3/5**

**Énoncé.** Quatre postes forment un carré : A–B, B–C, C–D et D–A. Un cinquième poste E est relié à C.

1. Combien y a-t-il de plus courts chemins de A à C ? Et de A à E ?
2. Calculer l'intermédiarité de chaque poste.
3. Vérifier le résultat avec la somme des intermédiarités.

**Solution**

1. **Les chemins.** De A à C, il y a 2 chemins de longueur 2 : par B ou par D. De A à E, il y en a 2 aussi, de longueur 3 : A–B–C–E et A–D–C–E.
2. **Les intermédiarités.** Une paire à deux chemins donne la moitié de 1 à chacun de leurs sommets intermédiaires.

   - **A.** La paire {B, D} a deux chemins, l'un par A : $B(A) = 0{,}5$.
   - **B et D.** {A, C} et {A, E} donnent 0,5 chacune : $B(B) = B(D) = 1$.
   - **C.** {B, D} donne 0,5 ; {A, E}, {B, E} et {D, E} donnent 1 chacune : $B(C) = 3{,}5$.
   - **E.** Il n'est sur aucun trajet : $B(E) = 0$.

3. **Contrôle.** La somme vaut $0{,}5 + 1 + 3{,}5 + 1 + 0 = 6$. Les paires à distance 2 sont {A, C}, {B, D}, {B, E} et {D, E}, chacune apporte 1 ; la paire {A, E}, à distance 3, apporte 2 : $4 + 2 = 6$ ✓.

::: demonstration

**Données.** Arêtes A–B, B–C, C–D, D–A, C–E.

**On cherche.** $B(v)$ pour chaque poste.

**Raisonnement.** Démonstration directe : on partage chaque paire entre ses plus courts chemins, puis on contrôle avec la somme des distances moins 1.

**Étape 1, les paires.** Les paires voisines n'ont pas de sommet intermédiaire. {A, C}, {B, D} et {A, E} ont deux plus courts chemins. {B, E} et {D, E} n'en ont qu'un, qui passe par C.

**Étape 2, l'intermédiarité de C.**

:::: calcul Les quatre paires qui passent par C
- [3] On additionne la part de chaque paire :

  $$B(C) = \sum_{\{s, t\}} \frac{\sigma_{st}(C)}{\sigma_{st}}$$

- [3] Pour {B, D}, un chemin sur deux passe par C :

  $$\frac{\sigma_{BD}(C)}{\sigma_{BD}} = \frac{1}{2}$$

- [4] Pour {A, E}, les deux chemins passent par C :

  $$\frac{\sigma_{AE}(C)}{\sigma_{AE}} = \frac{2}{2} = 1$$

- [1] {B, E} et {D, E} donnent 1 chacune :

  $$B(C) = 0{,}5 + 1 + 1 + 1 = 3{,}5$$

::::

**Étape 3, les autres postes.** A reçoit la moitié de {B, D}. B et D reçoivent chacun la moitié de {A, C} et la moitié de {A, E}. E n'est jamais intermédiaire.

$$B(A) = 0{,}5 \qquad B(B) = 0{,}5 + 0{,}5 = 1 \qquad B(D) = 0{,}5 + 0{,}5 = 1$$

**Étape 4, le contrôle.** Quatre paires sont à distance 2 et une à distance 3. La somme des distances moins 1 vaut :

$$4 \times 1 + 1 \times 2 = 6$$

Les intermédiarités donnent le même total :

$$0{,}5 + 1 + 3{,}5 + 1 + 0 = 6$$

**Conclusion.** Les intermédiarités valent A 0,5, B 1, C 3,5, D 1 et E 0 ; C, seul passage vers E, est le poste le plus traversé.

:::

```python run
from collections import deque
from itertools import combinations

ARETES = [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("C", "E")]

voisins = {}
for a, b in ARETES:
    voisins.setdefault(a, []).append(b)
    voisins.setdefault(b, []).append(a)


def comptage(depart):
    """Distances et nombres de plus courts chemins depuis un sommet."""
    d, sigma = {depart: 0}, {depart: 1}
    file = deque([depart])
    while file:
        s = file.popleft()
        for v in voisins[s]:
            if v not in d:
                d[v], sigma[v] = d[s] + 1, 0
                file.append(v)
            if d[v] == d[s] + 1:
                sigma[v] += sigma[s]
    return d, sigma

info = {s: comptage(s) for s in voisins}
inter = {v: 0.0 for v in voisins}
controle = 0
for s, t in combinations(sorted(voisins), 2):
    d_st, sigma_st = info[s][0][t], info[s][1][t]
    controle += d_st - 1
    for v in voisins:
        if v not in (s, t) and info[s][0][v] + info[v][0][t] == d_st:
            inter[v] += info[s][1][v] * info[v][1][t] / sigma_st
print({v: round(b, 2) for v, b in inter.items()})
print(f"somme {sum(inter.values()):g} ; somme des d - 1 : {controle}")
```

![Exercice 4 : carré A-B, B-C, C-D, D-A et poste E relié à C ; de A à C, deux plus courts chemins, par B ou par D (vert et orange) ; intermédiarités A 0,5, B 1, C 3,5, D 1, E 0 ; somme 6](img/cen-carre.svg)

**Sur le graphe.**

- **Chemins vert et orange.** Les deux plus courts chemins de A à C : B et D se partagent la paire, 0,5 chacun.
- **Poste violet.** C cumule 3,5 : tout trajet vers E passe par lui.
- **Interprétation.** Un trajet partagé entre deux chemins compte pour moitié ; c'est ce qui donne des intermédiarités non entières.

## Exercice 5 — Une fiche que personne ne cite

**Difficulté : 4/5**

**Énoncé.** On reprend les trois fiches de l'exercice 3 : F1 renvoie vers F2 et F3, F2 vers F3, F3 vers F1. Un technicien ajoute une fiche F4, qui renvoie vers F2 ; aucune fiche ne renvoie vers F4.

1. Écrire la matrice de transition $P$ à 4 fiches.
2. Sans amortissement, quelle est la distribution invariante ? Que vaut la part de F4 ?
3. Avec l'amortissement $d = 0{,}85$, écrire les équations du PageRank. Les résoudre.
4. Comparer les deux classements.

**Solution**

1. **La matrice.** Dans l'ordre F1, F2, F3, F4 :

   $$P = \begin{pmatrix} 0 & 0{,}5 & 0{,}5 & 0 \\ 0 & 0 & 1 & 0 \\ 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \end{pmatrix}$$

2. **Sans amortissement.** Aucun lien n'arrive sur F4 : la colonne 4 de $P$ est nulle, donc $\pi_4 = 0$. Les trois autres fiches retrouvent la distribution de l'exercice 3 : $\pi = (0{,}4 \,;\, 0{,}2 \,;\, 0{,}4 \,;\, 0)$.
3. **Avec amortissement.** Chaque fiche reçoit d'abord $(1 - 0{,}85) / 4 = 0{,}0375$, puis 0,85 fois ce que lui envoient ses liens. On trouve $\pi \approx (0{,}360 \,;\, 0{,}222 \,;\, 0{,}380 \,;\, 0{,}0375)$.
4. **Les classements.** F3 passe devant F1, et F2 gagne un peu grâce au lien de F4. F4 n'a que la part du saut au hasard, mais elle n'est plus nulle.

::: demonstration

**Données.** La matrice $P$ ci-dessus ; $n = 4$ ; $d = 0{,}85$.

**On cherche.** La distribution $\pi$ qui vérifie l'équation avec amortissement.

**Raisonnement.** Démonstration directe : on écrit une équation par fiche, on exprime $\pi_2$ et $\pi_3$ en fonction de $\pi_1$, puis on résout.

**Étape 1, une équation par fiche.** On note $r = \dfrac{1 - d}{n}$ la part du saut au hasard. Aucun lien n'arrive sur F4. F2 reçoit la moitié de F1 et tout F4, F3 la moitié de F1 et tout F2, F1 tout F3.

:::: calcul La part de F1
- [3] Les équations de F4 et de F2 donnent :

  $$\pi_4 = r \qquad \pi_2 = r + d \left(\frac{\pi_1}{2} + \pi_4\right)$$

- [4] On remplace $\pi_4$ par $r$ :

  $$\pi_2 = r (1 + d) + \frac{d}{2} \, \pi_1$$

- [3] L'équation de F3 est :

  $$\pi_3 = r + d \left(\frac{\pi_1}{2} + \pi_2\right)$$

- [4] On remplace $\pi_2$ et on regroupe :

  $$\pi_3 = r (1 + d + d^2) + \frac{d (1 + d)}{2} \, \pi_1$$

- [4] On reporte dans l'équation de F1, $\pi_1 = r + d \, \pi_3$ :

  $$\pi_1 = r (1 + d + d^2 + d^3) + \frac{d^2 (1 + d)}{2} \, \pi_1$$

- [1] On regroupe les termes en $\pi_1$, puis on divise :

  $$\pi_1 = \frac{r (1 + d + d^2 + d^3)}{1 - \frac{d^2 (1 + d)}{2}}$$

::::

**Étape 2, les valeurs.** On calcule d'abord $r$ :

$$r = \frac{1 - 0{,}85}{4} = 0{,}0375$$

Le numérateur vaut environ 0,1195 et le dénominateur environ 0,3317 :

$$\pi_1 \approx \frac{0{,}1195}{0{,}3317} \approx 0{,}360$$

Les autres parts suivent :

$$\pi_2 \approx 0{,}0694 + 0{,}425 \times 0{,}360 \approx 0{,}222 \qquad \pi_3 \approx 0{,}0965 + 0{,}786 \times 0{,}360 \approx 0{,}380$$

**Étape 3, le contrôle.** $0{,}360 + 0{,}222 + 0{,}380 + 0{,}0375 \approx 1$.

**Conclusion.** Avec amortissement, $\pi \approx (0{,}360 \,;\, 0{,}222 \,;\, 0{,}380 \,;\, 0{,}0375)$ : F4 n'est plus à zéro, et son lien fait monter F2.

:::

```python run
LIENS = {"F1": ["F2", "F3"], "F2": ["F3"], "F3": ["F1"], "F4": ["F2"]}
AMORTISSEMENT = 0.85
ETAPES = 200

fiches = list(LIENS)
n = len(fiches)


def pagerank(d):
    pi = {f: 1 / n for f in fiches}
    for _ in range(ETAPES):
        nouveau = {f: (1 - d) / n for f in fiches}
        for source, cibles in LIENS.items():
            for cible in cibles:
                nouveau[cible] += d * pi[source] / len(cibles)
        pi = nouveau
    return pi

pi = pagerank(AMORTISSEMENT)
print("avec amortissement :", " ; ".join(f"{f} {v:.4f}".replace(".", ",") for f, v in pi.items()))
print(f"somme : {sum(pi.values()):.4f}".replace(".", ","))
```

![Exercice 5 : 1. fiches F1 vers F2 et F3 (1/2 chacun), F2 vers F3, F3 vers F1, nouvelle fiche F4 vers F2 ; aucun lien vers F4. 2. PageRank avec amortissement 0,85 : F1 0,360 ; F2 0,222 ; F3 0,380 ; F4 0,0375](img/cen-fiches.svg)

**Sur le graphe.**

- **Flèche orange.** Le seul lien de F4 part vers F2 ; aucune flèche n'arrive sur F4.
- **Barres bleues.** F3 dépasse F1, et F2 monte à 0,222 au lieu de 0,2.
- **Barre orange.** F4 garde 0,0375, la part du saut au hasard.
- **Interprétation.** Le facteur d'amortissement donne une petite part à chaque fiche, même à celle que personne ne cite.

## Exercice 6 — La cellule de transfert à protéger

**Difficulté : 4/5**

Une usine a deux îlots. L'îlot d'usinage compte quatre machines, A1 à A4, et l'îlot d'assemblage trois, B1 à B3. Une cellule de transfert X, avec un robot, passe les pièces de l'un à l'autre.

![Plan de l'usine de l'exercice 6 : îlot A d'usinage (A1 à A4), îlot B d'assemblage (B1 à B3) ; entre les deux, la cellule de transfert X, reliée à A2, A3, B1 et B2 par des convoyeurs](img/cen-usine.svg)

Les convoyeurs relient A1–A2, A1–A3, A2–A3, A1–A4, A2–A4, A2–X, A3–X, X–B1, X–B2, B1–B2, B1–B3 et B2–B3.

1. Calculer le degré et l'intermédiarité de X. Quelle machine faut-il protéger en priorité ?
2. On ajoute un convoyeur direct A3–B2. Que devient l'intermédiarité de X ?

**Solution**

1. X a 4 voisins, autant que A2. Mais chaque trajet d'une machine A vers une machine B passe par X. Il y a $4 \times 3 = 12$ telles paires : $B(X) = 12$. A2 n'a que 6,5. La cellule X est le passage obligé de l'usine : c'est elle qu'il faut protéger en priorité (maintenance préventive, robot de secours).

2. Avec A3–B2, une partie des trajets entre îlots contourne X. Le calcul donne $B(X) \approx 5{,}17$, à égalité avec A3 : le risque est partagé.

::: demonstration

**Données.** Huit machines, douze convoyeurs ; la cellule X relie A2 et A3 d'un côté, B1 et B2 de l'autre.

**Raisonnement.** Démonstration directe : on dénombre les paires dont tous les plus courts trajets passent par X.

Retirer X coupe le réseau en deux morceaux, l'îlot A et l'îlot B. Tout trajet de A vers B passe donc par X, et toute la part de ces paires lui revient :

$$\frac{\sigma_{st}(X)}{\sigma_{st}} = 1$$

Le nombre de ces paires est le produit des tailles $a$ et $b$ des îlots. Une paire de machines du même îlot a un trajet plus court sans quitter son îlot : elle ne passe pas par X. Donc :

$$B(X) = a \, b$$

Avec 4 machines d'un côté et 3 de l'autre :

$$B(X) = 4 \times 3 = 12$$

Pour A2, le programme donne $B(A2) = 6{,}5$. On compare :

$$6{,}5 < 12$$

**Conclusion.** La cellule X est sur tous les trajets entre les deux îlots, $B(X) = 12$, presque deux fois plus que la machine suivante : c'est elle qu'il faut protéger en priorité.

:::

```python run
from collections import deque
from itertools import combinations

convoyeurs = [("A1", "A2"), ("A1", "A3"), ("A2", "A3"), ("A1", "A4"),
              ("A2", "A4"), ("A2", "X"), ("A3", "X"), ("X", "B1"),
              ("X", "B2"), ("B1", "B2"), ("B1", "B3"), ("B2", "B3")]


def intermediarites(liaisons):
    voisins = {}
    for a, b in liaisons:
        voisins.setdefault(a, []).append(b)
        voisins.setdefault(b, []).append(a)

    def chemins(depart):
        d, nb, file = {depart: 0}, {depart: 1}, deque([depart])
        while file:
            u = file.popleft()
            for v in voisins[u]:
                if v not in d:
                    d[v], nb[v] = d[u] + 1, 0
                    file.append(v)
                if d[v] == d[u] + 1:
                    nb[v] += nb[u]
        return d, nb

    info = {s: chemins(s) for s in voisins}
    B = {v: 0 for v in voisins}
    for s, t in combinations(voisins, 2):
        (ds, ns), (dt, nt) = info[s], info[t]
        for v in voisins:
            if v not in (s, t) and ds[v] + dt[v] == ds[t]:
                B[v] += ns[v] * nt[v] / ns[t]
    return {v: round(b, 2) for v, b in sorted(B.items())}


print("avant :", intermediarites(convoyeurs))
print("avec A3-B2 :", intermediarites(convoyeurs + [("A3", "B2")]))
```

![Exercice 6 : 1. Intermédiarité de chaque machine : X vaut 12, car les 4 × 3 = 12 trajets entre îlots passent tous par X ; A2 vaut 6,5. 2. Avec un convoyeur direct A3-B2 (violet), X tombe à environ 5,17, à égalité avec A3](img/cen-graphe-ex3.svg)

**Sur le graphe.**

- **Dessin 1.** X, en orange, porte 12 : le plus grand nombre du réseau.
- **Dessin 2.** Le convoyeur violet A3–B2 fait passer l'intermédiarité de X à environ 5,17, autant que A3.
- **Interprétation.** Doubler un passage obligé divise le risque : c'est l'autre réponse possible, à côté de la maintenance préventive de X.

## Exercice 7 — Quel convoyeur doubler ? (exercice pivot : maintenance)

**Difficulté : 5/5**

**Énoncé.** Sept postes d'une usine sont reliés par des convoyeurs : A–B, A–H, B–H, H–X, X–Y, Y–Z et Y–W. Les postes H, X et Y portent des aiguillages qui tombent parfois en panne. Quand l'un d'eux est en panne, tous les trajets qui passent par lui sont coupés jusqu'à la réparation.

![Exercice 7 : sept postes reliés par des convoyeurs A-B, A-H, B-H, H-X, X-Y, Y-Z, Y-W ; probabilité de panne par mois : H 2 %, X 5 %, Y 3 % ; degrés H 3, X 2, Y 3](img/cen-convoyeurs.svg)

Chaque mois, H tombe en panne avec la probabilité 0,02, X avec 0,05 et Y avec 0,03. Une paire de postes coupée coûte en moyenne 400 € de retards par panne. On peut doubler un seul aiguillage, pour 2 700 € ; une fois doublé, il ne coupe plus aucun trajet.

**Rappel.** Le [parcours en largeur](graphes-parcours-largeur-profondeur.md) donne les distances d'un sommet à tous les autres, et donc les plus courts chemins.

**Rappel.** L'[espérance](../fil-4-statistiques/probabilites-conditionnelles-binomiale.md) d'une variable aléatoire est la moyenne de ses valeurs pondérées par leurs probabilités.

1. Donner le degré de H, X et Y. Lequel semble le plus important ?
2. Calculer l'intermédiarité de H, X et Y. Contrôler avec la somme des intermédiarités.
3. On note $N$ le nombre de paires coupées par un aiguillage en un mois. Calculer l'espérance de $N$ pour H, X et Y.
4. Quel aiguillage doubler ? En combien de mois le doublement est-il remboursé ?

**Solution**

1. **Les degrés.** H et Y ont le degré 3, X seulement 2. Au degré, X paraît le moins important.
2. **Les intermédiarités.** Chaque paire n'a qu'un plus court chemin.

   - **H.** Il est sur les 8 trajets entre {A, B} et {X, Y, Z, W}.
   - **X.** Il sépare {A, B, H} de {Y, Z, W} : $3 \times 3 = 9$.
   - **Y.** Il est sur les trajets de {A, B, H, X} vers Z et vers W, soit 8, plus la paire {Z, W} : 9.
   - **Contrôle.** Les autres postes valent 0. Somme : 26, comme $\sum \big(d(s, t) - 1\big)$.
3. **Les espérances.** $N$ vaut $B$ avec la probabilité $p$, et 0 sinon : $E(N) = p \times B$. H : $0{,}02 \times 8 = 0{,}16$. X : $0{,}05 \times 9 = 0{,}45$. Y : $0{,}03 \times 9 = 0{,}27$.
4. **La décision.** X coupe le plus de paires en moyenne : $0{,}45 \times 400 = 180$ € par mois. Le doublement de X est remboursé en $2\,700 / 180 = 15$ mois.

::: demonstration

**Données.** Convoyeurs A–B, A–H, B–H, H–X, X–Y, Y–Z, Y–W ; pannes mensuelles $p_H = 0{,}02$, $p_X = 0{,}05$, $p_Y = 0{,}03$ ; 400 € par paire coupée ; doublement 2 700 €.

**On cherche.** L'aiguillage dont la panne coûte le plus en moyenne, et le délai de remboursement de son doublement.

**Raisonnement.** Démonstration directe : on compte les paires dont le trajet passe par chaque aiguillage ; la panne est une épreuve de Bernoulli, et l'espérance du nombre de paires coupées vaut $p \times B$.

**Étape 1, les formules.** Si un aiguillage sépare le réseau en deux groupes de $a$ et $b$ postes, il est sur toutes les paires d'un groupe à l'autre :

$$B = a \, b$$

Le nombre $N$ de paires coupées vaut $B$ avec la probabilité $p$, et 0 sinon. À $k$ euros la paire, le coût moyen $K$ par mois et le délai $J$ de remboursement d'un investissement $I$ valent :

$$E(N) = p \, B \qquad K = k \, E(N) \qquad J = \frac{I}{K}$$

**Étape 2, l'intermédiarité de X.** Retirer X sépare le réseau en {A, B, H} et {Y, Z, W}. Tout trajet d'un groupe à l'autre passe par X :

$$B(X) = 3 \times 3 = 9$$

**Étape 3, celles de H et de Y.** H est sur les trajets de A et de B vers X, Y, Z, W, soit $2 \times 4 = 8$. Y est sur les trajets de A, B, H, X vers Z et W, soit $4 \times 2 = 8$, plus {Z, W} :

$$B(H) = 8 \qquad B(Y) = 8 + 1 = 9$$

**Étape 4, le contrôle.** Les 21 paires se répartissent par distance : 7 à distance 1, 6 à distance 2, 4 à distance 3 et 4 à distance 4. La formule du cours donne :

$$\sum \big(d(s, t) - 1\big) = 7 \times 0 + 6 \times 1 + 4 \times 2 + 4 \times 3 = 26$$

On retrouve $B(H) + B(X) + B(Y) = 8 + 9 + 9 = 26$, car A, B, Z et W ne sont jamais intermédiaires.

**Étape 5, l'espérance.** Pour X, puis pour Y et H :

$$0{,}05 \times 9 = 0{,}45 \qquad 0{,}03 \times 9 = 0{,}27 \qquad 0{,}02 \times 8 = 0{,}16$$

**Étape 6, le coût et le remboursement.**

$$0{,}45 \times 400 = 180 \text{ € par mois} \qquad \frac{2\,700}{180} = 15 \text{ mois}$$

**Conclusion.** L'aiguillage X, de plus petit degré, coupe en moyenne 0,45 paire par mois, plus que Y (0,27) et H (0,16). On double donc X, et le doublement est remboursé en 15 mois.

:::

```python run
from collections import deque
from itertools import combinations

CONVEYORS = [("A", "B"), ("A", "H"), ("B", "H"), ("H", "X"), ("X", "Y"), ("Y", "Z"), ("Y", "W")]
FAILURE = {"H": 0.02, "X": 0.05, "Y": 0.03}      # probabilité de panne par mois
COST_PER_PAIR = 400                              # € par paire coupée
DOUBLING = 2700                                  # €

neighbours = {}
for a, b in CONVEYORS:
    neighbours.setdefault(a, []).append(b)
    neighbours.setdefault(b, []).append(a)


def counts(start):
    """Distances et nombres de plus courts chemins depuis un poste."""
    dist, sigma = {start: 0}, {start: 1}
    queue = deque([start])
    while queue:
        s = queue.popleft()
        for v in neighbours[s]:
            if v not in dist:
                dist[v], sigma[v] = dist[s] + 1, 0
                queue.append(v)
            if dist[v] == dist[s] + 1:
                sigma[v] += sigma[s]
    return dist, sigma

info = {s: counts(s) for s in neighbours}
betweenness = {v: 0.0 for v in neighbours}
check = 0
for s, t in combinations(sorted(neighbours), 2):
    d_st, sigma_st = info[s][0][t], info[s][1][t]
    check += d_st - 1
    for v in neighbours:
        if v not in (s, t) and info[s][0][v] + info[v][0][t] == d_st:
            betweenness[v] += info[s][1][v] * info[v][1][t] / sigma_st
print(f"somme des intermédiarités : {sum(betweenness.values()):g} ; somme des d - 1 : {check}")
expected = {v: p * betweenness[v] for v, p in FAILURE.items()}
for v, e in expected.items():
    print(f"{v} : degré {len(neighbours[v])}, B = {betweenness[v]:g}, E(N) = {e:.2f}".replace(".", ","))
best = max(expected, key=expected.get)
monthly = expected[best] * COST_PER_PAIR
print(f"à doubler : {best} ; {monthly:g} € par mois ; remboursé en {DOUBLING / monthly:g} mois")
```

![Exercice 7 : pour H, X et Y : intermédiarité 8, 9 et 9 (barres claires) ; nombre moyen de paires coupées par mois p × B : 0,16 pour H, 0,45 pour X, 0,27 pour Y (barres foncées) ; X est le poste à doubler](img/cen-convoyeurs-graphe.svg)

**Sur le graphe.**

- **Barres grises.** Les intermédiarités : X et Y à 9, H à 8, malgré le degré 2 de X.
- **Barres de couleur.** Les espérances $p \times B$ : X arrive en tête avec 0,45 paire coupée par mois.
- **Interprétation.** Le degré ne suffit pas : il faut combiner la place du poste dans le réseau et son risque de panne.

**Décision : on double l'aiguillage X, pour 2 700 € ; il évite en moyenne 180 € de retards par mois, soit un remboursement en 15 mois.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un réseau compte 5 postes. Les distances du poste A aux quatre autres sont 1, 1, 2 et 2. Calculez la proximité de A, arrondie au centième.
2. Quatre postes sont en ligne : P1–P2, P2–P3 et P3–P4. Calculez l'intermédiarité de P2.
3. Quatre pages A, B, C et D sont liées. La page A renvoie vers B, C et D. Écrivez la ligne de A dans la matrice de transition.
4. Une machine n'a que deux voisines, mais sa panne coupe l'usine en deux. Quelle mesure la signale, le degré ou l'intermédiarité ? Justifiez.
5. Cette question vient du cours sur les parcours. Pour connaître les distances d'un poste à tous les autres, fait-on un parcours en largeur ou en profondeur ?

**Solution**

1. **Environ 0,67.** On divise 4 par la somme des distances, qui vaut 6. À revoir : [Degré et proximité](#degre-et-proximite).
2. **Intermédiarité 2.** P2 est sur le trajet des paires {P1, P3} et {P1, P4}. Les paires qui contiennent P2 ne comptent pas. À revoir : [L'intermédiarité](#l-intermediarite).
3. **(0 ; 1/3 ; 1/3 ; 1/3).** Les trois liens se partagent la probabilité 1, et A ne renvoie pas vers elle-même. À revoir : [La matrice de transition et le PageRank](#la-matrice-de-transition-et-le-pagerank).
4. **L'intermédiarité.** Tous les trajets entre les deux morceaux passent par la machine. Son degré, 2, est petit et n'alerte pas. À revoir : [Tous les sommets ne se valent pas](#tous-les-sommets-ne-se-valent-pas).
5. **En largeur.** Il visite les sommets par distance croissante. À revoir : [parcours en largeur et en profondeur](graphes-parcours-largeur-profondeur.md).

## L'essentiel

- La centralité mesure l'importance d'un sommet ; il en existe plusieurs, qui ne désignent pas toujours le même sommet.
- La proximité est l'inverse de la distance moyenne aux autres sommets.
  - $\boldsymbol{C_P(v) = \dfrac{n - 1}{\sum_{w \ne v} d(v, w)}}$
- L'intermédiarité compte les plus courts trajets qui passent par le sommet.
  - $\boldsymbol{B(v) = \sum_{\{s, t\}} \dfrac{\sigma_{st}(v)}{\sigma_{st}}}$
- Le PageRank est la distribution invariante de la marche au hasard sur un graphe orienté.
  - $\boldsymbol{\pi = \pi \, P}$
- Un sommet de petit degré peut être un passage obligé : on regarde aussi son intermédiarité.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Placer un magasin au plus près de tous | plus grande proximité $C_P$ | Exemple travaillé |
| Comparer degré et proximité | $C_D = \deg(v) / (n - 1)$, $C_P$ par les distances | Exercice 1 |
| Partager une paire entre plusieurs chemins | chaque chemin compte $1 / \sigma_{st}$ | Exercice 4 |
| Trouver un passage obligé | plus grande intermédiarité $B$ | Exercice 6 |
| Contrôler un calcul d'intermédiarités | $\sum B(v) = \sum (d(s, t) - 1)$ | Les formules |
| Classer des pages ou des fiches liées | distribution invariante $\pi = \pi P$ | Exercice 3 |
| Tenir compte du saut au hasard | amortissement $d = 0{,}85$ | Exercice 5 |
| Écrire la matrice de transition | $\frac{1}{\ell_i}$ par lien sortant, somme de chaque ligne égale à 1 | Les formules |
| Réduire un risque de blocage | doubler le passage obligé | Exercice 6 |
| Choisir le poste à protéger | plus grande espérance $p \times B$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Lada Adamic, *Centrality*, cours CS224W, université Stanford, 2015 (en anglais)](https://snap.stanford.edu/class/cs224w-2015/slides/02-centrality.pdf) : preuves « Pourquoi ces deux centralités restent entre 0 et 1 », « La somme des intermédiarités ».
- [Ana Busic, *PageRank et les chaînes de Markov*, Inria Paris et ENS, cours 3, 2018](https://www.di.ens.fr/~busic/mar/cours/MAR_2018_cours3.pdf) : preuve « La marche au hasard et son équilibre ».

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Matrice de transition d'un graphe probabiliste](https://youtu.be/KRi0C_zOsHs)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Déterminer un état stable](https://youtu.be/PS756B-M0Dw)
- [P. Leleux, Les technologies graphes, leurs applications et leurs outils, partie 1 : centralités, PageRank (Smals Research, 2025)](https://www.smals.be/nl/content/les-technologies-graphes-leurs-applications-et-leurs-outils-un-tour-dhorizon-partie-1)
- [Annuaire des sites de mathématiques (cours, exercices, annales)](../parcours/ressources.md)
