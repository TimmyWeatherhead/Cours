---
id: Timmy-MAT-3EM-TROT-001
titre: "Transformations du plan : la rotation"
niveau: debutant
classe: 3ème
filiere: [collège]
tags: [3eme, transformation, rotation, centre, angle, conservation, isométrie, engrenages, radians]
ordre: 13
resume: Un vieux parchemin explique comment trouver un trésor en partant d'un puits. Mais le puits a disparu depuis longtemps. Tout semble perdu, sauf pour quelqu'un qui connaît les rotations. Ce cours apprend à faire tourner une figure, à savoir ce qui change et ce qui ne change pas, et à retrouver le trésor.
---

> **Fil rouge 3 (géométrie)** · **Vient de** : [géométrie dans l'espace](12-geometrie-dans-l-espace.md), [théorème de Thalès](10-theoreme-de-thales.md) · **Sert à** : [algorithmique](14-algorithmique-programmation.md), [mouvement](../physique-chimie-3eme/02-mouvement-vitesse-referentiel.md)

> **Programme officiel** · Programme de mathématiques du cycle 4, classe de 3e (BO n° 31 du 30 juillet 2020) · transformations : rotation, effet sur les longueurs, les angles et les aires

**À la fin de ce cours, vous saurez :**

- donner le centre, l'angle et le sens d'une rotation (exercice 1) ;
- construire une image, sur un quadrillage ou avec un compas (exercices 2 et 3) ;
- dire ce qui est conservé (exercices 3 et 4) ;
- reconnaître les rotations d'une rosace ou d'un pavage (exercices 5 et 6) ;
- utiliser une rotation pour démontrer (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). La démonstration est repliée : vous pouvez la sauter, les exercices se font sans elle.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un clou, un angle, un sens

Punaisez une feuille sur un mur et faites-la tourner. La punaise ne bouge pas : c'est le **centre**. Tous les autres points tournent du **même angle**.

Pour décrire une rotation, il faut trois informations :

- le centre ;
- l'angle ;
- le sens : celui des aiguilles d'une montre, ou le sens inverse.

![Un drapeau et son image par un quart de tour autour du point O, dans le sens inverse des aiguilles d'une montre](img/tour-drapeau.svg)

**Sur le schéma.**

- **Point O.** Le centre, immobile.
- **Arcs orange.** Chaque point suit un cercle de centre O.
- **Interprétation.** Un point éloigné du centre parcourt un grand arc, un point proche un petit arc. L'angle est pourtant le même.

::: facile
La punaise est le centre : elle reste fixe.
La feuille tourne autour.
Tous les points tournent du même angle.
:::

## Tourner ne déforme pas

La feuille punaisée garde sa taille, sa forme et ses dessins. Une rotation **conserve** donc les longueurs, les angles et les aires. Seules la position et l'orientation changent.

::: facile
Un carré tourne : il reste un carré.
Son côté garde la même longueur.
Son aire reste la même.
:::

## Les autres transformations

- **Symétrie axiale.** On plie la feuille : la figure est retournée.
- **Translation.** On fait glisser : tout avance de la même longueur, dans la même direction.
- **Homothétie.** On agrandit ou on réduit à partir d'un point. C'est la seule de la liste qui change les longueurs, comme dans le [théorème de Thalès](10-theoreme-de-thales.md).
- **Symétrie centrale.** C'est une rotation d'un demi-tour.

::: facile
Plier : symétrie axiale.
Glisser : translation.
Tourner : rotation.
Agrandir : homothétie.
:::

# Les formules

## Construire l'image d'un point

Pour construire l'image $M'$ d'un point $M$ par une rotation de centre $O$ :

1. on trace le cercle de centre $O$ qui passe par $M$ ;
2. on mesure l'angle à partir de $[OM)$, dans le bon sens ;
3. le point $M'$ est à l'intersection du cercle et de la nouvelle demi-droite.

On a donc toujours :

$$OM' = OM$$

## Le quart de tour sur un quadrillage

Le centre est l'origine du repère. Pour un quart de tour dans le sens **inverse** des aiguilles d'une montre :

- le point (x ; y) a pour image (−y ; x).

Pour un demi-tour :

- le point (x ; y) a pour image (−x ; −y).

**Ce que cela représente.**

- **Données.** Le point (3 ; 4) : on avance de 3, on monte de 4.
- **Résultat.** Avec $x = 3$ et $y = 4$, l'image est (−4 ; 3) : on monte de 3 et on recule de 4.
- **Interprétation.** « Avancer » est devenu « monter », et « monter » est devenu « reculer ».

::: demonstration Une rotation conserve les longueurs

**Données.** Une rotation de centre $O$ envoie $A$ sur $A'$ et $B$ sur $B'$. Les points $O$, $A$ et $B$ ne sont pas alignés.

**On cherche.** À comparer les longueurs $AB$ et $A'B'$.

**Raisonnement.** Démonstration directe : on montre que deux triangles sont égaux.

**Étape 1, deux côtés égaux.** Par définition de la rotation, $OA' = OA$ et $OB' = OB$.

**Étape 2, l'angle entre ces côtés.** Les demi-droites $[OA)$ et $[OB)$ ont tourné du même angle, dans le même sens. L'écart entre elles n'a pas changé : l'angle en $O$ est le même dans les deux triangles.

**Étape 3, les triangles.** Les triangles $OAB$ et $OA'B'$ ont un angle égal, compris entre deux côtés égaux. Ils sont donc égaux, et leurs troisièmes côtés aussi.

**Conclusion.** $A'B' = AB$. Un segment de 5 cm a pour image un segment de 5 cm. Comme les triangles sont égaux, les angles et les aires sont conservés aussi.

**Source.** [Ministère de l'Éducation nationale, *Utiliser les notions de géométrie plane pour démontrer*, cycle 4, pages 2 et 4](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathgeoplanedocmaitre574312pdf-77673.pdf) : les cas d'égalité des triangles et le lien entre cercle et rotation.

:::

# Le lien dans le fil rouge

```mermaid
flowchart TB
    T["Homothétie et Thalès<br/>chapitre 10"] --> R["Rotation<br/>ce cours"]
    C["Repérage<br/>chapitre 12"] --> R
    R --> A["Dessiner avec un programme<br/>chapitre 14"]
    R --> M["Mouvement circulaire<br/>physique-chimie, chapitre 2"]
```

- **Avant.** Les coordonnées servent à repérer un point. Ici, elles servent à le déplacer.
- **Après.** Un [programme](14-algorithmique-programmation.md) dessine une rosace en répétant « avancer, tourner ».

# Exemple travaillé

**La situation.** Une grande roue porte 12 cabines, régulièrement espacées. Son rayon est de 20 m. Elle fait un tour en 6 minutes, dans le sens des aiguilles d'une montre. Vous montez tout en bas. Où serez-vous dans 2 minutes ? Quelle distance aurez-vous parcourue ?

**Étape 1, l'angle entre deux cabines.** $360 \div 12 = 30°$.

**Étape 2, l'angle parcouru en 2 minutes.** Deux minutes sont un tiers de 6 minutes : $360 \div 3 = 120°$.

**Étape 3, la position.** $120 \div 30 = 4$ : vous êtes à la place qu'occupait, au départ, la quatrième cabine devant vous.

**Étape 4, la distance.** Un tour complet mesure $2 \times \pi \times 20 \approx 126$ m. Un tiers fait environ **42 m**.

**Étape 5, ce qui n'a pas changé.** Vous êtes toujours à 20 m du centre. Et la cabine reste droite, heureusement : elle est suspendue. Elle ne fait donc **pas** une rotation autour du centre. Seul son point d'accroche en fait une.

![Une grande roue de 12 cabines : le point d'accroche tourne de 120 degrés, soit 4 cabines](img/tour-roue.svg)

**Sur le schéma.**

- **Cabine bleue.** Votre départ, en bas.
- **Cabine orange.** Votre position après 2 minutes.
- **Interprétation.** Les cabines suspendues gardent la même orientation : elles se déplacent comme dans une translation le long d'un cercle.

```python run
from math import pi

cabins, radius, lap = 12, 20, 6
for minutes in (0.5, 1, 2, 3, 6):
    angle = 360 * minutes / lap
    path = 2 * pi * radius * angle / 360
    print(f"{minutes:g} min : {angle:.0f}°,".replace(".", ","),
          f"{angle * cabins / 360:.0f} cabine(s), {path:.0f} m")
```

# Pièges classiques

> **Piège classique** : oublier le sens.
>
> **Copie fautive.** « C'est une rotation de 90°. »
>
> **Diagnostic.** Il existe deux quarts de tour, et ils ne donnent pas la même image.
>
> **Correction.** On précise le centre, l'angle **et** le sens.

> **Piège n°2** : tourner autour du mauvais point.
>
> **Copie fautive.** La figure tourne autour de son propre centre.
>
> **Diagnostic.** Le centre de la rotation est souvent en dehors de la figure.
>
> **Correction.** On trace un segment du centre donné vers chaque sommet.

> **Piège n°3** : confondre rotation et symétrie.
>
> **Copie fautive.** « La lettre F retournée est une rotation. »
>
> **Diagnostic.** Un F vu dans un miroir ne s'obtient jamais en tournant.
>
> **Correction.** Si la figure est retournée, il y a eu une symétrie axiale.

> **Piège n°4** : croire que les points éloignés tournent plus.
>
> **Copie fautive.** « Le bout de l'aiguille tourne d'un plus grand angle que son milieu. »
>
> **Diagnostic.** Il parcourt une plus grande **distance**.
>
> **Correction.** L'angle est le même pour tous les points.

> **Piège n°5** : se tromper de signe sur le quadrillage.
>
> **Copie fautive.** « (3 ; 4) devient (4 ; 3). »
>
> **Diagnostic.** Échanger les coordonnées sans changer de signe donne une symétrie.
>
> **Correction.** Dans le sens inverse des aiguilles : (−4 ; 3).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — L'horloge

**Difficulté : 1/5**

**Énoncé.** On regarde les aiguilles d'une horloge.

1. De quel angle tourne la grande aiguille en 60 minutes ? en 15 minutes ? en 5 minutes ?
2. De quel angle tourne la petite aiguille en une heure ?
3. Quel est le centre de ces rotations ?

**Solution**

1. 360°, puis 90°, puis 30°.
2. Elle fait un tour en 12 heures : $360 \div 12 = 30°$.
3. Le centre du cadran.

## Exercice 2 — Sur le quadrillage

**Difficulté : 2/5**

**Énoncé.** Le centre est l'origine du repère.

1. Donnez l'image de (3 ; 4) par un quart de tour dans le sens inverse des aiguilles.
2. Donnez l'image de (−2 ; 5) par un demi-tour.
3. Donnez l'image de (1 ; 2) par un quart de tour dans le sens des aiguilles. Aidez-vous d'un dessin.

**Solution**

1. (−4 ; 3).
2. (2 ; −5).
3. (2 ; −1). Pour vérifier, on fait tourner ce point dans l'autre sens : (2 ; −1) redonne (1 ; 2).

## Exercice 3 — Le rectangle qui pivote

**Difficulté : 3/5**

**Énoncé.** Un rectangle $OABC$ a pour dimensions $OA = 8$ cm et $OC = 5$ cm. On le fait tourner de 90° autour de $O$.

1. Quelles sont les dimensions de l'image ? son aire ? son périmètre ?
2. Quelle est la longueur de la diagonale $[OB]$ ? et celle de son image ?
3. Quelle distance parcourt le point $A$ ? et le point $C$ ?

**Solution**

1. Tout est conservé : 8 cm sur 5 cm, 40 cm² et 26 cm.
2. $\sqrt{64 + 25} = \sqrt{89} \approx 9{,}4$ cm, pour les deux.
3. Un quart de cercle. Pour $A$ : $2 \times \pi \times 8 \div 4 \approx 12{,}6$ cm. Pour $C$ : $2 \times \pi \times 5 \div 4 \approx 7{,}9$ cm. L'angle est le même, pas la distance.

## Exercice 4 — Les vitesses du vélo

**Difficulté : 3/5**

**Énoncé.** Le grand plateau d'un vélo a 44 dents. Le pignon de la roue arrière a 11 dents. Une chaîne les relie. Un tour de roue fait avancer de 2,10 m.

1. Vous faites un tour de pédale. Combien de dents passent ? Combien de tours fait la roue arrière ?
2. De quelle distance avancez-vous ?
3. Vous passez sur un pignon de 22 dents. Que devient cette distance ?
4. Pour une montée, quel pignon choisir ?

**Solution**

1. 44 dents passent : $44 \div 11 = 4$ tours.
2. $4 \times 2{,}10 = 8{,}40$ m.
3. $44 \div 22 = 2$ tours, donc **4,20 m**.
4. Le **22 dents** : on avance moins à chaque tour de pédale, mais on force moins.

## Exercice 5 — Rosaces et étoiles

**Difficulté : 3/5**

**Énoncé.** Pour chaque figure, trouvez le plus petit angle de rotation, autour du centre, qui la laisse inchangée.

1. Un triangle équilatéral.
2. Un carré.
3. Une étoile à 5 branches.
4. Une rosace qui répète 8 fois le même motif.
5. Une figure est inchangée par une rotation de 40°. Combien de fois le motif se répète-t-il au moins ?

**Solution**

1. $360 \div 3 = 120°$.
2. 90°.
3. 72°.
4. 45°.
5. $360 \div 40 = 9$ fois.

## Exercice 6 — Carreler sans trou

**Difficulté : 4/5**

**Énoncé.** On veut couvrir un sol avec des carreaux identiques. Leur forme est un polygone régulier : tous les côtés et tous les angles sont égaux. Autour d'un sommet commun, les angles doivent faire 360° au total.

| Polygone | triangle | carré | pentagone | hexagone | octogone |
|---|---|---|---|---|---|
| Angle | 60° | 90° | 108° | 120° | 135° |

1. Combien de triangles peut-on placer autour d'un point ? Combien de carrés ?
2. Est-ce possible avec des pentagones ?
3. Quels polygones du tableau conviennent ?
4. Un polygone régulier de plus de 6 côtés peut-il convenir ?
5. On mélange les formes : deux octogones se touchent en un sommet. Quel carreau comble le trou ?

**Solution**

1. $360 \div 60 = 6$ triangles et $360 \div 90 = 4$ carrés.
2. $360 \div 108 \approx 3{,}3$ : **non**. Avec trois, il reste un trou. Avec quatre, ils se chevauchent.
3. Le triangle, le carré et l'hexagone. Les abeilles utilisent l'hexagone.
4. **Non** : ses angles dépassent 120°. Il en faudrait donc moins de 3, et deux carreaux ne ferment pas le tour.
5. $360 - 2 \times 135 = 90°$ : un **carré**. Ce carrelage se voit dans beaucoup de vieilles cuisines.

![Trois hexagones se rejoignent sans trou, alors que trois pentagones laissent un trou de 36 degrés](img/tour-pavage.svg)

**Sur le schéma.**

- **À gauche.** $3 \times 120 = 360°$ : le tour est complet.
- **À droite.** $3 \times 108 = 324°$ : il manque 36°.
- **Interprétation.** Un seul calcul d'angle décide de tout le carrelage.

## Exercice 7 — Le trésor sans le puits (exercice pivot : invariant)

**Difficulté : 5/5**

**Rappel.** Quand une lettre disparaît d'un calcul, le résultat ne dépend pas du choix de départ. Voir [calcul littéral](05-developper-factoriser-identites-remarquables.md).

**Énoncé.** Un parchemin raconte : « Sur l'île, il y a un puits, un chêne et un pin.

Prends une corde du chêne jusqu'au puits. Fais-la tourner d'un quart de tour autour du chêne, dans le sens inverse des aiguilles : plante un piquet au bout.

Prends une autre corde, du pin jusqu'au puits. Fais-la tourner d'un quart de tour autour du pin, dans le sens des aiguilles : plante un second piquet. Le trésor est au milieu des deux piquets. »

Le chêne et le pin sont toujours là. Le puits a disparu.

1. On place le chêne en (0 ; 0) et le pin en (10 ; 0). Supposez que le puits était en (4 ; 6). Trouvez les deux piquets, puis le trésor.
2. Recommencez avec un puits en (2 ; 3).
3. Que remarquez-vous ? Est-ce une preuve ?
4. On place le puits en (x ; y). Donnez les coordonnées du premier piquet.
5. Le second piquet a pour coordonnées (10 + y ; 10 − x). Vérifiez cette formule avec la question 1, puis calculez le milieu des deux piquets.
6. Où faut-il creuser ? Expliquez comment trouver l'endroit sans repère, avec une corde et le chêne et le pin.

**Solution**

1. Premier piquet : (−6 ; 4). Pour le second, on part du pin : le puits est 6 pas à gauche et 6 pas au-dessus. Après un quart de tour dans le sens des aiguilles, il passe 6 pas à droite et 6 pas au-dessus : (16 ; 6). Le milieu est **(5 ; 5)**.

2. Premier piquet : (−3 ; 2). Le puits est 8 pas à gauche et 3 pas au-dessus du pin. Il passe 3 pas à droite et 8 pas au-dessus : (13 ; 8). Le milieu est encore **(5 ; 5)**.

3. Le trésor n'a pas bougé. Deux exemples donnent une **idée**, pas une preuve.

4. C'est la formule du quart de tour : **(−y ; x)**.

5. Avec x = 4 et y = 6, on trouve bien (16 ; 6). Le milieu a pour coordonnées les moyennes :

$$\frac{-y + 10 + y}{2} = 5$$

$$\text{et de même} \quad \frac{x + 10 - x}{2} = 5$$

Les lettres ont disparu : c'est une preuve, valable pour **tous** les puits.

6. On creuse en (5 ; 5). On va au milieu entre le chêne et le pin. On tourne d'un quart de tour, et l'on marche encore la **moitié** de la distance entre les deux arbres.

![Deux puits différents donnent des piquets différents, mais le même trésor au point 5 ; 5](img/tour-tresor.svg)

**Sur le schéma.**

- **En bleu.** Le puits de la question 1 et ses deux piquets.
- **En orange.** Le puits de la question 2 et ses deux piquets.
- **Interprétation.** Les piquets changent, leur milieu ne bouge pas.

```python run
def treasure(x, y, pine=10):
    first = (-y, x)
    second = (pine + y, pine - x)
    middle = ((first[0] + second[0]) / 2, (first[1] + second[1]) / 2)
    return first, second, middle


for well in ((4, 6), (2, 3), (-7, 1), (100, -40)):
    first, second, middle = treasure(*well)
    print(f"puits ({well[0]} ; {well[1]}) :",
          f"piquets ({first[0]} ; {first[1]})",
          f"et ({second[0]} ; {second[1]}),",
          f"trésor ({middle[0]:.0f} ; {middle[1]:.0f})")
```

**La leçon.** Quand une information manque, on lui donne un nom et l'on continue. Parfois, elle disparaît toute seule : on n'en avait pas besoin.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses.

1. Quelles sont les trois informations qui définissent une rotation ?
2. Un segment mesure 7 cm. Combien mesure son image par une rotation de 50° ?
3. Quelle est l'image de (2 ; 1) par un quart de tour de centre l'origine, dans le sens inverse des aiguilles ?
4. Quel est le plus petit angle de rotation qui laisse un hexagone régulier inchangé ?
5. Cette question vient du chapitre 12. Un cylindre a une base de 20 cm² et une hauteur de 6 cm. Quel est son volume ?

**Solution**

1. **Le centre, l'angle et le sens.** À revoir : [Un clou, un angle, un sens](#un-clou-un-angle-un-sens).
2. **7 cm.** À revoir : [Tourner ne déforme pas](#tourner-ne-deforme-pas).
3. **(−1 ; 2).** À revoir : [Le quart de tour sur un quadrillage](#le-quart-de-tour-sur-un-quadrillage).
4. **60°.** À revoir : [l'exercice 5](#exercice-5-rosaces-et-etoiles).
5. **120 cm³.** À revoir : [géométrie dans l'espace](12-geometrie-dans-l-espace.md).

## L'essentiel

- Une rotation est définie par un centre, un angle et un sens.
- Le centre ne bouge pas. Chaque point reste à la même distance du centre.
- Les longueurs, les angles et les aires sont conservés.
- Un demi-tour est une symétrie centrale.
- Pour un quart de tour sur le quadrillage, (x ; y) devient (−y ; x).
- Un motif répété $n$ fois autour d'un point tourne de $360 \div n$ degrés.
- Image mentale : une feuille punaisée au mur. Elle tourne, mais ne se déforme pas.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Décrire une rotation | centre, angle, sens | Exercice 1 |
| Trouver une image | compas et rapporteur, ou quadrillage | Exercice 2 |
| Calculer une distance parcourue | part du cercle | Exercice 3 |
| Passer d'une roue à l'autre | le même nombre de dents passe | Exercice 4 |
| Trouver l'angle d'une rosace | 360 ÷ nombre de motifs | Exercice 5 |
| Tester un pavage | somme des angles autour d'un point | Exercice 6 |

# Ressources et liens

## Sources du cours

- [Ministère de l'Éducation nationale, *Utiliser les notions de géométrie plane pour démontrer*, ressource de mathématiques du cycle 4](https://eduscol.education.gouv.fr/sites/default/files/document/ra16c4mathgeoplanedocmaitre574312pdf-77673.pdf) : transformations, frises, pavages et rosaces.

## Vidéos et liens

- [Vidéo — Yvan Monka : les transformations, le cours, première partie](https://youtu.be/4hACSwA1cn4)
- [Vidéo — Yvan Monka : les homothéties, le cours, seconde partie](https://youtu.be/rM73EdeggJM)
- [Annuaire des ressources du niveau 3e](../../mathematiques/parcours/ressources.md)
