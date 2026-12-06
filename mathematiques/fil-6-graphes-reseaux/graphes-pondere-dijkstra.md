---
titre: Graphes pondérés et plus court chemin : l'algorithme de Dijkstra
niveau: intermediaire
classe: Terminale
tags: [terminale, graphes, graphe pondéré, plus court chemin, Dijkstra, algorithme]
ordre: 3
resume: Quand chaque liaison a une longueur, un temps ou un coût, l'algorithme de Dijkstra trouve le trajet le moins cher en remplissant un tableau, tour après tour. Le plus court chemin n'est pas toujours le plus direct.
---

> **Fil rouge 6 (graphes & réseaux)** · **Vient de** : [chaînes, cycles et connexité](graphes-chaines-cycles-euler.md) · [algorithmique et boucles](../fil-5-algorithmique/algorithmique-boucles.md) (fil 5) · **Sert à** : [ordonnancement, PERT](graphes-ordonnancement-pert.md) (BUT), [arbres couvrants et réseaux](graphes-applications-industrielles.md) (BUT)

# Ce que la notion représente

## Des arêtes qui ont un poids

Dans les cours précédents, une arête existait ou n'existait pas. Dans un atelier, les allées n'ont pas toutes la même longueur : aller du magasin au poste A prend 3 m, au poste B 6 m. On écrit ce nombre sur l'arête : c'est son **poids**. Un graphe dont les arêtes portent un poids s'appelle un **graphe pondéré**. Le poids peut être une distance, un temps, un coût en euros ; il est toujours positif ou nul.

![1. Plan de l'atelier : magasin M, postes A, B, C, D et contrôle K, reliés par des allées de 1 à 6 m. 2. Le graphe pondéré : M-A 3, M-B 6, A-B 2, A-C 5, B-C 1, B-D 4, C-K 2, D-K 3](img/dij-pondere.svg)

La **longueur d'une chaîne** devient la somme des poids de ses arêtes. La question naturelle est : quel est le trajet le moins long de M à K ?

## Le plus court n'est pas le plus direct

Sur le dessin, l'allée M–B (6 m) semble le moyen le plus rapide d'atteindre B. Pourtant le détour M → A → B ne fait que 3 + 2 = 5 m. Essayer tous les trajets à la main devient vite impossible : il en existe des dizaines dès qu'il y a quelques postes. Il faut une **méthode** qui trouve à coup sûr le meilleur, sans tout essayer.

## La marée de certitude

L'algorithme d'Edsger Dijkstra (1959) avance comme une marée qui monte depuis le départ. Au début, on connaît un seul coût sûr : celui du départ, 0. À chaque tour, on choisit le sommet non encore visité dont le coût provisoire est **le plus petit** ; on déclare ce coût **définitif**, puis on regarde si passer par ce sommet améliore ses voisins. La zone des coûts définitifs grandit d'un sommet à chaque tour.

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

**Ce que cela représente.** Dans le dessin, S est visité avec le coût 5 et V avait le coût 8 par un autre chemin. L'arête S–V pèse 1 : passer par S coûte 6, c'est mieux. V prend le coût 6 et le prédécesseur S.

![1. S visité avec le coût 5, V au coût provisoire 8 par un ancien chemin, arête S-V de poids 1. 2. Le calcul min(8 ; 5 + 1) = 6 : V prend le coût 6 et le prédécesseur S](img/dij-maj.svg)

$$\min(8 \,;\, 5 + 1) = \min(8 \,;\, 6) = 6$$

## Pourquoi un sommet marqué est définitif

Supposons que B soit, à un tour donné, le sommet non visité le moins cher, avec le coût 5. Tout autre chemin vers B doit sortir de la zone visitée par un sommet non visité, par exemple C. Or C coûte déjà au moins 5 (sinon on l'aurait choisi à la place de B), et les poids ajoutés ensuite sont positifs ou nuls. Ce chemin coûte donc au moins autant que 5 : il ne peut pas faire mieux. On l'écrit :

$$\text{coût}(B) = \min_{V \text{ non visité}} \text{coût}(V) \ \Longrightarrow\ \text{coût}(B) \text{ est définitif}$$

**Ce que cela représente.** Le dessin montre la zone visitée (verte) avec M et A. B (5) est le moins cher des non-visités ; C vaut 8. Le chemin en pointillé qui passerait par C pour atteindre B coûte au moins 8, donc plus que 5. Cette propriété, qui reste vraie à chaque tour, s'appelle l'**invariant** de l'algorithme : c'est elle qui le rend juste.

![Zone visitée en vert contenant M (0) et A (3) ; B, le moins cher des non-visités, vaut 5 ; C vaut 8 ; un autre chemin vers B passant par C coûterait au moins 8, plus que 5](img/dij-invariant.svg)

C'est aussi pourquoi un poids **négatif** casse tout : une arête négative pourrait faire baisser un coût déjà déclaré définitif (exercice 2).

## Remonter les prédécesseurs

À la fin, chaque sommet $V$ a un prédécesseur $p(V)$. Le plus court chemin du départ $M$ à $V$ se lit **à l'envers** :

$$V \leftarrow p(V) \leftarrow p\big(p(V)\big) \leftarrow \cdots \leftarrow M$$

**Ce que cela représente.** Chaque sommet ne garde que l'arête qui le relie à son prédécesseur. Ces arêtes forment un **arbre** (un graphe connexe sans cycle) qui part de M : l'arbre des plus courts chemins. Dans l'exemple, les arêtes M–B, A–C et D–K ne servent à aucun plus court chemin.

![Arbre des plus courts chemins depuis M en orange : M-A, A-B, B-C, B-D, C-K ; coûts définitifs M 0, A 3, B 5, C 6, D 9, K 8 ; les arêtes M-B, A-C, D-K restent grises](img/dij-arbre.svg)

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

**Acheminer un lot du magasin au contrôle.** Dans l'atelier du dessin, les allées mesurent (en m) : M–A = 3, M–B = 6, A–B = 2, A–C = 5, B–C = 1, B–D = 4, C–K = 2, D–K = 3. Quel est le plus court trajet de M à K ?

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
poids = {("M","A"):3, ("M","B"):6, ("A","B"):2, ("A","C"):5,
         ("B","C"):1, ("B","D"):4, ("C","K"):2, ("D","K"):3}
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

**Sur le graphe.** Les nombres verts sont les coûts de la dernière ligne du tableau. Le chemin orange suit les prédécesseurs de l'étape 3, et la somme des poids orange, 3 + 2 + 1 + 2, redonne 8. L'allée M–B (6) reste grise : elle semblait directe, mais le détour par A amène en B pour 5. C'est la leçon de l'exemple : le plus court n'est pas le plus direct.

# Pièges classiques

> **Piège classique** : marquer les sommets dans l'ordre du dessin au lieu du plus petit coût. Si l'on marque M, puis A, puis C (parce qu'il est « sur la route »), C reste à 8 et K à 10 : on rate le passage par B qui donne 8. Le prochain sommet marqué est **toujours** le plus petit coût non visité, lu dans le tableau.

> **Piège n°2** : ne pas mettre à jour un voisin qui a déjà un coût. Au tour 2, B a déjà le coût 6 ; si l'on oublie de le comparer à 3 + 2 = 5, toute la suite est fausse (C à 7 au lieu de 6, K à 9 au lieu de 8). À chaque tour, on examine **tous** les voisins non visités, même ceux qui ont déjà un nombre.

> **Piège n°3** : appliquer Dijkstra avec des poids négatifs. Un sommet déclaré définitif pourrait encore baisser, et l'algorithme le rate (exercice 2). Dans un atelier, un temps ou une distance n'est jamais négatif ; mais un coût avec une remise ou une prime peut l'être, et il faut alors un autre algorithme (Bellman-Ford).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire tous les chemins dans le tableau final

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

![Le graphe de l'atelier : chemin vers D en bleu (M-A-B-D, 9 m) ; chemin vers K : tronc commun M-A-B puis B-C-K en orange (8 m)](img/dij-graphe-ex1.svg)

**Sur le graphe.** Le chemin bleu M → A → B → D additionne 3 + 2 + 4 = 9, le coût écrit à côté de D. Vers K, on suit le même tronc M → A → B, puis les arêtes orange B → C → K : 5 + 1 + 2 = 8. Les deux chemins se séparent en B, comme le montrent les prédécesseurs (C et D ont tous deux B pour prédécesseur).

## Exercice 2 — Quand un poids est négatif

Un graphe **orienté** (chaque arête a un sens) a trois liaisons : S → A de coût 2, S → B de coût 3 et B → A de coût −2 (une remise accordée si l'on passe par B).

1. Appliquer Dijkstra depuis S. Quel coût trouve-t-on pour A ?
2. Quel est le vrai plus court chemin de S à A ? Pourquoi Dijkstra se trompe-t-il ?

**Solution**

1. Tour 1 : on marque S (0) ; A = 2, B = 3. Tour 2 : A (2) est le plus petit, on le marque : son coût 2 est déclaré définitif. Tour 3 : on marque B (3). Son voisin A est déjà marqué : on ne le met plus à jour. Dijkstra annonce A = 2.

2. Le chemin S → B → A coûte :

   $$3 + (-2) = 1$$

   C'est moins que 2 : Dijkstra s'est trompé. L'invariant supposait qu'un chemin passant par B (coût 3) coûte au moins 3 ; avec un poids négatif après B, ce n'est plus vrai.

![Graphe orienté S vers A (2), S vers B (3), B vers A (−2). 1. Dijkstra marque A au coût 2 au deuxième tour et ne le corrige plus. 2. Le vrai plus court chemin S, B, A coûte 3 − 2 = 1](img/dij-graphe-ex2.svg)

**Sur le graphe.** Dans le dessin 1, l'arête orange S → A est le chemin retenu par Dijkstra, avec le coût 2. Dans le dessin 2, le chemin S → B → A en orange puis rouge coûte 3 − 2 = 1. L'arête rouge négative fait baisser un coût que l'algorithme croyait définitif : c'est le cas que le piège n°3 annonce.

## Exercice 3 — Le trajet le plus rapide d'une fraiseuse (exercice pivot : usinage)

Une fraiseuse à commande numérique doit aller de l'origine O au point de contrôle P sans toucher les brides. Les trajets possibles et leurs durées (en secondes) sont : O–A = 4, O–B = 2, B–A = 1, A–P = 3, B–P = 7, A–C = 2 et C–P = 2.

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

   Au tour 2, on marque B (2) : A s'améliore, car $\min(4 \,;\, 2 + 1) = 3$, et P = 2 + 7 = 9. Au tour 3, on marque A (3) : P s'améliore, car $\min(9 \,;\, 3 + 3) = 6$, et C = 3 + 2 = 5. Au tour 4, on marque C (5) : passer par C donnerait 5 + 2 = 7 pour P, moins bien que 6.

2. On remonte depuis P : P vient de A, A de B, B de O. Le trajet est O → B → A → P :

   $$2 + 1 + 3 = 6 \text{ s} \quad ✓$$

3. Non. Le trajet direct O → A (4 s) est battu par O → B → A (3 s). Le passage par C donne O → B → A → C → P = 2 + 1 + 2 + 2 = 7 s, une seconde de plus. Sur une série de 500 pièces, choisir le bon trajet fait gagner au moins 500 s par rapport au passage par C.

![Graphe des trajets avec les coûts définitifs O 0, B 2, A 3, C 5, P 6 ; le trajet le plus rapide O, B, A, P en orange, 2 + 1 + 3 = 6 s](img/dij-graphe-ex3.svg)

**Sur le graphe.** Les coûts verts sont ceux de la dernière ligne du tableau. Le trajet orange O → B → A → P additionne 2 + 1 + 3 = 6, le coût de P. Les arêtes grises sont des trajets possibles mais plus lents : O–A, que l'on croirait direct, et le détour A → C → P qui ajoute une seconde. Le dessin confirme la réponse à la question 3.

# Ce qu'il faut retenir

- Un graphe pondéré porte un poids positif sur chaque arête ; la longueur d'une chaîne est la somme des poids.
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
| Reconstruire le chemin | remonter les prédécesseurs | Exercice 1 |
| Obtenir tous les trajets d'un départ | un seul tableau complet | Exercice 1 |
| Savoir si Dijkstra s'applique | poids tous positifs ou nuls | Exercice 2 |

# Ressources et liens

- [Vidéos : algorithme de Dijkstra pas à pas, tableau (YouTube)](https://www.youtube.com/results?search_query=algorithme+de+dijkstra+tableau+pas+%C3%A0+pas)
- [Vidéos : graphe pondéré et plus court chemin, terminale (YouTube)](https://www.youtube.com/results?search_query=graphe+pond%C3%A9r%C3%A9+plus+court+chemin+terminale)
- [Vidéos : pourquoi Dijkstra échoue avec des poids négatifs (YouTube)](https://www.youtube.com/results?search_query=dijkstra+poids+n%C3%A9gatifs+bellman+ford)
- [Maths-cours, algorithme de Dijkstra étape par étape](https://www.maths-cours.fr/methode/algorithme-de-dijkstra-etape-par-etape/)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
