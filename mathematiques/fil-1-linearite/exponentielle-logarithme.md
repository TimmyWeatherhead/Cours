---
id: Timmy-MAT-LIN-ELOG-001
titre: Exponentielle et logarithme
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, exponentielle, logarithme, décroissance, demi-vie, refroidissement]
metiers: [Méthodes, Maintenance, Qualité, Conception mécanique et calcul]
ordre: 6
resume: L'exponentielle prolonge en continu la suite qu'on multiplie à chaque étape ; le logarithme retrouve le temps. Refroidissement, fuite, usure d'outil et arrêt d'un chariot suivent ces deux fonctions.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Vient de** : [suites et limites](suites-limites.md), [dérivation](derivation-vitesse.md) · **Sert à** : [intégrales](integrales.md), [formules d'addition et complexes](../fil-3-trigonometrie/formules-addition.md) (fil 3), [équations différentielles](equations-differentielles.md), [fiabilité](../fil-4-statistiques/fiabilite.md) (fil 4)

> **Programme officiel** · Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · fonction logarithme népérien : définition comme réciproque de l'exponentielle, relation fonctionnelle, dérivée, variations, limites ; équations et inéquations · la fonction exponentielle (définition, relation fonctionnelle, dérivée de t ↦ e^(at)) est au programme de spécialité de première (BO n° 14 du 2 avril 2026)

**À la fin de ce cours, vous saurez :**

- décrire une grandeur qui évolue en continu (exercices 1, 3 et 6) ;
- calculer avec $e^x$ et $\ln x$ (exercices 2 et 5) ;
- trouver le temps nécessaire pour atteindre une valeur (exercices 1, 2, 3, 6 et 7) ;
- dériver une fonction qui contient une exponentielle (exercices 4 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Du « par bonds » au « en continu »

Posez un café brûlant sur la table. Il refroidit vite au début, puis de plus en plus lentement, jusqu'à la température de la pièce. Sa température ne saute pas d'une valeur à l'autre : elle change **à chaque instant**.

Une suite géométrique, elle, avance **par bonds** : une cadence multipliée par 1,08 à chaque heure pile, par exemple. Pour le café, une pièce sortie du four ou un réservoir qui fuit, l'escalier devient une courbe lisse.

<!-- zone-niveau exponentielle-continue : Seconde → Terminale -->
::: niveau Seconde
Chaque heure, on multiplie par 1,08 : après $n$ heures, le coefficient multiplicateur est $1{,}08^n$. Pour un temps quelconque $t$, 2 h comme 2 h 17 min, on calcule $e^{0{,}077\,t}$, avec $e \approx 2{,}718$. Aux heures entières, on retrouve les mêmes valeurs :

$$t = 1 : e^{0{,}077} \approx 1{,}08 \qquad t = 2 : e^{0{,}154} \approx 1{,}166 \approx 1{,}08^2$$

:::

::: niveau Première
La suite géométrique $u_n = 1{,}08^n$ n'est définie que pour $n$ entier. On choisit $k$ tel que $e^k = 1{,}08$, soit $k \approx 0{,}077$ (calculatrice). Alors $1{,}08^n = (e^k)^n = e^{kn}$. La fonction **exponentielle** prolonge la suite : $t \mapsto e^{0{,}077\,t}$ est définie pour tout réel $t$, 2 h comme 2 h 17 min.
:::

::: niveau Terminale
La fonction **exponentielle** est cette courbe lisse. Le facteur $1{,}08^n$ par heure devient $e^{k t}$ avec $k = \ln 1{,}08 \approx 0{,}077$, où $t$ peut prendre n'importe quelle valeur, 2 h comme 2 h 17 min. Aux heures entières, les deux donnent exactement la même chose ; entre elles, l'exponentielle remplit les marches.
:::

::: facile
Une suite géométrique change par bonds, comme un escalier.
Une pièce chaude refroidit à chaque instant.
Sa température suit une courbe lisse.
Cette courbe lisse est la fonction **exponentielle**.
Elle remplit les marches de l'escalier.
:::

## La fonction égale à sa propre dérivée

<!-- zone-niveau definition-exponentielle : Seconde → Terminale -->
::: niveau Seconde
Le nombre $e \approx 2{,}718$ sert de base, comme 2 dans $2^n$ ou 10 dans $10^n$. On écrit $e^x$, et $x$ peut être n'importe quel réel. La courbe passe par les points $(0 \,;\, 1)$ et $(1 \,;\, e)$. Plus elle est haute, plus elle monte vite : la croissance est proportionnelle à ce qu'on a déjà.
:::

::: niveau Première
La **fonction exponentielle**, notée $\exp$, est l'**unique fonction dérivable sur $\mathbb{R}$ telle que $f' = f$ et $f(0) = 1$**. On note $e = \exp(1) \approx 2{,}718$ et $\exp(x) = e^x$.

- **Pente = valeur.** Le nombre dérivé en $x$ est égal à l'image : $\exp'(0) = \exp(0) = 1$ et $\exp'(1) = \exp(1) = e$.
- **Sens.** Plus la courbe est haute, plus elle monte vite : la croissance est proportionnelle à ce qu'on a déjà.
:::

::: niveau Terminale
Le nombre $e \approx 2{,}718$ n'est pas choisi au hasard. La **fonction exponentielle**, notée $\exp$, est définie en première comme l'**unique fonction dérivable sur $\mathbb{R}$ telle que $f' = f$ et $f(0) = 1$** ; on note $e = \exp(1)$ et $\exp(x) = e^x$.

- **Pente = valeur.** Le coefficient directeur de la tangente en chaque point est égal à la valeur : en $x = 0$, $\exp(0) = \exp'(0) = 1$ ; en $x = 1$, $\exp(1) = \exp'(1) = e$.
- **Sens.** Plus elle est haute, plus elle monte vite : c'est la traduction exacte de « la croissance est proportionnelle à ce qu'on a déjà ».
:::

::: facile
La fonction exponentielle s'écrit $\exp$ ou $e^x$.
Sa dérivée est égale à elle-même.
En chaque point, la pente est égale à la valeur.
Plus la courbe est haute, plus elle monte vite.
Le nombre $e$ vaut environ 2,718.
:::

## Le logarithme, machine à retrouver le temps

L'exponentielle répond à « combien au bout du temps $t$ ? ». La question inverse est aussi fréquente à l'atelier : « **au bout de combien de temps** la pièce sera-t-elle à 100 °C ? ».

<!-- zone-niveau definition-logarithme : Seconde → Terminale -->
::: niveau Seconde
On cherche $x$ tel que $e^x = y$ : c'est l'**antécédent** de $y$ par la fonction exponentielle. La courbe monte toujours et prend toutes les valeurs strictement positives, donc chaque $y > 0$ a un seul antécédent, noté $\ln y$. Par exemple, $e^x = 2$ donne $x = \ln 2 \approx 0{,}693$. La courbe de $\ln$ est la symétrique de celle de $\exp$ par rapport à la droite $y = x$.
:::

::: niveau Première
La fonction $\exp$ est strictement croissante, car $\exp' = \exp > 0$. On admet qu'elle prend toutes les valeurs strictement positives. Donc, pour $y > 0$, l'équation $e^x = y$ a une unique solution, notée $x = \ln y$ : le **logarithme népérien**, étudié en terminale. Par exemple, $\ln 2 \approx 0{,}693$ car $e^{0{,}693} \approx 2$.
:::

::: niveau Terminale
Le **logarithme népérien** $\ln$ est la machine inverse (sa **fonction réciproque**, au programme de terminale) : pour tout réel $y > 0$, l'équation $e^x = y$ a une unique solution, notée $x = \ln y$. Les courbes de $\exp$ et de $\ln$ sont symétriques par rapport à la droite $y = x$.
:::

```mermaid
flowchart TB
    S["Suite géométrique :<br/>× q à chaque bond"] --> E["Exponentielle :<br/>y₀ · eᵏᵗ en continu"]
    E --> D["Dérivée :<br/>(eᵏᵗ)′ = k · eᵏᵗ"]
    E --> L["Logarithme :<br/>retrouver le temps t"]
    L --> T["t = ln(y / y₀) / k"]
```

> **À retenir** : $e^{a+b} = e^a \times e^b$ : l'exponentielle **transforme les additions en multiplications** (ajouter du temps, c'est multiplier la grandeur). Le logarithme fait l'inverse : il transforme les multiplications en additions, et il **retrouve le temps**.

::: facile
L'exponentielle donne la valeur au bout d'un temps.
Parfois, on cherche le **temps** pour atteindre une valeur.
On utilise alors le **logarithme** $\ln$.
Le logarithme fait l'inverse de l'exponentielle.
:::

# Les formules

## Propriétés de l'exponentielle

$$e^0 = 1$$

L'exponentielle transforme une somme en produit :

$$e^{a+b} = e^a \times e^b$$

Elle est égale à sa dérivée. Avec un taux $k$ dans l'exposant, ce taux passe devant :

$$\left(e^{x}\right)' = e^{x} \qquad \left(e^{kt}\right)' = k\,e^{kt}$$

- $e$ : un nombre fixe, environ 2,718 ;
- $a$, $b$, $x$, $t$ : des réels quelconques ;
- $k$ : le taux, un réel fixe.

Par exemple, $e^2 \times e^3 = e^5$ et $\left(e^{4t}\right)' = 4\,e^{4t}$.

L'exponentielle est toujours strictement positive et croissante. Avec un $k$ négatif, $e^{kt}$ décroît vers 0 sans jamais l'atteindre.

::: demonstration Du produit à la dérivée

**Données.** $\exp$ est l'unique fonction dérivable égale à sa dérivée et qui vaut 1 en 0. Elle est strictement positive (admis).

**On cherche.** Les formules $e^{a+b} = e^a \times e^b$ et $\left(e^{kt}\right)' = k\,e^{kt}$.

**Raisonnement.** Démonstration directe : on construit une fonction qui a les deux propriétés de $\exp$ ; c'est donc $\exp$.

**Étape 1, la somme.** On fixe $b$ et on pose $h(x) = \dfrac{e^{x+b}}{e^b}$ :

:::: calcul La fonction h est l'exponentielle
- [3] La dérivée de $x \mapsto e^{x+b}$ est $e^{x+b}$, car $x + b$ a pour pente 1 :

  $$h'(x) = \frac{e^{x+b}}{e^b} = h(x)$$

- [4] En 0, la valeur est la bonne :

  $$h(0) = \frac{e^b}{e^b} = 1$$

- [1] Une seule fonction vérifie cela, donc $h(x) = e^x$. Pour $x = a$ :

  $$e^{a+b} = e^a \times e^b$$

::::

**Étape 2, la dérivée.** La dérivée de $t \mapsto f(kt)$ est $k\,f'(kt)$ :

:::: calcul Le taux passe devant
- [3] On prend $f = \exp$ :

  $$\left(e^{kt}\right)' = k\,\exp'(kt)$$

- [4] L'exponentielle est sa propre dérivée : $\exp' = \exp$.
- [1] On remplace :

  $$\left(e^{kt}\right)' = k\,e^{kt}$$

::::

**Conclusion.** Pour tous réels, $e^{a+b} = e^a \times e^b$ et $\left(e^{kt}\right)' = k\,e^{kt}$.

**Source.** [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021, partie « Fonction exponentielle »](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf)

:::

**Ce que cela représente.**

- **Données.** Panneau 1 : les points de la suite $1{,}08^n$ et la courbe $e^{0{,}077\,t}$. Panneau 2 : la courbe $e^x$ et ses tangentes en $x = 0$ et $x = 1$.
- **Méthode.** On écrit $1{,}08 = e^{\ln 1{,}08}$, donc $1{,}08^n = e^{n \ln 1{,}08}$ avec $\ln 1{,}08 \approx 0{,}077$.
- **Résultat.** La courbe passe par les points de la suite ; les tangentes ont pour pentes $\exp'(0) = 1$ et $\exp'(1) = e \approx 2{,}72$.
- **Interprétation.** La courbe lisse « remplit » l'escalier, et en chaque point la pente est égale à la hauteur.

![1. La suite 1,08ⁿ en escalier (n de 0 à 9) et la courbe lisse e^(0,077 t) qui passe par tous ses points. 2. La courbe eˣ avec sa tangente en 0 (pente 1) et en 1 (pente e ≈ 2,72) : en chaque point, la pente est égale à la valeur](img/expo-continu.svg)

## Le logarithme népérien

Pour $x > 0$, $\ln x$ est le nombre dont l'exponentielle vaut $x$ :

$$e^{\ln x} = x \qquad \ln\left(e^{x}\right) = x$$

Deux valeurs sont à connaître :

$$\ln 1 = 0 \qquad \ln e = 1$$

Le logarithme transforme un produit en somme, et une puissance en produit :

$$\ln(a\,b) = \ln a + \ln b \qquad \ln\left(a^n\right) = n \ln a$$

- $a$, $b$, $x$ : des nombres **strictement positifs** ;
- $n$ : un entier ; on admet que la formule reste vraie pour tout exposant réel (exercice 5).

Par exemple, $\ln 6 = \ln 2 + \ln 3$ et $\ln 8 = \ln\left(2^3\right) = 3 \ln 2$.

$\ln x$ est négatif pour $0 < x < 1$, positif pour $x > 1$.

::: demonstration Le logarithme d'un produit et d'une puissance

**Données.** Deux réels $a > 0$ et $b > 0$, un entier $n \ge 0$. Le nombre $\ln a$ est l'unique réel $x$ tel que $e^x = a$.

**On cherche.** Les formules de $\ln(a\,b)$ et de $\ln\left(a^n\right)$.

**Raisonnement.** Démonstration directe : on écrit $a$ et $b$ comme des exponentielles.

:::: calcul Des exponentielles aux logarithmes
- [3] On pose $x = \ln a$ et $y = \ln b$, donc $a = e^x$ et $b = e^y$ :

  $$a\,b = e^x \times e^y = e^{x+y}$$

- [4] On applique $\ln$, avec $\ln\left(e^{x+y}\right) = x + y$ :

  $$\ln(a\,b) = x + y = \ln a + \ln b$$

- [1] La puissance $a^n$ est un produit de $n$ facteurs égaux à $a$ ; chacun ajoute $\ln a$ :

  $$\ln\left(a^n\right) = n \ln a$$

::::

**Conclusion.** Pour $a > 0$ et $b > 0$, $\ln(a\,b) = \ln a + \ln b$ et $\ln\left(a^n\right) = n \ln a$.

**Source.** [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021, partie « Fonction logarithme »](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf)

:::

La dérivée de $\ln$ est la fonction inverse. Elle est positive, donc $\ln$ est croissante et **conserve l'ordre** :

$$\ln'(x) = \frac{1}{x} \qquad (x > 0)$$

::: demonstration La dérivée du logarithme

**Données.** Pour $x > 0$, $e^{\ln x} = x$. On admet que $\ln$ est dérivable.

**On cherche.** $\ln'(x)$.

**Raisonnement.** Démonstration directe : on dérive les deux membres de l'égalité.

:::: calcul Dériver l'égalité
- [3] La dérivée de $e^{u}$ est $u'\,e^{u}$, ici avec $u = \ln x$ ; la dérivée de $x$ est 1 :

  $$\ln'(x) \times e^{\ln x} = 1$$

- [4] On remplace $e^{\ln x}$ par $x$ :

  $$\ln'(x) \times x = 1$$

- [1] On divise par $x$, qui n'est pas nul :

  $$\ln'(x) = \frac{1}{x}$$

::::

**Conclusion.** Pour $x > 0$, $\ln'(x) = \dfrac{1}{x}$.

**Source.** [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021, partie « Fonction logarithme »](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf)

:::

**Ce que cela représente.**

- **Données.** Les courbes de $e^x$ et de $\ln x$, et la droite $y = x$.
- **Méthode.** Si $e^a = b$, alors $\ln b = a$ : le point $(a \,; b)$ devient $(b \,; a)$, son reflet dans la droite $y = x$.
- **Résultat.** $(0 \,; 1)$ devient $(1 \,; 0)$, car $\ln 1 = 0$ ; $(1 \,; e)$ devient $(e \,; 1)$, car $\ln e = 1$.
- **Interprétation.** Lire $\ln 10 \approx 2{,}30$, c'est lire à l'envers sur l'exponentielle le temps qu'il faut pour monter à 10.

![Les courbes eˣ et ln x, symétriques par rapport à la droite y = x ; les points (0 ; 1) et (1 ; 0), (1 ; e) et (e ; 1) se correspondent ; ln x est négatif entre 0 et 1](img/expo-ln.svg)

## Le modèle continu et le temps pour atteindre une valeur

Une grandeur varie à une vitesse proportionnelle à sa valeur : $y' = k\,y$. Elle suit alors une exponentielle :

$$y(t) = y_0\,e^{k t}$$

- $y_0$ : la valeur au départ, non nulle ;
- $k$ : le taux continu, en « par minute » ou « par heure » ; positif, la grandeur croît ; négatif, elle décroît ;
- $t$ : le temps écoulé.

Pour trouver l'instant où $y$ atteint une valeur donnée, on prend le logarithme :

$$t = \frac{1}{k}\,\ln\frac{y}{y_0}$$

Pour une décroissance, la **demi-vie** est le temps au bout duquel la grandeur est divisée par 2 :

$$t_{1/2} = \frac{\ln 2}{|k|}$$

Par exemple, avec $k = 0{,}1$ par heure, une grandeur triple en $(\ln 3)/0{,}1 \approx 11$ h.

::: demonstration Le modèle, le temps et la demi-vie

**Données.** Une fonction $y$ telle que $y' = k\,y$ et $y(0) = y_0$, avec $k \neq 0$ et $y_0 \neq 0$.

**On cherche.** $y(t)$, puis l'instant où $y$ prend une valeur donnée, puis la demi-vie.

**Raisonnement.** Démonstration directe : on montre que $y(t)\,e^{-kt}$ est constante, puis on applique $\ln$.

**Étape 1, la forme de la solution.** On pose $g(t) = y(t)\,e^{-kt}$ :

:::: calcul Une fonction constante
- [3] On dérive le produit, avec $(uv)' = u'v + uv'$ :

  $$g'(t) = y'(t)\,e^{-kt} - k\,y(t)\,e^{-kt}$$

- [4] On remplace $y'(t)$ par $k\,y(t)$ : les deux termes se compensent, $g'(t) = 0$. La fonction $g$ est constante :

  $$g(t) = g(0) = y_0$$

- [1] On multiplie par $e^{kt}$ :

  $$y(t) = y_0\,e^{kt}$$

::::

**Étape 2, le temps.** On part de $y = y_0\,e^{kt}$ :

:::: calcul Du rapport au temps
- [3] On divise par $y_0$, puis on applique $\ln$ :

  $$\ln\frac{y}{y_0} = k\,t$$

- [4] $k$ n'est pas nul, car la grandeur varie : on peut diviser par $k$.
- [1] On obtient le temps :

  $$t = \frac{1}{k}\,\ln\frac{y}{y_0}$$

::::

**Étape 3, la demi-vie.** Pour $k < 0$ et $y = \dfrac{y_0}{2}$, on a $\ln\dfrac{1}{2} = -\ln 2$ et $-k = |k|$. Donc $t_{1/2} = \dfrac{\ln 2}{|k|}$.

**Conclusion.** $y(t) = y_0\,e^{kt}$, $t = \dfrac{1}{k}\,\ln\dfrac{y}{y_0}$ et $t_{1/2} = \dfrac{\ln 2}{|k|}$, dans l'unité de temps de $k$.

**Source.** [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021, parties « Fonction exponentielle » et « Primitives, équations différentielles »](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf)

:::

**Ce que cela représente.**

- **Données.** Une décroissance $100\,e^{-0{,}02\,t}$, avec $k = -0{,}02$ par minute.
- **Méthode.** On applique la formule de la demi-vie :

  $$t_{1/2} = \frac{\ln 2}{|k|} = \frac{\ln 2}{0{,}02} \approx 34{,}7 \text{ min}$$

- **Résultat.** On lit 50 à 34,7 min, 25 à $2\,t_{1/2} = 2 \ln 2 / 0{,}02 \approx 69{,}3$ min, 12,5 à $3\,t_{1/2} \approx 104$ min (dessin).
- **Interprétation.** Chaque demi-vie divise par deux, **quel que soit le point de départ** : c'est la marque d'une exponentielle.

![Décroissance 100 × e^(−0,02 t) : 50 à 34,7 min, 25 à 69,3 min, 12,5 à 104 min ; chaque demi-vie de 34,7 min divise la valeur par deux](img/expo-demivie.svg)

## Le refroidissement

Une pièce chaude dans un atelier à $T_a$ refroidit jusqu'à $T_a$, et pas jusqu'à 0 °C. L'**écart** avec l'air ambiant décroît en exponentielle :

$$T(t) = T_a + (T_0 - T_a)\,e^{-k t}$$

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $T_0$ | température au départ | 800 °C en sortie de four |
| $T_a$ | température d'équilibre | 20 °C, l'air de l'atelier |
| $k$ | taux continu, positif ici, en 1/min ou 1/h | 0,02 par minute |
| $t_{1/2}$ | demi-vie | 34,7 min pour diviser l'écart par 2 |

Par exemple, un café à 80 °C dans une pièce à 20 °C a un écart de 60 °C. Quand l'écart est divisé par 2, le café est à $20 + 30 = 50$ °C.

::: demonstration La loi du refroidissement

**Données.** La température baisse d'autant plus vite que l'écart est grand : $T'(t) = -k\,(T(t) - T_a)$, avec $k > 0$ et $T(0) = T_0$.

**On cherche.** $T(t)$ et sa limite.

**Raisonnement.** Démonstration directe : l'écart à l'air ambiant suit le modèle continu de la partie précédente.

:::: calcul L'écart à l'air ambiant
- [3] On pose $E(t) = T(t) - T_a$. Comme $T_a$ est constante :

  $$E'(t) = T'(t) = -k\,E(t)$$

- [4] C'est l'équation $y' = k\,y$ avec le taux $-k$, et $E(0) = T_0 - T_a$ :

  $$E(t) = (T_0 - T_a)\,e^{-kt}$$

- [1] On ajoute $T_a$ :

  $$T(t) = T_a + (T_0 - T_a)\,e^{-kt}$$

::::

Comme $k > 0$, $e^{-kt}$ tend vers 0 : $T(t)$ tend vers $T_a$.

**Conclusion.** $T(t) = T_a + (T_0 - T_a)\,e^{-kt}$, en °C, et la pièce finit à la température de l'air.

**Source.** [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021, partie « Primitives, équations différentielles »](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf)

:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Suites géométriques :<br/>× q par bonds"] --> E["Exponentielle :<br/>eᵏᵗ en continu"]
    D["Dérivation"] --> E
    E --> I["Intégrales :<br/>aire sous eᵏᵗ"]
    E --> C["Complexes :<br/>eⁱᶿ fait tourner (fil 3)"]
    E --> Q["Équations différentielles :<br/>y′ = k · y"]
    E --> F["Fiabilité :<br/>R(t) = e^(−λt) (fil 4)"]
```

Le chapitre [suites](suites-limites.md) multipliait par $q$ à chaque étape ; l'exponentielle le fait à chaque instant. Sa propriété $(e^{kt})' = k\,e^{kt}$ dit que sa vitesse de variation est proportionnelle à sa valeur. C'est l'équation $y' = k\,y$, la plus simple des [équations différentielles](equations-differentielles.md). Elle décrit un refroidissement ou la charge d'un condensateur.

Avec un exposant imaginaire, $e^{i\theta}$ fait tourner les [nombres complexes](../fil-3-trigonometrie/formules-addition.md) ; et la loi de survie d'un composant sans usure, $R(t) = e^{-\lambda t}$, est au cœur de la [fiabilité](../fil-4-statistiques/fiabilite.md).

# Exemple travaillé

**Refroidissement en sortie de four.** Une pièce sort du four à 800 °C dans un atelier à 20 °C. Sa température suit (°C, $t$ en minutes) :

$$T(t) = 20 + 780\,e^{-0{,}02\,t}$$

**Étape 1, lire le modèle.** $T_a = 20$ °C, écart initial $780$ °C, $k = 0{,}02$ par minute. L'écart est divisé par 2 toutes les

$$\frac{\ln 2}{0{,}02} \approx 34{,}7\text{ min}$$

**Étape 2, température après 1 h.**

$$T(60) = 20 + 780\,e^{-1{,}2} \approx 20 + 780 \times 0{,}301 \approx 255 \text{ °C}$$

**Étape 3, quand atteint-elle 100 °C ?** On isole l'exponentielle, puis on prend le logarithme :

$$780\,e^{-0{,}02\,t} = 80$$

$$e^{-0{,}02\,t} = \frac{80}{780}$$

$$-0{,}02\,t = \ln\frac{80}{780}$$

$$t = \frac{\ln 9{,}75}{0{,}02} \approx \frac{2{,}277}{0{,}02} \approx 114 \text{ min}$$

**Étape 4, vérifier.** $T(114) = 20 + 780\,e^{-2{,}28} \approx 20 + 780 \times 0{,}102 \approx 100$ ✓.

![1. La courbe T(t) = 20 + 780 e^(−0,02 t) pour t de 0 à 240 min, qui tend vers 20 °C ; points (60 ; 255) et (114 ; 100). 2. Le logarithme de l'écart, ln(T − 20) = 6,66 − 0,02 t, est une droite de pente −0,02 : 6,66 au départ, 4,38 quand T = 100 °C](img/expo-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** La température chute vite au début (l'écart est grand, donc la pente aussi), puis de plus en plus lentement, vers l'asymptote de 20 °C.
- **Lectures.** $T(60) = 20 + 780\,e^{-1{,}2} \approx 255$ °C ; $T = 100$ °C à 114 min.
- **Panneau 2.** Le **logarithme de l'écart**, $\ln(T - 20) = \ln 780 - 0{,}02\,t$, est une **droite** de pente $-0{,}02$, de $\ln 780 \approx 6{,}66$ à $\ln 80 \approx 4{,}38$.
- **Interprétation.** C'est ainsi qu'on vérifie, sur des mesures réelles, qu'un refroidissement est exponentiel, et qu'on trouve $k$ par une [droite des moindres carrés](../fil-5-algorithmique/moindres-carres.md).

# Pièges classiques

> **Piège classique** : mal saisir l'exposant.
>
> - **Copie fautive.** À la calculatrice, pour $e^{-0{,}02 \times 60}$ : « exp(−0,02) × 60 = 58,8 ».
> - **Diagnostic.** L'exposant est **tout** le produit $-0{,}02 \times 60 = -1{,}2$.
> - **Correction.** On met des parenthèses, en Python aussi : `exp(-0.02 * 60)`, qui vaut environ 0,301.

> **Piège n°2** : oublier la température ambiante.
>
> - **Copie fautive.** « La pièce sort à 800 °C, donc $T(t) = 800\,e^{-0{,}02t}$. »
> - **Diagnostic.** La pièce descendrait vers 0 °C dans un atelier à 20 °C.
> - **Correction.** L'écart à l'air ambiant décroît : $T(t) = 20 + 780\,e^{-0{,}02t}$.

> **Piège n°3** : inventer des règles pour $\ln$.
>
> - **Copie fautive.** « $\ln(2 + 3) = \ln 2 + \ln 3$. »
> - **Diagnostic.** $\ln 5 \approx 1{,}609$, mais $\ln 2 + \ln 3 \approx 1{,}792$.
> - **Correction.** $\ln 2 + \ln 3 = \ln(2 \times 3) = \ln 6$. Le logarithme d'une somme ne se simplifie pas.

> **Piège n°4** : garder le sens de l'inégalité.
>
> - **Copie fautive.** « $-0{,}1\,t < -\ln 4$, donc $t < 10 \ln 4$. »
> - **Diagnostic.** On a divisé par $-0{,}1$, un nombre négatif : le sens change.
> - **Correction.** $t > 10 \ln 4$. On vérifie avec une valeur : $e^{-0{,}1 \times 20} \approx 0{,}135$, bien inférieur à 0,25.

> **Piège n°5** : oublier le taux en dérivant.
>
> - **Copie fautive.** « La dérivée de $e^{-0{,}5t}$ est $e^{-0{,}5t}$. »
> - **Diagnostic.** Cette fonction décroît, donc sa dérivée est négative.
> - **Correction.** Le taux passe devant : $\left(e^{-0{,}5t}\right)' = -0{,}5\,e^{-0{,}5t}$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Temps de doublement

**Difficulté : 1/5**

Une cadence croît au taux continu de 8 % par heure : $P(t) = P_0\,e^{0{,}08\,t}$.

1. Au bout de combien de temps la cadence a-t-elle doublé ?
2. Comparer avec la croissance par bonds $P_0 \times 1{,}08^n$ du chapitre [suites](suites-limites.md).

**Solution**

1. **On cherche $t$ tel que $e^{0{,}08\,t} = 2$.**

   $$0{,}08\,t = \ln 2$$

   $$t = \frac{\ln 2}{0{,}08} \approx \frac{0{,}693}{0{,}08} \approx 8{,}66 \text{ h}$$

2. **Par bonds**, on cherche $n$ tel que $1{,}08^n = 2$ :

   $$n = \frac{\ln 2}{\ln 1{,}08} \approx \frac{0{,}693}{0{,}077} \approx 9{,}0 \text{ h}$$

   Le doublement continu est un peu plus rapide : 8 % appliqués à chaque instant rapportent un peu plus que 8 % appliqués une fois par heure ($e^{0{,}08} \approx 1{,}0833$, soit +8,33 % par heure).

::: demonstration

**Données.** $P(t) = P_0\,e^{kt}$ en continu, avec $k = 0{,}08$ ; $P_0 \times q^n$ par bonds, avec $q = 1{,}08$.

**On cherche.** Les temps de doublement des deux modèles.

**Raisonnement.** Démonstration directe : dans chaque modèle, le logarithme fait descendre l'exposant.

:::: calcul Les deux équations
- [3] En continu, on divise $P_0\,e^{kt} = 2P_0$ par $P_0$, non nul, puis on applique $\ln$ :

  $$k\,t = \ln 2$$

- [4] Par bonds, $q^n = 2$ donne de même, avec $\ln(q^n) = n \ln q$ :

  $$n \ln q = \ln 2$$

- [1] On divise par $k$, puis par $\ln q$, positifs :

  $$t = \frac{\ln 2}{k} \qquad n = \frac{\ln 2}{\ln q}$$

::::

**Application numérique.** On remplace $k$ par 0,08 et $q$ par 1,08 :

$$t = \frac{\ln 2}{0{,}08} \approx 8{,}66 \qquad n = \frac{\ln 2}{\ln 1{,}08} \approx 9{,}01$$

**Conclusion.** La cadence double en 8,66 h environ en continu, contre 9 h environ par bonds de 8 % par heure.

:::

```python run
from math import exp, log

CONTINUOUS_RATE = 0.08  # k, par heure
HOURLY_FACTOR = 1.08  # coefficient multiplicateur par heure

continuous_doubling = log(2) / CONTINUOUS_RATE
stepwise_doubling = log(2) / log(HOURLY_FACTOR)
continuous_factor = exp(CONTINUOUS_RATE)

text = (f"continu : {continuous_doubling:.2f} h ; par bonds : "
        f"{stepwise_doubling:.2f} h")
print(text.replace(".", ","))
text = f"coefficient horaire continu : {continuous_factor:.4f}"
print(text.replace(".", ","))
```

![Les courbes e^(0,08 t) (continu) et les points 1,08ⁿ (par bonds) pour t de 0 à 12 h ; la ligne y = 2 est atteinte à 8,66 h en continu et vers 9 h par bonds](img/expo-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe et points.** La courbe continue est toujours un peu au-dessus des points de la suite, car $e^{0{,}08} \approx 1{,}0833 > 1{,}08$, et l'écart grandit.
- **Doublement.** La courbe coupe la ligne $y = 2$ à 8,66 h ; le point $n = 9$ l'atteint presque ($1{,}08^9 \approx 1{,}999$), d'où $n \approx 9{,}01$.
- **Interprétation.** Les deux modèles sont proches pour un petit taux : on choisit celui qui colle au phénomène (bonds ou continu).

## Exercice 2 — Atténuation du signal d'un capteur

**Difficulté : 2/5**

Le signal d'un capteur de vibrations s'atténue après un choc. La fraction du signal initial encore présente au temps $t$ (en ms) vaut $s(t) = e^{-0{,}1\,t}$. Le signal est jugé éteint sous un quart de sa valeur initiale.

1. Résoudre $e^{-0{,}1\,t} = 0{,}5$ : au bout de combien de temps le signal a-t-il perdu la moitié de sa valeur ?
2. Résoudre l'inéquation $e^{-0{,}1\,t} < 0{,}25$. À partir de quand le signal est-il éteint ?
3. Calculer $e^{2 \ln 3}$ sans calculatrice.

**Solution**

1. **Appliquer $\ln$ aux deux membres.**

   $$-0{,}1\,t = \ln 0{,}5 = -\ln 2$$

   $$t = 10 \ln 2 \approx 6{,}93 \text{ ms}$$

2. **La fonction $\ln$ conserve l'ordre.**

   $$-0{,}1\,t < \ln 0{,}25 = -\ln 4$$

   On divise par $-0{,}1$, négatif : le sens change.

   $$t > 10 \ln 4 \approx 13{,}86 \text{ ms}$$

   Le signal est éteint après 13,86 ms environ.

3. **Puissance d'une exponentielle.** $2 \ln 3 = \ln(3^2) = \ln 9$, donc $e^{2\ln 3} = e^{\ln 9} = 9$.

::: demonstration

**Données.** $s(t) = e^{-kt}$ avec $k = 0{,}1$ par ms ; signal éteint sous 0,25.

**On cherche.** La solution de $s(t) = 0{,}5$, les solutions de $s(t) < 0{,}25$ et la valeur de $e^{2\ln 3}$.

**Raisonnement.** Démonstration directe : on applique $\ln$, réciproque de $\exp$ et strictement croissante, puis on isole $t$.

:::: calcul L'équation et l'inéquation, pour un seuil c
- [3] On applique $\ln$ aux deux membres de $e^{-kt} = c$ :

  $$-k\,t = \ln c$$

- [4] Pour $e^{-kt} < c$, la fonction $\ln$ conserve l'ordre :

  $$-k\,t < \ln c$$

- [1] On divise par $-k$, **négatif** : dans l'inéquation, le sens change.

  $$t = -\frac{\ln c}{k} \qquad \text{ou} \qquad t > -\frac{\ln c}{k}$$

::::

**Les valeurs.** $\ln 0{,}5 = -\ln 2$ et $\ln 0{,}25 = -\ln 4$, donc les seuils sont $10 \ln 2 \approx 6{,}93$ et $10 \ln 4 \approx 13{,}86$. Enfin, $2 \ln 3 = \ln 9$, donc $e^{2 \ln 3} = 9$.

**Conclusion.** Le signal perd la moitié de sa valeur en 6,93 ms environ. Il est éteint après 13,86 ms environ. Et $e^{2 \ln 3} = 9$.

:::

```python run
from math import exp, log

DECAY_RATE = 0.1  # par ms
HALF = 0.5  # moitié du signal initial
OFF_THRESHOLD = 0.25  # signal jugé éteint en dessous

half_time = -log(HALF) / DECAY_RATE
off_time = -log(OFF_THRESHOLD) / DECAY_RATE

text = f"moitié : {half_time:.2f} ms ; éteint après {off_time:.2f} ms"
print(text.replace(".", ","))
text = (f"s(13) = {exp(-DECAY_RATE * 13):.3f} ; s(14) = "
        f"{exp(-DECAY_RATE * 14):.3f}")
print(text.replace(".", ","))
print(f"e^(2 ln 3) = {exp(2 * log(3)):.6f}".replace(".", ","))
```

![La courbe y = e^(−0,1 t) pour t de 0 à 30 ms : elle vaut 1 en 0 et passe sous la ligne y = 0,25 pour t > 10 ln 4 ≈ 13,86 (zone verte)](img/expo-inequation.svg)

**Sur le graphe.**

- **Courbe bleue.** Elle descend sans jamais toucher 0 : une exponentielle reste strictement positive.
- **Ligne orange.** Le seuil $y = 0{,}25$, coupé en $t = 10 \ln 4 \approx 13{,}86$ ms.
- **Zone verte.** Tous les $t$ qui vérifient l'inéquation : la courbe y est sous la ligne.
- **Interprétation.** Le quart est atteint deux fois plus tard que la moitié, car $\ln 4 = 2 \ln 2$.

## Exercice 3 — Fuite d'un réservoir d'air

**Difficulté : 3/5**

Le réservoir d'air comprimé d'un poste de bridage fuit : la pression suit $p(t) = 6\,e^{-k\,t}$ (bar, $t$ en minutes). On mesure 6 bar à l'arrêt du compresseur, puis 5,4 bar 10 minutes plus tard. Les vérins de bridage ont besoin d'au moins 4 bar.

1. Calculer le taux de fuite $k$.
2. Combien de temps peut-on travailler compresseur arrêté ?

**Solution**

1. **Trouver $k$ à partir de deux mesures.**

   $$6\,e^{-10\,k} = 5{,}4$$

   $$e^{-10\,k} = 0{,}9$$

   $$k = -\frac{\ln 0{,}9}{10} = \frac{\ln(6/5{,}4)}{10} \approx 0{,}0105 \text{ par minute}$$

2. **Temps pour descendre à 4 bar.**

   $$t = \frac{\ln(6/4)}{k} = \frac{\ln 1{,}5}{0{,}01054} \approx \frac{0{,}4055}{0{,}01054} \approx 38{,}5 \text{ min}$$

   Vérification : $p(38{,}5) = 6\,e^{-0{,}0105 \times 38{,}5} \approx 6 \times 0{,}667 = 4{,}0$ bar ✓.

::: demonstration

**Données.** $p(t) = p_0\,e^{-kt}$ avec $p_0 = 6$ bar ; mesure $p_1 = 5{,}4$ bar à $t_1 = 10$ min ; minimum $p_m = 4$ bar.

**On cherche.** $k$, puis la durée pendant laquelle $p(t) \ge p_m$.

**Raisonnement.** Démonstration directe : la mesure donne $k$, puis le logarithme résout l'inéquation.

:::: calcul Du taux de fuite à la durée
- [3] On divise $p_0\,e^{-kt_1} = p_1$ par $p_0$, puis on applique $\ln$ :

  $$-k\,t_1 = \ln\frac{p_1}{p_0}$$

- [4] On divise par $-t_1$, avec $-\ln\dfrac{p_1}{p_0} = \ln\dfrac{p_0}{p_1}$ :

  $$k = \frac{1}{t_1}\,\ln\frac{p_0}{p_1}$$

- [4] De même, $p_0\,e^{-kt} \ge p_m$ donne, car $\ln$ conserve l'ordre :

  $$-k\,t \ge \ln\frac{p_m}{p_0}$$

- [1] On divise par $-k$, **négatif** : le sens change.

  $$t \le \frac{1}{k}\,\ln\frac{p_0}{p_m}$$

::::

**Application numérique.** On remplace les pressions et le temps :

$$k = \frac{\ln(6 / 5{,}4)}{10} \approx 0{,}01054 \qquad t \le \frac{\ln 1{,}5}{0{,}01054} \approx 38{,}5$$

**Conclusion.** Le taux de fuite vaut environ 0,0105 par minute et l'on peut travailler environ 38,5 min compresseur arrêté.

:::

```python run
from math import exp, log

START_PRESSURE = 6.0  # bar
MEASURED_PRESSURE = 5.4  # bar, mesurée après MEASURE_TIME
MEASURE_TIME = 10  # min
MIN_PRESSURE = 4.0  # bar, minimum des vérins


def pressure(time, rate):
    return START_PRESSURE * exp(-rate * time)


leak_rate = log(START_PRESSURE / MEASURED_PRESSURE) / MEASURE_TIME
working_time = log(START_PRESSURE / MIN_PRESSURE) / leak_rate

text = f"k = {leak_rate:.5f} /min ; t = {working_time:.1f} min"
print(text.replace(".", ","))
print(f"p(t) = {pressure(working_time, leak_rate):.2f} bar".replace(".", ","))
print(f"p(10) = {pressure(MEASURE_TIME, leak_rate):.2f} bar".replace(".", ","))
```

![La pression p(t) = 6 e^(−0,0105 t) pour t de 0 à 70 min : 5,4 bar à 10 min (mesure), 4 bar à 38,5 min (minimum des vérins), 3,2 bar à 60 min](img/expo-graphe-ex2.svg)

**Sur le graphe.**

- **Points mesurés.** $(0 \,; 6)$ et $(10 \,; 5{,}4)$ suffisent à fixer $k$, donc toute la courbe.
- **Ligne des 4 bar.** Coupée à $t = \ln 1{,}5 / k \approx 38{,}5$ min : au-delà, le bridage n'est plus garanti.
- **Interprétation.** Une fuite « de 10 % en 10 minutes » ne vide pas le réservoir en 100 minutes : la perte ralentit avec la pression.

## Exercice 4 — Pic de concentration d'un additif

**Difficulté : 3/5**

On injecte un additif anticorrosion dans le circuit de fluide de coupe d'un centre d'usinage. Au point de prélèvement, la concentration suit

$$c(t) = 50\,t\,e^{-0{,}2\,t} \qquad (\text{mg/L}, \; t \text{ en min})$$

1. Montrer que $c'(t) = 50\,(1 - 0{,}2\,t)\,e^{-0{,}2\,t}$.
2. Étudier les variations de $c$ sur $[0 \,; 30]$.
3. À quel instant faut-il prélever pour mesurer le pic ? Quelle valeur attend-on ?

**Solution**

1. **Dérivée d'un produit**, avec $u = 50\,t$ et $v = e^{-0{,}2\,t}$, donc $u' = 50$ et $v' = -0{,}2\,e^{-0{,}2\,t}$ :

   $$c'(t) = 50\,e^{-0{,}2\,t} - 10\,t\,e^{-0{,}2\,t} = 50\,(1 - 0{,}2\,t)\,e^{-0{,}2\,t}$$

2. **Signe de la dérivée.** $e^{-0{,}2\,t} > 0$, donc $c'(t)$ a le signe de $1 - 0{,}2\,t$ : positif avant 5, négatif après. La fonction $c$ croît sur $[0 \,; 5]$ et décroît sur $[5 \,; 30]$.

3. **Maximum en $t = 5$.**

   $$c(5) = 250\,e^{-1} = \frac{250}{e} \approx 92{,}0 \text{ mg/L}$$

   On prélève 5 min après l'injection et l'on attend environ 92 mg/L.

::: demonstration

**Données.** $c(t) = A\,t\,e^{-kt}$ sur $[0 \,; 30]$, avec $A = 50$ mg/L par minute et $k = 0{,}2$ par minute.

**On cherche.** $c'(t)$, les variations de $c$ et son maximum.

**Raisonnement.** Démonstration directe : dérivée d'un produit, puis étude du signe de la dérivée.

:::: calcul La dérivée et son signe
- [3] On pose $u = A\,t$ et $v = e^{-kt}$, donc $u' = A$ et $v' = -k\,e^{-kt}$. La règle $(uv)' = u'v + uv'$ donne :

  $$c'(t) = A\,e^{-kt} - A\,k\,t\,e^{-kt}$$

- [4] On met $A\,e^{-kt}$ en facteur :

  $$c'(t) = A\,(1 - k\,t)\,e^{-kt}$$

- [1] Comme $A\,e^{-kt} > 0$, le signe est celui de $1 - k\,t$. La dérivée est positive avant $t_m$, négative après :

  $$t_m = \frac{1}{k} \qquad c(t_m) = \frac{A}{k}\,e^{-1}$$

::::

**Application numérique.** $t_m = 1/0{,}2 = 5$ min et $c(5) = 250/e \approx 91{,}97$ mg/L.

**Conclusion.** $c'(t) = 50\,(1 - 0{,}2\,t)\,e^{-0{,}2\,t}$. La concentration est maximale 5 min après l'injection et vaut environ 92 mg/L.

:::

```python run
from math import exp

AMPLITUDE = 50  # mg/L par minute
DECAY_RATE = 0.2  # par minute
DURATION = 30  # min


def concentration(time):
    return AMPLITUDE * time * exp(-DECAY_RATE * time)


peak_time = max(range(DURATION + 1), key=concentration)
text = f"pic à t = {peak_time} min : c = {concentration(peak_time):.2f} mg/L"
print(text.replace(".", ","))
text = f"c(4) = {concentration(4):.2f} ; c(6) = {concentration(6):.2f} mg/L"
print(text.replace(".", ","))
```

![La concentration c(t) = 50 t e^(−0,2 t) pour t de 0 à 30 min : elle monte jusqu'au maximum (5 ; ≈ 92), où la tangente est horizontale, puis redescend vers 0](img/expo-additif.svg)

**Sur le graphe.**

- **Montée.** Au début, le facteur $50\,t$ l'emporte : la concentration grimpe vite.
- **Tangente orange.** Horizontale en $t = 5$, là où $c'(5) = 0$ : c'est le sommet, à 92 mg/L environ.
- **Descente.** Ensuite, l'exponentielle l'emporte et ramène la concentration vers 0.
- **Interprétation.** Un prélèvement à 3 min ou à 10 min sous-estimerait le pic ($c(3) \approx 82$, $c(10) \approx 68$ mg/L).

## Exercice 5 — Loi de Taylor pour l'usure d'un outil

**Difficulté : 4/5**

La loi de Taylor relie la durée de vie $T$ d'un outil (en min) à la vitesse de coupe $v$ (en m/min) : $T = C\,v^{-n}$, avec $C > 0$ et $n > 0$. Deux essais en tournage donnent $T = 60$ min à $v = 100$ m/min, et $T = 7{,}5$ min à $v = 200$ m/min.

1. Montrer que $\ln T = \ln C - n \ln v$.
2. En déduire $n$, puis $C$.
3. Quelle vitesse de coupe choisir pour que l'outil dure 30 min ?

**Solution**

1. **Logarithme d'un produit et d'une puissance.** $\ln T = \ln C + \ln\left(v^{-n}\right) = \ln C - n \ln v$.

2. **Soustraire les deux essais** élimine $\ln C$ :

   $$\ln 60 - \ln 7{,}5 = n\,(\ln 200 - \ln 100)$$

   $$n = \frac{\ln 8}{\ln 2} = 3$$

   Puis $C = 60 \times 100^3 = 6 \times 10^7$.

3. **Résoudre $T = 30$.** $v^3 = C / 30 = 2 \times 10^6$, donc :

   $$\ln v = \frac{\ln(2 \times 10^6)}{3} \approx 4{,}836$$

   $$v = e^{4{,}836} \approx 126 \text{ m/min}$$

::: demonstration

**Données.** $T = C\,v^{-n}$ ; essai 1 : $T_1 = 60$ min à $v_1 = 100$ m/min ; essai 2 : $T_2 = 7{,}5$ min à $v_2 = 200$ m/min.

**On cherche.** La relation entre $\ln T$ et $\ln v$, les constantes $n$ et $C$, puis $v$ tel que $T = 30$.

**Raisonnement.** Démonstration directe : le logarithme transforme la puissance en produit, donc la courbe en droite.

:::: calcul De la loi aux constantes
- [3] $T$, $C$ et $v$ sont strictement positifs. Avec $\ln(ab) = \ln a + \ln b$, puis $\ln\left(a^p\right) = p \ln a$ :

  $$\ln T = \ln C - n \ln v$$

- [4] On écrit cette relation pour les deux essais et on soustrait : $\ln C$ disparaît.

  $$\ln\frac{T_1}{T_2} = n\,\ln\frac{v_2}{v_1}$$

- [1] On isole $n$, puis $C$, puis la vitesse :

  $$n = \frac{\ln(T_1 / T_2)}{\ln(v_2 / v_1)} \qquad C = T_1\,v_1^{\,n} \qquad v = \left(\frac{C}{T}\right)^{1/n}$$

::::

**Application numérique.** On remplace, avec $\ln 8 = 3 \ln 2$ :

$$n = \frac{\ln 8}{\ln 2} = 3 \qquad C = 60 \times 100^3 = 6 \times 10^7$$

Pour $T = 30$, on a $v^3 = 2 \times 10^6$, donc $v \approx 125{,}99$.

**Conclusion.** $n = 3$ et $C = 6 \times 10^7$. Pour une durée de vie de 30 min, on règle la vitesse de coupe à 126 m/min environ.

:::

```python run
from math import exp, log

SPEED_1, LIFE_1 = 100, 60.0  # m/min, min (essai 1)
SPEED_2, LIFE_2 = 200, 7.5  # m/min, min (essai 2)
TARGET_LIFE = 30  # min

exponent = log(LIFE_1 / LIFE_2) / log(SPEED_2 / SPEED_1)
constant = LIFE_1 * SPEED_1 ** exponent
target_speed = exp((log(constant) - log(TARGET_LIFE)) / exponent)

print(f"n = {exponent:.3f} ; C = {constant:.3e}".replace(".", ","))
text = f"v pour T = {TARGET_LIFE} min : {target_speed:.2f} m/min"
print(text.replace(".", ","))
text = (f"contrôle : T({target_speed:.2f}) = "
        f"{constant / target_speed ** exponent:.2f} min")
print(text.replace(".", ","))
```

![La durée de vie T(v) = 6 × 10⁷ / v³ pour v de 80 à 220 m/min : essai 1 (100 ; 60), essai 2 (200 ; 7,5) et le point (126 ; 30) choisi pour une durée de vie de 30 min](img/expo-taylor.svg)

**Sur le graphe.**

- **Points violets.** Les deux essais : ils suffisent à fixer $n$ et $C$, donc toute la courbe.
- **Point vert.** $(126 \,; 30)$ : la vitesse à régler pour une durée de vie de 30 min.
- **Pente.** Entre 100 et 200 m/min, la durée de vie est divisée par $2^3 = 8$.
- **Interprétation.** Gagner 26 % de vitesse au-delà de 100 m/min coûte la moitié de la durée de vie de l'outil.

## Exercice 6 — Quand mesurer après traitement thermique ?

**Difficulté : 4/5**

Le revenu est un passage au four qui rend un acier trempé moins cassant. Après ce passage, des arbres (des axes de machine) sont mesurés au centième de millimètre. La mesure n'est fiable qu'en dessous de 70 °C : une pièce chaude est dilatée, et la chaleur abîme l'instrument.

Les pièces sortent à 620 °C dans un atelier à 20 °C. Pour les arbres habituels, le refroidissement suit

$$T(t) = 20 + 600\,e^{-0{,}03\,t} \qquad (\text{°C}, \; t \text{ en min})$$

![Une pièce sort du four de revenu à 620 °C et refroidit à l'air de l'atelier à 20 °C ; une sonde mesure sa température ; la machine à mesurer n'accepte la pièce qu'en dessous de 70 °C](img/expo-four.svg)

1. Quelle est la température après 30 min ? Après 2 h ?
2. À partir de quel instant peut-on mesurer ?
3. L'atelier applique la règle « on mesure après 1 h 30 ». Est-ce sûr pour ces arbres ?
4. Un nouveau lot d'arbres plus massifs refroidit moins vite : $k = 0{,}025$ par minute. La règle tient-elle encore ? Quelle consigne fixer ?

**Solution**

1. **Remplacer $t$.**

   $$T(30) = 20 + 600\,e^{-0{,}9} \approx 20 + 600 \times 0{,}407 \approx 264 \text{ °C}$$

   $$T(120) = 20 + 600\,e^{-3{,}6} \approx 20 + 600 \times 0{,}027 \approx 36 \text{ °C}$$

2. **Résoudre $T(t) \le 70$.**

   $$600\,e^{-0{,}03\,t} \le 50$$

   $$e^{-0{,}03\,t} \le \frac{1}{12}$$

   $$t \ge \frac{\ln 12}{0{,}03} \approx \frac{2{,}485}{0{,}03} \approx 83 \text{ min}$$

3. **À 90 min**, $T = 20 + 600\,e^{-2{,}7} \approx 60$ °C : c'est bon, mais avec seulement 7 min de marge.

4. **Pour les arbres massifs**, avec $k = 0{,}025$ :

   $$t \ge \frac{\ln 12}{0{,}025} \approx 99 \text{ min}$$

   À 90 min, $T = 20 + 600\,e^{-2{,}25} \approx 83$ °C : **trop chaud**, la mesure serait faussée. À 120 min, $T = 20 + 600\,e^{-3} \approx 50$ °C : bon.

::: demonstration

**Données.** $T(t) = T_a + E_0\,e^{-kt}$ avec $T_a = 20$ et $E_0 = 600$ ; $k = 0{,}03$ puis $k = 0{,}025$ ; mesure possible si $T \le T_m$, avec $T_m = 70$.

**On cherche.** L'instant à partir duquel $T \le T_m$, et la validité de la règle « 1 h 30 ».

**Raisonnement.** Démonstration directe : on résout l'inéquation pour tout $k > 0$, puis on remplace $k$ par ses deux valeurs.

:::: calcul L'instant de mesure
- [3] On soustrait $T_a$ à $T_a + E_0\,e^{-kt} \le T_m$, puis on divise par $E_0$, positif :

  $$e^{-kt} \le \frac{T_m - T_a}{E_0}$$

- [4] La fonction $\ln$ conserve l'ordre :

  $$-k\,t \le \ln\frac{T_m - T_a}{E_0}$$

- [1] On divise par $-k$, **négatif** : le sens change.

  $$t \ge \frac{1}{k}\,\ln\frac{E_0}{T_m - T_a}$$

::::

**Application numérique.** Le rapport vaut $600/50 = 12$ :

- **Arbres habituels.** $t \ge (\ln 12)/0{,}03 \approx 82{,}8$ min ; à 90 min, ils sont à 60 °C.
- **Arbres massifs.** $t \ge (\ln 12)/0{,}025 \approx 99{,}4$ min ; à 90 min, ils sont encore à 83 °C, et à 120 min à 50 °C.

**Conclusion.** On peut mesurer après 83 min pour les arbres habituels et après 100 min pour les arbres massifs. La règle « 1 h 30 » ne tient plus pour les seconds. La consigne de 2 h convient aux deux.

:::

```python run
from math import exp, log

ROOM = 20  # °C, air de l'atelier
START = 620  # °C, sortie du four
MAX_MEASURE = 70  # °C, limite pour mesurer


def temperature(time, rate):
    return ROOM + (START - ROOM) * exp(-rate * time)


ratio = (START - ROOM) / (MAX_MEASURE - ROOM)
for name, rate in (("habituels", 0.03), ("massifs", 0.025)):
    bound = f"{log(ratio) / rate:.1f}".replace(".", ",")
    print(f"arbres {name} : mesure possible après {bound} min")
    for time in (30, 90, 120):
        print(f"  à {time} min : {temperature(time, rate):.0f} °C")
```

![1. Refroidissement T(t) = 20 + 600 e^(−k t) pour k = 0,03 (arbres habituels) et k = 0,025 (arbres massifs), t de 0 à 180 min. 2. Zoom de 60 à 150 min : ligne des 70 °C coupée à 83 min et à 99 min ; à 90 min : 60 °C et 83 °C ; à 120 min : 36 °C et 50 °C](img/expo-graphe-ex3.svg)

**Sur le graphe.**

- **Panneau 1.** Les deux courbes partent de 620 °C et descendent vers 20 °C ; tout se joue dans le rectangle violet, agrandi au panneau 2.
- **Ligne des 70 °C.** Coupée à $\ln 12 / 0{,}03 \approx 83$ min pour les arbres habituels, à $\ln 12 / 0{,}025 \approx 99$ min pour les massifs.
- **Verticale « 1 h 30 ».** Sous la ligne pour les premiers, **au-dessus** pour les seconds ($T(90) \approx 83$ °C).
- **Interprétation.** La règle d'habitude échoue dès que la pièce change ; la verticale « 2 h » est sous la ligne pour les deux.

**Décision : on fixe la consigne à 2 h d'attente ; les arbres sont alors à 36 °C et 50 °C. Pour toute nouvelle pièce, on mesure son refroidissement et on calcule $t = \frac{\ln 12}{k}$.**

## Exercice 7 — Arrêt amorti d'un chariot de transfert (exercice pivot : sécurité machine)

**Difficulté : 5/5**

Sur une ligne d'assemblage, un chariot de transfert de 500 kg roule sur un rail. Au moment d'un arrêt d'urgence, il roule à 2 m/s ; un amortisseur le freine et sa vitesse suit alors

$$v(t) = 2\,e^{-0{,}5\,t} \qquad (\text{m/s}, \; t \text{ en s})$$

Une butée de fin de course se trouve à 4,5 m devant le chariot. Derrière elle, l'opérateur n'a le droit d'entrer que si l'énergie cinétique du chariot est inférieure à **5 J**.

![Chariot de transfert de 500 kg sur un rail, lancé à 2 m/s vers la droite, freiné par un amortisseur ; butée de fin de course à 4,5 m du point de départ ; zone opérateur après la butée](img/expo-chariot.svg)

1. Montrer que l'énergie cinétique vaut $E_c(t) = 1\,000\,e^{-t}$ (en J). Au bout de combien de temps est-elle divisée par 2 ? Et la vitesse ?
2. La puissance dissipée par l'amortisseur vaut $P(t) = -E_c'(t)$. Calculer sa valeur maximale. L'amortisseur, donné pour 1,2 kW, convient-il ?
3. À partir de quel instant l'opérateur peut-il entrer ?
4. On admet que la position du chariot est $x(t) = 4\,\left(1 - e^{-0{,}5\,t}\right)$ (en m). Vérifier que $x'(t) = v(t)$ et $x(0) = 0$. Le chariot touche-t-il la butée ?

**Rappel.** L'énergie cinétique, en joules, vaut $E_c = \frac{1}{2}\,m\,v^2$, avec la masse $m$ en kg et la vitesse $v$ en m/s. Voir le cours [Énergie cinétique, énergie mécanique et conservation](../../physique/fil-3-energie-puissance/energie-cinetique-potentielle.md).

**Solution**

1. **Énergie cinétique.** $v(t)^2 = 4\,\left(e^{-0{,}5\,t}\right)^2 = 4\,e^{-t}$, donc :

   $$E_c(t) = \frac{1}{2} \times 500 \times 4\,e^{-t} = 1\,000\,e^{-t}$$

   Elle est divisée par 2 quand $e^{-t} = 0{,}5$, soit $t = \ln 2 \approx 0{,}69$ s. La vitesse, elle, est divisée par 2 quand $e^{-0{,}5\,t} = 0{,}5$, soit $t = 2 \ln 2 \approx 1{,}39$ s : l'énergie baisse deux fois plus vite, car elle dépend du carré de la vitesse.

2. **Puissance dissipée.** $E_c'(t) = -1\,000\,e^{-t}$, donc $P(t) = 1\,000\,e^{-t}$. Cette fonction décroît : son maximum est $P(0) = 1\,000$ W, soit 1 kW < 1,2 kW. L'amortisseur convient.

3. **Accès opérateur.** On résout $1\,000\,e^{-t} < 5$, soit $e^{-t} < 0{,}005$ :

   $$t > -\ln 0{,}005 = \ln 200 \approx 5{,}30 \text{ s}$$

4. **Position.** $x'(t) = 4 \times 0{,}5\,e^{-0{,}5\,t} = 2\,e^{-0{,}5\,t} = v(t)$ et $x(0) = 4\,(1 - 1) = 0$. Comme $e^{-0{,}5\,t} > 0$, on a $x(t) < 4$ pour tout $t$ : le chariot s'arrête avant 4 m et **ne touche pas** la butée, placée à 4,5 m. À 5,30 s, il est à $x \approx 3{,}72$ m.

::: demonstration

**Données.** Un chariot de masse $m = 500$ kg, de vitesse $v(t) = v_0\,e^{-kt}$ avec $v_0 = 2$ m/s et $k = 0{,}5$ par seconde. Amortisseur de 1,2 kW, accès si $E_c < E_s$ avec $E_s = 5$ J, butée à 4,5 m.

**On cherche.** $E_c(t)$ et ses temps de division par 2, le maximum de $P$, l'instant d'accès et la position limite.

**Raisonnement.** Démonstration directe : propriétés de l'exponentielle, dérivée de $e^{kt}$, puis logarithme.

**Étape 1, l'énergie et la puissance.** On pose $E_0 = \frac{1}{2}\,m\,v_0^2$ :

:::: calcul De la vitesse à la puissance
- [3] Avec $\left(e^{-kt}\right)^2 = e^{-2kt}$ :

  $$E_c(t) = \frac{1}{2}\,m\,v_0^2\,e^{-2kt} = E_0\,e^{-2kt}$$

- [4] La dérivée de $e^{-2kt}$ est $-2k\,e^{-2kt}$. La puissance dissipée est l'opposé de la dérivée de l'énergie.
- [1] On change donc le signe :

  $$P(t) = -E_c'(t) = 2k\,E_0\,e^{-2kt}$$

::::

La fonction $P$ décroît, donc son maximum est $P(0) = 2k\,E_0$.

**Étape 2, les temps.** Le taux de l'énergie est $2k$, celui de la vitesse est $k$ :

:::: calcul Demi-vies et accès
- [3] La formule de la demi-vie donne, pour l'énergie puis pour la vitesse :

  $$t_E = \frac{\ln 2}{2k} \qquad t_v = \frac{\ln 2}{k}$$

- [4] On applique $\ln$ à $E_0\,e^{-2kt} < E_s$ :

  $$-2k\,t < \ln\frac{E_s}{E_0}$$

- [1] On divise par $-2k$, **négatif** : le sens change.

  $$t > \frac{1}{2k}\,\ln\frac{E_0}{E_s}$$

::::

**Étape 3, la position.** On pose $x(t) = \dfrac{v_0}{k}\left(1 - e^{-kt}\right)$ :

:::: calcul Vérifier la position
- [3] On dérive ; la constante disparaît :

  $$x'(t) = \frac{v_0}{k} \times k\,e^{-kt} = v_0\,e^{-kt} = v(t)$$

- [4] Au départ, $e^0 = 1$, donc $x(0) = 0$. Ensuite, $e^{-kt} > 0$, donc $1 - e^{-kt} < 1$.
- [1] La position reste en deçà de :

  $$x(t) < \frac{v_0}{k}$$

::::

**Étape 4, les nombres.** $E_0 = 0{,}5 \times 500 \times 2^2 = 1\,000$ J et $2k = 1$ par seconde :

- **Puissance.** $P(0) = 1\,000$ W, inférieure à 1 200 W.
- **Temps.** $t_E = \ln 2 \approx 0{,}69$ s, $t_v = 2 \ln 2 \approx 1{,}39$ s, accès après $\ln 200 \approx 5{,}30$ s.
- **Position.** $x(t) < 2/0{,}5 = 4$ m, avant la butée à 4,5 m.

**Conclusion.** L'énergie est divisée par 2 en 0,69 s, la vitesse en 1,39 s. L'amortisseur convient. L'opérateur peut entrer après 5,30 s. Le chariot reste en deçà de 4 m et ne touche pas la butée.

:::

```python run
from math import exp, log

MASS = 500  # kg
START_SPEED = 2.0  # m/s
DECAY_RATE = 0.5  # par seconde, pour la vitesse
DAMPER_RATING = 1200  # W
SAFE_ENERGY = 5  # J
STOP_DISTANCE = 4.5  # m, position de la butée


def kinetic_energy(time):
    speed = START_SPEED * exp(-DECAY_RATE * time)
    return MASS * speed ** 2 / 2


def position(time):
    return START_SPEED / DECAY_RATE * (1 - exp(-DECAY_RATE * time))


access_time = log(kinetic_energy(0) / SAFE_ENERGY)
print(f"Ec(0) = {kinetic_energy(0):.0f} J")
print(f"Ec(ln 2) = {kinetic_energy(log(2)):.0f} J")
peak_power = 2 * DECAY_RATE * kinetic_energy(0)
print(f"puissance maximale {peak_power:.0f} W pour {DAMPER_RATING} W admis")
text = (f"accès après {access_time:.2f} s ; Ec = "
        f"{kinetic_energy(access_time):.2f} J")
print(text.replace(".", ","))
text = (f"position à {access_time:.2f} s : {position(access_time):.2f} m ;"
        f" à 10 s : {position(10):.3f} m < {STOP_DISTANCE} m")
print(text.replace(".", ","))
```

![L'énergie cinétique Ec(t) = 1 000 e^(−t) pour t de 0 à 6 s : 1 000 J au départ, 500 J en t = ln 2 ≈ 0,69 s, sous 5 J à partir de t = ln 200 ≈ 5,30 s (zone verte : accès autorisé)](img/expo-chariot-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** L'énergie part de 1 000 J et fond vite : elle est divisée par 2 toutes les 0,69 s.
- **Point violet.** $(0{,}69 \,; 500)$ : la moitié de l'énergie est déjà dissipée, alors que la vitesse vaut encore 1,41 m/s.
- **Zone verte.** À partir de $\ln 200 \approx 5{,}30$ s, l'énergie est sous 5 J : l'accès opérateur est autorisé.
- **Interprétation.** La courbe semble nulle dès 4 s, mais le calcul seul dit quand le seuil de 5 J est franchi.

**Décision : l'amortisseur de 1,2 kW convient et la butée n'est jamais touchée. La porte de la zone opérateur se déverrouille 6 s après l'arrêt d'urgence, soit les 5,3 s calculées et une marge.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Sofiane affirme : « $\ln 0{,}5$ n'existe pas, car 0,5 est plus petit que 1. » Vrai ou faux ? Donnez un contre-exemple ou une valeur.
2. Résolvez $\boldsymbol{e^{2x} = 7}$.
3. Une grandeur vaut 80 au départ et suit $\boldsymbol{y(t) = 80\,e^{-0{,}05\,t}}$, avec $t$ en heures.
   - **Question a.** Quelle est sa demi-vie ?
   - **Question b.** Combien vaut-elle après deux demi-vies ?
4. Une soupe à 90 °C refroidit dans une cuisine à 20 °C, avec $\boldsymbol{k = 0{,}04}$ par minute. Quelle est sa température après 25 min ?
5. Cette question vient du cours sur les suites. Quelle est la limite de $0{,}7^n$ quand $n$ tend vers $+\infty$ ?

**Solution**

1. **Faux : $\boldsymbol{\ln 0{,}5 \approx -0{,}693}$.** Il faut seulement un nombre strictement positif. Entre 0 et 1, le logarithme est négatif. À revoir : [Le logarithme népérien](#le-logarithme-neperien).
2. **$\boldsymbol{x = \ln 7/2 \approx 0{,}973}$.** On applique $\ln$ : $\boldsymbol{2x = \ln 7}$. À revoir : [Le logarithme népérien](#le-logarithme-neperien).
3. **La grandeur est divisée par 2 à chaque demi-vie.** À revoir : [Le modèle continu](#le-modele-continu-et-le-temps-pour-atteindre-une-valeur).
   - **Réponse a.** $\boldsymbol{\ln 2/0{,}05 \approx 13{,}9}$ h.
   - **Réponse b.** 80, puis 40, puis 20.
4. **Environ 46 °C.** $\boldsymbol{T(25) = 20 + 70\,e^{-1} \approx 45{,}8}$. À revoir : [Le refroidissement](#le-refroidissement).
5. **0**, car $\boldsymbol{-1 < 0{,}7 < 1}$. À revoir : [suites et limites](suites-limites.md).

## L'essentiel

- L'exponentielle transforme les additions en multiplications, et elle est égale à sa dérivée :
  - $\boldsymbol{e^{a+b} = e^a \times e^b}$
  - $\boldsymbol{\left(e^{k t}\right)' = k\,e^{k t}}$
- Le logarithme fait l'inverse :
  - $\boldsymbol{\ln\left(e^{x}\right) = x}$
  - $\boldsymbol{\ln(a\,b) = \ln a + \ln b}$
  - $\boldsymbol{\ln'(x) = \dfrac{1}{x}}$
- Modèle continu, temps pour atteindre une valeur, demi-vie :
  - $\boldsymbol{y(t) = y_0\,e^{k t}}$
  - $\boldsymbol{t = \dfrac{1}{k} \ln\dfrac{y}{y_0}}$
  - $\boldsymbol{t_{1/2} = \dfrac{\ln 2}{|k|}}$
- Refroidissement, l'écart à l'air ambiant décroît :
  - $\boldsymbol{T(t) = T_a + (T_0 - T_a)\,e^{-k t}}$
- Image mentale : l'escalier de la suite lissé en courbe, et son reflet $\ln$ dans le miroir $\boldsymbol{y = x}$.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Modéliser une évolution continue | $y(t) = y_0\,e^{kt}$ | Les formules |
| Trouver le temps pour atteindre une valeur | $t = \frac{1}{k}\ln\frac{y}{y_0}$ | Exemple travaillé |
| Résoudre une équation ou une inéquation avec $\exp$ | appliquer $\ln$, qui conserve l'ordre ; changer le sens si l'on divise par un négatif | Exercice 2 |
| Trouver $k$ à partir de deux mesures | $k = \frac{1}{t}\ln\frac{y}{y_0}$ | Exercice 3 |
| Calculer une demi-vie, un doublement | $\frac{\ln 2}{\lvert k \rvert}$ | Exercice 1 |
| Trouver le maximum de $t\,e^{kt}$ | $\left(t\,e^{kt}\right)' = (1 + k t)\,e^{kt}$ | Exercice 4 |
| Trouver un exposant à partir de deux essais | $\ln$ rend la loi de puissance affine : $n = \frac{\ln(T_1 / T_2)}{\ln(v_2 / v_1)}$ | Exercice 5 |
| Modéliser un refroidissement | $T_a + (T_0 - T_a)\,e^{-kt}$ | Exercice 6 |
| Élever une exponentielle au carré | $\left(e^{kt}\right)^2 = e^{2kt}$ : l'énergie décroît deux fois plus vite que la vitesse | Exercice 7 |
| Vérifier qu'un phénomène est exponentiel | $\ln$ de l'écart en fonction de $t$ : une droite | Exemple travaillé |

# Ressources et liens

## Sources du cours

- [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf) : preuves sur l'exponentielle, le logarithme, l'équation $y' = k\,y$ et le refroidissement.

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Dériver une fonction exponentielle](https://youtu.be/XcMePHk6Ilk)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Étudier une fonction x ↦ eᵏˣ dans une situation concrète](https://youtu.be/lsLQwiB9Nrg)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Logarithme népérien : tout le cours en vidéo](https://youtu.be/VJns0RfVWGg)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Déterminer un seuil pour une suite géométrique](https://youtu.be/fm1YBGcix0E)
- [YouTube — fonction exponentielle, terminale](https://www.youtube.com/results?search_query=fonction+exponentielle+terminale+cours)
- [YouTube — logarithme népérien, terminale](https://www.youtube.com/results?search_query=logarithme+n%C3%A9p%C3%A9rien+terminale+cours)
- [YouTube — loi de refroidissement de Newton](https://www.youtube.com/results?search_query=loi+de+refroidissement+de+newton+exponentielle)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
