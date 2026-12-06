---
titre: Algèbre linéaire (F212) : résoudre, inverser, trouver les bonnes directions
niveau: avance
classe: BAC+1
tags: [but-gmp, F212, matrices, systèmes linéaires, déterminant, inverse, diagonalisation, RDM]
ordre: 9
resume: Une matrice transforme des vecteurs. Résoudre l'équilibre d'une plaque sur trois appuis, savoir quand un système a une seule solution (déterminant), puis diagonaliser pour trouver les contraintes principales dans un arbre en flexion et torsion.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Fiche PPN : F212 (S2)** · **Vient de** : [matrices et rotations](matrices-rotations.md) · [changement de base](changement-de-base-complexes.md) · [géométrie de l'espace](geometrie-espace.md) · second degré (fil 1) · **Sert à** : [torseurs et statique](torseurs-statique.md), fonctions de plusieurs variables (F311), courbes (F411), RDM

# Ce que la notion représente

## Une matrice est une machine à transformer les vecteurs

Une **matrice** est un tableau de nombres. Ce tableau n'est pas là pour être joli : il décrit une **transformation**. On lui donne un vecteur, elle en rend un autre. La matrice de rotation du cours précédent faisait tourner les flèches ; d'autres matrices les étirent, les écrasent, les penchent.

Ces transformations sont dites **linéaires** : doubler l'entrée double la sortie, et la sortie d'une somme est la somme des sorties. C'est exactement le comportement de la plupart des lois de la mécanique tant qu'on reste dans le domaine élastique : deux fois plus de charge, deux fois plus de réaction, deux fois plus de contrainte.

## Un système d'équations est une matrice qu'on fait marcher à l'envers

Quand on écrit l'équilibre d'une pièce, on obtient plusieurs équations qui relient les inconnues (les réactions d'appui) aux données (les charges). Rangées dans un tableau, ces équations deviennent

$$A\,\vec{x} = \vec{b}$$

$\vec{x}$ regroupe les inconnues, $\vec{b}$ les données, et $A$ les coefficients qui viennent de la géométrie (bras de levier, angles). Résoudre le système, c'est chercher **quel vecteur la machine $A$ transforme en $\vec{b}$** : on fait marcher la machine à l'envers.

## Le déterminant dit si on peut revenir en arrière

Une machine qui **écrase** une direction perd de l'information : deux vecteurs différents peuvent donner le même résultat, et on ne sait plus lequel était au départ. Le **déterminant** mesure ce que la matrice fait aux surfaces (en 2D) ou aux volumes (en 3D) : il les multiplie par $\det A$. Si $\det A = 0$, tout est aplati, on ne peut pas revenir en arrière. Si $\det A \ne 0$, la machine est **inversible** et le système a **une seule** solution.

En mécanique, un déterminant nul n'est jamais un hasard : il signale un système **hyperstatique** (trop d'appuis pour les équations disponibles) ou une liaison mal modélisée.

## Diagonaliser, c'est trouver le bon repère

Certaines directions sont spéciales : la matrice ne les fait pas tourner, elle se contente de les **allonger** (ou de les raccourcir, ou de les retourner). Ce sont les **vecteurs propres**, et le coefficient d'allongement est la **valeur propre** $\lambda$. Si on prend ces directions comme repère, la matrice devient **diagonale** : chaque axe est seulement multiplié par son $\lambda$, sans mélange entre les axes. Tous les calculs deviennent simples.

```mermaid
flowchart TB
    A["Matrice A<br/>transforme<br/>les vecteurs"] --> Q1["Peut-on revenir<br/>en arrière ?<br/>det A ≠ 0"]
    A --> Q2["Quel vecteur<br/>donne b ?<br/>x = A⁻¹·b"]
    A --> Q3["Quelles directions<br/>sont seulement<br/>allongées ?"]
    Q3 --> D["Diagonaliser<br/>A = P·D·P⁻¹"]
```

> **À retenir** : $\det A \ne 0$ veut dire « la machine n'écrase rien », donc on peut l'inverser et le système a **une seule** solution. Diagonaliser, c'est trouver **le repère où la matrice ne fait qu'allonger**.

# Les formules

**Produit d'une matrice par un vecteur.** Chaque ligne de la matrice se combine avec le vecteur : on multiplie terme à terme et on additionne.

$$\begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} ax + by \\ cx + dy \end{pmatrix}$$

**Produit de deux matrices.** C'est enchaîner deux transformations : $AB$ applique d'abord $B$, puis $A$. La case $(i, j)$ du résultat combine la ligne $i$ de $A$ avec la colonne $j$ de $B$ :

$$(AB)_{ij} = \sum_k a_{ik}\,b_{kj}$$

**Déterminant et inverse d'une matrice $2 \times 2$.** On divise par le déterminant, ce qui explique pourquoi il ne doit pas être nul :

$$\det\begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc \qquad \begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \frac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$$

**Déterminant $3 \times 3$**, en développant selon la première ligne (signes alternés $+, -, +$) :

$$\det A = a_{11}\begin{vmatrix} a_{22} & a_{23} \\ a_{32} & a_{33} \end{vmatrix} - a_{12}\begin{vmatrix} a_{21} & a_{23} \\ a_{31} & a_{33} \end{vmatrix} + a_{13}\begin{vmatrix} a_{21} & a_{22} \\ a_{31} & a_{32} \end{vmatrix}$$

**Système linéaire.** Si $\det A \ne 0$ :

$$A\,\vec{x} = \vec{b} \iff \vec{x} = A^{-1}\,\vec{b}$$

En $3 \times 3$ et au-delà, calculer $A^{-1}$ est long. On résout plutôt par le **pivot de Gauss** : on combine les lignes pour faire apparaître des zéros sous la diagonale, puis on remonte en trouvant une inconnue à la fois. Les combinaisons de lignes ne changent pas les solutions, parce qu'on ajoute des équations vraies à des équations vraies.

**Valeurs et vecteurs propres.** On cherche $\vec{v} \ne \vec{0}$ tel que $A\,\vec{v} = \lambda\,\vec{v}$. Cela revient à dire que $A - \lambda I$ écrase la direction de $\vec{v}$, donc :

$$\det(A - \lambda I) = 0 \qquad A = P\,D\,P^{-1} \qquad A^n = P\,D^n\,P^{-1}$$

$D$ est diagonale (les $\lambda$), et les colonnes de $P$ sont les vecteurs propres. Pour une matrice $2 \times 2$, l'équation $\det(A - \lambda I) = 0$ est un **second degré**.

**Ce que cela représente.** Le dessin suit une seule matrice, $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, à travers les trois formules.

- **Le produit** (panneau 1). Avec le vecteur $\vec{e}_1 = (1 \,; 0)$, la formule donne $(2 \times 1 + 1 \times 0 \,;\, 1 \times 1 + 2 \times 0) = (2 \,; 1)$ : la première colonne de $A$. De même, $A\,\vec{e}_2 = (1 \,; 2)$, la deuxième colonne. Les colonnes d'une matrice sont donc les **images des flèches de base** ; tout le reste s'en déduit, puisque $(x \,; y) = x\,\vec{e}_1 + y\,\vec{e}_2$.
- **Le déterminant** (panneau 2). Le carré construit sur $\vec{e}_1$ et $\vec{e}_2$, d'aire 1, devient le parallélogramme construit sur $(2 \,; 1)$ et $(1 \,; 2)$. Son aire est le déterminant, $2 \times 2 - 1 \times 1 = 3$ : la matrice multiplie toutes les aires par 3. Un déterminant nul écraserait le parallélogramme sur une droite, et l'on ne pourrait plus revenir en arrière : c'est pour cela que l'inverse divise par $\det A$.
- **Les valeurs propres** (panneau 3). L'équation $\det(A - \lambda I) = (2 - \lambda)^2 - 1 = 0$ donne $\lambda = 3$ ou $\lambda = 1$. Pour $\vec{v}_1 = (1 \,; 1)$, $A\,\vec{v}_1 = (3 \,; 3) = 3\,\vec{v}_1$ : même direction, trois fois plus long. Pour $\vec{v}_2 = (1 \,; -1)$, $A\,\vec{v}_2 = (2 - 1 \,;\, 1 - 2) = (1 \,; -1)$ : inchangé. Les autres flèches tournent, comme $\vec{e}_1$ qui part en $(2 \,; 1)$. Le produit des valeurs propres redonne l'aire, $3 \times 1 = 3 = \det A$.

![Matrice A = (2 1 ; 1 2). 1. Les colonnes sont les images de e₁ et e₂ : (2 ; 1) et (1 ; 2). 2. Le carré unité devient un parallélogramme d'aire det A = 3. 3. Directions propres : (1 ; 1) allongé ×3, (1 ; −1) inchangé, e₁ tourne](img/algebre-lineaire-formules.svg)

| Notion | Signification | Exemple GMP |
|---|---|---|
| $A\vec{x} = \vec{b}$ | inconnues liées par des équations | réactions d'appui (PFS) |
| $\det A = 0$ | la machine écrase une direction | système hyperstatique ou mal posé |
| base | flèches pour repérer tout vecteur | repère pièce, repère machine |
| vecteur propre | direction seulement allongée | directions principales des contraintes |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    V["Vecteurs, repères<br/>(lycée)"] --> M["Matrices, rotations<br/>(Tle)"]
    M --> A["Algèbre linéaire<br/>F212 (BUT)"]
    S["Second degré<br/>(fil 1)"] --> A
    A --> T["Torseurs, PFS<br/>systèmes d'équilibre"]
    A --> R["RDM<br/>contraintes principales"]
    A --> F["F311, F411<br/>plusieurs variables"]
```

Le cours sur les rotations faisait tourner des vecteurs avec une matrice. Ici, on se sert des matrices dans les deux autres sens : **retrouver les inconnues** d'un équilibre, et **choisir le repère** où le calcul devient simple. Le second degré revient même : pour une matrice $2 \times 2$, l'équation des valeurs propres est un trinôme, avec son discriminant.

# Exemple travaillé

**Une plaque posée sur trois appuis.** Une plaque horizontale repose sur trois appuis ponctuels A, B et C. Une charge de 900 N (machine, poids propre) s'exerce au point G. On cherche ce que chaque appui doit supporter, pour le choisir et pour vérifier que la plaque ne bascule pas.

![Vue de dessus de la plaque : appuis A (0 ; 0), B (3 ; 1) et C (1 ; 2), charge F = 900 N au point G (1,4 ; 1)](img/algebre-lineaire-plaque.svg)

Chaque appui exerce une force verticale vers le haut, $R_A$, $R_B$ et $R_C$. Le principe fondamental de la statique (PFS) donne trois équations :

1. **Forces verticales** : les appuis portent toute la charge.

   $$R_A + R_B + R_C = 900$$

2. **Moments autour de l'axe $y$** : chaque force tourne avec un bras de levier égal à son abscisse $x$. Les moments des réactions équilibrent celui de la charge.

   $$0 \cdot R_A + 3\,R_B + 1 \cdot R_C = 1{,}4 \times 900 = 1\,260$$

3. **Moments autour de l'axe $x$** : cette fois, le bras de levier est l'ordonnée $y$.

   $$0 \cdot R_A + 1 \cdot R_B + 2\,R_C = 1 \times 900 = 900$$

Sous forme matricielle, les coefficients viennent tout droit des coordonnées des appuis :

$$\underbrace{\begin{pmatrix} 1 & 1 & 1 \\ 0 & 3 & 1 \\ 0 & 1 & 2 \end{pmatrix}}_{A} \begin{pmatrix} R_A \\ R_B \\ R_C \end{pmatrix} = \begin{pmatrix} 900 \\ 1\,260 \\ 900 \end{pmatrix}$$

**Étape 1, une seule solution ?** On développe selon la première colonne, qui n'a qu'un terme non nul :

$$\det A = 1 \times (3 \times 2 - 1 \times 1) = 5 \ne 0$$

Le système a une seule solution : trois appuis non alignés suffisent pour une plaque, la statique la détermine entièrement (elle est **isostatique**).

**Étape 2, le pivot.** La première colonne a déjà des zéros sous la diagonale. Il reste à éliminer $R_B$ de la troisième ligne : $L_3 \leftarrow 3L_3 - L_2$.

$$3 \times (R_B + 2R_C) - (3R_B + R_C) = 3 \times 900 - 1\,260 \iff 5\,R_C = 1\,440$$

**Étape 3, remonter** une inconnue à la fois :

$$R_C = 288 \text{ N} \qquad R_B = \frac{1\,260 - 288}{3} = 324 \text{ N} \qquad R_A = 900 - 324 - 288 = 288 \text{ N}$$

**Étape 4, vérifier et interpréter.** $3 \times 324 + 288 = 1\,260$ ✓ et $324 + 2 \times 288 = 900$ ✓. Les trois réactions sont **positives** : chaque appui pousse vers le haut, la plaque est stable. Ce n'est pas un hasard, G est **à l'intérieur** du triangle ABC (en pointillés). Si on déplaçait la charge hors du triangle, une réaction deviendrait négative : l'appui devrait **tirer** la plaque vers le bas, ce qu'un simple appui ne sait pas faire, et la plaque basculerait.

**Le graphe des réactions.** Pour voir exactement où se trouve la limite, on garde la charge sur la droite $y = 1$ et on la fait glisser : son abscisse $x$ devient une variable. Seul le second membre change, $(900 \,;\, 900\,x \,;\, 900)$. On refait le pivot avec $x$ à la place de 1,4 :

$$5\,R_C = 3 \times 900 - 900\,x \qquad \text{donc} \qquad R_C = 540 - 180\,x$$

$$R_B = 900 - 2\,R_C = -180 + 360\,x \qquad R_A = 900 - R_B - R_C = 540 - 180\,x$$

Les trois réactions sont des **fonctions affines** de $x$ : on les trace.

![Graphe des réactions en fonction de l'abscisse x de la charge : la droite orange RA = RC = 540 − 180x descend, la droite bleue RB = −180 + 360x monte ; elles valent 288 et 324 en x = 1,4 ; zone verte entre x = 0,5 et x = 3 où tout est positif](img/algebre-lineaire-graphe-ex.svg)

**Sur le graphe.** La droite bleue $R_B$ coupe l'axe quand $-180 + 360\,x = 0$, soit

$$x = \frac{180}{360} = 0{,}5$$

La droite orange coupe l'axe quand $540 - 180\,x = 0$, soit

$$x = \frac{540}{180} = 3$$

Entre les deux (zone verte), toutes les réactions sont positives. Le trait pointillé en $x = 1{,}4$ retrouve nos valeurs : $540 - 180 \times 1{,}4 = 288$ et $-180 + 360 \times 1{,}4 = 324$. Les bornes 0,5 et 3 ne sont pas quelconques : à la hauteur $y = 1$, le côté AC du triangle passe par $x = 0{,}5$ (milieu de A (0 ; 0) et C (1 ; 2)) et le sommet B est en $x = 3$. Le graphe dit la même chose que le dessin : stable tant que G reste dans le triangle.

# Pièges classiques

> **Piège classique** : croire que $AB = BA$. Le produit de matrices ne commute pas : enchaîner deux transformations dépend de l'ordre. Tourner une pièce de 90° autour de $x$ puis de $y$ ne donne pas la même position que l'inverse, il suffit d'essayer avec une gomme. Garder l'ordre des facteurs, toujours.

> **Piège n°2** : diviser par une matrice. $A\vec{x} = \vec{b}$ ne donne pas $\vec{x} = \vec{b} / A$, mais $\vec{x} = A^{-1}\vec{b}$, et seulement si $\det A \ne 0$. Avec $\det A = 0$, il y a zéro ou une infinité de solutions : en mécanique, c'est le signe d'un système **hyperstatique** ou d'une liaison mal modélisée, et il faut d'autres équations (déformations) pour conclure.

> **Piège n°3** : oublier qu'un vecteur propre est une **direction**. $(3 \,; 1)$ et $(6 \,; 2)$ sont le même vecteur propre. On en choisit un, souvent le plus simple, ou de longueur 1.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Inverse 2 × 2

Résoudre $\begin{cases} 3x + y = 10 \\ 2x + y = 7 \end{cases}$ avec la matrice inverse.

**Solution**

1. **Matrice et déterminant** : on range les coefficients, ligne par ligne.

   $$A = \begin{pmatrix} 3 & 1 \\ 2 & 1 \end{pmatrix} \qquad \det A = 3 \times 1 - 1 \times 2 = 1 \ne 0$$

2. **Inverse** : on échange les termes de la diagonale, on change le signe des deux autres, on divise par le déterminant.

   $$A^{-1} = \frac{1}{1}\begin{pmatrix} 1 & -1 \\ -2 & 3 \end{pmatrix}$$

3. **Solution** :

   $$\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 1 & -1 \\ -2 & 3 \end{pmatrix}\begin{pmatrix} 10 \\ 7 \end{pmatrix} = \begin{pmatrix} 3 \\ 1 \end{pmatrix}$$

   Vérification dans les équations de départ : $9 + 1 = 10$ ✓ et $6 + 1 = 7$ ✓.

![Les deux droites 3x + y = 10 (bleue) et 2x + y = 7 (orange) se coupent au point (3 ; 1)](img/algebre-lineaire-graphe-ex1.svg)

**Sur le graphe.** Chaque équation est une droite : $3x + y = 10$ s'écrit $y = 10 - 3x$ (pente $-3$, coupe l'axe $y$ en 10) et $2x + y = 7$ s'écrit $y = 7 - 2x$ (pente $-2$, coupe l'axe $y$ en 7). La solution du système est le point qui est sur les deux droites à la fois, $(3 \,; 1)$. Le déterminant non nul se voit : les pentes sont différentes, donc les droites ne sont pas parallèles et se coupent en un seul point.

## Exercice 2 — Diagonaliser pour calculer une puissance

Soit $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$. Diagonaliser $A$, puis calculer $A^5$.

Calculer $A^5$ directement demande quatre produits de matrices. Dans le repère des vecteurs propres, il suffit d'élever deux nombres à la puissance 5.

**Solution**

1. **Valeurs propres** : on cherche les $\lambda$ qui rendent $A - \lambda I$ « écrasante ».

   $$\det(A - \lambda I) = (2 - \lambda)^2 - 1 = \lambda^2 - 4\lambda + 3 = 0 \qquad \lambda = 3 \ \text{ou} \ \lambda = 1$$

2. **Vecteurs propres** : pour $\lambda = 3$, $(A - 3I)\vec{v} = \vec{0}$ donne $-x + y = 0$, soit $(1 \,; 1)$. Pour $\lambda = 1$, $x + y = 0$ donne $(1 \,; -1)$. Géométriquement, $A$ étire la diagonale d'un facteur 3 et laisse l'autre diagonale telle quelle.

   $$P = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} \qquad D = \begin{pmatrix} 3 & 0 \\ 0 & 1 \end{pmatrix} \qquad P^{-1} = \frac{1}{2}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$$

3. **Puissance** : $D^5$ se calcule case par case ($3^5 = 243$, $1^5 = 1$).

   $$A^5 = P\,D^5\,P^{-1} = \frac{1}{2}\begin{pmatrix} 243 + 1 & 243 - 1 \\ 243 - 1 & 243 + 1 \end{pmatrix} = \begin{pmatrix} 122 & 121 \\ 121 & 122 \end{pmatrix}$$

   Contrôle avec $n = 1$ : la même formule redonne $\frac{1}{2}\begin{pmatrix} 4 & 2 \\ 2 & 4 \end{pmatrix} = A$ ✓.

![1. Le cercle unité et son image par A, une ellipse ; le vecteur (1 ; 0) devient (2 ; 1). 2. Sur la diagonale (1 ; 1), A multiplie par 3 ; sur la diagonale (1 ; −1), A ne change rien](img/algebre-lineaire-graphe-ex2.svg)

**Sur le graphe.** On applique $A$ à tous les points du cercle de rayon 1 : le point $(\cos t \,;\, \sin t)$ va en $(2\cos t + \sin t \,;\, \cos t + 2\sin t)$, et le cercle devient l'ellipse orange. Par exemple, $(1 \,; 0)$ va en $(2 \times 1 + 0 \,;\, 1 + 0) = (2 \,; 1)$ : la flèche s'allonge **et** tourne. Sur les deux diagonales, en revanche, la flèche garde sa direction : le grand axe de l'ellipse est sur la diagonale $(1 \,; 1)$, à la distance 3 du centre ($\lambda = 3$), le petit axe sur $(1 \,; -1)$, à la distance 1 ($\lambda = 1$). Appliquer $A$ cinq fois multiplie le grand axe par $3^5 = 243$ et laisse le petit à 1 : c'est exactement $D^5$.

## Exercice 3 — Contraintes principales dans un arbre (exercice pivot : RDM)

**Énoncé.** Un arbre de transmission est encastré à gauche. À son extrémité droite, une force $F$ le fait fléchir et un couple $C$ le tord. Au point M, à la surface de l'arbre près de l'encastrement, la RDM donne :

- une contrainte normale de **80 MPa** selon l'axe de l'arbre, due à la flexion (la fibre du dessus est tirée) ;
- une contrainte de cisaillement de **30 MPa**, due à la torsion (les sections glissent les unes sur les autres).

![1. Arbre encastré, chargé par une force F (flexion) et un couple C (torsion), avec le point M à la surface. 2. Élément de matière en M : traction de 80 MPa selon x et cisaillement de 30 MPa. 3. Le même élément tourné de 18,4° : traction de 90 MPa et compression de 10 MPa](img/algebre-lineaire-contraintes.svg)

Dans le repère du dessin, l'état de contraintes en M s'écrit avec une matrice, le **tenseur des contraintes** (MPa) :

$$\sigma = \begin{pmatrix} 80 & 30 \\ 30 & 0 \end{pmatrix}$$

Sur la diagonale, les tractions selon $x$ et $y$ ; hors diagonale, le cisaillement. La matrice est symétrique : le cisaillement est le même sur les deux faces.

1. Trouver les **contraintes principales**, c'est-à-dire les valeurs propres de $\sigma$.
2. Trouver la direction de la plus grande, et l'angle qu'elle fait avec l'axe de l'arbre.
3. Le matériau admet 120 MPa en traction. La pièce tient-elle en ce point ? Que se serait-il passé si on avait regardé seulement le 80 MPa ?

**Solution**

1. **Valeurs propres** : on écrit l'équation caractéristique, un second degré.

   $$\det(\sigma - \lambda I) = (80 - \lambda)(0 - \lambda) - 30^2 = \lambda^2 - 80\lambda - 900 = 0$$

   $$\lambda = \frac{80 \pm \sqrt{6\,400 + 3\,600}}{2} = \frac{80 \pm 100}{2} \qquad \sigma_1 = 90 \text{ MPa} \qquad \sigma_2 = -10 \text{ MPa}$$

   Contrôle rapide : la somme des valeurs propres vaut la trace, $90 + (-10) = 80$ ✓, et leur produit vaut le déterminant, $90 \times (-10) = -900$ ✓.

2. **Direction de $\sigma_1$** : l'angle de 18,4° se calcule en trois temps.

   **Ce qu'on cherche.** La direction principale est celle où la matière est seulement tirée, sans glisser. Dans cette direction, la matrice se contente de **multiplier** le vecteur par 90 : c'est un **vecteur propre** $\vec{v} = (x \,; y)$, qui vérifie

   $$\sigma\,\vec{v} = 90\,\vec{v} \qquad \text{soit} \qquad (\sigma - 90\,I)\,\vec{v} = \vec{0}$$

   **Résoudre le système.** On retire 90 sur la diagonale de $\sigma$ :

   $$\sigma - 90\,I = \begin{pmatrix} 80 - 90 & 30 \\ 30 & 0 - 90 \end{pmatrix} = \begin{pmatrix} -10 & 30 \\ 30 & -90 \end{pmatrix}$$

   La première ligne donne une équation :

   $$-10\,x + 30\,y = 0 \qquad \text{donc} \qquad y = \frac{10}{30}\,x = \frac{x}{3}$$

   La deuxième ligne, $30\,x - 90\,y = 0$, donne la même chose (elle vaut $-3$ fois la première) : c'est normal, puisque 90 est une valeur propre, le système a une infinité de solutions, toutes sur la même droite. On en choisit une simple : $x = 3$, d'où $y = 1$, et le vecteur $\vec{v} = (3 \,; 1)$.

   **Passer du vecteur à l'angle.** Le vecteur $(3 \,; 1)$ avance de 3 selon l'axe de l'arbre et monte de 1. Dans le triangle rectangle qu'il forme avec l'axe $x$, la tangente de l'angle vaut côté opposé sur côté adjacent :

   $$\tan\theta = \frac{1}{3}$$

   $$\theta = \arctan\frac{1}{3} \approx 18{,}4°$$

   La deuxième direction principale, celle de $\sigma_2 = -10$, est **perpendiculaire** à la première, car la matrice est symétrique : c'est le vecteur $(-1 \,; 3)$, à $18{,}4° + 90° = 108{,}4°$ de l'axe.

   **Contrôle avec la formule de RDM.** En résistance des matériaux, on trouve cet angle directement par

   $$\tan 2\theta = \frac{2\,\tau}{\sigma_x - \sigma_y} = \frac{2 \times 30}{80 - 0} = 0{,}75$$

   $$2\theta \approx 36{,}9° \qquad \theta \approx 18{,}4° \;✓$$

   Les deux méthodes donnent le même angle : la formule de RDM n'est que le calcul du vecteur propre, fait une fois pour toutes.

   C'est le dessin 3 : dans un repère tourné de 18,4°, la matrice devient diagonale. Le cisaillement a disparu ; la matière est seulement **tirée** à 90 MPa dans une direction et **comprimée** à 10 MPa dans la direction perpendiculaire.

![1. Parabole p(λ) = λ² − 80λ − 900, qui coupe l'axe en −10 et 90, avec son sommet en λ = 40. 2. Cercle de Mohr de centre 40 et de rayon 50, qui passe par (80 ; 30) et (0 ; −30) et coupe l'axe en −10 et 90 ; angle 2θ = 36,9° au centre](img/algebre-lineaire-graphe-ex3.svg)

**Sur le graphe.** À gauche, la parabole $p(\lambda) = \lambda^2 - 80\lambda - 900$ coupe l'axe exactement aux deux contraintes principales, $-10$ et $90$. Son sommet est au milieu des racines, en

$$\lambda = \frac{-10 + 90}{2} = 40$$

la moitié de la trace $80$. À droite, le **cercle de Mohr**, l'outil graphique de la RDM, montre le même calcul. Son centre est en

$$\frac{\sigma_x + \sigma_y}{2} = \frac{80 + 0}{2} = 40$$

il passe par le point $(\sigma_x \,;\, \tau) = (80 \,; 30)$, donc son rayon vaut

$$R = \sqrt{(80 - 40)^2 + 30^2} = \sqrt{1\,600 + 900} = 50$$

Il coupe l'axe en $40 + 50 = 90$ et $40 - 50 = -10$ : les deux valeurs propres. L'angle au centre entre l'axe et le point $(80 \,; 30)$ vérifie

$$\tan 2\theta = \frac{30}{80 - 40} = 0{,}75$$

c'est l'angle de 36,9°, le double de 18,4°. Sur le cercle, les angles sont doublés ; c'est pour cela que la formule de RDM donne $2\theta$.

3. **Vérification de la pièce** : la plus grande traction vaut 90 MPa, sous les 120 MPa admis. La pièce tient, avec un coefficient de sécurité de $120 / 90 \approx 1{,}3$.

   Regarder seulement le 80 MPa de la flexion aurait **sous-estimé** la contrainte réelle de 10 MPa, soit environ 11 %. La torsion, qui semblait « à part », s'ajoute à la flexion dans la direction inclinée. C'est la raison d'être des contraintes principales : les critères de résistance de la RDM (Tresca, von Mises) se calculent tous à partir de $\sigma_1$ et $\sigma_2$, jamais à partir des valeurs lues dans le repère du dessin.

# Ce qu'il faut retenir

- Une matrice transforme des vecteurs ; un système d'équations s'écrit :
  - $\boldsymbol{A\,\vec{x} = \vec{b}}$
- Une seule solution quand le déterminant n'est pas nul :
  - $\boldsymbol{\det A \ne 0}$
  - $\boldsymbol{\vec{x} = A^{-1}\,\vec{b}}$
- Inverse d'une matrice $2 \times 2$ :
  - $\boldsymbol{\begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \dfrac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}}$
- Diagonaliser, c'est trouver les directions seulement allongées :
  - $\boldsymbol{\det(A - \lambda I) = 0}$
  - $\boldsymbol{A = P\,D\,P^{-1}}$
- Image mentale : la machine qui transforme les flèches, et le repère où elle ne fait qu'étirer.
- En GMP : réactions d'appui (PFS), stabilité d'un appui, changements de repère, contraintes principales en RDM.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Mettre un équilibre en équations | PFS : forces, puis moments autour de chaque axe | Exemple travaillé |
| Savoir si un système a une solution unique | $\det A \ne 0$ | Exemple travaillé |
| Résoudre un système 3 × 3 | pivot de Gauss, puis remonter | Exemple travaillé |
| Résoudre un système 2 × 2 | $\vec{x} = A^{-1}\vec{b}$ | Exercice 1 |
| Calculer une puissance $A^n$ | $P\,D^n\,P^{-1}$ | Exercice 2 |
| Trouver les contraintes principales | valeurs et vecteurs propres de $\sigma$ | Exercice 3 |

# Ressources et liens

- [Yvan Monka — Matrices et systèmes (maths expertes)](https://www.youtube.com/results?search_query=yvan+monka+matrices+syst%C3%A8mes)
- [YouTube — diagonalisation d'une matrice, cours](https://www.youtube.com/results?search_query=diagonalisation+matrice+cours+valeurs+propres)
- [YouTube — contraintes principales, cercle de Mohr](https://www.youtube.com/results?search_query=contraintes+principales+cercle+de+mohr+cours)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
