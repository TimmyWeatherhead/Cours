---
titre: Produit scalaire : projeter, composer, tester l'orthogonalité
niveau: intermediaire
tags: [premiere, produit scalaire, projection, orthogonalité, travail, effort]
ordre: 4
resume: Un nombre qui mesure l'effet d'une flèche le long d'une autre — composante utile d'un effort, travail d'une force, test de perpendicularité.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Vient de** : [repères et vecteurs](reperes-vecteurs.md) · [trigonométrie du triangle rectangle](../fil-3-trigonometrie/trigonometrie-triangle.md) (fil 3) · **Sert à** : géométrie de l'espace (Tle) → torseurs et RDM (BUT)

# Ce que la notion représente

Le produit scalaire répond à la question : **combien de $\vec{u}$ agit dans la direction de $\vec{v}$ ?**

```mermaid
flowchart LR
    U["vecteur u"] --- V["vecteur v, angle θ"]
    P["u · v = ‖u‖ × ‖v‖ × cos θ<br/>= la longueur de u projetée sur v, fois ‖v‖"] --> Z["u · v = 0 ⇔ θ = 90°<br/>flèches perpendiculaires"]
    U2["u = 100 % utile si θ = 0<br/>u · v maximal"] --- P
    U3["u = 0 % utile si θ = 90°<br/>u · v = 0"] --- P
```

> **À retenir** : le produit scalaire est un **nombre** (pas une flèche) : il mesure l'**effet utile** d'un vecteur dans la direction d'un autre. Perpendiculaire = effet nul.

# La formule

$$\vec{u} \cdot \vec{v} = \lVert\vec{u}\rVert\,\lVert\vec{v}\rVert\cos\theta = x_u\,x_v + y_u\,y_v \qquad \vec{u} \perp \vec{v} \iff \vec{u} \cdot \vec{v} = 0 \qquad \cos\theta = \frac{\vec{u} \cdot \vec{v}}{\lVert\vec{u}\rVert\,\lVert\vec{v}\rVert}$$

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\cos\theta$ | le facteur d'utilité (1 = plein, 0 = rien) | angle effort/déplacement |
| $\vec{u} \cdot \vec{v}$ | l'effet de $u$ dans la direction de $v$ | travail d'une force |
| $x_ux_v + y_uy_v$ | la formule en coordonnées | calcul direct au tableur |
| $\vec{u} \cdot \vec{v} = 0$ | test d'orthogonalité | vérifier un plan d'appui |

En mécanique, le **travail** d'une force est un produit scalaire : $W = \vec{F} \cdot \vec{d}$. Une force perpendiculaire au déplacement ne travaille pas — c'est le $\cos\theta = 0$.

# Le lien dans le fil rouge

```mermaid
flowchart LR
    P["Vecteurs : flèches et<br/>déplacements (2nde)"] --> N["Produit scalaire :<br/>projeter et composer (1ère)"] --> E1["Espace : plans et<br/>vecteurs normaux (Tle)"]
    N --> E2["Travail W = F·d,<br/>composante utile (fil 1 : énergie)"]
    E1 --> E3["Torseurs, RDM,<br/>pressions de contact (BUT)"]
```

Le chapitre [repères et vecteurs](reperes-vecteurs.md) savait **ajouter** des flèches ; le produit scalaire sait **mesurer** leur interaction. C'est le premier produit qui transforme deux vecteurs en nombre — la brique qui donnera les équations de plans (Tle), puis les calculs de moments (BUT). Il relie aussi le fil 2 au fil 3 : le $\cos\theta$ vient du triangle rectangle.

# Exemple travaillé

Un vérin pousse avec $\vec{F}(400 \,; 300)$ N et le plateau se déplace de $\vec{d}(1{,}5 \,; 0)$ m.

1. **Produit scalaire** : $W = \vec{F} \cdot \vec{d} = 400 \times 1{,}5 + 300 \times 0 = 600$ J.
2. **Lecture** : seule la composante horizontale de $\vec{F}$ (400 N) travaille ; la composante verticale (300 N, perpendiculaire au déplacement) ne rapporte rien.
3. **Angle** : $\cos\theta = \dfrac{600}{500 \times 1{,}5} = 0{,}8$, soit $\theta \approx 36{,}9°$ — l'effort n'est efficace qu'à 80 %.

# Pièges classiques

> **Piège classique** : oublier le $\cos\theta$. $\lVert\vec{u}\rVert \times \lVert\vec{v}\rVert$ n'est pas le produit scalaire : c'est sa valeur **maximale** (atteinte si $\theta = 0$). Le facteur $\cos\theta$ est tout l'intérêt physique de l'outil.

> **Piège n°2** : croire que le produit scalaire donne un vecteur. Il donne un **nombre** (positif, négatif ou nul). Négatif = les vecteurs sont plus opposés que perpendiculaires ($\theta > 90°$) — une force qui freine a un travail négatif.

> **Piège n°3** : additionner les normes. $\lVert\vec{u} + \vec{v}\rVert = \lVert\vec{u}\rVert + \lVert\vec{v}\rVert$ n'est vrai que si les vecteurs sont **colinéaires de même sens**. Pour deux vecteurs perpendiculaires, c'est Pythagore : $\lVert\vec{u} + \vec{v}\rVert^2 = \lVert\vec{u}\rVert^2 + \lVert\vec{v}\rVert^2$, ce qui équivaut à $\vec{u} \cdot \vec{v} = 0$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Angle entre deux vecteurs

$\vec{u}(3 \,; 4)$ et $\vec{v}(5 \,; 0)$. Calculer $\vec{u} \cdot \vec{v}$, puis l'angle entre les deux vecteurs.

**Solution**

$\vec{u} \cdot \vec{v} = 15 + 0 = 15$ ; $\lVert\vec{u}\rVert = 5$, $\lVert\vec{v}\rVert = 5$ ; $\cos\theta = \frac{15}{25} = 0{,}6$, donc $\theta \approx 53{,}1°$. (Retrouvé aussi par la géométrie : $\vec{u}$ a un angle de 53,1° avec l'horizontale.)

## Exercice 2 — Composante utile d'une force d'usinage (exercice pivot : RDM)

**Énoncé.** Un outil exerce $\vec{F}(180 \,; -240)$ N sur la pièce ; l'avance se fait selon $\vec{e}(1 \,; 0)$.

1. Calculer la composante de $\vec{F}$ **dans la direction de l'avance** (produit scalaire avec $\vec{e}$, puis division par $\lVert\vec{e}\rVert = 1$).
2. La composante perpendiculaire à l'avance est-elle nulle ? Que représente-t-elle ?
3. Le moteur d'avance doit vaincre la composante d'avance plus une résistance de 120 N. Puissance absorbée si l'avance vaut 0,2 m/s ?

**Solution**

1. $\vec{F} \cdot \vec{e} = 180 \times 1 + (-240) \times 0 = 180$ N : la composante d'avance vaut 180 N.
2. Non : $\lVert\vec{F}\rVert = \sqrt{180^2 + 240^2} = 300$ N ; composante perpendiculaire $= \sqrt{300^2 - 180^2} = 240$ N. C'est la **force d'écartement** reprise par le bridage — qui ne consomme pas de puissance moteur mais charge la pièce.
3. Puissance = force utile × vitesse : $(180 + 120) \times 0{,}2 = 60$ W. **La décomposition par produit scalaire sépare ce qui coûte de l'énergie de ce qui charge la structure** — réflexe de base du calcul en RDM.

# Ce qu'il faut retenir

- $\vec{u} \cdot \vec{v} = \lVert\vec{u}\rVert\lVert\vec{v}\rVert\cos\theta = x_ux_v + y_uy_v$ : un **nombre**.
- $\vec{u} \cdot \vec{v} = 0 \iff$ perpendiculaires.
- Travail d'une force : $W = \vec{F} \cdot \vec{d}$ — perpendiculaire = travail nul.
- Image mentale : l'ombre de $\vec{u}$ projetée sur $\vec{v}$, multipliée par $\lVert\vec{v}\rVert$.
- En GMP : composantes utiles, travail, tests de perpendicularité, équations de plans.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer un produit scalaire | $x_ux_v + y_uy_v$ | La formule |
| Trouver l'angle entre deux vecteurs | $\cos\theta = \frac{\vec{u}\cdot\vec{v}}{\lVert\vec{u}\rVert\lVert\vec{v}\rVert}$ | La formule |
| Tester la perpendicularité | $\vec{u} \cdot \vec{v} = 0$ | La formule |
| Calculer un travail | $W = \vec{F} \cdot \vec{d}$ | Exemple travaillé |
| Séparer effort utile / écartement | projection sur $\vec{e}$, puis Pythagore | Exercice 2 |

# Ressources et liens

- [Yvan Monka — Produit scalaire (1ère)](https://www.youtube.com/results?search_query=yvan+monka+produit+scalaire+premi%C3%A8re)
- [Ilemaths — exercices sur le produit scalaire](https://www.ilemaths.net/)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
