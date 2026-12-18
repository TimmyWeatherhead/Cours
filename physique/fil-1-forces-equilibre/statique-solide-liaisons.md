---
id: Timmy-PHY-FOR-SSOL-001
titre: Statique du solide (F113) : liaisons, PFS et hyperstatisme
niveau: avance
classe: BAC+1
tags: [but-gmp, F113, statique, PFS, torseur, liaison, moment, hyperstatisme, mise en position]
ordre: 5
resume: On isole un solide, on modélise chaque liaison par ses inconnues statiques, puis on écrit le principe fondamental de la statique en résultante et en moment. Le degré d'hyperstatisme h = r − 3p + m dit si le montage se calcule par la statique seule.
---

> **Fil rouge 1 (forces & équilibre)** · **Vient de** : [frottement et adhérence](frottement-adherence.md) (Tle), [lois de Newton et équilibre](lois-newton-equilibre.md) (1ère) · outil maths : [torseurs et statique](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) (produit vectoriel, transport des moments), [algèbre linéaire](../../mathematiques/fil-2-geometrie-vecteurs/algebre-lineaire.md) (systèmes d'équations) · **Sert à** : RDM, dimensionnement des montages d'usinage, dynamique du solide

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R1.01 « Mécanique » : force et moment, modélisation des liaisons, torseurs, principe fondamental de la statique

# Ce que la notion représente

## Du point matériel au solide

<!-- zone-niveau solide-tourne : Première → BAC+1 -->
::: niveau Première
En Seconde et en Première, une action mécanique se modélise par une **force**, représentée par un vecteur : une norme en newtons (N), une direction et un sens. L'objet étudié est réduit à un **point matériel** : s'il reste immobile, la somme des vecteurs forces qu'il subit est le vecteur nul (principe d'inertie, vu en Seconde).

Un vrai solide, lui, peut aussi **tourner**. Une clé posée sur un écrou reçoit deux forces de même valeur et de sens opposés, mais qui ne sont pas portées par la même droite : leur somme est le vecteur nul, et pourtant la clé tourne.

Il faut donc une deuxième grandeur, qui mesure l'effet de rotation d'une force autour d'un point. Elle vaut la valeur de la force multipliée par le **bras de levier** $d$, la distance entre ce point et la droite qui porte la force. Une force de 200 N dont la droite passe à 0,15 m du point donne $200 \times 0{,}15 = 30$ N·m. Cette grandeur s'appelle le **moment** de la force : elle n'est pas au programme de physique-chimie de Première ; on la définit en terminale STI2D, puis après le bac. La somme des forces s'appelle la **résultante** $\vec{R}$, un mot du programme de première STI2D.

Après le bac, la résultante et le moment calculé en un point $A$, écrits ensemble, forment le **torseur de l'action mécanique** :
:::

::: niveau Terminale
En Terminale, le système étudié est modélisé par un **point matériel**, son centre de masse : la deuxième loi de Newton relie la somme des forces à l'accélération, et un système immobile dans un référentiel galiléen subit des forces dont la somme est le vecteur nul. Un solide réel peut aussi **tourner**.

Une clé posée sur un écrou reçoit deux forces opposées, de même valeur, mais portées par deux droites parallèles décalées : leur somme est nulle, et pourtant la clé tourne. La deuxième loi de Newton ne voit pas cette rotation.

Pour décrire complètement une action mécanique sur un solide, il faut donc deux grandeurs : la **résultante** $\vec{R}$, somme des forces, qui tend à le translater, et le **moment** en un point $A$, qui tend à le faire tourner autour de ce point. Dans un problème plan, le moment vaut la force multipliée par le **bras de levier** $d$, distance de $A$ à la droite d'action : 200 N à 0,15 m de $A$ donnent $200 \times 0{,}15 = 30$ N·m. Le moment d'une force est au programme de terminale STI2D, pas à celui de la spécialité physique-chimie de la voie générale ; après le bac, il devient un vecteur $\vec{M}_A$.

Après le bac, ces deux vecteurs, écrits ensemble au point $A$, forment le **torseur de l'action mécanique** :
:::

::: niveau BAC+1
Jusqu'en Terminale, on a raisonné sur des objets assimilés à des points : il suffisait que la somme des forces soit nulle. Un solide réel peut aussi **tourner**.

Une clé posée sur un écrou, soumise à deux forces opposées de même valeur mais décalées, a une résultante nulle et pourtant elle tourne.

Pour décrire complètement une action mécanique sur un solide, il faut donc deux grandeurs : la **résultante** $\vec{R}$, qui tend à le translater, et le **moment** $\vec{M}_A$ en un point $A$, qui tend à le faire tourner autour de ce point.

Le couple formé de ces deux vecteurs s'appelle le **torseur de l'action mécanique**, écrit au point $A$ :
:::

$$\left\{\mathcal{T}_{1 \to 2}\right\} = \left\{ \begin{array}{c} \vec{R}_{1 \to 2} \\ \vec{M}_{A,\,1 \to 2} \end{array} \right\}_A$$

La résultante est la même en tout point ; le moment, lui, dépend du point où on l'écrit. Le cours de mathématiques sur les [torseurs](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) détaille les propriétés de cet outil.

On s'en sert ici en **modélisation plane**, où les forces sont dans le plan $(x, y)$ et les moments portés par $\vec{z}$ : chaque torseur se réduit alors à trois nombres, $X$, $Y$ et $M$.

::: facile
Un vrai solide peut avancer et tourner.
La **résultante** fait avancer le solide.
Le **moment** fait tourner le solide.
On regroupe les 2 dans un **torseur**.
:::

## Les liaisons et leurs inconnues statiques

<!-- zone-niveau liaisons-inconnues : Première → BAC+1 -->
::: niveau Première
Une poutre posée sur deux supports reçoit de chacun une force de contact : c'est la « force exercée par un support » vue en Seconde. On sait souvent dans quelle direction elle agit, mais pas quelle est sa valeur : c'est une **inconnue** du problème. Dans l'exercice 3, une poutre de 1 m porte 1200 N à 0,3 m du support $A$ ; les deux inconnues sont les forces des supports, et le calcul donne 840 N en $A$ et 360 N en $B$.

Après le bac, chaque contact entre deux pièces s'appelle une **liaison**, et chaque inconnue une **inconnue statique**. Une liaison empêche certains mouvements ; pour chaque mouvement empêché, elle exerce une force ou un effet de rotation dont on ne connaît pas la valeur. Dans le plan, une pièce peut faire trois mouvements : glisser selon l'axe $x$, glisser selon l'axe $y$, tourner. D'où quatre cas courants :

- l'**appui ponctuel** (une pièce simplement posée) empêche seulement de glisser selon $y$ : une inconnue, la force $Y$ ;
- la **pivot** (une charnière) empêche les deux glissements et laisse tourner : deux inconnues, les forces $X$ et $Y$ ;
- la **glissière** (un tiroir, selon $x$) empêche de glisser selon $y$ et de tourner : deux inconnues, la force $Y$ et l'effet de rotation $M$ ;
- l'**encastrement** (une pièce soudée) empêche tout mouvement : trois inconnues, $X$, $Y$ et $M$.
:::

::: niveau Terminale
Un support exerce sur une pièce une force de contact dont on connaît souvent la direction, mais pas la valeur : c'est une **inconnue** du problème. Dans un repère du plan, une force inconnue a deux coordonnées, $X$ selon $x$ et $Y$ selon $y$. Dans l'exercice 3, une poutre de 1 m porte 1200 N à 0,3 m du support $A$ : les forces des supports sont inconnues, et le calcul donne 840 N en $A$ et 360 N en $B$.

Après le bac, deux pièces en contact forment une **liaison**. Une liaison parfaite (sans frottement, sans jeu) transmet exactement les actions qui s'opposent aux mouvements qu'elle interdit : à chaque mouvement interdit correspond une **inconnue statique**, une force ou un moment. Dans le plan, un solide a trois mouvements possibles, deux translations et une rotation, d'où les cas courants :

- l'**appui ponctuel** de normale $\vec{y}$ interdit seulement la translation selon $\vec{y}$ : une inconnue, $Y$ ;
- la **pivot** d'axe $(O, \vec{z})$, une charnière, interdit les deux translations : deux inconnues, $X$ et $Y$, et un moment nul en $O$ ;
- la **glissière** d'axe $\vec{x}$ interdit la translation selon $\vec{y}$ et la rotation : deux inconnues, la force $Y$ et le moment $M$ ;
- l'**encastrement** interdit tout mouvement : trois inconnues, $X$, $Y$ et $M$.
:::

::: niveau BAC+1
Deux pièces en contact forment une **liaison**. Une liaison parfaite (sans frottement, sans jeu) transmet exactement les actions qui s'opposent aux mouvements qu'elle interdit : à chaque mouvement interdit correspond une **inconnue statique**. Dans le plan, un solide a trois mobilités, deux translations et une rotation, d'où les cas courants :

- l'**appui ponctuel** (ou appui simple) de normale $\vec{y}$ interdit seulement la translation selon $\vec{y}$ : une inconnue, $Y$ ;
- la **pivot** d'axe $(O, \vec{z})$ interdit les deux translations : deux inconnues, $X$ et $Y$, et un moment nul en $O$ ;
- la **glissière** d'axe $\vec{x}$ interdit la translation selon $\vec{y}$ et la rotation : deux inconnues, $Y$ et $M$ ;
- l'**encastrement** interdit tout mouvement : trois inconnues, $X$, $Y$ et $M$.
:::

![Les quatre liaisons planes courantes : appui ponctuel (Y), pivot (X, Y), glissière d'axe x (Y, M), encastrement (X, Y, M), avec le mouvement que chacune laisse libre](img/stq-liaisons.svg)

::: facile
2 pièces en contact forment une **liaison**.
Une liaison bloque certains mouvements.
Pour chaque mouvement bloqué, il y a 1 force ou 1 moment inconnu.
L'**encastrement** bloque tout : 3 inconnues.
:::

## Isoler, faire le bilan, appliquer le PFS

La démarche est toujours la même, et elle se rédige toujours dans le même ordre :

```mermaid
flowchart TB
    I["Isoler un solide"] --> B["Bilan des actions<br/>extérieures (BAME)"]
    B --> T["Un torseur<br/>par action"]
    T --> P["PFS : résultante<br/>et moments nuls"]
    P --> R["Résoudre :<br/>3 équations en plan"]
```

<!-- zone-niveau pfs-equilibre : Première → BAC+1 -->
::: niveau Première
En Seconde, le principe d'inertie dit qu'un objet immobile subit des forces dont la somme est le vecteur nul. En Première, la somme des forces est reliée à la variation du vecteur vitesse : si la vitesse ne change pas, cette somme est nulle. Pour un solide, cela ne suffit pas : il ne doit pas non plus tourner, donc les effets de rotation doivent aussi se compenser, calculés autour d'un même point.

Prenons le bras de grue de l'exemple travaillé, autour de sa charnière $O$. Le vérin pousse vers le haut avec 7500 N à 0,4 m de $O$ : effet $0{,}4 \times 7500 = 3000$ N·m dans un sens. La charge tire vers le bas avec 2000 N à 1,5 m : effet $1{,}5 \times 2000 = 3000$ N·m dans l'autre sens. Les deux effets se compensent : le bras ne tourne pas. Les forces se compensent aussi : 7500 N vers le haut, $2000 + 5500 = 7500$ N vers le bas (la charge et la charnière).

Après le bac, ces deux conditions réunies s'appellent le **principe fondamental de la statique** (PFS). Dans le plan, il donne trois équations : deux pour les forces (selon $x$ et selon $y$), une pour les effets de rotation.
:::

::: niveau Terminale
En Terminale, la deuxième loi de Newton s'écrit $\sum \vec{F} = m\,\vec{a}$ dans un référentiel galiléen : un système immobile a une accélération nulle, donc $\sum \vec{F} = \vec{0}$. Cette loi décrit le mouvement du centre de masse ; pour qu'un solide ne tourne pas, il faut en plus que la somme des moments, **calculés au même point**, soit nulle.

Sur le bras de grue de l'exemple travaillé, autour de la pivot $O$ : le vérin (7500 N à 0,4 m) donne $0{,}4 \times 7500 = 3000$ N·m dans un sens, la charge (2000 N à 1,5 m) donne $1{,}5 \times 2000 = 3000$ N·m dans l'autre. Les moments se compensent, et les forces aussi : $7500 - 2000 - 5500 = 0$.

Après le bac, ces deux conditions forment le **principe fondamental de la statique** (PFS). En plan, il fournit trois équations scalaires : deux en résultante (sur $x$ et sur $y$), une en moment. Le moment d'une force est au programme de terminale STI2D ; le PFS est vu après le bac.
:::

::: niveau BAC+1
Le **principe fondamental de la statique** (PFS) affirme qu'un solide en équilibre dans un référentiel galiléen est soumis à un ensemble d'actions extérieures dont le torseur somme est nul.

La somme des résultantes est nulle, **et** la somme des moments en un point quelconque est nulle. En plan, cela fournit trois équations scalaires : deux en résultante, une en moment.
:::

::: facile
On isole la pièce.
On fait la liste des actions extérieures.
On applique le **principe fondamental de la statique**.
La somme des forces vaut 0.
La somme des moments vaut 0.
On obtient 3 équations.
:::

## Isostatique ou hyperstatique

<!-- zone-niveau hyperstatique : Première → BAC+1 -->
::: niveau Première
Trois équations ne permettent de trouver que trois inconnues. La poutre de l'exercice 3, posée sur deux supports, en a trois : deux pour la charnière en $A$, une pour l'appui en $B$. Les trois équations les donnent toutes : 0 N horizontalement en $A$, 840 N en $A$ et 360 N en $B$ verticalement.

Ajoutons un troisième support sous la poutre : quatre inconnues, mais toujours trois équations. Plusieurs façons de partager les 1200 N entre les trois supports vérifient alors toutes les équations ; le vrai partage dépend de la façon dont la poutre fléchit et de la hauteur exacte des supports. Après le bac, on dit que le montage est **hyperstatique**, et c'est la résistance des matériaux (RDM) qui permet de conclure. L'excédent d'inconnues s'appelle le **degré d'hyperstatisme** ; il se calcule par la formule :
:::

::: niveau Terminale
Trois équations ne permettent de trouver que trois inconnues. La poutre de l'exercice 3 sur une pivot et un appui en a trois, $X_A$, $Y_A$ et $Y_B$ : on trouve $X_A = 0$, $Y_A = 840$ N et $Y_B = 360$ N.

Avec un troisième appui, il y a quatre inconnues pour trois équations : une infinité de partages des 1200 N vérifient les équations, et la statique seule ne peut pas choisir. Le montage est alors **hyperstatique** (un mot vu après le bac) : il faudra faire intervenir les déformations de la poutre, objet de la résistance des matériaux (RDM). Le **degré d'hyperstatisme** compte l'excédent d'inconnues :
:::

::: niveau BAC+1
Trois équations ne permettent de trouver que trois inconnues. Si le montage en comporte davantage, la statique seule ne suffit plus : le système est **hyperstatique**, et il faudra faire intervenir les déformations (c'est l'objet de la RDM). Le **degré d'hyperstatisme** compte l'excédent d'inconnues :
:::

$$h = r - 3p + m$$

où $r$ est le nombre total d'inconnues statiques des liaisons, $p$ le nombre de pièces isolables (hors bâti) et $m$ le nombre de mobilités du mécanisme. Pour $h = 0$, le montage est **isostatique** : toutes les actions se calculent.

C'est aussi l'idée de la **mise en position isostatique** d'une pièce à usiner, en trois dimensions cette fois : trois appuis sur la face principale, deux sur la face secondaire et un sur la face tertiaire, soit six points pour six mobilités.

> **À retenir** : on isole le solide, on remplace chaque liaison par ses inconnues statiques, puis on écrit le PFS (somme des forces nulle et somme des moments nulle). En plan, il donne trois équations : le calcul est possible si h = r − 3p + m vaut 0.

::: facile
On a 3 équations.
On peut donc trouver 3 inconnues.
On a juste 3 inconnues : le montage est **isostatique**.
On a plus de 3 inconnues : il est **hyperstatique**.
Pour trouver les forces, il faut aussi étudier la déformation de la pièce.
:::

# Les formules

## Moment d'une force en un point

Le moment en $O$ d'une force $\vec{F}$ appliquée en $A$ est le produit vectoriel :

$$\vec{M}_O(\vec{F}) = \overrightarrow{OA} \wedge \vec{F}$$

En plan, il est porté par $\vec{z}$ et sa valeur algébrique se calcule avec le **bras de levier** $d$, distance de $O$ à la ligne d'action de la force :

$$M_O = \pm F \times d$$

avec le signe $+$ si la force fait tourner dans le sens trigonométrique autour de $O$, et le signe $-$ dans le sens horaire.

**Ce que cela représente.**

- **Données.** Une force de 200 N dont la ligne d'action passe à 0,15 m du point $O$, et qui tend à faire tourner dans le sens horaire.
- **Méthode.** Le moment vaut la force fois le bras de levier $d$, compté négatif en sens horaire : $M_O = -F \times d$.
- **Résultat.** $M_O = -200 \times 0{,}15 = -30$ N·m.
- **Interprétation.** Le moment mesure l'aptitude d'une force à faire tourner le solide : il est nul si la ligne d'action passe par le point.

![Bras de levier : F = 200 N verticale en A, ligne d'action à d = 0,15 m de O, rotation dans le sens horaire, M_O = − 30 N·m](img/stq-moment.svg)

## Transport du moment

Connaissant le moment en $A$, on obtient le moment en tout autre point $B$ par la relation de transport (dite aussi « formule de Varignon » ou relation BABAR) :

$$\vec{M}_B = \vec{M}_A + \overrightarrow{BA} \wedge \vec{R}$$

En plan, avec $\vec{R} = (R_x ; R_y)$, la composante sur $\vec{z}$ s'écrit :

$$M_B = M_A + (x_A - x_B)\,R_y - (y_A - y_B)\,R_x$$

**Ce que cela représente.**

- **Données.** Un solide soumis à plusieurs actions, dont certaines sont inconnues.
- **Méthode.** On écrit $\sum M_A = 0$ en un point $A$ situé sur la ligne d'action d'une inconnue.
- **Résultat.** Le bras de levier de cette inconnue en $A$ est nul : $M_A = F \times 0 = 0$, elle disparaît de l'équation.
- **Interprétation.** C'est la principale astuce de résolution d'un PFS : on ne choisit pas ce point au hasard.

## Le principe fondamental de la statique en plan

$$\sum \vec{F}_{\text{ext}} = \vec{0} \quad \text{et} \quad \sum M_{A}(\vec{F}_{\text{ext}}) = 0$$

soit, en projection :

$$\sum X = 0 \qquad \sum Y = 0 \qquad \sum M_A = 0$$

**Ce que cela représente.**

- **Données.** Les composantes $X$, $Y$ et le moment $M$ de chaque action extérieure.
- **Résultat.** $\sum X = 0$ et $\sum Y = 0$ : le solide ne se translate pas ; $\sum M_A = 0$ : il ne tourne pas.
- **Interprétation.** Le point $A$ est libre : on le choisit là où passent le plus d'inconnues.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\vec{R}$ | résultante d'une action mécanique, en N | effort d'un vérin sur un bras |
| $M_A$ | moment en $A$, en N·m | couple exercé par une clé de serrage |
| $d$ | bras de levier, en m | distance entre l'axe d'une pivot et la charge |
| $X, Y, M$ | inconnues statiques d'une liaison plane | réaction d'une pivot : $X$ et $Y$ |
| $r$ | nombre total d'inconnues statiques | 3 pour une pivot et un appui |
| $p$ | nombre de pièces isolées (hors bâti) | 1 pour une poutre seule |
| $m$ | nombre de mobilités | 0 pour une structure immobile |
| $h$ | degré d'hyperstatisme | 0 : isostatique ; 1 : un appui en trop |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    N["Forces, poids,<br/>équilibre (3ème)"] --> I["Principe d'inertie<br/>(2nde)"]
    I --> L["Lois de Newton<br/>(1ère)"]
    L --> F["Frottement<br/>(Tle)"]
    F --> S["Statique du solide<br/>(BUT)"]
    S --> R["RDM et<br/>dimensionnement"]
```

Ce cours termine le fil 1. Depuis la 3ème, on écrivait « les forces se compensent » ; au BUT, on ajoute la seconde moitié de l'équilibre, **les moments se compensent**, et l'on remplace les supports par des liaisons normalisées.

Les outils mathématiques sont ceux du cours sur les [torseurs](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) (produit vectoriel, transport) et de l'[algèbre linéaire](../../mathematiques/fil-2-geometrie-vecteurs/algebre-lineaire.md) quand le système d'équations grandit. Le [frottement](frottement-adherence.md) vu en Terminale s'y ajoute dès qu'une liaison n'est plus parfaite.

# Exemple travaillé

**Un bras de grue de 1,5 m est articulé en $O$ sur le bâti par une liaison pivot.** Un vérin, perpendiculaire au bras, le pousse en $A$ à 0,4 m de $O$. Une charge de 2000 N est suspendue en $B$, à l'extrémité.

Le bras est horizontal et immobile ; son poids est négligé devant la charge. On cherche l'effort du vérin et l'action de la pivot.

**Étape 1, isoler le solide.** On isole le bras. Les actions extérieures sont exercées par le bâti (pivot en $O$), le vérin (en $A$) et la charge (en $B$).

**Étape 2, faire le bilan des actions extérieures.** La pivot en $O$ apporte deux inconnues, $X_O$ et $Y_O$. Le vérin est une bielle (pièce à deux liaisons, non chargée par ailleurs) : son action est dirigée selon son axe, ici verticale, de valeur inconnue $F$.

La charge est connue : 2000 N vers le bas. On a trois inconnues, et le PFS plan donne trois équations : le problème est isostatique.

**Étape 3, écrire l'équation des moments en $O$.** On choisit $O$ parce que les deux inconnues de la pivot y passent : elles disparaissent de l'équation. Avec $a = OA = 0{,}4$ m, $L = OB = 1{,}5$ m et $P = 2000$ N, le vérin fait tourner le bras dans le sens trigonométrique autour de $O$, la charge dans le sens horaire :

$$a\,F - L\,P = 0 \quad \Longrightarrow \quad F = \frac{L\,P}{a} = \frac{1{,}5 \times 2000}{0{,}4} = 7500 \text{ N}$$

**Étape 4, écrire les équations de résultante.** Sur $\vec{x}$, le vérin et la charge sont verticaux, sans composante horizontale : $X_O = 0$. Sur $\vec{y}$ :

$$Y_O + F - P = 0 \quad \Longrightarrow \quad Y_O = P - F = 2000 - 7500 = -5500 \text{ N}$$

Le signe négatif indique que l'action de la pivot est dirigée vers le bas, de valeur 5500 N.

![Bras de grue isolé, échelle 1 cm pour 1000 N : pivot O, vérin en A à 0,4 m (7500 N vers le haut), charge en B à 1,5 m (2000 N vers le bas), réaction de la pivot 5500 N vers le bas](img/stq-graphe-ex.svg)

**Sur le schéma.**

- **Flèche du vérin.** Elle est presque quatre fois plus longue que celle de la charge : un bras de levier de 0,4 m contre 1,5 m multiplie l'effort par $1{,}5 / 0{,}4 = 3{,}75$.
- **Pivot.** Elle est tirée vers le bas : sans elle, le bras basculerait autour de $A$.
- **Interprétation.** C'est la pivot qu'il faut dimensionner en premier, avec l'axe et ses paliers.

# Pièges classiques

> **Piège classique** : oublier le moment dans le PFS. Écrire seulement $\sum \vec{F} = \vec{0}$ donne deux équations pour trois inconnues : on « trouve » alors n'importe quoi. Un solide peut avoir une résultante nulle et tourner ; l'équation des moments est indispensable.

> **Piège n°2** : se tromper de bras de levier. Le bras de levier est la distance du point à la **ligne d'action** de la force, mesurée perpendiculairement à celle-ci, et non la distance au point d'application. Pour une force oblique, on décompose en $F_x$ et $F_y$ et l'on utilise la formule de transport, plus sûre.

> **Piège n°3** : écrire le moment en un point mal choisi. Le PFS est vrai en tout point, mais un point pris au hasard laisse toutes les inconnues dans l'équation des moments. On l'écrit là où passent le plus d'inconnues, souvent le centre d'une pivot.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le couple d'une clé de serrage

**Difficulté : 1/5**

**Énoncé.** Un opérateur serre un écrou avec une clé. Il applique une force de 150 N à 0,25 m du centre $O$ de l'écrou, perpendiculairement au manche, dans le sens horaire.

1. Calculer le moment de la force en $O$.
2. Le même opérateur tire maintenant avec 150 N, mais à 60° du manche. Que devient le moment ?

**Solution**

1. **Force perpendiculaire.** Le bras de levier vaut 0,25 m : $M_O = -150 \times 0{,}25 = -37{,}5$ N·m, négatif car la rotation est horaire.
2. **Force inclinée.** Le bras de levier n'est plus que $d = 0{,}25 \times \sin 60° \approx 0{,}217$ m : $M_O \approx -32{,}5$ N·m.

::: demonstration

**Données.** $F = 150$ N ; $OA = 0{,}25$ m ; rotation horaire ; angle de 90°, puis de 60° avec le manche.

**On cherche.** Le moment $M_O$ dans les deux cas.

**Raisonnement.** Démonstration directe : le moment vaut la force fois le bras de levier, distance de $O$ à la ligne d'action, avec le signe du sens de rotation.

**Étape 1, force perpendiculaire.** La ligne d'action est perpendiculaire au manche, donc $d = OA$ :

$$M_O = -F \times OA = -150 \times 0{,}25 = -37{,}5 \text{ N·m}$$

**Étape 2, force inclinée.** Dans le triangle rectangle formé par $O$, $A$ et le pied de la perpendiculaire à la ligne d'action, $d = OA \sin 60°$ :

$$M_O = -F \times OA \sin 60° \approx -150 \times 0{,}2165 \approx -32{,}5 \text{ N·m}$$

**Conclusion.** Le couple vaut 37,5 N·m quand on tire perpendiculairement, et seulement 32,5 N·m à 60°.

:::

```python run
from math import radians, sin

FORCE_N = 150
ARM_M = 0.25
TILTED_DEG = 60


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


print(f"perpendiculaire : M = {fr(-FORCE_N * ARM_M)} N·m")
print(f"à {TILTED_DEG}° : M = {fr(-FORCE_N * ARM_M * sin(radians(TILTED_DEG)))} N·m")
```

![Exercice 1 : clé de serrage de 0,25 m ; force de 150 N perpendiculaire au manche, bras de levier 0,25 m, moment 37,5 N·m en sens horaire ; à 60° du manche, le bras de levier tombe à 0,217 m et le moment à 32,5 N·m](img/stq-cle.svg)

**Sur le schéma.**

- **À gauche.** La force est perpendiculaire au manche : le bras de levier est le manche entier.
- **À droite.** La force est inclinée : le bras de levier, en pointillés, est la perpendiculaire menée de $O$ à la ligne d'action.
- **Interprétation.** On serre le plus fort en tirant perpendiculairement au manche.

## Exercice 2 — Transport d'un moment

**Difficulté : 2/5**

Une force $\vec{R} = (600 ; 0)$ N est appliquée au point $A(0{,}2 ; 0{,}1)$, les coordonnées étant en mètres.

1. Calculer le moment de $\vec{R}$ en $O(0 ; 0)$.
2. En déduire, par la formule de transport, le moment en $Q(0{,}2 ; 0)$.
3. Calculer le moment en $P(0{,}5 ; 0{,}1)$. Interpréter.

**Solution**

1. En plan, $M_O = x_A\,R_y - y_A\,R_x$ :

   $$M_O = 0{,}2 \times 0 - 0{,}1 \times 600 = -60 \text{ N·m}$$

   La force, horizontale vers la droite, passe au-dessus de $O$ : elle fait tourner dans le sens horaire.

2. Par transport de $O$ vers $Q$, avec $\vec{M}_Q = \vec{M}_O + \overrightarrow{QO} \wedge \vec{R}$ et $\overrightarrow{QO} = (-0{,}2 ; 0)$ :

   $$M_Q = -60 + (-0{,}2) \times 0 - 0 \times 600 = -60 \text{ N·m}$$

   $Q$ est, comme $O$, à 0,1 m sous la ligne d'action : même bras de levier, même moment.

3. $P$ a la même ordonnée que $A$ : il est **sur la ligne d'action** de $\vec{R}$.

   $$M_P = (0{,}2 - 0{,}5) \times 0 - (0{,}1 - 0{,}1) \times 600 = 0$$

   Le moment d'une force est nul en tout point de sa ligne d'action.

::: demonstration

**Données.** $\vec{R} = (600 \,;\, 0)$ N appliquée en $A(0{,}2 \,;\, 0{,}1)$, en mètres ; points $O(0 \,;\, 0)$, $Q(0{,}2 \,;\, 0)$ et $P(0{,}5 \,;\, 0{,}1)$.

**Raisonnement.** Démonstration directe : des coordonnées au moment en chaque point, par l'expression plane du produit vectoriel et la formule de transport.

**Formule utilisée.** Pour une force $\vec{R} = (R_x ; R_y)$ appliquée en $A$, le moment en un point $B$ vaut :

$$M_B = (x_A - x_B)\,R_y - (y_A - y_B)\,R_x$$

**En $O(0 ; 0)$.**

$$M_O = (0{,}2 - 0) \times 0 - (0{,}1 - 0) \times 600 = -60 \text{ N·m}$$

**En $Q(0{,}2 ; 0)$, par transport depuis $O$.**

$$\overrightarrow{QO} \wedge \vec{R} = (x_O - x_Q)\,R_y - (y_O - y_Q)\,R_x = (-0{,}2) \times 0 - 0 \times 600 = 0$$

On reporte dans la formule de transport des moments :

$$M_Q = M_O + 0 = -60 \text{ N·m}$$

**En $P(0{,}5 ; 0{,}1)$.**

$$M_P = (0{,}2 - 0{,}5) \times 0 - (0{,}1 - 0{,}1) \times 600 = 0$$

**Conclusion.** $M_O = M_Q = -60$ N·m et $M_P = 0$ : le moment dépend de la distance du point à la ligne d'action $y = 0{,}1$ (0,1 m pour $O$ et $Q$, 0 pour $P$) et du côté où il se trouve ; $O$ et $Q$, tous deux sous la ligne, ont le même moment.

:::

```python run
def moment_z(point, application_point, force):
    """Moment on z at point of a plane force applied at application_point."""
    x_point, y_point = point
    x_application, y_application = application_point
    force_x, force_y = force
    lever_x = x_application - x_point
    lever_y = y_application - y_point
    return lever_x * force_y - lever_y * force_x + 0.0  # + 0.0 avoids "-0.0"


APPLICATION_POINT_A = (0.2, 0.1)   # m
FORCE_R = (600, 0)                 # N
POINTS = {"O": (0, 0), "Q": (0.2, 0), "P": (0.5, 0.1)}   # m

for name, point in POINTS.items():
    print(f"M_{name} = {moment_z(point, APPLICATION_POINT_A, FORCE_R):.1f} N·m")
```

![Repère en mètres : R = 600 N horizontale en A(0,2 ; 0,1), ligne d'action y = 0,1 ; O et Q à 0,1 m, moment − 60 N·m ; P sur la ligne d'action, moment nul](img/stq-graphe-ex1.svg)

**Sur le graphe.**

- **Ligne orange.** La ligne d'action de la force est la droite $y = 0{,}1$.
- **Flèches violettes.** Elles mesurent la même distance, 0,1 m : $O$ et $Q$ ont le même moment, bien qu'ils soient à des distances différentes de $A$.
- **Point vert.** $P$ est sur la ligne d'action.
- **Interprétation.** La force ne peut pas faire tourner le solide autour de $P$ : son moment en $P$ est nul.

## Exercice 3 — Poutre sur deux appuis, puis sur trois

**Difficulté : 3/5**

Une poutre de 1 m repose en $A$ sur une liaison pivot et en $B$ sur un appui simple. Elle porte une charge verticale de 1200 N à 0,3 m de $A$. Son poids est négligé.

1. Déterminer les actions en $A$ et en $B$.
2. Calculer le degré d'hyperstatisme du montage.
3. On ajoute un troisième appui simple sous la poutre. Que devient $h$ ? Peut-on encore calculer les réactions par la statique ?

**Solution**

1. On isole la poutre. Inconnues : $X_A$, $Y_A$ (pivot) et $Y_B$ (appui). Moments en $A$ :

   $$1 \times Y_B - 0{,}3 \times 1200 = 0 \quad \Longrightarrow \quad Y_B = 360 \text{ N}$$

   Résultante sur $\vec{x}$ : $X_A = 0$. Résultante sur $\vec{y}$ :

   $$Y_A + Y_B - 1200 = 0 \quad \Longrightarrow \quad Y_A = 840 \text{ N}$$

2. $r = 2 + 1 = 3$ inconnues, $p = 1$ pièce, $m = 0$ :

   $$h = 3 - 3 \times 1 + 0 = 0$$

   Le montage est isostatique.

3. Avec un troisième appui, $r = 4$ et $h = 4 - 3 = 1$ : le montage est hyperstatique de degré 1. Les trois équations du PFS ne suffisent plus pour quatre inconnues ; la répartition dépend de la rigidité de la poutre et de la hauteur exacte des appuis.

::: demonstration

**Données.** $L = AB = 1$ m ; charge $F = 1200$ N en $C$, avec $a = AC = 0{,}3$ m.

**Raisonnement.** Démonstration directe : on isole la poutre, puis le PFS en moment et en résultante donne les réactions.

**Système isolé.** La poutre $AB$.

**Bilan des actions extérieures.**

- pivot en $A$ : $(X_A ; Y_A)$, moment nul en $A$ ;
- appui simple en $B$, normale $\vec{y}$ : $(0 ; Y_B)$ ;
- charge en $C$, $AC = 0{,}3$ m : $(0 ; -1200)$.

**PFS, moments en $A$.**

Chaque moment vaut la force multipliée par son bras de levier ; $Y_B$ fait tourner la poutre dans le sens trigonométrique autour de $A$, la charge dans le sens horaire, son moment compte négativement :

$$\sum M_A = 0 \;:\; L \, Y_B - a \, F = 0$$

On ajoute $a \, F$ aux deux membres :

$$L \, Y_B = a \, F$$

On divise les deux membres par $L$ :

$$Y_B = \frac{a \, F}{L}$$

Application numérique :

$$Y_B = \frac{0{,}3 \times 1200}{1} = 360 \text{ N}$$

**PFS, résultante.**

$$\sum X = 0 \;:\; X_A = 0$$

Sur la verticale :

$$\sum Y = 0 \;:\; Y_A + Y_B - F = 0$$

On retranche $Y_B$ et on ajoute $F$ aux deux membres :

$$Y_A = F - Y_B = 1200 - 360 = 840 \text{ N}$$

**Contrôle par les moments en $B$.**

$$\sum M_B = -L\,Y_A + (L - a)\,F = -1 \times 840 + 0{,}7 \times 1200 = -840 + 840 = 0 \;✓$$

**Hyperstatisme.** $h = r - 3p + m$ avec $p = 1$ et $m = 0$ : deux appuis, $r = 3$ et $h = 3 - 3 \times 1 + 0 = 0$ ; trois appuis, $r = 4$ et $h = 4 - 3 \times 1 + 0 = 1$.

**Conclusion.** $Y_A = 840$ N et $Y_B = 360$ N ; avec un troisième appui, le montage devient hyperstatique d'ordre 1.

:::

```python run
BEAM_LENGTH = 1.0     # L = AB, in m
LOAD_POSITION = 0.3   # a = AC, in m
LOAD = 1200           # F, in N
PART_COUNT = 1        # p: the beam alone
MOBILITY_COUNT = 0    # m: the beam does not move
EQUATIONS_PER_PART = 3   # plane PFS: two resultants, one moment

reaction_b = LOAD_POSITION * LOAD / BEAM_LENGTH   # moments at A
reaction_a = LOAD - reaction_b                    # resultant on y
moment_check_b = -BEAM_LENGTH * reaction_a + (BEAM_LENGTH - LOAD_POSITION) * LOAD
print(f"Y_A = {reaction_a:.0f} N ; Y_B = {reaction_b:.0f} N")
print(f"contrôle, moments en B : {moment_check_b:.1f} N·m")

for unknown_count in (3, 4):   # r: two supports, then three
    degree = unknown_count - EQUATIONS_PER_PART * PART_COUNT + MOBILITY_COUNT
    print(f"r = {unknown_count} inconnues : h = {degree}")
```

![1. Poutre sur une pivot en A et un appui en B, charge 1200 N à 0,3 m, troisième appui en pointillés. 2. Poutre isolée, 1 cm pour 250 N : R_A = 840 N et R_B = 360 N vers le haut ; h = 0 avec deux appuis, h = 1 avec trois](img/stq-graphe-ex2.svg)

**Sur le schéma.**

- **Appuis $A$ et $B$.** L'appui le plus proche de la charge porte le plus : 840 N en $A$, à 0,3 m, contre 360 N en $B$, à 0,7 m.
- **Rapport.** Les réactions sont dans le rapport inverse des distances, $840 / 360 = 0{,}7 / 0{,}3$.
- **Troisième appui.** En pointillés, il n'apporte aucune équation nouvelle mais une inconnue de plus.
- **Interprétation.** C'est exactement ce que mesure $h = 1$ : le montage est hyperstatique d'ordre 1.

## Exercice 4 — Une potence encastrée dans le mur

**Difficulté : 3/5**

**Énoncé.** Une potence est un bras horizontal $AB$ de 0,8 m, soudé au mur en $A$. Elle porte en $B$ un palan chargé de 500 N. Le poids propre du bras, 60 N, s'applique en son milieu. On prend $\vec{x}$ de $A$ vers $B$ et $\vec{y}$ vers le haut.

1. Quelle liaison modélise la soudure ? Combien d'inconnues apporte-t-elle ? Calculer $h$.
2. Écrire le PFS et calculer les actions de l'encastrement en $A$.

**Solution**

1. **Liaison.** Un encastrement : trois inconnues $X_A$, $Y_A$, $M_A$. Avec une pièce et aucune mobilité, $h = 3 - 3 \times 1 + 0 = 0$ : le problème est isostatique.
2. **PFS.** Sur $\vec{x}$, $X_A = 0$. Sur $\vec{y}$, $Y_A = 500 + 60 = 560$ N. Moments en $A$ : $M_A = 500 \times 0{,}8 + 60 \times 0{,}4 = 424$ N·m, dans le sens trigonométrique.

::: demonstration

**Données.** $AB = 0{,}8$ m ; charge $F = 500$ N en $B$ ; poids $P = 60$ N au milieu, à 0,4 m de $A$.

**On cherche.** $X_A$, $Y_A$ et $M_A$.

**Raisonnement.** Démonstration directe : on isole le bras et on écrit les trois équations du PFS plan, les moments étant pris en $A$, où passent les deux forces inconnues.

**Étape 1, la résultante.** Sur $\vec{x}$, aucune force connue n'est horizontale : $X_A = 0$. Sur $\vec{y}$ :

$$Y_A - P - F = 0 \quad \Longrightarrow \quad Y_A = 60 + 500 = 560 \text{ N}$$

**Étape 2, les moments en $A$.** Les deux charges font tourner le bras dans le sens horaire autour de $A$ :

$$M_A - 0{,}4 \times P - 0{,}8 \times F = 0$$

$$M_A = 0{,}4 \times 60 + 0{,}8 \times 500 = 24 + 400 = 424 \text{ N·m}$$

**Conclusion.** Le mur retient le bras avec 560 N vers le haut et un moment de 424 N·m.

:::

```python run
ARM_LENGTH_M = 0.8
LOAD_N = 500
ARM_WEIGHT_N = 60


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


vertical = LOAD_N + ARM_WEIGHT_N
moment = ARM_WEIGHT_N * ARM_LENGTH_M / 2 + LOAD_N * ARM_LENGTH_M
print("X_A = 0 N")
print(f"Y_A = {fr(vertical)} N")
print(f"M_A = {fr(moment)} N·m")
```

![Exercice 4 : potence de 0,8 m soudée au mur en A ; poids propre 60 N au milieu, charge 500 N en B ; l'encastrement réagit par Y_A = 560 N vers le haut et M_A = 424 N·m](img/stq-potence.svg)

**Sur le schéma.**

- **Flèches violettes.** Les deux charges, 60 N à 0,4 m et 500 N à 0,8 m.
- **Flèche verte.** $Y_A = 560$ N, la somme des deux charges.
- **Arc orange.** Le moment d'encastrement, 424 N·m, qui empêche le bras de tourner.
- **Interprétation.** La charge en bout de bras pèse pour l'essentiel du moment : c'est la soudure qui le reprend.

## Exercice 5 — Un bras retenu par un tirant

**Difficulté : 4/5**

**Énoncé.** Un bras horizontal $OB$ de 1,2 m est articulé au mur en $O$ par une liaison pivot. Il porte 1 500 N en $B$. Un tirant, accroché au bras en $C$ à 0,8 m de $O$, remonte vers le mur en faisant 30° avec le bras. Le poids du bras est négligé ; $\vec{x}$ va de $O$ vers $B$, $\vec{y}$ vers le haut.

1. Pourquoi l'action du tirant est-elle dirigée selon son axe ?
2. Calculer la tension $T$ du tirant.
3. Calculer les composantes $X_O$ et $Y_O$ de l'action de la pivot. Interpréter leurs signes.

**Solution**

1. **Tirant.** C'est une pièce à deux liaisons, non chargée ailleurs : son action passe par ses deux points d'attache, selon son axe.
2. **Tension.** Moments en $O$ : $0{,}8 \times T\sin 30° = 1{,}2 \times 1\,500$, d'où $T = 4\,500$ N.
3. **Pivot.** Sur $\vec{x}$, $X_O = T\cos 30° \approx 3\,897{,}1$ N : le mur repousse le bras. Sur $\vec{y}$, $Y_O = 1\,500 - T\sin 30° = -750$ N : la pivot tire le bras vers le bas.

::: demonstration

**Données.** $OB = 1{,}2$ m ; $OC = 0{,}8$ m ; $F = 1\,500$ N en $B$ ; tirant à 30° du bras.

**On cherche.** $T$, $X_O$ et $Y_O$.

**Raisonnement.** Démonstration directe : PFS plan sur le bras isolé, moments pris en $O$ pour éliminer les deux inconnues de la pivot.

**Étape 1, les coordonnées du tirant.** Il tire de $C$ vers le mur et vers le haut :

$$\vec{T} \begin{pmatrix} -T\cos 30° \\ T\sin 30° \end{pmatrix}$$

**Étape 2, les moments en $O$.** Seule la composante verticale de $\vec{T}$ a un bras de levier en $O$, égal à $OC$ :

$$OC \times T\sin 30° - OB \times F = 0 \quad \Longrightarrow \quad T = \frac{1{,}2 \times 1\,500}{0{,}8 \times 0{,}5} = 4\,500 \text{ N}$$

**Étape 3, la résultante.** Sur $\vec{x}$ puis sur $\vec{y}$ :

$$X_O - T\cos 30° = 0 \quad \Longrightarrow \quad X_O \approx 3\,897{,}1 \text{ N}$$

$$Y_O + T\sin 30° - F = 0 \quad \Longrightarrow \quad Y_O = 1\,500 - 2\,250 = -750 \text{ N}$$

**Conclusion.** Le tirant porte 4 500 N, trois fois la charge ; la pivot pousse le bras vers $B$ avec 3 897,1 N et le tire vers le bas avec 750 N.

:::

```python run
from math import cos, radians, sin

ARM_M = 1.2
TIE_POINT_M = 0.8
LOAD_N = 1500
TIE_ANGLE_DEG = 30


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


angle = radians(TIE_ANGLE_DEG)
tension = ARM_M * LOAD_N / (TIE_POINT_M * sin(angle))
print(f"T = {fr(tension)} N")
print(f"X_O = {fr(tension * cos(angle))} N")
print(f"Y_O = {fr(LOAD_N - tension * sin(angle))} N")
```

![Exercice 5 : bras OB de 1,2 m articulé au mur en O, charge 1 500 N en B, tirant accroché en C à 0,8 m et incliné de 30° ; tension T = 4 500 N ; pivot X_O ≈ 3 897,1 N vers B et Y_O = −750 N, vers le bas](img/stq-tirant.svg)

**Sur le schéma.**

- **Flèche orange.** La tension du tirant, 4 500 N, avec ses composantes en pointillés.
- **Flèches bleues.** Les deux composantes de la pivot : 3 897,1 N vers $B$ et 750 N vers le bas.
- **Interprétation.** Un tirant à 30° accroché avant le bout du bras travaille beaucoup plus que la charge : on le relève ou on l'accroche en $B$ pour le soulager.

## Exercice 6 — Plaque sur trois appuis

**Difficulté : 4/5**

Une plaque de 300 × 200 mm, de poids 520 N, est posée sur trois appuis ponctuels d'un montage de contrôle : $A_1(30 ; 30)$, $A_2(270 ; 30)$ et $A_3(150 ; 170)$, en millimètres. Son centre de gravité est en $G(150 ; 100)$. Les appuis sont parfaits et toutes les forces sont verticales.

![Plaque de 520 N sur trois appuis, vue de dessus cotée en mm : A1 (30 ; 30), A2 (270 ; 30), A3 (150 ; 170), G (150 ; 100) ; vue de face de la plaque sur ses trois touches](img/stq-montage.svg)

1. Combien d'équations le PFS fournit-il pour un système de forces toutes parallèles à $\vec{z}$ ? En déduire que le montage est isostatique.
2. Calculer les actions $R_1$, $R_2$ et $R_3$ des trois appuis.
3. On ajoute un quatrième appui. Que devient le degré d'hyperstatisme ? Quelle conséquence pour la qualité de la mise en position ?

**Solution**

1. Pour des forces toutes parallèles à $\vec{z}$, seules trois équations du PFS ne sont pas identiquement nulles : la résultante sur $\vec{z}$ et les moments autour de deux axes du plan. Trois appuis, trois inconnues : $h = 3 - 3 = 0$, le montage est isostatique. C'est la face principale d'une mise en position 3-2-1.

2. On écrit les moments autour de l'axe $A_1A_2$ (la droite $y = 30$ mm) : $R_1$ et $R_2$ y passent et disparaissent. $G$ est à $100 - 30 = 70$ mm de cet axe, $A_3$ à $170 - 30 = 140$ mm :

   $$R_3 \times 140 = 520 \times 70 \quad \Longrightarrow \quad R_3 = 260 \text{ N}$$

   $G$ et $A_3$ sont sur l'axe de symétrie $x = 150$ mm, et $A_1$, $A_2$ sont symétriques par rapport à cet axe : $R_1 = R_2$. La résultante donne :

   $$R_1 + R_2 + 260 = 520 \quad \Longrightarrow \quad R_1 = R_2 = 130 \text{ N}$$

3. Avec quatre appuis, $h = 4 - 3 = 1$. La plaque ne peut toucher les quatre appuis en même temps que si ceux-ci sont parfaitement coplanaires ; sinon, elle bascule sur trois d'entre eux, et lequel ne porte pas dépend du défaut de planéité. La mise en position n'est plus maîtrisée : c'est pourquoi une face d'appui principale reçoit trois touches, pas quatre.

::: demonstration

**Raisonnement.** Démonstration directe : le PFS pour des forces parallèles à $\vec{z}$ donne un système de trois équations, résolu par combinaisons de lignes.

**Système isolé.** La plaque. **Repère.** $x$ et $y$ dans le plan des appuis, en mm ; forces selon $\vec{z}$.

**Données.** $P = 520$ N ; $G(150 \,;\, 100)$, $A_1(30 \,;\, 30)$, $A_2(270 \,;\, 30)$, $A_3(150 \,;\, 170)$, en mm.

**Bilan.** $P$ en $G$ vers le bas ; $R_1$, $R_2$, $R_3$ vers le haut en $A_1$, $A_2$, $A_3$.

**Résultante sur $\vec{z}$.**

$$R_1 + R_2 + R_3 - 520 = 0$$

**Moments autour de l'axe $(O, \vec{x})$** (bras de levier = ordonnées) :

$$30\,R_1 + 30\,R_2 + 170\,R_3 - 100 \times 520 = 0$$

**Moments autour de l'axe $(O, \vec{y})$** (bras de levier = abscisses ; l'équation est écrite au signe près, ce qui ne change pas ses solutions) :

$$30\,R_1 + 270\,R_2 + 150\,R_3 - 150 \times 520 = 0$$

**Mise en forme.** Dans chaque équation, on ajoute le terme connu aux deux membres :

$$R_1 + R_2 + R_3 = 520 \qquad 30\,R_1 + 30\,R_2 + 170\,R_3 = 52\,000 \qquad 30\,R_1 + 270\,R_2 + 150\,R_3 = 78\,000$$

**Résolution.** On retranche 30 fois la première équation de la deuxième :

$$(30\,R_1 + 30\,R_2 + 170\,R_3) - 30\,(R_1 + R_2 + R_3) = 52\,000 - 30 \times 520$$

On développe : les termes en $R_1$ et en $R_2$ s'annulent, et $170 - 30 = 140$ :

$$140\,R_3 = 52\,000 - 15\,600 = 36\,400$$

On divise les deux membres par 140 :

$$R_3 = \frac{36\,400}{140} = 260 \text{ N}$$

On retranche 30 fois la première équation de la troisième :

$$(30\,R_1 + 270\,R_2 + 150\,R_3) - 30\,(R_1 + R_2 + R_3) = 78\,000 - 30 \times 520$$

On développe : les termes en $R_1$ s'annulent, $270 - 30 = 240$ et $150 - 30 = 120$ :

$$240\,R_2 + 120\,R_3 = 62\,400$$

On remplace $R_3$ par 260 N, puis on retranche $120 \times 260 = 31\,200$ aux deux membres :

$$240\,R_2 = 62\,400 - 31\,200 = 31\,200$$

On divise les deux membres par 240 :

$$R_2 = \frac{31\,200}{240} = 130 \text{ N}$$

La première équation donne $R_1$ en retranchant $R_2$ et $R_3$ :

$$R_1 = 520 - 130 - 260 = 130 \text{ N}$$

**Contrôle.** $130 + 130 + 260 = 520$ ✓

**Conclusion.** $R_1 = R_2 = 130$ N et $R_3 = 260$ N : l'appui $A_3$ porte la moitié du poids.

:::

```python run
WEIGHT = 520                                      # P, in N
CENTRE_OF_GRAVITY = (150, 100)                    # G, in mm
SUPPORTS = [(30, 30), (270, 30), (150, 170)]      # A1, A2, A3, in mm


def determinant_3(matrix):
    """Determinant of a 3 x 3 matrix, expanded along the first row."""
    (a, b, c), (d, e, f), (g, h, i) = matrix
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def replace_column(matrix, column, values):
    """Copy of matrix with the given column replaced by values."""
    return [[values[row] if col == column else matrix[row][col]
             for col in range(3)] for row in range(3)]


x_g, y_g = CENTRE_OF_GRAVITY
# Rows: resultant on z, moments about (O, x), moments about (O, y)
coefficients = [[1, 1, 1],
                [y for _, y in SUPPORTS],
                [x for x, _ in SUPPORTS]]
right_side = [WEIGHT, y_g * WEIGHT, x_g * WEIGHT]

main_determinant = determinant_3(coefficients)   # not zero: one solution
reactions = [determinant_3(replace_column(coefficients, k, right_side))
             / main_determinant for k in range(3)]   # Cramer's rule
print(f"déterminant = {main_determinant}")
print("R1 = {:.1f} N ; R2 = {:.1f} N ; R3 = {:.1f} N".format(*reactions))
```

![1. Vue de dessus : axe A1A2 en rouge, G à 70 mm et A3 à 140 mm de cet axe ; R1 = R2 = 130 N, R3 = 260 N. 2. Vue de face à l'échelle 1 cm pour 80 N : trois réactions vers le haut, 520 N vers le bas](img/stq-graphe-ex3.svg)

**Sur le schéma.**

- **Vue de dessus.** $G$ est à mi-distance entre l'axe $A_1A_2$ et l'appui $A_3$ : 260 N pour $A_3$ seul et 260 N pour $A_1A_2$, soit 130 N chacun.
- **Vue de face.** La flèche du milieu est deux fois plus longue que les deux autres ; les trois réunies équilibrent le poids.
- **Interprétation.** Rapprocher $G$ de l'axe $A_1A_2$ déchargerait $A_3$ ; si $G$ sortait du triangle $A_1A_2A_3$, une réaction deviendrait négative et la plaque basculerait.

## Exercice 7 — Limiter la course d'un palan sur une poutre (exercice pivot : placer les butées)

**Difficulté : 5/5**

**Énoncé.** Une poutre $AB$ de 2 m, de poids 400 N appliqué en son milieu, repose en $A$ sur une liaison pivot et en $B$ sur un appui simple. Un palan chargé de 3 000 N roule le long de la poutre ; on note $x$ sa distance à $A$, en mètres. Chaque support est garanti pour 3 000 N au plus. On cherche où placer les butées de fin de course du palan.

![Exercice 7 : poutre AB de 2 m sur une pivot en A et un appui simple en B ; poids 400 N au milieu ; palan de 3 000 N à la distance x de A ; supports limités à 3 000 N](img/stq-palan.svg)

**Rappel.** [Un système linéaire](../../mathematiques/fil-2-geometrie-vecteurs/algebre-lineaire.md) de $n$ équations à $n$ inconnues s'écrit $A\,X = B$ ; il a une solution unique si le déterminant de $A$ n'est pas nul.

**Rappel.** [Une fonction affine](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) $x \mapsto a\,x + b$ a pour courbe une droite ; elle croît si $a > 0$ et décroît si $a < 0$.

1. Écrire le PFS de la poutre sous la forme d'un système linéaire en $X_A$, $Y_A$ et $Y_B$. A-t-il une solution unique ?
2. Exprimer $Y_A$ et $Y_B$ en fonction de $x$.
3. Pour quelles positions $x$ les deux supports restent-ils sous 3 000 N ?
4. Placer les butées.

**Solution**

1. **Système.** $X_A = 0$ ; $Y_A + Y_B = 3\,400$ ; $2\,Y_B = 400 + 3\,000\,x$ (moments en $A$). Le déterminant vaut 2, non nul : solution unique, le montage est isostatique.
2. **Réactions.** $Y_B(x) = 200 + 1\,500\,x$ et $Y_A(x) = 3\,200 - 1\,500\,x$ : deux fonctions affines, l'une croissante, l'autre décroissante.
3. **Limites.** $Y_B \leq 3\,000$ donne $x \leq 1{,}87$ m environ ; $Y_A \leq 3\,000$ donne $x \geq 0{,}13$ m environ.
4. **Butées.** À 0,15 m, $Y_A = 2\,975$ N ; à 1,85 m, $Y_B = 2\,975$ N : les deux restent sous la limite.

**Décision : placer les butées du palan à 0,15 m et à 1,85 m de A ; aucun support ne dépasse alors 2 975 N.**

::: demonstration

**Données.** $AB = 2$ m ; poids $P = 400$ N en $x = 1$ m ; charge $F = 3\,000$ N en $x$ ; limite des supports 3 000 N.

**On cherche.** $Y_A(x)$, $Y_B(x)$ et la plage de $x$ admissible.

**Raisonnement.** Démonstration directe : PFS plan sur la poutre isolée, résolu comme un système linéaire, puis deux inéquations affines.

**Étape 1, le système.** Résultante sur $\vec{x}$, sur $\vec{y}$, puis moments en $A$ :

$$\begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & 2 \end{pmatrix} \begin{pmatrix} X_A \\ Y_A \\ Y_B \end{pmatrix} = \begin{pmatrix} 0 \\ 3\,400 \\ 400 + 3\,000\,x \end{pmatrix}$$

La matrice est triangulaire, son déterminant vaut $1 \times 1 \times 2 = 2 \neq 0$.

**Étape 2, la résolution.** On remonte depuis la dernière ligne :

$$Y_B = 200 + 1\,500\,x \qquad Y_A = 3\,400 - Y_B = 3\,200 - 1\,500\,x$$

**Étape 3, les inéquations.** $Y_B$ croît avec $x$ et $Y_A$ décroît :

$$200 + 1\,500\,x \leq 3\,000$$

ce qui équivaut à :

$$x \leq \frac{2\,800}{1\,500} \approx 1{,}87 \text{ m}$$

Pour l'autre support :

$$3\,200 - 1\,500\,x \leq 3\,000$$

ce qui équivaut à :

$$x \geq \frac{200}{1\,500} \approx 0{,}13 \text{ m}$$

**Étape 4, les butées.** On les place à l'intérieur de la plage : en $x = 0{,}15$ m, $Y_A = 3\,200 - 225 = 2\,975$ N ; en $x = 1{,}85$ m, $Y_B = 200 + 2\,775 = 2\,975$ N.

**Conclusion.** Le palan doit rester entre 0,13 et 1,87 m environ ; des butées à 0,15 et 1,85 m gardent les deux supports sous 3 000 N.

:::

```python run
BEAM_M = 2
BEAM_WEIGHT_N = 400
HOIST_LOAD_N = 3000
SUPPORT_LIMIT_N = 3000
STOPS_M = (0.15, 1.85)


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def reactions(position):
    """Solve the triangular system from the last row up: X_A, Y_A, Y_B."""
    y_b = (BEAM_WEIGHT_N * BEAM_M / 2 + HOIST_LOAD_N * position) / BEAM_M
    y_a = BEAM_WEIGHT_N + HOIST_LOAD_N - y_b
    return 0, y_a, y_b


slope = HOIST_LOAD_N / BEAM_M
x_max = (SUPPORT_LIMIT_N - reactions(0)[2]) / slope
x_min = (reactions(0)[1] - SUPPORT_LIMIT_N) / slope
print(f"plage admissible : {fr(x_min)} m à {fr(x_max)} m")
for stop in STOPS_M:
    _, y_a, y_b = reactions(stop)
    print(f"butée à {fr(stop)} m : Y_A = {fr(y_a, 0)} N, Y_B = {fr(y_b, 0)} N")
```

![Exercice 7 : réactions de la poutre selon la position x du palan ; Y_A = 3 200 − 1 500 x décroît, Y_B = 200 + 1 500 x croît ; limite 3 000 N ; plage admissible de 0,13 à 1,87 m ; butées à 0,15 m et 1,85 m, où la réaction la plus chargée vaut 2 975 N](img/stq-palan-graphe.svg)

**Sur le graphe.**

- **Droite bleue.** $Y_A(x)$, qui décroît : la pivot est la plus chargée quand le palan est près de $A$.
- **Droite orange.** $Y_B(x)$, qui croît : l'appui est le plus chargé quand le palan est près de $B$.
- **Tirets rouges.** La limite de 3 000 N ; chaque droite la franchit à un bout de la poutre.
- **Bande verte.** La plage de 0,13 à 1,87 m ; les butées à 0,15 et 1,85 m sont à l'intérieur.
- **Interprétation.** Le poids propre de la poutre charge les deux supports de 200 N chacun : c'est lui qui interdit les derniers centimètres de chaque bout.

# Ce qu'il faut retenir

- Une action mécanique sur un solide se décrit par un torseur : une résultante et un moment, qui dépend du point.
  - $\boldsymbol{\vec{M}_B = \vec{M}_A + \overrightarrow{BA} \wedge \vec{R}}$
  - $\boldsymbol{M_O = \pm F \times d}$
- Chaque liaison apporte autant d'inconnues statiques que de mouvements interdits : appui 1, pivot 2, glissière 2, encastrement 3.
- Le PFS : somme des résultantes nulle et somme des moments nulle, soit trois équations en plan.
  - $\boldsymbol{\sum X = 0 \quad \sum Y = 0 \quad \sum M_A = 0}$
- Le degré d'hyperstatisme dit si la statique suffit ; on vise un montage isostatique pour une mise en position (3 appuis sur la face principale).
  - $\boldsymbol{h = r - 3p + m}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Modéliser une liaison plane | appui : $Y$ ; pivot : $X, Y$ ; glissière : $Y, M$ ; encastrement : $X, Y, M$ | Ce que la notion représente |
| Calculer un moment simplement | $M_O = \pm F \times d$, $d$ perpendiculaire à la ligne d'action | Les formules |
| Calculer un couple de serrage | $M_O = -F \times d$, $d = OA \sin\theta$ si la force est inclinée | Exercice 1 |
| Changer de point de calcul | $M_B = M_A + (x_A - x_B)R_y - (y_A - y_B)R_x$ | Exercice 2 |
| Trouver l'effort d'un vérin | moments au centre de la pivot | Exemple travaillé |
| Calculer les réactions d'une poutre | moments en un appui, puis résultante | Exercice 3 |
| Savoir si la statique suffit | $h = r - 3p + m$ | Exercice 3 |
| Trouver les actions d'un encastrement | $X_A$, $Y_A$, puis $M_A$ par les moments en $A$ | Exercice 4 |
| Calculer la tension d'un tirant | moments au centre de la pivot, l'action du tirant suit son axe | Exercice 5 |
| Répartir une charge sur trois appuis | moments autour de l'axe de deux appuis | Exercice 6 |
| Limiter la course d'une charge mobile | réactions affines en $x$, comparées à la limite des supports | Exercice 7 |

# Ressources et liens

- [Vidéos : principe fondamental de la statique, IUT GMP (YouTube)](https://www.youtube.com/results?search_query=principe+fondamental+de+la+statique+IUT+GMP)
- [Vidéos : liaisons mécaniques et torseurs (YouTube)](https://www.youtube.com/results?search_query=liaisons+m%C3%A9caniques+torseur+statique)
- [Vidéos : degré d'hyperstatisme d'un mécanisme (YouTube)](https://www.youtube.com/results?search_query=degr%C3%A9+d%27hyperstatisme+m%C3%A9canisme)
- [Vidéos : mise en position isostatique 3-2-1 (YouTube)](https://www.youtube.com/results?search_query=mise+en+position+isostatique+usinage)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
