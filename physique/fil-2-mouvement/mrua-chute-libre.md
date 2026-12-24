---
id: Timmy-PHY-MVT-MCHU-001
titre: Mouvement rectiligne uniformément accéléré et chute libre
niveau: intermediaire
classe: Première
filiere: [lycée]
tags: [premiere, accélération, mouvement uniformément accéléré, chute libre, deuxième loi de Newton, profil trapézoïdal]
metiers: [Automatisme, Programmation machine-outil, Conception mécanique et calcul]
ordre: 3
resume: Une vis qui tombe ou un axe de machine qui démarre gagne la même vitesse à chaque seconde. On dit que le mouvement est uniformément accéléré. Trois relations donnent alors la vitesse, la position et la distance d'arrêt ; elles servent à calculer une chute, un freinage ou la durée d'un déplacement de machine.
---

> **Fil rouge 2 (mouvement)** · **Vient de** : [vitesse instantanée et vecteur vitesse](mouvement-vitesse-instantanee.md) (2nde) · outil mathématique : [la dérivée, vitesse d'une fonction](../../mathematiques/fil-1-linearite/derivation-vitesse.md) (même classe) · **Sert à** : [mouvement dans le champ de pesanteur et sur un plan incliné](mouvement-parabolique-plan-incline.md) (Tle), [cinématique du point et du solide](cinematique-point-solide.md) (BUT)

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · « Mouvement et interactions », partie « Mouvement d'un système » : vecteur variation de vitesse et somme des forces ; l'accélération est étudiée en terminale générale, ce cours l'emploie en avance

**À la fin de ce cours, vous saurez :**

- calculer une vitesse et une distance quand l'accélération est constante (exercice 1) ;
- étudier la chute libre d'un objet (exercices 2 et 4) ;
- calculer une distance d'arrêt et la force de freinage nécessaire (exercice 5) ;
- calculer la durée du déplacement d'un axe de machine et choisir son accélération (exercices 3, 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

Lâchez une gomme : elle part de l'arrêt, puis va de plus en plus vite. Un axe de machine qui démarre fait la même chose, à l'horizontale.

**Place dans les programmes.** Dans la voie générale, la Première étudie la variation du vecteur vitesse et la forme approchée de la deuxième loi de Newton. L'accélération vient en Terminale : ce cours l'emploie en avance.

En STI2D (sciences et technologies de l'industrie et du développement durable), elle est étudiée dès la Première, comme dérivée de la vitesse par rapport au temps.

## Une vitesse qui varie régulièrement

<!-- zone-niveau acceleration : 3ème → Première -->
::: niveau 3ème
Au collège, on distingue les mouvements **uniformes**, où la valeur de la vitesse reste la même, et ceux où la vitesse **varie**. Ici, un objet se déplace **en ligne droite**. Sa vitesse augmente, ou diminue, **de la même quantité à chaque seconde**.

Exemple du cours : un axe de machine part de l'arrêt et atteint 1 m/s en 0,2 s, régulièrement. Au bout de 0,1 s, il roule à 0,5 m/s ; au bout de 0,2 s, à 1 m/s. La vitesse est proportionnelle à la durée écoulée. À ce rythme, l'axe gagnerait $1 \div 0{,}2 = 5$ m/s en une seconde.

Ce gain de vitesse en une seconde s'appelle l'**accélération**, notée $a$. On divise le gain de vitesse par la durée : $a = 1 \div 0{,}2 = 5$ mètres par seconde, par seconde, ce que l'on écrit 5 m/s². Ce n'est pas une vitesse : l'axe ne va pas à 5 m/s, il gagne 5 m/s à chaque seconde.

Quand l'accélération garde la même valeur, le mouvement est **uniformément accéléré**. Si la vitesse diminue, il est **uniformément ralenti**. Par exemple, l'axe qui freine de 1 m/s jusqu'à l'arrêt en 0,2 s perd 5 m/s à chaque seconde. L'accélération n'est pas au programme de 3e : on l'étudie au lycée.
:::

::: niveau Seconde
En Seconde, on a vu que le vecteur vitesse d'un système peut varier, en valeur ou en direction. Ici, le système est modélisé par un point qui se déplace **en ligne droite**. La valeur de sa vitesse augmente, ou diminue, **de la même quantité pendant chaque seconde**.

Exemple du cours : un axe de machine passe de 0 à 1 m/s en 0,2 s. On le regarde toutes les 0,1 s. Le vecteur variation de vitesse $\Delta\vec{v}$ est toujours le même : dans le sens du mouvement, de valeur 0,5 m/s. On divise la variation de vitesse par la durée :

$$a = \frac{\Delta v}{\Delta t} = \frac{0{,}5}{0{,}1} = 5 \text{ m/s}^2$$

Cette grandeur s'appelle l'**accélération** ; elle s'exprime en mètres par seconde, par seconde (m/s²). Elle n'est pas au programme de Seconde : ce cours de Première l'emploie en avance. Quand $a$ garde la même valeur, le mouvement est dit **rectiligne uniformément accéléré**, ou **uniformément ralenti** si la vitesse diminue.
:::

::: niveau Première
En Seconde, on a vu que le vecteur vitesse d'un système peut varier, en valeur ou en direction. Ici, le système est modélisé par un point qui se déplace **en ligne droite**. Sa vitesse augmente, ou diminue, **de la même quantité pendant chaque seconde**.

On appelle **accélération** la variation de vitesse par unité de temps :

$$a = \frac{\Delta v}{\Delta t}$$

Elle s'exprime en mètres par seconde, par seconde, notés m/s². Une accélération de 5 m/s² signifie que la vitesse gagne 5 m/s à chaque seconde.

Quand $a$ garde la même valeur pendant tout le mouvement, celui-ci est dit **rectiligne uniformément accéléré**. Si la vitesse diminue, on dit aussi **uniformément ralenti**.
:::

::: facile
La vitesse d'un objet change.
L'**accélération** dit de combien elle change en 1 seconde.
Elle se mesure en m/s² (mètres par seconde, par seconde).
Parfois, l'accélération reste la même.
On dit alors que le mouvement est **uniformément accéléré**.
:::

## Pourquoi l'accélération reste constante : la deuxième loi de Newton

<!-- zone-niveau deuxieme-loi : 3ème → Première -->
::: niveau 3ème
Au collège, chaque action exercée sur un objet est modélisée par une **force**, qui a une direction, un sens et une valeur en newtons (N). Si les forces se compensent, la vitesse ne change pas ; sinon, elle change. Cette règle sera énoncée en Seconde sous le nom de principe d'inertie.

Isaac Newton a précisé l'idée dans sa **deuxième loi**. Plus la force non compensée est grande, plus la vitesse change vite. Plus la masse est grande, moins elle change vite.

Exemple du cours (exercice 6) : une vis à billes, une vis de précision qui entraîne un chariot, pousse 40 kg avec 200 N. Rien ne compense cette poussée. Le chariot gagne $200 \div 40 = 5$ m/s à chaque seconde. Si la force reste la même, ce gain aussi : le mouvement est uniformément accéléré. Ce calcul est vu en Première.
:::

::: niveau Seconde
Le [principe d'inertie](../fil-1-forces-equilibre/principe-inertie-forces.md) est vu en Seconde. Si les forces qui s'exercent sur un système se compensent, son vecteur vitesse reste constant. Si le vecteur vitesse varie, la somme des forces n'est pas nulle.

La [deuxième loi de Newton](../fil-1-forces-equilibre/lois-newton-equilibre.md), étudiée en Première, va plus loin. Elle relie la somme des forces, la masse $m$ et la variation du vecteur vitesse $\Delta\vec{v}$ entre deux instants voisins :

$$\sum \vec{F} \approx m \, \frac{\Delta \vec{v}}{\Delta t}$$

Si la somme des forces est **constante** et dirigée selon la trajectoire, la vitesse varie de la même quantité à chaque seconde. Exemple du cours (exercice 6) : un chariot de 40 kg reçoit une poussée de 200 N que rien ne compense. Sa vitesse augmente de $200 \div 40 = 5$ m/s à chaque seconde.
:::

::: niveau Première
La [deuxième loi de Newton](../fil-1-forces-equilibre/lois-newton-equilibre.md), dans sa forme approchée vue en Première, relie la somme des forces à la variation du vecteur vitesse :

$$\sum \vec{F} \approx m \, \frac{\Delta \vec{v}}{\Delta t}$$

Si la somme des forces est **constante** et dirigée selon la trajectoire, la variation de vitesse par seconde est constante. Le mouvement est alors uniformément accéléré. C'est le cas d'un chariot de machine poussé par une force constante, quand on néglige les frottements.
:::

::: facile
La **2e loi de Newton** relie les forces et la vitesse.
Les forces restent les mêmes.
Alors la vitesse change de la même quantité chaque seconde.
L'accélération reste la même.
:::

## La chute libre

<!-- zone-niveau chute-libre : 3ème → Première -->
::: niveau 3ème
Un objet qui tombe est soumis à son **poids**, l'action à distance de la Terre, de valeur $P = m \times g$, avec $g \approx 9{,}81$ N/kg en France. Si l'objet est compact et tombe de faible hauteur, l'air ne le freine presque pas. Le poids est alors la seule action qui compte : c'est la **chute libre**.

La vitesse augmente de ≈ 9,81 m/s à chaque seconde.

Exemple du cours (exercice 2) : une pièce de 200 g tombe d'un établi haut de 0,80 m, sans vitesse au départ. Au bout de 0,1 s, elle va à 0,981 m/s ; au bout de 0,2 s, à 1,962 m/s. Elle touche le sol après ≈ 0,40 s, à ≈ 3,96 m/s.

Le nombre 9,81 sert donc deux fois : pour le poids (N/kg) et pour la vitesse gagnée par seconde (m/s²).

Ce gain de vitesse ne dépend pas de la masse. Une pièce de 2 kg a un poids dix fois plus grand, 19,62 N au lieu de 1,962 N. Mais elle est aussi dix fois plus difficile à mettre en mouvement : elle tombe exactement comme la pièce de 200 g.

Dans le vide, **tous les objets tombent de la même façon**.
:::

::: niveau Seconde
Un système est en **chute libre** lorsqu'il n'est soumis qu'à son poids $\vec{P} = m \, \vec{g}$, vertical et vers le bas, avec $g \approx 9{,}81$ N/kg. C'est presque le cas d'un objet compact qui tombe de faible hauteur : les frottements de l'air sont négligeables devant le poids. Rien ne compense le poids : d'après le principe d'inertie, le vecteur vitesse varie.

Exemple du cours (exercice 2) : une pièce de 200 g tombe d'un établi haut de 0,80 m, sans vitesse initiale. Sur la chronophotographie, on relève sa position toutes les 0,1 s. Elle parcourt ≈ 0,049 m, puis ≈ 0,147 m, ≈ 0,245 m et ≈ 0,343 m : le mouvement est rectiligne et accéléré.

La deuxième loi de Newton, vue en Première, précise que la vitesse gagne ≈ 9,81 m/s à chaque seconde, **quelle que soit la masse**. Une pièce de 2 kg et la pièce de 200 g, lâchées ensemble de la même hauteur, touchent le sol en même temps.
:::

::: niveau Première
Un objet est en **chute libre** lorsqu'il n'est soumis qu'à son poids. C'est presque le cas d'un objet compact qui tombe de faible hauteur : les frottements de l'air sont négligeables devant le poids. La deuxième loi de Newton s'écrit alors :

$$m \, \vec{g} \approx m \, \frac{\Delta \vec{v}}{\Delta t}$$

On divise les deux membres par la masse, qui n'est pas nulle. L'accélération vaut donc $g$, soit environ 9,81 m/s² : la masse a disparu. Dans le vide, **tous les objets tombent avec la même accélération**. Une vis et un carter lâchés ensemble de la même hauteur touchent le sol en même temps, tant que l'air ne les freine pas.
:::

::: facile
Un objet tombe.
Seul son poids agit sur lui.
C'est la **chute libre**.
Son accélération vaut environ 9,81 m/s².
Dans le vide, tous les objets tombent de la même façon.
:::

## Le profil trapézoïdal d'un axe de machine

<!-- zone-niveau profil-trapezoidal : 3ème → Première -->
::: niveau 3ème
Sur une machine à commande numérique, un ordinateur commande les déplacements. Un **axe**, le chariot qui porte la pièce ou l'outil, se déplace en trois phases. Exemple de la figure ci-dessous :

1. il démarre et sa vitesse augmente régulièrement, de 0 à 1 m/s en 0,2 s ;
2. il garde la vitesse de travail, 1 m/s, pendant 0,3 s : le mouvement est uniforme, et la relation $d = v \times \Delta t$ donne $1 \times 0{,}3 = 0{,}3$ m ;
3. sa vitesse diminue régulièrement, de 1 m/s à l'arrêt en 0,2 s.

Le graphique de la vitesse a la forme d'un **trapèze** : une montée, un palier, une descente. Pendant la montée et la descente, la vitesse varie, et $d = v \times \Delta t$ ne s'applique plus. La distance est alors l'aire sous le graphique, comme ce cours de Première le montre. Chaque triangle donne $0{,}2 \times 1 \div 2 = 0{,}1$ m, soit $0{,}1 + 0{,}3 + 0{,}1 = 0{,}5$ m en tout.
:::

::: niveau Seconde
Le déplacement d'un **axe** de machine à commande numérique, un chariot commandé par ordinateur, enchaîne trois mouvements rectilignes. La vitesse augmente régulièrement jusqu'à la vitesse de travail ; elle reste constante pendant un **palier**, où le mouvement est uniforme ; puis elle diminue régulièrement jusqu'à l'arrêt.

Sur la figure, la vitesse monte de 0 à 1 m/s en 0,2 s. Elle reste à 1 m/s pendant 0,3 s, puis redescend à 0 en 0,2 s.

Sur chaque phase, la vitesse est une fonction affine du temps. Son graphe est formé de trois segments : c'est un **trapèze**. Pendant le palier, l'axe parcourt $1 \times 0{,}3 = 0{,}3$ m. Ce cours de Première montre que la distance totale, 0,5 m, est l'aire de ce trapèze.
:::

::: niveau Première
Un **axe** de machine à commande numérique est un chariot dont un ordinateur commande le déplacement. Il se déplace en trois phases : une accélération constante jusqu'à la vitesse de travail, un **palier** à vitesse constante, puis une décélération constante jusqu'à l'arrêt. Le graphe de la vitesse en fonction du temps a la forme d'un **trapèze**.
:::

![Profil trapézoïdal d'un axe : la vitesse monte en 0,2 s jusqu'à 1 m/s, reste constante 0,3 s, puis redescend en 0,2 s ; la position décrit un arc de parabole, une droite, puis un arc de parabole jusqu'à 0,5 m](img/mru-trapeze.svg)

Le schéma suivant relie les idées de cette partie.

```mermaid
flowchart TB
    F["Somme des forces<br/>constante"] --> A["Accélération<br/>constante"]
    A --> V["v(t) : une droite"]
    A --> X["x(t) : une parabole"]
    V --> D["Distance = aire<br/>sous v(t)"]
    A --> C["Cas particulier :<br/>chute libre, a = g"]
```

> **À retenir** : un mouvement rectiligne est uniformément accéléré lorsque la vitesse varie de la même quantité à chaque seconde. Le graphe de la vitesse est une droite, celui de la position un arc de parabole. La chute libre en est un exemple, avec une accélération égale à $g$, la même pour tous les objets.

::: facile
Un axe de machine bouge en 3 phases.
1. Il accélère.
2. Il garde la même vitesse.
3. Il ralentit jusqu'à l'arrêt.
Le graphique de la vitesse a la forme d'un **trapèze**.
:::

# Les formules

**Les conventions.** Le système se déplace sur une droite, l'axe $(Ox)$, orienté dans le sens du mouvement initial. À l'instant $t = 0$, il est en $x_0$ avec la vitesse $v_0$. L'accélération $a$ est constante : positive si la vitesse augmente, négative pendant un freinage.

## La vitesse

La vitesse gagne $a$ à chaque seconde :

$$v(t) = v_0 + a \, t$$

- $v(t)$ est la vitesse à l'instant $t$, en m/s ;
- $v_0$ est la vitesse au départ, en m/s ;
- $a$ est l'accélération, en m/s², et $t$ la durée écoulée, en s.

Par exemple, un chariot lancé à 0,4 m/s, avec une accélération de 2 m/s², roule après 1 s à $0{,}4 + 2 \times 1 = 2{,}4$ m/s.

::: demonstration La vitesse est une fonction affine du temps

**Données.** Un mouvement rectiligne d'accélération constante $a$. À l'instant 0, la vitesse vaut $v_0$.

**On cherche.** La vitesse $v(t)$ à un instant $t$ positif.

**Raisonnement.** Démonstration directe : on écrit la définition de l'accélération entre l'instant 0 et l'instant $t$, puis on isole la vitesse.

:::: calcul Isoler la vitesse
- [3] Entre 0 et $t$, la vitesse varie de $v(t) - v_0$, et la durée vaut $t$ :

  $$a = \frac{\Delta v}{\Delta t} = \frac{v(t) - v_0}{t}$$

- [4] On multiplie les deux membres par $t$, qui n'est pas nul :

  $$v(t) - v_0 = a \, t$$

- [4] On ajoute $v_0$ aux deux membres. À l'instant 0, la formule donne bien $v_0$.
- [1] Résultat :

  $$v(t) = v_0 + a \, t$$

::::

**Conclusion.** La vitesse, en m/s, est une fonction affine du temps. Son graphe est une droite de coefficient directeur $a$ et d'ordonnée à l'origine $v_0$.

**Source.** [T. Pardoen, *LEPL1201, cours 1 : Cinématique*, université catholique de Louvain, 2024-2025, page 52](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours1-cinematique.pdf)

:::

## La position

La distance parcourue est l'**aire sous la droite** de la vitesse. On obtient :

$$x(t) = x_0 + v_0 \, t + \frac{1}{2} \, a \, t^2$$

- $x(t)$ est la position à l'instant $t$, en m ;
- $x_0$ est la position au départ, en m.

**Ce que cela représente.**

- **Données.** Sur le dessin, $v_0 = 0{,}4$ m/s, $a = 2$ m/s² et $t = 1$ s.
- **Méthode.** On ajoute un rectangle, $v_0 \, t = 0{,}4 \times 1 = 0{,}4$ m, et un triangle, $a \, t^2 / 2 = 2 \times 1^2 / 2 = 1$ m.
- **Résultat.** $x - x_0 = 0{,}4 + 1 = 1{,}4$ m.
- **Interprétation.** Le rectangle est la distance parcourue sans accélérer ; le triangle est ce que l'accélération ajoute.

![Vitesse v(t) = 0,4 + 2 t pendant 1 s : l'aire sous la droite vaut 1,4 m, somme d'un rectangle de 0,4 m (terme v0 t) et d'un triangle de 1,0 m (terme a t² / 2)](img/mru-aire.svg)

::: demonstration La position par l'aire, puis par la dérivée

**Données.** La vitesse vaut $v(t) = v_0 + a \, t$, avec $a$ constante. À l'instant 0, la position vaut $x_0$.

**On cherche.** La position $x(t)$.

**Raisonnement.** Démonstration directe : on trouve la formule avec une aire, dans le cas où $v_0$ et $a$ sont positives. On la contrôle ensuite par la [dérivée](../../mathematiques/fil-1-linearite/derivation-vitesse.md), et ce contrôle vaut pour tous les signes.

**Étape 1, découper la durée.** Pendant une durée très courte, la vitesse change à peine. La distance parcourue est la vitesse multipliée par cette durée : c'est l'aire d'un rectangle très fin. La somme des rectangles s'approche de l'aire sous la droite quand on raccourcit les durées. On admet ce passage à la limite, étudié en Terminale avec les intégrales.

**Étape 2, calculer l'aire puis dériver.**

:::: calcul L'aire sous la droite et son contrôle
- [3] Le rectangle a pour côtés $t$ et $v_0$. Le triangle a pour base $t$ et pour hauteur $a \, t$ :

  $$x(t) - x_0 = v_0 \times t + \frac{t \times a \, t}{2}$$

- [2] On ajoute $x_0$ aux deux membres :

  $$x(t) = x_0 + v_0 \, t + \frac{1}{2} \, a \, t^2$$

- [3] On dérive pour contrôler, car la vitesse est la dérivée de la position. La dérivée de $t \mapsto t^2$ est $t \mapsto 2 \, t$ :

  $$x'(t) = 0 + v_0 + \frac{1}{2} \, a \times 2 \, t$$

- [4] On simplifie par 2 : $x'(t) = v_0 + a \, t$, c'est bien $v(t)$. De plus, $x(0) = x_0$.
- [1] La fonction trouvée a la bonne dérivée et la bonne valeur de départ : c'est la position cherchée.

::::

**Conclusion.** La position, en mètres, est une [fonction du second degré](../../mathematiques/fil-1-linearite/polynomes-second-degre.md) du temps. Son graphe est un arc de parabole. Deux fonctions de même dérivée et de même valeur au départ sont égales : on l'admet en Première.

**Source.** [G. Meylan, *Physique générale I, cours de la semaine 2*, École polytechnique fédérale de Lausanne (EPFL), 2008, pages 29, 31 et 32](https://documents.epfl.ch/groups/l/la/lastro-unit/www/PhysGenI/cours/physmathf02large.pdf)

:::

## La relation sans le temps

Quand l'énoncé donne une distance et pas de durée, on relie directement les vitesses à la distance :

$$v^2 - v_0^2 = 2 \, a \, (x - x_0)$$

On note souvent $\Delta x = x - x_0$ le déplacement. Tant que le mobile ne fait pas demi-tour, c'est la distance parcourue.

Par exemple, un chariot part de l'arrêt et accélère à 2 m/s² sur 1 m. Alors $v^2 = 2 \times 2 \times 1 = 4$, donc $v = 2$ m/s.

**Ce que cela représente.**

- **Données.** Un mobile à la vitesse $v_0$ freine jusqu'à l'arrêt, avec une décélération de valeur $|a|$.
- **Méthode.** On remplace $v$ par 0 et on isole le déplacement : $\Delta x = v_0^2 / (2 \, |a|)$.
- **Résultat.** À $v_0 = 1$ m/s et $|a| = 5$ m/s², $\Delta x = 1^2 / (2 \times 5) = 0{,}1$ m.
- **Interprétation.** La distance d'arrêt suit le carré de la vitesse : à vitesse double, il faut 4 fois plus de distance.

::: demonstration Faire disparaître le temps

**Données.** $v = v_0 + a \, t$ et $x - x_0 = v_0 \, t + \frac{1}{2} \, a \, t^2$.

**On cherche.** Une relation entre $v$, $v_0$, $a$ et $x - x_0$, sans $t$.

**Raisonnement.** Démonstration directe : on élève la vitesse au carré, puis on reconnaît le déplacement.

:::: calcul Du carré de la vitesse au déplacement
- [3] On développe avec l'identité remarquable $(A + B)^2 = A^2 + 2 \, A \, B + B^2$ :

  $$v^2 = (v_0 + a \, t)^2 = v_0^2 + 2 \, v_0 \, a \, t + a^2 \, t^2$$

- [4] On retranche $v_0^2$, puis on met $2 \, a$ en facteur :

  $$v^2 - v_0^2 = 2 \, a \left( v_0 \, t + \frac{1}{2} \, a \, t^2 \right)$$

- [4] La parenthèse est exactement le déplacement $x - x_0$.
- [1] Résultat :

  $$v^2 - v_0^2 = 2 \, a \, (x - x_0)$$

::::

**Conclusion.** La relation est vraie à chaque instant, quel que soit le signe de $a$. Ses deux membres sont en m²/s². Multipliée par $m / 2$, elle devient le théorème de l'énergie cinétique pour une force constante : $\frac{1}{2} \, m \, v^2 - \frac{1}{2} \, m \, v_0^2 = F \, \Delta x$.

**Source.** [G. Meylan, *Physique générale I, cours de la semaine 2*, École polytechnique fédérale de Lausanne (EPFL), 2008, page 29](https://documents.epfl.ch/groups/l/la/lastro-unit/www/PhysGenI/cours/physmathf02large.pdf), pour les deux relations de départ. [*IEPR1011, formulaire*, université catholique de Louvain](https://perso.uclouvain.be/vincent.legat/documents/iepr1011/iepr1011-formulaire.pdf), pour la même relation écrite avec l'énergie cinétique.

:::

## La chute sans vitesse initiale

Un objet est lâché, sans être lancé, d'une hauteur $h$. En chute libre, la durée de la chute et la vitesse au sol valent :

$$t = \sqrt{\frac{2 \, h}{g}} \qquad v = \sqrt{2 \, g \, h}$$

- $h$ est la hauteur de chute, en m ;
- $g \approx 9{,}81$ m/s² est l'accélération de la chute.

Par exemple, pour $h = 1$ m, $t = \sqrt{2 / 9{,}81} \approx 0{,}45$ s et $v = \sqrt{2 \times 9{,}81} \approx 4{,}4$ m/s.

::: demonstration De la deuxième loi de Newton à la vitesse au sol

**Données.** Un objet de masse $m$ est lâché sans vitesse initiale d'une hauteur $h$. Seul son poids agit. L'axe $(Ox)$ est vertical, orienté vers le bas, et son origine est le point de départ : $x_0 = 0$ et $v_0 = 0$.

**On cherche.** L'accélération, la durée $t$ de la chute et la vitesse $v$ au sol.

**Raisonnement.** Démonstration directe : la deuxième loi de Newton donne l'accélération, puis les relations du mouvement uniformément accéléré donnent la durée et la vitesse.

**Étape 1, l'accélération.** La somme des forces est le poids $m \, \vec{g}$. Sur l'axe orienté vers le bas, la [deuxième loi de Newton](../fil-1-forces-equilibre/lois-newton-equilibre.md) s'écrit :

$$m \, g = m \, a$$

On divise par $m$, qui n'est pas nulle : $a = g$. L'accélération est constante et ne dépend pas de la masse.

**Étape 2, la durée.** L'objet touche le sol quand $x = h$. Avec $x_0 = 0$ et $v_0 = 0$ :

$$h = \frac{1}{2} \, g \, t^2$$

On multiplie par 2, on divise par $g$, puis on prend la racine carrée ; la durée est positive :

$$t = \sqrt{\frac{2 \, h}{g}}$$

**Étape 3, la vitesse.** La relation sans le temps donne $v^2 = 2 \, g \, h$. La vitesse est positive, car l'axe est orienté vers le bas :

$$v = \sqrt{2 \, g \, h}$$

**Conclusion.** Avec $h$ en m et $g$ en m/s², la durée est en s et la vitesse en m/s. Aucune des deux ne dépend de la masse.

**Source.** [T. Pardoen, *LEPL1201, cours 1 : Cinématique*, université catholique de Louvain, 2024-2025, pages 65 et 66, « La chute libre »](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours1-cinematique.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $a$ | accélération, en m/s² | axe de machine : 5 m/s² |
| $v_0$ | vitesse à l'instant initial, en m/s | axe lancé à 1 m/s |
| $v(t)$ | vitesse à l'instant $t$, en m/s | vitesse de travail atteinte |
| $x(t)$ | position à l'instant $t$, en m | distance parcourue si $x_0 = 0$ |
| $\Delta x$ | déplacement $x - x_0$, en m | distance d'arrêt d'urgence |
| $g$ | accélération de la chute libre, en m/s² | 9,81 m/s² en France |
| $h$ | hauteur de chute, en m | établi : 0,80 m |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    V["Vitesse instantanée,<br/>vecteur vitesse (2nde)"] --> M["Mouvement<br/>uniformément accéléré (1ère)"]
    N["Deuxième loi<br/>de Newton (1ère)"] --> M
    D["Dérivée<br/>(mathématiques, 1ère)"] --> M
    M --> P["Mouvement parabolique,<br/>plan incliné (Tle)"]
    M --> C["Cinématique<br/>(BUT)"]
    click V href "mouvement-vitesse-instantanee.md"
    click N href "../fil-1-forces-equilibre/lois-newton-equilibre.md"
    click D href "../../mathematiques/fil-1-linearite/derivation-vitesse.md"
    click P href "mouvement-parabolique-plan-incline.md"
    click C href "cinematique-point-solide.md"
```

En Seconde, on [estimait la vitesse instantanée](mouvement-vitesse-instantanee.md) et l'on repérait une variation du vecteur vitesse. Ici, cette variation est **régulière**, et trois relations suffisent à décrire tout le mouvement. La [deuxième loi de Newton](../fil-1-forces-equilibre/lois-newton-equilibre.md) explique pourquoi : une somme de forces constante produit une accélération constante.

En Terminale, on combinera un mouvement uniforme et un mouvement uniformément accéléré, sur deux axes perpendiculaires. On décrira ainsi le [mouvement parabolique](mouvement-parabolique-plan-incline.md) d'un projectile. Au BUT, la [cinématique](cinematique-point-solide.md) étendra ces relations au solide et aux lois de mouvement des machines.

# Exemple travaillé

**Arrêt d'urgence d'un axe de machine.** Un axe se déplace à 1 m/s. Au signal d'arrêt d'urgence, il décélère à 5 m/s². On néglige le temps de réaction de la commande. Quelle distance parcourt-il encore avant de s'arrêter, et en combien de temps ?

**Étape 1, relever les données.** On oriente l'axe $(Ox)$ dans le sens du mouvement. La vitesse diminue, donc l'accélération est **négative** :

$$v_0 = 1 \text{ m/s} \qquad v = 0 \qquad a = -5 \text{ m/s}^2$$

**Étape 2, choisir la relation.** On cherche une distance, et la durée n'est pas donnée : on utilise la relation sans le temps.

$$v^2 - v_0^2 = 2 \, a \, \Delta x$$

**Étape 3, calculer la distance d'arrêt.** On divise les deux membres par $2 \, a$, non nul :

$$\Delta x = \frac{v^2 - v_0^2}{2 \, a}$$

Application numérique :

$$\Delta x = \frac{0 - 1^2}{2 \times (-5)} = \frac{-1}{-10} = 0{,}1 \text{ m}$$

**Étape 4, calculer la durée.** On isole $t$ dans $v = v_0 + a \, t$ :

$$t = \frac{v - v_0}{a} = \frac{0 - 1}{-5} = 0{,}2 \text{ s}$$

**Étape 5, contrôler.** L'aire du triangle sous la courbe de vitesse redonne la distance :

$$\frac{1}{2} \times 0{,}2 \times 1 = 0{,}1 \text{ m}$$

L'axe s'arrête en 10 cm et en 0,2 s. Sur une vraie machine, il faut ajouter la distance parcourue pendant le temps de réaction de la commande : à 1 m/s, 0,05 s de retard ajoute 5 cm.

![Arrêt d'urgence : la vitesse passe de 1 m/s à 0 en 0,2 s, avec une pente de −5 m/s² ; l'aire du triangle sous la droite vaut 0,1 m, la distance d'arrêt](img/mru-graphe-ex.svg)

**Sur le graphe.**

- **Droite bleue.** La vitesse décroît en ligne droite, de 1 m/s à 0, avec une pente de −5 m/s² : c'est la décélération constante.
- **Aire orange.** Le triangle sous la droite a une aire de 0,1 m.
- **Interprétation.** L'aire confirme, par une autre méthode, la distance d'arrêt obtenue avec la relation sans le temps.

# Pièges classiques

> **Piège classique** : oublier le signe de l'accélération pendant un freinage. **Copie fautive :** « l'axe freine à 5 m/s², donc après 0,1 s $v = 1 + 5 \times 0{,}1 = 1{,}5$ m/s ». **Diagnostic :** la vitesse augmente, alors que l'axe freine. **Correction :** l'axe $(Ox)$ suit le mouvement, donc $a = -5$ m/s² et $v = 1 - 5 \times 0{,}1 = 0{,}5$ m/s.

> **Piège n°2** : confondre accélération et vitesse. **Copie fautive :** « l'accélération vaut 5 m/s², donc l'axe roule à 5 m/s ». **Diagnostic :** l'unité m/s² n'est pas celle d'une vitesse. **Correction :** la vitesse gagne 5 m/s **à chaque seconde**. Après 0,2 s de démarrage, l'axe n'est qu'à $5 \times 0{,}2 = 1$ m/s.

> **Piège n°3** : écrire $d = v \times t$ quand la vitesse varie. **Copie fautive :** « l'axe atteint 1 m/s en 0,2 s, donc $d = 1 \times 0{,}2 = 0{,}2$ m ». **Diagnostic :** l'axe n'a roulé à 1 m/s qu'à la fin. **Correction :** l'aire du triangle donne $0{,}2 \times 1 / 2 = 0{,}1$ m. Il faut une [vitesse constante](mouvements-vitesse-moyenne.md) pour écrire $d = v \times t$.

> **Piège n°4** : croire que la distance d'arrêt double avec la vitesse. **Copie fautive :** « à 1 m/s, l'axe s'arrête en 0,1 m, donc à 2 m/s il s'arrête en 0,2 m ». **Diagnostic :** la distance dépend du **carré** de la vitesse. **Correction :** $\Delta x = 2^2 / (2 \times 5) = 0{,}4$ m, soit 4 fois plus.

> **Piège n°5** : croire qu'un objet lourd tombe plus vite. **Copie fautive :** « la pièce de 2 kg est 10 fois plus lourde, donc elle tombe 10 fois plus vite ». **Diagnostic :** elle est aussi 10 fois plus difficile à mettre en mouvement. **Correction :** en chute libre, l'accélération vaut $g$ pour les deux pièces.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Un chariot qui démarre

**Difficulté : 1/5**

**Énoncé.** Un chariot de transfert part de l'arrêt avec une accélération constante de 0,8 m/s², en ligne droite.

1. Calculer sa vitesse au bout de 3 s.
2. Calculer la distance parcourue pendant ces 3 s.

**Solution**

1. **Vitesse.** $v = v_0 + a\,t = 0 + 0{,}8 \times 3 = 2{,}4$ m/s.
2. **Distance.** $x = a\,t^2 / 2 = 0{,}8 \times 3^2 / 2 = 3{,}6$ m.

::: demonstration

**Données.** $v_0 = 0$ ; $a = 0{,}8$ m/s² ; $t = 3$ s ; $x_0 = 0$.

**On cherche.** La vitesse et la distance au bout de 3 s.

**Raisonnement.** Démonstration directe : on applique les relations du mouvement uniformément accéléré avec $v_0 = 0$ et $x_0 = 0$.

**Étape 1, les relations.** Avec $v_0 = 0$ et $x_0 = 0$, il reste :

$$v = a\,t \qquad x = \frac{1}{2}\,a\,t^2$$

**Étape 2, application numérique.** La vitesse, puis la distance :

$$v = 0{,}8 \times 3 = 2{,}4 \text{ m/s} \qquad x = \frac{1}{2} \times 0{,}8 \times 3^2 = 3{,}6 \text{ m}$$

**Conclusion.** Au bout de 3 s, le chariot roule à 2,4 m/s et a parcouru 3,6 m.

:::

```python run
ACCELERATION = 0.8   # m/s²
DURATION_S = 3


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


speed = ACCELERATION * DURATION_S
distance = ACCELERATION * DURATION_S ** 2 / 2
print(f"v = {fr(speed)} m/s, x = {fr(distance)} m")
```

![Exercice 1 : vitesse du chariot v = 0,8 t ; droite de 0 à 2,4 m/s en 3 s ; l'aire du triangle sous la droite vaut 3,6 m](img/mru-demarrage.svg)

**Sur le graphe.**

- **Droite bleue.** La vitesse gagne 0,8 m/s chaque seconde : sa pente est l'accélération.
- **Aire bleue.** Le triangle de base 3 s et de hauteur 2,4 m/s a une aire de 3,6 m, la distance parcourue.
- **Interprétation.** Le chariot part de l'arrêt : la distance croît comme le carré du temps. En 6 s, il parcourrait quatre fois plus, 14,4 m.

## Exercice 2 — Une pièce tombe de l'établi

**Difficulté : 2/5**

Une pièce compacte de 200 g bascule du bord d'un établi haut de 0,80 m. Elle tombe verticalement, sans vitesse initiale. On néglige les frottements de l'air ; on prend $g = 9{,}81$ m/s².

1. Justifier que la pièce est en chute libre et que son mouvement est uniformément accéléré.
2. Calculer la vitesse de la pièce lorsqu'elle touche le sol.
3. Calculer la durée de la chute.
4. Une pièce de 2 kg tomberait-elle plus vite ?

**Solution**

1. La pièce n'est soumise qu'à son poids, force constante et verticale : c'est une chute libre. D'après la deuxième loi de Newton, son accélération est constante et vaut $g$.

2. On oriente l'axe vers le bas, avec $v_0 = 0$ et $\Delta x = 0{,}80$ m. La relation sans le temps donne :

   $$v = \sqrt{2 \, g \, \Delta x} = \sqrt{2 \times 9{,}81 \times 0{,}80} \approx 3{,}96 \text{ m/s}$$

3. D'après $v = g \, t$ :

   $$t = \frac{v}{g} = \frac{3{,}96}{9{,}81} \approx 0{,}40 \text{ s}$$

4. Non : la masse se simplifie dans la deuxième loi de Newton. Les deux pièces ont la même accélération $g$ et touchent le sol en même temps, à la même vitesse.

::: demonstration

**Données.** $v_0 = 0$ ; $\Delta x = 0{,}80$ m ; $g = 9{,}81$ m/s² ; frottements de l'air négligés ; axe vertical orienté vers le bas, dans le référentiel terrestre.

**On cherche.** La vitesse $v$ de la pièce au sol et la durée $t$ de la chute.

**Raisonnement.** Démonstration directe : des données au résultat, par la deuxième loi de Newton puis les relations du mouvement uniformément accéléré.

**Étape 1, accélération.** Seul le poids agit ; sur l'axe orienté vers le bas, la deuxième loi de Newton donne :

$$m \, g = m \, a$$

On divise les deux membres par la masse $m$, non nulle : $a = g$.

**Étape 2, vitesse au sol.** On écrit la relation sans le temps, avec $v_0 = 0$ :

$$v^2 = 2 \, g \, \Delta x$$

La vitesse est positive : on prend la racine carrée des deux membres.

$$v = \sqrt{2 \, g \, \Delta x}$$

**Étape 3, durée.** Avec $v_0 = 0$, la vitesse vaut $v = g \, t$. On divise les deux membres par $g$ :

$$t = \frac{v}{g}$$

**Étape 4, application numérique.** La vitesse d'abord :

$$v = \sqrt{2 \times 9{,}81 \times 0{,}80} \approx 3{,}96 \text{ m/s}$$

Puis la durée :

$$t = \frac{3{,}96}{9{,}81} \approx 0{,}404 \text{ s}$$

**Contrôle par la position.** La distance parcourue en 0,404 s redonne la hauteur de l'établi :

$$\frac{1}{2} \times 9{,}81 \times 0{,}404^2 \approx 0{,}80 \text{ m}$$

**Conclusion.** $v \approx 3{,}96$ m/s et $t \approx 0{,}40$ s, quelle que soit la masse $m$, qui se simplifie.

:::

```python run
from math import sqrt

GRAVITY = 9.81          # m/s²
HEIGHT_M = 0.80


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


speed = sqrt(2 * GRAVITY * HEIGHT_M)
duration = speed / GRAVITY
print(f"au sol : {fr(speed)} m/s après {fr(duration, 3)} s")
print(f"contrôle : {fr(GRAVITY * duration ** 2 / 2)} m")
for step in range(5):
    time = 0.1 * step
    fallen = GRAVITY * time ** 2 / 2
    print(f"{fr(time, 1)} s : {fr(fallen, 3)} m, {fr(GRAVITY * time, 3)} m/s")
```

![Chute de la pièce : positions toutes les 0,1 s de plus en plus espacées ; la vitesse est une droite de pente 9,81 m/s² qui atteint ≈ 3,96 m/s à ≈ 0,40 s ; l'aire sous la droite vaut 0,8 m](img/mru-graphe-ex1.svg)

**Sur le graphe.**

- **À gauche.** Les positions relevées toutes les 0,1 s sont de plus en plus espacées : la pièce parcourt chaque intervalle plus vite que le précédent.
- **À droite.** La vitesse croît en ligne droite, avec une pente $g$ ; l'aire orange entre 0 et ≈ 0,40 s vaut 0,8 m.
- **Interprétation.** L'aire sous la courbe de vitesse redonne la hauteur de l'établi : le calcul est cohérent.

## Exercice 3 — Une course trop courte pour un palier

**Difficulté : 3/5**

Un axe doit parcourir 90 mm, de l'arrêt à l'arrêt. Il accélère et décélère à 3 m/s², et sa vitesse est limitée à 0,6 m/s. Le programmeur prévoit un profil trapézoïdal.

1. Calculer la distance nécessaire pour atteindre 0,6 m/s depuis l'arrêt.
2. La décélération est symétrique de l'accélération. L'axe peut-il atteindre 0,6 m/s et garder cette vitesse sur un palier ?
3. Sinon, quelle vitesse maximale atteint-il réellement, et combien de temps dure le déplacement ?

**Solution**

1. Avec la relation sans le temps :

   $$\Delta x = \frac{v^2}{2 \, a} = \frac{0{,}6^2}{2 \times 3} = 0{,}06 \text{ m} = 60 \text{ mm}$$

2. Il faut 60 mm pour accélérer et autant pour s'arrêter, soit 120 mm, plus que les 90 mm disponibles. Il n'y a **pas de palier** : le profil est un triangle, l'axe accélère sur la moitié de la course puis freine aussitôt.

3. L'axe accélère sur la moitié de la course, $L / 2 = 45$ mm :

   $$v_{\max} = \sqrt{2 \, a \, \frac{L}{2}} = \sqrt{2 \times 3 \times 0{,}045} \approx 0{,}52 \text{ m/s}$$

   Chaque phase dure $t_1 = v_{\max} / a \approx 0{,}52 / 3 \approx 0{,}173$ s ; le déplacement dure $t = 2 \, t_1 \approx 0{,}35$ s.

::: demonstration

**Données.** $v_0 = 0$ ; $v = 0{,}6$ m/s ; $a = 3$ m/s² ; course $L = 0{,}090$ m ; décélération de même valeur que l'accélération.

**On cherche.** S'il existe un palier ; sinon, la vitesse maximale atteinte $v_{\max}$ et la durée $t$ du déplacement.

**Raisonnement.** Démonstration directe : des données au résultat, par les relations du mouvement uniformément accéléré, puis comparaison avec la course.

**Étape 1, distance d'accélération.** On écrit la relation sans le temps, avec $v_0 = 0$ :

$$v^2 = 2 \, a \, \Delta x$$

On divise les deux membres par $2 \, a$ :

$$\Delta x = \frac{v^2}{2 \, a}$$

**Étape 2, condition pour un palier.** Le freinage prend la même distance que l'accélération. Un palier existe seulement si $2 \, \Delta x$ est plus petit que $L$.

**Étape 3, vitesse maximale sans palier.** L'axe accélère sur la moitié de la course, $L / 2$ :

$$v_{\max}^2 = 2 \, a \, \frac{L}{2} = a \, L$$

On prend la racine carrée des deux membres, la vitesse étant positive :

$$v_{\max} = \sqrt{a \, L}$$

**Étape 4, durée.** Pendant l'accélération, $v_{\max} = a \, t_1$, donc $t_1 = v_{\max} / a$. Le freinage dure autant :

$$t = 2 \, t_1 = \frac{2 \, \sqrt{a \, L}}{a} = 2 \, \sqrt{\frac{L}{a}}$$

**Étape 5, application numérique.** La distance d'accélération d'abord :

$$\Delta x = \frac{0{,}6^2}{2 \times 3} = 0{,}06 \text{ m}$$

Il faudrait 0,12 m, plus que $L = 0{,}090$ m : il n'y a pas de palier. On calcule donc :

$$v_{\max} = \sqrt{3 \times 0{,}090} \approx 0{,}520 \text{ m/s} \qquad t = 2 \, \sqrt{\frac{0{,}090}{3}} \approx 0{,}346 \text{ s}$$

**Contrôle par l'aire du triangle.** Elle doit redonner la course :

$$\frac{1}{2} \times 0{,}346 \times 0{,}520 \approx 0{,}090 \text{ m}$$

**Conclusion.** Profil triangulaire : $v_{\max} \approx 0{,}52$ m/s et $t \approx 0{,}35$ s.

:::

```python run
from math import sqrt

ACCELERATION = 3        # m/s²
SPEED_LIMIT = 0.6       # m/s
STROKE_M = 0.090


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


ramp = SPEED_LIMIT ** 2 / (2 * ACCELERATION)
print(f"atteindre 0,6 m/s : {fr(ramp * 1000, 0)} mm")
print(f"accélérer puis freiner : {fr(2 * ramp * 1000, 0)} mm")
if 2 * ramp > STROKE_M:
    top_speed = sqrt(ACCELERATION * STROKE_M)
    duration = 2 * top_speed / ACCELERATION
    print(f"pas de palier : {fr(top_speed)} m/s, {fr(duration)} s")
    print(f"aire du triangle : {fr(duration * top_speed * 500, 0)} mm")
```

![Course de 90 mm : monter à 0,6 m/s puis redescendre aussitôt (triangle gris en pointillés, sommet à 0,2 s, fin à 0,4 s) exigerait déjà 120 mm ; le profil réel est un triangle qui culmine à ≈ 0,52 m/s à ≈ 0,17 s et s'arrête à ≈ 0,35 s, d'aire 90 mm](img/mru-graphe-ex2.svg)

**Sur le graphe.**

- **Triangle gris.** C'est le plus court profil qui atteint la limite rouge, 0,6 m/s à 0,2 s, avant l'arrêt à 0,4 s. Son aire, 120 mm, dépasse déjà la course.
- **Triangle bleu.** C'est le profil réel : il culmine à ≈ 0,52 m/s, et son aire orange vaut 90 mm.
- **Interprétation.** Sur une course trop courte, l'axe n'atteint jamais sa vitesse limite : il accélère puis freine aussitôt.

## Exercice 4 — Un outil lâché d'une passerelle

**Difficulté : 3/5**

**Énoncé.** Un technicien laisse échapper une clé depuis la passerelle d'un pont roulant, à 5 m au-dessus du sol. La clé part sans vitesse initiale. On néglige l'action de l'air : la clé est en chute libre, avec $g = 9{,}81$ m/s².

1. Calculer la durée de la chute.
2. Calculer la vitesse de la clé quand elle touche le sol.
3. Le technicien crie « attention ! » au moment où la clé lui échappe. Un collègue, en bas, réagit 0,5 s plus tard. De quelle hauteur la clé est-elle déjà tombée ?

**Solution**

1. **Durée.** La relation $h = g\,t^2 / 2$ donne $t = \sqrt{2\,h / g} = \sqrt{10 / 9{,}81} \approx 1{,}01$ s.
2. **Vitesse.** $v = g\,t \approx 9{,}81 \times 1{,}01 \approx 9{,}9$ m/s, soit près de 36 km/h.
3. **Après 0,5 s.** $x = 9{,}81 \times 0{,}5^2 / 2 \approx 1{,}23$ m. La clé a encore les trois quarts de la hauteur à parcourir, mais elle va déjà à 4,9 m/s : il ne reste qu'environ 0,51 s au collègue.

::: demonstration

**Données.** $h = 5$ m ; $v_0 = 0$ ; $a = g = 9{,}81$ m/s² ; temps de réaction 0,5 s.

**On cherche.** La durée de la chute, la vitesse finale et la hauteur parcourue en 0,5 s.

**Raisonnement.** Démonstration directe : on oriente l'axe vers le bas et on applique les relations du mouvement uniformément accéléré avec $a = g$.

**Étape 1, la durée.** On isole $t$ dans $h = \frac{1}{2}\,g\,t^2$ ; la durée est positive :

$$t = \sqrt{\frac{2\,h}{g}}$$

**Étape 2, la vitesse.** Avec $v_0 = 0$, $v = g\,t$. La relation sans le temps donne la même vitesse :

$$v = g \, \sqrt{\frac{2\,h}{g}} = \sqrt{2\,g\,h}$$

**Étape 3, application numérique.** La durée et la vitesse :

$$t = \sqrt{\frac{2 \times 5}{9{,}81}} \approx 1{,}01 \text{ s} \qquad v = \sqrt{2 \times 9{,}81 \times 5} \approx 9{,}9 \text{ m/s}$$

Puis la hauteur parcourue en 0,5 s :

$$x = \frac{1}{2} \times 9{,}81 \times 0{,}5^2 \approx 1{,}23 \text{ m}$$

**Conclusion.** La clé tombe en 1,01 s environ et touche le sol à 9,9 m/s. En 0,5 s, elle a déjà parcouru environ 1,23 m.

:::

```python run
from math import sqrt

HEIGHT_M = 5
GRAVITY = 9.81          # m/s²
REACTION_S = 0.5


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


fall_time = sqrt(2 * HEIGHT_M / GRAVITY)
print(f"durée : {fr(fall_time)} s")
print(f"vitesse au sol : {fr(GRAVITY * fall_time, 1)} m/s")
fallen = GRAVITY * REACTION_S ** 2 / 2
print(f"hauteur parcourue en {fr(REACTION_S, 1)} s : {fr(fallen)} m")
```

![Exercice 4 : hauteur parcourue par la clé en chute libre, x = 4,905 t² ; parabole qui atteint 1,23 m à 0,5 s et 5 m à 1,01 s, quand la clé touche le sol à 9,9 m/s](img/mru-chute.svg)

**Sur le graphe.**

- **Courbe bleue.** La hauteur parcourue croît comme le carré du temps.
- **Point orange.** À 0,5 s, la clé n'a parcouru que 1,23 m, moins du quart des 5 m.
- **Point rouge.** Elle touche le sol à 1,01 s environ.
- **Interprétation.** Pendant la seconde moitié de la durée, la clé parcourt les trois quarts de la hauteur : le temps pour réagir est très court.

## Exercice 5 — Freiner un chariot sur une distance imposée

**Difficulté : 4/5**

**Énoncé.** Un chariot de 300 kg roule à 1,5 m/s sur un sol horizontal. Son frein exerce une force constante de 450 N, opposée au mouvement ; le poids et la réaction du sol se compensent, et l'on néglige les autres frottements.

1. Avec la deuxième loi de Newton, calculer l'accélération du chariot pendant le freinage.
2. Calculer la distance d'arrêt et la durée du freinage.
3. Une nouvelle consigne impose un arrêt en 0,5 m au plus. Quelle force de freinage minimale faut-il ?

**Solution**

1. **Accélération.** $a = -F / m = -450 / 300 = -1{,}5$ m/s².
2. **Arrêt.** $\Delta x = v_0^2 / (2\,|a|) = 2{,}25 / 3 = 0{,}75$ m, en $t = v_0 / |a| = 1{,}5 / 1{,}5 = 1$ s.
3. **Nouvelle consigne.** Il faut au moins $|a| = v_0^2 / (2 \times 0{,}5) = 2{,}25$ m/s², donc $F = 300 \times 2{,}25 = 675$ N.

::: demonstration

**Données.** $m = 300$ kg ; $v_0 = 1{,}5$ m/s ; $F = 450$ N opposée au mouvement ; distance imposée 0,5 m.

**On cherche.** L'accélération, la distance et la durée d'arrêt, puis la force nécessaire.

**Raisonnement.** Démonstration directe : la deuxième loi donne une accélération constante ; on applique ensuite les relations du mouvement uniformément accéléré.

**Étape 1, l'accélération.** Sur l'axe du mouvement, la seule force non compensée vaut $-F$. La deuxième loi de Newton donne $-F = m\,a$, puis :

$$a = \frac{-F}{m}$$

**Étape 2, la distance et la durée d'arrêt.** On prend $v = 0$ dans $v^2 - v_0^2 = 2\,a\,\Delta x$ et dans $v = v_0 + a\,t$ :

$$\Delta x = \frac{-v_0^2}{2\,a} \qquad t = \frac{-v_0}{a}$$

**Étape 3, la force pour une distance imposée.** On remplace $a$ par $-F / m$ dans la distance, puis on isole $F$ :

$$F = \frac{m\,v_0^2}{2\,\Delta x}$$

**Étape 4, application numérique.** L'accélération d'abord :

$$a = \frac{-450}{300} = -1{,}5 \text{ m/s}^2$$

La distance et la durée d'arrêt :

$$\Delta x = \frac{-1{,}5^2}{2 \times (-1{,}5)} = 0{,}75 \text{ m} \qquad t = \frac{-1{,}5}{-1{,}5} = 1 \text{ s}$$

La force pour s'arrêter en 0,5 m :

$$F = \frac{300 \times 1{,}5^2}{2 \times 0{,}5} = 675 \text{ N}$$

**Conclusion.** Le frein actuel arrête le chariot en 0,75 m et 1 s ; pour 0,5 m au plus, il faut au moins 675 N.

:::

```python run
MASS_KG = 300
START_SPEED = 1.5        # m/s
BRAKE_FORCE_N = 450
TARGET_DISTANCE_M = 0.5


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


deceleration = BRAKE_FORCE_N / MASS_KG
print(f"a = −{fr(deceleration, 1)} m/s²")
distance = START_SPEED ** 2 / (2 * deceleration)
print(f"arrêt en {fr(distance)} m et {fr(START_SPEED / deceleration, 1)} s")
needed = START_SPEED ** 2 / (2 * TARGET_DISTANCE_M)
force = MASS_KG * needed
print(f"pour 0,5 m : a = −{fr(needed)} m/s², F = {fr(force, 0)} N")
```

![Exercice 5 : vitesse du chariot pendant le freinage ; avec 450 N, droite de 1,5 m/s à 0 en 1 s, aire 0,75 m ; avec 675 N, droite plus pentue, arrêt en 0,67 s, aire 0,5 m](img/mru-freinage.svg)

**Sur le graphe.**

- **Droite bleue.** Le freinage actuel : arrêt en 1 s ; l'aire sous la droite vaut 0,75 m.
- **Droite orange.** Le freinage à 675 N : plus pentue, elle s'annule vers 0,67 s ; l'aire vaut 0,5 m.
- **Interprétation.** Pour une même vitesse, la distance d'arrêt est inversement proportionnelle à la force de freinage : 1,5 fois plus de force, 1,5 fois moins de distance.

## Exercice 6 — Le déplacement d'un axe de machine

**Difficulté : 4/5**

L'axe X d'une machine à commande numérique déplace un chariot qui, avec sa pièce, a une masse de 40 kg. Le chariot parcourt 300 mm, de l'arrêt à l'arrêt. Il accélère et décélère à 5 m/s², le maximum de la machine, et sa vitesse de travail est de 1 m/s. On néglige les frottements.

![Axe X d'une machine à commande numérique : le moteur entraîne une vis à billes qui déplace le chariot de 40 kg portant la pièce sur une course de 300 mm, avec a ≤ 5 m/s² et v ≤ 1 m/s](img/mru-montage.svg)

1. Calculer la durée et la distance de la phase d'accélération.
2. En déduire la distance parcourue pendant le palier à 1 m/s, puis sa durée.
3. Calculer la durée totale du déplacement.
4. Calculer la valeur de la force que la vis à billes exerce sur le chariot pendant l'accélération, pendant le palier, puis pendant la décélération.

**Solution**

1. La durée de l'accélération est $t_1 = v / a = 1 / 5 = 0{,}2$ s, et la distance parcourue vaut :

   $$d_1 = \frac{1}{2} \, a \, t_1^2 = \frac{1}{2} \times 5 \times 0{,}2^2 = 0{,}1 \text{ m} = 100 \text{ mm}$$

2. La décélération, symétrique, consomme aussi 100 mm. Il reste $d_2 = L - 2 \, d_1 = 300 - 2 \times 100 = 100$ mm pour le palier, parcourus à 1 m/s en $t_2 = d_2 / v = 0{,}1 / 1 = 0{,}1$ s.

3. La durée totale vaut $t = 2 \, t_1 + t_2 = 0{,}2 + 0{,}1 + 0{,}2 = 0{,}5$ s.

4. Pendant l'accélération, d'après la deuxième loi de Newton, $F = m \, a = 40 \times 5 = 200$ N. Pendant le palier, la vitesse est constante et les frottements sont négligés : d'après le principe d'inertie, la force motrice est nulle. Pendant la décélération, $a = -5$ m/s² : la vis retient le chariot avec une force de 200 N dirigée vers l'arrière.

::: demonstration

**Données.** $m = 40$ kg ; $L = 0{,}3$ m ; $a = 5$ m/s² ; $v = 1$ m/s ; frottements négligés ; départ et arrivée à l'arrêt.

**On cherche.** Les durées et distances des trois phases, la durée totale $t$ et la force motrice $F$ pendant chaque phase.

**Raisonnement.** Démonstration directe : des données au résultat, par les relations du mouvement uniformément accéléré, puis la deuxième loi de Newton et le principe d'inertie.

**Étape 1, phase d'accélération.** Avec $v_0 = 0$, la vitesse vaut $v = a \, t_1$ en fin de phase ; on divise par $a$ :

$$t_1 = \frac{v}{a}$$

On reporte dans l'expression de la position, puis on simplifie par $a$ :

$$d_1 = \frac{1}{2} \, a \, t_1^2 = \frac{1}{2} \, a \, \frac{v^2}{a^2} = \frac{v^2}{2 \, a}$$

**Étape 2, palier.** La décélération, symétrique, prend la même distance $d_1$. Le palier est parcouru à vitesse constante, $d_2 = v \, t_2$ :

$$d_2 = L - 2 \, d_1 \qquad t_2 = \frac{d_2}{v}$$

**Étape 3, durée totale.** On ajoute les trois phases :

$$t = 2 \, t_1 + t_2$$

**Étape 4, force motrice.** Sur l'axe du mouvement, la deuxième loi de Newton s'écrit $F = m \, a$ à l'accélération et $F = -m \, a$ à la décélération. Pendant le palier, la vitesse est constante : les forces se compensent, donc $F = 0$.

**Étape 5, application numérique.** La phase d'accélération :

$$t_1 = \frac{1}{5} = 0{,}2 \text{ s} \qquad d_1 = \frac{1^2}{2 \times 5} = 0{,}1 \text{ m}$$

Le palier :

$$d_2 = 0{,}3 - 2 \times 0{,}1 = 0{,}1 \text{ m} \qquad t_2 = \frac{0{,}1}{1} = 0{,}1 \text{ s}$$

La durée totale et la force :

$$t = 2 \times 0{,}2 + 0{,}1 = 0{,}5 \text{ s} \qquad F = 40 \times 5 = 200 \text{ N}$$

**Conclusion.** $t = 0{,}5$ s ; $F = 200$ N pendant l'accélération, $F = 0$ pendant le palier et $F = -200$ N pendant la décélération.

:::

```python run
MASS_KG = 40
ACCELERATION = 5        # m/s²
CRUISE_SPEED = 1.0      # m/s
STROKE_M = 0.300


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


ramp_time = CRUISE_SPEED / ACCELERATION
ramp = ACCELERATION * ramp_time ** 2 / 2
plateau = STROKE_M - 2 * ramp
plateau_time = plateau / CRUISE_SPEED
force = MASS_KG * ACCELERATION
print(f"accélération : {fr(ramp_time, 1)} s sur {fr(ramp * 1000, 0)} mm")
print(f"palier : {fr(plateau_time, 1)} s sur {fr(plateau * 1000, 0)} mm")
print(f"durée totale : {fr(2 * ramp_time + plateau_time, 1)} s")
print(f"force : {force} N, puis 0 N, puis −{force} N")
```

![Profil de la course de 300 mm : 0,2 s d'accélération sur 100 mm avec une force de 200 N, 0,1 s de palier sur 100 mm sans force, 0,2 s de décélération sur 100 mm avec −200 N ; la position atteint 0,3 m à 0,5 s](img/mru-graphe-ex3.svg)

**Sur le graphe.**

- **En haut.** Les trois aires colorées sous le trapèze de vitesse valent chacune 100 mm.
- **En bas.** La position décrit un arc de parabole, une droite au palier, puis un arc qui s'aplatit jusqu'à 0,3 m.
- **Forces.** Sans frottements, le moteur n'agit sur le chariot que pendant les phases où la vitesse varie.
- **Interprétation.** L'accélération et la décélération consomment à elles deux les deux tiers de la course.

## Exercice 7 — Choisir l'accélération d'un axe (exercice pivot : temps de cycle et effort moteur)

**Difficulté : 5/5**

**Énoncé.** Un robot cartésien se déplace en ligne droite sur des rails. Un de ses axes, horizontal, déplace une charge de 60 kg sur 0,4 m. Le profil est trapézoïdal : accélération $a$ depuis l'arrêt, palier à la vitesse $v_p = 0{,}8$ m/s, décélération de même valeur jusqu'à l'arrêt.

Le déplacement doit durer 0,75 s au plus, et le moteur ne peut pas exercer plus de 240 N sur la charge. On néglige les frottements.

![Exercice 7 : axe de robot cartésien qui déplace une charge de 60 kg sur 0,4 m ; profil trapézoïdal : accélération a, palier à 0,8 m/s, décélération a ; durée maximale 0,75 s ; force motrice maximale 240 N](img/mru-axe.svg)

**Rappel.** [La vitesse est la dérivée de la position](../../mathematiques/fil-1-linearite/derivation-vitesse.md) : si $x(t) = \frac{1}{2}\,a\,t^2$, alors $v(t) = x'(t) = a\,t$.

**Rappel.** [Une fonction du second degré](../../mathematiques/fil-1-linearite/polynomes-second-degre.md) $t \mapsto \frac{1}{2}\,a\,t^2$, avec $a > 0$, est croissante pour $t \geq 0$ : à une distance donnée correspond un seul instant positif.

1. Pour $a = 2$ m/s², calculer la durée et la distance de l'accélération, vérifier qu'il y a un palier, puis calculer la durée totale.
2. On note $d$ la course. Montrer que, tant qu'il y a un palier, la durée totale vaut $T = d / v_p + v_p / a$.
3. Quelle accélération minimale respecte 0,75 s ? Quelle accélération maximale le moteur permet-il ?
4. Choisir l'accélération.

**Solution**

1. **Pour 2 m/s².** $t_1 = v_p / a = 0{,}4$ s et $d_1 = a \, t_1^2 / 2 = 2 \times 0{,}4^2 / 2 = 0{,}16$ m. Accélération et décélération couvrent 0,32 m, moins que 0,4 m : il reste un palier de 0,08 m, parcouru en 0,1 s. Durée totale : $0{,}4 + 0{,}1 + 0{,}4 = 0{,}9$ s, c'est trop lent.

2. **Formule.** L'accélération et la décélération durent chacune $v_p / a$ et couvrent ensemble $v_p^2 / a$. Le reste est parcouru à $v_p$ :

   $$T = 2\,\frac{v_p}{a} + \frac{d - v_p^2 / a}{v_p} = \frac{d}{v_p} + \frac{v_p}{a}$$

3. **Limites.** La durée impose $0{,}5 + 0{,}8 / a \leq 0{,}75$, donc $a \geq 3{,}2$ m/s². Le moteur impose $60\,a \leq 240$, donc $a \leq 4$ m/s².

4. **Choix.** À 3,5 m/s², $T = 0{,}5 + 0{,}8 / 3{,}5 \approx 0{,}73$ s et $F = 60 \times 3{,}5 = 210$ N. Les deux contraintes sont tenues, avec 30 N de réserve pour les frottements négligés.

**Décision : régler l'accélération de l'axe à 3,5 m/s² ; le déplacement dure environ 0,73 s et le moteur fournit 210 N sur les 240 N possibles.**

::: demonstration

**Données.** $m = 60$ kg ; $d = 0{,}4$ m ; $v_p = 0{,}8$ m/s ; durée maximale $T_{\max} = 0{,}75$ s ; force maximale $F_{\max} = 240$ N.

**On cherche.** La durée totale $T$ en fonction de $a$, puis les valeurs de $a$ qui respectent les deux contraintes.

**Raisonnement.** Démonstration directe : on découpe le profil en trois phases et on exprime chaque durée en fonction de $a$. On traduit ensuite les deux contraintes en inéquations sur $a$.

**Étape 1, la durée totale.** On étudie l'accélération, puis le palier, puis on additionne.

:::: calcul La durée en fonction de l'accélération
- [3] Pendant l'accélération, $x(t) = \frac{1}{2}\,a\,t^2$. La vitesse est la dérivée de la position :

  $$x'(t) = \frac{1}{2}\,a \times 2\,t = a\,t$$

- [3] Elle atteint $v_p$ quand $a\,t_1 = v_p$, donc à $t_1 = v_p / a$, après la distance :

  $$d_1 = \frac{1}{2}\,a\,t_1^2 = \frac{v_p^2}{2\,a}$$

- [4] La décélération, symétrique, prend la même durée et la même distance. Il reste pour le palier :

  $$d_2 = d - 2\,d_1 = d - \frac{v_p^2}{a}$$

- [4] Le palier est parcouru à la vitesse constante $v_p$. On divise chaque terme par $v_p$ :

  $$t_2 = \frac{d_2}{v_p} = \frac{d}{v_p} - \frac{v_p}{a}$$

- [2] On additionne les trois phases :

  $$T = 2\,t_1 + t_2 = 2\,\frac{v_p}{a} + \frac{d}{v_p} - \frac{v_p}{a}$$

- [1] Résultat :

  $$T = \frac{d}{v_p} + \frac{v_p}{a}$$

::::

**Étape 2, la contrainte de durée.** On veut $T \leq T_{\max}$. On retranche $d / v_p$ aux deux membres :

$$\frac{v_p}{a} \leq T_{\max} - \frac{d}{v_p}$$

Le membre de droite est positif, et $a$ aussi. On multiplie par $a$, puis on divise par ce membre : le sens de l'inégalité ne change pas.

$$a \geq \frac{v_p}{T_{\max} - d / v_p}$$

**Étape 3, la contrainte de force.** La deuxième loi de Newton donne $m\,a \leq F_{\max}$, donc $a \leq F_{\max} / m$.

**Étape 4, application numérique.** La durée fixe la limite basse, la force la limite haute :

$$a \geq \frac{0{,}8}{0{,}75 - 0{,}5} = 3{,}2 \text{ m/s}^2 \qquad a \leq \frac{240}{60} = 4 \text{ m/s}^2$$

**Étape 5, vérifier le palier.** Pour $a \geq 3{,}2$ m/s², accélérer et freiner demandent au plus $0{,}8^2 / 3{,}2 = 0{,}2$ m, moins que 0,4 m : le palier existe.

**Conclusion.** L'accélération doit être comprise entre 3,2 et 4 m/s² ; à 3,5 m/s², $T \approx 0{,}73$ s et $F = 210$ N.

:::

```python run
MASS_KG = 60
STROKE_M = 0.4
CRUISE_SPEED = 0.8       # m/s
MAX_DURATION_S = 0.75
MAX_FORCE_N = 240
TRIAL_ACCELERATIONS = (2, 3.2, 3.5, 4)   # m/s²


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def total_time(acceleration):
    return STROKE_M / CRUISE_SPEED + CRUISE_SPEED / acceleration


for acceleration in TRIAL_ACCELERATIONS:
    plateau = STROKE_M - CRUISE_SPEED ** 2 / acceleration
    time = fr(total_time(acceleration))
    force = fr(MASS_KG * acceleration, 0)
    print(f"a = {fr(acceleration, 1)} m/s² : palier {fr(plateau)} m,", end=" ")
    print(f"T = {time} s, F = {force} N")
a_min = CRUISE_SPEED / (MAX_DURATION_S - STROKE_M / CRUISE_SPEED)
a_max = MAX_FORCE_N / MASS_KG
print(f"plage admissible : {fr(a_min, 1)} à {fr(a_max, 1)} m/s²")
```

![Exercice 7 : durée du déplacement selon l'accélération, T = 0,5 + 0,8 / a ; 0,9 s pour 2 m/s², 0,75 s pour 3,2 m/s², 0,73 s pour 3,5 m/s², 0,7 s pour 4 m/s² ; plage verte de 3,2 à 4 m/s², limitée par le temps de cycle et par la force motrice de 240 N](img/mru-axe-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** La durée du déplacement diminue quand l'accélération augmente, mais de moins en moins.
- **Tirets rouges horizontaux.** La durée maximale de 0,75 s, atteinte pour 3,2 m/s².
- **Tirets rouges verticaux.** La limite du moteur, 4 m/s², soit 240 N sur 60 kg.
- **Bande verte et point orange.** Les réglages possibles, et le choix de 3,5 m/s².
- **Interprétation.** Passer de 3 à 4 m/s² ne gagne qu'environ 0,07 s, alors qu'il faut 60 N de plus au moteur.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit. L'accélération de la chute libre vaut 9,81 m/s².

1. Un chariot part de l'arrêt avec une accélération constante de 0,5 m/s². Calculez sa vitesse au bout de 4 s.
2. Une vis tombe sans vitesse initiale pendant 0,3 s. On néglige l'air. Calculez la hauteur de chute.
3. Léa affirme : « Pendant le palier, l'axe avance, donc la somme des forces n'est pas nulle. » Vrai ou faux ? Justifiez par une phrase.
4. Un axe lancé à 1 m/s s'arrête en 0,1 m. On garde la même décélération. Quelle est la distance d'arrêt à 3 m/s ?
5. Cette question vient du cours de Seconde sur la vitesse. Un chariot parcourt 1,2 m en 3 s. Calculez sa vitesse moyenne.

**Solution**

1. **2 m/s.** La vitesse gagne 0,5 m/s à chaque seconde, pendant 4 s. À revoir : [La vitesse](#la-vitesse).
2. **Environ 0,44 m.** On calcule la moitié de 9,81 fois 0,3 au carré. À revoir : [La position](#la-position).
3. **Faux : elle est nulle.** Pendant le palier, la vitesse est constante en ligne droite, donc les forces se compensent. À revoir : [la deuxième loi de Newton](#pourquoi-l-acceleration-reste-constante-la-deuxieme-loi-de-newton).
4. **0,9 m.** La vitesse est 3 fois plus grande, et la distance d'arrêt suit son carré : 9 fois plus. À revoir : [La relation sans le temps](#la-relation-sans-le-temps).
5. **0,4 m/s.** On divise la distance par la durée. À revoir : [vitesse instantanée et vecteur vitesse](mouvement-vitesse-instantanee.md).

## L'essentiel

- L'accélération est la variation de vitesse par unité de temps, en m/s². Elle est constante dans un mouvement uniformément accéléré.
  - $\boldsymbol{a = \dfrac{\Delta v}{\Delta t}}$
- Le graphe de la vitesse est une droite, celui de la position un arc de parabole.
  - $\boldsymbol{v(t) = v_0 + a \, t}$
  - $\boldsymbol{x(t) = x_0 + v_0 \, t + \tfrac{1}{2} \, a \, t^2}$
- Quand la durée n'est pas connue, on relie directement vitesse et distance.
  - $\boldsymbol{v^2 - v_0^2 = 2 \, a \, (x - x_0)}$
- En chute libre, l'accélération est la même pour tous les objets, quelle que soit leur masse.
  - $\boldsymbol{a = g \approx 9{,}81 \text{ m/s}^2}$
- La distance parcourue est l'aire sous la courbe de la vitesse ; pour un axe de machine, c'est l'aire du trapèze.
- Image mentale : un escalier aux marches égales. À chaque seconde, la vitesse monte d'une marche ; en freinant, elle en descend une.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une vitesse après une durée | $v = v_0 + a \, t$ | La vitesse |
| Calculer une distance après une durée | $x = x_0 + v_0 \, t + \frac{1}{2} \, a \, t^2$ | La position |
| Relier vitesse et distance sans la durée | $v^2 - v_0^2 = 2 \, a \, \Delta x$ | La relation sans le temps |
| Calculer une distance d'arrêt | $\Delta x = v_0^2 / (2 \, \lvert a \rvert)$ | Exemple travaillé |
| Contrôler une distance | aire sous la courbe de la vitesse | Exemple travaillé |
| Étudier une chute sans vitesse initiale, de hauteur $h$ | $a = g$, $t = \sqrt{2 \, h / g}$, $v = \sqrt{2 \, g \, h}$ | Exercices 2 et 4 |
| Savoir si un palier existe | $v^2 / a$ plus petit que la course, avec $v$ la vitesse de travail | Exercice 3 |
| Trouver la vitesse maximale sans palier, sur une course $L$ | $v_{\max} = \sqrt{a \, L}$ | Exercice 3 |
| Calculer la force de freinage pour une distance d'arrêt | $F = m \, v_0^2 / (2 \, \Delta x)$ | Exercice 5 |
| Calculer la force qui accélère un chariot | $F = m \, a$, sans frottements | Exercice 6 |
| Durée d'un profil trapézoïdal : course $d$, vitesse du palier $v_p$ | $T = d / v_p + v_p / a$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [T. Pardoen, *LEPL1201, cours 1 : Cinématique*, université catholique de Louvain, 2024-2025](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours1-cinematique.pdf) : preuves « La vitesse est une fonction affine du temps » et « De la deuxième loi de Newton à la vitesse au sol ».
- [G. Meylan, *Physique générale I, cours de la semaine 2*, École polytechnique fédérale de Lausanne (EPFL), 2008](https://documents.epfl.ch/groups/l/la/lastro-unit/www/PhysGenI/cours/physmathf02large.pdf) : preuves « La position par l'aire, puis par la dérivée » et « Faire disparaître le temps ».
- [*IEPR1011, formulaire*, université catholique de Louvain](https://perso.uclouvain.be/vincent.legat/documents/iepr1011/iepr1011-formulaire.pdf) : preuve « Faire disparaître le temps ».

## Vidéos et liens

- [Vidéo — CliPeDia : le mouvement rectiligne uniformément accéléré, généralisation](https://www.youtube.com/watch?v=1XOQLkR1YP8)
- [Vidéo — Paul Olivier : chute libre et contraposée du principe d'inertie (Seconde)](https://www.youtube.com/watch?v=PN1tudmLgcw)
- [Vidéo — Expériences EPFL : chute d'une plume et d'une bille dans le vide](https://www.youtube.com/watch?v=EevMOYosNsU)
- [Cours — C. Vander Velde, Université libre de Bruxelles : cinématique du point, avec l'élimination du temps, relation (I.11)](https://www.iihe.ac.be/~cvdvelde/Info/Cours/ChapI.pdf)
- [Vidéos : mouvement rectiligne uniformément accéléré en Première (YouTube)](https://www.youtube.com/results?search_query=mouvement+rectiligne+uniform%C3%A9ment+acc%C3%A9l%C3%A9r%C3%A9+premi%C3%A8re+physique)
- [Vidéos : la chute libre et la deuxième loi de Newton (YouTube)](https://www.youtube.com/results?search_query=chute+libre+deuxi%C3%A8me+loi+de+Newton+premi%C3%A8re)
- [Vidéos : profil de vitesse trapézoïdal d'un axe de machine (YouTube)](https://www.youtube.com/results?search_query=profil+de+vitesse+trap%C3%A9zo%C3%AFdal+axe+commande+num%C3%A9rique)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
