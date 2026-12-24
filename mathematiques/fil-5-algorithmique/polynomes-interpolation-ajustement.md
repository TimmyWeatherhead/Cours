---
id: Timmy-MAT-ALG-PINT-001
titre: Polynômes d'interpolation et d'ajustement : faire passer une courbe par des mesures
niveau: avance
classe: BAC+1
filiere: [BUT, prépa, licence]
tags: [but-gmp, F115, F212, interpolation, polynômes de Lagrange, matrice de Vandermonde, phénomène de Runge, moindres carrés, ajustement polynomial, came, usure d'outil]
metiers: [Méthodes, Conception mécanique et calcul, Maintenance]
ordre: 5
resume: Vous connaissez quelques points d'une courbe et vous cherchez une formule. Si les points sont exacts, un seul polynôme assez simple passe par tous : c'est l'interpolation. Si ce sont des mesures, on cherche la parabole qui passe au plus près : c'est l'ajustement. On s'en sert pour dessiner une came, suivre l'usure d'un outil ou choisir une pompe.
---

> **Fil rouge 5 (logique & algorithmique)** · **Fiche PPN : F115, F212** · **Vient de** : [Polynômes du second degré](../fil-1-linearite/polynomes-second-degre.md) (fil 1) · [Moindres carrés](moindres-carres.md) · **Sert à** : [Algèbre linéaire](../fil-2-geometrie-vecteurs/algebre-lineaire.md) (fil 2, systèmes linéaires) · [Formule de Taylor](../fil-1-linearite/formule-taylor.md) (fil 1, une autre approximation polynomiale) · [Formes quadratiques et éléments finis](../fil-1-linearite/polynomes-formes-quadratiques-elements-finis.md) (fil 1, fonctions de forme)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources R1.03 puis R2.04 « Mathématiques appliquées et outils scientifiques » (fonctions, statistiques, calcul matriciel et systèmes linéaires) ; repère : fiches F115 (ajustement par la méthode des moindres carrés) et F212 (systèmes linéaires) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021 ; Programmes de mathématiques des classes préparatoires scientifiques de première année (BO spécial n° 1 du 11 février 2021) · MPSI et MP2I, chapitre « Polynômes et fractions rationnelles », sous-partie g) « Formule d'interpolation de Lagrange » (existence et unicité, expression de P) ; l'ajustement par les moindres carrés y est un approfondissement ; Licence Mathématiques, fiche nationale RNCP40113 (France compétences) · bloc BC07 « Modéliser et résoudre des problèmes avec des outils théoriques »

**À la fin de ce cours, vous saurez :**

- trouver le polynôme qui passe par des points donnés (exercices 1, 2 et 4) ;
- choisir entre interpoler et ajuster (exercice 3) ;
- imposer aussi des pentes (exercice 5) ;
- ajuster une parabole et lire ses résidus (exercices 3, 6 et 7) ;
- tirer d'une courbe ajustée une décision d'atelier (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une table de mesures ne se calcule pas

À l'atelier, beaucoup de grandeurs ne sont connues que par quelques valeurs. Le plan impose trois points d'une came. On relève l'usure d'un outil de tournage toutes les cinq minutes, au microscope. Une machine de mesure tridimensionnelle (MMT) palpe cinq points.

Entre deux valeurs, on ne sait rien. Pour calculer une valeur intermédiaire, une pente ou une aire, il faut une **formule** qui passe par ces valeurs, ou tout près.

<!-- zone-niveau pourquoi-un-polynome : Première → BAC+1 -->
::: niveau Première
On choisit le plus souvent une fonction **polynôme**, comme la fonction du second degré $P(x) = 1 + 3{,}5x - 1{,}5x^2$ qui passe par les trois points de la came $(0 \,;\, 1)$, $(1 \,;\, 3)$ et $(2 \,;\, 2)$.

- **Calculer une valeur.** Il suffit d'additions et de multiplications : $P(1{,}5) = 1 + 5{,}25 - 3{,}375 = 2{,}875$.
- **Calculer une pente.** Avec la règle $(x^n)' = n\,x^{n-1}$ vue en première, $P'(x) = 3{,}5 - 3x$ : la pente de la courbe en $x = 1$ vaut $P'(1) = 0{,}5$.
- **Calculer une aire.** L'aire sous la courbe se calcule aussi exactement, avec les primitives étudiées en terminale.
:::

::: niveau Terminale
On choisit le plus souvent une fonction **polynôme**, comme $P(x) = 1 + 3{,}5x - 1{,}5x^2$, qui passe par les trois points de la came $(0 \,;\, 1)$, $(1 \,;\, 3)$ et $(2 \,;\, 2)$.

- **Évaluer.** Additions et multiplications suffisent : $P(1{,}5) = 2{,}875$.
- **Dériver.** $(x^n)' = n\,x^{n-1}$ donne $P'(x) = 3{,}5 - 3x$, donc une pente $P'(1) = 0{,}5$ en $x = 1$.
- **Intégrer.** Une primitive de $P$ est $x + 1{,}75x^2 - 0{,}5x^3$, d'où $\int_0^2 P(x)\,\mathrm{d}x = 2 + 7 - 4 = 5$ : la valeur moyenne de $P$ sur $[0 \,;\, 2]$ vaut $5 \div 2 = 2{,}5$.
:::

::: niveau BAC+1
On choisit presque toujours un **polynôme** $P(x) = a_0 + a_1 x + a_2 x^2 + \dots + a_n x^n$, pour trois raisons :

- **Évaluer.** $P(x)$ ne demande que des additions et des multiplications : un tableur ou une commande numérique le calcule directement.
- **Dériver.** La règle $(x^k)' = k\,x^{k-1}$ donne tout de suite une pente ou une vitesse.
- **Intégrer.** Une primitive de $x^k$ est $x^{k+1} / (k+1)$ : une aire ou une valeur moyenne se calcule exactement.
:::

::: facile
On connaît une grandeur en quelques points seulement.
On veut une formule pour calculer entre ces points.
On choisit un **polynôme**.
Un polynôme se calcule avec des additions et des multiplications.
Il se dérive et il s'intègre facilement.
:::

## Passer par les points, ou passer près

Il y a deux façons de faire passer une courbe par des points.

<!-- zone-niveau interpoler-ajuster : Première → BAC+1 -->
::: niveau Première
**Interpoler**, c'est tracer une courbe qui passe **exactement** par chaque point. Exemple : la parabole $P(x) = 1 + 3{,}5x - 1{,}5x^2$ passe par les trois points imposés par le plan, $(0 \,;\, 1)$, $(1 \,;\, 3)$ et $(2 \,;\, 2)$ : on vérifie $P(1) = 1 + 3{,}5 - 1{,}5 = 3$.

**Ajuster**, c'est passer **au plus près** de mesures un peu imprécises. Pour cinq mesures, de $(0 \,;\, 0{,}9)$ à $(4 \,;\, 9{,}5)$, la parabole $y = 1 + 0{,}1x + 0{,}5x^2$ ne touche qu'un point. Les écarts entre mesure et courbe, appelés **résidus**, valent $-0{,}1$ ; $0{,}2$ ; $0$ ; $-0{,}2$ ; $0{,}1$.
:::

::: niveau Terminale
**Interpoler**, c'est passer **exactement** par chaque point, quand les points sont sûrs : la parabole $P(x) = 1 + 3{,}5x - 1{,}5x^2$ passe par les trois cotes du plan $(0 \,;\, 1)$, $(1 \,;\, 3)$ et $(2 \,;\, 2)$.

**Ajuster**, c'est passer **au plus près** de mesures entachées d'erreur. Pour cinq mesures, de $(0 \,;\, 0{,}9)$ à $(4 \,;\, 9{,}5)$, la parabole $y = 1 + 0{,}1x + 0{,}5x^2$ laisse les résidus $-0{,}1$ ; $0{,}2$ ; $0$ ; $-0{,}2$ ; $0{,}1$. Elle rend la plus petite possible la somme de leurs carrés, ici $0{,}1$.
:::

::: niveau BAC+1
**Interpoler**, c'est passer **exactement** par chaque point. On le fait quand les points sont imposés (une cote du plan) ou très précis. **Ajuster**, c'est passer **au plus près** des points, sans forcément en toucher aucun. On le fait quand les points sont des mesures, avec leur petite erreur.
:::

**Ce que cela représente.**

- **Données.** Dessin 1 : trois points $(0 \,;\, 1)$, $(1 \,;\, 3)$, $(2 \,;\, 2)$. Dessin 2 : cinq mesures, de $(0 \,;\, 0{,}9)$ à $(4 \,;\, 9{,}5)$.
- **Méthode.** On cherche dans les deux cas une parabole $y = a + bx + cx^2$, qui n'a que trois coefficients.
- **Résultat.** À gauche, $P(x) = 1 + 3{,}5x - 1{,}5x^2$ passe par les trois points. À droite, $y = 1 + 0{,}1x + 0{,}5x^2$ laisse des résidus entre $-0{,}2$ et $0{,}2$.
- **Interprétation.** Trois coefficients permettent de tenir trois conditions. Avec cinq points, la parabole ne peut plus que s'en approcher : on ajuste.

![1. Interpoler : la parabole P(x) = 1 + 3,5x − 1,5x² passe par les trois points (0 ; 1), (1 ; 3), (2 ; 2). 2. Ajuster : la parabole y = 1 + 0,1x + 0,5x² passe au plus près de cinq mesures, avec des résidus −0,1 ; 0,2 ; 0 ; −0,2 ; 0,1](img/polyi-idee.svg)

::: facile
**Interpoler**, c'est passer par tous les points.
**Ajuster**, c'est passer le plus près possible des points.
On interpole des points sûrs.
On ajuste des mesures un peu fausses.
:::

## Autant de conditions que de coefficients

<!-- zone-niveau conditions-coefficients : Première → BAC+1 -->
::: niveau Première
Deux points fixent une droite $y = mx + p$ : deux nombres à trouver, deux conditions. Une fonction du second degré $ax^2 + bx + c$ a trois coefficients : il faut trois points.

Exemple : les fonctions du second degré qui s'annulent en 0 et en 2 s'écrivent $a\,x(x - 2)$. Un troisième point fixe $a$ : pour passer par $(1 \,;\, 3)$, il faut $a \times 1 \times (-1) = 3$, donc $a = -3$. Avec plus de points que de coefficients, on ne peut qu'ajuster.
:::

::: niveau Terminale
Deux points fixent une droite, trois points fixent une parabole $y = a_0 + a_1 x + a_2 x^2$ : trois coefficients, trois conditions. Pour $(0 \,;\, 1)$, $(1 \,;\, 3)$ et $(2 \,;\, 2)$ :

$$a_0 = 1 \qquad a_0 + a_1 + a_2 = 3 \qquad a_0 + 2a_1 + 4a_2 = 2$$

Avec $a_0 = 1$, il reste $a_1 + a_2 = 2$ et $2a_1 + 4a_2 = 1$, d'où $2a_2 = 1 - 4$ : $a_2 = -1{,}5$ et $a_1 = 3{,}5$.

Cette parabole est la seule. La différence de deux solutions serait de degré au plus 2 et s'annulerait en 0, 1 et 2. Or un polynôme non nul a au plus autant de racines que son degré (mathématiques expertes). Cette différence est donc nulle. Avec plus de points que de coefficients, on ajuste.
:::

::: niveau BAC+1
Deux points fixent une droite, trois points fixent une parabole. Un polynôme de degré au plus $n$ a $n + 1$ coefficients $a_0, a_1, \dots, a_n$. Chaque point impose une égalité $P(x_i) = y_i$.

Avec $n + 1$ points, on a autant d'équations que d'inconnues : on peut interpoler. Avec plus de points que de coefficients, on a trop d'équations : on ajuste.
:::

```mermaid
flowchart TB
    M["Points connus<br/>(xᵢ ; yᵢ)"] --> E["Points exacts<br/>n + 1 points"]
    M --> B["Mesures bruitées<br/>beaucoup de points"]
    E --> L["Interpoler :<br/>Lagrange, Vandermonde"]
    B --> A["Ajuster :<br/>moindres carrés"]
    L --> P["Polynôme P(x)"]
    A --> P
    P --> U["Évaluer, dériver,<br/>intégrer"]
```

> **À retenir** :
>
> - **Points exacts.** Par $n + 1$ points d'abscisses distinctes passe **un seul** polynôme de degré au plus $n$ : on interpole.
> - **Mesures bruitées.** On ne passe pas par chaque point : on **ajuste** un polynôme de petit degré par les moindres carrés.

::: facile
Avec 2 points, on trace une droite.
Avec 3 points, on trace une parabole.
Plus de points que de coefficients : on ajuste.
:::

# Les formules

## La base de Lagrange

On se donne $n + 1$ abscisses **distinctes** $x_0, x_1, \dots, x_n$. Pour chaque indice $i$, on fabrique un polynôme qui vaut 1 en $x_i$ et 0 en toutes les autres abscisses :

$$L_i(x) = \prod_{j \neq i} \frac{x - x_j}{x_i - x_j}$$

Le symbole $\prod$ désigne un produit : on multiplie les fractions pour tous les $j$ de 0 à $n$, sauf $j = i$. Chaque $L_i$ est un produit de $n$ facteurs du premier degré : c'est un polynôme de degré $n$.

Le **polynôme d'interpolation de Lagrange** est la somme des $L_i$, chacun multiplié par la valeur à atteindre :

$$P(x) = \sum_{i=0}^{n} y_i\,L_i(x)$$

Exemple avec les trois points $(0 \,;\, 1)$, $(1 \,;\, 3)$, $(2 \,;\, 2)$.

:::: calcul La base de Lagrange pour les abscisses 0, 1, 2
- [3] Pour $L_0$, on garde les facteurs $j = 1$ et $j = 2$ :

  $$L_0(x) = \frac{x - 1}{0 - 1} \times \frac{x - 2}{0 - 2} = \frac{(x - 1)(x - 2)}{2}$$

- [3] Pour $L_1$, on garde $j = 0$ et $j = 2$ :

  $$L_1(x) = \frac{x - 0}{1 - 0} \times \frac{x - 2}{1 - 2} = -x(x - 2)$$

- [3] Pour $L_2$, on garde $j = 0$ et $j = 1$ :

  $$L_2(x) = \frac{x - 0}{2 - 0} \times \frac{x - 1}{2 - 1} = \frac{x(x - 1)}{2}$$

- [4] On développe chaque polynôme de la base :

  $$L_0(x) = 0{,}5x^2 - 1{,}5x + 1 \qquad L_1(x) = -x^2 + 2x \qquad L_2(x) = 0{,}5x^2 - 0{,}5x$$

- [3] On forme la somme pondérée par les ordonnées 1, 3 et 2 :

  $$P(x) = 1 \times L_0(x) + 3 \times L_1(x) + 2 \times L_2(x)$$

- [4] On multiplie, puis on regroupe les termes de même degré :

  $$P(x) = (0{,}5 - 3 + 1)\,x^2 + (-1{,}5 + 6 - 1)\,x + 1$$

- [1] Le polynôme d'interpolation :

  $$P(x) = 1 + 3{,}5x - 1{,}5x^2$$

::::

**Ce que cela représente.**

- **Données.** Les abscisses 0, 1, 2 et les ordonnées 1, 3, 2.
- **Méthode.** Chaque $L_i$ vaut 1 en $x_i$ et 0 ailleurs, par exemple $L_1(0) = 0$, $L_1(1) = -1 \times (-1) = 1$ et $L_1(2) = 0$.
- **Résultat.** En $x = 1$, seul $L_1$ ne s'annule pas, donc $P(1) = 3 \times L_1(1) = 3$.
- **Interprétation.** Dans la somme, chaque $L_i$ « allume » sa propre valeur $y_i$ et « éteint » les autres (dessin 2).

![1. La base de Lagrange pour les abscisses 0, 1, 2 : L₀ = (x − 1)(x − 2)/2, L₁ = −x(x − 2), L₂ = x(x − 1)/2 valent 1 en leur abscisse et 0 aux deux autres. 2. Les pointillés 1·L₀, 3·L₁, 2·L₂ et leur somme P(x) = 1 + 3,5x − 1,5x², qui passe par (0 ; 1), (1 ; 3), (2 ; 2)](img/polyi-lagrange.svg)

::: demonstration La formule des polynômes de base

**Données.** $n + 1$ abscisses $x_0, \dots, x_n$ deux à deux distinctes, et un indice $i$ fixé.

**On cherche.** Le polynôme $L_i$ de degré au plus $n$ qui vaut 1 en $x_i$ et 0 en toutes les autres abscisses.

**Raisonnement.** Démonstration directe : les zéros imposés donnent les facteurs, la valeur 1 donne le coefficient.

**Étape 1, les facteurs.** Le polynôme $L_i$ s'annule en chaque $x_j$ avec $j \neq i$. Il est donc divisible par chaque $x - x_j$. Cela fait $n$ facteurs, et le degré est au plus $n$ : il ne reste qu'une constante $C$ devant le produit.

$$L_i(x) = C \prod_{j \neq i} (x - x_j)$$

**Étape 2, le coefficient.**

:::: calcul La constante C
- [3] On impose $L_i(x_i) = 1$ :

  $$C \prod_{j \neq i} (x_i - x_j) = 1$$

- [4] Les abscisses sont distinctes, donc aucun facteur $x_i - x_j$ n'est nul : on peut diviser par le produit.

  $$C = \frac{1}{\prod_{j \neq i} (x_i - x_j)}$$

- [1] On remplace $C$ et on range les facteurs deux par deux :

  $$L_i(x) = \prod_{j \neq i} \frac{x - x_j}{x_i - x_j}$$

::::

**Conclusion.** Il n'existe qu'un seul polynôme $L_i$ qui convient, et c'est celui de la formule. Chaque facteur est un quotient de deux longueurs : $L_i(x)$ n'a pas d'unité, et $P(x)$ a l'unité des $y_i$.

**Source.** [Jean-Paul Calvi, *Analyse numérique*, université de Toulouse, chapitre I « Interpolation de Lagrange », théorème 1 et polynômes fondamentaux de Lagrange](https://www.math.univ-toulouse.fr/~calvi/NumericalAnalysis/JPC_LAnaNum_0_7_0.pdf)

:::

## Existence et unicité du polynôme d'interpolation

**Théorème.** Soit $n + 1$ réels $x_0, \dots, x_n$ deux à deux distincts et $n + 1$ réels $y_0, \dots, y_n$. Il existe un **unique** polynôme $P$ de degré au plus $n$ tel que $P(x_i) = y_i$ pour tout $i$.

La preuve utilise une propriété des polynômes vue en début de prépa. Un polynôme non nul de degré au plus $n$ a **au plus $n$ racines**.

Le programme de MPSI et MP2I l'énonce ainsi : « Le nombre de racines d'un polynôme non nul est majoré par son degré » ([chapitre « Polynômes et fractions rationnelles », sous-partie c)](https://www.education.gouv.fr/bo/21/Special1/ESRS2035779A.htm)). En complément, vous pouvez lire le résumé de cours de [Bibm@th](https://www.bibmath.net/ressources/index.php?action=affiche&quoi=mathsup%2Fcours%2Fpolynome.html).

::: demonstration Existence et unicité du polynôme d'interpolation de Lagrange

**Données.** $n + 1$ abscisses $x_0, \dots, x_n$ deux à deux distinctes et $n + 1$ valeurs $y_0, \dots, y_n$.

**On cherche.** Un polynôme $P$ de degré au plus $n$ tel que $P(x_j) = y_j$ pour tout $j$, et la preuve qu'il est seul.

**Raisonnement.** Démonstration directe pour l'existence, en construisant $P$ avec la base de Lagrange ; démonstration par l'absurde pour l'unicité, en comptant les racines d'une différence.

**Étape 1, existence.** On pose $P(x) = \sum_{i=0}^{n} y_i\,L_i(x)$. C'est une somme de polynômes de degré $n$, donc un polynôme de degré au plus $n$.

:::: calcul Valeur de P en une abscisse x_j
- [3] Pour $i \neq j$, le produit $L_i(x_j)$ contient le facteur d'indice $j$ :

  $$\frac{x_j - x_j}{x_i - x_j} = 0$$

- [4] Ce facteur existe bien : son dénominateur $x_i - x_j$ n'est pas nul, car les abscisses sont distinctes. Donc $L_i(x_j) = 0$.
- [3] Pour $i = j$, chaque facteur vaut 1 :

  $$\frac{x_j - x_k}{x_j - x_k} = 1 \qquad (k \neq j)$$

- [4] Donc $L_j(x_j) = 1$. On remplace dans la somme :

  $$P(x_j) = y_j \times 1 + \sum_{i \neq j} y_i \times 0$$

- [1] Pour tout $j$ :

  $$P(x_j) = y_j$$

::::

**Étape 2, unicité.** Supposons qu'un autre polynôme $Q$, de degré au plus $n$, vérifie aussi $Q(x_j) = y_j$ pour tout $j$, avec $Q \neq P$. On pose $D = P - Q$ ; c'est un polynôme de degré au plus $n$, non nul. Pour tout $j$ :

$$D(x_j) = P(x_j) - Q(x_j) = y_j - y_j = 0$$

Les $n + 1$ abscisses distinctes sont donc $n + 1$ racines de $D$. Or un polynôme non nul de degré au plus $n$ a au plus $n$ racines. Cela contredit $n + 1 > n$. La supposition est fausse, donc $Q = P$.

**Conclusion.** Pour $n + 1$ abscisses distinctes, il existe un et un seul polynôme de degré au plus $n$ qui prend les valeurs $y_0, \dots, y_n$ : c'est $P(x) = \sum_{i=0}^{n} y_i\,L_i(x)$.

**Source.** [Programme de mathématiques MPSI et MP2I, BO spécial n° 1 du 11 février 2021, chapitre « Polynômes et fractions rationnelles », sous-partie g) « Formule d'interpolation de Lagrange »](https://www.education.gouv.fr/bo/21/Special1/ESRS2035779A.htm)

:::

```python run
def lagrange_value(xs, ys, x):
    """Value at x of the Lagrange interpolation polynomial."""
    total = 0.0
    for i, x_i in enumerate(xs):
        weight = 1.0
        for j, x_j in enumerate(xs):
            if j != i:
                weight *= (x - x_j) / (x_i - x_j)
        total += ys[i] * weight
    return total


def fr(value):
    return f"{round(value, 4):g}".replace(".", ",")


xs = [0, 1, 2]
ys = [1, 3, 2]
for x in xs:
    print(f"P({x}) = {fr(lagrange_value(xs, ys, x))}")
for x in [0.5, 1.5, 3]:
    developed = 1 + 3.5 * x - 1.5 * x**2
    print(f"x = {fr(x)} : Lagrange {fr(lagrange_value(xs, ys, x))}, forme développée {fr(developed)}")
```

Le programme retrouve $P(0) = 1$, $P(1) = 3$, $P(2) = 2$, puis les mêmes valeurs par la base de Lagrange et par $1 + 3{,}5x - 1{,}5x^2$ : par exemple $P(3) = -2$ des deux façons.

## Le même polynôme par un système : la matrice de Vandermonde

On peut aussi chercher directement les coefficients de $P(x) = a_0 + a_1 x + \dots + a_n x^n$. Chaque point donne une équation linéaire en $a_0, \dots, a_n$ :

$$a_0 + a_1\,x_i + a_2\,x_i^2 + \dots + a_n\,x_i^n = y_i$$

On obtient un système de $n + 1$ équations à $n + 1$ inconnues. Sa matrice, de lignes $(1, x_i, x_i^2, \dots, x_i^n)$, s'appelle la **matrice de Vandermonde**. Son déterminant vaut le produit des écarts entre abscisses :

$$\det V = \prod_{i < j} (x_j - x_i)$$

Il n'est pas nul quand les abscisses sont distinctes : le système a une solution unique, celle du théorème. On résout ce système comme dans le cours d'[algèbre linéaire](../fil-2-geometrie-vecteurs/algebre-lineaire.md), par substitution ou par le pivot de Gauss.

:::: calcul Le système de Vandermonde pour (0 ; 1), (1 ; 3), (2 ; 2)
- [3] On écrit $P(x_i) = y_i$ pour chaque point, avec $P(x) = a + bx + cx^2$ :

  $$a = 1 \qquad a + b + c = 3 \qquad a + 2b + 4c = 2$$

- [4] On remplace $a$ par 1 dans les deux dernières équations :

  $$b + c = 2 \qquad 2b + 4c = 1$$

- [4] On retranche deux fois la première de ces équations à la seconde :

  $$2c = 1 - 4 = -3$$

- [3] On en déduit $c = -1{,}5$, puis $b = 2 - c$ :

  $$b = 2 + 1{,}5 = 3{,}5$$

- [1] Les coefficients sont ceux trouvés par Lagrange :

  $$a = 1 \qquad b = 3{,}5 \qquad c = -1{,}5$$

::::

**Ce que cela représente.**

- **Données.** Les trois conditions $P(0) = 1$, $P(1) = 3$, $P(2) = 2$, une par couleur (dessin 1).
- **Méthode.** Chaque condition devient une ligne de la matrice ; le déterminant se calcule avec les écarts entre abscisses :

  $$\det V = (1 - 0)(2 - 0)(2 - 1) = 2$$

- **Résultat.** $\det V = 2 \neq 0$, donc une solution unique : $a = 1$, $b = 3{,}5$, $c = -1{,}5$.
- **Interprétation.** Lagrange donne $P$ sans résoudre de système ; Vandermonde donne directement ses coefficients. Les deux méthodes trouvent le même polynôme, puisqu'il est unique.

![1. Les trois conditions P(0) = 1, P(1) = 3, P(2) = 2 sur P(x) = a + bx + cx², une couleur par point. 2. Le système de Vandermonde : lignes (1, 0, 0), (1, 1, 1), (1, 2, 4), second membre (1, 3, 2), déterminant (1 − 0)(2 − 0)(2 − 1) = 2, solution a = 1, b = 3,5, c = −1,5](img/polyi-vandermonde.svg)

::: demonstration Le déterminant de Vandermonde

**Données.** Des abscisses $x_0, x_1, \dots$ ; on note $V_n$ le déterminant de la matrice de lignes $(1, x_i, x_i^2, \dots, x_i^n)$, pour $i$ de 0 à $n$.

**On cherche.** La valeur de $V_n$, et le cas où il est nul.

**Raisonnement.** Démonstration par récurrence sur $n$ : on regarde le déterminant comme un polynôme en la dernière abscisse.

**Étape 1, initialisation.** Pour $n = 1$, la matrice a deux lignes, $(1, x_0)$ et $(1, x_1)$ :

$$V_1 = x_1 - x_0$$

La formule est vraie.

**Étape 2, hérédité.** On suppose la formule vraie pour $V_{n-1}$. Si deux des abscisses $x_0, \dots, x_{n-1}$ sont égales, deux lignes sont égales : les deux membres sont nuls. On les suppose donc distinctes.

:::: calcul De V_{n−1} à V_n
- [3] On remplace la dernière abscisse $x_n$ par une variable $t$, et on note $R(t)$ le déterminant obtenu. En le développant selon sa dernière ligne, $R$ est un polynôme de degré au plus $n$ en $t$.
- [4] Le coefficient de $t^n$ est le déterminant formé avec les $n$ premières lignes et les $n$ premières colonnes : c'est $V_{n-1}$.
- [4] Pour $t = x_j$ avec $j < n$, deux lignes sont égales, donc $R(x_j) = 0$. On connaît ainsi $n$ racines distinctes de $R$ :

  $$R(t) = V_{n-1} \prod_{j=0}^{n-1} (t - x_j)$$

- [1] On remplace $t$ par $x_n$ :

  $$V_n = V_{n-1} \prod_{j=0}^{n-1} (x_n - x_j)$$

::::

Le produit $V_{n-1}$ contient tous les écarts entre les $n$ premières abscisses ; le nouveau facteur ajoute tous ceux qui contiennent $x_n$. La formule est donc vraie pour $V_n$.

**Conclusion.** Pour tout $n \geq 1$, $V_n = \prod_{i < j} (x_j - x_i)$. Un produit est nul quand un de ses facteurs est nul : $V_n \neq 0$ exactement quand les abscisses sont deux à deux distinctes. Le système a alors une solution unique. Les équations gardent l'unité des $y_i$.

**Source.** [Jean-Paul Calvi, *Analyse numérique*, université de Toulouse, chapitre I « Interpolation de Lagrange », exercice 43 « Déterminant de Vandermonde et interpolation de Lagrange »](https://www.math.univ-toulouse.fr/~calvi/NumericalAnalysis/JPC_LAnaNum_0_7_0.pdf)

:::

## La limite de l'interpolation : le phénomène de Runge

On pourrait croire qu'en prenant plus de points, le polynôme d'interpolation colle mieux à la courbe. C'est faux en général. Le mathématicien Carl Runge l'a montré en 1901 avec la fonction

$$f(x) = \frac{1}{1 + 25x^2}$$

sur $[-1 \,;\, 1]$, interpolée en des points équidistants. Plus le degré monte, plus le polynôme **oscille** près des bords.

**Ce que cela représente.**

- **Données.** La fonction $f$ (en bleu) et ses polynômes d'interpolation $P_4$ (5 points) et $P_{10}$ (11 points), en orange.
- **Méthode.** On compare $P_{10}$ et $f$ près du bord, en $x = 0{,}94$ :

  $$f(0{,}94) = \frac{1}{1 + 25 \times 0{,}8836} \approx 0{,}043$$

- **Résultat.** $P_{10}(0{,}94) \approx 1{,}96$, alors que $f(0{,}94) \approx 0{,}04$. Avec 5 points, l'écart maximal n'était que de $\approx 0{,}44$.
- **Interprétation.** Ici, passer du degré 4 au degré 10 a multiplié l'erreur maximale par plus de quatre. On interpole donc avec un **petit degré**, ou on choisit d'autres abscisses ([interpolation de Tchebychev](https://www.bibmath.net/dico/index.php?action=affiche&quoi=.%2Fi%2Finterpolationtchebychev.html)).

![Phénomène de Runge pour f(x) = 1/(1 + 25x²) sur [−1 ; 1]. 1. Avec 5 points équidistants, P₄ s'écarte de f d'au plus ≈ 0,44. 2. Avec 11 points équidistants, P₁₀ monte à ≈ 1,96 près de x = ±0,94, où f vaut ≈ 0,04](img/polyi-runge.svg)

D'où vient cette erreur ? Pour une fonction $f$ qui a $n + 1$ dérivées sur $[a \,;\, b]$, on sait l'écrire. Pour chaque $x$, il existe un nombre $\xi$ de $]a \,;\, b[$ tel que :

$$f(x) - P(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!}\,(x - x_0)(x - x_1) \cdots (x - x_n)$$

L'erreur a donc deux causes. Le produit des écarts est grand près des bords quand les points sont équidistants. La dérivée d'ordre $n + 1$ peut grandir plus vite que $(n+1)!$ : c'est ce qui arrive avec la fonction de Runge.

::: demonstration L'erreur d'interpolation

**Données.** Une fonction $f$ dérivable $n + 1$ fois sur $[a \,;\, b]$, des abscisses distinctes $x_0, \dots, x_n$ de cet intervalle et le polynôme d'interpolation $P$. On note $w(t) = (t - x_0) \cdots (t - x_n)$.

**On cherche.** Une expression de l'erreur $f(x) - P(x)$.

**Raisonnement.** Démonstration directe : on fabrique une fonction qui s'annule en $n + 2$ points, puis on applique plusieurs fois le théorème de Rolle.

**Étape 1, le cas simple.** Si $x$ est une des abscisses $x_i$, les deux membres sont nuls. On suppose maintenant que $x$ n'est pas une de ces abscisses, donc $w(x) \neq 0$.

**Étape 2, la fonction auxiliaire.** On pose, pour $t$ dans $[a \,;\, b]$ :

$$g(t) = f(t) - P(t) - K\,w(t)$$

On choisit la constante $K$ pour que $g(x) = 0$ :

$$K = \frac{f(x) - P(x)}{w(x)}$$

La fonction $g$ s'annule en $x$ et en chaque $x_i$ : cela fait $n + 2$ points distincts.

**Étape 3, le théorème de Rolle.** Entre deux zéros d'une fonction dérivable, sa dérivée s'annule au moins une fois. Donc $g'$ a au moins $n + 1$ zéros, $g''$ au moins $n$, et ainsi de suite. La dérivée d'ordre $n + 1$ a au moins un zéro, noté $\xi$.

**Étape 4, exploiter ce zéro.**

:::: calcul La dérivée d'ordre n + 1 de g
- [3] Le polynôme $P$ est de degré au plus $n$ : sa dérivée d'ordre $n + 1$ est nulle.
- [4] Le polynôme $w$ est de degré $n + 1$ et de coefficient dominant 1 : sa dérivée d'ordre $n + 1$ est la constante $(n+1)!$.
- [3] On écrit que $g^{(n+1)}(\xi) = 0$ :

  $$f^{(n+1)}(\xi) - K\,(n+1)! = 0$$

- [4] On isole $K$, puis on le remplace par sa définition :

  $$\frac{f(x) - P(x)}{w(x)} = \frac{f^{(n+1)}(\xi)}{(n+1)!}$$

- [1] On multiplie par $w(x)$ :

  $$f(x) - P(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!}\,w(x)$$

::::

**Conclusion.** L'erreur est le produit d'une dérivée de $f$ et des écarts aux abscisses, et elle a l'unité de $f(x)$. Ajouter des points ne la réduit que si la dérivée ne grandit pas trop vite. Cette formule explique le phénomène de Runge, mais elle ne démontre pas à elle seule que l'erreur tend vers l'infini.

**Source.** [Jean-Paul Calvi, *Analyse numérique*, université de Toulouse, chapitre I « Interpolation de Lagrange », théorème 9 (erreur) et théorème 11 (Rolle généralisé)](https://www.math.univ-toulouse.fr/~calvi/NumericalAnalysis/JPC_LAnaNum_0_7_0.pdf)

:::

## L'ajustement par un polynôme de degré 2

Le cours [Moindres carrés](moindres-carres.md) ajustait une **droite**. Quand les points dessinent une courbure, on ajuste une **parabole** $y = a + bx + cx^2$. Pour $N$ points $(x_i \,;\, y_i)$, avec $N > 3$ et au moins trois abscisses distinctes, le résidu du point $i$ est

$$e_i = y_i - (a + b\,x_i + c\,x_i^2)$$

et on cherche $a$, $b$, $c$ qui rendent minimale la somme des carrés des résidus :

$$S(a, b, c) = \sum_{i=1}^{N} \left(y_i - a - b\,x_i - c\,x_i^2\right)^2$$

Le minimum vérifie trois **équations normales**. Elles forment un système linéaire $3 \times 3$ dont les coefficients sont des sommes de puissances des $x_i$ :

$$N\,a + \Big(\sum x_i\Big)\,b + \Big(\sum x_i^2\Big)\,c = \sum y_i$$

$$\Big(\sum x_i\Big)\,a + \Big(\sum x_i^2\Big)\,b + \Big(\sum x_i^3\Big)\,c = \sum x_i\,y_i$$

$$\Big(\sum x_i^2\Big)\,a + \Big(\sum x_i^3\Big)\,b + \Big(\sum x_i^4\Big)\,c = \sum x_i^2\,y_i$$

L'idée de la preuve vient du second degré. Au minimum, on ne peut pas faire mieux en changeant **un seul** coefficient. Or, les deux autres étant fixés, $S$ est un polynôme du second degré en ce coefficient : il doit être à son **sommet**.

::: demonstration Les équations normales de la parabole

**Données.** $N$ points $(x_i \,;\, y_i)$ et la somme $S(a, b, c)$ des carrés des résidus.

**On cherche.** Les conditions que vérifient $a$, $b$, $c$ quand $S$ est minimale.

**Raisonnement.** Démonstration directe : on fixe deux des coefficients. $S$ devient un polynôme du second degré en la troisième inconnue. Son minimum est au sommet de la parabole, en $-B / (2A)$.

**Étape 1, la condition sur $a$.**

:::: calcul S vue comme une fonction de a seul
- [3] On fixe $b$ et $c$ et on note $r_i = y_i - b\,x_i - c\,x_i^2$. Alors $S = \sum (r_i - a)^2$.
- [4] On développe chaque carré et on regroupe selon les puissances de $a$ :

  $$S(a) = N\,a^2 - 2\Big(\sum r_i\Big)\,a + \sum r_i^2$$

- [3] C'est un polynôme du second degré en $a$, avec $A = N > 0$ : son minimum est au sommet $a = -B / (2A)$.
- [4] Ici $B = -2\sum r_i$, donc le sommet vérifie :

  $$N\,a = \sum r_i = \sum y_i - b\sum x_i - c\sum x_i^2$$

- [1] On fait passer les termes en $b$ et $c$ à gauche : c'est la première équation normale.

  $$N\,a + \Big(\sum x_i\Big)\,b + \Big(\sum x_i^2\Big)\,c = \sum y_i$$

::::

**Étape 2, les conditions sur $b$ et $c$.** On fixe $a$ et $c$, et on pose $s_i = y_i - a - c\,x_i^2$. Alors $S = \sum (s_i - b\,x_i)^2$, un polynôme du second degré en $b$ de coefficient $\sum x_i^2 > 0$. Son sommet donne

$$\Big(\sum x_i^2\Big)\,b = \sum x_i\,s_i$$

On remplace $s_i$ et on regroupe : c'est la deuxième équation normale. Le même calcul en $c$, avec le coefficient $\sum x_i^4$, donne la troisième.

**Conclusion.** Si $S$ atteint son minimum en $(a \,;\, b \,;\, c)$, ces trois nombres vérifient les trois équations normales. On admet la réciproque : dès qu'il y a au moins trois abscisses distinctes, ce système a une solution unique, et elle donne bien le minimum.

**Source.** [Université de Strasbourg, *Problème des moindres carrés et régression polynomiale*, licence 3 de mathématiques, techniques d'analyse numérique, 2019-2020, exercice 1](https://irma.math.unistra.fr/~franck/cours/TAN2020/TD_TP_6.pdf). Cet énoncé fait trouver les mêmes équations avec des matrices ; on emploie ici le sommet d'une parabole.

:::

On résout à la main l'exemple du dessin 2 du début : cinq mesures en $x = 0, 1, 2, 3, 4$.

| $x_i$ | 0 | 1 | 2 | 3 | 4 | Somme |
|---|---|---|---|---|---|---|
| $y_i$ | 0,9 | 1,8 | 3,2 | 5,6 | 9,5 | 21 |
| $x_i^2$ | 0 | 1 | 4 | 9 | 16 | 30 |
| $x_i^3$ | 0 | 1 | 8 | 27 | 64 | 100 |
| $x_i^4$ | 0 | 1 | 16 | 81 | 256 | 354 |
| $x_i\,y_i$ | 0 | 1,8 | 6,4 | 16,8 | 38 | 63 |
| $x_i^2\,y_i$ | 0 | 1,8 | 12,8 | 50,4 | 152 | 217 |

Avec $N = 5$ et $\sum x_i = 10$, on écrit les équations normales, puis on élimine les inconnues une à une (pivot de Gauss).

:::: calcul Les équations normales pour x = 0, 1, 2, 3, 4
- [3] On remplace les sommes du tableau dans les trois équations normales :

  $$5a + 10b + 30c = 21$$

  $$10a + 30b + 100c = 63$$

  $$30a + 100b + 354c = 217$$

- [4] On retranche deux fois la première équation à la deuxième :

  $$10b + 40c = 21$$

- [4] On retranche six fois la première équation à la troisième :

  $$40b + 174c = 91$$

- [4] On retranche quatre fois l'équation $10b + 40c = 21$ à l'équation $40b + 174c = 91$ :

  $$14c = 91 - 84 = 7$$

- [3] On en déduit $c = 0{,}5$, puis on remonte : $10b = 21 - 40 \times 0{,}5 = 1$, donc $b = 0{,}1$.
- [4] La première équation donne enfin $a$ :

  $$5a = 21 - 10 \times 0{,}1 - 30 \times 0{,}5 = 5$$

- [1] La parabole des moindres carrés :

  $$y = 1 + 0{,}1x + 0{,}5x^2$$

::::

Le même calcul en Python, sans bibliothèque extérieure : on construit les sommes, puis on résout le système $3 \times 3$ par le pivot de Gauss.

```python run
def solve(matrix, rhs):
    """Gauss elimination with partial pivoting."""
    size = len(matrix)
    rows = [row[:] + [value] for row, value in zip(matrix, rhs)]
    for col in range(size):
        pivot = max(range(col, size), key=lambda r: abs(rows[r][col]))
        rows[col], rows[pivot] = rows[pivot], rows[col]
        for r in range(size):
            if r != col:
                factor = rows[r][col] / rows[col][col]
                rows[r] = [u - factor * v for u, v in zip(rows[r], rows[col])]
    return [rows[i][size] / rows[i][i] for i in range(size)]


def fit_degree_2(xs, ys):
    """Normal equations of the least-squares parabola y = a + b x + c x²."""
    s = [sum(x**p for x in xs) for p in range(5)]
    t = [sum(x**p * y for x, y in zip(xs, ys)) for p in range(3)]
    matrix = [[s[0], s[1], s[2]], [s[1], s[2], s[3]], [s[2], s[3], s[4]]]
    return solve(matrix, t)


def fr(value):
    return f"{round(value, 4) + 0.0:g}".replace(".", ",")


xs = [0, 1, 2, 3, 4]
ys = [0.9, 1.8, 3.2, 5.6, 9.5]
a, b, c = fit_degree_2(xs, ys)
residuals = [y - (a + b * x + c * x**2) for x, y in zip(xs, ys)]
print(f"y = {fr(a)} + {fr(b)} x + {fr(c)} x²")
print("résidus :", " ; ".join(fr(e) for e in residuals))
print("somme des carrés :", fr(sum(e * e for e in residuals)))
```

Le programme affiche $y = 1 + 0{,}1x + 0{,}5x^2$, les résidus $-0{,}1$ ; $0{,}2$ ; $0$ ; $-0{,}2$ ; $0{,}1$ et une somme des carrés de $0{,}1$.

**Ce que cela représente.**

- **Données.** Les cinq mesures, la parabole ajustée et ses résidus (dessin 1).
- **Méthode.** On fixe $a = 1$ et $b = 0{,}1$, et on trace $S$ en fonction de $c$ seul. Ici $\sum e_i\,x_i^2 = 0$, donc :

  $$S(c) = 0{,}1 + 354\,(c - 0{,}5)^2$$

- **Résultat.** Une parabole de sommet $(0{,}5 \,;\, 0{,}1)$ ; par exemple $S(0{,}4) = 0{,}1 + 354 \times 0{,}01 = 3{,}64$.
- **Interprétation.** La valeur $c = 0{,}5$ est l'abscisse du sommet : c'est exactement ce que dit la troisième équation normale (dessin 2).

![1. Les cinq mesures (0 ; 0,9), (1 ; 1,8), (2 ; 3,2), (3 ; 5,6), (4 ; 9,5), la parabole des moindres carrés y = 1 + 0,1x + 0,5x² et les résidus −0,1 ; 0,2 ; 0 ; −0,2 ; 0,1, somme des carrés 0,1. 2. La somme des carrés S(c) = 0,1 + 354(c − 0,5)² quand a = 1 et b = 0,1 sont fixés : une parabole de sommet (0,5 ; 0,1), avec S(0,4) = 3,64](img/polyi-ajustement.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $x_0, \dots, x_n$ | abscisses distinctes des points | positions imposées sur une came |
| $L_i(x)$ | polynôme de base de Lagrange : 1 en $x_i$, 0 ailleurs | poids d'une mesure dans une valeur interpolée |
| $P(x) = \sum y_i\,L_i(x)$ | polynôme d'interpolation, de degré au plus $n$ | profil qui passe par les cotes du plan |
| $V$ | matrice de Vandermonde, lignes $(1, x_i, x_i^2, \dots)$ | système des coefficients du profil |
| $e_i$ | résidu : mesure moins valeur du modèle | écart d'une mesure d'usure à la courbe |
| $S(a, b, c)$ | somme des carrés des résidus | critère de l'ajustement |
| $\sum x_i^k$ | sommes de puissances des abscisses | coefficients des équations normales |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Second degré (1ère)<br/>sommet, racines"] --> N["Interpolation<br/>et ajustement"]
    M["Moindres carrés<br/>droite"] --> N
    N --> A["Algèbre linéaire<br/>systèmes, Vandermonde"]
    N --> T["Formule de Taylor<br/>autre polynôme"]
    N --> G["Atelier : came,<br/>usure, MMT"]
```

Le cours [Polynômes du second degré](../fil-1-linearite/polynomes-second-degre.md) trouvait une parabole qui s'annule en deux réels donnés : c'est déjà une interpolation, avec la forme factorisée. Il donnait aussi le sommet d'une parabole, qui justifie ici les équations normales. Le cours [Moindres carrés](moindres-carres.md) ajustait une droite ; ce cours passe à la parabole et sépare clairement interpoler et ajuster.

Les équations de Vandermonde et les équations normales sont des systèmes linéaires : le cours d'[algèbre linéaire](../fil-2-geometrie-vecteurs/algebre-lineaire.md) les écrit avec des matrices et les résout. La [formule de Taylor](../fil-1-linearite/formule-taylor.md) construit un autre polynôme d'approximation : il ne passe pas par plusieurs points, il recopie les dérivées en un seul point.

# Exemple travaillé

**Le profil d'une came plate imposé par trois points.** Une came plate à translation soulève le galet d'un poussoir. Le bureau d'études impose trois points de la rampe, en millimètres : $A(0 \,;\, 0)$, $B(20 \,;\, 6)$ et $C(40 \,;\, 8)$.

Avant $A$, la came est plate ; après $C$, un palier horizontal maintient la levée à 8 mm. La came avance vers la gauche, et le galet monte de $A$ à $C$.

On cherche le profil polynomial de degré 2, puis deux cotes de contrôle, la pente aux deux extrémités et l'aire de la partie en relief.

L'**angle de pression** est l'angle entre la poussée de la came sur le galet, sans frottement, et la direction du poussoir. Le bureau d'études accepte ici 30° au plus.

![1. Came plate à translation dessinée à l'échelle : la rampe va de A(0 ; 0) à C(40 ; 8) en passant par B(20 ; 6), puis un palier à 8 mm ; le galet du poussoir roule sur la rampe. 2. Les trois points imposés, la pente à l'entrée P′(0) = 0,4 et l'angle de pression ≈ 21,8°, inférieur à 30°](img/polyi-came.svg)

**Étape 1, poser le problème.** Les trois abscisses 0, 20 et 40 sont distinctes. D'après le théorème, un seul polynôme $P$ de degré au plus 2 passe par $A$, $B$ et $C$.

**Étape 2, la formule de Lagrange.** Le terme de $A$ disparaît, car $y_A = 0$. Il reste deux termes.

$$P(x) = 6 \times \frac{(x - 0)(x - 40)}{(20 - 0)(20 - 40)} + 8 \times \frac{(x - 0)(x - 20)}{(40 - 0)(40 - 20)}$$

Les dénominateurs valent $-400$ et $800$. On simplifie chaque fraction :

$$P(x) = -0{,}015\,x(x - 40) + 0{,}01\,x(x - 20)$$

On développe, puis on regroupe les termes en $x^2$ et en $x$ :

$$P(x) = -0{,}015x^2 + 0{,}6x + 0{,}01x^2 - 0{,}2x = 0{,}4x - 0{,}005x^2$$

**Étape 3, contrôler par le système de Vandermonde.** Avec $P(x) = a + bx + cx^2$, le point $A$ donne $a = 0$. Les points $B$ et $C$ donnent

$$20b + 400c = 6 \qquad 40b + 1600c = 8$$

On retranche deux fois la première à la seconde : $800c = -4$, donc $c = -0{,}005$. Puis $20b = 6 + 2 = 8$, donc $b = 0{,}4$ ✓.

**Étape 4, évaluer : les cotes de contrôle.**

$$P(10) = 4 - 0{,}5 = 3{,}5 \text{ mm} \qquad P(30) = 12 - 4{,}5 = 7{,}5 \text{ mm}$$

**Étape 5, dériver : la pente aux extrémités.** La dérivée est $P'(x) = 0{,}4 - 0{,}01x$. À l'entrée, $P'(0) = 0{,}4$ ; l'angle de la rampe vaut

$$\arctan 0{,}4 \approx 21{,}8°$$

C'est l'angle de pression du galet, car la poussée est perpendiculaire à la rampe et le poussoir est vertical. La pente diminue ensuite : cet angle est le plus grand, et il reste sous 30°.

En $C$, $P'(40) = 0{,}4 - 0{,}4 = 0$ : la rampe arrive **horizontale** sur le palier, sans cassure.

**Étape 6, intégrer : l'aire de la partie en relief.** Une primitive de $P$ est $0{,}2x^2 - 0{,}005x^3 / 3$, donc

$$\int_0^{40} P(x)\,\mathrm{d}x = 0{,}2 \times 1600 - \frac{0{,}005 \times 64\,000}{3} = 320 - \frac{320}{3} \approx 213{,}3 \text{ mm}^2$$

```python run
import math


def profile(x):
    return 0.4 * x - 0.005 * x**2


def slope(x):
    return 0.4 - 0.01 * x


def fr(value):
    return f"{round(value, 1):g}".replace(".", ",")


for x, y in [(0, 0), (20, 6), (40, 8)]:
    print(f"P({x}) = {fr(profile(x))} mm (imposé : {y} mm)")
print(f"cotes de contrôle : P(10) = {fr(profile(10))} mm, P(30) = {fr(profile(30))} mm")
angle = math.degrees(math.atan(slope(0)))
print(f"pente à l'entrée {fr(slope(0))}, angle ≈ {fr(angle)}° ; pente en C {fr(slope(40))}")
area = 0.2 * 40**2 - 0.005 * 40**3 / 3
print(f"aire sous la rampe : ≈ {fr(area)} mm²")
```

![Graphe de P(x) = 0,4x − 0,005x² sur [0 ; 40] : la courbe passe par A(0 ; 0), B(20 ; 6), C(40 ; 8) ; tangente de pente 0,4 en A et tangente horizontale en C ; cotes de contrôle P(10) = 3,5 et P(30) = 7,5 ; aire sous la courbe ≈ 213,3 mm²](img/polyi-graphe-ex.svg)

**Sur le graphe.**

- **Points orange.** La courbe passe exactement par $A$, $B$ et $C$ : c'est une interpolation.
- **Points violets.** Les cotes de contrôle $P(10) = 3{,}5$ et $P(30) = 7{,}5$, lues sur le polynôme.
- **Tangentes.** En $A$, la tangente $y = 0{,}4x$ ; en $C$, la tangente horizontale $y = 8$, car $P'(40) = 0$.
- **Aire verte.** $\int_0^{40} P(x)\,\mathrm{d}x = 640/3 \approx 213{,}3$ mm².
- **Interprétation.** Un seul polynôme a servi à évaluer, à dériver et à intégrer.

**Étape 7, interpréter.** Le profil $y = 0{,}4x - 0{,}005x^2$ tient les trois cotes du plan. Son raccord horizontal en $C$ vient du choix des points : le sommet de la parabole tombe en $x = 40$. En $A$, au contraire, la pente passe d'un coup de 0 à 0,4 : le poussoir reçoit un choc. L'[exercice 5](#exercice-5-raccorder-deux-paliers-de-came) supprime ce défaut en imposant aussi les pentes.

Le polynôme décrit le profil de la came, pas le trajet du centre du galet. Sur une pente, le galet touche la came un peu à côté de sa verticale.

Pour une came de 12 mm d'épaisseur, le relief a un volume de $(640/3) \times 12 = 2560$ mm³.

# Pièges classiques

> **Piège classique** : monter le degré pour « coller mieux ».
>
> - **Copie fautive.** « Avec 11 points, ma courbe de degré 10 est plus juste qu'avec 5 points. »
> - **Diagnostic.** Pour $f(x) = 1 / (1 + 25x^2)$ et des points équidistants, le polynôme vaut environ 1,96 en $x = 0{,}94$, où $f$ vaut environ 0,04. C'est le phénomène de Runge.
> - **Correction.** On interpole avec peu de points, ou par morceaux de petit degré.

> **Piège n°2** : interpoler des mesures bruitées.
>
> - **Copie fautive.** « Ma courbe passe par les quatre mesures, donc je peux la prolonger. »
> - **Diagnostic.** Les mesures $(0 \,;\, 0)$, $(1 \,;\, 1{,}1)$, $(2 \,;\, 1{,}9)$, $(3 \,;\, 3)$ suivent $y = x$ à 0,1 près. Leur polynôme $1{,}45x - 0{,}45x^2 + 0{,}1x^3$ recopie le bruit et donne $P(5) = 8{,}5$ au lieu d'environ 5.
> - **Correction.** Des mesures s'ajustent, elles ne s'interpolent pas.

> **Piège n°3** : arrondir trop tôt dans les équations normales.
>
> - **Copie fautive.** « Pour sept temps de 0 à 30 min, j'écris $\sum t_i^4 \approx 1{,}4 \times 10^6$ et je résous. »
> - **Diagnostic.** Cette somme vaut $1\,421\,875$ et côtoie $N = 7$ dans le même système : un petit arrondi change beaucoup la solution.
> - **Correction.** On pose d'abord $u = (t - 15)/5$. Alors $\sum u_i = \sum u_i^3 = 0$ et $\sum u_i^4 = 196$.

> **Piège n°4** : garder deux points de même abscisse.
>
> - **Copie fautive.** « J'ai mesuré deux fois en $x = 2$ : j'interpole avec les deux valeurs. »
> - **Diagnostic.** L'écart $x_i - x_j$ est nul : la formule de Lagrange divise par zéro et le déterminant de Vandermonde vaut 0.
> - **Correction.** On remplace les deux mesures par leur moyenne, ou on ajuste.

> **Piège n°5** : se servir du polynôme en dehors des points.
>
> - **Copie fautive.** « En $x = 60$ mm, le profil de came donne $24 - 18 = 6$ mm. »
> - **Diagnostic.** La formule $P(x) = 0{,}4x - 0{,}005x^2$ est faite pour l'intervalle de 0 à 40 mm. Après, le palier reste à 8 mm.
> - **Correction.** On note l'intervalle de validité à côté de la formule.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Une parabole d'étalonnage

**Difficulté : 1/5**

**Énoncé.** Un capteur de position est étalonné en trois points : en $x = 0$, 1 et 2 cm, il donne $y = 2$, 3 et 6 V.

1. Écrire le système de Vandermonde qui donne le polynôme $P(x) = a + bx + cx^2$ passant par ces trois points.
2. Le résoudre.
3. Quelle tension le capteur donne-t-il, d'après $P$, en $x = 1{,}5$ cm ?

**Solution**

1. **Le système.** $a = 2$ ; $a + b + c = 3$ ; $a + 2b + 4c = 6$.
2. **La résolution.** Avec $a = 2$ : $b + c = 1$ et $2b + 4c = 4$. On retranche deux fois la première : $2c = 2$, donc $c = 1$ et $b = 0$. Ainsi $P(x) = 2 + x^2$.
3. **La valeur interpolée.** $P(1{,}5) = 2 + 2{,}25 = 4{,}25$ V.

::: demonstration

**Données.** Trois points $(0 \,;\, y_0)$, $(1 \,;\, y_1)$, $(2 \,;\, y_2)$, d'abscisses distinctes, avec $y_0 = 2$ V, $y_1 = 3$ V et $y_2 = 6$ V.

**On cherche.** Le polynôme $P(x) = a + bx + cx^2$ qui passe par ces points, puis $P(1{,}5)$.

**Raisonnement.** Démonstration directe : chaque point donne une équation linéaire en $a$, $b$, $c$ ; on résout avec des lettres, puis on remplace.

**Étape 1, le système et sa résolution.**

:::: calcul Les trois coefficients
- [3] On écrit que $P$ prend la valeur $y_i$ en chaque abscisse :

  $$a = y_0 \qquad a + b + c = y_1 \qquad a + 2b + 4c = y_2$$

- [4] On remplace $a$ par $y_0$ et on le fait passer à droite :

  $$b + c = y_1 - y_0 \qquad 2b + 4c = y_2 - y_0$$

- [4] On retranche deux fois la première équation à la seconde, puis on divise par 2 :

  $$c = \frac{y_0 - 2y_1 + y_2}{2}$$

- [1] On en déduit $b$ :

  $$b = y_1 - y_0 - c$$

::::

**Étape 2, application aux coefficients.** On a $a = 2$, puis :

$$c = \frac{2 - 2 \times 3 + 6}{2} = 1$$

et $b = 3 - 2 - 1 = 0$.

**Étape 3, application en 1,5.**

$$P(1{,}5) = 2 + 1{,}5^2 = 4{,}25$$

**Conclusion.** $P(x) = 2 + x^2$ et le capteur donne 4,25 V en $x = 1{,}5$ cm.

:::

```python run
XS = [0, 1, 2]       # cm
YS = [2, 3, 6]       # V
TARGET = 1.5         # cm


def fr(value):
    return f"{value:g}".replace(".", ",")

a = YS[0]
c = ((YS[2] - a) - 2 * (YS[1] - a)) / 2
b = (YS[1] - a) - c
print(f"P(x) = {fr(a)} + {fr(b)} x + {fr(c)} x²")
print(f"P({fr(TARGET)}) = {fr(a + b * TARGET + c * TARGET ** 2)} V")
passes = [a + b * x + c * x * x for x in XS] == YS
print(f"passe par les trois points : {'oui' if passes else 'non'}")
```

![Exercice 1 : la parabole P(x) = 2 + x² passe par les trois points d'étalonnage (0 ; 2), (1 ; 3), (2 ; 6) ; valeur interpolée P(1,5) = 4,25](img/polyi-capteur.svg)

**Sur le graphe.**

- **Points orange.** Les trois mesures d'étalonnage.
- **Courbe bleue.** La parabole $P(x) = 2 + x^2$ passe exactement par les trois.
- **Point violet.** La lecture entre deux points : $P(1{,}5) = 4{,}25$ V.
- **Interprétation.** Trois points d'abscisses distinctes fixent une seule parabole ; on s'en sert pour lire entre les mesures.

## Exercice 2 — Lagrange et Vandermonde avec quatre points

**Difficulté : 2/5**

On cherche le polynôme $P$ de degré au plus 3 qui passe par les points $(0 \,;\, 1)$, $(1 \,;\, 0)$, $(2 \,;\, 1)$ et $(3 \,;\, 10)$.

1. Écrire les quatre polynômes de la base de Lagrange $L_0$, $L_1$, $L_2$, $L_3$.
2. Calculer $P(1{,}5)$ par la formule de Lagrange, sans développer $P$.
3. Trouver les coefficients de $P$ par le système de Vandermonde, puis contrôler $P(1{,}5)$.

**Solution**

1. **La base.** Les dénominateurs sont les produits des écarts entre abscisses :

   $$L_0(x) = -\frac{(x - 1)(x - 2)(x - 3)}{6} \qquad L_1(x) = \frac{x(x - 2)(x - 3)}{2}$$

   $$L_2(x) = -\frac{x(x - 1)(x - 3)}{2} \qquad L_3(x) = \frac{x(x - 1)(x - 2)}{6}$$

2. **Les poids en 1,5.** On remplace $x$ par 1,5 dans chaque $L_i$ :

   $$L_0(1{,}5) = -0{,}0625 \qquad L_1(1{,}5) = 0{,}5625 \qquad L_2(1{,}5) = 0{,}5625 \qquad L_3(1{,}5) = -0{,}0625$$

   Puis on fait la somme pondérée par les ordonnées 1, 0, 1 et 10 :

   $$P(1{,}5) = -0{,}0625 + 0 + 0{,}5625 - 0{,}625 = -0{,}125$$

3. **Vandermonde.** On trouve $a_0 = 1$, $a_1 = 0$, $a_2 = -2$, $a_3 = 1$, soit $P(x) = x^3 - 2x^2 + 1$. Contrôle : $P(1{,}5) = 3{,}375 - 4{,}5 + 1 = -0{,}125$ ✓.

::: demonstration

**Données.** Quatre points $(x_i \,;\, y_i)$ : les abscisses sont 0, 1, 2, 3 et les ordonnées 1, 0, 1, 10.

**On cherche.** La valeur $P(1{,}5)$ et les coefficients du polynôme $P(x) = a_0 + a_1x + a_2x^2 + a_3x^3$.

**Raisonnement.** Démonstration directe : on écrit la formule de Lagrange et la solution du système de Vandermonde avec des lettres, puis on remplace.

**Étape 1, la formule de Lagrange.** La valeur en $x$ est une somme pondérée des ordonnées :

$$P(x) = \sum_{i=0}^{3} y_i\,L_i(x) \qquad L_i(x) = \prod_{j \neq i} \frac{x - x_j}{x_i - x_j}$$

**Étape 2, le système de Vandermonde.**

:::: calcul Coefficients de P pour les abscisses 0, 1, 2, 3
- [3] Le point d'abscisse 0 donne $a_0 = y_0$. On pose $d_i = y_i - y_0$. Les trois autres points donnent :

  $$a_1 + a_2 + a_3 = d_1 \qquad 2a_1 + 4a_2 + 8a_3 = d_2 \qquad 3a_1 + 9a_2 + 27a_3 = d_3$$

- [4] On retranche deux fois la première équation à la deuxième, et trois fois à la troisième :

  $$2a_2 + 6a_3 = d_2 - 2d_1 \qquad 6a_2 + 24a_3 = d_3 - 3d_1$$

- [4] On retranche trois fois la première de ces équations à la seconde, puis on divise par 6 :

  $$a_3 = \frac{d_3 - 3d_2 + 3d_1}{6}$$

- [1] On remonte pour trouver les deux derniers coefficients :

  $$a_2 = \frac{d_2 - 2d_1}{2} - 3a_3 \qquad a_1 = d_1 - a_2 - a_3$$

::::

**Étape 3, application aux poids en 1,5.** Les écarts $1{,}5 - x_j$ valent $1{,}5$ ; $0{,}5$ ; $-0{,}5$ ; $-1{,}5$. Les deux premiers poids :

$$L_0(1{,}5) = \frac{0{,}5 \times (-0{,}5) \times (-1{,}5)}{-6} = -0{,}0625 \qquad L_1(1{,}5) = \frac{1{,}5 \times (-0{,}5) \times (-1{,}5)}{2} = 0{,}5625$$

Les deux derniers :

$$L_2(1{,}5) = \frac{1{,}5 \times 0{,}5 \times (-1{,}5)}{-2} = 0{,}5625 \qquad L_3(1{,}5) = \frac{1{,}5 \times 0{,}5 \times (-0{,}5)}{6} = -0{,}0625$$

Leur somme vaut 1, car le polynôme constant 1 est son propre interpolé.

**Étape 4, application à la valeur interpolée.**

$$P(1{,}5) = 1 \times (-0{,}0625) + 0 + 1 \times 0{,}5625 + 10 \times (-0{,}0625) = -0{,}125$$

**Étape 5, application aux coefficients.** On a $a_0 = 1$, puis $d_1 = -1$, $d_2 = 0$ et $d_3 = 9$ :

$$a_3 = \frac{9 - 0 - 3}{6} = 1$$

On en déduit les deux autres :

$$a_2 = \frac{0 + 2}{2} - 3 = -2 \qquad a_1 = -1 + 2 - 1 = 0$$

Ainsi $P(x) = x^3 - 2x^2 + 1$. Contrôle :

$$P(1{,}5) = 3{,}375 - 4{,}5 + 1 = -0{,}125$$

**Conclusion.** Le polynôme qui passe par les quatre points est $P(x) = x^3 - 2x^2 + 1$, et $P(1{,}5) = -0{,}125$ par les deux méthodes.

:::

```python run
def basis_value(xs, i, x):
    weight = 1.0
    for j, x_j in enumerate(xs):
        if j != i:
            weight *= (x - x_j) / (xs[i] - x_j)
    return weight


def fr(value):
    return f"{round(value, 4):g}".replace(".", ",")


xs = [0, 1, 2, 3]
ys = [1, 0, 1, 10]
weights = [basis_value(xs, i, 1.5) for i in range(4)]
print("poids en 1,5 :", " ; ".join(fr(w) for w in weights), "; somme :", fr(sum(weights)))
print("Lagrange : P(1,5) =", fr(sum(y * w for y, w in zip(ys, weights))))
print("forme développée : P(1,5) =", fr(1.5**3 - 2 * 1.5**2 + 1))
print("contrôle des points :", [x**3 - 2 * x**2 + 1 for x in xs])
```

![1. P(x) = x³ − 2x² + 1 passe par (0 ; 1), (1 ; 0), (2 ; 1), (3 ; 10) ; le point violet P(1,5) = −0,125. 2. Les poids de Lagrange en 1,5 : −0,0625 ; 0,5625 ; 0,5625 ; −0,0625, de somme 1](img/polyi-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe bleue.** $P(x) = x^3 - 2x^2 + 1$ passe par les quatre points orange.
- **Point violet.** $P(1{,}5) = 3{,}375 - 4{,}5 + 1 = -0{,}125$, un peu sous l'axe, entre les racines.
- **Barres.** Les deux points voisins de 1,5 pèsent $0{,}5625$ chacun ; les deux points lointains, $-0{,}0625$.
- **Interprétation.** Une valeur interpolée est une moyenne pondérée des mesures : les points proches comptent le plus.

## Exercice 3 — Interpoler ou ajuster une gorge palpée sur MMT

**Difficulté : 3/5**

Une MMT palpe cinq points d'une gorge brute de fonderie. Son profil nominal est $y = 1 + x^2$, en millimètres, et la surface s'en écarte de quelques dixièmes :

| $x$ (mm) | −2 | −1 | 0 | 1 | 2 |
|---|---|---|---|---|---|
| $y$ (mm) | 4,99 | 1,91 | 1,18 | 1,85 | 5,07 |

On veut prolonger le profil jusqu'à $x = 3$ mm, où l'on ne peut pas palper et où la cote nominale vaut $1 + 3^2 = 10$ mm.

1. Le polynôme d'interpolation $P_4$ passe par les cinq points. Calculer les poids $L_i(3)$, puis $P_4(3)$.
2. Ajuster une parabole $y = a + bx + cx^2$ par les moindres carrés, puis calculer sa valeur en 3.
3. Quelle méthode retenir ? Expliquer l'écart de l'autre.

**Solution**

1. **Interpolation.** On repère chaque poids par l'abscisse de son point. Les poids valent $L_{-2}(3) = 1$, $L_{-1}(3) = -5$, $L_0(3) = 10$, $L_1(3) = -10$, $L_2(3) = 5$. Donc :

   $$P_4(3) = 4{,}99 - 5 \times 1{,}91 + 10 \times 1{,}18 - 10 \times 1{,}85 + 5 \times 5{,}07 = 14{,}09$$

2. **Ajustement.** Les abscisses sont symétriques, donc $\sum x_i = \sum x_i^3 = 0$. Avec $\sum x_i^2 = 10$ et $\sum x_i^4 = 34$, les équations normales donnent $a = 1$, $b = 0{,}01$, $c = 1$. La parabole vaut en 3 :

   $$1 + 0{,}01 \times 3 + 3^2 = 10{,}03$$

3. **Choix.** L'ajustement donne 10,03 mm, à 0,03 mm de la cote nominale ; l'interpolation donne 14,09 mm, à ≈ 4 mm. On retient l'**ajustement**. Prolonger est permis ici parce que l'on sait que le profil est une parabole ; sans cela, on resterait entre $-2$ et 2.

   Les poids de Lagrange en 3 vont jusqu'à 10 en valeur absolue. L'écart de 0,18 mm au point central devient à elle seule $10 \times 0{,}18 = 1{,}8$ mm.

::: demonstration

**Données.** $N = 5$ points d'abscisses $-2, -1, 0, 1, 2$ ; mesures $4{,}99$ ; $1{,}91$ ; $1{,}18$ ; $1{,}85$ ; $5{,}07$ mm ; cote nominale en 3 : 10 mm.

**On cherche.** $P_4(3)$, la parabole des moindres carrés $y = a + bx + cx^2$ et sa valeur en 3.

**Raisonnement.** Démonstration directe : on écrit la formule de Lagrange et la solution des équations normales avec des lettres, puis on remplace.

**Étape 1, la valeur interpolée.** On note $L_i$ le poids du point d'abscisse $x_i$ :

$$P_4(x) = \sum_i y_i\,L_i(x) \qquad L_i(x) = \prod_{j \neq i} \frac{x - x_j}{x_i - x_j}$$

**Étape 2, la parabole ajustée.** On note $S_2 = \sum x_i^2$, $S_4 = \sum x_i^4$, $Z_0 = \sum y_i$, $Z_1 = \sum x_i\,y_i$ et $Z_2 = \sum x_i^2\,y_i$.

:::: calcul Équations normales symétriques
- [3] Les abscisses sont symétriques, donc $\sum x_i = \sum x_i^3 = 0$. Les équations normales se réduisent à :

  $$N\,a + S_2\,c = Z_0 \qquad S_2\,b = Z_1 \qquad S_2\,a + S_4\,c = Z_2$$

- [4] On multiplie la troisième équation par $N$, la première par $S_2$, et on les retranche : $a$ disparaît.

  $$(N\,S_4 - S_2^2)\,c = N\,Z_2 - S_2\,Z_0$$

- [4] On divise par $N\,S_4 - S_2^2$, qui n'est pas nul :

  $$c = \frac{N\,Z_2 - S_2\,Z_0}{N\,S_4 - S_2^2}$$

- [1] Les deux autres coefficients :

  $$a = \frac{Z_0 - S_2\,c}{N} \qquad b = \frac{Z_1}{S_2}$$

::::

**Étape 3, application aux poids en 3.** Les écarts $3 - x_j$ valent 5, 4, 3, 2, 1. Les deux premiers poids :

$$L_{-2}(3) = \frac{4 \times 3 \times 2 \times 1}{(-1)(-2)(-3)(-4)} = 1 \qquad L_{-1}(3) = \frac{5 \times 3 \times 2 \times 1}{1 \times (-1)(-2)(-3)} = -5$$

Les trois derniers se calculent de même : $L_0(3) = 10$, $L_1(3) = -10$ et $L_2(3) = 5$. Contrôle : $1 - 5 + 10 - 10 + 5 = 1$.

**Étape 4, application à la valeur interpolée.**

$$P_4(3) = 4{,}99 - 9{,}55 + 11{,}8 - 18{,}5 + 25{,}35 = 14{,}09$$

**Étape 5, application à la parabole.** On a $S_2 = 10$, $S_4 = 34$, $Z_0 = 15$, $Z_1 = 0{,}1$ et $Z_2 = 44$ :

$$c = \frac{5 \times 44 - 10 \times 15}{5 \times 34 - 10^2} = \frac{70}{70} = 1$$

On en déduit les deux autres :

$$a = \frac{15 - 10}{5} = 1 \qquad b = \frac{0{,}1}{10} = 0{,}01$$

La valeur en 3 :

$$1 + 0{,}01 \times 3 + 3^2 = 10{,}03$$

**Conclusion.** $P_4(3) = 14{,}09$ mm, à 4,09 mm de la cote nominale ; la parabole ajustée $y = 1 + 0{,}01x + x^2$ donne 10,03 mm, à 0,03 mm. On retient l'ajustement.

:::

```python run
def basis_value(xs, i, x):
    weight = 1.0
    for j, x_j in enumerate(xs):
        if j != i:
            weight *= (x - x_j) / (xs[i] - x_j)
    return weight


def fr(value):
    return f"{round(value, 2):g}".replace(".", ",")


xs = [-2, -1, 0, 1, 2]
ys = [4.99, 1.91, 1.18, 1.85, 5.07]
weights = [basis_value(xs, i, 3) for i in range(5)]
print("poids en 3 :", " ; ".join(fr(w) for w in weights))
print("interpolation : P4(3) =", fr(sum(y * w for y, w in zip(ys, weights))))
n, s2, s4 = 5, sum(x**2 for x in xs), sum(x**4 for x in xs)
sy = sum(ys)
sxy = sum(x * y for x, y in zip(xs, ys))
sx2y = sum(x**2 * y for x, y in zip(xs, ys))
c = (n * sx2y - s2 * sy) / (n * s4 - s2**2)
a = (sy - s2 * c) / n
b = sxy / s2
print(f"ajustement : y = {fr(a)} + {fr(b)} x + {fr(c)} x², valeur en 3 : {fr(a + 3 * b + 9 * c)}")
```

![1. Les cinq points palpés, la parabole ajustée y = 1 + 0,01x + x² en bleu et le polynôme d'interpolation de degré 4 en orange ; en x = 3 : 10,03 pour l'ajustement, 14,09 pour l'interpolation, cote nominale 10. 2. Les poids de Lagrange en x = 3 : 1 ; −5 ; 10 ; −10 ; 5](img/polyi-graphe-ex2.svg)

**Sur le graphe.**

- **Entre −2 et 2.** Les deux courbes restent proches et passent près des cinq points noirs.
- **En x = 3.** La courbe orange s'envole à $P_4(3) = 14{,}09$ ; la bleue donne $1 + 0{,}03 + 9 = 10{,}03$, près du point vert nominal 10.
- **Barres.** Les poids $1$, $-5$, $10$, $-10$, $5$ ont une somme de valeurs absolues de 31 : ils amplifient les défauts de surface.
- **Interprétation.** Hors des points, l'interpolation de mesures bruitées n'est pas fiable ; l'ajustement lisse le bruit.

## Exercice 4 — Le couple maximal d'un moteur

**Difficulté : 3/5**

**Énoncé.** Un banc d'essai mesure le couple d'un moteur, en N·m. Le régime $x$ s'exprime en milliers de tours par minute (tr/min). On relève 80 N·m en $x = 1$, 100 N·m en $x = 2$ et 90 N·m en $x = 4$.

1. Calculer les poids de Lagrange $L_0(3)$, $L_1(3)$ et $L_2(3)$, puis le couple interpolé $P(3)$.
2. Déterminer les coefficients de $P(x) = a + bx + cx^2$.
3. En quel régime le couple interpolé est-il maximal ? Quelle est sa valeur ?

**Solution**

1. **Les poids en 3.** $L_0(3) = -1/3$, $L_1(3) = 1$ et $L_2(3) = 1/3$, de somme 1. Donc $P(3) = -80/3 + 100 + 90/3 = 310/3 \approx 103{,}33$ N·m.
2. **Les coefficients.** Le système de Vandermonde donne $c = -25/3$, $b = 45$ et $a = 130/3$ : $P(x) = 130/3 + 45x - (25/3)\,x^2$.
3. **Le maximum.** $P'(x) = 45 - (50/3)\,x$ s'annule en $x = 2{,}7$. Le couple maximal vaut $P(2{,}7) \approx 104{,}08$ N·m, vers 2 700 tr/min.

::: demonstration

**Données.** Trois points $(x_i \,;\, y_i)$ : $(1 \,;\, 80)$, $(2 \,;\, 100)$, $(4 \,;\, 90)$, avec $x$ en milliers de tr/min et $y$ en N·m.

**On cherche.** $P(3)$, les coefficients de $P(x) = a + bx + cx^2$ et son maximum.

**Raisonnement.** Démonstration directe : on écrit avec des lettres la formule de Lagrange, les coefficients et l'abscisse du maximum, puis on remplace.

**Étape 1, la valeur interpolée.**

$$P(x) = y_0\,L_0(x) + y_1\,L_1(x) + y_2\,L_2(x)$$

**Étape 2, les coefficients.** On note $p$ la pente entre les deux premiers points et $q$ la pente entre les deux derniers :

$$p = \frac{y_1 - y_0}{x_1 - x_0} \qquad q = \frac{y_2 - y_1}{x_2 - x_1}$$

:::: calcul Des pentes aux coefficients
- [3] On retranche les équations des deux premiers points : $a$ disparaît.

  $$y_1 - y_0 = b\,(x_1 - x_0) + c\,(x_1^2 - x_0^2)$$

- [4] On divise par $x_1 - x_0$, avec $x_1^2 - x_0^2 = (x_1 - x_0)(x_1 + x_0)$. On fait de même avec les deux derniers points :

  $$p = b + c\,(x_0 + x_1) \qquad q = b + c\,(x_1 + x_2)$$

- [4] On retranche ces deux égalités : $q - p = c\,(x_2 - x_0)$.
- [1] Les trois coefficients :

  $$c = \frac{q - p}{x_2 - x_0} \qquad b = p - c\,(x_0 + x_1) \qquad a = y_0 - b\,x_0 - c\,x_0^2$$

::::

**Étape 3, le maximum.**

:::: calcul Le signe de la dérivée
- [3] On dérive $P$ :

  $$P'(x) = b + 2cx$$

- [4] Si $c < 0$, la dérivée est positive avant son zéro et négative après : $P$ monte, puis descend.
- [1] Le maximum est atteint en :

  $$x^* = -\frac{b}{2c}$$

::::

**Étape 4, application en 3.** Les trois poids :

$$L_0(3) = \frac{(3 - 2)(3 - 4)}{(1 - 2)(1 - 4)} = -\frac{1}{3} \qquad L_1(3) = \frac{(3 - 1)(3 - 4)}{(2 - 1)(2 - 4)} = 1 \qquad L_2(3) = \frac{(3 - 1)(3 - 2)}{(4 - 1)(4 - 2)} = \frac{1}{3}$$

La valeur interpolée :

$$P(3) = 80 \times \left(-\frac{1}{3}\right) + 100 \times 1 + 90 \times \frac{1}{3} = \frac{310}{3} \approx 103{,}33$$

**Étape 5, application aux coefficients.** Les pentes valent $p = 20$ et $q = -5$ :

$$c = \frac{-5 - 20}{4 - 1} = -\frac{25}{3}$$

On en déduit les deux autres :

$$b = 20 + \frac{25}{3} \times 3 = 45 \qquad a = 80 - 45 + \frac{25}{3} = \frac{130}{3}$$

**Étape 6, application au maximum.** Ici $c < 0$, donc le maximum existe :

$$x^* = \frac{45 \times 3}{2 \times 25} = 2{,}7$$

Le couple y vaut :

$$P(2{,}7) = \frac{130}{3} + 121{,}5 - 60{,}75 \approx 104{,}08$$

**Conclusion.** $P(3) \approx 103{,}33$ N·m ; le couple interpolé est maximal vers 2 700 tr/min, où il vaut environ 104,08 N·m.

:::

```python run
SPEEDS = [1, 2, 4]          # milliers de tr/min
TORQUES = [80, 100, 90]     # N·m
TARGET = 3


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",").replace("-", "−")


def basis_value(i, x):
    weight = 1.0
    for j, x_j in enumerate(SPEEDS):
        if j != i:
            weight *= (x - x_j) / (SPEEDS[i] - x_j)
    return weight

weights = [basis_value(i, TARGET) for i in range(3)]
print("poids en 3 :", " ; ".join(fr(w, 4) for w in weights))
print(f"P(3) ≈ {fr(sum(t * w for t, w in zip(TORQUES, weights)))} N·m")
c = -25 / 3
b = 45
a = 130 / 3
best = -b / (2 * c)
print(f"maximum en x = {fr(best, 1)} : {fr(a + b * best + c * best ** 2)} N·m")
print("contrôle des points :", " ; ".join(fr(a + b * x + c * x * x, 0) for x in SPEEDS))
```

![Exercice 4 : couple d'un moteur en N·m selon le régime x en milliers de tr/min ; la parabole d'interpolation P(x) = 130/3 + 45x − (25/3)x² passe par (1 ; 80), (2 ; 100), (4 ; 90) ; P(3) ≈ 103,33 ; maximum ≈ 104,08 N·m en x = 2,7](img/polyi-couple.svg)

**Sur le graphe.**

- **Points orange.** Les trois mesures du banc.
- **Point violet.** $P(3) \approx 103{,}33$ : il dépasse les deux mesures voisines, 100 et 90 N·m.
- **Point vert.** Le sommet de la parabole, en $x = 2{,}7$, à environ 104,08 N·m.
- **Interprétation.** Le maximum interpolé n'a jamais été mesuré : il faut le confirmer par un essai à 2 700 tr/min.

## Exercice 5 — Raccorder deux paliers de came

**Difficulté : 4/5**

**Énoncé.** Une came doit faire monter son poussoir de 8 mm pendant que l'arbre tourne de 40°, entre deux paliers. L'arbre tourne à vitesse constante. Pour que la vitesse du poussoir ne saute pas, la levée doit partir et arriver avec une pente nulle. On pose $s = \theta / 40$ et l'on cherche une levée $P(\theta) = 8\,Q(s)$, avec $Q(s) = a + bs + cs^2 + ds^3$.

1. Traduire les conditions $Q(0) = 0$, $Q'(0) = 0$, $Q(1) = 1$ et $Q'(1) = 0$ en un système de quatre équations.
2. Le résoudre.
3. Calculer la levée à 10° et la pente maximale de la levée, en mm par degré.

**Solution**

1. **Le système.** $a = 0$ ; $b = 0$ ; $a + b + c + d = 1$ ; $b + 2c + 3d = 0$.
2. **La résolution.** Il reste $c + d = 1$ et $2c + 3d = 0$, d'où $d = -2$ et $c = 3$ : $Q(s) = 3s^2 - 2s^3$.
3. **Levée et pente.** En 10°, $s = 0{,}25$ et $P = 8 \times 0{,}15625 = 1{,}25$ mm. La pente vaut $(8/40)\,Q'(s) = 0{,}2 \times 6s(1 - s)$, maximale en $s = 0{,}5$ : 0,3 mm par degré, en 20°.

::: demonstration

**Données.** Levée totale $H = 8$ mm sur un angle $\alpha = 40$° ; $P(\theta) = H\,Q(s)$ avec $s = \theta / \alpha$ et $Q(s) = a + bs + cs^2 + ds^3$ ; conditions $Q(0) = 0$, $Q'(0) = 0$, $Q(1) = 1$, $Q'(1) = 0$.

**On cherche.** Les coefficients de $Q$, la levée en 10° et la pente maximale.

**Raisonnement.** Démonstration directe : quatre conditions donnent un système linéaire à quatre inconnues ; puis on étudie la dérivée, et on remplace à la fin.

**Étape 1, les coefficients.**

:::: calcul Les quatre conditions
- [3] On dérive $Q$ :

  $$Q'(s) = b + 2cs + 3ds^2$$

- [4] Les deux conditions en 0 donnent $a = 0$ et $b = 0$. Les deux conditions en 1 donnent alors :

  $$c + d = 1 \qquad 2c + 3d = 0$$

- [4] On retranche deux fois la première équation à la seconde : $d = -2$, puis $c = 3$.
- [1] Le polynôme de raccordement :

  $$Q(s) = 3s^2 - 2s^3$$

::::

**Étape 2, la pente maximale.**

:::: calcul La pente de la levée
- [3] On dérive la fonction composée $P(\theta) = H\,Q(\theta / \alpha)$ :

  $$\frac{\mathrm{d}P}{\mathrm{d}\theta} = \frac{H}{\alpha}\,Q'(s) = \frac{6H}{\alpha}\,s(1 - s)$$

- [4] On met $s(1 - s)$ sous forme canonique :

  $$s(1 - s) = \frac{1}{4} - \left(s - \frac{1}{2}\right)^2$$

- [4] Un carré est positif ou nul : $s(1 - s)$ vaut au plus $1/4$, valeur atteinte en $s = 1/2$.
- [1] La pente maximale, à mi-course :

  $$\max \frac{\mathrm{d}P}{\mathrm{d}\theta} = \frac{3H}{2\alpha}$$

::::

**Étape 3, application à la levée en 10°.** On a $s = 10/40 = 0{,}25$ :

$$P(10) = 8\left(3 \times 0{,}0625 - 2 \times 0{,}015625\right) = 8 \times 0{,}15625 = 1{,}25 \text{ mm}$$

**Étape 4, application à la pente.**

$$\frac{3 \times 8}{2 \times 40} = 0{,}3 \text{ mm par degré}$$

Elle est atteinte en $s = 0{,}5$, c'est-à-dire en 20°.

**Conclusion.** $Q(s) = 3s^2 - 2s^3$ ; la levée vaut 1,25 mm en 10° et la pente maximale 0,3 mm par degré, atteinte en 20°.

:::

```python run
LIFT = 8.0       # mm
ANGLE = 40.0     # degrés
PROBE = 10.0     # degrés
STEPS = 400


def fr(value, digits=3):
    return f"{value:.{digits}f}".rstrip("0").rstrip(".").replace(".", ",")


def lift(theta):
    s = theta / ANGLE
    return LIFT * (3 * s ** 2 - 2 * s ** 3)


def slope(theta):
    s = theta / ANGLE
    return LIFT / ANGLE * 6 * s * (1 - s)

print(f"Q(0) = {lift(0) / LIFT:g}, Q(1) = {lift(ANGLE) / LIFT:g}, pentes aux bouts : {slope(0):g} et {slope(ANGLE):g}")
print(f"levée en {fr(PROBE)}° : {fr(lift(PROBE))} mm")
angles = [ANGLE * k / STEPS for k in range(STEPS + 1)]
steepest = max(angles, key=slope)
print(f"pente maximale : {fr(slope(steepest))} mm/° en {fr(steepest)}°")
```

![Exercice 5 : levée de la came P(θ) = 8 (3s² − 2s³), s = θ/40, de 0 à 8 mm sur 40° (bleu), départ et arrivée à pente nulle ; pente P'(θ) en mm par degré (orange, échelle de droite), maximale 0,3 mm/° en θ = 20° ; P(10) = 1,25 mm](img/polyi-raccord.svg)

**Sur le graphe.**

- **Courbe bleue.** La levée part à plat, monte, puis arrive à plat à 8 mm : la vitesse du poussoir ne saute pas aux paliers.
- **Courbe orange.** La pente, nulle aux deux bouts et maximale au milieu, 0,3 mm par degré en 20°.
- **Point violet.** La levée à 10°, 1,25 mm.
- **Limite.** $Q''(s) = 6 - 12s$ vaut 6 en $s = 0$ : l'accélération, elle, saute encore. Pour l'éviter, on impose aussi $Q'' = 0$ aux deux bouts : six conditions, donc un polynôme de degré 5.
- **Interprétation.** Imposer des pentes en plus des points ajoute des équations, donc des coefficients : quatre conditions, un polynôme de degré 3.

## Exercice 6 — La courbe d'usure d'un outil de tournage

**Difficulté : 4/5**

**Énoncé.** On tourne un acier C45 avec une plaquette carbure, à vitesse de coupe constante. Toutes les 5 minutes, on arrête la coupe et on mesure au microscope, à 0,01 mm près, l'**usure en dépouille**. On la note $VB$ : c'est la largeur moyenne de la bande usée sur la face de dépouille.

Quand l'usure est régulière le long de l'arête, la norme fixe la fin de vie de l'outil à $VB = 0{,}3$ mm ([*L'usure des outils de coupe*, université de Lille](https://analyse-fabrication.univ-lille.fr/res/F5_usure_outils_coupe.pdf)). C'est le cas ici.

| $t$ (min) | 0 | 5 | 10 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|
| $VB$ (mm) | 0,02 | 0,07 | 0,11 | 0,15 | 0,20 | 0,27 | 0,37 |

![1. Un outil de tournage en coupe, vu de côté : la plaquette carbure, sa face de coupe sur laquelle glisse le copeau et sa face de dépouille au-dessus de la pièce ; l'usure est entourée près de l'arête. 2. Zoom sur la face de dépouille vue de face : la bande d'usure de largeur VB le long de l'arête de coupe ; critère de fin de vie VB = 0,3 mm](img/polyi-usure.svg)

On pose $u = (t - 15)/5$, qui vaut $-3, -2, \dots, 3$.

1. La droite des moindres carrés de ces mesures est $VB = 0{,}17 + 0{,}055u$. Calculer ses résidus. Que montrent-ils ?
2. Écrire et résoudre les équations normales de l'ajustement $VB = a + bu + cu^2$.
3. Revenir à la variable $t$, puis calculer la durée de vie $T$ de l'outil, telle que $VB(T) = 0{,}3$ mm.
4. Comparer la vitesse d'usure au début et à la fin. Toutes les combien de minutes faut-il changer la plaquette ?

**Solution**

1. **Résidus de la droite.** Mesure moins droite, en millimètres : $0{,}015$ ; $0{,}01$ ; $-0{,}005$ ; $-0{,}02$ ; $-0{,}025$ ; $-0{,}01$ ; $0{,}035$. Ils sont positifs aux deux bouts et négatifs au milieu : ils dessinent un **arc**. L'usure n'est pas linéaire, elle accélère : on ajuste une parabole.

2. **Équations normales.** Les abscisses $u_i$ sont symétriques : $\sum u_i = \sum u_i^3 = 0$, $\sum u_i^2 = 28$, $\sum u_i^4 = 196$. Avec $\sum VB_i = 1{,}19$, $\sum u_i\,VB_i = 1{,}54$ et $\sum u_i^2\,VB_i = 5{,}18$ :

   $$7a + 28c = 1{,}19 \qquad 28b = 1{,}54 \qquad 28a + 196c = 5{,}18$$

   On trouve $c = 0{,}005$, $a = 0{,}15$ et $b = 0{,}055$, soit $VB = 0{,}15 + 0{,}055u + 0{,}005u^2$. Les résidus valent $-0{,}01$ ; $0{,}01$ ; $0{,}01$ ; $0$ ; $-0{,}01$ ; $-0{,}01$ ; $0{,}01$.

   Aucun ne dépasse la précision de lecture : la parabole suffit. Leurs signes dessinent encore une petite vague. Un terme de degré 3 l'effacerait, mais il recopierait sans doute les erreurs de lecture.

3. **Durée de vie.** En remplaçant $u$ par $(t - 15)/5$ :

   $$VB(t) = 0{,}03 + 0{,}005t + 0{,}0002t^2$$

   L'équation $VB(T) = 0{,}3$ devient $T^2 + 25T - 1350 = 0$, de racine positive $T \approx 26{,}3$ min.

4. **Vitesse d'usure et décision.** $VB'(t) = 0{,}005 + 0{,}0004t$ vaut 0,005 mm/min au début et environ 0,0155 mm/min vers 26,3 min. L'usure va environ trois fois plus vite en fin de vie. On change la plaquette toutes les **25 minutes** : $VB(25) = 0{,}03 + 0{,}125 + 0{,}125 = 0{,}28$ mm, sous le critère.

::: demonstration

**Données.** $N = 7$ couples $(t_i \,;\, VB_i)$ ; changement de variable $u = (t - m)/h$ avec $m = 15$ min et $h = 5$ min ; critère $VB = w$ avec $w = 0{,}3$ mm.

**On cherche.** Les résidus de la droite, la parabole $VB = a + bu + cu^2$ des moindres carrés, son expression en $t$, la durée de vie $T$ et la vitesse d'usure.

**Raisonnement.** Démonstration directe : on résout les équations normales en $u$, on revient à $t$ par substitution, puis on résout une équation du second degré. Tout se fait avec des lettres avant de remplacer.

**Étape 1, les équations normales.** On note $S_2 = \sum u_i^2$, $S_4 = \sum u_i^4$, $Z_0 = \sum VB_i$, $Z_1 = \sum u_i\,VB_i$ et $Z_2 = \sum u_i^2\,VB_i$.

:::: calcul La parabole en u
- [3] Les $u_i$ sont symétriques, donc $\sum u_i = \sum u_i^3 = 0$. Les équations normales se réduisent à :

  $$N\,a + S_2\,c = Z_0 \qquad S_2\,b = Z_1 \qquad S_2\,a + S_4\,c = Z_2$$

- [4] On multiplie la troisième par $N$, la première par $S_2$, on les retranche, puis on divise par $N\,S_4 - S_2^2$ :

  $$c = \frac{N\,Z_2 - S_2\,Z_0}{N\,S_4 - S_2^2}$$

- [1] Les deux autres coefficients :

  $$a = \frac{Z_0 - S_2\,c}{N} \qquad b = \frac{Z_1}{S_2}$$

::::

**Étape 2, retour à $t$ et durée de vie.**

:::: calcul La fonction VB(t) et l'équation VB(T) = w
- [3] On remplace $u$ par $(t - m)/h$ et on développe. On obtient $VB(t) = \alpha + \beta t + \gamma t^2$ avec :

  $$\gamma = \frac{c}{h^2} \qquad \beta = \frac{b}{h} - \frac{2cm}{h^2} \qquad \alpha = a - \frac{bm}{h} + \frac{cm^2}{h^2}$$

- [4] On écrit $VB(T) = w$ et on retranche $w$ aux deux membres :

  $$\gamma T^2 + \beta T + (\alpha - w) = 0$$

- [4] Avec $\gamma > 0$ et $\alpha < w$, le discriminant $\beta^2 - 4\gamma(\alpha - w)$ est positif. Le produit des racines, $(\alpha - w)/\gamma$, est négatif : une seule racine est positive.
- [1] Durée de vie :

  $$T = \frac{-\beta + \sqrt{\beta^2 + 4\gamma(w - \alpha)}}{2\gamma}$$

::::

**Étape 3, la vitesse d'usure.** C'est la dérivée de $VB$ :

$$VB'(t) = \beta + 2\gamma t$$

**Étape 4, application aux résidus de la droite.** Pour $u = -3$, la droite donne $0{,}17 - 0{,}165 = 0{,}005$, d'où un résidu $0{,}02 - 0{,}005 = 0{,}015$. Les six autres valent $0{,}01$ ; $-0{,}005$ ; $-0{,}02$ ; $-0{,}025$ ; $-0{,}01$ ; $0{,}035$ : signes $+, +, -, -, -, -, +$, en arc.

**Étape 5, application aux sommes.** On a $S_2 = 2 \times (9 + 4 + 1) = 28$ et $S_4 = 2 \times (81 + 16 + 1) = 196$. On additionne les mesures :

$$Z_0 = 0{,}02 + 0{,}07 + 0{,}11 + 0{,}15 + 0{,}20 + 0{,}27 + 0{,}37 = 1{,}19$$

On pondère chaque mesure par $u_i$ :

$$Z_1 = -0{,}06 - 0{,}14 - 0{,}11 + 0 + 0{,}20 + 0{,}54 + 1{,}11 = 1{,}54$$

Puis par $u_i^2$ :

$$Z_2 = 0{,}18 + 0{,}28 + 0{,}11 + 0 + 0{,}20 + 1{,}08 + 3{,}33 = 5{,}18$$

**Étape 6, application à la parabole.**

$$c = \frac{7 \times 5{,}18 - 28 \times 1{,}19}{7 \times 196 - 28^2} = \frac{2{,}94}{588} = 0{,}005$$

On en déduit les deux autres :

$$a = \frac{1{,}19 - 0{,}14}{7} = 0{,}15 \qquad b = \frac{1{,}54}{28} = 0{,}055$$

En $t$, avec les formules de l'étape 2 :

$$VB(t) = 0{,}03 + 0{,}005t + 0{,}0002t^2$$

**Étape 7, application à la durée de vie.** On multiplie l'équation $0{,}0002T^2 + 0{,}005T - 0{,}27 = 0$ par 5000 : $T^2 + 25T - 1350 = 0$, de discriminant 6025.

$$T = \frac{-25 + \sqrt{6025}}{2} \approx 26{,}3 \text{ min}$$

**Étape 8, application à la vitesse et à la décision.**

$$VB'(0) = 0{,}005 \text{ mm/min} \qquad VB'(26{,}3) \approx 0{,}0155 \text{ mm/min}$$

Pour un changement toutes les 25 min :

$$VB(25) = 0{,}03 + 0{,}125 + 0{,}125 = 0{,}28 \text{ mm}$$

**Conclusion.** Les résidus de la droite sont en arc ; la parabole des moindres carrés est $VB(t) = 0{,}03 + 0{,}005t + 0{,}0002t^2$. La durée de vie vaut $T \approx 26{,}3$ min, et l'usure va environ trois fois plus vite en fin de vie. Avec un changement toutes les 25 min, $VB = 0{,}28$ mm reste sous 0,3 mm.

:::

```python run
import math


def solve(matrix, rhs):
    """Gauss elimination with partial pivoting."""
    size = len(matrix)
    rows = [row[:] + [value] for row, value in zip(matrix, rhs)]
    for col in range(size):
        pivot = max(range(col, size), key=lambda r: abs(rows[r][col]))
        rows[col], rows[pivot] = rows[pivot], rows[col]
        for r in range(size):
            if r != col:
                factor = rows[r][col] / rows[col][col]
                rows[r] = [p - factor * q for p, q in zip(rows[r], rows[col])]
    return [rows[i][size] / rows[i][i] for i in range(size)]


def fr(value, digits=4):
    return f"{round(value, digits):g}".replace(".", ",")


times = [0, 5, 10, 15, 20, 25, 30]
wear = [0.02, 0.07, 0.11, 0.15, 0.20, 0.27, 0.37]
us = [(t - 15) / 5 for t in times]
print("résidus de la droite :", " ; ".join(fr(w - (0.17 + 0.055 * u), 3) for u, w in zip(us, wear)))
s = [sum(u**p for u in us) for p in range(5)]
rhs = [sum(u**p * w for u, w in zip(us, wear)) for p in range(3)]
a, b, c = solve([[s[0], s[1], s[2]], [s[1], s[2], s[3]], [s[2], s[3], s[4]]], rhs)
print(f"VB = {fr(a)} + {fr(b)} u + {fr(c)} u²")
print("résidus de la parabole :", " ; ".join(fr(w - (a + b * u + c * u**2), 3) for u, w in zip(us, wear)))
life = (-25 + math.sqrt(25**2 + 4 * 1350)) / 2
print(f"durée de vie T ≈ {fr(life, 1)} min")
print(f"vitesse d'usure : {fr(0.005)} puis ≈ {fr(0.005 + 0.0004 * life)} mm/min")
print(f"VB(25) = {fr(0.03 + 0.005 * 25 + 0.0002 * 25**2, 2)} mm")
```

![1. Usure VB en fonction du temps de coupe : les sept mesures, la parabole VB = 0,03 + 0,005t + 0,0002t² en bleu et la droite des moindres carrés en gris ; la parabole atteint VB = 0,3 mm en T ≈ 26,3 min. 2. Les résidus : en arc pour la droite, de +0,015 à −0,025 puis +0,035 ; entre −0,01 et +0,01 pour la parabole](img/polyi-graphe-ex3.svg)

**Sur le graphe.**

- **Panneau 1.** La parabole bleue suit les points, qui montent de plus en plus vite. La droite grise passe au-dessus au milieu et en dessous aux bouts.
- **Durée de vie.** La parabole coupe la ligne rouge $VB = 0{,}3$ en $T = (-25 + \sqrt{6025})/2 \approx 26{,}3$ min.
- **Panneau 2.** Les résidus de la droite forment un arc, de $+0{,}015$ à $-0{,}025$ puis $+0{,}035$. Ceux de la parabole restent entre $-0{,}01$ et $0{,}01$, la précision de lecture.
- **Interprétation.** Un arc dans les résidus signale qu'il manque un terme en $t^2$ au modèle.

**Décision : on change la plaquette toutes les 25 minutes de coupe, avec $VB(25) = 0{,}28$ mm. La parabole sert aussi à suivre la coupe : une mesure à plus de 0,02 mm de la courbe, deux fois le plus grand résidu, demande une vérification.**

## Exercice 7 — La pompe suffira-t-elle ? (exercice pivot : maintenance)

**Difficulté : 5/5**

**Énoncé.** Le circuit d'arrosage de coupe d'un atelier doit débiter au moins 35 m³/h. On a mesuré au banc la hauteur $H$ fournie par la pompe selon le débit $Q$ :

| $Q$ (m³/h) | 0 | 10 | 20 | 30 | 40 |
|---|---|---|---|---|---|
| $H$ (m) | 39,9 | 39,2 | 36,0 | 30,8 | 24,1 |

Le réseau demande une hauteur $H_r = 10 + 0{,}01\,Q^2$ : 10 m de dénivelé et des pertes de charge en $Q^2$. Quand les filtres s'encrassent, le dénivelé ne change pas, mais le coefficient $0{,}01$ augmente.

![Exercice 7 : les cinq mesures du banc d'essai de la pompe, hauteur H en mètres selon le débit Q en m³/h : (0 ; 39,9), (10 ; 39,2), (20 ; 36,0), (30 ; 30,8), (40 ; 24,1) ; courbe du réseau Hr = 10 + 0,01 Q² en gris ; débit exigé 35 m³/h](img/polyi-pompe.svg)

**Rappel.** Les [moindres carrés](moindres-carres.md) : on choisit les coefficients qui rendent minimale la somme des carrés des résidus ; ils sont solutions des équations normales.

**Rappel.** Le [second degré](../fil-1-linearite/polynomes-second-degre.md) : l'équation $\alpha X^2 = \beta$ avec $\alpha > 0$ et $\beta > 0$ a pour solution positive $X = \sqrt{\beta / \alpha}$.

1. On pose $u = (Q - 20)/10$. Ajuster par les moindres carrés une parabole $H = a + bu + cu^2$, puis l'écrire en fonction de $Q$.
2. Trouver le point de fonctionnement : le débit pour lequel la pompe fournit la hauteur que demande le réseau.
3. On note $R$ le coefficient des pertes de charge, qui vaut $0{,}01$ avec des filtres propres. Jusqu'à quelle valeur de $R$ le débit reste-t-il d'au moins 35 m³/h ? À quelles pertes de charge, en mètres, cela correspond-il à ce débit ?

**Solution**

1. **Ajustement.** Avec $u = -2, -1, 0, 1, 2$ : $\sum u_i^2 = 10$, $\sum u_i^4 = 34$, $\sum H_i = 170$, $\sum u_i H_i = -40$, $\sum u_i^2 H_i = 326$. Les équations normales donnent $a = 36$, $b = -4$, $c = -1$. En remplaçant $u$ : $H = 40 - 0{,}01\,Q^2$. Les résidus valent $-0{,}1$ ; $0{,}2$ ; $0$ ; $-0{,}2$ ; $0{,}1$.
2. **Point de fonctionnement.** $40 - 0{,}01Q^2 = 10 + 0{,}01Q^2$ donne $Q^2 = 1\,500$, soit $Q \approx 38{,}73$ m³/h, pour $H = 25$ m. C'est plus que 35 m³/h.
3. **Marge d'encrassement.** À 35 m³/h, la pompe fournit $40 - 0{,}01 \times 35^2 = 27{,}75$ m. Il reste $27{,}75 - 10 = 17{,}75$ m pour les pertes de charge, au lieu de $12{,}25$ m avec des filtres propres.

   Il faut donc $R \leq 17{,}75 / 1\,225$. On retient $R \leq 0{,}0144$, arrondi vers le bas pour rester du bon côté.

::: demonstration

**Données.** $N = 5$ mesures $(Q_i \,;\, H_i)$ ; $u = (Q - m)/h$ avec $m = 20$ et $h = 10$ m³/h ; réseau $H_r = s + RQ^2$ avec $s = 10$ m et $R = 0{,}01$ m par (m³/h)² ; débit exigé $Q_0 = 35$ m³/h.

**On cherche.** La parabole des moindres carrés, le point de fonctionnement et la valeur maximale de $R$.

**Raisonnement.** Démonstration directe : équations normales en variable centrée, retour à $Q$, puis résolution d'une équation du second degré sans terme du premier degré. On remplace à la fin.

**Étape 1, les équations normales.** On note $S_2 = \sum u_i^2$, $S_4 = \sum u_i^4$, $Z_0 = \sum H_i$, $Z_1 = \sum u_i H_i$ et $Z_2 = \sum u_i^2 H_i$.

:::: calcul La parabole en u
- [3] Les $u_i$ sont symétriques, donc $\sum u_i = \sum u_i^3 = 0$. Les équations normales se réduisent à :

  $$N\,a + S_2\,c = Z_0 \qquad S_2\,b = Z_1 \qquad S_2\,a + S_4\,c = Z_2$$

- [4] On multiplie la troisième par $N$, la première par $S_2$, on les retranche, puis on divise par $N\,S_4 - S_2^2$ :

  $$c = \frac{N\,Z_2 - S_2\,Z_0}{N\,S_4 - S_2^2}$$

- [1] Les deux autres coefficients :

  $$a = \frac{Z_0 - S_2\,c}{N} \qquad b = \frac{Z_1}{S_2}$$

::::

**Étape 2, le point de fonctionnement.** Le calcul de l'étape 4 montrera que le terme en $Q$ disparaît : la pompe suit $H = A - BQ^2$.

:::: calcul Le débit et la marge
- [3] On égale la hauteur de la pompe et celle du réseau :

  $$A - BQ^2 = s + RQ^2$$

- [4] On regroupe les termes en $Q^2$ à droite, puis on divise par $B + R$, qui est positif :

  $$Q^2 = \frac{A - s}{B + R}$$

- [3] Un débit est positif :

  $$Q = \sqrt{\frac{A - s}{B + R}}$$

- [4] Le débit atteint au moins $Q_0$ si la pompe fournit, à ce débit, au moins ce que demande le réseau : $A - BQ_0^2 \geq s + RQ_0^2$.
- [1] On isole $R$ :

  $$R \leq \frac{A - s}{Q_0^2} - B$$

::::

**Étape 3, application aux coefficients.** On a $S_2 = 10$, $S_4 = 34$ et $Z_0 = 170$. Les deux autres sommes :

$$Z_1 = -2 \times 39{,}9 - 39{,}2 + 30{,}8 + 2 \times 24{,}1 = -40$$

En pondérant par $u_i^2$ :

$$Z_2 = 4 \times 39{,}9 + 39{,}2 + 30{,}8 + 4 \times 24{,}1 = 326$$

Le premier coefficient :

$$c = \frac{5 \times 326 - 10 \times 170}{5 \times 34 - 10^2} = \frac{-70}{70} = -1$$

On en déduit les deux autres :

$$a = \frac{170 + 10}{5} = 36 \qquad b = \frac{-40}{10} = -4$$

**Étape 4, application à la courbe de la pompe.** On remplace $u$ par $(Q - 20)/10$ :

$$H = 36 - 0{,}4(Q - 20) - 0{,}01(Q - 20)^2 = 40 - 0{,}01Q^2$$

Le terme en $Q$ a bien disparu : $A = 40$ m et $B = 0{,}01$.

**Étape 5, application au point de fonctionnement.**

$$Q = \sqrt{\frac{40 - 10}{0{,}01 + 0{,}01}} = \sqrt{1\,500} \approx 38{,}73 \text{ m³/h}$$

Alors $H = 40 - 15 = 25$ m.

**Étape 6, application à la marge.**

$$R \leq \frac{40 - 10}{35^2} - 0{,}01 \approx 0{,}01449$$

À 35 m³/h, les pertes de charge ne doivent pas dépasser :

$$40 - 0{,}01 \times 35^2 - 10 = 17{,}75 \text{ m}$$

**Conclusion.** La pompe suit $H = 40 - 0{,}01Q^2$ et débite environ 38,73 m³/h sur le réseau propre. Elle suffit tant que les pertes de charge à 35 m³/h ne dépassent pas 17,75 m.

:::

```python run
from math import sqrt

FLOWS = [0, 10, 20, 30, 40]               # m³/h
HEADS = [39.9, 39.2, 36.0, 30.8, 24.1]    # m
CENTRE, SCALE = 20, 10                    # u = (Q − 20) / 10
STATIC = 10                               # m
LOSS = 0.01                               # m par (m³/h)²
REQUIRED = 35                             # m³/h


def fr(value, digits=2):
    return f"{round(value, digits):g}".replace(".", ",").replace("-", "−")

us = [(q - CENTRE) / SCALE for q in FLOWS]
s2 = sum(u ** 2 for u in us)
s4 = sum(u ** 4 for u in us)
sh = sum(HEADS)
suh = sum(u * h for u, h in zip(us, HEADS))
su2h = sum(u * u * h for u, h in zip(us, HEADS))
c = (su2h - s2 / len(us) * sh) / (s4 - s2 ** 2 / len(us))
a = (sh - s2 * c) / len(us)
b = suh / s2
print(f"H = {fr(a)} + ({fr(b)}) u + ({fr(c)}) u²")
print("résidus :", " ; ".join(fr(h - (a + b * u + c * u * u)) for u, h in zip(us, HEADS)))
shutoff = a - b * CENTRE / SCALE + c * (CENTRE / SCALE) ** 2
curvature = c / SCALE ** 2
print(f"en Q : H = {fr(shutoff)} − {fr(-curvature, 4)} Q²")
flow = sqrt((shutoff - STATIC) / (LOSS - curvature))
print(f"point de fonctionnement : Q ≈ {fr(flow)} m³/h, H ≈ {fr(STATIC + LOSS * flow ** 2)} m")
loss_limit = shutoff + curvature * REQUIRED ** 2 - STATIC
factor = loss_limit / REQUIRED ** 2
print(f"pertes de charge à {REQUIRED} m³/h : {fr(loss_limit)} m au plus")
print(f"filtres propres : {fr(LOSS * REQUIRED ** 2)} m")
print(f"coefficient R maximal : ≈ {fr(factor, 5)}")
```

![Exercice 7 : parabole ajustée H = 40 − 0,01 Q² (bleu) sur les cinq mesures ; réseau Hr = 10 + 0,01 Q² (gris) : point de fonctionnement Q ≈ 38,73 m³/h, H = 25 m ; réseau encrassé Hr ≈ 10 + 0,01449 Q² (orange) : Q = 35 m³/h, la limite](img/polyi-pompe-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** La parabole ajustée passe au milieu des cinq points noirs, à 0,2 m au plus de chacun.
- **Courbe grise.** Le réseau propre : elle coupe la courbe de la pompe en $Q \approx 38{,}73$ m³/h.
- **Courbe orange.** Le réseau encrassé, avec $R \approx 0{,}01449$ : le croisement recule à 35 m³/h, la limite.
- **Interprétation.** Les deux courbes du réseau partent de 10 m. L'encrassement rend la seconde plus raide et fait reculer le point de fonctionnement vers les petits débits.

**Décision : la pompe convient. On surveille les pertes de charge à 35 m³/h : 12,25 m avec des filtres propres. On nettoie les filtres avant d'atteindre 17,75 m, soit 5,5 m de marge.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Combien de points d'abscisses distinctes faut-il pour fixer un seul polynôme de degré au plus 3 ?
2. Pour les abscisses 0, 1 et 2, que vaut le poids de Lagrange $L_1(1{,}5)$ ?
3. Trouvez la parabole qui passe par $(0 \,;\, 3)$, $(1 \,;\, 2)$ et $(2 \,;\, 3)$.
4. Douze mesures un peu imprécises dessinent une courbe arrondie. Faut-il un polynôme de degré 11 ?
5. Cette question vient du cours sur les moindres carrés. Pour la droite $\boldsymbol{y = 2x + 1}$, quel est le résidu de la mesure $(3 \,;\, 7{,}5)$ ?

**Solution**

1. **4 points.** Il y a quatre coefficients à trouver, donc quatre conditions. À revoir : [Autant de conditions que de coefficients](#autant-de-conditions-que-de-coefficients).
2. **0,75.** On calcule $-1{,}5 \times (1{,}5 - 2)$. À revoir : [La base de Lagrange](#la-base-de-lagrange).
3. **x² − 2x + 3.** Le premier point donne 3 ; les deux autres donnent $c$, qui vaut 1, puis $b$, qui vaut $-2$. À revoir : [Le même polynôme par un système](#le-meme-polynome-par-un-systeme-la-matrice-de-vandermonde).
4. **Non.** Il recopierait les erreurs de mesure et pourrait osciller. On ajuste une parabole. À revoir : [La limite de l'interpolation](#la-limite-de-l-interpolation-le-phenomene-de-runge).
5. **0,5.** Pour l'abscisse 3, la droite donne 7 et la mesure vaut 7,5. À revoir : [Moindres carrés](moindres-carres.md).

## L'essentiel

- La base de Lagrange vaut 1 en une abscisse et 0 aux autres :
  - $\boldsymbol{L_i(x) = \displaystyle\prod_{j \neq i} \frac{x - x_j}{x_i - x_j}}$
- Le polynôme d'interpolation, unique pour $n + 1$ abscisses distinctes :
  - $\boldsymbol{P(x) = \displaystyle\sum_{i=0}^{n} y_i\,L_i(x)}$
- Le système de Vandermonde donne les mêmes coefficients :
  - $\boldsymbol{a_0 + a_1\,x_i + \dots + a_n\,x_i^n = y_i}$
  - $\boldsymbol{\det V = \displaystyle\prod_{i < j} (x_j - x_i) \neq 0}$
- L'ajustement de degré 2 minimise la somme des carrés des résidus :
  - $\boldsymbol{S = \displaystyle\sum \left(y_i - a - b\,x_i - c\,x_i^2\right)^2}$
- Les équations normales :
  - $\boldsymbol{N a + (\sum x_i)\,b + (\sum x_i^2)\,c = \sum y_i}$
  - $\boldsymbol{(\sum x_i)\,a + (\sum x_i^2)\,b + (\sum x_i^3)\,c = \sum x_i y_i}$
  - $\boldsymbol{(\sum x_i^2)\,a + (\sum x_i^3)\,b + (\sum x_i^4)\,c = \sum x_i^2 y_i}$
- On interpole des points exacts, avec peu de points ; on ajuste des mesures bruitées, avec un petit degré.
- Un arc dans les résidus d'une droite dit qu'il manque un terme en $x^2$.
- À quoi cela sert : dessiner une came, suivre l'usure d'un outil, lire entre deux mesures, choisir une pompe.
- Image mentale : la courbe qui passe par chaque point, et la parabole qui passe au milieu du nuage, entourée de petits résidus.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Faire passer un polynôme par $n + 1$ points | base de Lagrange, $P = \sum y_i\,L_i$ | Les formules, exemple travaillé |
| Trouver une parabole par trois points | système de Vandermonde $3 \times 3$ | Exercice 1 |
| Calculer une valeur interpolée sans développer | poids $L_i(x)$, puis $\sum y_i\,L_i(x)$ | Exercices 2, 3 et 4 |
| Obtenir les coefficients du polynôme | système de Vandermonde, pivot de Gauss | Exercice 2 |
| Imposer des pentes en plus des points | une équation par condition sur $P$ ou $P'$ | Exercice 5 |
| Évaluer, dériver, intégrer un profil | $P(x)$, $P'(x)$, $\int P(x)\,\mathrm{d}x$ | Exemple travaillé |
| Ajuster une parabole à des mesures | équations normales $3 \times 3$ | Les formules, exercices 3, 6 et 7 |
| Simplifier les équations normales | variable centrée : $u = (x - \text{milieu}) / \text{pas}$, pour des abscisses régulières | Exercices 6 et 7 |
| Savoir si une droite suffit | résidus en arc : ajouter un terme en $x^2$ | Exercice 6 |
| Croiser deux courbes ajustées | égaler les deux expressions | Exercice 7 |
| Éviter les oscillations | petit degré, ou ajustement | Phénomène de Runge, exercice 3 |

# Ressources et liens

## Sources du cours

- [Jean-Paul Calvi, *Analyse numérique*, université de Toulouse](https://www.math.univ-toulouse.fr/~calvi/NumericalAnalysis/JPC_LAnaNum_0_7_0.pdf) : preuves « La formule des polynômes de base », « Le déterminant de Vandermonde », « L'erreur d'interpolation ».
- [Programme de mathématiques MPSI et MP2I, BO spécial n° 1 du 11 février 2021](https://www.education.gouv.fr/bo/21/Special1/ESRS2035779A.htm) : preuve « Existence et unicité du polynôme d'interpolation de Lagrange ».
- [Université de Strasbourg, *Problème des moindres carrés et régression polynomiale*, licence 3, 2019-2020](https://irma.math.unistra.fr/~franck/cours/TAN2020/TD_TP_6.pdf) : preuve « Les équations normales de la parabole ».
- [*L'usure des outils de coupe*, université de Lille](https://analyse-fabrication.univ-lille.fr/res/F5_usure_outils_coupe.pdf) : usure en dépouille et critère de fin de vie de l'exercice 6.

## Vidéos et liens

- [Vidéo — Exo7 (Université de Lille) : Polynômes, partie 1 : définitions](https://pod.univ-lille.fr/exo7/polynomes/video/1517-polynomes-partie-1-definitions/)
- [Vidéo — Exo7 (Université de Lille) : Polynômes, partie 3 : racine d'un polynôme, factorisation](https://pod.univ-lille.fr/exo7/polynomes/video/1519-polynomes-partie-3-racine-dun-polynome-factorisation/)
- [Vidéo — Øljen : construction des polynômes interpolateurs de Lagrange](https://youtu.be/0L-Q_8wARFg)
- [Vidéo — Øljen : autour du phénomène de Runge](https://youtu.be/ba_ixwaZYYc)
- [YouTube — polynôme d'interpolation de Lagrange, cours et exemple](https://www.youtube.com/results?search_query=polyn%C3%B4me+interpolation+Lagrange+cours)
- [YouTube — matrice de Vandermonde et interpolation](https://www.youtube.com/results?search_query=matrice+de+Vandermonde+interpolation)
- [YouTube — phénomène de Runge](https://www.youtube.com/results?search_query=ph%C3%A9nom%C3%A8ne+de+Runge+interpolation)
- [YouTube — régression polynomiale, moindres carrés degré 2](https://www.youtube.com/results?search_query=r%C3%A9gression+polynomiale+moindres+carr%C3%A9s+degr%C3%A9+2)
- [YouTube — usure en dépouille VB et durée de vie d'un outil](https://www.youtube.com/results?search_query=usure+en+d%C3%A9pouille+VB+dur%C3%A9e+de+vie+outil+coupe)
- [Bibm@th — polynômes interpolateurs de Lagrange](https://www.bibmath.net/dico/index.php?action=affiche&quoi=.%2Fp%2Fpolynomelagrange.html)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
