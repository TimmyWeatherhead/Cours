---
titre: Algèbre linéaire (F212) : résoudre, inverser, trouver les bonnes directions
niveau: avance
classe: BAC+1
filiere: [BUT, prépa, licence]
tags: [but-gmp, F212, matrices, systèmes linéaires, déterminant, inverse, diagonalisation, RDM]
ordre: 9
resume: Une matrice transforme des vecteurs. Résoudre l'équilibre d'une plaque sur trois appuis, savoir quand un système a une seule solution (déterminant), puis diagonaliser pour trouver les contraintes principales dans un arbre en flexion et torsion.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Fiche PPN : F212 (S2)** · **Vient de** : [matrices et rotations](matrices-rotations.md) · [changement de base](changement-de-base-complexes.md) · [géométrie de l'espace](geometrie-espace.md) · second degré (fil 1) · **Sert à** : [torseurs et statique](torseurs-statique.md), fonctions de plusieurs variables (F311), courbes (F411), RDM

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.04 « Mathématiques appliquées et outils scientifiques » (calcul matriciel, systèmes linéaires) ; repère : fiche F212 (algèbre linéaire : matrices, déterminants, systèmes linéaires, valeurs et vecteurs propres, diagonalisation) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021 ; Programmes de mathématiques des classes préparatoires scientifiques de première année (BO spécial n° 1 du 11 février 2021) · MPSI et MP2I, chapitres « Calcul matriciel et systèmes linéaires », « Espaces vectoriels et applications linéaires », « Matrices » et « Groupe symétrique et déterminants » ; Licence Mathématiques, fiche nationale RNCP40113 (France compétences) · bloc BC06 « Manipuler les concepts fondamentaux des mathématiques »

# Ce que la notion représente

## Une matrice est une machine à transformer les vecteurs

<!-- zone-niveau matrice-lineaire : Première → BAC+1 -->
::: niveau Première
Prenons la règle « nouvelle abscisse $2x + y$, nouvelle ordonnée $x + 2y$ ». Elle change chaque vecteur $(x \,; y)$ en un autre vecteur : $(1 \,; 0)$ devient $(2 \,; 1)$. On range ses nombres 2, 1, 1 et 2 dans un tableau : c'est une **matrice**. Les matrices sont étudiées en Terminale, dans l'option mathématiques expertes.

Si on double le vecteur de départ, le résultat double :

$$(2 \,; 0) \mapsto (2 \times 2 + 0 \,; 2 + 2 \times 0) = (4 \,; 2) = 2 \times (2 \,; 1)$$

Une telle règle est dite **linéaire** ; ce mot est défini après le bac. En mécanique élastique, deux fois plus de charge donne deux fois plus de réaction.

:::

::: niveau Terminale
Une **matrice** est un tableau de nombres qui transforme un vecteur en un autre. Avec $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, le produit $A \begin{pmatrix} 1 \\ 0 \end{pmatrix}$ vaut $\begin{pmatrix} 2 \\ 1 \end{pmatrix}$ et $A \begin{pmatrix} 0 \\ 1 \end{pmatrix}$ vaut $\begin{pmatrix} 1 \\ 2 \end{pmatrix}$, comme en mathématiques expertes.

Cette transformation respecte les combinaisons linéaires : l'image de $(1 \,; 1)$, somme des deux vecteurs de base, est la somme des images, $(2 \,; 1) + (1 \,; 2) = (3 \,; 3)$. Le nom d'application **linéaire** vient après le bac. En mécanique élastique, deux fois plus de charge donne deux fois plus de réaction.
:::

::: niveau BAC+1
Une **matrice** est un tableau de nombres. Ce tableau n'est pas là pour être joli : il décrit une **transformation**. On lui donne un vecteur, elle en rend un autre. La matrice de rotation du cours précédent faisait tourner les flèches ; d'autres matrices les étirent, les écrasent, les penchent.

Ces transformations sont dites **linéaires** : doubler l'entrée double la sortie, et la sortie d'une somme est la somme des sorties. C'est exactement le comportement de la plupart des lois de la mécanique tant qu'on reste dans le domaine élastique : deux fois plus de charge, deux fois plus de réaction, deux fois plus de contrainte.
:::


::: facile
Une **matrice** transforme un vecteur en un autre vecteur.
On double l'entrée : la sortie double aussi.
On dit que la transformation est **linéaire**.
Beaucoup de lois de la mécanique marchent ainsi.
:::

## Un système d'équations est une matrice qu'on fait marcher à l'envers

<!-- zone-niveau systeme-envers : Première → BAC+1 -->
::: niveau Première
L'équilibre d'une pièce donne des équations dont les inconnues sont les réactions d'appui. Avec la règle « $2x + y$, $x + 2y$ », chercher le vecteur de départ qui donne $(3 \,; 3)$, c'est résoudre :

$$\begin{cases} 2x + y = 3 \\ x + 2y = 3 \end{cases}$$

En soustrayant les deux lignes, on obtient $x - y = 0$, donc $x = y$. Alors $3x = 3$, d'où $x = y = 1$. On fait marcher la règle à l'envers.

:::

::: niveau Terminale
L'équilibre d'une pièce donne un système d'équations dont les inconnues sont les réactions d'appui. En mathématiques expertes, on l'écrit $AX = B$, avec $X$ la colonne des inconnues et $B$ celle des données. Pour $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ et $B = \begin{pmatrix} 3 \\ 3 \end{pmatrix}$, on cherche quel vecteur $A$ transforme en $B$.

Si $A$ est inversible, on multiplie à gauche par $A^{-1}$ : $X = A^{-1}B$. On trouve $X = \begin{pmatrix} 1 \\ 1 \end{pmatrix}$, et on vérifie les deux lignes : $2 \times 1 + 1 \times 1 = 3$ et $1 \times 1 + 2 \times 1 = 3$.
:::

::: niveau BAC+1
Quand on écrit l'équilibre d'une pièce, on obtient plusieurs équations qui relient les inconnues (les réactions d'appui) aux données (les charges). Rangées dans un tableau, ces équations deviennent

$$A\,\vec{x} = \vec{b}$$

$\vec{x}$ regroupe les inconnues, $\vec{b}$ les données, et $A$ les coefficients qui viennent de la géométrie (bras de levier, angles). Résoudre le système, c'est chercher **quel vecteur la machine $A$ transforme en $\vec{b}$** : on fait marcher la machine à l'envers.
:::


::: facile
On écrit l'équilibre d'une pièce.
On obtient plusieurs équations.
On range ces équations dans une matrice.
On cherche le vecteur de départ.
C'est **résoudre le système**.
:::

## Le déterminant dit si on peut revenir en arrière

<!-- zone-niveau determinant-retour : Première → BAC+1 -->
::: niveau Première
Avec la règle « $2x + y$, $x + 2y$ », les vecteurs $(1 \,; 0)$ et $(0 \,; 1)$ arrivent en $(2 \,; 1)$ et $(1 \,; 2)$. Leur déterminant, vu en Seconde, vaut :

$$\det\big((2 \,; 1), (1 \,; 2)\big) = 2 \times 2 - 1 \times 1 = 3$$

Il n'est pas nul : ces deux vecteurs ne sont pas colinéaires. La règle n'écrase aucune direction, et le système du paragraphe précédent a une seule solution.

Avec la règle « $x + 2y$, $2x + 4y$ », les images $(1 \,; 2)$ et $(2 \,; 4)$ ont pour déterminant $1 \times 4 - 2 \times 2 = 0$ : elles sont colinéaires, tout est aplati sur une droite. On ne peut plus revenir en arrière.
:::

::: niveau Terminale
Une matrice qui écrase une direction envoie deux vecteurs différents sur le même résultat : on ne peut plus revenir en arrière, elle n'est pas inversible. Pour une matrice $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$, le nombre $ad - bc$ décide : s'il n'est pas nul, la matrice est inversible.

Pour $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, $ad - bc = 2 \times 2 - 1 \times 1 = 3$ : le système $AX = B$ a une seule solution. Ce nombre s'appelle le **déterminant** ; il mesure le changement des aires et se définit en général après le bac.
:::

::: niveau BAC+1
Une machine qui **écrase** une direction perd de l'information : deux vecteurs différents peuvent donner le même résultat, et on ne sait plus lequel était au départ.

Le **déterminant** mesure ce que la matrice fait aux surfaces (en 2D) ou aux volumes (en 3D) : il les multiplie par $\det A$.

- Si $\det A = 0$, tout est aplati : on ne peut pas revenir en arrière.
- Si $\det A \ne 0$, la machine est **inversible** et le système a **une seule** solution.

En mécanique, un déterminant nul n'est jamais un hasard : il signale un système **hyperstatique** (trop d'appuis pour les équations disponibles) ou une liaison mal modélisée.
:::


::: facile
Le **déterminant** est un nombre calculé avec la matrice.
Il mesure comment la matrice change les surfaces.
Si le déterminant vaut 0, la matrice écrase tout.
Alors on peut perdre la solution du système.
:::

## Diagonaliser, c'est trouver le bon repère

<!-- zone-niveau directions-propres : Première → BAC+1 -->
::: niveau Première
Avec la règle « $2x + y$, $x + 2y$ », le vecteur $(1 \,; 1)$ arrive en $(3 \,; 3) = 3 \times (1 \,; 1)$ : il garde sa direction et devient 3 fois plus long. Le vecteur $(1 \,; -1)$ arrive en $(2 - 1 \,; 1 - 2) = (1 \,; -1)$ : il ne bouge pas.

Le vecteur $(1 \,; 0)$, lui, arrive en $(2 \,; 1)$. Le déterminant $1 \times 1 - 0 \times 2 = 1$ n'est pas nul : ces deux vecteurs ne sont pas colinéaires, la direction a changé. Ces directions spéciales s'appellent **vecteurs propres** après le bac.
:::

::: niveau Terminale
Pour $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, le produit $A \begin{pmatrix} 1 \\ 1 \end{pmatrix}$ vaut $\begin{pmatrix} 3 \\ 3 \end{pmatrix} = 3 \begin{pmatrix} 1 \\ 1 \end{pmatrix}$ et $A \begin{pmatrix} 1 \\ -1 \end{pmatrix} = \begin{pmatrix} 1 \\ -1 \end{pmatrix}$ : ces directions sont seulement multipliées par 3 et par 1.

Dans la base formée de ces deux vecteurs, la matrice devient diagonale, $\begin{pmatrix} 3 & 0 \\ 0 & 1 \end{pmatrix}$, et ses puissances, vues en mathématiques expertes, se calculent case par case. Les mots **vecteur propre** et **valeur propre** viennent après le bac.
:::

::: niveau BAC+1
Certaines directions sont spéciales : la matrice ne les fait pas tourner, elle se contente de les **allonger** (ou de les raccourcir, ou de les retourner). Ce sont les **vecteurs propres**, et le coefficient d'allongement est la **valeur propre** $\lambda$.

Si on prend ces directions comme repère, la matrice devient **diagonale** : chaque axe est seulement multiplié par son $\lambda$, sans mélange entre les axes. Tous les calculs deviennent simples.
:::


```mermaid
flowchart TB
    A["Matrice A<br/>transforme<br/>les vecteurs"] --> Q1["Peut-on revenir<br/>en arrière ?<br/>det A ≠ 0"]
    A --> Q2["Quel vecteur<br/>donne b ?<br/>x = A⁻¹·b"]
    A --> Q3["Quelles directions<br/>sont seulement<br/>allongées ?"]
    Q3 --> D["Diagonaliser<br/>A = P·D·P⁻¹"]
```

> **À retenir** : $\det A \ne 0$ veut dire « la machine n'écrase rien », donc on peut l'inverser et le système a **une seule** solution. Diagonaliser, c'est trouver **le repère où la matrice ne fait qu'allonger**.

::: facile
Certaines flèches gardent leur direction.
La matrice les allonge seulement.
Ce sont les **vecteurs propres**.
Le nombre qui allonge s'appelle la **valeur propre**.
Avec ces flèches, la matrice devient simple.
:::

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

**Ce que cela représente.**

- **Données.** Le dessin suit une seule matrice, $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, à travers les trois formules.
- **Méthode.** Produit (panneau 1) : $A\,\vec{e}_1 = (2 \,; 1)$ et $A\,\vec{e}_2 = (1 \,; 2)$, les colonnes. Déterminant (panneau 2) : $\det A = 2 \times 2 - 1 \times 1 = 3$. Valeurs propres (panneau 3) : $(2 - \lambda)^2 - 1 = 0$.
- **Résultat.** $\lambda = 3$ pour $\vec{v}_1 = (1 \,; 1)$, car $A\,\vec{v}_1 = (3 \,; 3)$ ; $\lambda = 1$ pour $\vec{v}_2 = (1 \,; -1)$, car $A\,\vec{v}_2 = \vec{v}_2$ ; et $3 \times 1 = 3 = \det A$.
- **Interprétation.** Les colonnes sont les images des flèches de base ; le carré unité devient un parallélogramme d'aire 3 ; seules les deux diagonales gardent leur direction.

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

**Étape 4, vérifier et interpréter.** $3 \times 324 + 288 = 1\,260$ ✓ et $324 + 2 \times 288 = 900$ ✓. Les trois réactions sont **positives** : chaque appui pousse vers le haut, la plaque est stable.

Ce n'est pas un hasard : G est **à l'intérieur** du triangle ABC (en pointillés). Hors du triangle, une réaction deviendrait négative : l'appui devrait **tirer** la plaque vers le bas, ce qu'un simple appui ne sait pas faire, et la plaque basculerait.

**Le graphe des réactions.** Pour voir exactement où se trouve la limite, on garde la charge sur la droite $y = 1$ et on la fait glisser : son abscisse $x$ devient une variable. Seul le second membre change, $(900 \,;\, 900\,x \,;\, 900)$. On refait le pivot avec $x$ à la place de 1,4 :

$$5\,R_C = 3 \times 900 - 900\,x \qquad \text{donc} \qquad R_C = 540 - 180\,x$$

$$R_B = 900 - 2\,R_C = -180 + 360\,x \qquad R_A = 900 - R_B - R_C = 540 - 180\,x$$

Les trois réactions sont des **fonctions affines** de $x$ : on les trace.

![Graphe des réactions en fonction de l'abscisse x de la charge : la droite orange RA = RC = 540 − 180x descend, la droite bleue RB = −180 + 360x monte ; elles valent 288 et 324 en x = 1,4 ; zone verte entre x = 0,5 et x = 3 où tout est positif](img/algebre-lineaire-graphe-ex.svg)

**Sur le graphe.**

- **Droite bleue.** $R_B$ s'annule quand $-180 + 360\,x = 0$, soit $x = 0{,}5$.
- **Droite orange.** $R_A = R_C$ s'annule quand $540 - 180\,x = 0$, soit $x = 3$.
- **Trait pointillé.** En $x = 1{,}4$, on retrouve $540 - 180 \times 1{,}4 = 288$ et $-180 + 360 \times 1{,}4 = 324$.
- **Bornes.** À la hauteur $y = 1$, le côté AC passe par $x = 0{,}5$ (milieu de A et C) et le sommet B est en $x = 3$.
- **Interprétation.** Entre 0,5 et 3 (zone verte), toutes les réactions sont positives : stable tant que G reste dans le triangle.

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

::: demonstration

**Données.** Le système $3x + y = 10$ et $2x + y = 7$.

**Raisonnement.** Démonstration directe : le déterminant non nul prouve que la matrice est inversible, puis la matrice inverse donne l'unique solution.

On range les coefficients dans la matrice $A$ et on calcule son déterminant :

$$\det A = 3 \times 1 - 1 \times 2 = 1$$

Le déterminant n'est pas nul : $A$ est inversible. On échange les termes de la diagonale, on change le signe des autres et on divise par $\det A$ :

$$A^{-1} = \begin{pmatrix} 1 & -1 \\ -2 & 3 \end{pmatrix}$$

On multiplie $A^{-1}$ par le second membre, ligne par ligne :

$$x = 1 \times 10 + (-1) \times 7 = 3 \qquad y = (-2) \times 10 + 3 \times 7 = 1$$

On vérifie dans les équations de départ :

$$3 \times 3 + 1 = 10 \qquad 2 \times 3 + 1 = 7$$

**Conclusion.** Le système a une seule solution, $(x \,; y) = (3 \,; 1)$.

:::

```python run
A, b = [[3, 1], [2, 1]], [10, 7]
det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
inv = [[A[1][1] / det, -A[0][1] / det], [-A[1][0] / det, A[0][0] / det]]
x = inv[0][0] * b[0] + inv[0][1] * b[1]
y = inv[1][0] * b[0] + inv[1][1] * b[1]
print(f"det = {det} ; x = {x:.0f} ; y = {y:.0f}")
```

![Les deux droites 3x + y = 10 (bleue) et 2x + y = 7 (orange) se coupent au point (3 ; 1)](img/algebre-lineaire-graphe-ex1.svg)

**Sur le graphe.**

- **Droites.** $3x + y = 10$ s'écrit $y = 10 - 3x$ (pente $-3$) ; $2x + y = 7$ s'écrit $y = 7 - 2x$ (pente $-2$).
- **Intersection.** La solution est le point commun aux deux droites, $(3 \,; 1)$.
- **Interprétation.** Le déterminant non nul se voit : les pentes diffèrent, les droites se coupent en un seul point.

## Exercice 2 — Diagonaliser pour calculer une puissance

Soit $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$. Diagonaliser $A$, puis calculer $A^5$.

Calculer $A^5$ directement demande quatre produits de matrices. Dans le repère des vecteurs propres, il suffit d'élever deux nombres à la puissance 5.

**Solution**

1. **Valeurs propres** : on cherche les $\lambda$ qui rendent $A - \lambda I$ « écrasante ».

   $$\det(A - \lambda I) = (2 - \lambda)^2 - 1 = \lambda^2 - 4\lambda + 3 = 0 \qquad \lambda = 3 \ \text{ou} \ \lambda = 1$$

2. **Vecteurs propres** : pour $\lambda = 3$, $(A - 3I)\vec{v} = \vec{0}$ donne $-x + y = 0$, soit $(1 \,; 1)$. Pour $\lambda = 1$, $x + y = 0$ donne $(1 \,; -1)$.

   Géométriquement, $A$ étire la diagonale d'un facteur 3 et laisse l'autre diagonale telle quelle.

   $$P = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} \qquad D = \begin{pmatrix} 3 & 0 \\ 0 & 1 \end{pmatrix} \qquad P^{-1} = \frac{1}{2}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$$

3. **Puissance** : $D^5$ se calcule case par case ($3^5 = 243$, $1^5 = 1$).

   $$A^5 = P\,D^5\,P^{-1} = \frac{1}{2}\begin{pmatrix} 243 + 1 & 243 - 1 \\ 243 - 1 & 243 + 1 \end{pmatrix} = \begin{pmatrix} 122 & 121 \\ 121 & 122 \end{pmatrix}$$

   Contrôle avec $n = 1$ : la même formule redonne $\frac{1}{2}\begin{pmatrix} 4 & 2 \\ 2 & 4 \end{pmatrix} = A$ ✓.

::: demonstration

**Données.** $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$.

**Raisonnement.** Démonstration directe : les valeurs propres donnent la diagonalisation, puis $A^5 = P\,D^5\,P^{-1}$.

On écrit l'équation des valeurs propres :

$$\det(A - \lambda I) = (2 - \lambda)^2 - 1 = 0$$

On développe le carré :

$$\lambda^2 - 4\lambda + 3 = 0$$

Le discriminant vaut $16 - 12 = 4$ ; les racines sont :

$$\lambda = \frac{4 \pm 2}{2} \qquad \lambda_1 = 3 \qquad \lambda_2 = 1$$

On range les vecteurs propres $(1 \,; 1)$ et $(1 \,; -1)$ dans $P$, et on élève $D$ à la puissance 5 case par case :

$$D^5 = \begin{pmatrix} 3^5 & 0 \\ 0 & 1^5 \end{pmatrix} = \begin{pmatrix} 243 & 0 \\ 0 & 1 \end{pmatrix}$$

On calcule le produit $P\,D^5\,P^{-1}$ :

$$A^5 = \frac{1}{2}\begin{pmatrix} 243 + 1 & 243 - 1 \\ 243 - 1 & 243 + 1 \end{pmatrix} = \begin{pmatrix} 122 & 121 \\ 121 & 122 \end{pmatrix}$$

**Conclusion.** $A = P\,D\,P^{-1}$ avec $\lambda = 3$ et $\lambda = 1$, et $A^5 = \begin{pmatrix} 122 & 121 \\ 121 & 122 \end{pmatrix}$.

:::

```python run
def mul(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
A = [[2, 1], [1, 2]]
P = A
for _ in range(4):
    P = mul(P, A)
print("A⁵ =", P)
```

![1. Le cercle unité et son image par A, une ellipse ; le vecteur (1 ; 0) devient (2 ; 1). 2. Sur la diagonale (1 ; 1), A multiplie par 3 ; sur la diagonale (1 ; −1), A ne change rien](img/algebre-lineaire-graphe-ex2.svg)

**Sur le graphe.**

- **Ellipse.** Le point $(\cos t \,;\, \sin t)$ du cercle va en $(2\cos t + \sin t \,;\, \cos t + 2\sin t)$ : le cercle devient l'ellipse orange.
- **Flèche $(1 \,; 0)$.** Elle va en $(2 \,; 1)$ : elle s'allonge **et** tourne.
- **Diagonales.** Le grand axe est sur $(1 \,; 1)$, à la distance 3 ($\lambda = 3$) ; le petit axe sur $(1 \,; -1)$, à la distance 1 ($\lambda = 1$).
- **Interprétation.** Appliquer $A$ cinq fois multiplie le grand axe par $3^5 = 243$ et laisse le petit à 1 : c'est $D^5$.

## Exercice 3 — Contraintes principales dans un arbre (exercice pivot : RDM)

**Énoncé.** Un arbre de transmission est encastré à gauche. À son extrémité droite, une force $F$ le fait fléchir et un couple $C$ le tord. Au point M, à la surface de l'arbre près de l'encastrement, la RDM donne :

- une contrainte normale de **80 MPa** selon l'axe de l'arbre, due à la flexion (la fibre du dessus est tirée) ;
- une contrainte de cisaillement de **30 MPa**, due à la torsion (les sections glissent les unes sur les autres).

![1. Arbre encastré, chargé par une force F (flexion) et un couple C (torsion), avec le point M à la surface. 2. Élément de matière en M : traction de 80 MPa selon x et cisaillement de 30 MPa. 3. Le même élément tourné d'environ 18,4° : traction de 90 MPa et compression de 10 MPa](img/algebre-lineaire-contraintes.svg)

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

2. **Direction de $\sigma_1$** : l'angle d'environ 18,4° se calcule en trois temps.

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

   C'est le dessin 3 : dans un repère tourné d'environ 18,4°, la matrice devient diagonale. Le cisaillement a disparu ; la matière est seulement **tirée** à 90 MPa dans une direction et **comprimée** à 10 MPa dans la direction perpendiculaire.

::: demonstration

**Données.** $\sigma = \begin{pmatrix} 80 & 30 \\ 30 & 0 \end{pmatrix}$ (MPa) ; résistance admise 120 MPa.

**Raisonnement.** Démonstration directe : l'équation caractéristique donne les contraintes principales, puis un vecteur propre donne leur direction.

On écrit l'équation caractéristique :

$$\det(\sigma - \lambda I) = (80 - \lambda)(0 - \lambda) - 30^2 = 0$$

On développe :

$$\lambda^2 - 80\lambda - 900 = 0$$

Le discriminant vaut $6\,400 + 3\,600 = 10\,000$, de racine 100 ; les racines sont :

$$\sigma_1 = \frac{80 + 100}{2} = 90 \qquad \sigma_2 = \frac{80 - 100}{2} = -10$$

Pour la direction de $\sigma_1$, on résout la première ligne de $(\sigma - 90\,I)\,\vec{v} = \vec{0}$ :

$$-10\,x + 30\,y = 0$$

On choisit $x = 3$ ; l'équation donne $y = 1$, et la tangente de l'angle vaut :

$$\tan\theta = \frac{1}{3}$$

On compare la plus grande traction à la résistance admise :

$$\frac{120}{90} \approx 1{,}3$$

**Conclusion.** Contraintes principales $\sigma_1 = 90$ MPa et $\sigma_2 = -10$ MPa ; $\sigma_1$ agit à $\theta \approx 18{,}4°$ de l'axe ; la pièce tient, avec un coefficient de sécurité d'environ 1,3.

:::

```python run
from math import sqrt, atan, degrees
sx, sy, t = 80, 0, 30
centre, rayon = (sx + sy) / 2, sqrt(((sx - sy) / 2) ** 2 + t**2)
s1, s2 = centre + rayon, centre - rayon
print(f"σ1 = {s1:.0f} MPa ; σ2 = {s2:.0f} MPa ; θ = {degrees(atan(1 / 3)):.1f}° ; sécurité = {120 / s1:.1f}")
```

![1. Parabole p(λ) = λ² − 80λ − 900, qui coupe l'axe en −10 et 90, avec son sommet en λ = 40. 2. Cercle de Mohr de centre 40 et de rayon 50, qui passe par (80 ; 30) et (0 ; −30) et coupe l'axe en −10 et 90 ; angle 2θ ≈ 36,9° au centre](img/algebre-lineaire-graphe-ex3.svg)

**Sur le graphe.**

- **Parabole.** À gauche, $p(\lambda) = \lambda^2 - 80\lambda - 900$ coupe l'axe aux deux contraintes principales, $-10$ et $90$ ; son sommet est en $\lambda = 40$, la moitié de la trace.
- **Cercle de Mohr.** À droite, son centre est en $(80 + 0)/2 = 40$ ; il passe par $(80 \,; 30)$, donc son rayon vaut $R = \sqrt{40^2 + 30^2} = 50$.
- **Intersections.** Il coupe l'axe en $40 + 50 = 90$ et $40 - 50 = -10$ : les deux valeurs propres.
- **Angle.** Au centre, $\tan 2\theta = 30/40 = 0{,}75$, soit $2\theta \approx 36{,}9°$, le double de $\theta \approx 18{,}4°$.
- **Interprétation.** Sur le cercle de Mohr, les angles sont doublés : c'est pour cela que la formule de RDM donne $2\theta$.

3. **Vérification de la pièce** : la plus grande traction vaut 90 MPa, sous les 120 MPa admis. La pièce tient, avec un coefficient de sécurité de $120 / 90 \approx 1{,}3$.

   Regarder seulement le 80 MPa de la flexion aurait **sous-estimé** la contrainte réelle de 10 MPa, soit environ 11 %. La torsion, qui semblait « à part », s'ajoute à la flexion dans la direction inclinée.

   C'est la raison d'être des contraintes principales : les critères de résistance de la RDM (Tresca, von Mises) se calculent à partir de $\sigma_1$ et $\sigma_2$, jamais à partir des valeurs lues dans le repère du dessin.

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

- [Vidéo — Exo7 (Université de Lille) : Matrices, partie 5 : inverse d'une matrice, systèmes linéaires](https://pod.univ-lille.fr/exo7/video/1672-matrices-partie-5-inverse-dune-matrice-systemes-lineaires-et-matrices-elementaires/)
- [Vidéo — Exo7 (Université de Lille) : Matrices et applications linéaires, partie 3 : matrice d'une application linéaire](https://pod.univ-lille.fr/exo7/video/2757-matrices-et-applications-lineaires-partie-3-matrice-dune-application-lineaire/)
- [Yvan Monka — Matrices et systèmes (maths expertes)](https://www.youtube.com/results?search_query=yvan+monka+matrices+syst%C3%A8mes)
- [YouTube — diagonalisation d'une matrice, cours](https://www.youtube.com/results?search_query=diagonalisation+matrice+cours+valeurs+propres)
- [YouTube — contraintes principales, cercle de Mohr](https://www.youtube.com/results?search_query=contraintes+principales+cercle+de+mohr+cours)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
