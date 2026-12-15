---
id: Timmy-MAT-LIN-FREF-001
titre: Fonctions de référence et second degré : carré, inverse, racine, parabole
niveau: debutant-intermediaire
classe: Seconde
filiere: [lycée]
tags: [seconde, premiere, fonctions de référence, second degré, parabole, discriminant, optimisation]
ordre: 2
resume: Les quatre courbes à reconnaître (x², 1/x, √x, x³), puis la parabole du second degré : sommet, racines et discriminant, appliqués au meilleur pliage d'une tôle.
---

> **Fil rouge 1 (linéarité & modélisation)** · **Vient de** : [proportionnalité et fonctions](proportionnalite-fonctions.md) (3ème) · **Sert à** : [polynômes du second degré (1ère)](polynomes-second-degre.md) → [dérivation (1ère)](derivation-vitesse.md) → [exponentielle et logarithme](exponentielle-logarithme.md) → équations différentielles (BUT) · et, quand une équation ne se résout plus à la main, la [dichotomie](../fil-5-algorithmique/dichotomie.md) (fil 5)

> **Programme officiel** · Programme de mathématiques de seconde générale et technologique (BO n° 14 du 2 avril 2026) · fonctions : courbe représentative, variations, tableau de variations, extremums ; fonctions de référence carré, inverse, racine carrée, cube, valeur absolue · la forme canonique, le discriminant et le signe du second degré sont au programme de spécialité de première (approfondissement)

# Ce que la notion représente

## Toutes les dépendances ne sont pas droites

La fonction affine a pour courbe représentative une droite : quand $x$ augmente de 1, $y$ augmente toujours de la même quantité, le coefficient directeur. C'est vrai pour le prix d'une barre au mètre ou pour l'allongement d'un ressort. Mais beaucoup de grandeurs de la mécanique ne se comportent pas ainsi.

Toutes les dépendances ne sont pas des droites :

- **Énergie.** Quand une voiture roule deux fois plus vite, son énergie est multipliée par 4, pas par 2.
- **Fraise.** Quand on double le diamètre d'une fraise, sa vitesse de rotation doit être **divisée** par 2.
- **Masse.** Quand on double la taille d'une pièce, sa masse est multipliée par 8.

Ces dépendances dessinent des **courbes**, et reconnaître la forme de la courbe dit déjà comment la grandeur réagit.

::: facile
Certaines grandeurs suivent une droite.
D'autres grandeurs suivent une **courbe**.
Une voiture roule 2 fois plus vite.
Son énergie devient 4 fois plus grande.
La forme de la courbe montre comment la grandeur change.
:::

## Quatre courbes à reconnaître

Chaque fonction de référence répond à une question simple : **que se passe-t-il si on double $x$ ?**

```mermaid
flowchart TB
    X["x"] --> C["x² · carré<br/>courbe en U<br/>ex. énergie ½mv²"]
    X --> I["1/x · inverse<br/>descend toujours<br/>ex. pression F / S"]
    X --> R["√x · racine<br/>monte de moins en moins<br/>ex. v = √(2gh)"]
    X --> K["x³ · cube<br/>monte très vite<br/>ex. volume a³"]
```

- Le **carré** $x^2$ : doubler $x$ multiplie le résultat par $2^2 = 4$. C'est l'énergie cinétique $\tfrac{1}{2}mv^2$ ou la section d'un rond $\pi d^2/4$ : un arbre deux fois plus gros a une section quatre fois plus grande. La courbe a la forme d'un **U**, car $(-3)^2 = 3^2$ : elle est symétrique par rapport à l'axe vertical.
- L'**inverse** $1/x$ : doubler $x$ **divise** le résultat par 2. C'est la vitesse de rotation $N = \dfrac{1000\,V_c}{\pi D}$ à vitesse de coupe fixée, ou la pression $p = F/S$ à force fixée. La courbe descend toujours et ne touche jamais les axes : on ne divise pas par 0.
- La **racine** $\sqrt{x}$ : il faut multiplier $x$ par 4 pour doubler le résultat. Une pièce qui tombe de 4 fois plus haut n'arrive que 2 fois plus vite, car $v = \sqrt{2gh}$. La courbe monte, mais de moins en moins.
- Le **cube** $x^3$ : doubler $x$ multiplie le résultat par $2^3 = 8$. Une maquette à l'échelle 1/2 pèse 8 fois moins que la vraie pièce. La courbe monte de plus en plus vite.
- La **valeur absolue** $|x|$, cinquième fonction de référence de seconde, donne la distance de $x$ à 0 : $|-3| = |3| = 3$. Sa courbe a la forme d'un **V**. En atelier, $|d - 25|$ est l'écart d'un diamètre mesuré $d$ à la cote nominale 25 mm, qu'il soit trop grand ou trop petit.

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

Le nombre $a$, qui multiplie $x^2$, décide de l'allure : si $a$ est positif, le U s'ouvre vers le haut et la courbe a un **point le plus bas** ; si $a$ est négatif, le U est retourné et la courbe a un **point le plus haut**. Plus $a$ est éloigné de 0, plus le U est étroit.
:::

::: niveau Seconde
Le **second degré** (étudié en détail en classe de première) généralise le carré : toute fonction $f(x) = ax^2 + bx + c$ (avec $a \ne 0$) dessine une **parabole**. C'est la même courbe en U que $x^2$, mais déplacée, étirée et parfois retournée.

Le nombre $a$ décide de l'allure : si $a > 0$, le U s'ouvre vers le haut et la courbe a un **point le plus bas** ; si $a < 0$, le U est retourné et la courbe a un **point le plus haut**. Plus $|a|$ est grand, plus le U est étroit.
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

Si on plie la feuille le long de la droite verticale qui passe par le sommet, les deux moitiés de la parabole se superposent : la courbe est **symétrique** par rapport à cette droite. Deux nombres placés à la même distance du sommet, l'un à gauche et l'autre à droite, ont donc la même image.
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
Résoudre l'équation $ax^2 + bx + c = 0$, c'est chercher les antécédents de 0 par la fonction, c'est-à-dire les points où la parabole **coupe l'axe des abscisses** (l'axe horizontal). Ces nombres s'appellent les **racines**.

Selon la position de la courbe, il y a deux points, un seul (le sommet touche l'axe) ou aucun (la parabole passe entièrement au-dessus ou au-dessous de l'axe).

Un nombre calculé à partir de $a$, $b$ et $c$, le **discriminant** $\Delta$, dit lequel des trois cas on a, avant même de résoudre.
:::

::: niveau Seconde
Résoudre $ax^2 + bx + c = 0$, c'est chercher où la parabole **coupe l'axe des abscisses**. Selon sa position, il y a deux points, un seul (le sommet touche l'axe) ou aucun (la parabole passe entièrement au-dessus ou au-dessous). Le **discriminant** $\Delta$ dit lequel des trois cas on a, avant même de calculer.
:::

```mermaid
flowchart TB
    F["f(x) = ax² + bx + c"] --> S["Signe de a<br/>a > 0 : minimum<br/>a < 0 : maximum"]
    F --> T["Sommet<br/>x = −b / (2a)<br/>le meilleur point"]
    F --> D["Discriminant<br/>Δ = b² − 4ac<br/>0, 1 ou 2 racines"]
```

> **À retenir** : reconnaître la **forme** d'une dépendance (droite, U, hyperbole, racine, cube) dit déjà l'essentiel : où elle monte, où elle descend, où se trouve son meilleur point.

::: facile
Les **racines** sont les points où la courbe coupe l'axe horizontal.
Il peut y avoir 2 points, 1 point ou 0 point.
Le **discriminant** $\Delta$ dit combien il y a de points.
:::

# Les formules

## Les fonctions de référence

| Fonction | Définie pour | Variations | Exemple GMP |
|---|---|---|---|
| $x \mapsto x^2$ | tout $x$ | décroissante sur $]-\infty \,; 0]$, croissante sur $[0 \,; +\infty[$ | énergie cinétique $\tfrac{1}{2}mv^2$, section $\pi d^2/4$ |
| $x \mapsto \dfrac{1}{x}$ | $x \ne 0$ | décroissante sur $]-\infty \,; 0[$ **et** sur $]0 \,; +\infty[$ | $N = \dfrac{1000\,V_c}{\pi D}$, pression $p = F/S$ |
| $x \mapsto \sqrt{x}$ | $x \ge 0$ | croissante | vitesse de chute $v = \sqrt{2gh}$ |
| $x \mapsto x^3$ | tout $x$ | croissante | volume $a^3$, masse à l'échelle $k^3$ |
| $x \mapsto \lvert x \rvert$ | tout $x$ | décroissante sur $]-\infty \,; 0]$, croissante sur $[0 \,; +\infty[$ | écart à la cote $\lvert d - 25 \rvert$ |

Le sens de variation sert à **comparer** sans calculer : si une fonction est croissante sur un intervalle, elle range les images dans le même ordre que les nombres de cet intervalle ; si elle est décroissante, elle inverse l'ordre.

**Ce que cela représente.**

- **Données.** Les quatre courbes $x^2$, $\dfrac{1}{x}$, $\sqrt{x}$ et $x^3$ sur les mêmes axes.
- **Méthode.** On remplace $x$ par 1 : $1^2 = 1$, $1/1 = 1$, $\sqrt{1} = 1$ et $1^3 = 1$.
- **Résultat.** Les quatre courbes passent par $(1 \,; 1)$ ; pour $x > 1$, $\dfrac{1}{x} < \sqrt{x} < x^2 < x^3$.
- **Interprétation.** Une courbe qui monte garde l'ordre, une courbe qui descend l'inverse. La parabole descend jusqu'en 0 puis remonte ; l'hyperbole a deux branches, car $x = 0$ est interdit.

![Les quatre fonctions de référence sur les mêmes axes : x² (bleu) descend puis monte, 1/x (orange) en deux branches qui descendent, √x (violet) et x³ (vert) montent ; toutes passent par (1 ; 1)](img/second-degre-reference.svg)

## Approfondissement : la forme canonique et le sommet (classe de première)

On part de $f(x) = ax^2 + bx + c$ et on fait apparaître un carré. On met $a$ en facteur dans les deux premiers termes :

$$f(x) = a\left(x^2 + \frac{b}{a}\,x\right) + c$$

On reconnaît le début de $\left(x + \dfrac{b}{2a}\right)^2 = x^2 + \dfrac{b}{a}\,x + \dfrac{b^2}{4a^2}$. Il suffit donc de retirer le terme en trop :

$$f(x) = a\left(x + \frac{b}{2a}\right)^2 - \frac{b^2 - 4ac}{4a}$$

C'est la **forme canonique**, qu'on écrit

$$f(x) = a\,(x - \alpha)^2 + \beta$$

$$\alpha = -\frac{b}{2a} \qquad \beta = f(\alpha)$$

Pourquoi le sommet est-il en $\alpha$ ? Le carré $(x - \alpha)^2$ est toujours positif ou nul, et il vaut 0 seulement pour $x = \alpha$. Si $a > 0$, $f(x)$ vaut donc au moins $\beta$, et l'atteint en $\alpha$ : c'est le minimum. Si $a < 0$, c'est le maximum. Le sommet est le point $S(\alpha \,; \beta)$.

**Ce que cela représente.**

- **Données.** Panneau 1 du dessin : la parabole $f(x) = x^2 - 4x + 3$, avec $a = 1$, $b = -4$, $c = 3$.
- **Méthode.** On calcule l'abscisse du sommet :

  $$\alpha = -\frac{b}{2a} = -\frac{-4}{2 \times 1} = 2$$

  puis son ordonnée, en remplaçant $x$ par 2 :

  $$\beta = f(2) = 2^2 - 4 \times 2 + 3 = 4 - 8 + 3 = -1$$

- **Résultat.** $f(x) = (x - 2)^2 - 1$ et le sommet est $S(2 \,; -1)$ ; par symétrie, $f(0) = 3$ et $f(4) = 16 - 16 + 3 = 3$ (points bleus).
- **Interprétation.** La courbe est la parabole $x^2$ décalée de 2 vers la droite et de 1 vers le bas ; la droite $x = 2$ est son **axe de symétrie**.

![1. f(x) = x² − 4x + 3 = (x − 2)² − 1 : sommet S(2 ; −1) sur l'axe x = 2, racines 1 et 3 symétriques, f(0) = f(4) = 3. 2. x² − 4x + 3 (Δ = 4, deux racines), x² − 4x + 4 (Δ = 0, une racine 2), x² − 4x + 5 (Δ = −4, aucune racine)](img/second-degre-sommet-racines.svg)

## Approfondissement : le discriminant (classe de première)

Dans la forme canonique, le nombre $b^2 - 4ac$ est apparu tout seul. On l'appelle **discriminant** :

$$\Delta = b^2 - 4ac$$

Résoudre $f(x) = 0$ revient alors à résoudre

$$\left(x + \frac{b}{2a}\right)^2 = \frac{\Delta}{4a^2}$$

Le membre de gauche est un carré, donc positif. Trois cas :

- **$\Delta > 0$** : on prend les deux racines carrées, positive et négative, et on obtient deux solutions :

  $$x_1 = \frac{-b - \sqrt{\Delta}}{2a} \qquad x_2 = \frac{-b + \sqrt{\Delta}}{2a}$$

- **$\Delta = 0$** : une seule solution, le sommet touche l'axe :

  $$x_0 = -\frac{b}{2a}$$

- **$\Delta < 0$** : un carré ne peut pas être négatif, il n'y a **aucune racine réelle**. La parabole ne coupe pas l'axe.

Quand il y a deux racines, la **forme factorisée** est $f(x) = a\,(x - x_1)(x - x_2)$, et le sommet est exactement **au milieu** des deux racines, par symétrie.

**Ce que cela représente.**

- **Données.** Panneau 2 du dessin : trois paraboles de même forme, montées de 1 à chaque fois.
- **Méthode.** On calcule $\Delta = b^2 - 4ac$ pour chacune.
- **Résultat.** Bleu, $x^2 - 4x + 3$ : $\Delta = 16 - 12 = 4 > 0$, deux racines, de milieu $x = 2$ :

  $$x_1 = \frac{4 - 2}{2} = 1 \qquad x_2 = \frac{4 + 2}{2} = 3$$

  Violet, $x^2 - 4x + 4 = (x - 2)^2$ : $\Delta = 16 - 16 = 0$, le sommet $(2 \,; 0)$ touche l'axe. Orange, $x^2 - 4x + 5$ : $\Delta = 16 - 20 = -4 < 0$, le sommet $(2 \,; 1)$ reste au-dessus.
- **Interprétation.** Le signe de $\Delta$ dit si la parabole **coupe** l'axe des abscisses : 2, 1 ou 0 points.

| Symbole | Signification | Lecture graphique |
|---|---|---|
| $a$ | ouverture et sens du U | $a > 0$ : minimum ; $a < 0$ : maximum |
| $\alpha$, $\beta$ | coordonnées du sommet | le meilleur (ou le pire) point |
| $\Delta$ | nombre de racines | 0, 1 ou 2 points sur l'axe des abscisses |
| $x_1$, $x_2$ | racines | là où $f(x) = 0$ |

## Approfondissement : le signe d'un second degré (classe de première)

Pour résoudre une inéquation comme $f(x) \ge 0$, on regarde la courbe. Une parabole en U ($a > 0$) est **sous l'axe entre ses racines** et au-dessus à l'extérieur. Retournée ($a < 0$), c'est l'inverse. Retenir : **« signe de $a$ à l'extérieur des racines »**.

En classe : les fonctions de référence, leurs variations et le signe d'un produit de facteurs affines se voient en **seconde** ; la forme canonique, le discriminant et le signe du second degré en **première** (spécialité). En seconde, on vérifie une forme canonique ou factorisée donnée en la **développant**, comme dans les démonstrations des exercices.

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P["Droite (3ème)<br/>linéaire, affine"] --> N["Courbes<br/>(2nde, 1ère)<br/>référence<br/>second degré"]
    N --> E1["Dérivation (1ère)<br/>sommet : f′(x) = 0"]
    N --> E2["Exponentielle<br/>une 5e courbe"]
    N --> E3["Dichotomie (fil 5)<br/>si Δ ne suffit pas"]
    E1 --> E4["Optimisation<br/>EDO (BUT)"]
```

La droite avait un coefficient directeur constant ; la parabole a une pente qui **change**, et son sommet est le point où cette pente vaut zéro (la courbe y est horizontale). La dérivation (1ère) dira exactement cela : $f'(\alpha) = 0$ au sommet, et elle permettra de trouver le meilleur point de **n'importe quelle** courbe, pas seulement des paraboles.

Le second degré est aussi le dernier degré qu'on résout toujours avec une formule simple. Dès le degré 3, les formules deviennent impraticables et on passe aux méthodes numériques du fil 5, comme la dichotomie.

On retrouvera le second degré là où on ne l'attend pas : en BUT, les valeurs propres d'une matrice $2 \times 2$ (algèbre linéaire) et l'équation caractéristique d'un système masse-ressort (équations différentielles) sont des équations du second degré, et le signe de $\Delta$ y dira si la pièce vibre ou non.

# Exemple travaillé

**Distance d'arrêt d'un pont roulant.** Un pont roulant déplace des charges dans un atelier. Quand l'opérateur freine à la vitesse $v$ (en m/min), le chariot roule encore sur une distance $d(v) = 0{,}01\,v^2 + 0{,}2\,v$ (en cm) avant de s'arrêter.

- **Terme $0{,}2\,v$.** Il vient du temps de réaction du frein : on roule à vitesse constante pendant ce temps.
- **Terme $0{,}01\,v^2$.** Il vient du freinage lui-même : l'énergie à dissiper grandit comme $v^2$.

À quelle vitesse maximale peut-on rouler pour s'arrêter en moins de 3 cm ? (Cet exemple utilise le discriminant, vu en première.)

![1. Le pont roulant : le chariot avance à la vitesse v puis s'arrête après la distance d(v). 2. La courbe d(v) monte de plus en plus vite ; elle croise 3 cm pour v = 10 m/min, et vaut 8 cm à 20 m/min](img/second-degre-pont-roulant.svg)

**Étape 1, écrire l'équation.** On cherche la vitesse pour laquelle la distance vaut exactement 3 cm, puis on passe tout du même côté pour avoir la forme $ax^2 + bx + c = 0$ :

$$0{,}01\,v^2 + 0{,}2\,v = 3 \iff 0{,}01\,v^2 + 0{,}2\,v - 3 = 0$$

On lit $a = 0{,}01$, $b = 0{,}2$ et $c = -3$.

**Étape 2, calculer le discriminant.** Il dit combien de solutions on doit attendre :

$$\Delta = 0{,}2^2 - 4 \times 0{,}01 \times (-3) = 0{,}04 + 0{,}12 = 0{,}16$$

$\Delta > 0$ : deux racines, et $\sqrt{\Delta} = 0{,}4$.

**Étape 3, calculer les racines.**

$$v_1 = \frac{-0{,}2 + 0{,}4}{0{,}02} = 10$$

$$v_2 = \frac{-0{,}2 - 0{,}4}{0{,}02} = -30$$

**Étape 4, revenir au problème.** Une vitesse est positive : la racine $-30$ est une solution du calcul, pas du problème, on l'écarte. Pour $v \ge 0$, les deux termes de $d(v)$ augmentent avec $v$, donc $d$ est croissante : la distance reste sous 3 cm tant que $v \le 10$ m/min.

![Parabole 0,01v² + 0,2v − 3 tracée de v = −40 à v = 20 : partie pointillée pour les vitesses négatives, racines −30 et 10, sommet (−10 ; −4), zone verte entre 0 et 10 où l'arrêt tient en 3 cm](img/second-degre-graphe-ex.svg)

**Sur le graphe.**

- **Courbe.** La fonction de l'équation, $p(v) = d(v) - 3 = 0{,}01\,v^2 + 0{,}2\,v - 3$, tracée même pour $v < 0$ ; elle coupe l'axe en $-30$ et $10$.
- **Sommet.** Au milieu des racines :

  $$v = -\frac{b}{2a} = -\frac{0{,}2}{2 \times 0{,}01} = -10$$

  On remplace $v$ par $-10$ :

  $$p(-10) = 0{,}01 \times 100 - 2 - 3 = -4$$

- **En $v = 0$.** $p(0) = -3$ : à l'arrêt, la distance est nulle, 3 cm sous la limite.
- **Interprétation.** $p(v) < 0$, donc $d(v) < 3$, entre $-30$ et $10$ ; la partie grise n'a pas de sens physique. Il reste la zone verte, $0 \le v \le 10$, comme par le calcul.

**Étape 5, vérifier.**

$$d(10) = 0{,}01 \times 100 + 0{,}2 \times 10 = 1 + 2 = 3 \text{ cm} \;✓$$

Le terme en $v^2$ domine aux grandes vitesses : doubler la vitesse fait bien plus que doubler la distance, $d(20) = 4 + 4 = 8$ cm, et non 6. C'est la même raison qui impose de rouler lentement près d'un poste de travail.

# Pièges classiques

> **Piège classique** : développer $(a + b)^2$ en $a^2 + b^2$. Il manque le double produit : $(a + b)^2 = a^2 + 2ab + b^2$. De même, $\sqrt{a + b} \ne \sqrt{a} + \sqrt{b}$ : $\sqrt{9 + 16} = 5$, pas $3 + 4 = 7$.

> **Piège n°2** : dire que $1/x$ est décroissante sur $\mathbb{R}^*$. Elle l'est sur chaque morceau, mais pas d'un morceau à l'autre : $-1 < 1$ et pourtant
>
> $$\frac{1}{-1} = -1 < \frac{1}{1} = 1$$
>
> On compare deux inverses seulement quand les nombres ont le **même signe**.

> **Piège n°3** : garder une racine qui n'a pas de sens physique. L'équation donne deux solutions, le problème parfois une seule (vitesse, longueur, durée positives). Toujours relire la question avant de conclure, comme pour $v_2 = -30$ dans l'exemple.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Comparer sans calculatrice

**Difficulté : 1/5**

Comparer, en utilisant seulement le sens de variation des fonctions de référence :

1. $2{,}3^2$ et $2{,}4^2$ ;
2. $\frac{1}{0{,}8}$ et $\frac{1}{0{,}9}$ ;
3. $\sqrt{50}$ et $7$.

**Solution**

La méthode est la même à chaque fois : on repère la fonction, on vérifie que les deux nombres sont dans un intervalle où elle a un sens de variation connu, puis on conclut.

1. Les deux nombres sont des carrés de nombres positifs : $0 \le 2{,}3 < 2{,}4$. Le carré est croissant sur $[0 \,; +\infty[$, il garde l'ordre : $2{,}3^2 < 2{,}4^2$.
2. Les deux nombres sont des inverses de nombres positifs : $0 < 0{,}8 < 0{,}9$. L'inverse est décroissante sur $]0 \,; +\infty[$, elle inverse l'ordre : $\frac{1}{0{,}8} > \frac{1}{0{,}9}$. Logique : diviser par un nombre plus petit donne un résultat plus grand.
3. On écrit 7 comme une racine pour comparer ce qui est comparable : $7 = \sqrt{49}$. Comme $49 < 50$ et que la racine est croissante, $\sqrt{50} > 7$.

::: demonstration

**Données.** Les fonctions carré, inverse et racine carrée et leurs sens de variation.

**On cherche.** L'ordre de $2{,}3^2$ et $2{,}4^2$, de $\dfrac{1}{0{,}8}$ et $\dfrac{1}{0{,}9}$, de $\sqrt{50}$ et $7$.

**Raisonnement.** Démonstration directe : le sens de variation de chaque fonction de référence conserve ou inverse l'ordre.

**Étape 1.** La fonction carré est strictement croissante sur $[0 \,; +\infty[$ ; or $2{,}3$ et $2{,}4$ appartiennent à cet intervalle et $2{,}3 < 2{,}4$, donc :

$$2{,}3^2 < 2{,}4^2$$

**Étape 2.** La fonction inverse est strictement décroissante sur $]0 \,; +\infty[$ ; or $0 < 0{,}8 < 0{,}9$, donc l'ordre est inversé :

$$\frac{1}{0{,}8} > \frac{1}{0{,}9}$$

**Étape 3.** On écrit $7 = \sqrt{49}$. La fonction racine carrée est strictement croissante sur $[0 \,; +\infty[$ et $49 < 50$, donc :

$$\sqrt{49} < \sqrt{50}$$

**Conclusion.** $2{,}3^2 < 2{,}4^2$, $\dfrac{1}{0{,}8} > \dfrac{1}{0{,}9}$ et $\sqrt{50} > 7$.

:::

```python run
from math import sqrt
print("2,3² =", round(2.3**2, 2), "< 2,4² =", round(2.4**2, 2), ":", 2.3**2 < 2.4**2)
print("1/0,8 =", 1 / 0.8, "> 1/0,9 =", round(1 / 0.9, 3), ":", 1 / 0.8 > 1 / 0.9)
print("√50 =", round(sqrt(50), 3), "> 7 :", sqrt(50) > 7)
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

Pour usiner un acier à la bonne vitesse de coupe, la vitesse de rotation de la broche $N$ (en tr/min) dépend du diamètre $D$ de l'outil (en mm) selon

$$N(D) = \frac{30\,000}{D}$$

1. Calculer $N(20)$ et $N(50)$.
2. Comment varie $N$ quand $D$ augmente ? Que se passe-t-il quand le diamètre double ?
3. La broche d'une vieille fraiseuse ne dépasse pas 500 tr/min. Quel diamètre d'outil faut-il au minimum ?

**Solution**

1. **On remplace $D$ par sa valeur.**

   $$N(20) = \frac{30\,000}{20} = 1\,500 \text{ tr/min} \qquad N(50) = \frac{30\,000}{50} = 600 \text{ tr/min}$$

2. **$N$ est 30 000 fois la fonction inverse.** La fonction inverse est décroissante sur $]0 \,; +\infty[$ et on la multiplie par un nombre positif : $N$ diminue quand $D$ augmente. Si le diamètre double, $N$ est divisée par 2 :

   $$N(2D) = \frac{30\,000}{2D} = \frac{N(D)}{2}$$

3. **On cherche les $D$ tels que $N(D) \le 500$.**

   $$\frac{30\,000}{D} \le 500 \iff 30\,000 \le 500\,D \iff D \ge 60$$

   (on multiplie par $D > 0$, l'ordre ne change pas). Il faut un outil d'au moins **60 mm** de diamètre.

::: demonstration

**Données.** $N(D) = \dfrac{30\,000}{D}$ pour $D > 0$ ; vitesse maximale de 500 tr/min.

**On cherche.** $N(20)$, $N(50)$, le sens de variation de $N$ et le plus petit diamètre possible.

**Raisonnement.** Démonstration directe : on utilise le sens de variation de la fonction inverse, puis on résout une inéquation en multipliant par un nombre positif.

**Étape 1.** On calcule les deux images :

$$N(20) = \frac{30\,000}{20} = 1\,500 \qquad N(50) = \frac{30\,000}{50} = 600$$

**Étape 2.** Si $0 < D_1 < D_2$, la fonction inverse étant décroissante sur $]0 \,; +\infty[$ :

$$\frac{1}{D_1} > \frac{1}{D_2} \qquad \text{donc} \qquad \frac{30\,000}{D_1} > \frac{30\,000}{D_2}$$

car on multiplie par $30\,000 > 0$ : $N$ est décroissante.

**Étape 3.** Pour $D > 0$, on multiplie les deux membres de $\dfrac{30\,000}{D} \le 500$ par $D$, positif :

$$30\,000 \le 500\,D \qquad \text{donc} \qquad D \ge \frac{30\,000}{500} = 60$$

**Conclusion.** $N(20) = 1\,500$ tr/min et $N(50) = 600$ tr/min ; $N$ diminue quand $D$ augmente et est divisée par 2 quand $D$ double ; la vieille fraiseuse demande un outil d'au moins 60 mm.

:::

```python run
def vitesse(d):
    return 30_000 / d


print(f"N(20) = {vitesse(20):.0f} tr/min, N(50) = {vitesse(50):.0f} tr/min")
print(f"N(40) / N(20) = {vitesse(40) / vitesse(20):.2f}")
plus_petit = next(d for d in range(1, 200) if vitesse(d) <= 500)
print(f"diamètre minimal : {plus_petit} mm")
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

**Données.** Des plaques carrées d'aire $A$ ; $A = 0{,}25$, $0{,}5$ et $1$ m².

**On cherche.** Le côté $c$ en fonction de $A$, les trois côtés et le rapport des côtés quand l'aire double.

**Raisonnement.** Démonstration directe : le côté est le nombre positif dont le carré vaut l'aire, c'est-à-dire la racine carrée de l'aire.

**Étape 1.** Pour un carré de côté $c > 0$, $A = c^2$. Le seul nombre positif de carré $A$ est $\sqrt{A}$, donc $c = \sqrt{A}$.

**Étape 2.** $\sqrt{0{,}25} = 0{,}5$ car $0{,}5^2 = 0{,}25$ ; $\sqrt{1} = 1$ ; $\sqrt{0{,}5} \approx 0{,}707$ car $0{,}707^2 \approx 0{,}4998$.

**Étape 3.** Pour $A > 0$, $\sqrt{2A} = \sqrt{2} \times \sqrt{A}$, donc :

$$\frac{\sqrt{2A}}{\sqrt{A}} = \sqrt{2} \approx 1{,}41$$

**Conclusion.** $c = \sqrt{A}$ ; les côtés valent 0,5 m, environ 0,707 m et 1 m ; une plaque d'aire double a un côté environ 1,41 fois plus grand, et non 2 fois.

:::

```python run
from math import sqrt
for aire in (0.25, 0.5, 1):
    print(f"A = {aire} m² : côté {sqrt(aire):.3f} m")
print(f"rapport des côtés quand l'aire double : {sqrt(1) / sqrt(0.5):.2f}")
```

![La courbe c = √A avec les points (0,25 ; 0,5), (0,5 ; 0,707) et (1 ; 1)](img/second-degre-plaques.svg)

**Sur le graphe.**

- **Courbe.** La racine carrée monte de moins en moins vite : sa courbe se couche.
- **Lectures.** Les trois plaques donnent les points (0,25 ; 0,5), (0,5 ; 0,707) et (1 ; 1).
- **Comparaison.** De 0,5 à 1 m², l'aire double, mais le côté passe seulement de 0,707 à 1 m.
- **Interprétation.** La racine « écrase » les grandes valeurs : c'est la réciproque du carré.

## Exercice 4 — Forme canonique et racines

**Difficulté : 3/5**

Soit $f(x) = 2x^2 - 12x + 10$. (En seconde, on vérifie les formes données par développement ; en première, on les trouve avec le discriminant.)

1. Donner le sommet de la parabole et la forme canonique.
2. Calculer les racines et la forme factorisée.
3. Sur quel intervalle a-t-on $f(x) \le 0$ ?

**Solution**

On lit d'abord les coefficients : $a = 2$, $b = -12$, $c = 10$.

1. **Sommet.** L'abscisse du sommet se calcule avec $b$ et $a$, puis on remplace dans $f$ pour l'ordonnée :

   $$\alpha = -\frac{-12}{2 \times 2} = 3$$

   $$\beta = f(3) = 2 \times 9 - 12 \times 3 + 10 = -8$$

   Forme canonique : $f(x) = 2(x - 3)^2 - 8$. Sommet $S(3 \,; -8)$. C'est un **minimum** car $a = 2 > 0$ : le U s'ouvre vers le haut.

2. **Racines.** Le discriminant :

   $$\Delta = (-12)^2 - 4 \times 2 \times 10 = 144 - 80 = 64$$

   $\Delta > 0$, donc deux racines, et $\sqrt{\Delta} = 8$ :

   $$x_1 = \frac{12 - 8}{4} = 1$$

   $$x_2 = \frac{12 + 8}{4} = 5$$

   Forme factorisée : $f(x) = 2(x - 1)(x - 5)$. Contrôle par la symétrie : le sommet ($x = 3$) est bien au milieu de 1 et 5.

3. **Signe.** La parabole est en U ($a > 0$) : elle descend sous l'axe entre ses racines et remonte au-dessus à l'extérieur. Donc $f(x) \le 0$ sur $[1 \,; 5]$. Les bornes sont incluses, car $f$ y vaut 0.

::: demonstration

**Données.** $f(x) = 2x^2 - 12x + 10$ pour tout réel $x$.

**On cherche.** La forme canonique, le sommet, la forme factorisée et l'ensemble des $x$ tels que $f(x) \le 0$.

**Raisonnement.** Démonstration directe : on vérifie chaque forme en la développant, puis on lit le minimum et le signe du produit.

**Étape 1.** On développe la forme proposée $2(x - 3)^2 - 8$ :

$$2(x^2 - 6x + 9) - 8 = 2x^2 - 12x + 18 - 8 = 2x^2 - 12x + 10 = f(x)$$

**Étape 2.** Pour tout $x$, $(x - 3)^2 \ge 0$, donc $f(x) \ge -8$, avec égalité seulement pour $x = 3$ : $f$ admet un minimum $-8$ atteint en 3, et le sommet est $S(3 \,; -8)$.

**Étape 3.** On développe la forme proposée $2(x - 1)(x - 5)$ :

$$2(x^2 - 5x - x + 5) = 2x^2 - 12x + 10 = f(x)$$

Un produit est nul si et seulement si l'un de ses facteurs est nul : les racines sont 1 et 5.

**Étape 4.** Signe du produit : $x - 1$ et $x - 5$ sont tous deux positifs si $x > 5$, tous deux négatifs si $x < 1$, de signes contraires entre 1 et 5. Avec le facteur $2 > 0$, $f(x) \le 0$ exactement pour $1 \le x \le 5$.

**Conclusion.** $f(x) = 2(x - 3)^2 - 8 = 2(x - 1)(x - 5)$ ; le sommet est $S(3 \,; -8)$, les racines sont 1 et 5, et $f(x) \le 0$ sur $[1 \,; 5]$.

:::

```python run
f = lambda x: 2 * x**2 - 12 * x + 10
canonique = lambda x: 2 * (x - 3)**2 - 8
factorisee = lambda x: 2 * (x - 1) * (x - 5)
xs = [k / 10 for k in range(-20, 81)]
print("formes égales :", all(abs(f(x) - canonique(x)) < 1e-9 and abs(f(x) - factorisee(x)) < 1e-9 for x in xs))
print("minimum sur la grille :", min(f(x) for x in xs), "en x =", min(xs, key=f))
negatifs = [x for x in xs if f(x) <= 0]
print("f(x) ≤ 0 de", min(negatifs), "à", max(negatifs))
```

![Parabole f(x) = 2x² − 12x + 10 : sommet S(3 ; −8), racines 1 et 5, axe de symétrie x = 3, f(0) = f(6) = 10, zone orange sous l'axe entre 1 et 5](img/second-degre-graphe-ex2.svg)

**Sur le graphe.**

- **Forme canonique.** $f(x) = 2(x - 3)^2 - 8$ donne le sommet $S(3 \,; -8)$, le point le plus bas.
- **Forme factorisée.** $f(x) = 2(x - 1)(x - 5)$ donne les points sur l'axe des abscisses, 1 et 5.
- **Forme développée.** $f(0) = 10$ donne le point sur l'axe des ordonnées ; par symétrie d'axe $x = 3$, $f(6) = 2 \times 36 - 72 + 10 = 10$.
- **Interprétation.** La zone orange, sous l'axe, est exactement l'intervalle $[1 \,; 5]$ où $f(x) \le 0$.

## Exercice 5 — Distance de freinage d'un chariot

**Difficulté : 4/5**

Dans un atelier, la distance de freinage d'un chariot élévateur, en mètres, est modélisée par

$$d(v) = 0{,}01\,v^2 + 0{,}2\,v$$

où $v$ est la vitesse en km/h.

1. Calculer $d(10)$ et $d(20)$. Quand la vitesse double, la distance double-t-elle ?
2. Dans une allée, le cariste doit pouvoir s'arrêter en 8 m au plus. Quelle vitesse ne doit-il pas dépasser ?

**Solution**

1. **On remplace $v$.**

   $$d(10) = 0{,}01 \times 100 + 0{,}2 \times 10 = 1 + 2 = 3 \text{ m}$$

   $$d(20) = 0{,}01 \times 400 + 0{,}2 \times 20 = 4 + 4 = 8 \text{ m}$$

   La distance est multipliée par

   $$\frac{8}{3} \approx 2{,}67$$

   soit plus que doublée, à cause du terme en $v^2$.

2. **On résout $d(v) \le 8$.** On multiplie par 100, positif, pour n'avoir que des entiers :

   $$0{,}01\,v^2 + 0{,}2\,v \le 8 \iff v^2 + 20\,v - 800 \le 0$$

   Le discriminant :

   $$\Delta = 20^2 - 4 \times 1 \times (-800) = 400 + 3\,200 = 3\,600$$

   $$v_1 = \frac{-20 - 60}{2} = -40 \qquad v_2 = \frac{-20 + 60}{2} = 20$$

   La parabole $v^2 + 20v - 800$ est en U, donc négative entre ses racines : $-40 \le v \le 20$. Une vitesse est positive : le cariste ne doit pas dépasser **20 km/h**.

::: demonstration

**Données.** $d(v) = 0{,}01\,v^2 + 0{,}2\,v$ pour $v \ge 0$ ; distance d'arrêt maximale 8 m.

**On cherche.** $d(10)$, $d(20)$ et l'ensemble des vitesses telles que $d(v) \le 8$.

**Raisonnement.** Démonstration directe : on se ramène à un trinôme du second degré, on le factorise grâce à ses racines, puis on étudie le signe du produit.

**Étape 1.** On calcule $d(10) = 1 + 2 = 3$ et $d(20) = 4 + 4 = 8$.

**Étape 2.** On multiplie l'inéquation $d(v) \le 8$ par 100, nombre positif : l'ordre est conservé.

$$v^2 + 20\,v - 800 \le 0$$

**Étape 3.** On développe la forme proposée $(v + 40)(v - 20)$ :

$$v^2 - 20\,v + 40\,v - 800 = v^2 + 20\,v - 800$$

**Étape 4.** Pour $v \ge 0$, le facteur $v + 40$ est strictement positif ; le produit est donc négatif ou nul exactement quand $v - 20 \le 0$, c'est-à-dire $v \le 20$.

**Conclusion.** $d(10) = 3$ m et $d(20) = 8$ m, soit plus du double ; la distance de freinage reste inférieure ou égale à 8 m pour $0 \le v \le 20$ km/h.

:::

```python run
def distance(v):
    return 0.01 * v ** 2 + 0.2 * v


print(f"d(10) = {distance(10):.1f} m, d(20) = {distance(20):.1f} m, rapport {distance(20) / distance(10):.2f}")
vitesses = [k / 10 for k in range(0, 401)]
admises = [v for v in vitesses if distance(v) <= 8 + 1e-9]
print(f"d(v) ≤ 8 m pour v de {min(admises)} à {max(admises)} km/h")
```

![La courbe d(v) = 0,01 v² + 0,2 v pour v de 0 à 30 km/h, la ligne des 8 m, les points (10 ; 3) et (20 ; 8) ; zone verte des vitesses de 0 à 20 km/h](img/second-degre-freinage.svg)

**Sur le graphe.**

- **Courbe.** Une portion de parabole qui monte de plus en plus vite.
- **Points.** (10 ; 3) et (20 ; 8) : la vitesse double, la distance est presque multipliée par 3.
- **Ligne orange.** Les 8 m de l'allée coupent la courbe en $v = 20$ km/h.
- **Interprétation.** La zone verte, de 0 à 20 km/h, est l'ensemble des vitesses sûres : c'est la solution de $d(v) \le 8$.

## Exercice 6 — Plier une tôle en gouttière

**Difficulté : 4/5**

**Énoncé.** Une bande de tôle de 30 cm de large est pliée à angle droit sur ses deux bords, de $x$ cm chacun, pour former une gouttière à section rectangulaire. Plus la section est grande, plus la gouttière évacue d'eau.

![1. La bande à plat de 30 cm, avec deux plis à x cm de chaque bord ; il reste 30 − 2x cm pour le fond. 2. La gouttière pliée vue en coupe : un rectangle de hauteur x et de largeur 30 − 2x. 3. La courbe de l'aire S(x), une parabole tournée vers le bas, maximale en x = 7,5 cm (112,5 cm²), et au-dessus de 100 cm² pour x entre 5 et 10 cm](img/second-degre-gouttiere.svg)

1. Exprimer la largeur du fond, puis l'aire $S(x)$ de la section. Pour quelles valeurs de $x$ le pliage a-t-il un sens ?
2. Quelle hauteur de pli donne la section la plus grande ? Quelle est cette section ?
3. Le bureau d'études impose au moins 100 cm² de section. Entre quelles hauteurs de pli doit-on rester ?

**Solution**

1. **Aire.** Chaque bord replié consomme $x$ cm de la largeur, et il y en a deux : il reste $30 - 2x$ cm pour le fond (dessin 1). La section est un rectangle de hauteur $x$ et de largeur $30 - 2x$ (dessin 2), donc

   $$S(x) = x\,(30 - 2x) = -2x^2 + 30x \ (\text{cm}^2)$$

   Pour que la gouttière existe, il faut des bords de hauteur positive, $x > 0$, et un fond de largeur positive, $30 - 2x > 0$, soit $x < 15$. Le pliage a un sens pour $0 < x < 15$.

   On voit déjà le compromis : des bords trop bas donnent une gouttière plate, des bords trop hauts ne laissent plus de fond. Entre les deux, il y a un meilleur pli.

2. **Maximum.** $S$ est un second degré avec $a = -2 < 0$ : la parabole est retournée, elle a un **maximum** au sommet (dessin 3).

   $$\alpha = -\frac{30}{2 \times (-2)} = 7{,}5 \text{ cm}$$

   $$S(7{,}5) = 7{,}5 \times (30 - 15) = 7{,}5 \times 15 = 112{,}5 \text{ cm}^2$$

   Plis de 7,5 cm et fond de 15 cm : la section idéale est deux fois plus large que haute. On peut le retrouver par symétrie : $S$ s'annule en $x = 0$ et $x = 15$, et le sommet est au milieu, en 7,5.

3. **Contrainte.** On veut $S(x) \ge 100$. On passe tout du même côté, puis on divise par $-2$ pour avoir des nombres plus simples. Diviser par un nombre négatif **inverse** le sens de l'inégalité :

   $$-2x^2 + 30x \ge 100 \iff -2x^2 + 30x - 100 \ge 0 \iff x^2 - 15x + 50 \le 0$$

   Le discriminant :

   $$\Delta = 15^2 - 4 \times 50 = 225 - 200 = 25$$

   $$x_1 = \frac{15 - 5}{2} = 5 \qquad x_2 = \frac{15 + 5}{2} = 10$$

   La parabole $x^2 - 15x + 50$ est en U, donc négative entre ses racines : **$5 \le x \le 10$ cm**. C'est la zone verte du dessin 3.

   C'est une **tolérance de fabrication** : la plieuse peut s'écarter de ±2,5 cm de l'idéal sans sortir du cahier des charges.

   En s'écartant de 2,5 cm du meilleur pli, on ne perd que $112{,}5 - 100 = 12{,}5$ cm² sur 112,5, soit 11 % : la parabole est plate près de son sommet.

**Sur le graphe.**

- **Courbe.** Dessin 3 : $S(x) = -2x^2 + 30x$ pour $0 \le x \le 15$ ; elle monte jusqu'au sommet $(7{,}5 \,; 112{,}5)$ et redescend à 0 en $x = 15$, quand il n'y a plus de fond.
- **Ligne violette.** À 100 cm², elle coupe la courbe en $x = 5$ et $x = 10$ : $S(5) = 5 \times 20 = 100$ et $S(10) = 10 \times 10 = 100$.
- **Zone verte.** Entre les deux, la courbe est au-dessus de la ligne : ce sont les plis acceptables.
- **Interprétation.** Près du sommet, la courbe est presque horizontale : s'écarter un peu de 7,5 cm change à peine l'aire.

::: demonstration

**Données.** Bande de 30 cm, deux plis de hauteur $x$ cm, section rectangulaire.

**On cherche.** $S(x)$ et son domaine, le pli qui donne la plus grande section, les plis qui donnent au moins 100 cm².

**Raisonnement.** Démonstration directe : la forme canonique donne le maximum, la forme factorisée de $S(x) - 100$ donne l'intervalle.

**Étape 1.** Le fond mesure $30 - 2x$ et la hauteur $x$, donc :

$$S(x) = x(30 - 2x) = -2x^2 + 30x$$

avec $x > 0$ et $30 - 2x > 0$, soit $0 < x < 15$.

**Étape 2.** On développe la forme $-2(x - 7{,}5)^2 + 112{,}5$ :

$$-2(x^2 - 15x + 56{,}25) + 112{,}5 = -2x^2 + 30x = S(x)$$

Comme $-2(x - 7{,}5)^2 \le 0$, on a $S(x) \le 112{,}5$ pour tout $x$, avec égalité pour $x = 7{,}5$.

**Étape 3.** On développe $-2(x - 5)(x - 10)$ :

$$-2(x^2 - 15x + 50) = -2x^2 + 30x - 100 = S(x) - 100$$

**Étape 4.** $S(x) \ge 100$ équivaut à $-2(x - 5)(x - 10) \ge 0$, c'est-à-dire $(x - 5)(x - 10) \le 0$ : les deux facteurs doivent être de signes contraires, donc $5 \le x \le 10$.

**Conclusion.** $S(x) = -2x^2 + 30x$ pour $0 < x < 15$ ; la section maximale est 112,5 cm², obtenue pour des plis de 7,5 cm ; la section atteint au moins 100 cm² pour des plis compris entre 5 et 10 cm.

:::

```python run
S = lambda x: x * (30 - 2 * x)
xs = [k / 100 for k in range(1, 1500)]
meilleur = max(xs, key=S)
print("pli optimal", meilleur, "cm, section", S(meilleur), "cm²")
ok = [x for x in xs if S(x) >= 100]
print("S(x) ≥ 100 pour x de", min(ok), "à", max(ok), "cm")
print("S(5) =", S(5), " S(10) =", S(10))
```

## Exercice 7 — Le plus grand rectangle dans une chute de tôle (exercice pivot : optimisation de la matière)

**Difficulté : 5/5**

Il reste une chute de tôle en forme de triangle $AOB$ rectangle en $O$, avec $OA = 60$ cm et $OB = 40$ cm. On veut y découper un rectangle $OPMQ$ : $P$ sur $[OA]$ avec $OP = x$ cm, $M$ sur le bord coupé $[AB]$, et $(PM)$ parallèle à $(OB)$. On note $h = PM$ la hauteur du rectangle.

![Une chute de tôle en triangle rectangle en O, OA = 60 cm horizontal, OB = 40 cm vertical ; le rectangle OPMQ de largeur OP = x et de hauteur h, avec le sommet M sur l'hypoténuse AB et (PM) parallèle à (OB)](img/second-degre-chute.svg)

1. Montrer que $h = 40 - \dfrac{2}{3}\,x$, puis que l'aire du rectangle vaut $A(x) = -\dfrac{2}{3}\,x^2 + 40\,x$. Pour quelles valeurs de $x$ le rectangle existe-t-il ?
2. Quelles dimensions donnent le plus grand rectangle ? Quelle part de la chute utilise-t-il ?
3. Le rectangle doit servir de semelle d'au moins 450 cm². Entre quelles valeurs de $x$ faut-il rester ?

**Rappel.** Si deux droites $(OB)$ et $(PM)$ sont parallèles, avec $P$ sur $[AO]$ et $M$ sur $[AB]$, alors les longueurs des triangles $APM$ et $AOB$ sont proportionnelles : $\dfrac{AP}{AO} = \dfrac{AM}{AB} = \dfrac{PM}{OB}$ (théorème de Thalès, voir le cours [Thalès et mise à l'échelle](../fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md)).

**Solution**

1. **Thalès donne la hauteur.** $AP = 60 - x$, et $(PM)$ est parallèle à $(OB)$ :

   $$\frac{PM}{OB} = \frac{AP}{AO} \qquad \text{donc} \qquad \frac{h}{40} = \frac{60 - x}{60}$$

   $$h = \frac{40\,(60 - x)}{60} = 40 - \frac{2}{3}\,x$$

   L'aire est largeur fois hauteur :

   $$A(x) = x\left(40 - \frac{2}{3}\,x\right) = -\frac{2}{3}\,x^2 + 40\,x$$

   Le rectangle existe si $x > 0$ et $h > 0$, soit $0 < x < 60$.

2. **Maximum.** $a = -\dfrac{2}{3} < 0$ : la parabole est tournée vers le bas, son sommet est un maximum.

   $$\alpha = -\frac{40}{2 \times \left(-\frac{2}{3}\right)} = 30$$

   $$A(30) = 30 \times (40 - 20) = 600 \text{ cm}^2$$

   Le meilleur rectangle mesure **30 cm sur 20 cm**. La chute a une aire de

   $$\frac{60 \times 40}{2} = 1\,200 \text{ cm}^2$$

   et le rectangle en utilise exactement **la moitié**.

3. **Contrainte.** On résout $A(x) \ge 450$. On passe tout à gauche, puis on multiplie par $-\dfrac{3}{2}$, négatif, ce qui **inverse** l'inégalité :

   $$-\frac{2}{3}\,x^2 + 40\,x - 450 \ge 0 \iff x^2 - 60\,x + 675 \le 0$$

   $$\Delta = 60^2 - 4 \times 675 = 3\,600 - 2\,700 = 900$$

   $$x_1 = \frac{60 - 30}{2} = 15 \qquad x_2 = \frac{60 + 30}{2} = 45$$

   La parabole $x^2 - 60x + 675$ est en U, négative entre ses racines : il faut **$15 \le x \le 45$ cm**.

::: demonstration

**Données.** Triangle $AOB$ rectangle en $O$, $OA = 60$, $OB = 40$ ; $P$ sur $[OA]$ avec $OP = x$, $M$ sur $[AB]$, $(PM)$ parallèle à $(OB)$, $h = PM$.

**On cherche.** $h$ et $A(x)$, le maximum de $A$, puis les $x$ tels que $A(x) \ge 450$.

**Raisonnement.** Démonstration directe : le théorème de Thalès donne $h$ ; la forme canonique donne le maximum ; la forme factorisée de $A(x) - 450$ donne l'intervalle.

**Étape 1.** Les points $A$, $P$, $O$ d'une part et $A$, $M$, $B$ d'autre part sont alignés dans le même ordre, et $(PM)$ est parallèle à $(OB)$. D'après le théorème de Thalès :

$$\frac{PM}{OB} = \frac{AP}{AO} \qquad \text{soit} \qquad \frac{h}{40} = \frac{60 - x}{60}$$

donc $h = 40 - \dfrac{2}{3}\,x$ et $A(x) = x\,h = -\dfrac{2}{3}\,x^2 + 40\,x$, pour $0 < x < 60$.

**Étape 2.** On développe la forme $-\dfrac{2}{3}(x - 30)^2 + 600$ :

$$-\frac{2}{3}\left(x^2 - 60\,x + 900\right) + 600 = -\frac{2}{3}\,x^2 + 40\,x - 600 + 600 = A(x)$$

Comme $-\dfrac{2}{3}(x - 30)^2 \le 0$, $A(x) \le 600$, avec égalité pour $x = 30$ ; alors $h = 40 - 20 = 20$.

**Étape 3.** On développe $-\dfrac{2}{3}(x - 15)(x - 45)$ :

$$-\frac{2}{3}\left(x^2 - 60\,x + 675\right) = -\frac{2}{3}\,x^2 + 40\,x - 450 = A(x) - 450$$

**Étape 4.** $A(x) \ge 450$ équivaut à $-\dfrac{2}{3}(x - 15)(x - 45) \ge 0$, c'est-à-dire $(x - 15)(x - 45) \le 0$ : les deux facteurs sont de signes contraires, donc $15 \le x \le 45$.

**Conclusion.** $h = 40 - \dfrac{2}{3}\,x$ et $A(x) = -\dfrac{2}{3}\,x^2 + 40\,x$ pour $0 < x < 60$ ; le plus grand rectangle mesure 30 cm sur 20 cm, soit 600 cm², la moitié de la chute ; l'aire atteint au moins 450 cm² pour $15 \le x \le 45$.

:::

```python run
def hauteur(x):
    return 40 - 2 * x / 3


def aire(x):
    return x * hauteur(x)


xs = [k / 10 for k in range(1, 600)]
meilleur = max(xs, key=aire)
print(f"meilleur x = {meilleur:.1f} cm, h = {hauteur(meilleur):.1f} cm, aire = {aire(meilleur):.1f} cm²")
print(f"part de la chute : {aire(meilleur) / (60 * 40 / 2):.2f}")
admis = [x for x in xs if aire(x) >= 450 - 1e-9]
print(f"aire ≥ 450 cm² pour x de {min(admis):.1f} à {max(admis):.1f} cm")
```

![La parabole A(x) = −(2/3) x² + 40 x pour x de 0 à 60 cm, sommet (30 ; 600), ligne des 450 cm² coupée en x = 15 et x = 45, zone verte entre les deux](img/second-degre-chute-graphe.svg)

**Sur le graphe.**

- **Courbe.** Une parabole tournée vers le bas, nulle en $x = 0$ (pas de largeur) et en $x = 60$ (pas de hauteur).
- **Sommet.** (30 ; 600) : le meilleur rectangle, au milieu des deux zéros.
- **Ligne violette.** Les 450 cm² coupent la parabole en $x = 15$ et $x = 45$, symétriques par rapport à 30.
- **Interprétation.** La zone verte, de 15 à 45 cm, donne toutes les largeurs acceptables : une large tolérance, car la parabole est plate près de son sommet.

**Optimiser une découpe, c'est enchaîner deux outils : Thalès pour relier les cotes, le second degré pour trouver le meilleur pli ou la meilleure largeur.**


# Ce qu'il faut retenir

- Quatre formes à reconnaître :
  - $\boldsymbol{x^2}$ : courbe en U
  - $\boldsymbol{1/x}$ : hyperbole, descend toujours
  - $\boldsymbol{\sqrt{x}}$ : monte de moins en moins
  - $\boldsymbol{x^3}$ : monte vite
- Second degré $\boldsymbol{f(x) = ax^2 + bx + c}$ :
  - sommet en $\boldsymbol{\alpha = -\dfrac{b}{2a}}$
  - racines par $\boldsymbol{\Delta = b^2 - 4ac}$
  - le signe de $\boldsymbol{a}$ donne le sens du U
- Une parabole est plate près de son sommet : un optimum tolère de petits écarts.
- Image mentale : la gouttière qu'on plie, trop basse ou trop haute, et le bon pli au milieu.
- En GMP : énergies et sections (carré), vitesses de rotation (inverse), pliage et optimisation (second degré).

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Comparer deux nombres | sens de variation de la fonction de référence | Exercices 1 et 2 |
| Retrouver un côté depuis une aire | $c = \sqrt{A}$ | Exercice 3 |
| Trouver le meilleur point | sommet $\alpha = -\frac{b}{2a}$, $\beta = f(\alpha)$ | Les formules |
| Résoudre $ax^2 + bx + c = 0$ | $\Delta = b^2 - 4ac$, $x = \frac{-b \pm \sqrt{\Delta}}{2a}$ | Exemple travaillé |
| Factoriser | $a(x - x_1)(x - x_2)$ | Exercice 4 |
| Résoudre une inéquation | signe de $a$ + position des racines | Exercices 5, 6 et 7 |

# Ressources et liens

- [Vidéo — Yvan Monka (« maths-et-tiques ») : Étudier le sens de variation d'une fonction](https://youtu.be/TWbjEeiZXnw)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Déterminer la forme canonique d'un polynôme de degré 2](https://youtu.be/OQHf-hX9JhM)
- [Vidéo — Yvan Monka (« maths-et-tiques ») : Représenter graphiquement un polynôme de degré 2](https://youtu.be/KK76UohzUW4)
- [Yvan Monka — Fonctions de référence (2nde)](https://www.youtube.com/results?search_query=yvan+monka+fonctions+de+r%C3%A9f%C3%A9rence+seconde)
- [Yvan Monka — Second degré, discriminant (1ère)](https://www.youtube.com/results?search_query=yvan+monka+second+degr%C3%A9+discriminant)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
