---
id: Timmy-MAT-LIN-FREF-001
titre: Fonctions de référence et second degré : carré, inverse, racine, parabole
niveau: debutant
classe: Seconde
filiere: [lycée]
tags: [seconde, fonctions de référence, variations, extremum, parabole, inéquation, optimisation]
metiers: [Réglage machine, Conception mécanique et calcul]
ordre: 2
resume: Cinq courbes à reconnaître, celles du carré, de l'inverse, de la racine carrée, du cube et de la valeur absolue, avec leur sens de variation. Puis la parabole, quand son écriture est donnée : le sommet se lit sur un carré, les racines et le signe sur un produit, jusqu'au meilleur pliage d'une tôle.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Vient de** : [proportionnalité et fonctions](proportionnalite-fonctions.md) (3ème) · **Sert à** : [polynômes du second degré (1ère)](polynomes-second-degre.md) → [dérivation (1ère)](derivation-vitesse.md) → [exponentielle et logarithme](exponentielle-logarithme.md) → équations différentielles (BUT) · et, quand une équation ne se résout plus à la main, la [dichotomie](../fil-5-algorithmique/dichotomie.md) (fil 5)

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · fonctions : courbe représentative, variations, tableau de variations, extremums ; fonctions de référence carré, inverse, racine carrée, cube, valeur absolue · la forme canonique, le discriminant et le signe du second degré sont au programme de spécialité de première : ici, les formes utiles sont données, et on les vérifie en développant

**À la fin de ce cours, vous saurez :**

- comparer deux nombres avec le sens de variation d'une fonction de référence (exercices 1, 2 et 3) ;
- vérifier une forme donnée en la développant (exercices 4 à 7) ;
- lire un maximum ou un minimum sur une écriture avec un carré (exercices 4, 6 et 7) ;
- résoudre une inéquation avec un tableau de signes (exercices 4 à 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Toutes les dépendances ne sont pas droites

Votre scooter roule à 25 km/h, puis à 50 km/h. L'énergie à dissiper au freinage n'est pas doublée : elle est multipliée par 4. Une droite ne peut pas décrire cela.

Avec une fonction affine, quand $x$ augmente de 1, $y$ augmente toujours de la même quantité. Beaucoup de grandeurs se comportent autrement :

- **Vitesse et énergie.** Deux fois plus vite, quatre fois plus d'énergie.
- **Diamètre d'un outil.** Une fraise est un outil qui taille le métal en tournant. Si son diamètre double, elle doit tourner deux fois moins vite.
- **Taille d'une pièce.** Toutes les dimensions doublent : la masse est multipliée par 8.

Ces dépendances dessinent des **courbes**. La forme de la courbe dit déjà comment la grandeur réagit.

::: facile
Certaines grandeurs suivent une droite.
D'autres grandeurs suivent une **courbe**.
Un scooter roule 2 fois plus vite.
Son énergie devient 4 fois plus grande.
La forme de la courbe montre comment la grandeur change.
:::

## Quatre courbes à reconnaître

Posez toujours la même question : **que se passe-t-il si on double $x$ ?**

```mermaid
flowchart TB
    X["x"] --> C["x² · carré<br/>courbe en U<br/>ex. énergie ½mv²"]
    X --> I["1/x · inverse<br/>descend toujours<br/>ex. pression F / S"]
    X --> R["√x · racine<br/>monte de moins en moins<br/>ex. côté d'un carré"]
    X --> K["x³ · cube<br/>monte très vite<br/>ex. volume a³"]
```

- **Le carré** $x^2$ est multiplié par 4. Un arbre deux fois plus gros a une section quatre fois plus grande. La courbe est un **U**, symétrique, car $(-3)^2 = 3^2$.
- **L'inverse** $\dfrac{1}{x}$ est divisé par 2. Une même force sur une surface double donne une pression moitié. La courbe ne touche jamais les axes : on ne divise pas par 0.
- **La racine carrée** $\sqrt{x}$ n'est multipliée que par 1,41. Il faut multiplier $x$ par 4 pour la doubler. La courbe monte de moins en moins vite.
- **Le cube** $x^3$ est multiplié par 8. Une maquette à l'échelle 1/2 pèse 8 fois moins que la pièce. La courbe monte de plus en plus vite.

Une cinquième fonction complète la liste : la **valeur absolue** $|x|$. Elle donne la distance de $x$ à 0, donc $|-3| = |3| = 3$. Sa courbe est un **V**. À l'atelier, $|d - 25|$ mesure l'écart d'un diamètre $d$ à la cote de 25 mm demandée par le plan.

::: facile
On double $x$.
**Carré** $x^2$ : le résultat est 4 fois plus grand.
**Inverse** $1/x$ : le résultat est 2 fois plus petit.
**Racine** $\sqrt{x}$ : la courbe monte de moins en moins vite.
**Cube** $x^3$ : le résultat est 8 fois plus grand.
**Valeur absolue** $|x|$ : c'est la distance à 0.
:::

## La parabole, une courbe en U qu'on déplace

<!-- zone-niveau parabole-courbe-en-u : 3ème → Seconde -->
::: niveau 3ème
Une fonction affine $x \mapsto ax + b$ a pour représentation graphique une droite. Quand la formule contient un carré, comme $f(x) = ax^2 + bx + c$ avec un nombre $a$ différent de 0, la représentation graphique n'est plus une droite : c'est une courbe en U, appelée **parabole**. C'est la même courbe que celle de $x \mapsto x^2$, mais déplacée, étirée et parfois retournée.

Le nombre $a$, qui multiplie $x^2$, décide de l'allure. Si $a$ est positif, le U s'ouvre vers le haut et la courbe a un **point le plus bas**. Si $a$ est négatif, le U est retourné et la courbe a un **point le plus haut**. Plus $a$ est éloigné de 0, plus le U est étroit.
:::

::: niveau Seconde
Le **second degré** (étudié en détail en classe de première) généralise le carré : toute fonction $f(x) = ax^2 + bx + c$ (avec $a \ne 0$) dessine une **parabole**. C'est la même courbe en U que $x^2$, mais déplacée, étirée et parfois retournée.

Le nombre $a$ décide de l'allure. Si $a > 0$, le U s'ouvre vers le haut et la courbe a un **point le plus bas**. Si $a < 0$, le U est retourné et la courbe a un **point le plus haut**. Plus $|a|$ est grand, plus le U est étroit.
:::

::: facile
La fonction $ax^2 + bx + c$ dessine une **parabole**.
C'est un U déplacé ou retourné.
Si $a$ est positif, le U s'ouvre vers le haut.
Si $a$ est négatif, le U s'ouvre vers le bas.
:::

## Le sommet, le meilleur point

<!-- zone-niveau sommet-symetrie : 3ème → Seconde -->
::: niveau 3ème
Le point le plus bas (ou le plus haut) de la courbe s'appelle le **sommet**. En conception, c'est souvent la réponse cherchée : la section la plus grande, le coût le plus faible, la hauteur maximale d'un jet.

Plions la feuille le long de la droite verticale qui passe par le sommet. Les deux moitiés de la parabole se superposent : la courbe est **symétrique** par rapport à cette droite. Deux nombres placés à la même distance du sommet, l'un à gauche et l'autre à droite, ont donc la même image.
:::

::: niveau Seconde
Le point le plus bas (ou le plus haut) s'appelle le **sommet**. En conception, c'est souvent la réponse cherchée : la section la plus grande, le coût le plus faible, la hauteur maximale d'un jet.

La parabole est **symétrique** par rapport à la droite verticale qui passe par son sommet : deux valeurs de $x$ à égale distance du sommet donnent le même résultat.
:::

Près du sommet, la courbe est presque **plate**. Conséquence pratique : s'écarter un peu du meilleur réglage ne coûte presque rien. C'est ce qui rend les tolérances de fabrication possibles.

::: facile
Le point le plus bas ou le plus haut s'appelle le **sommet**.
C'est souvent le meilleur réglage.
Les 2 côtés du U sont pareils : la courbe est **symétrique**.
Près du sommet, la courbe est presque plate.
:::

## Les racines, là où la courbe coupe l'axe

<!-- zone-niveau racines-axe : 3ème → Seconde -->
::: niveau 3ème
Où la courbe **coupe-t-elle l'axe horizontal** ? Là où $f(x) = 0$. Ces nombres s'appellent les **racines** : ce sont les antécédents de 0.

La parabole peut couper l'axe en deux points, le toucher en un seul, son sommet, ou ne jamais le rencontrer.
:::

::: niveau Seconde
Résoudre $f(x) = 0$, c'est chercher où la parabole **coupe l'axe des abscisses**. Il y a deux points, un seul (le sommet touche l'axe) ou aucun. Quand $f(x)$ est écrit comme un produit, on lit les racines : un produit est nul si et seulement si un de ses facteurs est nul.
:::

En Première, un calcul donnera les racines à partir de $a$, $b$ et $c$ : voir les [polynômes du second degré](polynomes-second-degre.md). En Seconde, l'écriture utile est donnée.

```mermaid
flowchart TB
    F["Une même parabole,<br/>deux écritures"] --> S["Avec un carré<br/>a(x − α)² + β"]
    F --> D["Avec un produit<br/>a(x − x₁)(x − x₂)"]
    S --> T["Sommet :<br/>le meilleur point"]
    D --> R["Racines<br/>et signe"]
```

> **À retenir** : la forme d'une courbe dit où elle monte, où elle descend et où se trouve son meilleur point.

::: facile
Les **racines** sont les points où la courbe coupe l'axe horizontal.
Il peut y avoir 2 points, 1 point ou 0 point.
Un produit vaut 0 quand un de ses facteurs vaut 0.
:::

# Les formules

## Les fonctions de référence

Une fonction est **croissante** quand elle garde l'ordre, et **décroissante** quand elle l'inverse. Les intervalles se notent avec des crochets : $[0 \,; +\infty[$ contient tous les nombres positifs, 0 compris.

| Fonction | Définie pour | Variations | Exemple à l'atelier |
|---|---|---|---|
| $x \mapsto x^2$ | tout $x$ | décroissante sur $]-\infty \,; 0]$, croissante sur $[0 \,; +\infty[$ | section d'un rond, énergie de mouvement |
| $x \mapsto \dfrac{1}{x}$ | $x \ne 0$ | décroissante sur $]-\infty \,; 0[$ **et** sur $]0 \,; +\infty[$ | vitesse de rotation d'un outil |
| $x \mapsto \sqrt{x}$ | $x \ge 0$ | croissante | côté d'une plaque carrée |
| $x \mapsto x^3$ | tout $x$ | croissante | volume et masse d'une pièce |
| $x \mapsto \lvert x \rvert$ | tout $x$ | décroissante sur $]-\infty \,; 0]$, croissante sur $[0 \,; +\infty[$ | écart à la cote $\lvert d - 25 \rvert$ |

Par exemple, $1{,}5 < 1{,}6$ et le carré est croissant pour les nombres positifs, donc $1{,}5^2 < 1{,}6^2$, sans aucun calcul.

::: demonstration Le sens de variation du carré, de la racine et de l'inverse

**Données.** Deux nombres $u$ et $v$ avec $0 < u < v$.

**On cherche.** L'ordre de $u^2$ et $v^2$, de $\sqrt{u}$ et $\sqrt{v}$, puis de $\dfrac{1}{u}$ et $\dfrac{1}{v}$.

**Raisonnement.** Démonstration directe : pour comparer deux nombres, on étudie le signe de leur différence.

**Étape 1, les trois différences.** On les transforme pour lire leur signe :

:::: calcul Le signe des différences
- [3] Pour le carré, on reconnaît une identité remarquable :

  $$v^2 - u^2 = (v - u)(v + u)$$

- [4] Pour la racine, la même identité avec $\sqrt{u}$ et $\sqrt{v}$ donne $v - u = (\sqrt{v} - \sqrt{u})(\sqrt{v} + \sqrt{u})$, donc :

  $$\sqrt{v} - \sqrt{u} = \frac{v - u}{\sqrt{v} + \sqrt{u}}$$

- [1] Pour l'inverse, on réduit au même dénominateur :

  $$\frac{1}{v} - \frac{1}{u} = \frac{u - v}{u\,v}$$

::::

**Étape 2, les signes.** On sait que $u < v$, donc $v - u$ est positif et $u - v$ est négatif. Or $v + u$, $\sqrt{v} + \sqrt{u}$ et $u\,v$ sont positifs.

Les deux premières différences sont donc positives : $u^2 < v^2$ et $\sqrt{u} < \sqrt{v}$. La troisième est négative : $\dfrac{1}{v} < \dfrac{1}{u}$.

**Conclusion.** Pour les nombres positifs, le carré et la racine carrée gardent l'ordre : ils sont croissants. L'inverse change l'ordre : il est décroissant.

**Source.** [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021, partie « Variations et extrema »](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf)

:::

**Ce que cela représente.**

- **Données.** Les courbes de $x^2$, $\dfrac{1}{x}$, $\sqrt{x}$ et $x^3$ sur les mêmes axes.
- **Méthode.** On prend $x = 4$ et on compare les images.
- **Résultat.** Pour $x > 1$, l'ordre est toujours le même :

  $$\frac{1}{4} < \sqrt{4} < 4^2 < 4^3$$

- **Interprétation.** Les quatre courbes se croisent en $(1 \,; 1)$. Après ce point, le cube monte le plus vite et l'inverse descend.

![Les quatre fonctions de référence sur les mêmes axes : x² (bleu) descend puis monte, 1/x (orange) en deux branches qui descendent, √x (violet) et x³ (vert) montent ; toutes passent par (1 ; 1)](img/second-degre-reference.svg)

## Le sommet, lu sur un carré

Une fonction du second degré peut s'écrire avec un seul carré :

$$f(x) = a\,(x - \alpha)^2 + \beta$$

- $a$ : le nombre qui multiplie le carré ; il est différent de 0 ;
- $\alpha$ (« alpha ») : l'abscisse du sommet ;
- $\beta$ (« bêta ») : l'ordonnée du sommet.

Par exemple, $f(x) = (x - 5)^2 + 2$ a pour minimum 2, atteint pour $x = 5$.

Si $a > 0$, $\beta$ est le **minimum** de $f$. Si $a < 0$, c'est son **maximum**.

::: demonstration Pourquoi le sommet se lit sur le carré

**Données.** La fonction $f(x) = a\,(x - \alpha)^2 + \beta$, avec $a \ne 0$.

**On cherche.** La plus petite ou la plus grande valeur de $f(x)$.

**Raisonnement.** Démonstration directe : un carré n'est jamais négatif, et il est nul seulement quand le nombre est nul.

**Étape 1, comparer à $\beta$.** On calcule l'écart entre $f(x)$ et $\beta$ :

:::: calcul L'écart au sommet
- [3] On calcule l'image de $\alpha$ :

  $$f(\alpha) = a\,(\alpha - \alpha)^2 + \beta = \beta$$

- [4] On soustrait $\beta$ :

  $$f(x) - \beta = a\,(x - \alpha)^2$$

- [1] Le carré est positif ou nul, donc l'écart a le signe de $a$, ou bien il est nul :

  $$(x - \alpha)^2 \ge 0$$

::::

**Étape 2, conclure selon le signe de $a$.** Si $a > 0$, alors $f(x) \ge \beta$ pour tout $x$. Si $a < 0$, alors $f(x) \le \beta$ pour tout $x$. Dans les deux cas, la valeur $\beta$ est atteinte pour $x = \alpha$.

**Conclusion.** Le nombre $\beta$ est le minimum de $f$ si $a > 0$, et son maximum si $a < 0$. Le sommet est le point $S(\alpha \,; \beta)$.

**Source.** [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021, partie « Variations et extrema », même raisonnement sur « La piscine de Saint-Malo »](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf)

:::

**Ce que cela représente.**

- **Données.** La parabole $f(x) = x^2 - 4x + 3$ (partie 1 du dessin). On donne l'écriture $(x - 2)^2 - 1$.
- **Méthode.** On vérifie l'écriture donnée en la développant :

  $$(x - 2)^2 - 1 = x^2 - 4x + 4 - 1 = x^2 - 4x + 3$$

- **Résultat.** On lit $\alpha = 2$ et $\beta = -1$ : le sommet est $S(2 \,; -1)$.
- **Interprétation.** C'est la courbe de $x^2$, décalée de 2 vers la droite et de 1 vers le bas. La droite $x = 2$ est son axe de symétrie.

![1. f(x) = x² − 4x + 3 = (x − 2)² − 1 : sommet S(2 ; −1) sur l'axe x = 2, racines 1 et 3 symétriques, f(0) = f(4) = 3. 2. La même parabole à trois hauteurs : x² − 4x + 3 coupe l'axe en deux points, x² − 4x + 4 le touche en un point, x² − 4x + 5 reste au-dessus](img/second-degre-sommet-racines.svg)

## Les racines et le signe, lus sur un produit

Quand la parabole coupe l'axe en deux points, $f(x)$ s'écrit comme un produit :

$$f(x) = a\,(x - x_1)(x - x_2)$$

- $a$ : le même nombre que devant $x^2$ ;
- $x_1$ et $x_2$ : les deux racines, avec $x_1 < x_2$.

Par exemple, $2(x - 1)(x - 5)$ s'annule pour $x = 1$ et pour $x = 5$.

**La règle.** $f(x)$ a le signe de $a$, sauf entre les racines.

| $x$ | $-\infty$ | | $x_1$ | | $x_2$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $x - x_1$ | | $-$ | 0 | $+$ | | $+$ | |
| $x - x_2$ | | $-$ | | $-$ | 0 | $+$ | |
| $(x - x_1)(x - x_2)$ | | $+$ | 0 | $-$ | 0 | $+$ | |

::: demonstration Le signe d'un produit de deux facteurs

**Données.** La fonction $f(x) = a\,(x - x_1)(x - x_2)$, avec $a \ne 0$ et $x_1 < x_2$.

**On cherche.** Les racines et le signe de $f(x)$.

**Raisonnement.** Démonstration directe : on étudie le signe de chaque facteur, puis on applique la règle des signes.

**Étape 1, les racines.** Un produit est nul si et seulement si un de ses facteurs est nul. Comme $a \ne 0$, $f(x) = 0$ pour $x = x_1$ ou $x = x_2$, et seulement là.

**Étape 2, les signes.** On place $x$ par rapport aux deux racines :

:::: calcul Trois positions pour x
- [3] Si $x < x_1$, les deux facteurs sont négatifs, donc le produit est positif :

  $$(x - x_1)(x - x_2) > 0$$

- [4] Si $x_1 < x < x_2$, le premier facteur est positif et le second est négatif :

  $$(x - x_1)(x - x_2) < 0$$

- [1] Si $x > x_2$, les deux facteurs sont positifs :

  $$(x - x_1)(x - x_2) > 0$$

::::

**Étape 3, multiplier par $a$.** Un nombre $a$ positif garde ces signes ; un nombre $a$ négatif les change tous.

**Conclusion.** $f(x)$ a le signe de $a$ à l'extérieur des racines, et le signe contraire entre les racines.

**Source.** [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021, partie « Fonctions de référence », tableau de signes de $x(x - 1)$](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf)

:::

**Ce que cela représente.**

- **Données.** La même parabole, $f(x) = x^2 - 4x + 3$. On donne l'écriture $(x - 1)(x - 3)$.
- **Méthode.** On développe pour vérifier :

  $$(x - 1)(x - 3) = x^2 - 3x - x + 3 = x^2 - 4x + 3$$

- **Résultat.** Les racines sont 1 et 3, et $f(x) < 0$ pour $1 < x < 3$.
- **Interprétation.** Entre 1 et 3, la courbe passe sous l'axe. Le sommet est au milieu, en $x = 2$. Montée de 1, elle ne touche plus l'axe qu'en un point ; montée encore, elle ne le touche plus (partie 2 du dessin).

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $a$ | sens du U : $a > 0$ vers le haut, $a < 0$ vers le bas | $-2$ pour l'aire de la gouttière |
| $\alpha$, $\beta$ | coordonnées du sommet | pli de 7,5 cm, section de 112,5 cm² |
| $x_1$, $x_2$ | racines, là où $f(x) = 0$ | plis de 0 et de 15 cm : aucune section |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Droite (3ème)<br/>linéaire, affine"] --> N["Courbes (2nde)<br/>de référence,<br/>parabole"]
    N --> E0["Second degré (1ère)<br/>trouver les formes"]
    N --> E1["Dérivation (1ère)<br/>la pente au sommet"]
    N --> E3["Dichotomie (fil 5)<br/>équations sans<br/>formule"]
```

La droite montait toujours à la même allure. La parabole a une pente qui **change**, et elle est horizontale à son sommet. La [dérivation](derivation-vitesse.md) utilisera cette idée pour trouver le meilleur point de n'importe quelle courbe.

Les [polynômes du second degré](polynomes-second-degre.md) apprennent à trouver soi-même les écritures données ici. Pour les équations qu'aucune formule simple ne résout, on cherche la solution par encadrement, avec la [dichotomie](../fil-5-algorithmique/dichotomie.md).

# Exemple travaillé

**Distance d'arrêt d'un pont roulant.** Un pont roulant est une grue qui se déplace sous le toit de l'atelier. Quand l'opérateur freine à la vitesse $v$, en m/min, le chariot roule encore sur une distance $d(v)$, en cm :

$$d(v) = 0{,}01\,v^2 + 0{,}2\,v$$

- **Terme $0{,}2\,v$.** C'est la distance parcourue avant que le frein ne serre.
- **Terme $0{,}01\,v^2$.** C'est le freinage lui-même.

À quelle vitesse peut-on rouler pour s'arrêter en 3 cm au plus ? On donne l'écriture $0{,}01\,(v - 10)(v + 30)$ de $d(v) - 3$.

![1. Le pont roulant : le chariot avance à la vitesse v puis s'arrête après la distance d(v). 2. La courbe d(v) monte de plus en plus vite ; elle croise 3 cm pour v = 10 m/min, et vaut 8 cm à 20 m/min](img/second-degre-pont-roulant.svg)

**Étape 1, écrire l'inéquation.** On veut $d(v) \le 3$, donc $d(v) - 3 \le 0$ :

$$0{,}01\,v^2 + 0{,}2\,v - 3 \le 0$$

**Étape 2, vérifier l'écriture donnée.** On la développe :

$$0{,}01\,(v^2 + 30\,v - 10\,v - 300) = 0{,}01\,v^2 + 0{,}2\,v - 3$$

**Étape 3, lire les racines.** Le produit $0{,}01\,(v - 10)(v + 30)$ est nul pour $v = 10$ et pour $v = -30$.

**Étape 4, lire le signe.** Le nombre 0,01 est positif : le produit est négatif **entre** les racines, donc pour $-30 \le v \le 10$.

**Étape 5, revenir au problème.** Une vitesse est positive. Il reste $0 \le v \le 10$ : on peut rouler jusqu'à **10 m/min**.

![Parabole 0,01v² + 0,2v − 3 tracée de v = −40 à v = 20 : partie pointillée pour les vitesses négatives, racines −30 et 10, sommet (−10 ; −4), zone verte entre 0 et 10 où l'arrêt tient en 3 cm](img/second-degre-graphe-ex.svg)

**Sur le graphe.**

- **Racines.** La courbe de $d(v) - 3$ coupe l'axe en $-30$ et en $10$.
- **Sommet.** Il est au milieu des racines, en $v = -10$, à la hauteur $1 - 2 - 3 = -4$.
- **Partie grise.** Les vitesses négatives n'ont pas de sens ici.
- **Interprétation.** La zone verte montre les vitesses acceptées, de 0 à 10 m/min.

**Étape 6, vérifier.** On remplace $v$ par 10, puis par 20 :

$$d(10) = 1 + 2 = 3 \text{ cm} \qquad d(20) = 4 + 4 = 8 \text{ cm}$$

Deux fois plus vite, le chariot a besoin de 8 cm, et non de 6 : c'est l'effet du carré.

# Pièges classiques

> **Piège classique** : oublier le double produit.
>
> - **Copie fautive.** « $(x + 3)^2 = x^2 + 9$. »
> - **Diagnostic.** Pour $x = 1$, le premier vaut 16 et le second 10.
> - **Correction.** $(x + 3)^2 = x^2 + 6x + 9$.

> **Piège n°2** : comparer des inverses de signes contraires.
>
> - **Copie fautive.** « La fonction inverse est décroissante, et $-1 < 1$, donc $\frac{1}{-1} > \frac{1}{1}$. »
> - **Diagnostic.** La fonction inverse est décroissante sur chaque morceau, pas d'un morceau à l'autre.
> - **Correction.** $1/(-1) = -1$ et $1/1 = 1$, donc $1/(-1) < 1/1$. La règle demande deux nombres de même signe.

> **Piège n°3** : additionner des racines carrées.
>
> - **Copie fautive.** « $\sqrt{9 + 16} = 3 + 4 = 7$. »
> - **Diagnostic.** La racine d'une somme n'est pas la somme des racines.
> - **Correction.** $\sqrt{9 + 16} = \sqrt{25} = 5$.

> **Piège n°4** : oublier la solution négative de $x^2 = k$.
>
> - **Copie fautive.** « $x^2 = 25$, donc $x = 5$. »
> - **Diagnostic.** La courbe en U atteint la hauteur 25 deux fois.
> - **Correction.** $x = 5$ ou $x = -5$. Pour une longueur, on ne garde que 5.

> **Piège n°5** : se tromper de signe en lisant le sommet.
>
> - **Copie fautive.** « $f(x) = (x + 3)^2 - 1$, donc le sommet est en $x = 3$. »
> - **Diagnostic.** L'écriture est $(x - \alpha)^2$, et $x + 3 = x - (-3)$.
> - **Correction.** Le carré est nul pour $x = -3$ : le sommet est $S(-3 \,; -1)$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Comparer sans calculatrice

**Difficulté : 1/5**

Comparer, en utilisant seulement le sens de variation des fonctions de référence :

1. $2{,}3^2$ et $2{,}4^2$ ;
2. $\frac{1}{0{,}8}$ et $\frac{1}{0{,}9}$ ;
3. $\sqrt{50}$ et $7$.

**Solution**

La méthode est la même à chaque fois. On repère la fonction, puis on cherche un intervalle qui contient les deux nombres et où son sens de variation est connu.

1. Les deux nombres sont des carrés de nombres positifs : $0 \le 2{,}3 < 2{,}4$. Le carré est croissant sur $[0 \,; +\infty[$, il garde l'ordre : $2{,}3^2 < 2{,}4^2$.
2. Les deux nombres sont des inverses de nombres positifs : $0 < 0{,}8 < 0{,}9$. La fonction inverse est décroissante sur $]0 \,; +\infty[$, elle inverse l'ordre : $\frac{1}{0{,}8} > \frac{1}{0{,}9}$. Logique : diviser par un nombre plus petit donne un résultat plus grand.
3. On écrit 7 comme une racine pour comparer ce qui est comparable : $7 = \sqrt{49}$. Comme $49 < 50$ et que la racine est croissante, $\sqrt{50} > 7$.

::: demonstration

**Données.** Les fonctions carré, inverse et racine carrée, et deux nombres $u$ et $v$ avec $0 < u < v$.

**On cherche.** L'ordre des images, puis les trois comparaisons demandées.

**Raisonnement.** Démonstration directe : une fonction croissante garde l'ordre, une fonction décroissante l'inverse.

**Étape 1, l'ordre des images.** On applique les sens de variation des fonctions de référence :

:::: calcul L'ordre des images
- [3] Le carré est croissant sur $[0 \,; +\infty[$ :

  $$u^2 < v^2$$

- [4] La fonction inverse est décroissante sur $]0 \,; +\infty[$ :

  $$\frac{1}{u} > \frac{1}{v}$$

- [1] La racine carrée est croissante sur $[0 \,; +\infty[$ :

  $$\sqrt{u} < \sqrt{v}$$

::::

**Étape 2, les nombres.** On prend 2,3 et 2,4 pour le carré, 0,8 et 0,9 pour l'inverse, 49 et 50 pour la racine, car $7 = \sqrt{49}$.

**Conclusion.** $2{,}3^2 < 2{,}4^2$, $\dfrac{1}{0{,}8} > \dfrac{1}{0{,}9}$ et $\sqrt{50} > 7$.

:::

```python run
from math import sqrt
print(f"2,3² = {2.3**2:.2f} et 2,4² = {2.4**2:.2f}".replace(".", ","))
print(f"1/0,8 = {1 / 0.8:.2f} et 1/0,9 = {1 / 0.9:.2f}".replace(".", ","))
print(f"√50 = {sqrt(50):.3f}".replace(".", ","))
```

![Trois zooms : sur la courbe de x², 2,3 donne 5,29 et 2,4 donne 5,76 ; sur la courbe de 1/x, 0,8 donne 1,25 et 0,9 donne 1,11 ; sur la courbe de √x, 49 donne 7 et 50 donne 7,07](img/second-degre-graphe-ex1.svg)

**Sur le graphe.**

- **Zooms.** Chaque panneau zoome sur la courbe exacte, autour des deux nombres à comparer ; les axes ne partent pas de 0.
- **Carré.** $2{,}3^2 = 5{,}29 < 2{,}4^2 = 5{,}76$ : la courbe monte, le point de droite est plus haut.
- **Inverse.** $1/0{,}8 = 1{,}25$ et $1/0{,}9 \approx 1{,}11$ : la courbe descend, le point de droite est plus bas.
- **Racine.** $\sqrt{49} = 7 < \sqrt{50} \approx 7{,}07$ : la courbe monte, très lentement.
- **Interprétation.** Le sens de la pente suffit pour conclure, sans ces valeurs : c'est tout l'intérêt des fonctions de référence.

## Exercice 2 — Vitesse de rotation d'une broche

**Difficulté : 2/5**

La broche est l'axe tournant d'une machine : elle entraîne l'outil. Pour bien couper un acier, sa vitesse de rotation $N$, en tr/min (tours par minute), dépend du diamètre $D$ de l'outil, en mm :

$$N(D) = \frac{30\,000}{D}$$

1. Calculer $N(20)$ et $N(50)$.
2. Comment varie $N$ quand $D$ augmente ? Que se passe-t-il quand le diamètre double ?
3. Une vieille machine, une fraiseuse, ne dépasse pas 500 tr/min. Quel diamètre d'outil faut-il au minimum ?

**Solution**

1. **On remplace $D$ par sa valeur.**

   $$N(20) = \frac{30\,000}{20} = 1\,500 \text{ tr/min} \qquad N(50) = \frac{30\,000}{50} = 600 \text{ tr/min}$$

2. **$N$ est 30 000 fois la fonction inverse.** La fonction inverse est décroissante sur $]0 \,; +\infty[$ et on la multiplie par un nombre positif : $N$ diminue quand $D$ augmente. Si le diamètre double, $N$ est divisée par 2 :

   $$N(2D) = \frac{30\,000}{2D} = \frac{N(D)}{2}$$

3. **On cherche les $D$ tels que $N(D) \le 500$.**

   On multiplie par $D$, qui est positif, donc l'ordre ne change pas :

   $$30\,000 \le 500\,D \qquad \text{donc} \qquad D \ge \frac{30\,000}{500} = 60$$

   Il faut un outil d'au moins **60 mm** de diamètre.

::: demonstration

**Données.** $N(D) = \dfrac{c}{D}$ pour $D > 0$, avec $c = 30\,000$. La vitesse maximale est $N_{\max} = 500$ tr/min.

**On cherche.** Le sens de variation de $N$, l'effet d'un diamètre double et le plus petit diamètre possible.

**Raisonnement.** Démonstration directe : on utilise le sens de variation de l'inverse, puis on isole $D$ dans l'inéquation.

**Étape 1, le sens de variation.** Si $0 < D_1 < D_2$, alors $\dfrac{1}{D_1} > \dfrac{1}{D_2}$, car la fonction inverse est décroissante pour les nombres positifs. On multiplie par $c > 0$ : $N(D_1) > N(D_2)$. Donc $N$ est décroissante.

**Étape 2, les formules.** On remplace $D$ par $2D$, puis on résout $N(D) \le N_{\max}$ :

:::: calcul Diamètre double et diamètre minimal
- [3] Avec un diamètre double :

  $$N(2D) = \frac{c}{2D} = \frac{N(D)}{2}$$

- [4] On multiplie l'inéquation $\dfrac{c}{D} \le N_{\max}$ par $D$, qui est positif :

  $$c \le N_{\max}\,D$$

- [1] On divise par $N_{\max}$, qui est positif :

  $$D \ge \frac{c}{N_{\max}}$$

::::

**Étape 3, les nombres.** On remplace $c$ et $N_{\max}$ :

$$D \ge \frac{30\,000}{500} = 60$$

**Conclusion.** $N$ diminue quand $D$ augmente, et elle est divisée par 2 quand $D$ double. La vieille fraiseuse demande un outil d'au moins 60 mm.

:::

```python run
def speed(d):
    return 30_000 / d


print(f"N(20) = {speed(20):.0f} tr/min, N(50) = {speed(50):.0f} tr/min")
print(f"N(40) / N(20) = {speed(40) / speed(20):.2f}".replace(".", ","))
smallest = next(d for d in range(1, 200) if speed(d) <= 500)
print(f"diamètre minimal : {smallest} mm")
```

![La courbe N(D) = 30 000 / D pour D de 10 à 80 mm : elle descend toujours ; points (20 ; 1 500), (50 ; 600) et (60 ; 500)](img/second-degre-broche.svg)

**Sur le graphe.**

- **Courbe.** Une branche d'hyperbole qui descend toujours : plus l'outil est gros, plus il tourne lentement.
- **Lectures.** $D = 20$ mm donne 1 500 tr/min, $D = 50$ mm donne 600 tr/min.
- **Seuil.** La courbe passe sous 500 tr/min à partir de $D = 60$ mm.
- **Interprétation.** La pente est forte pour les petits outils : un petit écart de diamètre y change beaucoup la vitesse.

## Exercice 3 — Côté d'une plaque carrée

**Difficulté : 2/5**

Le magasin stocke des plaques de tôle carrées d'aire $A = 0{,}25$ m², $0{,}5$ m² et $1$ m².

1. Exprimer le côté $c$ d'une plaque en fonction de son aire $A$.
2. Calculer le côté de chaque plaque, au millimètre près.
3. Un collègue pense qu'une plaque d'aire double a un côté double. Que vaut vraiment le rapport des côtés ?

**Solution**

1. **L'aire d'un carré est le carré du côté.** $A = c^2$ avec $c > 0$, donc $c = \sqrt{A}$.

2. **On applique la racine carrée.**

   $$\sqrt{0{,}25} = 0{,}5 \text{ m} \qquad \sqrt{0{,}5} \approx 0{,}707 \text{ m} \qquad \sqrt{1} = 1 \text{ m}$$

3. **On compare les côtés de deux plaques dont l'aire double.**

   $$\frac{\sqrt{2A}}{\sqrt{A}} = \sqrt{2} \approx 1{,}41$$

   Le côté n'est multiplié que par 1,41 : pour doubler le côté, il faut quadrupler l'aire.

::: demonstration

**Données.** Des plaques carrées d'aire $A > 0$ et de côté $c$.

**On cherche.** Le côté $c$ en fonction de $A$, les trois côtés et le rapport des côtés quand l'aire double.

**Raisonnement.** Démonstration directe : le côté est le nombre positif dont le carré vaut l'aire.

**Étape 1, les formules.** On cherche $c$, puis le rapport des côtés :

:::: calcul Du carré à la racine
- [3] L'aire d'un carré est le carré de son côté :

  $$A = c^2$$

- [4] Un seul nombre positif a pour carré $A$ :

  $$c = \sqrt{A}$$

- [1] La racine d'un produit est le produit des racines, donc :

  $$\frac{\sqrt{2A}}{\sqrt{A}} = \frac{\sqrt{2} \times \sqrt{A}}{\sqrt{A}} = \sqrt{2}$$

::::

**Étape 2, les nombres.** $\sqrt{0{,}25} = 0{,}5$, car $0{,}5^2 = 0{,}25$. De même $\sqrt{1} = 1$. La calculatrice donne $\sqrt{0{,}5} \approx 0{,}707$ et $\sqrt{2} \approx 1{,}41$.

**Conclusion.** On a $c = \sqrt{A}$, et les côtés valent 0,5 m, environ 0,707 m et 1 m. Une plaque d'aire double a un côté environ 1,41 fois plus grand, et non 2 fois.

:::

```python run
from math import sqrt
for area in (0.25, 0.5, 1):
    print(f"A = {area} m² : côté {sqrt(area):.3f} m".replace(".", ","))
text = f"rapport des côtés quand l'aire double : {sqrt(1) / sqrt(0.5):.2f}"
print(text.replace(".", ","))
```

![La courbe c = √A avec les points (0,25 ; 0,5), (0,5 ; 0,707) et (1 ; 1)](img/second-degre-plaques.svg)

**Sur le graphe.**

- **Courbe.** La racine carrée monte de moins en moins vite : sa courbe se couche.
- **Lectures.** Les trois plaques donnent les points (0,25 ; 0,5), (0,5 ; 0,707) et (1 ; 1).
- **Comparaison.** De 0,5 à 1 m², l'aire double, mais le côté passe seulement de 0,707 à 1 m.
- **Interprétation.** La racine « écrase » les grandes valeurs : c'est la réciproque du carré.

## Exercice 4 — Sommet et racines d'une parabole

**Difficulté : 3/5**

Soit $f(x) = 2x^2 - 12x + 10$. On donne deux autres écritures : $2(x - 3)^2 - 8$ et $2(x - 1)(x - 5)$.

1. Vérifier les deux écritures en les développant.
2. Donner le sommet de la parabole. Est-ce un minimum ou un maximum ?
3. Résoudre $f(x) = 0$, puis $f(x) \le 0$.

**Solution**

1. **On développe chaque écriture.**

   $$2(x^2 - 6x + 9) - 8 = 2x^2 - 12x + 10$$

   De même pour le produit :

   $$2(x^2 - 5x - x + 5) = 2x^2 - 12x + 10$$

2. **Le sommet se lit sur le carré.** Il vaut $S(3 \,; -8)$. Le nombre 2, devant le carré, est positif : c'est un **minimum**.

3. **Les racines et le signe se lisent sur le produit.**
   - **Équation.** $f(x) = 0$ pour $x = 1$ ou $x = 5$.
   - **Inéquation.** $f(x)$ est négatif entre les racines, donc $f(x) \le 0$ sur $[1 \,; 5]$. Les bornes sont comprises, car $f$ y vaut 0.
   - **Contrôle.** Le sommet, en 3, est bien au milieu de 1 et 5.

::: demonstration

**Données.** $f(x) = 2x^2 - 12x + 10$, et les écritures $2(x - 3)^2 - 8$ et $2(x - 1)(x - 5)$.

**On cherche.** Le minimum de $f$ et les $x$ tels que $f(x) \le 0$.

**Raisonnement.** Démonstration directe : on vérifie les écritures, puis on utilise le signe d'un carré et la règle des signes.

**Étape 1, développer.** On développe chaque écriture, terme par terme :

:::: calcul Les deux écritures
- [3] Avec l'identité $(x - 3)^2 = x^2 - 6x + 9$ :

  $$2(x - 3)^2 - 8 = 2x^2 - 12x + 18 - 8 = f(x)$$

- [4] Avec la double distributivité, $(x - 1)(x - 5) = x^2 - 6x + 5$ :

  $$2(x - 1)(x - 5) = 2x^2 - 12x + 10 = f(x)$$

- [1] Les trois écritures sont donc égales pour tout $x$ :

  $$f(x) = 2(x - 3)^2 - 8 = 2(x - 1)(x - 5)$$

::::

**Étape 2, le minimum.** Pour tout $x$, $(x - 3)^2 \ge 0$, donc $f(x) \ge -8$. L'égalité a lieu pour $x = 3$.

**Étape 3, le signe.** Entre 1 et 5, $x - 1$ est positif et $x - 5$ est négatif : le produit est négatif. À l'extérieur, les deux facteurs ont le même signe : le produit est positif.

**Conclusion.** Le minimum de $f$ est $-8$, atteint en $x = 3$. Les racines sont 1 et 5, et $f(x) \le 0$ sur $[1 \,; 5]$.

:::

```python run
def f(x):
    return 2 * x**2 - 12 * x + 10


def vertex_form(x):
    return 2 * (x - 3)**2 - 8


def factored_form(x):
    return 2 * (x - 1) * (x - 5)


for x in range(0, 7):
    print(f"x = {x} : {f(x)}, {vertex_form(x)}, {factored_form(x)}")
```

![Parabole f(x) = 2x² − 12x + 10 : sommet S(3 ; −8), racines 1 et 5, axe de symétrie x = 3, f(0) = f(6) = 10, zone orange sous l'axe entre 1 et 5](img/second-degre-graphe-ex2.svg)

**Sur le graphe.**

- **Écriture avec un carré.** $f(x) = 2(x - 3)^2 - 8$ donne le sommet $S(3 \,; -8)$, le point le plus bas.
- **Écriture en produit.** $f(x) = 2(x - 1)(x - 5)$ donne les points sur l'axe des abscisses, 1 et 5.
- **Forme développée.** $f(0) = 10$ donne le point sur l'axe des ordonnées ; par symétrie d'axe $x = 3$, $f(6) = 2 \times 36 - 72 + 10 = 10$.
- **Interprétation.** La zone orange, sous l'axe, est exactement l'intervalle $[1 \,; 5]$ où $f(x) \le 0$.

## Exercice 5 — Distance de freinage d'un chariot

**Difficulté : 4/5**

Un chariot élévateur transporte des palettes. Sa distance de freinage, en mètres, vaut

$$d(v) = 0{,}01\,v^2 + 0{,}2\,v$$

où $v$ est la vitesse en km/h.

1. Calculer $d(10)$ et $d(20)$. Quand la vitesse double, la distance double-t-elle ?
2. Vérifier que $d(v) - 8 = 0{,}01\,(v - 20)(v + 40)$.
3. Dans une allée, le conducteur doit pouvoir s'arrêter en 8 m au plus. Quelle vitesse ne doit-il pas dépasser ?

**Solution**

1. **On remplace $v$.**

   $$d(10) = 0{,}01 \times 100 + 0{,}2 \times 10 = 1 + 2 = 3 \text{ m}$$

   $$d(20) = 0{,}01 \times 400 + 0{,}2 \times 20 = 4 + 4 = 8 \text{ m}$$

   La distance est multipliée par

   $$\frac{8}{3} \approx 2{,}67$$

   soit plus que doublée, à cause du terme en $v^2$.

2. **On développe.**

   $$0{,}01\,(v^2 + 40\,v - 20\,v - 800) = 0{,}01\,v^2 + 0{,}2\,v - 8$$

3. **On résout $d(v) - 8 \le 0$.** Les racines sont $-40$ et $20$. Le nombre 0,01 est positif, donc le produit est négatif entre les racines : $-40 \le v \le 20$. Une vitesse est positive : le conducteur ne doit pas dépasser **20 km/h**.

::: demonstration

**Données.** $d(v) = 0{,}01\,v^2 + 0{,}2\,v$ pour $v \ge 0$, et une distance maximale de 8 m.

**On cherche.** Les vitesses telles que $d(v) \le 8$.

**Raisonnement.** Démonstration directe : on écrit $d(v) - 8$ comme un produit, puis on étudie le signe de chaque facteur.

**Étape 1, le produit.** On développe l'écriture donnée :

:::: calcul Vérifier le produit
- [3] On développe les deux parenthèses :

  $$(v - 20)(v + 40) = v^2 + 40\,v - 20\,v - 800$$

- [4] On regroupe les termes en $v$ :

  $$(v - 20)(v + 40) = v^2 + 20\,v - 800$$

- [1] On multiplie par 0,01 :

  $$0{,}01\,(v - 20)(v + 40) = d(v) - 8$$

::::

**Étape 2, le signe.** Pour $v \ge 0$, le facteur $v + 40$ est positif. Le produit a donc le signe de $v - 20$ : il est négatif ou nul quand $v \le 20$.

**Conclusion.** La distance de freinage reste inférieure ou égale à 8 m pour $0 \le v \le 20$ km/h.

:::

```python run
def distance(v):
    return 0.01 * v ** 2 + 0.2 * v


text = f"d(10) = {distance(10):.1f} m, d(20) = {distance(20):.1f} m"
print(text.replace(".", ","))
print(f"rapport : {distance(20) / distance(10):.2f}".replace(".", ","))
speeds = [k / 10 for k in range(0, 401)]
allowed = [v for v in speeds if distance(v) <= 8 + 1e-9]
print(f"d(v) ≤ 8 m pour v de {min(allowed):.0f} à {max(allowed):.0f} km/h")
```

![La courbe d(v) = 0,01 v² + 0,2 v pour v de 0 à 30 km/h, la ligne des 8 m, les points (10 ; 3) et (20 ; 8) ; zone verte des vitesses de 0 à 20 km/h](img/second-degre-freinage.svg)

**Sur le graphe.**

- **Courbe.** Une portion de parabole qui monte de plus en plus vite.
- **Points.** (10 ; 3) et (20 ; 8) : la vitesse double, la distance est presque multipliée par 3.
- **Ligne orange.** Les 8 m de l'allée coupent la courbe en $v = 20$ km/h.
- **Interprétation.** La zone verte, de 0 à 20 km/h, est l'ensemble des vitesses sûres : c'est la solution de $d(v) \le 8$.

## Exercice 6 — Plier une tôle en gouttière

**Difficulté : 4/5**

Une bande de tôle de 30 cm de large est pliée à angle droit sur ses deux bords, de $x$ cm chacun, pour former une gouttière à section rectangulaire. Plus la section est grande, plus la gouttière évacue d'eau.

![1. La bande à plat de 30 cm, avec deux plis à x cm de chaque bord ; il reste 30 − 2x cm pour le fond. 2. La gouttière pliée vue en coupe : un rectangle de hauteur x et de largeur 30 − 2x. 3. La courbe de l'aire S(x), une parabole tournée vers le bas, maximale en x = 7,5 cm (112,5 cm²), et au-dessus de 100 cm² pour x entre 5 et 10 cm](img/second-degre-gouttiere.svg)

1. Exprimer la largeur du fond, puis l'aire $S(x)$ de la section. Pour quelles valeurs de $x$ le pliage a-t-il un sens ?
2. Vérifier que $S(x) = -2(x - 7{,}5)^2 + 112{,}5$. Quelle hauteur de pli donne la section la plus grande ?
3. Le bureau d'études, qui conçoit la gouttière, impose au moins 100 cm² de section. Vérifier que $S(x) - 100 = -2(x - 5)(x - 10)$, puis donner les hauteurs de pli possibles.

**Solution**

1. **Aire.** Chaque bord replié consomme $x$ cm de la largeur, et il y en a deux : il reste $30 - 2x$ cm pour le fond (dessin 1). La section est un rectangle de hauteur $x$ et de largeur $30 - 2x$ (dessin 2), donc

   $$S(x) = x\,(30 - 2x) = -2x^2 + 30x \ (\text{cm}^2)$$

   Pour que la gouttière existe, il faut des bords de hauteur positive, $x > 0$, et un fond de largeur positive, $30 - 2x > 0$, soit $x < 15$. Le pliage a un sens pour $0 < x < 15$.

   On voit déjà le compromis : des bords trop bas donnent une gouttière plate, des bords trop hauts ne laissent plus de fond. Entre les deux, il y a un meilleur pli.

2. **Maximum.** On développe l'écriture donnée :

   $$-2(x^2 - 15x + 56{,}25) + 112{,}5 = -2x^2 + 30x$$

   Devant le carré, $-2$ est négatif : le sommet est un **maximum** (dessin 3). La meilleure section est de **112,5 cm²**, pour des plis de **7,5 cm** et un fond de 15 cm.

3. **Contrainte.** On développe de même :

   $$-2(x^2 - 15x + 50) = -2x^2 + 30x - 100$$

   On veut $S(x) - 100 \ge 0$. Le nombre $-2$ est négatif, donc le produit est positif **entre** les racines : **$5 \le x \le 10$ cm**. C'est la zone verte du dessin 3.

   C'est une **tolérance de fabrication** : la plieuse peut s'écarter de ±2,5 cm de l'idéal sans sortir du cahier des charges.

   En s'écartant de 2,5 cm du meilleur pli, on ne perd que $112{,}5 - 100 = 12{,}5$ cm² sur 112,5, soit 11 % : la parabole est plate près de son sommet.

**Sur le graphe.**

- **Courbe.** Dessin 3 : $S(x) = -2x^2 + 30x$ pour $0 \le x \le 15$ ; elle monte jusqu'au sommet $(7{,}5 \,; 112{,}5)$ et redescend à 0 en $x = 15$, quand il n'y a plus de fond.
- **Ligne violette.** À 100 cm², elle coupe la courbe en $x = 5$ et $x = 10$ : $S(5) = 5 \times 20 = 100$ et $S(10) = 10 \times 10 = 100$.
- **Zone verte.** Entre les deux, la courbe est au-dessus de la ligne : ce sont les plis acceptables.
- **Interprétation.** Près du sommet, la courbe est presque horizontale : s'écarter un peu de 7,5 cm change à peine l'aire.

::: demonstration

**Données.** Une bande de largeur $\ell = 30$ cm, deux plis de hauteur $x$ cm, une section rectangulaire.

**On cherche.** L'aire $S(x)$, le pli qui la rend la plus grande et les plis qui donnent au moins 100 cm².

**Raisonnement.** Démonstration directe : l'écriture avec un carré donne le maximum, l'écriture en produit donne l'intervalle.

**Étape 1, l'aire.** Le fond mesure $\ell - 2x$, donc $S(x) = x(\ell - 2x)$. Pour $\ell = 30$ :

$$S(x) = -2x^2 + 30x$$

Il faut $x > 0$ et $30 - 2x > 0$, donc $0 < x < 15$.

**Étape 2, les deux écritures.** On les développe pour les vérifier :

:::: calcul Vérifier les écritures données
- [3] Le carré est $(x - 7{,}5)^2 = x^2 - 15x + 56{,}25$, donc :

  $$-2(x - 7{,}5)^2 + 112{,}5 = -2x^2 + 30x = S(x)$$

- [4] Le produit est $(x - 5)(x - 10) = x^2 - 15x + 50$, donc :

  $$-2(x - 5)(x - 10) = -2x^2 + 30x - 100$$

- [1] On reconnaît :

  $$-2(x - 5)(x - 10) = S(x) - 100$$

::::

**Étape 3, le maximum.** Un carré multiplié par $-2$ est négatif ou nul : $S(x) \le 112{,}5$, avec égalité pour $x = 7{,}5$.

**Étape 4, la contrainte.** Entre 5 et 10, les facteurs $x - 5$ et $x - 10$ sont de signes contraires. Leur produit est négatif, et multiplié par $-2$ il devient positif.

**Conclusion.** La plus grande section est 112,5 cm², pour des plis de 7,5 cm. La section atteint au moins 100 cm² pour des plis de 5 à 10 cm.

:::

```python run
section = lambda x: x * (30 - 2 * x)
xs = [k / 100 for k in range(1, 1500)]
best = max(xs, key=section)
print(f"meilleur pli : {best:.1f} cm".replace(".", ","))
print(f"section : {section(best):.1f} cm²".replace(".", ","))
ok = [x for x in xs if section(x) >= 100]
print(f"S(x) ≥ 100 pour x de {min(ok):.0f} à {max(ok):.0f} cm")
```

## Exercice 7 — Le plus grand rectangle dans une chute de tôle (exercice pivot : optimisation de la matière)

**Difficulté : 5/5**

Il reste une chute de tôle en forme de triangle $AOB$ rectangle en $O$, avec $OA = 60$ cm et $OB = 40$ cm. On veut y découper un rectangle $OPMQ$ : $P$ sur $[OA]$ avec $OP = x$ cm, $M$ sur le bord coupé $[AB]$, et $(PM)$ parallèle à $(OB)$. On note $h = PM$ la hauteur du rectangle.

![Une chute de tôle en triangle rectangle en O, OA = 60 cm horizontal, OB = 40 cm vertical ; le rectangle OPMQ de largeur OP = x et de hauteur h, avec le sommet M sur l'hypoténuse AB et (PM) parallèle à (OB)](img/second-degre-chute.svg)

1. Montrer que $h = 40 - \dfrac{2}{3}\,x$, puis que l'aire du rectangle vaut $A(x) = -\dfrac{2}{3}\,x^2 + 40\,x$. Pour quelles valeurs de $x$ le rectangle existe-t-il ?
2. Vérifier que $A(x) = -\dfrac{2}{3}(x - 30)^2 + 600$. Quelles dimensions donnent le plus grand rectangle ? Quelle part de la chute utilise-t-il ?
3. Le rectangle doit mesurer au moins 450 cm². Vérifier que $A(x) - 450 = -\dfrac{2}{3}(x - 15)(x - 45)$. Entre quelles valeurs de $x$ faut-il rester ?

**Rappel.** Les droites $(OB)$ et $(PM)$ sont parallèles. D'après le théorème de Thalès, $\dfrac{AP}{AO} = \dfrac{AM}{AB} = \dfrac{PM}{OB}$ : voir le cours [Thalès et mise à l'échelle](../fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md).

**Solution**

1. **Thalès donne la hauteur.** $AP = 60 - x$, et $(PM)$ est parallèle à $(OB)$ :

   $$\frac{PM}{OB} = \frac{AP}{AO} \qquad \text{donc} \qquad \frac{h}{40} = \frac{60 - x}{60}$$

   $$h = \frac{40\,(60 - x)}{60} = 40 - \frac{2}{3}\,x$$

   L'aire est largeur fois hauteur :

   $$A(x) = x\left(40 - \frac{2}{3}\,x\right) = -\frac{2}{3}\,x^2 + 40\,x$$

   Le rectangle existe si $x > 0$ et $h > 0$, soit $0 < x < 60$.

2. **Maximum.** On développe l'écriture donnée :

   $$-\frac{2}{3}\left(x^2 - 60\,x + 900\right) + 600 = -\frac{2}{3}\,x^2 + 40\,x$$

   Devant le carré, $-\dfrac{2}{3}$ est négatif : 600 est le maximum, atteint pour $x = 30$. Alors $h = 40 - 20 = 20$ : le meilleur rectangle mesure **30 cm sur 20 cm**. La chute a une aire de

   $$\frac{60 \times 40}{2} = 1\,200 \text{ cm}^2$$

   et le rectangle en utilise exactement **la moitié**.

3. **Contrainte.** On développe de même :

   $$-\frac{2}{3}\left(x^2 - 60\,x + 675\right) = -\frac{2}{3}\,x^2 + 40\,x - 450$$

   On veut $A(x) - 450 \ge 0$. Le nombre $-\dfrac{2}{3}$ est négatif, donc le produit est positif entre les racines : il faut **$15 \le x \le 45$ cm**.

::: demonstration

**Données.** Le triangle $AOB$ est rectangle en $O$, avec $OA = 60$ et $OB = 40$. $P$ est sur $[OA]$ avec $OP = x$, $M$ est sur $[AB]$, et $(PM)$ est parallèle à $(OB)$. On note $h = PM$.

**On cherche.** $h$ et $A(x)$, le maximum de $A$, puis les $x$ tels que $A(x) \ge 450$.

**Raisonnement.** Démonstration directe : Thalès donne $h$, l'écriture avec un carré donne le maximum, l'écriture en produit donne l'intervalle.

**Étape 1, la hauteur et l'aire.** On sait que $AP = OA - x$ :

:::: calcul De Thalès à l'aire
- [3] Les droites $(PM)$ et $(OB)$ sont parallèles, donc :

  $$\frac{h}{OB} = \frac{OA - x}{OA}$$

- [4] On multiplie par $OB$ :

  $$h = OB - \frac{OB}{OA}\,x$$

- [1] L'aire est la largeur $x$ multipliée par $h$ :

  $$A(x) = OB\,x - \frac{OB}{OA}\,x^2$$

::::

**Étape 2, les nombres.** Avec $OB = 40$ et $OA = 60$, le quotient vaut $\dfrac{2}{3}$ :

$$h = 40 - \frac{2}{3}\,x \qquad A(x) = -\frac{2}{3}\,x^2 + 40\,x$$

Le rectangle existe si $x > 0$ et $h > 0$, donc $0 < x < 60$.

**Étape 3, le maximum.** On développe $-\dfrac{2}{3}(x - 30)^2 + 600$ : on retrouve $A(x)$. Le carré est multiplié par un nombre négatif, donc $A(x) \le 600$, avec égalité pour $x = 30$ et $h = 20$.

**Étape 4, la contrainte.** On développe $-\dfrac{2}{3}(x - 15)(x - 45)$ : on retrouve $A(x) - 450$. Entre 15 et 45, les deux facteurs sont de signes contraires, donc $A(x) - 450$ est positif.

**Conclusion.** Le plus grand rectangle mesure 30 cm sur 20 cm, soit 600 cm², la moitié de la chute. L'aire atteint au moins 450 cm² pour $15 \le x \le 45$ cm.

:::

```python run
def height(x):
    return 40 - 2 * x / 3


def area(x):
    return x * height(x)


xs = [k / 10 for k in range(1, 600)]
best = max(xs, key=area)
print(f"meilleur x = {best:.0f} cm, h = {height(best):.0f} cm")
print(f"aire = {area(best):.0f} cm²")
text = f"part de la chute : {area(best) / (60 * 40 / 2):.2f}"
print(text.replace(".", ","))
allowed = [x for x in xs if area(x) >= 450 - 1e-9]
print(f"aire ≥ 450 cm² pour x de {min(allowed):.0f} à {max(allowed):.0f} cm")
```

![La parabole A(x) = −(2/3) x² + 40 x pour x de 0 à 60 cm, sommet (30 ; 600), ligne des 450 cm² coupée en x = 15 et x = 45, zone verte entre les deux](img/second-degre-chute-graphe.svg)

**Sur le graphe.**

- **Courbe.** Une parabole tournée vers le bas, nulle en $x = 0$ (pas de largeur) et en $x = 60$ (pas de hauteur).
- **Sommet.** (30 ; 600) : le meilleur rectangle, au milieu des deux zéros.
- **Ligne violette.** Les 450 cm² coupent la parabole en $x = 15$ et $x = 45$, symétriques par rapport à 30.
- **Interprétation.** La zone verte, de 15 à 45 cm, donne toutes les largeurs acceptables : une large tolérance, car la parabole est plate près de son sommet.

**Optimiser une découpe, c'est enchaîner deux outils : Thalès pour relier les longueurs, la parabole pour trouver la meilleure largeur.**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Yanis affirme : « Une pizza de 40 cm de diamètre contient deux fois plus de pizza que celle de 20 cm. » Vrai ou faux ? Justifiez avec une fonction de référence.
2. Sans calculatrice, rangez dans l'ordre croissant : $\frac{1}{7}$, $\frac{1}{5}$ et $\frac{1}{9}$.
3. Une balle suit la courbe $\boldsymbol{h(x) = -(x - 3)^2 + 10}$, en mètres. Quelle est sa hauteur maximale ? Pour quelle valeur de $x$ ?
4. On donne $\boldsymbol{f(x) = (x - 2)(x - 8)}$.
   - **Question a.** Pour quelles valeurs de $\boldsymbol{x}$ a-t-on $\boldsymbol{f(x) = 0}$ ?
   - **Question b.** Sur quel intervalle a-t-on $\boldsymbol{f(x) < 0}$ ?
5. Cette question vient du cours sur la proportionnalité. Un taxi prend 4 € de prise en charge, puis 2 € par kilomètre. Écrivez le prix $p(x)$ pour $x$ kilomètres. Cette fonction est-elle linéaire ou affine ?

**Solution**

1. **Faux : elle en contient quatre fois plus.** L'aire d'un disque dépend du carré du diamètre, et $\boldsymbol{2^2 = 4}$. À revoir : [Quatre courbes à reconnaître](#quatre-courbes-a-reconnaitre).
2. **$\boldsymbol{\frac{1}{9} < \frac{1}{7} < \frac{1}{5}}$.** Pour les nombres positifs, l'inverse change l'ordre. À revoir : [Les fonctions de référence](#les-fonctions-de-reference).
3. **10 m, pour $\boldsymbol{x = 3}$.** Le carré est précédé d'un signe moins : il ne peut que faire baisser la hauteur. À revoir : [Le sommet, lu sur un carré](#le-sommet-lu-sur-un-carre).
4. **Racines 2 et 8, négatif entre les deux.** À revoir : [Les racines et le signe, lus sur un produit](#les-racines-et-le-signe-lus-sur-un-produit).
   - **Réponse a.** Un des facteurs doit être nul : 2 ou 8.
   - **Réponse b.** Sur $\boldsymbol{]2 \,; 8[}$. Les bornes sont exclues, car $\boldsymbol{f}$ y vaut 0.
5. **$\boldsymbol{p(x) = 2x + 4}$, une fonction affine.** Les 4 € fixes l'empêchent d'être linéaire. À revoir : [proportionnalité et fonctions](proportionnalite-fonctions.md).

## L'essentiel

- Les courbes à reconnaître :
  - $\boldsymbol{x^2}$ : un U ; doubler $\boldsymbol{x}$ multiplie par 4
  - $\boldsymbol{\dfrac{1}{x}}$ : descend sur chaque morceau ; doubler $\boldsymbol{x}$ divise par 2
  - $\boldsymbol{\sqrt{x}}$ : monte de moins en moins vite
  - $\boldsymbol{x^3}$ : monte de plus en plus vite ; doubler $\boldsymbol{x}$ multiplie par 8
  - $\boldsymbol{|x|}$ : un V, la distance à 0
- Une fonction croissante garde l'ordre, une fonction décroissante l'inverse
- La parabole, selon son écriture :
  - $\boldsymbol{a(x - \alpha)^2 + \beta}$ : le sommet est $\boldsymbol{S(\alpha \,; \beta)}$
  - $\boldsymbol{a(x - x_1)(x - x_2)}$ : les racines sont $\boldsymbol{x_1}$ et $\boldsymbol{x_2}$
  - signe de $\boldsymbol{a}$, sauf entre les racines
- Image mentale : la gouttière qu'on plie. Trop basse ou trop haute, elle contient peu d'eau ; le meilleur pli est au milieu.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Comparer deux nombres | sens de variation de la fonction de référence | Exercices 1 et 2 |
| Retrouver un côté depuis une aire | $c = \sqrt{A}$ | Exercice 3 |
| Vérifier une écriture donnée | la développer | Exercice 4 |
| Trouver le meilleur point | $a(x - \alpha)^2 + \beta$ : sommet $(\alpha \,; \beta)$ | Exercices 4, 6 et 7 |
| Résoudre $f(x) = 0$ | $a(x - x_1)(x - x_2)$ : racines $x_1$ et $x_2$ | Exemple travaillé |
| Résoudre une inéquation | signe de $a$, sauf entre les racines | Exercices 5, 6 et 7 |
| Trouver les écritures soi-même | cours de Première | [Second degré](polynomes-second-degre.md) |

# Ressources et liens

## Sources du cours

- [Amaury Freslon, *Les fonctions dans l'enseignement secondaire*, université Paris-Saclay, 2020-2021](https://imo.universite-paris-saclay.fr/~amaury.freslon/Documents/MEEF/Fonctions_MEEF.pdf) : preuves « Le sens de variation du carré, de la racine et de l'inverse », « Pourquoi le sommet se lit sur le carré » et « Le signe d'un produit de deux facteurs ».

## Vidéos et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Étudier le sens de variation d'une fonction](https://youtu.be/TWbjEeiZXnw)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Représenter graphiquement un polynôme de degré 2](https://youtu.be/KK76UohzUW4)
- [Yvan Monka — Fonctions de référence (2nde)](https://www.youtube.com/results?search_query=yvan+monka+fonctions+de+r%C3%A9f%C3%A9rence+seconde)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
