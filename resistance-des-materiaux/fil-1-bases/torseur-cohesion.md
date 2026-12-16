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

## Exercice 1 — Le tirant et le buton d'un rayonnage

**Difficulté : 1/5**

**Énoncé.** Deux barres droites de 2 m contreventent un rayonnage. Chacune est articulée à ses deux bouts $A$ ($x = 0$) et $B$ ($x = 2$ m) et ne reçoit des actions qu'à ses bouts, le long de son axe.

Le **tirant** est tiré par $8\,000$ N à chaque bout ; le **buton** est poussé par $8\,000$ N à chaque bout. On coupe chaque barre en $G$, à $x = 0{,}8$ m.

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

```python run
END_FORCE = 8000  # N, along the bar axis
CUT = 0.8  # m from A


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


tie_from_right = END_FORCE  # force on part II, at B, towards +x
tie_from_left = -(-END_FORCE)  # opposite of the force on part I, at A
strut_from_right = -END_FORCE
print(f"Coupure à x = {fr(CUT, 1)} m")
print(f"tirant : N = {fr(tie_from_right)} N par la droite, {fr(tie_from_left)} N par la gauche")
print(f"buton : N = {fr(strut_from_right)} N")
```

![Exercice 1 : tirant de 2 m tiré par 8 000 N à chaque bout, N = 8 000 N (traction) ; buton de 2 m poussé par 8 000 N à chaque bout, N = −8 000 N (compression) ; coupure en G à x = 0,8 m](img/coh-tirant-buton.svg)

**Sur le schéma.**

- **Tirant, en haut.** Les flèches rouges s'écartent : la coupure en $G$ est tirée, $N = 8\,000$ N.
- **Buton, en bas.** Les flèches rouges se rapprochent : la coupure est poussée, $N = -8\,000$ N.
- **Interprétation.** Une barre articulée chargée à ses seuls bouts ne connaît que l'effort normal : son signe dit traction ou compression.

## Exercice 2 — Poutre sur deux appuis chargée au milieu

**Difficulté : 2/5**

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

## Exercice 3 — Reconnaître la sollicitation de trois pièces du palan

**Difficulté : 3/5**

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

## Exercice 4 — La poutre de plancher sous charge répartie

**Difficulté : 3/5**

**Énoncé.** Une poutre de plancher de mezzanine, de 4 m, repose sur une articulation en $A$ ($x = 0$) et un appui simple en $B$ ($x = 4$ m). Le plancher la charge uniformément : $q = 3$ kN/m vers le bas, sur toute la longueur.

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

**Raisonnement.** Démonstration directe : PFS sur toute la poutre, puis définition du torseur de cohésion par la gauche, la charge de la partie I étant remplacée par sa résultante.

**Étape 1, les réactions.** La résultante $q\,L = 12$ kN agit au milieu. Moments en $A$ : $4\,Y_B - 12 \times 2 = 0$, donc $Y_B = 6$ kN, puis $Y_A = 12 - 6 = 6$ kN.

**Étape 2, les actions sur I.** Coupée en $G$ d'abscisse $x$, la partie I porte $Y_A\,\vec{y}$ en $A$ et la charge de $[0\,;\,x]$, de résultante $q\,x$, appliquée en $x/2$.

:::: calcul Effort tranchant et moment fléchissant par la gauche
- [3] Résultante des actions sur I, puis opposé :

  $$T_y(x) = -(Y_A - q\,x) = q\,x - Y_A$$

- [4] Avec $q = 3$ kN/m et $Y_A = 6$ kN : $T_y(x) = 3\,x - 6$, en kN.
- [3] Moments en $G$ : $\vec{GA} = -x\,\vec{x}$ pour $Y_A$, et un bras de $x/2$ vers la gauche pour la résultante $q\,x$ :

  $$\vec{M}_{G,\,\text{ext} \to \text{I}} = \left(-Y_A\,x + q\,\frac{x^2}{2}\right)\vec{z}$$

- [4] On prend l'opposé, puis on remplace : $M_{fz}(x) = Y_A\,x - q\,x^2/2 = 6\,x - 1{,}5\,x^2$, en kN·m.
- [3] $T_y$ s'annule pour $3\,x - 6 = 0$, soit $x = 2$ m ; à cet endroit, la parabole $M_{fz}$ atteint son sommet.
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
- **Interprétation.** Le moment est maximal là où l'effort tranchant s'annule, en $x = 2$ m : c'est la section à dimensionner.

## Exercice 5 — La poutre en porte-à-faux d'un auvent : trois tronçons

**Difficulté : 4/5**

**Énoncé.** La poutre d'un auvent d'atelier mesure 4 m. Elle repose sur une articulation en $A$ ($x = 0$) et un appui simple en $B$ ($x = 3$ m) ; le dernier mètre, de $B$ à $C$ ($x = 4$ m), est en porte-à-faux. Elle porte $P = 6$ kN en $D$ ($x = 1{,}5$ m) et $F = 3$ kN au bout $C$, toutes deux vers le bas.

1. Calculer les réactions en $A$ et en $B$.
2. Écrire $T_y(x)$ et $M_{fz}(x)$ sur les trois tronçons, en choisissant chaque fois le côté le plus simple.
3. Où le moment fléchissant change-t-il de signe ? Où sa valeur absolue est-elle maximale ?

**Solution**

1. **Réactions.** Moments en $A$ : $3\,Y_B = 6 \times 1{,}5 + 3 \times 4 = 21$, donc $Y_B = 7$ kN ; puis $Y_A = 9 - 7 = 2$ kN.
2. **Tronçons.** Sur $[0\,;\,1{,}5[$, par la gauche : $T_y = -2$ kN, $M_{fz} = 2\,x$. Sur $]1{,}5\,;\,3[$, par la gauche : $T_y = 4$ kN, $M_{fz} = 9 - 4\,x$. Sur $]3\,;\,4]$, par la droite : $T_y = -3$ kN, $M_{fz} = -3\,(4 - x)$.
3. **Signe.** $M_{fz}$ s'annule en $x = 2{,}25$ m. Sa valeur absolue culmine à 3 kN·m, deux fois : $+3$ kN·m sous $P$, $-3$ kN·m sur l'appui $B$.

::: demonstration

**Données.** $A$ en $x = 0$, $D$ en 1,5 m, $B$ en 3 m, $C$ en 4 m ; $P = 6$ kN en $D$, $F = 3$ kN en $C$, vers le bas ; articulation en $A$, appui simple en $B$.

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

## Exercice 7 — Le bras incliné d'une potence pivotante (exercice pivot : projeter la charge, puis choisir le bras)

**Difficulté : 5/5**

**Énoncé.** Pour gagner de la hauteur sous crochet, on propose de remplacer la flèche horizontale d'une potence par un bras incliné. Le bras $AB$ mesure $L = 2{,}5$ m ; il est encastré dans le fût en $A$ et monte à $\theta = 30°$ au-dessus de l'horizontale. Le palan exerce en $B$ la charge $F = 4\,905$ N, verticale, vers le bas.

On néglige le poids du bras.

Le repère est lié au bras : $\vec{x}$ va de $A$ vers $B$, $\vec{y}$ lui est perpendiculaire, vers le haut, et $\vec{z}$ pointe vers vous.

![Exercice 7 : bras AB de 2,5 m encastré en A, incliné de 30° ; charge verticale F = 4 905 N en B ; repère du bras x le long de AB, y perpendiculaire ; portée horizontale 2,165 m ; composantes −2 452,5 N selon x et ≈ −4 247,9 N selon y](img/coh-bras-incline.svg)

**Rappel.** [Trigonométrie dans le triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) : dans un triangle rectangle d'angle $\theta$, le côté adjacent vaut hypoténuse × $\cos\theta$ et le côté opposé hypoténuse × $\sin\theta$.

**Rappel.** [Torseurs et statique](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) : le moment d'une force en un autre point se transporte par $\vec{M}_G = \vec{M}_B + \vec{GB} \wedge \vec{R}$.

1. Écrire $\vec{F}$ dans le repère $(\vec{x}, \vec{y})$ du bras.
2. Calculer par la droite le torseur de cohésion en $G$, d'abscisse $x$ le long du bras.
3. Donner ses valeurs à l'encastrement et nommer la sollicitation.
4. Comparer avec une flèche horizontale de même portée, puis décider.

**Solution**

1. **Projection.** La verticale vers le haut s'écrit $\sin 30°\,\vec{x} + \cos 30°\,\vec{y}$. Donc $\vec{F} = -2\,452{,}5\,\vec{x} - 4\,247{,}9\,\vec{y}$, en N.
2. **Torseur.** La partie II ne porte que $\vec{F}$ : $N = -2\,452{,}5$ N, $T_y \approx -4\,247{,}9$ N et $M_{fz}(x) = -4\,247{,}9\,(2{,}5 - x)$ N·m.
3. **Encastrement.** En $x = 0$ : $M_{fz} \approx -10\,619{,}6$ N·m. Le bras est comprimé et fléchi : sollicitation **composée**.
4. **Comparaison.** Une flèche horizontale de même portée, $2{,}5 \cos 30° \approx 2{,}165$ m, donne $N = 0$, $T_y = -4\,905$ N et le même moment, $-10\,619{,}6$ N·m.

**Décision : incliner le bras ne soulage pas l'encastrement ; le moment y reste ≈ 10 619,6 N·m, comme pour une flèche horizontale de même portée, et le bras subit en plus une compression de 2 452,5 N. On ne retient le bras incliné que si la hauteur sous crochet l'exige, et on le dimensionne en flexion et compression combinées.**

::: demonstration

**Données.** $L = 2{,}5$ m ; $\theta = 30°$ ; $F = 4\,905$ N verticale, vers le bas, en $B$ ; encastrement en $A$ ; repère $(\vec{x}, \vec{y}, \vec{z})$ lié au bras.

**On cherche.** Les composantes de $\vec{F}$ dans ce repère, le torseur de cohésion en $G$, sa valeur en $A$, et la comparaison avec un bras horizontal.

**Raisonnement.** Démonstration directe : on projette la charge sur les axes du bras par la trigonométrie, puis on réduit en $G$ l'action sur la partie II par le transport des moments.

**Étape 1, projeter la charge.** Le vecteur unitaire vertical vers le haut fait l'angle $\theta$ avec $\vec{y}$ ; ses projections sont $\sin\theta$ sur $\vec{x}$ et $\cos\theta$ sur $\vec{y}$ :

$$\vec{F} = -F\sin\theta\,\vec{x} - F\cos\theta\,\vec{y}$$

:::: calcul Composantes de la charge dans le repère du bras
- [3] Valeurs exactes de l'angle de 30° :

  $$\sin 30° = \frac{1}{2} \qquad \cos 30° = \frac{\sqrt{3}}{2}$$

- [4] Selon $\vec{x}$ : $-4\,905 \times 0{,}5 = -2\,452{,}5$ N.
- [4] Selon $\vec{y}$ : $-4\,905 \times 0{,}8660 \approx -4\,247{,}9$ N.
- [1] Résultat :

  $$\vec{F} \approx -2\,452{,}5\,\vec{x} - 4\,247{,}9\,\vec{y} \quad \text{(N)}$$

::::

**Étape 2, réduire en G.** Par la droite, le torseur de cohésion est égal à l'action sur II. Sa résultante donne $N$ et $T_y$ ; son moment se transporte de $B$, où il est nul, en $G$.

:::: calcul Torseur de cohésion du bras par la droite
- [3] Résultante : $N = -F\sin\theta$ et

  $$T_y = -F\cos\theta$$

- [3] Transport du moment, avec $\vec{GB} = (L - x)\,\vec{x}$ :

  $$\vec{M}_G = (L - x)\,\vec{x} \wedge (-F\sin\theta\,\vec{x} - F\cos\theta\,\vec{y})$$

- [4] Comme $\vec{x} \wedge \vec{x} = \vec{0}$ et $\vec{x} \wedge \vec{y} = \vec{z}$, seul le terme en $\vec{y}$ reste : $M_{fz}(x) = -F\cos\theta\,(L - x)$.
- [4] En $A$, $x = 0$ : $-4\,247{,}9 \times 2{,}5 \approx -10\,619{,}6$ N·m.
- [1] Résultat, à l'encastrement :

  $$N = -2\,452{,}5 \text{ N} \quad T_y \approx -4\,247{,}9 \text{ N} \quad M_{fz} \approx -10\,619{,}6 \text{ N·m}$$

::::

**Étape 3, comparer.** $F\cos\theta \times L = F \times L\cos\theta$ : le moment à l'encastrement est la charge fois la **portée horizontale**, $L\cos\theta \approx 2{,}165$ m. Une flèche horizontale de 2,165 m donne donc le même moment, sans effort normal.

**Conclusion.** Le bras incliné est comprimé ($N = -2\,452{,}5$ N) et fléchi ($|M_{fz}| \approx 10\,619{,}6$ N·m en $A$) : sollicitation composée. À portée égale, le moment d'encastrement ne change pas.

:::

```python run
from math import cos, radians, sin

LOAD = 4905  # N, vertical, downwards
ARM_LENGTH = 2.5  # m
ANGLE = radians(30)  # above the horizontal


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


normal_force = -LOAD * sin(ANGLE)
shear_force = -LOAD * cos(ANGLE)
root_moment = shear_force * ARM_LENGTH
reach = ARM_LENGTH * cos(ANGLE)
horizontal_root_moment = -LOAD * reach
print(f"bras incliné : N = {fr(normal_force)} N, Ty = {fr(shear_force)} N")
print(f"Mfz à l'encastrement = {fr(root_moment)} N·m")
print(f"portée horizontale = {fr(reach, 3)} m")
print(f"flèche horizontale : N = 0, Ty = {fr(-LOAD)} N, Mfz = {fr(horizontal_root_moment)} N·m")
```

![Exercice 7 : diagrammes exacts le long du bras incliné (x de 0 à 2,5 m) : N = −2 452,5 N constant ; Ty ≈ −4 247,9 N constant ; Mfz(x) = −4 247,9 (2,5 − x), de ≈ −10 619,6 N·m à l'encastrement à 0 en B](img/coh-bras-diagrammes.svg)

**Sur le graphe.**

- **Droite verte.** $N = -2\,452{,}5$ N tout le long : le bras est comprimé d'un bout à l'autre.
- **Droite bleue.** $T_y \approx -4\,247{,}9$ N, constant : il manque au bras incliné la part de $F$ passée dans $N$.
- **Droite orange.** $M_{fz}$ monte de $-10\,619{,}6$ N·m en $A$ à 0 en $B$, comme pour la flèche horizontale de même portée.
- **Interprétation.** L'encastrement $A$ reste la section la plus sollicitée ; l'inclinaison ajoute une compression sans réduire le moment.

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
| Lire le signe de l'effort normal | $N > 0$ traction, $N < 0$ compression | Exercice 1 |
| Traiter une poutre avec une charge au milieu | un tronçon de chaque côté de la charge | Exercice 2 |
| Nommer la sollicitation | composantes non nulles, tableau des sollicitations simples | Exercice 3 |
| Traiter une charge répartie | résultante $q\,x$ en $x/2$ ; $M_{fz}$ parabolique, maximal où $T_y = 0$ | Exercice 4 |
| Découper en tronçons avec porte-à-faux | un tronçon par intervalle, côté le plus simple | Exercice 5 |
| Trouver la section la plus sollicitée | diagrammes de $N$, $T_y$, $M_{fz}$ | Exemple travaillé, exercice 2 |
| Reconnaître une sollicitation composée | plusieurs sortes de composantes non nulles | Exercice 6 |
| Traiter une poutre inclinée | projeter les charges sur $\vec{x}$ et $\vec{y}$ de la poutre | Exercice 7 |

# Ressources et liens

- [YouTube — torseur de cohésion, cours de RDM](https://www.youtube.com/results?search_query=torseur+de+coh%C3%A9sion+RDM+cours)
- [YouTube — diagrammes effort tranchant et moment fléchissant](https://www.youtube.com/results?search_query=diagramme+effort+tranchant+moment+fl%C3%A9chissant)
- [YouTube — sollicitations simples en RDM](https://www.youtube.com/results?search_query=sollicitations+simples+RDM+traction+torsion+flexion)
- [Torseurs et statique (cours de maths du dépôt)](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
