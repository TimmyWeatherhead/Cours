---
id: Timmy-PHY-FOR-FADH-001
titre: Frottement et adhérence : quand une pièce glisse-t-elle ?
niveau: intermediaire
classe: Terminale
tags: [terminale, frottement, adhérence, loi de Coulomb, cône de frottement, bridage]
ordre: 4
resume: La composante tangentielle de la réaction d'un contact s'adapte à l'équilibre, mais elle est bornée par f × N (modèle de Coulomb). Cette borne, avec l'angle de frottement tan φ = f, décide si une pièce posée, tirée ou bridée tient ou glisse.
---

> **Fil rouge 1 (forces & équilibre)** · **Vient de** : [lois de Newton et équilibre d'un solide](lois-newton-equilibre.md) (1ère) · outil maths : [trigonométrie](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) (tangente d'un angle), [fonctions de référence](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) · **Sert à** : [statique du solide](statique-solide-liaisons.md) (BUT : liaisons avec frottement, vérification d'un bridage), [plan incliné](../fil-2-mouvement/mouvement-parabolique-plan-incline.md) (même classe)

# Ce que la notion représente

## Les deux composantes de la réaction d'un support

<!-- zone-niveau reaction-deux-composantes : Seconde → Terminale -->
::: niveau Seconde
On modélise l'action d'un support (une table, le sol) sur un objet par une **force**, représentée par un **vecteur** : une direction, un sens et une norme. Pour une pièce posée sur une table horizontale, cette force est verticale, vers le haut, donc perpendiculaire à la surface de la table.

Ce dessin ne suffit plus quand la table est un peu penchée : la pièce reste pourtant immobile. D'après le principe d'inertie, les forces qui s'exercent sur elle se compensent. Or le poids est vertical, et une force perpendiculaire à la table penchée ne l'est pas : à elles deux, elles ne peuvent pas se compenser. Le support exerce donc aussi une action **parallèle** à la surface, qui retient la pièce le long de la pente.

On écrit alors la force du support $\vec{R}$ comme la somme de deux vecteurs, mis bout à bout :

- la **composante normale** $\vec{N}$, perpendiculaire à la surface (« normal » veut dire ici perpendiculaire), qui empêche la pièce de s'enfoncer dans la table ;
- la **composante tangentielle** $\vec{T}$, parallèle à la surface, qui s'oppose au glissement : c'est la **force de frottement**.

Le frottement n'est pas une notion du programme de physique-chimie de Seconde : le mot apparaît en Première, avec le travail d'une force de frottement.
:::

::: niveau Première
Jusqu'ici, la force exercée par un support était dessinée perpendiculaire à la surface de contact : c'est le modèle du **contact sans frottement**.

Ce modèle ne rend pas compte d'une observation banale : une pièce posée sur une table légèrement inclinée reste en place. Son vecteur vitesse ne varie pas (il reste nul), donc la somme des forces qui s'exercent sur elle est nulle. Or le poids, vertical, et une force perpendiculaire à la table inclinée ne peuvent pas avoir une somme nulle. Le support exerce donc aussi une action **parallèle** à la surface.

On décompose la réaction totale du support en somme de deux vecteurs, $\vec{R} = \vec{N} + \vec{T}$ :

- la **composante normale** $\vec{N}$, perpendiculaire à la surface de contact, qui empêche la pièce de s'enfoncer dans le support ;
- la **composante tangentielle** $\vec{T}$, contenue dans le plan de contact, qui s'oppose au glissement : c'est la **force de frottement**.

Ces deux vecteurs sont orthogonaux : leur produit scalaire est nul, $\vec{N} \cdot \vec{T} = 0$. Quand la pièce glisse, son déplacement $\overrightarrow{AB}$ est parallèle à la table, donc orthogonal à $\vec{N}$ : le travail $\vec{N} \cdot \overrightarrow{AB}$ est nul, alors que celui de $\vec{T}$, opposé au déplacement, est négatif : c'est l'exemple des frottements, force non conservative, vu en Première.
:::

::: niveau Terminale
Jusqu'à présent, on a modélisé la réaction d'un support par une force perpendiculaire à la surface de contact : c'était l'hypothèse d'un **contact sans frottement**.

Ce modèle est commode, mais il ne rend pas compte d'une observation banale : une pièce posée sur une table légèrement inclinée reste en place. Le support exerce donc aussi une action **parallèle** à la surface de contact.

On décompose ainsi la réaction totale $\vec{R}$ du support en deux composantes :

- la **composante normale** $\vec{N}$, perpendiculaire à la surface de contact, qui empêche la pièce de s'enfoncer dans le support ;
- la **composante tangentielle** $\vec{T}$, contenue dans le plan de contact, qui s'oppose au glissement : c'est la **force de frottement**.
:::

<!-- zone-niveau adherence-glissement : Seconde → Terminale -->
::: niveau Seconde
Deux cas sont à distinguer. Prenons une pièce de 20 kg posée sur une table horizontale et tirée horizontalement.

- Tant que la pièce ne glisse pas, on parle d'**adhérence**. Elle reste immobile : d'après le principe d'inertie, les forces qui s'exercent sur elle se compensent. Le frottement prend donc exactement la valeur qu'il faut : si l'on tire avec 40 N, le frottement vaut 40 N, dans le sens opposé à la traction.
- Le frottement ne peut pourtant pas grandir sans fin : il a une valeur limite, proportionnelle à la composante normale $N$, ici ≈ 58,9 N (la partie suivante dit comment la calculer). Si l'on tire plus fort, les forces ne se compensent plus : l'adhérence est rompue et la pièce **glisse**.
:::

::: niveau Première
Deux régimes sont à distinguer. Tant que la pièce ne glisse pas sur son support, on parle d'**adhérence** : la somme des forces est nulle, et $T$ prend exactement la valeur qu'impose cet équilibre ; c'est une inconnue du problème, comme $N$. Une pièce de 20 kg posée sur une table horizontale et tirée horizontalement avec 40 N subit ainsi un frottement $T = 40$ N.

Mais $T$ ne peut pas dépasser une valeur limite, proportionnelle à $N$ : ≈ 58,9 N pour cette pièce. Si l'on tire avec 60 N, le frottement reste à cette limite, 58,86 N : la somme des forces horizontales vaut $60 - 58{,}86 = 1{,}14$ N vers l'avant. Elle n'est plus nulle, le vecteur vitesse varie : l'adhérence est rompue et la pièce **glisse**.
:::

::: niveau Terminale
Deux régimes sont à distinguer. Tant que la pièce ne glisse pas sur son support, on parle d'**adhérence** : $T$ prend exactement la valeur qu'impose l'équilibre, comme une réaction inconnue. Mais $T$ ne peut pas dépasser une valeur limite, proportionnelle à $N$ ; si l'équilibre exige davantage, l'adhérence est rompue et la pièce **glisse**.
:::

::: facile
Une pièce reste en place sur une table un peu penchée.
La table la retient.
La force de la table a 2 parties.
La **composante normale** pousse la pièce hors de la table.
La **force de frottement** s'oppose au glissement.
Sans glissement, on parle d'**adhérence**.
:::

## Le modèle de Coulomb

<!-- zone-niveau valeur-limite-coulomb : Seconde → Terminale -->
::: niveau Seconde
Charles-Augustin de Coulomb a établi par l'expérience, à la fin du XVIIIe siècle, que cette valeur limite est **proportionnelle** à la composante normale $N$ : elle vaut $f \times N$. Le nombre $f$, appelé **coefficient de frottement**, est le coefficient de proportionnalité : il est sans unité et dépend des deux matériaux et de l'état des surfaces (sèches, huilées, rugueuses).

Exemple : la pièce de 20 kg posée sur la table horizontale a une composante normale égale à son poids, $N = 20 \times 9{,}81 = 196{,}2$ N. Avec $f = 0{,}3$, la valeur limite vaut $0{,}3 \times 196{,}2 = 58{,}86$ N, soit ≈ 58,9 N. Si une bride appuyait sur la pièce et doublait $N$, la valeur limite doublerait aussi.

Quelques ordres de grandeur : acier sur acier huilé, environ 0,1 ; acier sur acier sec, de 0,15 à 0,3 ; caoutchouc sur béton sec, environ 0,8.

Contrairement à l'intuition, cette valeur limite ne dépend presque pas de l'aire de contact : poser une pièce sur une grande face ou sur une petite face ne change pas la force qu'il faut pour la faire glisser.

Le coefficient de frottement et la relation $f \times N$ ne sont au programme de physique-chimie d'aucune classe de la voie générale ni de la série STI2D : on s'en sert ici comme d'une règle de proportionnalité. Ils sont étudiés en Terminale dans la spécialité sciences de l'ingénieur, puis après le bac, en statique du solide (BUT).
:::

::: niveau Première
Charles-Augustin de Coulomb a établi expérimentalement, à la fin du XVIIIe siècle, que cette valeur limite vaut $f \times N$ : elle est proportionnelle à la norme de la composante normale. Le nombre $f$ est le **coefficient de frottement** : il est sans unité et dépend des deux matériaux et de l'état des surfaces (sèches, huilées, rugueuses). Pour la pièce de 20 kg sur une table horizontale, $N = 20 \times 9{,}81 = 196{,}2$ N et, avec $f = 0{,}3$, la valeur limite vaut $0{,}3 \times 196{,}2 = 58{,}86$ N, soit ≈ 58,9 N.

Quelques ordres de grandeur : acier sur acier huilé, environ 0,1 ; acier sur acier sec, de 0,15 à 0,3 ; caoutchouc sur béton sec, environ 0,8.

Contrairement à l'intuition, cette valeur limite ne dépend pas, en première approximation, de l'aire de contact : poser une pièce sur une grande face ou sur une petite face ne change pas la force qu'il faut pour la faire glisser.

Pendant le glissement, le frottement garde la valeur $f \times N$ : c'est une force d'intensité constante, comme celle dont on calcule le travail en Première sur une trajectoire rectiligne. Le coefficient $f$ lui-même n'est au programme de physique-chimie ni de la voie générale ni de la série STI2D : il est étudié en Terminale dans la spécialité sciences de l'ingénieur, puis après le bac, en statique du solide (BUT).
:::

::: niveau Terminale
Charles-Augustin de Coulomb a établi expérimentalement, à la fin du XVIIIe siècle, que cette valeur limite vaut $f \times N$. Le nombre $f$ est le **coefficient de frottement** : il est sans unité et dépend des deux matériaux et de l'état des surfaces (sèches, huilées, rugueuses).

Quelques ordres de grandeur : acier sur acier huilé, environ 0,1 ; acier sur acier sec, de 0,15 à 0,3 ; caoutchouc sur béton sec, environ 0,8.

Contrairement à l'intuition, cette valeur limite ne dépend pas, en première approximation, de l'aire de contact : poser une pièce sur une grande face ou sur une petite face ne change pas la force qu'il faut pour la faire glisser.

Ce modèle figure au programme de la spécialité sciences de l'ingénieur de Terminale, parmi les connaissances, sous l'intitulé « Modèle de frottement – Loi de Coulomb ». Il n'est pas au programme de physique-chimie de Terminale, ni en voie générale, où le frottement entre solides n'apparaît pas, ni en STI2D, où la force de frottement entre solides est seulement supposée constante, sans coefficient.
:::

::: facile
Le frottement a une valeur maximale.
Cette valeur dépend du **coefficient de frottement** $f$.
Acier sur acier huilé : $f$ vaut environ 0,1.
Au-delà de cette valeur, la pièce glisse.
La taille de la surface de contact compte peu.
:::

## Le cône de frottement

<!-- zone-niveau cone-frottement : Seconde → Terminale -->
::: niveau Seconde
La force du support $\vec{R}$ est la somme de $\vec{N}$ et de $\vec{T}$ : mises bout à bout, les flèches de $\vec{N}$ et de $\vec{T}$ forment avec celle de $\vec{R}$ un **triangle rectangle**, l'angle droit étant entre $\vec{N}$ et $\vec{T}$. Plus $T$ est grand par rapport à $N$, plus $\vec{R}$ penche par rapport à la perpendiculaire au contact.

L'angle $\varphi$ entre $\vec{R}$ et la perpendiculaire se calcule avec la **tangente** dans ce triangle rectangle : côté opposé sur côté adjacent, $\tan \varphi = T / N$. Comme $T$ ne dépasse jamais $f \times N$, ce rapport ne dépasse jamais $f$. Pour $f = 0{,}3$, on a $\tan \varphi = 0{,}3$ à la limite, soit $\varphi \approx 16{,}7°$ (touche « tan⁻¹ » ou « arctan » de la calculatrice). Ce plus grand angle s'appelle l'**angle de frottement**.

$\vec{R}$ peut pencher dans toutes les directions autour de la perpendiculaire, d'au plus ≈ 16,7° : toutes ces directions remplissent un **cône** de révolution, dont le sommet est au point de contact et l'axe la perpendiculaire.
:::

::: niveau Première
La réaction totale est la somme vectorielle $\vec{R} = \vec{N} + \vec{T}$. Comme $\vec{N} \cdot \vec{T} = 0$, les vecteurs $\vec{N}$, $\vec{T}$ et $\vec{R}$ forment un triangle rectangle. Plus $T$ est grand par rapport à $N$, plus $\vec{R}$ s'incline par rapport à la perpendiculaire au contact.

Dans ce triangle rectangle, l'angle $\varphi$ entre $\vec{R}$ et $\vec{N}$ vérifie $\tan \varphi = T / N$ (côté opposé sur côté adjacent). Le plafond $T \leq fN$ revient donc à dire que $\vec{R}$ ne peut pas s'incliner au-delà de l'angle $\varphi$ tel que $\tan \varphi = f$ : c'est l'**angle de frottement**, $\varphi \approx 16{,}7°$ pour $f = 0{,}3$. Toutes les directions possibles de $\vec{R}$ forment un **cône** autour de la perpendiculaire.
:::

::: niveau Terminale
La réaction totale $\vec{R}$ du contact est la somme des vecteurs $\vec{N}$ et $\vec{T}$. Plus $T$ est grand par rapport à $N$, plus $R$ s'incline par rapport à la perpendiculaire au contact.

Le plafond $T \leq fN$ revient à dire que $R$ ne peut pas s'incliner au-delà d'un angle $\varphi$, l'**angle de frottement**. Toutes les directions possibles de $R$ forment un **cône** autour de la perpendiculaire.
:::

```mermaid
flowchart TB
    D["Force qui tend<br/>à faire glisser"] --> T["Frottement T<br/>s'adapte"]
    T --> Q{"T demandé<br/>≤ f × N ?"}
    Q -->|"oui"| A["Adhérence :<br/>la pièce tient"]
    Q -->|"non"| G["Glissement :<br/>T = f × N"]
```

> **À retenir** : la composante tangentielle de la réaction s'adapte à l'équilibre jusqu'à la valeur limite $f \times N$. La pièce adhère tant que l'équilibre exige moins que cette valeur, et glisse au-delà.

::: facile
La force du support peut pencher.
Elle penche au plus d'un certain angle.
Cet angle s'appelle l'**angle de frottement**.
Toutes les directions possibles forment un **cône**.
:::

# Les formules

## Les lois de Coulomb du frottement solide

$$T \leq f \times N$$

L'égalité $T = f \times N$ n'est vraie qu'**à la limite du glissement**, ou pendant le glissement.

**Ce que cela représente.**

- **Données.** Une pièce de 20 kg posée sur une table, tirée horizontalement par une force $F$, avec $f = 0{,}3$.
- **Méthode.** La réaction normale vaut $N = 20 \times 9{,}81 = 196{,}2$ N ; le plafond vaut $f N = 0{,}3 \times 196{,}2 = 58{,}86 \approx 58{,}9$ N.
- **Résultat.** Si $F \leq f \, N \approx 58{,}9$ N, $T = F$ (droite bleue) ; si $F > f \, N$, $T = f \, N \approx 58{,}9$ N (palier rouge).
- **Interprétation.** Sous ≈ 58,9 N, la pièce adhère ; au-delà, elle glisse.

![Frottement T en fonction de la force de traction F, pièce de 20 kg, f = 0,3 : T = F jusqu'à ≈ 58,9 N (adhérence), puis T reste à ≈ 58,9 N (glissement)](img/frt-coulomb.svg)

## L'angle de frottement

À la limite, $T = fN$ et la réaction totale fait avec la perpendiculaire au contact l'angle $\varphi$ tel que :

$$\tan \varphi = \frac{T}{N} = f$$

**Ce que cela représente.**

- **Données.** Le triangle rectangle formé par $N$, $T$ et $R$, et le coefficient de frottement $f$.
- **Méthode.** Côté opposé sur côté adjacent, comme en [trigonométrie](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) : $\tan \varphi = T / N$.
- **Résultat.** À la limite, ce rapport vaut $f$ : pour $f = 0{,}3$, $\varphi = \arctan 0{,}3 \approx 16{,}7°$.
- **Interprétation.** La réaction totale ne peut pas s'écarter de plus de ≈ 16,7° de la perpendiculaire au contact.

![Le cône de frottement de demi-angle φ autour de la perpendiculaire au contact : la réaction totale R = N + T reste dans le cône tant que la pièce adhère ; f = 0,3 donne φ ≈ 16,7°](img/frt-cone.svg)

## Le glissement sur un plan incliné

Une pièce posée sur un plan incliné d'angle $\alpha$, sans autre force que son poids et le contact, commence à glisser quand :

$$\alpha = \varphi \qquad \text{soit} \qquad f = \tan \alpha$$

En effet, le poids tire le long de la pente avec $P \sin\alpha$, et le frottement peut retenir au plus $f N = f P \cos\alpha$. La limite est atteinte quand $P \sin\alpha = f P \cos\alpha$, c'est-à-dire $\tan\alpha = f$.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $N$ | réaction normale, perpendiculaire au contact | appui de la table sous la pièce |
| $T$ | frottement, le long du contact | ce qui empêche la pièce de glisser |
| $f$ | coefficient de frottement, sans unité | 0,25 pour acier sur acier sec |
| $\varphi$ | angle de frottement, $\tan\varphi = f$ | pente maximale d'une glissière à l'arrêt |
| $R$ | réaction totale, $\vec{R} = \vec{N} + \vec{T}$ | effort complet transmis par la table |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    N["Lois de Newton,<br/>équilibre (1ère)"] --> F["Frottement,<br/>adhérence (Tle)"]
    T["Tangente d'un<br/>angle (maths)"] --> F
    F --> S["Statique<br/>du solide (BUT)"]
    F --> V["Vis, freins,<br/>embrayages (BUT)"]
```

En Première, la réaction d'un contact était inconnue mais sans limite. Ici, elle devient **réaliste** : sa composante tangentielle est bornée. On garde la méthode des [lois de Newton](lois-newton-equilibre.md) (isoler, projeter, résoudre) et on ajoute une vérification : le frottement demandé est-il sous le plafond ?

Au BUT, la [statique du solide](statique-solide-liaisons.md) réutilise cette loi pour vérifier un bridage, et les cours de mécanique s'en servent pour le rendement des vis, les freins et les embrayages, qui fonctionnent tous par frottement.

# Exemple travaillé

**On veut mesurer le coefficient de frottement entre une pièce et la table d'un montage.** On incline lentement la table et on note l'angle auquel la pièce commence à glisser : 17°.

**Étape 1, faire la liste des forces.** Le poids $P$ et la réaction de la table, décomposée en $N$ (perpendiculaire) et $T$ (le long de la pente, vers le haut).

**Étape 2, projeter sur des axes liés à la pente.** Le long de la pente : $T = P\sin\alpha$. Perpendiculairement : $N = P\cos\alpha$.

**Étape 3, écrire la limite du glissement.** À 17°, la pièce part : le frottement atteint sa valeur limite, $T = fN$.

$$P \sin 17° = f \, P \cos 17°$$

**Étape 4, en déduire $f$.** Le poids se simplifie :

$$f = \frac{\sin 17°}{\cos 17°} = \tan 17° \approx 0{,}31$$

L'angle de frottement vaut donc $\varphi = 17°$. La masse de la pièce n'intervient pas : une pièce deux fois plus lourde glisserait au même angle.

![Fraction du poids en fonction de l'angle α : sin α (ce qui entraîne) croise f cos α (ce qui retient) à α = 17°, d'où f = tan 17° ≈ 0,31](img/frt-graphe-ex.svg)

**Sur le graphe.**

- **Courbe violette.** $\sin\alpha$ est ce qui entraîne la pièce vers le bas, en fraction du poids.
- **Courbe verte.** $f\cos\alpha$ est ce que le frottement peut retenir au maximum, en fraction du poids.
- **Croisement.** Tant que la violette est sous la verte, la pièce tient ; les courbes se croisent à 17°, l'angle de glissement.
- **Interprétation.** Les deux grandeurs étant proportionnelles au poids, l'angle de glissement ne dépend pas de la masse.

# Pièges classiques

> **Piège classique** : écrire $T = fN$ dans tous les cas. Ce n'est vrai qu'à la limite du glissement. Une pièce posée sur une table horizontale, que personne ne pousse, subit un frottement **nul**, et non $fN$. Avant de glisser, $T$ prend la valeur que l'équilibre exige, et il faut vérifier qu'elle reste sous $fN$.

> **Piège n°2** : prendre $N$ égal au poids. C'est vrai seulement pour une pièce posée sur un plan horizontal sans autre force verticale. Une bride qui appuie augmente $N$ ; une sangle qui tire vers le haut le diminue ; une pente le réduit à $P\cos\alpha$.

> **Piège n°3** : croire qu'une plus grande surface de contact donne plus d'adhérence. Le coefficient $f$ dépend des matériaux et de l'état des surfaces, pas de l'aire. On augmente une surface d'appui pour moins marquer la pièce ou mieux répartir la pression, pas pour mieux la retenir.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Faire glisser une pièce sur la table

Une pièce de 20 kg repose sur une table horizontale. Le coefficient de frottement vaut $f = 0{,}3$.

1. Calculer la réaction normale de la table.
2. Quelle force horizontale minimale faut-il pour mettre la pièce en mouvement ?
3. Que vaut le frottement si l'on tire avec seulement 40 N ?

**Solution**

1. Rien d'autre que le poids n'agit verticalement :

   $$N = P = 20 \times 9{,}81 = 196{,}2 \text{ N}$$

2. La valeur limite du frottement vaut :

   $$T_{\max} = f \times N = 0{,}3 \times 196{,}2 = 58{,}86 \approx 58{,}9 \text{ N}$$

   Il faut dépasser **≈ 58,9 N** pour faire glisser la pièce.

3. Avec 40 N, on reste sous la valeur limite : la pièce ne bouge pas, et le frottement compense exactement la traction, $T = 40$ N, et non ≈ 58,9 N.

::: demonstration

**Données.** $m = 20$ kg ; $g = 9{,}81$ N/kg ; $f = 0{,}3$ ; traction $F = 40$ N.

**Raisonnement.** Démonstration directe : des données à la condition d'adhérence, par le principe d'inertie et le modèle de Coulomb.

**Système.** La pièce, dans le référentiel terrestre. **Forces.** Poids $\vec{P}$, traction $\vec{F}$ horizontale, réaction de la table $\vec{R} = \vec{N} + \vec{T}$.

**Équilibre vertical.**

$$N - P = 0$$

On ajoute $P$ aux deux membres, puis on remplace $P$ par $m \, g$ :

$$N = P = m \, g$$

Application numérique :

$$N = 20 \times 9{,}81 = 196{,}2 \text{ N}$$

**Condition d'adhérence (Coulomb).**

$$T \leq f\,N = 0{,}3 \times 196{,}2 = 58{,}86 \text{ N}$$

**Équilibre horizontal, tant que la pièce adhère.**

$$F - T = 0$$

On ajoute $T$ aux deux membres :

$$T = F$$

On reporte dans la condition d'adhérence $T \leq f \, N$ :

$$F \leq f \, N \quad \text{soit} \quad F \leq f \, m \, g$$

La pièce adhère si et seulement si $F \leq f \, m \, g = 58{,}86$ N.

**Conclusion.** $40 \leq 58{,}86$ : la pièce adhère, et le frottement vaut $T = F = 40$ N.

:::

```python run
MASS = 20  # kg
GRAVITY = 9.81  # N/kg
FRICTION_COEFFICIENT = 0.3
PULLING_FORCES = (40, 58, 60)  # N

normal_force = MASS * GRAVITY
max_friction = FRICTION_COEFFICIENT * normal_force
print(f"N = {normal_force:.1f} N ; T_max = {max_friction:.2f} N")
for pulling_force in PULLING_FORCES:
    if pulling_force <= max_friction:
        state = "adhère, T = F"
    else:
        state = "glisse, T = f N"
    print(f"F = {pulling_force} N : la pièce {state}")
```

![Pièce de 20 kg à la limite du glissement, échelle 1 cm pour 25 N : F ≈ 58,9 N, T ≈ 58,9 N, N = P = 196,2 N ; la réaction totale R est sur le bord du cône de ≈ 16,7°](img/frt-graphe-ex1.svg)

**Sur le schéma.**

- **Flèches bleue et rouge.** À la limite, la traction et le frottement ont la même longueur.
- **Flèche orange.** La réaction totale, somme de $N$ et de $T$, est couchée exactement sur le bord vert du cône de frottement.
- **Interprétation.** Un newton de plus et elle devrait sortir du cône, ce qui est impossible : la pièce glisse.

## Exercice 2 — Tirer une caisse avec une sangle inclinée

Un opérateur tire une caisse de 20 kg avec une sangle qui fait un angle $\theta$ au-dessus de l'horizontale ; $f = 0{,}3$.

1. Avec $\theta = 30°$ et une traction de 100 N, la caisse glisse-t-elle ?
2. Quelle traction minimale suffit à 30° ?
3. Pour quel angle la traction nécessaire est-elle la plus faible ?

**Solution**

1. La sangle tire vers le haut, ce qui **décharge** le sol :

   $$N = P - F \sin 30° = 196{,}2 - 100 \times 0{,}5 = 146{,}2 \text{ N}$$

   $$T_{\max} = 0{,}3 \times 146{,}2 = 43{,}86 \approx 43{,}9 \text{ N}$$

   La composante horizontale de la traction vaut $F\cos 30° \approx 100 \times 0{,}866 = 86{,}6$ N, bien plus que ≈ 43,9 N : la caisse **glisse**.

2. À la limite du glissement, la composante horizontale de la traction égale la valeur limite du frottement :

   $$F \cos 30° = 0{,}3 \, (196{,}2 - F \sin 30°)$$

   On regroupe les termes en $F$ :

   $$F \, (\cos 30° + 0{,}3 \sin 30°) = 0{,}3 \times 196{,}2$$

   $$F \approx \frac{58{,}86}{0{,}866 + 0{,}15} = \frac{58{,}86}{1{,}016} \approx 57{,}9 \text{ N}$$

   C'est un peu moins que les ≈ 58,9 N d'une traction horizontale.

3. La formule générale est $F = \dfrac{fP}{\cos\theta + f\sin\theta}$. Le dénominateur est le plus grand pour $\theta = \varphi$, l'angle de frottement : $\tan\varphi = 0{,}3$, soit $\varphi \approx 16{,}7°$. On obtient alors $F \approx 56{,}4$ N.

::: demonstration

**Données.** $P = 196{,}2$ N ; $f = 0{,}3$ ; $\theta = 30°$ ; traction disponible 100 N.

**Raisonnement.** Démonstration directe : principe d'inertie et modèle de Coulomb à la limite du glissement, puis étude du signe de la dérivée du dénominateur.

**Système.** La caisse. **Forces.** $\vec{P}$, $\vec{F}$ inclinée de $\theta$ au-dessus de l'horizontale, $\vec{N}$, $\vec{T}$.

**Équilibre vertical.**

$$N + F\sin\theta - P = 0$$

On retranche $F \sin \theta$ et on ajoute $P$ aux deux membres :

$$N = P - F\sin\theta$$

**Limite du glissement.** Équilibre horizontal avec $T = fN$ :

$$F\cos\theta = f\,(P - F\sin\theta)$$

On développe le membre de droite :

$$F\cos\theta = f\,P - f\,F\sin\theta$$

On ajoute $f \, F \sin \theta$ aux deux membres pour regrouper les termes en $F$ à gauche :

$$F\cos\theta + f\,F\sin\theta = f\,P$$

On factorise par $F$ :

$$F\,(\cos\theta + f\sin\theta) = f\,P$$

On divise les deux membres par $\cos\theta + f\sin\theta$, qui est strictement positif pour $0° \leq \theta < 90°$ :

$$F = \frac{f\,P}{\cos\theta + f\sin\theta}$$

**Application à 30°.**

$$F \approx \frac{0{,}3 \times 196{,}2}{0{,}866 + 0{,}3 \times 0{,}5} = \frac{58{,}86}{1{,}016} \approx 57{,}93 \text{ N}$$

**Angle optimal.** $F$ est minimale quand son dénominateur est maximal.

:::: calcul Angle qui rend la traction minimale
- [3] On étudie le dénominateur, fonction de l'angle :

  $$D(\theta) = \cos\theta + f\sin\theta$$

- [4] La dérivée de $\cos$ est $-\sin$, celle de $\sin$ est $\cos$, et $f$ est une constante.
- [2] La dérivée de $D$ est :

  $$D'(\theta) = -\sin\theta + f\cos\theta$$

- [3] On cherche où la dérivée s'annule :

  $$-\sin\theta + f\cos\theta = 0 \quad \text{soit} \quad \sin\theta = f\cos\theta$$

- [4] On divise les deux membres par $\cos\theta$, non nul entre 0° et 90°.
- [2] L'angle cherché est l'angle de frottement :

  $$\tan\theta = f \quad \text{soit} \quad \theta = \varphi = \arctan 0{,}3 \approx 16{,}7°$$

- [3] Comme $\cos\theta > 0$, on écrit $D'(\theta) = \cos\theta \, (f - \tan\theta)$ : $D'$ est positive avant $\varphi$ et négative après. Donc $D$ croît puis décroît : son maximum est atteint en $\varphi$.

- [4] On remplace $f$ par $\tan\varphi = \dfrac{\sin\varphi}{\cos\varphi}$, puis on met au même dénominateur :

  $$D(\varphi) = \cos\varphi + \frac{\sin\varphi}{\cos\varphi} \, \sin\varphi = \frac{\cos^2\varphi + \sin^2\varphi}{\cos\varphi} = \frac{1}{\cos\varphi}$$

- [4] Avec $\cos\varphi > 0$, la relation $1 + \tan^2\varphi = \dfrac{1}{\cos^2\varphi}$ donne $\dfrac{1}{\cos\varphi} = \sqrt{1 + \tan^2\varphi}$.
- [3] On remplace $\tan\varphi$ par $f$ :

  $$D(\varphi) = \sqrt{1 + f^2}$$

- [1] On reporte dans l'expression de $F$ :

  $$F_{\min} = \frac{f\,P}{\sqrt{1 + f^2}}$$

::::

Application numérique :

$$F_{\min} = \frac{0{,}3 \times 196{,}2}{\sqrt{1 + 0{,}3^2}} \approx \frac{58{,}86}{1{,}044} \approx 56{,}38 \text{ N}$$

**Conclusion.** ≈ 57,9 N à 30°, ≈ 56,4 N au mieux : à 30°, les 100 N font glisser la caisse. Or $F$ décroît jusqu'à $\varphi$ puis croît, et $F(60°) \approx 77{,}5$ N : les 100 N la font donc glisser pour tout angle de 0° à 60°. Près de 90°, ce n'est plus vrai : $F$ tend vers $P$.

:::

```python run
from math import atan, cos, degrees, radians, sin, sqrt

FRICTION_COEFFICIENT = 0.3
WEIGHT = 20 * 9.81  # N
STRAP_ANGLE = 30  # degrees
STRAP_FORCE = 100  # N


def sliding_force(angle_deg):
    """Pull F = f P / (cos θ + f sin θ) that starts the crate sliding."""
    angle = radians(angle_deg)
    denominator = cos(angle) + FRICTION_COEFFICIENT * sin(angle)
    return FRICTION_COEFFICIENT * WEIGHT / denominator


horizontal_case = sliding_force(0)
strap_case = sliding_force(STRAP_ANGLE)
print(f"θ = 0° : {horizontal_case:.2f} N ; "
      f"θ = {STRAP_ANGLE}° : {strap_case:.2f} N")

friction_angle = degrees(atan(FRICTION_COEFFICIENT))
best_case = sliding_force(friction_angle)
formula = FRICTION_COEFFICIENT * WEIGHT / sqrt(1 + FRICTION_COEFFICIENT ** 2)
print(f"minimum pour θ = {friction_angle:.1f}° : {best_case:.2f} N "
      f"(formule : {formula:.2f} N)")

strap_angle = radians(STRAP_ANGLE)
normal_force = WEIGHT - STRAP_FORCE * sin(strap_angle)
max_friction = FRICTION_COEFFICIENT * normal_force
horizontal_pull = STRAP_FORCE * cos(strap_angle)
print(f"sangle à {STRAP_FORCE} N : N = {normal_force:.1f} N, "
      f"f N = {max_friction:.1f} N, F cos θ = {horizontal_pull:.1f} N")
```

![Traction minimale F en fonction de l'angle θ de la sangle : ≈ 58,9 N à 0°, minimum ≈ 56,4 N à ≈ 16,7°, ≈ 57,9 N à 30° ; la sangle tire 100 N, au-dessus de la courbe : la caisse glisse](img/frt-graphe-ex2.svg)

**Sur le graphe.**

- **Courbe bleue.** C'est la traction qu'il faut pour faire glisser la caisse, selon l'angle de la sangle ; elle descend légèrement jusqu'à ≈ 16,7°, puis remonte.
- **Au-delà de ≈ 16,7°.** On tire surtout vers le haut et plus assez vers l'avant.
- **Droite orange.** Les 100 N sont au-dessus de la courbe sur tout le graphe : de 0° à 60°, la caisse glisse.
- **Interprétation.** Le gain du meilleur angle reste faible : ≈ 2,5 N sur ≈ 58,9 N.

## Exercice 3 — Un bridage tenu par la seule friction (exercice pivot : montage d'usinage)

Une pièce de 4 kg est serrée sur la table d'une fraiseuse par une bride qui appuie avec 500 N. Il n'y a **pas de butée** : seule la friction retient la pièce.

Le coefficient de frottement vaut 0,25 sous la bride et sur la table. Le bureau des méthodes exige une marge d'au moins 2 entre le frottement disponible et l'effort de coupe.

![Pièce de 4 kg serrée par une bride de 500 N sur la table, sans butée ; la fraise exerce un effort de coupe horizontal ; deux contacts frottants : bride sur pièce et pièce sur table](img/frt-montage.svg)

1. Calculer la réaction normale de la table, puis le frottement maximal sur la table.
2. Calculer le frottement maximal sous la bride.
3. L'effort de coupe horizontal vaut 120 N. Le bridage est-il accepté ?
4. Même question avec un effort de coupe de 200 N. Que faire ?

**Solution**

1. La table porte le poids et l'effort de la bride :

   $$N_{\text{table}} = 4 \times 9{,}81 + 500 = 39{,}24 + 500 = 539{,}24 \approx 539{,}2 \text{ N}$$

   $$T_{\text{table}} \approx 0{,}25 \times 539{,}2 = 134{,}8 \text{ N}$$

2. Sous la bride, la réaction normale vaut l'effort de serrage :

   $$T_{\text{bride}} = 0{,}25 \times 500 = 125 \text{ N}$$

   Les deux contacts retiennent la pièce ensemble :

   $$T_{\max} \approx 134{,}8 + 125 = 259{,}8 \text{ N}$$

3. La marge vaut :

   $$\frac{259{,}8}{120} \approx 2{,}2 \geq 2$$

   Le bridage est **accepté**.

4. Avec 200 N :

   $$\frac{259{,}8}{200} \approx 1{,}3 < 2$$

   Le bridage est **refusé**. Deux solutions : serrer plus fort (il faudrait $T_{\max} \geq 400$ N, donc un serrage d'au moins ≈ 780,4 N, ce que la pièce et la bride ne supportent pas toujours), ou mieux, **ajouter une butée** en face de l'effort de coupe : l'effort passe alors par un appui, pas par le frottement.

::: demonstration

**Données.** $m = 4$ kg ; $S = 500$ N ; $f = 0{,}25$ sous la bride et sur la table ; $F_c = 120$ N puis 200 N ; marge exigée $k = 2$.

**Raisonnement.** Démonstration directe : principe d'inertie, modèle de Coulomb sur chaque contact, puis comparaison avec la marge exigée.

**Système.** La pièce. **Forces verticales.** Poids $P = 39{,}24$ N, serrage $S = 500$ N, réaction normale de la table $N_{\text{t}}$. **Forces horizontales.** Effort de coupe $F_c$, frottements $T_{\text{t}}$ (table) et $T_{\text{b}}$ (bride).

**Équilibre vertical.**

$$N_{\text{t}} - P - S = 0$$

On ajoute $P$ et $S$ aux deux membres :

$$N_{\text{t}} = P + S$$

Application numérique :

$$N_{\text{t}} = 39{,}24 + 500 = 539{,}24 \text{ N}$$

**Valeurs limites (Coulomb).**

$$T_{\text{t}} \leq f\,N_{\text{t}} = 0{,}25 \times 539{,}24 = 134{,}81 \text{ N}$$

Sous la bride, la réaction normale est le serrage $S$ :

$$T_{\text{b}} \leq f\,S = 0{,}25 \times 500 = 125 \text{ N}$$

Le frottement disponible est la somme des deux :

$$T_{\max} = 134{,}81 + 125 = 259{,}81 \text{ N}$$

**Coefficient de sécurité.** C'est le rapport du frottement disponible à l'effort de coupe :

$$k = \frac{T_{\max}}{F_c}$$

Application numérique pour les deux efforts :

$$k_{120} = \frac{259{,}81}{120} \approx 2{,}17 \qquad k_{200} = \frac{259{,}81}{200} \approx 1{,}30$$

**Serrage nécessaire pour $k = 2$ sous 200 N.**

Le frottement disponible doit valoir au moins $k$ fois l'effort de coupe :

$$f \, (P + S) + f \, S \geq k \, F_c$$

On factorise le membre de gauche par $f$ :

$$f \, (P + S + S) \geq k \, F_c \quad \text{soit} \quad f \, (P + 2 \, S) \geq k \, F_c$$

On divise les deux membres par $f$, strictement positif, ce qui conserve le sens de l'inégalité :

$$P + 2 \, S \geq \frac{k \, F_c}{f}$$

On retranche $P$ aux deux membres :

$$2 \, S \geq \frac{k \, F_c}{f} - P$$

On divise les deux membres par 2 :

$$S \geq \frac{1}{2} \left( \frac{k \, F_c}{f} - P \right)$$

Application numérique :

$$S \geq \frac{1}{2} \left( \frac{2 \times 200}{0{,}25} - 39{,}24 \right) = 780{,}38 \approx 780{,}4 \text{ N}$$

**Conclusion.** La marge vaut ≈ 2,17 sous 120 N mais ≈ 1,30 sous 200 N ; il faudrait serrer à ≈ 780,4 N au moins.

:::

```python run
MASS = 4  # kg
GRAVITY = 9.81  # N/kg
FRICTION_COEFFICIENT = 0.25
CLAMPING_FORCE = 500  # N
REQUIRED_MARGIN = 2
CUTTING_FORCES = (120, 200)  # N

weight = MASS * GRAVITY
table_normal_force = weight + CLAMPING_FORCE
table_friction = FRICTION_COEFFICIENT * table_normal_force
clamp_friction = FRICTION_COEFFICIENT * CLAMPING_FORCE
max_friction = table_friction + clamp_friction
print(f"T_max = {max_friction:.1f} N")
for cutting_force in CUTTING_FORCES:
    margin = max_friction / cutting_force
    if margin >= REQUIRED_MARGIN:
        verdict = "acceptée"
    else:
        verdict = "refusée"
    print(f"coupe {cutting_force} N : marge {margin:.2f} -> {verdict}")

largest_cut = max(CUTTING_FORCES)
needed_normal_sum = REQUIRED_MARGIN * largest_cut / FRICTION_COEFFICIENT
needed_clamping = (needed_normal_sum - weight) / 2
print(f"serrage nécessaire pour une marge de {REQUIRED_MARGIN} "
      f"à {largest_cut} N : {needed_clamping:.1f} N")
```

![Frottement disponible ≈ 259,8 N (≈ 134,8 N sur la table et 125 N sous la bride) comparé aux efforts de coupe : 120 N, marge ≈ 2,2 acceptée ; 200 N, marge ≈ 1,3 refusée](img/frt-graphe-ex3.svg)

**Sur le graphe.**

- **Barre de gauche.** Elle empile les deux frottements disponibles : ≈ 134,8 N sur la table (vert) et 125 N sous la bride (orange).
- **Barre bleue.** L'effort de 120 N tient moins de la moitié de la hauteur : la marge est supérieure à 2.
- **Barre rouge.** L'effort de 200 N dépasse la moitié : la marge tombe à ≈ 1,3.
- **Interprétation.** Un frottement réel varie avec l'huile de coupe et les copeaux : on ne compte jamais sur lui seul pour un effort de coupe important.

# Ce qu'il faut retenir

- La composante tangentielle de la réaction s'adapte à l'équilibre jusqu'à une valeur limite proportionnelle à la composante normale.
  - $\boldsymbol{T \leq f \times N}$
- L'égalité n'est vraie qu'à la limite du glissement ou pendant le glissement.
- L'angle de frottement délimite le cône où reste la réaction totale.
  - $\boldsymbol{\tan \varphi = f}$
- Sur un plan incliné, la pièce glisse dès que la pente atteint l'angle de frottement.
  - $\boldsymbol{f = \tan \alpha_{\text{glissement}}}$
- $N$ n'est pas toujours le poids : bride, sangle et pente le modifient.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Savoir si une pièce glisse | comparer le frottement demandé à $fN$ | Les formules |
| Relier $f$ et un angle | $\tan\varphi = f$ | Les formules |
| Mesurer $f$ | incliner jusqu'au glissement : $f = \tan\alpha$ | Exemple travaillé |
| Trouver la force pour faire glisser | $F_{\min} = fN$ (traction horizontale) | Exercice 1 |
| Traiter une traction inclinée | $N = P - F\sin\theta$, puis $F\cos\theta = fN$ | Exercice 2 |
| Vérifier un bridage par friction | somme des $fN$ de chaque contact ≥ 2 × effort | Exercice 3 |

# Ressources et liens

- [Vidéos : frottement solide, loi de Coulomb (YouTube)](https://www.youtube.com/results?search_query=frottement+solide+loi+de+Coulomb+cours)
- [Vidéos : cône de frottement et angle de frottement (YouTube)](https://www.youtube.com/results?search_query=c%C3%B4ne+de+frottement+angle+de+frottement)
- [Vidéos : glissement sur un plan incliné avec frottement (YouTube)](https://www.youtube.com/results?search_query=plan+inclin%C3%A9+avec+frottement+coefficient)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
