---
id: Timmy-PHY-MVT-MPAR-001
titre: Mouvement dans le champ de pesanteur et sur un plan incliné
niveau: intermediaire
classe: Terminale
tags: [terminale, vecteur accélération, deuxième loi de Newton, champ de pesanteur, équations horaires, trajectoire parabolique, plan incliné]
ordre: 4
resume: Avec la deuxième loi de Newton, ΣF = m a, on obtient le vecteur accélération, puis, par primitives successives, les équations horaires du mouvement. Dans un champ de pesanteur uniforme, le mouvement se décompose en un mouvement uniforme horizontal et une chute libre verticale ; sur un plan incliné, on projette les forces dans un repère lié au plan.
---

> **Fil rouge 2 (mouvement)** · **Vient de** : [mouvement uniformément accéléré et chute libre](mrua-chute-libre.md) (1ère) · outil maths : [la dérivée, vitesse d'une fonction](../../mathematiques/fil-1-linearite/derivation-vitesse.md), [trigonométrie](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) · **Sert à** : [cinématique du point et du solide](cinematique-point-solide.md) (BUT), [dynamique du solide](dynamique-solide.md) (BUT)

> **Programme officiel** · Programme de spécialité physique-chimie de terminale générale (BO spécial n° 8 du 25 juillet 2019) · « Mouvement et interactions » : vecteurs position, vitesse et accélération, deuxième loi de Newton, mouvement dans un champ uniforme

# Ce que la notion représente

## Position, vitesse, accélération

<!-- zone-niveau position-vitesse-acceleration : Seconde → Terminale -->
::: niveau Seconde
Pour décrire le mouvement d'un point $M$, on choisit d'abord un **référentiel**, par exemple le sol de l'atelier, et on y fixe un repère : une origine $O$, un axe horizontal $x$ et un axe vertical $y$, orienté vers le haut. À chaque instant, la position du point est donnée par ses deux **coordonnées** $x$ et $y$, en mètres.

Prenons la goutte de lubrifiant de l'exemple travaillé, lancée horizontalement à 2 m/s depuis 1,25 m de haut, et photographiée toutes les 0,1 s (chronophotographie). Entre deux images voisines $M$ et $M'$, la flèche qui va de $M$ à $M'$ est le **vecteur déplacement** $\overrightarrow{MM'}$. En le divisant par la durée $\Delta t = 0{,}1$ s, on obtient une bonne approximation du **vecteur vitesse** $\vec{v}$ :

- horizontalement, la goutte avance de 0,2 m à chaque image, soit $0{,}2 / 0{,}1 = 2$ m/s : cette partie de la vitesse ne change pas ;
- verticalement, on mesure qu'elle descend de ≈ 0,049 m entre 0 et 0,1 s, mais de ≈ 0,441 m entre 0,4 et 0,5 s : la vitesse moyenne de descente passe de ≈ 0,49 m/s ($0{,}049 / 0{,}1$) à ≈ 4,41 m/s ($0{,}441 / 0{,}1$).

Le vecteur vitesse change donc de valeur et de direction au cours de la chute. La grandeur qui mesure de combien la vitesse change chaque seconde s'appelle l'**accélération**. Elle n'est pas au programme de Seconde : en Première, on calcule ce changement par seconde, $\Delta v / \Delta t$, sans encore lui donner ce nom, puis la Terminale définit exactement l'accélération.
:::

::: niveau Première
On décrit le mouvement d'un point $M$ dans un repère $(O \,;\, \vec{i}, \vec{j})$ lié au référentiel d'étude, l'axe $(Oy)$ étant vertical vers le haut. Sur une chronophotographie, deux positions voisines $M$ et $M'$, séparées d'une durée $\Delta t$ courte, donnent le **vecteur vitesse** approché $\vec{v} \approx \dfrac{\overrightarrow{MM'}}{\Delta t}$.

Entre deux instants voisins, le vecteur vitesse lui-même varie : on construit le **vecteur variation de vitesse** $\Delta\vec{v} = \vec{v}' - \vec{v}$. Pour la goutte de l'exemple travaillé, lancée horizontalement à 2 m/s, la coordonnée horizontale $v_x$ reste égale à 2 m/s, tandis que, d'après les positions mesurées, la coordonnée verticale $v_y$ diminue de 0,981 m/s toutes les 0,1 s. Le quotient $\Delta v_y / \Delta t = -0{,}981 / 0{,}1 = -9{,}81$ m/s² indique de combien la vitesse change en une seconde. Le programme de Première ne lui donne pas de nom : en Terminale, il donne une valeur approchée de l'accélération, l'**accélération moyenne** entre les deux instants.

Quand $\Delta t$ devient de plus en plus petit, ces quotients se rapprochent d'un **nombre dérivé**, notion du programme de mathématiques de Première. La Terminale définira ainsi la vitesse comme la dérivée de la position, et l'accélération comme la dérivée de la vitesse.
:::

::: niveau Terminale
En Terminale, on décrit le mouvement d'un point $M$ dans un repère $(O \,;\, \vec{i}, \vec{j})$ lié au référentiel d'étude par trois vecteurs, chacun dérivé du précédent par rapport au temps :

- le **vecteur position** $\overrightarrow{OM}$, de coordonnées $x(t)$ et $y(t)$ ;
- le **vecteur vitesse** $\vec{v} = \dfrac{\mathrm{d}\overrightarrow{OM}}{\mathrm{d}t}$, de coordonnées $v_x = \dfrac{\mathrm{d}x}{\mathrm{d}t}$ et $v_y = \dfrac{\mathrm{d}y}{\mathrm{d}t}$ ;
- le **vecteur accélération** $\vec{a} = \dfrac{\mathrm{d}\vec{v}}{\mathrm{d}t}$.

Le quotient $\Delta v / \Delta t$ de Première, une accélération moyenne, devient ainsi une grandeur instantanée, qui peut varier en valeur et en direction.
:::

::: facile
On décrit le mouvement avec 3 flèches.
La **position** dit où est le point.
La **vitesse** est la dérivée de la position.
L'**accélération** est la dérivée de la vitesse.
:::

## La deuxième loi de Newton

Dans un **référentiel galiléen**, la somme des forces extérieures appliquées à un système de masse constante est égale au produit de sa masse par son vecteur accélération :

$$\sum \vec{F}_{\text{ext}} = m \, \vec{a}$$

<!-- zone-niveau methode-resolution : Seconde → Terminale -->
::: niveau Seconde
Cette relation, la **deuxième loi de Newton**, n'est pas au programme de Seconde. En Seconde, on dispose du **principe d'inertie** et de sa contraposée : si le vecteur vitesse d'un système varie, les forces qui s'exercent sur lui ne se compensent pas. C'est le cas de la goutte de l'exemple travaillé : seul son poids agit sur elle, $P = m \, g$, vertical et vers le bas, et sa vitesse de descente augmente.

La deuxième loi dit en plus **de combien** la vitesse change. Quand le poids agit seul, la vitesse verticale augmente de 9,81 m/s chaque seconde, soit 0,981 m/s toutes les 0,1 s, quelle que soit la masse de la goutte. Ce calcul sera fait en Première, sous une forme approchée, puis en Terminale avec la relation exacte ; la Terminale précisera aussi que la loi vaut dans un référentiel dit galiléen, ce que le référentiel terrestre est pour les mouvements courts de l'atelier.

La méthode suit toujours le même ordre : on définit le **système** (la goutte) et le **référentiel** (le sol de l'atelier), on fait l'**inventaire des forces** (ici le poids seul), on en déduit comment la vitesse change, puis on remonte à la position. Exemple : partie à 1,25 m de haut sans vitesse verticale, la goutte a au bout de $t$ secondes une vitesse de descente de $9{,}81 \times t$ m/s ; on établira en Terminale que sa hauteur vaut alors $y = 1{,}25 - 4{,}905 \, t^2$, en mètres. On peut déjà le contrôler : à $t = 0{,}1$ s, $y = 1{,}25 - 0{,}049\,05 \approx 1{,}201$ m, la position de la deuxième image de la chronophotographie. Retrouver la position à partir de la vitesse s'appelle chercher une **primitive** : c'est une notion du programme de mathématiques de Terminale. Les valeurs de départ, 1,25 m de haut et 2 m/s à l'horizontale, sont les **conditions initiales**.
:::

::: niveau Première
En Première, on écrit cette loi sous une forme approchée, pour une durée $\Delta t$ courte : $\sum \vec{F} \approx m \, \dfrac{\Delta \vec{v}}{\Delta t}$. Pour une même somme des forces, la variation de vitesse est d'autant plus faible que la masse est grande : c'est le **rôle de la masse**. Exemple de l'exercice 3 : sur un plan incliné à 15° sans frottement, la seule force non compensée est la partie du poids le long du plan, ≈ 5,08 N, sur une pièce de 2 kg ; d'où $\Delta v / \Delta t \approx 5{,}08 / 2 \approx 2{,}54$ m/s². La Terminale remplace le quotient $\Delta \vec{v} / \Delta t$ par le vecteur accélération $\vec{a}$, et précise que la loi vaut dans un **référentiel galiléen** ; le référentiel terrestre l'est pour les mouvements courts de l'atelier.

La méthode suit toujours le même ordre : on définit le système et le référentiel, on fait le **bilan des forces**, on applique la deuxième loi pour obtenir la variation de vitesse par seconde, puis on remonte à la vitesse et à la position. Avec la dérivation du programme de mathématiques de Première, on vérifie le résultat pour la goutte de l'exemple travaillé : la hauteur $y(t) = 1{,}25 - 4{,}905 \, t^2$ a pour dérivée $-9{,}81 \, t$, la vitesse verticale, qui a elle-même pour dérivée $-9{,}81$ m/s². Faire le chemin inverse, retrouver une fonction dont on connaît la dérivée, c'est chercher une **primitive** : notion du programme de mathématiques de Terminale. Les valeurs à $t = 0$, 1,25 m de haut et 2 m/s à l'horizontale, sont les **conditions initiales**.
:::

::: niveau Terminale
Le référentiel terrestre est considéré comme galiléen pour les mouvements de courte durée étudiés à l'atelier.

La méthode de résolution est toujours la même : on définit le système et le référentiel, on fait le **bilan des forces**, on applique la deuxième loi de Newton pour obtenir $\vec{a}$, puis on remonte à $\vec{v}$ et à $\overrightarrow{OM}$ par **primitives successives**, en utilisant les **conditions initiales**.
:::

::: facile
La somme des forces = masse × accélération.
C'est la **2e loi de Newton**.
On fait d'abord la liste des forces.
On applique la loi.
On trouve l'accélération.
:::

## Mouvement dans un champ de pesanteur uniforme

<!-- zone-niveau decomposition-parabole : Seconde → Terminale -->
::: niveau Seconde
On lance un objet, appelé **projectile**, et on néglige l'action de l'air : la seule force qui s'exerce sur lui est son **poids** $\vec{P}$, vertical, vers le bas, de valeur $P = m \, g$ avec $g = 9{,}81$ N/kg. On dit qu'il est en **chute libre**.

On regarde séparément ce qui se passe à l'horizontale et à la verticale, sur la chronophotographie du lancer horizontal à 2 m/s depuis 1,25 m de haut (dessin ci-dessous) :

- **à l'horizontale**, aucune force n'agit, puisque le poids est vertical. Comme le dit le principe d'inertie, la vitesse horizontale ne change pas : les positions avancent de 0,2 m toutes les 0,1 s, le mouvement horizontal est **uniforme** ;
- **à la verticale**, le poids n'est compensé par rien : la vitesse de descente augmente. Les positions descendent de ≈ 0,049 m, puis ≈ 0,147 m, ≈ 0,245 m, ≈ 0,343 m et ≈ 0,441 m d'une image à la suivante : on retrouve la chute libre verticale du cours de Seconde, ici sans vitesse initiale verticale.

Ces deux mouvements se font en même temps, sans se gêner. La trajectoire obtenue a la forme de la courbe de la fonction carré du cours de mathématiques, retournée vers le bas : on l'appelle une **parabole**. Pour ce lancer, on montrera en Terminale que son équation est $y \approx 1{,}25 - 1{,}226 \, x^2$, avec $x$ et $y$ en mètres. Le poids est souvent décrit par le **champ de pesanteur** $\vec{g}$, une notion vue en Première.
:::

::: niveau Première
Un projectile qui n'est soumis qu'à son poids $\vec{P} = m \, \vec{g}$ est en **chute libre**. Près du sol de l'atelier, le **champ de pesanteur** $\vec{g}$ est le même en tout point : vertical, vers le bas, de valeur $g = 9{,}81$ N/kg. On dit qu'il est **uniforme**.

D'après la deuxième loi de Newton, $m \, \vec{g} \approx m \, \dfrac{\Delta \vec{v}}{\Delta t}$ : la variation du vecteur vitesse $\Delta\vec{v}$ pendant une durée $\Delta t$ a la direction et le sens du poids. Elle est verticale, vers le bas, et vaut $g \, \Delta t$ quelle que soit la masse ; ici, l'égalité est même exacte, car le poids ne change pas pendant la chute. Pour le lancer horizontal à 2 m/s depuis 1,25 m de haut (dessin ci-dessous), en 0,1 s, la vitesse verticale gagne 0,981 m/s vers le bas.

- **Selon l'axe horizontal**, aucune force n'agit : la coordonnée $v_x$ reste égale à 2 m/s et le mouvement horizontal est **uniforme** ; les positions avancent de 0,2 m à chaque image.
- **Selon l'axe vertical**, la coordonnée $v_y$ diminue de 9,81 m/s chaque seconde : c'est une **chute libre**, et les positions descendent de plus en plus vite.

Ces deux mouvements se déroulent en même temps, sans s'influencer. Leur combinaison donne une trajectoire en forme de **parabole**, la courbe d'une fonction polynôme du second degré : ici $y \approx 1{,}25 - 1{,}226 \, x^2$, équation que l'on établira en Terminale.
:::

::: niveau Terminale
Un projectile qui n'est soumis qu'à son poids a pour accélération $\vec{a} = \vec{g}$, verticale et dirigée vers le bas.

Selon l'axe horizontal, aucune force n'agit : la coordonnée $v_x$ reste constante et le mouvement horizontal est **uniforme**. Selon l'axe vertical, l'accélération vaut $-g$ : c'est une **chute libre**.

Ces deux mouvements se déroulent en même temps, sans s'influencer ; leur combinaison donne une trajectoire en forme de **parabole**.
:::

![Lancer horizontal à 2 m/s depuis 1,25 m, une position toutes les 0,1 s : projetées sur l'axe horizontal, les positions sont régulièrement espacées ; projetées sur l'axe vertical, elles s'espacent de plus en plus ; la trajectoire est une parabole](img/par-decomposition.svg)

::: facile
On lance un objet.
Seul son poids agit sur lui.
À l'horizontale, sa vitesse reste la même.
À la verticale, il accélère vers le bas.
Sa trajectoire est une **parabole**.
:::

## Le plan incliné

<!-- zone-niveau plan-incline : Seconde → Terminale -->
::: niveau Seconde
Pour une pièce qui glisse sur un plan incliné d'un angle $\alpha$ avec l'horizontale, on ne prend pas un axe horizontal et un axe vertical : on choisit un repère **lié au plan**, avec un axe $x$ le long de la pente, vers le bas, et un axe $y$ perpendiculaire au plan. Dans ce repère, le mouvement se fait sur un seul axe, l'axe $x$.

Le poids $\vec{P}$, vertical, est penché par rapport à ces deux axes. On le remplace par deux vecteurs qui, mis bout à bout, donnent $\vec{P}$ : l'un le long de la pente, l'autre perpendiculaire au plan. Ils forment avec $\vec{P}$ un triangle rectangle dont $\vec{P}$ est l'hypoténuse, et l'angle entre $\vec{P}$ et la perpendiculaire au plan vaut lui aussi $\alpha$. Avec le sinus et le cosinus du triangle rectangle du cours de mathématiques, pour la pièce de 2 kg de l'exercice 3, de poids $P = 2 \times 9{,}81 = 19{,}62$ N, sur un plan incliné à 15° :

- la partie le long de la pente vaut $P \sin \alpha = 19{,}62 \times \sin 15° \approx 5{,}08$ N : c'est elle qui entraîne la pièce vers le bas de la pente ;
- la partie perpendiculaire au plan vaut $P \cos \alpha = 19{,}62 \times \cos 15° \approx 18{,}95$ N : elle appuie la pièce contre le plan.

Le plan agit sur la pièce par une force de contact, la **réaction**. Sa partie perpendiculaire au plan, notée $R_N$, compense exactement l'appui : ≈ 18,95 N. Si le contact n'est pas parfaitement glissant, le plan exerce aussi une force le long de la pente, $R_T$, qui freine la pièce : c'est le **frottement**. Le frottement n'est pas une notion du programme de physique-chimie de Seconde : le mot apparaît en Première. Sa valeur pendant le glissement, donnée par le [modèle de Coulomb](../fil-1-forces-equilibre/frottement-adherence.md), n'est au programme de physique-chimie d'aucune classe de la voie générale : elle est étudiée en Terminale dans la spécialité sciences de l'ingénieur.
:::

::: niveau Première
Pour un solide qui glisse sur un plan incliné d'un angle $\alpha$, on choisit un repère orthonormé **lié au plan** : un axe $(Ox)$ le long de la ligne de plus grande pente, vers le bas, et un axe $(Oy)$ perpendiculaire au plan.

On **projette** alors le poids sur chacun des axes : on trace le projeté orthogonal de la flèche de $\vec{P}$ sur chaque axe, la projection orthogonale qui sert aussi à définir le produit scalaire en mathématiques de Première. La flèche de $\vec{P}$ et ses deux projetés forment un triangle rectangle dont $\vec{P}$ est l'hypoténuse, et l'angle entre $\vec{P}$ et l'axe $(Oy)$ vaut $\alpha$. On obtient une composante $P \sin \alpha$ qui entraîne le solide le long du plan, et une composante $P \cos \alpha$ qui l'appuie contre lui. Pour la pièce de 2 kg de l'exercice 3, sur un plan à 15°, $P = 19{,}62$ N donne $P \sin \alpha \approx 5{,}08$ N et $P \cos \alpha \approx 18{,}95$ N.

La réaction du plan a une composante normale $R_N$, perpendiculaire au plan, et une composante tangentielle $R_T$ : le **frottement**, l'exemple de force non conservative du programme de Première. Pendant le glissement, le [modèle de Coulomb](../fil-1-forces-equilibre/frottement-adherence.md) donne $R_T = f \, R_N$, où $f$ est le coefficient de frottement. Ce modèle n'est au programme de physique-chimie ni en Première ni en Terminale : il est étudié en Terminale dans la spécialité sciences de l'ingénieur, et on s'en sert ici comme d'une règle de proportionnalité. Avec $f = 0{,}15$, comme dans l'exercice 6, le frottement vaut $0{,}15 \times 18{,}95 \approx 2{,}84$ N : il reste $5{,}08 - 2{,}84 \approx 2{,}24$ N pour entraîner la pièce, d'où $\Delta v / \Delta t \approx 2{,}24 / 2 \approx 1{,}12$ m/s².
:::

::: niveau Terminale
Pour un solide qui glisse sur un plan incliné, on choisit un repère **lié au plan** : un axe $(Ox)$ le long de la ligne de plus grande pente, un axe $(Oy)$ perpendiculaire au plan.

Le poids se décompose alors en une composante $P \sin \alpha$ qui entraîne le solide le long du plan, et une composante $P \cos \alpha$ qui l'appuie contre lui.

La réaction du plan a une composante normale $R_N$ et une composante tangentielle $R_T$, le frottement, décrite par le [modèle de Coulomb](../fil-1-forces-equilibre/frottement-adherence.md). Le programme de physique-chimie de Terminale ne nomme ni le plan incliné ni le frottement : le plan incliné est ici une application de la deuxième loi de Newton, et le modèle de Coulomb vient de la spécialité sciences de l'ingénieur de Terminale.
:::

```mermaid
flowchart TB
    B["Bilan des forces"] --> N["Deuxième loi :<br/>ΣF = m a"]
    N --> A["Vecteur<br/>accélération"]
    A --> V["Primitive :<br/>vecteur vitesse"]
    V --> P["Primitive :<br/>vecteur position"]
    P --> T["Équation de<br/>la trajectoire"]
```

> **À retenir** : la deuxième loi de Newton donne le vecteur accélération ; deux primitives successives, avec les conditions initiales, donnent la vitesse puis la position. Dans le champ de pesanteur, le mouvement horizontal est uniforme et le mouvement vertical est une chute libre : la trajectoire est une parabole.

::: facile
Une pièce glisse sur une pente.
On choisit un axe le long de la pente.
Une partie du poids tire la pièce vers le bas de la pente.
L'autre partie appuie la pièce contre la pente.
Le frottement freine la pièce.
:::

# Les formules

## Équations horaires d'un projectile

Le projectile part de $(0 \,;\, y_0)$ avec une vitesse $v_0$ faisant un angle $\theta$ avec l'horizontale ; l'axe $(Oy)$ est orienté vers le haut. La deuxième loi de Newton donne $a_x = 0$ et $a_y = -g$ ; une première primitive donne la vitesse, une seconde la position :

$$v_x(t) = v_0 \cos \theta \qquad v_y(t) = -g \, t + v_0 \sin \theta$$

$$x(t) = v_0 \cos \theta \; t \qquad y(t) = -\frac{1}{2} \, g \, t^2 + v_0 \sin \theta \; t + y_0$$

Pour un **lancer horizontal** depuis la hauteur $h$, on a $\theta = 0$. En éliminant le temps grâce à $t = x / v_0$, on obtient l'**équation de la trajectoire** :

$$y = h - \frac{g}{2 \, v_0^2} \, x^2$$

Ces équations sont démontrées pas à pas dans la démonstration de l'exercice 2 (étapes 1 à 3).

**Ce que cela représente.**

- **Données.** La vitesse initiale $v_0$, la hauteur de départ et l'intensité de la pesanteur $g$.
- **Méthode.** On isole $t = x / v_0$ dans $x(t)$, puis on le remplace dans $y(t)$.
- **Résultat.** $y = h - k \, x^2$ avec $k = g / (2 \, v_0^2)$ : une parabole tournée vers le bas.
- **Interprétation.** C'est la courbe que l'on tracerait en reliant les positions d'une chronophotographie.

## Glissement sur un plan incliné

Pour un solide qui glisse vers le bas d'un plan incliné d'un angle $\alpha$, avec un coefficient de frottement $f$, la deuxième loi de Newton projetée dans le repère lié au plan donne :

$$R_N = m \, g \cos \alpha \qquad a = g \sin \alpha - f \, g \cos \alpha$$

Ces relations sont démontrées pas à pas dans la démonstration de l'exercice 3 (sans frottement) et de l'exercice 6 (avec frottement, étape 2).

**Ce que cela représente.**

- **Données.** Le poids $P$, l'angle $\alpha$ du plan et le coefficient de frottement $f$.
- **Méthode.** Selon $(Oy)$, le solide ne décolle pas et ne s'enfonce pas : $R_N - P \cos \alpha = 0$.
- **Résultat.** Selon $(Ox)$, la composante $P \sin \alpha$ entraîne le solide, et le frottement $R_T = f \, R_N$ le retient.
- **Interprétation.** Sans frottement, il reste $a = g \sin \alpha$ : le plan ne transmet qu'une fraction de $g$.

![Solide sur un plan incliné d'un angle α : le poids P se décompose en P sin α le long du plan et P cos α perpendiculaire au plan ; R_N compense P cos α ; le frottement R_T s'oppose au glissement ; a = g sin α − f g cos α](img/par-plan.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\vec{a}$ | vecteur accélération, en m/s² | $\vec{g}$ pour un copeau projeté |
| $v_0$, $\theta$ | vitesse initiale et angle de lancement | copeau éjecté par une fraise |
| $v_x$, $v_y$ | coordonnées du vecteur vitesse, en m/s | vitesse d'impact d'une goutte d'huile |
| $\alpha$ | angle du plan incliné avec l'horizontale | plan de chargement à 15° |
| $R_N$, $R_T$ | composantes normale et tangentielle de la réaction | appui et frottement de la pièce sur le plan |
| $f$ | coefficient de frottement de glissement | acier sur acier lubrifié : 0,15 |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    M["Mouvement uniformément<br/>accéléré (1ère)"] --> T["Champ de pesanteur,<br/>plan incliné (Tle)"]
    F["Frottement,<br/>modèle de Coulomb (Tle SI)"] --> T
    D["Dérivées, primitives<br/>(maths, Tle)"] --> T
    T --> C["Cinématique<br/>(BUT)"]
    T --> Y["Dynamique<br/>du solide (BUT)"]
```

En Première, le [mouvement uniformément accéléré](mrua-chute-libre.md) se déroulait sur un seul axe. Ici, on travaille sur **deux axes à la fois**, avec des vecteurs, et la deuxième loi de Newton prend sa forme exacte avec le vecteur accélération. Le plan incliné réutilise la projection des forces du fil 1 et le [modèle de Coulomb](../fil-1-forces-equilibre/frottement-adherence.md).

Au BUT, la [cinématique](cinematique-point-solide.md) étendra ces outils au solide, avec ses rotations et le champ des vitesses, et la [dynamique du solide](dynamique-solide.md) ajoutera le principe fondamental en rotation.

# Exemple travaillé

**Une goutte de lubrifiant projetée par un arbre.** Une goutte quitte un arbre tournant à 1,25 m au-dessus du sol, avec une vitesse horizontale de 2 m/s. On néglige l'action de l'air. À quelle distance de la verticale de l'arbre la goutte touche-t-elle le sol, et avec quelle vitesse ? Le résultat dit où placer le bac de récupération.

**Étape 1, poser le problème.** Système : la goutte, modélisée par un point. Référentiel terrestre, supposé galiléen. Seule force : le poids. Repère : origine au sol à la verticale de l'arbre, $(Oy)$ vers le haut. Conditions initiales : $x_0 = 0$, $y_0 = 1{,}25$ m, $v_{0x} = 2$ m/s, $v_{0y} = 0$.

**Étape 2, écrire les équations horaires.** La deuxième loi de Newton donne $\vec{a} = \vec{g}$. Les équations horaires du cours, avec $\theta = 0$, s'écrivent :

$$x(t) = v_0 \, t \qquad y(t) = y_0 - \frac{1}{2} \, g \, t^2$$

Application numérique : $v_0 = 2$ m/s, $y_0 = 1{,}25$ m, et le coefficient de $t^2$ vaut :

$$\frac{1}{2} \, g = \frac{9{,}81}{2} = 4{,}905 \text{ m/s}^2$$

$$x(t) = 2 \, t \qquad y(t) = 1{,}25 - 4{,}905 \, t^2$$

**Étape 3, trouver l'instant de l'impact.** La goutte touche le sol quand $y = 0$ :

$$y_0 - \frac{1}{2} \, g \, t^2 = 0$$

On ajoute $\frac{1}{2} \, g \, t^2$ aux deux membres :

$$\frac{1}{2} \, g \, t^2 = y_0$$

On multiplie les deux membres par $\frac{2}{g}$, non nul :

$$t^2 = \frac{2 \, y_0}{g}$$

L'instant $t$ est positif : on prend la racine carrée.

$$t = \sqrt{\frac{2 \, y_0}{g}} = \sqrt{\frac{2 \times 1{,}25}{9{,}81}} \approx 0{,}505 \text{ s}$$

**Étape 4, calculer la distance et la vitesse.** On reporte cet instant dans les équations horaires et dans les coordonnées de la vitesse :

$$x = v_0 \, t = 2 \times 0{,}505 \approx 1{,}01 \text{ m} \qquad v_y = -g \, t = -9{,}81 \times 0{,}505 \approx -4{,}95 \text{ m/s}$$

$$v = \sqrt{v_x^2 + v_y^2} = \sqrt{2^2 + 4{,}95^2} \approx 5{,}34 \text{ m/s}$$

L'angle $\beta$ de la vitesse sous l'horizontale vérifie, dans le triangle rectangle formé par $v_x$ et $v_y$ :

$$\tan \beta = \frac{|v_y|}{v_x} = \frac{4{,}95}{2} \approx 2{,}48$$

La calculatrice donne $\beta \approx 68°$.

**Étape 5, conclure.** La goutte touche le sol à environ 1,01 m de la verticale de l'arbre, à ≈ 5,34 m/s, sur une direction inclinée d'environ 68° sous l'horizontale. Le bac de récupération doit couvrir cette zone.

![Trajectoire de la goutte : parabole partant de 1,25 m avec 2 m/s horizontalement, une position toutes les 0,1 s ; impact au sol à ≈ 1,01 m ; vitesse d'arrivée de composantes 2 m/s et ≈ −4,95 m/s, soit ≈ 5,34 m/s](img/par-graphe-ex.svg)

**Sur le graphe.**

- **Positions.** Une toutes les 0,1 s : elles avancent toujours de 0,2 m horizontalement, mais descendent de plus en plus vite.
- **Flèche verte.** Au point d'impact, la composante horizontale de la vitesse vaut toujours 2 m/s.
- **Flèche violette.** La composante verticale a grandi jusqu'à ≈ 4,95 m/s.
- **Interprétation.** Le mouvement est la superposition d'un mouvement uniforme et d'une chute libre.

# Pièges classiques

> **Piège classique** : mettre $g$ dans le mouvement horizontal. Selon $(Ox)$, aucune force n'agit, l'accélération est nulle et la vitesse $v_x$ reste égale à sa valeur initiale. Les deux axes ne sont reliés que par le **temps**, qui est le même pour les deux.

> **Piège n°2** : permuter sinus et cosinus sur un plan incliné. La composante du poids **le long du plan** est $P \sin \alpha$, celle qui est **perpendiculaire** au plan est $P \cos \alpha$. Contrôle : pour $\alpha = 0$, plan horizontal, rien ne doit entraîner le solide, et $\sin 0 = 0$.

> **Piège n°3** : appliquer $a = g \sin \alpha - f \, g \cos \alpha$ à un solide qui ne glisse pas. Le frottement vaut $f \, R_N$ seulement **pendant le glissement**. Si $\tan \alpha \leq f$, le solide posé au repos reste immobile : la [condition d'adhérence](../fil-1-forces-equilibre/frottement-adherence.md) est à vérifier avant tout calcul de mouvement.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Une bille qui quitte un tapis

**Difficulté : 1/5**

**Énoncé.** Une bille de roulement quitte l'extrémité d'un tapis avec une vitesse horizontale de 1,5 m/s, à 0,8 m au-dessus du sol. On néglige l'action de l'air ; $g = 9{,}81$ m/s².

1. Écrire les équations horaires $x(t)$ et $y(t)$, l'origine étant au sol à la verticale du bout du tapis et $(Oy)$ vers le haut.
2. Calculer la durée de la chute, puis la distance horizontale parcourue.

**Solution**

1. **Équations.** $x(t) = 1{,}5\,t$ et $y(t) = 0{,}8 - 4{,}905\,t^2$.
2. **Chute.** $y = 0$ pour $t = \sqrt{0{,}8 / 4{,}905} \approx 0{,}40$ s ; la bille tombe alors à $x \approx 1{,}5 \times 0{,}404 \approx 0{,}61$ m du tapis.

::: demonstration

**Données.** $v_0 = 1{,}5$ m/s, horizontale ; $y_0 = 0{,}8$ m ; $g = 9{,}81$ m/s².

**On cherche.** $x(t)$, $y(t)$, la durée de la chute et le point d'impact.

**Raisonnement.** Démonstration directe : la seule force est le poids, donc $\vec{a} = \vec{g}$ ; on primitive deux fois avec les conditions initiales.

**Étape 1, les équations horaires.** Avec $a_x = 0$, $a_y = -g$, $v_x(0) = 1{,}5$ et $v_y(0) = 0$ :

$$x(t) = 1{,}5\,t \qquad y(t) = 0{,}8 - 4{,}905\,t^2$$

**Étape 2, l'instant de l'impact.** On résout $y(t) = 0$, avec $t > 0$ :

$$t = \sqrt{\frac{0{,}8}{4{,}905}} \approx 0{,}404 \text{ s}$$

**Étape 3, le point d'impact.** $x = 1{,}5 \times 0{,}404 \approx 0{,}61$ m.

**Conclusion.** La bille tombe pendant 0,40 s environ et touche le sol à 0,61 m du tapis.

:::

```python run
from math import sqrt

SPEED = 1.5        # m/s, horizontal
HEIGHT_M = 0.8
GRAVITY = 9.81     # m/s²


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


fall_time = sqrt(2 * HEIGHT_M / GRAVITY)
print(f"durée : {fr(fall_time)} s")
print(f"distance horizontale : {fr(SPEED * fall_time)} m")
```

![Exercice 1 : trajectoire parabolique de la bille, y = 0,8 − 2,18 x² ; départ à 0,8 m de haut avec 1,5 m/s ; impact au sol à 0,61 m après 0,40 s](img/par-bille.svg)

**Sur le graphe.**

- **Courbe bleue.** La trajectoire, une parabole tournée vers le bas, d'équation $y = 0{,}8 - 2{,}18\,x^2$.
- **Points.** Les positions toutes les 0,1 s : régulièrement espacées en $x$, de plus en plus espacées en $y$.
- **Interprétation.** Le mouvement horizontal est uniforme et le mouvement vertical est une chute libre : les deux se superposent.

## Exercice 2 — Les copeaux d'une fraiseuse

**Difficulté : 2/5**

Un copeau quitte la fraise à 1,0 m du sol avec une vitesse horizontale de 3 m/s. On néglige l'action de l'air ; $g = 9{,}81$ m/s².

1. Établir les équations horaires $x(t)$ et $y(t)$ du copeau, l'origine étant au sol à la verticale de la fraise.
2. En déduire l'équation de la trajectoire.
3. À quelle distance le copeau toucherait-il le sol sans obstacle ?
4. Un carter de 0,5 m de haut est placé à 1,2 m de la fraise. Arrête-t-il le copeau ?

**Solution**

1. Le copeau n'est soumis qu'à son poids : $a_x = 0$ et $a_y = -g$. Avec $v_x(0) = 3$ m/s, $v_y(0) = 0$, $x(0) = 0$ et $y(0) = 1{,}0$ m, on obtient :

   $$x(t) = 3 \, t \qquad y(t) = 1{,}0 - 4{,}905 \, t^2$$

2. On remplace $t$ par $x / 3$ :

   $$y = 1{,}0 - \frac{9{,}81}{2 \times 9} \, x^2 = 1{,}0 - 0{,}545 \, x^2$$

3. Pour $y = 0$, on trouve $x^2 = 1{,}0 / 0{,}545$, soit $x \approx 1{,}35$ m.

4. En $x = 1{,}2$ m, le copeau est à $y \approx 0{,}22$ m, sous le haut du carter : le carter l'arrête.

::: demonstration

**Données.** $v_0 = 3$ m/s, horizontale ; $h = 1{,}0$ m ; $g = 9{,}81$ m/s² ; carter en $x_c = 1{,}2$ m, haut de 0,5 m.

**Raisonnement.** Démonstration directe : la deuxième loi de Newton donne l'accélération, deux primitives donnent les équations horaires, puis on élimine le temps.

**Étape 1, accélération.** Deuxième loi de Newton avec le poids seul :

$$m \, \vec{a} = m \, \vec{g}$$

On divise les deux membres par $m$ :

$$\vec{a} = \vec{g}$$

$\vec{g}$ est vertical, vers le bas, et l'axe $(Oy)$ est orienté vers le haut :

$$a_x = 0 \qquad a_y = -g$$

**Étape 2, vitesse et position.**

:::: calcul Vitesse et position du copeau
- [3] La vitesse est une primitive de l'accélération, la position une primitive de la vitesse.
- [4] Une primitive d'une constante $k$ est $k\,t + C$, et une primitive de $k\,t$ est $\dfrac{1}{2}\,k\,t^2 + C$ ; chaque constante $C$ se lit à $t = 0$.
- [4] Sur $x$ : $a_x = 0$ donne $v_x = C_1$, et $v_x(0) = v_0$ donne $C_1 = v_0$. Puis $x = v_0\,t + C_2$, et $x(0) = 0$ donne $C_2 = 0$.
- [4] Sur $y$ : $a_y = -g$ donne $v_y = -g\,t + C_3$, et $v_y(0) = 0$ donne $C_3 = 0$. Puis $y = -\dfrac{1}{2}\,g\,t^2 + C_4$, et $y(0) = h$ donne $C_4 = h$.
- [1] Les équations horaires du copeau sont :

  $$v_x = v_0 \qquad v_y = -g \, t \qquad x = v_0 \, t \qquad y = h - \frac{1}{2} \, g \, t^2$$

::::

**Étape 3, trajectoire.** On isole $t$ dans $x = v_0 \, t$ en divisant par $v_0$ :

$$t = \frac{x}{v_0}$$

On remplace $t$ dans $y$ :

$$y = h - \frac{1}{2} \, g \left( \frac{x}{v_0} \right)^2 = h - \frac{1}{2} \, g \, \frac{x^2}{v_0^2}$$

On regroupe les constantes :

$$y = h - \frac{g}{2 \, v_0^2} \, x^2$$

Application numérique :

$$\frac{g}{2 \, v_0^2} = \frac{9{,}81}{2 \times 3^2} = 0{,}545 \text{ m}^{-1} \qquad y = 1{,}0 - 0{,}545 \, x^2$$

Le quotient est exact, $18 \times 0{,}545 = 9{,}81$ : le coefficient n'est pas arrondi.

**Étape 4, portée.** Le copeau touche le sol quand $y = 0$ :

$$h - \frac{g}{2 \, v_0^2} \, x_P^2 = 0$$

On ajoute le terme en $x_P^2$ aux deux membres :

$$\frac{g}{2 \, v_0^2} \, x_P^2 = h$$

On multiplie les deux membres par $2 \, v_0^2$, puis on divise par $g$ :

$$x_P^2 = \frac{2 \, h \, v_0^2}{g}$$

On prend la racine carrée, $x_P$ étant positif :

$$x_P = v_0 \, \sqrt{\frac{2 \, h}{g}} = 3 \times \sqrt{\frac{2 \times 1{,}0}{9{,}81}} \approx 1{,}35 \text{ m}$$

**Étape 5, hauteur au droit du carter.**

On remplace $x$ par $x_c$ dans l'équation de la trajectoire :

$$y(x_c) = h - \frac{g}{2 \, v_0^2} \, x_c^2 = 1{,}0 - 0{,}545 \times 1{,}2^2 \approx 0{,}22 \text{ m} < 0{,}5 \text{ m}$$

**Conclusion.** Le copeau touche le carter à ≈ 0,22 m du sol : il est arrêté.

:::

```python run
from math import sqrt

GRAVITY = 9.81        # m/s²
LAUNCH_HEIGHT = 1.0   # m
LAUNCH_SPEED = 3.0    # m/s
GUARD_DISTANCE = 1.2  # m
GUARD_HEIGHT = 0.5    # m

curvature = GRAVITY / (2 * LAUNCH_SPEED**2)
print(f"trajectoire : y = {LAUNCH_HEIGHT} - {curvature:.3f} x²")

landing_distance = LAUNCH_SPEED * sqrt(2 * LAUNCH_HEIGHT / GRAVITY)
print(f"portée sans obstacle : x_P ≈ {landing_distance:.2f} m")

height_at_guard = LAUNCH_HEIGHT - curvature * GUARD_DISTANCE**2
is_stopped = height_at_guard < GUARD_HEIGHT
verdict = "arrêté" if is_stopped else "passe au-dessus"
print(f"x = {GUARD_DISTANCE} m : y ≈ {height_at_guard:.2f} m : {verdict}")
```

![Trajectoire du copeau y ≈ 1 − 0,545 x² : sans obstacle, impact à ≈ 1,35 m ; le carter de 0,5 m placé à 1,2 m est touché à ≈ 0,22 m de hauteur](img/par-graphe-ex1.svg)

**Sur le graphe.**

- **Parabole bleue.** Elle part horizontalement de 1 m et descend de plus en plus vite.
- **Carter violet.** La parabole le rencontre à ≈ 0,22 m du sol, bien sous son bord supérieur.
- **Prolongement gris.** Il montre le point d'impact sans carter, à ≈ 1,35 m.
- **Interprétation.** Le copeau est arrêté par le carter.

## Exercice 3 — Une pièce sur un plan incliné sans frottement

**Difficulté : 3/5**

Une pièce de 2 kg est lâchée sans vitesse initiale sur un plan incliné à 15°. On néglige tout frottement ; $g = 9{,}81$ m/s².

1. Faire le bilan des forces et appliquer la deuxième loi de Newton dans un repère lié au plan.
2. En déduire l'accélération de la pièce et la valeur de la réaction normale.
3. Calculer la vitesse de la pièce après 0,5 m de glissement, puis la durée de ce glissement.
4. Vérifier la vitesse à l'aide de la hauteur descendue.

**Solution**

1. Deux forces : le poids $\vec{P}$, vertical, et la réaction normale $\vec{R}_N$, perpendiculaire au plan. Projetée sur $(Ox)$, le long du plan vers le bas, et sur $(Oy)$, perpendiculaire au plan, la deuxième loi de Newton donne $m \, g \sin \alpha = m \, a$ et $R_N - m \, g \cos \alpha = 0$.

2. On obtient $a = 9{,}81 \times \sin 15° \approx 2{,}54$ m/s² et $R_N = 2 \times 9{,}81 \times \cos 15° \approx 18{,}95$ N.

3. Le mouvement est uniformément accéléré à partir du repos :

   $$v = \sqrt{2 \times 2{,}54 \times 0{,}5} \approx 1{,}59 \text{ m/s} \qquad t = \frac{v}{a} \approx 0{,}63 \text{ s}$$

4. La pièce descend de $h = 0{,}5 \times \sin 15° \approx 0{,}129$ m. Une chute libre de cette hauteur donnerait $\sqrt{2 \, g \, h} \approx 1{,}59$ m/s : la même vitesse, comme le confirmera l'étude de l'énergie.

::: demonstration

**Données.** $m = 2$ kg ; $\alpha = 15°$ ; $L = 0{,}5$ m ; $v_0 = 0$ ; pas de frottement.

**Raisonnement.** Démonstration directe : on projette la deuxième loi de Newton sur les deux axes du repère lié au plan, puis on applique les relations du mouvement uniformément accéléré.

**Étape 1, projection sur $(Ox)$**, le long du plan.

:::: calcul Accélération sur le plan sans frottement
- [3] Sur l'axe du plan, seule la composante du poids $m \, g \sin \alpha$ agit ; la réaction est perpendiculaire.
- [2] La deuxième loi de Newton projetée sur $(Ox)$ s'écrit :

  $$m \, g \sin \alpha = m \, a$$

- [4] On divise les deux membres par la masse $m$, non nulle :

  $$a = g \sin \alpha$$

- [1] Application numérique :

  $$a = 9{,}81 \times \sin 15° \approx 2{,}54 \text{ m/s}^2$$

::::

**Étape 2, projection sur $(Oy)$**, perpendiculaire au plan :

$$R_N - m \, g \cos \alpha = 0$$

On ajoute $m \, g \cos \alpha$ aux deux membres :

$$R_N = m \, g \cos \alpha$$

Application numérique :

$$R_N = 2 \times 9{,}81 \times \cos 15° \approx 18{,}95 \text{ N}$$

**Étape 3, vitesse et durée.** Relation sans le temps avec $v_0 = 0$, puis racine carrée :

$$v^2 = 2 \, a \, L \quad \text{donc} \quad v = \sqrt{2 \, a \, L}$$

On divise $v = a \, t$ par $a$ :

$$t = \frac{v}{a}$$

Application numérique :

$$v = \sqrt{2 \times 2{,}54 \times 0{,}5} \approx 1{,}59 \text{ m/s} \qquad t = \frac{1{,}59}{2{,}54} \approx 0{,}63 \text{ s}$$

**Contrôle par la hauteur.** On remplace $a$ par $g \sin \alpha$, et $L \sin \alpha$ est la hauteur descendue $h$ :

$$v = \sqrt{2 \, g \sin \alpha \, L} = \sqrt{2 \, g \, h}$$

Application numérique :

$$v = \sqrt{2 \times 9{,}81 \times 0{,}5 \times \sin 15°} \approx 1{,}59 \text{ m/s}$$

**Conclusion.** $a \approx 2{,}54$ m/s², $R_N \approx 18{,}95$ N, $v \approx 1{,}59$ m/s au bas du plan, atteint en ≈ 0,63 s.

:::

```python run
from math import sin, cos, radians, sqrt

GRAVITY = 9.81             # m/s²
MASS = 2.0                 # kg
SLOPE_ANGLE = radians(15)  # rad
SLIDE_LENGTH = 0.5         # m

acceleration = GRAVITY * sin(SLOPE_ANGLE)
normal_reaction = MASS * GRAVITY * cos(SLOPE_ANGLE)
print(f"a ≈ {acceleration:.2f} m/s² ; R_N ≈ {normal_reaction:.2f} N")

speed = sqrt(2 * acceleration * SLIDE_LENGTH)
duration = speed / acceleration
print(f"v ≈ {speed:.2f} m/s ; t ≈ {duration:.2f} s")

drop_height = SLIDE_LENGTH * sin(SLOPE_ANGLE)
free_fall_speed = sqrt(2 * GRAVITY * drop_height)
print(f"h ≈ {drop_height:.3f} m ; √(2gh) ≈ {free_fall_speed:.2f} m/s")
```

![Pièce de 2 kg sur un plan incliné à 15° sans frottement : poids ≈ 19,6 N, composante le long du plan ≈ 5,08 N, réaction normale ≈ 18,95 N ; a ≈ 2,54 m/s², v ≈ 1,59 m/s après 0,5 m](img/par-graphe-ex2.svg)

**Sur le schéma.**

- **Poids rouge.** Vertical, $P = m \, g = 19{,}62$ N, c'est la plus grande force ; seule sa composante le long du plan, $P \sin \alpha \approx 5{,}08$ N en pointillés, met la pièce en mouvement.
- **Réaction bleue.** Elle compense exactement l'autre composante : $R_N = P \cos \alpha \approx 18{,}95$ N.
- **Interprétation.** L'accélération n'est qu'une fraction de $g$ : $\sin 15° \approx 0{,}26$.

## Exercice 4 — Un chariot lancé sur une rampe

**Difficulté : 3/5**

**Énoncé.** Un chariot est lancé à 2 m/s vers le haut d'une rampe inclinée de 10°, puis laissé libre. On néglige les frottements ; $g = 9{,}81$ m/s².

1. Avec la deuxième loi de Newton, calculer l'accélération du chariot le long de la rampe.
2. Établir $v(t)$ et $x(t)$, l'axe $(Ox)$ étant orienté vers le haut de la rampe.
3. Quelle distance le chariot parcourt-il avant de s'arrêter ? En combien de temps ?

**Solution**

1. **Accélération.** Le long de la rampe, seule la composante du poids agit : $a = -g \sin 10° \approx -1{,}70$ m/s².
2. **Équations.** $v(t) = 2 - 1{,}70\,t$ et $x(t) = 2\,t - 0{,}85\,t^2$.
3. **Arrêt.** $v = 0$ pour $t \approx 1{,}17$ s ; le chariot a alors parcouru $x \approx 1{,}17$ m.

::: demonstration

**Données.** $v_0 = 2$ m/s vers le haut de la rampe ; $\alpha = 10°$ ; $g = 9{,}81$ m/s² ; pas de frottement.

**On cherche.** L'accélération, puis la durée et la distance jusqu'à l'arrêt.

**Raisonnement.** Démonstration directe : on projette la deuxième loi de Newton sur l'axe de la rampe, puis on primitive deux fois.

**Étape 1, l'accélération.** Le poids a une composante $-m\,g\sin\alpha$ le long de $(Ox)$ ; la réaction, perpendiculaire à la rampe, n'en a pas. D'où $m\,a = -m\,g\sin\alpha$, et :

$$a = -g\sin 10° \approx -9{,}81 \times 0{,}1736 \approx -1{,}70 \text{ m/s}^2$$

**Étape 2, les primitives.** Avec $v(0) = 2$ et $x(0) = 0$ :

$$v(t) = 2 - 1{,}70\,t \qquad x(t) = 2\,t - 0{,}85\,t^2$$

**Étape 3, l'arrêt.** $v(t) = 0$ donne $t = 2 / 1{,}70 \approx 1{,}17$ s, puis :

$$x = 2 \times 1{,}17 - 0{,}85 \times 1{,}17^2 \approx 1{,}17 \text{ m}$$

**Conclusion.** Le chariot ralentit de 1,70 m/s chaque seconde et s'arrête après 1,17 m, en 1,17 s.

:::

```python run
from math import radians, sin

START_SPEED = 2      # m/s
SLOPE_DEG = 10
GRAVITY = 9.81       # m/s²


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


acceleration = -GRAVITY * sin(radians(SLOPE_DEG))
stop_time = -START_SPEED / acceleration
distance = START_SPEED * stop_time + acceleration * stop_time ** 2 / 2
print(f"a = {fr(acceleration)} m/s²")
print(f"arrêt après {fr(stop_time)} s et {fr(distance)} m")
```

![Exercice 4 : chariot lancé à 2 m/s sur une rampe à 10° ; vitesse v = 2 − 1,70 t qui s'annule à 1,17 s ; l'aire du triangle sous la droite vaut 1,17 m, la distance parcourue avant l'arrêt](img/par-rampe.svg)

**Sur le graphe.**

- **Droite bleue.** La vitesse diminue de 1,70 m/s chaque seconde.
- **Point rouge.** Elle s'annule à 1,17 s : le chariot s'arrête, puis redescendrait.
- **Aire bleue.** Le triangle sous la droite vaut 1,17 m, la distance parcourue.
- **Interprétation.** Sans frottement, la masse n'intervient pas : un chariot chargé monterait aussi loin.

## Exercice 5 — Le jet d'une buse d'arrosage

**Difficulté : 4/5**

**Énoncé.** Une buse projette du liquide de coupe à 3 m/s, à 30° au-dessus de l'horizontale, depuis 0,2 m au-dessus de la table de la machine. On assimile une goutte à un point et on néglige l'action de l'air ; $g = 9{,}81$ m/s².

1. Établir les équations horaires de la goutte, l'origine étant sur la table à la verticale de la buse.
2. Calculer la hauteur maximale atteinte par la goutte.
3. À quelle distance horizontale de la buse la goutte retombe-t-elle sur la table ?

**Solution**

1. **Équations.** $v_{0x} = 3\cos 30° \approx 2{,}60$ m/s et $v_{0y} = 3\sin 30° = 1{,}5$ m/s : $x(t) \approx 2{,}60\,t$ et $y(t) = 0{,}2 + 1{,}5\,t - 4{,}905\,t^2$.
2. **Sommet.** $v_y = 0$ à $t \approx 0{,}153$ s ; $y_{\max} \approx 0{,}315$ m.
3. **Impact.** $y = 0$ pour $t \approx 0{,}406$ s, racine positive d'une équation du second degré ; alors $x \approx 1{,}06$ m.

::: demonstration

**Données.** $v_0 = 3$ m/s ; $\theta = 30°$ ; $y_0 = 0{,}2$ m ; $g = 9{,}81$ m/s².

**On cherche.** Les équations horaires, la hauteur maximale et la portée sur la table.

**Raisonnement.** Démonstration directe : on écrit les équations horaires du projectile, puis on résout $v_y = 0$ et $y = 0$.

**Étape 1, les équations horaires.** Avec $a_x = 0$ et $a_y = -g$ :

$$x(t) = v_0\cos\theta\;t \approx 2{,}598\,t \qquad y(t) = 0{,}2 + 1{,}5\,t - 4{,}905\,t^2$$

**Étape 2, le sommet.** $v_y(t) = 1{,}5 - 9{,}81\,t$ s'annule à $t \approx 0{,}153$ s ; on remplace dans $y$ :

$$y_{\max} = 0{,}2 + \frac{1{,}5^2}{2 \times 9{,}81} \approx 0{,}315 \text{ m}$$

**Étape 3, l'impact.** On résout $-4{,}905\,t^2 + 1{,}5\,t + 0{,}2 = 0$. Le discriminant vaut $\Delta = 1{,}5^2 + 4 \times 4{,}905 \times 0{,}2 = 6{,}174$, et la racine positive est :

$$t = \frac{1{,}5 + \sqrt{6{,}174}}{2 \times 4{,}905} \approx 0{,}406 \text{ s}$$

**Étape 4, la portée.** $x \approx 2{,}598 \times 0{,}406 \approx 1{,}06$ m.

**Conclusion.** La goutte monte à 0,315 m environ et retombe sur la table à 1,06 m de la buse.

:::

```python run
from math import cos, radians, sin, sqrt

SPEED = 3          # m/s
ANGLE_DEG = 30
HEIGHT_M = 0.2
GRAVITY = 9.81     # m/s²


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


v_x = SPEED * cos(radians(ANGLE_DEG))
v_y = SPEED * sin(radians(ANGLE_DEG))
top = HEIGHT_M + v_y ** 2 / (2 * GRAVITY)
half_g = GRAVITY / 2
impact_time = (v_y + sqrt(v_y ** 2 + 4 * half_g * HEIGHT_M)) / (2 * half_g)
print(f"hauteur maximale : {fr(top)} m")
print(f"impact à t = {fr(impact_time)} s, x = {fr(v_x * impact_time, 2)} m")
```

![Exercice 5 : trajectoire du jet de la buse, lancé à 3 m/s à 30° depuis 0,2 m ; sommet à 0,315 m de haut à x ≈ 0,40 m ; retombée sur la table à 1,06 m de la buse après 0,406 s](img/par-buse.svg)

**Sur le graphe.**

- **Courbe bleue.** La trajectoire de la goutte, une parabole.
- **Point orange.** Le sommet, à 0,315 m, là où la vitesse est horizontale.
- **Point rouge.** L'impact sur la table, à 1,06 m de la buse.
- **Interprétation.** Le sommet n'est pas au milieu de la portée : la goutte part de 0,2 m et descend plus bas qu'elle n'est montée.

## Exercice 6 — Du plan de chargement au bac

**Difficulté : 4/5**

Une pièce de 2 kg est déposée sans vitesse en haut d'un plan de chargement incliné à 15°, long de 0,5 m. Le coefficient de frottement de glissement entre la pièce et le plan vaut $f = 0{,}15$.

Au bas du plan, la pièce quitte le bord à 0,40 m au-dessus du fond d'un bac dont les parois sont à 0,20 m et 0,50 m du bord, mesurés horizontalement. On néglige l'action de l'air.

![Plan de chargement incliné à 15°, long de 0,5 m, f = 0,15 ; la pièce part du repos en haut, quitte le bord à 0,40 m au-dessus du fond du bac, dont les parois sont à 0,20 m et 0,50 m du bord](img/par-montage.svg)

1. Vérifier que la pièce, déposée au repos, se met bien à glisser.
2. Calculer son accélération sur le plan, puis sa vitesse au bord.
3. Au bord, la vitesse de la pièce est dirigée le long du plan, à 15° sous l'horizontale. Établir les équations horaires de la chute, l'origine étant au fond du bac à la verticale du bord.
4. La pièce tombe-t-elle dans le bac ?

**Solution**

1. La pièce glisse si la composante du poids le long du plan dépasse le frottement maximal, c'est-à-dire si $\tan \alpha > f$. Ici, $\tan 15° \approx 0{,}27 > 0{,}15$ : elle glisse.

2. Pendant le glissement, $R_T = f \, R_N$ et la deuxième loi de Newton donne $a = g \sin \alpha - f \, g \cos \alpha \approx 1{,}12$ m/s². Après 0,5 m, $v = \sqrt{2 \times 1{,}12 \times 0{,}5} \approx 1{,}06$ m/s.

3. Après le bord, seul le poids agit. Avec $v_{0x} = 1{,}06 \cos 15° \approx 1{,}02$ m/s et $v_{0y} = -1{,}06 \sin 15° \approx -0{,}27$ m/s :

   $$x(t) \approx 1{,}02 \, t \qquad y(t) \approx 0{,}40 - 0{,}27 \, t - 4{,}905 \, t^2$$

4. La pièce touche le fond quand $y = 0$, soit à $t \approx 0{,}26$ s, en $x \approx 0{,}26$ m. Comme $0{,}20 < 0{,}26 < 0{,}50$, elle tombe dans le bac.

::: demonstration

**Données.** $\alpha = 15°$ ; $f = 0{,}15$ ; $L = 0{,}5$ m ; $v_0 = 0$ ; chute de $h = 0{,}40$ m ; bac entre 0,20 m et 0,50 m.

**Raisonnement.** Démonstration directe : condition de glissement du modèle de Coulomb, deuxième loi de Newton sur le plan, puis équations horaires de la chute et résolution d'une équation du second degré.

**Étape 1, condition de glissement** (modèle de Coulomb) :

La pièce glisse si la composante du poids le long du plan dépasse le frottement maximal $f \, R_N$, avec $R_N = m \, g \cos \alpha$ :

$$m \, g \sin \alpha > f \, m \, g \cos \alpha$$

On divise les deux membres par $m \, g \cos \alpha$, strictement positif :

$$\frac{\sin \alpha}{\cos \alpha} > f \quad \text{soit} \quad \tan \alpha > f$$

Application numérique :

$$\tan 15° \approx 0{,}268 > 0{,}15$$

**Étape 2, accélération sur le plan.** Projection sur $(Ox)$ avec $R_T = f \, R_N = f \, m \, g \cos \alpha$ :

$$m \, a = m \, g \sin \alpha - f \, m \, g \cos \alpha$$

On factorise le membre de droite par $m \, g$ :

$$m \, a = m \, g \, (\sin \alpha - f \cos \alpha)$$

On divise les deux membres par $m$ :

$$a = g \, (\sin \alpha - f \cos \alpha)$$

Application numérique :

$$a = 9{,}81 \times (0{,}2588 - 0{,}15 \times 0{,}9659) \approx 1{,}118 \text{ m/s}^2$$

**Étape 3, vitesse au bord.** Le mouvement sur le plan est uniformément accéléré à partir du repos : la relation sans le temps donne $v_B^2 = 2 \, a \, L$, puis on prend la racine carrée.

$$v_B = \sqrt{2 \, a \, L} = \sqrt{2 \times 1{,}118 \times 0{,}5} \approx 1{,}057 \text{ m/s}$$

**Étape 4, vitesse initiale de chute**, dirigée selon le plan :

$$v_{0x} = v_B \cos \alpha \approx 1{,}021 \text{ m/s} \qquad v_{0y} = -v_B \sin \alpha \approx -0{,}274 \text{ m/s}$$

**Étape 5, instant de l'impact.**

:::: calcul Instant où la pièce touche le bac
- [3] La pièce touche le bac quand sa hauteur s'annule. On cherche la racine positive de :

  $$y(t) = h + v_{0y} \, t - \frac{1}{2} \, g \, t^2 = 0$$

- [4] On multiplie les deux membres par $-1$ et on ordonne en puissances de $t$ :

  $$\frac{1}{2} \, g \, t^2 - v_{0y} \, t - h = 0$$

- [4] C'est une équation du second degré $A \, t^2 + B \, t + C = 0$ avec $A = \frac{g}{2}$, $B = -v_{0y}$ et $C = -h$. Son discriminant vaut :

  $$\Delta = B^2 - 4 \, A \, C = v_{0y}^2 + 2 \, g \, h > 0$$

- [4] $A > 0$ et $C < 0$ : le produit des racines $\dfrac{C}{A}$ est négatif, elles sont de signes contraires. On garde la racine positive.
- [2] L'instant de l'impact s'écrit :

  $$t = \frac{-B + \sqrt{\Delta}}{2 \, A} = \frac{v_{0y} + \sqrt{v_{0y}^2 + 2 \, g \, h}}{g}$$

- [1] Application numérique :

  $$t = \frac{-0{,}274 + \sqrt{0{,}274^2 + 2 \times 9{,}81 \times 0{,}40}}{9{,}81} \approx 0{,}259 \text{ s}$$

::::

**Étape 6, point d'impact.**

$$x = v_{0x} \, t = 1{,}021 \times 0{,}259 \approx 0{,}26 \text{ m}$$

**Conclusion.** $0{,}20 < 0{,}26 < 0{,}50$ : la pièce tombe dans le bac.

:::

```python run
from math import sin, cos, tan, radians, sqrt

GRAVITY = 9.81             # m/s²
FRICTION = 0.15            # coefficient f, sans unité
SLOPE_ANGLE = radians(15)  # rad
SLIDE_LENGTH = 0.5         # m
DROP_HEIGHT = 0.40         # m
BIN_NEAR_WALL = 0.20       # m
BIN_FAR_WALL = 0.50        # m

slope_tangent = tan(SLOPE_ANGLE)
is_sliding = slope_tangent > FRICTION
sliding_text = "la pièce glisse" if is_sliding else "la pièce reste immobile"
print(f"tan α ≈ {slope_tangent:.3f} ; f = {FRICTION} : {sliding_text}")

if is_sliding:
    acceleration = GRAVITY * (sin(SLOPE_ANGLE) - FRICTION * cos(SLOPE_ANGLE))
    edge_speed = sqrt(2 * acceleration * SLIDE_LENGTH)
    print(f"a ≈ {acceleration:.3f} m/s² ; v_B ≈ {edge_speed:.3f} m/s")

    speed_x = edge_speed * cos(SLOPE_ANGLE)
    speed_y = -edge_speed * sin(SLOPE_ANGLE)
    print(f"v_0x ≈ {speed_x:.3f} m/s ; v_0y ≈ {speed_y:.3f} m/s")

    discriminant = speed_y**2 + 2 * GRAVITY * DROP_HEIGHT
    impact_time = (speed_y + sqrt(discriminant)) / GRAVITY
    impact_distance = speed_x * impact_time
    in_bin = BIN_NEAR_WALL < impact_distance < BIN_FAR_WALL
    verdict = "dans le bac" if in_bin else "hors du bac"
    print(f"t ≈ {impact_time:.3f} s ; x ≈ {impact_distance:.2f} m : {verdict}")
```

![Après le bord : la pièce part à ≈ 1,06 m/s, à 15° sous l'horizontale, à 0,40 m du fond ; elle touche le fond à ≈ 0,26 s, à ≈ 0,26 m du bord, entre les parois du bac situées à 0,20 m et 0,50 m](img/par-graphe-ex3.svg)

**Sur le graphe.**

- **Flèche bleue.** C'est la vitesse au bord, ≈ 1,06 m/s, dirigée selon le plan.
- **Trajectoire orange.** En $x = 0{,}20$ m, elle est encore à $y \approx 0{,}16$ m, au-dessus de la paroi, haute de 0,10 m sur le dessin ; elle touche le fond en $x \approx 0{,}26$ m.
- **Sans frottement.** La pièce arriverait au bord à ≈ 1,59 m/s et tomberait à ≈ 0,38 m.
- **Interprétation.** Dans les deux cas, la pièce tombe dans le bac.

## Exercice 7 — Régler un éjecteur de pièces (exercice pivot : viser un bac)

**Difficulté : 5/5**

**Énoncé.** En sortie de presse, un éjecteur pousse chaque pièce horizontalement hors du plateau, 0,6 m au-dessus du fond d'un bac. Les parois du bac sont à 0,25 m et à 0,45 m du bord du plateau, mesurées horizontalement. La pièce mesure 4 cm : son centre doit tomber à 2 cm au moins de chaque paroi. La vitesse donnée par l'éjecteur varie de ±10 % autour de la vitesse réglée. On néglige l'action de l'air et le frottement au départ ; $g = 9{,}81$ m/s².

![Exercice 7 : éjecteur qui pousse la pièce horizontalement depuis un plateau à 0,6 m au-dessus du fond d'un bac ; parois du bac à 0,25 m et 0,45 m du bord ; pièce de 4 cm ; vitesse d'éjection ±10 %](img/par-ejecteur.svg)

**Rappel.** [La fonction racine carrée](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) est croissante : si $t^2 = c$ avec $t > 0$ et $c > 0$, alors $t = \sqrt{c}$.

**Rappel.** [Une cote tolérancée](../../mathematiques/fil-7-dimensionnel/tolerances-cotes-limites.md) se lit comme une valeur nominale et deux limites : une vitesse de 1 m/s à ±10 % va de 0,9 à 1,1 m/s.

1. Montrer que le point de chute est à la distance $x = v_0 \sqrt{2h / g}$ du bord. Calculer $\sqrt{2h / g}$.
2. Entre quelles distances le centre de la pièce doit-il tomber ? En déduire l'intervalle des vitesses d'éjection acceptables.
3. Avec ±10 %, quelles vitesses réglées gardent toutes les pièces dans le bac ?
4. Choisir la vitesse réglée.

**Solution**

1. **Portée.** $y(t) = 0{,}6 - 4{,}905\,t^2$ s'annule en $t = \sqrt{2h / g} \approx 0{,}350$ s ; donc $x = v_0 \times 0{,}350$.
2. **Intervalle.** Le centre doit tomber entre 0,27 et 0,43 m : $v_0$ entre $0{,}27 / 0{,}350 \approx 0{,}77$ m/s et $0{,}43 / 0{,}350 \approx 1{,}23$ m/s.
3. **Tolérance.** Il faut $0{,}9\,v \geq 0{,}77$ et $1{,}1\,v \leq 1{,}23$, soit $v$ entre 0,86 et 1,12 m/s environ.
4. **Choix.** À 1 m/s, les pièces tombent entre $0{,}9 \times 0{,}350 \approx 0{,}31$ m et $1{,}1 \times 0{,}350 \approx 0{,}38$ m, au milieu du bac.

**Décision : régler l'éjecteur à 1 m/s ; même à ±10 %, les pièces tombent entre 0,31 et 0,38 m du bord, autour du milieu du bac à 0,35 m.**

::: demonstration

**Données.** $h = 0{,}6$ m ; parois à 0,25 et 0,45 m ; marge de 2 cm de chaque côté ; vitesse à ±10 % ; $g = 9{,}81$ m/s².

**On cherche.** La portée en fonction de $v_0$, puis la plage des vitesses réglées qui gardent toutes les pièces dans le bac.

**Raisonnement.** Démonstration directe : on écrit les équations horaires du lancer horizontal, puis on traduit les limites du bac et la tolérance de l'éjecteur en inéquations sur la vitesse.

**Étape 1, la durée de chute.** Avec $y(t) = h - \frac{1}{2}\,g\,t^2$, on résout $y = 0$ pour $t > 0$ :

$$t_c = \sqrt{\frac{2\,h}{g}} = \sqrt{\frac{1{,}2}{9{,}81}} \approx 0{,}350 \text{ s}$$

**Étape 2, la portée.** $x(t) = v_0\,t$, donc la pièce tombe à $x = v_0\,t_c \approx 0{,}350\,v_0$.

**Étape 3, les vitesses acceptables.** Le centre doit tomber entre $0{,}25 + 0{,}02 = 0{,}27$ m et $0{,}45 - 0{,}02 = 0{,}43$ m :

$$\frac{0{,}27}{0{,}350} \leq v_0 \leq \frac{0{,}43}{0{,}350} \qquad 0{,}77 \leq v_0 \leq 1{,}23 \text{ m/s}$$

**Étape 4, la tolérance.** Pour une vitesse réglée $v$, la vitesse réelle va de $0{,}9\,v$ à $1{,}1\,v$. Il faut donc $0{,}9\,v \geq 0{,}77$ et $1{,}1\,v \leq 1{,}23$, soit $0{,}86 \leq v \leq 1{,}12$ m/s environ.

**Conclusion.** Toute vitesse réglée entre 0,86 et 1,12 m/s convient ; 1 m/s place les pièces entre 0,31 et 0,38 m.

:::

```python run
from math import sqrt

HEIGHT_M = 0.6
GRAVITY = 9.81           # m/s²
WALLS_M = (0.25, 0.45)
HALF_PART_M = 0.02
SPREAD = 0.10            # ±10 %
SETTING = 1.0            # m/s


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


fall_time = sqrt(2 * HEIGHT_M / GRAVITY)
near, far = WALLS_M[0] + HALF_PART_M, WALLS_M[1] - HALF_PART_M
v_low, v_high = near / fall_time, far / fall_time
print(f"durée de chute : {fr(fall_time, 3)} s")
print(f"vitesses acceptables : {fr(v_low)} à {fr(v_high)} m/s")
print(f"vitesses réglées possibles : {fr(v_low / (1 - SPREAD))} à {fr(v_high / (1 + SPREAD))} m/s")
lowest, highest = (1 - SPREAD) * SETTING * fall_time, (1 + SPREAD) * SETTING * fall_time
print(f"réglage {fr(SETTING, 1)} m/s : chute entre {fr(lowest)} et {fr(highest)} m")
```

![Exercice 7 : trajectoires de la pièce éjectée depuis 0,6 m, pour 0,9, 1,0 et 1,1 m/s ; points de chute à 0,31, 0,35 et 0,38 m ; zone admissible du centre de la pièce entre 0,27 et 0,43 m ; parois du bac à 0,25 et 0,45 m](img/par-ejecteur-graphe.svg)

**Sur le graphe.**

- **Trois courbes.** Les trajectoires pour 0,9, 1,0 et 1,1 m/s, les extrêmes de la tolérance autour du réglage.
- **Traits gris.** Les parois du bac, à 0,25 et 0,45 m.
- **Bande verte.** La zone où doit tomber le centre de la pièce, entre 0,27 et 0,43 m.
- **Interprétation.** Les trois points de chute restent groupés au milieu de la bande : la marge absorbe la dispersion de l'éjecteur.

# Ce qu'il faut retenir

- Le vecteur vitesse est la dérivée du vecteur position, le vecteur accélération la dérivée du vecteur vitesse.
  - $\boldsymbol{\vec{a} = \dfrac{\mathrm{d}\vec{v}}{\mathrm{d}t}}$
- Dans un référentiel galiléen, la deuxième loi de Newton relie les forces à l'accélération.
  - $\boldsymbol{\sum \vec{F}_{\text{ext}} = m \, \vec{a}}$
- Dans le champ de pesanteur, le mouvement horizontal est uniforme et le mouvement vertical est une chute libre.
  - $\boldsymbol{x(t) = v_0 \cos \theta \; t}$
  - $\boldsymbol{y(t) = -\tfrac{1}{2} g t^2 + v_0 \sin \theta \; t + y_0}$
- Sur un plan incliné, on projette les forces dans un repère lié au plan ; le frottement réduit l'accélération.
  - $\boldsymbol{a = g \sin \alpha - f \, g \cos \alpha}$
- Avant de calculer un glissement, on vérifie que le solide glisse vraiment : la tangente de l'angle doit dépasser le coefficient de frottement.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Obtenir l'accélération | bilan des forces et $\sum \vec{F} = m \, \vec{a}$ | Ce que la notion représente |
| Écrire les équations horaires | deux primitives et les conditions initiales | Les formules |
| Calculer une durée de chute et une portée | $t = \sqrt{2h/g}$ puis $x = v_0 \, t$ | Exercice 1 |
| Trouver la forme de la trajectoire | éliminer $t$ entre $x(t)$ et $y(t)$ | Exercice 2 |
| Trouver un point d'impact | résoudre $y(t) = 0$, puis calculer $x(t)$ | Exemple travaillé |
| Accélération sur un plan incliné | $a = g \sin \alpha - f \, g \cos \alpha$ | Les formules |
| Trouver où s'arrête un chariot lancé sur une pente | $a = -g \sin \alpha$, puis $v(t) = 0$ | Exercice 4 |
| Trouver le sommet et le point de chute d'un jet | $v_y = 0$ au sommet, $y(t) = 0$ à l'impact | Exercice 5 |
| Savoir si une pièce glisse | $\tan \alpha > f$ | Exercice 6 |
| Régler une vitesse pour viser une zone | encadrer $x = v_0 \sqrt{2h/g}$ entre deux limites | Exercice 7 |

# Ressources et liens

- [Vidéos : mouvement dans un champ de pesanteur uniforme en Terminale (YouTube)](https://www.youtube.com/results?search_query=mouvement+champ+de+pesanteur+uniforme+terminale+%C3%A9quations+horaires)
- [Vidéos : deuxième loi de Newton et plan incliné (YouTube)](https://www.youtube.com/results?search_query=deuxi%C3%A8me+loi+de+Newton+plan+inclin%C3%A9+terminale)
- [Vidéos : tracer une trajectoire parabolique avec Python (YouTube)](https://www.youtube.com/results?search_query=python+trajectoire+parabolique+terminale+physique)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
