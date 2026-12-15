---
id: Timmy-MAT-ALG-DICH-001
titre: Dichotomie : la boucle qui coupe en deux
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, dichotomie, théorème des valeurs intermédiaires, résolution approchée, algorithme, Python]
ordre: 3
resume: Quand une équation ne se résout pas à la main, la dichotomie encadre la solution en coupant l'intervalle en deux à chaque tour. La précision double à chaque tour, et on sait d'avance combien de tours il faut. À l'atelier : graduer la jauge d'une cuve, trouver un réglage.
---

> **Fil rouge 5 (logique & algorithmique)** · **Vient de** : [algorithmique et boucles](algorithmique-boucles.md) · [suites et limites](../fil-1-linearite/suites-limites.md) (fil 1, continuité) · **Sert à** : [moindres carrés](moindres-carres.md) (BUT), calculs itératifs des logiciels de conception et de fabrication

> **Programme officiel** · Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · continuité, théorème des valeurs intermédiaires, algorithme de dichotomie, fonction logarithme népérien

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
Au cours sur les [boucles](algorithmique-boucles.md), on cherchait l'arête d'un cube de 20 dm³, la solution de $x^3 = 20$, en avançant de 0,01 en 0,01 à partir de 1 :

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
La dichotomie fait comme quand on cherche un mot dans le dictionnaire : on ouvre **au milieu**, on regarde si le mot est avant ou après, et on jette la moitié inutile. Puis on recommence sur la moitié qui reste.

Exemple avec $f(x) = x^3 - 20$. On a $f(2) = -12$, négatif, et $f(3) = 7$, positif : la solution de $f(x) = 0$ est dans l'intervalle $[2 ; 3]$. Au milieu, $f(2{,}5) = 15{,}625 - 20 = -4{,}375$ est négatif, comme $f(2)$ : la solution est dans $[2{,}5 ; 3]$.

On garde cette moitié et on recommence. À chaque tour, l'intervalle est **deux fois plus court** : sa longueur passe de 1 à 0,5, puis 0,25, 0,125… Le programme de Seconde utilise déjà cette idée pour approcher le maximum d'une fonction.
:::

::: niveau Première
La dichotomie fait comme quand on cherche un mot dans le dictionnaire : on ouvre **au milieu**, on regarde si le mot est avant ou après, et on jette la moitié inutile. Puis on recommence sur la moitié qui reste.

Pour une équation $f(x) = 0$, on part d'un intervalle $[a ; b]$ où l'on sait que la solution se trouve. On calcule $f$ au milieu $m$. Selon le **signe** de $f(m)$, la solution est dans $[a ; m]$ ou dans $[m ; b]$ : on garde cette moitié.

Les longueurs successives forment une **suite géométrique** de premier terme 1 (sur $[2 ; 3]$) et de raison 0,5 : la longueur après $n$ tours vaut

$$\ell_n = 0{,}5^n$$

Après 5 tours, $\ell_5 = 0{,}5^5 = 0{,}03125$. Le seuil pour une précision de 0,01 est $n = 7$ : $\ell_6 = 0{,}015625$ est encore trop grand, et $\ell_7 = 0{,}0078125$ convient.
:::

::: niveau Terminale
La dichotomie fait comme quand on cherche un mot dans le dictionnaire : on ouvre **au milieu**, on regarde si le mot est avant ou après, et on jette la moitié inutile. Puis on recommence sur la moitié qui reste.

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

Une courbe qui « saute », par exemple de $-2$ à $+1$, peut changer de signe sans couper l'axe. En Terminale, ce résultat sur les courbes tracées sans lever le crayon s'appellera le **théorème des valeurs intermédiaires** : il garantit que la solution reste dans la moitié que l'on garde.
:::

::: niveau Première
Si $f(a)$ est négatif et $f(b)$ positif, et si la courbe de $f$ se trace **sans lever le crayon**, alors elle traverse forcément l'axe des abscisses entre $a$ et $b$. En Terminale, on dira que $f$ est **continue** : c'est le **théorème des valeurs intermédiaires**. Il garantit une solution dans la moitié que l'on garde.

La dérivée dit en plus s'il n'y en a qu'une. Pour $f(x) = x^3 - 20$, $f'(x) = 3x^2 > 0$ sur $[2 ; 3]$ : $f$ est strictement croissante, elle ne coupe l'axe qu'une fois. Comme $f(2) = -12$ et $f(3) = 7$, la solution unique est entre 2 et 3.
:::

::: niveau Terminale
Si $f(a)$ est négatif et $f(b)$ positif, et si la courbe de $f$ se trace **sans lever le crayon** (la fonction est continue), alors la courbe traverse forcément l'axe horizontal quelque part entre $a$ et $b$. C'est le **théorème des valeurs intermédiaires**. Il garantit qu'il y a une solution dans l'intervalle, et donc dans la moitié que l'on garde.
:::

```mermaid
flowchart TB
    I["[a ; b] avec<br/>f(a) et f(b)<br/>de signes opposés"] --> M["Milieu<br/>m = (a + b) / 2"]
    M --> S{"f(a) et f(m)<br/>de signes<br/>opposés ?"}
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

alors l'équation $f(x) = 0$ a **au moins une** solution dans $[a ; b]$. Si de plus $f$ est **strictement monotone** sur $[a ; b]$, cette solution est **unique** (cas des fonctions continues et strictement monotones).

**Ce que cela représente.**

- **Données.** Panneau 1 : une courbe continue avec $f(a) < 0$ et $f(b) > 0$. Panneau 2 : une fonction qui fait un **saut** de $-2$ à $+1$.
- **Méthode.** On vérifie les deux hypothèses : signes opposés, $f(a) \times f(b) < 0$, et continuité.
- **Résultat.** Panneau 1 : il existe $c \in [a \,;\, b]$ tel que $f(c) = 0$. Panneau 2 : $f(x) \neq 0$ pour tout $x$, malgré le changement de signe.
- **Interprétation.** Sans continuité, le théorème ne s'applique pas : la dichotomie encadrerait le saut au lieu d'une solution.

![1. Une courbe continue avec f(a) < 0 et f(b) > 0 coupe l'axe entre a et b. 2. Une fonction avec un saut passe de −2 à +1 sans couper l'axe : pas de solution](img/dicho-tvi.svg)

## La largeur de l'intervalle après n tours

Au départ, l'intervalle a la largeur $b - a$. Chaque tour la divise par 2. Après $n$ tours :

$$\text{largeur} = \frac{b - a}{2^n}$$

Pour atteindre une précision $\varepsilon$, il faut donc $2^n \ge \frac{b - a}{\varepsilon}$, soit

$$n \ge \log_2\left(\frac{b - a}{\varepsilon}\right)$$

où $\log_2$ est le logarithme de base 2 ($\log_2 x = \frac{\ln x}{\ln 2}$).

**Ce que cela représente.**

- **Données.** Le dessin des intervalles, de largeur 1 au départ.
- **Méthode.** Chaque barre est deux fois plus courte que celle du dessus : après $n$ tours, la largeur vaut $\ell_n = 1/2^n$.
- **Résultat.** Après 5 tours :

  $$\frac{1}{2^5} = \frac{1}{32} \approx 0{,}031$$

- **Interprétation.** Comme $2^{10} = 1024$, dix tours divisent la largeur par environ 1000.

| Tours $n$ | Largeur restante (départ : 1) |
|---|---|
| 0 | 1 |
| 3 | $\frac{1}{8} = 0{,}125$ |
| 7 | $\frac{1}{128} \approx 0{,}0078$ |
| 10 | $\frac{1}{1024} \approx 0{,}001$ |
| 20 | $\frac{1}{1\,048\,576} \approx 10^{-6}$ |

| Symbole | Signification | Exemple GMP |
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

Au BUT, les logiciels de calcul et de fabrication résolvent sans cesse des équations qu'aucune formule ne remonte, avec la dichotomie ou des méthodes plus rapides de la même famille. Et quand il n'y a même plus d'équation exacte, mais des mesures bruitées, les [moindres carrés](moindres-carres.md) prennent le relais : on ne résout plus, on ajuste.

# Exemple travaillé

**L'arête d'un cube de 20 dm³.** On cherche $x$ tel que $x^3 = 20$, à 0,01 près. On connaît la réponse ($\sqrt[3]{20} \approx 2{,}7144$), ce qui permet de contrôler la méthode.

**Étape 1, poser la fonction et l'intervalle.** On pose $f(x) = x^3 - 20$, continue. On cherche deux valeurs de signes opposés :

$$f(2) = 8 - 20 = -12 \qquad f(3) = 27 - 20 = 7$$

D'après le théorème des valeurs intermédiaires, il y a une solution dans $[2 ; 3]$.

**Étape 2, prévoir le nombre de tours.**

$$n \ge \log_2\left(\frac{3 - 2}{0{,}01}\right) = \log_2 100 \approx 6{,}64$$

Il faut donc **7 tours**.

**Étape 3, dérouler les tours.** À chaque tour, on calcule le milieu, le signe de $f(m)$, et on remplace la borne qui a le même signe que $f(m)$ :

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

Après 7 tours, la largeur vaut $\frac{1}{128} \approx 0{,}0078 < 0{,}01$ : la solution est entre 2,7109375 et 2,71875, soit $x \approx 2{,}71$.

**Étape 4, vérifier.** $\sqrt[3]{20} \approx 2{,}7144$ est bien dans l'intervalle final ✓. Et $2{,}71^3 \approx 19{,}90$, proche de 20.

```python run
def f(x):
    return x**3 - 20

a, b = 2.0, 3.0
tours = 0
while b - a > 0.01:
    m = (a + b) / 2
    if f(a) * f(m) <= 0:   # signes opposés : la solution est dans [a ; m]
        b = m
    else:                  # sinon elle est dans [m ; b]
        a = m
    tours = tours + 1
print(tours, "tours :", round(a, 3), "≤ x ≤", round(b, 3))
```

![La courbe f(x) = x³ − 20 sur [2 ; 3] et les milieux essayés : 2,5 (f négatif), 2,75 (positif), 2,625, 2,6875 (négatifs), 2,71875 (positif) ; ils se resserrent autour de la solution ≈ 2,714, où la courbe coupe l'axe](img/dicho-graphe-ex.svg)

**Sur le graphe.**

- **Courbe.** Celle de $f(x) = x^3 - 20$, qui coupe l'axe en $x \approx 2{,}714$.
- **Points numérotés.** Les milieux essayés, dans l'ordre : ils sautent d'un côté à l'autre de la solution, de plus en plus près.
- **Bornes.** Si $f(m) < 0$, la borne $a$ remonte ; si $f(m) > 0$, la borne $b$ descend.
- **Interprétation.** Dès le 5e tour, on ne distingue plus le point de la solution à l'œil.

**Étape 5, comparer.** La boucle à pas fixe de 0,01, partie de 2, aurait fait 72 tours pour arriver à 2,72. La dichotomie en a fait 7.

# Pièges classiques

> **Piège classique** : oublier la continuité. Une fonction qui saute (un seuil dans un programme, un capteur qui décroche) peut passer de −2 à +1 sans jamais valoir 0. La dichotomie encadre alors le saut et annonce une « solution » qui n'en est pas une.
>
> Avant de lancer, vérifier que $f$ est continue ; après, vérifier que $f$ est proche de 0 à la fin.

> **Piège n°2** : croire que la solution est unique. Le théorème garantit **au moins** une solution. Pour $f(x) = x^3 - x$ sur $[-2 ; 2]$, il y en a trois (−1, 0 et 1) : la dichotomie en trouve une seule, sans dire laquelle. Pour toutes les avoir, on découpe d'abord l'intervalle en morceaux où $f$ change une seule fois de signe.

> **Piège n°3** : tester `f(m) == 0`. En machine, les calculs sont arrondis : $f(m)$ ne vaut presque jamais 0 exactement, et la boucle ne s'arrêterait pas. On teste le **signe** du produit `f(a) * f(m)`, et on s'arrête sur la **largeur** de l'intervalle : `while b - a > 0.01`.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Combien de tours ?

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

**Données.** Un intervalle de départ de largeur 1 ; après $n$ tours, la largeur vaut $\frac{1}{2^n}$.

**On cherche.** Le plus petit entier $n$ tel que $\frac{1}{2^n} \leq 0{,}001$, puis tel que $\frac{1}{2^n} \leq 10^{-6}$.

**Raisonnement.** Démonstration directe : la stricte croissance de $\ln$ transforme chaque inégalité sur $2^n$ en inégalité sur $n$.

**Étape 1.** $\frac{1}{2^n} \leq 0{,}001$ équivaut à $2^n \geq 1000$. La fonction $\ln$ est strictement croissante sur $]0 ; +\infty[$, donc cette inégalité équivaut à $n \ln 2 \geq \ln 1000$, c'est-à-dire, puisque $\ln 2 > 0$ :

$$n \geq \frac{\ln 1000}{\ln 2}$$

La calculatrice donne la valeur approchée du quotient :

$$n \geq 9{,}97 \text{ (valeur arrondie)}$$

Le plus petit entier qui convient est $n = 10$.

**Étape 2.** De même, $2^n \geq 10^6$ équivaut à :

$$n \geq \frac{\ln 10^6}{\ln 2}$$

La calculatrice donne la valeur approchée du quotient :

$$n \geq 19{,}93 \text{ (valeur arrondie)}$$

Le plus petit entier qui convient est $n = 20$.

**Conclusion.** Il faut 10 tours pour une précision de 0,001 et 20 tours pour une précision de $10^{-6}$.

:::

```python run
import math
for eps in (0.001, 1e-6):
    n = 0
    while 1 / 2**n > eps:
        n = n + 1
    print("précision", eps, ":", n, "tours  (ln/ln 2 =", round(math.log(1 / eps) / math.log(2), 2), ")")
```

![La largeur de l'intervalle 1/2ⁿ en fonction du nombre de tours n, de 0 à 22, sur une échelle verticale logarithmique : elle descend en ligne droite ; elle passe sous 0,001 au 10e tour et sous 10⁻⁶ au 20e](img/dicho-graphe-ex1.svg)

**Sur le graphe.**

- **Axe vertical.** Il est gradué en puissances de 10 (échelle logarithmique).
- **Droite.** La largeur $1/2^n$ y descend en **ligne droite** : chaque tour la divise par le même nombre, 2.
- **Lectures.** $1/2^{10} \approx 0{,}00098 < 0{,}001$ et $1/2^{20} \approx 9{,}5 \times 10^{-7} < 10^{-6}$.
- **Interprétation.** Dix tours de plus gagnent trois décimales.

## Exercice 2 — Dichotomie contre pas fixe

On cherche la solution de $x^3 = 20$ dans $[2 ; 3]$.

1. Combien de tests fait, au pire, une boucle à pas fixe $\varepsilon$ ? Et la dichotomie ?
2. Comparer pour $\varepsilon = 0{,}01$ et pour $\varepsilon = 0{,}0001$.

**Solution**

1. **Au pire.** Le pas fixe peut devoir parcourir tout l'intervalle : $\frac{b - a}{\varepsilon} = \frac{1}{\varepsilon}$ tests. La dichotomie en fait $\log_2 \frac{1}{\varepsilon}$, arrondi au-dessus.

2. **Pour 0,01.** Pas fixe : au pire

   $$\frac{1}{0{,}01} = 100$$

   tests (ici 72, car la solution est vers 2,71). Dichotomie : 7 tours.

   **Pour 0,0001.** Pas fixe : au pire $10\,000$ tests. Dichotomie :

   $$\log_2 10\,000 \approx 13{,}3$$

   soit 14 tours. L'écart se creuse : de 100 contre 7 à 10 000 contre 14.

::: demonstration

**Données.** On cherche la solution de $x^3 = 20$ dans $[2 ; 3]$, intervalle de largeur 1.

**On cherche.** Le nombre de tests, au pire, du pas fixe et de la dichotomie pour $\varepsilon = 0{,}01$ et $\varepsilon = 0{,}0001$.

**Raisonnement.** Démonstration directe : on compte les tests au pire pour chaque méthode, puis on compare.

**Étape 1, pas fixe.** On teste $2$, $2 + \varepsilon$, $2 + 2\varepsilon$… : au pire, on parcourt tout l'intervalle, soit $\frac{1}{\varepsilon}$ tests, donc 100 tests pour $\varepsilon = 0{,}01$ et $10\,000$ tests pour $\varepsilon = 0{,}0001$.

**Étape 2, dichotomie.** Il faut le plus petit entier $n$ tel que $2^n \geq \frac{1}{\varepsilon}$, soit $n \geq \frac{\ln(1/\varepsilon)}{\ln 2}$. Pour $\varepsilon = 0{,}01$ :

$$\frac{\ln 100}{\ln 2} \approx 6{,}64$$

donc $n = 7$. Pour $\varepsilon = 0{,}0001$ :

$$\frac{\ln 10\,000}{\ln 2} \approx 13{,}29$$

donc $n = 14$.

**Conclusion.** Au pire, 100 tests contre 7 tours pour $\varepsilon = 0{,}01$, et 10 000 tests contre 14 tours pour $\varepsilon = 0{,}0001$.

:::

```python run
import math
for eps in (0.01, 0.0001):
    pas_fixe = round(1 / eps)
    dicho = math.ceil(math.log(1 / eps) / math.log(2))
    print("ε =", eps, ": pas fixe", pas_fixe, "tests, dichotomie", dicho, "tours")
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
- **Interprétation.** C'est pourquoi les logiciels ne cherchent jamais à pas fixe.

## Exercice 3 — Graduer la jauge d'une cuve (exercice pivot : maintenance)

**Énoncé.** La cuve d'huile de coupe d'une machine est un cylindre **couché** de rayon $R = 0{,}5$ m et de longueur $L = 2$ m. On veut placer sur la jauge le repère 1000 L, soit 1 m³, à 1 mm près. Le volume de liquide pour une hauteur $h$ (en m) vaut, d'après la géométrie du segment de disque :

$$V(h) = L\left[R^2 \arccos\left(\frac{R - h}{R}\right) - (R - h)\sqrt{2Rh - h^2}\right]$$

Ici, $\arccos u$ désigne l'angle, en radians, compris entre 0 et $\pi$, dont le cosinus vaut $u$ : la calculatrice le donne (touche Arccos). Cette formule ne se remonte pas pour trouver $h$. On admet que $V$ est continue et strictement croissante sur $[0 ; 1]$ : plus on remplit, plus le volume augmente.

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
   | 1 | 0,75 | +0,264 | $[0{,}5 ; 0{,}75]$ |
   | 2 | 0,625 | +0,033 | $[0{,}5 ; 0{,}625]$ |
   | 3 | 0,5625 | −0,090 | $[0{,}5625 ; 0{,}625]$ |
   | 4 | 0,59375 | −0,028 | $[0{,}59375 ; 0{,}625]$ |
   | 5 | 0,609375 | +0,002 | $[0{,}59375 ; 0{,}609375]$ |
   | 6 | 0,601563 | −0,013 | $[0{,}601563 ; 0{,}609375]$ |
   | 7 | 0,605469 | −0,005 | $[0{,}605469 ; 0{,}609375]$ |
   | 8 | 0,607422 | −0,001 | $[0{,}607422 ; 0{,}609375]$ |
   | 9 | 0,608398 | +0,0005 | $[0{,}607422 ; 0{,}608398]$ |

   Dans ce tableau, les milieux et les bornes sont arrondis au millionième, et les valeurs de $f(m)$ arrondies.

   La hauteur est entre ≈ 607,4 et ≈ 608,4 mm (valeurs exactes : 607,421875 et 608,3984375 mm). **Décision** : le repère 1000 L se place à **608 mm** du fond.

   ```python run
   import math
   R, L = 0.5, 2.0
   def V(h):
       return L * (R**2 * math.acos((R - h) / R) - (R - h) * math.sqrt(2*R*h - h*h))
   a, b = 0.5, 1.0
   while b - a > 0.001:
       m = (a + b) / 2
       if (V(a) - 1) * (V(m) - 1) <= 0:
           b = m
       else:
           a = m
   print(f"h entre {a*1000:.1f} et {b*1000:.1f} mm")
   ```

::: demonstration

**Données.** $V(h) = L\left[R^2 \arccos\left(\frac{R - h}{R}\right) - (R - h)\sqrt{2Rh - h^2}\right]$ avec $R = 0{,}5$ m et $L = 2$ m ; $V$ est continue et strictement croissante sur $[0 ; 1]$.

**On cherche.** La hauteur $h$ telle que $V(h) = 1$ m³, à 0,001 m près.

**Raisonnement.** Démonstration directe : le théorème des valeurs intermédiaires garantit une solution unique, puis la dichotomie l'encadre.

**Étape 1.** On pose $f(h) = V(h) - 1$. Pour $h = 0{,}5$, $\arccos 0 = \frac{\pi}{2}$ et le second terme est nul :

$$V(0{,}5) = 2 \times 0{,}25 \times \frac{\pi}{2} \approx 0{,}785$$

Pour $h = 1$, $\arccos(-1) = \pi$ et le second terme est nul :

$$V(1) = 2 \times 0{,}25 \times \pi \approx 1{,}571$$

donc $f(0{,}5) < 0$ et $f(1) > 0$.

**Étape 2.** $f$ est continue et strictement croissante sur $[0{,}5 ; 1]$ : d'après le théorème des valeurs intermédiaires, l'équation $f(h) = 0$ a une unique solution dans cet intervalle.

**Étape 3.** Il faut $\frac{0{,}5}{2^n} \leq 0{,}001$, soit $2^n \geq 500$, donc :

$$n \geq \frac{\ln 500}{\ln 2} \approx 8{,}97$$

soit $n = 9$ tours.

**Étape 4.** Les 9 tours (tableau) laissent l'intervalle $[0{,}607421875 ; 0{,}6083984375]$, soit environ $[0{,}607422 ; 0{,}608398]$, de largeur inférieure à 0,001.

**Conclusion.** La hauteur cherchée vaut environ 0,608 m : le repère 1000 L se place à 608 mm du fond.

:::

```python run
import math
R, L = 0.5, 2.0
def V(h):
    return L * (R**2 * math.acos((R - h) / R) - (R - h) * math.sqrt(2*R*h - h*h))
print("V(0,5) =", round(V(0.5), 3), "  V(1) =", round(V(1), 3))
a, b = 0.5, 1.0
for tour in range(1, 10):
    m = (a + b) / 2
    print(tour, round(m, 6), round(V(m) - 1, 4))
    if (V(a) - 1) * (V(m) - 1) <= 0:
        b = m
    else:
        a = m
print("h entre", round(a, 6), "et", round(b, 6), "m")
```

![La courbe exacte du volume V(h) pour h de 0 à 1 m, en S ; la ligne 1 m³ la coupe en h ≈ 0,608 m ; V(0,5) ≈ 0,785 et V(1) ≈ 1,571](img/dicho-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe en S.** Le volume monte lentement près du fond et du sommet, où la cuve est étroite, et vite au milieu, où elle est large.
- **Ligne de 1 m³.** Elle coupe la courbe en $h \approx 0{,}608$ m, la valeur trouvée par la dichotomie.
- **Parts.** $1/1{,}571 \approx 0{,}64$ du volume, mais $0{,}608/1 \approx 0{,}61$ de la hauteur.
- **Interprétation.** On ne peut pas graduer la jauge en parts égales.

**Quand une formule ne se remonte pas, on ne la remonte pas : on encadre la réponse, et on sait d'avance combien de tours il faut pour la précision voulue.**

# Ce qu'il faut retenir

- Théorème des valeurs intermédiaires : continuité et signes opposés garantissent une solution :
  - $\boldsymbol{f(a) \times f(b) < 0}$
- Dichotomie : couper en deux, tester le signe, garder la bonne moitié.
- Précision garantie et nombre de tours connu d'avance :
  - $\boldsymbol{\text{largeur} = \dfrac{b - a}{2^n}}$
  - $\boldsymbol{n \ge \log_2\left(\dfrac{b - a}{\varepsilon}\right)}$
- Ne jamais tester `f(m) == 0` : tester les signes et la largeur.
- Image mentale : chercher un mot dans le dictionnaire, en ouvrant au milieu.
- En GMP : jauges de cuves, réglages par essais, calculs itératifs des logiciels.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Prouver qu'une solution existe | continuité + $f(a)f(b) < 0$ | Les formules, exemple travaillé |
| Prévoir le nombre de tours | $n \ge \log_2\frac{b - a}{\varepsilon}$ | Exercice 1 |
| Programmer la recherche | `while b - a > eps`, test `f(a) * f(m) <= 0` | Exemple travaillé |
| Comparer deux stratégies de recherche | $\frac{1}{\varepsilon}$ contre $\log_2\frac{1}{\varepsilon}$ | Exercice 2 |
| Résoudre une formule non inversible | encadrer, puis dichotomie | Exercice 3 |

# Ressources et liens

- [Vidéo — Exo7 (Université de Lille) : Zéros des fonctions, partie 2 : méthode de la sécante](https://pod.univ-lille.fr/exo7/video/1667-zeros-des-fonctions-partie-2-methode-de-la-secante/)
- [YouTube — théorème des valeurs intermédiaires, terminale](https://www.youtube.com/results?search_query=th%C3%A9or%C3%A8me+des+valeurs+interm%C3%A9diaires+terminale)
- [YouTube — algorithme de dichotomie en Python](https://www.youtube.com/results?search_query=algorithme+dichotomie+python+terminale)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
