---
id: Timmy-MAT-GEO-ALIN-001
titre: Algèbre linéaire (F212) : résoudre, inverser, trouver les bonnes directions
niveau: avance
classe: BAC+1
filiere: [BUT, prépa, licence]
tags: [but-gmp, F212, matrices, systèmes linéaires, déterminant, inverse, diagonalisation, RDM]
metiers: [Développement avec l'IA, Conception mécanique et calcul, Qualité]
ordre: 9
resume: Plusieurs équations à plusieurs inconnues peuvent se ranger dans un tableau, la matrice. Ce cours apprend à résoudre un tel système, à savoir s'il a une seule solution, et à trouver les directions où une matrice ne fait qu'allonger. On s'en sert pour répartir une charge, prévoir des pannes ou régler un capteur.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Fiche PPN : F212 (S2)** · **Vient de** : [matrices et rotations](matrices-rotations.md) · [changement de base](changement-de-base-complexes.md) · [géométrie de l'espace](geometrie-espace.md) · second degré (fil 1) · **Sert à** : [torseurs et statique](torseurs-statique.md), [courbes paramétrées](courbes-parametrees.md) (F411), résistance des matériaux (RDM)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.04 « Mathématiques appliquées et outils scientifiques » (calcul matriciel, systèmes linéaires) ; repère : fiche F212 (algèbre linéaire : matrices, déterminants, systèmes linéaires, valeurs et vecteurs propres, diagonalisation) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021 ; Programmes de mathématiques des classes préparatoires scientifiques de première année (BO spécial n° 1 du 11 février 2021) · MPSI et MP2I, chapitres « Calcul matriciel et systèmes linéaires », « Espaces vectoriels et applications linéaires », « Matrices » et « Groupe symétrique et déterminants » ; Licence Mathématiques, fiche nationale RNCP40113 (France compétences) · bloc BC06 « Manipuler les concepts fondamentaux des mathématiques »

**À la fin de ce cours, vous saurez :**

- écrire un système d'équations avec une matrice et le résoudre (exercices 1, 2 et 4) ;
- dire s'il a une seule solution (exercices 1 et 2) ;
- trouver les directions qu'une matrice ne fait qu'allonger (exercices 3 et 6) ;
- prévoir un comportement à long terme (exercice 5) ;
- ajuster une droite à des mesures (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une matrice est une machine à transformer les vecteurs

Un café et deux croissants coûtent 4 €, deux cafés et un croissant coûtent 5 €. Quel est le prix de chacun ? Vous avez deux équations et deux inconnues. L'algèbre linéaire range ces nombres dans un tableau, puis trouve la réponse, même avec des milliers d'inconnues.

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
Une **matrice** est un tableau de nombres qui décrit une **transformation**. On lui donne un vecteur, elle en rend un autre. Une matrice de rotation fait tourner les flèches ; d'autres matrices les étirent, les écrasent ou les penchent.

Ces transformations sont dites **linéaires** : doubler l'entrée double la sortie, et la sortie d'une somme est la somme des sorties. Beaucoup de lois de la mécanique se comportent ainsi quand les pièces se déforment peu : deux fois plus de charge donne deux fois plus de réaction.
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

Le **déterminant** mesure ce que la matrice fait aux surfaces (en 2D) ou aux volumes (en 3D) : ils sont multipliés par la valeur absolue de $\det A$.

- Si $\det A = 0$, tout est aplati : on ne peut pas revenir en arrière.
- Si $\det A \ne 0$, la machine est **inversible** et le système a **une seule** solution.

En mécanique, un déterminant nul signale des appuis mal placés : par exemple trois appuis alignés sous une plaque, qui peut alors basculer.
:::


::: facile
Le **déterminant** est un nombre calculé avec la matrice.
Il mesure comment la matrice change les surfaces.
Si le déterminant vaut 0, la matrice écrase une direction.
Alors le retour en arrière est impossible.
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

> **À retenir** :
>
> - **Déterminant non nul.** La matrice n'écrase rien : le système a une seule solution.
> - **Déterminant nul.** On ne peut pas revenir en arrière.
> - **Diagonaliser.** On cherche un repère où la matrice ne fait qu'allonger.

::: facile
Certaines flèches gardent leur direction.
La matrice les allonge seulement.
Ce sont les **vecteurs propres**.
Le nombre qui allonge s'appelle la **valeur propre**.
Avec ces flèches, la matrice devient simple.
:::

# Les formules

## Multiplier une matrice

**Par un vecteur.** Chaque ligne de la matrice se combine avec le vecteur : on multiplie terme à terme et on additionne.

$$\begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} ax + by \\ cx + dy \end{pmatrix}$$

**Par une autre matrice.** $AB$ applique d'abord $B$, puis $A$. La case $(i, j)$ du résultat combine la ligne $i$ de $A$ avec la colonne $j$ de $B$ :

$$(AB)_{ij} = \sum_k a_{ik}\,b_{kj}$$

- $a_{ik}$ : le nombre de $A$ à la ligne $i$ et à la colonne $k$ ;
- $b_{kj}$ : le nombre de $B$ à la ligne $k$ et à la colonne $j$ ;
- $\sum_k$ : on additionne pour toutes les valeurs de $k$.

Par exemple, la ligne $(1 \,; 2)$ et la colonne $(5 \,; 3)$ donnent $1 \times 5 + 2 \times 3 = 11$.

::: demonstration La règle du produit de deux matrices

**Données.** Deux matrices $A$ et $B$ dont les tailles conviennent, et un vecteur $\vec{x}$ de coordonnées $x_j$.

**On cherche.** La matrice qui applique $B$, puis $A$.

**Raisonnement.** Démonstration directe : on calcule la coordonnée $i$ de $A\,(B\,\vec{x})$, puis on lit le nombre qui multiplie $x_j$.

:::: calcul La coordonnée i du résultat
- [3] La coordonnée $k$ de $B\,\vec{x}$ est une somme sur $j$ :

  $$(B\,\vec{x})_k = \sum_j b_{kj}\,x_j$$

- [4] On applique $A$, ce qui ajoute une somme sur $k$ :

  $$\big(A\,(B\,\vec{x})\big)_i = \sum_k a_{ik} \sum_j b_{kj}\,x_j$$

- [1] On regroupe les termes qui contiennent $x_j$ :

  $$\big(A\,(B\,\vec{x})\big)_i = \sum_j \Big(\sum_k a_{ik}\,b_{kj}\Big)\,x_j$$

::::

**Conclusion.** Le nombre qui multiplie $x_j$ est la case $(i, j)$ du produit : c'est la formule annoncée.

**Source.** [*Matrices et applications linéaires*, Exo7, d'après un cours de Sophie Chemla, réécrit par Arnaud Bodin, proposition 9](https://exo7.emath.fr/cours/ch_matlin.pdf)

:::

**Ce que cela représente.**

- **Données.** Sur le dessin placé à la fin des formules, panneau 1, $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$.
- **Méthode.** On applique $x' = ax + by$ et $y' = cx + dy$ à $\vec{e}_1$ et à $\vec{e}_2$.
- **Résultat.** $A\,\vec{e}_1 = (2 \,; 1)$ et $A\,\vec{e}_2 = (1 \,; 2)$.
- **Interprétation.** Les colonnes de $A$ sont les images des deux flèches de base.

## Le déterminant et la matrice inverse

La matrice inverse $A^{-1}$ défait ce que fait $A$. Pour une matrice $2 \times 2$ :

$$\det\begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc \qquad \begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \frac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$$

La seconde formule demande un déterminant non nul, car on divise par lui.

Pour une matrice $3 \times 3$, on développe selon la première ligne, avec les signes $+$, $-$, $+$ :

$$\det A = a_{11}\begin{vmatrix} a_{22} & a_{23} \\ a_{32} & a_{33} \end{vmatrix} - a_{12}\begin{vmatrix} a_{21} & a_{23} \\ a_{31} & a_{33} \end{vmatrix} + a_{13}\begin{vmatrix} a_{21} & a_{22} \\ a_{31} & a_{32} \end{vmatrix}$$

- $a$, $b$, $c$, $d$ : les nombres de la matrice, ligne par ligne ;
- les barres verticales : un déterminant $2 \times 2$ ;
- $I$ : la **matrice identité**, qui ne change rien, avec des 1 sur la diagonale et des 0 ailleurs.

Par exemple, $\begin{pmatrix} 5 & 2 \\ 2 & 1 \end{pmatrix}$ a pour déterminant $5 \times 1 - 2 \times 2 = 1$ et pour inverse $\begin{pmatrix} 1 & -2 \\ -2 & 5 \end{pmatrix}$.

::: demonstration L'inverse d'une matrice 2 × 2

**Données.** $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ et $C = \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$.

**On cherche.** À quelle condition $A$ a une inverse, et sa formule.

**Raisonnement.** Raisonnement par disjonction de cas : le déterminant est nul, ou il ne l'est pas.

:::: calcul Le produit de A par C
- [3] On multiplie ligne par colonne :

  $$A\,C = \begin{pmatrix} ad - bc & -ab + ba \\ cd - dc & -cb + da \end{pmatrix}$$

- [4] Les deux termes hors de la diagonale sont nuls :

  $$A\,C = (ad - bc)\,I$$

- [1] Le calcul de $C\,A$ donne le même résultat :

  $$C\,A = (ad - bc)\,I$$

::::

**Cas 1, le déterminant n'est pas nul.** On divise par $ad - bc$ : la matrice $C / (ad - bc)$ défait $A$ dans les deux sens. C'est son inverse.

**Cas 2, le déterminant est nul.** Alors $A\,C$ est la matrice nulle. Si $A$ avait une inverse, on multiplierait à gauche par $A^{-1}$ et on trouverait $C = 0$. Tous les nombres de $A$ seraient nuls, et $A$ ne pourrait pas avoir d'inverse. C'est impossible.

**Conclusion.** $A$ a une inverse seulement si $ad - bc$ n'est pas nul, et elle est donnée par la formule.

**Source.** [*Matrices*, Exo7, d'après des cours d'Eva Bayer-Fluckiger et de Sophie Chemla, révisés par Arnaud Bodin, partie « Inverse d'une matrice : calcul »](https://exo7.emath.fr/cours/ch_matrices.pdf)

:::

**Ce que cela représente.**

- **Données.** Au panneau 2 du dessin, le carré de côté 1 et son image par $A$.
- **Méthode.** On applique $\det A = ad - bc$.
- **Résultat.** $\det A = 2 \times 2 - 1 \times 1 = 3$ : le carré devient un parallélogramme d'aire 3.
- **Interprétation.** L'aire n'est pas écrasée : on peut revenir en arrière.

## Résoudre un système

Si $\det A \ne 0$, le système a une seule solution :

$$A\,\vec{x} = \vec{b} \quad \text{donne} \quad \vec{x} = A^{-1}\,\vec{b}$$

- $A$ : les coefficients, connus ;
- $\vec{x}$ : les inconnues ;
- $\vec{b}$ : les résultats, connus.

À partir de trois inconnues, calculer $A^{-1}$ est long. On utilise le **pivot de Gauss** : on combine les lignes pour faire apparaître des zéros, puis on trouve les inconnues une par une, en remontant.

Par exemple, $x + y = 5$ et $x - y = 1$ : on retire la première ligne à la seconde, ce qui donne $-2y = -4$. Donc $y = 2$, puis $x = 3$.

::: demonstration Une seule solution, et des lignes que l'on peut combiner

**Données.** Un système $A\,\vec{x} = \vec{b}$, avec autant d'équations que d'inconnues.

**On cherche.** La solution quand $A$ a une inverse, et la preuve que le pivot de Gauss ne change pas les solutions.

**Raisonnement.** Démonstration directe : on multiplie par $A^{-1}$, puis on montre qu'une combinaison de lignes peut être défaite.

:::: calcul Multiplier par l'inverse
- [3] Si $\vec{x}$ est une solution, on multiplie à gauche par $A^{-1}$ :

  $$A^{-1}A\,\vec{x} = A^{-1}\,\vec{b}$$

- [4] Comme $A^{-1}A = I$, la seule solution possible est :

  $$\vec{x} = A^{-1}\,\vec{b}$$

- [1] Elle convient, car :

  $$A\,(A^{-1}\,\vec{b}) = \vec{b}$$

::::

**Le pivot de Gauss.** On remplace une ligne $L_2$ par $L_2 - m\,L_1$. Toute solution du premier système vérifie le nouveau. À l'inverse, on retrouve $L_2$ en ajoutant $m\,L_1$ : toute solution du nouveau système vérifie l'ancien.

**Conclusion.** La solution est unique quand $A$ a une inverse, et le pivot de Gauss garde les mêmes solutions.

**Source.** [*Systèmes linéaires*, Exo7, d'après des cours d'Eva Bayer-Fluckiger et de Sophie Chemla, révisés par Arnaud Bodin, partie « Résolution par la méthode du pivot de Gauss »](https://exo7.emath.fr/cours/ch_syslin.pdf)

:::

**Ce que cela représente.**

- **Données.** Le système $2x + y = 3$ et $x + 2y = 3$.
- **Méthode.** On calcule $\vec{x} = A^{-1}\,\vec{b}$, avec $\det A = 3$ : $x = (2 \times 3 - 3)/3$ et $y = (-3 + 2 \times 3)/3$.
- **Résultat.** $x = 1$ et $y = 1$.
- **Interprétation.** $(1 \,; 1)$ est le seul vecteur que $A$ transforme en $(3 \,; 3)$.

## Les valeurs propres et les vecteurs propres

Un **vecteur propre** $\vec{v}$, non nul, garde sa direction : $A\,\vec{v} = \lambda\,\vec{v}$. Les **valeurs propres** $\lambda$ sont les solutions de :

$$\det(A - \lambda I) = 0$$

Si les vecteurs propres forment une base, on peut **diagonaliser** $A$ :

$$A = P\,D\,P^{-1} \qquad A^n = P\,D^n\,P^{-1}$$

- $\lambda$ (lettre grecque « lambda ») : le nombre qui multiplie le vecteur propre ;
- $D$ : la matrice diagonale des valeurs propres ;
- $P$ : la matrice dont les colonnes sont les vecteurs propres, dans le même ordre.

Pour une matrice $2 \times 2$, la première équation est du **second degré**. Par exemple, $\begin{pmatrix} 4 & 0 \\ 0 & 5 \end{pmatrix}$ a pour valeurs propres 4 et 5.

Toutes les matrices ne se diagonalisent pas. Une rotation de 90° du plan ne garde aucune direction : elle n'a pas de valeur propre réelle.

::: demonstration L'équation des valeurs propres et la diagonalisation

**Données.** Une matrice $A$ de taille $2 \times 2$ et un nombre $\lambda$. On note $M = A - \lambda I = \begin{pmatrix} p & q \\ r & s \end{pmatrix}$.

**On cherche.** Quand il existe un vecteur $\vec{v}$ non nul tel que $A\,\vec{v} = \lambda\,\vec{v}$, c'est-à-dire $M\,\vec{v} = \vec{0}$.

**Raisonnement.** Raisonnement par disjonction de cas sur le déterminant de $M$.

**Cas 1, $\det M$ n'est pas nul.** Alors $M$ a une inverse. La seule solution de $M\,\vec{v} = \vec{0}$ est le vecteur nul : $\lambda$ n'est pas une valeur propre.

**Cas 2, $\det M$ est nul.** Les vecteurs $(q \,; -p)$ et $(s \,; -r)$ sont envoyés sur $\vec{0}$, car $ps - qr = 0$. L'un des deux n'est pas nul, sauf si $M = 0$ ; dans ce dernier cas, tout vecteur convient. Donc $\lambda$ est une valeur propre.

**La diagonalisation.** On suppose que $\vec{v}_1$ et $\vec{v}_2$ sont deux vecteurs propres non colinéaires. Ce sont les colonnes de $P$, qui a donc une inverse.

:::: calcul De AP = PD à la puissance
- [3] Les colonnes de $A\,P$ sont $A\,\vec{v}_1 = \lambda_1\vec{v}_1$ et $A\,\vec{v}_2 = \lambda_2\vec{v}_2$. Ce sont aussi celles de $P\,D$ :

  $$A\,P = P\,D$$

- [4] On multiplie à droite par $P^{-1}$ :

  $$A = P\,D\,P^{-1}$$

- [1] Dans $A^n$, chaque produit $P^{-1}P$ se simplifie en $I$ :

  $$A^n = P\,D\,P^{-1}\,P\,D\,P^{-1} \cdots P\,D\,P^{-1} = P\,D^n\,P^{-1}$$

::::

**Conclusion.** Les valeurs propres annulent $\det(A - \lambda I)$. Avec une base de vecteurs propres, une puissance de $A$ se calcule avec les puissances de deux nombres.

**Source.** [*Diagonalisation*, Exo7, d'après des cours de Sandra Delaunay et d'Alexis Tchoudjem, revus par Arnaud Bodin](https://exo7.emath.fr/cours/ch_diagon.pdf)

:::

**Ce que cela représente.**

- **Données.** Au panneau 3 du dessin, les deux diagonales du carré et leurs images par $A$.
- **Méthode.** On résout $\det(A - \lambda I) = 0$, c'est-à-dire $(2 - \lambda)^2 - 1 = 0$.
- **Résultat.** $\lambda = 3$ pour $\vec{v}_1 = (1 \,; 1)$ et $\lambda = 1$ pour $\vec{v}_2 = (1 \,; -1)$.
- **Interprétation.** La première diagonale devient 3 fois plus longue, la seconde ne change pas. Le vecteur $\vec{e}_1$, lui, change de direction.

![Matrice A = (2 1 ; 1 2). 1. Les colonnes sont les images de e₁ et e₂ : (2 ; 1) et (1 ; 2). 2. Le carré unité devient un parallélogramme d'aire det A = 3. 3. Directions propres : (1 ; 1) allongé ×3, (1 ; −1) inchangé, e₁ tourne](img/algebre-lineaire-formules.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $A\vec{x} = \vec{b}$ | inconnues liées par des équations | charge portée par chaque appui |
| $\det A$ | nul si la matrice écrase une direction | trois appuis alignés : la plaque bascule |
| $A^{-1}$ | matrice qui défait $A$ | retrouver les causes à partir des mesures |
| $\lambda$ | valeur propre, facteur d'allongement | plus grande traction dans une pièce |
| $\vec{v}$ | vecteur propre, direction gardée | direction de cette traction |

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

Le cours sur les [rotations](matrices-rotations.md) fait tourner des vecteurs avec une matrice. Ici, les matrices servent à deux autres choses : **trouver des inconnues** et **choisir un repère** où le calcul devient simple.

Le second degré revient aussi : pour une matrice $2 \times 2$, l'équation des valeurs propres est un trinôme, avec son discriminant.

# Exemple travaillé

**Une plaque posée sur trois appuis.** Une plaque horizontale repose sur trois appuis ponctuels A, B et C. Une charge de 900 N s'exerce au point G ; on néglige le poids de la plaque. On cherche ce que chaque appui doit supporter, puis on vérifie que la plaque ne bascule pas.

![Vue de dessus de la plaque : appuis A (0 ; 0), B (3 ; 1) et C (1 ; 2), charge F = 900 N au point G (1,4 ; 1)](img/algebre-lineaire-plaque.svg)

Chaque appui exerce une force verticale vers le haut, $R_A$, $R_B$ et $R_C$, appelée réaction. Le principe fondamental de la statique (PFS) dit qu'à l'équilibre, les forces se compensent et leurs effets de rotation aussi. Il donne trois équations :

1. **Forces verticales** : les appuis portent toute la charge.

   $$R_A + R_B + R_C = 900$$

2. **Rotation autour de l'axe $y$** : l'effet d'une force, son **moment**, est la force multipliée par sa distance à l'axe, ici $x$.

   $$0 \cdot R_A + 3\,R_B + 1 \cdot R_C = 1{,}4 \times 900 = 1\,260$$

3. **Rotation autour de l'axe $x$** : cette fois, la distance à l'axe est $y$.

   $$0 \cdot R_A + 1 \cdot R_B + 2\,R_C = 1 \times 900 = 900$$

Sous forme matricielle, les coefficients viennent tout droit des coordonnées des appuis :

$$\underbrace{\begin{pmatrix} 1 & 1 & 1 \\ 0 & 3 & 1 \\ 0 & 1 & 2 \end{pmatrix}}_{A} \begin{pmatrix} R_A \\ R_B \\ R_C \end{pmatrix} = \begin{pmatrix} 900 \\ 1\,260 \\ 900 \end{pmatrix}$$

**Étape 1, une seule solution ?** On développe selon la première colonne, qui n'a qu'un terme non nul :

$$\det A = 1 \times (3 \times 2 - 1 \times 1) = 5 \ne 0$$

Le système a une seule solution : avec trois appuis non alignés, on peut calculer ce que porte chaque appui.

**Étape 2, le pivot.** La première colonne a déjà des zéros sous la diagonale. Il reste à éliminer $R_B$ de la troisième ligne : $L_3 \leftarrow 3L_3 - L_2$.

$$3 \times (R_B + 2R_C) - (3R_B + R_C) = 3 \times 900 - 1\,260$$

Il reste $5\,R_C = 1\,440$.

**Étape 3, remonter** une inconnue à la fois :

$$R_C = 288 \text{ N} \qquad R_B = \frac{1\,260 - 288}{3} = 324 \text{ N} \qquad R_A = 900 - 324 - 288 = 288 \text{ N}$$

**Étape 4, vérifier et interpréter.** $3 \times 324 + 288 = 1\,260$ ✓ et $324 + 2 \times 288 = 900$ ✓. Les trois réactions sont **positives** : chaque appui pousse vers le haut, la plaque est stable.

En effet, G est **à l'intérieur** du triangle ABC (en pointillés). Hors du triangle, une réaction deviendrait négative : l'appui devrait **tirer** la plaque vers le bas. Un simple appui ne le peut pas : la plaque basculerait.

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

> **Piège classique** : changer l'ordre d'un produit.
>
> - **Copie fautive.** « $AB = BA$. »
> - **Diagnostic.** L'ordre des transformations compte. Faites l'essai avec une gomme : tournez-la de 90° autour de deux axes différents, dans un ordre puis dans l'autre.
> - **Correction.** On garde l'ordre des matrices à chaque ligne du calcul.

> **Piège n°2** : diviser par une matrice.
>
> - **Copie fautive.** « $A\vec{x} = \vec{b}$, donc $\vec{x} = \vec{b} / A$. »
> - **Diagnostic.** La division par une matrice n'existe pas.
> - **Correction.** On vérifie $\det A \ne 0$, puis on écrit $\vec{x} = A^{-1}\vec{b}$, avec $A^{-1}$ à gauche.

> **Piège n°3** : croire qu'un déterminant nul veut dire « aucune solution ».
>
> - **Copie fautive.** « $x + y = 2$ et $2x + 2y = 4$ : le déterminant est nul, donc pas de solution. »
> - **Diagnostic.** Les deux équations disent la même chose : il y a une infinité de solutions.
> - **Correction.** Si le déterminant est nul, il y a zéro solution ou une infinité. On regarde les équations pour le savoir.

> **Piège n°4** : chercher un seul vecteur propre.
>
> - **Copie fautive.** « J'ai trouvé $(6 \,; 2)$ et le corrigé dit $(3 \,; 1)$ : j'ai faux. »
> - **Diagnostic.** Les deux vecteurs ont la même direction.
> - **Correction.** Un vecteur propre peut être multiplié par n'importe quel nombre non nul. On choisit souvent le plus simple.

> **Piège n°5** : se tromper de signe dans un déterminant $3 \times 3$.
>
> - **Copie fautive.** « J'additionne les trois termes de la première ligne. »
> - **Diagnostic.** Les signes alternent : plus, moins, plus.
> - **Correction.** On écrit les trois signes au-dessus de la ligne avant de calculer.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Les réactions d'une poutre sur deux appuis

**Difficulté : 1/5**

Une poutre de 2 m repose sur deux appuis : $A$ en $x = 0$ et $B$ en $x = 2$ m. Une charge de 600 N s'exerce en $x = 1{,}5$ m. Pour que la poutre ne bouge pas et ne tourne pas autour de $A$, il faut :

$$\begin{cases} R_A + R_B = 600 \\ 2\,R_B = 900 \end{cases}$$

1. Écrire ce système sous la forme $A\,\vec{x} = \vec{b}$ et calculer $\det A$.
2. Le système a-t-il une seule solution ? Calculer $R_A$ et $R_B$.

**Solution**

1. **Forme matricielle.** $A = \begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$, $\vec{x} = \begin{pmatrix} R_A \\ R_B \end{pmatrix}$, $\vec{b} = \begin{pmatrix} 600 \\ 900 \end{pmatrix}$ et $\det A = 1 \times 2 - 1 \times 0 = 2$.
2. **Solution.** $\det A \neq 0$ : une seule solution. La seconde ligne donne $R_B = 450$ N, puis la première $R_A = 600 - 450 = 150$ N.

::: demonstration

**Données.** $R_A + R_B = 600$ ; $2\,R_B = 900$.

**On cherche.** $\det A$, puis $R_A$ et $R_B$.

**Raisonnement.** Démonstration directe : le déterminant non nul garantit une solution unique ; le système triangulaire se résout en remontant.

On note $F$ la charge, $d$ sa distance à $A$ et $\ell$ la longueur de la poutre.

:::: calcul Résoudre en remontant
- [3] La seconde équation ne contient que $R_B$ :

  $$\ell\,R_B = d\,F \quad \text{donne} \quad R_B = \frac{d\,F}{\ell}$$

- [4] La première donne ensuite $R_A = F - R_B$. Le déterminant vaut $1 \times \ell - 1 \times 0 = \ell$, non nul : la solution est unique.

- [1] On remplace :

  $$R_B = \frac{900}{2} = 450 \qquad R_A = 600 - 450 = 150$$

::::

**Conclusion.** L'appui $A$ porte 150 N et l'appui $B$ porte 450 N : l'appui le plus proche de la charge en porte le plus.

:::

```python run
LOAD = 600          # N
LOAD_POSITION = 1.5  # m
SPAN = 2            # m

matrix = ((1, 1), (0, SPAN))
rhs = (LOAD, LOAD * LOAD_POSITION)
det = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
reaction_b = rhs[1] / matrix[1][1]
reaction_a = rhs[0] - reaction_b
print(f"det A = {det}")
print(f"RA = {reaction_a:g} N ; RB = {reaction_b:g} N")
```

![Exercice 1 : poutre de 2 m posée sur deux appuis A (x = 0) et B (x = 2 m), charge de 600 N à x = 1,5 m ; l'équilibre donne RA + RB = 600 et 2 RB = 900, d'où RA = 150 N et RB = 450 N, flèches de longueur proportionnelle aux forces](img/algebre-lineaire-poutre.svg)

**Sur le graphe.**

- **Charge.** La flèche rouge de 600 N appuie aux trois quarts de la poutre.
- **Réactions.** La flèche verte en $B$ est trois fois plus longue que la bleue en $A$.
- **Interprétation.** Les deux réactions s'additionnent pour porter la charge, et la plus grande est du côté de la charge.

## Exercice 2 — Inverse 2 × 2

**Difficulté : 2/5**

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

**On cherche.** Les nombres $x$ et $y$.

**Raisonnement.** Démonstration directe : le déterminant non nul prouve que la matrice a une inverse, puis la matrice inverse donne l'unique solution.

On note le système $ax + by = e$ et $cx + dy = f$. La matrice inverse donne :

$$x = \frac{d\,e - b\,f}{ad - bc} \qquad y = \frac{-c\,e + a\,f}{ad - bc}$$

:::: calcul Résoudre avec l'inverse
- [3] On calcule le déterminant :

  $$\det A = 3 \times 1 - 1 \times 2 = 1$$

- [4] Il n'est pas nul. On remplace $e = 10$ et $f = 7$ :

  $$x = \frac{1 \times 10 - 1 \times 7}{1} \qquad y = \frac{-2 \times 10 + 3 \times 7}{1}$$

- [1] On trouve $x = 3$ et $y = 1$.

::::

On vérifie dans les équations de départ :

$$3 \times 3 + 1 = 10 \qquad 2 \times 3 + 1 = 7$$

**Conclusion.** Le système a une seule solution, $(x \,; y) = (3 \,; 1)$.

:::

```python run
MATRIX = ((3, 1), (2, 1))
RESULTS = (10, 7)

(a, b), (c, d) = MATRIX
e, f = RESULTS
det = a * d - b * c
x = (d * e - b * f) / det
y = (-c * e + a * f) / det
print(f"det = {det} ; x = {x:g} ; y = {y:g}")
print("vérification :", a * x + b * y == e and c * x + d * y == f)
```

![Les deux droites 3x + y = 10 (bleue) et 2x + y = 7 (orange) se coupent au point (3 ; 1)](img/algebre-lineaire-graphe-ex1.svg)

**Sur le graphe.**

- **Droites.** $3x + y = 10$ s'écrit $y = 10 - 3x$ (pente $-3$) ; $2x + y = 7$ s'écrit $y = 7 - 2x$ (pente $-2$).
- **Intersection.** La solution est le point commun aux deux droites, $(3 \,; 1)$.
- **Interprétation.** Le déterminant non nul se voit : les pentes diffèrent, les droites se coupent en un seul point.

## Exercice 3 — Diagonaliser pour calculer une puissance

**Difficulté : 3/5**

Soit $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$. Diagonaliser $A$, puis calculer $A^5$.

Calculer $A^5$ directement demande quatre produits de matrices. Dans le repère des vecteurs propres, il suffit d'élever deux nombres à la puissance 5.

**Solution**

1. **Valeurs propres** : on cherche les $\lambda$ qui annulent $\det(A - \lambda I)$.

   $$\det(A - \lambda I) = (2 - \lambda)^2 - 1 = \lambda^2 - 4\lambda + 3 = 0 \qquad \lambda = 3 \ \text{ou} \ \lambda = 1$$

2. **Vecteurs propres** : pour $\lambda = 3$, $(A - 3I)\vec{v} = \vec{0}$ donne $-x + y = 0$, soit $(1 \,; 1)$. Pour $\lambda = 1$, $x + y = 0$ donne $(1 \,; -1)$.

   Géométriquement, $A$ étire la diagonale d'un facteur 3 et laisse l'autre diagonale telle quelle.

   $$P = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} \qquad D = \begin{pmatrix} 3 & 0 \\ 0 & 1 \end{pmatrix} \qquad P^{-1} = \frac{1}{2}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$$

3. **Puissance** : $D^5$ se calcule case par case ($3^5 = 243$, $1^5 = 1$).

   $$A^5 = P\,D^5\,P^{-1} = \frac{1}{2}\begin{pmatrix} 243 + 1 & 243 - 1 \\ 243 - 1 & 243 + 1 \end{pmatrix} = \begin{pmatrix} 122 & 121 \\ 121 & 122 \end{pmatrix}$$

   Contrôle avec $n = 1$ : la même formule redonne $\frac{1}{2}\begin{pmatrix} 4 & 2 \\ 2 & 4 \end{pmatrix} = A$ ✓.

::: demonstration

**Données.** $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$.

**On cherche.** Les valeurs propres, les vecteurs propres, puis $A^5$.

**Raisonnement.** Démonstration directe : les valeurs propres donnent la diagonalisation, puis on élève $D$ à la puissance 5.

On utilise ces deux formules :

$$\det(A - \lambda I) = 0 \qquad A^n = P\,D^n\,P^{-1}$$

:::: calcul Les valeurs propres
- [3] On calcule le déterminant et on développe le carré :

  $$(2 - \lambda)^2 - 1 = \lambda^2 - 4\lambda + 3 = 0$$

- [4] Le discriminant vaut $16 - 12 = 4$ ; les racines sont :

  $$\lambda = \frac{4 \pm 2}{2}$$

- [1] On trouve $\lambda_1 = 3$ et $\lambda_2 = 1$.

::::

On range les vecteurs propres $(1 \,; 1)$ et $(1 \,; -1)$ dans $P$, et on élève $D$ à la puissance 5 case par case :

$$D^5 = \begin{pmatrix} 3^5 & 0 \\ 0 & 1^5 \end{pmatrix} = \begin{pmatrix} 243 & 0 \\ 0 & 1 \end{pmatrix}$$

On calcule le produit $P\,D^5\,P^{-1}$ :

$$A^5 = \frac{1}{2}\begin{pmatrix} 243 + 1 & 243 - 1 \\ 243 - 1 & 243 + 1 \end{pmatrix} = \begin{pmatrix} 122 & 121 \\ 121 & 122 \end{pmatrix}$$

**Conclusion.** $A = P\,D\,P^{-1}$ avec $\lambda = 3$ et $\lambda = 1$, et $A^5 = \begin{pmatrix} 122 & 121 \\ 121 & 122 \end{pmatrix}$.

:::

```python run
MATRIX = [[2, 1], [1, 2]]
EXPONENT = 5


def multiply(left, right):
    """Product of two 2 x 2 matrices."""
    return [[sum(left[row][k] * right[k][column] for k in range(2))
             for column in range(2)]
            for row in range(2)]


power = MATRIX
for _ in range(EXPONENT - 1):
    power = multiply(power, MATRIX)
print("A⁵ =", power)
print("avec les valeurs propres :", (3**5 + 1) // 2, "et", (3**5 - 1) // 2)
```

![1. Le cercle unité et son image par A, une ellipse ; le vecteur (1 ; 0) devient (2 ; 1). 2. Sur la diagonale (1 ; 1), A multiplie par 3 ; sur la diagonale (1 ; −1), A ne change rien](img/algebre-lineaire-graphe-ex2.svg)

**Sur le graphe.**

- **Ellipse.** Le point $(\cos t \,;\, \sin t)$ du cercle va en $(2\cos t + \sin t \,;\, \cos t + 2\sin t)$ : le cercle devient l'ellipse orange.
- **Flèche $(1 \,; 0)$.** Elle va en $(2 \,; 1)$ : elle s'allonge **et** tourne.
- **Diagonales.** Le grand axe est sur $(1 \,; 1)$, à la distance 3 ($\lambda = 3$) ; le petit axe sur $(1 \,; -1)$, à la distance 1 ($\lambda = 1$).
- **Interprétation.** Appliquer $A$ cinq fois multiplie le grand axe par $3^5 = 243$ et laisse le petit à 1 : c'est $D^5$.

## Exercice 4 — Charger trois machines à plein

**Difficulté : 3/5**

Un atelier fabrique trois pièces $P_1$, $P_2$ et $P_3$, en quantités $a$, $b$ et $c$. Chaque pièce passe sur trois machines : un tour, une fraiseuse et une perceuse. Voici les durées, en heures :

| Machine | $P_1$ | $P_2$ | $P_3$ | Heures disponibles |
|---|---|---|---|---|
| Tour | 2 | 1 | 1 | 40 |
| Fraiseuse | 1 | 3 | 1 | 50 |
| Perceuse | 1 | 1 | 2 | 40 |

On veut occuper les trois machines à plein, sans heure perdue.

1. Écrire le système, puis calculer le déterminant de sa matrice.
2. Résoudre le système par le pivot de Gauss.
3. Vérifier le résultat machine par machine.

**Solution**

1. **Système.** $2a + b + c = 40$, $a + 3b + c = 50$ et $a + b + 2c = 40$. Le déterminant vaut 7 : une seule solution.
2. **Pivot.** On trouve $c = 10$, puis $b = 10$ et $a = 10$.
3. **Vérification.** Tour : $20 + 10 + 10 = 40$ h ; fraiseuse : $10 + 30 + 10 = 50$ h ; perceuse : $10 + 10 + 20 = 40$ h.

::: demonstration

**Données.** $2a + b + c = 40$ ; $a + 3b + c = 50$ ; $a + b + 2c = 40$.

**On cherche.** Le déterminant de la matrice du système, puis $(a \,; b \,; c)$.

**Raisonnement.** Démonstration directe : développement du déterminant selon la première ligne, puis pivot de Gauss et remontée.

**Étape 1.** On développe selon la première ligne. Le deuxième terme est retiré :

$$\det A = a_{11}(a_{22}a_{33} - a_{23}a_{32}) - a_{12}(a_{21}a_{33} - a_{23}a_{31}) + a_{13}(a_{21}a_{32} - a_{22}a_{31})$$

On remplace par les durées du tableau :

$$\det A = 2\,(3 \times 2 - 1 \times 1) - 1\,(1 \times 2 - 1 \times 1) + 1\,(1 \times 1 - 3 \times 1) = 10 - 1 - 2 = 7$$

**Étape 2.**

:::: calcul Pivot de Gauss
- [3] On place la perceuse en tête pour avoir un pivot égal à 1 : $a + b + 2c = 40$.
- [4] On retire cette ligne à la fraiseuse : $2b - c = 10$ ; on retire deux fois cette ligne au tour : $-b - 3c = -40$.
- [4] On ajoute la moitié de $2b - c = 10$ à $-b - 3c = -40$ : $-3{,}5\,c = -35$, donc $c = 10$.
- [1] On remonte : $2b = 10 + 10$, donc $b = 10$, puis $a = 40 - 10 - 20$, d'où :

  $$(a \,; b \,; c) = (10 \,; 10 \,; 10)$$

::::

**Conclusion.** Le déterminant vaut 7, la solution est unique : 10 pièces de chaque sorte occupent exactement les trois machines.

:::

```python run
TIMES = ((2, 1, 1), (1, 3, 1), (1, 1, 2))   # hours per part, rows = machines
HOURS = (40, 50, 40)                          # available hours
MACHINES = ("tour", "fraiseuse", "perceuse")


def det3(m):
    """Determinant of a 3 x 3 matrix by the first row."""
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def gauss(m, b):
    """Solve m x = b by Gaussian elimination with partial pivoting."""
    rows = [list(row) + [value] for row, value in zip(m, b)]
    n = len(rows)
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(rows[r][col]))
        rows[col], rows[pivot] = rows[pivot], rows[col]
        for r in range(col + 1, n):
            factor = rows[r][col] / rows[col][col]
            rows[r] = [x - factor * y for x, y in zip(rows[r], rows[col])]
    x = [0.0] * n
    for r in reversed(range(n)):
        known = sum(rows[r][k] * x[k] for k in range(r + 1, n))
        x[r] = (rows[r][n] - known) / rows[r][r]
    return x


print(f"det = {det3(TIMES)}")
quantities = gauss(TIMES, HOURS)
print("(a ; b ; c) =", " ; ".join(f"{q:g}" for q in quantities))
for name, row in zip(MACHINES, TIMES):
    print(f"{name} : {sum(t * q for t, q in zip(row, quantities)):g} h")
```

![Exercice 4 : heures occupées sur chaque machine par 10 pièces P1 (bleu), 10 pièces P2 (orange) et 10 pièces P3 (vert) ; tour 20 + 10 + 10 = 40 h, fraiseuse 10 + 30 + 10 = 50 h, perceuse 10 + 10 + 20 = 40 h : les trois machines sont occupées à plein](img/algebre-lineaire-machines.svg)

**Sur le graphe.**

- **Barres.** Chaque barre empile les heures prises par les trois pièces sur une machine.
- **Sommets.** Les hauteurs atteignent exactement 40 h, 50 h et 40 h, les heures disponibles.
- **Interprétation.** Le déterminant non nul garantit que ces quantités sont les seules qui remplissent les trois machines.

## Exercice 5 — La disponibilité d'une machine à long terme

**Difficulté : 4/5**

Chaque matin, une presse est soit en marche, soit en panne. Si elle marche, elle marche encore le lendemain avec la probabilité 0,9. Si elle est en panne, elle est réparée dans la journée avec la probabilité 0,5. On note $p_n$ et $q_n$ les probabilités de marche et de panne le jour $n$. On a alors :

$$\begin{pmatrix} p_{n+1} \\ q_{n+1} \end{pmatrix} = M \begin{pmatrix} p_n \\ q_n \end{pmatrix} \quad \text{avec} \quad M = \begin{pmatrix} 0{,}9 & 0{,}5 \\ 0{,}1 & 0{,}5 \end{pmatrix}$$

Le jour 0, la presse sort de révision : $p_0 = 1$ et $q_0 = 0$.

1. Calculer les valeurs propres de $M$.
2. Trouver un vecteur propre pour chacune.
3. Décomposer $(1 \,; 0)$ sur ces vecteurs propres et en déduire $p_n$.
4. À long terme, quelle est la probabilité que la presse marche un jour donné ? On l'appelle sa **disponibilité**.

**Solution**

1. **Valeurs propres.** $\det(M - \lambda I) = \lambda^2 - 1{,}4\,\lambda + 0{,}4 = (\lambda - 1)(\lambda - 0{,}4)$ : $\lambda_1 = 1$ et $\lambda_2 = 0{,}4$.
2. **Vecteurs propres.** $\vec{v}_1 = (5 \,; 1)$ pour 1 et $\vec{v}_2 = (1 \,; -1)$ pour 0,4.
3. **Décomposition.** $(1 \,; 0) = \tfrac{1}{6}\,\vec{v}_1 + \tfrac{1}{6}\,\vec{v}_2$, donc $p_n = 5/6 + (1/6) \times 0{,}4^n$ : 1 ; 0,9 ; 0,86 ; 0,844…
4. **Long terme.** $0{,}4^n$ tend vers 0 : $p_n$ tend vers $5/6 \approx 0{,}833$, soit une disponibilité d'environ 83,3 %.

::: demonstration

**Données.** $M = \begin{pmatrix} 0{,}9 & 0{,}5 \\ 0{,}1 & 0{,}5 \end{pmatrix}$ ; $(p_0 \,; q_0) = (1 \,; 0)$.

**On cherche.** Les éléments propres de $M$, puis l'expression de $p_n$ et sa limite.

**Raisonnement.** Démonstration directe : on calcule les valeurs propres et les vecteurs propres, puis on écrit le vecteur de départ avec eux.

**Étape 1.** Pour une matrice $2 \times 2$, $\det(M - \lambda I)$ vaut $\lambda^2 - t\,\lambda + \det M$. Le nombre $t$ est la **trace**, la somme de la diagonale. Ici, $t = 1{,}4$ et $\det M = 0{,}45 - 0{,}05 = 0{,}4$ :

$$\lambda^2 - 1{,}4\,\lambda + 0{,}4 = (\lambda - 1)(\lambda - 0{,}4)$$

**Étape 2.** Pour $\lambda = 1$, la première ligne de $M - I$ donne $-0{,}1\,x + 0{,}5\,y = 0$, soit $x = 5y$ : $\vec{v}_1 = (5 \,; 1)$. Pour $\lambda = 0{,}4$, elle donne $0{,}5\,x + 0{,}5\,y = 0$ : $\vec{v}_2 = (1 \,; -1)$.

**Étape 3.**

:::: calcul Décomposer puis itérer
- [3] On cherche $\alpha$ et $\beta$ avec $\alpha\,(5 \,; 1) + \beta\,(1 \,; -1) = (1 \,; 0)$ : la seconde coordonnée donne $\alpha = \beta$, la première $6\alpha = 1$.
- [4] Donc $\alpha = \beta = 1/6$. Appliquer $M$ multiplie $\vec{v}_1$ par 1 et $\vec{v}_2$ par 0,4 : après $n$ jours, $(p_n \,; q_n) = \tfrac{1}{6}\,\vec{v}_1 + \tfrac{1}{6} \times 0{,}4^n\,\vec{v}_2$.
- [1] La première coordonnée donne :

  $$p_n = \frac{5}{6} + \frac{1}{6} \times 0{,}4^n$$

::::

**Étape 4.** Comme $0 < 0{,}4 < 1$, $0{,}4^n$ tend vers 0 et $p_n$ tend vers $5/6$.

**Conclusion.** La presse marche environ 83,3 % des jours à long terme ; l'écart à cette valeur est divisé par 2,5 chaque jour.

:::

```python run
MATRIX = ((0.9, 0.5), (0.1, 0.5))
START = (1.0, 0.0)
DAYS = 8

state = START
for day in range(DAYS + 1):
    print(f"jour {day} : p = {state[0]:.4f}".replace(".", ","))
    state = (MATRIX[0][0] * state[0] + MATRIX[0][1] * state[1],
             MATRIX[1][0] * state[0] + MATRIX[1][1] * state[1])
trace = MATRIX[0][0] + MATRIX[1][1]
det = MATRIX[0][0] * MATRIX[1][1] - MATRIX[0][1] * MATRIX[1][0]
print(f"trace {trace:.1f}, det {det:.1f}".replace(".", ","))
print(f"limite 5/6 = {5 / 6:.3f}".replace(".", ","))
```

![Exercice 5 : probabilité pₙ que la machine marche le jour n, partant de p₀ = 1 ; pₙ = 5/6 + (1/6) × 0,4ⁿ : 1 ; 0,9 ; 0,86 ; 0,844 ; 0,8376… ; la suite tend vers 5/6 ≈ 0,833, la disponibilité à long terme (valeur propre 1), l'écart fond d'un facteur 0,4 par jour (seconde valeur propre)](img/algebre-lineaire-disponibilite.svg)

**Sur le graphe.**

- **Points bleus.** La probabilité de marche part de 1 et descend jour après jour.
- **Pointillés verts.** Elle se rapproche de 5/6 sans jamais passer dessous.
- **Interprétation.** La valeur propre 1 donne la limite, la valeur propre 0,4 la vitesse. En une semaine, l'écart devient négligeable.

## Exercice 6 — Contraintes principales dans un arbre

**Difficulté : 4/5**

Un arbre est une barre ronde qui transmet une rotation. Celui-ci est fixé à gauche. À droite, une force $F$ le plie et un couple $C$ le tord. Dans la matière, une **contrainte** est une force par unité de surface, en mégapascals (MPa). Au point M, à la surface, le calcul donne :

- une traction de **80 MPa** selon l'axe de l'arbre, car la force $F$ étire le dessus ;
- un cisaillement de **30 MPa**, car la torsion fait glisser les sections les unes sur les autres.

![1. Arbre encastré, chargé par une force F (flexion) et un couple C (torsion), avec le point M à la surface. 2. Élément de matière en M : traction de 80 MPa selon x et cisaillement de 30 MPa. 3. Le même élément tourné d'environ 18,4° : traction de 90 MPa et compression de 10 MPa](img/algebre-lineaire-contraintes.svg)

Dans le repère du dessin, on range ces contraintes dans une matrice, le **tenseur des contraintes** (en MPa) :

$$\sigma = \begin{pmatrix} 80 & 30 \\ 30 & 0 \end{pmatrix}$$

Sur la diagonale, les tractions selon $x$ et $y$ ; hors diagonale, le cisaillement. La matrice est symétrique : le cisaillement est le même sur les deux faces.

1. Trouver les **contraintes principales**, c'est-à-dire les valeurs propres de $\sigma$.
2. Trouver la direction de la plus grande, et l'angle qu'elle fait avec l'axe de l'arbre.
3. Le matériau supporte 120 MPa en traction. La pièce tient-elle en ce point ? Quelle erreur ferait-on en regardant seulement les 80 MPa ?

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

   La deuxième ligne, $30\,x - 90\,y = 0$, vaut $-3$ fois la première : elle donne la même chose. Les solutions sont donc toutes sur une même droite. On en choisit une simple : $x = 3$, d'où $y = 1$, et le vecteur $\vec{v} = (3 \,; 1)$.

   **Passer du vecteur à l'angle.** Le vecteur $(3 \,; 1)$ avance de 3 selon l'axe de l'arbre et monte de 1. Dans le triangle rectangle qu'il forme avec l'axe $x$, la tangente de l'angle vaut côté opposé sur côté adjacent :

   $$\tan\theta = \frac{1}{3}$$

   $$\theta = \arctan\frac{1}{3} \approx 18{,}4°$$

   La deuxième direction principale, celle de $\sigma_2 = -10$, est **perpendiculaire** à la première, car la matrice est symétrique : c'est le vecteur $(-1 \,; 3)$, à $18{,}4° + 90° = 108{,}4°$ de l'axe.

   **Contrôle avec une autre formule.** En résistance des matériaux (RDM), on trouve cet angle directement par

   $$\tan 2\theta = \frac{2\,\tau}{\sigma_x - \sigma_y} = \frac{2 \times 30}{80 - 0} = 0{,}75$$

   $$2\theta \approx 36{,}9° \qquad \theta \approx 18{,}4° \;✓$$

   Les deux méthodes donnent le même angle.

   C'est le dessin 3 : dans un repère tourné d'environ 18,4°, la matrice devient diagonale. Le cisaillement disparaît ; la matière est seulement **tirée** à 90 MPa dans une direction et **comprimée** à 10 MPa dans la direction perpendiculaire.

3. **Vérification de la pièce** : la plus grande traction vaut 90 MPa, sous les 120 MPa que le matériau supporte. La pièce tient, avec un coefficient de sécurité de $120 / 90 \approx 1{,}3$.

   Avec les 80 MPa seuls, on oublierait 10 MPa, soit environ 11 % de la contrainte réelle. La torsion augmente la traction dans la direction inclinée.

::: demonstration

**Données.** $\sigma = \begin{pmatrix} 80 & 30 \\ 30 & 0 \end{pmatrix}$ (MPa) ; résistance admise 120 MPa.

**On cherche.** Les contraintes principales, la direction de la plus grande et le coefficient de sécurité.

**Raisonnement.** Démonstration directe : les valeurs propres donnent les contraintes principales, puis un vecteur propre donne leur direction.

On note $\sigma_x$ la traction et $\tau$ le cisaillement ; la traction selon $y$ est nulle. L'équation des valeurs propres s'écrit :

$$\lambda^2 - \sigma_x\,\lambda - \tau^2 = 0 \qquad \lambda = \frac{\sigma_x \pm \sqrt{\sigma_x^2 + 4\,\tau^2}}{2}$$

:::: calcul Les contraintes principales
- [3] On remplace $\sigma_x = 80$ et $\tau = 30$ :

  $$\lambda^2 - 80\lambda - 900 = 0$$

- [4] Le discriminant vaut $6\,400 + 3\,600 = 10\,000$, de racine 100 :

  $$\lambda = \frac{80 \pm 100}{2}$$

- [1] On trouve $\sigma_1 = 90$ et $\sigma_2 = -10$.

::::

Pour la direction de $\sigma_1$, on résout la première ligne de $(\sigma - 90\,I)\,\vec{v} = \vec{0}$ :

$$-10\,x + 30\,y = 0$$

On choisit $x = 3$ ; l'équation donne $y = 1$, et la tangente de l'angle vaut :

$$\tan\theta = \frac{1}{3}$$

On compare la plus grande traction à la résistance admise :

$$\frac{120}{90} \approx 1{,}3$$

**Conclusion.** Contraintes principales $\sigma_1 = 90$ MPa et $\sigma_2 = -10$ MPa ; $\sigma_1$ agit à $\theta \approx 18{,}4°$ de l'axe ; la pièce tient, avec un coefficient de sécurité d'environ 1,3.

:::

```python run
from math import atan2, degrees, hypot

TENSION = 80    # MPa, along the shaft
SHEAR = 30      # MPa
STRENGTH = 120  # MPa

centre = TENSION / 2
radius = hypot(TENSION / 2, SHEAR)
largest, smallest = centre + radius, centre - radius
angle = degrees(atan2(largest - TENSION, SHEAR))
safety = STRENGTH / largest
print(f"σ1 = {largest:.0f} MPa ; σ2 = {smallest:.0f} MPa")
print(f"θ = {angle:.1f}° ; sécurité = {safety:.1f}".replace(".", ","))
```

![1. Parabole p(λ) = λ² − 80λ − 900, qui coupe l'axe en −10 et 90, avec son sommet en λ = 40. 2. Cercle de Mohr de centre 40 et de rayon 50, qui passe par (80 ; 30) et (0 ; −30) et coupe l'axe en −10 et 90 ; angle 2θ ≈ 36,9° au centre](img/algebre-lineaire-graphe-ex3.svg)

**Sur le graphe.**

- **Parabole.** À gauche, $p(\lambda) = \lambda^2 - 80\lambda - 900$ coupe l'axe aux deux contraintes principales, $-10$ et $90$ ; son sommet est en $\lambda = 40$, la moitié de la trace.
- **Cercle de Mohr.** À droite, ce cercle est un dessin qui donne les contraintes dans toutes les directions. Son centre est en $(80 + 0)/2 = 40$ ; il passe par $(80 \,; 30)$, donc son rayon vaut $R = \sqrt{40^2 + 30^2} = 50$.
- **Intersections.** Il coupe l'axe en $40 + 50 = 90$ et $40 - 50 = -10$ : les deux valeurs propres.
- **Angle.** Au centre, $\tan 2\theta = 30/40 = 0{,}75$, soit $2\theta \approx 36{,}9°$, le double de $\theta \approx 18{,}4°$.
- **Interprétation.** Sur le cercle de Mohr, les angles sont doublés : la formule de RDM donne donc $2\theta$.

**Décision : l'arbre tient en ce point pour la traction. Avant de le fabriquer, on vérifie aussi le cisaillement, avec les critères du cours de résistance des matériaux.**

## Exercice 7 — Étalonner un capteur de force (exercice pivot : métrologie)

**Difficulté : 5/5**

Un capteur de force donne une tension électrique. Pour savoir traduire cette tension en force, on applique quatre forces connues $F$ et on note la tension $U$. Cette opération s'appelle un **étalonnage** :

| $F$ (kN) | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| $U$ (mV) | 0,1 | 2,0 | 4,1 | 5,8 |

On cherche une droite $U = a\,F + b$. Aucune mesure ne doit s'écarter de cette droite de plus de 0,15 mV.

![Exercice 7, les mesures d'étalonnage du capteur de force (schéma) : charges F = 0, 1, 2, 3 kN, tensions mesurées U = 0,1 ; 2,0 ; 4,1 ; 5,8 mV ; les quatre points ne sont pas exactement alignés : le système de 4 équations à 2 inconnues a, b n'a pas de solution exacte](img/algebre-lineaire-etalonnage.svg)

**Rappel.** Un résidu est l'écart entre une mesure et la droite. La [droite des moindres carrés](../fil-5-algorithmique/moindres-carres.md) rend la somme des carrés des résidus la plus petite possible ; elle passe par le point moyen. La [moyenne](../fil-4-statistiques/statistiques-descriptives.md) d'une série est la somme des valeurs divisée par leur nombre.

1. Écrire les quatre équations $a\,F_i + b = U_i$ sous la forme $A\,\vec{x} = \vec{b}$, avec $A$ de taille $4 \times 2$. Pourquoi ce système n'a-t-il pas de solution exacte ?
2. Les moindres carrés reviennent à résoudre $A^{\mathsf{T}}A\,\vec{x} = A^{\mathsf{T}}\vec{b}$, où $A^{\mathsf{T}}$ est la **transposée** de $A$ : ses lignes sont les colonnes de $A$. Calculer $A^{\mathsf{T}}A$ et $A^{\mathsf{T}}\vec{b}$.
3. Résoudre ce système $2 \times 2$ et vérifier que la droite passe par le point moyen.
4. Calculer les résidus. Le capteur est-il accepté ? Quelle force correspond à une mesure de 3,0 mV ?

**Solution**

1. **Système.** $A = \begin{pmatrix} 0 & 1 \\ 1 & 1 \\ 2 & 1 \\ 3 & 1 \end{pmatrix}$, $\vec{x} = (a \,; b)$, $\vec{b} = (0{,}1 \,; 2{,}0 \,; 4{,}1 \,; 5{,}8)$. Les deux premières équations imposent $b = 0{,}1$ et $a = 1{,}9$, ce qui donne $3{,}9$ au lieu de $4{,}1$ pour la troisième : pas de solution exacte.
2. **Équations normales.** $A^{\mathsf{T}}A = \begin{pmatrix} 14 & 6 \\ 6 & 4 \end{pmatrix}$ et $A^{\mathsf{T}}\vec{b} = (27{,}6 \,; 12)$.
3. **Droite.** Le déterminant vaut 20 ; on trouve $a = 1{,}92$ mV/kN et $b = 0{,}12$ mV. Au point moyen $(1{,}5 \,; 3)$ : $1{,}92 \times 1{,}5 + 0{,}12 = 3$.
4. **Résidus.** Les écarts valent $-0{,}02$ ; $-0{,}04$ ; $+0{,}14$ ; $-0{,}08$ mV : le plus grand, 0,14 mV, reste sous 0,15 mV. Une mesure de 3,0 mV correspond à $F = (3{,}0 - 0{,}12) / 1{,}92 = 1{,}5$ kN.

::: demonstration

**Données.** Points $(0 \,; 0{,}1)$, $(1 \,; 2{,}0)$, $(2 \,; 4{,}1)$, $(3 \,; 5{,}8)$ ; modèle $U = a\,F + b$ ; écart admis 0,15 mV.

**On cherche.** $a$ et $b$ par les moindres carrés, les résidus, puis la force qui correspond à 3,0 mV.

**Raisonnement.** Démonstration directe : produit de matrices, inverse d'une matrice $2 \times 2$, puis calcul des résidus.

**Étape 1, les produits.** Chaque coefficient de $A^{\mathsf{T}}A$ est une somme sur les quatre mesures : $\sum F_i^2 = 0 + 1 + 4 + 9 = 14$, $\sum F_i = 6$ et le nombre de mesures vaut 4. De même, $\sum F_i U_i = 0 + 2{,}0 + 8{,}2 + 17{,}4 = 27{,}6$ et $\sum U_i = 12$.

**Étape 2, la résolution.**

:::: calcul Résoudre les équations normales
- [3] Le déterminant vaut $14 \times 4 - 6 \times 6 = 20$, non nul : la solution est unique.
- [4] Avec l'inverse d'une matrice $2 \times 2$ : $a = (4 \times 27{,}6 - 6 \times 12) / 20 = 38{,}4 / 20 = 1{,}92$.
- [4] De même : $b = (14 \times 12 - 6 \times 27{,}6) / 20 = 2{,}4 / 20 = 0{,}12$.
- [1] La droite d'étalonnage est donc :

  $$U = 1{,}92\,F + 0{,}12$$

::::

**Étape 3, le point moyen.** Les moyennes valent $\bar{F} = 6 / 4 = 1{,}5$ et $\bar{U} = 12 / 4 = 3$. La seconde équation normale, divisée par 4, s'écrit $1{,}5\,a + b = 3$ : la droite passe toujours par le point moyen.

**Étape 4, les résidus.** On calcule $U_i - (1{,}92\,F_i + 0{,}12)$ : $0{,}1 - 0{,}12 = -0{,}02$, $2{,}0 - 2{,}04 = -0{,}04$, $4{,}1 - 3{,}96 = 0{,}14$ et $5{,}8 - 5{,}88 = -0{,}08$. Leur somme est nulle, comme toujours avec les moindres carrés.

**Conclusion.** La droite $U = 1{,}92\,F + 0{,}12$ s'écarte d'au plus 0,14 mV des mesures : le capteur est accepté. Une tension de 3,0 mV correspond à 1,5 kN.

:::

```python run
FORCES = (0, 1, 2, 3)              # kN
VOLTAGES = (0.1, 2.0, 4.1, 5.8)    # mV
MAX_RESIDUAL = 0.15                # mV
READING = 3.0                      # mV


def fr(value, digits=2):
    """Number with a French decimal comma."""
    return f"{value:.{digits}f}".replace(".", ",")


s_ff = sum(f * f for f in FORCES)
s_f = sum(FORCES)
n = len(FORCES)
s_fu = sum(f * u for f, u in zip(FORCES, VOLTAGES))
s_u = sum(VOLTAGES)
det = s_ff * n - s_f * s_f
slope = (n * s_fu - s_f * s_u) / det
offset = (s_ff * s_u - s_f * s_fu) / det
residuals = [u - (slope * f + offset) for f, u in zip(FORCES, VOLTAGES)]
worst = max(abs(r) for r in residuals)
verdict = "accepté" if worst <= MAX_RESIDUAL else "refusé"
print(f"AᵀA = ({s_ff} {s_f} ; {s_f} {n}) ; det = {det}")
print(f"Aᵀb = ({fr(s_fu, 1)} ; {fr(s_u, 1)})")
print(f"U = {fr(slope)} F + {fr(offset)}")
print("résidus :", " ; ".join(fr(r) for r in residuals), "mV")
print(f"plus grand résidu {fr(worst)} mV -> {verdict}")
print(f"{fr(READING, 1)} mV -> F = {fr((READING - offset) / slope)} kN")
```

![Exercice 7, résultats à l'échelle : droite des moindres carrés U = 1,92 F + 0,12 obtenue en résolvant AᵀA (a ; b) = Aᵀb avec AᵀA = (14 6 ; 6 4) et Aᵀb = (27,6 ; 12) ; elle passe par le point moyen (1,5 ; 3) ; résidus −0,02 ; −0,04 ; +0,14 ; −0,08 mV (traits rouges), le plus grand vaut 0,14 mV](img/algebre-lineaire-etalonnage-graphe.svg)

**Sur le graphe.**

- **Droite.** La droite violette passe au milieu des quatre points, par le point moyen vert.
- **Résidus.** Les écarts verticaux sont si petits qu'on les distingue à peine ; le plus grand, +0,14 mV, est au point $F = 2$ kN.
- **Interprétation.** Les points sont presque alignés : la droite suffit pour traduire une tension en force.

**Décision : on accepte le capteur et on programme la conversion F = (U − 0,12) / 1,92.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Calculez le déterminant de la matrice de lignes $(4 \,; 3)$ et $(2 \,; 5)$.
2. Le système $\boldsymbol{x + 2y = 3}$ et $\boldsymbol{2x + 4y = 7}$ a-t-il une solution ?
3. Résolvez le système $\boldsymbol{x + 2y = 4}$ et $\boldsymbol{2x + y = 5}$.
4. Une matrice transforme $(2 \,; 1)$ en $(8 \,; 4)$. Quelle valeur propre avez-vous trouvée ?
5. Cette question vient du cours sur le changement de base et les nombres complexes. Où va le point $(2 \,; 3)$ quand on multiplie son affixe par $i$ ?

**Solution**

1. **14.** On calcule 20 moins 6. À revoir : [Le déterminant et la matrice inverse](#le-determinant-et-la-matrice-inverse).
2. **Non.** Le double de la première équation donne 6, pas 7. À revoir : [Le déterminant dit si on peut revenir en arrière](#le-determinant-dit-si-on-peut-revenir-en-arriere).
3. **x = 2 et y = 1.** Ce sont les prix du café et du croissant du début du cours. À revoir : [Résoudre un système](#resoudre-un-systeme).
4. **4.** Le vecteur garde sa direction et devient 4 fois plus long. À revoir : [Les valeurs propres et les vecteurs propres](#les-valeurs-propres-et-les-vecteurs-propres).
5. **(−3 ; 2).** Multiplier par $i$ fait un quart de tour. À revoir : [Changement de base](changement-de-base-complexes.md).

## L'essentiel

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
- À quoi cela sert : répartir une charge, planifier des machines, prévoir des pannes, régler un capteur.
- Image mentale : une machine qui transforme les flèches, et les directions où elle ne fait qu'étirer.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Mettre un équilibre en équations | forces, puis moments autour de chaque axe | Exemple travaillé |
| Savoir si un système a une solution unique | $\det A \ne 0$ | Exemple travaillé, Exercice 1 |
| Résoudre un système 3 × 3 | pivot de Gauss, puis remonter | Exemple travaillé, Exercice 4 |
| Résoudre un système 2 × 2 | $\vec{x} = A^{-1}\vec{b}$ | Exercice 2 |
| Calculer une puissance $A^n$ | $P\,D^n\,P^{-1}$ | Exercice 3 |
| Trouver un état limite | vecteur propre de la valeur propre 1 | Exercice 5 |
| Ajuster une droite à des mesures | $A^{\mathsf{T}}A\,\vec{x} = A^{\mathsf{T}}\vec{b}$ | Exercice 7 |
| Trouver les contraintes principales | valeurs et vecteurs propres de $\sigma$ | Exercice 6 |

# Ressources et liens

## Sources du cours

Exo7 est un site de cours écrits par des professeurs d'université.

- [*Matrices et applications linéaires*, Exo7, d'après un cours de Sophie Chemla, réécrit par Arnaud Bodin](https://exo7.emath.fr/cours/ch_matlin.pdf) : produit de deux matrices.
- [*Matrices*, Exo7, d'après des cours d'Eva Bayer-Fluckiger et de Sophie Chemla, révisés par Arnaud Bodin](https://exo7.emath.fr/cours/ch_matrices.pdf) : matrice inverse.
- [*Systèmes linéaires*, Exo7, d'après des cours d'Eva Bayer-Fluckiger et de Sophie Chemla, révisés par Arnaud Bodin](https://exo7.emath.fr/cours/ch_syslin.pdf) : pivot de Gauss.
- [*Diagonalisation*, Exo7, d'après des cours de Sandra Delaunay et d'Alexis Tchoudjem, revus par Arnaud Bodin](https://exo7.emath.fr/cours/ch_diagon.pdf) : valeurs propres et diagonalisation.

## Vidéos et liens

- [Vidéo — Exo7 (Université de Lille) : Matrices, partie 5 : inverse d'une matrice, systèmes linéaires](https://pod.univ-lille.fr/exo7/video/1672-matrices-partie-5-inverse-dune-matrice-systemes-lineaires-et-matrices-elementaires/)
- [Vidéo — Exo7 (Université de Lille) : Matrices et applications linéaires, partie 3 : matrice d'une application linéaire](https://pod.univ-lille.fr/exo7/video/2757-matrices-et-applications-lineaires-partie-3-matrice-dune-application-lineaire/)
- [Yvan Monka — Matrices et systèmes (mathématiques expertes)](https://www.youtube.com/results?search_query=yvan+monka+matrices+syst%C3%A8mes)
- [YouTube — diagonalisation d'une matrice, cours](https://www.youtube.com/results?search_query=diagonalisation+matrice+cours+valeurs+propres)
- [YouTube — contraintes principales, cercle de Mohr](https://www.youtube.com/results?search_query=contraintes+principales+cercle+de+mohr+cours)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
