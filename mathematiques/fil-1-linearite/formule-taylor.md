---
id: Timmy-MAT-LIN-FTAY-001
titre: Formule de Taylor : remplacer une fonction par un polynôme
niveau: avance
classe: BAC+1
filiere: [BUT, prépa, licence]
tags: [but-gmp, F111, Taylor, développement limité, approximation, reste de Lagrange, FAO]
ordre: 9
resume: Un polynôme qui a la même valeur, la même pente, la même courbure… qu'une fonction en un point la copie autour de ce point. La formule de Taylor le construit et le reste de Lagrange dit de combien il se trompe. Application : la tolérance de corde d'un parcours d'outil en FAO.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Fiche PPN : F111 (S1), approfondissement** · **Vient de** : [dérivées et différentielles (F111)](derivees-differentielles.md), [suites et limites](suites-limites.md), [exponentielle et logarithme](exponentielle-logarithme.md) · **Sert à** : [calcul intégral (F211)](calcul-integral.md), [fonctions de plusieurs variables (F311)](fonctions-plusieurs-variables.md), [équations différentielles](equations-differentielles.md), [loi normale](../fil-4-statistiques/loi-normale-echantillonnage.md) (fil 4), [courbes paramétrées (F411)](../fil-2-geometrie-vecteurs/courbes-parametrees.md) (fil 2)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R1.03 « Mathématiques appliquées et outils scientifiques » (fonctions, dérivées) et usages en FAO (ressources de fabrication) ; repère : fiche F111 (développements limités, formule de Taylor, approximation d'une fonction par un polynôme, calcul d'erreur) du PPN du DUT Génie mécanique et productique (2010), remplacé par le BUT en 2021 ; Programmes de mathématiques des classes préparatoires scientifiques de première année (BO spécial n° 1 du 11 février 2021) · MPSI et MP2I, chapitre « Analyse asymptotique » ; Licence Mathématiques, fiche nationale RNCP40113 (France compétences) · bloc BC06 « Manipuler les concepts fondamentaux des mathématiques »

# Ce que la notion représente

## Une calculatrice ne connaît que les quatre opérations

Une calculatrice, un automate ou une commande numérique ne savent faire que des additions, des soustractions, des multiplications et des divisions. Pourtant, ils affichent $e^{0{,}2}$, $\sin 35°$ ou $\sqrt{102}$. Comment ? En remplaçant la fonction par un **polynôme**, c'est-à-dire une somme de puissances de $x$ multipliées par des nombres : un calcul fait seulement de multiplications et d'additions.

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
Dans le cours [dérivées et différentielles](derivees-differentielles.md), on a remplacé une courbe par sa **tangente** : la droite qui a, en $a$, la même valeur et le même nombre dérivé que la courbe. Pour $f(x) = e^x$ en 0, $f(0) = 1$ et $f'(0) = 1$, d'où la tangente $y = 1 + x$.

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
Dans le cours [dérivées et différentielles](derivees-differentielles.md), on a remplacé une courbe par sa **tangente** : une droite qui a, au point $a$, la même valeur et la même pente que la courbe. C'est un polynôme de degré 1.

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

Le reste de Lagrange, un résultat du supérieur admis ici (il n'est pas au programme de terminale), écrit ce reste comme le premier terme oublié, avec une dérivée prise en un point $c$ entre $a$ et $x$. Pour la tangente $1 + x$ à $e^x$ en 0, en $x = 0{,}5$ :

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

Pour une fonction $f$ dérivable $n$ fois en $a$, le **polynôme de Taylor d'ordre $n$** est

$$P_n(x) = f(a) + f'(a)\,(x-a) + \frac{f''(a)}{2!}\,(x-a)^2 + \dots + \frac{f^{(n)}(a)}{n!}\,(x-a)^n$$

En écriture condensée, avec le symbole somme $\sum$ (« on additionne pour $k$ allant de 0 à $n$ ») :

$$P_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}\,(x-a)^k$$

L'ordre 1 est la tangente du cours F111 ; l'ordre 2 est le développement limité « avec courbure » du même cours. Quand $a = 0$, on parle souvent de formule de Mac-Laurin.

## Le reste de Lagrange : borner l'erreur

Si $f$ est dérivable $n + 1$ fois entre $a$ et $x$, il existe un nombre $c$ entre $a$ et $x$ tel que

$$f(x) - P_n(x) = \frac{f^{(n+1)}(c)}{(n+1)!}\,(x-a)^{n+1}$$

On ne connaît pas $c$, mais on n'en a pas besoin : si $M$ est un majorant de $|f^{(n+1)}|$ entre $a$ et $x$,

$$\big|f(x) - P_n(x)\big| \le M\,\frac{|x-a|^{n+1}}{(n+1)!}$$

Chaque morceau de la borne se comprend : $|x - a|^{n+1}$ dit que l'erreur fond très vite quand on se rapproche de $a$ ; $(n+1)!$ grandit si vite que chaque ordre ajouté gagne beaucoup ; $M$ dit que plus la fonction « tourne » vite (grandes dérivées), plus il faut d'ordres.

**Ce que cela représente.**

- **Données.** L'erreur réelle $|f(x) - P_n(x)|$, qu'on ne connaît pas, et le premier terme oublié.
- **Méthode.** On remplace la dérivée inconnue par son pire cas : $|f^{(n+1)}(c)| \le M$.
- **Résultat.** $|f(x) - P_n(x)| \le M\,|x-a|^{n+1}/(n+1)!$ : la taille du premier terme oublié, dans le pire des cas.
- **Interprétation.** Dans l'exemple travaillé, la borne est toujours **juste au-dessus** de l'erreur réelle : elle est sûre, sans être pessimiste à l'excès.

## Les développements à connaître (en 0)

$$e^x = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \dots + \frac{x^n}{n!} + \dots$$

$$\sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \frac{x^7}{7!} + \dots$$

$$\cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \frac{x^6}{6!} + \dots$$

$$\ln(1 + x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \dots \quad (-1 < x \le 1)$$

$$(1 + x)^\alpha = 1 + \alpha x + \frac{\alpha(\alpha-1)}{2}\,x^2 + \dots \quad (-1 < x < 1)$$

Le dernier contient $\sqrt{1+x}$ ($\alpha = \frac{1}{2}$) et $\frac{1}{1+x}$ ($\alpha = -1$). Toutes les dérivées de $e^x$ valent 1 en 0, d'où les coefficients $\frac{1}{n!}$. Celles de $\sin$ valent tour à tour 0, 1, 0, −1 : seules les puissances impaires restent, avec des signes alternés.

**Ce que cela représente.**

- **Données.** La courbe de $\sin x$ et ses polynômes de Taylor en 0 d'ordre 1, 3, 5 et 7.
- **Méthode.** On compare en $x = \pi$, où $\sin \pi = 0$, avec $P_7(x) = x - x^3/3! + x^5/5! - x^7/7!$.
- **Résultat.** $|P_7(\pi) - \sin \pi| \approx 0{,}08$, alors que $P_1(\pi) = \pi \approx 3{,}14$.
- **Interprétation.** Chaque ordre recopie une ondulation de plus, mais aucun polynôme ne suit $\sin x$ partout : il finit par partir vers l'infini. **Taylor est une approximation locale.**

![sin x et ses polynômes de Taylor en 0 d'ordre 1 (x), 3, 5 et 7 ; chacun suit la courbe un peu plus loin avant de s'en écarter ; à l'ordre 7, l'écart en x = π est d'environ 0,08](img/tay-sin.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $a$ | point où l'on copie la fonction | rayon nominal, angle 0 |
| $x - a$ | écart au point de copie | petit déplacement, petite corde |
| $n!$ | factorielle : $1 \times 2 \times \dots \times n$ | $5! = 120$ |
| $P_n$ | polynôme de Taylor d'ordre $n$ | calcul de $\cos$ dans une CN |
| $M$ | majorant de la dérivée $(n+1)$-ième | $e^{0{,}2} < 1{,}25$ |
| reste | $f(x) - P_n(x)$, l'erreur commise | flèche négligée d'une corde |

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

**Étape 4, comparer avec la vraie valeur.** $e^{0{,}2} \approx 1{,}221\,403$. Les erreurs réelles valent $\approx 0{,}0214$ ; $\approx 0{,}0014$ et $\approx 0{,}000\,069$ : **chacune est sous sa borne**. À l'ordre 3, on garantit 4 décimales justes avec trois multiplications.

![1. eˣ, P₁ = 1 + x et P₂ = 1 + x + x²/2 entre −0,6 et 1, lecture en x = 0,2. 2. En échelle logarithmique, pour les ordres 1, 2 et 3 : borne de Lagrange 0,025 ; 0,0017 ; 0,00008 et erreur réelle 0,0214 ; 0,0014 ; 0,00007](img/tay-graphe-ex.svg)

**Sur le graphe.**

- **Panneau 1.** Autour de 0,2, la tangente $P_1$ (orange) passe déjà près de $e^x$, et la parabole $P_2$ (vert) s'en écarte à peine jusqu'à 1.
- **Panneau 2.** Chaque barre bleue est l'erreur réelle en $x = 0{,}2$, chaque barre grise en pointillés la borne de Lagrange, en échelle logarithmique (chaque graduation est 10 fois plus petite).
- **Gain par ordre.** $0{,}0214 / 0{,}0014 \approx 15$ puis $0{,}0014 / 0{,}000\,069 \approx 20$.
- **Interprétation.** Chaque ordre gagne un facteur 15 à 20, et la borne reste toujours juste au-dessus de l'erreur.

# Pièges classiques

> **Piège classique** : oublier la factorielle. Le terme d'ordre 3 de $e^x$ est $\frac{x^3}{3!} = \frac{x^3}{6}$, pas $\frac{x^3}{3}$. Pour vérifier, dériver le terme trois fois : il doit rester $f'''(a)$, ici 1.

> **Piège n°2** : utiliser le développement loin du point. Taylor est **local** : les polynômes de $\sin x$ en 0 partent à l'infini dès qu'on s'éloigne (dessin de $\sin$). Toujours borner le reste sur l'intervalle **réellement utilisé**, et recentrer en un autre point $a$ si besoin. $M$ majore $|f^{(n+1)}|$ sur **tout** l'intervalle entre $a$ et $x$, pas seulement en $a$.

> **Piège n°3** : travailler en degrés. Les développements de $\sin$ et $\cos$ ne valent qu'en **radians** : $\sin 5° \approx 5$ est absurde, $\sin 0{,}0873 \approx 0{,}0873$ est juste.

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

**Données.** $f(x) = e^x$, $a = 0$, ordre 3, $x = 0{,}1$.

**On cherche.** $P_3$ puis $P_3(0{,}1)$.

**Raisonnement.** Démonstration directe : on applique la formule $P_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}(x - a)^k$.

**Étape 1.** La dérivée de $e^x$ est $e^x$ ; donc $f^{(k)}(0) = e^0 = 1$ pour tout $k$. Avec $2! = 2$ et $3! = 6$ :

$$P_3(x) = 1 + x + \frac{x^2}{2} + \frac{x^3}{6}$$

**Étape 2.** On remplace $x$ par 0,1 : $0{,}1^2 = 0{,}01$ et $0{,}1^3 = 0{,}001$.

$$P_3(0{,}1) = 1 + 0{,}1 + 0{,}005 + 0{,}000\,166\,7 \approx 1{,}105\,167$$

**Conclusion.** $P_3(0{,}1) \approx 1{,}105\,167$, à environ $4 \times 10^{-6}$ de $e^{0{,}1}$.

:::

```python run
from math import exp, factorial

POINT = 0.1
ORDER = 3

estimate = sum(POINT**k / factorial(k) for k in range(ORDER + 1))
print(f"P3(0,1) = {estimate:.6f} ; e^0,1 = {exp(POINT):.6f} ; écart {exp(POINT) - estimate:.1e}")
print(f"terme suivant : {POINT**(ORDER + 1) / factorial(ORDER + 1):.1e}")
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

**Données.** $f(x) = \sqrt{x}$, $a = 100$, $x = 102$.

**On cherche.** $P_1(102)$, $P_2(102)$ et une borne de l'erreur $|f(102) - P_2(102)|$.

**Raisonnement.** Démonstration directe : la formule de Taylor donne le polynôme, puis la formule de Taylor-Lagrange borne l'erreur.

**Étape 1.** $f(100) = 10$, $f'(100) = \dfrac{1}{20}$, $f''(100) = -\dfrac{1}{4000}$ et $f'''(x) = \dfrac{3}{8\,x^{5/2}}$.

**Étape 2.** La formule de Taylor à l'ordre 2 en $a = 100$ avec $h = 2$ donne :

$$P_2(102) = 10 + \frac{1}{20} \times 2 - \frac{1}{4000} \times \frac{2^2}{2} = 10{,}1 - 0{,}0005 = 10{,}0995$$

**Étape 3.** Par la formule de Taylor-Lagrange, il existe $c \in \, ]100 \,; 102[$ tel que $f(102) - P_2(102) = f'''(c)\,\dfrac{2^3}{3!}$. La fonction $f'''$ est positive et décroissante sur $[100 \,; 102]$, donc $0 < f'''(c) \le f'''(100) = 3{,}75 \times 10^{-6}$ et :

$$0 < f(102) - P_2(102) \le 3{,}75 \times 10^{-6} \times \frac{8}{6} = 5 \times 10^{-6}$$

**Conclusion.** $P_1(102) = 10{,}1$ et $P_2(102) = 10{,}0995$, qui approche $\sqrt{102}$ par défaut à moins de $5 \times 10^{-6}$ près.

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
print("P1 =", round(p1, 4), " P2 =", round(p2, 4), " √102 =", round(exact_value, 6))
print(f"erreur réelle = {real_error:.1e}  borne = {error_bound:.1e}")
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
   | $x^2$ | $\frac{0{,}785^4}{4!} \approx 0{,}016$ | non |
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
    taylor_value = sum((-1)**k * X_MAX**(2 * k) / factorial(2 * k) for k in range(m + 1))
    real_error = abs(cos(X_MAX) - taylor_value)
    error_bound = X_MAX**(degree + 2) / factorial(degree + 2)
    print(f"jusqu'à x^{degree:<2} : erreur réelle {real_error:.1e}, borne {error_bound:.1e}")
```

::: demonstration

**Données.** $\cos$ sur $[0 \,; \frac{\pi}{4}]$, polynôme $P_{2m}$ ; erreur exigée inférieure à $10^{-9}$.

**On cherche.** Une borne de l'erreur et le plus petit degré qui convient.

**Raisonnement.** Démonstration directe : l'inégalité de Taylor-Lagrange donne une borne, puis on la calcule pour les degrés successifs.

**Étape 1.** Toutes les dérivées de $\cos$ valent $\pm\cos$ ou $\pm\sin$, donc $|\cos^{(k)}(x)| \le 1$ pour tout $k$ et tout $x$.

**Étape 2.** La dérivée d'ordre $2m + 1$ de $\cos$ en 0 vaut $\pm\sin 0 = 0$ : le polynôme de Taylor d'ordre $2m + 1$ en 0 est égal à $P_{2m}$. L'inégalité de Taylor-Lagrange à l'ordre $2m + 1$ donne, pour $0 \le x \le \frac{\pi}{4}$ :

$$|\cos x - P_{2m}(x)| \le \frac{x^{2m+2}}{(2m+2)!} \le \frac{(\pi/4)^{2m+2}}{(2m+2)!}$$

**Étape 3.** La borne vaut environ $2{,}5 \times 10^{-8}$ pour $2m = 8$ et $1{,}2 \times 10^{-10}$ pour $2m = 10$.

**Conclusion.** L'erreur est au plus $\dfrac{(\pi/4)^{2m+2}}{(2m+2)!}$ ; il faut aller jusqu'au terme en $x^{10}$, soit 6 termes, pour garantir une erreur inférieure à $10^{-9}$.

:::

```python run
from math import pi, factorial

X_MAX = pi / 4
TOLERANCE = 1e-9
for degree in range(2, 12, 2):
    error_bound = X_MAX**(degree + 2) / factorial(degree + 2)
    verdict = "< 1e-9" if error_bound < TOLERANCE else ""
    print(f"2m = {degree:2d} : borne {error_bound:.1e} {verdict}")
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

**Données.** $g(\varepsilon) = \ln(1 + \varepsilon)$, $a = 0$ ; $\varepsilon = 0{,}05$ ; tolérance relative 1 %.

**On cherche.** Le développement d'ordre 3, la valeur approchée pour 0,05, puis l'allongement maximal.

**Raisonnement.** Démonstration directe : dérivées successives de $\ln(1 + \varepsilon)$ en 0, puis comparaison de $\varepsilon$ et de son logarithme.

**Étape 1.** $g'(\varepsilon) = (1 + \varepsilon)^{-1}$, $g''(\varepsilon) = -(1 + \varepsilon)^{-2}$, $g'''(\varepsilon) = 2(1 + \varepsilon)^{-3}$. En 0 : $g(0) = 0$, $g'(0) = 1$, $g''(0) = -1$, $g'''(0) = 2$. La formule de Taylor donne :

$$P_3(\varepsilon) = \varepsilon - \frac{\varepsilon^2}{2} + \frac{2\,\varepsilon^3}{6} = \varepsilon - \frac{\varepsilon^2}{2} + \frac{\varepsilon^3}{3}$$

**Étape 2.** Avec $\varepsilon = 0{,}05$, on a $\varepsilon^2 = 0{,}0025$ et $\varepsilon^3 = 0{,}000\,125$ :

$$P_3(0{,}05) = 0{,}05 - 0{,}001\,25 + 0{,}000\,041\,7 \approx 0{,}048\,792$$

**Étape 3.** L'écart entre $\varepsilon$ et $\ln(1 + \varepsilon)$ vaut, à l'ordre 2, $\frac{\varepsilon^2}{2}$ ; rapporté à $\ln(1 + \varepsilon) \approx \varepsilon$, il vaut $\frac{\varepsilon}{2}$. La condition $\frac{\varepsilon}{2} \le 0{,}01$ équivaut à $\varepsilon \le 0{,}02$.

**Conclusion.** $\ln(1 + \varepsilon) \approx \varepsilon - \frac{\varepsilon^2}{2} + \frac{\varepsilon^3}{3}$ ; pour 5 %, la déformation vraie vaut 0,04879 ; la déformation nominale reste à moins de 1 % près jusqu'à 2 % d'allongement.

:::

```python run
from math import log

STRAIN = 0.05
RELATIVE_TOLERANCE = 0.01
CANDIDATES = (0.01, 0.02, 0.03)

series = STRAIN - STRAIN**2 / 2 + STRAIN**3 / 3
print(f"développement : {series:.6f} ; exact : {log(1 + STRAIN):.6f}")
for strain in CANDIDATES:
    true_strain = log(1 + strain)
    gap = (strain - true_strain) / true_strain
    print(f"ε = {strain} : écart relatif {100 * gap:.2f} % (tolérance {100 * RELATIVE_TOLERANCE:.0f} %)")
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

**Données.** $I = \displaystyle\int_0^1 e^{-x^2}\,\mathrm{d}x$ ; $e^u = \sum_{k=0}^{4} \frac{u^k}{k!} + R_4(u)$ ; précision voulue $10^{-3}$.

**On cherche.** Une valeur approchée de $I$ et un majorant de l'erreur.

**Raisonnement.** Démonstration directe : développement de l'exponentielle, reste de Lagrange, puis intégration d'une inégalité.

**Étape 1.** On remplace $u$ par $-x^2$ : $u^2 = x^4$, $u^3 = -x^6$, $u^4 = x^8$, d'où le polynôme $Q(x) = 1 - x^2 + \frac{x^4}{2} - \frac{x^6}{6} + \frac{x^8}{24}$ et $e^{-x^2} = Q(x) + R_4(-x^2)$.

**Étape 2.** Le reste de Lagrange de l'exponentielle à l'ordre 4 s'écrit $R_4(u) = \frac{e^{c}}{5!}\,u^5$, avec $c$ entre $u$ et 0. Si $u \le 0$, alors $c \le 0$ et $0 < e^c \le 1$ ; avec $5! = 120$, on obtient $\lvert R_4(u)\rvert \le \frac{\lvert u\rvert^5}{120}$. Pour $u = -x^2$, cela donne $\lvert R_4(-x^2)\rvert \le \frac{x^{10}}{120}$.

**Étape 3.** Une primitive de $x^{2k}$ est $\frac{x^{2k+1}}{2k+1}$ ; par linéarité :

$$\int_0^1 Q(x)\,\mathrm{d}x = 1 - \frac{1}{3} + \frac{1}{10} - \frac{1}{42} + \frac{1}{216} \approx 0{,}747\,487$$

**Étape 4.** On intègre l'inégalité de l'étape 2 sur $[0 \,; 1]$ :

$$\left\lvert I - \int_0^1 Q(x)\,\mathrm{d}x\right\rvert \le \int_0^1 \frac{x^{10}}{120}\,\mathrm{d}x = \frac{1}{11 \times 120} = \frac{1}{1\,320}$$

Or $\frac{1}{1\,320} \approx 0{,}000\,76 < 10^{-3}$.

**Conclusion.** $I \approx 0{,}7475$ à moins de $0{,}000\,76$ près ; la précision de $10^{-3}$ est garantie (la valeur exacte est $0{,}746\,82$).

:::

```python run
from math import erf, factorial, pi, sqrt

ORDER = 4  # dernier terme du développement de exp
TOLERANCE = 1e-3

series_integral = sum((-1)**k / ((2 * k + 1) * factorial(k)) for k in range(ORDER + 1))
error_bound = 1 / ((2 * ORDER + 3) * factorial(ORDER + 1))
exact = sqrt(pi) / 2 * erf(1)

print(f"intégrale du polynôme : {series_integral:.6f}")
print(f"majorant de l'erreur : {error_bound:.6f} (tolérance {TOLERANCE})")
print(f"valeur exacte : {exact:.6f} ; écart réel {series_integral - exact:.6f}")
```

![La courbe y = e^(−x²) et le polynôme 1 − x² + x⁴/2 − x⁶/6 + x⁸/24 pour x positif ; de 0 à 1, l'aire bleue vaut 0,7468 sous la courbe et 0,7475 sous le polynôme](img/tay-gauss.svg)

**Sur le graphe.**

- **Aire bleue.** C'est $I$, l'aire sous $e^{-x^2}$ entre 0 et 1 : environ 0,7468.
- **Tirets orange.** Sur $[0 \,; 1]$, le polynôme suit la courbe d'assez près pour que les aires diffèrent de 0,0007.
- **Après $x = 1{,}2$.** Le polynôme remonte alors que la courbe descend : le développement ne vaut que près de 0.
- **Interprétation.** Le reste de Lagrange transforme « environ » en « à 0,000 76 près » : c'est ce que demande un calcul de tolérance.

## Exercice 6 — Tolérance de corde d'un parcours d'outil

**Difficulté : 4/5**

**Énoncé.** Un logiciel de FAO transforme le contour d'une pièce en suite de segments (des déplacements G1) que la commande numérique exécute.

Sur un congé en quart de cercle de rayon $R = 50$ mm, chaque segment est une **corde** de longueur $L$ ; entre la corde et l'arc, la matière laissée ou enlevée en trop est la **flèche** $e$. Le bureau des méthodes fixe une **tolérance de corde** $e \le 0{,}01$ mm.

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

   $$\frac{L^2}{8R} \le 0{,}01 \quad\Longleftrightarrow\quad L \le \sqrt{8 \times 50 \times 0{,}01} = 2{,}00 \text{ mm}$$

   Le quart de cercle mesure $\pi R / 2 \approx 78{,}54$ mm. Une corde de 2 mm couvre un arc à peine plus long ($2R \arcsin(L/2R) \approx 2{,}0001$ mm), donc

   $$n = \frac{78{,}54}{2{,}0001} \approx 39{,}3 \quad\Rightarrow\quad 40 \text{ segments}$$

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
    print(f"e = {tolerance} mm : L = {chord:.3f} mm,",
          f"flèche exacte {exact_sagitta:.6f} mm, {segments} segments")
```

::: demonstration

**Données.** Arc de rayon $R = 50$ mm, corde de longueur $L$, flèche $e$ ; tolérance $e \le 0{,}01$ mm puis $0{,}001$ mm.

**On cherche.** L'expression exacte de $e$, son approximation, la longueur de corde maximale et le nombre de segments.

**Raisonnement.** Démonstration directe : le théorème de Pythagore donne $e$, puis le développement limité de $\sqrt{1 - u}$ et une inéquation donnent la corde.

**Étape 1.** Dans le triangle $OHA$ rectangle en $H$ ($H$ milieu de $[AB]$), $OA = R$, $AH = L/2$ et $OH = R - e$. Par le théorème de Pythagore ([sa démonstration](https://www.demonstrations-mathematiques.com/theoreme-de-pythagore/)) :

$$(R - e)^2 + \frac{L^2}{4} = R^2$$

On retranche $L^2/4$ aux deux membres :

$$(R - e)^2 = R^2 - \frac{L^2}{4}$$

Comme $R - e > 0$, on prend la racine carrée des deux membres :

$$R - e = \sqrt{R^2 - \frac{L^2}{4}}$$

On isole $e$ en ajoutant $e$ et en retranchant la racine aux deux membres :

$$e = R - \sqrt{R^2 - \frac{L^2}{4}}$$

**Étape 2.** Avec $u = \dfrac{L^2}{4R^2}$, $e = R\,(1 - \sqrt{1 - u})$. Le développement limité $\sqrt{1 - u} = 1 - \frac{u}{2} - \frac{u^2}{8} + o(u^2)$ donne :

$$e = \frac{L^2}{8R} + \frac{L^4}{128\,R^3} + o(L^4)$$

**Étape 3.** Au premier ordre, la tolérance s'écrit $L^2/(8R) \le 0{,}01$. On multiplie les deux membres par $8R = 400$, positif :

$$L^2 \le 8 \times 50 \times 0{,}01 = 4$$

La racine carrée est croissante ; on l'applique aux deux membres, avec $L > 0$ :

$$L \le \sqrt{4} = 2 \text{ mm}$$

Le second terme vaut alors $10^{-6}$ mm, négligeable. Le quart de cercle mesure

$$\frac{\pi R}{2} \approx 78{,}54 \text{ mm}$$

et chaque corde de 2 mm sous-tend un arc de longueur

$$2R\arcsin\frac{L}{2R} \approx 2{,}0001 \text{ mm}$$

d'où $78{,}54 / 2{,}0001 \approx 39{,}3$, arrondi à 40 segments.

**Étape 4.** Pour $e = 0{,}001$ : $L \le \sqrt{0{,}4} \approx 0{,}632$ mm et $78{,}54 \div \sqrt{0{,}4} \approx 124{,}2$, soit 125 segments.

**Conclusion.** $e = R - \sqrt{R^2 - L^2/4} \approx \dfrac{L^2}{8R}$ ; avec une tolérance de 0,01 mm, les cordes font au plus 2 mm et le quart de cercle demande 40 segments ; avec 0,001 mm, 125 segments.

:::

```python run
from math import sqrt, pi, asin, ceil

RADIUS = 50.0
quarter_arc = pi * RADIUS / 2
print(f"quart de cercle = {quarter_arc:.2f} mm")
for tolerance in (0.01, 0.001):
    chord = sqrt(8 * RADIUS * tolerance)
    second_term = chord**4 / (128 * RADIUS**3)
    arc = 2 * RADIUS * asin(chord / (2 * RADIUS))
    ratio = quarter_arc / arc
    print(f"e = {tolerance} mm : L = {chord:.3f} mm,",
          f"terme 2 = {second_term:.1e} mm, n = {ratio:.1f} → {ceil(ratio)}")
```

![1. Flèche e en fonction de la corde L pour R = 50 mm : courbe exacte et approximation L²/(8R), confondues jusqu'à 20 mm (≈ 4,17 contre 4,00 à 40 mm). 2. Zoom de 0 à 3 mm : les deux courbes sont superposées et coupent la ligne e = 0,01 mm en L = 2,00 mm](img/tay-graphe-pivot.svg)

**Sur le graphe.**

- **Panneau 1.** La flèche exacte (noir) et l'approximation $L^2/(8R)$ (orange pointillé) restent confondues tant que la corde est petite devant le rayon ; à 40 mm : $40^2/400 = 4{,}00$ contre $\approx 4{,}17$.
- **Panneau 2.** Dans la zone utile, les deux courbes sont superposées ; elles coupent la ligne de tolérance de 0,01 mm en $L = \sqrt{8 \times 50 \times 0{,}01} = 2{,}00$ mm.
- **Interprétation.** Pour des cordes courtes devant le rayon, la formule de Taylor suffit pour régler la FAO.

**Décision : on règle la FAO avec une tolérance de corde de 0,01 mm, soit des segments d'au plus 2 mm et 40 segments par quart de cercle de rayon 50. Pour une finition à 0,001 mm, on passe à 125 segments ; la formule $L = \sqrt{8Re}$, tirée de Taylor, suffit pour régler le logiciel.**

## Exercice 7 — Accélération du piston d'un compresseur (exercice pivot : dimensionner un axe)

**Difficulté : 5/5**

Un compresseur d'atelier est entraîné par un système bielle-manivelle : manivelle $OA$ de rayon $r = 40$ mm, bielle $AB$ de longueur $l = 160$ mm, rotation à 3 000 tr/min. On note $\theta$ l'angle de la manivelle, $x = OB$ la position du piston et $\lambda = \frac{r}{l} = 0{,}25$.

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

**Données.** $r = 40$ mm, $l = 160$ mm, $\lambda = 0{,}25$ ; $N = 3\,000$ tr/min ; masse du piston $m = 0{,}3$ kg ; $\theta = \omega t$.

**On cherche.** $x(\theta)$, son approximation, un majorant de l'erreur, puis l'accélération aux points morts et l'effort d'inertie maximal.

**Raisonnement.** Démonstration directe : Pythagore, développement de $\sqrt{1 - u}$ avec reste de Lagrange, formule de duplication, puis dérivation deux fois.

**Étape 1.** $H$ est le projeté de $A$ sur l'axe ; dans le triangle $OHA$, $OH = r\cos\theta$ et $AH = r\sin\theta$. Le triangle $AHB$ est rectangle en $H$, donc $HB^2 = l^2 - r^2\sin^2\theta$, et $x = OH + HB = r\cos\theta + \sqrt{l^2 - r^2\sin^2\theta}$.

**Étape 2.** On factorise $l^2$ sous la racine : $\sqrt{l^2 - r^2\sin^2\theta} = l\sqrt{1 - u}$, avec $u = \lambda^2\sin^2\theta$, compris entre 0 et $0{,}0625$. Le développement à l'ordre 1 et $l\,\lambda^2 = r\lambda$ donnent :

$$l\sqrt{1 - u} \approx l - \frac{r\lambda}{2}\sin^2\theta$$

On remplace $\sin^2\theta$ par $\frac{1 - \cos 2\theta}{2}$ et l'on ajoute $r\cos\theta$ :

$$x(\theta) \approx l - \frac{r\lambda}{4} + r\left(\cos\theta + \frac{\lambda}{4}\cos 2\theta\right)$$

**Étape 3.** Pour $h(u) = \sqrt{1 - u}$, $h''(u) = -\frac{1}{4}(1 - u)^{-3/2}$. Le reste de Lagrange d'ordre 1 vaut $\frac{h''(c)}{2}\,u^2$, avec $c$ entre 0 et $u$ ; sa valeur absolue est au plus $\frac{u^2}{8\,(1 - u)^{3/2}}$, car $(1 - c)^{-3/2}$ croît avec $c$. Avec $u \le 0{,}0625$ et le facteur $l = 160$ :

$$\lvert\text{erreur}\rvert \le 160 \times \frac{0{,}0625^2}{8 \times 0{,}9375^{3/2}} \approx 0{,}086$$

**Étape 4.** Avec $\theta = \omega t$, on dérive deux fois par rapport à $t$ ; la constante disparaît, $\cos(\omega t)$ donne $-\omega^2\cos(\omega t)$ et $\cos(2\omega t)$ donne $-4\omega^2\cos(2\omega t)$ :

$$a = -r\omega^2\left(\cos\theta + \lambda\cos 2\theta\right)$$

**Étape 5.** $\omega = \frac{2\pi \times 3\,000}{60} = 100\pi$ rad/s et $r\omega^2 = 0{,}04 \times 10\,000\,\pi^2 \approx 3\,948$ m/s². En $\theta = 0$, $\cos 0 + \lambda\cos 0 = 1{,}25$ ; en $\theta = 180°$, $\cos\pi + \lambda\cos 2\pi = -0{,}75$. D'où $\lvert a\rvert \approx 4\,935$ puis $2\,961$ m/s².

**Étape 6.** L'effort d'inertie vaut $m\,\lvert a\rvert$, maximal au point mort haut : $0{,}3 \times 4\,935 \approx 1\,480$ N.

**Conclusion.** $x(\theta) \approx l - \frac{r\lambda}{4} + r\left(\cos\theta + \frac{\lambda}{4}\cos 2\theta\right)$ à 0,086 mm près ; l'accélération vaut environ 4 935 m/s² au point mort haut et 2 961 m/s² au point mort bas ; l'axe de piston doit supporter 1 480 N d'effort d'inertie.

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
    return ROD - CRANK * ratio / 4 + CRANK * (cos(angle) + ratio / 4 * cos(2 * angle))


angles = [2 * pi * i / SAMPLES for i in range(SAMPLES + 1)]
max_error = max(abs(exact_position(a) - approx_position(a)) for a in angles)
step = 1e-4  # rad, pour la dérivée seconde numérique
second_derivative = (exact_position(step) - 2 * exact_position(0) + exact_position(-step)) / step**2

print(f"erreur maximale : {1000 * max_error:.3f} mm (majorant 0,086 mm)")
print(f"a(0) exacte ≈ {abs(second_derivative) * omega**2:.0f} m/s² ; formule {CRANK * omega**2 * (1 + ratio):.0f} m/s²")
print(f"a(180°) ≈ {CRANK * omega**2 * (1 - ratio):.0f} m/s² ; effort maximal {PISTON_MASS * CRANK * omega**2 * (1 + ratio):.0f} N")
```

![L'accélération du piston a(θ) = r ω² (cos θ + λ cos 2θ), en km/s², pour θ de 0 à 360° avec r = 40 mm, ω = 100π rad/s et l = 160 mm : 4,93 en 0° et −2,96 en 180° ; en tirets, r ω² cos θ pour une bielle infinie](img/tay-bielle-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** L'accélération avec la bielle réelle : un pic étroit de 4,93 km/s² au point mort haut, un creux aplati de 2,96 km/s² au point mort bas.
- **Tirets gris.** La sinusoïde $r\omega^2\cos\theta$ d'une bielle infiniment longue : 3,95 km/s² des deux côtés.
- **Écart.** Le terme $\lambda\cos 2\theta$, apporté par le développement, ajoute 25 % en haut et retire 25 % en bas.
- **Interprétation.** Dimensionner l'axe avec la sinusoïde seule sous-estimerait l'effort de 20 % ($3\,948$ contre $4\,935$ m/s²).

**Décision : dimensionner l'axe de piston pour 1 480 N d'effort d'inertie au point mort haut, et non pour les 1 184 N que donnerait une bielle infinie.**

# Ce qu'il faut retenir

- Le polynôme de Taylor recopie les dérivées de $f$ en $a$ :
  - $\boldsymbol{P_n(x) = \displaystyle\sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}\,(x-a)^k}$
- Le reste de Lagrange borne l'erreur :
  - $\boldsymbol{|f(x) - P_n(x)| \le M\,\dfrac{|x-a|^{n+1}}{(n+1)!}}$
- Les développements usuels en 0 :
  - $\boldsymbol{e^x = 1 + x + \dfrac{x^2}{2} + \dfrac{x^3}{6} + \dots}$
  - $\boldsymbol{\sin x = x - \dfrac{x^3}{6} + \dots}$
  - $\boldsymbol{\cos x = 1 - \dfrac{x^2}{2} + \dfrac{x^4}{24} - \dots}$
  - $\boldsymbol{(1 + x)^\alpha = 1 + \alpha x + \dfrac{\alpha(\alpha - 1)}{2}\,x^2 + \dots}$
- Flèche d'une corde (FAO) :
  - $\boldsymbol{e \approx \dfrac{L^2}{8R}}$
- Image mentale : un polynôme qui copie la courbe en un point, dérivée par dérivée, et colle de plus en plus loin.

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

- [Vidéo — Exo7 (Université de Lille) : Développements limités, partie 1 : formules de Taylor](https://pod.univ-lille.fr/exo7/video/1017-developpements-limites-partie-1-formules-de-taylor/)
- [YouTube — formule de Taylor, intuition géométrique](https://www.youtube.com/results?search_query=formule+de+Taylor+intuition+g%C3%A9om%C3%A9trique)
- [YouTube — reste de Lagrange, exercices](https://www.youtube.com/results?search_query=Taylor+Lagrange+reste+exercice+corrig%C3%A9)
- [YouTube — tolérance de corde FAO](https://www.youtube.com/results?search_query=tol%C3%A9rance+de+corde+FAO+usinage)
- [L'Université Numérique — module maths](https://moodle.luniversitenumerique.fr/course/section.php?id=3291)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
