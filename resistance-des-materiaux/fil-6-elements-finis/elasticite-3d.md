---
id: Timmy-RDM-ELF-E3D-001
titre: Élasticité en trois dimensions
niveau: expert
classe: BAC+4
tags: [master, BC05, élasticité, tenseur des contraintes, tenseur des déformations, loi de Hooke, coefficients de Lamé, contrainte plane, déformation plane, rosette de jauges, énergie de déformation, poteau]
ordre: 1
resume: La RDM réduit une pièce à sa ligne moyenne. L'élasticité en trois dimensions décrit chaque point par deux tenseurs symétriques, celui des contraintes σ et celui des déformations ε, reliés par la loi de Hooke à deux constantes (E et ν, ou λ et μ de Lamé). On en tire la contrainte plane et la déformation plane, les équations d'équilibre, les conditions aux limites et l'énergie de déformation. Application : une rosette de jauges collée sur le poteau de la potence, des allongements mesurés jusqu'à la contrainte de von Mises.
---

> **Fil rouge 6 (élasticité et éléments finis)** · **Vient de** : [état de contrainte et cercle de Mohr](../fil-3-composees/etat-contrainte-cercle-mohr.md), [critères de Tresca et de von Mises](../fil-3-composees/criteres-tresca-von-mises.md) (fil 3), [énergie de déformation et Castigliano](../fil-4-stabilite-energie/energie-castigliano-menabrea.md) (fil 4) · **Sert à** : [éléments finis de barres](elements-finis-barres.md), [éléments finis plans](elements-finis-plans.md)

> **Programme officiel** · Master Mécanique, fiche nationale RNCP38682 (France compétences) · bloc RNCP38682BC05 « Résoudre des problèmes complexes en mobilisant les concepts fondamentaux de mécanique » (compétences « Mobiliser les connaissances théoriques approfondies dans les domaines de la mécanique (fluides, solides) » et « Dimensionner ou modéliser tout ou partie de systèmes mécaniques et énergétiques » : tenseurs des contraintes et des déformations, loi de Hooke en trois dimensions, contrainte plane et déformation plane, équations d'équilibre, conditions aux limites, énergie de déformation, mesure par jauges)

# Ce que la notion représente

## De la poutre au solide

Jusqu'ici, la potence était un assemblage de poutres. La résistance des matériaux (RDM) résume chaque section par six nombres, le torseur de cohésion, et en déduit une contrainte normale $\sigma$ et une contrainte tangentielle $\tau$ sur la section droite.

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

Trois jauges collées en étoile forment une **rosette**. Avec trois directions, on retrouve tout l'état de déformation de la surface ; la **loi de Hooke** le transforme en contraintes, puis le critère de von Mises du fil 3 dit si la pièce tient.

::: facile
Une jauge est un fil collé sur la pièce.
Elle s'allonge avec la pièce.
Elle mesure ε dans une direction.
Une rosette : 3 jauges, 3 directions.
La loi de Hooke donne les contraintes.
Von Mises dit si la pièce tient.
:::

## Deux constantes suffisent pour un métal

Un acier laminé a le même comportement dans toutes les directions : on dit qu'il est **isotrope**. Deux constantes suffisent alors : le module d'Young $E$ et le coefficient de Poisson $\nu$, déjà mesurés par l'essai de traction du fil 1.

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

> **À retenir** : en élasticité linéaire, un point est décrit par **deux tenseurs symétriques**, $\boldsymbol{\sigma}$ et $\boldsymbol{\varepsilon}$, reliés par la **loi de Hooke** à deux constantes pour un matériau isotrope ; une jauge mesure $\varepsilon$, jamais $\sigma$.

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
- **Méthode.** Un segment $dx$ devient $dx + \frac{\partial u}{\partial x}dx$, donc $\varepsilon_{xx} = \frac{\partial u}{\partial x}$ ; le côté $dx$ tourne de $\frac{\partial v}{\partial x}$, le côté $dy$ de $\frac{\partial u}{\partial y}$.
- **Résultat.** L'angle droit diminue de la somme des deux rotations : $\gamma_{xy} = \frac{\partial u}{\partial y} + \frac{\partial v}{\partial x} = 2\,\varepsilon_{xy}$.
- **Interprétation.** Les logiciels affichent $\gamma_{xy}$ (notation de Voigt) ; le tenseur contient $\varepsilon_{xy}$, sa moitié. Vérifiez toujours lequel vous lisez.

![Les deux façons de se déformer, carré de côté 1 en gris pointillé, carré déformé en bleu : à gauche, allongement εxx = 230 µm/m et contraction εyy = −69 µm/m (effet Poisson), amplification × 1 000 ; à droite, distorsion γxy = 2 εxy = 18,5 µm/m : l'angle droit diminue de γxy, chaque côté tourne de γxy/2, amplification × 10 000 (angle dessiné 10,6°)](img/ela-deformation.svg)

## La loi de Hooke en trois dimensions

Pour un matériau élastique, linéaire et isotrope, chaque contrainte normale allonge dans sa direction et raccourcit dans les deux autres (effet Poisson). On superpose les trois effets :

$$\boldsymbol{\varepsilon} = \frac{1 + \nu}{E}\,\boldsymbol{\sigma} - \frac{\nu}{E}\,\operatorname{tr}(\boldsymbol{\sigma})\,\boldsymbol{I}$$

Dans l'autre sens, avec les **coefficients de Lamé** $\lambda$ et $\mu$ :

$$\boldsymbol{\sigma} = \lambda\,\operatorname{tr}(\boldsymbol{\varepsilon})\,\boldsymbol{I} + 2\mu\,\boldsymbol{\varepsilon} \qquad \lambda = \frac{E\,\nu}{(1 + \nu)(1 - 2\nu)} \qquad \mu = G = \frac{E}{2(1 + \nu)}$$

**Ce que cela représente.**

- **Données.** Acier S235 (NF EN 10025-2, données communes de la matière) : $E = 210\,000$ MPa, $\nu = 0{,}3$.
- **Méthode.** On remplace dans les deux formules :

  $$\lambda = \frac{210\,000 \times 0{,}3}{1{,}3 \times 0{,}4} \approx 121\,154 \text{ MPa} \qquad \mu = \frac{210\,000}{2 \times 1{,}3} \approx 80\,769 \text{ MPa}$$

- **Résultat.** $\lambda \approx 121\,154$ MPa et $\mu = G \approx 80\,769$ MPa, le module de Coulomb du [cours de torsion](../fil-1-bases/torsion.md) (arrondi à 80 800 MPa).
- **Interprétation.** Hors diagonale, la loi se réduit à $\sigma_{xy} = 2\mu\,\varepsilon_{xy} = G\,\gamma_{xy}$ : c'est la loi du cisaillement du fil 1.

::: demonstration

**Données.** La loi $\boldsymbol{\varepsilon} = \frac{1 + \nu}{E}\boldsymbol{\sigma} - \frac{\nu}{E}\operatorname{tr}(\boldsymbol{\sigma})\boldsymbol{I}$ ; $\operatorname{tr}(\boldsymbol{I}) = 3$.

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

- [4] On remplace $\operatorname{tr}(\boldsymbol{\sigma})$ par son expression : le facteur de $\operatorname{tr}(\boldsymbol{\varepsilon})\boldsymbol{I}$ devient $\frac{\nu}{1 + \nu} \times \frac{E}{1 - 2\nu}$.
- [4] On identifie avec $\lambda\operatorname{tr}(\boldsymbol{\varepsilon})\boldsymbol{I} + 2\mu\boldsymbol{\varepsilon}$ : $2\mu = E/(1 + \nu)$.
- [1] Résultat :

  $$\boldsymbol{\sigma} = \lambda\operatorname{tr}(\boldsymbol{\varepsilon})\boldsymbol{I} + 2\mu\boldsymbol{\varepsilon} \qquad \lambda = \frac{E\,\nu}{(1 + \nu)(1 - 2\nu)} \qquad \mu = \frac{E}{2(1 + \nu)}$$

::::

**Conclusion.** Pour l'acier, $\lambda \approx 121\,154$ MPa et $\mu = G \approx 80\,769$ MPa.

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

::: demonstration

**Données.** La loi de Hooke $\boldsymbol{\sigma} = \lambda\operatorname{tr}(\boldsymbol{\varepsilon})\boldsymbol{I} + 2\mu\boldsymbol{\varepsilon}$ ; l'hypothèse de contrainte plane $\sigma_{zz} = \sigma_{xz} = \sigma_{yz} = 0$.

**On cherche.** La matrice qui relie $(\sigma_{xx}, \sigma_{yy}, \sigma_{xy})$ à $(\varepsilon_{xx}, \varepsilon_{yy}, \gamma_{xy})$, et $\varepsilon_{zz}$.

**Raisonnement.** Démonstration directe : la condition $\sigma_{zz} = 0$ donne $\varepsilon_{zz}$, que l'on reporte dans les deux autres composantes normales.

:::: calcul Matrice de Hooke en contrainte plane
- [3] Composante $zz$ de la loi, égale à 0 par hypothèse :

  $$\sigma_{zz} = \lambda\left(\varepsilon_{xx} + \varepsilon_{yy} + \varepsilon_{zz}\right) + 2\mu\,\varepsilon_{zz} = 0$$

- [3] On isole $\varepsilon_{zz}$ ; $\lambda + 2\mu > 0$, on peut diviser :

  $$\varepsilon_{zz} = -\frac{\lambda}{\lambda + 2\mu}\left(\varepsilon_{xx} + \varepsilon_{yy}\right)$$

- [4] On écrit $\lambda$ et $2\mu$ sur le dénominateur commun $(1 + \nu)(1 - 2\nu)$ : leurs numérateurs valent $E\,\nu$ et $E\,(1 - 2\nu)$, donc $\lambda/(\lambda + 2\mu) = \nu/(\nu + 1 - 2\nu) = \nu/(1 - \nu)$.
- [3] La trace devient $\operatorname{tr}(\boldsymbol{\varepsilon}) = \left(1 - \dfrac{\nu}{1 - \nu}\right)(\varepsilon_{xx} + \varepsilon_{yy}) = \dfrac{1 - 2\nu}{1 - \nu}(\varepsilon_{xx} + \varepsilon_{yy})$ ; on la reporte dans la composante $xx$ :

  $$\sigma_{xx} = \lambda\,\frac{1 - 2\nu}{1 - \nu}\left(\varepsilon_{xx} + \varepsilon_{yy}\right) + 2\mu\,\varepsilon_{xx}$$

- [4] Coefficients : $\lambda\,\dfrac{1 - 2\nu}{1 - \nu} = \dfrac{E\,\nu}{(1 + \nu)(1 - \nu)} = \dfrac{E\,\nu}{1 - \nu^2}$ et $2\mu = \dfrac{E}{1 + \nu} = \dfrac{E\,(1 - \nu)}{1 - \nu^2}$.
- [4] On additionne les termes en $\varepsilon_{xx}$ : $\dfrac{E\,\nu + E\,(1 - \nu)}{1 - \nu^2} = \dfrac{E}{1 - \nu^2}$.
- [3] Hors diagonale, $\sigma_{xy} = 2\mu\,\varepsilon_{xy} = G\,\gamma_{xy}$, et $G = \dfrac{E}{1 - \nu^2} \times \dfrac{1 - \nu}{2}$.
- [1] Résultat :

  $$\sigma_{xx} = \frac{E}{1 - \nu^2}\left(\varepsilon_{xx} + \nu\,\varepsilon_{yy}\right) \qquad \sigma_{xy} = \frac{E}{1 - \nu^2} \times \frac{1 - \nu}{2}\,\gamma_{xy} \qquad \varepsilon_{zz} = -\frac{\nu}{1 - \nu}\left(\varepsilon_{xx} + \varepsilon_{yy}\right)$$

::::

**Conclusion.** En contrainte plane, la matrice $[D]$ vaut $\frac{E}{1 - \nu^2}$ fois la matrice annoncée, en MPa ; $\sigma_{yy}$ s'obtient en échangeant $x$ et $y$.

:::

**Déformation plane** : une pièce longue suivant $\vec{z}$, bloquée à ses bouts (barrage, tube épais, arbre cannelé), où $\varepsilon_{zz} = \varepsilon_{xz} = \varepsilon_{yz} = 0$ :

$$\begin{pmatrix} \sigma_{xx} \\ \sigma_{yy} \\ \sigma_{xy} \end{pmatrix} = \frac{E}{(1 + \nu)(1 - 2\nu)}\begin{pmatrix} 1 - \nu & \nu & 0 \\ \nu & 1 - \nu & 0 \\ 0 & 0 & \frac{1 - 2\nu}{2} \end{pmatrix}\begin{pmatrix} \varepsilon_{xx} \\ \varepsilon_{yy} \\ \gamma_{xy} \end{pmatrix} \qquad \sigma_{zz} = \nu\left(\sigma_{xx} + \sigma_{yy}\right)$$

**Ce que cela représente.**

- **Données.** Les mêmes déformations $\varepsilon_{xx} = 230$ µm/m et $\varepsilon_{yy} = -69$ µm/m, mais $\varepsilon_{zz}$ empêché.
- **Méthode.** Le facteur vaut $E/((1 + \nu)(1 - 2\nu)) = 210\,000/0{,}52 \approx 403\,846$ MPa ; première ligne :

  $$\sigma_{xx} = \frac{E}{(1 + \nu)(1 - 2\nu)}\left((1 - \nu)\,\varepsilon_{xx} + \nu\,\varepsilon_{yy}\right) = 403\,846 \times \left(0{,}7 \times 230 - 0{,}3 \times 69\right) \times 10^{-6}$$

- **Résultat.** $\sigma_{xx} \approx 56{,}7$ MPa, $\sigma_{yy} \approx 8{,}4$ MPa et $\sigma_{zz} = \nu(\sigma_{xx} + \sigma_{yy}) = 0{,}3 \times 65{,}0 \approx 19{,}5$ MPa. Avec $\varepsilon_{zz} = 0$, Hooke donne $\sigma_{zz} = \lambda(\varepsilon_{xx} + \varepsilon_{yy})$ et $\sigma_{xx} + \sigma_{yy} = 2(\lambda + \mu)(\varepsilon_{xx} + \varepsilon_{yy})$, d'où le rapport $\lambda/(2(\lambda + \mu)) = \nu$.
- **Interprétation.** Empêcher une déformation fait naître une contrainte : les mêmes $\varepsilon$ donnent 17 % de contrainte en plus. Se tromper d'hypothèse fausse un calcul plan.

## La rosette de jauges

Une jauge d'angle $\theta$, compté depuis $\vec{x}$, mesure l'allongement dans sa direction. Comme pour les contraintes du cercle de Mohr, il dépend de l'angle double, avec $\gamma_{xy}/2$ à la place de $\tau_{xy}$ :

$$\varepsilon(\theta) = \frac{\varepsilon_{xx} + \varepsilon_{yy}}{2} + \frac{\varepsilon_{xx} - \varepsilon_{yy}}{2}\cos 2\theta + \frac{\gamma_{xy}}{2}\sin 2\theta$$

Pour une **rosette rectangulaire** (jauges a, b, c à 0°, 45°, 90°) et une **rosette en delta** (0°, 60°, 120°), on inverse :

$$\text{rectangulaire : } \varepsilon_{xx} = \varepsilon_a \quad \varepsilon_{yy} = \varepsilon_c \quad \gamma_{xy} = 2\varepsilon_b - \varepsilon_a - \varepsilon_c$$

$$\text{delta : } \varepsilon_{xx} = \varepsilon_a \quad \varepsilon_{yy} = \frac{2(\varepsilon_b + \varepsilon_c) - \varepsilon_a}{3} \quad \gamma_{xy} = \frac{2(\varepsilon_b - \varepsilon_c)}{\sqrt{3}}$$

**Ce que cela représente.**

- **Données.** Trois lectures $\varepsilon_a$, $\varepsilon_b$, $\varepsilon_c$, en µm/m, et les trois angles de la rosette.
- **Méthode.** Pour la rosette rectangulaire, à 45° : $\cos 90° = 0$ et $\sin 90° = 1$, d'où $\varepsilon_b = \frac{\varepsilon_{xx} + \varepsilon_{yy}}{2} + \frac{\gamma_{xy}}{2}$.
- **Résultat.** On isole la distorsion : $\gamma_{xy} = 2\varepsilon_b - \varepsilon_{xx} - \varepsilon_{yy} = 2\varepsilon_b - \varepsilon_a - \varepsilon_c$.
- **Interprétation.** Trois mesures pour trois inconnues : une rosette suffit à connaître toute la déformation de la surface, donc, par Hooke en contrainte plane, toute la contrainte.

![Rosettes de jauges collées sur la face tendue du poteau, vue de face (x vers le haut le long du poteau, z horizontal vers la gauche, angle θ compté de x vers z) : à gauche, rosette rectangulaire, jauges a à 0°, b à 45°, c à 90° ; à droite, rosette en delta, jauges a à 0°, b à 60°, c à 120° ; chaque jauge mesure l'allongement ε(θ) le long de sa grille](img/ela-rosettes.svg)

## Équations d'équilibre et conditions aux limites

Un petit cube de matière est en équilibre sous les contraintes de ses faces et les forces de volume $\vec{f}$ (le poids, en N/mm³). Sur l'axe $\vec{x}$ :

$$\frac{\partial \sigma_{xx}}{\partial x} + \frac{\partial \sigma_{xy}}{\partial y} + \frac{\partial \sigma_{xz}}{\partial z} + f_x = 0$$

On écrit de même les équations sur $\vec{y}$ et $\vec{z}$ ; ensemble, elles s'écrivent $\operatorname{div}\boldsymbol{\sigma} + \vec{f} = \vec{0}$. Sur le bord, deux types de **conditions aux limites** :

- **Déplacement imposé** : $\vec{u} = \vec{u}_d$ sur la partie encastrée ou appuyée (le pied du poteau) ;
- **Effort imposé** : $\boldsymbol{\sigma}\,\vec{n} = \vec{t}_d$ sur le reste ; une surface libre a $\vec{t}_d = \vec{0}$.

**Ce que cela représente.**

- **Données.** Poutre rectangulaire de largeur $b$ et de hauteur $h$, effort tranchant $T_y$ constant, $\sigma_{xx} = -M_{fz}(x)\,y/I_{Gz}$ ; poids négligé.
- **Méthode.** La démonstration ci-dessous résout l'équation sur $\vec{x}$ avec la condition $\sigma_{xy} = 0$ sur les faces libres $y = \pm h/2$.
- **Résultat.** $\sigma_{xy} = \frac{T_y}{2 I_{Gz}}\left(\frac{h^2}{4} - y^2\right)$, maximal au centre : $\frac{3\,T_y}{2\,b\,h}$.
- **Interprétation.** C'est la répartition du [cisaillement de flexion](../fil-2-flexion/cisaillement-flexion.md) : l'équilibre local, à lui seul, retrouve la formule de la RDM.

::: demonstration

**Données.** $\sigma_{xx}(x, y) = -M_{fz}(x)\,y/I_{Gz}$ ; $\frac{dM_{fz}}{dx} = -T_y$ ; $T_y$ constant ; $\sigma_{xz} = 0$, $f_x = 0$ ; faces $y = \pm h/2$ libres ; $I_{Gz} = b\,h^3/12$.

**On cherche.** La fonction $\sigma_{xy}(y)$ qui vérifie l'équilibre local sur $\vec{x}$ et les conditions aux limites.

**Raisonnement.** Démonstration directe : on dérive la fonction $\sigma_{xx}$, on intègre l'équation d'équilibre en $y$, puis la condition de bord fixe la constante.

:::: calcul Cisaillement de flexion tiré de l'équilibre local
- [3] On dérive la fonction $\sigma_{xx}$ par rapport à $x$ ; seul $M_{fz}$ dépend de $x$ :

  $$\frac{\partial \sigma_{xx}}{\partial x} = -\frac{y}{I_{Gz}}\frac{dM_{fz}}{dx} = \frac{T_y\,y}{I_{Gz}}$$

- [4] On a utilisé $\frac{dM_{fz}}{dx} = -T_y$, relation du cours du torseur de cohésion.
- [3] L'équation d'équilibre sur $\vec{x}$, avec $\sigma_{xz} = 0$ et $f_x = 0$, donne :

  $$\frac{\partial \sigma_{xy}}{\partial y} = -\frac{T_y\,y}{I_{Gz}}$$

- [3] On intègre en $y$ ; une primitive de $y$ est $y^2/2$, et $C$ est une constante :

  $$\sigma_{xy} = -\frac{T_y\,y^2}{2\,I_{Gz}} + C$$

- [4] Condition aux limites : la face $y = h/2$ est libre, donc $\sigma_{xy}(h/2) = 0$, d'où $C = \frac{T_y\,h^2}{8\,I_{Gz}}$.
- [4] En $y = 0$, on remplace $I_{Gz} = b\,h^3/12$ : $\frac{T_y\,h^2}{8} \times \frac{12}{b\,h^3} = \frac{3\,T_y}{2\,b\,h}$.
- [1] Résultat :

  $$\sigma_{xy}(y) = \frac{T_y}{2\,I_{Gz}}\left(\frac{h^2}{4} - y^2\right) \qquad \sigma_{xy,\max} = \frac{3\,T_y}{2\,b\,h}$$

::::

**Conclusion.** L'équilibre local impose un cisaillement parabolique, nul sur les faces libres et égal à $\frac{3}{2}\,T_y/(b\,h)$ au centre, en MPa.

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
- **Interprétation.** Le critère de von Mises limite cette part de distorsion : c'est pourquoi $\sigma_{\text{éq,VM}}$ y apparaît. Intégrée sur le volume, $w$ redonne l'énergie du [cours de Castigliano](../fil-4-stabilite-energie/energie-castigliano-menabrea.md).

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
    A["Cercle de Mohr :<br/>tenseur σ (fil 3)"] --> M["Élasticité<br/>en 3 dimensions"]
    B["Tresca, von Mises<br/>(fil 3)"] --> M
    C["Essai de traction :<br/>E, ν (fil 1)"] --> M
    D["Énergie, Castigliano<br/>(fil 4)"] --> M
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

Le poteau de la potence est le tube carré 150 × 150 × 8 (NF EN 10210, S235) retenu au fil 3. Une rosette rectangulaire est collée à 500 mm du sol, au milieu de la face opposée au bras.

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

- [3] Troisième ligne : $\dfrac{E}{1 - \nu^2} \times \dfrac{1 - \nu}{2} = \dfrac{E}{2(1 + \nu)} = G$, d'où la loi du cisaillement.
- [1] Résultat :

  $$\sigma_{xx} \approx 48{,}30 \text{ MPa} \qquad \sigma_{zz} = 0 \qquad \sigma_{xz} = G\,\gamma_{xz} = 80\,769 \times 1 \times 10^{-6} \approx 0{,}08 \text{ MPa}$$

::::

**Étape 4, la déformation que la rosette ne voit pas.** Perpendiculairement à la face, la contrainte est nulle mais pas la déformation :

$$\varepsilon_{yy} = -\frac{\nu}{1 - \nu}\left(\varepsilon_{xx} + \varepsilon_{zz}\right) = -\frac{0{,}3}{0{,}7} \times 161 = -69 \text{ µm/m}$$

**Étape 5, la contrainte de von Mises.** En contrainte plane, avec la formule du [cours des critères](../fil-3-composees/criteres-tresca-von-mises.md) :

$$\sigma_{\text{éq,VM}} = \sqrt{\sigma_{xx}^2 + \sigma_{zz}^2 - \sigma_{xx}\sigma_{zz} + 3\,\sigma_{xz}^2} \approx 48{,}30 \text{ MPa}$$

**Étape 6, la comparaison avec la RDM.** Le moment $F\,L$ est le même à toute hauteur du poteau. La flexion composée du fil 3 donne, sur la face tendue :

$$\sigma_{\text{RDM}} = -\frac{F}{S} + \frac{F\,L\,v}{I_{Gz}} = -\frac{4\,905}{4\,480} + \frac{4\,905 \times 2\,000 \times 75}{1\,490 \times 10^4} \approx 48{,}28 \text{ MPa}$$

L'écart vaut $(48{,}30 - 48{,}28)/48{,}28 \approx 0{,}03$ %, sous la résolution des jauges (1 µm/m, soit 0,23 MPa). Le poteau travaille à $48{,}3/78{,}3 = 62$ % de $R_{pe} = 235/3$ (choix $s = 3$ des appareils de levage).

![Exemple travaillé, graphe exact de l'allongement ε(θ) lu par une jauge d'angle θ sur la face tendue du poteau (εxx = 230, εzz = −69, γxz = 1 µm/m) : jauge a, θ = 0°, 230 µm/m ; jauge b, θ = 45°, 81 µm/m ; jauge c, θ = 90°, −69 µm/m ; la courbe est une sinusoïde de période 180° centrée sur 80,5 µm/m](img/ela-epsilon-ex.svg)

**Sur le graphe.**

- **Courbe bleue.** $\varepsilon(\theta)$ pour toutes les directions de la face : maximale le long du poteau, minimale à l'horizontale.
- **Trois points.** Les lectures a, b, c tombent sur la courbe : 230, 81 et −69 µm/m.
- **Tirets gris.** La moyenne 80,5 µm/m ; la jauge b, à 45°, la lit presque exactement, car $\gamma_{xz}$ est presque nul.
- **Interprétation.** La face est en traction simple : $\varepsilon_c/\varepsilon_a = -69/230 = -0{,}3 = -\nu$, l'effet Poisson pur.

# Pièges classiques

> **Piège classique** : multiplier une déformation par $E$ pour obtenir la contrainte. $\sigma = E\,\varepsilon$ ne vaut qu'en traction simple. Sur la face du poteau, $E \times \varepsilon_c = 210\,000 \times (-69) \times 10^{-6} = -14{,}5$ MPa, alors que $\sigma_{zz} = 0$ : la jauge c ne mesure que l'effet Poisson. Passez toujours par la loi de Hooke complète.

> **Piège n°2** : confondre $\gamma_{xy}$ et $\varepsilon_{xy}$. Le tenseur contient $\varepsilon_{xy}$ ; la notation de Voigt et la plupart des logiciels affichent $\gamma_{xy} = 2\varepsilon_{xy}$. Avec le mauvais, $\sigma_{xy} = G\,\gamma_{xy} = 2\mu\,\varepsilon_{xy}$ est faux d'un facteur 2.

> **Piège n°3** : choisir la contrainte plane ou la déformation plane au hasard. Une plaque mince libre en épaisseur est en contrainte plane ; une pièce longue bloquée suivant $\vec{z}$ est en déformation plane. Avec les mêmes $\varepsilon$, la seconde donne 17 % de contrainte en plus (section « Les formules »).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La cale d'acier dans une matrice rigide

Pour caler la platine du poteau, on essaie à la presse d'atelier une cale d'acier S235 de 40 × 40 mm et de hauteur 20 mm, sous $\sigma_{zz} = -100$ MPa. On compare deux montages : la cale **libre** sur ses côtés, puis la cale enfoncée dans une **matrice rigide** qui empêche $\varepsilon_{xx}$ et $\varepsilon_{yy}$.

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
- [3] Cale libre : seule $\sigma_{zz}$ est non nulle, donc $\varepsilon_{zz} = \sigma_{zz}/E$ :

  $$\varepsilon_{zz} = \frac{-100}{210\,000} \approx -476{,}2 \times 10^{-6} \qquad \Delta h = \varepsilon_{zz}\,h \approx -9{,}52 \text{ µm}$$

- [3] En matrice, $\operatorname{tr}(\boldsymbol{\varepsilon}) = \varepsilon_{zz}$ ; la composante $zz$ de la loi de Hooke s'écrit :

  $$\sigma_{zz} = \lambda\,\varepsilon_{zz} + 2\mu\,\varepsilon_{zz} = (\lambda + 2\mu)\,\varepsilon_{zz}$$

- [4] Somme des modules : $\lambda + 2\mu = 121\,154 + 2 \times 80\,769 \approx 282\,692$ MPa.
- [3] On isole $\varepsilon_{zz}$ :

  $$\varepsilon_{zz} = \frac{\sigma_{zz}}{\lambda + 2\mu} = \frac{-100}{282\,692} \approx -353{,}7 \times 10^{-6}$$

- [3] Composante $xx$, avec $\varepsilon_{xx} = 0$ :

  $$\sigma_{xx} = \lambda\,\varepsilon_{zz} = 121\,154 \times (-353{,}7 \times 10^{-6}) \approx -42{,}9 \text{ MPa}$$

- [4] Contrôle : $\lambda/(\lambda + 2\mu) = \nu/(1 - \nu) \approx 0{,}429$, et $0{,}429 \times (-100) \approx -42{,}9$ MPa.
- [4] Von Mises en contraintes principales (cours des critères), avec $\sigma_{xx} = \sigma_{yy}$ : le premier écart est nul, les deux autres valent $\pm(\sigma_{zz} - \sigma_{xx}) = \mp 57{,}1$ MPa.

  $$\sigma_{\text{éq,VM}} = \sqrt{\tfrac{1}{2}\left[0^2 + (\sigma_{zz} - \sigma_{xx})^2 + (\sigma_{xx} - \sigma_{zz})^2\right]} = |\sigma_{zz} - \sigma_{xx}| = |-100 + 42{,}9| = 57{,}1 \text{ MPa}$$

- [1] Résultat :

  $$\varepsilon_{zz} \approx -353{,}7 \text{ µm/m} \quad \Delta h \approx -7{,}07 \text{ µm} \quad \sigma_{xx} = \sigma_{yy} \approx -42{,}9 \text{ MPa} \quad \sigma_{\text{éq,VM}} \approx 57{,}1 \text{ MPa}$$

::::

**Conclusion.** Libre, la cale raccourcit de 9,52 µm ($\sigma_{\text{éq,VM}} = 100$ MPa) ; en matrice, de 7,07 µm seulement, avec une pression latérale de 42,9 MPa et $\sigma_{\text{éq,VM}} \approx 57{,}1$ MPa.

:::

```python run
E_MOD = 210000.0     # MPa, S235
NU = 0.3
SIGMA_ZZ = -100.0    # MPa, imposed compression
HEIGHT = 20.0        # mm, shim height
MICRO = 1e6          # strain to µm/m
UM_PER_MM = 1000.0   # µm in one mm

lame_lambda = E_MOD * NU / ((1 + NU) * (1 - 2 * NU))
lame_mu = E_MOD / (2 * (1 + NU))

# free shim: only sigma_zz, so eps_zz = sigma_zz / E
eps_free = SIGMA_ZZ / E_MOD
dh_free = eps_free * HEIGHT

# shim in a rigid die: eps_xx = eps_yy = 0, so tr(eps) = eps_zz
# zz row of Hooke: sigma_zz = (lambda + 2 mu) eps_zz
constrained_modulus = lame_lambda + 2 * lame_mu
eps_die = SIGMA_ZZ / constrained_modulus
dh_die = eps_die * HEIGHT
# xx row of Hooke: sigma_xx = lambda eps_zz (and sigma_yy the same)
sigma_side = lame_lambda * eps_die
von_mises_free = abs(SIGMA_ZZ)
von_mises_die = abs(SIGMA_ZZ - sigma_side)

print(f"lambda = {lame_lambda:.0f} MPa, mu = {lame_mu:.0f} MPa")
print(f"cale libre : eps_zz = {eps_free * MICRO:.1f} µm/m, "
      f"dh = {dh_free * UM_PER_MM:.2f} µm, "
      f"von Mises = {von_mises_free:.0f} MPa")
print(f"matrice : lambda + 2 mu = {constrained_modulus:.0f} MPa, "
      f"eps_zz = {eps_die * MICRO:.1f} µm/m, "
      f"dh = {dh_die * UM_PER_MM:.2f} µm")
print(f"pression latérale = {sigma_side:.1f} MPa, "
      f"von Mises = {von_mises_die:.1f} MPa")
```

![Exercice 1, graphes exacts de la compression −σzz (MPa) en fonction du raccourcissement −εzz (µm/m) d'une cale d'acier : cale libre sur ses côtés, pente E = 210 000 MPa, 476,2 µm/m sous 100 MPa ; cale dans une matrice rigide, pente λ + 2μ = 282 692 MPa, 353,7 µm/m sous 100 MPa, avec une pression latérale σxx = σyy = −42,9 MPa](img/ela-ex1.svg)

**Sur le graphe.**

- **Droite bleue.** La cale libre suit le module d'Young : 476,2 µm/m sous 100 MPa.
- **Droite rouge.** En matrice, la pente devient $\lambda + 2\mu$, 35 % plus raide : 353,7 µm/m seulement.
- **Interprétation.** Empêcher l'effet Poisson raidit la cale et la soulage en von Mises : la pression latérale de 42,9 MPa est une contrainte « gratuite ».

## Exercice 2 — L'énergie stockée dans le bras de la potence

Le bras est un IPE 180 de $L = 2$ m encastré dans le poteau, chargé de $F = 4\,905$ N au bout ($I_{Gz} = 1\,317$ cm⁴, catalogue du fil 2). On repère un point par $x$, depuis l'encastrement. On néglige l'énergie due à l'effort tranchant (2,3 % de la flexion d'après le cours de Castigliano).

1. Montrer qu'en intégrant $w = \sigma_{xx}^2/(2E)$ sur une section, on obtient $\frac{dU}{dx} = \frac{M_{fz}(x)^2}{2\,E\,I_{Gz}}$.
2. Calculer l'énergie $U$ stockée dans le bras.
3. En déduire la flèche du bout par le théorème de Clapeyron, $U = \frac{1}{2}F f$, et la comparer à celle du [cours de déformée](../fil-2-flexion/deformee-fleche.md).

**Solution**

1. **Par section.** $\int_S y^2\,dS = I_{Gz}$ fait apparaître $\frac{M_{fz}^2}{2\,E\,I_{Gz}}$ : 17,4 N·mm/mm à l'encastrement.
2. **Énergie.** $U = F^2 L^3/(6\,E\,I_{Gz}) \approx 11\,599$ N·mm, soit 11,6 J.
3. **Flèche.** $f = 2U/F \approx 4{,}73$ mm, la valeur du fil 2 : écart nul.

::: demonstration

**Données.** $F = 4\,905$ N ; $L = 2\,000$ mm ; $E = 210\,000$ MPa ; $I_{Gz} = 1\,317 \times 10^4$ mm⁴ ; $M_{fz}(x) = -F(L - x)$ ; $\sigma_{xx} = -M_{fz}\,y/I_{Gz}$.

**On cherche.** La fonction $dU/dx$, l'énergie $U$ et la flèche $f$.

**Raisonnement.** Démonstration directe : on intègre la densité $w$ sur la section, puis la fonction obtenue le long du bras ; le théorème de Clapeyron donne la flèche.

:::: calcul Énergie de flexion du bras et flèche
- [3] Densité en un point de la section, en traction simple :

  $$w = \frac{\sigma_{xx}^2}{2E} = \frac{M_{fz}(x)^2\,y^2}{2\,E\,I_{Gz}^2}$$

- [3] On intègre sur la section ; seul $y^2$ varie, et $\int_S y^2\,dS = I_{Gz}$ par définition du moment quadratique :

  $$\frac{dU}{dx} = \int_S w\,dS = \frac{M_{fz}(x)^2}{2\,E\,I_{Gz}}$$

- [4] À l'encastrement, $M_{fz}(0) = -F\,L = -9{,}81 \times 10^6$ N·mm, d'où :

  $$\frac{dU}{dx}(0) = \frac{(9{,}81 \times 10^6)^2}{2 \times 210\,000 \times 1\,317 \times 10^4} \approx 17{,}4 \text{ N·mm/mm}$$

- [3] On intègre la fonction le long du bras ; une primitive de $(L - x)^2$ est $-(L - x)^3/3$ :

  $$U = \frac{F^2}{2\,E\,I_{Gz}}\int_0^L (L - x)^2\,dx = \frac{F^2}{2\,E\,I_{Gz}} \times \frac{L^3}{3}$$

- [4] On simplifie : $U = \frac{F^2 L^3}{6\,E\,I_{Gz}}$.
- [2] Application numérique :

  $$U = \frac{4\,905^2 \times 2\,000^3}{6 \times 210\,000 \times 1\,317 \times 10^4} \approx 11\,599 \text{ N·mm}$$

- [4] Clapeyron : $U = \frac{1}{2}F f$ ; on multiplie par 2 et on divise par $F$, non nul : $f = 2U/F$.
- [1] Résultat :

  $$U \approx 11\,599 \text{ N·mm} \approx 11{,}6 \text{ J} \qquad f = \frac{2U}{F} = \frac{F L^3}{3\,E\,I_{Gz}} \approx 4{,}73 \text{ mm}$$

::::

**Conclusion.** Le bras stocke $U \approx 11{,}6$ J ; la flèche du bout vaut $f \approx 4{,}73$ mm, exactement la formule $F L^3/(3\,E\,I_{Gz})$ du fil 2 (écart 0 %).

:::

```python run
FORCE = 4905.0       # N
LENGTH = 2000.0      # mm
E_MOD = 210000.0     # MPa
INERTIA = 1317e4     # mm^4, IPE 180
SLICES = 2000        # slices for the numerical integral
N_MM_PER_J = 1000.0  # N·mm in one joule


def energy_per_length(x):
    """dU/dx = Mfz(x)^2 / (2 E I), in N·mm/mm."""
    moment = -FORCE * (LENGTH - x)
    return moment ** 2 / (2 * E_MOD * INERTIA)


# midpoint rule along the arm
slice_width = LENGTH / SLICES
energy = slice_width * sum(energy_per_length((i + 0.5) * slice_width)
                           for i in range(SLICES))
exact = FORCE ** 2 * LENGTH ** 3 / (6 * E_MOD * INERTIA)
# Clapeyron: U = F f / 2
deflection = 2 * energy / FORCE
beam_formula = FORCE * LENGTH ** 3 / (3 * E_MOD * INERTIA)
gap = (deflection - beam_formula) / beam_formula * 100
print(f"dU/dx à l'encastrement = {energy_per_length(0):.1f} N·mm/mm")
print(f"U numérique = {energy:.0f} N·mm, U exacte = {exact:.0f} N·mm "
      f"= {exact / N_MM_PER_J:.1f} J")
print(f"flèche f = 2U/F = {deflection:.2f} mm")
print(f"formule du fil 2 : {beam_formula:.2f} mm, écart {abs(gap):.2f} %")
```

![Exercice 2, graphe exact de l'énergie de déformation par unité de longueur du bras IPE 180, dU/dx = Mfz(x)²/(2 E IGz), en N·mm/mm, de l'encastrement (x = 0) au bout (x = 2 000 mm) : 17,4 N·mm/mm à l'encastrement, 0 au bout ; l'aire sous la courbe est U = 11 599 N·mm, soit 11,6 J ; flèche 2U/F = 4,73 mm](img/ela-ex2.svg)

**Sur le graphe.**

- **Courbe bleue.** Une parabole : $dU/dx$ suit le carré du moment, de 17,4 N·mm/mm à l'encastrement à 0 au bout.
- **Aire bleue.** Elle vaut $U \approx 11\,599$ N·mm : les 7/8 sont stockés dans la première moitié du bras.
- **Interprétation.** L'énergie se loge là où le moment est grand ; c'est elle que les éléments finis rendent minimale.

## Exercice 3 — La rosette du poteau quand l'opérateur pousse (exercice pivot : des allongements mesurés à la contrainte de von Mises)

On remplace la rosette de l'exemple par une **rosette en delta** (jauges a, b, c à 0°, 60°, 120° de $\vec{x}$, vers $\vec{z}$), au même endroit. La rosette lit $\varepsilon_a = 230$, $\varepsilon_b = 14$ et $\varepsilon_c = -2$ µm/m.

L'opérateur pousse la charge avec $H = 0{,}05\,F \approx 245$ N, horizontalement, vers l'arrière de la figure, suivant $-\vec{z}$ dans le repère du poteau : c'est la poussée suivant $+\vec{z}$ du repère du bras du [cours de flexion déviée](../fil-3-composees/flexion-traction-deviee.md), car $\vec{z}_{\text{bras}} = -\vec{z}_{\text{poteau}}$.

![Montage de l'exercice pivot, à l'échelle : potence d'atelier vue de côté, poteau tube 150 × 150 × 8 de 3 m encastré au sol, bras IPE 180 de 2 m ; au bout, F = 4 905 N vers le bas et la poussée de l'opérateur H = 245 N (vers l'arrière, −z du poteau, soit +z du bras) ; rosette en delta collée à 500 mm du sol sur la face tendue, opposée au bras ; en encart, la face vue depuis −y, z vers la gauche : jauge a à 0° (axe x du poteau), b à 60°, c à 120°, θ compté de x vers z](img/ela-montage.svg)

1. Trouver $\varepsilon_{xx}$, $\varepsilon_{zz}$ et $\gamma_{xz}$ en résolvant le système des trois jauges.
2. En déduire $\sigma_{xx}$, $\sigma_{zz}$, $\sigma_{xz}$, puis les contraintes principales et la contrainte de von Mises.
3. Comparer à la RDM : flexion composée, plus la torsion du tube par un moment de valeur absolue $|M_t| = H\,L$, avec la formule de Bredt d'un tube mince fermé (admise ici), $\tau = |M_t|/(2\,\Omega\,e)$, où $\Omega = (150 - 8)^2$ mm² est l'aire enfermée par la ligne moyenne.

**Solution**

1. **Déformations.** $\varepsilon_{xx} = 230$ µm/m, $\varepsilon_{zz} \approx -68{,}7$ µm/m, $\gamma_{xz} \approx 18{,}5$ µm/m.
2. **Contraintes.** $\sigma_{xx} \approx 48{,}32$ MPa, $\sigma_{zz} \approx 0{,}08$ MPa, $\sigma_{xz} \approx 1{,}49$ MPa ; $\sigma_1 \approx 48{,}37$ MPa à 1,8° de $\vec{x}$ ; $\sigma_{\text{éq,VM}} \approx 48{,}35$ MPa.
3. **RDM.** $\sigma = 48{,}28$ MPa, $\tau = 1{,}52$ MPa, $\sigma_{\text{éq,VM}} = 48{,}36$ MPa : écart −0,005 % sur von Mises, −1,8 % sur $\tau$.

::: demonstration

**Données.** $\varepsilon_a = 230$, $\varepsilon_b = 14$, $\varepsilon_c = -2$ µm/m à 0°, 60°, 120° ; $E/(1 - \nu^2) \approx 230\,769$ MPa ; $G \approx 80\,769$ MPa ; $|M_t| = H\,L = 245{,}25 \times 2\,000 = 490\,500$ N·mm ; $\Omega = 142^2 = 20\,164$ mm², $e = 8$ mm.

**On cherche.** $\varepsilon_{xx}$, $\varepsilon_{zz}$, $\gamma_{xz}$, les contraintes, $\sigma_{\text{éq,VM}}$, puis l'écart avec la RDM.

**Raisonnement.** Démonstration directe : chaque jauge donne une équation linéaire $\varepsilon(\theta) = \varepsilon_{xx}\cos^2\theta + \varepsilon_{zz}\sin^2\theta + \gamma_{xz}\sin\theta\cos\theta$ ; on résout ce système de trois équations, puis on applique la loi de Hooke en contrainte plane.

:::: calcul Rosette en delta, contraintes et von Mises
- [3] Jauge a, $\theta = 0$ : $\cos^2 0 = 1$, $\sin 0 = 0$, donc $\varepsilon_{xx} = \varepsilon_a = 230$ µm/m.
- [3] Jauges b et c : $\cos^2 60° = \cos^2 120° = \frac{1}{4}$, $\sin^2 = \frac{3}{4}$, et $\sin\theta\cos\theta = \pm\frac{\sqrt{3}}{4}$ :

  $$\varepsilon_b = \frac{\varepsilon_{xx}}{4} + \frac{3\,\varepsilon_{zz}}{4} + \frac{\sqrt{3}}{4}\gamma_{xz} \qquad \varepsilon_c = \frac{\varepsilon_{xx}}{4} + \frac{3\,\varepsilon_{zz}}{4} - \frac{\sqrt{3}}{4}\gamma_{xz}$$

- [4] On ajoute les deux équations, $\varepsilon_b + \varepsilon_c = \varepsilon_{xx}/2 + 3\,\varepsilon_{zz}/2$, puis on isole $\varepsilon_{zz}$ :

  $$\varepsilon_{zz} = \frac{2(\varepsilon_b + \varepsilon_c) - \varepsilon_a}{3} = \frac{24 - 230}{3} \approx -68{,}67 \text{ µm/m}$$

- [4] On les retranche, $\varepsilon_b - \varepsilon_c = (\sqrt{3}/2)\,\gamma_{xz}$, puis on isole $\gamma_{xz}$ :

  $$\gamma_{xz} = \frac{2(\varepsilon_b - \varepsilon_c)}{\sqrt{3}} = \frac{2 \times 16}{\sqrt{3}} \approx 18{,}48 \text{ µm/m}$$

- [3] Loi de Hooke en contrainte plane, $\sigma_{xx} = E/(1 - \nu^2) \times (\varepsilon_{xx} + \nu\,\varepsilon_{zz})$ et $\sigma_{xz} = G\,\gamma_{xz}$ :

  $$\sigma_{xx} = 230\,769 \times (230 - 20{,}6) \times 10^{-6} \approx 48{,}32 \text{ MPa} \qquad \sigma_{xz} = 80\,769 \times 18{,}48 \times 10^{-6} \approx 1{,}49 \text{ MPa}$$

- [4] Et $\sigma_{zz} = E/(1 - \nu^2) \times (\varepsilon_{zz} + \nu\,\varepsilon_{xx}) = 230\,769 \times (-68{,}67 + 69{,}0) \times 10^{-6} \approx 0{,}08$ MPa.
- [3] Contraintes principales par le cercle de Mohr du fil 3 : centre d'abscisse $\sigma_m = (\sigma_{xx} + \sigma_{zz})/2$, rayon $R = \sqrt{((\sigma_{xx} - \sigma_{zz})/2)^2 + \sigma_{xz}^2}$ ; $\sigma_1 = \sigma_m + R$ et $\sigma_2 = \sigma_m - R$.
- [4] Application numérique :

  $$\sigma_m = \frac{48{,}32 + 0{,}08}{2} = 24{,}20 \text{ MPa} \qquad R = \sqrt{24{,}12^2 + 1{,}49^2} \approx 24{,}17 \text{ MPa}$$

- [3] D'où $\sigma_1 \approx 48{,}37$ MPa et $\sigma_2 \approx 0{,}03$ MPa.
- [4] Direction : $\tan 2\theta_p = 2\,\sigma_{xz}/(\sigma_{xx} - \sigma_{zz}) = 2 \times 1{,}49/48{,}24 \approx 0{,}062$, donc $\theta_p \approx 1{,}8°$.
- [3] Von Mises en contrainte plane :

  $$\sigma_{\text{éq,VM}} = \sqrt{48{,}32^2 + 0{,}08^2 - 48{,}32 \times 0{,}08 + 3 \times 1{,}49^2} \approx 48{,}35 \text{ MPa}$$

- [3] RDM, formule de Bredt :

  $$\tau = \frac{|M_t|}{2\,\Omega\,e} = \frac{490\,500}{2 \times 20\,164 \times 8} \approx 1{,}52 \text{ MPa}$$

- [4] Signe : le bras va suivant $\vec{y}$ du poteau ($\vec{x}$ vers le haut, $\vec{y}$ vers le bras). De $G$ au point de charge, le vecteur vaut $d\,\vec{x} + L\,\vec{y}$, avec $d$ la hauteur du bras au-dessus de la coupe ; sa partie $d\,\vec{x}$, parallèle à l'axe, ne donne aucun moment autour de $\vec{x}$, donc $M_t = (L\,\vec{y} \wedge (-H\,\vec{z})) \cdot \vec{x} = -H\,L$ : négatif, de valeur absolue $H\,L$.
- [4] Sur la facette de normale $+\vec{x}$, un $M_t$ positif donne en un point $P$ une contrainte suivant $\vec{x} \wedge \vec{u}$, où $\vec{u}$ est le vecteur unitaire de $G$ vers $P$ ; ici $M_t < 0$ et, à la rosette, $\vec{u} = -\vec{y}$ ($y = -75$ mm), d'où le sens $-\vec{x} \wedge (-\vec{y}) = +\vec{z}$ : $\sigma_{xz,\text{RDM}} = +\tau \approx 1{,}52$ MPa, du même signe que la mesure.
- [4] À mi-largeur de la face, $H$ ne fléchit pas le poteau ($z = 0$ est sur l'axe neutre de cette flexion) ; l'effort tranchant $H$ ajoute 0,12 MPa au plus, négligé.
- [1] Résultat :

  $$\sigma_{\text{éq,VM}} \approx 48{,}35 \text{ MPa} \qquad \sigma_{\text{éq,VM,RDM}} = \sqrt{48{,}28^2 + 3 \times 1{,}52^2} \approx 48{,}36 \text{ MPa}$$

::::

**Conclusion.** La rosette donne $\sigma_{xx} \approx 48{,}32$ MPa, $\sigma_{xz} \approx 1{,}49$ MPa et $\sigma_{\text{éq,VM}} \approx 48{,}35$ MPa ; la RDM donne 48,36 MPa, soit un écart de −0,005 %.

:::

```python run
import math

E_MOD = 210000.0       # MPa
NU = 0.3
READINGS = (230e-6, 14e-6, -2e-6)   # gauges a, b, c
ANGLES = (0.0, 60.0, 120.0)         # degrees from x towards z
FORCE = 4905.0         # N
PUSH_RATIO = 0.05      # operator push H = 0.05 F
ARM = 2000.0           # mm
SIDE = 150.0           # mm, tube 150 x 150 x 8
WALL = 8.0             # mm
AREA = 4480.0          # mm²
INERTIA = 1490e4       # mm^4
MICRO = 1e6            # strain to µm/m
SINGULAR_RATIO = 1e-12  # pivot below this share of the largest term


def solve_gauss(matrix, rhs):
    """Solve matrix · x = rhs: Gauss elimination with partial pivoting."""
    size = len(rhs)
    rows = [line[:] + [value] for line, value in zip(matrix, rhs)]
    largest = max(abs(value) for line in matrix for value in line)
    for pivot_col in range(size):
        # pivot: the row with the largest term in this column
        pivot = max(range(pivot_col, size),
                    key=lambda row: abs(rows[row][pivot_col]))
        if abs(rows[pivot][pivot_col]) <= SINGULAR_RATIO * largest:
            raise ValueError("matrice singulière : appuis insuffisants")
        rows[pivot_col], rows[pivot] = rows[pivot], rows[pivot_col]
        for row in range(pivot_col + 1, size):
            factor = rows[row][pivot_col] / rows[pivot_col][pivot_col]
            for col in range(pivot_col, size + 1):
                rows[row][col] -= factor * rows[pivot_col][col]
    # back substitution, from the last unknown to the first
    solution = [0.0] * size
    for row in reversed(range(size)):
        known = sum(rows[row][col] * solution[col]
                    for col in range(row + 1, size))
        solution[row] = (rows[row][size] - known) / rows[row][row]
    return solution


# one equation per gauge:
# eps(theta) = eps_xx cos² + eps_zz sin² + gamma_xz sin cos
rows = []
for angle in ANGLES:
    theta = math.radians(angle)
    rows.append([math.cos(theta) ** 2, math.sin(theta) ** 2,
                 math.sin(theta) * math.cos(theta)])
eps_xx, eps_zz, gamma_xz = solve_gauss(rows, list(READINGS))

# plane stress Hooke law
plane_modulus = E_MOD / (1 - NU ** 2)
shear_modulus = E_MOD / (2 * (1 + NU))
sig_xx = plane_modulus * (eps_xx + NU * eps_zz)
sig_zz = plane_modulus * (eps_zz + NU * eps_xx)
sig_xz = shear_modulus * gamma_xz

# Mohr circle, then von Mises
centre = (sig_xx + sig_zz) / 2
radius = math.hypot((sig_xx - sig_zz) / 2, sig_xz)
sigma_1 = centre + radius
theta_p = math.degrees(math.atan2(2 * sig_xz, sig_xx - sig_zz)) / 2
von_mises = math.sqrt(sig_xx ** 2 + sig_zz ** 2 - sig_xx * sig_zz
                      + 3 * sig_xz ** 2)

# beam theory (thread 3) plus Bredt torsion of the thin tube
push = PUSH_RATIO * FORCE
enclosed_area = (SIDE - WALL) ** 2    # mm², inside the mid-line
sig_rdm = -FORCE / AREA + FORCE * ARM * (SIDE / 2) / INERTIA
tau_rdm = push * ARM / (2 * enclosed_area * WALL)
von_mises_rdm = math.sqrt(sig_rdm ** 2 + 3 * tau_rdm ** 2)
gap_von_mises = (von_mises - von_mises_rdm) / von_mises_rdm * 100
gap_tau = (sig_xz - tau_rdm) / tau_rdm * 100

print(f"eps_xx = {eps_xx * MICRO:.1f}, eps_zz = {eps_zz * MICRO:.2f}, "
      f"gamma_xz = {gamma_xz * MICRO:.2f} µm/m")
print(f"sigma_xx = {sig_xx:.2f}, sigma_zz = {sig_zz:.2f}, "
      f"sigma_xz = {sig_xz:.2f} MPa")
print(f"sigma1 = {sigma_1:.2f} MPa à {theta_p:.1f}° de x")
print(f"von Mises mesuré = {von_mises:.2f} MPa")
print(f"RDM : sigma = {sig_rdm:.2f}, tau = {tau_rdm:.2f}, "
      f"von Mises = {von_mises_rdm:.2f} MPa")
print(f"écart von Mises = {gap_von_mises:.3f} %")
print(f"écart tau = {gap_tau:.1f} %")
```

![Exercice pivot, cercle de Mohr exact des déformations de la face tendue du poteau, ε (µm/m) vers la droite et γ/2 (µm/m) vers le haut, même échelle : centre 80,7 µm/m, rayon 149,6 µm/m ; point A de la jauge a (230 ; 9,2), B de la jauge b (14 ; −133,9) à 120° de A en sens horaire, C de la jauge c (−2 ; 124,7) à 240° ; déformations principales ε1 = 230,3 et ε2 = −69,0 µm/m](img/ela-mohr-ex3.svg)

**Sur le graphe.**

- **Cercle bleu.** C'est le cercle de Mohr des déformations, avec la convention du fil 3 : $\varepsilon$ à la place de $\sigma$, $\gamma/2$ à la place de $\tau$.
- **Points A, B, C.** Les trois jauges, à 120° l'une de l'autre sur le cercle pour 60° sur la pièce : l'angle est doublé.
- **Points rouges.** Les déformations principales, 230,3 et −69,0 µm/m : presque celles de l'exemple, car la torsion est petite.
- **Interprétation.** A est à peine au-dessus de l'axe : $\gamma_{xz}/2 = 9{,}2$ µm/m révèle la torsion de 1,5 MPa.

**Décision : la rosette mesure la torsion de 1,5 MPa due à la poussée, à 2 % près ; von Mises ne gagne que 0,07 MPa. Le poteau 150 × 150 × 8 reste à 48,4 MPa pour $R_{pe} = 78{,}3$ MPa : on garde le tube.**

# Ce qu'il faut retenir

- En un point, deux tenseurs symétriques à six composantes : $\boldsymbol{\sigma}$ (MPa) et $\boldsymbol{\varepsilon}$ (sans unité).
- Les déformations sont les dérivées du déplacement, en petits déplacements :
  - $\boldsymbol{\varepsilon_{xx} = \frac{\partial u}{\partial x} \qquad \gamma_{xy} = 2\varepsilon_{xy} = \frac{\partial u}{\partial y} + \frac{\partial v}{\partial x}}$
- Loi de Hooke d'un matériau isotrope, deux constantes :
  - $\boldsymbol{\boldsymbol{\sigma} = \lambda\operatorname{tr}(\boldsymbol{\varepsilon})\boldsymbol{I} + 2\mu\boldsymbol{\varepsilon}}$
  - $\boldsymbol{\lambda = \frac{E\nu}{(1 + \nu)(1 - 2\nu)} \qquad \mu = G = \frac{E}{2(1 + \nu)}}$
- Contrainte plane (surface libre, plaque mince) :
  - $\boldsymbol{\sigma_{xx} = \frac{E}{1 - \nu^2}\left(\varepsilon_{xx} + \nu\,\varepsilon_{yy}\right)}$
- Rosette rectangulaire (jauges à 0°, 45°, 90°) :
  - $\boldsymbol{\varepsilon_{xx} = \varepsilon_a \qquad \varepsilon_{yy} = \varepsilon_c \qquad \gamma_{xy} = 2\varepsilon_b - \varepsilon_a - \varepsilon_c}$
- Équilibre local et bord chargé :
  - $\boldsymbol{\operatorname{div}\boldsymbol{\sigma} + \vec{f} = \vec{0} \qquad \boldsymbol{\sigma}\,\vec{n} = \vec{t}_d}$
- Énergie de déformation par unité de volume :
  - $\boldsymbol{w = \frac{1}{2}\,\boldsymbol{\sigma} : \boldsymbol{\varepsilon}}$
- Poteau 150 × 150 × 8 : la rosette retrouve 48,3 MPa de flexion composée, à 0,03 % de la RDM.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Passer des déplacements aux déformations | $\varepsilon_{xx} = \partial u/\partial x$, $\gamma_{xy} = \partial u/\partial y + \partial v/\partial x$ | Les formules |
| Passer des déformations aux contraintes | $\boldsymbol{\sigma} = \lambda\operatorname{tr}(\boldsymbol{\varepsilon})\boldsymbol{I} + 2\mu\boldsymbol{\varepsilon}$ | Exercice 1 |
| Calculer une surface libre ou une plaque mince | contrainte plane, $[D] = \frac{E}{1 - \nu^2}(\dots)$ | Exemple travaillé |
| Dépouiller une rosette | $\varepsilon(\theta)$ en $2\theta$, système de trois jauges | Exercice 3 |
| Vérifier un champ de contraintes | $\operatorname{div}\boldsymbol{\sigma} + \vec{f} = \vec{0}$, $\boldsymbol{\sigma}\vec{n} = \vec{t}_d$ | Les formules |
| Calculer l'énergie stockée | $w = \frac{1}{2}\boldsymbol{\sigma} : \boldsymbol{\varepsilon}$, $U = \int w\,dV$ | Exercice 2 |
| Conclure sur la résistance | $\sigma_{\text{éq,VM}} \leq R_{pe}$ | Exercice 3 |

# Ressources et liens

- [YouTube — loi de Hooke généralisée, élasticité linéaire](https://www.youtube.com/results?search_query=loi+de+hooke+g%C3%A9n%C3%A9ralis%C3%A9e+%C3%A9lasticit%C3%A9+lin%C3%A9aire)
- [YouTube — rosette de jauges de déformation, dépouillement](https://www.youtube.com/results?search_query=rosette+jauges+de+d%C3%A9formation+extensom%C3%A9trie)
- [YouTube — tenseur des déformations, petites perturbations](https://www.youtube.com/results?search_query=tenseur+des+d%C3%A9formations+petites+perturbations)
- [Murray Steel Products — tubes carrés finis à chaud EN 10210 (150 × 150 × 8 : S = 44,8 cm², I = 1 490 cm⁴, Wt = 291 cm³)](https://www.murraysteelproducts.com/offers/structural/hot-finished-square-hollow-sections)
- [France compétences — fiche RNCP38682, master Mécanique](https://www.francecompetences.fr/recherche/rncp/38682/)
- [code_aster — documentation de référence (EDF)](https://code-aster.org/)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
