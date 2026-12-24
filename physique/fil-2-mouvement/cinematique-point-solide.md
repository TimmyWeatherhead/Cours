---
id: Timmy-PHY-MVT-CPOI-001
titre: Cinématique du point et du solide (F214)
niveau: avance
classe: BAC+1
filiere: [BUT]
tags: [but-gmp, F214, cinématique, torseur cinématique, vitesse angulaire, champ des vitesses, équiprojectivité, roulement sans glissement, bielle-manivelle]
metiers: [Conception mécanique et calcul, Programmation machine-outil, Réglage machine]
ordre: 5
resume: La cinématique décrit un mouvement sans en chercher la cause. Pour une pièce qui ne se déforme pas, la vitesse d'un seul point et la vitesse angulaire suffisent pour calculer la vitesse de tous les autres. Ce cours l'applique à une manivelle, à une roue, à une broche, à une presse et à une came.
---

> **Fil rouge 2 (mouvement)** · **Vient de** : [mouvement dans le champ de pesanteur et sur un plan incliné](mouvement-parabolique-plan-incline.md) (Tle) · outils mathématiques : [dérivées et différentielles](../../mathematiques/fil-1-linearite/derivees-differentielles.md), [torseurs](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) (produit vectoriel, transport), [radians et cercle trigonométrique](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md) · **Sert à** : [dynamique du solide](dynamique-solide.md) (BUT), analyse des mécanismes, lois entrée-sortie

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.01 « Mécanique » : cinématique du solide, vitesse et accélération, introduction aux mécanismes

**À la fin de ce cours, vous saurez :**

- calculer la vitesse et l'accélération d'un point d'une pièce qui tourne (exercices 1, 2 et 4) ;
- calculer la vitesse de tout point d'un solide à partir d'un seul (exercice 3) ;
- construire un centre instantané de rotation (exercices 3 et 5) ;
- trouver la vitesse d'un coulisseau par équiprojectivité (exercice 6) ;
- établir une loi de mouvement et en tirer une cadence limite (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Décrire avant d'expliquer

<!-- zone-niveau decrire-repere : Première → BAC+1 -->
::: niveau Première
La **cinématique** décrit le mouvement d'un objet sans chercher quelles forces le provoquent. Relier les forces au mouvement, c'est le rôle de la dynamique. La démarche est celle de la partie « Mouvement et interactions » du programme : on choisit un système et un **référentiel**, puis on décrit la position et le vecteur vitesse.

Un mouvement n'a de sens que par rapport à un référentiel : c'est la relativité du mouvement, vue en Seconde. Après le bac, en mécanique, on lui attache un **repère**, noté $\mathcal{R}$. On écrit $\vec{V}(M \in S / \mathcal{R})$ la vitesse du point $M$ de la pièce $S$ par rapport à ce repère.

Pourquoi nommer la pièce ? Sur une machine, un même endroit peut appartenir à plusieurs pièces qui ne bougent pas de la même façon.

Dans l'exercice 3, une roue roule sans glisser sur un rail, et son centre avance à 1,2 m/s. Le point de la roue qui touche le rail est, à cet instant, immobile. Pourtant, l'endroit du contact avance avec la roue, à 1,2 m/s.

En Première, on approche le vecteur vitesse par le vecteur déplacement $\overrightarrow{MM'}$ divisé par la durée $\Delta t$. En Terminale, cette durée tend vers zéro : le vecteur vitesse devient la **dérivée** du vecteur position $\overrightarrow{OM}$. La dérivée du vecteur vitesse s'appelle le vecteur accélération. Après le bac, on le note $\vec{\Gamma}$ et l'on précise le repère en indice :
:::

::: niveau Terminale
La **cinématique** décrit le mouvement sans en chercher les causes. Relier les forces au mouvement, comme le fait la deuxième loi de Newton, c'est le rôle de la dynamique.

Tout mouvement est décrit dans un **référentiel**. Après le bac, en mécanique, on lui attache un **repère**, noté $\mathcal{R}$. On note $\vec{V}(M \in S / \mathcal{R})$ la vitesse du point $M$ du solide $S$ par rapport à $\mathcal{R}$.

On nomme le solide parce qu'un même point géométrique peut appartenir à plusieurs pièces. Dans l'exercice 3, une roue roule sans glisser et son centre avance à 1,2 m/s. Le point de la roue en contact avec le rail a une vitesse nulle. Le point géométrique de contact, lui, avance à 1,2 m/s.

En Terminale, le vecteur vitesse est la dérivée du vecteur position $\overrightarrow{OM}$, et le vecteur accélération $\vec{a}$ celle du vecteur vitesse. Après le bac, les définitions sont les mêmes : on note l'accélération $\vec{\Gamma}$ et l'on précise, en indice, le repère dans lequel on dérive :
:::

::: niveau BAC+1
La **cinématique** étudie le mouvement des solides sans se préoccuper des actions mécaniques qui le provoquent : c'est le rôle de la dynamique.

Tout mouvement est défini **par rapport à un repère**, noté ici $\mathcal{R}$ pour le distinguer d'un rayon $R$. On note $\vec{V}(M \in S / \mathcal{R})$ la vitesse du point $M$ du solide $S$ par rapport à $\mathcal{R}$.

On nomme toujours le solide : sur un mécanisme, un même point géométrique peut appartenir à plusieurs pièces qui n'ont pas la même vitesse.

Pour un point, on retrouve les définitions de Terminale, en précisant le repère de dérivation :
:::

$$\vec{V}(M / \mathcal{R}) = \left[\frac{\mathrm{d}\overrightarrow{OM}}{\mathrm{d}t}\right]_{\mathcal{R}} \qquad \vec{\Gamma}(M / \mathcal{R}) = \left[\frac{\mathrm{d}\vec{V}(M / \mathcal{R})}{\mathrm{d}t}\right]_{\mathcal{R}}$$

Le point $O$ est fixe dans le repère $\mathcal{R}$. La vitesse s'exprime en m/s, l'accélération en m/s².

::: facile
La **cinématique** décrit le mouvement.
Elle laisse de côté les forces.
On écrit toujours le point, le solide et le repère.
Dans une machine, 2 pièces peuvent se toucher au même endroit.
Chaque pièce garde sa propre vitesse.
:::

## Le solide indéformable

<!-- zone-niveau solide-indeformable : Première → BAC+1 -->
::: niveau Première
Au lycée, le système étudié est modélisé par un **point matériel** : on suit un seul point. Une pièce de machine a une taille, et ses points ne bougent pas tous de la même façon. Après le bac, on la modélise par un **solide indéformable** : ses points restent toujours à la même distance les uns des autres.

On distingue trois mouvements de base, visibles sur la presse de l'exercice 6 :

- la **translation** : tous les points ont le même vecteur vitesse, comme ceux du coulisseau, une pièce guidée qui va et vient ;
- la **rotation autour d'un axe fixe** : tous les points de la manivelle font 10 tours par seconde, mais ils ne vont pas tous aussi vite ;
- le **mouvement plan** quelconque : la bielle, qui relie la manivelle au coulisseau, avance et tourne en même temps.

La rapidité de rotation d'une pièce s'appelle la **vitesse angulaire**. Il suffit de connaître la vitesse d'**un** seul point et cette vitesse angulaire pour calculer la vitesse de **tous** les autres points.
:::

::: niveau Terminale
En Terminale, on étudie le mouvement d'un **point matériel**, souvent le centre de masse du système. Une pièce de machine est plus qu'un point. Après le bac, on la modélise par un **solide indéformable** : les distances entre ses points restent constantes.

Cette seule propriété lie toutes les vitesses entre elles. La vitesse d'**un** point et la rapidité de rotation du solide suffisent pour connaître la vitesse de **tous** les points. Cette rapidité de rotation devient un vecteur porté par l'axe : la **vitesse angulaire** $\vec{\Omega}(S / \mathcal{R})$, en rad/s.

Les trois mouvements de base se voient sur la presse de l'exercice 6 :

- la **translation** du coulisseau : tous ses points ont le même vecteur vitesse ;
- la **rotation autour d'un axe fixe** de la manivelle ;
- le **mouvement plan** de la bielle, qui combine les deux à chaque instant.
:::

::: niveau BAC+1
Un **solide indéformable** est un ensemble de points dont les distances mutuelles restent constantes.

Cette seule propriété lie toutes les vitesses entre elles. La vitesse d'**un** point et le vecteur **vitesse angulaire** $\vec{\Omega}(S / \mathcal{R})$ suffisent pour connaître la vitesse de **tous** les points. Ce vecteur est porté par l'axe de rotation ; son sens suit la règle de la main droite.

Les trois mouvements de base sont :

- la **translation** : à chaque instant, tous les points ont le même vecteur vitesse, et $\vec{\Omega} = \vec{0}$ ;
- la **rotation autour d'un axe fixe** ;
- le **mouvement plan** quelconque, qui combine les deux : tous les points se déplacent parallèlement à un même plan.
:::

::: facile
Un **solide indéformable** garde sa forme.
Ses points restent à la même distance les uns des autres.
Il peut avancer sans tourner : c'est une **translation**.
Il peut tourner autour d'un axe : c'est une **rotation**.
:::

## La rotation autour d'un axe fixe

<!-- zone-niveau rotation-axe-fixe : Première → BAC+1 -->
::: niveau Première
Prenons la manivelle de l'exemple travaillé. Elle mesure 50 mm et tourne autour d'un axe fixe passant par $O$, à 600 tours par minute, soit $600 / 60 = 10$ tours par seconde.

Son extrémité $A$ décrit un cercle de rayon 50 mm. En un tour, elle parcourt $2 \pi \times 0{,}05 \approx 0{,}314$ m, donc $10 \times 0{,}314 = 3{,}14$ m en une seconde : sa vitesse vaut environ 3,14 m/s. Le milieu $B$ fait aussi 10 tours par seconde, sur un cercle deux fois plus petit : 1,57 m/s.

La vitesse d'un point est donc proportionnelle à sa distance à l'axe. Le vecteur vitesse est tangent au cercle, perpendiculaire au rayon.

La valeur de cette vitesse reste la même, mais sa direction tourne : le vecteur vitesse varie. En 1 ms, la manivelle fait un centième de tour, et le vecteur vitesse de $A$ varie d'environ 0,197 m/s, vers l'axe. Divisée par la durée, cette variation donne l'**accélération**, environ 197 m/s².

La rapidité de rotation se mesure par la **vitesse angulaire** $\omega$ (lettre grecque « oméga ») : l'angle balayé en une seconde, en radians. Un tour vaut $2 \pi$ radians, donc $\omega = 10 \times 2 \pi \approx 62{,}8$ rad/s.
:::

::: niveau Terminale
La manivelle de l'exemple travaillé mesure 50 mm et tourne à 600 tr/min, soit 10 tours par seconde, autour d'un axe fixe passant par $O$. Chaque point décrit un cercle à vitesse constante : c'est un **mouvement circulaire uniforme**.

Dans le repère de Frenet, le vecteur vitesse est tangent au cercle. Le vecteur accélération est dirigé vers le centre, de valeur $v^2 / R$. Pour l'extrémité $A$, $v = 10 \times 2 \pi \times 0{,}05 \approx 3{,}14$ m/s et $a = v^2 / R \approx 197$ m/s².

On repère la position de toute la pièce par l'angle $\theta(t)$ dont elle a tourné, en radians. Sa dérivée est la **vitesse angulaire** $\omega$, en rad/s. Un tour vaut $2 \pi$ rad, donc $\omega = 10 \times 2 \pi \approx 62{,}8$ rad/s.

Un arc de rayon $R$ et d'angle $\theta$ mesure $R \, \theta$. À la distance $R$ de l'axe, un point va donc à $v = R \, \omega$. On trouve 3,14 m/s pour $A$ et 1,57 m/s pour le milieu $B$.

Tous les points ont la même vitesse angulaire, mais pas la même vitesse.
:::

::: niveau BAC+1
Un solide tourne autour d'un axe fixe passant par $O$. On repère sa position par l'angle $\theta(t)$, en radians. La **vitesse angulaire** $\omega$ est la dérivée de cet angle, en rad/s.

Chaque point $M$ décrit un cercle centré sur l'axe. Sa vitesse est perpendiculaire au rayon et proportionnelle à sa distance à l'axe. Tous les points ont la même vitesse angulaire, mais pas la même vitesse.
:::

![Disque en rotation autour d'un axe fixe O : les vitesses sont perpendiculaires aux rayons et proportionnelles à la distance à l'axe ; le long d'un rayon, les extrémités des vecteurs vitesse sont alignées avec O](img/cin-champ.svg)

::: facile
Une pièce tourne autour d'un axe.
La **vitesse angulaire** dit si elle tourne vite.
Elle se mesure en radians par seconde.
Un point loin de l'axe va plus vite.
:::

## Le champ des vitesses et le torseur cinématique

Le **champ des vitesses** d'un solide, c'est l'ensemble des vecteurs vitesse de tous ses points à un instant donné. Pour deux points $A$ et $B$ d'un même solide, la **relation de changement de point**, dite relation de Varignon, s'écrit :

$$\vec{V}(B \in S / \mathcal{R}) = \vec{V}(A \in S / \mathcal{R}) + \overrightarrow{BA} \wedge \vec{\Omega}(S / \mathcal{R})$$

<!-- zone-niveau torseur-cinematique : Première → BAC+1 -->
::: niveau Première
Le signe $\wedge$ désigne le **produit vectoriel**, une opération sur les vecteurs vue après le bac. Son sens se comprend sur la roue de l'exercice 3, de diamètre 200 mm. Elle roule sans glisser, et son centre $C$ avance à 1,2 m/s.

À cet instant, le point de contact $I$ est immobile et toute la roue tourne autour de lui. La vitesse de chaque point est perpendiculaire au segment qui le joint à $I$, et proportionnelle à sa distance à $I$.

Le centre, à 0,1 m, va à 1,2 m/s. Le point haut, à 0,2 m, va deux fois plus vite : 2,4 m/s.

La vitesse angulaire et la vitesse d'un point, écrites ensemble, forment le **torseur cinématique** du solide. C'est le même outil que le torseur des actions mécaniques de la [statique](../fil-1-forces-equilibre/statique-solide-liaisons.md).
:::

::: niveau Terminale
Le signe $\wedge$ désigne le **produit vectoriel**, vu après le bac. Sur la roue de l'exercice 3, la relation redonne une règle simple. Le point de contact $I$ a une vitesse nulle, et la roue tourne autour de $I$ à la vitesse angulaire $\omega = 1{,}2 / 0{,}1 = 12$ rad/s.

Chaque point $M$ a une vitesse perpendiculaire à $IM$, de valeur $IM \times \omega$. On trouve $0{,}1 \times 12 = 1{,}2$ m/s pour le centre et $0{,}2 \times 12 = 2{,}4$ m/s pour le point haut.

Le mouvement d'un solide se résume donc par deux vecteurs : la vitesse angulaire $\vec{\Omega}(S / \mathcal{R})$ et la vitesse d'un point $A$. Ensemble, ils forment le **torseur cinématique**. Il suit la même relation de transport que le torseur des actions mécaniques de la [statique](../fil-1-forces-equilibre/statique-solide-liaisons.md).
:::

::: niveau BAC+1
C'est la relation de transport du moment d'un [torseur](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md), déjà rencontrée en [statique](../fil-1-forces-equilibre/statique-solide-liaisons.md). Le mouvement d'un solide se résume donc par son **torseur cinématique**, de résultante $\vec{\Omega}(S / \mathcal{R})$ et de moment $\vec{V}(A \in S / \mathcal{R})$ au point $A$.
:::

```mermaid
flowchart TB
    T["Torseur cinématique<br/>Ω et V(A)"] --> V["Varignon : vitesse<br/>de tout point"]
    T --> E["Équiprojectivité :<br/>construction graphique"]
    T --> C["Centre instantané<br/>de rotation"]
    V --> L["Loi entrée-sortie<br/>d'un mécanisme"]
    E --> L
```

Une **loi entrée-sortie** relie le mouvement de la pièce qui commande, comme la manivelle, à celui de la pièce commandée, comme le coulisseau.

> **À retenir** : à chaque instant, les vitesses d'un solide indéformable sont entièrement décrites par son torseur cinématique, c'est-à-dire un vecteur vitesse angulaire et la vitesse d'un point. La relation de changement de point donne la vitesse de tous les autres points.

::: facile
On connaît la vitesse d'un point de la pièce.
On connaît aussi sa vitesse de rotation.
Alors on calcule la vitesse de tous les autres points.
On regroupe ces 2 vitesses dans un **torseur cinématique**.
:::

# Les formules

## Rotation autour d'un axe fixe

Pour un point à la distance $R$ d'un axe fixe, la vitesse angulaire et la vitesse valent :

$$\omega = \frac{\mathrm{d}\theta}{\mathrm{d}t} \qquad V = R \, \omega$$

Si la pièce tourne à la fréquence constante $N$, $\omega = 2 \pi N / 60$. L'accélération a deux composantes, l'une tangente au cercle, l'autre dirigée vers l'axe :

$$\Gamma_t = R \, \frac{\mathrm{d}\omega}{\mathrm{d}t} \qquad \Gamma_n = R \, \omega^2 = \frac{V^2}{R}$$

- $\theta$ est l'angle de rotation, en rad, et $\omega$ la vitesse angulaire, en rad/s ;
- $N$ est la fréquence de rotation, en tours par minute (tr/min) ;
- $R$ est la distance du point à l'axe, en m, et $V$ sa vitesse, en m/s ;
- $\Gamma_t$ et $\Gamma_n$ sont les accélérations tangentielle et normale, en m/s².

Par exemple, un point à 0,1 m d'un axe qui tourne à 20 rad/s va à $0{,}1 \times 20 = 2$ m/s, avec $\Gamma_n = 0{,}1 \times 20^2 = 40$ m/s².

::: demonstration Vitesse et accélération d'un point en rotation

**Données.** Un point $M$ tourne autour de $O$, à la distance constante $R$. La base $(\vec{x}, \vec{y})$ est orthonormée et fixe, et $\overrightarrow{OM}$ fait l'angle $\theta(t)$ avec $\vec{x}$.

**On cherche.** La vitesse, puis les deux composantes de l'accélération de $M$.

**Raisonnement.** Démonstration directe : on dérive deux fois le vecteur position par rapport au temps.

:::: calcul Vitesse
- [2] On écrit la position avec le cosinus et le sinus :

  $$\overrightarrow{OM} = R \, (\cos\theta \, \vec{x} + \sin\theta \, \vec{y})$$

- [3] On dérive chaque coordonnée. $R$ est constant, et $\omega$ est la dérivée de $\theta$ :

  $$\vec{V} = R \, \omega \, (-\sin\theta \, \vec{x} + \cos\theta \, \vec{y})$$

- [4] Le vecteur entre parenthèses, noté $\vec{t}$, a pour norme 1, car $\sin^2\theta + \cos^2\theta = 1$. Son produit scalaire avec $\overrightarrow{OM}$ est nul : la vitesse est perpendiculaire au rayon.
- [1] La vitesse vaut donc, pour $\omega$ positif :

  $$V = R \, \omega$$

::::

:::: calcul Accélération
- [3] On dérive le produit de $R \, \omega$ par $\vec{t}$ :

  $$\vec{\Gamma} = R \, \frac{\mathrm{d}\omega}{\mathrm{d}t} \, \vec{t} + R \, \omega \, \frac{\mathrm{d}\vec{t}}{\mathrm{d}t}$$

- [4] La dérivée de $\vec{t}$ vaut $\omega \, \vec{n}$, où $\vec{n}$ est le vecteur de norme 1 dirigé de $M$ vers $O$ :

  $$\frac{\mathrm{d}\vec{t}}{\mathrm{d}t} = \omega \, (-\cos\theta \, \vec{x} - \sin\theta \, \vec{y}) = \omega \, \vec{n}$$

- [1] On lit les deux composantes :

  $$\vec{\Gamma} = R \, \frac{\mathrm{d}\omega}{\mathrm{d}t} \, \vec{t} + R \, \omega^2 \, \vec{n}$$

::::

**Étape finale, la fréquence de rotation.** Un tour vaut $2 \pi$ radians et une minute 60 secondes : $N$ tours par minute font $2 \pi N / 60$ radians par seconde.

**Conclusion.** La vitesse $R \, \omega$, en m/s, est tangente au cercle. L'accélération normale $R \, \omega^2$, en m/s², est dirigée vers l'axe. Comme $\omega = V / R$, elle s'écrit aussi $V^2 / R$.

**Source.** [Pierre Stephan, *Cinématique du solide*, université Toulouse 2, partie « Mouvement de rotation autour d'un axe fixe »](https://moodle.luniversitenumerique.fr/pluginfile.php/57450/mod_page/content/7/cinematique-du-solide.pdf)

:::

**Ce que cela représente.**

- **Données.** Le rayon $R$ du point et la vitesse angulaire $\omega$ du solide.
- **Résultat.** $V = R \, \omega$ : la vitesse d'un point est d'autant plus grande qu'il est loin de l'axe.
- **Résultat.** $\Gamma_t = R \, \mathrm{d}\omega / \mathrm{d}t$ n'existe que si $\omega$ varie ; $\Gamma_n = R \, \omega^2$ existe dès que la pièce tourne, sauf pour un point de l'axe.
- **Interprétation.** La vitesse de coupe $V_c = \pi D N / 1000$, en m/min avec $D$ en mm, n'est rien d'autre que $V = R \, \omega$ exprimée dans les unités de l'atelier.

## La relation de changement de point

Elle calcule la vitesse d'un point $B$ à partir de celle d'un point $A$ du **même** solide :

$$\vec{V}(B \in S / \mathcal{R}) = \vec{V}(A \in S / \mathcal{R}) + \overrightarrow{BA} \wedge \vec{\Omega}(S / \mathcal{R})$$

- $\overrightarrow{BA}$ part du point dont on **cherche** la vitesse et va vers le point connu, en m ;
- $\vec{\Omega}(S / \mathcal{R})$ est le vecteur vitesse angulaire du solide, en rad/s ;
- $\wedge$ est le [produit vectoriel](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md).

Par exemple, un solide tourne dans le plan à 5 rad/s et son point $A$ est immobile. Un point $B$ à 0,2 m de $A$ va à $0{,}2 \times 5 = 1$ m/s.

::: demonstration La relation de changement de point dans un mouvement plan

**Données.** Deux points $A$ et $B$ d'un solide $S$ en mouvement dans le plan $(\vec{x}, \vec{y})$. La distance $AB$ est constante. Le vecteur $\overrightarrow{AB}$ fait l'angle $\varphi(t)$ avec $\vec{x}$. La base $(\vec{x}, \vec{y}, \vec{z})$ est orthonormée directe et fixe dans $\mathcal{R}$.

**On cherche.** La vitesse de $B$ en fonction de celle de $A$.

**Raisonnement.** Démonstration directe : on dérive la relation de Chasles.

:::: calcul De la relation de Chasles aux vitesses
- [2] $O$ est fixe dans $\mathcal{R}$. On écrit la relation de Chasles :

  $$\overrightarrow{OB} = \overrightarrow{OA} + \overrightarrow{AB}$$

- [3] On dérive chaque terme par rapport au temps, dans $\mathcal{R}$ :

  $$\vec{V}(B) = \vec{V}(A) + \frac{\mathrm{d}\overrightarrow{AB}}{\mathrm{d}t}$$

- [4] La longueur $AB$ est constante : seul l'angle $\varphi$ varie. On note $\Omega_z$ sa dérivée :

  $$\frac{\mathrm{d}\overrightarrow{AB}}{\mathrm{d}t} = AB \, \Omega_z \, (-\sin\varphi \, \vec{x} + \cos\varphi \, \vec{y})$$

- [4] Comme $\vec{z} \wedge \vec{x} = \vec{y}$ et $\vec{z} \wedge \vec{y} = -\vec{x}$, on reconnaît un produit vectoriel, avec $\vec{\Omega} = \Omega_z \, \vec{z}$ :

  $$\frac{\mathrm{d}\overrightarrow{AB}}{\mathrm{d}t} = \vec{\Omega} \wedge \overrightarrow{AB}$$

- [4] Échanger les deux facteurs change le signe, et $\overrightarrow{BA} = -\overrightarrow{AB}$. Les deux signes se compensent : $\vec{\Omega} \wedge \overrightarrow{AB} = \overrightarrow{BA} \wedge \vec{\Omega}$.
- [1] On obtient la relation :

  $$\vec{V}(B) = \vec{V}(A) + \overrightarrow{BA} \wedge \vec{\Omega}$$

::::

**Conclusion.** Tous les termes sont en m/s. Le vecteur $\vec{\Omega}$ ne dépend pas des points choisis. La relation reste vraie dans l'espace : la source la démontre avec la formule de Bour, qui dérive un vecteur dans deux repères.

**Source.** [Michaël Baudoin, *Rappels de cinématique du solide*, université de Lille, partie « Formule du transport du vecteur vitesse »](https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/michael_baudoin/C2MI.pdf)

:::

**Ce que cela représente.**

- **Données.** La vitesse d'un point $A$ et le vecteur $\vec{\Omega}$ d'un même solide.
- **Résultat.** $\vec{V}(B) = \vec{V}(A) + \overrightarrow{BA} \wedge \vec{\Omega}$ : on part de la vitesse de $A$ et l'on ajoute l'effet de la rotation.
- **Interprétation.** Si $\vec{\Omega} = \vec{0}$, tous les points ont la même vitesse : c'est une translation.

## Équiprojectivité

Les vitesses de deux points d'un même solide ont la même projection sur la droite qui les joint :

$$\vec{V}(A \in S / \mathcal{R}) \cdot \overrightarrow{AB} = \vec{V}(B \in S / \mathcal{R}) \cdot \overrightarrow{AB}$$

- $A$ et $B$ sont deux points du **même** solide $S$ ;
- le point entre les deux vecteurs désigne le [produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md).

Par exemple, $A$ avance à 2 m/s dans l'axe d'une barre $AB$. La vitesse de $B$ a donc aussi une composante de 2 m/s le long de la barre.

::: demonstration L'équiprojectivité

**Données.** Deux points $A$ et $B$ d'un solide indéformable : la distance $AB$ est constante.

**On cherche.** Une relation entre les vitesses de $A$ et de $B$.

**Raisonnement.** Démonstration directe : on dérive par rapport au temps le carré de la distance, qui est constant.

:::: calcul Dériver une distance constante
- [2] Le carré de la distance est le produit scalaire du vecteur par lui-même :

  $$\overrightarrow{AB} \cdot \overrightarrow{AB} = AB^2$$

- [3] $AB^2$ est constant, sa dérivée est nulle. Le produit scalaire se dérive comme un produit :

  $$2 \, \overrightarrow{AB} \cdot \frac{\mathrm{d}\overrightarrow{AB}}{\mathrm{d}t} = 0$$

- [4] Comme $\overrightarrow{AB} = \overrightarrow{OB} - \overrightarrow{OA}$, avec $O$ fixe, sa dérivée est la différence des vitesses :

  $$\overrightarrow{AB} \cdot \left(\vec{V}(B) - \vec{V}(A)\right) = 0$$

- [1] On développe et l'on sépare les deux termes :

  $$\vec{V}(A) \cdot \overrightarrow{AB} = \vec{V}(B) \cdot \overrightarrow{AB}$$

::::

**Conclusion.** En divisant par la longueur $AB$, on lit que les deux projections, en m/s, sont égales : les points ne se rapprochent pas et ne s'éloignent pas.

**Source.** [Pierre Stephan, *Cinématique du solide*, université Toulouse 2, partie « Torseur cinématique »](https://moodle.luniversitenumerique.fr/pluginfile.php/57450/mod_page/content/7/cinematique-du-solide.pdf) pour l'énoncé de la propriété.

:::

**Ce que cela représente.**

- **Données.** Deux points $A$ et $B$ d'un même solide indéformable.
- **Méthode.** $AB = \text{constante}$ : les deux points ne peuvent ni se rapprocher ni s'éloigner.
- **Résultat.** $\vec{V}(A) \cdot \overrightarrow{AB} = \vec{V}(B) \cdot \overrightarrow{AB}$ : même projection sur la droite $(AB)$.
- **Interprétation.** Si l'on connaît la vitesse d'un point et la **direction** de la vitesse d'un autre, on trouve la valeur de cette dernière, sauf si elle est perpendiculaire à $(AB)$.

## Roulement sans glissement et centre instantané de rotation

Un solide 1 roule sans glisser sur un solide 0 quand le point de 1 situé au contact $I$ n'a pas de vitesse par rapport à 0 :

$$\vec{V}(I \in 1 / 0) = \vec{0}$$

Dans un mouvement plan avec rotation, un point de vitesse nulle s'appelle le **centre instantané de rotation** (CIR). La vitesse de tout point $M$ du solide est alors perpendiculaire à $IM$ et vaut :

$$V(M) = IM \times \omega$$

- $I$ est le centre instantané de rotation du mouvement de 1 par rapport à 0 ;
- $IM$ est la distance du point au CIR, en m ;
- $\omega$ est la valeur de la vitesse angulaire de 1 par rapport à 0, en rad/s.

Par exemple, un point à 0,5 m du CIR d'un solide qui tourne à 4 rad/s va à $0{,}5 \times 4 = 2$ m/s.

::: demonstration La vitesse à partir du centre instantané de rotation

**Données.** Un solide est en mouvement plan, avec $\vec{\Omega} = \Omega_z \, \vec{z}$ non nul. À l'instant étudié, la vitesse de son point $I$ est nulle.

**On cherche.** La vitesse d'un autre point $M$, et la façon de construire $I$.

**Raisonnement.** Démonstration directe : on applique la relation de changement de point entre $I$ et $M$.

:::: calcul Vitesse de M
- [3] On part du point $I$ :

  $$\vec{V}(M) = \vec{V}(I) + \overrightarrow{MI} \wedge \vec{\Omega}$$

- [4] Le premier terme est nul :

  $$\vec{V}(M) = \overrightarrow{MI} \wedge \vec{\Omega}$$

- [4] Le produit vectoriel est perpendiculaire à $\overrightarrow{MI}$. Comme $\overrightarrow{MI}$, dans le plan, et $\vec{z}$ sont perpendiculaires, sa norme est le produit des deux normes.
- [1] En notant $\omega$ la valeur absolue de $\Omega_z$ :

  $$V(M) = IM \times \omega$$

::::

**Construction.** La vitesse de $M$ est perpendiculaire à $IM$. Le CIR est donc sur la perpendiculaire à $\vec{V}(M)$ menée par $M$. Deux points dont les vitesses ne sont pas parallèles donnent deux droites, qui se coupent en $I$.

**Conclusion.** La vitesse, en m/s, est proportionnelle à la distance au CIR. Le CIR change en général d'un instant à l'autre.

**Source.** [Pierre Stephan, *Cinématique du solide*, université Toulouse 2, parties « Torseur cinématique » et « Cinématique du contact – Roulement sans glissement »](https://moodle.luniversitenumerique.fr/pluginfile.php/57450/mod_page/content/7/cinematique-du-solide.pdf)

:::

**Ce que cela représente.**

- **Données.** Un solide 1 qui roule sans glisser sur un solide 0, avec un point de contact $I$.
- **Méthode.** Roulement sans glissement : $\vec{V}(I \in 1 / 0) = \vec{0}$ ; à cet instant, le solide 1 tourne autour de $I$.
- **Résultat.** $V(M) = IM \times \omega$ pour tout point $M$ du solide 1.
- **Interprétation.** Le point le plus éloigné du CIR est le plus rapide : c'est le haut de la roue, qui va deux fois plus vite que le centre.

![Roue qui roule sans glisser : le point de contact I est le centre instantané de rotation ; le centre avance à v, le point haut à 2 v, le point avant à √2 v, chaque vitesse étant perpendiculaire à la droite qui le joint à I](img/cin-cir.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\mathcal{R}$ | repère par rapport auquel on décrit le mouvement | bâti de la presse |
| $\vec{V}(M \in S / \mathcal{R})$ | vitesse du point $M$ de $S$ par rapport à $\mathcal{R}$, en m/s | coulisseau d'une presse |
| $\vec{\Omega}(S / \mathcal{R})$ | vecteur vitesse angulaire, en rad/s | manivelle à ≈ 62,8 rad/s |
| $N$ | fréquence de rotation, en tr/min | broche à ≈ 796 tr/min |
| $R$ | distance du point à l'axe, en m | manivelle de 0,05 m |
| $\Gamma_n$ | accélération normale, en m/s² | bout de manivelle : ≈ 197 m/s² |
| $V_c$ | vitesse de coupe, en m/min | 200 m/min dans l'exercice 2 |
| $I$ | centre instantané de rotation | contact d'une roue de chariot |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    T["Champ de pesanteur,<br/>plan incliné (Tle)"] --> C["Cinématique<br/>du solide (BUT)"]
    S["Statique : torseurs,<br/>transport (BUT)"] --> C
    D["Dérivées<br/>(mathématiques)"] --> C
    C --> Y["Dynamique<br/>du solide (BUT)"]
    C --> M["Mécanismes,<br/>lois entrée-sortie"]
    click T href "mouvement-parabolique-plan-incline.md"
    click S href "../fil-1-forces-equilibre/statique-solide-liaisons.md"
    click D href "../../mathematiques/fil-1-linearite/derivees-differentielles.md"
    click Y href "dynamique-solide.md"
```

En Terminale, le [vecteur vitesse](mouvement-parabolique-plan-incline.md) d'un **point** se calculait par dérivation de ses coordonnées. Ici, on passe au **solide** : un seul torseur décrit les vitesses de tous ses points. L'outil de transport est celui de la [statique](../fil-1-forces-equilibre/statique-solide-liaisons.md).

La [dynamique du solide](dynamique-solide.md) reliera ensuite ces mouvements aux actions mécaniques qui les produisent, en translation comme en rotation.

# Exemple travaillé

**La manivelle d'une presse.** Une manivelle $OA$ de 50 mm tourne à 600 tr/min autour d'un axe fixe passant par $O$. On cherche la vitesse angulaire, puis la vitesse du point $A$ et celle du point $B$ situé à mi-longueur. On calcule enfin l'accélération de $A$, dont dépendent les efforts dans les articulations.

**Étape 1, convertir la fréquence de rotation.**

$$\omega = \frac{2 \pi N}{60} = \frac{2 \pi \times 600}{60} \approx 62{,}8 \text{ rad/s}$$

**Étape 2, calculer les vitesses.** Les deux points ont la même vitesse angulaire, à des distances différentes de l'axe :

$$V_A = 0{,}050 \times 62{,}8 = 3{,}14 \text{ m/s} \qquad V_B = 0{,}025 \times 62{,}8 = 1{,}57 \text{ m/s}$$

**Étape 3, calculer l'accélération de A.** La vitesse angulaire est constante, donc $\Gamma_t = 0$. Il reste l'accélération normale, dirigée de $A$ vers $O$ :

$$\Gamma_n = R \, \omega^2 = 0{,}05 \times 62{,}8^2 \approx 197 \text{ m/s}^2$$

**Étape 4, contrôler et interpréter.** En un tour, $A$ parcourt $2 \pi \times 0{,}05 \approx 0{,}314$ m, et la manivelle fait 10 tours par seconde : on retrouve 3,14 m/s. L'accélération vaut environ 20 fois celle de la pesanteur. Pour faire tourner une masse de 1 kg placée en $A$, il faut une force d'environ 197 N vers l'axe.

![Manivelle de 50 mm à 600 tr/min : vitesse ≈ 3,14 m/s en A et ≈ 1,57 m/s en B, perpendiculaires à OA ; accélération de A dirigée vers O, ≈ 197 m/s²](img/cin-graphe-ex.svg)

**Sur le schéma.**

- **Vecteurs bleus.** Ils sont perpendiculaires à la manivelle ; celui de $A$ est deux fois plus long que celui de $B$ : même vitesse angulaire, distance double.
- **Flèche orange.** Elle est dirigée vers l'axe : c'est l'accélération normale.
- **Interprétation.** Un point peut avoir une vitesse de valeur constante et une accélération non nulle : la direction de sa vitesse change.

# Pièges classiques

> **Piège classique** : garder des tours par minute dans $V = R \, \omega$. **Copie fautive :** « $V = 0{,}05 \times 600 = 30$ m/s ». **Diagnostic :** $\omega$ doit être en rad/s ; le résultat est environ 9,5 fois trop grand. **Correction :** $\omega = 2 \pi \times 600 / 60 \approx 62{,}8$ rad/s, donc $V \approx 3{,}14$ m/s.

> **Piège n°2** : oublier à quel solide appartient le point. **Copie fautive :** « la roue avance à 1,2 m/s, donc son point de contact aussi ». **Diagnostic :** c'est l'endroit du contact qui avance, pas le point de la roue. **Correction :** en roulement sans glissement, $\vec{V}(I \in \text{roue} / \text{rail}) = \vec{0}$.

> **Piège n°3** : utiliser la vitesse angulaire d'une autre pièce. **Copie fautive :** « la manivelle tourne à 62,8 rad/s, donc la bielle aussi ». **Diagnostic :** chaque solide a son vecteur vitesse angulaire. **Correction :** on transporte la vitesse dans un même solide. À 60°, la bielle de l'exercice 6 ne tourne qu'à environ 8,04 rad/s.

> **Piège n°4** : mesurer la distance au centre de la roue, et non au CIR. **Copie fautive :** « le point haut est à 0,1 m du centre, donc $V = 0{,}1 \times 12 = 1{,}2$ m/s ». **Diagnostic :** le centre de la roue avance lui aussi. **Correction :** le CIR est au contact, à 0,2 m, donc $V = 0{,}2 \times 12 = 2{,}4$ m/s.

> **Piège n°5** : égaler les vitesses au lieu de leurs projections. **Copie fautive :** « la bielle est rigide, donc $V_B = V_A \approx 3{,}14$ m/s à 60° ». **Diagnostic :** seules les projections sur la droite $(AB)$ sont égales. **Correction :** les projections valent toutes deux 3,00 m/s, et $V_B \approx 3{,}07$ m/s.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La vitesse au bord d'un disque de tronçonneuse

**Difficulté : 1/5**

**Énoncé.** Une tronçonneuse portative tourne à 6600 tr/min. On y monte un disque de diamètre 230 mm qui porte l'inscription « 80 m/s » : c'est la vitesse maximale permise au bord du disque.

1. Calculer la vitesse angulaire $\omega$ du disque, en rad/s.
2. Calculer la vitesse d'un point du bord du disque neuf. Cette vitesse est-elle permise ?
3. Usé, le disque ne mesure plus que 180 mm. Que devient la vitesse au bord ?

**Solution**

1. **Vitesse angulaire.** $\omega = 2 \pi \times 6600 / 60 \approx 691$ rad/s.
2. **Disque neuf.** Le bord est à $R = 0{,}115$ m de l'axe : $V = R \, \omega \approx 79{,}5$ m/s, sous la limite de 80 m/s. Elle est permise, de justesse.
3. **Disque usé.** Avec $R = 0{,}09$ m, $V \approx 62{,}2$ m/s : à fréquence de rotation égale, la vitesse au bord baisse avec le diamètre.

::: demonstration

**Données.** $N = 6600$ tr/min ; $D = 230$ mm, puis $D' = 180$ mm ; limite de 80 m/s.

**On cherche.** La vitesse angulaire, puis la vitesse d'un point du bord.

**Raisonnement.** Démonstration directe : on convertit la fréquence de rotation, puis on applique $V = R \, \omega$ à un point du bord, à la distance $D / 2$ de l'axe.

**Étape 1, formules littérales.** Un tour vaut $2 \pi$ radians et une minute vaut 60 s :

$$\omega = \frac{2 \pi N}{60} \qquad V = \frac{D}{2} \, \omega$$

**Étape 2, disque neuf.** Le rayon vaut $0{,}230 / 2 = 0{,}115$ m :

$$\omega = \frac{2 \pi \times 6600}{60} \approx 691{,}2 \text{ rad/s} \qquad V \approx 0{,}115 \times 691{,}2 \approx 79{,}5 \text{ m/s}$$

**Étape 3, disque usé.** Le rayon vaut $0{,}180 / 2 = 0{,}09$ m, et $\omega$ ne change pas :

$$V' \approx 0{,}09 \times 691{,}2 \approx 62{,}2 \text{ m/s}$$

**Conclusion.** Le bord du disque neuf va à 79,5 m/s, sous la limite de 80 m/s. Usé, le disque ne donne plus que 62,2 m/s.

:::

```python run
from math import pi

SPEED_RPM = 6600          # fréquence de rotation, en tr/min
SECONDS_PER_MINUTE = 60
MAX_RIM_SPEED = 80        # vitesse périphérique maximale du disque, en m/s
DIAMETERS_MM = (230, 180) # disque neuf, puis disque usé
MM_PER_M = 1000


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


omega = 2 * pi * SPEED_RPM / SECONDS_PER_MINUTE
print(f"ω = {fr(omega)} rad/s")
for diameter in DIAMETERS_MM:
    radius = diameter / 2 / MM_PER_M
    rim_speed = radius * omega
    verdict = "permis" if rim_speed <= MAX_RIM_SPEED else "interdit"
    print(f"Ø {diameter} mm : V = {fr(rim_speed)} m/s ({verdict})")
```

![Exercice 1 : disque de 230 mm tournant à 6600 tr/min, soit ω ≈ 691 rad/s ; la vitesse d'un point du bord, perpendiculaire au rayon, vaut ≈ 79,5 m/s, sous la limite de 80 m/s ; au diamètre 180 mm, ≈ 62,2 m/s](img/cin-disque.svg)

**Sur le schéma.**

- **Flèche bleue.** Elle part d'un point du bord, perpendiculaire au rayon : c'est la vitesse de 79,5 m/s.
- **Cercle pointillé.** Il marque le bord du disque usé, où la flèche plus courte vaut 62,2 m/s.
- **Interprétation.** Tous les points tournent à la même vitesse angulaire ; le bord est le plus rapide, c'est donc lui que l'on compare à la limite.

## Exercice 2 — Fréquence de rotation en tournage

**Difficulté : 2/5**

On **chariote** un arbre en acier de diamètre 80 mm : l'outil avance le long de l'axe et la pièce tourne. La **vitesse de coupe**, vitesse de la surface usinée devant l'outil, est conseillée à 200 m/min.

1. Calculer la fréquence de rotation $N$ à programmer.
2. On **dresse** ensuite la face de l'arbre : l'outil va du bord vers l'axe. On ne change pas $N$. Quelle est la vitesse de coupe au diamètre 20 mm ?
3. Quelle fréquence faudrait-il au diamètre 20 mm pour retrouver 200 m/min ? Conclure sur l'intérêt de la fonction « vitesse de coupe constante » des tours à commande numérique.

**Solution**

1. La vitesse de coupe est la vitesse d'un point de la surface usinée, à la distance $D/2$ de l'axe :

   $$N = \frac{1000 \, V_c}{\pi D} = \frac{1000 \times 200}{\pi \times 80} \approx 796 \text{ tr/min}$$

2. À fréquence constante, la vitesse de coupe est proportionnelle au diamètre : au diamètre 20 mm, elle tombe à environ 50 m/min.

3. Il faudrait $N \approx 3183$ tr/min. Pendant un dressage, le diamètre diminue sans cesse. La commande numérique augmente donc $N$ au fur et à mesure pour garder la vitesse de coupe. Près de l'axe, elle atteint la fréquence maximale de la broche, et la vitesse de coupe finit par baisser.

::: demonstration

**Données.** $V_c = 200$ m/min ; diamètre usiné $D = 80$ mm, puis $D' = 20$ mm.

**On cherche.** La fréquence $N$ au diamètre $D$, la vitesse de coupe $V_c'$ au diamètre $D'$, puis la fréquence $N'$ qui rétablit $V_c$.

**Raisonnement.** Démonstration directe : on écrit la vitesse d'un point de la surface usinée, puis on passe aux unités de l'atelier.

**Étape 1, vitesse d'un point de la surface.** $V = R \, \omega$ avec $R = D / 2$ et $\omega = 2 \pi N / 60$. Le 2 se simplifie :

$$V = \frac{D}{2} \times \frac{2 \pi N}{60} = \frac{\pi D N}{60} \quad \text{(D en m, V en m/s)}$$

**Étape 2, unités d'atelier.** Avec $D$ en mm, le diamètre vaut $D / 1000$ en mètres ; avec $V_c$ en m/min, $V_c = 60 \, V$. Le 60 se simplifie :

$$V_c = \frac{\pi D N}{1000}$$

**Étape 3, isoler la fréquence.** On multiplie les deux membres par 1000, puis on les divise par $\pi \, D$ :

$$N = \frac{1000 \, V_c}{\pi \, D}$$

**Étape 4, au diamètre $D'$.** La fréquence $N$ donne $V_c'$, et l'on trouve $N'$ avec la formule de l'étape 3 :

$$V_c' = \frac{\pi D' N}{1000} \qquad N' = \frac{1000 \, V_c}{\pi \, D'}$$

**Étape 5, application numérique au diamètre 80 mm.**

$$N = \frac{1000 \times 200}{\pi \times 80} \approx 796 \text{ tr/min}$$

**Étape 6, application numérique au diamètre 20 mm.**

$$V_c' = \frac{\pi \times 20 \times 796}{1000} \approx 50{,}0 \text{ m/min} \qquad N' = \frac{1000 \times 200}{\pi \times 20} \approx 3183 \text{ tr/min}$$

**Conclusion.** $N \approx 796$ tr/min ; au diamètre 20 mm, la coupe tombe à $V_c' \approx 50$ m/min, et il faudrait $N' \approx 3183$ tr/min.

:::

```python run
from math import pi

CUTTING_SPEED = 200       # vitesse de coupe conseillée, en m/min
DIAMETER = 80             # diamètre de l'arbre, en mm
MM_PER_M = 1000           # diamètres en mm, vitesse de coupe en m/min
FACING_DIAMETERS = (80, 60, 40, 20)   # pendant le dressage, en mm


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


exact_rpm = MM_PER_M * CUTTING_SPEED / (pi * DIAMETER)
rpm = round(exact_rpm)    # fréquence programmée sur le tour
print(f"N = {fr(exact_rpm)} tr/min, arrondi à {rpm} tr/min")
for diameter in FACING_DIAMETERS:
    speed = pi * diameter * rpm / MM_PER_M              # N constant
    needed_rpm = MM_PER_M * CUTTING_SPEED / (pi * diameter)
    print(f"Ø {diameter} mm : Vc = {fr(speed)} m/min à N constant ; "
          f"N nécessaire = {fr(needed_rpm, 0)} tr/min")
```

![Vitesse de coupe en fonction du diamètre à ≈ 796 tr/min : droite passant par l'origine, 200 m/min au diamètre 80, ≈ 50 m/min au diamètre 20 ; il faudrait ≈ 3183 tr/min au diamètre 20](img/cin-graphe-ex1.svg)

**Sur le graphe.**

- **Droite bleue.** À fréquence de rotation constante, la vitesse de coupe est une fonction linéaire du diamètre : la droite passe par l'origine.
- **Droite verte.** C'est la vitesse conseillée ; la droite bleue ne la coupe qu'au diamètre 80 mm.
- **Interprétation.** Au diamètre 20 mm, l'outil coupe quatre fois moins vite que la valeur conseillée.

## Exercice 3 — Une roue de chariot

**Difficulté : 3/5**

Une roue de diamètre 200 mm roule sans glisser sur un rail horizontal ; son centre $C$ avance à 1,2 m/s vers la droite. On prend $\vec{x}$ vers la droite, $\vec{y}$ vers le haut, $\vec{z}$ perpendiculaire à la figure et dirigé vers le lecteur.

1. Calculer la vitesse angulaire de la roue et donner le vecteur $\vec{\Omega}(\text{roue} / \text{rail})$.
2. Quelle est la vitesse du point de contact $I$ de la roue ?
3. Calculer, par la relation de changement de point, la vitesse du point haut $H$ et du point avant $M$, situé à la hauteur du centre.

**Solution**

1. La roue tourne autour de $I$, le CIR : $V_C = IC \times \omega$, d'où $\omega = 1{,}2 / 0{,}1 = 12$ rad/s. Pour avancer vers la droite, la roue tourne dans le sens horaire : $\vec{\Omega} = -12 \, \vec{z}$ rad/s.

2. Roulement sans glissement : $\vec{V}(I \in \text{roue} / \text{rail}) = \vec{0}$.

3. On trouve $\vec{V}(H) = 2{,}4 \, \vec{x}$ m/s, le double du centre, et $\vec{V}(M) = 1{,}2 \, \vec{x} - 1{,}2 \, \vec{y}$ m/s, de valeur $1{,}2 \sqrt{2} \approx 1{,}70$ m/s, dirigée vers l'avant et vers le bas. Chaque vitesse est perpendiculaire à la droite qui joint le point à $I$.

::: demonstration

**Données.** Rayon $r = 0{,}1$ m ; $\vec{V}(C) = v \, \vec{x}$ avec $v = 1{,}2$ m/s ; roulement sans glissement en $I$, donc $\vec{V}(I) = \vec{0}$.

**On cherche.** La vitesse angulaire de la roue, puis les vitesses de $H$ et de $M$.

**Raisonnement.** Démonstration directe : on applique la relation de changement de point entre $I$ et chacun des trois points, avec $\vec{\Omega} = \Omega_z \, \vec{z}$.

**Étape 1, vitesse angulaire.** Entre $I$ et $C$, avec $\overrightarrow{CI} = -r \, \vec{y}$ et $\vec{V}(I) = \vec{0}$ :

$$\vec{V}(C) = \vec{V}(I) + \overrightarrow{CI} \wedge \vec{\Omega} = -r \, \Omega_z \, (\vec{y} \wedge \vec{z})$$

La base est directe, donc $\vec{y} \wedge \vec{z} = \vec{x}$. On identifie avec $\vec{V}(C) = v \, \vec{x}$ :

$$v = -r \, \Omega_z \quad \text{donc} \quad \Omega_z = -\frac{v}{r}$$

**Étape 2, point haut.** Avec $\overrightarrow{HI} = -2 \, r \, \vec{y}$, puis $-r \, \Omega_z = v$ :

$$\vec{V}(H) = \overrightarrow{HI} \wedge \vec{\Omega} = -2 \, r \, \Omega_z \, \vec{x} = 2 \, v \, \vec{x}$$

**Étape 3, point avant.** Avec $\overrightarrow{MI} = -r \, \vec{x} - r \, \vec{y}$ :

$$\vec{V}(M) = (-r \, \vec{x} - r \, \vec{y}) \wedge (\Omega_z \, \vec{z})$$

On distribue le produit vectoriel, avec $\vec{x} \wedge \vec{z} = -\vec{y}$ et $\vec{y} \wedge \vec{z} = \vec{x}$ :

$$\vec{V}(M) = -r \, \Omega_z \, \vec{x} + r \, \Omega_z \, \vec{y} = v \, \vec{x} - v \, \vec{y}$$

La norme vient du théorème de Pythagore :

$$\|\vec{V}(M)\| = \sqrt{v^2 + v^2} = v \sqrt{2}$$

**Étape 4, application numérique.**

$$\Omega_z = -\frac{1{,}2}{0{,}1} = -12 \text{ rad/s} \qquad V(H) = 2 \times 1{,}2 = 2{,}4 \text{ m/s} \qquad V(M) = 1{,}2 \sqrt{2} \approx 1{,}70 \text{ m/s}$$

**Conclusion.** $\Omega_z = -12$ rad/s : la roue tourne dans le sens horaire. $V(H) = 2{,}4$ m/s, et $V(M) \approx 1{,}70$ m/s, perpendiculaire à $IM$.

:::

```python run
def cross(u, v):
    """Produit vectoriel u ∧ v, en base orthonormée directe."""
    return (u[1] * v[2] - u[2] * v[1],
            u[2] * v[0] - u[0] * v[2],
            u[0] * v[1] - u[1] * v[0])


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


RADIUS = 0.1              # rayon de la roue, en m
CENTER_SPEED = 1.2        # vitesse du centre C, en m/s
OMEGA = (0, 0, -CENTER_SPEED / RADIUS)    # roulement sans glissement
CONTACT = (0, -RADIUS, 0)                 # point I, de vitesse nulle
POINTS = (("C", (0, 0, 0)), ("H", (0, RADIUS, 0)), ("M", (RADIUS, 0, 0)))

for name, point in POINTS:
    to_contact = tuple(i - p for i, p in zip(CONTACT, point))
    # V(P) = V(I) + PI ∧ Ω, avec V(I) = 0 ; « + 0.0 » évite « -0,00 »
    speed = tuple(c + 0.0 for c in cross(to_contact, OMEGA))
    norm = (speed[0] ** 2 + speed[1] ** 2) ** 0.5
    print(f"V({name}) = ({fr(speed[0])} ; {fr(speed[1])}) m/s, "
          f"valeur {fr(norm)} m/s")
```

![Roue de diamètre 200 mm roulant sans glisser à 1,2 m/s : ω = 12 rad/s ; I immobile, centre 1,2 m/s, point haut 2,4 m/s, point avant ≈ 1,70 m/s vers l'avant et vers le bas](img/cin-graphe-ex2.svg)

**Sur le schéma.**

- **Point rouge.** À cet instant, le point de contact $I$ de la roue est immobile et toute la roue tourne autour de lui.
- **Point haut.** Le plus éloigné de $I$, il va deux fois plus vite que le centre.
- **Point avant.** Sa vitesse est perpendiculaire au segment pointillé $IM$.
- **Interprétation.** Le calcul vectoriel et la construction autour du CIR donnent le même résultat.

## Exercice 4 — Le démarrage d'une broche

**Difficulté : 3/5**

**Énoncé.** La broche d'un centre d'usinage démarre et passe de 0 à 3000 tr/min en 2 s, avec une accélération angulaire constante. Un mandrin, la pièce qui serre l'outil, est fixé sur la broche ; son rayon est de 80 mm.

1. Calculer la vitesse angulaire finale et l'accélération angulaire $\dot{\omega}$ ; le point sur la lettre désigne la dérivée par rapport au temps.
2. Combien de tours la broche fait-elle pendant le démarrage ?
3. À la fin du démarrage, juste avant que la vitesse ne se stabilise, calculer la vitesse d'un point du bord du mandrin et les deux composantes de son accélération.

**Solution**

1. **Vitesses.** $\omega_f = 2 \pi \times 3000 / 60 \approx 314{,}16$ rad/s ; $\dot{\omega} \approx 314{,}16 / 2 \approx 157{,}1$ rad/s².
2. **Nombre de tours.** L'angle balayé vaut $\theta \approx 0{,}5 \times 157{,}1 \times 2^2 = 314{,}2$ rad, soit 50 tours.
3. **Bord du mandrin.** $V \approx 0{,}08 \times 314{,}16 \approx 25{,}1$ m/s ; $\Gamma_t \approx 0{,}08 \times 157{,}1 \approx 12{,}6$ m/s² ; $\Gamma_n \approx 0{,}08 \times 314{,}16^2 \approx 7896$ m/s². L'accélération normale est plus de 600 fois plus grande que l'accélération tangentielle.

::: demonstration

**Données.** $\omega(0) = 0$ et $\theta(0) = 0$ ; $N_f = 3000$ tr/min atteints à $t_f = 2$ s ; accélération angulaire $\dot{\omega}$ constante ; $R = 0{,}08$ m.

**On cherche.** $\dot{\omega}$, l'angle balayé, puis la vitesse et l'accélération d'un point du bord à $t_f$.

**Raisonnement.** Démonstration directe : l'accélération angulaire est constante, on prend deux primitives successives, comme pour un mouvement rectiligne uniformément accéléré.

:::: calcul Vitesse angulaire et angle balayé
- [3] $\dot{\omega}$ est constante et $\omega(0) = 0$. Une primitive donne :

  $$\omega(t) = \dot{\omega} \, t$$

- [2] À la fin du démarrage, $\omega(t_f) = \omega_f$, d'où l'accélération angulaire :

  $$\dot{\omega} = \frac{\omega_f}{t_f}$$

- [4] $\omega$ est la dérivée de $\theta$, et une primitive de $t$ est $t^2 / 2$. Comme $\theta(0) = 0$ :

  $$\theta(t) = \frac{1}{2} \, \dot{\omega} \, t^2$$

- [1] À la fin du démarrage :

  $$\theta(t_f) = \frac{1}{2} \, \dot{\omega} \, t_f^2 = \frac{\omega_f \, t_f}{2}$$

::::

**Étape 2, bord du mandrin.** La composante tangentielle vient de la variation de $\omega$, la composante normale de la rotation elle-même :

$$V = R \, \omega_f \qquad \Gamma_t = R \, \dot{\omega} \qquad \Gamma_n = R \, \omega_f^2$$

**Étape 3, application numérique pour la rotation.**

$$\omega_f = \frac{2 \pi \times 3000}{60} \approx 314{,}16 \text{ rad/s} \qquad \dot{\omega} \approx \frac{314{,}16}{2} \approx 157{,}1 \text{ rad/s}^2$$

L'angle balayé vaut $314{,}16 \times 2 / 2 = 314{,}16$ rad. Un tour vaut $2 \pi$ rad, ce qui fait 50 tours.

**Étape 4, application numérique au bord.** La vitesse vaut $V \approx 0{,}08 \times 314{,}16 \approx 25{,}1$ m/s, et l'accélération :

$$\Gamma_t \approx 0{,}08 \times 157{,}1 \approx 12{,}6 \text{ m/s}^2 \qquad \Gamma_n \approx 0{,}08 \times 314{,}16^2 \approx 7896 \text{ m/s}^2$$

**Conclusion.** La broche accélère de 157,1 rad/s² et fait 50 tours. Au bord du mandrin, $V \approx 25{,}1$ m/s, $\Gamma_t \approx 12{,}6$ m/s² et $\Gamma_n \approx 7896$ m/s².

:::

```python run
from math import pi

FINAL_RPM = 3000          # fréquence atteinte, en tr/min
START_TIME = 2            # durée du démarrage, en s
RADIUS = 0.08             # rayon du mandrin, en m
SECONDS_PER_MINUTE = 60


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


omega_final = 2 * pi * FINAL_RPM / SECONDS_PER_MINUTE
angular_acceleration = omega_final / START_TIME
angle = 0.5 * angular_acceleration * START_TIME ** 2
rim_speed = RADIUS * omega_final
tangential = RADIUS * angular_acceleration
normal = RADIUS * omega_final ** 2
print(f"ω final = {fr(omega_final, 2)} rad/s")
print(f"accélération angulaire = {fr(angular_acceleration)} rad/s²")
print(f"angle balayé = {fr(angle, 2)} rad, "
      f"soit {fr(angle / (2 * pi), 0)} tours")
print(f"bord : V = {fr(rim_speed)} m/s ; Γt = {fr(tangential)} m/s² ; "
      f"Γn = {fr(normal, 0)} m/s²")
```

![Exercice 4 : vitesse angulaire de la broche en fonction du temps, droite de 0 à ≈ 314,2 rad/s en 2 s, pente 157,1 rad/s² ; l'aire du triangle sous la droite vaut ≈ 314,2 rad, soit 50 tours](img/cin-broche.svg)

**Sur le graphe.**

- **Droite bleue.** La vitesse angulaire croît de 157,1 rad/s chaque seconde : c'est la pente.
- **Aire bleue.** Le triangle sous la droite vaut l'angle balayé, ≈ 314,2 rad, soit 50 tours.
- **Interprétation.** Comme en translation, l'aire sous la courbe de vitesse donne le déplacement, ici un angle.

## Exercice 5 — Une barre guidée par deux coulisseaux

**Difficulté : 4/5**

**Énoncé.** Sur un manipulateur, une barre $AB$ de longueur $L = 0{,}6$ m relie deux coulisseaux. Le coulisseau $A$ est guidé sur l'axe horizontal $(O, \vec{x})$, le coulisseau $B$ sur l'axe vertical $(O, \vec{y})$. À l'instant étudié, la barre fait 30° avec l'horizontale, $A$ est à droite de $O$, et $B$ au-dessus. $A$ s'éloigne de $O$ à 0,5 m/s.

1. Construire le centre instantané de rotation $I$ de la barre et donner ses coordonnées.
2. En déduire la vitesse angulaire de la barre et son sens.
3. Calculer la vitesse du coulisseau $B$ et celle du milieu $M$ de la barre.
4. Contrôler la vitesse de $B$ par équiprojectivité.

**Solution**

1. **CIR.** La vitesse de $A$ est horizontale, donc $I$ est sur la verticale de $A$ ; celle de $B$ est verticale, donc $I$ est sur l'horizontale de $B$. Avec $A \approx (0{,}520 \,;\, 0)$ et $B = (0 \,;\, 0{,}300)$, on trouve $I \approx (0{,}520 \,;\, 0{,}300)$.
2. **Vitesse angulaire.** $\omega = V_A / IA = 0{,}5 / 0{,}3 \approx 1{,}667$ rad/s, dans le sens trigonométrique.
3. **Vitesses.** $V_B = IB \times \omega \approx 0{,}5196 \times 1{,}667 \approx 0{,}866$ m/s, vers le bas. $M$ est à $L / 2 = 0{,}3$ m de $I$, comme $A$ : $V_M = V_A = 0{,}5$ m/s.
4. **Contrôle.** Les projections de $\vec{V}(A)$ et de $\vec{V}(B)$ sur la barre, orientée de $A$ vers $B$, valent toutes deux environ $-0{,}433$ m/s.

::: demonstration

**Données.** $L = 0{,}6$ m ; angle de la barre avec l'horizontale $\varphi = 30°$ ; $\vec{V}(A) = V_A \, \vec{x}$ avec $V_A = 0{,}5$ m/s ; $\vec{V}(B)$ portée par $\vec{y}$.

**On cherche.** Le CIR, la vitesse angulaire de la barre, les vitesses de $B$ et de $M$.

**Raisonnement.** Démonstration directe : le CIR est à l'intersection des perpendiculaires aux vitesses ; chaque vitesse vaut la distance au CIR multipliée par $\omega$.

**Étape 1, construire le CIR.** La perpendiculaire en $A$ à $\vec{V}(A)$ est verticale ; la perpendiculaire en $B$ à $\vec{V}(B)$ est horizontale. Elles se coupent en $I$, et $OAIB$ est un rectangle.

:::: calcul Vitesse angulaire et vitesses
- [2] Les côtés du rectangle donnent les distances au CIR :

  $$IA = OB = L \sin\varphi \qquad IB = OA = L \cos\varphi$$

- [3] $A$ tourne autour de $I$ : $V_A = IA \times \omega$. On divise par $IA$ :

  $$\omega = \frac{V_A}{L \sin\varphi}$$

- [4] Pour $B$, on multiplie la distance par la vitesse angulaire ; $L$ se simplifie :

  $$V_B = IB \times \omega = \frac{V_A \cos\varphi}{\sin\varphi}$$

- [4] Les diagonales d'un rectangle ont la même longueur et se coupent en leur milieu, donc $IM = OI / 2 = L / 2$.
- [1] La vitesse du milieu est :

  $$V_M = \frac{L}{2} \, \omega = \frac{V_A}{2 \sin\varphi}$$

::::

**Étape 2, sens des mouvements.** $A$, sous $I$, part vers la droite : la barre tourne dans le sens trigonométrique. $B$, à gauche de $I$, descend.

**Étape 3, projections sur la barre.** La direction de $A$ vers $B$ est $\vec{u} = -\cos\varphi \, \vec{x} + \sin\varphi \, \vec{y}$ :

$$\vec{V}(A) \cdot \vec{u} = -V_A \cos\varphi \qquad \vec{V}(B) \cdot \vec{u} = -V_B \sin\varphi = -V_A \cos\varphi$$

Les deux projections sont égales : l'équiprojectivité est vérifiée.

**Étape 4, application numérique.** $\sin 30° = 0{,}5$ et $\cos 30° \approx 0{,}8660$, donc $IA = 0{,}3$ m et $IB \approx 0{,}5196$ m :

$$\omega = \frac{0{,}5}{0{,}3} \approx 1{,}667 \text{ rad/s} \qquad V_B \approx \frac{0{,}5 \times 0{,}8660}{0{,}5} = 0{,}866 \text{ m/s} \qquad V_M = \frac{0{,}5}{2 \times 0{,}5} = 0{,}5 \text{ m/s}$$

**Conclusion.** $I \approx (0{,}520 \,;\, 0{,}300)$, en mètres ; $\omega \approx 1{,}67$ rad/s ; $V_B \approx 0{,}866$ m/s vers le bas ; $V_M = 0{,}5$ m/s. Les deux projections valent environ $-0{,}433$ m/s.

:::

```python run
from math import cos, sin, radians, hypot

BAR_LENGTH = 0.6          # longueur AB, en m
ANGLE_DEG = 30            # angle de la barre avec l'horizontale
SPEED_A = 0.5             # vitesse de A le long de Ox, en m/s


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


phi = radians(ANGLE_DEG)
A = (BAR_LENGTH * cos(phi), 0.0)
B = (0.0, BAR_LENGTH * sin(phi))
M = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
I = (A[0], B[1])          # intersection des perpendiculaires aux vitesses
omega = SPEED_A / hypot(A[0] - I[0], A[1] - I[1])
speed_B = omega * hypot(B[0] - I[0], B[1] - I[1])
speed_M = omega * hypot(M[0] - I[0], M[1] - I[1])
print(f"I = ({fr(I[0])} ; {fr(I[1])}) m ; ω = {fr(omega)} rad/s")
print(f"V(B) = {fr(speed_B)} m/s vers le bas ; V(M) = {fr(speed_M)} m/s")

u = ((B[0] - A[0]) / BAR_LENGTH, (B[1] - A[1]) / BAR_LENGTH)
print(f"projections sur la barre : V(A)·u = {fr(SPEED_A * u[0])} ; "
      f"V(B)·u = {fr(-speed_B * u[1])}")
```

![Exercice 5 : barre AB de 0,6 m inclinée à 30°, A sur l'axe horizontal à 0,520 m de O, B sur l'axe vertical à 0,300 m ; le CIR I est au quatrième sommet du rectangle OAIB ; V(A) = 0,5 m/s vers la droite, V(B) ≈ 0,866 m/s vers le bas, V(M) = 0,5 m/s, ω ≈ 1,67 rad/s](img/cin-barre.svg)

**Sur le schéma.**

- **Pointillés gris.** Les perpendiculaires aux vitesses de $A$ et de $B$ se coupent en $I$, le centre instantané de rotation.
- **Flèches bleues.** Chaque vitesse est perpendiculaire au segment qui joint son point à $I$, et proportionnelle à sa longueur.
- **Interprétation.** Le CIR remplace un calcul vectoriel par une construction de géométrie : $B$, plus loin de $I$ que $A$, va plus vite.

## Exercice 6 — Le coulisseau d'une presse

**Difficulté : 4/5**

Une presse mécanique transforme la rotation d'une manivelle $OA$ en translation d'un coulisseau $B$. La manivelle mesure $OA = R = 50$ mm et tourne à 600 tr/min dans le sens trigonométrique ; la bielle mesure $AB = L = 200$ mm ; le coulisseau est guidé sur l'axe $(O, \vec{x})$. On étudie la position $\theta = 60°$.

![Système bielle-manivelle de presse : manivelle OA de 50 mm tournant autour de O, bielle AB de 200 mm, coulisseau B guidé en translation sur l'axe Ox ; θ repère la manivelle](img/cin-montage.svg)

1. Calculer la vitesse $\vec{V}(A \in \text{manivelle} / \text{bâti})$ et justifier qu'elle est aussi la vitesse de $A$ en tant que point de la bielle.
2. Calculer les coordonnées de $A$ et de $B$ pour $\theta = 60°$.
3. Par équiprojectivité sur la bielle, calculer la vitesse du coulisseau.
4. Que vaut la vitesse du coulisseau pour $\theta = 90°$ ? Interpréter.

**Solution**

1. $V_A = R \, \omega = 0{,}05 \times 62{,}8 \approx 3{,}14$ m/s, perpendiculairement à $OA$. En $A$, une liaison pivot joint les deux pièces : elles tournent l'une par rapport à l'autre, sans s'écarter. Son centre a donc la même vitesse sur la manivelle et sur la bielle.

2. $A$ a pour coordonnées $(25 \,;\, 25 \sqrt{3}) \approx (25 \,;\, 43{,}3)$ mm. $B$ est sur l'axe, à la distance $L$ de $A$ : $x_B = 25 + \sqrt{200^2 - 43{,}3^2} \approx 220{,}3$ mm.

3. La projection de $\vec{V}(A)$ sur la direction de la bielle vaut environ 3,00 m/s. La vitesse de $B$, portée par $\vec{x}$, a la même projection. La bielle fait un angle d'environ 12,5° avec l'axe, dont le cosinus vaut 0,976. On trouve $V_B \approx 3{,}00 / 0{,}976 \approx 3{,}07$ m/s, vers $O$.

4. Pour $\theta = 90°$, $\vec{V}(A)$ est parallèle à l'axe, comme $\vec{V}(B)$ ; l'équiprojectivité impose alors $V_B = V_A \approx 3{,}14$ m/s. À cet instant seulement, tous les points de la bielle ont la même vitesse : elle est en **translation**. La vitesse maximale du coulisseau, ≈ 3,24 m/s, est atteinte un peu avant, vers 77° ; le programme la cherche degré par degré.

::: demonstration

**Données.** $R = 50$ mm ; $L = 200$ mm ; $N = 600$ tr/min ; $\theta = 60°$, puis $\theta = 90°$.

**On cherche.** La vitesse de $A$, les positions de $A$ et de $B$, puis la vitesse $V_{Bx}$ du coulisseau.

**Raisonnement.** Démonstration directe : on calcule la vitesse de $A$ sur la manivelle, puis on passe de $A$ à $B$ sur la bielle par équiprojectivité.

**Étape 1, vitesse de $A$.** On dérive $\overrightarrow{OA} = R \, (\cos \theta \, \vec{x} + \sin \theta \, \vec{y})$ par rapport au temps ; la dérivée de $\theta$ est $\omega$ :

$$\vec{V}(A) = R \, \omega \, (-\sin \theta \, \vec{x} + \cos \theta \, \vec{y})$$

**Étape 2, position de $B$.** $A$ a pour coordonnées $(R \cos \theta \,;\, R \sin \theta)$ et $B$ a pour coordonnées $(x_B \,;\, 0)$. La longueur de la bielle vaut $L$ :

:::: calcul Position du pied de bielle
- [2] Le carré de la distance $AB$ vaut $L^2$ :

  $$(x_B - R \cos \theta)^2 + (0 - R \sin \theta)^2 = L^2$$

- [4] Le carré d'un opposé est le même : $(0 - R \sin \theta)^2 = R^2 \sin^2 \theta$.
- [3] On retranche $R^2 \sin^2 \theta$ aux deux membres :

  $$(x_B - R \cos \theta)^2 = L^2 - R^2 \sin^2 \theta$$

- [4] $B$ est à droite de $A$ : on prend la racine carrée positive, puis on ajoute $R \cos \theta$ aux deux membres.
- [1] La position du pied de bielle est :

  $$x_B = R \cos \theta + \sqrt{L^2 - R^2 \sin^2 \theta}$$

::::

**Étape 3, vitesse de $B$.** On note $\vec{u} = \overrightarrow{AB} / L$ la direction de la bielle et $u_x$ sa coordonnée sur $\vec{x}$.

:::: calcul Équiprojectivité sur la bielle
- [3] On divise par $L$ les deux membres de l'équiprojectivité :

  $$\vec{V}(B) \cdot \vec{u} = \vec{V}(A) \cdot \vec{u}$$

- [4] $\vec{V}(B)$ n'a qu'une coordonnée, sur $\vec{x}$ :

  $$V_{Bx} \, u_x = \vec{V}(A) \cdot \vec{u}$$

- [1] On divise les deux membres par $u_x$, non nul car $L$ est plus grand que $R$ :

  $$V_{Bx} = \frac{\vec{V}(A) \cdot \vec{u}}{u_x}$$

::::

**Étape 4, cas $\theta = 90°$.** $\vec{V}(A) = -R \, \omega \, \vec{x}$ n'a plus de coordonnée sur $\vec{y}$. Son produit scalaire avec $\vec{u}$ vaut $-R \, \omega \, u_x$, et $u_x$ se simplifie :

$$V_{Bx} = -R \, \omega$$

**Étape 5, application numérique à 60° : la vitesse de $A$.** $\omega = 2 \pi \times 600 / 60 \approx 62{,}83$ rad/s et $R \, \omega \approx 3{,}142$ m/s :

$$\vec{V}(A) \approx 3{,}142 \times (-0{,}866 \, \vec{x} + 0{,}5 \, \vec{y}) \approx -2{,}721 \, \vec{x} + 1{,}571 \, \vec{y} \text{ m/s}$$

**Étape 6, la position de $B$ et la direction de la bielle.**

$$x_B = 25 + \sqrt{40\,000 - 1875} \approx 220{,}3 \text{ mm} \qquad \vec{u} \approx \frac{195{,}26 \, \vec{x} - 43{,}30 \, \vec{y}}{200} \approx 0{,}976 \, \vec{x} - 0{,}217 \, \vec{y}$$

**Étape 7, la vitesse de $B$.**

$$V_{Bx} \approx \frac{-2{,}721 \times 0{,}976 + 1{,}571 \times (-0{,}217)}{0{,}976} \approx \frac{-2{,}997}{0{,}976} \approx -3{,}07 \text{ m/s}$$

**Conclusion.** Le coulisseau va à environ 3,07 m/s à 60° et à environ 3,14 m/s à 90°. Le signe moins indique qu'il se rapproche de $O$.

:::

```python run
from math import pi, sin, cos, sqrt, radians

R = 0.050                 # longueur de la manivelle OA, en m
L = 0.200                 # longueur de la bielle AB, en m
SPEED_RPM = 600           # fréquence de rotation, en tr/min
SECONDS_PER_MINUTE = 60
MM_PER_M = 1000
DT = 1e-6                 # pas de la dérivation numérique, en s
omega = 2 * pi * SPEED_RPM / SECONDS_PER_MINUTE   # en rad/s


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def slider_position(theta):
    """Position : x_B = R cos θ + √(L² − R² sin² θ), en m."""
    return R * cos(theta) + sqrt(L**2 - (R * sin(theta))**2)


def slider_speed(angle_deg):
    """Vitesse du coulisseau par équiprojectivité, en m/s."""
    theta = radians(angle_deg)
    A = (R * cos(theta), R * sin(theta))
    V_A = (-R * omega * sin(theta), R * omega * cos(theta))
    # direction de la bielle, de A vers B
    u = ((slider_position(theta) - A[0]) / L, -A[1] / L)
    projection = V_A[0] * u[0] + V_A[1] * u[1]    # V(A) · u
    return projection / u[0]    # u_x n'est jamais nul, car L > R


theta_60 = radians(60)
x_B_mm = slider_position(theta_60) * MM_PER_M
print(f"ω = {fr(omega)} rad/s ; V(A) = {fr(R * omega)} m/s ; "
      f"xB(60°) = {fr(x_B_mm, 1)} mm")
print(f"V(B) à 60° : {fr(slider_speed(60))} m/s ; "
      f"à 90° : {fr(slider_speed(90))} m/s")

# contrôle par dérivation numérique de x_B(t), avec θ = ω t
x_after = slider_position(theta_60 + omega * DT)
x_before = slider_position(theta_60 - omega * DT)
print(f"contrôle à 60° : {fr((x_after - x_before) / (2 * DT))} m/s")

angle_max = max(range(181), key=lambda angle: abs(slider_speed(angle)))
speed_max = abs(slider_speed(angle_max))
print(f"vitesse maximale : {fr(speed_max)} m/s vers θ = {angle_max}°")
```

![Équiprojectivité sur la bielle à θ = 60° : V(A) ≈ 3,14 m/s, projection ≈ 3,00 m/s sur AB, d'où V(B) ≈ 3,07 m/s ; en dessous, la vitesse du coulisseau en fonction de θ, ≈ 3,14 m/s à 90° et maximale, ≈ 3,24 m/s, vers 77°](img/cin-graphe-ex3.svg)

**Sur le graphe.**

- **En haut.** Les deux flèches rouges en pointillés, projections de $\vec{V}(A)$ et de $\vec{V}(B)$ sur la bielle, ont la même longueur : c'est l'équiprojectivité.
- **En bas.** À cause de l'inclinaison de la bielle, la vitesse du coulisseau n'est pas une sinusoïde : elle culmine vers 77° et dépasse légèrement $R \, \omega$.
- **Interprétation.** C'est la loi entrée-sortie de la presse : à chaque position de la manivelle correspond une vitesse du coulisseau.

## Exercice 7 — Une came excentrique qui soulève un poussoir (exercice pivot : cadence limite)

**Difficulté : 5/5**

**Énoncé.** Sur un distributeur de pièces, un disque de rayon $r = 30$ mm tourne autour d'un axe fixe $O$ placé à $e = 10$ mm de son centre $C$ : c'est une **came excentrique**. Un poussoir à plateau, guidé verticalement, repose sur le disque. Seul son poids le maintient en contact.

On veut savoir jusqu'à quelle fréquence de rotation la came peut tourner sans que le poussoir décolle. La came tourne à vitesse angulaire constante. On néglige les frottements dans le guidage, et l'on prend $g = 9{,}81$ m/s².

![Exercice 7 : came excentrique, disque de rayon 30 mm tournant autour de O, à 10 mm de son centre C ; poussoir à plateau guidé verticalement, posé sur le disque, tenu par son seul poids ; θ repère la droite OC par rapport à l'horizontale](img/cin-came.svg)

**Rappel.** [Dérivée d'une fonction composée](../../mathematiques/fil-1-linearite/derivees-differentielles.md) : la dérivée de $t \mapsto \sin(\omega t)$ est $t \mapsto \omega \cos(\omega t)$, et celle de $t \mapsto \cos(\omega t)$ est $t \mapsto -\omega \sin(\omega t)$.

**Rappel.** [Sinus et cosinus d'un angle en radians](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md) : pour tout angle $\theta$, $\sin \theta$ et $\cos \theta$ restent entre $-1$ et $1$. Le sinus vaut 1 quand $\theta = 90°$.

1. Le plateau touche le disque en son point le plus haut. Montrer que la hauteur du plateau au-dessus de $O$ vaut $y(t) = r + e \sin(\omega t)$, avec $\theta = \omega t$.
2. Établir la vitesse $v(t)$ et l'accélération $a(t)$ du poussoir. Donner leurs valeurs maximales à 300 tr/min.
3. Le poussoir n'est tiré vers le bas que par son poids : il ne peut pas descendre avec une accélération supérieure à $g$. En déduire la condition de contact, puis la fréquence de rotation maximale.
4. Le cahier des charges demande 300 tr/min. Conclure.

**Solution**

1. **Position.** $C$ a pour hauteur $e \sin \theta$ au-dessus de $O$ ; le point le plus haut du disque est à $r$ au-dessus de $C$ : $y = r + e \sin(\omega t)$.
2. **Dérivées.** $v(t) = e \, \omega \cos(\omega t)$ et $a(t) = -e \, \omega^2 \sin(\omega t)$. À 300 tr/min, $\omega \approx 31{,}4$ rad/s : $v_{max} = e \, \omega \approx 0{,}314$ m/s et $a_{max} = e \, \omega^2 \approx 9{,}87$ m/s².
3. **Contact.** En haut de course, la came demande au poussoir une accélération de $e \, \omega^2$ vers le bas. Il faut $e \, \omega^2 \leq g$, soit $\omega \leq \sqrt{g / e} \approx 31{,}32$ rad/s. En arrondissant vers le bas, $N \leq 299$ tr/min.
4. **Conclusion.** À 300 tr/min, $e \, \omega^2 \approx 9{,}87$ m/s² dépasse $g$ : le poussoir décolle un instant en haut de course, puis retombe sur la came. Juste au-delà de la limite, ce décollement est très petit ; il grandit avec la vitesse.

**Décision : pour tenir 300 tr/min, on ajoute un ressort de rappel assez fort sur le poussoir.** Sans ressort, on limite la came à 280 tr/min : l'accélération demandée tombe à 8,60 m/s², avec 12 % de marge sous $g$.

::: demonstration

**Données.** $r = 0{,}030$ m ; $e = 0{,}010$ m ; $\omega$ constante ; poussoir tenu par son seul poids, sans frottement ; $g = 9{,}81$ m/s² ; cadences étudiées 300 et 280 tr/min.

**On cherche.** La loi du mouvement du poussoir, puis la fréquence de rotation maximale sans décollement.

**Raisonnement.** Démonstration directe : on écrit la position du poussoir, on la dérive deux fois, puis on compare l'accélération demandée vers le bas à celle que le poids peut donner.

**Étape 1, position.** Avec $\theta = \omega t$, le centre $C$ est à la hauteur $e \sin \theta$ au-dessus de $O$. Le plateau, horizontal, touche le disque en son point le plus haut, à $r$ au-dessus de $C$.

:::: calcul Vitesse et accélération du poussoir
- [2] La hauteur du plateau au-dessus de $O$ est la somme des deux :

  $$y(t) = r + e \sin(\omega t)$$

- [3] On dérive. $r$ est constant, et la dérivée de $\sin(\omega t)$ est $\omega \cos(\omega t)$ :

  $$v(t) = e \, \omega \cos(\omega t)$$

- [4] On dérive encore. La dérivée de $\cos(\omega t)$ est $-\omega \sin(\omega t)$ :

  $$a(t) = -e \, \omega^2 \sin(\omega t)$$

- [1] Le sinus et le cosinus restent entre $-1$ et $1$. Les valeurs maximales sont :

  $$v_{max} = e \, \omega \qquad a_{max} = e \, \omega^2$$

::::

**Étape 2, condition de contact.** En haut de course, $\sin(\omega t) = 1$ et $a = -e \, \omega^2$. Le plateau ne peut pas être tiré par la came : seul le poids l'accélère vers le bas, avec au plus $g$, comme en chute libre. Le contact est donc conservé si :

$$e \, \omega^2 \leq g \quad \text{donc} \quad \omega \leq \sqrt{\frac{g}{e}}$$

**Étape 3, fréquence maximale.** On convertit en tours par minute :

$$N_{max} = \frac{60}{2 \pi} \sqrt{\frac{g}{e}}$$

**Étape 4, application numérique de la limite.** $\sqrt{9{,}81 / 0{,}010} \approx 31{,}32$ rad/s, donc :

$$N_{max} \approx \frac{60 \times 31{,}32}{2 \pi} \approx 299 \text{ tr/min}$$

**Étape 5, à 300 tr/min.** $\omega = 2 \pi \times 300 / 60 \approx 31{,}42$ rad/s :

$$v_{max} \approx 0{,}010 \times 31{,}42 \approx 0{,}314 \text{ m/s} \qquad a_{max} \approx 0{,}010 \times 31{,}42^2 \approx 9{,}87 \text{ m/s}^2$$

**Étape 6, à 280 tr/min.** $\omega \approx 29{,}32$ rad/s :

$$a_{max} \approx 0{,}010 \times 29{,}32^2 \approx 8{,}60 \text{ m/s}^2$$

La marge vaut $1 - 8{,}60 / 9{,}81 \approx 0{,}12$, soit 12 %.

**Conclusion.** Sans ressort, le poussoir suit la came jusqu'à 299 tr/min : 300 tr/min est juste au-delà, et 280 tr/min laisse 12 % de marge.

:::

```python run
from math import floor, pi, sqrt

ECCENTRICITY = 0.010      # distance OC, en m
GRAVITY = 9.81            # intensité de la pesanteur, en m/s²
SECONDS_PER_MINUTE = 60
SPEEDS_RPM = (280, 300)   # cadences étudiées, en tr/min


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


for rpm in SPEEDS_RPM:
    omega = 2 * pi * rpm / SECONDS_PER_MINUTE
    max_speed = ECCENTRICITY * omega
    max_acceleration = ECCENTRICITY * omega ** 2
    contact = max_acceleration <= GRAVITY
    state = "contact gardé" if contact else "le poussoir décolle"
    print(f"{rpm} tr/min : v max = {fr(max_speed, 3)} m/s ; "
          f"a max = {fr(max_acceleration)} m/s² ({state})")
    if contact:
        margin = 100 * (1 - max_acceleration / GRAVITY)
        print(f"  marge sous g : {fr(margin, 0)} %")

omega_max = sqrt(GRAVITY / ECCENTRICITY)
rpm_max = omega_max * SECONDS_PER_MINUTE / (2 * pi)
print(f"limite sans ressort : {floor(rpm_max)} tr/min, arrondi vers le bas")
```

![Exercice 7 : accélération du poussoir sur un tour de came, a = −e ω² sin θ, pour 280 et 300 tr/min ; minimum −8,60 m/s² à 280 tr/min, −9,87 m/s² à 300 tr/min ; la droite a = −9,81 m/s² (−g) est franchie seulement à 300 tr/min, autour de θ = 90°](img/cin-came-graphe.svg)

**Sur le graphe.**

- **Courbe verte.** À 280 tr/min, l'accélération du poussoir descend jusqu'à −8,60 m/s², au-dessus de la droite rouge.
- **Courbe orange.** À 300 tr/min, elle descend jusqu'à −9,87 m/s² et franchit la droite rouge vers 90°, en haut de course.
- **Droite rouge.** C'est $-g$ : la plus forte accélération vers le bas que le poids peut donner au poussoir.
- **Interprétation.** Quand la courbe passe sous $-g$, il faudrait au poussoir une accélération vers le bas plus grande que celle de la chute libre : il décolle.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un point est à 0,2 m d'un axe fixe. La pièce tourne à 300 tr/min. Calculez la vitesse angulaire, puis la vitesse du point.
2. Une roue roule sans glisser. Son centre avance à 3 m/s. Quelle est la vitesse du point haut ? Et celle du point de la roue qui touche le sol ?
3. Vrai ou faux : « Deux points d'une même bielle ont toujours des vitesses de même valeur. » Justifiez par une phrase.
4. À un instant, la vitesse du point $A$ d'une barre est horizontale, et celle du point $B$ est verticale. Où est le centre instantané de rotation ?
5. Cette question vient du cours sur les dérivées. Une pièce a tourné, à l'instant $t$ en secondes, d'un angle de $3 \, t^2$ radians. Calculez sa vitesse angulaire au bout de 2 s.

**Solution**

1. **31,4 rad/s et 6,28 m/s.** On multiplie 300 par $2 \pi$ et l'on divise par 60. On multiplie ensuite le résultat par 0,2 m. À revoir : [Rotation autour d'un axe fixe](#rotation-autour-d-un-axe-fixe).
2. **6 m/s et 0.** Le point haut est deux fois plus loin du contact que le centre ; le point de contact est le CIR. À revoir : [Roulement sans glissement et centre instantané de rotation](#roulement-sans-glissement-et-centre-instantane-de-rotation).
3. **Faux.** Seules leurs projections sur la droite qui joint les deux points sont égales. À revoir : [Équiprojectivité](#equiprojectivite).
4. **À l'intersection de deux droites.** Ce sont la verticale passant par $A$ et l'horizontale passant par $B$, perpendiculaires aux vitesses. À revoir : [Roulement sans glissement et centre instantané de rotation](#roulement-sans-glissement-et-centre-instantane-de-rotation).
5. **12 rad/s.** La dérivée de l'angle est $6 \, t$, et 6 fois 2 font 12. À revoir : [dérivées et différentielles](../../mathematiques/fil-1-linearite/derivees-differentielles.md).

## L'essentiel

- La vitesse d'un point se note avec le point, le solide auquel il appartient et le repère par rapport auquel il se déplace.
  - $\boldsymbol{\vec{V}(M \in S / \mathcal{R})}$
- En rotation autour d'un axe fixe, tous les points ont la même vitesse angulaire, et leur vitesse croît avec la distance à l'axe.
  - $\boldsymbol{\omega = \dfrac{2 \pi N}{60}}$
  - $\boldsymbol{V = R \, \omega}$
- L'accélération normale, dirigée vers l'axe, existe même à vitesse angulaire constante.
  - $\boldsymbol{\Gamma_n = R \, \omega^2}$
- La relation de changement de point donne la vitesse de tout point d'un solide.
  - $\boldsymbol{\vec{V}(B \in S / \mathcal{R}) = \vec{V}(A \in S / \mathcal{R}) + \overrightarrow{BA} \wedge \vec{\Omega}(S / \mathcal{R})}$
- Deux points d'un même solide ont des vitesses de même projection sur la droite qui les joint.
  - $\boldsymbol{\vec{V}(A) \cdot \overrightarrow{AB} = \vec{V}(B) \cdot \overrightarrow{AB}}$
- En roulement sans glissement, le point de contact est le centre instantané de rotation.
  - $\boldsymbol{\vec{V}(I \in 1 / 0) = \vec{0}}$
  - $\boldsymbol{V(M) = IM \times \omega}$
- Image mentale : une roue qui pivote un instant autour de son point de contact, comme autour d'une punaise. Plus on est loin de la punaise, plus on va vite.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Convertir une fréquence de rotation en rad/s | $\omega = 2 \pi N / 60$, avec $N$ en tr/min | Les formules |
| Calculer une vitesse en rotation | $V = R \, \omega$, avec $R$ la distance à l'axe en m | Exemple travaillé |
| Comparer une vitesse au bord à une limite | $V = R \, \omega$ au plus grand rayon | Exercice 1 |
| Régler une fréquence de broche | $N = 1000 \, V_c / (\pi D)$, avec $V_c$ en m/min et $D$ en mm | Exercice 2 |
| Calculer la vitesse d'un point d'un solide | relation de changement de point, depuis un point connu du même solide | Exercice 3 |
| Exploiter un roulement sans glissement | vitesse nulle au contact, puis $V(M) = IM \times \omega$ | Exercice 3 |
| Étudier un démarrage en rotation | $\Gamma_t = R \, \dot{\omega}$ et $\Gamma_n = R \, \omega^2$ | Exercice 4 |
| Trouver un CIR par construction | intersection des perpendiculaires aux vitesses de deux points | Exercice 5 |
| Trouver la vitesse d'un coulisseau | équiprojectivité sur la bielle | Exercice 6 |
| Trouver la cadence limite d'une pièce posée | dériver deux fois la position, comparer l'accélération vers le bas à $g$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Pierre Stephan, *Cinématique du solide*, université Toulouse 2](https://moodle.luniversitenumerique.fr/pluginfile.php/57450/mod_page/content/7/cinematique-du-solide.pdf) : « Vitesse et accélération d'un point en rotation », « L'équiprojectivité » et « La vitesse à partir du centre instantané de rotation ».
- [Michaël Baudoin, *Rappels de cinématique du solide*, université de Lille](https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/michael_baudoin/C2MI.pdf) : « La relation de changement de point dans un mouvement plan ».

## Vidéos et liens

- [Vidéo — Paul Enjalbert : torseur cinématique et composition, cours de classe préparatoire](https://www.youtube.com/watch?v=o0QTnBIlOhs)
- [Vidéo — Frederic Bruyere : le CIR et l'équiprojectivité, cinématique graphique](https://www.youtube.com/watch?v=uyQJ9x2th4E)
- [Vidéo — Pierre-Louis Chiambaretto : glissement et roulement sans glissement](https://www.youtube.com/watch?v=vlki7MeQ9uM)
- [Vidéos : torseur cinématique et champ des vitesses (YouTube)](https://www.youtube.com/results?search_query=torseur+cin%C3%A9matique+champ+des+vitesses+solide)
- [Vidéos : équiprojectivité et centre instantané de rotation (YouTube)](https://www.youtube.com/results?search_query=%C3%A9quiprojectivit%C3%A9+centre+instantan%C3%A9+de+rotation+bielle+manivelle)
- [Vidéos : vitesse de coupe et fréquence de rotation en tournage (YouTube)](https://www.youtube.com/results?search_query=vitesse+de+coupe+fr%C3%A9quence+de+rotation+tournage)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
