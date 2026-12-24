---
id: Timmy-MAT-GEO-GESP-001
titre: Géométrie dans l'espace : vecteurs normaux et équations de plans
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, espace, plan, vecteur normal, équation de plan, distance, 3D]
metiers: [Outillage, Conception mécanique et calcul, Méthodes]
ordre: 5
resume: Dans l'espace, chaque point a trois coordonnées (x ; y ; z). Un plan se décrit avec un point et une flèche perpendiculaire, le vecteur normal. Son équation permet de savoir si un point est sur une face, à quelle distance il se trouve, et comment une force appuie sur cette face.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Vient de** : [produit scalaire](produit-scalaire.md) · [repères et vecteurs](reperes-vecteurs.md) · [Pythagore](pythagore-controle-equerre.md) · **Sert à** : [matrices et rotations](matrices-rotations.md), [changement de base](changement-de-base-complexes.md), [torseurs et statique](torseurs-statique.md), [algèbre linéaire](algebre-lineaire.md)

> **Programme officiel** · Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · géométrie dans l'espace : vecteurs, droites et plans ; produit scalaire dans l'espace et orthogonalité ; vecteur normal à un plan, équation cartésienne d'un plan, projeté orthogonal d'un point sur un plan et distance

**À la fin de ce cours, vous saurez :**

- calculer une longueur et un milieu dans l'espace (exercice 1) ;
- écrire l'équation d'un plan (exercices 2 et 3) ;
- trouver où une droite traverse un plan (exercices 4 et 7) ;
- calculer la distance d'un point à un plan (exercices 2 et 5) ;
- partager une force entre ce qui appuie et ce qui glisse (exercice 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une troisième coordonnée

Sur un plan d'étage, deux nombres suffisent pour situer une lampe : la distance à un mur, puis à l'autre. Pour l'accrocher, il en faut un troisième : la hauteur.

<!-- zone-niveau troisieme-cote : Seconde → Terminale -->
::: niveau Seconde
Dans un repère du plan, un point a **deux** coordonnées $(x \,; y)$. Une fraiseuse trois axes déplace aussi son outil vers le haut ou le bas, selon l'axe Z : chaque position a donc **trois** coordonnées $(x \,; y \,; z)$. Ce repère de l'espace est étudié en Terminale.

La règle « arrivée moins départ » reste la même, avec une coordonnée de plus. Pour $A(1 \,; 0 \,; 3)$ et $B(3 \,; 0 \,; 2)$ :

$$\vec{AB}\,(3 - 1 \,; 0 - 0 \,; 2 - 3) = (2 \,; 0 \,; -1)$$

:::

::: niveau Première
Une fraiseuse trois axes déplace son outil en X, en Y, et monte ou descend en Z. Chaque position est repérée par **trois** nombres $(x \,; y \,; z)$ : c'est le repère de l'espace, vu en Terminale.

Les règles du plan continuent de marcher. Un vecteur a trois coordonnées (arrivée moins départ). Le produit scalaire $x\,x' + y\,y'$ de Première gagne un troisième terme $z\,z'$. Pour $\vec{n}(2 \,; -1 \,; 1)$ et $\vec{AB}(2 \,; 0 \,; -1)$ :

$$\vec{n} \cdot \vec{AB} = 2 \times 2 + (-1) \times 0 + 1 \times (-1) = 3$$

:::

::: niveau Terminale
Une fraiseuse trois axes déplace son outil en X, en Y, et monte ou descend en Z. Chaque position est donc repérée par **trois** nombres $(x \,; y \,; z)$.

Les règles du plan continuent de marcher. Un vecteur a trois coordonnées (arrivée moins départ), et on additionne les coordonnées de même rang. Le produit scalaire gagne un troisième terme : $x\,x' + y\,y' + z\,z'$.
:::

::: facile
Une machine déplace son outil sur 3 axes : X, Y et Z.
Chaque point a 3 coordonnées.
Les règles du plan marchent encore.
On ajoute seulement la 3e coordonnée.
:::

## La distance : Pythagore deux fois

<!-- zone-niveau pythagore-deux-fois : Seconde → Terminale -->
::: niveau Seconde
Une boîte mesure 3 sur 4 au fond et 12 de haut. Pour aller d'un coin au coin opposé, on applique d'abord Pythagore sur le fond :

$$\sqrt{3^2 + 4^2} = \sqrt{25} = 5$$

Puis on applique encore Pythagore avec la hauteur :

$$\sqrt{5^2 + 12^2} = \sqrt{169} = 13$$

La formule de distance du plan, à deux carrés, devient en Terminale une formule à trois carrés : $\sqrt{3^2 + 4^2 + 12^2} = 13$.
:::

::: niveau Première
Pour aller d'un coin d'une boîte de 3 × 4 × 12 au coin opposé, on fait Pythagore sur le fond, $\sqrt{3^2 + 4^2} = 5$, puis Pythagore avec la hauteur, $\sqrt{5^2 + 12^2} = 13$.

En Première, $\lVert \vec{u} \rVert^2 = \vec{u} \cdot \vec{u} = x^2 + y^2$. En Terminale, la même égalité gagne un terme : $\lVert \vec{u} \rVert^2 = x^2 + y^2 + z^2$, d'où $\sqrt{3^2 + 4^2 + 12^2} = 13$.
:::

::: niveau Terminale
Pour aller d'un coin d'une boîte au coin opposé, on fait d'abord Pythagore sur le fond (longueur et largeur), puis encore Pythagore avec la hauteur. Les deux étapes se résument en une formule à trois carrés.
:::

::: facile
On cherche la distance entre 2 coins opposés d'une boîte.
On utilise Pythagore sur le fond.
On utilise encore Pythagore avec la hauteur.
On obtient une formule avec 3 carrés.
:::

## Un plan : un point et une flèche perpendiculaire

<!-- zone-niveau plan-point-normal : Seconde → Terminale -->
::: niveau Seconde
Dans le plan, une droite est décrite par un point et un vecteur directeur ; elle a une équation $a\,x + b\,y + c = 0$.

Dans l'espace (vu en Terminale), une face plate d'une pièce est un **plan**. On le décrit par un point $A$ du plan et une flèche $\vec{n}$ perpendiculaire au plan, le **vecteur normal**. Un point $M$ est dans le plan quand la flèche $\vec{AM}$ reste « à plat », perpendiculaire à $\vec{n}$.
:::

::: niveau Première
En Première, la droite passant par $A$ et de vecteur normal $\vec{n}(a \,; b)$ est l'ensemble des points $M$ tels que $\vec{n} \cdot \vec{AM} = 0$ ; son équation est $a\,x + b\,y + c = 0$.

En Terminale, la même condition $\vec{n} \cdot \vec{AM} = 0$ décrit, dans l'espace, un **plan**. Avec $\vec{n}(2 \,; -1 \,; 1)$ et $A(1 \,; 0 \,; 3)$, on obtient $2x - y + z - 5 = 0$, et $A$ la vérifie : $2 - 0 + 3 - 5 = 0$.
:::

::: niveau Terminale
Une table, un mur, la face plate d'une pièce : ce sont des **plans**. Pour en décrire un, il suffit d'un point $A$ du plan et d'une flèche $\vec{n}$ perpendiculaire au plan, le **vecteur normal**.

Un point $M$ est dans le plan exactement quand le déplacement $\vec{AM}$ reste « à plat », c'est-à-dire orthogonal à $\vec{n}$ : $\vec{n} \cdot \vec{AM} = 0$. Une seule équation décrit toute la surface.
:::

::: facile
Une face plate d'une pièce est un **plan**.
Pour décrire ce plan, on prend 1 point du plan.
On prend aussi 1 flèche perpendiculaire au plan.
Cette flèche s'appelle le **vecteur normal**.
:::

## La distance d'un point à un plan

<!-- zone-niveau distance-point-plan : Seconde → Terminale -->
::: niveau Seconde
Dans le plan, on cherche le point d'une droite le plus proche d'un point $M$. C'est le pied $H$ de la perpendiculaire à la droite passant par $M$. La distance de $M$ à la droite est $MH$. Ce point $H$ prendra en Première le nom de **projeté orthogonal** de $M$ sur la droite.

Dans l'espace, c'est pareil avec un plan. Pour l'appui de l'exemple travaillé, le pied de la perpendiculaire au plan passant par le point $B(3 \,; 0 \,; 2)$ est $H(2 \,; 0{,}5 \,; 1{,}5)$, et $BH \approx 1{,}22$ cm. Ce calcul se fait en Terminale.
:::

::: niveau Première
En Première, $\vec{n} \cdot \vec{AM}$ est la longueur de l'ombre de $\vec{AM}$ sur la direction de $\vec{n}$, multipliée par $\lVert \vec{n} \rVert$ (au signe près). Cette ombre est la distance $MH$ de $M$ au plan.

Dans l'exemple travaillé (Terminale), $\vec{n} \cdot \vec{AB} = 3$ et $\lVert \vec{n} \rVert = \sqrt{6}$ :

$$d(B, P) = \frac{3}{\sqrt{6}} \approx 1{,}22 \text{ cm}$$

:::

::: niveau Terminale
Si $M$ n'est pas dans le plan, $\vec{n} \cdot \vec{AM}$ n'est plus nul : il mesure de combien $M$ dépasse du plan, dans la direction de $\vec{n}$. Pris en valeur absolue et divisé par la longueur de $\vec{n}$, c'est la **distance** de $M$ au plan. On la mesurerait en posant une règle perpendiculaire à la surface.
:::

```mermaid
flowchart TB
    E["Espace : 3 nombres<br/>(x ; y ; z)"] --> D["Distance :<br/>Pythagore à 3 carrés"]
    E --> P["Plan : point A<br/>+ vecteur normal n"]
    P --> Q["Équation :<br/>ax + by + cz + d = 0"]
    Q --> T["Tester un point"]
    Q --> H["Distance<br/>point-plan"]
    Q --> F["Décomposer<br/>un effort"]
```

> **À retenir** :
>
> - **Un plan.** Un point et une flèche perpendiculaire suffisent pour le décrire.
> - **Son équation.** Les nombres $a$, $b$ et $c$ sont les coordonnées du vecteur normal.

::: facile
Un point est en dehors du plan.
On calcule sa distance au plan.
On utilise le vecteur normal et le produit scalaire.
C'est la plus courte distance entre le point et le plan.
:::

# Les formules

## Distance entre deux points de l'espace

$$AB = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2 + (z_B - z_A)^2}$$

- $(x_A \,; y_A \,; z_A)$ : les coordonnées de $A$ dans un repère orthonormé ;
- $(x_B \,; y_B \,; z_B)$ : celles de $B$.

Par exemple, de $(1 \,; 1 \,; 1)$ à $(2 \,; 3 \,; 3)$, les écarts sont 1, 2 et 2. La distance vaut $\sqrt{1 + 4 + 4} = 3$.

::: demonstration La formule à trois carrés

**Données.** Deux points $A$ et $B$ dans un repère orthonormé de l'espace.

**On cherche.** La distance $AB$.

**Raisonnement.** Démonstration directe : on applique le théorème de Pythagore deux fois, dans un triangle horizontal, puis dans un triangle vertical.

**Étape 1, à la hauteur de $A$.** On note $C$ le point qui est à la hauteur de $A$ et à la verticale de $B$ : $C(x_B \,; y_B \,; z_A)$. Les points $A$ et $C$ sont dans un même plan horizontal. La formule de la distance dans le plan donne :

$$AC^2 = (x_B - x_A)^2 + (y_B - y_A)^2$$

**Étape 2, à la verticale.** La droite $(CB)$ est verticale, donc perpendiculaire à la droite horizontale $(AC)$. Le triangle $ACB$ est rectangle en $C$ :

$$AB^2 = AC^2 + CB^2$$

La longueur $CB$ est l'écart de hauteur, donc $CB^2 = (z_B - z_A)^2$. On remplace $AC^2$ et $CB^2$ :

$$AB^2 = (x_B - x_A)^2 + (y_B - y_A)^2 + (z_B - z_A)^2$$

**Conclusion.** La distance $AB$ est la racine carrée de cette somme, dans l'unité du repère.

**Source.** [Jean-Philippe Préaux, *Géométrie du plan et de l'espace*, cours de classe préparatoire, site d'Aix-Marseille Université, partie « Norme et distance »](https://www.i2m.univ-amu.fr/perso/jean-philippe.preaux/PDFbcpst/Beamer_Geometrie_VS.pdf) pour l'énoncé.

:::

**Ce que cela représente.**

- **Données.** Sur le dessin, une boîte de 3 × 4 × 12.
- **Méthode.** Pythagore sur le fond, puis Pythagore avec la hauteur : $\sqrt{3^2 + 4^2} = 5$, puis $\sqrt{5^2 + 12^2} = 13$.
- **Résultat.** En une formule : $\sqrt{3^2 + 4^2 + 12^2} = \sqrt{169} = 13$.
- **Interprétation.** La distance dans l'espace, c'est Pythagore appliqué deux fois.

![Une boîte de 3 × 4 × 12 : la diagonale du fond mesure 5, la grande diagonale de la boîte mesure 13](img/esp-distance.svg)

## Équation d'un plan

Le plan passant par $A$ et de vecteur normal $\vec{n}(a \,; b \,; c)$ est l'ensemble des points $M(x \,; y \,; z)$ tels que

$$\vec{n} \cdot \vec{AM} = 0$$

En développant, on obtient une équation de la forme

$$a\,x + b\,y + c\,z + d = 0$$

- $a$, $b$, $c$ : les coordonnées du vecteur normal ;
- $d$ : un nombre que l'on trouve en remplaçant $x$, $y$ et $z$ par les coordonnées de $A$.

Par exemple, avec $\vec{n}(1 \,; 2 \,; 3)$, l'équation commence par $x + 2y + 3z$. Si le plan passe par $A(1 \,; 1 \,; 1)$, alors $1 + 2 + 3 + d = 0$, donc $d = -6$.

::: demonstration L'équation du plan

**Données.** Un plan passant par $A(x_A \,; y_A \,; z_A)$, de vecteur normal $\vec{n}(a \,; b \,; c)$ non nul, dans un repère orthonormé.

**On cherche.** La condition sur $x$, $y$ et $z$ pour que $M(x \,; y \,; z)$ soit dans le plan.

**Raisonnement.** Démonstration directe : on traduit « être dans le plan » par un produit scalaire nul, puis on développe.

**Étape 1, la condition.** Le plan est l'ensemble des points $M$ tels que $\vec{AM}$ est orthogonal à $\vec{n}$. Le produit scalaire des deux vecteurs est donc nul.

**Étape 2, les coordonnées.** Le vecteur $\vec{AM}$ a pour coordonnées $(x - x_A \,;\, y - y_A \,;\, z - z_A)$.

:::: calcul Du produit scalaire à l'équation
- [3] On écrit le produit scalaire avec les coordonnées :

  $$a\,(x - x_A) + b\,(y - y_A) + c\,(z - z_A) = 0$$

- [4] On développe et on regroupe les nombres qui ne dépendent pas de $M$ :

  $$a\,x + b\,y + c\,z - (a\,x_A + b\,y_A + c\,z_A) = 0$$

- [1] On pose $d = -(a\,x_A + b\,y_A + c\,z_A)$ :

  $$a\,x + b\,y + c\,z + d = 0$$

::::

Chaque ligne équivaut à la précédente : un point qui vérifie l'équation est bien dans le plan.

**Conclusion.** Le plan a pour équation $a\,x + b\,y + c\,z + d = 0$, et ses trois premiers nombres sont les coordonnées de $\vec{n}$.

**Source.** [Ministère de l'Éducation nationale, *Programme de spécialité de mathématiques de terminale générale*](https://eduscol.education.gouv.fr/sites/default/files/document/spe246annexe1158907pdf-84159.pdf), qui demande cette démonstration.

:::

**Ce que cela représente.**

- **Données.** Sur le dessin, le plan est une plaque ; $\vec{n}$ est planté dedans à angle droit, en $A$.
- **Méthode.** Le vecteur $\vec{AM}$ reste couché dans la plaque, donc orthogonal à $\vec{n}$ : $\vec{n} \cdot \vec{AM} = 0$.
- **Résultat.** Un point $B$ au-dessus de la plaque donne $\vec{n} \cdot \vec{AB} > 0$.
- **Interprétation.** Le signe de $\vec{n} \cdot \vec{AM}$ dit de quel côté du plan se trouve $M$.

![Un plan, son vecteur normal n en A, un vecteur AM couché dans le plan (angle droit avec n) et un point B hors du plan](img/esp-plan.svg)

## Distance d'un point à un plan

$$d(M, P) = \frac{\lvert \vec{n} \cdot \vec{AM} \rvert}{\lVert \vec{n} \rVert} = \frac{\lvert a\,x_M + b\,y_M + c\,z_M + d \rvert}{\sqrt{a^2 + b^2 + c^2}}$$

- $d(M, P)$ : la distance du point $M$ au plan $P$ ;
- les deux barres simples : la valeur absolue, c'est-à-dire le nombre sans son signe ;
- $a$, $b$, $c$ et $d$ : les nombres de l'équation du plan.

Par exemple, pour le plan $2x + y + 2z - 3 = 0$ et le point $(3 \,; 1 \,; 1)$, on trouve $\lvert 6 + 1 + 2 - 3 \rvert \div \sqrt{4 + 1 + 4} = 6 \div 3 = 2$.

::: demonstration La plus courte distance

**Données.** Un plan $P$ passant par $A$, de vecteur normal $\vec{n}$, et un point $M$ hors du plan. $H$ est le point du plan tel que $\vec{HM}$ a la direction de $\vec{n}$.

**On cherche.** À montrer que $H$ est le point du plan le plus proche de $M$, puis à calculer $MH$.

**Raisonnement.** Démonstration directe : on compare $MH$ à la distance de $M$ à un autre point du plan, avec le théorème de Pythagore, puis on calcule un produit scalaire de deux façons.

**Étape 1, le plus proche.** Soit $K$ un autre point du plan. Le vecteur $\vec{HK}$ est dans le plan, donc orthogonal à $\vec{HM}$. Le triangle $MHK$ est rectangle en $H$ :

$$MK^2 = MH^2 + HK^2$$

$HK^2$ est positif, donc $MK$ est plus grand que $MH$.

**Étape 2, la longueur $MH$.** On part de $\vec{n} \cdot \vec{AM}$ :

:::: calcul Isoler la distance
- [3] La relation de Chasles donne $\vec{AM} = \vec{AH} + \vec{HM}$ :

  $$\vec{n} \cdot \vec{AM} = \vec{n} \cdot \vec{AH} + \vec{n} \cdot \vec{HM}$$

- [4] $\vec{AH}$ est dans le plan : son produit scalaire avec $\vec{n}$ est nul. $\vec{HM}$ a la direction de $\vec{n}$ : le cosinus vaut 1 ou $-1$.

  $$\lvert \vec{n} \cdot \vec{AM} \rvert = \lVert \vec{n} \rVert \times MH$$

- [1] On divise par la longueur de $\vec{n}$ :

  $$MH = \frac{\lvert \vec{n} \cdot \vec{AM} \rvert}{\lVert \vec{n} \rVert}$$

::::

**Étape 3, avec l'équation.** En développant $\vec{n} \cdot \vec{AM}$ comme dans la preuve précédente, on trouve $a\,x_M + b\,y_M + c\,z_M + d$.

**Conclusion.** La distance de $M$ au plan est $MH$, donnée par les deux écritures de la formule, dans l'unité du repère.

**Source.** [Ministère de l'Éducation nationale, *Programme de spécialité de mathématiques de terminale générale*](https://eduscol.education.gouv.fr/sites/default/files/document/spe246annexe1158907pdf-84159.pdf), qui demande de démontrer que le projeté orthogonal est le point du plan le plus proche.

:::

**Ce que cela représente.**

- **Données.** Un point $M$ hors du plan ; $H$ est son **projeté orthogonal** sur le plan.
- **Méthode.** On projette $\vec{AM}$ sur la direction de $\vec{n}$ : l'ombre obtenue est le segment $[MH]$, perpendiculaire au plan, et $MH = \lvert \vec{n} \cdot \vec{AM} \rvert / \lVert \vec{n} \rVert$.
- **Résultat.** Pour l'exemple travaillé, $d = 3/\sqrt{6} \approx 1{,}22$.
- **Interprétation.** La distance au plan est la longueur $MH$, mesurée à angle droit.

![Le point M au-dessus du plan, le pied H de la perpendiculaire, et la distance MH, ombre de AM sur la direction de n](img/esp-distance-plan.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $(x \,; y \,; z)$ | coordonnées dans l'espace | position d'un outil |
| $\vec{n}(a \,; b \,; c)$ | vecteur normal au plan | foret perpendiculaire à une face |
| $a\,x + b\,y + c\,z + d$ | nul dans le plan, signé hors du plan | savoir si un point est sur une face |
| $\frac{\lvert \cdots \rvert}{\lVert \vec{n} \rVert}$ | distance au plan | hauteur d'un point au-dessus d'une face |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Produit scalaire :<br/>projeter"] --> N["Espace : plans,<br/>normales, distances"]
    N --> M["Matrices :<br/>tourner les objets"]
    N --> C["Changement de base"]
    M --> T["Torseurs, équilibre<br/>en 3D (BUT)"]
```

En première, le [produit scalaire](produit-scalaire.md) sert à reconnaître un angle droit. En terminale, il sert à décrire un plan entier : toutes les flèches du plan sont perpendiculaires au vecteur normal.

Au BUT, les [matrices](matrices-rotations.md) font **tourner** les vecteurs et les plans. Les [torseurs](torseurs-statique.md) servent à étudier l'équilibre d'une pièce en trois dimensions.

# Exemple travaillé

**Un point est-il sur la face ?** Une pièce repose sur une face plate, son appui. Cet appui a pour équation $2x - y + z - 5 = 0$, en centimètres. Le point $A(1 \,; 0 \,; 3)$ est-il sur l'appui ? À quelle distance de l'appui se trouve le point $B(3 \,; 0 \,; 2)$ ?

**Étape 1, lire le vecteur normal.** Les coefficients de $x$, $y$, $z$ donnent $\vec{n}(2 \,; -1 \,; 1)$, de longueur

$$\lVert \vec{n} \rVert = \sqrt{4 + 1 + 1} = \sqrt{6}$$

**Étape 2, tester $A$.**

$$2 \times 1 - 0 + 3 - 5 = 0$$

$A$ vérifie l'équation : il est sur l'appui.

**Étape 3, distance de $B$.** On remplace les coordonnées de $B$ dans l'équation :

$$2 \times 3 - 0 + 2 - 5 = 3$$

$$d(B, P) = \frac{\lvert 3 \rvert}{\sqrt{6}} \approx 1{,}22 \text{ cm}$$

**Étape 4, le pied de la perpendiculaire.** Pour aller de $B$ au plan, on recule le long de $\vec{n}$. Reculer d'une fois $\vec{n}$ retire $4 + 1 + 1 = 6$ au résultat de l'équation. On veut passer de 3 à 0 : on recule de $3 \div 6 = 0{,}5$ fois $\vec{n}$.

$$H = (3 - 0{,}5 \times 2 \,;\, 0 + 0{,}5 \times 1 \,;\, 2 - 0{,}5 \times 1) = (2 \,; 0{,}5 \,; 1{,}5)$$

Vérification : $2 \times 2 - 0{,}5 + 1{,}5 - 5 = 0$, $H$ est bien sur l'appui.

![Le plan 2x − y + z − 5 = 0 dessiné en perspective, le point A(1 ; 0 ; 3) sur le plan, le point B(3 ; 0 ; 2) au-dessus, son projeté H(2 ; 0,5 ; 1,5) et la distance BH ≈ 1,22](img/esp-graphe-ex.svg)

**Sur le graphe.**

- **Plan.** Il est tracé à partir de son équation : $z = 5 - 2x + y$.
- **Parallèles.** Le vecteur normal en $A$ et le segment $[BH]$ ont la même direction.
- **Interprétation.** La distance se mesure dans la direction de $\vec{n}$ : $H$ est sur la plaque, à $\approx 1{,}22$ cm de $B$.

# Pièges classiques

> **Piège classique** : croire qu'un plan n'a qu'un seul vecteur normal.
>
> - **Copie fautive.** « Je trouve $\vec{n}(4 \,; -2 \,; 2)$, le corrigé donne $(2 \,; -1 \,; 1)$ : j'ai faux. »
> - **Diagnostic.** Les deux flèches ont la même direction : $(4 \,; -2 \,; 2)$ est le double de $(2 \,; -1 \,; 1)$.
> - **Correction.** Les deux réponses sont justes. On garde la même normale jusqu'à la fin du calcul.

> **Piège n°2** : prendre un vecteur du plan pour le vecteur normal.
>
> - **Copie fautive.** « $A$ et $B$ sont dans le plan, donc $\vec{AB}$ est normal au plan. »
> - **Diagnostic.** $\vec{AB}$ est couché dans le plan. Il est perpendiculaire au vecteur normal.
> - **Correction.** On écrit $\vec{n} \cdot \vec{AB} = 0$ pour trouver $\vec{n}$, comme dans l'exercice 3.

> **Piège n°3** : oublier de diviser par la longueur du vecteur normal.
>
> - **Copie fautive.** « Dans l'équation $2x - y + z - 5 = 0$, le point $B(3 \,; 0 \,; 2)$ donne 3, donc il est à 3 cm du plan. »
> - **Diagnostic.** Avec $4x - 2y + 2z - 10 = 0$, le même plan, on trouverait 6.
> - **Correction.** On divise par $\sqrt{6}$ : la distance vaut environ 1,22 cm.

> **Piège n°4** : garder une distance négative.
>
> - **Copie fautive.** « Le point donne $-4$, donc la distance vaut $-4 / \lVert \vec{n} \rVert$. »
> - **Diagnostic.** Le signe dit seulement de quel côté du plan se trouve le point.
> - **Correction.** On prend la valeur absolue : la distance vaut $4 / \lVert \vec{n} \rVert$.

> **Piège n°5** : oublier une coordonnée nulle.
>
> - **Copie fautive.** « Le plan $x + 3z - 1 = 0$ a pour vecteur normal $(1 \,; 3)$. »
> - **Diagnostic.** Il manque le $y$. Il n'apparaît pas dans l'équation parce que son coefficient vaut 0.
> - **Correction.** Le vecteur normal est $(1 \,; 0 \,; 3)$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La longueur d'une barre de structure

**Difficulté : 1/5**

Une barre de charpente relie les points $A(0 \,; 0 \,; 0)$ et $B(2 \,; 3 \,; 6)$, en mètres. On veut la couper à la bonne longueur et marquer son milieu, pour y souder un renfort.

1. Calculer les coordonnées du vecteur $\vec{AB}$.
2. Calculer la longueur de la barre.
3. Donner les coordonnées du milieu $I$ de $[AB]$.

**Solution**

1. **Vecteur.** Arrivée moins départ : $\vec{AB} = (2 - 0 \,; 3 - 0 \,; 6 - 0) = (2 \,; 3 \,; 6)$.
2. **Longueur.** $AB = \sqrt{2^2 + 3^2 + 6^2} = \sqrt{49} = 7$ m.
3. **Milieu.** On fait la moyenne de chaque coordonnée : $I(1 \,; 1{,}5 \,; 3)$.

::: demonstration

**Données.** $A(0 \,; 0 \,; 0)$ et $B(2 \,; 3 \,; 6)$, en mètres.

**On cherche.** Le vecteur $\vec{AB}$, la longueur $AB$ et le milieu $I$.

**Raisonnement.** Démonstration directe : on applique la formule de la distance dans l'espace, puis celle du milieu.

**Étape 1.** Les coordonnées de $\vec{AB}$ sont les différences des coordonnées : $(2 \,; 3 \,; 6)$.

**Étape 2.** La longueur est la racine de la somme des carrés des trois écarts :

$$AB = \sqrt{\Delta x^2 + \Delta y^2 + \Delta z^2}$$

On remplace :

$$AB = \sqrt{2^2 + 3^2 + 6^2} = \sqrt{4 + 9 + 36} = \sqrt{49} = 7$$

**Étape 3.** Le milieu a pour coordonnées les moyennes de celles de $A$ et de $B$ : $x_I = 1$, $y_I = 1{,}5$ et $z_I = 3$.

**Conclusion.** La barre mesure exactement 7 m et son milieu est $I(1 \,; 1{,}5 \,; 3)$.

:::

```python run
from math import sqrt

NODE_A = (0, 0, 0)   # m
NODE_B = (2, 3, 6)   # m


def fr(value):
    """Format a number with a French decimal comma."""
    return f"{value:g}".replace(".", ",")


vector = tuple(b - a for a, b in zip(NODE_A, NODE_B))
length = sqrt(sum(c * c for c in vector))
middle = tuple((a + b) / 2 for a, b in zip(NODE_A, NODE_B))
print("AB =", " ; ".join(fr(c) for c in vector))
print(f"longueur AB = {fr(length)} m")
print("milieu I =", " ; ".join(fr(c) for c in middle))
```

![Exercice 1 : repère de l'espace en mètres, nœuds A(0 ; 0 ; 0) et B(2 ; 3 ; 6) d'une structure ; la barre [AB] mesure √(4 + 9 + 36) = 7 m ; son milieu I(1 ; 1,5 ; 3) ; la boîte en pointillés a pour côtés 2, 3 et 6](img/esp-barre.svg)

**Sur le graphe.**

- **Boîte.** La barre (violet) est la grande diagonale d'une boîte de 2 m, 3 m et 6 m.
- **Milieu.** Le point vert est au centre de la boîte, à mi-hauteur : $z = 3$.
- **Interprétation.** Pythagore deux fois donne $\sqrt{49} = 7$ m, une longueur entière, facile à couper.

## Exercice 2 — Équation d'un plan et distance d'un point

**Difficulté : 2/5**

La face inclinée d'une pièce passe par $A(1 \,; 2 \,; 0)$ et a pour vecteur normal $\vec{n}(1 \,; 0 \,; 3)$. Les coordonnées sont en centimètres.

1. Donner son équation.
2. Le point $B(4 \,; 5 \,; 1)$ est-il dans le plan de cette face ? Sinon, à quelle distance ?

**Solution**

1. **Équation.** Avec $\vec{AM} = (x - 1 \,; y - 2 \,; z)$ :

   $$\vec{n} \cdot \vec{AM} = (x - 1) + 0 \times (y - 2) + 3z = 0$$

   $$x + 3z - 1 = 0$$

2. **Test, puis distance.**

   $$4 + 3 \times 1 - 1 = 6 \neq 0$$

   $B$ n'est pas dans le plan. Sa distance :

   $$\frac{6}{\sqrt{1 + 0 + 9}} = \frac{6}{\sqrt{10}} \approx 1{,}90 \text{ cm}$$

   Le nombre 6 est positif : $B$ est du côté vers lequel pointe $\vec{n}$. Son projeté est $H = B - 0{,}6\,\vec{n} = (3{,}4 \,; 5 \,; -0{,}8)$.

::: demonstration

**Données.** $A(1 \,; 2 \,; 0)$, $\vec{n}(1 \,; 0 \,; 3)$, $B(4 \,; 5 \,; 1)$.

**On cherche.** L'équation du plan, puis la distance de $B$ au plan et son projeté $H$.

**Raisonnement.** Démonstration directe : le vecteur normal donne l'équation du plan, puis la distance et le projeté du point.

On utilise l'équation d'un plan et la distance d'un point $M$ à ce plan :

$$\vec{n} \cdot \vec{AM} = 0 \qquad MH = \frac{\lvert a\,x_M + b\,y_M + c\,z_M + d \rvert}{\sqrt{a^2 + b^2 + c^2}}$$

Ici, $\vec{AM} = (x - 1 \,; y - 2 \,; z)$. On remplace :

$$1 \times (x - 1) + 0 \times (y - 2) + 3 \times z = 0$$

On développe :

$$x + 3z - 1 = 0$$

On remplace les coordonnées de $B$ dans le membre de gauche :

$$4 + 3 \times 1 - 1 = 6$$

Le résultat n'est pas nul : $B$ n'est pas dans le plan. On divise sa valeur absolue par la norme de $\vec{n}$ :

$$BH = \frac{6}{\sqrt{1^2 + 0^2 + 3^2}} = \frac{6}{\sqrt{10}} \approx 1{,}90$$

Reculer d'une fois $\vec{n}$ retire $1 + 0 + 9 = 10$ au résultat. Pour passer de 6 à 0, on recule de $\frac{6}{10}$ fois $\vec{n}$ :

$$H = (4 - 0{,}6 \,; 5 \,; 1 - 1{,}8) = (3{,}4 \,; 5 \,; -0{,}8)$$

**Conclusion.** Le plan a pour équation $x + 3z - 1 = 0$. Le point $B$ n'y est pas : il est à environ 1,90 cm du plan, et son projeté est $H(3{,}4 \,; 5 \,; -0{,}8)$.

:::

```python run
from math import sqrt

NORMAL = (1, 0, 3)
POINT_A = (1, 2, 0)
POINT_B = (4, 5, 1)


def dot(u, v):
    """Dot product of two vectors of space."""
    return sum(u_i * v_i for u_i, v_i in zip(u, v))


offset = -dot(NORMAL, POINT_A)
value_at_b = dot(NORMAL, POINT_B) + offset
normal_squared = dot(NORMAL, NORMAL)
distance = abs(value_at_b) / sqrt(normal_squared)
step = value_at_b / normal_squared
foot = [b_i - step * n_i for b_i, n_i in zip(POINT_B, NORMAL)]
foot_text = " ; ".join(f"{h_i:g}" for h_i in foot)
print(f"d = {offset} ; B donne {value_at_b}".replace(".", ","))
print(f"distance = {distance:.2f} cm".replace(".", ","))
print(f"H = ({foot_text})".replace(".", ","))
```

![Le plan x + 3z − 1 = 0 en perspective (parallèle à l'axe des y), le point A, le point B(4 ; 5 ; 1) et son projeté H(3,4 ; 5 ; −0,8) ; BH ≈ 1,90](img/esp-graphe-ex1.svg)

**Sur le graphe.**

- **Plan.** L'équation ne contient pas $y$ : le plan est « debout » le long de l'axe des $y$, comme une tôle inclinée.
- **Segment.** $[BH]$ est parallèle au vecteur normal et mesure environ 1,90 cm.
- **Interprétation.** $B$ est du côté du plan où pointe $\vec{n}$.

## Exercice 3 — Quatre points sont-ils dans un même plan ?

**Difficulté : 3/5**

Un palpeur est un instrument qui touche une pièce pour relever la position d'un point. Il mesure le dessus d'une plaque en quatre points, en mm : $A(0 \,; 0 \,; 10)$, $B(100 \,; 0 \,; 10{,}05)$, $C(0 \,; 80 \,; 10{,}04)$ et $D(100 \,; 80 \,; 10{,}09)$.

1. Trouver un vecteur normal $\vec{n}(a \,; b \,; c)$ au plan $(ABC)$ en écrivant $\vec{n} \cdot \vec{AB} = 0$ et $\vec{n} \cdot \vec{AC} = 0$.
2. Écrire l'équation du plan $(ABC)$. Le point $D$ est-il dans ce plan ?
3. Le dessus de la plaque devrait être le plan horizontal $z = 10$. L'est-il ? Quel est le plus grand écart ?

**Solution**

1. **Deux conditions d'orthogonalité.** $\vec{AB} = (100 \,; 0 \,; 0{,}05)$ et $\vec{AC} = (0 \,; 80 \,; 0{,}04)$.

   $$100\,a + 0{,}05\,c = 0 \qquad 80\,b + 0{,}04\,c = 0$$

   On choisit $c = 2\,000$ : alors $a = -1$ et $b = -1$, soit $\vec{n}(-1 \,; -1 \,; 2\,000)$.

2. **Équation.** On écrit $-x - y + 2\,000\,z + d = 0$, et $A$ vérifie l'équation : $20\,000 + d = 0$, donc $d = -20\,000$.

   $$-x - y + 2\,000\,z - 20\,000 = 0$$

   Pour $D$ :

   $$-100 - 80 + 2\,000 \times 10{,}09 - 20\,000 = -180 + 20\,180 - 20\,000 = 0$$

   $D$ est dans le plan : les quatre points sont **coplanaires**, c'est-à-dire dans un même plan.

3. **Horizontal ou non.** Le plan n'est pas horizontal : sa normale n'est pas verticale, car $a$ et $b$ ne sont pas nuls.

   Il monte de 0,05 mm sur 100 mm en X et de 0,04 mm sur 80 mm en Y. Le plus grand écart avec $z = 10$ est au coin $D$ : **0,09 mm**.

::: demonstration

**Données.** $A(0 \,; 0 \,; 10)$, $B(100 \,; 0 \,; 10{,}05)$, $C(0 \,; 80 \,; 10{,}04)$, $D(100 \,; 80 \,; 10{,}09)$, en mm.

**On cherche.** Un vecteur normal $\vec{n}(a \,; b \,; c)$ au plan $(ABC)$, son équation, puis si $D$ est dans ce plan.

**Raisonnement.** Démonstration directe : deux produits scalaires nuls donnent un vecteur normal, puis on teste le quatrième point dans l'équation du plan.

Le vecteur normal est orthogonal à deux vecteurs du plan :

$$\vec{n} \cdot \vec{AB} = 0 \qquad \vec{n} \cdot \vec{AC} = 0$$

Pour un vecteur $\vec{v}(x \,; y \,; z)$, ce produit s'écrit :

$$\vec{n} \cdot \vec{v} = a\,x + b\,y + c\,z$$

On calcule les deux vecteurs : $\vec{AB} = (100 \,; 0 \,; 0{,}05)$ et $\vec{AC} = (0 \,; 80 \,; 0{,}04)$. On remplace :

$$100\,a + 0{,}05\,c = 0 \qquad 80\,b + 0{,}04\,c = 0$$

On choisit $c = 2\,000$ ; la première équation donne $a$ :

$$a = -\frac{0{,}05 \times 2\,000}{100} = -1$$

La seconde donne $b$ :

$$b = -\frac{0{,}04 \times 2\,000}{80} = -1$$

Le plan a pour équation $-x - y + 2\,000\,z + d = 0$ ; $A$ le vérifie, donc :

$$d = -2\,000 \times 10 = -20\,000$$

On remplace les coordonnées de $D$ :

$$-100 - 80 + 2\,000 \times 10{,}09 - 20\,000 = 0$$

**Conclusion.** $\vec{n}(-1 \,; -1 \,; 2\,000)$ ; $D$ vérifie l'équation, donc $A$, $B$, $C$, $D$ sont coplanaires.

:::

```python run
POINT_A = (0, 0, 10)
POINT_B = (100, 0, 10.05)
POINT_C = (0, 80, 10.04)
POINT_D = (100, 80, 10.09)
C_CHOSEN = 2000

a = -(POINT_B[2] - POINT_A[2]) * C_CHOSEN / (POINT_B[0] - POINT_A[0])
b = -(POINT_C[2] - POINT_A[2]) * C_CHOSEN / (POINT_C[1] - POINT_A[1])
normal = (a, b, C_CHOSEN)
offset = -sum(n_i * p_i for n_i, p_i in zip(normal, POINT_A))
value_at_d = sum(n_i * p_i for n_i, p_i in zip(normal, POINT_D)) + offset
max_gap = POINT_D[2] - POINT_A[2]
print(f"n = ({a:.0f} ; {b:.0f} ; {C_CHOSEN}) ; d = {offset:.0f}")
print(f"D donne {abs(value_at_d):.0f}")
print(f"écart maxi : {max_gap:.2f} mm".replace(".", ","))
```

![Les quatre points palpés et le plan qui les contient, avec les hauteurs exagérées 1 000 fois : z vaut 10,00 en A, 10,05 en B, 10,04 en C et 10,09 en D ; écart de 0,09 mm au coin D](img/esp-graphe-ex2.svg)

**Sur le graphe.**

- **Échelle.** Les hauteurs sont exagérées 1 000 fois pour rendre l'inclinaison visible.
- **Points.** Les quatre points tombent exactement sur la même plaque inclinée.
- **Interprétation.** La face est plane mais un peu penchée. Le plus grand écart, 0,09 mm, est au coin $D$.

## Exercice 4 — Où le foret touche-t-il la face ?

**Difficulté : 3/5**

Un foret part du point $P(0 \,; 0 \,; 10)$, en cm, et avance selon le vecteur directeur $\vec{u}(1 \,; 1 \,; -4)$. La face à percer a pour équation $x + y + 2z - 8 = 0$.

1. Donner une représentation paramétrique de l'axe du foret.
2. Calculer le point $I$ où l'axe perce la face.
3. Le foret attaque-t-il la face à angle droit ?

**Solution**

1. **Axe.** Les points de l'axe s'écrivent $M(t) = (t \,; t \,; 10 - 4t)$, avec $t$ réel.
2. **Intersection.** On remplace dans l'équation : $t + t + 2(10 - 4t) - 8 = 0$, donc $12 - 6t = 0$ et $t = 2$. Le foret perce la face en $I(2 \,; 2 \,; 2)$.
3. **Angle droit ?** Le vecteur normal de la face est $\vec{n}(1 \,; 1 \,; 2)$. Il n'est pas colinéaire à $\vec{u}$ : les rapports $1/1$ et $-4/2$ diffèrent. Le foret attaque la face en biais.

::: demonstration

**Données.** $P(0 \,; 0 \,; 10)$, $\vec{u}(1 \,; 1 \,; -4)$ ; face $x + y + 2z - 8 = 0$.

**On cherche.** Le point $I$ commun à l'axe et à la face, puis la position de l'axe par rapport à la normale.

**Raisonnement.** Démonstration directe : on remplace les coordonnées du point $M(t)$ dans l'équation du plan, puis on teste la colinéarité de deux vecteurs.

**Étape 1.** Un point de l'axe vérifie $\vec{PM} = t\,\vec{u}$, d'où $x = t$, $y = t$ et $z = 10 - 4t$.

**Étape 2.** Ce point est sur la face quand ses coordonnées vérifient l'équation.

:::: calcul Trouver le point I
- [3] On remplace $x$, $y$ et $z$ dans l'équation de la face :

  $$t + t + 2\,(10 - 4t) - 8 = 0$$

- [4] On développe, puis on regroupe :

  $$2t + 20 - 8t - 8 = 12 - 6t = 0$$

- [1] On trouve $t = 2$, puis $I(2 \,; 2 \,; 10 - 8) = (2 \,; 2 \,; 2)$.

::::

On vérifie que $I$ est sur la face : $2 + 2 + 4 - 8 = 0$.

**Étape 3.** Si $\vec{u}$ était colinéaire à $\vec{n}(1 \,; 1 \,; 2)$, il existerait $k$ avec $\vec{u} = k\,\vec{n}$. La première coordonnée donne $k = 1$, la troisième $k = -2$ : c'est impossible.

**Conclusion.** Le foret perce la face en $I(2 \,; 2 \,; 2)$, et il l'attaque en biais.

:::

```python run
START = (0, 0, 10)       # cm, point P
DIRECTION = (1, 1, -4)   # vector u
PLANE = (1, 1, 2, -8)    # a, b, c, d


def value(point):
    """Left-hand side of the plane equation at a point."""
    a, b, c, d = PLANE
    return a * point[0] + b * point[1] + c * point[2] + d


normal = PLANE[:3]
slope = sum(n * u for n, u in zip(normal, DIRECTION))
t = -value(START) / slope
hit = tuple(p + t * u for p, u in zip(START, DIRECTION))
ratios = {u / n for u, n in zip(DIRECTION, normal)}
print(f"t = {t:g}")
print("I =", " ; ".join(f"{c:g}" for c in hit))
print("u colinéaire à n :", "oui" if len(ratios) == 1 else "non")
```

![Exercice 4 : axe du foret partant de P(0 ; 0 ; 10), de vecteur directeur u = (1 ; 1 ; −4) ; il perce la face d'équation x + y + 2z − 8 = 0 au point I(2 ; 2 ; 2), pour t = 2 ; le vecteur normal n = (1 ; 1 ; 2) de la face n'est pas colinéaire à u : le foret attaque la face en biais](img/esp-foret-face.svg)

**Sur le graphe.**

- **Face.** Le triangle bleu est la partie de la face coupée par les trois axes.
- **Foret.** Le trait orange descend de $P$ et traverse la face en $I$ ; les pointillés montrent la suite du perçage.
- **Interprétation.** La flèche verte $\vec{n}$ et l'axe du foret ne sont pas alignés : le perçage n'est pas perpendiculaire à la face.

## Exercice 5 — Le point visé par un capteur laser

**Difficulté : 4/5**

Un capteur laser placé en $M(5 \,; 4 \,; 5)$, en cm, mesure la distance à une face d'équation $2x + y + 2z - 6 = 0$. Il vise à angle droit : son rayon suit le vecteur normal $\vec{n}(2 \,; 1 \,; 2)$ et touche la face en $H$, projeté orthogonal de $M$.

On veut connaître la distance mesurée et le point visé. On cherche aussi le symétrique de $M$ par rapport à la face : c'est là qu'on verrait l'image du capteur si la face était un miroir.

1. Calculer la distance de $M$ à la face.
2. Écrire la droite $M + t\,\vec{n}$ et calculer le point $H$.
3. Vérifier que $MH$ redonne la distance du 1.
4. Calculer le symétrique $M'$ de $M$ par rapport à la face.

**Solution**

1. **Distance.** En $M$, le membre de gauche vaut $10 + 4 + 10 - 6 = 18$ et $\lVert \vec{n} \rVert = \sqrt{4 + 1 + 4} = 3$. La distance vaut $18 / 3 = 6$ cm.
2. **Point visé.** Les points du rayon s'écrivent $(5 + 2t \,; 4 + t \,; 5 + 2t)$. Dans l'équation : $18 + 9t = 0$, donc $t = -2$ et $H(1 \,; 2 \,; 1)$.
3. **Contrôle.** $\vec{MH} = -2\,\vec{n}$, donc $MH = 2 \times 3 = 6$ cm : les deux méthodes concordent.
4. **Symétrique.** $H$ est le milieu de $[MM']$, donc $M' = M - 4\,\vec{n} = (-3 \,; 0 \,; -3)$.

::: demonstration

**Données.** $M(5 \,; 4 \,; 5)$ ; face $2x + y + 2z - 6 = 0$ ; $\vec{n}(2 \,; 1 \,; 2)$.

**On cherche.** La distance de $M$ à la face, le projeté $H$ et le symétrique $M'$.

**Raisonnement.** Démonstration directe : formule de la distance, puis intersection de la droite normale avec le plan, puis milieu d'un segment.

**Étape 1.** La formule de la distance d'un point à un plan est :

$$MH = \frac{\lvert a\,x_M + b\,y_M + c\,z_M + d \rvert}{\sqrt{a^2 + b^2 + c^2}}$$

On remplace :

$$MH = \frac{\lvert 2 \times 5 + 4 + 2 \times 5 - 6 \rvert}{\sqrt{2^2 + 1^2 + 2^2}} = \frac{18}{3} = 6$$

**Étape 2.** On cherche $t$ tel que le point $(5 + 2t \,; 4 + t \,; 5 + 2t)$ soit sur la face.

:::: calcul Trouver le point H
- [3] On remplace dans l'équation : $2\,(5 + 2t) + (4 + t) + 2\,(5 + 2t) - 6 = 0$.
- [4] On regroupe : $18 + 9t = 0$, donc $t = -2$.
- [1] On reporte $t = -2$ dans le point du rayon :

  $$H = (5 - 4 \,; 4 - 2 \,; 5 - 4) = (1 \,; 2 \,; 1)$$

::::

On vérifie que $H$ est sur la face : $2 + 2 + 2 - 6 = 0$.

**Étape 3.** Le vecteur $\vec{MH} = -2\,\vec{n}$ a pour norme $2 \times 3 = 6$, comme à l'étape 1.

**Étape 4.** Le symétrique $M'$ est tel que $H$ soit le milieu de $[MM']$ : $M' = M + 2\,\vec{MH} = M - 4\,\vec{n} = (-3 \,; 0 \,; -3)$.

**Conclusion.** Le capteur mesure 6 cm, vise le point $H(1 \,; 2 \,; 1)$, et le symétrique de $M$ est $M'(-3 \,; 0 \,; -3)$.

:::

```python run
from math import sqrt

SENSOR = (5, 4, 5)       # cm, point M
PLANE = (2, 1, 2, -6)    # a, b, c, d

normal = PLANE[:3]
normal_squared = sum(n * n for n in normal)
value = sum(n * m for n, m in zip(normal, SENSOR)) + PLANE[3]
distance = abs(value) / sqrt(normal_squared)
t = -value / normal_squared
foot = tuple(m + t * n for m, n in zip(SENSOR, normal))
mirror = tuple(m + 2 * t * n for m, n in zip(SENSOR, normal))
print(f"distance = {distance:g} cm")
print(f"t = {t:g} ; H =", " ; ".join(f"{c:g}" for c in foot))
print("M' =", " ; ".join(f"{c:g}" for c in mirror))
```

![Exercice 5 : un capteur laser en M(5 ; 4 ; 5) vise à angle droit la face d'équation 2x + y + 2z − 6 = 0 ; le rayon suit le vecteur normal n = (2 ; 1 ; 2) et touche la face en H(1 ; 2 ; 1) ; la distance MH vaut 18/3 = 6 cm ; le symétrique de M par rapport à la face est M'(−3 ; 0 ; −3)](img/esp-laser.svg)

**Sur le graphe.**

- **Rayon.** Le trait rouge plein va du capteur $M$ au point visé $H$ sur la face bleue.
- **Symétrique.** Les pointillés prolongent le rayon de la même longueur, jusqu'à $M'$.
- **Interprétation.** $H$ est le milieu de $[MM']$ : dans un miroir posé sur la face, on verrait l'image de $M$ en $M'$.

## Exercice 6 — Une pièce va-t-elle glisser sur son appui ?

**Difficulté : 4/5**

Une pièce est posée contre un appui plat, d'équation $x + 2y + 2z - 6 = 0$ (en dm). Le vecteur normal $\vec{n}(1 \,; 2 \,; 2)$ pointe vers l'appui : une force dans ce sens plaque la pièce contre lui.

L'outil qui taille la pièce la pousse avec la force $\vec{F}(300 \,; 600 \,; 0)$, en newtons. On ne tient pas compte du poids.

![Une pièce posée sur un appui plan incliné, le vecteur normal n orienté vers l'appui, et l'effort d'usinage F appliqué sur la pièce](img/esp-appui.svg)

1. Calculer $\lVert \vec{n} \rVert$ et $\lVert \vec{F} \rVert$.
2. Calculer la partie de $\vec{F}$ perpendiculaire à l'appui (la **composante normale** $F_\perp$). Calculer ensuite la partie qui fait glisser la pièce le long de l'appui (la **composante tangentielle** $F_\parallel$).
3. Le frottement peut retenir au plus 0,15 fois la force qui plaque la pièce. On serre la pièce avec une bride, qui appuie avec la force $F_b$, perpendiculaire à l'appui. Quelle force $F_b$ faut-il pour que la pièce ne glisse pas ?

**Solution**

1. **Normes.**

   $$\lVert \vec{n} \rVert = \sqrt{1 + 4 + 4} = 3 \qquad \lVert \vec{F} \rVert = \sqrt{300^2 + 600^2} = \sqrt{450\,000} \approx 670{,}8 \text{ N}$$

2. **Composante normale (projection sur $\vec{n}$).**

   $$\vec{F} \cdot \vec{n} = 300 + 1\,200 + 0 = 1\,500 \qquad F_\perp = \frac{1\,500}{3} = 500 \text{ N}$$

   Comme vecteur :

   $$\vec{F}_\perp = \frac{1\,500}{9}\,\vec{n} \approx (166{,}7 \,; 333{,}3 \,; 333{,}3)$$

   **Composante tangentielle.**

   $$\vec{F}_\parallel = \vec{F} - \vec{F}_\perp \approx (133{,}3 \,; 266{,}7 \,; -333{,}3)$$

   $$F_\parallel = \sqrt{450\,000 - 500^2} = \sqrt{200\,000} \approx 447 \text{ N}$$

3. **Sans glissement.** La force qui plaque la pièce vaut $500 + F_b$. Il faut

   $$F_\parallel \leq 0{,}15 \times (500 + F_b) \quad \text{donc} \quad F_b \geq \frac{\sqrt{200\,000}}{0{,}15} - 500 \approx 2\,481 \text{ N}$$

::: demonstration

**Données.** Appui $x + 2y + 2z - 6 = 0$, $\vec{n}(1 \,; 2 \,; 2)$ ; $\vec{F}(300 \,; 600 \,; 0)$ N ; $f = 0{,}15$.

**On cherche.** Les deux composantes de la force, puis la force $F_b$ de la bride.

**Raisonnement.** Démonstration directe : le produit scalaire avec le vecteur normal donne la composante normale, Pythagore la tangentielle, puis l'inéquation du frottement donne la force de la bride.

On écrit les deux composantes et la condition de frottement :

$$F_\perp = \frac{\vec{F} \cdot \vec{n}}{\lVert \vec{n} \rVert} \qquad F_\parallel^2 = \lVert \vec{F} \rVert^2 - F_\perp^2 \qquad F_\parallel \leq f\,(F_\perp + F_b)$$

On calcule les normes :

$$\lVert \vec{n} \rVert = \sqrt{1 + 4 + 4} = 3 \qquad \lVert \vec{F} \rVert^2 = 300^2 + 600^2 = 450\,000$$

On remplace dans la première égalité :

$$F_\perp = \frac{300 \times 1 + 600 \times 2 + 0 \times 2}{3} = \frac{1\,500}{3} = 500$$

On remplace dans la deuxième :

$$F_\parallel = \sqrt{450\,000 - 500^2} = \sqrt{200\,000} \approx 447$$

Dans la condition de frottement, on divise par 0,15, puis on retire 500 :

$$F_b \geq \frac{\sqrt{200\,000}}{0{,}15} - 500 \approx 2\,481$$

**Conclusion.** La force plaque la pièce avec 500 N et la fait glisser avec environ 447 N. La bride doit serrer avec au moins 2 481 N environ, soit 2,5 kN.

:::

```python run
from math import sqrt

NORMAL = (1, 2, 2)
FORCE = (300, 600, 0)
FRICTION_COEFFICIENT = 0.15


def dot(u, v):
    """Dot product of two vectors of space."""
    return sum(u_i * v_i for u_i, v_i in zip(u, v))


normal_norm = sqrt(dot(NORMAL, NORMAL))
force_squared = dot(FORCE, FORCE)
normal_part = dot(FORCE, NORMAL) / normal_norm
tangential_part = sqrt(force_squared - normal_part**2)
clamping = tangential_part / FRICTION_COEFFICIENT - normal_part
print(f"normale : {normal_part:.0f} N ; tangentielle : {tangential_part:.0f} N")
print(f"serrage minimal (f = 0,15) : {clamping:.0f} N")
```

![L'effort F = (300 ; 600 ; 0) décomposé en perspective au point (2 ; 1 ; 1) de l'appui : composante normale de 500 N le long de n, composante tangentielle de ≈ 447 N couchée dans le plan](img/esp-graphe-ex3.svg)

**Sur le graphe.**

- **Rectangle.** L'effort (bleu) en est la diagonale : un côté le long de $\vec{n}$ (vert, 500 N, repris par l'appui), l'autre couché dans l'appui (orange, $\approx 447$ N, qui fait glisser).
- **Pythagore.** $500^2 + 447^2 \approx 450\,000 = \lVert \vec{F} \rVert^2$.
- **Interprétation.** La composante qui fait glisser est presque aussi grande que celle qui plaque la pièce.

**Décision : sans bride, la pièce glisse, car le frottement ne retient que 75 N. On la serre avec au moins 2,5 kN, ou bien on ajoute une butée qui l'arrête directement.**

## Exercice 7 — Un perçage incliné à travers un bloc (exercice pivot : gamme d'usinage)

**Difficulté : 5/5**

Un bloc d'acier est limité par le dessus $z = 40$, le fond $z = 0$ et une face inclinée d'équation $2x + z - 100 = 0$, en mm. Un trou entre par le dessus en $E(20 \,; 30 \,; 40)$. Il suit le vecteur directeur $\vec{u}(1 \,; 0 \,; -1)$ jusqu'à la face inclinée.

Pour cet exercice, l'atelier impose une règle. L'angle entre le foret et une face doit être d'au moins 60°, à l'entrée comme à la sortie, sinon le foret dérape. Si l'angle est trop petit, on taille d'abord un **lamage**, une petite surface plate perpendiculaire au trou.

![Exercice 7, le perçage incliné (coupe du bloc par le plan y = 30, à l'échelle, en mm) : face supérieure z = 40, face inclinée 2x + z − 100 = 0, fond z = 0 ; le foret entre en E(20 ; 30 ; 40) et suit le vecteur u = (1 ; 0 ; −1) jusqu'à la face inclinée](img/esp-percage-incline.svg)

**Rappel.** Dans un [triangle rectangle](../fil-3-trigonometrie/trigonometrie-triangle.md), le sinus d'un angle aigu vaut côté opposé divisé par hypoténuse. Ici, l'hypoténuse est le vecteur $\vec{u}$, et le côté opposé à l'angle entre l'axe et la face est la composante de $\vec{u}$ le long de la normale, $\lvert \vec{u} \cdot \vec{n} \rvert / \lVert \vec{n} \rVert$.

1. Donner une représentation paramétrique de l'axe du trou.
2. Calculer le point de sortie $S$ sur la face inclinée, puis la longueur percée $ES$.
3. Calculer l'angle entre l'axe et le dessus, puis entre l'axe et la face inclinée.
4. Faut-il des lamages ? Où ?

**Solution**

1. **Axe.** $M(t) = (20 + t \,; 30 \,; 40 - t)$, avec $t \geq 0$.
2. **Sortie.** Dans l'équation de la face inclinée : $2\,(20 + t) + 40 - t - 100 = t - 20 = 0$, donc $t = 20$ et $S(40 \,; 30 \,; 20)$. La longueur percée vaut $20\,\lVert \vec{u} \rVert = 20\sqrt{2} \approx 28{,}3$ mm.
3. **Angles.** Avec le dessus, de normale $(0 \,; 0 \,; 1)$ : $\sin \alpha = 1 / \sqrt{2}$, donc $\alpha = 45°$. Avec la face inclinée, de normale $(2 \,; 0 \,; 1)$ : $\vec{u} \cdot \vec{n} = 1$, donc $\sin \beta = 1 / \sqrt{10}$ et $\beta \approx 18{,}4°$.
4. **Lamages.** Les deux angles sont sous 60° : il faut un lamage à l'entrée $E$ et un autre à la sortie $S$.

::: demonstration

**Données.** Dessus $z = 40$ ; face inclinée $2x + z - 100 = 0$ ; $E(20 \,; 30 \,; 40)$ ; $\vec{u}(1 \,; 0 \,; -1)$ ; angle minimal 60°.

**On cherche.** Le point de sortie $S$, la longueur $ES$, puis les angles d'entrée et de sortie.

**Raisonnement.** Démonstration directe : intersection d'une droite et d'un plan, norme d'un vecteur, puis sinus dans le triangle rectangle formé par $\vec{u}$ et sa composante normale.

**Étape 1, l'axe.** Un point de l'axe vérifie $\vec{EM} = t\,\vec{u}$, d'où $x = 20 + t$, $y = 30$ et $z = 40 - t$.

**Étape 2, la sortie.**

:::: calcul Trouver le point S
- [3] On remplace dans l'équation de la face inclinée : $2\,(20 + t) + (40 - t) - 100 = 0$.
- [4] On regroupe : $t - 20 = 0$, donc $t = 20$, puis $S(40 \,; 30 \,; 20)$ ; on vérifie $80 + 20 - 100 = 0$.
- [1] La longueur percée vaut $t$ fois la norme de $\vec{u}$ :

  $$ES = 20\,\sqrt{1^2 + 0^2 + 1^2} = 20\sqrt{2} \approx 28{,}3$$

::::

**Étape 3, l'angle d'entrée.** D'après le rappel, le côté opposé est $\lvert \vec{u} \cdot \vec{n} \rvert / \lVert \vec{n} \rVert$ et l'hypoténuse est $\lVert \vec{u} \rVert$. Le sinus vaut donc $\lvert \vec{u} \cdot \vec{n} \rvert / (\lVert \vec{u} \rVert \, \lVert \vec{n} \rVert)$. Avec la normale $(0 \,; 0 \,; 1)$ du dessus, $\vec{u} \cdot \vec{n} = -1$ :

$$\sin \alpha = \frac{1}{\sqrt{2} \times 1} = \frac{1}{\sqrt{2}}$$

On en déduit $\alpha = 45°$.

**Étape 4, l'angle de sortie.** Avec la normale $(2 \,; 0 \,; 1)$ de la face inclinée, $\vec{u} \cdot \vec{n} = 2 - 1 = 1$ et $\lVert \vec{n} \rVert = \sqrt{5}$ :

$$\sin \beta = \frac{1}{\sqrt{2} \times \sqrt{5}} = \frac{1}{\sqrt{10}} \approx 0{,}316$$

On en déduit $\beta \approx 18{,}4°$.

**Conclusion.** Le trou sort en $S(40 \,; 30 \,; 20)$ après 28,3 mm de perçage. Il entre à 45° et sort à environ 18,4° : les deux angles sont inférieurs à 60°.

:::

```python run
from math import asin, degrees, sqrt

ENTRY = (20, 30, 40)            # mm, point E
DIRECTION = (1, 0, -1)          # vector u
TOP_NORMAL = (0, 0, 1)          # face z = 40
SLOPE_PLANE = (2, 0, 1, -100)   # a, b, c, d of the inclined face
MIN_ANGLE = 60                  # degrees, rule of the exercise


def dot(u, v):
    """Dot product of two vectors of space."""
    return sum(u_i * v_i for u_i, v_i in zip(u, v))


def angle_with_face(direction, normal):
    """Angle in degrees between a line and a plane, from the normal."""
    lengths = sqrt(dot(direction, direction) * dot(normal, normal))
    return degrees(asin(abs(dot(direction, normal)) / lengths))


def fr(value, digits=1):
    """Format a number with a French decimal comma."""
    return f"{value:.{digits}f}".replace(".", ",")


slope_normal = SLOPE_PLANE[:3]
value = dot(slope_normal, ENTRY) + SLOPE_PLANE[3]
t = -value / dot(slope_normal, DIRECTION)
exit_point = tuple(e + t * u for e, u in zip(ENTRY, DIRECTION))
length = t * sqrt(dot(DIRECTION, DIRECTION))
entry_angle = angle_with_face(DIRECTION, TOP_NORMAL)
exit_angle = angle_with_face(DIRECTION, slope_normal)
print(f"t = {t:g} ; S =", " ; ".join(f"{c:g}" for c in exit_point))
print(f"longueur percée ES = {fr(length)} mm")
print(f"angle d'entrée : {fr(entry_angle)}°")
print(f"angle de sortie : {fr(exit_angle)}°")
for name, angle in (("entrée", entry_angle), ("sortie", exit_angle)):
    print(f"lamage en {name} :", "oui" if angle < MIN_ANGLE else "non")
```

![Exercice 7, résultats à l'échelle (coupe y = 30) : le foret sort en S(40 ; 30 ; 20) pour t = 20 ; longueur percée ES = 20√2 ≈ 28,3 mm ; l'axe fait 45° avec la face supérieure (sin = 1/√2) et environ 18,4° avec la face inclinée (sin = 1/√10), tous deux sous les 60° de la règle des méthodes](img/esp-percage-incline-graphe.svg)

**Sur le graphe.**

- **Coupe.** Le plan $y = 30$ contient tout l'axe du trou, qui apparaît en vraie grandeur.
- **Angles.** L'arc vert mesure 45° à l'entrée ; l'arc rouge, environ 18,4° à la sortie, où le foret arrive presque à plat.
- **Interprétation.** À la sortie, le foret glisserait le long de la pente : c'est là que le lamage est le plus nécessaire.

**Décision : avant de percer, on taille deux lamages perpendiculaires au trou, l'un en E sur le dessus, l'autre en S sur la face inclinée.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une boîte mesure 2 dm sur 6 dm au fond et 9 dm de haut. Quelle est la plus longue baguette droite qui y entre ?
2. Donnez un vecteur normal au plan $\boldsymbol{3x - z + 7 = 0}$.
3. Écrivez l'équation du plan qui passe par $A(0 \,; 1 \,; 2)$ et qui a pour vecteur normal $(1 \,; 1 \,; 1)$.
4. À quelle distance du plan $\boldsymbol{x + 2y + 2z - 3 = 0}$ se trouve l'origine ?
5. Cette question vient du cours sur le produit scalaire. Quel est l'angle entre les vecteurs $(1 \,; 0)$ et $(1 \,; 1)$ ?

**Solution**

1. **11 dm.** 4 plus 36 plus 81 font 121, qui est le carré de 11. À revoir : [La distance : Pythagore deux fois](#la-distance-pythagore-deux-fois).
2. **(3 ; 0 ; −1).** Le y n'apparaît pas : son coefficient est 0. À revoir : le piège n°5 dans [Pièges classiques](#pieges-classiques).
3. **x + y + z − 3 = 0.** Avec les coordonnées de $A$, 0 plus 1 plus 2 font 3, donc le dernier nombre est −3. À revoir : [Équation d'un plan](#equation-d-un-plan).
4. **1.** L'origine donne −3, soit 3 sans le signe, et la longueur du vecteur normal vaut 3. À revoir : [Distance d'un point à un plan](#distance-d-un-point-a-un-plan).
5. **45°.** Le produit scalaire vaut 1 et les longueurs valent 1 et √2 : le cosinus est 1 divisé par √2. À revoir : [Produit scalaire](produit-scalaire.md).

## L'essentiel

- Dans l'espace, on ajoute une troisième coordonnée :
  - $\boldsymbol{AB = \sqrt{\Delta x^2 + \Delta y^2 + \Delta z^2}}$
  - $\boldsymbol{\vec{u} \cdot \vec{v} = x\,x' + y\,y' + z\,z'}$
- Un plan se décrit avec un point $A$ et un vecteur normal $\vec{n}(a \,; b \,; c)$ :
  - $\boldsymbol{\vec{n} \cdot \vec{AM} = 0}$
  - $\boldsymbol{a\,x + b\,y + c\,z + d = 0}$
- Distance d'un point au plan :
  - $\boldsymbol{d = \dfrac{\lvert a\,x_M + b\,y_M + c\,z_M + d \rvert}{\sqrt{a^2 + b^2 + c^2}}}$
- Partager une force entre ce qui appuie et ce qui glisse :
  - $\boldsymbol{F_\perp = \dfrac{\vec{F} \cdot \vec{n}}{\lVert \vec{n} \rVert}}$
  - $\boldsymbol{F_\parallel = \sqrt{\lVert \vec{F} \rVert^2 - F_\perp^2}}$
- À quoi cela sert : vérifier qu'un point est sur une face, mesurer une distance, orienter un perçage.
- Image mentale : une plaque traversée à angle droit par une flèche.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Distance entre deux points | $\sqrt{\Delta x^2 + \Delta y^2 + \Delta z^2}$ | Les formules, Exercice 1 |
| Lire le vecteur normal d'un plan | coefficients de $x$, $y$, $z$ | Exemple travaillé |
| Écrire l'équation d'un plan | $\vec{n} \cdot \vec{AM} = 0$ | Exercice 2 |
| Distance d'un point à un plan | $\frac{\lvert a\,x + b\,y + c\,z + d \rvert}{\lVert \vec{n} \rVert}$ | Exemple travaillé |
| Plan passant par trois points | $\vec{n} \cdot \vec{AB} = 0$ et $\vec{n} \cdot \vec{AC} = 0$ | Exercice 3 |
| Point où une droite perce un plan | $M(t)$ remplacé dans l'équation | Exercice 4 |
| Projeté orthogonal et symétrique | droite $M + t\,\vec{n}$, puis milieu | Exercice 5 |
| Partager une force sur un appui | projection sur $\vec{n}$, puis Pythagore | Exercice 6 |
| Angle entre une droite et un plan | $\sin \theta = \lvert \vec{u} \cdot \vec{n} \rvert / (\lVert \vec{u} \rVert \lVert \vec{n} \rVert)$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Programme de spécialité de mathématiques de terminale générale*](https://eduscol.education.gouv.fr/sites/default/files/document/spe246annexe1158907pdf-84159.pdf) : démonstrations de l'équation d'un plan et du projeté orthogonal.
- [Jean-Philippe Préaux, *Géométrie du plan et de l'espace*, cours de classe préparatoire, site d'Aix-Marseille Université](https://www.i2m.univ-amu.fr/perso/jean-philippe.preaux/PDFbcpst/Beamer_Geometrie_VS.pdf) : distance entre deux points de l'espace.

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Vecteurs, droites et plans de l'espace : le cours en vidéo](https://youtu.be/EoT48VtnUJ4)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Reconnaître une base de l'espace](https://youtu.be/5a9pE6XQna4)
- [YouTube — équation cartésienne d'un plan, terminale](https://www.youtube.com/results?search_query=%C3%A9quation+cart%C3%A9sienne+plan+vecteur+normal+terminale)
- [YouTube — distance d'un point à un plan](https://www.youtube.com/results?search_query=distance+d%27un+point+%C3%A0+un+plan+terminale)
- [YouTube — vecteurs de l'espace, coordonnées](https://www.youtube.com/results?search_query=vecteurs+de+l%27espace+coordonn%C3%A9es+terminale)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
