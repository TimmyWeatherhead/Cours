---
id: Timmy-MAT-ALG-DICH-001
titre: Dichotomie : la boucle qui coupe en deux
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, dichotomie, théorème des valeurs intermédiaires, résolution approchée, algorithme, Python]
metiers: [Automatisme, Réglage machine, Méthodes]
ordre: 3
resume: Certaines équations ne se résolvent pas avec une formule. La dichotomie coupe l'intervalle de recherche en deux, garde la moitié qui contient la solution, puis recommence. On sait d'avance combien de tours il faut pour la précision voulue. À l'atelier, elle sert à graduer la jauge d'une cuve ou à trouver un réglage.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [algorithmique et boucles](algorithmique-boucles.md) · [suites et limites](../fil-1-linearite/suites-limites.md) (fil 1, continuité) · **Sert à** : [moindres carrés](moindres-carres.md) (BUT), calculs itératifs des logiciels de conception et de fabrication

> **Programme officiel** · Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · continuité, théorème des valeurs intermédiaires, algorithme de dichotomie, fonction logarithme népérien

**À la fin de ce cours, vous saurez :**

- prouver qu'une équation a une solution, et une seule (exercices 4 à 7) ;
- faire des tours de dichotomie à la main (exercice 1) ;
- prévoir le nombre de tours pour une précision donnée (exercices 2 à 7) ;
- programmer la recherche et lire son résultat (exercices 4 à 7) ;
- trouver le maximum d'une fonction avec le signe de sa dérivée (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## La boucle à petits pas coûte cher

<!-- zone-niveau boucle-pas-fixe : Seconde → Terminale -->
::: niveau Seconde
Au cours sur les [boucles](algorithmique-boucles.md), on cherchait l'arête d'un cube de 20 dm³, c'est-à-dire le nombre $x$ tel que $x^3 = 20$. Une boucle non bornée (`while`) partait de $x = 1$ et ajoutait 0,01 tant que $x^3 < 20$ : c'est un **balayage**.

- **Coût.** Elle s'arrête à $x = 2{,}72$ après 172 tours, car $2{,}71^3 = 19{,}902511 < 20$ et $2{,}72^3 = 20{,}123648$. Avec un pas de 0,0001, il en faudrait 17 145, environ 100 fois plus.
- **Défaut.** Le balayage avance **à l'aveugle** : il ne profite pas de ce qu'il a appris à chaque essai.
:::

::: niveau Première
Au cours sur les [boucles](algorithmique-boucles.md), on cherchait l'arête d'un cube de 20 dm³, la solution de $x^3 = 20$. Les valeurs essayées forment la suite arithmétique de premier terme 1 et de raison 0,01 : $x_n = 1 + 0{,}01n$. La boucle `while` est un **algorithme de seuil** : elle cherche le premier $n$ tel que $x_n^3 \geq 20$.

- **Coût.** Ce seuil est $n = 172$, car $x_{171}^3 = 2{,}71^3 = 19{,}902511 < 20$ et $x_{172}^3 = 2{,}72^3 = 20{,}123648$. Avec une raison de 0,0001, il faudrait 17 145 tours, environ 100 fois plus.
- **Défaut.** La boucle à pas fixe avance **à l'aveugle** : elle ne profite pas de ce qu'elle a appris à chaque essai.
:::

::: niveau Terminale
Au cours sur les [boucles](algorithmique-boucles.md), on cherchait l'arête d'un cube de 20 dm³, la solution de $x^3 = 20$. On partait de 1 et on avançait de 0,01 en 0,01 :

- **Coût.** Il a fallu 172 tours ; pour une précision de 0,0001, il en faudrait environ 100 fois plus.
- **Défaut.** La boucle à pas fixe avance **à l'aveugle** : elle ne profite pas de ce qu'elle a appris à chaque essai.
:::

::: facile
On cherche une solution à petits pas.
Il faut beaucoup de tours de boucle.
La boucle avance sans utiliser ce qu'elle apprend.
:::

## Couper en deux, garder la bonne moitié

<!-- zone-niveau couper-en-deux : Seconde → Terminale -->
::: niveau Seconde
La dichotomie fait comme quand on cherche un mot dans un dictionnaire. On ouvre **au milieu**, on regarde si le mot est avant ou après, et on laisse de côté la moitié inutile. Puis on recommence sur la moitié qui reste.

Exemple avec $f(x) = x^3 - 20$. On a $f(2) = -12$, négatif, et $f(3) = 7$, positif : la solution de $f(x) = 0$ est dans l'intervalle $[2 ; 3]$. Au milieu, $f(2{,}5) = 15{,}625 - 20 = -4{,}375$ est négatif, comme $f(2)$ : la solution est dans $[2{,}5 ; 3]$.

On garde cette moitié et on recommence. À chaque tour, l'intervalle est **deux fois plus court** : sa longueur passe de 1 à 0,5, puis 0,25, 0,125…
:::

::: niveau Première
La dichotomie fait comme quand on cherche un mot dans un dictionnaire. On ouvre **au milieu**, on regarde si le mot est avant ou après, et on laisse de côté la moitié inutile. Puis on recommence sur la moitié qui reste.

Pour une équation $f(x) = 0$, on part d'un intervalle $[a ; b]$ où l'on sait que la solution se trouve. On calcule $f$ au milieu $m$. Selon le **signe** de $f(m)$, la solution est dans $[a ; m]$ ou dans $[m ; b]$ : on garde cette moitié.

Les longueurs successives forment une **suite géométrique** de premier terme 1 (sur $[2 ; 3]$) et de raison 0,5 : la longueur après $n$ tours vaut

$$\ell_n = 0{,}5^n$$

Après 5 tours, $\ell_5 = 0{,}5^5 = 0{,}03125$. Le seuil pour une précision de 0,01 est $n = 7$ : $\ell_6 = 0{,}015625$ est encore trop grand, et $\ell_7 = 0{,}0078125$ convient.
:::

::: niveau Terminale
La dichotomie fait comme quand on cherche un mot dans un dictionnaire. On ouvre **au milieu**, on regarde si le mot est avant ou après, et on laisse de côté la moitié inutile. Puis on recommence sur la moitié qui reste.

Pour une équation $f(x) = 0$, on part d'un intervalle $[a ; b]$ où l'on sait que la solution se trouve. On calcule $f$ au milieu $m$. Selon le **signe** de $f(m)$, la solution est dans $[a ; m]$ ou dans $[m ; b]$ : on garde cette moitié. À chaque tour, l'intervalle est **deux fois plus court**.
:::

![Cinq tours de dichotomie sur [2 ; 3] pour x³ − 20 = 0 : l'intervalle garde la solution ≈ 2,714 et sa largeur passe de 1 à 0,5 ; 0,25 ; 0,125 ; 0,0625 ; 0,03125](img/dicho-intervalles.svg)

::: facile
On cherche un mot dans un dictionnaire.
On ouvre au milieu.
On garde la bonne moitié.
On recommence avec cette moitié.
Cette méthode s'appelle la **dichotomie**.
:::

## Pourquoi la solution ne peut pas s'échapper

<!-- zone-niveau solution-encadree : Seconde → Terminale -->
::: niveau Seconde
Sur la courbe de $f(x) = x^3 - 20$, le point $(2 ; -12)$ est sous l'axe des abscisses et le point $(3 ; 7)$ au-dessus. Cette courbe se trace **sans lever le crayon** : pour passer de l'un à l'autre, elle coupe forcément l'axe entre 2 et 3. Là, $f(x) = 0$.

Une courbe qui « saute », par exemple de $-2$ à $+1$, peut changer de signe sans couper l'axe. En Terminale, ce résultat s'appellera le **théorème des valeurs intermédiaires**. Il garantit qu'il y a toujours une solution dans la moitié que l'on garde.
:::

::: niveau Première
On suppose $f(a)$ négatif et $f(b)$ positif. Si la courbe de $f$ se trace **sans lever le crayon**, elle traverse forcément l'axe des abscisses entre $a$ et $b$. En Terminale, on dira que $f$ est **continue** : c'est le **théorème des valeurs intermédiaires**. Il garantit une solution dans la moitié que l'on garde.

La dérivée dit en plus s'il n'y en a qu'une. Pour $f(x) = x^3 - 20$, $f'(x) = 3x^2 > 0$ sur $[2 ; 3]$ : $f$ est strictement croissante, elle ne coupe l'axe qu'une fois. Comme $f(2) = -12$ et $f(3) = 7$, la solution unique est entre 2 et 3.
:::

::: niveau Terminale
On suppose $f(a)$ négatif et $f(b)$ positif. Si la courbe de $f$ se trace **sans lever le crayon** (la fonction est continue), elle traverse forcément l'axe horizontal entre $a$ et $b$. C'est le **théorème des valeurs intermédiaires**. Il garantit qu'il y a une solution dans l'intervalle, et donc dans la moitié que l'on garde.
:::

```mermaid
flowchart TB
    I["[a ; b] avec<br/>f(a) et f(b)<br/>de signes opposés"] --> M["Milieu<br/>m = (a + b) / 2"]
    M --> S{"f(a) × f(m)<br/>≤ 0 ?"}
    S -->|"oui"| L["garder [a ; m]<br/>b = m"]
    S -->|"non"| R["garder [m ; b]<br/>a = m"]
    L --> W{"b − a<br/>assez petit ?"}
    R --> W
    W -->|"non"| M
    W -->|"oui"| F["Fin :<br/>solution encadrée"]
```

> **À retenir** : la dichotomie remplace « résoudre $f(x) = 0$ » par une boucle de **tests de signe**. Chaque tour divise l'incertitude par deux : 10 tours la divisent par environ 1000, 20 tours par environ un million.

::: facile
La courbe est en dessous de l'axe à gauche.
Elle est au-dessus de l'axe à droite.
On la trace sans lever le crayon.
Donc elle coupe l'axe entre les 2.
La solution reste dans l'intervalle.
:::

# Les formules

## Le théorème des valeurs intermédiaires

Si $f$ est **continue** sur $[a ; b]$ et si $f(a)$ et $f(b)$ sont de signes opposés, c'est-à-dire

$$f(a) \times f(b) < 0$$

alors l'équation $f(x) = 0$ a **au moins une** solution dans $[a ; b]$. Si de plus $f$ est **strictement monotone** sur $[a ; b]$, cette solution est **unique**.

- **Continue** : pour tout $c$ de l'intervalle, $f(x)$ tend vers $f(c)$ quand $x$ tend vers $c$. Toute fonction dérivable sur un intervalle y est continue.
- **Strictement monotone** : strictement croissante sur tout l'intervalle, ou strictement décroissante sur tout l'intervalle.
- **Signes opposés** : le produit est négatif seulement quand un nombre est positif et l'autre négatif.

Par exemple, $f(x) = x^3 - 20$ est continue et strictement croissante sur $[2 ; 3]$, avec $f(2) = -12$ et $f(3) = 7$. L'équation $x^3 = 20$ a donc une seule solution entre 2 et 3.

Pour une équation $f(x) = k$, on applique le théorème à la fonction $x \mapsto f(x) - k$.

**Ce que cela représente.**

- **Données.** Panneau 1 : une courbe continue avec $f(a) < 0$ et $f(b) > 0$. Panneau 2 : une fonction qui fait un **saut** de $-2$ à $+1$.
- **Méthode.** On vérifie les deux hypothèses : signes opposés, $f(a) \times f(b) < 0$, et continuité.
- **Résultat.** Panneau 1 : il existe $c \in [a \,;\, b]$ tel que $f(c) = 0$. Panneau 2 : $f(x) \neq 0$ pour tout $x$, malgré le changement de signe.
- **Interprétation.** Sans continuité, le théorème ne s'applique pas : la dichotomie encadrerait le saut au lieu d'une solution.

![1. Une courbe continue avec f(a) < 0 et f(b) > 0 coupe l'axe entre a et b. 2. Une fonction avec un saut passe de −2 à +1 sans couper l'axe : pas de solution](img/dicho-tvi.svg)

::: demonstration Le théorème des valeurs intermédiaires, par dichotomie

**Données.** Une fonction $f$ continue sur $[a \,;\, b]$, avec $f(a) < 0$ et $f(b) > 0$. Si les signes sont dans l'autre sens, on raisonne sur $-f$.

**On cherche.** Un nombre $c$ de $[a \,;\, b]$ tel que $f(c) = 0$, puis son unicité quand $f$ est strictement monotone.

**Raisonnement.** Démonstration directe : on construit des intervalles de plus en plus petits qui gardent le changement de signe, puis on montre que leurs bornes se rejoignent en une solution.

**Outil (BAC+1).** Deux suites sont **adjacentes** si l'une est croissante, l'autre décroissante, et si leur écart tend vers 0. On admet que deux suites adjacentes convergent vers une même limite.

**Étape 1, construire les intervalles.** On pose $a_0 = a$ et $b_0 = b$. À chaque tour, on prend le milieu de l'intervalle $[a_n \,;\, b_n]$ :

$$m_n = \frac{a_n + b_n}{2}$$

Si $f(m_n) \geq 0$, on garde la moitié gauche $[a_n \,;\, m_n]$. Sinon, on garde la moitié droite $[m_n \,;\, b_n]$. Dans les deux cas, on a toujours $f(a_n) \leq 0$ et $f(b_n) \geq 0$.

**Étape 2, les bornes se rejoignent.** La suite $(a_n)$ ne recule jamais : elle est croissante. La suite $(b_n)$ est décroissante. L'écart $b_n - a_n$ est divisé par 2 à chaque tour, donc il tend vers 0. Les deux suites sont adjacentes : elles ont une même limite $c$, située dans $[a \,;\, b]$.

**Étape 3, la limite est une solution.**

:::: calcul La valeur de f en c
- [3] La fonction $f$ est continue et $(a_n)$ tend vers $c$, donc $f(a_n)$ tend vers $f(c)$. Tous les $f(a_n)$ sont négatifs ou nuls, donc leur limite l'est aussi :

  $$f(c) \leq 0$$

- [4] De même, $(b_n)$ tend vers $c$, donc $f(b_n)$ tend vers $f(c)$. Tous les $f(b_n)$ sont positifs ou nuls :

  $$f(c) \geq 0$$

- [1] Un nombre à la fois négatif ou nul et positif ou nul est nul :

  $$f(c) = 0$$

::::

**Étape 4, l'unicité.** Si $f$ est strictement monotone, deux nombres différents ont deux images différentes. Deux solutions différentes ne peuvent donc pas avoir toutes les deux l'image 0.

**Conclusion.** L'équation $f(x) = 0$ a au moins une solution dans $[a \,;\, b]$, et une seule si $f$ est strictement monotone. La démonstration est l'algorithme du cours lui-même : il réussit donc toujours quand les deux hypothèses sont vérifiées.

**Source.** [Daniel Perrin, *Deux démonstrations par dichotomie*, université Paris-Saclay, partie 2, « Le théorème des valeurs intermédiaires »](https://imo.universite-paris-saclay.fr/~daniel.perrin/CAPES/analyse/fonctions/Dichotomies.pdf)

:::

## La largeur de l'intervalle après n tours

Au départ, l'intervalle a la largeur $b - a$. Chaque tour la divise par 2. Après $n$ tours :

$$\text{largeur} = \frac{b - a}{2^n}$$

Pour atteindre une précision $\varepsilon$, il faut donc $2^n \ge (b - a)/\varepsilon$, soit

$$n \ge \log_2\left(\frac{b - a}{\varepsilon}\right)$$

- $b - a$ : la largeur de l'intervalle de départ ;
- $\varepsilon$ (« epsilon ») : la précision voulue, dans la même unité que $b - a$ ;
- $n$ : le nombre de tours, un entier que l'on arrondit **au-dessus** ;
- $\log_2 x = \ln x / \ln 2$ : le logarithme de base 2, à taper ainsi sur la calculatrice.

Par exemple, pour passer d'une largeur de 1 à une précision de 0,01, $\ln 100 / \ln 2 \approx 6{,}64$ : il faut 7 tours.

**Ce que cela représente.**

- **Données.** Le dessin des intervalles, de largeur 1 au départ.
- **Méthode.** Chaque barre est deux fois plus courte que celle du dessus : après $n$ tours, la largeur vaut $\ell_n = 1/2^n$.
- **Résultat.** Après 5 tours :

  $$\frac{1}{2^5} = \frac{1}{32} \approx 0{,}031$$

- **Interprétation.** Comme $2^{10} = 1024$, dix tours divisent la largeur par environ 1000.

::: demonstration La largeur après n tours et le nombre de tours

**Données.** Un intervalle de départ $[a \,;\, b]$, coupé en deux à chaque tour, et une précision $\varepsilon > 0$. On note $\ell_n$ la largeur après $n$ tours.

**On cherche.** L'expression de $\ell_n$, puis les entiers $n$ tels que $\ell_n \leq \varepsilon$.

**Raisonnement.** Démonstration par récurrence pour la largeur, puis résolution d'une inéquation avec le logarithme.

**Étape 1, initialisation.** Avant le premier tour, la largeur est celle de l'intervalle de départ. Comme $2^0 = 1$ :

$$\ell_0 = b - a = \frac{b - a}{2^0}$$

**Étape 2, hérédité.** On suppose la formule vraie après $n$ tours. Le tour suivant divise la largeur par 2 :

$$\ell_{n+1} = \frac{\ell_n}{2} = \frac{b - a}{2^n \times 2} = \frac{b - a}{2^{n+1}}$$

La formule est donc vraie après $n + 1$ tours. Par récurrence, elle est vraie pour tout entier $n$.

**Étape 3, la précision.**

:::: calcul De la largeur au nombre de tours
- [3] On veut une largeur au plus égale à $\varepsilon$ :

  $$\frac{b - a}{2^n} \leq \varepsilon$$

- [4] On multiplie les deux membres par $2^n$, qui est positif, puis on les divise par $\varepsilon$, positif aussi :

  $$2^n \geq \frac{b - a}{\varepsilon}$$

- [3] La fonction $\ln$ est strictement croissante, donc elle garde l'ordre, et $\ln(2^n) = n \ln 2$ :

  $$n \ln 2 \geq \ln\left(\frac{b - a}{\varepsilon}\right)$$

- [4] On divise par $\ln 2$, qui est positif car $2 > 1$. Par définition, $\log_2 x = \ln x / \ln 2$.
- [1] Le nombre de tours :

  $$n \geq \log_2\left(\frac{b - a}{\varepsilon}\right)$$

::::

**Conclusion.** Après $n$ tours, la largeur vaut $(b - a)/2^n$. On prend le premier entier $n$ au moins égal à $\log_2((b - a)/\varepsilon)$. Les grandeurs $b - a$ et $\varepsilon$ sont dans la même unité : leur quotient n'a pas d'unité, comme un nombre de tours.

**Source.** [Daniel Perrin, *Deux démonstrations par dichotomie*, université Paris-Saclay, partie 1, pour la largeur](https://imo.universite-paris-saclay.fr/~daniel.perrin/CAPES/analyse/fonctions/Dichotomies.pdf)

:::

| Tours $n$ | Largeur restante (départ : 1) |
|---|---|
| 0 | 1 |
| 3 | $\frac{1}{8} = 0{,}125$ |
| 7 | $\frac{1}{128} \approx 0{,}0078$ |
| 10 | $\frac{1}{1024} \approx 0{,}001$ |
| 20 | $\frac{1}{1\,048\,576} \approx 10^{-6}$ |

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $[a ; b]$ | intervalle de recherche | hauteur entre 0,5 et 1 m |
| $m = \frac{a + b}{2}$ | milieu, valeur essayée | hauteur testée |
| $f(a) \times f(b) < 0$ | test de signes opposés | volume trop petit d'un côté, trop grand de l'autre |
| $\varepsilon$ | précision visée | 1 mm sur une jauge |
| $n$ | nombre de tours | 9 tours pour 1 mm sur 0,5 m |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    B["Boucles :<br/>pas fixe"] --> D["Dichotomie :<br/>couper en deux"]
    C["Continuité<br/>(fil 1)"] --> D
    D --> M["Moindres carrés :<br/>ajuster"]
    D --> L["Logiciels :<br/>calculs itératifs"]
```

La [boucle](algorithmique-boucles.md) à pas fixe essayait des valeurs une à une. La dichotomie garde la même boucle `while`, mais choisit chaque essai **au milieu** de ce qui reste possible. Le fil 1 fournit le fondement : la continuité, vue avec les [suites et limites](../fil-1-linearite/suites-limites.md), garantit qu'une courbe sans saut ne peut pas changer de signe sans s'annuler.

Un calcul **itératif** répète la même opération pour s'approcher du résultat. La dichotomie en est un exemple simple et sûr. D'autres méthodes, comme la sécante ou la méthode de Newton, vont souvent plus vite, mais elles peuvent échouer si le point de départ est mal choisi.

Quand il n'y a même plus d'équation exacte, mais des mesures bruitées, les [moindres carrés](moindres-carres.md) prennent le relais : on ne résout plus, on ajuste.

# Exemple travaillé

**L'arête d'un cube de 20 dm³.** On cherche $x$ tel que $x^3 = 20$, à 0,01 près. On connaît la réponse ($\sqrt[3]{20} \approx 2{,}7144$), ce qui permet de contrôler la méthode.

**Étape 1, poser la fonction et l'intervalle.** On pose $f(x) = x^3 - 20$, continue. On cherche deux valeurs de signes opposés :

$$f(2) = 8 - 20 = -12 \qquad f(3) = 27 - 20 = 7$$

D'après le théorème des valeurs intermédiaires, il y a une solution dans $[2 ; 3]$.

**Étape 2, prévoir le nombre de tours.**

$$n \ge \log_2\left(\frac{3 - 2}{0{,}01}\right) = \log_2 100 \approx 6{,}64$$

Il faut donc **7 tours**.

**Étape 3, dérouler les tours.** À chaque tour, on calcule le milieu $m$, puis le signe de $f(m)$. Le milieu remplace la borne où $f$ a le même signe que $f(m)$ :

| Tour | $a$ | $b$ | $m$ | $f(m)$ | On garde |
|---|---|---|---|---|---|
| 1 | 2 | 3 | 2,5 | −4,375 | $[2{,}5 ; 3]$ |
| 2 | 2,5 | 3 | 2,75 | +0,797 | $[2{,}5 ; 2{,}75]$ |
| 3 | 2,5 | 2,75 | 2,625 | −1,912 | $[2{,}625 ; 2{,}75]$ |
| 4 | 2,625 | 2,75 | 2,6875 | −0,589 | $[2{,}6875 ; 2{,}75]$ |
| 5 | 2,6875 | 2,75 | 2,71875 | +0,096 | $[2{,}6875 ; 2{,}71875]$ |
| 6 | 2,6875 | 2,71875 | 2,703125 | −0,249 | $[2{,}703125 ; 2{,}71875]$ |
| 7 | 2,703125 | 2,71875 | 2,7109375 | −0,077 | $[2{,}7109375 ; 2{,}71875]$ |

Les valeurs de $f(m)$ sont arrondies au millième (sauf $-4{,}375$, exacte).

Après 7 tours, la largeur vaut $1/128 \approx 0{,}0078 < 0{,}01$ : la solution est entre 2,7109375 et 2,71875. On retient le milieu, $x \approx 2{,}715$ à 0,01 près. L'arête mesure environ 2,715 dm.

**Étape 4, vérifier.** $\sqrt[3]{20} \approx 2{,}7144$ est bien dans l'intervalle final ✓. Et $2{,}715^3 \approx 20{,}01$, proche de 20.

```python run
def f(x):
    return x**3 - 20


a, b = 2.0, 3.0
rounds = 0
while b - a > 0.01:
    m = (a + b) / 2
    if f(a) * f(m) <= 0:   # signes opposés : solution dans [a ; m]
        b = m
    else:                  # sinon elle est dans [m ; b]
        a = m
    rounds = rounds + 1
print(f"{rounds} tours : {a} ≤ x ≤ {b}".replace(".", ","))
```

![La courbe f(x) = x³ − 20 sur [2 ; 3] et les milieux essayés : 2,5 (f négatif), 2,75 (positif), 2,625, 2,6875 (négatifs), 2,71875 (positif) ; le cinquième est presque sur la solution ≈ 2,714, où la courbe coupe l'axe](img/dicho-graphe-ex.svg)

**Sur le graphe.**

- **Courbe.** Celle de $f(x) = x^3 - 20$, qui coupe l'axe en $x \approx 2{,}714$.
- **Points numérotés.** Les milieux essayés, dans l'ordre. Un essai n'est pas toujours plus proche que le précédent : le point 3 est plus loin de la solution que le point 2. C'est la **largeur** qui diminue à chaque tour.
- **Bornes.** Si $f(m) < 0$, la borne $a$ remonte ; si $f(m) > 0$, la borne $b$ descend.
- **Interprétation.** Au 5e tour, on ne distingue presque plus le point de la solution à l'œil.

**Étape 5, comparer.** La boucle à pas fixe de 0,01, partie de 2, aurait fait 72 tours pour arriver à 2,72. La dichotomie en a fait 7.

# Pièges classiques

> **Piège classique** : oublier la continuité.
>
> - **Copie fautive.** « $f(x) = 1/x$, $f(-1) = -1$ et $f(2) = 0{,}5$, donc $f(x) = 0$ a une solution dans $[-1 ; 2]$. »
> - **Diagnostic.** La courbe saute en 0. La dichotomie se resserre autour de 0 et annonce une fausse solution.
> - **Correction.** On vérifie avant que $f$ est continue sur l'intervalle, et à la fin que $f$ est proche de 0.

> **Piège n°2** : croire que la solution est unique.
>
> - **Copie fautive.** « $f(x) = x^3 - x$ est continue et change de signe sur $[-2 ; 2]$, donc $f(x) = 0$ a une seule solution. »
> - **Diagnostic.** Le théorème dit **au moins** une. Il y en a trois : $-1$, 0 et 1.
> - **Correction.** On étudie les variations de $f$, puis on cherche sur chaque intervalle où $f$ est strictement monotone.

> **Piège n°3** : attendre que $f(m)$ soit exactement nul.
>
> - **Copie fautive.** « `while f(m) != 0:` »
> - **Diagnostic.** En machine, les calculs sont arrondis. Souvent, $f(m)$ ne vaut jamais 0 exactement, et la boucle ne s'arrête pas.
> - **Correction.** On teste le signe de `f(a) * f(m)`, et on s'arrête sur la **largeur** : `while b - a > 0.01`.

> **Piège n°4** : lancer sans vérifier le changement de signe.
>
> - **Copie fautive.** « Je cherche la solution positive de $x^2 - 2 = 0$ sur $[2 \,;\, 3]$. Le programme donne 3. »
> - **Diagnostic.** $f(2) = 2$ et $f(3) = 7$ ont le même signe. Le programme tourne quand même et se resserre vers 3, où $f$ vaut 7.
> - **Correction.** On teste d'abord `f(a) * f(b) < 0`. Ici, l'intervalle $[1 \,;\, 2]$ convient.

> **Piège n°5** : confondre la précision sur $x$ et la précision sur $f(x)$.
>
> - **Copie fautive.** « La largeur est de 0,001, donc $f(x)$ vaut 0 à 0,001 près. »
> - **Diagnostic.** La largeur porte sur $x$. Pour $f(x) = x^3 - 20$, la pente près de la solution vaut environ 22 : un écart de 0,001 sur $x$ donne 0,022 sur $f(x)$.
> - **Correction.** On choisit $\varepsilon$ d'après la grandeur cherchée, comme une longueur ou une durée.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Trois tours à la main

**Difficulté : 1/5**

**Énoncé.** On cherche une valeur approchée de $\sqrt{2}$, solution positive de $x^2 - 2 = 0$. On pose $f(x) = x^2 - 2$ sur $[1 ; 2]$.

1. Vérifier que $f(1)$ et $f(2)$ sont de signes contraires.
2. Faire trois tours de dichotomie à la main.
3. Quelle est la largeur de l'intervalle obtenu ?

**Solution**

1. **Signes.** $f(1) = -1 < 0$ et $f(2) = 2 > 0$.
2. **Les tours.**
   - **Tour 1.** $m = 1{,}5$ et $f(1{,}5) = 0{,}25 > 0$ : on garde $[1 ; 1{,}5]$.
   - **Tour 2.** $m = 1{,}25$ et $f(1{,}25) = -0{,}4375 < 0$ : on garde $[1{,}25 ; 1{,}5]$.
   - **Tour 3.** $m = 1{,}375$ et $f(1{,}375) \approx -0{,}109 < 0$ : on garde $[1{,}375 ; 1{,}5]$.
3. **Largeur.** $1 / 2^3 = 0{,}125$ : on sait que $1{,}375 \leq \sqrt{2} \leq 1{,}5$.

::: demonstration

**Données.** $f(x) = x^2 - c$ avec $c = 2$, continue et strictement croissante sur $[1 \,;\, 2]$.

**On cherche.** Un encadrement de la solution de $f(x) = 0$ après trois tours.

**Raisonnement.** Démonstration directe : à chaque tour, on garde la moitié aux bornes de laquelle $f$ change de signe ; le théorème des valeurs intermédiaires garantit que la solution y reste.

**Étape 1, la solution existe.** $f(1) = -1$ et $f(2) = 2$ sont de signes contraires, et $f$ est continue : une solution existe dans $[1 \,;\, 2]$. Elle est positive et son carré vaut $c$ : c'est $\sqrt{c} = \sqrt{2}$.

**Étape 2, la règle du tour.** On calcule le milieu, puis le signe de $f$ en ce milieu :

$$m = \frac{a + b}{2}$$

Comme $f$ est croissante, $f(m) > 0$ place la solution à gauche de $m$, et $f(m) < 0$ la place à droite.

**Étape 3, les trois tours.**

:::: calcul Les signes de f aux trois milieux
- [3] Tour 1, sur $[1 \,;\, 2]$ : la solution est à gauche de 1,5.

  $$f(1{,}5) = 2{,}25 - 2 = 0{,}25 > 0$$

- [4] Tour 2, sur $[1 \,;\, 1{,}5]$ : la solution est à droite de 1,25.

  $$f(1{,}25) = 1{,}5625 - 2 = -0{,}4375 < 0$$

- [4] Tour 3, sur $[1{,}25 \,;\, 1{,}5]$ : la solution est à droite de 1,375.

  $$f(1{,}375) = 1{,}890625 - 2 = -0{,}109375 < 0$$

- [1] Il reste l'intervalle $[1{,}375 \,;\, 1{,}5]$.
::::

**Conclusion.** Après trois tours, $1{,}375 \leq \sqrt{2} \leq 1{,}5$, intervalle de largeur 0,125.

:::

```python run
LOW, HIGH = 1.0, 2.0
ROUNDS = 3


def f(x):
    return x * x - 2


def fr(value):
    return f"{value:g}".replace(".", ",").replace("-", "−")

a, b = LOW, HIGH
for round_number in range(1, ROUNDS + 1):
    m = (a + b) / 2
    if f(a) * f(m) <= 0:
        b = m
    else:
        a = m
    print(f"tour {round_number} : m = {fr(m)}, f(m) = {fr(f(m))}",
          f"on garde [{fr(a)} ; {fr(b)}]", sep=", ")
print(f"largeur : {fr(b - a)} ; √2 ≈ {fr(round(2 ** 0.5, 3))}")
```

![Exercice 1 : la courbe f(x) = x² − 2 sur [1 ; 2] ; milieux essayés 1,5 (f = 0,25 > 0), 1,25 (f = −0,4375 < 0), 1,375 (f ≈ −0,109 < 0) ; il reste l'intervalle [1,375 ; 1,5], qui contient √2 ≈ 1,414](img/dicho-racine2.svg)

**Sur le graphe.**

- **Point orange.** Au-dessus de l'axe : la solution est à gauche de 1,5.
- **Points verts.** Sous l'axe : la solution est à droite de 1,25, puis de 1,375.
- **Trait violet.** L'intervalle qui reste, $[1{,}375 ; 1{,}5]$, contient bien $\sqrt{2} \approx 1{,}414$.
- **Interprétation.** Trois tours divisent la largeur par $2^3 = 8$.

## Exercice 2 — Combien de tours ?

**Difficulté : 2/5**

On part d'un intervalle de largeur 1.

1. Combien de tours faut-il pour une précision de 0,001 ?
2. Et pour une précision de 0,000 001 ?

**Solution**

1. **Précision 0,001.**

   $$n \ge \log_2\left(\frac{1}{0{,}001}\right) = \log_2 1000 \approx 9{,}97$$

   Il faut **10 tours**. Vérification : $2^{10} = 1024 \ge 1000$ ✓, alors que $2^9 = 512$ ne suffit pas.

2. **Précision 0,000 001.**

   $$n \ge \log_2 10^6 \approx 19{,}93$$

   Il faut **20 tours** ($2^{20} = 1\,048\,576$). Une précision 1000 fois plus fine ne coûte que 10 tours de plus.

::: demonstration

**Données.** Un intervalle de départ de largeur 1 ; après $n$ tours, la largeur vaut $1/2^n$ ; deux précisions, $\varepsilon = 0{,}001$ puis $\varepsilon = 10^{-6}$.

**On cherche.** Le plus petit entier $n$ tel que $1/2^n \leq \varepsilon$, pour chaque précision.

**Raisonnement.** Démonstration directe : la stricte croissance de $\ln$ transforme l'inégalité sur $2^n$ en inégalité sur $n$ ; on remplace $\varepsilon$ à la fin.

**Étape 1, isoler $n$.**

:::: calcul Le nombre de tours en fonction de la précision
- [3] Les deux membres sont positifs : en prenant les inverses, on change le sens de l'inégalité.

  $$2^n \geq \frac{1}{\varepsilon}$$

- [4] La fonction $\ln$ est strictement croissante sur $]0 \,;\, +\infty[$, et $\ln(2^n) = n \ln 2$ :

  $$n \ln 2 \geq \ln\left(\frac{1}{\varepsilon}\right)$$

- [4] On divise les deux membres par $\ln 2$, qui est positif :

  $$n \geq \frac{\ln(1/\varepsilon)}{\ln 2}$$

- [1] On prend le premier entier qui convient.
::::

**Étape 2, application à 0,001.** On a $1/\varepsilon = 1000$ :

$$\frac{\ln 1000}{\ln 2} \approx 9{,}97$$

Le plus petit entier qui convient est $n = 10$.

**Étape 3, application à $10^{-6}$.** On a $1/\varepsilon = 10^6$ :

$$\frac{\ln 10^6}{\ln 2} \approx 19{,}93$$

Le plus petit entier qui convient est $n = 20$.

**Conclusion.** Il faut 10 tours pour une précision de 0,001 et 20 tours pour une précision de $10^{-6}$.

:::

```python run
import math
for eps in (0.001, 1e-6):
    n = 0
    while 1 / 2**n > eps:
        n = n + 1
    exact = math.log(1 / eps) / math.log(2)
    text = f"précision {eps:g} : {n} tours (calcul : {exact:.2f})"
    print(text.replace(".", ","))
```

![La largeur de l'intervalle 1/2ⁿ en fonction du nombre de tours n, de 0 à 22, sur une échelle verticale logarithmique : elle descend en ligne droite ; elle passe sous 0,001 au 10e tour et sous 10⁻⁶ au 20e](img/dicho-graphe-ex1.svg)

**Sur le graphe.**

- **Axe vertical.** Il est gradué en puissances de 10 (échelle logarithmique).
- **Droite.** La largeur $1/2^n$ y descend en **ligne droite** : chaque tour la divise par le même nombre, 2.
- **Lectures.** $1/2^{10} \approx 0{,}00098 < 0{,}001$ et $1/2^{20} \approx 9{,}5 \times 10^{-7} < 10^{-6}$.
- **Interprétation.** Dix tours de plus gagnent trois décimales.

## Exercice 3 — Dichotomie contre pas fixe

**Difficulté : 3/5**

On cherche la solution de $x^3 = 20$ dans $[2 ; 3]$.

1. Combien de tests fait, au pire, une boucle à pas fixe $\varepsilon$ ? Et la dichotomie ?
2. Comparer pour $\varepsilon = 0{,}01$ et pour $\varepsilon = 0{,}0001$.

**Solution**

1. **Au pire.** Le pas fixe peut devoir parcourir tout l'intervalle, de largeur 1 : cela fait $1/\varepsilon$ tests. La dichotomie en fait $\log_2(1/\varepsilon)$, arrondi au-dessus.

2. **Pour 0,01.** Pas fixe : au pire

   $$\frac{1}{0{,}01} = 100$$

   tests (ici 72, car la solution est vers 2,71). Dichotomie : 7 tours.

   **Pour 0,0001.** Pas fixe : au pire $10\,000$ tests. Dichotomie :

   $$\log_2 10\,000 \approx 13{,}3$$

   soit 14 tours. L'écart se creuse : de 100 contre 7 à 10 000 contre 14.

::: demonstration

**Données.** On cherche la solution de $x^3 = 20$ dans $[2 \,;\, 3]$, intervalle de largeur 1.

**On cherche.** Le nombre de tests, au pire, du pas fixe et de la dichotomie pour $\varepsilon = 0{,}01$ et $\varepsilon = 0{,}0001$.

**Raisonnement.** Démonstration directe : on compte les tests au pire pour chaque méthode avec des lettres, puis on remplace et on compare.

**Étape 1, les deux comptes.**

:::: calcul Nombre de tests au pire pour une précision ε
- [3] Le pas fixe teste $2 + \varepsilon$, $2 + 2\varepsilon$, et ainsi de suite. Au pire, il parcourt toute la largeur, 1, par pas de $\varepsilon$ :

  $$N_{\text{pas}} = \frac{1}{\varepsilon}$$

- [4] La dichotomie s'arrête quand sa largeur $1/2^n$ est au plus $\varepsilon$, c'est-à-dire quand $2^n \geq 1/\varepsilon$.
- [4] On prend le logarithme, fonction strictement croissante, puis on divise par $\ln 2 > 0$ :

  $$n \geq \frac{\ln(1/\varepsilon)}{\ln 2}$$

- [1] Le nombre de tours est le premier entier qui convient.
::::

**Étape 2, application à $\varepsilon = 0{,}01$.** Le pas fixe fait 100 tests. Pour la dichotomie :

$$\frac{\ln 100}{\ln 2} \approx 6{,}64$$

donc $n = 7$.

**Étape 3, application à $\varepsilon = 0{,}0001$.** Le pas fixe fait $10\,000$ tests. Pour la dichotomie :

$$\frac{\ln 10\,000}{\ln 2} \approx 13{,}29$$

donc $n = 14$.

**Conclusion.** Au pire, 100 tests contre 7 tours pour $\varepsilon = 0{,}01$, et 10 000 tests contre 14 tours pour $\varepsilon = 0{,}0001$.

:::

```python run
import math
for eps in (0.01, 0.0001):
    fixed_step = round(1 / eps)
    bisection = math.ceil(math.log(1 / eps) / math.log(2))
    text = f"ε = {eps:g} : pas fixe {fixed_step} tests"
    print(f"{text}, dichotomie {bisection} tours".replace(".", ","))
# Nombre réel de tests du pas fixe pour ε = 0,01 (premier x tel que x³ ≥ 20)
k = 1
while (2 + k / 100) ** 3 < 20:
    k = k + 1
print("pas fixe, tests réels pour 0,01 :", k)
```

![Le nombre de tests en fonction de la précision ε, sur deux échelles logarithmiques : pas fixe 1/ε (droite qui monte vite) contre dichotomie log₂(1/ε) (presque plate) ; 100 contre 7 pour ε = 0,01 ; 10 000 contre 14 pour ε = 0,0001](img/dicho-graphe-ex2.svg)

**Sur le graphe.**

- **Axes.** Les deux sont logarithmiques.
- **Pas fixe.** Le coût monte comme $1/\varepsilon$ : multiplié par 10 à chaque décimale de plus.
- **Dichotomie.** Le coût monte à peine : $\log_2 10 \approx 3{,}3$ tours de plus par décimale.
- **Interprétation.** Plus on veut de décimales, plus la dichotomie est avantageuse.

## Exercice 4 — Quand sortir une pièce du four ?

**Difficulté : 3/5**

**Énoncé.** Une pièce sort d'un traitement thermique à 200 °C et refroidit à l'air. Sa température, en °C, au bout de $t$ minutes vaut $T(t) = 20 + 180e^{-0{,}05t}$. On décide de la prendre, avec des gants, quand elle est descendue à 60 °C.

1. Justifier que l'équation $T(t) = 60$ a une unique solution dans $[0 ; 60]$.
2. Combien de tours de dichotomie faut-il pour la trouver à 0,1 min près ? Donner l'intervalle obtenu.
3. Résoudre l'équation avec le logarithme et comparer.

**Solution**

1. **Existence et unicité.** $T$ est continue et strictement décroissante ; $T(0) = 200 > 60$ et $T(60) = 20 + 180e^{-3} \approx 29 < 60$. D'après le théorème des valeurs intermédiaires, la solution existe et elle est unique.
2. **Dichotomie.** Il faut $60 / 2^n \leq 0{,}1$, soit $2^n \geq 600$ : $n = 10$ tours. Ils laissent $[30{,}05 ; 30{,}12]$, bornes arrondies vers l'extérieur.
3. **Logarithme.** $180e^{-0{,}05t} = 40$, donc $e^{-0{,}05t} = 2/9$ et $t = 20\ln 4{,}5 \approx 30{,}08$ min, bien dans l'intervalle.

::: demonstration

**Données.** $T(t) = T_a + A\,e^{-kt}$ avec $T_a = 20$ °C, $A = 180$ °C et $k = 0{,}05$ par minute ; seuil $T_s = 60$ °C ; intervalle $[0 \,;\, 60]$, de largeur $\ell = 60$ min ; précision $\varepsilon = 0{,}1$ min.

**On cherche.** L'instant $t$ tel que $T(t) = T_s$.

**Raisonnement.** Démonstration directe : le théorème des valeurs intermédiaires donne l'existence, la stricte monotonie l'unicité ; puis on compte les tours et on résout exactement pour contrôler.

**Étape 1, la monotonie.** On dérive, avec $A > 0$ et $k > 0$ :

$$T'(t) = -k\,A\,e^{-kt} < 0$$

La fonction $T$ est donc continue et strictement décroissante.

**Étape 2, la résolution exacte.**

:::: calcul Isoler t dans T(t) = T_s
- [3] On retire $T_a$ aux deux membres, puis on les divise par $A$ :

  $$e^{-kt} = \frac{T_s - T_a}{A}$$

- [4] On prend le logarithme des deux membres, qui sont strictement positifs :

  $$-kt = \ln\left(\frac{T_s - T_a}{A}\right)$$

- [4] On divise par $-k$. L'opposé d'un logarithme est le logarithme de l'inverse :

  $$t = \frac{1}{k}\ln\left(\frac{A}{T_s - T_a}\right)$$

- [1] L'instant cherché est connu par une formule exacte.
::::

**Étape 3, les bornes.** $T(0) = 200$ et $T(60) = 20 + 180e^{-3} \approx 28{,}96$. La valeur 60 est entre les deux, donc l'équation a une unique solution dans $[0 \,;\, 60]$.

**Étape 4, application au nombre de tours.** Il faut $\ell/2^n \leq \varepsilon$, soit $2^n \geq 600$ :

$$\frac{\ln 600}{\ln 2} \approx 9{,}23$$

donc 10 tours, qui laissent $[30{,}05859375 \,;\, 30{,}1171875]$. Pour écrire moins de décimales sans perdre la solution, on arrondit la borne du bas en dessous et celle du haut au-dessus : $[30{,}05 \,;\, 30{,}12]$.

**Étape 5, application à la formule exacte.** On calcule d'abord les deux quotients :

$$\frac{180}{60 - 20} = 4{,}5 \qquad \frac{1}{0{,}05} = 20$$

On les place dans la formule :

$$t = 20\ln 4{,}5 \approx 30{,}08 \text{ min}$$

**Conclusion.** La pièce atteint 60 °C au bout de 30,08 min environ. La dichotomie plaçait cet instant entre 30,05 et 30,12 min.

:::

```python run
from math import ceil, exp, floor, log

START, AMBIENT = 200, 20     # °C
RATE = 0.05                  # par minute
TARGET = 60                  # °C
LOW, HIGH = 0.0, 60.0        # min
PRECISION = 0.1              # min


def temperature(t):
    return AMBIENT + (START - AMBIENT) * exp(-RATE * t)


# Une borne arrondie doit garder la solution dans l'intervalle.
def low(value):
    return f"{floor(100 * value) / 100:.2f}".replace(".", ",")


def high(value):
    return f"{ceil(100 * value) / 100:.2f}".replace(".", ",")


a, b, rounds = LOW, HIGH, 0
while b - a > PRECISION:
    m = (a + b) / 2
    rounds = rounds + 1
    if (temperature(a) - TARGET) * (temperature(m) - TARGET) <= 0:
        b = m
    else:
        a = m
print(f"{rounds} tours : t dans [{low(a)} ; {high(b)}] min")
exact = log((START - AMBIENT) / (TARGET - AMBIENT)) / RATE
print(f"valeur exacte : 20 ln 4,5 ≈ {exact:.2f} min".replace(".", ","))
```

![Exercice 4 : température T(t) = 20 + 180 e^(−0,05 t) d'une pièce qui refroidit, de 0 à 60 min ; la ligne 60 °C la coupe en t = 20 ln 4,5 ≈ 30,08 min ; après 10 tours de dichotomie, t est entre 30,05 et 30,12 min](img/dicho-refroidissement.svg)

**Sur le graphe.**

- **Courbe bleue.** La pièce part de 200 °C et refroidit vite au début, puis de plus en plus lentement.
- **Ligne rouge.** Le seuil de 60 °C.
- **Point vert.** Le croisement, à $t \approx 30{,}08$ min, dans l'intervalle donné par la dichotomie.
- **Interprétation.** Quand l'équation se résout exactement, la dichotomie sert de contrôle ; quand on n'a pas de formule, c'est elle qui donne la réponse.

## Exercice 5 — La température d'une résistance chauffante

**Difficulté : 4/5**

**Énoncé.** Une résistance chauffante de moule dissipe 50 W. À l'équilibre, elle perd autant de puissance qu'elle en reçoit : par convection, $0{,}5(T - 293)$ watts, et par rayonnement, $5{,}67 \times 10^{-10}(T^4 - 293^4)$ watts, où $T$ est sa température en kelvins.

1. On pose $f(T) = 0{,}5(T - 293) + 5{,}67 \times 10^{-10}(T^4 - 293^4) - 50$. Montrer que $f(T) = 0$ a une unique solution dans $[293 ; 400]$.
2. Pourquoi ne peut-on pas résoudre cette équation à la main ?
3. Combien de tours faut-il pour 0,1 K ? Donner la température d'équilibre en kelvins, puis en degrés Celsius.

**Solution**

1. **Unicité.** $f$ est continue et strictement croissante sur $[293 ; 400]$, car c'est une somme de fonctions strictement croissantes et de constantes. $f(293) = -50 < 0$ et $f(400) \approx 13{,}8 > 0$ : une seule solution.
2. **Pas de méthode au lycée.** C'est une équation de degré 4 en $T$ : le programme de terminale ne donne pas de méthode pour la résoudre.
3. **Dichotomie.** $107 / 2^n \leq 0{,}1$ donne $2^n \geq 1\,070$, soit 11 tours. Ils laissent $[378{,}16 ; 378{,}22]$, bornes arrondies vers l'extérieur : $T \approx 378{,}2$ K, soit environ 105 °C.

::: demonstration

**Données.** $f(T) = k_c(T - T_a) + k_r(T^4 - T_a^4) - P$ avec $k_c = 0{,}5$ W/K (convection), $k_r = 5{,}67 \times 10^{-10}$ W/K⁴ (rayonnement), $T_a = 293$ K et $P = 50$ W ; intervalle $[293 \,;\, 400]$ ; précision 0,1 K.

**On cherche.** La solution de $f(T) = 0$, à 0,1 K près.

**Raisonnement.** Démonstration directe : la dérivée prouve la stricte croissance, le théorème des valeurs intermédiaires donne l'unique solution, la dichotomie l'encadre.

**Étape 1, la monotonie.**

:::: calcul La dérivée de f et son signe
- [3] Les termes constants $-k_c\,T_a$, $-k_r\,T_a^4$ et $-P$ ont une dérivée nulle.
- [4] La dérivée de $k_c\,T$ est $k_c$, et celle de $k_r\,T^4$ est $4\,k_r\,T^3$ :

  $$f'(T) = k_c + 4\,k_r\,T^3$$

- [4] Les nombres $k_c$ et $k_r$ sont positifs, et $T^3 > 0$ pour une température en kelvins.
- [1] La dérivée est positive, donc $f$ est strictement croissante :

  $$f'(T) > 0$$

::::

**Étape 2, les bornes.** En $T_a$, les deux pertes sont nulles : $f(293) = -50$. En 400 K, la convection vaut 53,5 W et le rayonnement environ 10,3 W :

$$f(400) \approx 53{,}5 + 10{,}3 - 50 = 13{,}8 > 0$$

**Étape 3, l'unique solution.** $f$ est continue, strictement croissante, et change de signe : l'équation a une unique solution dans $[293 \,;\, 400]$.

**Étape 4, le nombre de tours.** L'intervalle mesure 107 K. Il faut $107/2^n \leq 0{,}1$, soit $2^n \geq 1\,070$ :

$$\frac{\ln 1\,070}{\ln 2} \approx 10{,}06$$

donc 11 tours.

**Étape 5, le résultat.** Les 11 tours laissent $[378{,}16 \,;\, 378{,}22]$, bornes arrondies vers l'extérieur. On retire 273,15 pour passer en degrés Celsius : $378{,}2 - 273{,}15 \approx 105$ °C.

**Conclusion.** La résistance se stabilise vers 378,2 K, soit environ 105 °C.

:::

```python run
from math import ceil, floor, log

POWER = 50              # W
CONVECTION = 0.5        # W par kelvin
RADIATION = 5.67e-10    # W par K⁴
AMBIENT = 293           # K
LOW, HIGH = 293.0, 400.0
PRECISION = 0.1         # K
KELVIN_OFFSET = 273.15


def f(t):
    lost = CONVECTION * (t - AMBIENT) + RADIATION * (t**4 - AMBIENT**4)
    return lost - POWER


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",").replace("-", "−")


# Une borne arrondie doit garder la solution dans l'intervalle.
def low(value):
    return f"{floor(100 * value) / 100:.2f}".replace(".", ",")


def high(value):
    return f"{ceil(100 * value) / 100:.2f}".replace(".", ",")


print(f"f(293) = {fr(f(LOW), 1)} ; f(400) = {fr(f(HIGH), 1)}")
print(f"tours prévus : {ceil(log((HIGH - LOW) / PRECISION) / log(2))}")
a, b = LOW, HIGH
while b - a > PRECISION:
    m = (a + b) / 2
    if f(a) * f(m) <= 0:
        b = m
    else:
        a = m
middle = (a + b) / 2
print(f"T dans [{low(a)} ; {high(b)}] K")
print(f"soit environ {fr(middle - KELVIN_OFFSET, 0)} °C")
```

![Exercice 5 : puissance perdue par la résistance, P(T) = 0,5 (T − 293) + 5,67 × 10⁻¹⁰ (T⁴ − 293⁴), en watts, pour T de 293 à 400 K ; la ligne 50 W la coupe en T ≈ 378,2 K, soit environ 105 °C](img/dicho-resistance.svg)

**Sur le graphe.**

- **Courbe bleue.** La puissance perdue au total : elle monte de plus en plus vite, à cause du terme en $T^4$.
- **Pointillés gris.** La convection seule : sans rayonnement, il faudrait monter plus haut pour perdre 50 W.
- **Point vert.** L'équilibre, à $T \approx 378{,}2$ K, où la perte égale les 50 W reçus.
- **Interprétation.** Le rayonnement abaisse la température d'équilibre ; la dichotomie trouve ce point sans résoudre l'équation de degré 4.

## Exercice 6 — Graduer la jauge d'une cuve

**Difficulté : 4/5**

**Énoncé.** La cuve d'huile de coupe d'une machine est un cylindre **couché** de rayon $R = 0{,}5$ m et de longueur $L = 2$ m. On veut placer sur la jauge le repère 1000 L, soit 1 m³, à 1 mm près. Le volume de liquide pour une hauteur $h$ (en m) vaut, d'après la géométrie du segment de disque :

$$V(h) = L\left[R^2 \arccos\left(\frac{R - h}{R}\right) - (R - h)\sqrt{2Rh - h^2}\right]$$

Ici, $\arccos u$ désigne l'angle, en radians, compris entre 0 et $\pi$, dont le cosinus vaut $u$ : la calculatrice le donne (touche Arccos). Aucune méthode du lycée ne permet d'en tirer $h$ directement. On admet que $V$ est continue et strictement croissante sur $[0 ; 1]$ : plus on remplit, plus le volume augmente.

![1. La cuve cylindrique couchée, de rayon 0,5 m et de longueur 2 m, la jauge et le repère 1000 L à placer. 2. La section : le segment de disque rempli jusqu'à la hauteur h](img/dicho-cuve.svg)

1. Calculer $V(0{,}5)$ et $V(1)$. En déduire un intervalle qui contient la hauteur cherchée.
2. Combien de tours de dichotomie faut-il pour 1 mm ?
3. Dérouler les tours, et dire où placer le repère.

**Solution**

1. **Encadrer.** À mi-hauteur, la cuve est à moitié pleine ; pleine, elle contient $\pi R^2 L$ :

   $$V(0{,}5) = \frac{\pi \times 0{,}5^2 \times 2}{2} \approx 0{,}785 \text{ m}^3 \qquad V(1) = \pi \times 0{,}5^2 \times 2 \approx 1{,}571 \text{ m}^3$$

   On pose $f(h) = V(h) - 1$, continue. $f(0{,}5) \approx -0{,}215 < 0$ et $f(1) \approx +0{,}571 > 0$ : la hauteur cherchée est dans $[0{,}5 ; 1]$.

2. **Nombre de tours.** L'intervalle mesure 0,5 m, et on veut 0,001 m :

   $$n \ge \log_2\left(\frac{0{,}5}{0{,}001}\right) = \log_2 500 \approx 8{,}97$$

   Il faut **9 tours**.

3. **Les tours.** Avec la formule de $V$ dans un programme (même boucle que dans l'exemple) :

   | Tour | $m$ (m) | $f(m)$ (m³) | On garde |
   |---|---|---|---|
   | 1 | 0,75 | +0,2637 | $[0{,}5 ; 0{,}75]$ |
   | 2 | 0,625 | +0,0328 | $[0{,}5 ; 0{,}625]$ |
   | 3 | 0,5625 | −0,0899 | $[0{,}5625 ; 0{,}625]$ |
   | 4 | 0,59375 | −0,0282 | $[0{,}59375 ; 0{,}625]$ |
   | 5 | 0,609375 | +0,0024 | $[0{,}59375 ; 0{,}609375]$ |
   | 6 | 0,6015625 | −0,0129 | $[0{,}6015625 ; 0{,}609375]$ |
   | 7 | 0,60546875 | −0,0052 | $[0{,}60546875 ; 0{,}609375]$ |
   | 8 | 0,607421875 | −0,0014 | $[0{,}607421875 ; 0{,}609375]$ |
   | 9 | 0,6083984375 | +0,0005 | $[0{,}607421875 ; 0{,}6083984375]$ |

   Les milieux et les bornes sont exacts ; les valeurs de $f(m)$ sont arrondies.

   La hauteur est entre 607,4 et 608,4 mm. **Décision** : le repère 1000 L se place à **608 mm** du fond.

   ```python run
   import math
   R, L = 0.5, 2.0


   def V(h):
       sector = R**2 * math.acos((R - h) / R)
       triangle = (R - h) * math.sqrt(2*R*h - h*h)
       return L * (sector - triangle)


   a, b = 0.5, 1.0
   while b - a > 0.001:
       m = (a + b) / 2
       if (V(a) - 1) * (V(m) - 1) <= 0:
           b = m
       else:
           a = m
   print(f"h entre {a*1000:.1f} et {b*1000:.1f} mm".replace(".", ","))
   ```

::: demonstration

**Données.** $V(h) = L\left[R^2 \arccos\left(\frac{R - h}{R}\right) - (R - h)\sqrt{2Rh - h^2}\right]$ avec $R = 0{,}5$ m et $L = 2$ m ; $V$ est continue et strictement croissante sur $[0 \,;\, 2R]$ ; volume cherché $V_0 = 1$ m³ ; précision $\varepsilon = 0{,}001$ m.

**On cherche.** La hauteur $h$ telle que $V(h) = V_0$, à 0,001 m près.

**Raisonnement.** Démonstration directe : on calcule le volume à mi-hauteur et plein, le théorème des valeurs intermédiaires garantit une solution unique, puis la dichotomie l'encadre.

**Étape 1, deux volumes remarquables.**

:::: calcul V à mi-hauteur et V cuve pleine
- [3] À mi-hauteur, $h = R$, donc $R - h = 0$ : le second terme est nul.
- [4] Il reste $\arccos 0 = \pi/2$ :

  $$V(R) = \frac{\pi R^2 L}{2}$$

- [3] Cuve pleine, $h = 2R$, donc $2Rh - h^2 = 0$ : le second terme est encore nul.
- [4] Il reste $\arccos(-1) = \pi$ :

  $$V(2R) = \pi R^2 L$$

- [1] La demi-cuve contient bien la moitié de la cuve pleine : la formule est cohérente.
::::

**Étape 2, l'encadrement de départ.** On pose $f(h) = V(h) - V_0$. Application numérique :

$$V(0{,}5) = \frac{\pi \times 0{,}25 \times 2}{2} \approx 0{,}785$$

et, pour la cuve pleine :

$$V(1) = \pi \times 0{,}25 \times 2 \approx 1{,}571$$

Donc $f(0{,}5) < 0$ et $f(1) > 0$. La fonction $f$ est continue et strictement croissante : l'équation $f(h) = 0$ a une unique solution dans $[0{,}5 \,;\, 1]$.

**Étape 3, le nombre de tours.** Il faut $0{,}5/2^n \leq 0{,}001$, soit $2^n \geq 500$ :

$$\frac{\ln 500}{\ln 2} \approx 8{,}97$$

soit $n = 9$ tours.

**Étape 4, le résultat.** Les 9 tours (tableau) laissent l'intervalle $[0{,}607421875 \,;\, 0{,}6083984375]$, de largeur inférieure à 0,001. Tous ses nombres sont à moins de 0,001 de 0,608.

**Conclusion.** La hauteur cherchée vaut environ 0,608 m : le repère 1000 L se place à 608 mm du fond.

:::

```python run
import math
R, L = 0.5, 2.0


def V(h):
    sector = R**2 * math.acos((R - h) / R)
    triangle = (R - h) * math.sqrt(2*R*h - h*h)
    return L * (sector - triangle)


print(f"V(0,5) = {V(0.5):.3f}   V(1) = {V(1):.3f}".replace(".", ","))
a, b = 0.5, 1.0
for round_number in range(1, 10):
    m = (a + b) / 2
    line = f"{round_number} {m} {V(m) - 1:+.4f}"
    print(line.replace(".", ",").replace("-", "−"))
    if (V(a) - 1) * (V(m) - 1) <= 0:
        b = m
    else:
        a = m
print(f"h entre {a} et {b} m".replace(".", ","))
```

![La courbe exacte du volume V(h) pour h de 0 à 1 m, en S ; la ligne 1 m³ la coupe en h ≈ 0,608 m ; V(0,5) ≈ 0,785 et V(1) ≈ 1,571](img/dicho-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe en S.** Le volume monte lentement près du fond et du sommet, où la cuve est étroite, et vite au milieu, où elle est large.
- **Ligne de 1 m³.** Elle coupe la courbe en $h \approx 0{,}608$ m, la valeur trouvée par la dichotomie.
- **Parts.** $1/1{,}571 \approx 0{,}64$ du volume, mais $0{,}608/1 \approx 0{,}61$ de la hauteur.
- **Interprétation.** On ne peut pas graduer la jauge en parts égales.

**Quand on ne sait pas isoler l'inconnue, on encadre la réponse. On sait d'avance combien de tours il faut pour la précision voulue.**

## Exercice 7 — Trouver la cadence la plus rentable (exercice pivot : réglage de production)

**Difficulté : 5/5**

**Énoncé.** Une ligne d'emboutissage tourne à 24 pièces par minute. Plus elle va vite, plus elle rebute : à la cadence $v$ (pièces par minute), le taux de rebut vaut $r(v) = 0{,}01e^{0{,}1v}$. Chaque pièce consomme 1 € de matière ; une bonne pièce est vendue 1,20 €, une pièce rebutée ne rapporte rien.

![Exercice 7 : taux de rebut r(v) = 0,01 e^(0,1 v) de la ligne selon la cadence v, de 0 à 30 pièces par minute : 1 % à cadence nulle, 2,7 % à 10, 11,0 % à 24 (cadence actuelle), 20,1 % à 30](img/dicho-cadence.svg)

**Rappel.** La [dérivée d'un produit](../fil-1-linearite/derivation-vitesse.md) : $(uw)' = u'w + uw'$ ; une fonction dont la dérivée est négative sur un intervalle y est décroissante.

**Rappel.** La [fonction exponentielle](../fil-1-linearite/exponentielle-logarithme.md) : $\left(e^{kv}\right)' = k\,e^{kv}$, et $e^{kv} > 0$ pour tout $v$.

1. Montrer que la marge par minute vaut $B(v) = 0{,}2v - 0{,}012\,v\,e^{0{,}1v}$. Calculer $B(24)$.
2. Calculer $B'(v)$. Montrer que $B'$ est strictement décroissante sur $[10 ; 30]$, puis que $B'(v) = 0$ a une unique solution $v^*$ dans cet intervalle.
3. Peut-on calculer $v^*$ à la main ? Combien de tours de dichotomie faut-il pour l'avoir à 0,1 près ? Donner l'intervalle obtenu.
4. Quelle cadence faut-il régler, et que rapporte-t-elle ?

**Solution**

1. **La marge.** Par minute : $v$ pièces, dont $v(1 - r)$ bonnes. Marge : $1{,}2v(1 - r) - v = 0{,}2v - 1{,}2\,v\,r = 0{,}2v - 0{,}012\,v\,e^{0{,}1v}$. À 24 pièces par minute : $B(24) \approx 1{,}63$ € par minute.
2. **La dérivée.** $B'(v) = 0{,}2 - 0{,}012\,e^{0{,}1v}(1 + 0{,}1v)$. Le produit $e^{0{,}1v}(1 + 0{,}1v)$ est strictement croissant pour $v \geq 0$, donc $B'$ est strictement décroissante. $B'(10) \approx 0{,}135 > 0$ et $B'(30) \approx -0{,}764 < 0$ : une unique solution $v^*$.
3. **Dichotomie.** L'équation $e^{0{,}1v}(1 + 0{,}1v) = 50/3$ ne se résout pas avec les fonctions du programme. Il faut $20 / 2^n \leq 0{,}1$, soit 8 tours. Ils laissent $[17{,}81 ; 17{,}90]$, bornes arrondies vers l'extérieur : $v^* \approx 17{,}9$.
4. **Décision.** $B$ croît avant $v^*$ et décroît après : le maximum vaut $B(v^*) \approx 2{,}29$ € par minute. À 18 pièces par minute, la marge vaut encore 2,29 €, contre 1,63 € aujourd'hui.

::: demonstration

**Données.** Cadence $v$ ; rebut $r(v) = r_0\,e^{kv}$ avec $r_0 = 0{,}01$ et $k = 0{,}1$ ; matière $c = 1$ € par pièce ; prix $p = 1{,}20$ € par bonne pièce.

**On cherche.** La cadence $v^*$ qui rend la marge maximale, à 0,1 près, et la marge correspondante.

**Raisonnement.** Démonstration directe : on dérive la marge, on étudie le signe de la dérivée avec le théorème des valeurs intermédiaires, puis on localise son zéro par dichotomie.

**Étape 1, la marge.** Les recettes valent $p\,v\,(1 - r(v))$ et la matière coûte $c\,v$ :

$$B(v) = (p - c)\,v - p\,r_0\,v\,e^{kv}$$

**Étape 2, la dérivée.**

:::: calcul La dérivée de B
- [3] Le terme $v\,e^{kv}$ est un produit : on applique $(uw)' = u'w + uw'$ avec $u = v$ et $w = e^{kv}$.
- [4] On a $u' = 1$ et $w' = k\,e^{kv}$ :

  $$\left(v\,e^{kv}\right)' = e^{kv} + v\,k\,e^{kv}$$

- [4] On met $e^{kv}$ en facteur :

  $$\left(v\,e^{kv}\right)' = e^{kv}(1 + kv)$$

- [1] La dérivée de la marge :

  $$B'(v) = (p - c) - p\,r_0\,e^{kv}(1 + kv)$$

::::

**Étape 3, la monotonie de $B'$.** Pour $v \geq 0$, $e^{kv}$ et $1 + kv$ sont positifs et strictement croissants : leur produit l'est aussi. Donc $B'$ est strictement décroissante et continue.

**Étape 4, l'unique zéro.** Application numérique : $B'(v) = 0{,}2 - 0{,}012\,e^{0{,}1v}(1 + 0{,}1v)$. Alors $B'(10) \approx 0{,}135 > 0$ et $B'(30) \approx -0{,}764 < 0$. D'après le théorème des valeurs intermédiaires, $B'$ s'annule en un unique $v^*$ de $[10 \,;\, 30]$ : $B$ croît avant $v^*$ et décroît après.

**Étape 5, le nombre de tours.** Il faut $20/2^n \leq 0{,}1$, soit $2^n \geq 200$ :

$$\frac{\ln 200}{\ln 2} \approx 7{,}64$$

donc 8 tours.

**Étape 6, les tours.** On note les milieux successifs, avec le signe de $B'$ :

- $B' > 0$ pour 15 (tour 2), 17,5 (tour 3) et 17,8125 (tour 6) ;
- $B' < 0$ pour 20 (tour 1), 18,75 (tour 4), 18,125 (tour 5), 17,96875 (tour 7) et 17,890625 (tour 8).

Il reste $[17{,}8125 \,;\, 17{,}890625]$, donc $v^* \approx 17{,}9$ à 0,1 près.

**Étape 7, les marges.** À la cadence actuelle, $B(24) = 4{,}8 - 0{,}288\,e^{2{,}4} \approx 1{,}63$ € par minute. À la meilleure cadence, $B(17{,}9) \approx 2{,}29$ € par minute, avec un rebut $r(17{,}9) = 0{,}01e^{1{,}79} \approx 0{,}060$, soit 6,0 %.

**Conclusion.** La marge est maximale pour $v^* \approx 17{,}9$ pièces par minute, où elle vaut environ 2,29 € par minute, contre 1,63 € à 24 pièces par minute.

:::

```python run
from math import ceil, exp, floor, log

MATERIAL = 1.00        # € par pièce
PRICE = 1.20           # € par bonne pièce
SCRAP_BASE = 0.01
SCRAP_RATE = 0.1       # par pièce/min
CURRENT = 24           # pièces par minute
LOW, HIGH = 10.0, 30.0
PRECISION = 0.1
SET_SPEED = 18         # cadence réglable, entière
MINUTES_PER_HOUR = 60


def scrap(v):
    return SCRAP_BASE * exp(SCRAP_RATE * v)


def margin(v):
    return PRICE * v * (1 - scrap(v)) - MATERIAL * v


def slope(v):
    growth = exp(SCRAP_RATE * v) * (1 + SCRAP_RATE * v)
    return (PRICE - MATERIAL) - PRICE * SCRAP_BASE * growth


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",").replace("-", "−")


# Une borne arrondie doit garder la solution dans l'intervalle.
def low(value):
    return f"{floor(100 * value) / 100:.2f}".replace(".", ",")


def high(value):
    return f"{ceil(100 * value) / 100:.2f}".replace(".", ",")


print(f"B({CURRENT}) ≈ {fr(margin(CURRENT))} €/min")
print(f"B'(10) ≈ {fr(slope(LOW), 3)} ; B'(30) ≈ {fr(slope(HIGH), 3)}")
print(f"tours prévus : {ceil(log((HIGH - LOW) / PRECISION) / log(2))}")
a, b = LOW, HIGH
while b - a > PRECISION:
    m = (a + b) / 2
    if slope(a) * slope(m) <= 0:
        b = m
    else:
        a = m
best = round((a + b) / 2, 1)
print(f"v* dans [{low(a)} ; {high(b)}], v* ≈ {fr(best, 1)}")
rate = fr(100 * scrap(best), 1)
print(f"B ≈ {fr(margin(best))} €/min ; rebut ≈ {rate} %")
gain = (margin(SET_SPEED) - margin(CURRENT)) * MINUTES_PER_HOUR
print(f"réglage à {SET_SPEED} pièces/min : {fr(margin(SET_SPEED))} €/min")
print(f"gain : {fr(gain, 0)} € par heure")
for speed in (SET_SPEED, CURRENT):
    good = fr(speed * (1 - scrap(speed)), 1)
    print(f"{speed} pièces/min : {good} bonnes pièces par minute")
```

![Exercice 7 : marge par minute B(v) = 0,2 v − 0,012 v e^(0,1 v), en euros, pour v de 0 à 30 ; maximum ≈ 2,29 €/min en v ≈ 17,9, trouvé par dichotomie sur B' dans [17,81 ; 17,90] ; à la cadence actuelle 24, B ≈ 1,63 €/min](img/dicho-marge.svg)

**Sur le graphe.**

- **Courbe bleue.** La marge monte avec la cadence, tant que le rebut reste faible, puis s'effondre quand il explose.
- **Point vert.** Le sommet, en $v \approx 17{,}9$, à 2,29 € par minute : c'est là que $B'$ s'annule.
- **Trait violet.** L'intervalle laissé par les 8 tours de dichotomie sur $B'$.
- **Point rouge.** La cadence actuelle, 24 pièces par minute, déjà sur la pente descendante : 1,63 € par minute.
- **Interprétation.** Aller plus vite fait perdre de l'argent : les pièces rebutées coûtent plus que ce que rapportent les pièces en plus.

**Décision : on règle la ligne à 18 pièces par minute. La marge passe d'environ 1,63 € à 2,29 € par minute, soit environ 40 € de plus par heure. Le rebut descend de 11 % à 6 %.**

Il faut encore vérifier la commande du client : la ligne sort alors 16,9 bonnes pièces par minute, contre 21,4 aujourd'hui.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une fonction $f$ est continue sur $[1 ; 4]$, avec $\boldsymbol{f(1) = 3}$ et $\boldsymbol{f(4) = -2}$. L'équation $\boldsymbol{f(x) = 0}$ a-t-elle une solution dans cet intervalle ? Est-on sûr qu'il n'y en a qu'une ?
2. On pose $\boldsymbol{f(x) = x^3 + x - 5}$, avec $\boldsymbol{f(1) = -3}$ et $\boldsymbol{f(2) = 5}$. Faites un tour de dichotomie : quel intervalle reste-t-il ?
3. L'intervalle de départ mesure 8 cm. Combien de tours faut-il pour une largeur de 0,01 cm au plus ?
4. Yanis lance son programme de dichotomie pour $\boldsymbol{x^2 - 9 = 0}$ sur $[4 ; 6]$. Il annonce : « La solution est 6. » Quelle vérification a-t-il oubliée ?
5. Cette question vient du cours sur l'exponentielle et le logarithme. Résolvez $\boldsymbol{e^{2x} = 10}$. Faut-il une dichotomie ?

**Solution**

1. **Oui, au moins une ; non, on n'est pas sûr qu'elle soit unique.** La fonction est continue et change de signe. Pour l'unicité, il faudrait savoir qu'elle est strictement monotone. À revoir : [Le théorème des valeurs intermédiaires](#le-theoreme-des-valeurs-intermediaires).
2. **Il reste $[1{,}5 ; 2]$.** Au milieu, $\boldsymbol{f(1{,}5) = -0{,}125}$ est négatif, comme $f(1)$ : la solution est à droite. À revoir : [Couper en deux, garder la bonne moitié](#couper-en-deux-garder-la-bonne-moitie).
3. **10 tours.** La largeur doit être divisée par 800 au moins. Or $\boldsymbol{2^9 = 512}$ ne suffit pas et $\boldsymbol{2^{10} = 1024}$ convient. À revoir : [La largeur de l'intervalle après n tours](#la-largeur-de-l-intervalle-apres-n-tours).
4. **Le changement de signe.** Ici, $\boldsymbol{f(4) = 7}$ et $\boldsymbol{f(6) = 27}$ sont positifs : l'intervalle ne contient pas la solution, qui est 3. À revoir : [Pièges classiques](#pieges-classiques), piège n°4.
5. **Non : le logarithme donne la valeur exacte.** On obtient $\boldsymbol{2x = \ln 10}$, donc $\boldsymbol{x = (\ln 10)/2 \approx 1{,}151}$. À revoir : [exponentielle et logarithme](../fil-1-linearite/exponentielle-logarithme.md).

## L'essentiel

- Fonction **continue** et signes opposés aux bornes : il y a au moins une solution dans l'intervalle.
  - $\boldsymbol{f(a) \times f(b) < 0}$
- Fonction **strictement monotone** en plus : la solution est unique.
- Un tour de dichotomie : couper en deux, tester le signe au milieu, garder la bonne moitié.
- La largeur de l'intervalle après $\boldsymbol{n}$ tours :
  - $\boldsymbol{\text{largeur} = \dfrac{b - a}{2^n}}$
- Le nombre de tours pour une précision $\boldsymbol{\varepsilon}$, arrondi au-dessus :
  - $\boldsymbol{n \ge \log_2\left(\dfrac{b - a}{\varepsilon}\right)}$
- Dans un programme, on s'arrête sur la largeur, jamais sur `f(m) == 0`.
- Image mentale : chercher un mot dans un dictionnaire, en ouvrant au milieu.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Prouver qu'une solution existe | continuité + $f(a) \times f(b) < 0$ | Les formules, exemple travaillé |
| Dérouler la dichotomie à la main | tester le signe au milieu, garder la bonne moitié | Exercice 1 |
| Prévoir le nombre de tours | $n \ge \ln((b - a)/\varepsilon) / \ln 2$, arrondi au-dessus ; $b - a$ : largeur de départ, $\varepsilon$ : précision | Exercice 2 |
| Programmer la recherche | `while b - a > eps`, test `f(a) * f(m) <= 0` | Exemple travaillé |
| Comparer pas fixe et dichotomie | $(b - a)/\varepsilon$ tests contre $\log_2((b - a)/\varepsilon)$ tours | Exercice 3 |
| Écrire l'intervalle avec moins de décimales | borne du bas arrondie en dessous, borne du haut au-dessus | Exercice 4 |
| Prouver l'unicité de la solution | continuité + stricte monotonie | Exercices 4 et 5 |
| Résoudre une équation sans formule | encadrer, puis dichotomie | Exercices 5 et 6 |
| Trouver un maximum | dichotomie sur le signe de la dérivée | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Daniel Perrin, *Deux démonstrations par dichotomie*, université Paris-Saclay](https://imo.universite-paris-saclay.fr/~daniel.perrin/CAPES/analyse/fonctions/Dichotomies.pdf) : preuves « Le théorème des valeurs intermédiaires, par dichotomie », « La largeur après n tours et le nombre de tours » (pour la largeur).

## Vidéos et liens

- [Vidéo — Yvan Monka : Comprendre l'algorithme de dichotomie](https://youtu.be/V7mlMCSrq1U)
- [Vidéo — Yvan Monka : Appliquer le théorème des valeurs intermédiaires (1), terminale](https://youtu.be/fkd7c3IAc3Y)
- [Vidéo — Exo7 (Université de Lille) : Zéros des fonctions, partie 1 : dichotomie](https://youtu.be/Ji7EmmTjDU4)
- [Vidéo — Exo7 (Université de Lille) : Zéros des fonctions, partie 2 : méthode de la sécante](https://pod.univ-lille.fr/exo7/video/1667-zeros-des-fonctions-partie-2-methode-de-la-secante/)
- [YouTube — théorème des valeurs intermédiaires, terminale](https://www.youtube.com/results?search_query=th%C3%A9or%C3%A8me+des+valeurs+interm%C3%A9diaires+terminale)
- [YouTube — algorithme de dichotomie en Python](https://www.youtube.com/results?search_query=algorithme+dichotomie+python+terminale)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
