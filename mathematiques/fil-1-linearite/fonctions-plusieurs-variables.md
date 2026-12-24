---
id: Timmy-MAT-LIN-FPLU-001
titre: Fonctions de plusieurs variables (F311)
niveau: avance
classe: BAC+2
filiere: [BUT, prépa, licence]
tags: [but-gmp, F311, dérivées partielles, gradient, différentielle totale, incertitudes, intégrale double, moment quadratique]
metiers: [Qualité, Conception mécanique et calcul, Méthodes]
ordre: 11
resume: Une grandeur qui dépend de plusieurs autres : dérivées partielles, gradient, différentielle totale pour propager les incertitudes de mesure, et intégrales doubles pour les sections, les centres de gravité et les moments quadratiques.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Fiche PPN : F311 (S3)** · **Vient de** : [dérivées et différentielles (F111)](derivees-differentielles.md) · [calcul intégral (F211)](calcul-integral.md) · [repères et vecteurs](../fil-2-geometrie-vecteurs/reperes-vecteurs.md) (fil 2) · **Sert à** : métrologie (budget d'incertitude), RDM (moments quadratiques), thermique, [MSP et capabilité](../fil-4-statistiques/msp-capabilite.md) (fil 4) · [formes quadratiques et hessienne](polynomes-formes-quadratiques-elements-finis.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressources de mathématiques R3.04 et métrologie (budget d'incertitude) ; repère : fiche F311 (fonctions de plusieurs variables : dérivées partielles, gradient, différentielle totale, calcul d'incertitudes, intégrales doubles, centres de gravité et moments quadratiques) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021 ; Programme de mathématiques des classes préparatoires MP et MPI (BO n° 31 du 26 août 2021) · chapitre « Calcul différentiel et optimisation » (dérivées partielles, gradient) ; Licence Mathématiques, fiche nationale RNCP40113 (France compétences) · bloc BC06 « Manipuler les concepts fondamentaux des mathématiques »

**À la fin de ce cours, vous saurez :**

- calculer des dérivées partielles et un gradient (exercices 1, 2 et 4) ;
- estimer une petite variation avec la différentielle totale (exercices 1 et 2) ;
- établir un budget d'incertitude et choisir l'instrument à améliorer (exercice 6) ;
- calculer une masse, un centre de gravité et un moment quadratique (exemple travaillé, exercices 3 et 5) ;
- trouver le meilleur réglage quand une contrainte est imposée (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une grandeur qui dépend de plusieurs autres

Vous achetez une nappe sur mesure. Son prix dépend de la longueur **et** de la largeur de la table. Si vous ajoutez 10 cm à la longueur, le prix monte. De combien ? La réponse change avec la largeur.

Jusqu'ici, une fonction avait **une** entrée : la distance d'arrêt dépendait de la vitesse, par exemple. En mécanique, c'est rarement si simple :

- le volume d'un arbre dépend de son diamètre **et** de sa longueur ;
- la masse volumique mesurée dépend de la masse, du diamètre **et** de la longueur ;
- la température d'une plaque chauffée dépend de la position du point, donc de **deux** coordonnées $x$ et $y$.

<!-- zone-niveau definition-plusieurs-variables : Terminale → BAC+2 -->
::: niveau Terminale
Au lycée, une fonction $f$ associe à un nombre réel $x$ un seul nombre $f(x)$. Ici, on associe un nombre à un **couple** de nombres $(x \,; y)$, ou à un triplet $(x \,; y \,; z)$.

On écrit $f(x, y)$ : c'est une fonction de **plusieurs variables**, une notion du supérieur. Par exemple, l'aire d'un rectangle de côtés $x$ et $y$ est $f(x, y) = xy$.
:::

::: niveau BAC+1
Une fonction de **plusieurs variables** associe un nombre réel à chaque couple $(x \,; y)$, ou à chaque triplet $(x \,; y \,; z)$, de son domaine. On la note $f(x, y)$ ou $f(x, y, z)$.

Par exemple, l'aire d'un rectangle de côtés $x$ et $y$ est $f(x, y) = xy$ : elle change si l'un des deux côtés change.
:::

::: niveau BAC+2
On écrit $f(x, y)$, ou $f(x, y, z)$ : une fonction de **plusieurs variables**. Elle associe un nombre à chaque combinaison des entrées.
:::

::: facile
Le volume d'un arbre dépend de 2 choses.
Il dépend du diamètre et de la longueur.
On écrit $f(x, y)$.
C'est une fonction de **plusieurs variables**.
:::

## Une carte plutôt qu'une courbe

Une fonction d'une variable se dessine par une courbe. Une fonction de deux variables se dessine comme une **carte** : à chaque point $(x \,; y)$ du plan, on associe une valeur, comme l'altitude sur une carte de randonnée.

Pour la lire, on trace les **lignes de niveau** : les points où la fonction a la même valeur. Sur une carte, ce sont les courbes d'altitude ; sur une plaque chauffée, les **isothermes** (dessin 1 ci-dessous). Là où les lignes sont serrées, la valeur change vite ; là où elles sont espacées, elle change lentement.

::: facile
On dessine une fonction de 2 variables comme une **carte**.
Chaque point du plan a une valeur, comme une altitude.
On relie les points de même valeur.
On obtient des **lignes de niveau**.
Lignes serrées : la valeur change vite.
:::

## Une pente par direction : les dérivées partielles

Sur une courbe, la dérivée donnait **la** pente. Sur une carte, la pente dépend de la direction dans laquelle on marche : vers l'est, on peut monter fort ; vers le nord, rester à plat.

<!-- zone-niveau definition-derivee-partielle : Terminale → BAC+2 -->
::: niveau Terminale
L'idée est de ne bouger **qu'une seule variable**, en gardant l'autre fixe. Avec $f(x, y) = x^2 y + 3y^2$ et $y$ fixé à 2, on obtient une fonction de $x$ seul :

$$g(x) = f(x, 2) = 2x^2 + 12 \qquad g'(x) = 4x$$

Cette dérivée, calculée en gardant $y$ fixe, s'appelle une **dérivée partielle** (notion du supérieur). On la note avec le symbole $\partial$, un « d rond ». C'est comme sur un banc d'essai : on change un seul réglage à la fois.

:::

::: niveau BAC+1
On ne bouge **qu'une seule variable à la fois**, les autres restant fixes. On obtient une fonction d'une seule variable, qu'on dérive avec les règles connues : c'est une **dérivée partielle**. On la note avec le symbole $\partial$, un « d rond » :

$$\frac{\partial f}{\partial x} \text{ : } y \text{ fixe} \qquad \frac{\partial f}{\partial y} \text{ : } x \text{ fixe}$$

Avec $f(x, y) = x^2 y + 3y^2$ et $y$ fixé, on dérive $x^2 y$ comme $x^2$ multiplié par une constante : on trouve $2xy$. C'est comme sur un banc d'essai : on change un seul réglage à la fois.

:::

::: niveau BAC+2
L'idée la plus simple est de ne bouger **qu'une seule variable à la fois**, en gardant les autres fixes. On obtient une fonction d'une seule variable, qu'on sait dériver. Cette dérivée s'appelle une **dérivée partielle** :

- $\dfrac{\partial f}{\partial x}$ : la pente quand on se déplace selon $x$, $y$ restant fixe ;
- $\dfrac{\partial f}{\partial y}$ : la pente quand on se déplace selon $y$, $x$ restant fixe.

Le symbole $\partial$ (un « d rond ») rappelle qu'on ne dérive que **partiellement**, par rapport à une seule variable. C'est exactement ce qu'on fait sur un banc d'essai : on change un seul réglage à la fois pour voir son effet.
:::

::: facile
Sur une carte, la pente dépend de la direction.
On bouge 1 seule variable.
On garde l'autre variable fixe.
On dérive : c'est une **dérivée partielle**.
On l'écrit avec le symbole $\partial$, un « d rond ».
:::

## Le gradient : la montée la plus raide

On range les dérivées partielles dans un vecteur, le **gradient** :

$$\overrightarrow{\mathrm{grad}}\,f = \begin{pmatrix} \partial f / \partial x \\ \partial f / \partial y \end{pmatrix}$$

<!-- zone-niveau sens-gradient : Terminale → BAC+2 -->
::: niveau Terminale
Ce vecteur, le **gradient** (notion du supérieur), a pour coordonnées les deux pentes : celle selon $x$ et celle selon $y$. Il indique la direction dans laquelle $f$ **augmente le plus vite**.

Il coupe les lignes de niveau **à angle droit** (dessin 2). Sur la plaque chauffée, il pointe vers le coin chaud ; la chaleur, elle, va dans l'autre sens, du chaud vers le froid.
:::

::: niveau BAC+1
Le gradient a pour coordonnées les dérivées partielles. Il pointe dans la direction où $f$ **augmente le plus vite**, et il est **orthogonal aux lignes de niveau** (dessin 2).

Sur la plaque chauffée, au point M, il pointe vers la source de chaleur ; la chaleur, elle, s'écoule dans le sens opposé, du chaud vers le froid.
:::

::: niveau BAC+2
Ce vecteur a un sens physique fort : il pointe dans la direction où $f$ **augmente le plus vite**, et il est **perpendiculaire aux lignes de niveau** (dessin 2). Sur la plaque chauffée, il pointe vers la source de chaleur ; la chaleur, elle, s'écoule dans le sens opposé, du chaud vers le froid.
:::

![1. Une plaque chauffée dans un coin : les isothermes à 80, 60, 40 et 30 °C forment des arcs autour de la source, et le point M est sur l'isotherme 40 °C. 2. Au point M : la flèche ∂T/∂x, la flèche ∂T/∂y, et leur somme, le gradient, qui pointe vers le coin chaud, perpendiculaire à l'isotherme](img/plusieurs-variables-carte.svg)

::: facile
On met les dérivées partielles dans un vecteur.
Ce vecteur s'appelle le **gradient**.
Il montre la direction où la valeur monte le plus vite.
Il coupe les lignes de niveau à angle droit.
:::

## Petites variations : la différentielle totale

<!-- zone-niveau idee-differentielle : Terminale → BAC+2 -->
::: niveau Terminale
Au lycée, près de $a$, la courbe se confond avec sa tangente : pour un petit $h$, $f(a + h) \approx f(a) + f'(a)\,h$. Avec deux entrées qui bougent un peu, on additionne l'effet de chacune, au rythme de sa pente.

Pour un rectangle de 20 mm sur 40 mm, l'aire vaut $xy$. Si chaque côté grandit de 0,1 mm :

$$\Delta A \approx 40 \times 0{,}1 + 20 \times 0{,}1 = 6 \text{ mm}^2$$

Le calcul exact donne $20{,}1 \times 40{,}1 - 800 = 6{,}01$ mm² : l'écart est minuscule. Cette somme s'appelle la **différentielle totale** (notion du supérieur).

:::

::: niveau BAC+1
Si toutes les entrées bougent un peu, chacune agit **comme si elle était seule**, au rythme de sa dérivée partielle, et les effets **s'additionnent**. C'est l'idée de la tangente du cours [dérivées et différentielles](derivees-differentielles.md) : de près, la fonction se comporte comme une fonction affine.

Pour l'aire $xy$ d'un rectangle de 20 mm sur 40 mm, si chaque côté grandit de 0,1 mm :

$$\Delta A \approx 40 \times 0{,}1 + 20 \times 0{,}1 = 6 \text{ mm}^2$$

La valeur exacte est 6,01 mm².

:::

::: niveau BAC+2
Si toutes les entrées bougent un peu en même temps, de combien bouge la sortie ? Près d'un point, chaque variable agit **comme si elle était seule**, au rythme de sa dérivée partielle, et les effets **s'additionnent**.

C'est la même idée que la tangente du cours [dérivées et différentielles](derivees-differentielles.md) : de près, toute fonction lisse se comporte comme une fonction affine. Or une fonction affine de plusieurs variables additionne les contributions.
:::

C'est l'outil de base de la **métrologie** : chaque mesure a son incertitude, et la différentielle totale dit combien chacune pèse dans le résultat final.

::: facile
Toutes les entrées changent un peu.
Chaque entrée fait changer un peu la sortie.
On **additionne** ces petits changements.
C'est la **différentielle totale**.
Elle sert à calculer l'erreur d'une mesure.
:::

## Additionner sur une surface : l'intégrale double

L'intégrale simple additionnait des petits rectangles sous une courbe. L'**intégrale double** additionne des petits morceaux $\mathrm{d}A$ d'une **surface**. Additionner $\mathrm{d}A$ donne l'aire ; additionner $y\,\mathrm{d}A$ donne la position du **centre de gravité** ; additionner $y^2\,\mathrm{d}A$ donne le **moment quadratique**, qui mesure la raideur d'une poutre en flexion.

```mermaid
flowchart TB
    F["f(x, y)<br/>plusieurs entrées"] --> P["Dérivées partielles<br/>une variable à la fois"]
    P --> G["Gradient<br/>montée la plus raide"]
    P --> D["Différentielle totale<br/>incertitudes"]
    F --> I["Intégrale double<br/>sur une surface"]
    I --> M["Aire, centre de gravité<br/>moment quadratique"]
```

> **À retenir** : une **dérivée partielle**, c'est dériver par rapport à une variable en **gelant** les autres. Les petites variations de toutes les entrées **s'additionnent**, chacune pesée par sa dérivée partielle.

::: facile
On coupe une surface en tout petits morceaux.
On additionne tous les morceaux.
C'est une **intégrale double**.
Elle donne l'aire ou le **centre de gravité** d'une pièce.
:::

# Les formules

## Dérivées partielles

La dérivée partielle selon $x$, au point $(x_0 \,; y_0)$, est la dérivée d'une fonction d'une seule variable, $x \mapsto f(x, y_0)$ :

$$\frac{\partial f}{\partial x}(x_0, y_0) = \lim_{h \to 0} \frac{f(x_0 + h,\, y_0) - f(x_0, y_0)}{h}$$

- $\dfrac{\partial f}{\partial x}$ : on dérive selon $x$, et $y$ est traité comme une **constante** ;
- $\dfrac{\partial f}{\partial y}$ : on dérive selon $y$, et $x$ est traité comme une constante.

Par exemple, avec $f(x, y) = x^2 y + 3y^2$ :

$$\frac{\partial f}{\partial x} = 2xy \qquad \frac{\partial f}{\partial y} = x^2 + 6y$$

Dans la première, $3y^2$ ne dépend pas de $x$ : c'est une constante, sa dérivée est nulle. Dans la seconde, $x^2$ est une constante qui s'ajoute, une fois $x^2 y$ dérivé.

::: demonstration Pourquoi on peut geler l'autre variable

**Données.** $f(x, y) = x^2 y + 3y^2$ et un point $(x_0 \,; y_0)$.

**On cherche.** La dérivée partielle selon $x$, à partir de la définition.

**Raisonnement.** Démonstration directe : on calcule le quotient de la définition, puis sa limite.

:::: calcul Du quotient à la limite
- [3] On écrit la différence ; les deux termes $3y_0^2$ se compensent :

  $$f(x_0 + h,\, y_0) - f(x_0, y_0) = (x_0 + h)^2\,y_0 - x_0^2\,y_0$$

- [4] On développe et on met $h\,y_0$ en facteur :

  $$f(x_0 + h,\, y_0) - f(x_0, y_0) = h\,y_0\,(2x_0 + h)$$

- [4] On divise par $h$ : le quotient vaut $y_0\,(2x_0 + h)$.
- [1] Quand $h$ tend vers 0 :

  $$\frac{\partial f}{\partial x}(x_0, y_0) = 2\,x_0\,y_0$$

::::

**Conclusion.** On retrouve la règle : $y$ se comporte comme une constante. L'unité est celle de $f$ divisée par celle de $x$.

**Source.** [Arnaud Bodin, *Calcul différentiel*, Exo7, partie « Dérivées partielles »](https://exo7.emath.fr/cours/ch_calculdiff.pdf)

:::

**Ce que cela représente.**

- **Données.** La surface $z = f(x, y)$ au-dessus du plan, et un point M de coordonnées $(x_0 \,; y_0)$.
- **Méthode.** On coupe la surface par le plan vertical $y = y_0$ : la coupe est la courbe ordinaire de $x \mapsto f(x, y_0)$.
- **Résultat.** La pente de la tangente à cette coupe en M est $\partial f / \partial x\,(x_0, y_0)$ ; la coupe $x = x_0$ donne de même $\partial f / \partial y\,(x_0, y_0)$.
- **Interprétation.** Une dérivée partielle est une pente de tangente, exactement comme au lycée, lue sur une coupe de la surface.

![1. Une surface z = f(x, y) au-dessus du plan, coupée en M par le plan y = y₀ (courbe orange) et par le plan x = x₀ (courbe violette). 2. La coupe y = y₀ vue de face : une courbe ordinaire, sa tangente en M, et le triangle de pente qui donne ∂f/∂x](img/plusieurs-variables-partielles.svg)

## Différentielle totale

Quand $x$ varie de $\mathrm{d}x$ et $y$ de $\mathrm{d}y$, la variation de $f$ est, au premier ordre :

$$\mathrm{d}f = \frac{\partial f}{\partial x}\,\mathrm{d}x + \frac{\partial f}{\partial y}\,\mathrm{d}y$$

- $\mathrm{d}x$, $\mathrm{d}y$ : les petites variations des entrées, avec leur signe ;
- chaque terme : la contribution d'une seule entrée ;
- $\mathrm{d}f$ : la variation estimée de la sortie.

Avec trois variables, on ajoute le terme $\dfrac{\partial f}{\partial z}\,\mathrm{d}z$, et ainsi de suite.

Par exemple, pour l'aire $A = xy$ d'une plaque de 50 mm sur 30 mm, avec $\mathrm{d}x = 0{,}1$ mm et $\mathrm{d}y = 0{,}2$ mm :

$$\mathrm{d}A = 30 \times 0{,}1 + 50 \times 0{,}2 = 13 \text{ mm}^2$$

::: demonstration La différentielle totale

**Données.** $f$ a des dérivées partielles continues près de $(x_0 \,; y_0)$. Les entrées varient de $h$ et de $k$.

**On cherche.** La variation $\Delta f = f(x_0 + h,\, y_0 + k) - f(x_0, y_0)$, au premier ordre.

**Raisonnement.** Démonstration directe : on se déplace d'abord selon $x$, puis selon $y$. Sur chaque trajet, une seule variable bouge.

:::: calcul Deux trajets, une variable à la fois
- [3] On ajoute et on retire $f(x_0 + h,\, y_0)$ :

  $$\Delta f = \big[f(x_0 + h,\, y_0) - f(x_0, y_0)\big] + \big[f(x_0 + h,\, y_0 + k) - f(x_0 + h,\, y_0)\big]$$

- [4] Dans le premier crochet, seul $x$ change. L'approximation par la tangente donne $\dfrac{\partial f}{\partial x}(x_0, y_0) \times h$.
- [4] Dans le second, seul $y$ change : on trouve $\dfrac{\partial f}{\partial y}(x_0 + h,\, y_0) \times k$. Cette dérivée est continue, donc proche de sa valeur en $(x_0 \,; y_0)$.
- [1] On additionne ; l'erreur est négligeable devant $h$ et $k$ :

  $$\Delta f \approx \frac{\partial f}{\partial x}(x_0, y_0)\,h + \frac{\partial f}{\partial y}(x_0, y_0)\,k$$

::::

**Conclusion.** Les contributions s'additionnent. Chaque terme est dans l'unité de $f$.

**Source.** [Arnaud Bodin, *Calcul différentiel*, Exo7, proposition 2 et théorème 1](https://exo7.emath.fr/cours/ch_calculdiff.pdf)

:::

## Propager des incertitudes

Une mesure s'écrit $x \pm u_x$, où $u_x$ est son **incertitude**. Deux façons de combiner les contributions.

**Au pire des cas**, toutes les erreurs vont dans le même sens. On additionne les valeurs absolues : c'est sûr, mais pessimiste.

$$\Delta f = \left|\frac{\partial f}{\partial x}\right| u_x + \left|\frac{\partial f}{\partial y}\right| u_y$$

**En quadratique**, les erreurs sont indépendantes et se compensent en partie. On additionne les **carrés**, comme deux côtés d'un triangle rectangle. C'est la méthode du Guide pour l'expression de l'incertitude de mesure (GUM) et des certificats d'étalonnage.

$$u_f = \sqrt{\left(\frac{\partial f}{\partial x}\,u_x\right)^2 + \left(\frac{\partial f}{\partial y}\,u_y\right)^2}$$

Pour un **produit de puissances**, $f = k\,x^a\,y^b$, le calcul se simplifie en incertitudes **relatives** : chaque variable compte avec son exposant.

$$\frac{u_f}{f} = \sqrt{\left(a\,\frac{u_x}{x}\right)^2 + \left(b\,\frac{u_y}{y}\right)^2}$$

Par exemple, pour la section $\dfrac{\pi D^2}{4}$ d'un arbre, l'exposant de $D$ est 2. Un diamètre connu à 0,1 % près donne une aire connue à 0,2 % près.

::: demonstration L'addition des carrés

**Données.** Deux mesures indépendantes, d'erreurs $\varepsilon_x$ et $\varepsilon_y$, nulles en moyenne. Leurs écarts types sont $u_x$ et $u_y$.

**On cherche.** L'écart type $u_f$ de l'erreur sur $f$, puis sa forme relative pour $f = k\,x^a\,y^b$.

**Raisonnement.** Démonstration directe : la différentielle totale donne l'erreur sur $f$, puis on calcule la moyenne de son carré.

:::: calcul La moyenne du carré de l'erreur
- [3] On note $p = \dfrac{\partial f}{\partial x}$ et $q = \dfrac{\partial f}{\partial y}$. L'erreur sur $f$ est $\varepsilon_f \approx p\,\varepsilon_x + q\,\varepsilon_y$, et son carré :

  $$\varepsilon_f^2 \approx p^2\,\varepsilon_x^2 + q^2\,\varepsilon_y^2 + 2\,p\,q\,\varepsilon_x\,\varepsilon_y$$

- [4] On prend la moyenne sur un grand nombre de mesures. Celle de $\varepsilon_x^2$ est $u_x^2$, celle de $\varepsilon_y^2$ est $u_y^2$.
- [4] Les erreurs sont indépendantes et nulles en moyenne, donc le produit $\varepsilon_x\,\varepsilon_y$ est nul en moyenne.
- [1] Il reste :

  $$u_f^2 = (p\,u_x)^2 + (q\,u_y)^2$$

::::

**Le produit de puissances.** On remplace les dérivées partielles :

:::: calcul La forme relative
- [3] On dérive $f = k\,x^a\,y^b$ selon $x$ :

  $$\frac{\partial f}{\partial x} = k\,a\,x^{a-1}\,y^b = a\,\frac{f}{x}$$

- [4] De même, $\dfrac{\partial f}{\partial y} = b\,\dfrac{f}{y}$.
- [1] On remplace dans $u_f^2$ et on divise par $f^2$ :

  $$\left(\frac{u_f}{f}\right)^2 = \left(a\,\frac{u_x}{x}\right)^2 + \left(b\,\frac{u_y}{y}\right)^2$$

::::

**Conclusion.** L'incertitude $u_f$ est dans l'unité de $f$. L'incertitude relative $\dfrac{u_f}{f}$ est sans unité.

**Source.** [Bureau international des poids et mesures, *Guide pour l'expression de l'incertitude de mesure*, JCGM 100:2008, paragraphe 5.1.2 et annexe E.3](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_F.pdf)

:::

**Ce que cela représente.**

- **Données.** Deux contributions, des segments de longueurs $a = |\partial f / \partial x|\,u_x$ et $b = |\partial f / \partial y|\,u_y$.
- **Méthode.** Au pire des cas, on met les segments **bout à bout** ; si les erreurs sont indépendantes, on les place comme deux côtés **perpendiculaires**, et Pythagore donne $u_f^2 = a^2 + b^2$.
- **Résultat.** $\Delta f = a + b$, et l'incertitude type est l'hypoténuse : $u_f = \sqrt{a^2 + b^2}$, avec $\max(a, b) \le u_f \le a + b$.
- **Interprétation.** L'incertitude type ne dépasse jamais la somme, et elle n'est jamais plus courte que la plus grande contribution.

![1. Au pire des cas, les contributions a et b sont mises bout à bout : Δf = a + b. 2. En quadratique, a et b sont les côtés d'un triangle rectangle et l'incertitude type u_f est l'hypoténuse, √(a² + b²), plus courte que a + b](img/plusieurs-variables-incertitudes.svg)

## Intégrale double sur un rectangle

Sur un rectangle $a \le x \le b$, $c \le y \le d$, on intègre d'abord selon une variable, l'autre restant fixée, puis selon la seconde :

$$\iint_R f(x, y)\,\mathrm{d}A = \int_c^d \left( \int_a^b f(x, y)\,\mathrm{d}x \right) \mathrm{d}y$$

- $\mathrm{d}A = \mathrm{d}x\,\mathrm{d}y$ : l'aire d'un petit morceau ;
- l'intégrale intérieure : le total d'une bande, à $y$ fixé ;
- l'intégrale extérieure : la somme des bandes.

Pour une fonction continue, l'ordre ne change pas le résultat : c'est le **théorème de Fubini**.

Par exemple, sur le rectangle $0 \le x \le 3$, $0 \le y \le 2$, avec $f(x, y) = x\,y^2$ :

$$\int_0^2 \left( \int_0^3 x\,y^2\,\mathrm{d}x \right) \mathrm{d}y = \int_0^2 \frac{9}{2}\,y^2\,\mathrm{d}y = 12$$

Si la forme n'est pas un rectangle, les bornes de l'intégrale intérieure dépendent de l'autre variable : la largeur de la bande change avec sa hauteur.

::: demonstration L'ordre d'intégration ne compte pas

**Données.** $f$ est continue sur le rectangle $a \le x \le b$, $c \le y \le d$.

**On cherche.** À montrer que les deux ordres d'intégration donnent le même nombre.

**Raisonnement.** Démonstration directe : on remplace la borne $b$ par une borne mobile $t$, puis on compare deux fonctions de $t$.

:::: calcul Deux fonctions de même dérivée
- [3] On pose :

  $$G(t) = \int_c^d \left( \int_a^t f(x, y)\,\mathrm{d}x \right) \mathrm{d}y \qquad H(t) = \int_a^t \left( \int_c^d f(x, y)\,\mathrm{d}y \right) \mathrm{d}x$$

- [4] On dérive $H$ : c'est une intégrale de borne $t$, donc sa dérivée est la fonction intégrée, prise en $t$ :

  $$H'(t) = \int_c^d f(t, y)\,\mathrm{d}y$$

- [4] On dérive $G$ sous le signe intégrale, ce qu'on admet pour $f$ continue. On trouve la même expression : $G'(t) = H'(t)$.
- [1] $G(a) = H(a) = 0$. Même dérivée et même départ, donc $G(b) = H(b)$.

::::

**Conclusion.** Les deux ordres donnent le même total. Son unité est celle de $f$ multipliée par une aire.

**Source.** [*Intégrales dépendant d'un paramètre*, Exo7, d'après des cours de Luc Rozoy, Bernard Ycart et Raymond Mortini, révisé par Arnaud Bodin, théorème 3](https://exo7.emath.fr/cours/ch_intpar.pdf)

:::

**Ce que cela représente.**

- **Données.** Une courbe $f(x)$ sur $[a \,; b]$, et une surface $f(x, y)$ au-dessus d'une zone $R$ (dessins 1 et 2).
- **Méthode.** On somme des rectangles $f(x)\,\mathrm{d}x$, puis des **colonnes** $f(x, y)\,\mathrm{d}A$ posées sur des petits carrés $\mathrm{d}A = \mathrm{d}x\,\mathrm{d}y$.
- **Résultat.** $\int_a^b f(x)\,\mathrm{d}x$ est une **aire** ; $\iint_R f(x, y)\,\mathrm{d}A$ est un **volume**.
- **Interprétation.** Pour calculer ce volume, on le coupe en **tranches** comme un pain. À $y$ fixé, l'aire de la tranche est une intégrale simple en $x$. On empile ensuite les tranches d'épaisseur $\mathrm{d}y$ (dessin 3).

![1. L'intégrale simple est l'aire sous la courbe f(x), faite de rectangles f(x)·dx entre a et b. 2. L'intégrale double est le volume sous la surface f(x, y) au-dessus de la zone R, fait de colonnes f(x, y)·dA. 3. Le calcul par tranches : à y fixé, l'intégrale intérieure ∫ f(x, y) dx donne l'aire de la coupe ; on empile les tranches d'épaisseur dy](img/plusieurs-variables-integrales.svg)

## Les trois intégrales du mécanicien

Pour une section plane $S$, avec $y$ la distance à un axe horizontal, l'aire est :

$$A = \iint_S \mathrm{d}A$$

La hauteur du centre de gravité est la moyenne des hauteurs, chaque morceau comptant pour son aire :

$$y_G = \frac{1}{A} \iint_S y\,\mathrm{d}A$$

Le **moment quadratique** par rapport à l'axe compte chaque morceau avec le **carré** de sa distance :

$$I = \iint_S y^2\,\mathrm{d}A$$

La matière loin de l'axe pèse donc beaucoup plus. Par exemple, pour un rectangle de largeur $b$ posé sur l'axe, de hauteur $h$, on trouve $A = b\,h$ et $y_G = \dfrac{h}{2}$.

::: demonstration D'où viennent le centre de gravité et le moment quadratique

**Données.** Une plaque homogène $S$, d'aire $A$. Une section de poutre où la contrainte est proportionnelle à la distance à l'axe : $\sigma = k\,y$.

**On cherche.** La hauteur $y_G$ où la plaque s'équilibre, puis le moment fléchissant $M$ de la section.

**Raisonnement.** Démonstration directe : on additionne l'effet de chaque petit morceau.

:::: calcul L'équilibre de la plaque
- [3] Autour de la hauteur $y_G$, chaque morceau fait tourner la plaque en proportion de $(y - y_G)\,\mathrm{d}A$. À l'équilibre, la somme est nulle :

  $$\iint_S (y - y_G)\,\mathrm{d}A = 0$$

- [4] L'intégrale est linéaire, et $y_G$ est une constante :

  $$\iint_S y\,\mathrm{d}A - y_G\,A = 0$$

- [1] On isole $y_G$ :

  $$y_G = \frac{1}{A}\iint_S y\,\mathrm{d}A$$

::::

**La flexion.** On additionne les moments des petites forces :

:::: calcul Le moment de la section
- [3] Un morceau porte la force $\sigma\,\mathrm{d}A = k\,y\,\mathrm{d}A$, à la distance $y$ de l'axe. Son moment est $k\,y^2\,\mathrm{d}A$.
- [4] $k$ est une constante, elle sort de l'intégrale.
- [1] Le moment total est :

  $$M = k\iint_S y^2\,\mathrm{d}A = k\,I$$

::::

**Conclusion.** $y_G$ est en mm. $I$, en mm⁴, mesure ce que la forme de la section apporte à la résistance en flexion.

**Source.** [Michel Rumin, *Cours d'intégration*, Université Paris-Saclay, partie « Une illustration physique : intégrale et centre de gravité »](https://www.imo.universite-paris-saclay.fr/~rumin/enseignement/1_integration_S2PeiP.pdf) pour le centre de gravité. Le calcul en flexion est repris dans le cours [Contraintes normales en flexion](../../resistance-des-materiaux/fil-2-flexion/contraintes-flexion.md).

:::

**Ce que cela représente.**

- **Données.** Une section découpée en petits morceaux $\mathrm{d}A$, chacun à la hauteur $y$ de l'axe.
- **Méthode.** On fait la même somme $\iint p(y)\,\mathrm{d}A$ en changeant le poids de chaque morceau : $p = 1$, puis $p = y$, puis $p = y^2$.
- **Résultat.** $A = \iint \mathrm{d}A$, $y_G = \frac{1}{A}\iint y\,\mathrm{d}A$ et $I = \iint y^2\,\mathrm{d}A$ ; à distance double, le poids $y^2$ est multiplié par $2^2 = 4$.
- **Interprétation.** G descend là où il y a le plus de matière ; pour $I$, un morceau deux fois plus loin de l'axe pèse **quatre** fois plus.

![1. L'aire : on compte les petits morceaux dA d'un triangle. 2. Le centre de gravité : le triangle est découpé en bandes, chacune compte pour son aire et sa hauteur y ; G est au tiers de la hauteur. 3. Le moment quadratique : un rectangle découpé en bandes, plus foncées loin de l'axe, avec à côté le poids y² de chaque bande, nul au centre et maximal aux bords](img/plusieurs-variables-trois-integrales.svg)

## Tableau des symboles

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\partial f / \partial x$ | effet de $x$ seul | sensibilité d'un résultat à une cote |
| $\overrightarrow{\mathrm{grad}}\,f$ | montée la plus raide | flux de chaleur, réglage d'une machine |
| $\mathrm{d}f$ | variation totale | dérive d'une cote calculée |
| $u_f$ | incertitude type composée | budget d'incertitude d'un contrôle |
| $y_G$ | hauteur du centre de gravité | position d'un point de levage |
| $I$ | moment quadratique | raideur d'une poutre en flexion |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    D["Différentielle<br/>(F111)"] --> N["Plusieurs variables<br/>(F311)"]
    C["Calcul intégral<br/>(F211)"] --> N
    N --> M["Métrologie<br/>budget d'incertitude"]
    N --> R["RDM<br/>moments quadratiques"]
    N --> Q["MSP (fil 4)<br/>tolérancement"]
```

Le cours [dérivées et différentielles](derivees-differentielles.md) propageait déjà une incertitude dans le volume d'un arbre. On dérivait par rapport à chaque cote, l'autre étant fixée : c'étaient des dérivées partielles sans le nom. Ici, on généralise à n'importe quel nombre de mesures.

Le [calcul intégral](calcul-integral.md) passe d'une dimension à deux : l'aire sous une courbe devient l'aire, le centre de gravité et le moment quadratique d'une section. La résistance des matériaux (RDM) s'en sert partout. L'addition des carrés revient aussi en statistiques, pour les écarts types de variables indépendantes ([fil 4](../fil-4-statistiques/msp-capabilite.md)).

# Exemple travaillé

**Pourquoi pose-t-on une poutre sur chant ?** Une poutre en acier de section rectangulaire 20 × 40 mm repose sur deux appuis et porte une charge. Calculer son moment quadratique quand elle est posée sur chant (hauteur 40 mm), puis à plat (hauteur 20 mm).

![1. Une poutre sur deux appuis fléchit sous la charge F : le dessus est comprimé, le dessous tiré. 2. La section de largeur b = 20 mm et de hauteur h = 40 mm, découpée en bandes horizontales d'épaisseur dy à la hauteur y de l'axe neutre. 3. La même section sur chant (I ≈ 106 667 mm⁴) et à plat (I ≈ 26 667 mm⁴)](img/plusieurs-variables-section.svg)

**Étape 1, choisir le découpage.** On place l'axe $y = 0$ au milieu de la section, sur l'axe neutre (les fibres qui ne sont ni tirées ni comprimées). La section va de $y = -h/2$ à $y = h/2$ et de $x = -b/2$ à $x = b/2$. On la découpe en bandes horizontales d'épaisseur $\mathrm{d}y$ : toute une bande est à la même distance $y$ de l'axe (dessin 2).

**Étape 2, écrire l'intégrale double.** Le moment quadratique est la somme de $y^2\,\mathrm{d}A$ :

$$I = \int_{-h/2}^{h/2} \left( \int_{-b/2}^{b/2} y^2\,\mathrm{d}x \right) \mathrm{d}y$$

**Étape 3, intégrer selon $x$.** Dans l'intégrale intérieure, $y$ est fixé : $y^2$ est une constante. Intégrer une constante sur une largeur $b$ revient à la multiplier par $b$ :

$$\int_{-b/2}^{b/2} y^2\,\mathrm{d}x = b\,y^2$$

C'est l'aire de la bande ($b\,\mathrm{d}y$) multipliée par $y^2$.

**Étape 4, intégrer selon $y$.** Une primitive de $y^2$ est $y^3/3$ :

$$I = b \left[ \frac{y^3}{3} \right]_{-h/2}^{h/2} = \frac{b}{3} \left( \frac{h^3}{8} + \frac{h^3}{8} \right) = \frac{b\,h^3}{12}$$

**Étape 5, comparer les deux positions.** Sur chant, $b = 20$ mm et $h = 40$ mm :

$$I_{\text{chant}} = \frac{20 \times 40^3}{12} \approx 106\,667 \text{ mm}^4$$

À plat, $b = 40$ mm et $h = 20$ mm :

$$I_{\text{plat}} = \frac{40 \times 20^3}{12} \approx 26\,667 \text{ mm}^4$$

**Sur le graphe.**

- **Parabole.** Après l'intégrale selon $x$, il reste à intégrer $b\,y^2$ selon $y$ : le moment quadratique est l'**aire sous cette parabole**.
- **Sur chant.** On intègre $20\,y^2$ de $-20$ à $20$ : $I \approx 106\,667$ mm⁴.
- **À plat.** On intègre $40\,y^2$ de $-10$ à $10$ : $I \approx 26\,667$ mm⁴.
- **Interprétation.** La parabole à plat monte deux fois plus vite, mais s'arrête deux fois plus tôt, là où $y^2$ est encore petit : son aire est quatre fois plus faible.

![Graphes exacts de b·y² : en vert, 20·y² pour y de −20 à 20 mm, d'aire I ≈ 106 667 mm⁴ ; en violet, 40·y² pour y de −10 à 10 mm, d'aire I ≈ 26 667 mm⁴](img/plusieurs-variables-graphe-poutre.svg)

**Étape 6, interpréter.** Même poutre, même quantité d'acier, et pourtant un moment quadratique **quatre fois plus grand** sur chant :

$$\frac{I_{\text{chant}}}{I_{\text{plat}}} = \frac{20 \times 40^3}{40 \times 20^3} = \frac{40^2}{20^2} = 4$$

La flèche d'une poutre est inversement proportionnelle à $I$ : posée sur chant, elle fléchit quatre fois moins.

La raison est dans le $y^2$ : la hauteur entre au **cube** dans $b\,h^3/12$, la largeur seulement à la puissance 1. Éloigner la matière de l'axe neutre est le moyen le plus efficace de raidir une poutre ; c'est tout le principe des profilés en I.

# Pièges classiques

> **Piège classique** : oublier de « geler » les autres variables.
>
> - **Copie fautive.** « Pour $f(x, y) = x^2 y$, $\partial f / \partial x = 2x$. »
> - **Diagnostic.** Le facteur $y$ a disparu. Il est constant, mais il multiplie $x^2$ : il reste.
> - **Correction.** $\partial f / \partial x = 2xy$.

> **Piège n°2** : additionner des incertitudes sans les peser.
>
> - **Copie fautive.** « 0,01 mm sur le diamètre et 0,5 g sur la masse : la masse est la moins bonne mesure. »
> - **Diagnostic.** On compare des millimètres et des grammes.
> - **Correction.** On multiplie chaque incertitude par sa dérivée partielle, ou on passe en incertitudes **relatives**. Toutes parlent alors du même résultat.

> **Piège n°3** : confondre les deux façons de combiner.
>
> - **Copie fautive.** « Contributions 3 et 4, donc incertitude type 7. »
> - **Diagnostic.** 7 est la somme au pire des cas, une borne pessimiste.
> - **Correction.** L'incertitude type est $\sqrt{3^2 + 4^2} = 5$. On précise toujours laquelle on donne.

> **Piège n°4** : oublier l'exposant dans une incertitude relative.
>
> - **Copie fautive.** « $D$ est connu à 1 % près, donc $D^2$ aussi. »
> - **Diagnostic.** La dérivée de $D^2$ est $2D$ : l'effet est doublé.
> - **Correction.** $D^2$ est connu à 2 % près. Une cote au cube compterait triple.

> **Piège n°5** : garder des bornes fixes sur une forme qui n'est pas un rectangle.
>
> - **Copie fautive.** « Aire du triangle de base 60 et de hauteur 90 : $\displaystyle\int_0^{90}\!\int_0^{60} \mathrm{d}x\,\mathrm{d}y = 5\,400$. »
> - **Diagnostic.** C'est l'aire du rectangle entier. La largeur du triangle diminue avec la hauteur.
> - **Correction.** À la hauteur $y$, la largeur est $60\left(1 - \dfrac{y}{90}\right)$, et l'aire vaut 2 700.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Aire d'une plaque rectangulaire

**Difficulté : 1/5**

Une plaque rectangulaire mesure $x = 40$ mm sur $y = 25$ mm. Après découpe, on mesure $x = 40{,}2$ mm et $y = 24{,}9$ mm. Son aire vaut $A(x, y) = x\,y$.

1. Calculer $\partial A / \partial x$ et $\partial A / \partial y$ au point $(40 \,; 25)$.
2. Estimer la variation de l'aire par la différentielle totale, puis la comparer au calcul exact.

**Solution**

1. **Dérivées partielles.** En gelant $y$, $\partial A / \partial x = y = 25$ ; en gelant $x$, $\partial A / \partial y = x = 40$.

2. **Différentielle**, avec $\mathrm{d}x = 0{,}2$ et $\mathrm{d}y = -0{,}1$ :

   $$\mathrm{d}A = 25 \times 0{,}2 + 40 \times (-0{,}1) = 5 - 4 = 1 \text{ mm}^2$$

   Le calcul exact donne $40{,}2 \times 24{,}9 - 1\,000 = 0{,}98$ mm² : l'écart, $0{,}02$, est le produit $\mathrm{d}x\,\mathrm{d}y$ négligé.

::: demonstration

**Données.** $A(x, y) = x\,y$, avec $x = 40$ mm, $y = 25$ mm, $\mathrm{d}x = 0{,}2$ mm et $\mathrm{d}y = -0{,}1$ mm.

**On cherche.** Les dérivées partielles, la variation estimée et la variation exacte.

**Raisonnement.** Démonstration directe : on dérive selon chaque variable, puis on compare avec le développement exact.

:::: calcul La variation de l'aire
- [3] Si $y$ est fixé, $A$ est proportionnelle à $x$, et inversement :

  $$\frac{\partial A}{\partial x} = y \qquad \frac{\partial A}{\partial y} = x$$

- [4] La différentielle totale est :

  $$\mathrm{d}A = y\,\mathrm{d}x + x\,\mathrm{d}y$$

- [1] On développe la variation exacte pour comparer :

  $$(x + \mathrm{d}x)(y + \mathrm{d}y) - x\,y = \mathrm{d}A + \mathrm{d}x\,\mathrm{d}y$$

::::

**Application numérique.** $\mathrm{d}A = 25 \times 0{,}2 - 40 \times 0{,}1 = 1$ mm², et $\mathrm{d}x\,\mathrm{d}y = -0{,}02$ mm².

**Conclusion.** La différentielle annonce 1 mm² de plus ; la variation exacte est de 0,98 mm².

:::

```python run
WIDTH, HEIGHT = 40.0, 25.0  # mm
WIDTH_CHANGE, HEIGHT_CHANGE = 0.2, -0.1  # mm

differential = HEIGHT * WIDTH_CHANGE + WIDTH * HEIGHT_CHANGE
new_area = (WIDTH + WIDTH_CHANGE) * (HEIGHT + HEIGHT_CHANGE)
exact = new_area - WIDTH * HEIGHT
text = f"différentielle : {differential:.2f} mm² ; exact : {exact:.2f} mm²"
print(text.replace(".", ","))
print(f"écart : {differential - exact:.2f} mm²".replace(".", ","))
```

![Les lignes de niveau de A(x, y) = x y, A = 1 000 et A = 1 001 mm², pour x autour de 40 mm ; le point (40 ; 25) est sur la ligne 1 000, le point (40,2 ; 24,9) donne A = 1 000,98](img/plusieurs-variables-rectangle.svg)

**Sur le graphe.**

- **Ligne bleue.** Tous les rectangles d'aire 1 000 mm², dont $(40 \,; 25)$.
- **Tirets orange.** Les rectangles d'aire 1 001 mm², à peine au-dessus.
- **Point vert.** $(40{,}2 \,; 24{,}9)$ est presque sur les tirets : l'aire a gagné 0,98 mm².
- **Interprétation.** Gagner en largeur et perdre en hauteur se compensent en partie : la différentielle chiffre ce bilan.

## Exercice 2 — Dérivées partielles et différentielle

**Difficulté : 2/5**

Soit $f(x, y) = x^2 y + 3y^2$.

1. Calculer les dérivées partielles au point $(1 \,; 2)$, puis le gradient.
2. On passe de $(1 \,; 2)$ à $(1{,}1 \,; 1{,}95)$. Estimer la variation de $f$ par la différentielle, puis comparer au calcul exact.

**Solution**

1. **Dérivées partielles.** On dérive par rapport à $x$ en gelant $y$, puis l'inverse :

   $$\frac{\partial f}{\partial x} = 2xy \qquad \frac{\partial f}{\partial y} = x^2 + 6y$$

   Au point $(1 \,; 2)$ :

   $$\frac{\partial f}{\partial x}(1, 2) = 2 \times 1 \times 2 = 4 \qquad \frac{\partial f}{\partial y}(1, 2) = 1 + 12 = 13$$

   Le gradient est le vecteur $(4 \,; 13)$ : depuis ce point, $f$ monte beaucoup plus vite selon $y$ que selon $x$.

   **Sur le graphe.**

   - **Surface.** $z = x^2 y + 3y^2$, tracée ci-dessous avec ses deux coupes en M(1 ; 2 ; 14).
   - **Coupe $y = 2$.** La parabole $z = 2x^2 + 12$ ; sa tangente en $x = 1$ monte de 2 quand on avance de 0,5 : pente $2 / 0{,}5 = 4$.
   - **Coupe $x = 1$.** La courbe $z = y + 3y^2$ ; sa tangente en $y = 2$ monte de 6,5 pour 0,5 : pente $6{,}5 / 0{,}5 = 13$.
   - **Interprétation.** Les deux pentes lues sont les dérivées partielles calculées.

   ![1. La surface exacte z = x²y + 3y² pour x de 0 à 2 et y de 1 à 3, avec le point M(1 ; 2 ; 14), la coupe y = 2 en orange et la coupe x = 1 en violet. 2. La coupe y = 2 : z = 2x² + 12 et sa tangente de pente 4 en M. 3. La coupe x = 1 : z = y + 3y² et sa tangente de pente 13 en M](img/plusieurs-variables-graphe-ex1.svg)

2. **Différentielle.** Les variations sont $\mathrm{d}x = 0{,}1$ et $\mathrm{d}y = -0{,}05$. Chaque variable apporte sa contribution :

   $$\mathrm{d}f = 4 \times 0{,}1 + 13 \times (-0{,}05) = 0{,}4 - 0{,}65 = -0{,}25$$

   L'augmentation de $x$ fait monter $f$, la baisse de $y$ la fait descendre plus fort : au total, $f$ baisse.

   **Calcul exact.** $f(1, 2) = 2 + 12 = 14$ et

   $$f(1{,}1 \,; 1{,}95) = 1{,}21 \times 1{,}95 + 3 \times 1{,}95^2 = 2{,}3595 + 11{,}4075 = 13{,}767$$

   La variation exacte vaut $13{,}767 - 14 = -0{,}233$, très proche de l'estimation $-0{,}25$. L'écart vient des termes du second ordre, négligés par la différentielle : il diminue quand les variations sont plus petites.

::: demonstration

**Données.** $f(x, y) = x^2 y + 3y^2$, au point $(1 \,; 2)$, avec $\mathrm{d}x = 0{,}1$ et $\mathrm{d}y = -0{,}05$.

**On cherche.** Le gradient, la variation estimée et la variation exacte.

**Raisonnement.** Démonstration directe : les dérivées partielles donnent le gradient, puis la différentielle.

:::: calcul Le gradient et la différentielle
- [3] On dérive selon $x$, avec $y$ constant : $3y^2$ disparaît.

  $$\frac{\partial f}{\partial x} = 2xy$$

- [4] On dérive selon $y$, avec $x$ constant :

  $$\frac{\partial f}{\partial y} = x^2 + 6y$$

- [1] La différentielle totale est :

  $$\mathrm{d}f = 2xy\,\mathrm{d}x + (x^2 + 6y)\,\mathrm{d}y$$

::::

**Application numérique.** Au point $(1 \,; 2)$ :

- **Gradient.** $2 \times 1 \times 2 = 4$ et $1 + 12 = 13$.
- **Estimation.** $4 \times 0{,}1 - 13 \times 0{,}05 = -0{,}25$.
- **Valeur exacte.** $f(1{,}1 \,; 1{,}95) - f(1, 2) = 13{,}767 - 14 = -0{,}233$.

**Conclusion.** Le gradient est $(4 \,; 13)$. La variation estimée, $-0{,}25$, est proche de la variation exacte, $-0{,}233$. Ces nombres sont sans unité.

:::

```python run
def f(x, y):
    return x**2 * y + 3 * y**2

def partial_x(x, y):
    return 2 * x * y

def partial_y(x, y):
    return x**2 + 6 * y

X0, Y0 = 1, 2
DX, DY = 0.1, -0.05

gradient = (partial_x(X0, Y0), partial_y(X0, Y0))
estimated_change = gradient[0] * DX + gradient[1] * DY
exact_change = f(X0 + DX, Y0 + DY) - f(X0, Y0)

print(f"gradient en (1 ; 2) : ({gradient[0]} ; {gradient[1]})")
print(f"variation estimée : {estimated_change:.2f}".replace(".", ","))
print(f"variation exacte : {exact_change:.3f}".replace(".", ","))
```

## Exercice 3 — Centre de gravité d'une plaque triangulaire

**Difficulté : 3/5**

Une plaque en triangle isocèle a une base de 60 mm (posée sur l'axe $y = 0$) et une hauteur de 90 mm. Trouver la hauteur $y_G$ de son centre de gravité par une intégrale double.

**Solution**

1. **Découper en bandes.** À la hauteur $y$, une bande horizontale d'épaisseur $\mathrm{d}y$ a une largeur qui diminue de 60 mm (en bas) à 0 (au sommet), de façon linéaire (Thalès) :

   $$\ell(y) = 60\left(1 - \frac{y}{90}\right)$$

   Son aire est $\mathrm{d}A = \ell(y)\,\mathrm{d}y$. L'intégrale selon $x$ est déjà faite : c'est la largeur.

2. **Aire.** On additionne les bandes de $y = 0$ à $y = 90$ :

   $$A = \int_0^{90} 60\left(1 - \frac{y}{90}\right) \mathrm{d}y = 60 \left[ y - \frac{y^2}{180} \right]_0^{90} = 60 \times 45 = 2\,700 \text{ mm}^2$$

   On retrouve $\frac{60 \times 90}{2}$ ✓.

3. **Moment statique.** Chaque bande compte avec sa hauteur $y$ :

   $$\iint y\,\mathrm{d}A = \int_0^{90} 60\left(y - \frac{y^2}{90}\right) \mathrm{d}y = 60 \left[ \frac{y^2}{2} - \frac{y^3}{270} \right]_0^{90}$$

   $$\iint y\,\mathrm{d}A = 60\,(4\,050 - 2\,700) = 81\,000 \text{ mm}^3$$

4. **Centre de gravité.**

   $$y_G = \frac{81\,000}{2\,700} = 30 \text{ mm}$$

   C'est le tiers de la hauteur, comme dans tout triangle.

   **Sur les graphes.**

   - **Droite.** L'aire de la plaque est l'aire sous la droite $\ell(y)$ : $A = 2\,700$ mm².
   - **Parabole.** Le moment statique est l'aire sous $y\,\ell(y)$, nulle en bas ($y = 0$) et en haut ($\ell = 0$), maximale en $y = 45$ : $45 \times 30 = 1\,350$.
   - **Interprétation.** $y_G = 81\,000 / 2\,700 = 30$ mm : le centre de gravité est près de la base, là où il y a le plus de matière.

   ![1. La plaque triangulaire de base 60 mm et de hauteur 90 mm, une bande de largeur ℓ(y) à la hauteur y, et G à y = 30. 2. La droite ℓ(y) = 60(1 − y/90), d'aire 2 700 dessous. 3. La parabole y·ℓ(y), maximale (1 350) en y = 45, d'aire 81 000 dessous](img/plusieurs-variables-graphe-ex2.svg)

::: demonstration

**Données.** Un triangle isocèle de base $b = 60$ mm, posée sur l'axe $y = 0$, et de hauteur $H = 90$ mm.

**On cherche.** La hauteur $y_G$ du centre de gravité.

**Raisonnement.** Démonstration directe : Thalès donne la largeur d'une bande, puis Fubini ramène l'intégrale double à une intégrale simple.

:::: calcul L'aire et le moment statique
- [3] À la hauteur $y$, la largeur est $\ell(y) = b\left(1 - \dfrac{y}{H}\right)$. On intègre les bandes :

  $$A = \int_0^H b\left(1 - \frac{y}{H}\right)\mathrm{d}y = b\left[y - \frac{y^2}{2H}\right]_0^H = \frac{b\,H}{2}$$

- [4] Chaque bande compte ensuite avec sa hauteur :

  $$\iint y\,\mathrm{d}A = b\left[\frac{y^2}{2} - \frac{y^3}{3H}\right]_0^H = \frac{b\,H^2}{6}$$

- [1] On divise par l'aire :

  $$y_G = \frac{b\,H^2}{6} \times \frac{2}{b\,H} = \frac{H}{3}$$

::::

**Application numérique.** $A = 2\,700$ mm², le moment statique vaut 81 000 mm³ et $y_G = 90/3 = 30$ mm.

**Conclusion.** Le centre de gravité est à 30 mm de la base, au tiers de la hauteur.

:::

```python run
BASE = 60  # mm
HEIGHT = 90  # mm
STRIP_COUNT = 200_000

def width(y):
    return BASE * (1 - y / HEIGHT)

dy = HEIGHT / STRIP_COUNT
middles = [(i + 0.5) * dy for i in range(STRIP_COUNT)]

area = sum(width(y) * dy for y in middles)
static_moment = sum(y * width(y) * dy for y in middles)
y_g = static_moment / area

print(f"A ≈ {area:.0f} mm²")
print(f"moment statique ≈ {static_moment:.0f} mm³")
print(f"yG ≈ {y_g:.0f} mm")
```

## Exercice 4 — Gradient d'une carte de température

**Difficulté : 3/5**

Sur une plaque chauffée par son centre, la température vaut $T(x, y) = 80 - x^2 - 2y^2$ (°C, $x$ et $y$ en cm). Un capteur se trouve au point $(3 \,; 2)$.

1. Calculer $T(3, 2)$ et le gradient de $T$ en ce point.
2. Dans quelle direction la température augmente-t-elle le plus vite ? À quel rythme ?
3. Le capteur se déplace dans la direction du vecteur unitaire $\vec{u} = (0{,}6 \,; 0{,}8)$. La température monte-t-elle ou baisse-t-elle, et à quel rythme ?

**Solution**

1. **Gradient.** $T(3, 2) = 80 - 9 - 8 = 63$ °C ; $\partial T / \partial x = -2x = -6$ et $\partial T / \partial y = -4y = -8$, donc $\overrightarrow{\mathrm{grad}}\,T(3, 2) = (-6 \,; -8)$.

2. **Plus forte montée.** Dans la direction du gradient, vers le centre ; le rythme est sa norme, $\sqrt{36 + 64} = 10$ °C/cm.

3. **Dérivée dans la direction $\vec{u}$.** $\overrightarrow{\mathrm{grad}}\,T \cdot \vec{u} = -6 \times 0{,}6 - 8 \times 0{,}8 = -10$ °C/cm : la température **baisse** de 10 °C par cm, le plus vite possible, car $\vec{u}$ est opposé au gradient.

::: demonstration

**Données.** $T(x, y) = T_0 - x^2 - 2y^2$, avec $T_0 = 80$ °C, $x$ et $y$ en cm. Le capteur est en $(3 \,; 2)$ et $\vec{u} = (0{,}6 \,; 0{,}8)$ est de norme 1.

**On cherche.** Le gradient, la direction de plus forte montée, puis le rythme dans la direction $\vec{u}$.

**Raisonnement.** Démonstration directe : dérivées partielles, puis produit scalaire du gradient par une direction.

:::: calcul Le gradient et la plus forte montée
- [3] On dérive selon chaque variable :

  $$\overrightarrow{\mathrm{grad}}\,T = (-2x \,; -4y)$$

- [4] Pour une direction $\vec{v}$ de norme 1, qui fait un angle $\varphi$ avec le gradient, le rythme est :

  $$\overrightarrow{\mathrm{grad}}\,T \cdot \vec{v} = \lVert\overrightarrow{\mathrm{grad}}\,T\rVert \cos\varphi$$

- [1] Ce rythme est maximal pour $\cos\varphi = 1$, dans la direction du gradient. Il vaut alors $\lVert\overrightarrow{\mathrm{grad}}\,T\rVert$.

::::

**Application numérique.** Au point $(3 \,; 2)$ :

- **Température.** $80 - 9 - 8 = 63$ °C.
- **Gradient.** $(-6 \,; -8)$, de norme $\sqrt{36 + 64} = 10$ °C/cm.
- **Direction $\vec{u}$.** $-6 \times 0{,}6 - 8 \times 0{,}8 = -10$ °C/cm.

**Conclusion.** La température monte le plus vite vers le centre, de 10 °C/cm. Dans la direction $\vec{u}$, opposée au gradient, elle baisse de 10 °C/cm.

:::

```python run
from math import hypot

POINT = (3.0, 2.0)  # cm
DIRECTION = (0.6, 0.8)  # vecteur unitaire
STEP = 1e-5  # cm

def temperature(x, y):
    return 80 - x**2 - 2 * y**2

x, y = POINT
grad_x = (temperature(x + STEP, y) - temperature(x - STEP, y)) / (2 * STEP)
grad_y = (temperature(x, y + STEP) - temperature(x, y - STEP)) / (2 * STEP)
directional = grad_x * DIRECTION[0] + grad_y * DIRECTION[1]
print(f"T = {temperature(x, y):.0f} °C")
print(f"gradient ≈ ({grad_x:.3f} ; {grad_y:.3f})".replace(".", ","))
print(f"norme ≈ {hypot(grad_x, grad_y):.3f} °C/cm".replace(".", ","))
text = f"dérivée dans la direction u : {directional:.3f} °C/cm"
print(text.replace(".", ","))
```

![Les lignes de niveau de T(x, y) = 80 − x² − 2y² : 60, 70 et 77 °C, ellipses centrées sur l'origine ; au point (3 ; 2), T = 63 °C et le gradient (−6 ; −8) pointe vers le centre chaud](img/plusieurs-variables-gradient.svg)

**Sur le graphe.**

- **Ellipses bleues.** Les lignes d'égale température ; elles sont plus serrées dans la direction $y$ : à la même distance du centre, $T$ y varie deux fois plus vite.
- **Point violet.** Le capteur, entre les lignes de 60 et 70 °C, à 63 °C.
- **Flèche orange.** Le gradient, perpendiculaire à la ligne de niveau, pointe vers le centre chaud.
- **Interprétation.** Se déplacer le long d'une ellipse ne change pas la température ; suivre la flèche la fait monter de 10 °C par cm.

## Exercice 5 — Plaque à densité variable

**Difficulté : 4/5**

Une plaque composite rectangulaire de 2 m sur 1 m est renforcée vers un coin. Sa masse surfacique vaut $\rho(x, y) = 2 + x\,y$ (kg/m², $0 \le x \le 2$, $0 \le y \le 1$).

1. Calculer sa masse $M = \displaystyle\iint_R \rho(x, y)\,\mathrm{d}A$.
2. Calculer les coordonnées de son centre de gravité $x_G = \dfrac{1}{M}\displaystyle\iint_R x\,\rho\,\mathrm{d}A$ et $y_G = \dfrac{1}{M}\displaystyle\iint_R y\,\rho\,\mathrm{d}A$.
3. Comparer au centre géométrique. Où faut-il placer le point de levage ?

**Solution**

1. **Masse.** On intègre en $y$, puis en $x$ :

   $$M = \int_0^2 \left(2 + \frac{x}{2}\right)\mathrm{d}x = 4 + 1 = 5 \text{ kg}$$

2. **Moments.**

   $$\iint_R x\,\rho\,\mathrm{d}A = \int_0^2 \left(2x + \frac{x^2}{2}\right)\mathrm{d}x = 4 + \frac{4}{3} = \frac{16}{3}$$

   $$\iint_R y\,\rho\,\mathrm{d}A = \int_0^2 \left(1 + \frac{x}{3}\right)\mathrm{d}x = 2 + \frac{2}{3} = \frac{8}{3}$$

   D'où $x_G = 16/15 \approx 1{,}067$ m et $y_G = 8/15 \approx 0{,}533$ m.

3. **Décalage.** Le centre géométrique est en $(1 \,; 0{,}5)$ : G est décalé de 6,7 cm en $x$ et de 3,3 cm en $y$, vers le coin renforcé. Le point de levage se place en G.

::: demonstration

**Données.** Une plaque $0 \le x \le a$, $0 \le y \le c$, avec $a = 2$ m et $c = 1$ m. $\rho(x, y) = \rho_0 + k\,x\,y$, avec $\rho_0 = 2$ kg/m² et $k = 1$ kg/m⁴.

**On cherche.** La masse $M$, puis $x_G$ et $y_G$.

**Raisonnement.** Démonstration directe : sur un rectangle, le théorème de Fubini donne deux intégrales simples successives.

:::: calcul La masse
- [3] À $x$ fixé, on intègre selon $y$ :

  $$\int_0^c (\rho_0 + k\,x\,y)\,\mathrm{d}y = \rho_0\,c + \frac{k\,c^2}{2}\,x$$

- [4] On intègre selon $x$, de 0 à $a$.
- [1] On obtient :

  $$M = \rho_0\,a\,c + \frac{k\,a^2\,c^2}{4}$$

::::

**Les moments.** On multiplie $\rho$ par $x$, puis par $y$ :

:::: calcul Les moments
- [3] Le facteur $x$ reste constant dans l'intégrale selon $y$ :

  $$\iint_R x\,\rho\,\mathrm{d}A = \int_0^a \left(\rho_0\,c\,x + \frac{k\,c^2}{2}\,x^2\right)\mathrm{d}x$$

- [4] On intègre les puissances de $x$ :

  $$\iint_R x\,\rho\,\mathrm{d}A = \frac{\rho_0\,a^2\,c}{2} + \frac{k\,a^3\,c^2}{6}$$

- [1] $x$ et $y$ jouent le même rôle : on échange $a$ et $c$ pour l'autre moment.

  $$\iint_R y\,\rho\,\mathrm{d}A = \frac{\rho_0\,a\,c^2}{2} + \frac{k\,a^2\,c^3}{6}$$

::::

**Application numérique.** On remplace $a$, $c$, $\rho_0$ et $k$ :

- **Masse.** $M = 4 + 1 = 5$ kg.
- **Moments.** $4 + \dfrac{4}{3} = \dfrac{16}{3}$ kg·m et $2 + \dfrac{2}{3} = \dfrac{8}{3}$ kg·m.
- **Centre de gravité.** $x_G = 16/15 \approx 1{,}067$ m et $y_G = 8/15 \approx 0{,}533$ m.

**Conclusion.** La plaque pèse 5 kg. Son centre de gravité est en (1,07 m ; 0,53 m), décalé vers le coin le plus dense.

:::

```python run
LENGTH, WIDTH = 2.0, 1.0  # m
CELLS = 400  # par côté

def density(x, y):
    return 2 + x * y

dx, dy = LENGTH / CELLS, WIDTH / CELLS
mass = moment_x = moment_y = 0.0
for i in range(CELLS):
    x = (i + 0.5) * dx
    for j in range(CELLS):
        y = (j + 0.5) * dy
        piece = density(x, y) * dx * dy
        mass += piece
        moment_x += x * piece
        moment_y += y * piece
print(f"M ≈ {mass:.4f} kg".replace(".", ","))
text = f"xG ≈ {moment_x / mass:.4f} m ; 16/15 = {16 / 15:.4f}"
print(text.replace(".", ","))
print(f"yG ≈ {moment_y / mass:.4f} m ; 8/15 = {8 / 15:.4f}".replace(".", ","))
```

![La plaque de 2 m × 1 m de densité ρ(x, y) = 2 + x y, avec les lignes ρ = 2,5, 3 et 3,5 ; le centre géométrique (1 ; 0,5) et le centre de gravité G ≈ (1,07 ; 0,53) ; masse 5 kg](img/plusieurs-variables-plaque.svg)

**Sur le graphe.**

- **Tirets orange.** Les lignes d'égale densité, des hyperboles $x\,y = \text{constante}$ : la plaque est plus dense vers le coin $(2 \,; 1)$.
- **Point gris.** Le centre géométrique $(1 \,; 0{,}5)$, qui serait G pour une plaque homogène.
- **Point violet.** G, décalé vers le coin dense.
- **Interprétation.** Lever la plaque par son centre géométrique la ferait pencher : on lève en G.

## Exercice 6 — Budget d'incertitude d'une masse volumique

**Difficulté : 4/5**

Un lot de barres arrive sans étiquette. Pour vérifier que c'est bien de l'acier, on mesure la masse volumique d'une éprouvette cylindrique : $\rho = \dfrac{m}{V}$ avec $V = \dfrac{\pi D^2 L}{4}$. Les mesures et leurs incertitudes types sont :

- masse à la balance : $m = 1\,185{,}0 \pm 0{,}5$ g ;
- diamètre au micromètre : $D = 40{,}00 \pm 0{,}01$ mm ;
- longueur au pied à coulisse : $L = 120{,}0 \pm 0{,}1$ mm.

![1. L'éprouvette cylindrique avec son diamètre D = 40,00 ± 0,01 mm et sa longueur L = 120,0 ± 0,1 mm, et la balance qui affiche 1 185,0 g ± 0,5 g. 2. Les parts de chaque mesure dans l'incertitude sur la masse volumique : longueur ≈ 62 %, diamètre ≈ 22 %, masse ≈ 16 %](img/plusieurs-variables-masse-volumique.svg)

1. Calculer $\rho$ en g/cm³.
2. Écrire les dérivées partielles de $\rho$ et la contribution de chaque mesure à l'incertitude.
3. Donner l'incertitude au pire des cas, puis l'incertitude type (quadratique). Quelle mesure pèse le plus ?
4. Quel instrument faut-il améliorer en priorité ? Que devient l'incertitude si on mesure $L$ à $\pm 0{,}02$ mm ?

**Solution**

1. **Masse volumique.** En centimètres, $D = 4{,}000$ cm et $L = 12{,}00$ cm :

   $$V = \frac{\pi \times 4^2 \times 12}{4} \approx 150{,}80 \text{ cm}^3$$

   $$\rho = \frac{1\,185{,}0}{150{,}80} \approx 7{,}858 \text{ g/cm}^3$$

   C'est bien la masse volumique d'un acier (environ 7,85).

2. **Dérivées partielles.** On écrit $\rho = \dfrac{4\,m}{\pi D^2 L}$ et on dérive par rapport à chaque mesure en gelant les deux autres :

   $$\frac{\partial \rho}{\partial m} = \frac{\rho}{m} \qquad \frac{\partial \rho}{\partial D} = -\frac{2\rho}{D} \qquad \frac{\partial \rho}{\partial L} = -\frac{\rho}{L}$$

   Le signe moins dit qu'un diamètre ou une longueur surestimés font **baisser** $\rho$ calculée. Le 2 vient du carré de $D$. Les contributions, en g/cm³ :

   $$\frac{\rho}{m}\,u_m = 7{,}858 \times \frac{0{,}5}{1\,185} \approx 0{,}0033$$

   $$\frac{2\rho}{D}\,u_D = 7{,}858 \times \frac{2 \times 0{,}01}{40} \approx 0{,}0039$$

   $$\frac{\rho}{L}\,u_L = 7{,}858 \times \frac{0{,}1}{120} \approx 0{,}0065$$

3. **Combiner.** Au pire des cas, on additionne :

   $$\Delta\rho = 0{,}0033 + 0{,}0039 + 0{,}0065 \approx 0{,}014 \text{ g/cm}^3$$

   En quadratique, on additionne les carrés :

   $$u_\rho = \sqrt{0{,}0033^2 + 0{,}0039^2 + 0{,}0065^2} \approx 0{,}008 \text{ g/cm}^3$$

   Résultat : $\rho = 7{,}858 \pm 0{,}008$ g/cm³ (incertitude type). Les parts de chaque mesure dans $u_\rho^2$ sont d'environ 62 % pour la longueur, 22 % pour le diamètre et 16 % pour la masse (dessin 2).

   Le diamètre compte **double** à cause du carré. Pourtant, la **longueur** domine : on la mesure au pied à coulisse, dix fois moins finement que le diamètre au micromètre.

   **Sur les graphes.**

   - **Lecture.** Chaque graphe trace $\rho$ en fonction d'une seule mesure, les deux autres gardant leur valeur, à la **même échelle verticale**.
   - **Bandes.** La bande verticale est l'incertitude de l'instrument ; la courbe la transforme en bande horizontale (orange) sur $\rho$, de demi-hauteur $|\partial \rho / \partial x|\,u_x$.
   - **Valeurs.** Demi-hauteurs $\approx 0{,}0033$ (masse), $\approx 0{,}0039$ (diamètre) et $\approx 0{,}0065$ g/cm³ (longueur).
   - **Interprétation.** La bande de la longueur est la plus haute : c'est elle qu'il faut réduire.

   ![ρ en fonction de la masse (droite croissante), du diamètre (courbe en 1/D²) et de la longueur (courbe en 1/L), à la même échelle verticale ; les bandes orange, effets des incertitudes, valent ± ≈ 0,0033, ± ≈ 0,0039 et ± ≈ 0,0065 g/cm³](img/plusieurs-variables-graphe-ex3.svg)

4. **Améliorer le bon instrument.** C'est la longueur qu'il faut mesurer mieux, par exemple au micromètre ou sur une colonne de mesure. Avec $u_L = 0{,}02$ mm, sa contribution tombe à $7{,}858 \times 0{,}02 / 120 \approx 0{,}0013$ g/cm³ :

   $$u_\rho = \sqrt{0{,}0033^2 + 0{,}0039^2 + 0{,}0013^2} \approx 0{,}005 \text{ g/cm}^3$$

   L'incertitude baisse d'un tiers. À l'inverse, une balance dix fois plus précise n'aurait presque rien changé : sa part n'était que d'environ 16 %. **Le budget d'incertitude dit où investir** : c'est la démarche de tout plan de contrôle en métrologie.

::: demonstration

**Données.** $\rho = \dfrac{4m}{\pi D^2 L}$, avec $m = 1\,185{,}0 \pm 0{,}5$ g, $D = 4{,}000 \pm 0{,}001$ cm et $L = 12{,}00 \pm 0{,}01$ cm.

**On cherche.** $\rho$, la contribution de chaque mesure, l'incertitude composée et l'effet d'une meilleure mesure de $L$.

**Raisonnement.** Démonstration directe : $\rho$ est un produit de puissances, donc on raisonne en incertitudes relatives.

:::: calcul Les contributions
- [3] On écrit les exposants : 1 pour $m$, $-2$ pour $D$ et $-1$ pour $L$.

  $$\rho = \frac{4}{\pi}\,m^{1}\,D^{-2}\,L^{-1}$$

- [4] La dérivée d'une puissance donne chaque dérivée partielle :

  $$\frac{\partial \rho}{\partial m} = \frac{\rho}{m} \qquad \frac{\partial \rho}{\partial D} = -\frac{2\rho}{D} \qquad \frac{\partial \rho}{\partial L} = -\frac{\rho}{L}$$

- [1] On additionne les carrés des contributions :

  $$u_\rho = \rho\,\sqrt{\left(\frac{u_m}{m}\right)^2 + \left(\frac{2\,u_D}{D}\right)^2 + \left(\frac{u_L}{L}\right)^2}$$

::::

**Application numérique.** $V \approx 150{,}80$ cm³ et $\rho \approx 7{,}858$ g/cm³ :

- **Contributions.** 0,0033 pour $m$, 0,0039 pour $D$ et 0,0065 pour $L$, en g/cm³.
- **Pire des cas.** $0{,}0033 + 0{,}0039 + 0{,}0065 \approx 0{,}014$ g/cm³.
- **Incertitude type.** $u_\rho \approx 0{,}008$ g/cm³, dont $0{,}0065^2/u_\rho^2 \approx 62$ % pour la longueur.
- **Avec $u_L = 0{,}002$ cm.** La contribution de $L$ tombe à 0,0013, et $u_\rho$ à environ 0,005 g/cm³.

**Conclusion.** $\rho = 7{,}858 \pm 0{,}008$ g/cm³ (incertitude type). La longueur domine : c'est elle qu'il faut mieux mesurer.

:::

```python run
from math import pi, sqrt

MASS = 1185.0  # g
DIAMETER = 4.0  # cm
LENGTH = 12.0  # cm
U_MASS = 0.5  # g
U_DIAMETER = 0.001  # cm
U_LENGTH = 0.01  # cm
U_LENGTH_BETTER = 0.002  # cm

volume = pi * DIAMETER**2 * LENGTH / 4
density = MASS / volume

mass_part = density / MASS * U_MASS
diameter_part = 2 * density / DIAMETER * U_DIAMETER
length_part = density / LENGTH * U_LENGTH
contributions = [mass_part, diameter_part, length_part]

worst_case = sum(contributions)
standard_u = sqrt(sum(part**2 for part in contributions))
shares = [round(100 * part**2 / standard_u**2) for part in contributions]

better_length_part = density / LENGTH * U_LENGTH_BETTER
better_u = sqrt(mass_part**2 + diameter_part**2 + better_length_part**2)

print(f"V ≈ {volume:.2f} cm³ ; ρ ≈ {density:.3f} g/cm³".replace(".", ","))
for name, part in zip(("m", "D", "L"), contributions):
    print(f"contribution de {name} : {part:.4f} g/cm³".replace(".", ","))
text = f"pire des cas ≈ {worst_case:.3f} ; quadratique ≈ {standard_u:.3f}"
print(text.replace(".", ","))
print("parts (m, D, L) en % :", shares)
print(f"avec uL = 0,02 mm : uρ ≈ {better_u:.3f}".replace(".", ","))
```

## Exercice 7 — Tailler la poutre la plus résistante dans un tronc (exercice pivot : optimisation sous contrainte)

**Difficulté : 5/5**

Pour l'appentis de l'atelier, on taille une poutre de section rectangulaire $b \times h$ (largeur $b$, hauteur $h$, en mm) dans un tronc de diamètre $D = 300$ mm. Les coins du rectangle touchent l'écorce. La poutre travaille en flexion, et sa résistance est fixée par son module de flexion $W(b, h) = \dfrac{b\,h^2}{6}$.

![Section rectangulaire b × h découpée dans un tronc de diamètre 300 mm : la diagonale du rectangle est un diamètre, donc b² + h² = 300² ; la poutre travaille en flexion, h vertical](img/plusieurs-variables-tronc.svg)

1. Justifier la contrainte $b^2 + h^2 = 300^2$.
2. En exprimant $h^2$ en fonction de $b$, trouver la section qui rend $W$ maximal. Donner $b$, $h$, le rapport $h/b$ et $W$.
3. Vérifier qu'en ce point les gradients de $W$ et de $g(b, h) = b^2 + h^2$ sont colinéaires.
4. Le bois admet une contrainte de 10 MPa. Quel moment fléchissant la poutre supporte-t-elle ? Comparer avec une section carrée.

**Rappel.** Dans une poutre fléchie, la contrainte maximale vaut $\sigma_{\max} = \dfrac{\lvert M\rvert}{W}$, où $W$ est le module de flexion de la section. Pour un rectangle dont la hauteur $h$ est dans le plan de flexion, $W = \dfrac{b\,h^2}{6}$ (voir le cours [Contraintes normales en flexion : choisir un profilé](../../resistance-des-materiaux/fil-2-flexion/contraintes-flexion.md)).

**Solution**

1. **Pythagore.** La diagonale du rectangle joint deux coins opposés sur le cercle en passant par le centre : c'est un diamètre. Elle mesure 300 mm, et le triangle formé avec $b$ et $h$ est rectangle.

2. **Une seule variable.** $h^2 = 90\,000 - b^2$, donc $W(b) = \dfrac{b\,(90\,000 - b^2)}{6}$ pour $0 < b < 300$ :

   $$W'(b) = \frac{90\,000 - 3b^2}{6}$$

   $W'$ s'annule en $b = \sqrt{30\,000} \approx 173{,}2$ mm, positive avant, négative après : c'est un maximum. Alors $h = \sqrt{60\,000} \approx 244{,}9$ mm, $h/b = \sqrt{2} \approx 1{,}41$, et $W \approx 1{,}732 \times 10^6$ mm³.

3. **Gradients.** $\overrightarrow{\mathrm{grad}}\,W = \left(\dfrac{h^2}{6} \,; \dfrac{b\,h}{3}\right) = (10\,000 \,; 14\,142)$ et $\overrightarrow{\mathrm{grad}}\,g = (2b \,; 2h) = (346{,}4 \,; 489{,}9)$. Le déterminant $10\,000 \times 489{,}9 - 14\,142 \times 346{,}4$ vaut 0 aux arrondis près : ils sont colinéaires.

4. **Moment admissible.** $M = \sigma \times W = 10 \times 1{,}732 \times 10^6 \approx 17{,}3$ kN·m. Le carré de côté $300/\sqrt{2} \approx 212{,}1$ mm donne $W \approx 1{,}591 \times 10^6$ mm³, soit 15,9 kN·m : **la bonne section porte 8,9 % de plus**, dans le même tronc.

::: demonstration

**Données.** Un tronc de diamètre $D = 300$ mm, une section $b \times h$, $W(b, h) = \dfrac{b\,h^2}{6}$ et une contrainte admissible $\sigma_a = 10$ MPa.

**On cherche.** La section qui rend $W$ maximal, la position des gradients, puis le moment admissible comparé à celui d'un carré.

**Raisonnement.** Démonstration directe : la contrainte laisse une seule variable, et on étudie le signe de la dérivée.

:::: calcul La meilleure section
- [3] La diagonale du rectangle est un diamètre. Par Pythagore, $b^2 + h^2 = D^2$, donc $h^2 = D^2 - b^2$ :

  $$W(b) = \frac{D^2\,b - b^3}{6}$$

- [4] On dérive sur $]0 \,; D[$ :

  $$W'(b) = \frac{D^2 - 3b^2}{6}$$

- [4] $W'$ est positive tant que $b^2 < \dfrac{D^2}{3}$, puis négative : $W$ monte, puis descend.
- [1] Le maximum est atteint pour :

  $$b = \frac{D}{\sqrt{3}} \qquad h = \sqrt{D^2 - \frac{D^2}{3}} = b\sqrt{2} \qquad W = \frac{D^3}{9\sqrt{3}}$$

::::

**Les gradients.** On les écrit au point trouvé, avec $h = b\sqrt{2}$ et $g(b, h) = b^2 + h^2$ :

:::: calcul Deux gradients parallèles
- [3] Les dérivées partielles de $W$ sont $\dfrac{h^2}{6}$ et $\dfrac{b\,h}{3}$ :

  $$\overrightarrow{\mathrm{grad}}\,W = \frac{b^2}{3}\left(1 \,; \sqrt{2}\right)$$

- [4] Celles de $g$ sont $2b$ et $2h$ :

  $$\overrightarrow{\mathrm{grad}}\,g = 2b\left(1 \,; \sqrt{2}\right)$$

- [1] Les deux vecteurs suivent $\left(1 \,; \sqrt{2}\right)$ : ils sont colinéaires.

::::

**Le carré.** Avec $b = h = \dfrac{D}{\sqrt{2}}$, on trouve $W_c = \dfrac{D^3}{12\sqrt{2}}$.

**Application numérique.** On remplace $D$ par 300 mm :

- **Meilleure section.** $b \approx 173{,}2$ mm, $h \approx 244{,}9$ mm et $W \approx 1{,}732 \times 10^6$ mm³.
- **Moment admissible.** $\sigma_a W \approx 17{,}3$ kN·m.
- **Carré.** $W_c \approx 1{,}591 \times 10^6$ mm³, soit 15,9 kN·m, et $\dfrac{W}{W_c} \approx 1{,}089$.

**Conclusion.** La meilleure section mesure environ 173 mm sur 245 mm. Elle porte 17,3 kN·m, soit 8,9 % de plus que le carré.

:::

```python run
from math import sqrt

DIAMETER = 300  # mm
ALLOWED_STRESS = 10  # MPa
SAMPLES = 30000
NMM_PER_KNM = 1e6

def modulus(width):
    return width * (DIAMETER**2 - width**2) / 6

widths = [DIAMETER * i / SAMPLES for i in range(1, SAMPLES)]
best_width = max(widths, key=modulus)
best_height = sqrt(DIAMETER**2 - best_width**2)
square_side = DIAMETER / sqrt(2)
square_modulus = square_side**3 / 6
best_modulus = modulus(best_width)
gain = 100 * (best_modulus / square_modulus - 1)
best_moment = ALLOWED_STRESS * best_modulus / NMM_PER_KNM
square_moment = ALLOWED_STRESS * square_modulus / NMM_PER_KNM
print(f"b ≈ {best_width:.1f} mm ; h ≈ {best_height:.1f} mm".replace(".", ","))
print(f"h/b ≈ {best_height / best_width:.3f}".replace(".", ","))
print(f"W ≈ {best_modulus:.0f} mm³ ; carré : {square_modulus:.0f} mm³")
print(f"gain : {gain:.1f} %".replace(".", ","))
print(f"moment admissible : {best_moment:.2f} kN·m".replace(".", ","))
print(f"moment du carré : {square_moment:.2f} kN·m".replace(".", ","))
```

![Dans le plan (b ; h) en mm, le quart de cercle b² + h² = 300² des sections possibles et les lignes de niveau W = b h²/6 = 1,5, 1,732 et 2 millions de mm³ ; la ligne 1,732 million touche le cercle en (173,2 ; 244,9) ; le carré (212,1 ; 212,1) donne 1,591 million](img/plusieurs-variables-tronc-graphe.svg)

**Sur le graphe.**

- **Arc bleu.** Toutes les sections qu'on peut tirer du tronc.
- **Courbe orange.** La ligne de niveau $W = 1{,}732 \times 10^6$ mm³ ; elle touche l'arc en un seul point, $(173{,}2 \,; 244{,}9)$.
- **Tirets gris.** $W = 2 \times 10^6$ ne rencontre pas l'arc : impossible ; $W = 1{,}5 \times 10^6$ le coupe deux fois : pas optimal.
- **Interprétation.** Au point de contact, les gradients de $W$ et de $b^2 + h^2$ sont parallèles : c'est la règle de l'optimum sous contrainte.

**Décision : on taille la poutre à 173 × 245 mm et on la pose sur chant. Elle supporte 17,3 kN·m, contre 15,9 kN·m pour une section carrée.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Manon affirme : « Le gradient suit la ligne de niveau. » Vrai ou faux ? Dites pourquoi.
2. Écrivez l'incertitude type de $f(x, y)$ quand les deux mesures sont indépendantes.
3. On prend $\boldsymbol{f(x, y) = x\,y^2}$ au point $(3 \,; 2)$.
   - **Question a.** Combien valent les deux dérivées partielles ?
   - **Question b.** Estimez la variation de $\boldsymbol{f}$ pour $\boldsymbol{\mathrm{d}x = 0{,}1}$ et $\boldsymbol{\mathrm{d}y = 0{,}05}$.
4. Calculez $\boldsymbol{\displaystyle\int_0^1 \left( \int_0^2 x\,y\,\mathrm{d}x \right) \mathrm{d}y}$.
5. Cette question vient du cours sur le calcul intégral. L'intégrale de $\dfrac{1}{t^2}$ de 1 à l'infini a-t-elle une valeur finie ? Laquelle ?

**Solution**

1. **Faux.** Il est perpendiculaire à la ligne de niveau. Le long de cette ligne, $f$ ne change pas ; le gradient montre où $f$ monte le plus vite. À revoir : [Le gradient](#le-gradient-la-montee-la-plus-raide).
2. **$\boldsymbol{u_f = \sqrt{\left(\frac{\partial f}{\partial x}\,u_x\right)^2 + \left(\frac{\partial f}{\partial y}\,u_y\right)^2}}$.** À revoir : [Propager des incertitudes](#propager-des-incertitudes).
3. **On gèle une variable à la fois.** À revoir : [Dérivées partielles](#derivees-partielles) et [Différentielle totale](#differentielle-totale).
   - **Réponse a.** $\boldsymbol{y^2 = 4}$ selon $\boldsymbol{x}$, et $\boldsymbol{2xy = 12}$ selon $\boldsymbol{y}$.
   - **Réponse b.** $\boldsymbol{4 \times 0{,}1 + 12 \times 0{,}05 = 1}$.
4. **1.** L'intégrale intérieure vaut $2y$, puis $\boldsymbol{\int_0^1 2y\,\mathrm{d}y = 1}$. À revoir : [Intégrale double sur un rectangle](#integrale-double-sur-un-rectangle).
5. **Oui, elle vaut 1.** L'exposant 2 est supérieur à 1. À revoir : [calcul intégral](calcul-integral.md).

## L'essentiel

- Dérivée partielle : dériver selon une variable, les autres **gelées**.
  - $\boldsymbol{\dfrac{\partial f}{\partial x}}$, $\boldsymbol{\dfrac{\partial f}{\partial y}}$
- Le gradient pointe vers la montée la plus raide, perpendiculaire aux lignes de niveau.
  - $\boldsymbol{\overrightarrow{\mathrm{grad}}\,f = \left(\dfrac{\partial f}{\partial x} \,; \dfrac{\partial f}{\partial y}\right)}$
- Petites variations : les contributions s'additionnent.
  - $\boldsymbol{\mathrm{d}f = \dfrac{\partial f}{\partial x}\,\mathrm{d}x + \dfrac{\partial f}{\partial y}\,\mathrm{d}y}$
- Incertitude type : on additionne les **carrés** des contributions.
  - $\boldsymbol{u_f = \sqrt{\left(\dfrac{\partial f}{\partial x}\,u_x\right)^2 + \left(\dfrac{\partial f}{\partial y}\,u_y\right)^2}}$
- Intégrales doubles d'une section :
  - $\boldsymbol{y_G = \dfrac{1}{A}\displaystyle\iint y\,\mathrm{d}A}$
  - $\boldsymbol{I = \displaystyle\iint y^2\,\mathrm{d}A}$, et $\boldsymbol{I = \dfrac{b\,h^3}{12}}$ pour un rectangle.
- Image mentale : la carte avec ses lignes de niveau, et le banc d'essai où l'on tourne un seul bouton à la fois.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Effet d'une seule variable | dérivée partielle, les autres gelées | Exercices 1 et 2 |
| Estimer une petite variation | différentielle totale | Exercices 1 et 2 |
| Direction de plus forte montée | gradient ; dérivée dans la direction $\vec{u}$ : $\overrightarrow{\mathrm{grad}}\,f \cdot \vec{u}$ | Exercice 4 |
| Propager des incertitudes | somme quadratique des contributions | Exercice 6 |
| Savoir quelle mesure améliorer | parts de chaque contribution au carré | Exercice 6 |
| Centre de gravité d'une section | $\frac{1}{A}\iint y\,\mathrm{d}A$, par bandes | Exercice 3 |
| Masse et centre de gravité d'une plaque non homogène | $M = \iint \rho\,\mathrm{d}A$, $x_G = \frac{1}{M}\iint x\,\rho\,\mathrm{d}A$ | Exercice 5 |
| Optimiser sous une contrainte | réduire à une variable ; gradients colinéaires à l'optimum | Exercice 7 |
| Raideur d'une poutre | $I = \iint y^2\,\mathrm{d}A$ | Exemple travaillé |

# Ressources et liens

## Sources du cours

- [Arnaud Bodin, *Calcul différentiel*, Exo7](https://exo7.emath.fr/cours/ch_calculdiff.pdf) : dérivées partielles, différentielle, dérivée dans une direction.
- [Arnaud Bodin, *Gradient – Théorème des accroissements finis*, Exo7](https://exo7.emath.fr/cours/ch_gradient.pdf) : gradient et lignes de niveau, calcul d'incertitudes au pire des cas.
- [Bureau international des poids et mesures, *Guide pour l'expression de l'incertitude de mesure*, JCGM 100:2008](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_F.pdf) : incertitude type composée.
- [*Intégrales dépendant d'un paramètre*, Exo7](https://exo7.emath.fr/cours/ch_intpar.pdf) : théorème de Fubini.
- [Michel Rumin, *Cours d'intégration*, Université Paris-Saclay](https://www.imo.universite-paris-saclay.fr/~rumin/enseignement/1_integration_S2PeiP.pdf) : intégrales doubles, centre de gravité.

## Vidéos et liens

- [YouTube — dérivées partielles, cours et exemples](https://www.youtube.com/results?search_query=d%C3%A9riv%C3%A9es+partielles+cours)
- [YouTube — propagation des incertitudes, méthode quadratique](https://www.youtube.com/results?search_query=propagation+des+incertitudes+m%C3%A9thode+quadratique)
- [YouTube — intégrales doubles, calcul de moment quadratique](https://www.youtube.com/results?search_query=moment+quadratique+int%C3%A9grale+double)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
