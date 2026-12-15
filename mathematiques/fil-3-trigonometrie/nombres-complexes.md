---
id: Timmy-MAT-TRI-NCOM-001
titre: Nombres complexes : un point du plan qu'on peut multiplier
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, complexes, forme algébrique, module, argument, forme exponentielle, vibrations]
ordre: 4
resume: La forme algébrique a + ib, le module et l'argument, la forme exponentielle reiθ, puis les complexes comme outil des vibrations : une sinusoïde devient une flèche.
---

> **Fil rouge 3 (trigonométrie & angles)** · **Vient de** : [formules d'addition](formules-addition.md) · [radians et cercle trigonométrique](radians-cercle-trigo.md) · [second degré](../fil-1-linearite/polynomes-second-degre.md) (fil 1) · **Sert à** : [polynômes et racines complexes](polynomes-racines-complexes.md) · [changement de base : multiplier par eⁱᶿ](../fil-2-geometrie-vecteurs/changement-de-base-complexes.md) (fil 2) → [transmissions et vibrations](transmissions-engrenages-vibrations.md) (BUT)

> **Programme officiel** · Programme de mathématiques expertes de terminale générale (BO spécial n° 8 du 25 juillet 2019) · nombres complexes : point de vue algébrique (forme algébrique, conjugué), point de vue géométrique (module, argument, forme trigonométrique), nombres complexes et trigonométrie (forme exponentielle) ; équations polynomiales (équation du second degré à coefficients réels) ; aussi en STI2D (forme algébrique dès la première, forme exponentielle en terminale)

# Ce que la notion représente

## Un nombre qui est aussi un point

<!-- zone-niveau nombre-point-plan : Seconde → Terminale -->
::: niveau Seconde
Dans un repère orthonormé d'origine $O$, un point $M$ est repéré par ses deux coordonnées : $M(a \,; b)$, avec $a$ l'abscisse et $b$ l'ordonnée. On le voit aussi comme le vecteur $\overrightarrow{OM}$, une flèche partant de l'origine.

En Terminale, option mathématiques expertes, ce couple devient un seul nombre, $z = a + ib$ : un **nombre complexe**.
:::

::: niveau Première
Jusqu'ici, un nombre réel se plaçait sur une **droite** graduée, et un point du plan avait deux coordonnées $(a \,; b)$. En Terminale, option mathématiques expertes, on réunit ces deux réels en un seul nombre, $z = a + ib$ : un **nombre complexe**.

Il est représenté par le point $M(a \,; b)$ d'un repère orthonormé, ou par le vecteur $\overrightarrow{OM}$.
:::

::: niveau Terminale
Jusqu'ici, un nombre se plaçait sur une **droite**. Un nombre complexe, lui, se place dans un **plan**. Le nombre $z = a + ib$, avec $a$ et $b$ réels, est représenté par le point $M(a \,; b)$, ou par le vecteur $\overrightarrow{OM}$, dessiné comme une flèche.
:::

- **Affixe.** $z$ est l'affixe du point $M$ et du vecteur $\overrightarrow{OM}$ ; $M$ est le **point image** de $z$.
- **Partie réelle.** $\mathrm{Re}(z) = a$, lue sur l'axe horizontal.
- **Partie imaginaire.** $\mathrm{Im}(z) = b$, lue sur l'axe vertical.
- **Forme algébrique.** C'est l'écriture $z = a + ib$.

Placer des points dans un plan, on savait déjà le faire avec des coordonnées. La nouveauté des complexes est ailleurs : on sait les **multiplier** entre eux, et cette multiplication a un sens géométrique très simple. C'est ce qui les rend si pratiques pour tout ce qui tourne.

::: facile
Un nombre complexe est un **point** du plan.
On écrit ce nombre $z = a + ib$.
Les lettres $a$ et $b$ sont 2 nombres réels.
On lit $a$ sur l'axe horizontal : c'est la **partie réelle**.
On lit $b$ sur l'axe vertical : c'est la **partie imaginaire**.
On peut multiplier 2 nombres complexes.
Le produit allonge la flèche et la fait tourner.
:::

## Le nombre i : un quart de tour

<!-- zone-niveau i-quart-de-tour : Seconde → Terminale -->
::: niveau Seconde
Faisons tourner le vecteur $\overrightarrow{OA}$, avec $A(1 \,; 0)$, d'un quart de tour (90°) autour de $O$, dans le sens inverse des aiguilles d'une montre. Il arrive sur le point $(0 \,; 1)$. Recommençons : on passe par $(-1 \,; 0)$, puis $(0 \,; -1)$, et on revient en $(1 \,; 0)$.

En Terminale, le point $(0 \,; 1)$ devient le nombre $i$ : **multiplier par $i$ fait ce quart de tour**.
:::

::: niveau Première
Sur le cercle trigonométrique, le point $J(0 \,; 1)$ est l'image du réel $\frac{\pi}{2}$ : un quart de tour dans le sens direct depuis $I(1 \,; 0)$.

En Terminale, $J$ devient le nombre $i$, et l'on décide que **multiplier par $i$ fait tourner d'un quart de tour**. En partant de 1, on fait le tour : $1 \to i \to -1 \to -i \to 1$, images des réels $0$, $\frac{\pi}{2}$, $\pi$, $\frac{3\pi}{2}$ et $2\pi$.
:::

::: niveau Terminale
Le nombre $i$ est le point $(0 \,; 1)$, un cran au-dessus de l'origine. On décide que **multiplier par $i$ fait tourner d'un quart de tour** dans le sens direct. En partant de 1 et en multipliant plusieurs fois par $i$, on fait le tour : $1 \to i \to -1 \to -i \to 1$.
:::

Multiplier deux fois par $i$, c'est faire un demi-tour, et un demi-tour envoie 1 sur $-1$. D'où la règle qui surprend au début :

$$i^2 = -1$$

Un demi-tour fait exactement cela. Aucun nombre réel n'a un carré négatif. Un nombre qui **tourne**, si.

::: facile
Le nombre $i$ est le point $(0 \,; 1)$.
Multiplier par $i$ fait tourner d'**1 quart de tour**.
2 quarts de tour font 1 demi-tour.
1 demi-tour envoie le point 1 sur le point $-1$.
Donc $i \times i = -1$.
:::

## Le vecteur : une longueur et un angle

Le vecteur $\overrightarrow{OM}$ peut aussi se décrire par sa **longueur** et sa **direction** :

- **Module.** La longueur $OM$, notée $|z|$ ou $r$ : l'hypoténuse d'un triangle rectangle de côtés $|a|$ et $|b|$.
- **Argument.** Une mesure de l'angle orienté entre l'axe des réels et $\overrightarrow{OM}$, notée $\arg z$ ou $\theta$, définie à un multiple de $2\pi$ près.
- **Passage.** Par la trigonométrie : $a = r\cos\theta$ et $b = r\sin\theta$.

![1. Le point z = a + ib dans le plan, avec ses coordonnées a et b, sa longueur r et son angle θ. 2. Multiplier par i fait tourner d'un quart de tour : 1, i, −1, −i, puis retour à 1. 3. Le produit de z₁ (longueur 2, angle 15°) et z₂ (longueur 1,5, angle 40°) est une flèche de longueur 3 et d'angle 55°](img/nombres-complexes-plan.svg)

## Multiplier, c'est allonger et tourner

<!-- zone-niveau multiplier-allonger-tourner : Seconde → Terminale -->
::: niveau Seconde
Regardez le dessin 3 : deux vecteurs partent de l'origine. Le premier a pour longueur 2 et fait un angle de 15° avec l'axe horizontal ; le second a pour longueur 1,5 et un angle de 40°.

En Terminale, on définit leur produit avec les complexes. C'est le vecteur de longueur $2 \times 1{,}5 = 3$ et d'angle $15° + 40° = 55°$ : on **multiplie les longueurs** et on **additionne les angles**.
:::

::: niveau Première
Voici la propriété centrale, vue en Terminale : pour multiplier deux complexes, on **multiplie leurs longueurs** et on **additionne leurs angles** (dessin 3). Prenons une flèche de longueur 2 et d'angle $\frac{\pi}{12}$ (15°), et une flèche de longueur 1,5 et d'angle $\frac{2\pi}{9}$ (40°). Leur produit est une flèche de longueur 3 et d'angle $\frac{11\pi}{36}$ (55°).

Multiplier par $i$ (longueur 1, angle $\frac{\pi}{2}$) ne change pas la longueur et ajoute $\frac{\pi}{2}$ : c'est bien le quart de tour.
:::

::: niveau Terminale
Voici la propriété centrale : pour multiplier deux complexes, on **multiplie leurs longueurs** et on **additionne leurs angles** (dessin 3). Multiplier par $i$ (longueur 1, angle 90°) ne change pas la longueur et ajoute 90° : c'est bien le quart de tour.
:::

Pour écrire cela simplement, on note $e^{i\theta}$ la flèche de longueur 1 et d'angle $\theta$. La règle « les angles s'additionnent quand on multiplie » devient $e^{ia} \cdot e^{ib} = e^{i(a + b)}$, la même règle que pour les puissances ordinaires. Tout complexe s'écrit alors $z = r\,e^{i\theta}$ : une longueur $r$ fois une direction $e^{i\theta}$.

```mermaid
flowchart TB
    Z["z = a + ib<br/>point (a ; b)"] --> M["Module<br/>r = √(a² + b²)<br/>longueur"]
    Z --> A["Argument θ<br/>angle de la flèche"]
    M --> E["Forme exp.<br/>z = r·eⁱᶿ"]
    A --> E
    E --> P["Produit z₁·z₂<br/>longueurs ×<br/>angles +"]
```

::: facile
Pour multiplier 2 nombres complexes, on fait 2 choses.
- On **multiplie** les longueurs des flèches.
- On **additionne** leurs angles.
Multiplier par $i$ ajoute 90° : c'est 1 quart de tour.
:::

## Pourquoi un mécanicien s'en sert

<!-- zone-niveau mecanicien-vibrations : Seconde → Terminale -->
::: niveau Seconde
Tout ce qui tourne ou vibre se décrit par une longueur et un angle : un bras de robot, une manivelle, une vibration.

Deux vibrations de 3 µm et 4 µm, décalées d'un quart de tour, s'ajoutent comme deux vecteurs perpendiculaires. L'amplitude totale est donc l'hypoténuse : $\sqrt{3^2 + 4^2} = 5$ µm, et non 7 µm. Les complexes de Terminale ramènent ces calculs à de l'algèbre.
:::

::: niveau Première
Tout ce qui tourne ou vibre se décrit par une longueur et un angle : un bras de robot, une manivelle, une vibration d'amplitude $A$.

Deux vibrations de même fréquence, d'amplitudes 3 µm et 4 µm et décalées d'un quart de tour ($\frac{\pi}{2}$), s'ajoutent comme deux flèches perpendiculaires. L'amplitude totale est donc l'hypoténuse, $\sqrt{3^2 + 4^2} = 5$ µm, et non 7 µm. Avec les complexes de Terminale, faire tourner devient multiplier, et la trigonométrie devient de l'algèbre.
:::

::: niveau Terminale
Tout ce qui tourne ou vibre se décrit par une longueur et un angle : un bras de robot, une manivelle, une vibration (amplitude et phase). Avec les complexes, faire tourner devient multiplier, et additionner deux vibrations devient additionner deux flèches. Les calculs de trigonométrie, longs et pleins de pièges, se réduisent à de l'algèbre.
:::

> **À retenir** : un complexe a deux écritures. La forme **algébrique** $a + ib$ sert à additionner ; la forme **exponentielle** $r e^{i\theta}$ sert à multiplier et à tourner.

# Les formules

## Calculer en forme algébrique

On calcule comme avec des expressions littérales. Une seule différence : dès que $i^2$ apparaît, on le remplace par $-1$.

Pour l'addition, on ajoute les parties réelles entre elles, puis les parties imaginaires entre elles. C'est l'addition de deux vecteurs :

$$(a + ib) + (c + id) = (a + c) + i(b + d)$$

Pour le produit, on développe, puis $i \cdot i = -1$ fait passer le terme $bd$ dans la partie réelle :

$$(a + ib)(c + id) = ac + iad + ibc + i^2 bd = (ac - bd) + i(ad + bc)$$

## Le conjugué, pour diviser

Le **conjugué** de $z = a + ib$ est son symétrique par rapport à l'axe horizontal, $\bar{z} = a - ib$. Son intérêt : un complexe multiplié par son conjugué donne un nombre **réel**, le carré de la longueur :

$$z\,\bar{z} = (a + ib)(a - ib) = a^2 - i^2 b^2 = a^2 + b^2$$

![1. z = 3 + 4i et son conjugué 3 − 4i, symétriques par rapport à l'axe réel ; z·z̄ = 9 + 16 = 25 = |z|². 2. Module 5 et argument ≈ 53,1° de z : cos θ = 3/5, sin θ = 4/5. 3. z² − 2z + 5 = 0 a Δ = −16 et deux racines conjuguées 1 + 2i et 1 − 2i, au-dessus et au-dessous de l'abscisse 1 du sommet de la parabole x² − 2x + 5](img/nombres-complexes-formules.svg)

**Ce que cela représente.**

- **Données.** Panneau 1 du dessin : $z = 3 + 4i$ en bleu et son conjugué $\bar{z} = 3 - 4i$ en orange, son reflet dans l'axe réel.
- **Méthode.** On applique $z\,\bar{z} = a^2 + b^2$ avec $a = 3$ et $b = 4$.
- **Résultat.** On obtient un réel :

  $$z\,\bar{z} = 3^2 + 4^2 = 9 + 16 = 25 = 5^2$$

- **Interprétation.** C'est le carré de la longueur de la flèche : multiplier par le conjugué « nettoie » le dénominateur d'une division.

Pour diviser, on multiplie en haut et en bas par le conjugué du dénominateur. Le bas devient réel, et on sait diviser par un réel :

$$\frac{z_1}{z_2} = \frac{z_1\,\bar{z_2}}{z_2\,\bar{z_2}} = \frac{z_1\,\bar{z_2}}{|z_2|^2}$$

## Module, argument, forme exponentielle

Le module est la longueur du vecteur ; d'après le théorème de Pythagore :

$$|z| = r = \sqrt{a^2 + b^2}$$

L'argument se trouve avec le cosinus **et** le sinus, pour être sûr du quadrant :

$$\cos\theta = \frac{a}{r} \qquad \sin\theta = \frac{b}{r}$$

**Ce que cela représente.**

- **Données.** Panneau 2 du dessin : la flèche de $3 + 4i$ forme avec les axes un triangle rectangle de côtés 3 et 4.
- **Méthode.** Sa longueur est l'hypoténuse : $r = \sqrt{3^2 + 4^2} = \sqrt{25} = 5$.
- **Résultat.** Son angle $\theta$ (arc vert) vérifie :

  $$\cos\theta = \frac{3}{5} = 0{,}6 \qquad \sin\theta = \frac{4}{5} = 0{,}8 \qquad \theta \approx 53{,}1°$$

- **Interprétation.** $\cos\theta > 0$ et $\sin\theta > 0$ : la flèche est bien dans le premier quart du plan.

La forme exponentielle rassemble les deux, et la relation d'Euler fait le lien avec la forme algébrique :

$$z = r\,e^{i\theta} = r(\cos\theta + i\sin\theta)$$

## Multiplier et élever à une puissance

En forme exponentielle, le produit se lit directement : longueurs multipliées, angles additionnés.

$$r_1 e^{i\theta_1} \cdot r_2 e^{i\theta_2} = r_1 r_2\, e^{i(\theta_1 + \theta_2)}$$

Pourquoi est-ce vrai ? En développant $(\cos a + i\sin a)(\cos b + i\sin b)$, la partie réelle vaut $\cos a\cos b - \sin a\sin b$ et la partie imaginaire $\sin a\cos b + \cos a\sin b$ : ce sont exactement les [formules d'addition](formules-addition.md), soit $\cos(a + b)$ et $\sin(a + b)$.

Une puissance $n$, c'est $n$ fois le même produit : la longueur est élevée à la puissance $n$, l'angle est multiplié par $n$ (formule de Moivre).

$$\left(r e^{i\theta}\right)^n = r^n e^{in\theta}$$

## Le second degré quand Δ < 0

Dans les réels, $\Delta < 0$ voulait dire « pas de solution », parce qu'on ne savait pas prendre la racine d'un nombre négatif. Avec $i^2 = -1$, on le sait : $\Delta = i^2 \times (-\Delta)$, donc $\Delta$ est le carré de $i\sqrt{-\Delta}$. La formule habituelle donne deux racines **conjuguées** :

$$z_{1,2} = \frac{-b \pm i\sqrt{-\Delta}}{2a}$$

**Ce que cela représente.**

- **Données.** Panneau 3 du dessin : l'équation $z^2 - 2z + 5 = 0$.
- **Méthode.** $\Delta = (-2)^2 - 4 \times 1 \times 5 = 4 - 20 = -16 < 0$, donc $\sqrt{-\Delta} = 4$.
- **Résultat.** Les deux racines sont conjuguées :

  $$z_{1,2} = \frac{2 \pm 4i}{2} = 1 \pm 2i$$

- **Interprétation.** La parabole grise $x^2 - 2x + 5 = (x - 1)^2 + 4$, de sommet $(1 \,; 4)$, ne coupe jamais l'axe. Les racines (points violets) sont à la verticale du sommet, à la hauteur $\pm 2 = \pm\sqrt{4}$.

| Notion | Signification | Exemple GMP |
|---|---|---|
| $a + ib$ | coordonnées du point | position dans le plan d'une pièce |
| $\lvert z \rvert$ | longueur de la flèche | amplitude d'une vibration |
| $\arg z = \theta$ | angle de la flèche | phase d'une vibration, angle d'un bras |
| $e^{i\theta}$ | rotation de $\theta$ | changement de repère, rotation d'une pièce |

En classe : les complexes sont au programme de l'enseignement optionnel **mathématiques expertes** de terminale, puis du BUT (électricité, vibrations, repères).

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Formules<br/>d'addition (Tle)"] --> N["Complexes (Tle)<br/>a + ib et r·eⁱᶿ"]
    S["Second degré<br/>Δ < 0 (fil 1)"] --> N
    N --> E1["Rotations (fil 2)<br/>× eⁱᶿ = tourner"]
    N --> E2["Vibrations (BUT)<br/>une sinusoïde<br/>= une flèche"]
```

Les formules d'addition étaient longues ; avec les complexes elles tiennent en une ligne : $e^{ia} \cdot e^{ib} = e^{i(a + b)}$. Développer les deux côtés redonne exactement $\cos(a + b)$ et $\sin(a + b)$.

Le second degré gagne aussi : quand $\Delta < 0$, l'équation a quand même deux solutions, complexes. Cela sert dès le BUT. L'équation d'un système masse-ressort-amortisseur est un second degré. Des racines complexes y signifient que la pièce **vibre**, et leur partie imaginaire donne la fréquence des oscillations.

Dans le fil 2, multiplier par $e^{i\theta}$ servira à [changer de repère](../fil-2-geometrie-vecteurs/changement-de-base-complexes.md) : tourner les axes revient à tourner les points dans l'autre sens.

# Exemple travaillé

Soit $z_1 = 3 + 4i$ et $z_2 = 1 - 2i$. Calculer la somme, le produit, le quotient et les modules.

**Étape 1, somme.** On additionne parties réelles et parties imaginaires séparément :

$$z_1 + z_2 = (3 + 1) + i(4 - 2) = 4 + 2i$$

**Étape 2, produit.** On développe les quatre termes, puis on remplace $i^2$ par $-1$ :

$$z_1 z_2 = 3 - 6i + 4i - 8i^2$$

$$z_1 z_2 = 3 + 8 - 2i = 11 - 2i$$

**Étape 3, quotient.** Le conjugué de $z_2 = 1 - 2i$ est $1 + 2i$. On multiplie en haut et en bas :

$$\frac{z_1}{z_2} = \frac{(3 + 4i)(1 + 2i)}{(1 - 2i)(1 + 2i)}$$

En bas, $1^2 + 2^2 = 5$ (le carré du module). En haut, on développe :

$$\frac{z_1}{z_2} = \frac{3 + 6i + 4i + 8i^2}{5} = \frac{-5 + 10i}{5} = -1 + 2i$$

**Étape 4, vérifier** le quotient en le multipliant par $z_2$ : on doit retrouver $z_1$.

$$(-1 + 2i)(1 - 2i) = -1 + 2i + 2i - 4i^2 = 3 + 4i \;✓$$

**Étape 5, modules.** $|z_1| = \sqrt{9 + 16} = 5$ et $|z_2| = \sqrt{1 + 4} = \sqrt{5}$. Le produit doit avoir pour module $5\sqrt{5}$ :

$$|z_1 z_2| = |11 - 2i| = \sqrt{121 + 4} = \sqrt{125} = 5\sqrt{5} \;✓$$

Les modules se sont bien multipliés, comme les longueurs des flèches.

![1. Les flèches z₁ = 3 + 4i et z₂ = 1 − 2i, et leur somme 4 + 2i, diagonale du parallélogramme. 2. Le produit 11 − 2i, de longueur 5√5 et d'angle ≈ −10,3°, et le quotient −1 + 2i, de longueur √5 et d'angle ≈ 116,6°](img/nombres-complexes-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** On met la flèche $z_2$ au bout de $z_1$ (pointillés) : la flèche verte $z_1 + z_2 = 4 + 2i$ est la diagonale du parallélogramme.
- **Arguments.** La calculatrice donne, à partir du cosinus et du sinus :

  $$\cos(\arg z_1) = \frac{3}{5} \text{ et } \sin(\arg z_1) = \frac{4}{5} \quad \text{donc} \quad \arg z_1 \approx 53{,}1°$$

  De même pour $z_2$ :

  $$\cos(\arg z_2) = \frac{1}{\sqrt{5}} \text{ et } \sin(\arg z_2) = \frac{-2}{\sqrt{5}} \quad \text{donc} \quad \arg z_2 \approx -63{,}4°$$

- **Produit.** Angle $53{,}1° + (-63{,}4°) \approx -10{,}3°$, longueur $5 \times \sqrt{5} \approx 11{,}2$ : la flèche de $11 - 2i$ pointe un peu sous l'axe.
- **Quotient.** Angle $53{,}1° - (-63{,}4°) \approx 116{,}6°$, longueur $5/\sqrt{5} = \sqrt{5} \approx 2{,}2$ : la flèche de $-1 + 2i$ est en haut à gauche.
- **Interprétation.** Le panneau 2, à une échelle deux fois plus petite, montre que multiplier ajoute les angles et diviser les soustrait.

# Pièges classiques

> **Piège classique** : oublier que $i^2 = -1$. Dans $(3 + 4i)(1 - 2i)$, le terme $4i \times (-2i) = -8i^2 = +8$ change de signe. C'est l'erreur la plus fréquente des calculs de produits.

> **Piège n°2** : calculer l'argument avec la seule tangente $\frac{b}{a}$ quand $a < 0$. Pour $z = -2 + 2i$, le quotient $b / a$ vaut $-1$ et la touche Arctan donne $-45°$, alors que le vecteur pointe en haut à gauche : un argument est $135°$. On lit l'angle avec $\cos\theta = a/r$ **et** $\sin\theta = b/r$, et on vérifie le quadrant sur un dessin.

> **Piège n°3** : écrire $|a + ib| = a + b$. Le module est une longueur (théorème de Pythagore) : $|3 + 4i| = 5$, pas 7.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Second degré avec Δ < 0

Résoudre dans $\mathbb{C}$ l'équation $z^2 + 2z + 5 = 0$.

**Solution**

On lit $a = 1$, $b = 2$, $c = 5$.

1. **Discriminant.**

   $$\Delta = 2^2 - 4 \times 1 \times 5 = 4 - 20 = -16$$

   $\Delta < 0$ : pas de racine réelle, mais deux racines complexes conjuguées. On a $-\Delta = 16$, donc $\sqrt{-\Delta} = 4$.

2. **Racines.**

   $$z_{1,2} = \frac{-2 \pm 4i}{2} = -1 \pm 2i$$

3. **Vérification** pour $z_1 = -1 + 2i$. On calcule d'abord le carré :

   $$(-1 + 2i)^2 = 1 - 4i + 4i^2 = -3 - 4i$$

   Puis on remplace dans l'équation :

   $$-3 - 4i + 2(-1 + 2i) + 5 = -3 - 2 + 5 + i(-4 + 4) = 0 \;✓$$

::: demonstration

**Données.** L'équation $z^2 + 2z + 5 = 0$, du second degré à coefficients réels : $a = 1$, $b = 2$, $c = 5$.

**On cherche.** Ses solutions dans $\mathbb{C}$.

**Raisonnement.** Démonstration directe : le signe du discriminant donne la forme des solutions, puis on vérifie en remplaçant.

**Étape 1, le discriminant.**

$$\Delta = b^2 - 4ac$$

On remplace $a$, $b$ et $c$ par leurs valeurs :

$$\Delta = 2^2 - 4 \times 1 \times 5 = 4 - 20 = -16$$

**Étape 2, les solutions.** $\Delta < 0$, donc l'équation a deux solutions complexes conjuguées :

$$z_1 = \frac{-b + i\sqrt{-\Delta}}{2a} \qquad z_2 = \frac{-b - i\sqrt{-\Delta}}{2a}$$

Comme $-\Delta = 16$, on a $\sqrt{-\Delta} = 4$ ; on remplace et on simplifie par 2 :

$$z_1 = \frac{-2 + 4i}{2} = -1 + 2i \qquad z_2 = \frac{-2 - 4i}{2} = -1 - 2i$$

**Étape 3, la vérification pour $z_1$.**

On développe le carré avec $(u + v)^2 = u^2 + 2uv + v^2$, puis on remplace $i^2$ par $-1$ :

$$z_1^2 = (-1 + 2i)^2 = 1 - 4i + 4i^2 = 1 - 4i - 4 = -3 - 4i$$

On remplace dans le membre de gauche, puis on regroupe parties réelles et parties imaginaires :

$$z_1^2 + 2z_1 + 5 = (-3 - 4i) + (-2 + 4i) + 5 = (-3 - 2 + 5) + i(-4 + 4) = 0$$

**Conclusion.** L'ensemble des solutions dans $\mathbb{C}$ est $\{-1 + 2i \,;\, -1 - 2i\}$.

:::

```python run
import cmath

a, b, c = 1, 2, 5
delta = b**2 - 4 * a * c
z1 = (-b + cmath.sqrt(delta)) / (2 * a)
z2 = (-b - cmath.sqrt(delta)) / (2 * a)
print(f"Δ = {delta} ; z1 = {z1} ; z2 = {z2}")
print(f"contrôle : z1² + 2 z1 + 5 = {z1**2 + 2 * z1 + 5}")
```

![1. La parabole y = x² + 2x + 5, de sommet (−1 ; 4), reste au-dessus de l'axe. 2. Dans le plan complexe, les deux racines −1 + 2i et −1 − 2i, symétriques par rapport à l'axe réel](img/nombres-complexes-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** La courbe de $x^2 + 2x + 5 = (x + 1)^2 + 4$ a son sommet en $(-1 \,; 4)$, au-dessus de l'axe : pas de racine réelle, c'est ce que dit $\Delta < 0$.
- **Panneau 2.** Les deux racines $-1 \pm 2i$ : partie réelle $-1$, l'abscisse du sommet ; partie imaginaire $\pm 2 = \pm\sqrt{4}$, liée à la hauteur du sommet.
- **Interprétation.** Les racines sont conjuguées, donc symétriques par rapport à l'axe réel.

## Exercice 2 — Forme exponentielle et puissance

Soit $z = -2 + 2i$.

1. Donner le module et un argument de $z$, puis sa forme exponentielle.
2. En déduire $z^3$ sous forme exponentielle, puis algébrique. Vérifier par le calcul direct.

**Solution**

1. **Module et argument.** La longueur :

   $$r = \sqrt{(-2)^2 + 2^2} = \sqrt{8} = 2\sqrt{2}$$

   L'angle, avec le cosinus et le sinus :

   $$\cos\theta = \frac{-2}{2\sqrt{2}} = -\frac{\sqrt{2}}{2} \qquad \sin\theta = \frac{2}{2\sqrt{2}} = \frac{\sqrt{2}}{2}$$

   Cosinus négatif et sinus positif : la flèche pointe en haut à gauche, dans le deuxième quart. Donc $\theta = \frac{3\pi}{4}$ (135°) et $z = 2\sqrt{2}\,e^{i\,3\pi/4}$.

2. **Puissance** par Moivre : la longueur au cube, l'angle multiplié par 3.

   $$z^3 = (2\sqrt{2})^3\,e^{i\,9\pi/4}$$

   $(2\sqrt{2})^3 = 8 \times 2\sqrt{2} = 16\sqrt{2}$. Et $\frac{9\pi}{4} = 2\pi + \frac{\pi}{4}$ : un tour complet ne change rien, il reste $\frac{\pi}{4}$.

   $$z^3 = 16\sqrt{2}\,e^{i\pi/4} = 16\sqrt{2}\left(\frac{\sqrt{2}}{2} + i\frac{\sqrt{2}}{2}\right) = 16 + 16i$$

   **Calcul direct** pour vérifier :

   $$z^2 = (-2 + 2i)^2 = 4 - 8i + 4i^2 = -8i$$

   $$z^3 = -8i(-2 + 2i) = 16i - 16i^2 = 16 + 16i \;✓$$

   La forme exponentielle demande moins de calculs. L'écart grandit avec la puissance : pour $z^{10}$, le calcul direct serait très long.

::: demonstration

**Données.** $z = -2 + 2i$.

**On cherche.** Le module, un argument et la forme exponentielle de $z$, puis $z^3$.

**Raisonnement.** Démonstration directe : le module et un argument donnent la forme exponentielle, puis la formule de Moivre donne $z^3$.

**Étape 1, le module.**

$$|z| = \sqrt{(-2)^2 + 2^2} = \sqrt{8} = 2\sqrt{2}$$

**Étape 2, un argument.** Un argument $\theta$ vérifie :

$$\cos\theta = \frac{-2}{2\sqrt{2}} = -\frac{\sqrt{2}}{2} \qquad \sin\theta = \frac{2}{2\sqrt{2}} = \frac{\sqrt{2}}{2}$$

Ce sont le cosinus et le sinus de $\frac{3\pi}{4}$, donc $\theta = \frac{3\pi}{4}$ convient et :

$$z = 2\sqrt{2}\,e^{i\frac{3\pi}{4}}$$

**Étape 3, la puissance.** D'après la formule de Moivre ([sa démonstration](https://www.demonstrations-mathematiques.com/formule-de-moivre/)), $\left(r e^{i\theta}\right)^3 = r^3 e^{3i\theta}$ :

$$z^3 = \left(2\sqrt{2}\right)^3 e^{i\frac{9\pi}{4}} = 16\sqrt{2}\,e^{i\frac{9\pi}{4}}$$

Comme $\frac{9\pi}{4} = 2\pi + \frac{\pi}{4}$ et qu'un argument est défini à $2\pi$ près :

$$z^3 = 16\sqrt{2}\,e^{i\frac{\pi}{4}}$$

**Étape 4, la forme algébrique.**

$$z^3 = 16\sqrt{2}\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right) = 16\sqrt{2} \times \frac{\sqrt{2}}{2}(1 + i) = 16 + 16i$$

**Conclusion.** $z = 2\sqrt{2}\,e^{i\frac{3\pi}{4}}$ et $z^3 = 16\sqrt{2}\,e^{i\frac{\pi}{4}} = 16 + 16i$.

:::

```python run
import cmath
from math import degrees

z = complex(-2, 2)
r, theta = cmath.polar(z)
print(f"|z| = {r:.4f} (2√2 = {2 * 2 ** 0.5:.4f}) ; arg z = {degrees(theta):.0f}°")
print(f"z³ = {z**3}")
```

![Dans le plan complexe, à la même échelle : z = −2 + 2i à 135°, z² = −8i à 270°, z³ = 16 + 16i à 45°](img/nombres-complexes-graphe-ex2.svg)

**Sur le graphe.**

- **Longueurs.** Elles sont multipliées par $|z| = 2\sqrt{2}$ à chaque puissance :

  $$|z| = 2\sqrt{2} \approx 2{,}83 \qquad |z^2| = (2\sqrt{2})^2 = 8 \qquad |z^3| = (2\sqrt{2})^3 = 16\sqrt{2} \approx 22{,}6$$

- **Angles.** Ils augmentent de 135° à chaque fois : 135°, puis 270° (la flèche $-8i$ pointe vers le bas), puis $405° = 360° + 45°$.
- **Interprétation.** Après un tour complet, la flèche de $z^3$ pointe à 45°, sur la diagonale : ses deux coordonnées sont égales, $16 + 16i$.

## Exercice 3 — Deux vibrations en une flèche (exercice pivot : maintenance)

**Énoncé.** On reprend les deux vibrations de l'exercice 3 des [formules d'addition](formules-addition.md) : sur le bâti d'une machine, un balourd donne $x_1(t) = 3\cos(\omega t)$ et un moteur voisin $x_2(t) = 4\sin(\omega t)$ (µm).

Une vibration $R\cos(\omega t + \varphi)$ est la projection sur l'axe réel d'une flèche de longueur $R$ qui tourne à la vitesse $\omega$ (dessin 1). Comme toutes les flèches tournent ensemble, on peut les figer à l'instant $t = 0$ : on représente la vibration par la flèche complexe $R\,e^{i\varphi}$, son **amplitude complexe**.

![1. Une flèche de longueur R tourne à la vitesse ω ; sa projection sur l'axe réel est la vibration x(t) = R cos(ωt + φ). 2. Les flèches des deux vibrations, 3 sur l'axe réel et −4i vers le bas, s'ajoutent en une flèche 3 − 4i de longueur 5 et d'angle ≈ −53,1°](img/nombres-complexes-vibrations.svg)

1. Donner l'amplitude complexe de $x_1$, puis celle de $x_2$ (on écrira $\sin(\omega t) = \cos(\omega t - 90°)$).
2. Additionner les deux flèches et en déduire l'amplitude et la phase de la vibration totale.
3. Comparer avec le calcul trigonométrique : qu'a-t-on gagné ?

**Solution**

1. **Flèches.** $x_1 = 3\cos(\omega t)$ a pour amplitude 3 et pour phase 0 : sa flèche est le réel $3$.

   Pour $x_2$, on transforme le sinus en cosinus : un sinus est un cosinus en retard d'un quart de tour, $\sin(\omega t) = \cos(\omega t - 90°)$. Amplitude 4, phase $-90°$ :

   $$4\,e^{-i\pi/2} = 4(\cos(-90°) + i\sin(-90°)) = -4i$$

2. **Somme.** Les flèches s'additionnent comme des vecteurs (dessin 2) :

   $$3 + (-4i) = 3 - 4i$$

   Sa longueur donne l'amplitude :

   $$|3 - 4i| = \sqrt{9 + 16} = 5$$

   Son angle donne la phase : $\cos\varphi = 0{,}6$ et $\sin\varphi = -0{,}8$, flèche vers le bas à droite, donc $\varphi \approx -53{,}1°$.

   $$x(t) \approx 5\cos(\omega t - 53{,}1°)$$

   Amplitude **5 µm**, comme avec les formules d'addition.

3. **Ce qu'on gagne.**

   - **Méthode.** Le même résultat, avec une simple addition de deux flèches au lieu d'une formule à développer ; avec trois, quatre ou dix sources, on additionne encore les flèches.
   - **Usage.** **C'est pour cela qu'en électricité et en vibrations on travaille en complexes.** Une somme de sinusoïdes de même fréquence devient une somme de points du plan. La phase se lit directement : c'est un angle.

::: demonstration

**Données.** $x_1(t) = 3\cos(\omega t)$ et $x_2(t) = 4\sin(\omega t) = 4\cos\left(\omega t - \frac{\pi}{2}\right)$, en µm.

**On cherche.** L'amplitude $R$ et la phase $\varphi$ de $x = x_1 + x_2 = R\cos(\omega t + \varphi)$.

**Raisonnement.** Démonstration directe : on associe à chaque vibration son amplitude complexe, on les additionne, puis le module et l'argument donnent $R$ et $\varphi$.

**Étape 1, les amplitudes complexes.** À une vibration $R\cos(\omega t + \varphi)$, on associe le complexe $R\,e^{i\varphi}$ :

$$\underline{X_1} = 3\,e^{i0} = 3$$

Pour $x_2$, la phase vaut $-\dfrac{\pi}{2}$ ; on développe avec $e^{-i\theta} = \cos\theta - i\sin\theta$ :

$$\underline{X_2} = 4\,e^{-i\frac{\pi}{2}} = 4\left(\cos\frac{\pi}{2} - i\sin\frac{\pi}{2}\right) = -4i$$

**Étape 2, la somme.** Les vibrations ont la même pulsation : $x_1(t) + x_2(t) = \mathrm{Re}\big(\underline{X_1}\,e^{i\omega t}\big) + \mathrm{Re}\big(\underline{X_2}\,e^{i\omega t}\big) = \mathrm{Re}\big((\underline{X_1} + \underline{X_2})\,e^{i\omega t}\big)$, car la partie réelle d'une somme est la somme des parties réelles. L'amplitude complexe de la somme est donc la somme des amplitudes complexes :

$$\underline{X} = 3 - 4i$$

**Étape 3, module et argument.**

$$R = |3 - 4i| = \sqrt{3^2 + (-4)^2} = \sqrt{25} = 5$$

L'argument se lit avec le cosinus et le sinus, $\cos\varphi = \dfrac{a}{R}$ et $\sin\varphi = \dfrac{b}{R}$ :

$$\cos\varphi = \frac{3}{5} \qquad \sin\varphi = -\frac{4}{5}$$

La calculatrice donne $\varphi \approx -53{,}1°$.

**Conclusion.** $x(t) \approx 5\cos(\omega t - 53{,}1°)$ : amplitude 5 µm, comme avec les formules d'addition.

:::

```python run
import cmath
from math import degrees, pi

AMPLITUDE_1 = 3  # µm, balourd : 3 cos(ωt)
AMPLITUDE_2 = 4  # µm, moteur : 4 sin(ωt)
PHASE_2 = -pi / 2  # sin(ωt) = cos(ωt − π/2)

arrow_1 = AMPLITUDE_1 * cmath.exp(0j)
arrow_2 = AMPLITUDE_2 * cmath.exp(1j * PHASE_2)
total = arrow_1 + arrow_2
amplitude, phase = cmath.polar(total)
print(f"X = {total.real:.3f} {total.imag:+.3f} i ; R = {amplitude:.2f} µm ; φ ≈ {degrees(phase):.1f}°")
```

![Les vibrations x₁ = 3 cos ωt (bleu), x₂ = 4 sin ωt (orange) et leur somme x ≈ 5 cos(ωt − 53,1°) (vert), qui vaut 3 en ωt = 0 et culmine à 5 en ωt ≈ 53,1°](img/nombres-complexes-graphe-ex3.svg)

**Sur le graphe.**

- **Lien.** La vibration est la partie réelle de la flèche qui tourne : $x(t) = \mathrm{Re}\big((3 - 4i)\,e^{i\omega t}\big)$.
- **En $\omega t = 0$.** La flèche est figée sur $3 - 4i$ : la courbe verte part de $\mathrm{Re}(3 - 4i) = 3$.
- **En $\omega t \approx 53{,}1°$.** La flèche est couchée sur l'axe réel : la courbe atteint son maximum, $|3 - 4i| = 5$.
- **Pointillés.** Les courbes $x_1$ et $x_2$, dont la somme point par point donne la courbe verte.
- **Interprétation.** Le plan complexe et le graphe dans le temps disent la même chose : amplitude 5, retard d'environ 53,1°.

# Ce qu'il faut retenir

- Un point du plan qu'on sait multiplier :
  - $\boldsymbol{z = a + ib}$
  - $\boldsymbol{i^2 = -1}$
- Module (longueur), argument (angle), forme exponentielle :
  - $\boldsymbol{|z| = \sqrt{a^2 + b^2}}$
  - $\boldsymbol{z = r\,e^{i\theta}}$
- Multiplier : modules multipliés, arguments additionnés. Diviser : multiplier par le conjugué.
  - $\boldsymbol{r_1 e^{i\theta_1} \cdot r_2 e^{i\theta_2} = r_1 r_2\, e^{i(\theta_1 + \theta_2)}}$
- Si le discriminant est négatif, $\boldsymbol{\Delta < 0}$, deux racines complexes conjuguées :
  - $\boldsymbol{z_{1,2} = \dfrac{-b \pm i\sqrt{-\Delta}}{2a}}$
- Image mentale : la flèche qui s'allonge et tourne.
- En GMP : vibrations et phases, électricité, rotations et changements de repère.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Multiplier ou diviser | développer avec $i^2 = -1$ ; conjugué au dénominateur | Exemple travaillé |
| Passer en forme exponentielle | $r = \sqrt{a^2 + b^2}$, $\theta$ par $\cos\theta$ et $\sin\theta$ | Exercice 2 |
| Calculer une puissance | Moivre : $r^n e^{in\theta}$ | Exercice 2 |
| Résoudre avec $\Delta < 0$ | $\frac{-b \pm i\sqrt{-\Delta}}{2a}$ | Exercice 1 |
| Additionner des vibrations | additionner les amplitudes complexes | Exercice 3 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Nombres complexes et géométrie : tout le cours en vidéo](https://youtu.be/ABo2m52oEYw)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer le module d'un nombre complexe](https://youtu.be/Hu0jjS5O2u4)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Passer de la forme trigonométrique à la forme algébrique](https://youtu.be/kmb3-hNiBq8)
- [Yvan Monka — Nombres complexes, forme algébrique](https://www.youtube.com/results?search_query=yvan+monka+nombres+complexes+forme+alg%C3%A9brique)
- [Yvan Monka — Forme exponentielle d'un nombre complexe](https://www.youtube.com/results?search_query=yvan+monka+forme+exponentielle+complexe)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
