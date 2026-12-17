---
id: Timmy-RDM-ELF-EFIN-002
titre: Éléments finis plans, le triangle à déformation constante
niveau: expert
classe: BAC+5
tags: [master, BC05, éléments finis, élément triangle, CST, contrainte plane, matrice B, matrice D, assemblage, test du patch, convergence, Kirsch, platine]
ordre: 4
resume: Une pièce plate (platine, gousset) se calcule en contrainte plane en la découpant en triangles à trois nœuds. Dans chaque triangle, le déplacement est linéaire, donc la déformation est constante (élément CST) ; la matrice de rigidité vaut Kₑ = t A Bᵀ D B. On assemble, on bloque les appuis, on résout K U = F. Le test du patch vérifie que l'élément reproduit un état de contrainte uniforme ; le raffinement du maillage fait converger le résultat. Application : la platine percée de la potence, Kt = 2,22 avec 32 triangles, 2,96 avec 512, contre 3 pour Kirsch.
---

> **Fil rouge 6 (élasticité et éléments finis)** · **Vient de** : [élasticité en trois dimensions](elasticite-3d.md) (contrainte plane, loi de Hooke), [éléments finis de barres](elements-finis-barres.md) (assemblage, conditions aux limites), [concentrations de contraintes](../fil-5-fatigue/concentrations-contraintes.md) (Kirsch, $K_t = 3$) · **Sert à** : [au-delà du comportement linéaire](au-dela-lineaire.md), calcul des pièces planes en bureau d'études

> **Programme officiel** · Master Mécanique, fiche nationale RNCP38682 (France compétences) · bloc RNCP38682BC05 « Résoudre des problèmes complexes en mobilisant les concepts fondamentaux de mécanique » (compétence « Dimensionner ou modéliser tout ou partie de systèmes mécaniques et énergétiques en mettant en place les méthodes analytiques ou numériques adaptées » : éléments finis plans, élément triangle à déformation constante, contrainte plane, assemblage, test du patch, convergence du maillage)

# Ce que la notion représente

## Une pièce plate n'est pas une poutre

La potence est fixée au sol par une **platine** : une tôle épaisse, percée de trous pour les boulons. Le bras en treillis tient par des **goussets**, des tôles découpées où se croisent les barres. Ces pièces sont plates, larges, et leur forme compte.

La théorie des poutres ne voit qu'une ligne moyenne : elle ignore le trou de la platine. Le cours [concentrations de contraintes](../fil-5-fatigue/concentrations-contraintes.md) a donné la réponse pour un trou rond dans une plaque infinie : $K_t = 3$ (Kirsch). Pour une forme quelconque, il n'existe pas de formule : on calcule par **éléments finis plans**.

::: facile
Une platine, un gousset : des tôles plates.
Une poutre se résume à une ligne : le trou lui échappe.
Pour un trou rond, Kirsch donne la réponse : 3.
Pour une autre forme, pas de formule.
On calcule par éléments finis.
:::

## On découpe la tôle en triangles

La tôle est mince et chargée dans son plan : c'est un état de **contrainte plane** ($\sigma_{zz} = 0$), vu dans le cours d'[élasticité en trois dimensions](elasticite-3d.md). Il reste deux déplacements inconnus en chaque point, $u$ selon $\vec{x}$ et $v$ selon $\vec{y}$.

On découpe la tôle en **triangles** : c'est le **maillage**. Les sommets sont les **nœuds**. On cherche $u$ et $v$ aux nœuds seulement ; dans chaque triangle, on suppose $u$ et $v$ **linéaires** en $x$ et $y$.

Une fonction linéaire a des dérivées constantes. Les déformations, dérivées des déplacements, sont donc **constantes** dans chaque triangle : c'est l'élément **CST** (*constant strain triangle*, triangle à déformation constante), le premier élément fini plan, publié par Turner, Clough, Martin et Topp en 1956.

::: facile
La tôle est mince : contrainte plane.
On cherche 2 déplacements, $u$ et $v$.
On découpe la tôle en triangles : le maillage.
Les sommets sont les nœuds.
Dans un triangle, le déplacement est linéaire.
Donc la déformation y est constante : triangle à déformation constante (CST).
:::

## Assez de triangles, et des triangles honnêtes

Une déformation constante par triangle ne suit pas un pic de contrainte : au bord d'un trou, la contrainte change vite, et un gros triangle n'en donne que la **moyenne**. Il faut donc des petits triangles là où la contrainte varie : on **raffine** le maillage et on regarde le résultat se stabiliser, c'est la **convergence**.

Avant cela, l'élément doit passer le **test du patch** : un petit groupe de triangles, soumis à un état de contrainte uniforme, doit le retrouver exactement. Un élément qui échoue risque de converger vers une fausse réponse.

```mermaid
flowchart TB
    A["Tôle plane :<br/>contrainte plane"] --> B["Maillage<br/>en triangles"]
    B --> C["Matrice B et D,<br/>Ke = t A BᵀDB"]
    C --> D["Assemblage,<br/>appuis, K U = F"]
    D --> E["Contraintes<br/>par élément"]
    E --> F["Test du patch<br/>et convergence"]
    F --> G["Comparaison<br/>à Kirsch : Kt"]
```

> **À retenir** : l'élément CST découpe une tôle en triangles où le déplacement est linéaire et la déformation constante ; il reproduit exactement un état uniforme (test du patch), mais il lui faut un maillage fin pour suivre un pic de contrainte : on vérifie toujours la convergence en raffinant.

::: facile
Un gros triangle donne la moyenne du pic : il le rate.
On met des petits triangles près du trou.
On raffine jusqu'à ce que le résultat se stabilise.
Avant, on vérifie l'élément avec le test du patch.
:::

# Les formules

Les unités de tous les calculs du cours sont le newton et le millimètre, donc les contraintes en MPa et les rigidités en N/mm. Hypothèses : petits déplacements, acier S235 élastique linéaire ($E = 210\,000$ MPa, $\nu = 0{,}3$), contrainte plane, épaisseur $t$ constante.

## Les fonctions de forme du triangle

Un triangle a trois nœuds $1$, $2$, $3$, de coordonnées $(x_i\,;\,y_i)$, numérotés dans le **sens trigonométrique**. Son aire $A$ se calcule par le déterminant :

$$2A = (x_2 - x_1)(y_3 - y_1) - (x_3 - x_1)(y_2 - y_1)$$

Le déplacement s'interpole entre les nœuds par trois **fonctions de forme** $N_i(x, y)$, linéaires :

$$u(x, y) = \sum_{i=1}^{3} N_i(x, y)\,u_i \qquad N_i(x, y) = \frac{a_i + b_i\,x + c_i\,y}{2A}$$

avec $b_1 = y_2 - y_3$, $c_1 = x_3 - x_2$, $a_1 = x_2\,y_3 - x_3\,y_2$, et les autres par permutation circulaire $1 \to 2 \to 3 \to 1$. Même chose pour $v$ avec les $v_i$.

**Ce que cela représente.**

- **Données.** Les coordonnées des trois nœuds ; les six **degrés de liberté** $u_1, v_1, u_2, v_2, u_3, v_3$, rangés dans $\{u_e\}$.
- **Méthode.** $N_1$ vaut 1 au nœud 1 et 0 aux nœuds 2 et 3 : $N_1(x_1, y_1) = 1$ et $N_1(x_2, y_2) = N_1(x_3, y_3) = 0$.
- **Résultat.** $u(x_i, y_i) = u_i$ en chaque nœud, et $N_1 + N_2 + N_3 = 1$ partout.
- **Interprétation.** Le champ est un plan qui passe par les trois valeurs nodales : on peut l'écrire, il ne reste que six nombres à trouver.

![Triangle à trois nœuds à déformation constante (CST) : 1. nœuds 1, 2, 3 numérotés dans le sens trigonométrique, deux déplacements par nœud, u selon x (orange) et v selon y (bleu), soit six degrés de liberté ; 2. fonction de forme N1 du nœud 1 : elle vaut 1 au nœud 1, 0 sur le côté 23, et ses lignes de niveau 0,25 ; 0,5 ; 0,75 sont parallèles au côté 23](img/efc-triangle.svg)

## La matrice B : des déplacements aux déformations

On range les déformations planes dans un vecteur, en **notation de Voigt** avec la distorsion $\gamma_{xy} = 2\,\varepsilon_{xy}$ :

$$\{\varepsilon\} = \begin{Bmatrix} \varepsilon_{xx} \\ \varepsilon_{yy} \\ \gamma_{xy} \end{Bmatrix} = \begin{Bmatrix} \partial u / \partial x \\ \partial v / \partial y \\ \partial u / \partial y + \partial v / \partial x \end{Bmatrix} = [B]\,\{u_e\}$$

En dérivant les fonctions de forme, $\partial N_i / \partial x = b_i / (2A)$ et $\partial N_i / \partial y = c_i / (2A)$, d'où la matrice $[B]$, de 3 lignes et 6 colonnes :

$$[B] = \frac{1}{2A}\begin{bmatrix} b_1 & 0 & b_2 & 0 & b_3 & 0 \\ 0 & c_1 & 0 & c_2 & 0 & c_3 \\ c_1 & b_1 & c_2 & b_2 & c_3 & b_3 \end{bmatrix}$$

**Ce que cela représente.**

- **Données.** Les $b_i$ et $c_i$, différences de coordonnées des nœuds, et l'aire $A$.
- **Méthode.** On dérive $u = \sum N_i u_i$ : $\varepsilon_{xx} = \sum (b_i / 2A)\,u_i$, de même pour les deux autres lignes.
- **Résultat.** $[B]$ ne contient que des constantes : $\{\varepsilon\} = [B]\{u_e\}$ est **constant** dans le triangle.
- **Interprétation.** C'est le nom de l'élément : triangle à déformation constante. Il ne peut pas représenter un gradient de contrainte à l'intérieur d'un triangle.

Voici le détail de la dérivation de la fonction $u(x, y)$.

:::: calcul Dérivées de la fonction u(x, y) dans le triangle
- [3] On écrit $u$ avec les fonctions de forme : $u(x, y) = \sum_i (a_i + b_i\,x + c_i\,y)\,u_i / (2A)$.
- [4] Les $a_i$, $b_i$, $c_i$, $u_i$ et $A$ sont des nombres : seuls $x$ et $y$ varient. La dérivée de $b_i\,x$ par rapport à $x$ vaut $b_i$, celle de $a_i$ et de $c_i\,y$ vaut 0.
- [3] D'où la première ligne de $[B]$ :

  $$\varepsilon_{xx} = \frac{\partial u}{\partial x} = \frac{b_1\,u_1 + b_2\,u_2 + b_3\,u_3}{2A}$$

- [4] De même, $\partial v / \partial y = \sum c_i\,v_i / (2A)$, et la distorsion additionne $\partial u / \partial y = \sum c_i\,u_i / (2A)$ et $\partial v / \partial x = \sum b_i\,v_i / (2A)$.
- [1] Résultat : les trois déformations sont des combinaisons des six déplacements nodaux à coefficients constants,

  $$\{\varepsilon\} = [B]\,\{u_e\} \qquad [B] \text{ constante dans le triangle}$$

::::

## La matrice D : la loi de Hooke en contrainte plane

Le cours d'[élasticité en trois dimensions](elasticite-3d.md) donne la loi de Hooke avec $\sigma_{zz} = 0$. En notation de Voigt :

$$\{\sigma\} = \begin{Bmatrix} \sigma_{xx} \\ \sigma_{yy} \\ \sigma_{xy} \end{Bmatrix} = [D]\,\{\varepsilon\} \qquad [D] = \frac{E}{1 - \nu^2}\begin{bmatrix} 1 & \nu & 0 \\ \nu & 1 & 0 \\ 0 & 0 & \dfrac{1 - \nu}{2} \end{bmatrix}$$

**Ce que cela représente.**

- **Données.** Acier S235 : $E = 210\,000$ MPa et $\nu = 0{,}3$.
- **Méthode.** Comme $1 - \nu^2 = (1 - \nu)(1 + \nu)$, le terme $D_{33}$ se simplifie en module de Coulomb, puis on fait l'application numérique :

  $$D_{33} = \frac{E}{1 - \nu^2} \times \frac{1 - \nu}{2} = \frac{E}{2(1 + \nu)} = G \qquad \frac{E}{1 - \nu^2} = \frac{210\,000}{0{,}91} \approx 230\,769 \text{ MPa} \qquad G = \frac{210\,000}{2{,}6} \approx 80\,769 \text{ MPa}$$

- **Résultat.** $\sigma_{xx} = 230\,769\,(\varepsilon_{xx} + 0{,}3\,\varepsilon_{yy})$ et $\sigma_{xy} = 80\,769\,\gamma_{xy}$, en MPa.
- **Interprétation.** Comme $\{\varepsilon\}$, la contrainte $\{\sigma\}$ est constante dans chaque triangle : une seule valeur par élément.

## La matrice de rigidité élémentaire

L'énergie de déformation d'un triangle d'épaisseur $t$ est l'intégrale, sur son volume, de la densité d'énergie vue en [élasticité en trois dimensions](elasticite-3d.md) :

$$U_e = \frac{1}{2}\int_{V_e} \{\varepsilon\}^{T}\{\sigma\}\,dV$$

Comme tout y est constant, l'intégrale vaut le volume $t\,A$ fois l'intégrande. On identifie le résultat à la forme $U_e = \tfrac{1}{2}\{u_e\}^{T}[K_e]\{u_e\}$, ce qui définit la **matrice de rigidité élémentaire** :

$$[K_e] = t\,A\,[B]^{T}[D]\,[B]$$

**Ce que cela représente.**

- **Données.** $[B]$ (3 × 6), $[D]$ (3 × 3), l'épaisseur $t$ et l'aire $A$.
- **Méthode.** Le produit $[B]^{T}[D][B]$ a 6 lignes et 6 colonnes. Comme $t\,A/(2A)^2 = t/(4A)$, le terme diagonal du déplacement $u_i$ vaut :

  $$k_{u_i u_i} = \frac{t}{4A}\left(D_{11}\,b_i^2 + D_{33}\,c_i^2\right)$$

- **Résultat.** $[K_e]$ est une matrice 6 × 6 symétrique, en N/mm, qui relie les six efforts nodaux aux six déplacements : $\{f_e\} = [K_e]\{u_e\}$.
- **Interprétation.** C'est l'équivalent, pour un triangle, du $ES/L$ de la [barre](elements-finis-barres.md) : on l'assemble exactement de la même façon.

Voici le passage de l'énergie à la matrice.

:::: calcul De l'énergie U_e à la matrice [K_e]
- [3] On remplace $\{\varepsilon\} = [B]\{u_e\}$ et $\{\sigma\} = [D][B]\{u_e\}$ ; la transposée d'un produit inverse l'ordre : $\{\varepsilon\}^{T} = \{u_e\}^{T}[B]^{T}$.
- [4] L'intégrande vaut $\{u_e\}^{T}[B]^{T}[D][B]\{u_e\}$ ; aucun de ses facteurs ne dépend de $x$, $y$ ou $z$.
- [3] L'intégrale d'une constante sur le triangle d'épaisseur $t$ vaut cette constante fois le volume $t\,A$ :

  $$U_e = \frac{1}{2}\,\{u_e\}^{T}\left(t\,A\,[B]^{T}[D][B]\right)\{u_e\}$$

- [4] $[D]$ est symétrique, donc $[B]^{T}[D][B]$ l'est aussi : sa transposée vaut $[B]^{T}[D]^{T}[B] = [B]^{T}[D][B]$.
- [1] Résultat, par identification avec l'énergie écrite à l'aide de la rigidité, $U_e = \tfrac{1}{2}\{u_e\}^{T}[K_e]\{u_e\}$ :

  $$[K_e] = t\,A\,[B]^{T}[D]\,[B]$$

::::

## Les efforts nodaux d'une pression sur un bord

Un bord de longueur $L$ porte une contrainte $p$ (une **traction** répartie, en MPa) sur l'épaisseur $t$. On la remplace par des forces aux deux nœuds du bord, celles qui travaillent autant qu'elle : ce sont les **forces nodales équivalentes**.

$$f_i = \int_{\text{bord}} N_i\,p\,t\,ds = \frac{p\,t\,L}{2} \quad \text{si } p \text{ est uniforme}$$

**Ce que cela représente.**

- **Données.** Bord de longueur $L$, épaisseur $t$, contrainte $p$ ; sur ce bord, $N_i$ va linéairement de 1 à 0.
- **Méthode.** L'aire sous une fonction linéaire de 1 à 0 sur la longueur $L$ est un triangle : $\int N_i\,ds = L/2$.
- **Résultat.** Chaque nœud reçoit la moitié de la résultante : $f_i = p\,t\,L/2$.
- **Interprétation.** Si $p$ varie (Kirsch, exercice 6), on intègre par la méthode de Gauss à deux points : deux points placés à $0{,}211\,L$ et $0{,}789\,L$, de poids $L/2$, exacte jusqu'au degré 3.

## Le test du patch et la convergence

Le **test du patch** (Irons, repris par Zienkiewicz, Taylor et Zhu) : on prend un petit groupe d'éléments de formes quelconques, avec au moins un nœud intérieur. On impose sur les nœuds du bord un champ **linéaire** :

$$u = \alpha_0 + \alpha_1\,x + \alpha_2\,y \qquad v = \beta_0 + \beta_1\,x + \beta_2\,y$$

L'élément passe le test si le calcul retrouve ce champ aux nœuds intérieurs et la même contrainte dans tous les éléments.

**Ce que cela représente.**

- **Données.** Un champ linéaire, donc une déformation et une contrainte uniformes, solution exacte de l'élasticité sans force de volume.
- **Méthode.** Le CST contient tous les champs linéaires : $u = \sum N_i\,u_i$ reproduit exactement $\alpha_0 + \alpha_1 x + \alpha_2 y$ si $u_i = \alpha_0 + \alpha_1 x_i + \alpha_2 y_i$.
- **Résultat.** Le CST passe le test, à l'arrondi de la machine près (exercice 3) : $\sigma_{\text{EF}} = \sigma_{\text{exact}}$ dans chaque élément.
- **Interprétation.** Quand les triangles rapetissent, toute contrainte régulière devient presque uniforme sur chacun d'eux : c'est ce qui permet la **convergence**.

Pour un maillage de triangles de taille $h$ et une solution régulière, la théorie donne l'ordre de l'erreur (Zienkiewicz, Taylor et Zhu, chapitre sur la convergence) :

$$\text{erreur sur } u = O(h^2) \qquad \text{erreur sur } \sigma = O(h)$$

**Ce que cela représente.**

- **Données.** $h$, la taille des éléments ; $O(h)$ veut dire « proportionnelle à $h$ quand $h$ tend vers 0 ».
- **Méthode.** Diviser $h$ par 2 : l'erreur sur $u$ est divisée par environ $2^2 = 4$, celle sur $\sigma$ par environ 2.
- **Résultat.** Les contraintes convergent **moins vite** que les déplacements : erreur sur $\sigma \approx C\,h$.
- **Interprétation.** Pour un pic de contrainte, on raffine **localement**, là où la contrainte varie vite, et on vérifie que la valeur se stabilise.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $u_i$, $v_i$ | déplacements du nœud $i$ selon $\vec{x}$ et $\vec{y}$ (mm) | $u_2 = 0{,}00934$ mm au bout du plat |
| $\{U\}$, $\{F\}$ | déplacements et efforts nodaux de toute la structure | 8 inconnues pour le plat, 50 pour la platine grossière |
| $N_i(x, y)$ | fonction de forme du nœud $i$, linéaire | 1 au nœud $i$, 0 aux deux autres |
| $A$, $t$ | aire du triangle (mm²), épaisseur de la tôle (mm) | 5 000 mm², 10 mm |
| $[B]$ | matrice 3 × 6 des dérivées des fonctions de forme (1/mm) | coefficients $b_i/(2A)$, $c_i/(2A)$ |
| $[D]$ | loi de Hooke en contrainte plane (MPa) | $E/(1 - \nu^2) \approx 230\,769$ MPa |
| $[K_e]$, $[K]$ | rigidité de l'élément (6 × 6), de la structure (N/mm) | $k_{u_2 u_2} \approx 1\,903\,846$ N/mm |
| $\gamma_{xy}$ | distorsion, $2\,\varepsilon_{xy}$ (Voigt) | $1{,}25 \cdot 10^{-5}$ à l'exercice 1 |
| $m$ | nombre de divisions du maillage de la platine | 4 (32 triangles) à 64 (8 192 triangles) |
| $K_t$ | coefficient de concentration de contrainte | 3 (Kirsch), 2,22 avec $m = 4$ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Élasticité 3D :<br/>contrainte plane,<br/>matrice D"] --> K["Éléments finis plans :<br/>triangle CST"]
    B["Éléments finis<br/>de barres :<br/>assemblage"] --> K
    C["Concentrations<br/>de contraintes :<br/>Kirsch, Kt = 3"] --> K
    K --> D["Au-delà<br/>du linéaire"]
```

Ce cours reprend trois cours déjà vus :

- l'[élasticité en trois dimensions](elasticite-3d.md) donne la contrainte plane et la matrice $[D]$ ;
- les [éléments finis de barres](elements-finis-barres.md) ont installé la démarche : rigidité élémentaire, tableau de localisation, assemblage, conditions aux limites, résolution de $[K]\{U\} = \{F\}$ ; les [éléments finis de poutres](elements-finis-poutres.md) l'ont étendue aux rotations ;
- les [concentrations de contraintes](../fil-5-fatigue/concentrations-contraintes.md) ont posé la platine percée et la solution de Kirsch, référence de l'exercice 6.

Il prépare le cours [au-delà du comportement linéaire](au-dela-lineaire.md) : au bord du trou, le pic dépasse vite $R_e$ ; un logiciel d'éléments finis non linéaire reprend le même maillage, avec une loi élastoplastique à la place de $[D]$.

# Exemple travaillé

**Un plat d'attache de la potence, de 200 mm × 50 mm et 10 mm d'épaisseur, en acier S235, est tiré par la charge du palan, $F = 4\,905$ N, répartie sur son bout. Le calculer avec deux triangles CST et comparer à la traction simple.**

Hypothèses : contrainte plane, petits déplacements, élasticité linéaire ; unités N et mm.

**Étape 1, discrétiser.** Quatre nœuds : 1 (0 ; 0), 2 (200 ; 0), 3 (200 ; 50), 4 (0 ; 50). Deux éléments, numérotés dans le sens trigonométrique : l'élément 1 a les nœuds (1, 2, 3), l'élément 2 les nœuds (1, 3, 4). Huit degrés de liberté, de $u_1$ à $v_4$.

![Exemple travaillé, à l'échelle : plat de 200 mm × 50 mm, épaisseur 10 mm, maillé par deux triangles (éléments 1 et 2, nœuds 1 à 4) ; nœud 1 articulé (u = v = 0), nœud 4 sur un appui qui bloque seulement u ; F/2 = 2 452,5 N aux nœuds 2 et 3, dans le sens réel ; en tirets, la déformée amplifiée 3 000 fois : u = 0,00934 mm aux nœuds 2 et 3, σxx = 9,81 MPa dans les deux éléments](img/efc-plat.svg)

**Étape 2, les matrices élémentaires.** Les deux triangles ont la même aire, $2A = 200 \times 50 = 10\,000$ mm². Pour l'élément 1, $b = (-50\,;\,50\,;\,0)$ et $c = (0\,;\,-200\,;\,200)$ :

$$[B_1] = \frac{1}{10\,000}\begin{bmatrix} -50 & 0 & 50 & 0 & 0 & 0 \\ 0 & 0 & 0 & -200 & 0 & 200 \\ 0 & -50 & -200 & 50 & 200 & 0 \end{bmatrix}$$

Pour l'élément 2, $b = (0\,;\,50\,;\,-50)$ et $c = (-200\,;\,0\,;\,200)$. On calcule $[K_e] = t\,A\,[B]^{T}[D][B]$ avec $t\,A = 10 \times 5\,000 = 50\,000$ mm³. Par exemple, pour $u_2$ dans l'élément 1 ($b_2 = 50$, $c_2 = -200$) :

$$k_{u_2 u_2} = \frac{t}{4A}\left(D_{11}\,b_2^2 + D_{33}\,c_2^2\right) = \frac{10}{20\,000}\left(230\,769 \times 50^2 + 80\,769 \times 200^2\right) \approx 1\,903\,846 \text{ N/mm}$$

**Étape 3, assembler.** Le tableau de localisation range les six degrés de liberté de chaque élément dans les huit de la structure :

| Élément | Nœuds | Degrés de liberté globaux |
|---|---|---|
| 1 | 1, 2, 3 | $u_1, v_1, u_2, v_2, u_3, v_3$ |
| 2 | 1, 3, 4 | $u_1, v_1, u_3, v_3, u_4, v_4$ |

On ajoute chaque terme de $[K_e]$ à la case correspondante de $[K]$ (8 × 8). Les termes de $u_3$, $v_3$ reçoivent la contribution des deux éléments.

**Étape 4, les conditions aux limites.** Le nœud 1 est articulé : $u_1 = v_1 = 0$. Le nœud 4 glisse le long du mur : $u_4 = 0$, $v_4$ libre, pour laisser le plat se contracter (effet Poisson). On supprime les lignes et les colonnes de $u_1$, $v_1$ et $u_4$ : il reste 5 inconnues.

Les efforts sont $F/2 = 2\,452{,}5$ N selon $\vec{x}$ aux nœuds 2 et 3 : la force est uniforme sur le bout, partagée à parts égales.

**Étape 5, résoudre.** On met en facteur une rigidité de référence, choisie pour que les coefficients restants soient des nombres simples :

$$k_0 = \frac{E\,t}{100\,(1 - \nu^2)} = \frac{210\,000 \times 10}{100 \times 0{,}91} \approx 23\,076{,}9 \text{ N/mm}$$

Par exemple, $u_2$ n'appartient qu'à l'élément 1, donc $K_{u_2 u_2} = 82{,}5\,k_0 \approx 1\,903\,846$ N/mm, la valeur de l'étape 2. Le système réduit, rangé dans l'ordre $u_2, v_2, u_3, v_3, v_4$, s'écrit :

$$k_0\begin{bmatrix} 82{,}5 & -32{,}5 & -70 & 15 & 0 \\ -32{,}5 & 204{,}375 & 17{,}5 & -200 & 0 \\ -70 & 17{,}5 & 82{,}5 & 0 & 15 \\ 15 & -200 & 0 & 204{,}375 & -4{,}375 \\ 0 & 0 & 15 & -4{,}375 & 204{,}375 \end{bmatrix}\begin{Bmatrix} u_2 \\ v_2 \\ u_3 \\ v_3 \\ v_4 \end{Bmatrix} = \begin{Bmatrix} 2\,452{,}5 \\ 0 \\ 2\,452{,}5 \\ 0 \\ 0 \end{Bmatrix}$$

:::: calcul Résolution de [K]{U} = {F} pour le plat
- [3] On élimine les inconnues une à une par la méthode de Gauss avec pivot partiel (programme ci-dessous) ; c'est la même résolution qu'au cours des [barres](elements-finis-barres.md).
- [2] Le programme trouve :

  $$u_2 = u_3 \approx 0{,}009343 \text{ mm} \qquad v_2 = 0 \qquad v_3 = v_4 \approx -0{,}000701 \text{ mm}$$

- [4] On vérifie la première équation à la main, avec les valeurs non arrondies $u_2 = u_3 = 0{,}00934286$ mm, $v_2 = 0$ et $v_3 = -0{,}00070071$ mm. Les termes en $u_2$ et $u_3$ donnent $k_0\,(82{,}5 - 70) \times 0{,}00934286 \approx 2\,695{,}05$ N ; le terme en $v_3$ donne $15\,k_0 \times (-0{,}00070071) \approx -242{,}55$ N.
- [4] On additionne : $2\,695{,}05 - 242{,}55 = 2\,452{,}50$ N, le second membre. La dernière équation, avec $v_3 = v_4$, donne $k_0\,(15 \times 0{,}00934286 + 200 \times (-0{,}00070071)) \approx 0$, juste aussi.
- [1] Résultat :

  $$u_2 = u_3 \approx 0{,}00934 \text{ mm} \qquad v_3 = v_4 \approx -0{,}000701 \text{ mm}$$

::::

**Étape 6, les contraintes et les réactions.** Dans l'élément 1, $\{\varepsilon\} = [B_1]\{u_e\}$ :

$$\varepsilon_{xx} = \frac{b_2\,u_2}{2A} = \frac{50 \times 0{,}0093429}{10\,000} \approx 4{,}671 \cdot 10^{-5} \qquad \varepsilon_{yy} = \frac{c_3\,v_3}{2A} = \frac{200 \times (-0{,}00070071)}{10\,000} \approx -1{,}401 \cdot 10^{-5}$$

La loi de Hooke en contrainte plane donne alors :

$$\sigma_{xx} = \frac{E}{1 - \nu^2}\left(\varepsilon_{xx} + \nu\,\varepsilon_{yy}\right) = 230\,769 \times (4{,}671 - 0{,}3 \times 1{,}401) \cdot 10^{-5} \approx 9{,}81 \text{ MPa}$$

De même, $\sigma_{yy} = 230\,769 \times (-1{,}401 + 0{,}3 \times 4{,}671) \cdot 10^{-5} \approx 0$ et $\sigma_{xy} = 0$. L'élément 2 donne les mêmes valeurs. Les réactions, $[K]\{U\}$ sur les lignes bloquées, valent $-2\,452{,}5$ N aux nœuds 1 et 4 selon $\vec{x}$ : elles équilibrent $F$.

**Étape 7, comparer à la RDM.** En [traction simple](../fil-1-bases/traction-compression.md), avec $S = 50 \times 10 = 500$ mm² :

$$\sigma = \frac{F}{S} = \frac{4\,905}{500} = 9{,}81 \text{ MPa} \qquad \Delta L = \frac{F\,L}{E\,S} = \frac{4\,905 \times 200}{210\,000 \times 500} \approx 0{,}00934 \text{ mm}$$

L'écart est nul (0 %), et la contraction $\Delta h = -\nu\,\sigma\,h/E \approx -0{,}000701$ mm est retrouvée aussi. Ce n'est pas un hasard : le champ exact, $u = \sigma x/E$ et $v = -\nu \sigma y/E$, est linéaire, et le CST reproduit exactement tout champ linéaire.

```python run
E = 210000.0          # MPa, acier S235
NU = 0.3
THICK = 10.0          # mm
FORCE = 4905.0        # N
LENGTH, HEIGHT = 200.0, 50.0          # mm
NODES = [(0.0, 0.0), (LENGTH, 0.0), (LENGTH, HEIGHT), (0.0, HEIGHT)]
ELEMENTS = [(0, 1, 2), (0, 2, 3)]     # sens trigonométrique
DOF_COUNT = 2 * len(NODES)            # u et v à chaque noeud
FIXED = (0, 1, 6)                     # u1, v1, u4


def d_matrix():
    """Loi de Hooke en contrainte plane (MPa)."""
    c = E / (1 - NU ** 2)
    return [[c, c * NU, 0], [c * NU, c, 0], [0, 0, c * (1 - NU) / 2]]


def b_matrix(points):
    """Matrice [B] (3 x 6) et aire du triangle."""
    (x1, y1), (x2, y2), (x3, y3) = points
    two_area = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)
    b = (y2 - y3, y3 - y1, y1 - y2)
    c = (x3 - x2, x1 - x3, x2 - x1)
    rows = [[0.0] * 6 for _ in range(3)]
    for i in range(3):
        rows[0][2 * i] = b[i] / two_area
        rows[1][2 * i + 1] = c[i] / two_area
        rows[2][2 * i] = c[i] / two_area
        rows[2][2 * i + 1] = b[i] / two_area
    return rows, two_area / 2


def element_stiffness(points):
    """[Ke] = t A [B]^T [D] [B] (N/mm)."""
    b, area = b_matrix(points)
    d = d_matrix()
    db = [[sum(d[i][k] * b[k][j] for k in range(3)) for j in range(6)]
          for i in range(3)]
    return [[THICK * area * sum(b[k][i] * db[k][j] for k in range(3))
             for j in range(6)] for i in range(6)]


def gauss_solve(k, f):
    """Résout [K]{U} = {F} par Gauss avec pivot partiel."""
    n = len(f)
    a = [k[i][:] + [f[i]] for i in range(n)]
    for p in range(n):
        best = max(range(p, n), key=lambda i: abs(a[i][p]))
        a[p], a[best] = a[best], a[p]
        for i in range(p + 1, n):
            factor = a[i][p] / a[p][p]
            for j in range(p, n + 1):
                a[i][j] -= factor * a[p][j]
    u = [0.0] * n
    for i in range(n - 1, -1, -1):
        known = sum(a[i][j] * u[j] for j in range(i + 1, n))
        u[i] = (a[i][n] - known) / a[i][i]
    return u


k = [[0.0] * DOF_COUNT for _ in range(DOF_COUNT)]
for tri in ELEMENTS:                       # assemblage
    ke = element_stiffness([NODES[q] for q in tri])
    dofs = [2 * q + d for q in tri for d in (0, 1)]
    for i, di in enumerate(dofs):
        for j, dj in enumerate(dofs):
            k[di][dj] += ke[i][j]
f = [0.0] * DOF_COUNT
f[2] = f[4] = FORCE / 2                    # F/2 en x aux noeuds 2 et 3
free = [i for i in range(DOF_COUNT) if i not in FIXED]
u_free = gauss_solve([[k[i][j] for j in free] for i in free],
                     [f[i] for i in free])
u = [0.0] * DOF_COUNT
for dof, value in zip(free, u_free):
    u[dof] = value
print(f"u2 = u3 = {u[2]:.6f} mm ; v3 = v4 = {u[7]:.6f} mm")
d = d_matrix()
for n, tri in enumerate(ELEMENTS, start=1):
    b, _ = b_matrix([NODES[q] for q in tri])
    ue = [u[2 * q + dd] for q in tri for dd in (0, 1)]
    eps = [sum(b[i][j] * ue[j] for j in range(6)) for i in range(3)]
    sig = [sum(d[i][j] * eps[j] for j in range(3)) for i in range(3)]
    print(f"élément {n} : sigma_xx = {sig[0]:.2f} MPa, "
          f"sigma_yy = {abs(sig[1]):.2f} MPa")
reaction = sum(k[0][j] * u[j] for j in range(DOF_COUNT))
print(f"réaction en x au noeud 1 = {reaction:.1f} N")
area = HEIGHT * THICK
print(f"RDM : sigma = {FORCE / area:.2f} MPa, "
      f"allongement = {FORCE * LENGTH / (E * area):.6f} mm")
```

**Sur le schéma.**

- **Maillage.** Deux triangles séparés par la diagonale 1-3, nœuds dans des cercles, éléments dans des carrés.
- **Appuis.** L'articulation au nœud 1 et l'appui à rouleaux au nœud 4, qui bloque $u_4$ seulement : le plat peut se contracter en hauteur.
- **Déformée.** Le rectangle s'allonge de 0,00934 mm (× 3 000 sur le dessin) et s'amincit, sans se gauchir : les deux triangles restent dans le même état.
- **Interprétation.** Deux éléments suffisent quand la contrainte est uniforme ; tout l'intérêt du maillage fin apparaît quand elle ne l'est plus, au bord d'un trou.

# Pièges classiques

> **Piège classique** : numéroter un triangle dans le sens horaire. Le déterminant $2A$ devient négatif, l'aire aussi, et $[K_e] = t\,A\,[B]^{T}[D][B]$ change de signe : la structure semble « pousser » au lieu de résister. On numérote toujours les nœuds de chaque élément dans le sens trigonométrique, ou l'on prend $|A|$ en gardant les $b_i$, $c_i$ cohérents.

> **Piège n°2** : lire la contrainte d'un élément comme la contrainte au bord. Un CST donne une seule valeur, la moyenne sur le triangle. Avec 32 triangles, l'élément qui touche le trou de la platine donne 110,8 MPa pour un pic de 150 MPa : $K_t$ semble valoir 2,22 au lieu de 3. On raffine jusqu'à stabilisation.

> **Piège n°3** : oublier un blocage, ou en mettre trop. Sans $u_4 = 0$ dans l'exemple travaillé, le plat tourne autour du nœud 1 : $[K]$ est singulière, le pivot tombe à 0. Avec $v_4 = 0$ en plus, la contraction de Poisson est empêchée : une fausse $\sigma_{yy}$ apparaît. On bloque juste les mouvements de corps rigide (deux translations, une rotation).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les fonctions de forme d'un triangle quelconque

**Difficulté : 1/5**

Un triangle CST a ses nœuds en 1 (10 ; 10), 2 (50 ; 20) et 3 (20 ; 40), en mm, numérotés dans le sens trigonométrique. Le calcul a donné les déplacements horizontaux $u_1 = 0$, $u_2 = 0{,}02$ mm et $u_3 = 0{,}01$ mm.

1. Calculer $2A$, puis les coefficients $a_i$, $b_i$, $c_i$ des trois fonctions de forme.
2. Vérifier que $N_1$ vaut 1 au nœud 1 et $1/3$ au centre de gravité.
3. Calculer $u$ au point P (30 ; 25), intérieur au triangle.

**Solution**

1. **Coefficients.** $2A = 1\,100$ mm² ; $a = (1\,600\,;\,-200\,;\,-300)$, $b = (-20\,;\,30\,;\,-10)$, $c = (-30\,;\,-10\,;\,40)$.
2. **Contrôles.** $N_1(10\,;\,10) = 1\,100/1\,100 = 1$ ; au centre de gravité $(80/3\,;\,70/3)$, $N_1 = 1/3$.
3. **Interpolation.** $N_1(P) \approx 0{,}227$, $N_2(P) \approx 0{,}409$, $N_3(P) \approx 0{,}364$ ; $u(P) \approx 0{,}0118$ mm.

::: demonstration

**Données.** Nœuds 1 (10 ; 10), 2 (50 ; 20), 3 (20 ; 40) en mm ; $u_1 = 0$, $u_2 = 0{,}02$, $u_3 = 0{,}01$ mm ; P (30 ; 25).

**On cherche.** L'aire, les fonctions de forme et le déplacement $u(P)$.

**Raisonnement.** Démonstration directe : on applique les formules de $2A$ et des coefficients, puis l'interpolation $u = \sum N_i\,u_i$.

:::: calcul Le triangle quelconque
- [3] Double aire par le déterminant :

  $$2A = (50 - 10)(40 - 10) - (20 - 10)(20 - 10) = 1\,200 - 100 = 1\,100 \text{ mm}^2$$

- [4] Coefficients du nœud 1 : $b_1 = y_2 - y_3 = -20$, $c_1 = x_3 - x_2 = -30$, $a_1 = x_2 y_3 - x_3 y_2 = 2\,000 - 400 = 1\,600$ ; les autres par permutation circulaire.
- [4] Contrôle : $a_1 + a_2 + a_3 = 1\,100 = 2A$, $\sum b_i = 0$ et $\sum c_i = 0$, ce qui donne $N_1 + N_2 + N_3 = 1$ partout.
- [4] Au centre de gravité, $N_1 = (1\,600 - 20 \times 80/3 - 30 \times 70/3)/1\,100 = (1\,100/3)/1\,100 = 1/3$.
- [3] Au point P :

  $$N_1(P) = \frac{1\,600 - 20 \times 30 - 30 \times 25}{1\,100} = \frac{250}{1\,100} \approx 0{,}227$$

- [4] De même, $N_2(P) = 450/1\,100 \approx 0{,}409$ et $N_3(P) = 400/1\,100 \approx 0{,}364$.
- [1] Résultat :

  $$u(P) = N_2(P)\,u_2 + N_3(P)\,u_3 = 0{,}409 \times 0{,}02 + 0{,}364 \times 0{,}01 \approx 0{,}0118 \text{ mm}$$

::::

**Conclusion.** Le point P se déplace de 0,0118 mm : une moyenne des déplacements des nœuds, pondérée par les fonctions de forme, qui valent 0,227, 0,409 et 0,364 et dont la somme fait 1.

:::

```python run
NODES = [(10.0, 10.0), (50.0, 20.0), (20.0, 40.0)]   # mm, sens trigonométrique
DISPLACEMENTS = [0.0, 0.02, 0.01]                    # mm, u1, u2, u3
POINT = (30.0, 25.0)                                  # mm


def fr(value, digits=3):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


(x1, y1), (x2, y2), (x3, y3) = NODES
double_area = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)
coefficients = []
for i in range(3):
    (xi, yi), (xj, yj), (xk, yk) = NODES[i], NODES[(i + 1) % 3], NODES[(i + 2) % 3]
    coefficients.append((xj * yk - xk * yj, yj - yk, xk - xj))   # a_i, b_i, c_i


def shape(i, x, y):
    a, b, c = coefficients[i]
    return (a + b * x + c * y) / double_area


centroid = (sum(x for x, _ in NODES) / 3, sum(y for _, y in NODES) / 3)
values = [shape(i, *POINT) for i in range(3)]
u_point = sum(n * u for n, u in zip(values, DISPLACEMENTS))
print(f"2A = {fr(double_area, 0)} mm²")
for name, column in zip("abc", zip(*coefficients)):
    print(f"{name} = (" + " ; ".join(fr(v, 0) for v in column) + ")")
print(f"N1(noeud 1) = {fr(shape(0, x1, y1))}, N1(centre) = {fr(shape(0, *centroid))}")
print("N(P) =", ", ".join(fr(v) for v in values), f"; somme = {fr(sum(values))}")
print(f"u(P) = {fr(u_point, 4)} mm")
```

![Exercice 1 : triangle à l'échelle de nœuds 1 (10 ; 10), 2 (50 ; 20) et 3 (20 ; 40), en mm ; lignes de niveau de N1 à 0,25 ; 0,5 ; 0,75 (bleu), parallèles au côté 23 ; centre de gravité G (26,67 ; 23,33) où N1 = 1/3 ; point P (30 ; 25) où N1 = 0,227, N2 = 0,409, N3 = 0,364 et u = 0,0118 mm](img/efc-forme-n1.svg)

**Sur le graphe.**

- **Lignes bleues.** $N_1$ décroît du nœud 1 (valeur 1) au côté 23 (valeur 0), en lignes parallèles.
- **Point G.** Au centre de gravité, les trois fonctions valent $1/3$.
- **Point P.** Plus proche du côté 23, il a un petit $N_1$, de 0,227.
- **Interprétation.** Une fonction de forme est une coordonnée « barycentrique » : elle dit quelle part du déplacement de chaque nœud arrive en un point.

## Exercice 2 — Les contraintes dans un triangle

**Difficulté : 2/5**

Un triangle CST d'une tôle d'acier S235 a ses nœuds en 1 (0 ; 0), 2 (40 ; 0) et 3 (0 ; 30), en mm. Le calcul a donné les déplacements nodaux, en mm : $u_1 = v_1 = 0$ ; $u_2 = 0{,}01$, $v_2 = 0{,}0025$ ; $u_3 = -0{,}0015$, $v_3 = -0{,}0045$.

1. Calculer $2A$, les $b_i$, les $c_i$ et la matrice $[B]$.
2. Calculer les déformations, puis les contraintes et la contrainte équivalente de von Mises ; la comparer à $R_{pe} = 235/3 \approx 78{,}3$ MPa.
3. On ajoute à tous les nœuds la même translation (0,1 mm ; 0,05 mm). Que deviennent les contraintes ?

**Solution**

1. **Matrice B.** $2A = 1\,200$ mm², $b = (-30\,;\,30\,;\,0)$, $c = (-40\,;\,0\,;\,40)$.
2. **Déformations et contraintes.** $\varepsilon_{xx} = 2{,}5 \cdot 10^{-4}$, $\varepsilon_{yy} = -1{,}5 \cdot 10^{-4}$, $\gamma_{xy} = 1{,}25 \cdot 10^{-5}$ ; $\sigma_{xx} \approx 47{,}3$ MPa, $\sigma_{yy} \approx -17{,}3$ MPa, $\sigma_{xy} \approx 1{,}01$ MPa ; von Mises $\approx 58{,}0$ MPa, sous 78,3 MPa.
3. **Translation.** Les contraintes ne changent pas : une translation ne déforme pas le triangle.

::: demonstration

**Données.** Nœuds 1 (0 ; 0), 2 (40 ; 0), 3 (0 ; 30) en mm ; $\{u_e\} = (0\,;\,0\,;\,0{,}01\,;\,0{,}0025\,;\,-0{,}0015\,;\,-0{,}0045)$ mm ; $E = 210\,000$ MPa, $\nu = 0{,}3$.

**On cherche.** $[B]$, $\{\varepsilon\}$, $\{\sigma\}$, la contrainte de von Mises, et l'effet d'une translation.

**Raisonnement.** Démonstration directe : on calcule $[B]$ avec les coordonnées, puis $\{\varepsilon\} = [B]\{u_e\}$, puis $\{\sigma\} = [D]\{\varepsilon\}$, et l'on étudie la fonction linéaire $\{u_e\} \mapsto [B]\{u_e\}$ pour la translation.

**Étape 1, la géométrie.** Le déterminant donne l'aire, positive car les nœuds tournent dans le sens trigonométrique :

$$2A = (40 - 0)(30 - 0) - (0 - 0)(0 - 0) = 1\,200 \text{ mm}^2$$

Puis $b_1 = y_2 - y_3 = -30$, $b_2 = y_3 - y_1 = 30$, $b_3 = y_1 - y_2 = 0$ ; $c_1 = x_3 - x_2 = -40$, $c_2 = x_1 - x_3 = 0$, $c_3 = x_2 - x_1 = 40$.

**Étape 2, les déformations et les contraintes.**

:::: calcul Déformations et contraintes de la fonction linéaire [B]{u_e}
- [3] Première ligne de $[B]$, $\varepsilon_{xx} = \sum b_i\,u_i / (2A)$ ; seul $u_2$ a un coefficient non nul avec un déplacement non nul :

  $$\varepsilon_{xx} = \frac{-30 \times 0 + 30 \times 0{,}01 + 0 \times (-0{,}0015)}{1\,200} = 2{,}5 \cdot 10^{-4}$$

- [3] Deuxième ligne, $\varepsilon_{yy} = \sum c_i\,v_i / (2A)$ :

  $$\varepsilon_{yy} = \frac{-40 \times 0 + 0 \times 0{,}0025 + 40 \times (-0{,}0045)}{1\,200} = -1{,}5 \cdot 10^{-4}$$

- [4] Troisième ligne, $\gamma_{xy} = \sum (c_i\,u_i + b_i\,v_i)/(2A)$ : les termes non nuls sont $b_2\,v_2 = 30 \times 0{,}0025 = 0{,}075$ et $c_3\,u_3 = 40 \times (-0{,}0015) = -0{,}06$, d'où $\gamma_{xy} = 0{,}015/1\,200 = 1{,}25 \cdot 10^{-5}$.
- [3] Loi de Hooke en contrainte plane, avec $E/(1 - \nu^2) \approx 230\,769$ MPa :

  $$\sigma_{xx} = 230\,769 \times (2{,}5 - 0{,}3 \times 1{,}5) \cdot 10^{-4} \approx 47{,}3 \text{ MPa}$$

- [4] De même $\sigma_{yy} = 230\,769 \times (-1{,}5 + 0{,}3 \times 2{,}5) \cdot 10^{-4} \approx -17{,}3$ MPa et $\sigma_{xy} = G\,\gamma_{xy} = 80\,769 \times 1{,}25 \cdot 10^{-5} \approx 1{,}01$ MPa.
- [3] Contrainte équivalente de von Mises en contrainte plane ([critères](../fil-3-composees/criteres-tresca-von-mises.md)) :

  $$\sigma_{VM} = \sqrt{\sigma_{xx}^2 + \sigma_{yy}^2 - \sigma_{xx}\,\sigma_{yy} + 3\,\sigma_{xy}^2} = \sqrt{47{,}31^2 + 17{,}31^2 + 47{,}31 \times 17{,}31 + 3 \times 1{,}01^2}$$

- [4] Comme $\sigma_{yy} < 0$, le terme $-\sigma_{xx}\,\sigma_{yy}$ est positif. Les quatre termes sous la racine valent 2 238,0 ; 299,6 ; 818,8 et 3,1 : leur somme est 3 359,4, et $\sqrt{3\,359{,}4} \approx 58{,}0$ MPa.
- [1] Résultat :

  $$\sigma_{xx} \approx 47{,}3 \text{ MPa} \qquad \sigma_{yy} \approx -17{,}3 \text{ MPa} \qquad \sigma_{VM} \approx 58{,}0 \text{ MPa}$$

::::

**Étape 3, la translation.** La fonction $\{u_e\} \mapsto [B]\{u_e\}$ est linéaire. Ajouter $u_0$ à tous les $u_i$ ajoute $u_0\,(b_1 + b_2 + b_3)/(2A)$ à $\varepsilon_{xx}$. Or $b_1 + b_2 + b_3 = (y_2 - y_3) + (y_3 - y_1) + (y_1 - y_2) = 0$, et de même $c_1 + c_2 + c_3 = 0$ : les déformations, donc les contraintes, ne changent pas.

**Conclusion.** $\sigma_{xx} \approx 47{,}3$ MPa, $\sigma_{yy} \approx -17{,}3$ MPa, $\sigma_{xy} \approx 1{,}01$ MPa dans tout le triangle ; la contrainte de von Mises, 58,0 MPa, reste sous $R_{pe} \approx 78{,}3$ MPa ; une translation d'ensemble ne crée aucune contrainte.

:::

```python run
import math

E = 210000.0          # MPa, acier S235
NU = 0.3
RE = 235.0            # MPa
SAFETY = 3.0          # coefficient de sécurité s
NODES = [(0.0, 0.0), (40.0, 0.0), (0.0, 30.0)]          # mm
DISPLACEMENTS = [0.0, 0.0, 0.01, 0.0025, -0.0015, -0.0045]   # mm
SHIFT = (0.1, 0.05)   # mm, translation d'ensemble


def b_matrix(points):
    """Matrice [B] (3 x 6) d'un triangle CST."""
    (x1, y1), (x2, y2), (x3, y3) = points
    two_area = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)
    b = (y2 - y3, y3 - y1, y1 - y2)
    c = (x3 - x2, x1 - x3, x2 - x1)
    rows = [[0.0] * 6 for _ in range(3)]
    for i in range(3):
        rows[0][2 * i] = b[i] / two_area
        rows[1][2 * i + 1] = c[i] / two_area
        rows[2][2 * i] = c[i] / two_area
        rows[2][2 * i + 1] = b[i] / two_area
    return rows, two_area


def stresses(ue):
    """Déformations (Voigt) et contraintes (MPa) du triangle."""
    b, _ = b_matrix(NODES)
    eps = [sum(b[i][j] * ue[j] for j in range(6)) for i in range(3)]
    c = E / (1 - NU ** 2)
    sig = [c * (eps[0] + NU * eps[1]), c * (eps[1] + NU * eps[0]),
           c * (1 - NU) / 2 * eps[2]]
    return eps, sig


_, two_area = b_matrix(NODES)
eps, sig = stresses(DISPLACEMENTS)
von_mises = math.sqrt(sig[0] ** 2 + sig[1] ** 2 - sig[0] * sig[1]
                      + 3 * sig[2] ** 2)
print(f"2A = {two_area:.0f} mm²")
print(f"eps_xx = {eps[0]:.2e}, eps_yy = {eps[1]:.2e}, "
      f"gamma_xy = {eps[2]:.3e}")
print(f"sigma_xx = {sig[0]:.1f} MPa, sigma_yy = {sig[1]:.1f} MPa, "
      f"sigma_xy = {sig[2]:.2f} MPa")
print(f"von Mises = {von_mises:.1f} MPa (Rpe = {RE / SAFETY:.1f} MPa)")
moved = [value + SHIFT[i % 2] for i, value in enumerate(DISPLACEMENTS)]
_, sig_moved = stresses(moved)
change = max(abs(a - b) for a, b in zip(sig, sig_moved))
print(f"après translation : écart maximal {change:.1e} MPa")
```

![Exercice 2, à l'échelle : triangle de nœuds 1 (0 ; 0), 2 (40 ; 0) et 3 (0 ; 30) en mm ; en tirets rouges, le triangle déformé, déplacements amplifiés 1 000 fois ; à droite, les résultats : εxx = 2,5·10⁻⁴, εyy = −1,5·10⁻⁴, γxy = 1,25·10⁻⁵, σxx = 47,3 MPa, σyy = −17,3 MPa, σxy = 1,01 MPa, von Mises 58 MPa](img/efc-ex1.svg)

**Sur le graphe.**

- **Triangle déformé.** Il s'allonge selon $\vec{x}$ (le nœud 2 avance de 0,01 mm) et se raccourcit selon $\vec{y}$ (le nœud 3 descend de 0,0045 mm), amplifiés 1 000 fois.
- **Côtés droits.** Les côtés restent droits après déformation : le déplacement est linéaire, la déformation constante.
- **Valeurs.** Une seule valeur de chaque contrainte pour tout le triangle : 47,3 MPa, −17,3 MPa et 1,01 MPa.
- **Interprétation.** Le CST ne connaît qu'un état de contrainte par élément ; pour voir une variation, il faut plusieurs éléments.

## Exercice 3 — Le test du patch

**Difficulté : 3/5**

On vérifie l'élément CST sur un **patch** : un carré de 40 mm de côté, d'épaisseur 10 mm, en acier S235, découpé en quatre triangles autour d'un nœud intérieur 5 (15 ; 25), placé exprès hors du centre.

Les coins sont 1 (0 ; 0), 2 (40 ; 0), 3 (40 ; 40), 4 (0 ; 40). Les éléments sont (1, 2, 5), (2, 3, 5), (3, 4, 5) et (4, 1, 5).

On impose aux quatre coins le champ linéaire, en mm :

$$u = 4 \cdot 10^{-4}\,x + 2 \cdot 10^{-4}\,y \qquad v = -1{,}2 \cdot 10^{-4}\,y$$

1. Calculer les déplacements imposés aux coins et les contraintes du champ exact.
2. Assembler les termes du nœud 5 et calculer ses déplacements.
3. Calculer les contraintes dans les quatre éléments. L'élément passe-t-il le test ?

**Solution**

1. **Champ exact.** Coins : 1 (0 ; 0), 2 (0,016 ; 0), 3 (0,024 ; −0,0048), 4 (0,008 ; −0,0048) mm. $\varepsilon_{xx} = 4 \cdot 10^{-4}$, $\varepsilon_{yy} = -1{,}2 \cdot 10^{-4}$, $\gamma_{xy} = 2 \cdot 10^{-4}$, d'où $\sigma_{xx} = 84{,}0$ MPa, $\sigma_{yy} = 0$, $\sigma_{xy} \approx 16{,}15$ MPa.
2. **Nœud 5.** $u_5 = 0{,}011$ mm et $v_5 = -0{,}003$ mm, exactement les valeurs du champ en (15 ; 25).
3. **Contraintes.** Les quatre éléments donnent 84,0 MPa, 0 et 16,15 MPa : le CST passe le test du patch.

::: demonstration

**Données.** Patch de 4 triangles, $t = 10$ mm, $E = 210\,000$ MPa, $\nu = 0{,}3$ ; déplacements imposés aux nœuds 1 à 4 par le champ linéaire ; nœud 5 libre, sans force.

**On cherche.** $u_5$, $v_5$ et les contraintes des quatre éléments, à comparer au champ exact.

**Raisonnement.** Démonstration directe : on écrit l'équilibre du seul nœud libre, $[K_{55}]\{U_5\} = -[K_{5b}]\{U_b\}$, où l'indice $b$ désigne les nœuds du bord, puis on compare la solution au champ imposé.

**Étape 1, le champ exact.** On dérive les fonctions $u(x, y)$ et $v(x, y)$, puis on applique la loi de Hooke.

:::: calcul Champ exact et équilibre du nœud 5
- [3] Dérivées du champ : $\partial u/\partial x = 4 \cdot 10^{-4}$, $\partial v/\partial y = -1{,}2 \cdot 10^{-4}$, et $\gamma_{xy} = \partial u/\partial y + \partial v/\partial x = 2 \cdot 10^{-4} + 0$.
- [4] Contraintes exactes : $\sigma_{xx} = 230\,769 \times (4 - 0{,}3 \times 1{,}2) \cdot 10^{-4} = 84{,}0$ MPa ; $\sigma_{yy} = 230\,769 \times (-1{,}2 + 0{,}3 \times 4) \cdot 10^{-4} = 0$ ; $\sigma_{xy} = 80\,769 \times 2 \cdot 10^{-4} \approx 16{,}15$ MPa.
- [3] Terme diagonal du nœud 5 dans l'élément (1, 2, 5) : le nœud 5 y est le 3e, avec $b_3 = y_1 - y_2 = 0$, $c_3 = x_2 - x_1 = 40$ et $2A = 40 \times 25 = 1\,000$ mm² :

  $$k_{u_5 u_5} = \frac{t}{4A}\left(D_{11}\,b_3^2 + D_{33}\,c_3^2\right) = \frac{10}{2\,000} \times 80\,769 \times 40^2 \approx 646\,154 \text{ N/mm}$$

- [4] Le terme croisé est nul, car $b_3 = 0$ ; il en va de même dans les trois autres éléments, dont un côté est horizontal ou vertical :

  $$k_{u_5 v_5} = \frac{t}{4A}\,(D_{12} + D_{33})\,b_3\,c_3 = 0$$

- [3] Les quatre éléments ajoutent à $k_{u_5 u_5}$ 646 154, 1 846 154, 1 076 923 et 3 076 923 N/mm ; à $k_{v_5 v_5}$, les mêmes nombres dans l'ordre 1 846 154, 646 154, 3 076 923 et 1 076 923 N/mm, car $D_{11}$ et $D_{33}$ échangent leurs rôles :

  $$k_{u_5 u_5} = k_{v_5 v_5} \approx 6\,646\,154 \text{ N/mm}$$

- [4] Le second membre $-[K_{5b}]\{U_b\}$, somme des produits des termes de couplage par les déplacements des coins (programme ci-dessous), vaut $73\,107{,}7$ N selon $\vec{x}$ et $-19\,938{,}5$ N selon $\vec{y}$.
- [3] La matrice $[K_{55}]$ est diagonale : chaque équation se résout seule, en divisant par le terme diagonal :

  $$u_5 = \frac{73\,107{,}7}{6\,646\,154} \approx 0{,}011 \text{ mm} \qquad v_5 = \frac{-19\,938{,}5}{6\,646\,154} \approx -0{,}003 \text{ mm}$$

- [4] Le champ exact donne en (15 ; 25) : $u = 4 \cdot 10^{-4} \times 15 + 2 \cdot 10^{-4} \times 25 = 0{,}011$ mm et $v = -1{,}2 \cdot 10^{-4} \times 25 = -0{,}003$ mm.
- [1] Résultat :

  $$u_5 = 0{,}011 \text{ mm} \qquad v_5 = -0{,}003 \text{ mm} \qquad \sigma_{xx} = 84{,}0 \text{ MPa} \qquad \sigma_{xy} \approx 16{,}15 \text{ MPa}$$

::::

**Étape 2, les contraintes des éléments.** Les trois nœuds de chaque triangle portent les valeurs d'un même champ linéaire. Or le CST reproduit exactement un champ linéaire (§ Les formules) : $[B]\{u_e\}$ redonne les dérivées du champ, donc 84,0 MPa, 0 et 16,15 MPa dans chacun des quatre triangles.

**Conclusion.** Le nœud intérieur prend exactement les valeurs du champ, $u_5 = 0{,}011$ mm et $v_5 = -0{,}003$ mm, et les quatre éléments donnent la contrainte exacte, $\sigma_{xx} = 84{,}0$ MPa, $\sigma_{yy} = 0$ et $\sigma_{xy} \approx 16{,}15$ MPa : l'élément CST passe le test du patch.

:::

```python run
E = 210000.0          # MPa, acier S235
NU = 0.3
THICK = 10.0          # mm
NODES = [(0.0, 0.0), (40.0, 0.0), (40.0, 40.0), (0.0, 40.0), (15.0, 25.0)]
ELEMENTS = [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)]
STRAIN_XX, SLOPE_UY, STRAIN_YY = 4e-4, 2e-4, -1.2e-4
DOF_COUNT = 2 * len(NODES)            # u et v à chaque noeud
CORNERS = 4                           # noeuds 1 à 4, champ imposé


def exact(x, y):
    """Champ linéaire imposé (mm)."""
    return STRAIN_XX * x + SLOPE_UY * y, STRAIN_YY * y


def d_matrix():
    """Loi de Hooke en contrainte plane (MPa)."""
    c = E / (1 - NU ** 2)
    return [[c, c * NU, 0], [c * NU, c, 0], [0, 0, c * (1 - NU) / 2]]


def b_matrix(points):
    """Matrice [B] (3 x 6) et aire du triangle."""
    (x1, y1), (x2, y2), (x3, y3) = points
    two_area = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)
    b = (y2 - y3, y3 - y1, y1 - y2)
    c = (x3 - x2, x1 - x3, x2 - x1)
    rows = [[0.0] * 6 for _ in range(3)]
    for i in range(3):
        rows[0][2 * i] = b[i] / two_area
        rows[1][2 * i + 1] = c[i] / two_area
        rows[2][2 * i] = c[i] / two_area
        rows[2][2 * i + 1] = b[i] / two_area
    return rows, two_area / 2


def element_stiffness(points):
    """[Ke] = t A [B]^T [D] [B] (N/mm)."""
    b, area = b_matrix(points)
    d = d_matrix()
    db = [[sum(d[i][k] * b[k][j] for k in range(3)) for j in range(6)]
          for i in range(3)]
    return [[THICK * area * sum(b[k][i] * db[k][j] for k in range(3))
             for j in range(6)] for i in range(6)]


def gauss_solve(k, f):
    """Résout [K]{U} = {F} par Gauss avec pivot partiel."""
    n = len(f)
    a = [k[i][:] + [f[i]] for i in range(n)]
    for p in range(n):
        best = max(range(p, n), key=lambda i: abs(a[i][p]))
        a[p], a[best] = a[best], a[p]
        for i in range(p + 1, n):
            factor = a[i][p] / a[p][p]
            for j in range(p, n + 1):
                a[i][j] -= factor * a[p][j]
    u = [0.0] * n
    for i in range(n - 1, -1, -1):
        known = sum(a[i][j] * u[j] for j in range(i + 1, n))
        u[i] = (a[i][n] - known) / a[i][i]
    return u


k = [[0.0] * DOF_COUNT for _ in range(DOF_COUNT)]
for tri in ELEMENTS:                       # assemblage
    ke = element_stiffness([NODES[q] for q in tri])
    dofs = [2 * q + d for q in tri for d in (0, 1)]
    for i, di in enumerate(dofs):
        for j, dj in enumerate(dofs):
            k[di][dj] += ke[i][j]
u = [0.0] * DOF_COUNT
for q in range(CORNERS):                   # coins : champ imposé
    u[2 * q], u[2 * q + 1] = exact(*NODES[q])
free = (8, 9)                              # u5, v5
boundary = range(2 * CORNERS)              # u1, v1, ..., u4, v4
rhs = [-sum(k[i][j] * u[j] for j in boundary) for i in free]
print(f"K55 = {k[8][8]:.0f} N/mm (terme croisé {k[8][9]:.1e})")
print(f"second membre = {rhs[0]:.1f} N ; {rhs[1]:.1f} N")
u[8], u[9] = gauss_solve([[k[i][j] for j in free] for i in free], rhs)
u_exact, v_exact = exact(*NODES[4])
print(f"u5 = {u[8]:.4f} mm, v5 = {u[9]:.4f} mm, exact : "
      f"{u_exact:.4f} ; {v_exact:.4f}")
d = d_matrix()
for n, tri in enumerate(ELEMENTS, start=1):
    b, _ = b_matrix([NODES[q] for q in tri])
    ue = [u[2 * q + dd] for q in tri for dd in (0, 1)]
    eps = [sum(b[i][j] * ue[j] for j in range(6)) for i in range(3)]
    sig = [sum(d[i][j] * eps[j] for j in range(3)) for i in range(3)]
    print(f"élément {n} : sigma_xx = {sig[0]:.2f}, "
          f"sigma_yy = {abs(sig[1]):.2f}, sigma_xy = {sig[2]:.2f} MPa")
```

![Exercice 3, test du patch, à l'échelle : carré de 40 mm, quatre triangles autour du nœud intérieur 5 (15 ; 25), placé exprès hors du centre ; déplacements imposés aux nœuds 1 à 4 (champ linéaire), nœud 5 libre ; en tirets rouges, le patch déformé, amplifié 400 fois ; le calcul redonne u5 = 0,011 mm, v5 = −0,003 mm et, dans les quatre éléments, σxx = 84 MPa, σyy = 0, σxy = 16,15 MPa](img/efc-patch.svg)

**Sur le graphe.**

- **Nœuds orange.** Les quatre coins, où l'on impose le champ linéaire.
- **Nœud vert.** Le nœud 5, hors du centre : le calcul le place exactement où le champ l'envoie.
- **Patch déformé.** Il reste un parallélogramme, tous côtés droits, amplifié 400 fois : un état de déformation uniforme.
- **Interprétation.** Même avec des triangles de formes différentes, le CST retrouve l'état uniforme : c'est la condition pour converger quand on raffine.

## Exercice 4 — Une pression qui croît le long d'un bord

**Difficulté : 3/5**

Le bord 1-2 d'une tôle maillée en triangles, long de $L = 50$ mm, porte une pression qui croît linéairement de $p_1 = 0$ au nœud 1 à $p_2 = 30$ MPa au nœud 2. La tôle a une épaisseur $t = 10$ mm.

Le long du bord, on repère un point par $\xi = s/L$, de 0 au nœud 1 à 1 au nœud 2 ; les fonctions de forme y valent $N_1 = 1 - \xi$ et $N_2 = \xi$.

1. Calculer la force totale et la position de sa résultante.
2. Calculer les forces nodales équivalentes $f_i = t \int_0^L N_i\,p\,ds$ par la méthode de Gauss à deux points.
3. Comparer à la règle « moitié-moitié » $p_{\text{moy}}\,t\,L/2$ à chaque nœud. Laquelle respecte le moment de la pression ?

**Solution**

1. **Résultante.** $F = t\,L\,(p_1 + p_2)/2 = 7\,500$ N, appliquée aux deux tiers du bord, à $33{,}3$ mm du nœud 1.
2. **Gauss.** $f_1 = 2\,500$ N et $f_2 = 5\,000$ N, soit $t L (2p_1 + p_2)/6$ et $t L (p_1 + 2p_2)/6$.
3. **Comparaison.** La règle moitié-moitié donne $3\,750$ N à chaque nœud : même total, mais sa résultante est au milieu, à 25 mm. Seules les forces de Gauss placent la résultante à $33{,}3$ mm.

::: demonstration

**Données.** $L = 50$ mm ; $t = 10$ mm ; $p(\xi) = 30\,\xi$ MPa ; $N_1 = 1 - \xi$, $N_2 = \xi$ ; points de Gauss $\xi = 0{,}2113$ et $0{,}7887$, poids $1/2$ chacun.

**On cherche.** Les forces nodales équivalentes et la position de leur résultante.

**Raisonnement.** Démonstration directe : on évalue l'intégrale du travail par Gauss, exacte pour un polynôme de degré 3, puis on compare les moments par rapport au nœud 1.

:::: calcul La pression triangulaire
- [4] Force totale : la pression moyenne vaut 15 MPa, donc $F = 15 \times 10 \times 50 = 7\,500$ N ; un chargement triangulaire a sa résultante aux deux tiers, à $33{,}3$ mm du nœud 1.
- [4] Valeurs aux points de Gauss : $p(0{,}2113) \approx 6{,}34$ MPa et $p(0{,}7887) \approx 23{,}66$ MPa.
- [3] Avec $ds = L\,d\xi$, la méthode de Gauss donne pour le nœud 1 :

  $$f_1 = t\,L \times \frac{1}{2}\left[N_1(\xi_a)\,p(\xi_a) + N_1(\xi_b)\,p(\xi_b)\right] = 250 \times (0{,}7887 \times 6{,}34 + 0{,}2113 \times 23{,}66) \approx 2\,500 \text{ N}$$

- [4] De même, $f_2 = 250 \times (0{,}2113 \times 6{,}34 + 0{,}7887 \times 23{,}66) \approx 5\,000$ N ; le produit $N_i\,p$ est de degré 2, Gauss à deux points est donc exact.
- [4] Moment par rapport au nœud 1 : $f_2 \times L = 5\,000 \times 50 = 250\,000$ N·mm, égal à $F \times 33{,}3 = 7\,500 \times 33{,}3$.
- [4] Règle moitié-moitié : $3\,750 \times 50 = 187\,500$ N·mm, 25 % de moins.
- [1] Résultat :

  $$f_1 = \frac{t\,L\,(2p_1 + p_2)}{6} = 2\,500 \text{ N} \qquad f_2 = \frac{t\,L\,(p_1 + 2p_2)}{6} = 5\,000 \text{ N}$$

::::

**Conclusion.** Les forces de Gauss, 2 500 et 5 000 N, gardent la force totale et son moment : elles fournissent le même travail que la pression. La règle moitié-moitié garde le total mais déplace la charge vers le nœud le moins chargé.

:::

```python run
import math

LENGTH = 50.0          # mm
THICKNESS = 10.0       # mm
P_START = 0.0          # MPa, au nœud 1
P_END = 30.0           # MPa, au nœud 2
GAUSS = [0.5 - 0.5 / math.sqrt(3), 0.5 + 0.5 / math.sqrt(3)]   # points sur [0 ; 1]
WEIGHT = 0.5           # poids de chaque point sur [0 ; 1]


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def pressure(xi):
    return P_START + (P_END - P_START) * xi


shapes = [lambda xi: 1 - xi, lambda xi: xi]
forces = [THICKNESS * LENGTH * sum(WEIGHT * n(xi) * pressure(xi) for xi in GAUSS) for n in shapes]
total = THICKNESS * LENGTH * (P_START + P_END) / 2
centre = forces[1] * LENGTH / sum(forces)
half = total / 2
print(f"points de Gauss : xi = {fr(GAUSS[0], 4)} et {fr(GAUSS[1], 4)}")
print(f"f1 = {fr(forces[0])} N, f2 = {fr(forces[1])} N, total = {fr(total)} N")
print(f"résultante à {fr(centre, 1)} mm du nœud 1 ; moitié-moitié : {fr(half)} N à chaque nœud, à {fr(LENGTH / 2, 1)} mm")
```

![Exercice 4 : bord 1-2 de 50 mm à l'échelle, pression triangulaire de 0 au nœud 1 à 30 MPa au nœud 2 (flèches rouges) ; résultante F = 7 500 N à 33,3 mm du nœud 1 ; forces nodales de Gauss f1 = 2 500 N et f2 = 5 000 N (bleu) ; règle moitié-moitié 3 750 N à chaque nœud (gris, tirets) ; points de Gauss à ξ = 0,2113 et 0,7887](img/efc-pression-bord.svg)

**Sur le graphe.**

- **Flèches rouges.** La pression croît de 0 à 30 MPa vers le nœud 2.
- **Forces bleues.** Gauss charge deux fois plus le nœud 2 : 5 000 N contre 2 500 N.
- **Tirets gris.** La règle moitié-moitié met 3 750 N partout.
- **Interprétation.** Sur un maillage fin, l'erreur de la règle moitié-moitié s'efface ; sur un maillage grossier, elle fausse les contraintes près du bord chargé.

## Exercice 5 — Les efforts nodaux d'un triangle déformé

**Difficulté : 4/5**

On reprend le triangle de l'exercice 2 : nœuds 1 (0 ; 0), 2 (40 ; 0), 3 (0 ; 30) en mm, épaisseur $t = 10$ mm, contraintes $\sigma_{xx} \approx 47{,}31$ MPa, $\sigma_{yy} \approx -17{,}31$ MPa et $\sigma_{xy} \approx 1{,}01$ MPa. Avec $2A = 1\,200$ mm², $b = (-30\,;\,30\,;\,0)$ et $c = (-40\,;\,0\,;\,40)$.

1. Calculer les efforts nodaux $\{f_e\} = t\,A\,[B]^T\{\sigma\}$.
2. Vérifier que ces six efforts sont en équilibre : somme des forces et moment par rapport au nœud 1.
3. Retrouver l'effort du nœud 1 en partageant par moitié, entre leurs deux nœuds, les forces exercées sur les côtés 1-2 et 1-3.

**Solution**

1. **Efforts.** Nœud 1 : $(-7\,298\,;\,3\,310)$ N ; nœud 2 : $(7\,096\,;\,151)$ N ; nœud 3 : $(202\,;\,-3\,462)$ N.
2. **Équilibre.** $\sum f_x = 0$, $\sum f_y = 0$ et moment nul, aux arrondis près : l'élément est en équilibre sous ses efforts nodaux.
3. **Par les côtés.** Côté 1-2 : $(-404\,;\,6\,923)$ N, moitié $(-202\,;\,3\,462)$ ; côté 1-3 : $(-14\,192\,;\,-303)$ N, moitié $(-7\,096\,;\,-151)$ ; total $(-7\,298\,;\,3\,310)$ N, le même résultat.

::: demonstration

**Données.** $t = 10$ mm ; $A = 600$ mm² ; $b = (-30\,;\,30\,;\,0)$ ; $c = (-40\,;\,0\,;\,40)$ ; $\{\sigma\} = (47{,}31\,;\,-17{,}31\,;\,1{,}01)$ MPa.

**On cherche.** Les six efforts nodaux, leur équilibre, et leur lien avec les forces sur les côtés.

**Raisonnement.** Démonstration directe : on développe le produit $t\,A\,[B]^T\{\sigma\}$ nœud par nœud, puis on contrôle par le vecteur contrainte $\sigma\,\vec{n}$ sur chaque côté.

:::: calcul Les efforts nodaux du triangle
- [4] Comme $[B]$ porte le facteur $1/(2A)$, le produit se simplifie : $t\,A\,[B]^T = (t/2)\,[\ldots]$, avec $t/2 = 5$ mm.
- [3] Pour le nœud $i$, les colonnes $2i - 1$ et $2i$ de $[B]$ donnent :

  $$f_{xi} = \frac{t}{2}\left(b_i\,\sigma_{xx} + c_i\,\sigma_{xy}\right) \qquad f_{yi} = \frac{t}{2}\left(c_i\,\sigma_{yy} + b_i\,\sigma_{xy}\right)$$

- [4] Nœud 1 : $f_{x1} = 5 \times (-30 \times 47{,}31 - 40 \times 1{,}01) \approx -7\,298$ N et $f_{y1} = 5 \times (40 \times 17{,}31 - 30 \times 1{,}01) \approx 3\,310$ N.
- [4] Nœuds 2 et 3, de même : $(7\,096\,;\,151)$ N et $(202\,;\,-3\,462)$ N.
- [4] Équilibre : $\sum b_i = \sum c_i = 0$ annule les sommes ; moment par rapport au nœud 1 : $40 \times 151 - 30 \times 202 \approx 0$ N·mm.
- [3] Côté 1-2, de normale sortante $(0\,;\,-1)$ et de longueur 40 mm : la force vaut $t\,L\,\sigma\,\vec{n}$.

  $$t\,L\,(-\sigma_{xy}\,;\,-\sigma_{yy}) = 400 \times (-1{,}01\,;\,17{,}31) \approx (-404\,;\,6\,923) \text{ N}$$

- [4] Côté 1-3, de normale $(-1\,;\,0)$ et de longueur 30 mm : $300 \times (-47{,}31\,;\,-1{,}01) \approx (-14\,192\,;\,-303)$ N.
- [1] Résultat, moitié de chaque côté au nœud 1 :

  $$f_1 = (-202 - 7\,096\,;\,3\,462 - 151) = (-7\,298\,;\,3\,311) \text{ N}$$

::::

**Conclusion.** Les efforts nodaux d'un triangle CST sont les forces que la matière voisine exerce sur ses côtés, partagées moitié-moitié entre les deux nœuds de chaque côté. Les écarts d'une unité, 3 310 ou 3 311 N, viennent des arrondis des contraintes.

:::

```python run
THICKNESS = 10.0                       # mm
NODES = [(0.0, 0.0), (40.0, 0.0), (0.0, 30.0)]
STRESS = (47.3077, -17.3077, 1.0096)   # MPa, sigma xx, sigma yy, sigma xy (exercice 2)


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


(x1, y1), (x2, y2), (x3, y3) = NODES
b = [y2 - y3, y3 - y1, y1 - y2]
c = [x3 - x2, x1 - x3, x2 - x1]
sxx, syy, sxy = STRESS
half = THICKNESS / 2                   # t A / (2A)
forces = [(half * (b[i] * sxx + c[i] * sxy), half * (c[i] * syy + b[i] * sxy)) for i in range(3)]
for i, (fx, fy) in enumerate(forces, start=1):
    print(f"noeud {i} : ({fr(fx)} ; {fr(fy)}) N")
sum_x = sum(f[0] for f in forces)
sum_y = sum(f[1] for f in forces)
moment = sum(x * f[1] - y * f[0] for (x, y), f in zip(NODES, forces))
print(f"somme = ({fr(abs(sum_x))} ; {fr(abs(sum_y))}) N, moment en 1 = {fr(abs(moment))} N.mm")
bottom = (THICKNESS * 40 * -sxy, THICKNESS * 40 * -syy)    # côté 1-2, n = (0 ; -1)
left = (THICKNESS * 30 * -sxx, THICKNESS * 30 * -sxy)      # côté 1-3, n = (-1 ; 0)
print(f"par les côtés : ({fr((bottom[0] + left[0]) / 2)} ; {fr((bottom[1] + left[1]) / 2)}) N")
```

![Exercice 5 : triangle à l'échelle de nœuds 1 (0 ; 0), 2 (40 ; 0), 3 (0 ; 30), en mm, épaisseur 10 mm ; efforts nodaux en bleu, à l'échelle 1 mm pour 500 N : nœud 1 (−7 298 ; 3 310) N, nœud 2 (7 096 ; 151) N, nœud 3 (202 ; −3 462) N ; ils s'équilibrent ; contraintes σxx = 47,31, σyy = −17,31, σxy = 1,01 MPa](img/efc-efforts-nodaux.svg)

**Sur le graphe.**

- **Nœuds 1 et 2.** Deux grands efforts horizontaux opposés : la traction $\sigma_{xx}$ tire le triangle de part et d'autre.
- **Nœuds 1 et 3.** Deux efforts verticaux opposés : la compression $\sigma_{yy}$ les rapproche.
- **Somme.** Les trois flèches se referment : l'élément est en équilibre.
- **Interprétation.** Assembler, c'est additionner en chaque nœud ces efforts venus de tous les triangles voisins : à l'équilibre, ils équilibrent la charge appliquée.

## Exercice 6 — La platine percée de la potence

**Difficulté : 4/5**

La platine du cours [concentrations de contraintes](../fil-5-fatigue/concentrations-contraintes.md) est une tôle d'acier S235 large de 200 mm, percée d'un trou de 10 mm ($a = 5$ mm), tendue à $\sigma = 50$ MPa loin du trou. On prend une épaisseur $t = 10$ mm. La solution de Kirsch donne 150 MPa en A, au bord du trou, sur l'axe perpendiculaire à l'effort : $K_t = 3$.

On la recalcule par éléments finis CST, pour savoir **combien de triangles il faut** pour retrouver ce pic.

![Exercice 6, montage à l'échelle : 1. platine de la potence, large de 200 mm, percée d'un trou de 10 mm (a = 5 mm), tendue à σ = 50 MPa loin du trou ; on découpe autour du trou une fenêtre de 100 mm × 100 mm ; 2. le quart de fenêtre modélisé, 50 mm × 50 mm : symétries u = 0 sur x = 0 et v = 0 sur y = 0, contraintes de Kirsch imposées sur les bords coupés (σxx de 48,76 à 50,25 MPa sur x = b, moins de 0,75 MPa sur y = b), point A (0 ; a) au bord du trou](img/efc-montage.svg)

Le modèle, avec ses hypothèses :

- **Fenêtre.** On découpe autour du trou une fenêtre de 100 mm × 100 mm ($b = 50$ mm $= 10\,a$). Sur ses bords, on impose les contraintes de Kirsch : la fenêtre se comporte alors exactement comme dans une plaque sans bords, et seule l'erreur du maillage reste.
- **Symétries.** On modélise un quart : $u = 0$ sur l'axe $x = 0$ et $v = 0$ sur l'axe $y = 0$.
- **Maillage.** $m$ divisions en angle de 0 à 90° et $m$ couronnes en rayon, de plus en plus serrées vers le trou (rayons en progression géométrique, de $a$ au bord carré) ; chaque quadrilatère est coupé en deux triangles.
- **Lecture.** On lit $\sigma_{xx}$ dans l'élément qui touche A, et $K_t = \sigma_{xx}/\sigma$.

![Exercice 6, maillage grossier à l'échelle : quart de fenêtre 50 mm × 50 mm, m = 4 divisions en angle et 4 couronnes en rayon, 25 nœuds (cercles) et 32 triangles (carrés) ; couronnes de rayons 5 ; 8,89 ; 15,81 ; 28,12 mm puis le bord carré ; à droite, zoom × 2,9 autour du trou : nœuds 1 à 10, éléments 1 à 8 ; l'élément 8 (orange) touche le point A, nœud 5](img/efc-maillage.svg)

1. Pour le maillage grossier $m = 4$, compter les nœuds, les éléments et les inconnues après les conditions de symétrie.
2. Calculer $K_t$ avec $m = 4$ et donner l'écart à Kirsch.
3. Raffiner : $m = 8$ et $m = 16$. Comment l'écart diminue-t-il ? Quel maillage retenir pour un écart sous 2 % ?

**Solution**

1. **Taille.** 25 nœuds, 32 triangles, 50 degrés de liberté, dont 10 bloqués par les symétries : 40 inconnues.
2. **Maillage grossier.** L'élément 8 donne $\sigma_{xx} \approx 110{,}8$ MPa, soit $K_t \approx 2{,}22$ : un écart de −26 % avec Kirsch.
3. **Raffinement.** $K_t \approx 2{,}75$ (−8,4 %) avec $m = 8$, puis $2{,}96$ (−1,4 %) avec $m = 16$ ; on retient $m = 16$ (512 triangles, 544 inconnues).

::: demonstration

**Données.** $\sigma = 50$ MPa ; $a = 5$ mm ; $b = 50$ mm ; $t = 10$ mm ; $E = 210\,000$ MPa, $\nu = 0{,}3$ ; contraintes de Kirsch sur les bords $x = b$ et $y = b$ ; symétries sur les axes.

**On cherche.** $K_t = \sigma_{xx}(A)/\sigma$ pour $m = 4$, 8 et 16, et l'écart à 3.

**Raisonnement.** Démonstration directe : on suit les sept étapes de la méthode (discrétiser, matrices élémentaires, assemblage, conditions aux limites, résolution, contraintes, comparaison), puis on refait le calcul sur des maillages plus fins.

**Étape 1, discrétiser.** Avec $m = 4$, il y a $(m + 1)^2 = 25$ nœuds et $2\,m^2 = 32$ triangles. Les couronnes ont pour rayons, sur les axes, $r_i = a\,(b/a)^{i/m}$ : 5 ; 8,89 ; 15,81 ; 28,12 et 50 mm. Le nœud 5 est le point A (0 ; 5).

**Étape 2, les matrices élémentaires.** Chaque triangle reçoit $[K_e] = t\,A\,[B]^{T}[D][B]$. Pour l'élément 8, de nœuds 4 (1,913 ; 4,619), 10 (0 ; 8,891) et 5 (0 ; 5), dans le sens trigonométrique :

$$b = (3{,}891\,;\,0{,}381\,;\,-4{,}272) \qquad c = (0\,;\,1{,}913\,;\,-1{,}913) \qquad 2A \approx 7{,}446 \text{ mm}^2$$

**Étape 3, assembler.** Le nœud $q$ porte les degrés de liberté globaux $2q - 1$ ($u_q$) et $2q$ ($v_q$). L'élément 8 range donc ses termes aux lignes et colonnes 7, 8 (nœud 4), 19, 20 (nœud 10) et 9, 10 (nœud 5) de $[K]$, de taille 50 × 50.

**Étape 4, les conditions aux limites.** Les 5 nœuds de l'axe $x = 0$ ont $u = 0$, les 5 nœuds de l'axe $y = 0$ ont $v = 0$ : on supprime 10 lignes et 10 colonnes, il reste 40 inconnues. Les contraintes de Kirsch des bords coupés donnent les efforts nodaux, par Gauss à deux points sur chaque côté.

Ces contraintes, en coordonnées polaires $(r, \theta)$, $\theta$ mesuré depuis la direction de l'effort ([fracturemechanics.org](https://www.fracturemechanics.org/hole.html)) :

$$\sigma_{rr} = \frac{\sigma}{2}\left(1 - \frac{a^2}{r^2}\right) + \frac{\sigma}{2}\left(1 - \frac{4a^2}{r^2} + \frac{3a^4}{r^4}\right)\cos 2\theta$$

La contrainte orthoradiale s'écrit de même :

$$\sigma_{\theta\theta} = \frac{\sigma}{2}\left(1 + \frac{a^2}{r^2}\right) - \frac{\sigma}{2}\left(1 + \frac{3a^4}{r^4}\right)\cos 2\theta$$

Puis la contrainte de cisaillement :

$$\sigma_{r\theta} = -\frac{\sigma}{2}\left(1 + \frac{2a^2}{r^2} - \frac{3a^4}{r^4}\right)\sin 2\theta$$

Au point A, $r = a$, donc $a^2/r^2 = a^4/r^4 = 1$, et $\theta = 90°$, donc $\cos 2\theta = -1$. On remplace dans $\sigma_{\theta\theta}$ :

$$\sigma_{\theta\theta}(A) = \frac{\sigma}{2}\,(1 + 1) - \frac{\sigma}{2}\,(1 + 3) \times (-1) = \sigma + 2\,\sigma = 3\,\sigma = 150 \text{ MPa}$$

C'est la valeur de référence ; en A, la direction orthoradiale est celle de $\vec{x}$, donc $\sigma_{xx}(A) = \sigma_{\theta\theta}(A)$. On passe ensuite à $\sigma_{xx}$, $\sigma_{yy}$, $\sigma_{xy}$ par changement de repère (programme ci-dessous).

Sur le bord $x = b$, $\sigma_{xx}$ va de 48,76 à 50,25 MPa, de résultante 24 813 N ; le cisaillement du bord $y = b$ ajoute 61 N selon $\vec{x}$. La résultante des bords coupés selon $\vec{x}$ vaut donc 24 874 N, presque $\sigma\,t\,b = 25\,000$ N.

**Étape 5, résoudre.**

:::: calcul Résolution et contrainte dans l'élément 8, puis raffinement
- [3] Gauss avec pivot partiel sur les 40 inconnues (programme ci-dessous) donne, pour les nœuds de l'élément 8, en mm : $u_4 \approx 9{,}791 \cdot 10^{-4}$, $v_4 \approx -7{,}003 \cdot 10^{-4}$, $v_{10} \approx -10{,}347 \cdot 10^{-4}$, $v_5 \approx -6{,}234 \cdot 10^{-4}$ ; $u_{10} = u_5 = 0$ par symétrie.
- [3] Première ligne de $[B]$, $\varepsilon_{xx} = \sum b_i\,u_i/(2A)$ ; seul $u_4$ est non nul :

  $$\varepsilon_{xx} = \frac{3{,}891 \times 9{,}791 \cdot 10^{-4}}{7{,}446} \approx 5{,}117 \cdot 10^{-4}$$

- [4] Deuxième ligne, $\varepsilon_{yy} = (c_{10}\,v_{10} + c_5\,v_5)/(2A) = 1{,}913 \times (-10{,}347 + 6{,}234) \cdot 10^{-4} / 7{,}446 \approx -1{,}057 \cdot 10^{-4}$, car $c_4 = 0$.
- [3] Loi de Hooke en contrainte plane :

  $$\sigma_{xx} = 230\,769 \times (5{,}117 - 0{,}3 \times 1{,}057) \cdot 10^{-4} \approx 110{,}8 \text{ MPa}$$

- [4] On divise par $\sigma = 50$ MPa : $K_t \approx 2{,}215$ ; l'écart relatif à Kirsch vaut $(2{,}215 - 3)/3 \approx -26{,}2$ %.
- [3] Même calcul avec $m = 8$ (128 triangles, 144 inconnues) puis $m = 16$ (512 triangles, 544 inconnues) : $\sigma_{xx}(A) \approx 137{,}4$ puis $147{,}9$ MPa.
- [4] Les écarts valent $(2{,}749 - 3)/3 \approx -8{,}4$ % puis $(2{,}958 - 3)/3 \approx -1{,}4$ % ; à chaque fois que la taille des éléments est divisée par 2, l'écart est divisé par 3, puis par 6. C'est plus rapide que l'ordre $O(h)$, qui ne décrit l'erreur que pour des éléments assez petits.
- [1] Résultat :

  $$K_t \approx 2{,}22 \ (m = 4) \qquad K_t \approx 2{,}75 \ (m = 8) \qquad K_t \approx 2{,}96 \ (m = 16)$$

::::

**Étape 6, contrôler l'équilibre.** Les réactions sur les axes équilibrent la résultante des bords coupés ; le programme le vérifie à l'arrondi près.

**Étape 7, comparer.** Le même programme, lancé avec $m = 32$ (2 112 inconnues) puis $m = 64$ (8 320 inconnues), donne $K_t \approx 3{,}000$ (+0,01 %) puis $3{,}004$ (+0,12 %) : la valeur s'est stabilisée à 0,1 % près de Kirsch.

L'écart ne tend pas vers 0 de façon parfaitement régulière : on lit la moyenne d'un élément, pas la valeur au point A, et le trou est approché par un polygone.

**Conclusion.** Le maillage grossier de 32 triangles donne $K_t \approx 2{,}22$, soit −26 % : il ne voit pas le pic. Avec $m = 8$, l'écart tombe à −8,4 %, avec $m = 16$ à −1,4 % ($K_t \approx 2{,}96$, $\sigma_{xx} \approx 147{,}9$ MPa contre 150 MPa) : on retient $m = 16$, 512 triangles.

:::

```python run
import math

E = 210000.0          # MPa, acier S235
NU = 0.3              # coefficient de Poisson
THICK = 10.0          # mm, épaisseur de la platine
SIGMA = 50.0          # MPa, contrainte loin du trou
RADIUS = 5.0          # mm, rayon a du trou
HALF = 50.0           # mm, demi-côté b de la fenêtre (b = 10 a)
KT_KIRSCH = 3.0       # solution de Kirsch
DIVISIONS = (4, 8, 16)    # m divisions en angle et en rayon
GAUSS = (0.5 - 0.5 / math.sqrt(3), 0.5 + 0.5 / math.sqrt(3))


def d_matrix():
    """Matrice [D] de Hooke en contrainte plane (MPa)."""
    c = E / (1 - NU ** 2)
    return [[c, c * NU, 0], [c * NU, c, 0], [0, 0, c * (1 - NU) / 2]]


def b_matrix(points):
    """Matrice [B] (3 x 6) et aire d'un triangle CST."""
    (x1, y1), (x2, y2), (x3, y3) = points
    two_area = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)
    b = (y2 - y3, y3 - y1, y1 - y2)
    c = (x3 - x2, x1 - x3, x2 - x1)
    rows = [[0.0] * 6 for _ in range(3)]
    for i in range(3):
        rows[0][2 * i] = b[i] / two_area
        rows[1][2 * i + 1] = c[i] / two_area
        rows[2][2 * i] = c[i] / two_area
        rows[2][2 * i + 1] = b[i] / two_area
    return rows, two_area / 2


def element_stiffness(points):
    """[Ke] = t A [B]^T [D] [B], matrice 6 x 6 en N/mm."""
    b, area = b_matrix(points)
    d = d_matrix()
    db = [[sum(d[i][k] * b[k][j] for k in range(3)) for j in range(6)]
          for i in range(3)]
    return [[THICK * area * sum(b[k][i] * db[k][j] for k in range(3))
             for j in range(6)] for i in range(6)]


def gauss_solve(k, f):
    """Résout [K]{U} = {F} par Gauss avec pivot partiel."""
    n = len(f)
    a = [k[i][:] + [f[i]] for i in range(n)]
    for p in range(n):
        best = max(range(p, n), key=lambda i: abs(a[i][p]))
        a[p], a[best] = a[best], a[p]
        for i in range(p + 1, n):
            factor = a[i][p] / a[p][p]
            if factor != 0:              # matrice creuse : on saute les 0
                row_i, row_p = a[i], a[p]
                for j in range(p, n + 1):
                    row_i[j] -= factor * row_p[j]
    u = [0.0] * n
    for i in range(n - 1, -1, -1):
        known = sum(a[i][j] * u[j] for j in range(i + 1, n))
        u[i] = (a[i][n] - known) / a[i][i]
    return u


def build_mesh(m):
    """Quart de fenêtre : m divisions en angle, m couronnes en rayon."""
    nodes = []
    for i in range(m + 1):
        for j in range(m + 1):
            angle = math.pi / 2 * j / m
            outer = HALF / max(math.cos(angle), math.sin(angle))
            r = RADIUS * (outer / RADIUS) ** (i / m)
            x = 0.0 if j == m else r * math.cos(angle)
            y = 0.0 if j == 0 else r * math.sin(angle)
            nodes.append((x, y))
    triangles = []
    for i in range(m):
        for j in range(m):
            n1 = i * (m + 1) + j
            triangles.append((n1, n1 + m + 1, n1 + m + 2))
            triangles.append((n1, n1 + m + 2, n1 + 1))
    return nodes, triangles


def kirsch(x, y):
    """Contraintes de Kirsch (sigma_xx, sigma_yy, sigma_xy) en (x, y)."""
    r, angle = math.hypot(x, y), math.atan2(y, x)
    q = (RADIUS / r) ** 2
    c2, s2 = math.cos(2 * angle), math.sin(2 * angle)
    s_rr = SIGMA / 2 * ((1 - q) + (1 - 4 * q + 3 * q * q) * c2)
    s_tt = SIGMA / 2 * ((1 + q) - (1 + 3 * q * q) * c2)
    s_rt = -SIGMA / 2 * (1 + 2 * q - 3 * q * q) * s2
    c, s = math.cos(angle), math.sin(angle)
    s_xx = s_rr * c * c + s_tt * s * s - 2 * s_rt * s * c
    s_yy = s_rr * s * s + s_tt * c * c + 2 * s_rt * s * c
    s_xy = (s_rr - s_tt) * s * c + s_rt * (c * c - s * s)
    return s_xx, s_yy, s_xy


def edge_loads(nodes, f):
    """Forces nodales des contraintes de Kirsch sur x = b et y = b."""
    for axis in (0, 1):
        edge = sorted((q for q, p in enumerate(nodes)
                       if abs(p[axis] - HALF) < 1e-9),
                      key=lambda q: nodes[q][1 - axis])
        for q1, q2 in zip(edge, edge[1:]):
            (x1, y1), (x2, y2) = nodes[q1], nodes[q2]
            length = math.hypot(x2 - x1, y2 - y1)
            for g in GAUSS:          # Gauss à 2 points sur le côté
                s_xx, s_yy, s_xy = kirsch(x1 + g * (x2 - x1),
                                          y1 + g * (y2 - y1))
                tx, ty = (s_xx, s_xy) if axis == 0 else (s_xy, s_yy)
                for q, weight in ((q1, 1 - g), (q2, g)):
                    f[2 * q] += tx * weight * length * THICK / 2
                    f[2 * q + 1] += ty * weight * length * THICK / 2


def solve_plate(m):
    """sigma_xx (MPa) de l'élément qui touche A, et bilan d'équilibre."""
    nodes, triangles = build_mesh(m)
    n = 2 * len(nodes)
    k = [[0.0] * n for _ in range(n)]
    for tri in triangles:            # assemblage
        ke = element_stiffness([nodes[q] for q in tri])
        dofs = [2 * q + d for q in tri for d in (0, 1)]
        for i, di in enumerate(dofs):
            for j, dj in enumerate(dofs):
                k[di][dj] += ke[i][j]
    f = [0.0] * n
    edge_loads(nodes, f)
    # symétries : u = 0 sur x = 0, v = 0 sur y = 0
    free = [2 * q + d for q, p in enumerate(nodes) for d in (0, 1)
            if p[d] != 0]
    u_free = gauss_solve([[k[i][j] for j in free] for i in free],
                         [f[i] for i in free])
    u = [0.0] * n
    for dof, value in zip(free, u_free):
        u[dof] = value
    # réactions R = [K]{U} - {F} sur les u bloqués (axe x = 0)
    reaction_x = sum(sum(k[i][j] * u[j] for j in range(n)) - f[i]
                     for i in range(0, n, 2) if i not in free)
    tri = next(t for t in triangles if m in t)   # A : indice m
    b, _ = b_matrix([nodes[q] for q in tri])
    ue = [u[2 * q + d] for q in tri for d in (0, 1)]
    eps = [sum(b[i][j] * ue[j] for j in range(6)) for i in range(3)]
    s_xx = sum(d_matrix()[0][j] * eps[j] for j in range(3))
    return s_xx, len(triangles), len(free), sum(f[0::2]), reaction_x


for m in DIVISIONS:
    s_xx, count, dof, load_x, reaction_x = solve_plate(m)
    kt = s_xx / SIGMA
    gap = (kt / KT_KIRSCH - 1) * 100
    print(f"m = {m} : {count} triangles, {dof} inconnues, "
          f"sigma_xx(A) = {s_xx:.1f} MPa")
    print(f"   Kt = {kt:.3f}, écart à Kirsch {gap:+.1f} %, "
          f"bords {load_x:.0f} N, réactions {reaction_x:.0f} N")
```

![Cartes de la contrainte σxx (MPa) calculée par les triangles CST, une couleur constante par élément, même échelle de couleurs graduée de −20 à 160 MPa, zoom sur le carré de 0 à 20 mm autour du trou : 1. maillage grossier m = 4 (32 triangles), σxx = 110,8 MPa dans l'élément qui touche A ; 2. maillage m = 16 (512 triangles), 147,9 MPa ; la solution de Kirsch donne 150 MPa en A](img/efc-carte.svg)

**Sur le schéma.**

- **Carte 1.** Avec 32 triangles, chaque élément a une seule couleur : le pic se dilue dans le gros triangle au bord du trou, 110,8 MPa.
- **Carte 2.** Avec 512 triangles, la zone rouge se resserre au bord du trou, en haut : 147,9 MPa dans le petit élément qui touche A.
- **Échelle.** La même échelle graduée, de −20 à 160 MPa, sert aux deux cartes ; la contrainte devient faible, voire négative, au bord du trou sur l'axe de l'effort.
- **Interprétation.** Le pic est très local, comme l'annonçait Kirsch : c'est là, et seulement là, qu'il faut des petits éléments.

![Convergence du coefficient Kt calculé par éléments finis CST (contrainte σxx de l'élément qui touche A, divisée par 50 MPa) quand on raffine le maillage, m de 2 à 64 en échelle logarithmique : 1,54 ; 2,22 ; 2,75 ; 2,96 ; 3,000 ; 3,004 ; écarts à Kirsch (Kt = 3) de −48,7 %, −26,2 %, −8,4 %, −1,4 %, +0,01 % et +0,12 %](img/efc-convergence.svg)

**Sur le graphe.**

- **Courbe bleue.** $K_t$ calculé monte vers 3 quand on raffine : 2,22 avec $m = 4$, 2,75 avec $m = 8$, 2,96 avec $m = 16$.
- **Droite rouge.** La valeur de Kirsch, 3 ; à partir de $m = 32$, les points sont dessus, à 0,1 % près.
- **Inconnues.** Sous l'axe, le nombre d'inconnues : il est multiplié par environ 4 à chaque raffinement, et le temps de calcul bien plus.
- **Interprétation.** Le coût monte vite, le gain s'épuise : on s'arrête quand la valeur ne bouge plus à la précision utile.

**Décision : pour la platine percée, on retient le maillage $m = 16$ (512 triangles CST, 544 inconnues), qui donne $K_t \approx 2{,}96$, à 1,4 % de Kirsch ; le maillage grossier de 32 triangles, à −26 %, sous-estime dangereusement le pic et ne doit pas servir à dimensionner.**

## Exercice 7 — Le gousset tiré : quel appui modéliser ? (exercice pivot : deux triangles et des conditions aux limites)

**Difficulté : 5/5**

Un gousset carré de 40 × 40 mm, en acier S235 de $t = 10$ mm ($E = 210\,000$ MPa, $\nu = 0{,}3$), est tenu par son bord gauche et tiré par son bord droit : $F = 8\,000$ N au total, 4 000 N à chacun des nœuds 2 et 3.

On le maille en deux triangles : nœuds 1 (0 ; 0), 2 (40 ; 0), 3 (40 ; 40), 4 (0 ; 40), éléments (1, 2, 3) et (1, 3, 4).

On compare deux façons de modéliser le bord gauche :

- **Modèle A, encastré.** $u = v = 0$ aux nœuds 1 et 4.
- **Modèle B, glissant.** $u = 0$ aux nœuds 1 et 4, et $v_1 = 0$ seulement, pour bloquer le glissement d'ensemble.

1. Calculer la contrainte et les déformations attendues par la RDM d'une barre en traction.
2. Résoudre les deux modèles et donner les contraintes dans chaque triangle et les réactions verticales.
3. Lequel retrouve la RDM ? Que faut-il faire si le gousset est vraiment soudé sur son bord gauche ?

![Exercice 7 : gousset carré de 40 mm à l'échelle, épaisseur 10 mm, deux triangles (1, 2, 3) et (1, 3, 4) séparés par la diagonale 1-3 ; F = 4 000 N vers la droite aux nœuds 2 et 3 ; à gauche, modèle A : nœuds 1 et 4 encastrés (u = v = 0) ; à droite, modèle B : nœuds 1 et 4 sur appuis glissants verticaux (u = 0), v1 = 0](img/efc-gousset-montage.svg)

**Rappel.** [Traction et compression](../fil-1-bases/traction-compression.md) : une barre de section $S$ tirée par $F$ porte $\sigma = F/S$ et s'allonge de $\Delta L = F\,L/(E\,S)$.

**Rappel.** [Élasticité en trois dimensions](elasticite-3d.md) : en contrainte plane, sous une traction simple $\sigma_{xx}$, la loi de Hooke donne $\varepsilon_{yy} = -\nu\,\sigma_{xx}/E$ ; empêcher cette contraction fait naître une contrainte $\sigma_{yy}$.

**Solution**

1. **RDM.** $\sigma = 8\,000/(40 \times 10) = 20$ MPa ; allongement $\Delta L \approx 0{,}00381$ mm ; contraction $\Delta h = -\nu\,\sigma\,h/E \approx -0{,}00114$ mm.
2. **Modèle A.** Triangle (1, 2, 3) : $\sigma_{xx} \approx 20{,}56$, $\sigma_{yy} \approx 0{,}56$ MPa ; triangle (1, 3, 4) : $\sigma_{xx} \approx 19{,}44$, $\sigma_{yy} \approx 5{,}83$ MPa ; réactions verticales $\mp 1\,278$ N aux nœuds 1 et 4. **Modèle B.** $\sigma_{xx} = 20{,}00$ MPa et $\sigma_{yy} = \sigma_{xy} = 0$ dans les deux triangles ; $u_2 = u_3 \approx 0{,}00381$ mm, $v_3 = v_4 \approx -0{,}00114$ mm.
3. **Choix.** Le modèle B retrouve exactement la RDM. Le modèle A bloque la contraction de Poisson : il crée une contrainte $\sigma_{yy}$ réelle près d'une soudure, mais deux triangles ne savent pas la représenter.

**Décision : pour vérifier le gousset en traction, on prend le modèle B, qui donne les 20 MPa exacts, très loin de la limite. Si le bord est soudé, on garde l'encastrement mais on raffine le maillage près de la soudure, jusqu'à ce que le pic de contrainte se stabilise.**

::: demonstration

**Données.** Carré de 40 mm ; $t = 10$ mm ; $E = 210\,000$ MPa ; $\nu = 0{,}3$ ; 4 000 N vers la droite aux nœuds 2 et 3 ; éléments (1, 2, 3) et (1, 3, 4).

**On cherche.** Les contraintes de chaque triangle et les réactions, dans les deux modèles, comparées à la RDM.

**Raisonnement.** Démonstration directe : on assemble les deux matrices $t\,A\,[B]^T[D][B]$, on supprime les ddl bloqués de chaque modèle, on résout, puis on remonte aux contraintes par $[D][B]\{u_e\}$.

:::: calcul Le gousset à deux triangles
- [4] RDM : $S = 400$ mm², $\sigma = 20$ MPa, $\Delta L = \sigma L/E = 20 \times 40/210\,000 \approx 0{,}00381$ mm et $\Delta h = -0{,}3 \times 0{,}00381 \approx -0{,}00114$ mm.
- [4] Chaque triangle a $2A = 1\,600$ mm² ; ses matrices $[B]$ et $[K_e]$, de 6 × 6, s'assemblent sur les 8 ddl des 4 nœuds.
- [4] Modèle B : 3 ddl bloqués ($u_1$, $v_1$, $u_4$), système 5 × 5. Le champ $u = \Delta L\,x/40$, $v = \Delta h\,y/40$ est linéaire : le CST le représente exactement (test du patch), et il équilibre les forces.
- [3] Contraintes du modèle B, dans les deux triangles :

  $$\sigma_{xx} = \frac{E}{1 - \nu^2}\left(\varepsilon_{xx} + \nu\,\varepsilon_{yy}\right) = \frac{E}{1 - \nu^2}\,\varepsilon_{xx}\,(1 - \nu^2) = 20 \text{ MPa}$$

- [4] Modèle A : 4 ddl bloqués ($u_1$, $v_1$, $u_4$, $v_4$), système 4 × 4 ; la contraction du bord gauche est interdite.
- [4] Résolution du modèle A : $u_2 \approx 0{,}00388$, $v_2 \approx 0{,}00079$, $u_3 \approx 0{,}00337$, $v_3 \approx -0{,}00028$ mm.
- [4] Contraintes : $(20{,}56\,;\,0{,}56\,;\,0{,}56)$ MPa dans (1, 2, 3) et $(19{,}44\,;\,5{,}83\,;\,-0{,}56)$ MPa dans (1, 3, 4) ; le nœud 4 retient la contraction avec $1\,278$ N vers le haut, le nœud 1 avec $1\,278$ N vers le bas.
- [1] Résultat :

  $$\text{modèle B : } \sigma_{xx} = 20{,}00 \text{ MPa partout} \qquad \text{modèle A : } \sigma_{yy} \text{ jusqu'à } 5{,}83 \text{ MPa}$$

::::

**Conclusion.** Le même maillage donne deux réponses : l'appui glissant laisse le gousset se contracter et retrouve la traction simple ; l'encastrement crée une contrainte transversale que deux triangles moyennent grossièrement. Les conditions aux limites pèsent autant que le maillage.

:::

```python run
YOUNG = 210000.0          # MPa
POISSON = 0.3
THICKNESS = 10.0          # mm
SIDE = 40.0               # mm
LOAD = 4000.0             # N, à chacun des nœuds 2 et 3
NODES = [(0.0, 0.0), (SIDE, 0.0), (SIDE, SIDE), (0.0, SIDE)]
ELEMENTS = [(0, 1, 2), (0, 2, 3)]
ROUNDING = 5e-3          # MPa, en dessous : zéro à l'arrondi
MODELS = {"A, encastré": [0, 1, 6, 7], "B, glissant": [0, 1, 6]}   # ddl bloqués


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


factor = YOUNG / (1 - POISSON ** 2)
hooke = [[factor, factor * POISSON, 0.0], [factor * POISSON, factor, 0.0], [0.0, 0.0, factor * (1 - POISSON) / 2]]


def strain_matrix(element):
    (x1, y1), (x2, y2), (x3, y3) = (NODES[n] for n in element)
    b = [y2 - y3, y3 - y1, y1 - y2]
    c = [x3 - x2, x1 - x3, x2 - x1]
    double_area = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)
    rows = [[0.0] * 6 for _ in range(3)]
    for i in range(3):
        rows[0][2 * i] = b[i] / double_area
        rows[1][2 * i + 1] = c[i] / double_area
        rows[2][2 * i], rows[2][2 * i + 1] = c[i] / double_area, b[i] / double_area
    return rows, double_area / 2


def dofs(element):
    return [2 * n + k for n in element for k in (0, 1)]


stiffness = [[0.0] * 8 for _ in range(8)]
for element in ELEMENTS:
    strain, area = strain_matrix(element)
    db = [[sum(hooke[r][k] * strain[k][j] for k in range(3)) for j in range(6)] for r in range(3)]
    for a, p in enumerate(dofs(element)):
        for b_, q in enumerate(dofs(element)):
            stiffness[p][q] += THICKNESS * area * sum(strain[k][a] * db[k][b_] for k in range(3))
forces = [0.0] * 8
forces[2] = forces[4] = LOAD


def solve(fixed):
    free = [i for i in range(8) if i not in fixed]
    rows = [[stiffness[i][j] for j in free] + [forces[i]] for i in free]
    n = len(free)
    for col in range(n):
        for row in range(col + 1, n):
            ratio = rows[row][col] / rows[col][col]
            rows[row] = [x - ratio * y for x, y in zip(rows[row], rows[col])]
    values = [0.0] * n
    for i in reversed(range(n)):
        values[i] = (rows[i][n] - sum(rows[i][j] * values[j] for j in range(i + 1, n))) / rows[i][i]
    u = [0.0] * 8
    for i, v in zip(free, values):
        u[i] = v
    return u


print(f"RDM : sigma = {fr(2 * LOAD / (SIDE * THICKNESS))} MPa")
for name, fixed in MODELS.items():
    u = solve(fixed)
    print(f"modèle {name} : u2 = {fr(u[2], 5)}, u3 = {fr(u[4], 5)}, v3 = {fr(u[5], 5)} mm")
    for element in ELEMENTS:
        strain, _ = strain_matrix(element)
        eps = [sum(strain[r][j] * u[d] for j, d in enumerate(dofs(element))) for r in range(3)]
        sig = [sum(hooke[r][k] * eps[k] for k in range(3)) for r in range(3)]
        label = "-".join(str(n + 1) for n in element)
        shown = [0.0 if abs(value) < ROUNDING else value for value in sig]
        print(f"  triangle {label} : sigma = (" + " ; ".join(fr(value) for value in shown) + ") MPa")
    reaction = sum(stiffness[7][j] * u[j] for j in range(8)) - forces[7]
    print(f"  réaction verticale au nœud 4 = {fr(reaction, 0)} N")
```

![Exercice 7 : contraintes exactes des deux triangles du gousset, en MPa, dessinées par triangle à l'échelle : modèle A encastré (à gauche), triangle 1-2-3 σxx = 20,56 et σyy = 0,56, triangle 1-3-4 σxx = 19,44 et σyy = 5,83, réactions verticales ±1 278 N ; modèle B glissant (à droite), σxx = 20,00 et σyy = 0 dans les deux triangles, déformée × 1 000 en tirets : allongement 0,00381 mm, contraction 0,00114 mm](img/efc-gousset-resultats.svg)

**Sur le graphe.**

- **Modèle A.** Les deux triangles n'ont pas la même contrainte, et $\sigma_{yy}$ monte à 5,83 MPa dans celui qui touche le nœud 4.
- **Modèle B.** Les deux triangles portent les mêmes 20 MPa : le champ uniforme de la RDM.
- **Tirets.** La déformée du modèle B s'allonge et se rétrécit, comme une éprouvette de traction.
- **Interprétation.** Avant de raffiner un maillage, on vérifie que les appuis du modèle sont ceux de la pièce réelle.

# Ce qu'il faut retenir

- Une tôle mince chargée dans son plan est en contrainte plane ; on la découpe en triangles CST, où le déplacement est linéaire :
  - $\boldsymbol{N_i = (a_i + b_i\,x + c_i\,y)/(2A)}$
- La déformation et la contrainte sont constantes dans chaque triangle :
  - $\boldsymbol{\{\varepsilon\} = [B]\{u_e\}}$
  - $\boldsymbol{\{\sigma\} = [D]\{\varepsilon\}}$
- La rigidité d'un élément, matrice 6 × 6, s'assemble comme celle d'une barre :
  - $\boldsymbol{[K_e] = t\,A\,[B]^{T}[D][B]}$
- On bloque juste les mouvements de corps rigide ou les symétries, puis on résout le système et on revient aux contraintes par élément :
  - $\boldsymbol{[K]\{U\} = \{F\}}$
- Le CST passe le test du patch : il reproduit exactement tout champ linéaire, donc toute contrainte uniforme.
- Il converge lentement en contrainte, d'où le raffinement local là où la contrainte varie :
  - $\boldsymbol{\text{erreur sur } \sigma = O(h)}$
- Platine percée : 2,22 avec 32 triangles (−26 %), 2,96 avec 512 (−1,4 %), contre 3 pour Kirsch, la valeur de référence :
  - $\boldsymbol{K_t = 3}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Interpoler le déplacement dans un triangle | $u = \sum N_i\,u_i$, $N_i = (a_i + b_i x + c_i y)/(2A)$ | Les formules |
| Passer des déplacements aux déformations | $\{\varepsilon\} = [B]\{u_e\}$, $[B]$ en $b_i/(2A)$, $c_i/(2A)$ | Exercice 2 |
| Écrire la loi de comportement d'une tôle | $[D] = \dfrac{E}{1 - \nu^2}[\ldots]$, contrainte plane | Les formules |
| Construire la rigidité d'un triangle | $[K_e] = t\,A\,[B]^{T}[D][B]$ | Exemple travaillé |
| Remplacer une pression sur un bord | $f_i = p\,t\,L/2$, ou Gauss à 2 points | Les formules |
| Vérifier un élément | test du patch : champ linéaire retrouvé | Exercice 3 |
| Valider un résultat de pic | raffiner jusqu'à stabilisation, comparer à Kirsch | Exercice 6 |
| Interpoler en un point d'un triangle | $N_i(P)$, somme égale à 1 | Exercice 1 |
| Charger un bord par une pression variable | $f_1 = t L (2p_1 + p_2)/6$, $f_2 = t L (p_1 + 2p_2)/6$ | Exercice 4 |
| Lire les efforts nodaux d'un élément | $\{f_e\} = t\,A\,[B]^T\{\sigma\}$, équilibrés | Exercice 5 |
| Modéliser un appui | bloquer ce que la pièce bloque, pas plus | Exercice 7 |

# Ressources et liens

- [YouTube — élément fini triangle à déformation constante (CST)](https://www.youtube.com/results?search_query=%C3%A9l%C3%A9ment+fini+triangle+d%C3%A9formation+constante+CST)
- [YouTube — constant strain triangle stiffness matrix derivation](https://www.youtube.com/results?search_query=constant+strain+triangle+stiffness+matrix+derivation)
- [YouTube — patch test and mesh convergence finite element](https://www.youtube.com/results?search_query=patch+test+mesh+convergence+finite+element)
- [Fracturemechanics.org — Kirsch, plaque percée d'un trou rond](https://www.fracturemechanics.org/hole.html)
- [Turner, Clough, Martin et Topp, « Stiffness and Deflection Analysis of Complex Structures », Journal of the Aeronautical Sciences, 1956 (DOI)](https://doi.org/10.2514/8.3664)
- [Wikipédia, en anglais — test du patch (Irons ; Zienkiewicz, Taylor et Zhu, The Finite Element Method, 6e édition)](https://en.wikipedia.org/wiki/Patch_test_(finite_elements))
- [code_aster — documentation de référence et tests de validation (EDF)](https://code-aster.org/)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
