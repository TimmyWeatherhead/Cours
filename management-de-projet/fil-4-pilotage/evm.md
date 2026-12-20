---
id: Timmy-MGT-PIL-EVM-001
titre: EVM — valeur acquise : piloter coût et délai avec des chiffres
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [industrie, evm, pilotage]
ordre: 1
resume: La moitié du budget est dépensée, mais la moitié du travail est-elle faite ? La valeur acquise compare trois montants à la même date. Le cours apprend à mesurer le retard et le surcoût, à prévoir le coût final et à dire si une promesse est encore tenable.
---

> **Fil rouge 4 (pilotage par la valeur)** · **Vient de** : [PRINCE2](../fil-1-predictif/prince2.md) · **Sert à** : [Estimation](estimation.md), [Risques et incertitudes](risques.md), [Portefeuille de projets](portefeuille.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.08 et R4.07 « Organisation et pilotage industriel » (suivi des coûts et des délais) ; référentiel du métier : PMBOK Guide 8e édition (PMI, 2025), domaine « finances », et ISO 21502:2020

**À la fin de ce cours, vous saurez :**

- calculer les écarts et les indices d'un projet à une date donnée (exercice 1) ;
- mesurer le travail fait avec des preuves, et non avec une impression (exercice 2) ;
- prévoir le coût final, en choisissant la bonne hypothèse (exercices 3 et 4) ;
- repérer un lot malade caché dans un total correct (exercice 5) ;
- juger une promesse et prévoir une date de fin (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les indicateurs](#les-regles-et-les-indicateurs), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Dépenser n'est pas avancer

Vous faites repeindre quatre pièces pour 4 000 €. À mi-parcours, vous avez payé 2 000 €. Une seule pièce est finie. Vous avez dépensé la moitié de l'argent et obtenu un quart du travail.

Sur un projet industriel, la même phrase trompe tout le monde : « Nous avons consommé 50 % du budget, donc nous en sommes à la moitié. » La dépense dit ce qui est payé. Elle ne dit pas ce qui est fait.

La **valeur acquise** règle ce problème avec une idée simple : on compte le travail terminé **au prix prévu par le budget**. Une pièce peinte vaut 1 000 €, quel que soit le montant déjà payé au peintre.

En anglais, la méthode s'appelle *earned value management*, d'où son sigle : **EVM**.

::: facile
Payer un travail ne prouve pas qu'il est fait.
On compte donc le travail terminé.
On le compte au prix prévu au départ.
Ce montant s'appelle la **valeur acquise**.
:::

## Trois montants, une seule date

À la date du point, on relève trois montants, tous en euros :

- **PV**, la valeur planifiée (*planned value*) : le travail qui devait être fait ;
- **EV**, la valeur acquise (*earned value*) : le travail réellement terminé, au prix du budget ;
- **AC**, le coût réel (*actual cost*) : ce que ce travail a coûté.

Un quatrième nombre ne change pas : **BAC**, le budget total du projet (*budget at completion*).

```mermaid
flowchart TB
    B["Budget découpé en lots"] --> P["PV<br/>travail prévu"]
    B --> E["EV<br/>travail terminé"]
    F["Factures et engagements"] --> A["AC<br/>coût réel"]
    P --> D["Comparer PV et EV<br/>le délai"]
    E --> D
    E --> C["Comparer EV et AC<br/>le coût"]
    A --> C
    D --> R["Prévoir la fin et décider"]
    C --> R
```

![Les trois courbes prévu, acquis et dépensé se lisent à la même date ; les écarts SV et CV se mesurent verticalement entre elles](img/evm-trois-courbes.svg)

**Sur le schéma.**

- **EV sous PV.** Il manque du travail fait : le projet est en retard.
- **AC au-dessus de EV.** Le travail fait a coûté plus que son prix prévu : c'est un surcoût.
- **Interprétation.** On compare toujours avec EV. Comparer AC et PV ne dit rien : on peut dépenser moins que prévu parce que le travail n'avance pas.

> **À retenir** : EV est au milieu des deux comparaisons.
>
> EV et PV donnent le délai. EV et AC donnent le coût.

::: facile
Il y a 3 montants en euros, à la même date.
Le 1er est le travail prévu.
Le 2e est le travail terminé.
Le 3e est l'argent dépensé.
Prévu et terminé montrent le retard.
Terminé et dépensé montrent le surcoût.
:::

## Quand la valeur acquise aide, quand elle gêne

| Situation | La valeur acquise… | Quoi faire |
|---|---|---|
| Chantier ou machine, découpé en lots chiffrés | **aide** : chaque lot a un prix et une fin visible | l'appliquer chaque mois |
| Plusieurs projets à comparer | **aide** : les indices n'ont pas d'unité | les réunir dans un [portefeuille](portefeuille.md) |
| Contenu qui change chaque semaine | **gêne** : le prix prévu du travail n'a plus de sens | suivre le débit et les délais, avec [Kanban](../fil-2-agilite/kanban.md) |
| Petit projet de trois semaines | **gêne** : le relevé prend plus de temps que la décision | une liste de jalons suffit |
| Travail fait, mais mal fait | **ne voit rien** : un lot raté compte comme terminé | ajouter un contrôle avant de déclarer la fin |

La méthode dit **que** le projet dérive, et de combien. Elle ne dit pas **pourquoi** : il reste à aller voir sur place.

::: facile
La méthode marche bien avec un projet découpé en parties.
Chaque partie doit avoir un prix.
Elle marche mal si le projet change tout le temps.
Elle montre le problème, pas sa cause.
:::

# Les règles et les indicateurs

## Règle 1 : un lot avance quand une preuve le dit

Cette règle évite l'avancement « à l'impression » : le même lot annoncé à 80 % pendant six semaines. Pour chaque lot, on choisit **avant de commencer** une des trois façons de compter :

- **0/100** : rien tant que le lot n'est pas fini. Pour les lots d'un mois au plus ;
- **50/50** : la moitié au démarrage, l'autre à la fin. Pour les lots d'un à deux mois ;
- **jalons pondérés** : chaque jalon du lot a une part fixée à l'avance. Pour les lots longs.

Notons $b_i$ le budget du lot $i$ et $q_i$ la part terminée, entre 0 et 1. La valeur acquise est la somme :

$$EV = \sum_i b_i \times q_i$$

![Quatre lots de 120 k€, terminés à 100 %, 50 %, 20 % et 0 %, donnent une valeur acquise de 204 k€](img/evm-valorisation.svg)

**Ce que cela représente.**

- **Données.** Quatre lots de 120 k€ : le premier est fini, le deuxième vaut 50 %, le troisième 20 %, le dernier n'a pas commencé.
- **Résultat.** $EV = 120 + 60 + 24 + 0 = 204$ k€.
- **Interprétation.** Le matériel électrique du lot 3 est livré et payé. Il ne compte pourtant que pour 24 k€, car deux jalons sur dix seulement sont franchis.

## Règle 2 : lire le coût et le délai ensemble

Cette règle évite de se rassurer avec un seul chiffre. Un projet peut être à l'heure et trop cher, ou bon marché parce qu'il n'avance pas. On calcule donc deux **écarts**, en euros :

$$CV = EV - AC$$

$$SV = EV - PV$$

$CV$ est l'écart de coût (*cost variance*) et $SV$ l'écart de délai (*schedule variance*). Un écart négatif est une mauvaise nouvelle.

Un écart de 18 k€ est grave sur un petit projet, et négligeable sur un grand. Pour comparer, on divise : ce sont les **indices**, sans unité :

$$CPI = \frac{EV}{AC}$$

$$SPI = \frac{EV}{PV}$$

$CPI$ est l'indice de coût (*cost performance index*) et $SPI$ l'indice de délai (*schedule performance index*). Le repère est 1 : en dessous, le projet fait moins bien que prévu.

![Deux panneaux : les écarts en k€ pour PV 240, EV 204 et AC 222, soit SV = −36 et CV = −18 ; les indices CPI = 0,92 et SPI = 0,85 sous le repère 1](img/evm-indicateurs.svg)

**Ce que cela représente.**

- **Données.** $PV = 240$, $EV = 204$ et $AC = 222$ k€.
- **Résultat.** $CV = -18$ k€, $SV = -36$ k€, $CPI \approx 0{,}92$ et $SPI = 0{,}85$.
- **Interprétation.** Chaque euro dépensé a produit 0,92 € de travail. Et 15 % du travail prévu à cette date manque encore. Le retard est plus grave que le surcoût.

## Règle 3 : prévoir le coût final, et dire avec quelle hypothèse

Cette règle évite de découvrir le dépassement à la fin. Si l'argent continue à produire au même rendement, le **coût final estimé** est :

$$EAC = \frac{BAC}{CPI}$$

Son sigle vient de *estimate at completion*. Ce qu'il reste à payer s'appelle le **reste à dépenser** (*estimate to complete*) :

$$ETC = EAC - AC$$

**Ce que cela représente.**

- **Données.** $BAC = 480$ k€, $AC = 222$ k€ et $CPI = 204/222$.
- **Résultat.** $EAC = 480 \times 222/204 \approx 522$ k€ et $ETC \approx 522 - 222 = 300$ k€.
- **Interprétation.** Le projet dépassera son budget de 42 k€ si rien ne change. On le sait au mois 4, quatre mois avant la fin.

Cette formule suppose que la cause de la dérive est toujours là. Si elle a disparu, le reste du travail coûte son prix prévu :

$$EAC = AC + (BAC - EV)$$

On écrit toujours l'hypothèse à côté du résultat. L'exercice 4 montre comment choisir.

![La dépense constatée, 222 k€ au mois 4, prolongée au même rendement jusqu'à 522 k€ au mois 8, au-dessus du budget de 480 k€](img/evm-previsions.svg)

**Sur le graphe.**

- **Trait plein orange.** La dépense mesurée, jusqu'au mois 4.
- **Pointillés orange.** La dépense prévue si le rendement reste le même.
- **Interprétation.** La courbe orange dépasse la ligne verte du budget un peu après le mois 7. Attendre de le voir dans les factures ferait perdre trois mois.

::: demonstration Le coût final à rendement constant

**Données.** Un projet de budget $BAC$. À la date du point, on a acquis $EV$ et dépensé $AC$, tous deux non nuls. L'indice de coût vaut $CPI = EV/AC$.

**On cherche.** Le coût final $EAC$ si le rendement ne change plus.

**Raisonnement.** Démonstration directe. On ajoute au coût déjà payé le coût du travail qui reste.

Le travail restant vaut $BAC - EV$ au prix du budget. Un euro dépensé produit $CPI$ euro de travail, donc ce reste coûte $(BAC - EV)/CPI$.

:::: calcul Simplifier le coût final

- [4] On ajoute le coût déjà payé :

  $$EAC = AC + \frac{BAC - EV}{CPI}$$

- [3] On sépare la fraction en deux :

  $$EAC = AC + \frac{BAC}{CPI} - \frac{EV}{CPI}$$

- [4] Comme $CPI = EV/AC$, on a $EV/CPI = AC$ :

  $$EAC = AC + \frac{BAC}{CPI} - AC$$

- [1] Les deux termes $AC$ s'annulent :

  $$EAC = \frac{BAC}{CPI}$$

::::

**Conclusion.** À rendement constant, le coût final est le budget divisé par l'indice de coût, en euros. Si $CPI$ vaut 1, on retrouve exactement le budget.

**Source.** [GAO, *Cost Estimating and Assessment Guide*, 2020, partie « Earned Value Management »](https://www.energy.gov/sites/default/files/2024-08/gao-20-195g.pdf)

:::

## Règle 4 : tester la promesse « on finira au budget »

Cette règle évite les promesses que personne ne calcule. On compare le travail qui reste à l'argent qui reste. Leur quotient est le rendement qu'il faudrait à partir d'aujourd'hui :

$$TCPI = \frac{BAC - EV}{BAC - AC}$$

Son sigle vient de *to-complete performance index*. On le compare au rendement déjà obtenu.

**Ce que cela représente.**

- **Données.** $BAC = 480$, $EV = 204$ et $AC = 222$ k€.
- **Résultat.** $TCPI = 276/258 \approx 1{,}07$.
- **Interprétation.** Il faudrait produire 1,07 € par euro, alors que le projet en produit 0,92. La promesse ne tient pas sans un changement réel.

Le guide américain du GAO donne un repère pratique. Quand $TCPI$ dépasse $CPI$ de plus de 0,05, la prévision est trop optimiste.

## Règle 5 : mesurer le retard en semaines, pas seulement avec l'indice

Cette règle évite un faux retour à la normale. À la fin du projet, tout le travail est acquis : $EV = PV = BAC$. L'indice $SPI$ vaut alors 1, **même si le projet finit avec deux mois de retard**.

On cherche donc à quelle date le travail acquis aujourd'hui était prévu. Le mois $k$ est le dernier où la valeur planifiée ne dépasse pas $EV$. On ajoute la part du mois suivant :

$$T_a = k + \frac{EV - PV_k}{PV_{k+1} - PV_k}$$

Le retard est l'écart entre la date du point et $T_a$.

**Ce que cela représente.**

- **Données.** On est au mois 4, avec $EV = 204$ k€. Le plan prévoyait 165 k€ au mois 3 et 240 k€ au mois 4.
- **Résultat.** $T_a = 3 + (204 - 165)/(240 - 165) = 3{,}52$, donc un retard de $4 - 3{,}52 = 0{,}48$ mois.
- **Interprétation.** Le projet a environ deux semaines de retard. Le client comprend cette phrase bien mieux que « SPI de 0,85 ».

![Le travail prévu et le travail acquis en k€ par mois : les 204 k€ acquis au mois 4 étaient prévus au mois 3,52, soit 0,48 mois de retard](img/evm-retard-mois.svg)

**Sur le graphe.**

- **Ligne grise.** On part de l'acquis du mois 4 et on va vers la gauche jusqu'à la courbe du plan.
- **Trait rouge.** La distance entre les deux dates : c'est le retard.
- **Interprétation.** Les écarts en euros se lisent de haut en bas. Le retard en temps se lit de gauche à droite.

## Tableau des symboles et des termes

| Symbole ou terme | Signification | Exemple sur le chantier |
|---|---|---|
| Lot | partie du travail qui a un budget et une fin | montage mécanique : 120 k€ |
| $BAC$ | budget total | 480 k€ |
| $PV$ | valeur planifiée à la date du point | 240 k€ |
| $EV$ | valeur acquise à la date du point | 204 k€ |
| $AC$ | coût réel à la date du point | 222 k€ |
| $b_i$, $q_i$ | budget d'un lot, part terminée de ce lot | 120 k€ et 0,5 |
| $CV$, $SV$ | écarts de coût et de délai, en euros | −18 et −36 k€ |
| $CPI$, $SPI$ | indices de coût et de délai, sans unité | 0,92 et 0,85 |
| $EAC$, $ETC$ | coût final estimé, reste à dépenser | 522 et 300 k€ |
| $TCPI$ | rendement nécessaire pour finir au budget | 1,07 |
| $T_a$ | date où le travail acquis était prévu, en mois | 3,52 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["PRINCE2<br/>lots, étapes, tolérances"] --> V["Valeur acquise<br/>mesurer et prévoir"]
    V --> E["Estimation<br/>mieux chiffrer le prochain projet"]
    V --> R["Risques<br/>payer l'imprévu"]
    V --> PO["Portefeuille<br/>comparer les projets"]
```

[PRINCE2](../fil-1-predictif/prince2.md) découpe le projet en étapes et fixe une tolérance pour chacune. La valeur acquise dit si la prévision sort de cette tolérance, assez tôt pour prévenir le comité.

Les maillons suivants s'en servent :

- **[Estimation](estimation.md).** Un indice de coût de 0,92 vient parfois d'un budget trop optimiste au départ. Ce cours apprend à mieux le calculer.
- **[Risques et incertitudes](risques.md).** Il chiffre la réserve qui paiera une partie du dépassement.
- **[Portefeuille de projets](portefeuille.md).** Il compare des projets de tailles différentes grâce aux indices.

# Exemple travaillé

Une usine d'assemblage installe une ligne de production : 8 mois, budget de 480 k€, quatre lots de 120 k€. Les lots sont le génie civil, le montage mécanique, l'électricité avec l'automatisme, et les essais. On fait le point à la fin du mois 4.

**Étape 1, lire le plan.** Le planning donne le travail prévu, cumulé mois après mois :

| Mois | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Prévu (k€) | 40 | 95 | 165 | 240 | 315 | 385 | 440 | 480 |

Donc $PV = 240$ k€.

**Étape 2, mesurer.** Le génie civil est terminé. Le montage a franchi la moitié de ses jalons, l'électricité deux sur dix, et les essais n'ont pas commencé :

$$EV = 120 \times 1 + 120 \times 0{,}5 + 120 \times 0{,}2 + 120 \times 0 = 204 \text{ k€}$$

Les factures et les commandes fermes donnent $AC = 222$ k€.

**Étape 3, comparer.** Le coût : $CV = 204 - 222 = -18$ k€ et $CPI = 204/222 \approx 0{,}92$. Le délai : $SV = 204 - 240 = -36$ k€ et $SPI = 204/240 = 0{,}85$.

**Étape 4, prévoir.** À rendement constant, $EAC \approx 522$ k€ : 42 k€ de trop, soit près de 9 % du budget. Le retard vaut 0,48 mois.

**Étape 5, chercher la tendance.** Un mauvais mois peut être un accident. Voici les quatre points :

| Mois | Prévu (k€) | Acquis (k€) | Dépensé (k€) |
|---|---|---|---|
| 1 | 40 | 32 | 36 |
| 2 | 95 | 82 | 90 |
| 3 | 165 | 140 | 152 |
| 4 | 240 | 204 | 222 |

Ce programme calcule les indices de chaque mois, puis les prévisions. Remplacez les listes par celles d'un autre projet :

```python run
BUDGET = 480                       # k€
planned = [40, 95, 165, 240]
earned = [32, 82, 140, 204]
spent = [36, 90, 152, 222]


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


for month in range(len(planned)):
    cpi = earned[month] / spent[month]
    spi = earned[month] / planned[month]
    print(f"mois {month + 1} : CPI {fr(cpi)}, SPI {fr(spi)}")
final = BUDGET / cpi
needed = (BUDGET - earned[-1]) / (BUDGET - spent[-1])
print(f"coût final estimé : {fr(final, 1)} k€")
print(f"rendement nécessaire : {fr(needed)}")
```

L'indice de coût reste entre 0,89 et 0,92 depuis le début. La dérive est installée : l'hypothèse du rendement constant est la bonne.

![Les trois courbes du chantier jusqu'au mois 4, à 240, 204 et 222 k€, puis la dépense prolongée jusqu'à 522 k€ au lieu de 480](img/evm-courbe-s-exemple.svg)

**Sur le graphe.**

- **Mois 4.** Les trois montants de l'étape 2, l'un au-dessus de l'autre.
- **À droite.** Les deux arrivées : 480 k€ prévus, 522 k€ estimés.
- **Interprétation.** Les courbes s'écartent lentement. À l'œil, le mois 3 paraissait encore correct : les indices le disaient déjà.

**Étape 6, décider.** Le chef de projet va voir les deux lots en retard. Les pièces mécaniques arrivent tard et l'équipe de montage attend. Il prépare des options chiffrées pour le comité : c'est l'exercice 6.

# Pièges classiques

> **Piège classique** : prendre la dépense pour de l'avancement.
>
> **Copie fautive.** « 222 k€ dépensés sur 480, donc 46 % du travail est fait. »
>
> **Diagnostic.** Le travail terminé vaut 204 k€, soit 42,5 %. Les 18 k€ de différence sont un surcoût, pas de l'avancement.
>
> **Correction.** On divise toujours la valeur acquise par le budget, jamais la dépense.

> **Piège n°2** : compter l'avancement à l'impression.
>
> **Copie fautive.** « Le montage est à 75 %, l'équipe me l'a dit. »
>
> **Diagnostic.** L'acquis passe à $120 + 90 + 24 = 234$ k€ et l'indice de coût à $234/222 \approx 1{,}05$. Le projet paraît en avance sur son budget.
>
> **Correction.** On applique la façon de compter choisie au départ : ici, la moitié des jalons est franchie, donc 50 %.

> **Piège n°3** : se fier à l'indice de délai en fin de projet.
>
> **Copie fautive.** « Au mois 7, l'indice de délai vaut 0,98 : le retard est rattrapé. »
>
> **Diagnostic.** L'acquis vaut 430 k€. Le plan le prévoyait au mois 6,82 : il reste environ 5 jours de retard. L'indice, lui, finit toujours à 1.
>
> **Correction.** Après la moitié du projet, on suit le retard en semaines avec la règle 5.

> **Piège n°4** : mélanger des dates.
>
> **Copie fautive.** « Acquis à fin avril : 204 k€. Dépensé à fin mars : 152 k€. Indice de coût : 1,34. »
>
> **Diagnostic.** Un mois de factures manque. Le vrai indice vaut 0,92.
>
> **Correction.** On arrête les trois montants le même jour, et on compte aussi les travaux faits mais pas encore facturés.

> **Piège n°5** : faire la moyenne des indices de plusieurs lots.
>
> **Copie fautive.** « Un lot à 1,20 et un lot à 0,55 : en moyenne 0,87. »
>
> **Diagnostic.** Les deux lots n'ont pas dépensé la même somme. Une moyenne simple leur donne le même poids.
>
> **Correction.** On additionne les valeurs acquises, puis les coûts, et on divise une seule fois. L'exercice 5 montre que cela ne suffit pas encore.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le point d'un sous-projet

**Difficulté : 1/5**

On automatise un atelier d'usinage pour 120 k€. À la date du point, 60 k€ de travail étaient prévus, 48 k€ sont acquis et 55 k€ sont dépensés.

1. Calculer l'écart de coût et l'écart de délai, en k€.
2. Calculer l'indice de coût et l'indice de délai.
3. Dire en une phrase, sans sigle, où en est le sous-projet.

**Solution**

1. $CV = 48 - 55 = -7$ k€ et $SV = 48 - 60 = -12$ k€.

2. $CPI = 48/55 \approx 0{,}87$ et $SPI = 48/60 = 0{,}80$.

3. « Il manque un cinquième du travail prévu, et chaque euro dépensé n'a produit que 0,87 € de travail. »

![Exercice 1 : trois barres, 60 k€ prévus, 48 k€ acquis et 55 k€ dépensés ; écart de délai de −12 k€ et écart de coût de −7 k€](img/evm-ex1-graphe.svg)

**Sur le graphe.**

- **Barre du milieu.** La valeur acquise : on compare les deux autres avec elle.
- **Interprétation.** Comparer directement 55 et 60 ferait croire que l'on a économisé 5 k€. C'est l'erreur la plus courante en réunion.

## Exercice 2 — Compter avec des preuves

**Difficulté : 2/5**

Un atelier installe quatre machines. Chaque lot a sa façon de compter, choisie avant le début :

| Lot | Budget (k€) | Façon de compter | Situation | Annonce de l'équipe |
|---|---|---|---|---|
| A | 80 | 0/100 | terminé | 100 % |
| B | 100 | 50/50 | commencé | 70 % |
| C | 60 | 0/100 | commencé | 60 % |
| D | 90 | jalons : livraison 30 %, montage 50 %, essais 20 % | livraison et montage faits | 90 % |

Le coût réel est de 230 k€.

1. Calculer la valeur acquise avec les façons de compter prévues.
2. La calculer avec les annonces de l'équipe.
3. Calculer l'indice de coût dans les deux cas.
4. Que penserait la direction avec le second chiffre ?

**Solution**

1. A compte en entier, B pour moitié, C pour rien et D pour $0{,}3 + 0{,}5 = 0{,}8$ :

$$EV = 80 + 50 + 0 + 72 = 202 \text{ k€}$$

2. Avec les annonces : $80 + 70 + 36 + 81 = 267$ k€.

3. $202/230 \approx 0{,}88$ avec les preuves, et $267/230 \approx 1{,}16$ avec les annonces.

4. Que chaque euro produit 1,16 € de travail, alors qu'il n'en produit que 0,88. Elle pourrait même retirer de l'argent au projet.

![Exercice 2 : valeur acquise de 202 k€ avec les règles, 267 k€ à l'impression, pour un coût réel de 230 k€](img/evm-pourcentages.svg)

**Sur le graphe.**

- **Ligne grise.** Le coût réel. Une barre plus haute donne un bon indice, une barre plus basse un mauvais.
- **Interprétation.** La façon stricte compte un peu trop peu, par exemple pour le lot C. L'erreur est petite et elle disparaît à la fin du lot. Une impression peut rester fausse jusqu'au bout.

## Exercice 3 — La réserve suffira-t-elle ?

**Difficulté : 3/5**

Un contrat d'entretien de machines a un budget de 260 k€ et une réserve de 13 k€ pour les imprévus. À mi-parcours, 130 k€ de travail étaient prévus, 110 k€ sont acquis et 128 k€ sont dépensés.

1. Calculer l'indice de coût.
2. Calculer le coût final estimé à rendement constant, et le reste à dépenser.
3. Le budget et la réserve suffisent-ils ensemble ?
4. Quelle part du dépassement la réserve paie-t-elle ?

**Solution**

1. $CPI = 110/128 \approx 0{,}86$.

2. On garde la fraction exacte pour ne pas arrondir deux fois :

$$EAC = 260 \times \frac{128}{110} \approx 302{,}5 \text{ k€}$$

   Le reste à dépenser vaut $302{,}5 - 128 = 174{,}5$ k€.

3. Non. Budget et réserve font $260 + 13 = 273$ k€ : il manque $302{,}5 - 273 = 29{,}5$ k€.

4. Le dépassement vaut $302{,}5 - 260 = 42{,}5$ k€. La réserve en paie $13/42{,}5 \approx 31$ %.

![Exercice 3 : la dépense de 128 k€ à mi-parcours, prolongée jusqu'à 302,5 k€, passe au-dessus du budget de 260 k€ vers 88 % du parcours](img/evm-ex2-graphe.svg)

**Sur le graphe.**

- **Pointillés orange.** La dépense à rendement constant. Elle croise le budget vers 88 % du parcours.
- **Zone rouge.** Les 42,5 k€ de dépassement.
- **Interprétation.** Avant 88 %, aucune facture ne montre le problème. Le calcul le montre à 50 %, quand on peut encore renégocier.

## Exercice 4 — Incident passé ou rendement installé ?

**Difficulté : 3/5**

Un projet de convoyeur a un budget de 300 k€. On a acquis 120 k€ et dépensé 150 k€. Sur ces 150 k€, 24 k€ viennent d'une pièce cassée pendant le transport. Elle est remplacée, et l'incident ne peut pas se reproduire.

1. Calculer le coût final si le rendement constaté continue (hypothèse A).
2. Le calculer si le reste du travail coûte son budget (hypothèse B).
3. Calculer l'indice de coût **sans** l'incident, puis le coût final avec ce rendement (hypothèse C).
4. Quelle hypothèse présenter ? Justifier.

**Solution**

1. $CPI = 120/150 = 0{,}8$, donc $EAC = 300/0{,}8 = 375$ k€.

2. $EAC = 150 + (300 - 120) = 330$ k€.

3. Sans l'incident, le coût est de $150 - 24 = 126$ k€ et le rendement de $120/126 \approx 0{,}952$. Le travail restant coûte $180 \times 126/120 = 189$ k€ :

$$EAC = 150 + 189 = 339 \text{ k€}$$

4. **L'hypothèse C.** L'hypothèse A répète l'incident jusqu'à la fin. L'hypothèse B oublie que le projet perdait déjà 5 % avant lui.

![Exercice 4 : coûts finaux de 375 k€ à rendement constaté, 330 k€ si le reste tient son budget et 339 k€ sans l'incident, pour un budget de 300 k€](img/evm-hypotheses.svg)

**Sur le graphe.**

- **Trois barres.** Le même projet, le même jour : 45 k€ d'écart entre les prévisions.
- **Interprétation.** Le calcul est facile, l'hypothèse ne l'est pas. On demande donc toujours : « la cause est-elle encore là ? »

## Exercice 5 — Un total qui rassure à tort

**Difficulté : 4/5**

Un projet compte deux lots :

| Lot | Budget (k€) | Acquis (k€) | Dépensé (k€) |
|---|---|---|---|
| A, mécanique | 400 | 300 | 250 |
| B, logiciel | 200 | 60 | 110 |

1. Calculer l'indice de coût du projet entier. Que semble-t-il dire ?
2. Calculer l'indice de coût de chaque lot.
3. Calculer le coût final de chaque lot à rendement constant, puis leur somme.
4. Comparer avec le coût final calculé sur le projet entier. Expliquer l'écart.

**Solution**

1. $CPI = (300 + 60)/(250 + 110) = 360/360 = 1$. Le projet semble coûter exactement ce qui était prévu.

2. Lot A : $300/250 = 1{,}2$. Lot B : $60/110 \approx 0{,}55$.

3. Lot A : $400/1{,}2 \approx 333$ k€. Lot B : $200 \times 110/60 \approx 367$ k€. La somme vaut 700 k€.

4. Sur le projet entier, on trouve $600/1 = 600$ k€ : 100 k€ de moins. Les économies du lot A cachent les pertes du lot B. Or A est presque fini, et il reste à B 140 k€ de travail à faire avec un mauvais rendement.

![Exercice 5 : budget et coût final estimé, lot par lot : 400 et 333 k€ pour A, 200 et 367 k€ pour B, 600 et 700 k€ pour la somme](img/evm-deux-lots.svg)

**Sur le graphe.**

- **Lot A.** La barre orange est plus basse que la bleue : il finira sous son budget.
- **Lot B.** Elle est presque deux fois plus haute.
- **Interprétation.** On calcule toujours la prévision lot par lot, puis on additionne. Le total sert à résumer, pas à surveiller.

## Exercice 6 — Choisir devant le comité

**Difficulté : 4/5**

On reprend le chantier de l'exemple, au mois 4 : budget de 480 k€, 204 k€ acquis, 222 k€ dépensés. Le directeur affirme : « On finira au budget en serrant un peu. » Trois options sont possibles :

- **Option A.** Ne rien changer.
- **Option B.** Payer 12 k€ pour sécuriser les livraisons et renforcer le montage. Le rendement du reste remonterait à 1.
- **Option C.** Reporter à l'an prochain 40 k€ d'essais facultatifs, sans changer le rendement. Le client doit être d'accord.

1. Calculer le rendement nécessaire pour finir au budget. La phrase du directeur est-elle réaliste ?
2. Calculer le coût final de chaque option.
3. Calculer le coût final si l'on choisit B et C ensemble.
4. Que proposer au comité ?

**Solution**

1. $TCPI = (480 - 204)/(480 - 222) = 276/258 \approx 1{,}07$. L'écart avec 0,92 vaut 0,15 : trois fois le repère de 0,05. La phrase n'est pas réaliste.

2. On ajoute à ce qui est payé le coût du travail restant :

| Option | Calcul (k€) | Coût final (k€) |
|---|---|---|
| A | $222 + 276 \times 222/204$ | 522 |
| B | $222 + 12 + 276$ | 510 |
| C | $222 + 236 \times 222/204$ | 479 |

3. $222 + 12 + 236 = 470$ k€.

4. **B et C ensemble, si le client accepte le report.** Le projet finit à 470 k€, avec 10 k€ d'avance. Si le client refuse, on choisit B et on demande tout de suite 30 k€ de budget.

![Exercice 6 : le chantier placé à 0,92 en coût et 0,85 en délai, dans la zone où les deux sont dégradés, avec le coût final de 522 k€ et le rendement nécessaire de 1,07](img/evm-ex3-graphe.svg)

**Sur le graphe.**

- **Point orange.** Il est sous 1 pour le coût et pour le délai.
- **À droite.** Les deux nombres à donner au comité : où l'on va, et l'effort que demande la promesse.
- **Interprétation.** L'option C fait baisser le coût parce que l'on fait moins de travail. Il faut le dire clairement : le client reçoit moins cette année.

## Exercice 7 — Prévoir la date de fin (exercice pivot : moindres carrés)

**Difficulté : 5/5**

On garde le chantier de l'exemple. La valeur acquise vaut 32, 82, 140 et 204 k€ à la fin des mois 1 à 4. La fin est prévue au mois 8, et chaque semaine de retard entamée coûte 5 k€. Un mois compte $52/12$ semaines.

On cherche la droite qui passe au plus près des quatre points, d'équation $y = a\,x + b$.

1. Calculer la moyenne des mois $\bar{x}$ et celle des valeurs acquises $\bar{y}$.
2. Calculer $a$ et $b$.
3. À quel mois la droite atteint-elle 480 k€ ?
4. Calculer le retard en semaines, puis la pénalité.
5. Un renfort de 4 k€ par mois, du mois 5 au mois 8, permettrait de finir à l'heure. Quelle cadence faut-il alors tenir ? Faut-il payer ce renfort ?

**Rappel.** [Moindres carrés](../../mathematiques/fil-5-algorithmique/moindres-carres.md) : la droite qui rend minimale la somme des carrés des écarts a pour pente :

$$a = \frac{\sum_i (x_i - \bar{x})(y_i - \bar{y})}{\sum_i (x_i - \bar{x})^2}$$

Elle passe par le point moyen, donc $b = \bar{y} - a\,\bar{x}$.

**Solution**

1. $\bar{x} = 10/4 = 2{,}5$ et $\bar{y} = 458/4 = 114{,}5$ k€.

2. On range les écarts dans un tableau :

| Mois | $x_i - \bar{x}$ | $y_i - \bar{y}$ | Produit | Carré de $x_i - \bar{x}$ |
|---|---|---|---|---|
| 1 | −1,5 | −82,5 | 123,75 | 2,25 |
| 2 | −0,5 | −32,5 | 16,25 | 0,25 |
| 3 | 0,5 | 25,5 | 12,75 | 0,25 |
| 4 | 1,5 | 89,5 | 134,25 | 2,25 |
| Somme | | | 287 | 5 |

   Donc $a = 287/5 = 57{,}4$ k€ par mois et $b = 114{,}5 - 57{,}4 \times 2{,}5 = -29$ k€.

3. On résout $57{,}4\,x - 29 = 480$ : $x = 509/57{,}4 \approx 8{,}87$ mois.

4. Le retard vaut $0{,}87 \times 52/12 \approx 3{,}8$ semaines, donc 4 semaines entamées : $4 \times 5 = 20$ k€.

5. Il reste 276 k€ de travail en 4 mois : $276/4 = 69$ k€ par mois, soit 20 % de plus que 57,4. Le renfort coûte $4 \times 4 = 16$ k€, moins que la pénalité.

**Décision.** On paie le renfort, et on vérifie dès le mois 5 que l'acquis atteint $204 + 69 = 273$ k€. Sinon, on refait le calcul.

Ce programme refait la prévision. Ajoutez la valeur du mois 5 à la liste :

```python run
import math

TOTAL, PLANNED_END, PENALTY = 480, 8, 5        # k€, mois, k€ par semaine
earned = [32, 82, 140, 204]


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


months = list(range(1, len(earned) + 1))
mean_x = sum(months) / len(months)
mean_y = sum(earned) / len(earned)
products = [(x - mean_x) * (y - mean_y) for x, y in zip(months, earned)]
slope = sum(products) / sum((x - mean_x) ** 2 for x in months)
end = mean_x + (TOTAL - mean_y) / slope
weeks = max(0, math.ceil((end - PLANNED_END) * 52 / 12))
print(f"cadence : {fr(slope, 1)} k€ par mois")
print(f"fin estimée : mois {fr(end)}")
print(f"pénalité : {weeks * PENALTY} k€")
```

![Exercice 7 : les quatre valeurs acquises, la droite des moindres carrés prolongée jusqu'à la fin : elle atteint 480 k€ au mois 8,87 au lieu du mois 8](img/evm-fin-estimee.svg)

**Sur le graphe.**

- **Points orange.** Les quatre mesures, presque alignées.
- **Pointillés bleus.** La droite prolongée jusqu'à 480 k€.
- **Interprétation.** La droite suppose une cadence constante. Beaucoup de projets ralentissent à la fin, pendant les essais : 8,87 est donc plutôt une date optimiste.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. « Nous avons dépensé moins que prévu à cette date, donc le projet va bien. » Vrai ou faux ? Justifiez par une phrase.
2. Un lot de 50 k€ est compté en 0/100. Il est commencé et presque fini. Quelle est sa valeur acquise ?
3. On a acquis 90 k€ et dépensé 100 k€. Calculez l'indice de coût.
4. Avec cet indice de la question 3, quel sera le coût final d'un projet dont le budget est de 270 k€, si le rendement ne change pas ?
5. Un projet a fini avec deux mois de retard. Combien vaut son indice de délai au dernier jour ?

**Solution**

1. **Faux : on a peut-être dépensé moins parce que le travail n'avance pas.** Il faut comparer avec la valeur acquise. À revoir : [Trois montants, une seule date](#trois-montants-une-seule-date).
2. **0 k€.** En 0/100, un lot ne compte que lorsqu'il est fini. À revoir : [Règle 1](#regle-1-un-lot-avance-quand-une-preuve-le-dit).
3. **0,9.** $90/100 = 0{,}9$. À revoir : [Règle 2](#regle-2-lire-le-cout-et-le-delai-ensemble).
4. **300 k€.** $270/0{,}9 = 300$. À revoir : [Règle 3](#regle-3-prevoir-le-cout-final-et-dire-avec-quelle-hypothese).
5. **1.** Tout le travail est acquis, donc $EV = PV$. Il faut mesurer le retard en semaines. À revoir : [Règle 5](#regle-5-mesurer-le-retard-en-semaines-pas-seulement-avec-l-indice).

## L'essentiel

- Dépenser n'est pas avancer. On compte le travail terminé au prix du budget, avec des preuves :
  - $\boldsymbol{EV = \sum_i b_i \times q_i}$
- La valeur acquise est dans les deux comparaisons. Un écart négatif est une mauvaise nouvelle :
  - $\boldsymbol{CV = EV - AC}$ pour le coût
  - $\boldsymbol{SV = EV - PV}$ pour le délai
- Les indices permettent de comparer des projets. Le repère est 1 :
  - $\boldsymbol{CPI = \dfrac{EV}{AC}}$
  - $\boldsymbol{SPI = \dfrac{EV}{PV}}$
- À rendement constant, on prévoit le coût final, en écrivant l'hypothèse :
  - $\boldsymbol{EAC = \dfrac{BAC}{CPI}}$
- Pour finir au budget, il faudrait le rendement suivant :
  - $\boldsymbol{TCPI = \dfrac{BAC - EV}{BAC - AC}}$
- On calcule lot par lot, et le retard se dit en semaines.
- Image mentale : sur l'autoroute, la jauge d'essence dit ce que vous avez consommé, les bornes disent où vous êtes. Il faut les deux pour savoir si vous arriverez sans refaire le plein.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Mesurer le travail fait | budget de chaque lot × part terminée, puis additionner | Règle 1 |
| Choisir comment compter un lot | court : 0/100 ; moyen : 50/50 ; long : jalons pondérés | Règle 1 |
| Savoir si je dépense trop | acquis − dépensé ; acquis ÷ dépensé, comparé à 1 | Règle 2 |
| Savoir si je suis en retard | acquis − prévu ; acquis ÷ prévu, comparé à 1 | Règle 2 |
| Prévoir le coût final, cause toujours là | budget ÷ indice de coût | Règle 3 |
| Prévoir le coût final, cause disparue | dépensé + travail restant au prix du budget | Règle 3 |
| Tester « on finira au budget » | travail restant ÷ argent restant, comparé à l'indice de coût + 0,05 | Règle 4 |
| Dire le retard en temps | chercher à quelle date le plan prévoyait l'acquis d'aujourd'hui | Règle 5 |
| Écarter un incident unique | retirer son coût pour calculer le rendement, le garder dans la dépense | Exercice 4 |
| Trouver un lot malade | calculer la prévision lot par lot, puis additionner | Exercice 5 |
| Prévoir la date de fin | droite des moindres carrés sur l'acquis, prolongée jusqu'au budget | Exercice 7 |

# Ressources et liens

## Sources du cours

- [GAO, *Cost Estimating and Assessment Guide*, GAO-20-195G, 2020 (PDF en anglais)](https://www.energy.gov/sites/default/files/2024-08/gao-20-195g.pdf) : façons de compter un lot, indices, coût final et repère de 0,05, parties « Earned Value Management ».

## Vidéos et liens

- [Programme du BUT Génie mécanique et productique, annexe 10 (PDF)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)
- [Vidéos : la valeur acquise, indices de coût et de délai (YouTube)](https://www.youtube.com/results?search_query=valeur+acquise+CPI+SPI+gestion+de+projet)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
