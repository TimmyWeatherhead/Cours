---
id: Timmy-MAT-GEO-TSTA-001
titre: Torseurs et statique : les vecteurs qui poussent et qui tournent
niveau: avance
classe: BAC+1
filiere: [BUT]
tags: [but-gmp, torseur, statique, PFS, moment, produit vectoriel, bridage]
metiers: [Méthodes, Outillage, Conception mécanique et calcul]
ordre: 8
resume: Une force pousse une pièce et la fait tourner. Ce cours apprend à calculer l'effet de rotation, appelé moment, puis à écrire qu'une pièce reste immobile. On s'en sert pour régler une clé, choisir un appui ou placer une bride.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **BUT, mécanique (statique du solide)** · **Vient de** : [produit scalaire](produit-scalaire.md) · [géométrie dans l'espace](geometrie-espace.md) · [matrices et rotations](matrices-rotations.md) · [changement de base](changement-de-base-complexes.md) · **Sert à** : [algèbre linéaire](algebre-lineaire.md) (résoudre les équations), dynamique du solide, résistance des matériaux (RDM), outillages

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources « Mécanique » (statique du solide : modélisation des actions mécaniques par des torseurs, principe fondamental de la statique) et « Mathématiques appliquées et outils scientifiques » (calcul vectoriel, produit vectoriel)

**À la fin de ce cours, vous saurez :**

- calculer le moment d'une force (exercices 1 et 2) ;
- calculer ce moment en un autre point (exercices 3 et 4) ;
- trouver les forces qui tiennent une pièce immobile (exercices 5 et 7) ;
- placer et régler une bride (exercice 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Pousser et tourner

Ouvrez une porte en poussant près de la poignée, puis tout près des gonds. Avec la même force, la porte s'ouvre facilement dans le premier cas et presque pas dans le second. L'endroit où l'on pousse compte autant que la force.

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
Plus on tient une clé loin de l'écrou, plus on serre facilement. Cet effet vaut la force multipliée par le **bras de levier** $d$, la distance entre le point de calcul et la droite d'action de la force. C'est le **moment** de la force, vu en terminale STI2D ou après le bac.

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
Le **torseur** réunit la résultante et le moment calculé en un point $O$. La résultante ne dépend pas du point, mais le moment en dépend. La même force fait tourner fort autour d'un point éloigné de sa droite d'action, et pas du tout autour d'un point situé sur elle.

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

> **À retenir** :
>
> - **La résultante.** Elle dit de combien l'action pousse.
> - **Le moment.** Il dit de combien elle fait tourner, et autour de quel axe.
> - **Le point.** On additionne seulement des moments calculés au même point.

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

- $\vec{M}(O)$ : le moment au point $O$, en newtons-mètres (N·m) ;
- $\vec{OA}$ : le vecteur qui va du point de calcul au point où la force s'applique, en mètres ;
- $\wedge$ : le **produit vectoriel**, expliqué dans la partie suivante ;
- $\alpha$ : l'angle entre $\vec{OA}$ et $\vec{F}$.

Par exemple, 10 N à angle droit au bout d'un manche de 0,5 m donnent $0{,}5 \times 10 = 5$ N·m.

::: demonstration Force fois bras de levier

**Données.** Une force $\vec{F}$ appliquée en $A$, un point $O$ et l'angle $\alpha$ entre $\vec{OA}$ et $\vec{F}$. Le point $H$ est le pied de la perpendiculaire menée de $O$ à la droite d'action : $d = OH$.

**On cherche.** La norme du moment, et ce qui se passe si la force glisse sur sa droite d'action.

**Raisonnement.** Démonstration directe : on lit le bras de levier dans le triangle rectangle $OHA$, puis on déplace le point $A$.

:::: calcul La norme du moment
- [3] La norme d'un produit vectoriel est démontrée dans la partie suivante :

  $$\lVert \vec{OA} \wedge \vec{F} \rVert = \lVert \vec{OA} \rVert \, \lVert \vec{F} \rVert \sin\alpha$$

- [4] Dans le triangle $OHA$, rectangle en $H$, le côté opposé à l'angle en $A$ est $OH$ :

  $$d = \lVert \vec{OA} \rVert \sin\alpha$$

- [1] On remplace :

  $$\lVert \vec{M}(O) \rVert = d \times \lVert \vec{F} \rVert$$

::::

L'angle du triangle en $A$ vaut $\alpha$ ou $180° - \alpha$. Ces deux angles ont le même sinus.

**La force glisse sur sa droite.** Si elle s'applique en $A'$, sur la même droite, le vecteur $\vec{AA'}$ est colinéaire à $\vec{F}$. Alors $\vec{AA'} \wedge \vec{F} = \vec{0}$ et le moment ne change pas.

**Conclusion.** Le moment vaut la force multipliée par la distance de $O$ à sa droite d'action, en N·m.

**Source.** [Massachusetts Institute of Technology, *Static Equilibrium Force and Moment*, en anglais](https://web.mit.edu/1.105/emech2_04.pdf)

:::

**Ce que cela représente.**

- **Données.** Sur le dessin, une clé de 0,25 m reçoit 80 N à son extrémité.
- **Méthode.** On multiplie la force par le bras de levier : $M = d \times F$.
- **Résultat.** Force perpendiculaire au manche : $M = 0{,}25 \times 80 = 20$ N·m. Inclinée à 60° : $d = 0{,}25 \times \sin 60° \approx 0{,}217$ m et $M \approx 17{,}3$ N·m.
- **Interprétation.** Seule la partie de la force perpendiculaire au manche fait tourner.

![Une clé de 0,25 m : force de 80 N perpendiculaire au manche, bras de levier 0,25 m, moment 20 N·m ; la même force inclinée de 60°, bras de levier ≈ 0,217 m, moment ≈ 17,3 N·m](img/tor-levier.svg)

## Le produit vectoriel

Pour $\vec{a}(a_x \,; a_y \,; a_z)$ et $\vec{b}(b_x \,; b_y \,; b_z)$ :

$$\vec{a} \wedge \vec{b} = \begin{pmatrix} a_y b_z - a_z b_y \\ a_z b_x - a_x b_z \\ a_x b_y - a_y b_x \end{pmatrix}$$

Le résultat est perpendiculaire à $\vec{a}$ et à $\vec{b}$. Il est nul si $\vec{a}$ et $\vec{b}$ sont colinéaires. Son sens suit la **règle de la main droite** : le pouce suit $\vec{a}$, l'index suit $\vec{b}$, et le majeur donne $\vec{a} \wedge \vec{b}$.

- $a_x$, $a_y$, $a_z$ : les coordonnées de $\vec{a}$ dans un repère orthonormé ;
- $b_x$, $b_y$, $b_z$ : les coordonnées de $\vec{b}$ ;
- $\wedge$ se lit « vectoriel ».

Par exemple, $(1 \,; 0 \,; 0) \wedge (0 \,; 1 \,; 0) = (0 \,; 0 \,; 1)$ : le premier axe et le deuxième donnent le troisième.

::: demonstration La direction et la norme du produit vectoriel

**Données.** Deux vecteurs $\vec{a}$ et $\vec{b}$ non nuls, qui font un angle $\alpha$ entre 0° et 180°. On note $\vec{c} = \vec{a} \wedge \vec{b}$.

**On cherche.** Que $\vec{c}$ est perpendiculaire à $\vec{a}$ et à $\vec{b}$, et la norme de $\vec{c}$.

**Raisonnement.** Démonstration directe : on calcule des [produits scalaires](produit-scalaire.md) avec les coordonnées.

:::: calcul La direction
- [3] On calcule le produit scalaire de $\vec{a}$ et de $\vec{c}$ :

  $$\vec{a} \cdot \vec{c} = a_x(a_y b_z - a_z b_y) + a_y(a_z b_x - a_x b_z) + a_z(a_x b_y - a_y b_x)$$

- [4] On développe : chaque terme apparaît une fois avec le signe plus et une fois avec le signe moins.

- [1] Il reste zéro, et le calcul est le même avec $\vec{b}$ :

  $$\vec{a} \cdot \vec{c} = 0 \qquad \vec{b} \cdot \vec{c} = 0$$

::::

Les deux produits scalaires sont nuls : $\vec{c}$ est perpendiculaire à $\vec{a}$ et à $\vec{b}$.

:::: calcul La norme
- [3] On développe les carrés des trois coordonnées de $\vec{c}$. On trouve la même somme en développant le membre de droite :

  $$\lVert \vec{c} \rVert^2 = \lVert \vec{a} \rVert^2 \, \lVert \vec{b} \rVert^2 - (\vec{a} \cdot \vec{b})^2$$

- [4] On remplace le produit scalaire par sa formule avec le cosinus :

  $$\lVert \vec{c} \rVert^2 = \lVert \vec{a} \rVert^2 \, \lVert \vec{b} \rVert^2 \, (1 - \cos^2\alpha)$$

- [1] Comme $1 - \cos^2\alpha = \sin^2\alpha$ et que le sinus est positif entre 0° et 180° :

  $$\lVert \vec{c} \rVert = \lVert \vec{a} \rVert \, \lVert \vec{b} \rVert \sin\alpha$$

::::

**Conclusion.** Le produit vectoriel est perpendiculaire aux deux vecteurs. Sa norme est nulle quand l'angle vaut 0° ou 180°, c'est-à-dire quand ils sont colinéaires.

**Source.** [Massachusetts Institute of Technology, *Static Equilibrium Force and Moment*, en anglais](https://web.mit.edu/1.105/emech2_04.pdf)

:::

**Ce que cela représente.**

- **Données.** Sur le dessin, $\vec{r} = (0{,}25 \,; 0 \,; 0)$ (le manche, selon $x$) et $\vec{F} = (0 \,; -80 \,; 0)$ (la force, selon $-y$).
- **Méthode.** Seule la troisième ligne du produit vectoriel est non nulle : $a_x b_y - a_y b_x = 0{,}25 \times (-80) - 0 = -20$.
- **Résultat.** $\vec{M} = (0 \,; 0 \,; -20)$ N·m.
- **Interprétation.** Le moment est vertical : c'est l'axe autour duquel l'écrou tourne.

![En perspective : le manche r selon x, la force F selon −y, et le moment r ∧ F = (0 ; 0 ; −20) porté par l'axe vertical de l'écrou, perpendiculaire aux deux](img/tor-vectoriel.svg)

## Le torseur et le changement de point

$$\mathcal{T} = \begin{Bmatrix} \vec{R} \\ \vec{M}(O) \end{Bmatrix}_O \qquad \vec{M}(P) = \vec{M}(O) + \vec{PO} \wedge \vec{R}$$

- $\mathcal{T}$ : le torseur, écrit au point $O$ ;
- $\vec{R}$ : la résultante, en newtons ;
- $\vec{PO}$ : le vecteur qui va du nouveau point $P$ à l'ancien point $O$.

Par exemple, un moment de 20 N·m en $O$ et une résultante nulle donnent 20 N·m en tout point. Une telle action s'appelle un **couple** : elle fait tourner sans pousser.

::: demonstration Changer de point

**Données.** Des forces $\vec{F}_i$ appliquées en des points $A_i$, de somme $\vec{R}$, et deux points $O$ et $P$.

**On cherche.** Le moment en $P$ à partir du moment en $O$.

**Raisonnement.** Démonstration directe : on passe par $O$ avec la [relation de Chasles](reperes-vecteurs.md).

:::: calcul Du point O au point P
- [3] On écrit le moment en $P$, puis on coupe chaque vecteur en deux :

  $$\vec{M}(P) = \sum_i \vec{PA_i} \wedge \vec{F}_i = \sum_i (\vec{PO} + \vec{OA_i}) \wedge \vec{F}_i$$

- [4] On développe ; le vecteur $\vec{PO}$ est le même dans tous les termes :

  $$\vec{M}(P) = \vec{PO} \wedge \sum_i \vec{F}_i + \sum_i \vec{OA_i} \wedge \vec{F}_i$$

- [1] La première somme est $\vec{R}$, la seconde est $\vec{M}(O)$ :

  $$\vec{M}(P) = \vec{M}(O) + \vec{PO} \wedge \vec{R}$$

::::

**Conclusion.** La résultante et le moment en un seul point suffisent pour trouver le moment partout.

**Source.** [Michaël Baudoin, *Modélisation des actions mécaniques*, université de Lille, partie « Théorème de transport du moment »](https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/michael_baudoin/C3MI.pdf)

:::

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

- $\sum$ : on additionne toutes les actions que l'extérieur exerce sur le solide ;
- $O$ : un point que l'on choisit, le même pour tous les moments ;
- $\vec{0}$ : le vecteur nul.

Par exemple, un livre de 8 N posé sur une table reçoit de la table 8 N vers le haut : la somme des forces est nulle.

Ce principe ne se démontre pas : c'est une loi de la physique, vérifiée par l'expérience. On peut en revanche démontrer que le choix du point est libre.

::: demonstration Un seul point suffit

**Données.** Un solide pour lequel $\sum \vec{R} = \vec{0}$ et $\sum \vec{M}(O) = \vec{0}$ en un point $O$. Soit $P$ un autre point.

**On cherche.** La somme des moments en $P$.

**Raisonnement.** Démonstration directe : on change de point avec la formule de la partie précédente.

:::: calcul La somme des moments en P
- [3] On applique le changement de point à la somme de toutes les actions :

  $$\sum \vec{M}(P) = \sum \vec{M}(O) + \vec{PO} \wedge \sum \vec{R}$$

- [4] Les deux sommes de droite sont nulles :

  $$\sum \vec{M}(P) = \vec{0} + \vec{PO} \wedge \vec{0}$$

- [1] Le produit vectoriel avec le vecteur nul est nul :

  $$\sum \vec{M}(P) = \vec{0}$$

::::

**Conclusion.** Si la somme des moments est nulle en un point, elle est nulle en tous. On choisit donc le point qui rend le calcul le plus court.

**Source.** [Michaël Baudoin, *Principe fondamental de la statique*, université de Lille, partie « Principe fondamental de la statique (PFS) »](https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/michael_baudoin/C4MI.pdf)

:::

**Ce que cela représente.**

- **Données.** Sur le dessin, une plaque de 0,8 m repose sur deux appuis et porte 900 N à 0,3 m de $A$.
- **Méthode.** On vérifie les deux équations du PFS en $A$ : $\sum F_z = 0$ et $\sum M(A) = 0$.
- **Résultat.** $562{,}5 + 337{,}5 = 900$ N ; en $A$, $0{,}3 \times 900 = 270$ N·m et $0{,}8 \times 337{,}5 = 270$ N·m.
- **Interprétation.** La charge fait tourner dans un sens, l'appui $B$ dans l'autre, avec le même moment.

![Une plaque sur deux appuis A et B distants de 0,8 m, une charge de 900 N à 0,3 m de A ; réactions 562,5 N en A et 337,5 N en B ; moments en A : 270 N·m dans chaque sens](img/tor-pfs.svg)

| Symbole | Signification | Exemple à l'atelier |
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

Les vecteurs de [seconde](reperes-vecteurs.md) représentent maintenant des forces :

- le [produit scalaire](produit-scalaire.md) sépare la part d'une force qui fait avancer de celle qui écarte ;
- l'[équation d'un plan](geometrie-espace.md) décrit les surfaces d'appui ;
- les [matrices](matrices-rotations.md) et le [changement de base](changement-de-base-complexes.md) écrivent un même torseur dans plusieurs repères.

Le produit vectoriel est le nouvel outil : il fabrique un vecteur perpendiculaire à deux autres, comme le vecteur normal d'un plan. Le PFS donne un système linéaire que l'[algèbre linéaire](algebre-lineaire.md) résout.

# Exemple travaillé

**Une plaque horizontale repose sur deux appuis, $A(0 \,; 0 \,; 0)$ et $B(0{,}8 \,; 0 \,; 0)$ (m), qui exercent des réactions verticales $R_A$ et $R_B$. Une charge $\vec{F} = (0 \,; 0 \,; -900)$ N s'applique en $C(0{,}3 \,; 0 \,; 0)$. Calculer les réactions.**

**Étape 1, la somme des forces (selon $z$).**

$$R_A + R_B - 900 = 0$$

**Étape 2, la somme des moments en $A$.** On choisit $A$ pour éliminer $R_A$ (son bras de levier est nul). Composante selon $y$ des moments, avec $M_y = r_z F_x - r_x F_z$ :

$$\text{charge : } -0{,}3 \times (-900) = 270 \qquad \text{appui } B : -0{,}8 \times R_B$$

La somme de ces deux moments est nulle :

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

> **Piège classique** : additionner des moments calculés en des points différents.
>
> - **Copie fautive.** « 200 N·m en $O$ et 150 N·m en $P$, donc 350 N·m. »
> - **Diagnostic.** Les deux nombres ne sont pas calculés au même point : leur somme ne veut rien dire.
> - **Correction.** On ramène d'abord les moments au même point avec $\vec{M}(P) = \vec{M}(O) + \vec{PO} \wedge \vec{R}$.

> **Piège n°2** : changer l'ordre d'un produit vectoriel.
>
> - **Copie fautive.** « $\vec{M}(O) = \vec{F} \wedge \vec{OA}$. »
> - **Diagnostic.** L'ordre change le signe : $\vec{a} \wedge \vec{b} = -\,\vec{b} \wedge \vec{a}$. La pièce tournerait dans l'autre sens.
> - **Correction.** Le vecteur position vient en premier, la force en second.

> **Piège n°3** : oublier une force dans l'équation des moments.
>
> - **Copie fautive.** « La charge est déjà dans la somme des forces, je ne la compte pas dans les moments. »
> - **Diagnostic.** Chaque action extérieure compte dans les deux équations.
> - **Correction.** On fait la liste des forces, puis on écrit pour chacune son bras de levier, même s'il est nul.

> **Piège n°4** : prendre la longueur du manche comme bras de levier quand la force est inclinée.
>
> - **Copie fautive.** « 80 N inclinés de 60° au bout de 0,25 m : $0{,}25 \times 80 = 20$ N·m. »
> - **Diagnostic.** Le bras de levier est la distance à la droite d'action, plus courte que le manche.
> - **Correction.** $0{,}25 \times 80 \times \sin 60° \approx 17{,}3$ N·m.

> **Piège n°5** : garder les longueurs en millimètres.
>
> - **Copie fautive.** « $250 \times 80 = 20\,000$ N·m. »
> - **Diagnostic.** 250 est en millimètres : le résultat est en N·mm.
> - **Correction.** On convertit d'abord : 250 mm font 0,25 m, donc 20 N·m.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Régler une clé dynamométrique

**Difficulté : 1/5**

Une vis doit être serrée à 40 N·m. L'opérateur tient la clé à 0,2 m de l'axe de la vis et pousse perpendiculairement au manche.

1. Quelle force doit-il exercer ?
2. Vérifier avec le produit vectoriel, pour $\vec{r} = (0{,}2 \,; 0 \,; 0)$ m et $\vec{F} = (0 \,; 200 \,; 0)$ N.
3. Avec une rallonge, il tient la clé à 0,3 m. Quelle force suffit alors ?

**Solution**

1. **Force.** $M = d \times F$, donc $F = 40 / 0{,}2 = 200$ N.
2. **Produit vectoriel.** $\vec{r} \wedge \vec{F} = (0 \,; 0 \,; 0{,}2 \times 200) = (0 \,; 0 \,; 40)$ N·m, porté par l'axe $z$ de la vis.
3. **Rallonge.** $F = 40 / 0{,}3 \approx 133{,}3$ N : un bras plus long demande moins d'effort.

::: demonstration

**Données.** Couple voulu 40 N·m ; bras de levier 0,2 m, puis 0,3 m ; force perpendiculaire au manche.

**On cherche.** La force nécessaire pour chaque bras, et la direction du moment.

**Raisonnement.** Démonstration directe : on applique $M = d \times F$, puis la formule du produit vectoriel.

**Étape 1.** La force est perpendiculaire au manche, donc le bras de levier est la longueur de la clé :

$$F = \frac{M}{d}$$

Avec 0,2 m : $F = 40 / 0{,}2 = 200$.

**Étape 2.** Avec $\vec{r} = (0{,}2 \,; 0 \,; 0)$ et $\vec{F} = (0 \,; 200 \,; 0)$, seules les composantes $r_x$ et $F_y$ sont non nulles. La troisième composante du produit vectoriel vaut $r_x F_y - r_y F_x = 0{,}2 \times 200 - 0 = 40$ ; les deux autres sont nulles.

**Étape 3.** Avec 0,3 m de bras : $F = 40 / 0{,}3 \approx 133{,}3$.

**Conclusion.** Il faut 200 N à 0,2 m, ou environ 133,3 N à 0,3 m. Le moment de 40 N·m est porté par l'axe de la vis.

:::

```python run
TORQUE = 40               # N·m
ARMS = (0.2, 0.3)         # m


def cross(u, v):
    """Cross product of two vectors of space."""
    return (
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    )


for arm in ARMS:
    print(f"bras {arm} m : F = {TORQUE / arm:.1f} N".replace(".", ","))
moment = cross((ARMS[0], 0, 0), (0, TORQUE / ARMS[0], 0))
print("r ∧ F =", " ; ".join(f"{c:g}" for c in moment), "N·m")
```

![Exercice 1 : clé dynamométrique vue de dessus, axe de la vis en O, manche de 0,2 m selon x ; force de 200 N perpendiculaire au manche, selon y, au point A(0,2 ; 0 ; 0) ; moment en O : 0,2 × 200 = 40 N·m, porté par l'axe z de la vis](img/tor-cle.svg)

**Sur le graphe.**

- **Bras de levier.** Le manche gris mesure 0,2 m, de l'axe $O$ au point d'appui $A$.
- **Force.** La flèche rouge de 200 N est perpendiculaire au manche.
- **Interprétation.** La flèche violette tourne autour de la vis : le moment est porté par l'axe $z$, qui sort de la feuille.

## Exercice 2 — Serrer ou plier : la direction du moment

**Difficulté : 2/5**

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

**On cherche.** Le moment en $O$ de chaque force.

**Raisonnement.** Démonstration directe : le produit vectoriel de $\vec{r}$ par chaque force donne son moment, contrôlé par la formule avec le sinus.

On écrit le produit vectoriel avec $r_y = r_z = 0$ ; il ne reste que deux composantes :

$$\vec{r} \wedge \vec{F} = (0 \,;\, -r_x F_z \,;\, r_x F_y)$$

Pour $\vec{F}_1$, $F_z = 0$ et $F_y = -80$ :

$$\vec{r} \wedge \vec{F}_1 = (0 \,; 0 \,; 0{,}25 \times (-80)) = (0 \,; 0 \,; -20)$$

Pour $\vec{F}_2$, $F_z = -80$ et $F_y = 0$ :

$$\vec{r} \wedge \vec{F}_2 = (0 \,; -0{,}25 \times (-80) \,; 0) = (0 \,; 20 \,; 0)$$

Pour $\vec{F}_3$, $F_z = 0$ et $F_y = -69{,}28$ :

$$\vec{r} \wedge \vec{F}_3 = (0 \,; 0 \,; 0{,}25 \times (-69{,}28)) = (0 \,; 0 \,; -17{,}32)$$

:::: calcul Contrôle avec l'angle
- [3] La norme du moment vaut $r\,F \sin\alpha$, avec $\alpha = 120°$.
- [4] On remplace par $0{,}25 \times 80 \times \sin 120°$, et $\sin 120° \approx 0{,}866$.
- [1] On retrouve environ 17,32 N·m.

::::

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
    print(f"{name} : r ∧ F = ({shown}) N·m".replace(".", ","))

check = WRENCH_LENGTH * FORCE_NORM * math.sin(math.radians(120))
print(f"contrôle : 0,25 × 80 × sin 120° ≈ {check:.2f} N·m".replace(".", ","))
```

![Le moment de serrage 0,25 × 80 × sin α en fonction de l'angle α entre la force et le manche, de 0° à 180° : maximum 20 N·m à 90°, ≈ 17,32 N·m à 60° et à 120°, nul à 0° et 180°](img/tor-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe.** Le moment de serrage suit une demi-arche de sinus.
- **Extrêmes.** Il vaut 20 N·m à angle droit du manche, et 0 quand on pousse dans l'axe du manche.
- **Interprétation.** À 120°, on garde $\sin 120° \approx 87$ % du maximum.

## Exercice 3 — Le moment tout le long d'une potence

**Difficulté : 3/5**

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

**Données.** $A(L \,; 0 \,; 0)$ avec $L = 0{,}4$ m ; $\vec{R} = (0 \,; -Q \,; 0)$ avec $Q = 500$ N ; $P(x \,; 0 \,; 0)$.

**On cherche.** Le moment en $O$, puis en $P$.

**Raisonnement.** Démonstration directe : on applique la formule $\vec{M}(P) = \vec{M}(O) + \vec{PO} \wedge \vec{R}$.

:::: calcul Du point O au point P
- [3] On calcule le moment en $O$ ; seule la composante selon $z$ n'est pas nulle :

  $$M_z(O) = -L\,Q$$

- [4] Du nouveau point vers l'ancien, $\vec{PO} = (-x \,; 0 \,; 0)$. Son produit vectoriel avec $\vec{R}$ a pour composante selon $z$ :

  $$(\vec{PO} \wedge \vec{R})_z = (-x) \times (-Q) = Q\,x$$

- [1] On additionne :

  $$M_z(P) = -L\,Q + Q\,x$$

::::

On remplace par les nombres, puis on prend $x = 0{,}1$ :

$$M_z(P) = -200 + 500\,x = -200 + 500 \times 0{,}1 = -150$$

**Conclusion.** $M_z(O) = -200$ N·m et $M_z(P) = -200 + 500\,x$, soit $-150$ N·m en $x = 0{,}1$ ; le maximum est à l'encastrement.

:::

```python run
LOAD_Y = -500  # N, component R_y of the load
TIP_X = 0.4  # m, abscissa of the tip A

moment_at_o = TIP_X * LOAD_Y  # M_z(O) = x_A × R_y
for x in (0, 0.1, 0.2, 0.4):
    transport = (-x) * LOAD_Y  # (PO ∧ R)_z with PO = (-x ; 0 ; 0)
    moment_at_p = moment_at_o + transport
    print(f"x = {x:.1f} m : M_z = {moment_at_p:.0f} N·m".replace(".", ","))
```

![Le moment M_z(x) = −200 + 500 x le long de la potence, de x = 0 à 0,4 m : −200 N·m à l'encastrement, −150 N·m en x = 0,1, nul au bout](img/tor-graphe-ex2.svg)

**Sur le graphe.**

- **Droite.** Le moment varie en ligne droite : la formule de transport ajoute $500\,x$.
- **Lectures.** $-200$ N·m à l'encastrement, $-150$ N·m à 0,1 m, 0 au point d'application de la charge.
- **Interprétation.** Au bout, le bras de levier est nul ; à l'encastrement, il est maximal.

## Exercice 4 — Ce qui tourne et ce qui plie sur un volant

**Difficulté : 3/5**

Un volant de bridage tourne autour de l'axe $z$, qui passe par son centre $O$. L'opérateur tire sur la poignée, au point $A(0{,}3 \,; 0{,}2 \,; 0)$ m, avec la force $\vec{F} = (100 \,; -50 \,; 200)$ N, un peu de travers.

1. Calculer le moment $\vec{M}(O) = \vec{OA} \wedge \vec{F}$.
2. Quelle composante fait tourner le volant ? Que font les deux autres ?
3. Calculer la norme du moment.
4. Calculer le moment au point $P(0 \,; 0 \,; 0{,}1)$ de l'axe. Que remarque-t-on sur la composante $z$ ?

**Solution**

1. **Moment.** $\vec{M}(O) = (0{,}2 \times 200 - 0 \,;\, 0 - 0{,}3 \times 200 \,;\, 0{,}3 \times (-50) - 0{,}2 \times 100) = (40 \,; -60 \,; -35)$ N·m.
2. **Rôle des composantes.** $M_z = -35$ N·m fait tourner le volant autour de son axe. $M_x$ et $M_y$ tendent à plier l'axe. Les paliers, c'est-à-dire les supports de l'axe, doivent y résister.
3. **Norme.** $\lVert \vec{M}(O) \rVert = \sqrt{1\,600 + 3\,600 + 1\,225} = \sqrt{6\,425} \approx 80{,}2$ N·m.
4. **Transport.** $\vec{M}(P) = \vec{M}(O) + \vec{PO} \wedge \vec{F} = (35 \,; -70 \,; -35)$ N·m : la composante $z$ n'a pas changé.

::: demonstration

**Données.** $\vec{OA} = (0{,}3 \,; 0{,}2 \,; 0)$ m ; $\vec{F} = (100 \,; -50 \,; 200)$ N ; $P(0 \,; 0 \,; 0{,}1)$.

**On cherche.** $\vec{M}(O)$, sa norme, puis $\vec{M}(P)$.

**Raisonnement.** Démonstration directe : formule du produit vectoriel en coordonnées, puis formule de transport du moment.

**Étape 1.** Avec $A(x_A \,; y_A \,; z_A)$, le produit vectoriel s'écrit :

$$\vec{M}(O) = (y_A F_z - z_A F_y \,;\, z_A F_x - x_A F_z \,;\, x_A F_y - y_A F_x)$$

:::: calcul Produit vectoriel OA ∧ F
- [3] Première composante : $y_A F_z - z_A F_y = 0{,}2 \times 200 - 0 \times (-50) = 40$.
- [4] Deuxième : $z_A F_x - x_A F_z = 0 \times 100 - 0{,}3 \times 200 = -60$ ; troisième : $x_A F_y - y_A F_x = 0{,}3 \times (-50) - 0{,}2 \times 100 = -35$.
- [1] Le moment en $O$ vaut donc :

  $$\vec{M}(O) = (40 \,; -60 \,; -35) \text{ N·m}$$

::::

**Étape 2.** La norme est la racine de la somme des carrés : $\sqrt{40^2 + 60^2 + 35^2} = \sqrt{6\,425} \approx 80{,}2$.

**Étape 3.** Avec $\vec{PO} = (0 \,; 0 \,; -0{,}1)$, on calcule $\vec{PO} \wedge \vec{F} = (0 - (-0{,}1) \times (-50) \,;\, -0{,}1 \times 100 - 0 \,;\, 0) = (-5 \,; -10 \,; 0)$, puis on l'ajoute à $\vec{M}(O)$ : $(35 \,; -70 \,; -35)$.

**Conclusion.** Seuls 35 N·m sur les 80,2 N·m servent à tourner le volant ; cette composante selon l'axe est la même en tout point de l'axe.

:::

```python run
from math import sqrt

HANDLE = (0.3, 0.2, 0.0)      # m, point A
FORCE = (100, -50, 200)       # N
AXIS_POINT = (0.0, 0.0, 0.1)  # m, point P


def cross(u, v):
    """Cross product of two vectors of space."""
    return (
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    )


def shown(v):
    """Vector components with a French decimal comma."""
    return " ; ".join(f"{round(c, 6) + 0.0:g}".replace(".", ",") for c in v)


moment_o = cross(HANDLE, FORCE)
norm = sqrt(sum(c * c for c in moment_o))
print(f"M(O) = ({shown(moment_o)}) N·m")
print(f"norme : {norm:.1f} N·m".replace(".", ","))
p_to_o = tuple(-c for c in AXIS_POINT)
moment_p = tuple(m + t for m, t in zip(moment_o, cross(p_to_o, FORCE)))
print(f"M(P) = ({shown(moment_p)}) N·m")
```

![Exercice 4 : composantes du moment en O de la force F = (100 ; −50 ; 200) N appliquée en A(0,3 ; 0,2 ; 0) m : Mx = 40 N·m, My = −60 N·m, Mz = −35 N·m ; seul Mz fait tourner l'axe z du volant, Mx et My chargent les paliers ; norme ≈ 80,2 N·m](img/tor-manivelle.svg)

**Sur le graphe.**

- **Barres grises.** $M_x$ et $M_y$ sont les plus grandes : la force tirée de travers plie surtout l'axe.
- **Barre violette.** $M_z = -35$ N·m est la seule part utile au serrage.
- **Interprétation.** Pour bien serrer, il faut tirer dans le plan du volant, perpendiculairement à la poignée : $M_x$ et $M_y$ disparaissent alors.

## Exercice 5 — La potence à tirant

**Difficulté : 4/5**

Une potence murale a une poutre horizontale $OB$ de 1 m. Elle peut tourner autour de $O$, sur le mur. Une barre inclinée $BC$, le **tirant**, la retient ; elle est accrochée au mur en $C(0 \,; 0{,}75)$ m. Une charge de 600 N pend en $B(1 \,; 0)$.

On néglige le poids de la poutre et du tirant ; le tirant ne transmet qu'une traction $T$ dirigée de $B$ vers $C$.

1. Calculer le vecteur unitaire de $B$ vers $C$.
2. Écrire l'équation des moments en $O$ et en déduire $T$.
3. Écrire l'équation des forces et en déduire la réaction $(X \,; Y)$ de l'articulation en $O$.
4. Le tirant supporte au plus 1 200 N. Est-il bien choisi ?

**Solution**

1. **Direction.** $\vec{BC} = (-1 \,; 0{,}75)$, de longueur $\sqrt{1 + 0{,}562\,5} = 1{,}25$ m ; le vecteur unitaire vaut $(-0{,}8 \,; 0{,}6)$.
2. **Moments en $O$.** $1 \times 0{,}6\,T - 1 \times 600 = 0$, donc $T = 1\,000$ N.
3. **Forces.** $X - 0{,}8\,T = 0$ et $Y + 0{,}6\,T - 600 = 0$ : $X = 800$ N et $Y = 0$. L'articulation pousse seulement à l'horizontale.
4. **Tirant.** 1 000 N pour 1 200 N au plus : il convient, avec un coefficient de sécurité de 1,2.

::: demonstration

**Données.** $O(0 \,; 0)$, $B(1 \,; 0)$, $C(0 \,; 0{,}75)$ en m ; charge $(0 \,; -600)$ N en $B$ ; tension $T$ selon $\vec{BC}$.

**On cherche.** $T$, puis la réaction $(X \,; Y)$ en $O$.

**Raisonnement.** Démonstration directe : principe fondamental de la statique, moments écrits au point $O$ pour éliminer la réaction inconnue de l'articulation.

**Étape 1.** On divise $\vec{BC}$ par sa longueur : $\sqrt{(-1)^2 + 0{,}75^2} = 1{,}25$, d'où $\vec{u} = (-0{,}8 \,; 0{,}6)$ et la force du tirant $T\,\vec{u}$.

**Étape 2.** Dans le plan, le moment en $O$ d'une force $(F_x \,; F_y)$ appliquée en $(x \,; y)$ est :

$$M(O) = x\,F_y - y\,F_x$$

Pour le tirant : $1 \times 0{,}6\,T - 0$ ; pour la charge : $1 \times (-600) - 0$. La réaction en $O$ a un moment nul en $O$. La somme est nulle :

$$0{,}6\,T - 600 = 0$$

On en déduit $T = 600 / 0{,}6 = 1\,000$.

**Étape 3.** La somme des forces est nulle : selon $x$, $X - 0{,}8 \times 1\,000 = 0$, donc $X = 800$ ; selon $y$, $Y + 0{,}6 \times 1\,000 - 600 = 0$, donc $Y = 0$.

**Conclusion.** Le tirant tire avec 1 000 N et l'articulation pousse la poutre vers l'extérieur avec 800 N ; le tirant de 1 200 N convient.

:::

```python run
from math import hypot

HINGE = (0.0, 0.0)      # m, O
TIP = (1.0, 0.0)        # m, B
ANCHOR = (0.0, 0.75)    # m, C
LOAD = (0.0, -600.0)    # N, at B
TIE_RATING = 1200       # N

dx, dy = ANCHOR[0] - TIP[0], ANCHOR[1] - TIP[1]
length = hypot(dx, dy)
unit = (dx / length, dy / length)
lever = TIP[0] - HINGE[0]
tension = -(lever * LOAD[1]) / (lever * unit[1])
reaction = (-(tension * unit[0] + LOAD[0]), -(tension * unit[1] + LOAD[1]))
print(f"u = ({unit[0]:g} ; {unit[1]:g})".replace(".", ","))
print(f"T = {tension:g} N")
print(f"réaction en O : ({reaction[0]:g} ; {reaction[1] + 0.0:g}) N")
print("tirant :", "convient" if tension <= TIE_RATING else "trop faible")
```

![Exercice 5 : potence murale, poutre OB de 1 m articulée en O sur le mur, tirant BC vers C(0 ; 0,75) m ; charge 600 N en B ; le PFS donne la tension du tirant T = 1 000 N (direction (−0,8 ; 0,6)) et la réaction de l'articulation en O : (800 ; 0) N, horizontale](img/tor-potence-tirant.svg)

**Sur le graphe.**

- **Forces en B.** La charge rouge tire vers le bas, le tirant orange tire vers le mur et vers le haut.
- **Réaction en O.** La flèche verte est horizontale : la poutre est seulement comprimée contre le mur.
- **Interprétation.** Le tirant porte bien plus que la charge, 1 000 N pour 600 N, à cause de son inclinaison.

## Exercice 6 — Bridage d'une pièce en usinage

**Difficulté : 4/5**

Une **bride** est une pièce qui serre l'objet à usiner sur la table de la machine. Ici, l'objet mesure 200 mm de long et 100 mm de haut. Il repose sur la table (plan $z = 0$), entre $x = 0$ et $x = 0{,}2$ m. Une butée basse, haute de quelques millimètres, l'empêche de glisser en $x = 0{,}2$ m.

L'outil exerce $\vec{F}_u = (600 \,; 0 \,; -200)$ N au point $C(0{,}15 \,; 0 \,; 0{,}10)$ m. La bride appuie vers le bas, avec une force $S$, en $A(0{,}02 \,; 0 \,; 0{,}10)$ m. On néglige le poids de la pièce.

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

**On cherche.** La plus petite force $S$ qui empêche la pièce de basculer.

**Raisonnement.** Démonstration directe : on calcule les moments en $E$, puis on écrit que la bride retient au moins autant que la coupe fait basculer.

La composante selon $y$ du moment en $E$ d'une force est :

$$M_y = r_z F_x - r_x F_z$$

On note $M_c$ ce moment pour la coupe et $b$ la distance de $E$ à la droite d'action de la bride. Le moment de la bride vaut $-b\,S$.

:::: calcul La condition de non-basculement
- [3] La pièce ne bascule pas si la somme ne la fait pas tourner vers la butée :

  $$M_c - b\,S \leq 0$$

- [4] On ajoute $b\,S$ des deux côtés : $M_c \leq b\,S$.

- [1] On divise par $b$, qui est positif :

  $$S \geq \frac{M_c}{b}$$

::::

**La coupe.** De $E$ à $C$, le vecteur est $\vec{EC} = (-0{,}05 \,; 0 \,; 0{,}10)$ :

$$M_c = 0{,}10 \times 600 - (-0{,}05) \times (-200) = 60 - 10 = 50$$

**La bride en $x = 0{,}02$.** La distance vaut $b = 0{,}2 - 0{,}02 = 0{,}18$ m :

$$S \geq \frac{50}{0{,}18} \approx 278$$

**La bride en $x = 0{,}19$.** La distance devient $b = 0{,}2 - 0{,}19 = 0{,}01$ m :

$$S \geq \frac{50}{0{,}01} = 5\,000$$

**Conclusion.** La coupe fait basculer la pièce avec 50 N·m. Une bride en $x = 0{,}02$ doit appuyer avec au moins 278 N environ, et on la règle à 556 N. En $x = 0{,}19$, il faut au moins 5 000 N, soit 10 000 N avec la sécurité.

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
    position = f"{clamp_x:.2f}".replace(".", ",")
    print(f"bride en x = {position} m : S mini ≈ {minimum:.0f} N, "
          f"à régler à ≈ {setting:.0f} N")
```

![L'effort de bridage minimal S = 50 / (0,2 − x) en fonction de la position x de la bride, de 0 à 0,19 m : ≈ 278 N en x = 0,02, 500 N en x = 0,1, 5 000 N en x = 0,19 ; la courbe s'envole près de l'arête](img/tor-graphe-ex3.svg)

**Sur le graphe.**

- **Hyperbole.** L'effort minimal $S = 50 / (0{,}2 - x)$ reste modéré loin de l'arête : ≈ 278 N à 2 cm du bord gauche, 500 N au milieu.
- **Près de $E$.** Il s'envole : 5 000 N à 1 cm de l'arête.
- **Interprétation.** Le bras de levier, pas le serrage, fait l'efficacité d'une bride.

**Décision : on place la bride loin de l'arête, en $x = 0{,}02$ m, et on la règle à environ 556 N.**

## Exercice 7 — Choisir la place d'une roue dentée sur un arbre (exercice pivot : transmission)

**Difficulté : 5/5**

Un **arbre** est une barre ronde qui transmet une rotation. Celui-ci, d'axe $x$, tourne dans deux supports appelés **paliers**, $A(0 \,; 0 \,; 0)$ et $B(0{,}2 \,; 0 \,; 0)$, en m. Une roue dentée de rayon 0,05 m, placée en $x = 0{,}05$ m, transmet un couple de 60 N·m.

Une autre roue appuie sur une dent, au point $D(0{,}05 \,; 0{,}05 \,; 0)$. Cette force a deux parties :

- $F_t$, selon $+z$, qui fait tourner la roue ;
- $F_r$, selon $-y$, qui la pousse vers l'axe.

La force totale fait un angle de 20° avec $F_t$ : c'est l'**angle de pression**. Les paliers retiennent l'arbre seulement selon $y$ et $z$. Le palier $A$ contient un roulement qui supporte au plus 900 N.

![Exercice 7, l'arbre de transmission (schéma, cotes en m) : paliers A en x = 0 et B en x = 0,2 m, roue dentée de rayon 0,05 m en x = 0,05 m ; sur la dent, effort tangentiel Ft = 1 200 N (vers le lecteur) et effort radial Fr = Ft × tan 20° ≈ 436,8 N (vers le bas) ; le roulement A admet 900 N](img/tor-arbre.svg)

**Rappel.** Dans un [triangle rectangle](../fil-3-trigonometrie/trigonometrie-triangle.md), $\tan \alpha$ vaut côté opposé divisé par côté adjacent : sur la dent, $F_r = F_t \tan 20°$. La longueur de l'hypoténuse se calcule par [Pythagore](pythagore-controle-equerre.md) : c'est ainsi qu'on obtient la charge totale d'un palier à partir de ses deux composantes.

1. Calculer $F_t$ à partir du couple, puis $F_r$.
2. Écrire le moment en $A$ de l'effort sur la dent, $\vec{AD} \wedge \vec{F}$, avec $\vec{F} = (0 \,; -F_r \,; F_t)$.
3. Écrire les moments en $A$ selon $y$ et selon $z$ ; en déduire la réaction en $B$, puis celle en $A$.
4. Le roulement $A$ tient-il ? Que propose-t-on ?

**Solution**

1. **Efforts sur la dent.** $F_t = 60 / 0{,}05 = 1\,200$ N et $F_r = 1\,200 \times \tan 20° \approx 436{,}8$ N.
2. **Moment de la dent.** $\vec{AD} \wedge \vec{F} = (0{,}05 \times 1\,200 \,;\, -0{,}05 \times 1\,200 \,;\, -0{,}05 \times 436{,}8) \approx (60 \,; -60 \,; -21{,}84)$ N·m. La composante selon $x$, 60 N·m, est le couple transmis.
3. **Réactions.** En $B$ : $B_z = -300$ N et $B_y \approx 109{,}2$ N, soit $\approx 319{,}3$ N. En $A$ : $A_z = -900$ N et $A_y \approx 327{,}6$ N, soit $\approx 957{,}8$ N.
4. **Choix.** 957,8 N dépassent la limite de 900 N : le roulement $A$ ne tient pas. Avec la roue au milieu de l'arbre, chaque palier porterait $\approx 638{,}5$ N.

::: demonstration

**Données.** Couple 60 N·m ; rayon 0,05 m ; angle de pression 20° ; $A(0 \,; 0 \,; 0)$, $B(0{,}2 \,; 0 \,; 0)$, $D(0{,}05 \,; 0{,}05 \,; 0)$ ; roulement $A$ limité à 900 N.

**On cherche.** Les efforts sur la dent, puis les réactions radiales des paliers et leurs normes.

**Raisonnement.** Démonstration directe : trigonométrie dans le triangle des efforts sur la dent, principe fondamental de la statique avec les moments écrits en $A$, puis Pythagore pour la charge totale.

On note $C$ le couple, $r$ le rayon, $a$ l'abscisse de la roue et $\ell$ la distance entre les paliers.

**Étape 1, la dent.** Le couple est $F_t$ multiplié par le rayon, et le triangle rectangle des forces donne $F_r$ :

$$F_t = \frac{C}{r} \qquad F_r = F_t \tan 20°$$

On trouve $F_t = 60 / 0{,}05 = 1\,200$ et $F_r \approx 1\,200 \times 0{,}364 \approx 436{,}8$.

**Étape 2, le moment de la dent en A.** Avec $\vec{AD} = (0{,}05 \,; 0{,}05 \,; 0)$ et $\vec{F} = (0 \,; -436{,}8 \,; 1\,200)$ :

$$\vec{AD} \wedge \vec{F} = (0{,}05 \times 1\,200 - 0 \,;\, 0 - 0{,}05 \times 1\,200 \,;\, 0{,}05 \times (-436{,}8) - 0) = (60 \,; -60 \,; -21{,}84)$$

**Étape 3, les réactions.**

:::: calcul Moments en A, puis forces
- [3] Le moment en $A$ de la réaction $(0 \,; B_y \,; B_z)$ en $B$ vaut $(0 \,; -0{,}2\,B_z \,; 0{,}2\,B_y)$ ; la réaction en $A$ a un moment nul en $A$.
- [4] Selon $y$ : $-0{,}2\,B_z - 60 = 0$, donc $B_z = -300$. Selon $z$ : $0{,}2\,B_y - 21{,}84 = 0$, donc $B_y = 109{,}2$. Selon $x$, les 60 N·m sont équilibrés par le couple du moteur.
- [4] Somme des forces : $A_y = 436{,}8 - 109{,}2 = 327{,}6$ et $A_z = -1\,200 + 300 = -900$.
- [1] Par Pythagore, les charges radiales valent :

  $$R_A = \sqrt{327{,}6^2 + 900^2} \approx 957{,}8 \text{ N} \qquad R_B = \sqrt{109{,}2^2 + 300^2} \approx 319{,}3 \text{ N}$$

::::

**Étape 4, la roue au milieu.** En $x = 0{,}1$ m, les bras de levier sont égaux : chaque palier reprend la moitié de l'effort sur la dent, $\sqrt{1\,200^2 + 436{,}8^2} / 2 \approx 638{,}5$ N.

**Conclusion.** Avec la roue en $x = 0{,}05$ m, le palier $A$ reçoit environ 957,8 N, plus que la limite de 900 N. Au milieu de l'arbre, chaque palier ne reçoit plus que 638,5 N environ.

:::

```python run
from math import hypot, radians, tan

TORQUE = 60.0          # N·m
RADIUS = 0.05          # m
PRESSURE_ANGLE = 20    # degrees
SPAN = 0.2             # m, from A to B
BEARING_LIMIT = 900    # N, bearing A


def bearing_loads(gear_x):
    """Radial loads on A and B for a gear at abscissa gear_x."""
    tangential = TORQUE / RADIUS
    radial = tangential * tan(radians(PRESSURE_ANGLE))
    b_y, b_z = radial * gear_x / SPAN, -tangential * gear_x / SPAN
    a_y, a_z = radial - b_y, -tangential - b_z
    return hypot(a_y, a_z), hypot(b_y, b_z), tangential, radial


load_a, load_b, ft, fr = bearing_loads(0.05)
print(f"Ft = {ft:.0f} N ; Fr = {fr:.1f} N".replace(".", ","))
loads = f"RA = {load_a:.1f} N, RB = {load_b:.1f} N".replace(".", ",")
print("roue en x = 0,05 :", loads)
print("roulement A :", "tient" if load_a <= BEARING_LIMIT else "trop chargé")
middle_a, middle_b, _, _ = bearing_loads(SPAN / 2)
print(f"roue au milieu : RA = RB = {middle_a:.1f} N".replace(".", ","))
```

![Exercice 7, résultats : charge radiale sur chaque palier selon la position a de la roue entre A (a = 0) et B (a = 0,2 m) ; RA = 1 277 × (1 − a / 0,2) et RB = 1 277 × a / 0,2 ; en a = 0,05 m, RA ≈ 957,8 N dépasse les 900 N du roulement A (RB ≈ 319,3 N) ; roue au milieu, a = 0,1 m : 638,5 N sur chaque palier](img/tor-arbre-graphe.svg)

**Sur le graphe.**

- **Deux droites.** Quand la roue glisse de $A$ vers $B$, la charge de $A$ (bleue) baisse et celle de $B$ (verte) monte ; leur somme reste $\approx 1\,277$ N.
- **Limite.** À $a = 0{,}05$ m, le point bleu est au-dessus de la ligne rouge des 900 N.
- **Interprétation.** Les deux charges se croisent au milieu, à 638,5 N : c'est la place qui ménage le mieux les deux paliers.

**Décision : on place la roue au milieu de l'arbre. Si la place manque, on choisit en A un roulement qui supporte au moins 1 000 N.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. On pousse avec 50 N, à angle droit, au bout d'une clé de 0,3 m. Quel est le moment ?
2. Une force est dirigée exactement vers l'axe de la vis. Fait-elle tourner la vis ?
3. Calculez $(2 \,; 0 \,; 0) \wedge (0 \,; 3 \,; 0)$.
4. Une planche légère de 2 m repose sur ses deux bouts et porte 100 N au milieu. Que porte chaque appui ?
5. Cette question vient du cours d'algèbre linéaire. Le système $\boldsymbol{R_A + R_B = 100}$ et $\boldsymbol{2R_B = 60}$ a-t-il une seule solution ? Laquelle ?

**Solution**

1. **15 N·m.** On multiplie 0,3 par 50. À revoir : [Le moment d'une force](#le-moment-d-une-force).
2. **Non.** Son bras de levier est nul. À revoir : [Le moment d'une force](#le-moment-d-une-force).
3. **(0 ; 0 ; 6).** Seule la troisième ligne n'est pas nulle. À revoir : [Le produit vectoriel](#le-produit-vectoriel).
4. **50 N.** La charge est à la même distance des deux appuis. À revoir : [Le principe fondamental de la statique (PFS)](#le-principe-fondamental-de-la-statique-pfs).
5. **Oui : 70 N et 30 N.** Le déterminant vaut 2, il n'est pas nul. À revoir : [Algèbre linéaire](algebre-lineaire.md).

## L'essentiel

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
- À quoi cela sert : régler un serrage, choisir un appui ou un roulement, placer une bride.
- Image mentale : la clé, plus efficace quand on la tient loin et à angle droit.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer un moment de force | $\vec{OA} \wedge \vec{F}$, ou $d \times F$ | Les formules, Exercice 1 |
| Savoir si une force serre ou plie | direction de $\vec{r} \wedge \vec{F}$ | Exercice 2 |
| Déplacer le point de calcul | $\vec{M}(P) = \vec{M}(O) + \vec{PO} \wedge \vec{R}$ | Exercice 3 |
| Calculer des réactions d'appuis | PFS : forces, puis moments en un appui | Exemple travaillé, Exercice 5 |
| Séparer ce qui tourne et ce qui plie | composante du moment selon l'axe | Exercice 4 |
| Charger les paliers d'un arbre | moments en un palier selon $y$ et $z$, puis Pythagore | Exercice 7 |
| Trouver où une poutre est la plus chargée | moment le long de la poutre | Exercice 3 |
| Dimensionner un bridage | moment autour de l'arête de basculement | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Michaël Baudoin, *Modélisation des actions mécaniques*, université de Lille](https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/michael_baudoin/C3MI.pdf) : torseur et changement de point.
- [Michaël Baudoin, *Principe fondamental de la statique*, université de Lille](https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/michael_baudoin/C4MI.pdf) : équilibre d'un solide.
- [Massachusetts Institute of Technology, *Static Equilibrium Force and Moment*, en anglais](https://web.mit.edu/1.105/emech2_04.pdf) : moment d'une force et produit vectoriel.

## Vidéos et liens

- [Vidéo — Les Bons Profs : actions mécaniques, les moments](https://www.youtube.com/watch?v=f0WzJbTiu54)
- [Vidéo — Les Bons Profs : principe fondamental de la statique](https://www.youtube.com/watch?v=W61npS8ZiQE)
- [Vidéo — Frederic Bruyere : déplacer un torseur avec le produit vectoriel](https://www.youtube.com/watch?v=FRR0KF2ImYY)
- [YouTube — torseurs et statique du solide](https://www.youtube.com/results?search_query=torseur+statique+du+solide+cours)
- [YouTube — principe fondamental de la statique](https://www.youtube.com/results?search_query=principe+fondamental+de+la+statique+torseurs)
- [YouTube — produit vectoriel et moment d'une force](https://www.youtube.com/results?search_query=produit+vectoriel+moment+d%27une+force)
- [Revise ton BUT — GMP](https://revisetonbut.fr/gmp)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
