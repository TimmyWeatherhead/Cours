---
id: Timmy-MAT-GRA-GCEN-001
titre: Mesurer l'importance d'un sommet : centralités et PageRank
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, maths expertes, graphes, centralité, intermédiarité, proximité, PageRank, chaîne de Markov]
ordre: 5
resume: Quel poste placer au centre, quelle machine protéger en priorité, quelle fiche technique afficher en premier ? Trois mesures de centralité et l'idée du PageRank répondent avec des distances et une matrice.
---

> **Fil rouge 6 (graphes & réseaux)** · **Vient de** : [parcours en largeur et en profondeur](graphes-parcours-largeur-profondeur.md) · [plus court chemin, Dijkstra](graphes-pondere-dijkstra.md) · **Sert à** : [arbres couvrants et réseaux](graphes-applications-industrielles.md) (BUT), [bases de données orientées graphe](../../informatique/bases-de-donnees/bases-orientees-graphe.md) (informatique)

> **Programme officiel** · Programme de mathématiques expertes de terminale générale (BO spécial n° 8 du 25 juillet 2019) · graphes et matrices : graphe orienté pondéré, chaîne de Markov, matrice de transition, distribution invariante · les mesures de centralité n'y figurent pas : elles sont données en approfondissement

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

En comptant toutes les paires de postes, E est le plus souvent traversé (score ≈ 5,83), juste devant C (5,5). En Terminale (maths expertes), le nombre de voisins s'appellera le **degré** et le passage obligé l'**intermédiarité**.
:::

::: niveau Première
Mesurer cette importance s'appelle la **centralité**. Il n'y a pas une seule mesure, car « important » peut vouloir dire trois choses :

- **Nombre de voisins.** B, C et E sont reliés directement à 3 postes ; K à un seul.
- **Proximité.** La distance de deux postes est le plus petit nombre d'allées qui les relie. Les distances de C aux 6 autres postes sont 1, 1, 1, 2, 2 et 2 ; leur somme vaut 9.
- **Passage obligé.** On compte les trajets les plus courts entre deux autres postes qui passent par le poste. Les 5 trajets de K vers M, A, B, C et D passent tous par E.

La distance moyenne de C aux autres postes est la plus petite de l'atelier : C est le plus proche de tous.

$$\bar{d} = \frac{9}{6} = 1{,}5$$

Avec toutes les paires, E obtient un score de passage ≈ 5,83, juste devant C (5,5). En Terminale (maths expertes), le nombre de voisins s'appelle le **degré** et le passage obligé l'**intermédiarité**.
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

Exemple avec les trois fiches de l'exercice 2 : F1 renvoie vers F2 et F3, F2 vers F3, F3 vers F1. Un lecteur sur F1 choisit F2 ou F3 avec la même chance : la probabilité d'aller sur F2 sachant qu'il est sur F1 vaut $P_{F1}(F2) = \frac{1}{2}$. Sur F2 ou F3, il suit l'unique lien.

Imaginons 1 000 lecteurs : 400 sur F1, 200 sur F2 et 400 sur F3. Chacun clique une fois :

- **Vers F1.** Les 400 lecteurs de F3 arrivent : 400 lecteurs.
- **Vers F2.** La moitié des 400 lecteurs de F1 arrive : 200 lecteurs.
- **Vers F3.** L'autre moitié de F1 et les 200 lecteurs de F2 arrivent : $200 + 200 = 400$ lecteurs.

La répartition 400 ; 200 ; 400 ne change pas d'un clic à l'autre : les parts 0,4 ; 0,2 ; 0,4 sont le PageRank des trois fiches. F2, qui ne reçoit que la moitié des lecteurs de F1, est deux fois moins lue.

En Terminale, dans l'option mathématiques expertes, on rangera ces probabilités dans un tableau de nombres, une **matrice**. La répartition qui ne bouge plus s'appellera la **distribution invariante**.
:::

::: niveau Première
Les moteurs de recherche ont rendu célèbre une quatrième mesure, pour des pages reliées par des liens à sens unique. Un lecteur arrive sur une page, puis clique au hasard sur un des liens de cette page, et ainsi de suite. Au bout d'un long moment, la part du temps passée sur chaque page est son **PageRank**.

Exemple avec les trois fiches de l'exercice 2 : F1 renvoie vers F2 et F3, F2 vers F3, F3 vers F1. Chaque clic est une épreuve, décrite par un arbre pondéré : $P_{F1}(F2) = P_{F1}(F3) = \frac{1}{2}$, $P_{F2}(F3) = 1$ et $P_{F3}(F1) = 1$.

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

**Raisonnement.** Démonstration directe : on compte de deux façons les sommets intermédiaires.

Un plus court chemin de longueur $d(s, t)$ passe par $d(s, t) + 1$ sommets. Sans ses deux bouts, il compte :

$$d(s, t) + 1 - 2 = d(s, t) - 1 \text{ sommets intermédiaires}$$

Chaque chemin de la paire pèse $\dfrac{1}{\sigma_{st}}$ dans la formule de $B$. Ensemble, les $\sigma_{st}$ chemins apportent :

$$\sigma_{st} \times \frac{1}{\sigma_{st}} \times \big(d(s, t) - 1\big) = d(s, t) - 1$$

On additionne sur toutes les paires. Le même total, rangé sommet par sommet, est la somme des intermédiarités :

$$\sum_{v} B(v) = \sum_{\{s, t\}} \big(d(s, t) - 1\big)$$

**Conclusion.** La somme des intermédiarités de tous les sommets est égale à la somme, sur toutes les paires, de leur distance moins 1 : c'est un contrôle rapide d'un calcul à la main.

:::

## La matrice de transition et le PageRank

Dans un graphe orienté, le lecteur sur la page $i$ suit au hasard un de ses $\ell_i$ liens sortants. La **matrice de transition** $P$ a pour coefficient :

$$p_{ij} = \frac{1}{\ell_i} \text{ si la page } i \text{ renvoie vers } j, \quad p_{ij} = 0 \text{ sinon}$$

La ligne $\pi_n$ donne la probabilité d'être sur chaque page à l'étape $n$. Une étape de plus revient à multiplier par $P$, comme dans le cours de [maths expertes](graphes-chaines-cycles-euler.md) sur les puissances de matrices :

$$\pi_{n+1} = \pi_n \, P$$

Le PageRank est la **distribution invariante** : la ligne $\pi$ dont les coefficients ont pour somme 1 et qui vérifie :

$$\pi = \pi \, P$$

Les moteurs ajoutent un **facteur d'amortissement** $d$, souvent $0{,}85$. À chaque étape, le lecteur suit un lien avec la probabilité $d$, ou saute sur une page quelconque :

$$\pi = \frac{1 - d}{n} + d \, \pi \, P$$

![1. Trois fiches techniques liées : F1 renvoie vers F2 et F3 (probabilité 1/2 chacune), F2 vers F3 (1), F3 vers F1 (1). 2. Part du temps passé par le lecteur au hasard sur chaque fiche : F1 0,4 ; F2 0,2 ; F3 0,4](img/cen-marcheur.svg)

**Sur le schéma.**

- **Dessin 1.** F1 a deux liens sortants : chacun a la probabilité $\frac{1}{2}$. F2 et F3 n'en ont qu'un : probabilité 1.
- **Dessin 2.** Les parts de temps 0,4 ; 0,2 ; 0,4, calculées à l'exercice 2.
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

> **Piège classique** : croire qu'un sommet de petit degré est sans importance. Dans l'exercice 3, la cellule X n'a pas plus de voisins que la machine A2, mais tous les trajets entre les deux îlots passent par elle.

> **Piège n°2** : compter deux fois une paire dans l'intermédiarité. La paire $\{s, t\}$ et la paire $\{t, s\}$ sont la même : on compte chaque paire une seule fois, sans le sommet $v$ lui-même.

> **Piège n°3** : oublier qu'une ligne de la matrice de transition a pour somme 1. Une page avec trois liens donne $\frac{1}{3}$ à chacun, pas 1 : sinon le lecteur au hasard « se multiplie » à chaque clic.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le poste du milieu d'une ligne

Cinq postes sont en ligne : P1–P2, P2–P3, P3–P4 et P4–P5.

1. Calculer l'intermédiarité de chaque poste.
2. On ajoute une liaison directe P2–P4. Que devient l'intermédiarité de P3 ?

**Solution**

1. Chaque paire n'a qu'un trajet. P3 est sur le trajet des paires {P1, P4}, {P1, P5}, {P2, P4} et {P2, P5} : $B(P3) = 4$. P2 est sur le trajet de {P1, P3}, {P1, P4} et {P1, P5} : $B(P2) = 3$. Par symétrie, $B(P4) = 3$. Les bouts P1 et P5 ne sont sur aucun trajet : $B = 0$.

2. Avec P2–P4, le trajet de P2 à P4 prend la liaison directe. Plus aucun plus court trajet ne passe par P3 : $B(P3) = 0$. P2 et P4 gardent 3.

::: demonstration

**Données.** Cinq postes en ligne ; puis la liaison P2–P4 en plus.

**Raisonnement.** Démonstration directe : on compte les paires, puis on contrôle avec la somme des intermédiarités.

Les intermédiarités de la ligne s'additionnent :

$$0 + 3 + 4 + 3 + 0 = 10$$

Sur la ligne, 4 paires sont à distance 1, 3 à distance 2, 2 à distance 3 et 1 à distance 4. La somme des distances moins 1 vaut :

$$4 \times 0 + 3 \times 1 + 2 \times 2 + 1 \times 3 = 10 \quad ✓$$

Avec la liaison P2–P4, le trajet de P2 à P4 a pour longueur 1 au lieu de 2. Aucun sommet n'est entre P2 et P4 :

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

![Exercice 1 : 1. Cinq postes en ligne P1 à P5 : intermédiarités 0, 3, 4, 3, 0 ; P3 est au milieu de 4 trajets. 2. Avec la liaison directe P2-P4 (violet) : P3 tombe à 0, P2 et P4 gardent 3](img/cen-graphe-ex1.svg)

**Sur le graphe.**

- **Dessin 1.** P3, en orange, a la plus grande intermédiarité : $B = 4$.
- **Dessin 2.** La liaison violette contourne P3 : $B(P3) = 0$.
- **Interprétation.** Un raccourci retire son rôle de passage au poste qu'il contourne.

## Exercice 2 — Classer trois fiches techniques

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

**Raisonnement.** Démonstration directe : on écrit le système, on exprime $b$ et $c$ en fonction de $a$, puis on utilise la somme.

La première colonne de $P$ donne la première coordonnée de $\pi P$ :

$$a = 0 \times a + 0 \times b + 1 \times c = c$$

La deuxième colonne donne :

$$b = \frac{1}{2} \, a$$

La somme des coordonnées vaut 1. On remplace $b$ et $c$ :

$$a + \frac{1}{2} \, a + a = 1$$

On regroupe les termes en $a$ :

$$\frac{5}{2} \, a = 1$$

On divise par $\frac{5}{2}$ :

$$a = \frac{2}{5} = 0{,}4$$

On en déduit $c = a = 0{,}4$ et $b = 0{,}2$. On vérifie la troisième colonne :

$$\frac{1}{2} \times 0{,}4 + 1 \times 0{,}2 = 0{,}4 = c \quad ✓$$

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

![Exercice 2 : parts de F1 (bleu), F2 (violet) et F3 (orange) de l'étape 0 à l'étape 8 en partant de 1/3 partout ; elles oscillent puis se rapprochent de 0,4 ; 0,2 ; 0,4 (pointillés)](img/cen-graphe-ex2.svg)

**Sur le graphe.**

- **Étape 0.** Les trois courbes partent de $\frac{1}{3}$.
- **Courbes bleue et orange.** F1 et F3 s'échangent la première place, puis se resserrent autour de 0,4.
- **Courbe violette.** F2 oscille autour de 0,2.
- **Interprétation.** Les oscillations s'amortissent : la suite $(\pi_n)$ se rapproche de la distribution invariante.

## Exercice 3 — La cellule de transfert à protéger (exercice pivot : maintenance)

Une usine a deux îlots. L'îlot d'usinage compte quatre machines, A1 à A4, et l'îlot d'assemblage trois, B1 à B3. Une cellule de transfert X, avec un robot, passe les pièces de l'un à l'autre.

![Plan de l'usine de l'exercice 3 : îlot A d'usinage (A1 à A4), îlot B d'assemblage (B1 à B3) ; entre les deux, la cellule de transfert X, reliée à A2, A3, B1 et B2 par des convoyeurs](img/cen-usine.svg)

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

Le nombre de ces paires est le produit des tailles des îlots :

$$N_{\text{paires}} = 4 \times 3 = 12$$

Une paire de machines du même îlot a un trajet plus court sans quitter son îlot : elle ne passe pas par X. Donc :

$$B(X) = 12$$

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

![Exercice 3 : 1. Intermédiarité de chaque machine : X vaut 12, car les 4 × 3 = 12 trajets entre îlots passent tous par X ; A2 vaut 6,5. 2. Avec un convoyeur direct A3-B2 (violet), X tombe à environ 5,17, à égalité avec A3](img/cen-graphe-ex3.svg)

**Sur le graphe.**

- **Dessin 1.** X, en orange, porte 12 : le plus grand nombre du réseau.
- **Dessin 2.** Le convoyeur violet A3–B2 fait passer l'intermédiarité de X à environ 5,17, autant que A3.
- **Interprétation.** Doubler un passage obligé divise le risque : c'est l'autre réponse possible, à côté de la maintenance préventive de X.

# Ce qu'il faut retenir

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
| Trouver un passage obligé | plus grande intermédiarité $B$ | Exercice 3 |
| Contrôler un calcul d'intermédiarités | $\sum B(v) = \sum (d(s, t) - 1)$ | Les formules |
| Classer des pages ou des fiches liées | distribution invariante $\pi = \pi P$ | Exercice 2 |
| Écrire la matrice de transition | $\frac{1}{\ell_i}$ par lien sortant, somme de chaque ligne égale à 1 | Les formules |
| Réduire un risque de blocage | doubler le passage obligé | Exercice 3 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Matrice de transition d'un graphe probabiliste](https://youtu.be/KRi0C_zOsHs)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Déterminer un état stable](https://youtu.be/PS756B-M0Dw)
- [Vidéos : chaînes de Markov et distribution invariante, maths expertes (YouTube)](https://www.youtube.com/results?search_query=cha%C3%AEne+de+Markov+distribution+invariante+maths+expertes)
- [Vidéos : l'algorithme PageRank expliqué (YouTube)](https://www.youtube.com/results?search_query=algorithme+PageRank+expliqu%C3%A9)
- [Vidéos : centralité d'un réseau, degré, proximité, intermédiarité (YouTube)](https://www.youtube.com/results?search_query=centralit%C3%A9+interm%C3%A9diarit%C3%A9+proximit%C3%A9+graphe)
- [P. Leleux, Les technologies graphes, leurs applications et leurs outils, partie 1 : centralités, PageRank (Smals Research, 2025)](https://www.smals.be/nl/content/les-technologies-graphes-leurs-applications-et-leurs-outils-un-tour-dhorizon-partie-1)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
