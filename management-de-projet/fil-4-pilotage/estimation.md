---
id: Timmy-MGT-PIL-ESTI-001
titre: Estimation : chiffrer avant de s'engager
niveau: intermediaire
classe: BAC+2
filiere: [BUT]
tags: [transversal, estimation, planning]
ordre: 2
resume: « Combien de temps faut-il ? » Répondre par un seul nombre conduit presque toujours à un retard. Le cours apprend à estimer chaque lot avec trois valeurs, à les additionner correctement, à annoncer une promesse tenue neuf fois sur dix et à la vérifier avec les projets passés.
---

> **Fil rouge 4 (pilotage par la valeur)** · **Vient de** : [Valeur acquise](evm.md) · **Sert à** : [Risques et incertitudes](risques.md), [Portefeuille de projets](portefeuille.md)
>
> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R3.08 et R4.07 « Organisation et pilotage industriel » (planification, estimation des charges et des délais) ; référentiel du métier : PMBOK Guide 8e édition (PMI, 2025), domaine « planification »

**À la fin de ce cours, vous saurez :**

- estimer un lot avec trois valeurs, puis additionner plusieurs lots (exercices 1 et 3) ;
- estimer un travail à partir des projets déjà finis (exercice 2) ;
- répondre à « vous promettez combien ? » avec un niveau de confiance (exercice 4) ;
- voir quand les lots dépendent d'une même cause (exercice 5) ;
- tenir une enveloppe et chiffrer un nouveau contrat (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la méthode représente](#ce-que-la-methode-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les règles et les indicateurs](#les-regles-et-les-indicateurs), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges).
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la méthode représente

## On se trompe presque toujours dans le même sens

Vous dites : « J'arrive dans vingt minutes. » C'est vrai les jours sans bouchon. Vous avez donné la durée du trajet où tout va bien, parce que c'est celle que vous avez en tête.

Un projet fait la même erreur, en plus grand. Voici cinq projets finis d'un service informatique. Chacun a demandé de 1,5 à 2 fois le travail promis au départ. Le travail se compte en **jours-homme** (j-h) : une personne pendant une journée.

![Cinq projets finis, ramenés à la charge promise : ils ont demandé de 157 % à 181 % de cette charge](img/estimation-biais.svg)

**Sur le schéma.**

- **Trait bleu.** La charge promise au départ, la même longueur pour tous.
- **Barre orange.** La charge réellement passée.
- **Interprétation.** Si les erreurs venaient du hasard, certains projets finiraient plus tôt. Ici, aucun. C'est donc un **biais** : une erreur qui va toujours du même côté.

Trois habitudes l'expliquent :

- **l'ancrage** : le premier chiffre prononcé, souvent par le client, attire tous les autres ;
- **l'optimisme** : on imagine la version sans ennui ;
- **les tâches oubliées** : tests, corrections, documentation, formation.

::: facile
On demande combien de temps prend un projet.
On pense au cas où tout va bien.
Le vrai travail est presque toujours plus long.
On oublie aussi des tâches, comme les tests.
:::

## Estimer, puis promettre

Une **estimation** décrit ce qui peut arriver : une fourchette, avec des chances. Une **promesse** est un seul nombre, choisi dans cette fourchette.

« Il y a une chance sur deux de finir en 136 jours, et neuf sur dix de finir en 144 » : voilà une estimation utile. « Ce sera 130 jours » est un souhait.

Deux noms reviennent dans tout le cours :

- **P50** : la charge que l'on a 50 chances sur 100 de ne pas dépasser ;
- **P90** : celle que l'on a 90 chances sur 100 de ne pas dépasser.

```mermaid
flowchart TB
    A["Découper en lots"] --> B["Estimer chaque lot<br/>avec trois valeurs"]
    B --> C["Additionner<br/>moyennes et incertitudes"]
    C --> D["Choisir la promesse<br/>P50, P90"]
    H["Projets déjà finis"] --> V["Comparer"]
    D --> V
    V --> E["Recommencer<br/>à chaque étape"]
```

> **À retenir** : on estime d'abord, on promet ensuite.
>
> L'écart entre P90 et P50 est la **réserve** du projet. Elle se calcule, elle ne se négocie pas.

::: facile
Une bonne réponse n'est pas un seul chiffre.
Elle dit aussi combien de chances on a de réussir.
Par exemple : 9 chances sur 10 de finir en 144 jours.
Les jours en plus s'appellent la **réserve**.
:::

## Quand une estimation chiffrée aide, quand elle gêne

| Situation | L'estimation avec une fourchette… | Quoi faire |
|---|---|---|
| Contrat à prix fixe | **aide** : elle dit le risque que l'on prend en signant | calculer le P90 avant de signer |
| Travail déjà fait plusieurs fois | **aide** : les projets passés donnent un bon ratio | partir de l'historique |
| Idée encore vague | **gêne** : la fourchette est trop large pour décider | payer une courte étude, puis estimer |
| Petites tâches de quelques heures | **gêne** : on passe plus de temps à estimer qu'à faire | les faire, ou les grouper en un lot |
| Date imposée par la loi ou par un salon | **aide peu** sur la date, beaucoup sur le contenu | chercher quel contenu tient dans le délai |

::: facile
Estimer aide avant de signer un contrat.
Les projets passés aident beaucoup.
Si l'idée est trop vague, on fait d'abord une étude.
Pour une très petite tâche, on ne calcule pas.
:::

# Les règles et les indicateurs

## Règle 1 : trois valeurs par lot, écrites avant d'en parler

Cette règle évite le chiffre unique, qui cache toujours le cas où tout va bien. Pour chaque lot, on demande :

- $a$, la valeur **optimiste** : tout va bien ;
- $m$, la valeur **probable** : le cas le plus courant ;
- $b$, la valeur **pessimiste** : les ennuis habituels, sans catastrophe.

Chacun écrit ses valeurs sur une carte, et tout le monde montre sa carte en même temps. C'est le **planning poker** : personne ne peut s'ancrer sur le chiffre du chef. Quand deux cartes sont très différentes, on en parle : souvent, les deux personnes n'ont pas compris le même travail.

La méthode **PERT** (*program evaluation and review technique*) transforme ces trois valeurs en deux nombres. La **moyenne attendue** compte quatre fois la valeur probable :

$$t_e = \frac{a + 4m + b}{6}$$

L'**écart type** mesure l'incertitude. Plus la fourchette est large, plus il est grand :

$$\sigma = \frac{b - a}{6}$$

Ces deux formules sont une approximation pratique. Elle convient quand la valeur probable n'est pas collée à une extrémité.

![La courbe du lot de migration : optimiste 10, probable 16, pessimiste 28 ; la moyenne attendue vaut 17 jours-homme et l'écart type 3](img/estimation-pert.svg)

**Ce que cela représente.**

- **Données.** Le lot « migration de données » : $a = 10$, $m = 16$ et $b = 28$ j-h.
- **Résultat.** $t_e = (10 + 64 + 28)/6 = 17$ j-h et $\sigma = (28 - 10)/6 = 3$ j-h.
- **Interprétation.** La moyenne dépasse la valeur probable d'un jour, car le lot peut prendre 12 jours de trop et seulement 6 de moins. Les retards ont plus de place que les avances.

## Règle 2 : additionner les moyennes et les variances, jamais les pires cas

Cette règle évite le budget énorme que personne ne signe. Si les lots sont **indépendants**, un lot en retard est souvent compensé par un lot en avance. Les moyennes s'additionnent :

$$T = \sum_i t_{e,i}$$

Pour l'incertitude, on additionne les **variances**, c'est-à-dire les carrés des écarts types, puis on prend la racine :

$$\sigma_T = \sqrt{\sum_i \sigma_i^2}$$

**Ce que cela représente.**

- **Données.** Deux lots indépendants, d'écarts types 3 et 4 j-h.
- **Résultat.** $\sigma_T = \sqrt{9 + 16} = 5$ j-h, et non 7.
- **Interprétation.** Comme les deux côtés d'un triangle rectangle, les incertitudes se combinent sans s'ajouter. Le découpage en lots rend donc l'estimation plus sûre.

::: demonstration L'incertitude de deux lots, liés ou non

**Données.** Deux lots de charges $X$ et $Y$, de moyennes $\mu_X$ et $\mu_Y$ et d'écarts types $\sigma_X$ et $\sigma_Y$. On note $E$ la moyenne d'une quantité et $C$ la moyenne de $(X - \mu_X)(Y - \mu_Y)$.

**On cherche.** L'écart type de la somme $X + Y$.

**Raisonnement.** Démonstration directe : on écrit la variance de la somme, puis on développe le carré.

La variance est la moyenne du carré de l'écart à la moyenne. La somme a pour moyenne $\mu_X + \mu_Y$.

:::: calcul Développer la variance de la somme

- [3] On regroupe les écarts de chaque lot :

  $$\sigma_T^2 = E\left[\left((X - \mu_X) + (Y - \mu_Y)\right)^2\right]$$

- [4] On développe le carré, et la moyenne d'une somme est la somme des moyennes :

  $$\sigma_T^2 = E\left[(X - \mu_X)^2\right] + E\left[(Y - \mu_Y)^2\right] + 2\,C$$

- [1] On reconnaît les deux variances :

  $$\sigma_T^2 = \sigma_X^2 + \sigma_Y^2 + 2\,C$$

::::

**Premier cas, lots indépendants.** Les écarts de l'un ne disent rien de ceux de l'autre, donc $C = 0$. Il reste la somme des variances.

**Second cas, même cause de retard.** Si les deux écarts sont toujours proportionnels et de même sens, $C = \sigma_X \sigma_Y$. On reconnaît alors un carré :

$$\sigma_T^2 = (\sigma_X + \sigma_Y)^2$$

**Conclusion.** Pour des lots indépendants, $\sigma_T = \sqrt{\sigma_X^2 + \sigma_Y^2}$. Pour des lots totalement liés, $\sigma_T = \sigma_X + \sigma_Y$. Les deux résultats sont en jours-homme.

**Source.** [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014, partie « Variance »](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf)

:::

## Règle 3 : promettre avec un niveau de confiance

Cette règle évite de promettre une moyenne en croyant promettre une limite. Quand on additionne assez de lots, une dizaine par exemple, la charge totale suit à peu près une [loi normale](../../mathematiques/fil-4-statistiques/loi-normale-echantillonnage.md). On ajoute alors à la moyenne un nombre d'écarts types :

$$P = T + z\,\sigma_T$$

| Chances de tenir | 50 % | 84 % | 90 % | 95 % |
|---|---|---|---|---|
| $z$ | 0 | 1 | 1,28 | 1,645 |

**Ce que cela représente.**

- **Données.** Le module de paie de l'exemple : $T = 136$ j-h et $\sigma_T = 6{,}56$ j-h.
- **Résultat.** $P_{50} = 136$ j-h et $P_{90} = 136 + 1{,}28 \times 6{,}56 \approx 144{,}4$ j-h.
- **Interprétation.** Pour passer d'une chance sur deux à neuf sur dix, il faut 8,4 jours de plus, environ 6 %. C'est la réserve.

Le chef de projet travaille avec 136 comme but. Le budget signé est 144. La réserve se suit à part, sinon elle disparaît sans que l'on sache pourquoi.

## Règle 4 : vérifier avec les projets déjà finis

Cette règle évite d'oublier des tâches. Un projet fini contient tout : les tests, les corrections, les réunions. On choisit une grandeur que l'on sait mesurer sur le nouveau besoin, et on calcule un **ratio** :

$$r = \frac{\text{charge réelle}}{\text{taille}}$$

La nouvelle charge vaut alors la taille multipliée par $r$. C'est l'estimation **paramétrique**. Le service informatique a mesuré ses cinq projets en points de complexité :

| Projet | Points | Charge réelle (j-h) | Ratio (j-h par point) |
|---|---|---|---|
| Paie A | 85 | 78 | 0,92 |
| Paie B | 120 | 125 | 1,04 |
| Temps C | 60 | 59 | 0,98 |
| Frais D | 40 | 44 | 1,10 |
| Formation E | 105 | 100 | 0,95 |

![Le ratio des cinq projets finis, de 0,92 à 1,10 jour-homme par point, autour d'une moyenne proche de 1](img/estimation-parametrique.svg)

**Ce que cela représente.**

- **Données.** Cinq ratios, et un nouveau besoin de 130 points.
- **Résultat.** Le ratio moyen vaut $4{,}99/5 \approx 1{,}0$, donc la charge vaut environ 130 j-h.
- **Interprétation.** Le calcul lot par lot donne 136. Deux méthodes différentes arrivent à 5 % l'une de l'autre : on peut avoir confiance. Un écart de 30 % annoncerait un lot oublié.

Le ratio ne vaut que pour des projets **semblables** et de taille comparable. Ici, il a été mesuré entre 40 et 120 points : à 130, on sort déjà un peu de ce que l'on connaît.

## Règle 5 : refaire l'estimation à chaque étape

Cette règle évite de garder jusqu'au bout un chiffre calculé quand on ne savait presque rien. Au départ, on peut se tromper d'un facteur 4 dans les deux sens. Puis les questions trouvent leur réponse, et la fourchette se resserre. Ce dessin s'appelle le **cône d'incertitude**.

![Le cône d'incertitude : de 0,25 à 4 fois l'estimation au cadrage, de 0,8 à 1,25 fois au cahier des charges final, de 0,9 à 1,1 fois au contrat](img/estimation-cone.svg)

**Ce que cela représente.**

- **Données.** Une première estimation de 100 j-h.
- **Résultat.** Au cadrage, la charge réelle $C$ vérifie $25 \leq C \leq 400$ j-h. Au cahier des charges final, $80 \leq C \leq 125$ j-h.
- **Interprétation.** Ces facteurs sont des ordres de grandeur, souvent cités pour le logiciel. Le cône ne se resserre pas tout seul : il faut décider, essayer, et répondre aux questions.

Promettre à 5 % près le premier mois n'a donc pas de base. On propose plutôt de payer l'étude, puis de signer le reste avec une meilleure estimation. C'est le principe des portes du [Stage-Gate](../fil-1-predictif/stage-gate.md).

## Tableau des symboles et des termes

| Symbole ou terme | Signification | Exemple |
|---|---|---|
| jour-homme (j-h) | travail d'une personne pendant une journée | 5 personnes pendant 4 jours : 20 j-h |
| $a$, $m$, $b$ | valeurs optimiste, probable et pessimiste d'un lot | 10, 16 et 28 j-h |
| $t_e$ | moyenne attendue d'un lot | 17 j-h |
| $\sigma$ | écart type d'un lot | 3 j-h |
| $T$, $\sigma_T$ | moyenne et écart type de tous les lots ensemble | 136 et 6,56 j-h |
| variance | carré de l'écart type | 9 |
| $z$ | nombre d'écarts types ajoutés à la moyenne | 1,28 pour 90 % |
| P50, P90 | charge tenue 50 ou 90 fois sur 100 | 136 et 144 j-h |
| $r$ | ratio mesuré sur les projets finis | 1,0 j-h par point |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    V["Valeur acquise<br/>mesurer la dérive"] --> E["Estimation<br/>bien chiffrer au départ"]
    E --> R["Risques<br/>payer l'imprévu"]
    E --> P["Portefeuille<br/>comparer des projets"]
```

La [valeur acquise](evm.md) compare le projet à son budget. Si ce budget était trop bas, l'indice de coût accuse l'équipe à tort. L'estimation corrige le point de départ.

Les maillons suivants s'en servent :

- **[Risques et incertitudes](risques.md).** La réserve calculée ici couvre les petits écarts de tous les jours. Ce cours ajoute celle des gros ennuis, un par un.
- **[Portefeuille de projets](portefeuille.md).** Pour comparer deux projets, il faut les estimer de la même façon et avec le même niveau de confiance.

# Exemple travaillé

Une entreprise refait son module de paie. Le travail est découpé en 12 lots, et l'équipe les a estimés au planning poker (en jours-homme) :

| Lot | Contenu | $a$ | $m$ | $b$ | $t_e$ | $\sigma$ |
|---|---|---|---|---|---|---|
| L1 | Réglages de base | 8 | 12 | 20 | 12,67 | 2,00 |
| L2 | Règles de calcul | 12 | 18 | 30 | 19,00 | 3,00 |
| L3 | Lien avec le fichier du personnel | 6 | 10 | 16 | 10,33 | 1,67 |
| L4 | Migration de données | 10 | 16 | 28 | 17,00 | 3,00 |
| L5 | Bulletins de paie | 5 | 8 | 12 | 8,17 | 1,17 |
| L6 | Portail des salariés | 8 | 12 | 18 | 12,33 | 1,67 |
| L7 | Tests d'ensemble | 10 | 15 | 24 | 15,67 | 2,33 |
| L8 | Reprise des anciens bulletins | 6 | 9 | 15 | 9,50 | 1,50 |
| L9 | Formation | 4 | 6 | 9 | 6,17 | 0,83 |
| L10 | Mise en service | 5 | 7 | 11 | 7,33 | 1,00 |
| L11 | Corrections après la mise en service | 8 | 12 | 20 | 12,67 | 2,00 |
| L12 | Documentation | 3 | 5 | 8 | 5,17 | 0,83 |

**Étape 1, estimer un lot.** Pour L2 : $t_e = (12 + 72 + 30)/6 = 19$ j-h et $\sigma = (30 - 12)/6 = 3$ j-h. On fait de même pour les autres.

**Étape 2, additionner les moyennes.** On trouve $T = 136$ j-h. La somme des valeurs probables ne donnait que 130 : elle oubliait 6 jours de petits retards.

**Étape 3, additionner les variances.** Leur somme vaut 43,0, donc $\sigma_T = \sqrt{43{,}0} \approx 6{,}56$ j-h.

**Étape 4, choisir la promesse.** $P_{90} = 136 + 1{,}28 \times 6{,}56 \approx 144{,}4$ j-h.

**Étape 5, vérifier.** L'historique donne 130 j-h, à 5 % du calcul. Une seconde vérification consiste à **tirer au hasard** la charge de chaque lot, des milliers de fois, et à regarder les totaux. C'est la méthode de **Monte-Carlo**. Remplacez la liste par vos propres lots :

```python run
import random

random.seed(42)
lots = [(8, 12, 20), (12, 18, 30), (6, 10, 16), (10, 16, 28),
        (5, 8, 12), (8, 12, 18), (10, 15, 24), (6, 9, 15),
        (4, 6, 9), (5, 7, 11), (8, 12, 20), (3, 5, 8)]


def draw(a, m, b):
    """Tire une charge entre a et b, de moyenne (a + 4m + b) / 6."""
    left = 1 + 4 * (m - a) / (b - a)
    right = 1 + 4 * (b - m) / (b - a)
    return a + (b - a) * random.betavariate(left, right)


totals = sorted(sum(draw(*lot) for lot in lots) for _ in range(5000))
under = sum(total <= 130 for total in totals) / len(totals)
print(f"P50 : {totals[2500]:.0f} j-h")
print(f"P90 : {totals[4500]:.0f} j-h")
print(f"chances de tenir 130 j-h : {100 * under:.0f} %")
```

Le tirage donne 136 et 146 j-h, très près du calcul à la main (136 et 144). L'écart sur le P90 vient de la formule de l'écart type, qui est une approximation.

![La courbe de la charge totale : sommet à 136 jours-homme, promesse à 130 dépassée 82 fois sur 100, P90 à 144,4](img/estimation-ex-graphe.svg)

**Sur le graphe.**

- **Trait orange, 130.** C'est la somme des valeurs probables. Toute la surface à sa droite représente les cas où elle est dépassée : 82 sur 100.
- **Trait violet, 144,4.** Il ne reste que 10 cas sur 100 à sa droite.
- **Interprétation.** Entre les deux promesses, il y a 14 jours de travail. Sans la courbe, le chef de projet passerait pour quelqu'un de trop prudent.

**Étape 6, décider.** Il propose un budget de 144 j-h, dont 8 de réserve, et montre la courbe. La direction ne veut payer que 140 : c'est l'exercice 6.

# Pièges classiques

> **Piège classique** : promettre la somme des valeurs probables.
>
> **Copie fautive.** « 12 lots, 130 jours en tout. On signe à 130. »
>
> **Diagnostic.** Chaque lot a plus de place pour le retard que pour l'avance. Les 130 jours sont dépassés 82 fois sur 100.
>
> **Correction.** On additionne les moyennes attendues, puis on ajoute la réserve : 144 jours pour 90 % de chances.

> **Piège n°2** : additionner les pires cas pour être tranquille.
>
> **Copie fautive.** « Somme des valeurs pessimistes : 211 jours. Avec ça, on est sûr. »
>
> **Diagnostic.** Il faudrait que les 12 lots aillent mal en même temps. Sur 5 000 tirages, le plus long demande 162 jours.
>
> **Correction.** On additionne les variances. Le P90 coûte 67 jours de moins.

> **Piège n°3** : oublier les tâches qui n'ont pas de nom.
>
> **Copie fautive.** « Réglages, calculs, bulletins, portail : tout y est. »
>
> **Diagnostic.** Il manque les tests, la formation, la mise en service, les corrections et la documentation. Dans l'exemple, ces cinq lots font 47 jours, un tiers du projet.
>
> **Correction.** On garde la liste des lots d'un projet fini, et on la relit avant d'estimer le suivant.

> **Piège n°4** : utiliser un ratio hors de son domaine.
>
> **Copie fautive.** « 1 jour par point, donc 900 jours pour un besoin de 900 points. »
>
> **Diagnostic.** Le ratio vient de projets de 40 à 120 points. Un projet huit fois plus gros demande aussi de coordonner plusieurs équipes.
>
> **Correction.** On découpe le gros projet, ou l'on cherche un projet passé de cette taille.

> **Piège n°5** : croire indépendants des lots qui ont la même cause de retard.
>
> **Copie fautive.** « Quatre lots, quatre écarts types de 3 : en tout, $\sqrt{4 \times 9} = 6$ jours. »
>
> **Diagnostic.** Les quatre lots attendent le même fournisseur. S'il a du retard, ils en ont tous.
>
> **Correction.** Pour des lots liés, on additionne les écarts types : 12 jours. L'exercice 5 compare les deux promesses.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Trois valeurs pour trois lots

**Difficulté : 1/5**

On prend trois lots du module de paie : L1 (8, 12, 20), L4 (10, 16, 28) et L7 (10, 15, 24), en jours-homme.

1. Calculer la moyenne attendue et l'écart type de chaque lot.
2. Calculer la moyenne et l'écart type des trois lots ensemble.
3. Lequel des trois lots faut-il étudier de plus près ? Pourquoi ?

**Solution**

1. On applique les deux formules :

| Lot | $t_e$ | $\sigma$ | $\sigma^2$ |
|---|---|---|---|
| L1 | $76/6 \approx 12{,}67$ | $12/6 = 2$ | 4 |
| L4 | $102/6 = 17$ | $18/6 = 3$ | 9 |
| L7 | $94/6 \approx 15{,}67$ | $14/6 \approx 2{,}33$ | 5,44 |

2. $T = 272/6 \approx 45{,}3$ j-h et $\sigma_T = \sqrt{4 + 9 + 5{,}44} \approx 4{,}29$ j-h.

3. L4 : il apporte la moitié de la variance totale. Une journée d'essai sur la migration réduira plus l'incertitude qu'une journée passée sur les deux autres.

![Exercice 1 : les fourchettes des lots L1, L4 et L7, et leur somme ; la moyenne vaut 45,3 et la promesse à 90 % vaut 50,8, loin des 72 de la somme des pires cas](img/estimation-ex1-graphe.svg)

**Sur le graphe.**

- **Trois traits de couleur.** Chaque lot va de sa valeur optimiste à sa valeur pessimiste.
- **Trait noir du bas.** La fourchette de la somme, où tombent 8 cas sur 10.
- **Interprétation.** Le trait noir est court par rapport au pointillé gris : les trois lots vont rarement mal ensemble.

## Exercice 2 — Le devis d'un atelier de soudage

**Difficulté : 2/5**

Un atelier soude des châssis en acier. Il a gardé les heures de quatre affaires :

| Affaire | Masse (t) | Heures |
|---|---|---|
| A | 12 | 540 |
| B | 20 | 860 |
| C | 8 | 380 |
| D | 15 | 660 |

1. Calculer le ratio de chaque affaire, en heures par tonne.
2. Calculer le ratio de l'ensemble : heures totales divisées par masse totale.
3. Estimer un châssis de 18 t, avec une valeur basse et une valeur haute tirées des ratios.
4. Un client demande un châssis de 60 t. Que répondre ?

**Solution**

1. 45, 43, 47,5 et 44 heures par tonne.

2. $2440/55 \approx 44{,}4$ heures par tonne.

3. $18 \times 44{,}4 \approx 799$ heures. La valeur basse vaut $18 \times 43 = 774$ h et la valeur haute $18 \times 47{,}5 = 855$ h.

4. « Nous n'avons pas d'affaire comparable. » Le plus gros châssis connu pèse 20 t. À 60 t, il faut d'autres moyens de levage : on découpe le travail en lots et on les estime un par un.

![Exercice 2 : les heures de soudage des quatre affaires en fonction de la masse, la droite de 44,4 heures par tonne, et le châssis de 18 t estimé à 799 heures](img/estimation-ratio-soudage.svg)

**Sur le graphe.**

- **Points orange.** Les quatre affaires sont presque alignées : la masse explique bien les heures.
- **Pointillés gris.** Hors du domaine connu, la droite est une supposition.
- **Interprétation.** Le petit châssis C a le plus mauvais ratio. Préparer le poste prend le même temps pour 8 t que pour 20 t.

## Exercice 3 — Le prix de la tranquillité

**Difficulté : 3/5**

Pour le module de paie, trois budgets sont sur la table :

- **X** : la somme des valeurs probables ;
- **Y** : le P90 ;
- **Z** : la somme des valeurs pessimistes.

On rappelle que $T = 136$ et $\sigma_T = 6{,}56$ j-h.

1. Calculer X et Z avec le tableau de l'exemple.
2. Calculer le nombre $z$ d'écarts types du budget X, et en déduire ses chances d'être tenu. On donne : la surface à gauche de $-0{,}91$ vaut 0,18.
3. Combien de jours coûte le passage de X à Y, et combien de points de chances rapporte-t-il ?
4. Même question de Y à Z. Conclure.

**Solution**

1. X vaut 130 j-h et Z vaut 211 j-h.

2. $z = (130 - 136)/6{,}56 \approx -0{,}91$ : X est tenu environ 18 fois sur 100.

3. $144 - 130 = 14$ jours font passer de 18 à 90 %, soit 72 points. Chaque jour rapporte environ 5 points.

4. $211 - 144 = 67$ jours ne rapportent que 10 points. Chaque jour rapporte 0,15 point, plus de trente fois moins. On choisit Y.

![Exercice 3 : l'histogramme de 5 000 tirages, avec les budgets 130, 136 et 144 ; le pire cas de 211 n'est jamais tiré, le plus long tirage vaut 162](img/estimation-ex2-graphe.svg)

**Sur le graphe.**

- **Barres bleu clair.** Les tirages qui tiennent dans 130 jours, 21 sur 100. Le calcul à la main disait 18.
- **Trait rouge.** Le budget Z est très loin de tous les tirages.
- **Interprétation.** Une réserve bien choisie protège beaucoup pour peu d'argent. Au-delà, on paie pour des cas qui n'arrivent pas.

## Exercice 4 — « Vous promettez combien ? »

**Difficulté : 3/5**

L'équipe d'un outillage de presse a estimé son travail : moyenne 80 j-h, écart type 5 j-h, loi normale. Le client voudrait 75. L'équipe compte 4 personnes à temps plein.

1. Quelles sont les chances de tenir 75 j-h ?
2. Quelle charge promettre pour avoir 90 chances sur 100 ? Et 95 ?
3. Traduire la promesse à 90 % en jours de travail, arrondis au jour supérieur.
4. Rédiger en deux phrases la réponse au client.

**Solution**

1. 75 est un écart type sous la moyenne. La loi est symétrique : on a 84 % de chances de tenir 85, donc 16 % de tenir 75.

2. $80 + 1{,}28 \times 5 = 86{,}4$ j-h, et $80 + 1{,}645 \times 5 \approx 88{,}2$ j-h.

3. $86{,}4/4 = 21{,}6$, donc 22 jours de travail.

4. « Nous nous engageons sur 22 jours. En 19 jours, nous échouerions plus de quatre fois sur cinq : si cette date est obligatoire, regardons ensemble quel travail retirer. »

![Exercice 4 : la courbe de charge de l'outillage ; 75 jours-homme sont tenus 16 fois sur 100, 80 une fois sur deux et 86,4 neuf fois sur dix](img/estimation-promesse.svg)

**Sur le graphe.**

- **Zone verte.** Les cas où 75 suffit.
- **Zone rouge.** Les cas où même 86,4 ne suffit pas.
- **Interprétation.** Entre la demande du client et la promesse, il y a 11 j-h, moins de trois jours pour l'équipe. Le désaccord est plus petit qu'il n'en a l'air.

## Exercice 5 — Quatre lots, un seul fournisseur

**Difficulté : 4/5**

Quatre lots de câblage ont chacun une moyenne de 20 j-h et un écart type de 3 j-h.

1. Calculer la moyenne totale et l'écart type total si les lots sont indépendants. Donner le P90.
2. Les quatre lots attendent des câbles du même fournisseur, qui est la seule cause de retard. Calculer alors l'écart type total et le P90.
3. De combien la réserve augmente-t-elle ?
4. Proposer une action qui coûte moins cher que cette réserve.

**Solution**

1. $T = 80$ j-h et $\sigma_T = \sqrt{4 \times 9} = 6$ j-h, donc $P_{90} = 80 + 1{,}28 \times 6 \approx 87{,}7$ j-h.

2. Les retards arrivent ensemble, donc les écarts types s'additionnent : $\sigma_T = 4 \times 3 = 12$ j-h et $P_{90} = 80 + 1{,}28 \times 12 \approx 95{,}4$ j-h.

3. La réserve double : de 7,7 à 15,4 j-h.

4. S'attaquer à la cause : commander les câbles plus tôt, ou avoir un second fournisseur. Les lots redeviennent alors presque indépendants.

![Exercice 5 : la même moyenne de 80 jours-homme, avec une promesse à 87,7 pour des lots indépendants et à 95,4 pour des lots qui dépendent du même fournisseur](img/estimation-lots-lies.svg)

**Sur le graphe.**

- **Point noir.** La moyenne est la même : le lien entre les lots ne la change pas.
- **Barres.** Huit cas sur dix tombent dedans. Celle des lots liés est deux fois plus longue.
- **Interprétation.** Dans la réalité, on est souvent entre les deux. Avant de calculer, on cherche donc ce que les lots ont en commun.

## Exercice 6 — Tenir dans 140 jours

**Difficulté : 4/5**

La direction accepte 140 j-h pour le module de paie, pas plus. Deux options :

- **Option A.** Garder tout le contenu.
- **Option B.** Ne reprendre que trois ans d'anciens bulletins, donc estimer L8 à (4, 7, 9), et sortir la documentation L12 du projet.

1. Combien d'écarts types séparent 140 de la moyenne dans l'option A ? On donne : la surface à gauche de 0,61 vaut 0,73. Conclure.
2. Calculer la moyenne, l'écart type et le P90 de l'option B.
3. L'option B tient-elle dans 140 j-h avec 90 chances sur 100 ?
4. Que perd-on ? À qui faut-il le demander ?

**Solution**

1. $z = (140 - 136)/6{,}56 \approx 0{,}61$ : l'option A tient 73 fois sur 100. Elle échoue plus d'une fois sur quatre.

2. Le nouveau L8 a pour moyenne $41/6 \approx 6{,}83$ et pour variance $(5/6)^2 \approx 0{,}69$. On corrige les deux sommes :

$$T = 136 - 9{,}50 - 5{,}17 + 6{,}83 \approx 128{,}17 \text{ j-h}$$

$$\sigma_T = \sqrt{43{,}0 - 2{,}25 - 0{,}69 + 0{,}69} = \sqrt{40{,}75} \approx 6{,}38 \text{ j-h}$$

   Donc $P_{90} = 128{,}17 + 1{,}28 \times 6{,}38 \approx 136{,}3$ j-h.

3. Oui, avec 3,7 j-h de marge.

4. On perd les vieux bulletins dans le nouveau logiciel, et la documentation. Le service de la paie doit dire si les archives suffisent. La documentation sera faite plus tard, sur un autre budget : on l'écrit, sinon elle ne sera jamais faite.

![Exercice 6 : l'option A a un P90 de 144,4, au-dessus de l'enveloppe de 140 ; l'option B a un P90 de 136,3, en dessous](img/estimation-ex3-decision.svg)

**Sur le graphe.**

- **Partie foncée.** Elle s'arrête à la moyenne. La partie claire est la réserve.
- **Ligne rouge.** L'enveloppe : elle coupe la réserve de A, et passe au-dessus de B.
- **Interprétation.** On n'a pas baissé l'estimation pour faire plaisir. On a retiré du travail, et cela se voit.

## Exercice 7 — Signer un forfait avec cinq projets d'expérience (exercice pivot : estimation statistique)

**Difficulté : 5/5**

Un client demande un prix fixe pour un besoin de 130 points. On a les cinq ratios de la règle 4 : 0,92, 1,04, 0,98, 1,10 et 0,95 j-h par point. On les suppose tirés d'une loi normale.

1. Calculer la moyenne $\bar{r}$ et l'écart type $s$ des ratios, en divisant par $n - 1$.
2. Encadrer le ratio **moyen** de l'entreprise à 95 %, avec le coefficient 2,78 de Student pour 5 valeurs.
3. Encadrer le ratio **du prochain projet** à 95 %. Son écart type est $s\sqrt{1 + \frac{1}{n}}$ : expliquer pourquoi.
4. Le commercial propose de signer à 130 j-h. Qu'en penser ?
5. Calculer la charge tenue 9 fois sur 10, avec le coefficient 1,53. La comparer au P90 de l'exemple et décider.

**Rappel.** [Estimation et tests](../../mathematiques/fil-4-statistiques/estimation-tests-hypothese.md) : l'écart type d'une moyenne de $n$ valeurs est $s/\sqrt{n}$. Avec peu de valeurs, on remplace le coefficient de la loi normale par celui de Student, plus grand.

**Solution**

1. $\bar{r} = 4{,}99/5 = 0{,}998$. La somme des carrés des écarts vaut 0,02088 :

$$s = \sqrt{\frac{0{,}02088}{4}} \approx 0{,}0722 \text{ j-h par point}$$

2. La demi-largeur vaut $2{,}78 \times 0{,}0722/\sqrt{5} \approx 0{,}090$. Le ratio moyen est entre 0,91 et 1,09.

3. Deux incertitudes s'ajoutent : un projet s'écarte de la moyenne, et la moyenne elle-même est mal connue. Ce sont deux causes indépendantes, donc leurs **variances** s'additionnent (règle 2) :

$$s^2 + \frac{s^2}{n} = s^2\left(1 + \frac{1}{n}\right)$$

   La demi-largeur vaut $2{,}78 \times 0{,}0722 \times \sqrt{1{,}2} \approx 0{,}220$. Le prochain ratio est entre 0,78 et 1,22, soit entre 101 et 158 j-h.

4. 130 est la moyenne : on perdrait de l'argent une fois sur deux.

5. Le ratio vaut $0{,}998 + 1{,}53 \times 0{,}0722 \times \sqrt{1{,}2} \approx 1{,}119$, donc la charge vaut $130 \times 1{,}119 \approx 145{,}5$ j-h. Le calcul lot par lot donnait 144,4.

**Décision.** Deux méthodes sans rapport entre elles donnent 144 et 146. On signe à 146 j-h. Si le client exige 130, on lui propose de réduire le contenu.

Ce programme refait le calcul. Ajoutez un projet fini à la liste, et cherchez le coefficient de Student qui correspond au nouveau nombre de valeurs :

```python run
from math import sqrt
from statistics import mean, stdev

SIZE, STUDENT_90 = 130, 1.53          # points, coefficient pour 5 valeurs
ratios = [0.92, 1.04, 0.98, 1.10, 0.95]


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


center, spread = mean(ratios), stdev(ratios)
next_spread = spread * sqrt(1 + 1 / len(ratios))
limit = center + STUDENT_90 * next_spread
print(f"moyenne {fr(center, 3)}, écart type {fr(spread, 4)}")
print(f"charge tenue 9 fois sur 10 : {fr(SIZE * limit, 1)} j-h")
```

![Exercice 7 : les cinq ratios mesurés, l'intervalle du ratio moyen de 0,91 à 1,09 et celui du prochain projet, de 0,78 à 1,22](img/estimation-prochain-projet.svg)

**Sur le graphe.**

- **Barre bleue.** Où se trouve la moyenne de l'entreprise.
- **Barre violette.** Où tombera un seul projet : deux fois et demie plus large.
- **Interprétation.** Avec cent projets d'expérience, la barre bleue deviendrait très courte. La violette resterait longue : chaque projet garde ses surprises.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Un lot est estimé à 6, 9 et 18 jours. Calculez sa moyenne attendue et son écart type.
2. Deux lots indépendants ont des écarts types de 6 et 8 jours. Quel est l'écart type des deux ensemble ?
3. Un projet a une moyenne de 200 jours et un écart type de 10 jours. Combien promettre pour avoir 90 chances sur 100 de tenir ?
4. « La somme des valeurs probables donne une promesse raisonnable. » Vrai ou faux ? Justifiez par une phrase.
5. Votre ratio vient de projets de 8 à 20 tonnes. Pouvez-vous l'utiliser pour 60 tonnes ? Pourquoi ?

**Solution**

1. **10 jours et 2 jours.** $(6 + 36 + 18)/6 = 10$ et $(18 - 6)/6 = 2$. À revoir : [Règle 1](#regle-1-trois-valeurs-par-lot-ecrites-avant-d-en-parler).
2. **10 jours.** $\sqrt{36 + 64} = 10$. À revoir : [Règle 2](#regle-2-additionner-les-moyennes-et-les-variances-jamais-les-pires-cas).
3. **Environ 213 jours.** $200 + 1{,}28 \times 10 = 212{,}8$. À revoir : [Règle 3](#regle-3-promettre-avec-un-niveau-de-confiance).
4. **Faux : elle est dépassée la plupart du temps**, car chaque lot a plus de place pour le retard que pour l'avance. À revoir : [Pièges classiques](#pieges-classiques).
5. **Non.** On n'a aucun projet de cette taille, et le travail y est différent. À revoir : [Règle 4](#regle-4-verifier-avec-les-projets-deja-finis).

## L'essentiel

- Une estimation est une fourchette avec des chances. Une promesse est un nombre choisi dedans.
- Chaque lot reçoit trois valeurs, écrites avant d'en parler :
  - $\boldsymbol{t_e = \dfrac{a + 4m + b}{6}}$
  - $\boldsymbol{\sigma = \dfrac{b - a}{6}}$
- On additionne les moyennes. Pour des lots indépendants, on additionne aussi les variances :
  - $\boldsymbol{\sigma_T = \sqrt{\sum_i \sigma_i^2}}$
- On promet avec 90 chances sur 100 :
  - $\boldsymbol{P_{90} = T + 1{,}28\,\sigma_T}$
- On vérifie avec les projets finis, de même nature et de même taille.
- Si l'enveloppe est trop petite, on retire du travail. On ne baisse pas l'estimation.
- Image mentale : pour un train à ne pas manquer, on ne part pas à l'heure du trajet moyen. On ajoute une marge, et on sait pourquoi.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / règle / formule | Section |
|---|---|---|
| Estimer un lot | trois valeurs, puis (optimiste + 4 × probable + pessimiste) ÷ 6 | Règle 1 |
| Mesurer l'incertitude d'un lot | (pessimiste − optimiste) ÷ 6 | Règle 1 |
| Éviter que le chef influence l'équipe | planning poker : cartes montrées en même temps | Règle 1 |
| Additionner des lots indépendants | somme des moyennes ; racine de la somme des variances | Règle 2 |
| Additionner des lots de même cause | somme des écarts types | Règle 2, exercice 5 |
| Choisir une promesse | moyenne + 1,28 écart type pour 90 % ; + 1,645 pour 95 % | Règle 3 |
| Vérifier une estimation | taille du besoin × ratio des projets finis semblables | Règle 4 |
| Savoir si c'est le moment de promettre | cône : facteur 4 au cadrage, 1,25 au cahier des charges final | Règle 5 |
| Tenir une enveloppe trop petite | retirer des lots, recalculer le P90, faire valider | Exercice 6 |
| Chiffrer un prochain projet avec peu d'historique | moyenne + coefficient de Student × écart type × $\sqrt{1 + 1/n}$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [GAO, *Cost Estimating and Assessment Guide*, GAO-20-195G, 2020 (PDF en anglais)](https://www.energy.gov/sites/default/files/2024-08/gao-20-195g.pdf) : cône d'incertitude (chapitre 2), estimation paramétrique, trois valeurs, tirages au hasard et lots liés (chapitre 12).
- [Laurent Tournier, *Probabilités et statistiques*, université Paris 13, 2013-2014 (PDF)](https://www.math.univ-paris13.fr/~tournier/fichiers/ccs/poly_et_TD.pdf) : variance d'une somme, loi normale.

## Vidéos et liens

- [Programme du BUT Génie mécanique et productique, annexe 10 (PDF)](https://cache.media.education.gouv.fr/file/SP4-MESRI-26-5-2022/13/4/spe617_annexe10_1426134.pdf)
- [Vidéos : estimer un projet avec trois valeurs, méthode PERT (YouTube)](https://www.youtube.com/results?search_query=estimation+projet+PERT+trois+points)

[Annuaire des ressources management de projet (guides, certifications, études de cas)](../parcours/ressources.md)
