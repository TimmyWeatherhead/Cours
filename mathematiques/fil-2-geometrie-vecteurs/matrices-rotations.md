---
id: Timmy-MAT-GEO-MROT-001
titre: Matrices et rotations : tourner les vecteurs
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, matrices, rotation, transformation, produit matriciel, déterminant, 3D]
metiers: [Programmation machine-outil, Automatisme]
ordre: 6
resume: Une matrice est un tableau de nombres qui transforme un vecteur en un autre. Certaines matrices font tourner les vecteurs sans les déformer. Pour enchaîner deux transformations, on multiplie leurs matrices, et l'ordre compte. Les robots s'en servent pour savoir où est leur pince.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Vient de** : [repères et vecteurs](reperes-vecteurs.md) · [géométrie dans l'espace](geometrie-espace.md) · [cercle trigonométrique](../fil-3-trigonometrie/radians-cercle-trigo.md) (fil 3) · **Sert à** : [changement de base](changement-de-base-complexes.md), [algèbre linéaire](algebre-lineaire.md) (F212), [torseurs et statique](torseurs-statique.md)

> **Programme officiel** · Programme de mathématiques expertes de terminale générale (BO spécial n° 8 du 25 juillet 2019) · partie « Graphes et matrices » : calcul matriciel (produit, inverse et puissances de matrices carrées d'ordre 2 ou 3), représentation matricielle de transformations géométriques du plan (rotations et symétries en exemples) ; le déterminant d'une matrice 2 × 2, absent de ce programme, sert ici d'approfondissement

**À la fin de ce cours, vous saurez :**

- faire tourner un vecteur avec une matrice (exercices 1 et 2) ;
- reconnaître une rotation, un miroir ou une déformation (exercice 3) ;
- répéter une rotation (exercice 4) ;
- revenir en arrière avec la matrice inverse (exercice 5) ;
- enchaîner une rotation et une translation dans le bon ordre (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une machine à transformer les flèches

Quand vous tournez une photo sur un téléphone, chaque point de l'image change de place. L'appareil calcule toutes ces nouvelles places avec la même règle : quatre nombres rangés dans un tableau.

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

Une machine pilotée par ordinateur s'en sert aussi. Quand une pièce est posée de travers, une matrice traduit les positions lues sur le dessin en positions pour la machine.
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

Appliquer une transformation $A$, puis une transformation $B$, revient à appliquer la seule matrice $B \times A$. Ce produit se lit **de droite à gauche** : c'est $A$ qui agit en premier.

En général, $B \times A \neq A \times B$ : tourner puis passer dans un miroir n'est pas la même chose que passer dans le miroir puis tourner.

```mermaid
flowchart TB
    V["Vecteur v"] --> A["Matrice A :<br/>1re transformation"]
    A --> B["Matrice B :<br/>2e transformation"]
    B --> W["Image : B × A × v"]
    C["Colonnes de A :<br/>images de e₁ et e₂"] --> A
    D["det A :<br/>facteur des aires"] --> A
```

> **À retenir** :
>
> - **Appliquer une matrice.** On multiplie la matrice par le vecteur.
> - **Lire une matrice.** Ses colonnes sont les images des vecteurs de base.
> - **Enchaîner.** On multiplie les matrices ; la première transformation s'écrit à droite.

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

- $a$, $b$, $c$, $d$ : les quatre nombres de la matrice ;
- $x$ et $y$ : les coordonnées du vecteur de départ ;
- $(a \,; c)$ et $(b \,; d)$ : les deux colonnes de la matrice.

Par exemple, pour $a = 1$, $b = 2$, $c = 3$, $d = 4$, le vecteur $(5 \,; 1)$ devient $(5 + 2 \,;\, 15 + 4) = (7 \,; 19)$.

::: demonstration Les colonnes et l'aire

**Données.** Une transformation qui envoie $\vec{e}_1$ sur $(a \,; c)$ et $\vec{e}_2$ sur $(b \,; d)$. Elle respecte les additions de vecteurs et les multiplications par un nombre.

**On cherche.** L'image de $(x \,; y)$, puis l'aire du parallélogramme construit sur les deux colonnes.

**Raisonnement.** Démonstration directe : on écrit le vecteur avec $\vec{e}_1$ et $\vec{e}_2$, puis on calcule l'aire avec le [produit scalaire](produit-scalaire.md).

**Étape 1, l'image.** Le vecteur $(x \,; y)$ vaut $x\,\vec{e}_1 + y\,\vec{e}_2$. Son image est donc $x$ fois la première colonne plus $y$ fois la seconde :

$$x \begin{pmatrix} a \\ c \end{pmatrix} + y \begin{pmatrix} b \\ d \end{pmatrix} = \begin{pmatrix} a\,x + b\,y \\ c\,x + d\,y \end{pmatrix}$$

**Étape 2, l'aire.** On note $\vec{u}$ et $\vec{v}$ les deux colonnes, $\alpha$ l'angle entre elles et $\mathcal{A}$ l'aire du parallélogramme. Sa base est $\lVert \vec{u} \rVert$ et sa hauteur $\lVert \vec{v} \rVert \sin\alpha$.

:::: calcul L'aire et le déterminant
- [3] On met l'aire au carré, puis on remplace $\sin^2\alpha$ par $1 - \cos^2\alpha$ :

  $$\mathcal{A}^2 = \lVert \vec{u} \rVert^2\,\lVert \vec{v} \rVert^2 - (\vec{u} \cdot \vec{v})^2$$

- [4] On écrit chaque terme avec les coordonnées :

  $$\mathcal{A}^2 = (a^2 + c^2)(b^2 + d^2) - (a\,b + c\,d)^2$$

- [4] On développe ; les termes $a^2b^2$ et $c^2d^2$ se simplifient :

  $$\mathcal{A}^2 = a^2d^2 + b^2c^2 - 2\,a\,b\,c\,d$$

- [1] On reconnaît un carré :

  $$\mathcal{A}^2 = (a\,d - b\,c)^2$$

::::

**Conclusion.** Les colonnes donnent la règle du produit. Le carré de côté 1 devient un parallélogramme dont l'aire est la valeur absolue du déterminant.

**Source.** [*Déterminants*, Exo7, d'après des cours de Sophie Chemla et d'Eva Bayer-Fluckiger, réécrits par Arnaud Bodin et Niels Borne, partie « Déterminant en dimension 2 et 3 »](https://exo7.emath.fr/cours/ch_determinants.pdf) pour le lien entre l'aire et le déterminant.

:::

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

$$R(\theta_1)\,R(\theta_2) = R(\theta_1 + \theta_2) \qquad R(-\theta) = R(\theta)^{-1}$$

- $\theta$ (lettre grecque « thêta ») : l'angle de la rotation, positif dans le sens inverse des aiguilles d'une montre ;
- $R(\theta)^{-1}$ : la matrice **inverse**, celle qui ramène chaque vecteur à son départ.

Par exemple, un quart de tour suivi d'un demi-tour est une rotation de $90° + 180° = 270°$.

::: demonstration Les colonnes de la matrice de rotation

**Données.** La rotation d'angle $\theta$ autour de l'origine, dans une base orthonormée $(\vec{e}_1, \vec{e}_2)$.

**On cherche.** Sa matrice, son déterminant et sa matrice inverse.

**Raisonnement.** Démonstration directe : on cherche où vont $\vec{e}_1$ et $\vec{e}_2$, car ce sont les colonnes de la matrice.

**Étape 1, les colonnes.** Une rotation transforme un parallélogramme en un parallélogramme superposable. Elle respecte donc les additions de vecteurs, et ses colonnes suffisent.

:::: calcul Les images des vecteurs de base
- [3] $\vec{e}_1$ est à l'angle 0 sur le cercle de rayon 1. Après la rotation, il est à l'angle $\theta$ :

  $$\vec{e}_1 \text{ devient } (\cos\theta \,;\, \sin\theta)$$

- [4] $\vec{e}_2$ est à l'angle 90°. Il arrive à l'angle $\theta + 90°$ :

  $$\cos(\theta + 90°) = -\sin\theta \qquad \sin(\theta + 90°) = \cos\theta$$

- [1] La seconde colonne est donc $(-\sin\theta \,;\, \cos\theta)$.

::::

**Étape 2, le déterminant.** On applique la formule $a\,d - b\,c$ :

$$\det R(\theta) = \cos^2\theta + \sin^2\theta = 1$$

**Étape 3, enchaîner et revenir.** Tourner de $\theta_2$, puis de $\theta_1$, c'est tourner de $\theta_1 + \theta_2$. Tourner de $\theta$, puis de $-\theta$, ramène au départ : $R(-\theta)$ est l'inverse de $R(\theta)$.

**Conclusion.** Les deux colonnes donnent la matrice $R(\theta)$. Son déterminant vaut 1 : la rotation ne change pas les aires.

**Source.** [*Matrices et applications linéaires*, Exo7, d'après un cours de Sophie Chemla, réécrit par Arnaud Bodin, partie « Matrice d'une application linéaire »](https://exo7.emath.fr/cours/ch_matlin.pdf) pour la matrice de rotation.

:::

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

- $A$ : la première transformation, écrite à droite ;
- $B$ : la seconde, écrite à gauche ;
- $B \times A$ : le produit des deux matrices.

Pour calculer un nombre du produit, on prend une ligne de $B$ et une colonne de $A$. On multiplie les nombres deux par deux, puis on additionne. Par exemple, la ligne $(1 \; 2)$ et la colonne $(3 \,; 4)$ donnent $1 \times 3 + 2 \times 4 = 11$.

::: demonstration Pourquoi on multiplie ligne par colonne

**Données.** Deux matrices et un vecteur :

$$A = \begin{pmatrix} a & b \\ c & d \end{pmatrix} \qquad B = \begin{pmatrix} p & q \\ r & s \end{pmatrix} \qquad \vec{v} = \begin{pmatrix} x \\ y \end{pmatrix}$$

**On cherche.** La matrice qui fait $A$, puis $B$, en une seule fois.

**Raisonnement.** Démonstration directe : on applique $A$, puis $B$, et on regroupe les termes en $x$ et en $y$.

:::: calcul La première coordonnée
- [3] $A\,\vec{v}$ a pour coordonnées $a\,x + b\,y$ et $c\,x + d\,y$. On applique la première ligne de $B$ :

  $$p\,(a\,x + b\,y) + q\,(c\,x + d\,y)$$

- [4] On développe et on regroupe :

  $$(p\,a + q\,c)\,x + (p\,b + q\,d)\,y$$

- [1] La première ligne de la matrice cherchée est donc :

  $$(p\,a + q\,c \quad p\,b + q\,d)$$

::::

La seconde ligne se calcule de la même façon, avec $r$ et $s$ à la place de $p$ et $q$.

**Conclusion.** Chaque nombre de $B \times A$ s'obtient avec une ligne de $B$ et une colonne de $A$ : c'est la règle du produit de matrices.

**Source.** [*Matrices et applications linéaires*, Exo7, d'après un cours de Sophie Chemla, réécrit par Arnaud Bodin, proposition 9](https://exo7.emath.fr/cours/ch_matlin.pdf)

:::

**Ce que cela représente.**

- **Données.** Sur le dessin, $R = R(90°)$ et le miroir $S = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, appliqués à $\vec{v} = (2 \,; 1)$.
- **Méthode.** Tourner puis renverser : $S\,R\,\vec{v} = S\,(-1 \,; 2) = (-1 \,; -2)$. Renverser puis tourner : $R\,S\,\vec{v} = R\,(2 \,; -1) = (1 \,; 2)$.
- **Résultat.** $S\,R\,\vec{v} \neq R\,S\,\vec{v}$.
- **Interprétation.** Les deux chemins n'arrivent pas au même point : l'ordre compte.

![Le vecteur v = (2 ; 1). Chemin 1 : rotation de 90° vers (−1 ; 2), puis miroir vers (−1 ; −2). Chemin 2 : miroir vers (2 ; −1), puis rotation vers (1 ; 2). Les deux résultats diffèrent](img/mat-ordre.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $A\,\vec{v}$ | image du vecteur $\vec{v}$ par la matrice $A$ | position d'un trou après une rotation |
| colonnes de $A$ | images de $\vec{e}_1$ et $\vec{e}_2$ | axes de la pièce vus depuis la machine |
| $R(\theta)$ | rotation d'angle $\theta$ | plateau tournant, pièce posée de travers |
| $B \times A$ | $A$ d'abord, $B$ ensuite | les deux articulations d'un robot |
| $\det A$ | facteur des aires ; négatif s'il y a un miroir | rotation : le déterminant vaut 1 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    V["Vecteurs :<br/>déplacements"] --> E["Espace :<br/>3 coordonnées"]
    E --> M["Matrices :<br/>tourner, enchaîner"]
    T["Cercle trigo<br/>(fil 3)"] --> M
    M --> C["Changement de base :<br/>eⁱᶿ = la rotation"]
    M --> A["Algèbre linéaire,<br/>torseurs (BUT)"]
```

Les cours précédents décrivent des vecteurs. Avec les matrices, on les **transforme**. Les colonnes de $R(\theta)$ viennent du [cercle trigonométrique](../fil-3-trigonometrie/radians-cercle-trigo.md). En terminale, les matrices font partie de l'option **mathématiques expertes**.

La suite reprend la même idée avec d'autres outils :

- **Nombres complexes.** Le cours sur le [changement de base](changement-de-base-complexes.md) fait tourner un point avec une seule multiplication.
- **Algèbre linéaire.** Au BUT, l'[algèbre linéaire](algebre-lineaire.md) utilise des matrices $3 \times 3$ pour résoudre des systèmes d'équations.

# Exemple travaillé

**Lire la même position dans deux repères.** Une pièce est posée sur la table d'une machine, tournée de 90°. Sur le dessin de la pièce, un trou est en $(50 \,; 10)$, en mm. Quelle est sa position pour la machine ?

**Étape 1, écrire la matrice.** Avec $\cos 90° = 0$ et $\sin 90° = 1$ :

$$R(90°) = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$$

Ses colonnes sont les axes de la pièce vus depuis la machine : l'axe $x$ de la pièce pointe selon $+Y$ machine, son axe $y$ selon $-X$ machine.

**Étape 2, appliquer la matrice.**

$$R(90°)\begin{pmatrix} 50 \\ 10 \end{pmatrix} = \begin{pmatrix} 0 \times 50 - 1 \times 10 \\ 1 \times 50 + 0 \times 10 \end{pmatrix} = \begin{pmatrix} -10 \\ 50 \end{pmatrix}$$

**Étape 3, interpréter.** Pour la machine, le trou est en $(-10 \,; 50)$. Il n'a pas bougé : on l'a seulement relu dans un autre repère.

On vérifie la distance à l'origine : $\sqrt{50^2 + 10^2} = \sqrt{(-10)^2 + 50^2} \approx 51{,}0$ mm dans les deux repères.

![Le repère machine (X, Y) et le repère pièce tourné de 90° (x selon +Y, y selon −X) ; le même trou a pour cotes (50 ; 10) dans la pièce et (−10 ; 50) dans la machine](img/mat-graphe-ex.svg)

**Sur le graphe.**

- **Trou.** Le point violet est au même endroit dans les deux lectures.
- **Axes de la pièce (orange).** On avance de 50 sur $x$ (vers le haut), puis de 10 sur $y$ (vers la gauche).
- **Axes de la machine (gris).** On lit $-10$ en X et $50$ en Y.
- **Interprétation.** Un changement de repère change les coordonnées, pas le point.

# Pièges classiques

> **Piège classique** : écrire le produit dans le mauvais ordre.
>
> - **Copie fautive.** « On fait $A$, puis $B$. La matrice est donc $A \times B$. »
> - **Diagnostic.** Le vecteur est à droite. La matrice qui agit en premier doit être à côté de lui.
> - **Correction.** On écrit $B \times A$, et on lit de droite à gauche.

> **Piège n°2** : croire que tout déterminant égal à 1 annonce une rotation.
>
> - **Copie fautive.** « $\det \begin{pmatrix} 2 & 0 \\ 0 & 0{,}5 \end{pmatrix} = 1$, donc c'est une rotation. »
> - **Diagnostic.** L'aire est gardée, mais les colonnes mesurent 2 et 0,5 : la matrice étire et écrase.
> - **Correction.** On vérifie aussi que les colonnes ont une longueur de 1 et qu'elles sont perpendiculaires.

> **Piège n°3** : placer le signe moins au mauvais endroit.
>
> - **Copie fautive.** « $R(90°) = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$. »
> - **Diagnostic.** Avec cette matrice, $(1 \,; 0)$ va en $(0 \,; -1)$ : on a tourné dans l'autre sens.
> - **Correction.** Le signe moins est en haut à droite. On le vérifie avec la première colonne, $(\cos\theta \,; \sin\theta)$.

> **Piège n°4** : multiplier les matrices case par case.
>
> - **Copie fautive.** « En haut à gauche de $B \times A$, je mets $p \times a$. »
> - **Diagnostic.** On prend une ligne entière de $B$ et une colonne entière de $A$.
> - **Correction.** En haut à gauche, on écrit $p\,a + q\,c$.

> **Piège n°5** : mélanger deux repères dans un même calcul.
>
> - **Copie fautive.** « Le trou est en $(-10 \,; 50)$ pour la machine. J'applique $R(90°)$ pour avoir sa position sur la pièce. »
> - **Diagnostic.** $R(90°)$ va de la pièce vers la machine. Ici, on veut le chemin inverse.
> - **Correction.** On applique $R(-90°)$ et on retrouve $(50 \,; 10)$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Un demi-tour du plateau

**Difficulté : 1/5**

Le plateau d'une machine tourne de 180° autour de son centre $O$, origine du repère. Avant le demi-tour, un trou est en $T(40 \,; 25)$, en mm.

1. Écrire la matrice $R(180°)$.
2. Calculer la position $T'$ du trou après le demi-tour.
3. Vérifier que la distance du trou au centre n'a pas changé.

**Solution**

1. **Matrice.** Avec $\cos 180° = -1$ et $\sin 180° = 0$, $R(180°) = \begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}$.
2. **Image.** $R(180°)\begin{pmatrix} 40 \\ 25 \end{pmatrix} = \begin{pmatrix} -40 \\ -25 \end{pmatrix}$ : le trou vient en $T'(-40 \,; -25)$.
3. **Distance.** $OT = OT' = \sqrt{40^2 + 25^2} = \sqrt{2\,225} \approx 47{,}2$ mm.

::: demonstration

**Données.** Rotation de 180° autour de $O$ ; $T(40 \,; 25)$ en mm.

**On cherche.** La matrice $R(180°)$, l'image $T'$ et les distances $OT$ et $OT'$.

**Raisonnement.** Démonstration directe : on remplace l'angle dans la matrice de rotation, puis on fait le produit matrice × vecteur.

**Étape 1, la matrice et l'image.**

:::: calcul Appliquer la rotation
- [3] On écrit la matrice et le produit avec les symboles :

  $$\begin{pmatrix} x' \\ y' \end{pmatrix} = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix}$$

- [4] On remplace $\theta$ par 180° :

  $$R(180°) = \begin{pmatrix} \cos 180° & -\sin 180° \\ \sin 180° & \cos 180° \end{pmatrix} = \begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}$$

- [1] On multiplie ligne par colonne :

  $$\begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}\begin{pmatrix} 40 \\ 25 \end{pmatrix} = \begin{pmatrix} -1 \times 40 + 0 \times 25 \\ 0 \times 40 - 1 \times 25 \end{pmatrix} = \begin{pmatrix} -40 \\ -25 \end{pmatrix}$$

::::

**Étape 2, les distances.** Les deux distances valent $\sqrt{40^2 + 25^2} = \sqrt{2\,225} \approx 47{,}2$, car changer les signes ne change pas les carrés.

**Conclusion.** Après le demi-tour, le trou est en $T'(-40 \,; -25)$, toujours à 47,2 mm du centre.

:::

```python run
from math import cos, hypot, radians, sin

ANGLE_DEGREES = 180
HOLE = (40, 25)   # mm


def rotate(angle_degrees, point):
    """Image of a point by the rotation of given angle around the origin."""
    a = radians(angle_degrees)
    x, y = point
    return (cos(a) * x - sin(a) * y, sin(a) * x + cos(a) * y)


image = rotate(ANGLE_DEGREES, HOLE)
print("T' =", " ; ".join(f"{round(c, 6) + 0.0:g}" for c in image))
print(f"OT = {hypot(*HOLE):.1f} mm ; OT' = {hypot(*image):.1f} mm".replace(".", ","))
```

![Exercice 1 : plateau tourné de 180° autour de l'origine O ; R(180°) a pour colonnes (−1 ; 0) et (0 ; −1) ; le trou T(40 ; 25) vient en T'(−40 ; −25), symétrique de T par rapport à O ; la distance OT = OT' ≈ 47,2 mm ne change pas](img/mat-demi-tour.svg)

**Sur le graphe.**

- **Demi-tour.** L'arc orange fait tourner le plateau d'un demi-tour autour de $O$.
- **Alignement.** $T$, $O$ et $T'$ sont alignés, et $O$ est le milieu de $[TT']$.
- **Interprétation.** Un demi-tour change les signes des deux coordonnées : c'est la symétrie de centre $O$.

## Exercice 2 — Rotations successives

**Difficulté : 2/5**

Appliquer $R(90°)$ puis $R(180°)$ au vecteur $(3 \,; 1)$, d'abord pas à pas, puis avec une seule matrice. Vérifier.

**Solution**

1. **Pas à pas.**

   $$R(90°)\begin{pmatrix} 3 \\ 1 \end{pmatrix} = \begin{pmatrix} -1 \\ 3 \end{pmatrix} \qquad R(180°)\begin{pmatrix} -1 \\ 3 \end{pmatrix} = \begin{pmatrix} 1 \\ -3 \end{pmatrix}$$

2. **Une seule matrice.** Les rotations s'additionnent : $R(180°) \times R(90°) = R(270°)$, avec $\cos 270° = 0$ et $\sin 270° = -1$ :

   $$R(270°) = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} \qquad R(270°)\begin{pmatrix} 3 \\ 1 \end{pmatrix} = \begin{pmatrix} 1 \\ -3 \end{pmatrix}$$

   Même résultat : l'enchaînement est une seule rotation de 270°.

::: demonstration

**Données.** $\vec{v} = (3 \,; 1)$ ; $R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$.

**On cherche.** L'image de $\vec{v}$ après les deux rotations, de deux façons.

**Raisonnement.** Démonstration directe : on applique les deux rotations l'une après l'autre, puis leur produit, et on compare les deux résultats.

On veut vérifier cette égalité :

$$R(\theta_1)\,\big(R(\theta_2)\,\vec{v}\big) = \big(R(\theta_1) \times R(\theta_2)\big)\,\vec{v}$$

:::: calcul Une rotation après l'autre
- [3] Avec $\cos 90° = 0$ et $\sin 90° = 1$, on applique $R(90°)$ :

  $$R(90°)\begin{pmatrix} 3 \\ 1 \end{pmatrix} = \begin{pmatrix} 0 \times 3 - 1 \times 1 \\ 1 \times 3 + 0 \times 1 \end{pmatrix} = \begin{pmatrix} -1 \\ 3 \end{pmatrix}$$

- [4] Avec $\cos 180° = -1$ et $\sin 180° = 0$, on applique $R(180°)$ au résultat :

  $$R(180°)\begin{pmatrix} -1 \\ 3 \end{pmatrix} = \begin{pmatrix} (-1) \times (-1) - 0 \times 3 \\ 0 \times (-1) + (-1) \times 3 \end{pmatrix}$$

- [1] On obtient le vecteur $(1 \,; -3)$.

::::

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

## Exercice 3 — Rotation, miroir ou déformation ?

**Difficulté : 3/5**

Pour chaque matrice, calculer le déterminant, la longueur des colonnes, et dire s'il s'agit d'une rotation, d'un miroir ou d'une déformation :

$$A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} \qquad B = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} \qquad C = \begin{pmatrix} 2 & 0 \\ 0 & 0{,}5 \end{pmatrix}$$

**Solution**

1. **$A$.** $\det A = 0 \times 0 - (-1) \times 1 = 1$ ; colonnes $(0 \,; 1)$ et $(-1 \,; 0)$, de longueur 1 et perpendiculaires : c'est la **rotation** de 90°.
2. **$B$.** $\det B = 1 \times (-1) - 0 = -1$ ; colonnes de longueur 1 et perpendiculaires, mais déterminant négatif : c'est un **miroir** (symétrie par rapport à l'axe des $x$). Le sens de parcours est inversé.
3. **$C$.** $\det C = 2 \times 0{,}5 = 1$ : l'aire est conservée, mais les colonnes mesurent 2 et 0,5. Ce n'est **pas** une rotation : la matrice étire en $x$ et écrase en $y$.

::: demonstration

**Données.** $A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, $B = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, $C = \begin{pmatrix} 2 & 0 \\ 0 & 0{,}5 \end{pmatrix}$.

**On cherche.** La nature de chaque transformation.

**Raisonnement.** Raisonnement par disjonction de cas : pour chaque matrice, on calcule le déterminant et les longueurs des colonnes.

Une rotation a des colonnes de longueur 1, perpendiculaires, et un déterminant égal à 1. Avec les symboles, on calcule :

$$\det M = a\,d - b\,c \qquad \lVert \vec{u} \rVert = \sqrt{a^2 + c^2} \qquad \lVert \vec{v} \rVert = \sqrt{b^2 + d^2}$$

On remplace dans le déterminant :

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
          f"colonnes de longueur {first_length:g} et {second_length:g}"
          .replace(".", ","))
```

![Le carré unité marqué d'un drapeau, et ses images par A (tourné d'un quart de tour), par B (retourné en miroir, le drapeau change de sens) et par C (étiré en rectangle 2 × 0,5, de même aire)](img/mat-graphe-ex2.svg)

**Sur le graphe.**

- **Drapeau.** Placé dans le coin, il permet de suivre l'orientation.
- **Par $A$.** Le carré tourne sans changer de forme.
- **Par $B$.** Le drapeau se retrouve à l'envers : c'est la marque d'un miroir ($\det = -1$).
- **Interprétation.** Par $C$, le carré devient un rectangle de 2 sur 0,5 : même aire (1), mais forme changée.

## Exercice 4 — Les six positions d'un plateau diviseur

**Difficulté : 3/5**

Un plateau diviseur est un plateau qui tourne toujours du même angle, pour percer des trous à intervalles réguliers. Celui-ci tourne de 60° à chaque pas, autour de l'origine. Un trou part de $P_0(40 \,; 0)$, en mm.

1. Écrire la matrice $R = R(60°)$ avec des valeurs exactes.
2. Calculer la position $P_1$ du trou après un pas.
3. Calculer $R^2$, puis montrer que $R^3 = -I$. La lettre $I$ désigne la **matrice identité**, celle qui ne change rien : $\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$.
4. Après combien de pas le trou revient-il en $P_0$ ?

**Solution**

1. **Matrice.** Avec $\cos 60° = 0{,}5$ et $\sin 60° = \sqrt{3}/2$, $R = \begin{pmatrix} 0{,}5 & -\sqrt{3}/2 \\ \sqrt{3}/2 & 0{,}5 \end{pmatrix}$.
2. **Un pas.** $R\,(40 \,; 0) = (20 \,; 20\sqrt{3}) \approx (20 \,; 34{,}64)$.
3. **Puissances.** $R^2 = \begin{pmatrix} -0{,}5 & -\sqrt{3}/2 \\ \sqrt{3}/2 & -0{,}5 \end{pmatrix} = R(120°)$, puis $R^3 = R^2 \times R = -I$, la rotation de 180°.
4. **Retour.** $R^6 = (-I)^2 = I$ : le trou revient en $P_0$ après 6 pas, en passant par six positions régulières.

::: demonstration

**Données.** $R = R(60°)$ ; $P_0(40 \,; 0)$.

**On cherche.** $P_1$, $R^2$, $R^3$, puis le plus petit $n$ tel que $R^n = I$.

**Raisonnement.** Démonstration directe : produit matrice × vecteur, puis produits de matrices ligne par colonne.

**Étape 1.** On applique $R$ au vecteur $(40 \,; 0)$ : la première colonne de $R$ est multipliée par 40, d'où $P_1(20 \,; 20\sqrt{3})$.

**Étape 2.**

:::: calcul Calculer R² puis R³
- [3] Le coefficient en haut à gauche de $R^2$ vaut $0{,}5^2 - (\sqrt{3}/2)^2 = 0{,}25 - 0{,}75 = -0{,}5$.
- [4] Les autres coefficients se calculent de même : $R^2 = \begin{pmatrix} -0{,}5 & -\sqrt{3}/2 \\ \sqrt{3}/2 & -0{,}5 \end{pmatrix}$, c'est $R(120°)$.
- [4] En haut à gauche de $R^3 = R^2 \times R$ : $-0{,}5 \times 0{,}5 - (\sqrt{3}/2)^2 = -0{,}25 - 0{,}75 = -1$ ; en haut à droite : $0{,}5 \times \sqrt{3}/2 - \sqrt{3}/2 \times 0{,}5 = 0$.
- [1] La seconde ligne se calcule de la même façon, d'où :

  $$R^3 = \begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix} = -I$$

::::

**Étape 3.** On en déduit $R^6 = R^3 \times R^3 = (-I) \times (-I) = I$. Pour $n$ de 1 à 5, $R^n$ est la rotation de $60n$ degrés, qui n'est pas un tour complet : 6 est le plus petit exposant.

**Conclusion.** Le trou passe par $P_1(20 \,; 34{,}64)$, puis quatre autres positions, et revient en $P_0$ au sixième pas.

:::

```python run
from math import cos, radians, sin

STEP_DEGREES = 60
START = (40, 0)   # mm


def rotation(angle_degrees):
    """Rotation matrix as a tuple of rows."""
    a = radians(angle_degrees)
    return ((cos(a), -sin(a)), (sin(a), cos(a)))


def multiply(m, n):
    """Product of two 2 x 2 matrices."""
    (a, b), (c, d) = m
    (p, q), (r, s) = n
    return ((a * p + b * r, a * q + b * s), (c * p + d * r, c * q + d * s))


def shown(values):
    """Round to 0.01 and print with a French decimal comma."""
    return " ; ".join(f"{round(v, 2) + 0.0:g}".replace(".", ",") for v in values)


step = rotation(STEP_DEGREES)
power = step
for n in range(2, 7):
    power = multiply(power, step)
    print(f"R^{n} = ({shown(power[0])} / {shown(power[1])})")
for k in range(6):
    (a, b), (c, d) = rotation(STEP_DEGREES * k)
    x, y = START
    print(f"P{k} = ({shown((a * x + b * y, c * x + d * y))})")
```

![Exercice 4 : plateau diviseur qui tourne de 60° à chaque indexage ; le trou part de P0(40 ; 0) et passe par P1(20 ; 34,64), P2(−20 ; 34,64), P3(−40 ; 0), P4, P5 : six positions sur le cercle de rayon 40 mm ; R(60°)³ = R(180°) = −I et R(60°)⁶ = I](img/mat-diviseur.svg)

**Sur le graphe.**

- **Hexagone.** Les six positions forment un hexagone régulier inscrit dans le cercle de rayon 40 mm.
- **Demi-tour.** $P_3$ est l'opposé de $P_0$ : trois pas font $R^3 = -I$.
- **Interprétation.** Le plateau divise le tour en six parts égales, comme il faut pour percer six trous régulièrement espacés.

## Exercice 5 — Commander une table à deux vérins

**Difficulté : 4/5**

Une petite table est poussée par deux vérins, des cylindres qui avancent de 0 à 5 mm. On note $a$ et $b$ leurs avances, que l'on appelle des **courses**. Les vérins sont montés en biais : le déplacement de la table vaut $A\begin{pmatrix} a \\ b \end{pmatrix}$ avec $A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$.

L'ordinateur de la machine reçoit une cible et doit calculer les courses. On veut savoir si deux cibles sont accessibles.

1. Calculer $\det A$ et la **matrice inverse** $A^{-1}$, celle qui donne les courses à partir de la cible.
2. Quelles courses faut-il pour atteindre la cible $(10 \,; 10)$ ?
3. Même question pour la cible $(7 \,; -1)$. Est-elle accessible ?
4. Quelle est l'aire de la zone que la table peut atteindre ?

**Solution**

1. **Inverse.** $\det A = 3 \times 2 - 1 \times 1 = 5 \neq 0$, donc $A$ est inversible et $A^{-1} = \dfrac{1}{5}\begin{pmatrix} 2 & -1 \\ -1 & 3 \end{pmatrix}$.
2. **Première cible.** $A^{-1}(10 \,; 10) = \tfrac{1}{5}(10 \,; 20) = (2 \,; 4)$ : courses de 2 mm et 4 mm, toutes deux entre 0 et 5.
3. **Seconde cible.** $A^{-1}(7 \,; -1) = \tfrac{1}{5}(15 \,; -10) = (3 \,; -2)$ : le second vérin devrait reculer de 2 mm, ce qui est impossible.
4. **Aire.** Le carré des courses, d'aire 25 mm², devient un parallélogramme d'aire $5 \times 25 = 125$ mm².

::: demonstration

**Données.** $A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$ ; courses $0 \leq a \leq 5$ et $0 \leq b \leq 5$ ; cibles $(10 \,; 10)$ et $(7 \,; -1)$.

**On cherche.** $A^{-1}$, les courses de chaque cible et l'aire de la zone atteinte.

**Raisonnement.** Démonstration directe : formule de l'inverse d'une matrice 2 × 2, produit matrice × vecteur, puis le déterminant comme facteur des aires.

**Étape 1.** Quand le déterminant n'est pas nul, l'inverse échange $p$ et $s$, change le signe de $q$ et $r$, et divise par le déterminant :

$$\begin{pmatrix} p & q \\ r & s \end{pmatrix}^{-1} = \frac{1}{p\,s - q\,r}\begin{pmatrix} s & -q \\ -r & p \end{pmatrix}$$

On remplace :

$$A^{-1} = \frac{1}{5}\begin{pmatrix} 2 & -1 \\ -1 & 3 \end{pmatrix}$$

On vérifie que $A \times A^{-1} = I$ : le coefficient en haut à gauche vaut $(3 \times 2 + 1 \times (-1)) / 5 = 1$, et ainsi de suite.

**Étape 2.**

:::: calcul Courses pour les deux cibles
- [3] Pour la cible $(10 \,; 10)$ : $a = (2 \times 10 - 10) / 5 = 2$ et $b = (-10 + 3 \times 10) / 5 = 4$.
- [4] On contrôle : $A(2 \,; 4) = (3 \times 2 + 4 \,;\, 2 + 2 \times 4) = (10 \,; 10)$.
- [4] Pour la cible $(7 \,; -1)$ : $a = (14 + 1) / 5 = 3$ et $b = (-7 - 3) / 5 = -2$.
- [1] La seconde course est négative, hors de l'intervalle permis :

  $$b = -2 < 0$$

::::

**Étape 3.** Le déterminant est le facteur des aires : le carré des courses, de côté 5 mm, devient un parallélogramme d'aire $5 \times 5^2 = 125$ mm².

**Conclusion.** La cible $(10 \,; 10)$ s'atteint avec des courses de 2 mm et 4 mm. La cible $(7 \,; -1)$ est inaccessible. La table couvre une zone de 125 mm².

:::

```python run
MATRIX = ((3, 1), (1, 2))
STROKE_MAX = 5                  # mm, for each cylinder
TARGETS = ((10, 10), (7, -1))   # mm

(p, q), (r, s) = MATRIX
det = p * s - q * r
inverse = ((s / det, -q / det), (-r / det, p / det))
print(f"det A = {det}")
for target in TARGETS:
    a = inverse[0][0] * target[0] + inverse[0][1] * target[1]
    b = inverse[1][0] * target[0] + inverse[1][1] * target[1]
    reachable = 0 <= a <= STROKE_MAX and 0 <= b <= STROKE_MAX
    verdict = "accessible" if reachable else "inaccessible"
    print(f"cible {target} : a = {a:g}, b = {b:g} -> {verdict}")
print(f"aire atteinte : {abs(det) * STROKE_MAX**2} mm²")
```

![Exercice 5 : table à deux vérins de courses a et b (0 à 5 mm) ; la table se déplace de A(a ; b) avec A = (3 1 ; 1 2), det A = 5 ; le carré des courses devient le parallélogramme violet de sommets (0 ; 0), (15 ; 5), (20 ; 15), (5 ; 10), d'aire 5 × 25 = 125 ; la cible (10 ; 10) est atteinte avec les courses (2 ; 4) ; la cible (7 ; −1) demanderait b = −2, impossible](img/mat-verins.svg)

**Sur le graphe.**

- **Colonnes.** Les flèches bleue et verte sont les images des vecteurs de base, $(3 \,; 1)$ et $(1 \,; 2)$.
- **Zone atteinte.** Le parallélogramme violet regroupe tous les déplacements possibles ; la cible $(10 \,; 10)$ est dedans, atteinte par 2 pas bleus puis 4 pas verts.
- **Interprétation.** La cible rouge est sous la zone : aucune course positive ne l'atteint.

## Exercice 6 — Ordre rotation et translation d'une pince de robot

**Difficulté : 4/5**

La pince d'un robot tourne de 30° autour de l'axe Z, puis glisse de $\vec{t} = (100 \,; 0 \,; 0)$, en mm. Au départ, la pointe de l'outil est en $\vec{p} = (20 \,; 0 \,; 0)$, en mm.

![Vue de dessus du robot : le bras pivote de 30° autour de l'axe Z, puis se translate de 100 mm selon X ; la pointe de l'outil est à 20 mm du centre de la pince](img/mat-robot.svg)

1. Calculer la position finale de la pointe : $\vec{p}\,' = R_z(30°)\,\vec{p} + \vec{t}$.
2. Quelqu'un écrit $\vec{p}\,' = R_z(30°)\,(\vec{p} + \vec{t})$ dans le programme. Quel résultat obtient-on ? Quel est l'écart avec le bon résultat ?
3. Un capteur mesure la pointe en $\vec{p}\,' = (117{,}32 \,; 10 \,; 0)$. Retrouver $\vec{p}$ en défaisant les transformations dans l'ordre inverse.

**Solution**

1. **Rotation, puis translation.** Avec $\cos 30° \approx 0{,}866$ et $\sin 30° = 0{,}5$ :

   $$R_z(30°)\begin{pmatrix} 20 \\ 0 \\ 0 \end{pmatrix} \approx \begin{pmatrix} 17{,}32 \\ 10 \\ 0 \end{pmatrix} \qquad \vec{p}\,' \approx \begin{pmatrix} 117{,}32 \\ 10 \\ 0 \end{pmatrix} \text{ mm}$$

2. **Mauvais ordre.** $\vec{p} + \vec{t} = (120 \,; 0 \,; 0)$, puis rotation :

   $$R_z(30°)\begin{pmatrix} 120 \\ 0 \\ 0 \end{pmatrix} \approx \begin{pmatrix} 103{,}92 \\ 60 \\ 0 \end{pmatrix}$$

   Écart entre les deux points :

   $$\sqrt{(117{,}32 - 103{,}92)^2 + (10 - 60)^2} = \sqrt{13{,}40^2 + 50^2} \approx 51{,}8 \text{ mm}$$

   La translation a tourné avec le point : l'erreur dépasse 5 cm.

3. **Défaire dans l'ordre inverse.** On retire d'abord la translation, puis on tourne de $-30°$ :

   $$\vec{p}\,' - \vec{t} = \begin{pmatrix} 17{,}32 \\ 10 \\ 0 \end{pmatrix} \qquad R_z(-30°)\begin{pmatrix} 17{,}32 \\ 10 \\ 0 \end{pmatrix} \approx \begin{pmatrix} 17{,}32 \times 0{,}866 + 10 \times 0{,}5 \\ -17{,}32 \times 0{,}5 + 10 \times 0{,}866 \\ 0 \end{pmatrix} \approx \begin{pmatrix} 20 \\ 0 \\ 0 \end{pmatrix}$$

::: demonstration

**Données.** $\vec{p} = (20 \,; 0 \,; 0)$ mm ; rotation $R_z(30°)$ puis translation $\vec{t} = (100 \,; 0 \,; 0)$ mm ; $\cos 30° \approx 0{,}866$, $\sin 30° = 0{,}5$.

**On cherche.** La position finale dans le bon ordre, puis dans le mauvais, l'écart, et le chemin de retour.

**Raisonnement.** Démonstration directe : on enchaîne la rotation et la translation dans les deux ordres, puis on défait les transformations.

:::: calcul Les deux ordres
- [3] On développe le mauvais ordre : la translation tourne, elle aussi.

  $$R_z(\theta)\,(\vec{p} + \vec{t}) = R_z(\theta)\,\vec{p} + R_z(\theta)\,\vec{t}$$

- [4] Dans le bon ordre, on tourne la pointe, puis on ajoute la translation :

  $$R_z(30°)\,\vec{p} \approx (20 \times 0{,}866 \,; 20 \times 0{,}5 \,; 0) = (17{,}32 \,; 10 \,; 0)$$

  La translation ajoute 100 à la première coordonnée :

  $$\vec{p}\,' \approx (17{,}32 + 100 \,; 10 \,; 0) = (117{,}32 \,; 10 \,; 0)$$

- [1] Dans le mauvais ordre, on tourne le point $(120 \,; 0 \,; 0)$ :

  $$R_z(30°)\,(\vec{p} + \vec{t}) \approx (120 \times 0{,}866 \,; 120 \times 0{,}5 \,; 0) = (103{,}92 \,; 60 \,; 0)$$

::::

L'écart entre les deux points est la norme de leur différence :

$$\sqrt{(117{,}32 - 103{,}92)^2 + (10 - 60)^2} = \sqrt{13{,}40^2 + 50^2} \approx 51{,}8$$

Pour défaire, on retire la translation, puis on tourne de $-30°$ :

$$R_z(-30°)\,(17{,}32 \,; 10 \,; 0) \approx (17{,}32 \times 0{,}866 + 10 \times 0{,}5 \,; -17{,}32 \times 0{,}5 + 10 \times 0{,}866 \,; 0) \approx (20 \,; 0 \,; 0)$$

**Conclusion.** La pointe arrive en $(117{,}32 \,; 10 \,; 0)$ environ. Le mauvais ordre donne $(103{,}92 \,; 60 \,; 0)$, à 51,8 mm de là. En défaisant les transformations, on retrouve bien $(20 \,; 0 \,; 0)$.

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
    text = " ; ".join(f"{round(c, 2) + 0.0:g}" for c in point)
    return text.replace(".", ",")


right_order = add(rotate_z(ANGLE_DEGREES, TIP), TRANSLATION)
wrong_order = rotate_z(ANGLE_DEGREES, add(TIP, TRANSLATION))
gap = hypot(*subtract(right_order, wrong_order))
recovered = rotate_z(-ANGLE_DEGREES, subtract(right_order, TRANSLATION))
print(f"bon ordre : ({shown(right_order)}) mm")
print(f"mauvais ordre : ({shown(wrong_order)}) mm")
print(f"écart : {gap:.1f} mm".replace(".", ","))
print(f"retour : ({shown(recovered)}) mm")
```

![Vue de dessus exacte : le point p = (20 ; 0), son image tournée ≈ (17,32 ; 10), puis translatée en ≈ (117,32 ; 10) ; le mauvais calcul donne ≈ (103,92 ; 60) ; écart ≈ 51,8 mm](img/mat-graphe-ex3.svg)

**Sur le graphe.**

- **Bon ordre (vert).** La pointe tourne de 30° autour de l'origine (petit arc de rayon 20), puis glisse de 100 mm vers la droite.
- **Mauvais ordre (rouge).** La pointe glisse d'abord jusqu'à 120 mm, puis tourne de 30° sur un grand arc de rayon 120 : elle monte jusqu'à $y = 60$.
- **Interprétation.** L'écart entre les deux points d'arrivée mesure $\approx 51{,}8$ mm.

**Décision : on programme la rotation, puis la translation. Avant de lancer le robot, on essaie le programme sur un point connu : l'ordre inverse décale la pince d'environ 52 mm, assez pour cogner quelque chose.**

## Exercice 7 — Envoyer un bras de robot vers une cible (exercice pivot : robotique)

**Difficulté : 5/5**

Un robot, vu de dessus, a deux segments articulés, comme un bras humain :

- **Le bras.** Il mesure 300 mm et tourne de $\theta_1$ autour de l'origine $O$.
- **L'avant-bras.** Il mesure 200 mm et tourne de $\theta_2$ autour du coude. Cet angle est mesuré depuis le bras.

La pince est donc en $R(\theta_1)\begin{pmatrix} 300 \\ 0 \end{pmatrix} + R(\theta_1)\,R(\theta_2)\begin{pmatrix} 200 \\ 0 \end{pmatrix}$. Ce type de robot s'appelle un robot SCARA.

Un convoyeur, un tapis qui transporte les pièces, occupe la zone $y < 0$ : le coude ne doit jamais y entrer. Le robot doit saisir une pièce en $C(400 \,; 100)$, en mm.

![Exercice 7, le robot SCARA vu de dessus (schéma à l'échelle, mm) : bras 1 de 300 mm autour de O, bras 2 de 200 mm au coude ; position d'essai θ1 = 30°, θ2 = 60° : pince en (259,8 ; 350) ; cible C(400 ; 100) ; anneau atteignable entre 100 et 500 mm ; le convoyeur occupe y < 0](img/mat-scara.svg)

**Rappel.** Les [formules d'addition](../fil-3-trigonometrie/formules-addition.md) donnent $\cos(a + b) = \cos a \cos b - \sin a \sin b$ et $\sin(a + b) = \sin a \cos b + \cos a \sin b$. Dans un triangle, la [formule d'Al-Kashi](produit-scalaire.md) relie un côté aux deux autres et à l'angle qu'ils forment : $c^2 = a^2 + b^2 - 2ab\cos \gamma$.

1. Montrer avec les formules d'addition que $R(\theta_1)\,R(\theta_2) = R(\theta_1 + \theta_2)$.
2. Position d'essai : calculer la pince pour $\theta_1 = 30°$ et $\theta_2 = 60°$.
3. Pour atteindre $C$, calculer $OC$, puis $\cos \theta_2$ avec Al-Kashi dans le triangle formé par $O$, le coude et $C$.
4. Les deux valeurs de $\theta_2$ donnent $\theta_1 \approx -13{,}2°$ ou $\theta_1 \approx 41{,}3°$. Calculer la position du coude dans chaque cas et choisir la bonne solution.

**Solution**

1. **Produit.** Le coefficient en haut à gauche de $R(\theta_1)\,R(\theta_2)$ vaut $\cos\theta_1\cos\theta_2 - \sin\theta_1\sin\theta_2 = \cos(\theta_1 + \theta_2)$ ; les trois autres donnent de même $R(\theta_1 + \theta_2)$.
2. **Essai.** $R(30°)(300 \,; 0) \approx (259{,}8 \,; 150)$ et $R(90°)(200 \,; 0) = (0 \,; 200)$ : la pince est en $(259{,}8 \,; 350)$.
3. **Angle du coude.** $OC^2 = 400^2 + 100^2 = 170\,000$, donc $OC \approx 412{,}3$ mm. Al-Kashi donne $\cos\theta_2 = 1/3$, d'où $\theta_2 \approx \pm 70{,}5°$.
4. **Choix.** Avec $\theta_1 \approx -13{,}2°$, le coude est en $(292{,}1 \,; -68{,}4)$, dans le convoyeur. Avec $\theta_1 \approx 41{,}3°$ et $\theta_2 \approx -70{,}5°$, il est en $(225{,}5 \,; 197{,}8)$ : c'est la solution à garder.

::: demonstration

**Données.** Bras de 300 mm et 200 mm ; pince en $R(\theta_1)(300 \,; 0) + R(\theta_1)R(\theta_2)(200 \,; 0)$ ; cible $C(400 \,; 100)$ ; coude interdit dans $y < 0$.

**On cherche.** La règle $R(\theta_1)R(\theta_2) = R(\theta_1 + \theta_2)$, la pince d'essai, puis les angles qui amènent la pince en $C$ sans toucher le convoyeur.

**Raisonnement.** Démonstration directe : produit de matrices et formules d'addition, puis formule d'Al-Kashi dans le triangle $O$, coude, $C$.

**Étape 1, le produit de deux rotations.**

:::: calcul Produit de deux rotations
- [3] En haut à gauche : $\cos\theta_1\cos\theta_2 - \sin\theta_1\sin\theta_2 = \cos(\theta_1 + \theta_2)$.
- [4] En bas à gauche : $\sin\theta_1\cos\theta_2 + \cos\theta_1\sin\theta_2 = \sin(\theta_1 + \theta_2)$ ; la seconde colonne donne $-\sin(\theta_1 + \theta_2)$ et $\cos(\theta_1 + \theta_2)$.
- [1] Les quatre coefficients sont ceux de la rotation d'angle $\theta_1 + \theta_2$ :

  $$R(\theta_1)\,R(\theta_2) = R(\theta_1 + \theta_2)$$

::::

**Étape 2, la position d'essai.** Avec $\theta_1 = 30°$, le bras finit en $(300\cos 30° \,; 300\sin 30°) \approx (259{,}8 \,; 150)$. L'avant-bras pointe à $30° + 60° = 90°$, soit $(0 \,; 200)$. La pince est en $(259{,}8 \,; 350)$.

**Étape 3, l'angle du coude.** Dans le triangle $O$, coude, $C$, l'angle au coude vaut $180° - \theta_2$, et $\cos(180° - \theta_2) = -\cos\theta_2$. Le signe du dernier terme d'Al-Kashi change donc :

$$OC^2 = 300^2 + 200^2 + 2 \times 300 \times 200 \cos\theta_2$$

On remplace $OC^2 = 170\,000$ et on isole le cosinus :

$$\cos\theta_2 = \frac{170\,000 - 90\,000 - 40\,000}{120\,000} = \frac{1}{3}$$

D'où $\theta_2 \approx 70{,}5°$ ou $\theta_2 \approx -70{,}5°$ : coude d'un côté ou de l'autre de la droite $(OC)$.

**Étape 4, le coude.** Le coude est en $R(\theta_1)(300 \,; 0) = (300\cos\theta_1 \,; 300\sin\theta_1)$. Pour $\theta_1 \approx -13{,}2°$, son ordonnée $y = 300\sin(-13{,}2°)$ est négative, environ $-68{,}4$ avec l'angle non arrondi. Pour $\theta_1 \approx 41{,}3°$, on trouve $(225{,}5 \,; 197{,}8)$, avec $y > 0$.

**Conclusion.** Deux positions du bras amènent la pince en $C$. Seule celle avec $\theta_1 \approx 41{,}3°$ et $\theta_2 \approx -70{,}5°$ garde le coude hors du convoyeur.

:::

```python run
from math import acos, atan2, cos, degrees, hypot, radians, sin

ARM = 300        # mm
FOREARM = 200    # mm
TARGET = (400, 100)


def rotate(angle_degrees, point):
    """Image of a point by the rotation of given angle around the origin."""
    a = radians(angle_degrees)
    x, y = point
    return (cos(a) * x - sin(a) * y, sin(a) * x + cos(a) * y)


def tip(theta_1, theta_2):
    """Position of the gripper, elbow first."""
    elbow = rotate(theta_1, (ARM, 0))
    hand = rotate(theta_1 + theta_2, (FOREARM, 0))
    return elbow, (elbow[0] + hand[0], elbow[1] + hand[1])


def num(value):
    """Number to one decimal with a French decimal comma."""
    return f"{value:.1f}".replace(".", ",")


def fr(point):
    """Coordinates to 0.1 mm with a French decimal comma."""
    return " ; ".join(num(c) for c in point)


print("essai 30°, 60° : pince en (" + fr(tip(30, 60)[1]) + ")")
distance = hypot(*TARGET)
cos_elbow = (distance**2 - ARM**2 - FOREARM**2) / (2 * ARM * FOREARM)
elbow_angle = degrees(acos(cos_elbow))
direction = degrees(atan2(TARGET[1], TARGET[0]))
for theta_2 in (elbow_angle, -elbow_angle):
    along, across = rotate(theta_2, (FOREARM, 0))
    theta_1 = direction - degrees(atan2(across, ARM + along))
    elbow, gripper = tip(theta_1, theta_2)
    verdict = "convoyeur touché" if elbow[1] < 0 else "à garder"
    print(f"θ1 = {num(theta_1)}°, θ2 = {num(theta_2)}° : {verdict}")
    print(f"  coude ({fr(elbow)}), pince ({fr(gripper)})")
```

![Exercice 7, résultats à l'échelle : OC ≈ 412,3 mm, cos θ2 = 1/3 donc θ2 ≈ ± 70,5° ; coude en (292,1 ; −68,4) pour θ1 ≈ −13,2° (dans le convoyeur, rejeté) ou en (225,5 ; 197,8) pour θ1 ≈ 41,3°, θ2 ≈ −70,5° (retenu)](img/mat-scara-graphe.svg)

**Sur le graphe.**

- **Deux coudes.** Les deux bras brisés atteignent la même cible $C$, symétriques par rapport à la droite $(OC)$ en pointillés.
- **Convoyeur.** Le coude rouge plonge dans la zone orange ; le coude vert reste au-dessus.
- **Interprétation.** Le calcul donne deux solutions. C'est le convoyeur qui décide laquelle garder.

**Décision : on programme θ1 ≈ 41,3° et θ2 ≈ −70,5°, et on interdit dans le programme toute position du coude au-dessus du convoyeur.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une matrice a pour première colonne $(2 \,; 1)$ et pour seconde colonne $(0 \,; 3)$. Quelle est l'image du vecteur $(4 \,; 1)$ ?
2. Où arrive le point $(3 \,; 2)$ après une rotation de 90° autour de l'origine ?
3. Une matrice a pour colonnes $(0{,}6 \,; 0{,}8)$ et $(0{,}8 \,; -0{,}6)$. Est-ce une rotation ou un miroir ?
4. On passe un vecteur dans un miroir $S$, puis on le tourne avec $R$. Quel produit écrit-on, $R \times S$ ou $S \times R$ ?
5. Cette question vient du cours sur la géométrie dans l'espace. Quelle est la distance entre $A(1 \,; 0 \,; 2)$ et $B(3 \,; 3 \,; 8)$ ?

**Solution**

1. **(8 ; 7).** 4 fois la première colonne donne (8 ; 4), et on ajoute (0 ; 3). À revoir : [Lire une matrice dans ses colonnes](#lire-une-matrice-dans-ses-colonnes).
2. **(−2 ; 3).** Le cosinus de 90° est nul et le sinus vaut 1. À revoir : [La matrice de rotation](#la-matrice-de-rotation).
3. **Un miroir.** Les colonnes ont une longueur de 1 et sont perpendiculaires, mais le déterminant vaut −0,36 moins 0,64, soit −1. À revoir : [Exercice 3](#exercice-3-rotation-miroir-ou-deformation).
4. **R × S.** Le miroir agit en premier, il s'écrit donc à droite. À revoir : [Enchaîner deux transformations](#enchainer-deux-transformations).
5. **7.** Les écarts sont 2, 3 et 6 : 4 plus 9 plus 36 font 49. À revoir : [Géométrie dans l'espace](geometrie-espace.md).

## L'essentiel

- Appliquer une matrice, c'est multiplier ; ses colonnes sont les images de $\vec{e}_1$ et $\vec{e}_2$ :
  - $\boldsymbol{\begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} a\,x + b\,y \\ c\,x + d\,y \end{pmatrix}}$
- Le déterminant donne le facteur des aires :
  - $\boldsymbol{\det = a\,d - b\,c}$
- La rotation tourne sans déformer :
  - $\boldsymbol{R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}}$
  - $\boldsymbol{R(\theta_1)\,R(\theta_2) = R(\theta_1 + \theta_2)}$
- Enchaîner, c'est multiplier, de droite à gauche :
  - $\boldsymbol{B\,(A\,\vec{v}) = (B \times A)\,\vec{v}}$
- En général, l'ordre compte : $A \times B$ et $B \times A$ ne sont pas la même matrice.
- Une rotation et un miroir ont des colonnes de longueur 1 et perpendiculaires. Le déterminant les distingue : 1 pour une rotation, −1 pour un miroir.
- À quoi cela sert : tourner une image, lire un point dans un autre repère, piloter un robot.
- Image mentale : les flèches $\vec{e}_1$, $\vec{e}_2$ et leurs images.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Appliquer une transformation | produit matrice × vecteur | Les formules |
| Savoir ce que fait une matrice | lire ses colonnes, calculer $\det$ | Exercice 3 |
| Tourner un vecteur | $R(\theta)$ | Les formules, Exercice 1 |
| Passer du repère de la pièce à celui de la machine | multiplier par $R$ | Exemple travaillé |
| Enchaîner des rotations | $R(\theta_1)\,R(\theta_2) = R(\theta_1 + \theta_2)$ | Exercice 2 |
| Répéter une rotation | puissances $R(\theta)^n = R(n\theta)$ | Exercice 4 |
| Retrouver la commande d'une cible | $A^{-1}$, si $\det A \neq 0$ | Exercice 5 |
| Enchaîner rotation et translation | $R\,\vec{p} + \vec{t}$, dans cet ordre | Exercice 6 |
| Défaire une transformation | ordre inverse : $-\vec{t}$, puis $R(-\theta)$ | Exercice 6 |
| Placer un bras à deux segments | $R(\theta_1)R(\theta_2) = R(\theta_1 + \theta_2)$ et Al-Kashi | Exercice 7 |

# Ressources et liens

## Sources du cours

- [*Matrices et applications linéaires*, Exo7, d'après un cours de Sophie Chemla, réécrit par Arnaud Bodin](https://exo7.emath.fr/cours/ch_matlin.pdf) : matrice de rotation, produit de matrices.
- [*Déterminants*, Exo7, d'après des cours de Sophie Chemla et d'Eva Bayer-Fluckiger, réécrits par Arnaud Bodin et Niels Borne](https://exo7.emath.fr/cours/ch_determinants.pdf) : lien entre l'aire et le déterminant. Exo7 est un site de cours écrits par des professeurs d'université.

## Vidéos et liens

- [Vidéo — Exo7 : Matrices et applications linéaires, partie 3, matrice d'une application linéaire](https://www.youtube.com/watch?v=QpwkRmrMWgc)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Résoudre un système à l'aide des matrices](https://youtu.be/vhmGn_x7UZ4)
- [YouTube — matrices, terminale maths expertes](https://www.youtube.com/results?search_query=matrices+terminale+maths+expertes+cours)
- [YouTube — matrice de rotation](https://www.youtube.com/results?search_query=matrice+de+rotation+2D+cours)
- [YouTube — matrices de rotation 3D en robotique](https://www.youtube.com/results?search_query=matrice+de+rotation+3d+robotique)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
