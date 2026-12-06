---
titre: Repères, coordonnées et vecteurs : le plan cartésien
niveau: debutant
classe: Seconde
tags: [seconde, repère, coordonnées, vecteurs, Chasles, colinéarité, commande numérique]
ordre: 3
resume: Un repère donne une adresse à chaque point, un vecteur décrit un déplacement. La relation de Chasles enchaîne les déplacements, Pythagore donne leur longueur, et la colinéarité teste un alignement : c'est le langage des programmes de commande numérique.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Vient de** : [Pythagore](pythagore-controle-equerre.md) · [Thalès](thales-mise-a-lechelle.md) · **Sert à** : [produit scalaire](produit-scalaire.md), [géométrie dans l'espace](geometrie-espace.md), [matrices et rotations](matrices-rotations.md), [torseurs et statique](torseurs-statique.md)

# Ce que la notion représente

## Un repère donne une adresse à chaque point

Sur une fraiseuse à commande numérique, la table se déplace selon deux axes perpendiculaires, X et Y. On choisit un point zéro, l'**origine** $O$, et chaque position de l'outil se repère par deux nombres : la cote en X et la cote en Y. Le point $M(120 \,; 45)$ est à 120 mm de l'origine selon X et à 45 mm selon Y. Un **repère**, c'est cela : une origine, deux axes gradués, et chaque point reçoit une adresse.

## Un vecteur est un déplacement

Aller de $A$ à $B$, c'est avancer d'une certaine quantité en X et d'une certaine quantité en Y. Ce déplacement est le **vecteur** $\vec{AB}$. Ses coordonnées sont les **différences** de coordonnées : arrivée moins départ. Un vecteur ne dépend pas du point de départ : « avancer de 70 en X et monter de 60 en Y » est le même déplacement, qu'on parte de $A$ ou d'ailleurs. On le dessine comme une flèche.

La **longueur** de ce déplacement (sa **norme**) se calcule avec Pythagore : les deux écarts $\Delta x$ et $\Delta y$ sont les côtés d'un triangle rectangle dont le déplacement est l'hypoténuse.

## Enchaîner des déplacements : la relation de Chasles

Aller de $A$ à $B$, puis de $B$ à $C$, revient à aller de $A$ à $C$. On met les flèches **bout à bout**, la fin de l'une au début de la suivante, et on additionne leurs coordonnées. C'est exactement ce que fait une machine qui exécute un programme ligne par ligne.

## Deux vecteurs de même direction : la colinéarité

Deux vecteurs sont **colinéaires** quand l'un est un multiple de l'autre : $\vec{v} = k\,\vec{u}$. Ils ont la même direction (ils sont parallèles), dans le même sens si $k > 0$, en sens contraire si $k < 0$. C'est [Thalès](thales-mise-a-lechelle.md) écrit en coordonnées, et c'est le test d'alignement de trois points.

```mermaid
flowchart TB
    R["Repère :<br/>origine + axes X, Y"] --> P["Point = adresse<br/>M(x ; y)"]
    P --> V["Vecteur = déplacement<br/>arrivée − départ"]
    V --> N["Longueur :<br/>Pythagore"]
    V --> C["Chasles :<br/>bout à bout"]
    V --> K["Colinéarité :<br/>v = k·u"]
```

> **À retenir** : un point est une **adresse**, un vecteur est un **déplacement**. Les coordonnées d'un vecteur sont **arrivée moins départ**, et on enchaîne des déplacements en additionnant leurs coordonnées.

# Les formules

## Coordonnées et longueur d'un vecteur

Pour $A(x_A \,; y_A)$ et $B(x_B \,; y_B)$ :

$$\vec{AB} = \begin{pmatrix} x_B - x_A \\ y_B - y_A \end{pmatrix}$$

$$AB = \lVert \vec{AB} \rVert = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}$$

**Ce que cela représente.** Sur le dessin, $A(20 \,; 15)$ et $B(90 \,; 75)$. Le déplacement vaut $\Delta x = 90 - 20 = 70$ et $\Delta y = 75 - 15 = 60$ : ce sont les deux côtés du triangle rectangle en pointillés. La longueur est l'hypoténuse :

$$AB = \sqrt{70^2 + 60^2} = \sqrt{8\,500} \approx 92{,}2 \text{ mm}$$

![Les points A(20 ; 15) et B(90 ; 75) dans un repère ; le vecteur AB et le triangle rectangle de côtés Δx = 70 et Δy = 60 ; la longueur AB vaut environ 92,2](img/vec-coord.svg)

## La relation de Chasles

$$\vec{AB} + \vec{BC} = \vec{AC}$$

En coordonnées, on additionne composante par composante.

**Ce que cela représente.** Sur le dessin, $\vec{AB} = (30 \,; 40)$ puis $\vec{BC} = (-10 \,; 25)$. Mis bout à bout, ils mènent de $A$ à $C$ :

$$\vec{AC} = \begin{pmatrix} 30 + (-10) \\ 40 + 25 \end{pmatrix} = \begin{pmatrix} 20 \\ 65 \end{pmatrix}$$

![Les vecteurs AB = (30 ; 40) et BC = (−10 ; 25) mis bout à bout ; le vecteur AC = (20 ; 65) va directement de A à C](img/vec-chasles.svg)

## La colinéarité

$$\vec{u} \text{ et } \vec{v} \text{ colinéaires} \iff \vec{v} = k\,\vec{u}$$

Sans calculer $k$, on teste l'égalité des produits en croix : pour $\vec{u}(x \,; y)$ et $\vec{v}(x' \,; y')$,

$$x\,y' - y\,x' = 0$$

**Ce que cela représente.** Sur le dessin, $\vec{u} = (2 \,; 3)$. Le vecteur $1{,}5\,\vec{u} = (3 \,; 4{,}5)$ a la même direction et le même sens ; $-\vec{u} = (-2 \,; -3)$ a la même direction et le sens contraire. Le vecteur $\vec{w} = (3 \,; 4)$ n'est pas colinéaire à $\vec{u}$ : $2 \times 4 - 3 \times 3 = -1 \neq 0$.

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

Jusqu'ici, la géométrie décrivait des **figures**. Avec les repères, elle décrit des **positions et des mouvements**, le langage exact des machines à commande numérique. La distance entre deux points est [Pythagore](pythagore-controle-equerre.md) appliqué aux écarts de coordonnées, et la colinéarité est [Thalès](thales-mise-a-lechelle.md). La suite du fil rend les vecteurs plus puissants : le [produit scalaire](produit-scalaire.md) mesure les angles et projette, la [géométrie dans l'espace](geometrie-espace.md) ajoute la coordonnée Z, les [matrices](matrices-rotations.md) tournent les vecteurs, et les [torseurs](torseurs-statique.md) leur font porter des forces.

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

On retrouve bien $C$ : $20 + 130 = 150$ et $15 + 60 = 75$. Le chemin $A \to B \to C$ mesure $92{,}2 + 60 = 152{,}2$ mm, alors que la ligne droite $A \to C$ ne mesure que $\sqrt{130^2 + 60^2} \approx 143{,}2$ mm.

![Le repère de la pièce avec les trous A(20 ; 15), B(90 ; 75), C(150 ; 75) ; les vecteurs AB = (70 ; 60) et BC = (60 ; 0) ; le vecteur AC = (130 ; 60) en pointillés](img/vec-graphe-ex.svg)

**Sur le graphe.** Les trois trous sont placés à leurs cotes exactes. Les flèches bleue et orange sont les deux déplacements de l'outil ; la flèche violette en pointillés est leur somme $\vec{AC}$, qui ferme le triangle. Le chemin par $B$ est plus long que la flèche directe : on additionne les vecteurs, pas les longueurs.

# Pièges classiques

> **Piège classique** : confondre point et vecteur. $B(90 \,; 75)$ est une **adresse** ; $\vec{AB} = (70 \,; 60)$ est un **déplacement**. Écrire $\vec{AB} = (90 \,; 75)$ est faux : il faut la **différence** arrivée moins départ.

> **Piège n°2** : mal enchaîner dans Chasles. Dans $\vec{AB} + \vec{BC} = \vec{AC}$, la **fin** du premier vecteur est le **début** du second. La somme $\vec{AB} + \vec{AC}$ ne se simplifie pas de cette façon.

> **Piège n°3** : additionner des longueurs au lieu de vecteurs. En général $AB + BC \neq AC$ : le chemin par $B$ est plus long que la ligne droite. On additionne les **coordonnées**, puis on calcule la longueur si besoin.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Distances et alignement de trois trous

Trois trous ont pour centres $P(10 \,; 20)$, $Q(50 \,; 80)$ et $R(70 \,; 110)$ (en mm).

1. Calculer les distances $PQ$ et $PR$.
2. Les trois centres sont-ils alignés ?

**Solution**

1. **Vecteurs puis longueurs.**

   $$\vec{PQ} = \begin{pmatrix} 40 \\ 60 \end{pmatrix} \qquad PQ = \sqrt{1\,600 + 3\,600} = \sqrt{5\,200} \approx 72{,}1 \text{ mm}$$

   $$\vec{PR} = \begin{pmatrix} 60 \\ 90 \end{pmatrix} \qquad PR = \sqrt{3\,600 + 8\,100} = \sqrt{11\,700} \approx 108{,}2 \text{ mm}$$

2. **Colinéarité.** $\vec{PR} = 1{,}5\,\vec{PQ}$ (car $60 = 1{,}5 \times 40$ et $90 = 1{,}5 \times 60$). Produit en croix : $40 \times 90 - 60 \times 60 = 0$. Les vecteurs sont colinéaires et partent du même point $P$ : les trois centres sont **alignés**, et $PR$ vaut bien $1{,}5 \times PQ$ ($1{,}5 \times 72{,}1 \approx 108{,}2$).

![Les trous P(10 ; 20), Q(50 ; 80) et R(70 ; 110) sur une même droite ; le vecteur PR est 1,5 fois le vecteur PQ](img/vec-graphe-ex1.svg)

**Sur le graphe.** Les trois centres sont sur la même droite (en pointillés). La flèche $\vec{PR}$ prolonge exactement $\vec{PQ}$, une fois et demie plus longue : c'est la colinéarité vue sur le plan.

## Exercice 2 — Quatre trous en parallélogramme

Une plaque porte quatre trous $A(10 \,; 10)$, $B(70 \,; 20)$, $C(80 \,; 60)$ et $D(20 \,; 50)$ (en mm).

1. Calculer $\vec{AB}$ et $\vec{DC}$. Que peut-on dire du quadrilatère $ABCD$ ?
2. Calculer les milieux des diagonales $[AC]$ et $[BD]$. Conclure.

**Solution**

1. **Vecteurs.**

   $$\vec{AB} = \begin{pmatrix} 60 \\ 10 \end{pmatrix} \qquad \vec{DC} = \begin{pmatrix} 80 - 20 \\ 60 - 50 \end{pmatrix} = \begin{pmatrix} 60 \\ 10 \end{pmatrix}$$

   Les deux vecteurs sont **égaux** : les côtés $[AB]$ et $[DC]$ sont parallèles et de même longueur, donc $ABCD$ est un **parallélogramme**.

2. **Milieux.** Le milieu d'un segment a pour coordonnées la moyenne des coordonnées des extrémités :

   $$I_{AC} = \left(\frac{10 + 80}{2} \,; \frac{10 + 60}{2}\right) = (45 \,; 35) \qquad I_{BD} = \left(\frac{70 + 20}{2} \,; \frac{20 + 50}{2}\right) = (45 \,; 35)$$

   Les diagonales ont le même milieu : c'est une autre preuve que $ABCD$ est un parallélogramme. Le point $(45 \,; 35)$ est le centre du motif, utile pour centrer la pièce sur la machine.

![Les quatre trous A, B, C, D formant un parallélogramme ; les vecteurs égaux AB et DC ; les deux diagonales se coupent en leur milieu commun (45 ; 35)](img/vec-graphe-ex2.svg)

**Sur le graphe.** Les flèches $\vec{AB}$ et $\vec{DC}$ (orange) sont identiques : même longueur, même direction, même sens. Les deux diagonales se croisent exactement en $(45 \,; 35)$, le centre du motif.

## Exercice 3 — Vérifier un programme de détourage en relatif (exercice pivot : commande numérique)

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

   Le contour **n'est pas fermé** : l'outil s'arrête en $(0 \,; 5)$, à 5 mm au-dessus de $O$. La dernière ligne devait ramener de $C$ à $O$, soit $\vec{CO} = (0 - 10 \,; 0 - 30) = (-10 \,; -30)$, et non $(-10 \,; -25)$.

3. **Correction et longueur.** La dernière ligne devient `X-10 Y-30`. Longueur du contour :

   $$40 + 30 + 30 + \sqrt{10^2 + 30^2} = 100 + \sqrt{1\,000} \approx 131{,}6 \text{ mm}$$

4. **Retour rapide.**

   $$\vec{OB} = \begin{pmatrix} 40 \\ 30 \end{pmatrix} \qquad OB = \sqrt{1\,600 + 900} = 50 \text{ mm}$$

   au lieu de $40 + 30 = 70$ mm par $A$ : **20 mm de gagnés** à chaque pièce (Pythagore dans le triangle rectangle $OAB$).

```python run
from math import hypot
programme = [(40, 0), (0, 30), (-30, 0), (-10, -25)]
x, y = 0, 0
for dx, dy in programme:
    x, y = x + dx, y + dy
    print(f"déplacement ({dx:>4} ; {dy:>4})  ->  outil en ({x} ; {y})")
print("contour fermé" if (x, y) == (0, 0) else f"NON fermé : écart ({x} ; {y})")
programme[-1] = (-10, -30)
print(f"longueur corrigée : {sum(hypot(dx, dy) for dx, dy in programme):.1f} mm")
```

![Le trajet programmé, à l'échelle : O, A, B, C, puis la dernière flèche qui s'arrête en (0 ; 5) au lieu de O ; un zoom montre l'écart de 5 mm ; la ligne corrigée CO = (−10 ; −30) en vert ; le retour rapide OB de 50 mm en pointillés](img/vec-graphe-ex3.svg)

**Sur le graphe.** Les trois premières flèches suivent bien le contour. La quatrième (rouge) part de $C$ mais s'arrête en $(0 \,; 5)$ : le zoom montre l'écart de 5 mm avec $O$, invisible à l'échelle de la pièce mais bien réel sur la machine. La flèche verte est la ligne corrigée, qui revient exactement en $O$. Le trait gris en pointillés est le retour rapide $O \to B$, de 50 mm.

**Décision : on ne lance pas le programme tel quel ; on corrige la dernière ligne en `X-10 Y-30` (somme des vecteurs nulle, contour fermé de 131,6 mm), sinon le détourage laisse une marche de 5 mm, et on programme le retour rapide en ligne droite O → B (50 mm au lieu de 70).**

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
| Trouver le déplacement de $A$ vers $B$ | $\vec{AB} = (x_B - x_A \,; y_B - y_A)$ | Les formules |
| Calculer une distance | $\sqrt{\Delta x^2 + \Delta y^2}$ | Exemple travaillé |
| Vérifier un alignement | colinéarité, produit en croix nul | Exercice 1 |
| Reconnaître un parallélogramme | $\vec{AB} = \vec{DC}$, ou diagonales de même milieu | Exercice 2 |
| Suivre un programme en relatif | Chasles : additionner les déplacements | Exercice 3 |
| Vérifier qu'un contour est fermé | somme des vecteurs $= \vec{0}$ | Exercice 3 |

# Ressources et liens

- [YouTube — vecteurs et coordonnées, seconde](https://www.youtube.com/results?search_query=vecteurs+coordonn%C3%A9es+seconde+cours)
- [YouTube — relation de Chasles](https://www.youtube.com/results?search_query=relation+de+chasles+vecteurs+seconde)
- [YouTube — colinéarité de deux vecteurs](https://www.youtube.com/results?search_query=colin%C3%A9arit%C3%A9+deux+vecteurs+seconde)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
