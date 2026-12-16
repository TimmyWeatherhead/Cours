---
id: Timmy-RDM-BAS-HMOD-001
titre: Hypothèses de la RDM et modèle poutre
niveau: avance
classe: BAC+1
tags: [but-gmp, R2.02, poutre, hypothèses, Saint-Venant, Navier-Bernoulli, élasticité]
ordre: 1
resume: La statique suppose les pièces indéformables ; la résistance des matériaux les laisse se déformer, pour savoir si elles cassent ou fléchissent trop. On réduit une pièce longue à sa ligne moyenne, on pose les hypothèses (matériau élastique, petites déformations, Navier-Bernoulli, Saint-Venant), on modélise charges et liaisons, puis on applique le PFS.
---

> **Fil rouge 1 (bases de la RDM)** · **Vient de** : [statique du solide](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md) (liaisons, PFS) · outil maths : [torseurs et statique](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) · **Sert à** : [torseur de cohésion](torseur-cohesion.md), [traction et compression](traction-compression.md) (Saint-Venant), toute la RDM

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.02 « Dimensionnement des structures » (hypothèses de la résistance des matériaux, modèle poutre, modélisation des charges et des liaisons) ; repère : fiche F112 « RDM » du PPN du DUT GMP 2010

# Ce que la notion représente

## De la statique à la résistance des matériaux

En statique, vous avez traité chaque pièce comme un **solide indéformable** : le PFS donne les actions dans les liaisons, et la pièce ne change pas de forme.

Une potence peut pourtant être en équilibre et **casser**, ou plier tellement que le palan devient inutilisable. La statique ne voit ni l'un ni l'autre.

La **résistance des matériaux** (RDM) étudie le **solide déformable**. Elle répond à deux questions : la pièce **résiste**-t-elle (pas de rupture, pas de déformation permanente) ? Est-elle assez **rigide** (sa déformation reste-t-elle acceptable) ?

::: facile
En statique, la pièce garde toujours sa forme.
Une vraie pièce se déforme un peu.
Elle peut casser ou trop plier.
La résistance des matériaux (RDM) vérifie 2 choses.
La pièce résiste.
La pièce reste assez rigide.
:::

## Ce qu'est une poutre

Une **poutre** est un solide dont une dimension, la longueur, est grande devant les deux autres. On la décrit avec trois mots :

- la **section droite** est la coupe de la pièce perpendiculaire à sa longueur ;
- $G$ est le **centre de gravité** de la section droite ;
- la **ligne moyenne** est la ligne qui relie les centres de gravité $G$ de toutes les sections droites.

Le repère est $(G, \vec{x}, \vec{y}, \vec{z})$ : $\vec{x}$ le long de la ligne moyenne, $\vec{y}$ vers le haut dans le plan des charges, $\vec{z}$ vers vous.

![Une poutre : longueur L, section droite de plus grande dimension h, centre de gravité G, ligne moyenne qui relie les centres de gravité ; repère x le long de la ligne moyenne, y vers le haut, z vers le lecteur](img/hyp-poutre.svg)

**Sur le schéma.**

- **Ligne rouge.** C'est la ligne moyenne : la poutre entière se dessine comme ce trait.
- **Trait violet.** C'est une section droite, de centre $G$ ; à droite, on la voit de face.
- **Cote h.** C'est la plus grande dimension de la section.
- **Interprétation.** On parle de poutre quand $L$ vaut au moins 5 à 10 fois $h$ ; c'est un ordre de grandeur usuel, pas une loi.

::: facile
Une poutre est une pièce longue et fine.
On la coupe en travers : c'est la **section droite**.
Le centre de la section s'appelle $G$.
La **ligne moyenne** relie tous les points $G$.
On dessine la poutre par sa ligne moyenne.
:::

## Les hypothèses du modèle

Pour calculer simplement, la RDM pose des hypothèses. On les vérifie avant chaque calcul.

- **Matériau.** Il est **continu** (pas de vide ni de fissure), **homogène** (le même partout), **isotrope** (les mêmes propriétés dans toutes les directions) et **élastique linéaire** (déformation proportionnelle à l'effort, retour à la forme initiale au déchargement).
- **Petites déformations.** Les déplacements sont petits devant les dimensions : on écrit l'équilibre sur la forme **non déformée**.
- **Navier-Bernoulli.** Une section droite plane reste plane et perpendiculaire à la ligne moyenne après déformation.
- **Saint-Venant.** Loin des points où l'on applique les charges, leur effet ne dépend que de leur torseur, c'est-à-dire de leur résultante et de leur moment, et non de la façon dont on les applique.

![Hypothèse de Navier-Bernoulli : avant chargement, sections droites planes et perpendiculaires à la ligne moyenne ; après flexion, elles restent planes et perpendiculaires à la ligne moyenne courbée](img/hyp-navier.svg)

**Sur le schéma.**

- **Panneau de gauche.** Avant chargement, les sections droites (en violet) sont planes et perpendiculaires à la ligne moyenne.
- **Panneau de droite.** Après flexion, la ligne moyenne se courbe ; les sections tournent mais restent des segments droits, perpendiculaires à elle.
- **Interprétation.** Ces sections planes permettront de calculer les contraintes dans toute la section à partir de quelques nombres.

![Principe de Saint-Venant sur une barre tendue de hauteur h : efforts perturbés sur environ h près des extrémités, où F est appliquée en un point ; efforts uniformes loin des extrémités](img/hyp-saint-venant.svg)

**Sur le schéma.**

- **Zones orange.** Près des extrémités, sur une longueur d'environ $h$, les efforts intérieurs dépendent de la façon dont on tire.
- **Milieu.** Loin des bouts, les efforts sont uniformes : ils ne dépendent que de la résultante $F$.
- **Interprétation.** Les formules de la RDM sont justes dans la zone du milieu, pas tout près d'une charge ou d'un appui.

::: facile
Le matériau est le même partout.
Il revient à sa forme quand on enlève la charge.
Les déformations sont petites.
Une section plane reste plane.
Loin des charges, seule compte leur somme.
:::

## La démarche de la RDM

Chaque calcul de RDM suit le même chemin, du montage réel jusqu'à la décision.

```mermaid
flowchart TB
    A["Pièce réelle"] --> B["Modéliser :<br/>poutre, charges,<br/>liaisons"]
    B --> C["Statique :<br/>PFS, réactions"]
    C --> D["Torseur de<br/>cohésion"]
    D --> E["Contraintes et<br/>déformations"]
    E --> F["Vérifier résistance<br/>et rigidité"]
```

Ce cours couvre les deux premières cases : modéliser, puis calculer les réactions. Le [torseur de cohésion](torseur-cohesion.md) ouvre la suite.

> **À retenir** : la RDM remplace une pièce longue par sa **ligne moyenne**, sous des hypothèses précises (matériau élastique, petites déformations, sections planes, Saint-Venant), puis applique la statique **avant** de regarder ce qui se passe à l'intérieur.

::: facile
On dessine un modèle de la pièce.
On calcule les réactions avec le principe fondamental de la statique (PFS).
On regarde l'intérieur de la poutre.
On calcule les contraintes.
On vérifie que la pièce tient.
:::

# Les formules

## Le critère de la poutre

Une pièce se modélise comme une poutre quand sa longueur $L$ est grande devant $h$, la plus grande dimension de sa section droite. Le critère usuel est :

$$\frac{L}{h} \geq 10$$

**Ce que cela représente.**

- **Données.** La poutre de pont roulant de l'atelier : $L = 6\,000$ mm, profilé IPE 300, donc $h = 300$ mm.
- **Méthode.** On divise la longueur par la plus grande dimension de la section, toutes deux en mm :

  $$\frac{L}{h} = \frac{6\,000}{300}$$

- **Résultat.** $L/h = 20$, et $20 \geq 10$.
- **Interprétation.** C'est une poutre. Entre 5 et 10, le modèle reste utilisable mais approché ; sous 5, la pièce est trop trapue.

## Les petites déformations

La **flèche** $f$ est le déplacement vertical d'un point de la ligne moyenne. Attention au double sens : sur la potence, « la flèche » est aussi le nom du bras horizontal ; $f$ désigne toujours le déplacement. L'hypothèse des petites déformations s'écrit :

$$\frac{f}{L} \ll 1$$

**Ce que cela représente.**

- **Données.** Le bras de la potence, $L = 2\,000$ mm, fléchit de $f = 6$ mm en bout sous $F = 4\,905$ N.
- **Méthode.** On compare la flèche à la longueur, toutes deux en mm :

  $$\frac{f}{L} = \frac{6}{2\,000}$$

- **Résultat.** $f/L = 0{,}003$, soit 3 ‰, très petit devant 1.
- **Interprétation.** On peut écrire le moment de $F$ avec le bras de levier $L$ de la forme non déformée ; l'exercice 3 chiffre l'erreur.

![Petites déformations : la flèche de 2 000 mm fléchit de f = 6 mm sous F = 4 905 N (déformée exagérée 15 fois) ; on écrit l'équilibre sur la forme non déformée, bras de levier L = 2 000 mm](img/hyp-petites-def.svg)

## La charge répartie et sa résultante

Une **charge répartie** $q$ s'exprime en N/m : c'est la force portée par chaque mètre de poutre, comme le poids propre. Pour le PFS, une charge uniforme sur une longueur $\ell$ équivaut à sa résultante :

$$Q = q \, \ell$$

**Ce que cela représente.**

- **Données.** Le poids propre de l'IPE 300 : $q = 414$ N/m, sur $\ell = 6$ m.
- **Méthode.** On multiplie la charge par mètre par la longueur chargée : $Q = q\,\ell = 414 \times 6$.
- **Résultat.** $Q = 2\,484$ N, appliquée au milieu de la longueur chargée, à 3 m.
- **Interprétation.** La résultante sert au PFS de toute la poutre ; elle ne remplace pas la charge répartie à l'intérieur.

![Charge ponctuelle F appliquée en un point ; charge répartie q = 414 N/m sur 6 m, équivalente pour la statique à Q = q ℓ = 2 484 N au milieu](img/hyp-charges.svg)

## La zone de Saint-Venant

Près d'un point d'application de charge ou d'un appui, les formules de la RDM sont fausses. La longueur $d$ de cette zone perturbée vaut environ :

$$d \approx h$$

**Ce que cela représente.**

- **Données.** L'IPE 300 du pont roulant, $h = 300$ mm.
- **Méthode.** La zone perturbée s'étend de part et d'autre de chaque charge et de chaque appui : $d \approx h = 300$ mm.
- **Résultat.** Autour de chaque appui et du palan, $d \approx 0{,}3$ m.
- **Interprétation.** Ces zones demandent un calcul local (pression de contact, ou calcul par éléments finis, vu plus tard), pas les formules de poutre.

## Les liaisons et le PFS en plan

Une liaison est modélisée par ses inconnues : appui simple, une force $Y$ ; articulation, $X$ et $Y$ ; encastrement, $X$, $Y$ et un moment $M$. Le PFS en plan donne trois équations :

$$\sum F_x = 0 \qquad \sum F_y = 0 \qquad \sum M_O = 0$$

**Ce que cela représente.**

- **Données.** Une poutre posée sur une articulation et un appui simple : 3 inconnues, $X_A$, $Y_A$, $Y_B$.
- **Méthode.** On compte les inconnues de liaison : $n_i = 2 + 1 = 3$, à comparer aux 3 équations du PFS.
- **Résultat.** Nombre d'inconnues $n_i = 3$ et d'équations $n_e = 3$, donc $n_i - n_e = 0$ : la poutre est isostatique, le PFS suffit.
- **Interprétation.** Une poutre encastrée à un bout (potence) a aussi 3 inconnues, $X$, $Y$, $M$ : même conclusion.

![Les trois liaisons d'une poutre en plan : appui simple (Y), articulation (X, Y), encastrement (X, Y, M)](img/hyp-liaisons.svg)

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $L$ | longueur de la poutre (mm ou m) | flèche de la potence, 2 m |
| $h$ | plus grande dimension de la section droite (mm) | IPE 300 : 300 mm |
| $G$ | centre de gravité de la section droite | point de la ligne moyenne |
| $f$ | flèche : déplacement vertical d'un point (mm) | 6 mm en bout de potence |
| $q$ | charge répartie (N/m) | poids propre : 414 N/m |
| $Q = q\,\ell$ | résultante d'une charge répartie (N) | 2 484 N sur 6 m |
| $d \approx h$ | longueur de la zone de Saint-Venant | 0,3 m autour d'un appui |
| $X$, $Y$, $M$ | inconnues de liaison (N, N, N·m) | encastrement de la potence |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Statique du solide :<br/>liaisons, PFS"] --> H["Hypothèses RDM<br/>et modèle poutre"]
    T["Torseurs<br/>(maths)"] --> H
    H --> C["Torseur de<br/>cohésion"]
    C --> R["Traction, cisaillement,<br/>torsion, flexion"]
```

Ce cours ouvre la résistance des matériaux. Il reprend deux outils :

- la [statique du solide](../../physique/fil-1-forces-equilibre/statique-solide-liaisons.md) donne les liaisons et le PFS ;
- les [torseurs](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) donnent le moment d'une force et son transport d'un point à un autre.

La suite, le [torseur de cohésion](torseur-cohesion.md), coupe la poutre pour voir les efforts **à l'intérieur**. Toutes les sollicitations (traction, cisaillement, torsion, flexion) en découlent.

# Exemple travaillé

**Modéliser la potence de levage de l'atelier, puis calculer l'action du sol sur son pied. Le poteau mesure 3 m, la flèche 2 m ; le palan, au bout de la flèche, porte 500 kg. On néglige le poids propre de la potence.**

**Étape 1, le montage réel.** On regarde la pièce telle qu'elle est.

![La potence de levage : poteau de 3 m encastré dans le sol, flèche horizontale de 2 m, palan au bout qui porte 500 kg, soit F = 4 905 N](img/hyp-potence.svg)

La charge pèse, avec $g = 9{,}81$ m/s² :

$$F = m\,g = 500 \times 9{,}81 = 4\,905 \text{ N}$$

**Étape 2, le modèle poutre.** Le poteau mesure 3 m et la flèche 2 m, pour des sections de l'ordre de 0,1 à 0,2 m : $L/h \geq 10$, ce sont des poutres.

- On réduit chacune à sa ligne moyenne : $OB$ (vertical, 3 m) et $BC$ (horizontal, 2 m).
- Le pied, scellé dans le sol, est un **encastrement** en $O$.
- Le palan applique $F$ en $C$, au bout de la flèche.

![Modèle poutre de la potence : lignes moyennes OB (3 m) et BC (2 m), encastrement en O, F = 4 905 N en C ; potence isolée : X = 0, Y = 4 905 N, M = 9 810 N·m en O](img/hyp-potence-modele.svg)

**Étape 3, isoler et faire le bilan.** On isole la potence entière. Deux actions extérieures :

- le poids de la charge, $\vec{F} = (0 \,;\, -4\,905)$ N en $C(2 \,;\, 3)$ m ;
- l'action du sol en $O(0 \,;\, 0)$ : $X$, $Y$ et un moment $M$ (encastrement).

**Étape 4, le PFS.** Somme des forces selon $\vec{x}$ ; seul le sol agit horizontalement :

$$X = 0$$

Somme des forces selon $\vec{y}$ ; le poids de la charge compte négativement, car il est dirigé vers le bas :

$$Y - 4\,905 = 0$$

Moment en $O$ selon $\vec{z}$ ; pour la force $\vec{F}$ appliquée en $C$, le [moment d'une force](../../mathematiques/fil-2-geometrie-vecteurs/torseurs-statique.md) en plan vaut $M_z = x_C F_y - y_C F_x$ :

$$M + 2 \times (-4\,905) - 3 \times 0 = 0$$

**Étape 5, les résultats.** On résout les trois équations une à une.

:::: calcul Action du sol sur la potence
- [3] La première équation donne directement $X = 0$.
- [3] Dans la deuxième, on ajoute 4 905 aux deux membres :

  $$Y = 4\,905 \text{ N}$$

- [4] Dans l'équation des moments, $3 \times 0 = 0$ et $2 \times (-4\,905) = -9\,810$ :

  $$M - 9\,810 = 0$$

- [4] On ajoute 9 810 aux deux membres ; les distances sont en m et les forces en N, donc $M$ est en N·m.
- [1] Résultat : $X = 0$, $Y = 4\,905$ N et

  $$M = 9\,810 \text{ N·m}$$

::::

La hauteur du poteau n'intervient pas : $F$ est verticale, son bras de levier en $O$ est la longueur de la flèche.

**Étape 6, faire varier la position du palan.** Si le palan roule sur la flèche, à la distance $a$ du poteau, le moment d'encastrement vaut $M = F\,a$.

![Moment d'encastrement au sol M = F a en fonction de la position a du palan, de 0 à 2 m, pour F = 4 905 N : 4 905 N·m à a = 1 m, 9 810 N·m à a = 2 m](img/hyp-graphe-ex.svg)

**Sur le graphe.**

- **Droite bleue.** $M = F\,a$ croît en ligne droite avec la position du palan.
- **Lectures.** 4 905 N·m à mi-flèche, 9 810 N·m au bout.
- **Interprétation.** Le cas le plus défavorable pour le pied est le palan au bout de la flèche : c'est celui qu'on retient.

# Pièges classiques

> **Piège classique** : appliquer le modèle poutre à une pièce trapue. Une bride de 80 mm de long et de 30 mm de haut ($L/h \approx 2{,}7$) n'est pas une poutre : les formules de RDM y donnent des résultats faux. On calcule toujours $L/h$ avant de modéliser.

> **Piège n°2** : remplacer une charge répartie par sa résultante, puis couper la poutre. $Q = q\,\ell$ au milieu est juste pour le PFS de la poutre **entière**. Pour un tronçon, on ne garde que la charge portée par ce tronçon, avec sa propre résultante.

> **Piège n°3** : utiliser les formules de poutre juste sous une charge ou sur un appui. Dans la zone de Saint-Venant (environ $h$ autour du point d'application), les efforts réels dépendent de la façon dont la charge est appliquée : il faut un calcul local.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La lisse d'un rayonnage chargée sur une partie

**Difficulté : 1/5**

**Énoncé.** La lisse d'un rayonnage de magasin mesure 1,8 m entre ses deux montants. On la modélise par une poutre $AB$ posée sur deux appuis. Des cartons y forment une charge répartie de $q = 1\,200$ N/m, de $x = 0{,}2$ m à $x = 1{,}4$ m depuis $A$.

1. Calculer la résultante $Q$ de la charge répartie et son point d'application.
2. Calculer les réactions $R_A$ et $R_B$ des montants.

**Solution**

1. **Résultante.** La charge s'étend sur $\ell = 1{,}4 - 0{,}2 = 1{,}2$ m : $Q = q \, \ell = 1\,200 \times 1{,}2 = 1\,440$ N, appliquée au milieu de la zone chargée, en $x = 0{,}8$ m.
2. **Réactions.** Moments en $A$ : $R_B \times 1{,}8 = 1\,440 \times 0{,}8$, d'où $R_B = 640$ N. Forces verticales : $R_A = 1\,440 - 640 = 800$ N.

::: demonstration

**Données.** $L = 1{,}8$ m ; $q = 1\,200$ N/m de $x = 0{,}2$ m à $x = 1{,}4$ m ; appuis simples en $A$ ($x = 0$) et en $B$ ($x = 1{,}8$ m).

**On cherche.** La résultante $Q$, sa position $x_Q$, et les réactions $R_A$ et $R_B$.

**Raisonnement.** Démonstration directe : on remplace la charge répartie par sa résultante, appliquée au milieu de la zone chargée, puis on applique le principe fondamental de la statique à la lisse.

**Étape 1, résultante.** La charge est uniforme sur $\ell = 1{,}2$ m :

$$Q = q \, \ell \qquad x_Q = 0{,}2 + \frac{\ell}{2}$$

Ici, $Q = 1\,440$ N et $x_Q = 0{,}8$ m.

**Étape 2, moments en A.** Le moment de $R_A$ est nul en $A$ :

$$R_B \, L - Q \, x_Q = 0 \qquad R_B = \frac{Q \, x_Q}{L}$$

Ici, $R_B = 1\,440 \times 0{,}8 / 1{,}8 = 640$ N.

**Étape 3, forces verticales.** $R_A + R_B - Q = 0$, donc $R_A = 1\,440 - 640 = 800$ N.

**Conclusion.** Les cartons pèsent 1 440 N, appliqués à 0,8 m de $A$ ; le montant $A$, plus proche de la charge, reprend 800 N, et le montant $B$ 640 N.

:::

```python run
LINE_LOAD = 1200  # N/m
SPAN = 1.8  # m
LOAD_START = 0.2  # m from A
LOAD_END = 1.4  # m from A


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


loaded_length = LOAD_END - LOAD_START
resultant = LINE_LOAD * loaded_length
resultant_position = LOAD_START + loaded_length / 2
reaction_b = resultant * resultant_position / SPAN
reaction_a = resultant - reaction_b
print(f"Q = {fr(resultant)} N à x = {fr(resultant_position, 1)} m")
print(f"R_A = {fr(reaction_a)} N ; R_B = {fr(reaction_b)} N")
```

![Exercice 1 : lisse de rayonnage de 1,8 m sur deux appuis A et B ; charge répartie q = 1 200 N/m sur 1,2 m, à 0,2 m de A ; résultante Q = 1 440 N à 0,8 m de A ; réactions R_A = 800 N et R_B = 640 N](img/hyp-lisse.svg)

**Sur le schéma.**

- **Le rectangle orange.** C'est la charge répartie, de 0,2 m à 1,4 m.
- **La flèche rouge.** C'est sa résultante, 1 440 N, au milieu de la zone chargée.
- **Interprétation.** La résultante est plus près de $A$ que de $B$ : le montant $A$ porte davantage, 800 N contre 640 N.

## Exercice 2 — Cette pièce est-elle une poutre ?

**Difficulté : 2/5**

Pour chaque pièce de l'atelier, on donne la longueur $L$ et la plus grande dimension $h$ de sa section droite. Dites si le modèle poutre convient : oui si $L/h \geq 10$, approché entre 5 et 10, non sous 5.

| Pièce | $L$ (mm) | $h$ (mm) |
|---|---|---|
| bride de serrage, section 30 × 25 mm | 80 | 30 |
| axe de chape, Ø 20 mm | 60 | 20 |
| bras de manivelle, section 25 × 12 mm | 150 | 25 |
| arbre de transmission, Ø 40 mm | 600 | 40 |
| poutre de pont roulant, IPE 300 | 6 000 | 300 |
| tirant, Ø 16 mm | 1 200 | 16 |

**Solution**

1. **Bride de serrage.** $L/h = 80 / 30 \approx 2{,}67$ : pas une poutre.
2. **Axe de chape.** $L/h = 60 / 20 = 3$ : pas une poutre ; il se calcule au cisaillement et à la pression de contact.
3. **Bras de manivelle.** $L/h = 150 / 25 = 6$ : modèle poutre approché, à confirmer.
4. **Arbre, pont roulant, tirant.** $L/h = 15$, $20$ et $75$ : ce sont des poutres.

::: demonstration

**Données.** Six pièces, de longueur $L$ et de plus grande dimension de section $h$ (tableau de l'énoncé), en mm.

**Raisonnement.** Démonstration directe : on calcule le rapport $L/h$ de chaque pièce, puis on le compare aux repères 5 et 10.

**Étape 1, le rapport.** Pour chaque pièce, on divise la longueur par la plus grande dimension de la section.

:::: calcul Rapports L / h
- [3] Le rapport s'écrit, avec $L$ et $h$ dans la même unité :

  $$r = \frac{L}{h}$$

- [4] Les deux longueurs sont en mm : le rapport n'a pas d'unité.
- [2] Bride et axe :

  $$\frac{80}{30} \approx 2{,}67 \qquad \frac{60}{20} = 3$$

- [2] Manivelle et arbre :

  $$\frac{150}{25} = 6 \qquad \frac{600}{40} = 15$$

- [2] Pont roulant et tirant :

  $$\frac{6\,000}{300} = 20 \qquad \frac{1\,200}{16} = 75$$

- [1] Résultat : 2,67 ; 3 ; 6 ; 15 ; 20 ; 75.

::::

**Étape 2, la comparaison.** Or $2{,}67 < 5$ et $3 < 5$ : bride et axe sont trop trapus. On a $5 \leq 6 < 10$ : la manivelle est à la limite. Enfin $15$, $20$ et $75$ dépassent 10.

**Conclusion.** Bride (2,67) et axe (3) ne sont pas des poutres ; la manivelle (6) l'est de façon approchée ; l'arbre (15), la poutre de pont roulant (20) et le tirant (75) sont des poutres.

:::

```python run
pieces = {
    "bride de serrage": (80, 30),
    "axe de chape": (60, 20),
    "bras de manivelle": (150, 25),
    "arbre de transmission": (600, 40),
    "poutre de pont roulant": (6000, 300),
    "tirant": (1200, 16),
}
for name, (length, h) in pieces.items():
    ratio = length / h
    verdict = "non" if ratio < 5 else "approché" if ratio < 10 else "oui"
    print(f"{name} : L/h = {ratio:.2f} -> {verdict}")
```

![Rapport L / h en échelle logarithmique pour six pièces : bride de serrage 2,67, axe de chape 3, bras de manivelle 6, arbre de transmission 15, poutre de pont roulant 20, tirant 75 ; zone limite entre 5 et 10](img/hyp-graphe-ex1.svg)

**Sur le graphe.**

- **Barres rouges.** La bride et l'axe restent sous 5 : pièces trapues.
- **Barre orange.** La manivelle tombe dans la zone limite, entre 5 et 10.
- **Barres vertes.** Arbre, poutre de pont roulant et tirant dépassent 10.
- **Interprétation.** L'échelle logarithmique montre d'un coup d'œil des pièces très différentes : seul le rapport compte, pas la taille.

## Exercice 3 — Petites déformations : l'erreur sur le bras de levier

**Difficulté : 3/5**

La flèche de la potence ($L = 2\,000$ mm) fléchit de $f = 6$ mm en bout sous $F = 4\,905$ N. On suppose que le bout de la flèche reste à 2 000 mm de l'encastrement, le long d'une corde inclinée.

1. Calculez le bras de levier réel $b$, horizontal, de $F$ par rapport à l'encastrement.
2. Calculez l'écart relatif entre $L$ et $b$, puis l'écart sur le moment $F\,L$.
3. Quelle flèche faudrait-il pour que l'erreur atteigne 5 ‰ ?

**Solution**

1. **Bras de levier réel.** Par le théorème de Pythagore, $b = \sqrt{2\,000^2 - 6^2} \approx 1\,999{,}991$ mm.
2. **Écart.** $L - b \approx 0{,}009$ mm, soit un écart relatif de $4{,}5 \times 10^{-6}$ (0,0045 ‰). Le moment passe de 9 810 N·m à 9 809,96 N·m.
3. **Flèche pour 5 ‰.** Il faut $f \approx 199{,}7$ mm, soit environ 200 mm, un dixième de la longueur : une déformation énorme pour une potence.

::: demonstration

**Données.** $L = 2\,000$ mm ; $f = 6$ mm ; $F = 4\,905$ N.

**Raisonnement.** Démonstration directe : le théorème de Pythagore donne le bras de levier réel, puis on le compare au bras de levier $L$ de la forme non déformée.

**Étape 1, le bras de levier réel.** La corde de 2 000 mm, le décalage vertical $f$ et le bras horizontal $b$ forment un triangle rectangle.

:::: calcul Bras de levier et écart relatif
- [3] Théorème de Pythagore, l'hypoténuse est la corde $L$ :

  $$b^2 + f^2 = L^2$$

- [4] On retranche $f^2$ aux deux membres :

  $$b^2 = L^2 - f^2$$

- [4] $b$ est une longueur, donc positive : on prend la racine carrée.

  $$b = \sqrt{L^2 - f^2}$$

- [2] Application numérique :

  $$b = \sqrt{2\,000^2 - 6^2} = \sqrt{3\,999\,964} \approx 1\,999{,}991 \text{ mm}$$

- [3] L'écart relatif compare l'écart à $L$ :

  $$e = \frac{L - b}{L}$$

- [4] Écart en longueur :

  $$L - b \approx 2\,000 - 1\,999{,}991 = 0{,}009 \text{ mm}$$

- [2] On divise par $L$ :

  $$e \approx \frac{0{,}009}{2\,000} = 4{,}5 \times 10^{-6}$$

- [1] Résultat : $b \approx 1\,999{,}991$ mm et $e \approx 4{,}5 \times 10^{-6}$, soit 0,0045 ‰.

::::

**Étape 2, le moment.** On passe les longueurs en m pour avoir des N·m. Avec la forme non déformée, $M = F\,L = 4\,905 \times 2 = 9\,810$ N·m. Avec la forme déformée, $M = F\,b \approx 4\,905 \times 1{,}999\,991 \approx 9\,809{,}96$ N·m.

**Étape 3, la flèche pour 5 ‰.** On cherche $f$ tel que $e = 0{,}005$, avec $b = \sqrt{L^2 - f^2}$.

:::: calcul Flèche qui donne 5 ‰ d'erreur
- [3] On écrit l'écart relatif avec $b = \sqrt{L^2 - f^2}$, puis on divise $b$ par $L$ :

  $$e = 1 - \frac{b}{L} = 1 - \sqrt{1 - \left(\frac{f}{L}\right)^2}$$

- [4] On isole la racine : on retranche 1, puis on change les signes des deux membres.

  $$\sqrt{1 - \left(\frac{f}{L}\right)^2} = 1 - e$$

- [4] Les deux membres sont positifs ($1 - e = 0{,}995 > 0$) : on peut les élever au carré.

  $$1 - \left(\frac{f}{L}\right)^2 = (1 - e)^2$$

- [3] On isole $f/L$, positif car $f$ et $L$ sont des longueurs :

  $$\frac{f}{L} = \sqrt{1 - (1 - e)^2}$$

- [2] Application numérique, avec $(0{,}995)^2 = 0{,}990\,025$ :

  $$f = 2\,000 \times \sqrt{0{,}009\,975} \approx 2\,000 \times 0{,}099\,87$$

- [1] Résultat :

  $$f \approx 199{,}7 \text{ mm}$$

::::

Contre-calcul : pour $f$ petit devant $L$, $\sqrt{1 - u} \approx 1 - u/2$ donne $e \approx (f/L)^2/2 = 0{,}003^2/2 = 4{,}5 \times 10^{-6}$, la valeur de l'étape 1.

On retrouve aussi la valeur arrondie : pour $f = 200$ mm, $e = 1 - \sqrt{0{,}99} \approx 0{,}005\,01$, soit 5,01 ‰.

**Conclusion.** Le bras de levier réel vaut environ 1 999,991 mm ; l'erreur commise en écrivant le moment sur la forme non déformée est de 0,0045 ‰ (0,04 N·m sur 9 810 N·m). Il faudrait une flèche d'environ 200 mm (199,7 mm) pour atteindre 5 ‰.

:::

```python run
import math
L, f, F = 2000, 6, 4905
b = math.sqrt(L**2 - f**2)
e = (L - b) / L
print(f"b = {b:.3f} mm, L - b = {L - b:.3f} mm")
print(f"écart relatif = {e:.2e} soit {e * 1000:.4f} pour mille")
print(f"M non déformé = {F * L / 1000:.0f} N·m, M déformé = {F * b / 1000:.2f} N·m")
f_limit = L * math.sqrt(1 - (1 - 0.005)**2)
print(f"flèche pour 5 pour mille : f = {f_limit:.1f} mm")
print(f"f = 200 mm : {(1 - math.sqrt(1 - (200 / L)**2)) * 1000:.2f} pour mille")
```

![Erreur relative sur le bras de levier (en ‰) en fonction de la flèche f, de 0 à 200 mm, pour la poutre de 2 000 mm : 0,0045 ‰ pour f = 6 mm, 1,25 ‰ pour f = 100 mm, 5,01 ‰ pour f = 200 mm](img/hyp-graphe-ex2.svg)

**Sur le graphe.**

- **Courbe bleue.** L'erreur croît comme le carré de la flèche : $e \approx (f/L)^2/2$.
- **Point vert.** À 6 mm, l'erreur vaut 0,0045 ‰ : elle se confond avec l'axe.
- **Points orange.** 1,25 ‰ à 100 mm, 5,01 ‰ à 200 mm.
- **Interprétation.** L'erreur ne dépasse quelques ‰ que pour des flèches de l'ordre du dixième de la longueur : l'hypothèse des petites déformations est largement vérifiée ici.

## Exercice 4 — La poutre de convoyeur tirée en biais

**Difficulté : 3/5**

**Énoncé.** Une poutre de convoyeur de 2,5 m repose en $A$ sur une articulation et en $B$ sur un appui simple, à rouleau. Un câble de mise en tension, fixé à 1,5 m de $A$, tire sur la poutre avec $F = 2\,000$ N, incliné de 30° sous l'horizontale, vers $B$. On néglige le poids propre.

1. Pourquoi met-on une articulation d'un côté et un appui simple de l'autre, plutôt que deux articulations ?
2. Décomposer $F$ en une composante horizontale et une composante verticale.
3. Calculer les réactions en $A$ et en $B$.

**Solution**

1. **Liaisons.** L'articulation bloque la poutre en translation ; l'appui à rouleau la laisse se dilater ou s'allonger librement. Avec deux articulations, la poutre serait hyperstatique et une dilatation y créerait un effort normal parasite.
2. **Composantes.** $F_x = 2\,000 \cos 30° \approx 1\,732$ N, vers $B$ ; $F_y = 2\,000 \sin 30° = 1\,000$ N, vers le bas.
3. **Réactions.** L'appui à rouleau ne reprend qu'un effort vertical : $X_A \approx 1\,732$ N, dirigée de $B$ vers $A$. Moments en $A$ : $R_B \times 2{,}5 = 1\,000 \times 1{,}5$, donc $R_B = 600$ N. Forces verticales : $Y_A = 1\,000 - 600 = 400$ N.

::: demonstration

**Données.** $L = 2{,}5$ m ; $F = 2\,000$ N en $x = 1{,}5$ m, à 30° sous l'horizontale ; articulation en $A$ ($X_A$, $Y_A$) ; appui simple en $B$ ($R_B$ vertical).

**On cherche.** Les composantes de $F$ et les réactions $X_A$, $Y_A$ et $R_B$.

**Raisonnement.** Démonstration directe : on projette $F$ sur les axes, puis on écrit les trois équations du principe fondamental de la statique dans le plan.

**Étape 1, composantes.** Dans le triangle rectangle formé par $F$ et ses projections :

$$F_x = F \cos 30° \qquad F_y = F \sin 30°$$

:::: calcul Composantes de la force du câble
- [3] On remplace $F$ par 2 000 N et on lit les valeurs exactes :

  $$\cos 30° = \frac{\sqrt{3}}{2} \qquad \sin 30° = \frac{1}{2}$$

- [4] Composante horizontale : $2\,000 \times \sqrt{3} / 2 = 1\,000\sqrt{3}$, avec $\sqrt{3} \approx 1{,}732$.
- [4] Composante verticale : $2\,000 \times 1/2 = 1\,000$ ; les deux sont en N, comme $F$.
- [1] Résultat : $F_y = 1\,000$ N et

  $$F_x \approx 1\,732 \text{ N}$$

::::

**Étape 2, forces horizontales.** Seule l'articulation reprend l'horizontale ; on oriente $X_A$ de $B$ vers $A$ : $X_A - F_x = 0$, donc $X_A \approx 1\,732$ N.

**Étape 3, moments en A puis forces verticales.**

$$R_B \, L - F_y \times 1{,}5 = 0 \qquad Y_A + R_B - F_y = 0$$

Ici, $R_B = 600$ N et $Y_A = 400$ N.

**Conclusion.** Toute la composante horizontale, ≈ 1 732 N, passe par l'articulation $A$ ; la composante verticale, 1 000 N, se partage en 400 N en $A$ et 600 N en $B$.

:::

```python run
from math import cos, radians, sin

FORCE = 2000  # N
ANGLE = radians(30)  # below the horizontal
SPAN = 2.5  # m
FORCE_POSITION = 1.5  # m from A


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


horizontal = FORCE * cos(ANGLE)
vertical = FORCE * sin(ANGLE)
reaction_x_a = horizontal
reaction_b = vertical * FORCE_POSITION / SPAN
reaction_y_a = vertical - reaction_b
print(f"F_x = {fr(horizontal)} N ; F_y = {fr(vertical)} N")
print(f"X_A = {fr(reaction_x_a)} N ; Y_A = {fr(reaction_y_a)} N ; R_B = {fr(reaction_b)} N")
```

![Exercice 4 : poutre de convoyeur de 2,5 m, articulation en A, appui à rouleau en B ; câble F = 2 000 N à 1,5 m de A, à 30° sous l'horizontale ; composantes ≈ 1 732 N et 1 000 N ; réactions X_A ≈ 1 732 N, Y_A = 400 N, R_B = 600 N](img/hyp-convoyeur.svg)

**Sur le schéma.**

- **La flèche rouge inclinée.** C'est la traction du câble, 2 000 N à 30°.
- **Les flèches vertes.** Ce sont les réactions : l'horizontale, ≈ 1 732 N, n'apparaît qu'en $A$.
- **Interprétation.** Le rouleau en $B$ laisse la poutre libre de s'allonger : c'est le modèle isostatique, celui que le principe fondamental de la statique résout seul.

## Exercice 5 — Deux palans sur le pont roulant : la superposition

**Difficulté : 4/5**

**Énoncé.** On reprend le pont roulant de l'exercice 6 : poutre IPE 300 de 6 m, articulation en $A$, appui simple en $B$, poids propre $q = 414$ N/m. On y ajoute un second palan : $P_1 = 10\,000$ N à 2 m de $A$ et $P_2 = 6\,000$ N à 4,5 m de $A$.

1. Calculer séparément les réactions dues à $P_1$, à $P_2$ et au poids propre, puis les additionner.
2. Vérifier le résultat par un PFS direct sur la poutre chargée par les trois actions.
3. Quelle hypothèse de la RDM permet d'additionner les cas de charge pour les déformations et les contraintes, et pas seulement pour les réactions ?
4. Où placer $P_2$ pour que les deux chemins de roulement soient également chargés ?

**Solution**

1. **Cas séparés.** $P_1$ : $R_A = 10\,000 \times 4 / 6 \approx 6\,666{,}7$ N et $R_B \approx 3\,333{,}3$ N. $P_2$ : $R_A = 6\,000 \times 1{,}5 / 6 = 1\,500$ N et $R_B = 4\,500$ N. Poids propre : $Q = 2\,484$ N, soit 1 242 N de chaque côté. Total : $R_A \approx 9\,408{,}7$ N et $R_B \approx 9\,075{,}3$ N.
2. **Vérification.** Moments en $A$ : $6 \, R_B = 10\,000 \times 2 + 6\,000 \times 4{,}5 + 2\,484 \times 3 = 54\,452$, donc $R_B \approx 9\,075{,}3$ N ; $R_A = 18\,484 - 9\,075{,}3 \approx 9\,408{,}7$ N.
3. **Hypothèse.** Le matériau reste élastique linéaire et les déformations restent petites : les équations sont linéaires, donc l'effet de plusieurs charges est la somme de leurs effets.
4. **Équilibrage.** Avec $P_2$ en $x$ : $R_A - R_B = 3\,333{,}3 + 6\,000 (6 - 2x) / 6 = 0$, d'où $x \approx 4{,}667$ m.

::: demonstration

**Données.** $L = 6$ m ; $P_1 = 10\,000$ N en $x_1 = 2$ m ; $P_2 = 6\,000$ N en $x_2 = 4{,}5$ m ; $q = 414$ N/m ; articulation en $A$, appui simple en $B$.

**On cherche.** Les réactions $R_A$ et $R_B$, par superposition puis directement, et la position de $P_2$ qui les égalise.

**Raisonnement.** Démonstration directe : pour une charge $P$ en $x$ sur une poutre sur deux appuis, les moments en $A$ et en $B$ donnent les réactions ; on additionne les trois cas, puis on contrôle par un seul PFS.

**Étape 1, une charge isolée.** Les moments en $B$ puis en $A$ donnent :

$$R_A = P \, \frac{L - x}{L} \qquad R_B = P \, \frac{x}{L}$$

**Étape 2, superposition.** On applique la formule à $P_1$, à $P_2$ et à $Q = q L = 2\,484$ N, placée en $x = 3$ m, puis on additionne : $R_A \approx 6\,666{,}7 + 1\,500 + 1\,242 \approx 9\,408{,}7$ N et $R_B \approx 3\,333{,}3 + 4\,500 + 1\,242 \approx 9\,075{,}3$ N.

**Étape 3, PFS direct.** Moments en $A$ de toutes les actions :

$$R_B \, L = P_1 \, x_1 + P_2 \, x_2 + Q \, \frac{L}{2}$$

Ici, $R_B = 54\,452 / 6 \approx 9\,075{,}3$ N, comme par superposition.

**Étape 4, égalité des réactions.** On écrit $R_A = R_B$ avec $P_2$ en $x$ ; le poids propre, symétrique, s'élimine :

$$P_1 \, \frac{L - 2 x_1}{L} + P_2 \, \frac{L - 2x}{L} = 0 \qquad x = \frac{L}{2} + \frac{P_1 \, (L - 2 x_1)}{2 \, P_2}$$

Ici, $x = 3 + 10\,000 \times 2 / 12\,000 \approx 4{,}667$ m.

**Conclusion.** Les chemins reprennent ≈ 9 408,7 N en $A$ et ≈ 9 075,3 N en $B$, par superposition comme par PFS direct ; avec $P_2$ à ≈ 4,667 m de $A$, ils seraient également chargés.

:::

```python run
SPAN = 6.0  # m
LINE_LOAD = 414  # N/m, IPE 300 self-weight
LOADS = ((10_000, 2.0), (6_000, 4.5))  # (N, m from A)


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def reactions(force, position):
    return force * (SPAN - position) / SPAN, force * position / SPAN


cases = [reactions(force, position) for force, position in LOADS]
cases.append(reactions(LINE_LOAD * SPAN, SPAN / 2))
reaction_a = sum(case[0] for case in cases)
reaction_b = sum(case[1] for case in cases)
direct_b = (sum(force * position for force, position in LOADS)
            + LINE_LOAD * SPAN * SPAN / 2) / SPAN
(first_force, first_position), (second_force, _) = LOADS
balance_position = SPAN / 2 + first_force * (SPAN - 2 * first_position) / (2 * second_force)
print(f"superposition : R_A = {fr(reaction_a)} N ; R_B = {fr(reaction_b)} N")
print(f"PFS direct : R_B = {fr(direct_b)} N ; P2 à {fr(balance_position, 3)} m pour R_A = R_B")
```

![Exercice 5 : superposition sur le pont roulant de 6 m ; P₁ = 10 000 N à 2 m donne 6 666,7 N et 3 333,3 N ; P₂ = 6 000 N à 4,5 m donne 1 500 N et 4 500 N ; le poids propre, 2 484 N, donne 1 242 N de chaque côté ; total R_A ≈ 9 408,7 N et R_B ≈ 9 075,3 N](img/hyp-superposition.svg)

**Sur le graphe.**

- **Les barres empilées.** Chaque couleur est la part d'un cas de charge dans la réaction.
- **Les deux totaux.** ≈ 9 408,7 N en $A$ et ≈ 9 075,3 N en $B$.
- **Interprétation.** On peut calculer chaque palan seul, puis additionner : c'est ce que permet la linéarité du modèle, tant que le matériau reste élastique et les déformations petites.

## Exercice 6 — Le pont roulant de l'atelier

**Difficulté : 4/5**

**Énoncé.** La poutre du pont roulant est un IPE 300 de 6 m de portée (42,2 kg/m). Ses chariots d'extrémité roulent sur deux chemins de roulement. Le palan, avec sa charge, pèse $P = 10\,000$ N et se trouve à 2 m du chemin de gauche.

![Le pont roulant : poutre IPE 300 de 6 m de portée posée par ses chariots d'extrémité sur deux chemins de roulement ; palan et charge P = 10 000 N à 2 m du chemin de gauche](img/hyp-pont-roulant.svg)

1. Modélisez la poutre : ligne moyenne, liaisons, charges (dont le poids propre réparti).
2. Calculez les réactions des chemins de roulement par le PFS.
3. Dites où le principe de Saint-Venant ne s'applique pas.

**Solution**

1. **Modèle.** La poutre est élancée ($L/h = 6\,000 / 300 = 20$). Ligne moyenne $AB$ de 6 m. En $A$, une articulation (elle bloque la translation horizontale) ; en $B$, un appui simple (il laisse la poutre se dilater). Charges : $q = 42{,}2 \times 9{,}81 \approx 414$ N/m sur 6 m, et $P$ à 2 m de $A$.
2. **Réactions.** $X_A = 0$, $R_B \approx 4\,575{,}3$ N et $R_A \approx 7\,908{,}7$ N.
3. **Saint-Venant.** Les formules de poutre ne valent pas sur environ 0,3 m autour de $A$, de $B$ et des galets du palan.

![Modèle du pont roulant : ligne moyenne AB de 6 m, articulation en A, appui simple en B, q = 414 N/m, P = 10 000 N à 2 m de A ; réactions R_A = 7 908,7 N et R_B = 4 575,3 N ; zones de Saint-Venant d'environ 0,3 m autour de A, de B et du palan](img/hyp-pont-modele.svg)

::: demonstration

**Données.** Portée $L = 6$ m ; $q \approx 414$ N/m ; $P = 10\,000$ N en $x = 2$ m ; articulation en $A$ ($x = 0$), appui simple en $B$ ($x = 6$ m) ; $h = 300$ mm.

**Raisonnement.** Démonstration directe : on remplace le poids propre par sa résultante pour le PFS de la poutre entière, puis on écrit les moments en $A$ pour éliminer $X_A$ et $R_A$.

**Étape 1, la résultante du poids propre.** Pour la poutre entière, $Q = q\,L$. La charge est uniforme, donc symétrique par rapport au milieu de la poutre : $Q$ s'applique au milieu, en $x = 3$ m.

**Étape 2, le PFS.** Somme des forces selon $\vec{x}$ : $X_A = 0$, car aucune charge n'est horizontale. Somme des forces selon $\vec{y}$ :

$$R_A + R_B - Q - P = 0$$

Somme des moments en $A$ selon $\vec{z}$ ; chaque force verticale a pour bras de levier son abscisse :

$$6\,R_B - 3\,Q - 2\,P = 0$$

:::: calcul Réactions du pont roulant
- [3] Résultante du poids propre, $q$ en N/m et $L$ en m :

  $$Q = q\,L = 414 \times 6 = 2\,484 \text{ N}$$

- [4] Le poids propre vaut $q = 42{,}2 \times 9{,}81 = 413{,}982$ N/m, arrondi à 414 N/m.
- [3] On isole $R_B$ dans l'équation des moments, en ajoutant $3\,Q + 2\,P$ aux deux membres :

  $$6\,R_B = 3\,Q + 2\,P$$

- [4] On divise les deux membres par 6 :

  $$R_B = \frac{3\,Q + 2\,P}{6}$$

- [2] Application numérique :

  $$R_B = \frac{3 \times 2\,484 + 2 \times 10\,000}{6} = \frac{27\,452}{6} \approx 4\,575{,}3 \text{ N}$$

- [3] On isole $R_A$ dans la somme des forces :

  $$R_A = Q + P - R_B$$

- [4] Application numérique : $Q + P = 2\,484 + 10\,000 = 12\,484$ N.
- [1] Résultat :

  $$R_A \approx 12\,484 - 4\,575{,}3 = 7\,908{,}7 \text{ N}$$

::::

**Étape 3, les zones de Saint-Venant.** La zone perturbée mesure environ $h = 300$ mm. Elle entoure les appuis $A$ et $B$, et le point où les galets du palan appuient, entre 1,7 et 2,3 m.

**Conclusion.** $X_A = 0$, $R_A \approx 7\,908{,}7$ N et $R_B \approx 4\,575{,}3$ N ; le modèle poutre ne vaut pas sur environ 0,3 m autour de $A$, de $B$ et du palan.

:::

```python run
L, q, P, a = 6, 414, 10000, 2
Q = q * L
R_B = (Q * L / 2 + P * a) / L
R_A = Q + P - R_B
print(f"poids propre : q = {42.2 * 9.81:.1f} N/m, Q = {Q} N")
print(f"R_A = {R_A:.1f} N, R_B = {R_B:.1f} N, somme = {R_A + R_B:.0f} N")
```

![Réactions R_A et R_B en fonction de la position a du palan, de 0 à 6 m : R_A descend de 11 242 à 1 242 N, R_B monte de 1 242 à 11 242 N ; à a = 2 m, R_A = 7 908,7 N et R_B = 4 575,3 N](img/hyp-graphe-ex3.svg)

**Sur le graphe.**

- **Droite verte.** $R_A$ descend de 11 242 N (palan sur $A$) à 1 242 N (palan sur $B$).
- **Droite violette.** $R_B$ fait l'inverse ; à chaque position, la somme reste 12 484 N.
- **Lectures.** À $a = 2$ m, on lit 7 908,7 N et 4 575,3 N.
- **Interprétation.** Le chemin de roulement le plus proche du palan porte le plus : on dimensionne chaque chemin avec le palan contre lui, soit 11 242 N.

**Décision : la poutre se calcule comme une poutre sur deux appuis, articulée en $A$ et en appui simple en $B$ ; chaque chemin de roulement doit porter au moins 11 242 N, et les zones d'appui et de galets se vérifient à part.**

## Exercice 7 — La potence à tirant du poste de soudage (exercice pivot : modéliser, puis choisir le tirant)

**Difficulté : 5/5**

**Énoncé.** Une potence murale porte un palan au-dessus d'un poste de soudage. Sa flèche horizontale, un IPE 120 de 2 m (10,4 kg/m, hauteur 120 mm), est articulée au mur en $A$.

Un tirant rond relie le bout de la flèche, $B$, à un point $C$ du mur situé 1 m au-dessus de $A$ ; il est articulé à ses deux bouts. Le palan et sa charge pèsent $F = 4\,905$ N, accrochés en $B$.

L'atelier a des ronds de Ø 8, 10 et 12 mm, et limite la contrainte de traction du tirant à 160 MPa.

![Exercice 7 : potence murale ; flèche IPE 120 de 2 m articulée au mur en A ; tirant de B à C, 1 m au-dessus de A, articulé à ses deux bouts ; palan F = 4 905 N en B ; ronds de Ø 8, 10 ou 12 mm, contrainte limite 160 MPa](img/hyp-potence-tirant.svg)

**Rappel.** [Trigonométrie dans le triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md) : dans le triangle $ABC$ rectangle en $A$, l'angle $\alpha$ en $B$ vérifie $\tan \alpha = AC / AB$, et l'hypoténuse vaut $BC = \sqrt{AB^2 + AC^2}$.

**Rappel.** [Traction et compression](traction-compression.md) : une barre tendue par un effort normal $N$ subit la contrainte $\sigma = N / S$, à comparer à la contrainte admissible.

1. Vérifier que la flèche et le tirant se modélisent comme des poutres. Quel effort transmet un tirant articulé à ses deux bouts et chargé seulement à ses bouts ?
2. Modéliser la flèche : liaisons, charges, et calculer son poids propre $q$.
3. Par le PFS de la flèche, calculer la tension $T$ du tirant et les réactions en $A$.
4. Choisir le diamètre du tirant.

**Solution**

1. **Modèle.** Flèche : $L/h = 2\,000 / 120 \approx 16{,}7$ ; tirant : $BC = \sqrt{2^2 + 1^2} \approx 2{,}236$ m, et $2\,236 / 10 \approx 224$ pour Ø 10 : deux poutres. Le tirant, soumis à deux forces, les transmet le long de $BC$ : il est en traction pure.
2. **Flèche.** Articulation en $A$ ; en $B$, la tension $T$ dirigée de $B$ vers $C$, et $F$ ; poids propre $q = 10{,}4 \times 9{,}81 \approx 102$ N/m, soit $Q \approx 204$ N au milieu.
3. **Tension.** $\tan \alpha = 1 / 2$, $\alpha \approx 26{,}57°$, $\sin \alpha \approx 0{,}4472$. Moments en $A$ : $T \sin \alpha \times 2 = 4\,905 \times 2 + 204 \times 1$, d'où $T \approx 11\,196$ N. Réactions : $X_A = T \cos \alpha \approx 10\,014$ N, qui comprime la flèche ; $Y_A = 4\,905 + 204 - T \sin \alpha \approx 102$ N.
4. **Diamètre.** Il faut $S \geq 11\,196 / 160 \approx 70{,}0$ mm². Ø 8 : 50,3 mm², trop faible ; Ø 10 : 78,5 mm², $\sigma \approx 142{,}6$ MPa. Le Ø 12 conviendrait aussi, mais le Ø 10 suffit.

**Décision : tirant en rond de Ø 10 mm ; tendu à ≈ 11 196 N, il travaille à ≈ 142,6 MPa, sous les 160 MPa admis.**

::: demonstration

**Données.** $AB = 2$ m ; $AC = 1$ m ; $F = 4\,905$ N en $B$ ; flèche IPE 120, 10,4 kg/m, $h = 120$ mm ; $g = 9{,}81$ N/kg ; $\sigma_{\text{adm}} = 160$ MPa.

**On cherche.** La tension $T$ du tirant, les réactions en $A$ et le diamètre du tirant.

**Raisonnement.** Démonstration directe : on vérifie le critère de la poutre, on isole le tirant (deux forces), puis la flèche, à laquelle on applique le principe fondamental de la statique ; on termine par la condition de résistance en traction.

**Étape 1, géométrie.** Dans le triangle $ABC$ rectangle en $A$ :

$$\tan \alpha = \frac{AC}{AB} = \frac{1}{2} \qquad BC = \sqrt{AB^2 + AC^2}$$

:::: calcul Angle et longueur du tirant
- [3] L'angle est celui dont la tangente vaut 0,5 :

  $$\alpha = \arctan 0{,}5$$

- [4] La calculatrice, réglée en degrés, donne $\alpha \approx 26{,}57°$ ; on en tire $\sin\alpha \approx 0{,}4472$ et $\cos\alpha \approx 0{,}8944$.
- [4] Pour l'hypoténuse : $2^2 + 1^2 = 5$, puis $\sqrt{5} \approx 2{,}236$ ; les longueurs sont en m.
- [1] Résultat : $\alpha \approx 26{,}57°$ et

  $$BC \approx 2{,}236 \text{ m}$$

::::

**Étape 2, poids propre.** $q = 10{,}4 \times 9{,}81 \approx 102$ N/m, et $Q = q \times AB \approx 204$ N, au milieu de $AB$.

**Étape 3, moments en A.** Seule la composante verticale de $T$, $T \sin \alpha$, a un moment autour de $A$ ; son bras de levier vaut $AB$ :

$$T \sin\alpha \times AB = F \times AB + Q \times \frac{AB}{2} \qquad T = \frac{F \, AB + Q \, AB / 2}{AB \, \sin\alpha}$$

Ici, $T \approx 10\,014 / 0{,}8944 \approx 11\,196$ N.

**Étape 4, réactions en A.** $X_A = T \cos\alpha \approx 10\,014$ N ; $Y_A = F + Q - T \sin\alpha \approx 4\,905 + 204 - 5\,007 \approx 102$ N.

**Étape 5, diamètre.** La condition $T / S \leq \sigma_{\text{adm}}$ donne $S \geq 70{,}0$ mm², soit $d \geq \sqrt{4 S / \pi} \approx 9{,}44$ mm : le Ø 10 convient, avec $\sigma = 11\,196 / 78{,}5 \approx 142{,}6$ MPa.

**Conclusion.** Le tirant est tendu à ≈ 11 196 N, plus du double de la charge, car il est peu incliné ; la flèche est comprimée par ≈ 10 014 N. Le rond de Ø 10 mm suffit, à ≈ 142,6 MPa.

:::

```python run
from math import atan2, cos, degrees, hypot, pi, sin

BOOM_LENGTH = 2.0  # m, AB
TIE_HEIGHT = 1.0  # m, AC
HOIST_LOAD = 4905  # N
BOOM_MASS_PER_METRE = 10.4  # kg/m, IPE 120
BOOM_DEPTH = 0.120  # m
GRAVITY = 9.81  # N/kg
ALLOWABLE_STRESS = 160  # MPa
BAR_DIAMETERS = (8, 10, 12)  # mm
SLENDER_RATIO = 10


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


angle = atan2(TIE_HEIGHT, BOOM_LENGTH)
tie_length = hypot(BOOM_LENGTH, TIE_HEIGHT)
self_weight = BOOM_MASS_PER_METRE * GRAVITY * BOOM_LENGTH
tension = (HOIST_LOAD * BOOM_LENGTH + self_weight * BOOM_LENGTH / 2) / (BOOM_LENGTH * sin(angle))
reaction_x = tension * cos(angle)
reaction_y = HOIST_LOAD + self_weight - tension * sin(angle)
print(f"L/h flèche = {fr(BOOM_LENGTH / BOOM_DEPTH)} ≥ {SLENDER_RATIO} ; α = {fr(degrees(angle), 2)}°")
print(f"T = {fr(tension, 0)} N ; X_A = {fr(reaction_x, 0)} N ; Y_A = {fr(reaction_y, 0)} N")
for diameter in BAR_DIAMETERS:
    stress = tension / (pi * diameter**2 / 4)
    verdict = "convient" if stress <= ALLOWABLE_STRESS else "trop faible"
    print(f"Ø {diameter} mm : σ = {fr(stress)} MPa -> {verdict} ; L/d = {fr(1000 * tie_length / diameter, 0)}")
```

![Exercice 7 : flèche isolée AB de 2 m ; tension du tirant T ≈ 11 196 N, inclinée de ≈ 26,57° vers C ; charge F = 4 905 N en B et poids propre Q ≈ 204 N au milieu ; réactions en A : X_A ≈ 10 014 N et Y_A ≈ 102 N ; contrainte du tirant de Ø 10 mm ≈ 142,6 MPa](img/hyp-potence-pfs.svg)

**Sur le schéma.**

- **La flèche rouge inclinée.** C'est la tension du tirant, ≈ 11 196 N, dirigée vers $C$.
- **Les flèches noires.** Ce sont les charges : 4 905 N en $B$ et ≈ 204 N au milieu.
- **Les flèches vertes.** En $A$, le mur pousse la flèche avec ≈ 10 014 N et la porte avec ≈ 102 N.
- **Interprétation.** Plus le tirant est couché, plus sa tension grandit : remonter $C$ de 1 m à 2 m diviserait presque la tension par 1,6.

# Ce qu'il faut retenir

- La RDM étudie le solide déformable : elle vérifie la résistance et la rigidité.
- Une poutre est une pièce longue, réduite à sa ligne moyenne :
  - $\boldsymbol{L \geq 10\,h}$
- Les hypothèses : matériau continu, homogène, isotrope, élastique linéaire ; sections planes (Navier-Bernoulli).
- Petites déformations, équilibre écrit sur la forme non déformée :
  - $\boldsymbol{f \ll L}$
- Une charge répartie a pour résultante, au milieu de sa longueur :
  - $\boldsymbol{Q = q\,\ell}$
- Saint-Venant : loin des charges, seules comptent résultante et moment ; zone perturbée :
  - $\boldsymbol{d \approx h}$
- PFS en plan, trois équations :
  - $\boldsymbol{\sum F_x = 0}$
  - $\boldsymbol{\sum F_y = 0}$
  - $\boldsymbol{\sum M_O = 0}$
- Démarche : modéliser, PFS, torseur de cohésion, contraintes et déformations, vérification.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Savoir si une pièce est une poutre | $L/h \geq 10$ (entre 5 et 10 : approché) | Exercice 2 |
| Justifier les petites déformations | $f/L \ll 1$, erreur $e \approx (f/L)^2/2$ | Exercice 3 |
| Modéliser une charge répartie | $Q = q\,\ell$ au milieu de $\ell$ | Exercice 1 |
| Modéliser une liaison | appui simple $Y$ ; articulation $X$, $Y$ ; encastrement $X$, $Y$, $M$ | Exercice 4 |
| Calculer les réactions | PFS : forces, puis moments en un appui | Exemple travaillé |
| Additionner des cas de charge | superposition : réactions de chaque charge, puis somme | Exercice 5 |
| Repérer où le modèle ne vaut pas | zone de Saint-Venant, $d \approx h$ | Exercice 6 |
| Isoler une pièce tenue par un tirant | effort de tirant le long du tirant, puis $\sigma = T/S$ | Exercice 7 |

# Ressources et liens

- [YouTube — hypothèses de la résistance des matériaux](https://www.youtube.com/results?search_query=hypoth%C3%A8ses+r%C3%A9sistance+des+mat%C3%A9riaux+poutre)
- [YouTube — principe de Saint-Venant et Navier-Bernoulli](https://www.youtube.com/results?search_query=principe+de+Saint-Venant+Navier-Bernoulli+RDM)
- [YouTube — modélisation des poutres, appuis et charges réparties](https://www.youtube.com/results?search_query=RDM+mod%C3%A9lisation+poutre+appuis+charge+r%C3%A9partie)
- [Wikipédia — Résistance des matériaux](https://fr.wikipedia.org/wiki/R%C3%A9sistance_des_mat%C3%A9riaux)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
