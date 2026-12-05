---
titre: Matrices et rotations : tourner les vecteurs
niveau: intermediaire
tags: [terminale, matrices, rotation, transformation, produit matriciel, 3D]
ordre: 6
resume: La matrice comme machine à transformer des flèches — produit matriciel, matrice de rotation, enchaînement de transformations — le sas vers les changements de repères 3D du BUT.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Vient de** : [géométrie de l'espace](geometrie-espace.md) · [repères et vecteurs](reperes-vecteurs.md) · **Sert à** : [changement de base](changement-de-base-complexes.md) (Tle-BUT) → algèbre linéaire (F212), torseurs, FAO (BUT)

# Ce que la notion représente

Une matrice est une **machine à transformer des flèches** : on lui donne un vecteur, elle rend un vecteur image — tourné, allongé ou projeté selon sa construction.

```mermaid
flowchart LR
    V["vecteur (x ; y)<br/>flèche de départ"] --> MM["matrice R(θ)<br/>machine à tourner"] --> W["vecteur image (x′ ; y′)<br/>flèche tournée de θ"]
    E["Ex. : R(90°) envoie (1 ; 0) sur (0 ; 1)<br/>et (0 ; 1) sur (−1 ; 0)"]
```

```mermaid
flowchart LR
    A["Rotation A<br/>matrice R_A"] --> C["Enchaînement :<br/>produit matriciel R_B × R_A"]
    B["Rotation B<br/>matrice R_B"] --> C
    C --> D["Une seule matrice fait<br/>le travail des deux"]
```

> **À retenir** : **appliquer une matrice = multiplier**. Et enchaîner deux transformations = **multiplier les matrices** — l'ordre compte, comme l'ordre des rotations d'un robot.

# La formule

**Produit matrice × vecteur** (2×2) :

$$\begin{pmatrix} a & b \\ c & d \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} ax + by \\ cx + dy \end{pmatrix}$$

**Matrice de rotation** (2D) et sa version 3D autour de l'axe Z :

$$R(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix} \qquad R_z(\theta) = \begin{pmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{pmatrix}$$

**Propriétés clés** : $R(\theta_1)\,R(\theta_2) = R(\theta_1 + \theta_2)$ (les rotations s'additionnent) ; $R(-\theta) = R(\theta)^{-1}$ (tourner en arrière) ; $\det R(\theta) = 1$ (les rotations ne déforment pas).

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $R(\theta)$ | machine à tourner de $\theta$ | orientation d'une broche, d'un axe robot |
| $A \times \vec{v}$ | image du vecteur $\vec{v}$ par la machine $A$ | position outil après transformation |
| $A \times B$ | la transformation B **puis** A | enchaînement de deux axes du robot |
| $\det A$ | facteur de déformation des aires | $\det = 1$ : rigidité, pas de déformation |

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Vecteurs : déplacements<br/>(2nde)"] --> Q["Espace : plans et<br/>normales (Tle)"] --> N["Matrices : tourner<br/>(Tle maths expertes)"] --> E1["Changement de base :<br/>eⁱᶿ, la rotation en 1 nombre (Tle)"]
    N --> E2["Algèbre linéaire F212,<br/>torseurs, FAO (BUT)"]
```

Jusqu'ici les vecteurs étaient **décrits** ; les matrices les **transforment**. Le chapitre [changement de base](changement-de-base-complexes.md) montrera que la matrice de rotation 2D est exactement la multiplication par $e^{i\theta}$ — les complexes et les matrices sont deux écritures du même geste : tourner. En 3D, les complexes ne suffisent plus : on passe aux matrices $3 \times 3$, l'outil du BUT (fiche F212). En Terminale, les matrices sont au programme de l'option **maths expertes**.

# Exemple travaillé

Le repère pièce est tourné de 90° par rapport au repère machine : ses axes sont ceux de la machine tournés de 90°. Un trou est programmé à $(50 \,; 10)$ dans le repère pièce.

1. **Machine de transformation** : $R(90°) = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ ($\cos 90° = 0$, $\sin 90° = 1$).
2. **Application** :

$$R(90°)\begin{pmatrix} 50 \\ 10 \end{pmatrix} = \begin{pmatrix} 0 \times 50 - 1 \times 10 \\ 1 \times 50 + 0 \times 10 \end{pmatrix} = \begin{pmatrix} -10 \\ 50 \end{pmatrix}$$

3. Le trou est aux coordonnées machine $(-10 \,; 50)$ : **le trou n'a pas bougé**, on l'a seulement relu dans un autre repère. Les colonnes de $R(90°)$ sont les axes de la pièce écrits dans le repère machine. Si c'était au contraire le repère machine qui était tourné de 90° par rapport à la pièce, il faudrait $R(-90°)$.

# Pièges classiques

> **Piège classique** : inverser l'ordre du produit matriciel. $A \times B \ne B \times A$ en général : $(R_B \times R_A)\,\vec{v}$ applique **d'abord** $R_A$, **ensuite** $R_B$. Tourner puis translater n'est pas translater puis tourner — c'est la source n°1 d'erreurs en robotique.

> **Piège n°2** : croire que toute matrice est une rotation. Une matrice peut allonger, écraser, refléter. La signature d'une rotation : $\det = 1$ et les colonnes orthonormées. $\det = -1$ trahit une **symétrie** (miroir) — le sens de rotation s'inverse.

> **Piège n°3** : mélanger les repères dans le produit. Une formule de type "coordonnées machine = R × coordonnées pièce + translation" exige que le vecteur soit **dans le repère pièce**. Mélanger les coordonnées de deux repères dans le même produit donne des résultats plausibles et faux.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Rotations successives

Appliquer $R(90°)$ puis $R(180°)$ au vecteur $(3 \,; 1)$, directement et par produit matriciel. Vérifier.

**Solution**

- Direct : $R(90°)(3 \,; 1) = (-1 \,; 3)$ puis $R(180°)(-1 \,; 3) = (1 \,; -3)$.
- Produit : $R(180°) \times R(90°) = R(270°) = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$, et $R(270°)(3 \,; 1) = (1 \,; -3)$ ✓.
- Les rotations s'additionnent : $90° + 180° = 270°$ — l'enchaînement est une seule rotation.

## Exercice 2 — Chaîne cinématique d'un axe robot (exercice pivot : robotique)

**Énoncé.** La pince d'un robot subit, dans l'ordre : une rotation de 30° autour de l'axe Z ($R_z(30°)$), puis une translation de $\vec{t}(100 \,; 0 \,; 0)$ mm. Un point outil est à $\vec{p} = (20 \,; 0 \,; 0)$ mm dans le repère de la pince.

1. Position finale de l'outil : $\vec{p}' = R_z(30°)\,\vec{p} + \vec{t}$ ?
2. L'opérateur écrit $\vec{p}' = R_z(30°)(\vec{p} + \vec{t})$. Quel résultat obtient-il à tort ? Quelle différence ?

**Solution**

1. $R_z(30°)(20 \,; 0 \,; 0) = (20\cos 30° \,; 20\sin 30° \,; 0) \approx (17{,}3 \,; 10 \,; 0)$, puis translation : $\vec{p}' \approx (117{,}3 \,; 10 \,; 0)$ mm.
2. $\vec{p} + \vec{t} = (120 \,; 0 \,; 0)$, puis rotation : $(120\cos 30° \,; 120\sin 30° \,; 0) \approx (103{,}9 \,; 60 \,; 0)$. **Écart d'environ 52 mm** : la translation a été tournée avec le point. **L'ordre rotation-translation n'est pas négociable** — c'est le piège quotidien des transformations en FAO/robotique, et la raison pour laquelle les matrices homogènes (4×4, au BUT) codent rotation ET translation dans un seul produit ordonné.

# Ce qu'il faut retenir

- Matrice = machine à transformer ; appliquer = **multiplier**.
- $R(\theta)$ tourne sans déformer ($\det = 1$) ; enchaîner = multiplier, **l'ordre compte**.
- Colonnes de $R(\theta)$ = images des vecteurs de base : lire une rotation dans ses colonnes.
- Image mentale : les flèches $e_1, e_2$ et leur image tournée.
- En GMP : repère pièce ↔ repère machine, chaînes cinématiques, F212 au BUT.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Appliquer une transformation | produit matrice × vecteur | La formule |
| Tourner en 2D | $R(\theta) = \begin{pmatrix}\cos\theta & -\sin\theta\\ \sin\theta & \cos\theta\end{pmatrix}$ | La formule |
| Enchaîner deux transformations | produit matriciel, ordre = sens d'application | Pièges classiques |
| Reconnaître une rotation | $\det = 1$, colonnes orthonormées | Pièges classiques |
| Transformer en 3D avec translation | $R_z(\theta)\,\vec{p} + \vec{t}$, ordre strict | Exercice 2 |

# Ressources et liens

- [Yvan Monka — Matrices (Tle spé)](https://www.youtube.com/results?search_query=yvan+monka+matrices+terminale+sp%C3%A9)
- [YouTube — matrices de rotation 3D](https://www.youtube.com/results?search_query=matrice+de+rotation+3d+cours)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
