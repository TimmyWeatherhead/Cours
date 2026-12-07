---
titre: Le théorème de Thalès : proportions et mises à l'échelle
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, thalès, triangles semblables, réduction, agrandissement, réciproque]
ordre: 2
resume: Deux droites parallèles découpent des triangles emboîtés dont tous les côtés sont dans le même rapport k. Un étalon suffit alors pour mesurer l'inaccessible, et une maquette à l'échelle k multiplie les longueurs par k, les aires par k² et les volumes par k³.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Vient de** : [Pythagore](pythagore-controle-equerre.md) · [proportionnalité](../fil-1-linearite/proportionnalite-fonctions.md) (fil 1) · **Sert à** : [repères et vecteurs](reperes-vecteurs.md) (colinéarité), [produit scalaire](produit-scalaire.md) (projection), [géométrie dans l'espace](geometrie-espace.md), [torseurs et statique](torseurs-statique.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 10 du 5 mars 2026) · espace et géométrie : théorème de Thalès et sa réciproque, triangles semblables, agrandissement et réduction (effet sur les longueurs, les aires et les volumes)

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

## Exercice 1 — Calculer avec Thalès, prouver avec la réciproque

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

## Exercice 2 — Hauteur d'un câble de portique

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

## Exercice 3 — Maquette d'un carter au 1:4 (exercice pivot : prototypage)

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
| Calculer une longueur dans des triangles emboîtés | $\frac{AM}{AB} = \frac{AN}{AC} = \frac{MN}{BC}$ | Les formules |
| Prouver que deux droites sont parallèles | réciproque : comparer les rapports | Exercice 1 |
| Trouver une hauteur sur une droite inclinée | petit triangle semblable au grand | Exercice 2 |
| Passer d'une maquette au réel | longueurs $\times k$, aires $\times k^2$, volumes $\times k^3$ | Exercice 3 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Théorème de Thalès : tout le cours en vidéo](https://youtu.be/puuHhlf0jAQ)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer une longueur avec le théorème de Thalès](https://youtu.be/zP16D2Zrv1A)
- [YouTube — théorème de Thalès, 3ème](https://www.youtube.com/results?search_query=th%C3%A9or%C3%A8me+de+thal%C3%A8s+3%C3%A8me+cours)
- [YouTube — réciproque du théorème de Thalès](https://www.youtube.com/results?search_query=r%C3%A9ciproque+th%C3%A9or%C3%A8me+de+thal%C3%A8s)
- [YouTube — agrandissement, réduction, aires et volumes](https://www.youtube.com/results?search_query=agrandissement+r%C3%A9duction+aires+volumes+3%C3%A8me)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
