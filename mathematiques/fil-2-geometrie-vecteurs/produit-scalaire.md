---
id: Timmy-MAT-GEO-PSCA-001
titre: Produit scalaire : projeter, mesurer un angle, tester l'orthogonalité
niveau: intermediaire
classe: Première
filiere: [lycée]
tags: [premiere, produit scalaire, projection, orthogonalité, Al-Kashi, travail, effort]
metiers: [Conception mécanique et calcul, Automatisme, Méthodes]
ordre: 4
resume: Quand on pousse un objet de biais, une partie seulement de la poussée le fait avancer. Le produit scalaire calcule cette partie. Il sert aussi à trouver un angle, à vérifier un angle droit et à étendre le théorème de Pythagore à tous les triangles.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Vient de** : [repères et vecteurs](reperes-vecteurs.md) · [Pythagore](pythagore-controle-equerre.md) · [trigonométrie du triangle rectangle](../fil-3-trigonometrie/trigonometrie-triangle.md) (fil 3) · **Sert à** : [géométrie dans l'espace](geometrie-espace.md) (plans, vecteurs normaux), [matrices et rotations](matrices-rotations.md), [torseurs et statique](torseurs-statique.md)

> **Programme officiel** · Programme de spécialité mathématiques de première générale (BO n° 14 du 2 avril 2026) · géométrie : produit scalaire (définition par le projeté orthogonal, expression avec le cosinus, expression dans une base orthonormée), orthogonalité, formule d'Al-Kashi, applications au calcul d'angles et de longueurs

**À la fin de ce cours, vous saurez :**

- calculer un produit scalaire et le travail d'une force (exercice 1) ;
- trouver un angle, vérifier un angle droit (exercices 2 et 7) ;
- utiliser la loi d'Al-Kashi dans n'importe quel triangle (exercices 3 et 4) ;
- calculer la distance d'un point à une droite (exercice 5) ;
- séparer une force en deux parties perpendiculaires (exercice 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## L'ombre d'un vecteur sur un autre

<!-- zone-niveau ombre-produit-scalaire : 3ème → Première -->
::: niveau 3ème
Un vérin pousse un chariot de biais par rapport au rail. On dessine sa force par une flèche qui avance de 3 le long du rail et monte de 4. Si on l'éclaire perpendiculairement au rail, son **ombre** sur le rail mesure 3 : c'est la partie de la poussée qui fait avancer le chariot.

Par Pythagore, la flèche mesure :

$$\sqrt{3^2 + 4^2} = \sqrt{25} = 5$$

On pose sur le rail une flèche de longueur 5. On multiplie la longueur de l'ombre par la longueur de cette flèche :

$$3 \times 5 = 15$$

Ce **nombre** sera appelé en Première le **produit scalaire** des deux flèches. Il est nul si les flèches sont perpendiculaires : l'ombre n'est plus qu'un point.
:::

::: niveau Seconde
Un vérin pousse un chariot de biais : sa force est le vecteur $\vec{u}(3 \,; 4)$, le rail suit le vecteur $\vec{v}(5 \,; 0)$. Éclairée perpendiculairement au rail, la flèche de $\vec{u}$ laisse sur le rail une **ombre** de longueur 3 : c'est la partie utile de la poussée.

On multiplie la longueur de l'ombre par la norme de $\vec{v}$ :

$$3 \times \lVert\vec{v}\rVert = 3 \times 5 = 15$$

Ce **nombre** (pas un vecteur) s'appelle le **produit scalaire** $\vec{u} \cdot \vec{v}$ ; il est étudié en Première. Il est positif quand les vecteurs vont dans le même sens, nul quand ils sont perpendiculaires, négatif quand ils vont plutôt en sens contraire.
:::

::: niveau Première
Un vérin pousse un chariot, mais pas tout à fait dans la direction du rail. Quelle part de sa poussée fait réellement avancer le chariot ? On éclaire la flèche de la force perpendiculairement au rail : son **ombre** sur le rail est la partie utile. Cette ombre s'appelle la **projection orthogonale** de la force sur la direction du rail.

Le **produit scalaire** $\vec{u} \cdot \vec{v}$ est la longueur de l'ombre de $\vec{u}$ sur $\vec{v}$, multipliée par la longueur de $\vec{v}$. C'est un **nombre**, pas une flèche :

- il est grand quand les deux vecteurs vont dans le même sens ;
- il est nul quand ils sont perpendiculaires (l'ombre se réduit à un point) ;
- il est négatif quand ils vont plutôt en sens contraire (l'ombre tombe derrière).
:::

::: facile
Un vérin pousse un chariot de biais.
Une partie de la force fait avancer le chariot.
C'est l'**ombre** de la force sur le rail.
Le **produit scalaire** utilise cette ombre.
Le résultat est un **nombre**.
:::

## Deux façons de le calculer

<!-- zone-niveau deux-calculs : 3ème → Première -->
::: niveau 3ème
Reprenons la flèche de longueur 5 penchée d'un angle $\theta$ sur le rail. L'ombre est le côté adjacent à l'angle $\theta$ dans un triangle rectangle d'hypoténuse 5 : elle vaut $5 \cos\theta$. Ici l'ombre mesure 3, donc :

$$\cos\theta = \frac{3}{5} = 0{,}6$$

La calculatrice donne $\theta \approx 53{,}1°$.

Autre calcul, avec les écarts : on multiplie les écarts en X entre eux, ceux en Y entre eux, et on additionne.

$$3 \times 5 + 4 \times 0 = 15$$

On retrouve $3 \times 5 = 15$ : les deux calculs donnent le même nombre.
:::

::: niveau Seconde
La norme de $\vec{u}(3 \,; 4)$ vaut $\lVert\vec{u}\rVert = \sqrt{3^2 + 4^2} = 5$. Si $\theta$ est l'angle entre $\vec{u}$ et $\vec{v}$, l'ombre est le côté adjacent du triangle rectangle d'hypoténuse $\lVert\vec{u}\rVert$ : elle vaut $\lVert\vec{u}\rVert\cos\theta$, ici 3.

Avec les coordonnées dans une base orthonormée, on multiplie les abscisses entre elles, les ordonnées entre elles, et on additionne :

$$3 \times 5 + 4 \times 0 = 15$$

On retrouve le même nombre. En Première, cette égalité sert à **trouver un angle** à partir de coordonnées.
:::

::: niveau Première
Avec l'angle $\theta$ entre les deux vecteurs, la longueur de l'ombre vaut $\lVert\vec{u}\rVert\cos\theta$ : c'est le côté adjacent du triangle rectangle, vu au [fil 3](../fil-3-trigonometrie/trigonometrie-triangle.md).

Avec les coordonnées dans une base orthonormée, le calcul est encore plus simple : on multiplie les abscisses entre elles, les ordonnées entre elles, et on additionne. Les deux calculs donnent le même nombre. C'est cette égalité qui permet de **trouver un angle** à partir de coordonnées.
:::

::: facile
On calcule le produit scalaire de 2 façons.
1re façon : avec les longueurs et le cosinus de l'angle.
2e façon : avec les coordonnées des vecteurs.
Les 2 façons donnent le même nombre.
:::

## Perpendiculaires : produit nul

<!-- zone-niveau orthogonalite-produit-nul : 3ème → Première -->
::: niveau 3ème
Faisons tourner la flèche jusqu'à la verticale : elle monte de 5 sans avancer, elle est perpendiculaire au rail. Son ombre sur le rail se réduit à un point, de longueur 0. Avec les écarts, le calcul le confirme :

$$0 \times 5 + 5 \times 0 = 0$$

En Première, on démontre l'inverse : si ce calcul donne 0 (avec des flèches de longueur non nulle), les deux flèches forment un **angle droit**.
:::

::: niveau Seconde
Si $\vec{u}$ et $\vec{v}$ sont perpendiculaires, l'ombre est réduite à un point. Avec $\vec{u}(0 \,; 5)$ et $\vec{v}(5 \,; 0)$ :

$$0 \times 5 + 5 \times 0 = 0$$

En Première, on démontre la réciproque : un produit scalaire nul entre vecteurs non nuls prouve un **angle droit**. C'est un test aussi rapide que celui de colinéarité vu en Seconde, $x\,y' - y\,x' = 0$.
:::

::: niveau Première
Si $\vec{u}$ et $\vec{v}$ sont perpendiculaires, l'ombre est nulle : $\vec{u} \cdot \vec{v} = 0$. Réciproquement, un produit scalaire nul (entre vecteurs non nuls) prouve un angle droit. Pour vérifier un angle droit, il suffit donc de deux multiplications et d'une addition.
:::

::: facile
2 vecteurs forment un angle droit.
L'ombre a une longueur égale à 0.
Le produit scalaire est égal à 0.
Ce calcul prouve un **angle droit**.
:::

## Al-Kashi : Pythagore pour tous les triangles

<!-- zone-niveau al-kashi-ecart-pythagore : 3ème → Première -->
::: niveau 3ème
Dans le triangle de côtés $AB = 6$, $AC = 7$ et $BC = 10$, on compare comme avec [Pythagore](pythagore-controle-equerre.md) :

$$6^2 + 7^2 = 36 + 49 = 85 \qquad 10^2 = 100$$

Comme $100 \neq 85$, l'angle en $A$ n'est pas droit ; ici il est plus grand qu'un angle droit. L'écart vaut $100 - 85 = 15$. En Première, la **loi d'Al-Kashi** calcule cet écart pour tous les triangles et en tire l'angle.
:::

::: niveau Seconde
Dans un triangle quelconque, le carré du troisième côté n'est plus égal à la somme des deux autres carrés. Pour le triangle $AB = 6$, $AC = 7$, $BC = 10$ :

$$BC^2 - (AB^2 + AC^2) = 100 - 85 = 15$$

La **loi d'Al-Kashi**, vue en Première, calcule cet écart avec les longueurs $AB$, $AC$ et l'angle en $A$. Il est positif ici, car l'angle en $A$ est obtus. Quand l'angle est droit, l'écart est nul : on retrouve [Pythagore](pythagore-controle-equerre.md).
:::

::: niveau Première
Dans un triangle quelconque, la **loi d'Al-Kashi** dit de combien le carré du troisième côté s'écarte de la somme des deux autres carrés. L'écart vaut $-2$ fois le produit scalaire $\overrightarrow{AB} \cdot \overrightarrow{AC}$ : pour le triangle 6-7-10, $BC^2 - (AB^2 + AC^2) = 15 = -2 \times (-7{,}5)$. Quand l'angle est droit, l'écart est nul : on retrouve [Pythagore](pythagore-controle-equerre.md).
:::

```mermaid
flowchart TB
    U["Deux vecteurs u et v,<br/>angle θ"] --> O["Ombre de u sur v :<br/>‖u‖ cos θ"]
    O --> P["u · v = ombre × ‖v‖"]
    P --> S["θ aigu : positif"]
    P --> Z["θ = 90° : nul"]
    P --> N["θ obtus : négatif"]
    P --> K["Al-Kashi :<br/>Pythagore corrigé"]
```

> **À retenir** :
>
> - **Produit scalaire.** C'est un **nombre** : l'ombre de $\vec{u}$ sur $\vec{v}$, multipliée par la longueur de $\vec{v}$.
> - **Vecteurs perpendiculaires.** L'ombre est nulle, donc $\vec{u} \cdot \vec{v} = 0$.

::: facile
Pythagore marche avec un angle droit.
La **loi d'Al-Kashi** marche avec tous les triangles.
Elle ajoute un terme à Pythagore.
Avec un angle droit, ce terme vaut 0.
:::

# Les formules

## Avec l'angle, avec les coordonnées

$$\vec{u} \cdot \vec{v} = \lVert\vec{u}\rVert \, \lVert\vec{v}\rVert \cos\theta$$

$$\vec{u} \cdot \vec{v} = x\,x' + y\,y' \qquad \text{pour } \vec{u}(x \,; y),\ \vec{v}(x' \,; y')$$

On en tire l'angle :

$$\cos\theta = \frac{\vec{u} \cdot \vec{v}}{\lVert\vec{u}\rVert \, \lVert\vec{v}\rVert}$$

- $\lVert\vec{u}\rVert$ et $\lVert\vec{v}\rVert$ : les longueurs des deux vecteurs ;
- $\theta$ (lettre grecque « thêta ») : l'angle entre eux, de 0° à 180° ;
- $(x \,; y)$ et $(x' \,; y')$ : leurs coordonnées dans un repère orthonormé.

Par exemple, pour $(2 \,; 1)$ et $(4 \,; 3)$, le produit scalaire vaut $2 \times 4 + 1 \times 3 = 11$.

::: demonstration Les deux calculs donnent le même nombre

**Données.** Deux vecteurs non nuls $\vec{u}(x \,; y)$ et $\vec{v}(x' \,; y')$ dans un repère orthonormé, séparés d'un angle $\theta$.

**On cherche.** À montrer que $x\,x' + y\,y' = \lVert\vec{u}\rVert \, \lVert\vec{v}\rVert \cos\theta$.

**Raisonnement.** Démonstration directe : on dessine les deux vecteurs à partir d'un même point $A$, avec $\vec{u} = \vec{AB}$ et $\vec{v} = \vec{AC}$, puis on calcule $BC^2$ de deux façons.

**Étape 1, avec l'angle.** La hauteur issue de $B$ coupe la droite $(AC)$ en $H$. Le cours sur [Pythagore](pythagore-controle-equerre.md) a démontré, dans la preuve de la réciproque :

- pour un angle aigu en $A$, $BC^2 = AB^2 + AC^2 - 2 \times AC \times AH$ ;
- pour un angle obtus en $A$, $BC^2 = AB^2 + AC^2 + 2 \times AC \times AH$.

Dans le triangle rectangle $AHB$, $AH = AB\cos\theta$ si l'angle est aigu, et $AH = -AB\cos\theta$ s'il est obtus, car le cosinus est alors négatif. Les deux cas donnent la même formule :

$$BC^2 = AB^2 + AC^2 - 2 \times AB \times AC \cos\theta$$

Elle reste vraie pour un angle droit : le cosinus est nul, et c'est le théorème de Pythagore. Elle l'est aussi à 0° et à 180°, où les trois points sont alignés.

**Étape 2, avec les coordonnées.** Le vecteur $\vec{BC}$ a pour coordonnées $(x' - x \,;\, y' - y)$.

:::: calcul Développer le carré de la longueur
- [3] On applique la formule de la longueur :

  $$BC^2 = (x' - x)^2 + (y' - y)^2$$

- [4] On développe les deux carrés et on regroupe :

  $$BC^2 = (x^2 + y^2) + (x'^2 + y'^2) - 2\,(x\,x' + y\,y')$$

- [1] On reconnaît les carrés des deux longueurs :

  $$BC^2 = AB^2 + AC^2 - 2\,(x\,x' + y\,y')$$

::::

**Étape 3, comparer.** Les deux expressions de $BC^2$ ne diffèrent que par leur dernier terme. Ces derniers termes sont donc égaux :

$$x\,x' + y\,y' = AB \times AC \cos\theta$$

**Conclusion.** Comme $AB = \lVert\vec{u}\rVert$ et $AC = \lVert\vec{v}\rVert$, les deux calculs donnent le même nombre.

**Source.** [Jean-Philippe Préaux, *Géométrie du plan et de l'espace*, cours de classe préparatoire, site d'Aix-Marseille Université, partie « Produit scalaire »](https://www.i2m.univ-amu.fr/perso/jean-philippe.preaux/PDFbcpst/Beamer_Geometrie_VS.pdf) pour les deux expressions.

:::

**Ce que cela représente.**

- **Données.** Sur le dessin, $\vec{u} = (3 \,; 4)$ et $\vec{v} = (5 \,; 0)$.
- **Méthode.** L'ombre (le projeté orthogonal) de $\vec{u}$ sur $\vec{v}$ mesure 3 : $\vec{u} \cdot \vec{v} = 3 \times 5 = 15$. En coordonnées : $3 \times 5 + 4 \times 0 = 15$.
- **Résultat.** On divise par le produit des normes, et la calculatrice donne $\theta \approx 53{,}1°$ :

  $$\cos\theta = \frac{15}{5 \times 5} = 0{,}6$$

- **Interprétation.** Les deux calculs donnent le même nombre : c'est ce qui permet de trouver l'angle.

![Le vecteur u = (3 ; 4) et le vecteur v = (5 ; 0) ; l'ombre de u sur v mesure 3 ; l'angle entre eux vaut ≈ 53,1° ; u · v = 3 × 5 = 15](img/ps-projection.svg)

## Le signe du produit scalaire

Pour deux vecteurs non nuls, le signe du produit scalaire donne la sorte d'angle :

- si $\vec{u} \cdot \vec{v} > 0$, l'angle est **aigu** ;
- si $\vec{u} \cdot \vec{v} = 0$, l'angle est **droit** : les vecteurs sont **orthogonaux**, ce que l'on note $\vec{u} \perp \vec{v}$ ;
- si $\vec{u} \cdot \vec{v} < 0$, l'angle est **obtus**.

Par exemple, $(1 \,; 4)$ et $(8 \,; -2)$ sont orthogonaux, car $1 \times 8 + 4 \times (-2) = 0$.

::: demonstration Le signe et l'angle

**Données.** Deux vecteurs non nuls $\vec{u}$ et $\vec{v}$, séparés d'un angle $\theta$ compris entre 0° et 180°.

**On cherche.** Le lien entre le signe de $\vec{u} \cdot \vec{v}$ et l'angle.

**Raisonnement.** Raisonnement par disjonction de cas : on regarde le signe de chaque facteur du produit.

:::: calcul Le signe de chaque facteur
- [3] On écrit le produit scalaire avec l'angle :

  $$\vec{u} \cdot \vec{v} = \lVert\vec{u}\rVert \, \lVert\vec{v}\rVert \cos\theta$$

- [4] Les deux longueurs sont strictement positives. Le produit scalaire a donc le signe du cosinus.
- [1] Entre 0° et 180°, le cosinus est positif pour un angle aigu, nul pour un angle droit et négatif pour un angle obtus.

::::

**Conclusion.** Le produit scalaire est positif, nul ou négatif selon que l'angle est aigu, droit ou obtus. En particulier, un produit scalaire nul prouve un angle droit.

**Source.** [Jean-Philippe Préaux, *Géométrie du plan et de l'espace*, cours de classe préparatoire, site d'Aix-Marseille Université, partie « Produit scalaire »](https://www.i2m.univ-amu.fr/perso/jean-philippe.preaux/PDFbcpst/Beamer_Geometrie_VS.pdf) pour le cas orthogonal.

:::

**Ce que cela représente.**

- **Données.** Le dessin garde $\vec{v} = (5 \,; 0)$ et fait tourner $\vec{u}$, de longueur 5.
- **Méthode.** On lit l'ombre de $\vec{u}$ et on la multiplie par 5 : $\vec{u} \cdot \vec{v} = 5 \times \text{ombre}$.
- **Résultat.** À $\theta \approx 53{,}1°$, ombre 3 et produit $+15$ ; à 90°, $\vec{u} = (0 \,; 5)$ et produit $0$ ; à $\theta \approx 126{,}9°$, $\vec{u} = (-3 \,; 4)$ et produit $-15$.
- **Interprétation.** Le signe dit si l'angle est aigu, droit ou obtus.

![Trois positions de u (longueur 5) face à v = (5 ; 0) : angle ≈ 53,1°, ombre +3, produit +15 ; angle 90°, ombre nulle, produit 0 ; angle ≈ 126,9°, ombre −3, produit −15](img/ps-signe.svg)

## La loi d'Al-Kashi

Dans un triangle $ABC$, avec l'angle $\widehat{A}$ :

$$BC^2 = AB^2 + AC^2 - 2\,AB \times AC \cos\widehat{A}$$

- $AB$ et $AC$ : les deux côtés qui partent de $A$ ;
- $BC$ : le côté en face de l'angle $\widehat{A}$.

Par exemple, avec $AB = 5$, $AC = 8$ et $\widehat{A} = 60°$, $BC^2 = 25 + 64 - 40 = 49$, donc $BC = 7$.

::: demonstration La loi d'Al-Kashi avec le produit scalaire

**Données.** Un triangle $ABC$.

**On cherche.** À exprimer $BC$ avec $AB$, $AC$ et l'angle $\widehat{A}$.

**Raisonnement.** Démonstration directe : on écrit $\vec{BC}$ avec la relation de Chasles, puis on calcule le produit scalaire de ce vecteur par lui-même.

**Étape 1, une longueur au carré.** Un vecteur fait un angle nul avec lui-même. Son produit scalaire par lui-même est donc le carré de sa longueur : $\vec{BC} \cdot \vec{BC} = BC^2$.

**Étape 2, développer.** La relation de Chasles donne $\vec{BC} = \vec{AC} - \vec{AB}$. Avec les coordonnées, on vérifie que le produit scalaire se développe comme un produit de nombres.

:::: calcul Développer le produit scalaire
- [3] On remplace $\vec{BC}$ :

  $$BC^2 = (\vec{AC} - \vec{AB}) \cdot (\vec{AC} - \vec{AB})$$

- [4] On développe :

  $$BC^2 = AC^2 + AB^2 - 2\,\vec{AB} \cdot \vec{AC}$$

- [1] On écrit le produit scalaire avec l'angle :

  $$BC^2 = AB^2 + AC^2 - 2\,AB \times AC \cos\widehat{A}$$

::::

**Conclusion.** C'est la loi d'Al-Kashi. Si l'angle en $A$ est droit, le dernier terme est nul et on retrouve le théorème de Pythagore.

**Source.** [Ministère de l'Éducation nationale, *Programme de spécialité de mathématiques de première générale*](https://eduscol.education.gouv.fr/sites/default/files/document/spe632annexe1063168pdf-84156.pdf), qui demande cette démonstration.

:::

**Ce que cela représente.**

- **Données.** Sur le dessin, $AB = 6$, $AC = 7$ et $BC = 10$.
- **Méthode.** Pythagore donnerait $6^2 + 7^2 = 85$, mais $BC^2 = 100$ : le terme de correction vaut $-2 \times 6 \times 7 \cos\widehat{A} = 15$.
- **Résultat.** On divise par 84, et la calculatrice donne $\widehat{A} \approx 100{,}3°$ :

  $$\cos\widehat{A} = -\frac{15}{84} \approx -0{,}179$$

- **Interprétation.** Le cosinus est négatif : l'angle est obtus. C'est l'angle annoncé dans le cours sur [Pythagore](pythagore-controle-equerre.md) pour le triangle 6-7-10.

![Le triangle 6-7-10 : angle en A ≈ 100,3° ; à côté, les aires 36 + 49 = 85 et le carré de 100 ; l'écart de 15 est le terme de correction d'Al-Kashi](img/ps-alkashi.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\vec{u} \cdot \vec{v}$ | effet de $\vec{u}$ dans la direction de $\vec{v}$ | travail d'une force : $W = \vec{F} \cdot \vec{d}$ |
| $\cos\theta$ | part utile (1 = tout, 0 = rien, négatif = contre) | inclinaison d'un vérin par rapport au rail |
| $x\,x' + y\,y'$ | calcul en coordonnées | calcul direct au tableur |
| $\vec{u} \cdot \vec{v} = 0$ | vecteurs perpendiculaires | contrôler un angle droit |
| $-2\,AB \times AC\cos\widehat{A}$ | correction d'Al-Kashi | angle d'un triangle connu par ses trois côtés |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    V["Vecteurs :<br/>ajouter des flèches"] --> P["Produit scalaire :<br/>les comparer"]
    T["Trigonométrie<br/>(fil 3) : cos θ"] --> P
    P --> E["Espace : plans,<br/>vecteurs normaux"]
    P --> W["Travail W = F · d<br/>(énergie, fil 1)"]
    E --> R["Torseurs<br/>(BUT)"]
```

En seconde, avec les [repères et vecteurs](reperes-vecteurs.md), on **additionne** des flèches. En première, on les **multiplie**, et le résultat est un nombre.

Ce produit relie plusieurs fils. Le cosinus vient du [triangle rectangle](../fil-3-trigonometrie/trigonometrie-triangle.md), au fil 3. Le travail d'une force est une énergie, comme dans le fil 1.

La [géométrie dans l'espace](geometrie-espace.md) s'en sert pour écrire l'équation d'un plan. Les [torseurs](torseurs-statique.md) s'en servent pour trouver la partie d'une force qui suit un axe.

# Exemple travaillé

**Pousser un plateau de biais.** Un vérin, un cylindre qui pousse, exerce la force $\vec{F} = (400 \,; 300)$, en newtons. Le plateau glisse sur un rail horizontal et se déplace de $\vec{d} = (1{,}5 \,; 0)$, en mètres. Quel est le **travail** de la force, c'est-à-dire l'énergie qu'elle apporte, en joules (J) ?

**Étape 1, le produit scalaire en coordonnées.**

$$W = \vec{F} \cdot \vec{d} = 400 \times 1{,}5 + 300 \times 0 = 600 \text{ J}$$

**Étape 2, lire le résultat.** Seule la partie horizontale de $\vec{F}$ (400 N) travaille. La partie verticale (300 N) est perpendiculaire au déplacement : elle n'apporte aucune énergie.

**Étape 3, l'angle et la part utile.** La force mesure $\lVert\vec{F}\rVert = \sqrt{400^2 + 300^2} = 500$ N.

$$\cos\theta = \frac{600}{500 \times 1{,}5} = 0{,}8 \qquad \theta \approx 36{,}9°$$

Le vérin n'utilise que 80 % de sa poussée pour faire avancer le plateau.

![La force F = (400 ; 300) N inclinée de ≈ 36,9° sur le rail ; sa projection de 400 N le long du déplacement d = 1,5 m ; la composante de 300 N perpendiculaire au rail](img/ps-graphe-ex.svg)

**Sur le graphe.**

- **Ombre verte.** La projection de la force sur le rail, 400 N : c'est elle qui travaille.
- **Composante orange.** 300 N, perpendiculaire au rail : elle ne travaille pas.
- **Interprétation.** Le travail ne compte que la flèche verte : $W = 400 \times 1{,}5 = 600$ J.

# Pièges classiques

> **Piège classique** : oublier le cosinus.
>
> - **Copie fautive.** « La force vaut 500 N et le déplacement 1,5 m, donc $W = 500 \times 1{,}5 = 750$ J. »
> - **Diagnostic.** Ce calcul n'est juste que si la force suit exactement le déplacement.
> - **Correction.** Avec un angle dont le cosinus vaut 0,8 : $W = 500 \times 1{,}5 \times 0{,}8 = 600$ J.

> **Piège n°2** : donner un vecteur comme résultat.
>
> - **Copie fautive.** « $(3 \,; 4) \cdot (5 \,; 2) = (15 \,; 8)$. »
> - **Diagnostic.** Le produit scalaire est un nombre. Il manque l'addition.
> - **Correction.** $3 \times 5 + 4 \times 2 = 23$.

> **Piège n°3** : appliquer Pythagore à un triangle qui n'est pas rectangle.
>
> - **Copie fautive.** « $AB = 5$, $AC = 8$ et $\widehat{A} = 60°$, donc $BC^2 = 25 + 64 = 89$. »
> - **Diagnostic.** L'angle en $A$ n'est pas droit : il manque le dernier terme d'Al-Kashi.
> - **Correction.** $BC^2 = 89 - 2 \times 5 \times 8 \times 0{,}5 = 49$, donc $BC = 7$.

> **Piège n°4** : confondre les deux tests en coordonnées.
>
> - **Copie fautive.** « $2 \times 6 - 4 \times 3 = 0$, donc $(2 \,; 4)$ et $(3 \,; 6)$ sont perpendiculaires. »
> - **Diagnostic.** C'est le déterminant $x\,y' - y\,x'$, qui teste si les vecteurs ont la même direction.
> - **Correction.** Pour l'angle droit, on calcule $x\,x' + y\,y'$. Ici, $2 \times 3 + 4 \times 6 = 30$ : ils ne sont pas perpendiculaires.

> **Piège n°5** : effacer le signe moins du cosinus.
>
> - **Copie fautive.** « $\cos\widehat{A} = -0{,}5$. Un angle est positif, donc je prends 0,5 et $\widehat{A} = 60°$. »
> - **Diagnostic.** Un cosinus négatif est normal : il annonce un angle obtus.
> - **Correction.** On garde $-0{,}5$ : la calculatrice donne $\widehat{A} = 120°$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le travail d'une force sur un chariot

**Difficulté : 1/5**

Vous poussez un chariot avec la force $\vec{F} = (120 \,; -50)$, en newtons, dirigée un peu vers le bas. Le chariot avance de $\vec{d} = (4 \,; 0)$, en mètres.

1. Calculer le travail $W = \vec{F} \cdot \vec{d}$, en joules.
2. La partie verticale de la force, sa **composante verticale**, travaille-t-elle ?

**Solution**

1. **Travail.** $W = 120 \times 4 + (-50) \times 0 = 480$ J.
2. **Composante verticale.** $(0 \,; -50) \cdot (4 \,; 0) = 0$ : elle est perpendiculaire au déplacement et ne travaille pas. Elle appuie le chariot sur le sol.

::: demonstration

**Données.** $\vec{F} = (120 \,; -50)$ en N ; $\vec{d} = (4 \,; 0)$ en m.

**On cherche.** Le travail de $\vec{F}$, puis celui de sa composante verticale.

**Raisonnement.** Démonstration directe : on applique l'expression du produit scalaire en coordonnées.

**Étape 1.** Le travail est le produit scalaire de la force $(F_x \,; F_y)$ et du déplacement $(d_x \,; d_y)$ :

$$W = \vec{F} \cdot \vec{d} = F_x\,d_x + F_y\,d_y$$

On remplace :

$$W = 120 \times 4 + (-50) \times 0 = 480$$

**Étape 2.** La composante verticale est $(0 \,; -50)$. Son produit scalaire avec $\vec{d}$ vaut $0 \times 4 + (-50) \times 0 = 0$ : elle est orthogonale au déplacement.

**Conclusion.** La force fournit un travail de 480 J, dû entièrement à sa composante horizontale de 120 N.

:::

```python run
FORCE = (120, -50)      # N
MOVE = (4, 0)           # m

work = FORCE[0] * MOVE[0] + FORCE[1] * MOVE[1]
vertical_work = 0 * MOVE[0] + FORCE[1] * MOVE[1]
print(f"W = F · d = {work} J")
print(f"travail de la composante verticale : {vertical_work} J")
```

![Exercice 1 : un chariot avance de d = (4 ; 0) m sous la force F = (120 ; −50) N ; la composante horizontale (120 N) travaille, la composante verticale (−50 N) est perpendiculaire au déplacement ; W = F · d = 120 × 4 + (−50) × 0 = 480 J](img/ps-travail.svg)

**Sur le graphe.**

- **Flèche bleue.** La force pousse vers l'avant et un peu vers le bas.
- **Pointillés.** Elle se décompose en 120 N le long du déplacement (vert) et 50 N vers le bas (orange).
- **Interprétation.** Seule la partie verte fait avancer le chariot : $120 \times 4 = 480$ J.

## Exercice 2 — Angle entre deux directions, test d'orthogonalité

**Difficulté : 2/5**

1. Calculer l'angle entre $\vec{u}(1 \,; 2)$ et $\vec{v}(3 \,; 1)$.
2. Montrer que $\vec{a}(2 \,; 5)$ et $\vec{b}(5 \,; -2)$ sont perpendiculaires.

**Solution**

1. **Produit scalaire, normes, puis angle.**

   $$\vec{u} \cdot \vec{v} = 1 \times 3 + 2 \times 1 = 5$$

   $$\lVert\vec{u}\rVert = \sqrt{1 + 4} = \sqrt{5} \qquad \lVert\vec{v}\rVert = \sqrt{9 + 1} = \sqrt{10}$$

   $$\cos\theta = \frac{5}{\sqrt{5} \times \sqrt{10}} = \frac{5}{5\sqrt{2}} = \frac{\sqrt{2}}{2}$$

   C'est le cosinus de 45° : $\theta = 45°$.

2. **Orthogonalité.**

   $$\vec{a} \cdot \vec{b} = 2 \times 5 + 5 \times (-2) = 0$$

   Le produit scalaire est nul : les vecteurs sont perpendiculaires.

::: demonstration

**Données.** $\vec{u}(1 \,; 2)$, $\vec{v}(3 \,; 1)$, $\vec{a}(2 \,; 5)$, $\vec{b}(5 \,; -2)$ dans une base orthonormée.

**On cherche.** L'angle entre $\vec{u}$ et $\vec{v}$, puis si $\vec{a}$ et $\vec{b}$ sont perpendiculaires.

**Raisonnement.** Démonstration directe : le produit scalaire en coordonnées et les normes donnent le cosinus de l'angle ; un produit scalaire nul prouve l'angle droit.

:::: calcul L'angle entre les deux vecteurs
- [3] Le cosinus est le produit scalaire divisé par le produit des longueurs :

  $$\cos\theta = \frac{\vec{u} \cdot \vec{v}}{\lVert\vec{u}\rVert \, \lVert\vec{v}\rVert} = \frac{x\,x' + y\,y'}{\sqrt{x^2 + y^2}\,\sqrt{x'^2 + y'^2}}$$

- [4] On remplace par les coordonnées :

  $$\cos\theta = \frac{1 \times 3 + 2 \times 1}{\sqrt{1 + 4}\,\sqrt{9 + 1}} = \frac{5}{\sqrt{5}\,\sqrt{10}}$$

- [4] Comme $\sqrt{5} \times \sqrt{10} = \sqrt{50} = 5\sqrt{2}$, on simplifie par 5 :

  $$\cos\theta = \frac{1}{\sqrt{2}} = \frac{\sqrt{2}}{2}$$

- [1] C'est le cosinus de 45°, donc $\theta = 45°$.

::::

Pour $\vec{a}$ et $\vec{b}$, on calcule le produit scalaire :

$$\vec{a} \cdot \vec{b} = 2 \times 5 + 5 \times (-2) = 10 - 10 = 0$$

**Conclusion.** L'angle entre $\vec{u}$ et $\vec{v}$ vaut 45°. Les vecteurs $\vec{a}$ et $\vec{b}$ sont perpendiculaires, car leur produit scalaire est nul.

:::

```python run
from math import acos, degrees, sqrt


def dot(first, second):
    """Dot product from coordinates: x x' + y y'."""
    return first[0] * second[0] + first[1] * second[1]


u, v = (1, 2), (3, 1)
a, b = (2, 5), (5, -2)

dot_uv = dot(u, v)
norm_u = sqrt(dot(u, u))
norm_v = sqrt(dot(v, v))
cos_theta = dot_uv / (norm_u * norm_v)
theta_degrees = degrees(acos(cos_theta))

print(f"cos θ = {cos_theta:.3f} ; θ = {theta_degrees:.0f}°".replace(".", ","))
print(f"a · b = {dot(a, b)}")
```

![1. Les vecteurs u = (1 ; 2) et v = (3 ; 1), séparés de 45°. 2. Les vecteurs a = (2 ; 5) et b = (5 ; −2), à angle droit](img/ps-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** $\vec{u}$ fait $\approx 63{,}4°$ avec l'horizontale, $\vec{v}$ $\approx 18{,}4°$ : l'écart vaut bien 45°.
- **Panneau 2.** $\vec{b}$ est $\vec{a}$ tourné d'un quart de tour : on échange les coordonnées et on change un signe.
- **Interprétation.** Un quart de tour donne un angle droit : le produit scalaire est nul.

## Exercice 3 — Angle d'une articulation connue par trois longueurs

**Difficulté : 3/5**

Deux barres de 6 dm et 7 dm pivotent autour d'un même axe, en $A$, comme les branches d'un compas. L'écartement entre leurs extrémités libres $B$ et $C$ mesure 10 dm.

1. Calculer l'angle $\widehat{A}$ de l'articulation.
2. Quel écartement $BC$ faudrait-il pour que l'angle soit droit ?

**Solution**

1. **Al-Kashi, résolu pour l'angle.**

   $$\cos\widehat{A} = \frac{AB^2 + AC^2 - BC^2}{2\,AB \times AC} = \frac{36 + 49 - 100}{84} = -\frac{15}{84} \approx -0{,}179$$

   La calculatrice donne $\widehat{A} \approx 100{,}3°$.

   Le cosinus est négatif : l'angle est obtus. Le cours sur Pythagore l'annonçait en comparant 100 et 85.

2. **Angle droit.** Le terme de correction s'annule :

   $$BC = \sqrt{36 + 49} = \sqrt{85} \approx 9{,}22 \text{ dm}$$

::: demonstration

**Données.** $AB = 6$ dm, $AC = 7$ dm, $BC = 10$ dm.

**Raisonnement.** Démonstration directe : la formule d'Al-Kashi, résolue pour $\cos\widehat{A}$, puis son cas particulier, le théorème de Pythagore.

:::: calcul L'angle à partir des trois longueurs
- [3] On écrit la loi d'Al-Kashi dans le triangle $ABC$ :

  $$BC^2 = AB^2 + AC^2 - 2\,AB \times AC \cos\widehat{A}$$

- [4] On isole le terme qui contient le cosinus :

  $$2\,AB \times AC \cos\widehat{A} = AB^2 + AC^2 - BC^2$$

- [4] On divise par $2\,AB \times AC$ :

  $$\cos\widehat{A} = \frac{AB^2 + AC^2 - BC^2}{2\,AB \times AC}$$

- [1] On remplace par les longueurs :

  $$\cos\widehat{A} = \frac{36 + 49 - 100}{2 \times 6 \times 7} = -\frac{15}{84} \approx -0{,}179$$

::::

Pour un angle droit, le cosinus est nul et la formule devient celle de Pythagore. On remplace :

$$BC = \sqrt{36 + 49} = \sqrt{85} \approx 9{,}22$$

**Conclusion.** $\cos\widehat{A} \approx -0{,}179$, soit $\widehat{A} \approx 100{,}3°$ (angle obtus) ; l'angle serait droit pour $BC \approx 9{,}22$ dm.

:::

```python run
from math import acos, degrees, sqrt

side_ab, side_ac, side_bc = 6, 7, 10  # dm

cos_a = (side_ab**2 + side_ac**2 - side_bc**2) / (2 * side_ab * side_ac)
angle_a = degrees(acos(cos_a))
right_angle_bc = sqrt(side_ab**2 + side_ac**2)

print(f"cos A = {cos_a:.3f} ; A = {angle_a:.1f}°".replace(".", ","))
print(f"BC pour 90° : {right_angle_bc:.2f} dm".replace(".", ","))
```

![L'écartement BC en fonction de l'angle A de l'articulation, de 0° à 180° : BC = √(85 − 84 cos A) ; à 90°, BC ≈ 9,22 dm ; BC = 10 dm correspond à A ≈ 100,3°](img/ps-graphe-ex2.svg)

**Sur le graphe.**

- **Courbe.** Elle part de $BC = 1$ dm (barres repliées, $7 - 6$) et monte jusqu'à $BC = 13$ dm (barres alignées, $6 + 7$).
- **Lectures.** À 90°, $BC \approx 9{,}22$ dm ; la lecture 10 dm correspond à $\widehat{A} \approx 100{,}3°$.
- **Interprétation.** Plus l'articulation s'ouvre, plus l'écartement grandit.

## Exercice 4 — La portée d'un bras articulé

**Difficulté : 3/5**

Un robot attrape des pièces avec un bras en deux parties. Le bras va de l'épaule $O$ au coude $A$, avec $OA = 50$ cm. L'avant-bras va du coude à la pince $B$, avec $AB = 40$ cm.

1. Le coude est ouvert à $\widehat{OAB} = 120°$. Calculer la distance $OB$ entre l'épaule et la pince.
2. Quel angle de coude faut-il pour atteindre une cible à 85 cm de l'épaule ?

**Solution**

1. **Al-Kashi.** $OB^2 = 50^2 + 40^2 - 2 \times 50 \times 40 \cos 120° = 4\,100 + 2\,000 = 6\,100$, donc $OB \approx 78{,}1$ cm.
2. **Angle pour 85 cm.** $85^2 = 4\,100 - 4\,000 \cos\widehat{A}$ donne $\cos\widehat{A} = -0{,}781\,25$, soit $\widehat{A} \approx 141{,}4°$.

::: demonstration

**Données.** $OA = 50$ cm, $AB = 40$ cm ; angle du coude $\widehat{A} = 120°$ ; cible à $OB = 85$ cm.

**On cherche.** $OB$ pour un coude à 120°, puis l'angle du coude pour $OB = 85$ cm.

**Raisonnement.** Démonstration directe : on applique la loi d'Al-Kashi dans le triangle $OAB$, d'abord pour une longueur, puis pour un angle.

**Étape 1, les formules.** La loi d'Al-Kashi donne la longueur, puis le cosinus :

:::: calcul Isoler le cosinus
- [3] Dans le triangle $OAB$ :

  $$OB^2 = OA^2 + AB^2 - 2\,OA \times AB \cos\widehat{A}$$

- [4] On passe le terme du cosinus à gauche et $OB^2$ à droite :

  $$2\,OA \times AB \cos\widehat{A} = OA^2 + AB^2 - OB^2$$

- [1] On divise par $2\,OA \times AB$ :

  $$\cos\widehat{A} = \frac{OA^2 + AB^2 - OB^2}{2\,OA \times AB}$$

::::

**Étape 2, la distance.** Le cosinus de 120° vaut $-0{,}5$ :

$$OB^2 = 50^2 + 40^2 - 2 \times 50 \times 40 \times (-0{,}5) = 4\,100 + 2\,000 = 6\,100$$

On en déduit $OB = \sqrt{6\,100} \approx 78{,}1$ cm.

**Étape 3, l'angle.** Pour une cible à 85 cm :

$$\cos\widehat{A} = \frac{50^2 + 40^2 - 85^2}{2 \times 50 \times 40} = \frac{4\,100 - 7\,225}{4\,000} = -0{,}781\,25$$

La calculatrice donne $\widehat{A} \approx 141{,}4°$. Le bras peut atteindre la cible, car 85 cm est plus petit que $50 + 40 = 90$ cm.

**Conclusion.** Avec un coude à 120°, la pince est à environ 78,1 cm de l'épaule. Pour atteindre 85 cm, il faut ouvrir le coude à environ 141,4°.

:::

```python run
from math import cos, acos, radians, degrees, sqrt

ARM = 50.0           # cm, OA
FOREARM = 40.0       # cm, AB
ELBOW = 120.0        # degrees
TARGET = 85.0        # cm

squares = ARM ** 2 + FOREARM ** 2
double = 2 * ARM * FOREARM
reach = sqrt(squares - double * cos(radians(ELBOW)))
print(f"OB = {reach:.1f} cm".replace(".", ","))
cosine = (squares - TARGET ** 2) / double
print(f"cos A = {cosine:.5f}".replace(".", ","))
print(f"A = {degrees(acos(cosine)):.1f}°".replace(".", ","))
```

![Exercice 4 : bras à deux segments, épaule O, bras OA = 50 cm, avant-bras AB = 40 cm ; coude à 120° : OB = √6 100 ≈ 78,1 cm ; pour atteindre une cible à 85 cm, le coude s'ouvre à ≈ 141,4° ; portée maximale 90 cm (cercle gris)](img/ps-bras-robot.svg)

**Sur le graphe.**

- **Segments bleus.** Le bras et l'avant-bras forment un angle de 120° au coude $A$.
- **Tirets violets.** La distance $OB \approx 78{,}1$ cm est le troisième côté du triangle.
- **Arc gris.** Bras tendu, la portée maximale vaut $50 + 40 = 90$ cm.
- **Interprétation.** Plus le coude s'ouvre, plus la pince s'éloigne : 141,4° pour 85 cm.

## Exercice 5 — La distance d'un trou à une arête inclinée

**Difficulté : 4/5**

Le bord d'une pièce, son **arête**, est une droite. Elle passe par l'origine $O$ et suit le vecteur $\vec{e} = (0{,}6 \,; 0{,}8)$. Un trou est centré en $P(50 \,; 20)$, en mm. Le plan impose au moins 25 mm entre le centre du trou et l'arête.

1. Vérifier que $\vec{e}$ est **unitaire**, c'est-à-dire de longueur 1. Calculer $\vec{OP} \cdot \vec{e}$ : que représente ce nombre ?
2. En déduire le point $H$, projeté orthogonal de $P$ sur l'arête.
3. Calculer la distance $PH$ de deux façons : par le théorème de Pythagore, puis avec le vecteur $\vec{n} = (0{,}8 \,; -0{,}6)$.
4. Le trou respecte-t-il le plan ?

**Solution**

1. **Projection.** $\lVert\vec{e}\rVert = \sqrt{0{,}36 + 0{,}64} = 1$. Alors $\vec{OP} \cdot \vec{e} = 50 \times 0{,}6 + 20 \times 0{,}8 = 46$ : c'est la longueur $OH$ de l'ombre de $\vec{OP}$ sur l'arête.
2. **Pied.** $\vec{OH} = 46\,\vec{e} = (27{,}6 \,; 36{,}8)$, donc $H(27{,}6 \,; 36{,}8)$.
3. **Distance.** $PH^2 = OP^2 - OH^2 = 2\,900 - 2\,116 = 784$, donc $PH = 28$ mm. Avec $\vec{n}$, unitaire et orthogonal à $\vec{e}$ : $\vec{OP} \cdot \vec{n} = 40 - 12 = 28$.
4. **Plan respecté.** $28 \geq 25$ : il reste 3 mm de marge.

::: demonstration

**Données.** Arête passant par $O$, de vecteur unitaire $\vec{e} = (0{,}6 \,; 0{,}8)$ ; $P(50 \,; 20)$ ; $\vec{n} = (0{,}8 \,; -0{,}6)$ ; distance minimale 25 mm.

**On cherche.** La projection de $\vec{OP}$ sur l'arête, le pied $H$, la distance $PH$, et la conformité au plan.

**Raisonnement.** Démonstration directe : produit scalaire avec un vecteur unitaire, puis théorème de Pythagore dans le triangle $OHP$, rectangle en $H$ ; le calcul avec $\vec{n}$ sert de contrôle.

**Étape 1, la projection.** La longueur de $\vec{e}$ vaut 1, donc le produit scalaire est la longueur de l'ombre de $\vec{OP}$ sur la droite. Le théorème de Pythagore dans $OHP$ donne la distance :

$$OH = \vec{OP} \cdot \vec{e} \qquad PH^2 = OP^2 - OH^2$$

On remplace dans la première égalité :

$$\vec{OP} \cdot \vec{e} = 50 \times 0{,}6 + 20 \times 0{,}8 = 30 + 16 = 46$$

**Étape 2, le pied.** On reporte cette longueur sur l'arête : $\vec{OH} = 46\,\vec{e} = (46 \times 0{,}6 \,;\, 46 \times 0{,}8) = (27{,}6 \,;\, 36{,}8)$.

**Étape 3, la distance.** On calcule $OP^2 = 50^2 + 20^2 = 2\,900$, puis on remplace dans la seconde égalité :

$$PH^2 = 2\,900 - 46^2 = 2\,900 - 2\,116 = 784$$

Donc $PH = \sqrt{784} = 28$. Contrôle : $\vec{n} \cdot \vec{e} = 0{,}48 - 0{,}48 = 0$ et $\lVert\vec{n}\rVert = 1$, donc $\vec{OP} \cdot \vec{n}$ mesure l'écart à l'arête : $50 \times 0{,}8 + 20 \times (-0{,}6) = 28$.

**Étape 4, le plan.** $28 \geq 25$ : la distance demandée est respectée, avec 3 mm de marge.

**Conclusion.** Le projeté de $P$ sur l'arête est $H(27{,}6 \,; 36{,}8)$, la distance du trou à l'arête vaut 28 mm, et le plan est respecté.

:::

```python run
from math import hypot, sqrt

DIRECTION = (0.6, 0.8)     # unit vector of the edge
NORMAL = (0.8, -0.6)       # unit vector orthogonal to the edge
HOLE = (50.0, 20.0)        # mm, point P
MIN_GAP = 25.0             # mm, required by the drawing


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


projection = dot(HOLE, DIRECTION)
foot = (projection * DIRECTION[0], projection * DIRECTION[1])
gap = sqrt(dot(HOLE, HOLE) - projection ** 2)
print(f"‖e‖ = {hypot(*DIRECTION):g} ; OP · e = {projection:g}")
print(f"H = ({foot[0]:.1f} ; {foot[1]:.1f})".replace(".", ","))
print(f"PH = {gap:g} mm ; contrôle OP · n = {dot(HOLE, NORMAL):g} mm")
print("plan respecté" if gap >= MIN_GAP else "plan non respecté")
```

![Exercice 5 : arête de la pièce, droite passant par O de vecteur unitaire e = (0,6 ; 0,8) ; centre du trou P(50 ; 20) ; projection OH = OP · e = 46 mm, pied H(27,6 ; 36,8) ; distance PH = √(2 900 − 46²) = 28 mm, égale à OP · n avec n = (0,8 ; −0,6)](img/ps-distance-droite.svg)

**Sur le graphe.**

- **Flèche violette.** $\vec{OP}$ va de l'origine au centre du trou.
- **Point vert.** $H$ est l'ombre de $P$ sur l'arête, à 46 mm de $O$.
- **Tirets orange.** $[PH]$ est perpendiculaire à l'arête : c'est la plus courte distance, 28 mm.
- **Interprétation.** Un produit scalaire avec un vecteur unitaire mesure une longueur le long de ce vecteur.

## Exercice 6 — Les forces d'une fraise sur une pièce

**Difficulté : 4/5**

Une fraise est un outil tournant qui coupe le métal. Elle avance ici selon la direction $\vec{e} = (0{,}8 \,; 0{,}6)$, un vecteur de longueur 1, incliné d'environ 36,9°. En coupant, elle pousse la pièce avec la force $\vec{F} = (300 \,; -100)$, en newtons.

La pièce est tenue par des brides, qui la serrent sur la table.

![Une pièce bridée, la fraise qui avance selon la direction e inclinée de ≈ 36,9°, et l'effort de coupe F sur la pièce](img/ps-usinage.svg)

1. Calculer la partie de $\vec{F}$ qui suit la direction de l'avance.
2. Calculer la partie perpendiculaire à l'avance. Que fait-elle ?
3. Le moteur qui fait avancer la fraise doit vaincre la partie du 1, plus 120 N de frottements, à la vitesse de 0,2 m/s. Quelle puissance fournit-il ? Il est donné pour 80 W : suffit-il ?
4. Les brides doivent retenir le double de la force du 2, par sécurité. Quelle force faut-il prévoir ?

**Solution**

1. **Projection sur l'avance.** Comme $\lVert\vec{e}\rVert = 1$, la composante est directement le produit scalaire :

   $$F_a = \vec{F} \cdot \vec{e} = 300 \times 0{,}8 + (-100) \times 0{,}6 = 240 - 60 = 180 \text{ N}$$

2. **Composante perpendiculaire (Pythagore).**

   $$\lVert\vec{F}\rVert = \sqrt{300^2 + 100^2} = \sqrt{100\,000} \approx 316{,}2 \text{ N}$$

   $$F_p = \sqrt{100\,000 - 180^2} = \sqrt{67\,600} = 260 \text{ N}$$

   C'est l'**effort d'écartement**. Il est perpendiculaire au mouvement, donc il ne demande aucune puissance. Mais il pousse la pièce hors de ses brides.

3. **Puissance.** On multiplie la force dans la direction du mouvement par la vitesse :

   $$P = (180 + 120) \times 0{,}2 = 60 \text{ W}$$

   60 W est plus petit que 80 W : le moteur suffit.

4. **Brides.** Il faut prévoir $2 \times 260 = 520$ N.

::: demonstration

**Données.** $\vec{F} = (300 \,; -100)$ N ; $\vec{e} = (0{,}8 \,; 0{,}6)$, de norme 1 ; frottements 120 N ; vitesse 0,2 m/s ; moteur de 80 W ; sécurité 2.

**On cherche.** Les deux parties de la force, la puissance du moteur et la force des brides.

**Raisonnement.** Démonstration directe : le produit scalaire avec un vecteur unitaire donne la partie qui suit l'avance, puis Pythagore donne la partie perpendiculaire.

On note $F_a$ la partie qui suit l'avance et $F_p$ la partie perpendiculaire. La longueur de $\vec{e}$ vaut 1, et la force est l'hypoténuse d'un triangle rectangle :

$$F_a = \vec{F} \cdot \vec{e} \qquad F_p^2 = \lVert\vec{F}\rVert^2 - F_a^2$$

On remplace dans la première égalité :

$$F_a = 300 \times 0{,}8 + (-100) \times 0{,}6 = 180$$

On calcule le carré de la norme de l'effort :

$$\lVert\vec{F}\rVert^2 = 300^2 + 100^2 = 100\,000$$

On remplace dans la seconde égalité :

$$F_p = \sqrt{100\,000 - 180^2} = \sqrt{67\,600} = 260$$

La puissance est la force dans la direction du mouvement fois la vitesse :

$$P = (180 + 120) \times 0{,}2 = 60$$

Les brides doivent retenir le double de $F_p$, soit $2 \times 260 = 520$ N.

**Conclusion.** La force se partage en 180 N dans le sens de l'avance et 260 N sur le côté. Le moteur fournit 60 W, moins que ses 80 W. Les brides doivent retenir 520 N.

:::

```python run
from math import sqrt

force = (300, -100)  # N
feed_direction = (0.8, 0.6)  # unit vector
FRICTION = 120  # N
FEED_SPEED = 0.2  # m/s
SAFETY_FACTOR = 2

feed_force = force[0] * feed_direction[0] + force[1] * feed_direction[1]
force_norm_squared = force[0]**2 + force[1]**2
side_force = sqrt(force_norm_squared - feed_force**2)
feed_power = (feed_force + FRICTION) * FEED_SPEED
clamping_force = SAFETY_FACTOR * side_force

print(f"dans le sens de l'avance : {feed_force:.0f} N")
print(f"sur le côté : {side_force:.0f} N")
print(f"puissance : {feed_power:.0f} W ; brides : {clamping_force:.0f} N")
```

![L'effort F = (300 ; −100) N décomposé selon la direction d'avance e : composante d'avance 180 N, composante d'écartement 260 N, à angle droit](img/ps-graphe-ex3.svg)

**Sur le graphe.**

- **Rectangle.** La force (bleu) en est la diagonale. Ses côtés sont la partie qui suit l'avance (verte, 180 N) et l'effort d'écartement (orange, 260 N).
- **Pythagore.** $180^2 + 260^2 = 100\,000 = \lVert\vec{F}\rVert^2$.
- **Interprétation.** L'effort d'écartement est le plus grand des deux : c'est lui qui fixe la force des brides.

**Décision : le moteur de 80 W convient. On choisit des brides capables de retenir 520 N, car la pièce est surtout poussée sur le côté.**

## Exercice 7 — Une buse de lubrification passe devant un capteur (exercice pivot : automatisme)

**Difficulté : 5/5**

Une buse est un petit tube qui dépose de la graisse. Celle-ci glisse sur un rail droit. Sa position à l'instant $t$, en secondes, est $M(t) = (10 + 40t \,;\, 5 + 30t)$ en cm, pour $0 \leq t \leq 2$.

Un capteur fixe en $C(60 \,; 10)$ détecte la buse quand elle est à 30 cm ou moins. L'automate, l'ordinateur qui pilote la machine, doit la voir pendant au moins 0,5 s pour valider le graissage.

![Exercice 7, la buse de lubrification (schéma) : rail rectiligne de M(0) = (10 ; 5) à M(2) = (90 ; 65) en cm, parcouru à la vitesse u = (40 ; 30) cm/s ; capteur fixe en C(60 ; 10), qui détecte la buse à moins de 30 cm (disque vert)](img/ps-buse.svg)

**Rappel.** Un [polynôme du second degré](../fil-1-linearite/polynomes-second-degre.md) $f(t) = at^2 + bt + c$ avec $a > 0$ atteint son minimum en $t = -b/(2a)$. L'inéquation $f(t) \leq k$ se résout avec le discriminant de $f(t) - k$ : entre les racines, la parabole est sous la droite.

1. Calculer $\vec{CM}(t)$, puis montrer que $f(t) = CM^2 = 2\,500t^2 - 4\,300t + 2\,525$.
2. À quel instant la buse est-elle au plus près du capteur ? À quelle distance ?
3. Vérifier avec le produit scalaire qu'à cet instant, $\vec{CM}$ est perpendiculaire au rail, de vecteur $\vec{u} = (40 \,; 30)$.
4. Pendant combien de temps le capteur voit-il la buse ? Le graissage est-il validé ?

**Solution**

1. **Distance au carré.** $\vec{CM}(t) = (40t - 50 \,;\, 30t - 5)$. On développe : $(40t - 50)^2 + (30t - 5)^2 = 2\,500t^2 - 4\,300t + 2\,525$.
2. **Plus près.** Le minimum est en $t = 4\,300 / 5\,000 = 0{,}86$ s, où $f = 676$ : la buse passe à $\sqrt{676} = 26$ cm du capteur.
3. **Perpendicularité.** $\vec{CM}(0{,}86) = (-15{,}6 \,; 20{,}8)$ et $\vec{CM} \cdot \vec{u} = -624 + 624 = 0$ : le point le plus proche est le pied de la perpendiculaire.
4. **Durée.** $f(t) \leq 900$ entre $t \approx 0{,}56$ s et $t \approx 1{,}16$ s, soit environ 0,60 s. C'est plus que 0,5 s : le graissage est validé, avec 0,1 s de marge.

::: demonstration

**Données.** $M(t) = (10 + 40t \,;\, 5 + 30t)$ en cm, $0 \leq t \leq 2$ ; $C(60 \,; 10)$ ; portée 30 cm ; présence minimale 0,5 s.

**On cherche.** L'expression de $CM^2$, l'instant et la distance du plus proche passage, la perpendicularité, puis la durée de détection.

**Raisonnement.** Démonstration directe : coordonnées de vecteur et norme, minimum d'un polynôme du second degré, produit scalaire nul, puis résolution d'une inéquation du second degré par le discriminant.

**Étape 1, la distance au carré.**

:::: calcul Développer CM²
- [3] Arrivée moins départ : $\vec{CM}(t) = (10 + 40t - 60 \,;\, 5 + 30t - 10) = (40t - 50 \,;\, 30t - 5)$.
- [4] On développe chaque carré : $(40t - 50)^2 = 1\,600t^2 - 4\,000t + 2\,500$ et $(30t - 5)^2 = 900t^2 - 300t + 25$.
- [1] On additionne :

  $$f(t) = CM^2 = 2\,500t^2 - 4\,300t + 2\,525$$

::::

**Étape 2, le minimum.** Le coefficient de $t^2$ est positif : $f$ est minimale au sommet de la parabole. On remplace dans la formule du rappel :

$$t_0 = \frac{4\,300}{2 \times 2\,500} = 0{,}86$$

On calcule $f(0{,}86) = 2\,500 \times 0{,}739\,6 - 4\,300 \times 0{,}86 + 2\,525 = 676$, d'où $CM = \sqrt{676} = 26$ cm.

**Étape 3, la perpendicularité.** En $t_0 = 0{,}86$, $\vec{CM} = (34{,}4 - 50 \,;\, 25{,}8 - 5) = (-15{,}6 \,;\, 20{,}8)$. On calcule le produit scalaire avec $\vec{u}$ :

$$\vec{CM} \cdot \vec{u} = -15{,}6 \times 40 + 20{,}8 \times 30 = -624 + 624 = 0$$

Le segment $[CM]$ est alors perpendiculaire au rail.

**Étape 4, la durée.**

:::: calcul Résoudre CM² ≤ 30²
- [3] La buse est détectée quand $f(t) \leq 900$, c'est-à-dire $2\,500t^2 - 4\,300t + 1\,625 \leq 0$.
- [4] Le discriminant vaut $4\,300^2 - 4 \times 2\,500 \times 1\,625 = 18\,490\,000 - 16\,250\,000 = 2\,240\,000$, de racine carrée environ 1 496,7.
- [4] Les racines valent $(4\,300 \pm 1\,496{,}7) / 5\,000$, soit environ 0,560 6 et 1,159 3.
- [1] Le trinôme est négatif entre ses racines ; la durée de détection vaut :

  $$1{,}159\,3 - 0{,}560\,6 \approx 0{,}60 \text{ s}$$

::::

**Conclusion.** La buse passe au plus près du capteur à $t = 0{,}86$ s, à 26 cm, perpendiculairement au rail. Elle reste détectée environ 0,60 s, plus que les 0,5 s exigées : le graissage est validé.

:::

```python run
from math import sqrt

START = (10.0, 5.0)     # cm, M(0)
SPEED = (40.0, 30.0)    # cm/s, u
SENSOR = (60.0, 10.0)   # cm, C
RANGE = 30.0            # cm
MIN_TIME = 0.5          # s, required presence


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


offset = (START[0] - SENSOR[0], START[1] - SENSOR[1])        # CM(0)
a = SPEED[0] ** 2 + SPEED[1] ** 2
b = 2 * (offset[0] * SPEED[0] + offset[1] * SPEED[1])
c = offset[0] ** 2 + offset[1] ** 2
print(f"f(t) = {a:g} t² + ({b:g}) t + {c:g}")
t0 = -b / (2 * a)
closest = (offset[0] + SPEED[0] * t0, offset[1] + SPEED[1] * t0)
print(f"t0 = {fr(t0)} s ; CM = {fr(sqrt(a * t0 ** 2 + b * t0 + c), 1)} cm")
print(f"CM · u = {fr(closest[0] * SPEED[0] + closest[1] * SPEED[1] + 0.0, 1)}")
delta = b ** 2 - 4 * a * (c - RANGE ** 2)
t1, t2 = (-b - sqrt(delta)) / (2 * a), (-b + sqrt(delta)) / (2 * a)
duration = t2 - t1
print(f"détection de {fr(t1, 3)} s à {fr(t2, 3)} s : {fr(duration)} s")
print("graissage validé" if duration >= MIN_TIME else "graissage non validé")
```

![Exercice 7, résultats : f(t) = CM² = 2 500 t² − 4 300 t + 2 525 (cm²) pour t de 0 à 2 s ; minimum 676 en t = 0,86 s, soit CM = 26 cm ; la courbe passe sous 900 (portée 30 cm) entre t ≈ 0,56 s et t ≈ 1,16 s, pendant ≈ 0,60 s](img/ps-buse-graphe.svg)

**Sur le graphe.**

- **Parabole bleue.** $CM^2$ descend tant que la buse s'approche, puis remonte.
- **Point violet.** Le sommet, en $t = 0{,}86$ s, vaut 676 : la buse passe à 26 cm.
- **Bande verte.** Sous la droite $CM^2 = 900$, la buse est dans la portée, de 0,56 s à 1,16 s.
- **Interprétation.** La durée de détection est l'écart entre les racines : 0,60 s, juste au-dessus des 0,5 s exigées.

**Décision : on garde le capteur en C(60 ; 10), qui voit la buse pendant 0,60 s. La marge n'est que de 0,1 s : si on accélère la buse de 20 % ou plus, il faudra rapprocher le capteur du rail.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Calculez le produit scalaire de $(2 \,; -3)$ et $(5 \,; 4)$. L'angle entre ces vecteurs est-il aigu, droit ou obtus ?
2. Une force de 100 N tire une luge sur 20 m. Elle fait un angle de 60° avec le sol horizontal. Quel est son travail ?
3. Les vecteurs $(6 \,; 4)$ et $(-2 \,; 3)$ sont-ils perpendiculaires ?
4. Un triangle $ABC$ a pour côtés $\boldsymbol{AB = 3}$ et $\boldsymbol{AC = 5}$, avec un angle de 120° en $A$. Calculez $BC$.
5. Cette question vient du cours sur les repères et les vecteurs. Les points $A(1 \,; 1)$, $B(3 \,; 4)$ et $C(7 \,; 10)$ sont-ils alignés ?

**Solution**

1. **−2, donc l'angle est obtus.** 2 fois 5 font 10, −3 fois 4 font −12, et la somme vaut −2. À revoir : [Le signe du produit scalaire](#le-signe-du-produit-scalaire).
2. **1 000 J.** Le cosinus de 60° vaut 0,5 : 100 fois 20 fois 0,5 donne 1 000. À revoir : [Avec l'angle, avec les coordonnées](#avec-l-angle-avec-les-coordonnees).
3. **Oui.** 6 fois −2 font −12, et 4 fois 3 font 12 : la somme est nulle. À revoir : [Perpendiculaires : produit nul](#perpendiculaires-produit-nul).
4. **7.** Le cosinus de 120° vaut −0,5 : 9 plus 25 plus 15 font 49, qui est le carré de 7. À revoir : [La loi d'Al-Kashi](#la-loi-d-al-kashi).
5. **Oui.** Les vecteurs sont (2 ; 3) et (6 ; 9) : le second est le triple du premier. À revoir : [Repères et vecteurs](reperes-vecteurs.md).

## L'essentiel

- Le produit scalaire est un nombre, l'effet de $\vec{u}$ dans la direction de $\vec{v}$ :
  - $\boldsymbol{\vec{u} \cdot \vec{v} = \lVert\vec{u}\rVert\,\lVert\vec{v}\rVert\cos\theta}$
  - $\boldsymbol{\vec{u} \cdot \vec{v} = x\,x' + y\,y'}$
- Angle entre deux vecteurs :
  - $\boldsymbol{\cos\theta = \dfrac{\vec{u} \cdot \vec{v}}{\lVert\vec{u}\rVert\,\lVert\vec{v}\rVert}}$
- Vecteurs perpendiculaires :
  - $\boldsymbol{\vec{u} \cdot \vec{v} = 0}$
- Al-Kashi, Pythagore pour tous les triangles :
  - $\boldsymbol{BC^2 = AB^2 + AC^2 - 2\,AB \times AC\cos\widehat{A}}$
- Travail d'une force, en joules, nul si elle est perpendiculaire au déplacement :
  - $\boldsymbol{W = \vec{F} \cdot \vec{d}}$
- À quoi cela sert : trouver un angle, vérifier un angle droit, calculer la partie utile d'une force.
- Image mentale : l'ombre d'une flèche sur une autre.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer un produit scalaire | $x\,x' + y\,y'$ | Exercice 1 |
| Trouver l'angle entre deux vecteurs | $\cos\theta = \frac{\vec{u} \cdot \vec{v}}{\lVert\vec{u}\rVert\lVert\vec{v}\rVert}$ | Exercice 2 |
| Tester une perpendicularité | $\vec{u} \cdot \vec{v} = 0$ | Exercices 2 et 7 |
| Trouver un angle à partir de trois longueurs | Al-Kashi | Exercices 3 et 4 |
| Calculer la distance d'un point à une droite | projection sur un vecteur unitaire, puis Pythagore | Exercice 5 |
| Calculer un travail | $W = \vec{F} \cdot \vec{d}$ | Exercice 1 |
| Séparer effort utile et effort d'écartement | projection sur $\vec{e}$, puis Pythagore | Exercice 6 |
| Trouver le passage au plus près | minimum de $CM^2$, polynôme du second degré | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Jean-Philippe Préaux, *Géométrie du plan et de l'espace*, cours de classe préparatoire, site d'Aix-Marseille Université](https://www.i2m.univ-amu.fr/perso/jean-philippe.preaux/PDFbcpst/Beamer_Geometrie_VS.pdf) : les deux expressions du produit scalaire et les vecteurs orthogonaux.
- [Ministère de l'Éducation nationale, *Programme de spécialité de mathématiques de première générale*](https://eduscol.education.gouv.fr/sites/default/files/document/spe632annexe1063168pdf-84156.pdf) : démonstration de la loi d'Al-Kashi avec le produit scalaire.

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Produit scalaire et longueurs : AB·AC = ½(AB² + AC² − BC²)](https://youtu.be/GHPvfaHnysg)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Produit scalaire dans un repère orthonormé](https://youtu.be/aOLRbG0IibY)
- [YouTube — produit scalaire, première](https://www.youtube.com/results?search_query=produit+scalaire+premi%C3%A8re+cours)
- [YouTube — loi d'Al-Kashi](https://www.youtube.com/results?search_query=th%C3%A9or%C3%A8me+al+kashi+cours)
- [YouTube — travail d'une force et produit scalaire](https://www.youtube.com/results?search_query=travail+d%27une+force+produit+scalaire)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
