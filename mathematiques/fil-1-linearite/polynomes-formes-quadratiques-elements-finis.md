---
id: Timmy-MAT-LIN-PFOR-001
titre: Polynômes de plusieurs variables et formes quadratiques : les fonctions de forme des éléments finis
niveau: expert
classe: BAC+4
filiere: [master, ingénieur]
tags: [master, BC05, MEC101, polynômes de plusieurs variables, formes quadratiques, hessienne, critère de Sylvester, théorème spectral, fonctions de forme, polynômes de Lagrange, polynômes d'Hermite, matrice de rigidité, potence]
ordre: 13
resume: Un polynôme de plusieurs variables se range par degré total ; à l'ordre 2, la formule de Taylor en donne un, piloté par la hessienne. Une forme quadratique s'écrit xᵀAx avec A symétrique ; le critère de Sylvester et le théorème spectral disent si c'est un bol ou une selle. Les fonctions de forme de Lagrange et d'Hermite décrivent le déplacement dans un élément fini ; l'énergie de déformation devient ½ uᵀKu. Application : la rigidité du bras de potence est définie positive, et la flèche de ≈ 4,73 mm se retrouve.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Vient de** : [Fonctions de plusieurs variables](fonctions-plusieurs-variables.md) (gradient, dérivées partielles) · [Polynômes d'interpolation et d'ajustement](../fil-5-algorithmique/polynomes-interpolation-ajustement.md) (fil 5, interpolation de Lagrange) · [Algèbre linéaire](../fil-2-geometrie-vecteurs/algebre-lineaire.md) (fil 2, valeurs et vecteurs propres) · **Sert à** : [Éléments finis de barre](../../resistance-des-materiaux/fil-6-elements-finis/elements-finis-barres.md) (RDM, fil 6) · [Éléments finis de poutre](../../resistance-des-materiaux/fil-6-elements-finis/elements-finis-poutres.md) (RDM, fil 6)

> **Programme officiel** · Master Mathématiques et applications, fiche nationale RNCP39416 (France compétences) · bloc RNCP39416BC05 « Modéliser, formaliser et résoudre mathématiquement un problème » (« Comprendre un problème et le modéliser mathématiquement à l'aide d'outils théoriques » ; « Vérifier théoriquement la validité des modèles adoptés ») ; Diplôme d'ingénieur du Cnam, spécialité mécanique, parcours structure (CYC9403A, RNCP 39056 puis 42534) · unité MEC101 « Introduction aux éléments finis » (2e année : « Élément fini de barre dans le plan », « Élément fini de poutre », « notions de fonctions de forme, convergence »)

# Ce que la notion représente

## Une énergie qui dépend de plusieurs déplacements

Le cours de RDM sur les [éléments finis de poutre](../../resistance-des-materiaux/fil-6-elements-finis/elements-finis-poutres.md) calcule la potence d'atelier avec quelques inconnues : les déplacements et les rotations des nœuds. L'énergie stockée dans le bras dépend de **toutes** ces inconnues à la fois.

<!-- zone-niveau energie-plusieurs-deplacements : BAC+2 → BAC+4 -->
::: niveau BAC+2
Notons $u_1, u_2, \dots, u_n$ les déplacements et rotations des nœuds. L'énergie stockée est une fonction de ces $n$ variables. Elle ne contient que des termes comme $u_1^2$ ou $u_1 u_2$ : c'est un **polynôme de degré 2**.

Trois outils servent dans ce cours. Les **polynômes de plusieurs variables** décrivent le déplacement dans un morceau de la structure. Les **formes quadratiques**, sommes de termes de degré 2, mesurent l'énergie. La **hessienne**, matrice des dérivées partielles secondes, dit si l'équilibre est un minimum de l'énergie. Leur emploi en éléments finis est vu au niveau de ce cours.
:::

::: niveau BAC+3
L'énergie de déformation est une fonction des inconnues nodales $u_1, \dots, u_n$, et même un **polynôme de degré 2** en ces inconnues. Ses termes de degré 2 forment une forme quadratique, de matrice symétrique.

Le calcul par éléments finis, vu au niveau de ce cours, s'appuie sur trois objets : les **polynômes de plusieurs variables** (le déplacement dans un élément), les **formes quadratiques** (l'énergie, toujours positive) et la **hessienne** (un équilibre est stable s'il minimise l'énergie).
:::

::: niveau BAC+4
Cette énergie est une fonction de plusieurs variables. Mieux : c'est un **polynôme de degré 2** en ces variables. Tout le calcul par éléments finis repose sur trois objets mathématiques :

- **Polynômes de plusieurs variables.** Ils décrivent le déplacement à l'intérieur d'un élément.
- **Formes quadratiques.** Elles mesurent l'énergie de déformation, toujours positive.
- **Hessienne.** Elle dit si un équilibre est un minimum de l'énergie, donc stable.
:::

::: facile
Une structure a plusieurs nœuds.
Chaque nœud peut bouger.
L'énergie de la structure dépend de tous ces mouvements.
Cette énergie est un polynôme de degré 2.
:::

## Des polynômes en deux variables

Un **monôme** de deux variables s'écrit $x^i y^j$ ; son **degré total** vaut $i + j$. Un polynôme de deux variables est une somme de monômes, et son degré est le plus grand degré total. Par exemple, $3 - 2x + xy + 5y^2$ est de degré 2.

La [formule de Taylor](formule-taylor.md) approchait une fonction d'une variable par un polynôme. En deux variables, c'est pareil : près d'un point, toute fonction assez régulière ressemble à un polynôme de degré 2. Ses termes de degré 2 forment une **forme quadratique**.

::: facile
Un polynôme de 2 variables mélange x et y.
On additionne les exposants de x et de y.
On obtient le degré du monôme.
:::

## Un bol ou une selle

<!-- zone-niveau bol-ou-selle : BAC+2 → BAC+4 -->
::: niveau BAC+2
Comparons deux fonctions de deux variables. La première, $q(x, y) = x^2 + y^2$, vaut 0 en $(0, 0)$ et est strictement positive ailleurs : sa surface est un **bol**. La seconde, $q(x, y) = x^2 - y^2$, donne $q(1, 0) = 1$ et $q(0, 1) = -1$ : sa surface est une **selle**, ou **col**.

Pour une énergie, la différence compte. Avec un bol, tout déplacement fait monter l'énergie : l'équilibre est **stable**. Avec une selle, il existe une direction où l'énergie baisse : la structure peut partir dans cette direction.
:::

::: niveau BAC+3
Une forme quadratique de deux variables est un **bol** quand sa matrice symétrique a deux valeurs propres strictement positives, comme $x^2 + y^2$. Elle est une **selle**, ou **col**, quand ses valeurs propres sont de signes opposés, comme $x^2 - y^2$, de matrice $\mathrm{diag}(1 \,; -1)$.

Pour une énergie mécanique, un bol autour d'un équilibre signifie que tout déplacement coûte de l'énergie : l'équilibre est **stable**. Une selle signale une direction où la structure part sans résistance.
:::

::: niveau BAC+4
Une forme quadratique de deux variables a deux allures typiques. Le **bol** est positif partout, sauf au centre où il vaut 0. La **selle**, ou **col**, monte dans une direction et descend dans une autre, comme un col de montagne.

Pour une énergie mécanique, la différence est décisive. Si l'énergie forme un bol autour d'un équilibre, tout déplacement coûte de l'énergie : l'équilibre est **stable**. Une selle signale au contraire une direction où la structure peut partir sans résistance.
:::

::: facile
Un bol monte dans toutes les directions.
Une selle monte d'un côté et descend de l'autre.
Une structure stable a une énergie en forme de bol.
:::

## Des polynômes qui valent 1 en un nœud

<!-- zone-niveau fonctions-de-forme : BAC+2 → BAC+4 -->
::: niveau BAC+2
Une barre est coupée en morceaux, les **éléments** ; on ne calcule le déplacement qu'aux extrémités, les **nœuds**. Sur un élément de longueur $\ell$, posons $\xi = x/\ell$, qui va de 0 à 1. Entre les nœuds, on relie les deux déplacements $u_1$ et $u_2$ par une droite :

$$u(\xi) = (1 - \xi)\,u_1 + \xi\,u_2$$

Les deux polynômes $N_1(\xi) = 1 - \xi$ et $N_2(\xi) = \xi$ sont les **fonctions de forme**, notion vue au niveau de ce cours. $N_1$ vaut 1 au nœud 1 et 0 au nœud 2 ; $N_2$ fait l'inverse. Les deux droites se croisent au milieu :

$$N_1\left(\frac{1}{2}\right) = N_2\left(\frac{1}{2}\right) = \frac{1}{2}$$

Une poutre fléchit et tourne : il faut aussi respecter la pente aux nœuds, avec des polynômes de degré 3 appelés polynômes d'**Hermite**.
:::

::: niveau BAC+3
Dans un élément fini, notion vue au niveau de ce cours, le déplacement n'est connu qu'aux nœuds. Entre eux, on l'interpole par des polynômes, les **fonctions de forme** : chacune vaut 1 à son nœud et 0 aux autres, comme la base de Lagrange de l'[interpolation](../fil-5-algorithmique/polynomes-interpolation-ajustement.md).

Pour une barre, seul le déplacement aux nœuds compte : les polynômes de Lagrange suffisent. Une poutre fléchit et tourne : il faut aussi la pente aux nœuds, d'où les polynômes d'**Hermite**, de degré 3.
:::

::: niveau BAC+4
Dans un élément fini, on ne connaît le déplacement qu'aux nœuds. Entre les nœuds, on l'interpole par des polynômes appelés **fonctions de forme**. Chacune vaut 1 à son nœud et 0 aux autres, comme la base de Lagrange du cours sur l'[interpolation](../fil-5-algorithmique/polynomes-interpolation-ajustement.md).

Une barre n'a besoin que du déplacement aux nœuds : des polynômes de Lagrange suffisent. Une poutre fléchit et tourne : il faut aussi tenir la pente aux nœuds, avec les polynômes d'**Hermite**.
:::

```mermaid
flowchart TB
    P["Polynômes de plusieurs variables<br/>degré total, Taylor ordre 2"] --> Q["Forme quadratique<br/>q(x) = xᵀAx"]
    Q --> S["Sylvester, théorème spectral<br/>bol ou selle"]
    Q --> H["Hessienne<br/>nature d'un point critique"]
    F["Fonctions de forme<br/>Lagrange, Hermite"] --> U["Énergie U = ½ uᵀKu"]
    U --> H
    S --> K["K définie positive :<br/>équilibre stable et unique"]
    H --> K
```

> **À retenir** : une forme quadratique $q(\mathbf{x}) = \mathbf{x}^{T} A\,\mathbf{x}$, avec $A$ symétrique, est **définie positive** quand tous les mineurs principaux dominants de $A$ sont strictement positifs : c'est le critère de Sylvester. Ses valeurs propres sont alors toutes strictement positives. L'énergie de déformation $U = \frac{1}{2}\,\mathbf{u}^{T} K\,\mathbf{u}$ d'une structure bien tenue en est une : son minimum est l'équilibre.

::: facile
Une fonction de forme vaut 1 à son nœud.
Elle vaut 0 aux autres nœuds.
Avec ces fonctions, on calcule le déplacement partout.
:::

# Les formules

## Degré total et dimension de l'espace des polynômes

On note $\mathbb{R}_k[x, y]$ l'ensemble des polynômes de deux variables de degré total au plus $k$. C'est un espace vectoriel ; les monômes $x^i y^j$ avec $i + j \leq k$ en forment une base.

$$\dim \mathbb{R}_k[x, y] = \frac{(k + 1)(k + 2)}{2}$$

:::: calcul Nombre de monômes de degré total au plus k
- [3] On range les monômes par degré total $d$. Pour un degré $d$ fixé, l'exposant $i$ de $x$ va de 0 à $d$, et $j = d - i$.
- [4] Il y a donc $d + 1$ monômes de degré exactement $d$ : par exemple $x^2$, $xy$, $y^2$ pour $d = 2$.
- [3] On additionne pour $d$ allant de 0 à $k$ :

  $$\dim \mathbb{R}_k[x, y] = 1 + 2 + \dots + (k + 1)$$

- [4] C'est la somme des $k + 1$ premiers entiers, égale à $(k + 1)(k + 2)/2$.
- [1] Résultat :

  $$\dim \mathbb{R}_k[x, y] = \frac{(k + 1)(k + 2)}{2}$$

::::

**Ce que cela représente.**

- **Données.** Les polynômes de degré au plus 1, puis au plus 2, en $x$ et $y$.
- **Méthode.** On applique la formule avec $k = 1$, puis $k = 2$ :

  $$\dim \mathbb{R}_1[x, y] = \frac{2 \times 3}{2} = 3 \qquad \dim \mathbb{R}_2[x, y] = \frac{3 \times 4}{2} = 6$$

- **Résultat.** $\dim \mathbb{R}_1[x, y] = 3$, de base $(1, x, y)$ ; $\dim \mathbb{R}_2[x, y] = 6$, de base $(1, x, y, x^2, xy, y^2)$.
- **Interprétation.** Un triangle à 3 nœuds porte un polynôme de degré 1, un triangle à 6 nœuds un polynôme de degré 2 : autant de nœuds que de coefficients.

En $n$ variables, le même dénombrement donne $\binom{n + k}{k}$ monômes de degré au plus $k$ ; pour $n = 3$ et $k = 1$, on trouve 4, les quatre nœuds d'un tétraèdre.

## La formule de Taylor à l'ordre 2 : un polynôme de degré 2

Soit $f$ une fonction de deux variables de classe $C^2$ près du point $(a, b)$. Le théorème de Schwarz donne $\frac{\partial^2 f}{\partial x \partial y} = \frac{\partial^2 f}{\partial y \partial x}$. On range les dérivées secondes dans la **matrice hessienne** :

$$H_f(a, b) = \begin{pmatrix} f_{xx} & f_{xy} \\ f_{xy} & f_{yy} \end{pmatrix}$$

Les indices désignent les dérivées partielles en $(a, b)$, par exemple $f_{xy} = \frac{\partial^2 f}{\partial x \partial y}(a, b)$. La formule de Taylor-Young à l'ordre 2 s'écrit, avec $\mathbf{h} = (h, k)$ :

$$f(a + h, b + k) = f(a, b) + f_x\,h + f_y\,k + \frac{1}{2}\left(f_{xx}\,h^2 + 2 f_{xy}\,hk + f_{yy}\,k^2\right) + o\left(h^2 + k^2\right)$$

Le terme d'ordre 1 est le produit scalaire du [gradient](fonctions-plusieurs-variables.md) par $\mathbf{h}$. Le terme d'ordre 2 est la forme quadratique $\frac{1}{2}\,\mathbf{h}^{T} H_f\,\mathbf{h}$.

Exemple avec $f(x, y) = e^{x} \cos y$ au point $(0, 0)$.

:::: calcul Polynôme de Taylor d'ordre 2 de f(x, y) = eˣ cos y en (0, 0)
- [3] Dérivées premières, en traitant l'autre variable comme une constante : $f_x = e^{x} \cos y$ et $f_y = -e^{x} \sin y$.
- [4] En $(0, 0)$ : $e^0 = 1$, $\cos 0 = 1$ et $\sin 0 = 0$, donc $f(0, 0) = 1$, $f_x = 1$, $f_y = 0$.
- [3] Dérivées secondes : $f_{xx} = e^{x} \cos y$, $f_{xy} = -e^{x} \sin y$, $f_{yy} = -e^{x} \cos y$.
- [4] En $(0, 0)$, elles valent $1$, $0$ et $-1$ : la hessienne est $\mathrm{diag}(1, -1)$.
- [2] On remplace dans la formule de Taylor :

  $$T_2(x, y) = 1 + 1 \times x + 0 \times y + \frac{1}{2}\left(1 \times x^2 + 0 - 1 \times y^2\right)$$

- [1] Le polynôme de Taylor d'ordre 2 :

  $$T_2(x, y) = 1 + x + \frac{x^2 - y^2}{2}$$

::::

**Ce que cela représente.**

- **Données.** $f(x, y) = e^{x} \cos y$ et le point voisin $(0{,}1 \,;\, 0{,}2)$.
- **Méthode.** On compare la valeur exacte et le polynôme :

  $$T_2(0{,}1 \,;\, 0{,}2) = 1 + 0{,}1 + \frac{0{,}01 - 0{,}04}{2} = 1{,}085$$

- **Résultat.** $f(0{,}1 \,;\, 0{,}2) \approx 1{,}0831$ : l'écart vaut environ $0{,}0019$, contre $0{,}017$ pour l'approximation affine $1 + x$.
- **Interprétation.** Le terme de degré 2 corrige la courbure. Sa partie $\frac{1}{2}(x^2 - y^2)$ est une selle : elle monte selon $x$ et descend selon $y$.

## Formes quadratiques et matrices symétriques

Une **forme quadratique** sur $\mathbb{R}^n$ est un polynôme homogène de degré 2 : chaque monôme a un degré total égal à 2. Elle s'écrit avec une unique matrice **symétrique** $A$ :

$$q(\mathbf{x}) = \mathbf{x}^{T} A\,\mathbf{x} = \sum_{i=1}^{n} \sum_{j=1}^{n} a_{ij}\,x_i\,x_j$$

En deux variables, le terme croisé se partage en deux moitiés égales, placées hors de la diagonale :

$$q(x, y) = a\,x^2 + 2b\,xy + c\,y^2 \qquad A = \begin{pmatrix} a & b \\ b & c \end{pmatrix}$$

:::: calcul La matrice de q(x, y) = 5x² + 4xy + 2y²
- [3] Les coefficients de $x^2$ et $y^2$ vont sur la diagonale : $a = 5$, $c = 2$.
- [4] Le coefficient de $xy$ vaut $4 = 2b$, donc $b = 2$ : on le partage entre les deux cases hors diagonale.
- [3] On contrôle par le produit matriciel :

  $$\begin{pmatrix} x & y \end{pmatrix} \begin{pmatrix} 5 & 2 \\ 2 & 2 \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix} = x\,(5x + 2y) + y\,(2x + 2y)$$

- [4] On développe : $5x^2 + 2xy + 2xy + 2y^2 = 5x^2 + 4xy + 2y^2$.
- [1] La matrice symétrique de la forme :

  $$A = \begin{pmatrix} 5 & 2 \\ 2 & 2 \end{pmatrix}$$

::::

On dit que $q$ est :

- **définie positive** si $q(\mathbf{x}) > 0$ pour tout $\mathbf{x} \neq \mathbf{0}$ (le bol) ;
- **positive** si $q(\mathbf{x}) \geq 0$ pour tout $\mathbf{x}$, avec peut-être des directions où elle s'annule ;
- **définie négative** si $-q$ est définie positive ;
- **non définie** si elle prend des valeurs strictement positives et strictement négatives (la selle).

## Le critère de Sylvester

Les **mineurs principaux dominants** de $A$ sont les déterminants $\Delta_1, \Delta_2, \dots, \Delta_n$ de ses sous-matrices en haut à gauche, de taille 1, 2, …, $n$.

**Critère de Sylvester.** Une matrice symétrique réelle $A$ est définie positive si et seulement si tous ses mineurs principaux dominants sont strictement positifs ([Bibm@th, matrice symétrique définie positive](https://www.bibmath.net/dico/index.php?action=affiche&quoi=.%2Fm%2Fmatsympos.html)).

On démontre le cas $n = 2$, celui des exemples du cours, avec la **forme canonique** du [second degré](polynomes-second-degre.md).

::: demonstration

**Données.** $q(x, y) = a\,x^2 + 2b\,xy + c\,y^2$, de matrice $A = \begin{pmatrix} a & b \\ b & c \end{pmatrix}$, avec $\Delta_1 = a$ et $\Delta_2 = ac - b^2$.

**On cherche.** L'équivalence : $q$ définie positive si et seulement si $a > 0$ et $ac - b^2 > 0$.

**Raisonnement.** Démonstration directe dans chaque sens : on évalue $q$ en deux vecteurs bien choisis, puis on écrit $q$ sous forme canonique en complétant le carré.

**Étape 1, condition nécessaire.** Supposons $q$ définie positive. Le vecteur $(1, 0)$ n'est pas nul, donc $q(1, 0) = a > 0$.

On évalue ensuite $q$ en $(-b, a)$, non nul puisque $a > 0$ :

$$q(-b, a) = a\,b^2 - 2b \times b\,a + c\,a^2 = a\,(ac - b^2)$$

Ce nombre est strictement positif, et $a > 0$ : on divise par $a$, donc $ac - b^2 > 0$.

**Étape 2, condition suffisante.** Supposons $a > 0$ et $ac - b^2 > 0$.

:::: calcul Forme canonique de q(x, y)
- [3] On met $a$ en facteur dans les termes en $x$, possible car $a \neq 0$ :

  $$q(x, y) = a\left(x^2 + \frac{2b}{a}\,xy\right) + c\,y^2$$

- [4] On reconnaît le début d'un carré : $x^2 + \frac{2b}{a}\,xy = \left(x + \frac{b}{a}\,y\right)^2 - \frac{b^2}{a^2}\,y^2$.
- [3] On remplace, puis on regroupe les termes en $y^2$ :

  $$q(x, y) = a\left(x + \frac{b}{a}\,y\right)^2 + \left(c - \frac{b^2}{a}\right) y^2$$

- [4] On réduit au même dénominateur : $c - \frac{b^2}{a} = \frac{ac - b^2}{a}$.
- [1] Forme canonique :

  $$q(x, y) = a\left(x + \frac{b}{a}\,y\right)^2 + \frac{ac - b^2}{a}\,y^2$$

::::

Les deux coefficients $a$ et $(ac - b^2)/a$ sont strictement positifs. Donc $q(x, y) \geq 0$, et $q(x, y) = 0$ impose $y = 0$, puis $x + 0 = 0$. Ainsi $q(\mathbf{x}) > 0$ pour tout $\mathbf{x} \neq \mathbf{0}$.

**Conclusion.** En dimension 2, $q$ est définie positive si et seulement si $\Delta_1 = a > 0$ et $\Delta_2 = ac - b^2 > 0$.

:::

**Ce que cela représente.**

- **Données.** $q(x, y) = 5x^2 + 4xy + 2y^2$, de matrice $A = \begin{pmatrix} 5 & 2 \\ 2 & 2 \end{pmatrix}$.
- **Méthode.** On calcule les deux mineurs :

  $$\Delta_1 = 5 \qquad \Delta_2 = 5 \times 2 - 2 \times 2 = 6$$

- **Résultat.** $\Delta_1 = 5 > 0$ et $\Delta_2 = 6 > 0$ : la forme est définie positive.
- **Interprétation.** Sa forme canonique $5\left(x + 0{,}4\,y\right)^2 + 1{,}2\,y^2$ est une somme de deux carrés à coefficients positifs : un bol.

La **signature** de $q$ est le couple $(p, m)$ : nombre de valeurs propres strictement positives, nombre de valeurs propres strictement négatives. La [loi d'inertie de Sylvester](https://www.bibmath.net/dico/index.php?action=affiche&quoi=.%2Fs%2Fsylvester.html) assure que ce couple ne dépend pas de la base choisie. Une forme de $\mathbb{R}^n$ est définie positive quand sa signature vaut $(n, 0)$.

## Réduire une forme quadratique : le théorème spectral

**Théorème spectral.** Toute matrice symétrique réelle $A$ se diagonalise dans une base orthonormée de vecteurs propres ([Bibm@th, théorème spectral](https://www.bibmath.net/dico/index.php?action=affiche&quoi=.%2Fs%2Fspectral.html)). Il existe une matrice $P$ orthogonale, $P^{T} P = I$, et une matrice diagonale $D$ telles que :

$$A = P\,D\,P^{T}$$

Les nouvelles coordonnées $\mathbf{X} = P^{T} \mathbf{x}$ font disparaître les termes croisés :

$$q(\mathbf{x}) = \lambda_1\,X_1^2 + \lambda_2\,X_2^2 + \dots + \lambda_n\,X_n^2$$

La forme est définie positive si et seulement si toutes les valeurs propres $\lambda_i$ sont strictement positives. En dimension 2, $\Delta_2 = \det A = \lambda_1\,\lambda_2$.

:::: calcul Réduction de q(x, y) = 5x² + 4xy + 2y²
- [3] Les valeurs propres annulent le polynôme caractéristique $\det(A - \lambda I)$ :

  $$(5 - \lambda)(2 - \lambda) - 4 = \lambda^2 - 7\lambda + 6$$

- [4] Son discriminant vaut $49 - 24 = 25$, donc $\lambda = \frac{7 \pm 5}{2}$ : $\lambda_1 = 6$ et $\lambda_2 = 1$.
- [3] Pour $\lambda_1 = 6$, la première ligne de $A - 6I$ donne $-x + 2y = 0$ : vecteur propre $(2, 1)$.
- [4] Pour $\lambda_2 = 1$, la première ligne de $A - I$ donne $4x + 2y = 0$ : vecteur propre $(1, -2)$. On divise chacun par sa norme $\sqrt{5}$.
- [3] Nouvelles coordonnées : $X = \frac{2x + y}{\sqrt{5}}$ et $Y = \frac{x - 2y}{\sqrt{5}}$.
- [4] Contrôle : $6\,(2x + y)^2 + (x - 2y)^2 = 25x^2 + 20xy + 10y^2$, puis on divise par 5.
- [1] La forme réduite :

  $$q(x, y) = 6\,X^2 + Y^2$$

::::

![1. Lignes de niveau q = 1, 4 et 9 de la forme définie positive q(x, y) = 5x² + 4xy + 2y² : des ellipses de même centre ; axes propres u₁ = (2 ; 1)/√5 (valeur propre 6, orange) et u₂ = (1 ; −2)/√5 (valeur propre 1, violet). 2. Dans la base propre, q = 6X² + Y² : demi-axes √(c/6) sur X et √c sur Y, soit ≈ 0,41 et 1 pour q = 1, ≈ 1,22 et 3 pour q = 9](img/pfq-ellipses.svg)

**Sur le graphe.**

- **Panneau 1.** Les lignes de niveau $q = 1$, $4$, $9$ sont des ellipses inclinées, de grand axe porté par $\mathbf{u}_2$.
- **Flèches.** Les vecteurs propres $\mathbf{u}_1 = (2 \,;\, 1)/\sqrt{5}$ et $\mathbf{u}_2 = (1 \,;\, -2)/\sqrt{5}$ sont orthogonaux : $2 \times 1 + 1 \times (-2) = 0$.
- **Panneau 2.** Dans la base propre, l'ellipse $q = c$ a pour demi-axes $\sqrt{c/6}$ et $\sqrt{c}$, par exemple $\sqrt{1/6} \approx 0{,}41$ et 1.
- **Interprétation.** La forme monte vite selon $\mathbf{u}_1$ ($\lambda_1 = 6$) et lentement selon $\mathbf{u}_2$ ($\lambda_2 = 1$). La plus petite valeur propre donne la direction la plus « molle ».

## Hessienne et nature d'un point critique

Un point $\mathbf{a}$ est **critique** pour $f$ quand le gradient s'y annule. La formule de Taylor se réduit alors au terme quadratique :

$$f(\mathbf{a} + \mathbf{h}) - f(\mathbf{a}) = \frac{1}{2}\,\mathbf{h}^{T} H_f(\mathbf{a})\,\mathbf{h} + o\left(\lVert \mathbf{h} \rVert^2\right)$$

Le signe de la forme quadratique décide de la nature du point ([Bibm@th, matrice hessienne](https://www.bibmath.net/dico/index.php?action=affiche&quoi=.%2Fh%2Fhessienne.html)) :

- **Hessienne définie positive.** Le point est un minimum local strict.
- **Hessienne définie négative.** Le point est un maximum local strict.
- **Valeurs propres de signes opposés.** Le point est un **col**, ou point selle ([Bibm@th, point col](https://www.bibmath.net/dico/index.php?action=affiche&quoi=.%2Fp%2Fpointcol.html)).
- **Une valeur propre nulle.** On ne peut pas conclure avec l'ordre 2 : $x^4 + y^2$ a un minimum en $(0, 0)$, $x^3 + y^2$ n'en a pas.

En dimension 2, on lit tout sur $\det H_f = \lambda_1\,\lambda_2$ et sur $f_{xx}$ : déterminant négatif, col ; déterminant positif, minimum si $f_{xx} > 0$, maximum si $f_{xx} < 0$.

**Ce que cela représente.**

- **Données.** $f(x, y) = x^2 - y^2$ ; son gradient $(2x \,;\, -2y)$ s'annule en $(0, 0)$.
- **Méthode.** On calcule la hessienne et son déterminant :

  $$H_f = \begin{pmatrix} 2 & 0 \\ 0 & -2 \end{pmatrix} \qquad \det H_f = 2 \times (-2) = -4$$

- **Résultat.** $\det H_f = -4 < 0$ : les valeurs propres 2 et $-2$ sont de signes opposés, $(0, 0)$ est un col.
- **Interprétation.** Le long de l'axe des $x$, $f$ a un minimum ; le long de l'axe des $y$, un maximum. Le point n'est ni l'un ni l'autre.

![Un col : f(x, y) = x² − y², de hessienne diag(2 ; −2). 1. La surface en selle sur [−1 ; 1]², coupes à y constant en orange (paraboles qui montent), coupes à x constant en bleu (paraboles qui descendent), le col O au centre. 2. Lignes de niveau x² − y² = c pour c = ±0,25, ±1, ±2,25 : des hyperboles, séparées par les droites y = x et y = −x (niveau 0)](img/pfq-col.svg)

**Sur le graphe.**

- **Panneau 1.** La coupe orange $z = x^2$ monte des deux côtés du col ; la coupe bleue $z = -y^2$ descend des deux côtés.
- **Panneau 2.** Les lignes de niveau $x^2 - y^2 = c$ sont des hyperboles : orange pour $c > 0$, bleues pour $c < 0$.
- **Tirets gris.** Le niveau $c = 0$ est fait des deux droites $y = x$ et $y = -x$, qui se croisent au col.
- **Interprétation.** Autour d'un minimum, les lignes de niveau se referment en ellipses. Autour d'un col, elles se croisent : c'est le signe visuel d'une hessienne non définie.

## Les fonctions de forme de Lagrange

Un élément de barre de longueur $\ell$ va du nœud 1, en $x = 0$, au nœud 2, en $x = \ell$. On travaille sur l'élément de référence, avec la coordonnée réduite $\xi = x/\ell$ de $[0 \,;\, 1]$. Le déplacement axial s'interpole par des polynômes de degré 1 :

$$u(\xi) = N_1(\xi)\,u_1 + N_2(\xi)\,u_2 \qquad N_1(\xi) = 1 - \xi \qquad N_2(\xi) = \xi$$

Avec un nœud de plus au milieu, en $\xi = 1/2$, on passe au degré 2. Ce sont les polynômes de la base de Lagrange pour les abscisses 0, $1/2$ et 1 :

$$N_1(\xi) = (1 - \xi)(1 - 2\xi) \qquad N_2(\xi) = 4\xi\,(1 - \xi) \qquad N_3(\xi) = \xi\,(2\xi - 1)$$

Chaque fonction vaut 1 à son nœud et 0 aux autres : $N_i(\xi_j) = \delta_{ij}$, le symbole de Kronecker. Elles forment aussi une **partition de l'unité**.

::: demonstration

**Données.** Les fonctions de forme $N_1, \dots, N_m$ de Lagrange, de degré au plus $m - 1$, pour $m$ nœuds distincts $\xi_1, \dots, \xi_m$ de $[0 \,;\, 1]$.

**On cherche.** La somme $N_1(\xi) + \dots + N_m(\xi)$ pour tout $\xi$.

**Raisonnement.** Démonstration directe : on reconnaît dans la somme le polynôme d'interpolation de la fonction constante égale à 1, puis on utilise l'unicité de ce polynôme.

**Étape 1, la somme interpole la constante 1.** La somme $S = \sum_{i} 1 \times N_i$ est le polynôme d'interpolation de Lagrange des valeurs $y_i = 1$. Il vaut 1 en chaque nœud et son degré est au plus $m - 1$.

**Étape 2, unicité.** Le polynôme constant 1 vérifie les mêmes conditions. D'après le théorème d'unicité du cours sur l'[interpolation](../fil-5-algorithmique/polynomes-interpolation-ajustement.md), les deux polynômes sont égaux.

**Étape 3, contrôle sur l'élément quadratique.**

:::: calcul Somme des trois fonctions de forme quadratiques
- [3] On développe chaque fonction de forme :

  $$N_1(\xi) = 1 - 3\xi + 2\xi^2 \qquad N_2(\xi) = 4\xi - 4\xi^2 \qquad N_3(\xi) = 2\xi^2 - \xi$$

- [4] Coefficient de $\xi^2$ dans la somme : $2 - 4 + 2 = 0$.
- [4] Coefficient de $\xi$ dans la somme : $-3 + 4 - 1 = 0$. Le terme constant vaut 1.
- [1] Partition de l'unité :

  $$N_1(\xi) + N_2(\xi) + N_3(\xi) = 1$$

::::

**Conclusion.** Pour tout $\xi$ de $[0 \,;\, 1]$, $\sum_{i} N_i(\xi) = 1$ : si tous les nœuds se déplacent de la même quantité $c$, alors $u(\xi) = c$ partout dans l'élément.

:::

**Ce que cela représente.**

- **Données.** Élément quadratique, déplacements nodaux tous égaux à $c$ : une translation d'ensemble.
- **Méthode.** On remplace dans l'interpolation et on factorise $c$ :

  $$u(\xi) = c\,N_1(\xi) + c\,N_2(\xi) + c\,N_3(\xi) = c$$

- **Résultat.** $u$ est constant, donc sa dérivée est nulle : $\varepsilon = \frac{du}{dx} = 0$.
- **Interprétation.** Un mouvement de corps rigide ne déforme pas l'élément et ne coûte aucune énergie. Toute fonction de forme correcte doit le reproduire exactement.

## Les fonctions de forme d'Hermite

Un élément de poutre porte, à chaque nœud, un déplacement $v$ et une rotation $\theta = \frac{dv}{dx}$. Les quatre conditions $v(0) = v_1$, $v'(0) = \theta_1$, $v(\ell) = v_2$, $v'(\ell) = \theta_2$ fixent un polynôme de degré 3, qui a quatre coefficients :

$$v(\xi) = H_1(\xi)\,v_1 + H_2(\xi)\,\theta_1 + H_3(\xi)\,v_2 + H_4(\xi)\,\theta_2$$

Les quatre **polynômes d'Hermite** cubiques valent :

$$H_1 = 1 - 3\xi^2 + 2\xi^3 \qquad H_2 = \ell\,(\xi - 2\xi^2 + \xi^3) \qquad H_3 = 3\xi^2 - 2\xi^3 \qquad H_4 = \ell\,(-\xi^2 + \xi^3)$$

Le cours sur les [éléments finis de poutre](../../resistance-des-materiaux/fil-6-elements-finis/elements-finis-poutres.md) les note $N_1, \dots, N_4$ et les construit à partir de la RDM. Chacun tient une seule des quatre conditions nodales, comme le montre ce tableau, où $H' = \frac{dH}{dx} = \frac{1}{\ell}\,\frac{dH}{d\xi}$ :

| Fonction | valeur en $\xi = 0$ | pente $H'$ en $\xi = 0$ | valeur en $\xi = 1$ | pente $H'$ en $\xi = 1$ |
|---|---|---|---|---|
| $H_1$ | 1 | 0 | 0 | 0 |
| $H_2$ | 0 | 1 | 0 | 0 |
| $H_3$ | 0 | 0 | 1 | 0 |
| $H_4$ | 0 | 0 | 0 | 1 |

![Fonctions de forme sur l'élément de référence ξ ∈ [0 ; 1]. 1. Lagrange linéaires : N₁ = 1 − ξ et N₂ = ξ. 2. Lagrange quadratiques, nœuds 0, 1/2 et 1 : N₁ = (1 − ξ)(1 − 2ξ), N₂ = 4ξ(1 − ξ), N₃ = ξ(2ξ − 1) ; minimum de N₁ et de N₃ : −0,125. 3. Hermite cubiques : H₁ = 1 − 3ξ² + 2ξ³, H₃ = 3ξ² − 2ξ³, H₂/ℓ = ξ − 2ξ² + ξ³ (maximum 4/27 ≈ 0,148 en ξ = 1/3), H₄/ℓ = −ξ² + ξ³ (minimum −4/27 ≈ −0,148 en ξ = 2/3)](img/pfq-fonctions-forme.svg)

**Sur le graphe.**

- **Panneau 1.** Les deux droites se croisent en $\xi = 1/2$, à la hauteur $1/2$ ; leur somme vaut 1 partout.
- **Panneau 2.** $N_1$ descend sous l'axe jusqu'à $N_1(3/4) = -0{,}125$ : une fonction de forme n'est pas forcément positive.
- **Panneau 3.** $H_1$ et $H_3$ partent et arrivent à l'horizontale ; $H_2/\ell$ et $H_4/\ell$ sont nulles aux nœuds, avec $H_2/\ell = 4/27 \approx 0{,}148$ en $\xi = 1/3$.
- **Interprétation.** Lagrange recopie des valeurs ; Hermite recopie des valeurs et des pentes. C'est ce qui raccorde sans cassure deux éléments de poutre voisins.

## L'énergie de déformation est une forme quadratique

L'énergie de déformation d'une barre de rigidité $E\,S$ constante s'écrit avec la dérivée du déplacement, la déformation $\varepsilon = \frac{du}{dx}$ :

$$U = \frac{1}{2} \int_0^\ell E\,S \left(\frac{du}{dx}\right)^2 dx$$

Avec l'interpolation de Lagrange linéaire, $U$ devient une forme quadratique des déplacements nodaux $\mathbf{u} = (u_1, u_2)$.

![Éléments finis à deux nœuds (schéma). 1. Élément de barre de longueur ℓ, section S, module E : un déplacement axial par nœud, u₁ et u₂ ; coordonnée réduite ξ = x/ℓ de 0 au nœud 1 à 1 au nœud 2. 2. Élément de poutre : à chaque nœud un déplacement v (vers le haut) et une rotation θ (sens trigonométrique), soit quatre degrés de liberté v₁, θ₁, v₂, θ₂](img/pfq-element.svg)

**Sur le schéma.**

- **Panneau 1.** La barre a deux inconnues, $u_1$ et $u_2$, comptées positives selon $x$ ; $\xi$ va de 0 à 1.
- **Panneau 2.** La poutre en a quatre : $v_1$, $\theta_1$, $v_2$, $\theta_2$, avec $\theta = \frac{dv}{dx}$.
- **Interprétation.** Le nombre de conditions aux nœuds fixe le degré : 2 conditions pour une droite, 4 pour une cubique.

::: demonstration

**Données.** Barre de longueur $\ell$, de section $S$ et de module $E$ constants ; $u(x) = N_1(x)\,u_1 + N_2(x)\,u_2$ avec $N_1 = 1 - x/\ell$ et $N_2 = x/\ell$.

**On cherche.** La matrice symétrique $K$ telle que $U = \frac{1}{2}\,\mathbf{u}^{T} K\,\mathbf{u}$.

**Raisonnement.** Démonstration directe : on dérive les fonctions de forme, on écrit le carré de la déformation comme une forme quadratique, puis on intègre sur la longueur.

:::: calcul Matrice de rigidité de la barre par intégration
- [3] On dérive chaque fonction de forme par rapport à $x$ : $N_1'(x) = -1/\ell$ et $N_2'(x) = 1/\ell$. On les range dans la ligne $B = \begin{pmatrix} -1/\ell & 1/\ell \end{pmatrix}$.
- [4] La déformation vaut alors $\varepsilon = B\,\mathbf{u} = \frac{u_2 - u_1}{\ell}$, constante le long de la barre.
- [3] Le carré d'un nombre s'écrit $\varepsilon^2 = \mathbf{u}^{T} B^{T} B\,\mathbf{u}$, donc :

  $$U = \frac{1}{2}\,\mathbf{u}^{T} \left( \int_0^\ell B^{T} E\,S\,B\,dx \right) \mathbf{u}$$

- [4] Le produit $B^{T} B$ vaut $\frac{1}{\ell^2} \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$ ; il ne dépend pas de $x$.
- [4] On intègre une constante sur $[0 \,;\, \ell]$ : on la multiplie par $\ell$, ce qui laisse $\frac{E\,S}{\ell}$ en facteur.
- [1] Matrice de rigidité de l'élément de barre :

  $$K = \frac{E\,S}{\ell} \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$$

::::

**Conclusion.** L'énergie de déformation de la barre est la forme quadratique $U = \frac{1}{2}\,\mathbf{u}^{T} K\,\mathbf{u} = \frac{E\,S}{2\,\ell}\,(u_2 - u_1)^2$, de matrice $K$ symétrique.

:::

Les ouvrages notent souvent cette matrice $\frac{E\,A}{L}$, avec $A$ l'aire de la section ; ici $A$ désigne déjà une matrice, d'où la notation $S$ du cours de RDM.

**Ce que cela représente.**

- **Données.** Tronçon d'acier Ø 20 mm : $S = \pi \times 10^2 \approx 314{,}16$ mm², $\ell = 400$ mm, $E = 210\,000$ MPa.
- **Méthode.** Raideur et mineurs de $K$, en N/mm :

  $$k = \frac{E\,S}{\ell} \approx 164\,934 \qquad \Delta_1 = k > 0 \qquad \Delta_2 = k^2 - k^2 = 0$$

- **Résultat.** $K$ est positive, pas définie positive : $U = 0$ pour $u_1 = u_2$. Ses valeurs propres valent $0$ et $2k$.
- **Interprétation.** La valeur propre nulle est la translation rigide. Une fois un nœud bloqué, $u_1 = 0$, il reste $U = \frac{1}{2}\,k\,u_2^2$ : définie positive.

Sous des charges nodales $\mathbf{F}$, l'équilibre rend minimale l'**énergie potentielle totale** $\Pi(\mathbf{u}) = \frac{1}{2}\,\mathbf{u}^{T} K\,\mathbf{u} - \mathbf{F}^{T} \mathbf{u}$. Pour $K$ symétrique, son gradient vaut $K\,\mathbf{u} - \mathbf{F}$, et sa hessienne est $K$. Le point critique vérifie donc $K\,\mathbf{u} = \mathbf{F}$ ; c'est un minimum unique quand $K$ réduite est définie positive.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\mathbb{R}_k[x, y]$ | polynômes de deux variables de degré total au plus $k$ | 6 coefficients pour un triangle à 6 nœuds |
| $H_f$ | matrice hessienne des dérivées secondes | nature d'un équilibre |
| $q(\mathbf{x}) = \mathbf{x}^{T} A\,\mathbf{x}$ | forme quadratique de matrice symétrique $A$ | énergie de déformation |
| $\Delta_1, \dots, \Delta_n$ | mineurs principaux dominants | critère de Sylvester sur $K$ réduite |
| $\lambda_i$, $P$ | valeurs propres, matrice orthogonale des vecteurs propres | directions de rigidité extrême |
| $\xi = x/\ell$ | coordonnée réduite de l'élément | position le long du bras |
| $N_i$ | fonctions de forme de Lagrange | déplacement axial d'une barre |
| $H_1, \dots, H_4$ | polynômes d'Hermite cubiques | déformée d'un élément de poutre |
| $K$ | matrice de rigidité | $\frac{E\,S}{\ell}$ pour une barre, en N/mm |
| $\Pi(\mathbf{u})$ | énergie potentielle totale | minimale à l'équilibre stable |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Second degré (1ère)<br/>forme canonique"] --> N["Formes quadratiques<br/>fonctions de forme"]
    C["Racines complexes (Tle)<br/>polynôme caractéristique"] --> N
    I["Interpolation (BAC+1)<br/>base de Lagrange"] --> N
    V["Plusieurs variables<br/>gradient, Taylor"] --> N
    N --> B["Éléments finis<br/>de barre"]
    N --> P["Éléments finis<br/>de poutre"]
```

Ce cours clôt la suite sur les polynômes. Le cours de première sur le [second degré](polynomes-second-degre.md) donnait la forme canonique : elle démontre ici le critère de Sylvester. Le cours sur les [racines complexes](../fil-3-trigonometrie/polynomes-racines-complexes.md) factorisait des polynômes. Ici, le polynôme caractéristique d'une matrice symétrique $2 \times 2$ a un discriminant $(a - c)^2 + 4b^2 \geq 0$ : ses racines sont toujours réelles.

Le cours sur l'[interpolation](../fil-5-algorithmique/polynomes-interpolation-ajustement.md) a donné la base de Lagrange, devenue ici les fonctions de forme. Le cours sur les [fonctions de plusieurs variables](fonctions-plusieurs-variables.md) donnait le gradient ; la hessienne en est la suite. Ces outils servent directement aux cours de RDM sur les [éléments finis de barre](../../resistance-des-materiaux/fil-6-elements-finis/elements-finis-barres.md) et de [poutre](../../resistance-des-materiaux/fil-6-elements-finis/elements-finis-poutres.md).

# Exemple travaillé

**La tige de suspension étagée vue comme deux ressorts.** On reprend l'exercice 1 du cours sur les [éléments finis de barre](../../resistance-des-materiaux/fil-6-elements-finis/elements-finis-barres.md). Une tige d'acier verticale est fixée au plafond. Elle a un tronçon Ø 20 mm puis un tronçon Ø 16 mm, de 400 mm chacun, et porte $F = 4\,905$ N à son extrémité.

On cherche l'équilibre comme le minimum d'un polynôme de degré 2 en deux variables, et on vérifie qu'il est stable.

**Étape 1, modéliser.** Chaque tronçon est un élément de barre, donc un ressort de raideur $E\,S/\ell$. Le nœud 1 est fixé ; les inconnues sont les déplacements $u_2$ et $u_3$ des nœuds 2 et 3, comptés vers le bas, en mm. Avec $E = 210\,000$ MPa :

$$k_1 = \frac{210\,000 \times \pi \times 10^2}{400} \approx 164\,934 \text{ N/mm} \qquad k_2 = \frac{210\,000 \times \pi \times 8^2}{400} \approx 105\,558 \text{ N/mm}$$

**Étape 2, l'énergie potentielle.** L'énergie de déformation des deux ressorts, moins le travail de la charge, donne un polynôme de degré 2 en $(u_2, u_3)$ :

$$\Pi(u_2, u_3) = \frac{1}{2}\,k_1\,u_2^2 + \frac{1}{2}\,k_2\,(u_3 - u_2)^2 - F\,u_3$$

**Étape 3, le point critique.**

:::: calcul Gradient nul de Π
- [3] On dérive par rapport à $u_2$, $u_3$ étant fixé ; le terme $(u_3 - u_2)^2$ se dérive en $-2\,(u_3 - u_2)$ :

  $$\frac{\partial \Pi}{\partial u_2} = k_1\,u_2 - k_2\,(u_3 - u_2)$$

- [3] On dérive par rapport à $u_3$, $u_2$ étant fixé :

  $$\frac{\partial \Pi}{\partial u_3} = k_2\,(u_3 - u_2) - F$$

- [4] La seconde dérivée partielle nulle donne $k_2\,(u_3 - u_2) = F$ ; on reporte dans la première, qui devient $k_1\,u_2 = F$.
- [4] Application numérique : $u_2 = 4\,905/164\,934$, puis $u_3 = u_2 + 4\,905/105\,558$.
- [1] Le point critique :

  $$u_2 \approx 0{,}0297 \text{ mm} \qquad u_3 \approx 0{,}0762 \text{ mm}$$

::::

**Étape 4, la hessienne est la matrice de rigidité.** Les dérivées secondes sont constantes :

$$H_\Pi = \begin{pmatrix} k_1 + k_2 & -k_2 \\ -k_2 & k_2 \end{pmatrix} = K$$

C'est exactement la matrice assemblée des deux éléments, une fois le nœud 1 bloqué.

**Étape 5, Sylvester.** Les mineurs principaux dominants valent :

$$\Delta_1 = k_1 + k_2 \approx 270\,491 \text{ N/mm} \qquad \Delta_2 = (k_1 + k_2)\,k_2 - k_2^2 = k_1\,k_2 \approx 1{,}741 \times 10^{10} \text{ N}^2/\text{mm}^2$$

Les deux sont strictement positifs : $K$ est définie positive. Le point critique est le minimum de $\Pi$ ; l'équilibre est stable.

**Étape 6, l'énergie au minimum.** Au point critique, $K\,\mathbf{u} = \mathbf{F}$, donc $\frac{1}{2}\,\mathbf{u}^{T} K\,\mathbf{u} = \frac{1}{2}\,\mathbf{F}^{T} \mathbf{u}$ :

$$\Pi_{\min} = -\frac{1}{2}\,F\,u_3 \approx -\frac{1}{2} \times 4\,905 \times 0{,}0762 \approx -186{,}9 \text{ N·mm}$$

**Étape 7, comparer.** Le cours de RDM trouve $u_2 \approx 0{,}0297$ mm et $u_3 \approx 0{,}0762$ mm : mêmes valeurs. La hessienne a pour valeurs propres environ $54\,072$ et $321\,976$ N/mm, toutes deux positives, comme Sylvester l'annonçait.

```python run
import math

E_MOD = 210000.0      # MPa
LOAD = 4905.0         # N, 500 kg at the lower end
LENGTH = 400.0        # mm, each segment
RADIUS_1 = 10.0       # mm, upper segment, diameter 20 mm
RADIUS_2 = 8.0        # mm, lower segment, diameter 16 mm


def fr(value, digits=4):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def sci(value):
    mantissa, exponent = f"{value:.3e}".split("e")
    return f"{mantissa.replace('.', ',')} × 10^{int(exponent)}"


k1 = E_MOD * math.pi * RADIUS_1 ** 2 / LENGTH
k2 = E_MOD * math.pi * RADIUS_2 ** 2 / LENGTH
# critical point: k1 u2 = F, k2 (u3 - u2) = F
u2 = LOAD / k1
u3 = u2 + LOAD / k2
# hessian of the potential energy = stiffness matrix
h11 = k1 + k2
h12 = -k2
h22 = k2
minor_1 = h11
minor_2 = h11 * h22 - h12 ** 2
trace = h11 + h22
root = math.sqrt(trace ** 2 / 4 - minor_2)
energy = 0.5 * k1 * u2 ** 2 + 0.5 * k2 * (u3 - u2) ** 2 - LOAD * u3

print(f"k1 = {fr(k1, 0)} N/mm, k2 = {fr(k2, 0)} N/mm")
print(f"u2 = {fr(u2)} mm, u3 = {fr(u3)} mm")
print(f"Δ1 = {fr(minor_1, 0)} N/mm, Δ2 = {sci(minor_2)} N²/mm²")
print(f"valeurs propres : {fr(trace / 2 - root, 0)} et {fr(trace / 2 + root, 0)} N/mm")
print(f"énergie au minimum : {fr(energy, 1)} N·mm ; -F u3 / 2 = {fr(-0.5 * LOAD * u3, 1)} N·mm")
```

![Exemple travaillé : la tige de suspension étagée vue comme deux ressorts. 1. Tige fixée au plafond (nœud 1), tronçon Ø 20 mm de 400 mm (ressort k₁ ≈ 164 934 N/mm), nœud 2, tronçon Ø 16 mm de 400 mm (ressort k₂ ≈ 105 558 N/mm), nœud 3, charge F = 4 905 N vers le bas ; déplacements u₂ et u₃ comptés vers le bas. 2. Lignes de niveau de l'énergie potentielle Π(u₂, u₃) = −150, −100, −50 et 0 N·mm : ellipses centrées au minimum M ≈ (0,0297 ; 0,0762), où Π ≈ −186,9 N·mm ; le niveau 0 passe par l'origine O ; axes propres de la hessienne en pointillés](img/pfq-ressorts.svg)

**Sur le graphe.**

- **Panneau 1.** Les deux tronçons travaillent en série : la même force $F$ traverse $k_1$ et $k_2$.
- **Ellipses.** Les lignes de niveau de $\Pi$ se referment autour de M : la hessienne est définie positive.
- **Point M.** Le minimum est en $(u_2, u_3) \approx (0{,}0297 \,;\, 0{,}0762)$, avec $\Pi_{\min} \approx -186{,}9$ N·mm.
- **Niveau 0.** L'ellipse violette passe par O : la tige non chargée a une énergie nulle, $\Pi(0, 0) = 0$.
- **Interprétation.** Le grand axe des ellipses suit la plus petite valeur propre, ≈ 54 072 N/mm : c'est la direction où la tige est la plus souple.

# Pièges classiques

> **Piège classique** : recopier le coefficient du terme croisé dans la matrice. Pour $q = 5x^2 + 4xy + 2y^2$, la matrice est $\begin{pmatrix} 5 & 2 \\ 2 & 2 \end{pmatrix}$, pas $\begin{pmatrix} 5 & 4 \\ 4 & 2 \end{pmatrix}$. La seconde a un déterminant $10 - 16 = -6 < 0$ et ferait conclure, à tort, à une selle.

> **Piège n°2** : croire que « définie négative » demande tous les mineurs négatifs. Pour $-x^2 - y^2$, $\Delta_1 = -1$ mais $\Delta_2 = (-1) \times (-1) = 1 > 0$. Une matrice est définie négative quand les mineurs alternent de signe, en commençant par $\Delta_1 < 0$.

> **Piège n°3** : résoudre $K\,\mathbf{u} = \mathbf{F}$ avant d'imposer les appuis. La matrice d'une barre libre a un déterminant nul, car la translation $u_1 = u_2$ ne coûte rien : le système n'a pas de solution unique. On bloque d'abord les nœuds tenus, puis on vérifie que $K$ réduite est définie positive.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire la matrice d'une forme quadratique

**Difficulté : 1/5**

Soit la forme quadratique $q(x, y) = 3x^2 + 2xy + 2y^2$.

1. Écrire sa matrice symétrique $A$, telle que $q(\mathbf{x}) = \mathbf{x}^{T} A\,\mathbf{x}$.
2. Calculer les mineurs principaux dominants $\Delta_1$ et $\Delta_2$, puis conclure avec le critère de Sylvester.
3. Vérifier le résultat sur deux points : calculer $q(1, -1)$ et $q(-1, 2)$.

**Solution**

1. **Matrice.** Les carrés donnent la diagonale, et le terme croisé $2xy$ se partage en deux moitiés égales hors diagonale : $A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$.
2. **Sylvester.** $\Delta_1 = 3 > 0$ et $\Delta_2 = 3 \times 2 - 1 \times 1 = 5 > 0$ : la forme est définie positive.
3. **Vérification.** $q(1, -1) = 3 - 2 + 2 = 3 > 0$ et $q(-1, 2) = 3 - 4 + 8 = 7 > 0$ : les deux valeurs sont bien positives.

::: demonstration

**Données.** $q(x, y) = 3x^2 + 2xy + 2y^2$, forme quadratique de $\mathbb{R}^2$.

**On cherche.** Sa matrice symétrique, ses deux mineurs principaux dominants et le signe de $q$.

**Raisonnement.** Démonstration directe : on identifie les coefficients de $a\,x^2 + 2b\,xy + c\,y^2$, puis on applique le critère de Sylvester.

**Étape 1, identifier les coefficients.**

:::: calcul Matrice de la forme
- [3] On compare $3x^2 + 2xy + 2y^2$ à $a\,x^2 + 2b\,xy + c\,y^2$, terme à terme.
- [4] Les carrés donnent $a = 3$ et $c = 2$ ; le terme croisé donne $2b = 2$, donc $b = 1$.
- [1] La matrice symétrique porte $a$ et $c$ sur la diagonale, $b$ hors diagonale :

  $$A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$$

::::

**Étape 2, les mineurs.** Le premier mineur est le coin en haut à gauche, le second le déterminant :

$$\Delta_1 = 3 \qquad \Delta_2 = 3 \times 2 - 1 \times 1 = 5$$

**Étape 3, conclure.** Les deux mineurs sont strictement positifs : d'après le critère de Sylvester, $A$ est définie positive, donc $q(\mathbf{x}) > 0$ pour tout $\mathbf{x} \neq \mathbf{0}$.

**Étape 4, vérifier sur deux points.** On remplace dans $q$ :

$$q(1, -1) = 3 - 2 + 2 = 3 \qquad q(-1, 2) = 3 - 4 + 8 = 7$$

**Conclusion.** $A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$, $\Delta_1 = 3$ et $\Delta_2 = 5$ : la forme $q$ est définie positive, et les valeurs $q(1, -1) = 3$ et $q(-1, 2) = 7$ le confirment.

:::

```python run
COEF_X2 = 3      # coefficient of x²
COEF_XY = 2      # coefficient of xy
COEF_Y2 = 2      # coefficient of y²


def q(x, y):
    return COEF_X2 * x ** 2 + COEF_XY * x * y + COEF_Y2 * y ** 2


half_cross = COEF_XY / 2
matrix = [[COEF_X2, half_cross], [half_cross, COEF_Y2]]
minor_1 = matrix[0][0]
minor_2 = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
for row in matrix:
    print("A :", "  ".join(f"{value:g}" for value in row))
print(f"Δ1 = {minor_1:g} ; Δ2 = {minor_2:g}")
print("définie positive" if minor_1 > 0 and minor_2 > 0 else "pas définie positive")
for point in [(1, -1), (-1, 2)]:
    print(f"q{point} = {q(*point):g}")
```

![Exercice 1 : lignes de niveau de q(x, y) = 3x² + 2xy + 2y² pour q = 1, 4 et 9 : des ellipses fermées autour de l'origine, car la matrice est définie positive (Δ₁ = 3, Δ₂ = 5) ; points (1 ; −1), où q = 3, et (−1 ; 2), où q = 7](img/pfq-sylvester.svg)

**Sur le graphe.**

- **Ellipses.** Les lignes $q = 1$, $q = 4$ et $q = 9$ sont des ellipses fermées autour de l'origine.
- **Axes inclinés.** Le terme croisé $2xy$ incline les ellipses : leurs axes ne sont pas ceux du repère.
- **Points.** $(1 \,;\, -1)$ tombe entre les niveaux 1 et 4 ($q = 3$), et $(-1 \,;\, 2)$ entre 4 et 9 ($q = 7$).
- **Interprétation.** Une forme définie positive est un bol : ses lignes de niveau se referment toutes autour du minimum $q = 0$.

## Exercice 2 — Nature des points critiques par la hessienne

**Difficulté : 2/5**

On étudie la fonction $f(x, y) = x^3 - 3x + y^2$ sur $\mathbb{R}^2$.

1. Trouver ses points critiques.
2. Calculer la hessienne en chacun d'eux et donner leur nature.
3. Le minimum trouvé est-il un minimum sur tout $\mathbb{R}^2$ ?

**Solution**

1. **Points critiques.** Le gradient vaut $(3x^2 - 3 \,;\, 2y)$. Il s'annule pour $x^2 = 1$ et $y = 0$ : les points $(1, 0)$ et $(-1, 0)$.
2. **Nature.** La hessienne vaut $\begin{pmatrix} 6x & 0 \\ 0 & 2 \end{pmatrix}$.
   - En $(1, 0)$, $\Delta_1 = 6 > 0$ et $\Delta_2 = 12 > 0$ : minimum local, avec $f(1, 0) = -2$.
   - En $(-1, 0)$, $\Delta_2 = -12 < 0$ : col, avec $f(-1, 0) = 2$.
3. **Minimum global ?** Non : $f(x, 0) = x^3 - 3x$ tend vers $-\infty$ quand $x$ tend vers $-\infty$. Par exemple $f(-3, 0) = -18 < -2$.

::: demonstration

**Données.** $f(x, y) = x^3 - 3x + y^2$, fonction polynôme, donc de classe $C^2$ sur $\mathbb{R}^2$.

**On cherche.** Les points où le gradient s'annule, la nature de chacun, et le caractère global du minimum.

**Raisonnement.** Démonstration directe : on annule le gradient, puis on applique le critère de Sylvester à la hessienne en chaque point ; un contre-exemple numérique répond à la dernière question.

**Étape 1, le gradient.**

:::: calcul Dérivées partielles et points critiques
- [3] On dérive par rapport à $x$, $y$ étant une constante : $f_x = 3x^2 - 3$.
- [3] On dérive par rapport à $y$, $x$ étant une constante : $f_y = 2y$.
- [4] $f_x = 0$ équivaut à $x^2 = 1$, donc $x = 1$ ou $x = -1$ ; $f_y = 0$ équivaut à $y = 0$.
- [1] Les points critiques :

  $$(1, 0) \qquad (-1, 0)$$

::::

**Étape 2, la hessienne.** On dérive une seconde fois :

$$f_{xx} = 6x \qquad f_{xy} = 0 \qquad f_{yy} = 2$$

**Étape 3, le point $(1, 0)$.** La hessienne vaut $\mathrm{diag}(6, 2)$. Ses mineurs sont strictement positifs :

$$\Delta_1 = 6 > 0 \qquad \Delta_2 = 6 \times 2 - 0 = 12 > 0$$

Elle est définie positive : $(1, 0)$ est un minimum local strict. On remplace : $f(1, 0) = 1 - 3 + 0 = -2$.

**Étape 4, le point $(-1, 0)$.** La hessienne vaut $\mathrm{diag}(-6, 2)$. Son déterminant est négatif :

$$\Delta_2 = (-6) \times 2 - 0 = -12 < 0$$

Les valeurs propres $-6$ et $2$ sont de signes opposés : $(-1, 0)$ est un col. On remplace : $f(-1, 0) = -1 + 3 + 0 = 2$.

**Étape 5, pas de minimum global.** On évalue $f$ loin à gauche :

$$f(-3, 0) = -27 + 9 + 0 = -18$$

Or $-18 < -2$ : le minimum local n'est pas global.

**Conclusion.** $f$ a un minimum local en $(1, 0)$, où $f = -2$, et un col en $(-1, 0)$, où $f = 2$ ; elle n'a pas de minimum sur $\mathbb{R}^2$.

:::

```python run
def f(x, y):
    return x ** 3 - 3 * x + y ** 2


def hessian(x, y):
    return [[6 * x, 0.0], [0.0, 2.0]]


def leading_minors(h):
    minor_1 = h[0][0]
    minor_2 = h[0][0] * h[1][1] - h[0][1] * h[1][0]
    return minor_1, minor_2


def nature(h):
    minor_1, minor_2 = leading_minors(h)
    if minor_2 < 0:
        return "col"
    if minor_2 > 0 and minor_1 > 0:
        return "minimum local"
    if minor_2 > 0 and minor_1 < 0:
        return "maximum local"
    return "on ne peut pas conclure"


for point in [(1, 0), (-1, 0)]:
    h = hessian(*point)
    minor_1, minor_2 = leading_minors(h)
    print(f"{point} : Δ1 = {minor_1:g}, Δ2 = {minor_2:g}, {nature(h)}, f = {f(*point):g}")
print(f"f(-3, 0) = {f(-3, 0):g}")
```

![Exercice 2 : lignes de niveau de f(x, y) = x³ − 3x + y² pour c = −1,5 ; −1 ; 0 ; 1 ; 2 ; 3 ; 4. Autour de (1 ; 0), des courbes fermées : un minimum local, f = −2. En (−1 ; 0), la ligne de niveau 2 (tirets rouges) se croise : un col, f = 2 ; f descend selon x (flèches bleues) et monte selon y (flèches orange)](img/pfq-ex1.svg)

**Sur le graphe.**

- **Autour de (1 ; 0).** Les lignes $c = -1{,}5$, $-1$, $0$ se referment en ovales : la hessienne $\mathrm{diag}(6, 2)$ est définie positive.
- **En (−1 ; 0).** La ligne de niveau $c = 2$ se croise en X : c'est un col, de hessienne $\mathrm{diag}(-6, 2)$.
- **Flèches.** Au col, $f$ descend selon $x$ ($f_{xx} = -6$) et monte selon $y$ ($f_{yy} = 2$).
- **Interprétation.** À gauche, les lignes ne se referment pas : $f$ descend sans fin vers $-\infty$, il n'y a pas de minimum global.

## Exercice 3 — Réduire une forme quadratique non définie

**Difficulté : 3/5**

Soit $q(x, y) = x^2 + 4xy + y^2$.

1. Écrire sa matrice symétrique $A$ et appliquer le critère de Sylvester.
2. Calculer les valeurs propres et des vecteurs propres unitaires de $A$.
3. Réduire $q$ et donner sa signature. Décrire ses lignes de niveau.

**Solution**

1. **Matrice et Sylvester.** $A = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$, avec $\Delta_1 = 1 > 0$ et $\Delta_2 = 1 - 4 = -3 < 0$. La forme n'est pas définie positive. D'ailleurs $q(1, -1) = -2 < 0$ alors que $q(1, 0) = 1 > 0$.
2. **Éléments propres.** Le polynôme caractéristique $\lambda^2 - 2\lambda - 3$ a pour racines 3 et $-1$. Vecteurs propres unitaires : $\mathbf{u}_1 = (1 \,;\, 1)/\sqrt{2}$ pour 3, $\mathbf{u}_2 = (1 \,;\, -1)/\sqrt{2}$ pour $-1$.
3. **Réduction.** Avec $X = (x + y)/\sqrt{2}$ et $Y = (x - y)/\sqrt{2}$, on obtient $q = 3X^2 - Y^2$. La signature vaut $(1, 1)$ : $q$ est non définie. Ses lignes de niveau sont des hyperboles.

::: demonstration

**Données.** $q(x, y) = x^2 + 4xy + y^2$, de matrice $A = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$.

**On cherche.** Les mineurs, les éléments propres, la forme réduite et la signature de $q$.

**Raisonnement.** Démonstration directe : critère de Sylvester, puis théorème spectral, puis vérification de la forme réduite par développement.

**Étape 1, Sylvester.** On calcule les deux mineurs principaux dominants :

$$\Delta_1 = 1 \qquad \Delta_2 = 1 \times 1 - 2 \times 2 = -3$$

Le second est strictement négatif, donc $A$ n'est pas définie positive. Comme $\Delta_2 = \lambda_1\,\lambda_2 < 0$, les valeurs propres sont de signes opposés.

**Étape 2, éléments propres.**

:::: calcul Valeurs et vecteurs propres de A
- [3] Polynôme caractéristique : $\det(A - \lambda I) = (1 - \lambda)^2 - 4$.
- [4] On développe : $\lambda^2 - 2\lambda + 1 - 4 = \lambda^2 - 2\lambda - 3$, de discriminant $4 + 12 = 16$.
- [3] Racines : $\lambda = \frac{2 \pm 4}{2}$, soit $\lambda_1 = 3$ et $\lambda_2 = -1$.
- [4] Pour $\lambda_1 = 3$, la ligne $-2x + 2y = 0$ donne $(1, 1)$ ; pour $\lambda_2 = -1$, la ligne $2x + 2y = 0$ donne $(1, -1)$. Chacun a pour norme $\sqrt{2}$.
- [1] Vecteurs propres unitaires :

  $$\mathbf{u}_1 = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 \\ 1 \end{pmatrix} \qquad \mathbf{u}_2 = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 \\ -1 \end{pmatrix}$$

::::

**Étape 3, la forme réduite.** On pose $X = (x + y)/\sqrt{2}$ et $Y = (x - y)/\sqrt{2}$, puis on développe $3X^2 - Y^2$ :

$$3X^2 - Y^2 = \frac{3\,(x^2 + 2xy + y^2) - (x^2 - 2xy + y^2)}{2}$$

On regroupe les termes du numérateur :

$$3X^2 - Y^2 = \frac{2x^2 + 8xy + 2y^2}{2} = x^2 + 4xy + y^2$$

**Étape 4, les lignes de niveau.** Le niveau 0 donne $3X^2 = Y^2$, soit $Y = \pm\sqrt{3}\,X$ : deux droites. Pour $c \neq 0$, l'équation $3X^2 - Y^2 = c$ est celle d'une hyperbole.

**Conclusion.** $q(x, y) = 3X^2 - Y^2$, de signature $(1, 1)$ : la forme est non définie, et ses lignes de niveau sont des hyperboles d'axes $\mathbf{u}_1$ et $\mathbf{u}_2$.

:::

```python run
import math

A11, A12, A22 = 1.0, 2.0, 1.0

minor_1 = A11
minor_2 = A11 * A22 - A12 ** 2
trace = A11 + A22
root = math.sqrt(trace ** 2 / 4 - minor_2)
lambda_1 = trace / 2 + root
lambda_2 = trace / 2 - root
print(f"Δ1 = {minor_1:g}, Δ2 = {minor_2:g}")
print(f"valeurs propres : {lambda_1:g} et {lambda_2:g}")
for x, y in [(1, 0), (1, -1), (0.3, 1.7)]:
    q = A11 * x ** 2 + 2 * A12 * x * y + A22 * y ** 2
    big_x = (x + y) / math.sqrt(2)
    big_y = (x - y) / math.sqrt(2)
    reduced = lambda_1 * big_x ** 2 + lambda_2 * big_y ** 2
    print(f"q({x:g} ; {y:g}) = {round(q, 6):g}, forme réduite : {round(reduced, 6):g}".replace(".", ","))
```

![Exercice 3 : q(x, y) = x² + 4xy + y², matrice de valeurs propres 3 et −1. 1. Lignes de niveau q = 1 et 4 (orange) et q = −1 et −4 (bleu) : des hyperboles d'axes portés par u₁ = (1 ; 1)/√2 (valeur propre 3) et u₂ = (1 ; −1)/√2 (valeur propre −1) ; tirets gris : le niveau 0, droites y = (−2 ± √3)x. 2. Dans la base propre, q = 3X² − Y² : sommets en X = ±1/√3 ≈ ±0,58 pour q = 1 et Y = ±1 pour q = −1](img/pfq-ex2.svg)

**Sur le graphe.**

- **Panneau 1.** Les hyperboles orange ($q > 0$) s'ouvrent le long de $\mathbf{u}_1$, les bleues ($q < 0$) le long de $\mathbf{u}_2$.
- **Tirets gris.** Le niveau 0 est fait de deux droites, de pentes $-2 + \sqrt{3} \approx -0{,}27$ et $-2 - \sqrt{3} \approx -3{,}73$.
- **Panneau 2.** Dans la base propre, l'hyperbole $q = 1$ a ses sommets en $X = \pm 1/\sqrt{3} \approx \pm 0{,}58$.
- **Interprétation.** Une énergie de cette forme serait instable : selon $\mathbf{u}_2$, la structure perdrait de l'énergie en se déplaçant.

## Exercice 4 — Les conditions aux nœuds des polynômes d'Hermite

**Difficulté : 3/5**

On considère les polynômes d'Hermite d'un élément de poutre de longueur $\ell$, avec $\xi = x/\ell$ :

$$H_1 = 1 - 3\xi^2 + 2\xi^3 \qquad H_2 = \ell\,(\xi - 2\xi^2 + \xi^3) \qquad H_3 = 3\xi^2 - 2\xi^3 \qquad H_4 = \ell\,(-\xi^2 + \xi^3)$$

1. Vérifier les seize conditions du tableau des valeurs et des pentes aux nœuds.
2. Montrer que $H_1 + H_3 = 1$. Quel mouvement de la poutre cette relation décrit-elle ?
3. Montrer qu'une rotation d'ensemble $v(x) = \theta\,x$ est reproduite exactement.
4. Trouver le maximum de $H_2/\ell$ sur $[0 \,;\, 1]$.

**Solution**

1. **Conditions.** Les valeurs en 0 et en 1 et les pentes $H' = \frac{1}{\ell}\,\frac{dH}{d\xi}$ redonnent le tableau : chaque $H_i$ vaut 1 pour une seule condition et 0 pour les trois autres.
2. **Translation.** $H_1 + H_3 = 1 - 3\xi^2 + 2\xi^3 + 3\xi^2 - 2\xi^3 = 1$. Avec $v_1 = v_2 = c$ et $\theta_1 = \theta_2 = 0$, la poutre se translate en bloc : $v = c$.
3. **Rotation.** Les valeurs nodales sont $v_1 = 0$, $\theta_1 = \theta_2 = \theta$, $v_2 = \theta\,\ell$. La somme vaut $\theta\,\ell\,\xi = \theta\,x$.
4. **Maximum.** $\frac{d}{d\xi}(H_2/\ell) = 1 - 4\xi + 3\xi^2$ s'annule en $\xi = 1/3$ et $\xi = 1$ ; le maximum vaut $4/27 \approx 0{,}148$.

::: demonstration

**Données.** Les quatre polynômes $H_1, \dots, H_4$ de la variable $\xi = x/\ell$, avec $\frac{d\xi}{dx} = \frac{1}{\ell}$.

**On cherche.** Les valeurs et les pentes aux nœuds, deux identités de mouvement rigide et le maximum de $H_2/\ell$.

**Raisonnement.** Démonstration directe : on dérive chaque polynôme, on l'évalue en 0 et en 1, puis on développe les sommes demandées.

**Étape 1, valeurs et pentes aux nœuds.**

:::: calcul Valeurs et dérivées des polynômes d'Hermite
- [3] Dérivée d'une fonction composée : $H' = \frac{dH}{d\xi} \times \frac{d\xi}{dx} = \frac{1}{\ell}\,\frac{dH}{d\xi}$.
- [4] $H_1(0) = 1$ et $H_1(1) = 1 - 3 + 2 = 0$ ; $H_1' = \frac{-6\xi + 6\xi^2}{\ell}$ vaut 0 en $\xi = 0$ et en $\xi = 1$.
- [4] $H_3(0) = 0$ et $H_3(1) = 3 - 2 = 1$ ; $H_3' = \frac{6\xi - 6\xi^2}{\ell}$ vaut 0 aux deux nœuds.
- [4] $H_2(0) = 0$ et $H_2(1) = \ell\,(1 - 2 + 1) = 0$ ; le facteur $\ell$ se simplifie dans $H_2' = 1 - 4\xi + 3\xi^2$, qui vaut 1 en 0 et $1 - 4 + 3 = 0$ en 1.
- [4] $H_4(0) = 0$ et $H_4(1) = \ell\,(-1 + 1) = 0$ ; $H_4' = -2\xi + 3\xi^2$ vaut 0 en 0 et $-2 + 3 = 1$ en 1.
- [1] Chaque polynôme tient une seule condition :

  $$H_1(0) = 1 \qquad H_2'(0) = 1 \qquad H_3(1) = 1 \qquad H_4'(1) = 1$$

::::

**Étape 2, la translation.** On additionne $H_1$ et $H_3$ :

$$H_1 + H_3 = 1 - 3\xi^2 + 2\xi^3 + 3\xi^2 - 2\xi^3 = 1$$

**Étape 3, la rotation.** On remplace les valeurs nodales $v_1 = 0$, $\theta_1 = \theta$, $v_2 = \theta\,\ell$, $\theta_2 = \theta$ :

$$v = \theta\,\ell\,\left[(\xi - 2\xi^2 + \xi^3) + (3\xi^2 - 2\xi^3) + (-\xi^2 + \xi^3)\right]$$

Dans le crochet, les termes en $\xi^2$ et en $\xi^3$ s'annulent : $-2 + 3 - 1 = 0$ et $1 - 2 + 1 = 0$. Il reste :

$$v = \theta\,\ell\,\xi = \theta\,x$$

**Étape 4, le maximum de $H_2/\ell$.** Sa dérivée en $\xi$ est un trinôme du second degré, de racines 1 et $1/3$ :

$$1 - 4\xi + 3\xi^2 = (1 - \xi)(1 - 3\xi)$$

Elle est positive sur $[0 \,;\, 1/3]$ et négative sur $[1/3 \,;\, 1]$. Le maximum est atteint en $\xi = 1/3$ :

$$\frac{H_2}{\ell}\left(\frac{1}{3}\right) = \frac{1}{3} - \frac{2}{9} + \frac{1}{27} = \frac{4}{27} \approx 0{,}148$$

**Conclusion.** Les polynômes d'Hermite vérifient les seize conditions nodales, reproduisent exactement la translation et la rotation d'ensemble, et $H_2/\ell$ atteint son maximum $4/27 \approx 0{,}148$ en $\xi = 1/3$.

:::

```python run
from fractions import Fraction


def hermite(xi):
    """Shape functions divided by ℓ for H2 and H4 (ℓ = 1)."""
    return [1 - 3 * xi ** 2 + 2 * xi ** 3, xi - 2 * xi ** 2 + xi ** 3,
            3 * xi ** 2 - 2 * xi ** 3, -xi ** 2 + xi ** 3]


def slopes(xi):
    """Derivatives with respect to ξ; with ℓ = 1, H' = dH/dξ."""
    return [-6 * xi + 6 * xi ** 2, 1 - 4 * xi + 3 * xi ** 2,
            6 * xi - 6 * xi ** 2, -2 * xi + 3 * xi ** 2]


for xi in (Fraction(0), Fraction(1)):
    values = [str(v) for v in hermite(xi)]
    derivatives = [str(d) for d in slopes(xi)]
    print(f"ξ = {xi} : valeurs {values}, pentes {derivatives}")
third = Fraction(1, 3)
h = hermite(third)
print(f"H1 + H3 en 1/3 : {h[0] + h[2]}")
print(f"rotation en 1/3 : {h[1] + h[2] + h[3]} (attendu ξ = {third})")
print(f"maximum de H2/ℓ : {h[1]} ≈ {round(float(h[1]), 3)}".replace(".", ","))
```

![Exercice 4 : conditions aux nœuds des fonctions d'Hermite. 1. H₁ = 1 − 3ξ² + 2ξ³ (bleu) et H₃ = 3ξ² − 2ξ³ (orange) valent 1 ou 0 aux nœuds, avec une tangente horizontale (traits épais) ; leur somme vaut 1 (tirets gris). 2. H₂/ℓ = ξ − 2ξ² + ξ³ (vert) et H₄/ℓ = −ξ² + ξ³ (violet) sont nulles aux nœuds ; pente 1 en ξ = 0 pour H₂/ℓ et en ξ = 1 pour H₄/ℓ, pente 0 à l'autre nœud ; extrêmes ±4/27 ≈ ±0,148](img/pfq-ex3.svg)

**Sur le graphe.**

- **Panneau 1.** Les traits épais montrent les tangentes horizontales : $H_1'$ et $H_3'$ sont nulles aux deux nœuds.
- **Croisement.** $H_1$ et $H_3$ se croisent en $\xi = 1/2$, où chacune vaut $1 - 3/4 + 2/8 = 0{,}5$.
- **Panneau 2.** $H_2/\ell$ part avec la pente 1 et arrive à plat ; $H_4/\ell$ fait l'inverse, avec des extrêmes $\pm 4/27 \approx \pm 0{,}148$.
- **Interprétation.** Chaque polynôme « allume » un seul degré de liberté : c'est la propriété de Lagrange étendue aux pentes.

## Exercice 5 — Une forme en trois variables avec un couplage

**Difficulté : 4/5**

Trois masses alignées sont reliées par des ressorts. Leur énergie s'écrit, avec un coefficient de couplage $a$ réel sans dimension :

$$q_a(x, y, z) = x^2 + y^2 + z^2 + 2a\,xy + 2a\,yz$$

1. Écrire la matrice symétrique $A_a$ de $q_a$.
2. Calculer ses trois mineurs principaux dominants en fonction de $a$.
3. Pour quelles valeurs de $a$ la forme est-elle définie positive ?
4. Montrer que les valeurs propres de $A_a$ sont $1$ et $1 \pm a\sqrt{2}$. Pour $a = \sqrt{2}/2$, trouver un vecteur non nul $\mathbf{v}$ tel que $q_a(\mathbf{v}) = 0$.

**Solution**

1. **Matrice.** $A_a = \begin{pmatrix} 1 & a & 0 \\ a & 1 & a \\ 0 & a & 1 \end{pmatrix}$ : chaque terme croisé $2a$ se partage en deux moitiés $a$.
2. **Mineurs.** $\Delta_1 = 1$, $\Delta_2 = 1 - a^2$ et, en développant selon la première ligne, $\Delta_3 = 1 - 2a^2$.
3. **Définie positive.** Il faut $1 - a^2 > 0$ et $1 - 2a^2 > 0$. La seconde condition entraîne la première : $q_a$ est définie positive si et seulement si $|a| < \sqrt{2}/2 \approx 0{,}707$.
4. **Valeurs propres.** Le polynôme caractéristique se factorise en $(1 - \lambda)\left[(1 - \lambda)^2 - 2a^2\right]$. Pour $a = \sqrt{2}/2$, la valeur propre $1 - a\sqrt{2}$ est nulle ; le vecteur $\mathbf{v} = (1 \,;\, -\sqrt{2} \,;\, 1)$ vérifie $A_a\,\mathbf{v} = \mathbf{0}$, donc $q_a(\mathbf{v}) = 0$.

::: demonstration

**Données.** $q_a(x, y, z) = x^2 + y^2 + z^2 + 2a\,xy + 2a\,yz$, avec $a$ réel.

**On cherche.** La matrice $A_a$, ses mineurs, la condition sur $a$ pour que $q_a$ soit définie positive, ses valeurs propres, et un vecteur isotrope pour $a = \sqrt{2}/2$.

**Raisonnement.** Démonstration directe : critère de Sylvester sur les trois mineurs, puis factorisation du polynôme caractéristique ; un produit matriciel donne le vecteur cherché.

**Étape 1, la matrice.** Les carrés $x^2$, $y^2$, $z^2$ donnent la diagonale de 1. Le terme $2a\,xy$ place $a$ en positions $(1, 2)$ et $(2, 1)$, le terme $2a\,yz$ en $(2, 3)$ et $(3, 2)$. Il n'y a pas de terme en $xz$ : les coins valent 0.

**Étape 2, les mineurs.**

:::: calcul Mineurs principaux dominants
- [3] Le premier mineur est le coefficient en haut à gauche : $\Delta_1 = 1$.
- [3] Le deuxième est le déterminant du bloc $2 \times 2$ : $\Delta_2 = 1 \times 1 - a \times a = 1 - a^2$.
- [4] On développe $\det A_a$ selon la première ligne ; le troisième terme est nul car le coin vaut 0 :

  $$\Delta_3 = 1 \times (1 - a^2) - a \times (a - 0) + 0 = 1 - 2a^2$$

- [1] Les trois mineurs :

  $$\Delta_1 = 1 \qquad \Delta_2 = 1 - a^2 \qquad \Delta_3 = 1 - 2a^2$$

::::

**Étape 3, la condition sur $a$.** D'après le critère de Sylvester, $q_a$ est définie positive si et seulement si $\Delta_1$, $\Delta_2$ et $\Delta_3$ sont strictement positifs. $\Delta_1 = 1$ l'est toujours. Si $2a^2 < 1$, alors $a^2 < 1$ : la condition sur $\Delta_3$ suffit, et elle s'écrit $2a^2 < 1$, soit :

$$|a| < \frac{\sqrt{2}}{2} \approx 0{,}707$$

**Étape 4, les valeurs propres.**

:::: calcul Polynôme caractéristique
- [3] On développe $\det(A_a - \lambda I)$ selon la première ligne, en posant $\mu = 1 - \lambda$ :

  $$\det(A_a - \lambda I) = \mu\,(\mu^2 - a^2) - a \times a\,\mu = \mu\,(\mu^2 - 2a^2)$$

- [4] Ce produit est nul pour $\mu = 0$ ou $\mu^2 = 2a^2$, c'est-à-dire $\mu = \pm a\sqrt{2}$.
- [1] Les trois valeurs propres :

  $$\lambda = 1 \qquad \lambda = 1 - a\sqrt{2} \qquad \lambda = 1 + a\sqrt{2}$$

::::

Pour $a \geq 0$, la plus petite est $1 - a\sqrt{2}$ : elle est positive exactement quand $a < \sqrt{2}/2$, ce qui confirme l'étape 3.

**Étape 5, le vecteur isotrope.** Pour $a = \sqrt{2}/2$, on calcule $A_a\,\mathbf{v}$ avec $\mathbf{v} = (1 \,;\, -\sqrt{2} \,;\, 1)$. Chaque ligne donne zéro, car $a\sqrt{2} = 1$ :

$$A_a\,\mathbf{v} = \begin{pmatrix} 1 - a\sqrt{2} \\ a - \sqrt{2} + a \\ -a\sqrt{2} + 1 \end{pmatrix} = \mathbf{0}$$

On en déduit $q_a(\mathbf{v}) = \mathbf{v}^{T} A_a\,\mathbf{v} = 0$ avec $\mathbf{v} \neq \mathbf{0}$ : à cette valeur de $a$, la forme n'est plus définie positive.

**Conclusion.** $\Delta_1 = 1$, $\Delta_2 = 1 - a^2$, $\Delta_3 = 1 - 2a^2$ : $q_a$ est définie positive si et seulement si $|a| < \sqrt{2}/2 \approx 0{,}707$. Les valeurs propres valent $1$ et $1 \pm a\sqrt{2}$, et pour $a = \sqrt{2}/2$, $q_a(1, -\sqrt{2}, 1) = 0$.

:::

```python run
import math

COUPLINGS = [0.0, 0.5, math.sqrt(2) / 2, 0.8]
TOLERANCE = 1e-12        # a minor below this counts as zero


def fr(value):
    rounded = round(value, 3) + 0.0      # + 0.0 turns -0.0 into 0.0
    return f"{rounded:.3f}".replace(".", ",")


def matrix(a):
    return [[1.0, a, 0.0], [a, 1.0, a], [0.0, a, 1.0]]


def det2(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


for a in COUPLINGS:
    m = matrix(a)
    minors = (m[0][0], det2(m), det3(m))
    smallest = 1 - abs(a) * math.sqrt(2)
    positive = all(value > TOLERANCE for value in minors)
    verdict = "définie positive" if positive else "pas définie positive"
    print(f"a = {fr(a)} : Δ1 = {fr(minors[0])} ; Δ2 = {fr(minors[1])} ; Δ3 = {fr(minors[2])} ; λ min = {fr(smallest)} ; {verdict}")

a = math.sqrt(2) / 2
v = [1.0, -math.sqrt(2), 1.0]
image = [sum(row[j] * v[j] for j in range(3)) for row in matrix(a)]
value = sum(v[i] * image[i] for i in range(3))
print("A v =", " ; ".join(fr(component) for component in image), "; q(v) =", fr(value))
```

![Exercice 5 : pour la matrice de q_a, mineurs Δ₂ = 1 − a² (bleu) et Δ₃ = 1 − 2a² (orange), et plus petite valeur propre 1 − √2 |a| (violet, tirets), pour a de −1 à 1 ; Δ₃ et la valeur propre s'annulent en a = ±√2/2 ≈ ±0,707 : q_a est définie positive pour |a| < 0,707 (bande verte)](img/pfq-couplage.svg)

**Sur le graphe.**

- **Courbe bleue.** $\Delta_2 = 1 - a^2$ ne s'annule qu'en $a = \pm 1$ : elle ne décide de rien ici.
- **Courbe orange.** $\Delta_3 = 1 - 2a^2$ s'annule plus tôt, en $a = \pm 0{,}707$ : c'est elle qui fixe la limite.
- **Tirets violets.** La plus petite valeur propre $1 - \sqrt{2}\,|a|$ s'annule aux mêmes points que $\Delta_3$.
- **Interprétation.** Un couplage trop fort ($|a| \geq 0{,}707$) crée une direction $\mathbf{v}$ où l'énergie ne croît plus : le système de ressorts perd sa stabilité.

## Exercice 6 — Le bras de potence : rigidité définie positive et flèche

**Difficulté : 4/5**

**Énoncé.** On reprend l'exemple travaillé du cours sur les [éléments finis de poutre](../../resistance-des-materiaux/fil-6-elements-finis/elements-finis-poutres.md). Le bras de la potence d'atelier est une console IPE 180 de $L = 2$ m, encastrée en A en haut du poteau, supposé rigide. Le palan exerce $F = 4\,905$ N vers le bas au bout B.

On donne $I_{Gz} = 1\,317$ cm⁴ et $E = 210\,000$ MPa, donc $E\,I_{Gz} = 2{,}7657 \times 10^{12}$ N·mm². On modélise le bras par un seul élément de poutre, de matrice :

$$K_e = \frac{E\,I_{Gz}}{L^3} \begin{pmatrix} 12 & 6L & -12 & 6L \\ 6L & 4L^2 & -6L & 2L^2 \\ -12 & -6L & 12 & -6L \\ 6L & 2L^2 & -6L & 4L^2 \end{pmatrix}$$

![Exercice 6, la potence d'atelier (schéma, bras à l'échelle) : poteau encastré au sol, bras IPE 180 de L = 2 m encastré en A en haut du poteau, supposé rigide ; le palan exerce F = 4 905 N vers le bas au bout B. Modèle : un seul élément de poutre (carré 1) entre le nœud 1 en A (v₁ = θ₁ = 0) et le nœud 2 en B, inconnues v₂ et θ₂ (sens positifs en violet)](img/pfq-potence.svg)

1. Montrer que $K_e$ n'est pas inversible, en calculant $K_e\,\mathbf{t}$ pour $\mathbf{t} = (1 \,;\, 0 \,;\, 1 \,;\, 0)$.
2. L'encastrement impose $v_1 = \theta_1 = 0$. Écrire la matrice réduite $K_r$ et montrer qu'elle est définie positive par le critère de Sylvester.
3. Résoudre $K_r\,(v_2 \,;\, \theta_2) = (-F \,;\, 0)$ et retrouver la flèche du bout.
4. Calculer l'énergie de déformation $U = \frac{1}{2}\,\mathbf{u}^{T} K_r\,\mathbf{u}$, puis la flèche à mi-longueur par les polynômes d'Hermite.

**Solution**

1. **Matrice singulière.** On note $k = E\,I_{Gz}/L^3 \approx 345{,}7$ N/mm. Chaque ligne de $K_e\,\mathbf{t}$ additionne les colonnes 1 et 3 : $12 - 12 = 0$, $6L - 6L = 0$, et ainsi de suite. Donc $K_e\,\mathbf{t} = \mathbf{0}$ : la translation d'ensemble ne coûte rien, $K_e$ n'est pas inversible.
2. **Sylvester.** On garde les lignes et colonnes 3 et 4 :

   $$K_r = k \begin{pmatrix} 12 & -6L \\ -6L & 4L^2 \end{pmatrix} \qquad \Delta_1 = 12k > 0 \qquad \Delta_2 = 12\,k^2 L^2 > 0$$

   Numériquement, $\Delta_1 \approx 4\,149$ N/mm et $\Delta_2 \approx 5{,}737 \times 10^{12}$ N². $K_r$ est définie positive : l'équilibre existe, il est unique et stable.
3. **Flèche.** La résolution redonne les valeurs de la RDM :

   $$v_2 = -\frac{F\,L^3}{3\,E\,I_{Gz}} \approx -4{,}73 \text{ mm} \qquad \theta_2 = -\frac{F\,L^2}{2\,E\,I_{Gz}} \approx -3{,}55 \times 10^{-3} \text{ rad}$$

4. **Énergie et mi-longueur.** L'énergie vaut environ 11,6 J ; en $\xi = 1/2$, les polynômes d'Hermite donnent la flèche du milieu :

   $$U = \frac{F^2}{6k} \approx 11\,599 \text{ N·mm} \qquad v\left(\frac{L}{2}\right) = \frac{v_2}{2} - \frac{L}{8}\,\theta_2 \approx -1{,}48 \text{ mm}$$


::: demonstration

**Données.** $k = E\,I_{Gz}/L^3 = 2{,}7657 \times 10^{12}/2\,000^3 \approx 345{,}71$ N/mm ; $L = 2\,000$ mm ; $F = 4\,905$ N ; $v_1 = \theta_1 = 0$.

**On cherche.** La singularité de $K_e$, le caractère défini positif de $K_r$, puis $v_2$, $\theta_2$, $U$ et la flèche à mi-longueur.

**Raisonnement.** Démonstration directe : produit matriciel, critère de Sylvester, résolution par substitution, puis évaluation de la forme quadratique et des polynômes d'Hermite.

**Étape 1, la translation d'ensemble.** Le produit $K_e\,\mathbf{t}$ est la somme des colonnes 1 et 3 de $K_e$ :

$$K_e\,\mathbf{t} = k \begin{pmatrix} 12 - 12 \\ 6L - 6L \\ -12 + 12 \\ 6L - 6L \end{pmatrix} = \mathbf{0}$$

Un vecteur non nul a une image nulle, donc $\det K_e = 0$.

**Étape 2, Sylvester sur $K_r$.**

:::: calcul Mineurs de la matrice réduite
- [3] On supprime les lignes et colonnes de $v_1$ et $\theta_1$ ; il reste le bloc du nœud 2, de mineurs $\Delta_1 = 12k$ et $\Delta_2 = \det K_r$.
- [4] Le déterminant se calcule terme à terme, $k$ étant en facteur dans chaque ligne :

  $$\Delta_2 = k^2\,(12 \times 4L^2 - 36L^2) = 12\,k^2 L^2$$

- [4] Application numérique : $12 \times 345{,}71 \approx 4\,149$ et $12 \times 345{,}71^2 \times 2\,000^2 \approx 5{,}737 \times 10^{12}$.
- [1] Les deux mineurs sont strictement positifs :

  $$\Delta_1 \approx 4\,149 \text{ N/mm} > 0 \qquad \Delta_2 \approx 5{,}737 \times 10^{12} \text{ N}^2 > 0$$

::::

**Étape 3, la résolution.**

:::: calcul Flèche et rotation du bout
- [3] La seconde équation, $-6kL\,v_2 + 4kL^2\,\theta_2 = 0$, se divise par $4kL^2$, non nul : $\theta_2 = \frac{3\,v_2}{2L}$.
- [4] On reporte dans la première, $12k\,v_2 - 6kL\,\theta_2 = -F$ : $12k\,v_2 - 9k\,v_2 = 3k\,v_2 = -F$.
- [3] On divise par $3k$, puis on remplace $k$ par $E\,I_{Gz}/L^3$ :

  $$v_2 = -\frac{F}{3k} = -\frac{F\,L^3}{3\,E\,I_{Gz}}$$

- [4] Application numérique : $v_2 \approx -4\,905/(3 \times 345{,}71)$ ; puis $\theta_2 = 3\,v_2/(2 \times 2\,000)$.
- [1] Résultat :

  $$v_2 \approx -4{,}73 \text{ mm} \qquad \theta_2 \approx -3{,}55 \times 10^{-3} \text{ rad}$$

::::

**Étape 4, l'énergie de déformation.** On pose $w = L\,\theta_2 = -\frac{F}{2k}$, et $v_2 = -\frac{F}{3k}$. La forme quadratique s'écrit :

$$U = \frac{k}{2}\left(12\,v_2^2 - 12\,v_2\,w + 4\,w^2\right)$$

On remplace $v_2$ et $w$ ; la parenthèse vaut $\left(\frac{4}{3} - 2 + 1\right) \frac{F^2}{k^2} = \frac{F^2}{3\,k^2}$, donc :

$$U = \frac{F^2}{6k} \approx \frac{4\,905^2}{6 \times 345{,}71} \approx 11\,599 \text{ N·mm}$$

C'est bien $\frac{1}{2}\,F\,|v_2| \approx \frac{1}{2} \times 4\,905 \times 4{,}729$ : le théorème de Clapeyron.

**Étape 5, la flèche à mi-longueur.** En $\xi = 1/2$, $H_3 = \frac{3}{4} - \frac{2}{8} = \frac{1}{2}$ et $H_4 = L\left(-\frac{1}{4} + \frac{1}{8}\right) = -\frac{L}{8}$. On remplace :

$$v\left(\frac{L}{2}\right) \approx \frac{1}{2} \times (-4{,}729) - \frac{2\,000}{8} \times (-3{,}547 \times 10^{-3}) \approx -1{,}48 \text{ mm}$$

**Conclusion.** $K_e$ est singulière, mais $K_r$ est définie positive ($\Delta_1 \approx 4\,149$ N/mm, $\Delta_2 \approx 5{,}737 \times 10^{12}$ N²). La flèche du bout vaut $v_2 \approx -4{,}73$ mm, l'énergie $U \approx 11\,599$ N·mm et la flèche à mi-longueur $\approx -1{,}48$ mm.

:::

```python run
E_MOD = 210000.0         # MPa
INERTIA = 1317e4         # mm⁴, IPE 180
LENGTH = 2000.0          # mm, arm
LOAD = 4905.0            # N, hoist at the tip


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def sci(value):
    mantissa, exponent = f"{value:.3e}".split("e")
    return f"{mantissa.replace('.', ',')} × 10^{int(exponent)}"


stiffness = E_MOD * INERTIA / LENGTH ** 3
element = [[12, 6 * LENGTH, -12, 6 * LENGTH],
           [6 * LENGTH, 4 * LENGTH ** 2, -6 * LENGTH, 2 * LENGTH ** 2],
           [-12, -6 * LENGTH, 12, -6 * LENGTH],
           [6 * LENGTH, 2 * LENGTH ** 2, -6 * LENGTH, 4 * LENGTH ** 2]]
rigid_shift = [1, 0, 1, 0]
image = [stiffness * sum(row[j] * rigid_shift[j] for j in range(4)) for row in element]
print("K_e t =", " ; ".join(fr(value, 0) for value in image))
# reduced matrix: node 2 block (v2, theta2)
k11 = 12 * stiffness
k12 = -6 * stiffness * LENGTH
k22 = 4 * stiffness * LENGTH ** 2
minor_1 = k11
minor_2 = k11 * k22 - k12 ** 2
print(f"k = {fr(stiffness)} N/mm ; Δ1 = {fr(minor_1, 0)} N/mm ; Δ2 = {sci(minor_2)} N²")
# Cramer's rule, right-hand side (-F ; 0)
v2 = -LOAD * k22 / minor_2
theta2 = LOAD * k12 / minor_2
print(f"v2 = {fr(v2)} mm ; θ2 = {fr(theta2 * 1000)} × 10^-3 rad")
energy = 0.5 * (k11 * v2 ** 2 + 2 * k12 * v2 * theta2 + k22 * theta2 ** 2)
print(f"U = ½ uᵀ K u = {fr(energy, 0)} N·mm ; ½ F |v2| = {fr(0.5 * LOAD * abs(v2), 0)} N·mm")
mid = 0.5 * v2 - LENGTH / 8 * theta2
print(f"flèche à mi-longueur : {fr(mid)} mm")
```

![Exercice 6, résultats exacts. 1. Lignes de niveau de l'énergie potentielle Π = ½ uᵀKu + F v₂ du bras, en fonction de v₂ et de w = L θ₂ (en mm) : ellipses centrées au minimum M ≈ (−4,73 ; −7,09), où Π ≈ −11 599 N·mm ; le niveau 0 passe par l'origine O. 2. Déformée v(x) = H₃ v₂ + H₄ θ₂ du bras : ≈ −1,48 mm à mi-longueur, ≈ −4,73 mm au bout B](img/pfq-ex4.svg)

**Sur le graphe.**

- **Panneau 1.** Les lignes de niveau de $\Pi$ sont des ellipses fermées autour de M : la hessienne $K_r$ est définie positive.
- **Point M.** Le minimum est en $v_2 \approx -4{,}73$ mm et $L\,\theta_2 \approx -7{,}09$ mm, avec $\Pi_{\min} = -U \approx -11\,599$ N·mm.
- **Ellipses allongées.** En variables $(v_2, w)$, les valeurs propres de $\begin{pmatrix} 12 & -6 \\ -6 & 4 \end{pmatrix}$ valent $8 \pm \sqrt{52}$, soit environ $15{,}2$ et $0{,}79$.
- **Panneau 2.** La déformée cubique d'Hermite passe par $\approx -1{,}48$ mm au milieu et $\approx -4{,}73$ mm au bout, les valeurs de la RDM.
- **Interprétation.** Le critère de Sylvester garantit l'unicité avant tout calcul ; la flèche de ≈ 4,73 mm est ensuite le minimum d'un polynôme de degré 2.

**Décision : le modèle à un élément est exact pour cette console chargée au bout, car la déformée de RDM est un polynôme de degré 3, que les polynômes d'Hermite contiennent. On peut s'y fier pour vérifier la flèche admissible du bras.**

## Exercice 7 — Le mât de levage flambe-t-il ? (exercice pivot : stabilité par la hessienne)

**Difficulté : 5/5**

**Énoncé.** Un mât de levage vertical est modélisé par deux tronçons rigides OB et BC de longueur $L = 500$ mm. Il est articulé au sol en O et au milieu en B. Chaque articulation est tenue par un ressort de torsion de raideur $k = 2 \times 10^{7}$ N·mm/rad. Une charge verticale $P = 10\,000$ N appuie en haut, en C.

On repère une position voisine de la position droite par les angles $\theta_1$ et $\theta_2$ des tronçons avec la verticale. L'énergie potentielle vaut :

$$\Pi(\theta_1, \theta_2) = \frac{1}{2}\,k\,\theta_1^2 + \frac{1}{2}\,k\,(\theta_2 - \theta_1)^2 - P\,L\,(2 - \cos\theta_1 - \cos\theta_2)$$

![Exercice 7, le mât de levage (schéma) : deux tronçons rigides de L = 500 mm, articulés en O au sol et en B, avec un ressort de torsion de raideur k à chaque articulation ; la charge P verticale s'applique en haut C. À gauche, la position droite ; à droite, une position voisine repérée par les angles θ₁ et θ₂ comptés depuis la verticale ; le haut descend de L(1 − cos θ₁) + L(1 − cos θ₂)](img/pfq-mat.svg)

**Rappel.** Le [développement de Taylor](formule-taylor.md) de $\cos$ en 0 à l'ordre 2 donne $\cos\theta = 1 - \frac{\theta^2}{2} + o(\theta^2)$. Les [valeurs propres](../fil-2-geometrie-vecteurs/algebre-lineaire.md) d'une matrice $M$ sont les racines de $\det(M - \lambda I) = 0$. Le cours de RDM sur le [flambement](../../resistance-des-materiaux/fil-4-stabilite-energie/flambement.md) traite la poutre continue.

1. Montrer qu'au voisinage de la position droite, $\Pi$ s'approche par la forme quadratique $\frac{1}{2}\,\boldsymbol{\theta}^{T} H\,\boldsymbol{\theta}$, avec $H = K - P\,L\,I$ et $K = k \begin{pmatrix} 2 & -1 \\ -1 & 1 \end{pmatrix}$.
2. Pour $P = 10\,000$ N, calculer les mineurs de $H$. La position droite est-elle stable ?
3. Trouver la charge critique $P_{cr}$ pour laquelle $\det H = 0$, et la forme du mode de flambement.
4. Le cahier des charges demande un coefficient de sécurité de 2 au flambement. Est-il respecté ? Sinon, quelle raideur $k$ faut-il ?

**Solution**

1. **Forme quadratique.** Avec $1 - \cos\theta \approx \frac{\theta^2}{2}$, le terme de la charge devient $-\frac{1}{2}\,P\,L\,(\theta_1^2 + \theta_2^2)$. Les ressorts donnent $\frac{1}{2}\,\boldsymbol{\theta}^{T} K\,\boldsymbol{\theta}$ : au total, $\Pi \approx \frac{1}{2}\,\boldsymbol{\theta}^{T} (K - P\,L\,I)\,\boldsymbol{\theta}$. $H$ est la hessienne de $\Pi$ en $(0, 0)$.
2. **Stabilité.** $P\,L = 5 \times 10^{6}$ N·mm, $\Delta_1 = 2k - P\,L = 3{,}5 \times 10^{7}$ et $\Delta_2 = (2k - P\,L)(k - P\,L) - k^2 = 1{,}25 \times 10^{14}$. Les deux sont positifs : $H$ est définie positive, la position droite est un minimum, donc stable.
3. **Charge critique.** $\det H = 0$ donne $(P\,L)^2 - 3k\,P\,L + k^2 = 0$, de plus petite racine $P\,L = \frac{3 - \sqrt{5}}{2}\,k$, soit $P_{cr} \approx 15\,279$ N. Le mode vérifie $\theta_2 \approx 1{,}618\,\theta_1$ : le haut s'incline plus que le bas.
4. **Sécurité.** $P_{cr}/P \approx 1{,}53 < 2$ : la marge est insuffisante. Il faut $k \geq \frac{2\,P\,L}{0{,}382} \approx 2{,}62 \times 10^{7}$ N·mm/rad.

::: demonstration

**Données.** $L = 500$ mm ; $k = 2 \times 10^{7}$ N·mm/rad ; $P = 10\,000$ N ; énergie $\Pi(\theta_1, \theta_2)$ de l'énoncé.

**On cherche.** La hessienne $H$ de $\Pi$ en $(0, 0)$, son signe pour $P = 10\,000$ N, la charge critique, le mode, et la raideur qui donne un coefficient de sécurité de 2.

**Raisonnement.** Démonstration directe : développement de Taylor à l'ordre 2, critère de Sylvester sur la hessienne, puis résolution d'une équation du second degré et d'un système linéaire.

**Étape 1, l'approximation quadratique.**

:::: calcul Taylor à l'ordre 2
- [3] Le [développement de Taylor](formule-taylor.md) en 0 donne, pour chaque angle :

  $$2 - \cos\theta_1 - \cos\theta_2 = \frac{\theta_1^2 + \theta_2^2}{2} + o(\lVert \boldsymbol{\theta} \rVert^2)$$

- [4] On développe les ressorts : $\theta_1^2 + (\theta_2 - \theta_1)^2 = 2\theta_1^2 - 2\theta_1\theta_2 + \theta_2^2$, de matrice $\begin{pmatrix} 2 & -1 \\ -1 & 1 \end{pmatrix}$.
- [1] On regroupe les deux parties en une seule forme quadratique :

  $$\Pi \approx \frac{1}{2}\,\boldsymbol{\theta}^{T} \begin{pmatrix} 2k - P\,L & -k \\ -k & k - P\,L \end{pmatrix} \boldsymbol{\theta}$$

::::

Le gradient de $\Pi$ est nul en $(0, 0)$ : la position droite est un point critique, et la matrice ci-dessus est sa hessienne $H$.

**Étape 2, Sylvester pour $P = 10\,000$ N.**

:::: calcul Mineurs de H
- [4] Application numérique : $P\,L = 10\,000 \times 500 = 5 \times 10^{6}$ N·mm, et $2k = 4 \times 10^{7}$ N·mm.
- [3] Premier mineur : $\Delta_1 = 4 \times 10^{7} - 5 \times 10^{6} = 3{,}5 \times 10^{7}$.
- [3] Second mineur, en développant le déterminant :

  $$\Delta_2 = (3{,}5 \times 10^{7}) \times (1{,}5 \times 10^{7}) - (2 \times 10^{7})^2 = 1{,}25 \times 10^{14}$$

- [1] Les deux mineurs sont strictement positifs : $H$ est définie positive.

::::

La position droite est un minimum local strict de $\Pi$ : l'équilibre est stable.

**Étape 3, la charge critique.**

:::: calcul Annulation du déterminant
- [3] On pose $p = P\,L/k$, sans dimension. On développe $\det H$ et on divise par $k^2$ :

  $$\frac{\det H}{k^2} = (2 - p)(1 - p) - 1 = p^2 - 3p + 1$$

- [4] Le discriminant vaut $9 - 4 = 5$ ; la plus petite racine est :

  $$p_{cr} = \frac{3 - \sqrt{5}}{2} \approx 0{,}382$$

- [4] On revient à $P$ : $P_{cr} = p_{cr}\,k/L$.
- [1] Application numérique :

  $$P_{cr} \approx \frac{0{,}381\,966 \times 2 \times 10^{7}}{500} \approx 15\,279 \text{ N}$$

::::

Le nombre $p_{cr}\,k$ est la plus petite [valeur propre](../fil-2-geometrie-vecteurs/algebre-lineaire.md) de $K$ : la plus petite valeur propre de $H$ vaut $p_{cr}\,k - P\,L$, et elle s'annule en $P_{cr}$.

**Étape 4, le mode de flambement.** Pour $p = p_{cr}$, la première ligne de $H\,\boldsymbol{\theta} = \mathbf{0}$ s'écrit $(2 - p_{cr})\,\theta_1 - \theta_2 = 0$. Le mode vérifie donc :

$$\theta_2 = (2 - p_{cr})\,\theta_1 = \frac{1 + \sqrt{5}}{2}\,\theta_1 \approx 1{,}618\,\theta_1$$

**Étape 5, le coefficient de sécurité.** Le rapport vaut $P_{cr}/P \approx 1{,}528$, inférieur à 2. Pour obtenir $P_{cr} \geq 2P$, il faut $p_{cr}\,k \geq 2\,P\,L$, d'où la raideur minimale :

$$k_{\min} = \frac{2\,P\,L}{p_{cr}} \approx \frac{2 \times 5 \times 10^{6}}{0{,}381\,966} \approx 2{,}62 \times 10^{7} \text{ N·mm/rad}$$

**Conclusion.** Pour $P = 10\,000$ N, $H$ est définie positive ($\Delta_1 = 3{,}5 \times 10^{7}$, $\Delta_2 = 1{,}25 \times 10^{14}$) : le mât est stable. La charge critique vaut $P_{cr} \approx 15\,279$ N, avec le mode $\theta_2 \approx 1{,}618\,\theta_1$. Le coefficient de sécurité n'est que de 1,53 ; il faut $k \geq 2{,}62 \times 10^{7}$ N·mm/rad.

:::

```python run
import math

LENGTH = 500.0           # mm, each rigid segment
STIFFNESS = 2e7          # N·mm/rad, torsion spring at O and at B
LOAD = 10000.0           # N, vertical load at the top
SAFETY_TARGET = 2.0      # required buckling safety factor


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def sci(value):
    mantissa, exponent = f"{value:.3e}".split("e")
    return f"{mantissa.replace('.', ',')} × 10^{int(exponent)}"


def hessian(load, stiffness):
    lever = load * LENGTH
    return [[2 * stiffness - lever, -stiffness], [-stiffness, stiffness - lever]]


h = hessian(LOAD, STIFFNESS)
minor_1 = h[0][0]
minor_2 = h[0][0] * h[1][1] - h[0][1] * h[1][0]
verdict = "stable" if minor_1 > 0 and minor_2 > 0 else "instable"
print(f"Δ1 = {sci(minor_1)} ; Δ2 = {sci(minor_2)} : {verdict}")

critical_ratio = (3 - math.sqrt(5)) / 2          # smallest root of p² − 3p + 1
critical_load = critical_ratio * STIFFNESS / LENGTH
mode_ratio = 2 - critical_ratio
print(f"p_cr = {fr(critical_ratio, 6)} ; P_cr = {fr(critical_load)} N ; θ2/θ1 = {fr(mode_ratio, 3)}")

h_cr = hessian(critical_load, STIFFNESS)
determinant = h_cr[0][0] * h_cr[1][1] - h_cr[0][1] * h_cr[1][0]
print(f"det H(P_cr) / k² = {fr(abs(determinant) / STIFFNESS ** 2, 6)}")

safety = critical_load / LOAD
needed_stiffness = SAFETY_TARGET * LOAD * LENGTH / critical_ratio
print(f"coefficient de sécurité = {fr(safety, 3)}")
print(f"raideur minimale pour {SAFETY_TARGET:g} : {sci(needed_stiffness)} N·mm/rad")
print(f"charge maximale avec k actuel : {fr(critical_load / SAFETY_TARGET)} N")
```

![Exercice 7 : en fonction de la charge P (kN), avec k = 2 × 10⁷ N·mm/rad et L = 500 mm : Δ₂/k² = (P/40)² − 3 P/40 + 1 (bleu) et plus petite valeur propre de la hessienne divisée par k, 0,382 − P/40 (violet, tirets) ; les deux s'annulent en P ≈ 15,28 kN ; à P = 10 kN, Δ₂/k² = 0,3125 et λ min/k ≈ 0,132 (équilibre stable)](img/pfq-mat-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** $\Delta_2/k^2$ décroît avec la charge ; elle vaut 0,3125 pour $P = 10$ kN.
- **Tirets violets.** La plus petite valeur propre de $H$, divisée par $k$, vaut environ 0,132 à 10 kN.
- **Point rouge.** Les deux courbes s'annulent ensemble à la charge critique, $P_{cr} \approx 15{,}28$ kN.
- **Interprétation.** Dans la bande verte, la hessienne est définie positive et le mât reste droit. Au-delà, une direction d'énergie décroissante existe : le mât flambe.

**Décision : le mât est stable sous 10 000 N, mais son coefficient de sécurité au flambement n'est que de 1,53. Il faut des articulations d'au moins 2,62 × 10⁷ N·mm/rad (26,2 kN·m/rad), ou limiter la charge à 7 639 N avec les ressorts actuels.**

# Ce qu'il faut retenir

- La dimension des polynômes de deux variables de degré total au plus $k$ :
  - $\boldsymbol{\dim \mathbb{R}_k[x, y] = \dfrac{(k + 1)(k + 2)}{2}}$
- La formule de Taylor à l'ordre 2 fait apparaître la hessienne :
  - $\boldsymbol{f(\mathbf{a} + \mathbf{h}) = f(\mathbf{a}) + \nabla f(\mathbf{a}) \cdot \mathbf{h} + \tfrac{1}{2}\,\mathbf{h}^{T} H_f(\mathbf{a})\,\mathbf{h} + o(\lVert \mathbf{h} \rVert^2)}$
- Une forme quadratique et sa matrice symétrique :
  - $\boldsymbol{a\,x^2 + 2b\,xy + c\,y^2 = \mathbf{x}^{T} \begin{pmatrix} a & b \\ b & c \end{pmatrix} \mathbf{x}}$
- Critère de Sylvester : définie positive si et seulement si tous les mineurs principaux dominants sont strictement positifs.
  - $\boldsymbol{\Delta_1 > 0, \ \Delta_2 > 0, \ \dots, \ \Delta_n > 0}$
- Théorème spectral : une matrice symétrique réelle se diagonalise en base orthonormée.
  - $\boldsymbol{A = P\,D\,P^{T}}$
  - $\boldsymbol{q = \lambda_1\,X_1^2 + \dots + \lambda_n\,X_n^2}$
- En un point critique, la hessienne définie positive donne un minimum, définie négative un maximum, non définie un col.
- Les fonctions de forme valent 1 à leur nœud et 0 aux autres, et leur somme vaut 1.
  - $\boldsymbol{N_1 = 1 - \xi, \quad N_2 = \xi}$
  - $\boldsymbol{H_1 = 1 - 3\xi^2 + 2\xi^3, \quad H_3 = 3\xi^2 - 2\xi^3}$
- L'énergie de déformation est une forme quadratique des déplacements nodaux :
  - $\boldsymbol{U = \tfrac{1}{2}\,\mathbf{u}^{T} K\,\mathbf{u}}$
  - $\boldsymbol{K_{\text{barre}} = \dfrac{E\,S}{\ell} \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}}$
- Image mentale : le bol aux lignes de niveau elliptiques, et la selle aux lignes de niveau qui se croisent.
- En GMP : stabilité d'un équilibre, unicité d'un calcul par éléments finis, flèche d'une potence.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Compter les coefficients d'un polynôme | $\dim \mathbb{R}_k[x, y] = (k + 1)(k + 2)/2$ | Les formules |
| Approcher une fonction près d'un point | Taylor ordre 2, hessienne | Les formules |
| Écrire la matrice d'une forme quadratique | moitié du terme croisé hors diagonale | Piège classique |
| Savoir si une forme est définie positive | mineurs $\Delta_1, \dots, \Delta_n > 0$ (Sylvester) | Exercices 1, 3, 5 et 6 |
| Réduire une forme quadratique | valeurs et vecteurs propres, $A = P\,D\,P^{T}$ | Exercices 3 et 5 |
| Trouver la nature d'un point critique | signe de la hessienne | Exercice 2 |
| Interpoler un déplacement dans un élément | Lagrange (valeurs), Hermite (valeurs et pentes) | Exercice 4 |
| Obtenir une matrice de rigidité | $K = \int B^{T} E\,S\,B\,dx$ | Les formules |
| Vérifier qu'un calcul EF a une solution unique | $K$ réduite définie positive | Exercice 6 |
| Savoir si un équilibre est stable (flambement) | hessienne de l'énergie définie positive, charge critique quand $\det H = 0$ | Exercice 7 |

# Ressources et liens

- [YouTube — formes quadratiques, réduction et signature](https://www.youtube.com/results?search_query=forme+quadratique+r%C3%A9duction+signature+cours)
- [YouTube — critère de Sylvester, matrice définie positive](https://www.youtube.com/results?search_query=crit%C3%A8re+de+Sylvester+matrice+d%C3%A9finie+positive)
- [YouTube — matrice hessienne, extremum et point col](https://www.youtube.com/results?search_query=matrice+hessienne+extremum+point+col)
- [YouTube — fonctions de forme d'Hermite, élément fini de poutre](https://www.youtube.com/results?search_query=fonctions+de+forme+Hermite+%C3%A9l%C3%A9ment+fini+poutre)
- [Bibm@th — forme quadratique](https://www.bibmath.net/dico/index.php?action=affiche&quoi=.%2Ff%2Ffq.html)
- [Bibm@th — exercices corrigés sur les formes quadratiques](https://www.bibmath.net/ressources/index.php?action=affiche&quoi=bde%2Falgebrebilineairegeo%2Ffq&type=fexo)
- [Bibm@th — exercices corrigés sur les extrema des fonctions de plusieurs variables](https://www.bibmath.net/ressources/index.php?action=affiche&quoi=bde%2Fanalyse%2Fcalculdiff%2Fextrema&type=fexo)
- [Cnam — unité MEC101 « Introduction aux éléments finis »](https://www.cnam.fr/formation/sciences/introduction-aux-elements-finis)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
