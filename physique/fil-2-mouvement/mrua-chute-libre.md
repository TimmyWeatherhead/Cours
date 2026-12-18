---
id: Timmy-PHY-MVT-MCHU-001
titre: Mouvement rectiligne uniformément accéléré et chute libre
niveau: intermediaire
classe: Première
tags: [premiere, accélération, mouvement uniformément accéléré, chute libre, deuxième loi de Newton, profil trapézoïdal]
ordre: 3
resume: Quand la variation de vitesse est la même à chaque seconde, le mouvement est uniformément accéléré. Trois relations donnent la vitesse et la position ; la chute libre en est le cas le plus simple, et le profil trapézoïdal des axes de machine en est l'application quotidienne à l'atelier.
---

> **Fil rouge 2 (mouvement)** · **Vient de** : [vitesse instantanée et vecteur vitesse](mouvement-vitesse-instantanee.md) (2nde) · outil maths : [la dérivée, vitesse d'une fonction](../../mathematiques/fil-1-linearite/derivation-vitesse.md) (même classe) · **Sert à** : [mouvement dans le champ de pesanteur et sur un plan incliné](mouvement-parabolique-plan-incline.md) (Tle), [cinématique du point et du solide](cinematique-point-solide.md) (BUT)

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · « Mouvement et interactions », partie « Mouvement d'un système » : vecteur variation de vitesse et somme des forces ; l'accélération est étudiée en terminale générale, ce cours l'emploie en avance

# Ce que la notion représente

**Place dans les programmes.** En Première STI2D, l'accélération est au programme de physique-chimie : elle y est définie comme la dérivée de la vitesse par rapport au temps. Dans la voie générale, le programme de physique-chimie de Première s'en tient au vecteur variation de vitesse et à la forme approchée de la deuxième loi de Newton : ce cours y emploie en avance l'accélération et le mouvement rectiligne uniformément accéléré, que la Terminale étudie.

## Une vitesse qui varie régulièrement

<!-- zone-niveau acceleration : 3ème → Première -->
::: niveau 3ème
Au collège, on distingue les mouvements **uniformes**, où la valeur de la vitesse reste la même, et les mouvements dont la vitesse **varie**. On s'intéresse ici à un objet qui se déplace **en ligne droite** et dont la vitesse augmente (ou diminue) **de la même quantité à chaque seconde**.

Exemple du cours : un axe de machine part de l'arrêt et atteint 1 m/s en 0,2 s, en gagnant de la vitesse régulièrement. Au bout de 0,1 s, il roule à 0,5 m/s ; au bout de 0,2 s, à 1 m/s. La vitesse est proportionnelle à la durée écoulée, comme une fonction linéaire : à ce rythme, l'axe gagnerait $1 \div 0{,}2 = 5$ m/s en une seconde.

Ce gain de vitesse en une seconde s'appelle l'**accélération**, notée $a$. On la calcule en divisant le gain de vitesse par la durée : $a = 1 \div 0{,}2 = 5$ mètres par seconde, par seconde, ce que l'on écrit 5 m/s². Ce n'est pas une vitesse : 5 m/s² ne veut pas dire que l'axe va à 5 m/s, mais qu'il gagne 5 m/s à chaque seconde. L'accélération, grandeur exprimée en m/s², n'est pas au programme de 3e : au lycée, elle est étudiée dès la Première en série STI2D, et en Terminale dans la voie générale.

Quand l'accélération garde la même valeur pendant tout le mouvement, on dit que le mouvement est **uniformément accéléré**, ou **uniformément ralenti** si la vitesse diminue : l'axe qui freine de 1 m/s jusqu'à l'arrêt en 0,2 s perd 5 m/s à chaque seconde.
:::

::: niveau Seconde
En Seconde, on a vu que le vecteur vitesse d'un système peut varier, en valeur ou en direction, et l'on a appris à caractériser un mouvement rectiligne **uniforme** ou **non uniforme**. On s'intéresse ici au mouvement rectiligne non uniforme le plus simple : le système, modélisé par un point, se déplace en ligne droite, et la valeur de sa vitesse augmente (ou diminue) **de la même quantité pendant chaque seconde**.

Exemple du cours : un axe de machine passe de 0 à 1 m/s en 0,2 s. Entre deux instants séparés de $\Delta t = 0{,}1$ s, le vecteur variation de vitesse $\Delta\vec{v}$ est toujours le même : dirigé selon la trajectoire, dans le sens du mouvement, de valeur 0,5 m/s. En divisant la variation de la valeur de la vitesse par la durée, on obtient la variation de vitesse par seconde :

$$a = \frac{\Delta v}{\Delta t} = \frac{0{,}5}{0{,}1} = 5 \text{ m/s}^2$$

Cette grandeur s'appelle l'**accélération** ; elle s'exprime en mètres par seconde par seconde (m/s²). Elle n'est pas au programme de Seconde. En Première STI2D, elle est définie comme la dérivée de la vitesse par rapport au temps ; le programme de Première de la voie générale ne la nomme pas : ce cours l'emploie en avance, et la Terminale générale la définira de la même façon. Lorsque $a$ garde la même valeur pendant tout le mouvement, celui-ci est dit **rectiligne uniformément accéléré**, ou **uniformément ralenti** si la vitesse diminue.
:::

::: niveau Première
En Seconde, on a vu que le vecteur vitesse d'un système peut varier, en valeur ou en direction. On s'intéresse ici au cas le plus simple : un système modélisé par un point se déplace **en ligne droite**, et sa vitesse augmente (ou diminue) **de la même quantité pendant chaque seconde**.

On appelle **accélération** la variation de vitesse par unité de temps :

$$a = \frac{\Delta v}{\Delta t}$$

Elle s'exprime en mètres par seconde par seconde, notés m/s². Une accélération de 5 m/s² signifie que la vitesse gagne 5 m/s à chaque seconde.

Lorsque $a$ garde la même valeur pendant tout le mouvement, celui-ci est dit **rectiligne uniformément accéléré**, ou **uniformément ralenti** si la vitesse diminue.
:::

::: facile
La vitesse d'un objet change.
L'**accélération** dit de combien elle change en 1 seconde.
Elle se mesure en m/s².
Parfois, l'accélération reste la même.
On dit alors que le mouvement est **uniformément accéléré**.
:::

## Pourquoi l'accélération reste constante : la deuxième loi de Newton

<!-- zone-niveau deuxieme-loi : 3ème → Première -->
::: niveau 3ème
Au collège, chaque action exercée sur un objet est modélisée par une **force**, qui a une direction, un sens et une valeur en newtons (N). Quand les forces qui s'exercent sur un objet se compensent, sa vitesse ne change pas ; quand elles ne se compensent pas, sa vitesse change. Cette règle n'est pas au programme de 3e : elle sera énoncée en Seconde sous le nom de principe d'inertie.

Isaac Newton a précisé l'idée dans sa **deuxième loi** : plus la force non compensée est grande, plus la vitesse change vite ; plus la masse de l'objet est grande, moins elle change vite. Exemple du cours (exercice 6) : une vis à billes pousse un chariot de 40 kg avec une force de 200 N, et rien ne compense cette poussée. Le chariot gagne $200 \div 40 = 5$ m/s à chaque seconde. Si la force reste la même, ce gain reste le même à chaque seconde : le mouvement est uniformément accéléré. Ce calcul n'est pas au programme de 3e : il est vu en Première, avec la deuxième loi de Newton.
:::

::: niveau Seconde
D'après le [principe d'inertie](../fil-1-forces-equilibre/principe-inertie-forces.md) vu en Seconde, si les forces qui s'exercent sur un système se compensent, son vecteur vitesse reste constant ; si le vecteur vitesse varie, la somme des forces n'est pas nulle. La [deuxième loi de Newton](../fil-1-forces-equilibre/lois-newton-equilibre.md), étudiée en Première, va plus loin : elle relie la somme des forces à la variation du vecteur vitesse $\Delta\vec{v}$ entre deux instants voisins, et fait intervenir la masse $m$ :

$$\sum \vec{F} \approx m \, \frac{\Delta \vec{v}}{\Delta t}$$

Si la somme des forces est **constante** et dirigée selon la trajectoire, le vecteur $\Delta\vec{v}$ est le même pendant chaque intervalle de même durée : la vitesse varie de la même quantité à chaque seconde. Exemple du cours (exercice 6) : une vis à billes pousse un chariot de 40 kg avec une force de 200 N, seule force non compensée ; la valeur de sa vitesse augmente de $200 \div 40 = 5$ m/s à chaque seconde. Ce calcul et le rôle de la masse ne sont pas au programme de Seconde : ils sont étudiés en Première.
:::

::: niveau Première
La [deuxième loi de Newton](../fil-1-forces-equilibre/lois-newton-equilibre.md), dans sa forme approchée vue en Première, relie la somme des forces à la variation du vecteur vitesse :

$$\sum \vec{F} \approx m \, \frac{\Delta \vec{v}}{\Delta t}$$

Si la somme des forces est **constante** et dirigée selon la trajectoire, la variation de vitesse par seconde est elle aussi constante : le mouvement est uniformément accéléré. C'est le cas d'un chariot de machine poussé par un moteur qui fournit un effort constant.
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
Un objet qui tombe est soumis à son **poids**, l'action à distance de la Terre, de valeur $P = m \times g$, avec $g \approx 9{,}81$ N/kg en France. Lorsque l'air ne le freine presque pas, ce qui est le cas pour un objet compact qui tombe de faible hauteur, le poids est la seule action qui compte : on parle de **chute libre**. Rien ne compense le poids : la vitesse de l'objet augmente, et de la même quantité à chaque seconde, ≈ 9,81 m/s.

Exemple du cours (exercice 2) : une pièce de 200 g tombe d'un établi haut de 0,80 m. Au bout de 0,1 s, elle va à 0,981 m/s ; au bout de 0,2 s, à 1,962 m/s ; elle touche le sol après ≈ 0,40 s, à ≈ 3,96 m/s. Le nombre 9,81 sert donc deux fois : en N/kg pour calculer le poids, et en m/s gagnés par seconde (m/s²) pour la vitesse. Ce lien n'est pas au programme de 3e : il sera établi en Première avec la deuxième loi de Newton.

Ce gain de vitesse ne dépend pas de la masse. Une pièce de 2 kg a un poids dix fois plus grand, 19,62 N au lieu de 1,962 N, mais elle est aussi dix fois plus difficile à mettre en mouvement : elle tombe exactement comme la pièce de 200 g. Dans le vide, **tous les objets tombent de la même façon** ; une vis et un carter lâchés ensemble touchent le sol en même temps, tant que l'air ne freine ni l'un ni l'autre. Le mot « chute libre » n'est pas au programme de 3e : il est employé à partir de la Seconde.
:::

::: niveau Seconde
Un système est en **chute libre** lorsqu'il n'est soumis qu'à son poids $\vec{P} = m \, \vec{g}$, vertical et dirigé vers le bas, avec $g \approx 9{,}81$ N/kg : les frottements de l'air sont négligeables devant le poids, ce qui est le cas pour un objet compact qui tombe de faible hauteur. D'après le principe d'inertie, le poids n'étant pas compensé, le vecteur vitesse varie : il reste vertical, vers le bas, et sa valeur augmente.

Exemple du cours (exercice 2) : une pièce de 200 g tombe d'un établi haut de 0,80 m. Sur la chronophotographie, où les positions sont relevées toutes les 0,1 s, elles sont de plus en plus espacées : la pièce parcourt ≈ 0,049 m pendant le premier intervalle, puis ≈ 0,147 m, ≈ 0,245 m et ≈ 0,343 m. Le mouvement est rectiligne et non uniforme, accéléré.

La deuxième loi de Newton, vue en Première, précise que la valeur de la vitesse gagne alors ≈ 9,81 m/s à chaque seconde, **quelle que soit la masse** : une pièce de 2 kg et la pièce de 200 g, lâchées ensemble, touchent le sol en même temps, après ≈ 0,40 s, tant que l'air ne freine ni l'une ni l'autre.
:::

::: niveau Première
Un objet est en **chute libre** lorsqu'il n'est soumis qu'à son poids : les frottements de l'air sont négligeables devant le poids, ce qui est le cas pour un objet compact qui tombe de faible hauteur. La deuxième loi de Newton donne alors :

$$m \, \vec{g} \approx m \, \frac{\Delta \vec{v}}{\Delta t} \quad \Longrightarrow \quad a = g \approx 9{,}81 \text{ m/s}^2$$

La masse se simplifie : dans le vide, **tous les objets tombent avec la même accélération**, quelle que soit leur masse. Une vis et un carter lâchés ensemble touchent le sol en même temps, tant que l'air ne freine ni l'un ni l'autre.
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
Sur une machine à commande numérique, un axe (le chariot qui porte la pièce ou l'outil) se déplace en trois phases. Exemple de la figure ci-dessous :

1. il démarre et sa vitesse augmente régulièrement, de 0 à 1 m/s en 0,2 s ;
2. il garde la vitesse de travail, 1 m/s, pendant 0,3 s : le mouvement est uniforme, et la relation $d = v \times \Delta t$ donne $1 \times 0{,}3 = 0{,}3$ m ;
3. sa vitesse diminue régulièrement, de 1 m/s à l'arrêt en 0,2 s.

Sur le graphique de la vitesse en fonction du temps, la montée et la descente sont des segments obliques et le palier un segment horizontal : la figure a la forme d'un **trapèze**. Pendant la montée et la descente, la vitesse varie, et $d = v \times \Delta t$ ne s'applique plus. Ce cours de Première montre que la distance parcourue est alors l'aire sous le graphique : un triangle de $0{,}2 \times 1 \div 2 = 0{,}1$ m pour chaque phase, soit $0{,}1 + 0{,}3 + 0{,}1 = 0{,}5$ m en tout. Ce calcul par l'aire n'est au programme ni de 3e ni de physique-chimie de Première.
:::

::: niveau Seconde
Le déplacement d'un axe de machine à commande numérique enchaîne trois mouvements rectilignes : un mouvement non uniforme où la vitesse augmente régulièrement jusqu'à la vitesse de travail, un palier où le mouvement est **uniforme**, puis un mouvement non uniforme où la vitesse diminue régulièrement jusqu'à l'arrêt. Exemple de la figure ci-dessous : la vitesse monte de 0 à 1 m/s en 0,2 s, reste égale à 1 m/s pendant 0,3 s, puis redescend à 0 en 0,2 s.

Sur chaque phase, la vitesse est une fonction affine du temps : le graphe de la vitesse en fonction du temps est formé de trois segments et a la forme d'un **trapèze**. Pendant le palier, l'axe parcourt $1 \times 0{,}3 = 0{,}3$ m ; ce cours de Première montre que la distance totale, 0,5 m, est l'aire de ce trapèze, un calcul qui n'est au programme ni de Seconde ni de Première.
:::

::: niveau Première
Le déplacement d'un axe de machine à commande numérique se fait en trois phases : une accélération constante jusqu'à la vitesse de travail, un palier à vitesse constante, puis une décélération constante jusqu'à l'arrêt. Le graphe de la vitesse en fonction du temps a la forme d'un **trapèze**.
:::

![Profil trapézoïdal d'un axe : la vitesse monte en 0,2 s jusqu'à 1 m/s, reste constante 0,3 s, puis redescend en 0,2 s ; la position décrit un arc de parabole, une droite, puis un arc de parabole jusqu'à 0,5 m](img/mru-trapeze.svg)

```mermaid
flowchart TB
    F["Somme des forces<br/>constante"] --> A["Accélération<br/>constante"]
    A --> V["v(t) : une droite"]
    A --> X["x(t) : une parabole"]
    V --> D["Distance = aire<br/>sous v(t)"]
    A --> C["Cas particulier :<br/>chute libre, a = g"]
```

> **À retenir** : un mouvement rectiligne est uniformément accéléré lorsque la vitesse varie de la même quantité à chaque seconde. Le graphe de la vitesse est une droite, celui de la position un arc de parabole. La chute libre en est un exemple, avec une accélération égale à g, la même pour tous les objets.

::: facile
Un axe de machine bouge en 3 phases.
1. Il accélère.
2. Il garde la même vitesse.
3. Il ralentit jusqu'à l'arrêt.
Le graphique de la vitesse a la forme d'un **trapèze**.
:::

# Les formules

## Les trois relations du mouvement uniformément accéléré

On oriente l'axe $(Ox)$ dans le sens du mouvement initial. À l'instant $t = 0$, le système est en $x_0$ avec la vitesse $v_0$.

$$v(t) = v_0 + a \, t$$

$$x(t) = x_0 + v_0 \, t + \frac{1}{2} \, a \, t^2$$

$$v^2 - v_0^2 = 2 \, a \, (x - x_0)$$

**Ce que cela représente.**

- **Données.** Une vitesse initiale $v_0$ et une accélération $a$ constante pendant une durée $t$.
- **Méthode.** La vitesse gagne $a$ chaque seconde : $v = v_0 + a \, t$. La distance est l'**aire sous la droite** $v(t)$ : rectangle $v_0 \, t$ plus triangle $a \, t^2 / 2$.
- **Résultat.** $x - x_0 = v_0 \, t + a \, t^2 / 2$ ; en éliminant $t$ entre $v(t)$ et $x(t)$ : $v^2 - v_0^2 = 2 \, a \, (x - x_0)$.
- **Interprétation.** La troisième relation sert quand l'énoncé donne une distance sans durée. On la retrouvera avec le théorème de l'énergie cinétique.

![Vitesse v(t) = 0,4 + 2 t pendant 1 s : l'aire sous la droite vaut 1,4 m, somme d'un rectangle de 0,4 m (terme v0 t) et d'un triangle de 1,0 m (terme a t² / 2)](img/mru-aire.svg)

On retrouve le lien de la [dérivée](../../mathematiques/fil-1-linearite/derivation-vitesse.md) vu en mathématiques : la vitesse est la dérivée de la position, et l'on vérifie que la dérivée de $x_0 + v_0 t + \frac{1}{2} a t^2$ est bien $v_0 + a t$.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $a$ | accélération, en m/s² | axe de machine : 5 m/s² |
| $v_0$ | vitesse à l'instant initial, en m/s | axe lancé à 1 m/s |
| $v(t)$ | vitesse à l'instant $t$, en m/s | vitesse de travail atteinte |
| $x(t)$ | position à l'instant $t$, en m | distance parcourue si $x_0 = 0$ |
| $g$ | intensité de la pesanteur, en m/s² | 9,81 m/s² en France |
| $\Delta x$ | distance parcourue, en m | distance d'arrêt d'urgence |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    V["Vitesse instantanée,<br/>vecteur vitesse (2nde)"] --> M["Mouvement<br/>uniformément accéléré (1ère)"]
    N["Deuxième loi<br/>de Newton (1ère)"] --> M
    D["Dérivée<br/>(maths, 1ère)"] --> M
    M --> P["Mouvement parabolique,<br/>plan incliné (Tle)"]
    M --> C["Cinématique<br/>(BUT)"]
```

En Seconde, on [estimait la vitesse instantanée](mouvement-vitesse-instantanee.md) et l'on repérait une variation du vecteur vitesse. Ici, cette variation est **régulière**, et trois relations suffisent à décrire tout le mouvement. La [deuxième loi de Newton](../fil-1-forces-equilibre/lois-newton-equilibre.md) explique pourquoi : une somme de forces constante produit une accélération constante.

En Terminale, on combinera deux mouvements selon deux axes perpendiculaires, l'un uniforme et l'autre uniformément accéléré, pour décrire le [mouvement parabolique](mouvement-parabolique-plan-incline.md) d'un projectile ou la glissade sur un plan incliné. Au BUT, la [cinématique](cinematique-point-solide.md) généralisera ces relations au solide et aux lois de mouvement des machines.

# Exemple travaillé

**Arrêt d'urgence d'un axe de machine.** Un axe se déplace à 1 m/s. Au signal d'arrêt d'urgence, il décélère à 5 m/s². Quelle distance parcourt-il avant de s'arrêter, et en combien de temps ? Cette distance fixe la zone de sécurité à prévoir autour de la machine.

**Étape 1, relever les données.** On oriente l'axe dans le sens du mouvement. La vitesse diminue, donc l'accélération est **négative** :

$$v_0 = 1 \text{ m/s} \qquad v = 0 \qquad a = -5 \text{ m/s}^2$$

**Étape 2, choisir la relation.** On cherche une distance, et la durée n'est pas donnée : on utilise la relation sans le temps.

$$v^2 - v_0^2 = 2 \, a \, \Delta x$$

**Étape 3, calculer la distance d'arrêt.** On divise les deux membres par $2 \, a$, non nul :

$$\Delta x = \frac{v^2 - v_0^2}{2 \, a}$$

Application numérique :

$$\Delta x = \frac{0 - 1^2}{2 \times (-5)} = \frac{-1}{-10} = 0{,}1 \text{ m}$$

**Étape 4, calculer la durée.** D'après $v = v_0 + a \, t$ :

$$t = \frac{v - v_0}{a} = \frac{0 - 1}{-5} = 0{,}2 \text{ s}$$

**Étape 5, contrôler.** L'aire du triangle sous la courbe de vitesse redonne la distance :

$$\frac{1}{2} \times 0{,}2 \times 1 = 0{,}1 \text{ m}$$

L'axe s'arrête en 10 cm et en 0,2 s.

![Arrêt d'urgence : la vitesse passe de 1 m/s à 0 en 0,2 s, avec une pente de −5 m/s² ; l'aire du triangle sous la droite vaut 0,1 m, la distance d'arrêt](img/mru-graphe-ex.svg)

**Sur le graphe.**

- **Droite bleue.** La vitesse décroît en ligne droite, de 1 m/s à 0, avec une pente de −5 m/s² : c'est la décélération constante.
- **Aire orange.** Le triangle sous la droite a une aire de 0,1 m.
- **Interprétation.** L'aire confirme, par une méthode indépendante, la distance d'arrêt obtenue avec la relation sans le temps.

# Pièges classiques

> **Piège classique** : oublier le signe de l'accélération. Quand l'axe $(Ox)$ est orienté dans le sens du mouvement, un freinage correspond à une accélération **négative**. Écrire $+5$ m/s² pour un freinage donne une vitesse qui augmente, ce que le calcul fait vite apparaître comme absurde.

> **Piège n°2** : confondre accélération et vitesse. Une accélération de 5 m/s² ne signifie pas que l'on va à 5 m/s, mais que la vitesse gagne 5 m/s **à chaque seconde**. Après 0,2 s de poussée, l'axe n'est qu'à 1 m/s.

> **Piège n°3** : appliquer la relation $d = v \times t$ de la [vitesse moyenne](mouvements-vitesse-moyenne.md) à un mouvement accéléré. Elle n'est valable qu'à vitesse constante. Pour un mouvement uniformément accéléré, on utilise les trois relations, ou l'aire sous la courbe de vitesse.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Un chariot qui démarre

**Difficulté : 1/5**

**Énoncé.** Un chariot de transfert part de l'arrêt avec une accélération constante de 0,8 m/s², en ligne droite.

1. Calculer sa vitesse au bout de 3 s.
2. Calculer la distance parcourue pendant ces 3 s.

**Solution**

1. **Vitesse.** $v = v_0 + a\,t = 0 + 0{,}8 \times 3 = 2{,}4$ m/s.
2. **Distance.** $x = a\,t^2 / 2 = 0{,}5 \times 0{,}8 \times 9 = 3{,}6$ m.

::: demonstration

**Données.** $v_0 = 0$ ; $a = 0{,}8$ m/s² ; $t = 3$ s ; $x_0 = 0$.

**On cherche.** La vitesse et la distance au bout de 3 s.

**Raisonnement.** Démonstration directe : on applique les relations du mouvement uniformément accéléré avec $v_0 = 0$ et $x_0 = 0$.

**Étape 1, la vitesse.**

$$v = v_0 + a\,t = 0{,}8 \times 3 = 2{,}4 \text{ m/s}$$

**Étape 2, la distance.**

$$x = x_0 + v_0\,t + \frac{1}{2}\,a\,t^2 = \frac{1}{2} \times 0{,}8 \times 3^2 = 3{,}6 \text{ m}$$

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
- **Interprétation.** La distance croît comme le carré du temps : en 6 s, le chariot parcourrait quatre fois plus.

## Exercice 2 — Une pièce tombe de l'établi

**Difficulté : 2/5**

Une pièce compacte de 200 g glisse du bord d'un établi haut de 0,80 m et tombe verticalement. On néglige les frottements de l'air ; on prend $g = 9{,}81$ m/s².

1. Justifier que le mouvement de la pièce est une chute libre, uniformément accélérée.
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

**Étape 1, accélération.** Seul le poids agit ; la deuxième loi de Newton donne :

$$m \, \vec{a} = m \, \vec{g}$$

On divise les deux membres par la masse $m$, non nulle :

$$\vec{a} = \vec{g} \quad \text{donc} \quad a = g$$

**Étape 2, vitesse au sol.** Relation sans le temps, avec $v_0 = 0$ :

$$v^2 - v_0^2 = 2 \, g \, \Delta x$$

On remplace $v_0$ par 0 :

$$v^2 = 2 \, g \, \Delta x$$

La vitesse est positive : on prend la racine carrée des deux membres.

$$v = \sqrt{2 \, g \, \Delta x}$$

Application numérique :

$$v = \sqrt{2 \times 9{,}81 \times 0{,}80} \approx 3{,}96 \text{ m/s}$$

**Étape 3, durée.** On part de l'expression de la vitesse, avec $v_0 = 0$ :

$$v = v_0 + g \, t = g \, t$$

On divise les deux membres par $g$ :

$$t = \frac{v}{g} = \frac{3{,}96}{9{,}81} \approx 0{,}404 \text{ s}$$

**Contrôle par la position.**

$$\Delta x = \frac{1}{2} \, g \, t^2 = \frac{1}{2} \times 9{,}81 \times 0{,}404^2 \approx 0{,}80 \text{ m}$$

**Conclusion.** $v \approx 3{,}96$ m/s et $t \approx 0{,}40$ s, quelle que soit la masse $m$, qui se simplifie.

:::

```python run
from math import sqrt
g, h = 9.81, 0.80
v = sqrt(2 * g * h)
t = v / g
print(f"vitesse au sol : {v:.2f} m/s ; durée : {t:.3f} s")
print(f"contrôle : x = g t² / 2 = {0.5 * g * t**2:.3f} m")
for k in range(5):
    tk = 0.1 * k
    print(f"t = {tk:.1f} s : x = {0.5 * g * tk**2:.3f} m ; v = {g * tk:.3f} m/s")
```

![Chute de la pièce : positions toutes les 0,1 s de plus en plus espacées ; la vitesse est une droite de pente 9,81 m/s² qui atteint ≈ 3,96 m/s à ≈ 0,40 s ; l'aire sous la droite vaut 0,8 m](img/mru-graphe-ex1.svg)

**Sur le graphe.**

- **À gauche.** Les positions relevées toutes les 0,1 s sont de plus en plus espacées : la pièce parcourt chaque intervalle plus vite que le précédent.
- **À droite.** La vitesse croît en ligne droite, avec une pente $g$ ; l'aire orange entre 0 et ≈ 0,40 s vaut 0,8 m.
- **Interprétation.** L'aire sous la courbe de vitesse redonne la hauteur de l'établi : le calcul est cohérent.

## Exercice 3 — Une course trop courte pour un palier

**Difficulté : 3/5**

Un axe doit parcourir 90 mm. Son accélération et sa décélération sont limitées à 3 m/s², et sa vitesse à 0,6 m/s. Le programmeur prévoit un profil trapézoïdal.

1. Calculer la distance nécessaire pour atteindre 0,6 m/s depuis l'arrêt.
2. La décélération étant symétrique, l'axe peut-il atteindre sa vitesse maximale et la garder sur un palier ?
3. Sinon, quelle vitesse maximale l'axe atteint-il réellement, et quelle est la durée du déplacement ?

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

**Étape 1, distance d'accélération.** Relation sans le temps :

$$v^2 - v_0^2 = 2 \, a \, \Delta x$$

On remplace $v_0$ par 0 :

$$v^2 = 2 \, a \, \Delta x$$

On divise les deux membres par $2 \, a$ :

$$\Delta x = \frac{v^2}{2 \, a}$$

Application numérique :

$$\Delta x = \frac{0{,}6^2}{2 \times 3} = 0{,}06 \text{ m}$$

**Étape 2, comparaison.** Accélérer puis freiner demande $2 \, \Delta x = 0{,}12$ m, plus que $L = 0{,}090$ m : pas de palier.

**Étape 3, vitesse maximale.** L'accélération et la décélération ont la même valeur et la même variation de vitesse : elles se font sur la même distance, donc l'axe accélère sur $L / 2$ :

$$v_{\max}^2 - 0 = 2 \, a \, \frac{L}{2}$$

Le 2 du numérateur et le 2 du dénominateur se simplifient :

$$v_{\max}^2 = a \, L$$

On prend la racine carrée des deux membres, la vitesse étant positive :

$$v_{\max} = \sqrt{a \, L}$$

Application numérique :

$$v_{\max} = \sqrt{3 \times 0{,}090} \approx 0{,}520 \text{ m/s}$$

**Étape 4, durée.** Pendant l'accélération, $v_{\max} = a \, t_1$ ; on divise par $a$ :

$$t_1 = \frac{v_{\max}}{a}$$

Le freinage dure autant que l'accélération :

$$t = 2 \, t_1 = \frac{2 \, v_{\max}}{a}$$

Application numérique :

$$t = \frac{2 \times 0{,}520}{3} \approx 0{,}346 \text{ s}$$

**Contrôle par l'aire du triangle.**

$$L = \frac{1}{2} \, t \, v_{\max} = \frac{1}{2} \times 0{,}346 \times 0{,}520 \approx 0{,}090 \text{ m}$$

**Conclusion.** Profil triangulaire : $v_{\max} \approx 0{,}52$ m/s et $t \approx 0{,}35$ s.

:::

```python run
from math import sqrt
a, v_limit, stroke = 3, 0.6, 0.090
d_acc = v_limit**2 / (2 * a)
print(f"distance pour atteindre 0,6 m/s : {d_acc * 1000:.0f} mm ; accélérer puis freiner : {2 * d_acc * 1000:.0f} mm")
if 2 * d_acc > stroke:
    v_max = sqrt(a * stroke)
    t1 = v_max / a
    t = 2 * t1
    print(f"pas de palier : v max réelle = {v_max:.3f} m/s ; durée = {t:.3f} s")
    print(f"contrôle, aire du triangle : {0.5 * t * v_max * 1000:.1f} mm")
```

![Course de 90 mm : monter à 0,6 m/s puis redescendre aussitôt (triangle gris en pointillés, sommet à 0,2 s, fin à 0,4 s) exigerait déjà 120 mm ; le profil réel est un triangle qui culmine à ≈ 0,52 m/s à ≈ 0,17 s et s'arrête à ≈ 0,35 s, d'aire 90 mm](img/mru-graphe-ex2.svg)

**Sur le graphe.**

- **Triangle gris.** C'est le plus court profil qui atteint la vitesse maximale, en rouge : 0,6 m/s à 0,2 s, puis l'arrêt à 0,4 s, sans palier. Son aire, 120 mm, dépasse déjà la course.
- **Triangle bleu.** C'est le profil réel : il culmine à ≈ 0,52 m/s, et son aire orange vaut exactement 90 mm.
- **Interprétation.** Sur une course trop courte, l'axe n'atteint jamais sa vitesse maximale : il accélère puis freine aussitôt.

## Exercice 4 — Un outil lâché d'une passerelle

**Difficulté : 3/5**

**Énoncé.** Un technicien lâche une clé depuis la passerelle d'un pont roulant, à 5 m au-dessus du sol. On néglige l'action de l'air : la clé est en chute libre, avec $g = 9{,}81$ m/s².

1. Calculer la durée de la chute.
2. Calculer la vitesse de la clé quand elle touche le sol.
3. Un collègue, en bas, réagit au cri « attention ! » au bout de 0,5 s. De quelle hauteur la clé est-elle déjà tombée ?

**Solution**

1. **Durée.** $h = \frac{1}{2}\,g\,t^2$ donne $t = \sqrt{2h / g} = \sqrt{10 / 9{,}81} \approx 1{,}01$ s.
2. **Vitesse.** $v = g\,t \approx 9{,}81 \times 1{,}01 \approx 9{,}9$ m/s, soit près de 36 km/h.
3. **Après 0,5 s.** $0{,}5 \times 9{,}81 \times 0{,}5^2 \approx 1{,}23$ m : la clé a encore à parcourir les trois quarts de la hauteur, mais elle va déjà à 4,9 m/s.

::: demonstration

**Données.** $h = 5$ m ; $v_0 = 0$ ; $a = g = 9{,}81$ m/s² ; temps de réaction 0,5 s.

**On cherche.** La durée de la chute, la vitesse finale et la hauteur parcourue en 0,5 s.

**Raisonnement.** Démonstration directe : on oriente l'axe vers le bas et on applique les relations du mouvement uniformément accéléré avec $a = g$.

**Étape 1, la durée.** On isole $t$ dans $h = \frac{1}{2}\,g\,t^2$ :

$$t = \sqrt{\frac{2\,h}{g}} = \sqrt{\frac{10}{9{,}81}} \approx 1{,}01 \text{ s}$$

**Étape 2, la vitesse.** $v = g\,t \approx 9{,}9$ m/s ; la relation sans le temps donne la même valeur, $v = \sqrt{2\,g\,h} \approx 9{,}9$ m/s.

**Étape 3, la hauteur en 0,5 s.**

$$x = \frac{1}{2} \times 9{,}81 \times 0{,}5^2 \approx 1{,}23 \text{ m}$$

**Conclusion.** La clé tombe en 1,01 s environ et touche le sol à 9,9 m/s ; en 0,5 s, elle a déjà parcouru 1,23 m.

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
print(f"hauteur parcourue en {fr(REACTION_S, 1)} s : {fr(GRAVITY * REACTION_S ** 2 / 2)} m")
```

![Exercice 4 : hauteur parcourue par la clé en chute libre, x = 4,905 t² ; parabole qui atteint 1,23 m à 0,5 s et 5 m à 1,01 s, quand la clé touche le sol à 9,9 m/s](img/mru-chute.svg)

**Sur le graphe.**

- **Courbe bleue.** La hauteur parcourue croît comme le carré du temps.
- **Point orange.** À 0,5 s, la clé n'a parcouru que 1,23 m, moins du quart des 5 m.
- **Point rouge.** Elle touche le sol à 1,01 s environ.
- **Interprétation.** La seconde moitié de la durée couvre les trois quarts de la hauteur : c'est pourquoi le casque reste obligatoire sous une passerelle.

## Exercice 5 — Freiner un chariot sur une distance imposée

**Difficulté : 4/5**

**Énoncé.** Un chariot de 300 kg roule à 1,5 m/s sur un sol horizontal. Son frein exerce une force constante de 450 N, opposée au mouvement ; le poids et la réaction du sol se compensent, et l'on néglige les autres frottements.

1. Avec la deuxième loi de Newton, calculer l'accélération du chariot pendant le freinage.
2. Calculer la distance d'arrêt et la durée du freinage.
3. Une nouvelle consigne impose un arrêt en 0,5 m au plus. Quelle force de freinage faut-il ?

**Solution**

1. **Accélération.** $a = -F / m = -450 / 300 = -1{,}5$ m/s².
2. **Arrêt.** $\Delta x = v_0^2 / (2\,|a|) = 2{,}25 / 3 = 0{,}75$ m, en $t = v_0 / |a| = 1$ s.
3. **Nouvelle consigne.** Il faut $|a| = v_0^2 / (2 \times 0{,}5) = 2{,}25$ m/s², donc $F = 300 \times 2{,}25 = 675$ N.

::: demonstration

**Données.** $m = 300$ kg ; $v_0 = 1{,}5$ m/s ; $F = 450$ N opposée au mouvement ; distance imposée 0,5 m.

**On cherche.** L'accélération, la distance et la durée d'arrêt, puis la force nécessaire.

**Raisonnement.** Démonstration directe : la deuxième loi donne une accélération constante ; on applique ensuite les relations du mouvement uniformément accéléré.

**Étape 1, l'accélération.** Sur l'axe du mouvement, la seule force non compensée vaut $-F$ :

$$a = \frac{-F}{m} = \frac{-450}{300} = -1{,}5 \text{ m/s}^2$$

**Étape 2, la distance d'arrêt.** Avec $v = 0$ dans $v^2 - v_0^2 = 2\,a\,\Delta x$ :

$$\Delta x = \frac{-v_0^2}{2\,a} = \frac{-2{,}25}{-3} = 0{,}75 \text{ m}$$

La durée vient de $0 = v_0 + a\,t$, soit $t = 1{,}5 / 1{,}5 = 1$ s.

**Étape 3, la force nécessaire.** Pour $\Delta x = 0{,}5$ m, la même relation donne $|a| = 2{,}25 / 1 = 2{,}25$ m/s², puis :

$$F = m\,|a| = 300 \times 2{,}25 = 675 \text{ N}$$

**Conclusion.** Le frein actuel arrête le chariot en 0,75 m et 1 s ; pour 0,5 m, il faut 675 N.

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
print(f"arrêt en {fr(START_SPEED ** 2 / (2 * deceleration))} m et {fr(START_SPEED / deceleration, 1)} s")
needed = START_SPEED ** 2 / (2 * TARGET_DISTANCE_M)
print(f"pour {fr(TARGET_DISTANCE_M, 1)} m : a = −{fr(needed)} m/s², F = {fr(MASS_KG * needed, 0)} N")
```

![Exercice 5 : vitesse du chariot pendant le freinage ; avec 450 N, droite de 1,5 m/s à 0 en 1 s, aire 0,75 m ; avec 675 N, droite plus pentue, arrêt en 0,67 s, aire 0,5 m](img/mru-freinage.svg)

**Sur le graphe.**

- **Droite bleue.** Le freinage actuel : arrêt en 1 s ; l'aire sous la droite vaut 0,75 m.
- **Droite orange.** Le freinage à 675 N : plus pentue, elle s'annule vers 0,67 s ; l'aire vaut 0,5 m.
- **Interprétation.** La distance d'arrêt est inversement proportionnelle à la force de freinage : 1,5 fois plus de force, 1,5 fois moins de distance.

## Exercice 6 — Le déplacement d'un axe de machine

**Difficulté : 4/5**

L'axe X d'une machine à commande numérique déplace un chariot qui, avec sa pièce, a une masse de 40 kg. Pour une course de 300 mm, le constructeur impose une accélération et une décélération de 5 m/s² et une vitesse de travail de 1 m/s. On néglige les frottements.

![Axe X d'une machine à commande numérique : le moteur entraîne une vis à billes qui déplace le chariot de 40 kg portant la pièce sur une course de 300 mm, avec a ≤ 5 m/s² et v ≤ 1 m/s](img/mru-montage.svg)

1. Calculer la durée et la distance de la phase d'accélération.
2. En déduire la distance parcourue pendant le palier à 1 m/s, puis sa durée.
3. Calculer la durée totale du déplacement.
4. Calculer la valeur de la force motrice que la vis à billes exerce sur le chariot pendant la phase d'accélération, puis pendant le palier.

**Solution**

1. La durée de l'accélération est $t_1 = v / a = 1 / 5 = 0{,}2$ s, et la distance parcourue vaut :

   $$d_1 = \frac{1}{2} \, a \, t_1^2 = \frac{1}{2} \times 5 \times 0{,}2^2 = 0{,}1 \text{ m} = 100 \text{ mm}$$

2. La décélération, symétrique, consomme aussi 100 mm. Il reste $d_2 = L - 2 \, d_1 = 300 - 2 \times 100 = 100$ mm pour le palier, parcourus à 1 m/s en $t_2 = d_2 / v = 0{,}1 / 1 = 0{,}1$ s.

3. La durée totale vaut $t = 2 \, t_1 + t_2 = 0{,}2 + 0{,}1 + 0{,}2 = 0{,}5$ s.

4. Pendant l'accélération, d'après la deuxième loi de Newton, $F = m \, a = 40 \times 5 = 200$ N. Pendant le palier, la vitesse est constante et les frottements sont négligés : d'après le principe d'inertie, la force motrice est nulle. Pendant la décélération, la vis retient le chariot avec une force de 200 N dirigée vers l'arrière.

::: demonstration

**Données.** $m = 40$ kg ; $L = 0{,}3$ m ; $a = 5$ m/s² ; $v = 1$ m/s ; frottements négligés ; départ et arrivée à l'arrêt.

**On cherche.** Les durées et distances des trois phases, la durée totale $t$ et la force motrice $F$ pendant l'accélération et pendant le palier.

**Raisonnement.** Démonstration directe : des données au résultat, par les relations du mouvement uniformément accéléré, puis la deuxième loi de Newton et le principe d'inertie.

**Étape 1, phase d'accélération.** Avec $v_0 = 0$, la vitesse vaut $v = a \, t_1$ en fin de phase ; on divise par $a$ :

$$t_1 = \frac{v}{a}$$

On reporte dans l'expression de la position :

$$d_1 = \frac{1}{2} \, a \, t_1^2 = \frac{1}{2} \, a \, \frac{v^2}{a^2}$$

On simplifie par $a$ :

$$d_1 = \frac{v^2}{2 \, a}$$

Application numérique :

$$t_1 = \frac{1}{5} = 0{,}2 \text{ s} \qquad d_1 = \frac{1^2}{2 \times 5} = 0{,}1 \text{ m}$$

**Étape 2, palier.** La décélération est symétrique de l'accélération :

$$d_2 = L - 2 \, d_1$$

Le palier est parcouru à vitesse constante, $d_2 = v \, t_2$ ; on divise par $v$ :

$$t_2 = \frac{d_2}{v}$$

Application numérique :

$$d_2 = 0{,}3 - 2 \times 0{,}1 = 0{,}1 \text{ m} \qquad t_2 = \frac{0{,}1}{1} = 0{,}1 \text{ s}$$

**Étape 3, durée totale.**

$$t = 2 \, t_1 + t_2 = 2 \times 0{,}2 + 0{,}1 = 0{,}5 \text{ s}$$

**Étape 4, force motrice.** Deuxième loi de Newton sur l'axe du mouvement :

$$F = m \, a = 40 \times 5 = 200 \text{ N}$$

Pendant le palier, la vitesse est constante et les frottements sont négligés : d'après le principe d'inertie, les forces se compensent, donc la force motrice est nulle, $F = 0$.

**Conclusion.** $t = 0{,}5$ s ; $F = 200$ N pendant l'accélération, $F = 0$ pendant le palier.

:::

```python run
m, a, v, stroke = 40, 5, 1.0, 0.300
t1 = v / a
d1 = 0.5 * a * t1**2
d2 = stroke - 2 * d1
t2 = d2 / v
print(f"accélération : {t1:.2f} s sur {d1 * 1000:.0f} mm")
print(f"palier : {t2:.2f} s sur {d2 * 1000:.0f} mm")
print(f"durée totale : {2 * t1 + t2:.2f} s")
print(f"force motrice : {m * a:.0f} N à l'accélération, 0 N au palier, {-m * a:.0f} N au freinage")
```

![Profil de la course de 300 mm : 0,2 s d'accélération sur 100 mm avec une force de 200 N, 0,1 s de palier sur 100 mm sans force, 0,2 s de décélération sur 100 mm avec −200 N ; la position atteint 0,3 m à 0,5 s](img/mru-graphe-ex3.svg)

**Sur le graphe.**

- **En haut.** Les trois aires colorées sous le trapèze de vitesse valent chacune 100 mm.
- **En bas.** La position décrit un arc de parabole, une droite au palier, puis un arc qui s'aplatit jusqu'à 0,3 m.
- **Forces.** Le moteur ne pousse ou ne retient le chariot que pendant les phases où la vitesse varie.
- **Interprétation.** L'accélération et la décélération consomment à elles deux les deux tiers de la course.

## Exercice 7 — Choisir l'accélération d'un axe (exercice pivot : temps de cycle et effort moteur)

**Difficulté : 5/5**

**Énoncé.** L'axe d'un robot cartésien déplace une charge de 60 kg sur 0,4 m, avec un profil trapézoïdal symétrique : accélération $a$ depuis l'arrêt, palier à 0,8 m/s, décélération $a$ jusqu'à l'arrêt. Le déplacement doit durer 0,75 s au plus, et le moteur ne peut pas exercer plus de 240 N sur la charge. On néglige les frottements.

![Exercice 7 : axe de robot cartésien qui déplace une charge de 60 kg sur 0,4 m ; profil trapézoïdal : accélération a, palier à 0,8 m/s, décélération a ; durée maximale 0,75 s ; force motrice maximale 240 N](img/mru-axe.svg)

**Rappel.** [La vitesse est la dérivée de la position](../../mathematiques/fil-1-linearite/derivation-vitesse.md) : si $x(t) = \frac{1}{2}\,a\,t^2$, alors $v(t) = x'(t) = a\,t$.

**Rappel.** [Une fonction du second degré](../../mathematiques/fil-1-linearite/polynomes-second-degre.md) $t \mapsto \frac{1}{2}\,a\,t^2$, avec $a > 0$, est croissante pour $t \geq 0$ : à une distance donnée correspond un seul instant positif.

1. Pour $a = 2$ m/s², calculer la durée et la distance de l'accélération, vérifier qu'il y a un palier, puis calculer la durée totale.
2. Montrer que, tant qu'il y a un palier, la durée totale vaut $T(a) = \dfrac{d}{v} + \dfrac{v}{a}$.
3. Quelle accélération minimale respecte 0,75 s ? Quelle accélération maximale le moteur permet-il ?
4. Choisir l'accélération.

**Solution**

1. **Pour 2 m/s².** $t_1 = v / a = 0{,}4$ s et $d_1 = 0{,}5 \times 2 \times 0{,}4^2 = 0{,}16$ m. Accélération et décélération couvrent 0,32 m, moins que 0,4 m : il reste un palier de 0,08 m, parcouru en 0,1 s. Durée totale $0{,}4 + 0{,}1 + 0{,}4 = 0{,}9$ s : trop lent.
2. **Formule.** $T = 2\,\dfrac{v}{a} + \dfrac{d - v^2 / a}{v} = \dfrac{d}{v} + \dfrac{v}{a}$.
3. **Limites.** $0{,}5 + 0{,}8 / a \leq 0{,}75$ donne $a \geq 3{,}2$ m/s². Le moteur impose $60\,a \leq 240$, soit $a \leq 4$ m/s².
4. **Choix.** À 3,5 m/s², $T \approx 0{,}73$ s et $F = 210$ N : les deux contraintes sont tenues avec une marge.

**Décision : régler l'accélération de l'axe à 3,5 m/s² ; le déplacement dure environ 0,73 s et le moteur ne fournit que 210 N sur 240 N.**

::: demonstration

**Données.** $m = 60$ kg ; $d = 0{,}4$ m ; $v = 0{,}8$ m/s ; durée maximale 0,75 s ; force maximale 240 N.

**On cherche.** La durée totale en fonction de $a$, puis la plage de $a$ qui respecte les deux contraintes.

**Raisonnement.** Démonstration directe : on découpe le profil en trois phases, on exprime chaque durée en fonction de $a$, puis on traduit les deux contraintes en inéquations sur $a$.

**Étape 1, l'accélération.** Avec $x(t) = \frac{1}{2}\,a\,t^2$, la vitesse est la dérivée $v(t) = a\,t$. Elle atteint $v$ à $t_1 = v / a$, après la distance :

$$d_1 = \frac{1}{2}\,a\,t_1^2 = \frac{v^2}{2\,a}$$

**Étape 2, le palier.** La décélération, symétrique, prend la même durée et la même distance. Il reste pour le palier :

$$d_2 = d - \frac{v^2}{a} \qquad t_2 = \frac{d_2}{v} = \frac{d}{v} - \frac{v}{a}$$

**Étape 3, la durée totale.** On additionne les trois phases :

$$T = 2\,\frac{v}{a} + \frac{d}{v} - \frac{v}{a} = \frac{d}{v} + \frac{v}{a}$$

**Étape 4, les contraintes.** Pour la durée, on écrit :

$$\frac{0{,}4}{0{,}8} + \frac{0{,}8}{a} \leq 0{,}75$$

ce qui équivaut à :

$$\frac{0{,}8}{a} \leq 0{,}25 \quad \text{soit} \quad a \geq 3{,}2 \text{ m/s}^2$$

Pour la force, la deuxième loi donne $m\,a \leq 240$, donc $a \leq 4$ m/s². Sur cette plage, $v^2 / a \leq 0{,}2$ m, moins que 0,4 m : le palier existe bien.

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
    print(f"a = {fr(acceleration, 1)} m/s² : palier {fr(plateau)} m, T = {fr(total_time(acceleration))} s, F = {fr(MASS_KG * acceleration, 0)} N")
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
- **Interprétation.** Au-delà de 3 m/s², chaque m/s² supplémentaire ne gagne que quelques centièmes de seconde, alors qu'il coûte 60 N au moteur.

# Ce qu'il faut retenir

- L'accélération est la variation de vitesse par unité de temps ; elle est constante dans un mouvement uniformément accéléré.
  - $\boldsymbol{a = \dfrac{\Delta v}{\Delta t}}$
- La vitesse varie en ligne droite, la position suit un arc de parabole.
  - $\boldsymbol{v(t) = v_0 + a \, t}$
  - $\boldsymbol{x(t) = x_0 + v_0 \, t + \tfrac{1}{2} \, a \, t^2}$
- Quand la durée n'est pas connue, on relie directement vitesse et distance.
  - $\boldsymbol{v^2 - v_0^2 = 2 \, a \, (x - x_0)}$
- En chute libre, l'accélération est la même pour tous les objets, quelle que soit leur masse.
  - $\boldsymbol{a = g \approx 9{,}81 \text{ m/s}^2}$
- La distance parcourue est l'aire sous la courbe de la vitesse ; pour un axe de machine, c'est l'aire du trapèze.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une vitesse après une durée | $v = v_0 + a \, t$ | Les formules |
| Calculer une distance après une durée | $x = x_0 + v_0 t + \frac{1}{2} a t^2$ | Les formules |
| Relier vitesse et distance sans la durée | $v^2 - v_0^2 = 2 \, a \, \Delta x$ | Exemple travaillé |
| Calculer une distance d'arrêt | $\Delta x = v_0^2 / (2 \lvert a \rvert)$ | Exemple travaillé |
| Calculer vitesse et distance d'un démarrage | $v = a\,t$, $x = \frac{1}{2} a t^2$ | Exercice 1 |
| Étudier une chute libre | $a = g$, $v = \sqrt{2 g h}$ | Exercice 2 |
| Savoir si un palier existe | comparer $2 \times v^2 / (2a)$ à la course | Exercice 3 |
| Calculer une durée de chute | $t = \sqrt{2h / g}$ | Exercice 4 |
| Dimensionner un frein pour une distance d'arrêt | $F = m\,v_0^2 / (2\,\Delta x)$ | Exercice 5 |
| Calculer la force qui accélère un chariot | $F \approx m \, \Delta v / \Delta t$ | Exercice 6 |
| Choisir l'accélération d'un profil trapézoïdal | $T = d / v + v / a$ et $m\,a \leq F_{\max}$ | Exercice 7 |

# Ressources et liens

- [Vidéos : mouvement rectiligne uniformément accéléré en Première (YouTube)](https://www.youtube.com/results?search_query=mouvement+rectiligne+uniform%C3%A9ment+acc%C3%A9l%C3%A9r%C3%A9+premi%C3%A8re+physique)
- [Vidéos : la chute libre et la deuxième loi de Newton (YouTube)](https://www.youtube.com/results?search_query=chute+libre+deuxi%C3%A8me+loi+de+Newton+premi%C3%A8re)
- [Vidéos : profil de vitesse trapézoïdal d'un axe de machine (YouTube)](https://www.youtube.com/results?search_query=profil+de+vitesse+trap%C3%A9zo%C3%AFdal+axe+commande+num%C3%A9rique)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
