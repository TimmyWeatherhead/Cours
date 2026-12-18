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

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R3.01 « Mécanique » : géométrie des masses, principe fondamental de la dynamique pour des mouvements simples ; cette ressource est en 2e année, ce cours la prépare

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

Exemple du cours (exercice 2) : la table d'une fraiseuse, de masse 200 kg, roule à 1 m/s et s'arrête en 0,1 s, en ralentissant régulièrement. Sa vitesse diminue de 1 m/s en 0,1 s, soit de 10 m/s chaque seconde : la vis qui la freine doit exercer $200 \times 10 = 2000$ N, vers l'arrière, dans le sens de $\Delta \vec{v}$. Le quotient $\Delta \vec{v} / \Delta t$, pris sur une durée de plus en plus courte, s'appellera le vecteur **accélération** en Terminale.

Cette équation suffit pour une pièce en translation, comme la table d'une machine : tous ses points ont le même mouvement, et l'on peut la modéliser par un point matériel.
:::

::: niveau Terminale
La première équation du PFD s'appelle au BUT le **théorème de la résultante dynamique** : c'est la deuxième loi de Newton de Terminale, $\sum \vec{F}_{\text{ext}} = m \, \vec{a}_G$, où $\vec{a}_G = \dfrac{\mathrm{d}\vec{v}_G}{\mathrm{d}t}$ est le vecteur accélération du centre de masse $G$. Au BUT, on dit **résultante** pour la somme des forces, **centre d'inertie** pour le centre de masse, et l'on note l'accélération $\vec{\Gamma}(G / R)$, où $R$ désigne le repère.

Exemple du cours (exercice 2) : la table d'une fraiseuse, de masse 200 kg, passe de 1 m/s à l'arrêt en 0,1 s, à accélération constante. Sur l'axe du mouvement, la coordonnée de son accélération vaut $(0 - 1) / 0{,}1 = -10$ m/s², et celle de la force de la vis $200 \times (-10) = -2000$ N : la vis pousse la table avec 2000 N vers l'arrière.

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

## Exercice 1 — Le démarrage d'une meule

**Difficulté : 1/5**

**Énoncé.** Une meule est assimilée à un disque plein, de masse 12 kg et de diamètre 300 mm. Au démarrage, le moteur lui applique un couple constant de 2,7 N·m ; on néglige les frottements.

1. Calculer le moment d'inertie de la meule par rapport à son axe.
2. Calculer son accélération angulaire.
3. Combien de temps lui faut-il pour atteindre 1500 tr/min ?

**Solution**

1. **Moment d'inertie.** Disque plein : $J = 0{,}5 \times 12 \times 0{,}15^2 = 0{,}135$ kg·m².
2. **Accélération angulaire.** $\ddot{\theta} = C / J = 2{,}7 / 0{,}135 = 20$ rad/s².
3. **Durée.** $\omega = 2 \pi \times 1500 / 60 \approx 157{,}1$ rad/s, atteinte en $157{,}1 / 20 \approx 7{,}85$ s.

::: demonstration

**Données.** $m = 12$ kg ; $R = 0{,}15$ m ; $C = 2{,}7$ N·m ; $N = 1500$ tr/min ; départ du repos.

**On cherche.** Le moment d'inertie, l'accélération angulaire, puis la durée de la montée en vitesse.

**Raisonnement.** Démonstration directe : on calcule $J$ avec la formule du cylindre plein, puis on applique le théorème du moment dynamique autour de l'axe fixe.

**Étape 1, moment d'inertie.**

$$J = \frac{1}{2} \, m \, R^2 = 0{,}5 \times 12 \times 0{,}15^2 = 0{,}135 \text{ kg·m}^2$$

**Étape 2, théorème du moment dynamique.** Le seul moment extérieur est le couple moteur : $C = J \, \ddot{\theta}$. On divise les deux membres par $J$ :

$$\ddot{\theta} = \frac{C}{J} = \frac{2{,}7}{0{,}135} = 20 \text{ rad/s}^2$$

**Étape 3, durée.** L'accélération angulaire est constante et la meule part du repos, donc $\omega = \ddot{\theta} \, t$ :

$$\omega = \frac{2 \pi \times 1500}{60} \approx 157{,}1 \text{ rad/s} \qquad t = \frac{\omega}{\ddot{\theta}} \approx \frac{157{,}1}{20} \approx 7{,}85 \text{ s}$$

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
print(f"J = {fr(inertia, 3)} kg·m² ; accélération angulaire = {fr(angular_acceleration, 1)} rad/s²")
print(f"ω = {fr(omega, 1)} rad/s atteinte en {fr(omega / angular_acceleration)} s")
```

![Exercice 1 : meule, disque plein, de 12 kg et de 300 mm de diamètre, J = 0,135 kg·m² ; sous 2,7 N·m, sa vitesse angulaire croît de 20 rad/s² et atteint ≈ 157,1 rad/s (1500 tr/min) en ≈ 7,85 s](img/dyn-meule.svg)

**Sur le graphe.**

- **Droite bleue.** La vitesse angulaire croît de 20 rad/s chaque seconde, sous un couple constant.
- **Point rouge.** Elle atteint 157,1 rad/s, soit 1500 tr/min, au bout de 7,85 s.
- **Interprétation.** Un couple deux fois plus grand diviserait la durée par deux : le moment d'inertie joue le rôle de la masse.

## Exercice 2 — Le freinage d'une table de machine

**Difficulté : 2/5**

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

## Exercice 3 — Le balourd d'une broche

**Difficulté : 3/5**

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

## Exercice 4 — Un plateau tournant chargé de pièces

**Difficulté : 3/5**

**Énoncé.** Un plateau tournant d'assemblage est un disque plein, de masse 40 kg et de rayon 0,25 m. Il porte quatre pièces identiques, des cylindres pleins de masse 5 kg et de rayon 0,04 m, dont les axes sont parallèles à celui du plateau, à 0,2 m de lui. Le plateau doit passer du repos à 30 tr/min en 0,5 s, à accélération angulaire constante ; on néglige les frottements.

1. Calculer le moment d'inertie du plateau seul.
2. Avec le théorème de Huygens, calculer le moment d'inertie d'une pièce par rapport à l'axe du plateau.
3. En déduire le moment d'inertie de l'ensemble, puis le couple nécessaire.
4. Quel couple trouverait-on en oubliant le terme $m \, d^2$ ?

**Solution**

1. **Plateau.** $J_p = 0{,}5 \times 40 \times 0{,}25^2 = 1{,}25$ kg·m².
2. **Une pièce.** $J_G = 0{,}5 \times 5 \times 0{,}04^2 = 0{,}004$ kg·m², puis $J = 0{,}004 + 5 \times 0{,}2^2 = 0{,}204$ kg·m².
3. **Ensemble.** $J = 1{,}25 + 4 \times 0{,}204 = 2{,}066$ kg·m² ; $\ddot{\theta} = 3{,}14 / 0{,}5 \approx 6{,}28$ rad/s², d'où $C \approx 13{,}0$ N·m.
4. **Erreur.** Sans le terme de Huygens, $J \approx 1{,}266$ kg·m² et $C \approx 7{,}95$ N·m : le moteur serait sous-dimensionné de près de 40 %.

::: demonstration

**Données.** Plateau : $m_p = 40$ kg, $R_p = 0{,}25$ m. Pièces : 4 cylindres de $m = 5$ kg, $r = 0{,}04$ m, à $d = 0{,}2$ m de l'axe. $N = 30$ tr/min en $t = 0{,}5$ s.

**On cherche.** Le moment d'inertie de l'ensemble par rapport à l'axe du plateau, puis le couple moteur.

**Raisonnement.** Démonstration directe : on calcule chaque moment d'inertie par rapport à l'axe du plateau, en transportant ceux des pièces par le théorème de Huygens, puis on les additionne et on applique le théorème du moment dynamique.

**Étape 1, plateau.**

$$J_p = \frac{1}{2} \, m_p \, R_p^2 = 0{,}5 \times 40 \times 0{,}25^2 = 1{,}25 \text{ kg·m}^2$$

**Étape 2, une pièce.** Par rapport à son propre axe, puis transportée à la distance $d$ :

$$J_G = \frac{1}{2} \, m \, r^2 = 0{,}5 \times 5 \times 0{,}04^2 = 0{,}004 \text{ kg·m}^2$$

$$J_\Delta = J_G + m \, d^2 = 0{,}004 + 5 \times 0{,}2^2 = 0{,}204 \text{ kg·m}^2$$

**Étape 3, ensemble.** Les moments d'inertie par rapport au même axe s'additionnent :

$$J = J_p + 4 \, J_\Delta = 1{,}25 + 4 \times 0{,}204 = 2{,}066 \text{ kg·m}^2$$

**Étape 4, couple.** Partant du repos à accélération angulaire constante :

$$\omega = \frac{2 \pi \times 30}{60} \approx 3{,}142 \text{ rad/s} \qquad \ddot{\theta} = \frac{\omega}{t} \approx \frac{3{,}142}{0{,}5} \approx 6{,}283 \text{ rad/s}^2$$

$$C = J \, \ddot{\theta} \approx 2{,}066 \times 6{,}283 \approx 13{,}0 \text{ N·m}$$

**Étape 5, sans Huygens.** $J' = 1{,}25 + 4 \times 0{,}004 = 1{,}266$ kg·m², d'où $C' \approx 1{,}266 \times 6{,}283 \approx 7{,}95$ N·m.

**Conclusion.** $J = 2{,}066$ kg·m² et $C \approx 13{,}0$ N·m ; oublier $m \, d^2$ donnerait 7,95 N·m, beaucoup trop peu.

:::

```python run
from math import pi

PLATE_MASS = 40           # en kg
PLATE_RADIUS = 0.25       # en m
PART_MASS = 5             # masse d'une pièce, en kg
PART_RADIUS = 0.04        # rayon d'une pièce, en m
PART_DISTANCE = 0.2       # distance entre l'axe d'une pièce et celui du plateau, en m
PART_COUNT = 4
TARGET_RPM = 30
RAMP_TIME = 0.5           # durée de la montée, en s
SECONDS_PER_MINUTE = 60


def fr(value, digits=3):
    return f"{value:.{digits}f}".replace(".", ",")


plate_inertia = 0.5 * PLATE_MASS * PLATE_RADIUS ** 2
part_own_inertia = 0.5 * PART_MASS * PART_RADIUS ** 2
part_inertia = part_own_inertia + PART_MASS * PART_DISTANCE ** 2      # théorème de Huygens
total_inertia = plate_inertia + PART_COUNT * part_inertia
angular_acceleration = 2 * pi * TARGET_RPM / SECONDS_PER_MINUTE / RAMP_TIME
torque = total_inertia * angular_acceleration
wrong_torque = (plate_inertia + PART_COUNT * part_own_inertia) * angular_acceleration
print(f"J plateau = {fr(plate_inertia)} ; J pièce = {fr(part_inertia)} ; J total = {fr(total_inertia)} kg·m²")
print(f"accélération angulaire = {fr(angular_acceleration)} rad/s² ; C = {fr(torque, 2)} N·m")
print(f"sans Huygens : C = {fr(wrong_torque, 2)} N·m, {fr(100 * (1 - wrong_torque / torque), 0)} % en dessous")
```

![Exercice 4 : plateau tournant, disque plein, de 40 kg et de rayon 0,25 m, portant quatre pièces de 5 kg et de rayon 0,04 m à 0,2 m de l'axe ; J plateau = 1,25 kg·m², J pièce = 0,004 + 5 × 0,2² = 0,204 kg·m², J total = 2,066 kg·m², C ≈ 13,0 N·m](img/dyn-plateau.svg)

**Sur le schéma.**

- **Disque gris.** Le plateau apporte 1,25 kg·m², soit 60 % du total.
- **Pièces orange.** Petites, elles pèsent peu sur leur propre axe, 0,004 kg·m² chacune, mais 0,204 kg·m² à 0,2 m de l'axe du plateau.
- **Interprétation.** Ce qui compte n'est pas la taille des pièces, mais leur distance à l'axe, au carré.

## Exercice 5 — L'arrêt d'un volant par un frein

**Difficulté : 4/5**

**Énoncé.** Un volant d'inertie de moment d'inertie 0,5 kg·m² tourne à 1500 tr/min. On coupe le moteur et un frein lui applique un couple constant de 8 N·m ; on néglige les autres frottements.

1. Calculer la décélération angulaire et la durée du freinage.
2. Combien de tours le volant fait-il avant de s'arrêter ?
3. Calculer l'énergie que le frein doit dissiper, de deux façons : par l'énergie cinétique, puis par le travail du couple de freinage.
4. Quelle puissance moyenne le frein doit-il évacuer ?

**Solution**

1. **Décélération.** $\ddot{\theta} = -8 / 0{,}5 = -16$ rad/s² ; avec $\omega_0 \approx 157{,}1$ rad/s, l'arrêt survient après $157{,}1 / 16 \approx 9{,}82$ s.
2. **Tours.** $\theta = 0{,}5 \times 157{,}1 \times 9{,}82 \approx 771$ rad, soit environ 122,7 tours.
3. **Énergie.** $E_c = 0{,}5 \times 0{,}5 \times 157{,}1^2 \approx 6169$ J ; le travail du frein vaut $8 \times 771 \approx 6169$ J. Les deux calculs concordent.
4. **Puissance.** $6169 / 9{,}82 \approx 628$ W en moyenne, transformés en chaleur dans le frein.

::: demonstration

**Données.** $J = 0{,}5$ kg·m² ; $N_0 = 1500$ tr/min ; couple de freinage $C_f = 8$ N·m, constant ; arrêt complet.

**On cherche.** La durée et l'angle du freinage, l'énergie dissipée et la puissance moyenne.

**Raisonnement.** Démonstration directe : le théorème du moment dynamique donne une décélération constante ; on intègre comme pour un mouvement uniformément décéléré, puis on contrôle par un bilan d'énergie.

**Étape 1, décélération.** Le couple de freinage s'oppose à la rotation : $-C_f = J \, \ddot{\theta}$, donc :

$$\ddot{\theta} = -\frac{C_f}{J} = -\frac{8}{0{,}5} = -16 \text{ rad/s}^2$$

**Étape 2, durée.** $\omega(t) = \omega_0 + \ddot{\theta} \, t$ s'annule pour $t_f = \omega_0 / 16$ :

$$\omega_0 = \frac{2 \pi \times 1500}{60} \approx 157{,}1 \text{ rad/s} \qquad t_f \approx \frac{157{,}1}{16} \approx 9{,}82 \text{ s}$$

**Étape 3, angle.** L'aire sous la droite $\omega(t)$ est un triangle :

$$\theta = 0{,}5 \times \omega_0 \, t_f \approx 0{,}5 \times 157{,}1 \times 9{,}82 \approx 771 \text{ rad} \qquad \frac{771}{2 \pi} \approx 122{,}7 \text{ tours}$$

**Étape 4, énergie.** L'énergie cinétique du départ et le travail du frein :

$$E_c = 0{,}5 \times J \, \omega_0^2 \approx 0{,}5 \times 0{,}5 \times 157{,}1^2 \approx 6169 \text{ J} \qquad W = C_f \, \theta \approx 8 \times 771 \approx 6169 \text{ J}$$

**Étape 5, puissance moyenne.**

$$P_{moy} = \frac{E_c}{t_f} \approx \frac{6169}{9{,}82} \approx 628 \text{ W}$$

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
print(f"accélération angulaire = {fr(deceleration, 0)} rad/s² ; arrêt en {fr(stop_time)} s")
print(f"angle = {fr(angle, 0)} rad, soit {fr(angle / (2 * pi), 1)} tours")
print(f"Ec = {fr(kinetic_energy, 0)} J ; travail du frein = {fr(brake_work, 0)} J")
print(f"puissance moyenne = {fr(kinetic_energy / stop_time, 0)} W")
```

![Exercice 5 : freinage du volant, vitesse angulaire qui décroît en ligne droite de ≈ 157,1 rad/s à 0 en ≈ 9,82 s, sous 8 N·m ; l'aire du triangle vaut ≈ 771 rad, soit 122,7 tours ; énergie dissipée ≈ 6169 J](img/dyn-frein.svg)

**Sur le graphe.**

- **Droite bleue.** La vitesse angulaire baisse de 16 rad/s chaque seconde, jusqu'à l'arrêt à 9,82 s.
- **Aire orange.** Le triangle vaut l'angle parcouru, 771 rad ; multiplié par 8 N·m, il redonne les 6169 J dissipés.
- **Interprétation.** Pour arrêter deux fois plus vite, il faudrait un couple double, et le frein évacuerait deux fois plus de puissance.

## Exercice 6 — Le démarrage d'une broche de tour

**Difficulté : 4/5**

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

## Exercice 7 — Choisir la forme d'un volant de presse (exercice pivot : stocker l'énergie)

**Difficulté : 5/5**

**Énoncé.** Une petite presse puise l'énergie de chaque frappe dans un volant en acier ($\rho = 7850$ kg/m³) qui tourne à 600 tr/min. Le volant doit stocker au moins 1,6 kJ et atteindre sa vitesse en 3 s au plus, avec un moteur de couple constant 20 N·m ; on néglige les frottements. Deux volants de même masse, de rayon extérieur 0,2 m, sont proposés :

- **A** : une couronne épaisse, de rayon intérieur 0,1 m et d'épaisseur 0,05 m ;
- **B** : un disque plein, de même masse que A.

![Exercice 7 : volant A, couronne épaisse en acier de rayons 0,1 m et 0,2 m, épaisseur 0,05 m ; volant B, disque plein, de même masse et de rayon 0,2 m ; un anneau élémentaire de rayon r et de largeur dr sert au calcul du moment d'inertie](img/dyn-volants.svg)

**Rappel.** [Une intégrale se calcule avec une primitive](../../mathematiques/fil-1-linearite/integrales.md) : une primitive de $r \mapsto r^3$ est $r \mapsto r^4 / 4$, et $\int_a^b r^3 \, \mathrm{d}r = (b^4 - a^4) / 4$.

**Rappel.** [L'identité remarquable](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) $a^2 - b^2 = (a - b)(a + b)$ s'applique aussi à $a^4 - b^4 = (a^2 - b^2)(a^2 + b^2)$.

1. Calculer la masse du volant A.
2. Un anneau de rayon $r$ et de largeur $\mathrm{d}r$ a pour masse $\mathrm{d}m = \rho \, 2 \pi r \, e \, \mathrm{d}r$. Avec $J = \int r^2 \, \mathrm{d}m$, montrer que $J_A = 0{,}5 \, m \, (R_1^2 + R_2^2)$, puis calculer $J_A$.
3. Calculer $J_B$, puis l'énergie stockée par chaque volant à 600 tr/min.
4. Calculer la durée de mise en vitesse de chaque volant. Choisir le volant.

**Solution**

1. **Masse.** $m = \rho \, \pi \, (R_2^2 - R_1^2) \, e \approx 7850 \times \pi \times 0{,}03 \times 0{,}05 \approx 37{,}0$ kg.
2. **Moment d'inertie de A.** $J_A = \pi \rho e \, (R_2^4 - R_1^4) / 2$, qui se factorise en $0{,}5 \, m \, (R_1^2 + R_2^2) \approx 0{,}5 \times 37{,}0 \times 0{,}05 \approx 0{,}925$ kg·m².
3. **Énergies.** $J_B = 0{,}5 \times 37{,}0 \times 0{,}2^2 \approx 0{,}740$ kg·m². À $\omega \approx 62{,}8$ rad/s : $E_A \approx 1825$ J et $E_B \approx 1460$ J.
4. **Mise en vitesse.** $t = J \, \omega / C$ : $t_A \approx 2{,}91$ s et $t_B \approx 2{,}32$ s. Les deux tiennent les 3 s, mais seul A stocke plus de 1,6 kJ.

**Décision : choisir la couronne A ; à masse égale, elle stocke 1,83 kJ, 14 % au-dessus du besoin, et atteint 600 tr/min en 2,91 s, alors que le disque plein B plafonne à 1,46 kJ.**

::: demonstration

**Données.** $\rho = 7850$ kg/m³ ; $R_1 = 0{,}1$ m ; $R_2 = 0{,}2$ m ; $e = 0{,}05$ m ; $N = 600$ tr/min ; $C = 20$ N·m ; besoins : 1,6 kJ au moins, 3 s au plus.

**On cherche.** Les moments d'inertie des deux volants, leur énergie stockée et leur durée de mise en vitesse.

**Raisonnement.** Démonstration directe : on découpe la couronne en anneaux minces, on somme leurs contributions par une intégrale, puis on compare les deux volants avec $E_c = 0{,}5 \times J \, \omega^2$ et $C = J \, \ddot{\theta}$.

**Étape 1, masse.** Volume d'une couronne : aire du disque extérieur moins celle du trou, fois l'épaisseur :

$$m = \rho \, \pi \, (R_2^2 - R_1^2) \, e = 7850 \times \pi \times (0{,}04 - 0{,}01) \times 0{,}05 \approx 37{,}0 \text{ kg}$$

**Étape 2, intégrale.** Chaque anneau est à la distance $r$ de l'axe :

$$J_A = \int_{R_1}^{R_2} r^2 \, \rho \, 2 \pi r \, e \, \mathrm{d}r = 2 \pi \rho e \int_{R_1}^{R_2} r^3 \, \mathrm{d}r = \frac{\pi \rho e}{2} \, (R_2^4 - R_1^4)$$

**Étape 3, factorisation.** Avec $R_2^4 - R_1^4 = (R_2^2 - R_1^2)(R_2^2 + R_1^2)$, on reconnaît la masse $m = \rho \, \pi \, (R_2^2 - R_1^2) \, e$ :

$$J_A = \frac{1}{2} \, m \, (R_1^2 + R_2^2) \approx 0{,}5 \times 37{,}0 \times 0{,}05 \approx 0{,}925 \text{ kg·m}^2$$

**Étape 4, disque plein.**

$$J_B = \frac{1}{2} \, m \, R_2^2 \approx 0{,}5 \times 37{,}0 \times 0{,}04 \approx 0{,}740 \text{ kg·m}^2$$

**Étape 5, énergies.** $\omega = 2 \pi \times 600 / 60 \approx 62{,}83$ rad/s :

$$E_A = 0{,}5 \times J_A \, \omega^2 \approx 1825 \text{ J} \qquad E_B = 0{,}5 \times J_B \, \omega^2 \approx 1460 \text{ J}$$

**Étape 6, mise en vitesse.** Sous couple constant, partant du repos, $\omega = (C / J) \, t$ :

$$t_A = \frac{J_A \, \omega}{C} \approx \frac{0{,}925 \times 62{,}83}{20} \approx 2{,}91 \text{ s} \qquad t_B = \frac{J_B \, \omega}{C} \approx 2{,}32 \text{ s}$$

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
print(f"m = {fr(mass, 2)} kg ; J_A = {fr(inertia_a)} kg·m² "
      f"(formule : {fr(0.5 * mass * (INNER_RADIUS ** 2 + OUTER_RADIUS ** 2))}) ; J_B = {fr(inertia_b)} kg·m²")
for name, inertia in (("A", inertia_a), ("B", inertia_b)):
    energy = 0.5 * inertia * omega ** 2
    ramp_time = inertia * omega / MOTOR_TORQUE
    ok = energy >= ENERGY_NEEDED and ramp_time <= MAX_RAMP_TIME
    print(f"volant {name} : Ec = {fr(energy, 0)} J ; montée en {fr(ramp_time, 2)} s : "
          f"{'convient' if ok else 'ne convient pas'}")
```

![Exercice 7 : énergie stockée en fonction de la fréquence de rotation, Ec = 0,5 J ω², pour la couronne A (J ≈ 0,925 kg·m²) et le disque plein B (J ≈ 0,740 kg·m²) ; à 600 tr/min, A stocke ≈ 1825 J et B ≈ 1460 J ; besoin de 1600 J](img/dyn-volants-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** L'énergie de la couronne A croît comme le carré de la vitesse ; à 600 tr/min, elle vaut 1825 J.
- **Courbe violette.** Le disque plein B, de même masse, reste en dessous : 1460 J à 600 tr/min.
- **Droite rouge.** C'est le besoin, 1600 J : seule la courbe bleue la dépasse à 600 tr/min.
- **Interprétation.** À masse égale, placer la matière loin de l'axe augmente le moment d'inertie : c'est pourquoi les volants ont une jante épaisse et un moyeu évidé.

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
| Calculer une durée de démarrage | $\ddot{\theta} = C / J$, puis $t = \omega / \ddot{\theta}$ | Exercice 1 |
| Évaluer un effort de freinage | $F = m \, \Gamma$, à comparer au poids | Exercice 2 |
| Juger un balourd | $F = m \, r \, \omega^2$ | Exercice 3 |
| Ajouter des pièces décalées de l'axe | Huygens, $J_\Delta = J_G + m \, d^2$ | Exercice 4 |
| Dimensionner un frein | $E_c = C_f \, \theta$, puissance $E_c / t$ | Exercice 5 |
| Choisir un moteur de broche | $C = J \, \ddot{\theta}$, puis $P = C \, \omega$ | Exercice 6 |
| Choisir la forme d'un volant | $J = \int r^2 \, \mathrm{d}m$, puis $E_c = \tfrac{1}{2} J \omega^2$ | Exercice 7 |

# Ressources et liens

- [Vidéos : principe fondamental de la dynamique, solide en rotation (YouTube)](https://www.youtube.com/results?search_query=principe+fondamental+de+la+dynamique+solide+rotation+axe+fixe)
- [Vidéos : moment d'inertie et théorème de Huygens (YouTube)](https://www.youtube.com/results?search_query=moment+d%27inertie+th%C3%A9or%C3%A8me+de+Huygens)
- [Vidéos : équilibrage d'un rotor et balourd (YouTube)](https://www.youtube.com/results?search_query=%C3%A9quilibrage+rotor+balourd)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
