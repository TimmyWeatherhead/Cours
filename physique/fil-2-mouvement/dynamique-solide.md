---
id: Timmy-PHY-MVT-DSOL-001
titre: Dynamique du solide (F313)
niveau: avance
classe: BAC+1
tags: [but-gmp, F313, dynamique, principe fondamental de la dynamique, moment d'inertie, théorème de Huygens, couple, balourd]
ordre: 6
resume: Le principe fondamental de la dynamique relie les actions mécaniques au mouvement. En translation, la résultante fait varier la vitesse du centre d'inertie ; en rotation autour d'un axe fixe, le moment fait varier la vitesse angulaire, freiné par le moment d'inertie. Application au démarrage d'une broche, au freinage d'un axe et au balourd.
---

> **Fil rouge 2 (mouvement)** · **Vient de** : [cinématique du point et du solide](cinematique-point-solide.md) (BUT), [statique du solide](../fil-1-forces-equilibre/statique-solide-liaisons.md) (BUT) · outil maths : [dérivées et différentielles](../../mathematiques/fil-1-linearite/derivees-differentielles.md), [intégrales](../../mathematiques/fil-1-linearite/integrales.md) (moment d'inertie) · **Sert à** : choix des motorisations, dimensionnement des guidages, équilibrage des rotors

# Ce que la notion représente

## Du mouvement à ses causes

La cinématique décrit le mouvement ; la dynamique l'**explique** par les actions mécaniques qui s'exercent sur le solide.

<!-- zone-niveau pfd-referentiel-galileen : Première → BAC+1 -->

::: niveau Première
En Première, la deuxième loi de Newton relie déjà les forces au mouvement d'un système modélisé par un point matériel : la somme des forces qui s'exercent sur lui provoque une variation de son vecteur vitesse $\Delta\vec{v}$, de même direction et de même sens qu'elle ; pour une même somme des forces, cette variation est d'autant plus faible que la masse est grande. On l'applique dans le référentiel terrestre, lié ici au bâti de la machine ; la Terminale précisera que ce référentiel est considéré comme **galiléen**.

Le **principe fondamental de la dynamique** (PFD), vu au BUT, étend cette loi à une pièce entière, qui peut aussi tourner. Il dit deux choses : la somme des forces fait varier la vitesse de la pièce, comme en Première, et les actions qui la font tourner font varier sa vitesse de rotation. Exemple du cours : un volant d'inertie de 25 kg, au repos, atteint 300 tours par minute en 1,57 s parce qu'un moteur le fait tourner ; sans moteur et sans frottement, il resterait au repos.

La [statique](../fil-1-forces-equilibre/statique-solide-liaisons.md) en est le cas particulier où les forces se compensent et où rien ne fait tourner la pièce plus ou moins vite : son vecteur vitesse et sa vitesse de rotation ne varient pas.
:::

::: niveau Terminale
En Terminale, la deuxième loi de Newton s'énonce dans un **référentiel galiléen** : la somme des forces extérieures appliquées à un système est égale au produit de sa masse par le vecteur accélération de son centre de masse, $\sum \vec{F}_{\text{ext}} = m \, \vec{a}_G$. Pour les mécanismes de l'atelier, le référentiel lié au bâti de la machine est considéré comme galiléen.

Le **principe fondamental de la dynamique** (PFD), vu au BUT, reprend cette loi pour un solide et lui ajoute une seconde équation, pour la rotation : les actions qui font tourner le solide font varier sa vitesse de rotation. Au BUT, on réunit ces deux équations dans un seul objet, le **torseur**. Cet outil n'est pas au programme de Terminale : retenez qu'il rassemble la somme des forces et la somme de leurs moments, c'est-à-dire de leur effet de rotation, défini plus bas.

La [statique](../fil-1-forces-equilibre/statique-solide-liaisons.md), c'est-à-dire l'équilibre vu en Terminale, en est le cas particulier où le centre de masse n'accélère pas et où la vitesse de rotation ne varie pas.
:::

::: niveau BAC+1
Le **principe fondamental de la dynamique** (PFD) affirme qu'il existe des repères, dits **galiléens**, dans lesquels le torseur des actions mécaniques extérieures appliquées à un solide est égal à son torseur dynamique.

Pour les mécanismes de l'atelier, le repère lié au bâti de la machine est considéré comme galiléen. La [statique](../fil-1-forces-equilibre/statique-solide-liaisons.md) en est le cas particulier où le torseur dynamique est nul.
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
La première équation du PFD s'appelle au BUT le **théorème de la résultante dynamique** ; la **résultante** y désigne la somme des forces. C'est la deuxième loi de Newton de Première, que l'on écrit sous une forme approchée entre deux instants voisins, séparés d'une durée $\Delta t$ : $m \, \dfrac{\Delta \vec{v}}{\Delta t} \approx \sum \vec{F}$.

Exemple du cours (exercice 1) : la table d'une fraiseuse, de masse 200 kg, roule à 1 m/s et s'arrête en 0,1 s, en ralentissant régulièrement. Sa vitesse diminue de 1 m/s en 0,1 s, soit de 10 m/s chaque seconde : la vis qui la freine doit exercer $200 \times 10 = 2000$ N, vers l'arrière, dans le sens de $\Delta \vec{v}$. Le quotient $\Delta \vec{v} / \Delta t$, pris sur une durée de plus en plus courte, s'appellera le vecteur **accélération** en Terminale.

Cette équation suffit pour une pièce en translation, comme la table d'une machine : tous ses points ont le même mouvement, et l'on peut la modéliser par un point matériel.
:::

::: niveau Terminale
La première équation du PFD s'appelle au BUT le **théorème de la résultante dynamique** : c'est la deuxième loi de Newton de Terminale, $\sum \vec{F}_{\text{ext}} = m \, \vec{a}_G$, où $\vec{a}_G = \dfrac{\mathrm{d}\vec{v}_G}{\mathrm{d}t}$ est le vecteur accélération du centre de masse $G$. Au BUT, on dit **résultante** pour la somme des forces, **centre d'inertie** pour le centre de masse, et l'on note l'accélération $\vec{\Gamma}(G / R)$, où $R$ désigne le repère.

Exemple du cours (exercice 1) : la table d'une fraiseuse, de masse 200 kg, passe de 1 m/s à l'arrêt en 0,1 s, à accélération constante. Sur l'axe du mouvement, la coordonnée de son accélération vaut $(0 - 1) / 0{,}1 = -10$ m/s², et celle de la force de la vis $200 \times (-10) = -2000$ N : la vis pousse la table avec 2000 N vers l'arrière.

Cette équation suffit pour un solide en translation, comme la table d'une machine : tous ses points ont alors la même accélération que $G$.
:::

::: niveau BAC+1
La résultante du PFD donne le **théorème de la résultante dynamique** : la somme des forces extérieures est égale au produit de la masse par l'accélération du **centre d'inertie** $G$. C'est la deuxième loi de Newton du lycée, appliquée au centre d'inertie du solide ; elle suffit pour un solide en translation, comme la table d'une machine.
:::

::: facile
Somme des forces = masse × accélération.
On utilise l'accélération du **centre de gravité**.
:::

## Le théorème du moment dynamique autour d'un axe fixe

<!-- zone-niveau moment-dynamique : Première → BAC+1 -->

::: niveau Première
Quand une pièce tourne autour d'un axe fixe, comme un volant d'inertie autour de son arbre, on décrit sa rotation par sa **vitesse angulaire** $\omega$ : l'angle, en radians, dont elle tourne chaque seconde. Le radian est vu en mathématiques de Première : un tour complet vaut $2\pi$ rad, soit environ 6,28 rad. Exemple du cours : à 300 tours par minute, le volant fait $300 / 60 = 5$ tours par seconde, donc $\omega = 5 \times 2\pi \approx 31{,}4$ rad/s. La vitesse angulaire n'est pas au programme de physique-chimie de Première : elle est vue en terminale STI2D et au BUT.

Ce qui fait tourner la pièce, c'est le **moment** d'une force : pour une force perpendiculaire au rayon, le produit de sa valeur par sa distance à l'axe, en newtons-mètres (N·m). Cette notion n'est pas au programme de la voie générale ; elle est définie en terminale STI2D. Une force de 50 N exercée au bord du volant, à 0,2 m de l'axe et perpendiculairement au rayon, a un moment de $50 \times 0{,}2 = 10$ N·m : c'est la valeur du couple moteur de l'exemple travaillé.

Le **théorème du moment dynamique**, vu au BUT, joue en rotation le rôle de la deuxième loi de Newton : la somme des moments fait varier la vitesse angulaire, comme la somme des forces fait varier le vecteur vitesse. Sous 10 N·m, le volant gagne environ 20 rad/s chaque seconde (au BUT, on dit que son **accélération angulaire** vaut environ 20 rad/s²) et il atteint environ 31,4 rad/s en 1,57 s. Le couple joue le rôle de la force ; le **moment d'inertie**, présenté plus bas, joue celui de la masse.
:::

::: niveau Terminale
Quand un solide tourne autour d'un axe fixe $\Delta$, chacun de ses points décrit un cercle centré sur l'axe. On décrit la rotation par l'angle $\theta$ dont il a tourné, en radians, par sa **vitesse angulaire** $\omega = \dfrac{\mathrm{d}\theta}{\mathrm{d}t}$, en rad/s, et par son **accélération angulaire** $\dfrac{\mathrm{d}\omega}{\mathrm{d}t}$, en rad/s², que le BUT note $\ddot{\theta}$, dérivée seconde de $\theta$. Ces deux grandeurs ne sont pas au programme de physique-chimie de Terminale générale : la vitesse angulaire est vue en terminale STI2D, l'accélération angulaire au BUT. Un point situé à la distance $r$ de l'axe a un mouvement circulaire, étudié en Terminale, de vitesse $v = r \, \omega$ : un tour, de longueur $2\pi r$, correspond à un angle de $2\pi$ rad (cette relation est écrite en terminale STI2D). Exemple du cours : à 300 tr/min, $\omega = 2\pi \times 300 / 60 \approx 31{,}4$ rad/s, et le bord du volant, à 0,2 m de l'axe, va à environ 6,28 m/s.

Le **moment** d'une force par rapport à l'axe mesure son effet de rotation : pour une force perpendiculaire au rayon, c'est le produit de sa valeur par sa distance à l'axe, en N·m. Il n'est pas au programme de la voie générale ; il est défini en terminale STI2D. Une force de 50 N tangente au bord du volant, à 0,2 m de l'axe, a un moment de $50 \times 0{,}2 = 10$ N·m.

Le **théorème du moment dynamique**, vu au BUT, remplace la deuxième loi de Newton pour la rotation : la somme des moments des actions extérieures par rapport à l'axe est égale au produit du **moment d'inertie** $J_\Delta$ par l'accélération angulaire. Sous 10 N·m, le volant de l'exemple travaillé prend une accélération angulaire d'environ 20 rad/s². Le couple joue le rôle de la force, le moment d'inertie celui de la masse.
:::

::: niveau BAC+1
Pour un solide en rotation autour d'un axe fixe $\Delta$, la projection du moment du PFD sur l'axe donne le **théorème du moment dynamique**.

La somme des moments des actions extérieures par rapport à l'axe est égale au produit du **moment d'inertie** $J_\Delta$ par l'**accélération angulaire** $\ddot{\theta}$. Le couple joue le rôle de la force, le moment d'inertie celui de la masse.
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

L'énergie cinétique de Première, $E_c = \frac{1}{2} \, m \, v^2$, aide à le comprendre : quand le volant tourne, un morceau de métal loin de l'axe va plus vite qu'un morceau proche de l'axe, et sa vitesse compte au carré. Exemple du cours : le volant, un disque plein de 25 kg et de rayon 0,2 m, tourne à 300 tours par minute, soit 5 tours par seconde ; à chaque tour, son bord parcourt $2\pi \times 0{,}2 \approx 1{,}26$ m, donc il va à environ 6,28 m/s. Si toute la masse était au bord, comme dans une couronne, l'énergie cinétique vaudrait $0{,}5 \times 25 \times 6{,}28^2 \approx 493$ J. Dans le disque plein, une partie de la masse est près de l'axe et va moins vite : le calcul du BUT donne environ 247 J, deux fois moins.

Une couronne résiste donc deux fois plus qu'un disque plein de même masse et de même rayon : pour 10 kg et un rayon de 0,2 m, la couronne a un moment d'inertie de 0,4 kg·m², le disque plein de 0,2 kg·m². C'est pourquoi la masse d'un volant d'inertie est concentrée à sa périphérie.
:::

::: niveau Terminale
Le **moment d'inertie** $J_\Delta$, vu au BUT, mesure la résistance d'un solide à la variation de sa vitesse angulaire, comme la masse mesure l'inertie d'un système en translation. Il dépend de la masse **et de sa répartition** autour de l'axe : on découpe le solide en petits morceaux de masse $\Delta m$, chacun à la distance $r$ de l'axe, et l'on additionne les produits $r^2 \, \Delta m$. Au BUT, cette somme devient une intégrale, $J_\Delta = \int r^2 \, \mathrm{d}m$, qui prolonge le calcul intégral de Terminale.

Le carré vient de l'énergie cinétique : un morceau à la distance $r$ va à la vitesse $v = r \, \omega$, donc son énergie cinétique vaut $\frac{1}{2} \, \Delta m \, v^2 = \frac{1}{2} \, r^2 \, \Delta m \, \omega^2$. En additionnant sur tout le solide, on obtient $E_c = \frac{1}{2} \, J_\Delta \, \omega^2$ ; pour le volant de l'exemple travaillé (0,5 kg·m² à environ 31,4 rad/s), environ 247 J.

Une couronne mince de 10 kg et de rayon 0,2 m a toute sa masse à 0,2 m de l'axe : $J = 10 \times 0{,}2^2 = 0{,}4$ kg·m². Le disque plein de mêmes masse et rayon, dont une partie de la masse est près de l'axe, n'a que 0,2 kg·m² : la couronne résiste deux fois plus. C'est pourquoi la masse d'un volant d'inertie est concentrée à sa périphérie.
:::

::: niveau BAC+1
Le moment d'inertie mesure la résistance d'un solide à la variation de sa vitesse angulaire. Il dépend de la masse **et de sa répartition** autour de l'axe : chaque élément de masse compte avec le carré de sa distance à l'axe.

Une couronne résiste deux fois plus qu'un disque plein de même masse et de même rayon ; c'est pourquoi la masse d'un volant d'inertie est concentrée à sa périphérie.
:::

```mermaid
flowchart TB
    I["Isoler le solide,<br/>bilan des actions"] --> R["Résultante :<br/>m a(G) = Σ F"]
    I --> M["Moment sur l'axe :<br/>J θ'' = Σ M"]
    R --> E["Efforts dans<br/>les liaisons"]
    M --> C["Couple moteur<br/>nécessaire"]
```

> **À retenir** : la résultante des actions extérieures fait varier la vitesse du centre d'inertie, leur moment autour d'un axe fixe fait varier la vitesse angulaire. Le moment d'inertie joue en rotation le rôle de la masse en translation, et il croît avec le carré de la distance à l'axe.

::: facile
Le **moment d'inertie** dit si une pièce est difficile à faire tourner.
Il dépend de la masse.
Il dépend aussi de la place de la masse.
Une masse loin de l'axe est plus difficile à faire tourner.
:::

# Les formules

## Principe fondamental de la dynamique

Dans un repère galiléen :

$$\sum \vec{F}_{\text{ext}} = m \, \vec{\Gamma}(G / R)$$

$$\sum M_\Delta(\vec{F}_{\text{ext}}) = J_\Delta \, \ddot{\theta}$$

**Ce que cela représente.**

- **Données.** Les actions mécaniques extérieures, la masse $m$ et, pour une rotation autour d'un axe fixe, le moment d'inertie $J_\Delta$.
- **Méthode.** On projette $\sum \vec{F}_{\text{ext}} = m \, \vec{\Gamma}(G / R)$ sur les axes, comme en statique.
- **Résultat.** En rotation autour d'un axe fixe : $J_\Delta \, \ddot{\theta} = \sum M_\Delta$, couple moteur et couples résistants compris.
- **Interprétation.** Elle n'est valable que pour une **rotation autour d'un axe fixe**.

## Moments d'inertie usuels et théorème de Huygens

$$J_\Delta = \int r^2 \, \mathrm{d}m \qquad J_{\text{cylindre plein}} = \frac{1}{2} \, m \, R^2 \qquad J_{\text{couronne mince}} = m \, R^2$$

$$J_\Delta = J_G + m \, d^2$$

**Ce que cela représente.**

- **Données.** La masse du solide, sa répartition autour de l'axe et, pour Huygens, la distance $d$ entre les deux axes parallèles.
- **Méthode.** On additionne chaque élément de masse pondéré par le carré de sa distance à l'axe : $J_\Delta = \int r^2 \, \mathrm{d}m$.
- **Résultat.** Huygens : $J_\Delta = J_G + m \, d^2$, pour un axe $\Delta$ parallèle à l'axe passant par $G$, à la distance $d$.
- **Interprétation.** Ce moment d'inertie est toujours plus grand que celui calculé par rapport à l'axe passant par $G$.

![Même masse de 10 kg et même rayon 0,2 m : disque plein J = ½ m R² = 0,2 kg·m², couronne mince J = m R² = 0,4 kg·m²](img/dyn-inertie.svg)

## Énergie cinétique et puissance en rotation

$$E_c = \frac{1}{2} \, J_\Delta \, \omega^2 \qquad P = C \, \omega$$

**Ce que cela représente.**

- **Données.** Le moment d'inertie $J_\Delta$, la vitesse angulaire $\omega$ et le couple $C$.
- **Résultat.** Ce sont les jumelles de $\frac{1}{2} m v^2$ et de $P = F \, v$.
- **Interprétation.** Elles permettent de contrôler un calcul de dynamique par un bilan d'énergie : le travail du couple moteur se retrouve sous forme d'énergie cinétique.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\vec{\Gamma}(G / R)$ | accélération du centre d'inertie, en m/s² | table de machine qui freine |
| $J_\Delta$ | moment d'inertie par rapport à l'axe, en kg·m² | volant d'inertie : 0,5 kg·m² |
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
```

Le fil du mouvement se referme ici. En 3ème, on calculait une [vitesse moyenne](mouvements-vitesse-moyenne.md) ; en Terminale, la [deuxième loi de Newton](mouvement-parabolique-plan-incline.md) reliait les forces à l'accélération d'un point. Au BUT, la [cinématique](cinematique-point-solide.md) a décrit le mouvement de tout un solide ; la dynamique en donne maintenant la cause, avec les mêmes torseurs que la [statique](../fil-1-forces-equilibre/statique-solide-liaisons.md).

Ces outils servent à choisir un moteur, à dimensionner un guidage soumis à de fortes accélérations et à équilibrer un rotor rapide.

# Exemple travaillé

**Le démarrage d'un volant d'inertie.** Un volant est un disque plein en acier de diamètre 400 mm et de masse 25 kg. Il doit passer du repos à 300 tr/min en 1,57 s, sous un couple moteur constant ; on néglige les frottements. Quel couple le moteur doit-il fournir ?

**Étape 1, calculer le moment d'inertie.** Disque plein de masse $m = 25$ kg et de rayon $R = 0{,}2$ m :

$$J = \frac{1}{2} \, m \, R^2 = \frac{1}{2} \times 25 \times 0{,}2^2 = 0{,}5 \text{ kg·m}^2$$

**Étape 2, calculer l'accélération angulaire.** Le couple est constant, donc l'accélération angulaire aussi ; partant du repos, le volant atteint $N = 300$ tr/min en $t = 1{,}57$ s :

$$\omega = \frac{2 \pi N}{60} = \frac{2 \pi \times 300}{60} \approx 31{,}4 \text{ rad/s} \qquad \ddot{\theta} = \frac{\omega}{t} \approx \frac{31{,}4}{1{,}57} \approx 20 \text{ rad/s}^2$$

**Étape 3, appliquer le théorème du moment dynamique.** Le seul moment extérieur est le couple moteur :

$$C = J \, \ddot{\theta} \approx 0{,}5 \times 20 = 10 \text{ N·m}$$

**Étape 4, contrôler par l'énergie.** Pendant la montée, le volant tourne d'un angle égal à l'aire sous la courbe de la vitesse angulaire, et le couple fournit un travail égal à l'énergie cinétique finale. On prend $\omega \approx 31{,}42$ rad/s, avec une décimale de plus, pour que les arrondis restent justes :

$$\theta = \frac{1}{2} \, \omega \, t \approx \frac{1}{2} \times 31{,}42 \times 1{,}57 \approx 24{,}7 \text{ rad} \qquad C \, \theta \approx 10 \times 24{,}7 \approx 247 \text{ J} \qquad E_c = \frac{1}{2} \, J \, \omega^2 \approx \frac{1}{2} \times 0{,}5 \times 31{,}42^2 \approx 247 \text{ J}$$

![Démarrage du volant sous 10 N·m : la vitesse angulaire croît de ≈ 20 rad/s² jusqu'à ≈ 31,4 rad/s en 1,57 s ; l'aire sous la droite, ≈ 24,7 rad, est l'angle parcouru ; le travail du couple, ≈ 247 J, égale l'énergie stockée](img/dyn-graphe-ex.svg)

**Sur le graphe.**

- **Droite bleue.** La vitesse angulaire croît en ligne droite : un couple constant donne une accélération angulaire constante.
- **Aire orange.** Elle est égale à l'angle parcouru ; multipliée par le couple, elle redonne l'énergie stockée dans le volant.
- **Interprétation.** C'est l'analogue en rotation du mouvement uniformément accéléré produit par une force constante.

# Pièges classiques

> **Piège classique** : confondre masse et moment d'inertie. Le moment d'inertie ne se lit pas sur une balance : deux pièces de même masse peuvent avoir des moments d'inertie très différents. Doubler le diamètre d'un cylindre plein de même longueur multiplie sa masse par 4 et son moment d'inertie par 16.

> **Piège n°2** : oublier les conversions. Le théorème du moment dynamique exige des rad/s² et des mètres : une fréquence en tr/min ou un rayon en millimètres faussent le couple d'un facteur d'environ 9,5 ou d'un million.

> **Piège n°3** : dimensionner en statique un mécanisme rapide. Dès que l'accélération dépasse $g$, le terme $m \, \Gamma$ dépasse le poids : un guidage ou un bridage vérifié « en statique » peut céder au premier freinage brutal.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le freinage d'une table de machine

La table d'une fraiseuse, de masse 200 kg, se déplace horizontalement à 1 m/s. En cas d'arrêt d'urgence, elle doit s'arrêter en 0,1 s, avec une décélération constante. On néglige les frottements dans les glissières.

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

**Données.** $m = 200$ kg ; $v_0 = 1$ m/s ; $v = 0$ ; $\Delta t = 0{,}1$ s ; $g = 9{,}81$ m/s².

**Étape 1, accélération**, constante :

$$\Gamma = \frac{v - v_0}{\Delta t} = \frac{0 - 1}{0{,}1} = -10 \text{ m/s}^2$$

**Étape 2, théorème de la résultante dynamique**, projeté sur l'axe du mouvement :

$$F_{\text{vis}} = m \, \Gamma = 200 \times (-10) = -2000 \text{ N}$$

**Étape 3, comparaison au poids.**

$$P = m \, g = 200 \times 9{,}81 = 1962 \text{ N}$$

**Étape 4, distance de freinage.** Relation sans le temps, avec $v = 0$ :

$$v^2 - v_0^2 = 2 \, \Gamma \, d \quad \text{soit} \quad -v_0^2 = 2 \, \Gamma \, d$$

On divise les deux membres par $2 \, \Gamma$ ; comme $\Gamma < 0$, on écrit $-\Gamma = |\Gamma|$ :

$$d = \frac{-v_0^2}{2 \, \Gamma} = \frac{v_0^2}{2 \, |\Gamma|} = \frac{1^2}{2 \times 10} = 0{,}05 \text{ m}$$

**Conclusion.** La vis exerce 2000 N vers l'arrière, plus que le poids de 1962 N, et la table s'arrête en 5 cm.

:::

```python run
G = 9.81  # m/s²
CM_PER_M = 100
m, v0, dt = 200, 1.0, 0.1
a = (0 - v0) / dt
F = m * a
P = m * G
d = v0**2 / (2 * abs(a))
print(f"accélération : {a:.0f} m/s² ; effort de la vis : {F:.0f} N ; poids : {P:.0f} N")
print(f"rapport effort / poids : {abs(F) / P:.2f} ; distance de freinage : {d * CM_PER_M:.0f} cm")
```

![Freinage de la table de 200 kg : la vitesse passe de 1 m/s à 0 en 0,1 s, distance 5 cm ; l'effort de freinage, 2000 N, dépasse le poids, 1962 N](img/dyn-graphe-ex1.svg)

**Sur le graphe.**

- **À gauche.** La vitesse décroît en ligne droite ; l'aire du triangle donne la distance de freinage, 5 cm.
- **À droite.** L'effort de freinage dépasse le poids de la table.
- **Interprétation.** Les glissières et la vis à billes se dimensionnent sur ce cas dynamique, et non sur le seul poids.

## Exercice 2 — Le balourd d'une broche

Une broche tourne à 6000 tr/min. Un défaut d'équilibrage équivaut à une masse de 20 g située à 100 mm de l'axe.

1. Calculer la vitesse angulaire de la broche.
2. Le balourd décrit un cercle à vitesse angulaire constante. Par le théorème de la résultante dynamique, calculer l'effort que la broche doit exercer sur lui. Quel effort le balourd exerce-t-il en retour sur la broche ?
3. Que devient cet effort à 3000 tr/min ?
4. Pour limiter cet effort à 10 N à 6000 tr/min, quelle valeur du produit $m \, r$ ne faut-il pas dépasser ?

**Solution**

1. $\omega = 2 \pi \times 6000 / 60 \approx 628$ rad/s.

2. Le balourd a une accélération normale $r \, \omega^2$, dirigée vers l'axe. La broche doit donc exercer sur lui $F = m \, r \, \omega^2 \approx 790$ N vers l'axe ; d'après le principe des actions réciproques, le balourd exerce sur la broche ≈ 790 N dirigés vers l'extérieur, soit l'équivalent du poids d'environ 80 kg, qui tourne avec elle et fait vibrer les paliers.

3. L'effort est proportionnel au carré de la vitesse angulaire : à vitesse moitié, il est divisé par 4, soit ≈ 197 N.

4. Il faut $m \, r < 10 / 628^2 \approx 2{,}5 \times 10^{-5}$ kg·m, soit ≈ 25 g·mm : par exemple 0,25 g à 100 mm de l'axe.

::: demonstration

**Données.** $N = 6000$ tr/min ; balourd $m = 0{,}020$ kg à $r = 0{,}100$ m ; effort admissible 10 N.

**Étape 1, vitesse angulaire.**

$$\omega = \frac{2 \pi N}{60} = \frac{2 \pi \times 6000}{60} \approx 628{,}3 \text{ rad/s}$$

**Étape 2, théorème de la résultante dynamique** appliqué au balourd, en rotation uniforme : son accélération est normale, $\Gamma_n = r \, \omega^2$ :

$$F = m \, \Gamma_n = m \, r \, \omega^2 = 0{,}020 \times 0{,}100 \times 628{,}3^2 \approx 790 \text{ N}$$

**Étape 3, à 3000 tr/min.** $F$ est proportionnelle à $\omega^2$ ; $\omega$ est divisée par 2 :

$$\frac{F'}{F} = \frac{m \, r \, \omega'^2}{m \, r \, \omega^2}$$

On simplifie par $m \, r$ :

$$\frac{F'}{F} = \left(\frac{\omega'}{\omega}\right)^2 = \left(\frac{1}{2}\right)^2 = \frac{1}{4}$$

On multiplie les deux membres par $F$ :

$$F' = \frac{F}{4} \approx \frac{789{,}6}{4} \approx 197 \text{ N}$$

**Étape 4, balourd admissible.**

$$m \, r \, \omega^2 < F_{\text{adm}}$$

On divise les deux membres par $\omega^2$, strictement positif, ce qui conserve le sens de l'inégalité :

$$m \, r < \frac{F_{\text{adm}}}{\omega^2}$$

Application numérique, avec 1 kg·m = $10^6$ g·mm :

$$m \, r < \frac{10}{628{,}3^2} \approx 2{,}53 \times 10^{-5} \text{ kg·m} = 25{,}3 \text{ g·mm}$$

**Conclusion.** ≈ 790 N à 6000 tr/min, ≈ 197 N à 3000 tr/min ; il faut un balourd inférieur à ≈ 25,3 g·mm.

:::

```python run
from math import pi

G = 9.81  # m/s²
G_MM_PER_KG_M = 1e6
F_ADM = 10  # N
m, r = 0.020, 0.100
for N in (3000, 6000):
    w = 2 * pi * N / 60
    F = m * r * w**2
    print(f"{N} tr/min : ω = {w:.1f} rad/s ; F = {F:.0f} N,",
          f"l'équivalent du poids d'environ {F / G:.0f} kg")
w = 2 * pi * 6000 / 60
mr_max = F_ADM / w**2
print(f"balourd admissible pour {F_ADM} N à 6000 tr/min :",
      f"m r < {mr_max * G_MM_PER_KG_M:.1f} g·mm")
```

![Effort dû à un balourd de 20 g à 100 mm en fonction de la fréquence de rotation : parabole, ≈ 197 N à 3000 tr/min, ≈ 790 N à 6000 tr/min ; pour rester sous 10 N à 6000 tr/min, m r doit rester sous 25 g·mm](img/dyn-graphe-ex2.svg)

**Sur le graphe.**

- **Courbe.** L'effort croît comme le carré de la fréquence de rotation : entre 3000 et 6000 tr/min, il est multiplié par 4.
- **Interprétation.** C'est pourquoi les broches rapides sont équilibrées avec une précision de quelques grammes-millimètres.

## Exercice 3 — Le démarrage d'une broche de tour (exercice pivot : choix d'une motorisation)

Une broche de tour porte un mandrin de moment d'inertie $J_m = 0{,}08$ kg·m² et une pièce cylindrique pleine en acier ($\rho = 7850$ kg/m³) de longueur 200 mm, montée sur l'axe de la broche.

Le moteur fournit un couple maximal de 15 N·m. On souhaite atteindre 2000 tr/min en 2 s, à accélération angulaire constante ; on néglige l'inertie du rotor du moteur et les frottements.

![Broche de tour : moteur de couple maximal 15 N·m, broche, mandrin de 0,08 kg·m² et pièce en acier de 200 mm de long, de diamètre 120 mm ou 240 mm en variante ; objectif 2000 tr/min en 2 s](img/dyn-montage.svg)

1. Pour une pièce de diamètre 120 mm, calculer sa masse et son moment d'inertie, puis le moment d'inertie de l'ensemble tournant.
2. Calculer l'accélération angulaire, puis le couple nécessaire. Le moteur convient-il ?
3. Calculer la puissance mécanique fournie par le moteur à la fin de la montée.
4. Reprendre le calcul pour une pièce de diamètre 240 mm. Quelle est la durée minimale de la montée avec le couple disponible ?

**Solution**

1. La masse vaut $m = \rho \, \pi \, R^2 \, L \approx 17{,}8$ kg, et le moment d'inertie du cylindre plein vaut $J_p \approx 0{,}032$ kg·m². Les moments d'inertie par rapport au même axe s'additionnent : $J = J_m + J_p \approx 0{,}08 + 0{,}032 = 0{,}112$ kg·m².

2. $\omega = 2 \pi \times 2000 / 60 \approx 209{,}4$ rad/s, d'où $\ddot{\theta} = 209{,}4 / 2 \approx 104{,}7$ rad/s². Le couple nécessaire vaut $C = J \, \ddot{\theta} \approx 11{,}7$ N·m, inférieur aux 15 N·m disponibles : le moteur convient.

3. $P = C \, \omega \approx 11{,}73 \times 209{,}4 \approx 2{,}46$ kW.

4. La masse est multipliée par 4 et le carré du rayon aussi : $J_p \approx 0{,}511$ kg·m², et $J \approx 0{,}591$ kg·m². Il faudrait $C \approx 61{,}9$ N·m, environ quatre fois le couple disponible. Avec 15 N·m, la montée dure au minimum $0{,}591 \times 209{,}4 / 15 \approx 8{,}3$ s.

::: demonstration

**Données.** $J_m = 0{,}08$ kg·m² ; $\rho = 7850$ kg/m³ ; $L = 0{,}2$ m ; $R = 0{,}06$ m puis $R' = 0{,}12$ m ; $N = 2000$ tr/min en $t = 2$ s ; $C_{\max} = 15$ N·m.

**Étape 1, pièce de diamètre 120 mm.** Cylindre plein :

$$m = \rho \, \pi \, R^2 \, L \qquad J_p = \frac{1}{2} \, m \, R^2 \qquad J = J_m + J_p$$

Application numérique :

$$m = 7850 \times \pi \times 0{,}06^2 \times 0{,}2 \approx 17{,}76 \text{ kg} \qquad J_p \approx 0{,}0320 \text{ kg·m}^2 \qquad J \approx 0{,}112 \text{ kg·m}^2$$

**Étape 2, accélération angulaire**, constante :

$$\omega = \frac{2 \pi N}{60} = \frac{2 \pi \times 2000}{60} \approx 209{,}4 \text{ rad/s}$$

Partant de l'arrêt à accélération angulaire constante, $\omega = \ddot{\theta} \, t$ ; on divise par $t$ :

$$\ddot{\theta} = \frac{\omega}{t} = \frac{209{,}4}{2} \approx 104{,}7 \text{ rad/s}^2$$

**Étape 3, théorème du moment dynamique** autour de l'axe de la broche :

$$C = J \, \ddot{\theta} = 0{,}112 \times 104{,}7 \approx 11{,}73 \text{ N·m}$$

**Étape 4, puissance en fin de montée.**

$$P = C \, \omega \approx 11{,}73 \times 209{,}4 \approx 2\,456 \text{ W}$$

**Étape 5, pièce de diamètre 240 mm.** On remplace $R$ par $R' = 2 \, R$ :

$$m' = \rho \, \pi \, (2 \, R)^2 \, L = 4 \, \rho \, \pi \, R^2 \, L = 4 \, m$$

De même pour le moment d'inertie, avec $R'^2 = 4 \, R^2$ :

$$J_p' = \frac{1}{2} \, m' \, R'^2 = \frac{1}{2} \times 4 \, m \times 4 \, R^2 = 16 \times \frac{1}{2} \, m \, R^2 = 16 \, J_p$$

Application numérique :

$$m' = 4 \, m \approx 71{,}0 \text{ kg} \qquad J_p' = 16 \, J_p \approx 0{,}511 \text{ kg·m}^2 \qquad J' \approx 0{,}591 \text{ kg·m}^2$$

Couple nécessaire pour monter en 2 s :

$$C' = J' \, \ddot{\theta} = 0{,}591 \times 104{,}7 \approx 61{,}9 \text{ N·m}$$

Avec le couple maximal, $C_{\max} = J' \, \ddot{\theta}_{\max}$ et $\omega = \ddot{\theta}_{\max} \, t_{\min}$. On divise la première par $J'$, puis on reporte dans la seconde :

$$\ddot{\theta}_{\max} = \frac{C_{\max}}{J'} \qquad t_{\min} = \frac{\omega}{\ddot{\theta}_{\max}} = \frac{J' \, \omega}{C_{\max}}$$

Application numérique :

$$t_{\min} = \frac{0{,}591 \times 209{,}4}{15} \approx 8{,}3 \text{ s}$$

**Conclusion.** Avec la pièce de 120 mm, ≈ 11,7 N·m suffisent ($< 15$ N·m) ; avec celle de 240 mm, il faudrait ≈ 61,9 N·m, et le moteur met ≈ 8,3 s.

:::

```python run
from math import pi

rho, L, Jm, C_max = 7850, 0.200, 0.08, 15
N, t = 2000, 2


def inertia(D):
    """Mass of the part and inertia of the rotating set, for a part of diameter D."""
    R = D / 2
    m = rho * pi * R**2 * L
    Jp = 0.5 * m * R**2
    return m, Jm + Jp


w = 2 * pi * N / 60
alpha = w / t
for D in (0.120, 0.240):
    m, J = inertia(D)
    C = J * alpha
    if C <= C_max:
        verdict = "moteur suffisant"
    else:
        verdict = f"insuffisant, montée en {J * w / C_max:.1f} s avec {C_max} N·m"
    print(f"Ø {D * 1000:.0f} mm : m = {m:.2f} kg ; J = {J:.3f} kg·m² ;",
          f"C pour {t} s = {C:.1f} N·m ; {verdict}")
m, J = inertia(0.120)
C = J * alpha
P = C * w
E = 0.5 * J * w**2
print(f"puissance en fin de montée (Ø 120) : {P:.0f} W ; énergie stockée : {E:.0f} J")
```

![Montée à ≈ 209 rad/s : 2 s avec la pièce de diamètre 120 mm (J ≈ 0,112 kg·m², ≈ 11,7 N·m) ; avec la pièce de diamètre 240 mm (J ≈ 0,591 kg·m²), il faudrait ≈ 61,9 N·m, et 15 N·m donnent une montée de ≈ 8,3 s](img/dyn-graphe-ex3.svg)

**Sur le graphe.**

- **Droites.** Sous un couple constant, la vitesse angulaire croît en ligne droite, avec une pente $C / J$.
- **Droite orange.** Sa pente, ≈ 25 rad/s², est environ quatre fois plus faible que celle de la bleue, ≈ 105 rad/s² : doubler le diamètre de la pièce multiplie son moment d'inertie par 16, celui de l'ensemble tournant par environ 5,3, alors que le couple ne passe que de ≈ 11,7 à 15 N·m.
- **Interprétation.** Le temps de montée de la broche passe de 2 s à plus de 8 s ; il faudrait ≈ 61,9 N·m pour tenir les 2 s.

# Ce qu'il faut retenir

- La résultante des actions extérieures fait varier la vitesse du centre d'inertie.
  - $\boldsymbol{\sum \vec{F}_{\text{ext}} = m \, \vec{\Gamma}(G / R)}$
- En rotation autour d'un axe fixe, le moment des actions extérieures fait varier la vitesse angulaire.
  - $\boldsymbol{\sum M_\Delta = J_\Delta \, \ddot{\theta}}$
- Le moment d'inertie dépend de la masse et du carré de sa distance à l'axe.
  - $\boldsymbol{J_{\text{cylindre plein}} = \tfrac{1}{2} \, m \, R^2}$
  - $\boldsymbol{J_\Delta = J_G + m \, d^2}$
- En rotation, l'énergie cinétique et la puissance s'écrivent avec la vitesse angulaire.
  - $\boldsymbol{E_c = \tfrac{1}{2} \, J \, \omega^2}$
  - $\boldsymbol{P = C \, \omega}$
- Un balourd exerce sur l'arbre un effort tournant proportionnel au carré de la vitesse angulaire.
  - $\boldsymbol{F = m \, r \, \omega^2}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Relier efforts et accélération en translation | $\sum \vec{F} = m \, \vec{\Gamma}(G)$ | Les formules |
| Relier couple et accélération angulaire | $\sum M_\Delta = J_\Delta \, \ddot{\theta}$ | Exemple travaillé |
| Calculer un moment d'inertie | $\frac{1}{2} m R^2$, $m R^2$, Huygens | Les formules |
| Contrôler par l'énergie | $E_c = \frac{1}{2} J \omega^2$, travail $C \, \theta$ | Exemple travaillé |
| Évaluer un effort de freinage | $F = m \, \Gamma$, à comparer au poids | Exercice 1 |
| Juger un balourd | $F = m \, r \, \omega^2$ | Exercice 2 |
| Choisir un moteur de broche | $C = J \, \ddot{\theta}$, puis $P = C \, \omega$ | Exercice 3 |

# Ressources et liens

- [Vidéos : principe fondamental de la dynamique, solide en rotation (YouTube)](https://www.youtube.com/results?search_query=principe+fondamental+de+la+dynamique+solide+rotation+axe+fixe)
- [Vidéos : moment d'inertie et théorème de Huygens (YouTube)](https://www.youtube.com/results?search_query=moment+d%27inertie+th%C3%A9or%C3%A8me+de+Huygens)
- [Vidéos : équilibrage d'un rotor et balourd (YouTube)](https://www.youtube.com/results?search_query=%C3%A9quilibrage+rotor+balourd)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
