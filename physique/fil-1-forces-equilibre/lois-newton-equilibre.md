---
titre: Lois de Newton et équilibre d'un solide
niveau: intermediaire
classe: Première
tags: [premiere, lois de Newton, équilibre, projection, actions réciproques, variation de vitesse]
ordre: 3
resume: Les lois de Newton relient les forces subies par un système à la variation de son vecteur vitesse. À l'équilibre, on projette chaque force sur deux axes et l'on obtient un système d'équations qui donne les forces inconnues : réaction, tension, effort d'une butée.
---

> **Fil rouge 1 (forces & équilibre)** · **Vient de** : [principe d'inertie et schéma des forces](principe-inertie-forces.md) (2nde) · outil maths : [produit scalaire et projection](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md), [trigonométrie](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) · **Sert à** : [frottement et adhérence](frottement-adherence.md) (Tle), [statique du solide](statique-solide-liaisons.md) (BUT), [mouvement uniformément accéléré et chute libre](../fil-2-mouvement/mrua-chute-libre.md) (même classe)

# Ce que la notion représente

## Trois lois pour relier les forces au mouvement

Dans ses *Principia* (1687), Isaac Newton fonde la mécanique sur trois lois. On les énonce pour un système modélisé par un point matériel, dans un référentiel galiléen ; le référentiel terrestre l'est avec une très bonne approximation pour les mouvements de l'atelier.

- **Première loi**, le principe d'inertie vu en Seconde : si les forces qui s'exercent sur le système se compensent, son vecteur vitesse reste constant.
- **Deuxième loi** : si les forces ne se compensent pas, leur somme provoque une **variation du vecteur vitesse** $\Delta\vec{v}$, de même direction et de même sens qu'elle. Pour une même somme des forces, cette variation est d'autant plus faible que la masse est grande : la masse mesure l'**inertie** du système.
- **Troisième loi**, ou **principe des actions réciproques** : lorsqu'un objet A exerce une force sur un objet B, B exerce simultanément sur A une force de même direction, de même valeur et de sens opposé.

L'équilibre est le cas particulier où le vecteur vitesse ne varie pas. C'est la situation la plus fréquente à l'atelier : une pièce bridée, une charge suspendue, une pièce retenue sur une pente.

::: facile
Newton a écrit 3 lois.
1re loi : forces compensées, la vitesse reste la même.
2e loi : forces non compensées, la vitesse change.
3e loi : A pousse B, alors B pousse A aussi.
L'**équilibre** : la vitesse reste la même.
:::

## Les actions réciproques : deux objets, deux forces

Quand une bride appuie sur une pièce avec 400 N, la pièce repousse la bride avec 400 N. Ces deux forces ne se compensent **pas**, car elles ne s'exercent pas sur le même système : l'une s'exerce sur la pièce, l'autre sur la bride. Lorsqu'on étudie la pièce, on ne garde que la première.

::: facile
Une bride appuie sur une pièce avec 400 N.
La pièce repousse la bride avec 400 N.
Ces 2 forces agissent sur 2 objets différents.
Elles se compensent donc mal : il faut les séparer.
:::

## Résoudre un équilibre : projeter sur deux axes

Dans le plan, une force a deux coordonnées. On choisit un repère orthonormé $(x, y)$ et l'on projette chaque force sur chacun des axes. La condition d'équilibre fournit alors **deux équations scalaires**, une par axe. Avec deux inconnues (une réaction et une tension, par exemple), on résout le système obtenu.

```mermaid
flowchart TB
    I["Définir<br/>le système"] --> B["Inventaire<br/>des forces"]
    B --> X["Choisir<br/>x et y"]
    X --> P["Projeter<br/>chaque force"]
    P --> E["Σ Fx = 0<br/>Σ Fy = 0"]
    E --> S["Résoudre<br/>le système"]
```

> **À retenir** : à l'équilibre, la somme des forces est nulle, donc nulle sur chaque axe. Deux axes donnent deux équations, de quoi déterminer deux forces inconnues.

::: facile
On choisit 2 axes perpendiculaires.
On regarde chaque force sur chaque axe.
Sur chaque axe, la somme vaut 0.
On obtient 2 équations.
On trouve les forces inconnues.
:::

# Les formules

## La deuxième loi de Newton

En classe de Première, on l'écrit sous une forme approchée, pour une durée $\Delta t$ courte :

$$\sum \vec{F} \approx m\,\frac{\Delta \vec{v}}{\Delta t}$$

$m$ est la masse en kg et $\Delta\vec{v}$ la variation du vecteur vitesse pendant $\Delta t$. Le quotient $\Delta v / \Delta t$, en m/s², indique de combien la vitesse change en une seconde ; c'est l'accélération moyenne, que la Terminale définira exactement comme une dérivée.

![1. Deuxième loi : la force qui reste, 500 N, donne au chariot de 200 kg une accélération de 2,5 m/s² dans le même sens. 2. Troisième loi en vue éclatée : la bride appuie sur la pièce avec 400 N, la pièce repousse la bride avec 400 N](img/nwt-lois.svg)

**Ce que cela représente.**

- **Données.** Dans le dessin 1, la seule force non compensée est la poussée de 500 N sur un chariot de 200 kg.
- **Méthode.** On divise la force par la masse : $500 / 200 = 2{,}5$.
- **Résultat.** $\Delta v / \Delta t = F / m = 2{,}5$ m/s² : la vitesse gagne 2,5 m/s chaque seconde.
- **Interprétation.** La flèche verte de la variation de vitesse a la même direction et le même sens que la flèche bleue de la force.

## L'équilibre projeté sur deux axes

À l'équilibre, le vecteur vitesse ne varie pas, donc $\sum \vec{F} = \vec{0}$, soit en projection :

$$\sum F_x = 0 \qquad \sum F_y = 0$$

Chaque force inclinée d'un angle $\theta$ par rapport à l'axe $x$ se projette ainsi :

$$F_x = F \cos \theta \qquad F_y = F \sin \theta$$

**Ce que cela représente.**

- **Données.** Une force et un axe, défini par son vecteur unitaire.
- **Méthode.** La projection sur un axe de vecteur unitaire $\vec{i}$ est un [produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md) : $F_x = \vec{F} \cdot \vec{i}$.
- **Résultat.** Sur un plan incliné, avec $x$ le long de la pente : $P_x = P \sin \alpha$ le long de la pente et $P_y = P \cos \alpha$ contre la pente.
- **Interprétation.** Avec ce choix d'axes, le poids est la seule force inclinée : le dessin de l'exemple travaillé le montre.

## Le principe des actions réciproques

$$\vec{F}_{A/B} = -\,\vec{F}_{B/A}$$

$\vec{F}_{A/B}$ se lit « force exercée par A sur B ». Le signe moins traduit des sens opposés ; les deux forces ont la même droite d'action.

**Ce que cela représente.**

- **Données.** Dans le dessin 2 de la figure des lois, une bride appuie sur une pièce.
- **Résultat.** $\vec{F}_{\text{bride/pièce}} = -\vec{F}_{\text{pièce/bride}}$ : la flèche violette agit sur la pièce, la rouge sur la bride.
- **Interprétation.** Ces deux forces s'exercent sur deux objets différents : elles ne figurent jamais sur le même schéma de forces.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\sum \vec{F}$ | somme vectorielle des forces reçues | bilan des forces sur une pièce bridée |
| $m$ | masse en kg | 200 kg pour le chariot |
| $\Delta\vec{v} / \Delta t$ | variation du vecteur vitesse par seconde, en m/s² | démarrage d'un chariot poussé par un vérin |
| $F_x$, $F_y$ | projections d'une force sur les axes | composantes d'une tension d'élingue |
| $\vec{F}_{A/B}$ | force exercée par A sur B | effort de la bride sur la pièce |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    I["Principe d'inertie<br/>(2nde)"] --> N["Lois de Newton,<br/>équilibre (1ère)"]
    M["Produit scalaire,<br/>trigonométrie (maths)"] --> N
    N --> F["Frottement,<br/>adhérence (Tle)"]
    N --> S["Statique<br/>du solide (BUT)"]
```

Ce cours est le **pivot du fil 1**. Le [principe d'inertie](principe-inertie-forces.md) donnait une règle qualitative ; ici, elle devient un système d'équations grâce à la projection sur deux axes, outil du [produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md). La deuxième loi ouvre aussi le fil 2 (mouvement) : c'est elle qui relie une force à une variation de vitesse.

En Terminale, le [frottement](frottement-adherence.md) devient une force limitée, ce qui ajoute une condition au système. Au BUT, la [statique du solide](statique-solide-liaisons.md) ajoute une troisième équation, celle des moments, pour traiter les pièces qui pourraient tourner.

# Exemple travaillé

**Une pièce de 50 kg repose sur un plan incliné de 20°, retenue par un vérin parallèle au plan.** On néglige les frottements. On cherche la force du vérin et la réaction du plan.

**Étape 1, définir le système et faire l'inventaire des forces.** Le système est la pièce, dans le référentiel terrestre. Trois forces : le poids $P$ (vertical), la réaction $R$ du plan (perpendiculaire au plan, puisqu'il n'y a pas de frottement) et la poussée $F$ du vérin (parallèle au plan, vers le haut de la pente).

**Étape 2, choisir les axes.** On prend $x$ le long du plan, vers le haut de la pente, et $y$ perpendiculaire au plan. Ainsi $R$ et $F$ sont chacune portée par un axe : seul le poids est incliné.

**Étape 3, projeter le poids.**

$$P = 50 \times 9{,}81 = 490{,}5 \text{ N}$$

$$P_x = -P \sin 20° = -490{,}5 \times 0{,}342 = -167{,}8 \text{ N}$$

$$P_y = -P \cos 20° = -490{,}5 \times 0{,}940 = -460{,}9 \text{ N}$$

Les signes moins indiquent que le poids tire vers le bas de la pente et contre le plan.

**Étape 4, écrire l'équilibre sur chaque axe.** Sur $x$ :

$$F - 167{,}8 = 0 \quad \Rightarrow \quad F = 167{,}8 \text{ N}$$

Sur $y$ :

$$R - 460{,}9 = 0 \quad \Rightarrow \quad R = 460{,}9 \text{ N}$$

![Plan incliné à 20°, échelle 1 cm pour 60 N : le poids P = 490,5 N et ses composantes Px = 167,8 N le long du plan et Py = 460,9 N perpendiculaire ; le vérin pousse avec F = 167,8 N, la réaction vaut R = 460,9 N](img/nwt-graphe-ex.svg)

**Sur le schéma.**

- **Pointillés violets.** Ce sont les composantes du poids.
- **Flèche bleue.** Le vérin a la même longueur que $P_x$ et le sens opposé.
- **Flèche orange.** La réaction a la même longueur que $P_y$ et le sens opposé : 460,9 N, moins que le poids.
- **Interprétation.** Sur une pente, le plan ne porte qu'une partie du poids ; le vérin retient le reste.

# Pièges classiques

> **Piège classique** : dire que deux actions réciproques « se compensent ». Elles s'exercent sur **deux objets différents** : la bride pousse la pièce, la pièce pousse la bride. Sur le schéma des forces de la pièce, seule la force reçue par la pièce apparaît.

> **Piège n°2** : inverser cosinus et sinus dans une projection. Vérifier avec un cas limite : si l'angle entre la force et l'axe vaut 0°, toute la force est sur l'axe et $\cos 0° = 1$. Sur un plan incliné, l'angle entre le poids et l'axe $y$ vaut l'angle de la pente : le poids donne $P\cos\alpha$ sur $y$ et $P\sin\alpha$ sur $x$.

> **Piège n°3** : confondre la somme des forces et la masse. On n'écrit jamais « somme des forces = masse » : les unités (N et kg) suffisent à voir l'erreur. Soit les forces se compensent ($\sum \vec{F} = \vec{0}$, vecteur vitesse constant), soit elles ne se compensent pas et $\sum \vec{F} \approx m\,\Delta\vec{v}/\Delta t$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Deux élingues inclinées

Une pièce de 12 kg est suspendue au crochet d'un pont roulant par deux élingues symétriques, qui font chacune un angle de 30° avec la verticale.

1. Écrire l'équilibre vertical et calculer la tension de chaque élingue.
2. Vérifier l'équilibre horizontal.
3. Comment évolue la tension si l'on écarte les élingues à 60° ?

**Solution**

1. Le poids vaut $P = 12 \times 9{,}81 = 117{,}72 \approx 117{,}7$ N. Chaque élingue a une composante verticale $T \cos 30°$, et il y a deux élingues :

   $$2\,T \cos 30° = P$$

   $$T = \frac{117{,}72}{2 \times 0{,}866} \approx 68{,}0 \text{ N}$$

2. Les composantes horizontales valent chacune $T \sin 30° = 68{,}0 \times 0{,}5 = 34{,}0$ N, une vers la gauche, l'autre vers la droite : elles se compensent ✓.

3. La formule générale est $T = \dfrac{P}{2 \cos \theta}$. À 60°, $\cos 60° = 0{,}5$ :

   $$T = \frac{117{,}72}{2 \times 0{,}5} = 117{,}7 \text{ N}$$

   Chaque élingue porte alors autant que la pièce entière. C'est pourquoi les règles de levage limitent l'angle entre les brins.

::: demonstration

**Données.** $m = 12$ kg ; $g = 9{,}81$ N/kg ; $\theta = 30°$, puis $60°$.

**Système.** La pièce, dans le référentiel terrestre, immobile. **Forces.** $\vec{P}$, $\vec{T_1}$, $\vec{T_2}$, avec $T_1 = T_2 = T$ par symétrie.

**Repère.** $x$ horizontal vers la droite, $y$ vertical vers le haut ; chaque élingue fait l'angle $\theta = 30°$ avec la verticale.

**Coordonnées.**

$$\vec{T_1} \begin{pmatrix} -T\sin\theta \\ T\cos\theta \end{pmatrix} \qquad \vec{T_2} \begin{pmatrix} T\sin\theta \\ T\cos\theta \end{pmatrix} \qquad \vec{P} \begin{pmatrix} 0 \\ -P \end{pmatrix}$$

**Équilibre sur $x$.** $-T\sin\theta + T\sin\theta = 0$ : vérifié pour toute valeur de $T$.

**Équilibre sur $y$.**

:::: calcul Tension d'une élingue
- [2] La somme des coordonnées sur $y$ est nulle :

  $$T\cos\theta + T\cos\theta - P = 0$$

- [4] Les deux termes en $T\cos\theta$ sont identiques : on les regroupe.
- [3] On obtient :

  $$2\,T\cos\theta - P = 0$$

- [4] On ajoute $P$ aux deux membres :

  $$2\,T\cos\theta = P$$

- [4] On divise les deux membres par $2\cos\theta$, non nul pour $\theta < 90°$.
- [1] La tension de chaque élingue vaut :

  $$T = \frac{P}{2\cos\theta}$$

::::

**Application numérique.**

$$T = \frac{12 \times 9{,}81}{2 \times \cos 30°} = \frac{117{,}72}{1{,}732} = 67{,}97 \text{ N} \approx 68{,}0 \text{ N}$$

Avec $\theta = 60°$, $\cos 60° = 0{,}5$ :

$$\theta = 60° \;:\; T = \frac{117{,}72}{2 \times 0{,}5} = 117{,}7 \text{ N}$$

**Conclusion.** $T \approx 68{,}0$ N à 30° et 117,7 N à 60° : plus les élingues s'écartent, plus chacune est tendue.

:::

```python run
from math import cos, radians
P = 12 * 9.81
for theta in (0, 30, 45, 60, 75):
    T = P / (2 * cos(radians(theta)))
    print(f"θ = {theta:2d}° : T = {T:6.1f} N")
```

![1. Pièce de 12 kg suspendue par deux élingues à 30° de la verticale : T = 68,0 N chacune, P = 117,7 N. 2. Courbe T = 58,9 / cos θ : 68,0 N à 30°, 83,2 N à 45°, 117,7 N à 60°](img/nwt-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe bleue.** Elle représente $T = 58{,}9 / \cos\theta$.
- **À 0°.** Les élingues sont verticales et chacune porte la moitié du poids, 58,9 N (pointillé).
- **Au-delà.** La tension monte lentement jusqu'à 30°, puis de plus en plus vite : 83,2 N à 45°, 117,7 N à 60°.
- **Interprétation.** Vers 90°, elle deviendrait infinie : deux élingues presque horizontales ne peuvent pas porter une charge.

## Exercice 2 — Un vérin qui lance un chariot

Un vérin pousse un chariot de 200 kg avec une force horizontale de 500 N. On néglige les frottements. Le chariot part de l'arrêt.

1. Calculer la variation de vitesse du chariot par seconde.
2. Quelle est sa vitesse au bout de 2 s ?
3. Quelle distance a-t-il parcourue pendant ces 2 s ?

**Solution**

1. La seule force horizontale est celle du vérin. D'après la deuxième loi, la vitesse varie chaque seconde de :

   $$\frac{\Delta v}{\Delta t} = \frac{F}{m} = \frac{500}{200} = 2{,}5 \text{ m/s}^2$$

2. La vitesse augmente de 2,5 m/s chaque seconde :

   $$v = a \times t = 2{,}5 \times 2 = 5 \text{ m/s}$$

3. La vitesse moyenne entre 0 et 5 m/s vaut 2,5 m/s, donc :

   $$d = 2{,}5 \times 2 = 5 \text{ m}$$

::: demonstration

**Données.** $m = 200$ kg ; $F = 500$ N ; départ arrêté ; durée $t = 2$ s.

**Système.** Le chariot, dans le référentiel terrestre. **Forces.** Poids et réaction du sol (verticales, elles se compensent), poussée $\vec{F}$ du vérin, horizontale.

**Deuxième loi, projetée sur l'horizontale.**

:::: calcul Accélération, vitesse et distance du chariot
- [2] La deuxième loi de Newton, projetée sur l'horizontale, s'écrit :

  $$F = m\,\frac{\Delta v}{\Delta t}$$

- [4] On divise les deux membres par la masse $m$, non nulle :

  $$\frac{\Delta v}{\Delta t} = \frac{F}{m}$$

- [2] Application numérique :

  $$\frac{\Delta v}{\Delta t} = \frac{500}{200} = 2{,}5 \text{ m/s}^2$$

- [3] Départ arrêté, la vitesse gagne 2,5 m/s par seconde : c'est une fonction linéaire du temps.
- [4] La vitesse vaut 0 à $t = 0$, puis augmente de $\dfrac{F}{m}$ chaque seconde :

  $$v(t) = \frac{F}{m} \, t \qquad v(2) = 2{,}5 \times 2 = 5 \text{ m/s}$$

- [3] La distance est l'aire du triangle sous la courbe $v(t)$, entre 0 et $t$.
- [4] L'aire d'un triangle vaut la moitié du produit de la base ($t$) par la hauteur ($v(t)$).
- [1] Après 2 s, la vitesse vaut 5 m/s et la distance parcourue vaut :

  $$d = \frac{1}{2} \, t \, v(t) = \frac{1}{2} \times 2 \times 5 = 5 \text{ m}$$

::::

**Conclusion.** Après 2 s, le chariot roule à 5 m/s et a parcouru 5 m.

:::

```python run
m, F = 200, 500
dv_dt = F / m
dt, t, v, d = 0.001, 0.0, 0.0, 0.0
while t < 2 - 1e-9:      # on avance par petits pas de 1 ms
    d += v * dt
    v += dv_dt * dt
    t += dt
print(f"Δv/Δt = {dv_dt} m/s² ; v(2 s) = {v:.2f} m/s ; d = {d:.2f} m")
```

![Vitesse v = 2,5 t du chariot : droite par l'origine, 5 m/s à t = 2 s ; l'aire du triangle sous la droite vaut 5 m](img/nwt-graphe-ex2.svg)

**Sur le graphe.**

- **Droite bleue.** Elle a pour équation $v = 2{,}5\,t$ : sa pente est la variation de vitesse par seconde.
- **Aire bleue.** C'est un triangle de base 2 s et de hauteur 5 m/s ; son aire vaut la moitié du produit, soit 5 m.
- **Interprétation.** Cette aire est la distance parcourue ; cette lecture sera généralisée par les [intégrales](../../mathematiques/fil-1-linearite/integrales.md) en Terminale.

## Exercice 3 — L'effort de coupe et la butée (exercice pivot : usinage)

Une pièce de 8 kg est fraisée sur la table d'une fraiseuse. Une bride l'appuie sur la table avec 400 N.

La fraise exerce sur la pièce un effort de coupe de 600 N horizontal (vers la droite) et de 200 N vertical (vers le bas). Une butée fixée à la table retient la pièce à droite. On néglige les frottements.

![Pièce de 8 kg bridée sur la table de la fraiseuse ; la bride appuie avec 400 N, la butée est à droite, la fraise avance de gauche à droite](img/nwt-montage.svg)

1. Faire la liste des forces qui s'exercent sur la pièce.
2. Écrire l'équilibre horizontal et calculer l'effort sur la butée.
3. Écrire l'équilibre vertical et calculer la réaction de la table.
4. Que deviendrait la pièce sans la butée ?

**Solution**

1. Six forces : le poids ($P = 8 \times 9{,}81 = 78{,}5$ N, vers le bas), la bride (400 N, vers le bas), l'effort de coupe (600 N vers la droite et 200 N vers le bas), l'action de la butée $B$ (horizontale, vers la gauche) et la réaction de la table $R$ (verticale, vers le haut).

2. Sur l'axe horizontal :

   $$B - 600 = 0 \quad \Rightarrow \quad B = 600 \text{ N}$$

   D'après le principe des actions réciproques, la pièce pousse la butée avec 600 N vers la droite : c'est l'effort que la butée et ses vis doivent supporter.

3. Sur l'axe vertical, la table porte tout ce qui appuie vers le bas :

   $$R = 78{,}5 + 400 + 200 = 678{,}5 \text{ N}$$

4. Sans butée, rien ne compenserait les 600 N horizontaux (les frottements étant négligés) : d'après la deuxième loi, la vitesse de la pièce augmenterait vers la droite.
   - En pratique, c'est le frottement sous la bride et sur la table qui la retiendrait, ou pas : le cours de [Terminale](frottement-adherence.md) permet de le chiffrer.
   - La règle de montage reste : **une butée en face de chaque direction d'effort de coupe**.

::: demonstration

**Données.** $m = 8$ kg ; $g = 9{,}81$ N/kg ; bride $S = 400$ N vers le bas ; coupe $F_x = 600$ N vers la droite et $F_y = 200$ N vers le bas.

**Système.** La pièce, dans le référentiel terrestre, immobile pendant la coupe (l'avance de la fraise est très lente devant les efforts mis en jeu).

**Inventaire.** $\vec{P}$, bride $\vec{S}$, coupe $(F_x \,;\, -F_y)$, butée $(-B \,;\, 0)$, table $(0 \,;\, R)$.

**Étape 1, équilibre sur $x$** (vers la droite) :

$$F_x - B = 0$$

On ajoute $B$ aux deux membres :

$$B = F_x = 600 \text{ N}$$

**Étape 2, équilibre sur $y$** (vers le haut) :

$$R - m \, g - S - F_y = 0$$

On ajoute $m \, g$, $S$ et $F_y$ aux deux membres :

$$R = m \, g + S + F_y$$

Application numérique :

$$R = 8 \times 9{,}81 + 400 + 200 = 678{,}48 \text{ N} \approx 678{,}5 \text{ N}$$

**Étape 3, actions réciproques.** $\vec{F}_{\text{pièce/butée}} = -\vec{F}_{\text{butée/pièce}}$.

**Conclusion.** La butée retient la pièce avec 600 N ; la pièce pousse la butée avec 600 N vers la droite ; la table porte 678,5 N.

:::

```python run
P = 8 * 9.81
forces = {               # (Fx, Fy) en N, x vers la droite, y vers le haut
    "poids": (0, -P),
    "bride": (0, -400),
    "coupe": (600, -200),
}
B = sum(f[0] for f in forces.values())     # la butée compense Σ Fx
R = -sum(f[1] for f in forces.values())    # la table compense Σ Fy
print(f"butée : B = {B:.1f} N vers la gauche ; table : R = {R:.1f} N vers le haut")
```

![La pièce isolée et ses six forces à l'échelle 1 cm pour 100 N : effort de coupe 600 N et 200 N, bride 400 N, poids 78,5 N, butée 600 N, réaction de la table 678,5 N](img/nwt-graphe-ex3.svg)

**Sur le schéma.**

- **Horizontale.** La flèche violette de l'effort de coupe et la flèche rouge de la butée ont la même longueur, 600 N.
- **Verticale.** La flèche verte de la table, 678,5 N, est aussi longue que les trois flèches vers le bas mises bout à bout : 400 + 200 + 78,5.
- **Interprétation.** Le poids est la plus petite des forces : ce sont les efforts de coupe et de bridage qui dimensionnent les appuis.

# Ce qu'il faut retenir

- Deuxième loi : la somme des forces provoque une variation du vecteur vitesse de même sens ; l'équilibre est le cas où le vecteur vitesse ne varie pas.
  - $\boldsymbol{\sum \vec{F} \approx m\,\dfrac{\Delta\vec{v}}{\Delta t}}$
- Principe des actions réciproques : les deux forces sont égales et opposées, mais s'exercent sur deux objets différents.
  - $\boldsymbol{\vec{F}_{A/B} = -\,\vec{F}_{B/A}}$
- Équilibre dans le plan : on projette chaque force sur deux axes et on écrit deux équations.
  - $\boldsymbol{\sum F_x = 0}$
  - $\boldsymbol{\sum F_y = 0}$
- Sur un plan incliné d'angle $\alpha$, le poids donne $P\sin\alpha$ le long de la pente et $P\cos\alpha$ contre la pente.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une variation de vitesse | $\Delta v / \Delta t = \sum F / m$ | Les formules |
| Résoudre un équilibre dans le plan | $\sum F_x = 0$, $\sum F_y = 0$ | Les formules |
| Étudier une pièce sur une pente | axes le long et perpendiculaire à la pente | Exemple travaillé |
| Calculer la tension de deux élingues | $T = P / (2\cos\theta)$ | Exercice 1 |
| Trouver une vitesse après une poussée | $v = a\,t$, distance = aire sous $v(t)$ | Exercice 2 |
| Dimensionner une butée | équilibre horizontal, puis actions réciproques | Exercice 3 |

# Ressources et liens

- [Vidéos : les trois lois de Newton (YouTube)](https://www.youtube.com/results?search_query=trois+lois+de+Newton+premi%C3%A8re+physique)
- [Vidéos : équilibre d'un solide, projection sur deux axes (YouTube)](https://www.youtube.com/results?search_query=%C3%A9quilibre+solide+projection+axes+plan+inclin%C3%A9)
- [Vidéos : principe des actions réciproques (YouTube)](https://www.youtube.com/results?search_query=principe+des+actions+r%C3%A9ciproques+troisi%C3%A8me+loi+de+Newton)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
