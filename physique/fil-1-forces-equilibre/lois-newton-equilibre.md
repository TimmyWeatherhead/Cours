---
id: Timmy-PHY-FOR-LNEW-001
titre: Lois de Newton et équilibre d'un solide
niveau: intermediaire
classe: Première
tags: [premiere, lois de Newton, équilibre, projection, actions réciproques, variation de vitesse]
ordre: 3
resume: Les lois de Newton relient les forces subies par un système à la variation de son vecteur vitesse. À l'équilibre, on projette chaque force sur deux axes et l'on obtient un système d'équations qui donne les forces inconnues : réaction, tension, effort d'une butée.
---

> **Fil rouge 1 (forces & équilibre)** · **Vient de** : [principe d'inertie et schéma des forces](principe-inertie-forces.md) (2nde) · outil maths : [produit scalaire et projection](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md), [trigonométrie](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) · **Sert à** : [frottement et adhérence](frottement-adherence.md) (Tle), [statique du solide](statique-solide-liaisons.md) (BUT), [mouvement uniformément accéléré et chute libre](../fil-2-mouvement/mrua-chute-libre.md) (même classe)

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · « Mouvement et interactions », partie « Mouvement d'un système » : lien entre la variation du vecteur vitesse et la somme des forces, rôle de la masse

# Ce que la notion représente

## Trois lois pour relier les forces au mouvement

<!-- zone-niveau trois-lois : 3ème → Première -->
::: niveau 3ème
Dans un livre de 1687, les *Principia*, Isaac Newton explique le mouvement des objets avec trois lois. Ces lois ne sont pas au programme de 3e, qui modélise seulement les interactions par des forces : elles sont étudiées au lycée. On étudie un objet, que l'on appelle le **système**, et on décrit son mouvement par rapport au sol de l'atelier. Chaque action d'un autre objet sur le système est modélisée par une **force** : une flèche qui a un point d'application, une direction, un sens et une valeur en newtons (N).

- **Première loi** : si les forces qui s'exercent sur le système se compensent, sa vitesse garde la même valeur, la même direction et le même sens. En particulier, un objet immobile reste immobile. En Seconde, cette loi s'appellera le **principe d'inertie**.
- **Deuxième loi** : si les forces ne se compensent pas, la vitesse change : le mouvement est accéléré, ralenti ou change de direction. Exemple du cours : un vérin pousse un chariot de 200 kg avec 500 N et rien ne compense cette poussée ; le chariot gagne $500 / 200 = 2{,}5$ m/s chaque seconde. Avec un chariot plus lourd, la même poussée le ferait accélérer moins vite. Ce calcul n'est pas au programme de 3e : il sera vu en Première.
- **Troisième loi** : quand un objet A agit sur un objet B, B agit aussi sur A, en même temps. Les deux forces ont la même direction, la même valeur et des sens opposés. Au collège, on parle d'**interaction** entre A et B ; en Seconde, on l'appellera le **principe des actions réciproques**.
:::

::: niveau Seconde
Dans ses *Principia* (1687), Isaac Newton fonde la mécanique sur trois lois. On les énonce pour un système modélisé par un **point matériel**, dans le référentiel terrestre, qui convient très bien pour les mouvements de l'atelier.

- **Première loi**, le **principe d'inertie** : si les forces qui s'exercent sur le système se compensent, son vecteur vitesse $\vec{v}$ reste constant (même valeur, même direction, même sens). Par contraposée, si le vecteur vitesse change entre deux instants voisins, les forces ne se compensent pas : leur somme n'est pas nulle.
- **Deuxième loi** : si les forces ne se compensent pas, le vecteur vitesse varie, dans la direction et le sens de la somme des forces. Exemple du cours : un vérin pousse un chariot de 200 kg avec 500 N, seule force non compensée ; la vitesse du chariot augmente dans le sens de la poussée. Le calcul de cette variation, $500 / 200 = 2{,}5$ m/s chaque seconde, et le rôle de la masse sont étudiés en Première.
- **Troisième loi**, ou **principe des actions réciproques** : lorsqu'un objet A exerce une force sur un objet B, B exerce en même temps sur A une force de même direction, de même valeur et de sens opposé.
:::

::: niveau Première
Dans ses *Principia* (1687), Isaac Newton fonde la mécanique sur trois lois. On les énonce pour un système modélisé par un point matériel, dans le référentiel terrestre, qui convient très bien pour les mouvements de l'atelier. La Terminale précisera que ces lois valent dans un référentiel dit galiléen.

- **Première loi**, le principe d'inertie vu en Seconde : si les forces qui s'exercent sur le système se compensent, son vecteur vitesse reste constant.
- **Deuxième loi** : si les forces ne se compensent pas, leur somme provoque une **variation du vecteur vitesse** $\Delta\vec{v}$, de même direction et de même sens qu'elle. Pour une même somme des forces, cette variation est d'autant plus faible que la masse est grande : la masse mesure l'**inertie** du système.
- **Troisième loi**, ou **principe des actions réciproques** : lorsqu'un objet A exerce une force sur un objet B, B exerce simultanément sur A une force de même direction, de même valeur et de sens opposé.
:::

<!-- zone-niveau equilibre-atelier : 3ème → Première -->
::: niveau 3ème
Un objet est **en équilibre** quand sa vitesse ne change pas ; à l'atelier, il est le plus souvent immobile. Les forces qui s'exercent sur lui se compensent. Cette notion d'équilibre n'est pas formalisée au programme de 3e : elle le sera en Seconde. Quand il n'y a que deux forces, elles ont la même direction, la même valeur et des sens opposés : une charge de 50 kg suspendue à un crochet reçoit son poids, $P = m \times g = 50 \times 9{,}81 = 490{,}5$ N vers le bas, et la force du crochet, 490,5 N vers le haut. C'est la situation la plus fréquente à l'atelier : une pièce bridée, une charge suspendue, une pièce retenue sur une pente.
:::

::: niveau Seconde
L'équilibre est le cas où le vecteur vitesse du système ne varie pas ; à l'atelier, le système est le plus souvent immobile dans le référentiel terrestre. D'après le principe d'inertie, les forces qui s'exercent sur lui se compensent : leur somme est le vecteur nul. En Seconde, on représente ces forces dans des cas simples de **statique** : une charge de 50 kg suspendue reçoit son poids $\vec{P}$, de valeur $P = m\,g = 50 \times 9{,}81 = 490{,}5$ N vers le bas, et la force du crochet, de même valeur vers le haut. C'est la situation la plus fréquente à l'atelier : une pièce bridée, une charge suspendue, une pièce retenue sur une pente.
:::

::: niveau Première
L'équilibre est le cas particulier où le vecteur vitesse ne varie pas. C'est la situation la plus fréquente à l'atelier : une pièce bridée, une charge suspendue, une pièce retenue sur une pente.
:::

::: facile
Newton a écrit 3 lois.
1re loi : forces compensées, la vitesse reste la même.
2e loi : forces non compensées, la vitesse change.
3e loi : A pousse B, alors B pousse A aussi.
L'**équilibre** : la vitesse reste la même.
:::

## Les actions réciproques : deux objets, deux forces

<!-- zone-niveau actions-reciproques : 3ème → Première -->
::: niveau 3ème
La bride et la pièce sont en **interaction** : elles se touchent et chacune agit sur l'autre. Quand la bride appuie sur la pièce avec 400 N vers le bas, la pièce repousse la bride avec 400 N vers le haut. On dessine donc deux flèches de même valeur, de même direction et de sens opposés, mais pas sur le même objet : l'une part de la pièce, l'autre de la bride. Ces deux forces ne se compensent **pas**, car pour se compenser, deux forces doivent s'exercer sur le même objet. Quand on étudie la pièce, on ne garde que la force de la bride sur la pièce. En Seconde, cette règle s'appellera le **principe des actions réciproques**.
:::

::: niveau Seconde
D'après le **principe des actions réciproques**, quand une bride exerce sur une pièce une force $\vec{F}_{\text{bride/pièce}}$ de 400 N vers le bas, la pièce exerce sur la bride une force $\vec{F}_{\text{pièce/bride}}$ de 400 N vers le haut. Ces deux vecteurs sont opposés, mais ils ne se compensent **pas**, car ils ne s'exercent pas sur le même système : l'un s'exerce sur la pièce, l'autre sur la bride. Lorsqu'on étudie la pièce, on ne garde que la première.
:::

::: niveau Première
Quand une bride appuie sur une pièce avec 400 N, la pièce repousse la bride avec 400 N. Ces deux forces ne se compensent **pas**, car elles ne s'exercent pas sur le même système : l'une s'exerce sur la pièce, l'autre sur la bride. Lorsqu'on étudie la pièce, on ne garde que la première.
:::

::: facile
Une bride appuie sur une pièce avec 400 N.
La pièce repousse la bride avec 400 N.
Ces 2 forces agissent sur 2 objets différents.
Elles ne se compensent donc pas : on les sépare.
:::

## Résoudre un équilibre : projeter sur deux axes

<!-- zone-niveau projection-deux-axes : 3ème → Première -->
::: niveau 3ème
Quand une force est penchée, on la remplace par deux forces plus simples : une le long d'une direction choisie, une perpendiculaire. Prenons la pièce de l'exemple travaillé : 50 kg, donc un poids de $50 \times 9{,}81 = 490{,}5$ N, posée sur une pente de 20°. On trace un triangle rectangle dont la flèche du poids est l'hypoténuse et dont un côté est parallèle à la pente ; l'angle entre le poids et la perpendiculaire à la pente vaut lui aussi 20°. Avec le sinus et le cosinus du triangle rectangle :

- la partie du poids le long de la pente vaut $490{,}5 \times \sin 20° \approx 167{,}8$ N ;
- la partie du poids contre la pente vaut $490{,}5 \times \cos 20° \approx 460{,}9$ N.

L'objet reste immobile si, dans chacune des deux directions, ce qui pousse dans un sens compense ce qui pousse dans l'autre : le vérin doit retenir environ 167,8 N le long de la pente, et le plan doit porter environ 460,9 N. Écrire ces deux bilans sous la forme de deux équations, une par direction, s'appelle la **projection sur deux axes** : cette méthode sera vue en Première.
:::

::: niveau Seconde
Dans un repère orthonormé $(x, y)$, une force est un vecteur qui a deux **coordonnées** $(F_x \,; F_y)$. Pour une force inclinée, on les calcule avec le cosinus et le sinus du triangle rectangle formé par la flèche et les deux axes. Exemple : sur une pente de 20°, l'angle entre le poids et l'axe $y$ perpendiculaire à la pente vaut aussi 20° ; avec $x$ le long de la pente vers le haut et $y$ perpendiculaire au plan, vers l'extérieur, le poids de 490,5 N a pour coordonnées $P_x = -490{,}5 \times \sin 20° \approx -167{,}8$ N et $P_y = -490{,}5 \times \cos 20° \approx -460{,}9$ N. Les signes moins indiquent que le poids tire vers le bas de la pente et contre le plan.

À l'équilibre, la somme des vecteurs forces est le vecteur nul : la somme des abscisses est nulle, la somme des ordonnées aussi. On obtient **deux équations**, une par axe, qui donnent deux forces inconnues (ici la poussée du vérin, environ 167,8 N, et la force du plan, environ 460,9 N). Ce calcul va plus loin que le programme de physique-chimie de Seconde, qui s'en tient à des cas simples de statique ; il utilise les coordonnées et la trigonométrie du programme de mathématiques de Seconde. En Première, on appellera cette opération une **projection** et on la reliera au produit scalaire.
:::

::: niveau Première
Dans le plan, une force a deux coordonnées. On choisit un repère orthonormé $(x, y)$ et l'on projette chaque force sur chacun des axes. La condition d'équilibre fournit alors **deux équations scalaires**, une par axe. Avec deux inconnues (une réaction et une tension, par exemple), on résout le système obtenu.
:::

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
- **Méthode.** On divise la force par la masse : $\dfrac{\Delta v}{\Delta t} = \dfrac{F}{m} = \dfrac{500}{200}$.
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
- **Résultat.** Sur un plan incliné d'angle $\alpha$, avec $x$ le long de la pente : $|P_x| = P \sin \alpha$ le long de la pente et $|P_y| = P \cos \alpha$ contre la pente ; les signes dépendent du sens des axes (tous deux négatifs dans l'exemple travaillé).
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

$$P_x = -P \sin 20° \approx -490{,}5 \times 0{,}342 \approx -167{,}8 \text{ N}$$

$$P_y = -P \cos 20° \approx -490{,}5 \times 0{,}9397 \approx -460{,}9 \text{ N}$$

Les signes moins indiquent que le poids tire vers le bas de la pente et contre le plan.

**Étape 4, écrire l'équilibre sur chaque axe.** Sur $x$ :

$$F + P_x = 0 \quad \Rightarrow \quad F = -P_x \approx 167{,}8 \text{ N}$$

Sur $y$ :

$$R + P_y = 0 \quad \Rightarrow \quad R = -P_y \approx 460{,}9 \text{ N}$$

![Plan incliné à 20°, échelle 1 cm pour 60 N : le poids P = 490,5 N et ses composantes Px ≈ 167,8 N le long du plan et Py ≈ 460,9 N perpendiculaire ; le vérin pousse avec F ≈ 167,8 N, la réaction vaut R ≈ 460,9 N](img/nwt-graphe-ex.svg)

**Sur le schéma.**

- **Pointillés violets.** Ce sont les composantes du poids.
- **Flèche bleue.** Le vérin a la même longueur que $P_x$ et le sens opposé.
- **Flèche orange.** La réaction a la même longueur que $P_y$ et le sens opposé : $R \approx 460{,}9$ N, moins que le poids.
- **Interprétation.** Sur une pente, le plan ne porte qu'une partie du poids ; le vérin retient le reste.

# Pièges classiques

> **Piège classique** : dire que deux actions réciproques « se compensent ». Elles s'exercent sur **deux objets différents** : la bride pousse la pièce, la pièce pousse la bride. Sur le schéma des forces de la pièce, seule la force reçue par la pièce apparaît.

> **Piège n°2** : inverser cosinus et sinus dans une projection. Vérifier avec un cas limite : si l'angle entre la force et l'axe vaut 0°, toute la force est sur l'axe et $\cos 0° = 1$. Sur un plan incliné, l'angle entre le poids et l'axe $y$ vaut l'angle de la pente : le poids donne $P\cos\alpha$ sur $y$ et $P\sin\alpha$ sur $x$.

> **Piège n°3** : confondre la somme des forces et la masse. On n'écrit jamais « somme des forces = masse » : les unités (N et kg) suffisent à voir l'erreur. Soit les forces se compensent ($\sum \vec{F} = \vec{0}$, vecteur vitesse constant), soit elles ne se compensent pas et $\sum \vec{F} \approx m\,\Delta\vec{v}/\Delta t$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Une caisse posée sur l'établi

**Difficulté : 1/5**

**Énoncé.** Une caisse de 40 kg est posée sur un établi, immobile. On prend $g = 9{,}81$ N/kg.

1. Calculer le poids de la caisse.
2. Quelle force l'établi exerce-t-il sur la caisse ? Justifier avec la première loi.
3. Quelle force la caisse exerce-t-elle sur l'établi ? Justifier avec la troisième loi.

**Solution**

1. **Poids.** $P = 40 \times 9{,}81 = 392{,}4$ N, vertical, vers le bas.
2. **Établi sur caisse.** La caisse est immobile : d'après la première loi, les forces qu'elle reçoit se compensent. L'établi la pousse donc avec $R = 392{,}4$ N vers le haut.
3. **Caisse sur établi.** D'après le principe des actions réciproques, la caisse appuie sur l'établi avec 392,4 N vers le bas. Cette force s'exerce sur l'établi : elle ne compense pas $\vec{R}$, qui s'exerce sur la caisse.

::: demonstration

**Données.** $m = 40$ kg ; $g = 9{,}81$ N/kg ; caisse immobile.

**On cherche.** $P$, la force de l'établi sur la caisse et la force de la caisse sur l'établi.

**Raisonnement.** Démonstration directe : première loi pour la caisse, puis troisième loi pour le couple caisse et établi.

**Étape 1, le poids.**

$$P = m\,g = 40 \times 9{,}81 = 392{,}4 \text{ N}$$

**Étape 2, la première loi.** La caisse reçoit deux forces verticales et reste immobile, donc $\vec{R} + \vec{P} = \vec{0}$, soit $R = P = 392{,}4$ N vers le haut.

**Étape 3, la troisième loi.** On applique la relation des actions réciproques :

$$\vec{F}_{\text{caisse/établi}} = -\,\vec{F}_{\text{établi/caisse}}$$

Sa valeur est 392,4 N, vers le bas.

**Conclusion.** L'établi pousse la caisse avec 392,4 N vers le haut ; la caisse appuie sur l'établi avec 392,4 N vers le bas.

:::

```python run
MASS_KG = 40
GRAVITY = 9.81           # N/kg


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


weight = MASS_KG * GRAVITY
print(f"poids P = {fr(weight)} N vers le bas")
print(f"établi sur caisse : {fr(weight)} N vers le haut")
print(f"caisse sur établi : {fr(weight)} N vers le bas")
```

![Exercice 1 : vue éclatée d'une caisse de 40 kg posée sur un établi ; sur la caisse, le poids P = 392,4 N vers le bas et la réaction R = 392,4 N vers le haut se compensent ; sur l'établi, la caisse appuie avec 392,4 N vers le bas](img/nwt-caisse.svg)

**Sur le schéma.**

- **À gauche, la caisse isolée.** Le poids violet et la réaction verte ont la même longueur : ils se compensent.
- **À droite, l'établi isolé.** La flèche rouge est la force de la caisse sur l'établi.
- **Interprétation.** La flèche verte et la flèche rouge sont réciproques : elles sont dessinées sur deux objets différents, jamais sur le même schéma.

## Exercice 2 — Deux élingues inclinées

**Difficulté : 2/5**

Une pièce de 12 kg est suspendue au crochet d'un pont roulant par deux élingues symétriques, qui font chacune un angle de 30° avec la verticale.

1. Écrire l'équilibre vertical et calculer la tension de chaque élingue.
2. Vérifier l'équilibre horizontal.
3. Comment évolue la tension si l'on écarte les élingues à 60° ?

**Solution**

1. Le poids vaut $P = 12 \times 9{,}81 = 117{,}72 \approx 117{,}7$ N. Chaque élingue a une composante verticale $T \cos 30°$, et il y a deux élingues :

   $$2\,T \cos 30° = P$$

   $$T = \frac{P}{2 \cos 30°} \approx \frac{117{,}72}{2 \times 0{,}866} \approx 68{,}0 \text{ N}$$

2. Les composantes horizontales valent chacune $T \sin 30° \approx 68{,}0 \times 0{,}5 = 34{,}0$ N, une vers la gauche, l'autre vers la droite : elles se compensent ✓.

3. La formule générale est $T = \dfrac{P}{2 \cos \theta}$. À 60°, $\cos 60° = 0{,}5$ :

   $$T = \frac{117{,}72}{2 \times 0{,}5} = 117{,}72 \approx 117{,}7 \text{ N}$$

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

$$T = \frac{12 \times 9{,}81}{2 \times \cos 30°} \approx \frac{117{,}72}{1{,}732} \approx 67{,}97 \text{ N} \approx 68{,}0 \text{ N}$$

Avec $\theta = 60°$, $\cos 60° = 0{,}5$ :

$$\theta = 60° \;:\; T = \frac{117{,}72}{2 \times 0{,}5} = 117{,}72 \approx 117{,}7 \text{ N}$$

**Conclusion.** $T \approx 68{,}0$ N à 30° et $T \approx 117{,}7$ N à 60° : plus les élingues s'écartent, plus chacune est tendue.

:::

```python run
from math import cos, radians

MASS = 12                        # m, in kg
GRAVITY = 9.81                   # g, in N/kg
SLING_ANGLES = (0, 30, 45, 60, 75)   # θ from the vertical, in degrees

weight = MASS * GRAVITY          # P = m g
for angle in SLING_ANGLES:
    tension = weight / (2 * cos(radians(angle)))   # T = P / (2 cos θ)
    print(f"θ = {angle:2d}° : T = {tension:6.1f} N")
```

![1. Pièce de 12 kg suspendue par deux élingues à 30° de la verticale : T ≈ 68,0 N chacune, P ≈ 117,7 N. 2. Courbe T ≈ 58,9 / cos θ : ≈ 68,0 N à 30°, ≈ 83,2 N à 45°, ≈ 117,7 N à 60°](img/nwt-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe bleue.** Elle représente $T = 58{,}86 / \cos\theta \approx 58{,}9 / \cos\theta$.
- **À 0°.** Les élingues sont verticales et chacune porte la moitié du poids, $P/2 = 58{,}86 \approx 58{,}9$ N (pointillé).
- **Au-delà.** La tension monte lentement jusqu'à 30°, puis de plus en plus vite : $T \approx 83{,}2$ N à 45°, $T \approx 117{,}7$ N à 60°.
- **Interprétation.** Vers 90°, elle deviendrait infinie : deux élingues presque horizontales ne peuvent pas porter une charge.

## Exercice 3 — Un vérin qui lance un chariot

**Difficulté : 3/5**

Un vérin pousse un chariot de 200 kg avec une force horizontale de 500 N. On néglige les frottements. Le chariot part de l'arrêt.

1. Calculer la variation de vitesse du chariot par seconde.
2. Quelle est sa vitesse au bout de 2 s ?
3. Quelle distance a-t-il parcourue pendant ces 2 s ?

**Solution**

1. La seule force horizontale est celle du vérin. D'après la deuxième loi, la vitesse varie chaque seconde de :

   $$\frac{\Delta v}{\Delta t} = \frac{F}{m} = \frac{500}{200} = 2{,}5 \text{ m/s}^2$$

2. Le chariot part de l'arrêt : entre $t = 0$ et $t = 2$ s, la variation de vitesse est $\Delta v = v - 0 = v$ pendant $\Delta t = 2$ s. La vitesse augmente de 2,5 m/s chaque seconde :

   $$v = \frac{\Delta v}{\Delta t} \times \Delta t = 2{,}5 \times 2 = 5 \text{ m/s}$$

3. La vitesse augmente régulièrement de 0 à 5 m/s ; sa valeur moyenne est la moyenne des deux extrêmes :

   $$v_{\text{moy}} = \frac{0 + 5}{2} = 2{,}5 \text{ m/s}$$

   La distance parcourue vaut donc :

   $$d = v_{\text{moy}} \times \Delta t = 2{,}5 \times 2 = 5 \text{ m}$$

::: demonstration

**Données.** $m = 200$ kg ; $F = 500$ N ; départ arrêté ; durée $t = 2$ s.

**Système.** Le chariot, dans le référentiel terrestre. **Forces.** Poids et réaction du sol (verticales, elles se compensent), poussée $\vec{F}$ du vérin, horizontale.

**Deuxième loi, projetée sur l'horizontale.**

:::: calcul Accélération, vitesse et distance du chariot
- [2] La deuxième loi de Newton, projetée sur l'horizontale, s'écrit (la force est constante, donc la vitesse varie de la même quantité chaque seconde et la relation approchée est ici exacte) :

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
MASS = 200      # m, in kg
THRUST = 500    # F, in N
DURATION = 2    # t, in s

velocity_rate = THRUST / MASS                # Δv/Δt = F / m
final_velocity = velocity_rate * DURATION    # v(t) = (F / m) t
distance = DURATION * final_velocity / 2     # d = t v(t) / 2, triangle area
print(f"Δv/Δt = {velocity_rate:.1f} m/s²")
print(f"v(2 s) = {final_velocity:.1f} m/s ; d = {distance:.1f} m")
```

![Vitesse v = 2,5 t du chariot : droite par l'origine, 5 m/s à t = 2 s ; l'aire du triangle sous la droite vaut 5 m](img/nwt-graphe-ex2.svg)

**Sur le graphe.**

- **Droite bleue.** Elle a pour équation $v = 2{,}5\,t$ : sa pente est la variation de vitesse par seconde.
- **Aire bleue.** C'est un triangle de base 2 s et de hauteur 5 m/s ; son aire vaut la moitié du produit, soit 5 m.
- **Interprétation.** Cette aire est la distance parcourue ; cette lecture sera généralisée par les [intégrales](../../mathematiques/fil-1-linearite/integrales.md) en Terminale.

## Exercice 4 — Freiner un chariot

**Difficulté : 3/5**

**Énoncé.** Un chariot de 250 kg roule en ligne droite à 2 m/s sur un sol horizontal. L'opérateur actionne le frein, qui exerce une force constante de 125 N, opposée au mouvement. Le poids et la réaction du sol se compensent ; on néglige les autres frottements.

1. Calculer la variation de vitesse du chariot par seconde.
2. Au bout de combien de temps le chariot s'arrête-t-il ?
3. Quelle distance parcourt-il pendant le freinage ?

**Solution**

1. **Deuxième loi.** La seule force horizontale est le freinage, de sens opposé à la vitesse : $\Delta v / \Delta t = -125 / 250 = -0{,}5$ m/s². La vitesse perd 0,5 m/s chaque seconde.
2. **Durée.** Il faut perdre 2 m/s : $\Delta t = 2 / 0{,}5 = 4$ s.
3. **Distance.** La vitesse diminue régulièrement de 2 à 0 m/s ; sa moyenne vaut 1 m/s, d'où $d = 1 \times 4 = 4$ m.

::: demonstration

**Données.** $m = 250$ kg ; $v_0 = 2$ m/s ; force de freinage $F = 125$ N, opposée au mouvement.

**On cherche.** $\Delta v / \Delta t$, la durée du freinage et la distance d'arrêt.

**Raisonnement.** Démonstration directe : la deuxième loi, projetée sur l'axe du mouvement, donne la variation de vitesse ; la vitesse est alors une fonction affine du temps.

**Étape 1, la deuxième loi.** On oriente l'axe dans le sens du mouvement ; la force de freinage vaut $-F$ sur cet axe :

$$\frac{\Delta v}{\Delta t} = \frac{-F}{m} = \frac{-125}{250} = -0{,}5 \text{ m/s}^2$$

**Étape 2, la durée.** La vitesse vaut $v(t) = 2 - 0{,}5\,t$. Elle s'annule quand $0{,}5\,t = 2$ :

$$t = \frac{2}{0{,}5} = 4 \text{ s}$$

**Étape 3, la distance.** C'est l'aire du triangle sous la droite $v(t)$, de base 4 s et de hauteur 2 m/s :

$$d = \frac{1}{2} \times 4 \times 2 = 4 \text{ m}$$

**Conclusion.** Le chariot perd 0,5 m/s par seconde, s'arrête en 4 s et parcourt 4 m.

:::

```python run
MASS_KG = 250
START_SPEED = 2          # m/s
BRAKE_FORCE_N = 125


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


rate = -BRAKE_FORCE_N / MASS_KG
stop_time = START_SPEED / -rate
distance = START_SPEED * stop_time / 2
print(f"Δv/Δt = {fr(rate)} m/s²")
print(f"arrêt au bout de {fr(stop_time)} s")
print(f"distance d'arrêt : {fr(distance)} m")
```

![Exercice 4 : vitesse du chariot pendant le freinage, v = 2 − 0,5 t ; droite qui descend de 2 m/s à t = 0 jusqu'à 0 à t = 4 s ; l'aire du triangle sous la droite vaut 4 m](img/nwt-freinage.svg)

**Sur le graphe.**

- **Droite bleue.** Elle a pour équation $v = 2 - 0{,}5\,t$ : sa pente négative est la variation de vitesse par seconde.
- **Point rouge.** Le chariot s'arrête à $t = 4$ s.
- **Aire bleue.** Le triangle de base 4 s et de hauteur 2 m/s a une aire de 4 m, la distance d'arrêt.
- **Interprétation.** Avec deux fois plus de masse, la pente serait deux fois plus faible et la distance d'arrêt doublerait.

## Exercice 5 — Une charge tenue par un câble et une barre

**Difficulté : 4/5**

**Énoncé.** Une charge de 80 kg est suspendue au bout d'une barre horizontale fixée au mur. Un câble relie ce bout de barre au mur, plus haut, et fait un angle de 35° avec l'horizontale. On étudie le point d'attache, en équilibre sous trois forces : la charge (son poids), la tension $T$ du câble, dirigée vers le mur et vers le haut, et la poussée $N$ de la barre, horizontale, qui écarte le point du mur. Le câble supporte au plus 1 500 N.

1. Écrire l'équilibre sur l'axe vertical et calculer $T$.
2. Écrire l'équilibre sur l'axe horizontal et calculer $N$.
3. Pour gagner de la hauteur, on voudrait fixer le câble plus bas, à 25° de l'horizontale. Est-ce possible ? Quel angle minimal faut-il garder ?

**Solution**

1. **Vertical.** $P = 80 \times 9{,}81 = 784{,}8$ N. Seule la tension a une composante verticale vers le haut : $T \sin 35° = P$, d'où $T \approx 1\,368{,}3$ N.
2. **Horizontal.** La poussée de la barre compense la composante horizontale de la tension : $N = T \cos 35° \approx 1\,120{,}8$ N.
3. **Angle.** À 25°, $T = 784{,}8 / \sin 25° \approx 1\,857{,}0$ N, au-delà des 1 500 N : c'est impossible. Il faut $\sin \theta \geq 784{,}8 / 1\,500$, soit $\theta \geq 31{,}5°$ environ.

::: demonstration

**Données.** $m = 80$ kg ; $g = 9{,}81$ N/kg ; câble à $\theta = 35°$ de l'horizontale ; limite du câble 1 500 N.

**On cherche.** $T$, $N$, puis l'angle minimal du câble.

**Raisonnement.** Démonstration directe : le point d'attache est en équilibre, donc la somme des forces est nulle sur chacun des deux axes.

**Étape 1, les coordonnées.** Avec $x$ horizontal, dirigé du mur vers le bout de la barre, et $y$ vers le haut :

$$\vec{T} \begin{pmatrix} -T\cos\theta \\ T\sin\theta \end{pmatrix} \qquad \vec{N} \begin{pmatrix} N \\ 0 \end{pmatrix} \qquad \vec{P} \begin{pmatrix} 0 \\ -P \end{pmatrix}$$

**Étape 2, l'axe vertical.** La somme des ordonnées est nulle, $T\sin\theta - P = 0$. On isole $T$ :

$$T = \frac{P}{\sin\theta} = \frac{784{,}8}{\sin 35°} \approx 1\,368{,}3 \text{ N}$$

**Étape 3, l'axe horizontal.** La somme des abscisses est nulle, $N - T\cos\theta = 0$, d'où :

$$N = T\cos\theta \approx 1\,368{,}3 \times 0{,}8192 \approx 1\,120{,}8 \text{ N}$$

**Étape 4, l'angle minimal.** La tension ne doit pas dépasser 1 500 N. Comme $T = P / \sin\theta$, cela impose :

$$\sin\theta \geq \frac{784{,}8}{1\,500} \approx 0{,}5232 \qquad \theta \geq 31{,}5°$$

**Conclusion.** À 35°, le câble porte environ 1 368,3 N et la barre pousse avec 1 120,8 N ; on ne peut pas descendre sous 31,5° environ.

:::

```python run
from math import asin, cos, degrees, radians, sin

MASS_KG = 80
GRAVITY = 9.81           # N/kg
CABLE_ANGLE_DEG = 35
LOWER_ANGLE_DEG = 25
CABLE_LIMIT_N = 1500


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


weight = MASS_KG * GRAVITY
tension = weight / sin(radians(CABLE_ANGLE_DEG))
push = tension * cos(radians(CABLE_ANGLE_DEG))
print(f"P = {fr(weight)} N")
print(f"T = {fr(tension)} N, N = {fr(push)} N")
print(f"à {LOWER_ANGLE_DEG}° : T = {fr(weight / sin(radians(LOWER_ANGLE_DEG)))} N")
print(f"angle minimal : {fr(degrees(asin(weight / CABLE_LIMIT_N)))}°")
```

![Exercice 5 : charge de 80 kg au bout d'une barre horizontale fixée au mur, retenue par un câble à 35° de l'horizontale ; P = 784,8 N, tension T ≈ 1 368,3 N, poussée de la barre N ≈ 1 120,8 N ; le câble ne doit pas descendre sous 31,5°](img/nwt-potence.svg)

**Sur le schéma.**

- **Flèche orange.** La tension du câble, avec ses deux composantes en pointillés.
- **Flèche bleue.** La poussée de la barre, aussi longue que la composante horizontale de $T$.
- **Flèche violette.** Le poids, aussi long que la composante verticale de $T$.
- **Interprétation.** Plus le câble est couché, plus sa composante verticale est faible pour une même tension : il doit tirer plus fort pour porter la même charge.

## Exercice 6 — L'effort de coupe et la butée

**Difficulté : 4/5**

Une pièce de 8 kg est fraisée sur la table d'une fraiseuse. Une bride l'appuie sur la table avec 400 N.

La fraise exerce sur la pièce un effort de coupe de 600 N horizontal (vers la droite) et de 200 N vertical (vers le bas). Une butée fixée à la table retient la pièce à droite. On néglige les frottements.

![Pièce de 8 kg bridée sur la table de la fraiseuse ; la bride appuie avec 400 N, la butée est à droite, la fraise avance de gauche à droite](img/nwt-montage.svg)

1. Faire la liste des forces qui s'exercent sur la pièce.
2. Écrire l'équilibre horizontal et calculer l'effort sur la butée.
3. Écrire l'équilibre vertical et calculer la réaction de la table.
4. Que deviendrait la pièce sans la butée ?

**Solution**

1. Cinq forces : le poids ($P = 8 \times 9{,}81 = 78{,}48 \approx 78{,}5$ N, vers le bas), la bride (400 N, vers le bas), l'effort de coupe (une seule force, de composantes 600 N vers la droite et 200 N vers le bas), l'action de la butée $B$ (horizontale, vers la gauche) et la réaction de la table $R$ (verticale, vers le haut).

2. Sur l'axe horizontal :

   $$B - 600 = 0 \quad \Rightarrow \quad B = 600 \text{ N}$$

   D'après le principe des actions réciproques, la pièce pousse la butée avec 600 N vers la droite : c'est l'effort que la butée et ses vis doivent supporter.

3. Sur l'axe vertical, la table porte tout ce qui appuie vers le bas :

   $$R = 78{,}48 + 400 + 200 = 678{,}48 \approx 678{,}5 \text{ N}$$

4. Sans butée, rien ne compenserait les 600 N horizontaux (les frottements étant négligés) : d'après la deuxième loi, la vitesse de la pièce augmenterait vers la droite.
   - En pratique, c'est le frottement sous la bride et sur la table qui la retiendrait, ou pas : le cours de [Terminale](frottement-adherence.md) permet de le chiffrer.
   - La règle de montage reste : **une butée en face de chaque direction d'effort de coupe**.

::: demonstration

**Données.** $m = 8$ kg ; $g = 9{,}81$ N/kg ; bride $S = 400$ N vers le bas ; coupe $F_x = 600$ N vers la droite et $F_y = 200$ N vers le bas.

**Système.** La pièce, dans le référentiel terrestre. Elle est bridée sur la table : elle reste immobile pendant la coupe, ou avance avec la table à vitesse constante, et dans les deux cas son vecteur vitesse ne varie pas : elle est en équilibre.

**Inventaire** (cinq forces, coordonnées dans le repère $x$ vers la droite, $y$ vers le haut). Poids $\vec{P}\,(0 \,;\, -m\,g)$, bride $\vec{S}\,(0 \,;\, -S)$, coupe $(F_x \,;\, -F_y)$, butée $(-B \,;\, 0)$, table $(0 \,;\, R)$.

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

**Conclusion.** La butée retient la pièce avec 600 N ; la pièce pousse la butée avec 600 N vers la droite ; la table porte $R \approx 678{,}5$ N.

:::

```python run
MASS = 8                 # m, in kg
GRAVITY = 9.81           # g, in N/kg
CLAMP_FORCE = 400        # S, downwards, in N
CUTTING_FORCE_X = 600    # F_x, to the right, in N
CUTTING_FORCE_Y = 200    # F_y, downwards, in N

weight = MASS * GRAVITY                                    # P = m g
stop_force = CUTTING_FORCE_X                               # B = F_x
table_reaction = weight + CLAMP_FORCE + CUTTING_FORCE_Y    # R = m g + S + F_y
print(f"butée : B = {stop_force:.1f} N vers la gauche")
print(f"table : R = {table_reaction:.1f} N vers le haut")
```

![La pièce isolée et ses cinq forces (l'effort de coupe tracé par ses deux composantes) à l'échelle 1 cm pour 100 N : effort de coupe 600 N et 200 N, bride 400 N, poids ≈ 78,5 N, butée 600 N, réaction de la table ≈ 678,5 N](img/nwt-graphe-ex3.svg)

**Sur le schéma.**

- **Horizontale.** La flèche violette de l'effort de coupe et la flèche rouge de la butée ont la même longueur, 600 N.
- **Verticale.** La flèche verte de la table, $R \approx 678{,}5$ N, est aussi longue que les trois flèches vers le bas mises bout à bout : $400 + 200 + 78{,}48 = 678{,}48$ N.
- **Interprétation.** Le poids est la plus petite des forces : ce sont les efforts de coupe et de bridage qui dimensionnent les appuis.

## Exercice 7 — Régler le démarrage d'un vérin sur une rampe (exercice pivot : choisir la durée d'accélération)

**Difficulté : 5/5**

**Énoncé.** Un vérin électrique pousse un chariot de 120 kg le long d'une rampe inclinée de 15°, parallèlement à la rampe. Le chariot part de l'arrêt, atteint 0,6 m/s pendant une phase de démarrage de durée $t_a$ réglable, puis monte à vitesse constante. On néglige les frottements. Le vérin pousse au plus 350 N.

![Exercice 7 : chariot de 120 kg poussé par un vérin parallèle à une rampe inclinée de 15° ; poids P = 1 177,2 N, réaction R perpendiculaire à la rampe, poussée F du vérin le long de la rampe ; vérin limité à 350 N](img/nwt-verin.svg)

**Rappel.** [Le produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md) donne la projection d'un vecteur sur un axe de vecteur unitaire $\vec{u}$ : $\vec{P} \cdot \vec{u} = P \cos(\vec{P}, \vec{u})$.

**Rappel.** [La fonction inverse](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) $x \mapsto 1/x$ décroît sur $]0 \,; +\infty[$ : doubler $x$ divise le résultat par 2.

1. Calculer la poussée nécessaire pendant la montée à vitesse constante, et la réaction de la rampe.
2. Calculer la poussée nécessaire pendant un démarrage de 1,5 s. Le vérin convient-il ?
3. Exprimer la poussée de démarrage en fonction de $t_a$, puis trouver la durée minimale de démarrage.

**Solution**

1. **Vitesse constante.** $P = 120 \times 9{,}81 = 1\,177{,}2$ N. Le long de la rampe, la poussée compense $P \sin 15° \approx 304{,}7$ N ; perpendiculairement, $R = P \cos 15° \approx 1\,137{,}1$ N.
2. **Démarrage en 1,5 s.** $\Delta v / \Delta t = 0{,}6 / 1{,}5 = 0{,}4$ m/s². La deuxième loi donne $F = 304{,}7 + 120 \times 0{,}4 \approx 352{,}7$ N, au-dessus de 350 N : le vérin ne suffit pas.
3. **Durée minimale.** $F(t_a) \approx 304{,}7 + 72 / t_a$. La condition $F \leq 350$ donne $t_a \geq 72 / 45{,}3 \approx 1{,}6$ s. Avec un réglage de 2 s, $F \approx 340{,}7$ N.

**Décision : garder le vérin de 350 N et régler son démarrage sur 2 s, qui laisse environ 9,3 N de réserve.**

::: demonstration

**Données.** $m = 120$ kg ; $g = 9{,}81$ N/kg ; $\alpha = 15°$ ; vitesse finale 0,6 m/s ; vérin limité à 350 N.

**On cherche.** La poussée à vitesse constante, la poussée de démarrage selon $t_a$ et la durée minimale.

**Raisonnement.** Démonstration directe : on projette la deuxième loi sur l'axe $\vec{u}$ de la rampe, dirigé vers le haut de la pente, et sur l'axe perpendiculaire.

**Étape 1, les projections du poids.** L'angle entre $\vec{P}$ et $\vec{u}$ vaut $90° + 15°$ :

$$\vec{P} \cdot \vec{u} = P \cos 105° = -P \sin 15° \approx -304{,}7 \text{ N}$$

Sur l'axe perpendiculaire, la réaction compense $P \cos 15° \approx 1\,137{,}1$ N.

**Étape 2, la vitesse constante.** Les forces se compensent le long de la rampe : $F = P \sin 15° \approx 304{,}7$ N.

**Étape 3, le démarrage.** Le long de la rampe, la deuxième loi s'écrit $F - P\sin\alpha = m\,\Delta v / \Delta t$, avec $\Delta v / \Delta t = 0{,}6 / t_a$ :

$$F(t_a) = P\sin\alpha + \frac{m \times 0{,}6}{t_a} \approx 304{,}7 + \frac{72}{t_a}$$

Pour $t_a = 1{,}5$ s, $F \approx 304{,}7 + 48 = 352{,}7$ N.

**Étape 4, la durée minimale.** La fonction $t_a \mapsto 72 / t_a$ décroît : la condition $F \leq 350$ revient à $72 / t_a \leq 45{,}3$, soit :

$$t_a \geq \frac{72}{45{,}3} \approx 1{,}6 \text{ s}$$

**Conclusion.** Il faut au moins 1,6 s de démarrage ; à 2 s, la poussée vaut environ 340,7 N.

:::

```python run
from math import cos, radians, sin

MASS_KG = 120
GRAVITY = 9.81           # N/kg
SLOPE_DEG = 15
FINAL_SPEED = 0.6        # m/s
JACK_LIMIT_N = 350
RAMP_TIMES_S = (1.5, 2)


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


weight = MASS_KG * GRAVITY
along = weight * sin(radians(SLOPE_DEG))
print(f"vitesse constante : F = {fr(along)} N, R = {fr(weight * cos(radians(SLOPE_DEG)))} N")
for ramp_time in RAMP_TIMES_S:
    push = along + MASS_KG * FINAL_SPEED / ramp_time
    print(f"démarrage en {fr(ramp_time)} s : F = {fr(push)} N, réserve {fr(JACK_LIMIT_N - push)} N")
print(f"durée minimale : {fr(MASS_KG * FINAL_SPEED / (JACK_LIMIT_N - along))} s")
```

![Exercice 7 : poussée de démarrage du vérin selon la durée d'accélération, F = 304,7 + 72 / ta ; la courbe descend vers 304,7 N ; elle passe à 352,7 N pour 1,5 s, au-dessus de la limite 350 N, et à 340,7 N pour 2 s ; la durée minimale est 1,6 s](img/nwt-verin-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** C'est la poussée de démarrage $F(t_a) \approx 304{,}7 + 72 / t_a$, une fonction inverse décalée.
- **Tirets rouges.** La limite du vérin, 350 N ; la courbe la croise vers 1,6 s.
- **Tirets gris.** La poussée à vitesse constante, 304,7 N, que la courbe approche sans l'atteindre.
- **Points.** Le réglage de 1,5 s (rouge) dépasse la limite ; celui de 2 s (vert) reste en dessous.
- **Interprétation.** Un démarrage plus doux coûte un peu de temps mais épargne le vérin : la pente fixe la plus grande part de l'effort.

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
| Distinguer forces compensées et actions réciproques | même objet : elles se compensent ; deux objets : réciproques | Exercice 1 |
| Calculer la tension de deux élingues | $T = P / (2\cos\theta)$ | Exercice 2 |
| Trouver une vitesse après une poussée | $v = \dfrac{\Delta v}{\Delta t}\,t$ (départ arrêté), distance = aire sous $v(t)$ | Exercice 3 |
| Calculer un temps et une distance de freinage | $\Delta v / \Delta t = -F / m$, distance = aire sous $v(t)$ | Exercice 4 |
| Résoudre un câble et une barre | $T = P / \sin\theta$, $N = T\cos\theta$ | Exercice 5 |
| Dimensionner une butée | équilibre horizontal, puis actions réciproques | Exercice 6 |
| Régler un démarrage sur une pente | $F = P\sin\alpha + m\,\Delta v / \Delta t$ | Exercice 7 |

# Ressources et liens

- [Vidéos : les trois lois de Newton (YouTube)](https://www.youtube.com/results?search_query=trois+lois+de+Newton+premi%C3%A8re+physique)
- [Vidéos : équilibre d'un solide, projection sur deux axes (YouTube)](https://www.youtube.com/results?search_query=%C3%A9quilibre+solide+projection+axes+plan+inclin%C3%A9)
- [Vidéos : principe des actions réciproques (YouTube)](https://www.youtube.com/results?search_query=principe+des+actions+r%C3%A9ciproques+troisi%C3%A8me+loi+de+Newton)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
