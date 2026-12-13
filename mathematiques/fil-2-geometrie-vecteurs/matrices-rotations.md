---
titre: Matrices et rotations : tourner les vecteurs
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, matrices, rotation, transformation, produit matriciel, déterminant, 3D]
ordre: 6
resume: Une matrice est une machine qui transforme les vecteurs ; ses colonnes sont les images des vecteurs de base. La matrice de rotation R(θ) tourne sans déformer, enchaîner deux transformations revient à multiplier leurs matrices, et l'ordre compte : c'est le cœur des changements de repère en commande numérique et en robotique.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Vient de** : [repères et vecteurs](reperes-vecteurs.md) · [géométrie dans l'espace](geometrie-espace.md) · [cercle trigonométrique](../fil-3-trigonometrie/radians-cercle-trigo.md) (fil 3) · **Sert à** : [changement de base](changement-de-base-complexes.md), [algèbre linéaire](algebre-lineaire.md) (F212), [torseurs et statique](torseurs-statique.md)

> **Programme officiel** · Programme de mathématiques expertes de terminale générale (BO spécial n° 8 du 25 juillet 2019) · partie « Graphes et matrices » : calcul matriciel (produit, inverse et puissances de matrices carrées d'ordre 2 ou 3), représentation matricielle de transformations géométriques du plan (rotations et symétries en exemples) ; le déterminant d'une matrice 2 × 2, absent de ce programme, sert ici d'approfondissement

# Ce que la notion représente

## Une machine à transformer les flèches

<!-- zone-niveau machine-matrice : Seconde → Terminale -->
::: niveau Seconde
Une règle de calcul peut changer chaque vecteur $(x \,; y)$ en un nouveau vecteur. Prenons la règle « nouvelle abscisse $2x + y$, nouvelle ordonnée $y$ ». Le vecteur $(1 \,; 1)$ devient :

$$(2 \times 1 + 1 \,; 1) = (3 \,; 1)$$

On range les nombres 2, 1, 0 et 1 de cette règle dans un tableau : c'est une **matrice**. Les matrices sont étudiées en Terminale, dans l'option mathématiques expertes.
:::

::: niveau Première
Une **matrice** est un tableau de nombres qui agit comme une machine : on lui donne un vecteur, elle rend un autre vecteur. Avec la règle « nouvelle abscisse $2x + y$, nouvelle ordonnée $y$ », le vecteur $(1 \,; 1)$ devient $(3 \,; 1)$.

Selon ses nombres, la machine peut tourner le vecteur sans changer sa norme, l'allonger ou le renvoyer dans un miroir. Ce calcul est étudié en Terminale, dans l'option mathématiques expertes.
:::

::: niveau Terminale
Une **matrice** est un tableau de nombres qui agit comme une machine : on lui donne un vecteur, elle rend un autre vecteur. Selon ses nombres, elle peut tourner le vecteur, l'allonger, l'écraser ou le renvoyer dans un miroir.

En commande numérique, c'est ainsi qu'on passe des cotes du dessin de la pièce aux cotes de la machine quand la pièce est posée de travers.
:::

::: facile
Une **matrice** est un tableau de nombres.
On lui donne un vecteur.
Elle rend un autre vecteur.
Elle peut tourner, allonger ou retourner le vecteur.
:::

## Lire une matrice dans ses colonnes

<!-- zone-niveau colonnes-matrice : Seconde → Terminale -->
::: niveau Seconde
Dans une base orthonormée $(\vec{e}_1, \vec{e}_2)$, le vecteur $(1 \,; 1)$ s'écrit $\vec{e}_1 + \vec{e}_2$. Avec la règle du paragraphe précédent, $\vec{e}_1$ devient $(2 \,; 0)$ et $\vec{e}_2$ devient $(1 \,; 1)$. L'image de $(1 \,; 1)$ est la somme de ces deux vecteurs :

$$(2 \,; 0) + (1 \,; 1) = (3 \,; 1)$$

Le carré de côté 1 devient un parallélogramme de base 2 et de hauteur 1, donc d'aire 2. Le déterminant de deux vecteurs, vu en Seconde, donne aussi 2 :

$$\det\big((2 \,; 0), (1 \,; 1)\big) = 2 \times 1 - 0 \times 1 = 2$$

:::

::: niveau Première
Pour savoir ce que fait une matrice, on regarde où vont les deux vecteurs de base $\vec{e}_1 = (1 \,; 0)$ et $\vec{e}_2 = (0 \,; 1)$ : leurs images sont ses deux **colonnes**. Ici $\vec{e}_1$ va en $(2 \,; 0)$ et $\vec{e}_2$ en $(1 \,; 1)$.

Le vecteur $(x \,; y)$ vaut $x\,\vec{e}_1 + y\,\vec{e}_2$ : son image est $x$ fois la première colonne plus $y$ fois la seconde. Pour $(1 \,; 1)$, on obtient $(2 \,; 0) + (1 \,; 1) = (3 \,; 1)$. Le carré unité devient un parallélogramme d'aire 2.
:::

::: niveau Terminale
Pour savoir ce que fait une matrice $2 \times 2$, il suffit de regarder ses deux colonnes : la première est l'image du vecteur $\vec{e}_1 = (1 \,; 0)$, la seconde l'image de $\vec{e}_2 = (0 \,; 1)$.

Tout le reste s'en déduit : le vecteur $(x \,; y)$, qui vaut $x\,\vec{e}_1 + y\,\vec{e}_2$, a pour image $x$ fois la première colonne plus $y$ fois la seconde. Le carré unité devient un parallélogramme construit sur les deux colonnes.
:::

::: facile
Une matrice a des **colonnes**.
La 1re colonne montre où va la flèche $(1 \,; 0)$.
La 2e colonne montre où va la flèche $(0 \,; 1)$.
Avec ces 2 colonnes, on connaît toute la matrice.
:::

## Tourner sans déformer

<!-- zone-niveau rotation-sans-deformer : Seconde → Terminale -->
::: niveau Seconde
Faisons tourner $\vec{e}_1$, de longueur 1, d'un angle de 30°. Sa flèche devient l'hypoténuse d'un triangle rectangle posé sur l'axe des abscisses. Le côté adjacent vaut $\cos 30° \approx 0{,}866$ et le côté opposé vaut $\sin 30° = 0{,}5$. Donc $\vec{e}_1$ arrive en $(\cos 30° \,; \sin 30°) \approx (0{,}866 \,; 0{,}5)$.

Une rotation ne change pas les longueurs. Le vecteur $(2 \,; 1)$, de norme $\sqrt{5}$, arrive en $\approx (1{,}232 \,; 1{,}866)$ :

$$\sqrt{1{,}232^2 + 1{,}866^2} \approx 2{,}236 \approx \sqrt{5}$$

:::

::: niveau Première
Une **rotation** d'angle $\theta$ envoie $\vec{e}_1$ sur le point $(\cos\theta \,; \sin\theta)$ du [cercle trigonométrique](../fil-3-trigonometrie/radians-cercle-trigo.md), et $\vec{e}_2$ sur $(-\sin\theta \,; \cos\theta)$. Pour $\theta = 30°$, on obtient $\approx (0{,}866 \,; 0{,}5)$ et $\approx (-0{,}5 \,; 0{,}866)$.

Ces deux vecteurs ont pour norme 1, car $\cos^2\theta + \sin^2\theta = 1$. Leur produit scalaire est nul : ils restent perpendiculaires.

$$\cos\theta \times (-\sin\theta) + \sin\theta \times \cos\theta = 0$$

La rotation ne change donc ni les longueurs ni les angles.
:::

::: niveau Terminale
Une **rotation** d'angle $\theta$ envoie $\vec{e}_1$ sur $(\cos\theta \,; \sin\theta)$ et $\vec{e}_2$ sur $(-\sin\theta \,; \cos\theta)$ : ce sont les points du [cercle trigonométrique](../fil-3-trigonometrie/radians-cercle-trigo.md). Ces deux colonnes forment la matrice de rotation. Une rotation ne change ni les longueurs ni les aires ; son **déterminant**, qui mesure le facteur de changement des aires, vaut 1.
:::

::: facile
Une **rotation** fait tourner les flèches d'un angle $\theta$.
Ses colonnes utilisent $\cos\theta$ et $\sin\theta$.
Elle garde les longueurs.
Elle garde aussi les angles.
:::

## Enchaîner : multiplier, et l'ordre compte

Appliquer une transformation $A$, puis une transformation $B$, revient à appliquer la seule matrice $B \times A$. Ce produit se lit **de droite à gauche** : c'est $A$ qui agit en premier. Et en général $B \times A \neq A \times B$ : tourner puis renverser n'est pas renverser puis tourner.

```mermaid
flowchart TB
    V["Vecteur v"] --> A["Matrice A :<br/>1re transformation"]
    A --> B["Matrice B :<br/>2e transformation"]
    B --> W["Image : B × A × v"]
    C["Colonnes de A :<br/>images de e₁ et e₂"] --> A
    D["det A :<br/>facteur des aires"] --> A
```

> **À retenir** : **appliquer une matrice, c'est multiplier**. Ses colonnes sont les images des vecteurs de base. Enchaîner deux transformations, c'est multiplier les matrices, **dans l'ordre inverse de leur application**.

::: facile
On fait une transformation $A$, puis une transformation $B$.
On calcule le produit $B \times A$.
On lit ce produit de droite à gauche.
Attention : l'**ordre** change souvent le résultat.
:::

# Les formules

## Le produit matrice × vecteur

$$\begin{pmatrix} a & b \\ c & d \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} a\,x + b\,y \\ c\,x + d\,y \end{pmatrix}$$

Le déterminant mesure le facteur de changement des aires :

$$\det \begin{pmatrix} a & b \\ c & d \end{pmatrix} = a\,d - b\,c$$

**Ce que cela représente.**

- **Données.** Sur le dessin, $M = \begin{pmatrix} 2 & 1 \\ 0 & 1 \end{pmatrix}$ : $\vec{e}_1$ devient $(2 \,; 0)$ et $\vec{e}_2$ devient $(1 \,; 1)$.
- **Méthode.** On applique la règle du produit au vecteur $(1 \,; 1)$ :

  $$M \begin{pmatrix} 1 \\ 1 \end{pmatrix} = \begin{pmatrix} 2 + 1 \\ 0 + 1 \end{pmatrix} = \begin{pmatrix} 3 \\ 1 \end{pmatrix}$$

- **Résultat.** L'image est la somme des deux colonnes ; le carré unité devient un parallélogramme d'aire $\det M = 2 \times 1 - 1 \times 0 = 2$.
- **Interprétation.** Les colonnes suffisent à dessiner l'effet de la matrice.

![À gauche, le carré unité construit sur e₁ et e₂ et le vecteur (1 ; 1). À droite, son image par M : le parallélogramme construit sur (2 ; 0) et (1 ; 1), d'aire 2, et le vecteur image (3 ; 1)](img/mat-colonnes.svg)

## La matrice de rotation

$$R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$$

En 3D, la rotation autour de l'axe Z laisse la cote $z$ inchangée :

$$R_z(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{pmatrix}$$

Les rotations s'additionnent, et tourner de $-\theta$ défait la rotation :

$$R(\theta_1)\,R(\theta_2) = R(\theta_1 + \theta_2) \qquad R(-\theta) = R(\theta)^{-1} \qquad \det R(\theta) = \cos^2\theta + \sin^2\theta = 1$$

**Ce que cela représente.**

- **Données.** Sur le dessin, $\theta = 30°$ : $\vec{e}_1$ arrive en $\approx (0{,}866 \,; 0{,}5)$ et $\vec{e}_2$ en $\approx (-0{,}5 \,; 0{,}866)$, deux points du cercle de rayon 1.
- **Méthode.** On fait tourner le vecteur $(2 \,; 1)$ :

  $$R(30°)\begin{pmatrix} 2 \\ 1 \end{pmatrix} \approx \begin{pmatrix} 2 \times 0{,}866 - 0{,}5 \\ 2 \times 0{,}5 + 0{,}866 \end{pmatrix} = \begin{pmatrix} 1{,}232 \\ 1{,}866 \end{pmatrix}$$

- **Résultat.** La longueur reste $\sqrt{1{,}232^2 + 1{,}866^2} \approx \sqrt{5} \approx 2{,}236$.
- **Interprétation.** La rotation ne déforme pas.

![Rotation de 30° : e₁ et e₂ et leurs images sur le cercle unité ; le vecteur (2 ; 1) et son image ≈ (1,232 ; 1,866), de même longueur √5](img/mat-rotation.svg)

## Enchaîner deux transformations

Appliquer $A$ puis $B$ :

$$B\,(A\,\vec{v}) = (B \times A)\,\vec{v}$$

**Ce que cela représente.**

- **Données.** Sur le dessin, $R = R(90°)$ et le miroir $S = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, appliqués à $\vec{v} = (2 \,; 1)$.
- **Méthode.** Tourner puis renverser : $S\,R\,\vec{v} = S\,(-1 \,; 2) = (-1 \,; -2)$. Renverser puis tourner : $R\,S\,\vec{v} = R\,(2 \,; -1) = (1 \,; 2)$.
- **Résultat.** $S\,R\,\vec{v} \neq R\,S\,\vec{v}$.
- **Interprétation.** Les deux chemins n'arrivent pas au même point : l'ordre compte.

![Le vecteur v = (2 ; 1). Chemin 1 : rotation de 90° vers (−1 ; 2), puis miroir vers (−1 ; −2). Chemin 2 : miroir vers (2 ; −1), puis rotation vers (1 ; 2). Les deux résultats diffèrent](img/mat-ordre.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $A\,\vec{v}$ | image du vecteur $\vec{v}$ par la machine $A$ | cote machine d'un point coté sur la pièce |
| colonnes de $A$ | images de $\vec{e}_1$ et $\vec{e}_2$ | axes de la pièce vus depuis la machine |
| $R(\theta)$ | rotation d'angle $\theta$ | pièce posée de travers, axe rotatif C |
| $B \times A$ | $A$ d'abord, $B$ ensuite | enchaînement de deux axes d'un robot |
| $\det A$ | facteur des aires ; signe : miroir ou non | $\det = 1$ : déplacement sans déformation |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    V["Vecteurs :<br/>déplacements"] --> E["Espace : 3 cotes"]
    E --> M["Matrices :<br/>tourner, enchaîner"]
    T["Cercle trigo<br/>(fil 3)"] --> M
    M --> C["Changement de base :<br/>eⁱᶿ = la rotation"]
    M --> A["Algèbre linéaire,<br/>torseurs (BUT)"]
```

Jusqu'ici, les vecteurs étaient **décrits** ; les matrices les **transforment**. Les colonnes de $R(\theta)$ viennent du [cercle trigonométrique](../fil-3-trigonometrie/radians-cercle-trigo.md). En Terminale, les matrices font partie de l'option **mathématiques expertes**.

Le chapitre [changement de base](changement-de-base-complexes.md) montrera que la rotation 2D est exactement la multiplication par $e^{i\theta}$. L'[algèbre linéaire](algebre-lineaire.md) du BUT généralise tout cela aux matrices $3 \times 3$ et aux systèmes d'équations.

# Exemple travaillé

**Une pièce est posée sur la table tournée de 90° : ses axes sont ceux de la machine tournés de 90°. Un trou est coté $(50 \,; 10)$ dans le repère de la pièce. Quelles sont ses cotes dans le repère de la machine ?**

**Étape 1, écrire la matrice.** Avec $\cos 90° = 0$ et $\sin 90° = 1$ :

$$R(90°) = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$$

Ses colonnes sont les axes de la pièce vus depuis la machine : l'axe $x$ de la pièce pointe selon $+Y$ machine, son axe $y$ selon $-X$ machine.

**Étape 2, appliquer la matrice.**

$$R(90°)\begin{pmatrix} 50 \\ 10 \end{pmatrix} = \begin{pmatrix} 0 \times 50 - 1 \times 10 \\ 1 \times 50 + 0 \times 10 \end{pmatrix} = \begin{pmatrix} -10 \\ 50 \end{pmatrix}$$

**Étape 3, interpréter.** Le trou est aux cotes machine $(-10 \,; 50)$. Il n'a pas bougé : on l'a seulement relu dans un autre repère.

On vérifie la distance à l'origine : $\sqrt{50^2 + 10^2} = \sqrt{(-10)^2 + 50^2} \approx 51{,}0$ mm dans les deux repères.

![Le repère machine (X, Y) et le repère pièce tourné de 90° (x selon +Y, y selon −X) ; le même trou a pour cotes (50 ; 10) dans la pièce et (−10 ; 50) dans la machine](img/mat-graphe-ex.svg)

**Sur le graphe.**

- **Trou.** Le point violet est au même endroit dans les deux lectures.
- **Axes de la pièce (orange).** On avance de 50 sur $x$ (vers le haut), puis de 10 sur $y$ (vers la gauche).
- **Axes de la machine (gris).** On lit $-10$ en X et $50$ en Y.
- **Interprétation.** Un changement de repère change les cotes, pas le point.

# Pièges classiques

> **Piège classique** : inverser l'ordre du produit. $(B \times A)\,\vec{v}$ applique **d'abord** $A$, **ensuite** $B$ : on lit de droite à gauche. En général $A \times B \neq B \times A$, et c'est la première source d'erreurs en robotique.

> **Piège n°2** : croire que toute matrice de déterminant 1 est une rotation. $\begin{pmatrix} 2 & 0 \\ 0 & 0{,}5 \end{pmatrix}$ a un déterminant égal à 1 mais étire et écrase. Une rotation a des colonnes **de longueur 1 et perpendiculaires**, et un déterminant égal à 1. Un déterminant égal à $-1$ trahit un **miroir**.

> **Piège n°3** : mélanger les repères dans un calcul. La formule « cotes machine $= R \times$ cotes pièce $+$ translation » exige un vecteur exprimé **dans le repère pièce**. Mélanger les cotes de deux repères donne des résultats plausibles et faux.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Rotations successives

Appliquer $R(90°)$ puis $R(180°)$ au vecteur $(3 \,; 1)$, d'abord pas à pas, puis avec une seule matrice. Vérifier.

**Solution**

1. **Pas à pas.**

   $$R(90°)\begin{pmatrix} 3 \\ 1 \end{pmatrix} = \begin{pmatrix} -1 \\ 3 \end{pmatrix} \qquad R(180°)\begin{pmatrix} -1 \\ 3 \end{pmatrix} = \begin{pmatrix} 1 \\ -3 \end{pmatrix}$$

2. **Une seule matrice.** Les rotations s'additionnent : $R(180°) \times R(90°) = R(270°)$, avec $\cos 270° = 0$ et $\sin 270° = -1$ :

   $$R(270°) = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} \qquad R(270°)\begin{pmatrix} 3 \\ 1 \end{pmatrix} = \begin{pmatrix} 1 \\ -3 \end{pmatrix}$$

   Même résultat : l'enchaînement est une seule rotation de 270°.

::: demonstration

**Données.** $\vec{v} = (3 \,; 1)$ ; $R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$.

**Raisonnement.** Démonstration directe : on applique les deux rotations l'une après l'autre, puis leur produit, et on compare les deux résultats.

Avec $\cos 90° = 0$ et $\sin 90° = 1$, on applique $R(90°)$ :

$$R(90°)\begin{pmatrix} 3 \\ 1 \end{pmatrix} = \begin{pmatrix} 0 \times 3 - 1 \times 1 \\ 1 \times 3 + 0 \times 1 \end{pmatrix} = \begin{pmatrix} -1 \\ 3 \end{pmatrix}$$

Avec $\cos 180° = -1$ et $\sin 180° = 0$, on applique $R(180°)$ au résultat :

$$R(180°)\begin{pmatrix} -1 \\ 3 \end{pmatrix} = \begin{pmatrix} (-1) \times (-1) - 0 \times 3 \\ 0 \times (-1) + (-1) \times 3 \end{pmatrix} = \begin{pmatrix} 1 \\ -3 \end{pmatrix}$$

On calcule le produit des deux matrices, $R(90°)$ agissant en premier :

$$R(180°) \times R(90°) = \begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix} \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$$

C'est $R(270°)$, puisque $\cos 270° = 0$ et $\sin 270° = -1$. On l'applique à $\vec{v}$ :

$$\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} \begin{pmatrix} 3 \\ 1 \end{pmatrix} = \begin{pmatrix} 1 \\ -3 \end{pmatrix}$$

**Conclusion.** Les deux calculs donnent $(1 \,; -3)$ : $R(180°) \times R(90°) = R(270°)$.

:::

```python run
from math import cos, sin, radians


def rotation_matrix(angle_degrees):
    """Rotation matrix, exact for a multiple of 90° (cos and sin are rounded)."""
    angle = radians(angle_degrees)
    cosine = round(cos(angle))
    sine = round(sin(angle))
    return [[cosine, -sine], [sine, cosine]]


def apply(matrix, vector):
    """Image of the vector: (a x + b y ; c x + d y)."""
    x, y = vector
    return [matrix[0][0] * x + matrix[0][1] * y,
            matrix[1][0] * x + matrix[1][1] * y]


def multiply(left, right):
    """Product left × right: right acts first."""
    return [[sum(left[row][k] * right[k][column] for k in range(2))
             for column in range(2)]
            for row in range(2)]


vector = [3, 1]
after_90 = apply(rotation_matrix(90), vector)
after_180 = apply(rotation_matrix(180), after_90)
product = multiply(rotation_matrix(180), rotation_matrix(90))
direct = apply(product, vector)
print("après R(90°) :", after_90)
print("puis R(180°) :", after_180)
print("R(180°) × R(90°) =", product, "; R(270°) =", rotation_matrix(270))
print("produit appliqué à v :", direct)
```

![Le vecteur (3 ; 1), son image (−1 ; 3) après 90°, puis (1 ; −3) après 180° de plus ; la flèche directe de 270° arrive au même point ; tous sur le cercle de rayon √10](img/mat-graphe-ex1.svg)

**Sur le graphe.**

- **Cercle.** Les trois vecteurs ont la même longueur $\sqrt{10} \approx 3{,}16$ : ils sont sur le même cercle.
- **Arcs.** Les deux rotations successives (90° puis 180°) et le grand arc de 270° arrivent au même point $(1 \,; -3)$.
- **Interprétation.** L'enchaînement de deux rotations est une seule rotation.

## Exercice 2 — Rotation, miroir ou déformation ?

Pour chaque matrice, calculer le déterminant, la longueur des colonnes, et dire s'il s'agit d'une rotation, d'un miroir ou d'une déformation :

$$A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} \qquad B = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} \qquad C = \begin{pmatrix} 2 & 0 \\ 0 & 0{,}5 \end{pmatrix}$$

**Solution**

1. **$A$.** $\det A = 0 \times 0 - (-1) \times 1 = 1$ ; colonnes $(0 \,; 1)$ et $(-1 \,; 0)$, de longueur 1 et perpendiculaires : c'est la **rotation** de 90°.
2. **$B$.** $\det B = 1 \times (-1) - 0 = -1$ ; colonnes de longueur 1 et perpendiculaires, mais déterminant négatif : c'est un **miroir** (symétrie par rapport à l'axe des $x$). Le sens de parcours est inversé.
3. **$C$.** $\det C = 2 \times 0{,}5 = 1$ : l'aire est conservée, mais les colonnes mesurent 2 et 0,5. Ce n'est **pas** une rotation : la matrice étire en $x$ et écrase en $y$.

::: demonstration

**Données.** $A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, $B = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, $C = \begin{pmatrix} 2 & 0 \\ 0 & 0{,}5 \end{pmatrix}$.

**Raisonnement.** Raisonnement par disjonction de cas : pour chaque matrice, on calcule le déterminant et les longueurs des colonnes.

On calcule les déterminants, $a\,d - b\,c$ :

$$\det A = 0 \times 0 - (-1) \times 1 = 1 \qquad \det B = 1 \times (-1) - 0 \times 0 = -1 \qquad \det C = 2 \times 0{,}5 - 0 \times 0 = 1$$

On calcule les longueurs des colonnes de $A$ et de $B$ :

$$\sqrt{0^2 + 1^2} = \sqrt{(-1)^2 + 0^2} = 1 \qquad \sqrt{1^2 + 0^2} = \sqrt{0^2 + (-1)^2} = 1$$

On vérifie que les colonnes de $A$ sont perpendiculaires par leur produit scalaire :

$$0 \times (-1) + 1 \times 0 = 0$$

Les colonnes de $C$ mesurent 2 et 0,5 : elles ne sont pas de longueur 1.

**Conclusion.** $A$ est une rotation (colonnes unitaires et perpendiculaires, $\det = 1$) ; $B$ est un miroir ($\det = -1$) ; $C$ conserve les aires mais déforme : ce n'est pas une rotation.

:::

```python run
from math import hypot


def determinant(matrix):
    """Determinant a d - b c."""
    (a, b), (c, d) = matrix
    return a * d - b * c


def column_lengths(matrix):
    """Lengths of the two columns."""
    (a, b), (c, d) = matrix
    return hypot(a, c), hypot(b, d)


matrices = {
    "A": [[0, -1], [1, 0]],
    "B": [[1, 0], [0, -1]],
    "C": [[2, 0], [0, 0.5]],
}
for name, matrix in matrices.items():
    first_length, second_length = column_lengths(matrix)
    print(f"{name} : det = {determinant(matrix):g} ; "
          f"colonnes de longueur {first_length:g} et {second_length:g}")
```

![Le carré unité marqué d'un drapeau, et ses images par A (tourné d'un quart de tour), par B (retourné en miroir, le drapeau change de sens) et par C (étiré en rectangle 2 × 0,5, de même aire)](img/mat-graphe-ex2.svg)

**Sur le graphe.**

- **Drapeau.** Placé dans le coin, il permet de suivre l'orientation.
- **Par $A$.** Le carré tourne sans changer de forme.
- **Par $B$.** Le drapeau se retrouve à l'envers : c'est la marque d'un miroir ($\det = -1$).
- **Interprétation.** Par $C$, le carré devient un rectangle de 2 sur 0,5 : même aire (1), mais forme changée.

## Exercice 3 — Ordre rotation et translation d'une pince de robot (exercice pivot : robotique)

**Énoncé.** La pince d'un robot subit, dans l'ordre, une rotation de 30° autour de l'axe Z, puis une translation $\vec{t} = (100 \,; 0 \,; 0)$ mm. La pointe de l'outil est en $\vec{p} = (20 \,; 0 \,; 0)$ mm dans le repère de la pince.

![Vue de dessus du robot : le bras pivote de 30° autour de l'axe Z, puis se translate de 100 mm selon X ; la pointe de l'outil est à 20 mm du centre de la pince](img/mat-robot.svg)

1. Calculer la position finale de la pointe : $\vec{p}\,' = R_z(30°)\,\vec{p} + \vec{t}$.
2. Un programmeur écrit $\vec{p}\,' = R_z(30°)\,(\vec{p} + \vec{t})$. Quel résultat obtient-il ? Quel est l'écart avec le bon résultat ?
3. Un capteur relève la pointe en $\vec{p}\,' = (117{,}32 \,; 10 \,; 0)$. Retrouver $\vec{p}$ en défaisant les transformations dans l'ordre inverse.

**Solution**

1. **Rotation, puis translation.** Avec $\cos 30° \approx 0{,}866$ et $\sin 30° = 0{,}5$ :

   $$R_z(30°)\begin{pmatrix} 20 \\ 0 \\ 0 \end{pmatrix} \approx \begin{pmatrix} 17{,}32 \\ 10 \\ 0 \end{pmatrix} \qquad \vec{p}\,' \approx \begin{pmatrix} 117{,}32 \\ 10 \\ 0 \end{pmatrix} \text{ mm}$$

2. **Mauvais ordre.** $\vec{p} + \vec{t} = (120 \,; 0 \,; 0)$, puis rotation :

   $$R_z(30°)\begin{pmatrix} 120 \\ 0 \\ 0 \end{pmatrix} \approx \begin{pmatrix} 103{,}92 \\ 60 \\ 0 \end{pmatrix}$$

   Écart entre les deux points :

   $$\sqrt{(117{,}32 - 103{,}92)^2 + (10 - 60)^2} = \sqrt{13{,}40^2 + 50^2} \approx 51{,}8 \text{ mm}$$

   La translation a été tournée avec le point : erreur de plus de 5 cm.

3. **Défaire dans l'ordre inverse.** On retire d'abord la translation, puis on tourne de $-30°$ :

   $$\vec{p}\,' - \vec{t} = \begin{pmatrix} 17{,}32 \\ 10 \\ 0 \end{pmatrix} \qquad R_z(-30°)\begin{pmatrix} 17{,}32 \\ 10 \\ 0 \end{pmatrix} \approx \begin{pmatrix} 17{,}32 \times 0{,}866 + 10 \times 0{,}5 \\ -17{,}32 \times 0{,}5 + 10 \times 0{,}866 \\ 0 \end{pmatrix} \approx \begin{pmatrix} 20 \\ 0 \\ 0 \end{pmatrix}$$

::: demonstration

**Données.** $\vec{p} = (20 \,; 0 \,; 0)$ mm ; rotation $R_z(30°)$ puis translation $\vec{t} = (100 \,; 0 \,; 0)$ mm ; $\cos 30° \approx 0{,}866$, $\sin 30° = 0{,}5$.

**Raisonnement.** Démonstration directe : on compose la rotation et la translation dans les deux ordres, puis on vérifie la transformation inverse.

On tourne la pointe de 30° autour de Z :

$$R_z(30°)\,\vec{p} \approx (20 \times 0{,}866 \,; 20 \times 0{,}5 \,; 0) = (17{,}32 \,; 10 \,; 0)$$

On ajoute la translation :

$$\vec{p}\,' \approx (17{,}32 + 100 \,; 10 \,; 0) = (117{,}32 \,; 10 \,; 0)$$

Dans le mauvais ordre, on translate d'abord, puis on tourne le point $(120 \,; 0 \,; 0)$ :

$$R_z(30°)\,(\vec{p} + \vec{t}) \approx (120 \times 0{,}866 \,; 120 \times 0{,}5 \,; 0) = (103{,}92 \,; 60 \,; 0)$$

L'écart entre les deux points est la norme de leur différence :

$$\sqrt{(117{,}32 - 103{,}92)^2 + (10 - 60)^2} = \sqrt{13{,}40^2 + 50^2} \approx 51{,}8$$

Pour défaire, on retire la translation, puis on tourne de $-30°$ :

$$R_z(-30°)\,(17{,}32 \,; 10 \,; 0) \approx (17{,}32 \times 0{,}866 + 10 \times 0{,}5 \,; -17{,}32 \times 0{,}5 + 10 \times 0{,}866 \,; 0) \approx (20 \,; 0 \,; 0)$$

**Conclusion.** $\vec{p}\,' \approx (117{,}32 \,; 10 \,; 0)$ ; le mauvais ordre donne $\approx (103{,}92 \,; 60 \,; 0)$, à $\approx 51{,}8$ mm ; on retrouve bien $\vec{p} = (20 \,; 0 \,; 0)$.

:::

```python run
from math import cos, sin, radians, hypot

ANGLE_DEGREES = 30
TIP = (20, 0, 0)  # mm, in the frame of the gripper
TRANSLATION = (100, 0, 0)  # mm


def rotate_z(angle_degrees, point):
    """Rotation about the Z axis."""
    angle = radians(angle_degrees)
    x, y, z = point
    return (cos(angle) * x - sin(angle) * y,
            sin(angle) * x + cos(angle) * y,
            z)


def add(u, v):
    return tuple(a + b for a, b in zip(u, v))


def subtract(u, v):
    return tuple(a - b for a, b in zip(u, v))


def shown(point):
    """Coordinates rounded to 0.01 mm (adding 0.0 turns -0.0 into 0.0)."""
    return " ; ".join(f"{round(c, 2) + 0.0:g}" for c in point)


right_order = add(rotate_z(ANGLE_DEGREES, TIP), TRANSLATION)
wrong_order = rotate_z(ANGLE_DEGREES, add(TIP, TRANSLATION))
gap = hypot(right_order[0] - wrong_order[0], right_order[1] - wrong_order[1])
recovered = rotate_z(-ANGLE_DEGREES, subtract(right_order, TRANSLATION))
print(f"bon ordre : ({shown(right_order)}) mm")
print(f"mauvais ordre : ({shown(wrong_order)}) mm")
print(f"écart : {gap:.1f} mm")
print(f"retour : ({shown(recovered)}) mm")
```

![Vue de dessus exacte : le point p = (20 ; 0), son image tournée ≈ (17,32 ; 10), puis translatée en ≈ (117,32 ; 10) ; le mauvais calcul donne ≈ (103,92 ; 60) ; écart ≈ 51,8 mm](img/mat-graphe-ex3.svg)

**Sur le graphe.**

- **Bon ordre (vert).** La pointe tourne de 30° autour de l'origine (petit arc de rayon 20), puis glisse de 100 mm vers la droite.
- **Mauvais ordre (rouge).** La pointe glisse d'abord jusqu'à 120 mm, puis tourne de 30° sur un grand arc de rayon 120 : elle monte jusqu'à $y = 60$.
- **Interprétation.** L'écart entre les deux points d'arrivée mesure $\approx 51{,}8$ mm.

**Décision : on code la transformation dans l'ordre rotation puis translation, $\vec{p}\,' = R_z(30°)\,\vec{p} + \vec{t}$, et on la valide sur un point test avant de lancer le robot : une inversion de l'ordre décale la pince de $\approx 52$ mm, assez pour une collision.**

# Ce qu'il faut retenir

- Appliquer une matrice, c'est multiplier ; ses colonnes sont les images de $\vec{e}_1$ et $\vec{e}_2$ :
  - $\boldsymbol{\begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} a\,x + b\,y \\ c\,x + d\,y \end{pmatrix}}$
  - $\boldsymbol{\det = a\,d - b\,c}$ (facteur des aires)
- La rotation tourne sans déformer :
  - $\boldsymbol{R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}}$
  - $\boldsymbol{R(\theta_1)\,R(\theta_2) = R(\theta_1 + \theta_2)}$
- Enchaîner, c'est multiplier, de droite à gauche :
  - $\boldsymbol{B\,(A\,\vec{v}) = (B \times A)\,\vec{v}}$, et $\boldsymbol{A \times B \neq B \times A}$
- Rotation : colonnes de longueur 1 et perpendiculaires ; un miroir change le signe du déterminant :
  - $\boldsymbol{\det R = 1 \text{ (rotation)}}$
  - $\boldsymbol{\det M = -1 \text{ (miroir)}}$
- Image mentale : les flèches $\vec{e}_1$, $\vec{e}_2$ et leurs images.
- En GMP : repère pièce et repère machine, axes rotatifs, chaînes de robots.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Appliquer une transformation | produit matrice × vecteur | Les formules |
| Savoir ce que fait une matrice | lire ses colonnes, calculer $\det$ | Exercice 2 |
| Tourner un vecteur | $R(\theta)$ | Les formules |
| Passer du repère pièce au repère machine | cotes machine $= R \times$ cotes pièce | Exemple travaillé |
| Enchaîner des rotations | $R(\theta_1)\,R(\theta_2) = R(\theta_1 + \theta_2)$ | Exercice 1 |
| Enchaîner rotation et translation | $R\,\vec{p} + \vec{t}$, dans cet ordre | Exercice 3 |
| Défaire une transformation | ordre inverse : $-\vec{t}$, puis $R(-\theta)$ | Exercice 3 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Résoudre un système à l'aide des matrices](https://youtu.be/vhmGn_x7UZ4)
- [YouTube — matrices, terminale maths expertes](https://www.youtube.com/results?search_query=matrices+terminale+maths+expertes+cours)
- [YouTube — matrice de rotation](https://www.youtube.com/results?search_query=matrice+de+rotation+2D+cours)
- [YouTube — matrices de rotation 3D en robotique](https://www.youtube.com/results?search_query=matrice+de+rotation+3d+robotique)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
