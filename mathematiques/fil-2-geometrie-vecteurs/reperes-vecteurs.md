---
id: Timmy-MAT-GEO-RVEC-001
titre: Repères, coordonnées et vecteurs : le plan cartésien
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, repère, coordonnées, vecteurs, Chasles, colinéarité, commande numérique]
ordre: 3
resume: Un repère donne une adresse à chaque point, un vecteur décrit un déplacement. La relation de Chasles enchaîne les déplacements, Pythagore donne leur longueur, et la colinéarité teste un alignement : c'est le langage des programmes de commande numérique.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Vient de** : [Pythagore](pythagore-controle-equerre.md) · [Thalès](thales-mise-a-lechelle.md) · **Sert à** : [produit scalaire](produit-scalaire.md), [géométrie dans l'espace](geometrie-espace.md), [matrices et rotations](matrices-rotations.md), [torseurs et statique](torseurs-statique.md)

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · géométrie : vecteurs du plan, coordonnées dans un repère orthonormé, norme, somme et relation de Chasles, produit par un réel, colinéarité et déterminant de deux vecteurs, milieu et distance

# Ce que la notion représente

## Un repère donne une adresse à chaque point

Sur une fraiseuse à commande numérique, la table se déplace selon deux axes perpendiculaires, X et Y. On choisit un point zéro, l'**origine** $O$. Chaque position de l'outil se repère alors par deux nombres : la cote en X et la cote en Y.

<!-- zone-niveau repere-adresse : 3ème → Seconde -->
::: niveau 3ème
Le point $M(120 \,; 45)$ a pour **abscisse** 120 et pour **ordonnée** 45 : on avance de 120 mm sur l'axe X, puis de 45 mm sur l'axe Y. Un **repère**, c'est une origine et deux axes gradués : chaque point reçoit deux nombres, ses **coordonnées**, comme une adresse.
:::

::: niveau Seconde
Le point $M(120 \,; 45)$ est à 120 mm de l'origine selon X et à 45 mm selon Y. Un **repère**, c'est cela : une origine, deux axes gradués, et chaque point reçoit une adresse.
:::

::: facile
Une machine déplace son outil sur 2 axes : X et Y.
On choisit un point de départ : l'**origine** $O$.
Chaque point a 2 nombres : ses **coordonnées**.
Ces 2 nombres sont comme l'adresse du point.
:::

## Un vecteur est un déplacement

<!-- zone-niveau vecteur-deplacement : 3ème → Seconde -->
::: niveau 3ème
Pour aller de $A(20 \,; 15)$ à $B(90 \,; 75)$, l'outil avance en X puis monte en Y. On calcule chaque écart : arrivée moins départ.

$$90 - 20 = 70 \qquad 75 - 15 = 60$$

Ce glissement est une **translation**, dessinée par une flèche de $A$ vers $B$. En Seconde, cette flèche s'appelle un **vecteur**, noté $\vec{AB}$.

La longueur $AB$ se calcule avec Pythagore : les écarts 70 et 60 sont les côtés de l'angle droit, et $AB$ est l'hypoténuse.

$$AB = \sqrt{70^2 + 60^2} = \sqrt{8\,500} \approx 92{,}2 \text{ mm}$$

:::

::: niveau Seconde
Aller de $A$ à $B$, c'est avancer d'une certaine quantité en X et d'une certaine quantité en Y. Ce déplacement est le **vecteur** $\vec{AB}$ ; on le dessine comme une flèche. Ses coordonnées sont les **différences** de coordonnées : arrivée moins départ.

Un vecteur ne dépend pas du point de départ : « avancer de 70 en X et monter de 60 en Y » est le même déplacement, qu'on parte de $A$ ou d'ailleurs.

La **longueur** de ce déplacement (sa **norme**) se calcule avec Pythagore : les deux écarts $\Delta x$ et $\Delta y$ sont les côtés d'un triangle rectangle dont le déplacement est l'hypoténuse.
:::

::: facile
On va du point $A$ au point $B$.
Ce déplacement s'appelle un **vecteur**.
On le dessine avec une flèche.
Ses coordonnées : arrivée moins départ.
Sa longueur s'appelle la **norme**.
:::

## Enchaîner des déplacements : la relation de Chasles

<!-- zone-niveau chasles-bout-a-bout : 3ème → Seconde -->
::: niveau 3ème
L'outil avance de 30 en X et 40 en Y pour aller de $A$ à $B$, puis de $-10$ en X et 25 en Y pour aller de $B$ à $C$.

Au total, il a avancé de $30 + (-10) = 20$ en X et de $40 + 25 = 65$ en Y : c'est le trajet direct de $A$ à $C$. En Seconde, cette règle s'appelle la **relation de Chasles**.
:::

::: niveau Seconde
Aller de $A$ à $B$, puis de $B$ à $C$, revient à aller de $A$ à $C$. On met les flèches **bout à bout**, la fin de l'une au début de la suivante, et on additionne leurs coordonnées. C'est exactement ce que fait une machine qui exécute un programme ligne par ligne.
:::

::: facile
On va de $A$ à $B$, puis de $B$ à $C$.
C'est comme aller de $A$ à $C$.
On met les flèches bout à bout.
C'est la **relation de Chasles**.
:::

## Deux vecteurs de même direction : la colinéarité

<!-- zone-niveau colinearite-multiple : 3ème → Seconde -->
::: niveau 3ème
Un déplacement de 2 en X et 3 en Y, et un autre de 3 en X et 4,5 en Y : les écarts sont **proportionnels**, car $2 \times 1{,}5 = 3$ et $3 \times 1{,}5 = 4{,}5$. Les deux flèches sont alors parallèles, comme dans [Thalès](thales-mise-a-lechelle.md). Un déplacement de 3 en X et 4 en Y ne l'est pas, car $3 \times 1{,}5 = 4{,}5 \neq 4$.

En Seconde, on dira que ces vecteurs sont **colinéaires**.
:::

::: niveau Seconde
Deux vecteurs sont **colinéaires** quand l'un est un multiple de l'autre : $\vec{v} = k\,\vec{u}$. Ils ont la même direction (ils sont parallèles), dans le même sens si $k > 0$, en sens contraire si $k < 0$. C'est [Thalès](thales-mise-a-lechelle.md) écrit en coordonnées, et c'est le test d'alignement de trois points.
:::

```mermaid
flowchart TB
    R["Repère :<br/>origine + axes X, Y"] --> P["Point = adresse<br/>M(x ; y)"]
    P --> V["Vecteur = déplacement<br/>arrivée − départ"]
    V --> N["Longueur :<br/>Pythagore"]
    V --> C["Chasles :<br/>bout à bout"]
    V --> K["Colinéarité :<br/>v = k·u"]
```

> **À retenir** : un point est une **adresse**, un vecteur est un **déplacement**. Les coordonnées d'un vecteur sont **arrivée moins départ**, et on enchaîne des déplacements en additionnant leurs coordonnées.

::: facile
2 vecteurs vont dans la même direction.
L'un est un multiple de l'autre.
On dit qu'ils sont **colinéaires**.
Leurs flèches sont parallèles.
:::

# Les formules

## Coordonnées et longueur d'un vecteur

Pour $A(x_A \,; y_A)$ et $B(x_B \,; y_B)$ :

$$\vec{AB} = \begin{pmatrix} x_B - x_A \\ y_B - y_A \end{pmatrix}$$

$$AB = \lVert \vec{AB} \rVert = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}$$

**Ce que cela représente.**

- **Données.** Sur le dessin, $A(20 \,; 15)$ et $B(90 \,; 75)$.
- **Méthode.** Arrivée moins départ : $\Delta x = 90 - 20 = 70$ et $\Delta y = 75 - 15 = 60$, les deux côtés du triangle rectangle en pointillés.
- **Résultat.** L'hypoténuse : $AB = \sqrt{70^2 + 60^2} = \sqrt{8\,500} \approx 92{,}2$ mm.
- **Interprétation.** La longueur d'un vecteur, c'est Pythagore appliqué aux écarts de coordonnées.

![Les points A(20 ; 15) et B(90 ; 75) dans un repère ; le vecteur AB et le triangle rectangle de côtés Δx = 70 et Δy = 60 ; la longueur AB vaut ≈ 92,2 mm](img/vec-coord.svg)

## La relation de Chasles

$$\vec{AB} + \vec{BC} = \vec{AC}$$

En coordonnées, on additionne composante par composante.

**Ce que cela représente.**

- **Données.** Sur le dessin, $\vec{AB} = (30 \,; 40)$ puis $\vec{BC} = (-10 \,; 25)$.
- **Méthode.** On met les flèches bout à bout et on additionne composante par composante :

  $$\vec{AC} = \begin{pmatrix} 30 + (-10) \\ 40 + 25 \end{pmatrix}$$

- **Résultat.** $\vec{AC} = (20 \,; 65)$.
- **Interprétation.** Les deux déplacements enchaînés mènent de $A$ à $C$, comme la flèche directe.

![Les vecteurs AB = (30 ; 40) et BC = (−10 ; 25) mis bout à bout ; le vecteur AC = (20 ; 65) va directement de A à C](img/vec-chasles.svg)

## La colinéarité

$$\vec{u} \text{ et } \vec{v} \text{ colinéaires} \iff \vec{v} = k\,\vec{u}$$

Sans calculer $k$, on teste que le **déterminant** des deux vecteurs est nul : pour $\vec{u}(x \,; y)$ et $\vec{v}(x' \,; y')$,

$$\det(\vec{u}, \vec{v}) = x\,y' - y\,x' = 0$$

**Ce que cela représente.**

- **Données.** Sur le dessin, $\vec{u} = (2 \,; 3)$, $1{,}5\,\vec{u} = (3 \,; 4{,}5)$, $-\vec{u} = (-2 \,; -3)$ et $\vec{w} = (3 \,; 4)$.
- **Méthode.** On calcule le déterminant avec $\vec{u}$ : $\det(\vec{u}, \vec{w}) = 2 \times 4 - 3 \times 3 = -1$.
- **Résultat.** $1{,}5\,\vec{u}$ et $-\vec{u}$ sont colinéaires à $\vec{u}$ ; $\det(\vec{u}, \vec{w}) \neq 0$, donc $\vec{w}$ ne l'est pas.
- **Interprétation.** $1{,}5\,\vec{u}$ garde le sens de $\vec{u}$, $-\vec{u}$ le retourne, $\vec{w}$ change de direction.

![Le vecteur u = (2 ; 3), le vecteur 1,5u = (3 ; 4,5) dans le même sens, le vecteur −u en sens contraire, et le vecteur w = (3 ; 4) qui n'a pas la même direction](img/vec-colineaire.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $(x \,; y)$ | coordonnées d'un point | cotes X et Y du programme d'usinage |
| $\vec{AB}$ | déplacement de $A$ vers $B$ | une ligne de programme en mode relatif (G91) |
| $\lVert \vec{AB} \rVert$ | norme : longueur du déplacement | distance parcourue par l'outil |
| $\vec{v} = k\,\vec{u}$ | colinéarité : même direction | trous alignés, trajectoire rectiligne |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Pythagore, Thalès<br/>(3ème)"] --> N["Repères et vecteurs<br/>(2nde)"]
    N --> S["Produit scalaire :<br/>angles, projections"]
    N --> E["Espace : 3 coordonnées"]
    S --> M["Matrices, rotations"]
    E --> T["Torseurs : forces<br/>et moments (BUT)"]
```

Jusqu'ici, la géométrie décrivait des **figures**. Avec les repères, elle décrit des **positions et des mouvements**, le langage exact des machines à commande numérique. La distance entre deux points est [Pythagore](pythagore-controle-equerre.md) appliqué aux écarts de coordonnées, et la colinéarité est [Thalès](thales-mise-a-lechelle.md).

La suite du fil rend les vecteurs plus puissants :

- le [produit scalaire](produit-scalaire.md) mesure les angles et projette ;
- la [géométrie dans l'espace](geometrie-espace.md) ajoute la coordonnée Z ;
- les [matrices](matrices-rotations.md) tournent les vecteurs ;
- les [torseurs](torseurs-statique.md) leur font porter des forces.

# Exemple travaillé

**Un programme de perçage contient les points $A(20 \,; 15)$, $B(90 \,; 75)$ et $C(150 \,; 75)$ (en mm). Décrire les déplacements de l'outil.**

**Étape 1, le déplacement de $A$ à $B$.** Arrivée moins départ :

$$\vec{AB} = \begin{pmatrix} 90 - 20 \\ 75 - 15 \end{pmatrix} = \begin{pmatrix} 70 \\ 60 \end{pmatrix}$$

**Étape 2, sa longueur (Pythagore).**

$$AB = \sqrt{70^2 + 60^2} = \sqrt{8\,500} \approx 92{,}2 \text{ mm}$$

**Étape 3, le déplacement de $B$ à $C$.**

$$\vec{BC} = \begin{pmatrix} 150 - 90 \\ 75 - 75 \end{pmatrix} = \begin{pmatrix} 60 \\ 0 \end{pmatrix}$$

C'est un déplacement horizontal pur, de longueur 60 mm.

**Étape 4, vérifier avec Chasles.**

$$\vec{AC} = \vec{AB} + \vec{BC} = \begin{pmatrix} 130 \\ 60 \end{pmatrix}$$

On retrouve bien $C$ : $20 + 130 = 150$ et $15 + 60 = 75$.

Le chemin $A \to B \to C$ mesure $AB + BC = \sqrt{8\,500} + 60 \approx 152{,}2$ mm, alors que la ligne droite $A \to C$ ne mesure que $\sqrt{130^2 + 60^2} \approx 143{,}2$ mm.

![Le repère de la pièce avec les trous A(20 ; 15), B(90 ; 75), C(150 ; 75) ; les vecteurs AB = (70 ; 60) et BC = (60 ; 0) ; le vecteur AC = (130 ; 60) en pointillés ; AB ≈ 92,2 mm et AC ≈ 143,2 mm](img/vec-graphe-ex.svg)

**Sur le graphe.**

- **Trous.** Ils sont placés à leurs cotes exactes.
- **Flèches.** La bleue et l'orange sont les deux déplacements de l'outil ; la violette en pointillés est leur somme $\vec{AC}$, qui ferme le triangle.
- **Interprétation.** Le chemin par $B$ est plus long que la flèche directe : on additionne les vecteurs, pas les longueurs.

# Pièges classiques

> **Piège classique** : confondre point et vecteur. $B(90 \,; 75)$ est une **adresse** ; $\vec{AB} = (70 \,; 60)$ est un **déplacement**. Écrire $\vec{AB} = (90 \,; 75)$ est faux : il faut la **différence** arrivée moins départ.

> **Piège n°2** : mal enchaîner dans Chasles. Dans $\vec{AB} + \vec{BC} = \vec{AC}$, la **fin** du premier vecteur est le **début** du second. La somme $\vec{AB} + \vec{AC}$ ne se simplifie pas de cette façon.

> **Piège n°3** : additionner des longueurs au lieu de vecteurs. En général $AB + BC \neq AC$ : le chemin par $B$ est plus long que la ligne droite. On additionne les **coordonnées**, puis on calcule la longueur si besoin.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le déplacement d'un foret

**Difficulté : 1/5**

Dans le repère d'une perceuse à commande numérique (en mm), le foret part du point $T(15 \,; 10)$ pour aller percer en $U(75 \,; 90)$.

1. Calculer les coordonnées du vecteur $\vec{TU}$.
2. Calculer la distance parcourue par le foret.

**Solution**

1. **Vecteur.** Arrivée moins départ : $\vec{TU} = (75 - 15 \,;\, 90 - 10) = (60 \,;\, 80)$.
2. **Distance.** $TU = \sqrt{60^2 + 80^2} = \sqrt{3\,600 + 6\,400} = \sqrt{10\,000} = 100$ mm.

::: demonstration

**Données.** $T(15 \,; 10)$ et $U(75 \,; 90)$ dans un repère orthonormé, en mm.

**On cherche.** Les coordonnées de $\vec{TU}$ et la longueur $TU$.

**Raisonnement.** Démonstration directe : on applique la formule des coordonnées d'un vecteur, puis celle de la norme.

**Étape 1.** Les coordonnées d'un vecteur sont les coordonnées de l'arrivée moins celles du départ :

$$\vec{TU} = \begin{pmatrix} 75 - 15 \\ 90 - 10 \end{pmatrix} = \begin{pmatrix} 60 \\ 80 \end{pmatrix}$$

**Étape 2.** Le repère est orthonormé : la longueur est donnée par le théorème de Pythagore appliqué aux écarts.

$$TU = \sqrt{60^2 + 80^2} = \sqrt{10\,000} = 100$$

**Conclusion.** $\vec{TU} = (60 \,; 80)$ et le foret parcourt 100 mm.

:::

```python run
from math import hypot

START = (15, 10)     # mm, point T
TARGET = (75, 90)    # mm, point U

dx = TARGET[0] - START[0]
dy = TARGET[1] - START[1]
print(f"vecteur TU = ({dx} ; {dy})")
print(f"distance TU = {hypot(dx, dy):g} mm")
```

![Exercice 1 : dans le repère de la machine (mm), l'outil part de T(15 ; 10) et va percer en U(75 ; 90) ; vecteur TU = (60 ; 80), triangle rectangle de côtés 60 et 80 en pointillés ; la distance TU vaut √(60² + 80²) = 100 mm](img/vec-percage-simple.svg)

**Sur le graphe.**

- **Flèche violette.** C'est le vecteur $\vec{TU}$, du départ $T$ à l'arrivée $U$.
- **Pointillés.** Les écarts $\Delta x = 60$ et $\Delta y = 80$ forment un triangle rectangle.
- **Interprétation.** La distance est l'hypoténuse de ce triangle : 100 mm.

## Exercice 2 — Distances et alignement de trois trous

**Difficulté : 2/5**

Trois trous ont pour centres $P(10 \,; 20)$, $Q(50 \,; 80)$ et $R(70 \,; 110)$ (en mm).

1. Calculer les distances $PQ$ et $PR$.
2. Les trois centres sont-ils alignés ?

**Solution**

1. **Vecteurs puis longueurs.**

   $$\vec{PQ} = \begin{pmatrix} 40 \\ 60 \end{pmatrix} \qquad PQ = \sqrt{1\,600 + 3\,600} = \sqrt{5\,200} \approx 72{,}1 \text{ mm}$$

   $$\vec{PR} = \begin{pmatrix} 60 \\ 90 \end{pmatrix} \qquad PR = \sqrt{3\,600 + 8\,100} = \sqrt{11\,700} \approx 108{,}2 \text{ mm}$$

2. **Colinéarité.** $\vec{PR} = 1{,}5\,\vec{PQ}$, car $60 = 1{,}5 \times 40$ et $90 = 1{,}5 \times 60$. Le déterminant est nul : $40 \times 90 - 60 \times 60 = 0$.

   Les vecteurs sont colinéaires et partent du même point $P$ : les trois centres sont **alignés**. $PR$ vaut bien $1{,}5 \times PQ$ ($1{,}5 \times 72{,}1 \approx 108{,}2$).

::: demonstration

**Données.** $P(10 \,; 20)$, $Q(50 \,; 80)$, $R(70 \,; 110)$, en mm.

**Raisonnement.** Démonstration directe : les coordonnées des vecteurs donnent les longueurs, puis le déterminant nul prouve la colinéarité.

On calcule les coordonnées des vecteurs, arrivée moins départ :

$$\vec{PQ} = \begin{pmatrix} 50 - 10 \\ 80 - 20 \end{pmatrix} = \begin{pmatrix} 40 \\ 60 \end{pmatrix} \qquad \vec{PR} = \begin{pmatrix} 70 - 10 \\ 110 - 20 \end{pmatrix} = \begin{pmatrix} 60 \\ 90 \end{pmatrix}$$

La norme de chaque vecteur s'obtient avec Pythagore :

$$PQ = \sqrt{40^2 + 60^2} = \sqrt{5\,200} \approx 72{,}1 \qquad PR = \sqrt{60^2 + 90^2} = \sqrt{11\,700} \approx 108{,}2$$

On calcule le déterminant des deux vecteurs :

$$\det(\vec{PQ}, \vec{PR}) = 40 \times 90 - 60 \times 60 = 3\,600 - 3\,600 = 0$$

Le déterminant est nul : les vecteurs sont colinéaires. Ils ont le point $P$ en commun, donc les points sont sur une même droite.

**Conclusion.** $PQ \approx 72{,}1$ mm, $PR \approx 108{,}2$ mm, et $P$, $Q$, $R$ sont alignés.

:::

```python run
from math import hypot

point_p = (10, 20)  # mm
point_q = (50, 80)
point_r = (70, 110)

# Coordonnées des vecteurs : arrivée moins départ
vector_pq = (point_q[0] - point_p[0], point_q[1] - point_p[1])
vector_pr = (point_r[0] - point_p[0], point_r[1] - point_p[1])
print("PQ =", vector_pq, "; PR =", vector_pr)

# Longueurs (Pythagore)
length_pq = hypot(*vector_pq)
length_pr = hypot(*vector_pr)
print(f"PQ ≈ {length_pq:.1f} mm ; PR ≈ {length_pr:.1f} mm")

# Déterminant : nul si les vecteurs sont colinéaires
determinant = vector_pq[0] * vector_pr[1] - vector_pq[1] * vector_pr[0]
print("déterminant :", determinant)
print("P, Q, R alignés :", determinant == 0)
```

![Les trous P(10 ; 20), Q(50 ; 80) et R(70 ; 110) sur une même droite ; le vecteur PR est 1,5 fois le vecteur PQ](img/vec-graphe-ex1.svg)

**Sur le graphe.**

- **Droite.** Les trois centres sont sur la même droite, en pointillés.
- **Flèches.** $\vec{PR}$ prolonge exactement $\vec{PQ}$ et est une fois et demie plus longue.
- **Interprétation.** C'est la colinéarité, vue sur le plan.

## Exercice 3 — Quatre trous en parallélogramme

**Difficulté : 3/5**

Une plaque porte quatre trous $A(10 \,; 10)$, $B(70 \,; 20)$, $C(80 \,; 60)$ et $D(20 \,; 50)$ (en mm).

1. Calculer $\vec{AB}$ et $\vec{DC}$. Que peut-on dire du quadrilatère $ABCD$ ?
2. Calculer les milieux des diagonales $[AC]$ et $[BD]$. Conclure.

**Solution**

1. **Vecteurs.**

   $$\vec{AB} = \begin{pmatrix} 60 \\ 10 \end{pmatrix} \qquad \vec{DC} = \begin{pmatrix} 80 - 20 \\ 60 - 50 \end{pmatrix} = \begin{pmatrix} 60 \\ 10 \end{pmatrix}$$

   Les deux vecteurs sont **égaux** : les côtés $[AB]$ et $[DC]$ sont parallèles et de même longueur. Donc $ABCD$ est un **parallélogramme**.

2. **Milieux.** Le milieu d'un segment a pour coordonnées la moyenne des coordonnées des extrémités :

   $$I_{AC} = \left(\frac{10 + 80}{2} \,; \frac{10 + 60}{2}\right) = (45 \,; 35) \qquad I_{BD} = \left(\frac{70 + 20}{2} \,; \frac{20 + 50}{2}\right) = (45 \,; 35)$$

   Les diagonales ont le même milieu : c'est une autre preuve que $ABCD$ est un parallélogramme. Le point $(45 \,; 35)$ est le centre du motif, utile pour centrer la pièce sur la machine.

::: demonstration

**Données.** $A(10 \,; 10)$, $B(70 \,; 20)$, $C(80 \,; 60)$, $D(20 \,; 50)$, en mm.

**Raisonnement.** Démonstration directe : l'égalité de deux vecteurs prouve le parallélogramme, puis le milieu commun des diagonales le confirme.

On calcule les deux vecteurs, arrivée moins départ :

$$\vec{AB} = \begin{pmatrix} 70 - 10 \\ 20 - 10 \end{pmatrix} = \begin{pmatrix} 60 \\ 10 \end{pmatrix} \qquad \vec{DC} = \begin{pmatrix} 80 - 20 \\ 60 - 50 \end{pmatrix} = \begin{pmatrix} 60 \\ 10 \end{pmatrix}$$

Ils ont les mêmes coordonnées, donc $\vec{AB} = \vec{DC}$ : $ABCD$ est un parallélogramme.

Le milieu d'un segment a pour coordonnées la moyenne de celles des extrémités :

$$I_{AC} = \left(\frac{10 + 80}{2} \,; \frac{10 + 60}{2}\right) = (45 \,; 35)$$

On fait de même pour l'autre diagonale :

$$I_{BD} = \left(\frac{70 + 20}{2} \,; \frac{20 + 50}{2}\right) = (45 \,; 35)$$

**Conclusion.** $\vec{AB} = \vec{DC}$ et les diagonales ont le même milieu $(45 \,; 35)$ : $ABCD$ est un parallélogramme.

:::

```python run
def midpoint(start, end):
    """Milieu d'un segment : moyenne des coordonnées des extrémités."""
    return ((start[0] + end[0]) / 2, (start[1] + end[1]) / 2)


point_a = (10, 10)  # mm
point_b = (70, 20)
point_c = (80, 60)
point_d = (20, 50)

# Vecteurs AB et DC : arrivée moins départ
vector_ab = (point_b[0] - point_a[0], point_b[1] - point_a[1])
vector_dc = (point_c[0] - point_d[0], point_c[1] - point_d[1])
print("AB =", vector_ab, "; DC =", vector_dc)
print("AB = DC :", vector_ab == vector_dc)

# Milieux des deux diagonales
midpoint_ac = midpoint(point_a, point_c)
midpoint_bd = midpoint(point_b, point_d)
print("milieu de [AC] :", midpoint_ac, "; milieu de [BD] :", midpoint_bd)
```

![Les quatre trous A, B, C, D formant un parallélogramme ; les vecteurs égaux AB et DC ; les deux diagonales se coupent en leur milieu commun (45 ; 35)](img/vec-graphe-ex2.svg)

**Sur le graphe.**

- **Flèches orange.** $\vec{AB}$ et $\vec{DC}$ sont identiques : même longueur, même direction, même sens.
- **Diagonales.** Elles se croisent exactement en $(45 \,; 35)$.
- **Interprétation.** Ce point est le centre du motif.

## Exercice 4 — Cinq trous régulièrement espacés

**Difficulté : 3/5**

Sur une platine, on doit percer cinq trous alignés et régulièrement espacés, le premier en $A(10 \,; 20)$ et le dernier en $B(90 \,; 80)$ (en mm).

1. Calculer $\vec{AB}$, puis le vecteur $\vec{p}$ qui fait passer d'un trou au suivant.
2. Donner les coordonnées des cinq trous.
3. Calculer l'entraxe, c'est-à-dire la distance entre deux trous voisins.
4. Vérifier que le trou du milieu est le milieu de $[AB]$.

**Solution**

1. **Pas.** $\vec{AB} = (80 \,; 60)$. Il y a quatre intervalles entre cinq trous : $\vec{AB} = 4\,\vec{p}$, donc $\vec{p} = (20 \,; 15)$.
2. **Trous.** On ajoute $\vec{p}$ à chaque fois : $(10 \,; 20)$, $(30 \,; 35)$, $(50 \,; 50)$, $(70 \,; 65)$ et $(90 \,; 80)$.
3. **Entraxe.** $\lVert \vec{p} \rVert = \sqrt{20^2 + 15^2} = \sqrt{625} = 25$ mm.
4. **Milieu.** La moyenne des coordonnées de $A$ et $B$ donne le milieu $(50 \,; 50)$ : c'est bien le troisième trou.

::: demonstration

**Données.** $A(10 \,; 20)$, $B(90 \,; 80)$ ; cinq trous alignés, régulièrement espacés, de $A$ à $B$.

**On cherche.** Le vecteur pas, les cinq trous, l'entraxe et la position du trou du milieu.

**Raisonnement.** Démonstration directe : produit d'un vecteur par un réel, relation de Chasles, norme, puis formule du milieu.

**Étape 1, le pas.** Entre cinq trous, il y a quatre intervalles égaux, donc $\vec{AB} = 4\,\vec{p}$. On divise chaque coordonnée par 4 :

$$\vec{AB} = \begin{pmatrix} 80 \\ 60 \end{pmatrix} \qquad \vec{p} = \begin{pmatrix} 20 \\ 15 \end{pmatrix}$$

**Étape 2, les trous.** Par la relation de Chasles, le trou numéro $n$ (de 0 à 4) est en $A + n\,\vec{p}$. Pour $n = 4$, on retrouve $(10 + 80 \,; 20 + 60) = (90 \,; 80) = B$ : le calcul est cohérent.

**Étape 3, l'entraxe.** On applique la formule de la norme au vecteur pas :

$$\lVert \vec{p} \rVert = \sqrt{20^2 + 15^2} = \sqrt{400 + 225} = \sqrt{625} = 25$$

**Étape 4, le milieu.** On fait la moyenne des abscisses, puis celle des ordonnées :

$$x_I = \frac{10 + 90}{2} = 50 \qquad y_I = \frac{20 + 80}{2} = 50$$

C'est le trou $A + 2\,\vec{p} = (50 \,; 50)$.

**Conclusion.** Le pas vaut $\vec{p} = (20 \,; 15)$ ; les trous sont en $(10 \,; 20)$, $(30 \,; 35)$, $(50 \,; 50)$, $(70 \,; 65)$ et $(90 \,; 80)$ ; l'entraxe vaut 25 mm et le troisième trou est le milieu de $[AB]$.

:::

```python run
from math import hypot

FIRST = (10, 20)    # mm, hole A
LAST = (90, 80)     # mm, hole B
HOLES = 5

intervals = HOLES - 1
step = ((LAST[0] - FIRST[0]) / intervals, (LAST[1] - FIRST[1]) / intervals)
holes = [(FIRST[0] + n * step[0], FIRST[1] + n * step[1]) for n in range(HOLES)]
print("pas :", f"({step[0]:g} ; {step[1]:g})")
print("trous :", " ; ".join(f"({x:g} ; {y:g})" for x, y in holes))
print(f"entraxe : {hypot(*step):g} mm")
middle = ((FIRST[0] + LAST[0]) / 2, (FIRST[1] + LAST[1]) / 2)
print(f"milieu de [AB] : ({middle[0]:g} ; {middle[1]:g}) = trou n° 3 : {middle == holes[2]}")
```

![Exercice 4 : cinq trous régulièrement espacés de A(10 ; 20) à B(90 ; 80) ; le pas est le vecteur AB/4 = (20 ; 15), de longueur 25 mm ; trous en (10 ; 20), (30 ; 35), (50 ; 50), (70 ; 65) et (90 ; 80) ; le trou du milieu est le milieu (50 ; 50) de [AB]](img/vec-entraxe.svg)

**Sur le graphe.**

- **Quatre flèches.** Ce sont quatre copies du même vecteur pas $(20 \,; 15)$, mises bout à bout.
- **Point vert.** Le troisième trou tombe au milieu de $[AB]$, en $(50 \,; 50)$.
- **Interprétation.** Diviser un vecteur par 4 découpe le segment en quatre parts égales : c'est ainsi que la machine répartit des trous.

## Exercice 5 — Équilibrer un anneau de levage

**Difficulté : 4/5**

Un anneau de levage est tiré par deux élingues. Dans un repère orthonormé, leurs forces valent $\vec{F_1} = (300 \,; 400)$ et $\vec{F_2} = (-500 \,; 100)$, en newtons. Un crochet exerce une troisième force $\vec{F_3}$ pour que l'anneau reste immobile : la somme des trois forces est nulle.

1. Calculer $\vec{F_1} + \vec{F_2}$, puis $\vec{F_3}$.
2. Calculer l'intensité (la norme) de $\vec{F_3}$.
3. Le crochet est guidé selon la direction $\vec{d} = (2 \,; -5)$. Montrer que $\vec{F_3}$ est bien dans cette direction.

**Solution**

1. **Forces.** $\vec{F_1} + \vec{F_2} = (-200 \,; 500)$. L'équilibre impose $\vec{F_3} = -(\vec{F_1} + \vec{F_2}) = (200 \,; -500)$.
2. **Intensité.** $\lVert \vec{F_3} \rVert = \sqrt{200^2 + 500^2} = \sqrt{290\,000} \approx 538{,}5$ N.
3. **Direction.** $\det(\vec{F_3}, \vec{d}) = 200 \times (-5) - (-500) \times 2 = 0$ : les deux vecteurs sont colinéaires, et même $\vec{F_3} = 100\,\vec{d}$.

::: demonstration

**Données.** $\vec{F_1} = (300 \,; 400)$, $\vec{F_2} = (-500 \,; 100)$ en N ; équilibre : $\vec{F_1} + \vec{F_2} + \vec{F_3} = \vec{0}$ ; direction du crochet $\vec{d} = (2 \,; -5)$.

**On cherche.** $\vec{F_3}$, son intensité, et sa colinéarité avec $\vec{d}$.

**Raisonnement.** Démonstration directe : somme de vecteurs coordonnée par coordonnée, norme, puis critère du déterminant pour la colinéarité.

**Étape 1, la somme.** On additionne les coordonnées :

$$\vec{F_1} + \vec{F_2} = \begin{pmatrix} 300 - 500 \\ 400 + 100 \end{pmatrix} = \begin{pmatrix} -200 \\ 500 \end{pmatrix}$$

L'équilibre donne $\vec{F_3} = -(\vec{F_1} + \vec{F_2})$, donc $\vec{F_3} = (200 \,; -500)$.

**Étape 2, l'intensité.** On applique la formule de la norme :

$$\lVert \vec{F_3} \rVert = \sqrt{200^2 + (-500)^2} = \sqrt{40\,000 + 250\,000} = \sqrt{290\,000}$$

D'où $\lVert \vec{F_3} \rVert \approx 538{,}5$ N.

**Étape 3, la direction.** Deux vecteurs sont colinéaires si et seulement si leur déterminant est nul :

$$\det(\vec{F_3}, \vec{d}) = 200 \times (-5) - (-500) \times 2 = -1\,000 + 1\,000 = 0$$

On le vérifie directement : $100 \times 2 = 200$ et $100 \times (-5) = -500$, donc $\vec{F_3} = 100\,\vec{d}$.

**Conclusion.** $\vec{F_3} = (200 \,; -500)$, d'intensité environ 538,5 N, colinéaire à $\vec{d}$ et de même sens : le crochet guidé peut assurer l'équilibre.

:::

```python run
from math import hypot

FORCE_1 = (300, 400)      # N
FORCE_2 = (-500, 100)     # N
HOOK = (2, -5)            # direction of the guided hook

total = (FORCE_1[0] + FORCE_2[0], FORCE_1[1] + FORCE_2[1])
force_3 = (-total[0], -total[1])
print(f"F1 + F2 = {total} ; F3 = {force_3}")
print(f"‖F3‖ = {hypot(*force_3):.1f} N".replace(".", ","))
determinant = force_3[0] * HOOK[1] - force_3[1] * HOOK[0]
print(f"det(F3, d) = {determinant} ; F3 = {force_3[0] // HOOK[0]} × d")
```

![Exercice 5 : forces sur l'anneau (en N) : F₁ = (300 ; 400) en bleu, F₂ = (−500 ; 100) en orange, leur somme (−200 ; 500) en gris ; F₃ = (200 ; −500) en vert l'équilibre, de norme ≈ 538,5 N, sur la direction du crochet (2 ; −5)](img/vec-forces.svg)

**Sur le graphe.**

- **Flèches bleue et orange.** Ce sont les deux élingues ; leur somme, en gris, tire vers le haut et la gauche.
- **Flèche verte.** $\vec{F_3}$ est l'opposée exacte de la somme grise : même longueur, sens contraire.
- **Pointillés.** La direction du crochet passe par les deux flèches : $\vec{F_3}$ est colinéaire à $\vec{d}$.
- **Interprétation.** Trois forces se compensent quand, mises bout à bout, elles referment un triangle.

## Exercice 6 — Vérifier un programme de détourage en relatif

**Difficulté : 4/5**

**Énoncé.** Une pièce doit être détourée selon le contour $O \to A \to B \to C \to O$, avec $O(0 \,; 0)$, $A(40 \,; 0)$, $B(40 \,; 30)$ et $C(10 \,; 30)$. Le programme est écrit en **mode relatif** (G91) : chaque ligne donne le **déplacement** de l'outil, c'est-à-dire un vecteur.

![La pièce à détourer et le programme en mode relatif : quatre lignes de déplacement X40 Y0, X0 Y30, X−30 Y0, X−10 Y−25 ; la flèche de chaque ligne sur le contour](img/vec-detourage.svg)

```
G91 G01 X40 Y0
X0 Y30
X-30 Y0
X-10 Y-25
```

1. Avec la relation de Chasles, calculer la position absolue de l'outil après chaque ligne.
2. Le contour est-il fermé ? Quelle erreur le programme contient-il ?
3. Corriger la dernière ligne, puis calculer la longueur du contour.
4. Après le détourage, l'outil est relevé et revient en rapide de $O$ à $B$. Quel vecteur ? Quel gain par rapport au trajet $O \to A \to B$ ?

**Solution**

1. **Positions successives (Chasles).** On part de $O(0 \,; 0)$ et on ajoute chaque vecteur :

   $$(0 \,; 0) + (40 \,; 0) = (40 \,; 0) = A$$

   $$(40 \,; 0) + (0 \,; 30) = (40 \,; 30) = B$$

   $$(40 \,; 30) + (-30 \,; 0) = (10 \,; 30) = C$$

   $$(10 \,; 30) + (-10 \,; -25) = (0 \,; 5)$$

2. **Fermeture.** Pour un contour fermé, la somme des vecteurs doit être le vecteur nul (on revient au départ). Ici :

   $$\begin{pmatrix} 40 + 0 - 30 - 10 \\ 0 + 30 + 0 - 25 \end{pmatrix} = \begin{pmatrix} 0 \\ 5 \end{pmatrix} \neq \vec{0}$$

   Le contour **n'est pas fermé** : l'outil s'arrête en $(0 \,; 5)$, à 5 mm au-dessus de $O$.

   La dernière ligne devait ramener de $C$ à $O$, soit $\vec{CO} = (0 - 10 \,; 0 - 30) = (-10 \,; -30)$, et non $(-10 \,; -25)$.

3. **Correction et longueur.** La dernière ligne devient `X-10 Y-30`. Longueur du contour :

   $$40 + 30 + 30 + \sqrt{10^2 + 30^2} = 100 + \sqrt{1\,000} \approx 131{,}6 \text{ mm}$$

4. **Retour rapide.**

   $$\vec{OB} = \begin{pmatrix} 40 \\ 30 \end{pmatrix} \qquad OB = \sqrt{1\,600 + 900} = 50 \text{ mm}$$

   au lieu de $40 + 30 = 70$ mm par $A$ : **20 mm de gagnés** à chaque pièce (Pythagore dans le triangle rectangle $OAB$).

::: demonstration

**Données.** Départ $O(0 \,; 0)$ ; déplacements programmés $(40 \,; 0)$, $(0 \,; 30)$, $(-30 \,; 0)$, $(-10 \,; -25)$.

**Raisonnement.** Démonstration directe : la relation de Chasles additionne les déplacements, puis Pythagore donne les longueurs.

Par la relation de Chasles, la position finale est le départ plus la somme des déplacements :

$$\vec{OM} = \begin{pmatrix} 40 + 0 - 30 - 10 \\ 0 + 30 + 0 - 25 \end{pmatrix} = \begin{pmatrix} 0 \\ 5 \end{pmatrix}$$

Un contour fermé revient au départ, donc la somme devrait être le vecteur nul. Il manque :

$$\vec{CO} = \begin{pmatrix} 0 - 10 \\ 0 - 30 \end{pmatrix} = \begin{pmatrix} -10 \\ -30 \end{pmatrix}$$

La longueur du contour corrigé est la somme des normes des quatre déplacements :

$$L = 40 + 30 + 30 + \sqrt{10^2 + 30^2} = 100 + \sqrt{1\,000} \approx 131{,}6$$

Le retour rapide a pour norme :

$$OB = \sqrt{40^2 + 30^2} = \sqrt{2\,500} = 50$$

**Conclusion.** L'outil s'arrête en $(0 \,; 5)$ ; la dernière ligne corrigée est `X-10 Y-30`, le contour mesure $L \approx 131{,}6$ mm, et le retour $O \to B$ fait 50 mm au lieu de 70.

:::

```python run
from math import hypot

ORIGIN = (0, 0)
# Programme en mode relatif (G91) : un déplacement (dx ; dy) par ligne, en mm
moves = [(40, 0), (0, 30), (-30, 0), (-10, -25)]

# Chasles : on ajoute chaque déplacement à la position de l'outil
x, y = ORIGIN
for dx, dy in moves:
    x = x + dx
    y = y + dy
    print(f"déplacement ({dx:>4} ; {dy:>4})  ->  outil en ({x} ; {y})")

if (x, y) == ORIGIN:
    print("contour fermé")
else:
    print(f"NON fermé : écart ({x} ; {y})")

# Correction : la dernière ligne ramène de C(10 ; 30) à O
moves[-1] = (-10, -30)
contour_length = sum(hypot(dx, dy) for dx, dy in moves)
print(f"longueur corrigée : {contour_length:.1f} mm")

# Retour rapide en ligne droite de O à B(40 ; 30), au lieu de O -> A -> B
direct_return = hypot(40, 30)
return_via_a = 40 + 30
print(f"retour O -> B : {direct_return:.0f} mm au lieu de {return_via_a} mm")
```

![Le trajet programmé, à l'échelle : O, A, B, C, puis la dernière flèche qui s'arrête en (0 ; 5) au lieu de O ; un zoom montre l'écart de 5 mm ; la ligne corrigée CO = (−10 ; −30) en vert ; le retour rapide OB de 50 mm en pointillés](img/vec-graphe-ex3.svg)

**Sur le graphe.**

- **Trois premières flèches.** Elles suivent bien le contour.
- **Quatrième flèche (rouge).** Elle part de $C$ mais s'arrête en $(0 \,; 5)$ ; le zoom montre l'écart de 5 mm avec $O$, invisible à l'échelle de la pièce.
- **Flèche verte.** La ligne corrigée revient exactement en $O$ ; le trait gris en pointillés est le retour rapide $O \to B$, de 50 mm.
- **Interprétation.** Sur la machine, cet écart de 5 mm laisse une vraie marche sur la pièce.

**Décision : on ne lance pas le programme tel quel ; on corrige la dernière ligne en `X-10 Y-30` (somme des vecteurs nulle, contour fermé de ≈ 131,6 mm), sinon le détourage laisse une marche de 5 mm, et on programme le retour rapide en ligne droite O → B (50 mm au lieu de 70).**

## Exercice 7 — Programmer le perçage d'une bride (exercice pivot : commande numérique)

**Difficulté : 5/5**

**Énoncé.** Une bride porte quatre trous $H_1$, $H_2$, $H_3$ et $H_4$ sur un cercle de centre $O(60 \,; 50)$ et de rayon 40 mm. Ils sont placés à 30°, 120°, 210° et 300°, angles mesurés depuis la direction de l'axe des abscisses. Le perçage est programmé en mode relatif (G91), du trou $H_1$ au trou $H_4$, puis retour en $H_1$.

![Exercice 7, la bride à percer (schéma) : quatre trous H₁ à H₄ sur le cercle de centre O(60 ; 50) et de rayon 40 mm, aux angles 30°, 120°, 210° et 300° depuis l'axe des x ; le triangle rectangle en pointillés donne les écarts de H₁ par rapport à O, 40 cos 30° et 40 sin 30°](img/vec-bride.svg)

**Rappel.** Dans un triangle rectangle, le [cosinus et le sinus](../fil-3-trigonometrie/trigonometrie-triangle.md) d'un angle aigu donnent les deux côtés de l'angle droit à partir de l'hypoténuse : côté adjacent $= \text{hypoténuse} \times \cos$, côté opposé $= \text{hypoténuse} \times \sin$. On utilise $\cos 30° = \sqrt{3}/2 \approx 0{,}866$ et $\sin 30° = 0{,}5$.

1. Avec le triangle rectangle du dessin, calculer les coordonnées de $H_1$. En déduire celles des trois autres trous, au centième de millimètre.
2. Écrire les quatre déplacements du programme ($\vec{H_1H_2}$, $\vec{H_2H_3}$, $\vec{H_3H_4}$, $\vec{H_4H_1}$) et vérifier que leur somme est nulle.
3. Montrer que $H_1H_2H_3H_4$ est un carré.
4. Le programmeur a tapé la deuxième ligne `X-14.64 Y-54.46`. Où le foret perce-t-il le troisième trou ? La position est tolérée à 0,05 mm près : que décider ?

**Solution**

1. **Coordonnées.** L'écart de $H_1$ à $O$ vaut $40 \cos 30° = 20\sqrt{3} \approx 34{,}64$ en $x$ et $40 \sin 30° = 20$ en $y$ : $H_1(94{,}64 \,; 70)$. Les autres trous sont tournés d'un quart de tour : $H_2(40 \,; 84{,}64)$, $H_3(25{,}36 \,; 30)$ et $H_4(80 \,; 15{,}36)$.
2. **Programme.** $\vec{H_1H_2} = (-54{,}64 \,; 14{,}64)$, $\vec{H_2H_3} = (-14{,}64 \,; -54{,}64)$, $\vec{H_3H_4} = (54{,}64 \,; -14{,}64)$, $\vec{H_4H_1} = (14{,}64 \,; 54{,}64)$. Leur somme vaut $(0 \,; 0)$ : l'outil revient bien en $H_1$.
3. **Carré.** $\vec{H_1H_2} = \vec{H_4H_3}$ : c'est un parallélogramme. Ses quatre côtés mesurent $\sqrt{3\,200} \approx 56{,}57$ mm, et ses diagonales mesurent toutes deux 80 mm : c'est un carré.
4. **Erreur de frappe.** Le troisième trou serait percé en $(25{,}36 \,; 30{,}18)$, à 0,18 mm de $H_3$ : hors tolérance, on corrige la ligne avant de lancer le programme.

::: demonstration

**Données.** Centre $O(60 \,; 50)$ ; rayon 40 mm ; trous à 30°, 120°, 210° et 300° ; tolérance de position : 0,05 mm ; ligne tapée : déplacement $(-14{,}64 \,; -54{,}46)$.

**On cherche.** Les coordonnées des trous, les déplacements du programme, la nature de $H_1H_2H_3H_4$, et l'effet de l'erreur de frappe.

**Raisonnement.** Démonstration directe : trigonométrie dans le triangle rectangle, coordonnées de vecteurs et relation de Chasles, puis caractérisation d'un carré par ses côtés et ses diagonales.

**Étape 1, le trou $H_1$.** Le triangle en pointillés est rectangle, d'hypoténuse $OH_1 = 40$ et d'angle 30° en $O$. On applique le cosinus et le sinus :

$$\Delta x = 40 \cos 30° = 20\sqrt{3} \approx 34{,}64 \qquad \Delta y = 40 \sin 30° = 20$$

On ajoute ces écarts aux coordonnées de $O$ : $H_1(94{,}64 \,; 70)$.

**Étape 2, les autres trous.** Tourner d'un quart de tour autour de $O$ échange les écarts : $(\Delta x \,; \Delta y)$ devient $(-\Delta y \,; \Delta x)$. On obtient successivement les écarts $(-20 \,; 34{,}64)$, $(-34{,}64 \,; -20)$ et $(20 \,; -34{,}64)$, d'où $H_2(40 \,; 84{,}64)$, $H_3(25{,}36 \,; 30)$ et $H_4(80 \,; 15{,}36)$.

**Étape 3, les déplacements.**

:::: calcul Vecteurs du programme en relatif
- [3] Chaque ligne du programme est un vecteur : arrivée moins départ.
- [4] $\vec{H_1H_2} = (40 - 94{,}64 \,;\, 84{,}64 - 70) = (-54{,}64 \,;\, 14{,}64)$, et de même pour les trois autres.
- [4] D'après la relation de Chasles, la somme des quatre vecteurs est $\vec{H_1H_1}$ ; on additionne les abscisses :

  $$-54{,}64 - 14{,}64 + 54{,}64 + 14{,}64 = 0$$

- [1] Les ordonnées s'annulent de même : la somme vaut $\vec{0}$, le programme referme le contour.

::::

**Étape 4, le carré.** On a $\vec{H_1H_2} = (-54{,}64 \,; 14{,}64) = \vec{H_4H_3}$ : $H_1H_2H_3H_4$ est un parallélogramme. Chaque côté a pour longueur :

$$\sqrt{54{,}64^2 + 14{,}64^2} \approx \sqrt{3\,200} \approx 56{,}57$$

Les diagonales $[H_1H_3]$ et $[H_2H_4]$ sont des diamètres du cercle : elles mesurent 80 mm et ont le même milieu $O$. Un parallélogramme aux diagonales égales est un rectangle, et un rectangle aux côtés égaux est un carré.

**Étape 5, l'erreur de frappe.** Par la relation de Chasles, le foret va en $H_2$ plus le vecteur tapé :

$$(40 - 14{,}64 \,;\, 84{,}64 - 54{,}46) = (25{,}36 \,;\, 30{,}18)$$

L'écart avec $H_3(25{,}36 \,; 30)$ vaut 0,18 mm, plus que les 0,05 mm tolérés.

**Conclusion.** Les trous sont en $H_1(94{,}64 \,; 70)$, $H_2(40 \,; 84{,}64)$, $H_3(25{,}36 \,; 30)$ et $H_4(80 \,; 15{,}36)$ ; les quatre déplacements ont une somme nulle et forment un carré de côté environ 56,57 mm. La ligne mal tapée décale le troisième trou de 0,18 mm : elle doit être corrigée.

:::

```python run
from math import cos, sin, radians, hypot, isclose

CENTER = (60.0, 50.0)     # mm, O
RADIUS = 40.0             # mm
ANGLES = [30, 120, 210, 300]
TYPED = (-14.64, -54.46)  # mm, second line as typed
TOLERANCE = 0.05          # mm


def fr(value):
    return f"{value:.2f}".replace(".", ",")


holes = [(CENTER[0] + RADIUS * cos(radians(a)), CENTER[1] + RADIUS * sin(radians(a))) for a in ANGLES]
for n, (x, y) in enumerate(holes, 1):
    print(f"H{n} ({fr(x)} ; {fr(y)})")
moves = [(holes[(i + 1) % 4][0] - holes[i][0], holes[(i + 1) % 4][1] - holes[i][1]) for i in range(4)]
print("déplacements :", " ; ".join(f"({fr(dx)} ; {fr(dy)})" for dx, dy in moves))
total = (sum(dx for dx, _ in moves), sum(dy for _, dy in moves))
print(f"somme : ({fr(total[0] + 0.0)} ; {fr(total[1] + 0.0)})")
sides = [hypot(dx, dy) for dx, dy in moves]
diagonals = (hypot(holes[2][0] - holes[0][0], holes[2][1] - holes[0][1]), hypot(holes[3][0] - holes[1][0], holes[3][1] - holes[1][1]))
print(f"côtés : {fr(sides[0])} mm ; diagonales : {fr(diagonals[0])} et {fr(diagonals[1])} mm")
is_square = all(isclose(side, sides[0]) for side in sides) and isclose(*diagonals)
print("carré" if is_square else "pas un carré")
drilled = (round(holes[1][0], 2) + TYPED[0], round(holes[1][1], 2) + TYPED[1])
gap = hypot(drilled[0] - round(holes[2][0], 2), drilled[1] - round(holes[2][1], 2))
print(f"trou percé en ({fr(drilled[0])} ; {fr(drilled[1])}) : écart {fr(gap)} mm")
print("à corriger" if gap > TOLERANCE else "dans la tolérance")
```

![Exercice 7, résultats à l'échelle : H₁(94,64 ; 70), H₂(40 ; 84,64), H₃(25,36 ; 30), H₄(80 ; 15,36) ; les quatre déplacements du programme en relatif (violet) H₁H₂ = (−54,64 ; 14,64), H₂H₃ = (−14,64 ; −54,64), H₃H₄ = (54,64 ; −14,64), H₄H₁ = (14,64 ; 54,64), de somme nulle et de longueur √3 200 ≈ 56,57 mm ; diagonales de 80 mm de même milieu O (vert) : un carré](img/vec-bride-graphe.svg)

**Sur le graphe.**

- **Flèches violettes.** Ce sont les quatre lignes du programme ; elles referment le contour en $H_1$.
- **Triangle gris.** Il donne l'écart de $H_1$ à $O$ : $40 \cos 30° \approx 34{,}64$ et $40 \sin 30° = 20$.
- **Diagonales vertes.** Elles se coupent en $O$ et mesurent 80 mm : le quadrilatère est un carré incliné de 30°.
- **Interprétation.** Les coordonnées de chaque déplacement sont les mêmes nombres, 54,64 et 14,64, permutés et changés de signe : une faute de frappe se repère d'un coup d'œil.

**Décision : on corrige la deuxième ligne en `X-14.64 Y-54.64` avant de lancer le perçage. Avec la ligne tapée, le troisième trou serait décalé de 0,18 mm, hors de la tolérance de 0,05 mm.**

# Ce qu'il faut retenir

- Un point est une adresse, un vecteur un déplacement (arrivée moins départ) :
  - $\boldsymbol{\vec{AB} = (x_B - x_A \,;\, y_B - y_A)}$
  - $\boldsymbol{AB = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}}$
- Chasles : les déplacements se mettent bout à bout :
  - $\boldsymbol{\vec{AB} + \vec{BC} = \vec{AC}}$
- Colinéarité (même direction) :
  - $\boldsymbol{\vec{v} = k\,\vec{u}}$
  - $\boldsymbol{x\,y' - y\,x' = 0}$
- Un contour fermé a une somme de vecteurs nulle.
- Image mentale : les flèches enchaînées d'un programme d'usinage.
- En GMP : cotes CN, mode relatif G91, alignement de trous, vérification de programmes.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver le déplacement de $A$ vers $B$ | $\vec{AB} = (x_B - x_A \,; y_B - y_A)$ | Exercice 1 |
| Calculer une distance | $\sqrt{\Delta x^2 + \Delta y^2}$ | Exemple travaillé |
| Vérifier un alignement | colinéarité, produit en croix nul | Exercices 2 et 5 |
| Reconnaître un parallélogramme | $\vec{AB} = \vec{DC}$, ou diagonales de même milieu | Exercices 3 et 7 |
| Répartir des trous régulièrement | pas $= \vec{AB}$ divisé par le nombre d'intervalles | Exercice 4 |
| Équilibrer des forces | somme des vecteurs force $= \vec{0}$ | Exercice 5 |
| Suivre un programme en relatif | Chasles : additionner les déplacements | Exercices 6 et 7 |
| Vérifier qu'un contour est fermé | somme des vecteurs $= \vec{0}$ | Exercices 6 et 7 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Vecteurs : tout le cours en vidéo](https://youtu.be/aSSDBNn_rRI)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Démontrer que des vecteurs sont colinéaires](https://youtu.be/FjUbd9Pbhmg)
- [YouTube — vecteurs et coordonnées, seconde](https://www.youtube.com/results?search_query=vecteurs+coordonn%C3%A9es+seconde+cours)
- [YouTube — relation de Chasles](https://www.youtube.com/results?search_query=relation+de+chasles+vecteurs+seconde)
- [YouTube — colinéarité de deux vecteurs](https://www.youtube.com/results?search_query=colin%C3%A9arit%C3%A9+deux+vecteurs+seconde)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
