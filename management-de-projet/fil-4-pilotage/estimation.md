---
titre: Estimation : chiffrer avant de s'engager
niveau: intermediaire
tags: [transversal, estimation, planning]
ordre: 2
resume: Toute estimation d'un projet se trompe dans le même sens — par défaut. Les trois points PERT, l'estimation paramétrique et le Monte Carlo transforment un chiffre unique et optimiste en une plage honnête (P50, P90) sur laquelle on peut s'engager avec une réserve calculée.
---

> **Fil rouge 4 (pilotage par la valeur)** · **Référentiel : PMBOK (PMI), estimation des coûts** · **Vient de** : [EVM — valeur acquise](evm.md) · **Sert à** : [Risques et incertitudes](risques.md), [Portefeuille de projets](portefeuille.md)

# Ce que la méthode représente

## Le biais systématique : on se trompe toujours dans le même sens

Sur les derniers projets de refonte logicielle de l'entreprise, l'écart entre la charge engagée au départ et la charge réellement passée se situe entre 1,5 et 2,0 : un projet engagé pour 100 jours-homme en coûte 150 à 200. Ce n'est pas de la malchance : c'est un biais. L'humain estime à partir du scénario où tout se passe bien, parce que c'est celui qu'il a en tête quand il décrit son travail.

![Biais d'estimation observé sur l'historique : engagement initial 100 j-h, réalisation 150 à 200 j-h](img/estimation-biais.svg)

Trois causes se combinent. **L'ancrage** : le premier chiffre prononcé (celui du commercial, du manager, de la réunion) fixe la fourchette de discussion. **L'optimisme** : on estime le travail qu'on connaît, pas les aléas qui l'entourent. **Les tâches invisibles** : intégration, tests, corrections, documentation — on les sait nécessaires et on les oublie systématiquement, parce qu'elles n'appartiennent à personne.

::: facile
On estime le travail d'un projet.
Souvent, le vrai travail est plus long.
On se trompe presque toujours dans le même sens.
Le 1er chiffre entendu influence beaucoup l'estimation.
:::

## Estimer n'est pas s'engager

Une estimation honnête n'est pas un nombre, c'est une **plage avec un niveau de confiance**. « 136 jours-homme, avec 90 chances sur 100 de tenir 144 » est une estimation exploitable ; « 130 jours-homme » est un vœu. La différence entre les deux chiffres n'est pas de la prudence : elle se calcule, et elle devient la **réserve pour imprévus** du projet (voir [Risques et incertitudes](risques.md)).

```mermaid
flowchart TB
    A["Découper<br/>en lots"] --> B["Estimer chaque lot<br/>3 points ou paramètre"]
    B --> C["Sommer : espérance<br/>et incertitude"]
    C --> D["P50 : engagement<br/>P90 : budget"]
    D --> E["Réserve = P90 − P50<br/>suivie par l'EVM"]
```

> **À retenir** : une estimation sans plage ni niveau de confiance n'est pas une estimation, c'est un pari.

::: facile
Une bonne estimation donne une **fourchette**.
Elle donne aussi une chance de réussite.
Par exemple : 9 chances sur 10 de finir avant une date.
Estimer et promettre sont 2 choses différentes.
:::

# Les règles et les indicateurs

## Règle 1 — L'estimation en trois points (PERT)

Chaque lot reçoit trois valeurs : optimiste $a$ (tout va bien), probable $m$ (cas le plus courant), pessimiste $b$ (aléas habituels, sans catastrophe). On n'en tire pas une moyenne simple, mais l'espérance de la loi bêta, qui donne deux fois plus de poids au probable :

$$t_e = \frac{a + 4m + b}{6}$$

L'incertitude du lot se mesure par l'écart-type, proportionnel à la largeur de la fourchette :

$$\sigma = \frac{b - a}{6}$$

Sur le lot L4 « migration de données » de l'exemple du chapitre, $a = 10$, $m = 16$, $b = 28$ jours-homme :

$$t_e = \frac{10 + 4 \times 16 + 28}{6} = \frac{102}{6} = 17 \text{ j-h} \qquad \sigma = \frac{28 - 10}{6} = 3 \text{ j-h}$$

**Ce que cela représente.** La loi qui se cache derrière les trois points est une courbe en cloche asymétrique : la queue des ennuis s'étire vers la droite, vers les surcharges. Le probable $m$ est le sommet ; l'espérance $t_e$ est le point d'équilibre, tiré à droite par la queue des retards. Un lot à $\sigma$ grand est un lot mal compris : la largeur de la fourchette est un indicateur de maturité du besoin, à suivre lot par lot.

![Distribution en trois points du lot L4 : a = 10, m = 16, b = 28, espérance 17 j-h, écart-type 3](img/estimation-pert.svg)

La règle d'addition est le vrai cadeau du PERT : **les espérances s'additionnent, les variances aussi**. Sur 12 lots, la charge espérée est la somme des $t_e$ et l'incertitude totale est la racine carrée de la somme des $\sigma^2$ :

$$\sigma_{\text{total}} = \sqrt{\sigma_1^2 + \sigma_2^2 + \dots + \sigma_{12}^2}$$

Les incertitudes se compensent en partie : un projet de 12 lots n'est pas 12 fois plus incertain qu'un lot, il l'est environ 3,5 fois ($\sqrt{12}$). C'est pourquoi on estime fin à fin, jamais en additionnant les pires cas.

## Règle 2 — Estimation relative ou absolue : choisir selon la maturité

L'estimation **absolue** compte des unités réelles (jours-homme, euros) : elle se compare au budget, mais elle fige la discussion. L'estimation **relative** compare les lots entre eux en points : « la migration est deux fois plus grosse que le portail ». Le Planning Poker fait sortir les estimations de l'équipe en parallèle, sans ancrage : chacun révèle sa carte en même temps, et les écarts se discutent lot par lot.

Le Planning Poker traite exactement le piège de l'ancrage. Sans lui, le premier chiffre prononcé attire toutes les cartes ; avec lui, une carte isolée à 20 contre des 8 signale un malentendu sur le périmètre, pas un lenteur d'esprit.

**Ce que cela représente.** Les points relatifs mesurent l'effort, pas la durée : une équipe dont la vélocité monte estime la même chose en moins de points, et le passage points → jours-homme se fait par le ratio historique (l'équipe a livré 40 points en 10 sprints : 4 j-h par point). Le tableau des symboles et la règle suivante donnent l'autre pont : le paramétrique.

## Règle 3 — L'estimation paramétrique : utiliser l'historique

Le moyen le plus fiable d'estimer est de ne pas repartir de zéro : un ratio issu des projets passés multiplie une grandeur mesurable du besoin. L'historique des cinq derniers projets de refonte donne le coût en jours-homme par point de complexité :

| Projet | Points de complexité | Charge (j-h) | Ratio (j-h/point) |
|---|---|---|---|
| Paie filiale A | 85 | 78 | 0,92 |
| Paie filiale B | 120 | 125 | 1,04 |
| Temps filiale C | 60 | 59 | 0,98 |
| Notes de frais D | 40 | 44 | 1,10 |
| Formation E | 105 | 100 | 0,95 |

Le ratio moyen vaut $\frac{0{,}92 + 1{,}04 + 0{,}98 + 1{,}10 + 0{,}95}{5} \approx 1{,}0$ j-h par point. Le besoin de la refonte est estimé à 130 points : la charge paramétrique vaut environ $130 \times 1{,}0 = 130$ j-h, à comparer aux 136 j-h du PERT : deux méthodes indépendantes qui convergent donnent confiance dans le chiffre.

![Ratios historiques j-h/point des 5 derniers projets autour de la moyenne 1,0](img/estimation-parametrique.svg)

**Ce que cela représente.** Un ratio paramétrique est une moyenne d'expériences : il porte en lui tous les oublis passés (tests, intégration, corrections), précisément parce qu'il est mesuré sur des projets finis et non déduit d'un plan. Sa condition de validité est le périmètre comparable : le ratio d'un projet de refonte ne s'applique pas à une ex-nihilo.

## Règle 4 — Le cône d'incertitude : l'estimation se resserre en apprenant

Au cadrage, on connaît peu : l'incertitude réelle est de l'ordre de $-75\,\%$ à $+300\,\%$ autour de l'estimation (de 0,25× à 4× : un facteur 4 dans chaque sens). Au cahier des charges final, elle est resserrée à environ $\pm 25\,\%$ (de 0,8× à 1,25× : facteur 1,25). Le projet n'élargit jamais le cône : il apprend, et chaque lot livré resserre la plage.

![Cône d'incertitude : de 0,25× à 4× au cadrage, de 0,8× à 1,25× au cahier des charges final, de 0,9× à 1,1× au contrat](img/estimation-cone.svg)

**Ce que cela représente.** Le cône justifie les réserves à étages du [PMBOK](../fil-1-predictif/pmbok.md) : une provision grossière au cadrage, affinée à chaque jalon Stage-Gate. Il justifie aussi le refus des engagements précoces : s'engager à $\pm 5\,\%$ au mois 1, c'est promettre de sortir du cône — personne n'y arrive.

## Tableau des symboles et termes

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $a$, $m$, $b$ | estimations optimiste, probable, pessimiste d'un lot | L4 migration : 10, 16, 28 j-h |
| $t_e$ | espérance du lot, $\frac{a+4m+b}{6}$ | L4 : 17 j-h |
| $\sigma$ | écart-type du lot, $\frac{b-a}{6}$ | L4 : 3 j-h |
| P50 | valeur médiane : une chance sur deux de passer dessous | 136 j-h |
| P90 | valeur à 90 % de confiance : le budget honnête | 144 j-h |
| Ratio paramétrique | j-h par unité de besoin, issu de l'historique | 1,0 j-h/point |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["EVM — valeur acquise<br/>mesurer la dérive"] --> B["Estimation<br/>chiffrer avant d'engager"]
    B --> C["Risques et incertitudes<br/>payer l'imprévu"]
    B --> D["Portefeuille de projets<br/>comparer des candidats"]
```

Cette méthode vient de [EVM — valeur acquise](evm.md) : l'EVM mesure la dérive après coup (CPI, SPI) ; l'estimation cherche à ne pas la créer en amont. Les deux partagent le même principe — ne jamais comparer un chiffre seul à un plan, mais une plage à une référence. Un CPI mesuré sur une estimation biaisée par facteur 1,5 accuse le projet à tort.

Elle sert à [Risques et incertitudes](risques.md), qui prend le relais pour dimensionner la réserve : l'écart P90 − P50 calculé ici est la matière première du registre des risques. Elle sert aussi à [Portefeuille de projets](portefeuille.md) : comparer deux candidats exige des charges estimées de la même façon, avec la même confiance — c'est le P90 qui entre dans le tableau d'arbitrage, jamais le chiffre optimiste.

# Exemple travaillé

La refonte du module de paie est découpée en 12 lots. Pour chacun, l'équipe a rempli les trois points en Planning Poker (en jours-homme) :

| Lot | Contenu | $a$ | $m$ | $b$ | $t_e$ | $\sigma$ |
|---|---|---|---|---|---|---|
| L1 | Paramétrage noyau | 8 | 12 | 20 | 12,67 | 2,00 |
| L2 | Règles de calcul | 12 | 18 | 30 | 19,00 | 3,00 |
| L3 | Interface SIRH | 6 | 10 | 16 | 10,33 | 1,67 |
| L4 | Migration de données | 10 | 16 | 28 | 17,00 | 3,00 |
| L5 | Éditions de bulletins | 5 | 8 | 12 | 8,17 | 1,17 |
| L6 | Portail salarié | 8 | 12 | 18 | 12,33 | 1,67 |
| L7 | Tests d'intégration | 10 | 15 | 24 | 15,67 | 2,33 |
| L8 | Reprise de l'historique | 6 | 9 | 15 | 9,50 | 1,50 |
| L9 | Formation | 4 | 6 | 9 | 6,17 | 0,83 |
| L10 | Bascule | 5 | 7 | 11 | 7,33 | 1,00 |
| L11 | Stabilisation | 8 | 12 | 20 | 12,67 | 2,00 |
| L12 | Documentation | 3 | 5 | 8 | 5,17 | 0,83 |

**Étape 1 — Calculer l'espérance de chaque lot.** Pour L2 : $\frac{12 + 4 \times 18 + 30}{6} = \frac{114}{6} = 19{,}0$ j-h. On vérifie sur chaque ligne que $t_e$ reste entre $a$ et $b$ et proche de $m$ : ✓.

**Étape 2 — Sommer les espérances.** La charge espérée du projet est :

$$\sum t_e = 12{,}67 + 19{,}00 + \dots + 5{,}17 = 136{,}0 \text{ j-h}$$

L'estimation naïve (somme des probables) donnait $\sum m = 130$ j-h : le PERT révèle 6 j-h d'oubli d'aléas, environ 5 %.

**Étape 3 — Sommer les variances.** Chaque $\sigma^2$ : L1 : $2^2 = 4$, L2 : $9$, … jusqu'à L12 : $0{,}69$. La somme vaut $43{,}0$, d'où :

$$\sigma_{\text{total}} = \sqrt{43{,}0} \approx 6{,}56 \text{ j-h}$$

**Étape 4 — Lire les niveaux de confiance.** Avec 12 lots, la somme suit approximativement une loi normale : P50 = 136 j-h, et le budget à 90 % de confiance vaut :

$$\text{P90} = 136{,}0 + 1{,}28 \times 6{,}56 \approx 136{,}0 + 8{,}4 = 144{,}4 \approx 144 \text{ j-h}$$

Le coefficient 1,28 est le quantile à 90 % de la loi normale : 90 % de l'aire se trouve à gauche de la moyenne augmentée de 1,28 écart-type (1,645 donnerait le P95).

Vérification : l'estimation paramétrique (130 points × 1,0 j-h/point = 130 j-h) retombe sur la somme des probables : les deux chiffres « sans aléas » se rejoignent, et le PERT y ajoute les 6 j-h d'aléas. ✓

```python run
# Monte Carlo sur les 12 lots du module de paie (5000 tirages)
import random
random.seed(42)
lots = [(8,12,20),(12,18,30),(6,10,16),(10,16,28),(5,8,12),
        (8,12,18),(10,15,24),(6,9,15),(4,6,9),(5,7,11),
        (8,12,20),(3,5,8)]
def tirage_lot(a, m, b):
    # loi bêta PERT : même espérance (a + 4m + b) / 6 que le calcul à la main
    alpha = 1 + 4 * (m - a) / (b - a)
    beta = 1 + 4 * (b - m) / (b - a)
    return a + (b - a) * random.betavariate(alpha, beta)
sim = [sum(tirage_lot(a, m, b) for a, m, b in lots) for _ in range(5000)]
sim.sort()
p50 = sim[2500]
p90 = sim[4500]
moy = sum(sim) / len(sim)
print(f"P50 Monte Carlo : {p50:.0f} j-h")
print(f"P90 Monte Carlo : {p90:.0f} j-h")
print(f"Moyenne         : {moy:.0f} j-h  (PERT : 136 j-h)")
```

Le tirage donne P50 ≈ 136 j-h et P90 ≈ 146 j-h : la simulation indépendante retombe sur les valeurs fermées du calcul (136 et 144) à 1 % près ; le P90 simulé est un peu plus haut parce que chaque lot a une queue étirée vers la droite. C'est la vérification mutuelle des deux méthodes. ✓

![Distribution de la charge totale : loi normale N(136 ; 6,56), engagement naïf à 130, P90 à 144](img/estimation-ex-graphe.svg)

**Sur le graphe.** La courbe est la densité de $\mathcal{N}(136{,}0\,;\,6{,}56^2)$, tracée à partir de sa formule : le sommet tombe à 136,0, l'abscisse du P50. La ligne orange de l'engagement naïf (130) coupe la densité à gauche du sommet : toute l'aire à droite de cette ligne est un dépassement, soit $\Phi\!\left(\frac{136-130}{6{,}56}\right) = \Phi(0{,}91) \approx 82\,\%$ de chances de dépasser 130 — quatre engagements sur cinq qui dérapent dès le départ. La ligne violette du P90 (144,4) place la queue droite : la zone colorée à sa droite vaut exactement 10 % de l'aire. L'écart 144 − 130 = 14 j-h est la réserve qui sépare un budget réel d'un budget espéré.

# Pièges classiques

> **Piège classique** : transformer l'estimation en engagement sans réserve. La direction retient 130 j-h (le chiffre bas), le projet dérape vers 144, et la dérive paraît être une faute d'exécution. Contre-exemple chiffré : un projet engagé à P50 sans réserve dérape dans 50 % des cas — c'est la définition même de la médiane. Le remède : engager sur P90, piloter sur P50.

> **Piège n°2** : additionner les pires cas. La somme des $b$ vaut ici 211 j-h : un budget immunisé contre tout, jamais financé, et qui discrédite la démarche d'estimation. Contre-exemple chiffré : la bonne somme des incertitudes donne $\sigma = 6{,}56$, soit P90 = 144 ; additionner les pires cas surestime de 67 j-h (47 %). On additionne les espérances et les variances, jamais les bornes.

> **Piège n°3** : oublier les tâches invisibles (tests, intégration, corrections, documentation). Elles n'appartiennent à aucun lot, donc aucune estimation ne les porte. Contre-exemple chiffré : sur l'historique, les tâches de test et d'intégration représentent 15 à 20 % de la charge réelle ; sur 130 j-h estimées « de mémoire », cela fait 20 à 26 j-h absents — plus que tout l'écart P50/P90. Le remède : un lot L7 « tests d'intégration » explicite (15,67 j-h ici) plutôt qu'une supposition diffuse.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Trois points PERT sur trois lots

Pour les lots L1 (8, 12, 20), L4 (10, 16, 28) et L7 (10, 15, 24) : calculer $t_e$ et $\sigma$ de chacun, puis l'espérance et l'incertitude de l'ensemble des trois.

1. Calculer $t_e$ et $\sigma$ pour L1, L4, L7.
2. Sommer les espérances et les variances.
3. Comparer l'incertitude du groupe de 3 lots à celle d'un lot seul : par quel facteur a-t-elle grandi ?

**Solution.**

1. $t_e(\text{L1}) = \frac{8 + 48 + 20}{6} = 12{,}67$ j-h, $\sigma(\text{L1}) = \frac{20-8}{6} = 2{,}00$. $t_e(\text{L4}) = \frac{102}{6} = 17{,}00$ j-h, $\sigma(\text{L4}) = 3{,}00$. $t_e(\text{L7}) = \frac{10 + 60 + 24}{6} = 15{,}67$ j-h, $\sigma(\text{L7}) = \frac{14}{6} = 2{,}33$.
2. $\sum t_e = 12{,}67 + 17{,}00 + 15{,}67 = 45{,}34$ j-h ; $\sum \sigma^2 = 4{,}00 + 9{,}00 + 5{,}44 = 18{,}44$, d'où $\sigma_{\text{groupe}} = \sqrt{18{,}44} = 4{,}29$ j-h.
3. Le lot le plus incertain seul avait $\sigma = 3{,}00$ : le groupe de 3 lots vaut 4,29, soit $\times 1{,}43$ seulement, alors que la charge a triplé. La compensation entre lots fait croître l'incertitude en $\sqrt{n}$, pas en $n$. ✓

![Rangs a-m-b des trois lots avec les marqueurs t_e : compensation des fourchettes à la somme](img/estimation-ex1-graphe.svg)

**Sur le graphe.** Chaque lot est une ligne de $a$ à $b$, avec le marqueur de $t_e$ : L1 (8 → 20, marqueur 12,67), L4 (10 → 28, marqueur 17,00), L7 (10 → 24, marqueur 15,67). Le trait du bas empile les trois : son espérance vaut 45,34 = 12,67 + 17,00 + 15,67, exactement la somme des marqueurs ; son P90 ($45{,}34 + 1{,}28 \times 4{,}29 = 50{,}8$) ne dépasse pas la somme des $b$ (72) : la compensation se lit comme l'écart entre la fin du trait empilé et l'extrémité droite impossible à atteindre.

## Exercice 2 — Pourquoi on n'additionne pas les pires cas

Sur les 12 lots du module de paie : calculer la somme des $b$ (pires cas), la comparer au P90 = 144 j-h, puis expliquer pourquoi un budget « pires cas » est inutilisable même s'il est sûr.

1. Sommer les 12 valeurs de $b$.
2. Calculer le surcoût du budget pires cas par rapport au P90.
3. Un concurrent propose un budget à la somme des $m$ (130) et un autre au P90 (144) : quel risque chacun prend-il ?

**Solution.**

1. $\sum b = 20 + 30 + 16 + 28 + 12 + 18 + 24 + 15 + 9 + 11 + 20 + 8 = 211$ j-h.
2. $211 - 144 = 67$ j-h de plus que le P90, soit $+47\,\%$ : un budget garanti à 99,9 % mais 47 % plus cher que le budget honnête à 90 %.
3. Le budget à 130 j-h (somme des $m$) dérape dans environ 82 % des cas (calcul du chapitre, graphe ci-dessus) : quatre projets sur cinq. Le budget à 144 j-h dérape dans 10 % des cas par construction. Entre les deux, 14 j-h (environ 10 % du budget) achètent 72 points de confiance : c'est le prix de la tranquillité, à négocier en connaissance de cause. ✓

![Histogramme Monte Carlo (5000 tirages) : les trois repères 130, 136, 144 et la queue des pires cas à 211](img/estimation-ex2-graphe.svg)

**Sur le graphe.** L'histogramme est celui du programme Python (5000 tirages, lots en loi bêta PERT) : le mode tombe entre 134 et 138, la médiane à 136, le P90 à 146 — à 1 % près des repères du calcul fermé (136 et 144). Seuls 21 % des tirages restent sous 130. La queue droite s'arrête vers 162 j-h, loin du pire cas de 211 jamais tiré en 5000 échantillons : la probabilité d'un scénario où les 12 lots tombent tous sur $b$ est inférieure à 0,02 %. Financer 211 j-h pour l'éradiquer n'a pas de sens économique.

## Exercice 3 — Engager ou re-scoper sous une enveloppe de 140 j-h (exercice pivot : décision)

La direction finance la refonte à 140 j-h. Le P90 du périmètre complet vaut 144 j-h : l'engagement dépasse l'enveloppe. Deux options : **A** engager le périmètre complet avec la réserve tolérée par la direction ; **B** re-scoper avant d'engager (limiter la reprise d'historique aux trois dernières années : L8 passe à $a=4$, $m=7$, $b=9$ ; sortir la documentation L12 du périmètre projet).

1. Recalculer $\sum t_e$ et $\sum \sigma^2$ avec le nouveau L8 (4, 7, 9) et L12 sorti.
2. Calculer le nouveau P90. L'option B tient-elle dans l'enveloppe de 140 j-h ?
3. Que perd-on concrètement en sortant L12 et en rognant L8 ? Le choix est-il purement budgétaire ?

**Solution.**

1. Nouveau L8 : $t_e = \frac{4 + 28 + 9}{6} = 6{,}83$ j-h (au lieu de 9,50), $\sigma = \frac{9-4}{6} = 0{,}83$ (au lieu de 1,50). Nouvelles sommes : $\sum t_e = 136{,}0 - 2{,}67 - 5{,}17 = 128{,}17$ j-h ; $\sum \sigma^2 = 43{,}0 - 0{,}69 - (2{,}25 - 0{,}69) = 40{,}75$, d'où $\sigma_{\text{total}} = 6{,}38$ j-h.
2. $\text{P90} = 128{,}17 + 1{,}28 \times 6{,}38 = 128{,}17 + 8{,}17 = 136{,}3 \approx 136$ j-h : l'option B tient dans l'enveloppe de 140 avec 3,7 j-h de marge. ✓
3. On perd la documentation (qu'il faudra financer ailleurs — 5,17 j-h, ou l'assumer comme dette) et la reprise de l'historique ancien (au-delà de 3 ans, les anciens bulletins resteront en archive consultable, pas dans le nouveau module). Le choix n'est pas purement budgétaire : il déplace un besoin vers les utilisateurs, et doit passer par les parties prenantes — c'est exactement l'arbitrage de type go/kill partiel d'une porte Stage-Gate, éclairé ici par des chiffres d'estimation plutôt que par une négociation de force.

![Décision sous enveloppe : option A (P90 = 144) déborde de 4 j-h, option B (P90 = 136) tient dans les 140 j-h](img/estimation-ex3-decision.svg)

**Sur le graphe.** La ligne rouge de l'enveloppe (140 j-h) sert de règle commune aux deux options. La barre A monte jusqu'à son P90 à 144 : la zone rouge au-dessus de l'enveloppe vaut 144 − 140 = 4 j-h de dépassement prévisible — engager l'option A, c'est planifier une dérive. La barre B s'arrête à 136, sous la règle : sa P50 à 128 laisse 12 j-h visibles entre engagement probable et plafond. Le calcul du point 2 donne les deux hauteurs exactes ($136{,}0 + 1{,}28 \times 6{,}56 = 144{,}4$ et $128{,}17 + 1{,}28 \times 6{,}38 = 136{,}3$) : le dessin ne montre rien que la formule ne calcule, il montre seulement ce que la formule décide.

# Ce qu'il faut retenir

- Une estimation honnête est une plage avec un niveau de confiance, pas un chiffre seul.

  - $\boldsymbol{t_e = \dfrac{a + 4m + b}{6}} \qquad \boldsymbol{\sigma = \dfrac{b - a}{6}}$

- Les espérances s'additionnent, les variances aussi : l'incertitude d'un ensemble de lots croît en racine de n.

  - $\boldsymbol{\sigma_{\text{total}} = \sqrt{\sigma_1^2 + \sigma_2^2 + \dots + \sigma_n^2}}$

- On engage sur le P90 et on pilote sur le P50 : la réserve P90 − P50 est calculée, pas négociée.

  - $\boldsymbol{\text{P90} = \text{P50} + 1{,}28\,\sigma_{\text{total}}}$

- L'historique (ratio paramétrique) porte en lui tous les oublis passés : deux méthodes qui convergent valent mieux qu'une.

- L'incertitude se resserre en apprenant (cône du facteur 4 au cadrage au facteur 1,25 au cahier des charges final) : les engagements précoces à ±5 % sont des paris.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Estimer un lot | Trois points PERT | Règle 1 |
| Estimer sans ancrage | Planning Poker, points relatifs | Règle 2 |
| Utiliser l'historique | Ratio paramétrique j-h/point | Règle 3 |
| Savoir où j'en suis dans l'incertitude | Cône d'incertitude | Règle 4 |
| Fixer le budget à engager | P90 = P50 + 1,28 σ | Exemple travaillé |
| Ne pas surdimensionner | Ne jamais additionner les pires cas | Piège n°2 |
| Tenir une enveloppe serrée | Re-scoper avant d'engager | Exercice 3 |

# Ressources et liens

- [Recherche YouTube : estimation PERT trois points projet](https://www.youtube.com/results?search_query=estimation+projet+PERT+trois+points)
- [Recherche YouTube : planning poker estimation scrum](https://www.youtube.com/results?search_query=planning+poker+estimation+scrum+francais)
- [Recherche YouTube : Monte Carlo estimation projet](https://www.youtube.com/results?search_query=monte+carlo+estimation+projet+simulation)
- [Estimation des coûts — PMBOK (PMI)](https://www.pmi.org/pmbok-guide-standards)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
