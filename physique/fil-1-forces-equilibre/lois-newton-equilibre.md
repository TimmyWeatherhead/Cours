---
id: Timmy-PHY-FOR-LNEW-001
titre: Lois de Newton et équilibre d'un solide
niveau: intermediaire
classe: Première
filiere: [lycée]
tags: [premiere, lois de Newton, équilibre, projection, actions réciproques, variation de vitesse]
metiers: [Conception mécanique et calcul, Outillage, Automatisme]
ordre: 3
resume: Trois lois relient les forces au mouvement. Si les forces se compensent, la vitesse ne change pas ; sinon, elle change, et d'autant moins que la masse est grande. Pour un objet en équilibre, on projette chaque force sur deux axes et l'on trouve la force d'un câble, d'un appui ou d'une butée.
---

> **Fil rouge 1 (forces & équilibre)** · **Vient de** : [principe d'inertie et schéma des forces](principe-inertie-forces.md) (2nde) · outils mathématiques : [produit scalaire et projection](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md), [trigonométrie](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) · **Sert à** : [frottement et adhérence](frottement-adherence.md) (Tle), [statique du solide](statique-solide-liaisons.md) (BUT), [mouvement uniformément accéléré et chute libre](../fil-2-mouvement/mrua-chute-libre.md) (même classe)

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · « Mouvement et interactions », partie « Mouvement d'un système » : lien entre la variation du vecteur vitesse et la somme des forces, rôle de la masse

**À la fin de ce cours, vous saurez :**

- distinguer des forces qui se compensent et des actions réciproques (exercice 1) ;
- calculer une variation de vitesse, une durée et une distance (exercices 3 et 4) ;
- résoudre un équilibre en projetant les forces sur deux axes (exercices 2, 5 et 6) ;
- vérifier si un câble ou un vérin est assez fort (exercices 5 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Trois lois pour relier les forces au mouvement

<!-- zone-niveau trois-lois : 3ème → Première -->
::: niveau 3ème
Dans un livre de 1687, les *Principia*, Isaac Newton explique le mouvement des objets avec trois lois. Elles sont étudiées au lycée : le programme de 3e modélise seulement les interactions par des forces.

L'objet que l'on étudie s'appelle le **système**. On décrit son mouvement par rapport au sol de l'atelier. Chaque action d'un autre objet sur lui est modélisée par une **force**. C'est une flèche qui a un point d'application, une direction, un sens et une valeur en newtons (N).

- **Première loi** : si les forces qui s'exercent sur le système se compensent, sa vitesse garde la même valeur, la même direction et le même sens. En particulier, un objet immobile reste immobile. En Seconde, cette loi s'appellera le **principe d'inertie**.
- **Deuxième loi** : si les forces ne se compensent pas, la vitesse change. L'objet accélère, ralentit ou tourne.
- **Troisième loi** : quand un objet A agit sur un objet B, B agit aussi sur A, en même temps. Les deux forces ont la même direction, la même valeur et des sens opposés. Au collège, on parle d'**interaction** entre A et B.

**Un exemple pour la deuxième loi.** Un vérin pousse un chariot de 200 kg avec 500 N, et rien ne compense cette poussée. Le chariot gagne $500 / 200 = 2{,}5$ m/s chaque seconde. Un chariot plus lourd accélérerait moins vite. Ce calcul sera vu en Première.
:::

::: niveau Seconde
Dans ses *Principia* (1687), Isaac Newton fonde la mécanique sur trois lois. On les énonce pour un système modélisé par un **point matériel**, dans le référentiel terrestre, qui convient très bien pour les mouvements de l'atelier.

- **Première loi**, le **principe d'inertie** : si les forces qui s'exercent sur le système se compensent, son vecteur vitesse $\vec{v}$ reste constant. Par contraposée, si le vecteur vitesse change entre deux instants voisins, la somme des forces n'est pas nulle.
- **Deuxième loi** : si les forces ne se compensent pas, le vecteur vitesse varie, dans la direction et le sens de la somme des forces.
- **Troisième loi**, ou **principe des actions réciproques** : si A exerce une force sur B, alors B exerce en même temps une force sur A. Les deux forces ont la même direction, la même valeur et des sens opposés.

**Un exemple pour la deuxième loi.** Un vérin pousse un chariot de 200 kg avec 500 N, seule force non compensée. La vitesse augmente dans le sens de la poussée, de $500 / 200 = 2{,}5$ m/s chaque seconde. Ce calcul et le rôle de la masse sont étudiés en Première.
:::

::: niveau Première
Dans ses *Principia* (1687), Isaac Newton fonde la mécanique sur trois lois. On les énonce pour un système modélisé par un point matériel, dans le référentiel terrestre, qui convient très bien pour les mouvements de l'atelier.

La Terminale précisera que ces lois valent dans un référentiel dit galiléen.

- **Première loi**, le principe d'inertie vu en Seconde : si les forces qui s'exercent sur le système se compensent, son vecteur vitesse reste constant.
- **Deuxième loi** : si les forces ne se compensent pas, leur somme provoque une **variation du vecteur vitesse** $\Delta\vec{v}$, de même direction et de même sens qu'elle. Plus la masse est grande, plus cette variation est faible : la masse mesure l'**inertie** du système.
- **Troisième loi**, ou **principe des actions réciproques** : si A exerce une force sur B, alors B exerce en même temps une force sur A. Les deux forces ont la même direction, la même valeur et des sens opposés.
:::

<!-- zone-niveau equilibre-atelier : 3ème → Première -->
::: niveau 3ème
Un objet est **en équilibre** quand sa vitesse ne change pas ; à l'atelier, il est le plus souvent immobile. Les forces qui s'exercent sur lui se compensent. C'est le cas d'une pièce bridée, d'une charge suspendue ou d'une pièce retenue sur une pente. Cette notion sera étudiée en Seconde.

Quand il n'y a que deux forces, elles ont la même direction, la même valeur et des sens opposés. Prenons une charge de 50 kg suspendue à un crochet. Son poids vaut $P = m \times g = 50 \times 9{,}81 = 490{,}5$ N, vers le bas. Le crochet la tire donc avec 490,5 N vers le haut.
:::

::: niveau Seconde
L'équilibre est le cas où le vecteur vitesse du système ne varie pas ; à l'atelier, le système est le plus souvent immobile. D'après le principe d'inertie, les forces qui s'exercent sur lui se compensent : leur somme est le vecteur nul. C'est le cas d'une pièce bridée, d'une charge suspendue ou d'une pièce retenue sur une pente.

En Seconde, on représente ces forces dans des cas simples de **statique**. Une charge de 50 kg suspendue reçoit son poids $\vec{P}$, de valeur $P = m\,g = 50 \times 9{,}81 = 490{,}5$ N, vers le bas. La force du crochet a la même valeur, vers le haut.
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

Une **bride** est une pièce qui serre l'objet à usiner contre la table de la machine.

<!-- zone-niveau actions-reciproques : 3ème → Première -->
::: niveau 3ème
La bride et la pièce sont en **interaction** : elles se touchent et chacune agit sur l'autre. Quand la bride appuie sur la pièce avec 400 N vers le bas, la pièce repousse la bride avec 400 N vers le haut. En Seconde, cette règle s'appellera le **principe des actions réciproques**.

On dessine deux flèches de même longueur et de sens opposés, mais pas sur le même objet : l'une agit sur la pièce, l'autre sur la bride. Ces deux forces ne se compensent **pas**. Pour se compenser, deux forces doivent s'exercer sur le même objet. Quand on étudie la pièce, on garde seulement la force de la bride.
:::

::: niveau Seconde
Une bride exerce sur une pièce une force $\vec{F}_{\text{bride/pièce}}$ de 400 N vers le bas. D'après le **principe des actions réciproques**, la pièce exerce sur la bride une force $\vec{F}_{\text{pièce/bride}}$ de 400 N vers le haut.

Ces deux vecteurs sont opposés, mais ils ne se compensent **pas** : l'un s'exerce sur la pièce, l'autre sur la bride. Lorsqu'on étudie la pièce, on ne garde que la première.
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
Quand une force est penchée, on la remplace par deux forces plus simples : une le long d'une direction choisie, une perpendiculaire. Prenons une pièce de 50 kg, donc un poids de $50 \times 9{,}81 = 490{,}5$ N, posée sur une pente de 20°.

On trace un triangle rectangle. La flèche du poids est l'hypoténuse, et un côté est parallèle à la pente. L'angle entre le poids et la perpendiculaire à la pente vaut lui aussi 20°. Avec le sinus et le cosinus du triangle rectangle :

- la partie du poids le long de la pente vaut $490{,}5 \times \sin 20° \approx 167{,}8$ N ;
- la partie du poids contre la pente vaut $490{,}5 \times \cos 20° \approx 460{,}9$ N.

L'objet reste immobile si les forces se compensent dans chacune des deux directions. Un vérin doit donc le retenir avec environ 167,8 N le long de la pente, et le plan doit le porter avec environ 460,9 N. Cette méthode, la **projection sur deux axes**, sera vue en Première.
:::

::: niveau Seconde
Dans un repère orthonormé $(x, y)$, une force est un vecteur qui a deux **coordonnées** $(F_x \,; F_y)$. Pour une force inclinée, on les calcule avec le cosinus et le sinus du triangle rectangle formé par la flèche et les deux axes.

Prenons un poids de 490,5 N sur une pente de 20°. L'axe $x$ suit la pente vers le haut ; l'axe $y$ est perpendiculaire à la pente, vers l'extérieur. L'angle entre le poids et la perpendiculaire à la pente vaut aussi 20° :

- $P_x = -490{,}5 \times \sin 20° \approx -167{,}8$ N : le poids tire vers le bas de la pente ;
- $P_y = -490{,}5 \times \cos 20° \approx -460{,}9$ N : le poids appuie contre le plan.

À l'équilibre, la somme des abscisses des forces est nulle, la somme des ordonnées aussi. On obtient **deux équations**, une par axe, qui donnent deux forces inconnues.

Ce calcul va plus loin que le programme de physique-chimie de Seconde. Il utilise seulement les coordonnées et la trigonométrie vues en mathématiques. En Première, cette opération s'appelle une **projection**.
:::

::: niveau Première
Dans le plan, une force a deux coordonnées. On choisit un repère orthonormé $(x, y)$ et l'on projette chaque force sur chacun des axes. La condition d'équilibre fournit alors **deux équations entre nombres**, une par axe. Avec deux inconnues (une réaction et une tension, par exemple), on résout le système obtenu.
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

En Première, on l'écrit sous une forme approchée, pour une durée $\Delta t$ courte. C'est une loi : on l'**admet**, car toutes les mesures la confirment aux vitesses de l'atelier.

$$\sum \vec{F} \approx m\,\frac{\Delta \vec{v}}{\Delta t}$$

- $\sum \vec{F}$ (« somme des forces ») est la somme de toutes les forces que reçoit le système, en newtons (N) ;
- $m$ est sa masse, en kg ;
- $\Delta\vec{v}$ (« delta v ») est la variation de son vecteur vitesse pendant la durée $\Delta t$.

Dans ce cours, les objets vont en ligne droite. Le quotient $\Delta v / \Delta t$, en m/s², dit alors de combien la vitesse change chaque seconde. C'est l'**accélération** moyenne, que la Terminale définira avec une dérivée.

Par exemple, un chariot de 50 kg poussé par 25 N, sans frottement, gagne $25 / 50 = 0{,}5$ m/s chaque seconde.

![1. Deuxième loi : la force qui reste, 500 N, fait gagner au chariot de 200 kg 2,5 m/s chaque seconde, dans le même sens. 2. Troisième loi en vue éclatée : la bride appuie sur la pièce avec 400 N, la pièce repousse la bride avec 400 N](img/nwt-lois.svg)

**Ce que cela représente.**

- **Données.** Dans le dessin 1, la seule force non compensée est la poussée $F = 500$ N sur un chariot de masse $m = 200$ kg.
- **Méthode.** On divise la force par la masse : $\Delta v / \Delta t = F / m$.
- **Résultat.** $\Delta v / \Delta t = 500 / 200 = 2{,}5$ m/s² : la vitesse gagne 2,5 m/s chaque seconde.
- **Interprétation.** La flèche verte de la variation de vitesse a la même direction et le même sens que la flèche bleue de la force.

::: demonstration Vitesse et distance sous une force constante

**Données.** Un système de masse $m$ part de l'arrêt et avance en ligne droite. La somme des forces est constante, de valeur $F$, dans le sens du mouvement.

**On cherche.** Sa vitesse $v$ après une durée $t$, puis la distance $d$ parcourue.

**Raisonnement.** Démonstration directe : on découpe la durée en petites durées, on applique la deuxième loi à chacune, puis on calcule la vitesse moyenne.

:::: calcul De la force à la distance
- [3] Pendant chaque petite durée $\Delta t$, la vitesse augmente de la même façon :

  $$\Delta v = \frac{F}{m}\,\Delta t$$

- [4] On ajoute toutes ces petites variations. $F / m$ ne change pas : on le met en facteur, et les petites durées s'ajoutent pour donner $t$.
- [2] Au départ, la vitesse est nulle. Après une durée $t$, elle vaut donc :

  $$v = \frac{F}{m}\,t$$

- [4] On compare deux instants symétriques : une durée $s$ après le départ, et la même durée $s$ avant la fin. La somme des deux vitesses ne dépend pas de $s$ :

  $$\frac{F}{m}\,s + \frac{F}{m}\,(t - s) = \frac{F}{m}\,t = v$$

- [3] Deux par deux, les vitesses ont donc toujours la même moyenne, $v / 2$. C'est la vitesse moyenne du trajet.
- [1] La distance est la vitesse moyenne multipliée par la durée :

  $$d = \frac{v}{2} \times t = \frac{F}{2\,m}\,t^2$$

::::

**Conclusion.** La vitesse, en m/s, est proportionnelle à la durée. La distance, en m, est l'aire du triangle sous la droite de la vitesse : la moitié de $v \times t$. Pour un freinage, on lit le même triangle dans l'autre sens.

**Source.** [R. Gruetter, *Phys I SV 2013, leçon 4 : Dynamique du mouvement rectiligne*, École polytechnique fédérale de Lausanne, page 4-5, pour les deux relations](https://documents.epfl.ch/users/g/gr/gruetter/www/course/Le%C3%A7on_04.pdf)

:::

## L'équilibre projeté sur deux axes

À l'équilibre, le vecteur vitesse ne varie pas, donc $\sum \vec{F} = \vec{0}$, soit en projection :

$$\sum F_x = 0 \qquad \sum F_y = 0$$

Une force dont l'angle avec l'axe $x$ vaut $\theta$ (lettre grecque « thêta »), dirigée du côté des $y$ positifs, a pour coordonnées :

$$F_x = F \cos \theta \qquad F_y = F \sin \theta$$

- $F$ est la valeur de la force, en N ;
- $F_x$ et $F_y$ sont ses projections sur les axes, en N, positives ou négatives selon le sens.

Par exemple, une force de 100 N à 60° de l'axe $x$ a pour projections $F_x = 100 \times 0{,}5 = 50$ N et $F_y \approx 100 \times 0{,}866 = 86{,}6$ N.

**Ce que cela représente.**

- **Données.** Un poids $P$ sur un plan incliné d'angle $\alpha$ (lettre grecque « alpha »). L'axe $x$ suit la pente vers le haut, l'axe $y$ est perpendiculaire au plan.
- **Méthode.** La projection sur un axe de vecteur unitaire $\vec{i}$ est un [produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md) : $P_x = \vec{P} \cdot \vec{i}$.
- **Résultat.** $P_x = -P \sin \alpha$ le long de la pente et $P_y = -P \cos \alpha$ contre la pente. Les signes changent si l'on retourne les axes.
- **Interprétation.** Avec ce choix d'axes, le poids est la seule force inclinée : le dessin de l'exemple travaillé le montre.

::: demonstration Une équation par axe

**Données.** Des forces dans le plan, dont la somme est le vecteur nul, et un repère orthonormé de vecteurs unitaires $\vec{i}$ et $\vec{j}$. Une force de valeur $F$ fait l'angle $\theta$ avec $\vec{i}$, du côté de $\vec{j}$.

**On cherche.** Les deux équations d'équilibre, puis les coordonnées de la force.

**Raisonnement.** Démonstration directe : deux vecteurs égaux ont les mêmes coordonnées, et une coordonnée est un produit scalaire.

:::: calcul Projeter la somme, puis une force
- [3] La somme des forces a pour coordonnées la somme des abscisses et la somme des ordonnées. Le vecteur nul a pour coordonnées $(0 \,; 0)$ :

  $$\sum F_x = 0 \qquad \sum F_y = 0$$

- [4] La coordonnée d'un vecteur sur un axe est son produit scalaire avec le vecteur unitaire de l'axe, de longueur 1 :

  $$F_x = \vec{F} \cdot \vec{i} = F \times 1 \times \cos \theta$$

- [4] Pour un angle aigu, $\vec{F}$ est l'hypoténuse d'un triangle rectangle de côtés $F_x$ et $F_y$. Le côté opposé à $\theta$ est $F_y$, donc $\sin \theta = F_y / F$. Le cercle trigonométrique étend cette relation jusqu'à 180°.
- [1] Les coordonnées de la force sont :

  $$F_x = F \cos \theta \qquad F_y = F \sin \theta$$

::::

**Conclusion.** Un équilibre dans le plan donne deux équations entre nombres, en newtons. Elles suffisent pour trouver deux forces inconnues.

**Source.** [T. Pardoen, *LEPL1201, cours 2 : Lois de Newton*, université catholique de Louvain, 2024-2025, pages 13, 16 et 50](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours2-dynamique.pdf)

:::

::: demonstration Le poids sur une pente

**Données.** Un poids de valeur $P$, vertical, vers le bas. Une pente qui fait l'angle $\alpha$ avec l'horizontale. L'axe $x$ suit la pente vers le haut, l'axe $y$ est perpendiculaire à la pente, vers l'extérieur.

**On cherche.** Les coordonnées $P_x$ et $P_y$ du poids.

**Raisonnement.** Démonstration directe : on trouve d'abord l'angle entre le poids et la perpendiculaire à la pente, puis on projette.

**Étape 1, l'angle.** La pente fait l'angle $\alpha$ avec l'horizontale. On tourne ces deux droites d'un quart de tour : la première devient la perpendiculaire à la pente, la seconde devient la verticale. L'angle entre elles reste $\alpha$.

**Étape 2, les projections.** Le poids est l'hypoténuse d'un triangle rectangle dont les côtés suivent les deux axes.

:::: calcul Les coordonnées du poids
- [3] Le côté perpendiculaire à la pente est adjacent à $\alpha$ : il mesure $P \cos \alpha$.
- [3] Le côté parallèle à la pente est opposé à $\alpha$ : il mesure $P \sin \alpha$.
- [4] Le poids tire vers le bas de la pente et contre le plan, à l'opposé des deux axes : on met deux signes moins.
- [1] Les coordonnées du poids sont :

  $$P_x = -P \sin \alpha \qquad P_y = -P \cos \alpha$$

::::

**Conclusion.** Les deux coordonnées sont en newtons. Deux cas limites le confirment : sur un sol plat, $\alpha = 0°$ donne $P_x = 0$ ; contre un mur, $\alpha = 90°$ donne $P_y = 0$.

**Source.** [R. Gruetter, *Phys I SV 2013, leçon 4 : Dynamique du mouvement rectiligne*, École polytechnique fédérale de Lausanne, page 4-5, « Projection des forces sur un repère »](https://documents.epfl.ch/users/g/gr/gruetter/www/course/Le%C3%A7on_04.pdf)

:::

## Le principe des actions réciproques

$$\vec{F}_{A/B} = -\,\vec{F}_{B/A}$$

- $\vec{F}_{A/B}$ se lit « force exercée par A sur B » ;
- $\vec{F}_{B/A}$ se lit « force exercée par B sur A ».

Le signe moins traduit des sens opposés. Les deux forces ont la même valeur et la même droite d'action. C'est aussi une loi que l'on **admet**.

Par exemple, votre main pousse un mur avec 50 N vers la droite ; le mur pousse votre main avec 50 N vers la gauche.

**Ce que cela représente.**

- **Données.** Dans le dessin 2 de la figure des lois, une bride appuie sur une pièce.
- **Résultat.** $\vec{F}_{\text{bride/pièce}} = -\vec{F}_{\text{pièce/bride}}$ : la flèche violette agit sur la pièce, la rouge sur la bride.
- **Interprétation.** Ces deux forces s'exercent sur deux objets différents : elles ne figurent jamais ensemble dans le bilan des forces d'un seul objet.

::: demonstration Deux chariots poussés ensemble

**Données.** Un chariot A, de masse $m_A$, est poussé par une force horizontale de valeur $F$. Il pousse devant lui un chariot B, de masse $m_B$. Ils restent en contact et vont en ligne droite, sans frottement.

**On cherche.** La force que A exerce sur B, et l'effet du principe des actions réciproques.

**Raisonnement.** Démonstration directe : on applique la deuxième loi aux deux chariots ensemble, puis à B seul, et on contrôle sur A seul.

**Étape 1, les deux chariots ensemble.** Les forces de contact sont opposées : leur somme est nulle, elles disparaissent du bilan. Il reste $F$, et les deux chariots ont la même variation de vitesse :

$$F = (m_A + m_B)\,\frac{\Delta v}{\Delta t}$$

**Étape 2, le chariot B seul.** La seule force horizontale qu'il reçoit est celle de A. On remplace $\Delta v / \Delta t$ avec l'étape 1 :

$$F_{A/B} = m_B\,\frac{\Delta v}{\Delta t} = \frac{m_B}{m_A + m_B}\,F$$

**Étape 3, contrôler sur le chariot A seul.** Il reçoit $F$ vers l'avant et la force de B vers l'arrière, donc $F - F_{B/A} = m_A\,\Delta v / \Delta t$. On isole $F_{B/A}$ :

$$F_{B/A} = F - \frac{m_A}{m_A + m_B}\,F = \frac{m_B}{m_A + m_B}\,F$$

**Conclusion.** Les deux forces de contact ont bien la même valeur, en newtons. Avec $F = 500$ N, $m_A = 200$ kg et $m_B = 50$ kg, chaque chariot gagne 2 m/s par seconde et le contact transmet 100 N.

**Source.** [R. Gruetter, *Phys I SV 2013, leçon 4 : Dynamique du mouvement rectiligne*, École polytechnique fédérale de Lausanne, page 4-6 pour la loi, pages 4-15 à 4-18 pour la méthode sur deux masses reliées](https://documents.epfl.ch/users/g/gr/gruetter/www/course/Le%C3%A7on_04.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\sum \vec{F}$ | somme vectorielle des forces reçues | bilan des forces sur une pièce bridée |
| $m$ | masse en kg | 200 kg pour le chariot |
| $\Delta\vec{v} / \Delta t$ | variation du vecteur vitesse par seconde, en m/s² | démarrage d'un chariot poussé par un vérin |
| $F_x$, $F_y$ | projections d'une force sur les axes, en N | composantes de la tension d'une **élingue** (câble ou sangle de levage) |
| $\alpha$, $\theta$ | angle de la pente, angle d'une force avec un axe | rampe à 15°, élingue à 30° de la verticale |
| $\vec{F}_{A/B}$ | force exercée par A sur B | effort de la bride sur la pièce |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    I["Principe d'inertie<br/>(2nde)"] --> N["Lois de Newton,<br/>équilibre (1ère)"]
    M["Produit scalaire,<br/>trigonométrie"] --> N
    N --> F["Frottement,<br/>adhérence (Tle)"]
    N --> S["Statique<br/>du solide (BUT)"]
    click I href "principe-inertie-forces.md"
    click M href "../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md"
    click F href "frottement-adherence.md"
    click S href "statique-solide-liaisons.md"
```

En Seconde, le [principe d'inertie](principe-inertie-forces.md) dit si des forces se compensent. Ici, la projection sur deux axes le transforme en un système d'équations. Son outil est le [produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md).

La deuxième loi ouvre aussi le fil 2, sur le [mouvement](../fil-2-mouvement/mrua-chute-libre.md) : elle relie une force à une variation de vitesse.

En Terminale, le [frottement](frottement-adherence.md) devient une force limitée, ce qui ajoute une condition au système. Au BUT, la [statique du solide](statique-solide-liaisons.md) ajoute une troisième équation, celle des moments. Elle dit si un objet bascule ou tourne, ce qu'un point matériel ne montre pas.

# Exemple travaillé

**Une pièce de 50 kg repose sur un plan incliné de 20°, retenue par un vérin parallèle au plan.**

On néglige les frottements et on prend $g = 9{,}81$ N/kg. On cherche la force du vérin et la réaction du plan.

**Étape 1, définir le système et faire l'inventaire des forces.** Le système est la pièce, dans le référentiel terrestre. Elle reçoit trois forces :

- le poids $\vec{P}$, vertical, vers le bas ;
- la réaction $\vec{R}$ du plan, perpendiculaire au plan puisqu'il n'y a pas de frottement ;
- la poussée $\vec{F}$ du vérin, parallèle au plan, vers le haut de la pente.

**Étape 2, choisir les axes.** On prend $x$ le long du plan, vers le haut de la pente, et $y$ perpendiculaire au plan, vers l'extérieur. Ainsi $\vec{R}$ et $\vec{F}$ sont chacune portée par un axe : seul le poids est incliné.

**Étape 3, projeter le poids.** On calcule d'abord sa valeur :

$$P = m\,g = 50 \times 9{,}81 = 490{,}5 \text{ N}$$

Le long de la pente :

$$P_x = -P \sin 20° \approx -490{,}5 \times 0{,}342 \approx -167{,}8 \text{ N}$$

Perpendiculairement à la pente :

$$P_y = -P \cos 20° \approx -490{,}5 \times 0{,}9397 \approx -460{,}9 \text{ N}$$

Les signes moins indiquent que le poids tire vers le bas de la pente et contre le plan.

**Étape 4, écrire l'équilibre sur chaque axe.** Sur $x$, $F + P_x = 0$. On isole la poussée :

$$F = -P_x \approx 167{,}8 \text{ N}$$

Sur $y$, $R + P_y = 0$. On isole la réaction :

$$R = -P_y \approx 460{,}9 \text{ N}$$

**Étape 5, contrôler.** Les deux composantes doivent redonner le poids, d'après le théorème de Pythagore :

$$\sqrt{167{,}8^2 + 460{,}9^2} \approx 490{,}5 \text{ N}$$

![Plan incliné à 20°, échelle 1 cm pour 60 N : le poids P = 490,5 N et ses composantes Px ≈ −167,8 N le long du plan et Py ≈ −460,9 N perpendiculaire ; le vérin pousse avec F ≈ 167,8 N, la réaction vaut R ≈ 460,9 N](img/nwt-graphe-ex.svg)

**Sur le schéma.**

- **Pointillés violets.** Ce sont les composantes du poids.
- **Flèche bleue.** La poussée du vérin a la même longueur que la composante $P_x$ et le sens opposé.
- **Flèche orange.** La réaction a la même longueur que la composante $P_y$ et le sens opposé : $R \approx 460{,}9$ N, moins que le poids.
- **Interprétation.** Sur une pente, le plan ne porte qu'une partie du poids ; le vérin retient le reste.

# Pièges classiques

> **Piège classique** : dire que deux actions réciproques « se compensent ».
>
> - **Copie fautive.** « La bride et la pièce se poussent avec 400 N, donc la somme des forces sur la pièce est nulle. »
> - **Diagnostic.** Ces deux forces s'exercent sur deux objets différents.
> - **Correction.** Dans le bilan de la pièce, on compte seulement la force que la bride exerce sur elle.

> **Piège n°2** : inverser cosinus et sinus dans une projection.
>
> - **Copie fautive.** « Pente de 20°, poids de 490,5 N : le vérin retient $490{,}5 \times \cos 20° \approx 460{,}9$ N. »
> - **Diagnostic.** On teste un sol plat. Avec 0°, ce calcul donne $\cos 0° = 1$, donc tout le poids, alors qu'il n'y a rien à retenir.
> - **Correction.** Le long de la pente, c'est le sinus : $490{,}5 \times \sin 20° \approx 167{,}8$ N.

> **Piège n°3** : confondre la somme des forces et la masse.
>
> - **Copie fautive.** « Somme des forces = 200 kg. »
> - **Diagnostic.** Une force est en newtons, une masse en kilogrammes : l'égalité est impossible.
> - **Correction.** La somme des forces est nulle à l'équilibre ; sinon, elle est égale à la masse multipliée par $\Delta v / \Delta t$, soit $200 \times 2{,}5 = 500$ N.

> **Piège n°4** : écrire $R = P$ par habitude.
>
> - **Copie fautive.** « La pièce est posée sur la pente, donc $R = P = 490{,}5$ N. »
> - **Diagnostic.** Cette égalité ne vaut que si le poids et la réaction sont les deux seules forces verticales. Ici, le plan est incliné.
> - **Correction.** On projette sur l'axe perpendiculaire au plan : $R = P \cos 20° \approx 460{,}9$ N.

> **Piège n°5** : croire qu'avancer demande une somme des forces non nulle.
>
> - **Copie fautive.** « Le chariot monte la rampe à vitesse constante, donc le vérin pousse plus fort que la partie du poids qui le retient. »
> - **Diagnostic.** La vitesse ne varie pas : les forces se compensent.
> - **Correction.** À vitesse constante, en ligne droite, $F = P \sin \alpha$. Il faut pousser plus fort seulement pour accélérer.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution. Dans tous les exercices, on prend $g = 9{,}81$ N/kg.

## Exercice 1 — Une caisse posée sur l'établi

**Difficulté : 1/5**

**Énoncé.** Une caisse de 40 kg est posée sur un établi, immobile.

1. Calculer le poids de la caisse.
2. Quelle force l'établi exerce-t-il sur la caisse ? Justifier avec la première loi.
3. Quelle force la caisse exerce-t-elle sur l'établi ? Justifier avec la troisième loi.

**Solution**

1. **Poids.** $P = 40 \times 9{,}81 = 392{,}4$ N, vertical, vers le bas.
2. **Établi sur caisse.** La caisse est immobile : d'après la première loi, les forces qu'elle reçoit se compensent. L'établi la pousse donc avec $R = 392{,}4$ N vers le haut.
3. **Caisse sur établi.** D'après le principe des actions réciproques, la caisse appuie sur l'établi avec 392,4 N vers le bas. Cette force s'exerce sur l'établi : elle ne compense pas $\vec{R}$, qui s'exerce sur la caisse.

::: demonstration

**Données.** Une caisse de masse $m$, immobile sur un établi horizontal ; intensité de la pesanteur $g$.

**On cherche.** La force de l'établi sur la caisse et celle de la caisse sur l'établi.

**Raisonnement.** Démonstration directe : première loi pour la caisse, puis troisième loi pour le couple caisse et établi.

**Étape 1, la première loi.** La caisse reçoit deux forces verticales et reste immobile, donc $\vec{R} + \vec{P} = \vec{0}$. Les deux vecteurs sont opposés, ils ont la même valeur :

$$R = P = m\,g$$

**Étape 2, la troisième loi.** On applique le principe des actions réciproques :

$$\vec{F}_{\text{caisse/établi}} = -\,\vec{F}_{\text{établi/caisse}} = -\,\vec{R}$$

**Étape 3, application numérique.** On remplace une seule fois :

$$m\,g = 40 \times 9{,}81 = 392{,}4 \text{ N}$$

**Conclusion.** L'établi pousse la caisse avec 392,4 N vers le haut ; la caisse appuie sur l'établi avec 392,4 N vers le bas.

:::

![Exercice 1 : vue éclatée d'une caisse de 40 kg posée sur un établi ; sur la caisse, le poids P = 392,4 N vers le bas et la réaction R = 392,4 N vers le haut se compensent ; sur l'établi, la caisse appuie avec 392,4 N vers le bas](img/nwt-caisse.svg)

**Sur le schéma.**

- **À gauche, la caisse isolée.** Le poids violet et la réaction verte ont la même longueur : ils se compensent.
- **À droite, l'établi isolé.** La flèche rouge est la force de la caisse sur l'établi.
- **Interprétation.** La flèche verte et la flèche rouge sont réciproques : elles sont dessinées sur deux objets différents.

## Exercice 2 — Deux élingues inclinées

**Difficulté : 2/5**

Une pièce de 12 kg est suspendue au crochet d'un pont roulant par deux élingues symétriques, qui font chacune un angle de 30° avec la verticale. Une élingue est un câble ou une sangle de levage. On néglige son poids.

1. Écrire l'équilibre vertical et calculer la tension de chaque élingue.
2. Vérifier l'équilibre horizontal.
3. Comment évolue la tension si l'on écarte les élingues à 60° ?

**Solution**

1. Le poids vaut $P = 12 \times 9{,}81 = 117{,}72 \approx 117{,}7$ N. Chaque élingue a une composante verticale $T \cos 30°$, et il y a deux élingues :

   $$2\,T \cos 30° = P$$

   On divise les deux membres par $2 \cos 30°$ :

   $$T = \frac{P}{2 \cos 30°} \approx \frac{117{,}72}{2 \times 0{,}866} \approx 68{,}0 \text{ N}$$

2. Les composantes horizontales valent chacune $T \sin 30° \approx 68{,}0 \times 0{,}5 = 34{,}0$ N, une vers la gauche, l'autre vers la droite : elles se compensent.

3. La formule générale est $T = \dfrac{P}{2 \cos \theta}$. À 60°, $\cos 60° = 0{,}5$ :

   $$T = \frac{117{,}72}{2 \times 0{,}5} = 117{,}72 \approx 117{,}7 \text{ N}$$

   Chaque élingue porte alors autant que la pièce entière. Écarter les élingues augmente donc leur tension, sans soulever davantage.

::: demonstration

**Données.** Une pièce de poids $P$, immobile, tenue par deux élingues symétriques. Chacune fait l'angle $\theta$ avec la verticale, plus petit que 90°.

**On cherche.** La tension $T$ de chaque élingue.

**Raisonnement.** Démonstration directe : la pièce est en équilibre sous trois forces, $\vec{P}$, $\vec{T_1}$ et $\vec{T_2}$, donc leur somme est nulle sur chaque axe. Par symétrie, $T_1 = T_2 = T$.

**Étape 1, les coordonnées.** L'axe $x$ est horizontal vers la droite, l'axe $y$ vertical vers le haut. Ici, l'angle est mesuré depuis la verticale : le cosinus donne donc la coordonnée sur $y$.

$$\vec{T_1} \begin{pmatrix} -T\sin\theta \\ T\cos\theta \end{pmatrix} \qquad \vec{T_2} \begin{pmatrix} T\sin\theta \\ T\cos\theta \end{pmatrix} \qquad \vec{P} \begin{pmatrix} 0 \\ -P \end{pmatrix}$$

**Étape 2, l'équilibre sur $x$.** $-T\sin\theta + T\sin\theta = 0$ : il est vérifié pour toute valeur de $T$.

**Étape 3, l'équilibre sur $y$.**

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

**Étape 4, application numérique.** À 30° :

$$T = \frac{12 \times 9{,}81}{2 \times \cos 30°} \approx \frac{117{,}72}{1{,}732} \approx 68{,}0 \text{ N}$$

À 60° :

$$T = \frac{117{,}72}{2 \times 0{,}5} \approx 117{,}7 \text{ N}$$

**Conclusion.** $T \approx 68{,}0$ N à 30° et $T \approx 117{,}7$ N à 60° : plus les élingues s'écartent, plus chacune est tendue.

:::

```python run
from math import cos, radians

MASS = 12                        # m, in kg
GRAVITY = 9.81                   # g, in N/kg
SLING_ANGLES = (0, 30, 45, 60, 75)   # θ from the vertical, in degrees


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


weight = MASS * GRAVITY          # P = m g
for angle in SLING_ANGLES:
    tension = weight / (2 * cos(radians(angle)))   # T = P / (2 cos θ)
    print(f"θ = {angle:2d}° : T = {fr(tension)} N")
```

![1. Pièce de 12 kg suspendue par deux élingues à 30° de la verticale : T ≈ 68,0 N chacune, P ≈ 117,7 N. 2. Courbe T ≈ 58,9 / cos θ : ≈ 68,0 N à 30°, ≈ 83,2 N à 45°, ≈ 117,7 N à 60°](img/nwt-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe bleue.** Elle représente $T = 58{,}86 / \cos\theta \approx 58{,}9 / \cos\theta$.
- **À 0°.** Les élingues sont verticales et chacune porte la moitié du poids, $P/2 = 58{,}86 \approx 58{,}9$ N (pointillé).
- **Au-delà.** La tension monte lentement jusqu'à 30°, puis de plus en plus vite : $T \approx 83{,}2$ N à 45°, $T \approx 117{,}7$ N à 60°.
- **Interprétation.** Vers 90°, la tension dépasse toute limite : deux élingues presque horizontales finiraient par casser.

## Exercice 3 — Un vérin qui lance un chariot

**Difficulté : 3/5**

Un vérin de grande course pousse en ligne droite un chariot de 200 kg avec une force horizontale constante de 500 N. On néglige les frottements. Le chariot part de l'arrêt.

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

**Données.** Un chariot de masse $m$ part de l'arrêt et reçoit une poussée horizontale constante $F$ pendant une durée $t$.

**On cherche.** Sa variation de vitesse par seconde, sa vitesse $v(t)$ et la distance $d$.

**Raisonnement.** Démonstration directe : le poids et la réaction du sol sont verticaux et se compensent. On projette la deuxième loi sur l'horizontale, puis on lit la distance sous la courbe de la vitesse.

:::: calcul Vitesse et distance du chariot
- [2] Sur l'horizontale, la deuxième loi s'écrit avec la seule poussée. La force est constante, donc la relation approchée est ici exacte :

  $$F = m\,\frac{\Delta v}{\Delta t}$$

- [4] On divise les deux membres par la masse $m$, non nulle :

  $$\frac{\Delta v}{\Delta t} = \frac{F}{m}$$

- [3] La vitesse part de 0 et gagne $F / m$ chaque seconde : c'est une fonction linéaire du temps.

  $$v(t) = \frac{F}{m} \, t$$

- [3] La distance est l'aire du triangle sous la droite de $v(t)$, entre 0 et $t$.
- [4] L'aire d'un triangle est la moitié de la base multipliée par la hauteur. La base est $t$, la hauteur est $v(t)$ :

  $$d = \frac{1}{2} \, t \, v(t)$$

- [2] On remplace : $\Delta v / \Delta t = 500 / 200 = 2{,}5$ m/s², puis $v(2) = 2{,}5 \times 2 = 5$ m/s.
- [1] La distance vaut :

  $$d = \frac{1}{2} \times 2 \times 5 = 5 \text{ m}$$

::::

**Conclusion.** Après 2 s, le chariot roule à 5 m/s et a parcouru 5 m.

:::

```python run
MASS = 200      # m, in kg
THRUST = 500    # F, in N
DURATION = 2    # t, in s


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


velocity_rate = THRUST / MASS                # Δv/Δt = F / m
final_velocity = velocity_rate * DURATION    # v(t) = (F / m) t
distance = DURATION * final_velocity / 2     # d = t v(t) / 2, triangle area
print(f"Δv/Δt = {fr(velocity_rate)} m/s²")
print(f"v(2 s) = {fr(final_velocity)} m/s ; d = {fr(distance)} m")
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

**Données.** Un chariot de masse $m$ roule à la vitesse $v_0$. Une force de freinage constante, de valeur $F$, s'oppose au mouvement.

**On cherche.** $\Delta v / \Delta t$, la durée $t_f$ du freinage et la distance d'arrêt $d$.

**Raisonnement.** Démonstration directe : la deuxième loi, projetée sur l'axe du mouvement, donne la variation de vitesse ; la vitesse est alors une fonction affine du temps.

:::: calcul De la force de freinage à la distance d'arrêt
- [3] On oriente l'axe dans le sens du mouvement ; la force de freinage vaut $-F$ sur cet axe :

  $$\frac{\Delta v}{\Delta t} = -\frac{F}{m}$$

- [3] La vitesse part de $v_0$ et perd $F / m$ chaque seconde :

  $$v(t) = v_0 - \frac{F}{m}\,t$$

- [4] Le chariot s'arrête quand $v(t) = 0$. On ajoute $(F / m)\,t$ aux deux membres, puis on divise par $F / m$ :

  $$t_f = \frac{m\,v_0}{F}$$

- [4] La distance est l'aire du triangle sous la droite $v(t)$, de base $t_f$ et de hauteur $v_0$ :

  $$d = \frac{1}{2}\,t_f\,v_0 = \frac{m\,v_0^2}{2\,F}$$

- [1] On remplace :

  $$t_f = \frac{250 \times 2}{125} = 4 \text{ s} \qquad d = \frac{250 \times 2^2}{2 \times 125} = 4 \text{ m}$$

::::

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
- **Interprétation.** Avec deux fois plus de masse et la même force de freinage, la pente serait deux fois plus faible et la distance d'arrêt doublerait.

## Exercice 5 — Une charge tenue par un câble et une barre

**Difficulté : 4/5**

**Énoncé.** Une charge de 80 kg est suspendue au bout d'une barre horizontale articulée au mur. Un câble relie ce bout de barre au mur, plus haut, et fait un angle de 35° avec l'horizontale. On néglige le poids de la barre et celui du câble. Le câble supporte au plus 1 500 N.

On étudie le point d'attache, en équilibre sous trois forces :

- le poids $\vec{P}$ de la charge, vers le bas ;
- la tension $\vec{T}$ du câble, dirigée vers le mur et vers le haut ;
- la poussée $\vec{N}$ de la barre, horizontale, qui écarte le point du mur.

1. Écrire l'équilibre sur l'axe vertical et calculer $T$.
2. Écrire l'équilibre sur l'axe horizontal et calculer $N$.
3. On manque de hauteur : on voudrait fixer le câble plus bas sur le mur, à 25° de l'horizontale. Est-ce possible ? Quel angle minimal faut-il garder, au dixième de degré ?

**Solution**

1. **Vertical.** $P = 80 \times 9{,}81 = 784{,}8$ N. Seule la tension a une composante verticale vers le haut : $T \sin 35° = P$, d'où $T \approx 1\,368{,}3$ N.
2. **Horizontal.** La poussée de la barre compense la composante horizontale de la tension : $N = T \cos 35° \approx 1\,120{,}8$ N.
3. **Angle.** À 25°, $T = 784{,}8 / \sin 25° \approx 1\,857{,}0$ N, au-delà des 1 500 N : c'est impossible. Il faut $\sin \theta \geq 784{,}8 / 1\,500 = 0{,}5232$. La calculatrice donne 31,547° : on arrondit vers le haut, soit 31,6° au moins.

::: demonstration

**Données.** Une charge de poids $P$, un câble qui fait l'angle $\theta$ avec l'horizontale et qui supporte au plus la tension $T_{\max}$.

**On cherche.** $T$, $N$, puis l'angle minimal du câble.

**Raisonnement.** Démonstration directe : le point d'attache est en équilibre, donc la somme des forces est nulle sur chacun des deux axes.

**Étape 1, les coordonnées.** Avec $x$ horizontal, dirigé du mur vers le bout de la barre, et $y$ vers le haut :

$$\vec{T} \begin{pmatrix} -T\cos\theta \\ T\sin\theta \end{pmatrix} \qquad \vec{N} \begin{pmatrix} N \\ 0 \end{pmatrix} \qquad \vec{P} \begin{pmatrix} 0 \\ -P \end{pmatrix}$$

**Étape 2, les deux équations.**

:::: calcul Tension, poussée et angle minimal
- [3] La somme des ordonnées est nulle, $T\sin\theta - P = 0$. On isole $T$ :

  $$T = \frac{P}{\sin\theta}$$

- [3] La somme des abscisses est nulle, $N - T\cos\theta = 0$. On isole $N$, puis on remplace $T$ :

  $$N = T\cos\theta = \frac{P}{\tan\theta}$$

- [4] La tension ne doit pas dépasser $T_{\max}$. Le sinus est positif, on peut donc multiplier par $\sin\theta$ et diviser par $T_{\max}$ sans changer le sens de l'inégalité :

  $$\sin\theta \geq \frac{P}{T_{\max}}$$

- [4] De 0° à 90°, le sinus augmente avec l'angle : il existe donc un angle minimal.
- [2] À 35°, on remplace :

  $$T = \frac{784{,}8}{\sin 35°} \approx 1\,368{,}3 \text{ N} \qquad N = \frac{784{,}8}{\tan 35°} \approx 1\,120{,}8 \text{ N}$$

- [1] Pour l'angle minimal :

  $$\sin\theta \geq \frac{784{,}8}{1\,500} = 0{,}5232 \qquad \theta \geq 31{,}6°$$

::::

**Conclusion.** À 35°, le câble porte environ 1 368,3 N et la barre pousse avec environ 1 120,8 N. L'angle doit rester au moins égal à 31,6°.

:::

```python run
from math import asin, ceil, cos, degrees, radians, sin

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
lower_tension = weight / sin(radians(LOWER_ANGLE_DEG))
print(f"à {LOWER_ANGLE_DEG}° : T = {fr(lower_tension)} N")
exact_angle = degrees(asin(weight / CABLE_LIMIT_N))
safe_angle = ceil(exact_angle * 10) / 10      # rounded up: safe side
print(f"angle minimal : {fr(safe_angle)}°")
```

![Exercice 5 : charge de 80 kg au bout d'une barre horizontale articulée au mur, retenue par un câble à 35° de l'horizontale ; P = 784,8 N, tension T ≈ 1 368,3 N, poussée de la barre N ≈ 1 120,8 N ; le câble ne doit pas descendre sous 31,6°](img/nwt-potence.svg)

**Sur le schéma.**

- **Flèche orange.** La tension du câble, avec ses deux composantes en pointillés.
- **Flèche bleue.** La poussée de la barre, aussi longue que la composante horizontale de $T$.
- **Flèche violette.** Le poids, aussi long que la composante verticale de $T$.
- **Interprétation.** Plus le câble est couché, plus sa composante verticale est faible pour une même tension : il doit tirer plus fort pour porter la même charge.

## Exercice 6 — L'effort de coupe et la butée

**Difficulté : 4/5**

Une pièce de 8 kg est usinée sur la table d'une fraiseuse : un outil tournant, la fraise, enlève la matière. Une bride appuie la pièce sur la table avec 400 N.

La fraise exerce sur la pièce un effort de coupe, de composantes 600 N vers la droite et 200 N vers le bas. Une **butée**, un arrêt fixé à la table, retient la pièce à droite. On néglige les frottements et on ne cherche pas si la pièce peut basculer : cette question demande les moments, vus au BUT.

![Pièce de 8 kg bridée sur la table de la fraiseuse ; la bride appuie avec 400 N, la butée est à droite, la fraise avance de gauche à droite](img/nwt-montage.svg)

1. Faire la liste des forces qui s'exercent sur la pièce.
2. Écrire l'équilibre horizontal et calculer l'effort sur la butée.
3. Écrire l'équilibre vertical et calculer la réaction de la table.
4. Que deviendrait la pièce sans la butée ?

**Solution**

1. **Inventaire.** La pièce reçoit cinq forces :

   - le poids, $P = 8 \times 9{,}81 = 78{,}48 \approx 78{,}5$ N, vers le bas ;
   - la bride, 400 N, vers le bas ;
   - l'effort de coupe, une seule force, de composantes 600 N vers la droite et 200 N vers le bas ;
   - l'action $\vec{B}$ de la butée, horizontale, vers la gauche ;
   - la réaction $\vec{R}$ de la table, verticale, vers le haut.

2. **Horizontal.** La butée compense l'effort de coupe, $B - 600 = 0$ :

   $$B = 600 \text{ N}$$

   D'après le principe des actions réciproques, la pièce pousse la butée avec 600 N vers la droite : c'est l'effort que la butée et ses vis doivent supporter.

3. **Vertical.** La table porte tout ce qui appuie vers le bas :

   $$R = 78{,}48 + 400 + 200 = 678{,}48 \approx 678{,}5 \text{ N}$$

4. **Sans butée.** Rien ne compenserait les 600 N horizontaux : d'après la deuxième loi, la pièce partirait vers la droite.
   - En pratique, le frottement sous la bride et sur la table peut la retenir, ou non : le cours de [Terminale](frottement-adherence.md) permet de le calculer.
   - Avec une butée en face de l'effort de coupe, on n'a pas besoin de compter sur ce frottement.

::: demonstration

**Données.** Une pièce de masse $m$ reçoit la force $S$ de la bride, vers le bas. L'effort de coupe a pour composantes $F_x$ vers la droite et $F_y$ vers le bas.

**On cherche.** L'action $B$ de la butée et la réaction $R$ de la table.

**Raisonnement.** Démonstration directe : pendant la coupe, la pièce est immobile ou avance avec la table à vitesse constante. Dans les deux cas, son vecteur vitesse ne varie pas : elle est en équilibre.

**Étape 1, les coordonnées.** Avec $x$ vers la droite et $y$ vers le haut :

- poids $(0 \,;\, -m\,g)$ et bride $(0 \,;\, -S)$ ;
- effort de coupe $(F_x \,;\, -F_y)$ ;
- butée $(-B \,;\, 0)$ et table $(0 \,;\, R)$.

**Étape 2, équilibre sur $x$.** $F_x - B = 0$. On ajoute $B$ aux deux membres :

$$B = F_x$$

**Étape 3, équilibre sur $y$.** $R - m \, g - S - F_y = 0$. On ajoute $m \, g$, $S$ et $F_y$ aux deux membres :

$$R = m \, g + S + F_y$$

**Étape 4, actions réciproques.** La force de la pièce sur la butée est l'opposée de celle de la butée sur la pièce :

$$\vec{F}_{\text{pièce/butée}} = -\vec{F}_{\text{butée/pièce}}$$

**Étape 5, application numérique.** On remplace une seule fois : $B = 600$ N, puis

$$R = 8 \times 9{,}81 + 400 + 200 = 678{,}48 \text{ N} \approx 678{,}5 \text{ N}$$

**Conclusion.** La butée retient la pièce avec 600 N ; la pièce pousse la butée avec 600 N vers la droite ; la table porte $R \approx 678{,}5$ N.

:::

```python run
MASS = 8                 # m, in kg
GRAVITY = 9.81           # g, in N/kg
CLAMP_FORCE = 400        # S, downwards, in N
CUTTING_FORCE_X = 600    # F_x, to the right, in N
CUTTING_FORCE_Y = 200    # F_y, downwards, in N


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


weight = MASS * GRAVITY                                    # P = m g
stop_force = CUTTING_FORCE_X                               # B = F_x
table_reaction = weight + CLAMP_FORCE + CUTTING_FORCE_Y    # R = mg + S + F_y
print(f"butée : B = {fr(stop_force)} N vers la gauche")
print(f"table : R = {fr(table_reaction)} N vers le haut")
```

![La pièce isolée et ses cinq forces (l'effort de coupe tracé par ses deux composantes) à l'échelle 1 cm pour 100 N : effort de coupe 600 N et 200 N, bride 400 N, poids ≈ 78,5 N, butée 600 N, réaction de la table ≈ 678,5 N](img/nwt-graphe-ex3.svg)

**Sur le schéma.**

- **Horizontale.** La flèche violette de l'effort de coupe et la flèche rouge de la butée ont la même longueur, 600 N.
- **Verticale.** La flèche verte de la table, $R \approx 678{,}5$ N, est aussi longue que les trois flèches vers le bas mises bout à bout : $400 + 200 + 78{,}48 = 678{,}48$ N.
- **Interprétation.** Le poids est la plus petite des forces : ce sont surtout l'effort de coupe et la bride qui chargent les appuis.

## Exercice 7 — Régler le démarrage d'un vérin sur une rampe (exercice pivot : choisir la durée d'accélération)

**Difficulté : 5/5**

**Énoncé.** Un vérin électrique pousse un chariot de 120 kg le long d'une rampe inclinée de 15°, parallèlement à la rampe. Il part de l'arrêt et sa vitesse augmente régulièrement jusqu'à 0,6 m/s, pendant une durée de démarrage $t_a$ réglable. Il monte ensuite à vitesse constante. On néglige les frottements. Le vérin pousse au plus 350 N.

![Exercice 7 : chariot de 120 kg poussé par un vérin parallèle à une rampe inclinée de 15° ; poids P = 1 177,2 N, réaction R perpendiculaire à la rampe, poussée F du vérin le long de la rampe ; vérin limité à 350 N](img/nwt-verin.svg)

**Rappel.** [Le produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md) donne la projection d'un vecteur sur un axe de vecteur unitaire $\vec{u}$ : $\vec{P} \cdot \vec{u} = P \cos\beta$, où $\beta$ (lettre grecque « bêta ») est l'angle entre les deux vecteurs.

**Rappel.** [La fonction inverse](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) $x \mapsto 1/x$ décroît sur $]0 \,; +\infty[$ : doubler $x$ divise le résultat par 2.

1. Calculer la poussée nécessaire pendant la montée à vitesse constante, et la réaction de la rampe.
2. Calculer la poussée nécessaire pendant un démarrage de 1,5 s. Le vérin convient-il ?
3. Exprimer la poussée de démarrage en fonction de $t_a$, puis trouver la durée minimale de démarrage, au dixième de seconde.

**Solution**

1. **Vitesse constante.** $P = 120 \times 9{,}81 = 1\,177{,}2$ N. Le long de la rampe, la poussée compense $P \sin 15° \approx 304{,}7$ N ; perpendiculairement, $R = P \cos 15° \approx 1\,137{,}1$ N.
2. **Démarrage en 1,5 s.** $\Delta v / \Delta t = 0{,}6 / 1{,}5 = 0{,}4$ m/s². La deuxième loi donne $F = 304{,}7 + 120 \times 0{,}4 \approx 352{,}7$ N, au-dessus de 350 N : le vérin ne suffit pas.
3. **Durée minimale.** $F(t_a) \approx 304{,}7 + 72 / t_a$. La condition $F \leq 350$ donne $t_a \geq 72 / 45{,}3 \approx 1{,}59$ s, arrondi vers le haut à 1,6 s. Avec un réglage de 2 s, $F \approx 340{,}7$ N.

**Décision : garder le vérin de 350 N et régler son démarrage sur 2 s, qui laisse environ 9,3 N de réserve.**

Cette réserve est mince, moins de 3 % de la limite : avant de valider, il faut mesurer le frottement réel, négligé ici.

::: demonstration

**Données.** Un chariot de masse $m$ et de poids $P$ sur une rampe d'angle $\alpha$ ; vitesse finale $v_f$ atteinte en une durée $t_a$ ; poussée maximale $F_{\max}$ du vérin.

**On cherche.** La poussée à vitesse constante, la poussée de démarrage selon $t_a$ et la durée minimale.

**Raisonnement.** Démonstration directe : on projette la deuxième loi sur l'axe $\vec{u}$ de la rampe, dirigé vers le haut de la pente, et sur l'axe perpendiculaire.

**Étape 1, les projections du poids.** L'angle entre $\vec{P}$ et $\vec{u}$ vaut $\beta = 90° + \alpha$, et $\cos(90° + \alpha) = -\sin\alpha$ :

$$\vec{P} \cdot \vec{u} = -P \sin\alpha$$

Sur l'axe perpendiculaire, la vitesse ne varie pas : la réaction compense la projection du poids, $R = P \cos\alpha$.

**Étape 2, la vitesse constante.** Les forces se compensent aussi le long de la rampe : $F = P \sin\alpha$.

**Étape 3, le démarrage.**

:::: calcul La poussée selon la durée, puis la durée minimale
- [3] Le long de la rampe, la deuxième loi s'écrit, avec $\Delta v / \Delta t = v_f / t_a$ :

  $$F - P\sin\alpha = m\,\frac{v_f}{t_a}$$

- [2] On ajoute $P\sin\alpha$ aux deux membres :

  $$F(t_a) = P\sin\alpha + \frac{m\,v_f}{t_a}$$

- [4] La poussée ne doit pas dépasser $F_{\max}$. On retranche $P\sin\alpha$ :

  $$\frac{m\,v_f}{t_a} \leq F_{\max} - P\sin\alpha$$

- [4] La durée $t_a$ et le membre de droite sont positifs. On multiplie par $t_a$, puis on divise par ce membre, sans changer le sens de l'inégalité :

  $$t_a \geq \frac{m\,v_f}{F_{\max} - P\sin\alpha}$$

- [2] On remplace : $m\,v_f = 120 \times 0{,}6 = 72$ et $P \sin 15° \approx 304{,}7$ N, donc $F(1{,}5) \approx 304{,}7 + 48 = 352{,}7$ N.
- [1] La durée minimale vaut :

  $$t_a \geq \frac{72}{350 - 304{,}7} \approx 1{,}59 \text{ s}$$

::::

**Conclusion.** Il faut au moins 1,6 s de démarrage ; à 2 s, la poussée vaut environ 340,7 N.

:::

```python run
from math import ceil, cos, radians, sin

MASS_KG = 120
GRAVITY = 9.81           # N/kg
SLOPE_DEG = 15
FINAL_SPEED = 0.6        # m/s
JACK_LIMIT_N = 350
START_TIMES_S = (1.5, 2)


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


weight = MASS_KG * GRAVITY
along = weight * sin(radians(SLOPE_DEG))
reaction = weight * cos(radians(SLOPE_DEG))
print(f"vitesse constante : F = {fr(along)} N, R = {fr(reaction)} N")
for start_time in START_TIMES_S:
    push = along + MASS_KG * FINAL_SPEED / start_time
    margin = JACK_LIMIT_N - push
    print(f"démarrage en {fr(start_time)} s : F = {fr(push)} N, "
          f"réserve {fr(margin)} N")
shortest = MASS_KG * FINAL_SPEED / (JACK_LIMIT_N - along)
print(f"durée minimale : {fr(ceil(shortest * 10) / 10)} s")
```

![Exercice 7 : poussée de démarrage du vérin selon la durée d'accélération, F = 304,7 + 72 / ta ; la courbe descend vers 304,7 N ; elle passe à 352,7 N pour 1,5 s, au-dessus de la limite 350 N, et à 340,7 N pour 2 s ; la durée minimale est 1,6 s](img/nwt-verin-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** C'est la poussée de démarrage $F(t_a) \approx 304{,}7 + 72 / t_a$, une fonction inverse décalée.
- **Tirets rouges.** La limite du vérin, 350 N ; la courbe la croise vers 1,6 s.
- **Tirets gris.** La poussée à vitesse constante, 304,7 N, que la courbe approche sans l'atteindre.
- **Points.** Le réglage de 1,5 s (rouge) dépasse la limite ; celui de 2 s (vert) reste en dessous.
- **Interprétation.** Un démarrage plus long coûte un peu de temps mais demande une poussée plus faible. La pente fixe la plus grande part de l'effort.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un chariot de 50 kg est poussé par une force horizontale de 100 N. Les frottements sont négligés. De combien sa vitesse augmente-t-elle chaque seconde ?
2. Une force de 200 N fait un angle de 60° avec l'axe $x$. Calculez sa projection $F_x$.
3. Une pièce de poids 100 N est posée sur une pente de 30°, sans frottement. Quelle force, parallèle à la pente, la retient ?
4. Léa affirme : « Une caisse est posée sur une table. Son poids et la poussée de la table sont deux actions réciproques. » Vrai ou faux ? Justifiez par une phrase.
5. Cette question vient du cours de Seconde. Vous tirez une caisse avec 80 N, en ligne droite, à vitesse constante, sur un sol horizontal. Quelle est la valeur du frottement ?

**Solution**

1. **2 m/s chaque seconde.** On divise la force par la masse : 100 sur 50. À revoir : [La deuxième loi de Newton](#la-deuxieme-loi-de-newton).
2. **100 N.** Le cosinus de 60° vaut 0,5, et la moitié de 200 est 100. À revoir : [L'équilibre projeté sur deux axes](#l-equilibre-projete-sur-deux-axes).
3. **50 N.** Le long de la pente, on prend le sinus : celui de 30° vaut 0,5. À revoir : [Résoudre un équilibre](#resoudre-un-equilibre-projeter-sur-deux-axes).
4. **Faux : ces deux forces s'exercent sur la caisse, elles se compensent.** La réciproque de la poussée de la table est la force de la caisse sur la table. À revoir : [Le principe des actions réciproques](#le-principe-des-actions-reciproques).
5. **80 N.** Le vecteur vitesse est constant, donc les forces horizontales se compensent, si vous tirez à l'horizontale. À revoir : [principe d'inertie et schéma des forces](principe-inertie-forces.md).

## L'essentiel

- Première loi : si les forces se compensent, le vecteur vitesse ne varie pas. L'objet est en équilibre.
- Deuxième loi : sinon, la somme des forces fait varier le vecteur vitesse, dans son sens, et d'autant moins que la masse est grande.
  - $\boldsymbol{\sum \vec{F} \approx m\,\dfrac{\Delta\vec{v}}{\Delta t}}$
- Troisième loi : deux actions réciproques ont la même valeur et des sens opposés, mais s'exercent sur deux objets différents.
  - $\boldsymbol{\vec{F}_{A/B} = -\,\vec{F}_{B/A}}$
- Équilibre dans le plan : on projette chaque force sur deux axes et on écrit deux équations.
  - $\boldsymbol{\sum F_x = 0}$
  - $\boldsymbol{\sum F_y = 0}$
- Sur une pente d'angle $\alpha$, le poids tire avec $P\sin\alpha$ le long de la pente et appuie avec $P\cos\alpha$ contre la pente.
- Image mentale : le tir à la corde. Si les deux équipes tirent autant, rien ne change ; sinon, la corde accélère du côté du plus fort.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer une variation de vitesse | $\Delta v / \Delta t = \sum F / m$, en ligne droite | Les formules |
| Projeter une force | $F_x = F \cos\theta$, $F_y = F \sin\theta$, avec $\theta$ mesuré depuis l'axe $x$ | Les formules |
| Résoudre un équilibre dans le plan | $\sum F_x = 0$, $\sum F_y = 0$ | Les formules |
| Étudier une pièce sur une pente | axes le long et perpendiculaire à la pente ; $P\sin\alpha$ et $P\cos\alpha$ | Exemple travaillé |
| Distinguer forces compensées et actions réciproques | même objet : elles peuvent se compenser ; deux objets : réciproques | Exercice 1 |
| Calculer la tension de deux élingues symétriques | $T = P / (2\cos\theta)$, avec $\theta$ mesuré depuis la verticale | Exercice 2 |
| Trouver une vitesse et une distance, départ arrêté | $v = (F / m) \times t$, distance = aire sous $v(t)$ | Exercice 3 |
| Calculer un temps et une distance de freinage | $\Delta v / \Delta t = -F / m$, distance = aire sous $v(t)$ | Exercice 4 |
| Résoudre un câble et une barre horizontale | $T = P / \sin\theta$, $N = T\cos\theta$, avec $\theta$ mesuré depuis l'horizontale | Exercice 5 |
| Calculer l'effort sur une butée | équilibre horizontal, puis actions réciproques | Exercice 6 |
| Régler un démarrage sur une pente | $F = P\sin\alpha + m\,\Delta v / \Delta t$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [R. Gruetter, *Phys I SV 2013, leçon 4 : Dynamique du mouvement rectiligne*, École polytechnique fédérale de Lausanne](https://documents.epfl.ch/users/g/gr/gruetter/www/course/Le%C3%A7on_04.pdf) : preuves « Vitesse et distance sous une force constante », « Le poids sur une pente » et « Deux chariots poussés ensemble ».
- [T. Pardoen, *LEPL1201, cours 2 : Lois de Newton*, université catholique de Louvain, 2024-2025](https://perso.uclouvain.be/vincent.legat/documents/epl1201/epl1201-cours2-dynamique.pdf) : preuve « Une équation par axe » et énoncé des trois lois.
- [Ministère de l'Éducation nationale, *Programme de physique-chimie de première générale*, enseignement de spécialité](https://eduscol.education.gouv.fr/sites/default/files/document/spe635annexe1063432pdf-82266.pdf) : la relation approchée entre la variation du vecteur vitesse et la somme des forces.

## Vidéos et liens

- [Vidéo — Eric Menonville : relation entre variation du vecteur vitesse et somme des forces, Première](https://www.youtube.com/watch?v=EBj9mvWHy10)
- [Vidéo — Eric Menonville : utiliser la relation approchée de la deuxième loi de Newton, Première](https://www.youtube.com/watch?v=Q7T933DaQsE)
- [Vidéos : les trois lois de Newton (YouTube)](https://www.youtube.com/results?search_query=trois+lois+de+Newton+premi%C3%A8re+physique)
- [Vidéos : équilibre d'un solide, projection sur deux axes (YouTube)](https://www.youtube.com/results?search_query=%C3%A9quilibre+solide+projection+axes+plan+inclin%C3%A9)
- [Vidéos : principe des actions réciproques (YouTube)](https://www.youtube.com/results?search_query=principe+des+actions+r%C3%A9ciproques+troisi%C3%A8me+loi+de+Newton)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
