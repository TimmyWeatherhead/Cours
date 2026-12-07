---
titre: Gestion des stocks : le lot économique de Wilson
niveau: avance
classe: BAC+2
filiere: [BUT]
tags: [but-gmp, gestion des stocks, Wilson, lot économique, coût de passation, coût de possession, lean]
ordre: 9
resume: Commander gros remplit le magasin, commander petit multiplie les commandes. Le coût total de ces deux factures a un minimum, le lot économique de Wilson, que l'on trouve en annulant une dérivée. La même formule montre pourquoi réduire les temps de réglage fait fondre les stocks.
---

> **Fil rouge 6 (graphes & réseaux)** · **Vient de** : [programmation linéaire](programmation-lineaire.md) · [la dérivation](../fil-1-linearite/derivation-vitesse.md) (fil 1) · [fonction inverse](../fil-1-linearite/fonctions-reference-second-degre.md) (fil 1) · **Sert à** : [files d'attente et dimensionnement](files-attente-dimensionnement.md), taille des lots de production, [kaizen et SMED](../../management-de-projet/fil-3-qualite-lean/kaizen.md) (management de projet)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.09 « Organisation et pilotage industriel » (gestion des flux et des stocks, taille des lots) ; outils de la ressource R1.03 « Mathématiques appliquées et outils scientifiques » (fonction inverse, dérivée, minimum d'une fonction)

# Ce que la notion représente

## Deux factures opposées

Un atelier consomme 2 400 roulements par an. À chaque commande, il paie des frais fixes : la saisie, la réception, le contrôle, le transport, soit 45 € quelle que soit la quantité.

Entre deux livraisons, les roulements attendent au magasin : ils immobilisent de l'argent, prennent de la place, doivent être assurés. Ce coût de stockage vaut chaque année 20 % de la valeur des pièces stockées.

- **Commander gros**, c'est peu de commandes, donc peu de frais fixes, mais un magasin plein : le coût de **possession** monte.
- **Commander petit**, c'est un magasin presque vide, mais des commandes à répétition : le coût de **passation** monte.

Entre les deux, il existe une taille de commande qui rend la facture totale la plus petite possible : le **lot économique**, calculé par la formule de Wilson (1934).

::: facile
Chaque commande coûte des frais fixes.
Garder des pièces au magasin coûte aussi de l'argent.
Commander beaucoup : le magasin coûte cher.
Commander peu : les commandes coûtent cher.
La **formule de Wilson** donne la meilleure quantité à commander.
:::

## Le stock en dents de scie

On suppose la consommation régulière. Si l'on commande $Q$ pièces à chaque fois, le stock monte d'un coup à $Q$ à la livraison, puis descend en ligne droite jusqu'à 0, juste au moment de la livraison suivante. Le dessin du stock dans le temps ressemble à une lame de scie.

![Stock de roulements sur une année avec des commandes de 300 pièces : il monte à 300 à chaque livraison puis descend régulièrement à 0 en 6,5 semaines ; 8 livraisons par an ; le stock moyen vaut 150, la moitié du lot](img/wil-dents.svg)

Sur chaque dent, le stock passe de $Q$ à 0 de façon régulière : en moyenne, il y a $Q/2$ pièces au magasin. C'est ce **demi-lot** qui coûte de la possession toute l'année.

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

**Ce que cela représente.**

- **Données.** Des lots de $Q = 300$ roulements pour $D = 2\,400$ roulements par an (dessin des dents de scie).
- **Méthode.** $N = D / Q = 2\,400 / 300 = 8$ livraisons, une toutes les $52 / 8 = 6{,}5$ semaines.
- **Résultat.** Stock moyen : $Q / 2 = 150$, la ligne verte à mi-hauteur des dents.
- **Interprétation.** Toute l'année, on paie le stockage d'un demi-lot.

## Le coût total : une somme de deux courbes

Une pièce de prix $p_u$ coûte $p_u \times t$ par an quand elle reste au magasin : c'est son « loyer ». Pour les roulements, $12 \times 0{,}20 = 2{,}40$ € par an et par pièce. Le coût de gestion annuel du stock est :

$$C(Q) = \underbrace{\frac{D}{Q} \, C_L}_{\text{passation}} + \underbrace{\frac{Q}{2} \, p_u \, t}_{\text{possession}}$$

La passation est une fonction **inverse** de $Q$ : elle chute quand $Q$ grandit. La possession est une fonction **linéaire** : elle monte en droite. Ce coût ne comprend pas le prix d'achat des pièces, qui vaut $D \times p_u$ quelle que soit la taille des lots.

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

**Raisonnement.** Démonstration directe : la dérivée du coût s'annule en $Q^*$ et change de signe : c'est un minimum.

La dérivée de $1/Q$ est $-1/Q^2$, celle de $Q$ est 1. On dérive chaque terme :

$$C'(Q) = -\frac{D \, C_L}{Q^2} + \frac{p_u \, t}{2}$$

On cherche où la dérivée s'annule :

$$-\frac{D \, C_L}{Q^2} + \frac{p_u \, t}{2} = 0$$

On fait passer le premier terme à droite :

$$\frac{p_u \, t}{2} = \frac{D \, C_L}{Q^2}$$

On multiplie par $2Q^2$ et on divise par $p_u \, t$ :

$$Q^2 = \frac{2 \, D \, C_L}{p_u \, t}$$

$Q$ est positif, on prend la racine carrée :

$$Q^* = \sqrt{\frac{2 \, D \, C_L}{p_u \, t}}$$

Avant $Q^*$, le terme $D C_L / Q^2$ est plus grand que $p_u t / 2$ : $C'(Q) < 0$ et le coût baisse. Après $Q^*$, $C'(Q) > 0$ et le coût monte. C'est bien un minimum.

En $Q^*$, l'égalité $\frac{p_u t}{2} = \frac{D C_L}{Q^{*2}}$, multipliée par $Q^*$, montre que les deux termes du coût sont égaux :

$$\frac{D \, C_L}{Q^*} = \frac{p_u \, t}{2} \, Q^*$$

Le coût vaut donc deux fois l'un d'eux :

$$C(Q^*) = 2 \times \frac{p_u \, t}{2} \, Q^* = p_u \, t \, \sqrt{\frac{2 \, D \, C_L}{p_u \, t}} = \sqrt{2 \, D \, C_L \, p_u \, t}$$

**Conclusion.** Le coût de gestion est minimal pour $Q^* = \sqrt{2 D C_L / (p_u t)}$ ; à ce lot, passation et possession sont égales et le coût vaut $\sqrt{2 D C_L p_u t}$.

:::

**Ce que cela représente.**

- **Données.** Autour de $Q^* = 300$, la tangente orange est horizontale.
- **Méthode.** On calcule le coût à côté du minimum : $C(250) = 432 + 300 = 732$ et $C(350) \approx 309 + 420 = 729$.
- **Résultat.** $732 / 720 \approx 1{,}017$ : moins de 2 % de plus que le minimum.
- **Interprétation.** Le fond est plat : on peut arrondir $Q^*$ à un conditionnement pratique (palette, boîte) sans perdre grand-chose.

![Au minimum Q* = 300, la tangente à la courbe du coût total est horizontale : la dérivée s'annule ; le fond est plat : un lot de 250 coûte 732 € et un lot de 350 coûte 729 €, moins de 2 % de plus que 720 €](img/wil-minimum.svg)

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

La formule donne aussi un argument chiffré pour le lean : si l'on divise le coût de lancement $C_L$ (par exemple avec la méthode SMED, présentée avec le [kaizen](../../management-de-projet/fil-3-qualite-lean/kaizen.md)), le lot économique baisse et le stock fond. Le maillon suivant, les [files d'attente](files-attente-dimensionnement.md), fait un autre compromis entre deux coûts : celui des postes de travail et celui de l'attente.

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

> **Piège classique** : payer la possession sur tout le lot. Le stock ne vaut $Q$ que le jour de la livraison ; il est en moyenne de $Q/2$. Avec $Q$ au lieu de $Q/2$, la possession est comptée deux fois, et le lot calculé est trop petit d'un facteur $\sqrt{2}$ : 212 roulements au lieu de 300.

> **Piège n°2** : mettre le taux sans le prix. Le taux $t = 20$ % s'applique à la **valeur** du stock. Le coût annuel d'une pièce stockée est $p_u \, t = 2{,}40$ €, pas 0,20. Avec 0,20 au dénominateur, on trouve $Q^* = \sqrt{1\,080\,000} \approx 1\,039$ roulements, trois fois et demie trop.

> **Piège n°3** : mélanger les unités de temps. $D$ et $t$ doivent être sur la même période. Avec une demande de 200 roulements **par mois** et un taux de 20 % **par an**, il faut d'abord écrire $D = 2\,400$ par an (ou $t = 20/12$ % par mois). Sinon, $Q^*$ est faux d'un facteur $\sqrt{12} \approx 3{,}5$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le lot de la visserie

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

D, C_L, p_u, t = 12_000, 15, 0.50, 0.25
q_etoile = sqrt(2 * D * C_L / (p_u * t))
cout = sqrt(2 * D * C_L * p_u * t)
print(f"Q* = {q_etoile:.0f} vis ; N* = {D / 1700:.1f} commandes ; C = {cout:.0f} €")
print(f"passation = {D / q_etoile * C_L:.0f} € ; possession = {q_etoile / 2 * p_u * t:.0f} €")
```

![Exercice 1 : visserie, coût total selon le lot ; minimum 212 € par an pour Q* ≈ 1 697 vis, où passation et possession valent chacune 106 €](img/wil-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe violette.** Son fond est à 212 €, au-dessus du croisement de la passation et de la possession, à 106 € chacune.
- **Position du fond.** Loin à droite, vers 1 700 vis.
- **Interprétation.** La droite bleue de possession monte lentement : le loyer d'une vis n'est que de 0,125 € par an.

## Exercice 2 — Une remise, puis un réglage rapide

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

   Le stock moyen passe de 150 à environ 87 roulements et le coût de gestion baisse de 304 € par an : réduire le coût d'une commande ou d'un réglage fait fondre le stock.

::: demonstration

**Données.** $D = 2\,400$, $p_u = 12$ €, $t = 0{,}20$, $C_L = 45$ € ; remise de 2 % dès 500 pièces ; puis $C_L = 15$ €.

**Raisonnement.** Raisonnement par disjonction de cas : sans remise, avec remise, puis avec un coût de lancement réduit.

Sans remise, au lot de 300, le coût total est l'achat plus la gestion :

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

**Conclusion.** La remise fait gagner 492 € par an ; un lancement à 15 € ramène le lot à 173 roulements et le coût de gestion à 416 €.

:::

```python run
from math import sqrt

D, p_u, t = 2400, 12, 0.20


def cout_total(q, prix, c_l=45):
    return D * prix + D / q * c_l + q / 2 * prix * t


print(f"sans remise, lot 300 : {cout_total(300, 12):.0f} €")
print(f"remise 2 %, lot 500 : {cout_total(500, 12 * 0.98):.0f} €")
q = sqrt(2 * D * 15 / (p_u * t))
print(f"C_L = 15 € : Q* = {q:.0f}, gestion = {sqrt(2 * D * 15 * p_u * t):.0f} €")
```

![Exercice 2 : 1. coût annuel achat compris : 29 520 € au lot de 300 sans remise, 29 028 € au lot de 500 avec 2 % de remise ; 2. coût de gestion avec un lancement à 45 € (minimum 720 € à 300 pièces) et à 15 € (minimum 416 € à 173 pièces)](img/wil-graphe-ex2.svg)

**Sur le graphe.**

- **Dessin 1, courbe violette.** Sans remise, le fond est à 29 520 €.
- **Dessin 1, courbe verte.** Avec remise, dès 500 pièces, elle descend à 29 028 € : la remise vaut plus que l'écart au lot idéal.
- **Dessin 2.** La courbe verte ($C_L = 15$ €) est sous la violette ($C_L = 45$ €), et son fond est plus à gauche, à 173 pièces.
- **Interprétation.** Moins un lancement coûte, plus les lots et le stock sont petits.

## Exercice 3 — Le lot de pistons fabriqués sur place (exercice pivot : gestion de production)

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

   On retient 600 pistons. La formule simple, sans le facteur 0,6, aurait donné 462 : fabriquer sur place permet des lots plus gros.

3. La campagne de 600 pistons dure :

   $$\frac{600}{50} = 12 \text{ jours}$$

   Le lot couvre la consommation de :

   $$\frac{600}{20} = 30 \text{ jours}$$

   Le tour travaille 12 jours sur 30 pour les pistons ; les 18 autres jours, il peut fabriquer d'autres pièces.

   Avec 8 campagnes par an, le coût vaut $8 \times 120 = 960$ € de lancements plus $180 \times 5{,}40 = 972$ € de possession, soit environ 1 932 € par an : les deux termes sont presque égaux, comme au minimum.

::: demonstration

**Données.** Production $p = 50$ par jour, consommation $d = 20$ par jour, $D = 4\,800$, $C_L = 120$ €, $p_u = 30$ €, $t = 0{,}18$.

**Raisonnement.** Démonstration directe : le stock maximal d'une campagne donne le facteur $1 - d/p$, puis la formule de Wilson adaptée.

Pendant la campagne, le stock gagne chaque jour :

$$p - d = 50 - 20 = 30$$

La campagne dure $Q / p$ jours. Le stock maximal vaut :

$$(p - d) \times \frac{Q}{p} = Q \left(1 - \frac{d}{p}\right) = 0{,}6 \, Q$$

Le stock moyen est la moitié du stock maximal : $0{,}3 \, Q$. Dans la formule de Wilson, $p_u t$ est donc multiplié par $1 - d/p$ :

$$Q^* = \sqrt{\frac{2 \times 4\,800 \times 120}{30 \times 0{,}18 \times 0{,}6}}$$

On calcule le dénominateur puis le quotient :

$$Q^* = \sqrt{\frac{1\,152\,000}{3{,}24}} \approx 596$$

Pour un lot de 600, la campagne et le cycle durent :

$$\frac{600}{50} = 12 \text{ jours} \qquad \frac{600}{20} = 30 \text{ jours}$$

**Conclusion.** Le stock maximal vaut $0{,}6 \, Q$, le lot économique environ 600 pistons ; la campagne dure 12 jours sur un cycle de 30.

:::

```python run
from math import sqrt

p, d, D, C_L, p_u, t = 50, 20, 4800, 120, 30, 0.18
q_etoile = sqrt(2 * D * C_L / (p_u * t * (1 - d / p)))
q_simple = sqrt(2 * D * C_L / (p_u * t))
print(f"Q* = {q_etoile:.0f} pistons (formule simple : {q_simple:.0f})")
Q = 600
stock_max = Q * (1 - d / p)
print(f"campagne {Q / p:.0f} j, cycle {Q / d:.0f} j, stock max {stock_max:.0f}")
print(f"lancements {D / Q * C_L:.0f} €, possession {stock_max / 2 * p_u * t:.0f} €")
```

![Exercice 3 : stock de pistons avec des lots de 600 : il monte de 30 par jour pendant 12 jours jusqu'à 360, puis baisse de 20 par jour pendant 18 jours ; cycle de 30 jours ; stock moyen 180](img/wil-graphe-ex3.svg)

**Sur le graphe.**

- **Montée.** Le stock monte en pente pendant les 12 jours de fabrication (+30 par jour) jusqu'à $0{,}6 \times 600 = 360$ pistons.
- **Descente.** Il redescend en 18 jours (−20 par jour).
- **Ligne verte.** Le stock moyen, à 180, la moitié de 360.
- **Interprétation.** Sous l'axe, 12 jours de tour et 18 jours libres forment un cycle de 30 jours.

# Ce qu'il faut retenir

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
| Juger une remise | coût total achat compris, à chaque lot possible | Exercice 2 |
| Lot fabriqué sur place | facteur $1 - d/p$ sur le stock | Exercice 3 |

# Ressources et liens

- [Vidéos : formule de Wilson, quantité économique de commande (YouTube)](https://www.youtube.com/results?search_query=formule+de+Wilson+quantit%C3%A9+%C3%A9conomique+de+commande)
- [Vidéos : gestion des stocks, exercice corrigé Wilson (YouTube)](https://www.youtube.com/results?search_query=gestion+des+stocks+Wilson+exercice+corrig%C3%A9)
- [Vidéos : SMED, réduire les temps de changement de série (YouTube)](https://www.youtube.com/results?search_query=SMED+changement+de+s%C3%A9rie)
- [Wikipédia, formule de Wilson](https://fr.wikipedia.org/wiki/Formule_de_Wilson)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
