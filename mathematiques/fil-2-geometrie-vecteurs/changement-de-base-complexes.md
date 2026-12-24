---
id: Timmy-MAT-GEO-CBAS-001
titre: Changement de base : multiplier par eⁱᶿ, c'est tourner
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, complexes, rotation, base, trigonométrie, matrices, repère pièce, fao]
metiers: [Programmation machine-outil, Réglage machine]
ordre: 7
resume: Un même point a des coordonnées différentes selon les axes que l'on choisit. Avec les nombres complexes, on passe d'un jeu d'axes à un autre par une seule multiplication. Ce calcul sert par exemple à percer au bon endroit une pièce posée de travers sur une machine.
---

> **Fil rouge 2 (géométrie & vecteurs)** et **3 (trigonométrie)** · **Vient de** : [matrices et rotations](matrices-rotations.md) · [repères et vecteurs](reperes-vecteurs.md) · [nombres complexes](../fil-3-trigonometrie/nombres-complexes.md) · [cercle trigonométrique](../fil-3-trigonometrie/radians-cercle-trigo.md) · **Sert à** : [torseurs et statique](torseurs-statique.md), [algèbre linéaire](algebre-lineaire.md)

> **Programme officiel** · Programme de mathématiques expertes de terminale générale (BO spécial n° 8 du 25 juillet 2019) · nombres complexes, point de vue géométrique : image d'un nombre complexe, affixe, module et arguments, ensemble 𝕌 des complexes de module 1 ; nombres complexes et trigonométrie : notation e^{iθ}, forme exponentielle, formules d'Euler et de Moivre ; utilisation en géométrie : interprétation géométrique du module et d'un argument, calcul d'angles et de longueurs ; la rotation z ↦ e^{iθ} z n'y est pas nommée : les changements de repère en sont un prolongement

**À la fin de ce cours, vous saurez :**

- faire tourner un point avec un nombre complexe (exercices 1 et 2) ;
- remplacer deux rotations par une seule (exercice 3) ;
- calculer un angle et une distance (exercice 4) ;
- additionner deux vibrations (exercice 5) ;
- passer des axes d'une pièce aux axes d'une machine, et revenir (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une base, c'est deux flèches

Vous êtes face à un ami. Un arbre est à votre droite, et à sa gauche. L'arbre n'a pas bougé : chacun le repère avec ses propres directions.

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

Une fraiseuse est une machine qui perce et taille des pièces. Sa table a deux axes, X et Y : c'est la base de la machine. Une pièce posée de travers a sa propre base, tournée d'un angle $\theta$.

Un trou de la pièce est **un seul point**, mais il a deux jeux de coordonnées : celles du dessin de la pièce et celles de la machine. Changer de base, c'est passer des unes aux autres, sans bouger le trou.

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

> **À retenir** :
>
> - **Une base.** Ce sont deux flèches de longueur 1, à angle droit.
> - **Changer de base.** Le point reste en place, ses coordonnées changent.
> - **Tourner.** Multiplier par $e^{i\theta}$, c'est tourner de $\theta$.

::: facile
Le nombre $e^{i\theta}$ est sur le cercle de rayon 1.
On multiplie un point par $e^{i\theta}$.
Le point tourne de l'angle $\theta$.
Sa distance au centre reste la même.
:::

# Les formules

## La base tournée et le changement de coordonnées

Un point a pour coordonnées $(x \,; y)$ dans la base de la pièce et $(x' \,; y')$ dans celle de la machine. On écrit ces coordonnées sous forme de nombres complexes, $z = x + iy$ et $z' = x' + iy'$. On passe de la pièce à la machine par :

$$z' = z \cdot e^{i\theta}$$

Sans nombre complexe, la même formule s'écrit :

$$x' = x\cos\theta - y\sin\theta \qquad y' = x\sin\theta + y\cos\theta$$

Et pour revenir de la machine à la pièce :

$$z = z' \cdot e^{-i\theta}$$

- $z$ : le point lu dans la base de la pièce ;
- $z'$ : le même point lu dans la base de la machine ;
- $\theta$ (lettre grecque « thêta ») : l'angle dont la pièce est tournée par rapport à la machine.

Par exemple, si la pièce est tournée d'un quart de tour, le point $(1 \,; 0)$ de la pièce se lit $(0 \,; 1)$ dans la machine.

::: demonstration Passer d'une base à l'autre

**Données.** La base de la pièce $(\vec{e}_1\,', \vec{e}_2\,')$ est la base de la machine $(\vec{e}_1, \vec{e}_2)$ tournée de $\theta$. Le point $M$ a pour coordonnées $(x \,; y)$ dans la base de la pièce.

**On cherche.** Les coordonnées $(x' \,; y')$ de $M$ dans la base de la machine.

**Raisonnement.** Démonstration directe : on écrit les deux flèches de la pièce comme des nombres complexes, puis on additionne.

**Étape 1, les flèches de la pièce.** La première est à l'angle $\theta$. La seconde est un quart de tour plus loin :

$$\cos(\theta + 90°) = -\sin\theta \qquad \sin(\theta + 90°) = \cos\theta$$

La seconde flèche a donc pour affixe $-\sin\theta + i\cos\theta$, c'est-à-dire $i\,e^{i\theta}$.

**Étape 2, le point.**

:::: calcul L'affixe de M dans la machine
- [3] On avance de $x$ sur la première flèche, puis de $y$ sur la seconde :

  $$z' = x\,e^{i\theta} + y\,i\,e^{i\theta}$$

- [4] On met $e^{i\theta}$ en facteur :

  $$z' = (x + iy)\,e^{i\theta} = z\,e^{i\theta}$$

- [1] On développe avec $e^{i\theta} = \cos\theta + i\sin\theta$ et $i^2 = -1$ :

  $$z' = (x\cos\theta - y\sin\theta) + i\,(x\sin\theta + y\cos\theta)$$

::::

**Étape 3, le retour.** On multiplie les deux membres par $e^{-i\theta}$. Comme $e^{i\theta} \times e^{-i\theta} = 1$, on obtient $z = z'\,e^{-i\theta}$.

**Conclusion.** Multiplier par $e^{i\theta}$ fait passer de la pièce à la machine ; multiplier par $e^{-i\theta}$ fait revenir.

**Source.** [Arnaud Bodin, Benjamin Boutin et Pascal Romon, *Nombres complexes*, Exo7, partie « Argument et trigonométrie »](https://exo7.emath.fr/cours/ch_complexes.pdf) pour la notation $e^{i\theta}$ et le produit.

:::

**Ce que cela représente.**

- **Données.** Sur le dessin, $\theta = 30°$ ; le point $M$ a pour coordonnées $(2 \,; 1)$ dans la base de la pièce (flèches orange).
- **Méthode.** On le lit dans la base de la machine (flèches grises) :

  $$z' \approx (2 + i)(0{,}866 + 0{,}5\,i) = (1{,}732 - 0{,}5) + (1 + 0{,}866)\,i$$

- **Résultat.** $z' \approx 1{,}232 + 1{,}866\,i$.
- **Interprétation.** Le point n'a pas bougé : seules les directions de lecture ont changé.

![Les axes de la machine et ceux de la pièce tournés de 30° ; le point M se lit (2 ; 1) en avançant de 2 sur e₁′ puis de 1 sur e₂′, et ≈ (1,232 ; 1,866) dans les axes de la machine](img/cb-base.svg)

## Le nombre i, quart de tour

$$i \times 1 = i \qquad i \times i = -1 \qquad i\,(x + iy) = -y + ix$$

- $i$ : le nombre complexe dont le carré vaut $-1$ ;
- $x$ et $y$ : les coordonnées du point de départ ;
- $-y$ et $x$ : celles du point d'arrivée.

Par exemple, $i\,(3 + 2i) = -2 + 3i$ : le point $(3 \,; 2)$ va en $(-2 \,; 3)$.

::: demonstration Pourquoi i fait tourner de 90°

**Données.** Un point $M$ d'affixe $z = x + iy$, différent de l'origine $O$, et le point $M'$ d'affixe $i\,z$.

**On cherche.** La longueur $OM'$, l'angle entre $\overrightarrow{OM}$ et $\overrightarrow{OM'}$, et le sens de la rotation.

**Raisonnement.** Démonstration directe : on calcule $i\,z$, puis on compare les deux vecteurs.

:::: calcul Le produit, la longueur, l'angle droit
- [3] On développe avec $i^2 = -1$ :

  $$i\,(x + iy) = i\,x + i^2 y = -y + ix$$

- [4] La longueur ne change pas :

  $$OM' = \sqrt{(-y)^2 + x^2} = \sqrt{x^2 + y^2} = OM$$

- [1] Le [produit scalaire](produit-scalaire.md) des deux vecteurs est nul, donc l'angle est droit :

  $$x \times (-y) + y \times x = 0$$

::::

**Le sens de la rotation.** Avec $x = r\cos\alpha$ et $y = r\sin\alpha$, le point $M'$ est $(-r\sin\alpha \,; r\cos\alpha)$. C'est le point à la distance $r$ et à l'angle $\alpha + 90°$ : on tourne dans le sens inverse des aiguilles d'une montre.

**Conclusion.** Multiplier par $i$ fait tourner le point de 90° autour de l'origine, sans changer sa distance.

**Source.** [Arnaud Bodin, Benjamin Boutin et Pascal Romon, *Nombres complexes*, Exo7, partie « Argument et trigonométrie »](https://exo7.emath.fr/cours/ch_complexes.pdf) pour le module et l'argument.

:::

**Ce que cela représente.**

- **Données.** Sur le dessin, les quatre points $1$, $i$, $-1$, $-i$ du cercle unité, et le point $1 + 2i$.
- **Méthode.** On multiplie par $i$ : $i\,(1 + 2i) = i + 2i^2 = -2 + i$.
- **Résultat.** $\lvert -2 + i \rvert = \lvert 1 + 2i \rvert = \sqrt{5}$ : le point est à la même distance de l'origine.
- **Interprétation.** C'est le même point tourné de 90° : les quatre points du cercle se suivent par quarts de tour.

![Le cercle unité et les points 1, i, −1, −i reliés par des quarts de tour ; le point 1 + 2i et son image −2 + i après multiplication par i, à angle droit](img/cb-i.svg)

## Les arguments s'additionnent

$$r_1 e^{i\theta_1} \times r_2 e^{i\theta_2} = r_1 r_2\, e^{i(\theta_1 + \theta_2)}$$

- $r_1$ et $r_2$ : les **modules**, c'est-à-dire les distances à l'origine ;
- $\theta_1$ et $\theta_2$ : les **arguments**, c'est-à-dire les angles avec l'axe horizontal.

Multiplier par $r\,e^{i\theta}$ multiplie la longueur par $r$ et fait tourner de $\theta$. Par exemple, multiplier par $3\,e^{i\,10°}$ triple la longueur et fait tourner de 10°.

::: demonstration Le produit de deux formes exponentielles

**Données.** $z_1 = r_1(\cos\theta_1 + i\sin\theta_1)$ et $z_2 = r_2(\cos\theta_2 + i\sin\theta_2)$.

**On cherche.** Le module et un argument du produit $z_1 z_2$.

**Raisonnement.** Démonstration directe : on développe, puis on reconnaît les [formules d'addition](../fil-3-trigonometrie/formules-addition.md).

:::: calcul Le produit
- [3] On développe avec $i^2 = -1$. La partie réelle, divisée par $r_1 r_2$, vaut :

  $$\cos\theta_1\cos\theta_2 - \sin\theta_1\sin\theta_2 = \cos(\theta_1 + \theta_2)$$

- [4] La partie imaginaire, divisée par $r_1 r_2$, vaut :

  $$\sin\theta_1\cos\theta_2 + \cos\theta_1\sin\theta_2 = \sin(\theta_1 + \theta_2)$$

- [1] On rassemble :

  $$z_1 z_2 = r_1 r_2\,\big(\cos(\theta_1 + \theta_2) + i\sin(\theta_1 + \theta_2)\big)$$

::::

**Conclusion.** Les modules se multiplient et les arguments s'additionnent.

**Source.** [Arnaud Bodin, Benjamin Boutin et Pascal Romon, *Nombres complexes*, Exo7, partie « Argument et trigonométrie »](https://exo7.emath.fr/cours/ch_complexes.pdf)

:::

**Ce que cela représente.**

- **Données.** Sur le dessin, $z_1 = 2\,e^{i\,20°}$ et $z_2 = 1{,}5\,e^{i\,40°}$.
- **Méthode.** On multiplie les modules et on additionne les arguments : $2 \times 1{,}5 = 3$ et $20° + 40° = 60°$.
- **Résultat.** $z_1 z_2 = 3\,e^{i\,60°} \approx 1{,}5 + 2{,}598\,i$.
- **Interprétation.** Multiplier par $z_2$ multiplie la longueur par 1,5 et tourne de 40°.

![Les flèches z₁ (module 2, angle 20°), z₂ (module 1,5, angle 40°) et leur produit (module 3, angle 60°)](img/cb-produit.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $z = x + iy$ | le point lu dans la base de la pièce | position écrite sur le dessin |
| $e^{i\theta}$ | nombre de module 1 qui fait tourner de $\theta$ | pièce tournée de $\theta$ sur la table |
| $z' = z\,e^{i\theta}$ | le même point lu dans la base de la machine | position à programmer |
| $e^{-i\theta}$ | rotation dans l'autre sens | retour de la machine à la pièce |
| $\lvert z' \rvert = \lvert z \rvert$ | la rotation garde les distances | vérification rapide d'un calcul |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    C["Cercle trigo,<br/>complexes (fil 3)"] --> B["Changement de base<br/>par eⁱᶿ"]
    M["Matrices :<br/>R(θ)"] --> B
    B --> T["Torseurs :<br/>changer de point,<br/>de repère"]
    B --> F["Machines et robots :<br/>repère pièce et machine"]
```

Le cours [matrices et rotations](matrices-rotations.md) tourne les vecteurs avec $R(\theta)$. Ici, la même rotation s'écrit avec **une seule multiplication**. Les formules $x' = x\cos\theta - y\sin\theta$ et $y' = x\sin\theta + y\cos\theta$ sont exactement les lignes de $R(\theta)\,\vec{v}$.

Les nombres complexes conviennent dans le plan. Dans l'espace, ils ne suffisent plus : on utilise les matrices $3 \times 3$ de l'[algèbre linéaire](algebre-lineaire.md). Les [torseurs](torseurs-statique.md) utilisent ces changements de repère pour écrire un même effort dans plusieurs repères.

# Exemple travaillé

**Lire un trou dans les axes de la machine.** Le repère de la pièce est tourné de 90° par rapport à celui de la machine, avec la même origine. Sur le dessin de la pièce, un trou a pour affixe $z = 3 + 2i$. Quelles sont ses coordonnées pour la machine ?

**Étape 1, le nombre qui fait tourner.**

$$e^{i\,90°} = \cos 90° + i\sin 90° = i$$

**Étape 2, multiplier.**

$$z' = (3 + 2i) \times i = 3i + 2i^2 = -2 + 3i$$

**Étape 3, vérifier avec les formules réelles.**

$$x' = 3\cos 90° - 2\sin 90° = -2 \qquad y' = 3\sin 90° + 2\cos 90° = 3$$

Pour la machine, le trou est en $(-2 \,; 3)$, à la même distance de l'origine : $\sqrt{9 + 4} = \sqrt{13}$ dans les deux repères.

![Le repère machine et le repère pièce tourné de 90° ; le trou se lit (3 ; 2) sur les axes de la pièce et (−2 ; 3) sur ceux de la machine](img/cb-graphe-ex.svg)

**Sur le graphe.**

- **Axes de la pièce (orange).** On avance de 3 sur l'axe $x$, vers le haut, puis de 2 sur l'axe $y$, vers la gauche.
- **Axes de la machine.** Ils lisent le même trou en $(-2 \,; 3)$.
- **Interprétation.** Un seul point, deux lectures, à la même distance $\sqrt{13}$ de l'origine.

# Pièges classiques

> **Piège classique** : tourner dans le mauvais sens.
>
> - **Copie fautive.** « Pour revenir de la machine à la pièce, je multiplie encore par $e^{i\theta}$. »
> - **Diagnostic.** On tourne une seconde fois dans le même sens : l'angle double.
> - **Correction.** Pour revenir, on multiplie par $e^{-i\theta}$. On teste avec un quart de tour : le point $(1 \,; 0)$ de la pièce doit donner $(0 \,; 1)$ dans la machine.

> **Piège n°2** : confondre degrés et radians.
>
> - **Copie fautive.** « $\cos 30° \approx 0{,}154$. »
> - **Diagnostic.** La calculatrice est réglée en radians : elle a calculé le cosinus de 30 radians.
> - **Correction.** On règle la calculatrice en degrés, ou on tape $\pi/6$ en radians. On trouve 0,866.

> **Piège n°3** : oublier le décalage entre les origines.
>
> - **Copie fautive.** « $z' = z\,e^{i\theta}$, même si l'origine de la pièce est en $z_O$. »
> - **Diagnostic.** Cette formule suppose que les deux repères ont la même origine.
> - **Correction.** On ajoute le décalage : $z' = z\,e^{i\theta} + z_O$. Au retour, on le retire d'abord : $z = (z' - z_O)\,e^{-i\theta}$.

> **Piège n°4** : oublier que $i^2$ vaut $-1$.
>
> - **Copie fautive.** « $i\,(1 + 2i) = 2 + i$. »
> - **Diagnostic.** Le terme $2i^2$ vaut $-2$, pas 2.
> - **Correction.** $i\,(1 + 2i) = i + 2i^2 = -2 + i$.

> **Piège n°5** : additionner les modules dans un produit.
>
> - **Copie fautive.** « $2\,e^{i\,20°} \times 3\,e^{i\,40°} = 5\,e^{i\,60°}$. »
> - **Diagnostic.** Seuls les arguments s'additionnent.
> - **Correction.** Les modules se multiplient : le produit vaut $6\,e^{i\,60°}$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Un quart de tour avec i

**Difficulté : 1/5**

Un repère est placé au centre $O$ d'un plateau. Un point du plateau a pour affixe $z = 4 + i$, en cm.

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
moduli = [f"{abs(w):.2f}".replace(".", ",") for w in (POINT, quarter, half)]
print("modules :", " ; ".join(moduli))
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

   $$r = \sqrt{1 + 3} = 2 \qquad \cos\theta = \frac{1}{2} \qquad \sin\theta = \frac{\sqrt{3}}{2}$$

   L'angle est donc $\theta = \pi/3$, et $z = 2\,e^{i\pi/3}$.

2. **Puissance 4.** Les modules se multiplient, les arguments s'additionnent :

   $$z^4 = 2^4\,e^{i\,4\pi/3} = 16\left(-\frac{1}{2} - i\,\frac{\sqrt{3}}{2}\right) = -8 - 8\sqrt{3}\,i \approx -8 - 13{,}86\,i$$

3. **Interprétation.** Au départ, la flèche 1 est horizontale. Chaque multiplication par $z$ double sa longueur et la tourne de 60°. Après quatre multiplications, elle est 16 fois plus longue et tournée de 240°.

::: demonstration

**Données.** $z = 1 + i\sqrt{3}$.

**On cherche.** Le module $r$ et un argument $\theta$ de $z$, puis $z^4$.

**Raisonnement.** Démonstration directe : le module et un argument donnent la forme exponentielle. Pour une puissance, on multiplie les modules et on additionne les arguments.

Avec les symboles, pour $z = x + iy$ :

$$r = \sqrt{x^2 + y^2} \qquad \cos\theta = \frac{x}{r} \qquad \sin\theta = \frac{y}{r} \qquad z^4 = r^4\,e^{4i\theta}$$

:::: calcul La forme exponentielle, puis la puissance
- [3] On remplace $x = 1$ et $y = \sqrt{3}$ :

  $$r = \sqrt{1^2 + \left(\sqrt{3}\right)^2} = 2 \qquad \cos\theta = \frac{1}{2} \qquad \sin\theta = \frac{\sqrt{3}}{2}$$

- [4] Ce sont le cosinus et le sinus de $\pi/3$, donc $z = 2\,e^{i\pi/3}$ et :

  $$z^4 = 2^4\,e^{i\,4\pi/3} = 16\,e^{i\,4\pi/3}$$

- [1] On remplace $\cos\frac{4\pi}{3} = -\frac{1}{2}$ et $\sin\frac{4\pi}{3} = -\frac{\sqrt{3}}{2}$ :

  $$z^4 = 16\left(-\frac{1}{2} - i\,\frac{\sqrt{3}}{2}\right) = -8 - 8\sqrt{3}\,i$$

::::

**Conclusion.** $z = 2\,e^{i\pi/3}$ et $z^4 = 16\,e^{i\,4\pi/3} = -8 - 8\sqrt{3}\,i \approx -8 - 13{,}86\,i$.

:::

```python run
import cmath
import math

z = 1 + 1j * math.sqrt(3)
modulus, argument = cmath.polar(z)
argument_degrees = math.degrees(argument)
z_power_4 = z**4
print(f"module {modulus:.0f}, argument {argument_degrees:.0f}°")
print(f"z⁴ = {z_power_4.real:.2f} {z_power_4.imag:+.2f} i".replace(".", ","))
```

![Les points z, z², z³, z⁴ en spirale : modules 2, 4, 8, 16 et angles 60°, 120°, 180°, 240°](img/cb-graphe-ex1.svg)

**Sur le graphe.**

- **Spirale.** Chaque flèche est deux fois plus longue que la précédente et tournée de 60° de plus.
- **Points.** $z^3 = 8\,e^{i\pi} = -8$ tombe sur l'axe réel négatif ; $z^4 \approx (-8 \,; -13{,}86)$ est sous l'axe.
- **Interprétation.** Multiplier quatre fois par $z$, c'est doubler quatre fois la longueur et tourner quatre fois de 60°.

## Exercice 3 — Enchaîner deux rotations

**Difficulté : 3/5**

Une pince de robot tourne de 45°, puis de $-75°$. Un point de la pince est en $z = 5\,e^{i\,20°}$. Où arrive-t-il ? Quelle rotation unique donne le même résultat ?

**Solution**

Deux multiplications successives ; les arguments s'additionnent :

$$z'' = z \cdot e^{i\,45°} \cdot e^{-i\,75°} = 5\,e^{i\,(20° + 45° - 75°)} = 5\,e^{-i\,10°}$$

Le point reste à 5 de l'origine et arrive à l'angle $-10°$, soit $\approx (4{,}924 \,; -0{,}868)$. Une seule rotation de $45° - 75° = -30°$ donne le même résultat.

::: demonstration

**Données.** $z = 5\,e^{i\,20°}$ ; rotations de $45°$ puis de $-75°$.

**On cherche.** L'affixe $z''$ d'arrivée et l'angle de la rotation unique.

**Raisonnement.** Démonstration directe : chaque rotation multiplie par un nombre de module 1, et les arguments s'additionnent.

Pour un point de module $r$ et d'argument $\alpha$, tourné de $\theta_1$ puis de $\theta_2$ :

$$z'' = r\,e^{i\alpha} \times e^{i\theta_1} \times e^{i\theta_2} = r\,e^{i(\alpha + \theta_1 + \theta_2)}$$

:::: calcul Le point d'arrivée
- [3] On remplace par les valeurs :

  $$z'' = 5\,e^{i\,(20° + 45° - 75°)} = 5\,e^{-i\,10°}$$

- [4] On revient à la forme algébrique :

  $$z'' = 5\cos 10° - 5\,i\sin 10°$$

- [1] Avec $\cos 10° \approx 0{,}9848$ et $\sin 10° \approx 0{,}1736$ :

  $$z'' \approx 4{,}924 - 0{,}868\,i$$

::::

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
arrival = f"{after_second.real:.3f} {after_second.imag:+.3f} i"
print(f"arrivée : {arrival.replace('.', ',')} ; angle {final_degrees:.0f}°")
```

![Le cercle de rayon 5 : le point à 20°, puis à 65° après +45°, puis à −10° après −75° ; la flèche unique de −30° relie directement 20° à −10°](img/cb-graphe-ex2.svg)

**Sur le graphe.**

- **Arc orange.** Le point monte d'abord jusqu'à 65°.
- **Arc vert.** Il redescend ensuite jusqu'à $-10°$.
- **Interprétation.** L'arc violet, de $-30°$, va directement du départ à l'arrivée : c'est la rotation équivalente.

## Exercice 4 — Contrôler un gabarit de perçage

**Difficulté : 3/5**

Un gabarit de perçage est une plaque déjà trouée qui guide le foret. Celui-ci est centré en $O$. Deux trous sont en $A(40 \,; 30)$ et $B(-30 \,; 40)$, en mm, d'affixes $z_A = 40 + 30i$ et $z_B = -30 + 40i$. Le plan exige que les deux trous soient sur le même cercle et à 90° l'un de l'autre.

1. Calculer $\lvert z_A \rvert$ et $\lvert z_B \rvert$.
2. Calculer $z_B / z_A$ et en déduire l'angle $\widehat{AOB}$.
3. Calculer la distance $AB$.
4. Un troisième trou $C$ doit être sur le même cercle, tourné de 120° depuis $A$. Calculer ses coordonnées.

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
print(f"zB / zA = {ratio.real + 0.0:g} + {ratio.imag:g}i")
print(f"angle AOB = {degrees(phase(ratio)):g}°")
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

Une machine reçoit deux vibrations de même rythme : $x_1(t) = 3\cos(\omega t)$ et $x_2(t) = 4\cos(\omega t + \varphi)$, en micromètres (µm). L'angle $\varphi$ mesure le décalage entre les deux. L'amplitude de la somme, c'est-à-dire son plus grand écart, ne doit pas dépasser 6 µm.

On représente chaque vibration par un nombre complexe appelé **phaseur** : $x_1$ par 3 et $x_2$ par $4\,e^{i\varphi}$.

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
          f"argument {fr(degrees(phase(total)))}°")
    print(f"  amplitude {fr(abs(total))} µm -> limite {verdict}")
```

![Exercice 5 : vibrations d'amplitudes 3 µm et 4 µm représentées par des flèches (phaseurs) ; décalées de 90°, elles s'ajoutent en 3 + 4i, d'amplitude 5 µm ; décalées de 60°, en 5 + 3,46i, d'amplitude √37 ≈ 6,08 µm, au-delà du cercle limite de 6 µm](img/cb-vibrations.svg)

**Sur le graphe.**

- **Bout à bout.** On pose la flèche de 4 µm au bout de celle de 3 µm : la flèche somme va de l'origine au bout.
- **Limite.** La pointe violette (5 µm) reste dans l'arc rouge ; la pointe rouge (6,08 µm) en sort.
- **Interprétation.** Plus le décalage est petit, plus les deux vibrations se renforcent. À 60°, la limite est déjà dépassée.

## Exercice 6 — Pièce posée de travers sur la table

**Difficulté : 4/5**

Une pièce est fixée sur la table d'une machine, tournée de $\theta = 30°$. Son origine est au point $z_O = 120 + 80\,i$ de la machine (coordonnées en mm). Un trou à percer est en $(10 \,; 4{,}6)$ sur le dessin de la pièce. Il doit être à moins de 0,1 mm de sa place.

![La table de la machine, la pièce bridée tournée de 30° avec son origine en (120 ; 80), son repère x, y, et le perçage coté (10 ; 4,6) dans la pièce](img/cb-piece.svg)

1. Calculer la position du perçage dans les axes de la machine.
2. Quelqu'un oublie la rotation et programme $z_O + z$. De combien se trompe-t-il ?
3. Un palpeur, un capteur qui touche la pièce, mesure un autre trou en $(140 \,; 100)$ dans les axes de la machine. Quelles sont ses coordonnées sur la pièce ?

**Solution**

1. **Rotation, puis décalage d'origine.** Avec $e^{i\pi/6} \approx 0{,}866 + 0{,}5\,i$ :

   $$z\,e^{i\theta} = (10 + 4{,}6\,i)(0{,}866 + 0{,}5\,i)$$

   $$x \approx 10 \times 0{,}866 - 4{,}6 \times 0{,}5 = 6{,}36 \qquad y \approx 10 \times 0{,}5 + 4{,}6 \times 0{,}866 \approx 8{,}98$$

   $$z' \approx (6{,}36 + 120) + (8{,}98 + 80)\,i = 126{,}36 + 88{,}98\,i$$

2. **Sans la rotation.** On obtient $130 + 84{,}6\,i$. L'écart vaut :

   $$\approx \sqrt{(130 - 126{,}36)^2 + (84{,}6 - 88{,}98)^2} = \sqrt{3{,}64^2 + 4{,}38^2} \approx 5{,}7 \text{ mm}$$

   C'est environ 57 fois l'écart permis.

3. **Dans l'autre sens : retirer l'origine, puis tourner de $-30°$.**

   $$z = (140 + 100\,i - 120 - 80\,i)\,e^{-i\pi/6} \approx (20 + 20\,i)(0{,}866 - 0{,}5\,i)$$

   $$z \approx (17{,}32 + 10) + (17{,}32 - 10)\,i = 27{,}32 + 7{,}32\,i$$

   Sur la pièce, le trou est en $\approx (27{,}32 \,; 7{,}32)$ : on peut le comparer au dessin.

::: demonstration

**Données.** $\theta = 30°$, $e^{i\pi/6} \approx 0{,}866 + 0{,}5\,i$ ; origine pièce $z_O = 120 + 80\,i$ ; perçage $z = 10 + 4{,}6\,i$ ; trou palpé $140 + 100\,i$.

**On cherche.** La position $z'$ du perçage, l'erreur sans rotation, puis la position du trou mesuré sur la pièce.

**Raisonnement.** Démonstration directe : on tourne, puis on ajoute le décalage d'origine. Pour revenir, on fait les opérations inverses dans l'ordre inverse.

Avec les symboles, on écrit l'aller et le retour :

$$z' = z\,e^{i\theta} + z_O \qquad z = (z' - z_O)\,e^{-i\theta}$$

:::: calcul La position du perçage
- [3] On développe le produit $z\,e^{i\theta}$ :

  $$z\,e^{i\theta} \approx (10 + 4{,}6\,i)(0{,}866 + 0{,}5\,i)$$

- [4] On sépare la partie réelle et la partie imaginaire :

  $$10 \times 0{,}866 - 4{,}6 \times 0{,}5 = 6{,}36 \qquad 10 \times 0{,}5 + 4{,}6 \times 0{,}866 \approx 8{,}98$$

- [1] On ajoute le décalage d'origine :

  $$z' \approx (6{,}36 + 120) + (8{,}98 + 80)\,i = 126{,}36 + 88{,}98\,i$$

::::

Sans rotation, on obtiendrait $z + z_O = 130 + 84{,}6\,i$ ; l'écart est le module de la différence :

$$\approx \sqrt{(130 - 126{,}36)^2 + (84{,}6 - 88{,}98)^2} = \sqrt{3{,}64^2 + 4{,}38^2} \approx 5{,}7$$

Pour le trou mesuré, on retire d'abord l'origine, ce qui donne $20 + 20\,i$. Puis on tourne de $-30°$ :

$$(20 + 20\,i)\,e^{-i\pi/6} \approx (20 + 20\,i)(0{,}866 - 0{,}5\,i) = (17{,}32 + 10) + (17{,}32 - 10)\,i = 27{,}32 + 7{,}32\,i$$

**Conclusion.** Pour la machine, le perçage est en $(126{,}36 \,; 88{,}98)$ environ. Oublier la rotation le décale de 5,7 mm. Le trou mesuré est en $(27{,}32 \,; 7{,}32)$ environ sur la pièce.

:::

```python run
import cmath
import math

ANGLE_DEGREES = 30
PART_ORIGIN = 120 + 80j  # mm, in the machine frame
HOLE_IN_PART = 10 + 4.6j  # mm, in the part frame
PROBED_HOLE = 140 + 100j  # mm, in the machine frame


def shown(point):
    """Coordinates to 0.01 mm with a French decimal comma."""
    return f"({point.real:.2f} ; {point.imag:.2f})".replace(".", ",")


rotation = cmath.exp(1j * math.radians(ANGLE_DEGREES))
hole_in_machine = HOLE_IN_PART * rotation + PART_ORIGIN
print("perçage, axes de la machine :", shown(hole_in_machine))

hole_without_rotation = HOLE_IN_PART + PART_ORIGIN
error = abs(hole_without_rotation - hole_in_machine)
print(f"erreur sans rotation : {error:.2f} mm".replace(".", ","))

probed_in_part = (PROBED_HOLE - PART_ORIGIN) / rotation
print("trou mesuré, axes de la pièce :", shown(probed_in_part))
```

![Vue de dessus exacte : l'origine pièce en (120 ; 80), les axes de la pièce à 30°, le perçage en ≈ (126,36 ; 88,98) ; le point faux (130 ; 84,6) à ≈ 5,7 mm ; le trou palpé (140 ; 100), lu ≈ (27,32 ; 7,32) dans la pièce](img/cb-graphe-ex3.svg)

**Sur le graphe.**

- **Axes de la pièce (orange).** Ils partent de $(120 \,; 80)$ avec une pente de 30°.
- **Bon perçage (vert).** Il est au bout du chemin « 10 sur $x$ pièce, puis 4,6 sur $y$ pièce ».
- **Point faux (rouge).** Calculé sans rotation, il est décalé de ≈ 5,7 mm.
- **Interprétation.** Le trou mesuré (violet) se lit ≈ 27,32 sur l'axe $x$ de la pièce et ≈ 7,32 sur son axe $y$.

**Décision : on programme le perçage en (126,36 ; 88,98), avec la rotation et le décalage d'origine.**

## Exercice 7 — Recaler une pièce par palpage (exercice pivot : contrôle avant usinage)

**Difficulté : 5/5**

Une pièce rectangulaire est fixée de travers sur la table. Un palpeur touche trois points et donne leurs coordonnées dans les axes de la machine, en mm :

- **Le coin.** $A'(112 \,; 86)$ est l'origine de la pièce.
- **Le même bord.** $B'(208 \,; 114)$ doit être le point $(100 \,; 0)$ de la pièce.
- **L'autre bord.** $D'(95 \,; 143{,}7)$ doit être le point $(0 \,; 60)$ de la pièce.

Il faut percer un trou en $(30 \,; 20)$ sur le dessin de la pièce. Chaque point doit être à moins de 0,1 mm de sa place.

![Exercice 7, la pièce de travers sur la table (schéma à l'échelle, cotes machine en mm) : le palpeur touche A'(112 ; 86), origine de la pièce, et B'(208 ; 114), point de cote x = 100 sur le même bord ; il touche aussi D'(95 ; 143,7), qui doit être le point (0 ; 60) de la pièce ; le perçage est coté (30 ; 20) dans la pièce](img/cb-palpage.svg)

**Rappel.** Sur le [cercle trigonométrique](../fil-3-trigonometrie/radians-cercle-trigo.md), un angle $\theta$ est repéré par le point $(\cos\theta \,; \sin\theta)$ : connaître le cosinus et le sinus suffit à trouver l'angle. La longueur d'un segment se calcule par [Pythagore](pythagore-controle-equerre.md) : $\sqrt{\Delta x^2 + \Delta y^2}$.

1. Calculer $A'B'$ et comparer avec la longueur prévue, 100 mm.
2. En déduire $e^{i\theta} = (z_{B'} - z_{A'}) / 100$, puis l'angle $\theta$ de la pièce.
3. Calculer la position du perçage dans les axes de la machine.
4. Calculer la position de $D'$ sur la pièce avec $z = (z' - z_{A'})\,e^{-i\theta}$. Le point est-il assez près de sa place ? Que décide-t-on ?

**Solution**

1. **Longueur.** $z_{B'} - z_{A'} = 96 + 28i$ et $A'B' = \sqrt{96^2 + 28^2} = \sqrt{10\,000} = 100$ mm : le bord mesure bien 100 mm.
2. **Angle.** $e^{i\theta} = 0{,}96 + 0{,}28i$ : $\cos\theta = 0{,}96$ et $\sin\theta = 0{,}28$, d'où $\theta \approx 16{,}26°$.
3. **Perçage.** $(30 + 20i)(0{,}96 + 0{,}28i) = 23{,}2 + 27{,}6i$, puis on ajoute $z_{A'}$ : le perçage est en $(135{,}2 \,; 113{,}6)$.
4. **Contrôle.** $D'$ se relit $(-0{,}164 \,; 60{,}152)$ au lieu de $(0 \,; 60)$. L'écart vaut $\sqrt{0{,}164^2 + 0{,}152^2} = \sqrt{0{,}05} \approx 0{,}22$ mm, plus que 0,1 mm : la pièce est mal taillée sur ce bord, ou la mesure est fausse.

::: demonstration

**Données.** $z_{A'} = 112 + 86i$, $z_{B'} = 208 + 114i$, $z_{D'} = 95 + 143{,}7i$ ; perçage $(30 \,; 20)$ ; écart permis 0,1 mm.

**On cherche.** L'angle de la pièce, la position du perçage pour la machine, puis la position de $D'$ sur la pièce.

**Raisonnement.** Démonstration directe : module et argument d'un nombre complexe, rotation par $e^{i\theta}$ avec décalage d'origine, puis changement de repère inverse.

**Étape 1, l'orientation.** Le vecteur $\vec{A'B'}$ a pour affixe $96 + 28i$ et pour module $\sqrt{9\,216 + 784} = 100$. En divisant par le module, on garde seulement la direction du bord :

$$e^{i\theta} = \frac{z_{B'} - z_{A'}}{\lvert z_{B'} - z_{A'} \rvert} = \frac{96 + 28i}{100} = 0{,}96 + 0{,}28i$$

Comme $\cos\theta = 0{,}96$ et $\sin\theta = 0{,}28 > 0$, l'angle vaut $\theta = \arccos 0{,}96 \approx 16{,}26°$.

**Étape 2, le perçage.**

:::: calcul La position du perçage
- [3] On tourne : $(30 + 20i)(0{,}96 + 0{,}28i) = 28{,}8 + 8{,}4i + 19{,}2i + 5{,}6\,i^2$.
- [4] Avec $i^2 = -1$ : $28{,}8 - 5{,}6 + (8{,}4 + 19{,}2)\,i = 23{,}2 + 27{,}6i$.
- [1] On ajoute l'origine de la pièce :

  $$z' = 112 + 23{,}2 + (86 + 27{,}6)\,i = 135{,}2 + 113{,}6i$$

::::

**Étape 3, la relecture de D'.** On retire l'origine : $z_{D'} - z_{A'} = -17 + 57{,}7i$. On tourne de $-\theta$ en multipliant par $e^{-i\theta} = 0{,}96 - 0{,}28i$ :

$$(-17 + 57{,}7i)(0{,}96 - 0{,}28i) = -16{,}32 + 16{,}156 + (4{,}76 + 55{,}392)\,i = -0{,}164 + 60{,}152i$$

**Étape 4, l'écart.** On compare au point attendu $(0 \,; 60)$ :

$$\sqrt{0{,}164^2 + 0{,}152^2} = \sqrt{0{,}026\,896 + 0{,}023\,104} = \sqrt{0{,}05} \approx 0{,}224$$

**Conclusion.** La pièce est tournée d'environ 16,26° et le perçage se programme en $(135{,}2 \,; 113{,}6)$. Le point $D'$ est à 0,22 mm de sa place, plus que l'écart permis de 0,1 mm.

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


def pair(point, digits):
    """Coordinates of a point, in brackets."""
    return f"({fr(point.real, digits)} ; {fr(point.imag, digits)})"


edge = EDGE_POINT - ORIGIN
rotation = edge / abs(edge)
hole_machine = HOLE * rotation + ORIGIN
side_in_part = (SIDE_PROBE - ORIGIN) / rotation
gap = abs(side_in_part - SIDE_EXPECTED)
verdict = "accepté" if gap <= TOLERANCE else "trop grand"
print(f"A'B' = {fr(abs(edge))} mm")
print(f"rotation = {fr(rotation.real)} + {fr(rotation.imag)}i")
print(f"angle de la pièce : {fr(degrees(phase(rotation)))}°")
print(f"perçage, axes de la machine : {pair(hole_machine, 1)}")
print(f"D' sur la pièce : {pair(side_in_part, 3)}")
print(f"écart : {fr(gap)} mm -> {verdict}")
```

![Exercice 7, résultats à l'échelle : e^(iθ) = (96 + 28i) / 100 = 0,96 + 0,28i, θ ≈ 16,26° ; le perçage (30 ; 20) est en (135,2 ; 113,6) machine ; D' relu dans la pièce donne (−0,16 ; 60,15) au lieu de (0 ; 60), soit un écart de √0,05 ≈ 0,22 mm, plus que la tolérance de 0,1 mm](img/cb-palpage-graphe.svg)

**Sur le graphe.**

- **Repère de la pièce.** Les flèches orange partent de $A'$ : l'axe $x$ passe par $B'$, l'axe $y$ est tourné de 90° de plus.
- **Perçage.** Le point vert est à 30 mm sur l'axe $x$ de la pièce, puis à 20 mm sur son axe $y$.
- **Interprétation.** À cette échelle, $D'$ semble sur le bord. Le calcul montre un écart de 0,22 mm, invisible à l'œil.

**Décision : on ne perce pas tout de suite. On mesure un autre point du bord y pour savoir si la pièce ou la mesure est en cause.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Où va le point $(5 \,; 2)$ après une multiplication par $i$ ?
2. Une pièce est tournée de 90° sur la table, avec la même origine que la machine. Sur la pièce, un trou est en $(6 \,; 1)$. Où est-il pour la machine ?
3. Calculez $4\,e^{i\,30°} \times 0{,}5\,e^{i\,60°}$ sous forme algébrique.
4. L'origine de la pièce est en $(100 \,; 50)$ sur la machine. Pour relire sur la pièce un point mesuré par la machine, que fait-on en premier : tourner ou retirer le décalage ?
5. Cette question vient du cours sur les matrices et les rotations. Une matrice a un déterminant égal à $-1$ et des colonnes de longueur 1, perpendiculaires. Que fait-elle ?

**Solution**

1. **(−2 ; 5).** Multiplier par $i$ change (x ; y) en (−y ; x). À revoir : [Le nombre i, quart de tour](#le-nombre-i-quart-de-tour).
2. **(−1 ; 6).** Pour un angle de 90°, on multiplie 6 + i par $i$. À revoir : [La base tournée et le changement de coordonnées](#la-base-tournee-et-le-changement-de-coordonnees).
3. **2i.** Les modules donnent 2 et les angles 90°. À revoir : [Les arguments s'additionnent](#les-arguments-s-additionnent).
4. **Retirer le décalage.** On défait les opérations dans l'ordre inverse. À revoir : [Exercice 6](#exercice-6-piece-posee-de-travers-sur-la-table).
5. **C'est un miroir.** Le déterminant négatif montre que le sens est inversé. À revoir : [Matrices et rotations](matrices-rotations.md).

## L'essentiel

- Une base, ce sont deux flèches. Changer de base ne déplace pas le point : ce sont ses coordonnées qui changent.
- Multiplier par $i$ tourne de 90° ; multiplier par $e^{i\theta}$ tourne de $\theta$ :
  - $\boldsymbol{e^{i\theta} = \cos\theta + i\sin\theta}$
- De la pièce vers la machine :
  - $\boldsymbol{z' = z\,e^{i\theta}}$
- De la machine vers la pièce :
  - $\boldsymbol{z = z'\,e^{-i\theta}}$
- Les arguments s'additionnent, les modules se multiplient :
  - $\boldsymbol{r_1 e^{i\theta_1} \times r_2 e^{i\theta_2} = r_1 r_2\,e^{i(\theta_1 + \theta_2)}}$
- Avec un décalage d'origine :
  - $\boldsymbol{z' = z\,e^{i\theta} + z_O}$
- À quoi cela sert : percer une pièce posée de travers, piloter un robot, additionner deux vibrations.
- Image mentale : la même flèche lue avec deux boussoles.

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

## Sources du cours

- [Arnaud Bodin, Benjamin Boutin et Pascal Romon, *Nombres complexes*, Exo7](https://exo7.emath.fr/cours/ch_complexes.pdf) : module, argument, notation exponentielle et produit. Exo7 est un site de cours écrits par des professeurs d'université.

## Vidéos et liens

- [Vidéo — Exo7 : Nombres complexes, partie 3, argument et trigonométrie](https://www.youtube.com/watch?v=k9eqlVv535o)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Passer de la forme trigonométrique à la forme algébrique](https://youtu.be/kmb3-hNiBq8)
- [YouTube — forme exponentielle d'un nombre complexe](https://www.youtube.com/results?search_query=forme+exponentielle+nombre+complexe+terminale)
- [YouTube — rotation et nombres complexes](https://www.youtube.com/results?search_query=rotation+nombres+complexes+terminale)
- [YouTube — changement de repère en mécanique](https://www.youtube.com/results?search_query=changement+de+rep%C3%A8re+m%C3%A9canique+rotation)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
