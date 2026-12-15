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
Une poutre posée sur deux supports reçoit de chacun une force de contact : c'est la « force exercée par un support » vue en Seconde. On sait souvent dans quelle direction elle agit, mais pas quelle est sa valeur : c'est une **inconnue** du problème. Dans l'exercice 2, une poutre de 1 m porte 1200 N à 0,3 m du support $A$ ; les deux inconnues sont les forces des supports, et le calcul donne 840 N en $A$ et 360 N en $B$.

Après le bac, chaque contact entre deux pièces s'appelle une **liaison**, et chaque inconnue une **inconnue statique**. Une liaison empêche certains mouvements ; pour chaque mouvement empêché, elle exerce une force ou un effet de rotation dont on ne connaît pas la valeur. Dans le plan, une pièce peut faire trois mouvements : glisser selon l'axe $x$, glisser selon l'axe $y$, tourner. D'où quatre cas courants :

- l'**appui ponctuel** (une pièce simplement posée) empêche seulement de glisser selon $y$ : une inconnue, la force $Y$ ;
- la **pivot** (une charnière) empêche les deux glissements et laisse tourner : deux inconnues, les forces $X$ et $Y$ ;
- la **glissière** (un tiroir, selon $x$) empêche de glisser selon $y$ et de tourner : deux inconnues, la force $Y$ et l'effet de rotation $M$ ;
- l'**encastrement** (une pièce soudée) empêche tout mouvement : trois inconnues, $X$, $Y$ et $M$.
:::

::: niveau Terminale
Un support exerce sur une pièce une force de contact dont on connaît souvent la direction, mais pas la valeur : c'est une **inconnue** du problème. Dans un repère du plan, une force inconnue a deux coordonnées, $X$ selon $x$ et $Y$ selon $y$. Dans l'exercice 2, une poutre de 1 m porte 1200 N à 0,3 m du support $A$ : les forces des supports sont inconnues, et le calcul donne 840 N en $A$ et 360 N en $B$.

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
Trois équations ne permettent de trouver que trois inconnues. La poutre de l'exercice 2, posée sur deux supports, en a trois : deux pour la charnière en $A$, une pour l'appui en $B$. Les trois équations les donnent toutes : 0 N horizontalement en $A$, 840 N en $A$ et 360 N en $B$ verticalement.

Ajoutons un troisième support sous la poutre : quatre inconnues, mais toujours trois équations. Plusieurs façons de partager les 1200 N entre les trois supports vérifient alors toutes les équations ; le vrai partage dépend de la façon dont la poutre fléchit et de la hauteur exacte des supports. Après le bac, on dit que le montage est **hyperstatique**, et c'est la résistance des matériaux (RDM) qui permet de conclure. L'excédent d'inconnues s'appelle le **degré d'hyperstatisme** ; il se calcule par la formule :
:::

::: niveau Terminale
Trois équations ne permettent de trouver que trois inconnues. La poutre de l'exercice 2 sur une pivot et un appui en a trois, $X_A$, $Y_A$ et $Y_B$ : on trouve $X_A = 0$, $Y_A = 840$ N et $Y_B = 360$ N.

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

## Exercice 1 — Transport d'un moment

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

## Exercice 2 — Poutre sur deux appuis, puis sur trois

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

## Exercice 3 — Plaque sur trois appuis (exercice pivot : mise en position d'un montage)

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
| Changer de point de calcul | $M_B = M_A + (x_A - x_B)R_y - (y_A - y_B)R_x$ | Exercice 1 |
| Trouver l'effort d'un vérin | moments au centre de la pivot | Exemple travaillé |
| Calculer les réactions d'une poutre | moments en un appui, puis résultante | Exercice 2 |
| Savoir si la statique suffit | $h = r - 3p + m$ | Exercice 2 |
| Répartir une charge sur trois appuis | moments autour de l'axe de deux appuis | Exercice 3 |

# Ressources et liens

- [Vidéos : principe fondamental de la statique, IUT GMP (YouTube)](https://www.youtube.com/results?search_query=principe+fondamental+de+la+statique+IUT+GMP)
- [Vidéos : liaisons mécaniques et torseurs (YouTube)](https://www.youtube.com/results?search_query=liaisons+m%C3%A9caniques+torseur+statique)
- [Vidéos : degré d'hyperstatisme d'un mécanisme (YouTube)](https://www.youtube.com/results?search_query=degr%C3%A9+d%27hyperstatisme+m%C3%A9canisme)
- [Vidéos : mise en position isostatique 3-2-1 (YouTube)](https://www.youtube.com/results?search_query=mise+en+position+isostatique+usinage)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
