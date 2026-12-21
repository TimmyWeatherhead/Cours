---
id: Timmy-RDM-ELF-EFIN-003
titre: Éléments finis de poutre, fonctions d'Hermite et matrice de rigidité
niveau: expert
classe: BAC+4
tags: [master, BC05, éléments finis, poutre d'Euler-Bernoulli, fonctions d'Hermite, matrice de rigidité, charges nodales équivalentes, portique, potence]
ordre: 3
resume: Un élément fini de poutre a deux nœuds et, à chaque nœud, un déplacement v et une rotation θ. Entre les nœuds, la déformée est un polynôme de degré 3 écrit avec les fonctions d'Hermite ; l'énergie de flexion donne la matrice de rigidité 4×4, et le travail d'une charge répartie donne les charges nodales équivalentes. Un seul élément retrouve exactement la flèche 4,73 mm du bras IPE 180 ; deux éléments de portique retrouvent les 23,56 mm de la potence complète calculés par Castigliano.
---

> **Fil rouge 6 (élasticité et éléments finis)** · **Vient de** : [éléments finis de barre](elements-finis-barres.md), [déformée et flèche](../fil-2-flexion/deformee-fleche.md) (fil 2), [énergie, Castigliano et Ménabréa](../fil-4-stabilite-energie/energie-castigliano-menabrea.md) (fil 4) · **Sert à** : [vibrations des poutres](vibrations-poutres.md), calcul des structures en bureau d'études

> **Programme officiel** · Master Mécanique, fiche nationale RNCP38682 (France compétences) · bloc RNCP38682BC05 « Résoudre des problèmes complexes en mobilisant les concepts fondamentaux de mécanique » (compétence « Dimensionner ou modéliser tout ou partie de systèmes mécaniques et énergétiques en mettant en place les méthodes analytiques ou numériques adaptées » : méthode des éléments finis, élément de poutre d'Euler-Bernoulli, fonctions de forme, matrice de rigidité, assemblage, conditions aux limites)

# Ce que la notion représente

## Une barre ne plie pas : il faut une poutre

Dans le cours sur les [éléments finis de barre](elements-finis-barres.md), chaque élément ne porte qu'un effort normal : ses nœuds n'ont que des déplacements. Le bras de la potence, lui, est une console : il **fléchit**. Sa section au bout descend et tourne.

Un **élément fini de poutre** garde donc, à chaque nœud, deux inconnues : le **déplacement transversal** $v$ et la **rotation** $\theta$ de la section. On les appelle les **degrés de liberté** du nœud.

::: facile
Une barre est seulement tirée ou poussée.
Une poutre plie.
Au bout du bras, la section descend et tourne.
Chaque nœud a donc 2 inconnues : $v$ et $\theta$.
Un élément de poutre a 2 nœuds, donc 4 inconnues.
:::

## Entre deux nœuds, la déformée est un polynôme de degré 3

Entre deux nœuds sans charge, l'effort tranchant est constant et le moment fléchissant varie comme une droite. Le cours sur la [déformée](../fil-2-flexion/deformee-fleche.md) intègre deux fois $E\,I_{Gz}\,y'' = M_{fz}$ : la déformée est alors un **polynôme de degré 3**.

Un polynôme de degré 3 a quatre coefficients, autant que les quatre degrés de liberté. On l'écrit avec les **fonctions de forme d'Hermite** : chacune vaut 1 pour un degré de liberté et 0 pour les trois autres.

::: facile
Sans charge entre les nœuds, la poutre se courbe comme un polynôme de degré 3.
Ce polynôme a 4 coefficients.
On a justement 4 inconnues aux nœuds.
Les 4 inconnues fixent donc toute la déformée.
:::

## La rigidité vient de l'énergie

Le cours sur l'[énergie de déformation](../fil-4-stabilite-energie/energie-castigliano-menabrea.md) donne l'énergie de flexion, $U = \int M_{fz}^2 / (2\,E\,I_{Gz})\,dx$. Avec la déformée d'Hermite, $U$ devient une fonction des quatre degrés de liberté.

Au fil 4, le théorème de Castigliano dérive l'énergie par rapport à une force et donne un déplacement, $\delta_i = \partial U / \partial F_i$. Ici, on fait l'inverse : $U$ est écrite avec les déplacements, et sa dérivée par rapport à un déplacement nodal donne l'effort au même nœud, $F_i = \partial U / \partial u_i$. C'est le **premier théorème de Castigliano**.

Ces dérivées forment la **matrice de rigidité** $[K]$, qui relie les déplacements nodaux $\{U\}$ aux efforts nodaux $\{F\}$ par $[K]\{U\} = \{F\}$.

::: facile
La déformée donne l'énergie de flexion.
L'énergie dépend des 4 inconnues.
En la dérivant, on obtient les efforts aux nœuds.
Le tableau qui relie efforts et déplacements, c'est la matrice de rigidité.
:::

```mermaid
flowchart TB
    A["Nœuds 1 et 2 :<br/>v et θ"] --> B["Déformée de degré 3 :<br/>fonctions d'Hermite"]
    B --> C["Énergie de flexion<br/>U = ½ {U}ᵀ[K]{U}"]
    C --> D["Matrice [K] 4×4"]
    D --> E["Assemblage,<br/>conditions aux limites"]
    E --> F["[K]{U} = {F} :<br/>flèche, rotation"]
    F --> G["Moments, réactions,<br/>comparaison à la RDM"]
```

> **À retenir** : un élément de poutre a deux nœuds et quatre degrés de liberté $(v_1, \theta_1, v_2, \theta_2)$ ; ses fonctions d'Hermite contiennent la solution exacte d'une poutre sans charge entre les nœuds, donc **la méthode retrouve exactement aux nœuds la flèche et la rotation de la RDM**.

# Les formules

## Les fonctions de forme d'Hermite

Un élément de longueur $\ell$ va du nœud 1 ($x = 0$) au nœud 2 ($x = \ell$). On pose $\xi = x/\ell$. La déformée $v(x)$, notée $y(x)$ au fil 2, s'écrit avec les quatre degrés de liberté :

$$v(x) = N_1\,v_1 + N_2\,\theta_1 + N_3\,v_2 + N_4\,\theta_2 = [N]\{u_e\}$$

Les quatre fonctions de forme d'Hermite valent :

$$N_1 = 1 - 3\xi^2 + 2\xi^3 \qquad N_2 = \ell\,(\xi - 2\xi^2 + \xi^3) \qquad N_3 = 3\xi^2 - 2\xi^3 \qquad N_4 = \ell\,(-\xi^2 + \xi^3)$$

Conventions : $v$ est compté positif selon $\vec{y}$ (vers le haut), $\theta = dv/dx$ positif en sens trigonométrique (autour de $\vec{z}$, vers le lecteur) ; $v$ en mm, $\theta$ en rad.

**Ce que cela représente.**

- **Données.** Bras de la potence, un seul élément, $\ell = L = 2\,000$ mm ; au nœud 2, $v_2 = -4{,}73$ mm et $\theta_2 = -3{,}55 \times 10^{-3}$ rad ; nœud 1 encastré, $v_1 = \theta_1 = 0$.
- **Méthode.** À mi-longueur, $\xi = 1/2$, donc $N_3 = 1/2$ et $N_4 = -\ell/8$ ; avec $v_1 = \theta_1 = 0$, il reste $v(L/2) = N_3\,v_2 + N_4\,\theta_2$ :

  $$v(L/2) = \frac{v_2}{2} - \frac{\ell\,\theta_2}{8} = \frac{1}{2} \times (-4{,}73) - \frac{2\,000}{8} \times (-3{,}55 \times 10^{-3})$$

- **Résultat.** $v(L/2) \approx -2{,}365 + 0{,}887 \approx -1{,}48$ mm, la valeur du fil 2 à mi-longueur.
- **Interprétation.** Avec les deux valeurs du bout, les fonctions d'Hermite redonnent toute la déformée, car la solution exacte est un polynôme de degré 3.

![Fonctions de forme d'Hermite de l'élément de poutre, graphes exacts en fonction de ξ = x/ℓ de 0 à 1 : N₁ = 1 − 3ξ² + 2ξ³ (bleu) vaut 1 au nœud 1 et 0 au nœud 2 ; N₃ = 3ξ² − 2ξ³ (orange) fait l'inverse ; N₂/ℓ = ξ − 2ξ² + ξ³ (vert) et N₄/ℓ = −ξ² + ξ³ (violet) sont nulles aux deux nœuds, de pente 1 en un nœud et 0 à l'autre ; maximum de N₂/ℓ : 0,148 en ξ = 1/3 ; minimum de N₄/ℓ : −0,148 en ξ = 2/3](img/efp-hermite.svg)

**Sur le graphe.**

- **Courbes bleue et orange.** $N_1$ et $N_3$ passent de 1 à 0, ou de 0 à 1, avec une tangente horizontale aux deux nœuds : elles déplacent un nœud sans le faire tourner.
- **Courbes verte et violette.** $N_2/\ell$ et $N_4/\ell$ sont nulles aux nœuds : elles font tourner un nœud sans le déplacer.
- **Interprétation.** Chaque fonction « allume » un seul degré de liberté ; la déformée est leur somme pondérée.

::: demonstration

**Données.** Élément de poutre de longueur $\ell$, sans charge entre ses nœuds ; degrés de liberté $v_1 = v(0)$, $\theta_1 = v'(0)$, $v_2 = v(\ell)$, $\theta_2 = v'(\ell)$.

**On cherche.** Les fonctions $N_1, \dots, N_4$ telles que $v = N_1 v_1 + N_2 \theta_1 + N_3 v_2 + N_4 \theta_2$.

**Raisonnement.** Démonstration directe : sans charge, $M_{fz}$ est une fonction affine de $x$, donc $v$ est un polynôme de degré 3 ; on calcule ses quatre coefficients avec les quatre conditions aux nœuds.

:::: calcul Fonctions de forme d'Hermite
- [3] Sans charge répartie, $dT_y/dx = 0$ et $dM_{fz}/dx = -T_y$ : $M_{fz}$ est affine. L'équation $E\,I_{Gz}\,v'' = M_{fz}$, intégrée deux fois, donne un polynôme de degré 3, écrit en $\xi = x/\ell$ :

  $$v = a_0 + a_1\,\xi + a_2\,\xi^2 + a_3\,\xi^3$$

- [4] Dérivée d'une composée : $dv/dx = (dv/d\xi)\,(d\xi/dx)$ avec $d\xi/dx = 1/\ell$, donc $v' = (a_1 + 2 a_2 \xi + 3 a_3 \xi^2)/\ell$.
- [3] En $\xi = 0$ : $v(0) = a_0 = v_1$ et $v'(0) = a_1/\ell = \theta_1$, donc $a_1 = \ell\,\theta_1$.
- [4] En $\xi = 1$, la déformée vaut $v(\ell) = a_0 + a_1 + a_2 + a_3 = v_2$ et la pente vaut $v'(\ell) = (a_1 + 2 a_2 + 3 a_3)/\ell = \theta_2$ ; on remplace $a_0$ par $v_1$ et $a_1$ par $\ell\,\theta_1$.
- [3] Il reste deux équations à deux inconnues $a_2$, $a_3$ :

  $$a_2 + a_3 = v_2 - v_1 - \ell\,\theta_1 \qquad 2 a_2 + 3 a_3 = \ell\,\theta_2 - \ell\,\theta_1$$

- [4] On retranche deux fois la première équation à la seconde : $a_3 = \ell\,\theta_2 - \ell\,\theta_1 - 2 (v_2 - v_1 - \ell\,\theta_1) = 2 v_1 - 2 v_2 + \ell\,\theta_1 + \ell\,\theta_2$.
- [4] On reporte dans la première : $a_2 = v_2 - v_1 - \ell\,\theta_1 - a_3 = -3 v_1 + 3 v_2 - 2\ell\,\theta_1 - \ell\,\theta_2$.
- [3] On remplace les quatre coefficients dans $v$ :

  $$v = v_1 + \ell\,\theta_1\,\xi + (-3 v_1 + 3 v_2 - 2\ell\,\theta_1 - \ell\,\theta_2)\,\xi^2 + (2 v_1 - 2 v_2 + \ell\,\theta_1 + \ell\,\theta_2)\,\xi^3$$

- [4] On range les termes selon $v_1$, $\theta_1$, $v_2$, $\theta_2$. Coefficient de $v_1$ : $1 - 3\xi^2 + 2\xi^3$. Coefficient de $\theta_1$ : $\ell\,\xi - 2\ell\,\xi^2 + \ell\,\xi^3$.
- [4] Coefficient de $v_2$ : $3\xi^2 - 2\xi^3$. Coefficient de $\theta_2$ : $-\ell\,\xi^2 + \ell\,\xi^3$.
- [1] Résultat :

  $$N_1 = 1 - 3\xi^2 + 2\xi^3 \qquad N_2 = \ell\,(\xi - 2\xi^2 + \xi^3) \qquad N_3 = 3\xi^2 - 2\xi^3 \qquad N_4 = \ell\,(-\xi^2 + \xi^3)$$

::::

**Conclusion.** Les fonctions d'Hermite sont des polynômes de degré 3 en $\xi = x/\ell$ ; $N_1$ et $N_3$ sont sans unité, $N_2$ et $N_4$ sont en mm (elles multiplient une rotation en rad).

:::

## La matrice de rigidité de l'élément de poutre

L'élément porte, à ses nœuds, les efforts $F_1, M_1, F_2, M_2$ (forces selon $\vec{y}$ en N, moments autour de $\vec{z}$ en N·mm), comptés positifs dans les mêmes sens que $v$ et $\theta$. Ils sont reliés aux degrés de liberté par $[K_e]\{u_e\} = \{f_e\}$, avec :

$$[K_e] = \frac{E\,I_{Gz}}{\ell^3} \begin{bmatrix} 12 & 6\ell & -12 & 6\ell \\ 6\ell & 4\ell^2 & -6\ell & 2\ell^2 \\ -12 & -6\ell & 12 & -6\ell \\ 6\ell & 2\ell^2 & -6\ell & 4\ell^2 \end{bmatrix}$$

**Ce que cela représente.**

- **Données.** Bras IPE 180, un seul élément : $E\,I_{Gz} = 2{,}766 \times 10^{12}$ N·mm², $\ell = 2\,000$ mm.
- **Méthode.** Le facteur commun et les termes de la matrice :

  $$\frac{E\,I_{Gz}}{\ell^3} = \frac{2{,}766 \times 10^{12}}{2\,000^3} \approx 345{,}7 \text{ N/mm}$$

- **Résultat.** $12\,E I_{Gz}/\ell^3 \approx 4\,149$ N/mm, $6\,E I_{Gz}/\ell^2 \approx 4{,}149 \times 10^6$ N, $4\,E I_{Gz}/\ell \approx 5{,}531 \times 10^9$ N·mm et $2\,E I_{Gz}/\ell \approx 2{,}766 \times 10^9$ N·mm.
- **Interprétation.** Les termes n'ont pas la même unité : une force par mm de déplacement, une force par radian, un moment par radian. On garde N et mm partout.

![Élément fini de poutre (schéma), sens positifs. 1. Élément de poutre d'Euler-Bernoulli de longueur ℓ entre les nœuds 1 et 2, repère local (x', y') : à chaque nœud un déplacement v positif vers le haut (selon y') et une rotation θ = dv/dx positive en sens trigonométrique ; les efforts nodaux F et M ont les mêmes sens positifs. 2. Élément de portique : on ajoute le déplacement axial u selon x' ; le poteau a son repère local tourné de α = 90° par rapport au repère global (x, y), x' vers le haut et y' vers la gauche](img/efp-element.svg)

**Sur le schéma.**

- **Panneau 1.** Les flèches violettes et les arcs verts montrent les sens positifs, pas des charges réelles : $v_i$ et $F_i$ vers le haut, $\theta_i$ et $M_i$ en sens trigonométrique.
- **Panneau 2.** Le poteau garde le même élément, dans un repère local tourné de 90° : son $x'$ monte, son $y'$ part vers la gauche.
- **Interprétation.** Une matrice de rigidité n'a de sens qu'avec ses sens positifs : on les dessine avant de l'écrire.

::: demonstration

**Données.** Élément de longueur $\ell$, rigidité $E\,I_{Gz}$ constante, déformée $v = [N]\{u_e\}$ ; énergie de flexion $U = \int_0^\ell E\,I_{Gz}\,(v'')^2/2\,dx$, puisque $M_{fz} = E\,I_{Gz}\,v''$.

**On cherche.** La matrice $[K_e]$ telle que $U = \frac{1}{2}\{u_e\}^T[K_e]\{u_e\}$ et $[K_e]\{u_e\} = \{f_e\}$.

**Raisonnement.** Démonstration directe : on écrit $v''$ avec la matrice $[B]$ des dérivées secondes des fonctions de forme, on remplace dans l'énergie, puis on applique le théorème de Castigliano à chaque degré de liberté.

:::: calcul Matrice de rigidité de l'élément de poutre
- [3] On dérive deux fois chaque fonction de forme par rapport à $x$, avec $d\xi/dx = 1/\ell$ : chaque dérivation divise par $\ell$.

  $$[B] = \left[ \frac{12\xi - 6}{\ell^2} \quad \frac{6\xi - 4}{\ell} \quad \frac{6 - 12\xi}{\ell^2} \quad \frac{6\xi - 2}{\ell} \right]$$

- [4] Par exemple $N_1 = 1 - 3\xi^2 + 2\xi^3$ a pour dérivée seconde en $\xi$ la fonction $-6 + 12\xi$ ; on divise par $\ell^2$.
- [3] Alors $v'' = [B]\{u_e\}$, et le carré d'un scalaire s'écrit $(v'')^2 = \{u_e\}^T [B]^T [B] \{u_e\}$ :

  $$U = \frac{1}{2}\,\{u_e\}^T \left( \int_0^\ell E\,I_{Gz}\,[B]^T [B]\,dx \right) \{u_e\}$$

- [3] Le premier théorème de Castigliano dit que la dérivée de $U$ par rapport à un déplacement nodal est l'effort au même nœud ; pour une forme quadratique symétrique, $\partial U/\partial \{u_e\} = [K_e]\{u_e\}$, d'où :

  $$K_{ij} = E\,I_{Gz} \int_0^\ell B_i\,B_j\,dx = \frac{E\,I_{Gz}}{\ell^3}\,\ell^{p} \int_0^1 b_i\,b_j\,d\xi$$

- [4] Changement de variable $x = \ell\,\xi$, $dx = \ell\,d\xi$ ; $b_i$ est le numérateur de $B_i$ et $p$ compte les facteurs $\ell$ qu'il reste ($p = 0$, 1 ou 2).
- [4] Terme $K_{11}$ : $(12\xi - 6)^2 = 144\xi^2 - 144\xi + 36$, de primitive $48\xi^3 - 72\xi^2 + 36\xi$, qui vaut $48 - 72 + 36 = 12$ en 1 et 0 en 0 ; donc $K_{11} = 12\,E I_{Gz}/\ell^3$.
- [4] Terme $K_{12}$ : $(12\xi - 6)(6\xi - 4) = 72\xi^2 - 84\xi + 24$, d'intégrale $24 - 42 + 24 = 6$ ; donc $K_{12} = 6\,E I_{Gz}/\ell^2$.
- [4] Terme $K_{22}$ : $(6\xi - 4)^2 = 36\xi^2 - 48\xi + 16$, d'intégrale $12 - 24 + 16 = 4$ ; donc $K_{22} = 4\,E I_{Gz}/\ell$. De même, $(6\xi - 4)(6\xi - 2)$ donne $K_{24} = 2\,E I_{Gz}/\ell$.
- [4] Terme $K_{14}$ : $(12\xi - 6)(6\xi - 2) = 72\xi^2 - 60\xi + 12$, d'intégrale $24 - 30 + 12 = 6$ ; donc $K_{14} = 6\,E I_{Gz}/\ell^2$. Terme $K_{44}$ : $(6\xi - 2)^2 = 36\xi^2 - 24\xi + 4$, d'intégrale $12 - 12 + 4 = 4$ ; donc $K_{44} = 4\,E I_{Gz}/\ell$.
- [3] Les autres termes viennent de la symétrie, $K_{ij} = K_{ji}$, et de l'équilibre de l'élément : $B_3 = -B_1$, donc la ligne 3 est l'opposée de la ligne 1, et les forces de chaque colonne ont une somme nulle.
- [1] Résultat :

  $$[K_e] = \frac{E\,I_{Gz}}{\ell^3} \begin{bmatrix} 12 & 6\ell & -12 & 6\ell \\ 6\ell & 4\ell^2 & -6\ell & 2\ell^2 \\ -12 & -6\ell & 12 & -6\ell \\ 6\ell & 2\ell^2 & -6\ell & 4\ell^2 \end{bmatrix}$$

::::

**Conclusion.** La matrice de rigidité de l'élément de poutre est symétrique, de facteur $E\,I_{Gz}/\ell^3$ en N/mm ; ses termes sont en N/mm, en N ou en N·mm selon qu'ils relient forces et déplacements, forces et rotations, ou moments et rotations.

:::

## Les charges nodales équivalentes

Une charge répartie $p(x)$ (N/mm, algébrique selon $\vec{y}$) agit entre les nœuds. On la remplace par les efforts nodaux qui fournissent le même travail dans tout déplacement $v = [N]\{u_e\}$ : $\{F_{\text{éq}}\} = \int_0^\ell [N]^T\,p\,dx$. Pour $p$ uniforme :

$$\{F_{\text{éq}}\} = \begin{Bmatrix} p\,\ell/2 \\ p\,\ell^2/12 \\ p\,\ell/2 \\ -p\,\ell^2/12 \end{Bmatrix}$$

**Ce que cela représente.**

- **Données.** Poids propre du bras IPE 180 : 18,8 kg/m (catalogue STAD), soit $q = 0{,}1844$ N/mm vers le bas, donc $p = -q$ ; $\ell = 2\,000$ mm.
- **Méthode.** On remplace $p$ par $-q$ :

  $$\frac{q\,\ell}{2} = \frac{0{,}1844 \times 2\,000}{2} \approx 184{,}4 \text{ N} \qquad \frac{q\,\ell^2}{12} = \frac{0{,}1844 \times 2\,000^2}{12} \approx 61\,476 \text{ N·mm}$$

- **Résultat.** $\{F_{\text{éq}}\} = \{-184{,}4 \text{ N} ; -61\,476 \text{ N·mm} ; -184{,}4 \text{ N} ; +61\,476 \text{ N·mm}\}$.
- **Interprétation.** La moitié du poids va à chaque nœud, comme on s'y attend, mais il faut aussi deux couples opposés : sans eux, la flèche est fausse (exercice 3).

::: demonstration

**Données.** Charge uniforme $p$ (N/mm) sur un élément de longueur $\ell$ ; fonctions d'Hermite $N_1, \dots, N_4$.

**On cherche.** Les efforts nodaux $F_i = \int_0^\ell p\,N_i\,dx$.

**Raisonnement.** Démonstration directe : le travail de $p$ dans le déplacement $v = \sum N_i u_i$ vaut $\sum u_i \int p\,N_i\,dx$ ; il est égal au travail des efforts nodaux $\sum F_i u_i$ pour tout $\{u_e\}$, d'où $F_i$.

:::: calcul Charges nodales équivalentes d'une charge uniforme
- [3] $p$ est constant : il sort de l'intégrale (linéarité), et $dx = \ell\,d\xi$, donc $F_i = p\,\ell \int_0^1 N_i\,d\xi$.
- [4] $\int_0^1 N_1\,d\xi = 1 - 1 + 1/2 = 1/2$, avec les primitives $\xi$, $\xi^3$ et $\xi^4/2$ de $1$, $3\xi^2$ et $2\xi^3$.
- [4] $\int_0^1 N_2\,d\xi = \ell\,(1/2 - 2/3 + 1/4) = \ell/12$, au dénominateur commun 12 : $(6 - 8 + 3)/12$.
- [4] $\int_0^1 N_3\,d\xi = 1 - 1/2 = 1/2$ et $\int_0^1 N_4\,d\xi = \ell\,(1/4 - 1/3) = -\ell/12$.
- [3] On multiplie chaque intégrale par $p\,\ell$.
- [1] Résultat :

  $$F_1 = F_3 = \frac{p\,\ell}{2} \qquad M_1 = \frac{p\,\ell^2}{12} \qquad M_2 = -\frac{p\,\ell^2}{12}$$

::::

**Conclusion.** Une charge uniforme $p$ équivaut à $p\,\ell/2$ (N) à chaque nœud et à deux couples $\pm p\,\ell^2/12$ (N·mm), opposés.

:::

## Revenir aux efforts : moment fléchissant et efforts aux nœuds

Une fois $\{U\}$ connu, on revient aux efforts de chaque élément. Le moment fléchissant interpolé et les efforts aux nœuds de l'élément valent :

$$M_{fz}(x) = E\,I_{Gz}\,[B]\{u_e\} \qquad \{f_e\} = [K_e]\{u_e\} - \{F_{\text{éq}}\}$$

Au nœud 1, $\{f_e\}$ donne l'action du nœud sur l'élément ; le [torseur de cohésion](../fil-1-bases/torseur-cohesion.md) en $x = 0$ en est l'opposé : $T_y(0) = -F_1$, $M_{fz}(0) = -M_1$. Au nœud 2, $T_y(\ell) = F_2$ et $M_{fz}(\ell) = M_2$.

**Ce que cela représente.**

- **Données.** Bras, un élément, $v_1 = \theta_1 = 0$, $v_2 = -F L^3/(3 E I_{Gz})$, $\theta_2 = -F L^2/(2 E I_{Gz})$, pas de charge répartie.
- **Méthode.** En $\xi = 0$, $[B] = [-6/\ell^2 \;\; -4/\ell \;\; 6/\ell^2 \;\; -2/\ell]$ :

  $$M_{fz}(0) = E\,I_{Gz} \left( \frac{6\,v_2}{L^2} - \frac{2\,\theta_2}{L} \right) = E\,I_{Gz} \left( -\frac{2\,F L}{E\,I_{Gz}} + \frac{F L}{E\,I_{Gz}} \right) = -2\,F L + F L$$

- **Résultat.** $M_{fz}(0) = -F\,L = -9{,}81$ kN·m, la valeur de la RDM à l'encastrement.
- **Interprétation.** Sans charge entre les nœuds, les deux chemins donnent le même moment. Avec une charge répartie, seul $\{f_e\}$ est exact aux nœuds (exercice 3).

## L'élément de portique et le changement de repère

Pour une structure en L, poteau et bras, on ajoute à chaque nœud le déplacement axial $u$ : six degrés de liberté par élément, $(u_1, v_1, \theta_1, u_2, v_2, \theta_2)$. La traction ajoute les termes $\pm E\,S/\ell$ entre $u_1$ et $u_2$, ceux de l'[élément de barre](elements-finis-barres.md). En repère local, avec $a = E\,S/\ell$ et $b = E\,I_{Gz}/\ell^3$ :

$$[K'_e] = \begin{bmatrix} a & 0 & 0 & -a & 0 & 0 \\ 0 & 12 b & 6 b \ell & 0 & -12 b & 6 b \ell \\ 0 & 6 b \ell & 4 b \ell^2 & 0 & -6 b \ell & 2 b \ell^2 \\ -a & 0 & 0 & a & 0 & 0 \\ 0 & -12 b & -6 b \ell & 0 & 12 b & -6 b \ell \\ 0 & 6 b \ell & 2 b \ell^2 & 0 & -6 b \ell & 4 b \ell^2 \end{bmatrix}$$

Un élément incliné de $\alpha$ passe en repère global par :

$$[K_e] = [T]^T\,[K'_e]\,[T] \qquad \begin{Bmatrix} u' \\ v' \\ \theta' \end{Bmatrix} = \begin{bmatrix} \cos\alpha & \sin\alpha & 0 \\ -\sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{bmatrix} \begin{Bmatrix} u \\ v \\ \theta \end{Bmatrix}$$

La matrice $[T]$ de taille 6 répète ce bloc $3 \times 3$ pour chaque nœud ; la rotation $\theta$ ne change pas, car $\vec{z}$ est commun aux deux repères.

**Ce que cela représente.**

- **Données.** Poteau de la potence, vertical : $\alpha = 90°$, donc $u' = v$ et $v' = -u$ ; tube 150 × 150 × 8, $E\,S_{\text{pot}}/H = 3{,}136 \times 10^5$ N/mm et $E\,I_{\text{pot}}/H^3 = 115{,}9$ N/mm.
- **Méthode.** Au nœud du haut, la flexion du poteau agit sur le déplacement horizontal $u$, la traction sur le déplacement vertical $v$ :

  $$K_{uu} = \frac{12\,E\,I_{\text{pot}}}{H^3} \qquad K_{u\theta} = \frac{6\,E\,I_{\text{pot}}}{H^2} \qquad K_{vv} = \frac{E\,S_{\text{pot}}}{H}$$

- **Résultat.** $K_{uu} = 12 \times 115{,}9 \approx 1\,391$ N/mm, contre $K_{vv} \approx 313\,600$ N/mm ; $K_{vv}/K_{uu} \approx 225$ : le poteau est 225 fois plus raide en compression qu'en flexion.
- **Interprétation.** Le signe de $K_{u\theta}$ s'inverse avec $v' = -u$ : on ne recopie jamais une matrice locale sans l'avoir tournée.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $v_i$, $\theta_i$ | déplacement transversal (mm) et rotation (rad) du nœud $i$ | bout du bras : $-4{,}73$ mm et $-3{,}55$ mrad |
| $u_i$ | déplacement axial du nœud $i$ (mm), élément de portique | tête du poteau : 14,11 mm vers la droite |
| $N_1, \dots, N_4$ | fonctions de forme d'Hermite | $N_3(1/2) = 1/2$, $N_4(1/2) = -\ell/8$ |
| $[B]$ | dérivées secondes des fonctions de forme (1/mm², 1/mm) | $M_{fz} = E I_{Gz} [B]\{u_e\}$ |
| $[K_e]$ | matrice de rigidité élémentaire | $12 E I_{Gz}/\ell^3 \approx 4\,149$ N/mm pour le bras |
| $\{F_{\text{éq}}\}$ | charges nodales équivalentes | poids propre : 184,4 N et 61 476 N·mm |
| $[T]$ | matrice de changement de repère | poteau : $\alpha = 90°$ |
| $\{U\}$, $\{F\}$, $[K]$ | déplacements, efforts et rigidité de la structure assemblée | potence : 9 degrés de liberté, 6 libres |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P1["Déformée et flèche<br/>(fil 2)"] --> N["Éléments finis<br/>de poutre"]
    P2["Énergie, Castigliano<br/>(fil 4)"] --> N
    P3["Éléments finis<br/>de barre"] --> N
    N --> S1["Vibrations<br/>des poutres"]
    N --> S2["Au-delà du linéaire :<br/>P-Δ, plasticité"]
    N --> S3["Calcul des structures<br/>en bureau d'études"]
```

Ce cours reprend la méthode des [éléments finis de barre](elements-finis-barres.md) (matrice élémentaire, tableau de localisation, conditions aux limites, résolution) et l'applique à la flexion. Les résultats se comparent à la [déformée et la flèche](../fil-2-flexion/deformee-fleche.md) du bras (4,73 mm, 3,55 mrad).

La matrice de rigidité vient de l'énergie de flexion et du théorème de [Castigliano](../fil-4-stabilite-energie/energie-castigliano-menabrea.md) ; le portique poteau + bras retrouve les 23,56 mm de la potence complète.

La suite ajoute la matrice de masse pour les [vibrations des poutres](vibrations-poutres.md), puis la non-linéarité géométrique dans le cours [au-delà du linéaire](au-dela-lineaire.md).

# Exemple travaillé

**Le bras de la potence est une console de $L = 2$ m en IPE 180, encastrée en A en haut du poteau (supposé rigide). Le palan exerce $F = 4\,905$ N vers le bas au bout B. Calculer par éléments finis, avec un seul élément, la flèche et la rotation au bout, puis les réactions.**

Hypothèses du modèle : petits déplacements, acier élastique linéaire, poutre d'Euler-Bernoulli (cisaillement négligé, 2,3 % de la flèche d'après le cours sur l'[énergie](../fil-4-stabilite-energie/energie-castigliano-menabrea.md)), unités N et mm, donc MPa.

![Exemple travaillé, bras de la potence à l'échelle (même échelle sur x et y) : console IPE 180 de L = 2 m maillée par un seul élément (carré 1) entre le nœud 1, en A, encastré en haut du poteau (v₁ = θ₁ = 0), et le nœud 2, en B, au bout ; inconnues v₂ et θ₂ (sens positifs en violet : vers le haut, sens trigonométrique) ; charge F = 4 905 N vers le bas au nœud 2 (sens réel)](img/efp-maillage-ex.svg)

**Étape 1, discrétiser.** Un élément, nœud 1 en A ($x = 0$), nœud 2 en B ($x = L$). Quatre degrés de liberté : $\{U\} = \{v_1 ; \theta_1 ; v_2 ; \theta_2\}$. Les efforts extérieurs connus : $F_2 = -F = -4\,905$ N (vers le bas) et $M_2 = 0$.

**Étape 2, la matrice élémentaire.** Le catalogue STAD des poutrelles IPE donne pour l'IPE 180 $I_{Gz} = 1\,317$ cm⁴ ; avec $E = 210\,000$ MPa, $E\,I_{Gz} = 2{,}766 \times 10^{12}$ N·mm², comme au fil 2. Le facteur $E\,I_{Gz}/L^3$ vaut 345,7 N/mm (« Les formules »).

**Étape 3, assembler.** Un seul élément, déjà dans le repère global (le bras est horizontal, $\alpha = 0$) : $[K] = [K_e]$.

**Étape 4, conditions aux limites.** L'encastrement impose $v_1 = \theta_1 = 0$. On supprime les lignes et les colonnes 1 et 2 ; il reste le bloc du nœud 2 :

$$\frac{E\,I_{Gz}}{L^3} \begin{bmatrix} 12 & -6L \\ -6L & 4L^2 \end{bmatrix} \begin{Bmatrix} v_2 \\ \theta_2 \end{Bmatrix} = \begin{Bmatrix} -F \\ 0 \end{Bmatrix}$$

**Étape 5, résoudre.** Un système de deux équations à deux inconnues.

:::: calcul Flèche et rotation du bout du bras, un élément
- [3] On note $k = E\,I_{Gz}/L^3$. La seconde équation, $-6kL\,v_2 + 4kL^2\,\theta_2 = 0$, donne $\theta_2$ en fonction de $v_2$.
- [4] On divise par $4kL^2$, non nul, puis on isole $\theta_2$ :

  $$\theta_2 = \frac{3\,v_2}{2\,L}$$

- [3] On reporte dans la première équation, $12k\,v_2 - 6kL\,\theta_2 = -F$ :

  $$12k\,v_2 - 9k\,v_2 = 3k\,v_2 = -F$$

- [4] On divise par $3k$ et on remplace $k$ par $E\,I_{Gz}/L^3$ : $v_2 = -F L^3/(3 E I_{Gz})$ ; puis $\theta_2 = 3 v_2/(2L) = -F L^2/(2 E I_{Gz})$.
- [2] Application numérique en N et mm :

  $$v_2 = -\frac{4\,905 \times 2\,000^3}{3 \times 2{,}766 \times 10^{12}} \qquad \theta_2 = -\frac{4\,905 \times 2\,000^2}{2 \times 2{,}766 \times 10^{12}}$$

- [1] Résultat :

  $$v_2 = -\frac{F\,L^3}{3\,E\,I_{Gz}} \approx -4{,}73 \text{ mm} \qquad \theta_2 = -\frac{F\,L^2}{2\,E\,I_{Gz}} \approx -3{,}55 \times 10^{-3} \text{ rad}$$

::::

**Étape 6, réactions et moment.** Les lignes 1 et 2, supprimées à l'étape 4, donnent les efforts du nœud 1 :

$$F_1 = -12k\,v_2 + 6kL\,\theta_2 = 4F - 3F = F$$

$$M_1 = -6kL\,v_2 + 2kL^2\,\theta_2 = 2FL - FL = FL$$

L'encastrement pousse vers le haut de 4 905 N et exerce un couple de 9,81 kN·m en sens trigonométrique. Le moment fléchissant à l'encastrement vaut $M_{fz}(0) = -M_1 = -9{,}81$ kN·m, comme le donne le PFS.

**Étape 7, comparer.** Le fil 2 trouve par double intégration $f = 4{,}73$ mm et une rotation de $-3{,}55$ mrad : **écart 0 %**. La solution exacte est un polynôme de degré 3, que les fonctions d'Hermite contiennent : l'élément ne fait aucune approximation.

![Exemple travaillé, graphes exacts du bras (IPE 180, L = 2 m, F = 4 905 N au bout). 1. Déformée : interpolation d'Hermite de l'élément fini unique (bleu) et solution de RDM y(x) = F x² (x − 3L)/(6 E I) (points orange) : confondues ; v₂ = −4,73 mm au bout, −1,48 mm à mi-longueur, rotation θ₂ = −3,55 mrad. 2. Moment fléchissant M_fz = E I v'' de l'élément (bleu) et RDM −F (L − x) (points orange) : droite de −9,81 kN·m en A à 0 en B](img/efp-deformee-ex.svg)

**Sur le graphe.**

- **Panneau 1.** La courbe bleue, tracée avec $v = N_3\,v_2 + N_4\,\theta_2$, passe par tous les points orange de la RDM : $-1{,}48$ mm au milieu, $-4{,}73$ mm au bout.
- **Panneau 2.** $E I_{Gz} v''$ est une droite, de $-9{,}81$ kN·m en A à 0 en B : le moment exact de la console.
- **Interprétation.** Un seul élément suffit quand la charge est appliquée aux nœuds ; on ne raffine le maillage que pour une charge répartie ou pour lire la déformée plus finement.

# Pièges classiques

> **Piège classique** : mélanger les unités dans $[K]$. Les termes sont en N/mm, en N et en N·mm, les rotations en radians. Avec $L$ en m dans $6\,E I_{Gz}/L^2$ et en mm ailleurs, le résultat est faux d'un facteur 1 000. On choisit N et mm (ou N et m) une fois pour tout le calcul.

> **Piège n°2** : remplacer une charge répartie par deux forces $p\,\ell/2$ sans les couples $\pm p\,\ell^2/12$. Pour le poids propre du bras, la flèche monte de 0,133 mm à 0,178 mm, 33 % de trop. Les charges nodales équivalentes viennent du travail $\int [N]^T p\,dx$, couples compris.

> **Piège n°3** : lire le moment fléchissant sur $E\,I_{Gz}\,v''$ quand l'élément porte une charge répartie. Dans l'élément, $v''$ est une droite alors que le vrai moment est une parabole : à l'encastrement du bras sous son poids, on lit $-307{,}4$ N·m au lieu de $-368{,}9$ N·m. Aux nœuds, on prend $\{f_e\} = [K_e]\{u_e\} - \{F_{\text{éq}}\}$, qui est exact.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La patte de fixation en plat, un seul élément

**Difficulté : 1/5**

Une patte de fixation en plat d'acier de 60 × 10 mm ($E = 210\,000$ MPa), posée à plat, sort de 500 mm d'un bâti où elle est encastrée. Un capteur de 100 N est vissé à son bout. On la modélise par un seul élément de poutre : nœud 1 à l'encastrement, nœud 2 au bout.

1. Calculer $I_{Gz}$ de la section posée à plat, puis le facteur $E\,I_{Gz}/\ell^3$.
2. Écrire le système réduit au nœud 2 et le résoudre.
3. Comparer la flèche à la formule de la console, $F\ell^3/(3 E I_{Gz})$.

**Solution**

1. **Rigidité.** $I_{Gz} = 60 \times 10^3/12 = 5\,000$ mm⁴, $E\,I_{Gz} = 1{,}05 \times 10^{9}$ N·mm², $E\,I_{Gz}/\ell^3 = 8{,}4$ N/mm.
2. **Déplacements.** $v_2 \approx -3{,}97$ mm et $\theta_2 \approx -11{,}9$ mrad.
3. **Comparaison.** $F\ell^3/(3 E I_{Gz}) \approx 3{,}97$ mm : l'élément de poutre donne la flèche exacte.

::: demonstration

**Données.** $b = 60$ mm ; $h = 10$ mm ; $\ell = 500$ mm ; $E = 210\,000$ MPa ; $F = 100$ N vers le bas au nœud 2 ; $v_1 = \theta_1 = 0$.

**On cherche.** La flèche $v_2$ et la rotation $\theta_2$ du bout.

**Raisonnement.** Démonstration directe : on garde le bloc du nœud libre dans la matrice de l'élément, puis on résout le système 2 × 2.

:::: calcul La patte à un élément
- [3] Moment quadratique du plat posé à plat, la flexion se faisant dans l'épaisseur :

  $$I_{Gz} = \frac{b\,h^3}{12} = \frac{60 \times 10^3}{12} = 5\,000 \text{ mm}^4$$

- [4] Facteur de la matrice : $k = E\,I_{Gz}/\ell^3 = 1{,}05 \times 10^{9}/500^3 = 8{,}4$ N/mm.
- [4] Nœud 1 encastré : on garde les lignes et colonnes de $v_2$ et $\theta_2$, comme dans l'exemple travaillé.
- [3] Système réduit, avec la charge vers le bas :

  $$k \begin{bmatrix} 12 & -6\ell \\ -6\ell & 4\ell^2 \end{bmatrix} \begin{Bmatrix} v_2 \\ \theta_2 \end{Bmatrix} = \begin{Bmatrix} -F \\ 0 \end{Bmatrix}$$

- [4] La deuxième ligne donne $\theta_2 = 3 v_2/(2\ell)$ ; dans la première, $k\,(12 - 9)\,v_2 = -F$, soit $v_2 = -F/(3k)$.
- [1] Résultat :

  $$v_2 = -\frac{F\,\ell^3}{3 E I_{Gz}} \approx -3{,}97 \text{ mm} \qquad \theta_2 = -\frac{F\,\ell^2}{2 E I_{Gz}} \approx -11{,}9 \text{ mrad}$$

::::

**Conclusion.** Le bout de la patte descend de 3,97 mm et tourne de 11,9 mrad. C'est exactement la flèche de la console du fil 2 : sous une force au nœud, la cubique d'Hermite est la vraie déformée.

:::

```python run
YOUNG = 210000.0     # MPa
WIDTH = 60.0         # mm
THICKNESS = 10.0     # mm, la flexion se fait dans l'épaisseur
LENGTH = 500.0       # mm
LOAD = 100.0         # N, vers le bas au nœud 2
MILLI = 1000.0       # mrad par rad


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


inertia = WIDTH * THICKNESS ** 3 / 12
factor = YOUNG * inertia / LENGTH ** 3
# reduced system k [[12, -6L], [-6L, 4L²]] {v2, theta2} = {-F, 0}
a, b, d = 12 * factor, -6 * LENGTH * factor, 4 * LENGTH ** 2 * factor
det = a * d - b * b
v2 = (-LOAD * d) / det
theta2 = (a * 0.0 - b * -LOAD) / det
formula = LOAD * LENGTH ** 3 / (3 * YOUNG * inertia)
print(f"I = {fr(inertia)} mm4, EI/L3 = {fr(factor, 1)} N/mm")
print(f"v2 = {fr(v2, 2)} mm, theta2 = {fr(theta2 * MILLI, 1)} mrad")
print(f"formule de la console : {fr(formula, 2)} mm")
```

![Exercice 1 : graphe exact de la déformée v(x) (mm) de la patte en plat 60 × 10 de 500 mm encastrée en x = 0, sous F = 100 N au bout : cubique d'Hermite v = −F x²(3ℓ − x)/(6 E I), de 0 à l'encastrement à −3,97 mm au bout (nœud 2) ; tangente au bout de pente θ2 = −11,9 mrad](img/efp-patte.svg)

**Sur le graphe.**

- **Courbe.** La déformée part à l'horizontale de l'encastrement : $v_1 = \theta_1 = 0$.
- **Nœud 2.** Le bout descend de 3,97 mm.
- **Tangente.** Sa pente vaut $\theta_2 = -11{,}9$ mrad.
- **Interprétation.** Avec deux inconnues seulement, l'élément donne toute la courbe, parce que la vraie déformée d'une console chargée au bout est un polynôme de degré 3.

## Exercice 2 — Le palan au milieu du bras, deux éléments

**Difficulté : 2/5**

On accroche le palan au milieu du bras ($F = 4\,905$ N vers le bas en $x = 1$ m). Le bras (IPE 180, $L = 2$ m, $E\,I_{Gz} = 2{,}766 \times 10^{12}$ N·mm²) est maillé en deux éléments de $\ell = 1$ m : nœud 1 en A (encastré), nœud 2 au milieu, nœud 3 au bout.

1. Écrire le tableau de localisation et la matrice assemblée réduite par les conditions aux limites.
2. Calculer $v_2$, $\theta_2$, $v_3$ et $\theta_3$.
3. Comparer $v_3$ au déplacement du milieu quand le palan est au bout ($-1{,}48$ mm, fil 2) et nommer le théorème qui l'explique.

**Solution**

1. **Localisation.** L'élément 1 porte les degrés de liberté $(v_1, \theta_1, v_2, \theta_2)$, l'élément 2 $(v_2, \theta_2, v_3, \theta_3)$ ; leurs blocs se superposent au nœud 2. Après suppression de $v_1$ et $\theta_1$, il reste un système $4 \times 4$.
2. **Déplacements.** $v_2 \approx -0{,}591$ mm, $\theta_2 = \theta_3 \approx -0{,}887$ mrad, $v_3 \approx -1{,}478$ mm.
3. **Réciprocité.** $v_3 = -1{,}48$ mm, le déplacement du milieu sous une charge au bout : c'est le théorème de Maxwell-Betti, $a_{ij} = a_{ji}$, démontré dans le cours sur l'[énergie et Castigliano](../fil-4-stabilite-energie/energie-castigliano-menabrea.md).

::: demonstration

**Données.** $F = 4\,905$ N au nœud 2 ; $\ell = 1\,000$ mm ; $E\,I_{Gz} = 2{,}766 \times 10^{12}$ N·mm², donc $k = E I_{Gz}/\ell^3 = 2\,766$ N/mm ; $v_1 = \theta_1 = 0$.

**On cherche.** $v_2$, $\theta_2$, $v_3$, $\theta_3$, puis la comparaison avec le fil 2.

**Raisonnement.** Démonstration directe : on assemble les deux matrices élémentaires au nœud commun, on supprime les degrés de liberté bloqués, puis on résout le système en commençant par l'élément 2, qui ne porte aucune charge.

**Étape 1, l'assemblage.** Les termes des deux éléments qui portent sur $(v_2, \theta_2)$ s'additionnent : $12k + 12k = 24k$ et $4k\ell^2 + 4k\ell^2 = 8k\ell^2$ ; les termes croisés $6k\ell$ et $-6k\ell$ s'annulent. Le système réduit, sur $(v_2, \theta_2, v_3, \theta_3)$, s'écrit :

$$k \begin{bmatrix} 24 & 0 & -12 & 6\ell \\ 0 & 8\ell^2 & -6\ell & 2\ell^2 \\ -12 & -6\ell & 12 & -6\ell \\ 6\ell & 2\ell^2 & -6\ell & 4\ell^2 \end{bmatrix} \begin{Bmatrix} v_2 \\ \theta_2 \\ v_3 \\ \theta_3 \end{Bmatrix} = \begin{Bmatrix} -F \\ 0 \\ 0 \\ 0 \end{Bmatrix}$$

**Étape 2, la résolution.**

:::: calcul Bras en deux éléments, palan au milieu
- [3] Lignes 3 et 4 : le nœud 3 ne porte rien. On pose $w = v_3 - v_2 - \ell\,\theta_2$ et $\varphi = \theta_3 - \theta_2$, le mouvement de l'élément 2 par rapport à une console encastrée au nœud 2.
- [4] La ligne 4 devient $-6\ell\,w + 4\ell^2\,\varphi = 0$ et la ligne 3 devient $12\,w - 6\ell\,\varphi = 0$ : on remplace $v_3 - v_2$ par $w + \ell\,\theta_2$ et $\theta_3$ par $\theta_2 + \varphi$, les termes en $\theta_2$ s'annulent.
- [3] Ce système homogène a pour seule solution $w = 0$ et $\varphi = 0$ (son déterminant vaut $48\ell^2 - 36\ell^2 = 12\ell^2 \neq 0$) :

  $$v_3 = v_2 + \ell\,\theta_2 \qquad \theta_3 = \theta_2$$

- [4] On reporte dans la ligne 1 : $24 v_2 - 12 (v_2 + \ell \theta_2) + 6 \ell \theta_2 = 12 v_2 - 6\ell\,\theta_2$ ; et dans la ligne 2 : $8\ell^2\theta_2 - 6\ell (v_2 + \ell\theta_2) + 2\ell^2 \theta_2 = -6\ell\,v_2 + 4\ell^2\,\theta_2$.
- [3] On retrouve le système de l'exemple travaillé, avec $\ell$ à la place de $L$ : la console de 1 m chargée en bout.
- [2] Donc :

  $$v_2 = -\frac{F\,\ell^3}{3\,E\,I_{Gz}} = -\frac{F}{3\,k} = -\frac{4\,905}{3 \times 2\,766} \qquad \theta_2 = -\frac{F\,\ell^2}{2\,E\,I_{Gz}} = -\frac{4\,905 \times 1\,000^2}{2 \times 2{,}766 \times 10^{12}}$$

- [4] Puis $v_3 = v_2 + \ell\,\theta_2 = -F\ell^3/(3EI_{Gz}) - F\ell^3/(2EI_{Gz}) = -5F\ell^3/(6EI_{Gz})$, soit $-5FL^3/(48 E I_{Gz})$ avec $\ell = L/2$.
- [1] Résultat :

  $$v_2 \approx -0{,}591 \text{ mm} \qquad \theta_2 = \theta_3 \approx -0{,}887 \times 10^{-3} \text{ rad} \qquad v_3 = -\frac{5\,F\,L^3}{48\,E\,I_{Gz}} \approx -1{,}478 \text{ mm}$$

::::

**Étape 3, la comparaison.** Le fil 2 donne, sous $F$ au bout, $y(L/2) = F (L/2)^2 (L/2 - 3L)/(6 E I_{Gz}) = -5FL^3/(48EI_{Gz}) \approx -1{,}48$ mm : la même expression. Le coefficient d'influence « milieu sous charge au bout » égale le coefficient « bout sous charge au milieu ».

**Conclusion.** Avec le palan au milieu, le milieu descend de 0,591 mm et le bout de 1,478 mm, la valeur du milieu quand le palan est au bout (Maxwell-Betti) ; écart 0 % avec la RDM.

:::

```python run
E_MOD = 210000.0    # MPa
FORCE = 4905.0      # N
ARM_LENGTH = 2000.0  # mm
I_ARM = 1317e4      # mm^4, IPE 180
N_ELEM = 2
MRAD_PER_RAD = 1000.0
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


def beam_stiffness(ei, length):
    """4 x 4 stiffness of an Euler-Bernoulli element (v1, t1, v2, t2)."""
    k = ei / length ** 3
    kl = k * length
    kl2 = k * length ** 2
    return [[12 * k, 6 * kl, -12 * k, 6 * kl],
            [6 * kl, 4 * kl2, -6 * kl, 2 * kl2],
            [-12 * k, -6 * kl, 12 * k, -6 * kl],
            [6 * kl, 2 * kl2, -6 * kl, 4 * kl2]]


# assembly: element e carries (v_e, theta_e, v_e+1, theta_e+1)
size = 2 * (N_ELEM + 1)
k_glob = [[0.0] * size for _ in range(size)]
k_elem = beam_stiffness(E_MOD * I_ARM, ARM_LENGTH / N_ELEM)
for e in range(N_ELEM):
    dofs = [2 * e, 2 * e + 1, 2 * e + 2, 2 * e + 3]
    for row, g_row in enumerate(dofs):
        for col, g_col in enumerate(dofs):
            k_glob[g_row][g_col] += k_elem[row][col]

# clamped node 1: remove v1 and theta1, then solve
free = list(range(2, size))
load = [0.0] * size
load[2] = -FORCE                   # v2, node 2 at mid-span
k_red = [[k_glob[row][col] for col in free] for row in free]
v2, theta2, v3, theta3 = solve_gauss(k_red, [load[d] for d in free])

# thread 2: mid-span deflection under F at the tip
mid = ARM_LENGTH / 2
y_mid_tip_load = (FORCE * mid ** 2 * (mid - 3 * ARM_LENGTH)
                  / (6 * E_MOD * I_ARM))
gap = abs(v3 / y_mid_tip_load - 1) * 100
print(f"v2 = {v2:.3f} mm, theta2 = {theta2 * MRAD_PER_RAD:.3f} mrad")
print(f"v3 = {v3:.3f} mm, theta3 = {theta3 * MRAD_PER_RAD:.3f} mrad")
print(f"fil 2, milieu sous F au bout : {y_mid_tip_load:.3f} mm")
print(f"écart : {gap:.1f} %")
```

![Exercice 2, graphes exacts du bras maillé en deux éléments de 1 m (nœuds 1, 2, 3). En bleu, déformée sous F = 4 905 N au milieu (nœud 2) : v₂ = −0,591 mm, puis droite jusqu'au bout, v₃ = −1,478 mm. En tirets gris, déformée sous F au bout (exemple travaillé) : −1,478 mm au milieu, −4,73 mm au bout. Les deux points rouges ont la même ordonnée : réciprocité de Maxwell-Betti](img/efp-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe bleue.** Elle plie jusqu'au nœud 2, puis l'élément 2, sans charge, reste droit : il prolonge la tangente au nœud 2.
- **Tirets gris.** La déformée sous le palan au bout descend à $-4{,}73$ mm au bout.
- **Points rouges.** Le bout sous la charge au milieu et le milieu sous la charge au bout sont à la même hauteur, $-1{,}478$ mm.
- **Interprétation.** La matrice de rigidité est symétrique ; son inverse, la matrice des coefficients d'influence, l'est aussi : c'est Maxwell-Betti.

## Exercice 3 — Le poids propre du bras, charges nodales équivalentes

**Difficulté : 3/5**

On reprend le bras (IPE 180, $L = 2$ m, un seul élément) sous son seul poids propre. Le catalogue STAD donne une masse linéique de 18,8 kg/m.

1. Calculer la charge $q$ en N/mm et les charges nodales équivalentes.
2. Calculer $v_2$ et $\theta_2$ et les comparer à la flèche du fil 2, $f_q = q L^4/(8 E I_{Gz}) \approx 0{,}133$ mm.
3. Calculer le moment à l'encastrement de deux façons : par $E\,I_{Gz}\,v''(0)$, puis par $[K_e]\{u_e\} - \{F_{\text{éq}}\}$. Lequel est exact ?

**Solution**

1. **Charges.** $q = 0{,}1844$ N/mm ; au nœud 2, $F_2 = -q L/2 \approx -184{,}4$ N et $M_2 = +q L^2/12 \approx 61\,476$ N·mm.
2. **Déplacements.** $v_2 = -q L^4/(8 E I_{Gz}) \approx -0{,}133$ mm et $\theta_2 = -q L^3/(6 E I_{Gz}) \approx -0{,}0889$ mrad : écart 0 % avec le fil 2.
3. **Moment.** $E I_{Gz} v''(0) = -5 q L^2/12 \approx -307{,}4$ N·m (16,7 % trop petit) ; $[K_e]\{u_e\} - \{F_{\text{éq}}\}$ donne $-q L^2/2 \approx -368{,}9$ N·m, exact.

::: demonstration

**Données.** Masse linéique $m_\ell = 18{,}8$ kg/m, donc $q = m_\ell\,g = 18{,}8 \times 9{,}81/1\,000 \approx 0{,}1844$ N/mm vers le bas, donc $p = -q$ ; $L = 2\,000$ mm ; $E\,I_{Gz} = 2{,}766 \times 10^{12}$ N·mm² ; $k = E I_{Gz}/L^3 \approx 345{,}7$ N/mm ; $v_1 = \theta_1 = 0$.

**On cherche.** $v_2$, $\theta_2$ et le moment fléchissant $M_{fz}(0)$.

**Raisonnement.** Démonstration directe : on remplace la charge répartie par ses charges nodales équivalentes, on résout le système réduit au nœud 2, puis on revient au moment par les deux chemins de « Les formules ».

:::: calcul Poids propre du bras, un élément
- [3] Charges nodales équivalentes au nœud 2, avec $p = -q$ : $F_2 = p L/2 = -q L/2$ et $M_2 = -p L^2/12 = +q L^2/12$.
- [3] Système réduit au nœud 2 :

  $$k \begin{bmatrix} 12 & -6L \\ -6L & 4L^2 \end{bmatrix} \begin{Bmatrix} v_2 \\ \theta_2 \end{Bmatrix} = \begin{Bmatrix} -q L/2 \\ q L^2/12 \end{Bmatrix}$$

- [4] Le déterminant vaut $k^2 (48 L^2 - 36 L^2) = 12 k^2 L^2$ ; l'inverse d'une matrice $2 \times 2$ échange les termes diagonaux et change le signe des autres.
- [3] On applique cet inverse au second membre :

  $$v_2 = \frac{4kL^2 (-qL/2) + 6kL\,(qL^2/12)}{12 k^2 L^2} = -\frac{q\,L}{8\,k} \qquad \theta_2 = \frac{6kL\,(-qL/2) + 12k\,(qL^2/12)}{12 k^2 L^2} = -\frac{q}{6\,k}$$

- [4] Avec $k = E I_{Gz}/L^3$ : $v_2 = -q L^4/(8 E I_{Gz})$ et $\theta_2 = -q L^3/(6 E I_{Gz})$, les formules du fil 2.
- [3] Premier chemin, la dérivée seconde de la déformée en $x = 0$, où $[B]$ vaut $[-6/L^2 \;\; -4/L \;\; 6/L^2 \;\; -2/L]$ :

  $$E\,I_{Gz}\,v''(0) = E\,I_{Gz} \left( \frac{6\,v_2}{L^2} - \frac{2\,\theta_2}{L} \right) = -\frac{3\,q L^2}{4} + \frac{q L^2}{3} = -\frac{5\,q\,L^2}{12}$$

- [3] Second chemin, l'effort au nœud 1 : $M_1 = -6kL\,v_2 + 2kL^2\,\theta_2 - p L^2/12$.
- [4] On remplace : $-6kL\,v_2 = 3qL^2/4$, $2kL^2\,\theta_2 = -qL^2/3$ et $-pL^2/12 = +qL^2/12$ ; au dénominateur 12, $(9 - 4 + 1)/12 = 1/2$, donc $M_1 = qL^2/2$ et $M_{fz}(0) = -M_1$.
- [2] Application numérique : $q L^2/2 = 0{,}1844 \times 2\,000^2/2 \approx 368\,900$ N·mm et $5 q L^2/12 \approx 307\,400$ N·mm.
- [1] Résultat :

  $$v_2 \approx -0{,}133 \text{ mm} \qquad \theta_2 \approx -0{,}0889 \times 10^{-3} \text{ rad} \qquad M_{fz}(0) = -\frac{q\,L^2}{2} \approx -368{,}9 \text{ N·m}$$

::::

**Conclusion.** Avec les charges nodales équivalentes, un seul élément donne exactement la flèche du poids propre, 0,133 mm ; le moment à l'encastrement exact, $-368{,}9$ N·m, se lit sur les efforts nodaux, pas sur $E I_{Gz} v''$ ($-307{,}4$ N·m, 16,7 % de moins).

:::

```python run
E_MOD = 210000.0     # MPa
ARM_LENGTH = 2000.0  # mm
I_ARM = 1317e4       # mm^4, IPE 180
MASS_PER_M = 18.8    # kg/m, IPE 180 (STAD)
GRAVITY = 9.81       # m/s²
MM_PER_M = 1000.0
MRAD_PER_RAD = 1000.0

L = ARM_LENGTH
q = MASS_PER_M * GRAVITY / MM_PER_M      # N/mm, downwards: p = -q
k = E_MOD * I_ARM / L ** 3               # N/mm
# equivalent nodal loads at node 2
f2 = -q * L / 2                          # N
m2 = q * L ** 2 / 12                     # N·mm
# reduced system k [[12, -6L], [-6L, 4L²]] {v2, theta2} = {f2, m2}
k_vv = 12 * k
k_vt = -6 * k * L
k_tt = 4 * k * L ** 2
det = k_vv * k_tt - k_vt ** 2
# inverse of a 2 x 2 matrix
v2 = (k_tt * f2 - k_vt * m2) / det
theta2 = (k_vv * m2 - k_vt * f2) / det
v2_thread2 = -q * L ** 4 / (8 * E_MOD * I_ARM)
# first way: E I v''(0) = E I (6 v2 / L² - 2 theta2 / L)
moment_curvature = E_MOD * I_ARM * (6 * v2 / L ** 2 - 2 * theta2 / L)
# second way: M1 = -6kL v2 + 2kL² theta2 + q L²/12, then Mfz(0) = -M1
m1 = -6 * k * L * v2 + 2 * k * L ** 2 * theta2 + q * L ** 2 / 12
moment_nodal = -m1
gap = (1 - moment_curvature / moment_nodal) * 100
# wrong model: q L / 2 alone at the tip, without the nodal moment
v2_lumped = f2 * L ** 3 / (3 * E_MOD * I_ARM)

print(f"q = {q:.4f} N/mm, F2 = {f2:.1f} N, M2 = {m2:.0f} N·mm")
print(f"v2 = {v2:.3f} mm, theta2 = {theta2 * MRAD_PER_RAD:.4f} mrad")
print(f"fil 2 : {v2_thread2:.3f} mm")
print(f"E I v''(0) = {moment_curvature / MM_PER_M:.1f} N·m")
print(f"[K]{{U}} - {{F}} : Mfz(0) = {moment_nodal / MM_PER_M:.1f} N·m")
print(f"écart de E I v'' : {gap:.1f} %")
print(f"charge q L/2 seule : v2 = {v2_lumped:.3f} mm")
```

![Exercice 3, poids propre du bras (q = 0,1844 N/mm), un seul élément avec les charges nodales équivalentes, graphes exacts. 1. Déformée : élément fini (bleu, cubique) et RDM (orange, polynôme de degré 4) égales aux nœuds, −0,133 mm au bout ; le point rouge, −0,178 mm, est le résultat faux de la charge concentrée q L/2 au bout. 2. Moment fléchissant : RDM −q (L − x)²/2 (orange, parabole, −368,9 N·m en A) ; E I v'' de l'élément (bleu, droite, de −307,4 N·m en A à +61,5 N·m en B) ; [K]{U} − {F} redonne −368,9 N·m au nœud 1 (point vert)](img/efp-graphe-ex2.svg)

**Sur le graphe.**

- **Panneau 1.** La cubique de l'élément et la courbe de degré 4 de la RDM se touchent aux nœuds, à $-0{,}133$ mm au bout ; entre eux, l'écart est invisible.
- **Point rouge.** Sans les couples nodaux, la charge $q L/2$ seule au bout donne $-0{,}178$ mm : 33 % de trop.
- **Panneau 2.** La droite bleue $E I_{Gz} v''$ coupe la parabole orange ; elle vaut $-307{,}4$ N·m en A et $+61{,}5$ N·m en B, où le vrai moment est nul.
- **Interprétation.** Aux nœuds, les déplacements et les efforts $[K_e]\{u_e\} - \{F_{\text{éq}}\}$ sont exacts ; à l'intérieur d'un élément chargé, il faut raffiner le maillage.

## Exercice 4 — La lisse encastrée-appuyée sous charge répartie

**Difficulté : 3/5**

Une lisse de bardage en IPE 120 ($I_{Gz} = 317{,}8$ cm⁴, catalogue STAD ; $E = 210\,000$ MPa) de $L = 3$ m est encastrée dans un poteau en $x = 0$ et simplement posée sur un appui en $x = L$. Elle porte une charge uniforme $q = 2$ N/mm vers le bas. On la modélise par un seul élément.

1. Écrire les charges nodales équivalentes et les conditions aux limites. Quelle inconnue reste-t-il ?
2. Calculer $\theta_2$, puis la réaction de l'appui et le moment d'encastrement.
3. Comparer la déformée de l'élément à la déformée exacte au milieu de la travée. Qu'en conclure ?

**Solution**

1. **Une inconnue.** $\{F_{\text{éq}}\} = \{-3\,000 \text{ N} ; -1{,}5 \times 10^{6} \text{ N·mm} ; -3\,000 \text{ N} ; +1{,}5 \times 10^{6} \text{ N·mm}\}$ ; $v_1 = \theta_1 = v_2 = 0$, il reste $\theta_2$.
2. **Résultats.** $\theta_2 = q L^3/(48 E I_{Gz}) \approx 1{,}686$ mrad ; $R_2 = 3qL/8 = 2\,250$ N ; $M_1 = qL^2/8 = 2{,}25 \times 10^{6}$ N·mm.
3. **Entre les nœuds.** L'élément donne $|v| \le 0{,}749$ mm, la vraie flèche maximale vaut 1,315 mm : les valeurs aux nœuds sont exactes, pas la courbe entre eux.

::: demonstration

**Données.** $L = 3\,000$ mm ; $E\,I_{Gz} = 210\,000 \times 3{,}178 \times 10^{6} \approx 6{,}674 \times 10^{11}$ N·mm² ; $q = 2$ N/mm vers le bas, donc $p = -q$ ; $v_1 = \theta_1 = v_2 = 0$.

**On cherche.** La rotation $\theta_2$, la réaction $R_2$, le moment $M_1$ et l'écart de la déformée entre les nœuds.

**Raisonnement.** Démonstration directe : on garde la seule ligne de $\theta_2$, puis on lit les réactions par $[K_e]\{u_e\} - \{F_{\text{éq}}\}$.

:::: calcul La lisse à un élément
- [4] Facteur : $k = E\,I_{Gz}/L^3 \approx 24{,}72$ N/mm ; charges équivalentes : $qL/2 = 3\,000$ N et $qL^2/12 = 1{,}5 \times 10^{6}$ N·mm.
- [4] Ligne de $\theta_2$, seuls ses termes restent : $4L^2 k\,\theta_2 = +qL^2/12$.
- [3] On isole la rotation :

  $$\theta_2 = \frac{q L^2/12}{4 L^2 k} = \frac{q L^3}{48 E I_{Gz}} = \frac{2 \times 3\,000^3}{48 \times 6{,}674 \times 10^{11}} \approx 1{,}686 \times 10^{-3} \text{ rad}$$

- [4] Ligne de $v_2$ : $R_2 = -6Lk\,\theta_2 + qL/2 = -qL/8 + qL/2 = 3qL/8 = 2\,250$ N ; l'encastrement porte $5qL/8 = 3\,750$ N.
- [4] Ligne de $\theta_1$ : $M_1 = 2L^2 k\,\theta_2 + qL^2/12 = qL^2/24 + qL^2/12 = qL^2/8 = 2{,}25 \times 10^{6}$ N·mm.
- [3] Entre les nœuds, l'élément ne voit que $\theta_2$ : $v(x) = \theta_2\,(x^3/L^2 - x^2/L)$, minimale en $x = 2L/3$ :

  $$v_{\text{EF}}(2L/3) = -\frac{4 L\,\theta_2}{27} \approx -0{,}749 \text{ mm}$$

- [4] La déformée exacte, polynôme de degré 4, atteint $-1{,}315$ mm en $x \approx 1\,735$ mm.
- [1] Résultat :

  $$R_2 = \frac{3 q L}{8} = 2\,250 \text{ N} \qquad M_1 = \frac{q L^2}{8} = 2{,}25 \times 10^{6} \text{ N·mm}$$

::::

**Conclusion.** Un seul élément suffit pour les réactions et le moment d'encastrement : $R_2 = 2\,250$ N, $M_1 = 2{,}25 \times 10^{6}$ N·mm, les valeurs de la RDM. Mais la flèche entre les nœuds est sous-estimée de 43 % : pour la flèche maximale, il faut mailler plus fin.

:::

```python run
YOUNG = 210000.0       # MPa
INERTIA = 3.178e6      # mm4, IPE 120 (catalogue STAD)
LENGTH = 3000.0        # mm
LOAD = 2.0             # N/mm, vers le bas
SAMPLES = 3000         # points pour chercher la flèche exacte maximale


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


flexural = YOUNG * INERTIA
factor = flexural / LENGTH ** 3
nodal_moment = LOAD * LENGTH ** 2 / 12
theta2 = nodal_moment / (4 * LENGTH ** 2 * factor)
support = -6 * LENGTH * factor * theta2 + LOAD * LENGTH / 2
clamp_moment = 2 * LENGTH ** 2 * factor * theta2 + nodal_moment
fe_mid = theta2 * ((2 * LENGTH / 3) ** 3 / LENGTH ** 2 - (2 * LENGTH / 3) ** 2 / LENGTH)


def exact(x):
    return -LOAD * x ** 2 * (3 * LENGTH ** 2 - 5 * LENGTH * x + 2 * x ** 2) / (48 * flexural)


x_max = min((LENGTH * i / SAMPLES for i in range(SAMPLES + 1)), key=exact)
print(f"theta2 = {fr(theta2 * 1000, 3)} mrad, R2 = {fr(support)} N, M1 = {fr(clamp_moment)} N.mm")
print(f"élément fini : v min = {fr(fe_mid, 3)} mm en x = {fr(2 * LENGTH / 3)} mm")
print(f"exact : v min = {fr(exact(x_max), 3)} mm en x = {fr(x_max)} mm")
```

![Exercice 4 : graphes exacts de la déformée v(x) (mm) de la lisse IPE 120 de 3 m, encastrée en x = 0 et posée en x = 3 000 mm, sous q = 2 N/mm : déformée exacte (orange, degré 4), minimum −1,315 mm en x ≈ 1 735 mm ; déformée d'un seul élément (bleu, cubique d'Hermite), minimum −0,749 mm en x = 2 000 mm ; les deux courbes coïncident aux nœuds, avec la même pente θ2 = 1,686 mrad à l'appui](img/efp-lisse.svg)

**Sur le graphe.**

- **Courbe orange.** La vraie déformée descend jusqu'à −1,315 mm.
- **Courbe bleue.** L'élément, qui n'a que $\theta_2$ pour inconnue, ne descend qu'à −0,749 mm.
- **Nœuds.** Aux deux bouts, déplacements et pentes sont exacts.
- **Interprétation.** Les charges nodales équivalentes rendent les nœuds exacts, pas l'intérieur : la flèche d'une travée chargée demande au moins deux éléments.

## Exercice 5 — La poutre continue sur trois appuis

**Difficulté : 4/5**

La même lisse IPE 120 ($E\,I_{Gz} \approx 6{,}674 \times 10^{11}$ N·mm²) devient une poutre continue posée sur trois appuis simples : nœud 1 en $x = 0$, nœud 2 en $x = 3\,000$ mm, nœud 3 en $x = 5\,000$ mm. Elle porte $q = 2$ N/mm vers le bas sur ses deux travées, de $L_1 = 3$ m et $L_2 = 2$ m. Un élément par travée.

1. Écrire les conditions aux limites et le système réduit aux rotations $\theta_1$, $\theta_2$, $\theta_3$.
2. Résoudre, puis calculer les trois réactions.
3. Calculer le moment sur l'appui du milieu et le comparer au théorème des trois moments.

**Solution**

1. **Système.** $v_1 = v_2 = v_3 = 0$ : il reste trois rotations ; le terme diagonal de $\theta_2$ additionne $4 L_1^2 k_1$ et $4 L_2^2 k_2$.
2. **Résultats.** $\theta_1 \approx -2{,}060$ mrad, $\theta_2 \approx +0{,}749$ mrad, $\theta_3 \approx +0{,}125$ mrad ; $R_1 \approx 2\,417$ N, $R_2 \approx 6\,458$ N, $R_3 = 1\,125$ N, pour $10\,000$ N de charge.
3. **Moment sur appui.** $M_2 = -1{,}75 \times 10^{6}$ N·mm, exactement la valeur des trois moments.

::: demonstration

**Données.** $L_1 = 3\,000$ mm ; $L_2 = 2\,000$ mm ; $E\,I_{Gz} \approx 6{,}674 \times 10^{11}$ N·mm² ; $q = 2$ N/mm vers le bas ; $v_1 = v_2 = v_3 = 0$.

**On cherche.** Les rotations, les réactions et le moment sur l'appui 2.

**Raisonnement.** Démonstration directe : on assemble les deux éléments, on ne garde que les rotations, on résout le système 3 × 3, puis on lit les efforts aux nœuds par $[K_e]\{u_e\} - \{F_{\text{éq}}\}$.

:::: calcul La poutre continue à deux éléments
- [4] Facteurs : $k_1 = E\,I_{Gz}/L_1^3 \approx 24{,}72$ N/mm, $k_2 = E\,I_{Gz}/L_2^3 \approx 83{,}42$ N/mm.
- [4] Seconds membres des rotations : $-qL_1^2/12 = -1{,}5 \times 10^{6}$ au nœud 1 ; $+qL_1^2/12 - qL_2^2/12 \approx 0{,}833 \times 10^{6}$ au nœud 2 ; $+qL_2^2/12 \approx 0{,}667 \times 10^{6}$ N·mm au nœud 3.
- [3] Le bloc des rotations, en N·mm par rad :

  $$\begin{bmatrix} 4L_1^2 k_1 & 2L_1^2 k_1 & 0 \\ 2L_1^2 k_1 & 4L_1^2 k_1 + 4L_2^2 k_2 & 2L_2^2 k_2 \\ 0 & 2L_2^2 k_2 & 4L_2^2 k_2 \end{bmatrix} \approx 10^{8} \begin{bmatrix} 8{,}898 & 4{,}449 & 0 \\ 4{,}449 & 22{,}246 & 6{,}674 \\ 0 & 6{,}674 & 13{,}348 \end{bmatrix}$$

- [4] Résolution par élimination de Gauss : $\theta_1 \approx -2{,}060 \times 10^{-3}$, $\theta_2 \approx 0{,}749 \times 10^{-3}$, $\theta_3 \approx 0{,}125 \times 10^{-3}$ rad.
- [4] Lignes des déplacements bloqués : $R_1 \approx 2\,417$ N, $R_2 \approx 6\,458$ N, $R_3 = 1\,125$ N ; leur somme vaut $q\,(L_1 + L_2) = 10\,000$ N.
- [4] Moment au bout droit de l'élément 1 : $M_2 = 2L_1^2 k_1\,\theta_1 + 4L_1^2 k_1\,\theta_2 - qL_1^2/12 \approx -1{,}75 \times 10^{6}$ N·mm.
- [3] Théorème des trois moments, appuis 1 et 3 sans moment :

  $$M_2 = -\frac{q\,(L_1^3 + L_2^3)}{8\,(L_1 + L_2)} = -\frac{2 \times (2{,}7 + 0{,}8) \times 10^{10}}{8 \times 5\,000} = -1{,}75 \times 10^{6} \text{ N·mm}$$

- [1] Résultat :

  $$R_2 \approx 6\,458 \text{ N} \qquad M_2 = -1{,}75 \times 10^{6} \text{ N·mm}$$

::::

**Conclusion.** L'appui du milieu porte 6 458 N, près des deux tiers de la charge, et la poutre y est tendue en dessus, $M_2 = -1{,}75 \times 10^{6}$ N·mm. Deux éléments retrouvent exactement le théorème des trois moments : les efforts aux nœuds sont exacts.

:::

```python run
YOUNG = 210000.0                 # MPa
INERTIA = 3.178e6                # mm4, IPE 120
LOAD = 2.0                       # N/mm, vers le bas
SPANS = [3000.0, 2000.0]         # mm, travées 1 et 2


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def element_matrix(length):
    k = YOUNG * INERTIA / length ** 3
    l = length
    return [[12 * k, 6 * l * k, -12 * k, 6 * l * k],
            [6 * l * k, 4 * l * l * k, -6 * l * k, 2 * l * l * k],
            [-12 * k, -6 * l * k, 12 * k, -6 * l * k],
            [6 * l * k, 2 * l * l * k, -6 * l * k, 4 * l * l * k]]


def nodal_loads(length):
    return [-LOAD * length / 2, -LOAD * length ** 2 / 12, -LOAD * length / 2, LOAD * length ** 2 / 12]


size = 2 * (len(SPANS) + 1)      # (v, theta) per node
stiffness = [[0.0] * size for _ in range(size)]
loads = [0.0] * size
for e, length in enumerate(SPANS):
    dofs = [2 * e, 2 * e + 1, 2 * e + 2, 2 * e + 3]
    ke, fe = element_matrix(length), nodal_loads(length)
    for a in range(4):
        loads[dofs[a]] += fe[a]
        for b in range(4):
            stiffness[dofs[a]][dofs[b]] += ke[a][b]
free = [1, 3, 5]                 # the three rotations
rows = [[stiffness[i][j] for j in free] + [loads[i]] for i in free]
for col in range(3):             # Gauss elimination
    for row in range(col + 1, 3):
        factor = rows[row][col] / rows[col][col]
        rows[row] = [x - factor * y for x, y in zip(rows[row], rows[col])]
theta = [0.0] * 3
for i in (2, 1, 0):
    theta[i] = (rows[i][3] - sum(rows[i][j] * theta[j] for j in range(i + 1, 3))) / rows[i][i]
u = [0.0] * size
for i, value in zip(free, theta):
    u[i] = value
reactions = [sum(stiffness[i][j] * u[j] for j in range(size)) - loads[i] for i in (0, 2, 4)]
end = [sum(element_matrix(SPANS[0])[3][b] * u[b] for b in range(4)) - nodal_loads(SPANS[0])[3]]
three_moments = -LOAD * (SPANS[0] ** 3 + SPANS[1] ** 3) / (8 * sum(SPANS))
print("theta (mrad) =", ", ".join(fr(t * 1000, 3) for t in theta))
print("réactions (N) =", ", ".join(fr(r) for r in reactions), f"; somme = {fr(sum(reactions))} N")
print(f"M2 éléments finis = {fr(end[0])} N.mm, trois moments = {fr(three_moments)} N.mm")
```

![Exercice 5 : la poutre continue IPE 120 sur trois appuis simples, nœuds 1 (x = 0), 2 (x = 3 000 mm) et 3 (x = 5 000 mm), sous q = 2 N/mm ; en dessous, graphe exact du moment fléchissant Mfz(x) (10⁶ N·mm) : paraboles de chaque travée, −1,75 × 10⁶ N·mm sur l'appui 2, maximum positif 1,46 × 10⁶ N·mm en x ≈ 1 208 mm dans la travée 1 ; réactions R1 = 2 417 N, R2 = 6 458 N, R3 = 1 125 N](img/efp-continue.svg)

**Sur le graphe.**

- **Appui 2.** Le moment y descend à $-1{,}75 \times 10^{6}$ N·mm : la poutre est tendue en dessus.
- **Travée 1.** Le moment positif culmine à $1{,}46 \times 10^{6}$ N·mm, vers $x = 1\,208$ mm.
- **Réactions.** L'appui du milieu porte 6 458 N, les appuis de rive 2 417 et 1 125 N.
- **Interprétation.** La travée courte « retient » la longue : c'est la continuité, absente de deux poutres posées côte à côte, qui fait naître le moment sur l'appui.

## Exercice 6 — La potence complète en deux éléments de portique

**Difficulté : 4/5**

On modélise toute la potence : poteau AB de $H = 3$ m en tube EN 10210 150 × 150 × 8, encastré au sol en A ; bras BC de $L = 2$ m en IPE 180, encastré en haut du poteau ; $F = 4\,905$ N vers le bas en C.

Le cours sur l'[énergie](../fil-4-stabilite-energie/energie-castigliano-menabrea.md) a trouvé par Castigliano $\delta_C = 23{,}56$ mm, $u_C = 14{,}1$ mm et $\theta_C = 12{,}95$ mrad.

![Exercice 6, montage à l'échelle (même échelle sur x et y) : potence complète maillée par deux éléments de portique. Élément 1 : poteau, tube 150 × 150 × 8 de H = 3 m, du nœud 1 (A, encastré au sol) au nœud 2 (B) ; élément 2 : bras IPE 180 de L = 2 m, du nœud 2 au nœud 3 (C). Repère global (x, y) en A ; flèches brunes x' : axe local de chaque élément, du premier nœud au second. Charge F = 4 905 N vers le bas au nœud 3 (sens réel). 6 degrés de liberté libres : u, v, θ aux nœuds 2 et 3](img/efp-montage-ex3.svg)

1. Décrire le maillage, le tableau de localisation et les conditions aux limites.
2. Résoudre $[K]\{U\} = \{F\}$ sur les six degrés de liberté libres.
3. Comparer à Castigliano et donner les réactions en A.

**Solution**

1. **Maillage.** Nœuds 1 (A), 2 (B), 3 (C) ; élément 1 (poteau, $\alpha = 90°$) sur les degrés de liberté 1 à 6, élément 2 (bras, $\alpha = 0$) sur 4 à 9. L'encastrement bloque $u_1$, $v_1$, $\theta_1$ : il reste $(u_2, v_2, \theta_2, u_3, v_3, \theta_3)$.
2. **Déplacements.** $u_2 = u_3 \approx 14{,}11$ mm, $v_2 \approx -0{,}016$ mm, $\theta_2 \approx -9{,}41$ mrad, $v_3 \approx -23{,}56$ mm, $\theta_3 \approx -12{,}95$ mrad.
3. **Comparaison.** Mêmes valeurs que Castigliano, écart 0 %. Au sol : réaction verticale 4 905 N vers le haut, réaction horizontale nulle, couple d'encastrement 9,81 kN·m en sens trigonométrique.

::: demonstration

**Données.** $E = 210\,000$ MPa ; poteau : $H = 3\,000$ mm, $I_{\text{pot}} = 1\,490$ cm⁴, $S_{\text{pot}} = 44{,}8$ cm² (catalogue Tata Steel des profils creux EN 10210) ; bras : $L = 2\,000$ mm, $I_{\text{bras}} = 1\,317$ cm⁴, $S_{\text{bras}} = 23{,}95$ cm² (catalogue STAD) ; $F = 4\,905$ N vers le bas au nœud 3.

**On cherche.** Les six déplacements libres et les réactions en A.

**Raisonnement.** Démonstration directe : on écrit les deux matrices de portique en repère global, on les assemble, on supprime les lignes et colonnes du nœud 1, et l'on résout le système $6 \times 6$ en éliminant les inconnues dans un ordre choisi.

**Étape 1, les matrices en repère global.** On note $a_p = E S_{\text{pot}}/H$, $b_p = E I_{\text{pot}}/H^3$, $a_b = E S_{\text{bras}}/L$ et $b_b = E I_{\text{bras}}/L^3$. Le bras est horizontal : sa matrice locale sert telle quelle.

Le poteau est tourné de 90° : son $u'$ est le $v$ global et son $v'$ est $-u$. Au nœud 2, il apporte donc $a_p$ sur $v_2$, $12 b_p$ sur $u_2$ et $4 b_p H^2$ sur $\theta_2$. Le terme local $-6 b_p H$ entre $v'_2$ et $\theta_2$ change de signe avec $v'_2 = -u_2$ : il devient $+6 b_p H$ entre $u_2$ et $\theta_2$.

**Étape 2, le système réduit.** On additionne les blocs au nœud 2 ; les lignes, dans l'ordre $(u_2, v_2, \theta_2, u_3, v_3, \theta_3)$, sont :

$$\begin{aligned} (12 b_p + a_b)\,u_2 + 6 b_p H\,\theta_2 - a_b\,u_3 &= 0 \\ (a_p + 12 b_b)\,v_2 + 6 b_b L\,\theta_2 - 12 b_b\,v_3 + 6 b_b L\,\theta_3 &= 0 \\ 6 b_p H\,u_2 + 6 b_b L\,v_2 + (4 b_p H^2 + 4 b_b L^2)\,\theta_2 - 6 b_b L\,v_3 + 2 b_b L^2\,\theta_3 &= 0 \\ -a_b\,u_2 + a_b\,u_3 &= 0 \\ -12 b_b\,v_2 - 6 b_b L\,\theta_2 + 12 b_b\,v_3 - 6 b_b L\,\theta_3 &= -F \\ 6 b_b L\,v_2 + 2 b_b L^2\,\theta_2 - 6 b_b L\,v_3 + 4 b_b L^2\,\theta_3 &= 0 \end{aligned}$$

**Étape 3, la résolution.**

:::: calcul Potence complète en deux éléments de portique
- [3] Ligne 4 : $a_b (u_3 - u_2) = 0$, donc $u_3 = u_2$ : le bras ne s'allonge pas, il ne porte aucun effort normal.
- [4] On reporte dans la ligne 1 : les termes en $a_b$ s'annulent, il reste $12 b_p\,u_2 + 6 b_p H\,\theta_2 = 0$, donc $u_2 = -H\,\theta_2/2$.
- [3] Somme des lignes 2 et 5 : tous les termes du bras s'annulent, il reste $a_p\,v_2 = -F$, donc $v_2 = -F H/(E S_{\text{pot}})$, le raccourcissement du poteau.
- [3] Lignes 5 et 6 : avec $w = v_3 - v_2 - L\,\theta_2$ et $\varphi = \theta_3 - \theta_2$, ce sont les équations de la console de l'exemple travaillé, $3 b_b\,w = -F$ et $\varphi = 3w/(2L)$ :

  $$w = -\frac{F\,L^3}{3\,E\,I_{\text{bras}}} \qquad \varphi = -\frac{F\,L^2}{2\,E\,I_{\text{bras}}}$$

- [4] Ligne 3 moins ligne 6 : $6 b_p H\,u_2 + 4 b_p H^2\,\theta_2 + 2 b_b L^2 (\theta_2 - \theta_3) = 0$ ; avec $u_2 = -H\theta_2/2$, le début vaut $-3 b_p H^2 \theta_2 + 4 b_p H^2 \theta_2 = b_p H^2\,\theta_2$.
- [3] Il reste $b_p H^2\,\theta_2 = 2 b_b L^2\,\varphi = -F L$ ; on divise par $b_p H^2 = E I_{\text{pot}}/H$ :

  $$\theta_2 = -\frac{F\,L\,H}{E\,I_{\text{pot}}} \qquad u_2 = u_3 = \frac{F\,L\,H^2}{2\,E\,I_{\text{pot}}}$$

- [4] Enfin $v_3 = v_2 + L\,\theta_2 + w$ et $\theta_3 = \theta_2 + \varphi$ ; on remplace chaque terme par son expression.
- [2] Application numérique, en N et mm, avec $E I_{\text{pot}} = 3{,}129 \times 10^{12}$ N·mm² et $E S_{\text{pot}} = 9{,}408 \times 10^8$ N :

  $$\theta_2 = -\frac{4\,905 \times 2\,000 \times 3\,000}{3{,}129 \times 10^{12}} \approx -9{,}41 \times 10^{-3} \text{ rad} \qquad v_3 = v_2 + L\,\theta_2 + w \approx -0{,}016 - 18{,}81 - 4{,}73$$

- [1] Résultat :

  $$u_3 \approx 14{,}11 \text{ mm} \qquad v_3 = -\left( \frac{F H}{E S_{\text{pot}}} + \frac{F L^2 H}{E I_{\text{pot}}} + \frac{F L^3}{3 E I_{\text{bras}}} \right) \approx -23{,}56 \text{ mm} \qquad \theta_3 \approx -12{,}95 \times 10^{-3} \text{ rad}$$

::::

**Étape 4, les réactions.** Les lignes supprimées du nœud 1 donnent, avec $u_2$, $v_2$ et $\theta_2$ : $X_A = 0$, $Y_A = -a_p v_2 = F = 4\,905$ N et un couple $M_A = F L = 9{,}81 \times 10^6$ N·mm en sens trigonométrique, ce que donne aussi le PFS appliqué à la potence entière.

**Conclusion.** Les deux éléments de portique donnent $v_3 \approx -23{,}56$ mm, $u_3 \approx 14{,}11$ mm et $\theta_3 \approx -12{,}95$ mrad (sens horaire) : exactement les valeurs de Castigliano, écart 0 %, parce que chaque élément, sans charge entre ses nœuds, a une solution exacte de degré 3 en flexion et de degré 1 en traction.

:::

```python run
import math

E_MOD = 210000.0     # MPa
FORCE = 4905.0       # N, downwards at node 3 (C)
ARM_LENGTH = 2000.0  # mm
COL_HEIGHT = 3000.0  # mm
I_ARM = 1317e4       # mm^4, IPE 180
S_ARM = 2395.0       # mm², IPE 180
I_COL = 1490e4       # mm^4, tube 150 x 150 x 8
S_COL = 4480.0       # mm², tube 150 x 150 x 8
DOFS = 9             # (u, v, theta) at nodes 1, 2, 3
MRAD_PER_RAD = 1000.0
N_MM_PER_KN_M = 1e6
ZERO_FORCE = 0.5     # N, below this a reaction is shown as 0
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


def frame_stiffness(area, inertia, length, angle):
    """Global 6 x 6 stiffness of a plane frame element (u, v, theta)."""
    axial = E_MOD * area / length
    k = E_MOD * inertia / length ** 3
    kl = k * length
    kl2 = k * length ** 2
    local = [[axial, 0, 0, -axial, 0, 0],
             [0, 12 * k, 6 * kl, 0, -12 * k, 6 * kl],
             [0, 6 * kl, 4 * kl2, 0, -6 * kl, 2 * kl2],
             [-axial, 0, 0, axial, 0, 0],
             [0, -12 * k, -6 * kl, 0, 12 * k, -6 * kl],
             [0, 6 * kl, 2 * kl2, 0, -6 * kl, 4 * kl2]]
    # rotation matrix [T]: local dofs = [T] global dofs
    cos_a, sin_a = math.cos(angle), math.sin(angle)
    rotation = [[0.0] * 6 for _ in range(6)]
    for first in (0, 3):
        rotation[first][first] = cos_a
        rotation[first][first + 1] = sin_a
        rotation[first + 1][first] = -sin_a
        rotation[first + 1][first + 1] = cos_a
        rotation[first + 2][first + 2] = 1.0
    # global stiffness [T]^T [k] [T]
    k_t = [[sum(local[i][m] * rotation[m][j] for m in range(6))
            for j in range(6)] for i in range(6)]
    return [[sum(rotation[m][i] * k_t[m][j] for m in range(6))
             for j in range(6)] for i in range(6)]


def assemble(size, elements):
    """Add each element matrix at its global degrees of freedom."""
    k_glob = [[0.0] * size for _ in range(size)]
    for k_elem, dofs in elements:
        for row, g_row in enumerate(dofs):
            for col, g_col in enumerate(dofs):
                k_glob[g_row][g_col] += k_elem[row][col]
    return k_glob


def shown(value):
    """Round-off residue printed as 0."""
    return 0.0 if abs(value) < ZERO_FORCE else value


column = frame_stiffness(S_COL, I_COL, COL_HEIGHT, math.pi / 2)
arm = frame_stiffness(S_ARM, I_ARM, ARM_LENGTH, 0.0)
k_glob = assemble(DOFS, [(column, range(0, 6)), (arm, range(3, 9))])
# clamped node 1 (A): remove u1, v1, theta1
free = [3, 4, 5, 6, 7, 8]
load = [0.0] * DOFS
load[7] = -FORCE                   # v at node 3 (C)
k_red = [[k_glob[row][col] for col in free] for row in free]
u2, v2, theta2, u3, v3, theta3 = solve_gauss(k_red,
                                             [load[d] for d in free])
# reactions at A: removed rows, {R} = [K]{U}
disp = [0.0, 0.0, 0.0, u2, v2, theta2, u3, v3, theta3]
reactions = [sum(k_glob[row][col] * disp[col] for col in range(DOFS))
             for row in range(3)]
# Castigliano (thread 4): arm bending + column bending + column shortening
v_castigliano = (FORCE * ARM_LENGTH ** 3 / (3 * E_MOD * I_ARM)
                 + FORCE * ARM_LENGTH ** 2 * COL_HEIGHT / (E_MOD * I_COL)
                 + FORCE * COL_HEIGHT / (E_MOD * S_COL))
gap = abs(-v3 / v_castigliano - 1) * 100

print(f"u2 = {u2:.2f} mm, v2 = {v2:.3f} mm, "
      f"theta2 = {theta2 * MRAD_PER_RAD:.2f} mrad")
print(f"u3 = {u3:.2f} mm, v3 = {v3:.2f} mm, "
      f"theta3 = {theta3 * MRAD_PER_RAD:.2f} mrad")
print(f"Castigliano : v_C = {-v_castigliano:.2f} mm")
print(f"écart : {gap:.1f} %")
print(f"réactions en A : X = {shown(reactions[0]):.0f} N, "
      f"Y = {shown(reactions[1]):.0f} N, "
      f"M = {reactions[2] / N_MM_PER_KN_M:.2f} kN·m")
```

![Exercice 6, graphe exact de la déformée de la potence calculée par éléments finis (bleu) et position initiale (tirets gris), même échelle sur x et y, déplacements multipliés par 20 ; chaque élément est tracé avec ses fonctions d'Hermite. Nœud 2 (B) : u₂ = 14,11 mm vers la droite, θ₂ = −9,41 mrad (sens horaire) ; nœud 3 (C) : u₃ = 14,11 mm, v₃ = −23,56 mm, θ₃ = −12,95 mrad. Tableau : les mêmes valeurs que Castigliano (fil 4), écart 0 %](img/efp-deformee-ex3.svg)

**Sur le graphe.**

- **Poteau.** Il se courbe sous le moment constant $F L$ ; sa tête part de 14,11 mm vers la droite et tourne de $-9{,}41$ mrad.
- **Bras.** Il suit la rotation de la tête, comme un levier de 2 m ($2\,000 \times 9{,}41 \times 10^{-3} \approx 18{,}8$ mm), et fléchit en plus de 4,73 mm : C descend de 23,56 mm.
- **Tableau.** Les quatre valeurs des éléments finis sont celles de Castigliano.
- **Interprétation.** Deux éléments suffisent pour la potence : la méthode est exacte aux nœuds tant que les charges sont aux nœuds. Avec 23,56 mm, au-delà de $L/250 = 8$ mm, c'est le poteau qu'il faut raidir.

## Exercice 7 — Le bras haubané, poutre et barre dans un même modèle (exercice pivot : réduire la flèche de la potence)

**Difficulté : 5/5**

La flèche de 4,73 mm du bras gêne le positionnement des pièces.

On ajoute un hauban : un rond de 12 mm en acier ($S \approx 113{,}1$ mm²), articulé sur le poteau au nœud 3, 1 m au-dessus de l'encastrement du bras, et au bout du bras. Le bras reste l'IPE 180 de 2 m ($S_{\text{bras}} = 2\,395$ mm², $I_{Gz} = 1\,317$ cm⁴, $W_{el} = 146{,}3$ cm³), encastré au nœud 1 ; $F = 4\,905$ N au nœud 2.

En mm : nœud 1 (0 ; 0), nœud 2 (2 000 ; 0), nœud 3 (0 ; 1 000). On suppose le poteau infiniment raide.

1. Choisir les éléments et écrire le système réduit aux ddl $u_2$, $v_2$, $\theta_2$.
2. Résoudre, puis calculer l'effort dans le hauban, l'effort normal et le moment d'encastrement du bras.
3. Vérifier l'effort du hauban par une équation de compatibilité, puis conclure sur le gain et la résistance.

![Exercice 7 : le bras haubané à l'échelle : bras IPE 180 de 2 000 mm encastré au nœud 1 (0 ; 0), élément de poutre (bleu) ; hauban Ø 12 mm de 2 236 mm du nœud 3 (0 ; 1 000), sur le poteau, au nœud 2, élément de barre (vert), incliné de 26,6° ; F = 4 905 N vers le bas au nœud 2 ; ddl libres u2, v2, θ2](img/efp-hauban-montage.svg)

**Rappel.** [Éléments finis de barre](elements-finis-barres.md) : une barre de $i$ vers $j$, de cosinus directeurs $c$ et $s$, ajoute $k\,c^2$, $k\,c\,s$ et $k\,s^2$ au bloc $(u, v)$ de son nœud libre, avec $k = E S/\ell$, et porte $N = k\,(c\,\Delta u + s\,\Delta v)$.

**Rappel.** [Poutres hyperstatiques](../fil-4-stabilite-energie/poutres-hyperstatiques.md) : pour une structure hyperstatique de degré 1, on coupe la liaison en trop, on écrit que le déplacement au point coupé est compatible avec l'allongement de cette liaison, et on en tire l'effort inconnu.

**Solution**

1. **Modèle.** Un élément de poutre pour le bras (6 ddl, axe $x$), un élément de barre pour le hauban : $\ell_h \approx 2\,236$ mm, $c \approx 0{,}894$, $s \approx -0{,}447$, $k_h \approx 10\,622$ N/mm. Le hauban ne touche que le bloc $(u_2, v_2)$.
2. **Résultats.** $u_2 \approx -0{,}026$ mm, $v_2 \approx -1{,}586$ mm, $\theta_2 \approx -1{,}190$ mrad ; hauban $T \approx 7\,289$ N, $\sigma \approx 64{,}4$ MPa ; bras comprimé à $-6\,519$ N ; $M_1 \approx 3{,}29 \times 10^{6}$ N·mm.
3. **Compatibilité.** $T = |s|\,F\,\delta_1/(1/k_h + c^2/a + s^2 \delta_1) \approx 7\,289$ N, la même valeur. La flèche et le moment d'encastrement sont divisés par 3.

**Décision : on pose le hauban Ø 12. La flèche du bout passe de 4,73 à 1,59 mm, le moment d'encastrement de 9,81 à 3,29 × 10⁶ N·mm, et le hauban travaille à 64,4 MPa, sous les 156,7 MPa admis en S235 (235/1,5).**

::: demonstration

**Données.** $E = 210\,000$ MPa ; bras : $L = 2\,000$ mm, $S_{\text{bras}} = 2\,395$ mm², $I_{Gz} = 13{,}17 \times 10^{6}$ mm⁴ ; hauban : $S = 113{,}1$ mm², du nœud 3 (0 ; 1 000) au nœud 2 (2 000 ; 0) ; $F = 4\,905$ N vers le bas ; nœuds 1 et 3 bloqués.

**On cherche.** Les déplacements du nœud 2, l'effort $T$ du hauban, l'effort normal et le moment d'encastrement du bras.

**Raisonnement.** Démonstration directe : on additionne au nœud 2 le bloc de l'élément de poutre et celui de l'élément de barre, on résout le système 3 × 3, puis on contrôle $T$ par la méthode des compatibilités.

:::: calcul Le bras haubané
- [4] Bras horizontal : $a = E S_{\text{bras}}/L \approx 251\,475$ N/mm en traction-compression, $k = E\,I_{Gz}/L^3 \approx 345{,}7$ N/mm en flexion.
- [4] Hauban : $\ell_h = \sqrt{2\,000^2 + 1\,000^2} \approx 2\,236$ mm, $c = 2\,000/\ell_h \approx 0{,}894$, $s = -1\,000/\ell_h \approx -0{,}447$, $k_h = E S/\ell_h \approx 10\,622$ N/mm.
- [3] Bloc du nœud 2, poutre plus barre, en N/mm et N :

  $$\begin{bmatrix} a + c^2 k_h & c s\,k_h & 0 \\ c s\,k_h & 12k + s^2 k_h & -6Lk \\ 0 & -6Lk & 4L^2 k \end{bmatrix} \begin{Bmatrix} u_2 \\ v_2 \\ \theta_2 \end{Bmatrix} = \begin{Bmatrix} 0 \\ -F \\ 0 \end{Bmatrix}$$

- [4] Valeurs : $a + c^2 k_h \approx 259\,972$ ; $c s\,k_h \approx -4\,249$ ; $12k + s^2 k_h \approx 6\,273$ ; $6Lk \approx 4{,}149 \times 10^{6}$ ; $4L^2 k \approx 5{,}531 \times 10^{9}$.
- [4] Résolution : $u_2 \approx -0{,}0259$ mm, $v_2 \approx -1{,}586$ mm, $\theta_2 \approx -1{,}190 \times 10^{-3}$ rad.
- [4] Efforts : $T = k_h\,(c\,u_2 + s\,v_2) \approx 7\,289$ N ; $N_{\text{bras}} = a\,u_2 \approx -6\,519$ N ; $M_1 = -6Lk\,v_2 + 2L^2 k\,\theta_2 \approx 3{,}29 \times 10^{6}$ N·mm, soit $(F - T|s|)\,L$.
- [3] Compatibilité : la console sous $F - T|s|$ fléchit de $(F - T|s|)\,\delta_1$, avec $\delta_1 = L^3/(3 E I_{Gz})$ ; le bras raccourcit de $T c/a$ ; l'allongement du hauban vaut $T/k_h$.

  $$\frac{T}{k_h} = |s|\,(F - T|s|)\,\delta_1 - c\,\frac{T c}{a}$$

- [3] On regroupe les termes en $T$ dans le premier membre, puis on divise par leur coefficient :

  $$T = \frac{|s|\,F\,\delta_1}{1/k_h + c^2/a + s^2 \delta_1} \approx 7\,289 \text{ N}$$

- [4] Contraintes : hauban $T/S \approx 64{,}4$ MPa ; bras $M_1/W_{el} \approx 22{,}5$ MPa en flexion, plus 2,7 MPa de compression.
- [1] Résultat :

  $$v_2 \approx -1{,}586 \text{ mm} \qquad T \approx 7\,289 \text{ N} \qquad M_1 \approx 3{,}29 \times 10^{6} \text{ N·mm}$$

::::

**Conclusion.** Le hauban reprend 3 260 N de la charge verticale et presse le bras contre le poteau avec 6 519 N. La flèche tombe de 4,73 à 1,59 mm, et le calcul par compatibilité retrouve l'effort des éléments finis au newton près.

:::

```python run
import math

YOUNG = 210000.0            # MPa
ARM_LENGTH = 2000.0         # mm
ARM_AREA = 2395.0           # mm², IPE 180
ARM_INERTIA = 13.17e6       # mm4, IPE 180
ARM_MODULUS = 146.3e3       # mm3, W_el de l'IPE 180
TIE_DIAMETER = 12.0         # mm
TIE_TOP = (0.0, 1000.0)     # nœud 3, sur le poteau
TIP = (2000.0, 0.0)         # nœud 2
LOAD = 4905.0               # N, vers le bas au nœud 2
ALLOWED = 235.0 / 1.5       # MPa, S235


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


axial = YOUNG * ARM_AREA / ARM_LENGTH
bending = YOUNG * ARM_INERTIA / ARM_LENGTH ** 3
tie_area = math.pi * TIE_DIAMETER ** 2 / 4
tie_length = math.hypot(TIP[0] - TIE_TOP[0], TIP[1] - TIE_TOP[1])
c = (TIP[0] - TIE_TOP[0]) / tie_length
s = (TIP[1] - TIE_TOP[1]) / tie_length
tie = YOUNG * tie_area / tie_length
L = ARM_LENGTH
matrix = [[axial + c * c * tie, c * s * tie, 0.0, 0.0],
          [c * s * tie, 12 * bending + s * s * tie, -6 * L * bending, -LOAD],
          [0.0, -6 * L * bending, 4 * L * L * bending, 0.0]]
for col in range(3):                       # Gauss elimination
    for row in range(col + 1, 3):
        factor = matrix[row][col] / matrix[col][col]
        matrix[row] = [x - factor * y for x, y in zip(matrix[row], matrix[col])]
u = [0.0] * 3
for i in (2, 1, 0):
    u[i] = (matrix[i][3] - sum(matrix[i][j] * u[j] for j in range(i + 1, 3))) / matrix[i][i]
u2, v2, theta2 = u
tension = tie * (c * u2 + s * v2)
arm_force = axial * u2
clamp = -6 * L * bending * v2 + 2 * L * L * bending * theta2
delta1 = L ** 3 / (3 * YOUNG * ARM_INERTIA)
compat = abs(s) * LOAD * delta1 / (1 / tie + c * c / axial + s * s * delta1)
print(f"u2 = {fr(u2, 4)} mm, v2 = {fr(v2, 3)} mm, theta2 = {fr(theta2 * 1000, 3)} mrad")
print(f"hauban T = {fr(tension)} N (compatibilité : {fr(compat)} N), sigma = {fr(tension / tie_area, 1)} MPa")
print(f"bras N = {fr(arm_force)} N, M1 = {fr(clamp)} N.mm, sigma = {fr(clamp / ARM_MODULUS, 1)} MPa")
print(f"sans hauban : v2 = {fr(-LOAD * delta1, 2)} mm ; admis {fr(ALLOWED, 1)} MPa")
```

![Exercice 7 : graphes exacts de la déformée v(x) (mm) du bras IPE 180 de 2 m, encastré en x = 0 : sans hauban (orange), cubique jusqu'à −4,73 mm au bout ; avec hauban (bleu), cubique d'Hermite des ddl v2 = −1,586 mm et θ2 = −1,190 mrad ; hauban T = 7 289 N, flèche divisée par 3](img/efp-hauban-graphe.svg)

**Sur le graphe.**

- **Courbe orange.** Le bras seul, en console : 4,73 mm au bout.
- **Courbe bleue.** Le bras haubané : 1,59 mm au bout.
- **Bout.** La pente au bout passe de −3,55 à −1,19 mrad.
- **Interprétation.** Le hauban ajoute une raideur de barre au nœud du bout : un seul élément de chaque type suffit, et la flèche est divisée par 3 sans changer le profilé.

# Ce qu'il faut retenir

- Un élément de poutre a deux nœuds et, à chaque nœud, un déplacement et une rotation ; la déformée est interpolée par les fonctions d'Hermite :
  - $\boldsymbol{v = N_1 v_1 + N_2 \theta_1 + N_3 v_2 + N_4 \theta_2}$
- La matrice de rigidité vient de l'énergie de flexion :
  - $\boldsymbol{K_{ij} = \int_0^\ell E I_{Gz}\, B_i B_j\, dx}$
- Ses termes de base sont $12 E I_{Gz}/\ell^3$, $6 E I_{Gz}/\ell^2$, $4 E I_{Gz}/\ell$ et $2 E I_{Gz}/\ell$, en N et mm.
- Une charge uniforme $p$ se remplace par $p\ell/2$ à chaque nœud et deux couples :
  - $\boldsymbol{\pm p\,\ell^2/12}$
- Un élément de portique ajoute $u$ et la rigidité $E S/\ell$ ; en repère global :
  - $\boldsymbol{[K_e] = [T]^T [K'_e] [T]}$
- Charges aux nœuds : écart 0 % avec la RDM (4,73 mm pour le bras, 23,56 mm pour la potence). Charge répartie : nœuds exacts, moment à lire sur $[K_e]\{u_e\} - \{F_{\text{éq}}\}$.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Interpoler la déformée d'un élément | fonctions d'Hermite $N_1, \dots, N_4$ en $\xi = x/\ell$ | Les formules |
| Écrire la rigidité d'un élément de poutre | $[K_e] = \frac{E I_{Gz}}{\ell^3}[12, 6\ell, \dots]$ | Les formules |
| Calculer flèche et rotation d'une console | un élément, bloc $2 \times 2$ du nœud libre | Exemple travaillé |
| Assembler plusieurs éléments | tableau de localisation, blocs additionnés au nœud commun | Exercice 2 |
| Traiter une charge répartie | $\{F_{\text{éq}}\} = \int [N]^T p\,dx$ : $p\ell/2$ et $\pm p\ell^2/12$ | Exercice 3 |
| Lire le moment fléchissant | $[K_e]\{u_e\} - \{F_{\text{éq}}\}$ aux nœuds | Exercice 3 |
| Calculer un portique | élément à 6 degrés de liberté, $[T]^T [K'_e] [T]$ | Exercice 6 |
| Calculer une console à un élément | $v_2 = -F\ell^3/(3 E I_{Gz})$, exact | Exercice 1 |
| Traiter une poutre encastrée-appuyée | une seule inconnue $\theta_2$, réactions par $[K_e]\{u_e\} - \{F_{\text{éq}}\}$ | Exercice 4 |
| Calculer une poutre continue | une rotation par appui, moment sur appui exact | Exercice 5 |
| Combiner poutre et barre | blocs additionnés au nœud commun, contrôle par compatibilité | Exercice 7 |

# Ressources et liens

- [YouTube — éléments finis de poutre, matrice de rigidité, fonctions d'Hermite](https://www.youtube.com/results?search_query=%C3%A9l%C3%A9ment+fini+poutre+matrice+de+rigidit%C3%A9+fonctions+Hermite)
- [YouTube — méthode des éléments finis, portique plan, assemblage](https://www.youtube.com/results?search_query=m%C3%A9thode+des+%C3%A9l%C3%A9ments+finis+portique+plan+assemblage)
- [code_aster (EDF) — documentation de référence r3.08.01, éléments de poutre « exacts »](https://docaster-en-codeaster-doc-4113bb35b8213385c636b94f1536856d7f617.gitlab.io/manuals/man_r/r3/r3.08.01/index.html)
- [Université de Toulon, F. Golay — Théorèmes de l'énergie en théorie des poutres](https://freddy.univ-tln.fr/Doc/rdm_fr/3_Energie_3.html)
- [STAD — caractéristiques des poutrelles IPE](https://www.stad.fr/types-profils-ipe)
- [Tata Steel — profils creux carrés EN 10210 (Celsius)](https://web.archive.org/web/20240514162527/https://www.tatasteeleurope.com/construction/products/tube/structural-hollow-sections/blue-book/shs/celsius-s460nh)
- [Master Mécanique, fiche nationale RNCP38682 (France compétences)](https://www.francecompetences.fr/recherche/rncp/38682/)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
