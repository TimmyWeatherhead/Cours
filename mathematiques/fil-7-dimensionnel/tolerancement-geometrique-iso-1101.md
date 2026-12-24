---
id: Timmy-MAT-DIM-TGEO-001
titre: Tolérancement géométrique : les zones de tolérance ISO 1101
niveau: intermediaire
classe: Terminale
filiere: [lycée]
tags: [terminale, ISO 1101, tolérance géométrique, zone de tolérance, références, perpendicularité, coaxialité, position]
metiers: [Conception mécanique et calcul, Méthodes, Qualité]
ordre: 6
resume: Une pièce aux dimensions justes peut être inutilisable si un trou penche ou s'il est mal placé. La norme ISO 1101 fixe alors une zone très fine, dans laquelle l'axe ou la surface doit rester. Une distance ou un angle suffit pour vérifier si la pièce est bonne.
---

> **Fil rouge 7 (du plan à la pièce)** · **Vient de** : [tolérances et cotes limites](tolerances-cotes-limites.md) (Seconde) · [chaînes de cotes](chaine-de-cotes-extremes-rss.md) (Tle) · [produit scalaire](../fil-2-geometrie-vecteurs/produit-scalaire.md) (fil 2) · [trigonométrie dans le triangle](../fil-3-trigonometrie/trigonometrie-triangle.md) (fil 3) · **Sert à** : [état de surface](etat-surface-rugosite.md), [contrôle géométrique sur machine à mesurer tridimensionnelle (MMT)](controle-geometrique-mmt.md) (BUT)

> **Programme officiel** · Programme de spécialité mathématiques de terminale générale (BO spécial n° 8 du 25 juillet 2019) · géométrie dans l'espace : droites et plans, orthogonalité d'une droite et d'un plan, repère orthonormé, distance entre deux points, produit scalaire ; la tangente d'un angle aigu est au programme du cycle 4 · la norme ISO 1101 est un repère technique de l'atelier, hors programme

**À la fin de ce cours, vous saurez :**

- lire un cadre de tolérance : le symbole, la zone et les références (exercice 1) ;
- vérifier la position d'un trou avec une distance (exercices 2 et 5) ;
- passer d'une zone à un angle (exercices 3 et 7) ;
- séparer la taille, la forme et l'orientation d'une face (exercice 4) ;
- distinguer une zone qui glisse d'une zone fixe (exercices 5 et 6).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter, les exercices se font sans elles.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Des cotes justes, une pièce inutilisable

<!-- zone-niveau alignement-alesages : Seconde → Terminale -->
::: niveau Seconde
Un carter de réducteur est la boîte qui porte un arbre en rotation. Il est percé de deux trous cylindriques, les **alésages**, de diamètre Ø 50 H7. Chacun reçoit un **roulement**, la bague à billes dans laquelle tourne l'arbre. Chaque alésage a un **axe** : la droite qui passe par les centres de ses sections rondes.

Sur le dessin en coupe du carter, une vue plane, les deux axes doivent être **une seule et même droite** :

- un vecteur directeur $\vec{u}$ du premier axe et un vecteur directeur $\vec{w}$ du second sont colinéaires (leur déterminant est nul) ;
- les deux axes ont un point commun.

Les deux alésages peuvent avoir le bon diamètre et pourtant des axes qui ne sont pas alignés. L'arbre est alors forcé de fléchir à chaque tour, et les roulements s'usent plus vite.
:::

::: niveau Première
Un carter de réducteur porte deux alésages Ø 50 H7, des trous cylindriques. Chacun reçoit un **roulement**, la bague à billes dans laquelle tourne l'arbre. Chaque alésage a un **axe**, la droite qui passe par les centres de ses sections.

Sur le dessin en coupe, une vue plane, les deux axes doivent être confondus. Leurs vecteurs directeurs $\vec{u}$ et $\vec{w}$ sont alors colinéaires : $\det(\vec{u}, \vec{w}) = 0$. De plus, un point du premier axe vérifie l'équation cartésienne du second.

Les deux alésages peuvent avoir le bon diamètre et pourtant ne pas être alignés. L'arbre fléchit alors à chaque tour, et les roulements s'usent plus vite.
:::

::: niveau Terminale
Un carter de réducteur est la boîte qui porte un arbre en rotation. Il a deux **alésages** Ø 50 H7, des trous cylindriques qui reçoivent chacun un **roulement**, la bague à billes dans laquelle tourne l'arbre. Chaque alésage a un **axe**, la droite qui passe par les centres de ses sections.

Les deux alésages peuvent avoir le bon diamètre et pourtant ne pas être alignés. L'arbre est alors forcé de fléchir à chaque tour, et les roulements s'usent plus vite.
:::

<!-- zone-niveau cote-taille : Seconde → Terminale -->
::: niveau Seconde
La [cote](tolerances-cotes-limites.md) Ø 50 H7 contrôle la **taille**. D'après la norme ISO 286, vue dans le cours sur les tolérances, le diamètre mesuré $m$, en mm, doit appartenir à l'intervalle $[50 ; 50{,}025]$. Cet intervalle a pour centre 50,0125 et pour rayon 0,0125 : la condition s'écrit aussi $|m - 50{,}0125| \leq 0{,}0125$.

Cette condition porte sur **un seul nombre**, le diamètre. Elle ne dit rien de l'**orientation** de l'axe (penche-t-il ?), de sa **position** (est-il au bon endroit ?) ni de la **forme** du trou (est-il bien rond ?).
:::

::: niveau Première
La [cote](tolerances-cotes-limites.md) Ø 50 H7 contrôle la **taille**. Le diamètre mesuré $m$, en mm, appartient à l'intervalle $[50 ; 50{,}025]$, soit $|m - 50{,}0125| \leq 0{,}0125$.

Cette condition porte sur un seul nombre. Elle ne dit rien de l'**orientation** de l'axe (la direction de son vecteur directeur), de sa **position** ou de la **forme** du trou.
:::

::: niveau Terminale
La [cote](tolerances-cotes-limites.md) Ø 50 H7 contrôle la **taille** : le diamètre doit être compris entre 50 et 50,025 mm. Elle ne dit rien de l'**orientation** de l'axe (penche-t-il ?), de sa **position** (est-il au bon endroit ?) ni de la **forme** du trou (est-il bien rond ?).
:::

::: facile
Un carter est une boîte.
Il a 2 trous pour un arbre.
Les 2 trous ont le bon diamètre.
Pourtant, ils peuvent être mal alignés.
Alors l'arbre tourne mal.
Il faut aussi contrôler l'**alignement**.
:::

## Une zone, pas un chiffre

<!-- zone-niveau zone-tolerance : Seconde → Terminale -->
::: niveau Seconde
La norme ISO 1101 ajoute au plan des **tolérances géométriques**. Chacune définit une **zone de tolérance** : un volume dans lequel l'élément réel (un axe, une surface) doit rester tout entier. Deux formes reviennent souvent :

- **un cylindre**, par exemple de diamètre 0,05 mm, donc de rayon 0,025 mm. Vu de dessus, c'est un **disque** : l'ensemble des points dont la distance au centre est inférieure ou égale au rayon ;
- **une tranche** entre deux plans parallèles distants de 0,05 mm, comme une feuille de 0,05 mm d'épaisseur.

Exemple, le perçage de l'exercice 2, dans un repère orthonormé gradué en mm :

- **Zone.** Diamètre 0,1 mm, donc rayon 0,05 mm, centrée sur le point théorique $P(30 ; 20)$.
- **Mesure.** Le trou est en $M(30{,}03 ; 19{,}98)$ ; la distance entre deux points donne $PM = \sqrt{(x_M - x_P)^2 + (y_M - y_P)^2} = \sqrt{0{,}03^2 + (-0{,}02)^2} = \sqrt{0{,}0013} \approx 0{,}036$ mm.
- **Verdict.** Comme $0{,}036 \leq 0{,}05$, le trou est dans la zone.

Un intervalle borne un nombre sur une droite ; le disque borne un point dans le plan.
:::

::: niveau Première
La norme ISO 1101 ajoute au plan des **tolérances géométriques**. Chacune définit une **zone de tolérance**, un volume dans lequel l'élément réel (un axe, une surface) doit rester tout entier. C'est par exemple un cylindre de diamètre 0,05 mm, ou la tranche d'espace entre deux plans parallèles distants de 0,05 mm.

Vu de dessus, le cylindre est un disque de centre $P$. Un point $M$ y est quand la norme du vecteur $\overrightarrow{PM}$ est au plus égale au rayon. Pour le perçage de l'exercice 2, en mm, dans une base orthonormée :

- **Points.** $P(30 ; 20)$ et $M(30{,}03 ; 19{,}98)$, donc $\overrightarrow{PM}(0{,}03 ; -0{,}02)$.
- **Norme.** Pour un vecteur de coordonnées $(X ; Y)$, elle vaut $\sqrt{X^2 + Y^2}$, donc $PM = \sqrt{0{,}03^2 + (-0{,}02)^2} = \sqrt{0{,}0013} \approx 0{,}036$ mm.
- **Verdict.** Le rayon de la zone Ø 0,1 vaut 0,05 mm : le trou est dedans.

La distance d'un point à un plan, utile pour la tranche, sera vue en Terminale, en géométrie dans l'espace.
:::

::: niveau Terminale
La norme ISO 1101 ajoute au plan des **tolérances géométriques**. Chacune définit une **zone de tolérance**, un volume dans lequel l'élément réel (un axe, une surface) doit rester tout entier. C'est par exemple un cylindre de diamètre 0,05 mm, ou l'espace entre deux plans parallèles distants de 0,05 mm.
:::

<!-- zone-niveau references : Seconde → Terminale -->
::: niveau Seconde
La zone est placée par rapport à des **références**, les surfaces qui tiennent la pièce au montage, désignées par des lettres A, B, C. Elles jouent le rôle des axes d'un repère. La position théorique d'un perçage, $(30 ; 20)$ en mm, se mesure depuis deux faces, comme les coordonnées d'un point se lisent sur les axes.

Sur le carter, le cadre ⊥ │ Ø 0,05 │ A demande que l'axe de l'alésage soit **perpendiculaire** à la face d'appui A. Sur la vue en coupe, l'axe et le trait de la face A forment un angle droit.

La zone de diamètre $t = 0{,}05$ mm laisse l'axe pencher très peu. Sur un alésage de longueur $L = 40$ mm, la tangente dans le triangle rectangle donne l'angle $\theta$ permis (calcul détaillé plus bas) :

$$\tan \theta = \frac{t}{L} = \frac{0{,}05}{40} = 0{,}00125$$

La calculatrice, en mode degrés, donne $\theta \approx 0{,}07°$.
:::

::: niveau Première
La zone est placée par rapport à des **références**, les surfaces qui tiennent la pièce au montage, désignées par des lettres A, B, C.

Sur le carter, le cadre ⊥ │ Ø 0,05 │ A demande que l'axe de l'alésage soit perpendiculaire à la face d'appui A.

Sur la vue en coupe, la face A est une droite. Un vecteur directeur $\vec{u}$ de l'axe et un vecteur directeur $\vec{v}$ de cette droite sont orthogonaux : $\vec{u} \cdot \vec{v} = 0$. Le vecteur $\vec{u}$ est donc normal à la droite A. L'orthogonalité d'une droite et d'un plan, dans l'espace, sera vue en Terminale.
:::

::: niveau Terminale
La zone est placée par rapport à des **références**, les surfaces qui tiennent la pièce au montage, désignées par des lettres A, B, C.

Sur le carter, le cadre ⊥ │ Ø 0,05 │ A demande que l'axe de l'alésage soit perpendiculaire à la face d'appui A. L'axe doit rester dans un cylindre de diamètre 0,05 mm, perpendiculaire à A.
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
| tolérance géométrique | exigence de forme, d'orientation, de position ou de battement | alésage perpendiculaire à une face |
| cadre de tolérance | rectangle à cases : symbole, valeur, références | ⊥ │ Ø 0,05 │ A |
| zone de tolérance | volume où l'élément réel doit rester | cylindre de Ø 0,05 mm |
| élément tolérancé | axe ou surface que vise la flèche du cadre | l'axe de l'alésage 1 |
| référence | surface ou axe qui sert de base, marqué d'une lettre | A : face d'appui du carter |
| système de références | références dans l'ordre : primaire, secondaire, tertiaire | A, puis B, puis C |
| position théorique | emplacement exact donné par des cotes encadrées | perçage à (30 ; 20) |

> **À retenir** :
>
> - **Cote.** Elle contrôle la taille.
> - **Tolérance géométrique.** Elle contrôle la forme, l'orientation ou la position.
> - **Valeur du cadre.** C'est la taille d'une zone, placée par rapport à des références qui reproduisent le montage.

::: facile
Un **cadre** est un petit rectangle sur le plan.
La 1re case dit quoi contrôler.
La 2e case donne la taille de la zone.
Les cases suivantes donnent les **références**.
Une référence est une face ou un axe de la pièce.
:::

# Les formules

## Lire un cadre de tolérance

Un cadre se lit de gauche à droite, en trois parties :

- le **symbole** : quelle exigence ;
- la **valeur** : quelle taille de zone, en millimètres ;
- la ou les **références** : par rapport à quoi.

Le signe Ø devant la valeur indique une zone ronde ou cylindrique. Sans Ø, la valeur est une largeur : le plus souvent, celle de l'espace entre deux plans parallèles.

La flèche désigne l'élément tolérancé. Placée dans le prolongement de la ligne de cote du diamètre, elle vise l'**axe**. Placée ailleurs sur le contour, elle vise la **surface**.

**Ce que cela représente.**

- **Données.** Le cadre ⊥ │ Ø 0,05 │ A posé sur un alésage.
- **Méthode.** On lit le symbole, puis la valeur, puis la référence : la zone est un cylindre de diamètre $t = 0{,}05$ mm.
- **Résultat.** L'axe de l'alésage doit rester dans ce cylindre, perpendiculaire à la face A. Son rayon vaut $t / 2 = 0{,}025$ mm.
- **Interprétation.** La flèche prolonge la ligne de cote Ø 50 H7 : elle vise l'axe. Le triangle noir marque la surface de référence.

![Lire un cadre de tolérance ISO 1101 : trois cases, le symbole (⊥, perpendicularité), la valeur (Ø 0,05 : la zone est un cylindre de diamètre 0,05 mm) et la référence (A, la face d'appui marquée par un triangle noir) ; une flèche, dans le prolongement de la ligne de cote Ø 50 H7, relie le cadre à l'élément tolérancé, ici l'axe d'un alésage](img/iso-cadre.svg)

## Les familles de zones

| Symbole | Nom | Famille | Zone de tolérance | Exemple à l'atelier |
|---|---|---|---|---|
| ⏤ | rectitude | forme | cylindre de Ø $t$ (pour un axe) | axe d'un arbre long |
| ⏥ | planéité | forme | deux plans distants de $t$ | plan d'appui du carter |
| ○ | circularité | forme | couronne de largeur $t$ dans chaque section | section de l'arbre |
| ∥ | parallélisme | orientation | deux plans distants de $t$, parallèles à la référence | glissière parallèle au banc |
| ⊥ | perpendicularité | orientation | cylindre de Ø $t$ perpendiculaire à la référence | alésage perpendiculaire à la face d'appui |
| ⌖ | position | position | cylindre de Ø $t$ centré sur la position théorique | perçage d'une bride |
| ◎ | coaxialité | position | cylindre de Ø $t$ centré sur l'axe de référence | deux alésages d'un carter |
| ↗ | battement | battement | écart lu au comparateur pendant un tour, au plus $t$ | broche de tour |

Les trois premières familles se distinguent par la liberté laissée à la zone :

- **Forme.** Pas de référence : la zone se place au mieux.
- **Orientation.** Sa direction est fixée, mais elle peut glisser.
- **Position.** Sa direction et son emplacement sont fixés.

Le **battement** se contrôle en faisant tourner la pièce autour d'un axe de référence.

**Sur le schéma.**

- **Forme.** À gauche, une surface ondulée tient entre deux plans distants de $t$, placés où l'on veut.
- **Orientation.** Au milieu, les deux plans doivent en plus être parallèles à la face A.
- **Position.** À droite, la zone est un disque, un cylindre vu de dessus. Son centre est à la cote $x$ de la face B et à la cote $y$ de la face A.
- **Interprétation.** Plus la famille est exigeante, moins la zone a de liberté pour se placer.

![Trois familles de tolérances géométriques et leurs zones : forme (planéité, une surface entre deux plans parallèles distants de t, sans référence) ; orientation (parallélisme, deux plans parallèles à la référence A) ; position (un cylindre de diamètre t centré sur la position théorique, repérée depuis A et B)](img/iso-familles.svg)

## Contrôler une position

Vue de dessus, une zone de position Ø $t$ est un disque. L'écart $r$ entre le point réel et le point théorique est leur distance dans un repère orthonormé :

$$r = \sqrt{(x - x_0)^2 + (y - y_0)^2}$$

Il ne doit pas dépasser le **rayon** de la zone :

$$r \leq \frac{t}{2}$$

- $(x_0 \,; y_0)$ : la position théorique, donnée par le plan ;
- $(x \,; y)$ : le point réel, mesuré sur l'axe du trou ;
- $t$ : le diamètre de la zone.

Par exemple, avec des écarts de 0,03 mm et 0,04 mm, on trouve $r = 0{,}05$ mm. Une zone Ø 0,1, de rayon 0,05 mm, accepte ce trou, tout juste.

::: demonstration La condition de position

**Données.** Une zone cylindrique de diamètre $t$, dont l'axe passe par le point théorique $P(x_0 \,; y_0)$. L'axe réel coupe la vue de dessus en $M(x \,; y)$. Le repère est orthonormé.

**On cherche.** La condition pour que $M$ soit dans la zone.

**Raisonnement.** Démonstration directe : on calcule la distance $PM$ avec le théorème de [Pythagore](../fil-2-geometrie-vecteurs/pythagore-controle-equerre.md), puis on la compare au rayon.

**Étape 1, la distance.** On va de $P$ à $M$ en suivant les deux axes. Ces deux déplacements sont perpendiculaires : $PM$ est l'hypoténuse d'un triangle rectangle, de côtés $|x - x_0|$ et $|y - y_0|$.

:::: calcul La distance PM
- [3] Le théorème de Pythagore donne :

  $$PM^2 = |x - x_0|^2 + |y - y_0|^2$$

- [4] Le carré d'un nombre et celui de sa valeur absolue sont égaux :

  $$PM^2 = (x - x_0)^2 + (y - y_0)^2$$

- [1] Une distance est positive, on prend la racine carrée :

  $$PM = \sqrt{(x - x_0)^2 + (y - y_0)^2}$$

::::

**Étape 2, la zone.** Un disque est l'ensemble des points dont la distance au centre est au plus égale au rayon. Ici, le rayon est la moitié du diamètre $t$.

**Conclusion.** Le point $M$ est dans la zone quand $r = PM$ ne dépasse pas $t / 2$, en millimètres. La pièce est bonne si tous les points de l'axe vérifient cette condition.

**Source.** [Jean-Philippe Préaux, *Géométrie du plan et de l'espace*, cours de classe préparatoire, site d'Aix-Marseille Université, partie « Norme et distance »](https://www.i2m.univ-amu.fr/perso/jean-philippe.preaux/PDFbcpst/Beamer_Geometrie_VS.pdf) pour la distance. [Ministère de l'Éducation nationale, *Exploitation du concept G.P.S. et de la normalisation pour la spécification géométrique des produits*, 1999, livret 1](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/techniques/3787/3787-tolerancement-gps.pdf) pour la comparaison avec la moitié du diamètre.

:::

**Ce que cela représente.**

- **Données.** Le perçage de l'exercice 2 : $(x_0 \,; y_0) = (30 \,; 20)$, trou mesuré en $(30{,}03 \,; 19{,}98)$, zone Ø 0,1.
- **Méthode.** On calcule la distance : $r = \sqrt{0{,}03^2 + (-0{,}02)^2} \approx 0{,}036$ mm.
- **Résultat.** $r \leq t / 2$, car $0{,}036 \leq 0{,}05$.
- **Interprétation.** Une seule distance remplace deux contrôles séparés sur $x$ et $y$.

## Les références

Les références se donnent dans l'ordre du montage. Pour trois faces planes, perpendiculaires entre elles :

- **Primaire, A.** La pièce s'appuie dessus : 3 points de contact.
- **Secondaire, B.** Elle oriente la pièce : 2 points.
- **Tertiaire, C.** Elle bloque le dernier glissement : 1 point.

Avec ces 6 points, la pièce maintenue contre ses appuis ne peut plus bouger, comme dans son montage réel. Le contrôle reprend le même système.

**Ce que cela représente.**

- **Données.** Trois faces de référence A, B et C.
- **Méthode.** On compte les points de contact : $3 + 2 + 1 = 6$, autant que les mouvements possibles d'un solide.
- **Résultat.** Les 6 mouvements sont bloqués : 3 translations et 3 rotations, $3 + 3 = 6$.
- **Interprétation.** Changer l'ordre des références change la façon de poser la pièce, donc la zone et parfois le verdict.

![Système de références : la pièce posée sur la face A touche trois points (appui), contre la face B deux points (orientation, l'un derrière l'autre sur la vue de face), contre la face C un point (blocage en translation) ; les six points fixent la pièce comme au montage réel](img/iso-refs.svg)

## De la zone à l'angle

Un axe droit de longueur $L$ penche d'un angle $\theta$ par rapport à la direction parfaite. Vu de dessus, ses deux bouts sont écartés de $e$ :

$$\tan \theta = \frac{e}{L}$$

Dans une zone de perpendicularité Ø $t$, l'écart $e$ ne dépasse pas $t$. L'axe le plus incliné va d'un bord du cylindre, en bas, au bord opposé, en haut :

$$\tan \theta = \frac{t}{L}$$

- $e$ : l'écart entre les deux bouts de l'axe, vus de dessus ;
- $L$ : la longueur de l'alésage ;
- $t$ : le diamètre de la zone.

Par exemple, pour $t = 0{,}1$ mm et $L = 100$ mm, la tangente vaut 0,001 et l'angle environ 0,057°.

::: demonstration De la zone à l'angle

**Données.** Une zone cylindrique de diamètre $t$ et de hauteur $L$, perpendiculaire à la face A. Un axe droit la traverse, d'un bout $M$ en bas à un bout $N$ en haut.

**On cherche.** L'inclinaison $\theta$ de cet axe, et la plus grande possible.

**Raisonnement.** Démonstration directe : on borne l'écart $e$ vu de dessus, puis on utilise la [tangente](../fil-3-trigonometrie/trigonometrie-triangle.md) dans un triangle rectangle.

**Étape 1, l'écart.** Vus de dessus, les deux bouts sont dans un même disque de centre $O$ et de rayon $t / 2$. Le chemin direct de $M$ à $N$ n'est pas plus long que le détour par $O$ :

$$e = MN \leq MO + ON \leq \frac{t}{2} + \frac{t}{2} = t$$

L'égalité $e = t$ est atteinte quand $M$ et $N$ sont aux deux bouts d'un diamètre.

**Étape 2, l'angle.** L'axe, la direction parfaite et l'écart $e$ forment un triangle rectangle. Le côté opposé à $\theta$ est $e$, le côté adjacent est $L$.

:::: calcul La tangente de l'inclinaison
- [3] Côté opposé divisé par côté adjacent :

  $$\tan \theta = \frac{e}{L}$$

- [4] On divise l'inégalité $e \leq t$ par $L$, qui est positif :

  $$\frac{e}{L} \leq \frac{t}{L}$$

- [1] La tangente augmente avec l'angle aigu ; l'axe le plus incliné vérifie donc :

  $$\tan \theta = \frac{t}{L}$$

::::

**Étape 3, dans l'autre sens.** Si $e$ ne dépasse pas $t$, on fait glisser la zone pour la centrer sur le milieu de $[MN]$. Chaque bout est alors à $e / 2$ du centre, donc dans la zone.

**Conclusion.** L'axe respecte la perpendicularité quand $e$ ne dépasse pas $t$, en millimètres. Son inclinaison, en degrés, est alors au plus l'angle dont la tangente vaut $t / L$.

**Source.** [Préparation au concours de professeur (CAPES), *Leçon 9, Trigonométrie : applications, démonstrations*, université Lyon 1](http://math.univ-lyon1.fr/homes-www/borrelli/Espace_etudiant/Pdf_Capes/L9_DEMO_Trigo_Applications.pdf) pour la tangente. [Ministère de l'Éducation nationale, *Exploitation du concept G.P.S. et de la normalisation pour la spécification géométrique des produits*, 1999, livret 1](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/techniques/3787/3787-tolerancement-gps.pdf) pour la zone de perpendicularité.

:::

**Ce que cela représente.**

- **Données.** $t = 0{,}05$ mm et $L = 40$ mm.
- **Méthode.** Dans le triangle rectangle de côtés $t$ et $L$ : $\tan \theta = t / L$.
- **Résultat.** $\tan \theta = 0{,}00125$, donc $\theta \approx 0{,}07°$.
- **Interprétation.** Le cylindre vert est dessiné des centaines de fois plus large qu'en réalité. L'angle est invisible à l'œil, mais il se mesure.

![Zone de perpendicularité, très agrandie : un cylindre de diamètre t = 0,05 mm et de hauteur L, l'axe perpendiculaire à la face A ; l'axe réel de l'alésage doit y tenir ; son inclinaison maximale θ vérifie tan θ = t / L ; pour L = 40 mm, θ ≈ 0,07°](img/iso-zone.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $t$ | valeur de la zone (diamètre si Ø, sinon largeur) | 0,05 mm |
| $L$ | longueur de l'élément tolérancé | alésage de 40 mm |
| $e$ | écart entre les deux bouts de l'axe, vus de dessus | 0,03 mm |
| $\theta$ | inclinaison de l'axe | ≈ 0,07° au plus, pour Ø 0,05 sur 40 mm |
| $(x_0 \,; y_0)$ | position théorique | perçage à (30 ; 20) |
| $(x \,; y)$ | point réel, mesuré | (30,03 ; 19,98) |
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

La [cote limite](tolerances-cotes-limites.md) bornait une taille sur une droite ; la zone ISO 1101 borne un axe ou une surface dans l'espace.

La perpendicularité parfaite est celle du [produit scalaire](../fil-2-geometrie-vecteurs/produit-scalaire.md). Un vecteur $\vec{u}$ porté par l'axe est orthogonal à tout vecteur $\vec{v}$ du plan A : $\vec{u} \cdot \vec{v} = 0$. Pour des vecteurs de longueur 1, la tolérance dit de combien ce produit peut s'écarter de zéro ; c'est l'exercice 3.

La suite du fil change d'échelle, puis de moyen de mesure :

- **Plus petit.** L'[état de surface](etat-surface-rugosite.md) étudie les stries laissées par l'usinage.
- **Avec une machine.** Le [contrôle géométrique sur MMT](controle-geometrique-mmt.md) reconstruit l'axe réel à partir de points palpés, puis le compare à la zone.

# Exemple travaillé

**Lire le plan du carter.** Les deux alésages Ø 50 H7 du carter ont chacun une longueur de 40 mm. Le plan porte deux cadres :

- **Alésage 1.** ⊥ │ Ø 0,05 │ A ;
- **Alésage 2.** ◎ │ Ø 0,08 │ B, où la référence B est l'axe de l'alésage 1.

Que demande ce plan ?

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

**Étape 4, la coaxialité.** L'axe réel de l'alésage 2 doit rester dans un cylindre de diamètre 0,08 mm dont l'axe est B. Ce cylindre ne peut pas bouger. En tout point, l'axe réel est donc à $0{,}08 / 2 = 0{,}04$ mm de B au plus.

**Étape 5, pourquoi deux cadres.** L'arbre traverse les deux roulements. Si les axes des alésages sont décalés, l'arbre doit fléchir pour passer et charge les roulements.

Les valeurs se choisissent d'après la fonction : ici, le défaut d'alignement que les roulements acceptent. Celles de ce plan sont des valeurs d'exemple.

![Exemple : le carter de réducteur en coupe ; deux alésages Ø 50 H7 ; l'alésage 1 porte le cadre perpendicularité Ø 0,05 par rapport à la face A ; son axe devient la référence B ; l'alésage 2 porte le cadre coaxialité Ø 0,08 par rapport à B ; chaque flèche prolonge la ligne de cote de l'alésage](img/iso-graphe-ex.svg)

**Sur le graphe.**

- **Coupe.** Les deux parois sont hachurées, les deux alésages en orange.
- **Face A.** Le triangle noir à gauche la marque.
- **Cadres.** Chaque flèche prolonge une ligne de cote : elle vise un axe. Le triangle accroché sous le premier cadre fait de l'axe 1 la référence B.
- **Interprétation.** Les deux exigences s'enchaînent : A oriente l'alésage 1, qui sert à son tour à placer l'alésage 2.

# Pièges classiques

> **Piège classique** : croire qu'une cote juste suffit.
>
> - **Copie fautive.** « Le micromètre donne le même diamètre dans toutes les directions, donc l'arbre est rond. »
> - **Diagnostic.** Une section à trois lobes peut avoir la même largeur partout, mesurée entre deux touches, sans être ronde.
> - **Correction.** On contrôle la circularité à part ; le cours sur la [MMT](mmt-incertitude-mesure.md) montre comment voir ce défaut.

> **Piège n°2** : prendre les références dans le désordre.
>
> - **Copie fautive.** « Le cadre dit A │ B │ C. Je pose la pièce d'abord sur B, plus facile à atteindre. »
> - **Diagnostic.** La référence primaire est la première citée : elle a les 3 points d'appui.
> - **Correction.** On pose sur A, on oriente sur B, on bloque sur C. Un autre ordre peut changer le verdict.

> **Piège n°3** : confondre diamètre et rayon.
>
> - **Copie fautive.** « ◎ │ Ø 0,08 │ B, et l'axe passe à 0,06 mm de B. C'est moins que 0,08, donc la pièce est bonne. »
> - **Diagnostic.** 0,08 mm est le diamètre du cylindre. L'écart à l'axe se compare au rayon.
> - **Correction.** Le rayon vaut 0,04 mm : la pièce est refusée.

> **Piège n°4** : traiter une zone qui glisse comme une zone fixe.
>
> - **Copie fautive.** « ⊥ │ Ø 0,05 │ A. Les deux bouts sont à 0,03 mm du centre théorique, du même côté : pièce refusée. »
> - **Diagnostic.** La zone n'est pas fixée : elle peut glisser.
> - **Correction.** L'écart $e$ entre les deux bouts est nul : l'axe ne penche pas, la pièce est bonne.

> **Piège n°5** : contrôler $x$ et $y$ séparément.
>
> - **Copie fautive.** « ⌖ │ Ø 0,1. Les écarts en $x$ et en $y$ valent 0,045 mm, sous 0,05 : le trou est bon. »
> - **Diagnostic.** La zone est ronde : les coins du carré sont hors du disque.
> - **Correction.** La distance vaut environ 0,064 mm, plus que 0,05 : le trou est refusé.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Lire trois cadres

**Difficulté : 1/5**

**Énoncé.** Un plan porte trois cadres de tolérance :

- **Cadre 1.** ⏥ │ 0,03 sur la face supérieure ;
- **Cadre 2.** ∥ │ 0,02 │ A sur la même face ;
- **Cadre 3.** ⌖ │ Ø 0,1 │ A │ B sur un perçage. Ici, A et B sont deux faces perpendiculaires entre elles, toutes deux parallèles à l'axe du perçage.

Pour chaque cadre, donner l'exigence, sa famille, la forme et la taille de la zone, et ses références.

**Solution**

1. **Planéité** (forme) : la face doit tenir entre deux plans distants de 0,03 mm, placés au mieux, sans référence.
2. **Parallélisme** (orientation) : la face doit tenir entre deux plans distants de 0,02 mm, parallèles à A ; la zone peut glisser en hauteur.
3. **Position** : l'axe du perçage doit tenir dans un cylindre de diamètre 0,1 mm, donc de rayon 0,05 mm. Ce cylindre est centré sur la position théorique, repérée depuis A puis B.

::: demonstration

**Données.** Trois cadres : ⏥ │ 0,03 ; ∥ │ 0,02 │ A ; ⌖ │ Ø 0,1 │ A │ B.

**On cherche.** Le sens de chaque cadre et la zone qu'il définit.

**Raisonnement.** Démonstration directe : on lit chaque cadre de gauche à droite, symbole puis valeur puis références, et on applique le tableau des familles.

**Étape 1, le symbole.** ⏥ est la planéité (forme), ∥ le parallélisme (orientation), ⌖ la position.

**Étape 2, la valeur.** Sans Ø, la valeur $t$ est la largeur entre deux plans : 0,03 et 0,02 mm. Avec Ø, $t$ est le diamètre d'un cylindre, et le rayon $R$ en est la moitié :

$$R = \frac{t}{2} = \frac{0{,}1}{2} = 0{,}05 \text{ mm}$$

**Étape 3, les références.** Le cadre 1 n'en a pas : la zone se place au mieux. Le cadre 2 a A : la zone est parallèle à A. Le cadre 3 a A puis B : on pose la pièce sur A, on l'oriente sur B, puis la zone est fixée.

**Conclusion.** Planéité : deux plans à 0,03 mm, libres. Parallélisme : deux plans à 0,02 mm, parallèles à A. Position : cylindre de rayon 0,05 mm, centré sur le point théorique repéré depuis A et B.

:::

```python run
FRAMES = [
    ("⏥", 0.03, False, ()),
    ("∥", 0.02, False, ("A",)),
    ("⌖", 0.1, True, ("A", "B")),
]
NAMES = {
    "⏥": ("planéité", "forme"),
    "∥": ("parallélisme", "orientation"),
    "⌖": ("position", "position"),
}

for symbol, value, is_diameter, refs in FRAMES:
    name, family = NAMES[symbol]
    if is_diameter:
        zone = f"cylindre de Ø {value:g}, rayon {value / 2:g}"
    else:
        zone = f"deux plans distants de {value:g}"
    if not refs:
        where = "sans référence"
    else:
        word = "référence " if len(refs) == 1 else "références "
        where = word + ", ".join(refs)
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

Une bride porte un perçage avec le cadre ⌖ │ Ø 0,1 │ A │ B. Les références A et B sont deux côtés de la bride, perpendiculaires entre eux et parallèles à l'axe du perçage. La position théorique est $(30 \,; 20)$ en mm : 30 mm depuis B, 20 mm depuis A.

On suppose que l'axe de chaque trou ne penche pas : un seul point suffit pour le contrôler.

1. Décrire la zone de tolérance.
2. Le trou 1 est mesuré en $(30{,}03 \,; 19{,}98)$. Est-il conforme ?
3. Le trou 2 est mesuré en $(30{,}045 \,; 20{,}045)$. Chaque coordonnée est à moins de 0,05 du théorique. Est-il conforme ?

**Solution**

1. L'axe réel du perçage doit rester dans un cylindre de diamètre 0,1 mm, centré sur le point $(30 \,; 20)$ et parallèle aux faces A et B. Vu de dessus, c'est un disque de rayon 0,05 mm.
2. Le trou 1 est à $r_1 \approx 0{,}036$ mm du point théorique : il est conforme.
3. Le trou 2 est à $r_2 \approx 0{,}064$ mm : il n'est pas conforme. Une tolérance carrée de ± 0,05 sur chaque cote l'accepterait, mais la zone ronde le refuse. Sa limite, le rayon 0,05 mm, est la même dans toutes les directions.

::: demonstration

**Données.** Repère orthonormé gradué en mm ; zone de Ø 0,1 centrée en $(x_0 \,; y_0) = (30 \,; 20)$ ; trous mesurés en $(x_1 \,; y_1) = (30{,}03 \,; 19{,}98)$ et $(x_2 \,; y_2) = (30{,}045 \,; 20{,}045)$.

**On cherche.** Si chaque trou est dans la zone.

**Raisonnement.** Raisonnement par disjonction de cas : pour chaque trou, on calcule la distance au centre et on la compare au rayon.

Un trou mesuré en $(x \,; y)$ est dans la zone quand sa distance au centre ne dépasse pas le rayon :

$$r = \sqrt{(x - x_0)^2 + (y - y_0)^2} \leq \frac{t}{2}$$

Le rayon vaut $t / 2 = 0{,}1 / 2 = 0{,}05$ mm.

**Cas du trou 1.** Les écarts sont $30{,}03 - 30 = 0{,}03$ et $19{,}98 - 20 = -0{,}02$ :

$$r_1 = \sqrt{0{,}03^2 + (-0{,}02)^2} = \sqrt{0{,}0013} \approx 0{,}036$$

Cette distance est sous 0,05 : le trou est dans la zone.

**Cas du trou 2.** Les deux écarts valent 0,045 :

$$r_2 = \sqrt{0{,}045^2 + 0{,}045^2} = 0{,}045\sqrt{2} \approx 0{,}064$$

Cette distance dépasse 0,05 : le trou est hors de la zone.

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
    text = f"{distance:.3f}".replace(".", ",")
    print(f"{name} : r ≈ {text} mm -> {verdict}")
```

![Exercice 2 : zone de position d'un perçage en vue de dessus, très agrandie ; position théorique (30 ; 20) ; zone ronde de Ø 0,1 ; le trou mesuré en (30,03 ; 19,98) est à ≈ 0,036 mm du centre : dedans ; le trou en (30,045 ; 20,045) est dans le carré ± 0,05 mais à ≈ 0,064 mm du centre : hors de la zone ronde](img/iso-graphe-ex1.svg)

**Sur le graphe.**

- **Disque vert.** La zone ronde de Ø 0,1.
- **Carré orange en tirets.** Une tolérance ± 0,05 sur chaque cote.
- **Points.** Le vert tombe dans le disque ; le rouge est dans un coin du carré, mais hors du disque.
- **Interprétation.** Les coins du carré sont à $0{,}05\sqrt{2} \approx 0{,}071$ mm du centre : la zone carrée laisserait passer des trous trop loin.

## Exercice 3 — De la zone à l'angle

**Difficulté : 3/5**

Un alésage de longueur 60 mm porte le cadre ⊥ │ 0,04 │ A. Il n'y a pas de signe Ø : la zone est l'espace entre deux plans perpendiculaires à A, distants de 0,04 mm. On étudie l'axe dans le sens de cette largeur, sur une vue plane.

1. Quelle inclinaison maximale, en degrés, cela permet-il dans ce sens ?
2. Traduire la condition avec un produit scalaire.

**Solution**

1. L'inclinaison maximale vaut environ 0,038°.
2. On prend deux vecteurs unitaires, de longueur 1 : $\vec{u}$ porté par l'axe réel, et $\vec{v}$ dans le plan A, dans le sens de la largeur. L'axe est conforme si $|\vec{u} \cdot \vec{v}| \leq \sin \theta$, soit au plus $6{,}66 \times 10^{-4}$.

Pour un angle aussi petit, le sinus et la tangente sont égaux à $10^{-9}$ près.

::: demonstration

**Données.** Longueur $L = 60$ mm ; zone de largeur $t = 0{,}04$ mm, perpendiculaire à A. L'axe est droit et reste dans le plan de la vue.

**On cherche.** L'inclinaison maximale $\theta$, puis la condition sur $\vec{u} \cdot \vec{v}$.

**Raisonnement.** Démonstration directe : un triangle rectangle donne l'angle, puis le produit scalaire de deux vecteurs unitaires donne la condition.

:::: calcul L'angle, puis le produit scalaire
- [3] L'axe le plus incliné va d'un bord de la zone, en bas, au bord opposé, en haut. Dans ce triangle rectangle :

  $$\tan \theta = \frac{t}{L}$$

- [4] L'angle entre $\vec{u}$ et $\vec{v}$ vaut alors $90° - \theta$. Le produit scalaire de deux vecteurs unitaires est le cosinus de leur angle :

  $$\vec{u} \cdot \vec{v} = \cos(90° - \theta)$$

- [3] Le cosinus de $90° - \theta$ est le sinus de $\theta$ :

  $$\vec{u} \cdot \vec{v} = \sin \theta$$

- [4] Un axe moins incliné donne un produit scalaire plus petit en valeur absolue, car le sinus augmente entre 0° et 90°.
- [2] On remplace par les valeurs :

  $$\tan \theta = \frac{0{,}04}{60} \approx 6{,}67 \times 10^{-4}$$

- [1] La calculatrice, en mode degrés, donne $\theta \approx 0{,}038°$ et $\sin \theta \approx 6{,}67 \times 10^{-4}$.

::::

La limite est un maximum : on l'arrondit vers le bas, à $6{,}66 \times 10^{-4}$. On calcule le sinus avec l'angle gardé dans la calculatrice, pas avec 0,038°.

**Conclusion.** L'inclinaison maximale vaut environ 0,038°. L'axe est conforme si $|\vec{u} \cdot \vec{v}|$ ne dépasse pas $6{,}66 \times 10^{-4}$, un nombre sans unité.

:::

```python run
from math import atan, degrees, sin, tan

ZONE_WIDTH = 0.04  # t, mm
BORE_LENGTH = 60  # L, mm

tan_theta = ZONE_WIDTH / BORE_LENGTH
theta = atan(tan_theta)
gap = tan(theta) - sin(theta)


def scientific(value, digits):
    return f"{value:.{digits}e}".replace(".", ",")


print(f"tan θ ≈ {scientific(tan_theta, 2)}")
print(f"θ ≈ {degrees(theta):.3f}°".replace(".", ","))
print(f"sin θ ≈ {scientific(sin(theta), 2)}")
print(f"tan θ − sin θ ≈ {scientific(gap, 1)}")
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
2. **Le parallélisme.** $20{,}031 - 20{,}009 = 0{,}022$ mm. Deux plans parallèles à A et distants de 0,02 ne peuvent pas contenir ces cinq points : le parallélisme n'est **pas** respecté.
3. **La planéité.** Une bande de 0,022 mm, parallèle à A, contient déjà les cinq points. C'est moins que 0,03 : pour ces points, la planéité est respectée. Entre eux, on ne sait rien ; un vrai contrôle palpe plus de points.

**Remarque sur le plan.** Une face qui tient dans la zone de parallélisme de 0,02 mm a une planéité d'au plus 0,02 mm. Le cadre ⏥ │ 0,03 n'ajoute donc rien. Un cadre de forme est utile s'il est plus serré que le cadre d'orientation.

::: demonstration

**Données.** Hauteurs depuis A : 20,012 ; 20,031 ; 20,018 ; 20,026 ; 20,009 ; cote $20 \pm 0{,}05$ ; parallélisme 0,02 à A ; planéité 0,03.

**On cherche.** Le verdict pour la cote, le parallélisme et la planéité.

**Raisonnement.** Raisonnement par disjonction de cas : on traite chaque exigence avec sa propre zone. Celle du parallélisme ne peut que glisser en hauteur ; celle de la planéité peut aussi s'incliner.

On note $h_{\text{min}}$ et $h_{\text{max}}$ la plus petite et la plus grande hauteur, $E$ leur écart et $t$ la largeur d'une zone. Une bande parallèle à A contient tous les points quand :

$$E = h_{\text{max}} - h_{\text{min}} \leq t$$

**Étape 1, la cote.** Chaque hauteur $h$ est entre les deux cotes limites :

$$19{,}95 \leq 20{,}009 \leq h \leq 20{,}031 \leq 20{,}05$$

**Étape 2, le parallélisme.** On remplace, avec $t = 0{,}02$ :

$$20{,}031 - 20{,}009 = 0{,}022 > 0{,}02$$

**Étape 3, la planéité.** La bande parallèle à A, de largeur 0,022, contient tous les points. La zone de planéité peut prendre cette position. Le défaut de planéité est donc au plus 0,022 mm, sous les 0,03 mm permis.

**Conclusion.** La cote et la planéité sont respectées aux points mesurés, mais pas le parallélisme : 0,022 mm pour 0,02 mm permis. La pièce est refusée.

:::

```python run
HEIGHTS = [20.012, 20.031, 20.018, 20.026, 20.009]  # mm, from A
NOMINAL, RADIUS = 20.0, 0.05
PARALLELISM = 0.02
FLATNESS = 0.03
ROUNDING = 6

size_ok = all(abs(h - NOMINAL) <= RADIUS for h in HEIGHTS)
spread = round(max(HEIGHTS) - min(HEIGHTS), ROUNDING)
size_text = "respectée" if size_ok else "non respectée"
parallel_text = "respecté" if spread <= PARALLELISM else "non respecté"
flat_text = "respectée" if spread <= FLATNESS else "à mesurer plus finement"
print(f"cote 20 ± 0,05 : {size_text}")
print(f"écart des hauteurs : {spread:.3f} mm".replace(".", ","))
print(f"parallélisme 0,02 : {parallel_text}")
print(f"planéité 0,03 : {flat_text}")
```

![Exercice 4 : hauteurs de la face mesurées depuis A : 20,012 ; 20,031 ; 20,018 ; 20,026 ; 20,009 ; écart total 20,031 − 20,009 = 0,022 mm ; une bande parallèle à A de largeur 0,02 ne peut pas tout contenir](img/iso-face.svg)

**Sur le graphe.**

- **Ligne bleue.** Elle relie les hauteurs relevées ; les écarts sont très agrandis. Elle monte et descend : la face ondule, plus qu'elle ne penche.
- **Tirets rouges.** Une bande parallèle à A de 0,02 mm, posée sur le point le plus bas : le point à 20,031 en sort.
- **Interprétation.** Une cote juste en chaque point ne garantit ni la forme ni l'orientation : chaque cadre se contrôle avec sa propre zone.

## Exercice 5 — L'axe d'un alésage mesuré en deux points

**Difficulté : 4/5**

**Énoncé.** Un alésage de longueur 50 mm porte les cadres ⊥ │ Ø 0,05 │ A et ⌖ │ Ø 0,05 │ A │ B │ C. A est la face d'appui, perpendiculaire à l'axe théorique ; les côtés B et C fixent sa position.

La machine à mesurer donne le centre de l'alésage à ses deux bouts, en mm. L'origine du repère est sur l'axe théorique :

- **En bas.** $(0{,}010 \,;\, -0{,}005)$ ;
- **En haut.** $(-0{,}012 \,;\, 0{,}016)$.

On suppose que l'axe est droit entre ces deux centres.

1. Calculer l'écart entre les deux centres, vu de dessus. La perpendicularité est-elle respectée ?
2. Calculer la distance de chaque centre à l'axe théorique. La position est-elle respectée ?
3. Calculer l'inclinaison $\theta$ de l'axe réel.

**Solution**

1. **La perpendicularité.** $\sqrt{0{,}022^2 + 0{,}021^2} \approx 0{,}0304$ mm. La zone de perpendicularité, qui peut glisser, est un cylindre de diamètre 0,05 : l'axe y tient, car $0{,}0304 \leq 0{,}05$.
2. **La position.** En bas, $\sqrt{0{,}010^2 + 0{,}005^2} \approx 0{,}011$ mm ; en haut, $\sqrt{0{,}012^2 + 0{,}016^2} = 0{,}020$ mm. Les deux sont sous le rayon 0,025 : la position est respectée. Entre les deux bouts, l'axe droit reste aussi dans le cylindre.
3. **L'inclinaison.** $\tan \theta = 0{,}0304 / 50 \approx 0{,}000608$, donc $\theta \approx 0{,}035°$.

::: demonstration

**Données.** Longueur 50 mm ; centres bas $(0{,}010 \,;\, -0{,}005)$ et haut $(-0{,}012 \,;\, 0{,}016)$ ; zones de diamètre 0,05.

**On cherche.** Le verdict pour la perpendicularité et la position, puis l'angle de l'axe.

**Raisonnement.** Démonstration directe : une distance donne chaque écart. On la compare au diamètre pour la zone qui glisse, et au rayon pour la zone fixe.

On note $(x_1 \,; y_1)$ le centre bas, $(x_2 \,; y_2)$ le centre haut, $L$ la longueur et $t$ le diamètre d'une zone.

:::: calcul Les formules, avec les symboles
- [3] L'écart entre les deux centres, vus de dessus :

  $$e = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$

- [4] La zone de perpendicularité peut glisser : la condition est $e \leq t$.
- [3] La distance d'un centre $(x \,; y)$ à l'axe théorique, qui passe par l'origine :

  $$r = \sqrt{x^2 + y^2}$$

- [4] La zone de position est fixe : la condition est $r \leq t / 2$ pour chaque centre.
- [1] L'inclinaison vérifie :

  $$\tan \theta = \frac{e}{L}$$

::::

**Étape 1, la perpendicularité.** Les différences valent $-0{,}012 - 0{,}010 = -0{,}022$ et $0{,}016 - (-0{,}005) = 0{,}021$ :

$$\sqrt{0{,}022^2 + 0{,}021^2} = \sqrt{0{,}000925} \approx 0{,}0304$$

Cet écart est sous le diamètre 0,05.

**Étape 2, la position.** En bas, puis en haut :

$$\sqrt{0{,}010^2 + 0{,}005^2} \approx 0{,}011 \qquad \sqrt{0{,}012^2 + 0{,}016^2} = 0{,}020$$

Les deux distances sont sous le rayon 0,025.

**Étape 3, l'angle.** On divise 0,0304 par 50 : la tangente vaut environ 0,000608, et la calculatrice donne 0,035°.

**Conclusion.** L'axe est incliné d'environ 0,035°. Il respecte la perpendicularité (0,0304 mm pour 0,05 mm permis) et la position (0,011 et 0,020 mm pour 0,025 mm permis).

:::

```python run
from math import atan, degrees, hypot

LENGTH = 50.0              # mm
ZONE = 0.05                # diameter of both zones, mm
BOTTOM = (0.010, -0.005)   # lower centre, mm
TOP = (-0.012, 0.016)      # upper centre, mm


def show(text):
    print(text.replace(".", ","))


shift = hypot(TOP[0] - BOTTOM[0], TOP[1] - BOTTOM[1])
verdict = "bonne" if shift <= ZONE else "mauvaise"
show(f"écart haut − bas : {shift:.4f} mm, perpendicularité {verdict}")
radii = [hypot(*BOTTOM), hypot(*TOP)]
verdict = "bonne" if max(radii) <= ZONE / 2 else "mauvaise"
show(f"rayons : {radii[0]:.3f} et {radii[1]:.3f} mm, position {verdict}")
tangent = shift / LENGTH
show(f"tan θ ≈ {tangent:.6f}, θ ≈ {degrees(atan(tangent)):.3f}°")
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

- vus dans la direction perpendiculaire à A, les deux bouts de l'axe de l'alésage 1 sont écartés de 0,03 mm ;
- l'axe de l'alésage 2 passe, au pire, à 0,06 mm de l'axe B.

1. Chaque exigence est-elle respectée ?
2. Que faire si l'alésage 2 n'est pas conforme ?

![Exercice 6 : le carter monté ; l'arbre tourne dans deux roulements logés dans les alésages Ø 50 H7 ; si les axes des alésages ne sont pas alignés, l'arbre est forcé de fléchir et charge les roulements ; les deux cadres du plan : perpendicularité Ø 0,05 par rapport à A, coaxialité Ø 0,08 par rapport à B](img/iso-monte.svg)

**Solution**

1. L'alésage 1 est conforme : son axe, incliné de $\theta \approx 0{,}043°$, tient dans la zone de perpendicularité. L'alésage 2 n'est pas conforme : son axe est à 0,06 mm de B, plus que le rayon 0,04 mm. Comparer 0,06 à 0,08 serait l'erreur du piège n°3.
2. L'alésage 2 est déjà à son diamètre final. Déplacer son axe obligerait à enlever de la matière, et le trou dépasserait Ø 50 H7. On ne peut donc pas le corriger directement :
   - **Cette pièce.** On la met de côté. Le bureau d'études décide : rebut, ou réparation, par exemple un trou agrandi puis garni d'une bague.
   - **Les suivantes.** On usine les deux alésages sans démonter la pièce, avec le même outil, pour réduire le défaut d'alignement.

On n'agrandit la zone que si l'étude des roulements montre qu'ils acceptent ce décalage.

::: demonstration

**Données.** Perpendicularité Ø 0,05 par rapport à A, alésage de 40 mm, écart mesuré 0,03 mm ; coaxialité Ø 0,08 par rapport à B, écart mesuré 0,06 mm.

**On cherche.** Si chaque exigence est respectée, et l'inclinaison de l'axe 1.

**Raisonnement.** Raisonnement par disjonction de cas : on traite chaque exigence avec sa propre zone.

**Cas de la perpendicularité.** La zone, de diamètre $t_1$, peut glisser parallèlement à A : on la centre sur l'axe réel. L'écart $e$ sur la longueur $L$ respecte la zone quand $e \leq t_1$.

:::: calcul L'inclinaison de l'axe 1
- [3] Dans le triangle rectangle de côtés $e$ et $L$ :

  $$\tan \theta = \frac{e}{L}$$

- [4] Le côté $e$ est opposé à l'angle, le côté $L$ est adjacent. On remplace :

  $$\tan \theta = \frac{0{,}03}{40} = 0{,}00075$$

- [1] La calculatrice, en mode degrés, donne $\theta \approx 0{,}043°$.

::::

Ici, 0,03 mm est sous 0,05 mm : la zone contient l'axe.

**Cas de la coaxialité.** La zone, de diamètre $t_2 = 0{,}08$ mm, est fixée sur B et ne glisse pas. L'écart à B ne doit pas dépasser son rayon, $0{,}08 / 2 = 0{,}04$ mm. L'écart mesuré, 0,06 mm, le dépasse.

**Conclusion.** L'alésage 1 est conforme, incliné de $\theta \approx 0{,}043°$ ; l'alésage 2 ne l'est pas, à 0,06 mm de B pour un rayon de 0,04 mm.

:::

```python run
from math import atan, degrees

BORE_LENGTH = 40  # L, mm
PERPENDICULARITY_ZONE = 0.05  # diameter, mm
COAXIALITY_ZONE = 0.08  # diameter, mm
deviation_1 = 0.03  # bore 1, mm
deviation_2 = 0.06  # bore 2, from axis B, mm


def show(text):
    print(text.replace(".", ","))


# Bore 1: the zone slides, the whole deviation must fit in its diameter.
fits_1 = deviation_1 <= PERPENDICULARITY_ZONE
verdict_1 = "conforme" if fits_1 else "non conforme"
theta = degrees(atan(deviation_1 / BORE_LENGTH))
show(f"alésage 1 : {deviation_1} mm pour un diamètre de "
     f"{PERPENDICULARITY_ZONE} mm -> {verdict_1} (θ ≈ {theta:.3f}°)")

# Bore 2: the zone is fixed on B, the deviation must stay under its radius.
coaxiality_radius = COAXIALITY_ZONE / 2
fits_2 = deviation_2 <= coaxiality_radius
verdict_2 = "conforme" if fits_2 else "non conforme"
show(f"alésage 2 : {deviation_2} mm pour un rayon de "
     f"{coaxiality_radius:.2f} mm -> {verdict_2}")
```

![Exercice 6 : vues de bout très agrandies ; 1. perpendicularité de l'alésage 1 : l'axe dévie de 0,03 mm sur sa longueur, et la zone de Ø 0,05 peut se placer au mieux : il tient dedans ; 2. coaxialité de l'alésage 2 : la zone de Ø 0,08 est centrée sur l'axe B, rayon 0,04 ; l'axe réel est à 0,06 de B : hors de la zone](img/iso-graphe-ex3.svg)

**Sur le graphe.**

- **À gauche.** L'axe de l'alésage 1, vu de bout, est un petit segment de 0,03 mm ; le disque de Ø 0,05, placé au mieux, le contient.
- **À droite.** Le disque de Ø 0,08 est cloué sur B ; le point rouge de l'axe réel, à 0,06 mm, est dehors.
- **Interprétation.** Une zone qui peut glisser pardonne plus qu'une zone fixée sur une référence.

## Exercice 7 — La perpendicularité qui aligne une courroie (exercice pivot : transmission par courroie)

**Difficulté : 5/5**

**Énoncé.** Un support de moteur porte un alésage de longueur $L = 40$ mm, avec le cadre ⊥ │ Ø $t$ │ A. L'arbre qui y tourne porte une poulie à 250 mm du bas de l'alésage, le bout situé dans la face A. On suppose que l'arbre suit exactement l'axe de l'alésage, sans jeu, et qu'il ne fléchit pas.

Pour que la courroie ne s'use pas, le décalage $d$ de la poulie dû à l'inclinaison de l'arbre ne doit pas dépasser 0,2 mm. On le mesure depuis la perpendiculaire à A qui passe par le centre du bas. Le plan actuel indique $t = 0{,}05$.

![Exercice 7 : un arbre tient dans un alésage de longueur 40 mm, perpendiculaire à la face A avec une zone Ø t ; la poulie est à 250 mm du bas de l'alésage ; son décalage d dû à l'inclinaison ne doit pas dépasser 0,2 mm pour la courroie](img/iso-poulie.svg)

**Rappel.** [Dans un triangle rectangle](../fil-3-trigonometrie/trigonometrie-triangle.md), la tangente d'un angle aigu est le côté opposé divisé par le côté adjacent.

**Rappel.** [Le théorème de Thalès](../fil-2-geometrie-vecteurs/thales-mise-a-lechelle.md) : deux triangles emboîtés, avec des côtés parallèles, ont des longueurs proportionnelles. Un écart qui vaut $t$ à la distance $L$ vaut $t \times D / L$ à la distance $D$.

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

**Raisonnement.** Démonstration directe : l'axe le plus incliné forme un triangle rectangle de côtés $t$ et $L$. La poulie est sur le même axe, plus loin : Thalès donne son décalage par proportionnalité.

:::: calcul Du cadre à la poulie, avec les symboles
- [3] L'inclinaison de l'axe le plus incliné :

  $$\tan \theta = \frac{t}{L}$$

- [4] Les deux triangles rectangles ont le même angle $\theta$ :

  $$\frac{d}{D} = \frac{t}{L}$$

- [2] On multiplie par $D$ :

  $$d = \frac{D \, t}{L}$$

- [4] On veut $d \leq d_{\text{max}}$. On multiplie par $L$, puis on divise par $D$, deux longueurs positives :

  $$t \leq \frac{d_{\text{max}} \, L}{D}$$

- [1] Le décalage vaut $D \, t / L$, et la plus grande zone vaut $d_{\text{max}} \, L / D$.

::::

**Étape 1, le plan actuel.** La tangente vaut $0{,}05 / 40 = 0{,}00125$, et la calculatrice donne 0,072°. Le décalage vaut :

$$\frac{250 \times 0{,}05}{40} = 0{,}3125$$

Il dépasse 0,2 mm.

**Étape 2, la zone maximale.** Avec $d_{\text{max}} = 0{,}2$ mm :

$$\frac{0{,}2 \times 40}{250} = 0{,}032$$

**Étape 3, la pièce mesurée.** Les différences valent $-0{,}010 - 0{,}008 = -0{,}018$ et $0{,}018 - (-0{,}006) = 0{,}024$. L'écart entre les deux centres vaut :

$$\sqrt{0{,}018^2 + 0{,}024^2} = \sqrt{0{,}0009} = 0{,}030$$

Il est égal à la nouvelle zone. À la poulie, il devient :

$$\frac{250 \times 0{,}030}{40} = 0{,}1875$$

**Conclusion.** Avec Ø 0,05, la poulie peut se décaler de 0,3125 mm : trop. Il faut une zone d'au plus 0,032 mm. Avec Ø 0,03, la pièce mesurée respecte la zone, tout juste, et sa poulie se décale de 0,1875 mm.

:::

```python run
from math import atan, degrees, hypot

BORE_LENGTH = 40.0          # mm
PULLEY_DISTANCE = 250.0     # mm, from the bottom of the bore
MAX_OFFSET = 0.2            # mm, belt limit
OLD_ZONE = 0.05             # mm
NEW_ZONE = 0.03             # mm, rounded down
BOTTOM = (0.008, -0.006)    # measured lower centre, mm
TOP = (-0.010, 0.018)       # measured upper centre, mm


def offset(zone):
    return PULLEY_DISTANCE * zone / BORE_LENGTH


def fr(value, digits=4):
    return f"{value:.{digits}f}".replace(".", ",")


old_angle = degrees(atan(OLD_ZONE / BORE_LENGTH))
print(f"Ø 0,05 : θ ≈ {fr(old_angle, 3)}°, décalage {fr(offset(OLD_ZONE))} mm")
largest_zone = MAX_OFFSET * BORE_LENGTH / PULLEY_DISTANCE
print(f"zone maximale : {fr(largest_zone, 3)} mm")
measured = hypot(TOP[0] - BOTTOM[0], TOP[1] - BOTTOM[1])
verdict = "acceptée" if round(measured, 6) <= NEW_ZONE else "refusée"
print(f"pièce : écart {fr(measured, 3)} mm, {verdict}")
print(f"décalage de sa poulie : {fr(offset(measured))} mm")
```

![Exercice 7 : décalage de la poulie d = 250 t / 40 = 6,25 t ; t = 0,05 donne 0,3125 mm, au-dessus de la limite 0,2 ; t max = 0,032 ; t = 0,03 donne 0,1875 ; pièce mesurée : axe du bas (0,008 ; −0,006) au haut (−0,010 ; 0,018), écart 0,030, décalage 0,1875 ≤ 0,2](img/iso-poulie-graphe.svg)

**Sur le graphe.**

- **Droite bleue.** Le décalage est proportionnel à la zone : $d = 6{,}25 \, t$, le bras de levier 250/40 amplifie l'écart.
- **Point rouge.** Le plan actuel, Ø 0,05, donne 0,3125 mm : au-dessus de la limite rouge.
- **Point vert.** Ø 0,03 donne 0,1875 mm : sous la limite, avec une petite marge.
- **À droite.** L'axe de la pièce mesurée, un écart de 0,030 mm : exactement la nouvelle zone.
- **Interprétation.** Un défaut de quelques centièmes dans l'alésage devient plus de six fois plus grand à la poulie.

**Décision : passer le cadre à ⊥ │ Ø 0,03 │ A. La pièce mesurée est exactement à la limite : avant de l'accepter, on vérifie l'[incertitude de la mesure](mmt-incertitude-mesure.md).**

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un cadre dit ◎ │ Ø 0,2 │ B. À quelle distance de l'axe B l'axe réel peut-il se trouver, au plus ?
2. Un trou porte le cadre ⌖ │ Ø 0,18 │ A │ B. Il est décalé de 0,06 mm en $x$ et de 0,08 mm en $y$. Est-il bon ?
3. Un alésage porte le cadre ⊥ │ Ø 0,06 │ A. Vus de dessus, les deux bouts de son axe sont écartés de 0,05 mm. Est-il bon ?
4. Pourquoi le cadre d'une planéité n'a-t-il pas de référence ?
5. Cette question vient du cours sur les tolérances. Une cote vaut 40 ± 0,1 mm et la pièce mesure 39,88 mm. Est-elle bonne ?

**Solution**

1. **0,1 mm.** Ø 0,2 est le diamètre du cylindre : l'écart permis est son rayon. À revoir : [Les familles de zones](#les-familles-de-zones).
2. **Non.** La distance vaut 0,1 mm, car 0,0036 plus 0,0064 font 0,01. Le rayon n'est que de 0,09 mm. À revoir : [Contrôler une position](#controler-une-position).
3. **Oui.** La zone peut glisser : on compare 0,05 au diamètre 0,06. À revoir : [De la zone à l'angle](#de-la-zone-a-l-angle).
4. **La zone se place au mieux.** La planéité regarde la surface seule, sans la comparer à une autre face. À revoir : [Les familles de zones](#les-familles-de-zones).
5. **Non.** La plus petite cote acceptée est 39,9 mm. À revoir : [Tolérances et cotes limites](tolerances-cotes-limites.md).

## L'essentiel

- La cote contrôle la taille ; le cadre ISO 1101 contrôle la forme, l'orientation, la position ou le battement.
- La valeur du cadre est la taille d'une zone. Avec Ø, c'est un diamètre.
- Les références suivent le montage : primaire en appui (3 points), secondaire pour orienter (2 points), tertiaire pour bloquer (1 point).
- Une zone de position est fixe. L'écart au point théorique se compare au rayon :
  - $\boldsymbol{r = \sqrt{(x - x_0)^2 + (y - y_0)^2} \leq \dfrac{t}{2}}$
- Une zone d'orientation peut glisser. L'écart entre les deux bouts de l'axe se compare au diamètre :
  - $\boldsymbol{e \leq t}$
- L'axe le plus incliné traverse la zone d'un bord à l'autre :
  - $\boldsymbol{\tan \theta = \dfrac{t}{L}}$
- À quoi cela sert : décider si une pièce est bonne, même quand toutes ses dimensions sont justes.
- Image mentale : une aiguille, l'axe réel, dans un tube très fin, la zone.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Lire un cadre ISO 1101 | symbole, puis valeur, puis références | Les formules, Exercice 1 |
| Connaître la forme de la zone | avec Ø : cylindre de diamètre $t$ ; sans Ø : largeur $t$ | Les formules, Exercice 1 |
| Choisir les références | appui (3 points), orientation (2), blocage (1) | Les formules |
| Contrôler une position | distance au point théorique $r \leq t/2$ | Exercice 2 |
| Passer de la zone à l'angle | $\tan \theta = t / L$, avec $L$ la longueur de l'axe | Exercice 3 |
| Contrôler un parallélisme avec des hauteurs | plus grande hauteur moins plus petite, au plus $t$ | Exercice 4 |
| Contrôler un axe mesuré en deux points | orientation : écart des deux points $e \leq t$ ; position : chacun à $t/2$ au plus | Exercice 5 |
| Contrôler une coaxialité | écart à l'axe de référence, au plus $t/2$ | Exercice 6 |
| Reporter une zone à une distance $D$ | décalage $d = D \, t / L$ (Thalès) | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Exploitation du concept G.P.S. et de la normalisation pour la spécification géométrique des produits*, 1999](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/ressources/techniques/3787/3787-tolerancement-gps.pdf) : zones de tolérance, références, élément tolérancé.
- [Jean-Philippe Préaux, *Géométrie du plan et de l'espace*, cours de classe préparatoire, site d'Aix-Marseille Université](https://www.i2m.univ-amu.fr/perso/jean-philippe.preaux/PDFbcpst/Beamer_Geometrie_VS.pdf) : distance entre deux points.
- [Préparation au CAPES, *Leçon 9, Trigonométrie : applications, démonstrations*, université Lyon 1](http://math.univ-lyon1.fr/homes-www/borrelli/Espace_etudiant/Pdf_Capes/L9_DEMO_Trigo_Applications.pdf) : tangente dans un triangle rectangle.

## Vidéos et liens

- [Vidéo — Hey m'sieur ! : La cotation géométrique (cours)](https://www.youtube.com/watch?v=f1sgNZOa_aA)
- [Vidéo — Hey m'sieur ! : Cotation géométrique, la perpendicularité (cours)](https://www.youtube.com/watch?v=lyai-vmuYdI)
- [YouTube — tolérances géométriques, cadre ISO 1101](https://www.youtube.com/results?search_query=tol%C3%A9rances+g%C3%A9om%C3%A9triques+ISO+1101+cadre+de+tol%C3%A9rance)
- [YouTube — système de références, mise en position 3-2-1](https://www.youtube.com/results?search_query=syst%C3%A8me+de+r%C3%A9f%C3%A9rences+tol%C3%A9rancement+g%C3%A9om%C3%A9trique)
- [ISO 1101, spécification géométrique des produits, tolérancement géométrique](https://www.iso.org/fr/standard/66777.html)
- [Wikipédia, tolérance géométrique](https://fr.wikipedia.org/wiki/Tol%C3%A9rance_g%C3%A9om%C3%A9trique)
- [Annuaire des sites de maths (cours, exercices, annales)](../parcours/ressources.md)
