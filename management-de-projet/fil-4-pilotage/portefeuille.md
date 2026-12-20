---
id: Timmy-MGT-PIL-PORT-001
titre: Portefeuille de projets : choisir et arrêter avec des chiffres
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [industrie, portefeuille, gouvernance]
ordre: 4
resume: Une entreprise a toujours plus de projets que de personnes pour les mener. Le cours apprend à noter les projets, à garder ceux qui tiennent dans le temps disponible, à les suivre ensemble sur un seul tableau, et à arrêter celui qui coûte plus qu'il ne rapportera.
---

> **Fil rouge 4 (pilotage par la valeur)** · **Vient de** : [Valeur acquise](evm.md), [Risques et incertitudes](risques.md) · **Sert à** : [Approches hybrides](hybrides.md), [OKR et pilotage stratégique](okr.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R4.07 « Organisation et pilotage industriel » et, dans le parcours Management de process industriel, R4.MPI.12 « Management » ; référentiel du métier : PMBOK Guide 8e édition (PMI, 2025), domaine « gouvernance », et ISO 21502:2020

**À la fin de ce cours, vous saurez :**

- noter des projets différents pour pouvoir les comparer (exercice 1) ;
- vérifier que les équipes peuvent porter les projets choisis (exercice 2) ;
- calculer les indices de coût et de délai de tout un ensemble de projets (exercice 3) ;
- choisir la meilleure combinaison et partager une réserve (exercices 4, 5 et 7) ;
- décider d'arrêter un projet sans se laisser influencer par l'argent déjà dépensé (exercice 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les indicateurs](#les-regles-et-les-indicateurs), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## Trop de bons projets, pas assez de monde

Votre week-end a deux jours. Vous voulez repeindre la chambre, réparer la voiture, préparer un examen et voir des amis. Chaque idée est bonne. Si vous commencez tout, rien ne sera fini dimanche soir.

Une entreprise vit la même chose. Une usine de composants automobiles reçoit huit projets candidats pour l'année. Elle a six chefs de projet. Même avec un budget illimité, ils ne peuvent pas tout mener.

Gérer un **portefeuille de projets**, c'est choisir ceux que l'on fait, dans quel ordre, et lesquels on arrête. Un groupe de responsables s'en charge : le **comité d'investissement**.

```mermaid
flowchart TB
    V["Idées"] --> N["Noter<br/>les projets chiffrés"]
    N --> S{"Note<br/>suffisante ?"}
    S -->|non| V
    S -->|oui| C{"Reste-t-il<br/>du temps ?"}
    C -->|non| W["En attente"]
    C -->|oui| P["Projets en cours"]
    P --> R{"Vaut-il encore<br/>son coût ?"}
    R -->|oui| P
    R -->|non| K["Arrêt"]
```

![Du vivier au portefeuille : 32 idées, 8 dossiers notés, 6 au-dessus du seuil de 3,00, 5 admis dans la capacité de 2 400 jours-homme ; le projet G attend](img/portefeuille-entonnoir.svg)

**Sur le schéma.**

- **De haut en bas.** Trois filtres : un dossier chiffré, une note suffisante, du temps disponible.
- **Interprétation.** De 32 idées, il reste 5 projets. Les autres ne sont pas perdus : ils seront revus à la prochaine réunion.

::: facile
Beaucoup de projets sont bons.
Il n'y a pas assez de personnes pour tout faire.
Il faut donc choisir.
5 projets finis valent mieux que 8 projets commencés.
:::

## Projet, programme, portefeuille

- **Projet** : un but, un chef, un budget, une date de fin.
- **Programme** : plusieurs projets liés par le même but. Ici, les projets A, C et E modernisent la même ligne. Il faut les coordonner.
- **Portefeuille** : tous les projets que l'entreprise paie, liés ou non.

Un projet peut être très bien mené et rester un mauvais choix. Il finit à l'heure, au bon prix, mais il a occupé les personnes dont un projet plus utile avait besoin.

![Le portefeuille contient cinq projets, dont trois réunis dans le programme « Atelier du futur » ; B et D sont isolés, et G attend](img/portefeuille-hierarchie.svg)

**Sur le schéma.**

- **Cadre bleu.** Le programme : trois projets qui partagent la même ligne de production.
- **Cadre violet.** Le portefeuille : il contient le programme et les projets isolés.
- **Interprétation.** Le chef de projet demande « fait-on bien le projet ? ». Le comité demande « fait-on les bons projets ? ».

::: facile
Un **projet** a un but et un chef.
Un **programme** réunit des projets liés.
Un **portefeuille** réunit tous les projets de l'entreprise.
:::

## Quand cette méthode aide, quand elle gêne

| Situation | Le portefeuille… | Quoi faire |
|---|---|---|
| Plus de projets que de personnes | **aide** : il oblige à choisir | noter, puis remplir le temps disponible |
| Projets qui ont besoin des mêmes spécialistes | **aide** : il montre où ça bloque | compter le temps de chaque métier |
| Deux ou trois petits projets | **gêne** : la méthode prend plus de temps qu'elle n'en sauve | en parler ensemble, sans notes |
| Projet imposé par la loi ou la sécurité | **ne décide pas** | le faire d'abord, puis répartir le temps qui reste |
| Note modifiée jusqu'à obtenir le résultat voulu | **gêne** : le calcul cache une préférence | fixer les règles avant de noter |

::: facile
Une note aide à discuter.
Elle ne décide pas à votre place.
Un projet obligatoire passe avant les notes.
:::

# Les règles et les indicateurs

## Règle 1 : compter le temps disponible avant de dire oui

Cette règle évite d'accepter huit projets et d'en finir deux. On compte le travail en **jours-homme** : le travail d'une personne pendant une journée. La **capacité** est le temps que les équipes peuvent donner :

$$C = \text{nombre de personnes} \times \text{jours disponibles par personne}$$

Les projets choisis tiennent si la somme de leurs charges $c_i$ ne dépasse pas la capacité :

$$\sum_i c_i \leq C$$

Ici, chaque chef de projet dirige une équipe qui fournit 400 jours-homme par an.

![Les six projets bien notés demandent 3 120 jours-homme ; la capacité s'arrête à 2 400 : il en manque 720](img/portefeuille-capacite.svg)

**Ce que cela représente.**

- **Données.** Six équipes de 400 jours-homme. Les projets bien notés demandent 620, 540, 480, 420, 300 et 760 jours-homme.
- **Résultat.** $C = 6 \times 400 = 2\,400$, pour une demande de 3 120 jours-homme.
- **Interprétation.** Il manque 720 jours-homme. Un budget plus gros n'y change rien tout de suite : au moins un projet doit attendre.

Un total ne suffit pas toujours. 400 jours de mécanicien ne remplacent pas 400 jours d'automaticien. On refait donc le calcul pour chaque métier rare : c'est l'exercice 2.

## Règle 2 : noter tous les projets avec les mêmes critères

Cette règle évite que gagne celui qui parle le mieux. Le comité choisit quelques critères, et donne à chacun un poids $p_i$. La somme des poids vaut 1. Chaque projet reçoit une note $n_i$ de 1 à 5 sur chaque critère. Son **score** est :

$$S = \sum_i p_i \times n_i$$

C'est la même chose qu'une moyenne avec coefficients à l'école. Un projet entre dans la discussion s'il dépasse un **seuil**, ici 3,00.

| Projet | Stratégie (0,35) | Gain (0,30) | Urgence (0,20) | Risque maîtrisé (0,15) | Score |
|---|---|---|---|---|---|
| A, ligne de conditionnement | 5 | 4 | 5 | 2 | **4,25** |
| B, soudure automatisée | 4 | 4 | 3 | 3 | **3,65** |
| E, robot de palettisation | 4 | 5 | 2 | 2 | **3,60** |
| D, extension du stockage | 3 | 3 | 4 | 4 | **3,35** |
| C, traçabilité numérique | 4 | 3 | 2 | 4 | **3,30** |
| G, produit pour l'export | 5 | 3 | 1 | 1 | **3,00** |
| F, logiciel de maintenance | 2 | 3 | 3 | 5 | 2,95 |
| H, rénovation des bureaux | 1 | 1 | 2 | 5 | 1,80 |

![Scores des huit projets, de A à 4,25 jusqu'à H à 1,80 ; F et H sont sous le seuil de 3,00, G est juste dessus](img/portefeuille-score.svg)

**Ce que cela représente.**

- **Données.** Les notes de A : 5, 4, 5 et 2, avec les poids 0,35, 0,30, 0,20 et 0,15.
- **Résultat.** $S_A = 5 \times 0{,}35 + 4 \times 0{,}30 + 5 \times 0{,}20 + 2 \times 0{,}15 = 4{,}25$.
- **Interprétation.** A est nettement devant. Entre G (3,00) et F (2,95), l'écart est trop petit pour décider seul : une note discutée d'un point inverse l'ordre.

Les poids sont un **choix**, pas une mesure. On les fixe en début d'année, avant de connaître les projets.

## Règle 3 : regarder le risque à part

Cette règle évite qu'un score moyen cache un pari dangereux. On place chaque projet sur un graphique : le risque vers la droite, la valeur attendue vers le haut. La **valeur attendue** est ce que le projet devrait rapporter, en milliers d'euros.

Deux projets de même score peuvent être très différents : l'un sûr et modeste, l'autre risqué et très rentable.

![Valeur et risque des huit projets : C est sûr et utile, A, B, E et G rapportent beaucoup avec du risque, D, F et H sont petits et sûrs, aucun projet n'est à la fois risqué et peu utile](img/portefeuille-matrice.svg)

**Sur le graphe.**

- **En haut à gauche.** Beaucoup de valeur, peu de risque : on fait d'abord. Il n'y a que C.
- **En haut à droite.** Beaucoup de valeur, mais un vrai risque : A, B, E et G. On en accepte quelques-uns, pas tous la même année.
- **En bas à droite.** Peu de valeur et beaucoup de risque : on refuse.
- **Interprétation.** Un portefeuille équilibré contient des projets sûrs et quelques paris. Un portefeuille sans aucun pari ne prépare pas l'avenir.

## Règle 4 : pour arrêter, regarder seulement devant soi

Cette règle évite de dépenser encore parce qu'on a déjà beaucoup dépensé. L'argent déjà payé est un **coût irrécupérable** : on ne le récupère ni en continuant, ni en arrêtant. Il ne peut donc pas aider à choisir.

On compare ce qui reste à venir dans les deux cas :

$$\text{solde}_{\text{continuer}} = V - (EAC - AC)$$

$$\text{solde}_{\text{arrêter}} = R - F$$

$V$ est la valeur attendue, réévaluée aujourd'hui. $EAC$ est le coût final prévu et $AC$ le coût déjà payé, comme dans le cours [Valeur acquise](evm.md). $R$ est la revente du matériel, $F$ le coût de fermeture. On garde le plus grand solde.

![Projet S : 380 k€ déjà dépensés, 860 k€ encore à dépenser pour une valeur de 500 k€ ; continuer donne moins 360 k€, arrêter donne plus 50 k€](img/portefeuille-seuil-kill.svg)

**Ce que cela représente.**

- **Données.** Le projet S était prévu à 620 k€. Il a coûté 380 k€ pour 190 k€ de travail fait, donc $CPI = 0{,}5$ et $EAC = 620/0{,}5 = 1\,240$ k€. Le marché a chuté : $V = 500$ k€. Fermer coûte 40 k€, revendre rapporte 90 k€.
- **Résultat.** Continuer : $500 - (1\,240 - 380) = -360$ k€. Arrêter : $90 - 40 = +50$ k€.
- **Interprétation.** Arrêter vaut 410 k€ de mieux. Cela libère aussi 480 jours-homme pour un projet en attente.

Arrêter un projet est une décision normale de gestion. Le responsable du projet n'est pas forcément en faute : ici, c'est le marché qui a changé.

## Règle 5 : additionner avant de diviser

Cette règle évite une moyenne trompeuse. Pour connaître l'état de l'ensemble, on additionne les montants de tous les projets, puis on calcule l'indice :

$$CPI_{\text{port}} = \frac{\sum_i EV_i}{\sum_i AC_i}$$

$$SPI_{\text{port}} = \frac{\sum_i EV_i}{\sum_i PV_i}$$

$EV$ est la valeur du travail fait, $AC$ son coût réel, $PV$ la valeur du travail prévu à cette date.

La moyenne simple des indices donne la même importance à un projet de 100 k€ et à un projet de 1 M€.

::: demonstration L'indice de l'ensemble est une moyenne avec coefficients

**Données.** Pour chaque projet $i$, une valeur acquise $EV_i$ et un coût réel $AC_i > 0$.

**On cherche.** Le lien entre l'indice de l'ensemble et les indices $CPI_i$ des projets.

**Raisonnement.** Démonstration directe : on remplace chaque valeur acquise à l'aide de la définition de l'indice.

:::: calcul Faire apparaître les coefficients

- [3] La définition $CPI_i = EV_i / AC_i$ donne :

  $$EV_i = CPI_i \times AC_i$$

- [4] On remplace dans l'indice de l'ensemble :

  $$CPI_{\text{port}} = \frac{\sum_i CPI_i \times AC_i}{\sum_i AC_i}$$

- [1] On pose $w_i = AC_i / \sum_j AC_j$, la part du projet $i$ dans les dépenses :

  $$CPI_{\text{port}} = \sum_i w_i \times CPI_i$$

::::

**Conclusion.** L'indice de l'ensemble, sans unité, est la moyenne des indices, avec pour coefficient la part de chaque projet dans les dépenses. Un gros projet compte donc plus qu'un petit.

**Source.** [GAO, *Cost Estimating and Assessment Guide*, 2020, définition de l'indice CPI dans la partie « Earned Value Management »](https://www.energy.gov/sites/default/files/2024-08/gao-20-195g.pdf)

:::

## Règle 6 : mettre les réserves en commun

Cette règle évite de bloquer trop d'argent. Si chaque projet garde sa propre réserve, l'entreprise prévoit que **tous** auront des ennuis la même année. C'est rare quand les projets n'ont pas de cause commune.

Pour $n$ projets semblables et indépendants, si un projet seul a besoin d'une réserve $r$, une réserve commune du même niveau de sécurité vaut :

$$r_{\text{commune}} = \sqrt{n} \times r$$

Elle est plus petite que la somme $n \times r$. Le calcul vient de la règle des écarts types vue dans [Estimation](estimation.md) : les variances s'ajoutent, pas les écarts types.

**Ce que cela représente.**

- **Données.** Quatre projets indépendants, 64 k€ de réserve chacun.
- **Résultat.** $r_{\text{commune}} = \sqrt{4} \times 64 = 128$ k€, au lieu de 256.
- **Interprétation.** La moitié de l'argent est libérée. Si les projets ont le même fournisseur fragile, ce gain disparaît : c'est l'exercice 5.

## Tableau des symboles et des termes

| Symbole ou terme | Signification | Exemple de l'usine |
|---|---|---|
| Portefeuille | tous les projets que l'entreprise paie | 5 projets admis |
| Programme | projets liés par un même but | A, C et E |
| Jour-homme (j-h) | travail d'une personne pendant un jour | unité des charges |
| $C$, $c_i$ | capacité, charge du projet $i$ | 2 400 et 620 j-h |
| $p_i$, $n_i$, $S$ | poids d'un critère, note, score | 0,35 ; 5 ; 4,25 |
| Seuil | score minimal pour être discuté | 3,00 |
| $V$ | valeur attendue, réévaluée aujourd'hui | 500 k€ pour S |
| Coût irrécupérable | argent déjà payé, perdu dans tous les cas | 380 k€ pour S |
| $R$, $F$ | revente du matériel, coût de fermeture | 90 et 40 k€ |
| BAC | budget prévu d'un projet | 620 k€ pour S |
| $EV$, $AC$, $PV$ | travail fait, coût réel, travail prévu | voir l'exemple |
| $CPI$, $SPI$ | indices de coût et de délai, bons au-dessus de 1 | 0,95 et 0,94 |
| $EAC$ | coût final prévu | 1 240 k€ pour S |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    E["Valeur acquise<br/>un projet"] --> P["Portefeuille<br/>tous les projets"]
    R["Risques<br/>les réserves"] --> P
    P --> H["Approches hybrides<br/>choisir la méthode"]
    P --> O["OKR<br/>relier à la stratégie"]
```

Les cours précédents donnent les chiffres d'un seul projet :

- **[Valeur acquise](evm.md).** Le coût final prévu sert à décider si l'on continue.
- **[Risques](risques.md).** Les réserves de chaque projet deviennent une réserve commune.

La suite du fil garde la même idée de choix. Les [approches hybrides](hybrides.md) choisissent la méthode pour chaque partie d'un projet. Les [OKR](okr.md) expliquent d'où vient la note de « stratégie » : des objectifs de l'année.

# Exemple travaillé

Le comité de l'usine choisit ses projets pour l'année. Capacité : 2 400 jours-homme. Seuil : 3,00. Les notes sont celles de la règle 2.

| Projet | A | B | E | D | C | G |
|---|---|---|---|---|---|---|
| Score | 4,25 | 3,65 | 3,60 | 3,35 | 3,30 | 3,00 |
| Charge (j-h) | 620 | 540 | 480 | 420 | 300 | 760 |
| Valeur (k€) | 1 400 | 900 | 1 200 | 550 | 750 | 2 100 |

**Étape 1, écarter.** F et H sont sous le seuil. Ils retournent dans la liste des idées.

**Étape 2, remplir dans l'ordre des scores.** On ajoute les projets tant que la somme des charges tient :

![Remplissage : A, B, E, D puis C montent jusqu'à 2 360 jours-homme ; avec G, le total serait de 3 120, au-dessus des 2 400](img/portefeuille-selection.svg)

**Sur le graphe.**

- **Barres bleues.** Chaque barre commence où la précédente s'arrête. La dernière finit à 2 360.
- **Barre de G.** Elle dépasse la ligne rouge de 720 jours-homme.
- **Interprétation.** A, B, E, D et C entrent, avec 40 jours-homme de marge. G attend.

**Étape 3, vérifier si une autre combinaison rapporte plus.** Remplir dans l'ordre est rapide, mais ne donne pas toujours le meilleur résultat. Avec six projets, on peut essayer les $2^6 = 64$ combinaisons :

```python run
from itertools import combinations

CAPACITY = 2400
# nom : (charge en j-h, valeur en k€, score)
projects = {"A": (620, 1400, 4.25), "B": (540, 900, 3.65),
            "E": (480, 1200, 3.60), "D": (420, 550, 3.35),
            "C": (300, 750, 3.30), "G": (760, 2100, 3.00)}


def total(names, column):
    return sum(projects[name][column] for name in names)


filled = []
for name in sorted(projects, key=lambda n: -projects[n][2]):
    if total(filled + [name], 0) <= CAPACITY:
        filled.append(name)

feasible = [group for size in range(len(projects) + 1)
            for group in combinations(projects, size)
            if total(group, 0) <= CAPACITY]
best = max(feasible, key=lambda group: total(group, 1))

for label, group in (("ordre des scores", filled), ("plus de valeur", best)):
    print(f"{label} : {' '.join(group)}, {total(group, 0)} j-h, "
          f"{total(group, 1)} k€")
```

La combinaison A, B, E, G rapporterait 5 600 k€ au lieu de 4 800, en utilisant exactement les 2 400 jours-homme.

**Étape 4, décider.** Le comité garde pourtant A, B, E, D et C. Il a deux raisons, écrites dans le compte rendu :

- G est le projet le plus risqué. Avec A, B et E, le portefeuille n'aurait plus aucun projet sûr.
- Il ne resterait aucune marge : le moindre retard bloquerait tout.

Le comité demande au responsable de G de revenir avec un premier essai plus court et moins risqué. Le calcul n'a pas décidé, mais il a donné le prix du choix : 800 k€ de valeur attendue en moins, contre moins de risque.

**Étape 5, suivre.** Cinq mois plus tard, voici les cinq projets sur une page :

![Tableau de bord : CPI de 1,00 pour A, 0,83 pour B, 1,05 pour E, 0,81 pour D et 0,92 pour C ; l'ensemble est à 0,95 en coût et 0,94 en délai](img/portefeuille-dashboard.svg)

**Ce que cela représente.**

- **Données.** Pour l'ensemble : 1 810 k€ de travail fait, 1 905 k€ dépensés, 1 920 k€ prévus à cette date.
- **Résultat.** $CPI_{\text{port}} = 1\,810/1\,905 \approx 0{,}95$ et $SPI_{\text{port}} = 1\,810/1\,920 \approx 0{,}94$.
- **Interprétation.** Chaque euro dépensé produit 95 centimes de travail. Les feux rouges montrent où agir : B et D.

Pour le coût final, on additionne les prévisions de chaque projet, calculées par $EAC_i = BAC_i / CPI_i$. On trouve 3 703 k€ pour 3 500 k€ de budget, soit 203 k€ de trop. La plus grande part, 160 k€, vient de B.

# Pièges classiques

> **Piège classique** : dire oui à tout le monde.
>
> **Copie fautive.** « Les huit projets sont bons, on les lance tous en janvier. »
>
> **Diagnostic.** Les huit demandent 3 390 jours-homme, pour 2 400 disponibles. Chaque équipe travaille sur trop de projets, et tous finissent en retard.
>
> **Correction.** On lance ce qui tient dans la capacité. Les autres entrent quand un projet se termine.

> **Piège n°2** : changer les poids après avoir vu les notes.
>
> **Copie fautive.** « Mon projet a 2,75. Si l'urgence compte pour 0,40, il passe à 3,25 : il est donc bon. »
>
> **Diagnostic.** On a choisi le résultat, puis la règle. Les notes ne veulent plus rien dire.
>
> **Correction.** Les poids sont votés en début d'année et ne changent plus avant l'année suivante.

> **Piège n°3** : continuer parce qu'on a déjà payé.
>
> **Copie fautive.** « On a mis 380 k€ dans S, on ne peut pas s'arrêter maintenant. »
>
> **Diagnostic.** Les 380 k€ sont perdus dans les deux cas. Continuer coûte encore 860 k€ pour en recevoir 500.
>
> **Correction.** On cache la colonne « déjà dépensé » et on compare seulement l'avenir.

> **Piège n°4** : faire la moyenne des indices.
>
> **Copie fautive.** « Les CPI valent 1,00, 0,83, 1,05, 0,81 et 0,92. L'ensemble est à 0,92. »
>
> **Diagnostic.** Le petit projet D compte autant que A, quatre fois plus gros.
>
> **Correction.** On additionne les EV, on additionne les AC, puis on divise : 0,95.

> **Piège n°5** : compter les jours sans regarder les métiers.
>
> **Copie fautive.** « Il reste 50 jours-homme, le projet peut entrer. »
>
> **Diagnostic.** Les 50 jours sont ceux d'un mécanicien, et le projet a besoin d'un automaticien.
>
> **Correction.** On refait le total pour chaque métier rare, comme dans l'exercice 2.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Noter un nouveau projet

**Difficulté : 1/5**

Un nouveau projet T arrive : des capteurs pour prévoir les pannes. Ses notes : stratégie 3, gain 4, urgence 5, risque maîtrisé 2.

1. Calculer son score avec les poids 0,35, 0,30, 0,20 et 0,15. Passe-t-il le seuil de 3,00 ?
2. Sur quel critère un point de plus rapporterait-il le plus ?
3. L'année suivante, l'urgence passe à 0,10 et le risque à 0,25. Recalculer le score.

**Solution**

1. $S = 3 \times 0{,}35 + 4 \times 0{,}30 + 5 \times 0{,}20 + 2 \times 0{,}15 = 3{,}55$. Oui.

2. La stratégie : un point de plus ajoute exactement le poids du critère, et 0,35 est le plus grand.

3. $S = 1{,}05 + 1{,}20 + 5 \times 0{,}10 + 2 \times 0{,}25 = 3{,}25$. Les notes sont les mêmes, mais le projet descend de 0,30 point.

![Exercice 1 : score de T découpé par critère, 3,55 avec les premiers poids et 3,25 avec les seconds ; les deux dépassent le seuil de 3,00](img/portefeuille-exo1-graphe.svg)

**Sur le graphe.**

- **Tranches bleue et verte.** Stratégie et gain : elles ne changent pas.
- **Tranches violette et orange.** L'urgence perd 0,50 et le risque gagne 0,20.
- **Interprétation.** T reste au-dessus du seuil avec les deux réglages : ce résultat est solide. Un projet qui ne passe qu'avec un seul réglage mérite une discussion.

## Exercice 2 — Le total tient, et pourtant

**Difficulté : 2/5**

Trois projets demandent deux métiers. Les charges sont en jours-homme :

| Projet | Mécanique | Automatisme | Valeur (k€) |
|---|---|---|---|
| K | 300 | 100 | 500 |
| L | 200 | 250 | 700 |
| M | 250 | 150 | 600 |
| **Disponible** | **900** | **400** | |

1. Comparer le total demandé au total disponible.
2. Faire la même comparaison pour chaque métier.
3. Quelle paire de projets choisir ?
4. Une société extérieure propose 100 jours d'automatisme pour 60 k€. Est-ce intéressant ?

**Solution**

1. Demande : $750 + 500 = 1\,250$. Disponible : $900 + 400 = 1\,300$. Le total tient.

2. Mécanique : $750 \leq 900$, cela tient. Automatisme : $500 > 400$, il manque 100 jours.

3. Les trois paires tiennent : K et L demandent 350 jours d'automatisme, K et M 250, L et M 400. La meilleure valeur est **L et M**, 1 300 k€.

4. Oui : avec 100 jours de plus, K entre aussi et rapporte 500 k€ pour 60 k€.

![Exercice 2 : en mécanique, 750 jours demandés pour 900 disponibles ; en automatisme, 500 demandés pour 400 disponibles](img/portefeuille-competences.svg)

**Sur le graphe.**

- **À gauche.** Il reste 150 jours de mécanique inutilisés.
- **À droite.** La pile dépasse la ligne rouge.
- **Interprétation.** L'automatisme est le **goulot** : le métier qui limite tout. Un jour de plus à cet endroit fait entrer un projet, un jour de plus en mécanique ne sert à rien.

## Exercice 3 — L'état de l'ensemble

**Difficulté : 3/5**

Quatre projets sont en cours. Les montants sont en k€ :

| Projet | Budget BAC | EV | AC |
|---|---|---|---|
| P1 | 900 | 450 | 500 |
| P2 | 600 | 330 | 300 |
| P3 | 400 | 190 | 200 |
| P4 | 100 | 55 | 70 |

1. Calculer le CPI de chaque projet.
2. Calculer le CPI de l'ensemble, puis la moyenne simple. Pourquoi sont-ils différents ?
3. Calculer le coût final prévu de chaque projet, puis leur somme.
4. Quel projet faut-il regarder en premier ?

**Solution**

1. P1 : 0,90. P2 : 1,10. P3 : 0,95. P4 : $55/70 \approx 0{,}79$.

2. L'ensemble :

$$CPI_{\text{port}} = \frac{450 + 330 + 190 + 55}{500 + 300 + 200 + 70} = \frac{1\,025}{1\,070} \approx 0{,}96$$

   La moyenne simple vaut 0,93. Elle donne à P4, le plus petit projet, autant de poids qu'à P1.

3. Avec $EAC = BAC/CPI$ : 1 000, 545, 421 et 127 k€. La somme vaut environ 2 094 k€ pour 2 000 k€ de budget : 94 k€ de trop.

4. **P1.** Il a un meilleur indice que P4, mais il dépasse de 100 k€, contre 27 k€ pour P4.

![Exercice 3 : indices de coût des quatre projets ; l'indice de l'ensemble vaut 0,96 et la moyenne simple 0,93](img/portefeuille-exo2-graphe.svg)

**Sur le graphe.**

- **Barre rouge.** P4 a le plus mauvais indice, mais son budget est petit.
- **Interprétation.** L'indice montre qui travaille mal, le montant montre ce qui coûte cher. Il faut regarder les deux.

## Exercice 4 — Trois façons de remplir

**Difficulté : 3/5**

Il reste 1 000 jours-homme. Quatre projets sont possibles :

| Projet | Charge (j-h) | Valeur (k€) |
|---|---|---|
| P | 800 | 900 |
| Q | 500 | 700 |
| R | 500 | 690 |
| S | 300 | 480 |

1. Remplir en prenant d'abord la plus grande valeur.
2. Remplir en prenant d'abord la plus grande valeur **par jour-homme**.
3. Chercher la meilleure combinaison.
4. Expliquer pourquoi la deuxième méthode se trompe.

**Solution**

1. P d'abord : il reste 200 jours, aucun autre projet ne tient. Valeur : 900 k€.

2. Valeurs par jour : S 1,60, Q 1,40, R 1,38, P 1,13. On prend S puis Q : 800 jours, 1 180 k€. R ne tient plus.

3. Aucun groupe de trois projets ne tient : le plus léger, Q, R et S, demande 1 300 jours. Parmi les paires, $Q + R$ utilise les 1 000 jours et rapporte $700 + 690 = 1\,390$ k€. C'est la meilleure.

4. Elle choisit S, très rentable, mais laisse 200 jours vides. Un projet ne se coupe pas en morceaux : il faut aussi bien remplir.

![Exercice 4 : P seul rapporte 900 k€, S et Q 1 180 k€, Q et R 1 390 k€](img/portefeuille-combinaisons.svg)

**Sur le graphe.**

- **Du gris au bleu.** Compter la valeur par jour améliore beaucoup le choix.
- **Du bleu au vert.** Essayer toutes les combinaisons ajoute encore 210 k€.
- **Interprétation.** La valeur par jour-homme est une bonne première méthode, faite de tête. Avec un ordinateur, on vérifie toutes les combinaisons.

## Exercice 5 — Une réserve pour tous

**Difficulté : 4/5**

Quatre projets semblables ont chacun un coût incertain, avec un écart type de 50 k€. Pour tenir le budget 9 fois sur 10, un projet seul a besoin d'une réserve de $1{,}28 \times 50 = 64$ k€.

1. Si chaque projet garde sa réserve, combien d'argent est bloqué ?
2. Les projets sont indépendants. Calculer l'écart type du coût total, puis la réserve commune pour la même sécurité.
3. Les quatre projets achètent leur acier au même fournisseur, et leurs écarts de coût vont toujours dans le même sens. Que devient la réserve commune ?
4. Qui doit garder la réserve commune ?

**Rappel.** Pour des projets indépendants, les variances (carrés des écarts types) s'ajoutent.

**Solution**

1. $4 \times 64 = 256$ k€.

2. La variance totale vaut $4 \times 50^2 = 10\,000$, donc l'écart type vaut $\sqrt{10\,000} = 100$ k€. La réserve : $1{,}28 \times 100 = 128$ k€.

3. Les écarts types s'ajoutent alors directement : 200 k€. La réserve vaut $1{,}28 \times 200 = 256$ k€. Il n'y a plus aucun gain.

4. Le comité, pas un chef de projet. Chacun demande une part quand un risque de son registre arrive.

![Exercice 5 : quatre réserves séparées de 64 k€ font 256 k€ ; une réserve commune de 128 k€ donne la même sécurité](img/portefeuille-reserve-commune.svg)

**Sur le graphe.**

- **Barre verte.** Deux fois plus basse, pour la même chance de tenir le budget total.
- **Interprétation.** Les bonnes surprises d'un projet paient les mauvaises d'un autre. Cela marche seulement si les projets n'ont pas la même source d'ennuis.

## Exercice 6 — Arrêter ou continuer

**Difficulté : 4/5**

Le projet R, une ligne d'emballage, avait un budget de 750 k€. À ce jour, le travail fait vaut 260 k€ et a coûté 465 k€. Le client repousse sa commande d'un an : la valeur attendue tombe à 600 k€.

- **Fermer** coûterait 50 k€, et la revente du matériel rapporterait 120 k€.
- **L'arrêt** libère 530 jours-homme. Le projet T de l'exercice 1 en demande 520.

1. Calculer le CPI et le coût final prévu, si le rendement ne change pas.
2. Calculer les deux soldes.
3. Le chef de projet dit : « arrêter, c'est perdre 465 k€ ». Que répondre ?
4. Il promet de finir dans le budget de 750 k€. Quel rendement faudrait-il pour la suite ?
5. Quelle décision prendre, et avec quelle vérification ?

**Solution**

1. $CPI = 260/465 \approx 0{,}56$ et $EAC = 750 \times 465/260 \approx 1\,341$ k€.

2. Continuer : $600 - (1\,341 - 465) = -276$ k€. Arrêter : $120 - 50 = +70$ k€.

3. Les 465 k€ sont déjà perdus, même si l'on continue. Avec le passé, on trouve $-741$ et $-395$ k€ : l'écart est toujours de 346 k€ en faveur de l'arrêt.

4. Il reste $750 - 260 = 490$ k€ de travail pour $750 - 465 = 285$ k€ :

$$\frac{490}{285} \approx 1{,}72$$

   Il faudrait travailler trois fois mieux qu'aujourd'hui. La promesse n'est pas crédible.

5. **Arrêter R et lancer T.** À vérifier avant de signer : la revente à 120 k€. Même à zéro, arrêter donnerait $-50$ k€, encore bien mieux que $-276$.

![Exercice 6 : continuer donne un solde de moins 276 k€, arrêter donne plus 70 k€ et libère 530 jours-homme](img/portefeuille-exo3-decision.svg)

**Sur le schéma.**

- **À gauche.** L'état du projet. Les 465 k€ dépensés n'entrent dans aucun des deux soldes.
- **Interprétation.** La décision reste la même si la revente échoue. Une décision qui résiste à une mauvaise hypothèse est une décision solide.

## Exercice 7 — Le meilleur plan de l'année (exercice pivot : programmation linéaire)

**Difficulté : 5/5**

Une entreprise fabrique deux sortes de machines :

- la **standard** demande 1 semaine d'études et 1 mois d'atelier, et laisse 20 k€ de marge ;
- la **spéciale** demande 2 semaines d'études et 1 mois d'atelier, et laisse 30 k€ de marge.

Il y a 20 semaines d'études et 12 mois d'atelier. On note $x$ le nombre de machines standard et $y$ le nombre de machines spéciales.

1. Écrire les deux contraintes et la marge $Z$.
2. Trouver les quatre sommets de la région des plans possibles.
3. Calculer la marge à chaque sommet et choisir le plan.
4. Une semaine d'études de plus coûte 4 k€ en intérim. Est-ce intéressant ?
5. Jusqu'à combien de semaines ce calcul reste-t-il vrai ?

**Rappel.** [Programmation linéaire](../../mathematiques/fil-6-graphes-reseaux/programmation-lineaire.md) : le meilleur plan se trouve toujours sur un sommet de la région. Le prix dual est le gain apporté par une unité de ressource en plus.

**Solution**

1. Études : $x + 2y \leq 20$. Atelier : $x + y \leq 12$. Avec $x \geq 0$ et $y \geq 0$, la marge est $Z = 20x + 30y$.

2. $(0\,;\,0)$, $(12\,;\,0)$, $(0\,;\,10)$, et le croisement des deux droites. On soustrait les équations : $y = 20 - 12 = 8$, donc $x = 4$.

3. La marge vaut 0, 240, 300 et $20 \times 4 + 30 \times 8 = 320$ k€. **Plan : 4 machines standard et 8 spéciales.**

4. Avec 21 semaines, le croisement devient $y = 9$ et $x = 3$. La marge vaut $60 + 270 = 330$ k€. Une semaine rapporte 10 k€ et coûte 4 k€ : oui, on gagne 6 k€.

5. Avec $b$ semaines d'études, $y = b - 12$ et $x = 24 - b$. Il faut $x \geq 0$, donc $b \leq 24$ : on peut ajouter jusqu'à 4 semaines. Au-delà, l'atelier bloque seul, et une semaine d'études ne rapporte plus rien.

Ce programme essaie tous les plans en nombres entiers. Changez les ressources pour voir le plan changer :

```python run
def best_plan(study_weeks, workshop_months):
    """Meilleur plan : (marge en k€, standard, spéciales)."""
    plans = [(20 * x + 30 * y, x, y)
             for x in range(workshop_months + 1)
             for y in range(workshop_months + 1)
             if x + 2 * y <= study_weeks and x + y <= workshop_months]
    return max(plans)


for weeks in range(20, 27):
    margin, standard, special = best_plan(weeks, 12)
    print(f"{weeks} semaines : {standard} standard, {special} spéciales, "
          f"{margin} k€")
```

![Exercice 7 : région des plans possibles, avec les marges 0, 240, 300 et 320 k€ aux sommets ; le meilleur plan est 4 standard et 8 spéciales](img/portefeuille-plan-atelier.svg)

**Sur le graphe.**

- **Zone verte.** Les plans que les études et l'atelier peuvent tenir.
- **Droite violette.** Tous les points où la marge vaut 320 k€. Elle touche la zone en un seul point : le meilleur plan.
- **Interprétation.** La machine spéciale rapporte plus, mais ne fabriquer qu'elle laisse 2 mois d'atelier vides. Le meilleur plan utilise les deux ressources jusqu'au bout.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Cinq équipes donnent 200 jours-homme chacune. Les projets demandent 1 150 jours-homme. Peut-on tout faire ?
2. Deux critères pèsent 0,6 et 0,4. Un projet a 4 sur le premier et 2 sur le second. Quel est son score ?
3. Un projet a déjà coûté 300 k€. Il faut encore 200 k€ pour le finir, et il rapportera 250 k€. L'arrêter ne coûte et ne rapporte rien. Faut-il continuer ?
4. Deux projets : $EV = 90$ et $AC = 100$ pour le premier, $EV = 400$ et $AC = 400$ pour le second. Quel est le CPI de l'ensemble ?
5. Dans quel cas une réserve commune ne permet-elle aucune économie ?

**Solution**

1. **Non**, il manque 150 jours-homme : $5 \times 200 = 1\,000$. À revoir : [Règle 1](#regle-1-compter-le-temps-disponible-avant-de-dire-oui).
2. **3,2.** $4 \times 0{,}6 + 2 \times 0{,}4 = 3{,}2$. À revoir : [Règle 2](#regle-2-noter-tous-les-projets-avec-les-memes-criteres).
3. **Oui.** $250 - 200 = +50$ k€, mieux que 0. Les 300 k€ ne comptent pas. À revoir : [Règle 4](#regle-4-pour-arreter-regarder-seulement-devant-soi).
4. **0,98.** $490/500 = 0{,}98$, et non la moyenne 0,95. À revoir : [Règle 5](#regle-5-additionner-avant-de-diviser).
5. **Quand les projets ont tous la même cause d'ennuis**, et que leurs coûts montent ensemble. À revoir : [Règle 6](#regle-6-mettre-les-reserves-en-commun).

## L'essentiel

- On compte le temps disponible avant de dire oui, en tout et pour chaque métier rare :
  - $\boldsymbol{\sum_i c_i \leq C}$
- On note tous les projets avec les mêmes critères, fixés avant :
  - $\boldsymbol{S = \sum_i p_i \times n_i}$
- Pour arrêter un projet, on compare seulement ce qui reste à venir :
  - $\boldsymbol{V - (EAC - AC)}$ contre $\boldsymbol{R - F}$
- Pour l'ensemble, on additionne avant de diviser :
  - $\boldsymbol{CPI_{\text{port}} = \sum_i EV_i \, / \sum_i AC_i}$
- Des projets indépendants partagent une réserve plus petite que la somme des leurs.
- Le calcul prépare la décision. Le comité décide, et écrit pourquoi.
- Image mentale : une valise trop petite. On choisit ce qui sert le plus, on vérifie que ça ferme, et on ne garde pas un objet inutile parce qu'il a coûté cher.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Savoir si tout peut tenir | personnes × jours, comparé à la somme des charges | Règle 1 |
| Trouver le métier qui bloque | refaire le total métier par métier | Exercice 2 |
| Comparer des projets différents | score : somme des poids × notes | Règle 2 |
| Tester si un score est solide | changer un peu les poids et regarder si l'ordre change | Exercice 1 |
| Voir les paris dangereux | graphique risque et valeur | Règle 3 |
| Remplir vite le temps disponible | classer par valeur par jour-homme | Exercice 4 |
| Trouver la meilleure combinaison | essayer toutes les combinaisons | Exemple, étape 3 |
| Décider d'un arrêt | valeur future − dépenses futures, contre revente − fermeture | Règle 4 |
| Juger l'état de l'ensemble | somme des EV ÷ somme des AC | Règle 5 |
| Prévoir le coût de l'ensemble | additionner les coûts finaux prévus de chaque projet | Exemple, étape 5 |
| Fixer une réserve commune | racine du nombre de projets × réserve d'un seul, s'ils sont indépendants | Règle 6 |

# Ressources et liens

## Sources du cours

- [GAO, *Cost Estimating and Assessment Guide*, GAO-20-195G, 2020 (PDF en anglais)](https://www.energy.gov/sites/default/files/2024-08/gao-20-195g.pdf) : définition des indices de coût et de délai, partie « Earned Value Management ».

## Vidéos et liens

- [Programme du BUT Génie mécanique et productique, annexe 10 (PDF)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)
- [Vidéos : gestion d'un portefeuille de projets, choix et priorités (YouTube)](https://www.youtube.com/results?search_query=gestion+de+portefeuille+de+projets+priorisation)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
