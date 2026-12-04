---
titre: Algèbre linéaire (F212) : résoudre, inverser, trouver les bonnes directions
niveau: avance
tags: [but-gmp, F212, matrices, systèmes linéaires, déterminant, inverse, diagonalisation, RDM]
ordre: 9
resume: Une matrice transforme des vecteurs. Résoudre un système d'équilibre (PFS) par le pivot ou l'inverse, savoir quand c'est possible (déterminant), puis diagonaliser pour trouver les directions principales d'un état de contraintes.
---

> **Fil rouge 2 (géométrie & vecteurs)** · **Fiche PPN : F212 (S2)** · **Vient de** : [matrices et rotations](matrices-rotations.md) · [changement de base](changement-de-base-complexes.md) · [géométrie de l'espace](geometrie-espace.md) · second degré (fil 1) · **Sert à** : [torseurs et statique](torseurs-statique.md), fonctions de plusieurs variables (F311), courbes (F411), RDM

# Ce que la notion représente

Une **matrice** est une machine qui prend un vecteur et en rend un autre. Une rotation en est une ; un système d'équations aussi : « quelles forces $\vec{x}$ donnent ces efforts $\vec{b}$ ? » s'écrit $A\,\vec{x} = \vec{b}$.

L'algèbre linéaire répond à trois questions sur cette machine :

```mermaid
flowchart TB
    A["Matrice A<br/>transforme<br/>les vecteurs"] --> Q1["Peut-on revenir<br/>en arrière ?<br/>det A ≠ 0"]
    A --> Q2["Quel vecteur<br/>donne b ?<br/>x = A⁻¹·b"]
    A --> Q3["Quelles directions<br/>sont seulement<br/>allongées ?"]
    Q3 --> D["Diagonaliser<br/>A = P·D·P⁻¹"]
```

> **À retenir** : $\det A \ne 0$ veut dire « la machine n'écrase rien », donc on peut l'inverser et le système a **une seule** solution. Diagonaliser, c'est trouver **la base où la matrice ne fait qu'allonger**.

# Les formules

**Produit** d'une matrice par un vecteur, puis de deux matrices (ligne × colonne) :

$$\begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} ax + by \\ cx + dy \end{pmatrix} \qquad (AB)_{ij} = \sum_k a_{ik}\,b_{kj}$$

**Déterminant** et **inverse** d'une matrice $2 \times 2$ :

$$\det\begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc \qquad \begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \frac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$$

**Système linéaire** : si $\det A \ne 0$,

$$A\,\vec{x} = \vec{b} \iff \vec{x} = A^{-1}\,\vec{b}$$

En $3 \times 3$ et au-delà, on résout plutôt par le **pivot de Gauss** : on combine les lignes pour faire apparaître des zéros sous la diagonale, puis on remonte.

**Valeurs et vecteurs propres** : $A\,\vec{v} = \lambda\,\vec{v}$ ($\vec{v}$ est seulement multiplié par $\lambda$).

$$\det(A - \lambda I) = 0 \qquad A = P\,D\,P^{-1} \qquad A^n = P\,D^n\,P^{-1}$$

$D$ est diagonale (les $\lambda$), et les colonnes de $P$ sont les vecteurs propres.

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

Le cours sur les rotations faisait tourner des vecteurs avec une matrice. Ici, on se sert des matrices dans l'autre sens : retrouver les inconnues d'un équilibre, et choisir le repère où le calcul devient simple. Le second degré revient même : pour une matrice $2 \times 2$, $\det(A - \lambda I) = 0$ est une équation du second degré.

# Exemple travaillé

**Réactions d'appui d'une plaque.** Le PFS donne trois équations pour trois réactions (N) :

$$\begin{cases} R_1 + R_2 + R_3 = 900 \\ 2R_1 + R_2 = 1\,200 \\ R_2 + 3R_3 = 675 \end{cases} \qquad A = \begin{pmatrix} 1 & 1 & 1 \\ 2 & 1 & 0 \\ 0 & 1 & 3 \end{pmatrix}$$

1. **Une seule solution ?** On développe selon la première ligne :

   $$\det A = 1\,(3 - 0) - 1\,(6 - 0) + 1\,(2 - 0) = -1 \ne 0$$

2. **Pivot** : $L_2 \leftarrow L_2 - 2L_1$ donne $-R_2 - 2R_3 = -600$. Puis $L_3 \leftarrow L_3 + L_2$ donne $R_3 = 75$.

3. **Remonter** :

   $$R_3 = 75 \qquad R_2 = 600 - 2 \times 75 = 450 \qquad R_1 = 900 - 450 - 75 = 375$$

4. **Vérification** : $2 \times 375 + 450 = 1\,200$ ✓ et $450 + 3 \times 75 = 675$ ✓.

# Pièges classiques

> **Piège classique** : croire que $AB = BA$. Le produit de matrices ne commute pas : tourner puis translater n'est pas translater puis tourner. Garder l'ordre des facteurs, toujours.

> **Piège n°2** : diviser par une matrice. $A\vec{x} = \vec{b}$ ne donne pas $\vec{x} = \vec{b} / A$, mais $\vec{x} = A^{-1}\vec{b}$, et seulement si $\det A \ne 0$. Avec $\det A = 0$, il y a zéro ou une infinité de solutions : en mécanique, c'est le signe d'un système **hyperstatique** ou d'une liaison mal modélisée.

> **Piège n°3** : oublier qu'un vecteur propre est une **direction**. $(3 \,; 1)$ et $(6 \,; 2)$ sont le même vecteur propre. On en choisit un, souvent le plus simple, ou de longueur 1.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Inverse 2 × 2

Résoudre $\begin{cases} 3x + y = 10 \\ 2x + y = 7 \end{cases}$ avec la matrice inverse.

**Solution**

1. **Matrice et déterminant** : $A = \begin{pmatrix} 3 & 1 \\ 2 & 1 \end{pmatrix}$, $\det A = 3 - 2 = 1 \ne 0$.

2. **Inverse** :

   $$A^{-1} = \frac{1}{1}\begin{pmatrix} 1 & -1 \\ -2 & 3 \end{pmatrix}$$

3. **Solution** :

   $$\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 1 & -1 \\ -2 & 3 \end{pmatrix}\begin{pmatrix} 10 \\ 7 \end{pmatrix} = \begin{pmatrix} 3 \\ 1 \end{pmatrix}$$

   Vérification : $9 + 1 = 10$ ✓ et $6 + 1 = 7$ ✓.

## Exercice 2 — Diagonaliser pour calculer une puissance

Soit $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$. Diagonaliser $A$, puis calculer $A^5$.

**Solution**

1. **Valeurs propres** : $\det(A - \lambda I) = (2 - \lambda)^2 - 1 = \lambda^2 - 4\lambda + 3 = 0$, donc $\lambda = 3$ ou $\lambda = 1$.

2. **Vecteurs propres** : pour $\lambda = 3$, $-x + y = 0$ donne $(1 \,; 1)$. Pour $\lambda = 1$, $x + y = 0$ donne $(1 \,; -1)$.

   $$P = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} \qquad D = \begin{pmatrix} 3 & 0 \\ 0 & 1 \end{pmatrix} \qquad P^{-1} = \frac{1}{2}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$$

3. **Puissance** : $D^5$ se calcule case par case ($3^5 = 243$, $1^5 = 1$).

   $$A^5 = P\,D^5\,P^{-1} = \frac{1}{2}\begin{pmatrix} 243 + 1 & 243 - 1 \\ 243 - 1 & 243 + 1 \end{pmatrix} = \begin{pmatrix} 122 & 121 \\ 121 & 122 \end{pmatrix}$$

   Contrôle avec $n = 1$ : la même formule redonne $\frac{1}{2}\begin{pmatrix} 4 & 2 \\ 2 & 4 \end{pmatrix} = A$ ✓.

## Exercice 3 — Contraintes principales dans une pièce (exercice pivot : RDM)

**Énoncé.** En un point d'une pièce chargée, l'état de contraintes plan s'écrit, dans le repère du dessin (MPa) :

$$\sigma = \begin{pmatrix} 80 & 30 \\ 30 & 0 \end{pmatrix}$$

Le 80 est une traction selon $x$, le 30 un cisaillement.

1. Trouver les **contraintes principales** (valeurs propres de $\sigma$).
2. Trouver la direction de la plus grande, et l'angle qu'elle fait avec l'axe $x$.
3. Le matériau admet 120 MPa en traction. La pièce tient-elle en ce point ?

**Solution**

1. **Valeurs propres** :

   $$\det(\sigma - \lambda I) = (80 - \lambda)(0 - \lambda) - 900 = \lambda^2 - 80\lambda - 900 = 0$$

   $$\lambda = \frac{80 \pm \sqrt{6\,400 + 3\,600}}{2} = \frac{80 \pm 100}{2} \qquad \sigma_1 = 90 \text{ MPa} \qquad \sigma_2 = -10 \text{ MPa}$$

   Contrôle : $90 + (-10) = 80$ (la trace) et $90 \times (-10) = -900$ (le déterminant) ✓.

2. **Direction de $\sigma_1$** : $(80 - 90)\,x + 30\,y = 0$ donne $y = x/3$, soit le vecteur $(3 \,; 1)$.

   $$\theta = \arctan\frac{1}{3} \approx 18{,}4°$$

   Dans le repère tourné de 18,4°, la matrice devient diagonale : le matériau est seulement **tiré** (90 MPa) dans une direction et **comprimé** (10 MPa) dans l'autre, sans cisaillement.

3. **Vérification** : la plus grande traction vaut 90 MPa, sous les 120 MPa admis : la pièce tient, avec un coefficient de sécurité de $120 / 90 \approx 1{,}3$. Regarder seulement le 80 du dessin aurait sous-estimé la contrainte de plus de 11 %.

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
- En GMP : réactions d'appui (PFS), changements de repère, contraintes principales en RDM.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Savoir si un système a une solution unique | $\det A \ne 0$ | Exemple travaillé |
| Résoudre un système 3 × 3 | pivot de Gauss, puis remonter | Exemple travaillé |
| Résoudre un système 2 × 2 | $\vec{x} = A^{-1}\vec{b}$ | Exercice 1 |
| Calculer une puissance $A^n$ | $P\,D^n\,P^{-1}$ | Exercice 2 |
| Trouver les contraintes principales | valeurs et vecteurs propres de $\sigma$ | Exercice 3 |

# Ressources et liens

- [Yvan Monka — Matrices et systèmes (maths expertes)](https://www.youtube.com/results?search_query=yvan+monka+matrices+syst%C3%A8mes)
- [YouTube — diagonalisation d'une matrice, cours](https://www.youtube.com/results?search_query=diagonalisation+matrice+cours+valeurs+propres)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
