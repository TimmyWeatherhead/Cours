---
titre: Torseurs et statique : les vecteurs qui poussent et qui tournent
niveau: avance
classe: BAC+1
tags: [but-gmp, torseur, statique, PFS, moment, produit vectoriel, bridage]
ordre: 8
resume: Une action mécanique pousse (résultante) et fait tourner (moment) ; le torseur réunit les deux. Le moment d'une force est un produit vectoriel, il dépend du point où on le calcule, et le principe fondamental de la statique (somme des forces et somme des moments nulles) dimensionne appuis et bridages.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **BUT, mécanique (statique du solide)** · **Vient de** : [produit scalaire](produit-scalaire.md) · [géométrie dans l'espace](geometrie-espace.md) · [matrices et rotations](matrices-rotations.md) · [changement de base](changement-de-base-complexes.md) · **Sert à** : [algèbre linéaire](algebre-lineaire.md) (résolution du PFS), dynamique du solide, RDM, dimensionnement des outillages

# Ce que la notion représente

## Pousser et tourner

Une clé sur un écrou, une bride sur une pièce, un outil qui coupe : chaque action mécanique fait deux choses. Elle **pousse** le solide dans une direction, et elle le **fait tourner** autour d'un point. La poussée est la **résultante** $\vec{R}$, la somme des forces. La tendance à tourner est le **moment** $\vec{M}$.

## Le moment : force × bras de levier

Plus on tient une clé loin de l'écrou, plus on serre facilement. Le moment d'une force mesure cet effet : c'est la force multipliée par le **bras de levier**, la distance entre le point de calcul et la droite d'action de la force. Une force dont la droite passe par le point ne fait pas tourner autour de lui. En 3D, le moment est un vecteur, porté par l'axe de rotation : c'est le **produit vectoriel** $\vec{r} \wedge \vec{F}$.

## Le torseur, et pourquoi le point compte

Le **torseur** réunit la résultante et le moment calculé en un point $O$. La résultante ne dépend pas du point, mais le moment, si : la même force fait tourner fort autour d'un point éloigné de sa droite d'action, et pas du tout autour d'un point situé sur elle. On précise donc toujours le point de calcul, et une formule permet de **transporter** le moment d'un point à un autre.

## Le principe fondamental de la statique

Un solide en équilibre ne se déplace pas et ne tourne pas : la somme des résultantes est nulle, et la somme des moments, **calculés au même point**, est nulle. En 3D, cela fait six équations ; dans un problème plan, trois. Leur résolution est un système linéaire, comme en [algèbre linéaire](algebre-lineaire.md).

```mermaid
flowchart TB
    A["Action mécanique"] --> R["Résultante R :<br/>pousser"]
    A --> M["Moment M(O) :<br/>tourner autour de O"]
    M --> V["M = r ∧ F :<br/>force × bras de levier"]
    R --> T["Torseur en O"]
    M --> T
    T --> P["PFS : somme des R = 0<br/>somme des M(O) = 0"]
    P --> D["Appuis, bridages,<br/>dimensionnement"]
```

> **À retenir** : la résultante dit **de combien ça pousse**, le moment dit **autour de quoi et de combien ça tourne**. Le moment dépend du point : on additionne des moments **calculés au même point**.

# Les formules

## Le moment d'une force

Pour une force $\vec{F}$ appliquée en $A$, son moment au point $O$ est

$$\vec{M}(O) = \vec{OA} \wedge \vec{F}$$

Son intensité vaut la force fois le bras de levier $d$ (distance de $O$ à la droite d'action) :

$$\lVert \vec{M}(O) \rVert = d \times \lVert \vec{F} \rVert = \lVert \vec{OA} \rVert \, \lVert \vec{F} \rVert \sin\alpha$$

**Ce que cela représente.** Sur le dessin, une clé de 0,25 m reçoit 80 N à son extrémité. Perpendiculaire au manche, la force a un bras de levier de 0,25 m : moment $0{,}25 \times 80 = 20$ N·m. Inclinée à 60° du manche, la force ne garde qu'un bras de levier de $0{,}25 \times \sin 60° \approx 0{,}217$ m : moment $\approx 17{,}3$ N·m.

![Une clé de 0,25 m : force de 80 N perpendiculaire au manche, bras de levier 0,25 m, moment 20 N·m ; la même force inclinée de 60°, bras de levier 0,217 m, moment 17,3 N·m](img/tor-levier.svg)

## Le produit vectoriel

Pour $\vec{a}(a_x \,; a_y \,; a_z)$ et $\vec{b}(b_x \,; b_y \,; b_z)$ :

$$\vec{a} \wedge \vec{b} = \begin{pmatrix} a_y b_z - a_z b_y \\ a_z b_x - a_x b_z \\ a_x b_y - a_y b_x \end{pmatrix}$$

Le résultat est perpendiculaire à $\vec{a}$ et à $\vec{b}$, orienté par la règle de la main droite, et nul si $\vec{a}$ et $\vec{b}$ sont colinéaires.

**Ce que cela représente.** Sur le dessin, $\vec{r} = (0{,}25 \,; 0 \,; 0)$ (le manche, selon $x$) et $\vec{F} = (0 \,; -80 \,; 0)$ (la force, selon $-y$). Leur produit vectoriel ne garde que la troisième ligne :

$$a_x b_y - a_y b_x = 0{,}25 \times (-80) - 0 = -20$$

$\vec{M} = (0 \,; 0 \,; -20)$ N·m est vertical : c'est l'axe autour duquel l'écrou tourne.

![En perspective : le manche r selon x, la force F selon −y, et le moment r ∧ F = (0 ; 0 ; −20) porté par l'axe vertical de l'écrou, perpendiculaire aux deux](img/tor-vectoriel.svg)

## Le torseur et le changement de point

$$\mathcal{T} = \begin{Bmatrix} \vec{R} \\ \vec{M}(O) \end{Bmatrix}_O \qquad \vec{M}(P) = \vec{M}(O) + \vec{PO} \wedge \vec{R}$$

**Ce que cela représente.** Le moment en $P$ est le moment en $O$, plus l'effet du déplacement de $P$ vers $O$. Sur le dessin, une force $\vec{R} = (0 \,; -500 \,; 0)$ N agit au bout d'une potence, en $A(0{,}4 \,; 0 \,; 0)$ m. En $O$, le bras de levier est 0,4 m : $M_z(O) = -200$ N·m. En $P(0{,}1 \,; 0 \,; 0)$, il n'est plus que de 0,3 m : $M_z(P) = -150$ N·m. Et la formule donne bien

$$\vec{PO} \wedge \vec{R} = (-0{,}1 \,; 0 \,; 0) \wedge (0 \,; -500 \,; 0) = (0 \,; 0 \,; 50) \qquad -200 + 50 = -150$$

![Une potence encastrée en O, la force de 500 N au bout en A (x = 0,4 m) ; le moment vaut 200 N·m en O (bras de levier 0,4 m) et 150 N·m en P (x = 0,1 m, bras de levier 0,3 m)](img/tor-transport.svg)

## Le principe fondamental de la statique (PFS)

Pour un solide en équilibre, avec toutes les actions extérieures :

$$\sum \vec{R} = \vec{0} \qquad \sum \vec{M}(O) = \vec{0}$$

**Ce que cela représente.** Sur le dessin, une plaque de 0,8 m repose sur deux appuis et porte 900 N à 0,3 m de $A$. Les forces s'équilibrent : $562{,}5 + 337{,}5 = 900$. Les moments en $A$ aussi : la charge fait tourner dans un sens ($0{,}3 \times 900 = 270$ N·m), l'appui $B$ dans l'autre ($0{,}8 \times 337{,}5 = 270$ N·m).

![Une plaque sur deux appuis A et B distants de 0,8 m, une charge de 900 N à 0,3 m de A ; réactions 562,5 N en A et 337,5 N en B ; moments en A : 270 N·m dans chaque sens](img/tor-pfs.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\vec{R}$ | résultante : somme des forces | effort de coupe, réaction d'un appui |
| $\vec{M}(O)$ | moment en $O$ : tendance à tourner | couple de serrage, moment de basculement |
| $\wedge$ | produit vectoriel | $\vec{r} \wedge \vec{F}$ : bras de levier en 3D |
| $\vec{M}(P) = \vec{M}(O) + \vec{PO} \wedge \vec{R}$ | transport du moment | moment le long d'une potence |
| PFS | $\sum \vec{R} = \vec{0}$, $\sum \vec{M}(O) = \vec{0}$ | réactions d'appuis, effort de bridage |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Produit scalaire :<br/>projeter"] --> T["Torseurs et PFS"]
    E["Espace : plans,<br/>appuis"] --> T
    M["Matrices, changement<br/>de base"] --> T
    T --> L["Algèbre linéaire :<br/>résoudre le PFS"]
    T --> D["RDM, dynamique,<br/>outillages (BUT)"]
```

C'est **l'aboutissement du fil rouge 2**. Les vecteurs de [seconde](reperes-vecteurs.md) portent maintenant des efforts. Le [produit scalaire](produit-scalaire.md) sépare l'effort qui travaille de l'effort qui écarte ; l'[équation d'un plan](geometrie-espace.md) décrit les surfaces d'appui ; les [matrices](matrices-rotations.md) et le [changement de base](changement-de-base-complexes.md) écrivent un même torseur dans plusieurs repères. Le produit vectoriel est le nouvel outil : il fabrique un vecteur perpendiculaire à deux autres, comme le vecteur normal d'un plan. Et le PFS donne un système linéaire que l'[algèbre linéaire](algebre-lineaire.md) résout.

# Exemple travaillé

**Une plaque horizontale repose sur deux appuis, $A(0 \,; 0 \,; 0)$ et $B(0{,}8 \,; 0 \,; 0)$ (m), qui exercent des réactions verticales $R_A$ et $R_B$. Une charge $\vec{F} = (0 \,; 0 \,; -900)$ N s'applique en $C(0{,}3 \,; 0 \,; 0)$. Calculer les réactions.**

**Étape 1, la somme des forces (selon $z$).**

$$R_A + R_B - 900 = 0$$

**Étape 2, la somme des moments en $A$.** On choisit $A$ pour éliminer $R_A$ (son bras de levier est nul). Composante selon $y$ des moments, avec $M_y = r_z F_x - r_x F_z$ :

$$\text{charge : } -0{,}3 \times (-900) = 270 \qquad \text{appui } B : -0{,}8 \times R_B$$

$$270 - 0{,}8\,R_B = 0$$

**Étape 3, résoudre.**

$$R_B = \frac{270}{0{,}8} = 337{,}5 \text{ N} \qquad R_A = 900 - 337{,}5 = 562{,}5 \text{ N}$$

**Étape 4, interpréter.** L'appui le plus proche de la charge en porte le plus : c'est la règle du levier, écrite avec le PFS.

![Les réactions R_A et R_B en fonction de la position c de la charge sur la plaque, de 0 à 0,8 m : R_B = 1 125 c monte, R_A = 900 − 1 125 c descend ; à c = 0,3 m, 562,5 N et 337,5 N](img/tor-graphe-ex.svg)

**Sur le graphe.** Quand la charge se déplace de $A$ vers $B$, la réaction en $B$ monte en ligne droite ($R_B = \frac{900\,c}{0{,}8} = 1\,125\,c$) et celle en $A$ descend d'autant : leur somme reste 900 N. Au milieu ($c = 0{,}4$), chacune porte 450 N ; à $c = 0{,}3$, on lit 562,5 et 337,5 N.

# Pièges classiques

> **Piège classique** : additionner des moments calculés en des points différents. On ne somme que des moments **au même point**. Sinon, on transporte d'abord avec $\vec{M}(P) = \vec{M}(O) + \vec{PO} \wedge \vec{R}$.

> **Piège n°2** : se tromper de sens dans le transport ou dans le produit vectoriel. $\vec{a} \wedge \vec{b} = -\,\vec{b} \wedge \vec{a}$ : l'ordre change le signe. Dans la formule de transport, c'est $\vec{PO}$ (du nouveau point vers l'ancien). Vérification rapide : calculer directement $\vec{PA} \wedge \vec{F}$ pour une force connue.

> **Piège n°3** : oublier une force dans l'équation des moments. Chaque action extérieure compte dans **les deux** équations du PFS, avec son bras de levier. Une force dont la droite d'action passe par le point choisi a un moment nul en ce point : on choisit ce point pour éliminer un maximum d'inconnues.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Serrer ou plier : la direction du moment

Une clé de 0,25 m, de centre $O$ (l'axe de la vis est $z$), reçoit une force à son extrémité $\vec{r} = (0{,}25 \,; 0 \,; 0)$ m.

1. Calculer le moment en $O$ pour $\vec{F}_1 = (0 \,; -80 \,; 0)$ N.
2. Même question pour $\vec{F}_2 = (0 \,; 0 \,; -80)$ N. Que fait cette force ?
3. Même question pour $\vec{F}_3 = (-40 \,; -69{,}28 \,; 0)$ N (80 N, inclinée de 120° par rapport au manche).

**Solution**

1. **Force horizontale perpendiculaire au manche.**

   $$\vec{r} \wedge \vec{F}_1 = (0 \,; 0 \,; 0{,}25 \times (-80)) = (0 \,; 0 \,; -20) \text{ N·m}$$

   Moment de 20 N·m autour de l'axe $z$ : il serre (ou desserre) la vis.

2. **Force verticale.**

   $$\vec{r} \wedge \vec{F}_2 = (0 \times (-80) - 0 \,;\, 0 \times 0 - 0{,}25 \times (-80) \,;\, 0) = (0 \,; 20 \,; 0) \text{ N·m}$$

   Le moment est porté par $y$, perpendiculaire à l'axe de la vis : la clé **plie** la vis au lieu de la serrer.

3. **Force inclinée.**

   $$\vec{r} \wedge \vec{F}_3 = (0 \,; 0 \,; 0{,}25 \times (-69{,}28)) = (0 \,; 0 \,; -17{,}32) \text{ N·m}$$

   Seule la composante perpendiculaire au manche (69,28 N) serre : $0{,}25 \times 80 \times \sin 120° = 17{,}32$ N·m.

![Le moment de serrage 0,25 × 80 × sin α en fonction de l'angle α entre la force et le manche, de 0° à 180° : maximum 20 N·m à 90°, 17,32 N·m à 60° et à 120°, nul à 0° et 180°](img/tor-graphe-ex1.svg)

**Sur le graphe.** Le moment de serrage suit une demi-arche de sinus. Il est maximal (20 N·m) quand on pousse à angle droit du manche, et nul quand on tire ou pousse dans l'axe du manche. À 120°, on garde 87 % du maximum.

## Exercice 2 — Le moment tout le long d'une potence

Une potence horizontale est encastrée en $O$ et porte au bout, en $A(0{,}4 \,; 0 \,; 0)$ m, une charge $\vec{R} = (0 \,; -500 \,; 0)$ N.

1. Calculer le moment de la charge en $O$.
2. En déduire, par la formule de transport, le moment en $P(x \,; 0 \,; 0)$ pour $x$ entre 0 et 0,4 m. Vérifier pour $x = 0{,}1$.
3. Où la potence est-elle la plus sollicitée ?

**Solution**

1. **Moment en $O$.**

   $$\vec{OA} \wedge \vec{R} = (0{,}4 \,; 0 \,; 0) \wedge (0 \,; -500 \,; 0) = (0 \,; 0 \,; -200) \text{ N·m}$$

2. **Transport.** $\vec{PO} = (-x \,; 0 \,; 0)$ :

   $$\vec{PO} \wedge \vec{R} = (0 \,; 0 \,; 500\,x) \qquad M_z(P) = -200 + 500\,x$$

   Pour $x = 0{,}1$ : $M_z = -150$ N·m, ce qui correspond bien au bras de levier de 0,3 m ($0{,}3 \times 500 = 150$).

3. **Le plus sollicité.** L'intensité $200 - 500\,x$ décroît de 200 N·m (à l'encastrement) à 0 (au bout). C'est **l'encastrement** qui porte le moment maximal : c'est là que la potence casserait, et là qu'on la renforce.

![Le moment M_z(x) = −200 + 500 x le long de la potence, de x = 0 à 0,4 m : −200 N·m à l'encastrement, −150 N·m en x = 0,1, nul au bout](img/tor-graphe-ex2.svg)

**Sur le graphe.** Le moment varie en ligne droite le long de la potence : la formule de transport ajoute $500\,x$ à chaque pas. On lit $-200$ N·m à l'encastrement, $-150$ N·m à 0,1 m et 0 au point d'application de la charge, où le bras de levier est nul.

## Exercice 3 — Bridage d'une pièce en usinage (exercice pivot : mise en position)

**Énoncé.** Une pièce de 200 mm de long et 100 mm de haut repose sur la table (plan $z = 0$), entre $x = 0$ et $x = 0{,}2$ m. Une butée basse (quelques millimètres de haut) en $x = 0{,}2$ m l'empêche de glisser. L'outil exerce $\vec{F}_u = (600 \,; 0 \,; -200)$ N au point $C(0{,}15 \,; 0 \,; 0{,}10)$ m. Une bride appuie verticalement, avec un effort $S$ vers le bas, en $A(0{,}02 \,; 0 \,; 0{,}10)$. On néglige le poids de la pièce.

![Vue de face de la pièce posée sur la table contre une butée basse ; l'effort de coupe F en C, 10 cm au-dessus de la table ; la bride en A, à 2 cm du bord gauche ; l'arête de basculement E au pied de la butée](img/tor-bridage.svg)

1. Quel est le risque ? Autour de quelle arête la pièce peut-elle basculer ?
2. Calculer au point $E(0{,}2 \,; 0 \,; 0)$ de cette arête le moment de $\vec{F}_u$ et celui de la bride (composante selon $y$).
3. En déduire l'effort de bridage minimal, puis le serrage à régler avec un coefficient de sécurité de 2.
4. Que se passe-t-il si la bride est posée en $x = 0{,}19$ m ?

**Solution**

1. **Le risque.** La composante horizontale (600 N) pousse la pièce contre la butée ; appliquée 10 cm au-dessus de la table, elle tend à la faire **basculer** autour de l'arête $E$, au pied de la butée. La butée étant basse, elle n'empêche pas ce basculement. Au début du basculement, table et butée ne touchent plus la pièce qu'en $E$ : leurs actions ont un moment nul en $E$.

2. **Moments en $E$**, avec $M_y = r_z F_x - r_x F_z$.

   Effort de coupe, $\vec{EC} = (-0{,}05 \,; 0 \,; 0{,}10)$ :

   $$M_y = 0{,}10 \times 600 - (-0{,}05) \times (-200) = 60 - 10 = 50 \text{ N·m}$$

   C'est le moment de basculement ; l'effort vertical de coupe, qui plaque la pièce, en retire 10 N·m.

   Bride, $\vec{EA} = (-0{,}18 \,; 0 \,; 0{,}10)$ et effort $(0 \,; 0 \,; -S)$ :

   $$M_y = 0{,}10 \times 0 - (-0{,}18) \times (-S) = -0{,}18\,S$$

   La bride fait tourner dans l'autre sens : elle retient.

3. **PFS, moment en $E$.** La pièce ne bascule pas si

   $$50 - 0{,}18\,S \leq 0 \quad \text{donc} \quad S \geq \frac{50}{0{,}18} \approx 278 \text{ N}$$

   Avec un coefficient de sécurité de 2 : $S \approx 560$ N.

4. **Bride près de l'arête.** Le bras de levier tombe à 0,01 m :

   $$S \geq \frac{50}{0{,}01} = 5\,000 \text{ N}$$

   18 fois plus : un serrage fort ne compense pas une bride mal placée.

```python run
Fu, C = (600, 0, -200), (0.15, 0, 0.10)
E = (0.2, 0, 0)
r = tuple(c - e for c, e in zip(C, E))
M_coupe = r[2]*Fu[0] - r[0]*Fu[2]
print(f"moment de basculement en E : {M_coupe:.0f} N·m")
for xA in (0.02, 0.10, 0.19):
    S = M_coupe / (E[0] - xA)
    print(f"bride en x = {xA:.2f} m : S mini = {S:.0f} N, à régler à {2*S:.0f} N")
```

![L'effort de bridage minimal S = 50 / (0,2 − x) en fonction de la position x de la bride, de 0 à 0,19 m : 278 N en x = 0,02, 500 N en x = 0,1, 5 000 N en x = 0,19 ; la courbe s'envole près de l'arête](img/tor-graphe-ex3.svg)

**Sur le graphe.** L'effort minimal est une hyperbole : il reste modéré tant que la bride est loin de l'arête (278 N à 2 cm du bord gauche, 500 N au milieu), puis s'envole quand on s'approche de $E$ (5 000 N à 1 cm). Le bras de levier, pas le serrage, fait l'efficacité d'une bride.

**Décision : on place la bride au plus loin de l'arête de basculement, en $x = 0{,}02$ m, et on la règle à 560 N (278 N minimum × 2) ; une bride posée près de la butée demanderait 5 000 N pour le même effet.**

# Ce qu'il faut retenir

- Une action mécanique pousse et fait tourner :
  - $\boldsymbol{\mathcal{T} = \begin{Bmatrix} \vec{R} \\ \vec{M}(O) \end{Bmatrix}_O}$
- Le moment d'une force, force × bras de levier :
  - $\boldsymbol{\vec{M}(O) = \vec{OA} \wedge \vec{F}}$
  - $\boldsymbol{\lVert \vec{M} \rVert = d \times \lVert \vec{F} \rVert}$
- Le moment dépend du point :
  - $\boldsymbol{\vec{M}(P) = \vec{M}(O) + \vec{PO} \wedge \vec{R}}$
- Équilibre (PFS), moments au même point :
  - $\boldsymbol{\sum \vec{R} = \vec{0}}$
  - $\boldsymbol{\sum \vec{M}(O) = \vec{0}}$
- Image mentale : la clé, plus efficace quand on la tient loin et à angle droit.
- En GMP : réactions d'appuis, couples de serrage, moments de flexion, bridages.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer un moment de force | $\vec{OA} \wedge \vec{F}$, ou $d \times F$ | Les formules |
| Savoir si une force serre ou plie | direction de $\vec{r} \wedge \vec{F}$ | Exercice 1 |
| Déplacer le point de calcul | $\vec{M}(P) = \vec{M}(O) + \vec{PO} \wedge \vec{R}$ | Exercice 2 |
| Calculer des réactions d'appuis | PFS : forces, puis moments en un appui | Exemple travaillé |
| Trouver où une poutre est la plus chargée | moment le long de la poutre | Exercice 2 |
| Dimensionner un bridage | moment autour de l'arête de basculement | Exercice 3 |

# Ressources et liens

- [YouTube — torseurs et statique du solide](https://www.youtube.com/results?search_query=torseur+statique+du+solide+cours)
- [YouTube — principe fondamental de la statique](https://www.youtube.com/results?search_query=principe+fondamental+de+la+statique+torseurs)
- [YouTube — produit vectoriel et moment d'une force](https://www.youtube.com/results?search_query=produit+vectoriel+moment+d%27une+force)
- [Revise ton BUT — GMP](https://revisetonbut.fr/gmp)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
