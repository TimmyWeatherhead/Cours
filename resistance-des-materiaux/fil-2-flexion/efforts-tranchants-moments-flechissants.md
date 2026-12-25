---
id: Timmy-RDM-FLX-ETRA-001
titre: Efforts tranchants et moments fléchissants : les diagrammes d'une poutre
niveau: avance
classe: BAC+1
tags: [but-gmp, R2.02, flexion, effort tranchant, moment fléchissant, diagramme, charge répartie]
metiers: [Conception mécanique et calcul]
ordre: 1
resume: Une poutre chargée en travers de son axe fléchit. Pour savoir où elle risque de céder, on écrit l'effort tranchant et le moment fléchissant tronçon par tronçon, puis on trace leurs diagrammes. La charge donne la pente de l'effort tranchant, et l'effort tranchant celle du moment : ces deux liens servent à tracer vite, à se contrôler et à trouver la section la plus sollicitée.
---

> **Fil rouge 2 (flexion)** · **Vient de** : [torseur de cohésion](../fil-1-bases/torseur-cohesion.md), [statique du solide](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md) · outil mathématique : [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) · **Sert à** : [contraintes normales en flexion](contraintes-flexion.md), [déformée et flèche](deformee-fleche.md), [cisaillement en flexion](cisaillement-flexion.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.02 « Dimensionnement des structures », point « Calculer les efforts intérieurs » ; repère : fiche F112 « RDM » du PPN du DUT GMP 2010

**À la fin de ce cours, vous saurez :**

- remplacer une charge répartie par sa résultante (exercices 1, 2 et 4) ;
- écrire l'effort tranchant et le moment fléchissant tronçon par tronçon (exercices 1, 2, 5 et 6) ;
- tracer les diagrammes et les contrôler avec les relations entre charge, effort tranchant et moment (exercices 1, 4 et 6) ;
- trouver la section la plus sollicitée (exercices 2, 4 et 6) ;
- placer une charge mobile dans la position la plus défavorable (exercices 3 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

Un pont roulant porte un palan au milieu de sa poutre. Où la poutre risque-t-elle de plier : au milieu, sous le palan, ou près des appuis ? Et si le palan se déplace ? Ce cours donne la méthode pour répondre.

## Une poutre chargée en travers de son axe

La poutre du pont roulant de l'atelier porte le palan ; la poutre de la mezzanine porte des rayonnages ; le bras de la potence porte la charge à son bout. Toutes ces charges sont **perpendiculaires** à la ligne moyenne : la poutre se courbe.

Dans le [torseur de cohésion](../fil-1-bases/torseur-cohesion.md) d'une telle poutre, il reste l'**effort tranchant** $T_y$ et le **moment fléchissant** $M_{fz}$. La poutre est en **flexion simple**. Là où $T_y = 0$ et seul $M_{fz}$ reste, elle est en **flexion pure**.

Une poutre tenue par un seul bout, comme le bras de la potence, s'appelle une **console**. Le bout tenu est un **encastrement** : il empêche de bouger et de tourner.

::: facile
Les charges appuient en travers de la poutre.
La poutre se courbe : elle **fléchit**.
Il reste 2 nombres : $T_y$ et $M_{fz}$.
Avec les 2 : **flexion simple**.
Avec $M_{fz}$ seul : **flexion pure**.
:::

## Des diagrammes pour voir toute la poutre

$T_y$ et $M_{fz}$ changent d'une section à l'autre : ce sont des fonctions de l'abscisse $x$. Leurs graphes, tracés sous la poutre, s'appellent les **diagrammes** de l'effort tranchant et du moment fléchissant.

D'un coup d'œil, ils montrent la **section la plus sollicitée** : celle où $|M_{fz}|$ est le plus grand. Si la poutre a la même section partout, c'est là que la flexion la charge le plus. On choisit donc son **profilé**, c'est-à-dire la forme et la taille de sa section, pour cet endroit.

::: facile
On coupe la poutre partout, en pensée.
À chaque abscisse x, on calcule $T_y$ et $M_{fz}$.
On trace les 2 courbes sous la poutre.
Le plus grand moment montre la section à vérifier.
:::

## La charge, l'effort tranchant et le moment sont liés

Les deux diagrammes ne sont pas indépendants. La pente du diagramme de $T_y$ est donnée par la charge répartie ; la pente du diagramme de $M_{fz}$ est donnée par $T_y$.

Avec ces deux liens, on trace vite et on se vérifie :

- sous une force ponctuelle, $T_y$ saute ;
- là où $T_y$ change de signe, $M_{fz}$ passe par un maximum ou un minimum ;
- sous une charge uniforme, $M_{fz}$ est un arc de parabole.

```mermaid
flowchart TB
    C["Charges et appuis"] --> R["Réactions<br/>par le PFS"]
    R --> T["Tronçons entre<br/>deux charges"]
    T --> E["Ty(x) et Mfz(x)<br/>sur chaque tronçon"]
    E --> D["Diagrammes<br/>sous la poutre"]
    D --> S["Section la plus<br/>sollicitée"]
    S --> P["Choix du profilé<br/>(cours suivant)"]
```

> **À retenir** : on découpe la poutre en tronçons entre deux charges ou appuis, puis on écrit $T_y(x)$ et $M_{fz}(x)$ sur chacun. On cherche ensuite le plus grand $|M_{fz}|$ : là où $T_y$ change de signe, à un encastrement, ou à côté d'un couple ponctuel.

::: facile
La charge donne la pente de $T_y$.
$T_y$ donne la pente de $M_{fz}$.
Une force ponctuelle fait sauter $T_y$.
Entre 2 appuis, le plus grand $M_{fz}$ est là où $T_y$ change de signe.
Sur une console, il est au mur.
:::

# Les formules

## Flexion simple et flexion pure

Toutes les charges sont dans le plan $(\vec{x}, \vec{y})$ et perpendiculaires à $\vec{x}$. Les déplacements restent petits : on écrit l'équilibre sur la poutre droite. Le torseur de cohésion en $G$ n'a plus que deux composantes :

$$\{\mathcal{T}_{\text{coh}}\}_G = \left\{\begin{array}{cc} 0 & 0 \\ T_y & 0 \\ 0 & M_{fz} \end{array}\right\}_{(G,\vec{x},\vec{y},\vec{z})}$$

**Ce que cela représente.**

- **Données.** Poutre de 3 m sur deux appuis, deux charges de 5 kN à 1 m et à 2 m (dessin ci-dessous).
- **Méthode.** Par symétrie et par le PFS, chaque appui porte la moitié : $Y_A = Y_B = 5$ kN. Entre les charges, par la gauche, $T_y = -(5 - 5) = 0$.
- **Résultat.** Près des appuis, $T_y = -5$ kN à gauche et $+5$ kN à droite, et $M_{fz}$ varie : flexion simple. Au centre, $T_y = 0$ et $M_{fz} = 5$ kN·m constant : flexion pure.
- **Interprétation.** La flexion pure est rare et locale ; presque toutes les poutres de l'atelier sont en flexion simple.

![Flexion simple et flexion pure : poutre de 3 m sur deux appuis, deux charges de 5 kN à 1 m et à 2 m ; Ty = −5 kN, puis 0 entre les charges, puis +5 kN ; Mfz monte à 5 kN·m, reste constant entre les charges (flexion pure), puis redescend à 0](img/dia-flexion-pure.svg)

::: demonstration Pourquoi il ne reste que deux composantes

**Données.** Toutes les forces extérieures, réactions comprises, s'écrivent $F_i\,\vec{y}$ et passent par des points de la ligne moyenne, à l'abscisse $x_i$. On coupe en $G$, à l'abscisse $x$.

**On cherche.** Les composantes non nulles du torseur de cohésion en $G$.

**Raisonnement.** Démonstration directe : par la droite, le torseur de cohésion est la somme des actions extérieures sur la partie II ; on la projette sur les trois axes.

:::: calcul Projeter les actions extérieures sur II
- [3] La résultante est une somme de vecteurs tous portés par $\vec{y}$ :

  $$\vec{R} = \left(\sum_{\text{II}} F_i\right) \vec{y}$$

- [4] Elle n'a pas de composante selon $\vec{x}$ ni selon $\vec{z}$ : $N = 0$ et $T_z = 0$.
- [3] Chaque force a pour moment en $G$, avec $\vec{x} \wedge \vec{y} = \vec{z}$ :

  $$(x_i - x)\,\vec{x} \wedge F_i\,\vec{y} = (x_i - x)\,F_i\,\vec{z}$$

- [4] Tous ces moments sont portés par $\vec{z}$ : $M_t = 0$ et $M_{fy} = 0$. Un couple ponctuel d'axe $\vec{z}$ ne change pas cette conclusion.
- [1] Résultat :

  $$T_y = \sum_{\text{II}} F_i \qquad M_{fz} = \sum_{\text{II}} (x_i - x)\,F_i$$

::::

**Conclusion.** Il reste $T_y$, en newtons, et $M_{fz}$, en newtons-mètres : c'est la flexion simple. Si $T_y$ est nul, il ne reste que $M_{fz}$ : c'est la flexion pure.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « La flexion simple », p. 32](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf), pour la définition ; la preuve est rédigée pour ce cours.

:::

**La convention de signe** est celle du fil 1 : composantes positives selon les axes, pour l'action de la partie droite II sur la partie gauche I. Une poutre sur deux appuis chargée vers le bas a donc $M_{fz} > 0$, et $T_y < 0$ près de l'appui de gauche.

## La charge répartie et sa résultante

Le poids propre d'un profilé, le plancher d'une mezzanine, la neige sur un toit : ces charges s'étalent sur une longueur. On les décrit par une **charge répartie**, en N/m (newtons par mètre de poutre). Une charge répartie **uniforme**, d'intensité $q$, a la même valeur partout. Sur une longueur $\ell$, sa résultante vaut :

$$R = q\,\ell$$

**Ce que cela représente.**

- **Données.** Poids propre d'un IPE 220, une poutrelle en I de 220 mm de haut, de masse 26,2 kg/m. Le cours sur la [déformée et la flèche](deformee-fleche.md) la retiendra pour le pont roulant. On a $q = 26{,}2 \times 9{,}81 \approx 257$ N/m, sur $\ell = 6$ m.
- **Méthode.** On multiplie l'intensité par la longueur chargée : $R = 257 \times 6$.
- **Résultat.** $R \approx 1\,542$ N, appliquée **au milieu** de la longueur chargée, à $\ell/2$ de chaque bout.
- **Interprétation.** Pour un calcul de PFS, on remplace la charge par sa résultante. Pour un torseur de cohésion, on ne garde que la partie de la charge située du côté isolé.

::: demonstration La résultante d'une charge uniforme et sa place

**Données.** Une charge uniforme d'intensité $q$, vers le bas, couvre la longueur $\ell$, de $s = 0$ à $s = \ell$.

**On cherche.** L'intensité $R$ de sa résultante et l'abscisse $s_R$ où l'appliquer.

**Raisonnement.** Démonstration directe : on additionne les petites charges $q\,ds$, puis on impose le même moment au point $s = 0$.

:::: calcul Additionner les petites charges
- [3] Un petit morceau de longueur $ds$ porte $q\,ds$. On additionne de 0 à $\ell$ :

  $$R = \int_0^{\ell} q\,ds = q\,\ell$$

- [3] Le morceau placé en $s$ a pour bras de levier $s$. En intensité, le moment total en $s = 0$ vaut :

  $$\int_0^{\ell} q\,s\,ds = \frac{q\,\ell^2}{2}$$

- [4] La résultante doit donner le même moment : $R\,s_R = q\,\ell^2 / 2$. On divise par $R = q\,\ell$, qui n'est pas nul.
- [1] Résultat :

  $$R = q\,\ell \qquad s_R = \frac{\ell}{2}$$

::::

**Conclusion.** La résultante vaut $q\,\ell$, en newtons, et s'applique au milieu de la longueur chargée, à $\ell / 2$ mètres de chaque bout.

**Source.** [Christian La Borderie, *Efforts de cohésion*, ISA BTP, université de Pau, « Équations générales », p. 5-6](https://clb.perso.univ-pau.fr/rdm/isa1/cours/cohesion.pdf) : la charge d'un tronçon y est remplacée par sa résultante, au milieu ; l'intégrale est rédigée pour ce cours.

:::

Dans les calculs, la charge répartie est **algébrique** : $p(x)$, en N/m, comptée positive selon $+\vec{y}$. Une charge vers le bas d'intensité $q$ donne donc $p = -q$.

![Deux sortes de charges sur une poutre sur deux appuis : une charge ponctuelle F en un point ; une charge répartie uniforme q en N/m sur une longueur ℓ, dont la résultante R = q ℓ s'applique au milieu, à ℓ/2 de chaque bout](img/dia-charges.svg)

## La méthode par tronçons

Un **tronçon** est un intervalle de $x$ entre deux points où la charge change : un appui, une force ponctuelle, le début ou la fin d'une charge répartie. Sur un tronçon, $T_y(x)$ et $M_{fz}(x)$ ont une seule expression. Par la gauche, on prend l'opposé des actions extérieures sur la partie I :

$$T_y(x) = -\sum F_{y,\,\text{ext} \to \text{I}} \qquad M_{fz}(x) = -\sum M_{Gz,\,\text{ext} \to \text{I}}$$

**Ce que cela représente.**

- **Données.** Poutre $AB$ portant des charges et des appuis aux abscisses $0 = x_0 < x_1 < \dots < x_n = L$.
- **Méthode.** Le PFS donne d'abord les réactions. Puis on coupe en $G$, avec $x_i < x < x_{i+1}$, et on réduit en $G$ les actions d'un seul côté.
- **Résultat.** $n$ tronçons donnent $n$ expressions ; elles se raccordent : $M_{fz}(x_i^-) = M_{fz}(x_i^+)$ à chaque frontière, sauf sous un couple ponctuel.
- **Interprétation.** On calcule par la droite, $T_y = \sum F_{y,\,\text{ext} \to \text{II}}$, quand la partie II porte moins d'actions : même résultat, moins de calcul.

::: demonstration Un tronçon, une expression

**Données.** Une poutre en équilibre porte des forces $F_i\,\vec{y}$ aux abscisses $x_i$, comptées positives vers le haut. On coupe en $G$, à l'abscisse $x$, entre deux points voisins $x_k$ et $x_{k+1}$.

**On cherche.** $T_y(x)$ et $M_{fz}(x)$, calculés par la gauche.

**Raisonnement.** Démonstration directe : la partie I est en équilibre sous les actions extérieures et le torseur de cohésion ; on lui applique le PFS en $G$.

:::: calcul Équilibre de la partie gauche
- [3] Résultante selon $\vec{y}$ des actions sur I :

  $$\sum_{i \le k} F_i + T_y(x) = 0$$

- [3] Moment en $G$ selon $\vec{z}$. La force $F_i$ est à la distance $x - x_i$, à gauche de $G$ : son moment vaut $-(x - x_i)\,F_i$.

  $$-\sum_{i \le k} (x - x_i)\,F_i + M_{fz}(x) = 0$$

- [4] On isole $T_y(x)$ et $M_{fz}(x)$. Tant que $x$ reste entre $x_k$ et $x_{k+1}$, les sommes gardent les mêmes termes.
- [1] Résultat, une seule expression par tronçon :

  $$T_y(x) = -\sum_{i \le k} F_i \qquad M_{fz}(x) = \sum_{i \le k} (x - x_i)\,F_i$$

::::

**Conclusion.** On retrouve l'opposé des actions extérieures sur I. En $x = x_{k+1}$, une nouvelle force entre dans la somme, avec un bras de levier nul : $T_y$, en newtons, saute ; $M_{fz}$, en newtons-mètres, est continu.

**Source.** [Christian La Borderie, *Efforts de cohésion*, ISA BTP, université de Pau, « Calcul du torseur des efforts de cohésion » et « Traitement des charges concentrées », p. 2, 6 et 7](https://clb.perso.univ-pau.fr/rdm/isa1/cours/cohesion.pdf)

:::

## Les relations entre charge, effort tranchant et moment

Sur un tronçon sans force ni couple ponctuel, les trois fonctions $p$, $T_y$ et $M_{fz}$ sont liées par deux relations :

$$\frac{dT_y}{dx} = -p(x) \qquad \frac{dM_{fz}}{dx} = -T_y(x)$$

**Ce que cela représente.**

- **Données.** Un petit tronçon de longueur $dx$, isolé entre les abscisses $x$ et $x + dx$ (dessin ci-dessous), qui porte la charge répartie $p\,dx$.
- **Méthode.** Le PFS appliqué au petit tronçon, en résultante selon $\vec{y}$, puis en moment en $G'$ (abscisse $x + dx$) : $dT_y + p\,dx = 0$ et $dM_{fz} + T_y\,dx = 0$.
- **Résultat.** On divise par $dx$ : $dT_y / dx = -p$ et $dM_{fz} / dx = -T_y$.
- **Interprétation.** La pente du diagramme de $M_{fz}$ se lit sur le diagramme de $T_y$ : elle est nulle là où $T_y = 0$.

![Petit tronçon de poutre entre x et x + dx : actions dessinées dans leur sens positif avec des valeurs signées ; face droite Ty(x + dx) vers le haut et Mfz(x + dx) dans le sens trigonométrique ; face gauche Ty(x) vers le bas et Mfz(x) dans le sens horaire ; charge p dx positive vers le haut](img/dia-troncon-dx.svg)

Sur le dessin, chaque action est dessinée dans son **sens positif** : les valeurs sont signées.

::: demonstration Les deux relations sur un petit tronçon

**Données.** Un tronçon de longueur $dx$, sans force ni couple ponctuel, porte la charge répartie $p(x)$, positive vers le haut.

**On cherche.** Les dérivées $dT_y / dx$ et $dM_{fz} / dx$.

**Raisonnement.** Démonstration directe : le tronçon est en équilibre ; on lui applique le PFS, puis on fait tendre $dx$ vers 0.

:::: calcul Relations différentielles sur un petit tronçon
- [3] Face droite, en $G'$ (abscisse $x + dx$) : la partie de droite agit sur le tronçon par le torseur de cohésion en $x + dx$, soit $T_y(x + dx)\,\vec{y}$ et $M_{fz}(x + dx)\,\vec{z}$.
- [3] Face gauche, en $G$ (abscisse $x$) : la partie de gauche agit par l'opposé du torseur de cohésion en $x$, soit $-T_y(x)\,\vec{y}$ et $-M_{fz}(x)\,\vec{z}$.
- [4] Sur une longueur $dx$, la charge répartie vaut à peu près $p(x)$ ; sa résultante est $p(x)\,dx\,\vec{y}$, appliquée au milieu du tronçon.
- [3] PFS, résultante selon $\vec{y}$ :

  $$T_y(x + dx) - T_y(x) + p(x)\,dx = 0$$

- [4] On retranche $p(x)\,dx$ aux deux membres, puis on divise par $dx$, qui n'est pas nul :

  $$\frac{T_y(x + dx) - T_y(x)}{dx} = -p(x)$$

- [4] Quand $dx$ tend vers 0, le taux de variation tend vers la dérivée :

  $$\frac{dT_y}{dx} = -p(x)$$

- [3] PFS, moment en $G'$ selon $\vec{z}$. La force $-T_y(x)\,\vec{y}$ est en $G$, avec $\vec{G'G} = -dx\,\vec{x}$ et $\vec{x} \wedge \vec{y} = \vec{z}$ :

  $$-dx\,\vec{x} \wedge \left(-T_y(x)\,\vec{y}\right) = T_y(x)\,dx\,\vec{z}$$

- [4] La charge $p\,dx$ est à $dx/2$ de $G'$ : son moment vaut $-p\,dx^2 / 2$, un terme en $dx^2$, négligeable devant les termes en $dx$.
- [3] La somme des moments en $G'$ est nulle :

  $$M_{fz}(x + dx) - M_{fz}(x) + T_y(x)\,dx = 0$$

- [4] On retranche $T_y(x)\,dx$, on divise par $dx$, puis on fait tendre $dx$ vers 0.
- [1] Résultat :

  $$\frac{dT_y}{dx} = -p(x) \qquad \frac{dM_{fz}}{dx} = -T_y(x)$$

::::

**Conclusion.** La pente de $T_y$ est l'opposé de la charge répartie, en N/m ; la pente de $M_{fz}$ est l'opposé de l'effort tranchant, en newtons.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Relation entre effort tranchant et moment fléchissant », p. 32](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf), avec la même convention ; [Christian La Borderie, *Efforts de cohésion*, ISA BTP, université de Pau, « Équations différentielles d'équilibre », p. 6-7](https://clb.perso.univ-pau.fr/rdm/isa1/cours/cohesion.pdf)

:::

## Le saut de l'effort tranchant sous une force ponctuelle

Une force ponctuelle d'intensité $F$, vers le bas, en $x = a$ n'est pas une charge répartie : elle s'applique sur une longueur nulle. Le diagramme de $T_y$ fait un **saut** en $a$ :

$$T_y(a^+) - T_y(a^-) = F$$

**Ce que cela représente.**

- **Données.** Le tronçon $[a - \varepsilon\,;\,a + \varepsilon]$, très court, qui contient la force $-F\,\vec{y}$.
- **Méthode.** PFS en résultante selon $\vec{y}$ : $T_y(a + \varepsilon) - T_y(a - \varepsilon) - F = 0$, puis $\varepsilon$ tend vers 0.
- **Résultat.** $T_y(a^+) - T_y(a^-) = F$ : le diagramme **monte** de $F$ en allant vers la droite. Une réaction d'appui vers le haut le fait descendre de sa valeur.
- **Interprétation.** Sous le palan du pont roulant, $T_y$ passe de $-5$ à $+5$ kN : le saut vaut bien $P = 10$ kN.

::: demonstration Le saut sous une force ponctuelle

**Données.** Une force $-F\,\vec{y}$ agit en $x = a$. On isole le tronçon de $a - \varepsilon$ à $a + \varepsilon$, avec $\varepsilon$ très petit.

**On cherche.** Le saut de $T_y$ et celui de $M_{fz}$ en $a$.

**Raisonnement.** Démonstration directe : on applique le PFS au tronçon, puis on fait tendre $\varepsilon$ vers 0. Une charge répartie sur ce tronçon disparaît à la limite, car sa longueur tend vers 0.

:::: calcul Équilibre du tronçon chargé
- [3] Résultante selon $\vec{y}$ :

  $$T_y(a + \varepsilon) - T_y(a - \varepsilon) - F = 0$$

- [4] On ajoute $F$ aux deux membres et on fait tendre $\varepsilon$ vers 0 : $T_y(a^+) - T_y(a^-) = F$.
- [3] Moment en $x = a$ selon $\vec{z}$ ; $F$ y passe, son moment est nul :

  $$M_{fz}(a + \varepsilon) - M_{fz}(a - \varepsilon) + \varepsilon\,\left(T_y(a + \varepsilon) + T_y(a - \varepsilon)\right) = 0$$

- [4] Le terme en $\varepsilon$ tend vers 0 : $M_{fz}$ ne saute pas.
- [1] Résultat :

  $$T_y(a^+) - T_y(a^-) = F \qquad M_{fz}(a^+) = M_{fz}(a^-)$$

::::

**Conclusion.** L'effort tranchant saute de $F$, en newtons ; le moment fléchissant est continu, mais sa pente change : la courbe fait une pointe.

**Source.** [Christian La Borderie, *Efforts de cohésion*, ISA BTP, université de Pau, « Traitement des charges concentrées », p. 6-7](https://clb.perso.univ-pau.fr/rdm/isa1/cours/cohesion.pdf)

:::

## Le moment maximal et l'arc de parabole

En combinant les deux relations, on lie directement le moment à la charge :

$$\frac{d^2M_{fz}}{dx^2} = p(x)$$

**Ce que cela représente.**

- **Données.** Un tronçon chargé par une charge uniforme vers le bas : $p = -q$, avec $q > 0$.
- **Méthode.** On intègre deux fois une constante (voir le [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md)) : $M_{fz}(x) = -q\,x^2 / 2 + C_1\,x + C_2$.
- **Résultat.** $M_{fz}$ est un **arc de parabole** tourné vers le bas ($M_{fz}'' = -q < 0$). Son sommet est en $x_0$ tel que $M_{fz}'(x_0) = -T_y(x_0) = 0$.
- **Interprétation.** Le moment passe par un **maximum là où $T_y$ change de signe**, de négatif à positif. Sans charge répartie, $p = 0$ : $T_y$ est constant et $M_{fz}$ est une droite.

::: demonstration Le sommet du moment et sa courbe

**Données.** Sur le tronçon étudié, $dT_y / dx = -p$ et $dM_{fz} / dx = -T_y$.

**On cherche.** La dérivée seconde de $M_{fz}$, la forme de la courbe quand $p = -q$ est constante, et la place de son maximum.

**Raisonnement.** Démonstration directe : on dérive la seconde relation, puis on étudie le signe de la dérivée de $M_{fz}$.

:::: calcul Dériver, puis étudier le signe
- [3] On dérive les deux membres de $dM_{fz} / dx = -T_y$ :

  $$\frac{d^2M_{fz}}{dx^2} = -\frac{dT_y}{dx}$$

- [4] On remplace $dT_y / dx$ par $-p$ : les deux signes moins se compensent.
- [3] Avec $p = -q$, on intègre deux fois une constante :

  $$M_{fz}(x) = -\frac{q\,x^2}{2} + C_1\,x + C_2$$

- [4] C'est un polynôme du second degré, de coefficient négatif : une parabole tournée vers le bas. Les appuis donnent $C_1$ et $C_2$.
- [4] Là où $T_y$ passe de négatif à positif, la pente $-T_y$ passe de positive à négative : $M_{fz}$ monte, puis descend.
- [1] Résultat :

  $$\frac{d^2M_{fz}}{dx^2} = p(x) \quad \text{et} \quad M_{fz} \text{ est maximal en } x_0 \text{ si } T_y(x_0) = 0$$

::::

**Conclusion.** Sous une charge uniforme vers le bas, $M_{fz}$, en newtons-mètres, est une parabole dont le sommet est là où $T_y$ s'annule.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Relation entre effort tranchant et moment fléchissant », p. 32](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) ; elle donne la forme parabolique, l'étude du signe est rédigée pour ce cours.

:::

**Où chercher le plus grand moment ?** Le raisonnement précédent trouve un sommet à l'intérieur d'un tronçon ou sous une charge. Il faut aussi regarder les bords : l'encastrement d'une console, un appui suivi d'un porte-à-faux, les deux côtés d'un couple ponctuel. On compare toutes les valeurs de $|M_{fz}|$.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $x$ | abscisse de la section coupée, depuis l'appui $A$ (m) | $x = 3$ m, sous le palan |
| $T_y(x)$ | effort tranchant (N ou kN) | pont roulant : $-6{,}5$ kN en $A$ |
| $M_{fz}(x)$ | moment fléchissant (N·m ou kN·m) | pont roulant : 17,25 kN·m au milieu |
| $q$ | intensité d'une charge répartie uniforme (N/m) | poids propre arrondi : 0,5 kN/m |
| $p(x)$ | charge répartie algébrique, positive selon $+\vec{y}$ (N/m) | $p = -q = -0{,}5$ kN/m |
| $R = q\,\ell$ | résultante d'une charge uniforme, au milieu de $\ell$ (N) | $0{,}5 \times 6 = 3$ kN |
| $Y_A$, $Y_B$ | réactions des appuis (N ou kN) | 6,5 kN chacune |
| $F$, $P$ | force ponctuelle (N ou kN) | palan : $P = 10$ kN |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    C["Torseur de cohésion<br/>(fil 1)"] --> D["Efforts tranchants et<br/>moments fléchissants"]
    S["Statique : PFS,<br/>réactions"] --> D
    I["Calcul intégral :<br/>primitives"] --> D
    D --> F["Contraintes normales<br/>en flexion"]
    D --> Y["Déformée et flèche"]
    D --> X["Cisaillement<br/>en flexion"]
```

Ce cours ouvre le fil 2. Il prolonge trois outils :

- le [torseur de cohésion](../fil-1-bases/torseur-cohesion.md), dont il garde la définition et la convention de signe ;
- la [statique du solide](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md), qui donne les réactions des appuis ;
- le [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md), qui passe de $p$ à $T_y$, puis de $T_y$ à $M_{fz}$.

Le moment maximal trouvé ici sert à choisir le profilé dans [contraintes normales en flexion](contraintes-flexion.md). La fonction $M_{fz}(x)$ entière sert à calculer la [déformée et la flèche](deformee-fleche.md). L'effort tranchant maximal, près des appuis, sert au [cisaillement en flexion](cisaillement-flexion.md).

# Exemple travaillé

**La poutre du pont roulant de l'atelier repose sur deux appuis : articulation en $A$ ($x = 0$), appui simple en $B$ ($x = L = 6$ m). Elle porte son poids propre, réparti, et le palan chargé, $P = 10$ kN, au milieu $C$. Tracer les diagrammes de $T_y$ et $M_{fz}$ et trouver la section la plus sollicitée.**

Le profilé n'est pas encore choisi : on prend une charge forfaitaire, arrondie, $q = 0{,}5$ kN/m. Elle couvre la poutre (un IPE 220, 26,2 kg/m d'après les catalogues, pèse environ 257 N/m), le rail du chariot, le chemin de câbles et la boulonnerie.

![Poutre du pont roulant modélisée : articulation en A (x = 0), appui simple en B (x = L = 6 m), poids propre réparti q = 0,5 kN/m sur toute la portée, charge du palan P = 10 kN au milieu C (x = 3 m)](img/dia-pont-roulant.svg)

**Étape 1, les réactions.** La charge répartie a pour résultante $q\,L$, au milieu. Le PFS, en moment en $A$ selon $\vec{z}$, donne :

$$L\,Y_B - q\,L \times \frac{L}{2} - P \times \frac{L}{2} = 0$$

On ajoute aux deux membres les moments des deux charges, puis on factorise par $L / 2$ :

$$L\,Y_B = (q\,L + P) \times \frac{L}{2}$$

On divise les deux membres par $L$, qui n'est pas nul, puis on fait l'application numérique :

$$Y_B = \frac{q\,L + P}{2} = \frac{0{,}5 \times 6 + 10}{2} = 6{,}5 \text{ kN}$$

La somme des forces selon $\vec{y}$ donne $Y_A = q\,L + P - Y_B$ :

$$Y_A = 3 + 10 - 6{,}5 = 6{,}5 \text{ kN}$$

**Étape 2, les tronçons.** Le palan coupe la poutre en deux tronçons : $[0\,;\,3[$ et $]3\,;\,6]$.

:::: calcul Effort tranchant et moment fléchissant sur les deux tronçons
- [3] Tronçon $0 \le x < 3$, par la gauche. La partie I porte $Y_A\,\vec{y}$ en $A$ et la charge $-q\,x\,\vec{y}$, résultante appliquée en $x/2$.
- [3] Effort tranchant : opposé de la somme des forces sur I :

  $$T_y(x) = -(Y_A - q\,x) = q\,x - Y_A$$

- [4] Moments en $G$ : $Y_A$ a un bras de levier $x$ et tourne dans le sens horaire vu depuis $G$, donc $-Y_A\,x$ ; la charge, de bras $x/2$, donne $+q\,x \times x / 2$. On prend l'opposé de la somme :

  $$M_{fz}(x) = Y_A\,x - \frac{q\,x^2}{2}$$

- [2] Application numérique sur le premier tronçon :

  $$T_y(x) = 0{,}5\,x - 6{,}5 \qquad M_{fz}(x) = 6{,}5\,x - 0{,}25\,x^2$$

- [3] Tronçon $3 < x \le 6$, par la droite. La partie II porte $Y_B\,\vec{y}$ en $B$ et la charge $-q\,(L - x)\,\vec{y}$, au milieu de $[x\,;\,L]$.
- [4] Par la droite, le torseur de cohésion est égal aux actions sur II. Les bras de levier sont $L - x$ et $(L - x) / 2$ :

  $$T_y(x) = Y_B - q\,(L - x) \qquad M_{fz}(x) = Y_B\,(L - x) - \frac{q\,(L - x)^2}{2}$$

- [4] Contrôle par les relations : sur $[0\,;\,3[$, la pente de $T_y$ est $0{,}5 = -p$ et celle de $M_{fz}$ est $6{,}5 - 0{,}5\,x = -T_y$.
- [1] Résultat : $T_y$ va de $-6{,}5$ à $-5$ kN sur le premier tronçon, de $+5$ à $+6{,}5$ kN sur le second ; $M_{fz}$ est un arc de parabole sur chacun.

::::

**Étape 3, la section la plus sollicitée.** $T_y$ passe de $-5$ à $+5$ kN en $x = 3$ m : il change de signe sous le palan, donc $M_{fz}$ y est maximal.

:::: calcul Moment fléchissant maximal
- [3] On remplace $x = L/2$ dans $M_{fz}(x) = Y_A\,x - q\,x^2 / 2$, avec $Y_A = (q\,L + P) / 2$.
- [4] Premier terme, on développe :

  $$\frac{q\,L + P}{2} \times \frac{L}{2} = \frac{q\,L^2}{4} + \frac{P\,L}{4}$$

- [4] Second terme : $(q / 2) \times L^2 / 4 = q\,L^2 / 8$. On le retranche : $q\,L^2 / 4 - q\,L^2 / 8 = q\,L^2 / 8$.
- [2] Formule du moment maximal :

  $$M_{\max} = \frac{q\,L^2}{8} + \frac{P\,L}{4}$$

- [3] Application numérique, terme par terme :

  $$\frac{0{,}5 \times 6^2}{8} + \frac{10 \times 6}{4} = 2{,}25 + 15$$

- [1] Résultat, au milieu de la poutre :

  $$M_{\max} = M_{fz}(3) = 17{,}25 \text{ kN·m}$$

::::

![Diagrammes exacts de la poutre du pont roulant, sous la poutre (réactions 6,5 kN) : Ty de −6,5 à −5 kN, saut de 10 kN sous le palan, puis de +5 à +6,5 kN ; Mfz en deux arcs de parabole, maximum 17,25 kN·m au milieu, là où Ty change de signe](img/dia-pont-roulant-diagrammes.svg)

**Sur le graphe.**

- **Poutre.** Les deux réactions vertes valent 6,5 kN : la poutre et ses charges sont symétriques.
- **Diagramme bleu.** $T_y$ monte en droite de pente 0,5 kN/m, la valeur de $q$ ; il saute de 10 kN sous le palan.
- **Diagramme orange.** Deux arcs de parabole se rejoignent en pointe au milieu, à 17,25 kN·m.
- **Interprétation.** La section la plus sollicitée est sous le palan ; le poids propre ne pèse que $2{,}25 / 17{,}25 \approx 13$ % du moment. Le palan est supposé fixe au milieu, sa position la plus défavorable (exercice 3).

# Pièges classiques

> **Piège classique** : garder toute la charge répartie après la coupure. **Copie fautive :** « pont roulant, en $x = 1$ m : I porte $0{,}5 \times 6 = 3$ kN, donc $T_y = 3 - 6{,}5 = -3{,}5$ kN ». **Diagnostic :** I ne mesure que 1 m. **Correction :** elle porte $q\,x = 0{,}5$ kN, appliqués en $x / 2$ : $T_y = 0{,}5 - 6{,}5 = -6$ kN.

> **Piège n°2** : chercher le moment maximal sous la plus grande force. **Copie fautive :** « exercice 6 : la force est en $x = 4$ m, donc $M_{\max} = 8{,}4$ kN·m ». **Diagnostic :** $T_y$ n'y change pas de signe. **Correction :** il s'annule en $x = 2{,}4$ m, sous la charge répartie ; le moment y vaut 11,52 kN·m.

> **Piège n°3** : se tromper de sens dans le saut de $T_y$. **Copie fautive :** « sous le palan, $T_y$ passe de $-5$ à $-15$ kN ». **Diagnostic :** ici, une force vers le bas fait **monter** $T_y$. **Correction :** il passe de $-5$ à $+5$ kN. La réaction en $B$ le ramène à 0.

> **Piège n°4** : chercher où $T_y$ s'annule sur une console. **Copie fautive :** « exercice 1 : $T_y = 0$ en $x = 0{,}6$ m, donc le moment y est maximal ». **Diagnostic :** au bout libre, le moment est nul. **Correction :** on compare aussi les bords ; le plus grand $|M_{fz}|$, 270 N·m, est à l'encastrement.

> **Piège n°5** : mélanger les newtons par mètre et les newtons. **Copie fautive :** « exercice 2 : $F + q = 4\,905 + 184{,}4 \approx 5\,089$ N à l'encastrement ». **Diagnostic :** $q$ est une charge par mètre, pas une force. **Correction :** on multiplie par la longueur chargée : $4\,905 + 184{,}4 \times 2 \approx 5\,274$ N.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La console d'une étagère murale

**Difficulté : 1/5**

**Énoncé.** Une console d'étagère, scellée dans le mur en $A$ ($x = 0$), dépasse de $L = 0{,}6$ m. Les cartons posés dessus donnent une charge répartie uniforme $q = 1\,500$ N/m vers le bas, sur toute sa longueur. On néglige son poids propre.

1. Écrire $T_y(x)$ et $M_{fz}(x)$, en calculant par la droite.
2. Calculer leurs valeurs à l'encastrement.
3. Vérifier la relation $\mathrm{d}M_{fz}/\mathrm{d}x = -T_y$.

**Solution**

1. **Par la droite.** La partie II, de longueur $L - x$, porte $q\,(L - x)$ en son milieu : $T_y(x) = -q\,(L - x)$ et $M_{fz}(x) = -q\,(L - x)^2 / 2$.
2. **Encastrement.** $T_y(0) = -900$ N et $M_{fz}(0) = -270$ N·m.
3. **Vérification.** En dérivant, $\mathrm{d}M_{fz}/\mathrm{d}x = q\,(L - x) = -T_y$.

::: demonstration

**Données.** Console de $L = 0{,}6$ m, encastrée en $x = 0$ ; charge $q = 1\,500$ N/m vers le bas sur toute la longueur.

**On cherche.** $T_y(x)$, $M_{fz}(x)$ et leurs valeurs en $x = 0$.

**Raisonnement.** Démonstration directe : par la droite, le torseur de cohésion est égal aux actions sur II ; la charge de II est remplacée par sa résultante, au milieu de II.

**Étape 1, la partie II.** Elle va de $x$ à $L$ ; sa charge a pour résultante $q\,(L - x)$ vers le bas, à la distance $(L - x)/2$ de $G$.

:::: calcul Effort tranchant et moment par la droite
- [3] Résultante des actions sur II, selon $\vec{y}$ :

  $$T_y(x) = -q\,(L - x)$$

- [4] Moment en $G$ : la résultante est à $(L - x)/2$ du côté $+\vec{x}$ et pointe vers $-\vec{y}$ ; avec $\vec{x} \wedge \vec{y} = \vec{z}$, il vaut $-q\,(L - x) \times (L - x)/2$.
- [4] En $x = 0$ : $T_y = -1\,500 \times 0{,}6 = -900$ N et $M_{fz} = -1\,500 \times 0{,}36 / 2 = -270$ N·m.
- [4] Dérivée de $-q\,(L - x)^2/2$ : $-q \times 2\,(L - x) \times (-1) / 2 = q\,(L - x)$, qui vaut bien $-T_y$.
- [1] Résultat :

  $$M_{fz}(x) = -\frac{q\,(L - x)^2}{2} \quad \text{et} \quad M_{fz}(0) = -270 \text{ N·m}$$

::::

**Conclusion.** $T_y$ croît en ligne droite de $-900$ N à 0 ; $M_{fz}$ remonte en parabole de $-270$ N·m à l'encastrement jusqu'à 0 au bout.

:::

```python run
LINE_LOAD = 1500  # N/m, downwards
LENGTH = 0.6  # m


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


for x in (0.0, 0.2, 0.4, 0.6):
    shear = -LINE_LOAD * (LENGTH - x)
    moment = -LINE_LOAD * (LENGTH - x) ** 2 / 2
    print(f"x = {fr(x, 1)} m : Ty = {fr(shear + 0.0)} N, Mfz = {fr(moment + 0.0)} N·m")
```

![Exercice 1 : diagrammes exacts de la console d'étagère de 0,6 m sous q = 1 500 N/m ; Ty(x) = −1 500 (0,6 − x), de −900 N à 0 ; Mfz(x) = −750 (0,6 − x)², parabole de −270 N·m à l'encastrement à 0 au bout](img/dia-etagere.svg)

**Sur le graphe.**

- **Droite bleue.** $T_y$ remonte régulièrement de $-900$ N à 0 : sa pente vaut $q = 1\,500$ N/m.
- **Parabole orange.** $M_{fz}$ part de $-270$ N·m et arrive au bout avec une tangente horizontale, car $T_y = 0$ en $x = L$.
- **Interprétation.** Toute la charge se cumule vers le mur : c'est le scellement qui reprend le moment de 270 N·m.

## Exercice 2 — Le bras de la potence avec son poids propre

**Difficulté : 2/5**

Le bras de la potence est une console de $L = 2$ m, encastrée en $A$ ($x = 0$) sur le poteau. Le palan exerce $F = 4\,905$ N vers le bas en $B$ ($x = L$). Le bras est un IPE 180, de masse linéique 18,8 kg/m (catalogue de profilés ArcelorMittal), avec $g = 9{,}81$ m/s².

1. Calculer la charge répartie $q$ due au poids propre, en N/m.
2. Écrire $T_y(x)$ et $M_{fz}(x)$ sur toute la longueur.
3. Calculer $M_{fz}$ à l'encastrement. De combien le poids propre l'augmente-t-il ?

**Solution**

1. **Poids propre.** $q = 18{,}8 \times 9{,}81 \approx 184{,}4$ N/m.
2. **Un seul tronçon.** Par la droite, $T_y(x) = -F - q\,(L - x)$ et $M_{fz}(x) = -F\,(L - x) - q\,(L - x)^2 / 2$.
3. **Encastrement.** $M_{fz}(0) \approx -10\,179$ N·m, contre $-9\,810$ N·m sans poids propre : environ 3,8 % de plus.

::: demonstration

**Données.** Console de $L = 2$ m encastrée en $A$ ; $F = 4\,905$ N vers le bas en $B$ ; profilé de masse linéique $m = 18{,}8$ kg/m ; $g = 9{,}81$ m/s².

**On cherche.** $q$, puis $T_y(x)$ et $M_{fz}(x)$, puis $M_{fz}(0)$.

**Raisonnement.** Démonstration directe : définition du torseur de cohésion par la droite, qui évite de calculer les réactions de l'encastrement.

**Étape 1, la charge répartie.** Le poids d'un mètre de profilé est sa masse linéique multipliée par $g$ :

$$q = m\,g$$

**Étape 2, le torseur de cohésion.**

:::: calcul Effort tranchant et moment fléchissant du bras
- [3] Par la droite, la partie II va de $G$ (abscisse $x$) à $B$. Elle porte $-F\,\vec{y}$ en $B$ et la charge $-q\,(L - x)\,\vec{y}$, au milieu de $[x\,;\,L]$.
- [3] L'effort tranchant est la somme des forces sur II selon $\vec{y}$ :

  $$T_y(x) = -F - q\,(L - x)$$

- [4] Bras de levier par rapport à $G$ : $L - x$ pour $F$, $(L - x) / 2$ pour la résultante. Les deux forces vers le bas, à droite de $G$, tournent dans le sens horaire : moments négatifs.
- [3] Le moment fléchissant est la somme des moments en $G$ des actions sur II :

  $$M_{fz}(x) = -F\,(L - x) - \frac{q\,(L - x)^2}{2}$$

- [4] Contrôle : la dérivée de $M_{fz}$ est $F + q\,(L - x) = -T_y(x)$, comme le veut la relation du cours.
- [3] À l'encastrement, $x = 0$ :

  $$M_{fz}(0) = -F\,L - \frac{q\,L^2}{2}$$

- [4] Application numérique : $q = 18{,}8 \times 9{,}81 = 184{,}428$ N/m, puis, terme par terme :

  $$-4\,905 \times 2 - \frac{184{,}428 \times 2^2}{2} = -9\,810 - 368{,}9$$

- [1] Résultat :

  $$M_{fz}(0) \approx -10\,179 \text{ N·m}$$

::::

**Étape 3, la part du poids propre.** On divise le terme du poids propre par celui de la charge :

$$\frac{368{,}9}{9\,810} \approx 0{,}038$$

**Conclusion.** $q \approx 184{,}4$ N/m ; à l'encastrement, $T_y \approx -5\,274$ N et $M_{fz} \approx -10\,179$ N·m, soit 3,8 % de plus qu'avec la charge seule.

:::

```python run
GRAVITY = 9.81  # m/s²
HOIST_MASS = 500.0  # kg, loaded hoist at the free end
MASS_PER_METRE = 18.8  # kg/m, IPE 180
LENGTH = 2.0  # m


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


load = HOIST_MASS * GRAVITY  # N
q = MASS_PER_METRE * GRAVITY  # N/m, self-weight
shear_root = -load - q * LENGTH
load_moment = load * LENGTH
self_weight_moment = q * LENGTH ** 2 / 2
moment_root = -load_moment - self_weight_moment
share = self_weight_moment / load_moment
print(f"q = {fr(q, 1)} N/m")
print(f"Ty(0) = {fr(shear_root)} N")
print(f"Mfz(0) = {fr(moment_root)} N·m")
print(f"part du poids propre : {fr(100 * share, 1)} %")
```

![Bras de la potence, console IPE 180 de 2 m encastrée en A, poids propre q = 184,4 N/m et F = 4 905 N au bout : Ty de −5 274 N à l'encastrement à −4 905 N au bout ; Mfz de −10 179 N·m à l'encastrement à 0 au bout ; en gris pointillé, la console sans poids propre (−9 810 N·m)](img/dia-ex1-bras.svg)

**Sur le graphe.**

- **Diagramme bleu.** $T_y$ est une droite de pente $q = 184{,}4$ N/m : il vaut environ $-5\,274$ N à l'encastrement et $-4\,905$ N au bout.
- **Diagramme orange.** $M_{fz}$ est un arc de parabole, très proche de la droite grise sans poids propre.
- **Interprétation.** La section la plus sollicitée reste l'encastrement ; le poids propre du bras ajoute 3,8 % au moment. Le cours sur les [contraintes normales en flexion](contraintes-flexion.md) en déduit $\sigma \approx 69{,}6$ MPa dans l'IPE 180, sous $R_{pe} \approx 78{,}3$ MPa.

## Exercice 3 — La charge mobile du pont roulant

**Difficulté : 3/5**

Le palan, $P = 10$ kN, roule le long de la poutre du pont roulant ($L = 6$ m, articulation en $A$, appui simple en $B$). On néglige ici le poids propre. Le palan est à la distance $a$ de $A$, avec $0 \le a \le L$.

1. Calculer les réactions $Y_A$ et $Y_B$ en fonction de $a$.
2. Montrer que le moment sous la charge vaut $M_{\max}(a) = P\,a\,(L - a) / L$.
3. Pour quelle position $a$ ce moment est-il le plus grand ? Que vaut-il ? Calculer aussi $M_{\max}(2)$.

**Solution**

1. **Réactions.** $Y_B = P\,a / L$ et $Y_A = P\,(L - a) / L$.
2. **Moment sous la charge.** Par la gauche, en $x = a$ : $M_{fz}(a) = Y_A\,a = P\,a\,(L - a) / L$. C'est le maximum de $M_{fz}$, car $T_y$ y change de signe.
3. **Position critique.** $a = L/2 = 3$ m, et $M_{\max} = P\,L/4 = 15$ kN·m ; pour $a = 2$ m, $M_{\max} \approx 13{,}33$ kN·m.

::: demonstration

**Données.** $P = 10$ kN à la distance $a$ de $A$ ; $L = 6$ m ; articulation en $A$, appui simple en $B$.

**On cherche.** $Y_A(a)$, $Y_B(a)$, le moment sous la charge $M_{\max}(a)$ et la valeur de $a$ qui le rend maximal.

**Raisonnement.** Démonstration directe : PFS pour les réactions, définition du torseur de cohésion par la gauche, puis étude de la fonction $M_{\max}$ par sa dérivée.

**Étape 1, les réactions.** Moment en $A$ selon $\vec{z}$, puis somme des forces selon $\vec{y}$ :

$$L\,Y_B - P\,a = 0$$

On divise par $L$, puis on retranche $Y_B$ de $P$ :

$$Y_B = \frac{P\,a}{L} \qquad Y_A = P - \frac{P\,a}{L} = \frac{P\,(L - a)}{L}$$

**Étape 2, le moment sous la charge.** Sur $[0\,;\,a[$, la partie I ne porte que $Y_A$ : $M_{fz}(x) = Y_A\,x$. En $x = a$, $T_y$ saute de $-Y_A$ à $+Y_B$ : il change de signe, donc le moment y est maximal.

$$M_{\max}(a) = Y_A\,a = \frac{P\,a\,(L - a)}{L}$$

**Étape 3, la position la plus défavorable.**

:::: calcul Maximum de Mmax(a)
- [3] On développe pour faire apparaître un polynôme du second degré en $a$ :

  $$M_{\max}(a) = \frac{P}{L}\,\left(L\,a - a^2\right)$$

- [4] $P / L$ est une constante positive ; la dérivée de $L\,a$ est $L$, celle de $a^2$ est $2\,a$.
- [3] Dérivée de la fonction $M_{\max}$ :

  $$M_{\max}'(a) = \frac{P}{L}\,(L - 2\,a)$$

- [4] Comme $P / L > 0$, la dérivée a le signe de $L - 2\,a$ : elle s'annule pour $a = L / 2$, elle est positive avant et négative après. La fonction croît puis décroît : c'est un maximum.
- [3] On remplace $a = L/2$, et $L - a = L/2$ :

  $$M_{\max}\!\left(\frac{L}{2}\right) = \frac{P}{L} \times \frac{L}{2} \times \frac{L}{2} = \frac{P\,L}{4}$$

- [4] Application numérique, au milieu puis pour $a = 2$ m :

  $$\frac{10 \times 6}{4} = 15 \text{ kN·m} \qquad \frac{10 \times 2 \times 4}{6} \approx 13{,}33 \text{ kN·m}$$

- [1] Résultat :

  $$15 \text{ kN·m, quand le palan est à } 3 \text{ m de } A$$

::::

**Conclusion.** Le moment est le plus grand quand le palan est au milieu : $M_{\max} = 15$ kN·m pour $a = 3$ m ; il vaut environ 13,33 kN·m pour $a = 2$ m.

:::

```python run
LOAD = 10.0  # kN
SPAN = 6.0  # m
STEPS = 600  # one step = 1 cm

def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


def moment_under_load(a):
    """Bending moment under the moving load, in kN·m."""
    return LOAD * a * (SPAN - a) / SPAN


for a in (0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0):
    print(f"a = {fr(a)} m : Mmax = {fr(moment_under_load(a), 2)} kN·m")

positions = (i * SPAN / STEPS for i in range(STEPS + 1))
best = max(positions, key=moment_under_load)
print(f"maximum pour a = {fr(best, 2)} m : {fr(moment_under_load(best), 2)} kN·m")
```

![Charge mobile P = 10 kN sur la poutre de 6 m, à la distance a de A ; moment sous la charge Mmax(a) = P a (L − a) / L, parabole nulle aux appuis, 13,33 kN·m pour a = 2 m et maximale, 15 kN·m, pour a = 3 m](img/dia-ex2-charge-mobile.svg)

**Sur le graphe.**

- **Poutre.** Le palan est dessiné en $a = 2$ m ; la double flèche grise rappelle qu'il se déplace.
- **Courbe orange.** $M_{\max}(a)$ est une parabole, nulle quand le palan est sur un appui.
- **Point violet.** Pour $a = 2$ m, on lit 13,33 kN·m.
- **Interprétation.** On dimensionne la poutre pour la position la plus défavorable, le milieu : 15 kN·m, plus 2,25 kN·m de poids propre.

## Exercice 4 — La planche de blindage sous une charge triangulaire

**Difficulté : 3/5**

**Énoncé.** Une planche de blindage de tranchée, de portée $L = 3$ m, repose sur deux appuis : articulation en $A$ ($x = 0$), appui simple en $B$ ($x = 3$ m).

La poussée de la terre la charge de façon **triangulaire** : nulle en $A$, elle croît en ligne droite jusqu'à $q_0 = 6$ kN/m en $B$. $A$ est en haut et $B$ au fond. On dessine la planche à plat, la poussée lui étant perpendiculaire, et on néglige son poids.

1. Calculer la résultante de la charge, sa position, puis les réactions.
2. Écrire $T_y(x)$ et $M_{fz}(x)$ par la gauche.
3. Trouver la section la plus sollicitée et le moment maximal.

**Solution**

1. **Résultante.** L'aire du triangle vaut $q_0 L / 2 = 9$ kN, appliquée aux deux tiers depuis $A$, en $x = 2$ m. D'où $Y_B = 6$ kN et $Y_A = 3$ kN.
2. **Par la gauche.** Sur $[0\,;\,x]$, la charge vaut $q_0 x^2 / (2L)$, soit $x^2$ en kN si $x$ est en mètres, à $x/3$ de $G$. En kN et en kN·m : $T_y(x) = x^2 - 3$ et $M_{fz}(x) = 3\,x - x^3/3$.
3. **Maximum.** $T_y = 0$ en $x = \sqrt{3} \approx 1{,}732$ m ; $M_{\max} = 2\sqrt{3} \approx 3{,}464$ kN·m.

::: demonstration

**Données.** $L = 3$ m ; charge vers le bas $q(x) = q_0\,x / L$, avec $q_0 = 6$ kN/m ; articulation en $A$, appui simple en $B$.

**On cherche.** $Y_A$, $Y_B$, $T_y(x)$, $M_{fz}(x)$ et le moment maximal.

**Raisonnement.** Démonstration directe : la résultante d'une charge triangulaire est l'aire du triangle, appliquée à son centre de gravité ; on applique le PFS, puis la méthode par tronçons par la gauche.

**Étape 1, les réactions.** La résultante $q_0\,L / 2$ est en $x = 2L / 3$. Les moments en $A$, divisés par $L$, donnent $Y_B = q_0\,L / 3$, puis $Y_A = q_0\,L / 2 - Y_B = q_0\,L / 6$.

**Étape 2, le tronçon.** Sur $[0\,;\,x]$, la charge est un petit triangle de hauteur $q_0\,x / L$ : sa résultante vaut $q_0\,x^2 / (2L)$, à $2x/3$ de $A$, donc à $x/3$ de $G$.

:::: calcul Effort tranchant, moment et maximum
- [3] Par la gauche, opposé de la résultante des actions sur I :

  $$T_y(x) = \frac{q_0\,x^2}{2L} - \frac{q_0\,L}{6}$$

- [4] Moment en $G$ des actions sur I : $-Y_A\,x$ pour l'appui, $+q_0\,x^2 / (2L) \times x / 3$ pour la charge. On prend l'opposé :

  $$M_{fz}(x) = \frac{q_0\,L\,x}{6} - \frac{q_0\,x^3}{6L}$$

- [4] Contrôle : la dérivée de $M_{fz}$ est $q_0\,L / 6 - q_0\,x^2 / (2L) = -T_y$, et celle de $T_y$ est $q_0\,x / L$, l'intensité de la charge.
- [4] $T_y$ s'annule pour $x^2 = L^2 / 3$. L'abscisse est positive : $x_0 = L / \sqrt{3}$.
- [3] On remplace $x$ par $x_0$, avec $x_0^2 = L^2 / 3$ :

  $$M_{\max} = \frac{q_0\,L\,x_0}{6} \times \left(1 - \frac{1}{3}\right) = \frac{q_0\,L^2}{9\sqrt{3}}$$

- [3] Application numérique, avec $q_0 = 6$ kN/m et $L = 3$ m :

  $$x_0 = \frac{3}{\sqrt{3}} = \sqrt{3} \qquad M_{\max} = \frac{6 \times 9}{9\sqrt{3}} = 2\sqrt{3}$$

- [1] Résultat :

  $$M_{\max} \approx 3{,}464 \text{ kN·m, en } x_0 \approx 1{,}732 \text{ m}$$

::::

**Conclusion.** $Y_A = 3$ kN, $Y_B = 6$ kN ; le moment maximal, $2\sqrt{3} \approx 3{,}464$ kN·m, est en $x \approx 1{,}732$ m, décalé du milieu vers le côté le plus chargé.

:::

```python run
from math import sqrt

PEAK_LOAD = 6.0  # kN/m at B
SPAN = 3.0  # m


def fr(value, digits=3):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


resultant = PEAK_LOAD * SPAN / 2
reaction_b = resultant * (2 * SPAN / 3) / SPAN
reaction_a = resultant - reaction_b
x_max = sqrt(2 * SPAN * reaction_a / PEAK_LOAD)  # Ty = q0 x² / (2L) − YA = 0
moment_max = reaction_a * x_max - PEAK_LOAD * x_max**3 / (6 * SPAN)
print(f"R = {fr(resultant, 0)} kN ; Y_A = {fr(reaction_a, 0)} kN ; Y_B = {fr(reaction_b, 0)} kN")
print(f"Ty = 0 en x = {fr(x_max)} m ; M max = {fr(moment_max)} kN·m")
```

![Exercice 4 : diagrammes exacts de la planche de 3 m sous une charge triangulaire de 0 à 6 kN/m ; Ty(x) = x² − 3, de −3 à +6 kN, nul en x ≈ 1,732 m ; Mfz(x) = 3x − x³/3, maximum ≈ 3,464 kN·m en x ≈ 1,732 m](img/dia-triangle.svg)

**Sur le graphe.**

- **Courbe bleue.** $T_y$ est une parabole : sa pente, l'intensité de la charge, croît de 0 en $A$ à 6 kN/m en $B$.
- **Courbe orange.** $M_{fz}$ est une cubique, maximale là où $T_y$ s'annule.
- **Interprétation.** La section critique, à 1,732 m, n'est pas au milieu (1,5 m) : elle se décale vers le côté où la terre pousse le plus.

## Exercice 5 — La patte soudée qui tire de travers : un couple ponctuel

**Difficulté : 4/5**

**Énoncé.** Une poutre $AB$ de 4 m repose sur une articulation en $A$ ($x = 0$) et un appui à rouleau en $B$ ($x = 4$ m). En $C$ ($x = 1$ m), une patte est soudée sur le dessus de la poutre. Un tendeur y tire horizontalement vers $B$, avec $H = 10$ kN, à 0,3 m au-dessus de la ligne moyenne.

On néglige le poids de la poutre.

1. Réduire l'action du tendeur au point $C$ de la ligne moyenne : force et couple.
2. Calculer les réactions en $A$ et en $B$.
3. Écrire $N$, $T_y$ et $M_{fz}$ sur les deux tronçons. Que se passe-t-il en $C$ ?

**Solution**

1. **Réduction.** En $C$ : la force $10\,\vec{x}$ kN et un couple $C_0 = -0{,}3 \times 10 = -3$ kN·m (sens horaire).
2. **Réactions.** $X_A = -10$ kN ; moments en $A$ : $4\,Y_B - 3 = 0$, donc $Y_B = 0{,}75$ kN ; puis $Y_A = -0{,}75$ kN : l'appui $A$ retient la poutre vers le bas.
3. **Tronçons.** Sur $[0\,;\,1[$ : $N = 10$ kN, $T_y = 0{,}75$ kN, $M_{fz} = -0{,}75\,x$. Sur $]1\,;\,4]$ : $N = 0$, $T_y = 0{,}75$ kN, $M_{fz} = 0{,}75\,(4 - x)$. En $C$, $M_{fz}$ **saute** de $-0{,}75$ à $+2{,}25$ kN·m : un saut de 3 kN·m, la valeur du couple.

::: demonstration

**Données.** $AB = 4$ m ; patte en $C$, $x = 1$ m ; tendeur $H = 10$ kN selon $+\vec{x}$, appliqué 0,3 m au-dessus de la ligne moyenne ; articulation en $A$, rouleau en $B$.

**On cherche.** La réduction en $C$, les réactions, puis $N$, $T_y$, $M_{fz}$ par tronçon.

**Raisonnement.** Démonstration directe : on transporte l'action du tendeur en $C$, on applique le PFS, puis la méthode par tronçons ; la relation $\mathrm{d}M_{fz}/\mathrm{d}x = -T_y$ sert de contrôle.

**Étape 1, la réduction en C.** Le point d'application est $C + 0{,}3\,\vec{y}$ ; le moment en $C$ vaut $0{,}3\,\vec{y} \wedge 10\,\vec{x} = -3\,\vec{z}$, car $\vec{y} \wedge \vec{x} = -\vec{z}$.

**Étape 2, les réactions.** Selon $\vec{x}$, seule l'articulation retient : $X_A = -10$ kN. Moments en $A$ : $4\,Y_B + (-3) = 0$, donc $Y_B = 0{,}75$ kN, et $Y_A = -Y_B = -0{,}75$ kN.

**Étape 3, les tronçons.**

:::: calcul Effort normal, effort tranchant et moment sur les deux tronçons
- [3] Sur $[0\,;\,1[$, par la gauche, la partie I porte $X_A$ et $Y_A$. Opposés : $N = 10$ kN et $T_y = 0{,}75$ kN.
- [4] Moment en $G$ de $Y_A$ : $-x\,\vec{x} \wedge (-0{,}75\,\vec{y}) = 0{,}75\,x\,\vec{z}$ ; opposé : $M_{fz} = -0{,}75\,x$.
- [3] Sur $]1\,;\,4]$, par la droite, la partie II ne porte que $Y_B$ : $N = 0$, $T_y = 0{,}75$ kN et

  $$M_{fz}(x) = 0{,}75\,(4 - x)$$

- [4] En $x = 1$ : à gauche, $-0{,}75$ kN·m ; à droite, $0{,}75 \times 3 = 2{,}25$ kN·m. L'écart, 3 kN·m, est la valeur absolue du couple $C_0$.
- [4] Contrôle : sur les deux tronçons, $\mathrm{d}M_{fz}/\mathrm{d}x = -0{,}75 = -T_y$.
- [1] Résultat :

  $$|M_{fz}|_{\max} = 2{,}25 \text{ kN·m, juste à droite de } C$$

::::

**Conclusion.** Le tendeur tend la poutre de $A$ à $C$ ($N = 10$ kN) et crée en $C$ un couple de 3 kN·m. Le moment y saute de $-0{,}75$ à $+2{,}25$ kN·m. Le plus grand moment est juste à droite de $C$ ; juste à gauche, il est plus petit, mais il s'ajoute à la traction.

:::

```python run
PULL = 10.0  # kN, along +x
LEVER = 0.3  # m above the neutral axis
BRACKET_X = 1.0  # m
SPAN = 4.0  # m


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


couple = -LEVER * PULL  # kN·m about z, at C
reaction_b = -couple / SPAN
reaction_a = -reaction_b
print(f"C0 = {fr(couple)} kN·m ; X_A = {fr(-PULL)} kN ; Y_A = {fr(reaction_a)} kN ; Y_B = {fr(reaction_b)} kN")
left = reaction_a * BRACKET_X
right = reaction_b * (SPAN - BRACKET_X)
print(f"en C : Mfz passe de {fr(left)} à {fr(right)} kN·m (saut de {fr(right - left)} kN·m)")
```

![Exercice 5 : poutre de 4 m, articulation en A, rouleau en B ; patte en C (x = 1 m) tirée horizontalement par H = 10 kN à 0,3 m au-dessus de la ligne moyenne, soit un couple de −3 kN·m en C ; Y_A = −0,75 kN, Y_B = 0,75 kN ; Mfz exact : −0,75 x jusqu'à −0,75 kN·m, saut à +2,25 kN·m en C, puis 0,75 (4 − x) jusqu'à 0](img/dia-patte.svg)

**Sur le graphe.**

- **En haut.** La poutre, la patte et le tendeur : l'effort horizontal décalé de 0,3 m vaut une force plus un couple.
- **Diagramme orange.** Deux droites parallèles, de pente $-0{,}75$ kN·m/m, séparées en $C$ par une marche de 3 kN·m.
- **Interprétation.** Un couple ponctuel fait sauter le moment, comme une force ponctuelle fait sauter l'effort tranchant.

## Exercice 6 — La poutre de plancher de la mezzanine

**Difficulté : 4/5**

La mezzanine de l'atelier repose sur des poutres de $L = 5$ m : articulation en $A$ ($x = 0$), appui simple en $B$ ($x = 5$ m).

Sur l'une d'elles, la zone de stockage donne une charge répartie uniforme $q = 4$ kN/m de $A$ à $C$ ($x = 3$ m). Le pied d'un rayonnage donne une force $P = 6$ kN vers le bas en $D$ ($x = 4$ m). On néglige le poids de la poutre.

![Poutre de plancher de la mezzanine de l'atelier : articulation en A (x = 0), appui simple en B (x = 5 m) ; charge répartie q = 4 kN/m de A à C (x = 3 m) ; charge P = 6 kN en D (x = 4 m)](img/dia-ex3-mezzanine.svg)

1. Calculer les réactions $Y_A$ et $Y_B$.
2. Écrire $T_y(x)$ et $M_{fz}(x)$ sur les trois tronçons $[0\,;\,3]$, $[3\,;\,4[$ et $]4\,;\,5]$, puis tracer les diagrammes.
3. Trouver la section la plus sollicitée en cherchant où $T_y = 0$, et calculer le moment maximal.

**Solution**

1. **Réactions.** $Y_B = 8{,}4$ kN et $Y_A = 9{,}6$ kN.
2. **Tronçons.** Sur $[0\,;\,3]$ : $T_y = 4\,x - 9{,}6$ et $M_{fz} = 9{,}6\,x - 2\,x^2$. Sur $[3\,;\,4[$ : $T_y = 2{,}4$ kN et $M_{fz} = 18 - 2{,}4\,x$. Sur $]4\,;\,5]$ : $T_y = 8{,}4$ kN et $M_{fz} = 8{,}4\,(5 - x)$.
3. **Section critique.** $T_y = 0$ en $x = 2{,}4$ m, dans la charge répartie : $M_{\max} = 11{,}52$ kN·m.

::: demonstration

**Données.** $L = 5$ m ; $q = 4$ kN/m sur la longueur $c = 3$ m ; $P = 6$ kN en $x = d = 4$ m ; articulation en $A$, appui simple en $B$.

**On cherche.** $Y_A$, $Y_B$, puis $T_y(x)$ et $M_{fz}(x)$ sur chaque tronçon, puis l'abscisse et la valeur du moment maximal.

**Raisonnement.** Démonstration directe : PFS, méthode par tronçons, puis la relation entre le moment et l'effort tranchant pour placer le maximum.

**Étape 1, les réactions.** La charge répartie a pour résultante $q\,c$, en $x = c / 2$. Moment en $A$ selon $\vec{z}$ :

$$L\,Y_B - q\,c \times \frac{c}{2} - P\,d = 0$$

On isole $Y_B$, puis la somme des forces selon $\vec{y}$ donne $Y_A$ :

$$Y_B = \frac{q\,c^2 / 2 + P\,d}{L} \qquad Y_A = q\,c + P - Y_B$$

**Étape 2, les trois tronçons.**

:::: calcul Effort tranchant et moment fléchissant de la mezzanine
- [3] Tronçon $0 \le x \le c$, par la gauche : I porte $Y_A$ et la charge $q\,x$ au milieu de $[0\,;\,x]$. Comme dans l'exemple travaillé :

  $$T_y(x) = q\,x - Y_A \qquad M_{fz}(x) = Y_A\,x - \frac{q\,x^2}{2}$$

- [3] Tronçon $c \le x < d$, par la droite : II porte $-P\,\vec{y}$ en $D$ et $Y_B\,\vec{y}$ en $B$ :

  $$T_y = Y_B - P \qquad M_{fz}(x) = Y_B\,(L - x) - P\,(d - x)$$

- [4] Bras de levier : $d - x$ pour $P$ (sens horaire, négatif) et $L - x$ pour $Y_B$ (sens trigonométrique, positif).
- [3] Tronçon $d < x \le L$, par la droite : II ne porte que $Y_B$ :

  $$T_y = Y_B \qquad M_{fz}(x) = Y_B\,(L - x)$$

- [4] Sur le premier tronçon, $T_y$ s'annule pour $x_0 = Y_A / q$, si $x_0$ est entre 0 et $c$. On remplace $x$ par $x_0$ :

  $$M_{fz}(x_0) = \frac{Y_A^2}{q} - \frac{Y_A^2}{2\,q} = \frac{Y_A^2}{2\,q}$$

- [3] Application numérique, d'abord les réactions :

  $$Y_B = \frac{18 + 24}{5} = 8{,}4 \text{ kN} \qquad Y_A = 12 + 6 - 8{,}4 = 9{,}6 \text{ kN}$$

- [4] Tronçons : $4\,x - 9{,}6$ et $9{,}6\,x - 2\,x^2$ ; puis $2{,}4$ et $18 - 2{,}4\,x$ ; puis $8{,}4$ et $8{,}4\,(5 - x)$.
- [4] Raccords : en $x = 3$, $9{,}6 \times 3 - 2 \times 9 = 10{,}8$ et $18 - 2{,}4 \times 3 = 10{,}8$ ; en $x = 4$, $18 - 9{,}6 = 8{,}4$ et $8{,}4 \times 1 = 8{,}4$.
- [4] $T_y$ ne change de signe qu'une fois, en $x_0 = 9{,}6 / 4 = 2{,}4$ m, qui est bien entre 0 et 3 m.
- [1] Résultat :

  $$\frac{9{,}6^2}{2 \times 4} = 11{,}52 \text{ kN·m, en } x_0 = 2{,}4 \text{ m}$$

::::

**Conclusion.** $Y_A = 9{,}6$ kN, $Y_B = 8{,}4$ kN. La section la plus sollicitée est en $x = 2{,}4$ m, avec $M_{\max} = 11{,}52$ kN·m. L'effort tranchant le plus grand en valeur absolue, $|T_y| = 9{,}6$ kN, est sur l'appui $A$.

:::

```python run
SPAN = 5.0  # m
Q = 4.0  # kN/m, from 0 to LOADED_LENGTH
LOADED_LENGTH = 3.0  # m, point C
P = 6.0  # kN, foot of the rack
P_POSITION = 4.0  # m, point D
STEPS = 1000


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


resultant = Q * LOADED_LENGTH  # kN, at x = 1.5 m
y_b = (resultant * LOADED_LENGTH / 2 + P * P_POSITION) / SPAN
y_a = resultant + P - y_b
print(f"YA = {fr(y_a)} kN ; YB = {fr(y_b)} kN")


def moment(x):
    """Bending moment Mfz(x) in kN·m."""
    if x <= LOADED_LENGTH:
        return y_a * x - Q * x ** 2 / 2
    if x <= P_POSITION:
        return y_b * (SPAN - x) - P * (P_POSITION - x)
    return y_b * (SPAN - x)


x_zero = y_a / Q
print(f"Ty = 0 en x = {fr(x_zero)} m")
print(f"Mfz(x0) = {fr(moment(x_zero))} kN·m")
for x in (LOADED_LENGTH, P_POSITION):
    print(f"Mfz({x:.0f}) = {fr(moment(x))} kN·m")
best = max((i * SPAN / STEPS for i in range(STEPS + 1)), key=moment)
print(f"balayage : maximum en x = {fr(best)} m")
```

![Diagrammes exacts de la poutre de mezzanine, sous la poutre (réactions 9,6 kN et 8,4 kN) : Ty de −9,6 à 2,4 kN sur [0 ; 3], nul en x = 2,4 m, 2,4 kN sur [3 ; 4], saut de 6 kN, 8,4 kN sur [4 ; 5] ; Mfz en parabole jusqu'à 10,8 kN·m en C, puis droites par 8,4 kN·m en D jusqu'à 0 en B ; maximum 11,52 kN·m en x = 2,4 m](img/dia-ex3-diagrammes.svg)

**Sur le graphe.**

- **Diagramme bleu.** $T_y$ monte en droite de pente 4 kN/m, la valeur de $q$, et coupe l'axe en $x = 2{,}4$ m ; il saute de 6 kN sous le rayonnage.
- **Diagramme orange.** La parabole culmine à 11,52 kN·m en $x = 2{,}4$ m, puis deux droites descendent par 10,8 et 8,4 kN·m.
- **Interprétation.** La section la plus sollicitée n'est ni sous la force ni au milieu : elle est là où $T_y$ s'annule.

**Décision : on choisira le profilé de la poutre de mezzanine pour $M_{\max} = 11{,}52$ kN·m en $x = 2{,}4$ m, avec la méthode du cours sur les [contraintes normales en flexion](contraintes-flexion.md). On vérifiera ensuite le [cisaillement](cisaillement-flexion.md) près de l'appui $A$, où $|T_y| = 9{,}6$ kN.**

## Exercice 7 — Le chariot à deux galets du pont roulant (exercice pivot : position la plus défavorable, puis moment de calcul)

**Difficulté : 5/5**

**Énoncé.** Sur la poutre du pont roulant ($L = 6$ m, articulation en $A$, appui simple en $B$), le palan roule sur un chariot à **deux galets** distants de $e = 1$ m. Chargé, il pose $P_1 = P_2 = 5$ kN sur chaque galet. On néglige le poids propre. Le galet de gauche est à la distance $a$ de $A$, celui de droite à $a + 1$.

Le bureau d'études hésite entre trois moments de calcul :

- 15 kN·m, avec les 10 kN en un seul point au milieu ;
- 12,5 kN·m, avec le chariot centré ;
- le vrai maximum.

![Exercice 7 : poutre de pont roulant de 6 m sur deux appuis ; chariot à deux galets de 5 kN distants de 1 m, galet de gauche à la distance a de A ; résultante de 10 kN au milieu du chariot](img/dia-chariot.svg)

**Rappel.** [Polynômes du second degré](../../mathematiques/fil-1-linearite/polynomes-second-degre.md) : la fonction $f(a) = \alpha\,a^2 + \beta\,a + \gamma$, avec $\alpha < 0$, est maximale au sommet, en $a = -\beta / (2\alpha)$.

**Rappel.** [Torseur de cohésion](../fil-1-bases/torseur-cohesion.md) : par la gauche, sur une poutre sur deux appuis chargée de forces ponctuelles, le moment sous la première charge vaut $M_{fz} = Y_A\,a$.

1. Pourquoi le moment maximal est-il forcément sous l'un des deux galets ?
2. Exprimer $Y_A$ en fonction de $a$, puis le moment $M_1(a)$ sous le galet de gauche.
3. Trouver la position qui rend $M_1$ maximal et la valeur de ce maximum.
4. Comparer aux deux autres valeurs et choisir le moment de calcul.

**Solution**

1. **Sous un galet.** Entre les galets et les appuis, il n'y a pas de charge : $M_{fz}$ est affine par morceaux. Il est nul aux appuis ; son maximum est donc en un point de cassure, sous une charge.
2. **Moment sous le galet de gauche.** Moments en $B$ : $6\,Y_A = 5\,(6 - a) + 5\,(5 - a)$, donc $Y_A = (55 - 10\,a)/6$ et $M_1(a) = a\,(55 - 10\,a)/6$.
3. **Maximum.** $M_1(a) = (-10\,a^2 + 55\,a)/6$ a son sommet en $a = 55/20 = 2{,}75$ m, où $M_1 \approx 12{,}604$ kN·m. Par symétrie, le galet de droite donne le même maximum pour $a = 2{,}25$ m.
4. **Comparaison.** 15 kN·m surestime de 19 % ; 12,5 kN·m sous-estime de 0,8 %. L'écart est faible ici, mais il est du mauvais côté.

**Décision : on retient $M_{\max} \approx 12{,}604$ kN·m pour la charge roulante, avec le galet de gauche à 2,75 m de $A$. Le chariot centré (12,5 kN·m) ne suffit pas ; la charge unique au milieu (15 kN·m) surdimensionnerait la poutre. On ajoutera ensuite le moment du poids propre.**

::: demonstration

**Données.** Portée $L$ ; deux charges égales en $x = a$ et $x = a + e$, avec $0 \le a \le L - e$ ; articulation en $A$, appui simple en $B$.

**On cherche.** $M_1(a)$, la position $a$ qui le rend maximal et la valeur maximale.

**Raisonnement.** Démonstration directe : le PFS donne $Y_A(a)$ ; la méthode par tronçons donne le moment sous le galet ; on étudie ce polynôme du second degré.

**Étape 1, la réaction en A.** On note $F_g$ la charge d'un galet. Moments en $B$ des deux charges, de bras $L - a$ et $L - a - e$ :

$$L\,Y_A = F_g\,(L - a) + F_g\,(L - a - e) = F_g\,(2L - e - 2a)$$

**Étape 2, le moment et son maximum.**

:::: calcul Moment sous le galet de gauche et position la plus défavorable
- [3] Par la gauche, en $x = a$, seule $Y_A$ agit sur la partie I :

  $$M_1(a) = Y_A\,a = \frac{F_g}{L}\,\left(-2\,a^2 + (2L - e)\,a\right)$$

- [4] C'est un polynôme du second degré, de coefficient $-2\,F_g / L$ négatif : il a un maximum, au sommet.
- [3] Sommet, avec $a = -\beta / (2\alpha)$ :

  $$a_0 = \frac{2L - e}{4}$$

- [3] Application numérique, avec $F_g = 5$ kN, $L = 6$ m et $e = 1$ m :

  $$a_0 = \frac{11}{4} = 2{,}75 \text{ m} \qquad M_1(a_0) = \frac{2{,}75 \times (55 - 27{,}5)}{6} = \frac{75{,}625}{6}$$

- [4] $75{,}625 / 6 \approx 12{,}604$ ; et $2{,}75$ m est bien entre 0 et 5 m.
- [4] Écarts : $15 / 12{,}604 \approx 1{,}19$ ; $12{,}5 / 12{,}604 \approx 0{,}992$.
- [1] Résultat :

  $$M_{\max} \approx 12{,}604 \text{ kN·m, pour } a = 2{,}75 \text{ m}$$

::::

**Conclusion.** Le moment maximal, ≈ 12,604 kN·m, apparaît sous le galet de gauche placé à 2,75 m de $A$. Le milieu de la poutre est alors à mi-chemin entre ce galet et la résultante. Par symétrie, on trouve la même valeur sous le galet de droite, avec le chariot à 2,25 m.

:::

```python run
SPAN = 6.0  # m
WHEEL_LOAD = 5.0  # kN per wheel
WHEELBASE = 1.0  # m
STEPS = 500


def fr(value, digits=3):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def moment_under_left_wheel(a):
    reaction_a = WHEEL_LOAD * ((SPAN - a) + (SPAN - a - WHEELBASE)) / SPAN
    return reaction_a * a


positions = [i * (SPAN - WHEELBASE) / STEPS for i in range(STEPS + 1)]
best = max(positions, key=moment_under_left_wheel)
worst_moment = moment_under_left_wheel(best)
centred = moment_under_left_wheel((SPAN - WHEELBASE) / 2)
single_load = 2 * WHEEL_LOAD * SPAN / 4
print(f"maximum sous le galet de gauche : a = {fr(best, 2)} m, M = {fr(worst_moment)} kN·m")
print(f"chariot centré : {fr(centred)} kN·m ; charge unique au milieu : {fr(single_load)} kN·m")
print(f"écarts : {fr(single_load / worst_moment)} et {fr(centred / worst_moment)}")
```

![Exercice 7 : moment sous le galet de gauche M₁(a) = a (55 − 10 a) / 6 et sous le galet de droite M₂(a) = (10 a + 5)(5 − a) / 6, en fonction de la position a du chariot ; maximum ≈ 12,604 kN·m pour a = 2,75 m et a = 2,25 m ; chariot centré 12,5 kN·m ; charge unique au milieu 15 kN·m](img/dia-chariot-moment.svg)

**Sur le graphe.**

- **Parabole bleue.** Le moment sous le galet de gauche, maximal pour $a = 2{,}75$ m.
- **Parabole orange.** Le moment sous le galet de droite, son symétrique, maximal pour $a = 2{,}25$ m.
- **Traits pointillés.** 15 kN·m (charge unique) au-dessus de tout ; 12,5 kN·m (chariot centré, $a = 2{,}5$ m) au croisement des deux paraboles, sous le vrai maximum.
- **Interprétation.** Le maximum n'est pas au centre : il est obtenu quand le milieu de la poutre partage en deux l'écart entre un galet et la résultante.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une charge uniforme de 800 N/m couvre 3 m de poutre. Donnez sa résultante et sa place.
2. Une poutre de 4 m sur deux appuis porte 6 kN vers le bas, au milieu. On néglige son poids. Calculez le plus grand moment.
3. Juste à gauche d'une force de 3 kN vers le bas, $T_y$ vaut −1 kN. Combien vaut-il juste à droite ? Que fait le moment à cet endroit ?
4. Une console de 2 m, encastrée à gauche, porte 1 000 N/m sur toute sa longueur. Où est le plus grand $|M_{fz}|$, et combien vaut-il ?
5. Cette question vient du cours sur le torseur de cohésion. Vous calculez par la gauche. Prenez-vous les actions extérieures sur I, ou leur opposé ?

**Solution**

1. **2 400 N, au milieu, à 1,5 m de chaque bout.** On multiplie 800 par 3. À revoir : [La charge répartie et sa résultante](#la-charge-repartie-et-sa-resultante).
2. **6 kN·m, sous la charge.** Chaque appui porte 3 kN, avec un bras de levier de 2 m. À revoir : [La méthode par tronçons](#la-methode-par-troncons).
3. **+2 kN ; le moment passe par un maximum.** L'effort tranchant monte de 3 kN et change de signe. À revoir : [Le saut de l'effort tranchant sous une force ponctuelle](#le-saut-de-l-effort-tranchant-sous-une-force-ponctuelle).
4. **À l'encastrement, 2 000 N·m.** La résultante, 2 000 N, est à 1 m du mur. À revoir : [Le moment maximal et l'arc de parabole](#le-moment-maximal-et-l-arc-de-parabole).
5. **Leur opposé.** Par la droite, on prend les actions sur II telles quelles. À revoir : [torseur de cohésion](../fil-1-bases/torseur-cohesion.md#calcul-par-la-gauche-ou-par-la-droite).

## L'essentiel

- En flexion plane, le torseur de cohésion se réduit à l'effort tranchant et au moment fléchissant.
- La flexion est pure quand l'effort tranchant est nul :
  - $\boldsymbol{T_y = 0 \text{ et } M_{fz} \neq 0}$
- Une charge répartie uniforme se remplace, pour le PFS, par sa résultante au milieu :
  - $\boldsymbol{R = q\,\ell}$
- On écrit $T_y(x)$ et $M_{fz}(x)$ tronçon par tronçon, entre deux charges ou appuis, du côté qui a le moins d'actions.
- La charge, l'effort tranchant et le moment sont liés :
  - $\boldsymbol{\dfrac{dT_y}{dx} = -p(x)}$
  - $\boldsymbol{\dfrac{dM_{fz}}{dx} = -T_y(x)}$
- Une force ponctuelle $F$ vers le bas fait monter $T_y$ de $F$ ; entre deux appuis, le moment est maximal là où $T_y$ change de signe.
- Le plus grand $|M_{fz}|$ peut aussi être à un encastrement, sur un appui suivi d'un porte-à-faux ou à côté d'un couple ponctuel.
- Poutre sur deux appuis, charge uniforme et force au milieu :
  - $\boldsymbol{M_{\max} = \dfrac{q\,L^2}{8} + \dfrac{P\,L}{4}}$
- Charge mobile $P$ à la distance $a$ d'un appui :
  - $\boldsymbol{M_{\max}(a) = \dfrac{P\,a\,(L - a)}{L}}$
- Image mentale : $T_y$ est la pente du moment, changée de signe ; le sommet du moment est là où cette pente s'annule.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Remplacer une charge répartie | $R = q\,\ell$ au milieu de $\ell$ | Les formules |
| Écrire $T_y(x)$ et $M_{fz}(x)$ | un tronçon entre deux charges ou appuis | Exemple travaillé |
| Vérifier un diagramme | pente de $T_y$ : $-p$ ; pente de $M_{fz}$ : $-T_y$ | Les formules |
| Tracer sous une force ponctuelle | saut de $T_y$ égal à la force | Les formules |
| Trouver la section la plus sollicitée | $T_y(x_0) = 0$, puis $M_{fz}(x_0)$ ; comparer avec les bords | Exercice 6 |
| Poutre sur deux appuis, cas usuel | $M_{\max} = q\,L^2/8 + P\,L/4$ | Exemple travaillé |
| Console avec poids propre | $M_{fz}(0) = -F\,L - q\,L^2/2$ | Exercice 2 |
| Placer une charge mobile | $M_{\max}(a) = P\,a\,(L - a)/L$, maximal en $L/2$ | Exercice 3 |
| Console sous charge répartie seule | $T_y(0) = -q\,L$, $M_{fz}(0) = -q\,L^2/2$ | Exercice 1 |
| Charge triangulaire | résultante $q_0\,L/2$ aux deux tiers, $M_{fz}$ de degré 3 | Exercice 4 |
| Couple ponctuel $C$ | saut de $M_{fz}$ égal à $-C$, $T_y$ continu | Exercice 5 |
| Chariot à deux charges mobiles | maximum de $M_{fz}(a)$ sous un galet, sommet de la parabole | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA, 2017 (PDF)](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) : définition de la flexion simple, relations entre charge, effort tranchant et moment, forme des diagrammes (p. 32).
- [Christian La Borderie, *Efforts de cohésion*, ISA BTP, université de Pau (PDF)](https://clb.perso.univ-pau.fr/rdm/isa1/cours/cohesion.pdf) : équilibre d'un petit tronçon et saut sous une force concentrée (p. 5 à 7).

## Vidéos et liens

- [Vidéo — Frederic Bruyere : les diagrammes de l'effort tranchant et du moment fléchissant](https://www.youtube.com/watch?v=xGqckETZepw)
- [Vidéo — SEITZ FORMATION : la charge répartie, par où commencer](https://www.youtube.com/watch?v=k1J5S6yMbzk)
- [YouTube — diagrammes effort tranchant et moment fléchissant, cours de résistance des matériaux](https://www.youtube.com/results?search_query=diagramme+effort+tranchant+moment+fl%C3%A9chissant+rdm)
- [YouTube — poutre sur deux appuis avec charge répartie, exercice corrigé](https://www.youtube.com/results?search_query=poutre+deux+appuis+charge+r%C3%A9partie+moment+fl%C3%A9chissant+exercice)
- [YouTube — relation entre effort tranchant et moment fléchissant](https://www.youtube.com/results?search_query=relation+effort+tranchant+moment+fl%C3%A9chissant+d%C3%A9riv%C3%A9e)
- [ArcelorMittal — caractéristiques des profilés IPE](https://orangebook.arcelormittal.com/fr/node/6)
- [Stad — dimensions et masses des profilés IPE](https://www.stad.fr/types-profils-ipe)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
