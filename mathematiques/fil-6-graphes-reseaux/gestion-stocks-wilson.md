---
id: Timmy-MAT-GRA-GSTO-001
titre: Gestion des stocks : le lot économique de Wilson
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, gestion des stocks, Wilson, lot économique, coût de passation, coût de possession, lean]
ordre: 9
resume: Commander gros remplit le magasin, commander petit multiplie les commandes. Le coût total de ces deux factures a un minimum, le lot économique de Wilson, que l'on trouve en annulant une dérivée. La même formule montre pourquoi réduire les temps de réglage fait fondre les stocks.
---

> **Fil rouge 6 (graphes & réseaux)** · **Vient de** : [programmation linéaire](programmation-lineaire.md) · [la dérivation](../fil-1-linearite/derivation-vitesse.md) (fil 1) · [fonction inverse](../fil-1-linearite/fonctions-reference-second-degre.md) (fil 1) · **Sert à** : [files d'attente et dimensionnement](files-attente-dimensionnement.md), taille des lots de production, [kaizen et SMED](../../management-de-projet/fil-3-qualite-lean/kaizen.md) (management de projet)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · 2e année ; ressources R3.08 et R4.07 « Organisation et pilotage industriel » (semestres 3 et 4), à la suite de R2.09 (semestre 2) ; composante essentielle « en assurant la gestion et la traçabilité des flux physiques et de données » · outils de mathématiques du lycée (fonction inverse, dérivée, tableau de variations, minimum d'une fonction)

**À la fin de ce cours, vous saurez :**

- calculer un lot économique et son coût (exercices 1 et 2) ;
- dire si une remise du fournisseur vaut la peine (exercice 3) ;
- choisir un lot quand les cartons l'imposent (exercice 4) ;
- relier le temps de réglage, la taille des lots et le stock (exercices 5 et 6) ;
- fixer un stock de sécurité et un point de commande (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Deux factures opposées

<!-- zone-niveau deux-factures : Terminale → BAC+2 -->
::: niveau Terminale
Un atelier consomme 2 400 roulements par an, payés 12 € pièce. À chaque commande, il paie des frais fixes (saisie, réception, contrôle, transport) : 45 €, quelle que soit la quantité commandée.

Garder des pièces au magasin coûte aussi de l'argent : chaque année, 20 % de leur valeur. Pour un roulement, c'est 20 % de 12 €, soit $12 \times 0{,}20 = 2{,}40$ € par an.
:::

::: niveau BAC+1
Un atelier consomme $D = 2\,400$ roulements par an, à $p_u = 12$ € pièce. Chaque commande coûte des frais fixes (saisie, réception, contrôle, transport) : c'est le **coût de passation** $C_L = 45$ €, indépendant de la quantité.

Entre deux livraisons, les roulements immobilisent de l'argent, prennent de la place, doivent être assurés : c'est le **coût de possession**. Il s'exprime par un **taux de possession** $t = 20$ % de la valeur stockée par an, soit $p_u \, t = 2{,}40$ € par pièce et par an.
:::

::: niveau BAC+2
Un atelier consomme 2 400 roulements par an. À chaque commande, il paie des frais fixes : la saisie, la réception, le contrôle, le transport, soit 45 € quelle que soit la quantité.

Entre deux livraisons, les roulements attendent au magasin : ils immobilisent de l'argent, prennent de la place, doivent être assurés. Ce coût de stockage vaut chaque année 20 % de la valeur des pièces stockées.
:::

<!-- zone-niveau lot-economique : Terminale → BAC+2 -->
::: niveau Terminale
- **Commander gros**, par exemple 600 roulements à la fois : $2\,400 / 600 = 4$ commandes, soit $4 \times 45 = 180$ € de frais fixes. Mais le magasin garde en moyenne 300 pièces (la moitié d'une commande, on le voit plus bas), soit $300 \times 2{,}40 = 720$ € de stockage. Total : 900 €.
- **Commander petit**, par exemple 100 roulements à la fois : 50 pièces en moyenne, soit 120 € de stockage. Mais il faut 24 commandes, soit $24 \times 45 = 1\,080$ € de frais fixes. Total : 1 200 €.

Le coût total dépend donc de la quantité $Q$ commandée à chaque fois : c'est une **fonction** de $Q$, définie pour $Q > 0$. Il y a $2\,400 / Q$ commandes à 45 € et $Q / 2$ pièces en moyenne à 2,40 € :

$$C(Q) = \frac{2\,400}{Q} \times 45 + \frac{Q}{2} \times 2{,}40 = \frac{108\,000}{Q} + 1{,}2 \, Q$$

Avec les outils de Terminale (dérivée, signe de la dérivée, tableau de variations), on cherche la valeur de $Q$ où cette fonction est **minimale**.

Ce lot s'appelle le **lot économique**, donné par la formule de Wilson (1934) : pour les roulements, 300 pièces, pour un coût de 720 €.

La gestion des stocks n'est pas au programme de Terminale. En BUT Génie mécanique et productique, elle se rattache aux ressources « Organisation et pilotage industriel » : R2.09 en 1re année, puis R3.08 et R4.07 en 2e année.
:::

::: niveau BAC+1
- **Commander gros** : peu de commandes, peu de frais de passation, mais un magasin plein : la possession monte.
- **Commander petit** : un magasin presque vide, mais des commandes à répétition : la passation monte.

Le coût annuel est donc une fonction $C$ de la taille de lot $Q$ sur $]0 ; +\infty[$. Elle additionne une partie décroissante (la passation, en $1/Q$) et une partie croissante (la possession, proportionnelle à $Q$).

Son minimum se trouve par une étude de fonction (dérivée, tableau de variations), outil vu en Terminale. Ce lot est le **lot économique**, donné par la formule de Wilson (1934) : 300 roulements ici. Ce vocabulaire de gestion des flux se rattache à la ressource R2.09 « Organisation et pilotage industriel » du semestre 2.
:::

::: niveau BAC+2
- **Commander gros**, c'est peu de commandes, donc peu de frais fixes, mais un magasin plein : le coût de **possession** monte.
- **Commander petit**, c'est un magasin presque vide, mais des commandes à répétition : le coût de **passation** monte.

Entre les deux, il existe une taille de commande qui rend la facture totale la plus petite possible : le **lot économique**, calculé par la formule de Wilson (1934).
:::

::: facile
Chaque commande coûte des frais fixes.
Garder des pièces au magasin coûte aussi de l'argent.
Commander beaucoup : le magasin coûte cher.
Commander peu : les commandes coûtent cher.
La **formule de Wilson** donne la meilleure quantité à commander.
:::

## Le stock en dents de scie

<!-- zone-niveau dents-de-scie : Terminale → BAC+2 -->
::: niveau Terminale
On suppose que l'atelier consomme les roulements régulièrement. S'il commande 300 pièces à chaque fois, il passe $2\,400 / 300 = 8$ commandes par an, une toutes les $52 / 8 = 6{,}5$ semaines.

À chaque livraison, le stock monte d'un coup à 300, puis il baisse régulièrement jusqu'à 0, juste au moment de la livraison suivante. Le dessin du stock dans le temps ressemble à une lame de scie.

Sur une dent, le stock au bout de $x$ semaines est donné par la fonction affine $s(x) = 300 - \dfrac{300}{6{,}5} \, x$, pour $x$ dans $[0 ; 6{,}5]$. Le stock moyen est la **valeur moyenne** de $s$ sur $[0 ; 6{,}5]$. L'intégrale est l'aire du triangle sous la dent :

$$\int_0^{6{,}5} s(x) \, \mathrm{d}x = \frac{6{,}5 \times 300}{2} = 975$$

On divise par la durée de la dent :

$$\frac{1}{6{,}5} \int_0^{6{,}5} s(x) \, \mathrm{d}x = \frac{975}{6{,}5} = 150$$

Le stock moyen est la moitié d'une commande : pour des commandes de $Q$ pièces, il vaut $Q/2$. C'est ce **demi-lot** qui coûte du stockage toute l'année.
:::

::: niveau BAC+1
On suppose la consommation régulière, au rythme de $D$ pièces par an. Avec des lots de $Q$ pièces, un cycle dure $T = Q / D$ : pour $Q = 300$, $T = 300 / 2\,400 = 0{,}125$ an, soit 6,5 semaines.

Sur un cycle, le stock $s(\tau) = Q \left(1 - \dfrac{\tau}{T}\right)$ décroît linéairement de $Q$ à 0, puis remonte d'un coup à $Q$ à la livraison suivante : la courbe est en dents de scie.

Le stock moyen est la valeur moyenne de $s$ sur un cycle, $\dfrac{1}{T} \displaystyle\int_0^T s(\tau) \, \mathrm{d}\tau = \dfrac{Q}{2}$, l'aire du triangle divisée par sa base : 150 roulements pour $Q = 300$. C'est ce **demi-lot** qui coûte de la possession toute l'année.
:::

::: niveau BAC+2
On suppose la consommation régulière. Si l'on commande $Q$ pièces à chaque fois, le stock monte d'un coup à $Q$ à la livraison. Il descend ensuite en ligne droite jusqu'à 0, juste au moment de la livraison suivante. Le dessin du stock dans le temps ressemble à une lame de scie.

Sur chaque dent, le stock passe de $Q$ à 0 de façon régulière : en moyenne, il y a $Q/2$ pièces au magasin. C'est ce **demi-lot** qui coûte de la possession toute l'année.
:::

![Stock de roulements sur une année avec des commandes de 300 pièces : il monte à 300 à chaque livraison puis descend régulièrement à 0 en 6,5 semaines ; 8 livraisons par an ; le stock moyen vaut 150, la moitié du lot](img/wil-dents.svg)

```mermaid
flowchart TB
    Q["Taille du lot Q"] --> N["Nombre de<br/>commandes : D / Q"]
    Q --> M["Stock moyen :<br/>Q / 2"]
    N --> P["Passation :<br/>descend si Q grandit"]
    M --> H["Possession :<br/>monte si Q grandit"]
    P --> T["Coût total :<br/>un minimum"]
    H --> T
```

::: facile
À la livraison, le stock monte d'un coup.
Ensuite, le stock baisse régulièrement.
Le dessin ressemble à une **scie**.
En moyenne, le magasin garde la moitié d'une commande.
:::

## Le vocabulaire

| Terme | Signification | À l'atelier |
|---|---|---|
| demande annuelle $D$ | pièces consommées par an | 2 400 roulements |
| lot $Q$ | pièces commandées à chaque fois | 300 roulements |
| coût de passation $C_L$ | frais fixes d'une commande ou d'un lancement de série | 45 € |
| taux de possession $t$ | coût annuel du stockage, en part de la valeur stockée | 20 % par an |
| stock moyen | pièces présentes en moyenne au magasin | $Q/2$ |
| lot économique $Q^*$ | lot qui rend le coût total minimal | formule de Wilson |

> **À retenir** : le coût de passation baisse quand le lot grossit, le coût de possession monte. Le lot économique de Wilson est la taille de commande qui rend leur somme la plus petite ; à ce lot, les deux coûts sont égaux.

# Les formules

## Le stock moyen : un demi-lot

Le stock descend régulièrement de $Q$ à 0 pendant chaque cycle. Sa valeur moyenne est le milieu :

$$\text{stock moyen} = \frac{Q}{2}$$

Le nombre de commandes par an est la demande divisée par le lot :

$$N = \frac{D}{Q}$$

::: demonstration Le stock moyen et le nombre de commandes

**Données.** Des lots de taille $Q$, livrés quand le stock arrive à 0 ; une demande régulière de $D$ pièces par an. On note $\tau$ la durée d'un cycle, en années.

**On cherche.** Le stock moyen et le nombre $N$ de commandes par an.

**Raisonnement.** Démonstration directe : la valeur moyenne du stock est l'aire sous sa courbe pendant un cycle, divisée par la durée du cycle.

**Étape 1, la valeur moyenne.**

:::: calcul La moyenne du stock sur un cycle
- [3] Le stock part de $Q$ et descend en ligne droite jusqu'à 0 à la date $\tau$ :

  $$S(x) = Q \left(1 - \frac{x}{\tau}\right)$$

- [4] Sous cette droite, l'aire $A$ est celle d'un triangle rectangle de côtés $\tau$ et $Q$ :

  $$A = \frac{Q \, \tau}{2}$$

- [1] On divise par la durée $\tau$ du cycle :

  $$\bar{S} = \frac{A}{\tau} = \frac{Q}{2}$$

::::

Tous les cycles sont identiques : la moyenne de l'année est celle d'un cycle.

**Étape 2, le nombre de commandes.** Les $N$ lots de l'année couvrent exactement la demande :

$$N \, Q = D$$

On divise par $Q$ :

$$N = \frac{D}{Q}$$

**Conclusion.** Le stock vaut en moyenne un demi-lot, et on commande $D / Q$ fois par an.

**Source.** [Ian Schindler, *La gestion des stocks*, université de Toulouse, 2018, proposition 1, points 1 et 3](https://www.math.univ-toulouse.fr/~schindle/cours/gestion_stocks.pdf)

:::

**Ce que cela représente.**

- **Données.** Des lots de $Q = 300$ roulements pour $D = 2\,400$ roulements par an (dessin des dents de scie).
- **Méthode.** $N = D / Q = 2\,400 / 300 = 8$ livraisons, une toutes les $52 / 8 = 6{,}5$ semaines.
- **Résultat.** Stock moyen : $Q / 2 = 150$, la ligne verte à mi-hauteur des dents.
- **Interprétation.** Toute l'année, on paie le stockage d'un demi-lot.

## Le coût total : une somme de deux courbes

Une pièce de prix $p_u$ coûte $p_u \times t$ par an quand elle reste au magasin : c'est son « loyer ». Pour les roulements, $12 \times 0{,}20 = 2{,}40$ € par an et par pièce. Le coût de gestion annuel du stock est :

$$C(Q) = \underbrace{\frac{D}{Q} \, C_L}_{\text{passation}} + \underbrace{\frac{Q}{2} \, p_u \, t}_{\text{possession}}$$

La passation est une fonction **inverse** de $Q$ : elle chute quand $Q$ grandit. La possession est une fonction **linéaire** : elle monte en droite. Ce coût ne comprend pas le prix d'achat des pièces, qui vaut $D \times p_u$ quelle que soit la taille des lots.

::: demonstration D'où vient le coût de gestion

**Données.** Une demande $D$ par an, des lots de taille $Q$, un coût $C_L$ par commande, un prix $p_u$ par pièce, un taux de possession $t$ par an.

**On cherche.** Le coût de gestion annuel $C(Q)$.

**Raisonnement.** Démonstration directe : on écrit chaque coût comme une quantité multipliée par un prix unitaire, puis on additionne.

**Étape 1, le coût annuel.**

:::: calcul Passation plus possession
- [3] On passe $N$ commandes par an, à $C_L$ chacune, avec $N = D / Q$ :

  $$C_1(Q) = N \, C_L = \frac{D}{Q} \, C_L$$

- [4] Garder une pièce un an coûte $p_u \, t$. Le magasin contient en moyenne $Q / 2$ pièces :

  $$C_2(Q) = \frac{Q}{2} \, p_u \, t$$

- [1] On additionne :

  $$C(Q) = \frac{D}{Q} \, C_L + \frac{Q}{2} \, p_u \, t$$

::::

**Étape 2, ce que le coût ne contient pas.** L'achat des pièces coûte $D \, p_u$ par an. Ce terme ne dépend pas de $Q$ : il ne change pas le meilleur lot, tant que le prix ne dépend pas de la quantité.

**Conclusion.** Le coût de gestion est la somme d'une fonction inverse et d'une fonction linéaire de $Q$.

**Source.** [Ian Schindler, *La gestion des stocks*, université de Toulouse, 2018, proposition 1, point 4](https://www.math.univ-toulouse.fr/~schindle/cours/gestion_stocks.pdf)

:::

**Ce que cela représente.**

- **Données.** La courbe orange (passation) descend, la droite bleue (possession) monte.
- **Méthode.** On additionne : $C(300) = \frac{2\,400}{300} \times 45 + 150 \times 2{,}40$.
- **Résultat.** $C(300) = 360 + 360 = 720$ € : le fond de la courbe violette, au-dessus du croisement.
- **Interprétation.** Au minimum, les deux coûts sont égaux.

![Coûts annuels selon la taille du lot Q : la passation 108 000 / Q descend, la possession 1,2 Q monte, le coût total, leur somme, a un minimum de 720 € pour Q = 300, là où les deux coûts valent 360 € chacun](img/wil-couts.svg)

## Le lot économique : la dérivée s'annule

Au minimum, la tangente à la courbe est horizontale : la [dérivée](../fil-1-linearite/derivation-vitesse.md) est nulle. On obtient la **formule de Wilson** et le coût minimal :

$$Q^* = \sqrt{\frac{2 \, D \, C_L}{p_u \, t}}$$

$$C(Q^*) = \sqrt{2 \, D \, C_L \, p_u \, t}$$

Le nombre de commandes par an vaut alors $N^* = D / Q^*$.

::: demonstration La formule de Wilson

**Données.** $C(Q) = \dfrac{D \, C_L}{Q} + \dfrac{p_u \, t}{2} \, Q$ pour $Q > 0$ ; $D$, $C_L$, $p_u$, $t$ positifs.

**On cherche.** Le lot $Q^*$ de coût minimal, et ce coût.

**Raisonnement.** Démonstration directe : la dérivée du coût s'annule en $Q^*$ et change de signe : c'est un minimum.

**Étape 1, le lot où la dérivée s'annule.**

:::: calcul Le lot économique
- [3] La dérivée de $\dfrac{1}{Q}$ est $-\dfrac{1}{Q^2}$, celle de $Q$ est 1. On dérive chaque terme :

  $$C'(Q) = -\frac{D \, C_L}{Q^2} + \frac{p_u \, t}{2}$$

- [3] On cherche où la dérivée s'annule :

  $$\frac{p_u \, t}{2} = \frac{D \, C_L}{Q^2}$$

- [4] On multiplie par $2Q^2$ et on divise par $p_u \, t$ :

  $$Q^2 = \frac{2 \, D \, C_L}{p_u \, t}$$

- [1] $Q$ est positif, on prend la racine carrée :

  $$Q^* = \sqrt{\frac{2 \, D \, C_L}{p_u \, t}}$$

::::

**Étape 2, le signe de la dérivée.** Pour $Q < Q^*$, le terme $\dfrac{D \, C_L}{Q^2}$ est plus grand qu'en $Q^*$ : la dérivée est négative et le coût baisse. Pour $Q > Q^*$, c'est l'inverse : le coût monte. C'est bien un minimum.

**Étape 3, le coût minimal.**

:::: calcul Le coût au lot économique
- [3] L'égalité de l'étape 1, multipliée par $Q^*$, montre que les deux termes du coût sont égaux :

  $$\frac{D \, C_L}{Q^*} = \frac{p_u \, t}{2} \, Q^*$$

- [4] Le coût vaut donc deux fois le second terme :

  $$C(Q^*) = p_u \, t \, Q^* = p_u \, t \, \sqrt{\frac{2 \, D \, C_L}{p_u \, t}}$$

- [1] On fait entrer $p_u \, t$ sous la racine, au carré, et on simplifie :

  $$C(Q^*) = \sqrt{2 \, D \, C_L \, p_u \, t}$$

::::

**Conclusion.** Le coût de gestion est minimal pour $Q^* = \sqrt{2 D C_L / (p_u t)}$ ; à ce lot, passation et possession sont égales et le coût vaut $\sqrt{2 D C_L p_u t}$.

**Source.** [Ian Schindler, *La gestion des stocks*, université de Toulouse, 2018, modèle de Wilson, équations 10 à 12](https://www.math.univ-toulouse.fr/~schindle/cours/gestion_stocks.pdf)

:::

**Ce que cela représente.**

- **Données.** Autour de $Q^* = 300$, la tangente orange est horizontale.
- **Méthode.** On calcule le coût à côté du minimum : $C(250) = 432 + 300 = 732$ et $C(350) \approx 309 + 420 = 729$.
- **Résultat.** $732 / 720 \approx 1{,}017$ : moins de 2 % de plus que le minimum.
- **Interprétation.** Le fond est plat : on peut arrondir $Q^*$ à un conditionnement pratique (palette, boîte) sans perdre grand-chose.

![Au minimum Q* = 300, la tangente à la courbe du coût total est horizontale : la dérivée s'annule ; le fond est plat : un lot de 250 coûte 732 € et un lot de 350 coûte ≈ 729 €, moins de 2 % de plus que 720 €](img/wil-minimum.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $D$ | demande annuelle | 2 400 roulements par an |
| $Q$ | taille d'une commande | 300 roulements |
| $C_L$ | coût d'une commande ou d'un lancement | 45 € |
| $p_u$ | prix d'une pièce | 12 € |
| $t$ | taux de possession annuel | 20 % = 0,20 |
| $p_u \, t$ | coût annuel de stockage d'une pièce | 2,40 € par an |
| $Q^*$, $N^*$ | lot économique, nombre de commandes par an | 300 pièces, 8 commandes |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    L["Programmation<br/>linéaire (BUT)"] --> W["Lot économique<br/>de Wilson (BUT)"]
    D["Dérivée nulle<br/>au minimum (fil 1)"] --> W
    W --> F["Files d'attente,<br/>dimensionner (BUT)"]
    W --> K["SMED et kaizen<br/>(management)"]
```

La [programmation linéaire](programmation-lineaire.md) cherchait le meilleur plan sur les sommets d'un polygone, parce que tout y était linéaire. Ici, le coût de passation est une fonction inverse : la courbe du coût total est arrondie.

Son minimum est au fond d'une vallée, là où la [dérivée](../fil-1-linearite/derivation-vitesse.md) s'annule. C'est le même geste qu'avec le sommet d'une parabole, appliqué à une [fonction inverse](../fil-1-linearite/fonctions-reference-second-degre.md) plus une droite.

La formule donne aussi un argument chiffré pour le lean : si l'on divise le coût de lancement $C_L$, le lot économique baisse et le stock fond. C'est le but de la méthode SMED, présentée avec le [kaizen](../../management-de-projet/fil-3-qualite-lean/kaizen.md).

Le maillon suivant, les [files d'attente](files-attente-dimensionnement.md), fait un autre compromis entre deux coûts : celui des postes de travail et celui de l'attente.

# Exemple travaillé

**Le stock de roulements.** L'atelier consomme 2 400 roulements par an, payés 12 € pièce. Une commande coûte 45 € de frais fixes et le taux de possession est de 20 % par an. Quelle quantité commander, et combien de fois par an ?

**Étape 1, le loyer d'une pièce.**

$$p_u \, t = 12 \times 0{,}20 = 2{,}40 \text{ € par an}$$

**Étape 2, le lot économique.**

$$Q^* = \sqrt{\frac{2 \times 2\,400 \times 45}{2{,}40}} = \sqrt{\frac{216\,000}{2{,}40}} = \sqrt{90\,000} = 300 \text{ roulements}$$

**Étape 3, le rythme des commandes.**

$$N^* = \frac{2\,400}{300} = 8 \text{ commandes par an}$$

Sur 52 semaines, une commande toutes les :

$$\frac{52}{8} = 6{,}5 \text{ semaines}$$

**Étape 4, le coût minimal.**

$$C(300) = 8 \times 45 + 150 \times 2{,}40 = 360 + 360 = 720 \text{ € par an}$$

On retrouve la formule directe :

$$\sqrt{2 \times 2\,400 \times 45 \times 2{,}40} = \sqrt{518\,400} = 720$$

**Étape 5, comparer à une commande unique.** Commander les 2 400 roulements en une fois coûte :

$$C(2\,400) = 1 \times 45 + 1\,200 \times 2{,}40 = 45 + 2\,880 = 2\,925 \text{ € par an}$$

C'est environ quatre fois le coût minimal : le lot économique fait gagner plus de 2 000 € par an sur une seule référence.

![Exemple : 1. coût total selon Q, 720 € au lot de 300, 2 925 € si l'on commande les 2 400 pièces d'un coup ; 2. stock sur une année : dents de 300 pièces contre une seule dent de 2 400 pièces, stock moyen 150 contre 1 200](img/wil-graphe-ex.svg)

**Sur le graphe.**

- **Dessin 1.** Le point vert est au fond de la courbe, à 720 € ; le point rouge, au bout à droite, à 2 925 €.
- **Dessin 2, en rouge.** Une seule commande : 2 400 pièces au départ, 1 200 en moyenne.
- **Dessin 2, en vert.** 8 commandes de 300 : 150 pièces en moyenne.
- **Interprétation.** Le stock moyen est 8 fois plus petit, d'où l'écart de coût.

# Pièges classiques

> **Piège classique** : payer la possession sur tout le lot. Le stock ne vaut $Q$ que le jour de la livraison ; il est en moyenne de $Q/2$. Avec $Q$ au lieu de $Q/2$, la possession est comptée deux fois, et le lot calculé est trop petit d'un facteur $\sqrt{2}$ : ≈ 212 roulements au lieu de 300.

> **Piège n°2** : mettre le taux sans le prix. Le taux $t = 20$ % s'applique à la **valeur** du stock. Le coût annuel d'une pièce stockée est $p_u \, t = 2{,}40$ €, pas 0,20. Avec 0,20 au dénominateur, on trouve $Q^* = \sqrt{1\,080\,000} \approx 1\,039$ roulements, trois fois et demie trop.

> **Piège n°3** : mélanger les unités de temps. $D$ et $t$ doivent être sur la même période. Avec une demande de 200 roulements **par mois** et un taux de 20 % **par an**, il faut d'abord écrire $D = 2\,400$ par an (ou $t = 20/12$ % par mois). Sinon, $Q^*$ est faux d'un facteur $\sqrt{12} \approx 3{,}5$.

> **Piège n°4** : croire qu'un lancement deux fois moins cher divise le lot par deux. $C_L$ est sous une racine carrée. Avec $C_L = 22{,}50$ € au lieu de 45 €, le lot passe de 300 à $\sqrt{45\,000} \approx 212$ roulements, pas à 150. Pour diviser le lot par 2, il faut diviser le coût de lancement par **4**.

> **Piège n°5** : commander quand le magasin est vide. La livraison n'est pas immédiate. Dans l'exercice 7, l'atelier consomme en moyenne 100 roulements pendant le délai : en commandant à 0, il s'arrête à chaque fois. Wilson dit **combien** commander ; le point de commande, demande du délai plus stock de sécurité, dit **quand**.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les filtres à huile de la maintenance

**Difficulté : 1/5**

**Énoncé.** Le service maintenance consomme 3 600 filtres à huile par an. Un filtre coûte 4 €, une commande coûte 50 € de frais fixes et le taux de possession est de 25 % par an.

1. Calculer le loyer annuel d'un filtre, $p_u \, t$.
2. Calculer le lot économique $Q^*$ et le nombre de commandes par an.
3. Calculer le coût de gestion minimal.

**Solution**

1. **Le loyer.** $p_u \, t = 4 \times 0{,}25 = 1$ € par filtre et par an.
2. **Le lot.** $Q^* = \sqrt{2 \times 3\,600 \times 50 / 1} = \sqrt{360\,000} = 600$ filtres, soit $3\,600 / 600 = 6$ commandes par an, une tous les deux mois.
3. **Le coût.** $C(600) = 6 \times 50 + 300 \times 1 = 300 + 300 = 600$ € par an.

::: demonstration

**Données.** $D = 3\,600$ filtres par an ; $C_L = 50$ € ; $p_u = 4$ € ; $t = 0{,}25$ par an.

**On cherche.** Le lot économique $Q^*$, le nombre de commandes $N^*$ et le coût $C(Q^*)$.

**Raisonnement.** Démonstration directe : on applique la formule de Wilson, puis le coût de gestion au lot trouvé.

**Étape 1, les formules.** Le lot économique est :

$$Q^* = \sqrt{\frac{2 \, D \, C_L}{p_u \, t}}$$

Le nombre de commandes et le coût de gestion s'en déduisent :

$$N^* = \frac{D}{Q^*} \qquad C(Q^*) = N^* \, C_L + \frac{Q^*}{2} \, p_u \, t$$

**Étape 2, le loyer d'un filtre.**

$$p_u \, t = 4 \times 0{,}25 = 1$$

**Étape 3, le lot économique.**

$$Q^* = \sqrt{\frac{2 \times 3\,600 \times 50}{1}} = \sqrt{360\,000} = 600$$

**Étape 4, le nombre de commandes.**

$$N^* = \frac{3\,600}{600} = 6$$

**Étape 5, le coût de gestion.**

$$C(600) = 6 \times 50 + \frac{600}{2} \times 1 = 300 + 300 = 600$$

**Conclusion.** On commande 600 filtres, 6 fois par an, pour un coût de gestion de 600 € par an.

:::

```python run
from math import sqrt

DEMAND = 3600          # filtres par an
ORDER_COST = 50        # € par commande
UNIT_PRICE = 4         # € par filtre
HOLDING_RATE = 0.25    # par an

rent = UNIT_PRICE * HOLDING_RATE
lot = sqrt(2 * DEMAND * ORDER_COST / rent)
orders = DEMAND / lot
cost = orders * ORDER_COST + lot / 2 * rent
print(f"loyer d'un filtre : {rent:g} € par an")
print(f"lot économique : {lot:g} filtres, {orders:g} commandes par an")
print(f"coût de gestion : {cost:g} € par an")
```

![Exercice 1 : filtres à huile, coût de gestion selon le lot Q ; passation 180 000 / Q, possession 0,5 Q ; minimum 600 € par an pour Q* = 600 filtres, où passation et possession valent 300 € chacune ; 6 commandes par an](img/wil-filtres.svg)

**Sur le graphe.**

- **Courbe violette.** Le coût de gestion, somme des deux autres ; son fond est à 600 €, pour 600 filtres.
- **Point noir.** La passation (orange) et la possession (bleue) s'y croisent, à 300 € chacune.
- **Interprétation.** Au lot économique, on paie autant pour commander que pour stocker.

## Exercice 2 — Le lot de la visserie

**Difficulté : 2/5**

Un atelier consomme 12 000 vis par an, à 0,50 € la vis. Une commande coûte 15 € et le taux de possession est de 25 % par an.

1. Calculez le lot économique et le nombre de commandes par an.
2. Calculez le coût de gestion minimal.

**Solution**

1. Le loyer d'une vis est $0{,}50 \times 0{,}25 = 0{,}125$ € par an. Puis :

   $$Q^* = \sqrt{\frac{2 \times 12\,000 \times 15}{0{,}125}} = \sqrt{2\,880\,000} \approx 1\,697 \text{ vis}$$

   On arrondit au conditionnement, par exemple 1 700 vis. Le nombre de commandes est :

   $$N^* = \frac{12\,000}{1\,700} \approx 7 \text{ commandes par an}$$

2. Le coût minimal est :

   $$C(Q^*) = \sqrt{2 \times 12\,000 \times 15 \times 0{,}125} = \sqrt{45\,000} \approx 212 \text{ € par an}$$

   Une vis coûte très peu à stocker : on peut commander de gros lots.

::: demonstration

**Données.** $D = 12\,000$ vis par an, $p_u = 0{,}50$ €, $C_L = 15$ €, $t = 0{,}25$.

**Raisonnement.** Démonstration directe : on applique la formule de Wilson, puis celle du coût minimal.

Le lot économique et le coût minimal sont :

$$Q^* = \sqrt{\frac{2 \, D \, C_L}{p_u \, t}}$$

Au même lot :

$$C(Q^*) = \sqrt{2 \, D \, C_L \, p_u \, t}$$

Le loyer d'une vis vaut :

$$p_u \, t = 0{,}50 \times 0{,}25 = 0{,}125$$

On remplace dans la formule de Wilson :

$$Q^* = \sqrt{\frac{2 \times 12\,000 \times 15}{0{,}125}}$$

On calcule le quotient :

$$Q^* = \sqrt{2\,880\,000} \approx 1\,697$$

Le nombre de commandes, avec un lot arrondi à 1 700 :

$$N^* = \frac{12\,000}{1\,700} \approx 7{,}1$$

Le coût minimal :

$$C(Q^*) = \sqrt{2 \times 12\,000 \times 15 \times 0{,}125} = \sqrt{45\,000} \approx 212$$

**Conclusion.** Le lot économique est d'environ 1 700 vis, soit 7 commandes par an, pour un coût de gestion d'environ 212 € par an.

:::

```python run
from math import sqrt

DEMAND = 12_000  # D, screws per year
ORDER_COST = 15  # C_L, € per order
UNIT_PRICE = 0.50  # p_u, € per screw
HOLDING_RATE = 0.25  # t, per year
ROUNDED_LOT = 1_700  # Q* rounded to the packaging

holding_cost = UNIT_PRICE * HOLDING_RATE  # € per screw and per year
economic_lot = sqrt(2 * DEMAND * ORDER_COST / holding_cost)
orders_per_year = DEMAND / ROUNDED_LOT
minimum_cost = sqrt(2 * DEMAND * ORDER_COST * holding_cost)
print(f"Q* = {economic_lot:.0f} vis ; N* = {orders_per_year:.1f} commandes ; "
      f"C = {minimum_cost:.0f} €")
ordering = DEMAND / economic_lot * ORDER_COST
holding = economic_lot / 2 * holding_cost
print(f"passation = {ordering:.0f} € ; possession = {holding:.0f} €")
```

![Exercice 2 : visserie, coût total selon le lot ; minimum ≈ 212 € par an pour Q* ≈ 1 697 vis, où passation et possession valent chacune ≈ 106 €](img/wil-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe violette.** Son fond est à ≈ 212 €, au-dessus du croisement de la passation et de la possession, à ≈ 106 € chacune.
- **Position du fond.** Loin à droite, vers 1 700 vis.
- **Interprétation.** La droite bleue de possession monte lentement : le loyer d'une vis n'est que de 0,125 € par an.

## Exercice 3 — Une remise, puis un réglage rapide

**Difficulté : 3/5**

On reprend les roulements de l'exemple : $Q^* = 300$, coût de gestion 720 € par an.

1. Le fournisseur accorde 2 % de remise sur le prix dès 500 roulements par commande. Faut-il en profiter ?
2. Grâce à une réorganisation, une commande ne coûte plus que 15 € au lieu de 45 €. Quel est le nouveau lot économique ?

**Solution**

1. Une remise change le prix d'achat : il faut comparer le coût **total**, achat compris. Sans remise, au lot de 300 :

   $$2\,400 \times 12 + 720 = 28\,800 + 720 = 29\,520 \text{ €}$$

   Avec la remise, au lot de 500, le prix est $12 \times 0{,}98 = 11{,}76$ € et le loyer $11{,}76 \times 0{,}20 = 2{,}352$ € :

   $$2\,400 \times 11{,}76 + \frac{2\,400}{500} \times 45 + 250 \times 2{,}352 = 28\,224 + 216 + 588 = 29\,028 \text{ €}$$

   La remise fait gagner $29\,520 - 29\,028 = 492$ € par an : il faut en profiter, même si le coût de gestion passe de 720 € à 804 €.

2. Avec $C_L = 15$ € :

   $$Q^* = \sqrt{\frac{2 \times 2\,400 \times 15}{2{,}40}} = \sqrt{30\,000} \approx 173 \text{ roulements}$$

   $$C(Q^*) = \sqrt{2 \times 2\,400 \times 15 \times 2{,}40} = \sqrt{172\,800} \approx 416 \text{ € par an}$$

   Le stock moyen passe de 150 à environ 87 roulements et le coût de gestion baisse de ≈ 304 € par an. Réduire le coût d'une commande ou d'un réglage fait fondre le stock.

::: demonstration

**Données.** $D = 2\,400$, $p_u = 12$ €, $t = 0{,}20$, $C_L = 45$ € ; remise de 2 % dès 500 pièces ; puis $C_L = 15$ €.

**Raisonnement.** Raisonnement par disjonction de cas : sans remise, avec remise, puis avec un coût de lancement réduit.

Le coût total additionne l'achat, la passation et la possession :

$$T(Q) = D \, p_u + \frac{D}{Q} \, C_L + \frac{Q}{2} \, p_u \, t$$

Le lot économique et son coût de gestion sont :

$$Q^* = \sqrt{\frac{2 \, D \, C_L}{p_u \, t}}$$

Au même lot :

$$C(Q^*) = \sqrt{2 \, D \, C_L \, p_u \, t}$$

Sans remise, au lot de 300, l'achat et la gestion donnent :

$$2\,400 \times 12 + 720 = 29\,520$$

Avec la remise, le prix et le loyer deviennent :

$$12 \times 0{,}98 = 11{,}76 \qquad 11{,}76 \times 0{,}20 = 2{,}352$$

Au lot de 500, on additionne achat, passation et possession :

$$2\,400 \times 11{,}76 + \frac{2\,400}{500} \times 45 + \frac{500}{2} \times 2{,}352 = 28\,224 + 216 + 588 = 29\,028$$

On compare les deux totaux :

$$29\,520 - 29\,028 = 492$$

Avec $C_L = 15$ €, la formule de Wilson donne :

$$Q^* = \sqrt{\frac{2 \times 2\,400 \times 15}{2{,}40}} = \sqrt{30\,000} \approx 173$$

Le coût de gestion minimal devient :

$$C(Q^*) = \sqrt{2 \times 2\,400 \times 15 \times 2{,}40} = \sqrt{172\,800} \approx 416$$

**Conclusion.** La remise fait gagner 492 € par an ; un lancement à 15 € ramène le lot à ≈ 173 roulements et le coût de gestion à ≈ 416 €.

:::

```python run
from math import sqrt

DEMAND = 2400  # D, bearings per year
UNIT_PRICE = 12  # p_u, € per bearing
HOLDING_RATE = 0.20  # t, per year
ORDER_COST = 45  # C_L, € per order
BASE_LOT = 300  # Q* of the worked example
DISCOUNT = 0.02  # 2 % off the price...
DISCOUNT_LOT = 500  # ...from 500 bearings per order
REDUCED_ORDER_COST = 15  # C_L after the reorganisation, €


def total_cost(lot, price, order_cost=ORDER_COST):
    purchase = DEMAND * price
    ordering = DEMAND / lot * order_cost
    holding = lot / 2 * price * HOLDING_RATE
    return purchase + ordering + holding


discounted_price = UNIT_PRICE * (1 - DISCOUNT)
base_total = total_cost(BASE_LOT, UNIT_PRICE)
discount_total = total_cost(DISCOUNT_LOT, discounted_price)
print(f"sans remise, lot {BASE_LOT} : {base_total:.0f} €")
discount_percent = DISCOUNT * 100
print(f"remise {discount_percent:.0f} %, lot {DISCOUNT_LOT} : "
      f"{discount_total:.0f} €")
holding_cost = UNIT_PRICE * HOLDING_RATE  # € per bearing and per year
economic_lot = sqrt(2 * DEMAND * REDUCED_ORDER_COST / holding_cost)
minimum_cost = sqrt(2 * DEMAND * REDUCED_ORDER_COST * holding_cost)
print(f"C_L = {REDUCED_ORDER_COST} € : Q* = {economic_lot:.0f}, "
      f"gestion = {minimum_cost:.0f} €")
```

![Exercice 3 : 1. coût annuel achat compris : 29 520 € au lot de 300 sans remise, 29 028 € au lot de 500 avec 2 % de remise ; 2. coût de gestion avec un lancement à 45 € (minimum 720 € à 300 pièces) et à 15 € (minimum ≈ 416 € à ≈ 173 pièces)](img/wil-graphe-ex2.svg)

**Sur le graphe.**

- **Dessin 1, courbe violette.** Sans remise, le fond est à 29 520 €.
- **Dessin 1, courbe verte.** Avec remise, dès 500 pièces, elle descend à 29 028 € : la remise vaut plus que l'écart au lot idéal.
- **Dessin 2.** La courbe verte ($C_L = 15$ €) est sous la violette ($C_L = 45$ €), et son fond est plus à gauche, à ≈ 173 pièces.
- **Interprétation.** Moins un lancement coûte, plus les lots et le stock sont petits.

## Exercice 4 — Un ou deux cartons par commande ?

**Difficulté : 3/5**

**Énoncé.** Un atelier consomme 6 000 bagues par an, à 10 € pièce. Une commande coûte 75 € de frais fixes et le taux de possession est de 15 % par an. Le fournisseur ne livre que des cartons entiers de 500 bagues.

1. Calculer le lot économique $Q^*$ et le coût minimal $C(Q^*)$.
2. Comparer le coût de gestion pour un carton ($Q = 500$) et pour deux cartons ($Q = 1\,000$) par commande.
3. Quel choix faire, et de combien dépasse-t-il le minimum ?

**Solution**

1. **L'idéal.** Le loyer vaut $10 \times 0{,}15 = 1{,}5$ €. $Q^* = \sqrt{2 \times 6\,000 \times 75 / 1{,}5} = \sqrt{600\,000} \approx 775$ bagues, et $C(Q^*) = \sqrt{2 \times 6\,000 \times 75 \times 1{,}5} = \sqrt{1\,350\,000} \approx 1\,162$ €.
2. **Les deux cartons.** $C(500) = 12 \times 75 + 250 \times 1{,}5 = 900 + 375 = 1\,275$ € ; $C(1\,000) = 6 \times 75 + 500 \times 1{,}5 = 450 + 750 = 1\,200$ €.
3. **Le choix.** Deux cartons par commande : 1 200 €, environ 3,3 % au-dessus du minimum. Un seul carton dépasserait le minimum de près de 10 %.

::: demonstration

**Données.** $D = 6\,000$ bagues par an ; $C_L = 75$ € ; $p_u = 10$ € ; $t = 0{,}15$ par an ; lots multiples de 500.

**On cherche.** Le meilleur lot parmi 500 et 1 000, et son écart au minimum.

**Raisonnement.** Démonstration directe : le coût $C(Q)$ décroît avant $Q^*$ et croît après ; le meilleur lot permis est donc l'un des deux multiples de 500 qui encadrent $Q^*$, et on les compare.

**Étape 1, les formules.** Le coût de gestion d'un lot $Q$ est :

$$C(Q) = \frac{D}{Q} \, C_L + \frac{Q}{2} \, p_u \, t$$

Il est minimal au lot économique :

$$Q^* = \sqrt{\frac{2 \, D \, C_L}{p_u \, t}}$$

Sa valeur y est :

$$C(Q^*) = \sqrt{2 \, D \, C_L \, p_u \, t}$$

**Étape 2, le lot idéal.**

$$Q^* = \sqrt{\frac{2 \times 6\,000 \times 75}{1{,}5}} = \sqrt{600\,000} \approx 774{,}6$$

On a $500 < 774{,}6 < 1\,000$ : seuls ces deux lots sont candidats.

**Étape 3, le coût minimal.**

$$C(Q^*) = \sqrt{2 \times 6\,000 \times 75 \times 1{,}5} = \sqrt{1\,350\,000} \approx 1\,161{,}9$$

**Étape 4, les deux candidats.**

$$C(500) = \frac{6\,000}{500} \times 75 + \frac{500}{2} \times 1{,}5 = 900 + 375 = 1\,275$$

Avec deux cartons, il y a 6 commandes par an :

$$C(1\,000) = \frac{6\,000}{1\,000} \times 75 + \frac{1\,000}{2} \times 1{,}5 = 450 + 750 = 1\,200$$

**Étape 5, l'écart au minimum.**

$$\frac{1\,200}{1\,161{,}9} \approx 1{,}033$$

**Conclusion.** On commande deux cartons, soit 1 000 bagues : le coût de gestion vaut 1 200 € par an, 3,3 % seulement au-dessus du minimum de 1 162 €.

:::

```python run
from math import sqrt

DEMAND = 6000          # bagues par an
ORDER_COST = 75        # € par commande
UNIT_PRICE = 10        # € par bague
HOLDING_RATE = 0.15    # par an
BOX = 500              # bagues par carton

rent = UNIT_PRICE * HOLDING_RATE


def cost(lot):
    return DEMAND / lot * ORDER_COST + lot / 2 * rent


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


ideal = sqrt(2 * DEMAND * ORDER_COST / rent)
print(f"Q* = {fr(ideal, 1)}, C(Q*) = {fr(cost(ideal), 1)} €")
for boxes in (1, 2):
    lot = boxes * BOX
    excess = (cost(lot) / cost(ideal) - 1) * 100
    print(f"{boxes} carton(s) : C({fr(lot)}) = {fr(cost(lot))} €, + {fr(excess, 1)} %")
```

![Exercice 4 : bagues livrées par cartons de 500 ; coût de gestion 450 000 / Q + 0,75 Q ; minimum ≈ 1 162 € pour Q* ≈ 775 ; un carton (Q = 500) : 1 275 € ; deux cartons (Q = 1 000) : 1 200 €, soit 3,3 % au-dessus du minimum](img/wil-cartons.svg)

**Sur le graphe.**

- **Point violet.** Le fond de la courbe, à 1 162 € pour 775 bagues : un lot que le fournisseur ne livre pas.
- **Point rouge.** Un carton : la courbe remonte vite à gauche du fond, 1 275 €.
- **Point vert.** Deux cartons : la courbe monte lentement à droite du fond, 1 200 €.
- **Interprétation.** Le fond est plat et dissymétrique : un lot un peu trop gros coûte moins cher qu'un lot un peu trop petit.

## Exercice 5 — Quel réglage pour des lots de 240 pièces ?

**Difficulté : 4/5**

**Énoncé.** Une presse fabrique 9 600 pièces par an, de valeur 25 € ; le taux de possession est de 20 % par an. Chaque lancement demande un réglage de 2 h 30, compté 60 € de l'heure. Le responsable lean veut des lots de 240 pièces.

1. Calculer le coût de lancement, le lot économique et le coût de gestion minimal actuels.
2. Isoler $C_L$ dans la formule de Wilson. Quel coût de lancement rend le lot de 240 pièces économique ? Quelle durée de réglage cela représente-t-il ?
3. Après ce chantier SMED, que deviennent le coût de gestion minimal et le stock moyen ?

**Solution**

1. **Aujourd'hui.** $C_L = 2{,}5 \times 60 = 150$ €, le loyer vaut $25 \times 0{,}20 = 5$ €. $Q^* = \sqrt{2 \times 9\,600 \times 150 / 5} = \sqrt{576\,000} \approx 759$ pièces et $C(Q^*) = \sqrt{14\,400\,000} \approx 3\,795$ € par an.
2. **Le lancement visé.** $C_L = Q^2 \, p_u \, t / (2D) = 240^2 \times 5 / 19\,200 = 15$ €, soit $15 / 60 = 0{,}25$ h : un réglage de 15 minutes.
3. **Après le SMED.** $C(240) = \sqrt{2 \times 9\,600 \times 15 \times 5} = \sqrt{1\,440\,000} = 1\,200$ € par an. Le stock moyen passe d'environ 379 à 120 pièces.

::: demonstration

**Données.** $D = 9\,600$ pièces par an ; $p_u = 25$ € ; $t = 0{,}20$ par an, donc un loyer de 5 € ; réglage de 2,5 h à 60 € de l'heure, soit 150 € ; lot visé $Q = 240$.

**On cherche.** Le coût de lancement $C_L$ qui fait de 240 le lot économique, puis le coût et le stock qui en résultent.

**Raisonnement.** Démonstration directe : on inverse la formule de Wilson pour exprimer $C_L$ en fonction de $Q^*$, puis on remplace.

**Étape 1, isoler $C_L$.**

:::: calcul Le coût de lancement visé
- [3] On part de la formule de Wilson :

  $$Q^* = \sqrt{\frac{2 \, D \, C_L}{p_u \, t}}$$

- [4] Les deux membres sont positifs ; on les élève au carré :

  $$Q^{*2} = \frac{2 \, D \, C_L}{p_u \, t}$$

- [1] On multiplie par $p_u \, t$ et on divise par $2D$ :

  $$C_L = \frac{Q^{*2} \, p_u \, t}{2 \, D}$$

::::

Le coût de gestion minimal reste $C(Q^*) = \sqrt{2 \, D \, C_L \, p_u \, t}$.

**Étape 2, la situation actuelle.** Avec $C_L = 150$ € :

$$Q^* = \sqrt{\frac{2 \times 9\,600 \times 150}{5}} = \sqrt{576\,000} \approx 758{,}9$$

Le coût vaut $\sqrt{2 \times 9\,600 \times 150 \times 5} = \sqrt{14\,400\,000} \approx 3\,795$ € par an.

**Étape 3, le coût de lancement visé.**

$$C_L = \frac{240^2 \times 5}{2 \times 9\,600} = \frac{288\,000}{19\,200} = 15$$

À 60 € de l'heure, 15 € représentent un quart d'heure de réglage.

**Étape 4, le nouveau coût minimal.**

$$C(240) = \sqrt{2 \times 9\,600 \times 15 \times 5} = \sqrt{1\,440\,000} = 1\,200$$

**Étape 5, les stocks moyens.** Un demi-lot donne environ 379 pièces avant, et 120 pièces après.

**Conclusion.** Il faut ramener le réglage de 2 h 30 à 15 minutes pour des lots de 240 pièces. Le coût de gestion passe de 3 795 € à 1 200 € par an et le stock moyen de 379 à 120 pièces.

:::

```python run
from math import sqrt

DEMAND = 9600          # pièces par an
UNIT_PRICE = 25        # € par pièce
HOLDING_RATE = 0.20    # par an
HOURLY_RATE = 60       # € par heure de réglage
SETUP_HOURS = 2.5      # réglage actuel
TARGET_LOT = 240       # lot visé par le lean
MINUTES_PER_HOUR = 60

rent = UNIT_PRICE * HOLDING_RATE


def fr(value):
    return f"{value:,.0f}".replace(",", " ")


setup_cost = SETUP_HOURS * HOURLY_RATE
lot = sqrt(2 * DEMAND * setup_cost / rent)
print(f"aujourd'hui : C_L = {fr(setup_cost)} €, Q* = {fr(lot)}, "
      f"C = {fr(sqrt(2 * DEMAND * setup_cost * rent))} €, stock moyen {fr(lot / 2)}")

target_cost = TARGET_LOT ** 2 * rent / (2 * DEMAND)
minutes = target_cost / HOURLY_RATE * MINUTES_PER_HOUR
print(f"visé : C_L = {target_cost:g} €, soit {minutes:g} minutes de réglage")
print(f"après SMED : C = {fr(sqrt(2 * DEMAND * target_cost * rent))} €, stock moyen {TARGET_LOT // 2}")
```

![Exercice 5 : coût de gestion avec un lancement à 150 € (minimum ≈ 3 795 € pour Q* ≈ 759) et à 15 € après SMED (minimum 1 200 € pour Q* = 240) ; le lot et le coût sont divisés par √10 ≈ 3,16](img/wil-smed.svg)

**Sur le graphe.**

- **Courbe orange.** Le coût avec un réglage de 2 h 30 : son fond est loin à droite et haut.
- **Courbe verte.** Avec un réglage de 15 minutes, le fond glisse vers les petits lots et descend.
- **Les deux fonds.** Diviser $C_L$ par 10 divise le lot et le coût par $\sqrt{10} \approx 3{,}16$.
- **Interprétation.** Le lean ne demande pas de petits lots par principe : il les rend économiques en réduisant les réglages.

## Exercice 6 — Le lot de pistons fabriqués sur place

**Difficulté : 4/5**

Un atelier fabrique lui-même ses pistons sur un tour, par campagnes. Pendant une campagne, le tour en produit 50 par jour ; le montage en consomme 20 par jour, tous les jours.

La demande est de 4 800 pistons par an, un lancement (réglage du tour) coûte 120 €, un piston vaut 30 € et le taux de possession est de 18 % par an.

![Atelier : le tour produit 50 pistons par jour pendant une campagne ; le montage en consomme 20 par jour, tous les jours ; entre les deux, le stock monte de 30 par jour pendant la fabrication puis baisse de 20 par jour](img/wil-tour.svg)

1. Pendant une campagne de $Q$ pistons, de combien le stock monte-t-il chaque jour ? Quel est le stock maximal ?
2. Déduisez-en le stock moyen, puis le lot économique.
3. Pour un lot de 600 pistons, combien de jours dure la campagne, et le cycle complet ? Que fait le tour le reste du temps ?

**Solution**

1. Pendant la campagne, le stock gagne $50 - 20 = 30$ pistons par jour. La campagne dure $Q / 50$ jours, donc le stock maximal est :

   $$30 \times \frac{Q}{50} = Q \left(1 - \frac{20}{50}\right) = 0{,}6 \, Q$$

   Le stock ne monte jamais jusqu'à $Q$, puisque le montage consomme pendant la fabrication.

2. Le stock moyen est la moitié du stock maximal, $0{,}3 \, Q$. Le loyer d'un piston est $30 \times 0{,}18 = 5{,}40$ € par an. On reprend la formule de Wilson avec le stock maximal $Q(1 - d/p)$ au lieu de $Q$ :

   $$Q^* = \sqrt{\frac{2 \, D \, C_L}{p_u \, t \, (1 - d/p)}} = \sqrt{\frac{2 \times 4\,800 \times 120}{5{,}40 \times 0{,}6}} = \sqrt{\frac{1\,152\,000}{3{,}24}} \approx 596$$

   On retient 600 pistons. La formule simple, sans le facteur 0,6, aurait donné ≈ 462 : fabriquer sur place permet des lots plus gros.

3. La campagne de 600 pistons dure :

   $$\frac{600}{50} = 12 \text{ jours}$$

   Le lot couvre la consommation de :

   $$\frac{600}{20} = 30 \text{ jours}$$

   Le tour travaille 12 jours sur 30 pour les pistons ; les 18 autres jours, il peut fabriquer d'autres pièces.

   Avec $D / Q = 4\,800 / 600 = 8$ campagnes par an et un stock moyen de $0{,}3 \times 600 = 180$ pistons, on paie $8 \times 120 = 960$ € de lancements et $180 \times 5{,}40 = 972$ € de possession. Le coût vaut $960 + 972 = 1\,932$ € par an : les deux termes sont presque égaux, comme au minimum.

::: demonstration

**Données.** Production $p = 50$ par jour, consommation $d = 20$ par jour, $D = 4\,800$, $C_L = 120$ €, $p_u = 30$ €, $t = 0{,}18$.

**On cherche.** Le stock maximal, le lot économique, et la durée de la campagne et du cycle.

**Raisonnement.** Démonstration directe : le stock maximal d'une campagne donne le facteur $1 - d/p$, puis la formule de Wilson adaptée.

**Étape 1, le lot économique en symboles.**

:::: calcul Le facteur de la fabrication sur place
- [3] Le stock gagne $p - d$ pièces par jour, pendant les $Q / p$ jours de la campagne :

  $$S_{\max} = (p - d) \, \frac{Q}{p}$$

- [4] On fait entrer $\dfrac{1}{p}$ dans la parenthèse :

  $$S_{\max} = Q \left(1 - \frac{d}{p}\right)$$

- [3] Le stock moyen est la moitié du stock maximal. Le coût de gestion s'écrit :

  $$C(Q) = \frac{D}{Q} \, C_L + \frac{Q}{2} \left(1 - \frac{d}{p}\right) p_u \, t$$

- [1] C'est le coût de Wilson, où $p_u \, t$ est multiplié par $1 - d/p$. La même démonstration donne :

  $$Q^* = \sqrt{\frac{2 \, D \, C_L}{p_u \, t \, (1 - d/p)}}$$

::::

**Étape 2, le facteur.** Avec $d = 20$ et $p = 50$ :

$$1 - \frac{20}{50} = 0{,}6$$

Le stock maximal vaut donc 0,6 fois le lot, et le stock moyen 0,3 fois le lot.

**Étape 3, le lot économique.**

$$Q^* = \sqrt{\frac{2 \times 4\,800 \times 120}{30 \times 0{,}18 \times 0{,}6}} = \sqrt{\frac{1\,152\,000}{3{,}24}} \approx 596$$

**Étape 4, les durées.** Pour un lot de 600, la campagne et le cycle durent :

$$\frac{600}{50} = 12 \text{ jours} \qquad \frac{600}{20} = 30 \text{ jours}$$

**Conclusion.** Le stock maximal vaut 60 % du lot, le lot économique environ 600 pistons ; la campagne dure 12 jours sur un cycle de 30.

:::

```python run
from math import sqrt

PRODUCTION_RATE = 50  # p, pistons per day during a run
USAGE_RATE = 20  # d, pistons per day
DEMAND = 4800  # D, pistons per year
SETUP_COST = 120  # C_L, € per run
UNIT_PRICE = 30  # p_u, € per piston
HOLDING_RATE = 0.18  # t, per year
CHOSEN_LOT = 600  # Q* rounded

holding_cost = UNIT_PRICE * HOLDING_RATE  # € per piston and per year
peak_factor = 1 - USAGE_RATE / PRODUCTION_RATE  # 1 - d/p
economic_lot = sqrt(2 * DEMAND * SETUP_COST / (holding_cost * peak_factor))
simple_lot = sqrt(2 * DEMAND * SETUP_COST / holding_cost)
print(f"Q* = {economic_lot:.0f} pistons (formule simple : {simple_lot:.0f})")
run_days = CHOSEN_LOT / PRODUCTION_RATE
cycle_days = CHOSEN_LOT / USAGE_RATE
peak_stock = CHOSEN_LOT * peak_factor
print(f"campagne {run_days:.0f} j, cycle {cycle_days:.0f} j, "
      f"stock max {peak_stock:.0f}")
setups = DEMAND / CHOSEN_LOT * SETUP_COST
holding = peak_stock / 2 * holding_cost
print(f"lancements {setups:.0f} €, possession {holding:.0f} €")
```

![Exercice 6 : stock de pistons avec des lots de 600 : il monte de 30 par jour pendant 12 jours jusqu'à 360, puis baisse de 20 par jour pendant 18 jours ; cycle de 30 jours ; stock moyen 180](img/wil-graphe-ex3.svg)

**Sur le graphe.**

- **Montée.** Le stock monte en pente pendant les 12 jours de fabrication (+30 par jour) jusqu'à $0{,}6 \times 600 = 360$ pistons.
- **Descente.** Il redescend en 18 jours (−20 par jour).
- **Ligne verte.** Le stock moyen, à 180, la moitié de 360.
- **Interprétation.** Sous l'axe, 12 jours de tour et 18 jours libres forment un cycle de 30 jours.

## Exercice 7 — Quel stock de sécurité pour les roulements ? (exercice pivot : gestion de production)

**Difficulté : 5/5**

**Énoncé.** Une ligne de montage consomme 4 800 roulements par an, sur 48 semaines, soit 100 par semaine en moyenne. Un roulement coûte 20 €, une commande coûte 96 € de frais fixes et le taux de possession est de 20 % par an. Le fournisseur livre une semaine après la commande.

- **Demande pendant le délai.** Elle varie d'une semaine à l'autre : elle suit une loi normale de moyenne $\mu = 100$ et d'écart type $\sigma = 15$ roulements.
- **Rupture.** Si le stock s'épuise avant la livraison, la ligne s'arrête : chaque rupture coûte 600 €.
- **Stock de sécurité.** On lance la commande quand le stock descend à $100 + S$ ; les $S$ roulements en plus restent en permanence au magasin.

![Exercice 7 : demande pendant le délai de livraison d'une semaine, loi normale de moyenne 100 roulements et d'écart type 15 ; repères 100 + 2 × 15 = 130 et 100 + 3 × 15 = 145 ; D = 4 800 par an, C_L = 96 €, 20 € pièce, taux 20 %, rupture 600 €](img/wil-securite.svg)

**Rappel.** [Loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md) : environ 95,4 % des valeurs sont à moins de $2\sigma$ de la moyenne et 99,7 % à moins de $3\sigma$. Par symétrie, la moitié du reste est au-dessus de $\mu + 2\sigma$ ou de $\mu + 3\sigma$.

**Rappel.** [Espérance](../fil-4-statistiques/probabilites-conditionnelles-binomiale.md) : sur $n$ épreuves indépendantes de probabilité $p$, le nombre moyen de succès est $n \, p$.

1. Calculer le lot économique et le nombre de commandes par an.
2. Sans stock de sécurité, quelle est la probabilité de rupture à chaque commande ? Combien de ruptures attendre par an, et pour quel coût ?
3. Même question avec $S = 2\sigma = 30$, puis $S = 3\sigma = 45$ ; ajouter la possession du stock de sécurité.
4. Quel stock de sécurité retenir, et à quel niveau lancer la commande ?

**Solution**

1. **Le lot.** Le loyer vaut $20 \times 0{,}20 = 4$ €. $Q^* = \sqrt{2 \times 4\,800 \times 96 / 4} = \sqrt{230\,400} = 480$ roulements : 10 commandes par an, pour 1 920 € de gestion.
2. **Sans sécurité.** La commande part à 100 : il y a rupture si la demande dépasse sa moyenne, avec une probabilité de 0,5. On attend $10 \times 0{,}5 = 5$ ruptures par an, soit 3 000 €.
3. **Avec sécurité.**
   - **$S = 30$.** Probabilité $(1 - 0{,}954) / 2 = 0{,}023$ ; $10 \times 0{,}023 = 0{,}23$ rupture par an, 138 € ; possession $30 \times 4 = 120$ € ; total 258 €.
   - **$S = 45$.** Probabilité $(1 - 0{,}997) / 2 = 0{,}0015$ ; 0,015 rupture par an, 9 € ; possession $45 \times 4 = 180$ € ; total 189 €.
4. **Le choix.** $S = 45$ coûte le moins : la commande est lancée quand le stock descend à 145 roulements.

::: demonstration

**Données.** $D = 4\,800$ par an ; $C_L = 96$ € ; $p_u \, t = 4$ € ; demande pendant le délai de loi $\mathcal{N}(100 \,;\, 15^2)$ ; rupture à 600 € ; 10 commandes par an.

**On cherche.** Le stock de sécurité $S$, parmi 0, 30 et 45, qui rend minimal le coût annuel de la sécurité et des ruptures.

**Raisonnement.** Démonstration directe : pour chaque $S$, la loi normale donne la probabilité de rupture à une commande, et l'espérance le nombre moyen de ruptures par an. On ajoute la possession du stock de sécurité et on compare.

**Étape 1, les formules.** Le lot économique est :

$$Q^* = \sqrt{\frac{2 \, D \, C_L}{p_u \, t}}$$

On note $q$ la probabilité de rupture à une commande, $N$ le nombre de commandes par an et $K$ le coût d'une rupture. La sécurité coûte par an :

$$T(S) = S \, p_u \, t + N \, q \, K$$

**Étape 2, le lot économique.**

$$Q^* = \sqrt{\frac{2 \times 4\,800 \times 96}{4}} = \sqrt{230\,400} = 480$$

Il y a donc $4\,800 / 480 = 10$ commandes par an.

**Étape 3, la probabilité de rupture.** Avec un stock de sécurité $S$, il y a rupture quand la demande $X$ pendant le délai dépasse $100 + S$. Pour $S = 2\sigma$, par symétrie de la cloche :

$$P(X > \mu + 2\sigma) = \frac{1 - 0{,}954}{2} = 0{,}023$$

Pour $S = 3\sigma$, de même :

$$P(X > \mu + 3\sigma) = \frac{1 - 0{,}997}{2} = 0{,}0015$$

Pour $S = 0$, la moitié de la cloche est au-dessus de la moyenne : la probabilité vaut 0,5.

**Étape 4, le coût des ruptures.** Sur 10 commandes, on attend en moyenne $10 \, q$ ruptures, à 600 € chacune :

$$10 \times 0{,}5 \times 600 = 3\,000 \qquad 10 \times 0{,}023 \times 600 = 138 \qquad 10 \times 0{,}0015 \times 600 = 9$$

**Étape 5, la possession du stock de sécurité.** Les $S$ roulements restent toute l'année, à 4 € chacun :

$$30 \times 4 = 120 \qquad 45 \times 4 = 180$$

**Étape 6, les totaux.**

$$0 + 3\,000 = 3\,000 \qquad 120 + 138 = 258 \qquad 180 + 9 = 189$$

**Conclusion.** Le stock de sécurité de 45 roulements donne le plus petit coût, 189 € par an ; la commande de 480 roulements est lancée quand le stock descend à $100 + 45 = 145$.

:::

```python run
from math import sqrt

DEMAND = 4800                 # roulements par an
ORDER_COST = 96               # € par commande
UNIT_PRICE = 20               # € par roulement
HOLDING_RATE = 0.20           # par an
RENT = UNIT_PRICE * HOLDING_RATE
MEAN_LEAD = 100               # demande moyenne pendant le délai
SIGMA_LEAD = 15               # écart type pendant le délai
STOCKOUT_COST = 600           # € par arrêt de ligne
# probabilité de dépasser μ + kσ, d'après les repères 95,4 % et 99,7 %
TAIL = {0: 0.5, 2: (1 - 0.954) / 2, 3: (1 - 0.997) / 2}


def fr(value):
    return f"{value:,.0f}".replace(",", " ")


lot = sqrt(2 * DEMAND * ORDER_COST / RENT)
orders = DEMAND / lot
print(f"lot : {fr(lot)} roulements, {orders:g} commandes par an")

totals = {}
for k, tail in TAIL.items():
    safety = k * SIGMA_LEAD
    stockouts = orders * tail
    total = safety * RENT + stockouts * STOCKOUT_COST
    totals[safety] = total
    print(f"S = {safety} : {stockouts:.3g} rupture(s) par an, total {fr(total)} €".replace(".", ","))

best = min(totals, key=totals.get)
print(f"stock de sécurité retenu : {best}, commande lancée à {MEAN_LEAD + best}")
```

![Exercice 7 : stock avec lots de 480 et stock de sécurité de 45 : il descend de 525 à 45, commande lancée à 145 ; coût annuel du stock de sécurité et des ruptures : sans sécurité 3 000 €, à 2σ (30) 258 €, à 3σ (45) 189 €](img/wil-securite-graphe.svg)

**Sur le graphe.**

- **Dents bleues.** Le stock monte à $480 + 45 = 525$ à chaque livraison et redescend à 45, jamais à 0.
- **Ligne orange.** La commande part à 145 : il reste une semaine de demande moyenne, plus la sécurité.
- **Barres.** Le rouge (ruptures) fond quand $S$ grandit ; le vert (possession) monte lentement.
- **Interprétation.** Un arrêt de ligne coûte 150 fois le loyer d'un roulement : il vaut mieux payer un peu de stock que des arrêts.

**Décision : fixer le stock de sécurité à 45 roulements et lancer chaque commande de 480 quand le stock descend à 145. À revoir si le coût d'un arrêt ou l'écart type de la demande change.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Les questions 1 à 4 portent sur le même article. On en consomme 1 000 par an, à 10 € pièce. Une commande coûte 20 € et le taux de possession est de 10 % par an.

1. Quel est le lot économique, et combien de commandes passe-t-on par an ?
2. Quel est le coût de gestion annuel à ce lot ? Et avec des lots de 400 ?
3. On veut un lot économique deux fois plus petit. À combien faut-il ramener le coût d'une commande ?
4. Le fournisseur livre en une semaine. On consomme 20 pièces par semaine et on garde 5 pièces de sécurité. À quel niveau de stock commande-t-on ?
5. Cette question vient du cours sur la programmation linéaire. Le meilleur plan y est sur un sommet. Pourquoi cherche-t-on ici une dérivée nulle ?

**Solution**

1. **200 pièces, 5 fois par an.** Le loyer vaut 10 × 0,10 = 1 € par pièce et par an. Le lot est la racine carrée de 2 × 1 000 × 20 / 1 = 40 000. À revoir : [Le lot économique](#le-lot-economique-la-derivee-s-annule).
2. **200 €, puis 250 €.** À 200 pièces, 5 × 20 + 100 × 1 = 200 €. À 400 pièces, 2,5 × 20 + 200 × 1 = 250 €. À revoir : [Le coût total](#le-cout-total-une-somme-de-deux-courbes).
3. **À 5 €.** Le coût d'une commande est sous une racine carrée : pour diviser le lot par 2, on le divise par 4. À revoir : le piège n°4 dans [Pièges classiques](#pieges-classiques).
4. **À 25 pièces.** Il faut tenir la semaine de livraison, 20 pièces, plus la sécurité, 5 pièces. À revoir : le piège n°5 dans [Pièges classiques](#pieges-classiques).
5. **Le coût n'est pas linéaire.** Il contient $1/Q$ : sa courbe a un creux, où la tangente est horizontale. À revoir : [programmation linéaire](programmation-lineaire.md).

## L'essentiel

- Le stock d'un lot livré d'un coup descend de $Q$ à 0 : en moyenne, il vaut un demi-lot.
  - $\boldsymbol{\text{stock moyen} = \dfrac{Q}{2}}$
- Le coût de gestion est la somme d'une passation qui baisse et d'une possession qui monte.
  - $\boldsymbol{C(Q) = \dfrac{D}{Q} \, C_L + \dfrac{Q}{2} \, p_u \, t}$
- Le lot économique annule la dérivée ; à ce lot, passation et possession sont égales.
  - $\boldsymbol{Q^* = \sqrt{\dfrac{2 \, D \, C_L}{p_u \, t}}}$
- Le fond de la courbe est plat : arrondir $Q^*$ coûte peu. Une remise se juge sur le coût total, achat compris.
- Fabriquer sur place réduit le stock maximal d'un facteur $1 - d/p$ ; réduire le coût de lancement réduit le lot et le stock.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Connaître le stock moyen | $Q/2$ | Les formules |
| Écrire le coût de gestion | $C(Q) = \frac{D}{Q} C_L + \frac{Q}{2} p_u t$ | Les formules |
| Calculer le lot économique | $Q^* = \sqrt{2 D C_L / (p_u t)}$ | Exemple travaillé |
| Compter les commandes | $N^* = D / Q^*$ | Exemple travaillé |
| Appliquer la formule | loyer $p_u t$, puis $Q^*$ et $C(Q^*)$ | Exercice 1 |
| Juger une remise | coût total achat compris, à chaque lot possible | Exercice 3 |
| Lot imposé par le conditionnement | comparer les deux lots permis qui encadrent $Q^*$ | Exercice 4 |
| Viser un lot plus petit | $C_L = Q^2 p_u t / (2D)$ | Exercice 5 |
| Lot fabriqué sur place | facteur $1 - d/p$ sur le stock | Exercice 6 |
| Fixer un stock de sécurité | loi normale, ruptures attendues et possession comparées | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ian Schindler, *La gestion des stocks*, université de Toulouse, 2018](https://www.math.univ-toulouse.fr/~schindle/cours/gestion_stocks.pdf) : preuves « Le stock moyen et le nombre de commandes », « D'où vient le coût de gestion », « La formule de Wilson ».

## Vidéos et liens

- [Wikipédia, formule de Wilson](https://fr.wikipedia.org/wiki/Formule_de_Wilson)
- [Annuaire des sites de mathématiques (cours, exercices, annales)](../parcours/ressources.md)
