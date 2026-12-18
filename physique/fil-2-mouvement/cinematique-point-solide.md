---
id: Timmy-PHY-MVT-CPOI-001
titre: Cinématique du point et du solide (F214)
niveau: avance
classe: BAC+1
tags: [but-gmp, F214, cinématique, torseur cinématique, vitesse angulaire, champ des vitesses, équiprojectivité, roulement sans glissement, bielle-manivelle]
ordre: 5
resume: La cinématique décrit le mouvement sans en chercher la cause. Pour un solide indéformable, toutes les vitesses se déduisent du torseur cinématique, par la relation de changement de point ; l'équiprojectivité et le centre instantané de rotation donnent des constructions rapides sur les mécanismes plans.
---

> **Fil rouge 2 (mouvement)** · **Vient de** : [mouvement dans le champ de pesanteur et sur un plan incliné](mouvement-parabolique-plan-incline.md) (Tle) · outil maths : [dérivées et différentielles](../../mathematiques/fil-1-linearite/derivees-differentielles.md), [torseurs](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) (produit vectoriel, transport), [radians et cercle trigonométrique](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md) · **Sert à** : [dynamique du solide](dynamique-solide.md) (BUT), analyse des mécanismes, lois entrée-sortie

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.01 « Mécanique » : cinématique du solide, vitesse et accélération, introduction aux mécanismes

# Ce que la notion représente

## Décrire avant d'expliquer

<!-- zone-niveau decrire-repere : Première → BAC+1 -->
::: niveau Première
La **cinématique** décrit le mouvement d'un objet sans chercher quelles forces le provoquent ; relier les forces au mouvement, c'est le rôle de la dynamique. Le programme de physique-chimie de Première n'emploie le mot « cinématique » qu'en passant (« le comportement cinématique étant connu ») ; la démarche est celle de la partie « Mouvement et interactions » : on choisit un système, un **référentiel**, puis on décrit la position et le vecteur vitesse du système.

Un mouvement n'a de sens que par rapport à un référentiel : c'est la relativité du mouvement, vue en Seconde. Après le bac, en mécanique, on dit plutôt **repère**, noté $R$, et l'on écrit $\vec{V}(M \in S / R)$ la vitesse du point $M$ qui appartient à la pièce $S$, mesurée par rapport au repère $R$.

Pourquoi nommer la pièce ? Sur une machine, un même endroit peut appartenir à plusieurs pièces qui ne bougent pas de la même façon. Exemple de l'exercice 3 : une roue de diamètre 200 mm roule sans glisser sur un rail, et son centre avance à 1,2 m/s. Le point de la roue qui touche le rail est, à cet instant, immobile par rapport au rail ; pourtant, l'endroit du contact avance avec la roue, à 1,2 m/s.

En Seconde, on a approché le vecteur vitesse par le vecteur déplacement $\overrightarrow{MM'}$ divisé par la durée $\Delta t$ du déplacement ; en Première, on étudie le vecteur variation de vitesse entre deux instants voisins. En Terminale, on fera tendre cette durée vers zéro : le vecteur vitesse deviendra la **dérivée** par rapport au temps du vecteur position $\overrightarrow{OM}$, et la variation du vecteur vitesse, divisée par la durée, deviendra le vecteur accélération, dérivée du vecteur vitesse. Après le bac, on note l'accélération $\vec{\Gamma}$ et l'on précise, en indice, le repère dans lequel on dérive :
:::

::: niveau Terminale
La **cinématique** décrit le mouvement sans en chercher les causes ; relier les forces au mouvement, comme le fait la deuxième loi de Newton en Terminale, c'est le rôle de la dynamique.

Tout mouvement est décrit dans un **référentiel**. Après le bac, en mécanique, on dit plutôt **repère**, noté $R$, et l'on note $\vec{V}(M \in S / R)$ la vitesse du point $M$ appartenant au solide $S$ dans son mouvement par rapport à $R$.

On nomme le solide parce que, sur un mécanisme, un même point géométrique peut appartenir à plusieurs pièces qui n'ont pas la même vitesse. Pour la roue de l'exercice 3, qui roule sans glisser avec son centre à 1,2 m/s, le point de la roue en contact avec le rail a une vitesse nulle par rapport au rail, alors que le point géométrique de contact, lui, avance à 1,2 m/s.

En Terminale, le vecteur vitesse est la dérivée par rapport au temps du vecteur position $\overrightarrow{OM}$, et le vecteur accélération $\vec{a}$ la dérivée du vecteur vitesse. Après le bac, les définitions sont les mêmes : on note l'accélération $\vec{\Gamma}$ et l'on précise, en indice, le repère dans lequel on dérive :
:::

::: niveau BAC+1
La **cinématique** étudie le mouvement des solides sans se préoccuper des actions mécaniques qui le provoquent ; c'est le rôle de la dynamique.

Tout mouvement est défini **par rapport à un repère** : on note $\vec{V}(M \in S / R)$ la vitesse du point $M$ appartenant au solide $S$ dans son mouvement par rapport au repère $R$.

Cette écriture n'est pas une coquetterie : sur un mécanisme, un même point géométrique peut appartenir à plusieurs solides qui n'ont pas la même vitesse.

Pour un point, on retrouve les définitions de Terminale, en précisant le repère de dérivation :
:::

$$\vec{V}(M / R) = \left[\frac{\mathrm{d}\overrightarrow{OM}}{\mathrm{d}t}\right]_R \qquad \vec{\Gamma}(M / R) = \left[\frac{\mathrm{d}\vec{V}(M / R)}{\mathrm{d}t}\right]_R$$

::: facile
La **cinématique** décrit le mouvement.
Elle laisse de côté les forces.
On écrit toujours le point, le solide et le repère.
Dans une machine, un point peut appartenir à plusieurs pièces.
:::

## Le solide indéformable

<!-- zone-niveau solide-indeformable : Première → BAC+1 -->
::: niveau Première
En Seconde et en Première, le système étudié est modélisé par un **point matériel** : on suit un seul point. Une pièce de machine est plus qu'un point : elle a une taille, et ses points ne bougent pas tous de la même façon. Après le bac, on la modélise par un **solide indéformable** : un objet dont les points restent toujours à la même distance les uns des autres. L'étude du mouvement d'un solide n'est pas au programme de physique-chimie de Première ; elle est vue en BUT.

On distingue trois mouvements de base, visibles sur la presse de l'exercice 6 :

- la **translation** : tous les points ont le même vecteur vitesse ; quand la manivelle est à 60°, tous les points du coulisseau, guidé sur un axe, avancent à environ 3,07 m/s dans le même sens ;
- la **rotation autour d'un axe fixe** : la manivelle de 50 mm tourne à 600 tours par minute, soit 10 tours par seconde ; tous ses points font 10 tours par seconde, mais ils ne vont pas tous aussi vite ;
- le **mouvement plan** quelconque : la bielle, qui relie la manivelle au coulisseau, avance et tourne en même temps.

Plus tard, la rapidité de rotation d'une pièce s'appelle la **vitesse angulaire**. Grâce à la forme fixe du solide, il suffit de connaître la vitesse d'**un** seul point et cette vitesse angulaire pour calculer la vitesse de **tous** les autres points.
:::

::: niveau Terminale
En Terminale, le système est modélisé par un **point matériel**, son centre de masse, dont on étudie les vecteurs position, vitesse et accélération. Une pièce de machine est plus qu'un point : après le bac, on la modélise par un **solide indéformable**, un ensemble de points dont les distances mutuelles restent constantes. L'étude du mouvement d'un solide n'est pas au programme de physique-chimie de Terminale ; elle est vue en BUT.

Cette seule propriété impose une structure forte au champ des vitesses : connaître la vitesse d'**un** point et la rapidité de rotation du solide suffit pour connaître la vitesse de **tous** les points. Plus tard, cette rapidité de rotation devient un vecteur porté par l'axe de rotation, la **vitesse angulaire** $\vec{\Omega}(S / R)$, en rad/s : ce vecteur figure en sciences de l'ingénieur dès la Première, avec le torseur cinématique ; en physique-chimie, on le découvre en BUT.

Les trois mouvements de base se voient sur la presse de l'exercice 6 : la **translation**, où tous les points ont le même vecteur vitesse (le coulisseau, à environ 3,07 m/s quand la manivelle est à 60°) ; la **rotation autour d'un axe fixe** (la manivelle) ; le **mouvement plan** quelconque, combinaison des deux à chaque instant (la bielle).
:::

::: niveau BAC+1
Un **solide indéformable** est un ensemble de points dont les distances mutuelles restent constantes.

Cette seule propriété impose une structure très forte au champ des vitesses : connaître la vitesse d'**un** point et le vecteur **vitesse angulaire** $\vec{\Omega}(S / R)$ suffit pour connaître la vitesse de **tous** les points.

Les trois mouvements de base sont la **translation**, où tous les points ont la même vitesse, la **rotation autour d'un axe fixe**, et le **mouvement plan** quelconque, combinaison des deux à chaque instant.
:::

::: facile
Un **solide indéformable** garde sa forme.
Ses points restent à la même distance les uns des autres.
Il peut avancer tout droit : c'est une **translation**.
Il peut tourner autour d'un axe : c'est une **rotation**.
:::

## La rotation autour d'un axe fixe

<!-- zone-niveau rotation-axe-fixe : Première → BAC+1 -->
::: niveau Première
Prenons la manivelle de l'exemple travaillé : longue de 50 mm, elle tourne autour d'un axe fixe passant par $O$, à 600 tours par minute, soit $600 / 60 = 10$ tours par seconde. Son extrémité $A$ décrit un cercle de rayon 50 mm : en un tour, elle parcourt $2 \pi \times 0{,}05 \approx 0{,}314$ m, donc en une seconde $10 \times 0{,}314 \approx 3{,}14$ m. Sa vitesse vaut environ 3,14 m/s. Le point $B$, au milieu de la manivelle, fait lui aussi 10 tours par seconde, mais sur un cercle de rayon deux fois plus petit : sa vitesse vaut environ 1,57 m/s. Tous les points tournent au même rythme, mais la vitesse d'un point est proportionnelle à sa distance à l'axe.

Le vecteur vitesse de chaque point est tangent à son cercle, donc perpendiculaire au rayon. Sa valeur reste la même, mais sa direction tourne : le vecteur variation de vitesse n'est pas nul. Entre deux instants séparés de 1 ms, la manivelle fait un centième de tour, et le vecteur vitesse de $A$ varie d'environ 0,197 m/s ; cette variation est dirigée vers l'axe, en $O$. D'après le lien, vu en Première, entre la somme des forces et la variation du vecteur vitesse, une force dirigée vers l'axe est donc nécessaire pour faire tourner le point $A$ : c'est elle qui charge l'articulation en $A$. En Terminale, cette variation rapportée à la durée s'appellera l'**accélération**, environ 197 m/s².

Plus tard, la rapidité de rotation se mesure par la **vitesse angulaire** $\omega$ : l'angle balayé en une seconde, exprimé en radians (un tour vaut $2 \pi$ radians). Ici, $\omega = 10 \times 2 \pi \approx 62{,}8$ rad/s. Cette grandeur n'est pas au programme de physique-chimie de Première ; elle figure en sciences de l'ingénieur dès la Première, en physique-chimie de Terminale STI2D, et elle est reprise en BUT.
:::

::: niveau Terminale
La manivelle de l'exemple travaillé, longue de 50 mm, tourne autour d'un axe fixe passant par $O$, à 600 tr/min, soit 10 tours par seconde. Chaque point $M$ décrit un cercle de rayon $OM$ à vitesse constante : c'est un **mouvement circulaire uniforme**, vu en Terminale. Dans le repère de Frenet, le vecteur vitesse est tangent au cercle, donc perpendiculaire au rayon, et le vecteur accélération est dirigé vers le centre, de valeur $v^2 / R$. Pour l'extrémité $A$, à 50 mm de l'axe : $v = 10 \times 2 \pi \times 0{,}05 \approx 3{,}14$ m/s et $a = v^2 / R \approx 197$ m/s².

Pour décrire toute la pièce d'un coup, on repère sa position par l'angle $\theta(t)$ dont elle a tourné, en radians. Sa dérivée $\omega = \dfrac{\mathrm{d}\theta}{\mathrm{d}t}$ est la **vitesse angulaire**, en rad/s : un tour vaut $2 \pi$ rad, donc $\omega = 10 \times 2 \pi \approx 62{,}8$ rad/s. Cette grandeur n'est pas au programme de physique-chimie de Terminale générale ; elle figure en Terminale STI2D et en sciences de l'ingénieur, et elle est reprise en BUT. Un arc de cercle de rayon $R$ et d'angle $\theta$ mesure $R \, \theta$ : un point situé à la distance $R$ de l'axe va donc à $v = R \, \omega$, soit $0{,}05 \times 62{,}8 \approx 3{,}14$ m/s pour $A$ et $0{,}025 \times 62{,}8 \approx 1{,}57$ m/s pour le point $B$ à mi-longueur. Tous les points ont la même vitesse angulaire, mais pas la même vitesse.
:::

::: niveau BAC+1
Pour un solide en rotation autour d'un axe fixe passant par $O$, d'angle $\theta(t)$, la vitesse angulaire vaut $\omega = \dfrac{\mathrm{d}\theta}{\mathrm{d}t}$ en rad/s. Chaque point $M$ décrit un cercle de rayon $OM$ ; sa vitesse est perpendiculaire au rayon et proportionnelle à sa distance à l'axe. Tous les points ont la même vitesse angulaire, mais pas la même vitesse.
:::

![Disque en rotation autour d'un axe fixe O : les vitesses sont perpendiculaires aux rayons et proportionnelles à la distance à l'axe ; le long d'un rayon, les extrémités des vecteurs vitesse sont alignées avec O](img/cin-champ.svg)

::: facile
Une pièce tourne autour d'un axe.
La **vitesse angulaire** dit à quelle vitesse elle tourne.
Elle se mesure en radians par seconde.
Un point loin de l'axe va plus vite.
:::

## Le champ des vitesses et le torseur cinématique

Pour deux points $A$ et $B$ d'un même solide, la **relation de changement de point**, dite relation de Varignon, s'écrit :

$$\vec{V}(B \in S / R) = \vec{V}(A \in S / R) + \overrightarrow{BA} \wedge \vec{\Omega}(S / R)$$

<!-- zone-niveau torseur-cinematique : Première → BAC+1 -->
::: niveau Première
Cette relation utilise le **produit vectoriel**, noté $\wedge$, une opération sur les vecteurs qui n'est pas au programme de mathématiques du lycée ; en physique-chimie, on la découvre en BUT. Son sens, lui, se comprend sur la roue de l'exercice 3. La roue, de diamètre 200 mm, roule sans glisser sur le rail ; son centre $C$ avance à 1,2 m/s. À cet instant, le point de contact $I$ est immobile et toute la roue tourne autour de lui : la vitesse de chaque point est perpendiculaire au segment qui le joint à $I$, et proportionnelle à sa distance à $I$. Le centre, à 0,1 m de $I$, va à 1,2 m/s ; le point haut $H$, à 0,2 m de $I$, va deux fois plus vite, à 2,4 m/s. Connaître la vitesse d'un point et la rotation de la roue suffit donc pour trouver la vitesse de tous les autres.

La vitesse angulaire et la vitesse d'un point, écrites ensemble, forment le **torseur cinématique** du solide. C'est le même outil que le torseur des actions mécaniques de la [statique](../fil-1-forces-equilibre/statique-solide-liaisons.md). Ces deux torseurs figurent au programme de sciences de l'ingénieur dès la Première ; en physique-chimie, on les découvre en BUT.
:::

::: niveau Terminale
Cette relation utilise le **produit vectoriel**, noté $\wedge$ : il n'est pas au programme de Terminale, qui connaît le produit scalaire, et il est vu en BUT. Sur la roue de l'exercice 3, elle redonne une règle simple. En roulement sans glissement, le point de contact $I$ a une vitesse nulle et la roue tourne autour de $I$ à la vitesse angulaire $\omega = 1{,}2 / 0{,}1 = 12$ rad/s. Chaque point $M$ a une vitesse perpendiculaire à $IM$, de valeur $IM \times \omega$ : $0{,}1 \times 12 = 1{,}2$ m/s pour le centre, $0{,}2 \times 12 = 2{,}4$ m/s pour le point haut, $0{,}1 \sqrt{2} \times 12 \approx 1{,}70$ m/s pour le point avant.

Le mouvement d'un solide se résume donc par deux vecteurs : la vitesse angulaire $\vec{\Omega}(S / R)$ et la vitesse $\vec{V}(A \in S / R)$ d'un point $A$. Ensemble, ils forment le **torseur cinématique** (au programme de sciences de l'ingénieur dès la Première, repris en BUT), de résultante $\vec{\Omega}(S / R)$ et de moment $\vec{V}(A \in S / R)$ au point $A$, avec la même relation de transport que le torseur des actions mécaniques de la [statique](../fil-1-forces-equilibre/statique-solide-liaisons.md).
:::

::: niveau BAC+1
C'est exactement la relation de transport du moment d'un [torseur](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md), déjà rencontrée en [statique](../fil-1-forces-equilibre/statique-solide-liaisons.md). Le mouvement d'un solide se résume donc par son **torseur cinématique**, de résultante $\vec{\Omega}(S / R)$ et de moment $\vec{V}(A \in S / R)$ au point $A$.
:::

```mermaid
flowchart TB
    T["Torseur cinématique<br/>Ω et V(A)"] --> V["Varignon : vitesse<br/>de tout point"]
    T --> E["Équiprojectivité :<br/>construction graphique"]
    T --> C["Centre instantané<br/>de rotation"]
    V --> L["Loi entrée-sortie<br/>d'un mécanisme"]
    E --> L
```

> **À retenir** : le mouvement d'un solide indéformable est entièrement décrit par son torseur cinématique : un vecteur vitesse angulaire et la vitesse d'un point. La relation de changement de point donne la vitesse de tous les autres points.

::: facile
On connaît la vitesse d'un point de la pièce.
On connaît aussi sa vitesse de rotation.
Alors on calcule la vitesse de tous les autres points.
On regroupe ces 2 vitesses dans un **torseur cinématique**.
:::

# Les formules

## Rotation autour d'un axe fixe

$$\omega = \frac{\mathrm{d}\theta}{\mathrm{d}t} = \frac{2 \pi N}{60} \qquad V = R \, \omega$$

$$\Gamma_t = R \, \frac{\mathrm{d}\omega}{\mathrm{d}t} \qquad \Gamma_n = R \, \omega^2 = \frac{V^2}{R}$$

**Ce que cela représente.**

- **Données.** Le rayon $R$ du point et la vitesse angulaire $\omega$ du solide.
- **Résultat.** $V = R \, \omega$ : la vitesse d'un point est d'autant plus grande qu'il est loin de l'axe.
- **Résultat.** $\Gamma_t = R \, \mathrm{d}\omega / \mathrm{d}t$ n'existe que si $\omega$ varie ; $\Gamma_n = R \, \omega^2$, dirigée vers l'axe, existe dès que le point tourne.
- **Interprétation.** La vitesse de coupe $V_c = \pi D N / 1000$, en m/min avec $D$ en mm, n'est rien d'autre que $V = R \, \omega$ exprimée dans les unités de l'atelier.

## Équiprojectivité

$$\vec{V}(A \in S / R) \cdot \overrightarrow{AB} = \vec{V}(B \in S / R) \cdot \overrightarrow{AB}$$

**Ce que cela représente.**

- **Données.** Deux points $A$ et $B$ d'un même solide indéformable.
- **Méthode.** $AB = \text{constante}$ : les deux points ne peuvent ni se rapprocher ni s'éloigner.
- **Résultat.** $\vec{V}(A) \cdot \overrightarrow{AB} = \vec{V}(B) \cdot \overrightarrow{AB}$ : même projection sur la droite $(AB)$.
- **Interprétation.** Sur un mécanisme plan, cette propriété donne la vitesse d'un point dont on connaît la direction du mouvement.

## Roulement sans glissement et centre instantané de rotation

$$\vec{V}(I \in 1 / 0) = \vec{0}$$

**Ce que cela représente.**

- **Données.** Un solide 1 qui roule sans glisser sur un solide 0, avec un point de contact $I$.
- **Méthode.** Roulement sans glissement : $\vec{V}(I \in 1 / 0) = \vec{0}$ ; à cet instant, le solide 1 tourne autour de $I$.
- **Résultat.** $I$ est le **centre instantané de rotation** (CIR) : $V(M) = IM \times \omega$ pour tout point $M$ du solide 1.
- **Interprétation.** Chaque vitesse est perpendiculaire à la droite qui joint le point au CIR, et proportionnelle à sa distance au CIR.

![Roue qui roule sans glisser : le point de contact I est le centre instantané de rotation ; le centre avance à v, le point haut à 2 v, le point avant à √2 v, chaque vitesse étant perpendiculaire à la droite qui le joint à I](img/cin-cir.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\vec{V}(M \in S / R)$ | vitesse du point $M$ de $S$ par rapport à $R$, en m/s | coulisseau d'une presse |
| $\vec{\Omega}(S / R)$ | vecteur vitesse angulaire, en rad/s | manivelle à ≈ 62,8 rad/s |
| $N$ | fréquence de rotation, en tr/min | broche à ≈ 796 tr/min |
| $\Gamma_n$ | accélération normale, en m/s² | bout de manivelle : ≈ 197 m/s² |
| $V_c$ | vitesse de coupe, en m/min | 200 m/min en tournage d'un acier |
| $I$ | centre instantané de rotation | contact d'une roue de chariot |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    T["Champ de pesanteur,<br/>plan incliné (Tle)"] --> C["Cinématique<br/>du solide (BUT)"]
    S["Statique : torseurs,<br/>transport (BUT)"] --> C
    D["Dérivées<br/>(maths)"] --> C
    C --> Y["Dynamique<br/>du solide (BUT)"]
    C --> M["Mécanismes,<br/>lois entrée-sortie"]
```

En Terminale, le [vecteur vitesse](mouvement-parabolique-plan-incline.md) d'un **point** se calculait par dérivation de ses coordonnées. Ici, on passe au **solide** : un seul torseur décrit les vitesses de tous ses points, avec le même outil de transport que le torseur des actions mécaniques de la [statique](../fil-1-forces-equilibre/statique-solide-liaisons.md).

La [dynamique du solide](dynamique-solide.md) reliera ensuite ces mouvements aux actions mécaniques qui les produisent, en translation comme en rotation.

# Exemple travaillé

**La manivelle d'une presse.** Une manivelle $OA$ de 50 mm tourne à 600 tr/min autour d'un axe fixe. On veut la vitesse angulaire, la vitesse du point $A$ et celle du point $B$ situé à mi-longueur, puis l'accélération du point $A$, qui conditionne les efforts dans la liaison pivot en $A$.

**Étape 1, convertir la fréquence de rotation.**

$$\omega = \frac{2 \pi \times 600}{60} \approx 62{,}8 \text{ rad/s}$$

**Étape 2, calculer les vitesses.** Les deux points ont la même vitesse angulaire, à des distances différentes de l'axe :

$$V_A = 0{,}050 \times 62{,}8 \approx 3{,}14 \text{ m/s} \qquad V_B = 0{,}025 \times 62{,}8 \approx 1{,}57 \text{ m/s}$$

**Étape 3, calculer l'accélération de A.** La vitesse angulaire est constante, donc $\Gamma_t = 0$ ; il reste l'accélération normale, dirigée de $A$ vers $O$ :

$$\Gamma_n = R \, \omega^2 = 0{,}05 \times 62{,}8^2 \approx 197 \text{ m/s}^2$$

**Étape 4, contrôler et interpréter.** En un tour, $A$ parcourt $2 \pi \times 0{,}05 \approx 0{,}314$ m, et la manivelle fait 10 tours par seconde : on retrouve ≈ 3,14 m/s. L'accélération vaut environ $20 \, g$ : une masse de 1 kg placée en $A$ exigerait un effort de ≈ 197 N vers l'axe, ce qui explique l'équilibrage des manivelles rapides.

![Manivelle de 50 mm à 600 tr/min : vitesse ≈ 3,14 m/s en A et ≈ 1,57 m/s en B, perpendiculaires à OA ; accélération de A dirigée vers O, ≈ 197 m/s²](img/cin-graphe-ex.svg)

**Sur le schéma.**

- **Vecteurs bleus.** Ils sont perpendiculaires à la manivelle ; celui de $A$ est deux fois plus long que celui de $B$ : même vitesse angulaire, distance double.
- **Flèche orange.** Elle est dirigée vers l'axe : c'est l'accélération normale.
- **Interprétation.** Un mouvement à vitesse angulaire constante n'est pas un mouvement sans accélération.

# Pièges classiques

> **Piège classique** : utiliser une fréquence de rotation en tr/min dans $V = R \, \omega$. La vitesse angulaire doit être en rad/s : $\omega = 2 \pi N / 60$. Sans conversion, le résultat est faux d'un facteur $60 / 2\pi \approx 9{,}5$.

> **Piège n°2** : oublier à quel solide appartient le point. Au point de contact d'une roue et d'un rail, $\vec{V}(I \in \text{roue} / \text{rail}) = \vec{0}$ en roulement sans glissement, alors que le point géométrique de contact, lui, avance avec la roue. L'écriture $\vec{V}(M \in S / R)$ évite cette confusion.

> **Piège n°3** : appliquer la relation de changement de point entre deux solides différents. Sur un bielle-manivelle, la manivelle et la bielle ont chacune leur vecteur vitesse angulaire. On transporte la vitesse **dans un même solide**, puis on passe d'un solide à l'autre par un point commun, ici le centre de l'articulation $A$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La vitesse au bord d'un disque de tronçonneuse

**Difficulté : 1/5**

**Énoncé.** Une tronçonneuse portative tourne à 6600 tr/min. On y monte un disque de diamètre 230 mm qui porte l'inscription « 80 m/s » : c'est la vitesse périphérique à ne jamais dépasser.

1. Calculer la vitesse angulaire $\omega$ du disque, en rad/s.
2. Calculer la vitesse d'un point du bord du disque neuf. Le disque peut-il être monté ?
3. Usé, le disque ne mesure plus que 180 mm. Que devient la vitesse au bord ?

**Solution**

1. **Vitesse angulaire.** $\omega = 2 \pi \times 6600 / 60 \approx 691$ rad/s.
2. **Disque neuf.** Le bord est à $R = 0{,}115$ m de l'axe : $V = R \, \omega \approx 79{,}5$ m/s, sous la limite de 80 m/s. Le montage est autorisé, de justesse.
3. **Disque usé.** Avec $R = 0{,}09$ m, $V \approx 62{,}2$ m/s : la vitesse au bord baisse avec le diamètre.

::: demonstration

**Données.** $N = 6600$ tr/min ; $D = 230$ mm, puis $D' = 180$ mm ; limite de 80 m/s.

**On cherche.** La vitesse angulaire, puis la vitesse d'un point du bord.

**Raisonnement.** Démonstration directe : on convertit la fréquence de rotation, puis on applique $V = R \, \omega$ à un point du bord, à la distance $D / 2$ de l'axe.

**Étape 1, conversion.** Un tour vaut $2 \pi$ radians et une minute vaut 60 s :

$$\omega = \frac{2 \pi N}{60} = \frac{2 \pi \times 6600}{60} \approx 691{,}2 \text{ rad/s}$$

**Étape 2, disque neuf.** Le rayon vaut $R = 0{,}230 / 2 = 0{,}115$ m :

$$V = R \, \omega = 0{,}115 \times 691{,}2 \approx 79{,}5 \text{ m/s}$$

**Étape 3, disque usé.** Le rayon vaut $R' = 0{,}180 / 2 = 0{,}09$ m :

$$V' = R' \, \omega = 0{,}09 \times 691{,}2 \approx 62{,}2 \text{ m/s}$$

**Conclusion.** Le disque neuf tourne à 79,5 m/s au bord, sous la limite de 80 m/s ; usé, il ne fait plus que 62,2 m/s.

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
    verdict = "autorisé" if rim_speed <= MAX_RIM_SPEED else "interdit"
    print(f"Ø {diameter} mm : V = {fr(rim_speed)} m/s ({verdict})")
```

![Exercice 1 : disque de 230 mm tournant à 6600 tr/min, soit ω ≈ 691 rad/s ; la vitesse d'un point du bord, perpendiculaire au rayon, vaut ≈ 79,5 m/s, sous la limite de 80 m/s ; au diamètre 180 mm, ≈ 62,2 m/s](img/cin-disque.svg)

**Sur le schéma.**

- **Flèche bleue.** Elle part d'un point du bord, perpendiculaire au rayon : c'est la vitesse de 79,5 m/s.
- **Cercle pointillé.** Il marque le bord du disque usé, où la flèche plus courte vaut 62,2 m/s.
- **Interprétation.** Tous les points tournent à la même vitesse angulaire ; seul le bord risque d'atteindre la limite d'éclatement.

## Exercice 2 — Fréquence de rotation en tournage

**Difficulté : 2/5**

On chariote un arbre en acier de diamètre 80 mm avec une vitesse de coupe conseillée de 200 m/min.

1. Calculer la fréquence de rotation $N$ à programmer.
2. On dresse ensuite la face de l'arbre sans changer $N$. Quelle est la vitesse de coupe au diamètre 20 mm ?
3. Quelle fréquence faudrait-il au diamètre 20 mm pour retrouver 200 m/min ? Conclure sur l'intérêt de la fonction « vitesse de coupe constante » des tours à commande numérique.

**Solution**

1. La vitesse de coupe est la vitesse d'un point de la surface usinée, à la distance $D/2$ de l'axe :

   $$N = \frac{1000 \, V_c}{\pi D} = \frac{1000 \times 200}{\pi \times 80} \approx 796 \text{ tr/min}$$

2. À fréquence constante, la vitesse de coupe est proportionnelle au diamètre : au diamètre 20 mm, elle tombe à environ 50 m/min.

3. Il faudrait $N \approx 3183$ tr/min. Pendant un dressage, le diamètre diminue continûment : la commande numérique augmente $N$ au fur et à mesure pour garder la vitesse de coupe, dans la limite de la fréquence maximale de la broche.

::: demonstration

**Données.** $V_c = 200$ m/min ; diamètre usiné $D = 80$ mm, puis $D' = 20$ mm.

**Étape 1, vitesse d'un point de la surface.** $V = R \, \omega$ avec $R = D / 2$ et $\omega = 2 \pi N / 60$ :

$$V = \frac{D}{2} \times \frac{2 \pi N}{60}$$

Le 2 du numérateur et le 2 du dénominateur se simplifient :

$$V = \frac{\pi D N}{60} \quad \text{(D en m, V en m/s)}$$

**Étape 2, unités d'atelier.** Avec $D$ en mm, le diamètre vaut $D / 1000$ en mètres ; avec $V_c$ en m/min, $V_c = 60 \, V$. On remplace dans l'étape 1, et le 60 se simplifie :

$$V_c = \frac{\pi D N}{1000}$$

On multiplie les deux membres par 1000, puis on les divise par $\pi \, D$ :

$$N = \frac{1000 \, V_c}{\pi \, D}$$

Application numérique :

$$N = \frac{1000 \times 200}{\pi \times 80} \approx 796 \text{ tr/min}$$

**Étape 3, au diamètre $D'$**, avec la même fréquence $N$ :

$$V_c' = \frac{\pi D' N}{1000} = \frac{\pi \times 20 \times 796}{1000} \approx 50{,}0 \text{ m/min}$$

**Étape 4, fréquence nécessaire au diamètre $D'$.**

$$N' = \frac{1000 \, V_c}{\pi \, D'} = \frac{1000 \times 200}{\pi \times 20} \approx 3183 \text{ tr/min}$$

**Conclusion.** $N \approx 796$ tr/min ; au diamètre 20 mm, la coupe tombe à $V_c' \approx 50$ m/min, et il faudrait $N' \approx 3183$ tr/min.

:::

```python run
from math import pi

Vc = 200                  # vitesse de coupe conseillée, en m/min
D = 80                    # diamètre de l'arbre, en mm
MM_PER_M = 1000           # D en mm, Vc en m/min
FACING_DIAMETERS = (80, 60, 40, 20)   # diamètres balayés pendant le dressage, en mm

N_exact = MM_PER_M * Vc / (pi * D)
N = round(N_exact)        # fréquence programmée sur le tour
print(f"N = {N_exact:.1f} tr/min, arrondi à {N} tr/min")
for d in FACING_DIAMETERS:
    Vc_at_N = pi * d * N / MM_PER_M          # vitesse de coupe à N constant
    N_needed = MM_PER_M * Vc / (pi * d)      # fréquence pour garder Vc
    print(f"Ø {d} mm : Vc = {Vc_at_N:5.1f} m/min à N constant ; "
          f"N nécessaire = {N_needed:6.0f} tr/min")
```

![Vitesse de coupe en fonction du diamètre à ≈ 796 tr/min : droite passant par l'origine, 200 m/min au diamètre 80, ≈ 50 m/min au diamètre 20 ; il faudrait ≈ 3183 tr/min au diamètre 20](img/cin-graphe-ex1.svg)

**Sur le graphe.**

- **Droite bleue.** À fréquence de rotation constante, la vitesse de coupe est une fonction linéaire du diamètre : la droite passe par l'origine.
- **Droite verte.** C'est la vitesse conseillée ; la droite bleue ne la coupe qu'au diamètre 80 mm.
- **Interprétation.** Au diamètre 20 mm, l'outil coupe quatre fois trop lentement, ce qui dégrade l'état de surface.

## Exercice 3 — Une roue de chariot

**Difficulté : 3/5**

Une roue de diamètre 200 mm roule sans glisser sur un rail horizontal ; son centre $C$ avance à 1,2 m/s vers la droite. On prend $\vec{x}$ vers la droite, $\vec{y}$ vers le haut, $\vec{z}$ vers l'avant de la figure.

1. Calculer la vitesse angulaire de la roue et donner le vecteur $\vec{\Omega}(\text{roue} / \text{rail})$.
2. Quelle est la vitesse du point de contact $I$ de la roue ?
3. Calculer, par la relation de changement de point, la vitesse du point haut $H$ et du point avant $M$, situé à la hauteur du centre.

**Solution**

1. La roue tourne autour de $I$, le CIR : $V_C = IC \times \omega$, d'où $\omega = 1{,}2 / 0{,}1 = 12$ rad/s. Pour avancer vers la droite, la roue tourne dans le sens horaire : $\vec{\Omega} = -12 \, \vec{z}$ rad/s.

2. Roulement sans glissement : $\vec{V}(I \in \text{roue} / \text{rail}) = \vec{0}$.

3. On trouve $\vec{V}(H) = 2{,}4 \, \vec{x}$ m/s, le double du centre, et $\vec{V}(M) = 1{,}2 \, \vec{x} - 1{,}2 \, \vec{y}$ m/s, de valeur $1{,}2 \sqrt{2} \approx 1{,}70$ m/s, dirigée vers l'avant et vers le bas. Chaque vitesse est perpendiculaire à la droite qui joint le point à $I$.

::: demonstration

**Données.** Rayon $r = 0{,}1$ m ; $\vec{V}(C) = v \, \vec{x}$ avec $v = 1{,}2$ m/s ; roulement sans glissement en $I$, donc $\vec{V}(I) = \vec{0}$.

**Étape 1, vitesse angulaire.** Formule de Varignon avec $\overrightarrow{CI} = -r \, \vec{y}$ et $\vec{\Omega} = \Omega_z \, \vec{z}$ :

$$\vec{V}(C) = \vec{V}(I) + \overrightarrow{CI} \wedge \vec{\Omega}$$

On remplace $\vec{V}(I)$ par $\vec{0}$, puis on sort les nombres du produit vectoriel :

$$\vec{V}(C) = (-r \, \vec{y}) \wedge (\Omega_z \, \vec{z}) = -r \, \Omega_z \, (\vec{y} \wedge \vec{z})$$

La base est directe, donc $\vec{y} \wedge \vec{z} = \vec{x}$ :

$$v \, \vec{x} = -r \, \Omega_z \, \vec{x}$$

On identifie les coordonnées sur $\vec{x}$, puis on divise par $-r$ :

$$v = -r \, \Omega_z \quad \text{donc} \quad \Omega_z = -\frac{v}{r} = -\frac{1{,}2}{0{,}1} = -12 \text{ rad/s}$$

**Étape 2, point haut**, avec $\overrightarrow{HI} = -2 \, r \, \vec{y}$ :

$$\vec{V}(H) = \vec{V}(I) + \overrightarrow{HI} \wedge \vec{\Omega} = (-2 \, r \, \vec{y}) \wedge (\Omega_z \, \vec{z}) = -2 \, r \, \Omega_z \, \vec{x}$$

On remplace $-r \, \Omega_z$ par $v$ :

$$\vec{V}(H) = 2 \, v \, \vec{x} = 2{,}4 \, \vec{x}$$

**Étape 3, point avant**, avec $\overrightarrow{MI} = -r \, \vec{x} - r \, \vec{y}$ :

$$\vec{V}(M) = (-r \, \vec{x} - r \, \vec{y}) \wedge (\Omega_z \, \vec{z})$$

On distribue le produit vectoriel, avec $\vec{x} \wedge \vec{z} = -\vec{y}$ et $\vec{y} \wedge \vec{z} = \vec{x}$ :

$$\vec{V}(M) = -r \, \Omega_z \, (-\vec{y}) - r \, \Omega_z \, \vec{x} = -r \, \Omega_z \, \vec{x} + r \, \Omega_z \, \vec{y}$$

On remplace $-r \, \Omega_z$ par $v$ :

$$\vec{V}(M) = v \, \vec{x} - v \, \vec{y}$$

La norme vient du théorème de Pythagore :

$$\|\vec{V}(M)\| = \sqrt{v^2 + v^2} = \sqrt{2 \, v^2} = v \sqrt{2} = 1{,}2 \sqrt{2} \approx 1{,}70 \text{ m/s}$$

**Conclusion.** $\Omega_z = -12$ rad/s ; $V(H) = 2{,}4$ m/s ; $V(M) \approx 1{,}70$ m/s, perpendiculaire à $IM$.

:::

```python run
def cross(u, v):
    """Produit vectoriel u ∧ v, en base orthonormée directe."""
    return (u[1] * v[2] - u[2] * v[1],
            u[2] * v[0] - u[0] * v[2],
            u[0] * v[1] - u[1] * v[0])


r = 0.1                   # rayon de la roue, en m
v = 1.2                   # vitesse du centre C, en m/s
Omega = (0, 0, -v / r)    # roulement sans glissement : Ω_z = -v / r, en rad/s
I = (0, -r, 0)            # point de contact, CIR, de vitesse nulle
points = (("C", (0, 0, 0)), ("H", (0, r, 0)), ("M", (r, 0, 0)))

for name, P in points:
    PI_vector = tuple(i - p for i, p in zip(I, P))
    # V(P) = V(I) + PI ∧ Ω, avec V(I) = 0 ; « + 0.0 » évite d'afficher « -0.00 »
    V = tuple(c + 0.0 for c in cross(PI_vector, Omega))
    norm = (V[0] ** 2 + V[1] ** 2) ** 0.5
    print(f"V({name}) = ({V[0]:.2f} ; {V[1]:.2f}) m/s, valeur {norm:.3f} m/s")
```

![Roue de diamètre 200 mm roulant sans glisser à 1,2 m/s : ω = 12 rad/s ; I immobile, centre 1,2 m/s, point haut 2,4 m/s, point avant ≈ 1,70 m/s vers l'avant et vers le bas](img/cin-graphe-ex2.svg)

**Sur le schéma.**

- **Point rouge.** Le point de contact $I$ est immobile ; toute la roue tourne autour de lui à cet instant.
- **Point haut.** Le plus éloigné de $I$, il va deux fois plus vite que le centre.
- **Point avant.** Sa vitesse est perpendiculaire au segment pointillé $IM$.
- **Interprétation.** Le calcul vectoriel et la construction autour du CIR donnent le même résultat.

## Exercice 4 — Le démarrage d'une broche

**Difficulté : 3/5**

**Énoncé.** La broche d'un centre d'usinage démarre et passe de 0 à 3000 tr/min en 2 s, avec une accélération angulaire constante. Un mandrin de rayon 80 mm est fixé sur la broche.

1. Calculer la vitesse angulaire finale et l'accélération angulaire $\dot{\omega}$.
2. Combien de tours la broche fait-elle pendant le démarrage ?
3. À la fin du démarrage, juste avant que la vitesse ne se stabilise, calculer la vitesse d'un point du bord du mandrin et les deux composantes de son accélération.

**Solution**

1. **Vitesses.** $\omega_f = 2 \pi \times 3000 / 60 \approx 314{,}2$ rad/s ; $\dot{\omega} = 314{,}2 / 2 \approx 157{,}1$ rad/s².
2. **Nombre de tours.** L'angle balayé vaut $\theta = 0{,}5 \times 157{,}1 \times 2^2 \approx 314{,}2$ rad, soit 50 tours.
3. **Bord du mandrin.** $V = 0{,}08 \times 314{,}2 \approx 25{,}1$ m/s ; $\Gamma_t = 0{,}08 \times 157{,}1 \approx 12{,}6$ m/s² ; $\Gamma_n = 0{,}08 \times 314{,}2^2 \approx 7896$ m/s². L'accélération normale écrase l'accélération tangentielle.

::: demonstration

**Données.** $\omega(0) = 0$ ; $N_f = 3000$ tr/min atteints à $t_f = 2$ s ; accélération angulaire constante ; $R = 0{,}08$ m.

**On cherche.** $\dot{\omega}$, l'angle balayé, puis la vitesse et l'accélération d'un point du bord à $t_f$.

**Raisonnement.** Démonstration directe : le mouvement de rotation est uniformément accéléré, on l'écrit comme le mouvement rectiligne uniformément accéléré, avec l'angle à la place de l'abscisse.

**Étape 1, accélération angulaire.** $\omega(t) = \dot{\omega} \, t$ car $\omega(0) = 0$ :

$$\omega_f = \frac{2 \pi \times 3000}{60} \approx 314{,}2 \text{ rad/s} \qquad \dot{\omega} = \frac{\omega_f}{t_f} \approx \frac{314{,}2}{2} \approx 157{,}1 \text{ rad/s}^2$$

**Étape 2, angle balayé.** On primitive $\omega(t)$, avec $\theta(0) = 0$ :

$$\theta(t_f) = 0{,}5 \times \dot{\omega} \, t_f^2 \approx 0{,}5 \times 157{,}1 \times 4 \approx 314{,}2 \text{ rad}$$

Un tour vaut $2 \pi$ rad, d'où $314{,}2 / (2 \pi) = 50$ tours.

**Étape 3, vitesse du bord.**

$$V = R \, \omega_f = 0{,}08 \times 314{,}2 \approx 25{,}1 \text{ m/s}$$

**Étape 4, accélération du bord.** La composante tangentielle vient de la variation de $\omega$, la composante normale de la rotation elle-même :

$$\Gamma_t = R \, \dot{\omega} \approx 0{,}08 \times 157{,}1 \approx 12{,}6 \text{ m/s}^2 \qquad \Gamma_n = R \, \omega_f^2 \approx 0{,}08 \times 314{,}2^2 \approx 7896 \text{ m/s}^2$$

**Conclusion.** La broche accélère de 157,1 rad/s² et fait 50 tours ; au bord du mandrin, $V \approx 25{,}1$ m/s, $\Gamma_t \approx 12{,}6$ m/s² et $\Gamma_n \approx 7896$ m/s².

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
print(f"ω final = {fr(omega_final)} rad/s ; accélération angulaire = {fr(angular_acceleration)} rad/s²")
print(f"angle balayé = {fr(angle)} rad, soit {fr(angle / (2 * pi), 0)} tours")
print(f"bord : V = {fr(RADIUS * omega_final)} m/s ; "
      f"Γt = {fr(RADIUS * angular_acceleration)} m/s² ; Γn = {fr(RADIUS * omega_final ** 2, 0)} m/s²")
```

![Exercice 4 : vitesse angulaire de la broche en fonction du temps, droite de 0 à ≈ 314,2 rad/s en 2 s, pente 157,1 rad/s² ; l'aire du triangle sous la droite vaut ≈ 314,2 rad, soit 50 tours](img/cin-broche.svg)

**Sur le graphe.**

- **Droite bleue.** La vitesse angulaire croît de 157,1 rad/s chaque seconde : c'est la pente.
- **Aire bleue.** Le triangle sous la droite vaut l'angle balayé, ≈ 314,2 rad, soit 50 tours.
- **Interprétation.** Comme en translation, l'aire sous la courbe de vitesse donne le déplacement, ici un angle.

## Exercice 5 — Une barre guidée par deux coulisseaux

**Difficulté : 4/5**

**Énoncé.** Sur un manipulateur, une barre $AB$ de longueur $L = 0{,}6$ m relie deux coulisseaux. Le coulisseau $A$ est guidé sur l'axe horizontal $(O, \vec{x})$, le coulisseau $B$ sur l'axe vertical $(O, \vec{y})$. À l'instant étudié, la barre fait 30° avec l'horizontale et $A$ s'éloigne de $O$ à 0,5 m/s.

1. Construire le centre instantané de rotation $I$ de la barre et donner ses coordonnées.
2. En déduire la vitesse angulaire de la barre et son sens.
3. Calculer la vitesse du coulisseau $B$ et celle du milieu $M$ de la barre.
4. Contrôler la vitesse de $B$ par équiprojectivité.

**Solution**

1. **CIR.** La vitesse de $A$ est horizontale, donc $I$ est sur la verticale de $A$ ; celle de $B$ est verticale, donc $I$ est sur l'horizontale de $B$. Avec $A \approx (0{,}520 \,;\, 0)$ et $B = (0 \,;\, 0{,}300)$, on trouve $I \approx (0{,}520 \,;\, 0{,}300)$.
2. **Vitesse angulaire.** $\omega = V_A / IA = 0{,}5 / 0{,}3 \approx 1{,}67$ rad/s, dans le sens trigonométrique.
3. **Vitesses.** $V_B = IB \times \omega \approx 0{,}520 \times 1{,}67 \approx 0{,}866$ m/s, vers le bas ; $M$ est à $L / 2 = 0{,}3$ m de $I$, donc $V_M = 0{,}5$ m/s.
4. **Contrôle.** Les projections de $\vec{V}(A)$ et de $\vec{V}(B)$ sur la barre valent toutes deux $-0{,}433$ m/s.

::: demonstration

**Données.** $L = 0{,}6$ m ; angle de la barre avec l'horizontale $\varphi = 30°$ ; $\vec{V}(A) = 0{,}5 \, \vec{x}$ m/s ; $\vec{V}(B)$ portée par $\vec{y}$.

**On cherche.** Le CIR, la vitesse angulaire de la barre, les vitesses de $B$ et de $M$.

**Raisonnement.** Démonstration directe : le CIR est à l'intersection des perpendiculaires aux vitesses ; chaque vitesse vaut la distance au CIR multipliée par $\omega$.

**Étape 1, positions.** $A$ est sur $(Ox)$ et $B$ sur $(Oy)$, à la distance $L$ l'un de l'autre :

$$x_A = L \cos \varphi \approx 0{,}6 \times 0{,}866 \approx 0{,}520 \text{ m} \qquad y_B = L \sin \varphi = 0{,}6 \times 0{,}5 = 0{,}300 \text{ m}$$

**Étape 2, CIR.** La perpendiculaire en $A$ à $\vec{V}(A)$ est la droite $x = x_A$ ; la perpendiculaire en $B$ à $\vec{V}(B)$ est la droite $y = y_B$. Elles se coupent en $I \approx (0{,}520 \,;\, 0{,}300)$. Le triangle $OAIB$ est un rectangle, donc $IA = y_B = 0{,}300$ m et $IB = x_A \approx 0{,}520$ m.

**Étape 3, vitesse angulaire.** $A$ tourne autour de $I$ à la distance $IA$ :

$$\omega = \frac{V_A}{IA} = \frac{0{,}5}{0{,}300} \approx 1{,}667 \text{ rad/s}$$

$A$, sous $I$, part vers la droite : la barre tourne dans le sens trigonométrique.

**Étape 4, vitesse de $B$.** $B$, à gauche de $I$, descend :

$$V_B = IB \times \omega \approx 0{,}520 \times 1{,}667 \approx 0{,}866 \text{ m/s}$$

**Étape 5, vitesse de $M$.** Dans le rectangle, la diagonale $IO$ coupe la diagonale $AB$ en son milieu $M$, et les diagonales ont la même longueur $L$ : $IM = L / 2 = 0{,}3$ m, d'où $V_M = 0{,}3 \times 1{,}667 = 0{,}5$ m/s.

**Étape 6, équiprojectivité.** La direction de la barre est $\vec{u} = \overrightarrow{AB} / L = -\cos \varphi \, \vec{x} + \sin \varphi \, \vec{y} \approx -0{,}866 \, \vec{x} + 0{,}5 \, \vec{y}$ :

$$\vec{V}(A) \cdot \vec{u} \approx 0{,}5 \times (-0{,}866) \approx -0{,}433 \qquad \vec{V}(B) \cdot \vec{u} \approx -0{,}866 \times 0{,}5 \approx -0{,}433$$

**Conclusion.** $I \approx (0{,}520 \,;\, 0{,}300)$ ; $\omega \approx 1{,}67$ rad/s ; $V_B \approx 0{,}866$ m/s vers le bas ; $V_M = 0{,}5$ m/s.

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
I = (A[0], B[1])                          # intersection des perpendiculaires aux vitesses
omega = SPEED_A / hypot(A[0] - I[0], A[1] - I[1])
speed_B = omega * hypot(B[0] - I[0], B[1] - I[1])
speed_M = omega * hypot(M[0] - I[0], M[1] - I[1])
print(f"I = ({fr(I[0])} ; {fr(I[1])}) m ; ω = {fr(omega)} rad/s")
print(f"V(B) = {fr(speed_B)} m/s vers le bas ; V(M) = {fr(speed_M)} m/s")

u = ((B[0] - A[0]) / BAR_LENGTH, (B[1] - A[1]) / BAR_LENGTH)
print(f"projections sur la barre : V(A)·u = {fr(SPEED_A * u[0])} ; V(B)·u = {fr(-speed_B * u[1])}")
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

1. $V_A = R \, \omega = 0{,}05 \times 62{,}8 \approx 3{,}14$ m/s, perpendiculairement à $OA$. La liaison pivot en $A$ impose que le centre de l'articulation ait la même vitesse, qu'on le considère sur la manivelle ou sur la bielle.

2. $A$ a pour coordonnées $(25 \,;\, 25 \sqrt{3}) \approx (25 \,;\, 43{,}3)$ mm. $B$ est sur l'axe, à la distance $L$ de $A$ : $x_B = 25 + \sqrt{200^2 - 43{,}3^2} \approx 220{,}3$ mm.

3. La projection de $\vec{V}(A)$ sur la direction de la bielle vaut environ 3,00 m/s. La vitesse de $B$, portée par $\vec{x}$, doit avoir la même projection ; la direction de la bielle fait un angle de ≈ 12,5° avec l'axe, d'où $V_B \approx 3{,}00 / 0{,}976 \approx 3{,}07$ m/s, dirigée vers $O$.

4. Pour $\theta = 90°$, $\vec{V}(A)$ est parallèle à l'axe, comme $\vec{V}(B)$ ; l'équiprojectivité impose alors $V_B = V_A \approx 3{,}14$ m/s : la bielle est, à cet instant, en **translation**. La vitesse maximale du coulisseau, ≈ 3,24 m/s, est atteinte un peu avant, vers 77°.

::: demonstration

**Données.** $R = 50$ mm ; $L = 200$ mm ; $N = 600$ tr/min ; $\theta = 60°$.

**Étape 1, vitesse de $A$.** Rotation autour de $O$ : on dérive $\overrightarrow{OA} = R \, (\cos \theta \, \vec{x} + \sin \theta \, \vec{y})$ par rapport au temps, avec $\dfrac{\mathrm{d}\theta}{\mathrm{d}t} = \omega$ :

$$\omega = \frac{2 \pi N}{60} \qquad \vec{V}(A) = R \, \omega \, (-\sin \theta \, \vec{x} + \cos \theta \, \vec{y})$$

Application numérique :

$$\omega \approx 62{,}83 \text{ rad/s} \qquad \vec{V}(A) \approx 3{,}142 \times (-0{,}866 \, \vec{x} + 0{,}5 \, \vec{y}) \approx -2{,}721 \, \vec{x} + 1{,}571 \, \vec{y} \text{ m/s}$$

**Étape 2, position de $B$.** $A$ a pour coordonnées $(R \cos \theta \,;\, R \sin \theta)$ et $B$ a pour coordonnées $(x_B \,;\, 0)$. La longueur de la bielle vaut $L$ :

:::: calcul Position du pied de bielle
- [2] Le carré de la distance $AB$ vaut $L^2$ :

  $$(x_B - R \cos \theta)^2 + (0 - R \sin \theta)^2 = L^2$$

- [4] Le carré d'un opposé est le même : $(0 - R \sin \theta)^2 = R^2 \sin^2 \theta$.
- [3] On retranche $R^2 \sin^2 \theta$ aux deux membres :

  $$(x_B - R \cos \theta)^2 = L^2 - R^2 \sin^2 \theta$$

- [4] $B$ est à droite de $A$ : on prend la racine carrée positive, puis on ajoute $R \cos \theta$ aux deux membres.
- [2] La position du pied de bielle est :

  $$x_B = R \cos \theta + \sqrt{L^2 - R^2 \sin^2 \theta}$$

- [1] Application numérique :

  $$x_B = 50 \times 0{,}5 + \sqrt{200^2 - 50^2 \times 0{,}75} = 25 + \sqrt{40\,000 - 1875} \approx 220{,}3 \text{ mm}$$

::::

**Étape 3, direction de la bielle.**

$$\vec{u} = \frac{\overrightarrow{AB}}{L} \approx \frac{195{,}26 \, \vec{x} - 43{,}30 \, \vec{y}}{200} \approx 0{,}976 \, \vec{x} - 0{,}217 \, \vec{y}$$

**Étape 4, équiprojectivité**, avec $\vec{V}(B) = V_{Bx} \, \vec{x}$ ; on divise par $L$ les deux membres de $\vec{V}(B) \cdot \overrightarrow{AB} = \vec{V}(A) \cdot \overrightarrow{AB}$ :

$$\vec{V}(B) \cdot \vec{u} = \vec{V}(A) \cdot \vec{u}$$

$\vec{V}(B)$ n'a qu'une coordonnée sur $\vec{x}$, donc son produit scalaire avec $\vec{u}$ vaut $V_{Bx} \, u_x$ :

$$V_{Bx} \, u_x = \vec{V}(A) \cdot \vec{u}$$

On divise les deux membres par $u_x$, non nul :

$$V_{Bx} = \frac{\vec{V}(A) \cdot \vec{u}}{u_x}$$

Application numérique :

$$V_{Bx} = \frac{-2{,}721 \times 0{,}976 + 1{,}571 \times (-0{,}217)}{0{,}976} \approx \frac{-2{,}997}{0{,}976} \approx -3{,}07 \text{ m/s}$$

**Étape 5, cas $\theta = 90°$.** $\vec{V}(A) = -R \, \omega \, \vec{x}$ est parallèle à $\vec{V}(B)$ ; leurs projections sur $\vec{u}$ sont égales et $u_x \neq 0$, donc $V_{Bx} = -R \, \omega \approx -3{,}142$ m/s.

**Conclusion.** $V_B \approx 3{,}07$ m/s à 60° et $V_B \approx 3{,}14$ m/s à 90°.

:::

```python run
from math import pi, sin, cos, sqrt, radians

R = 0.050                 # longueur de la manivelle OA, en m
L = 0.200                 # longueur de la bielle AB, en m
N = 600                   # fréquence de rotation, en tr/min
SECONDS_PER_MINUTE = 60
DT = 1e-6                 # pas de la dérivation numérique, en s
omega = 2 * pi * N / SECONDS_PER_MINUTE   # vitesse angulaire, en rad/s


def slider_position(theta):
    """Position du coulisseau : x_B = R cos θ + √(L² − R² sin² θ), en m."""
    return R * cos(theta) + sqrt(L**2 - (R * sin(theta))**2)


def slider_speed(angle_deg):
    """Vitesse du coulisseau par équiprojectivité sur la bielle, en m/s."""
    theta = radians(angle_deg)
    A = (R * cos(theta), R * sin(theta))
    V_A = (-R * omega * sin(theta), R * omega * cos(theta))
    u = ((slider_position(theta) - A[0]) / L, -A[1] / L)   # direction de la bielle, de A vers B
    projection = V_A[0] * u[0] + V_A[1] * u[1]              # V(A) · u
    return projection / u[0]    # u_x ≠ 0 : la bielle n'est jamais verticale, car L > R


theta_60 = radians(60)
x_B_mm = slider_position(theta_60) * 1000
print(f"ω = {omega:.2f} rad/s ; V(A) = {R * omega:.3f} m/s ; xB(60°) = {x_B_mm:.1f} mm")
print(f"V(B) à 60° : {slider_speed(60):.3f} m/s ; à 90° : {slider_speed(90):.3f} m/s")

# contrôle par dérivation numérique de x_B(t), avec θ = ω t
x_after = slider_position(theta_60 + omega * DT)
x_before = slider_position(theta_60 - omega * DT)
print(f"contrôle à 60° : {(x_after - x_before) / (2 * DT):.3f} m/s")

angle_max = max(range(181), key=lambda angle: abs(slider_speed(angle)))
speed_max = abs(slider_speed(angle_max))
print(f"vitesse maximale du coulisseau : {speed_max:.2f} m/s vers θ = {angle_max}°")
```

![Équiprojectivité sur la bielle à θ = 60° : V(A) ≈ 3,14 m/s, projection ≈ 3,00 m/s sur AB, d'où V(B) ≈ 3,07 m/s ; en dessous, la vitesse du coulisseau en fonction de θ, ≈ 3,14 m/s à 90° et maximale, ≈ 3,24 m/s, vers 77°](img/cin-graphe-ex3.svg)

**Sur le graphe.**

- **En haut.** Les deux flèches rouges en pointillés, projections de $\vec{V}(A)$ et de $\vec{V}(B)$ sur la bielle, ont la même longueur : c'est l'équiprojectivité.
- **En bas.** À cause de l'inclinaison de la bielle, la vitesse du coulisseau n'est pas une sinusoïde : elle culmine vers 77° et dépasse légèrement $R \, \omega$.
- **Interprétation.** C'est cette loi entrée-sortie qui fixe la vitesse de frappe de la presse.

## Exercice 7 — Une came excentrique qui soulève un poussoir (exercice pivot : cadence limite)

**Difficulté : 5/5**

**Énoncé.** Sur un distributeur de pièces, un disque de rayon $r = 30$ mm tourne autour d'un axe fixe $O$ placé à $e = 10$ mm de son centre $C$ : c'est une **came excentrique**. Un poussoir à plateau, guidé verticalement, repose sur le disque. Seul son poids le maintient en contact. On veut savoir jusqu'à quelle fréquence de rotation la came peut tourner sans que le poussoir décolle. On prend $g = 9{,}81$ m/s².

![Exercice 7 : came excentrique, disque de rayon 30 mm tournant autour de O, à 10 mm de son centre C ; poussoir à plateau guidé verticalement, posé sur le disque, tenu par son seul poids ; θ repère la droite OC par rapport à l'horizontale](img/cin-came.svg)

**Rappel.** [Dérivée d'une fonction composée](../../mathematiques/fil-1-linearite/derivees-differentielles.md) : la dérivée de $t \mapsto \sin(\omega t)$ est $t \mapsto \omega \cos(\omega t)$, et celle de $t \mapsto \cos(\omega t)$ est $t \mapsto -\omega \sin(\omega t)$.

**Rappel.** [Sinus et cosinus d'un angle en radians](../../mathematiques/fil-3-trigonometrie/radians-cercle-trigo.md) : pour tout angle $\theta$, $\sin \theta$ et $\cos \theta$ restent entre $-1$ et $1$.

1. Le plateau touche le disque en son point le plus haut. Montrer que la hauteur du plateau au-dessus de $O$ vaut $y(t) = r + e \sin(\omega t)$, avec $\theta = \omega t$.
2. Établir la vitesse $v(t)$ et l'accélération $a(t)$ du poussoir. Donner leurs valeurs maximales à 300 tr/min.
3. Le poussoir n'est tiré vers le bas que par son poids : il ne peut pas descendre avec une accélération supérieure à $g$. En déduire la condition de contact, puis la fréquence de rotation maximale.
4. Le cahier des charges demande 300 tr/min. Conclure.

**Solution**

1. **Position.** $C$ a pour hauteur $e \sin \theta$ au-dessus de $O$ ; le point le plus haut du disque est à $r$ au-dessus de $C$ : $y = r + e \sin(\omega t)$.
2. **Dérivées.** $v(t) = e \, \omega \cos(\omega t)$ et $a(t) = -e \, \omega^2 \sin(\omega t)$. À 300 tr/min, $\omega \approx 31{,}4$ rad/s : $v_{max} = e \, \omega \approx 0{,}314$ m/s et $a_{max} = e \, \omega^2 \approx 9{,}87$ m/s².
3. **Contact.** En haut de course, la came demande au poussoir une accélération de $e \, \omega^2$ vers le bas. Il faut $e \, \omega^2 \leq g$, soit $\omega \leq \sqrt{g / e} \approx 31{,}3$ rad/s, donc $N \leq 299$ tr/min environ.
4. **Conclusion.** À 300 tr/min, $e \, \omega^2 \approx 9{,}87$ m/s² dépasse $g$ : le poussoir décolle un instant en haut de course et retombe sur la came en la frappant.

**Décision : à 300 tr/min, la came demande 9,87 m/s², plus que g ; on ajoute un ressort de rappel sur le poussoir, ou, sans ressort, on limite la came à 280 tr/min, où l'accélération demandée tombe à 8,60 m/s², avec 12 % de marge sous g.**

::: demonstration

**Données.** $r = 0{,}030$ m ; $e = 0{,}010$ m ; poussoir tenu par son seul poids ; $g = 9{,}81$ m/s² ; cadences étudiées 300 et 280 tr/min.

**On cherche.** La loi du mouvement du poussoir, puis la fréquence de rotation maximale sans décollement.

**Raisonnement.** Démonstration directe : on écrit la position du poussoir en fonction de l'angle de la came, on la dérive deux fois par rapport au temps, puis on compare l'accélération demandée vers le bas à celle que le poids peut donner.

**Étape 1, position.** Avec $\theta = \omega t$, le centre $C$ est à la hauteur $e \sin \theta$ au-dessus de $O$. Le plateau, horizontal, touche le disque en son point le plus haut, à $r$ au-dessus de $C$ :

$$y(t) = r + e \sin(\omega t)$$

**Étape 2, vitesse.** On dérive, avec la dérivée de la fonction composée :

$$v(t) = y'(t) = e \, \omega \cos(\omega t)$$

**Étape 3, accélération.** On dérive encore :

$$a(t) = v'(t) = -e \, \omega^2 \sin(\omega t)$$

Comme $\cos$ et $\sin$ restent entre $-1$ et $1$, les valeurs maximales sont $e \, \omega$ et $e \, \omega^2$. À 300 tr/min :

$$\omega = \frac{2 \pi \times 300}{60} \approx 31{,}42 \text{ rad/s} \qquad e \, \omega \approx 0{,}314 \text{ m/s} \qquad e \, \omega^2 \approx 9{,}87 \text{ m/s}^2$$

**Étape 4, condition de contact.** En haut de course, $\sin(\omega t) = 1$ et $a = -e \, \omega^2$ : le poussoir doit freiner sa montée puis redescendre avec une accélération $e \, \omega^2$ vers le bas. Le plateau ne fait que pousser sur le poussoir : seule la pesanteur le tire vers le bas, avec au plus $g$, comme en chute libre. Le contact est donc conservé si :

$$e \, \omega^2 \leq g \quad \text{donc} \quad \omega \leq \sqrt{\frac{g}{e}} = \sqrt{\frac{9{,}81}{0{,}010}} \approx 31{,}32 \text{ rad/s}$$

**Étape 5, fréquence maximale.**

$$N_{max} = \frac{60 \, \omega_{max}}{2 \pi} \approx \frac{60 \times 31{,}32}{2 \pi} \approx 299{,}1 \text{ tr/min}$$

**Étape 6, choix de la cadence.** À 280 tr/min, $\omega \approx 29{,}32$ rad/s :

$$e \, \omega^2 \approx 0{,}010 \times 29{,}32^2 \approx 8{,}60 \text{ m/s}^2$$

La marge vaut $1 - 8{,}60 / 9{,}81 \approx 12$ %.

**Conclusion.** Sans ressort, le poussoir suit la came jusqu'à 299 tr/min environ : 300 tr/min est juste au-delà, et 280 tr/min laisse 12 % de marge.

:::

```python run
from math import pi, sqrt

ECCENTRICITY = 0.010      # distance OC, en m
GRAVITY = 9.81            # m/s²
SECONDS_PER_MINUTE = 60
SPEEDS_RPM = (280, 300)   # cadences étudiées, en tr/min


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def omega_of(rpm):
    return 2 * pi * rpm / SECONDS_PER_MINUTE


for rpm in SPEEDS_RPM:
    omega = omega_of(rpm)
    max_speed = ECCENTRICITY * omega
    max_acceleration = ECCENTRICITY * omega ** 2
    margin = 1 - max_acceleration / GRAVITY
    state = "contact gardé" if max_acceleration <= GRAVITY else "le poussoir décolle"
    print(f"{rpm} tr/min : v max = {fr(max_speed, 3)} m/s ; "
          f"a max = {fr(max_acceleration)} m/s² ; marge {fr(100 * margin, 0)} % ({state})")

omega_max = sqrt(GRAVITY / ECCENTRICITY)
print(f"fréquence maximale sans ressort : {fr(omega_max * SECONDS_PER_MINUTE / (2 * pi), 1)} tr/min")
```

![Exercice 7 : accélération du poussoir sur un tour de came, a = −e ω² sin θ, pour 280 et 300 tr/min ; minimum −8,60 m/s² à 280 tr/min, −9,87 m/s² à 300 tr/min ; la droite a = −9,81 m/s² (−g) est franchie seulement à 300 tr/min, autour de θ = 90°](img/cin-came-graphe.svg)

**Sur le graphe.**

- **Courbe verte.** À 280 tr/min, l'accélération du poussoir descend jusqu'à −8,60 m/s², au-dessus de la droite rouge.
- **Courbe orange.** À 300 tr/min, elle descend jusqu'à −9,87 m/s² et franchit la droite rouge vers 90°, en haut de course.
- **Droite rouge.** C'est $-g$ : la plus forte accélération vers le bas que le poids peut donner au poussoir.
- **Interprétation.** Là où la courbe passe sous $-g$, la came s'éloigne plus vite que le poussoir ne peut tomber : il décolle.

# Ce qu'il faut retenir

- La vitesse d'un point se note avec le point, le solide auquel il appartient et le repère par rapport auquel il se déplace.
  - $\boldsymbol{\vec{V}(M \in S / R)}$
- En rotation autour d'un axe fixe, tous les points ont la même vitesse angulaire, et leur vitesse croît avec la distance à l'axe.
  - $\boldsymbol{\omega = \dfrac{2 \pi N}{60}}$
  - $\boldsymbol{V = R \, \omega}$
  - $\boldsymbol{\Gamma_n = R \, \omega^2}$
- La relation de changement de point donne la vitesse de tout point d'un solide.
  - $\boldsymbol{\vec{V}(B \in S / R) = \vec{V}(A \in S / R) + \overrightarrow{BA} \wedge \vec{\Omega}(S / R)}$
- Deux points d'un même solide ont des vitesses de même projection sur la droite qui les joint.
  - $\boldsymbol{\vec{V}(A) \cdot \overrightarrow{AB} = \vec{V}(B) \cdot \overrightarrow{AB}}$
- En roulement sans glissement, le point de contact est le centre instantané de rotation : sa vitesse est nulle.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Convertir une fréquence de rotation | $\omega = 2 \pi N / 60$ | Les formules |
| Calculer une vitesse en rotation | $V = R \, \omega$ | Exemple travaillé |
| Vérifier la vitesse au bord d'un disque | $V = R \, \omega$ | Exercice 1 |
| Régler une fréquence de broche | $N = 1000 \, V_c / (\pi D)$ | Exercice 2 |
| Calculer la vitesse d'un point d'un solide | relation de changement de point | Exercice 3 |
| Exploiter un roulement sans glissement | $\vec{V}(I) = \vec{0}$, CIR au contact | Exercice 3 |
| Étudier un démarrage en rotation | $\Gamma_t = R \, \dot{\omega}$, $\Gamma_n = R \, \omega^2$ | Exercice 4 |
| Trouver un CIR par construction | intersection des perpendiculaires aux vitesses | Exercice 5 |
| Trouver la vitesse d'un coulisseau | équiprojectivité sur la bielle | Exercice 6 |
| Trouver une cadence limite de came | dériver deux fois $y(t)$, comparer $e \, \omega^2$ à $g$ | Exercice 7 |

# Ressources et liens

- [Vidéos : torseur cinématique et champ des vitesses (YouTube)](https://www.youtube.com/results?search_query=torseur+cin%C3%A9matique+champ+des+vitesses+solide)
- [Vidéos : équiprojectivité et centre instantané de rotation (YouTube)](https://www.youtube.com/results?search_query=%C3%A9quiprojectivit%C3%A9+centre+instantan%C3%A9+de+rotation+bielle+manivelle)
- [Vidéos : vitesse de coupe et fréquence de rotation en tournage (YouTube)](https://www.youtube.com/results?search_query=vitesse+de+coupe+fr%C3%A9quence+de+rotation+tournage)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
