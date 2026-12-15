---
id: Timmy-RDM-BAS-TCOH-001
titre: Torseur de cohésion : ce qui se passe à l'intérieur d'une poutre
niveau: avance
classe: BAC+1
tags: [but-gmp, R2.02, torseur de cohésion, effort normal, effort tranchant, moment fléchissant, moment de torsion, sollicitations]
ordre: 2
resume: On coupe la poutre par la pensée en un point G ; la partie droite agit sur la partie gauche par un torseur, le torseur de cohésion. Ses six composantes N, Ty, Tz, Mt, Mfy, Mfz disent si la poutre est tendue, cisaillée, tordue ou fléchie, et comment ces efforts varient le long de la poutre.
---

> **Fil rouge 1 (bases de la RDM)** · **Vient de** : [hypothèses et modèle poutre](hypotheses-modele-poutre.md), [statique du solide](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md) · outil maths : [torseurs et statique](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) (transport des moments) · **Sert à** : [contrainte, déformation et essai de traction](contrainte-deformation-essai-traction.md), [traction et compression](traction-compression.md), [cisaillement](cisaillement.md), [torsion](torsion.md), flexion (fil 2)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.02 « Dimensionnement des structures » (torseur de cohésion, sollicitations simples, diagrammes des efforts intérieurs) ; repère : fiche F112 « RDM » du PPN du DUT GMP 2010

# Ce que la notion représente

## Couper la poutre par la pensée

La statique vous a appris à calculer les actions **extérieures** sur une poutre : la charge, les réactions des appuis. Elle ne dit rien de ce qui se passe **à l'intérieur** de la matière.

Or c'est là que la poutre casse. Pour le voir, on coupe la poutre **par la pensée** en une section droite de centre $G$, à l'abscisse $x$. Cette coupure n'existe pas sur la pièce : on l'appelle **coupure fictive**.

::: facile
On coupe la poutre en pensée.
La coupe passe par un point G.
G est à la distance x du début de la poutre.
La coupe est imaginaire.
:::

## Deux parties qui se tiennent

La coupure sépare la poutre en deux morceaux. La **partie gauche I** va du début de la poutre jusqu'à $G$ ; la **partie droite II** va de $G$ jusqu'au bout.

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

Selon les composantes non nulles, on nomme la **sollicitation** : traction, cisaillement, torsion, flexion.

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
- **Méthode.** La colonne de gauche est la résultante de II sur I : $\vec{R} = N\,\vec{x} + T_y\,\vec{y} + T_z\,\vec{z}$. La colonne de droite est le moment en $G$.
- **Résultat.** Le moment en $G$ s'écrit $\vec{M}_G = M_t\,\vec{x} + M_{fy}\,\vec{y} + M_{fz}\,\vec{z}$.
- **Interprétation.** La partie I reçoit le torseur de cohésion (en violet) ; la partie II reçoit l'opposé (en gris) : c'est le principe des actions mutuelles.

![Coupure fictive d'une poutre sur deux appuis chargée par F1 et F2 : la partie gauche I reçoit de la partie droite II le torseur de cohésion N, Ty, Mfz en violet ; la partie II reçoit l'opposé en gris](img/coh-coupure.svg)

**La convention de signe de ce cours.** Les composantes sont comptées positives dans le sens des axes, pour l'action de II sur I :

- $N > 0$ : II tire sur I, la poutre est **tendue** ; $N < 0$ : elle est **comprimée** ;
- $T_y > 0$ : II pousse I vers le haut ($+\vec{y}$) ;
- $M_{fz} > 0$ : II fait tourner I dans le sens trigonométrique (autour de $+\vec{z}$). Une poutre sur deux appuis chargée vers le bas a alors $M_{fz} > 0$.

## Calcul par la gauche ou par la droite

La poutre entière est en équilibre, et chacune de ses parties aussi. Le principe fondamental de la statique (PFS), appliqué à la partie I, donne $\{\mathcal{T}_{\text{ext} \to \text{I}}\} + \{\mathcal{T}_{\text{II} \to \text{I}}\} = \{0\}$. On en tire deux façons de calculer :

$$\{\mathcal{T}_{\text{coh}}\}_G = -\{\mathcal{T}_{\text{ext} \to \text{I}}\}_G$$

Le même raisonnement sur la partie II, avec les actions mutuelles, donne :

$$\{\mathcal{T}_{\text{coh}}\}_G = \{\mathcal{T}_{\text{ext} \to \text{II}}\}_G$$

**Ce que cela représente.**

- **Données.** Sur la flèche de la potence, I porte l'encastrement (deux inconnues de réaction), II ne porte que la charge $F$.
- **Méthode.** On réduit en $G$ les actions extérieures d'un côté, avec le [transport des moments](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) : $\vec{M}_G = \vec{M}_A + \vec{GA} \wedge \vec{R}$.
- **Résultat.** Par la droite, sans calculer les réactions : $T_y = -F$ et $M_{fz} = -F\,(L - x)$.
- **Interprétation.** On choisit le côté qui a **le moins d'actions** : moins de calcul, moins d'erreurs. Les deux côtés donnent le même torseur.

Voici d'où viennent ces deux formules, pas à pas.

:::: calcul D'où viennent les deux formules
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
- **Interprétation.** Chaque composante annonce une contrainte : $N$ et $M_f$ donnent des contraintes normales $\sigma$, $T$ et $M_t$ des contraintes tangentielles $\tau$.

## Les sollicitations simples

Quand une seule sorte de composante est non nulle, la sollicitation est **simple** et porte un nom :

| Sollicitation | Composantes non nulles | Exemple |
|---|---|---|
| traction ($N > 0$) ou compression ($N < 0$) | $N$ seul | tige de suspension du palan |
| cisaillement | $T$ seul | axe de la chape du crochet |
| torsion | $M_t$ seul | arbre du tambour du palan |
| flexion pure | $M_f$ seul | tronçon central d'une poutre portant deux charges égales symétriques |
| flexion simple | $T$ et $M_f$ | flèche de la potence |

Quand plusieurs sortes coexistent ($N$ et $M_f$, par exemple), la sollicitation est **composée** : le fil 3 la traite.

## Des fonctions de x : les diagrammes

Les composantes changent quand on déplace la coupure : ce sont des **fonctions** de l'abscisse $x$. Pour la flèche de la potence, coupée en $G$ d'abscisse $x$, le moment de $F$ en $G$ a pour bras de levier $L - x$ :

$$M_{fz}(x) = -F\,(L - x)$$

**Ce que cela représente.**

- **Données.** $F = 4\,905$ N, $L = 2$ m, $x$ entre 0 et 2 m.
- **Méthode.** On remplace aux deux bouts : $M_{fz}(0) = -4\,905 \times 2$ et $M_{fz}(2) = -4\,905 \times 0$.
- **Résultat.** $M_{fz}(0) = -9\,810$ N·m à l'encastrement et $M_{fz}(2) = 0$ au bout.
- **Interprétation.** Le graphe d'une composante en fonction de $x$ s'appelle un **diagramme** : il montre la **section la plus sollicitée**, ici l'encastrement. Le fil 2 les détaille.

| Symbole | Signification | Exemple GMP |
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

**La flèche de la potence est une poutre console de longueur $L = 2$ m, encastrée en $A$ ($x = 0$). Le palan exerce en $B$ ($x = L$) la charge $F = 4\,905$ N vers le bas. Déterminer le torseur de cohésion en toute section, puis tracer les diagrammes de $T_y$ et $M_{fz}$.**

![La flèche de la potence modélisée en poutre console : encastrement en A (x = 0), charge F = 4 905 N vers le bas en B (x = L = 2 m), coupure fictive en G à l'abscisse x](img/coh-console.svg)

**Étape 1, choisir le côté.** On coupe en $G$, d'abscisse $x$ entre 0 et 2 m. La partie I porte l'encastrement, avec deux réactions inconnues ; la partie II ne porte que $F$. On calcule donc **par la droite** :

$$\{\mathcal{T}_{\text{coh}}\}_G = \{\mathcal{T}_{\text{ext} \to \text{II}}\}_G$$

**Étape 2, la résultante.** La seule action sur II est $\vec{F} = -F\,\vec{y}$. Elle n'a pas de composante selon $\vec{x}$ :

$$N = 0$$

Sa composante selon $\vec{y}$ donne l'effort tranchant :

$$T_y = -F = -4\,905 \text{ N}$$

**Étape 3, le moment en $G$.** On transporte le moment de $\vec{F}$ de $B$ en $G$.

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

> **Piège classique** : prendre les actions extérieures sur I sans changer le signe. Par la gauche, le torseur de cohésion est l'**opposé** des actions sur I ; par la droite, il est **égal** aux actions sur II. Vérifiez toujours par l'autre côté en un point simple.

> **Piège n°2** : oublier une action d'un côté de la coupure, ou en compter une de l'autre côté. Faites le dessin de la partie isolée avec **toutes** ses actions, et seulement les siennes. Une charge située exactement en $G$ demande de couper juste avant et juste après.

> **Piège n°3** : écrire une seule expression pour toute la poutre. Dès qu'une charge ou un appui se trouve entre les deux bouts, les composantes changent de formule : il faut un **tronçon** par intervalle, avec sa propre coupure.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Poutre sur deux appuis chargée au milieu

Une poutre de 4 m repose sur une articulation en $A$ ($x = 0$) et un appui simple en $B$ ($x = 4$ m). Une charge de 10 kN vers le bas s'applique en $C$, au milieu ($x = 2$ m).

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
P, L, a = 10.0, 4.0, 2.0
YB = P * a / L
YA = P - YB
print(f"YA = {YA:.1f} kN, YB = {YB:.1f} kN")


def shear(x):
    return -YA if x < a else YB


def moment(x):
    return YA * x if x <= a else YB * (L - x)


for x in (0.0, 1.0, 2.0, 3.0, 4.0):
    if x == a:
        print(f"x = {x:.0f} m : Ty jumps from {-YA:+.1f} to {YB:+.1f} kN, Mfz = {moment(x):.1f} kN·m")
    else:
        print(f"x = {x:.0f} m : Ty = {shear(x):+.1f} kN, Mfz = {moment(x):.1f} kN·m")
```

![Diagrammes exacts de la poutre sur deux appuis : Ty(x) = −5 kN de 0 à 2 m puis +5 kN de 2 à 4 m ; Mfz(x) = 5x puis 20 − 5x, en triangle, maximum 10 kN·m au milieu](img/coh-ex1-diagrammes.svg)

**Sur le graphe.**

- **Diagramme bleu.** $T_y$ saute de $-5$ à $+5$ kN sous la charge : le saut vaut la charge, 10 kN.
- **Diagramme orange.** $M_{fz}$ est un triangle, de 0 aux appuis à 10 kN·m au milieu.
- **Interprétation.** Le moment est maximal là où $T_y$ change de signe : c'est la section à dimensionner.

## Exercice 2 — Reconnaître la sollicitation de trois pièces du palan

Pour chaque pièce, écrire le torseur de cohésion dans la section indiquée et nommer la sollicitation. On néglige le poids des pièces ; $F = 4\,905$ N.

1. La **tige de suspension** du palan, verticale, axe $\vec{x}$ vers le haut : elle porte $F$ à son bout bas.
2. L'**axe de la chape** du crochet : la patte du crochet tire l'axe vers le bas avec $F$, les deux joues de la chape le retiennent. Section : un plan entre une joue et la patte.
3. L'**arbre du tambour** du palan : le câble porte $F$ sur un tambour de rayon 0,1 m ; deux paliers, de part et d'autre du tambour, reprennent la force $F$ ; un accouplement relie l'arbre au moteur, à droite. Section : entre le palier de droite et l'accouplement.

**Solution**

1. **Tige.** Par la gauche (partie basse I), $N = +F = 4\,905$ N, le reste est nul : **traction**.
2. **Axe.** Chaque joue retient $F/2$ ; dans le plan de cisaillement, le bras de levier est nul : $T_y = -2\,452{,}5$ N seul, **cisaillement**.
3. **Arbre.** L'accouplement ne transmet qu'un couple : $M_t = F\,r = 490{,}5$ N·m seul, **torsion**.

::: demonstration

**Données.** $F = 4\,905$ N ; deux joues sur l'axe ; rayon du tambour $r = 0{,}1$ m ; les paliers reprennent $F$ ; un accouplement ne transmet qu'un couple autour de $\vec{x}$.

**On cherche.** Le torseur de cohésion de chaque pièce dans la section indiquée.

**Raisonnement.** Démonstration directe : pour chaque pièce, on isole le côté qui a le moins d'actions et on applique la définition du torseur de cohésion.

:::: calcul Les trois torseurs de cohésion
- [3] Tige : la partie basse I porte la charge, $-F\,\vec{x}$, sur son axe. Par la gauche, on prend l'opposé :

  $$N = F = 4\,905 \text{ N}$$

- [4] La charge passe par l'axe de la tige : son moment en $G$ est nul, donc $M_t = M_{fy} = M_{fz} = 0$, et $T_y = T_z = 0$.
- [3] Axe : la patte tire avec $F$, les deux joues symétriques retiennent chacune la moitié :

  $$\frac{F}{2} = \frac{4\,905}{2} = 2\,452{,}5 \text{ N}$$

- [4] La partie I (côté joue gauche) reçoit de la joue la moitié de $F$, vers le haut ($+\vec{y}$). Par la gauche, on prend l'opposé : $T_y = -2\,452{,}5$ N.
- [4] On admet, comme dans le cours de [cisaillement](cisaillement.md), que l'action de la joue s'exerce au ras du plan de coupure. Son bras de levier par rapport à $G$ est nul, donc $M_{fz} = 0$.
- [3] Arbre : la partie II (côté moteur) ne reçoit que le couple du moteur, qui équilibre le couple du câble sur le tambour. Le sens d'enroulement du câble est libre : on le choisit pour que ce couple soit positif autour de $\vec{x}$ :

  $$M_t = F\,r = 4\,905 \times 0{,}1 = 490{,}5 \text{ N·m}$$

- [4] Les paliers sont du côté I et l'accouplement ne transmet aucune force : $N = T_y = T_z = 0$ et $M_{fy} = M_{fz} = 0$.
- [1] Résultat : tige $N = 4\,905$ N (traction) ; axe $T_y = -2\,452{,}5$ N (cisaillement) ; arbre $M_t = 490{,}5$ N·m (torsion).

::::

**Conclusion.** La tige est en traction ($N = 4\,905$ N), l'axe est cisaillé ($T = 2\,452{,}5$ N par plan), l'arbre est en torsion ($M_t = 490{,}5$ N·m).

:::

```python run
F = 500 * 9.81
r = 0.1
print(f"tige : N = {F:.0f} N (traction)")
print(f"axe : T = {F / 2:.1f} N par plan (cisaillement)")
print(f"arbre : Mt = {F * r:.1f} N·m (torsion)")
```

![Trois pièces de la potence et leur sollicitation : la tige de suspension en traction (N = 4 905 N), l'axe de chape dans ses deux plans de cisaillement (T = 2 452,5 N chacun), l'arbre du tambour en torsion (Mt = 490,5 N·m)](img/coh-ex2-pieces.svg)

**Sur le schéma.**

- **Tige.** La coupure (en rouge) est tirée par $N$ vers le haut : la partie basse est retenue par la partie haute.
- **Axe.** Les deux plans de cisaillement sont entre les joues et la patte ; chacun porte la moitié de $F$.
- **Arbre.** Les paliers gris reprennent $F$ ; entre le palier de droite et le moteur, seul le moment $M_t$ passe.
- **Interprétation.** Trois pièces, trois sollicitations simples : chacune aura son cours et sa formule de dimensionnement.

## Exercice 3 — Le poteau de la potence (exercice pivot : sollicitations composées de la potence)

Le poteau de la potence mesure 3 m ; il est encastré dans le sol. Son axe $\vec{x}$ part du sol ($x = 0$) et monte ; $\vec{y}$ pointe vers la gauche, $\vec{z}$ vers vous. En haut, il porte la flèche de $L = 2$ m chargée au bout par $F = 4\,905$ N.

![Le poteau de la potence (3 m, encastré dans le sol, axe x vers le haut, axe y vers la gauche) porte en haut la flèche de 2 m chargée par F = 4 905 N au bout ; coupure en G à la hauteur x](img/coh-ex3-montage.svg)

1. Quelle partie choisir pour calculer le torseur de cohésion du poteau à la hauteur $x$ ?
2. Calculer $N(x)$, $T_y(x)$ et $M_{fz}(x)$.
3. Nommer la sollicitation du poteau.

**Solution**

1. **Côté.** La partie II (haut du poteau et flèche) ne porte que $F$ : on calcule par la droite, sans les réactions du sol.
2. **Composantes.** $F$ est parallèle à l'axe du poteau : $N = -4\,905$ N et $T_y = 0$. Son bras de levier par rapport à $G$ vaut toujours 2 m : $M_{fz} = -9\,810$ N·m, quelle que soit la hauteur.
3. **Sollicitation.** Compression et flexion à la fois : c'est une **sollicitation composée**, traitée dans le fil 3.

::: demonstration

**Données.** Poteau de 3 m, axe $\vec{x}$ vers le haut, $\vec{y}$ vers la gauche ; charge $F = 4\,905$ N verticale vers le bas, à 2 m de l'axe du poteau, du côté $-\vec{y}$.

**On cherche.** $N(x)$, $T_y(x)$ et $M_{fz}(x)$ pour $0 \le x \le 3$ m.

**Raisonnement.** Démonstration directe : on réduit en $G$ les actions extérieures sur la partie II, par le transport des moments.

**Étape 1, la charge dans le repère du poteau.** Vers le bas, c'est $-\vec{x}$ ; le point $B$ d'application est à la hauteur 3 m et à 2 m du côté $-\vec{y}$ :

$$\vec{F} = -F\,\vec{x}$$

**Étape 2, les composantes.**

:::: calcul Torseur de cohésion du poteau par la droite
- [3] Par la droite, la résultante de cohésion est la seule force sur II :

  $$N = -F = -4\,905 \text{ N}$$

- [4] $\vec{F}$ n'a pas de composante selon $\vec{y}$ : $T_y = 0$, pour tout $x$.
- [3] Vecteur de $G$ (hauteur $x$) au point $B$ (hauteur 3 m, à 2 m côté $-\vec{y}$) :

  $$\vec{GB} = (3 - x)\,\vec{x} - L\,\vec{y}$$

- [4] Produit vectoriel, avec $\vec{x} \wedge \vec{x} = \vec{0}$ et $\vec{y} \wedge \vec{x} = -\vec{z}$ :

  $$\vec{GB} \wedge (-F\,\vec{x}) = -L\,F\,\vec{z}$$

- [4] Le terme en $(3 - x)$ a disparu : $x$ ne figure plus dans le résultat, le moment est constant.
- [3] Application numérique :

  $$M_{fz} = -2 \times 4\,905 = -9\,810 \text{ N·m}$$

- [1] Résultat, pour $0 \le x \le 3$ m :

  $$N(x) = -4\,905 \text{ N} \quad \text{et} \quad M_{fz}(x) = -9\,810 \text{ N·m}$$

::::

**Étape 3, vérifier par la gauche.** Le PFS sur toute la potence donne l'action du sol en $O$ : la force $+F\,\vec{x}$ et le moment $+L\,F\,\vec{z}$. Cette force passe par $O$ et $G$, donc son moment en $G$ est nul. On prend l'opposé : $N = -F$ et $M_{fz} = -L\,F$, comme par la droite.

**Conclusion.** En toute section du poteau, $N = -4\,905$ N (compression) et $|M_{fz}| = 9\,810$ N·m, constant sur les 3 m : flexion et compression, une sollicitation composée.

:::

```python run
F = 500 * 9.81
L = 2.0
for x in (0.0, 1.5, 3.0):
    # GB = (3 - x) x - L y ; F = -F x ; z-component of GB ^ F
    gb_x, gb_y = 3 - x, -L
    f_x, f_y = -F, 0.0
    m_z = gb_x * f_y - gb_y * f_x
    print(f"x = {x:.1f} m : N = {f_x:.0f} N, Ty = {f_y:.0f} N, Mfz = {m_z:.0f} N·m")
```

![Diagrammes exacts le long du poteau (hauteur x de 0 à 3 m) : N(x) = −4 905 N constant (compression) ; Mfz(x) = −9 810 N·m constant sur toute la hauteur](img/coh-ex3-diagrammes.svg)

**Sur le graphe.**

- **Diagramme vert.** $N = -4\,905$ N sur toute la hauteur : le poteau porte la charge en compression.
- **Diagramme orange.** $M_{fz} = -9\,810$ N·m, constant : le bras de levier de $F$ reste 2 m, quelle que soit la hauteur de la coupure.
- **Interprétation.** Chaque section du poteau est comprimée **et** fléchie : c'est une sollicitation composée.

**Décision : le poteau ne se dimensionne pas comme une simple colonne comprimée. Le moment de 9 810 N·m, présent à toutes les hauteurs, domine ; on le dimensionnera en flexion et compression combinées (fil 3), et l'encastrement au sol devra reprendre ce moment.**

# Ce qu'il faut retenir

- Le torseur de cohésion, ce sont les actions de II (droite) sur I (gauche), réduites en $G$ :
  - $\boldsymbol{\{\mathcal{T}_{\text{coh}}\}_G = \{\mathcal{T}_{\text{II} \to \text{I}}\}_G}$
- On le calcule d'un seul côté, celui qui a le moins d'actions :
  - $\boldsymbol{\{\mathcal{T}_{\text{coh}}\}_G = -\{\mathcal{T}_{\text{ext} \to \text{I}}\}_G}$
  - $\boldsymbol{\{\mathcal{T}_{\text{coh}}\}_G = \{\mathcal{T}_{\text{ext} \to \text{II}}\}_G}$
- Six composantes : $N$ allonge, $T_y$ et $T_z$ font glisser, $M_t$ tord, $M_{fy}$ et $M_{fz}$ fléchissent.
- Le signe de l'effort normal dit traction ou compression :
  - $\boldsymbol{N > 0 \text{ : traction}}$
  - $\boldsymbol{N < 0 \text{ : compression}}$
- Une seule sorte de composante : sollicitation simple ; plusieurs : sollicitation composée.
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
| Traiter une poutre avec une charge au milieu | un tronçon de chaque côté de la charge | Exercice 1 |
| Nommer la sollicitation | composantes non nulles, tableau des sollicitations simples | Exercice 2 |
| Trouver la section la plus sollicitée | diagrammes de $N$, $T_y$, $M_{fz}$ | Exemple travaillé, exercice 1 |
| Reconnaître une sollicitation composée | plusieurs sortes de composantes non nulles | Exercice 3 |

# Ressources et liens

- [YouTube — torseur de cohésion, cours de RDM](https://www.youtube.com/results?search_query=torseur+de+coh%C3%A9sion+RDM+cours)
- [YouTube — diagrammes effort tranchant et moment fléchissant](https://www.youtube.com/results?search_query=diagramme+effort+tranchant+moment+fl%C3%A9chissant)
- [YouTube — sollicitations simples en RDM](https://www.youtube.com/results?search_query=sollicitations+simples+RDM+traction+torsion+flexion)
- [Torseurs et statique (cours de maths du dépôt)](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
