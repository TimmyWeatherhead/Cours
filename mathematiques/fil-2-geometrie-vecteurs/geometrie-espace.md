---
id: Timmy-MAT-GEO-GESP-001
titre: Géométrie dans l'espace : vecteurs normaux et équations de plans
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, espace, plan, vecteur normal, équation de plan, distance, 3D]
ordre: 5
resume: Dans l'espace, chaque point a trois cotes (x ; y ; z), comme sur une machine-outil. Un plan entier se décrit par un point et une seule flèche perpendiculaire, le vecteur normal n, et son équation ax + by + cz + d = 0 sert à tester un point, mesurer une distance ou décomposer un effort sur un appui.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Vient de** : [produit scalaire](produit-scalaire.md) · [repères et vecteurs](reperes-vecteurs.md) · [Pythagore](pythagore-controle-equerre.md) · **Sert à** : [matrices et rotations](matrices-rotations.md), [changement de base](changement-de-base-complexes.md), [torseurs et statique](torseurs-statique.md), [algèbre linéaire](algebre-lineaire.md)

> **Programme officiel** · Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · géométrie dans l'espace : vecteurs, droites et plans ; produit scalaire dans l'espace et orthogonalité ; vecteur normal à un plan, équation cartésienne d'un plan, projeté orthogonal d'un point sur un plan et distance

# Ce que la notion représente

## Une troisième cote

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

Tout ce qui a été vu dans le plan continue de marcher : un vecteur a trois coordonnées (arrivée moins départ), on additionne composante par composante, et le produit scalaire gagne un troisième terme : $x\,x' + y\,y' + z\,z'$.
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
Une surface d'appui, une face usinée, un plan de joint : ce sont des **plans**. Pour en décrire un, il suffit d'un point $A$ du plan et d'une flèche $\vec{n}$ perpendiculaire au plan, le **vecteur normal**.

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
Dans le plan, le point $H$ d'une droite le plus proche d'un point $M$ est le pied de la perpendiculaire à la droite passant par $M$ ; la distance de $M$ à la droite est $MH$. Ce point $H$ prendra en Première le nom de **projeté orthogonal** de $M$ sur la droite.

Dans l'espace, c'est pareil avec un plan. Pour l'appui de l'exemple travaillé, le pied de la perpendiculaire au plan passant par le point $B(3 \,; 0 \,; 2)$ est $H(2 \,; 0{,}5 \,; 1{,}5)$, et un comparateur mesure $BH \approx 1{,}22$ cm. Ce calcul se fait en Terminale.
:::

::: niveau Première
En Première, $\vec{n} \cdot \vec{AM}$ est la longueur de l'ombre de $\vec{AM}$ sur la direction de $\vec{n}$, multipliée par $\lVert \vec{n} \rVert$ (au signe près). Cette ombre est la distance $MH$ de $M$ au plan.

Dans l'exemple travaillé (Terminale), $\vec{n} \cdot \vec{AB} = 3$ et $\lVert \vec{n} \rVert = \sqrt{6}$ :

$$d(B, P) = \frac{3}{\sqrt{6}} \approx 1{,}22 \text{ cm}$$

:::

::: niveau Terminale
Si $M$ n'est pas dans le plan, $\vec{n} \cdot \vec{AM}$ n'est plus nul : il mesure de combien $M$ dépasse du plan, dans la direction de $\vec{n}$. Pris en valeur absolue et divisé par la longueur de $\vec{n}$, c'est la **distance** de $M$ au plan, celle qu'un comparateur mesurerait perpendiculairement à la surface.
:::

```mermaid
flowchart TB
    E["Espace : 3 cotes<br/>(x ; y ; z)"] --> D["Distance :<br/>Pythagore à 3 carrés"]
    E --> P["Plan : point A<br/>+ vecteur normal n"]
    P --> Q["Équation :<br/>ax + by + cz + d = 0"]
    Q --> T["Tester un point"]
    Q --> H["Distance<br/>point-plan"]
    Q --> F["Décomposer<br/>un effort"]
```

> **À retenir** : un point et une flèche perpendiculaire **définissent tout le plan**. Les coefficients $a$, $b$, $c$ de l'équation **sont** les coordonnées du vecteur normal.

::: facile
Un point est en dehors du plan.
On calcule sa distance au plan.
On utilise le vecteur normal et le produit scalaire.
Un comparateur mesure cette distance.
:::

# Les formules

## Distance entre deux points de l'espace

$$AB = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2 + (z_B - z_A)^2}$$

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

où $d$ se calcule en écrivant que $A$ vérifie l'équation.

**Ce que cela représente.**

- **Données.** Sur le dessin, le plan est une plaque ; $\vec{n}$ est planté dedans à angle droit, en $A$.
- **Méthode.** Le vecteur $\vec{AM}$ reste couché dans la plaque, donc orthogonal à $\vec{n}$ : $\vec{n} \cdot \vec{AM} = 0$.
- **Résultat.** Un point $B$ au-dessus de la plaque donne $\vec{n} \cdot \vec{AB} > 0$.
- **Interprétation.** Le signe de $\vec{n} \cdot \vec{AM}$ dit de quel côté du plan se trouve $M$.

![Un plan, son vecteur normal n en A, un vecteur AM couché dans le plan (angle droit avec n) et un point B hors du plan](img/esp-plan.svg)

## Distance d'un point à un plan

$$d(M, P) = \frac{\lvert \vec{n} \cdot \vec{AM} \rvert}{\lVert \vec{n} \rVert} = \frac{\lvert a\,x_M + b\,y_M + c\,z_M + d \rvert}{\sqrt{a^2 + b^2 + c^2}}$$

**Ce que cela représente.**

- **Données.** Un point $M$ hors du plan ; $H$ est son **projeté orthogonal** sur le plan.
- **Méthode.** On projette $\vec{AM}$ sur la direction de $\vec{n}$ : l'ombre obtenue est le segment $[MH]$, perpendiculaire au plan, et $MH = \lvert \vec{n} \cdot \vec{AM} \rvert / \lVert \vec{n} \rVert$.
- **Résultat.** Pour l'exemple travaillé, $d = 3/\sqrt{6} \approx 1{,}22$.
- **Interprétation.** La distance au plan est la longueur $MH$, celle que mesure un comparateur.

![Le point M au-dessus du plan, le pied H de la perpendiculaire, et la distance MH, ombre de AM sur la direction de n](img/esp-distance-plan.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $(x \,; y \,; z)$ | coordonnées dans l'espace | cotes X, Y, Z de la commande numérique |
| $\vec{n}(a \,; b \,; c)$ | vecteur normal au plan | direction de broche perpendiculaire à une face |
| $a\,x + b\,y + c\,z + d$ | nul dans le plan, signé hors du plan | test d'un point palpé |
| $\frac{\lvert \cdots \rvert}{\lVert \vec{n} \rVert}$ | distance au plan | écart de planéité, surépaisseur |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Produit scalaire :<br/>projeter"] --> N["Espace : plans,<br/>normales, distances"]
    N --> M["Matrices :<br/>tourner les objets"]
    N --> C["Changement de base"]
    M --> T["Torseurs, statique 3D,<br/>FAO 5 axes (BUT)"]
```

Le [produit scalaire](produit-scalaire.md) savait dire « perpendiculaire » dans le plan ; l'espace en fait **l'outil qui décrit les surfaces**. Toute face plane d'une pièce est un plan de la géométrie : surface d'appui, plan d'usinage, plan de joint.

La distance à un plan est la cote que mesure un comparateur, et la décomposition d'un effort sur un appui est le premier calcul de mise en position. Les [matrices](matrices-rotations.md) apprendront ensuite à **tourner** ces plans, et les [torseurs](torseurs-statique.md) à écrire l'équilibre d'une pièce en 3D.

# Exemple travaillé

**La surface d'appui d'une pièce a pour équation $2x - y + z - 5 = 0$ (cotes en cm). Le point $A(1 \,; 0 \,; 3)$ est-il sur l'appui ? À quelle distance de l'appui se trouve le point $B(3 \,; 0 \,; 2)$ ?**

**Étape 1, lire le vecteur normal.** Les coefficients de $x$, $y$, $z$ donnent $\vec{n}(2 \,; -1 \,; 1)$, de longueur

$$\lVert \vec{n} \rVert = \sqrt{4 + 1 + 1} = \sqrt{6}$$

**Étape 2, tester $A$.**

$$2 \times 1 - 0 + 3 - 5 = 0$$

$A$ vérifie l'équation : il est sur l'appui.

**Étape 3, distance de $B$.** On remplace les coordonnées de $B$ dans l'équation :

$$2 \times 3 - 0 + 2 - 5 = 3$$

$$d(B, P) = \frac{\lvert 3 \rvert}{\sqrt{6}} \approx 1{,}22 \text{ cm}$$

**Étape 4, le pied de la perpendiculaire.** On recule de $B$ dans la direction de $\vec{n}$ de

$$\frac{3}{6} = 0{,}5$$

fois $\vec{n}$ :

$$H = B - 0{,}5\,\vec{n} = (3 - 1 \,; 0 + 0{,}5 \,; 2 - 0{,}5) = (2 \,; 0{,}5 \,; 1{,}5)$$

Vérification : $2 \times 2 - 0{,}5 + 1{,}5 - 5 = 0$, $H$ est bien sur l'appui.

![Le plan 2x − y + z − 5 = 0 dessiné en perspective, le point A(1 ; 0 ; 3) sur le plan, le point B(3 ; 0 ; 2) au-dessus, son projeté H(2 ; 0,5 ; 1,5) et la distance BH ≈ 1,22](img/esp-graphe-ex.svg)

**Sur le graphe.**

- **Plan.** Il est tracé à partir de son équation : $z = 5 - 2x + y$.
- **Parallèles.** Le vecteur normal en $A$ et le segment $[BH]$ ont la même direction.
- **Interprétation.** La distance se mesure dans la direction de $\vec{n}$ : $H$ est sur la plaque, à $\approx 1{,}22$ cm de $B$.

# Pièges classiques

> **Piège classique** : chercher « le » vecteur normal. Tous les multiples $k\,\vec{n}$ (avec $k \neq 0$) sont des normales valables : le plan $2x - y + z - 5 = 0$ a pour normales $(2 \,; -1 \,; 1)$, $(4 \,; -2 \,; 2)$, $(-2 \,; 1 \,; -1)$… On en choisit un et on reste cohérent.

> **Piège n°2** : confondre un vecteur **du** plan et le vecteur **normal**. Un vecteur couché dans le plan vérifie $\vec{u} \cdot \vec{n} = 0$ : il est perpendiculaire à $\vec{n}$, il ne lui est pas égal.

> **Piège n°3** : oublier la valeur absolue ou la division par $\lVert \vec{n} \rVert$ dans la distance. Le nombre $a\,x + b\,y + c\,z + d$ est signé (il dit de quel côté du plan on est) et dépend de la longueur de $\vec{n}$ ; la distance, elle, est positive et ne dépend pas du choix de $\vec{n}$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La longueur d'une barre de structure

**Difficulté : 1/5**

Sur la maquette d'une charpente métallique, deux nœuds ont pour coordonnées $A(0 \,; 0 \,; 0)$ et $B(2 \,; 3 \,; 6)$, en mètres. On veut couper la barre $[AB]$ et repérer son milieu pour y souder un gousset.

1. Calculer les coordonnées du vecteur $\vec{AB}$.
2. Calculer la longueur de la barre.
3. Donner les coordonnées du milieu $I$ de $[AB]$.

**Solution**

1. **Vecteur.** Arrivée moins départ : $\vec{AB} = (2 - 0 \,; 3 - 0 \,; 6 - 0) = (2 \,; 3 \,; 6)$.
2. **Longueur.** $AB = \sqrt{2^2 + 3^2 + 6^2} = \sqrt{49} = 7$ m.
3. **Milieu.** On fait la moyenne de chaque cote : $I(1 \,; 1{,}5 \,; 3)$.

::: demonstration

**Données.** $A(0 \,; 0 \,; 0)$ et $B(2 \,; 3 \,; 6)$, en mètres.

**On cherche.** Le vecteur $\vec{AB}$, la longueur $AB$ et le milieu $I$.

**Raisonnement.** Démonstration directe : on applique la formule de la distance dans l'espace, puis celle du milieu.

**Étape 1.** Les coordonnées de $\vec{AB}$ sont les différences des cotes : $(2 \,; 3 \,; 6)$.

**Étape 2.** La longueur est la racine de la somme des carrés :

$$AB = \sqrt{2^2 + 3^2 + 6^2} = \sqrt{4 + 9 + 36} = \sqrt{49} = 7$$

**Étape 3.** Le milieu a pour cotes les moyennes de celles de $A$ et de $B$ : $x_I = 1$, $y_I = 1{,}5$ et $z_I = 3$.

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

Un plan d'usinage passe par $A(1 \,; 2 \,; 0)$ et a pour vecteur normal $\vec{n}(1 \,; 0 \,; 3)$.

1. Donner son équation.
2. Le point $B(4 \,; 5 \,; 1)$ est-il dans le plan ? Sinon, à quelle distance ?

**Solution**

1. **Équation.** Avec $\vec{AM} = (x - 1 \,; y - 2 \,; z)$ :

   $$\vec{n} \cdot \vec{AM} = (x - 1) + 0 \times (y - 2) + 3z = 0$$

   $$x + 3z - 1 = 0$$

2. **Test, puis distance.**

   $$4 + 3 \times 1 - 1 = 6 \neq 0$$

   $B$ n'est pas dans le plan. Sa distance :

   $$d = \frac{6}{\sqrt{1 + 0 + 9}} = \frac{6}{\sqrt{10}} \approx 1{,}90$$

   Le nombre 6 est positif : $B$ est du côté vers lequel pointe $\vec{n}$. Son projeté est $H = B - 0{,}6\,\vec{n} = (3{,}4 \,; 5 \,; -0{,}8)$.

::: demonstration

**Données.** $A(1 \,; 2 \,; 0)$, $\vec{n}(1 \,; 0 \,; 3)$, $B(4 \,; 5 \,; 1)$.

**Raisonnement.** Démonstration directe : le vecteur normal donne l'équation du plan, puis la distance et le projeté du point.

Un point $M(x \,; y \,; z)$ est dans le plan si $\vec{n} \cdot \vec{AM} = 0$, avec $\vec{AM} = (x - 1 \,; y - 2 \,; z)$ :

$$1 \times (x - 1) + 0 \times (y - 2) + 3 \times z = 0$$

On développe :

$$x + 3z - 1 = 0$$

On remplace les coordonnées de $B$ dans le membre de gauche :

$$4 + 3 \times 1 - 1 = 6$$

Le résultat n'est pas nul : $B$ n'est pas dans le plan. On divise sa valeur absolue par la norme de $\vec{n}$ :

$$d = \frac{6}{\sqrt{1^2 + 0^2 + 3^2}} = \frac{6}{\sqrt{10}} \approx 1{,}90$$

Le projeté s'obtient en reculant de $B$ de $\frac{6}{10}$ fois $\vec{n}$ :

$$H = (4 - 0{,}6 \,; 5 \,; 1 - 1{,}8) = (3{,}4 \,; 5 \,; -0{,}8)$$

**Conclusion.** Le plan a pour équation $x + 3z - 1 = 0$ ; $B$ n'y est pas, il est à $\approx 1{,}90$ du plan, de projeté $H(3{,}4 \,; 5 \,; -0{,}8)$.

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
print(f"distance = {distance:.2f} ; H = ({foot_text})".replace(".", ","))
```

![Le plan x + 3z − 1 = 0 en perspective (parallèle à l'axe des y), le point A, le point B(4 ; 5 ; 1) et son projeté H(3,4 ; 5 ; −0,8) ; BH ≈ 1,90](img/esp-graphe-ex1.svg)

**Sur le graphe.**

- **Plan.** L'équation ne contient pas $y$ : le plan est « debout » le long de l'axe des $y$, comme une tôle inclinée.
- **Segment.** $[BH]$ est parallèle au vecteur normal et mesure $\approx 1{,}90$.
- **Interprétation.** $B$ est à $\approx 1{,}90$ du plan, du côté où pointe $\vec{n}$.

## Exercice 3 — Quatre points palpés sont-ils dans un même plan ?

**Difficulté : 3/5**

Un palpeur mesure le dessus d'une plaque en quatre points (cotes en mm) : $A(0 \,; 0 \,; 10)$, $B(100 \,; 0 \,; 10{,}05)$, $C(0 \,; 80 \,; 10{,}04)$ et $D(100 \,; 80 \,; 10{,}09)$.

1. Trouver un vecteur normal $\vec{n}(a \,; b \,; c)$ au plan $(ABC)$ en écrivant $\vec{n} \cdot \vec{AB} = 0$ et $\vec{n} \cdot \vec{AC} = 0$.
2. Écrire l'équation du plan $(ABC)$. Le point $D$ est-il dans ce plan ?
3. La plaque est-elle parallèle à la table ($z = 10$) ? Quel est l'écart maximal ?

**Solution**

1. **Deux conditions d'orthogonalité.** $\vec{AB} = (100 \,; 0 \,; 0{,}05)$ et $\vec{AC} = (0 \,; 80 \,; 0{,}04)$.

   $$100\,a + 0{,}05\,c = 0 \qquad 80\,b + 0{,}04\,c = 0$$

   On choisit $c = 2\,000$ : alors $a = -1$ et $b = -1$, soit $\vec{n}(-1 \,; -1 \,; 2\,000)$.

2. **Équation.** On écrit $-x - y + 2\,000\,z + d = 0$, et $A$ vérifie l'équation : $20\,000 + d = 0$, donc $d = -20\,000$.

   $$-x - y + 2\,000\,z - 20\,000 = 0$$

   Pour $D$ :

   $$-100 - 80 + 2\,000 \times 10{,}09 - 20\,000 = -180 + 20\,180 - 20\,000 = 0$$

   $D$ est dans le plan : les quatre points sont **coplanaires**, la face est plane (aux erreurs de mesure près).

3. **Parallélisme.** Le plan n'est pas horizontal : sa normale n'est pas verticale, car $a$ et $b$ ne sont pas nuls.

   Il monte de 0,05 mm sur 100 mm en X et de 0,04 mm sur 80 mm en Y. L'écart maximal avec $z = 10$ est au coin $D$ : **0,09 mm**.

::: demonstration

**Données.** $A(0 \,; 0 \,; 10)$, $B(100 \,; 0 \,; 10{,}05)$, $C(0 \,; 80 \,; 10{,}04)$, $D(100 \,; 80 \,; 10{,}09)$, en mm.

**Raisonnement.** Démonstration directe : deux produits scalaires nuls donnent un vecteur normal, puis on teste le quatrième point dans l'équation du plan.

On calcule deux vecteurs du plan :

$$\vec{AB} = (100 \,; 0 \,; 0{,}05) \qquad \vec{AC} = (0 \,; 80 \,; 0{,}04)$$

Le vecteur normal est orthogonal à chacun ; on écrit les deux produits scalaires nuls :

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
print(f"D donne {abs(value_at_d):.0f} ; écart maxi : {max_gap:.2f} mm".replace(".", ","))
```

![Les quatre points palpés et le plan qui les contient, avec les hauteurs exagérées 1 000 fois : le plan monte de 0,05 mm en X et de 0,04 mm en Y ; écart de 0,09 mm au coin D](img/esp-graphe-ex2.svg)

**Sur le graphe.**

- **Échelle.** Les hauteurs sont exagérées 1 000 fois pour rendre l'inclinaison visible.
- **Points.** Les quatre points tombent exactement sur la même plaque inclinée.
- **Interprétation.** La face est plane mais pas parallèle à la table ; le plus grand écart, 0,09 mm, est au coin $D$.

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

**Raisonnement.** Démonstration directe : on injecte la représentation paramétrique dans l'équation du plan, puis on teste la colinéarité de deux vecteurs.

**Étape 1.** Un point de l'axe vérifie $\vec{PM} = t\,\vec{u}$, d'où $x = t$, $y = t$ et $z = 10 - 4t$.

**Étape 2.** Ce point est sur la face quand ses cotes vérifient l'équation :

$$t + t + 2\,(10 - 4t) - 8 = 12 - 6t = 0$$

On trouve $t = 2$, puis $I(2 \,; 2 \,; 2)$. On vérifie : $2 + 2 + 4 - 8 = 0$.

**Étape 3.** Si $\vec{u}$ était colinéaire à $\vec{n}(1 \,; 1 \,; 2)$, il existerait $k$ avec $\vec{u} = k\,\vec{n}$. La première cote donne $k = 1$, la troisième $k = -2$ : c'est impossible.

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

On veut connaître la distance mesurée, le point visé et le symétrique de $M$ par rapport à la face, utile pour placer un miroir de renvoi.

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

**Étape 1.** La formule de la distance d'un point à un plan donne :

$$d = \frac{\lvert 2 \times 5 + 4 + 2 \times 5 - 6 \rvert}{\sqrt{2^2 + 1^2 + 2^2}} = \frac{18}{3} = 6$$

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
- **Interprétation.** $H$ est le milieu de $[MM']$ : un miroir posé sur la face renverrait l'image de $M$ en $M'$.

## Exercice 6 — Effort d'usinage sur un appui plan incliné

**Difficulté : 4/5**

**Énoncé.** Une pièce repose sur un appui plan d'équation $x + 2y + 2z - 6 = 0$ (cotes en dm). Le vecteur normal $\vec{n}(1 \,; 2 \,; 2)$ est orienté vers l'appui : une composante selon $+\vec{n}$ plaque la pièce contre lui. L'effort d'usinage vaut $\vec{F}(300 \,; 600 \,; 0)$ N.

![Une pièce posée sur un appui plan incliné, le vecteur normal n orienté vers l'appui, et l'effort d'usinage F appliqué sur la pièce](img/esp-appui.svg)

1. Calculer $\lVert \vec{n} \rVert$ et $\lVert \vec{F} \rVert$.
2. Calculer la composante de $\vec{F}$ perpendiculaire à l'appui, puis la composante qui glisse dans le plan de l'appui.
3. Le frottement pièce/appui a un coefficient $f = 0{,}15$ : l'effort tangentiel retenu par frottement vaut au plus $f$ fois l'effort normal total. Quel effort de bridage normal faut-il ajouter pour que la pièce ne glisse pas ?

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

3. **Non-glissement.** Avec un bridage normal $F_b$, il faut

   $$F_\parallel \leq 0{,}15 \times (500 + F_b) \quad \text{donc} \quad F_b \geq \frac{\sqrt{200\,000}}{0{,}15} - 500 \approx 2\,481 \text{ N}$$

::: demonstration

**Données.** Appui $x + 2y + 2z - 6 = 0$, $\vec{n}(1 \,; 2 \,; 2)$ ; $\vec{F}(300 \,; 600 \,; 0)$ N ; $f = 0{,}15$.

**Raisonnement.** Démonstration directe : le produit scalaire avec le vecteur normal donne la composante normale, Pythagore la tangentielle, puis l'inéquation du frottement donne le bridage.

On calcule les normes :

$$\lVert \vec{n} \rVert = \sqrt{1 + 4 + 4} = 3 \qquad \lVert \vec{F} \rVert^2 = 300^2 + 600^2 = 450\,000$$

La composante normale est le produit scalaire divisé par la norme de $\vec{n}$ :

$$F_\perp = \frac{300 \times 1 + 600 \times 2 + 0 \times 2}{3} = \frac{1\,500}{3} = 500$$

La composante tangentielle complète le triangle rectangle :

$$F_\parallel = \sqrt{450\,000 - 500^2} = \sqrt{200\,000} \approx 447$$

La pièce ne glisse pas si le frottement retient l'effort tangentiel :

$$F_\parallel \leq 0{,}15 \times (500 + F_b)$$

On divise par 0,15, puis on retire 500 :

$$F_b \geq \frac{\sqrt{200\,000}}{0{,}15} - 500 \approx 2\,481$$

**Conclusion.** Composante normale 500 N, tangentielle $\approx 447$ N ; il faut un bridage normal d'au moins $\approx 2\,481$ N, soit environ 2,5 kN.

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
print(f"bridage mini (f = 0,15) : {clamping:.0f} N")
```

![L'effort F = (300 ; 600 ; 0) décomposé en perspective au point (2 ; 1 ; 1) de l'appui : composante normale de 500 N le long de n, composante tangentielle de ≈ 447 N couchée dans le plan](img/esp-graphe-ex3.svg)

**Sur le graphe.**

- **Rectangle.** L'effort (bleu) en est la diagonale : un côté le long de $\vec{n}$ (vert, 500 N, repris par l'appui), l'autre couché dans l'appui (orange, $\approx 447$ N, qui fait glisser).
- **Pythagore.** $500^2 + 447^2 \approx 450\,000 = \lVert \vec{F} \rVert^2$.
- **Interprétation.** La composante qui fait glisser est presque aussi grande que celle qui plaque la pièce.

**Décision : l'appui seul ne tient pas la pièce ($\approx 447$ N de glissement contre 75 N de frottement possible) ; on prévoit un bridage normal d'au moins 2,5 kN, ou mieux une butée qui reprend directement l'effort tangentiel.**

## Exercice 7 — Un perçage incliné à travers un bloc (exercice pivot : gamme d'usinage)

**Difficulté : 5/5**

**Énoncé.** Un bloc d'acier, coté en mm, est limité par le dessus $z = 40$, le fond $z = 0$ et une face inclinée d'équation $2x + z - 100 = 0$. Un trou de graissage entre par le dessus en $E(20 \,; 30 \,; 40)$ et suit le vecteur directeur $\vec{u}(1 \,; 0 \,; -1)$ jusqu'à la face inclinée.

Le bureau des méthodes impose une règle : un foret ne doit ni attaquer ni quitter une face sous un angle inférieur à 60°, sinon il dérape. Il faut alors usiner d'abord un lamage, petite surface plane perpendiculaire à l'axe.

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

**Étape 3, l'angle d'entrée.** Le côté opposé est $\lvert \vec{u} \cdot \vec{n} \rvert / \lVert \vec{n} \rVert$ et l'hypoténuse $\lVert \vec{u} \rVert$. Avec la normale $(0 \,; 0 \,; 1)$ du dessus, $\vec{u} \cdot \vec{n} = -1$ :

$$\sin \alpha = \frac{\lvert \vec{u} \cdot \vec{n} \rvert}{\lVert \vec{u} \rVert \, \lVert \vec{n} \rVert} = \frac{1}{\sqrt{2}}$$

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
MIN_ANGLE = 60                  # degrees, workshop rule


def dot(u, v):
    """Dot product of two vectors of space."""
    return sum(u_i * v_i for u_i, v_i in zip(u, v))


def angle_with_face(direction, normal):
    """Angle in degrees between a line and a plane, from the normal."""
    ratio = abs(dot(direction, normal)) / sqrt(dot(direction, direction) * dot(normal, normal))
    return degrees(asin(ratio))


def fr(value, digits=1):
    """Format a number with a French decimal comma."""
    return f"{value:.{digits}f}".replace(".", ",")


slope_normal = SLOPE_PLANE[:3]
t = -(dot(slope_normal, ENTRY) + SLOPE_PLANE[3]) / dot(slope_normal, DIRECTION)
exit_point = tuple(e + t * u for e, u in zip(ENTRY, DIRECTION))
length = t * sqrt(dot(DIRECTION, DIRECTION))
entry_angle = angle_with_face(DIRECTION, TOP_NORMAL)
exit_angle = angle_with_face(DIRECTION, slope_normal)
print(f"t = {t:g} ; S =", " ; ".join(f"{c:g}" for c in exit_point))
print(f"longueur percée ES = {fr(length)} mm")
print(f"angle d'entrée : {fr(entry_angle)}° ; angle de sortie : {fr(exit_angle)}°")
for name, angle in (("entrée", entry_angle), ("sortie", exit_angle)):
    print(f"lamage en {name} :", "oui" if angle < MIN_ANGLE else "non")
```

![Exercice 7, résultats à l'échelle (coupe y = 30) : le foret sort en S(40 ; 30 ; 20) pour t = 20 ; longueur percée ES = 20√2 ≈ 28,3 mm ; l'axe fait 45° avec la face supérieure (sin = 1/√2) et environ 18,4° avec la face inclinée (sin = 1/√10), tous deux sous les 60° de la règle des méthodes](img/esp-percage-incline-graphe.svg)

**Sur le graphe.**

- **Coupe.** Le plan $y = 30$ contient tout l'axe du trou, qui apparaît en vraie grandeur.
- **Angles.** L'arc vert mesure 45° à l'entrée ; l'arc rouge, environ 18,4° à la sortie, où le foret arrive presque à plat.
- **Interprétation.** À la sortie, le foret glisserait le long de la pente : c'est là que le lamage est le plus nécessaire.

**Décision : on prévoit dans la gamme deux lamages perpendiculaires à l'axe, l'un en E sur le dessus, l'autre en S sur la face inclinée, avant de percer le trou de 28,3 mm.**

# Ce qu'il faut retenir

- Dans l'espace, on ajoute une troisième cote :
  - $\boldsymbol{AB = \sqrt{\Delta x^2 + \Delta y^2 + \Delta z^2}}$
  - $\boldsymbol{\vec{u} \cdot \vec{v} = x\,x' + y\,y' + z\,z'}$
- Un plan = un point $A$ + un vecteur normal $\vec{n}(a \,; b \,; c)$ :
  - $\boldsymbol{\vec{n} \cdot \vec{AM} = 0}$
  - $\boldsymbol{a\,x + b\,y + c\,z + d = 0}$
- Distance d'un point au plan :
  - $\boldsymbol{d = \dfrac{\lvert a\,x_M + b\,y_M + c\,z_M + d \rvert}{\sqrt{a^2 + b^2 + c^2}}}$
- Décomposer un effort sur un appui :
  - $\boldsymbol{F_\perp = \dfrac{\vec{F} \cdot \vec{n}}{\lVert \vec{n} \rVert}}$
  - $\boldsymbol{F_\parallel = \sqrt{\lVert \vec{F} \rVert^2 - F_\perp^2}}$
- Image mentale : une plaque traversée à angle droit par une flèche.
- En GMP : surfaces d'appui, palpage et planéité, mise en position, direction d'outil.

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
| Décomposer un effort sur un appui | projection sur $\vec{n}$, puis Pythagore | Exercice 6 |
| Angle entre une droite et un plan | $\sin \theta = \lvert \vec{u} \cdot \vec{n} \rvert / (\lVert \vec{u} \rVert \lVert \vec{n} \rVert)$ | Exercice 7 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Vecteurs, droites et plans de l'espace : le cours en vidéo](https://youtu.be/EoT48VtnUJ4)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Reconnaître une base de l'espace](https://youtu.be/5a9pE6XQna4)
- [YouTube — équation cartésienne d'un plan, terminale](https://www.youtube.com/results?search_query=%C3%A9quation+cart%C3%A9sienne+plan+vecteur+normal+terminale)
- [YouTube — distance d'un point à un plan](https://www.youtube.com/results?search_query=distance+d%27un+point+%C3%A0+un+plan+terminale)
- [YouTube — vecteurs de l'espace, coordonnées](https://www.youtube.com/results?search_query=vecteurs+de+l%27espace+coordonn%C3%A9es+terminale)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
