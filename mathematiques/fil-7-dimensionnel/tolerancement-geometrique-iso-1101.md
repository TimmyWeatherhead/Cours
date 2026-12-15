---
id: Timmy-MAT-DIM-TGEO-001
titre: Tolérancement géométrique : les zones de tolérance ISO 1101
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, ISO 1101, tolérance géométrique, zone de tolérance, références, perpendicularité, coaxialité, position]
ordre: 6
resume: Une cote ne dit pas tout. Une pièce aux cotes justes peut être inutilisable si un alésage penche ou si deux alésages ne sont pas alignés. La norme ISO 1101 ajoute des zones de tolérance, définies par rapport à des références, dans lesquelles un axe ou une surface réelle doit rester.
---

> **Fil rouge 7 (du plan à la pièce)** · **Vient de** : [tolérances et cotes limites](tolerances-cotes-limites.md) (Seconde) · [chaînes de cotes](chaine-de-cotes-extremes-rss.md) (Tle) · [produit scalaire](../fil-2-geometrie-vecteurs/produit-scalaire.md) (fil 2) · [trigonométrie dans le triangle](../fil-3-trigonometrie/trigonometrie-triangle.md) (fil 3) · **Sert à** : [état de surface](etat-surface-rugosite.md), [contrôle géométrique sur MMT](controle-geometrique-mmt.md) (BUT)

> **Programme officiel** · Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · géométrie dans l'espace : droites et plans, orthogonalité d'une droite et d'un plan, repère orthonormé, distance entre deux points, produit scalaire ; la tangente d'un angle aigu est au programme du cycle 4 · la norme ISO 1101 est un repère technique de l'atelier, hors programme

# Ce que la notion représente

## Des cotes justes, une pièce inutilisable

<!-- zone-niveau alignement-alesages : Seconde → Terminale -->
::: niveau Seconde
Un carter de réducteur est la boîte qui porte un arbre en rotation. Il est percé de deux trous cylindriques, les **alésages**, de diamètre Ø 50 H7, dans lesquels tourne l'arbre. Chaque alésage a un **axe** : la droite qui passe par les centres de ses sections rondes.

Sur le dessin en coupe du carter, une vue plane, les deux axes doivent être **une seule et même droite** :

- un vecteur directeur $\vec{u}$ du premier axe et un vecteur directeur $\vec{w}$ du second sont colinéaires (leur déterminant est nul) ;
- les deux axes ont un point commun.

Les deux alésages peuvent avoir le bon diamètre et pourtant des axes qui ne sont pas alignés. L'arbre, forcé de passer dans les deux, fléchit, et les roulements s'usent en quelques heures.
:::

::: niveau Première
Un carter de réducteur porte deux alésages Ø 50 H7, des trous cylindriques dans lesquels tourne un arbre. Chaque alésage a un **axe**, la droite qui passe par les centres de ses sections.

Sur le dessin en coupe, une vue plane, les deux axes doivent être confondus : leurs vecteurs directeurs $\vec{u}$ et $\vec{w}$ sont colinéaires, $\det(\vec{u}, \vec{w}) = 0$, et un point du premier axe vérifie l'équation cartésienne du second.

Les deux alésages peuvent avoir le bon diamètre et pourtant ne pas être alignés. L'arbre, forcé de passer dans les deux, fléchit, et les roulements s'usent en quelques heures.
:::

::: niveau Terminale
Un carter de réducteur porte deux alésages Ø 50 H7 dans lesquels tourne un arbre. Les deux alésages peuvent avoir le bon diamètre et pourtant ne pas être alignés. L'arbre, forcé de passer dans les deux, fléchit, et les roulements s'usent en quelques heures.
:::

<!-- zone-niveau cote-taille : Seconde → Terminale -->
::: niveau Seconde
La [cote](tolerances-cotes-limites.md) Ø 50 H7 contrôle la **taille**. D'après la norme ISO 286, vue dans le cours sur les tolérances, le diamètre $d$ de l'alésage, en mm, doit appartenir à l'intervalle $[50 ; 50{,}025]$. Cet intervalle a pour centre 50,0125 et pour rayon 0,0125 : la condition s'écrit aussi $|d - 50{,}0125| \leq 0{,}0125$.

Cette condition porte sur **un seul nombre**, le diamètre. Elle ne dit rien de l'**orientation** de l'axe (penche-t-il ?), de sa **position** (est-il au bon endroit ?) ni de la **forme** du trou (est-il bien rond ?).
:::

::: niveau Première
La [cote](tolerances-cotes-limites.md) Ø 50 H7 contrôle la **taille** : le diamètre $d$ de l'alésage, en mm, appartient à l'intervalle $[50 ; 50{,}025]$, soit $|d - 50{,}0125| \leq 0{,}0125$. Cette condition sur un seul nombre ne dit rien de l'**orientation** de l'axe (la direction de son vecteur directeur), de sa **position** ou de la **forme** du trou.
:::

::: niveau Terminale
La [cote](tolerances-cotes-limites.md) contrôle la **taille** ; elle ne dit rien de l'**orientation**, de la **position** ou de la **forme**.
:::

::: facile
Un carter a 2 trous pour un arbre.
Les 2 trous ont le bon diamètre.
Pourtant, ils peuvent être mal alignés.
Alors l'arbre tourne mal.
Les diamètres seuls suffisent donc rarement.
:::

## Une zone, pas un chiffre

<!-- zone-niveau zone-tolerance : Seconde → Terminale -->
::: niveau Seconde
La norme ISO 1101 ajoute au plan des **tolérances géométriques**. Chacune définit une **zone de tolérance** : un volume réel dans lequel l'élément réel (un axe, une surface) doit rester tout entier. Deux formes reviennent souvent :

- **un cylindre**, par exemple de diamètre 0,05 mm, donc de rayon 0,025 mm. Vu de dessus, c'est un **disque** : l'ensemble des points dont la distance au centre est inférieure ou égale au rayon ;
- **une tranche** entre deux plans parallèles distants de 0,05 mm, comme une feuille de 0,05 mm d'épaisseur.

Exemple, le perçage de l'exercice 2, dans un repère orthonormé gradué en mm :

- **Zone.** Diamètre 0,1 mm, donc rayon 0,05 mm, centrée sur le point théorique $P(30 ; 20)$.
- **Mesure.** Le trou est en $M(30{,}03 ; 19{,}98)$ ; la distance entre deux points donne $PM = \sqrt{(x_M - x_P)^2 + (y_M - y_P)^2} = \sqrt{0{,}03^2 + (-0{,}02)^2} = \sqrt{0{,}0013} \approx 0{,}036$ mm.
- **Verdict.** Comme $0{,}036 \leq 0{,}05$, le trou est dans la zone.

Un intervalle borne un nombre sur une droite ; le disque borne un point dans le plan.
:::

::: niveau Première
La norme ISO 1101 ajoute au plan des **tolérances géométriques**. Chacune définit une **zone de tolérance** : un volume réel, comme un cylindre de diamètre 0,05 mm (de rayon 0,025 mm) ou la tranche d'espace entre deux plans parallèles distants de 0,05 mm. L'élément réel (un axe, une surface) doit rester tout entier dans cette zone.

Vu de dessus, le cylindre est un disque de centre $P$ : un point $M$ y est quand la norme du vecteur $\overrightarrow{PM}$ est au plus égale au rayon. Pour le perçage de l'exercice 2, en mm, dans une base orthonormée :

- **Points.** $P(30 ; 20)$ et $M(30{,}03 ; 19{,}98)$, donc $\overrightarrow{PM}(0{,}03 ; -0{,}02)$.
- **Norme.** Pour un vecteur de coordonnées $(X ; Y)$ dans une base orthonormée, la norme vaut $\sqrt{X^2 + Y^2}$, donc $PM = \sqrt{0{,}03^2 + (-0{,}02)^2} = \sqrt{0{,}0013} \approx 0{,}036$ mm, sous le rayon 0,05 mm de la zone de Ø 0,1.

La distance d'un point à un plan, utile pour la tranche, sera vue en Terminale, en géométrie dans l'espace.
:::

::: niveau Terminale
La norme ISO 1101 ajoute au plan des **tolérances géométriques**. Chacune définit une **zone de tolérance** : un volume réel, comme un cylindre de diamètre 0,05 mm ou l'espace entre deux plans distants de 0,05 mm. L'élément réel (un axe, une surface) doit rester tout entier dans cette zone.
:::

<!-- zone-niveau references : Seconde → Terminale -->
::: niveau Seconde
La zone est placée par rapport à des **références**, les surfaces qui tiennent la pièce au montage, désignées par des lettres A, B, C. Elles jouent le rôle des axes d'un repère : la position théorique d'un perçage, $(30 ; 20)$ en mm, se mesure depuis les faces A et B, comme les coordonnées d'un point se lisent sur les axes.

Le cadre ⊥ │ Ø 0,05 │ A demande que l'axe de l'alésage soit **perpendiculaire** à la face d'appui A : sur la vue en coupe, l'axe et le trait de la face A forment un angle droit.

La zone de diamètre $t = 0{,}05$ mm laisse l'axe pencher très peu. Sur un alésage de longueur $L = 40$ mm, la tangente dans le triangle rectangle donne l'angle $\theta$ permis (calcul détaillé plus bas) :

$$\tan \theta = \frac{t}{L} = \frac{0{,}05}{40} = 0{,}00125$$

La calculatrice, en mode degrés, donne $\theta \approx 0{,}07°$.
:::

::: niveau Première
La zone est placée par rapport à des **références**, les surfaces qui tiennent la pièce au montage, désignées par des lettres A, B, C.

Le cadre ⊥ │ Ø 0,05 │ A demande que l'axe de l'alésage soit perpendiculaire à la face d'appui A.

Sur la vue en coupe, la face A est une droite : un vecteur directeur $\vec{u}$ de l'axe et un vecteur directeur $\vec{v}$ de cette droite sont orthogonaux, $\vec{u} \cdot \vec{v} = 0$ ; autrement dit, $\vec{u}$ est un vecteur normal à la droite A. L'orthogonalité d'une droite et d'un plan, dans l'espace, sera vue en Terminale.
:::

::: niveau Terminale
La zone est placée par rapport à des **références**, les surfaces qui tiennent la pièce au montage.
:::

```mermaid
flowchart TB
    C["Cote :<br/>Ø 50 H7<br/>(taille)"] --> P["Pièce<br/>fonctionnelle"]
    G["Cadre ISO 1101 :<br/>⊥ Ø 0,05 | A<br/>(orientation)"] --> Z["Zone de tolérance :<br/>un cylindre<br/>de Ø 0,05"]
    R["Référence A :<br/>la face d'appui"] --> Z
    Z --> P
```

::: facile
Une norme ajoute des **tolérances géométriques**.
Chaque tolérance définit une **zone**.
Par exemple, un cylindre très fin.
La surface ou l'axe de la pièce doit rester dans cette zone.
:::

## Le vocabulaire

| Terme | Signification | Exemple |
|---|---|---|
| tolérance géométrique | exigence de forme, d'orientation ou de position | alésage perpendiculaire à une face |
| cadre de tolérance | rectangle à cases : symbole, valeur, références | ⊥ │ Ø 0,05 │ A |
| zone de tolérance | volume où l'élément réel doit rester | cylindre de Ø 0,05 mm |
| élément tolérancé | axe ou surface que vise la flèche du cadre | l'axe de l'alésage 1 |
| référence | surface ou axe qui sert de base, marqué d'une lettre | A : face d'appui du carter |
| système de références | références dans l'ordre : primaire, secondaire, tertiaire | A, puis B, puis C |
| position théorique | emplacement exact donné par des cotes encadrées | perçage à (30 ; 20) |

> **À retenir** : la cote contrôle la taille, la tolérance géométrique contrôle la forme, l'orientation ou la position. La valeur du cadre est la taille d'une zone, un volume réel, placé par rapport à des références qui reproduisent le montage de la pièce.

# Les formules

## Lire un cadre de tolérance

Un cadre se lit de gauche à droite, en trois parties : le **symbole** (quelle exigence), la **valeur** de la zone (quelle taille), puis la ou les **références** (par rapport à quoi). Le signe Ø devant la valeur indique une zone cylindrique ; sans Ø, la zone est comprise entre deux plans ou deux droites parallèles.

**Ce que cela représente.**

- **Données.** Le cadre ⊥ │ Ø 0,05 │ A posé sur un alésage.
- **Méthode.** On lit le symbole, puis la valeur, puis la référence : la zone est un cylindre de diamètre $t = 0{,}05$ mm.
- **Résultat.** L'axe de l'alésage doit rester dans ce cylindre, perpendiculaire à la face A : son rayon vaut $t / 2 = 0{,}025$ mm.
- **Interprétation.** La flèche part du cadre et désigne l'élément tolérancé ; le triangle noir marque la surface de référence.

![Lire un cadre de tolérance ISO 1101 : trois cases, le symbole (⊥, perpendicularité), la valeur (Ø 0,05 : la zone est un cylindre de diamètre 0,05 mm) et la référence (A, la face d'appui marquée par un triangle noir) ; une flèche relie le cadre à l'élément tolérancé, ici l'axe d'un alésage](img/iso-cadre.svg)

## Trois familles de zones

| Symbole | Nom | Famille | Zone de tolérance | Exemple à l'atelier |
|---|---|---|---|---|
| ⏤ | rectitude | forme | cylindre de Ø $t$ (pour un axe) | axe d'un arbre long |
| ⏥ | planéité | forme | deux plans distants de $t$ | plan d'appui du carter |
| ○ | circularité | forme | couronne de largeur $t$ dans chaque section | section de l'arbre |
| ∥ | parallélisme | orientation | deux plans distants de $t$, parallèles à la référence | glissière parallèle au banc |
| ⊥ | perpendicularité | orientation | cylindre de Ø $t$ perpendiculaire à la référence | alésage perpendiculaire à la face d'appui |
| ⌖ | position | position | cylindre de Ø $t$ centré sur la position théorique | perçage d'une bride |
| ◎ | coaxialité | position | cylindre de Ø $t$ centré sur l'axe de référence | deux alésages d'un carter |
| ↗ | battement | battement | écart lu au comparateur pendant un tour | broche de tour |

Une tolérance de **forme** n'a pas de référence : la zone se place au mieux. Une tolérance d'**orientation** fixe la direction de la zone, mais la laisse glisser. Une tolérance de **position** fixe sa direction et son emplacement.

**Sur le schéma.**

- **Forme.** À gauche, une surface ondulée tient entre deux plans distants de $t$, placés où l'on veut.
- **Orientation.** Au milieu, les deux plans doivent en plus être parallèles à la face A.
- **Position.** À droite, la zone est un disque, un cylindre vu de dessus, centré sur le point théorique repéré depuis A et B.
- **Interprétation.** Plus la famille est exigeante, moins la zone a de liberté pour se placer.

![Trois familles de tolérances géométriques et leurs zones : forme (planéité, une surface entre deux plans parallèles distants de t, sans référence) ; orientation (parallélisme, deux plans parallèles à la référence A) ; position (un cylindre de diamètre t centré sur la position théorique, repérée depuis A et B)](img/iso-familles.svg)

Pour une zone de position de diamètre $t$, l'écart du point réel $(x \,; y)$ au point théorique $(x_0 \,; y_0)$ est leur distance dans un repère orthonormé. Elle se calcule par [Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md), et doit rester sous le **rayon** de la zone :

$$r = \sqrt{(x - x_0)^2 + (y - y_0)^2}$$

$$r \leq \frac{t}{2}$$

## Les références

Les références se donnent dans l'ordre du montage. La **primaire** A est ce qui appuie : la pièce la touche en 3 points. La **secondaire** B oriente : 2 points. La **tertiaire** C bloque : 1 point.

Avec ces 6 points, la pièce ne peut plus bouger, exactement comme dans son montage réel ; le contrôle reproduit ce même système.

**Ce que cela représente.**

- **Données.** Trois faces de référence A, B et C.
- **Méthode.** On compte les points de contact : $3 + 2 + 1 = 6$, autant que les mouvements possibles d'un solide.
- **Résultat.** Les 6 mouvements sont bloqués : $3 + 3 = 6$ translations et rotations.
- **Interprétation.** Changer l'ordre des références change la façon de poser la pièce, donc la zone et le verdict.

![Système de références : la pièce posée sur la face A touche trois points (appui), contre la face B deux points (orientation), contre la face C un point (blocage en translation) ; les six points fixent la pièce comme au montage réel](img/iso-refs.svg)

## De la zone à l'angle

Une zone de perpendicularité de diamètre $t$, sur un alésage de longueur $L$, autorise une inclinaison maximale $\theta$ de l'axe : l'axe le plus incliné va d'un bord du cylindre, en bas, au bord opposé, en haut. Dans ce triangle rectangle, la [tangente](../fil-3-trigonometrie/trigonometrie-triangle.md) donne :

$$\tan \theta = \frac{t}{L}$$

**Ce que cela représente.**

- **Données.** $t = 0{,}05$ mm et $L = 40$ mm.
- **Méthode.** Dans le triangle rectangle de côtés $t$ et $L$ : $\tan \theta = t / L$.
- **Résultat.** $\tan \theta = 0{,}00125$, donc $\theta \approx 0{,}07°$.
- **Interprétation.** Le cylindre vert est dessiné des centaines de fois plus large qu'en réalité. L'angle est invisible à l'œil, mais assez pour charger un roulement.

![Zone de perpendicularité, très agrandie : un cylindre de diamètre t = 0,05 mm et de hauteur L, l'axe perpendiculaire à la face A ; l'axe réel de l'alésage doit y tenir ; son inclinaison maximale θ vérifie tan θ = t / L ; pour L = 40 mm, θ ≈ 0,07°](img/iso-zone.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $t$ | valeur de la zone (diamètre si Ø, sinon largeur) | 0,05 mm |
| $L$ | longueur de l'élément tolérancé | alésage de 40 mm |
| $\theta$ | inclinaison maximale permise | ≈ 0,07° |
| $(x_0 \,; y_0)$ | position théorique | perçage à (30 ; 20) |
| $r$ | écart du point réel au point théorique | ≈ 0,036 mm |
| A, B, C | références primaire, secondaire, tertiaire | face d'appui, axe, méplat |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    T["Cotes et<br/>tolérances (2nde)"] --> N["Zones de tolérance<br/>ISO 1101 (Tle)"]
    S["Produit scalaire,<br/>tangente (fils 2, 3)"] --> N
    N --> E["État de surface :<br/>Ra, Rz (BUT)"]
    N --> M["Contrôle géométrique<br/>sur MMT (BUT)"]
```

La [cote limite](tolerances-cotes-limites.md) bornait une taille sur une droite ; la zone ISO 1101 borne un axe ou une surface dans l'espace. La perpendicularité parfaite est celle du [produit scalaire](../fil-2-geometrie-vecteurs/produit-scalaire.md) : un vecteur $\vec{u}$ porté par l'axe est orthogonal à tout vecteur $\vec{v}$ du plan A, $\vec{u} \cdot \vec{v} = 0$. La tolérance dit de combien ce produit peut s'écarter de zéro.

L'[état de surface](etat-surface-rugosite.md) descendra à une échelle plus fine encore, celle des stries d'usinage. Le [contrôle géométrique sur MMT](controle-geometrique-mmt.md) montrera comment la machine reconstruit l'axe réel à partir de points palpés et le compare à la zone.

# Exemple travaillé

**Lire le plan du carter.** Les deux alésages Ø 50 H7 du carter, de longueur 40 mm chacun, portent deux cadres : ⊥ │ Ø 0,05 │ A sur l'alésage 1 et ◎ │ Ø 0,08 │ B sur l'alésage 2. La référence B est l'axe de l'alésage 1. Que demande ce plan ?

**Étape 1, les références.** A est la face extérieure de la paroi gauche, celle qui appuie sur le bâti. B est l'axe de l'alésage 1 ; il dépend lui-même de A, car il doit lui être perpendiculaire.

**Étape 2, la perpendicularité.** L'axe réel de l'alésage 1 doit rester dans un cylindre de diamètre 0,05 mm et de hauteur 40 mm, perpendiculaire à A. Ce cylindre peut glisser parallèlement à A : seule l'orientation compte.

**Étape 3, l'angle permis.**

:::: calcul Angle permis par la zone de l'alésage 1
- [4] L'axe le plus incliné joint deux bords opposés du cylindre : triangle rectangle de côtés $t$ et $L$.
- [3] On écrit la tangente de l'angle $\theta$ :

  $$\tan \theta = \frac{t}{L}$$

- [2] On remplace $t = 0{,}05$ et $L = 40$ :

  $$\tan \theta = \frac{0{,}05}{40} = 0{,}00125$$

- [4] La calculatrice, en mode degrés, donne l'angle dont la tangente vaut 0,00125.
- [1] Résultat :

  $$\theta \approx 0{,}072°$$

::::

**Étape 4, la coaxialité.** L'axe réel de l'alésage 2 doit rester dans un cylindre de diamètre 0,08 mm dont l'axe est B. Ce cylindre ne peut pas bouger : l'axe réel doit être à moins de $0{,}08 / 2 = 0{,}04$ mm de B, en tout point.

**Étape 5, pourquoi ces valeurs.** L'arbre traverse les deux alésages. Si leurs axes sont décalés, l'arbre doit fléchir pour passer et charge les roulements. Les valeurs 0,05 et 0,08 viennent du jeu que les roulements acceptent : elles sont choisies pour la fonction, pas au hasard.

![Exemple : le carter de réducteur en coupe ; deux alésages Ø 50 H7 ; l'alésage 1 porte le cadre perpendicularité Ø 0,05 par rapport à la face A ; son axe devient la référence B ; l'alésage 2 porte le cadre coaxialité Ø 0,08 par rapport à B](img/iso-graphe-ex.svg)

**Sur le graphe.**

- **Coupe.** Les deux parois sont hachurées, les deux alésages en orange.
- **Face A.** Le triangle noir à gauche la marque.
- **Cadres.** Le premier vise l'alésage 1 ; le triangle accroché dessous fait de son axe la référence B. Le second vise l'alésage 2 et renvoie à B.
- **Interprétation.** Les deux exigences s'enchaînent : A oriente l'alésage 1, qui sert à son tour à placer l'alésage 2.

# Pièges classiques

> **Piège classique** : croire qu'une cote juste suffit. Une section à trois lobes, mesurée avec un micromètre à deux touches, donne le même diamètre dans toutes les directions. La cote est parfaite, la circularité ne l'est pas.
>
> La taille et la géométrie sont deux exigences distinctes, contrôlées séparément ; le cours sur la [MMT](mmt-incertitude-mesure.md) montre comment voir ce défaut.

> **Piège n°2** : prendre les références dans le désordre. La référence primaire est la surface qui appuie au montage. Prendre l'axe en primaire au lieu de la face d'appui change la façon de poser la pièce au contrôle, donc la zone et le verdict.

> **Piège n°3** : confondre diamètre et rayon. ◎ │ Ø 0,08 désigne un cylindre de **diamètre** 0,08 mm : l'axe réel peut s'écarter de 0,04 mm de l'axe de référence, pas de 0,08. Le facteur 2 se perd souvent au contrôle.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire trois cadres

**Difficulté : 1/5**

**Énoncé.** Un plan porte trois cadres de tolérance :

- **Cadre 1.** ⏥ │ 0,03 sur la face supérieure ;
- **Cadre 2.** ∥ │ 0,02 │ A sur la même face ;
- **Cadre 3.** ⌖ │ Ø 0,1 │ A │ B sur un perçage.

Pour chaque cadre, donner l'exigence, sa famille, la forme et la taille de la zone, et ses références.

**Solution**

1. **Planéité** (forme) : la face doit tenir entre deux plans distants de 0,03 mm, placés au mieux, sans référence.
2. **Parallélisme** (orientation) : la face doit tenir entre deux plans distants de 0,02 mm, parallèles à A ; la zone peut glisser en hauteur.
3. **Position** : l'axe du perçage doit tenir dans un cylindre de diamètre 0,1 mm, donc de rayon 0,05 mm, centré sur la position théorique repérée depuis A puis B.

::: demonstration

**Données.** Trois cadres : ⏥ │ 0,03 ; ∥ │ 0,02 │ A ; ⌖ │ Ø 0,1 │ A │ B.

**On cherche.** Le sens de chaque cadre et la zone qu'il définit.

**Raisonnement.** Démonstration directe : on lit chaque cadre de gauche à droite, symbole puis valeur puis références, et on applique le tableau des trois familles.

**Étape 1, le symbole.** ⏥ est la planéité (forme), ∥ le parallélisme (orientation), ⌖ la position.

**Étape 2, la valeur.** Sans Ø, la valeur est la largeur entre deux plans : 0,03 et 0,02 mm. Avec Ø, c'est le diamètre d'un cylindre, dont le rayon vaut :

$$\frac{t}{2} = \frac{0{,}1}{2} = 0{,}05$$

**Étape 3, les références.** Le cadre 1 n'en a pas : la zone se place au mieux. Le cadre 2 a A : la zone est parallèle à A. Le cadre 3 a A puis B : on pose la pièce sur A, on l'oriente sur B, puis la zone est fixée.

**Conclusion.** Planéité : deux plans à 0,03 mm, libres. Parallélisme : deux plans à 0,02 mm, parallèles à A. Position : cylindre de rayon 0,05 mm, centré sur le point théorique repéré depuis A et B.

:::

```python run
FRAMES = [
    ("⏥", 0.03, False, ()),
    ("∥", 0.02, False, ("A",)),
    ("⌖", 0.1, True, ("A", "B")),
]
NAMES = {"⏥": ("planéité", "forme"), "∥": ("parallélisme", "orientation"), "⌖": ("position", "position")}

for symbol, value, is_diameter, refs in FRAMES:
    name, family = NAMES[symbol]
    if is_diameter:
        zone = f"cylindre de Ø {value:g}, rayon {value / 2:g}"
    else:
        zone = f"deux plans distants de {value:g}"
    if not refs:
        where = "sans référence"
    else:
        where = ("référence " if len(refs) == 1 else "références ") + ", ".join(refs)
    print(f"{name} ({family}) : {zone} mm, {where}".replace(".", ","))
```

![Exercice 1 : trois cadres ; 1. ⏥ 0,03 : planéité, deux plans distants de 0,03 placés au mieux, sans référence ; 2. ∥ 0,02 A : parallélisme, deux plans distants de 0,02 parallèles à A ; 3. ⌖ Ø 0,1 A B : position, cylindre de diamètre 0,1, rayon 0,05, centré sur le point théorique](img/iso-cadres.svg)

**Sur le graphe.**

- **Première case.** Le symbole dit quelle exigence s'applique.
- **Deuxième case.** Le signe Ø, s'il est présent, annonce un cylindre ; sinon, deux plans.
- **Cases suivantes.** Les références, dans l'ordre où l'on pose la pièce.
- **Interprétation.** Plus un cadre a de références, moins sa zone est libre de se placer.

## Exercice 2 — Une zone de position

**Difficulté : 2/5**

Une bride porte un perçage avec le cadre ⌖ │ Ø 0,1 │ A │ B. Sa position théorique est $(30 \,; 20)$ en mm, repérée depuis les faces A et B.

1. Décrire la zone de tolérance.
2. Le trou 1 est mesuré en $(30{,}03 \,; 19{,}98)$. Est-il conforme ?
3. Le trou 2 est mesuré en $(30{,}045 \,; 20{,}045)$. Chaque coordonnée est à moins de 0,05 du théorique. Est-il conforme ?

**Solution**

1. L'axe réel du perçage doit rester dans un cylindre de diamètre 0,1 mm, centré sur le point $(30 \,; 20)$ et perpendiculaire à A. Vu de dessus, c'est un disque de rayon 0,05 mm.
2. Le trou 1 est à $r_1 \approx 0{,}036$ mm du point théorique : il est conforme.
3. Le trou 2 est à $r_2 \approx 0{,}064$ mm : il n'est pas conforme. Une tolérance carrée de ± 0,05 sur chaque cote l'accepterait, mais la zone ronde le refuse : seule la distance au point théorique compte, avec la même limite, le rayon 0,05 mm, dans toutes les directions.

::: demonstration

**Données.** Repère orthonormé gradué en mm ; zone de Ø 0,1 centrée en $(x_0 \,; y_0) = (30 \,; 20)$ ; trous mesurés en $(x_1 \,; y_1) = (30{,}03 \,; 19{,}98)$ et $(x_2 \,; y_2) = (30{,}045 \,; 20{,}045)$.

**Raisonnement.** Raisonnement par disjonction de cas : pour chaque trou, on calcule la distance au centre et on la compare au rayon.

Le rayon de la zone est la moitié de son diamètre :

$$\frac{t}{2} = \frac{0{,}1}{2} = 0{,}05 \text{ mm}$$

Cas du trou 1 : les écarts sont $x_1 - x_0 = 0{,}03$ et $y_1 - y_0 = -0{,}02$ ; la formule de la distance entre deux points dans un repère orthonormé donne :

$$r_1 = \sqrt{(x_1 - x_0)^2 + (y_1 - y_0)^2} = \sqrt{0{,}03^2 + (-0{,}02)^2} = \sqrt{0{,}0013}$$

La calculatrice donne la valeur approchée :

$$r_1 \approx 0{,}036 \text{ mm} < 0{,}05$$

Cas du trou 2 : les deux écarts valent 0,045, d'où, par la même formule :

$$r_2 = \sqrt{(x_2 - x_0)^2 + (y_2 - y_0)^2} = \sqrt{0{,}045^2 + 0{,}045^2} = 0{,}045\sqrt{2}$$

On compare au rayon :

$$r_2 \approx 0{,}064 \text{ mm} > 0{,}05$$

**Conclusion.** Le trou 1, à $r_1 \approx 0{,}036$ mm du centre, est dans la zone ; le trou 2, à $r_2 \approx 0{,}064$ mm, est dehors.

:::

```python run
from math import hypot

ZONE_DIAMETER = 0.1  # t, mm
TARGET = (30.0, 20.0)  # theoretical position, mm
HOLES = {"trou 1": (30.03, 19.98), "trou 2": (30.045, 20.045)}

zone_radius = ZONE_DIAMETER / 2
for name, (x, y) in HOLES.items():
    dx = x - TARGET[0]
    dy = y - TARGET[1]
    distance = hypot(dx, dy)
    verdict = "conforme" if distance <= zone_radius else "non conforme"
    print(f"{name} : r ≈ {distance:.3f} mm -> {verdict}")
```

![Exercice 2 : zone de position d'un perçage en vue de dessus, très agrandie ; position théorique (30 ; 20) ; zone ronde de Ø 0,1 ; le trou mesuré en (30,03 ; 19,98) est à ≈ 0,036 mm du centre : dedans ; le trou en (30,045 ; 20,045) est dans le carré ± 0,05 mais à ≈ 0,064 mm du centre : hors de la zone ronde](img/iso-graphe-ex1.svg)

**Sur le graphe.**

- **Disque vert.** La zone ronde de Ø 0,1.
- **Carré orange en tirets.** L'ancienne tolérance ± 0,05 sur chaque cote.
- **Points.** Le vert tombe dans le disque ; le rouge est dans un coin du carré, mais hors du disque.
- **Interprétation.** Les coins du carré sont à $0{,}05\sqrt{2} \approx 0{,}071$ mm du centre : la zone carrée laissait passer des trous trop loin.

## Exercice 3 — De la zone à l'angle

**Difficulté : 3/5**

L'axe d'un alésage de longueur 60 mm doit rester dans une zone de perpendicularité de largeur 0,04 mm par rapport à la face A.

1. Quelle inclinaison maximale, en degrés, cela permet-il ?
2. Traduire la condition avec un produit scalaire.

**Solution**

1. L'inclinaison maximale vaut environ 0,038°.
2. Avec $\vec{u}$ unitaire porté par l'axe réel et $\vec{v}$ unitaire du plan A, dirigé dans le sens de la largeur de la zone, la pièce est conforme si $|\vec{u} \cdot \vec{v}| \leq \sin \theta \approx 6{,}7 \times 10^{-4}$. Pour un angle aussi petit, le sinus et la tangente sont égaux à $10^{-7}$ près.

::: demonstration

**Données.** Longueur $L = 60$ mm ; zone de largeur $t = 0{,}04$ mm, perpendiculaire à A.

**Raisonnement.** Démonstration directe : un triangle rectangle donne l'angle, puis le produit scalaire de deux vecteurs unitaires donne la condition.

L'axe le plus incliné va d'un bord de la zone, en bas, au bord opposé, en haut. Dans ce triangle rectangle :

$$\tan \theta = \frac{t}{L} = \frac{0{,}04}{60} \approx 6{,}7 \times 10^{-4}$$

La calculatrice, en mode degrés, donne :

$$\theta \approx 0{,}038°$$

On prend $\vec{v}$ unitaire dans le plan A, dirigé dans le sens de la largeur de la zone. Pour l'axe le plus incliné, l'angle entre $\vec{u}$ et $\vec{v}$ vaut $90° - \theta$. Le produit scalaire de deux vecteurs unitaires est le cosinus de leur angle :

$$\vec{u} \cdot \vec{v} = \cos(90° - \theta)$$

Le cosinus de $90° - \theta$ est le sinus de $\theta$ :

$$\vec{u} \cdot \vec{v} = \sin \theta$$

Un axe moins incliné donne un produit scalaire plus petit en valeur absolue, car le sinus est croissant entre 0° et 90°.

**Conclusion.** $\theta \approx 0{,}038°$, et la pièce est conforme si $|\vec{u} \cdot \vec{v}| \leq \sin(0{,}038°) \approx 6{,}7 \times 10^{-4}$.

:::

```python run
from math import atan, degrees, sin, tan

ZONE_WIDTH = 0.04  # t, mm
BORE_LENGTH = 60  # L, mm

tan_theta = ZONE_WIDTH / BORE_LENGTH
theta = atan(tan_theta)
gap = tan(theta) - sin(theta)
print(f"tan θ ≈ {tan_theta:.2e}")
print(f"θ ≈ {degrees(theta):.3f}°")
print(f"sin θ ≈ {sin(theta):.2e}")
print(f"tan θ − sin θ ≈ {gap:.1e}")
```

![Exercice 3 : alésage de longueur 60 mm, bande de perpendicularité de largeur 0,04 mm à la face A, très agrandie ; l'axe le plus incliné possible va d'un coin bas de la bande au coin haut opposé : tan θ = 0,04 / 60, θ ≈ 0,038°](img/iso-graphe-ex2.svg)

**Sur le graphe.**

- **Bande verte.** Très agrandie, elle monte perpendiculairement à la face A sur 60 mm.
- **Axe rouge.** Le plus incliné possible : il joint deux coins opposés de la bande.
- **Interprétation.** L'angle $\theta$ entre cet axe et la verticale est la limite permise.

## Exercice 4 — La cote est bonne, mais la face ?

**Difficulté : 3/5**

**Énoncé.** Une face est cotée $20 \pm 0{,}05$ depuis la face A, avec deux cadres : ⏥ │ 0,03 et ∥ │ 0,02 │ A. Le contrôleur pose la pièce sur A et relève la hauteur de la face en cinq points : 20,012 ; 20,031 ; 20,018 ; 20,026 ; 20,009 mm.

1. La cote $20 \pm 0{,}05$ est-elle respectée en chaque point ?
2. Calculer l'écart entre la plus grande et la plus petite hauteur. Le parallélisme est-il respecté ?
3. Peut-on conclure sur la planéité ?

**Solution**

1. **La cote.** Toutes les hauteurs sont entre 19,95 et 20,05 : la cote est respectée.
2. **Le parallélisme.** $20{,}031 - 20{,}009 = 0{,}022$ mm. Deux plans parallèles à A et distants de 0,02 ne peuvent pas contenir des points qui s'écartent de 0,022 en hauteur : le parallélisme n'est **pas** respecté.
3. **La planéité.** Sa zone peut s'incliner librement ; la meilleure paire de plans est donc au plus aussi large que la bande parallèle à A, 0,022 mm, qui est sous 0,03 : la planéité est respectée.

::: demonstration

**Données.** Hauteurs depuis A : 20,012 ; 20,031 ; 20,018 ; 20,026 ; 20,009 ; cote $20 \pm 0{,}05$ ; parallélisme 0,02 à A ; planéité 0,03.

**On cherche.** Le verdict pour la cote, le parallélisme et la planéité.

**Raisonnement.** Raisonnement par disjonction de cas : on traite chaque exigence avec sa propre zone ; la zone de parallélisme ne peut que glisser en hauteur, celle de planéité peut en plus s'incliner.

**Étape 1, la cote.** Chaque hauteur $h$ vérifie :

$$19{,}95 \leq 20{,}009 \leq h \leq 20{,}031 \leq 20{,}05$$

**Étape 2, le parallélisme.** Une bande parallèle à A contient tous les points si sa largeur dépasse l'écart entre la plus grande et la plus petite hauteur :

$$20{,}031 - 20{,}009 = 0{,}022 > 0{,}02$$

**Étape 3, la planéité.** La bande parallèle à A de largeur 0,022 contient tous les points ; la zone de planéité, libre de s'incliner, peut au moins prendre cette position :

$$\text{défaut de planéité} \leq 0{,}022 < 0{,}03$$

**Conclusion.** La cote et la planéité sont respectées, mais pas le parallélisme : la face est légèrement inclinée par rapport à A, et la pièce est refusée.

:::

```python run
HEIGHTS = [20.012, 20.031, 20.018, 20.026, 20.009]   # mm depuis A
NOMINAL, RADIUS = 20.0, 0.05
PARALLELISM = 0.02
FLATNESS = 0.03
ROUNDING = 6

size_ok = all(abs(h - NOMINAL) <= RADIUS for h in HEIGHTS)
spread = round(max(HEIGHTS) - min(HEIGHTS), ROUNDING)
print(f"cote 20 ± 0,05 : {'respectée' if size_ok else 'non respectée'}")
print(f"écart des hauteurs : {spread:.3f} mm".replace(".", ","))
print(f"parallélisme 0,02 : {'respecté' if spread <= PARALLELISM else 'non respecté'}")
print(f"planéité 0,03 : {'respectée' if spread <= FLATNESS else 'à mesurer plus finement'}")
```

![Exercice 4 : hauteurs de la face mesurées depuis A : 20,012 ; 20,031 ; 20,018 ; 20,026 ; 20,009 ; écart total 20,031 − 20,009 = 0,022 mm ; une bande parallèle à A de largeur 0,02 ne peut pas tout contenir](img/iso-face.svg)

**Sur le graphe.**

- **Ligne bleue.** Le profil de la face, avec les hauteurs relevées ; les écarts sont très agrandis.
- **Tirets rouges.** Une bande parallèle à A de 0,02 mm, posée sur le point le plus bas : le point à 20,031 en sort.
- **Interprétation.** Une cote juste en chaque point ne garantit ni la forme ni l'orientation : chaque cadre se contrôle avec sa propre zone.

## Exercice 5 — L'axe d'un alésage mesuré en deux points

**Difficulté : 4/5**

**Énoncé.** Un alésage de longueur 50 mm porte les cadres ⊥ │ Ø 0,05 │ A et ⌖ │ Ø 0,05 │ A │ B. La machine à mesurer donne le centre de l'alésage en bas et en haut, en mm, dans un repère dont l'origine est sur l'axe théorique : bas $(0{,}010 \,;\, -0{,}005)$, haut $(-0{,}012 \,;\, 0{,}016)$.

1. Calculer l'écart entre les deux centres, vu de dessus. La perpendicularité est-elle respectée ?
2. Calculer la distance de chaque centre à l'axe théorique. La position est-elle respectée ?
3. Calculer l'inclinaison $\theta$ de l'axe réel.

**Solution**

1. **La perpendicularité.** $\sqrt{0{,}022^2 + 0{,}021^2} \approx 0{,}0304$ mm. La zone de perpendicularité, qui peut glisser, est un cylindre de diamètre 0,05 : l'axe y tient, car $0{,}0304 \leq 0{,}05$.
2. **La position.** En bas, $\sqrt{0{,}010^2 + 0{,}005^2} \approx 0{,}011$ mm ; en haut, $\sqrt{0{,}012^2 + 0{,}016^2} = 0{,}020$ mm. Les deux sont sous le rayon 0,025 : la position est respectée.
3. **L'inclinaison.** $\tan \theta = 0{,}0304 / 50 \approx 0{,}000608$, donc $\theta \approx 0{,}035°$.

::: demonstration

**Données.** Longueur 50 mm ; centres bas $(0{,}010 \,;\, -0{,}005)$ et haut $(-0{,}012 \,;\, 0{,}016)$ ; zones de diamètre 0,05.

**On cherche.** Le verdict pour la perpendicularité et la position, puis l'angle de l'axe.

**Raisonnement.** Démonstration directe : la distance entre deux points d'un repère orthonormé donne chaque écart ; on la compare au diamètre de la zone qui glisse, et au rayon de la zone fixe.

**Étape 1, l'écart haut − bas.**

$$\Delta x = -0{,}012 - 0{,}010 = -0{,}022 \qquad \Delta y = 0{,}016 - (-0{,}005) = 0{,}021$$

On applique la formule de la distance :

$$\sqrt{0{,}022^2 + 0{,}021^2} = \sqrt{0{,}000925} \approx 0{,}0304$$

**Étape 2, la perpendicularité.** La zone n'est fixée qu'en direction : un cylindre de diamètre 0,05 posé au mieux contient deux points distants de 0,0304, car $0{,}0304 \leq 0{,}05$.

**Étape 3, la position.** La zone est centrée sur l'axe théorique, de rayon 0,025 :

$$r_{\text{bas}} = \sqrt{0{,}010^2 + 0{,}005^2} \approx 0{,}011 \qquad r_{\text{haut}} = \sqrt{0{,}012^2 + 0{,}016^2} = 0{,}020$$

**Étape 4, l'angle.** L'axe avance de 0,0304 mm sur 50 mm :

$$\tan \theta = \frac{0{,}0304}{50} \approx 0{,}000608 \qquad \theta \approx 0{,}035°$$

**Conclusion.** L'axe est incliné d'environ 0,035° ; il respecte la perpendicularité (0,0304 sous 0,05) et la position (0,011 et 0,020 sous 0,025).

:::

```python run
from math import atan, degrees, hypot

LENGTH = 50.0              # mm
ZONE = 0.05                # diamètre des deux zones, mm
BOTTOM = (0.010, -0.005)   # centre bas, mm
TOP = (-0.012, 0.016)      # centre haut, mm

shift = hypot(TOP[0] - BOTTOM[0], TOP[1] - BOTTOM[1])
print(f"écart haut − bas : {shift:.4f} mm, perpendicularité {'bonne' if shift <= ZONE else 'mauvaise'}".replace(".", ","))
radii = [hypot(*BOTTOM), hypot(*TOP)]
ok = all(r <= ZONE / 2 for r in radii)
print(f"rayons : {radii[0]:.3f} et {radii[1]:.3f} mm, position {'bonne' if ok else 'mauvaise'}".replace(".", ","))
tangent = shift / LENGTH
print(f"tan θ ≈ {tangent:.6f}, θ ≈ {degrees(atan(tangent)):.3f}°".replace(".", ","))
```

![Exercice 5 : centres de l'alésage mesurés en bas (0,010 ; −0,005) et en haut (−0,012 ; 0,016), à 50 mm l'un de l'autre ; écart 0,0304 mm, sous la perpendicularité Ø 0,05 ; rayons depuis l'axe théorique ≈ 0,011 et 0,020, sous 0,025 : position bonne ; tan θ ≈ 0,000608, θ ≈ 0,035°](img/iso-axe.svg)

**Sur le graphe.**

- **Flèche noire.** L'axe réel vu de dessus, du centre bas (bleu) au centre haut (orange).
- **Cercle violet.** Le plus petit cylindre qui contient l'axe, de diamètre 0,0304 : il tient dans la zone de perpendicularité de 0,05.
- **Disque vert pointillé.** La zone de position, fixée sur l'axe théorique : les deux centres sont dedans.
- **Interprétation.** La zone qui glisse se juge sur l'écart entre les points ; la zone fixe, sur la distance de chaque point à son centre.

## Exercice 6 — Le contrôle du carter

**Difficulté : 4/5**

On contrôle le carter de l'exemple avant d'y monter l'arbre. Les mesures donnent :

- l'axe de l'alésage 1 s'écarte de 0,03 mm d'une perpendiculaire parfaite à A, d'un bout à l'autre de l'alésage ;
- l'axe de l'alésage 2 passe, au pire, à 0,06 mm de l'axe B.

1. Chaque exigence est-elle respectée ?
2. Que faire si l'alésage 2 n'est pas conforme ?

![Exercice 6 : le carter monté ; l'arbre Ø 50 g6 traverse les deux alésages ; si les axes des alésages ne sont pas alignés, l'arbre est forcé de fléchir et charge les roulements ; les deux cadres du plan : perpendicularité Ø 0,05 par rapport à A, coaxialité Ø 0,08 par rapport à B](img/iso-monte.svg)

**Solution**

1. L'alésage 1 est conforme : son axe, incliné de $\theta \approx 0{,}043°$, tient dans la zone de perpendicularité. L'alésage 2 n'est pas conforme : son axe est à 0,06 mm de B, plus que le rayon 0,04 mm. Lire 0,06 ≤ 0,08 serait l'erreur du piège n°3.
2. On peut reprendre l'alésage 2 à l'aléseuse en s'alignant sur l'alésage 1. On peut aussi usiner les deux alésages dans la même prise de pièce, avec le même outil, pour qu'ils soient alignés par construction. On ne relâche la tolérance que si l'étude des roulements montre qu'ils acceptent ce décalage.

::: demonstration

**Données.** Perpendicularité Ø 0,05 par rapport à A, alésage de 40 mm, écart mesuré 0,03 mm ; coaxialité Ø 0,08 par rapport à B, écart mesuré 0,06 mm.

**Raisonnement.** Raisonnement par disjonction de cas : on traite chaque exigence avec sa propre zone.

Cas de la perpendicularité. La zone peut glisser parallèlement à A ; on la centre sur l'axe réel. Un segment de 0,03 mm tient dans un disque de 0,05 mm de diamètre :

$$0{,}03 \leq 0{,}05$$

L'angle correspondant vient de la tangente, avec l'écart $e = 0{,}03$ mm sur la longueur $L = 40$ mm :

$$\tan \theta = \frac{e}{L} = \frac{0{,}03}{40} = 0{,}00075$$

La calculatrice donne :

$$\theta \approx 0{,}043°$$

Cas de la coaxialité. La zone est fixée sur B et ne glisse pas. L'axe réel doit rester à moins du rayon :

$$\frac{t}{2} = \frac{0{,}08}{2} = 0{,}04 \text{ mm}$$

L'écart mesuré dépasse ce rayon :

$$0{,}06 > 0{,}04$$

**Conclusion.** L'alésage 1 est conforme, incliné de $\theta \approx 0{,}043°$ ; l'alésage 2 ne l'est pas, à 0,06 mm de B pour un rayon de 0,04 mm.

:::

```python run
from math import atan, degrees

BORE_LENGTH = 40  # L, mm
PERPENDICULARITY_ZONE = 0.05  # diameter, mm
COAXIALITY_ZONE = 0.08  # diameter, mm
deviation_1 = 0.03  # bore 1, mm
deviation_2 = 0.06  # bore 2, from axis B, mm

# Bore 1: the zone slides, the whole deviation must fit in its diameter.
fits_1 = deviation_1 <= PERPENDICULARITY_ZONE
verdict_1 = "conforme" if fits_1 else "non conforme"
theta = degrees(atan(deviation_1 / BORE_LENGTH))
print(f"alésage 1 : {deviation_1} ≤ {PERPENDICULARITY_ZONE} -> {verdict_1}",
      f"(θ ≈ {theta:.3f}°)")

# Bore 2: the zone is fixed on B, the deviation must stay under its radius.
coaxiality_radius = COAXIALITY_ZONE / 2
fits_2 = deviation_2 <= coaxiality_radius
verdict_2 = "conforme" if fits_2 else "non conforme"
print(f"alésage 2 : {deviation_2} mm pour un rayon de",
      f"{coaxiality_radius:.2f} mm -> {verdict_2}")
```

![Exercice 6 : vues de bout très agrandies ; 1. perpendicularité de l'alésage 1 : l'axe dévie de 0,03 mm sur sa longueur, et la zone de Ø 0,05 peut se placer au mieux : il tient dedans ; 2. coaxialité de l'alésage 2 : la zone de Ø 0,08 est centrée sur l'axe B, rayon 0,04 ; l'axe réel est à 0,06 de B : hors de la zone](img/iso-graphe-ex3.svg)

**Sur le graphe.**

- **À gauche.** L'axe de l'alésage 1, vu de bout, est un petit segment de 0,03 mm ; le disque de Ø 0,05, placé au mieux, le contient.
- **À droite.** Le disque de Ø 0,08 est cloué sur B ; le point rouge de l'axe réel, à 0,06 mm, est dehors.
- **Interprétation.** Une zone qui peut glisser pardonne plus qu'une zone fixée sur une référence.

## Exercice 7 — La perpendicularité qui aligne une courroie (exercice pivot : transmission par courroie)

**Difficulté : 5/5**

**Énoncé.** Un support de moteur porte un alésage de longueur $L = 40$ mm, avec le cadre ⊥ │ Ø $t$ │ A. L'arbre qui y tourne porte une poulie à 250 mm du bas de l'alésage. 

Pour que la courroie ne s'use pas, le décalage $d$ de la poulie dû à l'inclinaison de l'arbre doit rester sous 0,2 mm. Le plan actuel indique $t = 0{,}05$.

![Exercice 7 : un arbre tient dans un alésage de longueur 40 mm, perpendiculaire à la face A avec une zone Ø t ; la poulie est à 250 mm du bas de l'alésage ; son décalage d dû à l'inclinaison doit rester sous 0,2 mm pour la courroie](img/iso-poulie.svg)

**Rappel.** [Dans un triangle rectangle](../fil-3-trigonometrie/trigonometrie-triangle.md), la tangente d'un angle aigu est le côté opposé divisé par le côté adjacent.

**Rappel.** [Le théorème de Thalès](../fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md) : deux triangles emboîtés de même angle ont des côtés proportionnels ; un écart qui vaut $t$ à la distance $L$ vaut $t \times D / L$ à la distance $D$.

1. Avec $t = 0{,}05$, quelle inclinaison maximale l'arbre peut-il avoir ? Quel décalage cela donne-t-il à la poulie ? Le plan convient-il ?
2. Quelle valeur maximale de $t$ garantit $d \leq 0{,}2$ mm ? On retient la valeur ronde inférieure, 0,03 mm.
3. Une pièce est mesurée : centre bas $(0{,}008 \,;\, -0{,}006)$, centre haut $(-0{,}010 \,;\, 0{,}018)$, en mm. Respecte-t-elle Ø 0,03 ? Quel est le décalage réel de sa poulie ?

**Solution**

1. **Le plan actuel.** L'arbre le plus incliné traverse la zone d'un bord à l'autre : $\tan \theta = 0{,}05 / 40 = 0{,}00125$, soit $\theta \approx 0{,}072°$. À 250 mm : $d = 250 \times 0{,}05 / 40 = 0{,}3125$ mm, plus que 0,2. Le plan ne convient pas.
2. **La zone maximale.** $250 \, t / 40 \leq 0{,}2$ donne $t \leq 0{,}032$ mm. Avec $t = 0{,}03$ : $d \leq 0{,}1875$ mm.
3. **La pièce.** L'écart haut − bas vaut $(-0{,}018 \,;\, 0{,}024)$, de longueur $\sqrt{0{,}018^2 + 0{,}024^2} = 0{,}030$ mm : la pièce respecte Ø 0,03, tout juste. Le décalage de sa poulie vaut $250 \times 0{,}030 / 40 = 0{,}1875$ mm.

::: demonstration

**Données.** $L = 40$ mm ; poulie à $D = 250$ mm du bas de l'alésage ; $d \leq 0{,}2$ mm ; zone actuelle $t = 0{,}05$ ; centres mesurés bas $(0{,}008 \,;\, -0{,}006)$ et haut $(-0{,}010 \,;\, 0{,}018)$.

**On cherche.** Le décalage de la poulie selon $t$, la plus grande zone acceptable et le verdict pour la pièce mesurée.

**Raisonnement.** Démonstration directe : l'axe le plus incliné forme un triangle rectangle de côtés $t$ et $L$ ; la poulie est sur le même axe, plus loin, et Thalès donne son décalage par proportionnalité.

**Étape 1, l'angle maximal.**

$$\tan \theta = \frac{t}{L} = \frac{0{,}05}{40} = 0{,}00125 \qquad \theta \approx 0{,}072°$$

**Étape 2, le décalage de la poulie.** Les deux triangles rectangles ont le même angle $\theta$ :

$$\frac{d}{D} = \frac{t}{L} \qquad d = \frac{250 \times 0{,}05}{40} = 0{,}3125$$

**Étape 3, la zone maximale.** On veut $d \leq 0{,}2$ :

$$\frac{250 \, t}{40} \leq 0{,}2 \qquad t \leq \frac{0{,}2 \times 40}{250} = 0{,}032$$

**Étape 4, la pièce mesurée.**

$$\Delta x = -0{,}010 - 0{,}008 = -0{,}018 \qquad \Delta y = 0{,}018 - (-0{,}006) = 0{,}024$$

On applique la formule de la distance :

$$\sqrt{0{,}018^2 + 0{,}024^2} = \sqrt{0{,}0009} = 0{,}030 \leq 0{,}03$$

Son décalage à la poulie :

$$d = \frac{250 \times 0{,}030}{40} = 0{,}1875 \leq 0{,}2$$

**Conclusion.** Avec Ø 0,05, la poulie peut se décaler de 0,3125 mm : trop. Il faut une zone d'au plus 0,032 mm ; avec Ø 0,03, la pièce mesurée (écart 0,030) est acceptée, et sa poulie se décale de 0,1875 mm.

:::

```python run
from math import atan, degrees, hypot

BORE_LENGTH = 40.0          # mm
PULLEY_DISTANCE = 250.0     # mm, du bas de l'alésage à la poulie
MAX_OFFSET = 0.2            # mm, limite de la courroie
OLD_ZONE = 0.05             # mm
NEW_ZONE = 0.03             # mm, valeur ronde retenue
BOTTOM = (0.008, -0.006)    # centre bas mesuré, mm
TOP = (-0.010, 0.018)       # centre haut mesuré, mm


def offset(zone):
    return PULLEY_DISTANCE * zone / BORE_LENGTH


def fr(value, digits=4):
    return f"{value:.{digits}f}".replace(".", ",")


print(f"Ø 0,05 : θ ≈ {fr(degrees(atan(OLD_ZONE / BORE_LENGTH)), 3)}°, décalage {fr(offset(OLD_ZONE))} mm")
print(f"zone maximale : {fr(MAX_OFFSET * BORE_LENGTH / PULLEY_DISTANCE, 3)} mm")
measured = hypot(TOP[0] - BOTTOM[0], TOP[1] - BOTTOM[1])
verdict = "acceptée" if round(measured, 6) <= NEW_ZONE else "refusée"
print(f"pièce : écart {fr(measured, 3)} mm, {verdict} ; décalage {fr(offset(measured))} mm")
```

![Exercice 7 : décalage de la poulie d = 250 t / 40 = 6,25 t ; t = 0,05 donne 0,3125 mm, au-dessus de la limite 0,2 ; t max = 0,032 ; t = 0,03 donne 0,1875 ; pièce mesurée : axe du bas (0,008 ; −0,006) au haut (−0,010 ; 0,018), écart 0,030, décalage 0,1875 ≤ 0,2](img/iso-poulie-graphe.svg)

**Sur le graphe.**

- **Droite bleue.** Le décalage est proportionnel à la zone : $d = 6{,}25 \, t$, le bras de levier 250/40 amplifie l'écart.
- **Point rouge.** Le plan actuel, Ø 0,05, donne 0,3125 mm : au-dessus de la limite rouge.
- **Point vert.** Ø 0,03 donne 0,1875 mm : sous la limite, avec une petite marge.
- **À droite.** L'axe de la pièce mesurée, un écart de 0,030 mm : exactement la nouvelle zone.
- **Interprétation.** Un défaut de quelques centièmes dans l'alésage devient plus de six fois plus grand à la poulie.

**Décision : passer le cadre à ⊥ │ Ø 0,03 │ A ; accepter la pièce mesurée, mais, comme elle est exactement à la limite, vérifier l'incertitude de la mesure avant de la monter.**

# Ce qu'il faut retenir

- La cote contrôle la taille ; le cadre ISO 1101 contrôle la forme, l'orientation ou la position.
- La valeur du cadre est la taille d'une zone ; avec Ø, c'est le diamètre d'un cylindre, et l'écart permis à l'axe est la moitié.
- Les références suivent le montage : primaire en appui (3 points), secondaire pour orienter (2 points), tertiaire pour bloquer (1 point).
- Une zone de position limite la distance au point théorique.
  - $\boldsymbol{r = \sqrt{(x - x_0)^2 + (y - y_0)^2} \leq \dfrac{t}{2}}$
- Une zone d'orientation de largeur $t$ sur une longueur $L$ limite l'angle.
  - $\boldsymbol{\tan \theta = \dfrac{t}{L}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Lire un cadre ISO 1101 | symbole │ valeur │ références | Les formules |
| Choisir les références | appui, puis orientation, puis blocage | Les formules |
| Lire un cadre | symbole, tolérance, références : forme de la zone | Exercice 1 |
| Contrôler une position | $r = \sqrt{\Delta x^2 + \Delta y^2} \leq t/2$ | Exercice 2 |
| Passer de la zone à l'angle | $\tan \theta = t / L$ | Exercice 3 |
| Séparer cote et orientation | écart total des hauteurs $\leq t$ (parallélisme) | Exercice 4 |
| Contrôler un axe mesuré en deux points | écart des centres $\leq t$, rayons $\leq t/2$ | Exercice 5 |
| Contrôler une coaxialité | écart à l'axe de référence $\leq t/2$ | Exercice 6 |
| Contrôler une orientation | la zone glisse : écart total $\leq t$ | Exercice 6 |
| Reporter une zone à distance | $d = D \, t / L$ (Thalès) | Exercice 7 |

# Ressources et liens

- [Vidéos : tolérances géométriques, lecture du cadre ISO 1101 (YouTube)](https://www.youtube.com/results?search_query=tol%C3%A9rances+g%C3%A9om%C3%A9triques+ISO+1101+cadre+de+tol%C3%A9rance)
- [Vidéos : système de références, mise en position 3-2-1 (YouTube)](https://www.youtube.com/results?search_query=syst%C3%A8me+de+r%C3%A9f%C3%A9rences+tol%C3%A9rancement+g%C3%A9om%C3%A9trique)
- [ISO 1101, spécification géométrique des produits, tolérancement géométrique](https://www.iso.org/fr/standard/66777.html)
- [Wikipédia, tolérance géométrique](https://fr.wikipedia.org/wiki/Tol%C3%A9rance_g%C3%A9om%C3%A9trique)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
