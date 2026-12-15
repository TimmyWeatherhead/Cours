---
id: Timmy-MAT-GEO-CBAS-001
titre: Changement de base : multiplier par eⁱᶿ, c'est tourner
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, complexes, rotation, base, trigonométrie, matrices, repère pièce, fao]
ordre: 7
resume: Une base, c'est deux flèches ; changer de base, c'est tourner la boussole, pas le point. Multiplier par i fait un quart de tour, multiplier par eⁱᶿ tourne de θ, et les arguments s'additionnent. C'est le calcul qui relie les cotes de la pièce aux cotes de la machine quand la pièce est posée de travers.
---

> **Fil rouge 2 (géométrie & vecteurs)** et **3 (trigonométrie)** · **Vient de** : [matrices et rotations](matrices-rotations.md) · [repères et vecteurs](reperes-vecteurs.md) · [nombres complexes](../fil-3-trigonometrie/nombres-complexes.md) · [cercle trigonométrique](../fil-3-trigonometrie/radians-cercle-trigo.md) · **Sert à** : [torseurs et statique](torseurs-statique.md), [algèbre linéaire](algebre-lineaire.md), changements de repère en FAO et robotique (BUT)

> **Programme officiel** · Programme de mathématiques expertes de terminale générale (BO spécial n° 8 du 25 juillet 2019) · nombres complexes, point de vue géométrique : image d'un nombre complexe, affixe, module et arguments, ensemble 𝕌 des complexes de module 1 ; nombres complexes et trigonométrie : notation e^{iθ}, forme exponentielle, formules d'Euler et de Moivre ; utilisation en géométrie : interprétation géométrique du module et d'un argument, calcul d'angles et de longueurs ; la rotation z ↦ e^{iθ} z n'y est pas nommée : les changements de repère en sont un prolongement

# Ce que la notion représente

## Une base, c'est deux flèches

<!-- zone-niveau base-deux-fleches : Seconde → Terminale -->
::: niveau Seconde
Pour lire les coordonnées d'un point, on choisit deux vecteurs $\vec{e}_1$ et $\vec{e}_2$ de norme 1, qui forment un angle droit : c'est une **base orthonormée**. Le point $M$ de coordonnées $(2 \,; 1)$ s'obtient en partant de l'origine, en avançant 2 fois selon $\vec{e}_1$, puis 1 fois selon $\vec{e}_2$ :

$$\overrightarrow{OM} = 2\,\vec{e}_1 + 1\,\vec{e}_2$$

:::

::: niveau Première
Une **base orthonormée** est formée de deux vecteurs $\vec{e}_1$ et $\vec{e}_2$ de norme 1 et orthogonaux, c'est-à-dire de produit scalaire nul : $\vec{e}_1 \cdot \vec{e}_2 = 0$. Les coordonnées $(x \,; y)$ d'un point $M$ disent combien de fois avancer selon chaque vecteur : $\overrightarrow{OM} = x\,\vec{e}_1 + y\,\vec{e}_2$. La base donne les directions de lecture.
:::

::: niveau Terminale
Pour lire les coordonnées d'un point, il faut une **base** : deux flèches de longueur 1, perpendiculaires, $\vec{e}_1$ et $\vec{e}_2$. Les coordonnées $(x \,; y)$ disent combien de fois avancer selon $\vec{e}_1$, puis selon $\vec{e}_2$. Une base est une **boussole** : elle donne les directions de lecture.
:::

::: facile
Une **base** est faite de 2 flèches.
Ces flèches ont une longueur égale à 1.
Elles forment un angle droit.
Les coordonnées disent combien de fois avancer sur chaque flèche.
:::

## Changer de base : le point reste, la lecture change

Sur une fraiseuse, la machine a sa base (axes X et Y de la table). Une pièce posée de travers a la sienne, tournée d'un angle $\theta$.

Un trou de la pièce est **un seul point physique**, mais il a deux jeux de coordonnées : celles du dessin de la pièce et celles de la machine. Changer de base, c'est passer de l'un à l'autre, sans bouger le trou.

::: facile
Une pièce est posée de travers sur la machine.
Un trou de la pièce reste au même endroit.
La machine et le dessin donnent 2 adresses différentes pour ce trou.
On passe d'une adresse à l'autre : c'est un **changement de base**.
:::

## Le nombre i est un quart de tour

<!-- zone-niveau i-quart-de-tour : Seconde → Terminale -->
::: niveau Seconde
Prenons la règle « le vecteur $(x \,; y)$ devient $(-y \,; x)$ ». Le vecteur $(1 \,; 2)$ devient $(-2 \,; 1)$. Par le théorème de Pythagore, les deux vecteurs ont la même norme :

$$\sqrt{1^2 + 2^2} = \sqrt{(-2)^2 + 1^2} = \sqrt{5}$$

La distance entre les deux extrémités vaut $\sqrt{(1 - (-2))^2 + (2 - 1)^2} = \sqrt{10}$, et $\left(\sqrt{5}\right)^2 + \left(\sqrt{5}\right)^2 = 10$ : par la réciproque du théorème de Pythagore, l'angle en $O$ est droit. La flèche a tourné d'un **quart de tour**, soit 90°. En Terminale, dans l'option mathématiques expertes, cette règle s'écrit avec les nombres complexes : c'est la multiplication par $i$.
:::

::: niveau Première
La règle « $(x \,; y)$ devient $(-y \,; x)$ » envoie $(1 \,; 2)$ sur $(-2 \,; 1)$. Les deux vecteurs ont la même norme $\sqrt{5}$, et leur produit scalaire est nul : ils sont orthogonaux.

$$1 \times (-2) + 2 \times 1 = 0$$

La règle fait donc **tourner de 90°**. En Terminale, dans l'option mathématiques expertes, elle s'écrit avec les nombres complexes : c'est la multiplication par $i$.
:::

::: niveau Terminale
Dans le plan complexe, le point $(x \,; y)$ s'écrit $z = x + iy$. Multiplier par $i$ envoie $1$ sur $i$ (la flèche horizontale devient verticale), puis $i$ sur $i^2 = -1$ (encore un quart de tour). Multiplier par $i$, c'est **tourner de 90°**.
:::

::: facile
On écrit un point comme un nombre complexe : $z = x + iy$.
On multiplie par $i$.
Le point tourne d'un **quart de tour**, soit 90°.
:::

## Multiplier par eⁱᶿ : tourner de θ

<!-- zone-niveau tourner-de-theta : Seconde → Terminale -->
::: niveau Seconde
Faisons tourner $\vec{e}_1$, de norme 1, d'un angle de 30°. Sa flèche devient l'hypoténuse d'un triangle rectangle : le côté adjacent vaut $\cos 30° \approx 0{,}866$ et le côté opposé $\sin 30° = 0{,}5$. Donc $\vec{e}_1$ arrive en $\approx (0{,}866 \,; 0{,}5)$, toujours à la distance 1 de l'origine.

Tourner de 20°, puis de 40°, revient à tourner de 60° : les angles s'ajoutent.
:::

::: niveau Première
Le point du [cercle trigonométrique](../fil-3-trigonometrie/radians-cercle-trigo.md) associé au réel $\theta$ a pour coordonnées $(\cos\theta \,; \sin\theta)$. Une rotation d'angle $\theta$ envoie $\vec{e}_1 = (1 \,; 0)$ sur ce point ; pour $\theta = 30°$, on obtient $\approx (0{,}866 \,; 0{,}5)$. La norme ne change pas, car $\cos^2\theta + \sin^2\theta = 1$.

Enchaîner deux rotations revient à **additionner les angles** : 20° puis 40° donnent 60°. En Terminale, dans l'option mathématiques expertes, ce calcul s'écrit en une multiplication par le nombre complexe $e^{i\theta}$.
:::

::: niveau Terminale
Le complexe $e^{i\theta} = \cos\theta + i\sin\theta$ est le point du [cercle trigonométrique](../fil-3-trigonometrie/radians-cercle-trigo.md) à l'angle $\theta$. Multiplier par lui fait tourner de $\theta$ sans rien allonger : son module vaut 1.

Comme les arguments s'additionnent, enchaîner deux rotations revient à **additionner les angles**. C'est exactement la [matrice de rotation](matrices-rotations.md), écrite en une seule multiplication.
:::

```mermaid
flowchart TB
    B["Base de la pièce,<br/>tournée de θ"] --> Z["Point lu dans la pièce :<br/>z = x + iy"]
    Z --> M["× eⁱᶿ"]
    M --> W["Même point lu<br/>dans la machine : z′"]
    W --> N["× e⁻ⁱᶿ :<br/>retour à la pièce"]
    R["Matrice R(θ) :<br/>le même calcul"] --> M
```

> **À retenir** : une base = deux flèches. Changer de base, c'est tourner la boussole, pas le point. **Multiplier par $e^{i\theta}$, c'est tourner de $\theta$.**

::: facile
Le nombre $e^{i\theta}$ est sur le cercle de rayon 1.
On multiplie un point par $e^{i\theta}$.
Le point tourne de l'angle $\theta$.
Sa distance au centre reste la même.
:::

# Les formules

## La base tournée et le changement de coordonnées

La base de la pièce est la base de la machine tournée de $\theta$ :

$$\vec{e}_1\,' = e^{i\theta} \times 1 = \cos\theta + i\sin\theta \qquad \vec{e}_2\,' = e^{i\theta} \times i = -\sin\theta + i\cos\theta$$

Un point de coordonnées $(x \,; y)$ dans la base de la pièce vaut $x\,\vec{e}_1\,' + y\,\vec{e}_2\,' = (x + iy)\,e^{i\theta}$. Ses coordonnées machine sont donc :

$$z' = z \cdot e^{i\theta}$$

$$x' = x\cos\theta - y\sin\theta \qquad y' = x\sin\theta + y\cos\theta$$

Et pour revenir de la machine à la pièce :

$$z = z' \cdot e^{-i\theta}$$

**Ce que cela représente.**

- **Données.** Sur le dessin, $\theta = 30°$ ; le point $M$ a pour coordonnées $(2 \,; 1)$ dans la base de la pièce (flèches orange).
- **Méthode.** On le lit dans la base de la machine (flèches grises) :

  $$z' \approx (2 + i)(0{,}866 + 0{,}5\,i) = (1{,}732 - 0{,}5) + (1 + 0{,}866)\,i$$

- **Résultat.** $z' \approx 1{,}232 + 1{,}866\,i$.
- **Interprétation.** Le point n'a pas bougé : seules les directions de lecture ont changé.

![Les axes de la machine et ceux de la pièce tournés de 30° ; le point M se lit (2 ; 1) en avançant de 2 sur e₁′ puis de 1 sur e₂′, et ≈ (1,232 ; 1,866) dans les axes de la machine](img/cb-base.svg)

## Le nombre i, quart de tour

$$i \times 1 = i \qquad i \times i = -1 \qquad i\,(x + iy) = -y + ix$$

**Ce que cela représente.**

- **Données.** Sur le dessin, les quatre points $1$, $i$, $-1$, $-i$ du cercle unité, et le point $1 + 2i$.
- **Méthode.** On multiplie par $i$ : $i\,(1 + 2i) = i + 2i^2 = -2 + i$.
- **Résultat.** $\lvert -2 + i \rvert = \lvert 1 + 2i \rvert = \sqrt{5}$ : le point est à la même distance de l'origine.
- **Interprétation.** C'est le même point tourné de 90° : les quatre points du cercle se suivent par quarts de tour.

![Le cercle unité et les points 1, i, −1, −i reliés par des quarts de tour ; le point 1 + 2i et son image −2 + i après multiplication par i, à angle droit](img/cb-i.svg)

## Les arguments s'additionnent

$$r_1 e^{i\theta_1} \times r_2 e^{i\theta_2} = r_1 r_2\, e^{i(\theta_1 + \theta_2)}$$

Multiplier par $r\,e^{i\theta}$ allonge de $r$ et tourne de $\theta$.

**Ce que cela représente.**

- **Données.** Sur le dessin, $z_1 = 2\,e^{i\,20°}$ et $z_2 = 1{,}5\,e^{i\,40°}$.
- **Méthode.** On multiplie les modules et on additionne les arguments : $2 \times 1{,}5 = 3$ et $20° + 40° = 60°$.
- **Résultat.** $z_1 z_2 = 3\,e^{i\,60°} \approx 1{,}5 + 2{,}598\,i$.
- **Interprétation.** Multiplier par $z_2$ allonge de 1,5 et tourne de 40°.

![Les flèches z₁ (module 2, angle 20°), z₂ (module 1,5, angle 40°) et leur produit (module 3, angle 60°)](img/cb-produit.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $z = x + iy$ | le point lu dans la base de la pièce | cote du dessin de définition |
| $e^{i\theta}$ | opérateur de rotation, module 1 | pièce posée à $\theta$ sur la table |
| $z' = z\,e^{i\theta}$ | le même point lu dans la base de la machine | cote à programmer |
| $e^{-i\theta}$ | opération inverse | relire un palpage dans le repère pièce |
| $\lvert z' \rvert = \lvert z \rvert$ | la rotation conserve les distances | contrôle de cohérence d'un calcul |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    C["Cercle trigo,<br/>complexes (fil 3)"] --> B["Changement de base<br/>par eⁱᶿ"]
    M["Matrices :<br/>R(θ)"] --> B
    B --> T["Torseurs :<br/>changer de point,<br/>de repère"]
    B --> F["FAO, robotique :<br/>repère pièce et machine"]
```

Le chapitre [matrices et rotations](matrices-rotations.md) tournait les vecteurs avec $R(\theta)$ ; ici, le même geste s'écrit en **une multiplication complexe**. Les formules $x' = x\cos\theta - y\sin\theta$ et $y' = x\sin\theta + y\cos\theta$ sont exactement les lignes de $R(\theta)\,\vec{v}$.

Les complexes sont plus rapides en 2D ; en 3D, ils ne suffisent plus et on revient aux matrices $3 \times 3$ de l'[algèbre linéaire](algebre-lineaire.md). Les [torseurs](torseurs-statique.md) utilisent ces changements de repère pour écrire un même effort dans plusieurs repères.

# Exemple travaillé

**Le repère pièce est tourné de 90° par rapport au repère machine (mêmes origines). Un trou est coté $z = 3 + 2i$ dans le repère pièce. Quelles sont ses cotes machine ?**

**Étape 1, l'opérateur de rotation.**

$$e^{i\,90°} = \cos 90° + i\sin 90° = i$$

**Étape 2, multiplier.**

$$z' = (3 + 2i) \times i = 3i + 2i^2 = -2 + 3i$$

**Étape 3, vérifier avec les formules réelles.**

$$x' = 3\cos 90° - 2\sin 90° = -2 \qquad y' = 3\sin 90° + 2\cos 90° = 3$$

Le trou est aux cotes machine $(-2 \,; 3)$, à la même distance de l'origine : $\sqrt{9 + 4} = \sqrt{13}$ dans les deux repères.

![Le repère machine et le repère pièce tourné de 90° ; le trou se lit (3 ; 2) sur les axes de la pièce et (−2 ; 3) sur ceux de la machine](img/cb-graphe-ex.svg)

**Sur le graphe.**

- **Axes de la pièce (orange).** On avance de 3 sur $x$ pièce (qui pointe vers le haut), puis de 2 sur $y$ pièce (qui pointe vers la gauche).
- **Axes de la machine.** Ils lisent le même trou en $(-2 \,; 3)$.
- **Interprétation.** Un seul point, deux lectures, à la même distance $\sqrt{13}$ de l'origine.

# Pièges classiques

> **Piège classique** : se tromper de sens. $z' = z\,e^{i\theta}$ passe de la base de la pièce (tournée de $+\theta$) à la base de la machine. Pour l'autre sens, on multiplie par $e^{-i\theta}$ ; multiplier encore par $e^{i\theta}$ doublerait l'angle. Test rapide : avec $\theta = 90°$, le point $(1 \,; 0)$ de la pièce doit donner $\vec{e}_1\,' = (0 \,; 1)$ dans la machine.

> **Piège n°2** : confondre degrés et radians. Dans $e^{i\theta}$, l'angle s'écrit en radians ($30° = \pi/6$), et une calculatrice réglée en radians donne $\cos 30 \approx 0{,}154$, pas $\cos 30° \approx 0{,}866$.

> **Piège n°3** : oublier l'origine. Si l'origine de la pièce n'est pas celle de la machine, il faut aussi **ajouter le décalage** : $z' = z\,e^{i\theta} + z_O$. Et dans l'autre sens, on retire d'abord le décalage, puis on tourne : $z = (z' - z_O)\,e^{-i\theta}$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Un quart de tour avec i

**Difficulté : 1/5**

Sur un plan de pièce, un repère est placé au centre $O$ d'un plateau. Un point a pour affixe $z = 4 + i$, en cm.

1. Calculer $i\,z$ et placer le point obtenu.
2. Calculer $i^2 z$ et dire quel mouvement il représente.
3. Vérifier que les trois points sont à la même distance de $O$.

**Solution**

1. **Quart de tour.** $i\,z = 4i + i^2 = -1 + 4i$ : le point a tourné de 90° autour de $O$.
2. **Demi-tour.** $i^2 z = -z = -4 - i$ : deux quarts de tour font un demi-tour.
3. **Distance.** $\lvert z \rvert = \lvert iz \rvert = \lvert -z \rvert = \sqrt{16 + 1} = \sqrt{17} \approx 4{,}12$ cm.

::: demonstration

**Données.** $z = 4 + i$ ; $i^2 = -1$.

**On cherche.** Les affixes $iz$ et $i^2 z$, puis leurs modules.

**Raisonnement.** Démonstration directe : on développe les produits en utilisant $i^2 = -1$.

**Étape 1.** On distribue : $i \times (4 + i) = 4i + i^2 = 4i - 1$, soit $iz = -1 + 4i$.

**Étape 2.** On multiplie encore par $i$ : $i \times (-1 + 4i) = -i + 4i^2 = -4 - i$, qui est bien $-z$.

**Étape 3.** Les modules valent $\sqrt{4^2 + 1^2}$, $\sqrt{(-1)^2 + 4^2}$ et $\sqrt{(-4)^2 + (-1)^2}$, tous égaux à $\sqrt{17}$.

**Conclusion.** Multiplier par $i$ tourne le point de 90° sans changer sa distance à $O$, $\sqrt{17} \approx 4{,}12$ cm ; deux fois, c'est un demi-tour.

:::

```python run
POINT = 4 + 1j   # cm, affix z



def show(w):
    """Algebraic form a + bi of a complex number."""
    sign = "+" if w.imag >= 0 else "−"
    return f"{w.real:g} {sign} {abs(w.imag):g}i"


quarter = 1j * POINT
half = 1j * quarter
print("iz =", show(quarter))
print("i²z =", show(half))
print("modules :", " ; ".join(f"{abs(w):.2f}".replace(".", ",") for w in (POINT, quarter, half)))
```

![Exercice 1 : le point z = 4 + i (en cm) ; multiplier par i le fait tourner d'un quart de tour autour de O : iz = −1 + 4i ; multiplier encore par i donne i²z = −z = −4 − i, un demi-tour ; les trois points sont à la distance √17 ≈ 4,12 de O](img/cb-quart-tour.svg)

**Sur le graphe.**

- **Flèches.** La flèche bleue $z$ tourne d'un quart de tour (verte), puis d'un autre (violette).
- **Cercle.** Les trois pointes restent sur le cercle de rayon $\sqrt{17}$.
- **Interprétation.** Multiplier par $i$ ne déforme rien : c'est une rotation pure de 90°.

## Exercice 2 — Puissances : allonger et tourner

**Difficulté : 2/5**

1. Mettre $z = 1 + i\sqrt{3}$ sous forme exponentielle.
2. En déduire $z^4$ sous forme exponentielle, puis algébrique.
3. Interpréter géométriquement le passage de $z$ à $z^4$.

**Solution**

1. **Module et argument.**

   $$r = \sqrt{1 + 3} = 2 \qquad \cos\theta = \frac{1}{2},\ \sin\theta = \frac{\sqrt{3}}{2} \quad \Rightarrow \quad \theta = \frac{\pi}{3}$$

   $$z = 2\,e^{i\pi/3}$$

2. **Puissance 4.** Les modules se multiplient, les arguments s'additionnent :

   $$z^4 = 2^4\,e^{i\,4\pi/3} = 16\left(-\frac{1}{2} - i\,\frac{\sqrt{3}}{2}\right) = -8 - 8\sqrt{3}\,i \approx -8 - 13{,}86\,i$$

3. **Interprétation.** À chaque multiplication par $z$, la flèche est allongée de 2 et tournée de 60° : après quatre, elle est 16 fois plus longue et tournée de 240°.

::: demonstration

**Données.** $z = 1 + i\sqrt{3}$.

**Raisonnement.** Démonstration directe : le module et un argument donnent la forme exponentielle, puis la formule de Moivre donne $z^4$.

On calcule le module :

$$\lvert z \rvert = \sqrt{1^2 + \left(\sqrt{3}\right)^2} = \sqrt{4} = 2$$

On divise la partie réelle et la partie imaginaire par le module :

$$\cos\theta = \frac{1}{2} \qquad \sin\theta = \frac{\sqrt{3}}{2}$$

Ce sont le cosinus et le sinus de $\frac{\pi}{3}$ ; on en déduit la forme exponentielle :

$$z = 2\,e^{i\pi/3}$$

Par la formule de Moivre, le module est élevé à la puissance 4 et l'argument multiplié par 4 :

$$z^4 = 2^4\,e^{i\,4\pi/3} = 16\,e^{i\,4\pi/3}$$

On remplace $\cos\frac{4\pi}{3} = -\frac{1}{2}$ et $\sin\frac{4\pi}{3} = -\frac{\sqrt{3}}{2}$ :

$$z^4 = 16\left(-\frac{1}{2} - i\,\frac{\sqrt{3}}{2}\right) = -8 - 8\sqrt{3}\,i$$

**Conclusion.** $z = 2\,e^{i\pi/3}$ et $z^4 = 16\,e^{i\,4\pi/3} = -8 - 8\sqrt{3}\,i \approx -8 - 13{,}86\,i$.

:::

```python run
import cmath
import math

z = 1 + 1j * math.sqrt(3)
modulus, argument = cmath.polar(z)
argument_degrees = math.degrees(argument)
z_power_4 = z**4
print(f"module {modulus:.0f}, argument {argument_degrees:.0f}° ; "
      f"z⁴ = {z_power_4.real:.2f} {z_power_4.imag:+.2f} i")
```

![Les points z, z², z³, z⁴ en spirale : modules 2, 4, 8, 16 et angles 60°, 120°, 180°, 240°](img/cb-graphe-ex1.svg)

**Sur le graphe.**

- **Spirale.** Chaque flèche est deux fois plus longue que la précédente et tournée de 60° de plus.
- **Points.** $z^3 = 8\,e^{i\pi} = -8$ tombe sur l'axe réel négatif ; $z^4 \approx (-8 \,; -13{,}86)$ est sous l'axe.
- **Interprétation.** Élever à la puissance 4, c'est allonger quatre fois de 2 et tourner quatre fois de 60°.

## Exercice 3 — Enchaîner deux rotations

**Difficulté : 3/5**

Une pince de robot tourne de 45°, puis de $-75°$. Un point de la pince est en $z = 5\,e^{i\,20°}$. Où arrive-t-il ? Quelle rotation unique donne le même résultat ?

**Solution**

Deux multiplications successives ; les arguments s'additionnent :

$$z'' = z \cdot e^{i\,45°} \cdot e^{-i\,75°} = 5\,e^{i\,(20° + 45° - 75°)} = 5\,e^{-i\,10°}$$

Le point reste à 5 de l'origine et arrive à l'angle $-10°$, soit $\approx (4{,}924 \,; -0{,}868)$. Une seule rotation de $45° - 75° = -30°$ donne le même résultat.

::: demonstration

**Données.** $z = 5\,e^{i\,20°}$ ; rotations de $45°$ puis de $-75°$.

**Raisonnement.** Démonstration directe : chaque rotation multiplie par $e^{i\theta}$, et les arguments s'additionnent.

Tourner, c'est multiplier par $e^{i\theta}$ ; on enchaîne les deux multiplications :

$$z'' = 5\,e^{i\,20°} \times e^{i\,45°} \times e^{-i\,75°}$$

Les arguments s'additionnent :

$$z'' = 5\,e^{i\,(20° + 45° - 75°)} = 5\,e^{-i\,10°}$$

On revient à la forme algébrique avec $\cos 10° \approx 0{,}9848$ et $\sin 10° \approx 0{,}1736$ :

$$z'' = 5\cos 10° - 5\,i\sin 10° \approx 4{,}924 - 0{,}868\,i$$

Les deux rotations se combinent en une seule, d'angle :

$$45° + (-75°) = -30°$$

**Conclusion.** Le point arrive en $5\,e^{-i\,10°} \approx 4{,}924 - 0{,}868\,i$ ; une rotation unique de $-30°$ donne le même résultat.

:::

```python run
import cmath
import math

MODULUS = 5
START_DEGREES = 20
FIRST_TURN_DEGREES = 45
SECOND_TURN_DEGREES = -75

z = cmath.rect(MODULUS, math.radians(START_DEGREES))
after_first = z * cmath.exp(1j * math.radians(FIRST_TURN_DEGREES))
after_second = after_first * cmath.exp(1j * math.radians(SECOND_TURN_DEGREES))
final_degrees = math.degrees(cmath.phase(after_second))
print(f"arrivée : {after_second.real:.3f} {after_second.imag:+.3f} i ; "
      f"angle {final_degrees:.0f}°")
```

![Le cercle de rayon 5 : le point à 20°, puis à 65° après +45°, puis à −10° après −75° ; la flèche unique de −30° relie directement 20° à −10°](img/cb-graphe-ex2.svg)

**Sur le graphe.**

- **Arc orange.** Le point monte d'abord jusqu'à 65°.
- **Arc vert.** Il redescend ensuite jusqu'à $-10°$.
- **Interprétation.** L'arc violet, de $-30°$, va directement du départ à l'arrivée : c'est la rotation équivalente.

## Exercice 4 — Contrôler un gabarit de perçage

**Difficulté : 3/5**

Un gabarit de perçage est centré en $O$. Deux trous sont cotés $A(40 \,; 30)$ et $B(-30 \,; 40)$, en mm, d'affixes $z_A = 40 + 30i$ et $z_B = -30 + 40i$. Le plan exige que les deux trous soient sur le même cercle et à 90° l'un de l'autre.

1. Calculer $\lvert z_A \rvert$ et $\lvert z_B \rvert$.
2. Calculer $z_B / z_A$ et en déduire l'angle $\widehat{AOB}$.
3. Calculer la distance $AB$.
4. Un troisième trou $C$ doit être sur le même cercle, tourné de 120° depuis $A$. Calculer ses cotes.

**Solution**

1. **Modules.** $\lvert z_A \rvert = \sqrt{1\,600 + 900} = 50$ et $\lvert z_B \rvert = \sqrt{900 + 1\,600} = 50$ : même cercle, de rayon 50 mm.
2. **Angle.** $z_B / z_A = i$, de module 1 et d'argument 90° : l'angle $\widehat{AOB}$ vaut 90°.
3. **Distance.** $AB = \lvert z_B - z_A \rvert = \lvert -70 + 10i \rvert = \sqrt{5\,000} \approx 70{,}71$ mm.
4. **Troisième trou.** $z_C = z_A\,e^{2i\pi/3} \approx -45{,}98 + 19{,}64\,i$, soit $C(-45{,}98 \,; 19{,}64)$.

::: demonstration

**Données.** $z_A = 40 + 30i$, $z_B = -30 + 40i$ ; rotation de 120°, soit $2\pi/3$ rad.

**On cherche.** Les modules, l'angle $\widehat{AOB}$, la distance $AB$ et l'affixe $z_C$.

**Raisonnement.** Démonstration directe : le module d'un quotient donne le rapport des distances, son argument donne l'angle, et multiplier par $e^{i\theta}$ fait tourner.

**Étape 1.** On multiplie le numérateur et le dénominateur par le conjugué $40 - 30i$ :

$$\frac{z_B}{z_A} = \frac{(-30 + 40i)(40 - 30i)}{40^2 + 30^2} = \frac{-1\,200 + 900i + 1\,600i + 1\,200}{2\,500} = i$$

**Étape 2.** Comme $i = e^{i\pi/2}$, le module 1 montre $OA = OB$, et l'argument $\pi/2$ donne l'angle de 90°.

**Étape 3.** $z_B - z_A = -70 + 10i$, de module $\sqrt{4\,900 + 100} = \sqrt{5\,000} = 50\sqrt{2} \approx 70{,}71$.

**Étape 4.**

:::: calcul Tourner A de 120°
- [3] On écrit $e^{2i\pi/3} = \cos 120° + i\sin 120° = -0{,}5 + i\,\sqrt{3}/2$.
- [4] On développe $(40 + 30i)(-0{,}5 + i\,\sqrt{3}/2) = -20 - 15\sqrt{3} + i\,(20\sqrt{3} - 15)$.
- [1] On donne les valeurs approchées :

  $$z_C \approx -45{,}98 + 19{,}64\,i$$

::::

**Conclusion.** $A$ et $B$ sont sur le cercle de rayon 50 mm, à 90° l'un de l'autre et à 70,71 mm de distance ; $C$ est en $(-45{,}98 \,; 19{,}64)$.

:::

```python run
from cmath import exp, phase, pi
from math import degrees

HOLE_A = 40 + 30j    # mm
HOLE_B = -30 + 40j   # mm
TURN = 2 * pi / 3    # rad, 120 degrees


def fr(value):
    """Number to 0.01 with a French decimal comma."""
    return f"{value:.2f}".replace(".", ",")


ratio = HOLE_B / HOLE_A
print(f"|zA| = {abs(HOLE_A):g} ; |zB| = {abs(HOLE_B):g}")
print(f"zB / zA = {ratio.real + 0.0:g} + {ratio.imag:g}i, angle {degrees(phase(ratio)):g}°")
print(f"AB = {fr(abs(HOLE_B - HOLE_A))} mm")
hole_c = HOLE_A * exp(1j * TURN)
print(f"C = ({fr(hole_c.real)} ; {fr(hole_c.imag)})")
```

![Exercice 4 : gabarit de perçage centré en O (mm) ; A(40 ; 30) et B(−30 ; 40) sont sur le cercle de rayon 50 ; zB / zA = i, donc l'angle AOB vaut 90° et AB = |zB − zA| = √5 000 ≈ 70,71 mm ; le trou C, tourné de 120° depuis A, est en (−45,98 ; 19,64)](img/cb-gabarit.svg)

**Sur le graphe.**

- **Cercle.** Les trois trous sont sur le cercle de rayon 50 mm centré en $O$.
- **Angles.** L'arc vert mesure 90° de $A$ à $B$, l'arc violet 120° de $A$ à $C$.
- **Interprétation.** Le quotient $z_B / z_A = i$ résume tout le contrôle : même distance au centre et quart de tour exact.

## Exercice 5 — Additionner deux vibrations

**Difficulté : 4/5**

Le bâti d'une rectifieuse reçoit deux vibrations de même pulsation $\omega$ : $x_1(t) = 3\cos(\omega t)$ et $x_2(t) = 4\cos(\omega t + \varphi)$, en µm. Leur somme ne doit pas dépasser 6 µm d'amplitude. On représente chaque vibration par un nombre complexe, son phaseur : $x_1$ par 3 et $x_2$ par $4\,e^{i\varphi}$.

On admet que $x_1 + x_2$ est la partie réelle de $(3 + 4\,e^{i\varphi})\,e^{i\omega t}$.

1. Pour $\varphi = \pi/2$, calculer le phaseur somme $Z$, son module et son argument.
2. Pour $\varphi = \pi/3$, calculer $Z$ sous forme algébrique, puis son module.
3. Dans quel cas la limite de 6 µm est-elle respectée ?

**Solution**

1. **Décalage de 90°.** $Z = 3 + 4i$, de module $\sqrt{9 + 16} = 5$ µm et d'argument $\arctan(4/3) \approx 53{,}13°$.
2. **Décalage de 60°.** $4\,e^{i\pi/3} = 2 + 2\sqrt{3}\,i$, donc $Z = 5 + 2\sqrt{3}\,i$ et $\lvert Z \rvert = \sqrt{25 + 12} = \sqrt{37} \approx 6{,}08$ µm.
3. **Limite.** Avec 90° de décalage, l'amplitude vaut 5 µm : c'est bon. Avec 60°, elle vaut 6,08 µm : la limite est dépassée.

::: demonstration

**Données.** Phaseurs 3 et $4\,e^{i\varphi}$ ; $\varphi = \pi/2$ puis $\varphi = \pi/3$ ; limite 6 µm.

**On cherche.** Le module du phaseur somme $Z = 3 + 4\,e^{i\varphi}$ dans les deux cas.

**Raisonnement.** Démonstration directe : on passe de la forme exponentielle à la forme algébrique, on additionne, puis on calcule le module.

**Étape 1.** Pour $\varphi = \pi/2$, $e^{i\pi/2} = i$, donc $Z = 3 + 4i$. Son module vaut $\sqrt{3^2 + 4^2} = 5$. Son argument $\alpha$ vérifie $\cos\alpha = 3/5$ et $\sin\alpha = 4/5$, d'où $\alpha \approx 53{,}13°$.

**Étape 2.**

:::: calcul Phaseur somme pour un décalage de 60°
- [3] On écrit $e^{i\pi/3} = \cos 60° + i\sin 60° = 0{,}5 + i\,\sqrt{3}/2$, donc $4\,e^{i\pi/3} = 2 + 2\sqrt{3}\,i$.
- [4] On additionne : $Z = 3 + 2 + 2\sqrt{3}\,i = 5 + 2\sqrt{3}\,i$.
- [1] Le module vaut :

  $$\lvert Z \rvert = \sqrt{5^2 + (2\sqrt{3})^2} = \sqrt{25 + 12} = \sqrt{37} \approx 6{,}08$$

::::

**Étape 3.** L'amplitude de $x_1 + x_2$ est le module du phaseur somme, car $\lvert e^{i\omega t} \rvert = 1$. On compare chaque module à 6.

**Conclusion.** Décalées de 90°, les vibrations donnent 5 µm, sous la limite ; décalées de 60°, elles donnent environ 6,08 µm, au-dessus.

:::

```python run
from cmath import exp, phase, pi
from math import degrees

AMPLITUDE_1 = 3   # µm
AMPLITUDE_2 = 4   # µm
LIMIT = 6         # µm
SHIFTS = {"90°": pi / 2, "60°": pi / 3}


def fr(value):
    """Number to 0.01 with a French decimal comma."""
    return f"{value:.2f}".replace(".", ",")


for name, shift in SHIFTS.items():
    total = AMPLITUDE_1 + AMPLITUDE_2 * exp(1j * shift)
    verdict = "respectée" if abs(total) <= LIMIT else "dépassée"
    print(f"décalage {name} : Z = {fr(total.real)} + {fr(total.imag)}i, "
          f"amplitude {fr(abs(total))} µm, phase {fr(degrees(phase(total)))}° -> limite {verdict}")
```

![Exercice 5 : vibrations d'amplitudes 3 µm et 4 µm représentées par des flèches (phaseurs) ; décalées de 90°, elles s'ajoutent en 3 + 4i, d'amplitude 5 µm ; décalées de 60°, en 5 + 3,46i, d'amplitude √37 ≈ 6,08 µm, au-delà du cercle limite de 6 µm](img/cb-vibrations.svg)

**Sur le graphe.**

- **Bout à bout.** On pose la flèche de 4 µm au bout de celle de 3 µm : la flèche somme va de l'origine au bout.
- **Limite.** La pointe violette (5 µm) reste dans l'arc rouge ; la pointe rouge (6,08 µm) en sort.
- **Interprétation.** Plus les deux vibrations sont en phase, plus elles s'additionnent : un décalage de 60° suffit à dépasser 6 µm.

## Exercice 6 — Pièce posée de travers sur la table

**Difficulté : 4/5**

**Énoncé.** Une pièce est bridée sur la table, tournée de $\theta = 30°$, avec son origine au point machine $z_O = 120 + 80\,i$ (cotes en mm). Un perçage est coté $(10 \,; 4{,}6)$ sur le dessin de la pièce. La tolérance de position est de $\pm 0{,}1$ mm.

![La table de la machine, la pièce bridée tournée de 30° avec son origine en (120 ; 80), son repère x, y, et le perçage coté (10 ; 4,6) dans la pièce](img/cb-piece.svg)

1. Calculer les cotes machine du perçage.
2. Un programmeur oublie la rotation et programme $z_O + z$. Quelle erreur de position commet-il ?
3. Le palpeur mesure un autre trou en $(140 \,; 100)$ machine. Quelles sont ses cotes dans le repère pièce ?

**Solution**

1. **Rotation, puis décalage d'origine.** Avec $e^{i\pi/6} \approx 0{,}866 + 0{,}5\,i$ :

   $$z\,e^{i\theta} = (10 + 4{,}6\,i)(0{,}866 + 0{,}5\,i)$$

   $$x \approx 10 \times 0{,}866 - 4{,}6 \times 0{,}5 = 6{,}36 \qquad y \approx 10 \times 0{,}5 + 4{,}6 \times 0{,}866 \approx 8{,}98$$

   $$z' \approx (6{,}36 + 120) + (8{,}98 + 80)\,i = 126{,}36 + 88{,}98\,i$$

2. **Sans la rotation.** Le programmeur obtient $130 + 84{,}6\,i$. L'écart :

   $$\approx \sqrt{(130 - 126{,}36)^2 + (84{,}6 - 88{,}98)^2} = \sqrt{3{,}64^2 + 4{,}38^2} \approx 5{,}7 \text{ mm}$$

   C'est ≈ 57 fois la tolérance.

3. **Dans l'autre sens : retirer l'origine, puis tourner de $-30°$.**

   $$z = (140 + 100\,i - 120 - 80\,i)\,e^{-i\pi/6} \approx (20 + 20\,i)(0{,}866 - 0{,}5\,i)$$

   $$z \approx (17{,}32 + 10) + (17{,}32 - 10)\,i = 27{,}32 + 7{,}32\,i$$

   Le trou palpé est en $\approx (27{,}32 \,; 7{,}32)$ dans le repère pièce : on peut le comparer directement à la cote du dessin.

::: demonstration

**Données.** $\theta = 30°$, $e^{i\pi/6} \approx 0{,}866 + 0{,}5\,i$ ; origine pièce $z_O = 120 + 80\,i$ ; perçage $z = 10 + 4{,}6\,i$ ; trou palpé $140 + 100\,i$.

**Raisonnement.** Démonstration directe : une rotation puis une translation donnent les coordonnées machine ; les opérations inverses ramènent dans le repère de la pièce.

On tourne le perçage de $\theta$ ; partie réelle et partie imaginaire du produit :

$$x \approx 10 \times 0{,}866 - 4{,}6 \times 0{,}5 = 6{,}36 \qquad y \approx 10 \times 0{,}5 + 4{,}6 \times 0{,}866 \approx 8{,}98$$

On ajoute le décalage d'origine :

$$z' \approx (6{,}36 + 120) + (8{,}98 + 80)\,i = 126{,}36 + 88{,}98\,i$$

Sans rotation, on obtiendrait $z + z_O = 130 + 84{,}6\,i$ ; l'écart est le module de la différence :

$$\approx \sqrt{(130 - 126{,}36)^2 + (84{,}6 - 88{,}98)^2} = \sqrt{3{,}64^2 + 4{,}38^2} \approx 5{,}7$$

Pour le trou palpé, on retire d'abord l'origine :

$$z' - z_O = 20 + 20\,i$$

Puis on tourne de $-30°$ :

$$(20 + 20\,i)\,e^{-i\pi/6} \approx (20 + 20\,i)(0{,}866 - 0{,}5\,i) = (17{,}32 + 10) + (17{,}32 - 10)\,i = 27{,}32 + 7{,}32\,i$$

**Conclusion.** Perçage en $\approx (126{,}36 \,; 88{,}98)$ machine ; l'oubli de la rotation décale de $\approx 5{,}7$ mm ; le trou palpé est en $\approx (27{,}32 \,; 7{,}32)$ dans la pièce.

:::

```python run
import cmath
import math

ANGLE_DEGREES = 30
PART_ORIGIN = 120 + 80j  # mm, in the machine frame
HOLE_IN_PART = 10 + 4.6j  # mm, in the part frame
PROBED_HOLE = 140 + 100j  # mm, in the machine frame

rotation = cmath.exp(1j * math.radians(ANGLE_DEGREES))
hole_in_machine = HOLE_IN_PART * rotation + PART_ORIGIN
print(f"cotes machine : ({hole_in_machine.real:.2f} ; "
      f"{hole_in_machine.imag:.2f})")

hole_without_rotation = HOLE_IN_PART + PART_ORIGIN
error = abs(hole_without_rotation - hole_in_machine)
print(f"erreur sans rotation : {error:.2f} mm")

probed_in_part = (PROBED_HOLE - PART_ORIGIN) / rotation
print(f"trou palpé, repère pièce : ({probed_in_part.real:.2f} ; "
      f"{probed_in_part.imag:.2f})")
```

![Vue de dessus exacte : l'origine pièce en (120 ; 80), les axes de la pièce à 30°, le perçage en ≈ (126,36 ; 88,98) ; le point faux (130 ; 84,6) à ≈ 5,7 mm ; le trou palpé (140 ; 100), lu ≈ (27,32 ; 7,32) dans la pièce](img/cb-graphe-ex3.svg)

**Sur le graphe.**

- **Axes de la pièce (orange).** Ils partent de $(120 \,; 80)$ avec une pente de 30°.
- **Bon perçage (vert).** Il est au bout du chemin « 10 sur $x$ pièce, puis 4,6 sur $y$ pièce ».
- **Point faux (rouge).** Calculé sans rotation, il est décalé de ≈ 5,7 mm.
- **Interprétation.** Le trou palpé (violet) se lit ≈ 27,32 sur $x$ pièce et ≈ 7,32 sur $y$ pièce.

**Décision : on programme les cotes machine avec la rotation et le décalage d'origine, $z' = z\,e^{i\theta} + z_O$ (perçage en ≈ 126,36 ; 88,98) ; oublier la rotation coûte ≈ 5,7 mm, ≈ 57 fois la tolérance, et les palpages se relisent dans le repère pièce par $z = (z' - z_O)\,e^{-i\theta}$.**

## Exercice 7 — Recaler une pièce par palpage (exercice pivot : contrôle avant usinage)

**Difficulté : 5/5**

**Énoncé.** Une pièce rectangulaire est bridée de travers sur la table. Le palpeur touche son coin d'origine en $A'(112 \,; 86)$ et le point de cote $x = 100$ du même bord en $B'(208 \,; 114)$, en cotes machine (mm). Il touche aussi $D'(95 \,; 143{,}7)$ sur l'autre bord : ce point doit être le point $(0 \,; 60)$ de la pièce.

Il faut percer un trou coté $(30 \,; 20)$ sur le dessin de la pièce. La tolérance de position est de $\pm 0{,}1$ mm.

![Exercice 7, la pièce de travers sur la table (schéma à l'échelle, cotes machine en mm) : le palpeur touche A'(112 ; 86), origine de la pièce, et B'(208 ; 114), point de cote x = 100 sur le même bord ; il touche aussi D'(95 ; 143,7), qui doit être le point (0 ; 60) de la pièce ; le perçage est coté (30 ; 20) dans la pièce](img/cb-palpage.svg)

**Rappel.** Sur le [cercle trigonométrique](../fil-3-trigonometrie/radians-cercle-trigo.md), un angle $\theta$ est repéré par le point $(\cos\theta \,; \sin\theta)$ : connaître le cosinus et le sinus suffit à trouver l'angle. La longueur d'un segment se calcule par [Pythagore](pythagore-controle-equerre.md) : $\sqrt{\Delta x^2 + \Delta y^2}$.

1. Calculer $A'B'$ et vérifier que la pièce n'est pas déformée sur ce bord.
2. En déduire $e^{i\theta} = (z_{B'} - z_{A'}) / 100$, puis l'angle $\theta$ de la pièce.
3. Calculer les cotes machine du perçage.
4. Relire $D'$ dans le repère de la pièce avec $z = (z' - z_{A'})\,e^{-i\theta}$. Le point est-il dans la tolérance ? Que décide-t-on ?

**Solution**

1. **Longueur.** $z_{B'} - z_{A'} = 96 + 28i$ et $A'B' = \sqrt{96^2 + 28^2} = \sqrt{10\,000} = 100$ mm : le bord mesure bien 100 mm.
2. **Angle.** $e^{i\theta} = 0{,}96 + 0{,}28i$ : $\cos\theta = 0{,}96$ et $\sin\theta = 0{,}28$, d'où $\theta \approx 16{,}26°$.
3. **Perçage.** $(30 + 20i)(0{,}96 + 0{,}28i) = 23{,}2 + 27{,}6i$, puis on ajoute $z_{A'}$ : le perçage est en $(135{,}2 \,; 113{,}6)$.
4. **Contrôle.** $D'$ se relit $(-0{,}164 \,; 60{,}152)$ au lieu de $(0 \,; 60)$. L'écart vaut $\sqrt{0{,}164^2 + 0{,}152^2} = \sqrt{0{,}05} \approx 0{,}22$ mm, plus que 0,1 mm : le second bord n'est pas d'équerre avec le premier, ou le palpage est faux.

::: demonstration

**Données.** $z_{A'} = 112 + 86i$, $z_{B'} = 208 + 114i$, $z_{D'} = 95 + 143{,}7i$ ; perçage $(30 \,; 20)$ ; tolérance 0,1 mm.

**On cherche.** L'angle de la pièce, les cotes machine du perçage, puis la position de $D'$ dans le repère de la pièce.

**Raisonnement.** Démonstration directe : module et argument d'un nombre complexe, rotation par $e^{i\theta}$ avec décalage d'origine, puis changement de repère inverse.

**Étape 1, l'orientation.** Le vecteur $\vec{A'B'}$ a pour affixe $96 + 28i$ et pour module $\sqrt{9\,216 + 784} = 100$. Le bord $x$ de la pièce suit donc le complexe de module 1 :

$$e^{i\theta} = \frac{96 + 28i}{100} = 0{,}96 + 0{,}28i$$

Comme $\cos\theta = 0{,}96$ et $\sin\theta = 0{,}28 > 0$, l'angle vaut $\theta = \arccos 0{,}96 \approx 16{,}26°$.

**Étape 2, le perçage.**

:::: calcul Cotes machine du perçage
- [3] On tourne : $(30 + 20i)(0{,}96 + 0{,}28i) = 28{,}8 + 8{,}4i + 19{,}2i + 5{,}6\,i^2$.
- [4] Avec $i^2 = -1$ : $28{,}8 - 5{,}6 + (8{,}4 + 19{,}2)\,i = 23{,}2 + 27{,}6i$.
- [1] On ajoute l'origine de la pièce :

  $$z' = 112 + 23{,}2 + (86 + 27{,}6)\,i = 135{,}2 + 113{,}6i$$

::::

**Étape 3, la relecture de D'.** On retire l'origine : $z_{D'} - z_{A'} = -17 + 57{,}7i$. On tourne de $-\theta$ en multipliant par $e^{-i\theta} = 0{,}96 - 0{,}28i$ :

$$(-17 + 57{,}7i)(0{,}96 - 0{,}28i) = -16{,}32 + 16{,}156 + (4{,}76 + 55{,}392)\,i = -0{,}164 + 60{,}152i$$

**Étape 4, l'écart.** On compare au point attendu $(0 \,; 60)$ :

$$\sqrt{0{,}164^2 + 0{,}152^2} = \sqrt{0{,}026\,896 + 0{,}023\,104} = \sqrt{0{,}05} \approx 0{,}224$$

**Conclusion.** La pièce est tournée d'environ 16,26° et le perçage se programme en $(135{,}2 \,; 113{,}6)$. Le point $D'$ est à 0,22 mm de sa place, hors de la tolérance de 0,1 mm.

:::

```python run
from cmath import phase
from math import degrees

ORIGIN = 112 + 86j        # mm, probed A'
EDGE_POINT = 208 + 114j   # mm, probed B', x = 100 on the part
SIDE_PROBE = 95 + 143.7j  # mm, probed D'
SIDE_EXPECTED = 60j       # mm, D' on the drawing
HOLE = 30 + 20j           # mm, on the drawing
TOLERANCE = 0.1           # mm


def fr(value, digits=2):
    """Number with a French decimal comma."""
    return f"{value:.{digits}f}".replace(".", ",")


edge = EDGE_POINT - ORIGIN
rotation = edge / abs(edge)
hole_machine = HOLE * rotation + ORIGIN
side_in_part = (SIDE_PROBE - ORIGIN) / rotation
gap = abs(side_in_part - SIDE_EXPECTED)
print(f"A'B' = {fr(abs(edge))} mm ; rotation = {fr(rotation.real)} + {fr(rotation.imag)}i")
print(f"angle de la pièce : {fr(degrees(phase(rotation)))}°")
print(f"perçage machine : ({fr(hole_machine.real, 1)} ; {fr(hole_machine.imag, 1)})")
print(f"D' dans la pièce : ({fr(side_in_part.real, 3)} ; {fr(side_in_part.imag, 3)})")
print(f"écart : {fr(gap)} mm ->", "dans la tolérance" if gap <= TOLERANCE else "hors tolérance")
```

![Exercice 7, résultats à l'échelle : e^(iθ) = (96 + 28i) / 100 = 0,96 + 0,28i, θ ≈ 16,26° ; le perçage (30 ; 20) est en (135,2 ; 113,6) machine ; D' relu dans la pièce donne (−0,16 ; 60,15) au lieu de (0 ; 60), soit un écart de √0,05 ≈ 0,22 mm, plus que la tolérance de 0,1 mm](img/cb-palpage-graphe.svg)

**Sur le graphe.**

- **Repère de la pièce.** Les flèches orange partent de $A'$ : l'axe $x$ passe par $B'$, l'axe $y$ est tourné de 90° de plus.
- **Perçage.** Le point vert est à 30 mm sur $x$ pièce, puis 20 mm sur $y$ pièce.
- **Interprétation.** À cette échelle, $D'$ semble sur le bord ; le calcul révèle un écart de 0,22 mm, invisible à l'œil.

**Décision : on ne perce pas tout de suite ; on palpe un second point sur le bord y pour mesurer son équerrage, et on ne lance le perçage en (135,2 ; 113,6) que si l'écart repasse sous 0,1 mm.**

# Ce qu'il faut retenir

- Une base = deux flèches ; changer de base, c'est tourner la boussole, pas le point.
- Multiplier par $i$, c'est tourner de 90° ; par $e^{i\theta}$, de $\theta$ :
  - $\boldsymbol{e^{i\theta} = \cos\theta + i\sin\theta}$
  - $\boldsymbol{z' = z\,e^{i\theta}}$ (pièce vers machine)
  - $\boldsymbol{z = z'\,e^{-i\theta}}$ (machine vers pièce)
- Les arguments s'additionnent, les modules se multiplient :
  - $\boldsymbol{r_1 e^{i\theta_1} \times r_2 e^{i\theta_2} = r_1 r_2\,e^{i(\theta_1 + \theta_2)}}$
- Avec un décalage d'origine : $\boldsymbol{z' = z\,e^{i\theta} + z_O}$.
- Image mentale : la même flèche lue avec deux boussoles.
- En GMP : pièce posée de travers, palpage, robotique, torseurs.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Passer de la pièce à la machine | $z' = z\,e^{i\theta}$ (+ $z_O$) | Les formules |
| Passer de la machine à la pièce | $z = (z' - z_O)\,e^{-i\theta}$ | Exercice 6, Exercice 7 |
| Tourner de 90° | multiplier par $i$ | Exemple travaillé, Exercice 1 |
| Mesurer un angle et une longueur | $\arg(z_B / z_A)$ et $\lvert z_B - z_A \rvert$ | Exercice 4 |
| Additionner deux vibrations | module du phaseur somme | Exercice 5 |
| Mettre en forme exponentielle | $r = \lvert z \rvert$, $\theta$ par $\cos$ et $\sin$ | Exercice 2 |
| Enchaîner des rotations | additionner les arguments | Exercice 3 |
| Écrire le même calcul en matrice | $R(\theta) = \begin{pmatrix}\cos\theta & -\sin\theta \\ \sin\theta & \cos\theta\end{pmatrix}$ | Le lien dans le fil rouge |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Passer de la forme trigonométrique à la forme algébrique](https://youtu.be/kmb3-hNiBq8)
- [YouTube — forme exponentielle d'un nombre complexe](https://www.youtube.com/results?search_query=forme+exponentielle+nombre+complexe+terminale)
- [YouTube — rotation et nombres complexes](https://www.youtube.com/results?search_query=rotation+nombres+complexes+terminale)
- [YouTube — changement de repère en mécanique](https://www.youtube.com/results?search_query=changement+de+rep%C3%A8re+m%C3%A9canique+rotation)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
