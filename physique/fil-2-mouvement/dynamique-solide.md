---
id: Timmy-PHY-MVT-DSOL-001
titre: Dynamique du solide (F313)
niveau: avance
classe: BAC+1
filiere: [BUT]
tags: [but-gmp, F313, dynamique, principe fondamental de la dynamique, moment d'inertie, théorème de Huygens, couple, balourd]
metiers: [Conception mécanique et calcul, Maintenance]
ordre: 6
resume: Pour lancer, freiner ou équilibrer une pièce de machine, il faut relier les efforts au mouvement. Quand une pièce avance, la somme des forces fait varier sa vitesse, d'autant moins que sa masse est grande. Quand elle tourne autour d'un axe fixe, le couple fait varier sa vitesse de rotation, d'autant moins que son moment d'inertie est grand. Ce cours apprend à calculer ce moment d'inertie, puis à choisir un moteur, un frein ou un volant.
---

> **Fil rouge 2 (mouvement)** · **Vient de** : [cinématique du point et du solide](cinematique-point-solide.md) (BUT), [statique du solide](../fil-1-forces-equilibre/statique-solide-liaisons.md) (BUT) · outils mathématiques : [dérivées et différentielles](../../mathematiques/fil-1-linearite/derivees-differentielles.md), [intégrales](../../mathematiques/fil-1-linearite/integrales.md) (moment d'inertie) · **Sert à** : [bilans de puissance et choix d'un moteur](../fil-3-energie-puissance/energetique-bilans-puissance.md) (BUT), [transmissions, engrenages et vibrations](../../mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md) (BUT), dimensionner les guidages, équilibrer les pièces tournantes

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R3.01 « Mécanique » : géométrie des masses, principe fondamental de la dynamique pour des mouvements simples ; cette ressource est en 2e année, ce cours la prépare

**À la fin de ce cours, vous saurez :**

- calculer le moment d'inertie d'une pièce, même décalée de l'axe (exercices 1, 4 et 7) ;
- calculer la durée d'un démarrage ou d'un freinage (exercices 1, 5 et 6) ;
- calculer l'effort qui freine une table ou celui d'une masse mal répartie (exercices 2 et 3) ;
- contrôler un calcul par un bilan d'énergie (exercice 5) ;
- choisir un moteur ou un volant (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

Une table de fraiseuse lancée ne s'arrête pas d'un coup, et une meule met plusieurs secondes à atteindre sa vitesse. Dans les deux cas, il faut un effort pour changer le mouvement : ce cours le calcule.

## Du mouvement à ses causes

La cinématique décrit le mouvement ; la dynamique l'**explique** par les actions mécaniques qui s'exercent sur le solide.

<!-- zone-niveau pfd-referentiel-galileen : Première → BAC+1 -->

::: niveau Première
En Première, la deuxième loi de Newton relie les forces au mouvement d'un système modélisé par un point matériel. La somme des forces provoque une variation du vecteur vitesse $\Delta\vec{v}$, de même direction et de même sens qu'elle.

Pour une même somme des forces, cette variation est d'autant plus faible que la masse est grande. On applique la loi dans le référentiel terrestre, lié ici au bâti de la machine. La Terminale précisera que ce référentiel est considéré comme **galiléen**.

Le **principe fondamental de la dynamique** (PFD), vu au BUT, étend cette loi à une pièce entière, qui peut aussi tourner. Il dit deux choses :

- la somme des forces fait varier la vitesse de la pièce, comme en Première ;
- les actions qui font tourner la pièce font varier sa vitesse de rotation.

Prenons un volant d'inertie de 25 kg, au repos. Un moteur le fait tourner : il atteint 300 tours par minute en 1,57 s. Sans moteur, il resterait au repos.

La [statique](../fil-1-forces-equilibre/statique-solide-liaisons.md) est le cas particulier où les forces et leurs effets de rotation se compensent. Le vecteur vitesse et la vitesse de rotation ne varient alors pas.
:::

::: niveau Terminale
En Terminale, la deuxième loi de Newton s'énonce dans un **référentiel galiléen** : $\sum \vec{F}_{\text{ext}} = m \, \vec{a}_G$. La somme des forces extérieures est égale à la masse du système multipliée par le vecteur accélération de son centre de masse. Pour les mécanismes de l'atelier, le référentiel lié au bâti de la machine est considéré comme galiléen.

Le **principe fondamental de la dynamique** (PFD), vu au BUT, reprend cette loi pour un solide. Il lui ajoute une seconde équation, pour la rotation : les actions qui font tourner le solide font varier sa vitesse de rotation.

Au BUT, on réunit ces deux équations dans un seul objet, le **torseur**. Cet outil n'est pas au programme de Terminale. Il rassemble la somme des forces et la somme de leurs moments, c'est-à-dire de leurs effets de rotation, définis plus bas.

La [statique](../fil-1-forces-equilibre/statique-solide-liaisons.md), l'équilibre vu en Terminale, est le cas particulier où le centre de masse n'accélère pas et où la vitesse de rotation ne varie pas.
:::

::: niveau BAC+1
Le **principe fondamental de la dynamique** (PFD) affirme qu'il existe des repères particuliers, dits **galiléens**. Dans ces repères, le torseur des actions mécaniques extérieures appliquées à un solide est égal à son **torseur dynamique**, qui rassemble les accélérations de ses masses.

Pour les mécanismes de l'atelier, le repère lié au bâti de la machine est considéré comme galiléen. La [statique](../fil-1-forces-equilibre/statique-solide-liaisons.md) est le cas particulier où le torseur dynamique est nul.
:::

::: facile
La **dynamique** cherche la cause du mouvement.
Cette cause, ce sont les forces.
Un principe relie les forces et le mouvement.
C'est le **principe fondamental de la dynamique**.
:::

## Le théorème de la résultante dynamique

<!-- zone-niveau resultante-dynamique : Première → BAC+1 -->

::: niveau Première
La première équation du PFD s'appelle au BUT le **théorème de la résultante dynamique** ; la **résultante** y désigne la somme des forces. C'est la deuxième loi de Newton de Première. On l'écrit sous une forme approchée entre deux instants voisins, séparés d'une durée $\Delta t$ : $\sum \vec{F} \approx m \, \Delta \vec{v} / \Delta t$.

Prenons la table d'une fraiseuse (exercice 2). Elle a une masse de 200 kg, roule à 1 m/s et s'arrête en 0,1 s, en ralentissant régulièrement. Sa vitesse diminue donc de 10 m/s chaque seconde. La vis qui la freine exerce $200 \times 10 = 2000$ N vers l'arrière, dans le sens de $\Delta \vec{v}$.

Pris sur une durée de plus en plus courte, le quotient $\Delta \vec{v} / \Delta t$ s'appellera le vecteur **accélération** en Terminale.

Cette équation suffit pour une pièce en translation, comme la table d'une machine. Tous ses points ont le même mouvement : on peut la modéliser par un point matériel.
:::

::: niveau Terminale
La première équation du PFD s'appelle au BUT le **théorème de la résultante dynamique**. C'est la deuxième loi de Newton de Terminale, $\sum \vec{F}_{\text{ext}} = m \, \vec{a}_G$, où $\vec{a}_G$ est la dérivée du vecteur vitesse du centre de masse $G$.

Les mots changent au BUT : on dit **résultante** pour la somme des forces et **centre d'inertie** pour le centre de masse. L'accélération se note $\vec{\Gamma}(G / R_0)$, où $R_0$ désigne le repère.

Prenons la table d'une fraiseuse (exercice 2). Elle a une masse de 200 kg et passe de 1 m/s à l'arrêt en 0,1 s, à accélération constante. Son accélération vaut $(0 - 1) / 0{,}1 = -10$ m/s² sur l'axe du mouvement. La vis exerce donc $200 \times (-10) = -2000$ N, soit 2000 N vers l'arrière.

Cette équation suffit pour un solide en translation, comme la table d'une machine : tous ses points ont alors la même accélération que $G$.
:::

::: niveau BAC+1
Les forces du PFD donnent le **théorème de la résultante dynamique**. La somme des forces extérieures est égale à la masse multipliée par l'accélération du **centre d'inertie** $G$.

C'est la deuxième loi de Newton du lycée, appliquée au centre d'inertie du solide. Elle suffit pour un solide en translation, comme la table d'une machine.
:::

::: facile
Somme des forces = masse × accélération.
On utilise l'accélération du **centre de gravité**.
Plus la pièce est lourde, plus il faut de force.
:::

## Le théorème du moment dynamique autour d'un axe fixe

<!-- zone-niveau moment-dynamique : Première → BAC+1 -->

::: niveau Première
Quand une pièce tourne autour d'un axe fixe, on décrit sa rotation par sa **vitesse angulaire** $\omega$. C'est l'angle, en radians, dont elle tourne chaque seconde. Le radian est vu en mathématiques de Première : un tour complet vaut $2\pi$ rad, soit environ 6,28 rad.

Par exemple, à 300 tours par minute, un volant fait $300 / 60 = 5$ tours par seconde, donc $\omega = 5 \times 2\pi \approx 31{,}4$ rad/s. La vitesse angulaire n'est pas au programme de physique-chimie de Première : elle est vue en terminale STI2D et au BUT.

Ce qui fait tourner la pièce, c'est le **moment** d'une force. Pour une force perpendiculaire au rayon, il vaut la force multipliée par sa distance à l'axe, en newtons-mètres (N·m). Une force de 50 N au bord du volant, à 0,2 m de l'axe, a un moment de $50 \times 0{,}2 = 10$ N·m. Cette notion est définie en terminale STI2D.

Le **théorème du moment dynamique**, vu au BUT, joue en rotation le rôle de la deuxième loi de Newton : la somme des moments fait varier la vitesse angulaire. Sous 10 N·m, le volant de l'exemple travaillé gagne environ 20 rad/s chaque seconde. Au BUT, on dit que son **accélération angulaire** vaut environ 20 rad/s².

Le couple, c'est-à-dire le moment qu'exerce le moteur, joue le rôle de la force. Le **moment d'inertie**, présenté plus bas, joue celui de la masse.
:::

::: niveau Terminale
Quand un solide tourne autour d'un axe fixe $\Delta$, chacun de ses points décrit un cercle centré sur l'axe. On décrit la rotation par trois grandeurs :

- l'angle $\theta$ dont le solide a tourné, en rad ;
- sa **vitesse angulaire** $\omega$, dérivée de $\theta$, en rad/s ;
- son **accélération angulaire**, dérivée de $\omega$, en rad/s², que le BUT note $\ddot{\theta}$ (« thêta point point »).

En Terminale générale, ces grandeurs ne sont pas au programme de physique-chimie. La vitesse angulaire est vue en terminale STI2D, l'accélération angulaire au BUT.

Un point à la distance $r$ de l'axe va à la vitesse $v = r \, \omega$ : pour un angle de $2\pi$ rad, il parcourt un cercle de longueur $2\pi r$. Par exemple, à 300 tr/min, $\omega = 2\pi \times 300 / 60 \approx 31{,}4$ rad/s. Le bord d'un volant, à 0,2 m de l'axe, va à environ 6,28 m/s.

Le **moment** d'une force par rapport à l'axe mesure son effet de rotation. Pour une force perpendiculaire au rayon, il vaut la force multipliée par sa distance à l'axe. Une force de 50 N tangente au bord du volant a un moment de $50 \times 0{,}2 = 10$ N·m. Il est défini en terminale STI2D.

Le **théorème du moment dynamique**, vu au BUT, remplace la deuxième loi de Newton pour la rotation. La somme des moments extérieurs par rapport à l'axe est égale au **moment d'inertie** $J_\Delta$ multiplié par l'accélération angulaire. Le couple joue le rôle de la force, le moment d'inertie celui de la masse.
:::

::: niveau BAC+1
Pour un solide en rotation autour d'un axe fixe $\Delta$, on projette sur l'axe les moments du PFD. On obtient le **théorème du moment dynamique**.

La somme des moments des actions extérieures par rapport à l'axe est égale au **moment d'inertie** $J_\Delta$ multiplié par l'**accélération angulaire** $\ddot{\theta}$. Le couple joue le rôle de la force, le moment d'inertie celui de la masse.
:::

![Translation et rotation : la somme des forces fait accélérer la masse, Σ F = m a ; la somme des moments fait accélérer le moment d'inertie, Σ M = J θ''](img/dyn-analogie.svg)

::: facile
Une pièce tourne autour d'un axe.
On additionne les moments des forces.
Cette somme fait changer la vitesse de rotation.
Elle vaut **moment d'inertie** × accélération angulaire.
:::

## Le moment d'inertie

<!-- zone-niveau moment-inertie : Première → BAC+1 -->

::: niveau Première
Le **moment d'inertie**, vu au BUT, mesure la difficulté à changer la vitesse de rotation d'une pièce, comme la masse mesure en Première l'inertie d'un système. Il dépend de la masse **et de la place de cette masse** autour de l'axe.

L'énergie cinétique de Première, $E_c = \frac{1}{2} \, m \, v^2$, aide à le comprendre. Quand un volant tourne, un morceau de métal loin de l'axe va plus vite qu'un morceau proche, et sa vitesse compte au carré.

Prenons un volant de 25 kg et de rayon 0,2 m, à 5 tours par seconde. À chaque tour, son bord parcourt $2\pi \times 0{,}2 \approx 1{,}26$ m : il va à environ 6,28 m/s. Si toute la masse était au bord, comme dans une couronne mince, l'énergie cinétique vaudrait $0{,}5 \times 25 \times 6{,}28^2 \approx 493$ J.

Dans un disque plein, une partie de la masse est près de l'axe et va moins vite. Le calcul du BUT donne environ 247 J, deux fois moins.

Une couronne mince résiste donc deux fois plus qu'un disque plein de même masse et de même rayon. Pour 10 kg et un rayon de 0,2 m, son moment d'inertie vaut 0,4 kg·m², contre 0,2 kg·m² pour le disque.
:::

::: niveau Terminale
Le **moment d'inertie** $J_\Delta$, vu au BUT, mesure la résistance d'un solide à la variation de sa vitesse angulaire, comme la masse en translation. Il dépend de la masse **et de sa répartition** autour de l'axe.

On découpe le solide en petits morceaux de masse $\Delta m$, chacun à la distance $r$ de l'axe, et l'on additionne les produits $r^2 \, \Delta m$. Au BUT, cette somme devient une intégrale, $J_\Delta = \int r^2 \, \mathrm{d}m$, qui prolonge le calcul intégral de Terminale.

Le carré vient de l'énergie cinétique. Un morceau à la distance $r$ va à la vitesse $v = r \, \omega$ : son énergie vaut $\frac{1}{2} \, \Delta m \, v^2 = \frac{1}{2} \, r^2 \, \Delta m \, \omega^2$. En additionnant, on obtient $E_c = \frac{1}{2} \, J_\Delta \, \omega^2$. Le volant de l'exemple travaillé stocke ainsi environ 247 J.

Une couronne mince de 10 kg et de rayon 0,2 m a toute sa masse à 0,2 m de l'axe : $J = 10 \times 0{,}2^2 = 0{,}4$ kg·m². Un disque plein de mêmes masse et rayon n'a que 0,2 kg·m², car une partie de sa masse est près de l'axe.
:::

::: niveau BAC+1
Le moment d'inertie mesure la résistance d'un solide à la variation de sa vitesse angulaire. Il dépend de la masse **et de sa répartition** autour de l'axe : chaque élément de masse compte avec le carré de sa distance à l'axe.

Une couronne mince résiste deux fois plus qu'un disque plein de même masse et de même rayon. Pour stocker de l'énergie avec peu de masse, on place donc la matière d'un volant loin de l'axe.
:::

```mermaid
flowchart TB
    I["Isoler le solide,<br/>bilan des actions"] --> R["Résultante :<br/>m a(G) = Σ F"]
    I --> M["Moment sur l'axe :<br/>J θ'' = Σ M"]
    R --> E["Efforts dans<br/>les liaisons"]
    M --> C["Couple moteur<br/>nécessaire"]
```

> **À retenir** :
>
> - **Translation.** La résultante des actions extérieures fait varier la vitesse du centre d'inertie.
> - **Rotation autour d'un axe fixe.** Leur moment fait varier la vitesse angulaire. Le moment d'inertie remplace la masse, et il compte la distance à l'axe au carré.

::: facile
Le **moment d'inertie** dit si une pièce est difficile à faire tourner.
Il dépend de la masse.
Il dépend aussi de la place de la masse.
Une masse loin de l'axe est plus difficile à faire tourner.
:::

# Les formules

## Principe fondamental de la dynamique

Dans un repère galiléen $R_0$, la résultante des actions extérieures donne l'accélération du centre d'inertie :

$$\sum \vec{F}_{\text{ext}} = m \, \vec{\Gamma}(G / R_0)$$

Si le solide tourne autour d'un axe $\Delta$ fixe dans ce repère, la somme des moments donne l'accélération angulaire :

$$\sum M_\Delta(\vec{F}_{\text{ext}}) = J_\Delta \, \ddot{\theta}$$

- $\vec{\Gamma}(G / R_0)$ est l'accélération du centre d'inertie $G$ par rapport au repère $R_0$, en m/s² ;
- $M_\Delta$ est le moment d'une action par rapport à l'axe, en N·m ;
- $J_\Delta$ est le moment d'inertie du solide par rapport à l'axe, en kg·m² ;
- $\ddot{\theta}$ est l'accélération angulaire, en rad/s².

Par exemple, un couple de 10 N·m sur un volant de 0,5 kg·m² donne $\ddot{\theta} = 10 / 0{,}5 = 20$ rad/s².

**Ce que cela représente.**

- **Données.** Les actions mécaniques extérieures, la masse $m$ et, pour une rotation autour d'un axe fixe, le moment d'inertie $J_\Delta$.
- **Méthode.** On projette $\sum \vec{F}_{\text{ext}} = m \, \vec{\Gamma}(G / R_0)$ sur les axes, comme en statique.
- **Résultat.** Sur l'axe de rotation, $J_\Delta \, \ddot{\theta} = \sum M_\Delta$, couple moteur et couples résistants compris, chacun avec son signe.
- **Interprétation.** Cette seconde relation n'est valable que pour une **rotation autour d'un axe fixe** d'un solide indéformable.

::: demonstration Des forces au moment dynamique

**Données.** Un solide indéformable tourne autour d'un axe $\Delta$ fixe dans un repère galiléen. Un petit élément de masse $\mathrm{d}m$ se trouve à la distance $r$ de l'axe. Le principe fondamental lui-même est admis : c'est le point de départ de la mécanique.

**On cherche.** Le lien entre la somme des moments extérieurs et l'accélération angulaire $\ddot{\theta}$.

**Raisonnement.** Démonstration directe : on applique la deuxième loi de Newton à chaque élément, on calcule son moment, puis on additionne.

:::: calcul Du petit élément au solide entier
- [3] L'élément décrit un cercle de rayon $r$. Son [accélération tangentielle](cinematique-point-solide.md#rotation-autour-d-un-axe-fixe) vaut $r \, \ddot{\theta}$, donc la force tangentielle qu'il reçoit vaut :

  $$\mathrm{d}F_t = r \, \ddot{\theta} \, \mathrm{d}m$$

- [4] Une composante dirigée vers l'axe, ou parallèle à lui, n'a pas de moment par rapport à lui. Celui de la composante tangentielle vaut la force multipliée par $r$ :

  $$\mathrm{d}M = r \, \mathrm{d}F_t = r^2 \, \ddot{\theta} \, \mathrm{d}m$$

- [4] On additionne sur tout le solide. Les actions entre éléments sont opposées deux à deux et portées par la même droite : leurs moments s'annulent. Il ne reste que les actions extérieures :

  $$\sum M_\Delta(\vec{F}_{\text{ext}}) = \int r^2 \, \ddot{\theta} \, \mathrm{d}m$$

- [3] L'accélération angulaire est la même pour tous les éléments, elle sort de l'intégrale :

  $$\sum M_\Delta(\vec{F}_{\text{ext}}) = \ddot{\theta} \int r^2 \, \mathrm{d}m$$

- [1] On note $J_\Delta$ l'intégrale, qui ne dépend que du solide et de l'axe :

  $$\sum M_\Delta(\vec{F}_{\text{ext}}) = J_\Delta \, \ddot{\theta}$$

::::

**Conclusion.** La somme des moments extérieurs, en newtons-mètres, est égale à $J_\Delta \, \ddot{\theta}$.

**Source.** [Catherine Potel et Philippe Gatignol, *Dynamique du solide*, chapitre 4, université du Maine (Le Mans), parties « Énoncé du principe » et « solide en rotation autour d'une droite »](https://perso.univ-lemans.fr/~cpotel/chap4_dynamique_solide_VAS2_potel_gatignol.pdf)

:::

## Les moments d'inertie usuels

Le moment d'inertie additionne les masses, chacune multipliée par le carré de sa distance $r$ à l'axe :

$$J_\Delta = \int r^2 \, \mathrm{d}m$$

Pour une pièce homogène de masse $m$ et de rayon extérieur $R$, autour de son axe de révolution :

$$J_{\text{cylindre plein}} = \frac{1}{2} \, m \, R^2 \qquad J_{\text{couronne mince}} = m \, R^2$$

Un disque plein est un cylindre plein court : la formule est la même. Par exemple, un disque de 10 kg et de rayon 0,2 m a un moment d'inertie de $0{,}5 \times 10 \times 0{,}2^2 = 0{,}2$ kg·m².

**Ce que cela représente.**

- **Données.** La masse du solide et sa répartition autour de l'axe.
- **Méthode.** On additionne chaque élément de masse, multiplié par le carré de sa distance à l'axe : $J_\Delta = \int r^2 \, \mathrm{d}m$.
- **Résultat.** À masse et rayon égaux, $J_{\text{couronne mince}} = 2 \, J_{\text{cylindre plein}}$.
- **Interprétation.** Les moments d'inertie de plusieurs pièces par rapport au **même** axe s'additionnent, comme les intégrales.

![Même masse de 10 kg et même rayon 0,2 m : disque plein J = ½ m R² = 0,2 kg·m², couronne mince J = m R² = 0,4 kg·m²](img/dyn-inertie.svg)

::: demonstration Moment d'inertie d'une couronne mince et d'un cylindre plein

**Données.** Une pièce homogène de masse volumique $\rho$, de rayon $R$ et de longueur $L$, tourne autour de son axe de révolution.

**On cherche.** Son moment d'inertie, pour une couronne mince, puis pour un cylindre plein.

**Raisonnement.** Démonstration directe : dans une couronne mince, toute la masse est à la distance $R$ ; on découpe ensuite le cylindre plein en couronnes minces.

:::: calcul De la couronne au cylindre
- [3] Dans une couronne mince, $r = R$ pour toute la matière, et $R^2$ sort de l'intégrale :

  $$J_{\text{couronne mince}} = R^2 \int \mathrm{d}m = m \, R^2$$

- [3] Dans le cylindre plein, une couronne de rayon $r$ et d'épaisseur $\mathrm{d}r$ a pour masse son volume multiplié par $\rho$ :

  $$\mathrm{d}m = \rho \times 2 \pi r \, L \, \mathrm{d}r$$

- [4] On additionne les couronnes, de $r = 0$ à $r = R$. Une primitive de $r^3$ est $r^4 / 4$ :

  $$J_{\text{cylindre plein}} = 2 \pi \rho \, L \int_0^R r^3 \, \mathrm{d}r = \frac{\pi \rho \, L \, R^4}{2}$$

- [1] La masse du cylindre vaut $m = \rho \, \pi R^2 \, L$. On la reconnaît dans le résultat :

  $$J_{\text{cylindre plein}} = \frac{1}{2} \, m \, R^2$$

::::

**Conclusion.** En kg·m², la couronne mince donne $m \, R^2$ et le cylindre plein la moitié, quelle que soit la longueur.

**Source.** [R. Gruetter, *Phys I SV 2013, leçon 11 : Rotation, axe fixe*, École polytechnique fédérale de Lausanne, complément « Dérivation du moment d'inertie d'un cylindre » et page 11-14](https://www.epfl.ch/labs/lifmet/wp-content/uploads/2018/08/g_gr_gruetter_www_course_LeC3A7on_11.pdf)

:::

## Le théorème de Huygens

Une pièce tourne souvent autour d'un axe qui n'est pas le sien. Si $J_G$ est son moment d'inertie par rapport à un axe qui passe par $G$, on obtient celui de tout axe $\Delta$ **parallèle**, à la distance $d$ :

$$J_\Delta = J_G + m \, d^2$$

- $J_G$ est le moment d'inertie par rapport à l'axe qui passe par $G$, en kg·m² ;
- $d$ est la distance entre les deux axes, en m.

Par exemple, une pièce de 5 kg avec $J_G = 0{,}004$ kg·m², placée à 0,2 m d'un axe, donne $0{,}004 + 5 \times 0{,}2^2 = 0{,}204$ kg·m².

**Ce que cela représente.**

- **Données.** Le moment d'inertie $J_G$, la masse $m$ et la distance $d$ entre les deux axes parallèles.
- **Méthode.** On ajoute à $J_G$ le moment d'inertie de toute la masse placée en $G$ : $J_\Delta = J_G + m \, d^2$.
- **Résultat.** Dès que $d > 0$, on trouve $J_\Delta > J_G$.
- **Interprétation.** Parmi tous les axes parallèles, celui qui passe par $G$ donne le plus petit moment d'inertie.

::: demonstration Le théorème de Huygens

**Données.** On se place dans le plan perpendiculaire aux deux axes, avec un repère d'origine $G$. L'axe $\Delta$ passe par le point $(d \,; 0)$. Un élément de masse $\mathrm{d}m$ a pour coordonnées $(x \,; y)$ dans ce plan.

**On cherche.** À exprimer $J_\Delta$ avec $J_G$, $m$ et $d$.

**Raisonnement.** Démonstration directe : on écrit la distance de chaque élément à $\Delta$, on développe, puis on additionne.

:::: calcul Changer d'axe
- [3] Le théorème de Pythagore donne le carré de la distance de l'élément à $\Delta$ :

  $$r^2 = (x - d)^2 + y^2 = (x^2 + y^2) - 2 \, d \, x + d^2$$

- [3] On multiplie par $\mathrm{d}m$ et l'on additionne sur tout le solide :

  $$J_\Delta = \int (x^2 + y^2) \, \mathrm{d}m - 2 \, d \int x \, \mathrm{d}m + d^2 \int \mathrm{d}m$$

- [4] La première intégrale est $J_G$ et la dernière est la masse $m$. La deuxième vaut $m \, x_G$, par définition du centre d'inertie ; elle est nulle, car $G$ est l'origine :

  $$\int x \, \mathrm{d}m = m \, x_G = 0$$

- [1] Il reste :

  $$J_\Delta = J_G + m \, d^2$$

::::

**Conclusion.** On ajoute $m \, d^2$, en kg·m², mais seulement en partant de l'axe qui passe par $G$.

**Source.** [R. Gruetter, *Phys I SV 2013, leçon 11 : Rotation, axe fixe*, École polytechnique fédérale de Lausanne, page 11-17, « Preuve : théorème des axes parallèles (théorème de Steiner) »](https://www.epfl.ch/labs/lifmet/wp-content/uploads/2018/08/g_gr_gruetter_www_course_LeC3A7on_11.pdf)

:::

## Énergie cinétique et puissance en rotation

Un solide qui tourne à la vitesse angulaire $\omega$ autour d'un axe fixe stocke l'énergie $E_c$. Un couple $C$ qui l'entraîne fournit la puissance $P$ :

$$E_c = \frac{1}{2} \, J_\Delta \, \omega^2 \qquad P = C \, \omega$$

- $\omega$ est la vitesse angulaire, en rad/s : $\omega = 2 \pi N / 60$ quand $N$ est en tours par minute ;
- $C$ est le couple, en N·m, $E_c$ une énergie, en J, et $P$ une puissance, en W.

Par exemple, un volant de 0,5 kg·m² à 100 rad/s stocke $0{,}5 \times 0{,}5 \times 100^2 = 2500$ J.

**Ce que cela représente.**

- **Données.** Le moment d'inertie $J_\Delta$, la vitesse angulaire $\omega$ et le couple $C$.
- **Résultat.** $E_c = \frac{1}{2} \, J_\Delta \, \omega^2$ et $P = C \, \omega$ ressemblent à $\frac{1}{2} \, m \, v^2$ et à $F \, v$, les formules de la translation.
- **Interprétation.** Un bilan d'énergie contrôle un calcul de dynamique. Sans frottement, le travail du couple moteur se retrouve en énergie cinétique.

::: demonstration Énergie cinétique et puissance d'un couple

**Données.** Un solide indéformable tourne à la vitesse angulaire $\omega$ autour d'un axe fixe. Une force tangentielle $F$, à la distance $a$ de l'axe, exerce le couple $C = F \, a$.

**On cherche.** L'énergie cinétique du solide, puis la puissance du couple.

**Raisonnement.** Démonstration directe : on additionne les énergies des petits éléments, puis on écrit la puissance de la force.

:::: calcul Énergie et puissance
- [3] Un élément $\mathrm{d}m$ à la distance $r$ de l'axe va à la vitesse $r \, \omega$. Son énergie cinétique vaut :

  $$\mathrm{d}E_c = \frac{1}{2} \, (r \, \omega)^2 \, \mathrm{d}m$$

- [4] Le facteur $\omega^2 / 2$ est le même pour tous les éléments, il sort de l'intégrale :

  $$E_c = \frac{1}{2} \, \omega^2 \int r^2 \, \mathrm{d}m = \frac{1}{2} \, J_\Delta \, \omega^2$$

- [3] Le point où s'exerce $F$ va à la vitesse $a \, \omega$, dans la direction de $F$. La puissance d'une force est alors $F \, v$ :

  $$P = F \times a \, \omega$$

- [1] On reconnaît le couple $F \, a$ :

  $$E_c = \frac{1}{2} \, J_\Delta \, \omega^2 \qquad P = C \, \omega$$

::::

**Conclusion.** L'énergie cinétique, en joules, vaut $\frac{1}{2} \, J_\Delta \, \omega^2$ ; la puissance du couple, en watts, vaut $C \, \omega$.

**Source.** [R. Gruetter, *Phys I SV 2013, leçon 12*, École polytechnique fédérale de Lausanne, page 12-3, « Quelle est l'énergie mécanique de rotation ? », pour l'énergie cinétique](https://www.epfl.ch/labs/lifmet/wp-content/uploads/2018/08/g_gr_gruetter_www_course_LeC3A7on_12.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\vec{\Gamma}(G / R_0)$ | accélération du centre d'inertie, en m/s² | table de machine qui freine : 10 m/s² |
| $J_\Delta$ | moment d'inertie par rapport à l'axe, en kg·m² | volant d'inertie : 0,5 kg·m² |
| $J_G$ | moment d'inertie par rapport à l'axe parallèle qui passe par $G$, en kg·m² | petite pièce : 0,004 kg·m² |
| $\ddot{\theta}$ | accélération angulaire, en rad/s² | broche qui démarre : ≈ 104,7 rad/s² |
| $\sum M_\Delta$ | somme des moments par rapport à l'axe, en N·m | couple moteur moins couples résistants |
| $E_c$ | énergie cinétique, en J | énergie stockée dans un volant |
| $P$ | puissance, en W | puissance d'un moteur de broche |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    C["Cinématique<br/>du solide (BUT)"] --> D["Dynamique<br/>du solide (BUT)"]
    S["Statique,<br/>torseurs (BUT)"] --> D
    N["Deuxième loi<br/>de Newton (Tle)"] --> D
    D --> M["Choix des<br/>motorisations"]
    D --> V["Équilibrage,<br/>vibrations"]
    click C href "cinematique-point-solide.md"
    click S href "../fil-1-forces-equilibre/statique-solide-liaisons.md"
    click N href "mouvement-parabolique-plan-incline.md"
    click M href "../fil-3-energie-puissance/energetique-bilans-puissance.md"
    click V href "../../mathematiques/fil-3-trigonometrie/transmissions-engrenages-vibrations.md"
```

Le fil du mouvement se referme ici. En 3ème, on calculait une [vitesse moyenne](mouvements-vitesse-moyenne.md) ; en Terminale, la [deuxième loi de Newton](mouvement-parabolique-plan-incline.md) reliait les forces à l'accélération d'un point.

Au BUT, la [cinématique](cinematique-point-solide.md) a décrit le mouvement de tout un solide. La dynamique en donne maintenant la cause, avec les mêmes torseurs que la [statique](../fil-1-forces-equilibre/statique-solide-liaisons.md).

Ces outils servent à choisir un moteur, à dimensionner un guidage soumis à de fortes accélérations et à équilibrer un rotor rapide.

# Exemple travaillé

**Le démarrage d'un volant d'inertie.** Un volant est un disque plein en acier de diamètre 400 mm et de masse 25 kg. Il doit passer du repos à 300 tr/min en 1,57 s, sous un couple moteur constant ; on néglige les frottements. Quel couple le moteur doit-il fournir ?

**Étape 1, calculer le moment d'inertie.** Disque plein de masse $m = 25$ kg et de rayon $R = 0{,}2$ m :

$$J = \frac{1}{2} \, m \, R^2 = \frac{1}{2} \times 25 \times 0{,}2^2 = 0{,}5 \text{ kg·m}^2$$

**Étape 2, calculer l'accélération angulaire.** Le couple est constant, donc l'accélération angulaire aussi. Partant du repos, le volant atteint $N = 300$ tr/min en $t = 1{,}57$ s :

$$\omega = \frac{2 \pi N}{60} = \frac{2 \pi \times 300}{60} \approx 31{,}4 \text{ rad/s} \qquad \ddot{\theta} = \frac{\omega}{t} \approx \frac{31{,}4}{1{,}57} \approx 20 \text{ rad/s}^2$$

**Étape 3, appliquer le théorème du moment dynamique.** Le poids et les actions des paliers n'ont pas de moment par rapport à l'axe. Le seul moment extérieur est le couple moteur :

$$C = J \, \ddot{\theta} \approx 0{,}5 \times 20 = 10 \text{ N·m}$$

**Étape 4, contrôler par l'énergie.** Pendant la montée, le volant tourne d'un angle égal à l'aire sous la courbe de la vitesse angulaire, un triangle. On garde une décimale de plus, $\omega \approx 31{,}42$ rad/s :

$$\theta = \frac{1}{2} \, \omega \, t \approx \frac{1}{2} \times 31{,}42 \times 1{,}57 \approx 24{,}7 \text{ rad}$$

Le travail du couple doit être égal à l'énergie cinétique finale :

$$C \, \theta \approx 10 \times 24{,}7 = 247 \text{ J} \qquad E_c = \frac{1}{2} \, J \, \omega^2 \approx \frac{1}{2} \times 0{,}5 \times 31{,}42^2 \approx 247 \text{ J}$$

Les deux calculs concordent.

![Démarrage du volant sous 10 N·m : la vitesse angulaire croît de ≈ 20 rad/s² jusqu'à ≈ 31,4 rad/s en 1,57 s ; l'aire sous la droite, ≈ 24,7 rad, est l'angle parcouru ; le travail du couple, ≈ 247 J, égale l'énergie stockée](img/dyn-graphe-ex.svg)

**Sur le graphe.**

- **Droite bleue.** La vitesse angulaire croît en ligne droite : un couple constant donne une accélération angulaire constante.
- **Aire orange.** Elle est égale à l'angle parcouru ; multipliée par le couple, elle redonne l'énergie stockée dans le volant.
- **Interprétation.** C'est l'analogue en rotation du mouvement uniformément accéléré produit par une force constante.

# Pièges classiques

> **Piège classique** : confondre masse et moment d'inertie.
>
> - **Copie fautive.** « Je double le diamètre d'un cylindre plein de même longueur : sa masse est multipliée par 4, donc son moment d'inertie aussi. »
> - **Diagnostic.** Dans $\frac{1}{2} \, m \, R^2$, le carré du rayon est lui aussi multiplié par 4.
> - **Correction.** Le moment d'inertie est multiplié par $4 \times 4 = 16$.

> **Piège n°2** : oublier les conversions.
>
> - **Copie fautive.** « 300 tr/min en 1,57 s : $\ddot{\theta} = 300 / 1{,}57 \approx 191$, donc $C = 0{,}5 \times 191 \approx 96$ N·m. »
> - **Diagnostic.** Le théorème demande des rad/s². De même, un rayon laissé en millimètres multiplierait $J$ par un million.
> - **Correction.** On convertit d'abord : 300 tr/min valent 31,4 rad/s, et $C \approx 10$ N·m.

> **Piège n°3** : traiter en statique un mécanisme rapide.
>
> - **Copie fautive.** « La table roule à l'horizontale, sans frottement : la vis ne force jamais. »
> - **Diagnostic.** C'est vrai à vitesse constante, faux dès que la table freine.
> - **Correction.** L'effort vaut $m \, \Gamma$. Dès que l'accélération $\Gamma$ dépasse $g$, il dépasse le poids de la table (exercice 2).

> **Piège n°4** : appliquer Huygens entre deux axes quelconques.
>
> - **Copie fautive.** « À 0,1 m de $G$, la pièce de 5 kg a $J = 0{,}054$ kg·m². À 0,2 m, j'ajoute $5 \times 0{,}1^2$ et je trouve 0,104 kg·m². »
> - **Diagnostic.** La formule part toujours de l'axe qui passe par $G$.
> - **Correction.** Avec $J_G = 0{,}004$ kg·m², on trouve $0{,}004 + 5 \times 0{,}2^2 = 0{,}204$ kg·m².

> **Piège n°5** : oublier les couples résistants.
>
> - **Copie fautive.** « Le moteur donne 10 N·m et le frottement 2 N·m. Avec $J = 0{,}5$ kg·m², $\ddot{\theta} = 10 / 0{,}5 = 20$ rad/s². »
> - **Diagnostic.** Le théorème demande la **somme** des moments, avec leurs signes.
> - **Correction.** $\ddot{\theta} = (10 - 2) / 0{,}5 = 16$ rad/s².

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le démarrage d'une meule

**Difficulté : 1/5**

**Énoncé.** Une meule est assimilée à un disque plein, de masse 12 kg et de diamètre 300 mm. Au démarrage, le moteur lui applique un couple constant de 2,7 N·m ; on néglige les frottements.

1. Calculer le moment d'inertie de la meule par rapport à son axe.
2. Calculer son accélération angulaire.
3. Combien de temps lui faut-il pour atteindre 1500 tr/min ?

**Solution**

1. **Moment d'inertie.** Disque plein : $J = 0{,}5 \times 12 \times 0{,}15^2 = 0{,}135$ kg·m².
2. **Accélération angulaire.** Le couple moteur est le seul moment par rapport à l'axe : $\ddot{\theta} = C / J = 2{,}7 / 0{,}135 = 20$ rad/s².
3. **Durée.** $\omega = 2 \pi \times 1500 / 60 \approx 157{,}08$ rad/s, atteinte en $157{,}08 / 20 \approx 7{,}85$ s.

::: demonstration

**Données.** $m = 12$ kg ; $R = 0{,}15$ m ; $C = 2{,}7$ N·m ; $N = 1500$ tr/min ; départ du repos.

**On cherche.** Le moment d'inertie, l'accélération angulaire, puis la durée de la montée en vitesse.

**Raisonnement.** Démonstration directe : on calcule $J$ avec la formule du cylindre plein, puis on applique le théorème du moment dynamique autour de l'axe fixe.

**Étape 1, théorème du moment dynamique.** Le seul moment extérieur est le couple moteur : $C = J \, \ddot{\theta}$. On divise les deux membres par $J$ :

$$\ddot{\theta} = \frac{C}{J} \qquad \text{avec} \qquad J = \frac{1}{2} \, m \, R^2$$

**Étape 2, durée.** L'accélération angulaire est constante et la meule part du repos, donc $\omega = \ddot{\theta} \, t$. On divise par $\ddot{\theta}$ :

$$t = \frac{\omega}{\ddot{\theta}} \qquad \text{avec} \qquad \omega = \frac{2 \pi N}{60}$$

**Étape 3, application numérique.** On calcule d'abord $J$ et $\ddot{\theta}$ :

$$J = 0{,}5 \times 12 \times 0{,}15^2 = 0{,}135 \text{ kg·m}^2 \qquad \ddot{\theta} = \frac{2{,}7}{0{,}135} = 20 \text{ rad/s}^2$$

On en déduit la vitesse à atteindre et la durée :

$$\omega = \frac{2 \pi \times 1500}{60} \approx 157{,}08 \text{ rad/s} \qquad t \approx \frac{157{,}08}{20} \approx 7{,}85 \text{ s}$$

**Conclusion.** $J = 0{,}135$ kg·m² ; $\ddot{\theta} = 20$ rad/s² ; la meule atteint 1500 tr/min en 7,85 s environ.

:::

```python run
from math import pi

MASS = 12                 # masse de la meule, en kg
RADIUS = 0.15             # rayon, en m
TORQUE = 2.7              # couple moteur, en N·m
TARGET_RPM = 1500         # fréquence visée, en tr/min
SECONDS_PER_MINUTE = 60


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


inertia = 0.5 * MASS * RADIUS ** 2
angular_acceleration = TORQUE / inertia
omega = 2 * pi * TARGET_RPM / SECONDS_PER_MINUTE
duration = omega / angular_acceleration
print(f"J = {fr(inertia, 3)} kg·m²")
print(f"accélération angulaire = {fr(angular_acceleration, 1)} rad/s²")
print(f"ω = {fr(omega)} rad/s atteinte en {fr(duration)} s")
```

![Exercice 1 : meule, disque plein, de 12 kg et de 300 mm de diamètre, J = 0,135 kg·m² ; sous 2,7 N·m, sa vitesse angulaire croît de 20 rad/s² et atteint ≈ 157,1 rad/s (1500 tr/min) en ≈ 7,85 s](img/dyn-meule.svg)

**Sur le graphe.**

- **Droite bleue.** La vitesse angulaire croît de 20 rad/s chaque seconde, sous un couple constant.
- **Point rouge.** Elle atteint 157,1 rad/s, soit 1500 tr/min, au bout de 7,85 s.
- **Interprétation.** Un couple deux fois plus grand diviserait la durée par deux ; un moment d'inertie deux fois plus grand la doublerait.

## Exercice 2 — Le freinage d'une table de machine

**Difficulté : 2/5**

La table d'une fraiseuse, de masse 200 kg, se déplace horizontalement à 1 m/s. En cas d'arrêt d'urgence, elle doit s'arrêter en 0,1 s, avec une décélération constante. On néglige les frottements dans les glissières, et l'on prend $g = 9{,}81$ m/s².

1. Calculer l'accélération de la table.
2. Appliquer le théorème de la résultante dynamique pour calculer l'effort de freinage exercé par la vis à billes. Le comparer au poids de la table.
3. Calculer la distance de freinage.

**Solution**

1. $\Gamma = \Delta v / \Delta t = -1 / 0{,}1 = -10$ m/s², dans le sens opposé au mouvement.

2. Selon l'axe du mouvement, seule la vis exerce un effort : $F = m \, \Gamma = 200 \times (-10) = -2000$ N, soit 2000 N vers l'arrière. Le poids de la table vaut $200 \times 9{,}81 = 1962$ N : l'effort de freinage le dépasse.

3. La distance de freinage est l'aire du triangle sous la courbe de vitesse :

   $$d = \frac{1}{2} \times 1 \times 0{,}1 = 0{,}05 \text{ m}$$

   soit 5 cm.

::: demonstration

**Données.** $m = 200$ kg ; $v_0 = 1$ m/s ; vitesse finale nulle ; $\Delta t = 0{,}1$ s ; $g = 9{,}81$ m/s².

**On cherche.** L'accélération, l'effort de la vis et la distance de freinage $d$.

**Raisonnement.** Démonstration directe : l'accélération constante donne l'effort par le théorème de la résultante dynamique, puis la distance par la vitesse moyenne.

**Étape 1, accélération**, constante, sur l'axe du mouvement :

$$\Gamma = \frac{0 - v_0}{\Delta t}$$

**Étape 2, théorème de la résultante dynamique**, projeté sur le même axe. Le poids et la réaction des glissières sont verticaux, seule la vis agit :

$$F_{\text{vis}} = m \, \Gamma$$

**Étape 3, distance de freinage.** La vitesse décroît régulièrement de $v_0$ à 0 : la vitesse moyenne vaut $v_0 / 2$.

$$d = \frac{v_0 \, \Delta t}{2}$$

**Étape 4, application numérique.** On remplace dans les trois formules :

$$\Gamma = \frac{-1}{0{,}1} = -10 \text{ m/s}^2 \qquad F_{\text{vis}} = 200 \times (-10) = -2000 \text{ N} \qquad d = \frac{1 \times 0{,}1}{2} = 0{,}05 \text{ m}$$

Le poids vaut $m \, g = 200 \times 9{,}81 = 1962$ N.

**Conclusion.** La vis exerce 2000 N vers l'arrière, plus que le poids de 1962 N, et la table s'arrête en 5 cm.

:::

```python run
GRAVITY = 9.81            # en m/s²
CM_PER_M = 100
MASS = 200                # masse de la table, en kg
START_SPEED = 1.0         # en m/s
STOP_TIME = 0.1           # en s


def fr(value, digits=0):
    return f"{value:.{digits}f}".replace(".", ",")


acceleration = (0 - START_SPEED) / STOP_TIME
screw_force = MASS * acceleration
weight = MASS * GRAVITY
distance = START_SPEED * STOP_TIME / 2
print(f"accélération : {fr(acceleration)} m/s²")
print(f"effort de la vis : {fr(screw_force)} N ; poids : {fr(weight)} N")
print(f"rapport effort / poids : {fr(abs(screw_force) / weight, 2)}")
print(f"distance de freinage : {fr(distance * CM_PER_M)} cm")
```

![Freinage de la table de 200 kg : la vitesse passe de 1 m/s à 0 en 0,1 s, distance 5 cm ; l'effort de freinage, 2000 N, dépasse le poids, 1962 N](img/dyn-graphe-ex1.svg)

**Sur le graphe.**

- **À gauche.** La vitesse décroît en ligne droite ; l'aire du triangle donne la distance de freinage, 5 cm.
- **À droite.** L'effort de freinage dépasse le poids de la table.
- **Interprétation.** À vitesse constante, la vis ne force pas dans ce modèle sans frottement. C'est l'arrêt d'urgence qui lui demande 2000 N : on la choisit aussi pour ce cas.

## Exercice 3 — Le balourd d'une broche

**Difficulté : 3/5**

Une broche tourne à 6000 tr/min. Sa masse est mal répartie autour de l'axe : ce défaut, le **balourd**, équivaut à une masse ponctuelle $m$ de 20 g située à $r = 100$ mm de l'axe. On néglige son poids.

1. Calculer la vitesse angulaire de la broche.
2. Le balourd décrit un cercle à vitesse angulaire constante. Par le théorème de la résultante dynamique, calculer l'effort que la broche doit exercer sur lui. Quel effort le balourd exerce-t-il en retour sur la broche ?
3. Que devient cet effort à 3000 tr/min ?
4. Pour limiter cet effort à 10 N à 6000 tr/min, quelle valeur du produit $m \, r$ ne faut-il pas dépasser ?

**Solution**

1. $\omega = 2 \pi \times 6000 / 60 \approx 628{,}3$ rad/s.

2. Le balourd a une [accélération normale](cinematique-point-solide.md#rotation-autour-d-un-axe-fixe) $r \, \omega^2$, dirigée vers l'axe. La broche exerce donc sur lui $F = m \, r \, \omega^2 \approx 790$ N vers l'axe.

   D'après le principe des actions réciproques, le balourd exerce sur la broche ≈ 790 N vers l'extérieur. C'est le poids d'une masse d'environ 80 kg. Cet effort tourne avec la broche et fait vibrer les paliers.

3. L'effort est proportionnel au carré de la vitesse angulaire : à vitesse moitié, il est divisé par 4. On trouve $0{,}020 \times 0{,}100 \times 314{,}2^2 \approx 197$ N.

4. Il faut $m \, r \leq 10 / 628{,}3^2 \approx 2{,}53 \times 10^{-5}$ kg·m, soit 25,3 g·mm : par exemple 0,25 g à 100 mm de l'axe, ce qui donne 25 g·mm.

::: demonstration

**Données.** $N = 6000$ tr/min ; balourd $m = 0{,}020$ kg à $r = 0{,}100$ m ; effort admissible $F_{\text{adm}} = 10$ N.

**On cherche.** L'effort $F$ à 6000 tr/min, l'effort $F'$ à 3000 tr/min, puis la valeur maximale de $m \, r$.

**Raisonnement.** Démonstration directe : on applique le théorème de la résultante dynamique au balourd, en rotation uniforme.

**Étape 1, effort.** L'accélération est normale, $\Gamma_n = r \, \omega^2$ :

$$F = m \, \Gamma_n = m \, r \, \omega^2 \qquad \text{avec} \qquad \omega = \frac{2 \pi N}{60}$$

**Étape 2, vitesse moitié.** On divise les deux efforts ; $m \, r$ se simplifie :

$$\frac{F'}{F} = \frac{m \, r \, \omega'^2}{m \, r \, \omega^2} = \left(\frac{\omega'}{\omega}\right)^2 = \left(\frac{1}{2}\right)^2 = \frac{1}{4}$$

**Étape 3, balourd admissible.** On veut $m \, r \, \omega^2 \leq F_{\text{adm}}$. On divise par $\omega^2$, strictement positif, ce qui conserve le sens de l'inégalité :

$$m \, r \leq \frac{F_{\text{adm}}}{\omega^2}$$

**Étape 4, application numérique.** La vitesse angulaire, puis les deux efforts :

$$\omega = \frac{2 \pi \times 6000}{60} \approx 628{,}3 \text{ rad/s} \qquad F \approx 0{,}020 \times 0{,}100 \times 628{,}3^2 \approx 790 \text{ N} $$

À 3000 tr/min, $\omega' \approx 314{,}2$ rad/s :

$$F' \approx 0{,}020 \times 0{,}100 \times 314{,}2^2 \approx 197 \text{ N}$$

Pour la limite, 1 kg·m vaut $10^6$ g·mm :

$$\frac{F_{\text{adm}}}{\omega^2} \approx \frac{10}{628{,}3^2} \approx 2{,}53 \times 10^{-5} \text{ kg·m} = 25{,}3 \text{ g·mm}$$

**Conclusion.** L'effort vaut ≈ 790 N à 6000 tr/min et ≈ 197 N à 3000 tr/min. Pour rester sous 10 N, le balourd ne doit pas dépasser 25,3 g·mm.

:::

```python run
from math import pi

GRAVITY = 9.81            # en m/s²
G_MM_PER_KG_M = 1e6
FORCE_LIMIT = 10          # effort admissible, en N
MASS = 0.020              # masse du balourd, en kg
RADIUS = 0.100            # distance à l'axe, en m
SECONDS_PER_MINUTE = 60


def fr(value, digits=0):
    return f"{value:.{digits}f}".replace(".", ",")


def angular_speed(rpm):
    return 2 * pi * rpm / SECONDS_PER_MINUTE


for rpm in (3000, 6000):
    omega = angular_speed(rpm)
    force = MASS * RADIUS * omega ** 2
    print(f"{rpm} tr/min : ω = {fr(omega, 1)} rad/s ; F = {fr(force)} N,",
          f"le poids d'environ {fr(force / GRAVITY)} kg")
limit = FORCE_LIMIT / angular_speed(6000) ** 2 * G_MM_PER_KG_M
print(f"limite pour {FORCE_LIMIT} N à 6000 tr/min : m r = {fr(limit, 1)} g·mm")
```

![Effort dû à un balourd de 20 g à 100 mm en fonction de la fréquence de rotation : parabole, ≈ 197 N à 3000 tr/min, ≈ 790 N à 6000 tr/min ; pour rester sous 10 N à 6000 tr/min, m r doit rester sous 25 g·mm](img/dyn-graphe-ex2.svg)

**Sur le graphe.**

- **Courbe.** L'effort croît comme le carré de la fréquence de rotation : entre 3000 et 6000 tr/min, il est multiplié par 4.
- **Interprétation.** À 6000 tr/min, 25 g·mm donnent déjà près de 10 N ; à 12 000 tr/min, ce serait quatre fois plus. Plus une broche tourne vite, plus il faut l'équilibrer finement.

## Exercice 4 — Un plateau tournant chargé de pièces

**Difficulté : 3/5**

**Énoncé.** Un plateau tournant d'assemblage est un disque plein, de masse 40 kg et de rayon 0,25 m. Il porte quatre pièces identiques, des cylindres pleins de masse 5 kg et de rayon 0,04 m. Leurs axes sont parallèles à celui du plateau, à 0,2 m de lui.

Le plateau doit passer du repos à 30 tr/min en 0,5 s, à accélération angulaire constante ; on néglige les frottements.

1. Calculer le moment d'inertie du plateau seul.
2. Avec le théorème de Huygens, calculer le moment d'inertie d'une pièce par rapport à l'axe du plateau.
3. En déduire le moment d'inertie de l'ensemble, puis le couple nécessaire.
4. Quel couple trouverait-on en oubliant le terme $m \, d^2$ ?

**Solution**

1. **Plateau.** $J_{\text{plateau}} = 0{,}5 \times 40 \times 0{,}25^2 = 1{,}25$ kg·m².
2. **Une pièce.** $J_G = 0{,}5 \times 5 \times 0{,}04^2 = 0{,}004$ kg·m², puis $J_{\text{pièce}} = 0{,}004 + 5 \times 0{,}2^2 = 0{,}204$ kg·m².
3. **Ensemble.** $J = 1{,}25 + 4 \times 0{,}204 = 2{,}066$ kg·m² ; $\ddot{\theta} \approx 3{,}1416 / 0{,}5 \approx 6{,}283$ rad/s², d'où $C \approx 2{,}066 \times 6{,}283 \approx 13{,}0$ N·m.
4. **Erreur.** Sans le terme de Huygens, $J = 1{,}25 + 4 \times 0{,}004 = 1{,}266$ kg·m² et $C \approx 7{,}95$ N·m : le couple serait sous-estimé de près de 40 %.

::: demonstration

**Données.** Plateau : $m_p = 40$ kg, $R_p = 0{,}25$ m. Pièces : 4 cylindres de $m = 5$ kg, $r = 0{,}04$ m, à $d = 0{,}2$ m de l'axe. $N = 30$ tr/min en $t = 0{,}5$ s.

**On cherche.** Le moment d'inertie de l'ensemble par rapport à l'axe du plateau, puis le couple moteur.

**Raisonnement.** Démonstration directe : on ramène chaque moment d'inertie à l'axe du plateau avec le théorème de Huygens. On les additionne, puis on applique le théorème du moment dynamique.

**Étape 1, le plateau et une pièce.** Le plateau tourne autour de son axe ; chaque pièce est à la distance $d$ :

$$J_{\text{plateau}} = \frac{1}{2} \, m_p \, R_p^2 \qquad J_{\text{pièce}} = J_G + m \, d^2 = \frac{1}{2} \, m \, r^2 + m \, d^2$$

**Étape 2, ensemble.** Les moments d'inertie par rapport au même axe s'additionnent :

$$J = J_{\text{plateau}} + 4 \, J_{\text{pièce}}$$

**Étape 3, couple.** Partant du repos à accélération angulaire constante, $\ddot{\theta} = \omega / t$ :

$$C = J \, \ddot{\theta} = \frac{J \, \omega}{t} \qquad \text{avec} \qquad \omega = \frac{2 \pi N}{60}$$

**Étape 4, application numérique.** On calcule les moments d'inertie :

$$J = 1{,}25 + 4 \times (0{,}004 + 0{,}2) = 1{,}25 + 4 \times 0{,}204 = 2{,}066 \text{ kg·m}^2$$

Puis la vitesse angulaire et le couple :

$$\omega = \frac{2 \pi \times 30}{60} \approx 3{,}1416 \text{ rad/s} \qquad C \approx \frac{2{,}066 \times 3{,}1416}{0{,}5} \approx 13{,}0 \text{ N·m}$$

**Étape 5, sans le terme $m \, d^2$.** Avec 1,266 kg·m² à la place de 2,066 kg·m², on aurait :

$$C' \approx \frac{1{,}266 \times 3{,}1416}{0{,}5} \approx 7{,}95 \text{ N·m}$$

**Conclusion.** $J = 2{,}066$ kg·m² et $C \approx 13{,}0$ N·m ; oublier $m \, d^2$ donnerait 7,95 N·m, beaucoup trop peu.

:::

```python run
from math import pi

PLATE_MASS = 40           # en kg
PLATE_RADIUS = 0.25       # en m
PART_MASS = 5             # masse d'une pièce, en kg
PART_RADIUS = 0.04        # rayon d'une pièce, en m
PART_DISTANCE = 0.2       # entre l'axe d'une pièce et celui du plateau, en m
PART_COUNT = 4
TARGET_RPM = 30
RAMP_TIME = 0.5           # durée de la montée, en s
SECONDS_PER_MINUTE = 60


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


plate_inertia = 0.5 * PLATE_MASS * PLATE_RADIUS ** 2
part_own_inertia = 0.5 * PART_MASS * PART_RADIUS ** 2
part_inertia = part_own_inertia + PART_MASS * PART_DISTANCE ** 2   # Huygens
total = plate_inertia + PART_COUNT * part_inertia
angular_speed = 2 * pi * TARGET_RPM / SECONDS_PER_MINUTE
acceleration = angular_speed / RAMP_TIME
torque = total * acceleration
wrong_torque = (plate_inertia + PART_COUNT * part_own_inertia) * acceleration
gap = 100 * (1 - wrong_torque / torque)
print(f"J plateau = {fr(plate_inertia)} ; J pièce = {fr(part_inertia)} kg·m²")
print(f"J total = {fr(total)} kg·m²")
print(f"accélération angulaire = {fr(acceleration)} rad/s²")
print(f"C = {fr(torque, 2)} N·m")
print(f"sans Huygens : {fr(wrong_torque, 2)} N·m, {fr(gap, 0)} % en dessous")
```

![Exercice 4 : plateau tournant, disque plein, de 40 kg et de rayon 0,25 m, portant quatre pièces de 5 kg et de rayon 0,04 m à 0,2 m de l'axe ; J plateau = 1,25 kg·m², J pièce = 0,004 + 5 × 0,2² = 0,204 kg·m², J total = 2,066 kg·m², C ≈ 13,0 N·m](img/dyn-plateau.svg)

**Sur le schéma.**

- **Disque gris.** Le plateau apporte 1,25 kg·m², soit environ 60 % du total.
- **Pièces orange.** Chacune compte pour 0,004 kg·m² autour de son propre axe, mais pour 0,204 kg·m² autour de l'axe du plateau.
- **Interprétation.** Pour de petites pièces éloignées de l'axe, c'est la distance, au carré, qui compte, bien plus que leur rayon.

## Exercice 5 — L'arrêt d'un volant par un frein

**Difficulté : 4/5**

**Énoncé.** Un volant d'inertie de moment d'inertie 0,5 kg·m² tourne à 1500 tr/min. On coupe le moteur et un frein lui applique un couple constant de 8 N·m ; on néglige les autres frottements.

1. Calculer la décélération angulaire et la durée du freinage.
2. Combien de tours le volant fait-il avant de s'arrêter ?
3. Calculer l'énergie que le frein doit dissiper, de deux façons : par l'énergie cinétique, puis par le travail du couple de freinage.
4. Quelle puissance moyenne le frein doit-il évacuer ?

**Solution**

1. **Décélération.** $\ddot{\theta} = -8 / 0{,}5 = -16$ rad/s² ; avec $\omega_0 \approx 157{,}08$ rad/s, l'arrêt survient après $157{,}08 / 16 \approx 9{,}82$ s.
2. **Tours.** L'angle est l'aire du triangle sous la droite de vitesse, $\theta = \omega_0 \, t_f / 2$ avec $t_f = \omega_0 / 16$ : $\theta = 157{,}08^2 / 32 \approx 771{,}1$ rad, soit environ 122,7 tours.
3. **Énergie.** $E_c = 0{,}5 \times 0{,}5 \times 157{,}08^2 \approx 6169$ J. Le travail du frein vaut, en valeur absolue, $8 \times 771{,}1 \approx 6169$ J. Les deux calculs concordent.
4. **Puissance.** $6169 / 9{,}82 \approx 628$ W en moyenne, transformés en chaleur dans le frein.

::: demonstration

**Données.** $J = 0{,}5$ kg·m² ; $N_0 = 1500$ tr/min ; couple de freinage $C_f = 8$ N·m, constant ; arrêt complet.

**On cherche.** La durée $t_f$ et l'angle $\theta$ du freinage, l'énergie dissipée et la puissance moyenne.

**Raisonnement.** Démonstration directe : le théorème du moment dynamique donne une décélération constante ; on calcule la durée et l'angle, puis on contrôle par un bilan d'énergie.

:::: calcul Durée, angle et énergie
- [2] Le couple de freinage s'oppose à la rotation, $-C_f = J \, \ddot{\theta}$, donc :

  $$\ddot{\theta} = -\frac{C_f}{J}$$

- [3] L'accélération angulaire est constante : $\omega(t) = \omega_0 - (C_f / J) \, t$. Cette vitesse s'annule à l'instant :

  $$t_f = \frac{J \, \omega_0}{C_f}$$

- [3] L'angle est l'aire du triangle sous la droite de vitesse :

  $$\theta = \frac{\omega_0 \, t_f}{2} = \frac{J \, \omega_0^2}{2 \, C_f}$$

- [4] On multiplie les deux membres par $C_f$ : le travail du frein, en valeur absolue, est l'énergie cinétique du départ.

  $$C_f \, \theta = \frac{1}{2} \, J \, \omega_0^2 = E_c$$

- [2] Application numérique, avec $\omega_0 = 2 \pi \times 1500 / 60 \approx 157{,}08$ rad/s :

  $$t_f \approx \frac{0{,}5 \times 157{,}08}{8} \approx 9{,}82 \text{ s} \qquad \theta \approx \frac{0{,}5 \times 157{,}08^2}{2 \times 8} \approx 771{,}1 \text{ rad}$$

- [1] On en déduit le nombre de tours, l'énergie et la puissance moyenne :

  $$\frac{771{,}1}{2 \pi} \approx 122{,}7 \text{ tours} \qquad E_c \approx 8 \times 771{,}1 \approx 6169 \text{ J} \qquad \frac{E_c}{t_f} \approx \frac{6169}{9{,}82} \approx 628 \text{ W}$$

::::

**Conclusion.** Le volant s'arrête en 9,82 s après 122,7 tours ; le frein dissipe 6169 J, soit 628 W en moyenne.

:::

```python run
from math import pi

INERTIA = 0.5             # moment d'inertie du volant, en kg·m²
START_RPM = 1500          # fréquence de départ, en tr/min
BRAKE_TORQUE = 8          # couple de freinage, en N·m
SECONDS_PER_MINUTE = 60


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


omega_0 = 2 * pi * START_RPM / SECONDS_PER_MINUTE
deceleration = -BRAKE_TORQUE / INERTIA
stop_time = -omega_0 / deceleration
angle = 0.5 * omega_0 * stop_time
kinetic_energy = 0.5 * INERTIA * omega_0 ** 2
brake_work = BRAKE_TORQUE * angle
print(f"accélération angulaire = {fr(deceleration, 0)} rad/s²")
print(f"arrêt en {fr(stop_time)} s")
print(f"angle = {fr(angle, 1)} rad, soit {fr(angle / (2 * pi), 1)} tours")
print(f"Ec = {fr(kinetic_energy, 0)} J")
print(f"travail du frein = {fr(brake_work, 0)} J")
print(f"puissance moyenne = {fr(kinetic_energy / stop_time, 0)} W")
```

![Exercice 5 : freinage du volant, vitesse angulaire qui décroît en ligne droite de ≈ 157,1 rad/s à 0 en ≈ 9,82 s, sous 8 N·m ; l'aire du triangle vaut ≈ 771,1 rad, soit 122,7 tours ; énergie dissipée ≈ 6169 J](img/dyn-frein.svg)

**Sur le graphe.**

- **Droite bleue.** La vitesse angulaire baisse de 16 rad/s chaque seconde, jusqu'à l'arrêt à 9,82 s.
- **Aire orange.** Le triangle vaut l'angle parcouru, 771,1 rad ; multiplié par 8 N·m, il redonne les 6169 J dissipés.
- **Interprétation.** Pour arrêter deux fois plus vite, il faudrait un couple double, et le frein évacuerait deux fois plus de puissance.

## Exercice 6 — Le démarrage d'une broche de tour

**Difficulté : 4/5**

Une broche de tour porte un mandrin, la pince qui serre la pièce, de moment d'inertie $J_m = 0{,}08$ kg·m². La pièce est un cylindre plein en acier ($\rho = 7850$ kg/m³) de longueur 200 mm, centré sur l'axe de la broche.

Le moteur entraîne directement la broche. Il fournit un couple d'au plus 15 N·m, à toutes les vitesses jusqu'à 2000 tr/min. On souhaite atteindre 2000 tr/min en 2 s, à accélération angulaire constante ; on néglige l'inertie du rotor du moteur et les frottements.

![Broche de tour : moteur de couple maximal 15 N·m, broche, mandrin de 0,08 kg·m² et pièce en acier de 200 mm de long, de diamètre 120 mm ou 240 mm en variante ; objectif 2000 tr/min en 2 s](img/dyn-montage.svg)

1. Pour une pièce de diamètre 120 mm, calculer sa masse et son moment d'inertie, puis le moment d'inertie de l'ensemble tournant.
2. Calculer l'accélération angulaire, puis le couple nécessaire. Le moteur convient-il ?
3. Calculer la puissance mécanique fournie par le moteur à la fin de la montée.
4. Reprendre le calcul pour une pièce de diamètre 240 mm. Quelle est la durée minimale de la montée avec le couple disponible ?

**Solution**

1. La masse vaut $m = \rho \, \pi \, R^2 \, L \approx 17{,}8$ kg, et le moment d'inertie du cylindre plein vaut $J_p \approx 0{,}0320$ kg·m². Les moments d'inertie par rapport au même axe s'additionnent : $J = J_m + J_p \approx 0{,}08 + 0{,}0320 = 0{,}112$ kg·m².

2. $\omega = 2 \pi \times 2000 / 60 \approx 209{,}4$ rad/s, d'où $\ddot{\theta} = 209{,}4 / 2 \approx 104{,}7$ rad/s². Le couple nécessaire vaut $C = J \, \ddot{\theta} \approx 0{,}112 \times 104{,}7 \approx 11{,}7$ N·m, inférieur aux 15 N·m disponibles : le moteur convient pour ce démarrage. La marge de 3,3 N·m reste pour les frottements négligés.

3. Avec $C = J \, \omega / t$, on obtient $P = C \, \omega = J \, \omega^2 / t \approx 0{,}112 \times 209{,}4^2 / 2 \approx 2456$ W, soit 2,46 kW.

4. La masse est multipliée par 4 et le carré du rayon aussi : $J_p \approx 0{,}511$ kg·m², et $J \approx 0{,}591$ kg·m². Il faudrait $C \approx 61{,}9$ N·m, environ quatre fois le couple disponible. Avec 15 N·m, la montée dure au minimum $0{,}591 \times 209{,}4 / 15 \approx 8{,}3$ s.

::: demonstration

**Données.** $J_m = 0{,}08$ kg·m² ; $\rho = 7850$ kg/m³ ; $L = 0{,}2$ m ; $R = 0{,}06$ m puis $R' = 0{,}12$ m ; $N = 2000$ tr/min en $t = 2$ s ; $C_{\max} = 15$ N·m.

**On cherche.** Le couple et la puissance avec la première pièce, puis la durée minimale de montée avec la seconde.

**Raisonnement.** Démonstration directe : on additionne les moments d'inertie autour de l'axe de la broche, puis on applique le théorème du moment dynamique.

**Étape 1, moment d'inertie.** La masse de la pièce est son volume multiplié par $\rho$, et la pièce est un cylindre plein :

$$m = \rho \, \pi \, R^2 \, L \qquad J_p = \frac{1}{2} \, m \, R^2 \qquad J = J_m + J_p$$

**Étape 2, couple et puissance.** Partant du repos à accélération angulaire constante, $\ddot{\theta} = \omega / t$ :

$$C = J \, \ddot{\theta} = \frac{J \, \omega}{t} \qquad P = C \, \omega = \frac{J \, \omega^2}{t}$$

**Étape 3, diamètre doublé.** On remplace $R$ par $R' = 2 \, R$. La masse est multipliée par 4 :

$$m' = \rho \, \pi \, (2 \, R)^2 \, L = 4 \, m$$

Le carré du rayon l'est aussi, donc le moment d'inertie de la pièce est multiplié par 16 :

$$J_p' = \frac{1}{2} \times 4 \, m \times 4 \, R^2 = 16 \, J_p$$

**Étape 4, durée minimale.** Au couple maximal, $C_{\max} = J' \, \omega / t_{\min}$. On isole $t_{\min}$ :

$$t_{\min} = \frac{J' \, \omega}{C_{\max}}$$

**Étape 5, application numérique, diamètre 120 mm.** On garde quatre chiffres pour le moment d'inertie :

$$m = 7850 \times \pi \times 0{,}06^2 \times 0{,}2 \approx 17{,}76 \text{ kg} \qquad J \approx 0{,}08 + 0{,}03196 \approx 0{,}1120 \text{ kg·m}^2$$

La vitesse angulaire est $\omega = 2 \pi \times 2000 / 60 \approx 209{,}4$ rad/s, donc :

$$C \approx \frac{0{,}1120 \times 209{,}4}{2} \approx 11{,}7 \text{ N·m} \qquad P \approx \frac{0{,}1120 \times 209{,}4^2}{2} \approx 2456 \text{ W}$$

**Étape 6, application numérique, diamètre 240 mm.** Le moment d'inertie de l'ensemble devient :

$$J' \approx 0{,}08 + 16 \times 0{,}03196 \approx 0{,}591 \text{ kg·m}^2$$

On en déduit le couple pour monter en 2 s, puis la durée avec 15 N·m :

$$C' \approx \frac{0{,}591 \times 209{,}4}{2} \approx 61{,}9 \text{ N·m} \qquad t_{\min} \approx \frac{0{,}591 \times 209{,}4}{15} \approx 8{,}3 \text{ s}$$

**Conclusion.** Avec la pièce de 120 mm, ≈ 11,7 N·m suffisent, moins que les 15 N·m du moteur. Avec celle de 240 mm, il faudrait ≈ 61,9 N·m : le moteur met ≈ 8,3 s.

:::

```python run
from math import pi

DENSITY = 7850            # acier, en kg/m³
LENGTH = 0.200            # longueur de la pièce, en m
CHUCK_INERTIA = 0.08      # moment d'inertie du mandrin, en kg·m²
TORQUE_LIMIT = 15         # couple maximal du moteur, en N·m
TARGET_RPM = 2000
RAMP_TIME = 2             # durée visée, en s


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


def rotating_set(diameter):
    """Masse de la pièce et moment d'inertie de l'ensemble tournant."""
    radius = diameter / 2
    mass = DENSITY * pi * radius ** 2 * LENGTH
    return mass, CHUCK_INERTIA + 0.5 * mass * radius ** 2


omega = 2 * pi * TARGET_RPM / 60
acceleration = omega / RAMP_TIME
for diameter in (0.120, 0.240):
    mass, inertia = rotating_set(diameter)
    torque = inertia * acceleration
    power = torque * omega / 1000
    print(f"Ø {diameter * 1000:.0f} mm : m = {fr(mass, 2)} kg ;",
          f"J = {fr(inertia, 3)} kg·m²")
    print(f"  couple pour {RAMP_TIME} s = {fr(torque)} N·m ;",
          f"puissance finale = {fr(power, 2)} kW")
    if torque <= TORQUE_LIMIT:
        print("  le moteur convient")
    else:
        shortest = inertia * omega / TORQUE_LIMIT
        print(f"  trop pour le moteur : montée en {fr(shortest)} s")
```

![Montée à ≈ 209 rad/s : 2 s avec la pièce de diamètre 120 mm (J ≈ 0,112 kg·m², ≈ 11,7 N·m) ; avec la pièce de diamètre 240 mm (J ≈ 0,591 kg·m²), il faudrait ≈ 61,9 N·m, et 15 N·m donnent une montée de ≈ 8,3 s](img/dyn-graphe-ex3.svg)

**Sur le graphe.**

- **Droites.** Sous un couple constant, la vitesse angulaire croît en ligne droite, avec une pente $C / J$.
- **Droite orange.** Sa pente, ≈ 25 rad/s², est quatre fois plus faible que celle de la bleue, ≈ 105 rad/s². Le moment d'inertie est 5,3 fois plus grand, et le couple ne monte que de ≈ 11,7 à 15 N·m.
- **Interprétation.** Doubler le diamètre de la pièce fait passer la montée de 2 s à plus de 8 s.

## Exercice 7 — Choisir la forme d'un volant de presse (exercice pivot : stocker l'énergie)

**Difficulté : 5/5**

**Énoncé.** Une petite presse puise l'énergie de chaque frappe dans un volant en acier ($\rho = 7850$ kg/m³) qui tourne à 600 tr/min. Le volant doit stocker au moins 1,6 kJ. Parti du repos, il doit atteindre sa vitesse en 3 s au plus.

Le moteur fournit un couple constant de 20 N·m ; on néglige les frottements. Deux volants de même masse, de rayon extérieur 0,2 m, sont proposés :

- **A** : une couronne épaisse, de rayon intérieur $R_1 = 0{,}1$ m, de rayon extérieur $R_2 = 0{,}2$ m et d'épaisseur $e = 0{,}05$ m ;
- **B** : un disque plein de rayon $R_2$, de même masse $m$ que A, donc moins épais.

![Exercice 7 : volant A, couronne épaisse en acier de rayons 0,1 m et 0,2 m, épaisseur 0,05 m ; volant B, disque plein, de même masse et de rayon 0,2 m ; un anneau élémentaire de rayon r et de largeur dr sert au calcul du moment d'inertie](img/dyn-volants.svg)

**Rappel.** [Une intégrale se calcule avec une primitive](../../mathematiques/fil-1-linearite/integrales.md) : une primitive de $r \mapsto r^3$ est $r \mapsto r^4 / 4$, et $\int_a^b r^3 \, \mathrm{d}r = (b^4 - a^4) / 4$.

**Rappel.** [L'identité remarquable](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) $a^2 - b^2 = (a - b)(a + b)$ s'applique aussi à $a^4 - b^4 = (a^2 - b^2)(a^2 + b^2)$.

1. Calculer la masse du volant A.
2. Un anneau de rayon $r$ et de largeur $\mathrm{d}r$ a pour masse $\mathrm{d}m = \rho \, 2 \pi r \, e \, \mathrm{d}r$. Avec $J = \int r^2 \, \mathrm{d}m$, montrer que $J_A = 0{,}5 \, m \, (R_1^2 + R_2^2)$, puis calculer $J_A$.
3. Calculer $J_B$, puis l'énergie stockée par chaque volant à 600 tr/min.
4. Calculer la durée de mise en vitesse de chaque volant. Choisir le volant.

**Solution**

1. **Masse.** $m = \rho \, \pi \, (R_2^2 - R_1^2) \, e = 7850 \times \pi \times 0{,}03 \times 0{,}05 \approx 37{,}0$ kg.
2. **Moment d'inertie de A.** $J_A = \pi \rho e \, (R_2^4 - R_1^4) / 2$, qui se factorise en $0{,}5 \, m \, (R_1^2 + R_2^2) \approx 0{,}5 \times 37{,}0 \times 0{,}05 \approx 0{,}925$ kg·m².
3. **Énergies.** $J_B = 0{,}5 \times 37{,}0 \times 0{,}2^2 \approx 0{,}740$ kg·m². À $\omega \approx 62{,}8$ rad/s : $E_A \approx 1825$ J et $E_B \approx 1460$ J, avec $E_c = 0{,}5 \times J \, \omega^2$.
4. **Mise en vitesse.** $t = J \, \omega / C$ : $t_A \approx 2{,}91$ s et $t_B \approx 2{,}32$ s. Les deux tiennent les 3 s, mais seul A stocke plus de 1,6 kJ.

**Décision : choisir la couronne A.** À masse égale, elle stocke 1,83 kJ, soit 14 % de plus que le besoin, et atteint 600 tr/min en 2,91 s. Le disque plein B plafonne à 1,46 kJ.

::: demonstration

**Données.** $\rho = 7850$ kg/m³ ; $R_1 = 0{,}1$ m ; $R_2 = 0{,}2$ m ; $e = 0{,}05$ m ; $N = 600$ tr/min ; $C = 20$ N·m ; besoins : 1,6 kJ au moins, 3 s au plus.

**On cherche.** Les moments d'inertie des deux volants, leur énergie stockée et leur durée de mise en vitesse.

**Raisonnement.** Démonstration directe : on découpe la couronne en anneaux minces et l'on additionne leurs contributions par une intégrale. On compare ensuite les deux volants avec $E_c = \frac{1}{2} \, J \, \omega^2$ et $C = J \, \ddot{\theta}$.

:::: calcul Moment d'inertie de la couronne
- [2] La masse est le volume multiplié par $\rho$. L'aire est celle du disque extérieur moins celle du trou :

  $$m = \rho \, \pi \, (R_2^2 - R_1^2) \, e$$

- [3] Chaque anneau est à la distance $r$ de l'axe. On multiplie sa masse par $r^2$ et l'on additionne :

  $$J_A = \int_{R_1}^{R_2} r^2 \, \rho \, 2 \pi r \, e \, \mathrm{d}r = 2 \pi \rho \, e \int_{R_1}^{R_2} r^3 \, \mathrm{d}r$$

- [4] Une primitive de $r^3$ est $r^4 / 4$ :

  $$J_A = \frac{\pi \rho \, e}{2} \, (R_2^4 - R_1^4)$$

- [4] On factorise $R_2^4 - R_1^4 = (R_2^2 - R_1^2)(R_2^2 + R_1^2)$ :

  $$J_A = \frac{1}{2} \times \rho \, \pi \, (R_2^2 - R_1^2) \, e \times (R_1^2 + R_2^2)$$

- [1] On reconnaît la masse $m$ :

  $$J_A = \frac{1}{2} \, m \, (R_1^2 + R_2^2)$$

::::

**Durée.** Sous couple constant, partant du repos, $\omega = (C / J) \, t$. On isole $t$ :

$$t = \frac{J \, \omega}{C}$$

**Application numérique.** On garde quatre chiffres. La masse, puis les moments d'inertie :

$$m \approx 36{,}992 \text{ kg} \qquad J_A \approx 0{,}5 \times 36{,}992 \times 0{,}05 \approx 0{,}9248 \text{ kg·m}^2 \qquad J_B \approx 0{,}5 \times 36{,}992 \times 0{,}04 \approx 0{,}7398 \text{ kg·m}^2$$

Les énergies, avec $\omega = 2 \pi \times 600 / 60 \approx 62{,}83$ rad/s :

$$E_A \approx 0{,}5 \times 0{,}9248 \times 62{,}83^2 \approx 1825 \text{ J} \qquad E_B \approx 0{,}5 \times 0{,}7398 \times 62{,}83^2 \approx 1460 \text{ J}$$

Les durées de mise en vitesse :

$$t_A \approx \frac{0{,}9248 \times 62{,}83}{20} \approx 2{,}91 \text{ s} \qquad t_B \approx \frac{0{,}7398 \times 62{,}83}{20} \approx 2{,}32 \text{ s}$$

**Conclusion.** Seul A dépasse 1,6 kJ, avec 1825 J ; il atteint sa vitesse en 2,91 s, sous la limite de 3 s.

:::

```python run
from math import pi

DENSITY = 7850            # acier, en kg/m³
INNER_RADIUS = 0.1        # en m
OUTER_RADIUS = 0.2        # en m
THICKNESS = 0.05          # épaisseur de la couronne, en m
SPEED_RPM = 600
MOTOR_TORQUE = 20         # en N·m
ENERGY_NEEDED = 1600      # en J
MAX_RAMP_TIME = 3         # en s
SECONDS_PER_MINUTE = 60
STEPS = 10_000            # anneaux du calcul numérique de l'intégrale


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


mass = DENSITY * pi * (OUTER_RADIUS ** 2 - INNER_RADIUS ** 2) * THICKNESS
# intégrale de r² dm, anneau par anneau (méthode du point milieu)
dr = (OUTER_RADIUS - INNER_RADIUS) / STEPS
ring_sum = sum((INNER_RADIUS + (k + 0.5) * dr) ** 3 for k in range(STEPS)) * dr
inertia_a = 2 * pi * DENSITY * THICKNESS * ring_sum
inertia_b = 0.5 * mass * OUTER_RADIUS ** 2
omega = 2 * pi * SPEED_RPM / SECONDS_PER_MINUTE
formula_a = 0.5 * mass * (INNER_RADIUS ** 2 + OUTER_RADIUS ** 2)
print(f"m = {fr(mass, 2)} kg")
print(f"J_A = {fr(inertia_a)} kg·m² (formule : {fr(formula_a)})")
print(f"J_B = {fr(inertia_b)} kg·m²")
for name, inertia in (("A", inertia_a), ("B", inertia_b)):
    energy = 0.5 * inertia * omega ** 2
    ramp_time = inertia * omega / MOTOR_TORQUE
    ok = energy >= ENERGY_NEEDED and ramp_time <= MAX_RAMP_TIME
    verdict = "convient" if ok else "ne convient pas"
    print(f"volant {name} : Ec = {fr(energy, 0)} J ;",
          f"montée en {fr(ramp_time, 2)} s : {verdict}")
```

![Exercice 7 : énergie stockée en fonction de la fréquence de rotation, Ec = 0,5 J ω², pour la couronne A (J ≈ 0,925 kg·m²) et le disque plein B (J ≈ 0,740 kg·m²) ; à 600 tr/min, A stocke ≈ 1825 J et B ≈ 1460 J ; besoin de 1600 J](img/dyn-volants-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** L'énergie de la couronne A croît comme le carré de la vitesse ; à 600 tr/min, elle vaut 1825 J.
- **Courbe violette.** Le disque plein B, de même masse, reste en dessous : 1460 J à 600 tr/min.
- **Droite rouge.** C'est le besoin, 1600 J : seule la courbe bleue la dépasse à 600 tr/min.
- **Interprétation.** À masse égale, éloigner la matière de l'axe augmente le moment d'inertie, donc l'énergie stockée à la même vitesse.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un chariot de 50 kg accélère en ligne droite de 4 m/s². Combien vaut la somme des forces ?
2. Un disque plein a une masse de 8 kg et un rayon de 0,5 m. Calculez son moment d'inertie autour de son axe.
3. On veut donner à ce disque une accélération angulaire de 3 rad/s², sans frottement. Quel couple faut-il ?
4. Lina affirme : « Deux pièces de même masse ont toujours le même moment d'inertie. » Vrai ou faux ? Justifiez par une phrase.
5. Cette question vient du cours de cinématique. Un arbre tourne à 120 tr/min. Calculez sa vitesse angulaire en rad/s.

**Solution**

1. **200 N, dans le sens de l'accélération.** On multiplie 50 par 4. À revoir : [Le théorème de la résultante dynamique](#le-theoreme-de-la-resultante-dynamique).
2. **1 kg·m².** On calcule la moitié de 8 fois 0,5 au carré. À revoir : [Les moments d'inertie usuels](#les-moments-d-inertie-usuels).
3. **3 N·m.** Le couple vaut le moment d'inertie multiplié par l'accélération angulaire : 1 fois 3. À revoir : [Principe fondamental de la dynamique](#principe-fondamental-de-la-dynamique).
4. **Faux.** La place de la masse compte aussi : une couronne mince résiste deux fois plus qu'un disque plein de mêmes masse et rayon. À revoir : [Le moment d'inertie](#le-moment-d-inertie).
5. **Environ 12,6 rad/s.** L'arbre fait 2 tours par seconde, soit 2 fois 6,28 rad. À revoir : [cinématique du point et du solide](cinematique-point-solide.md#rotation-autour-d-un-axe-fixe).

## L'essentiel

- La résultante des actions extérieures fait varier la vitesse du centre d'inertie.
  - $\boldsymbol{\sum \vec{F}_{\text{ext}} = m \, \vec{\Gamma}(G / R_0)}$
- En rotation autour d'un axe fixe, le moment des actions extérieures fait varier la vitesse angulaire.
  - $\boldsymbol{\sum M_\Delta = J_\Delta \, \ddot{\theta}}$
- Le moment d'inertie dépend de la masse et du carré de sa distance à l'axe.
  - $\boldsymbol{J_{\text{cylindre plein}} = \tfrac{1}{2} \, m \, R^2}$
  - $\boldsymbol{J_{\text{couronne mince}} = m \, R^2}$
- Pour un axe parallèle à celui qui passe par le centre d'inertie, on ajoute un terme.
  - $\boldsymbol{J_\Delta = J_G + m \, d^2}$
- En rotation, l'énergie cinétique et la puissance s'écrivent avec la vitesse angulaire.
  - $\boldsymbol{E_c = \tfrac{1}{2} \, J_\Delta \, \omega^2}$
  - $\boldsymbol{P = C \, \omega}$
- Un balourd exerce sur l'arbre un effort tournant proportionnel au carré de la vitesse angulaire.
  - $\boldsymbol{F = m \, r \, \omega^2}$
- Image mentale : un patineur qui tourne sur lui-même. Bras écartés, sa masse est loin de l'axe et il est plus difficile à lancer ; bras serrés, il l'est moins.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Relier efforts et accélération en translation | $\sum \vec{F}_{\text{ext}} = m \, \vec{\Gamma}(G / R_0)$ | Les formules |
| Relier couple et accélération angulaire | $\sum M_\Delta = J_\Delta \, \ddot{\theta}$ | Exemple travaillé |
| Calculer un moment d'inertie | cylindre plein $\frac{1}{2} m R^2$, couronne mince $m R^2$ | Les formules |
| Convertir une fréquence de rotation | $\omega = 2 \pi N / 60$, avec $N$ en tr/min | Exemple travaillé |
| Contrôler par l'énergie | $E_c = \frac{1}{2} J \omega^2$ égale au travail du couple $C \, \theta$ | Exemple travaillé |
| Calculer une durée de démarrage | $\ddot{\theta} = C / J$, puis $t = \omega / \ddot{\theta}$ | Exercice 1 |
| Évaluer un effort de freinage | $F = m \, \Gamma$, à comparer au poids | Exercice 2 |
| Juger un balourd | $F = m \, r \, \omega^2$, masse $m$ à la distance $r$ de l'axe | Exercice 3 |
| Ajouter des pièces décalées de l'axe | Huygens, $J_\Delta = J_G + m \, d^2$, puis additionner | Exercice 4 |
| Dimensionner un frein | $E_c = C_f \, \theta$, puissance moyenne $E_c / t$ | Exercice 5 |
| Choisir un moteur de broche | $C = J \, \ddot{\theta}$, puis $P = C \, \omega$ | Exercice 6 |
| Choisir la forme d'un volant | $J = \int r^2 \, \mathrm{d}m$, puis $E_c = \tfrac{1}{2} J \omega^2$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Catherine Potel et Philippe Gatignol, *Dynamique du solide*, chapitre 4, université du Maine (Le Mans)](https://perso.univ-lemans.fr/~cpotel/chap4_dynamique_solide_VAS2_potel_gatignol.pdf) : énoncé du principe et rotation autour d'une droite, dans la preuve « Des forces au moment dynamique ».
- [R. Gruetter, *Phys I SV 2013, leçon 11 : Rotation, axe fixe*, École polytechnique fédérale de Lausanne](https://www.epfl.ch/labs/lifmet/wp-content/uploads/2018/08/g_gr_gruetter_www_course_LeC3A7on_11.pdf) : preuves « Moment d'inertie d'une couronne mince et d'un cylindre plein » et « Le théorème de Huygens ».
- [R. Gruetter, *Phys I SV 2013, leçon 12*, École polytechnique fédérale de Lausanne](https://www.epfl.ch/labs/lifmet/wp-content/uploads/2018/08/g_gr_gruetter_www_course_LeC3A7on_12.pdf) : énergie cinétique de rotation, dans la preuve « Énergie cinétique et puissance d'un couple ».

## Vidéos et liens

- [Vidéo — Jean-Julien Fleck : l'essentiel, rotation autour d'un axe fixe](https://www.youtube.com/watch?v=VXF7KutbXfk)
- [Vidéo — La physique à la chaîne : le moment d'inertie](https://www.youtube.com/watch?v=b86j8fvEcX0)
- [Vidéos : principe fondamental de la dynamique, solide en rotation (YouTube)](https://www.youtube.com/results?search_query=principe+fondamental+de+la+dynamique+solide+rotation+axe+fixe)
- [Vidéos : moment d'inertie et théorème de Huygens (YouTube)](https://www.youtube.com/results?search_query=moment+d%27inertie+th%C3%A9or%C3%A8me+de+Huygens)
- [Vidéos : équilibrage d'un rotor et balourd (YouTube)](https://www.youtube.com/results?search_query=%C3%A9quilibrage+rotor+balourd)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
