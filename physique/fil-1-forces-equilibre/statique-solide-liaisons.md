---
id: Timmy-PHY-FOR-SSOL-001
titre: Statique du solide (F113) : liaisons, PFS et hyperstatisme
niveau: avance
classe: BAC+1
filiere: [BUT]
tags: [but-gmp, F113, statique, PFS, torseur, liaison, moment, hyperstatisme, mise en position]
metiers: [Conception mécanique et calcul, Méthodes, Outillage]
ordre: 5
resume: Une pièce immobile ne doit ni avancer ni tourner. Les forces qu'elle reçoit se compensent, et leurs effets de rotation aussi. Ce cours apprend à isoler une pièce, à remplacer ses supports par des forces et des moments inconnus, puis à les calculer. Il montre aussi comment compter ces inconnues pour savoir si la statique suffit.
---

> **Fil rouge 1 (forces & équilibre)** · **Vient de** : [frottement et adhérence](frottement-adherence.md) (Tle), [lois de Newton et équilibre](lois-newton-equilibre.md) (1ère) · outils mathématiques : [torseurs et statique](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md), [algèbre linéaire](../../mathematiques/fil-2-geometrie-vecteurs/algebre-lineaire.md) · **Sert à** : [forces de pression sur les parois](../fil-8-mecanique-fluides/forces-pression-parois.md), [efforts tranchants et moments fléchissants](../../resistance-des-materiaux/fil-2-flexion/efforts-tranchants-moments-flechissants.md), [dynamique du solide](../fil-2-mouvement/dynamique-solide.md), montages d'usinage

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R1.01 « Mécanique » : force et moment, modélisation des liaisons, torseurs, principe fondamental de la statique

**À la fin de ce cours, vous saurez :**

- calculer le moment d'une force et le changer de point (exercices 1 et 2) ;
- calculer les actions des supports d'une pièce immobile (exercices 3, 4 et 5) ;
- compter les inconnues pour savoir si la statique suffit (exercices 3, 4 et 6) ;
- répartir une charge sur trois appuis (exercice 6) ;
- placer les butées d'une charge mobile (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Du point matériel au solide

<!-- zone-niveau solide-tourne : Première → BAC+1 -->
::: niveau Première
En Seconde et en Première, une action mécanique se modélise par une **force**, représentée par un vecteur : une norme en newtons (N), une direction et un sens. L'objet étudié est réduit à un **point matériel**. S'il reste immobile, la somme des vecteurs forces est le vecteur nul (principe d'inertie, vu en Seconde).

Un vrai solide, lui, peut aussi **tourner**. Une clé posée sur un écrou reçoit deux forces de même valeur et de sens opposés, portées par deux droites parallèles différentes. Leur somme est le vecteur nul, et pourtant la clé tourne.

Il faut donc une deuxième grandeur, qui mesure l'effet de rotation d'une force autour d'un point : le **moment** de la force. Il vaut la valeur de la force multipliée par le **bras de levier** $d$, la distance entre ce point et la droite qui porte la force.

Une force de 200 N dont la droite passe à 0,15 m du point donne $200 \times 0{,}15 = 30$ N·m. Le moment n'est pas au programme de physique-chimie de Première. Il se définit en Terminale STI2D et en sciences de l'ingénieur.

La somme des forces s'appelle la **résultante** $\vec{R}$. La résultante et le moment calculé en un point $A$, écrits ensemble, forment le **torseur de l'action mécanique** :
:::

::: niveau Terminale
En Terminale, le système étudié est modélisé par un **point matériel**, son centre de masse. La deuxième loi de Newton relie la somme des forces à l'accélération. Un système immobile dans un référentiel galiléen subit donc des forces dont la somme est le vecteur nul.

Un solide réel peut aussi **tourner**. Une clé posée sur un écrou reçoit deux forces opposées, de même valeur, portées par deux droites parallèles différentes. Leur somme est nulle, et pourtant la clé tourne : la deuxième loi de Newton ne voit pas cette rotation.

Il faut donc deux grandeurs. La **résultante** $\vec{R}$, somme des forces, tend à déplacer le solide sans le tourner. Le **moment** en un point $A$ tend à le faire tourner autour de ce point.

Dans un problème plan, le moment vaut la force multipliée par le **bras de levier** $d$, distance de $A$ à la droite d'action. Ainsi, 200 N à 0,15 m de $A$ donnent $200 \times 0{,}15 = 30$ N·m.

Le moment d'une force est au programme de Terminale STI2D et de sciences de l'ingénieur, pas à celui de la spécialité physique-chimie. Dans l'espace, il devient un vecteur $\vec{M}_A$. Ces deux vecteurs, écrits ensemble au point $A$, forment le **torseur de l'action mécanique** :
:::

::: niveau BAC+1
En physique-chimie, au lycée, on a raisonné sur des objets assimilés à des points : il suffisait que la somme des forces soit nulle. Un solide réel peut aussi **tourner**.

Une clé posée sur un écrou reçoit deux forces opposées de même valeur, portées par deux droites parallèles différentes. Sa résultante est nulle, et pourtant elle tourne.

Pour décrire une action mécanique sur un solide, il faut donc deux grandeurs. La **résultante** $\vec{R}$ tend à le translater, c'est-à-dire à le déplacer sans le tourner. Le **moment** $\vec{M}_A$ en un point $A$ tend à le faire tourner autour de ce point.

Ces deux vecteurs, écrits ensemble au point $A$, forment le **torseur de l'action mécanique** :
:::

$$\left\{\mathcal{T}_{1 \to 2}\right\} = \left\{ \begin{array}{c} \vec{R}_{1 \to 2} \\ \vec{M}_{A,\,1 \to 2} \end{array} \right\}_A$$

La notation $1 \to 2$ se lit « action de la pièce 1 sur la pièce 2 ». La résultante est la même en tout point ; le moment, lui, dépend du point où on l'écrit. Le cours de mathématiques sur les [torseurs](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) détaille les propriétés de cet outil.

Ce cours travaille en **modélisation plane** : les forces sont dans le plan $(x, y)$ et les moments sont portés par $\vec{z}$, perpendiculaire à ce plan. Chaque torseur se réduit alors à trois nombres : $X$ et $Y$, les composantes de la résultante, et $M$, le moment.

::: facile
Un vrai solide peut avancer et tourner.
La **résultante** fait avancer le solide.
Le **moment** fait tourner le solide.
On regroupe les 2 dans un **torseur**.
:::

## Les liaisons et leurs inconnues statiques

<!-- zone-niveau liaisons-inconnues : Première → BAC+1 -->
::: niveau Première
Une poutre posée sur deux supports reçoit de chacun une force de contact : c'est la « force exercée par un support » vue en Seconde. On sait souvent dans quelle direction elle agit, mais pas quelle est sa valeur : c'est une **inconnue** du problème.

Dans l'exercice 3, une poutre de 1 m porte 1200 N à 0,3 m du support $A$. Les deux forces des supports sont inconnues ; le calcul donne 840 N en $A$ et 360 N en $B$.

Le contact entre deux pièces s'appelle une **liaison**. Une liaison empêche certains mouvements. Pour chaque mouvement empêché, elle exerce une force ou un effet de rotation dont on ne connaît pas la valeur : une **inconnue statique**.

Dans le plan, une pièce peut faire trois mouvements : glisser selon l'axe $x$, glisser selon l'axe $y$, tourner. D'où quatre cas courants :

- l'**appui simple** (une pièce posée sur un point) empêche seulement de glisser selon $y$ : une inconnue, la force $Y$ ;
- la **pivot** (une charnière) empêche les deux glissements et laisse tourner : deux inconnues, les forces $X$ et $Y$ ;
- la **glissière** (un tiroir, selon $x$) empêche de glisser selon $y$ et de tourner : deux inconnues, la force $Y$ et l'effet de rotation $M$ ;
- l'**encastrement** (une pièce soudée) empêche tout mouvement : trois inconnues, $X$, $Y$ et $M$.
:::

::: niveau Terminale
Un support exerce sur une pièce une force de contact dont on connaît souvent la direction, mais pas la valeur : c'est une **inconnue** du problème. Dans un repère du plan, une force inconnue a deux coordonnées, $X$ selon $x$ et $Y$ selon $y$.

Dans l'exercice 3, une poutre de 1 m porte 1200 N à 0,3 m du support $A$. Les forces des supports sont inconnues ; le calcul donne 840 N en $A$ et 360 N en $B$.

Deux pièces en contact forment une **liaison**. Une liaison parfaite (sans frottement, sans jeu) ne transmet que les actions qui s'opposent aux mouvements qu'elle interdit. À chaque mouvement interdit correspond une **inconnue statique**, une force ou un moment.

Dans le plan, un solide a trois mouvements possibles, deux translations et une rotation, d'où les cas courants :

- l'**appui simple** de normale $\vec{y}$ interdit seulement la translation selon $\vec{y}$ : une inconnue, $Y$ ;
- la **pivot** d'axe $(O, \vec{z})$, une charnière, interdit les deux translations : deux inconnues, $X$ et $Y$, et un moment nul en $O$ ;
- la **glissière** d'axe $\vec{x}$ interdit la translation selon $\vec{y}$ et la rotation : deux inconnues, la force $Y$ et le moment $M$ ;
- l'**encastrement** interdit tout mouvement : trois inconnues, $X$, $Y$ et $M$.
:::

::: niveau BAC+1
Deux pièces en contact forment une **liaison**. Une liaison parfaite (sans frottement, sans jeu) ne transmet que les actions qui s'opposent aux mouvements qu'elle interdit. À chaque mouvement interdit correspond une **inconnue statique**.

Dans le plan, un solide libre a trois mobilités, c'est-à-dire trois mouvements possibles : deux translations et une rotation. D'où les cas courants :

- l'**appui simple** (ou appui ponctuel) de normale $\vec{y}$ interdit seulement la translation selon $\vec{y}$ : une inconnue, $Y$ ;
- la **pivot** d'axe $(O, \vec{z})$ interdit les deux translations : deux inconnues, $X$ et $Y$, et un moment nul en $O$ ;
- la **glissière** d'axe $\vec{x}$ interdit la translation selon $\vec{y}$ et la rotation : deux inconnues, $Y$ et $M$ ;
- l'**encastrement** interdit tout mouvement : trois inconnues, $X$, $Y$ et $M$.

Une pièce simplement posée n'est retenue que d'un côté : l'appui la pousse, il ne la tire jamais. Si le calcul donne une réaction qui tire, la pièce se soulève et le modèle ne convient plus.
:::

![Les quatre liaisons planes courantes : appui ponctuel (Y), pivot (X, Y), glissière d'axe x (Y, M), encastrement (X, Y, M), avec le mouvement que chacune laisse libre](img/stq-liaisons.svg)

::: facile
2 pièces en contact forment une **liaison**.
Une liaison bloque certains mouvements.
Pour chaque mouvement bloqué, il y a 1 force ou 1 moment inconnu.
L'**encastrement** bloque tout : 3 inconnues.
:::

## Isoler, faire le bilan, appliquer le PFS

La démarche est toujours la même, et elle se rédige dans le même ordre. **Isoler** un solide, c'est le séparer par la pensée de tout ce qui le touche. On dresse ensuite le **bilan des actions mécaniques extérieures** (BAME), puis on applique le principe fondamental de la statique (PFS).

```mermaid
flowchart TB
    I["Isoler un solide"] --> B["Bilan des actions<br/>extérieures (BAME)"]
    B --> T["Un torseur<br/>par action"]
    T --> P["PFS : résultante<br/>et moments nuls"]
    P --> R["Résoudre :<br/>3 équations en plan"]
```

<!-- zone-niveau pfs-equilibre : Première → BAC+1 -->
::: niveau Première
En Seconde, le principe d'inertie dit qu'un objet immobile subit des forces dont la somme est le vecteur nul. Pour un solide, cela ne suffit pas : il ne doit pas non plus tourner. Les effets de rotation, calculés autour d'un même point, doivent donc aussi se compenser.

Prenons le bras de grue de l'exemple travaillé, autour de sa charnière $O$ :

- le vérin pousse vers le haut avec 7500 N à 0,4 m de $O$ : effet $0{,}4 \times 7500 = 3000$ N·m dans un sens ;
- la charge tire vers le bas avec 2000 N à 1,5 m : effet $1{,}5 \times 2000 = 3000$ N·m dans l'autre sens.

Les deux effets se compensent : le bras ne tourne pas. Les forces se compensent aussi : 7500 N vers le haut, $2000 + 5500 = 7500$ N vers le bas (la charge et la charnière).

Ces deux conditions réunies s'appellent le **principe fondamental de la statique** (PFS). Dans le plan, il donne trois équations : deux pour les forces (selon $x$ et selon $y$), une pour les effets de rotation.
:::

::: niveau Terminale
En Terminale, la deuxième loi de Newton s'écrit $\sum \vec{F} = m\,\vec{a}$ dans un référentiel galiléen : un système immobile a une accélération nulle, donc $\sum \vec{F} = \vec{0}$. Cette loi décrit le mouvement du centre de masse. Pour qu'un solide ne tourne pas, la somme des moments, **calculés au même point**, doit aussi être nulle.

Sur le bras de grue de l'exemple travaillé, autour de la pivot $O$ :

- le vérin (7500 N à 0,4 m) donne $0{,}4 \times 7500 = 3000$ N·m dans un sens ;
- la charge (2000 N à 1,5 m) donne $1{,}5 \times 2000 = 3000$ N·m dans l'autre.

Les moments se compensent, et les forces aussi : $7500 - 2000 - 5500 = 0$.

Ces deux conditions forment le **principe fondamental de la statique** (PFS). En plan, il fournit trois équations : deux en résultante (sur $x$ et sur $y$), une en moment. Il est au programme de sciences de l'ingénieur en Terminale, pas à celui de physique-chimie.
:::

::: niveau BAC+1
Le **principe fondamental de la statique** (PFS) s'applique à un solide en équilibre dans un référentiel galiléen. Il affirme que la somme des torseurs des actions extérieures est nulle.

La somme des résultantes est nulle, **et** la somme des moments, tous calculés au même point, est nulle. En plan, cela fournit trois équations : deux en résultante, une en moment.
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
Trois équations ne permettent de trouver que trois inconnues. La poutre de l'exercice 3, posée sur deux supports, en a trois : deux pour la charnière en $A$, une pour l'appui en $B$. Les équations donnent 0 N horizontalement en $A$, puis 840 N en $A$ et 360 N en $B$ verticalement.

Ajoutons un troisième support sous la poutre : quatre inconnues, mais toujours trois équations. Plusieurs façons de partager les 1200 N vérifient alors toutes les équations. Le vrai partage dépend de la façon dont la poutre fléchit et de la hauteur exacte des supports.

On dit que le montage est **hyperstatique**. Le calcul demande alors la résistance des matériaux (RDM), vue après le bac. L'excédent d'inconnues s'appelle le **degré d'hyperstatisme** ; il se calcule par la formule :
:::

::: niveau Terminale
Trois équations ne permettent de trouver que trois inconnues. La poutre de l'exercice 3, sur une pivot et un appui, en a trois : $X_A$, $Y_A$ et $Y_B$. On trouve $X_A = 0$, $Y_A = 840$ N et $Y_B = 360$ N.

Avec un troisième appui, il y a quatre inconnues pour trois équations. Une infinité de partages des 1200 N vérifient les équations, et la statique seule ne peut pas choisir.

Le montage est alors **hyperstatique**. Il faudra étudier les déformations de la poutre, objet de la résistance des matériaux (RDM). Le **degré d'hyperstatisme** compte l'excédent d'inconnues :
:::

::: niveau BAC+1
Trois équations ne permettent de trouver que trois inconnues. Si le montage en comporte davantage, la statique seule ne suffit plus : il est **hyperstatique**. Il faudra étudier les déformations de la pièce, objet de la résistance des matériaux (RDM). Le **degré d'hyperstatisme** compte l'excédent d'inconnues :
:::

$$h = r - 3p + m$$

- $r$ est le nombre total d'inconnues statiques des liaisons ;
- $p$ est le nombre de pièces isolées, sans compter le bâti, la partie fixe ;
- $m$ est le nombre de mobilités, les mouvements que les liaisons laissent possibles.

Pour $h = 0$, le montage est **isostatique** : la statique calcule toutes les actions. Pour $h > 0$, il manque $h$ équations.

La **mise en position isostatique** d'une pièce à usiner reprend cette idée en trois dimensions. On place trois appuis sur la face principale, deux sur une deuxième face et un sur la troisième. Ces six appuis bloquent les six mouvements possibles, chacun une seule fois.

> **À retenir** : on isole le solide, on remplace chaque liaison par ses inconnues statiques, puis on écrit que la somme des forces et la somme des moments sont nulles. En plan, on obtient trois équations. La statique suffit si h = r − 3p + m vaut 0.

::: facile
On a 3 équations.
On peut donc trouver 3 inconnues.
On a juste 3 inconnues : le montage est **isostatique**.
On a plus de 3 inconnues : il est **hyperstatique**.
Pour trouver les forces, il faut aussi étudier la déformation de la pièce.
:::

# Les formules

## Moment d'une force en un point

Le moment en $O$ d'une force $\vec{F}$ appliquée en $A$ est le [produit vectoriel](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) :

$$\vec{M}_O(\vec{F}) = \overrightarrow{OA} \wedge \vec{F}$$

En plan, il est porté par $\vec{z}$. Sa valeur algébrique, c'est-à-dire avec son signe, se calcule avec le **bras de levier** $d$, distance de $O$ à la ligne d'action de la force :

$$M_O = \pm F \times d$$

- Le signe est $+$ si la force fait tourner dans le sens trigonométrique autour de $O$, et $-$ dans le sens horaire ;
- la **ligne d'action** est la droite qui porte la force ;
- $F$ est en newtons, $d$ en mètres, et le moment en newtons-mètres (N·m).

**Ce que cela représente.**

- **Données.** Une force de 200 N dont la ligne d'action passe à 0,15 m du point $O$. Elle tend à faire tourner dans le sens horaire.
- **Méthode.** Le moment vaut la force fois le bras de levier $d$, compté négatif en sens horaire : $M_O = -F \times d$.
- **Résultat.** $M_O = -200 \times 0{,}15 = -30$ N·m.
- **Interprétation.** Le moment mesure l'effet de rotation de la force autour du point : il est nul si la ligne d'action passe par ce point.

![Bras de levier : F = 200 N verticale en A, ligne d'action à d = 0,15 m de O, rotation dans le sens horaire, M_O = − 30 N·m](img/stq-moment.svg)

::: demonstration Du produit vectoriel au bras de levier

**Données.** Une force $\vec{F}$ du plan $(x, y)$, appliquée en $A$, et un point $O$ de ce plan. Le point $H$ est le pied de la perpendiculaire menée de $O$ à la ligne d'action : $d = OH$.

**On cherche.** La valeur du moment en $O$, avec $F$ et $d$.

**Raisonnement.** Démonstration directe : on coupe le vecteur $\overrightarrow{OA}$ en deux morceaux, l'un perpendiculaire à la force, l'autre parallèle.

:::: calcul Du point A au point H
- [3] On passe par $H$ avec la relation de Chasles :

  $$\vec{M}_O = (\overrightarrow{OH} + \overrightarrow{HA}) \wedge \vec{F} = \overrightarrow{OH} \wedge \vec{F} + \overrightarrow{HA} \wedge \vec{F}$$

- [4] $H$ et $A$ sont sur la ligne d'action, donc $\overrightarrow{HA}$ est parallèle à $\vec{F}$. Leur produit vectoriel est nul :

  $$\vec{M}_O = \overrightarrow{OH} \wedge \vec{F}$$

- [4] $\overrightarrow{OH}$ et $\vec{F}$ sont perpendiculaires : la norme du produit vectoriel est le produit des deux normes, car le sinus de l'angle droit vaut 1.
- [1] La norme du moment est donc :

  $$\lVert \vec{M}_O \rVert = OH \times F = d \times F$$

::::

**Le signe.** $\overrightarrow{OH}$ et $\vec{F}$ sont dans le plan $(x, y)$, donc le moment est porté par $\vec{z}$. La règle de la main droite le dirige selon $+\vec{z}$ si la force tourne dans le sens trigonométrique, et selon $-\vec{z}$ sinon.

**Conclusion.** $M_O = \pm F \times d$, en N·m. Seule compte la distance à la ligne d'action : faire glisser la force le long de cette ligne ne change pas son moment.

**Source.** [Massachusetts Institute of Technology, *Static Equilibrium Force and Moment*, en anglais, partie « Concept of Moment »](https://web.mit.edu/1.105/emech2_04.pdf)

:::

## Transport du moment

Connaissant le moment en $A$, on obtient le moment en tout autre point $B$ par la relation de transport :

$$\vec{M}_B = \vec{M}_A + \overrightarrow{BA} \wedge \vec{R}$$

Un mot aide à la retenir, « BABAR » : $B$, $A$, $\overrightarrow{BA}$, $\vec{R}$, dans l'ordre de la formule. En plan, avec $\vec{R} = (R_x \,; R_y)$, elle s'écrit :

$$M_B = M_A + (x_A - x_B)\,R_y - (y_A - y_B)\,R_x$$

Pour une seule force appliquée en $A$, le moment en $A$ est nul, et il ne reste que les deux derniers termes.

**Ce que cela représente.**

- **Données.** Une force verticale $\vec{R} = (0 \,; -200)$ N appliquée en $A(0{,}15 \,; 0)$, en mètres. On cherche son moment en $B(0 \,; 0)$.
- **Méthode.** Le moment en $A$ est nul : $M_B = (x_A - x_B)\,R_y - (y_A - y_B)\,R_x$.
- **Résultat.** $M_B = 0{,}15 \times (-200) - 0 \times 0 = -30$ N·m, comme avec le bras de levier.
- **Interprétation.** Les coordonnées donnent le signe toutes seules : la formule est sûre pour une force oblique.

::: demonstration Changer de point

**Données.** Des forces $\vec{F}_i$ appliquées en des points $C_i$, de somme $\vec{R}$, et deux points $A$ et $B$.

**On cherche.** Le moment en $B$ à partir du moment en $A$.

**Raisonnement.** Démonstration directe : on écrit le moment en $B$, puis on passe par $A$ avec la relation de Chasles.

:::: calcul Du point A au point B
- [3] On coupe chaque vecteur en deux :

  $$\vec{M}_B = \sum_i \overrightarrow{BC_i} \wedge \vec{F}_i = \sum_i (\overrightarrow{BA} + \overrightarrow{AC_i}) \wedge \vec{F}_i$$

- [4] On développe ; $\overrightarrow{BA}$ est le même dans tous les termes :

  $$\vec{M}_B = \overrightarrow{BA} \wedge \sum_i \vec{F}_i + \sum_i \overrightarrow{AC_i} \wedge \vec{F}_i$$

- [1] La première somme est $\vec{R}$, la seconde est $\vec{M}_A$ :

  $$\vec{M}_B = \vec{M}_A + \overrightarrow{BA} \wedge \vec{R}$$

::::

**En plan.** $\overrightarrow{BA}$ a pour coordonnées $(x_A - x_B \,; y_A - y_B)$. La composante sur $\vec{z}$ de son produit vectoriel avec $\vec{R}$ est $(x_A - x_B)\,R_y - (y_A - y_B)\,R_x$.

**Conclusion.** La résultante et le moment en un seul point donnent le moment partout, en N·m.

**Source.** [Michaël Baudoin, *Modélisation des actions mécaniques*, université de Lille, partie « Théorème de transport du moment »](https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/michael_baudoin/C3MI.pdf)

:::

## Le principe fondamental de la statique en plan

Pour un solide en équilibre, avec toutes les actions extérieures :

$$\sum \vec{F}_{\text{ext}} = \vec{0} \quad \text{et} \quad \sum M_{A}(\vec{F}_{\text{ext}}) = 0$$

soit, en projection sur les axes :

$$\sum X = 0 \qquad \sum Y = 0 \qquad \sum M_A = 0$$

Ce principe ne se démontre pas : c'est une loi de la physique, vérifiée par l'expérience. On démontre en revanche que le choix du point $A$ est libre.

**Ce que cela représente.**

- **Données.** Une poutre de 1 m, tenue en $A$ et en $B$, porte 1200 N à 0,3 m de $A$ (exercice 3).
- **Méthode.** On écrit les moments en $A$, où passe l'action inconnue de $A$ : son bras de levier est nul. Il reste $1 \times Y_B - 0{,}3 \times 1200 = 0$.
- **Résultat.** $Y_B = 360$ N, puis $Y_A = 1200 - 360 = 840$ N avec la somme des forces.
- **Interprétation.** Un point bien choisi donne une équation à une seule inconnue. On prend celui où passent le plus d'inconnues.

::: demonstration Un seul point suffit

**Données.** Un solide pour lequel $\sum \vec{F}_{\text{ext}} = \vec{0}$ et $\sum \vec{M}_A = \vec{0}$ en un point $A$. Soit $B$ un autre point.

**On cherche.** La somme des moments en $B$.

**Raisonnement.** Démonstration directe : on applique la relation de transport à la somme des actions extérieures.

:::: calcul La somme des moments en B
- [3] On change de point pour la somme de toutes les actions :

  $$\sum \vec{M}_B = \sum \vec{M}_A + \overrightarrow{BA} \wedge \sum \vec{F}_{\text{ext}}$$

- [4] Les deux sommes de droite sont nulles :

  $$\sum \vec{M}_B = \vec{0} + \overrightarrow{BA} \wedge \vec{0}$$

- [1] Le produit vectoriel avec le vecteur nul est nul :

  $$\sum \vec{M}_B = \vec{0}$$

::::

**Conclusion.** Écrire les moments en un deuxième point ne donne pas de quatrième équation indépendante : c'est un contrôle. Le PFS plan donne trois équations par solide, pas davantage.

**Source.** [Michaël Baudoin, *Principe fondamental de la statique*, université de Lille, partie « Principe fondamental de la statique (PFS) »](https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/michael_baudoin/C4MI.pdf)

:::

## Le degré d'hyperstatisme

Le nombre d'inconnues en trop se compte avant tout calcul :

$$h = r - 3p + m$$

Par exemple, une poutre immobile sur une pivot et deux appuis simples a $h = (2 + 1 + 1) - 3 \times 1 + 0 = 1$.

**Ce que cela représente.**

- **Données.** Une poutre posée sur trois appuis simples, sans pivot : $r = 3$ et $p = 1$.
- **Méthode.** Aucun appui ne retient la poutre selon $x$ : elle peut glisser, donc $m = 1$.
- **Résultat.** $h = 3 - 3 \times 1 + 1 = 1$.
- **Interprétation.** Trois inconnues pour trois équations ne suffisent pas à conclure. L'équation sur $x$ ne contient aucune inconnue : il en reste deux pour trois réactions verticales.

::: demonstration Compter les équations utiles

**Données.** Un montage plan de $p$ pièces, avec des liaisons parfaites. Il a $r$ inconnues statiques et $m$ mobilités.

**On cherche.** Le nombre $h$ d'inconnues que les équations ne peuvent pas donner.

**Raisonnement.** Démonstration directe : on compte les équations, on retire celles qui ne contiennent aucune inconnue de liaison, puis on compare au nombre d'inconnues.

**Étape 1, les équations.** Le PFS plan donne trois équations pour chaque pièce isolée, donc $3p$ en tout.

**Étape 2, les équations sans inconnue.** Une mobilité est un mouvement qu'aucune liaison n'empêche. Une liaison parfaite n'exerce aucune action dans ce mouvement. Chaque mobilité donne ainsi une équation sans inconnue de liaison : elle porte seulement sur les charges. Il reste $3p - m$ équations utiles, indépendantes les unes des autres (résultat admis).

**Étape 3, la comparaison.** Chaque équation utile donne au plus une inconnue. L'excédent est donc :

$$h = r - (3p - m)$$

On enlève les parenthèses :

$$h = r - 3p + m$$

**Conclusion.** $h$ est un nombre entier sans unité, positif ou nul. S'il vaut 0, la statique donne toutes les inconnues ; sinon, il manque $h$ équations, que la RDM apporte.

**Source.** [Zeinab Awada, *Dimensionnement des structures*, chapitre 1, université Lyon 1, partie « Systèmes isostatique et hyperstatique »](https://moodle.univ-lyon1.fr/pluginfile.php/2666881/mod_folder/content/0/Chapitre1.pdf) pour une structure immobile ; [Michaël Baudoin, *Mécanique et ingénierie*, université de Lille, partie « Degré d'hyperstatisme d'un mécanisme »](https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/michael_baudoin/Cours_compressed.pdf) pour le rôle des mobilités.

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\vec{R}$ | résultante d'une action mécanique, en N | effort d'un vérin sur un bras |
| $M_A$ | moment en $A$, en N·m | effet d'une clé de serrage |
| $d$ | bras de levier, en m | distance entre l'axe d'une pivot et la ligne d'action de la charge |
| $X, Y, M$ | inconnues statiques d'une liaison plane | action d'une pivot : $X$ et $Y$ |
| $r$ | nombre total d'inconnues statiques | 3 pour une pivot et un appui simple |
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

Ce cours termine le fil 1. Depuis la 3ème, on écrivait « les forces se compensent ». On ajoute ici la seconde moitié de l'équilibre, **les moments se compensent**, et l'on remplace les supports par des liaisons.

Les outils mathématiques sont ceux du cours sur les [torseurs](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) (produit vectoriel, transport) et de l'[algèbre linéaire](../../mathematiques/fil-2-geometrie-vecteurs/algebre-lineaire.md) quand le système d'équations grandit. Le [frottement](frottement-adherence.md) vu en Terminale s'y ajoute dès qu'une liaison n'est plus parfaite.

# Exemple travaillé

**Un bras de grue de 1,5 m est articulé en $O$ sur le bâti par une liaison pivot.** Un vérin vertical, articulé à ses deux bouts, le pousse en $A$ à 0,4 m de $O$. Une charge de 2000 N est suspendue en $B$, à l'extrémité.

Le bras est horizontal et immobile. On néglige les poids du bras et du vérin. On cherche l'effort du vérin et l'action de la pivot.

**Étape 1, isoler le solide.** On isole le bras. Les actions extérieures sont exercées par le bâti (pivot en $O$), le vérin (en $A$) et la charge (en $B$).

**Étape 2, faire le bilan des actions extérieures.** La pivot en $O$ apporte deux inconnues, $X_O$ et $Y_O$. Le vérin est une **bielle** : une pièce articulée à ses deux bouts et chargée nulle part ailleurs. Son action est donc dirigée selon son axe, ici verticale, de valeur inconnue $F$.

La charge est connue : 2000 N vers le bas. On a trois inconnues, $r = 3$, pour une seule pièce immobile : $h = 3 - 3 \times 1 + 0 = 0$. Le problème est isostatique.

**Étape 3, écrire l'équation des moments en $O$.** On choisit $O$ parce que les deux inconnues de la pivot y passent : elles disparaissent de l'équation. Avec $a = OA = 0{,}4$ m, $L = OB = 1{,}5$ m et $P = 2000$ N, le vérin fait tourner le bras dans le sens trigonométrique autour de $O$, la charge dans le sens horaire :

$$a\,F - L\,P = 0$$

On ajoute $L\,P$ aux deux membres, puis on divise par $a$ :

$$F = \frac{L\,P}{a} = \frac{1{,}5 \times 2000}{0{,}4} = 7500 \text{ N}$$

**Étape 4, écrire les équations de résultante.** Sur $\vec{x}$, le vérin et la charge sont verticaux, sans composante horizontale : $X_O = 0$. Sur $\vec{y}$, dirigé vers le haut :

$$Y_O + F - P = 0$$

On isole $Y_O$ :

$$Y_O = P - F = 2000 - 7500 = -5500 \text{ N}$$

Le signe négatif indique que la pivot tire le bras vers le bas, avec 5500 N.

**Étape 5, contrôler en un autre point.** On écrit les moments en $B$, un point qui n'a pas servi. La pivot est à 1,5 m et le vérin à 1,1 m de $B$ :

$$-1{,}5 \times (-5500) - 1{,}1 \times 7500 = 8250 - 8250 = 0$$

La somme des moments est bien nulle.

![Bras de grue isolé, échelle 1 cm pour 1000 N : pivot O, vérin en A à 0,4 m (7500 N vers le haut), charge en B à 1,5 m (2000 N vers le bas), réaction de la pivot 5500 N vers le bas](img/stq-graphe-ex.svg)

**Sur le schéma.**

- **Flèche du vérin.** Elle est presque quatre fois plus longue que celle de la charge : le bras de levier du vérin est plus court, ce qui multiplie l'effort par $1{,}5 / 0{,}4 = 3{,}75$.
- **Pivot.** Elle tire le bras vers le bas : sans elle, le bras basculerait autour de $A$.
- **Interprétation.** Pour lever 2000 N, le vérin fournit 7500 N et l'axe de la pivot reprend 5500 N. On les dimensionne avec ces efforts, pas avec la charge.

# Pièges classiques

> **Piège classique** : oublier l'équation des moments.
>
> - **Copie fautive.** « La poutre de 1 m porte 1200 N sur deux appuis, donc chaque appui porte 600 N. »
> - **Diagnostic.** La somme des forces est nulle, mais la charge est à 0,3 m de $A$, pas au milieu : la poutre tournerait.
> - **Correction.** Les moments en $A$ donnent $Y_B = 0{,}3 \times 1200 = 360$ N, puis $Y_A = 840$ N (exercice 3).

> **Piège n°2** : se tromper de bras de levier.
>
> - **Copie fautive.** « Je tire avec 150 N à 60° d'une clé de 0,25 m : $M = 150 \times 0{,}25 = 37{,}5$ N·m. »
> - **Diagnostic.** 0,25 m est la distance au point d'application, pas à la ligne d'action.
> - **Correction.** Le bras de levier vaut $0{,}25 \times \sin 60° \approx 0{,}2165$ m, et le moment 32,5 N·m environ (exercice 1).

> **Piège n°3** : écrire les moments en un point mal choisi.
>
> - **Copie fautive.** « Pour le bras de grue, les moments en $B$ donnent $-1{,}5\,Y_O - 1{,}1\,F = 0$ : deux inconnues, je suis bloqué. »
> - **Diagnostic.** L'équation est juste, mais aucune inconnue ne passe par $B$.
> - **Correction.** On écrit les moments en $O$, où passent $X_O$ et $Y_O$ : il ne reste que $F$.

> **Piège n°4** : oublier les mobilités dans $h$.
>
> - **Copie fautive.** « Une poutre sur trois appuis simples a trois inconnues, donc $h = 3 - 3 = 0$ : elle est isostatique. »
> - **Diagnostic.** Aucun appui simple ne retient la poutre selon $x$ : elle peut glisser, $m = 1$.
> - **Correction.** $h = 3 - 3 + 1 = 1$ : le montage est hyperstatique.

> **Piège n°5** : effacer un signe négatif.
>
> - **Copie fautive.** « $Y_O = -5500$ N. Une force est positive, donc la pivot pousse le bras vers le haut avec 5500 N. »
> - **Diagnostic.** $Y_O$ est une composante sur $\vec{y}$. Son signe donne le sens.
> - **Correction.** La force vaut 5500 N, vers le bas. Contrôle : $-5500 + 7500 - 2000 = 0$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le moment d'une clé de serrage

**Difficulté : 1/5**

**Énoncé.** Un opérateur serre un écrou avec une clé. Il applique une force de 150 N à 0,25 m du centre $O$ de l'écrou, perpendiculairement au manche, dans le sens horaire.

1. Calculer le moment de la force en $O$.
2. Le même opérateur tire maintenant avec 150 N, toujours dans le sens horaire, mais à 60° du manche. Que devient le moment ?

**Solution**

1. **Force perpendiculaire.** Le bras de levier vaut 0,25 m : $M_O = -150 \times 0{,}25 = -37{,}5$ N·m, négatif car la rotation est horaire.
2. **Force inclinée.** Le bras de levier n'est plus que $d = 0{,}25 \times \sin 60° \approx 0{,}2165$ m : $M_O \approx -150 \times 0{,}2165 \approx -32{,}5$ N·m.

::: demonstration

**Données.** $F = 150$ N ; $OA = 0{,}25$ m ; rotation horaire ; angle de 90°, puis de 60° avec le manche.

**On cherche.** Le moment $M_O$ dans les deux cas.

**Raisonnement.** Démonstration directe : le moment vaut la force fois le bras de levier, distance de $O$ à la ligne d'action, avec le signe du sens de rotation.

**Étape 1, le bras de levier.** On note $\alpha$ l'angle entre la force et le manche, et $H$ le pied de la perpendiculaire menée de $O$ à la ligne d'action.

:::: calcul Le moment selon l'angle
- [3] Dans le triangle $OHA$, rectangle en $H$, le côté opposé à l'angle $\alpha$ est $OH$ :

  $$d = OH = OA \sin\alpha$$

- [4] La rotation est horaire, le moment est donc négatif :

  $$M_O = -F \times d$$

- [1] On remplace $d$ :

  $$M_O = -F \times OA \sin\alpha$$

::::

**Étape 2, les deux cas.** Pour 90°, le sinus vaut 1 :

$$M_O = -150 \times 0{,}25 \times 1 = -37{,}5 \text{ N·m}$$

Pour 60°, il vaut environ 0,866 :

$$M_O \approx -150 \times 0{,}25 \times 0{,}866 \approx -32{,}5 \text{ N·m}$$

**Conclusion.** Le moment vaut 37,5 N·m en sens horaire quand on tire perpendiculairement, et seulement 32,5 N·m environ à 60°.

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
- **Interprétation.** À force égale, on serre le plus fort en tirant perpendiculairement au manche.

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

**On cherche.** Les moments $M_O$, $M_Q$ et $M_P$.

**Raisonnement.** Démonstration directe : on écrit les deux formules avec les symboles, puis on remplace par les coordonnées.

**Formule 1, le moment d'une force.** Pour une force $\vec{R} = (R_x \,; R_y)$ appliquée en $A$, le moment en un point $B$ vaut :

$$M_B = (x_A - x_B)\,R_y - (y_A - y_B)\,R_x$$

**Formule 2, le transport de $O$ vers $Q$.** On part du moment en $O$ :

$$M_Q = M_O + (x_O - x_Q)\,R_y - (y_O - y_Q)\,R_x$$

**En $O(0 ; 0)$.**

$$M_O = (0{,}2 - 0) \times 0 - (0{,}1 - 0) \times 600 = -60 \text{ N·m}$$

**En $Q(0{,}2 ; 0)$, par transport depuis $O$.**

$$M_Q = -60 + (0 - 0{,}2) \times 0 - (0 - 0) \times 600 = -60 \text{ N·m}$$

**En $P(0{,}5 ; 0{,}1)$.**

$$M_P = (0{,}2 - 0{,}5) \times 0 - (0{,}1 - 0{,}1) \times 600 = 0$$

**Conclusion.** $M_O = M_Q = -60$ N·m et $M_P = 0$ N·m. Le moment dépend de la distance du point à la ligne d'action et du côté où il se trouve. $O$ et $Q$ sont à la même distance, du même côté.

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

   $$1 \times Y_B - 0{,}3 \times 1200 = 0 \quad \text{donc} \quad Y_B = 360 \text{ N}$$

   Résultante sur $\vec{x}$ : $X_A = 0$. Résultante sur $\vec{y}$ :

   $$Y_A + Y_B - 1200 = 0 \quad \text{donc} \quad Y_A = 1200 - 360 = 840 \text{ N}$$

2. $r = 2 + 1 = 3$ inconnues, $p = 1$ pièce, $m = 0$ :

   $$h = 3 - 3 \times 1 + 0 = 0$$

   Le montage est isostatique.

3. Avec un troisième appui, $r = 4$ et $h = 4 - 3 = 1$ : le montage est hyperstatique de degré 1. Les trois équations du PFS ne suffisent plus pour quatre inconnues ; la répartition dépend de la façon dont la poutre fléchit et de la hauteur exacte des appuis. Le cours sur les [poutres hyperstatiques](../../resistance-des-materiaux/fil-4-stabilite-energie/poutres-hyperstatiques.md) la calcule.

::: demonstration

**Données.** $L = AB = 1$ m ; charge $F = 1200$ N en $C$, avec $a = AC = 0{,}3$ m.

**On cherche.** $X_A$, $Y_A$, $Y_B$ et le degré $h$.

**Raisonnement.** Démonstration directe : on isole la poutre, puis le PFS en moment et en résultante donne les réactions.

**Système isolé.** La poutre $AB$.

**Bilan des actions extérieures.**

- pivot en $A$ : $(X_A ; Y_A)$, moment nul en $A$ ;
- appui simple en $B$, normale $\vec{y}$ : $(0 ; Y_B)$ ;
- charge en $C$ : $(0 ; -F)$.

**PFS, moments en $A$.**

Chaque moment vaut la force multipliée par son bras de levier. $Y_B$ fait tourner la poutre dans le sens trigonométrique autour de $A$. La charge la fait tourner dans le sens horaire : son moment est négatif.

$$\sum M_A = 0 \;:\; L \, Y_B - a \, F = 0$$

On ajoute $a \, F$ aux deux membres :

$$L \, Y_B = a \, F$$

On divise les deux membres par $L$ :

$$Y_B = \frac{a \, F}{L}$$

**PFS, résultante.** Sur l'horizontale, aucune charge :

$$\sum X = 0 \;:\; X_A = 0$$

Sur la verticale :

$$\sum Y = 0 \;:\; Y_A + Y_B - F = 0$$

On retranche $Y_B$ et on ajoute $F$ aux deux membres :

$$Y_A = F - Y_B$$

**Application numérique.** On remplace par les valeurs :

$$Y_B = \frac{0{,}3 \times 1200}{1} = 360 \text{ N}$$

Puis l'autre appui :

$$Y_A = 1200 - 360 = 840 \text{ N}$$

**Contrôle par les moments en $B$.** $Y_A$ est à 1 m de $B$, la charge à 0,7 m :

$$\sum M_B = -1 \times 840 + 0{,}7 \times 1200 = -840 + 840 = 0$$

**Hyperstatisme.** La poutre est seule et immobile : $p = 1$ et $m = 0$.

- Avec deux supports, $r = 3$ et $h = 3 - 3 \times 1 + 0 = 0$.
- Avec trois supports, $r = 4$ et $h = 4 - 3 \times 1 + 0 = 1$.

**Conclusion.** $X_A = 0$ N, $Y_A = 840$ N et $Y_B = 360$ N. Avec un troisième appui, le montage devient hyperstatique de degré 1.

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

![1. Poutre sur une pivot en A et un appui en B, charge 1200 N à 0,3 m, troisième appui en pointillés. 2. Poutre isolée, 1 cm pour 250 N : Y_A = 840 N et Y_B = 360 N vers le haut ; h = 0 avec deux appuis, h = 1 avec trois](img/stq-graphe-ex2.svg)

**Sur le schéma.**

- **Appuis $A$ et $B$.** L'appui le plus proche de la charge porte le plus. $A$, à 0,3 m, porte 840 N ; $B$, à 0,7 m, porte 360 N.
- **Rapport.** Les réactions sont dans le rapport inverse des distances, $840 / 360 = 0{,}7 / 0{,}3$.
- **Troisième appui.** En pointillés, il n'apporte aucune équation nouvelle mais une inconnue de plus.
- **Interprétation.** C'est ce que compte $h = 1$ : une inconnue de trop pour la statique seule.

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

**Raisonnement.** Démonstration directe : on isole le bras et on écrit les trois équations du PFS plan. On prend les moments en $A$, où passent les deux forces inconnues.

**Étape 1, la résultante.** Sur $\vec{x}$, aucune force connue n'est horizontale : $X_A = 0$. Sur $\vec{y}$ :

$$Y_A - P - F = 0$$

On ajoute $P + F$ aux deux membres :

$$Y_A = P + F$$

**Étape 2, les moments en $A$.** Les deux charges font tourner le bras dans le sens horaire autour de $A$ :

$$M_A - \frac{AB}{2} \, P - AB \times F = 0$$

On isole $M_A$ :

$$M_A = \frac{AB}{2} \, P + AB \times F$$

**Étape 3, application numérique.** On remplace dans la première formule :

$$Y_A = 60 + 500 = 560 \text{ N}$$

Puis dans la seconde :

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
- **Interprétation.** La charge en bout de bras donne 400 N·m sur 424. La soudure reprend ce moment en plus de l'effort vertical.

## Exercice 5 — Un bras retenu par un tirant

**Difficulté : 4/5**

**Énoncé.** Un bras horizontal $OB$ de 1,2 m est articulé au mur en $O$ par une liaison pivot. Il porte 1 500 N en $B$. Un tirant le retient : c'est une barre articulée à ses deux bouts, accrochée au bras en $C$ à 0,8 m de $O$. Il remonte vers le mur en faisant 30° avec le bras.

Les poids du bras et du tirant sont négligés ; $\vec{x}$ va de $O$ vers $B$, $\vec{y}$ vers le haut.

1. Pourquoi l'action du tirant est-elle dirigée selon son axe ?
2. Calculer la tension $T$ du tirant.
3. Calculer les composantes $X_O$ et $Y_O$ de l'action de la pivot. Interpréter leurs signes.

**Solution**

1. **Tirant.** Il ne reçoit que deux forces, une à chaque bout. Il est en équilibre : elles sont opposées et portées par la même droite, celle qui passe par ses deux points d'attache.
2. **Tension.** Moments en $O$ : $0{,}8 \times T\sin 30° = 1{,}2 \times 1\,500$. Comme $\sin 30° = 0{,}5$, on trouve $T = 1\,800 / 0{,}4 = 4\,500$ N.
3. **Pivot.** Sur $\vec{x}$, $X_O = T\cos 30° \approx 3\,897{,}1$ N : le mur repousse le bras. Sur $\vec{y}$, $Y_O = 1\,500 - T\sin 30° = -750$ N : la pivot tire le bras vers le bas.

::: demonstration

**Données.** $OB = 1{,}2$ m ; $OC = 0{,}8$ m ; $F = 1\,500$ N en $B$ ; tirant à 30° du bras.

**On cherche.** $T$, $X_O$ et $Y_O$.

**Raisonnement.** Démonstration directe : PFS plan sur le bras isolé, moments pris en $O$ pour éliminer les deux inconnues de la pivot.

**Étape 1, les coordonnées du tirant.** On note $\alpha$ son angle avec le bras. Il tire de $C$ vers le mur et vers le haut :

$$\vec{T} \begin{pmatrix} -T\cos\alpha \\ T\sin\alpha \end{pmatrix}$$

**Étape 2, les équations.** On prend les moments en $O$, puis les deux résultantes.

:::: calcul De la tension à la pivot
- [3] En $O$, seule la composante verticale de $\vec{T}$ a un bras de levier, égal à $OC$ :

  $$OC \times T\sin\alpha - OB \times F = 0$$

- [4] On ajoute $OB \times F$, puis on divise par $OC \sin\alpha$, qui n'est pas nul :

  $$T = \frac{OB \times F}{OC \sin\alpha}$$

- [3] La somme des forces sur $\vec{x}$, puis sur $\vec{y}$, est nulle :

  $$X_O - T\cos\alpha = 0 \qquad Y_O + T\sin\alpha - F = 0$$

- [1] On isole les deux inconnues :

  $$X_O = T\cos\alpha \qquad Y_O = F - T\sin\alpha$$

::::

**Étape 3, application numérique.** On commence par la tension :

$$T = \frac{1{,}2 \times 1\,500}{0{,}8 \times 0{,}5} = 4\,500 \text{ N}$$

On la remplace dans les deux autres formules :

$$X_O = 4\,500 \times \cos 30° \approx 3\,897{,}1 \text{ N} \qquad Y_O = 1\,500 - 2\,250 = -750 \text{ N}$$

**Conclusion.** Le tirant porte 4 500 N, trois fois la charge. La pivot pousse le bras vers $B$ avec 3 897,1 N environ et le tire vers le bas avec 750 N.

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
- **Interprétation.** Le tirant porte trois fois la charge. Accroché en $B$ avec le même angle, il ne porterait plus que $1\,500 / \sin 30° = 3\,000$ N ; plus redressé, moins encore.

## Exercice 6 — Plaque sur trois appuis

**Difficulté : 4/5**

Une plaque de 300 × 200 mm, de poids 520 N, est posée sur trois appuis ponctuels d'un montage de contrôle : $A_1(30 ; 30)$, $A_2(270 ; 30)$ et $A_3(150 ; 170)$, en millimètres. Son centre de gravité est en $G(150 ; 100)$. Les appuis sont parfaits et toutes les forces sont verticales.

![Plaque de 520 N sur trois appuis, vue de dessus cotée en mm : A1 (30 ; 30), A2 (270 ; 30), A3 (150 ; 170), G (150 ; 100) ; vue de face de la plaque sur ses trois touches](img/stq-montage.svg)

1. L'axe $\vec{z}$ est vertical. Combien d'équations utiles le PFS fournit-il quand toutes les forces sont parallèles à $\vec{z}$ ? En déduire que le montage est isostatique.
2. Calculer les actions $R_1$, $R_2$ et $R_3$ des trois appuis.
3. On ajoute un quatrième appui. Que devient le degré d'hyperstatisme ? Quelle conséquence pour la qualité de la mise en position ?

**Solution**

1. Dans l'espace, le PFS donne six équations. Ici, trois s'écrivent $0 = 0$ : les résultantes sur $\vec{x}$ et $\vec{y}$, et le moment autour de $\vec{z}$. Il en reste trois utiles : la résultante sur $\vec{z}$ et les moments autour de $\vec{x}$ et de $\vec{y}$.

   Trois appuis, trois inconnues : $h = 3 - 3 = 0$, le montage est isostatique. C'est la face principale d'une mise en position isostatique.

2. On écrit les moments autour de l'axe $A_1A_2$ (la droite $y = 30$ mm) : $R_1$ et $R_2$ y passent et disparaissent. $G$ est à $100 - 30 = 70$ mm de cet axe, $A_3$ à $170 - 30 = 140$ mm :

   $$R_3 \times 140 = 520 \times 70 \quad \text{donc} \quad R_3 = 260 \text{ N}$$

   $G$ et $A_3$ sont sur l'axe de symétrie $x = 150$ mm, et $A_1$, $A_2$ sont symétriques par rapport à cet axe : $R_1 = R_2$. La résultante donne :

   $$R_1 + R_2 + 260 = 520 \quad \text{donc} \quad R_1 = R_2 = 130 \text{ N}$$

3. Avec quatre appuis, $h = 4 - 3 = 1$ : le montage est hyperstatique de degré 1. Une plaque rigide ne touche les quatre appuis que si leurs sommets et la face posée sont parfaitement plans. Sinon, elle repose sur trois d'entre eux.

   L'appui qui ne porte pas dépend des défauts de la pièce : la position change d'une pièce à l'autre. C'est pourquoi une mise en position isostatique garde trois touches sur la face principale.

::: demonstration

**Données.** Plaque isolée, de poids $P = 520$ N. En millimètres : $G(150 \,;\, 100)$, $A_1(30 \,;\, 30)$, $A_2(270 \,;\, 30)$, $A_3(150 \,;\, 170)$. Les réactions poussent vers le haut, le poids vers le bas.

**On cherche.** $R_1$, $R_2$ et $R_3$.

**Raisonnement.** Démonstration directe : le PFS pour des forces parallèles à $\vec{z}$ donne un système de trois équations, résolu par combinaisons de lignes.

**Étape 1, les équations.** On note $x_i$ et $y_i$ les coordonnées de l'appui $A_i$. La résultante sur $\vec{z}$ est nulle :

$$R_1 + R_2 + R_3 = P$$

Autour de l'axe $(O, \vec{x})$, les bras de levier sont les ordonnées :

$$y_1\,R_1 + y_2\,R_2 + y_3\,R_3 = y_G\,P$$

Autour de l'axe $(O, \vec{y})$, ce sont les abscisses. On a changé tous les signes, ce qui ne change pas les solutions :

$$x_1\,R_1 + x_2\,R_2 + x_3\,R_3 = x_G\,P$$

**Étape 2, éliminer $R_1$.** On retranche $y_1$ fois la première équation de la deuxième. Comme $y_1 = y_2$, les termes en $R_1$ et en $R_2$ disparaissent :

$$(y_3 - y_1)\,R_3 = (y_G - y_1)\,P$$

On retranche $x_1$ fois la première équation de la troisième :

$$(x_2 - x_1)\,R_2 + (x_3 - x_1)\,R_3 = (x_G - x_1)\,P$$

**Étape 3, application numérique.** La première des deux relations devient $140\,R_3 = 70 \times 520 = 36\,400$ :

$$R_3 = \frac{36\,400}{140} = 260 \text{ N}$$

La seconde devient $240\,R_2 + 120 \times 260 = 120 \times 520$, soit $240\,R_2 = 62\,400 - 31\,200 = 31\,200$ :

$$R_2 = \frac{31\,200}{240} = 130 \text{ N}$$

La résultante donne le dernier appui :

$$R_1 = 520 - 130 - 260 = 130 \text{ N}$$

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

- **Vue de dessus.** $G$ est à mi-distance entre l'axe $A_1A_2$ et l'appui $A_3$. $A_3$ porte donc 260 N à lui seul ; $A_1$ et $A_2$ se partagent les 260 N restants.
- **Vue de face.** La flèche du milieu est deux fois plus longue que les deux autres ; les trois réunies équilibrent le poids.
- **Interprétation.** Rapprocher $G$ de l'axe $A_1A_2$ déchargerait $A_3$ ; si $G$ sortait du triangle $A_1A_2A_3$, le calcul donnerait une réaction négative. Un appui ne peut pas tirer : la plaque basculerait.

## Exercice 7 — Limiter la course d'un palan sur une poutre (exercice pivot : placer les butées)

**Difficulté : 5/5**

**Énoncé.** Une poutre $AB$ de 2 m, de poids 400 N appliqué en son milieu, repose en $A$ sur une liaison pivot et en $B$ sur un appui simple. Un palan, un appareil de levage, roule lentement le long de la poutre. Avec sa charge, il pèse 3 000 N.

On note $x$ la distance du palan à $A$, en mètres. Chaque support est garanti pour 3 000 N au plus. On cherche où placer les butées, les cales qui arrêtent le palan en fin de course.

![Exercice 7 : poutre AB de 2 m sur une pivot en A et un appui simple en B ; poids 400 N au milieu ; palan et sa charge, 3 000 N, à la distance x de A ; supports limités à 3 000 N](img/stq-palan.svg)

**Rappel.** [Un système linéaire](../../mathematiques/fil-2-geometrie-vecteurs/algebre-lineaire.md) de trois équations à trois inconnues s'écrit avec une matrice. Il a une solution unique si le déterminant de cette matrice n'est pas nul. Pour une matrice triangulaire, le déterminant est le produit des termes de la diagonale.

**Rappel.** [Une fonction affine](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) $x \mapsto a\,x + b$ a pour courbe une droite. Elle croît si $a > 0$ et décroît si $a < 0$.

1. Écrire le PFS de la poutre sous la forme d'un système linéaire en $X_A$, $Y_A$ et $Y_B$. A-t-il une solution unique ?
2. Exprimer $Y_A$ et $Y_B$ en fonction de $x$.
3. Pour quelles positions $x$ les deux supports restent-ils sous 3 000 N ?
4. Placer les butées.

**Solution**

1. **Système.** $X_A = 0$ ; $Y_A + Y_B = 3\,400$ ; $2\,Y_B = 400 + 3\,000\,x$ (moments en $A$). Le déterminant vaut 2, non nul : solution unique, le montage est isostatique.
2. **Réactions.** $Y_B(x) = 200 + 1\,500\,x$ et $Y_A(x) = 3\,200 - 1\,500\,x$ : deux fonctions affines, l'une croissante, l'autre décroissante.
3. **Limites.** $Y_B \leq 3\,000$ donne $x \leq 2\,800 / 1\,500 \approx 1{,}867$ m. $Y_A \leq 3\,000$ donne $x \geq 200 / 1\,500 \approx 0{,}133$ m. Au centimètre, on arrondit vers l'intérieur : de 0,14 m à 1,86 m.
4. **Butées.** À 0,15 m, $Y_A = 2\,975$ N ; à 1,85 m, $Y_B = 2\,975$ N. La marge est de 25 N, soit moins de 1 % : elle ne vaut que pour un déplacement sans à-coup.

**Décision : placer les butées du palan à 0,15 m et à 1,85 m de A ; aucun support ne dépasse alors 2 975 N.**

::: demonstration

**Données.** $AB = 2$ m ; poids $P = 400$ N au milieu ; palan et sa charge, $F = 3\,000$ N, à la distance $x$ de $A$ ; limite des supports 3 000 N.

**On cherche.** $Y_A(x)$, $Y_B(x)$ et la plage de $x$ admissible.

**Raisonnement.** Démonstration directe : PFS plan sur la poutre isolée, résolu comme un système linéaire, puis deux inéquations affines.

**Étape 1, le système.** On note $L = AB$ et $Y_{\max}$ la limite des supports. On écrit la résultante sur $\vec{x}$, sur $\vec{y}$, puis les moments en $A$ :

$$\begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 1 \\ 0 & 0 & L \end{pmatrix} \begin{pmatrix} X_A \\ Y_A \\ Y_B \end{pmatrix} = \begin{pmatrix} 0 \\ P + F \\ P\,L / 2 + F\,x \end{pmatrix}$$

La matrice est triangulaire, son déterminant vaut $1 \times 1 \times L = L$. Il n'est pas nul : la solution est unique.

**Étape 2, la résolution.** On remonte depuis la dernière ligne.

:::: calcul Les deux réactions
- [3] La dernière ligne donne $L\,Y_B = P\,L / 2 + F\,x$. On divise par $L$ :

  $$Y_B = \frac{P}{2} + \frac{F}{L}\,x$$

- [4] La deuxième ligne donne $Y_A = P + F - Y_B$. On remplace $Y_B$ :

  $$Y_A = \frac{P}{2} + F - \frac{F}{L}\,x$$

- [1] Avec $P = 400$ N, $F = 3\,000$ N et $L = 2$ m :

  $$Y_B = 200 + 1\,500\,x \qquad Y_A = 3\,200 - 1\,500\,x$$

::::

**Étape 3, les inéquations.** On veut $Y_B \leq Y_{\max}$ et $Y_A \leq Y_{\max}$.

:::: calcul La plage permise
- [3] Pour le support $B$, on retranche 200, puis on divise par 1 500, qui est positif :

  $$200 + 1\,500\,x \leq 3\,000 \quad \text{donc} \quad x \leq \frac{2\,800}{1\,500}$$

- [4] Pour le support $A$, on ajoute $1\,500\,x$ et on retranche 3 000 des deux côtés, puis on divise :

  $$3\,200 - 1\,500\,x \leq 3\,000 \quad \text{donc} \quad x \geq \frac{200}{1\,500}$$

- [1] La plage va donc, en mètres, de 0,133 à 1,867 environ :

  $$\frac{200}{1\,500} \leq x \leq \frac{2\,800}{1\,500}$$

::::

**Étape 4, les butées.** On les place à l'intérieur de la plage. En $x = 0{,}15$ m, $Y_A = 3\,200 - 225 = 2\,975$ N. En $x = 1{,}85$ m, $Y_B = 200 + 2\,775 = 2\,975$ N.

**Conclusion.** Au centimètre, le palan doit rester entre 0,14 m et 1,86 m. Des butées à 0,15 m et 1,85 m gardent les deux supports sous 3 000 N.

:::

```python run
from math import ceil, floor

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
print(f"limites : {fr(x_min, 3)} m et {fr(x_max, 3)} m")
inner_min = ceil(x_min * 100) / 100   # rounded to the safe side
inner_max = floor(x_max * 100) / 100
print(f"au centimètre : de {fr(inner_min)} m à {fr(inner_max)} m")
for stop in STOPS_M:
    _, y_a, y_b = reactions(stop)
    print(f"butée à {fr(stop)} m : Y_A = {fr(y_a, 0)} N, Y_B = {fr(y_b, 0)} N")
```

![Exercice 7 : réactions de la poutre selon la position x du palan ; Y_A = 3 200 − 1 500 x décroît, Y_B = 200 + 1 500 x croît ; limite 3 000 N ; plage admissible de ≈ 0,133 à ≈ 1,867 m, soit de 0,14 à 1,86 m au centimètre ; butées à 0,15 m et 1,85 m, où la réaction la plus chargée vaut 2 975 N](img/stq-palan-graphe.svg)

**Sur le graphe.**

- **Droite bleue.** $Y_A(x)$, qui décroît : la pivot est la plus chargée quand le palan est près de $A$.
- **Droite orange.** $Y_B(x)$, qui croît : l'appui est le plus chargé quand le palan est près de $B$.
- **Tirets rouges.** La limite de 3 000 N ; chaque droite la franchit à un bout de la poutre.
- **Bande verte.** La plage de 0,133 à 1,867 m environ ; les butées à 0,15 et 1,85 m sont à l'intérieur.
- **Interprétation.** Le poids propre de la poutre charge les deux supports de 200 N chacun : c'est lui qui interdit les derniers centimètres de chaque bout.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une force de 300 N est perpendiculaire à un levier, à 0,4 m de l'axe. Calculez la valeur de son moment autour de l'axe.
2. Dans le plan, combien d'inconnues statiques apporte un encastrement ? Citez-les.
3. Yanis affirme : « Si la somme des forces est nulle, la pièce est en équilibre. » Vrai ou faux ? Justifiez par une phrase.
4. Une poutre immobile repose sur une pivot et trois appuis simples. Calculez son degré d'hyperstatisme.
5. Cette question vient du cours de 3ème sur le poids. Calculez le poids d'une pièce de 20 kg, avec une pesanteur de 9,81 N/kg.

**Solution**

1. **120 N·m.** On multiplie 300 par 0,4. À revoir : [Moment d'une force en un point](#moment-d-une-force-en-un-point).
2. **Trois.** Les deux composantes de la force, $X$ et $Y$, et le moment $M$. À revoir : [Les liaisons et leurs inconnues statiques](#les-liaisons-et-leurs-inconnues-statiques).
3. **Faux.** La pièce peut encore tourner : la somme des moments doit aussi être nulle. À revoir : [Isoler, faire le bilan, appliquer le PFS](#isoler-faire-le-bilan-appliquer-le-pfs).
4. **2.** Il y a cinq inconnues, une pièce et aucune mobilité : cinq moins trois. À revoir : [Le degré d'hyperstatisme](#le-degre-d-hyperstatisme).
5. **196,2 N.** On multiplie 20 par 9,81. À revoir : [forces, poids et équilibre](forces-poids-equilibre.md).

## L'essentiel

- Une action mécanique sur un solide se décrit par une résultante et un moment. Le moment dépend du point.
  - $\boldsymbol{M_O = \pm F \times d}$
  - $\boldsymbol{\vec{M}_B = \vec{M}_A + \overrightarrow{BA} \wedge \vec{R}}$
- Chaque liaison plane apporte autant d'inconnues que de mouvements interdits : appui simple 1, pivot 2, glissière 2, encastrement 3.
- Une pièce est en équilibre si les forces se compensent et si les moments se compensent, soit trois équations en plan.
  - $\boldsymbol{\sum X = 0 \quad \sum Y = 0 \quad \sum M_A = 0}$
- On écrit les moments au point où passent le plus d'inconnues.
- Le degré d'hyperstatisme dit si la statique suffit. S'il vaut 0, elle suffit.
  - $\boldsymbol{h = r - 3p + m}$
- Image mentale : une balançoire à bascule. Le plus léger équilibre le plus lourd s'il s'assoit plus loin de l'axe.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Modéliser une liaison plane | appui : $Y$ ; pivot : $X, Y$ ; glissière : $Y, M$ ; encastrement : $X, Y, M$ | Ce que la notion représente |
| Calculer un moment simplement | $M_O = \pm F \times d$, $d$ perpendiculaire à la ligne d'action | Les formules |
| Trouver le bras de levier d'une force inclinée | $d = OA \sin\alpha$, avec $\alpha$ l'angle entre la force et $OA$ | Exercice 1 |
| Changer de point de calcul | $M_B = M_A + (x_A - x_B)\,R_y - (y_A - y_B)\,R_x$ | Exercice 2 |
| Trouver l'effort d'un vérin | moments au centre de la pivot | Exemple travaillé |
| Calculer les réactions d'une poutre | moments en un appui, puis résultante | Exercice 3 |
| Savoir si la statique suffit | $h$ = inconnues − 3 × pièces + mobilités ; il faut $h = 0$ | Les formules |
| Contrôler un résultat | moments en un point qui n'a pas servi : leur somme est nulle | Exemple travaillé |
| Trouver les actions d'un encastrement | $X_A$, $Y_A$, puis $M_A$ par les moments en $A$ | Exercice 4 |
| Calculer la tension d'un tirant | moments au centre de la pivot, l'action du tirant suit son axe | Exercice 5 |
| Répartir une charge sur trois appuis | moments autour de l'axe de deux appuis | Exercice 6 |
| Limiter la course d'une charge mobile | réactions en fonction de la position $x$, comparées à la limite des supports | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Massachusetts Institute of Technology, *Static Equilibrium Force and Moment*, en anglais](https://web.mit.edu/1.105/emech2_04.pdf) : « Du produit vectoriel au bras de levier ».
- [Michaël Baudoin, *Modélisation des actions mécaniques*, université de Lille](https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/michael_baudoin/C3MI.pdf) : « Changer de point », et le tableau des liaisons.
- [Michaël Baudoin, *Principe fondamental de la statique*, université de Lille](https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/michael_baudoin/C4MI.pdf) : « Un seul point suffit ».
- [Zeinab Awada, *Dimensionnement des structures*, chapitre 1, université Lyon 1](https://moodle.univ-lyon1.fr/pluginfile.php/2666881/mod_folder/content/0/Chapitre1.pdf) : « Compter les équations utiles », pour une structure immobile.
- [Michaël Baudoin, *Mécanique et ingénierie*, université de Lille](https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/michael_baudoin/Cours_compressed.pdf) : « Compter les équations utiles », pour les mobilités.

## Vidéos et liens

- [Vidéo — Les Bons Profs : actions mécaniques, les moments](https://www.youtube.com/watch?v=f0WzJbTiu54)
- [Vidéo — Les Bons Profs : principe fondamental de la statique](https://www.youtube.com/watch?v=W61npS8ZiQE)
- [Vidéo — Guillaume Fraysse : hyperstatisme, cours de statique](https://www.youtube.com/watch?v=hNi2uLfePFo)
- [Vidéos : principe fondamental de la statique, BUT GMP (YouTube)](https://www.youtube.com/results?search_query=principe+fondamental+de+la+statique+IUT+GMP)
- [Vidéos : liaisons mécaniques et torseurs (YouTube)](https://www.youtube.com/results?search_query=liaisons+m%C3%A9caniques+torseur+statique)
- [Vidéos : degré d'hyperstatisme d'un mécanisme (YouTube)](https://www.youtube.com/results?search_query=degr%C3%A9+d%27hyperstatisme+m%C3%A9canisme)
- [Vidéos : mise en position isostatique, règle 3-2-1 (YouTube)](https://www.youtube.com/results?search_query=mise+en+position+isostatique+usinage)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
