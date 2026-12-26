---
id: Timmy-IND-FLQ-ORDO-002
titre: Ordonnancer un atelier, choisir quelle commande passe d'abord
niveau: avance
classe: BAC+3
filiere: [BUT]
tags: [but-gmp, ordonnancement, règle de priorité, johnson, goulot, kanban, retard]
metiers: [Approvisionnement et logistique, Méthodes, Réglage machine]
ordre: 2
resume: Cinq commandes attendent devant le même four, et chaque client pense être le premier. L'ordre choisi ne change pas le travail total, mais il change qui attend et combien de temps. Ce cours compare les règles de priorité, montre laquelle réduit l'attente, laquelle réduit le pire retard, puis traite le cas de deux machines à la suite.
---

> **Fil rouge 4 (flux et qualité en production)** · **Vient de** : [prévoir la demande](prevision-demande.md), [calcul des besoins (MRP)](../../mathematiques/fil-6-graphes-reseaux/calcul-besoins-mrp.md), [technique d'évaluation et d'examen de programmes (PERT) et chemin critique](../../mathematiques/fil-6-graphes-reseaux/graphes-ordonnancement-pert.md) (fil 6 de mathématiques) · **Sert à** : [calculer la capacité d'une ligne](../fil-3-acquisition-et-integration/calculer-capacite-ligne.md), [Lean](../../management-de-projet/fil-3-qualite-lean/lean.md) (management de projet)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · 2e année, ressources R3.08 et R4.07 « Organisation et pilotage industriel », mot clé « Ordonnancement » ; situation professionnelle « gérer une ligne de production (planification et ordonnancement) »

**À la fin de ce cours, vous saurez :**

- dire si un poste peut absorber son carnet de commandes (exercice 1) ;
- choisir une règle de priorité selon le but (exercices 2 et 3) ;
- ordonner des pièces qui passent sur deux machines (exercice 4) ;
- limiter les en-cours et tirer le meilleur du goulot (exercices 5 et 6) ;
- démontrer qu'une règle est la meilleure possible (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les outils](#les-regles-et-les-outils), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

**À savoir.** L'entreprise et les valeurs des exemples sont inventées. Les échéances sont comptées en heures de travail à partir de maintenant.

# Ce que la notion représente

## Un article derrière un caddie plein

Vous attendez à la caisse avec une baguette. Devant vous, un caddie déborde : dix minutes. Si la personne vous laisse passer, elle attend une minute de plus, et vous en gagnez dix.

La caissière travaille autant dans les deux cas. L'attente totale, elle, a fondu.

Un atelier vit la même scène. **Ordonnancer**, c'est décider quelle commande passe, sur quelle machine, et quand.

::: facile
Plusieurs commandes attendent la même machine.
On choisit qui passe d'abord.
Le travail reste le même.
L'attente change beaucoup.
:::

## Planifier, puis ordonnancer

Le [calcul des besoins](../../mathematiques/fil-6-graphes-reseaux/calcul-besoins-mrp.md) dit : « il faut 60 châssis pour vendredi ». Il ne regarde pas si le four est libre. L'ordonnancement prend le relais.

- Il compare le travail demandé aux heures disponibles.
- Il range les commandes devant chaque machine.
- Il recommence quand une machine tombe en panne ou quand un client appelle.

::: facile
Le plan donne un nombre et une date.
L'ordonnancement dit dans quel ordre.
On le refait souvent.
:::

## À chaque but, sa règle

![Quatre règles de priorité et ce que chacune favorise](img/ordo-regles.svg)

**Sur le schéma.**

- **Premier arrivé.** Tout le monde comprend, personne ne râle. Les délais n'y sont pas regardés.
- **Plus court d'abord.** Les commandes sortent vite en moyenne. Une grosse commande peut attendre longtemps.
- **Échéance la plus proche.** Le pire retard est le plus petit possible.
- **Ratio critique.** On regarde le temps qui reste, comparé au travail qui reste.
- **Interprétation.** Aucune règle ne gagne partout. On choisit d'abord ce que l'on veut améliorer.

::: facile
On choisit d'abord le but.
Pour sortir vite : le plus court d'abord.
Pour livrer à l'heure : la date la plus proche d'abord.
:::

## Le vocabulaire

| Mot | Ce qu'il veut dire | Exemple |
|---|---|---|
| Charge | les heures de travail demandées | 44 h de commandes |
| Capacité | les heures disponibles | 40 h dans la semaine |
| Goulot | la machine qui limite toute la ligne | le four |
| En-cours | les pièces commencées et pas finies | 300 châssis devant le four |
| Retard | la fin moins l'échéance, ou zéro si l'on est à l'heure | 4 h |

::: facile
Charge : le travail à faire.
Capacité : le temps que l'on a.
Goulot : la machine qui freine toutes les autres.
:::

# Les règles et les outils

## Vérifier la charge avant de ranger

Le **taux de charge** est le rapport de la charge à la capacité. Avec 44 h de commandes et 40 h de four, il vaut $44/40 = 110$ %. Aucun ordre ne fera entrer 44 h dans 40.

Au-dessus de 100 %, trois solutions seulement : ajouter des heures, sous-traiter, ou négocier une date. On le dit au client avant, et non après.

## La durée moyenne d'attente

Une commande **sort** quand son travail est fini. Pour $n$ commandes de durées $d_1, d_2, \dots, d_n$, prises dans cet ordre, la date moyenne de sortie vaut :

$$\overline{C} = \frac{n\,d_1 + (n - 1)\,d_2 + \dots + 1\,d_n}{n}$$

La première durée est comptée $n$ fois : tout le monde l'attend. Il faut donc la prendre la plus petite possible.

::: demonstration La règle du plus court d'abord

**Données.** Des commandes prêtes au même moment, une seule machine, et un ordre où une commande longue, de durée $a$, passe juste avant une plus courte, de durée $b < a$.

**On cherche.** L'effet d'un échange de ces deux commandes sur la somme des dates de sortie.

**Raisonnement.** Démonstration directe : on compare les deux ordres. Les autres commandes ne bougent pas, car $a + b$ ne change pas.

:::: calcul Comparer avant et après l'échange
- [3] On note $s$ la date où la machine commence la première des deux. Avant l'échange, les sorties sont $s + a$ et $s + a + b$.
- [3] Après l'échange, les sorties sont $s + b$ et $s + a + b$.
- [4] La somme des sorties varie de $(s + b) - (s + a)$.
- [1] On trouve une baisse :

  $$b - a < 0$$

::::

**Conclusion.** Chaque échange fait gagner $a - b$ heures. On échange jusqu'à ce que les durées soient rangées de la plus courte à la plus longue. Aucun ordre ne donne alors une moyenne plus petite.

**Source.** [Université de Princeton, algorithmes gloutons et ordonnancement (PDF)](https://www.cs.princeton.edu/~wayne/kleinberg-tardos/pdf/04GreedyAlgorithmsI.pdf)

:::

Le même procédé d'échange montre que ranger par **échéance** donne le plus petit retard maximal. La source ci-dessus en donne la preuve.

## Le ratio critique

Il compare le temps qui reste avant l'échéance au travail qui reste à faire :

- **au-dessus de 1** : il y a de la marge ;
- **égal à 1** : il faut commencer tout de suite ;
- **en dessous de 1** : la commande sera en retard, quoi que l'on fasse.

On recalcule ce ratio à chaque décision, car le temps passe pour tout le monde.

## Deux machines à la suite : la règle de Johnson

Chaque pièce est découpée, puis pliée. Pour finir le plus tôt possible :

1. On cherche la plus petite durée du tableau.
2. Si elle concerne la **première** machine, la pièce passe le plus tôt possible.
3. Si elle concerne la **seconde**, la pièce passe le plus tard possible.
4. On raye la pièce et on recommence.

L'idée est simple. Au début, on nourrit vite la seconde machine. À la fin, on évite de la laisser seule avec un gros travail.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Prévoir<br/>la demande<br/>(BAC+3)"] --> B["Calcul<br/>des besoins (MRP)<br/>(BAC+2)"]
    B --> C["Ordonnancer<br/>un atelier<br/>(BAC+3)"]
    C --> D["Coût rendu<br/>et transport<br/>(BAC+3)"]
    E["Capacité<br/>d'une ligne<br/>(BAC+3)"] --> C
```

Le cours [PERT](../../mathematiques/fil-6-graphes-reseaux/graphes-ordonnancement-pert.md) range les tâches d'**un** projet, liées entre elles. Ici, les commandes sont indépendantes et se disputent la même machine.

# Exemple travaillé

**Une semaine devant le four.** Cinq commandes attendent. Le four tourne 40 h par semaine.

| Commande | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| Durée | 8 h | 12 h | 6 h | 10 h | 8 h |
| Échéance | 16 h | 40 h | 24 h | 32 h | 28 h |

**Étape 1, la charge.** $8 + 12 + 6 + 10 + 8 = 44$ h pour 40 h : 110 %. Une commande au moins finira la semaine suivante.

**Étape 2, trois ordres.**

| Règle | Ordre | Sortie moyenne | Pire retard | Commandes en retard |
|---|---|---|---|---|
| Premier arrivé | R1, R2, R3, R4, R5 | 26,8 h | 16 h | 3 |
| Plus court d'abord | R3, R1, R5, R4, R2 | 23,6 h | 4 h | 1 |
| Échéance d'abord | R1, R3, R5, R4, R2 | 24,0 h | 4 h | 1 |

**Étape 3, lire le résultat.** Le travail total reste de 44 h. Pourtant, le premier ordre fait trois mécontents, et les deux autres un seul.

**Étape 4, décider.** On prend l'ordre des échéances : R1, la plus pressée, sort avec 8 h d'avance au lieu de 2. On appelle le client de R2 dès lundi : quatre heures de retard annoncées se négocient, ou justifient une demi-journée supplémentaire.

![Planning du four selon deux ordres ; premier arrivé donne trois retards, échéance d'abord un seul](img/ordo-four.svg)

**Sur le schéma.**

- **Barres bleues.** Les commandes livrées à l'heure.
- **Barres rouges.** Les commandes en retard.
- **Interprétation.** Les deux lignes ont la même longueur. Seul l'ordre change.

```python run
ORDERS = {"R1": (8, 16), "R2": (12, 40), "R3": (6, 24),
          "R4": (10, 32), "R5": (8, 28)}


def evaluate(sequence):
    clock, ends, delays = 0, [], []
    for name in sequence:
        duration, due = ORDERS[name]
        clock += duration
        ends.append(clock)
        delays.append(max(0, clock - due))
    late = sum(delay > 0 for delay in delays)
    return sum(ends) / len(ends), max(delays), late


RULES = {"premier arrivé": lambda name: 0,
         "plus court": lambda name: ORDERS[name][0],
         "échéance": lambda name: ORDERS[name][1]}
for rule, key in RULES.items():
    sequence = sorted(ORDERS, key=key)
    mean, worst, late = evaluate(sequence)
    print(f"{rule} : {' '.join(sequence)} |",
          f"moyenne {mean:.1f} h |".replace(".", ","),
          f"pire retard {worst} h | {late} en retard")
```

# Pièges classiques

> **Piège classique** : ordonnancer un poste surchargé. **Copie fautive :** « Avec la bonne règle, les 44 h tiendront. » **Diagnostic :** la charge dépasse la capacité. **Correction :** ajouter des heures ou déplacer une date, puis ranger.

> **Piège n°2** : servir celui qui crie le plus fort. **Copie fautive :** « Il a téléphoné trois fois, je le passe devant. » **Diagnostic :** chaque passe-droit retarde toutes les autres commandes. **Correction :** une règle écrite, et une personne qui décide des exceptions.

> **Piège n°3** : appliquer le plus court d'abord sans surveillance. **Copie fautive :** « La grosse commande passera quand il n'y en aura plus de petites. » **Diagnostic :** il en arrive tous les jours. **Correction :** fixer une attente maximale.

> **Piège n°4** : faire tourner toutes les machines à fond. **Copie fautive :** « La découpe a produit deux fois plus, bravo. » **Diagnostic :** le four n'avale pas plus. Les pièces s'empilent devant lui. **Correction :** la découpe suit le rythme du goulot.

> **Piège n°5** : oublier les réglages entre deux séries. **Copie fautive :** « Rouge, blanc, rouge, blanc : c'est l'ordre des échéances. » **Diagnostic :** chaque changement de couleur arrête la cabine 40 min. **Correction :** compter le réglage dans la durée, et regrouper quand les échéances le permettent.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Ça rentre, ou pas ?

**Difficulté : 1/5**

**Énoncé.** Une cabine de peinture tourne 35 h par semaine. Le carnet contient 28 h de peinture et 18 changements de couleur de 40 min.

1. Quelle est la charge totale ? Quel est le taux ?
2. On regroupe les commandes : il reste 9 changements. Que devient le taux ?

**Solution**

1. **40 h, soit 114 %.** $18 \times 40 = 720$ min, donc 12 h de réglage. Sans les compter, on aurait annoncé 80 %.
2. **97 %.** $28 + 6 = 34$ h pour 35 h. Cela rentre, sans marge pour une panne.

## Exercice 2 — Deux règles, deux gagnants

**Difficulté : 2/5**

**Énoncé.** Quatre commandes : A (5 h, échéance 6 h), B (2 h, échéance 12 h), C (4 h, échéance 10 h), D (3 h, échéance 8 h).

1. Donnez l'ordre du plus court d'abord, la sortie moyenne et le pire retard.
2. Même question avec les échéances.
3. Laquelle choisir si chaque client paie une pénalité au-delà de 3 h de retard ?

**Solution**

1. **B, D, C, A : 7,5 h en moyenne, et 8 h de retard pour A.** Les sorties sont 2, 5, 9 et 14 h.
2. **A, D, C, B : 9,75 h en moyenne, et 2 h au pire.** Les sorties sont 5, 8, 12 et 14 h ; C et B ont 2 h de retard.
3. **Les échéances.** Aucun retard ne dépasse 3 h, donc aucune pénalité. La moyenne est moins bonne, et ce n'était pas le but.

## Exercice 3 — Qui est vraiment pressé ?

**Difficulté : 3/5**

**Énoncé.** Il est lundi, 8 h. X doit sortir dans 24 h de travail et en demande encore 12. Y doit sortir dans 40 h et en demande 30. Z doit sortir dans 10 h et en demande 14.

1. Calculez les trois ratios critiques.
2. Dans quel ordre les traiter ?
3. Que faire pour Z ?

**Solution**

1. **2 pour X, 1,33 pour Y, 0,71 pour Z.** Par exemple $40/30 \approx 1{,}33$.
2. **Z, Y, X.** Y passe devant X, alors que son échéance est plus lointaine : il lui reste beaucoup de travail.
3. **Prévenir le client maintenant.** Même commencée tout de suite, Z sortira avec 4 h de retard. Si le retard n'a plus d'importance pour lui, on peut même la faire passer après Y, qui est encore sauvable.

## Exercice 4 — Découpe, puis pliage

**Difficulté : 3/5**

**Énoncé.** Quatre lots passent à la découpe, puis au pliage.

| Lot | P1 | P2 | P3 | P4 |
|---|---|---|---|---|
| Découpe | 3 h | 7 h | 4 h | 5 h |
| Pliage | 6 h | 2 h | 7 h | 3 h |

1. Appliquez la règle de Johnson.
2. Calculez la date de fin.
3. Quelle serait la fin avec l'ordre P1, P2, P3, P4 ?
4. Pourquoi personne ne fera mieux que votre réponse ?

**Solution**

1. **P1, P3, P4, P2.** La plus petite durée est 2, au pliage : P2 va à la fin. Puis 3, à la découpe : P1 va au début. L'autre 3 est au pliage : P4 se place juste avant P2. Il reste P3.
2. **21 h.** La découpe finit à 3, 7, 12 et 19 h. Le pliage finit à 9, 16, 19 et 21 h.
3. **24 h.** Le pliage attend P2, puis se retrouve avec P3 et P4 à la suite.
4. **La découpe seule dure 19 h.** Après elle, il faut au moins le pliage le plus court, 2 h. Donc 21 h est un minimum.

![Planning des quatre lots sur deux machines dans l'ordre de Johnson ; fin à 21 h](img/ordo-ex-johnson.svg)

**Sur le schéma.**

- **Ligne du haut.** La découpe travaille sans pause.
- **Ligne du bas.** Le pliage commence à 3 h, puis ne s'arrête plus.
- **Interprétation.** Une fois nourrie, la seconde machine n'attend jamais.

## Exercice 5 — Des cartes contre l'encombrement

**Difficulté : 3/5**

**Énoncé.** L'assemblage consomme 120 pièces par heure. L'atelier voisin les fournit par bacs de 50, avec une carte par bac. Il ne produit que si une carte revient. Entre le retour d'une carte et l'arrivée du bac plein, il s'écoule 2 h.

1. Combien faut-il de cartes, avec 10 % de marge ?
2. Quel est le stock maximal entre les deux ateliers ?
3. Un réglage plus rapide ramène le délai à 1 h. Combien de cartes retirer ?

**Solution**

1. **6 cartes.** Pendant 2 h, on consomme 240 pièces. Avec la marge : 264, soit 5,28 bacs.
2. **300 pièces.** Six bacs de 50, jamais plus : sans carte, on ne produit pas.
3. **3 cartes.** $132/50 = 2{,}64$, donc 3 bacs suffisent. Le stock est divisé par deux, et la place au sol aussi. C'est le principe du *kanban*, « étiquette » en japonais.

## Exercice 6 — L'heure la plus chère de l'usine

**Difficulté : 4/5**

**Énoncé.** Une pièce passe sur trois postes : 6 min, 10 min, 5 min. Chaque pièce rapporte 20 €. Le poste 2 demande 1 h de réglage par série.

1. Quel est le goulot ? Combien de pièces par heure la ligne sort-elle, sans réglage ?
2. Combien coûte une heure perdue au poste 1 ? Au poste 2 ?
3. Quelle est la cadence réelle avec des séries de 30, puis de 60 ?
4. Donnez deux actions gratuites avant d'acheter une machine.

**Solution**

1. **Le poste 2 : 6 pièces par heure.** Les autres peuvent en faire 10 et 12.
2. **Rien au poste 1, s'il rattrape ensuite. 120 € au poste 2.** $6 \times 20 = 120$. Une heure perdue au goulot est perdue pour toute l'usine.
3. **5, puis 5,45 pièces par heure.** Une série de 30 dure $5 + 1 = 6$ h. Une série de 60 dure $10 + 1 = 11$ h.
4. **Ne pas l'arrêter à la pause**, en se relayant. **Contrôler les pièces avant lui**, pour ne pas usiner un rebut. On peut aussi préparer le réglage pendant que la machine tourne encore.

## Exercice 7 — Quand tous les retards ne coûtent pas pareil (exercice pivot : inégalités)

**Difficulté : 5/5**

**Énoncé.** Chaque heure d'attente d'une commande $i$ coûte $w_i$ euros. Sa durée est $d_i$. On veut l'ordre qui coûte le moins cher en tout. Voici les données :

| Commande | A | B | C | D |
|---|---|---|---|---|
| Durée $d$ | 6 h | 2 h | 8 h | 3 h |
| Coût $w$ par heure | 3 € | 2 € | 1 € | 6 € |

**Rappel.** Le cours [équations et calcul littéral](../../college/mathematiques-3eme/06-equations-calcul-litteral.md) apprend à résoudre une inéquation. Il donne la règle : diviser les deux membres d'une inégalité par un nombre positif ne change pas son sens.

1. Démontrez qu'il faut ranger les commandes par rapport $d/w$ croissant.
2. Appliquez la règle et calculez le coût.
3. Comparez avec l'ordre du plus court d'abord, puis avec l'ordre A, B, C, D.
4. Combien d'ordres faudrait-il essayer pour 10 commandes, sans cette règle ?

**Solution**

1. **On échange deux voisines et on compare.**

::: demonstration

**Données.** Deux commandes voisines $i$ puis $j$, qui commencent à la date $s$. Les durées et les coûts sont positifs.

**On cherche.** La condition pour que l'ordre $i$ puis $j$ coûte le moins cher.

**Raisonnement.** Démonstration directe : on calcule la différence des coûts. Les autres commandes gardent leur date de sortie.

:::: calcul Comparer les deux ordres
- [3] L'ordre $i$ puis $j$ coûte $w_i\,(s + d_i) + w_j\,(s + d_i + d_j)$.
- [3] L'ordre $j$ puis $i$ coûte $w_j\,(s + d_j) + w_i\,(s + d_i + d_j)$.
- [4] Le premier moins le second vaut $w_j\,d_i - w_i\,d_j$. Il est négatif quand $w_j\,d_i < w_i\,d_j$.
- [1] On divise par $w_i\,w_j$, qui est positif :

  $$\frac{d_i}{w_i} < \frac{d_j}{w_j}$$

::::

**Conclusion.** Celle qui a le plus petit rapport $d/w$, en heures au carré par euro, passe devant. Tant que deux voisines sont mal rangées, un échange fait baisser le coût.

**Source.** [Université de Princeton, algorithmes gloutons et ordonnancement (PDF)](https://www.cs.princeton.edu/~wayne/kleinberg-tardos/pdf/04GreedyAlgorithmsI.pdf), pour l'argument d'échange

:::

2. **D, B, A, C : 80 €.** Les rapports sont 2 pour A, 1 pour B, 8 pour C et 0,5 pour D. Les sorties sont 3, 5, 11 et 19 h. Le coût vaut $18 + 10 + 33 + 19 = 80$ €.

3. **86 € et 164 €.** Le plus court d'abord fait passer B avant D, alors que D coûte trois fois plus cher à l'heure. L'ordre d'arrivée fait attendre D jusqu'à 19 h.

4. **3 628 800.** C'est $10 \times 9 \times \dots \times 1$, noté $10!$. Avec la règle, on trie dix nombres.

![Coût total de trois ordres : 80 euros pour la règle, 86 pour le plus court, 164 pour l'ordre d'arrivée](img/ordo-ex-cout.svg)

**Sur le graphe.**

- **Barre verte.** L'ordre donné par la règle.
- **Autres barres.** Deux ordres « de bon sens ».
- **Interprétation.** Le même travail, sur la même machine, coûte du simple au double.

```python run
from itertools import permutations

JOBS = {"A": (6, 3), "B": (2, 2), "C": (8, 1), "D": (3, 6)}


def cost(sequence):
    clock = total = 0
    for name in sequence:
        duration, price = JOBS[name]
        clock += duration
        total += price * clock
    return total


rule = "".join(sorted(JOBS, key=lambda j: JOBS[j][0] / JOBS[j][1]))
every = {"".join(p): cost(p) for p in permutations(JOBS)}
best = min(every, key=every.get)
print(f"règle : {rule}, {cost(rule)} euros")
print(f"meilleur des {len(every)} ordres : {best}, {every[best]} euros")
print(f"plus court d'abord : {cost('BDAC')} euros")
print(f"ordre d'arrivée : {cost('ABCD')} euros")
```

**Ce que cela représente.**

- **Données.** Une durée $d$ et un coût horaire $w$ par commande.
- **Méthode.** On range par $d/w$ croissant : $0{,}5 < 1 < 2 < 8$.
- **Résultat.** L'ordre D, B, A, C coûte $18 + 10 + 33 + 19 = 80$ €.
- **Interprétation.** Le programme essaie les 24 ordres et trouve le même. La démonstration, elle, vaut pour mille commandes.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Que vérifie-t-on avant de ranger les commandes ?
2. Quelle règle donne la plus petite attente moyenne ?
3. Quelle règle donne le plus petit retard maximal ?
4. Pourquoi une heure perdue au goulot coûte-t-elle si cher ?
5. Les tâches d'un projet dépendent les unes des autres. Quel outil les range ?

**Solution**

1. **Que la charge tient dans la capacité.** À revoir : [Vérifier la charge avant de ranger](#verifier-la-charge-avant-de-ranger).
2. **Le plus court d'abord.** À revoir : [La durée moyenne d'attente](#la-duree-moyenne-d-attente).
3. **L'échéance la plus proche d'abord.** À revoir : [À chaque but, sa règle](#a-chaque-but-sa-regle).
4. **Toute la ligne la perd, et rien ne la rattrape.** À revoir : [Pièges classiques](#pieges-classiques).
5. **Le PERT, avec son chemin critique.** À revoir : [PERT et chemin critique](../../mathematiques/fil-6-graphes-reseaux/graphes-ordonnancement-pert.md).

## L'essentiel

- On compare d'abord la charge et la capacité, réglages compris.
- On choisit le but, puis la règle.
- Le plus court d'abord réduit l'attente moyenne. L'échéance d'abord réduit le pire retard.
- Sur deux machines, on nourrit vite la seconde.
- Le goulot donne le rythme. Les autres postes le suivent.
- Deux formules :
  - $\boldsymbol{\overline{C} = \dfrac{n\,d_1 + (n-1)\,d_2 + \dots + d_n}{n}}$ pour la sortie moyenne
  - $\boldsymbol{\dfrac{d_i}{w_i} < \dfrac{d_j}{w_j}}$ pour passer devant, quand l'attente a un prix
- Image mentale : la caisse du supermarché. On laisse passer la baguette, sauf si le caddie a un train à prendre.

# Récapitulatif / antisèche

| Ce que je veux faire | Règle | Section |
|---|---|---|
| Savoir si la semaine tient | charge divisée par capacité | Exercice 1 |
| Sortir vite, en moyenne | plus court d'abord | La durée moyenne d'attente |
| Éviter un gros retard | échéance d'abord | Exemple travaillé |
| Repérer une commande perdue | ratio critique sous 1 | Exercice 3 |
| Deux machines à la suite | règle de Johnson | Exercice 4 |
| Limiter les pièces en attente | cartes *kanban* | Exercice 5 |
| Tenir compte des pénalités | $d/w$ croissant | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Université de Princeton, algorithmes gloutons et ordonnancement (PDF)](https://www.cs.princeton.edu/~wayne/kleinberg-tardos/pdf/04GreedyAlgorithmsI.pdf) : la preuve par échange pour les échéances, en anglais.
- [Institut de technologie du Massachusetts (MIT), introduction aux systèmes de production](https://ocw.mit.edu/courses/2-854-introduction-to-manufacturing-systems-fall-2016/pages/lecture-notes/) : files, stocks, flux tirés et ordonnancement.
- [Wikipédia, algorithme de Johnson](https://fr.wikipedia.org/wiki/Algorithme_de_Johnson) : la règle à deux machines et son origine, en 1954.
- [Ministère de l'Enseignement supérieur, programme national du BUT Génie mécanique et productique (2022)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)

## Vidéos et liens

- [Vidéos : ordonnancement d'atelier et règle de Johnson (YouTube)](https://www.youtube.com/results?search_query=ordonnancement+atelier+regle+johnson+gantt+cours+gestion+production)
- [Files d'attente et dimensionnement](../../mathematiques/fil-6-graphes-reseaux/files-attente-dimensionnement.md) : quand les commandes arrivent au hasard.
