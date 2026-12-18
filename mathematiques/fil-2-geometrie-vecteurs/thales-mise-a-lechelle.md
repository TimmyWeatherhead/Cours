---
id: Timmy-MAT-GEO-TMIS-001
titre: Le théorème de Thalès : proportions et mises à l'échelle
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, thalès, triangles semblables, réduction, agrandissement, réciproque]
ordre: 2
resume: Deux droites parallèles découpent des triangles emboîtés dont tous les côtés sont dans le même rapport k. Un étalon suffit alors pour mesurer l'inaccessible, et une maquette à l'échelle k multiplie les longueurs par k, les aires par k² et les volumes par k³.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Vient de** : [Pythagore](pythagore-controle-equerre.md) · [proportionnalité](../fil-1-linearite/proportionnalite-fonctions.md) (fil 1) · **Sert à** : [repères et vecteurs](reperes-vecteurs.md) (colinéarité), [produit scalaire](produit-scalaire.md) (projection), [géométrie dans l'espace](geometrie-espace.md), [torseurs et statique](torseurs-statique.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · espace et géométrie : théorème de Thalès et sa réciproque, triangles semblables, agrandissement et réduction (effet sur les longueurs, les aires et les volumes)

# Ce que la notion représente

## Deux triangles emboîtés

Prenez un triangle $ABC$ et tracez une droite parallèle à la base $(BC)$ : elle coupe $[AB]$ en $M$ et $[AC]$ en $N$. Le petit triangle $AMN$ a exactement la **même forme** que le grand : mêmes angles, côtés plus courts. C'est une **réduction** du grand triangle, comme une photo réduite.

Une réduction multiplie toutes les longueurs par le **même nombre** $k$. Si $AM$ vaut 40 % de $AB$, alors $AN$ vaut aussi 40 % de $AC$, et $MN$ vaut 40 % de $BC$. C'est le **théorème de Thalès** : un seul rapport connu, et toutes les longueurs se déduisent.

La droite parallèle peut aussi couper les deux côtés **au-delà** du sommet $A$ : on obtient deux triangles opposés par le sommet, en forme de nœud papillon (ou de sablier). Le petit triangle est alors une réduction retournée du grand, avec le même rapport.

::: facile
On coupe un triangle avec une droite **parallèle** à un côté.
On obtient un petit triangle.
Le petit triangle a la même forme que le grand.
On multiplie toutes ses longueurs par le même nombre $k$.
C'est le **théorème de Thalès**.
:::

## Changer d'échelle : longueurs, aires, volumes

Agrandir une pièce d'un facteur $k$, c'est multiplier toutes ses longueurs par $k$. Mais une aire est une longueur fois une longueur : elle est multipliée par $k \times k = k^2$. Un volume est multiplié par $k^3$. Doubler les cotes d'une pièce multiplie sa surface à peindre par 4 et sa masse par 8.

::: facile
On agrandit une pièce 2 fois.
Les longueurs sont 2 fois plus grandes.
Les aires sont 4 fois plus grandes.
Les volumes sont 8 fois plus grands.
:::

## La réciproque : prouver un parallélisme

Le théorème part de droites parallèles pour obtenir des rapports égaux. La **réciproque** fait le chemin inverse : si $\frac{AM}{AB} = \frac{AN}{AC}$ (avec les points dans le même ordre), alors $(MN)$ est parallèle à $(BC)$. On prouve un parallélisme en mesurant deux longueurs, sans rapporteur.

```mermaid
flowchart TB
    P["(MN) parallèle à (BC)"] --> T["Thalès :<br/>même rapport k<br/>sur les 3 côtés"]
    T --> L["Longueurs × k"]
    T --> A["Aires × k²"]
    T --> V["Volumes × k³"]
    R["Rapports égaux<br/>AM/AB = AN/AC"] --> Q["Réciproque :<br/>(MN) parallèle à (BC)"]
```

> **À retenir** : quand deux droites sont parallèles, **un seul rapport suffit** : c'est le facteur $k$ entre les deux triangles. Longueurs $\times k$, aires $\times k^2$, volumes $\times k^3$.

::: facile
On mesure les longueurs.
Les rapports sont égaux.
Alors les 2 droites sont **parallèles**.
C'est la **réciproque** du théorème de Thalès.
:::

# Les formules

## Le théorème

Si $M \in (AB)$, $N \in (AC)$ et $(MN) \parallel (BC)$, alors

$$\frac{AM}{AB} = \frac{AN}{AC} = \frac{MN}{BC} = k$$

**Ce que cela représente.**

- **Données.** Sur le dessin, $AB = 10$, $AC = 8$, $BC = 7$ et $AM = 4$, avec $(MN) \parallel (BC)$.
- **Méthode.** On calcule le rapport sur le côté connu :

  $$k = \frac{AM}{AB} = \frac{4}{10} = 0{,}4$$

- **Résultat.** $AN = 0{,}4 \times 8 = 3{,}2$ et $MN = 0{,}4 \times 7 = 2{,}8$.
- **Interprétation.** Dans la configuration papillon (panneau 2), $M$ et $N$ sont de l'autre côté de $A$, avec les mêmes longueurs : les rapports sont les mêmes.

![1. Triangle ABC avec AB = 10, AC = 8, BC = 7 ; M sur [AB] avec AM = 4, N sur [AC] avec AN = 3,2 ; MN = 2,8 est parallèle à BC ; k = 0,4. 2. Configuration papillon : M et N de l'autre côté de A, mêmes longueurs, MN parallèle à BC](img/thales-config.svg)

## Les changements d'échelle

Pour une figure agrandie d'un facteur $k$ :

$$\text{longueur} \times k \qquad \text{aire} \times k^2 \qquad \text{volume} \times k^3$$

**Ce que cela représente.**

- **Données.** Un segment, un carré et un cube de côté 1, agrandis avec $k = 2$.
- **Méthode.** On compte les unités contenues dans la figure agrandie : $\ell' = k\,\ell$, $\mathcal{A}' = k^2 \mathcal{A}$, $V' = k^3 V$.
- **Résultat.** $1 \times 2 = 2$ pour le segment, $2^2 = 4$ carrés unité, $2^3 = 8$ cubes unité.
- **Interprétation.** Une aire est une longueur fois une longueur, d'où $k^2$ ; un volume a trois longueurs, d'où $k^3$.

![Avec k = 2 : le segment passe de 1 à 2, le carré de côté 2 contient 4 carrés unité, le cube de côté 2 contient 8 cubes unité](img/thales-echelle.svg)

## La réciproque

Si $A$, $M$, $B$ d'une part et $A$, $N$, $C$ d'autre part sont alignés dans le même ordre, et si

$$\frac{AM}{AB} = \frac{AN}{AC}$$

alors $(MN) \parallel (BC)$.

**Ce que cela représente.**

- **Données.** Panneau 1 : $AM = 4$, $AB = 10$, $AN = 3{,}2$, $AC = 8$. Panneau 2 : on déplace $N$ à $AN = 4$.
- **Méthode.** On compare les deux rapports :

  $$\frac{AM}{AB} = \frac{4}{10} = 0{,}4 \qquad \frac{AN}{AC} = \frac{3{,}2}{8} = 0{,}4$$

- **Résultat.** Panneau 1 : rapports égaux, $(MN) \parallel (BC)$. Panneau 2 : $AN/AC = 4/8 = 0{,}5 \neq 0{,}4$.
- **Interprétation.** Au panneau 2, $(MN)$ n'est plus parallèle à $(BC)$ : la parallèle est dessinée en pointillés.

![1. AM/AB = AN/AC = 0,4 : MN est parallèle à BC. 2. AM/AB = 0,4 mais AN/AC = 0,5 : MN penche par rapport à la parallèle dessinée en pointillés](img/thales-reciproque.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $k$ | facteur de réduction ($k < 1$) ou d'agrandissement ($k > 1$) | échelle 1:4 d'une maquette : $k = 4$ pour passer au réel |
| $\frac{AM}{AB}$ | rapport mesuré le long d'un même côté | étalon : 1 m de règle pour 0,75 m d'ombre |
| $\frac{MN}{BC}$ | rapport des côtés parallèles | même $k$ |
| $k^2$, $k^3$ | facteurs des aires et des volumes | surface à peindre, masse de matière |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Pythagore :<br/>le triangle rectangle"] --> T["Thalès :<br/>triangles semblables"]
    T --> V["Vecteurs colinéaires :<br/>v = k·u"]
    T --> S["Projection orthogonale<br/>(produit scalaire)"]
    V --> E["Torseurs, échelles<br/>de plans (BUT)"]
```

[Pythagore](pythagore-controle-equerre.md) contrôlait un **angle droit** ; Thalès transporte des **proportions** d'un triangle à l'autre.

Dans un [repère](reperes-vecteurs.md), Thalès devient la **colinéarité** : deux vecteurs sont colinéaires quand l'un est $k$ fois l'autre, $\vec{AM} = k\,\vec{AB}$. La projection orthogonale du [produit scalaire](produit-scalaire.md) repose sur des triangles semblables. Tout plan d'atelier à l'échelle 1:2 ou 2:1 applique directement le facteur $k$.

# Exemple travaillé

**Le mur pignon d'un atelier a une hauteur inconnue $h$. À midi, il projette une ombre de 4,5 m ; une règle de 1 m tenue verticalement projette une ombre de 0,75 m. Quelle est la hauteur du mur ?**

**Étape 1, reconnaître la configuration.** Les rayons du soleil sont parallèles. On place la règle à 0,75 m du bout de l'ombre du mur : le rayon qui frôle le haut de la règle frôle aussi le haut du mur.

Le petit triangle (règle, ombre de la règle) est emboîté dans le grand (mur, ombre du mur), et la règle est parallèle au mur.

**Étape 2, écrire les rapports, en partant du bout de l'ombre.**

$$\frac{h}{1} = \frac{4{,}5}{0{,}75}$$

**Étape 3, calculer.**

$$h = \frac{4{,}5}{0{,}75} = 6 \text{ m}$$

La règle sert d'**étalon** : elle donne le rapport hauteur/ombre (ici $\frac{1}{0{,}75}$), valable pour tout objet vertical éclairé par le même soleil.

![Le mur de 6 m et son ombre de 4,5 m ; la règle de 1 m placée à 0,75 m du bout de l'ombre ; le même rayon de soleil frôle le haut de la règle et le haut du mur](img/thales-graphe-ex.svg)

**Sur le graphe.**

- **Rayon.** Il part du bout de l'ombre, passe par le haut de la règle (1 m de haut, 0,75 m plus loin) et atteint le haut du mur (6 m de haut, 4,5 m plus loin).
- **Pente.** Elle est la même partout :

  $$\frac{1}{0{,}75} = \frac{6}{4{,}5} \approx 1{,}33$$

- **Interprétation.** Les deux triangles sont semblables : la règle et le mur reçoivent le même rayon.

# Pièges classiques

> **Piège classique** : écrire des rapports entre côtés qui ne se correspondent pas. Les rapports comparent le **petit triangle au grand**, côté par côté : $\frac{AM}{AB}$ et $\frac{AN}{AC}$. Écrire $\frac{AM}{AN} = \frac{AB}{BC}$ mélange les côtés. On commence toujours par repérer le sommet commun et les côtés parallèles.

> **Piège n°2** : croire que l'aire se réduit comme les longueurs. Facteur $k$ sur les longueurs, $k^2$ sur les aires, $k^3$ sur les volumes : une maquette au 1:10 contient **1 000 fois** moins de matière que la pièce réelle, pas 10 fois.

> **Piège n°3** : appliquer Thalès sans parallélisme. Le théorème exige $(MN) \parallel (BC)$. Sans cette hypothèse, les rapports n'ont aucune raison d'être égaux : c'est justement ce que la réciproque permet de tester.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Une réduction dans un triangle

**Difficulté : 1/5**

Dans le triangle $ABC$, $AB = 12$ cm, $AC = 15$ cm et $BC = 9$ cm. Le point $M$ est sur $[AB]$ avec $AM = 4$ cm. La parallèle à $(BC)$ passant par $M$ coupe $[AC]$ en $N$. Calculer $AN$ et $MN$.

**Solution**

Les droites $(MN)$ et $(BC)$ sont parallèles : d'après le théorème de Thalès, le petit triangle $AMN$ est une réduction de $ABC$. Le rapport se lit sur le côté $[AB]$, où les deux longueurs sont connues :

$$k = \frac{AM}{AB} = \frac{4}{12} = \frac{1}{3}$$

On divise donc chaque côté par 3 : $AN = 15 \div 3 = 5$ cm et $MN = 9 \div 3 = 3$ cm.

::: demonstration

**Données.** Triangle $ABC$ : $AB = 12$, $AC = 15$, $BC = 9$ (en cm) ; $M \in [AB]$ avec $AM = 4$ ; $N \in [AC]$ avec $(MN) \parallel (BC)$.

**On cherche.** Les longueurs $AN$ et $MN$.

**Raisonnement.** Démonstration directe : les droites sont parallèles, on applique le théorème de Thalès.

**Étape 1.** $M$ est sur $[AB]$, $N$ sur $[AC]$, et $(MN) \parallel (BC)$. D'après le théorème de Thalès, les trois rapports sont égaux :

$$\frac{AM}{AB} = \frac{AN}{AC} = \frac{MN}{BC}$$

**Étape 2.** On calcule le rapport connu, puis on l'applique à chaque côté :

$$\frac{AM}{AB} = \frac{4}{12} = \frac{1}{3}$$

On divise chaque côté par 3 : $AN = 15 \div 3 = 5$ et $MN = 9 \div 3 = 3$.

**Conclusion.** $AN = 5$ cm et $MN = 3$ cm.

:::

```python run
from fractions import Fraction

SIDE_AB = 12   # cm
SIDE_AC = 15   # cm
SIDE_BC = 9    # cm
SIDE_AM = 4    # cm

ratio = Fraction(SIDE_AM, SIDE_AB)
print(f"k = AM / AB = {ratio}")
print(f"AN = {SIDE_AC * ratio} cm ; MN = {SIDE_BC * ratio} cm")
```

![Exercice 1 : triangle ABC à l'échelle, AB = 12 cm, AC = 15 cm, BC = 9 cm ; M sur [AB] avec AM = 4 cm ; la parallèle à (BC) passant par M coupe [AC] en N ; rapport k = 4/12 = 1/3, donc AN = 5 cm et MN = 3 cm](img/thales-gabarit.svg)

**Sur le graphe.**

- **Petit triangle orange.** $AMN$ a la même forme que $ABC$, avec des côtés trois fois plus courts.
- **Côtés parallèles.** $[MN]$ (3 cm) et $[BC]$ (9 cm) sont parallèles.
- **Interprétation.** Un seul rapport, un tiers, relie tous les côtés du petit triangle à ceux du grand.

## Exercice 2 — Calculer avec Thalès, prouver avec la réciproque

**Difficulté : 2/5**

Dans le triangle $ABC$, $AB = 7{,}5$ cm, $AC = 9$ cm et $BC = 6$ cm. Le point $M$ est sur $[AB]$ avec $AM = 3$ cm.

1. La parallèle à $(BC)$ passant par $M$ coupe $[AC]$ en $N$. Calculer $AN$ et $MN$.
2. Un autre point $N'$ est placé sur $[AC]$ avec $AN' = 3{,}5$ cm. La droite $(MN')$ est-elle parallèle à $(BC)$ ?

**Solution**

1. **Théorème de Thalès.** Le rapport vaut

   $$k = \frac{AM}{AB} = \frac{3}{7{,}5} = 0{,}4$$

   donc

   $$AN = 0{,}4 \times 9 = 3{,}6 \text{ cm} \qquad MN = 0{,}4 \times 6 = 2{,}4 \text{ cm}$$

2. **Réciproque.** On compare les deux rapports :

   $$\frac{AM}{AB} = 0{,}4 \qquad \frac{AN'}{AC} = \frac{3{,}5}{9} \approx 0{,}389$$

   Ils sont différents : $(MN')$ n'est **pas** parallèle à $(BC)$. Pour éviter les arrondis, on compare les produits en croix : $3 \times 9 = 27$ et $7{,}5 \times 3{,}5 = 26{,}25$, différents.

::: demonstration

**Données.** $M \in [AB]$, $N \in [AC]$, $(MN) \parallel (BC)$ ; $AB = 7{,}5$, $AC = 9$, $BC = 6$, $AM = 3$ (en cm).

**Raisonnement.** Démonstration directe : le théorème de Thalès donne le coefficient de réduction, puis l'égalité des produits en croix teste la réciproque.

On applique le théorème de Thalès dans le triangle $ABC$ :

$$\frac{AM}{AB} = \frac{AN}{AC} = \frac{MN}{BC}$$

On remplace par les longueurs connues :

$$\frac{3}{7{,}5} = \frac{AN}{9} = \frac{MN}{6}$$

Le premier rapport se calcule :

$$\frac{3}{7{,}5} = 0{,}4$$

On multiplie chaque longueur du grand triangle par 0,4 :

$$AN = 0{,}4 \times 9 = 3{,}6 \qquad MN = 0{,}4 \times 6 = 2{,}4$$

Pour $N'$, on compare les produits en croix de $\dfrac{AM}{AB}$ et $\dfrac{AN'}{AC}$ :

$$AM \times AC = 3 \times 9 = 27 \qquad AB \times AN' = 7{,}5 \times 3{,}5 = 26{,}25$$

Les produits sont différents, donc les rapports aussi : la réciproque ne s'applique pas.

**Conclusion.** $AN = 3{,}6$ cm et $MN = 2{,}4$ cm ; $(MN')$ n'est pas parallèle à $(BC)$.

:::

```python run
AB, AC, BC, AM, AN2 = 7.5, 9, 6, 3, 3.5
k = AM / AB
print(f"k = {k:.1f} ; AN = {k * AC:.1f} cm ; MN = {k * BC:.1f} cm")
print(f"produits en croix : {AM * AC} et {AB * AN2} ; égaux : {AM * AC == AB * AN2}")
```

![1. Triangle ABC (7,5 ; 9 ; 6) avec M à 3 cm de A et N à 3,6 cm de A : MN = 2,4 est parallèle à BC. 2. Le même triangle avec N′ à 3,5 cm de A : MN′ penche par rapport à la parallèle MN, avec un zoom × 5 autour de N](img/thales-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** Le segment $[MN]$ (orange) est parallèle à la base $[BC]$ ; ses longueurs valent 0,4 fois celles du grand triangle.
- **Panneau 2.** $N'$ est à 1 mm de $N$ (3,5 cm au lieu de 3,6 cm), et pourtant $(MN')$ n'est plus parallèle : le zoom × 5 montre l'écart.
- **Interprétation.** La réciproque détecte des écarts que l'œil ne voit presque pas.

## Exercice 3 — Hauteur d'un câble de portique

**Difficulté : 3/5**

Un câble tendu part du sommet d'un portique, à 4 m de haut, et descend en ligne droite jusqu'à un chariot posé au sol, à 6 m du pied du portique.

1. À quelle hauteur passe le câble au-dessus d'un point situé à 3 m du pied ?
2. Un opérateur mesure 1 m de haut au niveau d'une barrière de sécurité. À quelle distance du pied faut-il placer la barrière pour que le câble passe juste au-dessus ?

**Solution**

Le grand triangle a pour sommets le pied du portique, son sommet et le chariot. En un point situé à $x$ m du pied, la hauteur $h$ du câble et la distance au chariot $6 - x$ forment un petit triangle emboîté, de sommet commun le chariot. Thalès donne :

$$\frac{h}{4} = \frac{6 - x}{6}$$

1. Avec $x = 3$ :

   $$h = 4 \times \frac{3}{6} = 2 \text{ m}$$

2. Avec $h = 1$ :

   $$\frac{6 - x}{6} = \frac{1}{4} \quad \text{donc} \quad 6 - x = 1{,}5$$

   La barrière se place à $x = 4{,}5$ m du pied (1,5 m du chariot).

::: demonstration

**Données.** Portique de hauteur 4 m ; chariot à 6 m du pied ; point à $x$ m du pied, câble à $h$ m de haut.

**Raisonnement.** Démonstration directe : le théorème de Thalès écrit l'égalité des rapports, puis on isole l'inconnue.

Le montant du portique et la hauteur $h$ sont verticaux, donc parallèles. On applique Thalès dans le triangle de sommet le chariot :

$$\frac{h}{4} = \frac{6 - x}{6}$$

Pour $x = 3$, on multiplie les deux membres par 4 :

$$h = 4 \times \frac{6 - 3}{6} = 2$$

Pour $h = 1$, on remplace dans l'égalité des rapports :

$$\frac{1}{4} = \frac{6 - x}{6}$$

On multiplie les deux membres par 6 :

$$6 - x = 1{,}5$$

On isole $x$ :

$$x = 6 - 1{,}5 = 4{,}5$$

**Conclusion.** Le câble passe à 2 m de haut à 3 m du pied ; la barrière se place à 4,5 m du pied.

:::

```python run
H, L = 4, 6
h = H * (L - 3) / L
x = L - L * 1 / H
print(f"h(3 m) = {h:.1f} m ; barrière à x = {x:.1f} m du pied")
```

![Le portique de 4 m, le câble jusqu'au chariot à 6 m ; à 3 m du pied le câble est à 2 m de haut ; il passe à 1 m de haut à 4,5 m du pied](img/thales-graphe-ex2.svg)

**Sur le graphe.**

- **Câble.** C'est une droite qui perd 4 m de hauteur sur 6 m, soit $\frac{2}{3}$ de mètre par mètre.
- **Points lus.** (3 m ; 2 m) et (4,5 m ; 1 m) sont sur cette droite.
- **Interprétation.** Chacun forme avec le chariot un petit triangle semblable au grand.

## Exercice 4 — L'image d'une chambre noire

**Difficulté : 3/5**

Une chambre noire est une boîte percée d'un petit trou $O$. Les rayons lumineux passent par $O$ et dessinent sur l'écran, au fond de la boîte, une image renversée. Un opérateur de 1,8 m se tient à 6 m du trou. L'écran est parallèle à l'opérateur.

1. L'écran est à 5 cm derrière le trou. Quelle est la hauteur de l'image ?
2. On veut une image de 24 mm, la hauteur d'un capteur photo. À quelle distance du trou faut-il placer l'écran ?

**Solution**

Les deux rayons venus de la tête et des pieds se croisent en $O$ : c'est la configuration papillon du théorème de Thalès. L'image est une réduction de l'opérateur, de rapport $k = d / 6$, où $d$ est la distance de l'écran au trou.

1. **Hauteur de l'image.** Avec $d = 0{,}05$ m, la hauteur de l'image vaut 15 mm :

   $$\text{image} = 1{,}8 \times \frac{0{,}05}{6} = 0{,}015 \text{ m}$$

2. **Position de l'écran.** Il faut $1{,}8 \times d / 6 = 0{,}024$, d'où $d = 0{,}08$ m : l'écran se place à 8 cm du trou.

::: demonstration

**Données.** Objet de 1,8 m à 6 m du trou $O$ ; écran parallèle à l'objet, à 0,05 m derrière $O$ ; image voulue : 0,024 m.

**On cherche.** La hauteur de l'image, puis la distance de l'écran pour une image de 24 mm.

**Raisonnement.** Démonstration directe : les deux rayons se coupent en $O$ et l'objet est parallèle à l'écran, on applique le théorème de Thalès dans la configuration papillon.

**Étape 1.** Les rayons forment deux triangles de sommet commun $O$, aux côtés opposés parallèles. D'après le théorème de Thalès :

$$\frac{\text{image}}{1{,}8} = \frac{d}{6}$$

**Étape 2.** Avec $d = 0{,}05$ m, on multiplie par 1,8 :

$$\text{image} = 1{,}8 \times \frac{0{,}05}{6} = 0{,}015 \text{ m}$$

L'image mesure donc 15 mm.

**Étape 3.** Pour une image de 0,024 m, on isole $d$ dans la même égalité :

$$d = 6 \times \frac{0{,}024}{1{,}8} = 0{,}08 \text{ m}$$

**Conclusion.** À 5 cm du trou, l'image mesure 15 mm ; pour une image de 24 mm, l'écran se place à 8 cm du trou.

:::

```python run
OBJECT = 1.8          # m, height of the operator
DISTANCE = 6.0        # m, operator to the pinhole
SCREEN = 0.05         # m, pinhole to the screen
SENSOR = 0.024        # m, wanted image height

image = OBJECT * SCREEN / DISTANCE
print(f"image : {image * 1000:.0f} mm")
needed = DISTANCE * SENSOR / OBJECT
print(f"écran pour {SENSOR * 1000:.0f} mm : {needed * 100:.0f} cm")
```

![Exercice 4 : chambre noire en configuration papillon, schéma (distances horizontales réduites) : objet de 1,8 m à 6 m du trou O ; écran à 5 cm derrière O ; image renversée de 15 mm ; pour une image de 24 mm, l'écran se place à 8 cm](img/thales-stenope.svg)

**Sur le graphe.**

- **Rayons orange.** Ils se croisent en $O$ : le haut de l'opérateur arrive en bas de l'écran.
- **Côtés parallèles.** L'opérateur (1,8 m) et l'image (15 mm) sont parallèles, de part et d'autre de $O$.
- **Distances.** Le rapport $0{,}05 / 6$ est celui des hauteurs, comme dans la configuration papillon.
- **Interprétation.** Éloigner l'écran agrandit l'image : à 8 cm, elle remplit un capteur de 24 mm.

## Exercice 5 — Remplir une trémie conique

**Difficulté : 4/5**

Une trémie de dosage est un cône, pointe en bas, de hauteur $H = 60$ cm et de volume 80 L. On la remplit de granulés jusqu'à 45 cm de hauteur, mesurés depuis la pointe. La surface du liquide est un disque parallèle à la base.

1. Montrer que la partie remplie est une réduction du cône complet et donner son rapport $k$.
2. Quel volume de granulés contient la trémie ?
3. La paroi intérieure en contact avec les granulés doit être nettoyée. Quelle fraction de la paroi est concernée ?
4. Le volume rempli vaut-il les trois quarts du volume total ?

**Solution**

1. **Réduction.** Le plan de la surface est parallèle à la base : il coupe le cône selon un petit cône de même sommet, réduction du grand de rapport $k = 45/60 = 0{,}75$.
2. **Volume.** Les volumes sont multipliés par $k^3$ : $80 \times 0{,}75^3 = 33{,}75$ L.
3. **Paroi.** Les aires sont multipliées par $k^2 = 0{,}5625$ : environ 56 % de la paroi.
4. **Pas les trois quarts.** $33{,}75$ L ne font que 42 % de 80 L, loin de 75 % : il faut monter à $k \approx 0{,}794$, soit environ 47,6 cm, pour remplir la moitié.

::: demonstration

**Données.** Cône pointe en bas : $H = 60$ cm, volume 80 L ; granulés jusqu'à $h = 45$ cm depuis la pointe ; surface parallèle à la base.

**On cherche.** Le rapport de réduction, le volume rempli, la fraction de paroi mouillée, et la comparaison avec les trois quarts.

**Raisonnement.** Démonstration directe : la section parallèle à la base donne une réduction ; on applique les règles $k$, $k^2$ et $k^3$ du changement d'échelle.

**Étape 1, la réduction.** Le plan de la surface est parallèle à la base. Dans toute coupe verticale passant par la pointe, le théorème de Thalès donne le même rapport entre le petit cône et le grand :

$$k = \frac{h}{H} = \frac{45}{60} = 0{,}75$$

**Étape 2, le volume.** Un volume est multiplié par $k^3$ :

$$V = 80 \times 0{,}75^3 = 80 \times 0{,}421\,875 = 33{,}75 \text{ L}$$

**Étape 3, la paroi.** Une aire est multipliée par $k^2$ : $0{,}75^2 = 0{,}5625$, soit environ 56 % de la paroi.

**Étape 4, la comparaison.** Le rapport des volumes vaut $33{,}75 / 80 \approx 0{,}42$, et non 0,75. Pour la moitié du volume, il faut $k^3 = 0{,}5$, donc $k = \sqrt[3]{0{,}5} \approx 0{,}794$, soit $0{,}794 \times 60 \approx 47{,}6$ cm.

**Conclusion.** La partie remplie est le cône réduit de rapport 0,75 ; elle contient 33,75 L, soit 42 % du volume, et touche environ 56 % de la paroi. Remplir aux trois quarts de la hauteur ne remplit pas les trois quarts du volume.

:::

```python run
HEIGHT = 60.0      # cm, cone height
VOLUME = 80.0      # L, full cone
LEVEL = 45.0       # cm, filling height from the tip

ratio = LEVEL / HEIGHT
filled = VOLUME * ratio ** 3
print(f"k = {ratio:.2f} ; volume rempli = {filled:.2f} L ({filled / VOLUME:.0%})".replace(".", ","))
print(f"paroi mouillée : {ratio ** 2:.4f} de la paroi".replace(".", ","))
half = 0.5 ** (1 / 3)
print(f"demi-volume pour k = {half:.3f}, soit {half * HEIGHT:.1f} cm".replace(".", ","))
```

![Exercice 5 : fraction remplie d'un cône pointe en bas, en fonction du rapport k = h/H de la hauteur du liquide : surface mouillée k² (bleu) et volume k³ (orange) ; pour k = 3/4, k² = 0,5625 et k³ = 27/64 ≈ 0,42, soit 33,75 L sur 80 L ; pour un demi-volume, k ≈ 0,794](img/thales-cone.svg)

**Sur le graphe.**

- **Courbe bleue.** La paroi mouillée suit $k^2$ : 0,5625 pour $k = 0{,}75$.
- **Courbe orange.** Le volume suit $k^3$ : seulement 0,42 pour $k = 0{,}75$.
- **Point vert.** La moitié du volume est atteinte vers $k \approx 0{,}794$.
- **Interprétation.** Dans un cône pointe en bas, le volume se loge surtout en haut : une jauge graduée en hauteur ne se lit pas en volume.

## Exercice 6 — Maquette d'un carter au 1:4

**Difficulté : 4/5**

**Énoncé.** Un carter de réducteur est d'abord imprimé en résine à l'échelle 1:4, pour vérifier le montage avant l'usinage du carter définitif en aluminium.

![La maquette du carter en résine et le carter réel en aluminium, quatre fois plus grand ; une nervure mesure 18 mm sur la maquette et 72 mm sur le carter](img/thales-carter.svg)

1. Une nervure mesure 18 mm sur la maquette. Quelle est sa longueur réelle ?
2. La surface extérieure de la maquette est de 150 cm². Quelle surface faudra-t-il peindre sur le carter réel ?
3. La maquette pèse 60 g en résine (masse volumique 1,2 g/cm³). Quelle sera la masse du carter en aluminium (2,7 g/cm³) ?
4. Que peut valider la maquette, et que ne peut-elle pas valider ?

**Solution**

Pour passer de la maquette au réel, le facteur est $k = 4$.

1. **Longueur** : $\times\, k$.

   $$18 \times 4 = 72 \text{ mm}$$

2. **Aire** : $\times\, k^2 = 16$.

   $$150 \times 16 = 2\,400 \text{ cm}^2$$

3. **Volume** : $\times\, k^3 = 64$. Le volume de la maquette vaut

   $$V = \frac{60}{1{,}2} = 50 \text{ cm}^3$$

   Le carter réel a un volume de $50 \times 64 = 3\,200$ cm³, donc une masse de

   $$3\,200 \times 2{,}7 = 8\,640 \text{ g} \approx 8{,}6 \text{ kg}$$

4. **Ce que la maquette valide** : les formes, les proportions, l'encombrement et le montage (tout ce qui est une longueur ou un angle).

   **Ce qu'elle ne valide pas** : la masse (facteur $k^3$ et autre matière), les contraintes et la rigidité. Elles dépendent des sections ($k^2$) et des moments quadratiques ($k^4$), qui ne grandissent pas au même rythme que les charges.

::: demonstration

**Données.** Échelle 1:4, donc $k = 4$ de la maquette au réel ; nervure 18 mm ; surface 150 cm² ; maquette de 60 g en résine (1,2 g/cm³) ; aluminium 2,7 g/cm³.

**Raisonnement.** Démonstration directe : un agrandissement de rapport $k$ multiplie les longueurs par $k$, les aires par $k^2$ et les volumes par $k^3$.

Une longueur est multipliée par $k$ :

$$\ell = 18 \times 4 = 72$$

Une aire est multipliée par $k^2$ :

$$S = 150 \times 4^2 = 2\,400$$

Le volume de la maquette est sa masse divisée par sa masse volumique :

$$V = \frac{60}{1{,}2} = 50$$

Un volume est multiplié par $k^3$ :

$$V_{\text{réel}} = 50 \times 4^3 = 3\,200$$

La masse réelle est ce volume fois la masse volumique de l'aluminium :

$$m = 3\,200 \times 2{,}7 = 8\,640$$

**Conclusion.** Nervure de 72 mm, 2 400 cm² à peindre, carter de 3 200 cm³ et 8 640 g, soit environ 8,6 kg.

:::

```python run
k = 4
nervure, surface, masse_maquette = 18, 150, 60
volume = masse_maquette / 1.2
print(f"nervure réelle : {nervure * k} mm")
print(f"surface réelle : {surface * k**2} cm²")
print(f"volume réel : {volume * k**3:.0f} cm³, masse alu : {volume * k**3 * 2.7 / 1000:.2f} kg")
```

![Les facteurs k, k² et k³ en fonction de l'échelle k, de 1 à 4 : à k = 4, ils valent 4, 16 et 64](img/thales-graphe-ex3.svg)

**Sur le graphe.**

- **Départ.** Les trois courbes partent du même point (1 ; 1) : à l'échelle 1, rien ne change.
- **À $k = 4$.** Les longueurs sont multipliées par 4, les aires par 16 et les volumes par 64.
- **Interprétation.** Une maquette « légère » donne une idée très fausse de la masse réelle.

**Décision : la maquette sert à valider l'encombrement et le montage ; on prévoit un carter réel d'environ 8,6 kg (3 200 cm³ d'aluminium, plus les surépaisseurs d'usinage) et le calcul de résistance se fait sur les cotes réelles, jamais sur la maquette.**

## Exercice 7 — Régler la hauteur d'un chevalet (exercice pivot : contrôle de montage)

**Difficulté : 5/5**

**Énoncé.** Un chevalet en A sert à poser des tubes à couper. Ses deux pieds $[SA]$ et $[SB]$ mesurent 1,3 m et sont articulés au sommet $S$, où l'on pose le tube. Au sol, les pieds sont écartés de $AB = 1$ m.

Une entretoise horizontale $[MN]$ les relie, fixée à $SM = SN = 0{,}52$ m du sommet. Le plan demande une hauteur de 1 200 mm à ± 5 mm.

![Exercice 7, le chevalet en A (schéma) : deux pieds SA et SB de 1,3 m articulés au sommet S, où l'on pose un tube ; pieds écartés de AB = 1 m au sol ; entretoise horizontale MN fixée à SM = SN = 0,52 m du sommet ; le plan demande une hauteur de 1 200 mm à ± 5 mm](img/thales-chevalet.svg)

**Rappel.** Le [théorème de Pythagore](pythagore-controle-equerre.md) : dans un triangle rectangle, le carré de l'hypoténuse est la somme des carrés des deux autres côtés. Ici, la hauteur issue de $S$ coupe le chevalet en deux triangles rectangles, d'hypoténuse un pied de 1,3 m et de base la moitié de $AB$.

1. Calculer la hauteur $h$ du chevalet. Respecte-t-elle le plan ?
2. Avec le théorème de Thalès dans le triangle $SAB$, calculer la longueur de l'entretoise et sa hauteur au-dessus du sol.
3. Au montage, l'entretoise livrée mesure 0,42 m, les trous des pieds restant à 0,52 m de $S$. Quel écartement $AB$ et quelle hauteur obtient-on ?
4. Le chevalet est-il conforme ? Que faut-il faire ?

**Solution**

1. **Hauteur.** La hauteur partage le chevalet en deux triangles rectangles de côtés 0,5 m et $h$, d'hypoténuse 1,3 m : $h = \sqrt{1{,}3^2 - 0{,}5^2} = \sqrt{1{,}44} = 1{,}2$ m. C'est la cote du plan.
2. **Entretoise.** $(MN)$ est horizontale comme $(AB)$, donc parallèle. Le rapport vaut $SM / SA = 0{,}52 / 1{,}3 = 0{,}4$, d'où $MN = 0{,}4 \times 1 = 0{,}4$ m. Elle est à $0{,}4 \times 1{,}2 = 0{,}48$ m sous $S$, soit à 0,72 m du sol.
3. **Entretoise de 0,42 m.** Le rapport reste 0,4, donc $AB = 0{,}42 / 0{,}4 = 1{,}05$ m. La demi-base vaut 0,525 m, et $h = \sqrt{1{,}3^2 - 0{,}525^2} \approx 1{,}189$ m.
4. **Non conforme.** Le chevalet perd environ 11 mm, plus que les 5 mm tolérés : il faut une entretoise de 400 mm.

::: demonstration

**Données.** $SA = SB = 1{,}3$ m ; $AB = 1$ m ; $SM = SN = 0{,}52$ m ; $(MN)$ horizontale ; entretoise livrée : 0,42 m ; tolérance : $1\,200 \pm 5$ mm.

**On cherche.** La hauteur $h$, la longueur et la hauteur de l'entretoise, puis l'effet d'une entretoise de 0,42 m.

**Raisonnement.** Démonstration directe : le théorème de Pythagore dans le demi-chevalet, puis le théorème de Thalès dans le triangle $SAB$ coupé par la parallèle $(MN)$.

**Étape 1, la hauteur.** Le triangle $SAB$ est isocèle en $S$ : sa hauteur issue de $S$ tombe au milieu $H$ de $[AB]$, avec $AH = 0{,}5$ m. Le triangle $SHA$ est rectangle en $H$ ; d'après le théorème de Pythagore :

$$SH^2 = SA^2 - AH^2 = 1{,}69 - 0{,}25 = 1{,}44$$

On en déduit $h = SH = \sqrt{1{,}44} = 1{,}2$ m, la cote du plan.

**Étape 2, le rapport de Thalès.** $M \in [SA]$, $N \in [SB]$, et $(MN) \parallel (AB)$, toutes deux horizontales. D'après le théorème de Thalès :

$$\frac{SM}{SA} = \frac{MN}{AB} = \frac{0{,}52}{1{,}3} = 0{,}4$$

**Étape 3, l'entretoise.** On multiplie par 0,4 : $MN = 0{,}4 \times 1 = 0{,}4$ m. La parallèle coupe aussi la hauteur au même rapport : $MN$ est à $0{,}4 \times 1{,}2 = 0{,}48$ m sous $S$, donc à $1{,}2 - 0{,}48 = 0{,}72$ m du sol.

**Étape 4, l'entretoise de 0,42 m.** Les trous restent à 0,52 m de $S$, donc le rapport vaut toujours 0,4. Le théorème de Thalès donne le nouvel écartement :

$$AB = \frac{MN}{0{,}4} = \frac{0{,}42}{0{,}4} = 1{,}05 \text{ m}$$

La demi-base vaut 0,525 m ; on applique de nouveau le théorème de Pythagore :

$$h^2 = 1{,}69 - 0{,}525^2 = 1{,}69 - 0{,}275\,625 = 1{,}414\,375$$

On en déduit $h \approx 1{,}189\,3$ m, soit $1\,200 - 1\,189{,}3 \approx 10{,}7$ mm de moins.

**Conclusion.** Avec l'entretoise de 0,4 m, le chevalet mesure exactement 1,2 m et l'entretoise passe à 0,72 m du sol. Avec 0,42 m, les pieds s'écartent à 1,05 m et le chevalet s'abaisse d'environ 11 mm : il sort de la tolérance de ± 5 mm.

:::

```python run
from math import sqrt

LEG = 1.3             # m, SA = SB
BASE = 1.0            # m, AB on the plan
HOLE = 0.52           # m, SM = SN
DELIVERED = 0.42      # m, brace delivered
TARGET = 1200         # mm, height on the plan
TOLERANCE = 5         # mm


def height(base):
    return sqrt(LEG ** 2 - (base / 2) ** 2)


ratio = HOLE / LEG
nominal = height(BASE)
print(f"h = {nominal:.3f} m ; rapport = {ratio:.2f} ; MN = {ratio * BASE:.2f} m".replace(".", ","))
print(f"entretoise à {nominal * (1 - ratio):.2f} m du sol".replace(".", ","))
spread = DELIVERED / ratio
actual = height(spread)
gap = TARGET - actual * 1000
print(f"avec {DELIVERED} m : AB = {spread:.2f} m, h = {actual:.4f} m, écart = {gap:.1f} mm".replace(".", ","))
print("conforme" if abs(gap) <= TOLERANCE else "non conforme")
```

![Exercice 7, résultats à l'échelle : avec AB = 1 m (bleu), hauteur h = √(1,3² − 0,5²) = 1,2 m, rapport SM/SA = 0,4, entretoise MN = 0,4 m à 0,72 m du sol ; avec une entretoise de 0,42 m (orange), les pieds s'écartent à AB = 1,05 m et la hauteur tombe à 1,189 m, 11 mm plus bas](img/thales-chevalet-graphe.svg)

**Sur le graphe.**

- **Chevalet bleu.** Pieds de 1,3 m, base de 1 m : la hauteur vaut 1,2 m, en tirets violets.
- **Entretoise verte.** Elle mesure 0,4 m, réduction de rapport 0,4 de la base, à 0,72 m du sol.
- **Contour orange.** Avec 0,42 m, la base passe à 1,05 m : les pieds s'ouvrent et le sommet descend.
- **Interprétation.** 2 cm de trop sur l'entretoise donnent 5 cm d'écartement en plus et 11 mm de hauteur en moins.

**Décision : le chevalet monté avec l'entretoise de 0,42 m est refusé (1 189 mm, hors de 1 200 ± 5 mm). On recoupe l'entretoise à 400 mm, ce qui rétablit 1 200 mm et place l'entretoise à 0,72 m du sol.**

# Ce qu'il faut retenir

- Si $(MN) \parallel (BC)$, un seul rapport $k$ relie les deux triangles :
  - $\boldsymbol{\dfrac{AM}{AB} = \dfrac{AN}{AC} = \dfrac{MN}{BC} = k}$
- Réciproque : des rapports égaux (points dans le même ordre) prouvent le parallélisme :
  - $\boldsymbol{\dfrac{AM}{AB} = \dfrac{AN}{AC} \Rightarrow (MN) \parallel (BC)}$
- Changement d'échelle de facteur $k$ :
  - $\boldsymbol{\text{longueurs} \times k}$
  - $\boldsymbol{\text{aires} \times k^2}$
  - $\boldsymbol{\text{volumes} \times k^3}$
- Image mentale : deux triangles emboîtés, le petit est la photo réduite du grand.
- En GMP : mesurer l'inaccessible avec un étalon, maquettes et plans à l'échelle, contrôle de parallélisme.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Mesurer une hauteur inaccessible | étalon + rapport des ombres | Exemple travaillé |
| Calculer une longueur dans des triangles emboîtés | $\frac{AM}{AB} = \frac{AN}{AC} = \frac{MN}{BC}$ | Exercice 1 |
| Calculer dans la configuration papillon | mêmes rapports, de part et d'autre du point commun | Exercice 4 |
| Prouver que deux droites sont parallèles | réciproque : comparer les rapports | Exercice 2 |
| Trouver une hauteur sur une droite inclinée | petit triangle semblable au grand | Exercice 3 |
| Passer d'une maquette au réel | longueurs $\times k$, aires $\times k^2$, volumes $\times k^3$ | Exercices 5 et 6 |
| Contrôler une cote de montage | Thalès pour les pièces, Pythagore pour la hauteur | Exercice 7 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Théorème de Thalès : tout le cours en vidéo](https://youtu.be/puuHhlf0jAQ)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer une longueur avec le théorème de Thalès](https://youtu.be/zP16D2Zrv1A)
- [YouTube — théorème de Thalès, 3ème](https://www.youtube.com/results?search_query=th%C3%A9or%C3%A8me+de+thal%C3%A8s+3%C3%A8me+cours)
- [YouTube — réciproque du théorème de Thalès](https://www.youtube.com/results?search_query=r%C3%A9ciproque+th%C3%A9or%C3%A8me+de+thal%C3%A8s)
- [YouTube — agrandissement, réduction, aires et volumes](https://www.youtube.com/results?search_query=agrandissement+r%C3%A9duction+aires+volumes+3%C3%A8me)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
