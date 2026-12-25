---
id: Timmy-RDM-BAS-TCOH-001
titre: Torseur de cohésion : ce qui se passe à l'intérieur d'une poutre
niveau: avance
classe: BAC+1
tags: [but-gmp, R2.02, torseur de cohésion, effort normal, effort tranchant, moment fléchissant, moment de torsion, sollicitations]
metiers: [Outillage, Conception mécanique et calcul]
ordre: 2
resume: Pour savoir où une poutre risque de céder, on la coupe par la pensée. Les actions de la partie droite sur la partie gauche forment le torseur de cohésion : effort normal, efforts tranchants, moment de torsion, moments fléchissants. L'équilibre d'une seule des deux parties suffit pour les calculer ; leurs diagrammes montrent la section la plus sollicitée.
---

> **Fil rouge 1 (bases de la RDM)** · **Vient de** : [hypothèses et modèle poutre](hypotheses-modele-poutre.md), [statique du solide](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md) · outil mathématique : [torseurs et statique](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) (transport des moments) · **Sert à** : [contrainte, déformation et essai de traction](contrainte-deformation-essai-traction.md), [traction et compression](traction-compression.md), [cisaillement](cisaillement.md), [torsion](torsion.md), flexion (fil 2)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.02 « Dimensionnement des structures », point « Calculer les efforts intérieurs » ; repère : fiche F112 « RDM » du PPN du DUT GMP 2010

**À la fin de ce cours, vous saurez :**

- couper une poutre et écrire le torseur de cohésion du côté le plus simple (exercices 1 et 6) ;
- nommer la sollicitation d'une pièce : traction, cisaillement, torsion, flexion (exercices 1, 3 et 6) ;
- écrire l'effort tranchant et le moment fléchissant tronçon par tronçon (exercices 2 et 5) ;
- traiter une charge répartie (exercice 4) ;
- trouver la section la plus sollicitée, même sur une poutre inclinée (exercices 2, 4, 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

Une **potence** d'atelier est une petite grue fixe. Un poteau vertical porte un bras horizontal, appelé **flèche**, et un palan pend au bout du bras. Avec 500 kg au crochet, où le bras risque-t-il de casser : au bout, au milieu, ou contre le poteau ? Ce cours donne la méthode pour répondre.

## Couper la poutre par la pensée

La statique vous a appris à calculer les actions **extérieures** sur une poutre : la charge, les réactions des appuis. Elle ne dit rien de ce qui se passe **à l'intérieur** de la matière.

Or c'est là que la poutre casse. Pour le voir, on la coupe **par la pensée**, perpendiculairement à sa ligne moyenne, la ligne qui passe par les centres des sections. On obtient une **section droite** de centre $G$, à l'abscisse $x$. Cette coupure n'existe pas sur la pièce : on l'appelle **coupure fictive**.

::: facile
On coupe la poutre en pensée.
La coupe passe par un point G.
G est à la distance x du début de la poutre.
La coupe est imaginaire.
:::

## Deux parties qui se tiennent

La coupure sépare la poutre en deux morceaux. La **partie gauche I** va du début de la poutre, en $x = 0$, jusqu'à $G$ ; la **partie droite II** va de $G$ jusqu'au bout. Pour une poutre verticale, « gauche » veut donc dire « du côté de $x = 0$ ».

Avant la coupure, les deux parties se tiennent : la matière de II tire, pousse et tourne la matière de I. Ces actions intérieures, réduites en $G$, forment le **torseur de cohésion**.

::: facile
La coupe donne 2 parties.
La partie I est à gauche.
La partie II est à droite.
La partie II retient la partie I.
Cette action est le **torseur de cohésion**.
:::

## Six nombres pour dire ce que subit la poutre

Le torseur de cohésion a six composantes. L'**effort normal** $N$ allonge ou raccourcit la poutre. Les **efforts tranchants** $T_y$ et $T_z$ font glisser les sections. Le **moment de torsion** $M_t$ la tord. Les **moments fléchissants** $M_{fy}$ et $M_{fz}$ la font fléchir.

Selon les composantes non nulles, on nomme la **sollicitation**, c'est-à-dire la façon dont la poutre est chargée : traction, cisaillement, torsion ou flexion.

```mermaid
flowchart TB
    P["Poutre chargée<br/>et en équilibre"] --> C["Coupure fictive<br/>en G, abscisse x"]
    C --> I["Partie I<br/>à gauche"]
    C --> D["Partie II<br/>à droite"]
    D --> T["Actions de II sur I :<br/>torseur de cohésion"]
    T --> S["N, T, Mt, Mf :<br/>la sollicitation"]
    S --> R["Contraintes et<br/>dimensionnement"]
```

> **À retenir** : le torseur de cohésion, ce sont les actions de la partie droite II sur la partie gauche I, réduites au centre $G$ de la section. On le calcule avec les actions extérieures d'**un seul** côté de la coupure.

::: facile
Le torseur a 6 nombres.
N allonge la poutre.
T fait glisser les sections.
Mt tord la poutre.
Mf plie la poutre.
:::

# Les formules

## La définition : les actions de II sur I

On se place dans le repère de la poutre $(G, \vec{x}, \vec{y}, \vec{z})$ : $\vec{x}$ suit la ligne moyenne, $\vec{y}$ monte dans le plan de chargement, $\vec{z}$ pointe vers vous. Le torseur de cohésion est le torseur des actions de II sur I, réduit en $G$ :

$$\{\mathcal{T}_{\text{coh}}\}_G = \{\mathcal{T}_{\text{II} \to \text{I}}\}_G = \left\{\begin{array}{cc} N & M_t \\ T_y & M_{fy} \\ T_z & M_{fz} \end{array}\right\}_{(G,\vec{x},\vec{y},\vec{z})}$$

**Ce que cela représente.**

- **Données.** Sur le dessin, une poutre sur deux appuis porte $F_1$ et $F_2$ ; on la coupe en $G$, à l'abscisse $x$.
- **Méthode.** La colonne de gauche, en newtons, est la résultante de II sur I : $\vec{R} = N\,\vec{x} + T_y\,\vec{y} + T_z\,\vec{z}$. La colonne de droite, en newtons-mètres (N·m), est le moment en $G$.
- **Résultat.** Le moment en $G$ s'écrit $\vec{M}_G = M_t\,\vec{x} + M_{fy}\,\vec{y} + M_{fz}\,\vec{z}$.
- **Interprétation.** La partie I reçoit le torseur de cohésion (en violet) ; la partie II reçoit l'opposé (en gris) : c'est le principe des actions mutuelles.

![Coupure fictive d'une poutre sur deux appuis chargée par F1 et F2 : la partie gauche I reçoit de la partie droite II le torseur de cohésion N, Ty, Mfz en violet ; la partie II reçoit l'opposé en gris](img/coh-coupure.svg)

::: demonstration Pourquoi six composantes

**Données.** L'action de II sur I se réduit en $G$ à une résultante $\vec{R}$ et un moment $\vec{M}_G$. La base $(\vec{x}, \vec{y}, \vec{z})$ est orthonormée directe.

**On cherche.** Les nombres qui suffisent pour écrire cette action.

**Raisonnement.** Démonstration directe : dans l'espace, tout vecteur s'écrit d'une seule façon avec trois composantes dans une base.

:::: calcul Projeter la résultante et le moment
- [3] On projette la résultante sur les trois axes, et on nomme chaque composante :

  $$\vec{R} = N\,\vec{x} + T_y\,\vec{y} + T_z\,\vec{z}$$

- [4] $N$ est perpendiculaire à la section : il tire ou il pousse. $T_y$ et $T_z$ sont dans le plan de la section : ils la font glisser.
- [3] On projette le moment de la même façon :

  $$\vec{M}_G = M_t\,\vec{x} + M_{fy}\,\vec{y} + M_{fz}\,\vec{z}$$

- [4] $M_t$ fait tourner la section autour de la poutre. $M_{fy}$ et $M_{fz}$ la font tourner autour d'un axe de la section.
- [1] Résultat : trois composantes de force et trois de moment, soit six nombres.

::::

**Conclusion.** Trois efforts, en newtons, et trois moments, en newtons-mètres, décrivent toute l'action de II sur I. Le choix « II sur I » est une convention : il ne se démontre pas.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Le torseur des efforts intérieurs », p. 13-14](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) ; [Christian La Borderie, *Efforts de cohésion*, université de Pau, p. 1 et 4](https://clb.perso.univ-pau.fr/rdm/isa1/cours/cohesion.pdf), avec la même convention.

:::

**La convention de signe de ce cours.** Les composantes sont comptées positives dans le sens des axes, pour l'action de II sur I :

- $N > 0$ : II tire sur I, la poutre est **tendue** ; $N < 0$ : elle est **comprimée** ;
- $T_y > 0$ : II pousse I vers le haut ($+\vec{y}$) ;
- $M_{fz} > 0$ : II fait tourner I dans le sens trigonométrique (autour de $+\vec{z}$). Une poutre sur deux appuis chargée vers le bas a alors $M_{fz} > 0$.

**Attention aux autres documents.** Un cours qui prend l'action de I sur II change tous les signes. Lisez toujours la définition avant de comparer deux résultats.

**Dans le plan.** Si toutes les forces sont dans le plan $(\vec{x}, \vec{y})$, seules $N$, $T_y$ et $M_{fz}$ peuvent être non nulles. C'est le cas de tous les exercices, sauf l'arbre de l'exercice 3.

## Calcul par la gauche ou par la droite

La poutre entière est en équilibre, et chacune de ses parties aussi. Le principe fondamental de la statique (PFS), appliqué à la partie I, donne le calcul **par la gauche** :

$$\{\mathcal{T}_{\text{coh}}\}_G = -\{\mathcal{T}_{\text{ext} \to \text{I}}\}_G$$

Appliqué à la partie II, il donne le calcul **par la droite** :

$$\{\mathcal{T}_{\text{coh}}\}_G = \{\mathcal{T}_{\text{ext} \to \text{II}}\}_G$$

**Ce que cela représente.**

- **Données.** Sur la flèche de la potence, I porte l'encastrement, dont les réactions sont à calculer ; II ne porte que la charge $F$, au bout, à l'abscisse $L$.
- **Méthode.** On réduit en $G$ les actions extérieures d'un côté, avec le [transport des moments](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) : $\vec{M}_G = \vec{M}_A + \vec{GA} \wedge \vec{R}$.
- **Résultat.** Par la droite, sans calculer les réactions : $T_y = -F$ et $M_{fz} = -F\,(L - x)$.
- **Interprétation.** On choisit le côté qui a **le moins d'actions** : moins de calcul, moins d'erreurs. Les deux côtés donnent le même torseur.

::: demonstration Les deux façons de calculer

**Données.** Une poutre en équilibre est coupée en $G$ en deux parties, I et II. Les actions extérieures se partagent entre $\text{ext} \to \text{I}$ et $\text{ext} \to \text{II}$.

**On cherche.** Le torseur de cohésion $\{\mathcal{T}_{\text{coh}}\}_G = \{\mathcal{T}_{\text{II} \to \text{I}}\}_G$, à partir des actions extérieures d'un seul côté.

**Raisonnement.** Démonstration directe : chaque partie est en équilibre, on lui applique donc le PFS, avec tous les moments en $G$.

:::: calcul Équilibre de chaque partie
- [3] La partie I est en équilibre. Elle reçoit les actions extérieures de son côté et l'action de II. Le PFS appliqué à I s'écrit :

  $$\{\mathcal{T}_{\text{ext} \to \text{I}}\}_G + \{\mathcal{T}_{\text{II} \to \text{I}}\}_G = \{0\}$$

- [4] On retranche $\{\mathcal{T}_{\text{ext} \to \text{I}}\}_G$ aux deux membres ; $\{\mathcal{T}_{\text{II} \to \text{I}}\}_G$ est le torseur de cohésion :

  $$\{\mathcal{T}_{\text{coh}}\}_G = -\{\mathcal{T}_{\text{ext} \to \text{I}}\}_G$$

- [3] La partie II est aussi en équilibre. Le PFS appliqué à II s'écrit :

  $$\{\mathcal{T}_{\text{ext} \to \text{II}}\}_G + \{\mathcal{T}_{\text{I} \to \text{II}}\}_G = \{0\}$$

- [4] Principe des actions mutuelles : l'action de I sur II est l'opposée de celle de II sur I, donc $\{\mathcal{T}_{\text{I} \to \text{II}}\}_G = -\{\mathcal{T}_{\text{coh}}\}_G$.
- [4] On remplace dans le PFS de II, puis on ajoute $\{\mathcal{T}_{\text{coh}}\}_G$ aux deux membres.
- [1] Résultat, les deux façons de calculer :

  $$\{\mathcal{T}_{\text{coh}}\}_G = -\{\mathcal{T}_{\text{ext} \to \text{I}}\}_G = \{\mathcal{T}_{\text{ext} \to \text{II}}\}_G$$

::::

**Conclusion.** Le torseur de cohésion est l'opposé des actions extérieures sur I, ou l'action extérieure sur II. Sa résultante est en newtons et son moment en newtons-mètres.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Le torseur des efforts intérieurs », p. 13](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) ; [Christian La Borderie, *Efforts de cohésion*, ISA BTP, université de Pau, « Calcul du torseur des efforts de cohésion », p. 2](https://clb.perso.univ-pau.fr/rdm/isa1/cours/cohesion.pdf)

:::

## Les six composantes et ce qu'elles font

Chaque composante déforme un petit tronçon de poutre à sa façon :

| Composante | Nom | Ce qu'elle fait au tronçon |
|---|---|---|
| $N$ | effort normal | allonge ($N > 0$, traction) ou raccourcit ($N < 0$, compression) |
| $T_y$, $T_z$ | efforts tranchants | font glisser les sections l'une sur l'autre |
| $M_t$ | moment de torsion | fait tourner les sections autour de l'axe $\vec{x}$ |
| $M_{fy}$, $M_{fz}$ | moments fléchissants | courbent la ligne moyenne |

![Ce que fait chaque composante à un tronçon de poutre : N allonge le tronçon, Ty fait glisser les sections, Mt tord le tronçon autour de son axe x, Mfz le fait fléchir](img/coh-composantes.svg)

**Sur le schéma.**

- **Panneau N.** Le tronçon s'allonge : les sections s'écartent sans tourner.
- **Panneau Ty.** Le rectangle devient un parallélogramme : les sections glissent.
- **Panneau Mt.** Le trait droit, tracé sur la surface, devient une hélice : les sections tournent autour de $\vec{x}$.
- **Panneau Mfz.** La ligne moyenne se courbe : le dessus raccourcit, le dessous s'allonge.
- **Interprétation.** Chaque composante annonce une **contrainte**, une force par unité de surface étudiée au cours suivant : $N$ et $M_f$ donnent des contraintes normales $\sigma$, $T$ et $M_t$ des contraintes tangentielles $\tau$.

## Les sollicitations simples

Quand la poutre n'est sollicitée que d'une façon, la sollicitation est **simple** et porte un nom :

| Sollicitation | Composantes non nulles | Exemple |
|---|---|---|
| traction ($N > 0$) ou compression ($N < 0$) | $N$ seul | tige de suspension du palan |
| cisaillement | $T$ seul | axe de la chape du crochet |
| torsion | $M_t$ seul | arbre du tambour du palan |
| flexion pure | $M_f$ seul | tronçon central d'une poutre portant deux charges égales symétriques |
| flexion simple | $T$ et $M_f$ | flèche de la potence |

La flexion simple a deux composantes : dès que le moment fléchissant varie avec $x$, un effort tranchant l'accompagne. Le cisaillement avec $T$ seul est un modèle : il convient aux pièces courtes, comme un axe, où le moment fléchissant est négligé.

Quand plusieurs sollicitations se mélangent ($N$ et $M_f$, par exemple), la sollicitation est **composée** : le fil 3 la traite.

## Des fonctions de x : les diagrammes

Les composantes changent quand on déplace la coupure : ce sont des **fonctions** de l'abscisse $x$. La flèche de la potence est encastrée en $x = 0$ et porte $F$ vers le bas à son bout, en $x = L$. Pour une coupure en $G$, d'abscisse $x$, le bras de levier de $F$ vaut $L - x$ :

$$M_{fz}(x) = -F\,(L - x)$$

**Ce que cela représente.**

- **Données.** $F = 500 \times 9{,}81 = 4\,905$ N, le poids de 500 kg ; $L = 2$ m ; $x$ va de 0 à 2 m.
- **Méthode.** On remplace aux deux bouts : $M_{fz}(0) = -4\,905 \times 2$ et $M_{fz}(2) = -4\,905 \times 0$.
- **Résultat.** $M_{fz}(0) = -9\,810$ N·m à l'encastrement et $M_{fz}(2) = 0$ au bout.
- **Interprétation.** Le graphe d'une composante en fonction de $x$ s'appelle un **diagramme** : il montre la **section la plus sollicitée**, ici l'encastrement. Le fil 2 les détaille.

::: demonstration Le moment d'une charge au bout d'une console

**Données.** Une poutre de longueur $L$ est encastrée en $x = 0$. Elle porte en $B$, à l'abscisse $L$, la seule force $\vec{F} = -F\,\vec{y}$.

**On cherche.** Le moment fléchissant $M_{fz}(x)$ dans la section de centre $G$, d'abscisse $x$.

**Raisonnement.** Démonstration directe : on calcule par la droite, car II ne porte que $\vec{F}$, et on transporte le moment de $B$ en $G$.

:::: calcul Moment fléchissant par la droite
- [3] Le moment de $\vec{F}$ en $B$ est nul, car $\vec{F}$ passe par $B$. Le transport des moments donne :

  $$\vec{M}_G = \vec{GB} \wedge \vec{F}$$

- [3] Vecteur de $G$ (abscisse $x$) à $B$ (abscisse $L$) : $\vec{GB} = (L - x)\,\vec{x}$.
- [4] On sort les nombres du produit vectoriel, puis on utilise $\vec{x} \wedge \vec{y} = \vec{z}$ (base directe) :

  $$(L - x)\,\vec{x} \wedge (-F\,\vec{y}) = -F\,(L - x)\,(\vec{x} \wedge \vec{y})$$

- [2] Le moment en $G$ est donc porté par $\vec{z}$ :

  $$\vec{M}_G = -F\,(L - x)\,\vec{z}$$

- [4] Il n'a pas de composante selon $\vec{x}$ ni selon $\vec{y}$ : $M_t = 0$ et $M_{fy} = 0$.
- [1] Résultat, pour $0 \le x \le L$ :

  $$M_{fz}(x) = -F\,(L - x)$$

::::

**Conclusion.** Le moment fléchissant, en newtons-mètres, est une fonction affine de $x$. Il est nul au bout et vaut $-F\,L$ à l'encastrement.

**Source.** [Christian La Borderie, *Efforts de cohésion*, ISA BTP, université de Pau, « Calcul de G » pour la partie en porte-à-faux, p. 3, et « Projections des éléments de réduction », p. 4](https://clb.perso.univ-pau.fr/rdm/isa1/cours/cohesion.pdf) ; la force $F$ y est comptée positive vers le haut.

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $G$, $x$ | centre de la section coupée, son abscisse | coupure de la flèche à $x = 0{,}8$ m |
| I, II | partie gauche, partie droite | I côté encastrement, II côté palan |
| $\{\mathcal{T}_{\text{coh}}\}_G$ | actions de II sur I, réduites en $G$ | torseur intérieur de la flèche |
| $N$ | effort normal (N) | tige du palan : $N = 4\,905$ N |
| $T_y$, $T_z$ | efforts tranchants (N) | flèche : $T_y = -4\,905$ N |
| $M_t$ | moment de torsion (N·m) | arbre du tambour : 490,5 N·m |
| $M_{fy}$, $M_{fz}$ | moments fléchissants (N·m) | flèche : $-9\,810$ N·m à l'encastrement |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    H["Hypothèses et<br/>modèle poutre"] --> C["Torseur de cohésion"]
    S["Statique : PFS,<br/>réactions"] --> C
    M["Torseurs : transport<br/>des moments"] --> C
    C --> E["Contrainte et<br/>essai de traction"]
    C --> T["Traction et<br/>compression"]
    C --> X["Cisaillement"]
    C --> R["Torsion"]
    C --> F["Flexion (fil 2)"]
```

Ce cours est la **porte d'entrée de toute la RDM**. Il utilise trois outils déjà vus :

- le [modèle poutre](hypotheses-modele-poutre.md), qui réduit une pièce à sa ligne moyenne et à ses sections droites ;
- la [statique du solide](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md), qui donne les réactions des appuis ;
- le [transport des moments](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md), qui réduit les actions en $G$.

Le cours suivant, [contrainte, déformation et essai de traction](contrainte-deformation-essai-traction.md), dit comment l'effort $N$ se répartit sur la section. Chaque sollicitation simple a ensuite son cours : [traction et compression](traction-compression.md) ($N$ seul), [cisaillement](cisaillement.md) ($T$ seul), [torsion](torsion.md) ($M_t$ seul). La flexion, où $T_y$ et $M_{fz}$ varient avec $x$, occupe tout le fil 2.

# Exemple travaillé

**La flèche de la potence est une poutre console de longueur $L = 2$ m, encastrée en $A$ ($x = 0$). Le palan exerce en $B$ ($x = L$) la charge $F = 4\,905$ N vers le bas, le poids de 500 kg. On néglige le poids de la flèche. Déterminer le torseur de cohésion en toute section, puis tracer les diagrammes de $T_y$ et $M_{fz}$.**

![La flèche de la potence modélisée en poutre console : encastrement en A (x = 0), charge F = 4 905 N vers le bas en B (x = L = 2 m), coupure fictive en G à l'abscisse x](img/coh-console.svg)

**Étape 1, choisir le côté.** On coupe en $G$, d'abscisse $x$ entre 0 et 2 m. La partie I porte l'encastrement, avec trois inconnues ; la partie II ne porte que $F$. On calcule donc **par la droite** :

$$\{\mathcal{T}_{\text{coh}}\}_G = \{\mathcal{T}_{\text{ext} \to \text{II}}\}_G$$

**Étape 2, la résultante.** La seule action extérieure sur II est $\vec{F} = -F\,\vec{y}$. Elle n'a pas de composante selon $\vec{x}$ :

$$N = 0$$

Sa composante selon $\vec{y}$ donne l'effort tranchant :

$$T_y = -F = -4\,905 \text{ N}$$

**Étape 3, le moment en $G$.** La force passe par $B$ : son moment y est nul. Le transport du moment de $B$ en $G$ donne, comme pour la [formule démontrée plus haut](#des-fonctions-de-x-les-diagrammes) :

$$\vec{M}_G = \vec{GB} \wedge \vec{F} = (L - x)\,\vec{x} \wedge (-F\,\vec{y}) = -F\,(L - x)\,\vec{z}$$

Le moment n'a de composante que selon $\vec{z}$ : $M_t = M_{fy} = 0$ et $M_{fz}(x) = -F\,(L - x)$.

![Calcul par la droite : la partie II ne porte que la charge F = 4 905 N ; réduite en G, elle donne Ty = −F = −4 905 N vers le bas et Mfz = −F (L − x), moment dans le sens horaire](img/coh-partie2.svg)

**Étape 4, vérifier par la gauche.** Le PFS sur toute la flèche donne les réactions de l'encastrement : $Y_A = F$ vers le haut et $M_A = F\,L$ (sens trigonométrique). Le torseur de cohésion est l'opposé des actions sur I, réduites en $G$.

:::: calcul Moment fléchissant par la gauche
- [3] Actions sur I : la force $Y_A\,\vec{y}$ en $A$ et le moment $M_A\,\vec{z}$, avec $Y_A = F$ et $M_A = F\,L$.
- [4] Le vecteur de $G$ vers $A$ est $\vec{GA} = -x\,\vec{x}$, et $\vec{x} \wedge \vec{y} = \vec{z}$ :

  $$\vec{GA} \wedge Y_A\,\vec{y} = -x\,F\,\vec{z}$$

- [3] Transport du moment de $A$ en $G$ :

  $$\vec{M}_{G,\,\text{ext} \to \text{I}} = (F\,L - F\,x)\,\vec{z}$$

- [4] Le torseur de cohésion est l'opposé : on change le signe, puis on factorise par $F$.
- [1] Résultat, identique au calcul par la droite :

  $$M_{fz}(x) = -F\,(L - x)$$

::::

L'effort tranchant est l'opposé de $Y_A$ : $T_y = -F$. Les deux côtés donnent bien le même torseur.

**Étape 5, les diagrammes.** $T_y$ est constant ; $M_{fz}$ est une fonction affine de $x$.

:::: calcul Valeurs de Mfz aux deux bouts
- [3] On développe pour lire la fonction affine :

  $$M_{fz}(x) = F\,x - F\,L$$

- [4] Coefficient directeur $F > 0$ : $M_{fz}$ est croissante. Ordonnée à l'origine : $-F\,L$.
- [2] À l'encastrement, $x = 0$ :

  $$M_{fz}(0) = -4\,905 \times 2 = -9\,810 \text{ N·m}$$

- [4] Au bout, $x = L = 2$ m, le bras de levier $L - x$ est nul :

  $$M_{fz}(2) = -4\,905 \times 0 = 0$$

- [1] Résultat : $M_{fz}$ croît de $-9\,810$ N·m en $A$ à 0 en $B$.

::::

![Diagrammes exacts de la flèche de la potence : Ty(x) = −4 905 N constant de 0 à 2 m ; Mfz(x) = −4 905 (2 − x), de −9 810 N·m à l'encastrement à 0 au bout](img/coh-diagrammes-console.svg)

**Sur le graphe.**

- **Diagramme bleu.** $T_y = -4\,905$ N sur toute la longueur : chaque section reçoit la même force de glissement.
- **Diagramme orange.** $M_{fz}$ monte en ligne droite de $-9\,810$ N·m en $x = 0$ jusqu'à 0 en $x = 2$ m.
- **Interprétation.** La section la plus sollicitée est à l'**encastrement** : c'est elle qu'on dimensionnera. La flèche est en **flexion simple** ($T_y$ et $M_{fz}$).

# Pièges classiques

> **Piège classique** : oublier de changer le signe par la gauche. **Copie fautive :** « exercice 2 : la partie I reçoit $Y_A = 5$ kN vers le haut, donc $T_y = +5$ kN ». **Diagnostic :** 5 kN est l'action de l'appui sur I, pas celle de II. **Correction :** on prend l'opposé, $T_y = -5$ kN. Vérifiez par l'autre côté.

> **Piège n°2** : compter une action de l'autre partie. **Copie fautive :** « exercice 2, en $x = 1$ m : I porte $Y_A$ et la charge de 10 kN, donc $T_y = -(5 - 10) = 5$ kN ». **Diagnostic :** la charge est en $x = 2$ m, donc sur II. **Correction :** on dessine I avec toutes ses actions, et seulement les siennes : $T_y = -5$ kN.

> **Piège n°3** : écrire une seule formule pour toute la poutre. **Copie fautive :** « exercice 2 : $M_{fz} = 5\,x$, donc 20 kN·m en $B$ ». **Diagnostic :** la formule change après la charge, et un appui simple au bout ne transmet aucun moment. **Correction :** un tronçon par intervalle, avec une coupure juste avant et juste après chaque charge.

> **Piège n°4** : garder toute la charge répartie après la coupure. **Copie fautive :** « exercice 4, en $x = 1$ m : I porte 12 kN, donc $T_y = 12 - 6 = 6$ kN ». **Diagnostic :** I ne mesure que 1 m. **Correction :** elle porte $q\,x = 3$ kN, appliqués en $x / 2 = 0{,}5$ m : $T_y = 3 - 6 = -3$ kN.

> **Piège n°5** : prendre la longueur du bras pour le bras de levier. **Copie fautive :** « exercice 7 : $M = 4\,905 \times 2{,}5 \approx 12\,263$ N·m ». **Diagnostic :** la charge est verticale et le bras est incliné. **Correction :** le bras de levier est la portée horizontale, $2{,}5 \cos 30° \approx 2{,}165$ m ; on trouve environ 10 620 N·m.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le tirant et le buton d'un rayonnage

**Difficulté : 1/5**

**Énoncé.** Deux barres droites de 2 m **contreventent** un rayonnage : elles l'empêchent de pencher sur le côté. Chacune est articulée à ses deux bouts $A$ ($x = 0$) et $B$ ($x = 2$ m) et ne reçoit des actions qu'à ses bouts, le long de son axe.

Le **tirant** est tiré par $8\,000$ N à chaque bout ; le **buton** est poussé par $8\,000$ N à chaque bout. On néglige le poids des barres et on les coupe en $G$, à $x = 0{,}8$ m.

1. Écrire le torseur de cohésion du tirant en $G$, par la droite.
2. Le vérifier par la gauche.
3. Écrire celui du buton et nommer la sollicitation de chaque barre.

**Solution**

1. **Tirant, par la droite.** La partie II ne porte que la force en $B$, $+8\,000\,\vec{x}$, qui passe par l'axe : $N = 8\,000$ N, toutes les autres composantes sont nulles.
2. **Par la gauche.** La partie I porte $-8\,000\,\vec{x}$ en $A$ ; on prend l'opposé : $N = 8\,000$ N, le même résultat.
3. **Buton.** Les forces changent de sens : $N = -8\,000$ N. Le tirant est en **traction**, le buton en **compression**.

::: demonstration

**Données.** Barres de 2 m ; forces de $8\,000$ N le long de l'axe $\vec{x}$, en $A$ et en $B$ ; coupure en $G$, $x = 0{,}8$ m.

**On cherche.** Le torseur de cohésion en $G$ de chaque barre.

**Raisonnement.** Démonstration directe : on applique la définition du torseur de cohésion d'un côté, puis de l'autre pour vérifier.

**Étape 1, tirant par la droite.** Le torseur de cohésion est égal aux actions sur II :

$$N = +8\,000 \text{ N} \qquad T_y = T_z = 0$$

La force passe par $B$ et par $G$, sur l'axe : son moment en $G$ est nul, donc $M_t = M_{fy} = M_{fz} = 0$.

**Étape 2, tirant par la gauche.** La force en $A$ vaut $-8\,000\,\vec{x}$. Le torseur de cohésion est l'opposé des actions sur I : $N = +8\,000$ N, comme par la droite.

**Étape 3, buton.** Les deux forces sont retournées : en $B$, la force vaut $-8\,000\,\vec{x}$, donc $N = -8\,000$ N, et le reste est nul.

**Conclusion.** Tirant : $N = 8\,000$ N, traction ; buton : $N = -8\,000$ N, compression. Le résultat ne dépend pas de la position de $G$.

:::

![Exercice 1 : tirant de 2 m tiré par 8 000 N à chaque bout, N = 8 000 N (traction) ; buton de 2 m poussé par 8 000 N à chaque bout, N = −8 000 N (compression) ; coupure en G à x = 0,8 m](img/coh-tirant-buton.svg)

**Sur le schéma.**

- **Tirant, en haut.** Les flèches rouges s'écartent : la coupure en $G$ est tirée, $N = 8\,000$ N.
- **Buton, en bas.** Les flèches rouges se rapprochent : la coupure est poussée, $N = -8\,000$ N.
- **Interprétation.** Une barre articulée chargée à ses seuls bouts ne connaît que l'effort normal : son signe dit traction ou compression.

## Exercice 2 — Poutre sur deux appuis chargée au milieu

**Difficulté : 2/5**

Une poutre de 4 m repose sur une articulation en $A$ ($x = 0$) et un appui simple en $B$ ($x = 4$ m). Une charge de 10 kN vers le bas s'applique en $C$, au milieu ($x = 2$ m). On néglige le poids de la poutre.

![Poutre sur deux appuis : articulation en A (x = 0), appui simple en B (x = 4 m), charge de 10 kN vers le bas en C, au milieu](img/coh-ex1-poutre.svg)

1. Calculer les réactions en $A$ et $B$.
2. Écrire $T_y(x)$ et $M_{fz}(x)$ sur chacun des deux tronçons $[0\,;\,2[$ et $]2\,;\,4]$.
3. Où le moment fléchissant est-il maximal ? Que vaut-il ?

**Solution**

1. **Réactions.** Par symétrie, et par le PFS, $Y_A = Y_B = 5$ kN.
2. **Tronçons.** Sur $[0\,;\,2[$, par la gauche, I ne porte que $Y_A$ : $T_y = -5$ kN et $M_{fz}(x) = 5\,x$ kN·m. Sur $]2\,;\,4]$, par la droite, II ne porte que $Y_B$ : $T_y = +5$ kN et $M_{fz}(x) = 20 - 5\,x$ kN·m.
3. **Maximum.** En $x = 2$ m, sous la charge : $M_{fz} = 10$ kN·m.

::: demonstration

**Données.** Poutre $AB$ de 4 m ; charge de 10 kN vers le bas en $x = 2$ m ; articulation en $A$, appui simple en $B$ (réactions verticales).

**On cherche.** $Y_A$, $Y_B$, puis $T_y(x)$ et $M_{fz}(x)$ sur chaque tronçon.

**Raisonnement.** Démonstration directe : le PFS donne les réactions, puis la définition du torseur de cohésion, tronçon par tronçon, du côté qui a le moins d'actions.

**Étape 1, les réactions.** Le PFS appliqué à toute la poutre donne d'abord la somme des moments en $A$, selon $\vec{z}$ :

$$4\,Y_B - 2 \times 10 = 0$$

On divise par 4 :

$$Y_B = 5 \text{ kN}$$

Somme des forces selon $\vec{y}$ :

$$Y_A = 10 - Y_B = 5 \text{ kN}$$

**Étape 2, les deux tronçons.**

:::: calcul Effort tranchant et moment fléchissant par tronçons
- [3] Tronçon $0 \le x < 2$ : la partie I ne porte que $Y_A\,\vec{y}$ en $A$. Par la gauche, $T_y = -Y_A$ :

  $$T_y = -5 \text{ kN}$$

- [4] Moment de $Y_A$ en $G$ : $\vec{GA} = -x\,\vec{x}$ et $\vec{x} \wedge \vec{y} = \vec{z}$, donc $\vec{GA} \wedge Y_A\,\vec{y} = -5\,x\,\vec{z}$. On change le signe :

  $$M_{fz}(x) = 5\,x$$

- [3] Tronçon $2 < x \le 4$ : la partie II ne porte que $Y_B\,\vec{y}$ en $B$. Par la droite, $T_y = +Y_B$ :

  $$T_y = 5 \text{ kN}$$

- [4] Moment de $Y_B$ en $G$ : $\vec{GB} = (4 - x)\,\vec{x}$, donc $\vec{GB} \wedge Y_B\,\vec{y} = 5\,(4 - x)\,\vec{z}$. On développe :

  $$M_{fz}(x) = 20 - 5\,x$$

- [4] Les deux formules se raccordent en $x = 2$ : $5 \times 2 = 10$ et $20 - 5 \times 2 = 10$.
- [3] $5\,x$ croît, $20 - 5\,x$ décroît : le maximum est au raccord, en $x = 2$ m.
- [1] Résultat :

  $$M_{fz,\max} = M_{fz}(2) = 10 \text{ kN·m}$$

::::

**Conclusion.** $Y_A = Y_B = 5$ kN ; $T_y = -5$ kN puis $+5$ kN ; $M_{fz}(x) = 5\,x$ puis $20 - 5\,x$ ; maximum 10 kN·m au milieu.

:::

```python run
LOAD = 10.0  # kN, at LOAD_X
SPAN = 4.0  # m
LOAD_X = 2.0  # m: change it to move the load


def fr(value):
    return f"{value:.1f}".replace(".", ",").replace("-", "−")


reaction_b = LOAD * LOAD_X / SPAN
reaction_a = LOAD - reaction_b
print(f"Y_A = {fr(reaction_a)} kN, Y_B = {fr(reaction_b)} kN")
for x in (0.0, 1.0, 2.0, 3.0, 4.0):
    if x <= LOAD_X:
        moment = reaction_a * x
    else:
        moment = reaction_b * (SPAN - x)
    if x == LOAD_X:
        shear = f"saute de {fr(-reaction_a)} à {fr(reaction_b)} kN"
    else:
        shear = f"{fr(-reaction_a if x < LOAD_X else reaction_b)} kN"
    print(f"x = {fr(x)} m : Ty {shear}, Mfz = {fr(moment)} kN·m")
```

![Diagrammes exacts de la poutre sur deux appuis : Ty(x) = −5 kN de 0 à 2 m puis +5 kN de 2 à 4 m ; Mfz(x) = 5x puis 20 − 5x, en triangle, maximum 10 kN·m au milieu](img/coh-ex1-diagrammes.svg)

**Sur le graphe.**

- **Diagramme bleu.** $T_y$ saute de $-5$ à $+5$ kN sous la charge : le saut vaut la charge, 10 kN.
- **Diagramme orange.** $M_{fz}$ est un triangle, de 0 aux appuis à 10 kN·m au milieu.
- **Interprétation.** Le moment est maximal là où $T_y$ change de signe : c'est la section à dimensionner.

## Exercice 3 — Reconnaître la sollicitation de trois pièces du palan

**Difficulté : 3/5**

Pour chaque pièce, écrire le torseur de cohésion dans la section indiquée et nommer la sollicitation. On néglige le poids des pièces ; $F = 4\,905$ N.

1. La **tige de suspension** du palan, verticale, axe $\vec{x}$ vers le haut : elle porte $F$ à son bout bas.
2. L'**axe de la chape** du crochet ($\vec{x}$ vers la droite, $\vec{y}$ vers le haut). La chape est une pièce en U : ses deux joues tiennent l'axe. La patte du crochet, au milieu, tire l'axe vers le bas avec $F$. Section : le plan entre la joue de gauche et la patte.
3. L'**arbre du tambour** du palan. Le câble porte $F$ sur un tambour de rayon $r = 0{,}1$ m. Deux paliers, de part et d'autre du tambour, reprennent la force $F$. À droite, un accouplement relie l'arbre au moteur et ne transmet qu'un couple, compté positif autour de $\vec{x}$. Section : entre le palier de droite et l'accouplement.

**Solution**

1. **Tige.** Par la gauche (partie basse I), $N = +F = 4\,905$ N, le reste est nul : **traction**.
2. **Axe.** Chaque joue retient $F / 2$. On néglige le petit bras de levier entre la joue et la section : $T_y = -2\,452{,}5$ N seul, **cisaillement**. De l'autre côté de la patte, $T_y = +2\,452{,}5$ N.
3. **Arbre.** L'accouplement ne transmet qu'un couple : $M_t = F\,r = 490{,}5$ N·m seul, **torsion**.

::: demonstration

**Données.** $F = 4\,905$ N ; deux joues sur l'axe ; rayon du tambour $r = 0{,}1$ m ; les paliers reprennent $F$ ; un accouplement ne transmet qu'un couple autour de $\vec{x}$.

**On cherche.** Le torseur de cohésion de chaque pièce dans la section indiquée.

**Raisonnement.** Démonstration directe : pour chaque pièce, on isole le côté qui a le moins d'actions et on applique la définition du torseur de cohésion.

:::: calcul Les trois torseurs de cohésion
- [3] Tige : la partie basse I porte la charge, $-F\,\vec{x}$, sur son axe. Par la gauche, on prend l'opposé :

  $$N = F$$

- [4] La charge passe par l'axe de la tige : son moment en $G$ est nul, donc $M_t = M_{fy} = M_{fz} = 0$, et $T_y = T_z = 0$.
- [3] Axe : la patte tire avec $F$, les deux joues symétriques retiennent chacune la moitié. La partie I reçoit donc $F / 2$ vers le haut. Par la gauche, on prend l'opposé :

  $$T_y = -\frac{F}{2}$$

- [4] On admet, comme dans le cours de [cisaillement](cisaillement.md), que l'action de la joue s'exerce au ras du plan de coupure. Son bras de levier par rapport à $G$ est nul, donc $M_{fz} = 0$.
- [3] Arbre : la partie II, côté moteur, ne reçoit que le couple du moteur. Il équilibre le couple du câble sur le tambour :

  $$M_t = F\,r$$

- [4] Les paliers sont du côté I et l'accouplement ne transmet aucune force : $N = T_y = T_z = 0$ et $M_{fy} = M_{fz} = 0$.
- [2] On remplace $F$ par 4 905 N et $r$ par 0,1 m :

  $$N = 4\,905 \text{ N} \qquad T_y = -\frac{4\,905}{2} = -2\,452{,}5 \text{ N} \qquad M_t = 4\,905 \times 0{,}1 = 490{,}5 \text{ N·m}$$

- [1] Résultat : tige $N = 4\,905$ N (traction) ; axe $T_y = -2\,452{,}5$ N (cisaillement) ; arbre $M_t = 490{,}5$ N·m (torsion).

::::

**Conclusion.** La tige est en traction ($N = 4\,905$ N), l'axe est cisaillé ($T = 2\,452{,}5$ N par plan), l'arbre est en torsion ($M_t = 490{,}5$ N·m).

:::

![Trois pièces de la potence et leur sollicitation : la tige de suspension en traction (N = 4 905 N), l'axe de chape dans ses deux plans de cisaillement (T = 2 452,5 N chacun), l'arbre du tambour en torsion (Mt = 490,5 N·m)](img/coh-ex2-pieces.svg)

**Sur le schéma.**

- **Tige.** La coupure (en rouge) est tirée par $N$ vers le haut : la partie basse est retenue par la partie haute.
- **Axe.** Les deux plans de cisaillement sont entre les joues et la patte ; chacun porte la moitié de $F$.
- **Arbre.** Les paliers gris reprennent $F$ ; entre le palier de droite et le moteur, seul le moment $M_t$ passe.
- **Interprétation.** Trois pièces, trois sollicitations simples : chacune aura son cours et sa formule de dimensionnement.

## Exercice 4 — La poutre de plancher sous charge répartie

**Difficulté : 3/5**

**Énoncé.** Une poutre de plancher de mezzanine, de 4 m, repose sur une articulation en $A$ ($x = 0$) et un appui simple en $B$ ($x = 4$ m). Le plancher la charge uniformément : $q = 3$ kN/m vers le bas, sur toute la longueur, poids propre compris.

1. Calculer les réactions en $A$ et en $B$.
2. Écrire $T_y(x)$ et $M_{fz}(x)$ par la gauche, pour $0 \le x \le 4$ m.
3. Où le moment fléchissant est-il maximal ? Que vaut-il ? Que vaut $T_y$ à cet endroit ?

**Solution**

1. **Réactions.** La charge totale vaut $q\,L = 12$ kN, au milieu ; par symétrie, $Y_A = Y_B = 6$ kN.
2. **Par la gauche.** La partie I porte $Y_A$ en $A$ et la charge $q\,x$ au milieu de $[0\,;\,x]$ : $T_y(x) = 3\,x - 6$ kN et $M_{fz}(x) = 6\,x - 1{,}5\,x^2$ kN·m.
3. **Maximum.** $T_y$ s'annule en $x = 2$ m ; là, $M_{fz} = 6$ kN·m, le maximum.

::: demonstration

**Données.** Poutre de $L = 4$ m ; charge répartie $q = 3$ kN/m vers le bas ; articulation en $A$, appui simple en $B$.

**On cherche.** $Y_A$, $Y_B$, puis $T_y(x)$, $M_{fz}(x)$ et le moment maximal.

**Raisonnement.** Démonstration directe : PFS sur toute la poutre, puis définition du torseur de cohésion par la gauche. La charge de la partie I est remplacée par sa résultante.

**Étape 1, les réactions.** La résultante $q\,L = 12$ kN agit au milieu. Moments en $A$ : $4\,Y_B - 12 \times 2 = 0$, donc $Y_B = 6$ kN, puis $Y_A = 12 - 6 = 6$ kN.

**Étape 2, les actions sur I.** La partie I porte $Y_A\,\vec{y}$ en $A$ et la charge de $[0\,;\,x]$. Celle-ci a pour résultante $q\,x$, appliquée au milieu, en $x / 2$.

:::: calcul Effort tranchant et moment fléchissant par la gauche
- [3] Résultante des actions sur I, puis opposé :

  $$T_y(x) = -(Y_A - q\,x) = q\,x - Y_A$$

- [4] Avec $q = 3$ kN/m et $Y_A = 6$ kN : $T_y(x) = 3\,x - 6$, en kN.
- [3] Moments en $G$ : $\vec{GA} = -x\,\vec{x}$ pour $Y_A$, et un bras de $x/2$ vers la gauche pour la résultante $q\,x$ :

  $$\vec{M}_{G,\,\text{ext} \to \text{I}} = \left(-Y_A\,x + q\,\frac{x^2}{2}\right)\vec{z}$$

- [4] On prend l'opposé, puis on remplace : $M_{fz}(x) = Y_A\,x - q\,x^2/2 = 6\,x - 1{,}5\,x^2$, en kN·m.
- [3] La dérivée de $M_{fz}$ est $6 - 3\,x$, l'opposé de $T_y$. Les deux s'annulent en $x = 2$ m.
- [4] La dérivée est positive avant 2 m et négative après : $M_{fz}$ croît puis décroît, le maximum est en $x = 2$ m.
- [4] On remplace $x$ par 2 : $6 \times 2 - 1{,}5 \times 4 = 12 - 6 = 6$.
- [1] Résultat, en $x = 2$ m :

  $$M_{fz,\max} = 6 \text{ kN·m} \quad \text{et} \quad T_y = 0$$

::::

**Conclusion.** $Y_A = Y_B = 6$ kN ; $T_y(x) = 3\,x - 6$ kN, droite de $-6$ à $+6$ kN ; $M_{fz}(x) = 6\,x - 1{,}5\,x^2$, parabole de sommet 6 kN·m au milieu, où $T_y = 0$.

:::

```python run
LINE_LOAD = 3.0  # kN/m
SPAN = 4.0  # m


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",").replace("-", "−")


reaction_a = LINE_LOAD * SPAN / 2
print(f"Y_A = Y_B = {fr(reaction_a)} kN")
for x in (0.0, 1.0, 2.0, 3.0, 4.0):
    shear = LINE_LOAD * x - reaction_a
    moment = reaction_a * x - LINE_LOAD * x**2 / 2
    print(f"x = {fr(x)} m : Ty = {fr(shear)} kN, Mfz = {fr(moment)} kN·m")
```

![Exercice 4 : diagrammes exacts de la poutre de plancher de 4 m sous q = 3 kN/m ; Ty(x) = 3x − 6, droite de −6 à +6 kN, nulle en x = 2 m ; Mfz(x) = 6x − 1,5x², parabole de sommet 6 kN·m en x = 2 m](img/coh-plancher.svg)

**Sur le graphe.**

- **Droite bleue.** $T_y$ monte régulièrement de $-6$ kN en $A$ à $+6$ kN en $B$ ; sa pente vaut $q = 3$ kN/m.
- **Parabole orange.** $M_{fz}$ part de 0, culmine à 6 kN·m au milieu, revient à 0 en $B$.
- **Interprétation.** Le moment est maximal là où l'effort tranchant s'annule, en $x = 2$ m : c'est la section la plus fléchie, celle qu'on dimensionnera.

## Exercice 5 — La poutre en porte-à-faux d'un auvent : trois tronçons

**Difficulté : 4/5**

**Énoncé.** La poutre d'un auvent d'atelier mesure 4 m. Elle repose sur une articulation en $A$ ($x = 0$) et un appui simple en $B$ ($x = 3$ m). Le dernier mètre, de $B$ à $C$ ($x = 4$ m), dépasse de l'appui : il est en **porte-à-faux**.

La poutre porte $P = 6$ kN en $D$ ($x = 1{,}5$ m) et $F = 3$ kN au bout $C$, toutes deux vers le bas. On néglige le poids de la poutre.

1. Calculer les réactions en $A$ et en $B$.
2. Écrire $T_y(x)$ et $M_{fz}(x)$ sur les trois tronçons, en choisissant chaque fois le côté le plus simple.
3. Où le moment fléchissant change-t-il de signe ? Où sa valeur absolue est-elle maximale ?

**Solution**

1. **Réactions.** Moments en $A$ : $3\,Y_B = 6 \times 1{,}5 + 3 \times 4 = 21$, donc $Y_B = 7$ kN ; puis $Y_A = 9 - 7 = 2$ kN.
2. **Tronçons.** Sur $[0\,;\,1{,}5[$, par la gauche : $T_y = -2$ kN, $M_{fz} = 2\,x$. Sur $]1{,}5\,;\,3[$, par la gauche : $T_y = 4$ kN, $M_{fz} = 9 - 4\,x$. Sur $]3\,;\,4]$, par la droite : $T_y = -3$ kN, $M_{fz} = -3\,(4 - x)$.
3. **Signe.** $M_{fz}$ s'annule en $x = 2{,}25$ m. Sa valeur absolue culmine à 3 kN·m, deux fois : $+3$ kN·m sous $P$, $-3$ kN·m sur l'appui $B$.

::: demonstration

**Données.** $A$ est en $x = 0$, $D$ en 1,5 m, $B$ en 3 m et $C$ en 4 m. Les charges $P = 6$ kN en $D$ et $F = 3$ kN en $C$ vont vers le bas ; articulation en $A$, appui simple en $B$.

**On cherche.** $Y_A$, $Y_B$, puis $T_y(x)$ et $M_{fz}(x)$ sur chaque tronçon.

**Raisonnement.** Démonstration directe : PFS sur toute la poutre, puis définition du torseur de cohésion sur trois tronçons, l'un après l'autre.

**Étape 1, les réactions.** Moments en $A$ : $3\,Y_B - 6 \times 1{,}5 - 3 \times 4 = 0$, d'où $Y_B = 7$ kN. Forces : $Y_A = 6 + 3 - 7 = 2$ kN.

**Étape 2, les trois tronçons.**

:::: calcul Effort tranchant et moment fléchissant sur les trois tronçons
- [3] Sur $[0\,;\,1{,}5[$, la partie I ne porte que $Y_A$. On prend l'opposé : $T_y = -2$ kN et

  $$M_{fz}(x) = 2\,x$$

- [3] Sur $]1{,}5\,;\,3[$, la partie I porte $Y_A$ et $P$. Résultante $2 - 6 = -4$, d'où $T_y = 4$ kN.
- [4] Moment en $G$ : $-2\,x$ pour $Y_A$ ; pour $P$, $(1{,}5 - x)\,\vec{x} \wedge (-6\,\vec{y}) = (6\,x - 9)\,\vec{z}$. Somme $4\,x - 9$, dont on prend l'opposé :

  $$M_{fz}(x) = 9 - 4\,x$$

- [3] Sur $]3\,;\,4]$, la partie II ne porte que $F$ : $T_y = -3$ kN, et le transport du moment donne

  $$M_{fz}(x) = -3\,(4 - x)$$

- [4] Raccords : en $x = 1{,}5$, $2 \times 1{,}5 = 3$ et $9 - 6 = 3$ ; en $x = 3$, $9 - 12 = -3$ et $-3 \times 1 = -3$.
- [4] Zéro du tronçon central : $9 - 4\,x = 0$ pour $x = 9/4 = 2{,}25$ m.
- [1] Résultat : $M_{fz}$ s'annule en $x = 2{,}25$ m et

  $$|M_{fz}|_{\max} = 3 \text{ kN·m, en } x = 1{,}5 \text{ m et en } x = 3 \text{ m}$$

::::

**Conclusion.** $Y_A = 2$ kN, $Y_B = 7$ kN. $M_{fz}$ vaut $+3$ kN·m sous $P$, s'annule en $x = 2{,}25$ m, puis vaut $-3$ kN·m sur l'appui $B$ : la poutre fléchit dans un sens, puis dans l'autre.

:::

```python run
POINT_LOAD = 6.0  # kN at D
POINT_LOAD_X = 1.5  # m
END_LOAD = 3.0  # kN at C
SUPPORT_B_X = 3.0  # m
LENGTH = 4.0  # m


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",").replace("-", "−")


reaction_b = (POINT_LOAD * POINT_LOAD_X + END_LOAD * LENGTH) / SUPPORT_B_X
reaction_a = POINT_LOAD + END_LOAD - reaction_b


def bending_moment(x):
    if x <= POINT_LOAD_X:
        return reaction_a * x
    if x <= SUPPORT_B_X:
        return reaction_a * x - POINT_LOAD * (x - POINT_LOAD_X)
    return END_LOAD * (x - LENGTH)


zero = (POINT_LOAD * POINT_LOAD_X) / (POINT_LOAD - reaction_a)
print(f"Y_A = {fr(reaction_a, 0)} kN ; Y_B = {fr(reaction_b, 0)} kN")
for x in (0.0, 1.5, 2.25, 3.0, 4.0):
    print(f"x = {fr(x)} m : Mfz = {fr(bending_moment(x) + 0.0, 1)} kN·m")
print(f"Mfz s'annule en x = {fr(zero)} m")
```

![Exercice 5 : poutre d'auvent de 4 m, articulation en A, appui en B à 3 m, porte-à-faux jusqu'à C ; P = 6 kN à 1,5 m, F = 3 kN en C ; Y_A = 2 kN, Y_B = 7 kN ; Mfz exact : +3 kN·m sous P, nul en x = 2,25 m, −3 kN·m sur B, 0 en C](img/coh-auvent.svg)

**Sur le graphe.**

- **En haut.** La poutre, ses deux charges et ses deux réactions, à l'échelle des abscisses du diagramme.
- **Ligne brisée orange.** $M_{fz}$ monte à $+3$ kN·m sous $P$, descend en ligne droite jusqu'à $-3$ kN·m sur $B$, puis remonte à 0 au bout.
- **Interprétation.** Deux sections sont aussi sollicitées l'une que l'autre, sous $P$ et sur l'appui $B$ ; entre elles, en $x = 2{,}25$ m, la courbure change de sens.

## Exercice 6 — Le poteau de la potence

**Difficulté : 4/5**

Le poteau de la potence mesure 3 m ; il est encastré dans le sol, en $O$. Son axe $\vec{x}$ part du sol ($x = 0$) et monte ; $\vec{y}$ pointe vers la gauche, $\vec{z}$ vers vous. En haut, il porte la flèche de $L = 2$ m chargée au bout par $F = 4\,905$ N. On néglige le poids du poteau et de la flèche.

![Le poteau de la potence (3 m, encastré dans le sol, axe x vers le haut, axe y vers la gauche) porte en haut la flèche de 2 m chargée par F = 4 905 N au bout ; coupure en G à la hauteur x](img/coh-ex3-montage.svg)

1. Quelle partie choisir pour calculer le torseur de cohésion du poteau à la hauteur $x$ ?
2. Calculer $N(x)$, $T_y(x)$ et $M_{fz}(x)$.
3. Nommer la sollicitation du poteau.

**Solution**

1. **Côté.** La partie II (haut du poteau et flèche) ne porte que $F$ : on calcule par la droite, sans les réactions du sol.
2. **Composantes.** $F$ est parallèle à l'axe du poteau : $N = -4\,905$ N et $T_y = 0$. Son bras de levier par rapport à $G$ vaut toujours 2 m : $M_{fz} = -9\,810$ N·m, quelle que soit la hauteur.
3. **Sollicitation.** Compression et flexion à la fois : c'est une **sollicitation composée**, traitée dans le fil 3.

::: demonstration

**Données.** Le poteau mesure $H = 3$ m, axe $\vec{x}$ vers le haut, $\vec{y}$ vers la gauche. La charge $F = 4\,905$ N est verticale vers le bas, à $L = 2$ m de l'axe du poteau, du côté $-\vec{y}$.

**On cherche.** $N(x)$, $T_y(x)$ et $M_{fz}(x)$ pour $0 \le x \le 3$ m.

**Raisonnement.** Démonstration directe : on réduit en $G$ les actions extérieures sur la partie II, par le transport des moments.

**Étape 1, la charge dans le repère du poteau.** Vers le bas, c'est $-\vec{x}$. Le point d'application $B$ est à la hauteur $H$ et à la distance $L$ du côté $-\vec{y}$ :

$$\vec{F} = -F\,\vec{x}$$

**Étape 2, les composantes.**

:::: calcul Torseur de cohésion du poteau par la droite
- [3] Par la droite, la résultante de cohésion est la seule force sur II :

  $$N = -F$$

- [4] $\vec{F}$ n'a pas de composante selon $\vec{y}$ : $T_y = 0$, pour tout $x$.
- [3] Vecteur de $G$ (hauteur $x$) au point $B$ (hauteur $H$, à la distance $L$ côté $-\vec{y}$) :

  $$\vec{GB} = (H - x)\,\vec{x} - L\,\vec{y}$$

- [4] Produit vectoriel, avec $\vec{x} \wedge \vec{x} = \vec{0}$ et $\vec{y} \wedge \vec{x} = -\vec{z}$ :

  $$\vec{GB} \wedge (-F\,\vec{x}) = -L\,F\,\vec{z}$$

- [4] Le terme en $(H - x)$ a disparu : $x$ ne figure plus dans le résultat, le moment est constant.
- [3] Application numérique, avec $F = 4\,905$ N et $L = 2$ m :

  $$N = -4\,905 \text{ N} \qquad M_{fz} = -2 \times 4\,905 = -9\,810 \text{ N·m}$$

- [1] Résultat, pour $0 \le x \le 3$ m :

  $$N(x) = -4\,905 \text{ N} \quad \text{et} \quad M_{fz}(x) = -9\,810 \text{ N·m}$$

::::

**Étape 3, vérifier par la gauche.** Le PFS sur toute la potence donne l'action du sol en $O$ : la force $+F\,\vec{x}$ et le moment $+L\,F\,\vec{z}$. Cette force passe par $O$ et $G$, donc son moment en $G$ est nul. On prend l'opposé : $N = -F$ et $M_{fz} = -L\,F$, comme par la droite.

**Conclusion.** En toute section du poteau, $N = -4\,905$ N (compression) et $|M_{fz}| = 9\,810$ N·m, constant sur les 3 m : flexion et compression, une sollicitation composée.

:::

```python run
LOAD = 500 * 9.81  # N, vertical, downwards
ARM = 2.0  # m, from the post axis to the load
HEIGHT = 3.0  # m


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")
    return text.replace("-", "−")


for x in (0.0, 1.5, 3.0):
    # GB = (HEIGHT - x) x - ARM y ; F = -LOAD x
    gb_x, gb_y = HEIGHT - x, -ARM
    f_x, f_y = -LOAD, 0.0
    moment = gb_x * f_y - gb_y * f_x  # z component of GB ^ F
    line = f"x = {fr(x, 1)} m : N = {fr(f_x)} N, "
    print(line + f"Ty = {fr(f_y)} N, Mfz = {fr(moment)} N·m")
```

![Diagrammes exacts le long du poteau (hauteur x de 0 à 3 m) : N(x) = −4 905 N constant (compression) ; Mfz(x) = −9 810 N·m constant sur toute la hauteur](img/coh-ex3-diagrammes.svg)

**Sur le graphe.**

- **Diagramme vert.** $N = -4\,905$ N sur toute la hauteur : le poteau porte la charge en compression.
- **Diagramme orange.** $M_{fz} = -9\,810$ N·m, constant : le bras de levier de $F$ reste 2 m, quelle que soit la hauteur de la coupure.
- **Interprétation.** Chaque section du poteau est comprimée **et** fléchie : c'est une sollicitation composée.

**Décision : on ne dimensionne pas le poteau comme une simple colonne comprimée.** Le moment de 9 810 N·m est présent à toutes les hauteurs. On calculera le poteau en flexion et compression combinées (fil 3). L'encastrement au sol devra aussi reprendre ce moment.

## Exercice 7 — Le bras incliné d'une potence pivotante (exercice pivot : projeter la charge, puis choisir le bras)

**Difficulté : 5/5**

**Énoncé.** Pour gagner de la hauteur sous crochet, on propose de remplacer la flèche horizontale d'une potence par un bras incliné. Le bras $AB$ mesure $L = 2{,}5$ m ; il est encastré dans le fût en $A$ et monte à $\theta = 30°$ au-dessus de l'horizontale. Le palan exerce en $B$ la charge $F = 4\,905$ N, verticale, vers le bas.

On néglige le poids du bras.

Le repère est lié au bras : $\vec{x}$ va de $A$ vers $B$, $\vec{y}$ lui est perpendiculaire, vers le haut, et $\vec{z}$ pointe vers vous.

![Exercice 7 : bras AB de 2,5 m encastré en A, incliné de 30° ; charge verticale F = 4 905 N en B ; repère du bras x le long de AB, y perpendiculaire ; portée horizontale 2,165 m ; composantes −2 452,5 N selon x et ≈ −4 248 N selon y](img/coh-bras-incline.svg)

**Rappel.** [Trigonométrie dans le triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) : dans un triangle rectangle d'angle $\theta$, le côté adjacent vaut hypoténuse × $\cos\theta$ et le côté opposé hypoténuse × $\sin\theta$.

**Rappel.** [Torseurs et statique](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) : le moment d'une force en un autre point se transporte par $\vec{M}_G = \vec{M}_B + \vec{GB} \wedge \vec{R}$.

1. Écrire $\vec{F}$ dans le repère $(\vec{x}, \vec{y})$ du bras.
2. Calculer par la droite le torseur de cohésion en $G$, d'abscisse $x$ le long du bras.
3. Donner ses valeurs à l'encastrement et nommer la sollicitation.
4. Comparer avec une flèche horizontale de même portée, puis décider.

**Solution**

1. **Projection.** La verticale vers le haut s'écrit $\sin 30°\,\vec{x} + \cos 30°\,\vec{y}$. Donc $\vec{F} \approx -2\,452{,}5\,\vec{x} - 4\,248\,\vec{y}$, en N.
2. **Torseur.** La partie II ne porte que $\vec{F}$ : $N = -2\,452{,}5$ N, $T_y \approx -4\,248$ N et $M_{fz}(x) \approx -4\,248\,(2{,}5 - x)$ N·m.
3. **Encastrement.** En $x = 0$ : $M_{fz} \approx -10\,620$ N·m. Le bras est comprimé et fléchi : sollicitation **composée**.
4. **Comparaison.** Une flèche horizontale de même portée, $2{,}5 \cos 30° \approx 2{,}165$ m, donne $N = 0$, $T_y = -4\,905$ N et le même moment, environ $-10\,620$ N·m : $F \cos\theta \times L$ et $F \times L \cos\theta$ sont le même produit.

**Décision : on ne retient le bras incliné que si la hauteur sous crochet l'exige.** Incliner le bras ne soulage pas l'encastrement : le moment y reste d'environ 10 620 N·m, comme pour une flèche horizontale de même portée. Le bras subit en plus une compression de 2 452,5 N. On le dimensionne donc en flexion et compression combinées.

::: demonstration

**Données.** $L = 2{,}5$ m ; $\theta = 30°$ ; $F = 4\,905$ N verticale, vers le bas, en $B$ ; encastrement en $A$ ; repère $(\vec{x}, \vec{y}, \vec{z})$ lié au bras.

**On cherche.** Les composantes de $\vec{F}$ dans ce repère, le torseur de cohésion en $G$, sa valeur en $A$, et la comparaison avec un bras horizontal.

**Raisonnement.** Démonstration directe : on projette la charge sur les axes du bras par la trigonométrie. On réduit ensuite en $G$ l'action sur la partie II, par le transport des moments.

**Étape 1, projeter la charge.** Le vecteur unitaire vertical vers le haut fait l'angle $\theta$ avec $\vec{y}$ ; ses projections sont $\sin\theta$ sur $\vec{x}$ et $\cos\theta$ sur $\vec{y}$ :

$$\vec{F} = -F\sin\theta\,\vec{x} - F\cos\theta\,\vec{y}$$

:::: calcul Composantes de la charge dans le repère du bras
- [3] Valeurs exactes de l'angle de 30° :

  $$\sin 30° = \frac{1}{2} \qquad \cos 30° = \frac{\sqrt{3}}{2}$$

- [4] Selon $\vec{x}$ : $-4\,905 \times 0{,}5 = -2\,452{,}5$ N.
- [4] Selon $\vec{y}$ : $-4\,905 \times 0{,}8660 \approx -4\,248$ N.
- [1] Résultat :

  $$\vec{F} \approx -2\,452{,}5\,\vec{x} - 4\,248\,\vec{y} \quad \text{(N)}$$

::::

**Étape 2, réduire en G.** Par la droite, le torseur de cohésion est égal à l'action sur II. Sa résultante donne $N$ et $T_y$ ; son moment se transporte de $B$, où il est nul, en $G$.

:::: calcul Torseur de cohésion du bras par la droite
- [3] Résultante : $N = -F\sin\theta$ et

  $$T_y = -F\cos\theta$$

- [3] Transport du moment, avec $\vec{GB} = (L - x)\,\vec{x}$ :

  $$\vec{M}_G = (L - x)\,\vec{x} \wedge (-F\sin\theta\,\vec{x} - F\cos\theta\,\vec{y})$$

- [4] Comme $\vec{x} \wedge \vec{x} = \vec{0}$ et $\vec{x} \wedge \vec{y} = \vec{z}$, seul le terme en $\vec{y}$ reste : $M_{fz}(x) = -F\cos\theta\,(L - x)$.
- [4] En $A$, $x = 0$ : $-4\,248 \times 2{,}5 \approx -10\,620$ N·m.
- [1] Résultat, à l'encastrement :

  $$N = -2\,452{,}5 \text{ N} \quad T_y \approx -4\,248 \text{ N} \quad M_{fz} \approx -10\,620 \text{ N·m}$$

::::

**Étape 3, comparer.** $F\cos\theta \times L = F \times L\cos\theta$ : le moment à l'encastrement est la charge fois la **portée horizontale**, $L\cos\theta \approx 2{,}165$ m. Une flèche horizontale de 2,165 m donne donc le même moment, sans effort normal.

**Conclusion.** Le bras incliné est comprimé ($N = -2\,452{,}5$ N) et fléchi ($|M_{fz}| \approx 10\,620$ N·m en $A$) : sollicitation composée. À portée égale, le moment d'encastrement ne change pas.

:::

```python run
from math import cos, radians, sin

LOAD = 4905  # N, vertical, downwards
ARM_LENGTH = 2.5  # m
ANGLE = radians(30)  # above the horizontal


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")
    return text.replace("-", "−")


normal_force = -LOAD * sin(ANGLE)
shear_force = -LOAD * cos(ANGLE)
root_moment = shear_force * ARM_LENGTH
reach = ARM_LENGTH * cos(ANGLE)
horizontal_root_moment = -LOAD * reach
print(f"bras incliné : N = {fr(normal_force, 1)} N, Ty = {fr(shear_force)} N")
print(f"Mfz à l'encastrement = {fr(root_moment)} N·m")
print(f"portée horizontale = {fr(reach, 3)} m")
print(f"flèche horizontale : N = 0 N, Ty = {fr(-LOAD)} N")
print(f"son Mfz à l'encastrement = {fr(horizontal_root_moment)} N·m")
```

![Exercice 7 : diagrammes exacts le long du bras incliné (x de 0 à 2,5 m) : N = −2 452,5 N constant ; Ty ≈ −4 248 N constant ; Mfz(x) ≈ −4 248 (2,5 − x), de ≈ −10 620 N·m à l'encastrement à 0 en B](img/coh-bras-diagrammes.svg)

**Sur le graphe.**

- **Droite verte.** $N = -2\,452{,}5$ N tout le long : le bras est comprimé d'un bout à l'autre.
- **Droite bleue.** $T_y \approx -4\,248$ N, constant, plus petit que $F$ en valeur absolue : une partie de la charge comprime le bras au lieu de le cisailler.
- **Droite orange.** $M_{fz}$ monte de $-10\,620$ N·m en $A$ à 0 en $B$, comme pour la flèche horizontale de même portée.
- **Interprétation.** L'encastrement $A$ reste la section la plus sollicitée ; l'inclinaison ajoute une compression sans réduire le moment.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Dans une barre, la partie droite pousse la partie gauche avec 3 000 N, dans le sens $-\vec{x}$. Donnez $N$ et la sollicitation.
2. La partie gauche d'une poutre ne reçoit de l'extérieur qu'une force de 4 kN vers le haut. Calculez $T_y$ dans la coupure.
3. Une poutre de 1,5 m est encastrée à gauche. Elle porte 2 000 N vers le bas à son bout libre. Calculez $M_{fz}$ à l'encastrement.
4. Dans une section, l'effort normal vaut −2 kN et le moment fléchissant 500 N·m ; tout le reste est nul. La sollicitation est-elle simple ou composée ?
5. Cette question vient du cours sur les torseurs. Une force de 200 N passe à 0,3 m d'un point. Calculez son moment en ce point, en valeur absolue.

**Solution**

1. **−3 000 N, compression.** II agit sur I dans le sens $-\vec{x}$. À revoir : [La définition](#la-definition-les-actions-de-ii-sur-i).
2. **−4 kN.** Par la gauche, on prend l'opposé des actions extérieures. À revoir : [Calcul par la gauche ou par la droite](#calcul-par-la-gauche-ou-par-la-droite).
3. **−3 000 N·m.** La charge de 2 000 N a un bras de levier de 1,5 m. À revoir : [Des fonctions de x : les diagrammes](#des-fonctions-de-x-les-diagrammes).
4. **Composée.** Elle mêle compression et flexion. À revoir : [Les sollicitations simples](#les-sollicitations-simples).
5. **60 N·m.** On multiplie 200 par 0,3. À revoir : [torseurs et statique](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md).

## L'essentiel

- Le torseur de cohésion, ce sont les actions de II (droite) sur I (gauche), réduites en $G$ :
  - $\boldsymbol{\{\mathcal{T}_{\text{coh}}\}_G = \{\mathcal{T}_{\text{II} \to \text{I}}\}_G}$
- On le calcule d'un seul côté, celui qui a le moins d'actions :
  - $\boldsymbol{\{\mathcal{T}_{\text{coh}}\}_G = -\{\mathcal{T}_{\text{ext} \to \text{I}}\}_G}$
  - $\boldsymbol{\{\mathcal{T}_{\text{coh}}\}_G = \{\mathcal{T}_{\text{ext} \to \text{II}}\}_G}$
- Six composantes : $N$ allonge, $T_y$ et $T_z$ font glisser, $M_t$ tord, $M_{fy}$ et $M_{fz}$ fléchissent.
- Le signe de l'effort normal dit traction ou compression :
  - $\boldsymbol{N > 0 \text{ : traction}}$
  - $\boldsymbol{N < 0 \text{ : compression}}$
- Sollicitations simples : traction ou compression, cisaillement, torsion, flexion. Si plusieurs se mélangent, la sollicitation est composée.
- Les composantes sont des fonctions de $x$ ; un tronçon par intervalle entre deux charges. Exemple de la console :
  - $\boldsymbol{M_{fz}(x) = -F\,(L - x)}$
- Image mentale : couper la poutre et regarder ce que la partie droite doit faire pour retenir la partie gauche.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Écrire le torseur de cohésion | actions de II sur I, réduites en $G$ | Les formules |
| Choisir le côté de calcul | le côté qui a le moins d'actions | Exemple travaillé |
| Calculer par la gauche | $-\{\mathcal{T}_{\text{ext} \to \text{I}}\}_G$ | Exemple travaillé |
| Calculer par la droite | $\{\mathcal{T}_{\text{ext} \to \text{II}}\}_G$ | Exemple travaillé |
| Lire le signe de l'effort normal | $N > 0$ traction, $N < 0$ compression | Exercice 1 |
| Traiter une poutre avec une charge au milieu | un tronçon de chaque côté de la charge | Exercice 2 |
| Nommer la sollicitation | composantes non nulles, tableau des sollicitations simples | Exercice 3 |
| Traiter une charge répartie | résultante $q\,x$ en $x/2$ ; $M_{fz}$ parabolique, maximal où $T_y = 0$ | Exercice 4 |
| Découper en tronçons avec porte-à-faux | un tronçon par intervalle, côté le plus simple | Exercice 5 |
| Contrôler un résultat | refaire le calcul par l'autre côté : même torseur | Exemple travaillé |
| Trouver la section la plus sollicitée | diagrammes de $N$, $T_y$, $M_{fz}$ | Exemple travaillé, exercice 2 |
| Reconnaître une sollicitation composée | $N$ ou $M_t$ non nul en même temps que $M_f$ | Exercice 6 |
| Traiter une poutre inclinée | projeter les charges sur $\vec{x}$ et $\vec{y}$ de la poutre | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA, 2017 (PDF)](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) : définition et composantes du torseur de cohésion ; preuves « Pourquoi six composantes » et « Les deux façons de calculer ».
- [Christian La Borderie, *Efforts de cohésion*, ISA BTP, université de Pau (PDF)](https://clb.perso.univ-pau.fr/rdm/isa1/cours/cohesion.pdf) : mêmes preuves, et « Le moment d'une charge au bout d'une console ».

## Vidéos et liens

- [Vidéo — Petitcuenot SII : RDM, torseur de cohésion](https://www.youtube.com/watch?v=e5_TW_hbnaI)
- [Vidéo — Frederic Bruyere : le torseur de cohésion, 2e application](https://www.youtube.com/watch?v=taAfQ18Wn-4)
- [Vidéo — Raphaël Allais : les actions mécaniques en RDM, torseur de cohésion et contraintes](https://www.youtube.com/watch?v=lygHs6I0Hp0)
- [YouTube — torseur de cohésion, cours de RDM](https://www.youtube.com/results?search_query=torseur+de+coh%C3%A9sion+RDM+cours)
- [YouTube — diagrammes effort tranchant et moment fléchissant](https://www.youtube.com/results?search_query=diagramme+effort+tranchant+moment+fl%C3%A9chissant)
- [YouTube — sollicitations simples en RDM](https://www.youtube.com/results?search_query=sollicitations+simples+RDM+traction+torsion+flexion)
- [Torseurs et statique (cours de mathématiques)](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
