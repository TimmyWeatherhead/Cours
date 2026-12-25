---
id: Timmy-RDM-ELF-E3D-001
titre: Élasticité en trois dimensions
niveau: expert
classe: BAC+4
tags: [master, BC05, élasticité, tenseur des contraintes, tenseur des déformations, loi de Hooke, coefficients de Lamé, contrainte plane, déformation plane, rosette de jauges, énergie de déformation, poteau]
metiers: [Conception mécanique et calcul]
ordre: 1
resume: Un logiciel de calcul ne voit pas des poutres, il voit des points de matière. En chaque point, il calcule comment la matière se déforme et quels efforts intérieurs elle porte. Ce cours donne les équations qui relient ces grandeurs, puis les applique à des jauges collées sur une pièce réelle. Les exercices vont d'une éprouvette en aluminium à un réservoir d'air comprimé qui chauffe.
---

> **Fil rouge 6 (élasticité et éléments finis)** · **Vient de** : [état de contrainte et cercle de Mohr](../fil-3-composees/etat-contrainte-cercle-mohr.md), [critères de Tresca et de von Mises](../fil-3-composees/criteres-tresca-von-mises.md), [énergie de déformation et Castigliano](../fil-4-stabilite-energie/energie-castigliano-menabrea.md) · **Sert à** : [éléments finis de barres](elements-finis-barres.md), [éléments finis plans](elements-finis-plans.md)

> **Programme officiel** · Master Mécanique, fiche nationale RNCP38682 (France compétences) · bloc RNCP38682BC05 « Résoudre des problèmes complexes en mobilisant les concepts fondamentaux de mécanique » (compétences « Mobiliser les connaissances théoriques approfondies dans les domaines de la mécanique (fluides, solides) » et « Dimensionner ou modéliser tout ou partie de systèmes mécaniques et énergétiques » : tenseurs des contraintes et des déformations, loi de Hooke en trois dimensions, contrainte plane et déformation plane, équations d'équilibre, conditions aux limites, énergie de déformation, mesure par jauges)

**À la fin de ce cours, vous saurez :**

- passer d'une déformation à une contrainte avec la loi de Hooke, dans un métal quelconque (exercices 1 et 2) ;
- calculer l'énergie stockée dans une pièce et en tirer une flèche (exercice 3) ;
- dépouiller une rosette de jauges et conclure sur la résistance (exercices 4 et 6) ;
- choisir entre contrainte plane et déformation plane (exercice 5) ;
- corriger des jauges de l'effet de la température (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## De la poutre au solide

Jusqu'ici, la potence était un assemblage de poutres. La résistance des matériaux (RDM) résume chaque section par six nombres, le torseur de cohésion. Elle en déduit une contrainte normale $\sigma$ et une contrainte tangentielle $\tau$ sur la section droite.

Un logiciel d'éléments finis ne connaît pas de section. Il découpe la pièce en petits volumes. En chaque point, il calcule **trois déplacements** $u$, $v$, $w$, **six déformations** et **six contraintes**. Ce cours donne les équations qui relient ces grandeurs : c'est l'**élasticité linéaire en trois dimensions**.

::: facile
La résistance des matériaux (RDM) regarde la poutre section par section.
L'élasticité regarde chaque point de la matière.
En un point : 3 déplacements.
En un point : 6 déformations.
En un point : 6 contraintes.
Un logiciel d'éléments finis calcule tout cela.
:::

## Une jauge mesure un allongement, pas une contrainte

Pour vérifier un calcul, on colle sur la pièce une **jauge de déformation** : un fil fin en zigzag dont la résistance électrique varie avec son allongement. Elle mesure l'allongement relatif $\varepsilon$ dans **une seule direction**, en µm/m (millionièmes).

Trois jauges collées en étoile forment une **rosette**. Avec trois directions, on retrouve tout l'état de déformation de la surface. La **loi de Hooke** le transforme en contraintes. Le [critère de von Mises](../fil-3-composees/criteres-tresca-von-mises.md) dit enfin si la pièce résiste.

::: facile
Une jauge est un fil collé sur la pièce.
Elle s'allonge avec la pièce.
Elle mesure ε dans une direction.
Une rosette : 3 jauges, 3 directions.
La loi de Hooke donne les contraintes.
Von Mises dit si la pièce résiste.
:::

## Deux constantes suffisent pour un métal

Un acier laminé a le même comportement dans toutes les directions : on dit qu'il est **isotrope**. Deux constantes suffisent alors : le module d'Young $E$ et le coefficient de Poisson $\nu$, déjà mesurés par l'[essai de traction](../fil-1-bases/contrainte-deformation-essai-traction.md).

Les éléments finis préfèrent souvent deux autres constantes, les **coefficients de Lamé** $\lambda$ et $\mu$. Ce sont les mêmes informations, écrites autrement.

```mermaid
flowchart TB
    A["Déplacements<br/>u, v, w"] --> B["Déformations :<br/>tenseur ε"]
    B --> C["Loi de Hooke :<br/>E, ν ou λ, μ"]
    C --> D["Contraintes :<br/>tenseur σ"]
    D --> E["Équilibre :<br/>div σ + f = 0"]
    D --> F["Von Mises :<br/>σ éq"]
    B --> G["Rosette :<br/>3 jauges"]
    G --> C
```

> **À retenir** : en élasticité linéaire, un point est décrit par **deux tenseurs symétriques**, $\boldsymbol{\sigma}$ et $\boldsymbol{\varepsilon}$. La **loi de Hooke** les relie, avec deux constantes pour un matériau isotrope. Une jauge mesure $\varepsilon$, jamais $\sigma$.

::: facile
L'acier réagit pareil dans toutes les directions.
On dit qu'il est isotrope.
2 nombres le décrivent : E et ν.
On peut aussi utiliser λ et μ.
Ce sont les mêmes informations.
:::

# Les formules

## Le tenseur des contraintes

On reprend le [cours du cercle de Mohr](../fil-3-composees/etat-contrainte-cercle-mohr.md) : sur une facette de normale sortante $\vec{n}$, le vecteur contrainte vaut $\vec{T} = \boldsymbol{\sigma}\,\vec{n}$ (théorème de Cauchy). Ce cours écrit le tenseur en gras, $\boldsymbol{\sigma}$, et ses composantes avec deux indices, $\sigma_{xy} = \tau_{xy}$ :

$$\boldsymbol{\sigma} = \begin{pmatrix} \sigma_{xx} & \sigma_{xy} & \sigma_{xz} \\ \sigma_{xy} & \sigma_{yy} & \sigma_{yz} \\ \sigma_{xz} & \sigma_{yz} & \sigma_{zz} \end{pmatrix}$$

**Ce que cela représente.**

- **Données.** Neuf composantes en MPa : $\sigma_{ij}$ agit sur la face de normale $\vec{i}$, dans la direction $\vec{j}$.
- **Méthode.** L'équilibre en moment d'un petit cube impose la symétrie : $\sigma_{yx} = \sigma_{xy}$, $\sigma_{zx} = \sigma_{xz}$, $\sigma_{zy} = \sigma_{yz}$.
- **Résultat.** Il reste $9 - 3 = 6$ composantes indépendantes : trois normales sur la diagonale, trois tangentielles hors diagonale.
- **Interprétation.** En notation de Voigt, on les range en colonne : $\{\sigma\} = (\sigma_{xx}, \sigma_{yy}, \sigma_{zz}, \sigma_{xy}, \sigma_{yz}, \sigma_{xz})$, la forme qu'utilisent les éléments finis.

![Élément de volume en M, cube de côtés parallèles à x, y, z (z vers le lecteur) : sur la face +x agissent σxx (normale), σxy et σxz (tangentielles) ; sur la face +y, σyy, σyx = σxy et σyz ; sur la face +z, σzz, σzx = σxz et σzy = σyz ; flèches dans le sens positif ; neuf composantes, six différentes : le tenseur des contraintes est symétrique](img/ela-cube.svg)

## Le tenseur des déformations

Le point M se déplace de $\vec{u}(M) = (u, v, w)$. Si deux points voisins se déplacent autant, le morceau de matière bouge sans se déformer. La **déformation** mesure donc les **dérivées** du déplacement. En petits déplacements :

$$\varepsilon_{xx} = \frac{\partial u}{\partial x} \qquad \varepsilon_{xy} = \frac{1}{2}\left(\frac{\partial u}{\partial y} + \frac{\partial v}{\partial x}\right) \qquad \gamma_{xy} = 2\,\varepsilon_{xy}$$

Les autres composantes s'obtiennent en permutant $x$, $y$, $z$ et $u$, $v$, $w$. Le tenseur $\boldsymbol{\varepsilon}$, symétrique, a la même forme que $\boldsymbol{\sigma}$.

**Ce que cela représente.**

- **Données.** $\varepsilon_{xx}$ est l'allongement relatif d'un segment parallèle à $\vec{x}$ ; $\gamma_{xy}$, la **distorsion**, est la diminution de l'angle droit entre $\vec{x}$ et $\vec{y}$, en radians.
- **Méthode.** On suit deux petits côtés perpendiculaires, $dx$ et $dy$, et l'on mesure leur allongement et leur rotation : $\varepsilon_{xx} = \partial u/\partial x$, et les côtés tournent de $\partial v/\partial x$ et $\partial u/\partial y$.
- **Résultat.** L'angle droit diminue de la somme des deux rotations : $\gamma_{xy} = \partial u/\partial y + \partial v/\partial x = 2\,\varepsilon_{xy}$.
- **Interprétation.** Les logiciels affichent $\gamma_{xy}$ (notation de Voigt) ; le tenseur contient $\varepsilon_{xy}$, sa moitié. Vérifiez toujours lequel vous lisez.

![Les deux façons de se déformer, carré de côté 1 en gris pointillé, carré déformé en bleu : à gauche, allongement εxx = 230 µm/m et contraction εyy = −69 µm/m (effet Poisson), amplification × 1 000 ; à droite, distorsion γxy = 2 εxy = 18,5 µm/m : l'angle droit diminue de γxy, chaque côté tourne de γxy/2, amplification × 10 000 (angle dessiné 10,6°)](img/ela-deformation.svg)

::: demonstration L'allongement et la distorsion d'un petit carré

**Données.** Un point $P(x, y)$, un point $Q$ à la distance $dx$ suivant $\vec{x}$, un point $R$ à la distance $dy$ suivant $\vec{y}$. Les dérivées du déplacement $(u, v)$ sont très petites devant 1.

**On cherche.** L'allongement relatif de $PQ$ et la diminution de l'angle droit en $P$.

**Raisonnement.** Démonstration directe : on écrit le déplacement de $Q$ et de $R$ au premier ordre, puis on calcule une longueur et deux angles.

:::: calcul Allongement et rotation des deux côtés
- [3] Au premier ordre, $Q$ se déplace de $u + (\partial u/\partial x)\,dx$ suivant $\vec{x}$ et de $v + (\partial v/\partial x)\,dx$ suivant $\vec{y}$.
- [3] On retranche le déplacement de $P$ : le côté $PQ$ devient le vecteur de composantes

  $$\left(1 + \frac{\partial u}{\partial x}\right)dx \qquad \frac{\partial v}{\partial x}\,dx$$

- [4] Sa longueur vaut $(1 + \partial u/\partial x)\,dx$, car le carré de $\partial v/\partial x$ est négligeable. L'allongement relatif est donc $\varepsilon_{xx} = \partial u/\partial x$.
- [4] Pour un petit angle, l'angle est égal à sa tangente : $PQ$ tourne de $\partial v/\partial x$ vers $\vec{y}$.
- [4] De même, $PR$ tourne de $\partial u/\partial y$ vers $\vec{x}$. L'angle droit se ferme de la somme des deux.
- [1] Résultat :

  $$\varepsilon_{xx} = \frac{\partial u}{\partial x} \qquad \gamma_{xy} = \frac{\partial u}{\partial y} + \frac{\partial v}{\partial x}$$

::::

**Conclusion.** Les déformations sont les dérivées du déplacement. $\varepsilon_{xx}$ est sans unité et $\gamma_{xy}$ est en radians.

**Source.** [Nam-Ho Kim, *Review of Solid Mechanics*, université de Floride, p. 26 à 29](https://www.mae.ufl.edu/nkim/IntroFEA/Chapter5.pdf).

:::

## La loi de Hooke en trois dimensions

Pour un matériau élastique, linéaire et isotrope, chaque contrainte normale allonge dans sa direction et raccourcit dans les deux autres (effet Poisson). On superpose les trois effets ([David Roylance, *Pressure Vessels*, MIT (Massachusetts Institute of Technology), p. 6](https://web.mit.edu/course/3/3.11/www/modules/pv.pdf)) :

$$\boldsymbol{\varepsilon} = \frac{1 + \nu}{E}\,\boldsymbol{\sigma} - \frac{\nu}{E}\,\operatorname{tr}(\boldsymbol{\sigma})\,\boldsymbol{I}$$

Dans l'autre sens, avec les **coefficients de Lamé** $\lambda$ et $\mu$ :

$$\boldsymbol{\sigma} = \lambda\,\operatorname{tr}(\boldsymbol{\varepsilon})\,\boldsymbol{I} + 2\mu\,\boldsymbol{\varepsilon} \qquad \lambda = \frac{E\,\nu}{(1 + \nu)(1 - 2\nu)} \qquad \mu = G = \frac{E}{2(1 + \nu)}$$

**Ce que cela représente.**

- **Données.** Acier S235 (NF EN 10025-2, données communes de la matière) : $E = 210\,000$ MPa, $\nu = 0{,}3$.
- **Méthode.** On remplace dans les deux formules :

  $$\lambda = \frac{210\,000 \times 0{,}3}{1{,}3 \times 0{,}4} \approx 121\,154 \text{ MPa} \qquad \mu = \frac{210\,000}{2 \times 1{,}3} \approx 80\,769 \text{ MPa}$$

- **Résultat.** $\lambda \approx 121\,154$ MPa et $\mu = G \approx 80\,769$ MPa, le module de Coulomb du [cours de torsion](../fil-1-bases/torsion.md) (arrondi à 80 800 MPa).
- **Interprétation.** Hors diagonale, la loi se réduit à $\sigma_{xy} = 2\mu\,\varepsilon_{xy} = G\,\gamma_{xy}$, la loi du cisaillement déjà vue en torsion.

::: demonstration Les coefficients de Lamé à partir de E et ν

**Données.** La loi $E\,\boldsymbol{\varepsilon} = (1 + \nu)\,\boldsymbol{\sigma} - \nu\operatorname{tr}(\boldsymbol{\sigma})\,\boldsymbol{I}$, et $\operatorname{tr}(\boldsymbol{I}) = 3$.

**On cherche.** $\boldsymbol{\sigma}$ en fonction de $\boldsymbol{\varepsilon}$, puis $\lambda$ et $\mu$.

**Raisonnement.** Démonstration directe : on prend la trace des deux membres pour exprimer $\operatorname{tr}(\boldsymbol{\sigma})$, puis on isole $\boldsymbol{\sigma}$.

:::: calcul Inversion de la loi de Hooke
- [3] La trace est linéaire ; on l'applique aux deux membres :

  $$\operatorname{tr}(\boldsymbol{\varepsilon}) = \frac{1 + \nu}{E}\operatorname{tr}(\boldsymbol{\sigma}) - \frac{3\nu}{E}\operatorname{tr}(\boldsymbol{\sigma})$$

- [4] On met $\operatorname{tr}(\boldsymbol{\sigma})/E$ en facteur : $1 + \nu - 3\nu = 1 - 2\nu$.
- [3] On isole la trace des contraintes, pour $\nu \ne 0{,}5$ :

  $$\operatorname{tr}(\boldsymbol{\sigma}) = \frac{E}{1 - 2\nu}\operatorname{tr}(\boldsymbol{\varepsilon})$$

- [3] On isole $\boldsymbol{\sigma}$ dans la loi de départ, en multipliant par $E/(1 + \nu)$ :

  $$\boldsymbol{\sigma} = \frac{E}{1 + \nu}\boldsymbol{\varepsilon} + \frac{\nu}{1 + \nu}\operatorname{tr}(\boldsymbol{\sigma})\boldsymbol{I}$$

- [4] On remplace $\operatorname{tr}(\boldsymbol{\sigma})$ par son expression : le facteur de $\operatorname{tr}(\boldsymbol{\varepsilon})\boldsymbol{I}$ devient $\nu/(1 + \nu) \times E/(1 - 2\nu)$, c'est-à-dire $\lambda$.
- [4] On identifie avec $\lambda\operatorname{tr}(\boldsymbol{\varepsilon})\boldsymbol{I} + 2\mu\boldsymbol{\varepsilon}$ : $2\mu = E/(1 + \nu)$.
- [1] Résultat :

  $$\boldsymbol{\sigma} = \lambda\operatorname{tr}(\boldsymbol{\varepsilon})\boldsymbol{I} + 2\mu\boldsymbol{\varepsilon} \qquad \lambda = \frac{E\,\nu}{(1 + \nu)(1 - 2\nu)} \qquad \mu = \frac{E}{2(1 + \nu)}$$

::::

**Conclusion.** $\lambda$ et $\mu$ s'expriment avec $E$ et $\nu$, et se mesurent en MPa comme $E$.

**Source.** [David Roylance, *Constitutive Equations*, MIT (Massachusetts Institute of Technology), p. 3 à 5](https://web.mit.edu/course/3/3.11/www/modules/const.pdf) ; [Nam-Ho Kim, *Review of Solid Mechanics*, université de Floride, p. 38](https://www.mae.ufl.edu/nkim/IntroFEA/Chapter5.pdf). Ces cours donnent la loi dans les deux sens ; le passage de l'un à l'autre est détaillé ici.

:::

## Contrainte plane et déformation plane

Deux cas ramènent le problème à deux dimensions, ceux des éléments finis plans.

**Contrainte plane** : une plaque mince, ou la **surface libre** d'une pièce, où $\sigma_{zz} = \sigma_{xz} = \sigma_{yz} = 0$. En notation de Voigt, avec $\gamma_{xy}$ :

$$\begin{pmatrix} \sigma_{xx} \\ \sigma_{yy} \\ \sigma_{xy} \end{pmatrix} = \frac{E}{1 - \nu^2}\begin{pmatrix} 1 & \nu & 0 \\ \nu & 1 & 0 \\ 0 & 0 & \frac{1 - \nu}{2} \end{pmatrix}\begin{pmatrix} \varepsilon_{xx} \\ \varepsilon_{yy} \\ \gamma_{xy} \end{pmatrix} \qquad \varepsilon_{zz} = -\frac{\nu}{1 - \nu}\left(\varepsilon_{xx} + \varepsilon_{yy}\right)$$

**Ce que cela représente.**

- **Données.** Déformations de la face tendue du poteau (exemple travaillé), notées ici dans le plan $(\vec{x}, \vec{y})$ : $\varepsilon_{xx} = 230$ µm/m, $\varepsilon_{yy} = -69$ µm/m, $\gamma_{xy} = 0$ ; $E/(1 - \nu^2) = 210\,000/0{,}91 \approx 230\,769$ MPa.
- **Méthode.** Première ligne de la matrice $[D]$, écrite avec ses symboles, puis appliquée :

  $$\sigma_{xx} = \frac{E}{1 - \nu^2}\left(\varepsilon_{xx} + \nu\,\varepsilon_{yy}\right) = 230\,769 \times \left(230 - 0{,}3 \times 69\right) \times 10^{-6}$$

- **Résultat.** $\sigma_{xx} \approx 48{,}3$ MPa ; la deuxième ligne donne $\sigma_{yy} = E/(1 - \nu^2) \times (\varepsilon_{yy} + \nu\,\varepsilon_{xx}) = 230\,769 \times (-69 + 0{,}3 \times 230) \times 10^{-6} = 0$.
- **Interprétation.** La surface, libre, se contracte aussi en épaisseur, sans contrainte : $\varepsilon_{zz} = -\nu/(1 - \nu) \times (\varepsilon_{xx} + \varepsilon_{yy}) \approx -0{,}429 \times 161 \approx -69$ µm/m.

::: demonstration La loi de Hooke en contrainte plane

**Données.** La loi de Hooke $\boldsymbol{\sigma} = \lambda\operatorname{tr}(\boldsymbol{\varepsilon})\boldsymbol{I} + 2\mu\boldsymbol{\varepsilon}$ ; l'hypothèse de contrainte plane $\sigma_{zz} = \sigma_{xz} = \sigma_{yz} = 0$.

**On cherche.** La matrice qui relie $(\sigma_{xx}, \sigma_{yy}, \sigma_{xy})$ à $(\varepsilon_{xx}, \varepsilon_{yy}, \gamma_{xy})$, et $\varepsilon_{zz}$.

**Raisonnement.** Démonstration directe : la condition $\sigma_{zz} = 0$ donne $\varepsilon_{zz}$, que l'on reporte dans les deux autres composantes normales.

:::: calcul Matrice de Hooke en contrainte plane
- [3] Composante $zz$ de la loi, égale à 0 par hypothèse :

  $$\sigma_{zz} = \lambda\left(\varepsilon_{xx} + \varepsilon_{yy} + \varepsilon_{zz}\right) + 2\mu\,\varepsilon_{zz} = 0$$

- [3] On isole $\varepsilon_{zz}$ ; $\lambda + 2\mu > 0$, on peut diviser :

  $$\varepsilon_{zz} = -\frac{\lambda}{\lambda + 2\mu}\left(\varepsilon_{xx} + \varepsilon_{yy}\right)$$

- [4] On écrit $\lambda$ et $2\mu$ sur le dénominateur commun $(1 + \nu)(1 - 2\nu)$ : leurs numérateurs valent $E\,\nu$ et $E\,(1 - 2\nu)$, donc $\lambda/(\lambda + 2\mu) = \nu/(\nu + 1 - 2\nu) = \nu/(1 - \nu)$.
- [3] La trace devient :

  $$\operatorname{tr}(\boldsymbol{\varepsilon}) = \left(1 - \frac{\nu}{1 - \nu}\right)(\varepsilon_{xx} + \varepsilon_{yy}) = \frac{1 - 2\nu}{1 - \nu}(\varepsilon_{xx} + \varepsilon_{yy})$$

- [3] On la reporte dans la composante $xx$ :

  $$\sigma_{xx} = \lambda\,\frac{1 - 2\nu}{1 - \nu}\left(\varepsilon_{xx} + \varepsilon_{yy}\right) + 2\mu\,\varepsilon_{xx}$$

- [3] On écrit les deux coefficients avec le même dénominateur :

  $$\lambda\,\frac{1 - 2\nu}{1 - \nu} = \frac{E\,\nu}{1 - \nu^2} \qquad 2\mu = \frac{E}{1 + \nu} = \frac{E\,(1 - \nu)}{1 - \nu^2}$$

- [4] On additionne les termes en $\varepsilon_{xx}$ : $E\,\nu + E\,(1 - \nu) = E$, et il reste $E/(1 - \nu^2)$.
- [4] Hors diagonale, $\sigma_{xy} = 2\mu\,\varepsilon_{xy} = G\,\gamma_{xy}$, avec $G = E\,(1 - \nu)/(2\,(1 - \nu^2))$.
- [1] Résultat :

  $$\sigma_{xx} = \frac{E}{1 - \nu^2}\left(\varepsilon_{xx} + \nu\,\varepsilon_{yy}\right) \qquad \sigma_{xy} = \frac{E}{1 - \nu^2} \times \frac{1 - \nu}{2}\,\gamma_{xy} \qquad \varepsilon_{zz} = -\frac{\nu}{1 - \nu}\left(\varepsilon_{xx} + \varepsilon_{yy}\right)$$

::::

**Conclusion.** En contrainte plane, la matrice $[D]$ est bien celle qui est annoncée, en MPa. $\sigma_{yy}$ s'obtient en échangeant $x$ et $y$.

**Source.** [Nam-Ho Kim, *Review of Solid Mechanics*, université de Floride, p. 40 et 41](https://www.mae.ufl.edu/nkim/IntroFEA/Chapter5.pdf) ; [David Roylance, *Constitutive Equations*, MIT (Massachusetts Institute of Technology), p. 3](https://web.mit.edu/course/3/3.11/www/modules/const.pdf).

:::

**Déformation plane** : une pièce longue suivant $\vec{z}$, bloquée à ses bouts (barrage, tube épais, arbre cannelé), où $\varepsilon_{zz} = \varepsilon_{xz} = \varepsilon_{yz} = 0$ ([Nam-Ho Kim, *Review of Solid Mechanics*, université de Floride, p. 42 et 43](https://www.mae.ufl.edu/nkim/IntroFEA/Chapter5.pdf)) :

$$\begin{pmatrix} \sigma_{xx} \\ \sigma_{yy} \\ \sigma_{xy} \end{pmatrix} = \frac{E}{(1 + \nu)(1 - 2\nu)}\begin{pmatrix} 1 - \nu & \nu & 0 \\ \nu & 1 - \nu & 0 \\ 0 & 0 & \frac{1 - 2\nu}{2} \end{pmatrix}\begin{pmatrix} \varepsilon_{xx} \\ \varepsilon_{yy} \\ \gamma_{xy} \end{pmatrix} \qquad \sigma_{zz} = \nu\left(\sigma_{xx} + \sigma_{yy}\right)$$

**Ce que cela représente.**

- **Données.** Les mêmes déformations $\varepsilon_{xx} = 230$ µm/m et $\varepsilon_{yy} = -69$ µm/m, mais $\varepsilon_{zz}$ empêché.
- **Méthode.** Le facteur vaut $E/((1 + \nu)(1 - 2\nu)) = 210\,000/0{,}52 \approx 403\,846$ MPa ; première ligne :

  $$\sigma_{xx} = \frac{E}{(1 + \nu)(1 - 2\nu)}\left((1 - \nu)\,\varepsilon_{xx} + \nu\,\varepsilon_{yy}\right) = 403\,846 \times \left(0{,}7 \times 230 - 0{,}3 \times 69\right) \times 10^{-6}$$

- **Résultat.** $\sigma_{xx} \approx 56{,}7$ MPa, $\sigma_{yy} \approx 8{,}4$ MPa et $\sigma_{zz} = \nu(\sigma_{xx} + \sigma_{yy}) = 0{,}3 \times 65{,}0 \approx 19{,}5$ MPa. Cette dernière formule vient de la loi de Hooke écrite suivant $\vec{z}$, avec $\varepsilon_{zz} = 0$.
- **Interprétation.** Empêcher une déformation fait naître une contrainte : les mêmes $\varepsilon$ donnent 17 % de contrainte en plus. Se tromper d'hypothèse fausse un calcul plan.

## La rosette de jauges

Une jauge d'angle $\theta$, compté depuis $\vec{x}$, mesure l'allongement dans sa direction. Comme pour les contraintes du cercle de Mohr, il dépend de l'angle double, avec $\gamma_{xy}/2$ à la place de $\tau_{xy}$ :

$$\varepsilon(\theta) = \frac{\varepsilon_{xx} + \varepsilon_{yy}}{2} + \frac{\varepsilon_{xx} - \varepsilon_{yy}}{2}\cos 2\theta + \frac{\gamma_{xy}}{2}\sin 2\theta$$

Pour une **rosette rectangulaire** (jauges a, b, c à 0°, 45°, 90°) et une **rosette en delta** (0°, 60°, 120°), on inverse :

$$\text{rectangulaire : } \varepsilon_{xx} = \varepsilon_a \quad \varepsilon_{yy} = \varepsilon_c \quad \gamma_{xy} = 2\varepsilon_b - \varepsilon_a - \varepsilon_c$$

$$\text{delta : } \varepsilon_{xx} = \varepsilon_a \quad \varepsilon_{yy} = \frac{2(\varepsilon_b + \varepsilon_c) - \varepsilon_a}{3} \quad \gamma_{xy} = \frac{2(\varepsilon_b - \varepsilon_c)}{\sqrt{3}}$$

**Ce que cela représente.**

- **Données.** Trois lectures $\varepsilon_a$, $\varepsilon_b$, $\varepsilon_c$, en µm/m, et les trois angles de la rosette.
- **Méthode.** On écrit $\varepsilon(\theta)$ pour les trois angles, puis on résout. À 45°, par exemple, $2\varepsilon_b = \varepsilon_{xx} + \varepsilon_{yy} + \gamma_{xy}$.
- **Résultat.** Avec les lectures 230, 81 et −69 µm/m du poteau, la rosette rectangulaire donne $\gamma_{xy} = 2 \times 81 - 230 + 69 = 1$ µm/m.
- **Interprétation.** Trois mesures pour trois inconnues : une rosette suffit à connaître toute la déformation de la surface. La loi de Hooke en contrainte plane en tire toute la contrainte.

::: demonstration Dépouiller une rosette de trois jauges

**Données.** L'état de déformation $\varepsilon_{xx}$, $\varepsilon_{yy}$, $\gamma_{xy} = 2\,\varepsilon_{xy}$ de la surface ; une jauge de direction $\vec{n} = (\cos\theta, \sin\theta)$.

**On cherche.** La lecture $\varepsilon(\theta)$, puis les trois inconnues à partir des trois lectures.

**Raisonnement.** Démonstration directe : l'allongement dans la direction $\vec{n}$ vaut $\vec{n} \cdot (\boldsymbol{\varepsilon}\,\vec{n})$, comme la contrainte normale d'une facette. On l'écrit pour chaque angle, puis on résout.

:::: calcul Lecture d'une jauge et inversion des deux rosettes
- [3] On développe $\vec{n} \cdot (\boldsymbol{\varepsilon}\,\vec{n})$ :

  $$\varepsilon(\theta) = \varepsilon_{xx}\cos^2\theta + \varepsilon_{yy}\sin^2\theta + \gamma_{xy}\sin\theta\cos\theta$$

- [4] Les formules de l'angle double, $2\cos^2\theta = 1 + \cos 2\theta$, $2\sin^2\theta = 1 - \cos 2\theta$ et $2\sin\theta\cos\theta = \sin 2\theta$, donnent la forme en $2\theta$.
- [3] Rosette rectangulaire : $\varepsilon_a = \varepsilon_{xx}$ à 0° et $\varepsilon_c = \varepsilon_{yy}$ à 90°. À 45° :

  $$2\,\varepsilon_b = \varepsilon_{xx} + \varepsilon_{yy} + \gamma_{xy}$$

- [3] Rosette en delta : $\varepsilon_a = \varepsilon_{xx}$ à 0°. À 60° et 120°, les cosinus au carré valent 1/4, les sinus au carré 3/4 :

  $$4\,\varepsilon_b = \varepsilon_{xx} + 3\,\varepsilon_{yy} + \sqrt{3}\,\gamma_{xy} \qquad 4\,\varepsilon_c = \varepsilon_{xx} + 3\,\varepsilon_{yy} - \sqrt{3}\,\gamma_{xy}$$

- [4] La somme des deux élimine $\gamma_{xy}$ et donne $\varepsilon_{yy}$. Leur différence élimine $\varepsilon_{xx}$ et $\varepsilon_{yy}$, et donne $\gamma_{xy}$.
- [1] Résultat, pour la rosette rectangulaire puis pour la rosette en delta :

  $$\gamma_{xy} = 2\varepsilon_b - \varepsilon_a - \varepsilon_c \qquad \varepsilon_{yy} = \frac{2(\varepsilon_b + \varepsilon_c) - \varepsilon_a}{3} \qquad \gamma_{xy} = \frac{2(\varepsilon_b - \varepsilon_c)}{\sqrt{3}}$$

::::

**Conclusion.** Trois lectures en µm/m donnent les trois déformations de la surface, dans la même unité.

**Source.** [David Roylance, *Experimental Strain Analysis*, MIT (Massachusetts Institute of Technology), p. 4 et 5, pour la rosette rectangulaire](https://web.mit.edu/course/3/3.11/www/modules/expt.pdf) ; [Nam-Ho Kim, *Review of Solid Mechanics*, université de Floride, p. 30 et 31](https://www.mae.ufl.edu/nkim/IntroFEA/Chapter5.pdf) pour l'allongement dans une direction. La rosette en delta suit le même calcul.

:::

![Rosettes de jauges collées sur la face tendue du poteau, vue de face (x vers le haut le long du poteau, z horizontal vers la gauche, angle θ compté de x vers z) : à gauche, rosette rectangulaire, jauges a à 0°, b à 45°, c à 90° ; à droite, rosette en delta, jauges a à 0°, b à 60°, c à 120° ; chaque jauge mesure l'allongement ε(θ) le long de sa grille](img/ela-rosettes.svg)

## Équations d'équilibre et conditions aux limites

Un petit cube de matière est en équilibre sous les contraintes de ses faces et les forces de volume $\vec{f}$ (le poids, en N/mm³). Sur l'axe $\vec{x}$ :

$$\frac{\partial \sigma_{xx}}{\partial x} + \frac{\partial \sigma_{xy}}{\partial y} + \frac{\partial \sigma_{xz}}{\partial z} + f_x = 0$$

On écrit de même les équations sur $\vec{y}$ et $\vec{z}$ ; ensemble, elles s'écrivent $\operatorname{div}\boldsymbol{\sigma} + \vec{f} = \vec{0}$ ([Nam-Ho Kim, *Review of Solid Mechanics*, université de Floride, p. 47 et 48](https://www.mae.ufl.edu/nkim/IntroFEA/Chapter5.pdf)). Sur le bord, deux types de **conditions aux limites** :

- **Déplacement imposé** : $\vec{u} = \vec{u}_d$ sur la partie encastrée ou appuyée (le pied du poteau) ;
- **Effort imposé** : $\boldsymbol{\sigma}\,\vec{n} = \vec{t}_d$ sur le reste ; une surface libre a $\vec{t}_d = \vec{0}$.

**Ce que cela représente.**

- **Données.** Poutre rectangulaire de largeur $b$ et de hauteur $h$, effort tranchant $T_y$ constant, $\sigma_{xx} = -M_{fz}(x)\,y/I_{Gz}$ ; poids négligé.
- **Méthode.** La démonstration ci-dessous résout l'équation sur $\vec{x}$ avec la condition $\sigma_{xy} = 0$ sur les faces libres $y = \pm h/2$.
- **Résultat.** $\sigma_{xy} = T_y\,(h^2/4 - y^2)/(2 I_{Gz})$. Le maximum, au centre, vaut $3\,T_y/(2\,b\,h)$.
- **Interprétation.** C'est la répartition du [cisaillement de flexion](../fil-2-flexion/cisaillement-flexion.md) : l'équilibre local suffit à retrouver la formule de la RDM.

::: demonstration Le cisaillement de flexion tiré de l'équilibre local

**Données.** $\sigma_{xx}(x, y) = -M_{fz}(x)\,y/I_{Gz}$ ; $dM_{fz}/dx = -T_y$ ; $T_y$ constant ; $\sigma_{xz} = 0$, $f_x = 0$ ; faces $y = \pm h/2$ libres ; $I_{Gz} = b\,h^3/12$.

**On cherche.** La fonction $\sigma_{xy}(y)$ qui vérifie l'équilibre local sur $\vec{x}$ et les conditions aux limites.

**Raisonnement.** Démonstration directe : on dérive la fonction $\sigma_{xx}$, on intègre l'équation d'équilibre en $y$, puis la condition de bord fixe la constante.

:::: calcul Cisaillement de flexion tiré de l'équilibre local
- [3] On dérive la fonction $\sigma_{xx}$ par rapport à $x$ ; seul $M_{fz}$ dépend de $x$ :

  $$\frac{\partial \sigma_{xx}}{\partial x} = -\frac{y}{I_{Gz}}\frac{dM_{fz}}{dx} = \frac{T_y\,y}{I_{Gz}}$$

- [4] On a utilisé $dM_{fz}/dx = -T_y$, relation du cours du torseur de cohésion.
- [3] L'équation d'équilibre sur $\vec{x}$, avec $\sigma_{xz} = 0$ et $f_x = 0$, donne :

  $$\frac{\partial \sigma_{xy}}{\partial y} = -\frac{T_y\,y}{I_{Gz}}$$

- [3] On intègre en $y$ ; une primitive de $y$ est $y^2/2$, et $C$ est une constante :

  $$\sigma_{xy} = -\frac{T_y\,y^2}{2\,I_{Gz}} + C$$

- [4] Condition aux limites : la face $y = h/2$ est libre, donc $\sigma_{xy}(h/2) = 0$, d'où $C = T_y\,h^2/(8\,I_{Gz})$.
- [4] En $y = 0$, il reste $T_y\,h^2/(8\,I_{Gz})$. On remplace $I_{Gz}$ par $b\,h^3/12$.
- [1] Résultat :

  $$\sigma_{xy}(y) = \frac{T_y}{2\,I_{Gz}}\left(\frac{h^2}{4} - y^2\right) \qquad \sigma_{xy,\max} = \frac{3\,T_y}{2\,b\,h}$$

::::

**Conclusion.** L'équilibre local impose un cisaillement parabolique, nul sur les faces libres et égal à $3\,T_y/(2\,b\,h)$ au centre, en MPa.

**Source.** [Nam-Ho Kim, *Review of Solid Mechanics*, université de Floride, p. 47 à 50](https://www.mae.ufl.edu/nkim/IntroFEA/Chapter5.pdf) pour l'équation d'équilibre et la condition de bord ; [cisaillement de flexion](../fil-2-flexion/cisaillement-flexion.md) pour la même formule, obtenue par une coupe.

:::

## L'énergie de déformation

Un solide élastique chargé stocke une énergie, comme un ressort. Par unité de volume, c'est la **densité d'énergie de déformation** :

$$w = \frac{1}{2}\left(\sigma_{xx}\varepsilon_{xx} + \sigma_{yy}\varepsilon_{yy} + \sigma_{zz}\varepsilon_{zz} + \sigma_{xy}\gamma_{xy} + \sigma_{yz}\gamma_{yz} + \sigma_{xz}\gamma_{xz}\right)$$

Elle se partage en une part qui change le volume et une part qui change la forme, la **distorsion** :

$$w = \frac{1 - 2\nu}{6E}\left(\operatorname{tr}\boldsymbol{\sigma}\right)^2 + \frac{1 + \nu}{3E}\,\sigma_{\text{éq,VM}}^2$$

**Ce que cela représente.**

- **Données.** Face tendue du poteau, traction simple : $\sigma_{xx} = 48{,}28$ MPa, $\varepsilon_{xx} = \sigma_{xx}/E$, les autres termes nuls.
- **Méthode.** Un seul terme reste :

  $$w = \frac{\sigma_{xx}^2}{2E} = \frac{48{,}28^2}{2 \times 210\,000} \approx 5{,}55 \times 10^{-3} \text{ MPa}$$

- **Résultat.** $w \approx 5{,}55$ kJ/m³ (1 MPa = 1 MJ/m³), dont $w_d = (1 + \nu)\,\sigma_{\text{éq,VM}}^2/(3E) \approx 4{,}81$ kJ/m³ de distorsion.
- **Interprétation.** Le critère de von Mises limite cette part de distorsion. Intégrée sur le volume, $w$ redonne l'énergie du [cours de Castigliano](../fil-4-stabilite-energie/energie-castigliano-menabrea.md).

::: demonstration Le partage de l'énergie entre volume et forme

**Données.** Un point de contraintes principales $\sigma_1$, $\sigma_2$, $\sigma_3$ ; la loi de Hooke en trois dimensions ; $T = \sigma_1 + \sigma_2 + \sigma_3$, la trace.

**On cherche.** L'expression de $w$ avec $T$ et $\sigma_{\text{éq,VM}}$ seulement.

**Raisonnement.** Démonstration directe : dans le repère principal, les cisaillements sont nuls. On remplace les déformations par la loi de Hooke, puis on fait apparaître les deux grandeurs voulues.

:::: calcul Densité d'énergie dans le repère principal
- [3] Avec $P = \sigma_1\sigma_2 + \sigma_2\sigma_3 + \sigma_3\sigma_1$, la loi de Hooke donne :

  $$w = \frac{1}{2}\left(\sigma_1\varepsilon_1 + \sigma_2\varepsilon_2 + \sigma_3\varepsilon_3\right) = \frac{1}{2E}\left(\sigma_1^2 + \sigma_2^2 + \sigma_3^2 - 2\nu P\right)$$

- [4] Le carré de la trace donne la somme des carrés : $\sigma_1^2 + \sigma_2^2 + \sigma_3^2 = T^2 - 2P$.
- [4] Le critère de von Mises s'écrit $\sigma_{\text{éq,VM}}^2 = \sigma_1^2 + \sigma_2^2 + \sigma_3^2 - P = T^2 - 3P$. On en tire $P = (T^2 - \sigma_{\text{éq,VM}}^2)/3$.
- [3] On reporte $P$ dans $w$ :

  $$w = \frac{1}{2E}\left(T^2 - 2(1 + \nu)P\right) = \frac{1}{2E}\left(T^2 - \frac{2(1 + \nu)}{3}\left(T^2 - \sigma_{\text{éq,VM}}^2\right)\right)$$

- [4] Le facteur de $T^2$ dans la parenthèse vaut $1 - 2(1 + \nu)/3 = (1 - 2\nu)/3$.
- [1] Résultat :

  $$w = \frac{1 - 2\nu}{6E}\,T^2 + \frac{1 + \nu}{3E}\,\sigma_{\text{éq,VM}}^2$$

::::

**Conclusion.** Le premier terme dépend seulement de la trace, donc du changement de volume. Le second dépend seulement de $\sigma_{\text{éq,VM}}$, donc du changement de forme. Les deux sont en MPa, soit en MJ/m³.

**Source.** [Nam-Ho Kim, *Review of Solid Mechanics*, université de Floride, p. 55 à 57](https://www.mae.ufl.edu/nkim/IntroFEA/Chapter5.pdf).

:::

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\boldsymbol{\sigma}$, $\sigma_{ij}$ | tenseur des contraintes et ses composantes (MPa) | $\sigma_{xx} = 48{,}3$ MPa sur la face tendue du poteau |
| $\vec{u} = (u, v, w)$ | déplacement d'un point (mm) | flèche du bras, 4,73 mm |
| $\boldsymbol{\varepsilon}$, $\varepsilon_{ij}$ | tenseur des déformations (sans unité, en µm/m) | $\varepsilon_{xx} = 230$ µm/m |
| $\gamma_{ij} = 2\varepsilon_{ij}$ | distorsion, diminution de l'angle droit (rad) | 18,5 µm/m sous la poussée de l'opérateur |
| $E$, $\nu$ | module d'Young (MPa), coefficient de Poisson | 210 000 MPa ; 0,3 (S235) |
| $\lambda$, $\mu = G$ | coefficients de Lamé (MPa) | 121 154 MPa ; 80 769 MPa |
| $[D]$ | matrice de Hooke en notation de Voigt (MPa) | $E/(1 - \nu^2) = 230\,769$ MPa en contrainte plane |
| $\varepsilon_a$, $\varepsilon_b$, $\varepsilon_c$ | lectures des trois jauges d'une rosette (µm/m) | 230 ; 81 ; −69 µm/m |
| $w$ | densité d'énergie de déformation (MPa = MJ/m³) | 5,55 kJ/m³ dans le poteau |
| $\sigma_{\text{éq,VM}}$ | contrainte équivalente de von Mises (MPa) | 48,3 MPa sur la face tendue du poteau |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Cercle de Mohr :<br/>tenseur σ"] --> M["Élasticité<br/>en 3 dimensions"]
    B["Critères de Tresca<br/>et de von Mises"] --> M
    C["Essai de traction :<br/>E, ν"] --> M
    D["Énergie,<br/>Castigliano"] --> M
    M --> E["Éléments finis<br/>de barres"]
    M --> F["Éléments finis plans :<br/>matrice D"]
```

Ce cours rassemble des outils déjà vus :

- le [cercle de Mohr](../fil-3-composees/etat-contrainte-cercle-mohr.md) a introduit le tenseur des contraintes et ses valeurs propres ;
- les [critères de Tresca et de von Mises](../fil-3-composees/criteres-tresca-von-mises.md) donnent la contrainte équivalente que l'on compare à $R_{pe}$ ;
- l'[essai de traction](../fil-1-bases/contrainte-deformation-essai-traction.md) a mesuré $E$ et $\nu$ ;
- le cours d'[énergie et Castigliano](../fil-4-stabilite-energie/energie-castigliano-menabrea.md) intègre déjà $w$ le long des poutres.

La suite l'utilise directement :

- les [éléments finis de barres](elements-finis-barres.md) appliquent la loi de Hooke à une dimension, $\sigma = E\,\varepsilon$ ;
- les [éléments finis plans](elements-finis-plans.md) reprennent la matrice $[D]$ de la contrainte plane et la relation $\varepsilon = \partial u/\partial x$, écrite $\{\varepsilon\} = [B]\{U\}$.

# Exemple travaillé

Le poteau de la potence est le tube carré 150 × 150 × 8 (NF EN 10210, S235) retenu dans le cours des [critères de Tresca et de von Mises](../fil-3-composees/criteres-tresca-von-mises.md). Une rosette rectangulaire est collée à 500 mm du sol, au milieu de la face opposée au bras.

**Sous $F = 4\,905$ N, la rosette lit $\varepsilon_a = 230$, $\varepsilon_b = 81$ et $\varepsilon_c = -69$ µm/m. Retrouver les contraintes et la contrainte de von Mises, puis les comparer à la RDM.**

**Étape 1, les hypothèses.** La face est une surface libre de normale $\vec{y}$ : $\sigma_{yy} = \sigma_{xy} = \sigma_{yz} = 0$. On est en **contrainte plane** dans le plan $(\vec{x}, \vec{z})$ de la face, $\vec{x}$ le long du poteau. Matériau élastique linéaire isotrope, petits déplacements.

**Étape 2, les déformations de la face.** La jauge a est sur $\vec{x}$, la jauge c sur $\vec{z}$ ; la jauge b, à 45°, donne la distorsion :

$$\gamma_{xz} = 2\varepsilon_b - \varepsilon_a - \varepsilon_c = 2 \times 81 - 230 + 69 = 1 \text{ µm/m}$$

**Étape 3, la loi de Hooke en contrainte plane.** On applique la matrice $[D]$ dans le plan de la face, avec $z$ à la place de $y$. Unités : MPa, et déformations en µm/m, d'où le facteur $10^{-6}$.

:::: calcul Contraintes sur la face tendue du poteau
- [3] Facteur de la matrice $[D]$, avec $\nu^2 = 0{,}09$ :

  $$\frac{E}{1 - \nu^2} = \frac{210\,000}{0{,}91} \approx 230\,769 \text{ MPa}$$

- [4] Effet Poisson croisé : $\nu\,\varepsilon_{zz} = 0{,}3 \times (-69) = -20{,}7$ µm/m et $\nu\,\varepsilon_{xx} = 0{,}3 \times 230 = 69$ µm/m.
- [2] Première ligne de $[D]$ :

  $$\sigma_{xx} = \frac{E}{1 - \nu^2}\left(\varepsilon_{xx} + \nu\,\varepsilon_{zz}\right) = 230\,769 \times (230 - 20{,}7) \times 10^{-6} \approx 48{,}30 \text{ MPa}$$

- [2] Deuxième ligne, où les deux termes se compensent exactement :

  $$\sigma_{zz} = \frac{E}{1 - \nu^2}\left(\varepsilon_{zz} + \nu\,\varepsilon_{xx}\right) = 230\,769 \times (-69 + 69) \times 10^{-6} = 0$$

- [4] Troisième ligne : le produit de $E/(1 - \nu^2)$ par $(1 - \nu)/2$ vaut $E/(2(1 + \nu)) = G$, d'où la loi du cisaillement.
- [1] Résultat :

  $$\sigma_{xx} \approx 48{,}30 \text{ MPa} \qquad \sigma_{zz} = 0 \qquad \sigma_{xz} = G\,\gamma_{xz} = 80\,769 \times 1 \times 10^{-6} \approx 0{,}08 \text{ MPa}$$

::::

**Étape 4, la déformation que la rosette ne voit pas.** Perpendiculairement à la face, la contrainte est nulle mais pas la déformation :

$$\varepsilon_{yy} = -\frac{\nu}{1 - \nu}\left(\varepsilon_{xx} + \varepsilon_{zz}\right) = -\frac{0{,}3}{0{,}7} \times 161 = -69 \text{ µm/m}$$

**Étape 5, la contrainte de von Mises.** En contrainte plane, avec la formule du [cours des critères](../fil-3-composees/criteres-tresca-von-mises.md) :

$$\sigma_{\text{éq,VM}} = \sqrt{\sigma_{xx}^2 + \sigma_{zz}^2 - \sigma_{xx}\sigma_{zz} + 3\,\sigma_{xz}^2} \approx 48{,}30 \text{ MPa}$$

**Étape 6, la comparaison avec la RDM.** Le moment $F\,L$ est le même à toute hauteur du poteau. La [flexion composée](../fil-3-composees/flexion-traction-deviee.md) donne, sur la face tendue :

$$\sigma_{\text{RDM}} = -\frac{F}{S} + \frac{F\,L\,v}{I_{Gz}} = -\frac{4\,905}{4\,480} + \frac{4\,905 \times 2\,000 \times 75}{1\,490 \times 10^4} \approx 48{,}28 \text{ MPa}$$

L'écart vaut $(48{,}30 - 48{,}28)/48{,}28 \approx 0{,}03$ %, sous la résolution des jauges (1 µm/m, soit 0,23 MPa). Le poteau travaille à $48{,}3/78{,}3 = 62$ % de $R_{pe} = 235/3$ (choix $s = 3$ des appareils de levage).

![Exemple travaillé, graphe exact de l'allongement ε(θ) lu par une jauge d'angle θ sur la face tendue du poteau (εxx = 230, εzz = −69, γxz = 1 µm/m) : jauge a, θ = 0°, 230 µm/m ; jauge b, θ = 45°, 81 µm/m ; jauge c, θ = 90°, −69 µm/m ; la courbe est une sinusoïde de période 180° centrée sur 80,5 µm/m](img/ela-epsilon-ex.svg)

**Sur le graphe.**

- **Courbe bleue.** $\varepsilon(\theta)$ pour toutes les directions de la face : maximale le long du poteau, minimale à l'horizontale.
- **Trois points.** Les lectures a, b, c tombent sur la courbe : 230, 81 et −69 µm/m.
- **Tirets gris.** La moyenne 80,5 µm/m ; la jauge b, à 45°, la lit presque exactement, car $\gamma_{xz}$ est presque nul.
- **Interprétation.** La face est en traction simple : $\varepsilon_c/\varepsilon_a = -69/230 = -0{,}3 = -\nu$, l'effet Poisson pur.

# Pièges classiques

> **Piège classique** : multiplier toute déformation par $E$. **Copie fautive :** « la jauge c lit −69 µm/m, donc $\sigma_{zz} = 210\,000 \times (-69) \times 10^{-6} = -14{,}5$ MPa ». **Diagnostic :** $\sigma = E\,\varepsilon$ vaut seulement dans l'axe d'une traction simple ; ici la jauge c mesure l'effet Poisson. **Correction :** la loi de Hooke en contrainte plane donne $\sigma_{zz} = 0$.

> **Piège n°2** : confondre $\gamma_{xy}$ et $\varepsilon_{xy}$. **Copie fautive :** « le logiciel affiche $\gamma_{xy} = 300$ µm/m, donc $\sigma_{xy} = 2G \times 300 \times 10^{-6} \approx 48{,}5$ MPa ». **Diagnostic :** le facteur 2 va avec $\varepsilon_{xy}$, moitié de $\gamma_{xy}$. **Correction :** $\sigma_{xy} = G\,\gamma_{xy} \approx 24{,}2$ MPa.

> **Piège n°3** : choisir au hasard entre contrainte plane et déformation plane. **Copie fautive :** « le poteau est long, donc sa face est en déformation plane : $\sigma_{xx} \approx 56{,}7$ MPa ». **Diagnostic :** la face est libre, rien n'empêche l'épaisseur de varier. **Correction :** on prend la contrainte plane, qui donne 48,3 MPa.

> **Piège n°4** : lire la distorsion sur la jauge à 45°. **Copie fautive :** « $\varepsilon_b = 81$ µm/m, donc $\gamma_{xz} = 81$ µm/m et $\sigma_{xz} \approx 6{,}5$ MPa ». **Diagnostic :** la jauge b contient aussi la moyenne des deux autres. **Correction :** $\gamma_{xz} = 2 \times 81 - 230 + 69 = 1$ µm/m, soit 0,08 MPa.

> **Piège n°5** : oublier la température. **Copie fautive :** « la jauge du réservoir lit 460 µm/m, donc la pression vaut 2,0 MPa ». **Diagnostic :** la paroi a chauffé de 10 K et s'est dilatée de 120 µm/m sans contrainte. **Correction :** on retire 120 µm/m à chaque jauge avant la loi de Hooke. On trouve 1,40 MPa.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les deux constantes d'un alliage d'aluminium

**Difficulté : 1/5**

**Énoncé.** Un bras de robot est en alliage d'aluminium : $E = 70\,000$ MPa et $\nu = 0{,}33$. Un essai de traction simple sur une éprouvette de ce bras donne, sur une jauge collée dans l'axe, $\varepsilon_{xx} = 500$ µm/m.

1. Calculer les coefficients de Lamé $\lambda$ et $\mu$.
2. Calculer la contrainte $\sigma_{xx}$ dans l'éprouvette.
3. Calculer les déformations transversales $\varepsilon_{yy}$ et $\varepsilon_{zz}$.

**Solution**

1. **Lamé.** $\lambda \approx 51\,084$ MPa et $\mu = G \approx 26\,316$ MPa.
2. **Contrainte.** En traction simple, $\sigma_{xx} = E\,\varepsilon_{xx} = 70\,000 \times 500 \times 10^{-6} = 35$ MPa.
3. **Effet Poisson.** $\varepsilon_{yy} = \varepsilon_{zz} = -\nu\,\varepsilon_{xx} = -165$ µm/m.

::: demonstration

**Données.** $E = 70\,000$ MPa ; $\nu = 0{,}33$ ; traction simple suivant $\vec{x}$ ; $\varepsilon_{xx} = 500 \times 10^{-6}$.

**On cherche.** $\lambda$, $\mu$, $\sigma_{xx}$, $\varepsilon_{yy}$ et $\varepsilon_{zz}$.

**Raisonnement.** Démonstration directe : on applique les formules de Lamé, puis la loi de Hooke en trois dimensions avec une seule contrainte non nulle.

:::: calcul Constantes et traction simple de l'aluminium
- [3] Coefficients de Lamé :

  $$\lambda = \frac{E\,\nu}{(1 + \nu)(1 - 2\nu)} \qquad \mu = G = \frac{E}{2(1 + \nu)}$$

- [3] En traction simple, seule $\sigma_{xx}$ est non nulle. La composante $xx$ de la loi de Hooke se réduit à $\varepsilon_{xx} = \sigma_{xx}/E$, donc $\sigma_{xx} = E\,\varepsilon_{xx}$.
- [4] Les composantes $yy$ et $zz$ donnent $\varepsilon_{yy} = \varepsilon_{zz} = -\nu\,\sigma_{xx}/E = -\nu\,\varepsilon_{xx}$.
- [2] Lamé : $\lambda = 70\,000 \times 0{,}33/(1{,}33 \times 0{,}34) \approx 51\,084$ MPa et $\mu = 70\,000/(2 \times 1{,}33) \approx 26\,316$ MPa.
- [2] Contrainte : $\sigma_{xx} = 70\,000 \times 500 \times 10^{-6} = 35$ MPa.
- [1] Résultat :

  $$\sigma_{xx} = 35 \text{ MPa} \qquad \varepsilon_{yy} = \varepsilon_{zz} = -0{,}33 \times 500 = -165 \text{ µm/m}$$

::::

**Conclusion.** L'aluminium a $\lambda \approx 51\,084$ MPa et $\mu \approx 26\,316$ MPa. La jauge lit 500 µm/m pour 35 MPa, trois fois moins que l'acier au même allongement. La section se contracte de 165 µm/m.

:::

```python run
YOUNG = 70000.0           # MPa, aluminium alloy
POISSON = 0.33
STRAIN_XX = 500e-6        # axial gauge reading
MICRO = 1e6               # strain to µm/m


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


lame = YOUNG * POISSON / ((1 + POISSON) * (1 - 2 * POISSON))
shear = YOUNG / (2 * (1 + POISSON))
stress = YOUNG * STRAIN_XX
transverse = -POISSON * STRAIN_XX
print(f"lambda = {fr(lame, 0)} MPa, mu = {fr(shear, 0)} MPa")
print(f"sigma xx = {fr(stress, 0)} MPa")
print(f"eps yy = eps zz = {fr(transverse * MICRO, 0)} µm/m")
```

![Exercice 1 : graphes exacts de la contrainte de traction σxx (MPa) en fonction de l'allongement εxx (µm/m), de 0 à 600 µm/m : acier, pente E = 210 000 MPa (gris) ; aluminium, pente E = 70 000 MPa (bleu) ; point de mesure (500 µm/m ; 35 MPa) sur la droite de l'aluminium, à comparer à 105 MPa pour l'acier ; contraction transversale −165 µm/m](img/ela-alu-constantes.svg)

**Sur le graphe.**

- **Droite bleue.** L'aluminium : 35 MPa pour 500 µm/m.
- **Droite grise.** L'acier, trois fois plus raide : 105 MPa pour le même allongement.
- **Point.** La lecture de la jauge, sur la droite de l'aluminium.
- **Interprétation.** Une jauge mesure un allongement : la contrainte qu'on en tire dépend du matériau, par $E$ et $\nu$.

## Exercice 2 — La cale d'acier dans une matrice rigide

**Difficulté : 2/5**

**Énoncé.** Pour caler la platine du poteau, on essaie à la presse d'atelier une cale d'acier S235 de 40 × 40 mm et de hauteur 20 mm, sous $\sigma_{zz} = -100$ MPa. On compare deux montages : la cale **libre** sur ses côtés, puis la cale enfoncée dans une **matrice rigide** qui empêche $\varepsilon_{xx}$ et $\varepsilon_{yy}$.

1. Calculer $\varepsilon_{zz}$ et le raccourcissement de la cale libre.
2. Dans la matrice, écrire la loi de Hooke avec $\lambda$ et $\mu$ ; trouver $\varepsilon_{zz}$, la pression latérale et le raccourcissement.
3. Comparer les contraintes de von Mises des deux montages.

**Solution**

1. **Cale libre.** Traction simple : $\varepsilon_{zz} = -100/210\,000 \approx -476{,}2$ µm/m ; raccourcissement 9,52 µm.
2. **Cale en matrice.** $\varepsilon_{zz} = \sigma_{zz}/(\lambda + 2\mu) \approx -353{,}7$ µm/m ; $\sigma_{xx} = \sigma_{yy} \approx -42{,}9$ MPa ; raccourcissement 7,07 µm.
3. **Von Mises.** 100 MPa pour la cale libre, $|\sigma_{zz} - \sigma_{xx}| \approx 57{,}1$ MPa en matrice.

::: demonstration

**Données.** $\sigma_{zz} = -100$ MPa ; hauteur $h = 20$ mm ; $E = 210\,000$ MPa, $\nu = 0{,}3$ ; $\lambda \approx 121\,154$ MPa, $\mu \approx 80\,769$ MPa ; en matrice, $\varepsilon_{xx} = \varepsilon_{yy} = 0$.

**On cherche.** $\varepsilon_{zz}$, $\Delta h$ et $\sigma_{xx}$ dans les deux montages, puis $\sigma_{\text{éq,VM}}$.

**Raisonnement.** Démonstration directe : on écrit la loi de Hooke $\boldsymbol{\sigma} = \lambda\operatorname{tr}(\boldsymbol{\varepsilon})\boldsymbol{I} + 2\mu\boldsymbol{\varepsilon}$ composante par composante, avec les déformations empêchées, et on résout.

:::: calcul Cale libre puis cale dans la matrice
- [3] Cale libre : seule $\sigma_{zz}$ est non nulle.

  $$\varepsilon_{zz} = \frac{\sigma_{zz}}{E} \qquad \Delta h = \varepsilon_{zz}\,h$$

- [3] En matrice, $\varepsilon_{xx} = \varepsilon_{yy} = 0$, donc $\operatorname{tr}(\boldsymbol{\varepsilon}) = \varepsilon_{zz}$. La composante $zz$ de la loi de Hooke s'écrit :

  $$\sigma_{zz} = \lambda\,\varepsilon_{zz} + 2\mu\,\varepsilon_{zz} = (\lambda + 2\mu)\,\varepsilon_{zz}$$

- [3] On isole $\varepsilon_{zz}$, puis la composante $xx$ donne la contrainte latérale :

  $$\varepsilon_{zz} = \frac{\sigma_{zz}}{\lambda + 2\mu} \qquad \sigma_{xx} = \sigma_{yy} = \lambda\,\varepsilon_{zz} = \frac{\lambda}{\lambda + 2\mu}\,\sigma_{zz}$$

- [4] Dans la matrice, deux contraintes principales sont égales. Le premier écart de la formule de von Mises est nul, les deux autres sont opposés :

  $$\sigma_{\text{éq,VM}} = \sqrt{\frac{(\sigma_{zz} - \sigma_{xx})^2 + (\sigma_{xx} - \sigma_{zz})^2}{2}} = |\sigma_{zz} - \sigma_{xx}|$$

- [2] Cale libre : $\varepsilon_{zz} = -100/210\,000 \approx -476{,}2$ µm/m et $\Delta h \approx -9{,}52$ µm.
- [2] En matrice : $\lambda + 2\mu = 121\,154 + 2 \times 80\,769 \approx 282\,692$ MPa, donc $\varepsilon_{zz} = -100/282\,692 \approx -353{,}7$ µm/m et $\Delta h \approx -7{,}07$ µm.
- [2] Pression latérale : $\sigma_{xx} = 121\,154 \times (-353{,}7) \times 10^{-6} \approx -42{,}9$ MPa. Contrôle : $\lambda/(\lambda + 2\mu) = \nu/(1 - \nu) \approx 0{,}429$.
- [1] Résultat, pour la cale en matrice :

  $$\sigma_{\text{éq,VM}} = |-100 + 42{,}9| \approx 57{,}1 \text{ MPa}$$

::::

**Conclusion.** Libre, la cale raccourcit de 9,52 µm ($\sigma_{\text{éq,VM}} = 100$ MPa) ; en matrice, de 7,07 µm seulement, avec une pression latérale de 42,9 MPa et $\sigma_{\text{éq,VM}} \approx 57{,}1$ MPa.

:::

```python run
YOUNG = 210000.0     # MPa, S235
POISSON = 0.3
SIGMA_ZZ = -100.0    # MPa, imposed compression
HEIGHT = 20.0        # mm, shim height
MICRO = 1e6          # strain to µm/m
UM_PER_MM = 1000.0   # µm in one mm


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


lame = YOUNG * POISSON / ((1 + POISSON) * (1 - 2 * POISSON))
shear = YOUNG / (2 * (1 + POISSON))
constrained = lame + 2 * shear     # modulus with blocked sides
eps_free = SIGMA_ZZ / YOUNG
eps_die = SIGMA_ZZ / constrained
sigma_side = lame * eps_die        # sigma_xx = sigma_yy in the die

print(f"lambda = {fr(lame, 0)} MPa, mu = {fr(shear, 0)} MPa")
print(f"lambda + 2 mu = {fr(constrained, 0)} MPa")
cases = [("cale libre", eps_free, 0.0), ("matrice", eps_die, sigma_side)]
for name, strain, side in cases:
    shortening = strain * HEIGHT * UM_PER_MM
    von_mises = abs(SIGMA_ZZ - side)
    print(f"{name} : eps zz = {fr(strain * MICRO)} µm/m, "
          f"dh = {fr(shortening, 2)} µm")
    print(f"  pression latérale = {fr(side)} MPa, "
          f"von Mises = {fr(von_mises)} MPa")
```

![Exercice 2, graphes exacts de la compression −σzz (MPa) en fonction du raccourcissement −εzz (µm/m) d'une cale d'acier : cale libre sur ses côtés, pente E = 210 000 MPa, 476,2 µm/m sous 100 MPa ; cale dans une matrice rigide, pente λ + 2μ = 282 692 MPa, 353,7 µm/m sous 100 MPa, avec une pression latérale σxx = σyy = −42,9 MPa](img/ela-ex1.svg)

**Sur le graphe.**

- **Droite bleue.** La cale libre suit le module d'Young : 476,2 µm/m sous 100 MPa.
- **Droite rouge.** En matrice, la pente devient $\lambda + 2\mu$, 35 % plus raide : 353,7 µm/m seulement.
- **Interprétation.** Empêcher l'effet Poisson raidit la cale et la soulage en von Mises : la pression latérale de 42,9 MPa rapproche les trois contraintes principales.

## Exercice 3 — L'énergie stockée dans le bras de la potence

**Difficulté : 3/5**

**Énoncé.** Le bras est un IPE 180 de $L = 2$ m encastré dans le poteau, chargé de $F = 4\,905$ N au bout ($I_{Gz} = 1\,317$ cm⁴). On repère un point par $x$, depuis l'encastrement. On néglige l'énergie due à l'effort tranchant (2,3 % de la flexion d'après le cours de Castigliano).

1. Montrer qu'en intégrant $w = \sigma_{xx}^2/(2E)$ sur une section, on obtient $dU/dx = M_{fz}(x)^2/(2\,E\,I_{Gz})$.
2. Calculer l'énergie $U$ stockée dans le bras.
3. En déduire la flèche du bout par le théorème de Clapeyron, $U = F f/2$, et la comparer à celle du [cours de déformée](../fil-2-flexion/deformee-fleche.md).

**Solution**

1. **Par section.** L'intégrale de $y^2$ sur la section est $I_{Gz}$, d'où la formule. On trouve 17,4 N·mm/mm à l'encastrement.
2. **Énergie.** $U = F^2 L^3/(6\,E\,I_{Gz}) \approx 11\,599$ N·mm, soit 11,6 J.
3. **Flèche.** $f = 2U/F \approx 4{,}73$ mm, la valeur du cours de déformée : écart nul.

::: demonstration

**Données.** $F = 4\,905$ N ; $L = 2\,000$ mm ; $E = 210\,000$ MPa ; $I_{Gz} = 1\,317 \times 10^4$ mm⁴ ; $M_{fz}(x) = -F(L - x)$ ; $\sigma_{xx} = -M_{fz}\,y/I_{Gz}$.

**On cherche.** La fonction $dU/dx$, l'énergie $U$ et la flèche $f$.

**Raisonnement.** Démonstration directe : on intègre la densité $w$ sur la section, puis la fonction obtenue le long du bras ; le théorème de Clapeyron donne la flèche.

:::: calcul Énergie de flexion du bras et flèche
- [3] Densité en un point de la section, en traction simple :

  $$w = \frac{\sigma_{xx}^2}{2E} = \frac{M_{fz}(x)^2\,y^2}{2\,E\,I_{Gz}^2}$$

- [3] On intègre sur la section. Seul $y^2$ varie, et $\int_S y^2\,dS = I_{Gz}$ par définition du moment quadratique :

  $$\frac{dU}{dx} = \int_S w\,dS = \frac{M_{fz}(x)^2}{2\,E\,I_{Gz}}$$

- [3] On intègre la fonction le long du bras ; une primitive de $(L - x)^2$ est $-(L - x)^3/3$ :

  $$U = \frac{F^2}{2\,E\,I_{Gz}}\int_0^L (L - x)^2\,dx = \frac{F^2 L^3}{6\,E\,I_{Gz}}$$

- [4] Clapeyron : $U = F f/2$. On multiplie par 2 et on divise par $F$, non nul : $f = 2U/F$.
- [2] À l'encastrement, $M_{fz}(0) = -4\,905 \times 2\,000 = -9{,}81 \times 10^6$ N·mm, donc :

  $$\frac{dU}{dx}(0) = \frac{(9{,}81 \times 10^6)^2}{2 \times 210\,000 \times 1\,317 \times 10^4} \approx 17{,}4 \text{ N·mm/mm}$$

- [2] Énergie :

  $$U = \frac{4\,905^2 \times 2\,000^3}{6 \times 210\,000 \times 1\,317 \times 10^4} \approx 11\,599 \text{ N·mm} \approx 11{,}6 \text{ J}$$

- [1] Résultat :

  $$f = \frac{2U}{F} = \frac{F L^3}{3\,E\,I_{Gz}} \approx 4{,}73 \text{ mm}$$

::::

**Conclusion.** Le bras stocke $U \approx 11{,}6$ J ; la flèche du bout vaut $f \approx 4{,}73$ mm, exactement la formule $F L^3/(3\,E\,I_{Gz})$ du cours de déformée.

:::

```python run
FORCE = 4905.0       # N
LENGTH = 2000.0      # mm
YOUNG = 210000.0     # MPa
INERTIA = 1317e4     # mm^4, IPE 180
SLICES = 2000        # slices for the numerical integral
N_MM_PER_J = 1000.0  # N·mm in one joule


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


def energy_per_length(x):
    """dU/dx = Mfz(x)^2 / (2 E I), in N·mm/mm."""
    moment = -FORCE * (LENGTH - x)
    return moment ** 2 / (2 * YOUNG * INERTIA)


# midpoint rule along the arm
step = LENGTH / SLICES
energy = step * sum(energy_per_length((i + 0.5) * step)
                    for i in range(SLICES))
exact = FORCE ** 2 * LENGTH ** 3 / (6 * YOUNG * INERTIA)
deflection = 2 * energy / FORCE        # Clapeyron: U = F f / 2
beam_formula = FORCE * LENGTH ** 3 / (3 * YOUNG * INERTIA)
print(f"dU/dx à l'encastrement = {fr(energy_per_length(0))} N·mm/mm")
print(f"U numérique = {fr(energy, 0)} N·mm")
print(f"U exacte = {fr(exact, 0)} N·mm = {fr(exact / N_MM_PER_J)} J")
print(f"flèche f = 2U/F = {fr(deflection, 2)} mm")
print(f"formule de la console : {fr(beam_formula, 2)} mm")
```

![Exercice 3, graphe exact de l'énergie de déformation par unité de longueur du bras IPE 180, dU/dx = Mfz(x)²/(2 E IGz), en N·mm/mm, de l'encastrement (x = 0) au bout (x = 2 000 mm) : 17,4 N·mm/mm à l'encastrement, 0 au bout ; l'aire sous la courbe est U = 11 599 N·mm, soit 11,6 J ; flèche 2U/F = 4,73 mm](img/ela-ex2.svg)

**Sur le graphe.**

- **Courbe bleue.** Une parabole : $dU/dx$ suit le carré du moment, de 17,4 N·mm/mm à l'encastrement à 0 au bout.
- **Aire bleue.** Elle vaut $U \approx 11\,599$ N·mm : les 7/8 sont stockés dans la première moitié du bras.
- **Interprétation.** L'énergie se concentre là où le moment est grand. Les éléments finis cherchent le déplacement qui rend minimale cette énergie, diminuée du travail des charges.

## Exercice 4 — La rosette rectangulaire du bâti de presse

**Difficulté : 3/5**

**Énoncé.** Une rosette rectangulaire est collée sur la surface libre d'un bâti de presse en acier ($E = 210\,000$ MPa, $\nu = 0{,}3$). Presse fermée, elle donne $\varepsilon_a = 400$ µm/m à 0°, $\varepsilon_b = 300$ µm/m à 45° et $\varepsilon_c = -100$ µm/m à 90°. La résistance pratique de l'acier est $R_{pe} = 157$ MPa.

1. Calculer $\varepsilon_{xx}$, $\varepsilon_{yy}$ et $\gamma_{xy}$.
2. Calculer $\sigma_{xx}$, $\sigma_{yy}$ et $\sigma_{xy}$ en contrainte plane.
3. Calculer les contraintes principales et la contrainte de von Mises. Le bâti résiste-t-il ?

**Solution**

1. **Déformations.** $\varepsilon_{xx} = 400$ µm/m, $\varepsilon_{yy} = -100$ µm/m, $\gamma_{xy} = 2 \times 300 - 400 + 100 = 300$ µm/m.
2. **Contraintes.** $\sigma_{xx} \approx 85{,}4$ MPa, $\sigma_{yy} \approx 4{,}6$ MPa, $\sigma_{xy} \approx 24{,}2$ MPa.
3. **Principales.** Centre 45,0 MPa, rayon 47,1 MPa : $\sigma_1 \approx 92{,}1$ MPa, $\sigma_2 \approx -2{,}1$ MPa ; $\sigma_{\text{éq,VM}} \approx 93{,}2$ MPa $\leq 157$ MPa : le bâti résiste.

::: demonstration

**Données.** $\varepsilon_a = 400$, $\varepsilon_b = 300$, $\varepsilon_c = -100$ µm/m ; rosette à 0°, 45°, 90° ; $E = 210\,000$ MPa ; $\nu = 0{,}3$ ; $R_{pe} = 157$ MPa.

**On cherche.** Les déformations, les contraintes en contrainte plane, les contraintes principales et $\sigma_{\text{éq,VM}}$.

**Raisonnement.** Démonstration directe : on inverse la rosette rectangulaire, on applique la matrice de Hooke en contrainte plane, puis le cercle de Mohr et le critère de von Mises.

:::: calcul Dépouillement de la rosette du bâti
- [3] Rosette rectangulaire : $\varepsilon_{xx} = \varepsilon_a$, $\varepsilon_{yy} = \varepsilon_c$ et $\gamma_{xy} = 2\varepsilon_b - \varepsilon_a - \varepsilon_c$.
- [3] La surface est libre : contrainte plane.

  $$\sigma_{xx} = \frac{E}{1 - \nu^2}\left(\varepsilon_{xx} + \nu\,\varepsilon_{yy}\right) \qquad \sigma_{yy} = \frac{E}{1 - \nu^2}\left(\varepsilon_{yy} + \nu\,\varepsilon_{xx}\right) \qquad \sigma_{xy} = G\,\gamma_{xy}$$

- [3] Cercle de Mohr, de centre $\sigma_m = (\sigma_{xx} + \sigma_{yy})/2$ et de rayon $R$ :

  $$R = \sqrt{\left(\frac{\sigma_{xx} - \sigma_{yy}}{2}\right)^2 + \sigma_{xy}^2} \qquad \sigma_1 = \sigma_m + R \qquad \sigma_2 = \sigma_m - R$$

- [4] La troisième contrainte principale, normale à la surface libre, est nulle. Von Mises s'écrit donc :

  $$\sigma_{\text{éq,VM}} = \sqrt{\sigma_1^2 - \sigma_1\,\sigma_2 + \sigma_2^2}$$

- [2] Distorsion : $\gamma_{xy} = 600 - 400 + 100 = 300$ µm/m. Modules : $E/(1 - \nu^2) \approx 230\,769$ MPa et $G \approx 80\,769$ MPa.
- [2] Contraintes normales : $\sigma_{xx} = 230\,769 \times (400 - 30) \times 10^{-6} \approx 85{,}4$ MPa et $\sigma_{yy} = 230\,769 \times (-100 + 120) \times 10^{-6} \approx 4{,}6$ MPa.
- [2] Cisaillement : $\sigma_{xy} = 80\,769 \times 300 \times 10^{-6} \approx 24{,}2$ MPa.
- [2] Cercle : $\sigma_m = 45{,}0$ MPa et $R = \sqrt{40{,}4^2 + 24{,}2^2} \approx 47{,}1$ MPa, donc $\sigma_1 \approx 92{,}1$ MPa et $\sigma_2 \approx -2{,}1$ MPa.
- [1] Résultat :

  $$\sigma_{\text{éq,VM}} = \sqrt{92{,}1^2 + 92{,}1 \times 2{,}1 + 2{,}1^2} \approx 93{,}2 \text{ MPa} \leq R_{pe} = 157 \text{ MPa}$$

::::

**Conclusion.** Les trois lectures donnent $\sigma_{xx} \approx 85{,}4$ MPa, $\sigma_{yy} \approx 4{,}6$ MPa et $\sigma_{xy} \approx 24{,}2$ MPa. La contrainte de von Mises vaut 93,2 MPa, sous les 157 MPa admis. Le bâti résiste, avec une marge de 1,7.

:::

```python run
import math

YOUNG = 210000.0          # MPa
POISSON = 0.3
GAUGES = (400e-6, 300e-6, -100e-6)   # rosette at 0, 45, 90 degrees
ALLOWED = 157.0           # MPa
MICRO = 1e6               # strain to µm/m


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


eps_a, eps_b, eps_c = GAUGES
plane = YOUNG / (1 - POISSON ** 2)
shear_modulus = YOUNG / (2 * (1 + POISSON))
gamma = 2 * eps_b - eps_a - eps_c
sigma_xx = plane * (eps_a + POISSON * eps_c)
sigma_yy = plane * (eps_c + POISSON * eps_a)
sigma_xy = shear_modulus * gamma
centre = (sigma_xx + sigma_yy) / 2
radius = math.hypot((sigma_xx - sigma_yy) / 2, sigma_xy)
s1, s2 = centre + radius, centre - radius
von_mises = math.sqrt(s1 ** 2 - s1 * s2 + s2 ** 2)
print(f"gamma xy = {fr(gamma * MICRO, 0)} µm/m")
print(f"sigma xx = {fr(sigma_xx)}, sigma yy = {fr(sigma_yy)}, "
      f"sigma xy = {fr(sigma_xy)} MPa")
print(f"centre = {fr(centre)}, rayon = {fr(radius)} MPa")
print(f"sigma 1 = {fr(s1)}, sigma 2 = {fr(s2)} MPa")
print(f"von Mises = {fr(von_mises)} MPa pour {fr(ALLOWED, 0)} MPa, "
      f"marge = {fr(ALLOWED / von_mises)}")
```

![Exercice 4 : cercle de Mohr exact des contraintes du bâti, σ (MPa) vers la droite et τ (MPa) vers le haut, même échelle : point X (85,4 ; 24,2) de la facette de normale x, point Y (4,6 ; −24,2) de la facette de normale y ; centre 45,0 MPa, rayon 47,1 MPa ; contraintes principales σ1 = 92,1 MPa et σ2 = −2,1 MPa ; von Mises 93,2 MPa](img/ela-rosette-bati.svg)

**Sur le graphe.**

- **Points X et Y.** Les facettes de normales $\vec{x}$ et $\vec{y}$, aux deux bouts d'un diamètre.
- **Cercle.** Centre 45,0 MPa, rayon 47,1 MPa.
- **Axe σ.** Le cercle coupe l'axe en $\sigma_1 = 92{,}1$ MPa et $\sigma_2 = -2{,}1$ MPa.
- **Interprétation.** La jauge b a révélé un cisaillement de 24,2 MPa, qui fait monter la contrainte principale de 85,4 à 92,1 MPa. Sans elle, on sous-estimerait le maximum.

## Exercice 5 — La semelle de glissière : contrainte plane ou déformation plane ?

**Difficulté : 4/5**

**Énoncé.** Une semelle de glissière en acier ($E = 210\,000$ MPa, $\nu = 0{,}3$) est comprimée par le chariot. Dans sa section, au point le plus chargé, le calcul donne $\sigma_{xx} = -120$ MPa et $\sigma_{yy} = -40$ MPa, sans cisaillement. Selon le montage, deux modèles sont possibles :

- **semelle longue**, bloquée à ses deux bouts suivant $\vec{z}$ : déformation plane, $\varepsilon_{zz} = 0$ ;
- **semelle mince**, libre sur ses faces suivant $\vec{z}$ : contrainte plane, $\sigma_{zz} = 0$.

1. En déformation plane, calculer $\sigma_{zz}$, puis $\varepsilon_{xx}$ et $\varepsilon_{yy}$.
2. En contrainte plane, calculer $\varepsilon_{xx}$, $\varepsilon_{yy}$ et $\varepsilon_{zz}$.
3. Calculer la contrainte de von Mises dans chaque cas. Quel modèle est le plus sévère, et pourquoi ?

**Solution**

1. **Déformation plane.** $\sigma_{zz} = \nu\,(\sigma_{xx} + \sigma_{yy}) = -48$ MPa ; $\varepsilon_{xx} \approx -445{,}7$ µm/m et $\varepsilon_{yy} \approx 49{,}5$ µm/m.
2. **Contrainte plane.** $\varepsilon_{xx} \approx -514{,}3$ µm/m, $\varepsilon_{yy} \approx -19{,}0$ µm/m, $\varepsilon_{zz} \approx 228{,}6$ µm/m.
3. **Von Mises.** 76,3 MPa en déformation plane, 105,8 MPa en contrainte plane. La semelle mince est la plus chargée. Sans $\sigma_{zz}$ l'état de contrainte est plus éloigné d'une compression uniforme.

::: demonstration

**Données.** $\sigma_{xx} = -120$ MPa ; $\sigma_{yy} = -40$ MPa ; cisaillements nuls ; $E = 210\,000$ MPa ; $\nu = 0{,}3$.

**On cherche.** $\sigma_{zz}$ et les déformations dans chaque modèle, puis les deux contraintes de von Mises.

**Raisonnement.** Démonstration directe : on écrit la loi de Hooke en trois dimensions, composante par composante ; l'hypothèse du modèle fixe $\sigma_{zz}$ ou $\varepsilon_{zz}$, puis on applique von Mises aux trois contraintes principales.

:::: calcul Deux modèles plans pour la même semelle
- [3] Loi de Hooke suivant $\vec{z}$, sans cisaillement :

  $$\varepsilon_{zz} = \frac{1}{E}\left(\sigma_{zz} - \nu\,(\sigma_{xx} + \sigma_{yy})\right)$$

- [4] Déformation plane : $\varepsilon_{zz} = 0$ impose $\sigma_{zz} = \nu\,(\sigma_{xx} + \sigma_{yy})$. Contrainte plane : $\sigma_{zz} = 0$ impose $\varepsilon_{zz} = -\nu\,(\sigma_{xx} + \sigma_{yy})/E$.
- [3] Dans les deux modèles, avec la valeur de $\sigma_{zz}$ trouvée :

  $$\varepsilon_{xx} = \frac{\sigma_{xx} - \nu\,(\sigma_{yy} + \sigma_{zz})}{E} \qquad \varepsilon_{yy} = \frac{\sigma_{yy} - \nu\,(\sigma_{xx} + \sigma_{zz})}{E}$$

- [3] Sans cisaillement, les trois contraintes normales sont principales :

  $$\sigma_{\text{éq,VM}} = \sqrt{\frac{(\sigma_{xx} - \sigma_{yy})^2 + (\sigma_{yy} - \sigma_{zz})^2 + (\sigma_{zz} - \sigma_{xx})^2}{2}}$$

- [2] Déformation plane : $\sigma_{zz} = 0{,}3 \times (-160) = -48$ MPa, puis $\varepsilon_{xx} = (-120 + 0{,}3 \times 88)/210\,000 \approx -445{,}7$ µm/m et $\varepsilon_{yy} = (-40 + 0{,}3 \times 168)/210\,000 \approx 49{,}5$ µm/m.
- [2] Contrainte plane : $\varepsilon_{xx} = (-120 + 12)/210\,000 \approx -514{,}3$ µm/m, $\varepsilon_{yy} = (-40 + 36)/210\,000 \approx -19{,}0$ µm/m et $\varepsilon_{zz} = 48/210\,000 \approx 228{,}6$ µm/m.
- [2] Von Mises : $\sqrt{(80^2 + 8^2 + 72^2)/2} = \sqrt{5\,824}$ en déformation plane, $\sqrt{(80^2 + 40^2 + 120^2)/2} = \sqrt{11\,200}$ en contrainte plane.
- [1] Résultat :

  $$\sigma_{\text{éq,VM}}^{\text{déf. plane}} \approx 76{,}3 \text{ MPa} \qquad \sigma_{\text{éq,VM}}^{\text{contr. plane}} \approx 105{,}8 \text{ MPa}$$

::::

**Conclusion.** Bloquer la semelle en $z$ y fait naître $\sigma_{zz} = -48$ MPa, et la contrainte de von Mises tombe de 105,8 à 76,3 MPa.

Le modèle en contrainte plane est le plus sévère, environ 39 % au-dessus. On le garde si l'on ne sait pas comment la semelle est bloquée.

:::

```python run
import math

YOUNG = 210000.0          # MPa
POISSON = 0.3
SIGMA_XX, SIGMA_YY = -120.0, -40.0   # MPa, no shear
MICRO = 1e6               # strain to µm/m


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


def strains(sxx, syy, szz):
    """Hooke's law in three dimensions, principal axes."""
    exx = (sxx - POISSON * (syy + szz)) / YOUNG
    eyy = (syy - POISSON * (sxx + szz)) / YOUNG
    ezz = (szz - POISSON * (sxx + syy)) / YOUNG
    return exx * MICRO, eyy * MICRO, ezz * MICRO


def von_mises(a, b, c):
    return math.sqrt(((a - b) ** 2 + (b - c) ** 2 + (c - a) ** 2) / 2)


models = {
    "déformation plane": POISSON * (SIGMA_XX + SIGMA_YY),
    "contrainte plane": 0.0,
}
for name, sigma_zz in models.items():
    exx, eyy, ezz = strains(SIGMA_XX, SIGMA_YY, sigma_zz)
    vm = von_mises(SIGMA_XX, SIGMA_YY, sigma_zz)
    print(f"{name} : sigma zz = {fr(sigma_zz)} MPa, von Mises = {fr(vm)} MPa")
    print(f"  eps xx = {fr(exx)}, eps yy = {fr(eyy)}, eps zz = {fr(ezz)} µm/m")
```

![Exercice 5 : cercles de Mohr exacts des trois contraintes principales de la semelle, σ (MPa) vers la droite et τ (MPa) vers le haut, même échelle. En bleu, déformation plane : contraintes principales −120, −48 et −40 MPa, grand cercle de rayon 40 MPa, von Mises 76,3 MPa. En rouge, tirets, contrainte plane : −120, −40 et 0 MPa, grand cercle de rayon 60 MPa, von Mises 105,8 MPa](img/ela-semelle-mohr.svg)

**Sur le graphe.**

- **Cercles bleus.** Déformation plane : les trois contraintes principales sont comprises entre −120 et −40 MPa.
- **Cercles rouges.** Contrainte plane : la troisième contrainte, nulle, élargit le grand cercle jusqu'à 0.
- **Rayons.** 40 MPa contre 60 MPa : le cisaillement maximal croît de moitié.
- **Interprétation.** Une contrainte de compression supplémentaire peut soulager la matière. Von Mises dépend seulement des différences entre les contraintes principales.

## Exercice 6 — La rosette du poteau quand l'opérateur pousse

**Difficulté : 4/5**

**Énoncé.** On remplace la rosette de l'exemple par une **rosette en delta** (jauges a, b, c à 0°, 60°, 120° de $\vec{x}$, vers $\vec{z}$), au même endroit. La rosette lit $\varepsilon_a = 230$, $\varepsilon_b = 14$ et $\varepsilon_c = -2$ µm/m.

L'opérateur pousse la charge avec $H = 0{,}05\,F \approx 245$ N, horizontalement, vers l'arrière de la figure. C'est la direction $-\vec{z}$ dans le repère du poteau. Le [cours de flexion déviée](../fil-3-composees/flexion-traction-deviee.md) la note $+\vec{z}$, car il utilise le repère du bras.

![Exercice 6, montage à l'échelle : potence d'atelier vue de côté, poteau tube 150 × 150 × 8 de 3 m encastré au sol, bras IPE 180 de 2 m ; au bout, F = 4 905 N vers le bas et la poussée de l'opérateur H = 245 N (vers l'arrière, −z du poteau, soit +z du bras) ; rosette en delta collée à 500 mm du sol sur la face tendue, opposée au bras ; en encart, la face vue depuis −y, z vers la gauche : jauge a à 0° (axe x du poteau), b à 60°, c à 120°, θ compté de x vers z](img/ela-montage.svg)

1. Trouver $\varepsilon_{xx}$, $\varepsilon_{zz}$ et $\gamma_{xz}$ en résolvant le système des trois jauges.
2. En déduire $\sigma_{xx}$, $\sigma_{zz}$, $\sigma_{xz}$, puis les contraintes principales et la contrainte de von Mises.
3. Comparer à la RDM : flexion composée, plus la torsion du tube par le moment $|M_t| = H\,L$.

**Rappel.** Formule de Bredt, admise ici, pour un tube mince fermé : $\tau = |M_t|/(2\,\Omega\,e)$. L'aire $\Omega = (150 - 8)^2$ mm² est celle qu'entoure la ligne moyenne de la paroi.

**Solution**

1. **Déformations.** $\varepsilon_{xx} = 230$ µm/m, $\varepsilon_{zz} \approx -68{,}7$ µm/m, $\gamma_{xz} \approx 18{,}5$ µm/m.
2. **Contraintes.** $\sigma_{xx} \approx 48{,}32$ MPa, $\sigma_{zz} \approx 0{,}08$ MPa, $\sigma_{xz} \approx 1{,}49$ MPa ; $\sigma_1 \approx 48{,}37$ MPa à 1,8° de $\vec{x}$ ; $\sigma_{\text{éq,VM}} \approx 48{,}35$ MPa.
3. **RDM.** $\sigma = 48{,}28$ MPa, $\tau = 1{,}52$ MPa, $\sigma_{\text{éq,VM}} = 48{,}36$ MPa : écart −0,005 % sur von Mises, −1,8 % sur $\tau$.

::: demonstration

**Données.** $\varepsilon_a = 230$, $\varepsilon_b = 14$, $\varepsilon_c = -2$ µm/m à 0°, 60°, 120° ; $E/(1 - \nu^2) \approx 230\,769$ MPa ; $G \approx 80\,769$ MPa ; $|M_t| = H\,L = 245{,}25 \times 2\,000 = 490\,500$ N·mm ; $\Omega = 142^2 = 20\,164$ mm², $e = 8$ mm.

**On cherche.** $\varepsilon_{xx}$, $\varepsilon_{zz}$, $\gamma_{xz}$, les contraintes, $\sigma_{\text{éq,VM}}$, puis l'écart avec la RDM.

**Raisonnement.** Démonstration directe : chaque jauge donne une équation linéaire $\varepsilon(\theta) = \varepsilon_{xx}\cos^2\theta + \varepsilon_{zz}\sin^2\theta + \gamma_{xz}\sin\theta\cos\theta$ ; on résout ce système de trois équations, puis on applique la loi de Hooke en contrainte plane.

:::: calcul Rosette en delta, contraintes et von Mises
- [3] Lectures des trois jauges, avec $\cos^2 = 1/4$ et $\sin^2 = 3/4$ à 60° et à 120° :

  $$\varepsilon_a = \varepsilon_{xx} \qquad 4\,\varepsilon_b = \varepsilon_{xx} + 3\,\varepsilon_{zz} + \sqrt{3}\,\gamma_{xz} \qquad 4\,\varepsilon_c = \varepsilon_{xx} + 3\,\varepsilon_{zz} - \sqrt{3}\,\gamma_{xz}$$

- [3] La somme et la différence des deux dernières donnent :

  $$\varepsilon_{zz} = \frac{2(\varepsilon_b + \varepsilon_c) - \varepsilon_a}{3} \qquad \gamma_{xz} = \frac{2(\varepsilon_b - \varepsilon_c)}{\sqrt{3}}$$

- [3] Loi de Hooke en contrainte plane, puis von Mises :

  $$\sigma_{xx} = \frac{E\,(\varepsilon_{xx} + \nu\,\varepsilon_{zz})}{1 - \nu^2} \qquad \sigma_{zz} = \frac{E\,(\varepsilon_{zz} + \nu\,\varepsilon_{xx})}{1 - \nu^2} \qquad \sigma_{xz} = G\,\gamma_{xz}$$

  Ces trois valeurs entrent dans von Mises :

  $$\sigma_{\text{éq,VM}} = \sqrt{\sigma_{xx}^2 + \sigma_{zz}^2 - \sigma_{xx}\sigma_{zz} + 3\,\sigma_{xz}^2}$$

- [3] Contraintes principales par le cercle de Mohr : $\sigma_{1,2} = \sigma_m \pm R$, avec $\sigma_m = (\sigma_{xx} + \sigma_{zz})/2$ et $R = \sqrt{((\sigma_{xx} - \sigma_{zz})/2)^2 + \sigma_{xz}^2}$. La direction vérifie $\tan 2\theta_p = 2\,\sigma_{xz}/(\sigma_{xx} - \sigma_{zz})$.
- [4] RDM : à mi-largeur de la face, $H$ ne fléchit pas le poteau, car $z = 0$ est l'axe neutre de cette flexion. La poussée agit par la torsion, $\tau = |M_t|/(2\,\Omega\,e)$. L'effort tranchant $H$ ajoute 0,12 MPa au plus, négligé.
- [2] Déformations : $\varepsilon_{zz} = (24 - 230)/3 \approx -68{,}67$ µm/m et $\gamma_{xz} = 32/\sqrt{3} \approx 18{,}48$ µm/m.
- [2] Contraintes : $\sigma_{xx} = 230\,769 \times (230 - 20{,}6) \times 10^{-6} \approx 48{,}32$ MPa, $\sigma_{zz} = 230\,769 \times (-68{,}67 + 69{,}0) \times 10^{-6} \approx 0{,}08$ MPa, $\sigma_{xz} = 80\,769 \times 18{,}48 \times 10^{-6} \approx 1{,}49$ MPa.
- [2] Cercle : $\sigma_m \approx 24{,}20$ MPa et $R = \sqrt{24{,}12^2 + 1{,}49^2} \approx 24{,}17$ MPa, donc $\sigma_1 \approx 48{,}37$ MPa et $\sigma_2 \approx 0{,}03$ MPa. $\tan 2\theta_p \approx 0{,}062$, donc $\theta_p \approx 1{,}8°$.
- [2] Torsion : $\tau = 490\,500/(2 \times 20\,164 \times 8) \approx 1{,}52$ MPa.
- [1] Résultat, par la rosette puis par la RDM :

  $$\sigma_{\text{éq,VM}} \approx 48{,}35 \text{ MPa} \qquad \sigma_{\text{éq,VM,RDM}} = \sqrt{48{,}28^2 + 3 \times 1{,}52^2} \approx 48{,}36 \text{ MPa}$$

::::

**Conclusion.** La rosette donne $\sigma_{xx} \approx 48{,}32$ MPa, $\sigma_{xz} \approx 1{,}49$ MPa et $\sigma_{\text{éq,VM}} \approx 48{,}35$ MPa ; la RDM donne 48,36 MPa, soit un écart de −0,005 %.

Le signe aussi s'accorde. La poussée tourne le poteau dans le sens négatif autour de $\vec{x}$, car $M_t = (L\,\vec{y} \wedge (-H\,\vec{z})) \cdot \vec{x} = -H\,L$. Sur la face de la rosette, en $y = -75$ mm, cette torsion pousse la matière vers $+\vec{z}$ : $\sigma_{xz}$ est positif, comme la mesure.

:::

```python run
import math

YOUNG = 210000.0       # MPa
POISSON = 0.3
EPS_A, EPS_B, EPS_C = 230e-6, 14e-6, -2e-6   # gauges at 0, 60, 120 deg
FORCE = 4905.0         # N
PUSH_RATIO = 0.05      # operator push H = 0.05 F
ARM = 2000.0           # mm
SIDE = 150.0           # mm, tube 150 x 150 x 8
WALL = 8.0             # mm
AREA = 4480.0          # mm²
INERTIA = 1490e4       # mm^4
MICRO = 1e6            # strain to µm/m


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


def von_mises(normal, side, shear):
    """Von Mises stress in plane stress, in MPa."""
    return math.sqrt(normal ** 2 + side ** 2 - normal * side
                     + 3 * shear ** 2)


# delta rosette
eps_xx = EPS_A
eps_zz = (2 * (EPS_B + EPS_C) - EPS_A) / 3
gamma = 2 * (EPS_B - EPS_C) / math.sqrt(3)

# Hooke's law in plane stress
plane = YOUNG / (1 - POISSON ** 2)
shear_modulus = YOUNG / (2 * (1 + POISSON))
sig_xx = plane * (eps_xx + POISSON * eps_zz)
sig_zz = plane * (eps_zz + POISSON * eps_xx)
sig_xz = shear_modulus * gamma

# Mohr circle
centre = (sig_xx + sig_zz) / 2
radius = math.hypot((sig_xx - sig_zz) / 2, sig_xz)
angle = math.degrees(math.atan2(2 * sig_xz, sig_xx - sig_zz)) / 2

# beam theory, plus Bredt torsion of the thin closed tube
enclosed = (SIDE - WALL) ** 2      # mm², inside the mid-line
sig_beam = -FORCE / AREA + FORCE * ARM * (SIDE / 2) / INERTIA
tau_beam = PUSH_RATIO * FORCE * ARM / (2 * enclosed * WALL)
measured = von_mises(sig_xx, sig_zz, sig_xz)
expected = von_mises(sig_beam, 0.0, tau_beam)

print(f"eps xx = {fr(eps_xx * MICRO)}, eps zz = {fr(eps_zz * MICRO)}, "
      f"gamma xz = {fr(gamma * MICRO)} µm/m")
print(f"sigma xx = {fr(sig_xx, 2)}, sigma zz = {fr(sig_zz, 2)}, "
      f"sigma xz = {fr(sig_xz, 2)} MPa")
print(f"sigma 1 = {fr(centre + radius, 2)} MPa à {fr(angle)}° de x")
print(f"RDM : sigma = {fr(sig_beam, 2)}, tau = {fr(tau_beam, 2)} MPa")
print(f"von Mises : mesure {fr(measured, 2)} MPa, "
      f"RDM {fr(expected, 2)} MPa")
print(f"écart sur von Mises = {fr((measured / expected - 1) * 100, 3)} %")
print(f"écart sur tau = {fr((sig_xz / tau_beam - 1) * 100)} %")
```

![Exercice 6, cercle de Mohr exact des déformations de la face tendue du poteau, ε (µm/m) vers la droite et γ/2 (µm/m) vers le haut, même échelle : centre 80,7 µm/m, rayon 149,6 µm/m ; point A de la jauge a (230 ; 9,2), B de la jauge b (14 ; −133,9) à 120° de A en sens horaire, C de la jauge c (−2 ; 124,7) à 240° ; déformations principales ε1 = 230,3 et ε2 = −69,0 µm/m](img/ela-mohr-ex3.svg)

**Sur le graphe.**

- **Cercle bleu.** C'est le cercle de Mohr des déformations, tracé comme celui des contraintes : $\varepsilon$ à la place de $\sigma$, $\gamma/2$ à la place de $\tau$.
- **Points A, B, C.** Les trois jauges, à 120° l'une de l'autre sur le cercle pour 60° sur la pièce : l'angle est doublé.
- **Points rouges.** Les déformations principales, 230,3 et −69,0 µm/m : presque celles de l'exemple travaillé, car la torsion est petite.
- **Interprétation.** A est à peine au-dessus de l'axe : $\gamma_{xz}/2 = 9{,}2$ µm/m révèle la torsion de 1,5 MPa.

**Décision : la rosette mesure la torsion de 1,5 MPa due à la poussée, à 2 % près. La contrainte de von Mises augmente de 0,07 MPa seulement. Le poteau 150 × 150 × 8 reste à 48,4 MPa pour $R_{pe} = 78{,}3$ MPa : on garde le tube.**

## Exercice 7 — Le réservoir instrumenté qui chauffe (exercice pivot : des jauges à la pression, avec la dilatation)

**Difficulté : 5/5**

**Énoncé.** Un réservoir d'air comprimé d'atelier, cylindre fermé de diamètre $D = 600$ mm et d'épaisseur $e = 5$ mm, est en acier S235 : $E = 210\,000$ MPa, $\nu = 0{,}3$, coefficient de dilatation $\alpha = 12 \times 10^{-6}$ K⁻¹. Loin des fonds, on colle sur sa paroi une rosette rectangulaire : jauge a suivant l'axe $\vec{x}$, jauge b à 45°, jauge c sur le tour, suivant $\vec{y}$.

On fait le zéro des jauges réservoir vide, à 20 °C. Réservoir en service, elles lisent $\varepsilon_a = 200$ µm/m, $\varepsilon_b = 330$ µm/m et $\varepsilon_c = 460$ µm/m. Les jauges ne sont pas compensées en température, et la paroi est alors à 30 °C.

1. Sans tenir compte de la température, calculer $\gamma_{xy}$, $\sigma_{xx}$ et $\sigma_{yy}$ ; en déduire la pression par la contrainte circonférentielle, puis par la contrainte axiale. Que constate-t-on ?
2. Retirer la dilatation libre des lectures et refaire le calcul.
3. Vérifier la paroi par von Mises avec la résistance pratique $f = 235/1{,}5 \approx 156{,}7$ MPa.

![Exercice 7 : réservoir cylindrique d'air comprimé, D = 600 mm, e = 5 mm, en S235, vu de côté ; rosette rectangulaire collée sur la paroi loin des fonds : jauge a suivant l'axe x, b à 45°, c sur le tour (y) ; contraintes de la paroi σx = p D/(4e) le long de l'axe et σθ = p D/(2e) sur le tour ; paroi à 30 °C, zéro des jauges fait à 20 °C](img/ela-reservoir-montage.svg)

**Rappel.** [Critères de Tresca et de von Mises](../fil-3-composees/criteres-tresca-von-mises.md) : loin des fonds, la paroi mince d'un réservoir sous la pression $p$ est soumise à $\sigma_\theta = p\,D/(2e)$ sur le tour. Le long de l'axe, $\sigma_x = p\,D/(4e)$. On en tire $\sigma_{\text{éq,VM}} = (\sqrt{3}/2)\,\sigma_\theta$.

**Rappel.** [Dilatation thermique](../../physique/fil-6-thermique/dilatation-thermique.md) : une pièce libre qui s'échauffe de $\Delta T$ s'allonge de $\Delta L = \alpha\,L_0\,\Delta T$ dans toutes les directions, soit une déformation $\alpha\,\Delta T$ sans aucune contrainte.

**Solution**

1. **Lecture brute.** $\gamma_{xy} = 0$ ; $\sigma_{xx} \approx 78{,}0$ MPa et $\sigma_{yy} \approx 120{,}0$ MPa. Le tour donne $p \approx 2{,}00$ MPa et l'axe $p \approx 2{,}60$ MPa. Les deux ne s'accordent pas, car $\sigma_{yy}$ devrait valoir le double de $\sigma_{xx}$.
2. **Lecture corrigée.** $\alpha\,\Delta T = 120$ µm/m : $\varepsilon_{xx} \approx 80$ et $\varepsilon_{yy} \approx 340$ µm/m, d'où $\sigma_{xx} = 42{,}0$ MPa et $\sigma_{yy} = 84{,}0$ MPa. Les deux voies donnent $p = 1{,}40$ MPa, soit 14 bar.
3. **Von Mises.** $\sigma_{\text{éq,VM}} = (\sqrt{3}/2) \times 84{,}0 \approx 72{,}7$ MPa $\leq 156{,}7$ MPa.

**Décision : le réservoir travaille à 1,40 MPa (14 bar) et sa paroi résiste largement ($\sigma_{\text{éq,VM}} \approx 72{,}7$ MPa, marge 2,15). La lecture brute, faussée de 43 à 86 % par l'échauffement, donnait 2,0 ou 2,6 MPa. On corrige la dilatation avant toute conclusion.**

::: demonstration

**Données.** $D = 600$ mm ; $e = 5$ mm ; $E = 210\,000$ MPa ; $\nu = 0{,}3$ ; $\alpha = 12 \times 10^{-6}$ K⁻¹ ; $\Delta T = 10$ K ; $\varepsilon_a = 200$, $\varepsilon_b = 330$, $\varepsilon_c = 460$ µm/m ; $f = 156{,}7$ MPa.

**On cherche.** Les contraintes et la pression, d'abord sur les lectures brutes, puis après correction thermique ; la contrainte de von Mises.

**Raisonnement.** Démonstration directe : on dépouille la rosette, on applique Hooke en contrainte plane, puis on inverse les formules du réservoir mince. Le désaccord des deux pressions révèle la part thermique, que l'on retire.

:::: calcul Rosette du réservoir avec correction thermique
- [3] Rosette rectangulaire : $\varepsilon_{xx} = \varepsilon_a$, $\varepsilon_{yy} = \varepsilon_c$, $\gamma_{xy} = 2\varepsilon_b - \varepsilon_a - \varepsilon_c$. La loi de Hooke en contrainte plane donne $\sigma_{xx}$ et $\sigma_{yy}$.
- [3] Les formules du réservoir mince, inversées, donnent la pression par le tour et par l'axe :

  $$p_\theta = \frac{2e\,\sigma_{yy}}{D} \qquad p_x = \frac{4e\,\sigma_{xx}}{D}$$

- [4] Si les lectures contiennent seulement l'effet de la pression, les deux valeurs sont égales. Sinon, il faut chercher une autre cause.
- [3] La dilatation libre est la même dans toutes les directions et ne crée pas de contrainte. On la retire de chaque lecture :

  $$\varepsilon_{\text{méca}} = \varepsilon_{\text{lu}} - \alpha\,\Delta T$$

- [2] Lectures brutes : $\gamma_{xy} = 660 - 200 - 460 = 0$. $\sigma_{xx} = 230\,769 \times (200 + 138) \times 10^{-6} \approx 78{,}0$ MPa et $\sigma_{yy} = 230\,769 \times (460 + 60) \times 10^{-6} \approx 120{,}0$ MPa.
- [2] Pressions brutes : $p_\theta = 10 \times 120{,}0/600 = 2{,}00$ MPa et $p_x = 20 \times 78{,}0/600 = 2{,}60$ MPa. Elles diffèrent.
- [2] Correction : $\alpha\,\Delta T = 12 \times 10^{-6} \times 10 = 120$ µm/m. Il reste $\varepsilon_{xx} = 80$ µm/m et $\varepsilon_{yy} = 340$ µm/m ; $\gamma_{xy}$ reste nul.
- [2] Contraintes corrigées : $\sigma_{xx} = 230\,769 \times (80 + 102) \times 10^{-6} \approx 42{,}0$ MPa et $\sigma_{yy} = 230\,769 \times (340 + 24) \times 10^{-6} \approx 84{,}0$ MPa.
- [2] Pressions corrigées : $p_\theta = 10 \times 84{,}0/600 = 1{,}40$ MPa et $p_x = 20 \times 42{,}0/600 = 1{,}40$ MPa. Elles sont égales.
- [1] Résultat :

  $$p = 1{,}40 \text{ MPa} \qquad \sigma_{\text{éq,VM}} = \frac{\sqrt{3}}{2} \times 84{,}0 \approx 72{,}7 \text{ MPa} \leq f = 156{,}7 \text{ MPa}$$

::::

**Conclusion.** Corrigées des 120 µm/m de dilatation libre, les jauges donnent $\sigma_x = 42{,}0$ MPa et $\sigma_\theta = 84{,}0$ MPa, dans le rapport 1 à 2 du réservoir mince.

La pression vaut 1,40 MPa par les deux voies. La paroi a une contrainte de von Mises de 72,7 MPa, 2,15 fois sous la résistance pratique.

:::

```python run
import math

DIAMETER = 600.0          # mm
THICKNESS = 5.0           # mm
YOUNG = 210000.0          # MPa, S235
POISSON = 0.3
EXPANSION = 12e-6         # K^-1
HEATING = 10.0            # K, from 20 to 30 °C
# gauges: axis, 45 degrees, hoop
GAUGE_A, GAUGE_B, GAUGE_C = 200e-6, 330e-6, 460e-6
ALLOWED = 235 / 1.5       # MPa
MICRO = 1e6


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


def pressures(eps_x, eps_y):
    """Plane stress Hooke law, then thin vessel formulas."""
    plane = YOUNG / (1 - POISSON ** 2)
    sigma_x = plane * (eps_x + POISSON * eps_y)
    sigma_y = plane * (eps_y + POISSON * eps_x)
    hoop = 2 * THICKNESS * sigma_y / DIAMETER
    axial = 4 * THICKNESS * sigma_x / DIAMETER
    return sigma_x, sigma_y, hoop, axial


gamma = 2 * GAUGE_B - GAUGE_A - GAUGE_C
print(f"gamma xy = {fr(abs(gamma) * MICRO)} µm/m")
thermal = EXPANSION * HEATING
readings = {
    "brut": (GAUGE_A, GAUGE_C),
    "corrigé": (GAUGE_A - thermal, GAUGE_C - thermal),
}
for name, (eps_x, eps_y) in readings.items():
    sx, sy, p_hoop, p_axial = pressures(eps_x, eps_y)
    print(f"{name} : sigma x = {fr(sx)}, sigma y = {fr(sy)} MPa,"
          f" p tour = {fr(p_hoop, 2)}, p axe = {fr(p_axial, 2)} MPa")
_, sigma_hoop, _, _ = pressures(GAUGE_A - thermal, GAUGE_C - thermal)
von_mises = math.sqrt(3) / 2 * sigma_hoop
print(f"dilatation libre = {fr(thermal * MICRO, 0)} µm/m")
print(f"von Mises = {fr(von_mises)} MPa pour {fr(ALLOWED)} MPa")
```

![Exercice 7 : graphes exacts de la pression déduite des jauges en fonction de l'échauffement ΔT supposé (de 0 à 15 K) : par la contrainte circonférentielle (bleu), de 2,00 MPa à ΔT = 0 ; par la contrainte axiale (orange), de 2,60 MPa à ΔT = 0 ; les deux droites se coupent en ΔT = 10 K, p = 1,40 MPa (point vert), l'échauffement mesuré](img/ela-reservoir-graphe.svg)

**Sur le graphe.**

- **Droite bleue.** La pression tirée du tour baisse quand on retire plus de dilatation.
- **Droite orange.** Celle tirée de l'axe baisse deux fois plus vite, car la contrainte axiale est deux fois plus petite.
- **Point vert.** Les deux droites se croisent à $\Delta T = 10$ K et $p = 1{,}40$ MPa : la seule correction cohérente est l'échauffement réel.
- **Interprétation.** Deux mesures indépendantes de la même pression servent de contrôle : leur accord valide la correction thermique.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une éprouvette d'acier est en traction simple. La jauge collée dans l'axe lit 500 µm/m. Quelle est la contrainte ?
2. Sur une surface libre, les trois jauges d'une rosette rectangulaire lisent la même valeur. Que vaut la distorsion ?
3. Une tôle mince est chargée dans son plan, et ses deux faces sont libres. Contrainte plane ou déformation plane ?
4. Un logiciel affiche une distorsion de 200 µm/m. Que vaut la composante du tenseur des déformations située hors de la diagonale ?
5. Cette question vient du cours sur les critères de résistance. Les trois contraintes principales valent toutes 80 MPa. Quelle est la contrainte de von Mises ?

**Solution**

1. **105 MPa.** En traction simple, on multiplie l'allongement par le module d'Young, 210 000 MPa. À revoir : [La loi de Hooke en trois dimensions](#la-loi-de-hooke-en-trois-dimensions).
2. **Zéro.** Le double de la jauge du milieu égale la somme des deux autres. À revoir : [La rosette de jauges](#la-rosette-de-jauges).
3. **Contrainte plane.** Rien n'empêche l'épaisseur de varier. À revoir : [Contrainte plane et déformation plane](#contrainte-plane-et-deformation-plane).
4. **100 µm/m.** Le tenseur contient la moitié de la distorsion. À revoir : [Le tenseur des déformations](#le-tenseur-des-deformations).
5. **Zéro.** Von Mises dépend seulement des écarts entre les contraintes principales. À revoir : [Critères de Tresca et de von Mises](../fil-3-composees/criteres-tresca-von-mises.md).

## L'essentiel

- En un point, deux tenseurs symétriques à six composantes : les contraintes, en MPa, et les déformations, sans unité.
- Les déformations sont les dérivées du déplacement, en petits déplacements :
  - $\boldsymbol{\varepsilon_{xx} = \partial u/\partial x}$
  - $\boldsymbol{\gamma_{xy} = 2\varepsilon_{xy} = \partial u/\partial y + \partial v/\partial x}$
- Loi de Hooke d'un matériau isotrope, avec deux constantes :
  - $\boldsymbol{\boldsymbol{\sigma} = \lambda\operatorname{tr}(\boldsymbol{\varepsilon})\boldsymbol{I} + 2\mu\boldsymbol{\varepsilon}}$
  - $\boldsymbol{\lambda = \frac{E\nu}{(1 + \nu)(1 - 2\nu)}}$
  - $\boldsymbol{\mu = G = \frac{E}{2(1 + \nu)}}$
- Contrainte plane, pour une surface libre ou une plaque mince :
  - $\boldsymbol{\sigma_{xx} = \frac{E}{1 - \nu^2}\left(\varepsilon_{xx} + \nu\,\varepsilon_{yy}\right)}$
- Rosette rectangulaire, jauges à 0°, 45° et 90° :
  - $\boldsymbol{\gamma_{xy} = 2\varepsilon_b - \varepsilon_a - \varepsilon_c}$
- Équilibre local et bord chargé :
  - $\boldsymbol{\operatorname{div}\boldsymbol{\sigma} + \vec{f} = \vec{0}}$
  - $\boldsymbol{\boldsymbol{\sigma}\,\vec{n} = \vec{t}_d}$
- Énergie de déformation par unité de volume :
  - $\boldsymbol{w = \frac{1}{2}\,\boldsymbol{\sigma} : \boldsymbol{\varepsilon}}$
- Une jauge mesure une déformation. On retire la dilatation, puis on passe par la loi de Hooke avant de parler de contrainte.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Passer des déplacements aux déformations | $\varepsilon_{xx} = \partial u/\partial x$, $\gamma_{xy} = \partial u/\partial y + \partial v/\partial x$ | Les formules |
| Passer des déformations aux contraintes | $\boldsymbol{\sigma} = \lambda\operatorname{tr}(\boldsymbol{\varepsilon})\boldsymbol{I} + 2\mu\boldsymbol{\varepsilon}$ | Exercice 2 |
| Calculer une surface libre ou une plaque mince | contrainte plane, $\sigma_{xx} = E\,(\varepsilon_{xx} + \nu\,\varepsilon_{yy})/(1 - \nu^2)$ | Exemple travaillé |
| Dépouiller une rosette | $\varepsilon(\theta)$ en $2\theta$, système de trois jauges | Exercice 6 |
| Vérifier un champ de contraintes | $\operatorname{div}\boldsymbol{\sigma} + \vec{f} = \vec{0}$, $\boldsymbol{\sigma}\vec{n} = \vec{t}_d$ | Les formules |
| Calculer l'énergie stockée | $w = \boldsymbol{\sigma} : \boldsymbol{\varepsilon}/2$, $U = \int w\,dV$ | Exercice 3 |
| Conclure sur la résistance | $\sigma_{\text{éq,VM}} \leq R_{pe}$ | Exercice 6 |
| Tirer λ et μ de E et ν | $\lambda = E\nu/((1 + \nu)(1 - 2\nu))$, $\mu = E/(2(1 + \nu))$ | Exercice 1 |
| Dépouiller une rosette rectangulaire | $\gamma_{xy} = 2\varepsilon_b - \varepsilon_a - \varepsilon_c$, cercle de Mohr | Exercice 4 |
| Choisir contrainte plane ou déformation plane | $\sigma_{zz} = \nu(\sigma_{xx} + \sigma_{yy})$ si $\varepsilon_{zz} = 0$ | Exercice 5 |
| Corriger des jauges de la dilatation | $\varepsilon_{\text{méca}} = \varepsilon_{\text{lu}} - \alpha\,\Delta T$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Nam-Ho Kim, *Review of Solid Mechanics*, université de Floride (PDF, en anglais)](https://www.mae.ufl.edu/nkim/IntroFEA/Chapter5.pdf) : déformations, loi de Hooke, contrainte et déformation planes, équilibre, énergie.
- [David Roylance, *Constitutive Equations*, MIT (PDF, en anglais)](https://web.mit.edu/course/3/3.11/www/modules/const.pdf) : loi de Hooke en trois dimensions.
- [David Roylance, *Experimental Strain Analysis*, MIT (PDF, en anglais)](https://web.mit.edu/course/3/3.11/www/modules/expt.pdf) : jauges et rosette rectangulaire, avec un exemple chiffré.
- [David Roylance, *Transformation of Stresses and Strains*, MIT (PDF, en anglais)](https://web.mit.edu/course/3/3.11/www/modules/trans.pdf) : cercle de Mohr des contraintes et des déformations.
- [David Roylance, *Pressure Vessels*, MIT (PDF, en anglais)](https://web.mit.edu/course/3/3.11/www/modules/pv.pdf) : effet Poisson et réservoirs minces.
- [Murray Steel Products, tubes carrés finis à chaud EN 10210](https://www.murraysteelproducts.com/offers/structural/hot-finished-square-hollow-sections) : caractéristiques du tube 150 × 150 × 8.

## Vidéos et liens

- [Vidéo — Plastics and Metals Technology Academy : loi de Hooke généralisée, le pilier d'un pont](https://www.youtube.com/watch?v=tnNhMmX4NmM)
- [Vidéo — Peter Favreau : exercice corrigé, une rosette de déformation à 120°](https://www.youtube.com/watch?v=PBNB4aiMuZQ)
- [Vidéo — Pierre Stephan : cercle de Mohr des déformations avec une rosette à 45°](https://www.youtube.com/watch?v=HMmxPxifQmM)
- [Vidéo — Jeff Hanson : les jauges et les rosettes expliquées (en anglais)](https://www.youtube.com/watch?v=LD-WVQiVHiQ)
- [Master Mécanique, fiche nationale RNCP38682 (France compétences)](https://www.francecompetences.fr/recherche/rncp/38682/)
- [code_aster, documentation de référence (EDF)](https://code-aster.org/)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
