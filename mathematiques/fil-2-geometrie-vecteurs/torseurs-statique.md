---
titre: Torseurs et statique : les vecteurs qui poussent et qui tournent
niveau: avance
classe: BAC+1
filiere: [BUT]
tags: [but-gmp, torseur, statique, PFS, moment, produit vectoriel, bridage]
ordre: 8
resume: Une action mécanique pousse (résultante) et fait tourner (moment) ; le torseur réunit les deux. Le moment d'une force est un produit vectoriel, il dépend du point où on le calcule, et le principe fondamental de la statique (somme des forces et somme des moments nulles) dimensionne appuis et bridages.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **BUT, mécanique (statique du solide)** · **Vient de** : [produit scalaire](produit-scalaire.md) · [géométrie dans l'espace](geometrie-espace.md) · [matrices et rotations](matrices-rotations.md) · [changement de base](changement-de-base-complexes.md) · **Sert à** : [algèbre linéaire](algebre-lineaire.md) (résolution du PFS), dynamique du solide, RDM, dimensionnement des outillages

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources « Mécanique » (statique du solide : modélisation des actions mécaniques par des torseurs, principe fondamental de la statique) et « Mathématiques appliquées et outils scientifiques » (calcul vectoriel, produit vectoriel)

# Ce que la notion représente

## Pousser et tourner

<!-- zone-niveau pousser-tourner : Première → BAC+1 -->
::: niveau Première
En physique, depuis la Seconde, une action sur une pièce se modélise par une **force**, représentée par un vecteur : une norme (en newtons, N), une direction et un sens. Une clé sur un écrou montre qu'une action fait deux choses : elle **pousse** la pièce et elle la **fait tourner**.

La poussée totale est la somme des vecteurs forces, la **résultante** $\vec{R}$ (un mot vu en première STI2D). L'effet qui fait tourner s'appelle le **moment** $\vec{M}$, un mot vu en terminale STI2D ou après le bac.
:::

::: niveau Terminale
Une action mécanique se modélise par une force, c'est-à-dire un vecteur : norme en newtons (N), direction, sens. Sur une clé, un écrou ou une bride, elle fait deux choses : elle **pousse** le solide et elle le **fait tourner** autour d'un point.

La somme des vecteurs forces donne la poussée : c'est la **résultante** $\vec{R}$. La tendance à tourner est le **moment** $\vec{M}$ ; ce vecteur se définit après le bac.
:::

::: niveau BAC+1
Une clé sur un écrou, une bride sur une pièce, un outil qui coupe : chaque action mécanique fait deux choses. Elle **pousse** le solide dans une direction, et elle le **fait tourner** autour d'un point. La poussée est la **résultante** $\vec{R}$, la somme des forces. La tendance à tourner est le **moment** $\vec{M}$.
:::

::: facile
Une force fait 2 choses sur une pièce.
Elle **pousse** la pièce.
Elle **fait tourner** la pièce.
La poussée s'appelle la **résultante**.
L'effet de rotation s'appelle le **moment**.
:::

## Le moment : force × bras de levier

<!-- zone-niveau moment-levier : Première → BAC+1 -->
::: niveau Première
Plus on tient une clé loin de l'écrou, plus on serre facilement. On mesure cet effet par la force multipliée par le **bras de levier** $d$, la distance entre l'écrou et la droite qui porte la force. Ce produit s'appelle le **moment** de la force, un mot vu en terminale STI2D ou après le bac.

Avec une clé de 0,25 m et une force de 80 N perpendiculaire au manche : $0{,}25 \times 80 = 20$ N·m. Si la force est inclinée de 60° sur le manche, le triangle rectangle donne $d = 0{,}25 \times \sin 60° \approx 0{,}217$ m, donc un effet $\approx 17{,}3$ N·m.

Une force dont la droite passe par l'écrou ne le fait pas tourner : $d = 0$.
:::

::: niveau Terminale
Plus on tient une clé loin de l'écrou, plus on serre facilement. Cet effet vaut la force multipliée par le **bras de levier** $d$, la distance entre le point de calcul et la droite d'action de la force ; c'est le **moment** de la force, vu en terminale STI2D ou après le bac.

Clé de 0,25 m, force de 80 N perpendiculaire au manche : $0{,}25 \times 80 = 20$ N·m. Inclinée de 60° sur le manche, seule la partie perpendiculaire, $80 \times \sin 60° \approx 69{,}3$ N, fait tourner : $0{,}25 \times 69{,}3 \approx 17{,}3$ N·m.

En 3D, le moment devient un vecteur porté par l'axe de rotation ; il se calcule par le **produit vectoriel** $\vec{r} \wedge \vec{F}$, vu après le bac.
:::

::: niveau BAC+1
Plus on tient une clé loin de l'écrou, plus on serre facilement. Le moment d'une force mesure cet effet : c'est la force multipliée par le **bras de levier**, la distance entre le point de calcul et la droite d'action de la force.

Une force dont la droite d'action passe par le point ne fait pas tourner autour de lui. En 3D, le moment est un vecteur, porté par l'axe de rotation : c'est le **produit vectoriel** $\vec{r} \wedge \vec{F}$.
:::

::: facile
On serre un écrou avec une clé.
On tient la clé loin de l'écrou.
On serre plus facilement.
Le moment = force × **bras de levier**.
:::

## Le torseur, et pourquoi le point compte

<!-- zone-niveau torseur-point : Première → BAC+1 -->
::: niveau Première
Une potence fixée en $O$ porte 500 N à son bout, à 0,4 m de $O$. Autour de $O$, l'effet qui fait tourner vaut $0{,}4 \times 500 = 200$ N·m. Autour du point $P$ situé à 0,1 m de $O$, le bras de levier n'est plus que 0,3 m : $0{,}3 \times 500 = 150$ N·m.

La force est la même, mais l'effet de rotation dépend du point choisi : au bout de la potence, il est nul. On donne donc toujours le point de calcul. Après le bac, la force et cet effet réunis forment un **torseur**.
:::

::: niveau Terminale
La force de 500 N au bout d'une potence, à 0,4 m de l'encastrement $O$, reste la même partout. Son effet de rotation, si : $0{,}4 \times 500 = 200$ N·m autour de $O$, $0{,}3 \times 500 = 150$ N·m autour du point $P$ situé à 0,1 m de $O$, et 0 autour du bout.

On précise donc toujours le point de calcul. Après le bac, la force et le moment en un point réunis s'appellent un **torseur**, et une formule **transporte** le moment d'un point à un autre.
:::

::: niveau BAC+1
Le **torseur** réunit la résultante et le moment calculé en un point $O$. La résultante ne dépend pas du point, mais le moment, si : la même force fait tourner fort autour d'un point éloigné de sa droite d'action, et pas du tout autour d'un point situé sur elle.

On précise donc toujours le point de calcul, et une formule permet de **transporter** le moment d'un point à un autre.
:::

::: facile
Le **torseur** regroupe la résultante et le moment.
La résultante reste la même partout.
Le moment change avec le point choisi.
On écrit donc toujours le point de calcul.
:::

## Le principe fondamental de la statique

<!-- zone-niveau pfs-equilibre : Première → BAC+1 -->
::: niveau Première
Le principe d'inertie, vu en physique en Seconde, dit qu'une pièce immobile subit des forces qui se compensent. Pour qu'elle ne tourne pas non plus, les effets de rotation doivent aussi se compenser, autour d'un même point.

Une plaque de 0,8 m posée sur deux appuis porte 900 N à 0,3 m de l'appui $A$. Les appuis donnent 562,5 N et 337,5 N : $562{,}5 + 337{,}5 = 900$. Autour de $A$ : $0{,}3 \times 900 = 270$ et $0{,}8 \times 337{,}5 = 270$ N·m. On résout un système de deux équations, comme en [algèbre linéaire](algebre-lineaire.md).
:::

::: niveau Terminale
Une pièce immobile vérifie le principe d'inertie : la somme des vecteurs forces est nulle. Pour qu'elle ne tourne pas, la somme des moments, **calculés au même point**, est nulle aussi. Dans l'espace, cela fait six équations ; dans un problème plan, trois.

Plaque de 0,8 m sur deux appuis, 900 N à 0,3 m de $A$ : $562{,}5 + 337{,}5 = 900$ N, et autour de $A$, $0{,}3 \times 900 = 0{,}8 \times 337{,}5 = 270$ N·m. Ce système linéaire se résout comme en [algèbre linéaire](algebre-lineaire.md).
:::

::: niveau BAC+1
Un solide en équilibre ne se déplace pas et ne tourne pas : la somme des résultantes est nulle, et la somme des moments, **calculés au même point**, est nulle. En 3D, cela fait six équations ; dans un problème plan, trois. Leur résolution est un système linéaire, comme en [algèbre linéaire](algebre-lineaire.md).
:::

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

::: facile
Une pièce en **équilibre** reste immobile.
La somme des forces vaut 0.
La somme des moments vaut 0.
On calcule tous les moments au même point.
On obtient des équations à résoudre.
:::

# Les formules

## Le moment d'une force

Pour une force $\vec{F}$ appliquée en $A$, son moment au point $O$ est

$$\vec{M}(O) = \vec{OA} \wedge \vec{F}$$

Son intensité vaut la force fois le bras de levier $d$ (distance de $O$ à la droite d'action) :

$$\lVert \vec{M}(O) \rVert = d \times \lVert \vec{F} \rVert = \lVert \vec{OA} \rVert \, \lVert \vec{F} \rVert \sin\alpha$$

**Ce que cela représente.**

- **Données.** Sur le dessin, une clé de 0,25 m reçoit 80 N à son extrémité.
- **Méthode.** On multiplie la force par le bras de levier : $M = d \times F$.
- **Résultat.** Force perpendiculaire au manche : $M = 0{,}25 \times 80 = 20$ N·m. Inclinée à 60° : $d = 0{,}25 \times \sin 60° \approx 0{,}217$ m et $M \approx 17{,}3$ N·m.
- **Interprétation.** Seule la partie de la force perpendiculaire au manche fait tourner.

![Une clé de 0,25 m : force de 80 N perpendiculaire au manche, bras de levier 0,25 m, moment 20 N·m ; la même force inclinée de 60°, bras de levier ≈ 0,217 m, moment ≈ 17,3 N·m](img/tor-levier.svg)

## Le produit vectoriel

Pour $\vec{a}(a_x \,; a_y \,; a_z)$ et $\vec{b}(b_x \,; b_y \,; b_z)$ :

$$\vec{a} \wedge \vec{b} = \begin{pmatrix} a_y b_z - a_z b_y \\ a_z b_x - a_x b_z \\ a_x b_y - a_y b_x \end{pmatrix}$$

Le résultat est perpendiculaire à $\vec{a}$ et à $\vec{b}$, orienté par la règle de la main droite, et nul si $\vec{a}$ et $\vec{b}$ sont colinéaires.

**Ce que cela représente.**

- **Données.** Sur le dessin, $\vec{r} = (0{,}25 \,; 0 \,; 0)$ (le manche, selon $x$) et $\vec{F} = (0 \,; -80 \,; 0)$ (la force, selon $-y$).
- **Méthode.** Seule la troisième ligne du produit vectoriel est non nulle : $a_x b_y - a_y b_x = 0{,}25 \times (-80) - 0 = -20$.
- **Résultat.** $\vec{M} = (0 \,; 0 \,; -20)$ N·m.
- **Interprétation.** Le moment est vertical : c'est l'axe autour duquel l'écrou tourne.

![En perspective : le manche r selon x, la force F selon −y, et le moment r ∧ F = (0 ; 0 ; −20) porté par l'axe vertical de l'écrou, perpendiculaire aux deux](img/tor-vectoriel.svg)

## Le torseur et le changement de point

$$\mathcal{T} = \begin{Bmatrix} \vec{R} \\ \vec{M}(O) \end{Bmatrix}_O \qquad \vec{M}(P) = \vec{M}(O) + \vec{PO} \wedge \vec{R}$$

**Ce que cela représente.**

- **Données.** Sur le dessin, $\vec{R} = (0 \,; -500 \,; 0)$ N agit au bout d'une potence, en $A(0{,}4 \,; 0 \,; 0)$ m.
- **Méthode.** En $O$, le bras de levier est 0,4 m : $M_z(O) = -200$ N·m. On transporte en $P(0{,}1 \,; 0 \,; 0)$ :

  $$\vec{PO} \wedge \vec{R} = (-0{,}1 \,; 0 \,; 0) \wedge (0 \,; -500 \,; 0) = (0 \,; 0 \,; 50)$$

- **Résultat.** $M_z(P) = -200 + 50 = -150$ N·m.
- **Interprétation.** En $P$, le bras de levier n'est plus que de 0,3 m : $0{,}3 \times 500 = 150$ N·m, comme la formule.

![Une potence encastrée en O, la force de 500 N au bout en A (x = 0,4 m) ; le moment vaut 200 N·m en O (bras de levier 0,4 m) et 150 N·m en P (x = 0,1 m, bras de levier 0,3 m)](img/tor-transport.svg)

## Le principe fondamental de la statique (PFS)

Pour un solide en équilibre, avec toutes les actions extérieures :

$$\sum \vec{R} = \vec{0} \qquad \sum \vec{M}(O) = \vec{0}$$

**Ce que cela représente.**

- **Données.** Sur le dessin, une plaque de 0,8 m repose sur deux appuis et porte 900 N à 0,3 m de $A$.
- **Méthode.** On vérifie les deux équations du PFS en $A$ : $\sum F_z = 0$ et $\sum M(A) = 0$.
- **Résultat.** $562{,}5 + 337{,}5 = 900$ N ; en $A$, $0{,}3 \times 900 = 270$ N·m et $0{,}8 \times 337{,}5 = 270$ N·m.
- **Interprétation.** La charge fait tourner dans un sens, l'appui $B$ dans l'autre, avec le même moment.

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

C'est **l'aboutissement du fil rouge 2**. Les vecteurs de [seconde](reperes-vecteurs.md) portent maintenant des efforts :

- le [produit scalaire](produit-scalaire.md) sépare l'effort qui travaille de l'effort qui écarte ;
- l'[équation d'un plan](geometrie-espace.md) décrit les surfaces d'appui ;
- les [matrices](matrices-rotations.md) et le [changement de base](changement-de-base-complexes.md) écrivent un même torseur dans plusieurs repères.

Le produit vectoriel est le nouvel outil : il fabrique un vecteur perpendiculaire à deux autres, comme le vecteur normal d'un plan. Le PFS donne un système linéaire que l'[algèbre linéaire](algebre-lineaire.md) résout.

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

**Sur le graphe.**

- **Droites.** Quand la charge va de $A$ vers $B$, $R_B = 1\,125\,c$ monte en ligne droite et $R_A$ descend d'autant : leur somme reste 900 N.
- **Lectures.** Au milieu ($c = 0{,}4$), chacune porte 450 N ; à $c = 0{,}3$, on lit 562,5 et 337,5 N.
- **Interprétation.** L'appui le plus proche de la charge en porte le plus.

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

   Seule la composante perpendiculaire au manche (69,28 N) serre : $0{,}25 \times 80 \times \sin 120° \approx 17{,}32$ N·m.

::: demonstration

**Données.** $\vec{r} = (0{,}25 \,; 0 \,; 0)$ m ; $\vec{F}_1 = (0 \,; -80 \,; 0)$, $\vec{F}_2 = (0 \,; 0 \,; -80)$, $\vec{F}_3 = (-40 \,; -69{,}28 \,; 0)$ N.

**Raisonnement.** Démonstration directe : le produit vectoriel du bras de levier par chaque force donne son moment, contrôlé par bras × force × sinus.

On écrit le produit vectoriel avec $r_y = r_z = 0$ ; il ne reste que deux composantes :

$$\vec{r} \wedge \vec{F} = (0 \,;\, -r_x F_z \,;\, r_x F_y)$$

Pour $\vec{F}_1$, $F_z = 0$ et $F_y = -80$ :

$$\vec{r} \wedge \vec{F}_1 = (0 \,; 0 \,; 0{,}25 \times (-80)) = (0 \,; 0 \,; -20)$$

Pour $\vec{F}_2$, $F_z = -80$ et $F_y = 0$ :

$$\vec{r} \wedge \vec{F}_2 = (0 \,; -0{,}25 \times (-80) \,; 0) = (0 \,; 20 \,; 0)$$

Pour $\vec{F}_3$, $F_z = 0$ et $F_y = -69{,}28$ :

$$\vec{r} \wedge \vec{F}_3 = (0 \,; 0 \,; 0{,}25 \times (-69{,}28)) = (0 \,; 0 \,; -17{,}32)$$

On contrôle avec le bras de levier et l'angle :

$$0{,}25 \times 80 \times \sin 120° \approx 17{,}32$$

**Conclusion.** $\vec{F}_1$ serre avec 20 N·m autour de $z$ ; $\vec{F}_2$ donne 20 N·m autour de $y$ et plie la vis ; $\vec{F}_3$ serre avec 17,32 N·m.

:::

```python run
import math


def cross(a, b):
    """Return the cross product a ∧ b of two 3D vectors."""
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


WRENCH_LENGTH = 0.25  # m
FORCE_NORM = 80  # N
lever_arm = (WRENCH_LENGTH, 0, 0)
forces = {"F1": (0, -80, 0), "F2": (0, 0, -80), "F3": (-40, -69.28, 0)}

for name, force in forces.items():
    moment = cross(lever_arm, force)
    # + 0.0 turns a possible -0.0 into 0
    shown = " ; ".join(f"{round(m, 2) + 0.0:g}" for m in moment)
    print(f"{name} : r ∧ F = ({shown}) N·m")

check = WRENCH_LENGTH * FORCE_NORM * math.sin(math.radians(120))
print(f"contrôle : 0.25 × 80 × sin 120° ≈ {check:.2f} N·m")
```

![Le moment de serrage 0,25 × 80 × sin α en fonction de l'angle α entre la force et le manche, de 0° à 180° : maximum 20 N·m à 90°, ≈ 17,32 N·m à 60° et à 120°, nul à 0° et 180°](img/tor-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe.** Le moment de serrage suit une demi-arche de sinus.
- **Extrêmes.** Il vaut 20 N·m à angle droit du manche, et 0 quand on pousse dans l'axe du manche.
- **Interprétation.** À 120°, on garde $\sin 120° \approx 87$ % du maximum.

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

   Pour $x = 0{,}1$ : $M_z = -150$ N·m. C'est bien le bras de levier de 0,3 m : $0{,}3 \times 500 = 150$.

3. **Le plus sollicité.** L'intensité $200 - 500\,x$ décroît de 200 N·m (à l'encastrement) à 0 (au bout).

   C'est **l'encastrement** qui porte le moment maximal : c'est là que la potence casserait, et là qu'on la renforce.

::: demonstration

**Données.** $A(0{,}4 \,; 0 \,; 0)$ m ; $\vec{R} = (0 \,; -500 \,; 0)$ N ; $P(x \,; 0 \,; 0)$.

**Raisonnement.** Démonstration directe : la formule de transport des moments, $\vec{M}(P) = \vec{M}(O) + \vec{PO} \wedge \vec{R}$.

On calcule le moment en $O$ ; seule la composante selon $z$ est non nulle :

$$M_z(O) = 0{,}4 \times (-500) - 0 \times 0 = -200$$

On écrit le vecteur du nouveau point vers l'ancien :

$$\vec{PO} = (0 - x \,; 0 \,; 0) = (-x \,; 0 \,; 0)$$

Son produit vectoriel avec $\vec{R}$ n'a qu'une composante selon $z$ :

$$(\vec{PO} \wedge \vec{R})_z = (-x) \times (-500) - 0 \times 0 = 500\,x$$

On l'ajoute au moment en $O$ :

$$M_z(P) = -200 + 500\,x$$

Pour $x = 0{,}1$, on remplace :

$$M_z(P) = -200 + 500 \times 0{,}1 = -150$$

**Conclusion.** $M_z(O) = -200$ N·m et $M_z(P) = -200 + 500\,x$, soit $-150$ N·m en $x = 0{,}1$ ; le maximum est à l'encastrement.

:::

```python run
LOAD_Y = -500  # N, component R_y of the load
TIP_X = 0.4  # m, abscissa of the tip A

moment_at_o = TIP_X * LOAD_Y  # M_z(O) = x_A × R_y
for x in (0, 0.1, 0.2, 0.4):
    transport = (-x) * LOAD_Y  # (PO ∧ R)_z with PO = (-x ; 0 ; 0)
    moment_at_p = moment_at_o + transport
    print(f"x = {x:.1f} m : M_z = {moment_at_p:.0f} N·m")
```

![Le moment M_z(x) = −200 + 500 x le long de la potence, de x = 0 à 0,4 m : −200 N·m à l'encastrement, −150 N·m en x = 0,1, nul au bout](img/tor-graphe-ex2.svg)

**Sur le graphe.**

- **Droite.** Le moment varie en ligne droite : la formule de transport ajoute $500\,x$.
- **Lectures.** $-200$ N·m à l'encastrement, $-150$ N·m à 0,1 m, 0 au point d'application de la charge.
- **Interprétation.** Au bout, le bras de levier est nul ; à l'encastrement, il est maximal.

## Exercice 3 — Bridage d'une pièce en usinage (exercice pivot : mise en position)

**Énoncé.** Une pièce de 200 mm de long et 100 mm de haut repose sur la table (plan $z = 0$), entre $x = 0$ et $x = 0{,}2$ m. Une butée basse (quelques millimètres de haut) en $x = 0{,}2$ m l'empêche de glisser.

L'outil exerce $\vec{F}_u = (600 \,; 0 \,; -200)$ N au point $C(0{,}15 \,; 0 \,; 0{,}10)$ m. Une bride appuie verticalement, avec un effort $S$ vers le bas, en $A(0{,}02 \,; 0 \,; 0{,}10)$. On néglige le poids de la pièce.

![Vue de face de la pièce posée sur la table contre une butée basse ; l'effort de coupe F en C, 10 cm au-dessus de la table ; la bride en A, à 2 cm du bord gauche ; l'arête de basculement E au pied de la butée](img/tor-bridage.svg)

1. Quel est le risque ? Autour de quelle arête la pièce peut-elle basculer ?
2. Calculer au point $E(0{,}2 \,; 0 \,; 0)$ de cette arête le moment de $\vec{F}_u$ et celui de la bride (composante selon $y$).
3. En déduire l'effort de bridage minimal, puis le serrage à régler avec un coefficient de sécurité de 2.
4. Que se passe-t-il si la bride est posée en $x = 0{,}19$ m ?

**Solution**

1. **Le risque.** La composante horizontale (600 N) pousse la pièce contre la butée. Appliquée 10 cm au-dessus de la table, elle tend à la faire **basculer** autour de l'arête $E$, au pied de la butée, que la butée basse n'empêche pas.

   Au début du basculement, table et butée ne touchent plus la pièce qu'en $E$ : leurs actions ont un moment nul en $E$.

2. **Moments en $E$**, avec $M_y = r_z F_x - r_x F_z$.

   Effort de coupe, $\vec{EC} = (-0{,}05 \,; 0 \,; 0{,}10)$ :

   $$M_y = 0{,}10 \times 600 - (-0{,}05) \times (-200) = 60 - 10 = 50 \text{ N·m}$$

   C'est le moment de basculement ; l'effort vertical de coupe, qui plaque la pièce, en retire 10 N·m.

   Bride, $\vec{EA} = (-0{,}18 \,; 0 \,; 0{,}10)$ et effort $(0 \,; 0 \,; -S)$ :

   $$M_y = 0{,}10 \times 0 - (-0{,}18) \times (-S) = -0{,}18\,S$$

   La bride fait tourner dans l'autre sens : elle retient.

3. **PFS, moment en $E$.** La pièce ne bascule pas si

   $$50 - 0{,}18\,S \leq 0 \quad \text{donc} \quad S \geq \frac{50}{0{,}18} \approx 278 \text{ N}$$

   Avec un coefficient de sécurité de 2 : $S \approx 2 \times 278 = 556$ N.

4. **Bride près de l'arête.** Le bras de levier tombe à 0,01 m :

   $$S \geq \frac{50}{0{,}01} = 5\,000 \text{ N}$$

   18 fois plus : un serrage fort ne compense pas une bride mal placée.

::: demonstration

**Données.** $\vec{F}_u = (600 \,; 0 \,; -200)$ N en $C(0{,}15 \,; 0 \,; 0{,}10)$ ; bride $(0 \,; 0 \,; -S)$ en $A(0{,}02 \,; 0 \,; 0{,}10)$ ; arête $E(0{,}2 \,; 0 \,; 0)$ ; sécurité 2.

**Raisonnement.** Démonstration directe : les moments en l'arête de basculement, puis l'inéquation de non-basculement donne le bridage.

On calcule le vecteur de $E$ au point d'application de la coupe :

$$\vec{EC} = (0{,}15 - 0{,}2 \,; 0 \,; 0{,}10) = (-0{,}05 \,; 0 \,; 0{,}10)$$

La composante selon $y$ du moment de la coupe est $r_z F_x - r_x F_z$ :

$$M_y = 0{,}10 \times 600 - (-0{,}05) \times (-200) = 60 - 10 = 50$$

On fait de même pour la bride, avec $\vec{EA} = (-0{,}18 \,; 0 \,; 0{,}10)$ :

$$M_y = 0{,}10 \times 0 - (-0{,}18) \times (-S) = -0{,}18\,S$$

La pièce ne bascule pas si la somme des moments en $E$ ne la fait pas tourner :

$$50 - 0{,}18\,S \leq 0$$

On isole $S$ :

$$S \geq \frac{50}{0{,}18} \approx 278$$

Avec la bride en $x = 0{,}19$, le bras de levier devient $0{,}2 - 0{,}19 = 0{,}01$ m :

$$S \geq \frac{50}{0{,}01} = 5\,000$$

**Conclusion.** Moment de basculement 50 N·m ; bride en $x = 0{,}02$ : au moins ≈ 278 N, réglée à environ 556 N ; en $x = 0{,}19$ : au moins 5 000 N, soit 10 000 N avec la sécurité.

:::

```python run
SAFETY_FACTOR = 2
cutting_force = (600, 0, -200)  # N
cutting_point = (0.15, 0, 0.10)  # m, point C
edge = (0.2, 0, 0)  # m, point E of the tipping edge

edge_to_cut = tuple(c - e for c, e in zip(cutting_point, edge))  # vector EC
# M_y = r_z F_x - r_x F_z
tipping_moment = (edge_to_cut[2] * cutting_force[0]
                  - edge_to_cut[0] * cutting_force[2])
print(f"moment de basculement en E : {tipping_moment:.0f} N·m")

for clamp_x in (0.02, 0.10, 0.19):
    lever = edge[0] - clamp_x  # m, never zero: the clamp stays left of E
    minimum = tipping_moment / lever
    setting = SAFETY_FACTOR * minimum
    print(f"bride en x = {clamp_x:.2f} m : S mini ≈ {minimum:.0f} N, "
          f"à régler à ≈ {setting:.0f} N")
```

![L'effort de bridage minimal S = 50 / (0,2 − x) en fonction de la position x de la bride, de 0 à 0,19 m : ≈ 278 N en x = 0,02, 500 N en x = 0,1, 5 000 N en x = 0,19 ; la courbe s'envole près de l'arête](img/tor-graphe-ex3.svg)

**Sur le graphe.**

- **Hyperbole.** L'effort minimal $S = 50 / (0{,}2 - x)$ reste modéré loin de l'arête : ≈ 278 N à 2 cm du bord gauche, 500 N au milieu.
- **Près de $E$.** Il s'envole : 5 000 N à 1 cm de l'arête.
- **Interprétation.** Le bras de levier, pas le serrage, fait l'efficacité d'une bride.

**Décision : on place la bride au plus loin de l'arête de basculement, en $x = 0{,}02$ m, et on la règle à environ 556 N (≈ 278 N minimum × 2) ; une bride posée près de la butée demanderait 10 000 N (5 000 N minimum × 2) pour le même effet.**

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
