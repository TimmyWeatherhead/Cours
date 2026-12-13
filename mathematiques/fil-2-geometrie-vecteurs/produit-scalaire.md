---
titre: Produit scalaire : projeter, mesurer un angle, tester l'orthogonalité
niveau: intermediaire
classe: Première
filiere: [lycée]
tags: [premiere, produit scalaire, projection, orthogonalité, Al-Kashi, travail, effort]
ordre: 4
resume: Le produit scalaire mesure combien d'un vecteur agit dans la direction d'un autre. Il donne la composante utile d'un effort, le travail d'une force, l'angle entre deux directions, le test de perpendicularité, et la loi d'Al-Kashi qui généralise Pythagore.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Vient de** : [repères et vecteurs](reperes-vecteurs.md) · [Pythagore](pythagore-controle-equerre.md) · [trigonométrie du triangle rectangle](../fil-3-trigonometrie/trigonometrie-triangle.md) (fil 3) · **Sert à** : [géométrie dans l'espace](geometrie-espace.md) (plans, vecteurs normaux), [matrices et rotations](matrices-rotations.md), [torseurs et statique](torseurs-statique.md)

> **Programme officiel** · Programme de spécialité mathématiques de première générale (BO n° 14 du 2 avril 2026) · géométrie : produit scalaire (définition par le projeté orthogonal, expression avec le cosinus, expression dans une base orthonormée), orthogonalité, formule d'Al-Kashi, applications au calcul d'angles et de longueurs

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
Si $\vec{u}$ et $\vec{v}$ sont perpendiculaires, l'ombre est nulle : $\vec{u} \cdot \vec{v} = 0$. Réciproquement, un produit scalaire nul (entre vecteurs non nuls) prouve un angle droit. C'est le test d'orthogonalité le plus rapide qui soit : deux multiplications et une addition.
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

La **loi d'Al-Kashi**, vue en Première, donne cet écart pour tous les triangles à partir des longueurs $AB$, $AC$ et de l'angle en $A$ ; il est positif ici car l'angle en $A$ est obtus. Quand l'angle est droit, l'écart est nul : on retrouve [Pythagore](pythagore-controle-equerre.md).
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

> **À retenir** : le produit scalaire est un **nombre** qui mesure l'effet de $\vec{u}$ dans la direction de $\vec{v}$. Perpendiculaire, effet nul : $\vec{u} \cdot \vec{v} = 0$.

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

**Ce que cela représente.**

- **Données.** Sur le dessin, $\vec{u} = (3 \,; 4)$ et $\vec{v} = (5 \,; 0)$.
- **Méthode.** L'ombre (le projeté orthogonal) de $\vec{u}$ sur $\vec{v}$ mesure 3 : $\vec{u} \cdot \vec{v} = 3 \times 5 = 15$. En coordonnées : $3 \times 5 + 4 \times 0 = 15$.
- **Résultat.** On divise par le produit des normes, et la calculatrice donne $\theta \approx 53{,}1°$ :

  $$\cos\theta = \frac{15}{5 \times 5} = 0{,}6$$

- **Interprétation.** Les deux calculs donnent le même nombre : c'est ce qui permet de trouver l'angle.

![Le vecteur u = (3 ; 4) et le vecteur v = (5 ; 0) ; l'ombre de u sur v mesure 3 ; l'angle entre eux vaut ≈ 53,1° ; u · v = 3 × 5 = 15](img/ps-projection.svg)

## Le signe du produit scalaire

$$\vec{u} \perp \vec{v} \iff \vec{u} \cdot \vec{v} = 0$$

**Ce que cela représente.**

- **Données.** Le dessin garde $\vec{v} = (5 \,; 0)$ et fait tourner $\vec{u}$, de longueur 5.
- **Méthode.** On lit l'ombre de $\vec{u}$ et on la multiplie par 5 : $\vec{u} \cdot \vec{v} = 5 \times \text{ombre}$.
- **Résultat.** À $\theta \approx 53{,}1°$, ombre 3 et produit $+15$ ; à 90°, $\vec{u} = (0 \,; 5)$ et produit $0$ ; à $\theta \approx 126{,}9°$, $\vec{u} = (-3 \,; 4)$ et produit $-15$.
- **Interprétation.** Le signe dit si l'angle est aigu, droit ou obtus.

![Trois positions de u (longueur 5) face à v = (5 ; 0) : angle ≈ 53,1°, ombre +3, produit +15 ; angle 90°, ombre nulle, produit 0 ; angle ≈ 126,9°, ombre −3, produit −15](img/ps-signe.svg)

## La loi d'Al-Kashi

Dans un triangle $ABC$, avec l'angle $\widehat{A}$ :

$$BC^2 = AB^2 + AC^2 - 2\,AB \times AC \cos\widehat{A}$$

**Ce que cela représente.**

- **Données.** Sur le dessin, $AB = 6$, $AC = 7$ et $BC = 10$.
- **Méthode.** Pythagore donnerait $6^2 + 7^2 = 85$, mais $BC^2 = 100$ : le terme de correction vaut $-2 \times 6 \times 7 \cos\widehat{A} = 15$.
- **Résultat.** On divise par 84, et la calculatrice donne $\widehat{A} \approx 100{,}3°$ :

  $$\cos\widehat{A} = -\frac{15}{84} \approx -0{,}179$$

- **Interprétation.** Le cosinus est négatif : l'angle est obtus. C'est l'angle annoncé dans le chapitre [Pythagore](pythagore-controle-equerre.md) pour le triangle 6-7-10.

![Le triangle 6-7-10 : angle en A ≈ 100,3° ; à côté, les aires 36 + 49 = 85 et le carré de 100 ; l'écart de 15 est le terme de correction d'Al-Kashi](img/ps-alkashi.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\vec{u} \cdot \vec{v}$ | effet de $\vec{u}$ dans la direction de $\vec{v}$ | travail d'une force : $W = \vec{F} \cdot \vec{d}$ |
| $\cos\theta$ | facteur d'utilité (1 = tout, 0 = rien, négatif = contre) | inclinaison d'un vérin par rapport au rail |
| $x\,x' + y\,y'$ | calcul en coordonnées | calcul direct au tableur |
| $\vec{u} \cdot \vec{v} = 0$ | test d'orthogonalité | vérifier un plan d'appui, une perpendicularité |
| $-2\,AB \times AC\cos\widehat{A}$ | correction d'Al-Kashi | angle d'un triangle connu par ses trois côtés |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    V["Vecteurs :<br/>ajouter des flèches"] --> P["Produit scalaire :<br/>mesurer leur interaction"]
    T["Trigonométrie<br/>(fil 3) : cos θ"] --> P
    P --> E["Espace : plans,<br/>vecteurs normaux"]
    P --> W["Travail W = F · d<br/>(énergie, fil 1)"]
    E --> R["Torseurs, RDM<br/>(BUT)"]
```

Le chapitre [repères et vecteurs](reperes-vecteurs.md) savait **additionner** des flèches ; le produit scalaire sait **mesurer** leur interaction. C'est le premier produit qui transforme deux vecteurs en un nombre. Il relie le fil 2 au fil 3 (le $\cos\theta$ vient du triangle rectangle) et au fil 1 (le travail d'une force est une énergie).

Dans l'[espace](geometrie-espace.md), il donne les équations de plans par leur vecteur normal ; dans les [torseurs](torseurs-statique.md), il sert à projeter les efforts sur les axes.

# Exemple travaillé

**Un vérin pousse un plateau avec la force $\vec{F} = (400 \,; 300)$ N. Le plateau glisse sur un rail horizontal et se déplace de $\vec{d} = (1{,}5 \,; 0)$ m. Quel est le travail de la force ?**

**Étape 1, le produit scalaire en coordonnées.**

$$W = \vec{F} \cdot \vec{d} = 400 \times 1{,}5 + 300 \times 0 = 600 \text{ J}$$

**Étape 2, lire le résultat.** Seule la composante horizontale de $\vec{F}$ (400 N) travaille. La composante verticale (300 N) est perpendiculaire au déplacement : elle ne produit aucun travail, elle plaque seulement le plateau sur son rail.

**Étape 3, l'angle et le rendement de la poussée.** La force mesure $\lVert\vec{F}\rVert = \sqrt{400^2 + 300^2} = 500$ N.

$$\cos\theta = \frac{600}{500 \times 1{,}5} = 0{,}8 \qquad \theta \approx 36{,}9°$$

Le vérin n'utilise que 80 % de sa poussée pour faire avancer le plateau.

![La force F = (400 ; 300) N inclinée de ≈ 36,9° sur le rail ; sa projection de 400 N le long du déplacement d = 1,5 m ; la composante de 300 N perpendiculaire au rail](img/ps-graphe-ex.svg)

**Sur le graphe.**

- **Ombre verte.** La projection de la force sur le rail, 400 N : c'est elle qui travaille.
- **Composante orange.** 300 N, perpendiculaire au rail : elle ne travaille pas.
- **Interprétation.** Le travail ne compte que la flèche verte : $W = 400 \times 1{,}5 = 600$ J.

# Pièges classiques

> **Piège classique** : oublier le $\cos\theta$. Le produit $\lVert\vec{u}\rVert \times \lVert\vec{v}\rVert$ n'est pas le produit scalaire, c'est sa valeur **maximale**, atteinte seulement si les vecteurs sont dans le même sens. Le facteur $\cos\theta$ est tout l'intérêt physique de l'outil.

> **Piège n°2** : croire que le produit scalaire est un vecteur. C'est un **nombre**, positif, nul ou négatif. Négatif veut dire angle obtus : une force qui freine un mouvement a un travail négatif.

> **Piège n°3** : appliquer Pythagore à un triangle qui n'est pas rectangle. Dans un triangle quelconque, il faut le terme de correction d'Al-Kashi, $-2\,AB \times AC\cos\widehat{A}$. Il n'est nul que si l'angle est droit.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Angle entre deux directions, test d'orthogonalité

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

**Raisonnement.** Démonstration directe : le produit scalaire en coordonnées et les normes donnent le cosinus de l'angle ; un produit scalaire nul prouve l'orthogonalité.

On calcule le produit scalaire avec les coordonnées :

$$\vec{u} \cdot \vec{v} = 1 \times 3 + 2 \times 1 = 5$$

On calcule les normes :

$$\lVert\vec{u}\rVert = \sqrt{1^2 + 2^2} = \sqrt{5} \qquad \lVert\vec{v}\rVert = \sqrt{3^2 + 1^2} = \sqrt{10}$$

On divise le produit scalaire par le produit des normes :

$$\cos\theta = \frac{5}{\sqrt{5}\,\sqrt{10}} = \frac{5}{\sqrt{50}}$$

Comme $\sqrt{50} = 5\sqrt{2}$, on simplifie par 5 :

$$\cos\theta = \frac{1}{\sqrt{2}} = \frac{\sqrt{2}}{2}$$

Pour $\vec{a}$ et $\vec{b}$, on calcule le produit scalaire :

$$\vec{a} \cdot \vec{b} = 2 \times 5 + 5 \times (-2) = 10 - 10 = 0$$

**Conclusion.** $\cos\theta = \frac{\sqrt{2}}{2}$, donc $\theta = 45°$ ; $\vec{a} \cdot \vec{b} = 0$, donc $\vec{a} \perp \vec{b}$.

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

print(f"cos θ = {cos_theta:.3f} ; θ = {theta_degrees:.0f}° ; a · b = {dot(a, b)}")
```

![1. Les vecteurs u = (1 ; 2) et v = (3 ; 1), séparés de 45°. 2. Les vecteurs a = (2 ; 5) et b = (5 ; −2), à angle droit](img/ps-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** $\vec{u}$ fait $\approx 63{,}4°$ avec l'horizontale, $\vec{v}$ $\approx 18{,}4°$ : l'écart vaut bien 45°.
- **Panneau 2.** $\vec{b}$ est $\vec{a}$ tourné d'un quart de tour : on échange les coordonnées et on change un signe.
- **Interprétation.** D'où l'angle droit, et le produit scalaire nul.

## Exercice 2 — Angle d'une articulation connue par trois longueurs

Deux barres de 6 dm et 7 dm sont articulées en $A$. L'écartement entre leurs extrémités libres $B$ et $C$ mesure 10 dm.

1. Calculer l'angle $\widehat{A}$ de l'articulation.
2. Quel écartement $BC$ faudrait-il pour que l'angle soit droit ?

**Solution**

1. **Al-Kashi, résolu pour l'angle.**

   $$\cos\widehat{A} = \frac{AB^2 + AC^2 - BC^2}{2\,AB \times AC} = \frac{36 + 49 - 100}{84} = -\frac{15}{84} \approx -0{,}179$$

   La calculatrice donne $\widehat{A} \approx 100{,}3°$.

   Le cosinus est négatif : l'angle est obtus, comme l'annonçait la comparaison $100 > 85$ du chapitre Pythagore.

2. **Angle droit.** Le terme de correction s'annule :

   $$BC = \sqrt{36 + 49} = \sqrt{85} \approx 9{,}22 \text{ dm}$$

::: demonstration

**Données.** $AB = 6$ dm, $AC = 7$ dm, $BC = 10$ dm.

**Raisonnement.** Démonstration directe : la formule d'Al-Kashi, résolue pour $\cos\widehat{A}$, puis son cas particulier, le théorème de Pythagore.

On écrit la formule d'Al-Kashi dans le triangle $ABC$ :

$$BC^2 = AB^2 + AC^2 - 2\,AB \times AC \cos\widehat{A}$$

On isole le terme en $\cos\widehat{A}$ :

$$2\,AB \times AC \cos\widehat{A} = AB^2 + AC^2 - BC^2$$

On divise par $2\,AB \times AC$ :

$$\cos\widehat{A} = \frac{AB^2 + AC^2 - BC^2}{2\,AB \times AC}$$

On remplace par les longueurs :

$$\cos\widehat{A} = \frac{36 + 49 - 100}{2 \times 6 \times 7} = -\frac{15}{84} \approx -0{,}179$$

Pour un angle droit, $\cos\widehat{A} = 0$ et la formule devient celle de Pythagore :

$$BC = \sqrt{36 + 49} = \sqrt{85} \approx 9{,}22$$

**Conclusion.** $\cos\widehat{A} \approx -0{,}179$, soit $\widehat{A} \approx 100{,}3°$ (angle obtus) ; l'angle serait droit pour $BC \approx 9{,}22$ dm.

:::

```python run
from math import acos, degrees, sqrt

side_ab, side_ac, side_bc = 6, 7, 10  # dm

cos_a = (side_ab**2 + side_ac**2 - side_bc**2) / (2 * side_ab * side_ac)
angle_a = degrees(acos(cos_a))
right_angle_bc = sqrt(side_ab**2 + side_ac**2)

print(f"cos A = {cos_a:.3f} ; A = {angle_a:.1f}°")
print(f"BC pour 90° : {right_angle_bc:.2f} dm")
```

![L'écartement BC en fonction de l'angle A de l'articulation, de 0° à 180° : BC = √(85 − 84 cos A) ; à 90°, BC ≈ 9,22 dm ; BC = 10 dm correspond à A ≈ 100,3°](img/ps-graphe-ex2.svg)

**Sur le graphe.**

- **Courbe.** Elle part de $BC = 1$ dm (barres repliées, $7 - 6$) et monte jusqu'à $BC = 13$ dm (barres alignées, $6 + 7$).
- **Lectures.** À 90°, $BC \approx 9{,}22$ dm ; la lecture 10 dm correspond à $\widehat{A} \approx 100{,}3°$.
- **Interprétation.** Plus l'articulation s'ouvre, plus l'écartement grandit.

## Exercice 3 — Effort d'avance et effort d'écartement en contournage (exercice pivot : usinage)

**Énoncé.** En contournage, la fraise avance selon la direction $\vec{e} = (0{,}8 \,; 0{,}6)$, un vecteur de longueur 1 (inclinaison $\approx 36{,}9°$). La pièce subit l'effort de coupe $\vec{F} = (300 \,; -100)$ N.

![Une pièce bridée, la fraise qui avance selon la direction e inclinée de ≈ 36,9°, et l'effort de coupe F sur la pièce](img/ps-usinage.svg)

1. Calculer la composante de $\vec{F}$ dans la direction de l'avance.
2. Calculer la composante perpendiculaire à l'avance. Que représente-t-elle ?
3. Le moteur d'avance doit vaincre la composante d'avance plus 120 N de frottements, à 0,2 m/s. Quelle puissance absorbe-t-il ? Il est donné pour 80 W : suffit-il ?
4. Le bridage doit reprendre l'effort perpendiculaire avec un coefficient de sécurité de 2. Quelle force de bridage prévoir ?

**Solution**

1. **Projection sur l'avance.** Comme $\lVert\vec{e}\rVert = 1$, la composante est directement le produit scalaire :

   $$F_a = \vec{F} \cdot \vec{e} = 300 \times 0{,}8 + (-100) \times 0{,}6 = 240 - 60 = 180 \text{ N}$$

2. **Composante perpendiculaire (Pythagore).**

   $$\lVert\vec{F}\rVert = \sqrt{300^2 + 100^2} = \sqrt{100\,000} \approx 316{,}2 \text{ N}$$

   $$F_p = \sqrt{100\,000 - 180^2} = \sqrt{67\,600} = 260 \text{ N}$$

   C'est l'**effort d'écartement**. Il ne consomme pas de puissance, car il est perpendiculaire au mouvement, mais il pousse la pièce hors de son bridage.

3. **Puissance d'avance.** Puissance = force dans la direction du mouvement × vitesse :

   $$P = (180 + 120) \times 0{,}2 = 60 \text{ W}$$

   60 W < 80 W : le moteur suffit, avec 25 % de marge.

4. **Bridage.**

   $$2 \times 260 = 520 \text{ N}$$

::: demonstration

**Données.** $\vec{F} = (300 \,; -100)$ N ; $\vec{e} = (0{,}8 \,; 0{,}6)$, de norme 1 ; frottements 120 N ; vitesse 0,2 m/s ; moteur de 80 W ; sécurité 2.

**Raisonnement.** Démonstration directe : le produit scalaire avec un vecteur unitaire donne la composante d'avance, puis Pythagore la composante perpendiculaire.

Comme $\lVert\vec{e}\rVert = 1$, la composante d'avance est le produit scalaire :

$$F_a = \vec{F} \cdot \vec{e} = 300 \times 0{,}8 + (-100) \times 0{,}6 = 180$$

On calcule le carré de la norme de l'effort :

$$\lVert\vec{F}\rVert^2 = 300^2 + 100^2 = 100\,000$$

La composante perpendiculaire complète le triangle rectangle (Pythagore) :

$$F_p = \sqrt{100\,000 - 180^2} = \sqrt{67\,600} = 260$$

La puissance est la force dans la direction du mouvement fois la vitesse :

$$P = (180 + 120) \times 0{,}2 = 60$$

Le bridage reprend l'effort d'écartement avec le coefficient de sécurité :

$$F_b = 2 \times 260 = 520$$

**Conclusion.** Composante d'avance 180 N, écartement 260 N ; le moteur absorbe 60 W < 80 W ; bridage de 520 N.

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

print(f"composante d'avance : {feed_force:.0f} N ; écartement : {side_force:.0f} N")
print(f"puissance d'avance : {feed_power:.0f} W ; bridage : {clamping_force:.0f} N")
```

![L'effort F = (300 ; −100) N décomposé selon la direction d'avance e : composante d'avance 180 N, composante d'écartement 260 N, à angle droit](img/ps-graphe-ex3.svg)

**Sur le graphe.**

- **Rectangle.** L'effort (bleu) en est la diagonale ; ses côtés sont la composante d'avance (verte, 180 N, le long de $\vec{e}$) et l'écartement (orange, 260 N).
- **Pythagore.** $180^2 + 260^2 = 100\,000 = \lVert\vec{F}\rVert^2$.
- **Interprétation.** L'écartement est la plus grande composante : c'est lui qui dimensionne le bridage.

**Décision : le moteur d'avance de 80 W convient (60 W absorbés) ; le bridage est dimensionné pour 520 N, car l'effort d'écartement (260 N), qui ne coûte aucune puissance, est plus grand que l'effort d'avance.**

# Ce qu'il faut retenir

- Le produit scalaire est un nombre, l'effet de $\vec{u}$ dans la direction de $\vec{v}$ :
  - $\boldsymbol{\vec{u} \cdot \vec{v} = \lVert\vec{u}\rVert\,\lVert\vec{v}\rVert\cos\theta}$
  - $\boldsymbol{\vec{u} \cdot \vec{v} = x\,x' + y\,y'}$
- Angle et orthogonalité :
  - $\boldsymbol{\cos\theta = \dfrac{\vec{u} \cdot \vec{v}}{\lVert\vec{u}\rVert\,\lVert\vec{v}\rVert}}$
  - $\boldsymbol{\vec{u} \perp \vec{v} \iff \vec{u} \cdot \vec{v} = 0}$
- Al-Kashi, Pythagore pour tous les triangles :
  - $\boldsymbol{BC^2 = AB^2 + AC^2 - 2\,AB \times AC\cos\widehat{A}}$
- Travail d'une force : $\boldsymbol{W = \vec{F} \cdot \vec{d}}$ ; perpendiculaire, travail nul.
- Image mentale : l'ombre d'une flèche sur une autre.
- En GMP : composantes utiles, travail et puissance, efforts d'écartement, tests d'angle droit.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer un produit scalaire | $x\,x' + y\,y'$ | Les formules |
| Trouver l'angle entre deux vecteurs | $\cos\theta = \frac{\vec{u} \cdot \vec{v}}{\lVert\vec{u}\rVert\lVert\vec{v}\rVert}$ | Exercice 1 |
| Tester une perpendicularité | $\vec{u} \cdot \vec{v} = 0$ | Exercice 1 |
| Trouver un angle à partir de trois longueurs | Al-Kashi | Exercice 2 |
| Calculer un travail | $W = \vec{F} \cdot \vec{d}$ | Exemple travaillé |
| Séparer effort utile et effort d'écartement | projection sur $\vec{e}$, puis Pythagore | Exercice 3 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Produit scalaire et longueurs : AB·AC = ½(AB² + AC² − BC²)](https://youtu.be/GHPvfaHnysg)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Produit scalaire dans un repère orthonormé](https://youtu.be/aOLRbG0IibY)
- [YouTube — produit scalaire, première](https://www.youtube.com/results?search_query=produit+scalaire+premi%C3%A8re+cours)
- [YouTube — loi d'Al-Kashi](https://www.youtube.com/results?search_query=th%C3%A9or%C3%A8me+al+kashi+cours)
- [YouTube — travail d'une force et produit scalaire](https://www.youtube.com/results?search_query=travail+d%27une+force+produit+scalaire)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
