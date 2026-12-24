---
id: Timmy-PHY-ENE-TENE-001
titre: Travail d'une force et énergie potentielle de pesanteur
niveau: intermediaire
classe: Première
filiere: [lycée]
tags: [premiere, travail, joule, produit scalaire, poids, énergie potentielle, force conservative]
metiers: [Conception mécanique et calcul, Automatisme, Méthodes]
ordre: 2
resume: Quand on tire un chariot ou qu'on soulève une charge, la force transfère de l'énergie. Le travail calcule cette énergie, en joules, avec la force, la distance et l'angle. Pour le poids, seule la différence d'altitude compte ; c'est ce qui permet de définir l'énergie potentielle de pesanteur.
---

> **Fil rouge 3 (énergie & puissance)** · **Vient de** : [formes d'énergie et conversions](energies-conversions.md) (3ème) · outil mathématique : [produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md) · **Sert à** : [énergie cinétique et énergie mécanique](energie-cinetique-potentielle.md) (1ère), [puissance et rendement](puissance-rendement.md) (Tle)

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · « L'énergie : conversions et transferts », partie « Aspects énergétiques des phénomènes mécaniques » : travail d'une force constante, forces conservatives et non conservatives, énergie potentielle de pesanteur

**À la fin de ce cours, vous saurez :**

- calculer le travail d'une force constante, même inclinée (exercices 1, 2 et 5) ;
- dire si un travail est moteur, nul ou résistant (exercices 1, 3 et 5) ;
- calculer le travail du poids et une énergie potentielle de pesanteur (exercices 3 et 4) ;
- additionner les travaux de toutes les forces (exercices 5 et 6) ;
- comparer l'énergie demandée par deux trajectoires (exercice 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Le travail, une énergie transférée par une force

<!-- zone-niveau travail-transfert : 3ème → Première -->
::: niveau 3ème
En 3e, on modélise une action mécanique par une **force** : elle a une direction, un sens et une valeur en newtons (N). On sait aussi que l'énergie, en joules (J), passe d'un objet à un autre et change de forme sans disparaître.

Ce cours calcule **combien** d'énergie une force donne à un objet en le déplaçant. Un opérateur tire un chariot, un vérin pousse une pièce, un pont roulant soulève une charge. Chaque fois, la force déplace l'endroit où elle s'applique et de l'énergie passe à l'objet. Cette énergie s'appelle le **travail** de la force. Il est défini en Première.

Exemple du cours (exercice 3) : un opérateur monte une caisse de 40 kg de 1,5 m, à vitesse constante. Le poids de la caisse vaut $P = m \times g = 40 \times 9{,}81 = 392{,}4$ N. L'opérateur exerce vers le haut une force de même valeur. Il donne à la caisse $392{,}4 \times 1{,}5 = 588{,}6$ J : c'est le travail de sa force.

Le poids d'une pièce posée sur une étagère ne travaille pas, car rien ne bouge. Et la force ne travaille pas toujours en entier : seule compte sa part **dans le sens du déplacement** (partie suivante).
:::

::: niveau Seconde
En Seconde, une action mécanique est modélisée par une force, représentée par un vecteur. L'énergie, en joules (J), est connue depuis le collège sous plusieurs formes.

Ce cours de Première calcule **combien** d'énergie une force transfère. Un opérateur tire un chariot, un vérin pousse une pièce, un pont roulant soulève une charge. Chaque fois, la force déplace son point d'application et transfère de l'énergie à l'objet étudié, le **système**. Cette énergie s'appelle le **travail** de la force.

Exemple du cours (exercice 3) : un opérateur monte une caisse de 40 kg de 1,5 m, à vitesse constante. D'après le principe d'inertie, sa force compense le poids $P = m \times g = 40 \times 9{,}81 = 392{,}4$ N. Elle est verticale, vers le haut, de valeur 392,4 N. Elle transfère à la caisse $392{,}4 \times 1{,}5 = 588{,}6$ J.

Le poids d'une pièce posée sur une étagère ne travaille pas, car rien ne bouge. Et la force ne travaille pas toujours entièrement : seule compte sa part **le long du déplacement**.
:::

::: niveau Première
En 3e, on a suivi l'énergie le long d'une chaîne d'énergie et fait des bilans en joules, sans parler des forces. Il faut maintenant savoir **combien** d'énergie une force transfère.

Un opérateur tire un chariot, un vérin pousse une pièce, un pont roulant soulève une charge. Chaque fois, la force déplace son point d'application et transfère de l'énergie à l'objet étudié, le **système**. Cette énergie s'appelle le **travail** de la force. Elle s'exprime en joules (J).

Une force ne travaille que si son point d'application se déplace. Le poids d'une pièce posée sur une étagère ne travaille pas : rien ne bouge. Et la force ne travaille pas toujours entièrement : seule compte sa part **le long du déplacement**.
:::

::: facile
Une force qui fait avancer un objet lui donne de l'énergie.
Cette énergie s'appelle le **travail** de la force.
Le travail se mesure en joules.
Si l'objet reste immobile, le travail de la force est nul.
:::

## Seule la composante le long du déplacement travaille

<!-- zone-niveau composante-utile : 3ème → Première -->
::: niveau 3ème
Exemple du cours (exercice 2) : un opérateur tire un chariot sur un sol horizontal, sur 5,0 m, avec une sangle inclinée de 30° au-dessus de l'horizontale. Sa force vaut 150 N, mais elle tire à la fois **vers l'avant** et **vers le haut**. On peut la remplacer par deux forces qui, ensemble, ont le même effet :

- une force horizontale, dans le sens du déplacement, de valeur ≈ 129,9 N : elle fait avancer le chariot, elle travaille ;
- une force verticale, de valeur 75 N : elle soulage le sol mais ne fait pas avancer le chariot, elle ne travaille pas.

Le travail vaut la part utile multipliée par la longueur du déplacement : $129{,}9 \times 5{,}0 = 649{,}5$ J. Si la sangle tirait à l'horizontale, il vaudrait $150 \times 5{,}0 = 750$ J.

Les deux valeurs viennent du [triangle rectangle](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md), vu en 3e : $150 \times \cos 30° \approx 129{,}9$ N et $150 \times \sin 30° = 75$ N. Couper une force en deux parts n'est pas au programme de 3e : cela sert en Première.
:::

::: niveau Seconde
Un opérateur tire un chariot avec une sangle inclinée d'un angle $\theta$ (la lettre grecque thêta) au-dessus de l'horizontale. On écrit le vecteur force $\vec{F}$ comme la somme de deux vecteurs, ses **composantes** :

- la composante **le long du déplacement**, de valeur $F \cos \theta$. Dans le triangle rectangle, c'est le côté adjacent à $\theta$. Elle fait avancer le chariot, elle travaille ;
- la composante **perpendiculaire au déplacement**, de valeur $F \sin \theta$, le côté opposé à $\theta$. Elle soulage le sol mais ne fait pas avancer le chariot, elle ne travaille pas.

Exemple du cours (exercice 2) : avec $F = 150$ N et $\theta = 30°$, la composante utile vaut $150 \times \cos 30° \approx 129{,}9$ N. L'autre vaut $150 \times \sin 30° = 75$ N. Sur 5,0 m, le travail vaut $129{,}9 \times 5{,}0 = 649{,}5$ J, contre 750 J pour une traction horizontale.

En Première, ce calcul s'appelle le [produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md) du vecteur force par le vecteur déplacement $\overrightarrow{AB}$.
:::

::: niveau Première
Un opérateur tire un chariot avec une sangle inclinée d'un angle $\theta$ (la lettre grecque thêta) au-dessus de l'horizontale. On décompose la force $\vec{F}$ en deux **composantes** :

- la composante **le long du déplacement**, de valeur $F \cos \theta$ : elle fait avancer le chariot, elle travaille ;
- la composante **perpendiculaire au déplacement**, de valeur $F \sin \theta$ : elle soulage le sol mais ne fait pas avancer le chariot, elle ne travaille pas.

Le travail vaut la composante utile multipliée par la longueur du déplacement. C'est exactement le [produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md) du vecteur force par le vecteur déplacement $\overrightarrow{AB}$, vu en mathématiques.
:::

![Chariot tiré par une sangle inclinée de 30° : la composante F cos θ, le long du déplacement AB, travaille ; la composante F sin θ, perpendiculaire, ne travaille pas](img/trv-composantes.svg)

::: facile
Une sangle tire un chariot vers le haut et vers l'avant.
Seule la partie qui tire vers l'avant fait avancer le chariot.
Cette partie donne de l'énergie au chariot.
La partie qui tire vers le haut soulage seulement le sol.
:::

## Travail moteur, travail résistant

<!-- zone-niveau signe-travail : 3ème → Première -->
::: niveau 3ème
Le travail d'une force peut être positif, nul ou négatif. Tout dépend de l'angle entre la flèche de la force et le sens du déplacement :

- si l'angle est **aigu** (moins de 90°), la force aide le mouvement : elle donne de l'énergie à l'objet, son travail est **moteur**, positif ;
- si l'angle est **droit** (90°), la force tire sur le côté : elle ne donne ni ne retire d'énergie, son travail est **nul** ;
- si l'angle est **obtus** (plus de 90°), la force freine le mouvement : elle retire de l'énergie à l'objet, son travail est **résistant**, négatif.

Le vérin qui pousse une pièce a un travail moteur. L'action du sol sur le chariot, perpendiculaire au déplacement, a un travail nul.

Exemple du cours (exercice 6) : une pièce glisse sur 3,0 m le long d'une rampe, et un frottement de 20 N la freine. Il lui retire $20 \times 3{,}0 = 60$ J : son travail vaut −60 J. Cette énergie n'a pas disparu : elle est convertie en énergie thermique, et la pièce et la rampe chauffent un peu.
:::

::: niveau Seconde
Le signe du travail dépend de l'angle $\theta$ entre la force et le déplacement, donc du sens de la composante de la force le long du déplacement :

- si $\theta < 90°$, cette composante a le sens du déplacement, la force aide le mouvement : le travail est **moteur**, positif ;
- si $\theta = 90°$, cette composante est nulle : le travail est **nul** ;
- si $\theta > 90°$, cette composante est de sens opposé au déplacement, la force s'oppose au mouvement : le travail est **résistant**, négatif.

Le vérin qui pousse une pièce a un travail moteur. La **réaction normale** d'un sol horizontal, l'action du sol perpendiculaire à sa surface, a un travail nul.

Exemple du cours (exercice 6) : une pièce glisse de 3,0 m sur une rampe. Un frottement de 20 N, opposé au mouvement ($\theta = 180°$), la freine. Son travail vaut $-20 \times 3{,}0 = -60$ J : il retire de l'énergie à la pièce.
:::

::: niveau Première
Le signe du travail dépend de l'angle $\theta$ entre la force et le déplacement :

- si $\theta < 90°$, la force aide le mouvement : le travail est **moteur**, positif ;
- si $\theta = 90°$, la force est perpendiculaire au déplacement : le travail est **nul** ;
- si $\theta > 90°$, la force s'oppose au mouvement : le travail est **résistant**, négatif.

Le vérin qui pousse une pièce a un travail moteur. Un frottement opposé au mouvement a un travail résistant : il retire de l'énergie au système. La **réaction normale** d'un sol horizontal, l'action du sol perpendiculaire à sa surface, a un travail nul.
:::

![Trois cas : θ < 90°, travail moteur positif ; θ = 90°, travail nul ; θ > 90°, travail résistant négatif](img/trv-signe.svg)

::: facile
Une force qui aide le mouvement a un travail positif.
Une force qui freine le mouvement a un travail négatif.
Une force qui tire sur le côté a un travail nul.
:::

## Le travail du poids et l'énergie potentielle

<!-- zone-niveau poids-energie-potentielle : 3ème → Première -->
::: niveau 3ème
Le poids est l'action à distance de la Terre. Il est vertical, vers le bas, de valeur $P = m \times g$, avec $g = 9{,}81$ N/kg. Exemple du cours : un pont roulant soulève de 2,0 m une charge de 250 kg, puis la déplace à l'horizontale de 6,0 m. Le poids vaut $250 \times 9{,}81 = 2\,452{,}5$ N.

- Pendant la montée, le poids s'oppose au déplacement : son travail vaut $-2\,452{,}5 \times 2{,}0 = -4\,905$ J.
- Pendant le déplacement horizontal, le poids est perpendiculaire au déplacement : son travail est nul, la hauteur ne change pas.

Pour le poids, seule compte donc la **différence de hauteur** entre le départ et l'arrivée. Monter la charge de 2,0 m par une pente droite ou par un escalier donne le même travail du poids, −4 905 J.

Les 4 905 J fournis contre le poids ne sont pas perdus. La charge les garde tant qu'elle reste en hauteur, et les rend quand elle redescend. C'est l'énergie de position, une énergie potentielle. Le lycée la nomme **énergie potentielle de pesanteur** et la calcule avec $E_{pp} = m \times g \times z$, où $z$ est l'altitude.
:::

::: niveau Seconde
Le poids $\vec{P} = m \, \vec{g}$ est vertical, vers le bas, de valeur $P = m \times g$, avec $g = 9{,}81$ N/kg. Sur un déplacement horizontal, il est perpendiculaire au déplacement : son travail est nul. Sur un déplacement vertical, il travaille.

On repère l'altitude $z$ sur un axe vertical orienté vers le haut. Entre deux points $A$ et $B$, le travail du poids ne dépend que de la **différence d'altitude**, pas du chemin suivi. Dans un escalier, il est nul sur chaque palier et dépend seulement de la hauteur de chaque marche.

Exemple du cours : un pont roulant soulève une charge de 250 kg, de poids $250 \times 9{,}81 = 2\,452{,}5$ N, de $z = 0$ à $z = 2{,}0$ m. Il la déplace ensuite à l'horizontale de 6,0 m. Le travail du poids vaut $-2\,452{,}5 \times 2{,}0 = -4\,905$ J pendant la montée et 0 J ensuite.

Ces 4 905 J sont stockés grâce à la hauteur : c'est l'**énergie potentielle de pesanteur** $E_{pp}$, l'énergie de position du collège. En Première, on dit que le poids est une **force conservative**.
:::

::: niveau Première
Le poids est une force particulière. Sur un déplacement horizontal, il est perpendiculaire au déplacement : son travail est nul. Sur un déplacement vertical, il travaille.

Entre un point $A$ et un point $B$, par une pente droite ou par un escalier, son travail ne dépend que de la **différence d'altitude**, pas du chemin suivi. On dit que le poids est une **force conservative**. Un frottement ne l'est pas : son travail dépend de la longueur du chemin.

On associe alors à chaque altitude une énergie stockée, l'**énergie potentielle de pesanteur** $E_{pp}$. Soulever une charge lui fait gagner de l'énergie potentielle ; la laisser descendre lui en fait perdre. En 3ème, on l'appelait énergie de position.
:::

![Deux chemins de A à B, la pente droite et l'escalier : le travail du poids vaut m g (zA − zB) par les deux, car sur les paliers il est nul](img/trv-chemin.svg)

Le schéma suivant résume le signe du travail.

```mermaid
flowchart TB
    F["Force constante F"] --> D["Déplacement AB"]
    D --> A{"Angle θ entre<br/>F et AB"}
    A -->|"θ < 90°"| M["Travail moteur<br/>W > 0"]
    A -->|"θ = 90°"| N["Travail nul"]
    A -->|"θ > 90°"| R["Travail résistant<br/>W < 0"]
```

> **À retenir** : le travail d'une force est l'énergie qu'elle transfère le long d'un déplacement. Il est moteur, nul ou résistant selon l'angle. Le travail du poids ne dépend que de la différence d'altitude, ce qui définit l'énergie potentielle de pesanteur.

::: facile
Le poids tire toujours vers le bas.
Pour le poids, seule la hauteur compte.
Par la pente ou par l'escalier, le résultat est le même.
Un objet en hauteur garde de l'énergie : l'**énergie potentielle**.
:::

# Les formules

Dans tout le cours, l'objet se déplace sans tourner : tous ses points ont le même déplacement. On néglige l'action de l'air.

## Le travail d'une force constante

Une force est **constante** quand elle garde la même direction, le même sens et la même valeur. Si son point d'application va de $A$ à $B$, son travail est le produit scalaire de la force par le vecteur déplacement :

$$W_{AB}(\vec{F}) = \vec{F} \cdot \overrightarrow{AB} = F \times AB \times \cos \theta$$

- $F$ est la valeur de la force, en newtons (N) ;
- $AB$ est la longueur du déplacement, en mètres (m) ;
- $\theta$ est l'angle entre la force et le déplacement, de 0° à 180° ;
- $W$ est le travail, en joules (J).

Par exemple, une force de 1 N qui se déplace de 1 m dans son propre sens travaille de 1 J.

**Ce que cela représente.**

- **Données.** Une traction de 150 N inclinée de 30°, sur un déplacement horizontal de 5,0 m.
- **Méthode.** On multiplie la composante le long du déplacement par la longueur : $W = 150 \times \cos 30° \times 5{,}0$.
- **Résultat.** $W \approx 649{,}5$ J, contre 750 J pour une traction horizontale.
- **Interprétation.** Plus la sangle est inclinée, moins la traction travaille : à 90°, le travail est nul.

![Courbe W = 750 cos θ : 750 J à 0°, ≈ 649,5 J à 30°, 0 J à 90°](img/trv-graphe-ex1.svg)

::: demonstration Seule la composante le long du déplacement compte

**Données.** Une force constante $\vec{F}$ fait un angle $\theta$ avec le déplacement $\overrightarrow{AB}$. Par définition, son travail est le produit scalaire $\vec{F} \cdot \overrightarrow{AB}$.

**On cherche.** Le travail avec $F$, $AB$ et $\theta$.

**Raisonnement.** Démonstration directe : on choisit un repère orthonormé dont le premier axe suit le déplacement, puis on calcule le produit scalaire en coordonnées.

**Étape 1, les coordonnées.** Le déplacement suit le premier axe : $\overrightarrow{AB}(AB \,;\, 0)$. La force a une composante sur chaque axe : $\vec{F}(F \cos \theta \,;\, F \sin \theta)$.

**Étape 2, le produit scalaire.**

:::: calcul Produit scalaire en coordonnées
- [3] On multiplie les premières coordonnées entre elles, puis les secondes, et on additionne :

  $$\vec{F} \cdot \overrightarrow{AB} = F \cos \theta \times AB + F \sin \theta \times 0$$

- [4] Le second terme est nul : la composante perpendiculaire ne travaille pas.
- [1] Il reste la composante utile multipliée par la longueur :

  $$W_{AB}(\vec{F}) = F \times AB \times \cos \theta$$

::::

**Conclusion.** Le travail, en joules, ne contient que $F \cos \theta$. Son signe est celui du cosinus : positif sous 90°, nul à 90°, négatif au-delà.

**Source.** [Étienne Parizot, *Mécanique et énergie*, cours de physique de première année de médecine, université Paris 7, pages 7 à 9, pour la définition du travail](https://apc.u-paris.fr/~parizot/documents/enseignement/PCEM_2006_2007/PCEM_Physique_4_EP.pdf)

:::

## Le travail du poids

On repère l'altitude $z$ sur un axe vertical orienté **vers le haut**. Le travail du poids entre $A$ et $B$ vaut :

$$W_{AB}(\vec{P}) = m \times g \times (z_A - z_B)$$

- $m$ est la masse, en kg ;
- $g$ est l'intensité de la pesanteur, 9,81 N/kg ; elle est la même partout dans l'atelier ;
- $z_A$ et $z_B$ sont les altitudes de départ et d'arrivée, en m.

Le travail est positif quand l'objet descend ($z_A > z_B$) et négatif quand il monte.

Par exemple, un outil de 1 kg qui descend de 2 m donne $1 \times 9{,}81 \times 2 = 19{,}62$ J.

**Ce que cela représente.**

- **Données.** Une charge de 250 kg monte de $z_A = 0$ à $z_B = 2{,}0$ m.
- **Méthode.** On prend l'altitude de départ moins celle d'arrivée : $W = 250 \times 9{,}81 \times (0 - 2{,}0)$.
- **Résultat.** $W = -4\,905$ J : le travail est résistant.
- **Interprétation.** Un détour ne change rien, tant que le départ et l'arrivée restent aux mêmes altitudes.

::: demonstration Le travail du poids ne dépend pas du chemin

**Données.** Un objet de masse $m$ va de $A$ à $B$. L'axe $x$ est horizontal, l'axe $z$ vertical vers le haut, dans un repère orthonormé. Le poids est constant.

**On cherche.** Le travail du poids, en ligne droite puis par un chemin quelconque.

**Raisonnement.** Raisonnement par disjonction de cas : on calcule le travail sur un segment, puis on additionne sur les segments d'un chemin.

**Étape 1, les coordonnées.** Le poids est vertical, vers le bas : $\vec{P}(0 \,;\, -m \, g)$. Le déplacement est $\overrightarrow{AB}(x_B - x_A \,;\, z_B - z_A)$.

**Cas 1, en ligne droite.** Le travail est le produit scalaire :

$$W_{AB}(\vec{P}) = 0 \times (x_B - x_A) - m \, g \, (z_B - z_A)$$

Le premier terme est nul, et $-(z_B - z_A) = z_A - z_B$ :

$$W_{AB}(\vec{P}) = m \, g \, (z_A - z_B)$$

**Cas 2, par un chemin quelconque.** On découpe le chemin en petits segments, de $A$ à $C$, puis de $C$ à $D$, jusqu'à $B$. Pour deux segments, les travaux s'ajoutent :

$$m \, g \, (z_A - z_C) + m \, g \, (z_C - z_B) = m \, g \, (z_A - z_B)$$

L'altitude intermédiaire $z_C$ disparaît. Il en va de même avec autant de segments que l'on veut, donc aussi pour une courbe découpée en segments très petits.

**Conclusion.** Le travail du poids, en joules, ne dépend que des altitudes de départ et d'arrivée : le poids est une force conservative.

**Source.** [Étienne Parizot, *Mécanique et énergie*, première année de médecine, université Paris 7, pages 10 et 22, pour le travail du poids](https://apc.u-paris.fr/~parizot/documents/enseignement/PCEM_2006_2007/PCEM_Physique_4_EP.pdf)

:::

## L'énergie potentielle de pesanteur

Un objet de masse $m$ à l'altitude $z$ possède l'énergie potentielle de pesanteur $E_{pp}$, en joules. On choisit qu'elle est nulle à l'altitude $z = 0$ :

$$E_{pp} = m \times g \times z$$

Le symbole $\Delta$ (la lettre grecque delta) veut dire « variation de » : valeur à l'arrivée moins valeur au départ. La variation d'énergie potentielle est l'opposé du travail du poids :

$$\Delta E_{pp} = E_{pp}(B) - E_{pp}(A) = -W_{AB}(\vec{P})$$

Par exemple, un outil de 1 kg posé à 2 m du sol a $1 \times 9{,}81 \times 2 = 19{,}62$ J de plus qu'au sol.

**Ce que cela représente.**

- **Données.** Une charge de 250 kg, l'origine de l'axe au sol.
- **Méthode.** On multiplie la masse par $g$ et par l'altitude : $E_{pp} = 250 \times 9{,}81 \times z$.
- **Résultat.** À 2 m de haut, $E_{pp} = 4\,905$ J.
- **Interprétation.** $E_{pp}$ est proportionnelle à l'altitude. Sa valeur dépend du zéro choisi, mais ses **variations** n'en dépendent pas : ce sont elles qui comptent dans un bilan.

![Droite Epp = 2452,5 × z pour une charge de 250 kg : 4 905 J à 2 m](img/trv-epp.svg)

::: demonstration Établir l'énergie potentielle de pesanteur

**Données.** Le poids est une force conservative : on peut donc définir une énergie qui ne dépend que de l'altitude. Sa variation est, par définition, l'opposé du travail du poids. On la choisit nulle à $z = 0$.

**On cherche.** L'énergie potentielle à une altitude $z$.

**Raisonnement.** Démonstration directe : on applique la définition entre un point $O$ d'altitude 0 et un point $M$ d'altitude $z$.

:::: calcul De la variation à la formule
- [3] On écrit la définition entre $O$ et $M$ :

  $$E_{pp}(M) - E_{pp}(O) = -W_{OM}(\vec{P})$$

- [4] On remplace le travail du poids, départ moins arrivée :

  $$E_{pp}(M) - E_{pp}(O) = -m \, g \, (0 - z) = m \, g \, z$$

- [1] On a choisi $E_{pp}(O) = 0$, donc :

  $$E_{pp}(M) = m \, g \, z$$

::::

**Conclusion.** L'énergie potentielle de pesanteur vaut $m \, g \, z$, en joules. Un autre zéro ajouterait la même constante partout : les variations ne changeraient pas.

**Source.** [Ministère de l'Éducation nationale, *Programme de physique-chimie de première générale*, 2019, « Aspects énergétiques des phénomènes mécaniques »](https://eduscol.education.gouv.fr/sites/default/files/document/spe635annexe1063432pdf-82266.pdf), qui demande d'établir cette expression

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $W_{AB}(\vec{F})$ | travail de la force entre $A$ et $B$, en J | traction d'un chariot |
| $F$ | valeur de la force, en N | 150 N sur la sangle |
| $AB$ | longueur du déplacement, en m | 5,0 m de couloir |
| $\theta$ | angle entre la force et le déplacement | 30° pour la sangle |
| $z$ | altitude, axe vertical vers le haut, en m | hauteur de la plate-forme |
| $E_{pp}$ | énergie potentielle de pesanteur, en J | charge du pont roulant |
| $\Delta E_{pp}$ | variation d'énergie potentielle, arrivée moins départ, en J | +4 905 J pour la charge levée de 2 m |
| $g$ | intensité de la pesanteur, 9,81 N/kg | la même dans tout l'atelier |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    E["Formes d'énergie<br/>(3ème)"] --> T["Travail d'une force<br/>(1ère)"]
    S["Produit scalaire<br/>(mathématiques, 1ère)"] --> T
    F["Lois de Newton<br/>(fil 1, 1ère)"] --> T
    T --> K["Énergie cinétique,<br/>énergie mécanique (1ère)"]
    K --> R["Puissance et<br/>rendement (Tle)"]
    click E href "energies-conversions.md"
    click S href "../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md"
    click F href "../fil-1-forces-equilibre/lois-newton-equilibre.md"
    click K href "energie-cinetique-potentielle.md"
    click R href "puissance-rendement.md"
```

La 3ème nommait les conversions ; le travail les **chiffre** en joules. On réutilise les forces des [lois de Newton](../fil-1-forces-equilibre/lois-newton-equilibre.md), mais on calcule cette fois l'énergie que chacune transfère. Le [produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md) porte tout le calcul.

Le cours suivant, [énergie cinétique et énergie mécanique](energie-cinetique-potentielle.md), relie la somme des travaux à la variation de vitesse : c'est le théorème de l'énergie cinétique. En Terminale, le travail fourni par seconde deviendra la [puissance](puissance-rendement.md).

# Exemple travaillé

**Un pont roulant soulève verticalement une charge de 250 kg de 2,0 m, puis la déplace horizontalement de 6,0 m.** Chaque phase se fait à vitesse constante. On cherche le travail du poids pendant chaque phase et l'énergie potentielle gagnée. L'axe $z$ est vertical, vers le haut, avec l'origine au sol, où la charge est posée.

**Étape 1, calculer le poids.**

$$P = m \times g = 250 \times 9{,}81 = 2\,452{,}5 \text{ N}$$

**Étape 2, travail du poids pendant la montée.** Le poids est vertical vers le bas, le déplacement est vertical vers le haut : $\theta = 180°$ et $\cos 180° = -1$.

$$W_1 = 2\,452{,}5 \times 2{,}0 \times (-1) = -4\,905 \text{ J}$$

Le travail est **résistant** : le poids s'oppose à la montée. On retrouve la formule du travail du poids, $m \, g \, (z_A - z_B) = 2\,452{,}5 \times (0 - 2{,}0) = -4\,905$ J.

**Étape 3, travail du poids pendant la translation.** Le déplacement est horizontal : $\theta = 90°$ et $\cos 90° = 0$, donc $W_2 = 0$ J.

**Étape 4, énergie potentielle gagnée.** La charge passe de $z = 0$ à $z = 2{,}0$ m :

$$\Delta E_{pp} = m \times g \times \Delta z = 2\,452{,}5 \times 2{,}0 = 4\,905 \text{ J}$$

**Étape 5, contrôler.** On a bien $\Delta E_{pp} = -(W_1 + W_2)$. À vitesse constante, le câble compense le poids : il a fourni 4 905 J, stockés grâce à la hauteur.

![Pont roulant : montée de 2,0 m, travail du poids −4 905 J ; translation de 6,0 m, travail nul ; énergie potentielle gagnée 4 905 J](img/trv-graphe-ex.svg)

**Sur le schéma.**

- **Flèche verte verticale.** Pendant la montée, le poids est opposé au déplacement : travail de −4 905 J.
- **Flèche verte horizontale.** Pendant la translation, le poids est perpendiculaire au déplacement : travail nul.
- **Interprétation.** Déplacer la charge à l'horizontale ne demande aucune énergie contre le poids. À vitesse constante, il reste seulement à vaincre les frottements du chariot.

# Pièges classiques

> **Piège classique** : oublier le cosinus.
>
> - **Copie fautive.** « La sangle tire à 150 N sur 5,0 m, donc $W = 150 \times 5{,}0 = 750$ J. »
> - **Diagnostic.** Ce calcul n'est juste que si la force suit le déplacement. Ici, elle est inclinée de 30°.
> - **Correction.** $W = 750 \times \cos 30° \approx 649{,}5$ J.

> **Piège n°2** : oublier le signe.
>
> - **Copie fautive.** « La caisse monte de 1,5 m : le poids travaille de $392{,}4 \times 1{,}5 = 588{,}6$ J. »
> - **Diagnostic.** Le poids est dirigé vers le bas, la caisse va vers le haut : il s'oppose au mouvement.
> - **Correction.** Départ moins arrivée : $392{,}4 \times (0 - 1{,}5) = -588{,}6$ J.

> **Piège n°3** : laisser la distance en centimètres.
>
> - **Copie fautive.** « Le vérin pousse à 300 N sur 15 cm : $W = 300 \times 15 = 4\,500$ J. »
> - **Diagnostic.** Le joule est un newton multiplié par un **mètre**. Le résultat est 100 fois trop grand.
> - **Correction.** 15 cm = 0,15 m, donc $W = 300 \times 0{,}15 = 45$ J.

> **Piège n°4** : multiplier le poids par la longueur du chemin.
>
> - **Copie fautive.** « L'escalier mesure 12 m, donc $W(\vec{P}) = 30 \times 9{,}81 \times 12 = 3\,531{,}6$ J. »
> - **Diagnostic.** Le poids est vertical : seule la hauteur descendue compte, ici 3 m.
> - **Correction.** $W(\vec{P}) = 30 \times 9{,}81 \times 3 = 882{,}9$ J.

> **Piège n°5** : prendre l'angle de la pente pour l'angle $\theta$.
>
> - **Copie fautive.** « La rampe est inclinée de 25°, donc $W(\vec{P}) = P \times AB \times \cos 25°$. »
> - **Diagnostic.** L'angle $\theta$ se mesure entre la **force** et le déplacement. Le poids est vertical, pas horizontal.
> - **Correction.** À la descente, $\theta = 90° - 25° = 65°$, et $W(\vec{P}) = P \times AB \times \cos 65°$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le travail d'un vérin pousseur

**Difficulté : 1/5**

Sur un convoyeur, un vérin pousse une pièce horizontalement sur 0,15 m, avec une force constante de 300 N dirigée dans le sens du déplacement. La pièce glisse sur une table horizontale.

1. Calculer le travail de la force du vérin. Est-il moteur ou résistant ?
2. Quel est le travail de la réaction normale de la table ? Justifier.

**Solution**

1. **Vérin.** La force et le déplacement ont le même sens : $\theta = 0°$ et $W = 300 \times 0{,}15 \times \cos 0° = 45$ J. Le travail est moteur.
2. **Réaction normale.** Elle est verticale, perpendiculaire au déplacement horizontal : $\cos 90° = 0$, son travail est nul.

::: demonstration

**Données.** $F = 300$ N ; $AB = 0{,}15$ m ; force parallèle au déplacement et de même sens ; réaction normale $\vec{R}_N$ verticale.

**On cherche.** Le travail de chaque force.

**Raisonnement.** Démonstration directe : on applique la formule du travail, avec l'angle $\theta$ entre la force et le déplacement.

:::: calcul Travail de chaque force
- [3] Pour une force constante :

  $$W_{AB}(\vec{F}) = F \times AB \times \cos \theta$$

- [4] Force du vérin : $\theta = 0°$ et $\cos 0° = 1$. Réaction normale : $\theta = 90°$ et $\cos 90° = 0$, donc $W_{AB}(\vec{R}_N) = 0$ J, quelle que soit sa valeur.
- [1] On remplace pour le vérin :

  $$W_{AB}(\vec{F}) = 300 \times 0{,}15 \times 1 = 45 \text{ J}$$

::::

**Conclusion.** Le vérin transfère 45 J à la pièce ; la réaction normale ne travaille pas.

:::

```python run
from math import cos, radians

PUSH_FORCE_N = 300
STROKE_M = 0.15


def work(force, distance, angle_deg):
    """Travail d'une force constante : F × AB × cos θ, en J."""
    return force * distance * cos(radians(angle_deg))


cylinder_work = work(PUSH_FORCE_N, STROKE_M, 0)
print(f"travail du vérin : {cylinder_work:.0f} J (moteur)")
print(f"travail de la réaction normale : {abs(work(1, STROKE_M, 90)):.0f} J")
```

![Exercice 1 : vérin poussant une pièce horizontalement sur 0,15 m avec une force de 300 N parallèle au déplacement ; travail moteur de 45 J ; la réaction normale, verticale, a un travail nul](img/trv-verin.svg)

**Sur le schéma.**

- **Flèche bleue.** La force du vérin, 300 N, dans le sens du déplacement de 0,15 m.
- **Flèche verte.** La réaction normale, verticale : elle ne travaille pas.
- **Interprétation.** Seule la composante d'une force le long du déplacement transfère de l'énergie.

## Exercice 2 — Le chariot tiré par une sangle inclinée

**Difficulté : 2/5**

Un opérateur tire un chariot sur un sol horizontal, sur 5,0 m. Sa force est constante : 150 N, inclinée de 30° au-dessus de l'horizontale.

1. Calculer le travail de la force de traction.
2. Calculer le travail qu'aurait une traction horizontale de même valeur.
3. Quelle est la valeur de la composante verticale de la traction ? Travaille-t-elle ?

**Solution**

1. **Sangle inclinée.** On applique la formule du travail avec $\theta = 30°$ :

   $$W = 150 \times 5{,}0 \times \cos 30° \approx 649{,}5 \text{ J}$$

2. **Traction horizontale.** L'angle est nul et $\cos 0° = 1$ :

   $$W' = 150 \times 5{,}0 = 750 \text{ J}$$

   La sangle inclinée transfère environ 100 J de moins.

3. **Composante verticale.** Elle vaut $150 \times \sin 30° = 75$ N. Elle est perpendiculaire au déplacement : elle ne travaille pas. Elle soulage le sol sans faire avancer le chariot.

::: demonstration

**Données.** $F = 150$ N ; $AB = 5{,}0$ m ; $\theta = 30°$.

**On cherche.** Le travail de la traction inclinée, puis son écart avec une traction horizontale.

**Raisonnement.** Démonstration directe : on écrit les deux travaux en symboles, on les soustrait, puis on remplace.

:::: calcul Travail de la sangle inclinée et écart
- [3] Le travail d'une force constante est le produit scalaire de la force par le déplacement :

  $$W = F \times AB \times \cos \theta$$

- [3] À l'horizontale, l'angle est nul et $\cos 0° = 1$, donc $W' = F \times AB$.
- [4] L'écart se factorise par $F \times AB$ :

  $$W' - W = F \times AB \times (1 - \cos \theta)$$

- [4] La calculatrice, en mode degrés, donne $\cos 30° \approx 0{,}8660$, et $F \times AB = 150 \times 5{,}0 = 750$ J.
- [2] Le travail de la sangle inclinée vaut :

  $$W \approx 750 \times 0{,}8660 = 649{,}5 \text{ J}$$

- [1] L'écart vaut :

  $$W' - W \approx 750 - 649{,}5 = 100{,}5 \text{ J}$$

::::

**Conclusion.** La traction inclinée travaille de 649,5 J environ, contre 750 J à l'horizontale, soit environ 100 J de moins.

:::

Le programme refait le calcul. Changez l'angle pour voir l'effet de l'inclinaison.

```python run
from math import cos, radians, sin

PULL_FORCE_N = 150
DISTANCE_M = 5.0
STRAP_ANGLE_DEG = 30


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


angle = radians(STRAP_ANGLE_DEG)
horizontal_work = PULL_FORCE_N * DISTANCE_M
strap_work = horizontal_work * cos(angle)
print(f"sangle inclinée : {fr(strap_work)} J")
print(f"traction horizontale : {fr(horizontal_work, 0)} J")
print(f"écart : {fr(horizontal_work - strap_work)} J")
print(f"composante verticale : {fr(PULL_FORCE_N * sin(angle), 0)} N")
```

![Courbe W = 750 cos θ : 750 J à 0°, ≈ 649,5 J à 30°, 0 J à 90°](img/trv-graphe-ex1.svg)

**Sur le graphe.**

- **La courbe orange.** Elle donne le travail de la traction pour chaque inclinaison de la sangle.
- **Les points bleus.** 750 J à 0°, ≈ 649,5 J à 30°, 0 J à 90° : la traction verticale ne fait pas avancer le chariot.
- **Interprétation.** La courbe descend lentement au début : à 10°, on ne perd qu'environ 1,5 %. À 45°, la perte atteint déjà 29 %.

## Exercice 3 — La caisse montée sur une plate-forme

**Difficulté : 3/5**

Un opérateur monte verticalement une caisse de 40 kg du sol jusqu'à une plate-forme située 1,5 m plus haut. La montée se fait à vitesse constante. On néglige l'action de l'air : la caisse ne subit que son poids et la force de l'opérateur. L'axe $z$ est vertical, vers le haut, avec l'origine au sol, et $g = 9{,}81$ N/kg.

1. Calculer le travail du poids pendant la montée.
2. Quel est le travail de la force exercée par l'opérateur ?
3. Calculer la variation d'énergie potentielle de la caisse.

**Solution**

1. **Poids.** La caisse passe de $z_A = 0$ à $z_B = 1{,}5$ m :

   $$W(\vec{P}) = 40 \times 9{,}81 \times (0 - 1{,}5) = -588{,}6 \text{ J}$$

   Le travail du poids est résistant.

2. **Opérateur.** La vitesse est constante : d'après le principe d'inertie, sa force compense le poids. Elle est verticale vers le haut, de valeur $40 \times 9{,}81 = 392{,}4$ N, dans le sens du déplacement :

   $$W(\vec{F}) = 392{,}4 \times 1{,}5 = 588{,}6 \text{ J}$$

3. **Énergie potentielle.** $\Delta E_{pp} = m \, g \, \Delta z = 40 \times 9{,}81 \times 1{,}5 = 588{,}6$ J. L'énergie fournie par l'opérateur est stockée grâce à la hauteur.

::: demonstration

**Données.** $m = 40$ kg ; $g = 9{,}81$ N/kg ; $z_A = 0$ ; $z_B = 1{,}5$ m ; montée verticale à vitesse constante.

**On cherche.** Le travail du poids, celui de l'opérateur et la variation d'énergie potentielle.

**Raisonnement.** Démonstration directe : le principe d'inertie donne la force de l'opérateur ; on compare ensuite les deux travaux en symboles, puis on remplace.

**Étape 1, la force de l'opérateur.** Le mouvement est rectiligne et uniforme, donc les forces se compensent :

$$\vec{F} + \vec{P} = \vec{0}$$

La force $\vec{F}$ est l'opposée du poids : verticale, vers le haut, de valeur $F = m \, g$.

**Étape 2, les travaux.**

:::: calcul Travaux pendant la montée
- [3] Pour le poids, départ moins arrivée :

  $$W_{AB}(\vec{P}) = m \, g \, (z_A - z_B)$$

- [3] Le travail est un produit scalaire. Comme $\vec{F} = -\vec{P}$, son signe change :

  $$W_{AB}(\vec{F}) = -W_{AB}(\vec{P}) = m \, g \, (z_B - z_A)$$

- [4] C'est aussi la variation d'énergie potentielle, puisque $\Delta E_{pp} = -W_{AB}(\vec{P})$.
- [1] On remplace :

  $$W_{AB}(\vec{P}) = 40 \times 9{,}81 \times (0 - 1{,}5) = -588{,}6 \text{ J}$$

::::

**Conclusion.** Le poids travaille de −588,6 J, l'opérateur de +588,6 J, et la caisse gagne 588,6 J d'énergie potentielle.

:::

```python run
MASS_KG = 40
GRAVITY = 9.81                     # N/kg
START_M, END_M = 0, 1.5            # altitudes de départ et d'arrivée


def fr(value):
    return f"{value:+.1f}".replace(".", ",")


weight_work = MASS_KG * GRAVITY * (START_M - END_M)
operator_work = -weight_work       # vitesse constante : F compense P
print(f"travail du poids : {fr(weight_work)} J")
print(f"travail de l'opérateur : {fr(operator_work)} J")
print(f"variation d'énergie potentielle : {fr(-weight_work)} J")
```

![Caisse de 40 kg montée de 1,5 m : la force de l'opérateur travaille +588,6 J, le poids −588,6 J](img/trv-graphe-ex2.svg)

**Sur le schéma.**

- **Flèche orange.** La force de l'opérateur a le sens de la montée : travail moteur, +588,6 J.
- **Flèche violette.** Le poids s'oppose à la montée : travail résistant, −588,6 J.
- **Interprétation.** La somme des travaux est nulle, et la vitesse reste constante. Le cours suivant explique ce lien avec le [théorème de l'énergie cinétique](energie-cinetique-potentielle.md).

## Exercice 4 — Par l'escalier ou par le monte-charge

**Difficulté : 3/5**

Une caisse de 30 kg est descendue d'une mezzanine, à 3 m au-dessus du sol, jusqu'au sol de l'atelier. Deux chemins sont possibles : l'escalier, qui fait des allers-retours sur 12 m de long, ou le monte-charge, qui descend verticalement. On prend l'origine des altitudes au sol, l'axe $z$ vers le haut, et $g = 9{,}81$ N/kg.

1. Calculer l'énergie potentielle de pesanteur de la caisse sur la mezzanine, puis au sol.
2. Calculer le travail du poids pour la descente par le monte-charge.
3. Le travail du poids est-il différent par l'escalier ? Justifier.

**Solution**

1. **Énergies potentielles.** $E_{pp} = 30 \times 9{,}81 \times 3 = 882{,}9$ J sur la mezzanine, et 0 J au sol.
2. **Monte-charge.** $W(\vec{P}) = m \, g \, (z_A - z_B) = 30 \times 9{,}81 \times (3 - 0) = 882{,}9$ J : le travail est moteur.
3. **Escalier.** Le travail du poids ne dépend que des altitudes de départ et d'arrivée : il vaut encore 882,9 J, quelle que soit la longueur du chemin.

::: demonstration

**Données.** $m = 30$ kg ; $z_A = 3$ m ; $z_B = 0$ ; $g = 9{,}81$ N/kg.

**On cherche.** Le travail du poids sur chacun des deux chemins.

**Raisonnement.** Démonstration directe : on découpe un chemin quelconque en petits déplacements, puis on additionne les travaux.

**Étape 1, un petit déplacement.** Le poids a pour coordonnées $(0 \,;\, -m \, g)$ et le petit déplacement $(\Delta x \,;\, \Delta z)$. Le produit scalaire vaut :

$$0 \times \Delta x + (-m \, g) \times \Delta z = -m \, g \, \Delta z$$

Les parties horizontales ne comptent pas.

**Étape 2, tout le chemin.** La somme des $\Delta z$ est la variation totale d'altitude, $z_B - z_A$, d'où :

$$W_{AB}(\vec{P}) = -m \, g \, (z_B - z_A) = m \, g \, (z_A - z_B)$$

Cette valeur est la même pour l'escalier et pour le monte-charge.

**Étape 3, application.** On remplace :

$$W_{AB}(\vec{P}) = 30 \times 9{,}81 \times (3 - 0) = 882{,}9 \text{ J}$$

**Conclusion.** Par les deux chemins, le poids travaille de 882,9 J, ce qui est aussi la baisse d'énergie potentielle : le poids est une force conservative.

:::

Le programme additionne les travaux du poids sur les quatre volées de l'escalier, longues de 3 m chacune.

```python run
from math import sqrt

MASS_KG = 30
GRAVITY = 9.81            # N/kg
HEIGHT_M = 3
FLIGHT_COUNT = 4
FLIGHT_LENGTH_M = 3


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


drop = HEIGHT_M / FLIGHT_COUNT
run = sqrt(FLIGHT_LENGTH_M ** 2 - drop ** 2)
stair_work = 0
for flight in range(FLIGHT_COUNT):
    dx = run if flight % 2 == 0 else -run    # une volée à l'aller, une au retour
    stair_work += 0 * dx + (-MASS_KG * GRAVITY) * (-drop)
lift_work = MASS_KG * GRAVITY * HEIGHT_M
print(f"une volée descend de {fr(drop, 2)} m sur {fr(run, 2)} m à plat")
print(f"travail du poids, escalier : {fr(stair_work)} J")
print(f"travail du poids, monte-charge : {fr(lift_work)} J")
```

![Exercice 4 : caisse de 30 kg descendue de 3 m, par le monte-charge (trajet vertical) ou par l'escalier (allers-retours de 12 m) ; le travail du poids vaut 882,9 J sur les deux chemins](img/trv-escalier.svg)

**Sur le schéma.**

- **Trajet violet.** Le monte-charge descend tout droit de 3 m.
- **Trajet orange.** L'escalier fait quatre volées de 3 m de long, soit 12 m de trajet, pour la même descente de 3 m.
- **Interprétation.** Seule la différence d'altitude compte pour le poids : 882,9 J dans les deux cas.

## Exercice 5 — Un treuil qui tire un wagonnet sur une pente

**Difficulté : 4/5**

Un treuil tire un wagonnet de 150 kg sur un rail incliné de 10° sur l'horizontale, sur 8 m vers le haut. Le câble exerce une force constante de 400 N, inclinée de 15° au-dessus de la direction du rail. Le long du rail, un frottement constant de 60 N s'oppose au mouvement. On prend $g = 9{,}81$ N/kg.

1. Faire l'inventaire des forces et donner le signe du travail de chacune.
2. Calculer le travail de chaque force sur les 8 m.
3. Calculer la somme des travaux. Que peut-on dire de la vitesse du wagonnet ?

**Solution**

1. **Signes.** Câble : moteur ; poids : résistant, le wagonnet monte ; frottement : résistant ; réaction normale, perpendiculaire au rail : nul.
2. **Travaux.** On calcule chaque travail :

   - câble : $W(\vec{T}) = 400 \times 8 \times \cos 15° \approx 3091$ J ;
   - poids : $W(\vec{P}) = -150 \times 9{,}81 \times 8 \times \sin 10° \approx -2044$ J ;
   - frottement : $W(\vec{f}) = -60 \times 8 = -480$ J ;
   - réaction normale : $W(\vec{R}_N) = 0$ J.

3. **Somme.** $3091 - 2044 - 480 = 567$ J. Les forces donnent au wagonnet plus d'énergie qu'elles n'en retirent : il va plus vite en haut qu'en bas. Le [théorème de l'énergie cinétique](energie-cinetique-potentielle.md) le démontre.

::: demonstration

**Données.** $m = 150$ kg ; pente $\alpha = 10°$ ; $AB = 8$ m vers le haut ; $T = 400$ N, à $\beta = 15°$ du rail ; $f = 60$ N ; $g = 9{,}81$ N/kg.

**On cherche.** Le travail de chaque force, puis leur somme.

**Raisonnement.** Démonstration directe : on écrit la somme des travaux en symboles, puis on remplace.

:::: calcul Somme des travaux sur le wagonnet
- [3] Câble : l'angle entre la force et le déplacement vaut $\beta$, donc $W(\vec{T}) = T \times AB \times \cos \beta$.
- [3] Poids : le wagonnet monte de $z_B - z_A = AB \times \sin \alpha$, donc $W(\vec{P}) = -m \, g \times AB \times \sin \alpha$.
- [4] Frottement : $\theta = 180°$ et $\cos 180° = -1$, donc $W(\vec{f}) = -f \times AB$.
- [4] Réaction normale : elle est perpendiculaire au rail, donc $W(\vec{R}_N) = 0$.
- [2] On additionne et on met $AB$ en facteur :

  $$\sum W = AB \times (T \cos \beta - m \, g \sin \alpha - f)$$

- [4] On remplace, avec $\cos 15° \approx 0{,}96593$ et $\sin 10° \approx 0{,}17365$ :

  $$\sum W \approx 8 \times (386{,}37 - 255{,}53 - 60)$$

- [1] La somme vaut :

  $$\sum W \approx 567 \text{ J}$$

::::

**Conclusion.** La somme des travaux vaut environ 567 J, positive : le wagonnet gagne de la vitesse pendant la montée.

:::

```python run
from math import cos, radians, sin

MASS_KG = 150
GRAVITY = 9.81            # N/kg
SLOPE_DEG = 10
DISTANCE_M = 8
CABLE_FORCE_N = 400
CABLE_ANGLE_DEG = 15      # angle entre le câble et le rail
FRICTION_N = 60

height = DISTANCE_M * sin(radians(SLOPE_DEG))
works = {
    "câble": CABLE_FORCE_N * DISTANCE_M * cos(radians(CABLE_ANGLE_DEG)),
    "poids": -MASS_KG * GRAVITY * height,
    "frottement": -FRICTION_N * DISTANCE_M,
    "réaction normale": 0,
}
for name, value in works.items():
    print(f"{name} : {value:.0f} J")
print(f"somme des travaux : {sum(works.values()):.0f} J")
```

![Exercice 5 : wagonnet de 150 kg tiré sur 8 m le long d'un rail incliné de 10° ; câble de 400 N à 15° du rail (≈ 3091 J), poids (≈ −2044 J), frottement de 60 N (−480 J), réaction normale (0 J) ; somme ≈ 567 J](img/trv-wagonnet.svg)

**Sur le schéma.**

- **Flèche bleue.** La force du câble, 400 N, un peu relevée par rapport au rail : seule sa composante le long du rail travaille.
- **Flèches rouge et orange.** Le frottement et le poids s'opposent à la montée.
- **Interprétation.** Le câble fournit plus que ce que prennent le poids et le frottement : les 567 J restants font accélérer le wagonnet.

## Exercice 6 — La rampe de chargement

**Difficulté : 4/5**

Une pièce de 12 kg glisse sur une rampe de chargement, de son sommet $A$ jusqu'à son pied $B$. La rampe est inclinée de 25° sur l'horizontale et mesure $AB = 3{,}0$ m. Le long de la rampe, une force de frottement constante de 20 N s'oppose au mouvement. On prend $g = 9{,}81$ N/kg.

![Rampe inclinée de 25° : la pièce glisse de A à B sur 3,0 m ; la hauteur h vaut 3,0 × sin 25°](img/trv-montage.svg)

1. Faire l'inventaire des forces qui s'exercent sur la pièce.
2. Calculer le travail du poids de deux façons : avec le produit scalaire, puis avec la différence d'altitude.
3. Calculer le travail de la réaction normale et celui du frottement.
4. Calculer la somme des travaux. Que devient cette énergie ?

**Solution**

1. **Forces.** La pièce subit trois forces :

   - son poids $\vec{P}$, vertical vers le bas ;
   - la réaction normale $\vec{R}$, perpendiculaire à la rampe ;
   - le frottement $\vec{f}$, parallèle à la rampe et opposé au mouvement.

2. **Poids.** Il vaut $P = 12 \times 9{,}81 = 117{,}72$ N. La pièce descend à 25° sous l'horizontale, et le poids est vertical. L'angle entre eux vaut $90° - 25° = 65°$ :

   $$W(\vec{P}) = 117{,}72 \times 3{,}0 \times \cos 65° \approx 149{,}3 \text{ J}$$

   Autre méthode : la hauteur de la rampe vaut $h = 3{,}0 \times \sin 25° \approx 1{,}268$ m, et $W(\vec{P}) = m \, g \, h = 117{,}72 \times 1{,}268 \approx 149{,}3$ J. Les deux méthodes donnent le même résultat.

3. **Réaction et frottement.** La réaction normale est perpendiculaire au déplacement : $W(\vec{R}) = 0$ J. Le frottement est opposé au déplacement, $\theta = 180°$ : $W(\vec{f}) = 20 \times 3{,}0 \times (-1) = -60$ J.

4. **Somme.** $149{,}3 + 0 - 60 = 89{,}3$ J. Cette énergie fait accélérer la pièce : elle devient de l'énergie cinétique. Les 60 J du frottement deviennent de l'énergie thermique.

::: demonstration

**Données.** $m = 12$ kg ; $g = 9{,}81$ N/kg ; $AB = 3{,}0$ m ; inclinaison $\alpha = 25°$ ; $f = 20$ N.

**On cherche.** Le travail du poids par deux méthodes, puis la somme des travaux.

**Raisonnement.** Démonstration directe : on montre en symboles que les deux méthodes donnent la même formule, puis on remplace.

:::: calcul Travail du poids sur la rampe, puis somme
- [3] Par le produit scalaire, l'angle entre le poids et le déplacement vaut $90° - \alpha$ :

  $$W_{AB}(\vec{P}) = m \, g \times AB \times \cos(90° - \alpha)$$

- [4] Les angles $90° - \alpha$ et $\alpha$ sont complémentaires, donc $\cos(90° - \alpha) = \sin \alpha$ :

  $$W_{AB}(\vec{P}) = m \, g \times AB \times \sin \alpha$$

- [4] Par l'altitude, la hauteur est le côté opposé à $\alpha$ et la rampe est l'hypoténuse : $h = AB \times \sin \alpha$.
- [2] La pièce descend de $h$, donc $W_{AB}(\vec{P}) = m \, g \, h$ : c'est la même formule.
- [2] La réaction ne travaille pas et le frottement donne $-f \times AB$. La somme vaut donc :

  $$\sum W = m \, g \, h - f \times AB$$

- [1] On remplace, avec $\sin 25° \approx 0{,}42262$ :

  $$W_{AB}(\vec{P}) \approx 117{,}72 \times 3{,}0 \times 0{,}42262 \approx 149{,}3 \text{ J}$$

::::

**Somme des travaux.** On retire les 60 J du frottement :

$$149{,}3 - 20 \times 3{,}0 = 89{,}3 \text{ J}$$

**Conclusion.** Le poids fournit ≈ 149,3 J, le frottement en retire 60 J : il reste ≈ 89,3 J pour faire accélérer la pièce.

:::

```python run
from math import cos, radians, sin

MASS_KG = 12
GRAVITY = 9.81            # N/kg
RAMP_LENGTH_M = 3.0
SLOPE_DEG = 25
FRICTION_N = 20


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


weight = MASS_KG * GRAVITY
scalar_work = weight * RAMP_LENGTH_M * cos(radians(90 - SLOPE_DEG))
height = RAMP_LENGTH_M * sin(radians(SLOPE_DEG))
friction_work = -FRICTION_N * RAMP_LENGTH_M
print(f"poids, par le produit scalaire : {fr(scalar_work)} J")
print(f"poids, par l'altitude : {fr(weight * height)} J, h = {fr(height, 3)} m")
print(f"frottement : {fr(friction_work, 0)} J")
print(f"somme : {fr(scalar_work + friction_work)} J")
```

![Pièce sur la rampe : le poids fait 65° avec le déplacement, travail ≈ +149,3 J ; réaction normale, travail nul ; frottement, travail −60 J ; somme ≈ +89,3 J](img/trv-graphe-ex3.svg)

**Sur le schéma.**

- **Flèche violette.** Le poids fait un angle de 65° avec le déplacement : travail moteur de ≈ 149,3 J.
- **Flèche orange.** La réaction est perpendiculaire à la rampe : travail nul.
- **Flèche rouge.** Le frottement est dirigé vers le haut de la pente : travail résistant, −60 J.
- **Interprétation.** Avec une rampe plus longue de même hauteur, le travail du poids ne change pas. Si le frottement garde la même valeur, il retire plus d'énergie, car le chemin est plus long.

## Exercice 7 — La trajectoire d'un robot de transfert (exercice pivot : économiser l'énergie)

**Difficulté : 5/5**

Un robot transfère une pièce de 4 kg d'un poste $A$ à un poste $C$. Le mouvement se fait dans un plan vertical, muni d'un repère orthonormé $(O \,;\, x, z)$ en mètres, avec l'axe $z$ vers le haut. On donne $A(0{,}2 \,;\, 0{,}8)$ et $C(1{,}5 \,;\, 0{,}9)$.

Le programme actuel passe par un point de dégagement $B(1{,}1 \,;\, 0{,}3)$. Une autre trajectoire va directement de $A$ à $C$. Le robot fait 2000 cycles par jour, et $g = 9{,}81$ N/kg.

Quand la pièce monte, les moteurs compensent son poids. Quand elle descend, l'énergie libérée est perdue dans les freins. On ne compte que l'énergie liée au poids de la pièce : on néglige les frottements, les accélérations et la masse du bras.

![Exercice 7 : trajectoires du robot dans le plan vertical ; A(0,2 ; 0,8), B(1,1 ; 0,3), C(1,5 ; 0,9) en mètres ; trajet actuel A → B → C, trajet direct A → C ; poids de la pièce 39,24 N vers le bas](img/trv-robot.svg)

**Rappel.** [Les coordonnées d'un vecteur](../../mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md) $\overrightarrow{AB}$ sont $(x_B - x_A \,;\, z_B - z_A)$.

**Rappel.** [Le produit scalaire en coordonnées](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md) : si $\vec{u}(a \,;\, b)$ et $\vec{v}(c \,;\, d)$ dans un repère orthonormé, alors $\vec{u} \cdot \vec{v} = a \, c + b \, d$.

1. Donner les coordonnées du poids $\vec{P}$ de la pièce et des vecteurs $\overrightarrow{AB}$, $\overrightarrow{BC}$ et $\overrightarrow{AC}$.
2. Calculer, avec le produit scalaire, le travail du poids sur $AB$, sur $BC$ et sur $AC$. Vérifier avec $m \, g \, (z_{\text{départ}} - z_{\text{arrivée}})$.
3. Quelle énergie les moteurs fournissent-ils pour lever la pièce à chaque cycle, sur chaque trajectoire ?
4. Quelle énergie économise-t-on par jour avec la trajectoire directe ? La convertir en kilowattheures, puis conclure.

**Solution**

1. **Coordonnées.** Le poids vaut $4 \times 9{,}81 = 39{,}24$ N, vers le bas : $\vec{P}(0 \,;\, -39{,}24)$ en N. En mètres, $\overrightarrow{AB}(0{,}9 \,;\, -0{,}5)$, $\overrightarrow{BC}(0{,}4 \,;\, 0{,}6)$ et $\overrightarrow{AC}(1{,}3 \,;\, 0{,}1)$.

2. **Travaux du poids.** La première coordonnée du poids est nulle, il reste le produit des secondes :

   - sur $AB$ : $(-39{,}24) \times (-0{,}5) = 19{,}62$ J ;
   - sur $BC$ : $(-39{,}24) \times 0{,}6 \approx -23{,}54$ J ;
   - sur $AC$ : $(-39{,}24) \times 0{,}1 \approx -3{,}92$ J.

   La différence d'altitude donne les mêmes valeurs, par exemple $39{,}24 \times (0{,}8 - 0{,}3) = 19{,}62$ J de $A$ à $B$.

3. **Énergie des moteurs.** Seules les montées coûtent : 23,54 J par cycle en passant par $B$, 3,92 J en trajet direct. Les 19,62 J libérés de $A$ à $B$ sont perdus dans les freins.

4. **Économie.** $(23{,}54 - 3{,}92) \times 2000 = 39\,240$ J par jour. Il faut six fois moins d'énergie pour lever la pièce.

   Un kilowattheure vaut 3 600 000 J : l'économie est de $39\,240 / 3\,600\,000 \approx 0{,}011$ kWh par jour. C'est très peu pour une seule pièce de 4 kg. Le gain réel dépend surtout du bras, bien plus lourd, qui suit le même détour.

**Décision : programmer la trajectoire directe A → C, si aucun obstacle ne la coupe.** Elle demande 3,92 J de levage par cycle au lieu de 23,54 J.

::: demonstration

**Données.** $m = 4$ kg ; $g = 9{,}81$ N/kg ; $A(0{,}2 \,;\, 0{,}8)$, $B(1{,}1 \,;\, 0{,}3)$, $C(1{,}5 \,;\, 0{,}9)$ ; $n = 2000$ cycles par jour ; énergie des descentes perdue.

**On cherche.** L'énergie de levage économisée par jour avec le trajet direct.

**Raisonnement.** Démonstration directe : on écrit en symboles l'énergie de chaque montée, puis la différence, et on remplace à la fin.

**Étape 1, le travail du poids sur un segment.** D'un point $M$ à un point $N$, le produit scalaire de $\vec{P}(0 \,;\, -m \, g)$ par le déplacement donne :

$$W(\vec{P}) = 0 \times (x_N - x_M) - m \, g \, (z_N - z_M) = m \, g \, (z_M - z_N)$$

**Étape 2, l'énergie de chaque trajectoire.** Les moteurs fournissent l'opposé du travail du poids sur une montée, et rien n'est récupéré sur une descente. Par $B$, seul le segment $BC$ monte :

$$E_{\text{par } B} = m \, g \, (z_C - z_B) \qquad E_{\text{direct}} = m \, g \, (z_C - z_A)$$

**Étape 3, l'économie.** On soustrait, et $z_C$ disparaît :

$$E_{\text{par } B} - E_{\text{direct}} = m \, g \, (z_A - z_B)$$

C'est exactement l'énergie perdue dans les freins pendant la descente de $A$ à $B$.

**Étape 4, sur une journée.** On multiplie par $n$, puis on remplace :

$$n \, m \, g \, (z_A - z_B) = 2000 \times 39{,}24 \times 0{,}5 = 39\,240 \text{ J}$$

**Conclusion.** Le trajet direct économise 39 240 J par jour : c'est l'énergie que la descente vers $B$ gaspille dans les freins.

:::

Le programme parcourt chaque trajectoire. Ajoutez un point de passage pour tester un autre trajet.

```python run
MASS_KG = 4
GRAVITY = 9.81            # N/kg
CYCLES_PER_DAY = 2000
JOULES_PER_KWH = 3_600_000
A, B, C = (0.2, 0.8), (1.1, 0.3), (1.5, 0.9)    # coordonnées (x ; z), en m
WEIGHT = (0.0, -MASS_KG * GRAVITY)              # poids (0 ; −m g), en N


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def vector(start, end):
    return (end[0] - start[0], end[1] - start[1])


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def lifting_energy(path):
    """Énergie des moteurs : somme des −W(P) sur les montées."""
    total = 0.0
    for start, end in zip(path, path[1:]):
        weight_work = dot(WEIGHT, vector(start, end))
        print(f"  travail du poids : {fr(weight_work)} J")
        total += max(0.0, -weight_work)
    return total


via_b = lifting_energy([A, B, C])
print(f"trajet A → B → C : {fr(via_b)} J par cycle")
direct = lifting_energy([A, C])
print(f"trajet direct A → C : {fr(direct)} J par cycle")
daily_saving = (via_b - direct) * CYCLES_PER_DAY
print(f"économie par jour : {daily_saving:,.0f} J".replace(",", " "))
print(f"soit {fr(daily_saving / JOULES_PER_KWH, 3)} kWh")
```

![Exercice 7 : travail du poids et énergie de levage par cycle ; trajet A → B → C : 19,62 J puis −23,54 J, soit 23,54 J fournis par les moteurs ; trajet direct A → C : −3,92 J, soit 3,92 J fournis ; économie de 39 240 J par jour pour 2000 cycles](img/trv-robot-graphe.svg)

**Sur le graphe.**

- **Barres vertes.** Le travail du poids sur chaque segment : positif quand la pièce descend, négatif quand elle monte.
- **Barres orange.** L'énergie de levage fournie par les moteurs : 23,54 J en passant par $B$, 3,92 J en direct.
- **Interprétation.** Le travail du poids ne dépend que des altitudes, mais l'énergie consommée dépend du chemin dès que la descente n'est pas récupérée.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. L'intensité de la pesanteur vaut 9,81 N/kg.

1. Une force de 200 N pousse une palette sur 3 m, dans le sens du déplacement. Calculez son travail.
2. Un chariot de 80 kg roule de 10 m sur un sol horizontal. Quel est le travail de son poids ?
3. Léa affirme : « Si la pente est 2 fois plus longue, pour la même hauteur, le travail du poids double. » Vrai ou faux ? Justifiez par une phrase.
4. Une pièce de 10 kg descend de 2 m. Calculez la variation de son énergie potentielle de pesanteur, avec son signe.
5. Cette question vient du cours de mathématiques. Une force $\vec{F}(30 \,;\, 40)$, en newtons, accompagne un déplacement $\vec{d}(2 \,;\, 0)$, en mètres. Calculez $\vec{F} \cdot \vec{d}$.

**Solution**

1. **600 J.** L'angle est nul, son cosinus vaut 1 : on multiplie 200 par 3. À revoir : [Le travail d'une force constante](#le-travail-d-une-force-constante).
2. **0 J.** Le poids est perpendiculaire au déplacement horizontal. À revoir : [Travail moteur, travail résistant](#travail-moteur-travail-resistant).
3. **Faux : il ne change pas.** Le travail du poids ne dépend que des altitudes de départ et d'arrivée. À revoir : [Le travail du poids](#le-travail-du-poids).
4. **−196,2 J.** On multiplie 10 par 9,81, puis par 2. L'altitude baisse, donc la variation est négative. À revoir : [L'énergie potentielle de pesanteur](#l-energie-potentielle-de-pesanteur).
5. **60 J.** On calcule 30 fois 2, plus 40 fois 0 : la partie perpendiculaire ne travaille pas. À revoir : [produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md).

## L'essentiel

- Le travail d'une force est l'énergie qu'elle transfère le long d'un déplacement, en joules.
  - $\boldsymbol{W_{AB}(\vec{F}) = \vec{F} \cdot \overrightarrow{AB} = F \times AB \times \cos \theta}$
- Le travail est moteur si l'angle est aigu, nul si la force est perpendiculaire au déplacement, résistant si l'angle est obtus.
- Le travail du poids ne dépend que de la différence d'altitude, avec l'axe $z$ vers le haut.
  - $\boldsymbol{W_{AB}(\vec{P}) = m \times g \times (z_A - z_B)}$
- L'énergie potentielle de pesanteur mesure l'énergie stockée grâce à l'altitude ; sa variation est l'opposé du travail du poids.
  - $\boldsymbol{E_{pp} = m \times g \times z}$
  - $\boldsymbol{\Delta E_{pp} = -W_{AB}(\vec{P})}$
- Image mentale : un escalier. Les paliers ne coûtent rien contre le poids, seules les hauteurs de marche comptent.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer le travail d'une force constante | $W = F \times AB \times \cos \theta$, avec $AB$ en mètres | Les formules |
| Donner le signe d'un travail | $\theta < 90°$ moteur, $90°$ nul, $> 90°$ résistant | Ce que la notion représente |
| Calculer le travail du poids | $W = m \, g \, (z_A - z_B)$, axe vers le haut | Les formules |
| Calculer une énergie potentielle | $E_{pp} = m \, g \, z$, après avoir choisi le zéro | Les formules |
| Traiter un déplacement horizontal | le poids ne travaille pas | Exemple travaillé |
| Travail d'une force parallèle au déplacement | même sens : $W = F \times AB$ ; sens opposé : $W = -F \times AB$ | Exercices 1 et 6 |
| Trouver la force à vitesse constante | principe d'inertie : les forces se compensent | Exercice 3 |
| Comparer deux chemins | le travail du poids ne dépend que de $z_A - z_B$ | Exercice 4 |
| Travail du poids sur une pente d'angle $\alpha$ | hauteur $h = AB \times \sin \alpha$ ; $m \, g \, h$ en descente, $-m \, g \, h$ en montée | Exercices 5 et 6 |
| Savoir si l'objet gagne de la vitesse | somme des travaux de toutes les forces positive | Exercices 5 et 6 |
| Travail en coordonnées | $W = F_x \, \Delta x + F_z \, \Delta z$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Étienne Parizot, *Mécanique et énergie*, cours de physique de première année de médecine, université Paris 7](https://apc.u-paris.fr/~parizot/documents/enseignement/PCEM_2006_2007/PCEM_Physique_4_EP.pdf) : preuves « Seule la composante le long du déplacement compte » et « Le travail du poids ne dépend pas du chemin ».
- [Ministère de l'Éducation nationale, *Programme de physique-chimie de première générale*, 2019](https://eduscol.education.gouv.fr/sites/default/files/document/spe635annexe1063432pdf-82266.pdf) : preuve « Établir l'énergie potentielle de pesanteur ».

## Vidéos et liens

- [Vidéo — Eric Menonville : exemples d'expression du travail d'une force, poids et frottement (Première)](https://www.youtube.com/watch?v=Bp1TJH_-azg)
- [Vidéo — Gérard Moreau : travail d'une force, définition, unités, cas du poids (Première)](https://www.youtube.com/watch?v=XxkCoKFu7yg)
- [Vidéos : travail d'une force constante, 1ère (YouTube)](https://www.youtube.com/results?search_query=travail+d%27une+force+constante+1%C3%A8re+sp%C3%A9cialit%C3%A9)
- [Vidéos : travail du poids et force conservative (YouTube)](https://www.youtube.com/results?search_query=travail+du+poids+force+conservative+1%C3%A8re)
- [Vidéos : énergie potentielle de pesanteur (YouTube)](https://www.youtube.com/results?search_query=%C3%A9nergie+potentielle+de+pesanteur+1%C3%A8re)
- [Vidéos : produit scalaire et travail (YouTube)](https://www.youtube.com/results?search_query=produit+scalaire+travail+d%27une+force)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
