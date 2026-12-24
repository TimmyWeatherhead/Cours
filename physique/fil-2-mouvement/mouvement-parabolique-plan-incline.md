---
id: Timmy-PHY-MVT-MPAR-001
titre: Mouvement dans le champ de pesanteur et sur un plan incliné
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, vecteur accélération, deuxième loi de Newton, champ de pesanteur, équations horaires, trajectoire parabolique, plan incliné]
metiers: [Conception mécanique et calcul, Outillage]
ordre: 4
resume: Où tombe une pièce éjectée par une presse, et à quelle vitesse arrive-t-elle au bas d'une goulotte ? Les forces donnent l'accélération, puis deux primitives donnent la vitesse et la position. Sans action de l'air, un objet lancé avance régulièrement à l'horizontale, tombe en chute libre à la verticale et décrit une parabole.
---

> **Fil rouge 2 (mouvement)** · **Vient de** : [mouvement uniformément accéléré et chute libre](mrua-chute-libre.md) (1ère) · outil mathématique : [la dérivée, vitesse d'une fonction](../../mathematiques/fil-1-linearite/derivation-vitesse.md), [trigonométrie](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) · **Sert à** : [cinématique du point et du solide](cinematique-point-solide.md) (BUT), [dynamique du solide](dynamique-solide.md) (BUT)

> **Programme officiel** · Programme de spécialité physique-chimie de terminale générale (BO spécial n° 8 du 25 juillet 2019) · « Mouvement et interactions » : vecteurs position, vitesse et accélération, deuxième loi de Newton, mouvement dans un champ de pesanteur uniforme

**À la fin de ce cours, vous saurez :**

- écrire les équations horaires d'un objet lancé (exercices 1, 2 et 5) ;
- trouver sa trajectoire, sa hauteur maximale et son point de chute (exercices 1, 2 et 5) ;
- calculer l'accélération et la vitesse sur un plan incliné (exercices 3, 4 et 6) ;
- choisir une vitesse d'éjection pour viser un bac (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Position, vitesse, accélération

<!-- zone-niveau position-vitesse-acceleration : Seconde → Terminale -->
::: niveau Seconde
Pour décrire le mouvement d'un point $M$, on choisit d'abord un **référentiel**, par exemple le sol de l'atelier. On y fixe un repère : une origine $O$, un axe horizontal $x$ et un axe vertical $y$, orienté vers le haut. À chaque instant, deux **coordonnées** $x$ et $y$, en mètres, donnent la position du point.

Prenons la goutte de lubrifiant de l'exemple travaillé. Elle est lancée horizontalement à 2 m/s, depuis 1,25 m de haut. On la photographie toutes les 0,1 s : c'est une **chronophotographie**.

Entre deux images voisines $M$ et $M'$, la flèche qui va de $M$ à $M'$ est le **vecteur déplacement** $\overrightarrow{MM'}$. En le divisant par la durée $\Delta t = 0{,}1$ s, on obtient une bonne approximation du **vecteur vitesse** $\vec{v}$ :

- à l'horizontale, la goutte avance de 0,2 m à chaque image, soit $0{,}2 / 0{,}1 = 2$ m/s : cette partie de la vitesse ne change pas ;
- à la verticale, elle descend de ≈ 0,049 m entre 0 et 0,1 s, soit ≈ 0,49 m/s en moyenne ;
- entre 0,4 et 0,5 s, elle descend de ≈ 0,441 m, soit ≈ 4,41 m/s en moyenne.

Le vecteur vitesse change donc de valeur et de direction pendant la chute. La grandeur qui dit de combien la vitesse change chaque seconde s'appelle l'**accélération**. Elle n'est pas au programme de Seconde : la Première la prépare, la Terminale la définit.
:::

::: niveau Première
On décrit le mouvement d'un point $M$ dans un repère $(O \,;\, \vec{i}, \vec{j})$ lié au référentiel d'étude, l'axe $(Oy)$ étant vertical vers le haut. Sur une chronophotographie, on prend deux positions voisines $M$ et $M'$, séparées d'une durée $\Delta t$ courte. Elles donnent le **vecteur vitesse** approché :

$$\vec{v} \approx \frac{\overrightarrow{MM'}}{\Delta t}$$

Entre deux instants voisins, le vecteur vitesse varie lui aussi : on construit le **vecteur variation de vitesse** $\Delta\vec{v} = \vec{v}' - \vec{v}$. Prenons la goutte de l'exemple travaillé, lancée horizontalement à 2 m/s :

- la coordonnée horizontale $v_x$ reste égale à 2 m/s ;
- la coordonnée verticale $v_y$ diminue de 0,981 m/s toutes les 0,1 s.

Le quotient $\Delta v_y / \Delta t = -0{,}981 / 0{,}1 = -9{,}81$ m/s² indique de combien la vitesse change en une seconde. La Terminale l'appelle l'**accélération moyenne** entre les deux instants.

Quand $\Delta t$ devient de plus en plus petit, ces quotients se rapprochent d'un **nombre dérivé**, notion du programme de mathématiques de Première. La Terminale définira ainsi la vitesse comme la dérivée de la position, et l'accélération comme la dérivée de la vitesse.
:::

::: niveau Terminale
On décrit le mouvement d'un point $M$ dans un repère $(O \,;\, \vec{i}, \vec{j})$ lié au référentiel d'étude. Trois vecteurs suffisent, et chacun est la dérivée du précédent par rapport au temps :

- le **vecteur position** $\overrightarrow{OM}$, de coordonnées $x(t)$ et $y(t)$ ;
- le **vecteur vitesse** $\vec{v}$, de coordonnées $v_x$ et $v_y$ ;
- le **vecteur accélération** $\vec{a}$, de coordonnées $a_x$ et $a_y$.

$$\vec{v} = \frac{\mathrm{d}\overrightarrow{OM}}{\mathrm{d}t} \qquad \vec{a} = \frac{\mathrm{d}\vec{v}}{\mathrm{d}t}$$

On dérive coordonnée par coordonnée : $v_x$ est la dérivée de $x$, et $a_x$ celle de $v_x$. Le quotient $\Delta \vec{v} / \Delta t$ de Première, une accélération moyenne, devient ainsi une grandeur instantanée. Elle peut varier en valeur et en direction.
:::

::: facile
On décrit le mouvement avec 3 flèches.
La **position** dit où est le point.
La **vitesse** dit comment la position change.
L'**accélération** dit comment la vitesse change.
:::

## La deuxième loi de Newton

Dans un **référentiel galiléen**, la somme des forces extérieures appliquées à un système de masse constante est égale au produit de sa masse par son vecteur accélération :

$$\sum \vec{F}_{\text{ext}} = m \, \vec{a}$$

Un référentiel est dit galiléen quand le principe d'inertie y est vrai. Pour un objet étendu, comme une pièce, $\vec{a}$ est l'accélération de son **centre de masse**, le point où l'on peut considérer toute sa masse réunie.

<!-- zone-niveau methode-resolution : Seconde → Terminale -->
::: niveau Seconde
Cette relation, la **deuxième loi de Newton**, n'est pas au programme de Seconde. En Seconde, on dispose du **principe d'inertie** : si le vecteur vitesse d'un système varie, les forces qui s'exercent sur lui ne se compensent pas. C'est le cas de la goutte. Seul son poids $P = m \, g$ agit, vers le bas, et sa vitesse de descente augmente.

La deuxième loi dit en plus **de combien** la vitesse change. Quand le poids agit seul, la vitesse de descente augmente de 9,81 m/s chaque seconde, soit 0,981 m/s toutes les 0,1 s. La masse de la goutte n'y change rien.

La méthode suit toujours le même ordre :

1. on définit le **système** (la goutte) et le **référentiel** (le sol de l'atelier) ;
2. on fait l'**inventaire des forces** (ici, le poids seul) ;
3. on en déduit comment la vitesse change ;
4. on remonte à la position.

Exemple : la goutte part de 1,25 m de haut, sans vitesse verticale. Après $t$ secondes, elle descend à $9{,}81 \times t$ m/s. On établira en Terminale que sa hauteur, en mètres, vaut $y = 1{,}25 - 4{,}905 \, t^2$.

On peut déjà le contrôler. À $t = 0{,}1$ s, $y = 1{,}25 - 0{,}049\,05 \approx 1{,}201$ m : c'est la hauteur de la goutte sur la deuxième image. Les valeurs de départ, 1,25 m de haut et 2 m/s à l'horizontale, sont les **conditions initiales**.
:::

::: niveau Première
En Première, on écrit cette loi sous une forme approchée, pour une durée $\Delta t$ courte :

$$\sum \vec{F} \approx m \, \frac{\Delta \vec{v}}{\Delta t}$$

Pour une même somme des forces, la variation de vitesse est d'autant plus faible que la masse est grande : c'est le **rôle de la masse**.

Exemple de l'exercice 3 : une pièce de 2 kg glisse sans frottement sur un plan incliné à 15°. La seule force non compensée est la partie du poids le long du plan, ≈ 5,08 N. On en tire $\Delta v / \Delta t \approx 5{,}08 / 2 \approx 2{,}54$ m/s².

La Terminale remplace le quotient $\Delta \vec{v} / \Delta t$ par le vecteur accélération $\vec{a}$. La méthode suit toujours le même ordre :

1. on définit le système et le référentiel ;
2. on fait le **bilan des forces** ;
3. on applique la deuxième loi pour obtenir la variation de vitesse par seconde ;
4. on remonte à la vitesse, puis à la position.

Vérifions-le pour la goutte de l'exemple travaillé. Sa hauteur $y(t) = 1{,}25 - 4{,}905 \, t^2$ a pour dérivée $-9{,}81 \, t$, la vitesse verticale. Celle-ci a pour dérivée $-9{,}81$ m/s².

Faire le chemin inverse, c'est chercher une **primitive**, une fonction dont on connaît la dérivée : cette notion est vue en mathématiques en Terminale. Les valeurs à $t = 0$, 1,25 m de haut et 2 m/s à l'horizontale, sont les **conditions initiales**.
:::

::: niveau Terminale
Le référentiel terrestre est considéré comme galiléen pour les mouvements de courte durée étudiés à l'atelier. La méthode de résolution est toujours la même :

1. on définit le système et le référentiel ;
2. on fait le **bilan des forces** ;
3. on applique la deuxième loi de Newton pour obtenir $\vec{a}$ ;
4. on remonte à $\vec{v}$, puis à $\overrightarrow{OM}$, par **primitives successives**.

À chaque primitive apparaît une constante. Ce sont les **conditions initiales**, la vitesse et la position à $t = 0$, qui la fixent.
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
On lance un objet, appelé **projectile**, et on néglige l'action de l'air. La seule force qui s'exerce sur lui est son **poids** $\vec{P}$, vertical, vers le bas. Sa valeur est $P = m \, g$, avec $g = 9{,}81$ N/kg. On dit que l'objet est en **chute libre**.

On regarde séparément l'horizontale et la verticale, pour le lancer à 2 m/s depuis 1,25 m de haut (dessin ci-dessous) :

- **à l'horizontale**, aucune force n'agit, puisque le poids est vertical. La vitesse ne change pas : les positions avancent de 0,2 m toutes les 0,1 s. Le mouvement est **uniforme** ;
- **à la verticale**, le poids n'est compensé par rien : la vitesse de descente augmente. D'une image à la suivante, la goutte descend de ≈ 0,049 m, ≈ 0,147 m, ≈ 0,245 m, ≈ 0,343 m, puis ≈ 0,441 m.

Ces deux mouvements se font en même temps, sans se gêner. La trajectoire a la forme de la courbe de la fonction carré, retournée vers le bas : c'est une **parabole**. On montrera en Terminale que son équation est ici $y \approx 1{,}25 - 1{,}226 \, x^2$, avec $x$ et $y$ en mètres.
:::

::: niveau Première
Un projectile qui n'est soumis qu'à son poids $\vec{P} = m \, \vec{g}$ est en **chute libre**. Près du sol de l'atelier, le **champ de pesanteur** $\vec{g}$ est le même en tout point : vertical, vers le bas, de valeur $g = 9{,}81$ N/kg. On dit qu'il est **uniforme**.

D'après la deuxième loi de Newton, la variation du vecteur vitesse $\Delta\vec{v}$ pendant une durée $\Delta t$ a la direction et le sens du poids. Elle est verticale, vers le bas, et vaut $g \, \Delta t$ quelle que soit la masse. Prenons le lancer horizontal à 2 m/s depuis 1,25 m de haut (dessin ci-dessous) :

- **selon l'axe horizontal**, aucune force n'agit. La coordonnée $v_x$ reste égale à 2 m/s : le mouvement est **uniforme**, et la goutte avance de 0,2 m à chaque image ;
- **selon l'axe vertical**, la coordonnée $v_y$ diminue de 9,81 m/s chaque seconde. C'est une **chute libre** : la goutte descend de plus en plus vite.

Ces deux mouvements se déroulent en même temps, sans s'influencer. Leur combinaison donne une **parabole**, la courbe d'une fonction polynôme du second degré. Ici, $y \approx 1{,}25 - 1{,}226 \, x^2$, une équation que l'on établira en Terminale.
:::

::: niveau Terminale
Près du sol, le vecteur $\vec{g}$ est le même en tout point : le **champ de pesanteur** est **uniforme**. Un projectile qui n'est soumis qu'à son poids a pour accélération $\vec{a} = \vec{g}$, verticale et dirigée vers le bas. Sa masse n'intervient pas.

Avec un axe $(Oy)$ orienté vers le haut :

- **selon l'axe horizontal**, aucune force n'agit. La coordonnée $v_x$ reste constante : le mouvement est **uniforme** ;
- **selon l'axe vertical**, l'accélération vaut $-g$ : c'est une **chute libre**.

Ces deux mouvements se déroulent en même temps, sans s'influencer. Leur combinaison donne une trajectoire en forme de **parabole**. Une seule exception : un objet lancé tout droit vers le haut ou vers le bas reste sur une droite verticale.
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
Une pièce glisse sur un plan incliné d'un angle $\alpha$ avec l'horizontale. On choisit un repère **lié au plan** : un axe $x$ le long de la pente, vers le bas, et un axe $y$ perpendiculaire au plan. Le mouvement se fait alors sur un seul axe, l'axe $x$.

Le poids $\vec{P}$, vertical, est penché par rapport à ces deux axes. On le remplace par deux vecteurs qui, mis bout à bout, donnent $\vec{P}$ : l'un le long de la pente, l'autre perpendiculaire au plan. Ils forment avec $\vec{P}$ un triangle rectangle dont $\vec{P}$ est l'hypoténuse.

L'angle entre $\vec{P}$ et la perpendiculaire au plan vaut lui aussi $\alpha$. On calcule donc les deux parties avec le sinus et le cosinus. Prenons la pièce de l'exercice 3 : 2 kg, soit $P = 2 \times 9{,}81 = 19{,}62$ N, sur un plan à 15°.

- La partie le long de la pente vaut $P \sin \alpha = 19{,}62 \times \sin 15° \approx 5{,}08$ N : elle entraîne la pièce vers le bas.
- La partie perpendiculaire au plan vaut $P \cos \alpha = 19{,}62 \times \cos 15° \approx 18{,}95$ N : elle appuie la pièce contre le plan.

Le plan agit sur la pièce par une force de contact, la **réaction**. Sa partie perpendiculaire au plan, notée $R_N$, compense exactement l'appui : ≈ 18,95 N.

Si le contact n'est pas parfaitement glissant, le plan exerce aussi une force le long de la pente, notée $R_T$, qui freine la pièce : c'est le **frottement**. Le calcul de sa valeur, avec le [modèle de Coulomb](../fil-1-forces-equilibre/frottement-adherence.md), vient plus tard, en Terminale, dans la spécialité sciences de l'ingénieur.
:::

::: niveau Première
Un solide glisse sur un plan incliné d'un angle $\alpha$. On choisit un repère orthonormé **lié au plan** : un axe $(Ox)$ le long de la ligne de plus grande pente, vers le bas, et un axe $(Oy)$ perpendiculaire au plan.

On **projette** alors le poids sur chacun des axes, comme pour le produit scalaire en mathématiques. La flèche de $\vec{P}$ et ses deux projetés forment un triangle rectangle dont $\vec{P}$ est l'hypoténuse. L'angle entre $\vec{P}$ et l'axe $(Oy)$ vaut $\alpha$. Pour la pièce de 2 kg de l'exercice 3, sur un plan à 15°, $P = 19{,}62$ N :

- la composante $P \sin \alpha \approx 5{,}08$ N entraîne le solide le long du plan ;
- la composante $P \cos \alpha \approx 18{,}95$ N l'appuie contre le plan.

La réaction du plan a une composante normale $R_N$, perpendiculaire au plan, et une composante tangentielle $R_T$, le long du plan : le **frottement**. Pendant le glissement, le [modèle de Coulomb](../fil-1-forces-equilibre/frottement-adherence.md) donne $R_T = f \, R_N$, où $f$ est le coefficient de frottement. Ce modèle est étudié en Terminale, dans la spécialité sciences de l'ingénieur.

Avec $f = 0{,}15$, comme dans l'exercice 6, le frottement vaut $0{,}15 \times 18{,}95 \approx 2{,}84$ N. Il reste $5{,}08 - 2{,}84 \approx 2{,}24$ N pour entraîner la pièce. On en tire $\Delta v / \Delta t \approx 2{,}24 / 2 \approx 1{,}12$ m/s².
:::

::: niveau Terminale
Un solide glisse sur un plan incliné d'un angle $\alpha$ avec l'horizontale. On choisit un repère **lié au plan** : un axe $(Ox)$ le long de la ligne de plus grande pente, vers le bas, et un axe $(Oy)$ perpendiculaire au plan.

Le poids se décompose alors en deux composantes : $P \sin \alpha$ entraîne le solide le long du plan, $P \cos \alpha$ l'appuie contre lui.

La réaction du plan a une composante normale $R_N$, perpendiculaire au plan, et une composante tangentielle $R_T$, le long du plan : c'est le **frottement**. Pendant le glissement, le [modèle de Coulomb](../fil-1-forces-equilibre/frottement-adherence.md) donne $R_T = f \, R_N$, où $f$ est le coefficient de frottement, sans unité.

Le programme de physique-chimie ne nomme ni le plan incliné ni ce modèle. Le plan incliné est ici une application de la deuxième loi de Newton ; le modèle de Coulomb vient de la spécialité sciences de l'ingénieur.
:::

```mermaid
flowchart TB
    B["Bilan des forces"] --> N["Deuxième loi :<br/>ΣF = m a"]
    N --> A["Vecteur<br/>accélération"]
    A --> V["Primitive :<br/>vecteur vitesse"]
    V --> P["Primitive :<br/>vecteur position"]
    P --> T["Équation de<br/>la trajectoire"]
```

> **À retenir** :
>
> - **Méthode.** La deuxième loi de Newton donne l'accélération ; deux primitives, avec les conditions initiales, donnent la vitesse puis la position.
> - **Objet lancé.** Mouvement uniforme à l'horizontale, chute libre à la verticale : la trajectoire est une parabole.

::: facile
Une pièce glisse sur une pente.
On choisit un axe le long de la pente.
Une partie du poids tire la pièce vers le bas de la pente.
L'autre partie appuie la pièce contre la pente.
Le frottement freine la pièce.
:::

# Les formules

## Équations horaires d'un projectile

Un projectile part de la hauteur $y_0$, avec une vitesse de valeur $v_0$ qui fait un angle $\theta$ (lettre grecque « thêta ») avec l'horizontale. L'origine est au sol, à la verticale du départ, et l'axe $(Oy)$ est orienté vers le haut. On néglige l'action de l'air. Les coordonnées de la vitesse sont :

$$v_x(t) = v_0 \cos \theta \qquad v_y(t) = -g \, t + v_0 \sin \theta$$

Celles de la position sont les **équations horaires** du mouvement :

$$x(t) = (v_0 \cos \theta) \, t \qquad y(t) = -\frac{1}{2} \, g \, t^2 + (v_0 \sin \theta) \, t + y_0$$

- $x$ et $y$ sont en mètres, $t$ en secondes, $v_0$ en m/s ;
- $\theta$ est positif si l'objet est lancé vers le haut, négatif s'il est lancé vers le bas ;
- $g = 9{,}81$ m/s² est l'intensité de la pesanteur.

Par exemple, une bille lancée horizontalement à 3 m/s a parcouru $3 \times 0{,}2 = 0{,}6$ m à l'horizontale après 0,2 s.

**Ce que cela représente.**

- **Données.** La vitesse initiale $v_0$, l'angle $\theta$, la hauteur de départ $y_0$ et $g$.
- **Méthode.** La deuxième loi donne $a_x = 0$ et $a_y = -g$ ; une primitive donne la vitesse, une seconde la position.
- **Résultat.** $v_x = v_0 \cos \theta$ ne dépend pas du temps, et $v_y$ diminue de $g$ chaque seconde.
- **Interprétation.** Les deux axes se calculent séparément. Seul le temps $t$ les relie.

::: demonstration Des forces aux équations horaires

**Données.** Un projectile de masse $m$, soumis à son seul poids dans un champ de pesanteur uniforme. À $t = 0$, il est en $(0 \,;\, y_0)$. Sa vitesse, de valeur $v_0$, fait un angle $\theta$ avec l'horizontale. L'axe $(Ox)$ est horizontal, dans le plan vertical qui contient cette vitesse.

**On cherche.** Les coordonnées de la vitesse et de la position à l'instant $t$.

**Raisonnement.** Démonstration directe : la deuxième loi de Newton donne l'accélération, puis on cherche deux fois une primitive.

**Étape 1, l'accélération.** Le poids est la seule force :

$$m \, \vec{a} = m \, \vec{g}$$

On divise les deux membres par $m$, non nulle : $\vec{a} = \vec{g}$. Le vecteur $\vec{g}$ est vertical, vers le bas, et l'axe $(Oy)$ est orienté vers le haut :

$$a_x = 0 \qquad a_y = -g$$

**Étape 2, les primitives.** Les conditions initiales sont $v_x(0) = v_0 \cos \theta$, $v_y(0) = v_0 \sin \theta$, $x(0) = 0$ et $y(0) = y_0$.

:::: calcul De l'accélération à la position
- [3] La vitesse est une primitive de l'accélération ; la position est une primitive de la vitesse.
- [4] Une primitive d'une constante $k$ est $k\,t + C$ ; une primitive de $k\,t$ est $k\,t^2 / 2 + C$. Chaque constante $C$ se lit à $t = 0$.
- [4] Sur $(Ox)$, $a_x = 0$ : la vitesse est constante, égale à sa valeur initiale. Sur $(Oy)$, $a_y = -g$ donne $-g\,t + C$, et la valeur à $t = 0$ donne $C = v_0 \sin \theta$ :

  $$v_x = v_0 \cos \theta \qquad v_y = -g\,t + v_0 \sin \theta$$

- [1] On prend une primitive de chaque coordonnée, avec $x(0) = 0$ et $y(0) = y_0$ :

  $$x = (v_0 \cos \theta)\,t \qquad y = -\frac{1}{2}\,g\,t^2 + (v_0 \sin \theta)\,t + y_0$$

::::

**Étape 3, le mouvement est plan.** Sur un troisième axe, perpendiculaire aux deux autres, l'accélération, la vitesse initiale et la position initiale sont nulles. Cette coordonnée reste donc nulle : l'objet ne quitte pas le plan vertical qui contient sa vitesse de départ.

**Conclusion.** Les coordonnées de la vitesse, en m/s, et de la position, en mètres, sont celles de la formule. La masse $m$ a disparu : une bille lourde et une bille légère lancées de la même façon suivent la même trajectoire.

**Source.** [T. Pardoen, *LEPL1201, cours 1 : Cinématique*, université catholique de Louvain, 2024-2025, « Le projectile en 2D (I) »](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours1-cinematique.pdf)

:::

## Trajectoire, durée et portée d'un lancer horizontal

Pour un **lancer horizontal** depuis la hauteur $h$, on a $\theta = 0$ et $y_0 = h$. En éliminant le temps, on obtient l'**équation de la trajectoire** :

$$y = h - \frac{g}{2 \, v_0^2} \, x^2$$

La **durée de chute** $t_c$ est l'instant où l'objet touche le sol. La **portée** $x_{\text{sol}}$ est la distance horizontale parcourue à cet instant :

$$t_c = \sqrt{\frac{2 \, h}{g}} \qquad x_{\text{sol}} = v_0 \, \sqrt{\frac{2 \, h}{g}}$$

Avec $h$ en mètres et $g$ en m/s², $t_c$ est en secondes et $x_{\text{sol}}$ en mètres. Par exemple, une chute de 4,905 m dure $\sqrt{2 \times 4{,}905 / 9{,}81} = 1$ s. Un objet lancé horizontalement à 3 m/s de cette hauteur tombe donc à 3 m.

**Ce que cela représente.**

- **Données.** La vitesse initiale $v_0$, la hauteur de départ $h$ et $g$.
- **Méthode.** On isole $t = x / v_0$ dans $x(t)$, puis on le remplace dans $y(t)$.
- **Résultat.** $y = h - k \, x^2$ avec $k = g / (2 \, v_0^2)$ : une parabole tournée vers le bas.
- **Interprétation.** La durée de chute ne dépend pas de la vitesse $v_0$ : lancé plus fort, l'objet va plus loin, mais il touche le sol au même instant.

::: demonstration Du temps à la trajectoire

**Données.** Les équations horaires d'un lancer horizontal, $x = v_0\,t$ et $y = h - g\,t^2 / 2$, avec $v_0 > 0$ et $h > 0$.

**On cherche.** L'équation de la trajectoire, la durée de chute et la portée.

**Raisonnement.** Démonstration directe : on élimine le temps entre les deux équations, puis on cherche l'instant où $y = 0$.

**Étape 1, la trajectoire.** On isole $t$ dans la première équation, puis on le remplace dans la seconde.

:::: calcul Éliminer le temps
- [3] On divise les deux membres de $x = v_0\,t$ par $v_0$, qui n'est pas nul :

  $$t = \frac{x}{v_0}$$

- [4] On remplace $t$ dans $y$ :

  $$y = h - \frac{1}{2}\,g \left( \frac{x}{v_0} \right)^2$$

- [1] Le carré d'un quotient est le quotient des carrés :

  $$y = h - \frac{g}{2\,v_0^2}\,x^2$$

::::

**Étape 2, la durée de chute.** L'objet touche le sol quand $y = 0$ :

$$\frac{1}{2}\,g\,t_c^2 = h$$

On multiplie les deux membres par $2$, on les divise par $g$, puis on prend la racine carrée, car $t_c$ est positif :

$$t_c = \sqrt{\frac{2\,h}{g}}$$

**Étape 3, la portée.** À cet instant, $x = v_0\,t_c$ :

$$x_{\text{sol}} = v_0\,\sqrt{\frac{2\,h}{g}}$$

**Conclusion.** La trajectoire est une parabole. La durée de chute est en secondes, la portée en mètres. La portée est proportionnelle à $v_0$.

**Source.** [R. Gruetter, *Phys I SV 2013, leçon 2 : Cinématique vectorielle*, École polytechnique fédérale de Lausanne, « Mouvements paraboliques », page 2-13](https://documents.epfl.ch/users/g/gr/gruetter/www/course/Le%C3%A7on_02.pdf)

:::

Si l'objet n'est pas lancé à l'horizontale, ces deux formules ne s'appliquent plus. On résout $y(t) = 0$ avec les équations horaires complètes, comme dans les exercices 5 et 6.

## Glissement sur un plan incliné

Un solide glisse vers le bas d'un plan incliné d'un angle $\alpha$, avec un coefficient de frottement $f$. L'axe $(Ox)$ est orienté vers le bas de la pente. La réaction normale vaut :

$$R_N = m \, g \cos \alpha$$

L'accélération le long de la pente vaut :

$$a = g \sin \alpha - f \, g \cos \alpha$$

- $m$ est la masse, en kg, et $R_N$ la réaction normale, en newtons ;
- $a$ est l'accélération, en m/s² ;
- $f$ est le coefficient de frottement, sans unité.

Par exemple, sans frottement et sur une pente à 30°, $a = 9{,}81 \times 0{,}5 = 4{,}905$ m/s², la moitié de $g$.

L'accélération est constante : les relations du [mouvement uniformément accéléré](mrua-chute-libre.md) s'appliquent. Un solide parti sans vitesse atteint, après une distance $L$, la vitesse $v = \sqrt{2 \, a \, L}$.

**Ce que cela représente.**

- **Données.** Le poids $P = m \, g$, l'angle $\alpha$ du plan et le coefficient de frottement $f$.
- **Méthode.** Selon $(Oy)$, le solide ne décolle pas et ne s'enfonce pas : $R_N - P \cos \alpha = 0$.
- **Résultat.** Selon $(Ox)$, la composante $P \sin \alpha$ entraîne le solide, et le frottement $R_T = f \, R_N$ le freine.
- **Interprétation.** Sans frottement, il reste $a = g \sin \alpha$ : l'accélération n'est qu'une fraction de $g$, la même pour toutes les masses.

![Solide sur un plan incliné d'un angle α : le poids P se décompose en P sin α le long du plan et P cos α perpendiculaire au plan ; R_N compense P cos α ; le frottement R_T s'oppose au glissement ; a = g sin α − f g cos α](img/par-plan.svg)

::: demonstration L'accélération sur la pente

**Données.** Un solide de masse $m$ glisse vers le bas d'un plan incliné d'un angle $\alpha$ avec l'horizontale. Pendant le glissement, le modèle de Coulomb donne $R_T = f \, R_N$. Sans frottement, on prend $f = 0$.

**On cherche.** La réaction normale $R_N$ et l'accélération $a$ le long de la pente.

**Raisonnement.** Démonstration directe : on projette la deuxième loi de Newton sur les deux axes liés au plan.

**Étape 1, les forces.** Le poids, de valeur $P = m \, g$, a pour coordonnées $(P \sin \alpha \,;\, -P \cos \alpha)$. La réaction normale est selon $(Oy)$. Le frottement s'oppose au glissement : sa coordonnée sur $(Ox)$ est $-R_T$.

**Étape 2, perpendiculairement au plan.** Le solide reste en contact avec le plan : l'accélération selon $(Oy)$ est nulle.

$$R_N - m \, g \cos \alpha = 0$$

On ajoute $m \, g \cos \alpha$ aux deux membres :

$$R_N = m \, g \cos \alpha$$

**Étape 3, le long du plan.** La deuxième loi donne :

$$m \, a = m \, g \sin \alpha - R_T$$

:::: calcul Isoler l'accélération
- [3] Le frottement vaut $R_T = f \, R_N$. On remplace $R_N$ par son expression :

  $$m \, a = m \, g \sin \alpha - f \, m \, g \cos \alpha$$

- [4] La masse $m$ est en facteur dans les trois termes, et elle n'est pas nulle : on divise les deux membres par $m$.
- [1] Il reste l'accélération, qui ne dépend plus de la masse :

  $$a = g \sin \alpha - f \, g \cos \alpha$$

::::

**Conclusion.** La réaction normale est en newtons, l'accélération en m/s². La formule n'est vraie que pendant le glissement vers le bas.

**Source.** [T. Pardoen, *LEPL1201, cours 5 : Forces de frottement*, université catholique de Louvain, « Application 1 – avec la dynamique »](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours5-frottement.pdf) ; pour le cas sans frottement, [R. Gruetter, *Phys I SV 2013, leçon 4 : Dynamique du mouvement rectiligne*, École polytechnique fédérale de Lausanne, page 4-5](https://documents.epfl.ch/users/g/gr/gruetter/www/course/Le%C3%A7on_04.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\vec{a}$ | vecteur accélération, en m/s² | $\vec{g}$ pour un copeau projeté |
| $v_0$, $\theta$ | vitesse initiale, en m/s, et angle de lancement | copeau éjecté par une fraise |
| $v_x$, $v_y$ | coordonnées du vecteur vitesse, en m/s | vitesse d'impact d'une goutte d'huile |
| $t_c$, $x_{\text{sol}}$ | durée de chute, en s, et portée, en m | pièce éjectée vers un bac |
| $\alpha$ | angle du plan incliné avec l'horizontale | plan de chargement à 15° |
| $R_N$, $R_T$ | composantes normale et tangentielle de la réaction, en N | appui et frottement de la pièce sur le plan |
| $f$ | coefficient de frottement, sans unité | 0,15 dans l'exercice 6 |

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

Au BUT, la [cinématique](cinematique-point-solide.md) étendra ces outils au solide, avec ses rotations et le champ des vitesses. La [dynamique du solide](dynamique-solide.md) ajoutera le principe fondamental en rotation.

# Exemple travaillé

**Une goutte de lubrifiant projetée par un arbre.** Un arbre tourne à 1,25 m au-dessus du sol. Une goutte le quitte avec une vitesse horizontale de 2 m/s. On néglige l'action de l'air ; $g = 9{,}81$ m/s².

À quelle distance de la verticale de l'arbre la goutte touche-t-elle le sol, et avec quelle vitesse ? Le résultat dit où placer le bac de récupération.

**Étape 1, poser le problème.** Système : la goutte, modélisée par un point. Référentiel terrestre, supposé galiléen. Seule force : le poids. Repère : origine au sol à la verticale de l'arbre, $(Oy)$ vers le haut. Conditions initiales : $x_0 = 0$, $y_0 = 1{,}25$ m, $v_{0x} = 2$ m/s, $v_{0y} = 0$.

**Étape 2, écrire les équations horaires.** La deuxième loi de Newton donne $\vec{a} = \vec{g}$. Les équations horaires du cours, avec $\theta = 0$, s'écrivent :

$$x(t) = v_0 \, t \qquad y(t) = y_0 - \frac{1}{2} \, g \, t^2$$

Application numérique : $v_0 = 2$ m/s, $y_0 = 1{,}25$ m, et le coefficient de $t^2$ vaut :

$$\frac{1}{2} \, g = \frac{9{,}81}{2} = 4{,}905 \text{ m/s}^2$$

$$x(t) = 2 \, t \qquad y(t) = 1{,}25 - 4{,}905 \, t^2$$

**Étape 3, trouver l'instant de l'impact.** La goutte touche le sol quand $y = 0$ :

$$y_0 - \frac{1}{2} \, g \, t^2 = 0$$

On ajoute $g \, t^2 / 2$ aux deux membres :

$$\frac{1}{2} \, g \, t^2 = y_0$$

On multiplie les deux membres par $2 / g$, non nul :

$$t^2 = \frac{2 \, y_0}{g}$$

L'instant $t$ est positif : on prend la racine carrée.

$$t = \sqrt{\frac{2 \, y_0}{g}} = \sqrt{\frac{2 \times 1{,}25}{9{,}81}} \approx 0{,}505 \text{ s}$$

**Étape 4, calculer la distance et la vitesse.** On reporte cet instant dans les équations horaires et dans les coordonnées de la vitesse :

$$x = v_0 \, t = 2 \times 0{,}505 \approx 1{,}01 \text{ m} \qquad v_y = -g \, t = -9{,}81 \times 0{,}505 \approx -4{,}95 \text{ m/s}$$

$$v = \sqrt{v_x^2 + v_y^2} = \sqrt{2^2 + 4{,}95^2} \approx 5{,}34 \text{ m/s}$$

L'angle $\beta$ de la vitesse sous l'horizontale vérifie, dans le triangle rectangle formé par $v_x$ et $v_y$ :

$$\tan \beta = \frac{|v_y|}{v_x} = \frac{4{,}95}{2} \approx 2{,}48$$

La calculatrice donne $\beta \approx 68°$.

**Étape 5, conclure.** La goutte touche le sol à environ 1,01 m de la verticale de l'arbre. Elle arrive à ≈ 5,34 m/s, dans une direction inclinée d'environ 68° sous l'horizontale. Le bac de récupération doit couvrir cette zone.

![Trajectoire de la goutte : parabole partant de 1,25 m avec 2 m/s horizontalement, une position toutes les 0,1 s ; impact au sol à ≈ 1,01 m ; vitesse d'arrivée de composantes 2 m/s et ≈ −4,95 m/s, soit ≈ 5,34 m/s](img/par-graphe-ex.svg)

**Sur le graphe.**

- **Positions.** Une toutes les 0,1 s : elles avancent toujours de 0,2 m horizontalement, mais descendent de plus en plus vite.
- **Flèche verte.** Au point d'impact, la composante horizontale de la vitesse vaut toujours 2 m/s.
- **Flèche violette.** La composante verticale, dirigée vers le bas, a grandi jusqu'à ≈ 4,95 m/s.
- **Interprétation.** Le mouvement est la superposition d'un mouvement uniforme et d'une chute libre.

# Pièges classiques

> **Piège classique** : mettre $g$ dans le mouvement horizontal.
>
> - **Copie fautive.** « La goutte part à 2 m/s à l'horizontale, donc $v_x = 2 - 9{,}81 \, t$. »
> - **Diagnostic.** Le poids est vertical : aucune force n'agit selon $(Ox)$.
> - **Correction.** $v_x = 2$ m/s pendant toute la chute. Les deux axes n'ont en commun que le temps.

> **Piège n°2** : permuter sinus et cosinus sur un plan incliné.
>
> - **Copie fautive.** « À 15°, la composante du poids le long du plan vaut $19{,}62 \times \cos 15° \approx 18{,}95$ N. »
> - **Diagnostic.** Sur un plan horizontal, $\cos 0° = 1$ : tout le poids entraînerait la pièce, ce qui est absurde.
> - **Correction.** Le long du plan, c'est $P \sin \alpha = 19{,}62 \times \sin 15° \approx 5{,}08$ N.

> **Piège n°3** : calculer un glissement pour une pièce qui ne glisse pas.
>
> - **Copie fautive.** « Pente de 5°, $f = 0{,}15$ : $a = 9{,}81 \times (\sin 5° - 0{,}15 \times \cos 5°) \approx -0{,}61$ m/s². »
> - **Diagnostic.** Posée au repos, la pièce remonterait la pente. Or $\tan 5° \approx 0{,}09$ est plus petit que $f$.
> - **Correction.** La pièce reste immobile. On vérifie la [condition d'adhérence](../fil-1-forces-equilibre/frottement-adherence.md) avant tout calcul de mouvement.

> **Piège n°4** : se tromper de signe devant $g$.
>
> - **Copie fautive.** « $(Oy)$ vers le haut, départ à 1,25 m : $y = 1{,}25 + 4{,}905 \, t^2$. »
> - **Diagnostic.** La hauteur augmenterait : la goutte ne toucherait jamais le sol.
> - **Correction.** Le poids est dirigé vers le bas, donc $a_y = -g$ et $y = 1{,}25 - 4{,}905 \, t^2$.

> **Piège n°5** : additionner les deux coordonnées de la vitesse.
>
> - **Copie fautive.** « Au sol, $v_x = 2$ et $v_y = -4{,}95$ m/s, donc $v = 2 + 4{,}95 = 6{,}95$ m/s. »
> - **Diagnostic.** Les deux coordonnées sont portées par des axes perpendiculaires.
> - **Correction.** D'après le théorème de Pythagore, $v = \sqrt{2^2 + 4{,}95^2} \approx 5{,}34$ m/s.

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

**Étape 1, les équations horaires.** On part de l'accélération.

:::: calcul Équations horaires de la bille
- [3] La deuxième loi de Newton donne $a_x = 0$ et $a_y = -g$. À $t = 0$, $v_x = v_0$, $v_y = 0$, $x = 0$ et $y = y_0$.
- [4] Une première primitive donne la vitesse :

  $$v_x = v_0 \qquad v_y = -g\,t$$

- [2] Une seconde primitive donne la position :

  $$x = v_0\,t \qquad y = y_0 - \frac{1}{2}\,g\,t^2$$

- [1] Application numérique :

  $$x(t) = 1{,}5\,t \qquad y(t) = 0{,}8 - 4{,}905\,t^2$$

::::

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

1. Établir les équations horaires $x(t)$ et $y(t)$ du copeau, l'origine étant au sol à la verticale du départ du copeau et $(Oy)$ vers le haut.
2. En déduire l'équation de la trajectoire.
3. À quelle distance le copeau toucherait-il le sol sans obstacle ?
4. Un carter de 0,5 m de haut est placé à 1,2 m de la fraise. Arrête-t-il le copeau ?

**Solution**

1. Le copeau n'est soumis qu'à son poids : $a_x = 0$ et $a_y = -g$. Avec $v_x(0) = 3$ m/s, $v_y(0) = 0$, $x(0) = 0$ et $y(0) = 1{,}0$ m, on obtient :

   $$x(t) = 3 \, t \qquad y(t) = 1{,}0 - 4{,}905 \, t^2$$

2. On remplace $t$ par $x / 3$ :

   $$y = 1{,}0 - \frac{9{,}81}{2 \times 9} \, x^2 = 1{,}0 - 0{,}545 \, x^2$$

3. Pour $y = 0$, on trouve $x^2 = 1{,}0 / 0{,}545$, et $x$ est positif : $x \approx 1{,}35$ m.

4. En $x = 1{,}2$ m, le copeau est à $y \approx 0{,}22$ m, sous le haut du carter : le carter l'arrête.

::: demonstration

**Données.** $v_0 = 3$ m/s, horizontale ; $h = 1{,}0$ m ; $g = 9{,}81$ m/s² ; carter en $x_c = 1{,}2$ m, haut de 0,5 m.

**On cherche.** Les équations horaires, la trajectoire, la portée sans obstacle et la hauteur du copeau au niveau du carter.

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
- [4] Une primitive d'une constante $k$ est $k\,t + C$, et une primitive de $k\,t$ est $k\,t^2 / 2 + C$ ; chaque constante $C$ se lit à $t = 0$.
- [4] Sur $x$ : $a_x = 0$ donne $v_x = C_1$, et $v_x(0) = v_0$ donne $C_1 = v_0$. Puis $x = v_0\,t + C_2$, et $x(0) = 0$ donne $C_2 = 0$.
- [4] Sur $y$ : $a_y = -g$ donne $v_y = -g\,t + C_3$, et $v_y(0) = 0$ donne $C_3 = 0$. Puis $y = -g\,t^2 / 2 + C_4$, et $y(0) = h$ donne $C_4 = h$.
- [1] Les équations horaires du copeau sont :

  $$v_x = v_0 \qquad v_y = -g \, t \qquad x = v_0 \, t \qquad y = h - \frac{1}{2} \, g \, t^2$$

::::

**Étape 3, trajectoire.** On isole $t$ dans $x = v_0 \, t$ en divisant par $v_0$ :

$$t = \frac{x}{v_0}$$

On remplace $t$ dans $y$ :

$$y = h - \frac{1}{2} \, g \left( \frac{x}{v_0} \right)^2 = h - \frac{1}{2} \, g \, \frac{x^2}{v_0^2}$$

On regroupe les constantes :

$$y = h - \frac{g}{2 \, v_0^2} \, x^2$$

**Étape 4, portée.** Le copeau touche le sol quand $y = 0$ :

$$h - \frac{g}{2 \, v_0^2} \, x_{\text{sol}}^{\,2} = 0$$

On ajoute le terme en $x_{\text{sol}}^{\,2}$ aux deux membres :

$$\frac{g}{2 \, v_0^2} \, x_{\text{sol}}^{\,2} = h$$

On multiplie les deux membres par $2 \, v_0^2$, puis on divise par $g$ :

$$x_{\text{sol}}^{\,2} = \frac{2 \, h \, v_0^2}{g}$$

On prend la racine carrée, $x_{\text{sol}}$ étant positif :

$$x_{\text{sol}} = v_0 \, \sqrt{\frac{2 \, h}{g}}$$

**Étape 5, hauteur au niveau du carter.** On remplace $x$ par $x_c$ dans l'équation de la trajectoire :

$$y(x_c) = h - \frac{g}{2 \, v_0^2} \, x_c^2$$

**Étape 6, application numérique.** On calcule d'abord le coefficient de la parabole :

$$\frac{g}{2 \, v_0^2} = \frac{9{,}81}{2 \times 3^2} = 0{,}545 \text{ m}^{-1} \qquad y = 1{,}0 - 0{,}545 \, x^2$$

Ce quotient est exact, car $18 \times 0{,}545 = 9{,}81$. La portée vaut :

$$x_{\text{sol}} = 3 \times \sqrt{\frac{2 \times 1{,}0}{9{,}81}} \approx 1{,}35 \text{ m}$$

La hauteur au niveau du carter vaut :

$$y(x_c) = 1{,}0 - 0{,}545 \times 1{,}2^2 \approx 0{,}22 \text{ m}$$

**Conclusion.** Le copeau touche le carter à ≈ 0,22 m du sol, sous son bord supérieur (0,5 m) : il est arrêté.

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
print(f"portée sans obstacle : x ≈ {landing_distance:.2f} m")

height_at_guard = LAUNCH_HEIGHT - curvature * GUARD_DISTANCE**2
is_stopped = height_at_guard < GUARD_HEIGHT
verdict = "arrêté" if is_stopped else "passe au-dessus"
print(f"x = {GUARD_DISTANCE} m : y ≈ {height_at_guard:.2f} m : {verdict}")
```

![Trajectoire du copeau y = 1 − 0,545 x² : sans obstacle, impact à ≈ 1,35 m ; le carter de 0,5 m placé à 1,2 m est touché à ≈ 0,22 m de hauteur](img/par-graphe-ex1.svg)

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
3. Calculer la vitesse de la pièce après 0,5 m de glissement, au bas du plan, puis la durée de ce glissement.
4. Vérifier la vitesse à l'aide de la hauteur descendue.

**Solution**

1. Deux forces : le poids $\vec{P}$, vertical, et la réaction normale $\vec{R}_N$, perpendiculaire au plan. Projetée sur $(Ox)$, le long du plan vers le bas, et sur $(Oy)$, perpendiculaire au plan, la deuxième loi de Newton donne $m \, g \sin \alpha = m \, a$ et $R_N - m \, g \cos \alpha = 0$.

2. On obtient $a = 9{,}81 \times \sin 15° \approx 2{,}54$ m/s² et $R_N = 2 \times 9{,}81 \times \cos 15° \approx 18{,}95$ N.

3. Le mouvement est uniformément accéléré à partir du repos :

   $$v = \sqrt{2 \times 2{,}54 \times 0{,}5} \approx 1{,}59 \text{ m/s} \qquad t = \frac{v}{a} \approx 0{,}63 \text{ s}$$

4. La pièce descend de $h = 0{,}5 \times \sin 15° \approx 0{,}129$ m. Une chute libre de cette hauteur donnerait $\sqrt{2 \, g \, h} \approx 1{,}59$ m/s : la même vitesse. L'énergie mécanique l'explique : sans frottement, elle se conserve, et la vitesse ne dépend que de la hauteur descendue.

::: demonstration

**Données.** $m = 2$ kg ; $\alpha = 15°$ ; $L = 0{,}5$ m ; $g = 9{,}81$ m/s² ; départ sans vitesse ; pas de frottement.

**On cherche.** L'accélération, la réaction normale, puis la vitesse et la durée au bas du plan.

**Raisonnement.** Démonstration directe : on projette la deuxième loi de Newton sur les deux axes liés au plan. On applique ensuite les relations du mouvement uniformément accéléré.

**Étape 1, projection sur $(Ox)$**, le long du plan.

:::: calcul Accélération sur le plan sans frottement
- [3] Sur l'axe du plan, seule la composante du poids $m \, g \sin \alpha$ agit ; la réaction est perpendiculaire.
- [2] La deuxième loi de Newton projetée sur $(Ox)$ s'écrit :

  $$m \, g \sin \alpha = m \, a$$

- [4] On divise les deux membres par la masse $m$, non nulle.
- [1] L'accélération est constante, et la masse a disparu :

  $$a = g \sin \alpha$$

::::

**Étape 2, projection sur $(Oy)$**, perpendiculaire au plan :

$$R_N - m \, g \cos \alpha = 0$$

On ajoute $m \, g \cos \alpha$ aux deux membres :

$$R_N = m \, g \cos \alpha$$

**Étape 3, vitesse et durée.** La relation sans le temps, $v^2 - v_0^2 = 2 \, a \, L$, s'écrit avec $v_0 = 0$ :

$$v^2 = 2 \, a \, L$$

La vitesse est positive, on prend la racine carrée :

$$v = \sqrt{2 \, a \, L}$$

On divise $v = a \, t$ par $a$ :

$$t = \frac{v}{a}$$

**Étape 4, contrôle par la hauteur.** On remplace $a$ par $g \sin \alpha$ ; $L \sin \alpha$ est la hauteur descendue $h$ :

$$v = \sqrt{2 \, g \, L \sin \alpha} = \sqrt{2 \, g \, h}$$

**Étape 5, application numérique.** On commence par l'accélération et la réaction :

$$a = 9{,}81 \times \sin 15° \approx 2{,}54 \text{ m/s}^2 \qquad R_N = 2 \times 9{,}81 \times \cos 15° \approx 18{,}95 \text{ N}$$

On en tire la vitesse et la durée :

$$v = \sqrt{2 \times 2{,}54 \times 0{,}5} \approx 1{,}59 \text{ m/s} \qquad t = \frac{1{,}59}{2{,}54} \approx 0{,}63 \text{ s}$$

Le contrôle par la hauteur donne la même vitesse :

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

- **Poids rouge.** Vertical, $P = m \, g = 19{,}62$ N, c'est la plus grande force ; seule sa composante le long du plan, $P \sin \alpha \approx 5{,}08$ N, en pointillés, met la pièce en mouvement.
- **Réaction bleue.** Elle compense exactement l'autre composante : $R_N = P \cos \alpha \approx 18{,}95$ N.
- **Interprétation.** L'accélération n'est qu'une fraction de $g$ : $\sin 15° \approx 0{,}26$.

## Exercice 4 — Un chariot lancé sur une rampe

**Difficulté : 3/5**

**Énoncé.** Un chariot est lancé à 2 m/s vers le haut d'une rampe inclinée de 10°, puis laissé libre. On néglige les frottements ; $g = 9{,}81$ m/s².

1. Avec la deuxième loi de Newton, calculer l'accélération du chariot le long de la rampe.
2. Établir $v(t)$ et $x(t)$, l'axe $(Ox)$ étant orienté vers le haut de la rampe.
3. Quelle distance le chariot parcourt-il avant de s'arrêter ? En combien de temps ?

**Solution**

1. **Accélération.** Le long de la rampe, seule la composante du poids agit. Elle est dirigée vers le bas : $a = -g \sin 10° \approx -1{,}703$ m/s².
2. **Équations.** $v(t) = 2 - 1{,}703\,t$ et $x(t) = 2\,t - 0{,}852\,t^2$.
3. **Arrêt.** $v = 0$ pour $t = 2 / 1{,}703 \approx 1{,}17$ s ; le chariot a alors parcouru $x \approx 1{,}17$ m.

::: demonstration

**Données.** $v_0 = 2$ m/s vers le haut de la rampe ; $\alpha = 10°$ ; $g = 9{,}81$ m/s² ; pas de frottement.

**On cherche.** L'accélération, puis la durée et la distance jusqu'à l'arrêt.

**Raisonnement.** Démonstration directe : on projette la deuxième loi de Newton sur l'axe de la rampe, puis on primitive deux fois.

**Étape 1, l'accélération.** Le poids a une composante $-m\,g\sin\alpha$ le long de $(Ox)$ ; la réaction, perpendiculaire à la rampe, n'en a pas. La deuxième loi de Newton s'écrit $m\,a = -m\,g\sin\alpha$. On divise les deux membres par $m$ :

$$a = -g\sin\alpha$$

**Étape 2, la vitesse et la position.**

:::: calcul Vitesse et position du chariot
- [3] La vitesse est une primitive de l'accélération, la position une primitive de la vitesse. À $t = 0$, $v = v_0$ et $x = 0$.
- [4] L'accélération $a$ est constante : ses primitives sont $a\,t + C$, et $v(0) = v_0$ donne $C = v_0$.
- [1] On prend une primitive de la vitesse, nulle à $t = 0$ :

  $$v = v_0 + a\,t \qquad x = v_0\,t + \frac{1}{2}\,a\,t^2$$

::::

**Étape 3, l'arrêt.** La vitesse s'annule à l'instant $t_a$. On isole $t_a$ dans $v_0 + a\,t_a = 0$ :

$$t_a = -\frac{v_0}{a}$$

**Étape 4, application numérique.** On calcule l'accélération, puis l'instant de l'arrêt :

$$a = -9{,}81 \times \sin 10° \approx -1{,}703 \text{ m/s}^2 \qquad t_a = \frac{2}{1{,}703} \approx 1{,}17 \text{ s}$$

On remplace dans la position, avec $1{,}703 / 2 \approx 0{,}852$ :

$$x = 2 \times 1{,}17 - 0{,}852 \times 1{,}17^2 \approx 1{,}17 \text{ m}$$

**Conclusion.** Le chariot perd ≈ 1,70 m/s chaque seconde. Il s'arrête après ≈ 1,17 m, en ≈ 1,17 s. Les deux nombres sont égaux parce que la vitesse moyenne vaut ici 1 m/s, la moitié de 2 m/s.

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
print(f"a = {fr(acceleration, 3)} m/s²")
print(f"arrêt après {fr(stop_time)} s et {fr(distance)} m")
```

![Exercice 4 : chariot lancé à 2 m/s sur une rampe à 10° ; vitesse v = 2 − 1,703 t qui s'annule à 1,17 s ; l'aire du triangle sous la droite vaut 1,17 m, la distance parcourue avant l'arrêt](img/par-rampe.svg)

**Sur le graphe.**

- **Droite bleue.** La vitesse diminue de ≈ 1,70 m/s chaque seconde.
- **Point rouge.** Elle s'annule à 1,17 s : le chariot s'arrête, puis redescendrait.
- **Aire bleue.** Le triangle sous la droite vaut 1,17 m, la distance parcourue.
- **Interprétation.** Sans frottement, la masse n'intervient pas : un chariot chargé monterait aussi loin.

## Exercice 5 — Le jet d'une buse d'arrosage

**Difficulté : 4/5**

**Énoncé.** Une buse projette du liquide de coupe à 3 m/s, à 30° au-dessus de l'horizontale. Sa sortie est à 0,2 m au-dessus de la table de la machine. On assimile une goutte à un point et on néglige l'action de l'air ; $g = 9{,}81$ m/s².

1. Établir les équations horaires de la goutte, l'origine étant sur la table à la verticale de la buse et $(Oy)$ vers le haut.
2. Calculer la hauteur maximale de la goutte au-dessus de la table.
3. À quelle distance horizontale de la buse la goutte retombe-t-elle sur la table ?

**Solution**

1. **Équations.** $v_{0x} = 3\cos 30° \approx 2{,}60$ m/s et $v_{0y} = 3\sin 30° = 1{,}5$ m/s : $x(t) \approx 2{,}60\,t$ et $y(t) = 0{,}2 + 1{,}5\,t - 4{,}905\,t^2$.
2. **Sommet.** $v_y = 0$ à $t \approx 0{,}153$ s ; $y_{\max} \approx 0{,}315$ m.
3. **Impact.** $y = 0$ pour $t \approx 0{,}406$ s, racine positive d'une équation du second degré ; alors $x \approx 2{,}60 \times 0{,}406 \approx 1{,}06$ m.

::: demonstration

**Données.** $v_0 = 3$ m/s ; $\theta = 30°$ ; $y_0 = 0{,}2$ m ; $g = 9{,}81$ m/s².

**On cherche.** Les équations horaires, la hauteur maximale et la portée sur la table.

**Raisonnement.** Démonstration directe : on écrit les équations horaires du projectile, puis on résout $v_y = 0$ et $y = 0$.

**Étape 1, les équations horaires.** Le poids est la seule force : $a_x = 0$ et $a_y = -g$. On note $v_{0y} = v_0\sin\theta$.

:::: calcul Équations horaires et sommet
- [3] Deux primitives, avec les conditions initiales, donnent :

  $$x = (v_0\cos\theta)\,t \qquad y = y_0 + v_{0y}\,t - \frac{1}{2}\,g\,t^2$$

- [4] La vitesse verticale est la dérivée de $y$, soit $v_y = v_{0y} - g\,t$. Elle est positive, puis négative : la goutte monte, puis descend. Au sommet, $v_y = 0$ :

  $$t_s = \frac{v_{0y}}{g}$$

- [1] On remplace $t$ par $t_s$ dans $y$, et les deux termes se regroupent :

  $$y_{\max} = y_0 + \frac{v_{0y}^{\,2}}{2\,g}$$

::::

**Étape 2, application numérique.** $v_0\cos 30° \approx 2{,}598$ m/s et $v_{0y} = 3 \times 0{,}5 = 1{,}5$ m/s :

$$x(t) \approx 2{,}598\,t \qquad y(t) = 0{,}2 + 1{,}5\,t - 4{,}905\,t^2$$

Le sommet est atteint à $t_s = 1{,}5 / 9{,}81 \approx 0{,}153$ s, à la hauteur :

$$y_{\max} = 0{,}2 + \frac{1{,}5^2}{2 \times 9{,}81} \approx 0{,}315 \text{ m}$$

**Étape 3, l'impact.** On résout $-4{,}905\,t^2 + 1{,}5\,t + 0{,}2 = 0$. Le discriminant vaut $\Delta = 1{,}5^2 + 4 \times 4{,}905 \times 0{,}2 = 6{,}174$, et la racine positive est :

$$t = \frac{1{,}5 + \sqrt{6{,}174}}{2 \times 4{,}905} \approx 0{,}4062 \text{ s}$$

**Étape 4, la portée.** $x \approx 2{,}598 \times 0{,}4062 \approx 1{,}06$ m.

**Conclusion.** La goutte monte à 0,315 m environ au-dessus de la table et retombe sur la table à 1,06 m de la buse.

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
print(f"impact à t = {fr(impact_time, 4)} s, x = {fr(v_x * impact_time, 2)} m")
```

![Exercice 5 : trajectoire du jet de la buse, lancé à 3 m/s à 30° depuis 0,2 m ; sommet à 0,315 m de haut à x ≈ 0,40 m ; retombée sur la table à 1,06 m de la buse après 0,4062 s](img/par-buse.svg)

**Sur le graphe.**

- **Courbe bleue.** La trajectoire de la goutte, une parabole.
- **Point orange.** Le sommet, à 0,315 m, là où la vitesse est horizontale.
- **Point rouge.** L'impact sur la table, à 1,06 m de la buse.
- **Interprétation.** Le sommet n'est pas au milieu de la portée : la goutte part de 0,2 m et descend plus bas qu'elle n'est montée.

## Exercice 6 — Du plan de chargement au bac

**Difficulté : 4/5**

Une pièce de 2 kg est déposée sans vitesse en haut d'un plan de chargement incliné à 15°, long de 0,5 m. Le coefficient de frottement entre la pièce et le plan vaut $f = 0{,}15$ ; on prend la même valeur au repos et pendant le glissement.

Au bas du plan, la pièce quitte le bord à 0,40 m au-dessus du fond d'un bac. Les parois du bac, hautes de 0,10 m, sont à 0,20 m et 0,50 m du bord, mesurés horizontalement. On assimile la pièce à un point et on néglige l'action de l'air ; $g = 9{,}81$ m/s².

![Plan de chargement incliné à 15°, long de 0,5 m, f = 0,15 ; la pièce part du repos en haut, quitte le bord à 0,40 m au-dessus du fond du bac, dont les parois, hautes de 0,10 m, sont à 0,20 m et 0,50 m du bord](img/par-montage.svg)

1. Vérifier que la pièce, déposée au repos, se met bien à glisser.
2. Calculer son accélération sur le plan, puis sa vitesse au bord.
3. Au bord, la vitesse de la pièce est dirigée le long du plan, à 15° sous l'horizontale. Établir les équations horaires de la chute, l'origine étant au niveau du fond du bac, à la verticale du bord, avec $(Ox)$ horizontal et $(Oy)$ vers le haut.
4. La pièce tombe-t-elle dans le bac ? Vérifier qu'elle passe au-dessus de la première paroi.

**Solution**

1. La pièce glisse si la composante du poids le long du plan dépasse le frottement maximal, c'est-à-dire si $\tan \alpha > f$. Ici, $\tan 15° \approx 0{,}27 > 0{,}15$ : elle glisse.

2. Pendant le glissement, $R_T = f \, R_N$ et la deuxième loi de Newton donne $a = g \sin \alpha - f \, g \cos \alpha \approx 1{,}12$ m/s². Après 0,5 m, $v = \sqrt{2 \times 1{,}12 \times 0{,}5} \approx 1{,}06$ m/s.

3. Après le bord, seul le poids agit. On remet le temps à zéro au bord. Avec $v_{0x} = 1{,}06 \cos 15° \approx 1{,}02$ m/s et $v_{0y} = -1{,}06 \sin 15° \approx -0{,}27$ m/s :

   $$x(t) \approx 1{,}02 \, t \qquad y(t) \approx 0{,}40 - 0{,}27 \, t - 4{,}905 \, t^2$$

4. La pièce touche le fond quand $y = 0$, soit à $t \approx 0{,}26$ s, en $x \approx 0{,}26$ m, entre 0,20 m et 0,50 m. Au niveau de la première paroi, $t = 0{,}20 / 1{,}02 \approx 0{,}196$ s et $y \approx 0{,}16$ m : elle passe au-dessus de cette paroi, haute de 0,10 m. Elle tombe donc dans le bac.

::: demonstration

**Données.** $\alpha = 15°$ ; $f = 0{,}15$ ; $L = 0{,}5$ m ; départ sans vitesse ; chute de $h = 0{,}40$ m ; parois du bac à 0,20 m et 0,50 m, hautes de 0,10 m ; $g = 9{,}81$ m/s².

**On cherche.** La vitesse au bord du plan, puis le point de chute de la pièce.

**Raisonnement.** Démonstration directe : on vérifie que la pièce glisse, puis on applique la deuxième loi de Newton sur le plan. On écrit ensuite les équations horaires de la chute et on résout $y = 0$.

**Étape 1, condition de glissement** (modèle de Coulomb) :

La pièce glisse si la composante du poids le long du plan dépasse le frottement maximal $f \, R_N$, avec $R_N = m \, g \cos \alpha$ :

$$m \, g \sin \alpha > f \, m \, g \cos \alpha$$

On divise les deux membres par $m \, g \cos \alpha$, strictement positif :

$$\frac{\sin \alpha}{\cos \alpha} > f \quad \text{soit} \quad \tan \alpha > f$$

**Étape 2, accélération sur le plan.** Projection sur $(Ox)$ avec $R_T = f \, R_N = f \, m \, g \cos \alpha$ :

$$m \, a = m \, g \sin \alpha - f \, m \, g \cos \alpha$$

On factorise le membre de droite par $m \, g$ :

$$m \, a = m \, g \, (\sin \alpha - f \cos \alpha)$$

On divise les deux membres par $m$ :

$$a = g \, (\sin \alpha - f \cos \alpha)$$

**Étape 3, vitesse au bord.** On note $v_b$ cette vitesse. Le mouvement sur le plan est uniformément accéléré à partir du repos. La relation sans le temps donne $v_b^2 = 2 \, a \, L$, puis on prend la racine carrée :

$$v_b = \sqrt{2 \, a \, L}$$

**Étape 4, vitesse initiale de chute.** On change de repère : $(Ox)$ est maintenant horizontal, $(Oy)$ vertical vers le haut. La vitesse, dirigée selon le plan, a pour coordonnées :

$$v_{0x} = v_b \cos \alpha \qquad v_{0y} = -v_b \sin \alpha$$

**Étape 5, instant de l'impact.**

:::: calcul Instant où la pièce touche le bac
- [3] La pièce touche le bac quand sa hauteur s'annule. On cherche la racine positive de :

  $$y(t) = h + v_{0y} \, t - \frac{1}{2} \, g \, t^2 = 0$$

- [4] On multiplie les deux membres par $-1$ et on ordonne en puissances de $t$ :

  $$\frac{1}{2} \, g \, t^2 - v_{0y} \, t - h = 0$$

- [4] C'est une équation du second degré $A \, t^2 + B \, t + C = 0$ avec $A = g / 2$, $B = -v_{0y}$ et $C = -h$. Son discriminant vaut :

  $$\Delta = B^2 - 4 \, A \, C = v_{0y}^2 + 2 \, g \, h > 0$$

- [4] $A > 0$ et $C < 0$ : le produit des racines, $C / A$, est négatif, elles sont de signes contraires. On garde la racine positive.
- [1] L'instant de l'impact s'écrit :

  $$t = \frac{-B + \sqrt{\Delta}}{2 \, A} = \frac{v_{0y} + \sqrt{v_{0y}^2 + 2 \, g \, h}}{g}$$

::::

La pièce touche le fond à la distance $x = v_{0x} \, t$ du bord.

**Étape 6, application numérique sur le plan.** $\tan 15° \approx 0{,}268$ dépasse 0,15 : la pièce glisse. Son accélération vaut :

$$a = 9{,}81 \times (0{,}2588 - 0{,}15 \times 0{,}9659) \approx 1{,}118 \text{ m/s}^2$$

Sa vitesse au bord vaut :

$$v_b = \sqrt{2 \times 1{,}118 \times 0{,}5} \approx 1{,}057 \text{ m/s}$$

Les coordonnées de cette vitesse sont :

$$v_{0x} \approx 1{,}021 \text{ m/s} \qquad v_{0y} \approx -0{,}274 \text{ m/s}$$

**Étape 7, application numérique pour la chute.** L'instant de l'impact vaut :

$$t = \frac{-0{,}274 + \sqrt{0{,}274^2 + 2 \times 9{,}81 \times 0{,}40}}{9{,}81} \approx 0{,}259 \text{ s}$$

À cet instant, la pièce est à la distance :

$$x = 1{,}021 \times 0{,}259 \approx 0{,}26 \text{ m}$$

**Conclusion.** La pièce touche le fond à ≈ 0,26 m du bord, entre les deux parois : elle tombe dans le bac.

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
WALL_HEIGHT = 0.10         # m

slope_tangent = tan(SLOPE_ANGLE)
is_sliding = slope_tangent > FRICTION
sliding_text = "la pièce glisse" if is_sliding else "la pièce reste immobile"
print(f"tan α ≈ {slope_tangent:.3f} ; f = {FRICTION} : {sliding_text}")

if is_sliding:
    acceleration = GRAVITY * (sin(SLOPE_ANGLE) - FRICTION * cos(SLOPE_ANGLE))
    edge_speed = sqrt(2 * acceleration * SLIDE_LENGTH)
    print(f"a ≈ {acceleration:.3f} m/s² ; v_b ≈ {edge_speed:.3f} m/s")

    speed_x = edge_speed * cos(SLOPE_ANGLE)
    speed_y = -edge_speed * sin(SLOPE_ANGLE)
    print(f"v_0x ≈ {speed_x:.3f} m/s ; v_0y ≈ {speed_y:.3f} m/s")

    discriminant = speed_y**2 + 2 * GRAVITY * DROP_HEIGHT
    impact_time = (speed_y + sqrt(discriminant)) / GRAVITY
    impact_distance = speed_x * impact_time
    in_bin = BIN_NEAR_WALL < impact_distance < BIN_FAR_WALL
    verdict = "dans le bac" if in_bin else "hors du bac"
    print(f"t ≈ {impact_time:.3f} s ; x ≈ {impact_distance:.2f} m : {verdict}")

    wall_time = BIN_NEAR_WALL / speed_x
    fall = speed_y * wall_time - GRAVITY * wall_time**2 / 2
    height_at_wall = DROP_HEIGHT + fall
    clears = height_at_wall > WALL_HEIGHT
    wall_text = "passe au-dessus" if clears else "touche la paroi"
    print(f"première paroi : y ≈ {height_at_wall:.2f} m : {wall_text}")
```

![Après le bord : la pièce part à ≈ 1,06 m/s, à 15° sous l'horizontale, à 0,40 m du fond ; elle touche le fond à ≈ 0,26 s, à ≈ 0,26 m du bord, entre les parois du bac, hautes de 0,1 m, situées à 0,20 m et 0,50 m](img/par-graphe-ex3.svg)

**Sur le graphe.**

- **Flèche bleue.** C'est la vitesse au bord, ≈ 1,06 m/s, dirigée selon le plan.
- **Trajectoire orange.** En $x = 0{,}20$ m, elle est encore à $y \approx 0{,}16$ m, au-dessus de la paroi, haute de 0,10 m. Elle touche le fond en $x \approx 0{,}26$ m.
- **Sans frottement.** La pièce arriverait au bord à ≈ 1,59 m/s et tomberait à ≈ 0,38 m.
- **Interprétation.** Dans les deux cas, la pièce tombe dans le bac.

## Exercice 7 — Régler un éjecteur de pièces (exercice pivot : viser un bac)

**Difficulté : 5/5**

**Énoncé.** En sortie de presse, un éjecteur pousse chaque pièce horizontalement hors d'un plateau, situé à 0,6 m au-dessus du fond d'un bac.

- **Le bac.** Ses parois sont à 0,25 m et à 0,45 m du bord du plateau, mesurées horizontalement. Elles sont hautes de 0,10 m.
- **La pièce.** Elle mesure 4 cm : son centre doit tomber à 2 cm au moins de chaque paroi. On suppose qu'elle ne bascule pas.
- **L'éjecteur.** La vitesse de la pièce varie de ±10 % autour de la vitesse réglée.

On néglige l'action de l'air et le frottement au départ ; $g = 9{,}81$ m/s². On note $x$ la distance du centre de la pièce au bord, et $y$ la hauteur du dessous de la pièce au-dessus du fond du bac.

![Exercice 7 : éjecteur qui pousse la pièce horizontalement depuis un plateau à 0,6 m au-dessus du fond d'un bac ; parois du bac à 0,25 m et 0,45 m du bord, hautes de 0,10 m ; pièce de 4 cm ; vitesse d'éjection ±10 %](img/par-ejecteur.svg)

**Rappel.** [La fonction racine carrée](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) est croissante : si $t^2 = c$ avec $t > 0$ et $c > 0$, alors $t = \sqrt{c}$.

**Rappel.** [Une cote tolérancée](../../mathematiques/fil-7-dimensionnel/tolerances-cotes-limites.md) se lit comme une valeur nominale et deux limites. De même, une vitesse de 1 m/s à ±10 % va de 0,9 à 1,1 m/s.

1. Montrer que le point de chute est à la distance $x = v_0 \sqrt{2h / g}$ du bord. Calculer $\sqrt{2h / g}$.
2. Entre quelles distances le centre de la pièce doit-il tomber ? En déduire l'intervalle des vitesses d'éjection acceptables, sans tenir compte de la hauteur des parois.
3. Avec ±10 %, quelles vitesses réglées font tomber toutes les pièces dans cette zone ?
4. Choisir la vitesse réglée. Vérifier que la pièce la plus lente passe au-dessus de la première paroi.

**Solution**

1. **Portée.** $y(t) = 0{,}6 - 4{,}905\,t^2$ s'annule en $t = \sqrt{2h / g} \approx 0{,}3497$ s ; donc $x \approx 0{,}3497\,v_0$.
2. **Intervalle.** Le centre doit tomber entre 0,27 et 0,43 m. Or $0{,}27 / 0{,}3497 \approx 0{,}772$ et $0{,}43 / 0{,}3497 \approx 1{,}23$. On arrondit vers l'intérieur : $v_0$ de 0,78 à 1,22 m/s.
3. **Tolérance.** La pièce la plus lente, à $0{,}9\,v$, doit atteindre 0,27 m ; la plus rapide, à $1{,}1\,v$, ne doit pas dépasser 0,43 m. La vitesse réglée $v$ va donc de 0,86 à 1,11 m/s.
4. **Choix.** À 1 m/s, les pièces tombent entre $0{,}9 \times 0{,}3497 \approx 0{,}31$ m et $1{,}1 \times 0{,}3497 \approx 0{,}38$ m, au milieu du bac.

   À 0,9 m/s, l'arrière de la pièce franchit la paroi quand son centre est à 0,27 m, soit à $t = 0{,}27 / 0{,}9 = 0{,}30$ s. Le dessous de la pièce est alors à $y = 0{,}6 - 4{,}905 \times 0{,}30^2 \approx 0{,}16$ m, au-dessus de 0,10 m.

**Décision : régler l'éjecteur à 1 m/s. Même à ±10 %, les pièces passent la première paroi et tombent entre 0,31 et 0,38 m du bord, près du milieu du bac à 0,35 m.**

::: demonstration

**Données.** $h = 0{,}6$ m ; le centre doit tomber entre $x_1 = 0{,}25 + 0{,}02 = 0{,}27$ m et $x_2 = 0{,}45 - 0{,}02 = 0{,}43$ m ; parois hautes de 0,10 m ; vitesse à ±10 % ; $g = 9{,}81$ m/s².

**On cherche.** La portée en fonction de $v_0$, puis la plage des vitesses réglées $v$ qui conviennent.

**Raisonnement.** Démonstration directe : on écrit les équations horaires du lancer horizontal. On traduit ensuite les limites du bac et la tolérance en inéquations sur la vitesse.

**Étape 1, la portée.** On part des équations horaires.

:::: calcul Durée de chute et portée
- [3] Deux primitives de $a_x = 0$ et $a_y = -g$, avec un départ horizontal à la hauteur $h$, donnent :

  $$x = v_0\,t \qquad y = h - \frac{1}{2}\,g\,t^2$$

- [4] La pièce touche le fond quand $y = 0$, soit $g\,t_c^2 / 2 = h$. On multiplie par $2 / g$ et on prend la racine carrée, car $t_c > 0$ :

  $$t_c = \sqrt{\frac{2\,h}{g}}$$

- [1] La portée est la valeur de $x$ à cet instant :

  $$x = v_0\,t_c$$

::::

**Étape 2, les vitesses acceptables.** On veut $x_1 \leq v_0\,t_c \leq x_2$. On divise par $t_c$, positif :

$$\frac{x_1}{t_c} \leq v_0 \leq \frac{x_2}{t_c}$$

**Étape 3, la tolérance.** La vitesse réelle va de $0{,}9\,v$ à $1{,}1\,v$. Ces deux extrêmes doivent rester dans l'intervalle :

$$\frac{x_1}{0{,}9\,t_c} \leq v \leq \frac{x_2}{1{,}1\,t_c}$$

**Étape 4, application numérique.** La durée de chute vaut :

$$t_c = \sqrt{\frac{2 \times 0{,}6}{9{,}81}} \approx 0{,}3497 \text{ s}$$

Les deux limites de la vitesse réglée valent :

$$\frac{0{,}27}{0{,}9 \times 0{,}3497} \approx 0{,}858 \text{ m/s} \qquad \frac{0{,}43}{1{,}1 \times 0{,}3497} \approx 1{,}118 \text{ m/s}$$

On arrondit la limite basse vers le haut et la limite haute vers le bas, pour rester dans l'intervalle.

**Conclusion.** Toute vitesse réglée entre 0,86 et 1,11 m/s fait tomber les pièces dans la zone voulue. À 1 m/s, elles tombent entre 0,31 et 0,38 m.

:::

```python run
from math import ceil, floor, sqrt

HEIGHT_M = 0.6
GRAVITY = 9.81           # m/s²
WALLS_M = (0.25, 0.45)
HALF_PART_M = 0.02
SPREAD = 0.10            # ±10 %
SETTING = 1.0            # m/s


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def inward(low, high):
    low, high = ceil(100 * low) / 100, floor(100 * high) / 100
    return f"{fr(low)} à {fr(high)} m/s"


fall_time = sqrt(2 * HEIGHT_M / GRAVITY)
near, far = WALLS_M[0] + HALF_PART_M, WALLS_M[1] - HALF_PART_M
v_low, v_high = near / fall_time, far / fall_time
print(f"durée de chute : {fr(fall_time, 4)} s")
print(f"vitesses acceptables : {inward(v_low, v_high)}")
limits = inward(v_low / (1 - SPREAD), v_high / (1 + SPREAD))
print(f"vitesses réglées possibles : {limits}")

slowest, fastest = (1 - SPREAD) * SETTING, (1 + SPREAD) * SETTING
shortest, longest = slowest * fall_time, fastest * fall_time
print(f"réglage {fr(SETTING, 1)} m/s : "
      f"chute entre {fr(shortest)} et {fr(longest)} m")
wall_height = HEIGHT_M - GRAVITY * (near / slowest) ** 2 / 2
print(f"au-dessus de la première paroi : y = {fr(wall_height)} m")
```

![Exercice 7 : trajectoires de la pièce éjectée depuis 0,6 m, pour 0,9, 1,0 et 1,1 m/s ; points de chute à 0,31, 0,35 et 0,38 m ; zone admissible du centre de la pièce entre 0,27 et 0,43 m ; parois du bac à 0,25 et 0,45 m, hautes de 0,1 m](img/par-ejecteur-graphe.svg)

**Sur le graphe.**

- **Trois courbes.** Les trajectoires pour 0,9, 1,0 et 1,1 m/s, les extrêmes de la tolérance autour du réglage.
- **Traits gris.** Les parois du bac, à 0,25 et 0,45 m, hautes de 0,10 m. Les trois courbes passent au-dessus de la première.
- **Bande verte.** La zone où doit tomber le centre de la pièce, entre 0,27 et 0,43 m.
- **Interprétation.** Les trois points de chute restent groupés au milieu de la bande : la marge absorbe la dispersion de l'éjecteur.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit. On néglige l'action de l'air.

1. Une bille quitte une table avec une vitesse horizontale de 2 m/s. Que vaut la coordonnée horizontale de sa vitesse après 0,3 s de chute ?
2. Une pièce est lancée horizontalement à 3 m/s, de 0,8 m de haut. Calculez la durée de chute, puis la portée. Pour ce calcul, prenez 10 m/s² pour $g$.
3. Deux pièces quittent le même plateau à l'horizontale, l'une à 1 m/s, l'autre à 2 m/s. Hugo affirme : « La plus rapide touche le sol en dernier. » Vrai ou faux ? Justifiez par une phrase.
4. Une pièce glisse sans frottement sur un plan incliné à 20°. Calculez son accélération, avec 9,81 m/s² pour $g$.
5. Cette question vient du cours de Première. Un chariot part du repos avec une accélération constante de 2 m/s². Quelle est sa vitesse après 3 s ?

**Solution**

1. **2 m/s.** Aucune force n'agit à l'horizontale : cette coordonnée ne change pas. À revoir : [Mouvement dans un champ de pesanteur uniforme](#mouvement-dans-un-champ-de-pesanteur-uniforme).
2. **0,4 s et 1,2 m.** Deux fois 0,8, divisé par 10, donne 0,16, dont la racine carrée est 0,4 ; puis 3 fois 0,4 donne 1,2. À revoir : [Trajectoire, durée et portée d'un lancer horizontal](#trajectoire-duree-et-portee-d-un-lancer-horizontal).
3. **Faux : elles touchent le sol ensemble.** La durée de chute ne dépend que de la hauteur et de $g$. À revoir : [Trajectoire, durée et portée d'un lancer horizontal](#trajectoire-duree-et-portee-d-un-lancer-horizontal).
4. **Environ 3,36 m/s².** On multiplie 9,81 par le sinus de 20°, environ 0,342. À revoir : [Glissement sur un plan incliné](#glissement-sur-un-plan-incline).
5. **6 m/s.** La vitesse gagne 2 m/s chaque seconde, pendant 3 s. À revoir : [mouvement uniformément accéléré](mrua-chute-libre.md).

## L'essentiel

- Le vecteur vitesse est la dérivée du vecteur position ; le vecteur accélération est la dérivée du vecteur vitesse.
  - $\boldsymbol{\vec{v} = \dfrac{\mathrm{d}\overrightarrow{OM}}{\mathrm{d}t}}$
  - $\boldsymbol{\vec{a} = \dfrac{\mathrm{d}\vec{v}}{\mathrm{d}t}}$
- Dans un référentiel galiléen, la deuxième loi de Newton relie les forces à l'accélération.
  - $\boldsymbol{\sum \vec{F}_{\text{ext}} = m \, \vec{a}}$
- Dans le champ de pesanteur, avec $(Oy)$ vers le haut, le mouvement horizontal est uniforme et le mouvement vertical est une chute libre.
  - $\boldsymbol{x(t) = (v_0 \cos \theta) \, t}$
  - $\boldsymbol{y(t) = -\tfrac{1}{2} \, g \, t^2 + (v_0 \sin \theta) \, t + y_0}$
- Pour un lancer horizontal, la durée de chute ne dépend que de la hauteur et de $g$.
  - $\boldsymbol{t_c = \sqrt{\dfrac{2 \, h}{g}}}$
- Sur un plan incliné, on projette les forces dans un repère lié au plan ; le frottement réduit l'accélération.
  - $\boldsymbol{a = g \sin \alpha - f \, g \cos \alpha}$
- Avant de calculer un glissement, on vérifie que le solide glisse : la tangente de l'angle doit dépasser le coefficient de frottement.
- Image mentale : deux billes partent ensemble du bord d'une table, l'une lancée à l'horizontale, l'autre lâchée. On n'entend qu'un seul choc au sol.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Obtenir l'accélération | bilan des forces, puis $\sum \vec{F}_{\text{ext}} = m \, \vec{a}$ | Ce que la notion représente |
| Écrire les équations horaires | deux primitives et les conditions initiales | Les formules |
| Calculer une durée de chute et une portée | lancer horizontal de hauteur $h$ : $t_c = \sqrt{2h/g}$, puis $x = v_0 \, t_c$ | Exercice 1 |
| Trouver la forme de la trajectoire | éliminer $t$ entre $x(t)$ et $y(t)$ | Exercice 2 |
| Savoir si un obstacle arrête l'objet | calculer $y$ à la distance de l'obstacle, comparer à sa hauteur | Exercice 2 |
| Trouver un point d'impact | résoudre $y(t) = 0$, garder $t > 0$, puis calculer $x(t)$ | Exemple travaillé |
| Trouver la vitesse d'arrivée | $v = \sqrt{v_x^2 + v_y^2}$, à l'instant de l'impact | Exemple travaillé |
| Accélération d'un solide qui descend un plan incliné | $a = g \sin \alpha - f \, g \cos \alpha$ | Les formules |
| Trouver où s'arrête un chariot lancé vers le haut d'une pente | axe vers le haut, sans frottement : $a = -g \sin \alpha$, puis $v(t) = 0$ | Exercice 4 |
| Trouver le sommet et le point de chute d'un jet | $v_y = 0$ au sommet, $y(t) = 0$ à l'impact | Exercice 5 |
| Savoir si une pièce posée glisse | $\tan \alpha > f$ | Exercice 6 |
| Régler une vitesse pour viser une zone | encadrer $x = v_0 \sqrt{2h/g}$ entre deux limites, arrondir vers l'intérieur | Exercice 7 |

# Ressources et liens

## Sources du cours

- [T. Pardoen, *LEPL1201, cours 1 : Cinématique*, université catholique de Louvain, 2024-2025](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours1-cinematique.pdf) : preuve « Des forces aux équations horaires ».
- [R. Gruetter, *Phys I SV 2013, leçon 2 : Cinématique vectorielle*, École polytechnique fédérale de Lausanne](https://documents.epfl.ch/users/g/gr/gruetter/www/course/Le%C3%A7on_02.pdf) : preuve « Du temps à la trajectoire ».
- [T. Pardoen, *LEPL1201, cours 5 : Forces de frottement*, université catholique de Louvain](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours5-frottement.pdf) : preuve « L'accélération sur la pente », avec frottement.
- [R. Gruetter, *Phys I SV 2013, leçon 4 : Dynamique du mouvement rectiligne*, École polytechnique fédérale de Lausanne](https://documents.epfl.ch/users/g/gr/gruetter/www/course/Le%C3%A7on_04.pdf) : la même preuve, sans frottement.
- [Ministère de l'Éducation nationale, *Programme de physique-chimie de terminale générale*, annexe](https://cache.media.education.gouv.fr/file/SPE8_MENJ_25_7_2019/92/9/spe249_annexe_1158929.pdf) : ce que la classe doit savoir faire sur la deuxième loi de Newton et le champ uniforme.

## Vidéos et liens

- [Vidéo — Paul Olivier : mouvement dans un champ de pesanteur uniforme, cours complet, Terminale](https://www.youtube.com/watch?v=TQ-h9CzOECo)
- [Vidéo — Florence Raffin : établir les équations horaires dans le champ de pesanteur, exercice, Terminale](https://www.youtube.com/watch?v=2wpILa_rnsE)
- [Vidéo — Aurore Biondollilo-Tournier : le skieur, deuxième loi de Newton et projections de forces, Terminale](https://www.youtube.com/watch?v=DOqD5-Q-7vM)
- [Vidéos : mouvement dans un champ de pesanteur uniforme en Terminale (YouTube)](https://www.youtube.com/results?search_query=mouvement+champ+de+pesanteur+uniforme+terminale+%C3%A9quations+horaires)
- [Vidéos : deuxième loi de Newton et plan incliné (YouTube)](https://www.youtube.com/results?search_query=deuxi%C3%A8me+loi+de+Newton+plan+inclin%C3%A9+terminale)
- [Vidéos : tracer une trajectoire parabolique avec Python (YouTube)](https://www.youtube.com/results?search_query=python+trajectoire+parabolique+terminale+physique)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
