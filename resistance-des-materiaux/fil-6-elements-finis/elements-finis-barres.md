---
id: Timmy-RDM-ELF-EFIN-001
titre: Éléments finis de barre : matrice de rigidité, assemblage et treillis
niveau: expert
classe: BAC+4
tags: [master, BC05, éléments finis, élément de barre, matrice de rigidité, assemblage, conditions aux limites, treillis, potence]
metiers: [Conception mécanique et calcul]
ordre: 2
resume: Un logiciel de calcul découpe une structure en petits morceaux et cherche le déplacement de leurs extrémités. Ce cours montre cette méthode sur le cas le plus simple, la barre, qui se comporte comme un ressort. On assemble les barres, on bloque les appuis, on résout, puis on retrouve les efforts. Les exercices vont du tirant seul au bras de potence en treillis, puis à un nœud chauffé par un four.
---

> **Fil rouge 6 (élasticité et éléments finis)** · **Vient de** : [treillis plans](../fil-4-stabilite-energie/treillis-plans.md), [énergie, Castigliano et Ménabréa](../fil-4-stabilite-energie/energie-castigliano-menabrea.md), [traction et compression](../fil-1-bases/traction-compression.md) · outils mathématiques : [algèbre linéaire](../../mathematiques/fil-2-geometrie-vecteurs/algebre-lineaire.md) (systèmes linéaires), [matrices et rotations](../../mathematiques/fil-2-geometrie-vecteurs/matrices-rotations.md) (changement de repère) · **Sert à** : [éléments finis de poutre](elements-finis-poutres.md), [éléments finis plans](elements-finis-plans.md), calcul des structures en bureau d'études

> **Programme officiel** · Master Mécanique, fiche nationale RNCP38682 (France compétences) · bloc RNCP38682BC05 « Résoudre des problèmes complexes en mobilisant les concepts fondamentaux de mécanique » (compétence « Dimensionner ou modéliser tout ou partie de systèmes mécaniques et énergétiques en mettant en place les méthodes analytiques ou numériques adaptées » : méthode des éléments finis, élément de barre, matrice de rigidité, assemblage, conditions aux limites, résolution d'un système linéaire)

**À la fin de ce cours, vous saurez :**

- écrire la matrice de rigidité d'une barre et assembler celles d'une structure (exercices 1 et 2) ;
- bloquer les appuis, résoudre et retrouver les efforts et les réactions (exercices 3 à 5) ;
- calculer un treillis complet et contrôler le résultat par un autre moyen (exercice 6) ;
- ajouter une dilatation et juger le risque de flambement (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Les inconnues sont les déplacements des nœuds

Au cours sur les [treillis plans](../fil-4-stabilite-energie/treillis-plans.md), vous avez calculé le bras de la potence en treillis nœud par nœud : les inconnues étaient les **efforts** dans les barres. Cette méthode ne suffit plus dès que le treillis est hyperstatique, et elle ne donne pas les déplacements.

La **méthode des éléments finis** (MEF) prend l'autre chemin. Elle découpe la structure en **éléments** simples, reliés en des points appelés **nœuds**, et prend pour inconnues les **déplacements des nœuds**. Une fois les déplacements connus, chaque élément donne son effort.

Dans le plan, un nœud a deux **degrés de liberté** (ddl) : son déplacement $u$ selon $\vec{x}$ et $v$ selon $\vec{y}$.

::: facile
On coupe la structure en éléments.
Les éléments se touchent en des nœuds.
Les inconnues sont les déplacements des nœuds.
Dans le plan, un nœud a 2 inconnues : u et v.
On trouve les déplacements, puis les efforts.
:::

## Une barre est un ressort

Le cours de [traction et compression](../fil-1-bases/traction-compression.md) donne l'allongement d'une barre : $\Delta L = N\,\ell/(E\,S)$. Retourné, il dit que l'effort est proportionnel à l'allongement, avec la **raideur** $k = E\,S/\ell$, comme un ressort.

Un élément fini de barre est donc un ressort qui ne travaille que dans son axe. Sa **matrice de rigidité** élémentaire relie les efforts de ses deux nœuds à leurs déplacements.

Les hypothèses sont celles des treillis, plus deux autres :

- nœuds articulés, charges aux nœuds, poids propre négligé ;
- **petits déplacements** ;
- matériau **élastique linéaire**.

::: facile
Une barre tirée s'allonge.
L'effort est proportionnel à l'allongement.
La raideur vaut E S / ℓ.
Une barre de treillis est donc un ressort.
Les déplacements restent petits.
L'acier reste élastique.
:::

## Assembler, c'est écrire l'équilibre de chaque nœud

Chaque nœud reçoit les efforts des barres qui y arrivent et la charge extérieure. On écrit son équilibre, comme dans la méthode des nœuds, mais avec les efforts exprimés par les déplacements.

Toutes les équations ensemble forment un système linéaire, $[K]\{U\} = \{F\}$ : $[K]$ est la **matrice de rigidité** de la structure, obtenue en additionnant celles des éléments, c'est l'**assemblage**. On bloque les nœuds des appuis, on résout, puis on revient aux efforts.

En bureau d'études, cette méthode s'appelle aussi la **méthode des rigidités** ou la méthode des déplacements.

```mermaid
flowchart TB
    A["Structure<br/>et charges"] --> B["Discrétiser :<br/>nœuds, éléments"]
    B --> C["Rigidité locale<br/>de chaque barre"]
    C --> D["Passage au<br/>repère global"]
    D --> E["Assemblage<br/>de [K]"]
    E --> F["Conditions<br/>aux limites"]
    F --> G["Résoudre<br/>[K]{U} = {F}"]
    G --> H["Efforts N<br/>et réactions"]
    H --> I["Comparer<br/>à la RDM"]
```

> **À retenir** : la méthode des éléments finis cherche les **déplacements des nœuds**. Chaque barre est un ressort de raideur $E S/\ell$. L'équilibre de tous les nœuds s'écrit $[K]\{U\} = \{F\}$, avec $[K]$ assemblée à partir des matrices des barres.

::: facile
Chaque nœud doit être en équilibre.
On écrit cet équilibre avec les déplacements.
On obtient un grand système : [K]{U} = {F}.
On bloque les appuis.
L'ordinateur résout le système.
On en déduit l'effort dans chaque barre.
:::

# Les formules

## Rigidité d'une barre dans son repère local

On note $i$ et $j$ les deux nœuds de la barre, et $x'$ l'axe local de $i$ vers $j$. $\ell$ est la longueur, $S$ la section et $E$ le module d'Young. Les déplacements nodaux $u'_i$, $u'_j$ et les efforts nodaux $f'_i$, $f'_j$ sont comptés positifs selon $x'$. Ils sont reliés par :

$$\begin{Bmatrix} f'_i \\ f'_j \end{Bmatrix} = \frac{E\,S}{\ell} \begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix} \begin{Bmatrix} u'_i \\ u'_j \end{Bmatrix}$$

![Élément fini de barre dans son repère local : 1. la barre de longueur ℓ, de section S et de module E, entre ses nœuds i et j, l'axe x' de i vers j ; déplacements nodaux u'i et u'j (violet) et efforts nodaux f'i et f'j (orange) dessinés dans le sens positif de x', valeurs signées ; la barre agit comme un ressort de raideur k = E S / ℓ. 2. Les fonctions de forme linéaires Ni = 1 − x'/ℓ et Nj = x'/ℓ, de 0 à ℓ : chacune vaut 1 à son nœud et 0 à l'autre](img/efb-element.svg)

::: demonstration La matrice de rigidité locale d'une barre

**Données.** Une barre droite de longueur $\ell$, de section $S$ constante, en matériau élastique linéaire de module $E$. Elle est chargée seulement à ses deux nœuds, dont les déplacements axiaux sont $u'_i$ et $u'_j$.

**On cherche.** Les efforts $f'_i$ et $f'_j$ que les nœuds exercent sur la barre, en fonction de $u'_i$ et $u'_j$.

**Raisonnement.** Démonstration directe : on interpole le déplacement par des fonctions de forme et l'on en déduit la déformation. La loi de Hooke donne l'effort normal, puis on écrit l'équilibre des deux bouts de la barre.

:::: calcul Matrice de rigidité locale d'une barre
- [3] Sans charge entre les nœuds, l'effort normal $N$ est constant le long de la barre. La loi de Hooke donne une déformation constante, donc un déplacement $u(x')$ affine en $x'$.
- [3] La fonction affine qui vaut $u'_i$ en $x' = 0$ et $u'_j$ en $x' = \ell$ s'écrit avec les fonctions de forme $N_i(x') = 1 - x'/\ell$ et $N_j(x') = x'/\ell$ :

  $$u(x') = N_i(x')\,u'_i + N_j(x')\,u'_j$$

- [4] Vérification aux nœuds : $N_i(0) = 1$, $N_j(0) = 0$, donc $u(0) = u'_i$ ; $N_i(\ell) = 0$, $N_j(\ell) = 1$, donc $u(\ell) = u'_j$.
- [3] La déformation est la dérivée du déplacement. On dérive chaque fonction de forme : $N_i'(x') = -1/\ell$ et $N_j'(x') = 1/\ell$, d'où la matrice $[B] = [-1/\ell \;\; 1/\ell]$ :

  $$\varepsilon = \frac{du}{dx'} = \frac{u'_j - u'_i}{\ell}$$

- [4] Loi de Hooke, $\sigma = E\,\varepsilon$, puis $N = \sigma\,S$ :

  $$N = \frac{E\,S}{\ell}\,(u'_j - u'_i)$$

- [3] Équilibre du bout $j$ de la barre : le nœud $j$ exerce sur la barre la force $f'_j$, la matière à gauche exerce $-N$ ; donc $f'_j = N$.
- [4] Équilibre de la barre entière : $f'_i + f'_j = 0$, donc $f'_i = -N$.
- [4] On écrit les deux lignes avec $k = E\,S/\ell$ : $f'_i = k\,u'_i - k\,u'_j$ et $f'_j = -k\,u'_i + k\,u'_j$.
- [1] Résultat :

  $$\begin{Bmatrix} f'_i \\ f'_j \end{Bmatrix} = \frac{E\,S}{\ell} \begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix} \begin{Bmatrix} u'_i \\ u'_j \end{Bmatrix}$$

::::

**Conclusion.** La matrice de rigidité locale d'une barre s'écrit, en N/mm avec $E$ en MPa, $S$ en mm² et $\ell$ en mm :

$$[k'] = \frac{E\,S}{\ell} \begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}$$

**Source.** [Nam-Ho Kim, *Direct Method: Springs, Bars and Truss Elements*, université de Floride, p. 24 et 25](https://www.mae.ufl.edu/nkim/IntroFEA/Chapter1.pdf), par l'équilibre et l'allongement ; les fonctions de forme donnent la même matrice.

:::

La même matrice sort de l'énergie de déformation du cours sur [Castigliano](../fil-4-stabilite-energie/energie-castigliano-menabrea.md). L'énergie $U = N^2 \ell/(2 E S)$ de la barre s'écrit avec ses déplacements nodaux :

$$U = \frac{1}{2}\,\{u'\}^{T}\,[k']\,\{u'\}$$

La matrice de rigidité y apparaît comme l'intégrale de $[B]^{T} E\,S\,[B]$ sur la longueur :

$$[k'] = \int_0^\ell [B]^{T}\,E\,S\,[B]\,dx'$$

C'est la voie suivie pour les poutres et les plaques.

**Ce que cela représente.**

- **Données.** Membrure $H_0H_1$ du bras en treillis : tube 40 × 40 × 2,6, $S = 382$ mm², $\ell = 500$ mm, acier $E = 210\,000$ MPa.
- **Méthode.** On calcule la raideur, en N et mm :

  $$k = \frac{E\,S}{\ell} = \frac{210\,000 \times 382}{500}$$

- **Résultat.** $k = 160\,440$ N/mm : un allongement de 0,1 mm demande 16 044 N.
- **Interprétation.** La matrice est symétrique, et la somme de chaque ligne est nulle : déplacer la barre en bloc ($u'_i = u'_j$) ne crée aucun effort. Elle est singulière tant que la barre n'est pas tenue.

## Passage au repère global

La barre est inclinée de l'angle $\alpha$ sur l'axe global $\vec{x}$ ; on note $c = \cos\alpha$ et $s = \sin\alpha$. Chaque nœud a deux déplacements globaux, $u$ et $v$, et seule leur projection sur l'axe de la barre l'allonge :

$$u' = c\,u + s\,v$$

On regroupe ces projections dans la matrice de passage $[T]$, puis on transforme la matrice locale :

$$[k] = [T]^{T}\,[k']\,[T] = \frac{E\,S}{\ell} \begin{bmatrix} c^2 & c s & -c^2 & -c s \\ c s & s^2 & -c s & -s^2 \\ -c^2 & -c s & c^2 & c s \\ -c s & -s^2 & c s & s^2 \end{bmatrix}$$

Les lignes et les colonnes sont, dans l'ordre, $u_i$, $v_i$, $u_j$, $v_j$.

![Changement de repère d'un élément de barre : la barre va du nœud i au nœud j, inclinée de l'angle α sur l'axe global x ; c = cos α, s = sin α ; au nœud j, le déplacement global a deux composantes u et v (violet) ; seule sa projection sur l'axe x' de la barre, u' = c u + s v (orange), allonge la barre ; la composante perpendiculaire la fait seulement tourner](img/efb-repere.svg)

::: demonstration La matrice de rigidité en repère global

**Données.** La barre de la section précédente, de matrice locale $[k']$, inclinée de $\alpha$ ; déplacements globaux $\{u\} = \{u_i, v_i, u_j, v_j\}$, efforts globaux $\{f\} = \{f_{xi}, f_{yi}, f_{xj}, f_{yj}\}$.

**On cherche.** La matrice $[k]$ telle que $\{f\} = [k]\{u\}$.

**Raisonnement.** Démonstration directe : on projette les déplacements sur l'axe de la barre, puis on remet les efforts locaux, portés par l'axe, dans le repère global.

:::: calcul Matrice de rigidité en repère global
- [3] Le vecteur unitaire de l'axe de la barre est $\vec{x}' = c\,\vec{x} + s\,\vec{y}$. Le déplacement axial d'un nœud est le produit scalaire de son déplacement par $\vec{x}'$ : $u'_i = c\,u_i + s\,v_i$, et de même en $j$.
- [3] Écrit avec une matrice, c'est $\{u'\} = [T]\{u\}$ :

  $$[T] = \begin{bmatrix} c & s & 0 & 0 \\ 0 & 0 & c & s \end{bmatrix}$$

- [4] La composante perpendiculaire à la barre, $-s\,u + c\,v$, fait tourner la barre sans l'allonger : en petits déplacements, elle ne crée pas d'effort.
- [3] Un effort local $f'_i$ est porté par $\vec{x}'$ ; ses composantes globales sont $c\,f'_i$ et $s\,f'_i$, c'est-à-dire $\{f\} = [T]^{T}\{f'\}$.
- [4] On enchaîne les trois relations : $\{f\} = [T]^{T}\{f'\}$, $\{f'\} = [k']\{u'\}$ et $\{u'\} = [T]\{u\}$.
- [2] D'où la matrice globale :

  $$[k] = [T]^{T}\,[k']\,[T]$$

- [4] On fait le produit : avec $\{w\} = \{-c, -s, c, s\}$, $[k'] = (E S/\ell)\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}$ donne $[k] = (E S/\ell)\,\{w\}\{w\}^{T}$, dont le terme ligne $a$, colonne $b$ vaut $(E S/\ell)\,w_a w_b$.
- [1] Résultat :

  $$[k] = \frac{E\,S}{\ell} \begin{bmatrix} c^2 & c s & -c^2 & -c s \\ c s & s^2 & -c s & -s^2 \\ -c^2 & -c s & c^2 & c s \\ -c s & -s^2 & c s & s^2 \end{bmatrix}$$

::::

**Conclusion.** En repère global, la barre a une matrice 4 × 4, symétrique, faite des produits des cosinus directeurs $c$ et $s$, multipliés par $E S/\ell$ en N/mm.

**Source.** [Nam-Ho Kim, *Direct Method: Springs, Bars and Truss Elements*, université de Floride, p. 41 à 44](https://www.mae.ufl.edu/nkim/IntroFEA/Chapter1.pdf). Le passage des efforts par la transposée est aussi dans [Mark Austin, *Direct Stiffness Method*, université du Maryland, p. 13 et 14](https://terpconnect.umd.edu/~austin/ence353.d/lecture-material2026/direct-stiffness-method.pdf).

:::

**Ce que cela représente.**

- **Données.** Diagonale $H_0B_1$ du bras, de $H_0$ ($x = 0$, $y = 500$ mm) à $B_1$ ($x = 500$ mm, $y = 0$) ; $\ell = \sqrt{\Delta x^2 + \Delta y^2} = 500\sqrt{2} \approx 707{,}1$ mm ; même tube.
- **Méthode.** Cosinus directeurs, puis raideur :

  $$c = \frac{x_j - x_i}{\ell} = \frac{500 - 0}{500\sqrt{2}} = \frac{\sqrt{2}}{2} \qquad s = \frac{y_j - y_i}{\ell} = \frac{0 - 500}{500\sqrt{2}} = -\frac{\sqrt{2}}{2}$$

  La raideur axiale vaut $E S/\ell = 80\,220\,000/(500\sqrt{2}) \approx 113\,448$ N/mm.
- **Résultat.** Chaque terme de $[k]$ vaut $\pm (E S/\ell) \times 1/2 = \pm 113\,448 \times 0{,}5 = \pm 56\,724$ N/mm, car $c^2 = s^2 = 1/2$ et $c s = -1/2$.
- **Interprétation.** Pour une barre horizontale ($c = 1$, $s = 0$), seuls les termes en $u$ restent : on retrouve la matrice locale.

## L'assemblage et le système global

On numérote les nœuds de 1 à $n$ ; le nœud $p$ porte les ddl $u_p$ et $v_p$. Le vecteur $\{U\}$ réunit les $2n$ déplacements, $\{F\}$ les $2n$ efforts extérieurs (charges et réactions). Pour chaque élément, chaque terme de $[k_e]$ s'ajoute dans $[K]$ à la ligne et à la colonne de son ddl :

$$K_{pq} = \sum_{e} k^{e}_{pq}$$

Le système à résoudre est l'équilibre de tous les nœuds :

$$[K]\,\{U\} = \{F\}$$

![Assemblage et conditions aux limites de la console de l'exemple travaillé : matrice [K] de 6 × 6, lignes et colonnes u1, v1, u2, v2, u3, v3 ; l'élément 1 (nœuds 1 et 2, bleu) remplit les lignes et colonnes de u1, v1, u2, v2, l'élément 2 (nœuds 3 et 2, orange) celles de u3, v3, u2, v2 ; le bloc de u2, v2 reçoit les deux (violet, 1 + 2) ; cases vides : 0 ; les nœuds 1 et 3 sont fixes, leurs lignes et colonnes sont grisées : il reste le système 2 × 2 encadré](img/efb-assemblage.svg)

**Ce que cela représente.**

- **Données.** Console de l'exemple travaillé : 3 nœuds, 6 ddl ; élément 1 du nœud 1 au nœud 2, élément 2 du nœud 3 au nœud 2.
- **Méthode.** Le **tableau de localisation** dit où va chaque ddl local : élément 1, $(u_i, v_i, u_j, v_j) \to (u_1, v_1, u_2, v_2)$ ; élément 2, $(u_i, v_i, u_j, v_j) \to (u_3, v_3, u_2, v_2)$.
- **Résultat.** $[K]$ est une matrice 6 × 6 ; seul le bloc du nœud 2, le nœud commun, reçoit les deux éléments, par exemple $K_{u_2 u_2} = k_1\,c_1^2 + k_2\,c_2^2$.
- **Interprétation.** La ligne de $u_2$ dans $[K]\{U\} = \{F\}$ est l'équilibre du nœud 2 selon $\vec{x}$. C'est la méthode des nœuds, écrite avec les déplacements.

## Conditions aux limites, déplacements et réactions

On sépare les ddl **libres** (L), inconnus, des ddl **bloqués** (A) par les appuis, où le déplacement est imposé à 0. On supprime les lignes et les colonnes des ddl bloqués, il reste le système réduit :

$$[K_{LL}]\,\{U_L\} = \{F_L\}$$

Les lignes supprimées donnent ensuite les réactions, $\{F_A^{\text{ch}}\}$ étant les charges posées sur les nœuds d'appui :

$$\{R\} = [K_{AL}]\,\{U_L\} - \{F_A^{\text{ch}}\}$$

::: demonstration Le système réduit et les réactions

**Données.** Le système assemblé $[K]\{U\} = \{F\}$. Les ddl sont rangés en deux groupes : les libres (L) et les bloqués (A). Sur les ddl bloqués, $\{U_A\} = \{0\}$. L'effort extérieur y est la somme de la réaction inconnue $\{R\}$ et de la charge connue $\{F_A^{\text{ch}}\}$.

**On cherche.** Les déplacements $\{U_L\}$, puis les réactions $\{R\}$.

**Raisonnement.** Démonstration directe : on écrit le système par blocs, on remplace $\{U_A\}$ par zéro, puis on lit chaque ligne de blocs.

:::: calcul Séparer les ddl libres et les ddl bloqués
- [3] On range les lignes et les colonnes par groupe. Le système devient :

  $$\begin{bmatrix} K_{LL} & K_{LA} \\ K_{AL} & K_{AA} \end{bmatrix} \begin{Bmatrix} U_L \\ U_A \end{Bmatrix} = \begin{Bmatrix} F_L \\ R + F_A^{\text{ch}} \end{Bmatrix}$$

- [3] La première ligne de blocs s'écrit $[K_{LL}]\{U_L\} + [K_{LA}]\{U_A\} = \{F_L\}$.
- [4] $\{U_A\} = \{0\}$ : le deuxième terme disparaît. Il reste un système dont les seules inconnues sont $\{U_L\}$.
- [4] Si les appuis empêchent tout mouvement d'ensemble et tout mécanisme, $[K_{LL}]$ est inversible : la solution existe et elle est unique.
- [3] La seconde ligne de blocs s'écrit $[K_{AL}]\{U_L\} + [K_{AA}]\{U_A\} = \{R\} + \{F_A^{\text{ch}}\}$.
- [4] Le terme en $\{U_A\}$ est nul. On isole $\{R\}$ en retranchant la charge connue.
- [1] Résultat :

  $$[K_{LL}]\{U_L\} = \{F_L\} \qquad \{R\} = [K_{AL}]\{U_L\} - \{F_A^{\text{ch}}\}$$

::::

**Conclusion.** Supprimer les lignes et les colonnes bloquées donne les déplacements libres, en mm. Les lignes supprimées, reprises ensuite, donnent les réactions, en N.

**Source.** [Nam-Ho Kim, *Direct Method: Springs, Bars and Truss Elements*, université de Floride, p. 14, 15 et 49](https://www.mae.ufl.edu/nkim/IntroFEA/Chapter1.pdf).

:::

**Ce que cela représente.**

- **Données.** Console : nœuds 1 et 3 articulés au mur, donc $u_1 = v_1 = u_3 = v_3 = 0$ ; charge $P$ au nœud 2.
- **Méthode.** On garde les lignes et colonnes de $u_2$, $v_2$ : $\{U_L\} = \{u_2, v_2\}$, $\{F_L\} = \{0, -P\}$, un système 2 × 2 résolu dans l'exemple travaillé.
- **Résultat.** On obtient $u_2$ et $v_2$, puis les quatre réactions par $\{R\} = [K_{AL}]\{U_L\}$, aucune charge n'étant posée sur les nœuds 1 et 3.
- **Interprétation.** Sans appuis, $[K]$ est singulière (son déterminant est nul) : la structure peut bouger en bloc. Dans le plan, il faut bloquer au moins trois ddl bien placés, comme en [statique du solide](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md).

## Effort normal et contrainte dans chaque barre

Les déplacements connus, on revient à chaque barre : son allongement est la différence des déplacements de ses nœuds, projetée sur son axe.

$$N = \frac{E\,S}{\ell} \left[ c\,(u_j - u_i) + s\,(v_j - v_i) \right]$$

Cette formule vient de $N = k\,(u'_j - u'_i)$, où chaque déplacement axial est remplacé par sa projection $u' = c\,u + s\,v$ ([même cours de Nam-Ho Kim, p. 51](https://www.mae.ufl.edu/nkim/IntroFEA/Chapter1.pdf)).

La contrainte est celle du cours de [traction et compression](../fil-1-bases/traction-compression.md) :

$$\sigma = \frac{N}{S}$$

**Ce que cela représente.**

- **Données.** Élément 2 de la console (bielle $CB$) : $E S/\ell = 53\,480$ N/mm, $c = 0{,}8$, $s = 0{,}6$ ; nœud 3 fixe ; nœud 2 : $u_2 = 0{,}05870$ mm, $v_2 = -0{,}23113$ mm (exemple travaillé).
- **Méthode.** On projette, puis on multiplie par la raideur :

  $$N_2 = 53\,480 \times \left[ 0{,}8 \times 0{,}05870 + 0{,}6 \times (-0{,}23113) \right]$$

- **Résultat.** $N_2 = 53\,480 \times (-0{,}09172) \approx -4\,905$ N : la bielle est comprimée, $\sigma = -4\,905/382 \approx -12{,}8$ MPa.
- **Interprétation.** Le signe donne le sens : une barre qui raccourcit a $N < 0$. On n'a pas à supposer d'avance si elle est tendue ou comprimée.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $u_p$, $v_p$ | déplacements du nœud $p$ selon $\vec{x}$ et $\vec{y}$ (mm) | $v_{10} = -1{,}783$ mm au bout du bras en treillis |
| $\{U\}$, $\{F\}$ | vecteurs des déplacements et des efforts nodaux | 20 ddl pour le bras (10 nœuds) |
| $k = E S/\ell$ | raideur axiale d'une barre (N/mm) | 160 440 N/mm pour une membrure du bras |
| $c$, $s$ | cosinus directeurs de la barre, de $i$ vers $j$ | $c = \sqrt{2}/2$, $s = -\sqrt{2}/2$ pour $H_0B_1$ |
| $[k']$, $[k]$ | rigidité élémentaire, locale (2 × 2) et globale (4 × 4) | $\pm 56\,724$ N/mm pour la diagonale |
| $[T]$ | matrice de passage, $\{u'\} = [T]\{u\}$ | lignes $(c, s, 0, 0)$ et $(0, 0, c, s)$ |
| $[K]$ | rigidité assemblée de la structure (N/mm) | 6 × 6 pour la console, 20 × 20 pour le bras |
| $[K_{LL}]$ | rigidité réduite aux ddl libres | 2 × 2 pour la console, 16 × 16 pour le bras |
| $\{R\}$ | réactions des appuis (N) | 19 620 N au pivot $B_0$ du bras |
| $N$ | effort normal dans une barre (N), positif en traction | $-19\,620$ N dans $B_0B_1$ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Treillis plans"] --> N["Éléments finis<br/>de barre"]
    B["Traction et<br/>compression"] --> N
    C["Énergie et<br/>Castigliano"] --> N
    D["Algèbre<br/>linéaire"] --> N
    N --> E["Éléments finis<br/>de poutre"]
    N --> F["Éléments finis<br/>plans"]
```

Ce cours reprend les [treillis plans](../fil-4-stabilite-energie/treillis-plans.md) avec d'autres inconnues : les déplacements au lieu des efforts. La raideur $E S/\ell$ vient de la [traction et compression](../fil-1-bases/traction-compression.md).

La flèche d'un nœud se compare à celle que donne le théorème de [Castigliano](../fil-4-stabilite-energie/energie-castigliano-menabrea.md). Un treillis hyperstatique se traite sans écrire d'équation de compatibilité, au contraire des [poutres hyperstatiques](../fil-4-stabilite-energie/poutres-hyperstatiques.md).

Les outils mathématiques sont les systèmes linéaires de l'[algèbre linéaire](../../mathematiques/fil-2-geometrie-vecteurs/algebre-lineaire.md) et le changement de repère des [matrices et rotations](../../mathematiques/fil-2-geometrie-vecteurs/matrices-rotations.md).

La suite garde la même démarche. Les [éléments finis de poutre](elements-finis-poutres.md) ajoutent une rotation par nœud et retrouvent la flèche du bras IPE 180. Les [éléments finis plans](elements-finis-plans.md) remplacent la barre par un triangle et la raideur $E S/\ell$ par l'intégrale de $[B]^{T}[D][B]$.

# Exemple travaillé

**On reprend la console murale du poste de soudage, exercice 2 du cours sur les [treillis plans](../fil-4-stabilite-energie/treillis-plans.md). Le tirant horizontal $AB$ mesure 1,2 m et la bielle $CB$ 1,5 m ; $C$ est à 0,9 m sous $A$. Le nœud $B$ porte $P = 300 \times 9{,}81 = 2\,943$ N.**

**Les deux barres sont en tube carré 40 × 40 × 2,6. Calculer par éléments finis le déplacement de $B$, les efforts et les réactions.**

![Exemple travaillé, la console murale du poste de soudage à l'échelle (même échelle sur x et y) : tirant horizontal AB de 1,2 m (élément 1, du nœud 1 au nœud 2), bielle CB de 1,5 m (élément 2, du nœud 3 au nœud 2), C est 0,9 m sous A ; nœuds 1 = A et 3 = C articulés au mur ; charge P = 2 943 N vers le bas au nœud 2 = B ; les deux barres en tube 40 × 40 × 2,6, S = 382 mm²](img/efb-console-maillage.svg)

**Étape 1, discrétiser.** Hypothèses : nœuds articulés, petits déplacements, acier élastique linéaire, $E = 210\,000$ MPa. Unités : N et mm.

- **Nœuds.** 1 = $A$ (0 ; 900), 2 = $B$ (1 200 ; 900), 3 = $C$ (0 ; 0), en mm ; 6 ddl.
- **Éléments.** Élément 1 du nœud 1 au nœud 2, élément 2 du nœud 3 au nœud 2.
- **Section.** Le tube a $S = 382$ mm², donc $E S = 80\,220\,000$ N.

**Étape 2, les matrices élémentaires.** Élément 1 : $\ell = 1\,200$ mm, $c = 1$, $s = 0$, $k_1 = 80\,220\,000/1\,200 = 66\,850$ N/mm. Élément 2 : $\ell = 1\,500$ mm, $c = 1\,200/1\,500 = 0{,}8$, $s = 900/1\,500 = 0{,}6$, $k_2 = 53\,480$ N/mm.

Avec la formule globale, les termes de l'élément 2 sont $c^2 k_2 = 34\,227{,}2$, $c s\,k_2 = 25\,670{,}4$ et $s^2 k_2 = 19\,252{,}8$ N/mm.

**Étape 3, assembler et imposer les appuis.** Les nœuds 1 et 3 sont fixes. On ne garde que les lignes et colonnes de $u_2$ et $v_2$, comme sur le dessin de l'assemblage. Le bloc du nœud 2 reçoit les termes des deux éléments ; $c$ et $s$ sont ici ceux de l'élément 2 :

$$\begin{bmatrix} k_1 + c^2 k_2 & c s\,k_2 \\ c s\,k_2 & s^2 k_2 \end{bmatrix} \begin{Bmatrix} u_2 \\ v_2 \end{Bmatrix} = \begin{Bmatrix} 0 \\ -P \end{Bmatrix}$$

L'élément 1 n'apporte rien en $v_2$, car il est horizontal.

**Étape 4, résoudre.** On résout ce système 2 × 2 par les formules de Cramer.

:::: calcul Déplacement du nœud B
- [3] On note $K_{11} = k_1 + c^2 k_2$, $K_{12} = c s\,k_2$ et $K_{22} = s^2 k_2$. Le déterminant du système est :

  $$\Delta = K_{11} K_{22} - K_{12}^2$$

- [4] On le développe : $\Delta = k_1 s^2 k_2 + c^2 s^2 k_2^2 - c^2 s^2 k_2^2 = s^2 k_1 k_2$. Il est non nul, car $s \neq 0$ : les deux barres ne sont pas alignées.
- [3] Formules de Cramer, avec le second membre $(0\,;\,-P)$ :

  $$u_2 = \frac{0 \times K_{22} - K_{12} \times (-P)}{\Delta} = \frac{K_{12}\,P}{\Delta}$$

- [4] De même pour $v_2$ :

  $$v_2 = \frac{K_{11} \times (-P) - K_{12} \times 0}{\Delta} = -\frac{K_{11}\,P}{\Delta}$$

- [2] Termes de la matrice, en N/mm : $K_{11} = 66\,850 + 34\,227{,}2 = 101\,077{,}2$ ; $K_{12} = 25\,670{,}4$ ; $K_{22} = 19\,252{,}8$.
- [2] Déterminant : $\Delta = 0{,}36 \times 66\,850 \times 53\,480 \approx 1{,}2870 \times 10^{9}$ (N/mm)².
- [2] Déplacements : $25\,670{,}4 \times 2\,943 / (1{,}2870 \times 10^9)$ et $-101\,077{,}2 \times 2\,943/(1{,}2870 \times 10^9)$.
- [1] Résultat :

  $$u_2 \approx 0{,}05870 \text{ mm} \qquad v_2 \approx -0{,}23113 \text{ mm}$$

::::

**Étape 5, les efforts dans les barres.** On applique $N = (E S/\ell)\,[c\,(u_j - u_i) + s\,(v_j - v_i)]$, nœuds 1 et 3 fixes.

:::: calcul Efforts normaux de la console
- [3] Élément 1, du nœud 1 fixe au nœud 2, avec $c = 1$ et $s = 0$ : seul $u_2$ compte.

  $$N_1 = k_1\,u_2$$

- [3] Élément 2, du nœud 3 fixe au nœud 2 :

  $$N_2 = k_2\,(c\,u_2 + s\,v_2)$$

- [4] Le signe de la parenthèse dit si la barre s'allonge (positif) ou raccourcit (négatif).
- [2] Élément 1 : $N_1 = 66\,850 \times 0{,}05870 \approx 3\,924$ N.
- [2] Élément 2 : $0{,}8 \times 0{,}05870 - 0{,}6 \times 0{,}23113 = -0{,}09172$ mm, donc $N_2 = 53\,480 \times (-0{,}09172) \approx -4\,905$ N.
- [1] Résultat :

  $$N_1 \approx +3\,924 \text{ N} \qquad N_2 \approx -4\,905 \text{ N}$$

::::

**Étape 6, les réactions.** Les lignes de $u_1$, $v_1$, $u_3$, $v_3$ donnent, en N : au nœud 1, $(-3\,924\,;\,0)$ ; au nœud 3, $(+3\,924\,;\,+2\,943)$. Le tirant tire le mur vers la droite, le mur le retient vers la gauche. La bielle pousse le mur, qui la soutient vers le haut et vers la droite.

**Étape 7, comparer à la RDM.** Le cours sur les treillis trouvait $N_{AB} = +3\,924$ N et $N_{CB} = -4\,905$ N par la méthode des nœuds : écart 0 %. Le déplacement horizontal se vérifie à la main, $u_2 = N_1\,\ell_1/(E S) = 3\,924 \times 1\,200/80\,220\,000 \approx 0{,}0587$ mm, l'allongement du tirant.

Le déplacement vertical se vérifie aussi : la bielle raccourcit de $|N_2|\,\ell_2/(E S) = 4\,905 \times 1\,500/80\,220\,000 \approx 0{,}09172$ mm, donc $c\,u_2 + s\,v_2 = -0{,}09172$ et $v_2 = (-0{,}09172 - 0{,}8 \times 0{,}05870)/0{,}6 \approx -0{,}2311$ mm.

```python run
E_MOD = 210000.0          # MPa
AREA = 382.0              # mm², SHS 40 x 40 x 2.6
MASS = 300.0              # kg, welding station
GRAVITY = 9.81            # m/s²
TIE_LENGTH = 1200.0       # mm, element 1, node 1 to node 2
STRUT_LENGTH = 1500.0     # mm, element 2, node 3 to node 2
COS_STRUT, SIN_STRUT = 0.8, 0.6   # strut direction, node 3 to node 2


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


load = MASS * GRAVITY     # N, downwards at node 2
k1 = E_MOD * AREA / TIE_LENGTH
k2 = E_MOD * AREA / STRUT_LENGTH
# reduced matrix on (u2, v2): node 2 block of both elements
k11 = k1 + COS_STRUT ** 2 * k2
k12 = COS_STRUT * SIN_STRUT * k2
k22 = SIN_STRUT ** 2 * k2
# Cramer's rule, right-hand side (0 ; -P)
det = k11 * k22 - k12 ** 2
u2 = k12 * load / det
v2 = -k11 * load / det
# axial forces N = k [c (uj - ui) + s (vj - vi)], nodes 1 and 3 fixed
n1 = k1 * u2
n2 = k2 * (COS_STRUT * u2 + SIN_STRUT * v2)
# node equilibrium: reaction = - bar force on the node
reaction_1 = (-n1, 0.0)
reaction_3 = (-n2 * COS_STRUT, -n2 * SIN_STRUT)
# hand check: elongation of the tie, shortening of the strut
u2_check = n1 * TIE_LENGTH / (E_MOD * AREA)
strut_change = n2 * STRUT_LENGTH / (E_MOD * AREA)
v2_check = (strut_change - COS_STRUT * u2_check) / SIN_STRUT

print(f"k1 = {fr(k1)} N/mm, k2 = {fr(k2)} N/mm")
print(f"u2 = {fr(u2, 5)} mm, v2 = {fr(v2, 5)} mm")
print(f"N1 = {fr(n1)} N, N2 = {fr(n2)} N")
print(f"réaction nœud 1 : X = {fr(reaction_1[0])} N,"
      f" Y = {fr(reaction_1[1])} N")
print(f"réaction nœud 3 : X = {fr(reaction_3[0])} N,"
      f" Y = {fr(reaction_3[1])} N")
print(f"contrôle : u2 = {fr(u2_check, 5)} mm, v2 = {fr(v2_check, 5)} mm")
```

![Exemple travaillé, résultat du calcul : console initiale en tirets gris et console déformée en couleur, déplacements multipliés par 500 ; le nœud 2 (B) se déplace de u2 = +0,0587 mm vers la droite et de v2 = −0,2311 mm (vers le bas) ; tirant 1 tendu (bleu), N1 = +3 924 N ; bielle 2 comprimée (rouge), N2 = −4 905 N ; les barres restent droites](img/efb-console-deformee.svg)

**Sur le schéma.**

- **Tirets gris.** La console avant chargement.
- **Barres en couleur.** La console chargée, déplacements multipliés par 500 : le tirant bleu s'allonge, la bielle rouge raccourcit.
- **Nœud 2.** Il descend de 0,2311 mm et avance de 0,0587 mm : il descend quatre fois plus qu'il n'avance.
- **Interprétation.** Le déplacement vertical vient surtout du raccourcissement de la bielle inclinée, projeté sur la verticale par la géométrie du triangle.

# Pièges classiques

> **Piège classique** : oublier de bloquer les appuis. **Copie fautive :** « j'inverse la matrice 6 × 6 de la console ». **Diagnostic :** la structure libre peut se déplacer en bloc : $[K]$ n'a pas d'inverse. **Correction :** on supprime d'abord les lignes et les colonnes de $u_1$, $v_1$, $u_3$ et $v_3$. Il reste un système 2 × 2.

> **Piège n°2** : mélanger les mètres et les millimètres. **Copie fautive :** « tirant de 1,2 m : $k = 210\,000 \times 382/1{,}2 = 66\,850\,000$ N/mm ». **Diagnostic :** $E$ est en N/mm² et $S$ en mm², la longueur doit être en mm. **Correction :** $k = 210\,000 \times 382/1\,200 = 66\,850$ N/mm, mille fois moins.

> **Piège n°3** : additionner les raideurs de barres qui n'ont pas la même direction. **Copie fautive :** « au nœud 2, $K_{11} = k_1 + k_2 = 120\,330$ N/mm ». **Diagnostic :** la bielle est inclinée ; elle ne résiste à $u_2$ que par sa projection. **Correction :** on passe chaque barre en repère global avant d'assembler, d'où $K_{11} = k_1 + c^2 k_2 \approx 101\,077$ N/mm.

> **Piège n°4** : changer le sens d'une barre en cours de calcul. **Copie fautive :** « $N_2 = k_2\,[c\,(u_3 - u_2) + s\,(v_3 - v_2)] = +4\,905$ N ». **Diagnostic :** $c$ et $s$ vont de 3 vers 2, mais la différence va de 2 vers 3. **Correction :** on calcule toujours nœud $j$ moins nœud $i$. On trouve $-4\,905$ N : la bielle est comprimée.

> **Piège n°5** : couper une barre en deux pour « affiner » le calcul. **Copie fautive :** « j'ajoute un nœud au milieu de la bielle ». **Diagnostic :** rien ne retient ce nœud perpendiculairement à la barre : $[K_{LL}]$ n'a plus d'inverse. **Correction :** un seul élément par barre suffit. Il est exact quand les charges sont aux nœuds.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le tirant rond vu comme un ressort

**Difficulté : 1/5**

**Énoncé.** Un tirant rond de 12 mm de diamètre et de 1 500 mm de long, en acier ($E = 210\,000$ MPa), est fixé en haut. On le modélise par un seul élément de barre, du nœud 1 (en haut) au nœud 2 (en bas). Le nœud 2 porte $F = 4\,905$ N dans l'axe du tirant.

1. Calculer la section $S$ et la raideur $k = E S/\ell$ de l'élément.
2. Écrire la matrice élémentaire 2 × 2, imposer $u_1 = 0$ et trouver le déplacement $u_2$.
3. Calculer l'effort normal et la contrainte dans le tirant.

**Solution**

1. **Raideur.** $S = \pi \times 12^2/4 \approx 113{,}1$ mm², $k \approx 15\,834$ N/mm.
2. **Déplacement.** Il reste la seule équation $k\,u_2 = F$ : $u_2 \approx 0{,}310$ mm.
3. **Effort.** $N = k\,(u_2 - u_1) = 4\,905$ N en traction, $\sigma = N/S \approx 43{,}4$ MPa.

::: demonstration

**Données.** $d = 12$ mm ; $\ell = 1\,500$ mm ; $E = 210\,000$ MPa ; $F = 4\,905$ N ; $u_1 = 0$.

**On cherche.** La raideur $k$, le déplacement $u_2$, l'effort $N$ et la contrainte $\sigma$.

**Raisonnement.** Démonstration directe : on écrit la matrice de l'élément et l'on supprime la ligne et la colonne du ddl bloqué. On revient à l'effort par l'allongement.

:::: calcul Le tirant à un seul élément
- [3] Section du rond et raideur de l'élément :

  $$S = \frac{\pi d^2}{4} \qquad k = \frac{E S}{\ell}$$

- [3] Système à deux nœuds, avec $R_1$ la réaction inconnue du nœud 1 :

  $$k \begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix} \begin{Bmatrix} u_1 \\ u_2 \end{Bmatrix} = \begin{Bmatrix} R_1 \\ F \end{Bmatrix}$$

- [4] $u_1 = 0$ : on supprime la première ligne et la première colonne. Il reste $k\,u_2 = F$, donc $u_2 = F/k$.
- [4] Effort normal : $N = k\,(u_2 - u_1) = F$. La première ligne donne la réaction $R_1 = -k\,u_2 = -F$.
- [2] Section et raideur : $S = \pi \times 144/4 \approx 113{,}1$ mm², $k = 210\,000 \times 113{,}1/1\,500 \approx 15\,834$ N/mm.
- [2] Déplacement et contrainte : $u_2 = 4\,905/15\,834 \approx 0{,}310$ mm, $\sigma = 4\,905/113{,}1 \approx 43{,}4$ MPa.
- [1] Résultat :

  $$u_2 \approx 0{,}310 \text{ mm} \qquad \sigma = \frac{N}{S} \approx 43{,}4 \text{ MPa}$$

::::

**Conclusion.** Le tirant se comporte comme un ressort de 15 834 N/mm. Sous 4 905 N, il s'allonge de 0,310 mm et sa contrainte est de 43,4 MPa. C'est la formule $\Delta\ell = F\ell/(ES)$ de la traction simple, écrite sous forme de matrice.

:::

```python run
import math

YOUNG = 210000.0      # MPa
DIAMETER = 12.0       # mm
LENGTH = 1500.0       # mm
LOAD = 4905.0         # N, at node 2


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


area = math.pi * DIAMETER ** 2 / 4
stiffness = YOUNG * area / LENGTH
# u1 = 0: only the row of node 2 is left, k u2 = F
u2 = LOAD / stiffness
normal_force = stiffness * (u2 - 0.0)
reaction = -stiffness * u2
print(f"S = {fr(area, 1)} mm², k = {fr(stiffness)} N/mm")
print(f"u2 = {fr(u2, 3)} mm, N = {fr(normal_force)} N, R1 = {fr(reaction)} N")
print(f"σ = {fr(normal_force / area, 1)} MPa")
```

![Exercice 1 : graphe exact de l'effort F (N) en fonction du déplacement u2 (mm) du bas du tirant Ø 12 mm de 1 500 mm : droite de pente k = 15 834 N/mm ; point de fonctionnement (0,310 mm ; 4 905 N) ; à gauche, le modèle : élément 1 du nœud 1 fixé en haut au nœud 2 chargé](img/efb-tirant-ressort.svg)

**Sur le graphe.**

- **Modèle.** Un seul élément, nœud 1 bloqué en haut, $F$ au nœud 2.
- **Droite.** L'effort croît avec le déplacement, de pente $k = 15\,834$ N/mm.
- **Point.** Sous 4 905 N, le bas du tirant descend de 0,310 mm.
- **Interprétation.** Un élément de barre n'est qu'un ressort : toute la méthode consiste à assembler des ressorts comme celui-ci.

## Exercice 2 — La tige de suspension étagée

**Difficulté : 2/5**

**Énoncé.** Le crochet du palan pend sous le bras par une tige verticale en acier S235, fixée en haut. Elle a deux tronçons de 400 mm : en haut, un rond de 20 mm de diamètre ; en bas, un rond de 16 mm. Le bout bas porte $F = 4\,905$ N. L'axe $x$ suit la tige, vers le bas.

1. Mailler la tige avec 3 nœuds et 2 éléments ; écrire les deux matrices élémentaires 2 × 2 et assembler la matrice 3 × 3.
2. Imposer la condition en haut et résoudre.
3. Calculer les efforts et les contraintes, puis comparer à l'allongement donné par la RDM.

**Solution**

1. **Matrices.** $k_1 = 164\,934$ N/mm (Ø 20), $k_2 = 105\,558$ N/mm (Ø 16) ; $[K]$ a pour lignes $(k_1, -k_1, 0)$, $(-k_1, k_1 + k_2, -k_2)$ et $(0, -k_2, k_2)$.
2. **Déplacements.** $u_2 \approx 0{,}0297$ mm, $u_3 \approx 0{,}0762$ mm.
3. **Efforts.** $N_1 = N_2 = 4\,905$ N ; $\sigma_1 \approx 15{,}6$ MPa, $\sigma_2 \approx 24{,}4$ MPa ; même allongement qu'en RDM, écart 0 %.

::: demonstration

**Données.** $\ell_1 = \ell_2 = 400$ mm ; $S_1 = \pi \times 20^2/4 \approx 314{,}2$ mm², $S_2 = \pi \times 16^2/4 \approx 201{,}1$ mm² ; $E = 210\,000$ MPa ; $F = 4\,905$ N au nœud 3 ; nœud 1 fixe.

**On cherche.** Les déplacements $u_2$, $u_3$, les efforts $N_1$, $N_2$ et l'allongement total.

**Raisonnement.** Démonstration directe : matrices locales, assemblage par superposition au nœud 2, suppression de la ligne et de la colonne du nœud 1, résolution, puis retour aux efforts.

**Étape 1, les éléments finis.** On déroule la démarche sur les deux éléments.

:::: calcul Tige étagée à deux éléments
- [3] Raideur de chaque tronçon, avec $S = \pi d^2/4$ :

  $$k_1 = \frac{E\,\pi\,d_1^2}{4\,\ell_1} \qquad k_2 = \frac{E\,\pi\,d_2^2}{4\,\ell_2}$$

- [4] Assemblage : l'élément 1 occupe les lignes 1 et 2, l'élément 2 les lignes 2 et 3. Le terme du nœud 2 reçoit $k_1 + k_2$.

  $$[K] = \begin{bmatrix} k_1 & -k_1 & 0 \\ -k_1 & k_1 + k_2 & -k_2 \\ 0 & -k_2 & k_2 \end{bmatrix}$$

- [3] $u_1 = 0$ : on supprime la ligne et la colonne 1, il reste deux équations.

  $$(k_1 + k_2)\,u_2 - k_2\,u_3 = 0 \qquad -k_2\,u_2 + k_2\,u_3 = F$$

- [4] On ajoute les deux équations membre à membre : les termes en $u_3$ s'annulent. Il reste $k_1\,u_2 = F$.
- [4] On divise par $k_1$, non nul, puis la seconde équation par $k_2$ :

  $$u_2 = \frac{F}{k_1} \qquad u_3 = u_2 + \frac{F}{k_2}$$

- [4] Efforts : $N_1 = k_1 (u_2 - u_1) = F$ et $N_2 = k_2 (u_3 - u_2) = F$ ; contraintes $F/S_1$ et $F/S_2$.
- [2] Raideurs : $k_1 = 210\,000 \times \pi \times 20^2/(4 \times 400) \approx 164\,934$ N/mm et $k_2 \approx 105\,558$ N/mm.
- [2] Déplacements : $u_2 = 4\,905/164\,934 \approx 0{,}0297$ mm et $u_3 \approx 0{,}0297 + 4\,905/105\,558 \approx 0{,}0762$ mm.
- [1] Résultat :

  $$N_1 = N_2 = 4\,905 \text{ N} \qquad \sigma_1 \approx 15{,}6 \text{ MPa} \qquad \sigma_2 \approx 24{,}4 \text{ MPa}$$

::::

**Étape 2, comparer.** La RDM additionne les allongements des deux tronçons : $\Delta L = F \ell_1/(E S_1) + F \ell_2/(E S_2)$, exactement $u_3$. Écart 0 %.

**Conclusion.** Le bout de la tige descend de 0,0762 mm. Les deux tronçons portent 4 905 N, à 15,6 MPa et 24,4 MPa. C'est loin de $R_{pe} = 235/3 \approx 78{,}3$ MPa (coefficient de sécurité $s = 3$ des appareils de levage).

:::

```python run
import math

E_MOD = 210000.0         # MPa
MASS = 500.0             # kg, hoist load
GRAVITY = 9.81           # m/s²
LENGTH = 400.0           # mm, each element
DIAMETERS = (20.0, 16.0)    # mm, top then bottom


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


force = MASS * GRAVITY   # N, at node 3
area_1, area_2 = (math.pi * d ** 2 / 4 for d in DIAMETERS)
k1 = E_MOD * area_1 / LENGTH
k2 = E_MOD * area_2 / LENGTH
u1 = 0.0                 # mm, fixed top
# u1 = 0: add the two rows, k1 u2 = F; second row: k2 (u3 - u2) = F
u2 = force / k1
u3 = u2 + force / k2
n1 = k1 * (u2 - u1)
n2 = k2 * (u3 - u2)
stress_1 = n1 / area_1
stress_2 = n2 / area_2
# beam theory: sum of the elongations of the two parts
elongation_rdm = (force * LENGTH / (E_MOD * area_1)
                  + force * LENGTH / (E_MOD * area_2))

print(f"k1 = {fr(k1)} N/mm, k2 = {fr(k2)} N/mm")
print(f"u2 = {fr(u2, 4)} mm, u3 = {fr(u3, 4)} mm")
print(f"N1 = {fr(n1)} N, N2 = {fr(n2)} N")
print(f"σ1 = {fr(stress_1, 1)} MPa, σ2 = {fr(stress_2, 1)} MPa")
print(f"RDM : allongement = {fr(elongation_rdm, 4)} mm")
```

![Exercice 2, tige de suspension étagée, à gauche le modèle : tige verticale fixée en haut (nœud 1), tronçon haut Ø 20 mm de 400 mm (élément 1), tronçon bas Ø 16 mm de 400 mm (élément 2), F = 4 905 N vers le bas au nœud 3 ; à droite, graphe exact du déplacement u(x) le long de la tige, x vers le bas : 0 au nœud 1, 0,0297 mm au nœud 2, 0,0762 mm au nœud 3, linéaire dans chaque élément, pente plus forte dans le tronçon fin](img/efb-ex1-tige.svg)

**Sur le graphe.**

- **Modèle.** Trois nœuds dans des cercles, deux éléments dans des carrés ; la flèche orange est la charge en vrai sens.
- **Courbe bleue.** Le déplacement $u(x)$ est affine dans chaque élément, comme ses fonctions de forme.
- **Pente.** Elle vaut la déformation $\varepsilon = N/(E S)$ : plus forte dans le tronçon de 16 mm, plus fin.
- **Interprétation.** Le déplacement aux nœuds est exact : la RDM donne la même droite brisée.

## Exercice 3 — Un nœud tenu par trois tiges (treillis hyperstatique)

**Difficulté : 3/5**

**Énoncé.** Une poulie de renvoi est accrochée à un nœud 4, tenu au plafond de l'atelier par trois tiges rondes de 16 mm en acier S235.

- **Géométrie.** Les nœuds 1, 2, 3 sont articulés au plafond, à 1 m l'un de l'autre. Le nœud 4 est à 1 m sous le nœud 2.
- **Tiges.** La tige 2 est verticale, les tiges 1 et 3 sont inclinées à 45°.
- **Charge.** Le nœud 4 porte $F = 4\,905$ N vers le bas.

1. Compter : le treillis est-il isostatique ?
2. Écrire la matrice réduite aux ddl $u_4$, $v_4$ et résoudre.
3. Calculer les efforts dans les trois tiges et les comparer à la méthode des compatibilités du cours sur les [poutres hyperstatiques](../fil-4-stabilite-energie/poutres-hyperstatiques.md).

**Solution**

1. **Comptage.** $n = 4$, $b = 3$, $r = 6$ : $b + r = 9 > 2n = 8$, hyperstatique de degré 1.
2. **Déplacements.** $u_4 = 0$ par symétrie, $v_4 \approx -0{,}0681$ mm.
3. **Efforts.** $N_2 \approx +2\,873$ N, $N_1 = N_3 \approx +1\,437$ N, les mêmes qu'avec l'équation de compatibilité : écart 0 %.

::: demonstration

**Données.** $S = \pi \times 16^2/4 \approx 201{,}1$ mm², $E = 210\,000$ MPa ; tige 2 : $\ell = 1\,000$ mm, du nœud 4 au nœud 2, $c = 0$, $s = 1$ ; tiges 1 et 3 : $\ell = 1\,000\sqrt{2}$ mm, du nœud 4 vers le plafond, $c = \mp\sqrt{2}/2$, $s = \sqrt{2}/2$.

**On cherche.** $u_4$, $v_4$, puis $N_1$, $N_2$, $N_3$.

**Raisonnement.** Démonstration directe : on assemble au nœud 4 les blocs des trois tiges et l'on résout le système 2 × 2. On compare ensuite au calcul par compatibilité des déplacements.

:::: calcul Trois tiges sur un nœud
- [3] Raideurs, avec $h$ la hauteur du nœud 4 sous le plafond : $k_m = E S/h$ pour la tige verticale, $k_s = E S/(h\sqrt{2})$ pour une tige inclinée.
- [4] Bloc du nœud 4 de chaque tige : $c^2 k$, $c s\,k$, $s^2 k$. Pour les tiges 1 et 3, $c^2 = s^2 = 1/2$, et les deux termes $c s$ sont opposés : ils s'annulent. Pour la tige 2, il reste $s^2 k_m = k_m$.
- [3] Système réduit :

  $$\begin{bmatrix} k_s & 0 \\ 0 & k_m + k_s \end{bmatrix} \begin{Bmatrix} u_4 \\ v_4 \end{Bmatrix} = \begin{Bmatrix} 0 \\ -F \end{Bmatrix}$$

- [4] La matrice est diagonale : $u_4 = 0$ et $v_4 = -F/(k_m + k_s)$.
- [3] Une tige va du nœud 4 au plafond, fixe. Son effort vaut $N = k\,[c\,(0 - u_4) + s\,(0 - v_4)] = -k\,s\,v_4$, d'où :

  $$N_2 = \frac{k_m\,F}{k_m + k_s} \qquad N_1 = N_3 = \frac{\sqrt{2}}{2}\,\frac{k_s\,F}{k_m + k_s}$$

- [2] Raideurs : $k_m \approx 42\,223$ N/mm, $k_s \approx 29\,856$ N/mm, somme $72\,079$ N/mm. Déplacement : $v_4 = -4\,905/72\,079 \approx -0{,}0681$ mm.
- [2] Efforts : $N_2 = 42\,223 \times 4\,905/72\,079 \approx 2\,873$ N et $N_1 = 0{,}7071 \times 29\,856 \times 4\,905/72\,079 \approx 1\,437$ N.
- [1] Résultat :

  $$N_2 \approx 2\,873 \text{ N} \qquad N_1 = N_3 \approx 1\,437 \text{ N}$$

::::

**Contrôle par la compatibilité.** On refait le calcul sans matrice, avec les allongements.

:::: calcul Les trois tiges par la compatibilité
- [3] La tige verticale s'allonge de $|v_4|$. Une tige inclinée s'allonge de la projection de $|v_4|$ sur son axe :

  $$\Delta \ell_1 = |v_4| \cos 45°$$

- [4] Sa longueur est $h/\cos 45°$. La loi de Hooke, $N = E S\,\Delta\ell/\ell$, donne :

  $$N_1 = \frac{E S\,|v_4| \cos 45°}{h/\cos 45°} = \frac{E S\,|v_4|}{h}\,\cos^2 45°$$

- [4] Le facteur $E S\,|v_4|/h$ est l'effort $N_2$ de la tige verticale, d'où $N_1 = N_2 \cos^2 45°$.
- [4] Équilibre vertical du nœud : $N_2 + 2\,N_1 \cos 45° = F$, donc $N_2\,(1 + 2 \cos^3 45°) = F$.
- [1] Résultat, le même que par la matrice :

  $$N_2 = \frac{F}{1 + 2\cos^3 45°} = \frac{4\,905}{1{,}7071} \approx 2\,873 \text{ N}$$

::::

**Conclusion.** Le nœud descend de 0,0681 mm ; la tige verticale porte 2 873 N, chaque tige inclinée 1 437 N, en traction. Les éléments finis et la compatibilité donnent les mêmes valeurs, écart 0 %.

:::

```python run
import math

E_MOD = 210000.0           # MPa
MASS = 500.0               # kg, pulley load
GRAVITY = 9.81             # m/s²
ROD_DIAMETER = 16.0        # mm
HEIGHT = 1000.0            # mm, node 4 under node 2
COS45 = math.sqrt(2) / 2
SIN_MID = 1.0              # vertical rod 2: c = 0, s = 1
SIN_SIDE = COS45           # inclined rods 1 and 3: s = sqrt(2)/2


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


force = MASS * GRAVITY     # N, downwards at node 4
area = math.pi * ROD_DIAMETER ** 2 / 4
k_mid = E_MOD * area / HEIGHT
k_side = E_MOD * area / (HEIGHT / COS45)
# diagonal reduced system: u4 = 0, (k_mid + k_side) v4 = -F
v4 = -force / (k_mid + k_side)
# rod from node 4 to the fixed ceiling: N = -k s v4
n_mid = -k_mid * SIN_MID * v4
n_side = -k_side * SIN_SIDE * v4
# compatibility method: N1 = N2 cos²45, N2 + 2 N1 cos45 = F
n_mid_compat = force / (1 + 2 * COS45 ** 3)
gap = (n_mid - n_mid_compat) / n_mid_compat * 100

print(f"km = {fr(k_mid)} N/mm, ks = {fr(k_side)} N/mm")
print(f"v4 = {fr(v4, 4)} mm")
print(f"N2 = {fr(n_mid)} N, N1 = N3 = {fr(n_side)} N")
print(f"compatibilité : N2 = {fr(n_mid_compat)} N,"
      f" écart = {fr(abs(gap), 2)} %")
```

![Exercice 3, nœud tenu par trois tiges Ø 16 mm, à l'échelle : nœuds 1, 2, 3 articulés au plafond, à 1 m l'un de l'autre, nœud 4 à 1 m sous le nœud 2 ; élément 2 vertical, éléments 1 et 3 inclinés à 45° ; F = 4 905 N vers le bas au nœud 4 ; tiges tendues (bleu) : N1 = N3 = +1 437 N, N2 = +2 873 N ; position déplacée du nœud 4 (tirets, × 1000) : v4 = −0,0681 mm, u4 = 0 par symétrie](img/efb-ex2-trois-barres.svg)

**Sur le graphe.**

- **Tiges bleues.** Les trois tiges sont tendues ; la verticale, plus courte et plus raide, porte deux fois plus que chaque tige inclinée.
- **Tirets gris.** La position déplacée du nœud 4, déplacement multiplié par 1 000 : il descend tout droit.
- **Flèche orange.** La charge, en vrai sens.
- **Interprétation.** Les efforts se partagent selon les raideurs ; les éléments finis le font sans équation de compatibilité à écrire.

## Exercice 4 — La barre tenue entre deux murs

**Difficulté : 3/5**

**Énoncé.** Une entretoise ronde de 20 mm de diamètre, en acier ($E = 210\,000$ MPa), est soudée entre deux murs rigides distants de 1 000 mm. Un support y est fixé à 300 mm du mur de gauche et pousse dans l'axe, vers la droite, avec $F = 10\,000$ N.

On maille l'entretoise avec 3 nœuds : nœud 1 au mur de gauche, nœud 2 au support, nœud 3 au mur de droite.

1. Calculer les raideurs $k_1$ et $k_2$ des deux éléments, puis assembler la matrice 3 × 3.
2. Imposer $u_1 = u_3 = 0$ et calculer $u_2$.
3. Calculer les efforts dans les deux tronçons et les réactions des murs.

**Solution**

1. **Raideurs.** $S \approx 314{,}2$ mm², $k_1 \approx 219\,911$ N/mm, $k_2 \approx 94\,248$ N/mm ; la matrice assemblée porte $k_1 + k_2$ au milieu de la diagonale.
2. **Déplacement.** $(k_1 + k_2)\,u_2 = F$ : $u_2 \approx 0{,}0318$ mm.
3. **Efforts.** $N_1 = +7\,000$ N (traction), $N_2 = -3\,000$ N (compression) ; $R_1 = -7\,000$ N et $R_3 = -3\,000$ N.

::: demonstration

**Données.** $d = 20$ mm ; $\ell_1 = 300$ mm ; $\ell_2 = 700$ mm ; $E = 210\,000$ MPa ; $F = 10\,000$ N au nœud 2 ; $u_1 = u_3 = 0$.

**On cherche.** Le déplacement $u_2$, les efforts $N_1$, $N_2$ et les réactions $R_1$, $R_3$.

**Raisonnement.** Démonstration directe : on assemble deux matrices élémentaires, on supprime les ddl bloqués, on résout, puis on revient aux efforts et aux réactions par les lignes supprimées.

:::: calcul L'entretoise entre deux murs
- [3] Raideurs des deux tronçons : $k_1 = E S/\ell_1$ et $k_2 = E S/\ell_2$, avec $S = \pi d^2/4$.
- [3] Le nœud 2 appartient aux deux éléments : son terme diagonal reçoit les deux raideurs.

  $$\begin{bmatrix} k_1 & -k_1 & 0 \\ -k_1 & k_1 + k_2 & -k_2 \\ 0 & -k_2 & k_2 \end{bmatrix} \begin{Bmatrix} u_1 \\ u_2 \\ u_3 \end{Bmatrix} = \begin{Bmatrix} R_1 \\ F \\ R_3 \end{Bmatrix}$$

- [4] $u_1 = u_3 = 0$ : on garde la seule ligne 2, $(k_1 + k_2)\,u_2 = F$, donc $u_2 = F/(k_1 + k_2)$.
- [4] Efforts : $N_1 = k_1\,(u_2 - u_1) = k_1\,u_2$ et $N_2 = k_2\,(u_3 - u_2) = -k_2\,u_2$. Le tronçon 2 est comprimé.
- [4] Réactions par les lignes 1 et 3 : $R_1 = -k_1\,u_2$ et $R_3 = -k_2\,u_2$. Leur somme vaut $-F$ : la barre est en équilibre.
- [2] Raideurs : $S \approx 314{,}2$ mm², $k_1 = E S/300 \approx 219\,911$ N/mm et $k_2 = E S/700 \approx 94\,248$ N/mm.
- [2] Déplacement : $u_2 = 10\,000/314\,159 \approx 0{,}0318$ mm.
- [1] Résultat :

  $$N_1 = +7\,000 \text{ N} \qquad N_2 = -3\,000 \text{ N}$$

::::

**Conclusion.** Le mur le plus proche reprend 70 % de la charge. Le tronçon court de 300 mm, plus raide, est tendu à 7 000 N, et le tronçon long est comprimé à 3 000 N. Le partage suit les raideurs, $N_1/N_2 = \ell_2/\ell_1$, sans équation de compatibilité à écrire à part.

:::

```python run
import math

YOUNG = 210000.0       # MPa
DIAMETER = 20.0        # mm
LEFT_LENGTH = 300.0    # mm, element 1
RIGHT_LENGTH = 700.0   # mm, element 2
LOAD = 10000.0         # N, at node 2


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


area = math.pi * DIAMETER ** 2 / 4
k1 = YOUNG * area / LEFT_LENGTH
k2 = YOUNG * area / RIGHT_LENGTH
stiffness = [[k1, -k1, 0.0], [-k1, k1 + k2, -k2], [0.0, -k2, k2]]
# u1 = u3 = 0: keep row and column 2 only
u2 = LOAD / stiffness[1][1]
displacements = [0.0, u2, 0.0]
n1 = k1 * (displacements[1] - displacements[0])
n2 = k2 * (displacements[2] - displacements[1])
r1 = sum(stiffness[0][j] * displacements[j] for j in range(3))
r3 = sum(stiffness[2][j] * displacements[j] for j in range(3))
print(f"k1 = {fr(k1)} N/mm, k2 = {fr(k2)} N/mm, u2 = {fr(u2, 4)} mm")
print(f"N1 = {fr(n1)} N, N2 = {fr(n2)} N")
total = round(r1 + r3 + LOAD, 6) + 0.0
print(f"R1 = {fr(r1)} N, R3 = {fr(r3)} N, somme avec F : {fr(total)} N")
```

![Exercice 4 : en haut, l'entretoise Ø 20 mm de 1 000 mm soudée entre deux murs, nœud 1 au mur de gauche, nœud 2 à 300 mm portant F = 10 000 N vers la droite, nœud 3 au mur de droite ; en dessous, graphe exact du déplacement u(x) (mm) le long de l'entretoise : 0 en x = 0, 0,0318 mm en x = 300 mm, 0 en x = 1 000 mm, linéaire dans chaque élément ; tronçon 1 tendu N1 = +7 000 N, tronçon 2 comprimé N2 = −3 000 N](img/efb-entretoise.svg)

**Sur le graphe.**

- **Montée.** De 0 à 300 mm, le tronçon 1 s'allonge de 0,0318 mm : il est tendu, $N_1 = +7\,000$ N.
- **Descente.** De 300 à 1 000 mm, le tronçon 2 se raccourcit d'autant : il est comprimé, $N_2 = -3\,000$ N.
- **Pentes.** La pente de $u(x)$ est la déformation $N/(E S)$ : plus forte à gauche, là où l'effort est plus grand.
- **Interprétation.** Une structure hyperstatique se calcule comme une structure isostatique. On bloque deux ddl au lieu d'un, et la résolution donne le partage des efforts.

## Exercice 5 — La suspente en V dissymétrique

**Difficulté : 4/5**

**Énoncé.** Un moteur de 500 kg, soit $P = 4\,905$ N, pend à un nœud 2 tenu par deux barres articulées au plafond. Ce sont des tubes carrés 40 × 40 × 2,6 ($S = 382$ mm², $E = 210\,000$ MPa).

En mm : nœud 1 (0 ; 0), nœud 3 (1 400 ; 0), nœud 2 (800 ; −600). L'élément 1 va du nœud 1 au nœud 2, l'élément 2 du nœud 3 au nœud 2.

1. Calculer, pour chaque élément, la longueur, les cosinus directeurs $c$ et $s$ et la raideur $k = E S/\ell$.
2. Assembler la matrice réduite aux ddl $u_2$, $v_2$ et résoudre par les formules de Cramer.
3. Calculer les efforts normaux, puis les comparer à la méthode des nœuds.

**Solution**

1. **Éléments.** Élément 1 : $\ell_1 = 1\,000$ mm, $c = 0{,}8$, $s = -0{,}6$, $k_1 = 80\,220$ N/mm. Élément 2 : $\ell_2 \approx 848{,}5$ mm, $c = s \approx -0{,}7071$, $k_2 \approx 94\,540$ N/mm.
2. **Déplacements.** $K_{11} \approx 98\,611$, $K_{12} \approx 8\,764$, $K_{22} \approx 76\,149$ N/mm ; $u_2 \approx +0{,}0058$ mm et $v_2 \approx -0{,}0651$ mm.
3. **Efforts.** $N_1 \approx +3\,504$ N et $N_2 \approx +3\,964$ N, deux barres tendues ; la méthode des nœuds donne $N_1 = P/1{,}4 \approx 3\,504$ N, la même valeur.

::: demonstration

**Données.** Nœuds 1 (0 ; 0), 2 (800 ; −600), 3 (1 400 ; 0) en mm ; $S = 382$ mm² ; $E = 210\,000$ MPa ; $P = 4\,905$ N vers le bas au nœud 2 ; nœuds 1 et 3 bloqués.

**On cherche.** Les déplacements $u_2$, $v_2$ et les efforts $N_1$, $N_2$.

**Raisonnement.** Démonstration directe : on passe chaque matrice en repère global par $c$ et $s$, puis on assemble le bloc du nœud 2. On résout le système 2 × 2 et l'on contrôle par l'équilibre du nœud.

:::: calcul La suspente en V
- [3] Pour chaque élément, de $i$ vers $j$ : $\ell = \sqrt{(x_j - x_i)^2 + (y_j - y_i)^2}$, $c = (x_j - x_i)/\ell$, $s = (y_j - y_i)/\ell$ et $k = E S/\ell$.
- [3] Le bloc du nœud 2 reçoit les termes des deux éléments :

  $$K_{11} = c_1^2 k_1 + c_2^2 k_2 \qquad K_{12} = c_1 s_1 k_1 + c_2 s_2 k_2 \qquad K_{22} = s_1^2 k_1 + s_2^2 k_2$$

- [4] Le déterminant $\Delta = K_{11} K_{22} - K_{12}^2$ est non nul, car les barres ne sont pas alignées. Formules de Cramer, avec le second membre $(0\,;\,-P)$ :

  $$u_2 = \frac{K_{12}\,P}{\Delta} \qquad v_2 = -\frac{K_{11}\,P}{\Delta}$$

- [4] Efforts par l'allongement projeté, les nœuds 1 et 3 étant fixes : $N = k\,(c\,u_2 + s\,v_2)$ pour chaque élément.
- [2] Élément 1 : $\ell_1 = \sqrt{800^2 + 600^2} = 1\,000$ mm, $c_1 = 0{,}8$, $s_1 = -0{,}6$, $k_1 = 80\,220$ N/mm.
- [2] Élément 2 : $\ell_2 = \sqrt{600^2 + 600^2} \approx 848{,}5$ mm, $c_2 = s_2 \approx -0{,}7071$, $k_2 \approx 94\,540$ N/mm.
- [2] Bloc du nœud 2, en N/mm : $K_{11} \approx 98\,611$, $K_{12} \approx 8\,764$, $K_{22} \approx 76\,149$ ; $\Delta \approx 7{,}432 \times 10^{9}$ (N/mm)².
- [2] Déplacements : $u_2 \approx 0{,}0058$ mm et $v_2 \approx -0{,}0651$ mm.
- [1] Résultat :

  $$N_1 \approx 3\,504 \text{ N} \qquad N_2 \approx 3\,964 \text{ N}$$

::::

**Contrôle par la méthode des nœuds.** Le treillis est isostatique : l'équilibre du nœud 2 suffit.

:::: calcul Équilibre du nœud 2 de la suspente
- [3] Les deux barres tirent le nœud vers le plafond. Équilibre selon $\vec{x}$, puis selon $\vec{y}$ :

  $$|c_1|\,N_1 = |c_2|\,N_2 \qquad |s_1|\,N_1 + |s_2|\,N_2 = P$$

- [4] $|c_2| = |s_2|$ : dans la seconde équation, on remplace $|s_2|\,N_2$ par $|c_1|\,N_1$.

  $$(|s_1| + |c_1|)\,N_1 = P$$

- [1] Résultat, le même que par la matrice :

  $$N_1 = \frac{P}{0{,}6 + 0{,}8} = \frac{4\,905}{1{,}4} \approx 3\,504 \text{ N}$$

::::

**Conclusion.** Le nœud descend de 0,0651 mm et part de 0,0058 mm vers la droite. L'élément 2, le plus proche de la verticale, porte le plus : 3 964 N contre 3 504 N. Les éléments finis et l'équilibre du nœud donnent les mêmes efforts, comme attendu pour un treillis isostatique chargé aux nœuds.

:::

```python run
import math

YOUNG = 210000.0                   # MPa
AREA = 382.0                       # mm², SHS 40 x 40 x 2.6
LOAD = 4905.0                      # N, downwards at node 2
NODES = {1: (0.0, 0.0), 2: (800.0, -600.0), 3: (1400.0, 0.0)}
ELEMENTS = [(1, 2), (3, 2)]        # from node i to node j


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


k11 = k12 = k22 = 0.0
geometry = []
for i, j in ELEMENTS:
    dx = NODES[j][0] - NODES[i][0]
    dy = NODES[j][1] - NODES[i][1]
    length = math.hypot(dx, dy)
    c, s = dx / length, dy / length
    k = YOUNG * AREA / length
    geometry.append((c, s, k))
    k11 += c * c * k
    k12 += c * s * k
    k22 += s * s * k
det = k11 * k22 - k12 ** 2
u2 = k12 * LOAD / det
v2 = -k11 * LOAD / det
forces = [k * (c * u2 + s * v2) for c, s, k in geometry]
print(f"K11 = {fr(k11)}, K12 = {fr(k12)}, K22 = {fr(k22)} N/mm")
print(f"u2 = {fr(u2, 4)} mm, v2 = {fr(v2, 4)} mm")
print(f"N1 = {fr(forces[0])} N, N2 = {fr(forces[1])} N")
print(f"méthode des nœuds : N1 = P / 1,4 = {fr(LOAD / 1.4)} N")
```

![Exercice 5 : la suspente en V à l'échelle : nœuds 1 (0 ; 0) et 3 (1 400 ; 0) articulés au plafond, nœud 2 (800 ; −600) portant P = 4 905 N vers le bas ; élément 1 de 1 000 mm (c = 0,8, s = −0,6), élément 2 de 848,5 mm (c = s = −0,7071) ; deux barres tendues en bleu, N1 = 3 504 N et N2 = 3 964 N ; position déplacée du nœud 2 en tirets, déplacements × 1 000 : u2 = +0,0058 mm, v2 = −0,0651 mm](img/efb-suspente-v.svg)

**Sur le graphe.**

- **Barres bleues.** Les deux barres sont tendues : 3 504 N à gauche, 3 964 N à droite.
- **Tirets.** Le nœud déplacé, à l'échelle × 1 000 : il descend surtout, et glisse un peu vers la droite.
- **Angles.** L'élément 2 est à 45° de l'horizontale, l'élément 1 à 36,9°. Le plus proche de la verticale porte davantage.
- **Interprétation.** Le petit $u_2$ positif vient du couplage $K_{12}$ : une charge verticale déplace aussi le nœud de côté dès que la suspente n'est pas symétrique.

## Exercice 6 — Le bras en treillis recalculé

**Difficulté : 4/5**

**Énoncé.** On reprend le bras en treillis du cours sur les [treillis plans](../fil-4-stabilite-energie/treillis-plans.md).

- **Géométrie.** 2 m de long, 0,5 m de haut, 4 panneaux carrés.
- **Nœuds.** $H_0$ à $H_4$ en haut, $B_0$ à $B_4$ en bas ; $H_0$ et $B_0$ sont articulés sur le poteau.
- **Charge.** Palan de 500 kg en $B_4$ : $F = 4\,905$ N.

Toutes les barres sont en tube carré 40 × 40 × 2,6 en acier S235, le tube retenu au cours sur les treillis. La [table de profils creux EN 10210-2 d'AmesWeb](https://amesweb.info/Profiles/Square-Hollow-Section-Dimensions-Table.aspx) donne $S = 3{,}82$ cm² et 3,00 kg/m.

![Exercice 6, maillage du bras en treillis à l'échelle : 10 nœuds numérotés dans des cercles, H0 à H4 = nœuds 1, 3, 5, 7, 9 en haut, B0 à B4 = nœuds 2, 4, 6, 8, 10 en bas ; 16 éléments de barre numérotés dans des carrés : membrure haute 1 à 4, membrure basse 5 à 8, montants 9 à 12, diagonales 13 à 16 ; nœuds 1 et 2 articulés sur le poteau ; F = 4 905 N vers le bas au nœud 10 (ddl v10) ; toutes les barres en tube carré EN 10210 40 × 40 × 2,6, S = 382 mm²](img/efb-ex3-maillage.svg)

1. Discrétiser : nombre de nœuds, d'éléments, de ddl ; ddl bloqués.
2. Donner les trois matrices élémentaires globales (membrure, montant, diagonale).
3. Assembler, imposer les appuis et résoudre en Python ; donner les 16 efforts et les réactions.
4. Comparer les efforts à ceux de la méthode des nœuds.
5. Calculer la flèche du nœud $B_4$, la vérifier par Castigliano, puis la comparer aux 4,73 mm du [bras plein en IPE 180](../fil-2-flexion/deformee-fleche.md).

**Solution**

1. **Modèle.** 10 nœuds, 16 éléments, 20 ddl ; $u_1$, $v_1$, $u_2$, $v_2$ bloqués ; 16 inconnues.
2. **Matrices.** Membrure et montant : $k = 160\,440$ N/mm ; diagonale : termes $\pm 56\,724$ N/mm.
3. **Efforts.** Membrure haute $+14\,715$, $+9\,810$, $+4\,905$, 0 N ; membrure basse $-19\,620$ à $-4\,905$ N ; montants $-4\,905$ N sauf $H_4B_4$ nul ; diagonales $+6\,937$ N.
4. **Comparaison.** Identiques à la méthode des nœuds, écart 0 %.
5. **Flèche.** $v_{10} \approx -1{,}783$ mm, comme par Castigliano ; 2,65 fois moins que l'IPE 180.

::: demonstration

**Données.** Nœud $H_k$ = nœud $2k+1$ en $(500k\,;\,500)$, nœud $B_k$ = nœud $2k+2$ en $(500k\,;\,0)$, en mm ; $E S = 210\,000 \times 382 = 80\,220\,000$ N ; $F = 4\,905$ N vers le bas au nœud 10.

**On cherche.** Les déplacements des nœuds, les efforts $N$ dans les 16 barres, les réactions, la flèche de $B_4$.

**Raisonnement.** Démonstration directe : on suit la démarche des éléments finis, des matrices élémentaires aux efforts. On compare ensuite à la méthode des nœuds et au théorème de Castigliano.

**Étape 1, les éléments.** Membrures de $H_k$ vers $H_{k+1}$ et de $B_k$ vers $B_{k+1}$ : $c = 1$, $s = 0$. Montants de $H_k$ vers $B_k$ : $c = 0$, $s = -1$. Diagonales de $H_k$ vers $B_{k+1}$ : $c = \sqrt{2}/2$, $s = -\sqrt{2}/2$.

:::: calcul Matrices élémentaires du bras
- [3] Membrures et montants, de longueur $a$ : $k = E S/a$. Diagonales, de longueur $a\sqrt{2}$ : $k_d = E S/(a\sqrt{2})$.
- [4] Membrure, $c = 1$, $s = 0$ : seuls les termes de $u_i$ et $u_j$ restent, $\pm k$. Montant, $c = 0$, $s^2 = 1$ : seuls ceux de $v_i$ et $v_j$.
- [3] Diagonale, $c^2 = s^2 = 1/2$ et $c s = -1/2$. Lignes $u_i$, $v_i$, $u_j$, $v_j$ :

  $$[k_{\text{diag}}] = \frac{k_d}{2} \begin{bmatrix} 1 & -1 & -1 & 1 \\ -1 & 1 & 1 & -1 \\ -1 & 1 & 1 & -1 \\ 1 & -1 & -1 & 1 \end{bmatrix}$$

- [4] Assemblage : la ligne de chaque ddl reçoit les termes de toutes les barres qui touchent son nœud. Par exemple, $K_{v_{10} v_{10}} = k + k_d/2$ : le montant 12 et la diagonale 16. La membrure 8 n'a rien en $v$.
- [4] Conditions aux limites : on supprime les lignes et les colonnes de $u_1$, $v_1$, $u_2$, $v_2$. Il reste $[K_{LL}]$, de taille 16 × 16.
- [2] Raideurs : $k = 80\,220\,000/500 = 160\,440$ N/mm, $k_d = 80\,220\,000/(500\sqrt{2}) \approx 113\,448$ N/mm, $k_d/2 \approx 56\,724$ N/mm.
- [2] Résolution avec $F_{v_{10}} = -4\,905$ N et tous les autres efforts nuls, par élimination de Gauss avec pivot partiel (bloc Python).
- [1] Résultat :

  $$v_{10} \approx -1{,}783 \text{ mm} \qquad u_{10} \approx -0{,}306 \text{ mm}$$

::::

**Étape 2, les efforts.** La formule $N = (E S/\ell)\,[c\,(u_j - u_i) + s\,(v_j - v_i)]$ redonne le tableau du cours sur les treillis.

| Barres | Éléments | $N$ (N), éléments finis | $N$ (N), méthode des nœuds |
|---|---|---|---|
| $H_0H_1$, $H_1H_2$, $H_2H_3$, $H_3H_4$ | 1 à 4 | +14 715, +9 810, +4 905, 0 | +14 715, +9 810, +4 905, 0 |
| $B_0B_1$, $B_1B_2$, $B_2B_3$, $B_3B_4$ | 5 à 8 | −19 620, −14 715, −9 810, −4 905 | −19 620, −14 715, −9 810, −4 905 |
| $H_1B_1$, $H_2B_2$, $H_3B_3$, $H_4B_4$ | 9 à 12 | −4 905, −4 905, −4 905, 0 | −4 905, −4 905, −4 905, 0 |
| diagonales $H_kB_{k+1}$ | 13 à 16 | +6 937 chacune | +6 937 chacune |

Les réactions sont aussi les mêmes : au pivot $H_0$, $(-19\,620\,;\,+4\,905)$ N ; au pivot $B_0$, $(+19\,620\,;\,0)$ N.

**Étape 3, la flèche par Castigliano.** Avec une seule charge, $U = \sum N^2 \ell/(2 E S)$ et $N = n\,F$, où $n$ est l'effort sous une charge unité. Le théorème de [Castigliano](../fil-4-stabilite-energie/energie-castigliano-menabrea.md) donne :

$$\delta = \frac{\partial U}{\partial F} = \frac{F}{E\,S} \sum_{\text{barres}} n^2\,\ell$$

:::: calcul Flèche de B4 par Castigliano
- [3] Chaque effort est proportionnel à la charge, $N = n\,F$, donc $\partial N/\partial F = n$. On dérive l'énergie barre par barre :

  $$\frac{\partial U}{\partial F} = \sum \frac{N\,\ell}{E S}\,\frac{\partial N}{\partial F} = \sum \frac{n F\,\ell}{E S}\,n$$

- [4] $F$, $E$ et $S$ sont les mêmes pour toutes les barres : on les sort de la somme.

  $$\delta = \frac{F}{E S} \sum n^2\,\ell$$

- [2] Rapports $n = N/F$ : 3, 2, 1, 0 (membrure haute), $-4$, $-3$, $-2$, $-1$ (membrure basse), $-1$ trois fois et 0 (montants), $\sqrt{2}$ quatre fois (diagonales).
- [2] Barres de 500 mm : $9 + 4 + 1 + 16 + 9 + 4 + 1 + 3 = 47$, d'où $47 \times 500 = 23\,500$ mm.
- [2] Diagonales : $4 \times 2 \times 500\sqrt{2} \approx 5\,657$ mm. Total : $\sum n^2 \ell \approx 29\,157$ mm.
- [1] Résultat :

  $$\delta = \frac{4\,905 \times 29\,157}{80\,220\,000} \approx 1{,}783 \text{ mm}$$

::::

**Étape 4, comparer.** Éléments finis et Castigliano : 1,783 mm tous deux, écart 0 %. Le bras plein en IPE 180 descend de 4,73 mm.

- **Raideur.** Le treillis, haut de 500 mm, est $4{,}73/1{,}783 \approx 2{,}65$ fois plus raide.
- **Masse.** Il faut 8,83 m de tube à 3,00 kg/m, soit 26,5 kg, contre $2 \times 18{,}8 = 37{,}6$ kg : 30 % de moins.

**Conclusion.** Le calcul par éléments finis donne les mêmes efforts et les mêmes réactions que la méthode des nœuds, à 1 N près. Le bout du bras descend de 1,783 mm, la valeur de Castigliano, contre 4,73 mm pour l'IPE 180.

:::

Cet écart nul s'explique. Le treillis est isostatique, donc les efforts ne dépendent que de l'équilibre. De plus, l'élément de barre est exact, car le déplacement réel d'une barre chargée à ses nœuds est affine, comme ses fonctions de forme.

```python run
import math

E_MOD = 210000.0          # MPa
AREA = 382.0              # mm², SHS 40 x 40 x 2.6 (EN 10210-2)
MASS = 500.0              # kg, hoist load
GRAVITY = 9.81            # m/s²
PANEL = 500.0             # mm
PANELS = 4
TIP = 2 * PANELS + 1      # index of B4 (node 10)
IPE_DEFLECTION = 4.73     # mm, IPE 180 arm
ZERO_FORCE = 0.5          # N, below this a force is shown as 0
SINGULAR_RATIO = 1e-12    # pivot below this share of the largest term


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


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


def bar_data(start, end):
    """Length, axial stiffness (N/mm) and w = (-c, -s, c, s) of a bar."""
    dx, dy = end[0] - start[0], end[1] - start[1]
    length = math.hypot(dx, dy)
    cos_a, sin_a = dx / length, dy / length
    return length, E_MOD * AREA / length, [-cos_a, -sin_a, cos_a, sin_a]


def bar_dofs(i, j):
    """Global dofs (u_i, v_i, u_j, v_j) of the bar from node i to node j."""
    return [2 * i, 2 * i + 1, 2 * j, 2 * j + 1]


def assemble(nodes, elements):
    """Global stiffness matrix [K] = sum of k w w^T at the bar dofs."""
    size = 2 * len(nodes)
    k_glob = [[0.0] * size for _ in range(size)]
    for i, j in elements:
        _, stiffness, w = bar_data(nodes[i], nodes[j])
        dofs = bar_dofs(i, j)
        for row in range(4):
            for col in range(4):
                k_glob[dofs[row]][dofs[col]] += stiffness * w[row] * w[col]
    return k_glob


def shown(value):
    """Round-off residue (a few 1e-12 N) printed as 0."""
    return 0.0 if abs(value) < ZERO_FORCE else value


# nodes: H_k is index 2k, B_k is index 2k + 1 (node numbers 2k+1, 2k+2)
nodes = []
node_names = []
for k in range(PANELS + 1):
    nodes += [(k * PANEL, PANEL), (k * PANEL, 0.0)]
    node_names += [f"H{k}", f"B{k}"]
top_chords = [(2 * k, 2 * k + 2) for k in range(PANELS)]
bottom_chords = [(2 * k + 1, 2 * k + 3) for k in range(PANELS)]
posts = [(2 * k, 2 * k + 1) for k in range(1, PANELS + 1)]
diagonals = [(2 * k, 2 * k + 3) for k in range(PANELS)]
elements = top_chords + bottom_chords + posts + diagonals
fixed = [0, 1, 2, 3]                  # u, v of H0 and B0
loads = [0.0] * (2 * len(nodes))
loads[2 * TIP + 1] = -MASS * GRAVITY  # v of B4

# assemble, remove the fixed dofs, solve [K_LL]{U_L} = {F_L}
k_glob = assemble(nodes, elements)
free = [d for d in range(len(loads)) if d not in fixed]
k_ll = [[k_glob[row][col] for col in free] for row in free]
u_free = solve_gauss(k_ll, [loads[d] for d in free])
disp = [0.0] * len(loads)
for dof, value in zip(free, u_free):
    disp[dof] = value

# axial force N = k [c (uj - ui) + s (vj - vi)] = k w . u
for number, (i, j) in enumerate(elements, start=1):
    _, stiffness, w = bar_data(nodes[i], nodes[j])
    stretch = sum(wa * disp[d] for wa, d in zip(w, bar_dofs(i, j)))
    name = node_names[i] + node_names[j]
    print(f"élément {number} {name} : N = {fr(shown(stiffness * stretch))} N")
# reactions: rows of the fixed dofs, {R} = [K]{U} - {F}
for dof in fixed:
    reaction = sum(k_glob[dof][col] * disp[col]
                   for col in range(len(loads))) - loads[dof]
    direction = "uv"[dof % 2]
    print(f"réaction {direction} de {node_names[dof // 2]} : "
          f"{fr(shown(reaction))} N")

tip_u, tip_v = disp[2 * TIP], disp[2 * TIP + 1]
print(f"B4 : u = {fr(tip_u, 3)} mm, v = {fr(tip_v, 3)} mm")
# Castigliano: n = N / F from the method of joints, in element order
unit_forces = ([3, 2, 1, 0] + [-4, -3, -2, -1] + [-1, -1, -1, 0]
               + [math.sqrt(2)] * PANELS)
sum_n2l = sum(n ** 2 * bar_data(nodes[i], nodes[j])[0]
              for n, (i, j) in zip(unit_forces, elements))
castigliano = MASS * GRAVITY * sum_n2l / (E_MOD * AREA)
gap = abs(-tip_v - castigliano) / castigliano * 100
print(f"Castigliano : {fr(castigliano, 3)} mm, écart = {fr(gap, 2)} %")
print(f"IPE 180 / treillis = {fr(IPE_DEFLECTION / -tip_v, 2)}")
```

![Exercice 6, résultats exacts du calcul par éléments finis : 1. bras initial en tirets gris et bras déformé en couleur, déplacements multipliés par 100 ; barres tendues en bleu, comprimées en rouge, à effort nul en gris ; le nœud 10 (B4) descend de 1,783 mm et part de 0,306 mm vers le poteau. 2. Flèche du bout du bras : 1,783 mm par éléments finis, 1,783 mm par Castigliano (écart 0 %), contre 4,73 mm pour le bras plein IPE 180](img/efb-ex3-deformee.svg)

**Sur le graphe.**

- **Panneau 1, membrure haute bleue.** Tendue, elle s'allonge : le nœud $H_4$ part de 0,183 mm vers la droite.
- **Panneau 1, membrure basse rouge.** Comprimée, elle raccourcit : $B_4$ recule de 0,306 mm ; le bras tourne et fléchit comme une console.
- **Panneau 1, barres grises.** $H_3H_4$ et $H_4B_4$, à effort nul, ne changent pas de longueur.
- **Panneau 2.** Éléments finis et Castigliano donnent la même barre, 1,783 mm ; l'IPE 180 descend de 4,73 mm.
- **Interprétation.** Les membrures, écartées de 500 mm, portent la flexion avec un grand bras de levier : le treillis est raide pour sa masse.

**Décision : le bras en treillis de tubes 40 × 40 × 2,6 descend de 1,78 mm sous 500 kg, moins que les 8 mm admis pour cette potence. Le modèle à 16 éléments de barre est exact sous ses hypothèses et sert de référence au modèle en poutres.**

## Exercice 7 — Le nœud aux trois tiges près du four (exercice pivot : charge, dilatation et flambement)

**Difficulté : 5/5**

**Énoncé.** On reprend le nœud 4 de l'exercice 3, tenu au plafond par trois tiges rondes de 16 mm en acier S235.

- **Nœuds**, en mm. 1 (0 ; 0), 2 (1 000 ; 0) et 3 (2 000 ; 0) articulés au plafond ; 4 (1 000 ; −1 000).
- **Matériau.** $E = 210\,000$ MPa et $\alpha = 12 \times 10^{-6}$ K⁻¹.
- **Charge.** $F = 4\,905$ N vers le bas au nœud 4.

Un four est installé à côté de la tige verticale (élément 2, du nœud 2 au nœud 4). Elle s'échauffe de $\Delta T = 30$ K, les deux tiges inclinées restent froides.

1. Calculer la force nodale équivalente à la dilatation de l'élément 2, puis le déplacement $v_4$ sous la charge et la dilatation réunies.
2. Calculer les efforts dans les trois tiges. Que devient la tige du milieu ?
3. Vérifier la tige du milieu au flambement par Euler. Quel échauffement la fait flamber ?

![Exercice 7 : le nœud aux trois tiges à l'échelle : nœuds 1, 2, 3 articulés au plafond, à 1 000 mm l'un de l'autre ; nœud 4 à 1 000 mm sous le nœud 2, portant F = 4 905 N vers le bas ; tiges Ø 16 mm, éléments 1 et 3 inclinés à 45° (froids, bleus), élément 2 vertical chauffé de 30 K par un four (rouge)](img/efb-four-montage.svg)

**Rappel.** [Dilatation thermique](../../physique/fil-6-thermique/dilatation-thermique.md) : une tige libre de longueur $\ell$ qui s'échauffe de $\Delta T$ s'allonge de $\alpha\,\ell\,\Delta T$ sans contrainte. Seule la part de l'allongement qui n'est pas thermique crée un effort : $N = (E S/\ell)\,(\Delta\ell - \alpha\,\ell\,\Delta T)$.

**Rappel.** [Flambement](../fil-4-stabilite-energie/flambement.md) : une barre articulée à ses deux bouts, comprimée, flambe sous la charge critique d'Euler $P_{cr} = \pi^2 E I/L_f^2$, avec $L_f = \ell$. La formule est valable si son élancement dépasse $\lambda_{\lim} \approx 93{,}9$ pour le S235.

**Solution**

1. **Déplacement.** $F_{th} = E S\,\alpha\,\Delta T \approx 15\,200$ N, vers le bas au nœud 4 ; $K = k_2 + 2 \times 0{,}5\,k_1 \approx 72\,079$ N/mm, d'où $v_4 \approx -0{,}2789$ mm.
2. **Efforts.** $N_1 = N_3 \approx +5\,889$ N ; $N_2 \approx -3\,423$ N : la tige du milieu, gênée dans sa dilatation, est maintenant comprimée.
3. **Flambement.** $I \approx 3\,217$ mm⁴, $\lambda = 250$, $P_{cr} \approx 6\,668$ N : marge 1,95 à 30 K. La tige flambe dès $\Delta T \approx 45{,}5$ K.

**Décision : à 30 K, la tige du milieu est comprimée à 3 423 N, avec une marge de 1,95 seulement au flambement. À 45,5 K, elle flambe. On pose un écran thermique entre le four et la tige, ou l'on remplace cette tige par un rond de 20 mm.**

::: demonstration

**Données.** $d = 16$ mm ; $\ell_2 = 1\,000$ mm ; $\ell_1 = \ell_3 \approx 1\,414{,}2$ mm ; $E = 210\,000$ MPa ; $\alpha = 12 \times 10^{-6}$ K⁻¹ ; $\Delta T = 30$ K sur l'élément 2 ; $F = 4\,905$ N ; $u_4 = 0$ par symétrie.

**On cherche.** Le déplacement $v_4$, les efforts $N_1$, $N_2$, $N_3$, la charge critique de la tige du milieu et l'échauffement limite.

**Raisonnement.** Démonstration directe : la dilatation devient une force nodale équivalente, et l'on résout le système réduit. On retire la part thermique de l'allongement pour trouver les efforts, puis on compare la compression à la charge d'Euler.

:::: calcul La tige chauffée du nœud 4
- [3] La dilatation empêchée équivaut à une force $F_{th} = E S\,\alpha\,\Delta T$ appliquée aux nœuds de l'élément, dans le sens de son allongement libre. L'élément 2 descend du nœud 2 au nœud 4 : au nœud 4, $F_{th}$ pousse vers le bas, comme $F$.
- [3] Ligne de $v_4$ : la tige verticale apporte $k_2$, chaque tige à 45° apporte $s^2 k_1 = k_1/2$.

  $$(k_2 + k_1)\,v_4 = -(F + F_{th})$$

- [4] On retire la part thermique de l'allongement de la tige du milieu, qui vaut $|v_4|$. Pour une tige inclinée, on projette $|v_4|$ sur son axe.

  $$N_2 = k_2\,(|v_4| - \alpha\,\ell_2\,\Delta T) \qquad N_1 = N_3 = k_1\,\frac{\sqrt{2}}{2}\,|v_4|$$

- [4] On remplace $|v_4|$ et $F_{th} = k_2\,\alpha\,\ell_2\,\Delta T$. L'effort de la tige du milieu baisse en ligne droite quand $\Delta T$ augmente :

  $$N_2 = \frac{k_2\,F}{k_1 + k_2} - \frac{k_1\,k_2}{k_1 + k_2}\,\alpha\,\ell_2\,\Delta T$$

- [3] Charge critique d'Euler de cette tige, articulée aux deux bouts, avec $I = \pi d^4/64$ :

  $$P_{cr} = \frac{\pi^2 E I}{\ell_2^2}$$

- [2] Raideurs et force : $k_2 \approx 42\,223$ N/mm, $k_1 \approx 29\,856$ N/mm, $F_{th} = 210\,000 \times 201{,}1 \times 12 \times 10^{-6} \times 30 \approx 15\,200$ N.
- [2] Déplacement : $v_4 = -(4\,905 + 15\,200)/72\,079 \approx -0{,}2789$ mm.
- [2] Efforts : $N_2 = 42\,223 \times (0{,}2789 - 0{,}360) \approx -3\,423$ N et $N_1 = 29\,856 \times 0{,}7071 \times 0{,}2789 \approx 5\,889$ N. Contrôle : $2 \times 0{,}7071 \times 5\,889 - 3\,423 \approx 4\,905$ N.
- [2] Flambement : $I \approx 3\,217$ mm⁴, $P_{cr} \approx 6\,668$ N. L'élancement $\ell_2/(d/4) = 250$ dépasse 93,9 : Euler s'applique. Marge : $6\,668/3\,423 \approx 1{,}95$.
- [2] La baisse vaut $209{,}9$ N par kelvin, à partir de 2 873 N à froid.
- [1] Résultat, échauffement qui amène $N_2$ à $-P_{cr}$ :

  $$\Delta T_{\lim} = \frac{2\,873 + 6\,668}{209{,}9} \approx 45{,}5 \text{ K}$$

::::

**Conclusion.** Chauffée de 30 K, la tige du milieu ne porte plus la charge. Les tiges inclinées la reprennent, 5 889 N chacune, et empêchent la tige chaude de s'allonger : elle est comprimée à 3 423 N. Elle flambe quand l'échauffement atteint 45,5 K.

**Source.** [Nam-Ho Kim, *Direct Method: Springs, Bars and Truss Elements*, université de Floride, p. 66 à 68](https://www.mae.ufl.edu/nkim/IntroFEA/Chapter1.pdf) pour la force nodale thermique, sur un nœud à trois barres.

:::

```python run
import math

YOUNG = 210000.0          # MPa
EXPANSION = 12e-6         # 1/K, steel
DIAMETER = 16.0           # mm
LOAD = 4905.0             # N, downwards at node 4
HEATING = 30.0            # K, on element 2 only
SLENDERNESS_LIMIT = 93.9  # S235, Euler limit
NODES = {1: (0.0, 0.0), 2: (1000.0, 0.0), 3: (2000.0, 0.0),
         4: (1000.0, -1000.0)}
ELEMENTS = [(1, 4, 0.0), (2, 4, HEATING), (3, 4, 0.0)]   # i, j, heating


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


area = math.pi * DIAMETER ** 2 / 4
inertia = math.pi * DIAMETER ** 4 / 64


def element(i, j):
    dx = NODES[j][0] - NODES[i][0]
    dy = NODES[j][1] - NODES[i][1]
    length = math.hypot(dx, dy)
    return dx / length, dy / length, length


def solve(heating_of_middle):
    """Only v4 is free (u4 = 0 by symmetry): one equation K v4 = F_v."""
    stiffness, force = 0.0, -LOAD
    for i, j, heat in ELEMENTS:
        heat = heating_of_middle if heat else 0.0
        c, s, length = element(i, j)
        k = YOUNG * area / length
        stiffness += s * s * k
        # thermal nodal force at node j
        force += YOUNG * area * EXPANSION * heat * s
    v4 = force / stiffness
    forces = []
    for i, j, heat in ELEMENTS:
        heat = heating_of_middle if heat else 0.0
        c, s, length = element(i, j)
        elastic = s * v4 - EXPANSION * length * heat
        forces.append(YOUNG * area / length * elastic)
    return v4, forces


v4, (n1, n2, n3) = solve(HEATING)
middle_length = element(2, 4)[2]
critical = math.pi ** 2 * YOUNG * inertia / middle_length ** 2
slenderness = middle_length / (DIAMETER / 4)
cold_force = solve(0.0)[1][1]
drop_per_kelvin = (solve(0.0)[1][1] - solve(1.0)[1][1])
limit = (cold_force + critical) / drop_per_kelvin
print(f"v4 = {fr(v4, 4)} mm")
print(f"N1 = N3 = {fr(n1)} N, N2 = {fr(n2)} N"
      f" (à froid : {fr(cold_force)} N)")
print(f"Pcr = {fr(critical)} N, marge = {fr(critical / -n2, 2)}")
print(f"élancement = {fr(slenderness)} > {fr(SLENDERNESS_LIMIT, 1)}")
print(f"baisse de N2 = {fr(drop_per_kelvin, 1)} N/K,"
      f" échauffement limite = {fr(limit, 1)} K")
```

![Exercice 7 : graphes exacts des efforts normaux (N) en fonction de l'échauffement ΔT (K) de la tige du milieu, de 0 à 50 K : tige du milieu (rouge) de +2 873 N à froid, en baisse de 209,9 N/K, nulle vers 13,7 K, −3 423 N à 30 K ; tiges inclinées (bleu) de +1 437 N à froid à +5 889 N à 30 K ; limite de flambement −6 668 N (tirets) atteinte à ΔT = 45,5 K](img/efb-four-efforts.svg)

**Sur le graphe.**

- **Droite rouge.** La tige du milieu perd 209,9 N par kelvin : tendue à froid, elle passe en compression vers 13,7 K.
- **Droite bleue.** Les tiges inclinées reprennent la charge et montent à 5 889 N à 30 K.
- **Tirets.** La limite d'Euler, −6 668 N, est atteinte à 45,5 K.
- **Interprétation.** Une barre chauffée que ses voisines empêchent de s'allonger peut passer en compression, même sous une charge qui la tirait. Ici, la dilatation la fait flamber, pas la charge.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une barre de raideur 100 000 N/mm est bloquée à un bout et tirée par 5 000 N à l'autre. De combien s'allonge-t-elle ?
2. Un treillis plan a 5 nœuds, dont 2 sont articulés sur un mur. Combien reste-t-il de déplacements inconnus ?
3. Une barre est verticale. Quels déplacements de ses nœuds ne créent aucun effort dans cette barre ?
4. Les deux nœuds d'une barre avancent de 0,2 mm dans l'axe de la barre. Quel est l'effort normal ?
5. Cette question vient du cours sur les treillis plans. Un treillis a 5 nœuds, 7 barres et 3 inconnues d'appui. Est-il isostatique ?

**Solution**

1. **0,05 mm.** On divise la force par la raideur. À revoir : [Une barre est un ressort](#une-barre-est-un-ressort).
2. **Six.** Dix ddl, moins quatre bloqués. À revoir : [Conditions aux limites](#conditions-aux-limites-deplacements-et-reactions).
3. **Les déplacements horizontaux.** Ils font tourner la barre sans l'allonger. À revoir : [Passage au repère global](#passage-au-repere-global).
4. **Zéro.** La barre se déplace en bloc, sa longueur ne change pas. À revoir : [Effort normal et contrainte](#effort-normal-et-contrainte-dans-chaque-barre).
5. **Oui.** Il y a 10 inconnues pour 10 équations d'équilibre. À revoir : [Isostatisme d'un treillis plan](../fil-4-stabilite-energie/treillis-plans.md#isostatisme-d-un-treillis-plan).

## L'essentiel

- Les inconnues des éléments finis sont les déplacements des nœuds ; on en déduit ensuite les efforts.
  - $\boldsymbol{[K]\{U\} = \{F\}}$
- Une barre articulée est un ressort axial, de matrice locale 2 × 2 :
  - $\boldsymbol{[k'] = \frac{E S}{\ell}\begin{bmatrix} 1 & -1 \\ -1 & 1 \end{bmatrix}}$
- En repère global, on passe par les cosinus directeurs $c$ et $s$ de la barre, de $i$ vers $j$ :
  - $\boldsymbol{[k] = [T]^{T}[k'][T]}$
- On assemble en ajoutant chaque terme élémentaire à la ligne et à la colonne de son ddl, puis on supprime les ddl bloqués.
  - $\boldsymbol{[K_{LL}]\{U_L\} = \{F_L\}}$
- On revient à l'effort par l'allongement projeté sur l'axe :
  - $\boldsymbol{N = \frac{E S}{\ell}\left[c\,(u_j - u_i) + s\,(v_j - v_i)\right]}$
- Pour un treillis chargé aux nœuds, l'élément de barre est exact. Il donne les mêmes efforts que la méthode des nœuds et la même flèche que Castigliano.
- Un treillis hyperstatique se calcule par la même méthode.
- Une tige chauffée et empêchée de s'allonger se comprime : il faut vérifier son flambement.
- Bras en treillis de tubes 40 × 40 × 2,6 : son bout descend de 1,78 mm sous 500 kg.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Écrire la raideur d'une barre | $k = E S/\ell$, matrice locale 2 × 2 | Les formules |
| Passer en repère global | $c$, $s$ de $i$ vers $j$ ; $[k] = [T]^{T}[k'][T]$ | Les formules |
| Assembler la structure | tableau de localisation, $K_{pq} = \sum_e k^e_{pq}$ | Exemple travaillé |
| Imposer les appuis | supprimer lignes et colonnes des ddl bloqués | Exemple travaillé |
| Résoudre | Cramer à la main (2 × 2), élimination de Gauss en Python | Exercice 6 |
| Trouver les efforts | $N = (E S/\ell)[c\,\Delta u + s\,\Delta v]$, $\sigma = N/S$ | Exemple travaillé |
| Trouver les réactions | $\{R\} = [K_{AL}]\{U_L\} - \{F_A^{\text{ch}}\}$ | Exercice 6 |
| Calculer un treillis hyperstatique | même démarche, sans équation de compatibilité | Exercice 3 |
| Vérifier un déplacement | Castigliano, $\delta = (F/ES)\sum n^2 \ell$ | Exercice 6 |
| Voir une barre comme un ressort | $k = E S/\ell$, $u_2 = F/k$ | Exercice 1 |
| Calculer une barre entre deux appuis | bloquer deux ddl, $N_1/N_2 = \ell_2/\ell_1$ | Exercice 4 |
| Résoudre un nœud à deux barres inclinées | bloc $2 \times 2$ en $c^2 k$, $c s\,k$, $s^2 k$, Cramer | Exercice 5 |
| Ajouter une dilatation | force nodale $E S\,\alpha\,\Delta T$, $N = k(\Delta\ell - \alpha\,\ell\,\Delta T)$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Nam-Ho Kim, *Direct Method: Springs, Bars and Truss Elements*, université de Floride (PDF, en anglais)](https://www.mae.ufl.edu/nkim/IntroFEA/Chapter1.pdf) : barre, assemblage, repère global, réactions, dilatation.
- [Mark Austin, *Direct Stiffness Method*, université du Maryland (PDF, en anglais)](https://terpconnect.umd.edu/~austin/ence353.d/lecture-material2026/direct-stiffness-method.pdf) : la même méthode, avec trois treillis calculés pas à pas.
- [code_aster (EDF), élément de barre, document R3.08.01 (en anglais)](https://docaster-en-codeaster-doc-4113bb35b8213385c636b94f1536856d7f617.gitlab.io/manuals/man_r/r3/r3.08.01/_l_ment_de_barre.html) : l'élément de barre d'un logiciel de calcul.
- [Table de profils creux EN 10210-2 (AmesWeb)](https://amesweb.info/Profiles/Square-Hollow-Section-Dimensions-Table.aspx) : section et masse du tube 40 × 40 × 2,6.

## Vidéos et liens

- [Vidéo — Frederic Bruyere : éléments finis, treillis, cours](https://www.youtube.com/watch?v=MZBFvsaVLj4)
- [Vidéo — Frederic Bruyere : éléments finis, treillis, application](https://www.youtube.com/watch?v=0E_Z13r4Ko8)
- [Master Mécanique, fiche nationale RNCP38682 (France compétences)](https://www.francecompetences.fr/recherche/rncp/38682/)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
