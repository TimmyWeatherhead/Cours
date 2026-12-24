---
id: Timmy-MAT-TRI-NCOM-001
titre: Nombres complexes : un point du plan qu'on peut multiplier
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, complexes, forme algébrique, module, argument, forme exponentielle, vibrations]
metiers: [Électricité, Maintenance, Conception mécanique et calcul]
ordre: 4
resume: Un nombre complexe est un point du plan, ou une flèche avec une longueur et un angle. Multiplier deux complexes, c'est multiplier les longueurs et additionner les angles. On s'en sert pour faire tourner une figure, résoudre des équations sans solution réelle et additionner des vibrations.
---

> **Fil rouge 3 (trigonométrie & angles)** · **Vient de** : [formules d'addition](formules-addition.md) · [radians et cercle trigonométrique](radians-cercle-trigo.md) · [second degré](../fil-1-linearite/polynomes-second-degre.md) (fil 1) · **Sert à** : [polynômes et racines complexes](polynomes-racines-complexes.md) · [changement de base : multiplier par eⁱᶿ](../fil-2-geometrie-vecteurs/changement-de-base-complexes.md) (fil 2) → [transmissions et vibrations](transmissions-engrenages-vibrations.md) (BUT)

> **Programme officiel** · Programme de mathématiques expertes de terminale générale (BO spécial n° 8 du 25 juillet 2019) · nombres complexes : point de vue algébrique (forme algébrique, conjugué), point de vue géométrique (module, argument, forme trigonométrique), nombres complexes et trigonométrie (forme exponentielle) ; équations polynomiales (équation du second degré à coefficients réels) ; utilisation en géométrie (module et argument d'un quotient, racines n-ièmes de l'unité) ; aussi en STI2D (forme algébrique dès la première, forme exponentielle en terminale)

**À la fin de ce cours, vous saurez :**

- calculer une somme, un produit et un quotient de nombres complexes (exercices 1 et 4) ;
- résoudre une équation du second degré qui n'a pas de solution réelle (exercice 2) ;
- écrire un nombre complexe sous forme exponentielle et calculer une puissance (exercice 3) ;
- contrôler un angle droit et répartir des trous sur un cercle (exercices 4 et 5) ;
- additionner deux vibrations et équilibrer un rotor (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un nombre qui est aussi un point

Vous cherchez un ami dans un parc. Il vous dit : « avance de 3 pas, puis fais 4 pas à gauche ». Il peut aussi dire : « tourne-toi vers le grand arbre et fais 5 pas ». Un nombre complexe contient ces deux façons de situer un point.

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
- **Argument.** Si $z$ n'est pas nul, une mesure de l'angle orienté entre l'axe des réels et $\overrightarrow{OM}$, notée $\arg z$ ou $\theta$, définie à un multiple de $2\pi$ près.
- **Passage.** Par la trigonométrie : $a = r\cos\theta$ et $b = r\sin\theta$.

![1. Le point z = a + ib dans le plan, avec ses coordonnées a et b, sa longueur r et son angle θ. 2. Multiplier par i fait tourner d'un quart de tour : 1, i, −1, −i, puis retour à 1. 3. Le produit de z₁ (longueur 2, angle 15°) et z₂ (longueur 1,5, angle 40°) est une flèche de longueur 3 et d'angle 55°](img/nombres-complexes-plan.svg)

::: facile
La flèche part du point $O$ et va au point $M$.
On mesure sa longueur : c'est le **module**.
On mesure son angle avec l'axe horizontal : c'est l'**argument**.
:::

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

Pour écrire cela simplement, on note $e^{i\theta}$ la flèche de longueur 1 et d'angle $\theta$. La règle « les angles s'additionnent quand on multiplie » devient $e^{i\theta} \cdot e^{i\theta'} = e^{i(\theta + \theta')}$, la même règle que pour les puissances ordinaires. Tout complexe non nul s'écrit alors $z = r\,e^{i\theta}$ : une longueur $r$ fois une direction $e^{i\theta}$.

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

Deux vibrations de 3 µm et 4 µm (le micromètre, µm, est un millième de millimètre), décalées d'un quart de tour, s'ajoutent comme deux vecteurs perpendiculaires. L'amplitude totale est donc l'hypoténuse : $\sqrt{3^2 + 4^2} = 5$ µm, et non 7 µm. Les complexes de Terminale ramènent ces calculs à de l'algèbre.
:::

::: niveau Première
Tout ce qui tourne ou vibre se décrit par une longueur et un angle : un bras de robot, une manivelle, une vibration d'amplitude $A$.

Deux vibrations de même fréquence, d'amplitudes 3 µm et 4 µm et décalées d'un quart de tour ($\frac{\pi}{2}$), s'ajoutent comme deux flèches perpendiculaires. L'amplitude totale est donc l'hypoténuse, $\sqrt{3^2 + 4^2} = 5$ µm, et non 7 µm. Avec les complexes de Terminale, faire tourner devient multiplier, et la trigonométrie devient de l'algèbre.
:::

::: niveau Terminale
Tout ce qui tourne ou vibre se décrit par une longueur et un angle : un bras de robot, une manivelle, une vibration (amplitude et phase). Avec les complexes, faire tourner devient multiplier, et additionner deux vibrations devient additionner deux flèches. Les calculs de trigonométrie, longs et pleins de pièges, se réduisent à de l'algèbre.
:::

> **À retenir** : un complexe a deux écritures.
>
> - **Forme algébrique.** $a + ib$ sert à additionner.
> - **Forme exponentielle.** $r e^{i\theta}$ sert à multiplier et à tourner.

::: facile
Une machine vibre.
On dessine la vibration avec 1 flèche.
Une longue flèche veut dire une forte vibration.
Pour ajouter 2 vibrations, on met les 2 flèches bout à bout.
:::

# Les formules

## Calculer en forme algébrique

On calcule comme avec des expressions littérales. Une seule différence : dès que $i^2$ apparaît, on le remplace par $-1$.

Pour l'addition, on ajoute les parties réelles entre elles, puis les parties imaginaires entre elles. C'est l'addition de deux vecteurs :

$$(a + ib) + (c + id) = (a + c) + i(b + d)$$

Pour le produit, on développe, puis $i \cdot i = -1$ fait passer le terme $bd$ dans la partie réelle :

$$(a + ib)(c + id) = ac + iad + ibc + i^2 bd = (ac - bd) + i(ad + bc)$$

- $a$ et $c$ : les parties réelles des deux nombres ;
- $b$ et $d$ : leurs parties imaginaires, qui sont aussi des réels.

Par exemple, $(1 + 2i) + (3 - i) = 4 + i$ et $(1 + 2i)(3 - i) = 3 - i + 6i - 2i^2 = 5 + 5i$.

::: demonstration Multiplier deux complexes

**Données.** $z = a + ib$ et $z' = c + id$, avec $a$, $b$, $c$, $d$ réels et $i^2 = -1$.

**On cherche.** La forme algébrique du produit $z z'$.

**Raisonnement.** Démonstration directe : on développe comme avec des nombres réels, puis on remplace $i^2$.

**Étape unique, développer et regrouper.**

:::: calcul Le produit terme à terme
- [3] On multiplie chaque terme du premier facteur par chaque terme du second :

  $$z z' = ac + iad + ibc + i^2 bd$$

- [4] On remplace $i^2$ par $-1$ :

  $$z z' = ac + iad + ibc - bd$$

- [1] On regroupe les termes réels, puis les termes qui contiennent $i$ :

  $$z z' = (ac - bd) + i(ad + bc)$$

::::

**Conclusion.** Le produit est un nombre complexe, de partie réelle $ac - bd$ et de partie imaginaire $ad + bc$, sans unité.

**Source.** [Arnaud Bodin, Benjamin Boutin et Pascal Romon, *Nombres complexes*, Exo7, première partie, opérations](https://exo7.emath.fr/cours/ch_complexes.pdf)

:::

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

- $z_2$ : un nombre complexe non nul ;
- $\bar{z_2}$ : son conjugué ;
- $|z_2|$ : son module, c'est-à-dire la longueur de sa flèche.

Par exemple, divisons $4 + 2i$ par $1 - i$. Le conjugué du dénominateur est $1 + i$, et $1^2 + 1^2 = 2$ :

$$\frac{4 + 2i}{1 - i} = \frac{(4 + 2i)(1 + i)}{2} = \frac{2 + 6i}{2} = 1 + 3i$$

::: demonstration Diviser avec le conjugué

**Données.** $z_1$ et $z_2 = a + ib$, deux nombres complexes, avec $z_2 \neq 0$.

**On cherche.** Le produit $z_2\,\bar{z_2}$, puis une écriture de $\dfrac{z_1}{z_2}$ dont le dénominateur est réel.

**Raisonnement.** Démonstration directe : une identité remarquable, puis la multiplication en haut et en bas par un même nombre non nul.

**Étape unique, rendre le dénominateur réel.**

:::: calcul Du produit au quotient
- [3] L'identité $(u + v)(u - v) = u^2 - v^2$, avec $u = a$ et $v = ib$, donne :

  $$z_2\,\bar{z_2} = a^2 - i^2 b^2$$

- [4] Comme $i^2 = -1$, on obtient un réel, le carré du module :

  $$z_2\,\bar{z_2} = a^2 + b^2 = |z_2|^2$$

- [3] $z_2$ n'est pas nul, donc son conjugué non plus. On multiplie en haut et en bas par $\bar{z_2}$ :

  $$\frac{z_1}{z_2} = \frac{z_1\,\bar{z_2}}{z_2\,\bar{z_2}}$$

- [1] On remplace le dénominateur :

  $$\frac{z_1}{z_2} = \frac{z_1\,\bar{z_2}}{|z_2|^2}$$

::::

**Conclusion.** Diviser par $z_2$ revient à multiplier par son conjugué, puis à diviser par le réel positif $|z_2|^2$, sans unité.

**Source.** [Arnaud Bodin, Benjamin Boutin et Pascal Romon, *Nombres complexes*, Exo7, première partie, conjugué et module](https://exo7.emath.fr/cours/ch_complexes.pdf)

:::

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

La forme exponentielle rassemble les deux, et la définition de $e^{i\theta}$ fait le lien avec la forme algébrique :

$$z = r\,e^{i\theta} = r(\cos\theta + i\sin\theta)$$

- $r$ : le module de $z$, un réel positif ;
- $\theta$ : un argument de $z$, en radians ;
- $e^{i\theta}$ : le nombre $\cos\theta + i\sin\theta$, de module 1.

::: demonstration La forme exponentielle

**Données.** $z = a + ib$, non nul, et $r = \sqrt{a^2 + b^2}$.

**On cherche.** Un angle $\theta$ tel que $z = r(\cos\theta + i\sin\theta)$.

**Raisonnement.** Démonstration directe : on divise $z$ par son module pour se placer sur le cercle de rayon 1.

**Étape unique, se ramener au cercle.**

:::: calcul Diviser par le module
- [3] $z$ n'est pas nul, donc $r > 0$. On met $r$ en facteur :

  $$z = r\left(\frac{a}{r} + i\,\frac{b}{r}\right)$$

- [4] Le point de coordonnées $\dfrac{a}{r}$ et $\dfrac{b}{r}$ est sur le cercle de rayon 1 :

  $$\left(\frac{a}{r}\right)^2 + \left(\frac{b}{r}\right)^2 = \frac{a^2 + b^2}{r^2} = 1$$

- [3] Ce point a donc un angle $\theta$, défini à $2\pi$ près :

  $$\cos\theta = \frac{a}{r} \qquad \sin\theta = \frac{b}{r}$$

- [1] On remplace, et on note $e^{i\theta}$ le nombre $\cos\theta + i\sin\theta$ :

  $$z = r(\cos\theta + i\sin\theta) = r\,e^{i\theta}$$

::::

**Conclusion.** Tout complexe non nul s'écrit avec une longueur $r$ et un angle $\theta$, en radians, défini à $2\pi$ près.

**Source.** [Arnaud Bodin, Benjamin Boutin et Pascal Romon, *Nombres complexes*, Exo7, troisième partie, argument et notation exponentielle](https://exo7.emath.fr/cours/ch_complexes.pdf)

:::

## Multiplier et élever à une puissance

En forme exponentielle, le produit se lit directement : longueurs multipliées, angles additionnés.

$$r_1 e^{i\theta_1} \cdot r_2 e^{i\theta_2} = r_1 r_2\, e^{i(\theta_1 + \theta_2)}$$

- $r_1$ et $r_2$ : les modules des deux nombres ;
- $\theta_1$ et $\theta_2$ : leurs arguments.

Pourquoi est-ce vrai ? On développe le produit $(\cos\theta_1 + i\sin\theta_1)(\cos\theta_2 + i\sin\theta_2)$. Les [formules d'addition](formules-addition.md) font apparaître $\cos(\theta_1 + \theta_2)$ dans la partie réelle et $\sin(\theta_1 + \theta_2)$ dans la partie imaginaire.

Une puissance $n$ est un produit de $n$ facteurs égaux : la longueur est élevée à la puissance $n$, l'angle est multiplié par $n$ (formule de Moivre).

$$\left(r e^{i\theta}\right)^n = r^n e^{in\theta}$$

Par exemple, $1 + i$ a pour module $\sqrt{2}$ et pour argument $\frac{\pi}{4}$. Donc $(1 + i)^4 = (\sqrt{2})^4\,e^{i\pi} = 4 \times (-1) = -4$.

::: demonstration La formule de Moivre

**Données.** $z_1 = r_1 e^{i\theta_1}$, $z_2 = r_2 e^{i\theta_2}$ et $z = r\,e^{i\theta}$ ; un entier $n \ge 1$.

**On cherche.** $z_1 z_2$, puis $z^n$, sous forme exponentielle.

**Raisonnement.** Démonstration directe pour le produit, avec les formules d'addition, puis par récurrence pour la puissance.

**Étape 1, le produit.**

:::: calcul Modules multipliés, angles additionnés
- [3] On développe le produit des deux parenthèses avec $i^2 = -1$ :

  $$e^{i\theta_1} e^{i\theta_2} = (\cos\theta_1\cos\theta_2 - \sin\theta_1\sin\theta_2) + i(\sin\theta_1\cos\theta_2 + \cos\theta_1\sin\theta_2)$$

- [4] Ce sont les formules d'addition du cosinus et du sinus :

  $$e^{i\theta_1} e^{i\theta_2} = \cos(\theta_1 + \theta_2) + i\sin(\theta_1 + \theta_2)$$

- [1] On multiplie par $r_1 r_2$ :

  $$z_1 z_2 = r_1 r_2\,e^{i(\theta_1 + \theta_2)}$$

::::

**Étape 2, la puissance.** Pour $n = 1$, l'égalité $z^n = r^n e^{in\theta}$ est évidente. On la suppose vraie pour un entier $n$ et on passe à $n + 1$.

:::: calcul Un facteur de plus
- [3] On multiplie $z^n$ par $z$ :

  $$z^{n+1} = r^n e^{in\theta} \times r\,e^{i\theta}$$

- [4] D'après l'étape 1, les modules se multiplient et les angles s'additionnent : $n\theta + \theta = (n + 1)\theta$.
- [1] L'égalité est vraie pour $n + 1$ :

  $$z^{n+1} = r^{n+1} e^{i(n+1)\theta}$$

::::

**Conclusion.** Pour tout entier $n \ge 1$, la longueur est élevée à la puissance $n$ et l'angle, en radians, est multiplié par $n$.

**Source.** [Arnaud Bodin, Benjamin Boutin et Pascal Romon, *Nombres complexes*, Exo7, troisième partie, proposition 5 et formule de Moivre](https://exo7.emath.fr/cours/ch_complexes.pdf)

:::

## Diviser et mesurer un angle

En forme exponentielle, la division fait l'inverse de la multiplication : longueurs divisées, angles soustraits.

$$\frac{r_1 e^{i\theta_1}}{r_2 e^{i\theta_2}} = \frac{r_1}{r_2}\,e^{i(\theta_1 - \theta_2)}$$

- $r_1$ et $r_2$ : les modules, avec $r_2 > 0$ ;
- $\theta_1$ et $\theta_2$ : les arguments.

Par exemple, une flèche de longueur 6 et d'angle 70°, divisée par une flèche de longueur 2 et d'angle 20°, donne une flèche de longueur 3 et d'angle 50°.

Cela sert à mesurer un angle entre trois points. Le vecteur $\overrightarrow{BA}$ a pour affixe $z_A - z_B$, « arrivée moins départ ». Si $A$ et $C$ sont différents de $B$, alors :

$$\left\lvert \frac{z_C - z_B}{z_A - z_B} \right\rvert = \frac{BC}{BA} \qquad \arg\frac{z_C - z_B}{z_A - z_B} = (\overrightarrow{BA}, \overrightarrow{BC})$$

- $z_A$, $z_B$ et $z_C$ : les affixes des points $A$, $B$ et $C$ ;
- $(\overrightarrow{BA}, \overrightarrow{BC})$ : l'angle orienté qui va de $\overrightarrow{BA}$ à $\overrightarrow{BC}$, à un multiple de $2\pi$ près.

::: demonstration Le quotient, un rapport et un angle

**Données.** $z_1 = r_1 e^{i\theta_1}$ et $z_2 = r_2 e^{i\theta_2}$, avec $r_2 > 0$ ; trois points $A$, $B$, $C$, avec $A$ et $C$ différents de $B$.

**On cherche.** Le quotient de $z_1$ par $z_2$, puis le module et un argument du quotient des affixes de $\overrightarrow{BC}$ et $\overrightarrow{BA}$.

**Raisonnement.** Démonstration directe : on vérifie le quotient par une multiplication, puis on l'applique à deux vecteurs.

**Étape 1, le quotient.**

:::: calcul Vérifier par le produit
- [3] On multiplie le résultat annoncé par $z_2$. Les modules se multiplient et les angles s'additionnent :

  $$\frac{r_1}{r_2}\,e^{i(\theta_1 - \theta_2)} \times r_2\,e^{i\theta_2} = \frac{r_1 r_2}{r_2}\,e^{i(\theta_1 - \theta_2 + \theta_2)}$$

- [4] On simplifie par $r_2$, et les angles $-\theta_2$ et $\theta_2$ s'annulent. On retrouve $r_1 e^{i\theta_1}$, c'est-à-dire $z_1$.
- [1] Le nombre qui, multiplié par $z_2$, donne $z_1$ est donc :

  $$\frac{z_1}{z_2} = \frac{r_1}{r_2}\,e^{i(\theta_1 - \theta_2)}$$

::::

**Étape 2, les deux vecteurs.** On prend $z_1 = z_C - z_B$, affixe de $\overrightarrow{BC}$, et $z_2 = z_A - z_B$, affixe de $\overrightarrow{BA}$. Leurs modules sont les longueurs $BC$ et $BA$ : le module du quotient est leur rapport.

**Étape 3, l'angle.** $\theta_1$ et $\theta_2$ sont les angles de $\overrightarrow{BC}$ et de $\overrightarrow{BA}$, mesurés depuis l'axe réel. Leur différence $\theta_1 - \theta_2$ est l'angle qui va de $\overrightarrow{BA}$ à $\overrightarrow{BC}$.

**Conclusion.** Le module du quotient, sans unité, est le rapport des longueurs $BC$ et $BA$. Son argument, en radians, est l'angle orienté de $\overrightarrow{BA}$ à $\overrightarrow{BC}$.

**Source.** [Arnaud Bodin, Benjamin Boutin et Pascal Romon, *Nombres complexes*, Exo7, troisième partie, proposition 5 et notation exponentielle](https://exo7.emath.fr/cours/ch_complexes.pdf) pour l'argument d'un produit et d'un inverse.

:::

## Le second degré quand Δ < 0

Dans les réels, $\Delta < 0$ voulait dire « pas de solution », parce qu'on ne savait pas prendre la racine d'un nombre négatif. Avec $i^2 = -1$, on le sait : $\Delta = i^2 \times (-\Delta)$, donc $\Delta$ est le carré de $i\sqrt{-\Delta}$. La formule habituelle donne deux racines **conjuguées** :

$$z_{1,2} = \frac{-b \pm i\sqrt{-\Delta}}{2a}$$

- $a$, $b$, $c$ : les coefficients réels de l'équation $az^2 + bz + c = 0$, avec $a \neq 0$ ;
- $\Delta = b^2 - 4ac$ : le discriminant, ici négatif, donc $-\Delta$ est positif.

**Ce que cela représente.**

- **Données.** Panneau 3 du dessin : l'équation $z^2 - 2z + 5 = 0$.
- **Méthode.** $\Delta = (-2)^2 - 4 \times 1 \times 5 = 4 - 20 = -16 < 0$, donc $\sqrt{-\Delta} = 4$.
- **Résultat.** Les deux racines sont conjuguées :

  $$z_{1,2} = \frac{2 \pm 4i}{2} = 1 \pm 2i$$

- **Interprétation.** La parabole grise $x^2 - 2x + 5 = (x - 1)^2 + 4$, de sommet $(1 \,; 4)$, ne coupe jamais l'axe. Les racines (points violets) sont à la verticale du sommet, à la hauteur $\pm 2 = \pm\sqrt{4}$.

| Notion | Signification | Exemple à l'atelier |
|---|---|---|
| $a + ib$ | coordonnées du point | position dans le plan d'une pièce |
| $\lvert z \rvert$ | longueur de la flèche | amplitude d'une vibration |
| $\arg z = \theta$ | angle de la flèche | phase d'une vibration, angle d'un bras |
| $e^{i\theta}$ | rotation de $\theta$ | changement de repère, rotation d'une pièce |

En classe : les complexes sont au programme de l'option **mathématiques expertes** de terminale générale et de la série STI2D. On les retrouve au BUT (électricité, vibrations, repères).

::: demonstration Les racines conjuguées

**Données.** L'équation $az^2 + bz + c = 0$, avec $a$, $b$, $c$ réels, $a \neq 0$ et $\Delta = b^2 - 4ac < 0$.

**On cherche.** Ses solutions dans $\mathbb{C}$.

**Raisonnement.** Démonstration directe : la forme canonique, puis une différence de deux carrés.

**Étape unique, factoriser.**

:::: calcul De la forme canonique aux racines
- [3] On met $a$ en facteur et on fait apparaître un carré :

  $$az^2 + bz + c = a\left[\left(z + \frac{b}{2a}\right)^2 - \frac{\Delta}{4a^2}\right]$$

- [4] $\Delta$ est négatif, donc $-\Delta$ est positif et $\Delta$ est le carré d'un nombre complexe :

  $$\Delta = \left(i\sqrt{-\Delta}\right)^2$$

- [3] Le crochet est une différence de deux carrés. On la factorise :

  $$a\left(z + \frac{b - i\sqrt{-\Delta}}{2a}\right)\left(z + \frac{b + i\sqrt{-\Delta}}{2a}\right) = 0$$

- [4] Un produit est nul si et seulement si l'un de ses facteurs est nul, et $a \neq 0$.
- [1] Les deux solutions :

  $$z_1 = \frac{-b + i\sqrt{-\Delta}}{2a} \qquad z_2 = \frac{-b - i\sqrt{-\Delta}}{2a}$$

::::

**Conclusion.** L'équation a deux solutions, sans unité. Elles ont la même partie réelle et des parties imaginaires opposées : elles sont conjuguées.

**Source.** [Arnaud Bodin, Benjamin Boutin et Pascal Romon, *Nombres complexes*, Exo7, deuxième partie, proposition 4 et corollaire 1](https://exo7.emath.fr/cours/ch_complexes.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $i$ | nombre dont le carré vaut $-1$ | un quart de tour dans le plan |
| $z = a + ib$ | nombre complexe, de parties réelle $a$ et imaginaire $b$ | un trou aux coordonnées $X = a$ et $Y = b$, en mm |
| $\bar z$ | conjugué, $a - ib$ | le trou symétrique par rapport à l'axe X |
| $\lvert z\rvert$ ou $r$ | module, une longueur positive | le rayon de perçage, ou l'amplitude d'une vibration |
| $\theta$ | argument, un angle en radians | l'angle du trou, ou la phase d'une vibration |
| $e^{i\theta}$ | nombre de module 1 et d'argument $\theta$ | une rotation d'angle $\theta$ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Formules<br/>d'addition (Tle)"] --> N["Complexes (Tle)<br/>a + ib et r·eⁱᶿ"]
    S["Second degré<br/>Δ < 0 (fil 1)"] --> N
    N --> E1["Rotations (fil 2)<br/>× eⁱᶿ = tourner"]
    N --> E2["Vibrations (BUT)<br/>une sinusoïde<br/>= une flèche"]
```

Les formules d'addition étaient longues ; avec les complexes elles tiennent en une ligne : $e^{i\theta} \cdot e^{i\theta'} = e^{i(\theta + \theta')}$. Développer les deux côtés redonne exactement $\cos(\theta + \theta')$ et $\sin(\theta + \theta')$.

Le second degré gagne aussi : quand $\Delta < 0$, l'équation a quand même deux solutions, complexes. Cela sert dès le BUT. L'équation d'un système masse-ressort-amortisseur est un second degré. Des racines complexes y signifient que la pièce **vibre**, et leur partie imaginaire donne la vitesse angulaire des oscillations, en radians par seconde. On la divise par $2\pi$ pour avoir la fréquence.

Dans le fil 2, multiplier par $e^{i\theta}$ servira à [changer de repère](../fil-2-geometrie-vecteurs/changement-de-base-complexes.md) : tourner les axes revient à tourner les points dans l'autre sens.

# Exemple travaillé

**Les quatre calculs de base.** On pose $z_1 = 3 + 4i$ et $z_2 = 1 - 2i$. Calculer leur somme, leur produit, leur quotient $z_1 / z_2$ et leurs modules.

**Étape 1, somme.** On additionne parties réelles et parties imaginaires séparément :

$$z_1 + z_2 = (3 + 1) + i(4 - 2) = 4 + 2i$$

**Étape 2, produit.** On développe les quatre termes, puis on remplace $i^2$ par $-1$ :

$$z_1 z_2 = 3 - 6i + 4i - 8i^2$$

Comme $-8i^2 = +8$ :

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

  $$\cos(\arg z_1) = \frac{3}{5} \text{ et } \sin(\arg z_1) = \frac{4}{5} \quad \text{donc} \quad \arg z_1 \approx 53{,}13°$$

  De même pour $z_2$ :

  $$\cos(\arg z_2) = \frac{1}{\sqrt{5}} \text{ et } \sin(\arg z_2) = \frac{-2}{\sqrt{5}} \quad \text{donc} \quad \arg z_2 \approx -63{,}43°$$

- **Produit.** Angle $53{,}13° + (-63{,}43°) \approx -10{,}3°$, longueur $5 \times \sqrt{5} \approx 11{,}2$ : la flèche de $11 - 2i$ pointe un peu sous l'axe.
- **Quotient.** Angle $53{,}13° - (-63{,}43°) \approx 116{,}6°$, longueur $5/\sqrt{5} = \sqrt{5} \approx 2{,}2$ : la flèche de $-1 + 2i$ est en haut à gauche.
- **Interprétation.** Le panneau 2, à une échelle deux fois plus petite, montre que multiplier ajoute les angles et diviser les soustrait.

# Pièges classiques

> **Piège classique** : oublier que $i^2 = -1$.
>
> - **Copie fautive.** « $(3 + 4i)(1 - 2i) = 3 - 6i + 4i - 8 = -5 - 2i$. »
> - **Diagnostic.** Le dernier terme est $4i \times (-2i) = -8i^2$, et $-8i^2 = +8$ : le signe change.
> - **Correction.** Le produit vaut $3 + 8 - 2i = 11 - 2i$. C'est l'erreur la plus fréquente dans les produits.

> **Piège n°2** : calculer l'argument avec la seule tangente $b / a$ quand $a < 0$.
>
> - **Copie fautive.** « Pour $z = -2 + 2i$, $b / a = -1$, et la touche Arctan donne $-45°$. »
> - **Diagnostic.** La flèche de $z$ pointe en haut à gauche, alors que l'angle $-45°$ pointe en bas à droite.
> - **Correction.** Un argument est $135°$. On utilise $\cos\theta = a / r$ **et** $\sin\theta = b / r$, puis on vérifie sur un dessin.

> **Piège n°3** : écrire $|a + ib| = a + b$.
>
> - **Copie fautive.** « $|3 + 4i| = 3 + 4 = 7$. »
> - **Diagnostic.** Le module est la longueur de la flèche, l'hypoténuse d'un triangle rectangle de côtés 3 et 4.
> - **Correction.** D'après le théorème de Pythagore, $|3 + 4i| = \sqrt{9 + 16} = 5$.

> **Piège n°4** : prendre $ib$ pour la partie imaginaire.
>
> - **Copie fautive.** « La partie imaginaire de $3 + 4i$ est $4i$, donc $|3 + 4i| = \sqrt{3^2 + (4i)^2} = \sqrt{9 - 16}$. »
> - **Diagnostic.** On arrive à la racine carrée d'un nombre négatif, ce qui est impossible pour une longueur.
> - **Correction.** La partie imaginaire est le **réel** 4. Une longueur se calcule avec des réels.

> **Piège n°5** : additionner les modules ou les angles de deux nombres en forme exponentielle.
>
> - **Copie fautive.** « $3 + 4e^{i\pi/2}$ a pour module $3 + 4 = 7$. »
> - **Diagnostic.** Ce nombre est $3 + 4i$ : son module vaut 5.
> - **Correction.** Pour **additionner**, passez en forme algébrique. Pour **multiplier**, gardez la forme exponentielle.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Calculer avec deux nombres complexes

**Difficulté : 1/5**

On pose $z_1 = 2 + 3i$ et $z_2 = 1 - i$. Calculer sous forme algébrique $z_1 + z_2$, $z_1 z_2$ et $\overline{z_1}$, puis le module $\lvert z_1 \rvert$.

**Solution**

1. **Somme.** On ajoute les parties réelles, puis les parties imaginaires : $z_1 + z_2 = 3 + 2i$.
2. **Produit.** On développe, puis on remplace $i^2$ par $-1$ :

   $$z_1 z_2 = 2 - 2i + 3i - 3i^2 = 2 + i + 3 = 5 + i$$

3. **Conjugué.** On change le signe de la partie imaginaire : $\overline{z_1} = 2 - 3i$.
4. **Module.**

   $$\lvert z_1 \rvert = \sqrt{2^2 + 3^2} = \sqrt{13} \approx 3{,}61$$

::: demonstration

**Données.** $z_1 = 2 + 3i$ et $z_2 = 1 - i$.

**On cherche.** $z_1 + z_2$, $z_1 z_2$, $\overline{z_1}$ et $\lvert z_1 \rvert$.

**Raisonnement.** Démonstration directe : les règles de calcul dans $\mathbb{C}$, avec $i^2 = -1$.

**Étape 1, la somme.** On additionne terme à terme :

$$z_1 + z_2 = (2 + 1) + (3 - 1)i = 3 + 2i$$

**Étape 2, le produit.** On développe comme avec des réels :

$$z_1 z_2 = 2 \times 1 + 2 \times (-i) + 3i \times 1 + 3i \times (-i) = 2 - 2i + 3i - 3i^2$$

On remplace $i^2$ par $-1$, puis on regroupe :

$$z_1 z_2 = 2 + i + 3 = 5 + i$$

**Étape 3, le conjugué.** Le conjugué de $a + ib$ est $a - ib$, donc $\overline{z_1} = 2 - 3i$.

**Étape 4, le module.** Le module de $a + ib$ est $\sqrt{a^2 + b^2}$ :

$$\lvert z_1 \rvert = \sqrt{4 + 9} = \sqrt{13} \approx 3{,}61$$

**Conclusion.** $z_1 + z_2 = 3 + 2i$, $z_1 z_2 = 5 + i$, $\overline{z_1} = 2 - 3i$ et $\lvert z_1 \rvert = \sqrt{13} \approx 3{,}61$.

:::

```python run
Z1 = complex(2, 3)
Z2 = complex(1, -1)


def show(z):
    sign = "+" if z.imag >= 0 else "−"
    coefficient = "" if abs(z.imag) == 1 else f"{abs(z.imag):g}"
    return f"{z.real:g} {sign} {coefficient}i"

print(f"z1 + z2 = {show(Z1 + Z2)}")
print(f"z1 z2 = {show(Z1 * Z2)}")
print(f"conjugué de z1 = {show(Z1.conjugate())}")
print(f"|z1| = {abs(Z1):.2f}".replace(".", ","))
```

![Exercice 1 : plan complexe à la même échelle sur les deux axes ; z₁ = 2 + 3i (bleu), z₂ = 1 − i (orange), leur somme 3 + 2i (vert), diagonale du parallélogramme, leur produit 5 + i (violet) et le conjugué 2 − 3i de z₁ (gris), symétrique de z₁ par rapport à l'axe réel ; |z₁| = √13 ≈ 3,61](img/nombres-complexes-calculs.svg)

**Sur le graphe.**

- **Somme.** La flèche verte est la diagonale du parallélogramme construit sur $z_1$ et $z_2$ : on additionne comme des vecteurs.
- **Conjugué.** Le point gris est le symétrique de $z_1$ par rapport à l'axe réel.
- **Produit.** La flèche violette n'est pas construite avec le parallélogramme : un produit allonge et tourne, il ne s'ajoute pas.
- **Interprétation.** Sa longueur vaut $\sqrt{26}$, le produit des longueurs $\sqrt{13} \times \sqrt{2}$.

## Exercice 2 — Second degré avec Δ < 0

**Difficulté : 2/5**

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

**Étape 1, les formules.** Le discriminant d'une équation du second degré est :

$$\Delta = b^2 - 4ac$$

S'il est négatif, l'équation a deux solutions complexes conjuguées :

$$z_1 = \frac{-b + i\sqrt{-\Delta}}{2a} \qquad z_2 = \frac{-b - i\sqrt{-\Delta}}{2a}$$

**Étape 2, le discriminant en nombres.** On remplace $a$, $b$ et $c$ par leurs valeurs :

$$2^2 - 4 \times 1 \times 5 = 4 - 20 = -16$$

Il est négatif, et la racine carrée de 16 vaut 4.

**Étape 3, les solutions en nombres.** On remplace :

$$\frac{-2 \pm 4i}{2}$$

On simplifie par 2 et on trouve $-1 + 2i$ et $-1 - 2i$.

**Étape 4, la vérification pour $-1 + 2i$.** On développe le carré, puis on remplace $i^2$ par $-1$ : le carré vaut $1 - 4i - 4$, soit $-3 - 4i$. On remplace dans le membre de gauche de l'équation :

$$(-3 - 4i) + (-2 + 4i) + 5 = 0$$

Les parties réelles donnent $-3 - 2 + 5 = 0$ et les parties imaginaires $-4 + 4 = 0$.

**Conclusion.** L'ensemble des solutions dans $\mathbb{C}$ est $\{-1 + 2i \,;\, -1 - 2i\}$.

:::

```python run
import cmath

A, B, C = 1, 2, 5   # z² + 2z + 5 = 0


def show(z):
    """Write a complex number a + bi, with the letter i."""
    sign = "+" if z.imag >= 0 else "−"
    return f"{z.real:g} {sign} {abs(z.imag):g}i".replace("-", "−")


delta = B**2 - 4 * A * C
root = cmath.sqrt(delta)
z1 = (-B + root) / (2 * A)
z2 = (-B - root) / (2 * A)
check = A * z1**2 + B * z1 + C
print(f"Δ = {delta}".replace("-", "−"))
print(f"z1 = {show(z1)} ; z2 = {show(z2)}")
print(f"contrôle : z1² + 2 z1 + 5 = {abs(check):g}")
```

![1. La parabole y = x² + 2x + 5, de sommet (−1 ; 4), reste au-dessus de l'axe. 2. Dans le plan complexe, les deux racines −1 + 2i et −1 − 2i, symétriques par rapport à l'axe réel](img/nombres-complexes-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** La courbe de $x^2 + 2x + 5 = (x + 1)^2 + 4$ a son sommet en $(-1 \,; 4)$, au-dessus de l'axe : pas de racine réelle, c'est ce que dit $\Delta < 0$.
- **Panneau 2.** Les deux racines $-1 \pm 2i$ : partie réelle $-1$, l'abscisse du sommet ; partie imaginaire $\pm 2 = \pm\sqrt{4}$, liée à la hauteur du sommet.
- **Interprétation.** Les racines sont conjuguées, donc symétriques par rapport à l'axe réel.

## Exercice 3 — Forme exponentielle et puissance

**Difficulté : 3/5**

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

   On multiplie encore par $z$ :

   $$z^3 = -8i(-2 + 2i) = 16i - 16i^2 = 16 + 16i \;✓$$

   La forme exponentielle demande moins de calculs. L'écart grandit avec la puissance : pour $z^{10}$, le calcul direct serait très long.

::: demonstration

**Données.** $z = a + ib$, avec $a = -2$ et $b = 2$.

**On cherche.** Le module, un argument et la forme exponentielle de $z$, puis $z^3$.

**Raisonnement.** Démonstration directe : le module et un argument donnent la forme exponentielle, puis la formule de Moivre donne $z^3$.

**Étape 1, les formules.**

:::: calcul Forme exponentielle et cube
- [3] Le module est la longueur du vecteur :

  $$r = \sqrt{a^2 + b^2}$$

- [3] Un argument $\theta$ vérifie :

  $$\cos\theta = \frac{a}{r} \qquad \sin\theta = \frac{b}{r}$$

- [4] La formule de Moivre, avec $n = 3$, élève le module au cube et multiplie l'angle par 3 :

  $$z^3 = r^3 e^{3i\theta}$$

- [1] On revient à la forme algébrique :

  $$z^3 = r^3\left(\cos 3\theta + i\sin 3\theta\right)$$

::::

**Étape 2, le module et l'argument en nombres.** Le module :

$$\sqrt{(-2)^2 + 2^2} = \sqrt{8} = 2\sqrt{2}$$

Le cosinus vaut $-2 / (2\sqrt{2}) = -\sqrt{2} / 2$ et le sinus $\sqrt{2} / 2$ : c'est l'angle $\frac{3\pi}{4}$.

**Étape 3, le cube en nombres.** Le module du cube est $(2\sqrt{2})^3 = 16\sqrt{2}$. Son angle est $3 \times \frac{3\pi}{4} = \frac{9\pi}{4}$, soit un tour complet plus $\frac{\pi}{4}$. Il reste donc $\frac{\pi}{4}$ :

$$16\sqrt{2} \times \frac{\sqrt{2}}{2}(1 + i) = 16 + 16i$$

**Conclusion.** $z = 2\sqrt{2}\,e^{i\frac{3\pi}{4}}$ et $z^3 = 16\sqrt{2}\,e^{i\frac{\pi}{4}} = 16 + 16i$.

:::

```python run
import cmath
from math import degrees

z = complex(-2, 2)
r, theta = cmath.polar(z)
cube = z**3
print(f"|z| = {r:.2f}".replace(".", ","))
print(f"arg z = {degrees(theta):.0f}°")
print(f"z³ = {cube.real:g} + {cube.imag:g}i")
```

![Dans le plan complexe, à la même échelle : z = −2 + 2i à 135°, z² = −8i à 270°, z³ = 16 + 16i à 45°](img/nombres-complexes-graphe-ex2.svg)

**Sur le graphe.**

- **Longueurs.** Elles sont multipliées par $|z| = 2\sqrt{2}$ à chaque puissance :

  $$|z| = 2\sqrt{2} \approx 2{,}83 \qquad |z^2| = (2\sqrt{2})^2 = 8 \qquad |z^3| = (2\sqrt{2})^3 = 16\sqrt{2} \approx 22{,}6$$

- **Angles.** Ils augmentent de 135° à chaque fois : 135°, puis 270° (la flèche $-8i$ pointe vers le bas), puis $405° = 360° + 45°$.
- **Interprétation.** Après un tour complet, la flèche de $z^3$ pointe à 45°, sur la diagonale : ses deux coordonnées sont égales, $16 + 16i$.

## Exercice 4 — Contrôler l'équerre d'un gabarit à trois trous

**Difficulté : 3/5**

Un gabarit de perçage est une plaque percée qui guide le foret. Celui-ci porte trois trous $A(1 \,; 2)$, $B(4 \,; 3)$ et $C(3 \,; 6)$, en centimètres. Le plan demande que l'angle $\widehat{ABC}$ soit droit et que $BA = BC$. On associe à chaque point son affixe : $z_A = 1 + 2i$, $z_B = 4 + 3i$, $z_C = 3 + 6i$.

1. Calculer le quotient $q = \dfrac{z_C - z_B}{z_A - z_B}$ sous forme algébrique.
2. En déduire son module et un argument. Le gabarit est-il conforme ?

**Solution**

1. **Quotient.** $z_C - z_B = -1 + 3i$ et $z_A - z_B = -3 - i$. On multiplie le numérateur et le dénominateur par le conjugué $-3 + i$ du dénominateur :

   $$q = \frac{(-1 + 3i)(-3 + i)}{(-3)^2 + 1^2} = \frac{3 - i - 9i + 3i^2}{10} = \frac{-10i}{10} = -i$$

2. **Interprétation.** $\lvert q \rvert = 1$ et $\arg q = -\pi / 2$ : on passe de $\overrightarrow{BA}$ à $\overrightarrow{BC}$ par un quart de tour dans le sens des aiguilles d'une montre, sans changer la longueur. L'angle en $B$ est droit et $BA = BC = \sqrt{10} \approx 3{,}16$ cm : le gabarit est conforme.

::: demonstration

**Données.** $z_A = 1 + 2i$, $z_B = 4 + 3i$, $z_C = 3 + 6i$.

**On cherche.** Le quotient $q$, son module, un argument, puis la conformité.

**Raisonnement.** Démonstration directe : division par le conjugué, puis lecture géométrique du module et de l'argument d'un quotient ([Diviser et mesurer un angle](#diviser-et-mesurer-un-angle)).

**Étape 1, les deux différences.** On soustrait parties réelles et parties imaginaires :

$$z_C - z_B = -1 + 3i \qquad z_A - z_B = -3 - i$$

**Étape 2, la division.** On multiplie en haut et en bas par $-3 + i$, le conjugué du dénominateur. En bas, $(-3 - i)(-3 + i) = 9 + 1 = 10$. En haut, on développe :

$$(-1 + 3i)(-3 + i) = 3 - i - 9i + 3i^2 = 3 - 10i - 3 = -10i$$

Donc $q = -10i / 10 = -i$.

**Étape 3, la lecture géométrique.** Le module d'un quotient est le quotient des modules, et son argument est la différence des arguments :

$$\lvert q \rvert = \frac{BC}{BA} \qquad \arg q = (\overrightarrow{BA}, \overrightarrow{BC})$$

Or $\lvert -i \rvert = 1$ et $\arg(-i) = -\pi / 2$. Donc $BC = BA$ et l'angle orienté de $\overrightarrow{BA}$ à $\overrightarrow{BC}$ vaut $-\pi / 2$ : l'angle $\widehat{ABC}$ est droit.

**Étape 4, la longueur.**

$$BA = \lvert -3 - i \rvert = \sqrt{9 + 1} = \sqrt{10} \approx 3{,}16 \text{ cm}$$

**Conclusion.** $q = -i$ : le triangle $ABC$ est rectangle et isocèle en $B$, avec $BA = BC = \sqrt{10} \approx 3{,}16$ cm. Le gabarit est conforme.

:::

```python run
from cmath import phase
from math import degrees

Z_A = complex(1, 2)   # cm
Z_B = complex(4, 3)
Z_C = complex(3, 6)


def fr(value, digits=0):
    """Format a number with a French decimal comma."""
    return f"{value:.{digits}f}".replace(".", ",").replace("-", "−")


quotient = (Z_C - Z_B) / (Z_A - Z_B)
print(f"partie réelle de q : {fr(abs(quotient.real))}")
print(f"partie imaginaire de q : {fr(quotient.imag)}")
print(f"module {fr(abs(quotient))}")
print(f"argument {fr(degrees(phase(quotient)))}°")
print(f"BA = {fr(abs(Z_A - Z_B), 2)} cm")
print(f"BC = {fr(abs(Z_C - Z_B), 2)} cm")
```

![Exercice 4 : gabarit à trois trous A(1 ; 2), B(4 ; 3) et C(3 ; 6), en cm, à l'échelle ; (zC − zB) / (zA − zB) = −i : l'angle en B est droit et les deux côtés issus de B mesurent √10 ≈ 3,16 cm](img/nombres-complexes-gabarit.svg)

**Sur le graphe.**

- **Flèche orange.** $\overrightarrow{BA}$, d'affixe $-3 - i$.
- **Flèche violette.** $\overrightarrow{BC}$, d'affixe $-1 + 3i$ : c'est la flèche orange tournée d'un quart de tour, dans le sens des aiguilles d'une montre.
- **Angle droit.** Il est marqué en $B$ ; les deux flèches ont la même longueur, $\sqrt{10} \approx 3{,}16$ cm.
- **Interprétation.** Un seul quotient donne les deux contrôles, l'angle (par l'argument) et les longueurs (par le module).

## Exercice 5 — Six trous qui s'équilibrent

**Difficulté : 4/5**

Une bride est un disque percé, qui sert à fixer deux pièces l'une à l'autre. Celle-ci tourne avec un arbre. Elle porte six trous identiques, régulièrement répartis sur un cercle de rayon 40 mm, dont le centre est l'origine. Le premier trou est à $\frac{\pi}{12}$ rad (15°) de l'axe des abscisses. On note $z_0 = 40\,e^{i\pi/12}$ son affixe et $w = e^{i\pi/3}$.

1. Écrire $z_0$ sous forme algébrique, au centième près.
2. Justifier que le trou $k$ a pour affixe $z_k = z_0\,w^k$, pour $k$ de 0 à 5, et que $w^6 = 1$.
3. Montrer que $S = z_0 + z_1 + \dots + z_5 = 0$. Pourquoi la bride reste-t-elle équilibrée ?

**Solution**

1. **Forme algébrique.** $z_0 = 40\cos 15° + 40i\sin 15° \approx 38{,}64 + 10{,}35i$.
2. **Les trous.** Deux trous voisins sont séparés de $2\pi / 6 = \pi / 3$ : multiplier par $w$ fait tourner de $\pi / 3$ sans changer la distance. Six rotations de $\pi / 3$ font un tour : $w^6 = e^{2i\pi} = 1$.
3. **Somme nulle.** $S = z_0(1 + w + \dots + w^5)$. La formule de la somme des termes d'une suite géométrique, vue en première, reste vraie avec une raison complexe $w \neq 1$ :

   $$1 + w + \dots + w^5 = \frac{1 - w^6}{1 - w} = 0$$

   Donc $S = 0$ : le centre de gravité des six trous est au centre de la bride. Les trous ne la déséquilibrent pas quand elle tourne.

::: demonstration

**Données.** $n = 6$ trous sur un cercle de rayon $R = 40$ mm ; premier trou à l'angle $\theta_0 = \frac{\pi}{12}$ ; $w = e^{2i\pi/n} = e^{i\pi/3}$.

**On cherche.** La forme algébrique de $z_0$, l'expression de $z_k$, puis la somme $S$.

**Raisonnement.** Démonstration directe : forme exponentielle, produit d'exponentielles, somme des termes d'une suite géométrique.

**Étape 1, les affixes des trous.**

:::: calcul Le trou numéro k
- [3] Le premier trou a pour module $R$ et pour argument $\theta_0$ :

  $$z_0 = R\,e^{i\theta_0} = R\cos\theta_0 + i\,R\sin\theta_0$$

- [3] Le trou $k$ est sur le même cercle, $k$ pas plus loin :

  $$z_k = R\,e^{i(\theta_0 + 2k\pi/n)}$$

- [4] L'exponentielle d'une somme est un produit : on sépare $e^{i\theta_0}$ et $e^{2ik\pi/n}$. D'après la formule de Moivre, le second facteur est $w^k$.
- [1] On obtient :

  $$z_k = z_0\,w^k$$

::::

**Étape 2, la somme.**

:::: calcul La somme des n affixes
- [3] On met $z_0$ en facteur :

  $$S = z_0\,(1 + w + \dots + w^{n-1})$$

- [4] On multiplie la parenthèse par $1 - w$. Les termes $w$, $w^2$, …, $w^{n-1}$ apparaissent une fois avec le signe plus et une fois avec le signe moins :

  $$(1 - w)(1 + w + \dots + w^{n-1}) = 1 - w^n$$

- [3] Comme $w \neq 1$, on a $1 - w \neq 0$, et la somme géométrique de raison $w$ vaut :

  $$1 + w + \dots + w^{n-1} = \frac{1 - w^n}{1 - w}$$

- [4] Or $w^n = e^{2i\pi} = \cos 2\pi + i\sin 2\pi = 1$ : le numérateur est nul.
- [1] La somme est nulle :

  $$S = 0$$

::::

**Étape 3, l'équilibrage.** On a enlevé la même masse à chaque trou. Le centre de gravité des trous a donc pour affixe la moyenne des six affixes, $S / n = 0$ : c'est le centre de la bride.

**Étape 4, le premier trou en nombres.** L'angle $\frac{\pi}{12}$ mesure 15°, de cosinus 0,9659 et de sinus 0,2588. Les parties réelle et imaginaire :

$$40 \times 0{,}9659 \approx 38{,}64 \qquad 40 \times 0{,}2588 \approx 10{,}35$$

**Conclusion.** $z_0 \approx 38{,}64 + 10{,}35i$, en mm, $z_k = z_0\,w^k$ et $S = 0$ : les six trous ne déplacent pas le centre de gravité, et la bride reste équilibrée.

:::

```python run
from cmath import exp, pi

RADIUS = 40          # mm
HOLES = 6
FIRST_ANGLE = pi / 12

z0 = RADIUS * exp(1j * FIRST_ANGLE)
w = exp(2j * pi / HOLES)
holes = [z0 * w**k for k in range(HOLES)]
total = sum(holes)
print(f"z0 ≈ {z0.real:.2f} + {z0.imag:.2f}i".replace(".", ","))
print("w⁶ = 1 :", "oui" if abs(w**HOLES - 1) < 1e-9 else "non")
print("somme des six affixes nulle :", "oui" if abs(total) < 1e-9 else "non")
```

![Exercice 5 : six trous sur un cercle de rayon 40 mm, à l'échelle ; z₀ = 40 e^(iπ/12) ≈ 38,64 + 10,35i, puis chaque trou s'obtient en multipliant le précédent par e^(iπ/3) ; à droite, les six vecteurs mis bout à bout forment un hexagone fermé : leur somme est nulle](img/nombres-complexes-six-trous.svg)

**Sur le graphe.**

- **À gauche.** Les six affixes partent du centre ; chacune est la précédente tournée de $\frac{\pi}{3}$ rad.
- **À droite.** Les mêmes flèches, mises bout à bout dans l'ordre, forment un hexagone régulier.
- **Fermeture.** L'hexagone se referme sur son point de départ : la somme des six flèches est nulle.
- **Interprétation.** Si l'on oubliait un trou, la somme vaudrait l'opposé de ce trou, de module 40 mm : la bride serait déséquilibrée.

## Exercice 6 — Deux vibrations en une flèche

**Difficulté : 4/5**

**Énoncé.** On reprend les deux vibrations de l'exercice 6 des [formules d'addition](formules-addition.md) : sur le bâti d'une machine, un balourd (une masse mal répartie sur un rotor) donne $x_1(t) = 3\cos(\omega t)$. Un moteur voisin donne $x_2(t) = 4\sin(\omega t)$. Les deux sont en micromètres (µm).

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

   - **Méthode.** Le même résultat, avec une simple addition de deux flèches au lieu d'une formule à développer. Avec dix sources de même fréquence, on additionne encore les flèches.
   - **Usage.** **C'est pour cela qu'en électricité et en vibrations on travaille en complexes.** Une somme de sinusoïdes de même fréquence devient une somme de points du plan. La phase se lit directement : c'est un angle.

::: demonstration

**Données.** $x_1(t) = A\cos(\omega t)$ et $x_2(t) = B\sin(\omega t)$, avec $A = 3$ µm et $B = 4$ µm.

**On cherche.** L'amplitude $R$ et la phase $\varphi$ de $x = x_1 + x_2 = R\cos(\omega t + \varphi)$.

**Raisonnement.** Démonstration directe : on associe à chaque vibration son amplitude complexe, on les additionne, puis le module et l'argument donnent $R$ et $\varphi$.

**Étape 1, les amplitudes complexes.** À une vibration $R\cos(\omega t + \varphi)$, on associe le complexe $R\,e^{i\varphi}$. On le note avec une lettre soulignée : $\underline{X_1}$ pour $x_1$, $\underline{X_2}$ pour $x_2$.

:::: calcul Les deux flèches
- [3] La première vibration a une phase nulle :

  $$\underline{X_1} = A$$

- [3] La seconde est en retard d'un quart de tour, car $\sin(\omega t) = \cos\left(\omega t - \dfrac{\pi}{2}\right)$ :

  $$\underline{X_2} = B\,e^{-i\frac{\pi}{2}}$$

- [4] Le cosinus de $\dfrac{\pi}{2}$ est nul et son sinus vaut 1, donc $e^{-i\frac{\pi}{2}} = -i$.
- [1] La seconde amplitude complexe :

  $$\underline{X_2} = -iB$$

::::

**Étape 2, la somme.** Chaque vibration est la partie réelle de son amplitude complexe multipliée par $e^{i\omega t}$.

:::: calcul Additionner, puis lire le module et l'argument
- [3] La partie réelle d'une somme est la somme des parties réelles :

  $$x_1(t) + x_2(t) = \mathrm{Re}\big((\underline{X_1} + \underline{X_2})\,e^{i\omega t}\big)$$

- [3] L'amplitude complexe de la somme est donc :

  $$\underline{X} = A - iB$$

- [4] Son module donne l'amplitude :

  $$R = \sqrt{A^2 + B^2}$$

- [1] Son argument donne la phase :

  $$\cos\varphi = \frac{A}{R} \qquad \sin\varphi = -\frac{B}{R}$$

::::

**Étape 3, application numérique.** L'amplitude :

$$\sqrt{3^2 + 4^2} = \sqrt{25} = 5 \text{ µm}$$

Le cosinus de la phase vaut $3 / 5$ et son sinus $-4 / 5$. La calculatrice donne environ $-53{,}1°$.

**Conclusion.** $x(t) \approx 5\cos(\omega t - 53{,}1°)$ : amplitude 5 µm, comme avec les formules d'addition.

:::

```python run
import cmath
from math import degrees, pi

AMPLITUDE_1 = 3    # µm : 3 cos(ωt)
AMPLITUDE_2 = 4    # µm : 4 sin(ωt)
PHASE_2 = -pi / 2  # sin(ωt) = cos(ωt − π/2)


def fr(value, digits=1):
    """Format a number with a French decimal comma."""
    return f"{value:.{digits}f}".replace(".", ",").replace("-", "−")


arrow_1 = cmath.rect(AMPLITUDE_1, 0)
arrow_2 = cmath.rect(AMPLITUDE_2, PHASE_2)
total = arrow_1 + arrow_2
amplitude, phase = cmath.polar(total)
print(f"partie réelle {fr(total.real, 0)}")
print(f"partie imaginaire {fr(total.imag, 0)}")
print(f"amplitude {fr(amplitude, 0)} µm ; phase ≈ {fr(degrees(phase))}°")
```

![Les vibrations x₁ = 3 cos ωt (bleu), x₂ = 4 sin ωt (orange) et leur somme x ≈ 5 cos(ωt − 53,1°) (vert), qui vaut 3 en ωt = 0 et culmine à 5 en ωt ≈ 53,1°](img/nombres-complexes-graphe-ex3.svg)

**Sur le graphe.**

- **Lien.** La vibration est la partie réelle de la flèche qui tourne : $x(t) = \mathrm{Re}\big((3 - 4i)\,e^{i\omega t}\big)$.
- **En $\omega t = 0$.** La flèche est figée sur $3 - 4i$ : la courbe verte part de $\mathrm{Re}(3 - 4i) = 3$.
- **En $\omega t \approx 53{,}1°$.** La flèche est couchée sur l'axe réel : la courbe atteint son maximum, $|3 - 4i| = 5$.
- **Pointillés.** Les courbes $x_1$ et $x_2$, dont la somme point par point donne la courbe verte.
- **Interprétation.** Le plan complexe et le graphe dans le temps disent la même chose : amplitude 5, retard d'environ 53,1°.

## Exercice 7 — Équilibrer un rotor avec une masse d'essai (exercice pivot : maintenance)

**Difficulté : 5/5**

**Énoncé.** Un ventilateur d'atelier vibre trop. Le technicien de maintenance mesure la vibration avec un capteur, posé sur le palier (la pièce qui porte l'arbre). Un repère collé sur le rotor donne la phase. Le technicien écrit la vibration comme une amplitude complexe, en micromètres (µm).

- Sans masse ajoutée : $V_0 = 3 + 4i$.
- Avec une **masse d'essai** de 10 g vissée sur le repère (angle 0) : $V_1 = -1 + 6i$.

Les angles sont comptés à partir du repère, dans le sens de rotation. Une masse $m$, en grammes, posée à l'angle $\theta$ est représentée par le complexe $M = m\,e^{i\theta}$. On admet qu'elle ajoute $\alpha M$ à la vibration : c'est le modèle linéaire. Le nombre complexe $\alpha$, fixe tant que la vitesse ne change pas, est le **coefficient d'influence**.

On cherche la masse de correction $M_c$ qui annule la vibration, une fois la masse d'essai retirée. Le constructeur demande moins de 0,5 µm après équilibrage. Le dessin montre déjà la correction : vos calculs doivent retrouver sa masse, son angle et sa position.

![Exercice 7, le rotor vu de face (schéma) : rayon 120 mm, repère de phase à 0° ; la masse d'essai de 10 g est posée sur le repère ; la masse de correction de 11,18 g est posée à 79,7° du repère dans le sens de rotation, soit à 166,9 mm le long de la jante](img/nombres-complexes-equilibrage.svg)

**Rappel.** La [longueur d'un arc](radians-cercle-trigo.md) de rayon $r$ et d'angle $\theta$, en radians, vaut $\ell = r\,\theta$ ; pour un angle en degrés, on le multiplie d'abord par $\pi / 180$.

1. Calculer le coefficient d'influence $\alpha$.
2. Calculer $M_c$ sous forme algébrique, puis sa masse (module) et son angle (argument), en degrés.
3. La masse se pose sur la jante, de rayon 120 mm. À quelle distance du repère, **mesurée le long de la jante**, faut-il la fixer ?
4. Le magasin n'a que des masses entières : on pose 11 g à 80°. Quelle vibration reste-t-il ? Le constructeur est-il satisfait ?

**Solution**

1. **Coefficient d'influence.** La masse d'essai vaut $M_e = 10$ (angle 0). Elle a changé la vibration de $V_1 - V_0 = -4 + 2i$, donc $\alpha = (-4 + 2i) / 10 = -0{,}4 + 0{,}2i$ µm par gramme.
2. **Masse de correction.** On veut $V_0 + \alpha M_c = 0$, donc $M_c = -V_0 / \alpha$. Avec le conjugué :

   $$M_c = \frac{-(3 + 4i)(-0{,}4 - 0{,}2i)}{0{,}4^2 + 0{,}2^2} = \frac{0{,}4 + 2{,}2i}{0{,}2} = 2 + 11i$$

   Sa masse vaut $\sqrt{4 + 121} = \sqrt{125} \approx 11{,}18$ g, à l'angle $\theta$ tel que $\tan\theta = 11 / 2$, avec $\theta$ aigu : $\theta \approx 79{,}7°$.
3. **Sur la jante.** $79{,}7° \approx 1{,}391$ rad, et $\ell = 120 \times 1{,}391 \approx 166{,}9$ mm.
4. **Avec 11 g à 80°.** La vibration restante vaut $V_0 + \alpha \times 11e^{i80°} \approx 0{,}07 + 0{,}05i$, de module $\approx 0{,}08$ µm : moins de 0,5 µm, le constructeur est satisfait. À 80°, soit environ 1,3963 rad, la masse se pose à $120 \times 1{,}3963 \approx 167{,}6$ mm du repère.

::: demonstration

**Données.** $V_0 = 3 + 4i$ ; $V_1 = -1 + 6i$ avec $M_e = 10$ g à l'angle 0 ; modèle linéaire $V = V_0 + \alpha M$ ; jante de rayon $r = 120$ mm ; seuil 0,5 µm.

**On cherche.** $\alpha$, puis $M_c$ (masse et angle), la distance $\ell$ le long de la jante et la vibration restante $V_r$ avec 11 g à 80°.

**Raisonnement.** Démonstration directe : le modèle linéaire donne $\alpha$, puis $M_c$ par une division avec le conjugué. Le module et l'argument donnent la masse et l'angle. On contrôle enfin la solution arrondie.

**Étape 1, les formules.**

:::: calcul La masse qui annule la vibration
- [3] Avec la masse d'essai, $V_1 = V_0 + \alpha M_e$. On isole $\alpha$ :

  $$\alpha = \frac{V_1 - V_0}{M_e}$$

- [3] On veut une vibration nulle, $V_0 + \alpha M_c = 0$ :

  $$M_c = -\frac{V_0}{\alpha}$$

- [4] On multiplie en haut et en bas par le conjugué de $\alpha$ pour rendre le dénominateur réel :

  $$M_c = -\frac{V_0\,\overline{\alpha}}{|\alpha|^2}$$

- [3] L'argument $\theta$ de $M_c$, en radians, donne la position sur la jante :

  $$\ell = r\,\theta$$

- [1] Avec une masse $M$ quelconque, il reste la vibration :

  $$V_r = V_0 + \alpha M$$

::::

**Étape 2, le coefficient d'influence en nombres.** On soustrait, puis on divise par 10 :

$$\frac{-4 + 2i}{10} = -0{,}4 + 0{,}2i$$

**Étape 3, la masse de correction en nombres.** Le carré du module du coefficient vaut $0{,}16 + 0{,}04 = 0{,}2$. Le numérateur :

$$-(3 + 4i)(-0{,}4 - 0{,}2i) = 1{,}2 + 0{,}6i + 1{,}6i + 0{,}8i^2 = 0{,}4 + 2{,}2i$$

On divise par 0,2 et on trouve $2 + 11i$. Son module est la masse :

$$\sqrt{2^2 + 11^2} = \sqrt{125} \approx 11{,}18 \text{ g}$$

Les parties réelle et imaginaire sont positives, donc l'angle est aigu, de cosinus $2 / \sqrt{125}$. La touche Arccos donne environ 79,7°.

**Étape 4, la position sur la jante en nombres.** On convertit l'angle en radians :

$$120 \times 79{,}7 \times \frac{\pi}{180} \approx 120 \times 1{,}391 \approx 166{,}9 \text{ mm}$$

**Étape 5, le contrôle avec 11 g à 80°.** Le cosinus de 80° vaut environ 0,1736 et son sinus 0,9848 :

$$11e^{i80°} \approx 1{,}910 + 10{,}833i$$

On multiplie par le coefficient d'influence, en remplaçant $i^2$ par $-1$ :

$$(-0{,}4 + 0{,}2i)(1{,}910 + 10{,}833i) \approx -2{,}931 - 3{,}951i$$

On ajoute $3 + 4i$ : il reste environ $0{,}069 + 0{,}049i$, de module $\sqrt{0{,}069^2 + 0{,}049^2} \approx 0{,}08$ µm.

La position de cette masse sur la jante se calcule comme à l'étape 4, avec 80° :

$$120 \times 80 \times \frac{\pi}{180} \approx 167{,}6 \text{ mm}$$

**Conclusion.** $\alpha = -0{,}4 + 0{,}2i$ ; $M_c = 2 + 11i$, soit 11,18 g à 79,7°, à 166,9 mm du repère le long de la jante. Avec 11 g à 80°, soit à 167,6 mm du repère, il reste environ 0,08 µm, sous les 0,5 µm demandés.

:::

```python run
from cmath import exp, phase
from math import degrees, radians

V0 = complex(3, 4)        # µm, without added mass
V1 = complex(-1, 6)       # µm, with the trial mass
TRIAL_MASS = 10           # g, at angle 0
RIM_RADIUS = 120          # mm
LIMIT = 0.5               # µm, required by the maker
STOCK_MASS = 11           # g, available in stock
STOCK_ANGLE = 80          # degrees


def fr(value, digits=2):
    """Format a number with a French decimal comma."""
    return f"{value:.{digits}f}".replace(".", ",").replace("-", "−")


alpha = (V1 - V0) / TRIAL_MASS
print(f"α = {fr(alpha.real, 1)} + {fr(alpha.imag, 1)}i µm/g")
correction = -V0 / alpha
angle = phase(correction)
print(f"Mc = {fr(correction.real, 0)} + {fr(correction.imag, 0)}i")
print(f"soit {fr(abs(correction))} g à {fr(degrees(angle), 1)}°")
print(f"le long de la jante : {fr(RIM_RADIUS * angle, 1)} mm")

stock_angle = radians(STOCK_ANGLE)
residual = V0 + alpha * STOCK_MASS * exp(1j * stock_angle)
print(f"avec {STOCK_MASS} g à {STOCK_ANGLE}°, posés à "
      f"{fr(RIM_RADIUS * stock_angle, 1)} mm :")
print(f"reste {fr(residual.real, 3)} + {fr(residual.imag, 3)}i")
print(f"module {fr(abs(residual))} µm")
print(f"sous {fr(LIMIT, 1)} µm :", "oui" if abs(residual) < LIMIT else "non")
```

![Exercice 7 : plan des vibrations en µm, à la même échelle sur les deux axes ; V₀ = 3 + 4i (bleu, sans masse), V₁ = −1 + 6i (orange, avec la masse d'essai) ; l'effet de la masse d'essai V₁ − V₀ = −4 + 2i (tirets violets) ; la masse de correction doit produire exactement −V₀ = −3 − 4i (vert) pour ramener la vibration à 0](img/nombres-complexes-equilibrage-graphe.svg)

**Sur le graphe.**

- **Flèche bleue.** La vibration de départ, $V_0$, d'amplitude 5 µm.
- **Tirets violets.** L'effet des 10 g d'essai : la vibration passe de $V_0$ à $V_1$.
- **Flèche verte.** L'effet que doit produire la correction : $-V_0$, pour revenir à l'origine. Elle est dessinée un peu à côté de la flèche bleue, pour qu'on voie les deux.
- **Interprétation.** La flèche verte est la flèche violette allongée et tournée. Le quotient de ces deux flèches vaut $M_c / M_e$ : il donne la masse (rapport des longueurs) et l'angle (écart des directions).

**Décision : on retire la masse d'essai. On fixe 11 g à 80° du repère, dans le sens de rotation, soit à environ 168 mm le long de la jante. La vibration calculée tombe de 5 µm à 0,08 µm, sous les 0,5 µm du constructeur. On mesure de nouveau pour le confirmer.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Calculez le produit $(1 + 2i)(1 - 2i)$.
2. Donnez le module et un argument de $-3i$.
3. On multiplie un nombre de module 2 et d'argument 30° par un nombre de module 5 et d'argument 90°. Quels sont le module et un argument du produit ?
4. Résolvez l'équation $\boldsymbol{z^2 + 9 = 0}$ avec des nombres complexes.
5. Cette question vient du cours sur les radians. Combien de radians font 135° ?

**Solution**

1. **5.** Un nombre multiplié par son conjugué donne le carré du module : 1 plus 4. À revoir : [Le conjugué, pour diviser](#le-conjugue-pour-diviser).
2. **Module 3, argument −90°.** La flèche a pour longueur 3 et pointe vers le bas. 270° convient aussi. À revoir : [Module, argument, forme exponentielle](#module-argument-forme-exponentielle).
3. **Module 10, argument 120°.** On multiplie les modules et on additionne les arguments. À revoir : [Multiplier, c'est allonger et tourner](#multiplier-c-est-allonger-et-tourner).
4. **3i et −3i.** Le carré de chacun de ces deux nombres vaut −9. À revoir : les racines conjuguées, à la fin de la section [Les formules](#les-formules).
5. **3π/4, soit environ 2,36 rad.** On multiplie 135 par π, puis on divise par 180. À revoir : [Radians et cercle trigonométrique](radians-cercle-trigo.md).

## L'essentiel

- Un point du plan qu'on sait multiplier :
  - $\boldsymbol{z = a + ib}$
  - $\boldsymbol{i^2 = -1}$
- Module (longueur), argument (angle), forme exponentielle :
  - $\boldsymbol{|z| = \sqrt{a^2 + b^2}}$
  - $\boldsymbol{z = r\,e^{i\theta}}$
- Multiplier : modules multipliés, arguments additionnés.
  - $\boldsymbol{r_1 e^{i\theta_1} \cdot r_2 e^{i\theta_2} = r_1 r_2\, e^{i(\theta_1 + \theta_2)}}$
  - $\boldsymbol{\left(r e^{i\theta}\right)^n = r^n e^{in\theta}}$
- Diviser : multiplier en haut et en bas par le conjugué du dénominateur.
  - $\boldsymbol{z\,\bar{z} = a^2 + b^2}$
- Si le discriminant est négatif, $\boldsymbol{\Delta < 0}$, deux racines complexes conjuguées :
  - $\boldsymbol{z_{1,2} = \dfrac{-b \pm i\sqrt{-\Delta}}{2a}}$
- À quoi cela sert : faire tourner un point, contrôler un angle, additionner des vibrations ou des courants alternatifs.
- Image mentale : une flèche qui s'allonge et qui tourne.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer en forme algébrique | développer avec $i^2 = -1$ ; module $\sqrt{a^2 + b^2}$ | Exercice 1 |
| Diviser | multiplier en haut et en bas par le conjugué $a - ib$ du dénominateur | Exemple travaillé, exercice 4 |
| Résoudre avec $\Delta < 0$ | $\frac{-b \pm i\sqrt{-\Delta}}{2a}$ | Exercice 2 |
| Passer en forme exponentielle | $r = \sqrt{a^2 + b^2}$, puis $\theta$ avec $\cos\theta = a / r$ et $\sin\theta = b / r$ | Exercice 3 |
| Calculer une puissance | Moivre : $r^n e^{in\theta}$ | Exercice 3 |
| Contrôler un angle et deux longueurs en $B$ | quotient $\frac{z_C - z_B}{z_A - z_B}$ : argument et module | Exercice 4 |
| Répartir $n$ trous sur un cercle | multiplier le premier par $e^{2i\pi/n}$, autant de fois que nécessaire ; la somme est nulle si $n \geq 2$ | Exercice 5 |
| Additionner des vibrations de même fréquence | additionner les amplitudes complexes $R\,e^{i\varphi}$ | Exercice 6 |
| Équilibrer un rotor | coefficient : (vibration avec l'essai − vibration de départ) / masse d'essai ; correction : − vibration de départ / coefficient | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Arnaud Bodin, Benjamin Boutin et Pascal Romon, *Nombres complexes*, Exo7](https://exo7.emath.fr/cours/ch_complexes.pdf) : les six démonstrations de la partie « Les formules ».
- [Ministère de l'Éducation nationale, *Programme de mathématiques expertes de terminale générale*](https://eduscol.education.gouv.fr/sites/default/files/document/spe264annexe1158825pdf-84165.pdf) : ce qui est attendu en terminale, dont le module et l'argument d'un quotient.

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Les nombres complexes, le cours](https://youtu.be/ABo2m52oEYw)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Calculer le module d'un nombre complexe](https://youtu.be/Hu0jjS5O2u4)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Passer de la forme trigonométrique à la forme algébrique](https://youtu.be/kmb3-hNiBq8)
- [Vidéo — Exo7Math : Nombres complexes, partie 1, définitions et opérations](https://youtu.be/utABzdEXLuE)
- [Vidéo — Exo7Math : Nombres complexes, partie 3, argument et trigonométrie](https://youtu.be/k9eqlVv535o)
- [YouTube — nombres complexes, forme algébrique](https://www.youtube.com/results?search_query=yvan+monka+nombres+complexes+forme+alg%C3%A9brique)
- [YouTube — forme exponentielle d'un nombre complexe](https://www.youtube.com/results?search_query=yvan+monka+forme+exponentielle+complexe)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
