---
id: Timmy-MAT-LIN-FTAY-001
titre: Formule de Taylor : remplacer une fonction par un polynôme
niveau: avance
classe: BAC+1
filiere: [BUT, prépa, licence]
tags: [but-gmp, F111, Taylor, développement limité, approximation, reste de Lagrange, FAO]
metiers: [Méthodes, Réglage machine, Conception mécanique et calcul]
ordre: 9
resume: Un polynôme qui a la même valeur, la même pente, la même courbure… qu'une fonction en un point la copie autour de ce point. La formule de Taylor le construit et le reste de Lagrange dit de combien il se trompe. Application : la tolérance de corde d'un parcours d'outil en FAO.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Fiche PPN : F111 (S1), approfondissement** · **Vient de** : [dérivées et différentielles (F111)](derivees-differentielles.md), [suites et limites](suites-limites.md), [exponentielle et logarithme](exponentielle-logarithme.md) · **Sert à** : [calcul intégral (F211)](calcul-integral.md), [fonctions de plusieurs variables (F311)](fonctions-plusieurs-variables.md), [équations différentielles](equations-differentielles.md), [loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md) (fil 4), [courbes paramétrées (F411)](../fil-2-geometrie-vecteurs/courbes-parametrees.md) (fil 2)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R1.03 « Mathématiques appliquées et outils scientifiques » (fonctions, dérivées) et usages en FAO (ressources de fabrication) ; repère : fiche F111 (développements limités, formule de Taylor, approximation d'une fonction par un polynôme, calcul d'erreur) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021 ; Programmes de mathématiques des classes préparatoires scientifiques de première année (BO spécial n° 1 du 11 février 2021) · MPSI et MP2I, chapitre « Analyse asymptotique » ; Licence Mathématiques, fiche nationale RNCP40113 (France compétences) · bloc BC06 « Manipuler les concepts fondamentaux des mathématiques »

**À la fin de ce cours, vous saurez :**

- écrire le polynôme de Taylor d'une fonction en un point (exercices 1, 2 et 4) ;
- garantir une précision avec le reste de Lagrange (exemple travaillé, exercices 2, 3 et 5) ;
- choisir le nombre de termes nécessaire (exercice 3) ;
- intégrer une fonction sans primitive usuelle (exercice 5) ;
- simplifier une formule d'atelier et chiffrer l'erreur (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une calculatrice ne connaît que les quatre opérations

Vous tapez $\sin 35°$ sur une calculatrice et la réponse s'affiche aussitôt. Pourtant, son processeur ne sait faire que des additions, des soustractions, des multiplications et des divisions. Il n'a dessiné aucun triangle.

Il a remplacé la fonction par un **polynôme**, une somme de puissances de $x$ multipliées par des nombres. Ce calcul demande seulement des multiplications et des additions. Dans une machine à commande numérique, le calculateur procède dans le même esprit.

Toute la question est de choisir les bons nombres. La formule de Taylor les donne, et elle dit en plus **de combien on se trompe**.

::: facile
Une calculatrice sait faire 4 opérations : $+$, $-$, $\times$ et $\div$.
Elle calcule pourtant $\sin 35°$.
Elle remplace la fonction par un **polynôme**.
Un polynôme utilise seulement ces 4 opérations.
La **formule de Taylor** donne ce polynôme.
:::

## Copier une fonction en un point, dérivée par dérivée

<!-- zone-niveau copie-derivees : Première → BAC+1 -->
::: niveau Première
Dans le cours [dérivées et différentielles](derivees-differentielles.md), on a remplacé une courbe par sa **tangente**. Cette droite a, en $a$, la même valeur et le même nombre dérivé que la courbe. Pour $f(x) = e^x$ en 0, $f(0) = 1$ et $f'(0) = 1$, d'où la tangente $y = 1 + x$.

Une fonction du second degré fait mieux :

$$P_2(x) = 1 + x + \frac{x^2}{2}$$

On a $P_2(0) = 1$ et $P_2'(x) = 1 + x$, donc $P_2'(0) = 1$, comme pour $e^x$. En plus, la dérivée $1 + x$ a pour nombre dérivé 1 en 0, comme la dérivée $e^x$ : la parabole suit aussi le virage de la courbe.

**Plus le polynôme recopie de dérivées, plus il colle longtemps à la courbe quand on s'éloigne du point.**
:::

::: niveau Terminale
Dans le cours [dérivées et différentielles](derivees-differentielles.md), la **tangente** en $a$ a la même valeur et la même dérivée que la courbe : c'est un polynôme de degré 1. Une parabole peut avoir en plus la même **dérivée seconde**, celle qui mesure la convexité, donc le virage de la courbe.

Pour $e^x$ en 0, toutes les dérivées valent 1, et cette parabole est

$$P_2(x) = 1 + x + \frac{x^2}{2}$$

Un polynôme de degré 3 recopie en plus la dérivée troisième, et ainsi de suite. **Plus le polynôme recopie de dérivées, plus il colle longtemps à la courbe quand on s'éloigne du point.**
:::

::: niveau BAC+1
Dans le cours [dérivées et différentielles](derivees-differentielles.md), on a remplacé une courbe par sa **tangente**. Cette droite a, au point $a$, la même valeur et la même pente que la courbe. C'est un polynôme de degré 1.

On peut aller plus loin :

- **Degré 2.** Une parabole peut avoir, en $a$, la même valeur, la même pente **et la même courbure** que la courbe (la courbure se mesure avec la dérivée seconde).
- **Degré 3 et plus.** Un polynôme de degré 3 recopie en plus la dérivée troisième, et ainsi de suite.

**Plus le polynôme recopie de dérivées, plus il colle longtemps à la courbe quand on s'éloigne du point.**
:::

Le dessin montre $e^x$ et ses copies successives en 0 : $P_0 = 1$ ne recopie que la valeur, $P_1 = 1 + x$ ajoute la pente, $P_2$ la courbure, $P_3$ la dérivée troisième. À chaque ordre, la zone où le polynôme se confond avec $e^x$ s'élargit.

![eˣ et ses polynômes de Taylor en 0 : P₀ = 1 (même valeur), P₁ = 1 + x (même pente), P₂ = 1 + x + x²/2 (même courbure), P₃ = P₂ + x³/6 ; chaque ordre colle plus loin à la courbe](img/tay-copie.svg)

::: facile
La tangente a la même valeur et la même pente que la courbe.
Une parabole peut aussi avoir la même **courbure**.
On peut copier encore plus de dérivées.
Plus on copie de dérivées, plus le polynôme suit la courbe loin.
:::

## Pourquoi des factorielles ?

Prenons le terme $\dfrac{x^3}{6}$ de $P_3$. Si on le dérive trois fois, on obtient

$$\frac{x^3}{6} \;\to\; \frac{3x^2}{6} \;\to\; \frac{6x}{6} \;\to\; \frac{6}{6} = 1$$

<!-- zone-niveau factorielles : Première → BAC+1 -->
::: niveau Première
Dériver trois fois $x^3$ fait sortir le produit $3 \times 2 \times 1 = 6$ : $(x^3)' = 3x^2$, puis $(3x^2)' = 6x$, puis $(6x)' = 6$. En divisant $x^3$ par 6, on retrouve exactement 1 après trois dérivations.

Les dénominateurs 1, 2, 6, 24 sont les produits $1$, $2 \times 1$, $3 \times 2 \times 1$ et $4 \times 3 \times 2 \times 1$, appelés **factorielles** et notés $1!$, $2!$, $3!$, $4!$. **Ils sont là pour que chaque terme recopie une dérivée, et une seule.**
:::

::: niveau Terminale
Dériver $n$ fois $x^n$ fait sortir le produit $n \times (n-1) \times \dots \times 1 = n!$, la **factorielle** vue en dénombrement. Diviser par $n!$ annule ce facteur : dérivé $n$ fois, le terme

$$\frac{f^{(n)}(a)}{n!}\,(x-a)^n$$

vaut $f^{(n)}(a)$ en $a$, comme la fonction. **La factorielle est là pour que chaque terme recopie une dérivée, et une seule.**
:::

::: niveau BAC+1
Dériver $x^n$ $n$ fois fait sortir $n \times (n-1) \times \dots \times 1 = n!$ (« factorielle $n$ »). Diviser par $n!$ annule exactement ce facteur : le terme $\dfrac{f^{(n)}(a)}{n!}\,(x-a)^n$ a pour dérivée $n$-ième en $a$ la valeur $f^{(n)}(a)$, celle de la fonction. **La factorielle est là pour que chaque terme recopie une dérivée, et une seule.**
:::

::: facile
La **factorielle** de 3 s'écrit $3!$.
Elle vaut $3 \times 2 \times 1 = 6$.
On dérive 3 fois $x^3$ : on obtient 6.
On divise donc par 6 pour retrouver 1.
Les factorielles servent à copier chaque dérivée juste.
:::

## Le reste : l'erreur qu'on commet

<!-- zone-niveau reste-erreur : Première → BAC+1 -->
::: niveau Première
Un polynôme n'est presque jamais exactement la fonction : l'écart entre les deux s'appelle le **reste**. En $x = 0{,}5$, la tangente à $e^x$ en 0 donne $1{,}5$, alors que $e^{0{,}5} \approx 1{,}6487$ : le reste vaut environ $0{,}15$. Avec la parabole $P_2$, qui donne $1{,}625$, il tombe à environ $0{,}024$.

La formule de Taylor donne une **borne** du reste : on sait de combien, au plus, le calcul est faux, sans connaître la vraie valeur.
:::

::: niveau Terminale
Un polynôme n'est jamais exactement la fonction (sauf si elle est elle-même un polynôme) : l'écart $R = f(x) - P(x)$ s'appelle le **reste**.

La formule de Lagrange, étudiée après le bac et admise ici, donne ce reste. Il ressemble au premier terme oublié, avec une dérivée prise en un point $c$ entre $a$ et $x$. Pour la tangente $1 + x$ à $e^x$ en 0, en $x = 0{,}5$ :

$$R = e^{c} \times \frac{0{,}5^2}{2} \quad \text{avec } 0 < c < 0{,}5$$

La fonction exponentielle est croissante, donc $1 < e^c < e^{0{,}5} < 2$ et $0{,}125 < R < 0{,}25$. C'est un **encadrement** de l'erreur, obtenu sans connaître la vraie valeur ; le calcul direct $e^{0{,}5} - 1{,}5 \approx 0{,}149$ tombe bien dedans.
:::

::: niveau BAC+1
Un polynôme n'est jamais exactement la fonction (sauf si la fonction est elle-même un polynôme). L'écart s'appelle le **reste**.

La formule de Taylor avec reste de Lagrange dit que ce reste ressemble au **premier terme qu'on a oublié**, avec une dérivée prise quelque part entre $a$ et $x$. En pratique, cela donne une **borne** : on sait de combien, au plus, le calcul est faux, sans connaître la vraie valeur.
:::

C'est ce qui permet à un bureau d'études d'écrire « approximation valable à 0,001 mm près ».

```mermaid
flowchart TB
    F["Fonction f<br/>connue en a"] --> D["Dérivées en a :<br/>f(a), f′(a), f″(a)…"]
    D --> P["Polynôme de Taylor :<br/>chaque terme recopie<br/>une dérivée"]
    P --> C["Calcul avec + et ×<br/>seulement"]
    P --> R["Reste de Lagrange :<br/>borne de l'erreur"]
    R --> O["Choisir l'ordre<br/>qui tient la tolérance"]
```

> **À retenir** : le polynôme de Taylor d'ordre $n$ en $a$ a les mêmes $n$ premières dérivées que $f$ en $a$. Il copie la fonction autour de $a$, et l'erreur se borne avec le premier terme oublié.

::: facile
Le polynôme est un peu différent de la fonction.
Cet écart s'appelle le **reste**.
La formule de Taylor donne la taille maximale du reste.
On connaît alors la précision du calcul.
:::

# Les formules

## Le polynôme de Taylor

Pour une fonction $f$ dérivable $n$ fois en $a$, le **polynôme de Taylor d'ordre $n$** est :

$$P_n(x) = f(a) + f'(a)\,(x-a) + \frac{f''(a)}{2!}\,(x-a)^2 + \dots + \frac{f^{(n)}(a)}{n!}\,(x-a)^n$$

- $a$ : le point où l'on connaît la fonction et ses dérivées ;
- $f^{(k)}(a)$ : la dérivée $k$-ième, prise en $a$ ;
- $k!$ : la factorielle, par exemple $4! = 4 \times 3 \times 2 \times 1 = 24$.

Le symbole somme $\sum$ (« on additionne pour $k$ allant de 0 à $n$ ») condense l'écriture :

$$P_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}\,(x-a)^k$$

L'ordre 1 est la tangente. L'ordre 2 est le développement limité avec courbure du cours [dérivées et différentielles](derivees-differentielles.md).

Par exemple, pour $f(x) = e^{2x}$ en 0, on a $f(0) = 1$, $f'(0) = 2$ et $f''(0) = 4$. Donc $P_2(x) = 1 + 2x + 2x^2$.

::: demonstration Le polynôme recopie les dérivées

**Données.** $P_n(x) = \displaystyle\sum_{j=0}^{n} \frac{f^{(j)}(a)}{j!}\,(x-a)^j$, et un entier $k$ compris entre 0 et $n$.

**On cherche.** La dérivée $k$-ième de $P_n$ en $a$.

**Raisonnement.** Démonstration directe : on dérive $k$ fois chaque terme, puis on remplace $x$ par $a$.

:::: calcul Dériver k fois le terme de degré j
- [3] Si $j < k$, le terme disparaît : après $j$ dérivations il est constant, et la suivante donne 0.
- [4] Si $j > k$, il reste au moins un facteur $(x - a)$, nul en $x = a$ :

  $$\big((x-a)^j\big)^{(k)} = j\,(j-1) \cdots (j-k+1)\,(x-a)^{j-k}$$

- [4] Si $j = k$, il reste $k\,(k-1) \cdots 1 = k!$, sans $x$.
- [1] Un seul terme compte en $a$, et sa factorielle se simplifie :

  $$P_n^{(k)}(a) = \frac{f^{(k)}(a)}{k!} \times k! = f^{(k)}(a)$$

::::

**Conclusion.** $P_n$ a en $a$ la même valeur que $f$, et les mêmes dérivées jusqu'à l'ordre $n$.

**Source.** [Arnaud Bodin, *Développements limités*, Exo7, partie « Formules de Taylor »](https://exo7.emath.fr/cours/ch_dl.pdf)

:::

## Le reste de Lagrange : borner l'erreur

Si $f$ est dérivable $n + 1$ fois entre $a$ et $x$, il existe un nombre $c$ entre $a$ et $x$ tel que :

$$f(x) - P_n(x) = \frac{f^{(n+1)}(c)}{(n+1)!}\,(x-a)^{n+1}$$

On ne connaît pas $c$, et on n'en a pas besoin. Si $M$ est un majorant de $|f^{(n+1)}|$ entre $a$ et $x$ :

$$\big|f(x) - P_n(x)\big| \le M\,\frac{|x-a|^{n+1}}{(n+1)!}$$

Chaque morceau de la borne se comprend :

- $|x - a|^{n+1}$ : l'erreur fond très vite quand on se rapproche de $a$ ;
- $(n+1)!$ : elle grandit si vite que chaque ordre ajouté gagne beaucoup ;
- $M$ : plus la fonction « tourne » vite, plus il faut d'ordres.

Par exemple, pour $\sin x \approx x$ avec $|x| \le 0{,}3$, on prend $n = 2$, car le terme en $x^2$ est nul, et $M = 1$. L'erreur est d'au plus $0{,}3^3/6 = 0{,}0045$.

::: demonstration Le reste de Lagrange

**Données.** $f$ est dérivable $n + 1$ fois sur un intervalle qui contient $a$ et $b$, avec $b \neq a$.

**On cherche.** Un nombre $c$ entre $a$ et $b$ qui donne l'écart $f(b) - P_n(b)$.

**Raisonnement.** Démonstration directe : on construit une fonction nulle en $a$ et en $b$, puis on applique plusieurs fois le théorème de Rolle. Il dit qu'une fonction dérivable qui prend deux fois la même valeur a une dérivée nulle entre les deux points.

:::: calcul Une fonction auxiliaire
- [3] On choisit le nombre $K$ pour que la fonction $\varphi$ suivante soit nulle en $b$ :

  $$\varphi(t) = f(t) - P_n(t) - K\,\frac{(t-a)^{n+1}}{(n+1)!}$$

- [4] $P_n$ recopie les dérivées de $f$ en $a$, donc $\varphi$, $\varphi'$, …, $\varphi^{(n)}$ sont toutes nulles en $a$.
- [4] $\varphi$ est nulle en $a$ et en $b$ : $\varphi'$ s'annule entre les deux, en $c_1$. Puis $\varphi'$ est nulle en $a$ et en $c_1$ : $\varphi''$ s'annule entre les deux. On recommence jusqu'à $\varphi^{(n+1)}(c) = 0$.
- [4] $P_n$ est de degré $n$ au plus, donc sa dérivée d'ordre $n + 1$ est nulle :

  $$\varphi^{(n+1)}(t) = f^{(n+1)}(t) - K$$

- [1] En $c$, on trouve $K = f^{(n+1)}(c)$. Comme $\varphi(b) = 0$ :

  $$f(b) - P_n(b) = \frac{f^{(n+1)}(c)}{(n+1)!}\,(b-a)^{n+1}$$

::::

**La borne.** On prend la valeur absolue et on remplace $|f^{(n+1)}(c)|$ par son majorant $M$.

**Conclusion.** Le reste a la forme du premier terme oublié, avec la dérivée prise en $c$. L'erreur est dans l'unité de $f$.

**Source.** [Arnaud Bodin, *Développements limités*, Exo7, théorème 2 et corollaire 1](https://exo7.emath.fr/cours/ch_dl.pdf) (la preuve de ce cours passe par une intégrale) · [Arnaud Bodin, Niels Borne et Laura Desideri, *Dérivée d'une fonction*, Exo7, théorème de Rolle](https://exo7.emath.fr/cours/ch_derivee.pdf)

:::

**Ce que cela représente.**

- **Données.** L'erreur réelle $|f(x) - P_n(x)|$, qu'on ne connaît pas, et le premier terme oublié.
- **Méthode.** On remplace la dérivée inconnue par son pire cas : $|f^{(n+1)}(c)| \le M$.
- **Résultat.** $|f(x) - P_n(x)| \le M\,|x-a|^{n+1}/(n+1)!$ : c'est la taille du premier terme oublié, dans le pire des cas.
- **Interprétation.** Dans l'exemple travaillé, la borne est toujours **juste au-dessus** de l'erreur réelle.

## Les développements à connaître (en 0)

L'exponentielle garde toutes les puissances :

$$e^x = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \dots + \frac{x^n}{n!} + \dots$$

Le sinus garde les puissances impaires, le cosinus les puissances paires, avec des signes alternés :

$$\sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \dots \qquad \cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \dots$$

Le logarithme n'a pas de factorielle :

$$\ln(1 + x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \dots \quad (-1 < x \le 1)$$

Pour une puissance quelconque $\alpha$ :

$$(1 + x)^\alpha = 1 + \alpha x + \frac{\alpha(\alpha-1)}{2}\,x^2 + \dots \quad (-1 < x < 1)$$

Ce dernier contient $\sqrt{1+x}$ avec $\alpha = \frac{1}{2}$, et $\dfrac{1}{1+x}$ avec $\alpha = -1$. Par exemple, $\dfrac{1}{1+x} \approx 1 - x + x^2$.

::: demonstration D'où viennent les coefficients

**Données.** Les cinq fonctions, dérivables autant de fois qu'on veut près de 0.

**On cherche.** Leurs dérivées successives en 0, puis les coefficients $\dfrac{f^{(k)}(0)}{k!}$.

**Raisonnement.** Démonstration directe : on dérive plusieurs fois et on repère la règle.

:::: calcul Les dérivées en 0
- [3] Pour $e^x$, toutes les dérivées valent $e^0 = 1$ : le coefficient est $\dfrac{1}{k!}$.
- [4] Pour $\sin x$, les dérivées sont $\cos x$, $-\sin x$, $-\cos x$, puis $\sin x$. En 0, on lit 0, 1, 0, −1, puis cela recommence. Pour $\cos x$, on lit 1, 0, −1, 0.
- [4] Pour $\ln(1+x)$, la première dérivée est $(1+x)^{-1}$. Chaque dérivation fait ensuite descendre l'exposant :

  $$f^{(k)}(x) = (-1)^{k-1}\,(k-1)!\,(1+x)^{-k}$$

- [4] En 0, on divise par $k!$, et $\dfrac{(k-1)!}{k!} = \dfrac{1}{k}$. Le coefficient est $\dfrac{(-1)^{k-1}}{k}$.
- [1] Pour $(1+x)^\alpha$, les deux premières dérivées en 0 sont :

  $$f'(0) = \alpha \qquad f''(0) = \alpha\,(\alpha - 1)$$

::::

**Conclusion.** On retrouve les coefficients des cinq développements. On admet que la somme sans fin redonne exactement la fonction sur l'intervalle indiqué.

**Source.** [Arnaud Bodin, *Développements limités*, Exo7, partie « DL des fonctions usuelles à l'origine »](https://exo7.emath.fr/cours/ch_dl.pdf)

:::

**Ce que cela représente.**

- **Données.** La courbe de $\sin x$ et ses polynômes de Taylor en 0 d'ordre 1, 3, 5 et 7.
- **Méthode.** On compare en $x = \pi$, où $\sin \pi = 0$, avec $P_7(x) = x - x^3/3! + x^5/5! - x^7/7!$.
- **Résultat.** $|P_7(\pi) - \sin \pi| \approx 0{,}08$, alors que $P_1(\pi) = \pi \approx 3{,}14$.
- **Interprétation.** Chaque ordre recopie une ondulation de plus, mais aucun polynôme ne suit $\sin x$ partout : il finit par partir vers l'infini. **Taylor est une approximation locale.**

![sin x et ses polynômes de Taylor en 0 d'ordre 1 (x), 3, 5 et 7 ; chacun suit la courbe un peu plus loin avant de s'en écarter ; à l'ordre 7, l'écart en x = π est d'environ 0,08](img/tay-sin.svg)

## Tableau des symboles

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $a$ | point où l'on copie la fonction | rayon nominal, angle 0 |
| $x - a$ | écart au point de copie | petit déplacement, petite corde |
| $n!$ | factorielle : $1 \times 2 \times \dots \times n$ | $5! = 120$ |
| $P_n$ | polynôme de Taylor d'ordre $n$ | calcul de $\cos$ dans une commande numérique |
| $M$ | majorant de la dérivée $(n+1)$-ième | $e^{0{,}2} < 1{,}25$ |
| reste | $f(x) - P_n(x)$, l'erreur commise | terme négligé dans la flèche d'une corde |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    D["Différentielle (F111) :<br/>ordre 1, la tangente"] --> T["Taylor :<br/>ordre n + reste"]
    S["Suites :<br/>sommes de termes"] --> T
    T --> I["Intégrer sans primitive :<br/>∫ e⁻ˣ² dx (loi normale)"]
    T --> Q["Linéariser :<br/>sin θ ≈ θ (équa diff)"]
    T --> V["Plusieurs variables (F311) :<br/>Taylor à 2 variables"]
    T --> G["FAO :<br/>tolérance de corde"]
```

Le cours [dérivées et différentielles](derivees-differentielles.md) s'arrêtait à l'ordre 2 et chiffrait l'erreur avec « le premier terme négligé ». La formule de Taylor généralise les deux : n'importe quel ordre, et une borne sûre. Elle s'appuie sur les [suites](suites-limites.md) : un développement est une somme de termes de plus en plus petits.

Elle sert ensuite partout où une fonction gêne :

- **Intégrer une fonction sans primitive.** $e^{-x^2}$, la courbe de la [loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md), n'a pas de primitive usuelle. On remplace $e^{-x^2}$ par $1 - x^2 + \frac{x^4}{2} - \frac{x^6}{6} + \dots$ et on intègre terme à terme ([calcul intégral](calcul-integral.md)) :

  $$\int_0^1 e^{-x^2}\,\mathrm{d}x \approx 1 - \frac{1}{3} + \frac{1}{10} - \frac{1}{42} + \frac{1}{216} - \frac{1}{1320} + \frac{1}{9360} \approx 0{,}74684$$

  pour une valeur exacte $\approx 0{,}74682$.
- **Linéariser une équation.** Dans les [équations différentielles](equations-differentielles.md), $\sin\theta \approx \theta$ rend linéaire l'équation d'un pendule ; Taylor dit jusqu'à quel angle c'est permis.
- **Plusieurs variables.** La différentielle totale du cours [F311](fonctions-plusieurs-variables.md) est l'ordre 1 de Taylor pour une fonction de deux variables.
- **Géométrie des parcours d'outil.** Remplacer un arc par des segments, c'est l'exercice pivot ; les [courbes paramétrées](../fil-2-geometrie-vecteurs/courbes-parametrees.md) en sont la suite.

# Exemple travaillé

**Calculer $e^{0{,}2}$ avec seulement des multiplications et des additions, et garantir la précision.**

**Étape 1, les dérivées en 0.** Toutes les dérivées de $e^x$ sont $e^x$, donc valent 1 en 0 :

$$P_n(x) = 1 + x + \frac{x^2}{2} + \frac{x^3}{6} + \dots + \frac{x^n}{n!}$$

**Étape 2, les approximations successives en $x = 0{,}2$.**

$$P_1(0{,}2) = 1 + 0{,}2 = 1{,}2$$

$$P_2(0{,}2) = 1{,}2 + \frac{0{,}04}{2} = 1{,}22$$

$$P_3(0{,}2) = 1{,}22 + \frac{0{,}008}{6} \approx 1{,}221\,333$$

**Étape 3, la borne de Lagrange.** La dérivée $(n+1)$-ième est encore $e^x$ ; entre 0 et 0,2 elle vaut au plus $e^{0{,}2}$. Sans calculatrice, on sait que $e < 3$, donc $e^{0{,}2} < 3^{0{,}2} \approx 1{,}246$ ; on prend $M = 1{,}25$.

$$|R_1| \le 1{,}25 \times \frac{0{,}2^2}{2} = 0{,}025$$

$$|R_2| \le 1{,}25 \times \frac{0{,}2^3}{6} \approx 0{,}001\,67$$

$$|R_3| \le 1{,}25 \times \frac{0{,}2^4}{24} \approx 0{,}000\,083$$

**Étape 4, comparer avec la vraie valeur.** $e^{0{,}2} \approx 1{,}221\,403$. Les erreurs réelles valent $\approx 0{,}0214$ ; $\approx 0{,}0014$ et $\approx 0{,}000\,069$ : **chacune est sous sa borne**. À l'ordre 3, on garantit une erreur inférieure à 0,0001, sans connaître la vraie valeur.

![1. eˣ, P₁ = 1 + x et P₂ = 1 + x + x²/2 entre −0,6 et 1, lecture en x = 0,2. 2. En échelle logarithmique, pour les ordres 1, 2 et 3 : borne de Lagrange 0,025 ; 0,0017 ; 0,00008 et erreur réelle 0,0214 ; 0,0014 ; 0,00007](img/tay-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** Autour de 0,2, la tangente $P_1$ (orange) passe déjà près de $e^x$, et la parabole $P_2$ (vert) s'en écarte à peine jusqu'à 1.
- **Panneau 2.** Chaque barre bleue est l'erreur réelle en $x = 0{,}2$, chaque barre grise en pointillés la borne de Lagrange, en échelle logarithmique (chaque graduation est 10 fois plus petite).
- **Gain par ordre.** $0{,}0214 / 0{,}0014 \approx 15$ puis $0{,}0014 / 0{,}000\,069 \approx 20$.
- **Interprétation.** Chaque ordre gagne un facteur 15 à 20, et la borne reste toujours juste au-dessus de l'erreur.

# Pièges classiques

> **Piège classique** : oublier la factorielle.
>
> - **Copie fautive.** « Le terme d'ordre 3 de $e^x$ est $\dfrac{x^3}{3}$. »
> - **Diagnostic.** Dérivé trois fois, ce terme donne 2, alors que la dérivée troisième de $e^x$ en 0 vaut 1.
> - **Correction.** On divise par $3! = 6$ : le terme est $\dfrac{x^3}{6}$.

> **Piège n°2** : utiliser le développement loin du point.
>
> - **Copie fautive.** « $\ln(1 + 3) \approx 3 - 3^2/2 = -1{,}5$. »
> - **Diagnostic.** $\ln 4$ est positif. La valeur $x = 3$ est très loin de 0.
> - **Correction.** On développe près d'une valeur connue, et on borne le reste sur l'intervalle utilisé.

> **Piège n°3** : travailler en degrés.
>
> - **Copie fautive.** « $\sin 5° \approx 5$. »
> - **Diagnostic.** Les développements du sinus et du cosinus supposent un angle en **radians**.
> - **Correction.** $5° \approx 0{,}0873$ rad, donc $\sin 5° \approx 0{,}0873$.

> **Piège n°4** : garder $x$ au lieu de $x - a$.
>
> - **Copie fautive.** « Pour $\sqrt{x}$ en $a = 9$, $P_1(x) = 3 + \dfrac{x}{6}$. »
> - **Diagnostic.** En $x = 9$, ce polynôme donne 4,5 au lieu de 3.
> - **Correction.** $P_1(x) = 3 + \dfrac{x - 9}{6}$. On vérifie toujours que $P_n(a) = f(a)$.

> **Piège n°5** : prendre $M$ au mauvais endroit.
>
> - **Copie fautive.** « Pour $e^x$ sur $[0 \,; 1]$, je prends $M = e^0 = 1$. »
> - **Diagnostic.** L'exponentielle croît : elle dépasse 1 dans tout l'intervalle.
> - **Correction.** $M$ majore la dérivée sur **tout** l'intervalle : ici $M = e$, ou 3 pour rester simple.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Calculer e^0,1 avec un polynôme

**Difficulté : 1/5**

Une commande numérique ne sait faire que les quatre opérations. On veut $e^{0{,}1}$.

1. Écrire le polynôme de Taylor $P_3$ de $f(x) = e^x$ en $a = 0$.
2. Calculer $P_3(0{,}1)$ et comparer à la valeur exacte $e^{0{,}1} \approx 1{,}105\,171$.

**Solution**

1. **Toutes les dérivées valent $e^x$**, donc 1 en 0 :

   $$P_3(x) = 1 + x + \frac{x^2}{2} + \frac{x^3}{6}$$

2. **En $x = 0{,}1$.**

   $$P_3(0{,}1) = 1 + 0{,}1 + 0{,}005 + 0{,}000\,167 \approx 1{,}105\,167$$

   L'écart avec la valeur exacte est d'environ $4 \times 10^{-6}$ : c'est l'ordre du terme suivant, $\frac{0{,}1^4}{24} \approx 4{,}2 \times 10^{-6}$.

::: demonstration

**Données.** $f(x) = e^x$, développée en $a = 0$ à l'ordre 3, puis calculée en $x = 0{,}1$.

**On cherche.** $P_3(x)$, puis $P_3(0{,}1)$.

**Raisonnement.** Démonstration directe : on applique la formule du polynôme de Taylor.

:::: calcul Le polynôme d'ordre 3
- [3] La dérivée de $e^x$ est $e^x$, donc chaque dérivée en 0 vaut 1 :

  $$P_3(x) = \frac{1}{0!} + \frac{x}{1!} + \frac{x^2}{2!} + \frac{x^3}{3!}$$

- [4] Les factorielles valent $0! = 1$, $1! = 1$, $2! = 2$ et $3! = 6$.
- [1] On obtient :

  $$P_3(x) = 1 + x + \frac{x^2}{2} + \frac{x^3}{6}$$

::::

**Application numérique.** $P_3(0{,}1) = 1 + 0{,}1 + 0{,}005 + 0{,}000\,167 \approx 1{,}105\,167$.

**Conclusion.** $P_3(0{,}1) \approx 1{,}105\,167$, à environ $4 \times 10^{-6}$ de $e^{0{,}1}$.

:::

```python run
from math import exp, factorial

POINT = 0.1
ORDER = 3

estimate = sum(POINT**k / factorial(k) for k in range(ORDER + 1))
text = (f"P3(0,1) = {estimate:.6f} ; e^0,1 = {exp(POINT):.6f} ; "
        f"écart {exp(POINT) - estimate:.1e}")
print(text.replace(".", ","))
next_term = POINT**(ORDER + 1) / factorial(ORDER + 1)
print(f"terme suivant : {next_term:.1e}".replace(".", ","))
```

![La courbe y = eˣ et son polynôme de Taylor d'ordre 3 en 0, P₃(x) = 1 + x + x²/2 + x³/6, pour x de −2 à 2 ; en x = 0,1, les deux valent 1,10517](img/tay-expo.svg)

**Sur le graphe.**

- **Courbes confondues.** Entre −1 et 1, la courbe bleue et le polynôme orange ne se distinguent pas.
- **Point violet.** En $x = 0{,}1$, l'écart de $4 \times 10^{-6}$ est invisible à cette échelle.
- **Interprétation.** Loin de 0, le polynôme décroche : à $x = 2$, il donne 6,33 au lieu de 7,39. On développe toujours près du point utile.

## Exercice 2 — Racine carrée sans calculatrice

**Difficulté : 2/5**

On veut $\sqrt{102}$ avec 5 décimales, en développant $f(x) = \sqrt{x}$ en $a = 100$ (où la racine est connue).

1. Calculer $f'$, $f''$, $f'''$ et leurs valeurs en 100.
2. Écrire $P_1$ et $P_2$ en $a = 100$, puis calculer $P_1(102)$ et $P_2(102)$.
3. Borner l'erreur de $P_2(102)$ avec le reste de Lagrange. Les 5 décimales sont-elles garanties ?

**Solution**

1. **Les dérivées.** $f(x) = x^{1/2}$ :

   $$f'(x) = \frac{1}{2\sqrt{x}} \qquad f''(x) = -\frac{1}{4\,x^{3/2}} \qquad f'''(x) = \frac{3}{8\,x^{5/2}}$$

   En 100, $f(100) = 10$ et :

   $$f'(100) = \frac{1}{20} = 0{,}05 \qquad f''(100) = -\frac{1}{4000} = -0{,}000\,25$$

2. **Les polynômes**, avec $x - a = 2$ :

   $$P_1(102) = 10 + 0{,}05 \times 2 = 10{,}1$$

   $$P_2(102) = 10{,}1 + \frac{-0{,}000\,25}{2} \times 2^2 = 10{,}1 - 0{,}0005 = 10{,}0995$$

3. **La borne.** $f'''$ décroît, donc entre 100 et 102 elle est au plus :

   $$f'''(100) = \frac{3}{8 \times 100\,000} = 0{,}000\,003\,75$$

   Donc :

   $$|R_2| \le 0{,}000\,003\,75 \times \frac{2^3}{3!} = 0{,}000\,005$$

   L'erreur est d'au plus 0,000 005 : $\sqrt{102} \approx 10{,}0995$ à $5 \times 10^{-6}$ près. Les **5 décimales** sont garanties à une unité près sur la dernière. (Valeur exacte : $\sqrt{102} \approx 10{,}099\,505$, erreur réelle $\approx 0{,}000\,004\,9$, juste sous la borne.)

::: demonstration

**Données.** $f(x) = \sqrt{x}$, développée en $a = 100$, avec un écart $h = 2$.

**On cherche.** $P_1(a + h)$, $P_2(a + h)$ et une borne de l'erreur du second.

**Raisonnement.** Démonstration directe : les dérivées donnent le polynôme, puis le reste de Lagrange borne l'erreur.

:::: calcul Le polynôme et son erreur
- [3] On écrit $f(x) = x^{1/2}$ et on dérive trois fois :

  $$f'(x) = \frac{1}{2}\,x^{-1/2} \qquad f''(x) = -\frac{1}{4}\,x^{-3/2} \qquad f'''(x) = \frac{3}{8}\,x^{-5/2}$$

- [4] On prend ces dérivées en $a$ et on applique la formule à l'ordre 2 :

  $$P_2(a + h) = \sqrt{a} + \frac{h}{2\sqrt{a}} - \frac{h^2}{8\,a\sqrt{a}}$$

- [1] $f'''$ est positive et décroissante, donc son maximum sur $[a \,; a + h]$ est $f'''(a)$ :

  $$0 < f(a + h) - P_2(a + h) \le \frac{3}{8\,a^2\sqrt{a}} \times \frac{h^3}{6}$$

::::

**Application numérique.** On remplace $a$ par 100 et $h$ par 2 :

$$P_1 = 10{,}1 \qquad P_2 = 10{,}1 - 0{,}0005 = 10{,}0995 \qquad \text{borne} : 5 \times 10^{-6}$$

**Conclusion.** $\sqrt{102} \approx 10{,}0995$, par défaut, à moins de $5 \times 10^{-6}$ près.

:::

```python run
from math import sqrt, factorial

A = 100
STEP = 2
value_at_a = sqrt(A)
first_derivative = 1 / (2 * sqrt(A))
second_derivative = -1 / (4 * A**1.5)
third_derivative_max = 3 / (8 * A**2.5)
p1 = value_at_a + first_derivative * STEP
p2 = p1 + second_derivative * STEP**2 / factorial(2)
error_bound = third_derivative_max * STEP**3 / factorial(3)
exact_value = sqrt(A + STEP)
real_error = exact_value - p2
results = f"P1 = {p1:.1f} ; P2 = {p2:.4f} ; √102 = {exact_value:.6f}"
errors = f"erreur réelle = {real_error:.1e} ; borne = {error_bound:.1e}"
print(results.replace(".", ","))
print(errors.replace(".", ","))
```

![1. √x entre 60 et 140 avec sa tangente P₁ et sa parabole P₂ en 100, confondues sur tout le tracé. 2. Zoom en x = 102 : P₁ = 10,1 est 0,0005 au-dessus ; P₂ = 10,0995 et √102 ≈ 10,099505 sont séparés de 0,000005, invisible à cette échelle](img/tay-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** Entre 60 et 140, la tangente et la parabole en 100 restent si près de $\sqrt{x}$ qu'on les distingue à peine.
- **Panneau 2.** En $x = 102$, la tangente est au-dessus de la vraie valeur : $P_1(102) - \sqrt{102} \approx 10{,}1 - 10{,}0995 = 0{,}0005$.
- **Parabole.** $\sqrt{102} - P_2(102) \approx 0{,}000\,005$ : cent fois plus proche, les deux marques se superposent.
- **Interprétation.** Un ordre de plus divise ici l'erreur par 100.

## Exercice 3 — Combien de termes pour calculer un cosinus ?

**Difficulté : 3/5**

Une commande numérique calcule $\cos x$ pour $x$ entre 0 et $\frac{\pi}{4}$ (les autres angles s'y ramènent par symétrie) avec le polynôme

$$P_{2m}(x) = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \dots \pm \frac{x^{2m}}{(2m)!}$$

On exige une erreur inférieure à $10^{-9}$.

1. Montrer que l'erreur est au plus $\dfrac{(\pi/4)^{2m+2}}{(2m+2)!}$.
2. Calculer cette borne pour $2m = 2, 4, 6, 8, 10$. Combien de termes faut-il ?

**Solution**

1. **Majorant des dérivées.** Toutes les dérivées de $\cos$ sont $\pm\cos$ ou $\pm\sin$, donc $|f^{(k)}| \le 1$ : $M = 1$. Le terme en $x^{2m+1}$ est nul (puissance impaire), donc $P_{2m} = P_{2m+1}$, et on peut utiliser le reste d'ordre $2m + 1$ :

   $$|R| \le 1 \times \frac{|x|^{2m+2}}{(2m+2)!} \le \frac{(\pi/4)^{2m+2}}{(2m+2)!}$$

2. **Les bornes**, avec $\pi/4 \approx 0{,}785$ :

   | Dernier terme gardé | Borne de l'erreur | Tenu ? |
   |---|---|---|
   | $x^2$ | $\dfrac{0{,}785^4}{4!} \approx 0{,}016$ | non |
   | $x^4$ | $\frac{0{,}785^6}{6!} \approx 3{,}3 \times 10^{-4}$ | non |
   | $x^6$ | $\frac{0{,}785^8}{8!} \approx 3{,}6 \times 10^{-6}$ | non |
   | $x^8$ | $\frac{0{,}785^{10}}{10!} \approx 2{,}5 \times 10^{-8}$ | non |
   | $x^{10}$ | $\frac{0{,}785^{12}}{12!} \approx 1{,}2 \times 10^{-10}$ | **oui** |

   Il faut aller jusqu'au terme en $x^{10}$, soit **6 termes** ($1$, $x^2$, $x^4$, $x^6$, $x^8$, $x^{10}$). C'est pour cela qu'on ramène l'angle entre 0 et $\frac{\pi}{4}$ : sur $[0 \,; \pi]$, il en faudrait bien plus.

```python run
from math import cos, pi, factorial

X_MAX = pi / 4
for m in range(1, 6):
    degree = 2 * m
    terms = [(-1)**k * X_MAX**(2 * k) / factorial(2 * k)
             for k in range(m + 1)]
    real_error = abs(cos(X_MAX) - sum(terms))
    error_bound = X_MAX**(degree + 2) / factorial(degree + 2)
    text = f"x^{degree:<2} : erreur {real_error:.1e}, borne {error_bound:.1e}"
    print(text.replace(".", ","))
```

::: demonstration

**Données.** $\cos$ sur $[0 \,; X]$ avec $X = \dfrac{\pi}{4}$, polynôme $P_{2m}$. L'erreur doit rester sous $10^{-9}$.

**On cherche.** Une borne de l'erreur et le plus petit degré qui convient.

**Raisonnement.** Démonstration directe : le reste de Lagrange donne une borne, qu'on calcule pour les degrés successifs.

:::: calcul La borne du reste
- [3] Toutes les dérivées de $\cos$ sont $\pm\cos$ ou $\pm\sin$. Le majorant est donc $M = 1$.
- [4] La dérivée d'ordre $2m + 1$ en 0 vaut $\pm\sin 0 = 0$. Le polynôme d'ordre $2m + 1$ est donc encore $P_{2m}$, et le reste contient $x^{2m+2}$ :

  $$|\cos x - P_{2m}(x)| \le \frac{x^{2m+2}}{(2m+2)!}$$

- [1] Cette borne croît avec $x$ ; le pire cas est $x = X$ :

  $$|\cos x - P_{2m}(x)| \le \frac{X^{2m+2}}{(2m+2)!}$$

::::

**Application numérique.** La borne vaut environ $2{,}5 \times 10^{-8}$ pour $2m = 8$, et $1{,}2 \times 10^{-10}$ pour $2m = 10$.

**Conclusion.** Il faut aller jusqu'au terme en $x^{10}$, soit 6 termes, pour garantir une erreur inférieure à $10^{-9}$.

:::

```python run
from math import pi, factorial

X_MAX = pi / 4
TOLERANCE = 1e-9
for degree in range(2, 12, 2):
    error_bound = X_MAX**(degree + 2) / factorial(degree + 2)
    verdict = "convient" if error_bound < TOLERANCE else "trop grande"
    text = f"2m = {degree:2d} : borne {error_bound:.1e}, {verdict}"
    print(text.replace(".", ","))
```

![1. cos x, P₂ = 1 − x²/2 et P₄ entre 0 et π ; dans la zone utile [0 ; π/4], les trois courbes sont confondues. 2. Borne de l'erreur sur [0 ; π/4] en échelle log : 0,016 ; 3,3·10⁻⁴ ; 3,6·10⁻⁶ ; 2,5·10⁻⁸ ; 1,2·10⁻¹⁰ ; seule la dernière passe sous 10⁻⁹](img/tay-graphe-ex2.svg)

**Sur le graphe.**

- **Panneau 1.** Dans la zone utile (bande bleue, de 0 à $\pi/4$), $P_2$ et $P_4$ sont déjà collés à $\cos x$ ; ils ne s'en écartent qu'au-delà de $\pi/2$.
- **Panneau 2.** En échelle logarithmique, chaque paire de termes ajoutée fait descendre la borne de deux graduations environ : $2{,}5 \times 10^{-8} / 1{,}2 \times 10^{-10} \approx 200$.
- **Interprétation.** Seule la barre de $P_{10}$ (verte) passe sous la ligne rouge de $10^{-9}$.

## Exercice 4 — Déformation vraie ou nominale ?

**Difficulté : 3/5**

Dans un essai de traction, une éprouvette de longueur $L_0$ s'allonge jusqu'à $L$. La **déformation nominale** vaut $\varepsilon = \dfrac{L - L_0}{L_0}$ ; la **déformation vraie** vaut $\ln(1 + \varepsilon)$.

1. Écrire le développement de $\ln(1 + \varepsilon)$ en 0 à l'ordre 3.
2. Calculer la déformation vraie pour $\varepsilon = 0{,}05$ avec ce développement, puis la comparer à la valeur exacte.
3. L'écart relatif entre $\varepsilon$ et $\ln(1 + \varepsilon)$ vaut environ $\frac{\varepsilon}{2}$. Jusqu'à quel allongement reste-t-il sous 1 % ?

**Solution**

1. **Développement usuel.**

   $$\ln(1 + \varepsilon) = \varepsilon - \frac{\varepsilon^2}{2} + \frac{\varepsilon^3}{3} + \dots$$

2. **Pour $\varepsilon = 0{,}05$.**

   $$\ln 1{,}05 \approx 0{,}05 - 0{,}001\,25 + 0{,}000\,042 = 0{,}048\,792$$

   La valeur exacte est $0{,}048\,790$ : l'erreur est de $2 \times 10^{-6}$.

3. **Seuil.** $\frac{\varepsilon}{2} \le 0{,}01$ donne $\varepsilon \le 0{,}02$ : jusqu'à 2 % d'allongement, la déformation nominale suffit.

::: demonstration

**Données.** $g(\varepsilon) = \ln(1 + \varepsilon)$ au voisinage de 0. Déformation $\varepsilon = 0{,}05$, puis écart relatif toléré $\eta = 0{,}01$.

**On cherche.** Le développement d'ordre 3, la valeur pour 0,05, puis l'allongement maximal.

**Raisonnement.** Démonstration directe : dérivées successives en 0, puis comparaison de $\varepsilon$ et de son logarithme.

:::: calcul Le développement et le seuil
- [3] On dérive trois fois :

  $$g'(\varepsilon) = \frac{1}{1 + \varepsilon} \qquad g''(\varepsilon) = -\frac{1}{(1 + \varepsilon)^2} \qquad g'''(\varepsilon) = \frac{2}{(1 + \varepsilon)^3}$$

- [4] En 0, on lit $g(0) = 0$, $g'(0) = 1$, $g''(0) = -1$ et $g'''(0) = 2$ :

  $$P_3(\varepsilon) = \varepsilon - \frac{\varepsilon^2}{2} + \frac{2\,\varepsilon^3}{6} = \varepsilon - \frac{\varepsilon^2}{2} + \frac{\varepsilon^3}{3}$$

- [4] L'écart entre $\varepsilon$ et $\ln(1 + \varepsilon)$ est donc proche de $\dfrac{\varepsilon^2}{2}$. On le rapporte à $\varepsilon$ :

  $$\frac{\varepsilon - \ln(1 + \varepsilon)}{\varepsilon} \approx \frac{\varepsilon}{2}$$

- [1] On veut cet écart relatif au plus égal à $\eta$ :

  $$\varepsilon \le 2\eta$$

::::

**Application numérique.** $P_3(0{,}05) = 0{,}05 - 0{,}001\,25 + 0{,}000\,042 \approx 0{,}048\,792$, et $2\eta = 0{,}02$.

**Conclusion.** Pour 5 % d'allongement, la déformation vraie vaut 0,0488. La déformation nominale reste à 1 % près jusqu'à 2 % d'allongement.

:::

```python run
from math import log

STRAIN = 0.05
RELATIVE_TOLERANCE = 0.01
CANDIDATES = (0.01, 0.02, 0.03)

series = STRAIN - STRAIN**2 / 2 + STRAIN**3 / 3
text = f"développement : {series:.6f} ; exact : {log(1 + STRAIN):.6f}"
print(text.replace(".", ","))
for strain in CANDIDATES:
    true_strain = log(1 + strain)
    gap = (strain - true_strain) / true_strain
    text = (f"ε = {strain} : écart relatif {100 * gap:.2f} % "
            f"(tolérance {100 * RELATIVE_TOLERANCE:.0f} %)")
    print(text.replace(".", ","))
```

![La déformation vraie ln(1 + ε), la déformation nominale ε et l'approximation ε − ε²/2, pour ε de 0 à 0,3 ; en ε = 0,05, la déformation vraie vaut 0,04879](img/tay-deformation.svg)

**Sur le graphe.**

- **Droite orange.** La déformation nominale $\varepsilon$, tangente en 0 à la courbe bleue.
- **Courbe bleue.** La déformation vraie, toujours en dessous : $\ln(1 + \varepsilon) < \varepsilon$.
- **Tirets verts.** $\varepsilon - \frac{\varepsilon^2}{2}$ colle à la courbe bleue bien plus loin que la droite.
- **Interprétation.** Pour un acier qui s'allonge de 20 % avant rupture, confondre les deux fausse le résultat de près de 10 %.

## Exercice 5 — Intégrer une fonction sans primitive

**Difficulté : 4/5**

La fonction $x \mapsto e^{-x^2}$, qui intervient dans la loi normale des écarts de mesure, n'a pas de primitive exprimable avec les fonctions usuelles. On veut pourtant $I = \displaystyle\int_0^1 e^{-x^2}\,\mathrm{d}x$ à $10^{-3}$ près.

1. À partir de $e^u = 1 + u + \frac{u^2}{2} + \frac{u^3}{6} + \frac{u^4}{24} + R_4(u)$, avec $u = -x^2$, écrire un polynôme qui approche $e^{-x^2}$.
2. Pour $u \le 0$, montrer avec le reste de Lagrange que $\lvert R_4(u)\rvert \le \frac{\lvert u\rvert^5}{120}$.
3. Intégrer le polynôme sur $[0 \,; 1]$ et majorer l'erreur. La précision est-elle atteinte ?

**Solution**

1. **Substitution.**

   $$e^{-x^2} \approx 1 - x^2 + \frac{x^4}{2} - \frac{x^6}{6} + \frac{x^8}{24}$$

2. **Reste de Lagrange.** $R_4(u) = \frac{e^{c}}{5!}\,u^5$ avec $c$ entre $u$ et 0, donc $c \le 0$ et $e^c \le 1$.

3. **Intégration terme à terme.**

   $$\int_0^1 \left(1 - x^2 + \frac{x^4}{2} - \frac{x^6}{6} + \frac{x^8}{24}\right)\mathrm{d}x = 1 - \frac{1}{3} + \frac{1}{10} - \frac{1}{42} + \frac{1}{216} \approx 0{,}747\,49$$

   L'erreur est au plus :

   $$\int_0^1 \frac{x^{10}}{120}\,\mathrm{d}x = \frac{1}{1\,320} \approx 0{,}000\,76$$

   C'est sous $10^{-3}$. La valeur exacte est $0{,}746\,82$.

::: demonstration

**Données.** $I = \displaystyle\int_0^1 e^{-x^2}\,\mathrm{d}x$, à calculer à $10^{-3}$ près. On développe $e^u$ à l'ordre 4 avec $u = -x^2$.

**On cherche.** Une valeur approchée de $I$ et un majorant de l'erreur.

**Raisonnement.** Démonstration directe : développement de l'exponentielle, reste de Lagrange, puis intégration d'une inégalité.

:::: calcul Du développement à l'intégrale
- [3] On remplace $u$ par $-x^2$ dans le développement de $e^u$ :

  $$Q(x) = 1 - x^2 + \frac{x^4}{2} - \frac{x^6}{6} + \frac{x^8}{24}$$

- [4] Le reste vaut $\dfrac{e^c}{5!}\,u^5$ avec $c$ entre $u$ et 0. Comme $u \le 0$, on a $e^c \le 1$ :

  $$\left\lvert e^{-x^2} - Q(x) \right\rvert \le \frac{x^{10}}{120}$$

- [4] On intègre $Q$ terme à terme, avec $\int_0^1 x^p\,\mathrm{d}x = \dfrac{1}{p + 1}$ :

  $$\int_0^1 Q(x)\,\mathrm{d}x = 1 - \frac{1}{3} + \frac{1}{10} - \frac{1}{42} + \frac{1}{216}$$

- [1] On intègre aussi l'inégalité du reste :

  $$\left\lvert I - \int_0^1 Q(x)\,\mathrm{d}x \right\rvert \le \frac{1}{120} \times \frac{1}{11} = \frac{1}{1\,320}$$

::::

**Application numérique.** La somme vaut environ 0,747 487, et $1/1\,320 \approx 0{,}000\,76$, sous la tolérance de $10^{-3}$.

**Conclusion.** $I \approx 0{,}7475$, à moins de 0,000 76 près. La valeur exacte est 0,746 82.

:::

```python run
from math import erf, factorial, pi, sqrt

ORDER = 4  # dernier terme du développement de exp
TOLERANCE = 1e-3

terms = [(-1)**k / ((2 * k + 1) * factorial(k)) for k in range(ORDER + 1)]
series_integral = sum(terms)
error_bound = 1 / ((2 * ORDER + 3) * factorial(ORDER + 1))
exact = sqrt(pi) / 2 * erf(1)

print(f"intégrale du polynôme : {series_integral:.6f}".replace(".", ","))
text = f"majorant de l'erreur : {error_bound:.6f} (tolérance {TOLERANCE})"
print(text.replace(".", ","))
text = (f"valeur exacte : {exact:.6f} ; écart réel "
        f"{series_integral - exact:.6f}")
print(text.replace(".", ","))
```

![La courbe y = e^(−x²) et le polynôme 1 − x² + x⁴/2 − x⁶/6 + x⁸/24 pour x positif ; de 0 à 1, l'aire bleue vaut 0,7468 sous la courbe et 0,7475 sous le polynôme](img/tay-gauss.svg)

**Sur le graphe.**

- **Aire bleue.** C'est $I$, l'aire sous $e^{-x^2}$ entre 0 et 1 : environ 0,7468.
- **Tirets orange.** Sur $[0 \,; 1]$, le polynôme suit la courbe d'assez près pour que les aires diffèrent de 0,0007.
- **Après $x = 1{,}2$.** Le polynôme remonte alors que la courbe descend : le développement ne vaut que près de 0.
- **Interprétation.** Le reste de Lagrange transforme « environ » en « à 0,000 76 près » : c'est ce que demande un calcul de tolérance.

## Exercice 6 — Tolérance de corde d'un parcours d'outil

**Difficulté : 4/5**

Un logiciel de fabrication assistée par ordinateur (FAO) prépare le trajet de l'outil sur une fraiseuse. Il transforme le contour de la pièce en suite de petits segments, que la machine exécute l'un après l'autre.

Ici, le contour est un quart de cercle de rayon $R = 50$ mm. Chaque segment est une **corde** de longueur $L$. L'écart maximal entre la corde et l'arc est la **flèche** $e$. Le service des méthodes fixe une **tolérance de corde** : $e \le 0{,}01$ mm.

![1. Quart de cercle de rayon R = 50 remplacé par 4 cordes (dessin à l'échelle : L ≈ 19,5 et e ≈ 0,96). 2. Agrandissement d'une corde : triangle rectangle O, H, A avec OA = R, AH = L/2, OH = R − e ; la flèche e sépare le milieu H de la corde du milieu M de l'arc](img/tay-corde.svg)

1. Avec le théorème de Pythagore dans le triangle $OHA$, montrer que $e = R - \sqrt{R^2 - \frac{L^2}{4}}$.
2. Avec le développement de $\sqrt{1 - u}$ en 0, montrer que $e \approx \dfrac{L^2}{8R}$, et chiffrer le terme suivant.
3. En déduire la longueur de corde maximale pour $e \le 0{,}01$ mm, puis le nombre de segments du quart de cercle. Que devient-il pour une tolérance de 0,001 mm ?

**Solution**

1. **Pythagore.** $H$ est le milieu de la corde, $OH \perp AB$ :

   $$(R - e)^2 + \left(\frac{L}{2}\right)^2 = R^2$$

   $$R - e = \sqrt{R^2 - \frac{L^2}{4}} \qquad e = R - \sqrt{R^2 - \frac{L^2}{4}}$$

2. **Taylor.** On met $R$ en facteur, avec $u = \frac{L^2}{4R^2}$, petit :

   $$e = R\left(1 - \sqrt{1 - u}\right)$$

   Le développement de $(1 + x)^{1/2}$ avec $x = -u$ donne

   $$\sqrt{1 - u} \approx 1 - \frac{u}{2} - \frac{u^2}{8}$$

   $$e \approx R\left(\frac{u}{2} + \frac{u^2}{8}\right) = \frac{L^2}{8R} + \frac{L^4}{128\,R^3}$$

   Le premier terme est la formule des ateliers, $e \approx \frac{L^2}{8R}$. Le second est minuscule : pour $L = 2$ mm et $R = 50$ mm, $\frac{16}{128 \times 125\,000} = 10^{-6}$ mm.

3. **Longueur de corde et nombre de segments.**

   La condition $\frac{L^2}{8R} \le 0{,}01$ donne :

   $$L \le \sqrt{8 \times 50 \times 0{,}01} = 2{,}00 \text{ mm}$$

   Le quart de cercle mesure $\pi R / 2 \approx 78{,}54$ mm. Une corde de 2 mm couvre un arc à peine plus long ($2R \arcsin(L/2R) \approx 2{,}0001$ mm), donc :

   $$n = \frac{78{,}54}{2{,}0001} \approx 39{,}3$$

   On arrondit au-dessus : **40 segments**.

   Pour $e \le 0{,}001$ mm : $L \le \sqrt{8 \times 50 \times 0{,}001} \approx 0{,}632$ mm, et :

   $$\frac{78{,}54}{\sqrt{0{,}4}} \approx 124{,}2$$

   soit **125 segments**. Diviser la tolérance par 10 ne divise $L$ que par $\sqrt{10} \approx 3{,}16$ : le programme est 3 fois plus long, pas 10 fois.

```python run
from math import sqrt, pi, asin, ceil

RADIUS = 50.0
quarter_arc = pi * RADIUS / 2
for tolerance in (0.01, 0.001):
    chord = sqrt(8 * RADIUS * tolerance)
    exact_sagitta = RADIUS - sqrt(RADIUS**2 - chord**2 / 4)
    arc = 2 * RADIUS * asin(chord / (2 * RADIUS))
    segments = ceil(quarter_arc / arc)
    text = (f"e = {tolerance} mm : L = {chord:.3f} mm ; flèche exacte "
            f"{exact_sagitta:.6f} mm ; {segments} segments")
    print(text.replace(".", ","))
```

::: demonstration

**Données.** Un arc de rayon $R = 50$ mm, une corde de longueur $L$ et sa flèche $e$. La tolérance $e_m$ vaut 0,01 mm, puis 0,001 mm.

**On cherche.** L'expression de $e$, son approximation, la longueur de corde maximale et le nombre de segments.

**Raisonnement.** Démonstration directe : le théorème de Pythagore donne $e$, puis le développement limité de $\sqrt{1 - u}$ donne la corde.

:::: calcul De Pythagore à la formule d'atelier
- [3] Le triangle $OHA$ est rectangle en $H$, avec $OA = R$, $AH = \dfrac{L}{2}$ et $OH = R - e$. Comme $R - e > 0$ :

  $$e = R - \sqrt{R^2 - \frac{L^2}{4}}$$

- [4] On met $R$ en facteur, avec $u = \dfrac{L^2}{4R^2}$, puis on utilise $\sqrt{1 - u} \approx 1 - \dfrac{u}{2} - \dfrac{u^2}{8}$ :

  $$e = R\left(1 - \sqrt{1 - u}\right) \approx R\left(\frac{u}{2} + \frac{u^2}{8}\right)$$

- [4] On remplace $u$ :

  $$e \approx \frac{L^2}{8R} + \frac{L^4}{128\,R^3}$$

- [1] On garde le premier terme et on impose $e \le e_m$ ; la racine carrée est croissante :

  $$L \le \sqrt{8\,R\,e_m}$$

::::

**Application numérique.** Le quart de cercle mesure $\pi R/2 \approx 78{,}54$ mm :

- **Tolérance 0,01 mm.** $L \le \sqrt{4} = 2$ mm. Le second terme vaut $10^{-6}$ mm, négligeable. Il faut $78{,}54 / 2{,}0001 \approx 39{,}3$, donc 40 segments.
- **Tolérance 0,001 mm.** $L \le \sqrt{0{,}4} \approx 0{,}632$ mm. Il faut $78{,}54 / 0{,}632 \approx 124{,}2$, donc 125 segments.

**Conclusion.** La flèche vaut environ $\dfrac{L^2}{8R}$. Le quart de cercle demande 40 segments à 0,01 mm, et 125 à 0,001 mm.

:::

```python run
from math import sqrt, pi, asin, ceil

RADIUS = 50.0
quarter_arc = pi * RADIUS / 2
print(f"quart de cercle = {quarter_arc:.2f} mm".replace(".", ","))
for tolerance in (0.01, 0.001):
    chord = sqrt(8 * RADIUS * tolerance)
    second_term = chord**4 / (128 * RADIUS**3)
    arc = 2 * RADIUS * asin(chord / (2 * RADIUS))
    ratio = quarter_arc / arc
    text = (f"e = {tolerance} mm : second terme {second_term:.1e} mm ; "
            f"n = {ratio:.1f}, donc {ceil(ratio)} segments")
    print(text.replace(".", ","))
```

![1. Flèche e en fonction de la corde L pour R = 50 mm : courbe exacte et approximation L²/(8R), confondues jusqu'à 20 mm (≈ 4,17 contre 4,00 à 40 mm). 2. Zoom de 0 à 3 mm : les deux courbes sont superposées et coupent la ligne e = 0,01 mm en L = 2,00 mm](img/tay-graphe-pivot.svg)

**Sur le graphe.**

- **Panneau 1.** La flèche exacte (noir) et l'approximation $L^2/(8R)$ (orange pointillé) restent confondues tant que la corde est petite devant le rayon ; à 40 mm : $40^2/400 = 4{,}00$ contre $\approx 4{,}17$.
- **Panneau 2.** Dans la zone utile, les deux courbes sont superposées ; elles coupent la ligne de tolérance de 0,01 mm en $L = \sqrt{8 \times 50 \times 0{,}01} = 2{,}00$ mm.
- **Interprétation.** Pour des cordes courtes devant le rayon, la formule de Taylor suffit pour régler la FAO.

**Décision : on règle le logiciel sur une tolérance de corde de 0,01 mm, soit 40 segments d'au plus 2 mm. Pour une finition à 0,001 mm, on passe à 125 segments.**

## Exercice 7 — Accélération du piston d'un compresseur (exercice pivot : dimensionner un axe)

**Difficulté : 5/5**

Un compresseur d'atelier comprime l'air avec un piston. Une manivelle qui tourne pousse et tire ce piston par l'intermédiaire d'une tige, la bielle.

La manivelle $OA$ a pour rayon $r = 40$ mm et la bielle $AB$ pour longueur $l = 160$ mm. L'ensemble tourne à 3 000 tr/min. On note $\theta$ l'angle de la manivelle, $x = OB$ la position du piston et $\lambda = \frac{r}{l} = 0{,}25$.

![Système bielle-manivelle : manivelle OA de rayon r = 40 mm tournant à 3 000 tr/min autour de O, bielle AB de longueur l = 160 mm, piston B qui coulisse sur l'axe ; θ angle de la manivelle, x = OB position du piston ; H projeté de A sur l'axe](img/tay-bielle.svg)

1. Avec le triangle rectangle $AHB$, montrer que $x(\theta) = r\cos\theta + \sqrt{l^2 - r^2\sin^2\theta}$.
2. Avec $\sqrt{1 - u} \approx 1 - \frac{u}{2}$, puis $\sin^2\theta = \frac{1 - \cos 2\theta}{2}$, montrer que

   $$x(\theta) \approx l - \frac{r\lambda}{4} + r\left(\cos\theta + \frac{\lambda}{4}\cos 2\theta\right)$$

3. Majorer l'erreur de cette approximation avec le reste de Lagrange.
4. Avec $\theta = \omega t$, en déduire l'accélération du piston. Calculer sa valeur au point mort haut ($\theta = 0$) et au point mort bas ($\theta = 180°$). Le piston pèse 0,3 kg : quel effort d'inertie l'axe de piston doit-il supporter ?

**Rappel.** Les formules de duplication donnent $\cos 2\theta = 1 - 2\sin^2\theta$, donc $\sin^2\theta = \frac{1 - \cos 2\theta}{2}$ (voir le cours [Formules d'addition](../fil-3-trigonometrie/formules-addition.md)). La dérivée de $\cos(k\,\omega t)$ par rapport à $t$ est $-k\,\omega\sin(k\,\omega t)$ (voir le cours [Dérivation](derivation-vitesse.md)).

**Solution**

1. **Pythagore.** $OH = r\cos\theta$, $AH = r\sin\theta$ et $HB = \sqrt{l^2 - r^2\sin^2\theta}$ ; $x = OH + HB$.

2. **Développement.** $\sqrt{l^2 - r^2\sin^2\theta} = l\sqrt{1 - u}$ avec $u = \lambda^2\sin^2\theta \le 0{,}0625$ :

   $$l\sqrt{1 - u} \approx l - \frac{l\,\lambda^2\sin^2\theta}{2} = l - \frac{r\lambda}{2}\sin^2\theta = l - \frac{r\lambda}{4} + \frac{r\lambda}{4}\cos 2\theta$$

3. **Erreur.** Le reste vaut $l \times \frac{u^2}{8\,(1 - c)^{3/2}}$ avec $0 \le c \le u$ ; au plus :

   $$160 \times \frac{0{,}0625^2}{8 \times 0{,}9375^{3/2}} \approx 0{,}086 \text{ mm}$$

4. **Accélération.** En dérivant deux fois, $a(\theta) = -r\omega^2\left(\cos\theta + \lambda\cos 2\theta\right)$, avec $\omega = 100\pi \approx 314{,}2$ rad/s. Au point mort haut, $\lvert a\rvert = r\omega^2(1 + \lambda) \approx 4\,935$ m/s² ; au point mort bas, $r\omega^2(1 - \lambda) \approx 2\,961$ m/s². L'effort d'inertie maximal vaut $0{,}3 \times 4\,935 \approx 1\,480$ N.

::: demonstration

**Données.** $r = 40$ mm, $l = 160$ mm, $\lambda = \dfrac{r}{l} = 0{,}25$, $\theta = \omega t$ avec $N = 3\,000$ tr/min. Masse du piston : $m = 0{,}3$ kg.

**On cherche.** $x(\theta)$, son approximation, un majorant de l'erreur, puis l'accélération aux points morts et l'effort d'inertie.

**Raisonnement.** Démonstration directe : Pythagore, développement de $\sqrt{1 - u}$ avec son reste, puis deux dérivations.

**Étape 1, la position.** $H$ est le projeté de $A$ sur l'axe, donc $OH = r\cos\theta$ et $AH = r\sin\theta$. Le triangle $AHB$ est rectangle en $H$ :

:::: calcul De Pythagore au développement
- [3] La position est $x = OH + HB$ :

  $$x(\theta) = r\cos\theta + \sqrt{l^2 - r^2\sin^2\theta}$$

- [4] On met $l$ en facteur, avec $u = \lambda^2\sin^2\theta$, et on développe à l'ordre 1 :

  $$\sqrt{l^2 - r^2\sin^2\theta} = l\sqrt{1 - u} \approx l - \frac{l\,\lambda^2}{2}\sin^2\theta$$

- [4] On utilise $l\,\lambda^2 = r\lambda$ et $\sin^2\theta = \dfrac{1 - \cos 2\theta}{2}$ :

  $$l\sqrt{1 - u} \approx l - \frac{r\lambda}{4} + \frac{r\lambda}{4}\cos 2\theta$$

- [1] On ajoute $r\cos\theta$ :

  $$x(\theta) \approx l - \frac{r\lambda}{4} + r\left(\cos\theta + \frac{\lambda}{4}\cos 2\theta\right)$$

::::

**Étape 2, l'erreur.** On majore le reste de Lagrange de $h(u) = \sqrt{1 - u}$ :

:::: calcul Le reste d'ordre 1
- [3] On dérive deux fois : $h''(u) = -\dfrac{1}{4}\,(1 - u)^{-3/2}$. Le reste est $\dfrac{h''(c)}{2}\,u^2$, avec $c$ entre 0 et $u$.
- [4] La fonction $(1 - c)^{-3/2}$ croît avec $c$, et $u \le \lambda^2$. Le pire cas est $c = u = \lambda^2$.
- [1] On multiplie par $l$ :

  $$\lvert \text{erreur} \rvert \le \frac{l\,\lambda^4}{8\,(1 - \lambda^2)^{3/2}}$$

::::

**Étape 3, l'accélération.** Dériver deux fois $\cos(k\,\omega t)$ le multiplie par $-k^2\omega^2$ :

:::: calcul Deux dérivations
- [3] La constante disparaît ; $k = 1$ pour le premier terme et $k = 2$ pour le second :

  $$a = r\left(-\omega^2\cos\theta - \frac{\lambda}{4} \times 4\,\omega^2\cos 2\theta\right)$$

- [4] On met $-r\omega^2$ en facteur :

  $$a = -r\omega^2\left(\cos\theta + \lambda\cos 2\theta\right)$$

- [1] Aux points morts, $\cos\theta = \pm 1$ et $\cos 2\theta = 1$ :

  $$\lvert a(0) \rvert = r\omega^2(1 + \lambda) \qquad \lvert a(\pi) \rvert = r\omega^2(1 - \lambda)$$

::::

**Application numérique.** $\omega = \dfrac{2\pi \times 3\,000}{60} = 100\pi$ rad/s et $r\omega^2 \approx 3\,948$ m/s² :

- **Erreur.** Au plus $160 \times 0{,}0625^2/(8 \times 0{,}9375^{3/2}) \approx 0{,}086$ mm.
- **Accélérations.** $1{,}25 \times 3\,948 \approx 4\,935$ m/s² en haut, $0{,}75 \times 3\,948 \approx 2\,961$ m/s² en bas.
- **Effort.** $m\,\lvert a(0) \rvert = 0{,}3 \times 4\,935 \approx 1\,480$ N.

**Conclusion.** La formule approchée est juste à 0,086 mm près. L'accélération atteint 4 935 m/s² au point mort haut, et l'axe de piston doit supporter 1 480 N d'effort d'inertie.

:::

```python run
from math import cos, pi, sin, sqrt

CRANK = 0.040  # m
ROD = 0.160  # m
SPEED_RPM = 3000  # tr/min
PISTON_MASS = 0.3  # kg
SAMPLES = 3600

ratio = CRANK / ROD
omega = 2 * pi * SPEED_RPM / 60


def exact_position(angle):
    return CRANK * cos(angle) + sqrt(ROD**2 - (CRANK * sin(angle))**2)


def approx_position(angle):
    variable_part = cos(angle) + ratio / 4 * cos(2 * angle)
    return ROD - CRANK * ratio / 4 + CRANK * variable_part


angles = [2 * pi * i / SAMPLES for i in range(SAMPLES + 1)]
max_error = max(abs(exact_position(a) - approx_position(a)) for a in angles)
step = 1e-4  # rad, pour la dérivée seconde numérique
neighbours = exact_position(step) + exact_position(-step)
second_derivative = (neighbours - 2 * exact_position(0)) / step**2
exact_top = abs(second_derivative) * omega**2
top = CRANK * omega**2 * (1 + ratio)
bottom = CRANK * omega**2 * (1 - ratio)

text = f"erreur maximale : {1000 * max_error:.3f} mm (majorant 0,086 mm)"
print(text.replace(".", ","))
print(f"a(0) exacte ≈ {exact_top:.0f} m/s² ; formule {top:.0f} m/s²")
print(f"a(180°) ≈ {bottom:.0f} m/s²")
print(f"effort maximal ≈ {PISTON_MASS * top:.0f} N")
```

![L'accélération du piston a(θ) = r ω² (cos θ + λ cos 2θ), en km/s², pour θ de 0 à 360° avec r = 40 mm, ω = 100π rad/s et l = 160 mm : 4,93 en 0° et −2,96 en 180° ; en tirets, r ω² cos θ pour une bielle infinie](img/tay-bielle-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** L'accélération avec la bielle réelle : un pic étroit de 4,93 km/s² au point mort haut, un creux aplati de 2,96 km/s² au point mort bas.
- **Tirets gris.** La sinusoïde $r\omega^2\cos\theta$ d'une bielle infiniment longue : 3,95 km/s² des deux côtés.
- **Écart.** Le terme $\lambda\cos 2\theta$, apporté par le développement, ajoute 25 % en haut et retire 25 % en bas.
- **Interprétation.** Dimensionner l'axe avec la sinusoïde seule sous-estimerait l'effort de 20 % ($3\,948$ contre $4\,935$ m/s²).

**Décision : on dimensionne l'axe de piston pour 1 480 N d'effort d'inertie, la valeur au point mort haut. Avec la formule sans $\lambda$, on aurait retenu 1 184 N, donc un axe trop faible.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Yasmine affirme : « Avec un polynôme de Taylor d'ordre 10 en 0, je peux calculer $\sin 20$ sans problème. » Vrai ou faux ? Dites pourquoi.
2. Écrivez le polynôme de Taylor d'ordre 2 de $\cos x$ en 0.
3. On prend $\boldsymbol{f(x) = \dfrac{1}{1 - x}}$ en 0.
   - **Question a.** Quel est son polynôme de Taylor d'ordre 2 ?
   - **Question b.** Quelle valeur donne-t-il pour $\boldsymbol{x = 0{,}1}$ ? Comparez à la valeur exacte.
4. On remplace $\sin x$ par $x$ pour $\boldsymbol{|x| \le 0{,}1}$ rad. Majorez l'erreur.
5. Cette question vient du cours sur les dérivées et différentielles. Dérivez $\arctan(2x)$.

**Solution**

1. **Faux.** 20 est très loin de 0. Le polynôme y vaut environ 1,2 million, alors qu'un sinus reste entre −1 et 1. À revoir : [Les développements à connaître](#les-developpements-a-connaitre-en-0).
2. **$1 - \frac{x^2}{2}$.** En 0, le cosinus vaut 1, sa dérivée 0 et sa dérivée seconde −1. À revoir : [Le polynôme de Taylor](#le-polynome-de-taylor).
3. **On prend $(1 + x)^\alpha$ avec $\boldsymbol{\alpha = -1}$, et $-x$ à la place de $x$.** À revoir : [Les développements à connaître](#les-developpements-a-connaitre-en-0).
   - **Réponse a.** $\boldsymbol{1 + x + x^2}$.
   - **Réponse b.** $\boldsymbol{1{,}11}$, contre $\boldsymbol{1/0{,}9 \approx 1{,}1111}$.
4. **0,000 17 au plus.** Le terme en $x^2$ est nul, donc l'erreur est au plus $\frac{0{,}1^3}{6}$. À revoir : [Le reste de Lagrange](#le-reste-de-lagrange-borner-l-erreur).
5. **$\frac{2}{1 + 4x^2}$.** L'intérieur est $2x$. À revoir : [dérivées et différentielles](derivees-differentielles.md).

## L'essentiel

- Le polynôme de Taylor recopie les dérivées de $f$ en $a$ :
  - $\boldsymbol{P_n(x) = \displaystyle\sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}\,(x-a)^k}$
- Le reste de Lagrange borne l'erreur :
  - $\boldsymbol{|f(x) - P_n(x)| \le M\,\dfrac{|x-a|^{n+1}}{(n+1)!}}$
- Les développements usuels en 0 :
  - $\boldsymbol{e^x = 1 + x + \dfrac{x^2}{2} + \dfrac{x^3}{6} + \dots}$
  - $\boldsymbol{\sin x = x - \dfrac{x^3}{6} + \dots}$
  - $\boldsymbol{\cos x = 1 - \dfrac{x^2}{2} + \dfrac{x^4}{24} - \dots}$
  - $\boldsymbol{\ln(1 + x) = x - \dfrac{x^2}{2} + \dfrac{x^3}{3} - \dots}$
  - $\boldsymbol{(1 + x)^\alpha = 1 + \alpha x + \dfrac{\alpha(\alpha - 1)}{2}\,x^2 + \dots}$
- Flèche d'une corde sur un arc :
  - $\boldsymbol{e \approx \dfrac{L^2}{8R}}$
- Image mentale : un faussaire qui copie une courbe à partir d'un seul point. Plus il relève de dérivées, plus sa copie tient loin.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Approcher une fonction près de $a$ | $P_n(x) = \sum \frac{f^{(k)}(a)}{k!}(x-a)^k$ | Exemple travaillé, exercice 1 |
| Garantir une précision | reste de Lagrange $M\frac{\lvert x-a\rvert^{n+1}}{(n+1)!}$ | Exemple, exercices 2 et 5 |
| Choisir le point de développement | là où la fonction est connue ($\sqrt{100}$) | Exercice 2 |
| Choisir le nombre de termes | borne sous la tolérance | Exercice 3 |
| Comparer une grandeur et son logarithme | $\ln(1 + \varepsilon) \approx \varepsilon - \frac{\varepsilon^2}{2}$ | Exercice 4 |
| Intégrer une fonction sans primitive | intégrer le développement terme à terme, puis le reste | Exercice 5 |
| Régler une tolérance de corde | $e \approx \frac{L^2}{8R}$, $L = \sqrt{8Re}$ | Exercice 6 |
| Simplifier une racine de mécanisme | $\sqrt{1 - u} \approx 1 - \frac{u}{2}$ ; bielle-manivelle : $a \approx -r\omega^2(\cos\theta + \lambda\cos 2\theta)$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Arnaud Bodin, *Développements limités*, Exo7](https://exo7.emath.fr/cours/ch_dl.pdf) : formules de Taylor, reste, développements usuels.
- [Arnaud Bodin, Niels Borne et Laura Desideri, *Dérivée d'une fonction*, Exo7](https://exo7.emath.fr/cours/ch_derivee.pdf) : théorème de Rolle.

## Vidéos et liens

- [Vidéo — Exo7 (Université de Lille) : Développements limités, partie 1 : formules de Taylor](https://pod.univ-lille.fr/exo7/video/1017-developpements-limites-partie-1-formules-de-taylor/)
- [YouTube — formule de Taylor, intuition géométrique](https://www.youtube.com/results?search_query=formule+de+Taylor+intuition+g%C3%A9om%C3%A9trique)
- [YouTube — reste de Lagrange, exercices](https://www.youtube.com/results?search_query=Taylor+Lagrange+reste+exercice+corrig%C3%A9)
- [YouTube — tolérance de corde FAO](https://www.youtube.com/results?search_query=tol%C3%A9rance+de+corde+FAO+usinage)
- [L'Université Numérique — module maths](https://moodle.luniversitenumerique.fr/course/section.php?id=3291)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
