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
- **Interprétation.** On peut écrire le moment de $F$ avec le bras de levier $L$ de la forme non déformée ; l'exercice 2 chiffre l'erreur.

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

## Exercice 1 — Cette pièce est-elle une poutre ?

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

## Exercice 2 — Petites déformations : l'erreur sur le bras de levier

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

## Exercice 3 — Le pont roulant de l'atelier (exercice pivot : modélisation)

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
| Savoir si une pièce est une poutre | $L/h \geq 10$ (entre 5 et 10 : approché) | Exercice 1 |
| Justifier les petites déformations | $f/L \ll 1$, erreur $e \approx (f/L)^2/2$ | Exercice 2 |
| Modéliser une charge répartie | $Q = q\,\ell$ au milieu de $\ell$ | Les formules |
| Modéliser une liaison | appui simple $Y$ ; articulation $X$, $Y$ ; encastrement $X$, $Y$, $M$ | Les formules |
| Calculer les réactions | PFS : forces, puis moments en un appui | Exemple travaillé |
| Repérer où le modèle ne vaut pas | zone de Saint-Venant, $d \approx h$ | Exercice 3 |

# Ressources et liens

- [YouTube — hypothèses de la résistance des matériaux](https://www.youtube.com/results?search_query=hypoth%C3%A8ses+r%C3%A9sistance+des+mat%C3%A9riaux+poutre)
- [YouTube — principe de Saint-Venant et Navier-Bernoulli](https://www.youtube.com/results?search_query=principe+de+Saint-Venant+Navier-Bernoulli+RDM)
- [YouTube — modélisation des poutres, appuis et charges réparties](https://www.youtube.com/results?search_query=RDM+mod%C3%A9lisation+poutre+appuis+charge+r%C3%A9partie)
- [Wikipédia — Résistance des matériaux](https://fr.wikipedia.org/wiki/R%C3%A9sistance_des_mat%C3%A9riaux)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
