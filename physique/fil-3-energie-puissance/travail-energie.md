---
id: Timmy-PHY-ENE-TENE-001
titre: Travail d'une force et énergie potentielle de pesanteur
niveau: intermediaire
classe: Première
tags: [premiere, travail, joule, produit scalaire, poids, énergie potentielle, force conservative]
ordre: 2
resume: Le travail d'une force constante, W = F⃗ · AB⃗ = F × AB × cos θ, chiffre en joules l'énergie qu'elle transfère le long d'un déplacement. Le travail du poids ne dépend que de la différence d'altitude, m g (zA − zB), et définit l'énergie potentielle de pesanteur Epp = m g z.
---

> **Fil rouge 3 (énergie & puissance)** · **Vient de** : [formes d'énergie et conversions](energies-conversions.md) (3ème) · outil maths : [produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md) · **Sert à** : [énergie cinétique et énergie mécanique](energie-cinetique-potentielle.md) (1ère), [puissance et rendement](puissance-rendement.md) (Tle)

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · « L'énergie : conversions et transferts », partie « Aspects énergétiques des phénomènes mécaniques » : travail d'une force constante, forces conservatives et non conservatives, énergie potentielle de pesanteur

# Ce que la notion représente

## Le travail, une énergie transférée par une force

<!-- zone-niveau travail-transfert : 3ème → Première -->
::: niveau 3ème
En 3e, on modélise une action mécanique par une **force**, qui a une direction, un sens et une valeur en newtons (N). On sait aussi que l'énergie, exprimée en joules (J), passe d'un objet à un autre et change de forme sans disparaître. Ce cours apprend à calculer **combien** d'énergie une force donne à un objet en le déplaçant. Quand un opérateur tire un chariot, quand un vérin pousse une pièce, quand le câble d'un pont roulant soulève une charge, la force déplace l'endroit où elle s'applique, et de l'énergie passe à l'objet. Cette énergie s'appelle le **travail** de la force ; elle s'exprime en joules. Le travail d'une force n'est pas au programme de 3e : il est défini en Première.

Exemple du cours (exercice 3) : un opérateur monte une caisse de 40 kg de 1,5 m, à vitesse constante. Le poids de la caisse vaut $P = m \times g = 40 \times 9{,}81 = 392{,}4$ N ; pour la monter sans à-coup, l'opérateur exerce vers le haut une force de même valeur. Il donne à la caisse $392{,}4 \times 1{,}5 = 588{,}6$ J : c'est le travail de sa force.

Une force ne travaille que si l'objet se déplace : le poids d'une pièce posée sur une étagère ne travaille pas, car rien ne bouge. Et la force ne travaille pas toujours en entier : seule compte sa part **dans le sens du déplacement** (partie suivante).
:::

::: niveau Seconde
En Seconde, une action mécanique est modélisée par une force, représentée par un vecteur, et l'on a vu avec le principe d'inertie comment les forces agissent sur le mouvement. L'énergie, en joules (J), est connue depuis le collège sous plusieurs formes. Ce cours de Première apprend à calculer **combien** d'énergie une force transfère. Quand un opérateur tire un chariot, quand un vérin pousse une pièce, quand le câble d'un pont roulant soulève une charge, la force déplace son point d'application et transfère de l'énergie au système. Cette énergie s'appelle le **travail** de la force ; elle s'exprime en joules. Le travail n'est pas au programme de Seconde : il est défini en Première, dans la partie consacrée aux aspects énergétiques des phénomènes mécaniques.

Exemple du cours (exercice 3) : un opérateur monte une caisse de 40 kg de 1,5 m, à vitesse constante. D'après le principe d'inertie, sa force compense le poids $P = m \times g = 40 \times 9{,}81 = 392{,}4$ N : elle est verticale, vers le haut, de valeur 392,4 N. Elle transfère à la caisse $392{,}4 \times 1{,}5 = 588{,}6$ J.

Une force ne travaille que si son point d'application se déplace : le poids d'une pièce posée sur une étagère ne travaille pas, car rien ne bouge. Et la force ne travaille pas toujours entièrement : seule compte sa part **le long du déplacement**.
:::

::: niveau Première
En 3e, on a suivi l'énergie de bloc en bloc le long d'une chaîne d'énergie et fait des bilans en joules, sans calculer cette énergie à partir des forces. Il faut maintenant savoir **combien** d'énergie une force transfère. Quand un opérateur tire un chariot, quand un vérin pousse une pièce, quand le câble d'un pont roulant soulève une charge, la force déplace son point d'application et transfère de l'énergie au système. Cette énergie s'appelle le **travail** de la force. Elle s'exprime en joules (J).

Une force ne travaille que si son point d'application se déplace. Le poids d'une pièce posée sur une étagère ne travaille pas : rien ne bouge. Et la force ne travaille pas toujours entièrement : seule compte sa part **le long du déplacement**.
:::

::: facile
Une force qui déplace un objet lui donne de l'énergie.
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

Le travail vaut la part utile multipliée par la longueur du déplacement : $129{,}9 \times 5{,}0 \approx 649{,}5$ J, au lieu de $150 \times 5{,}0 = 750$ J si la sangle tirait à l'horizontale. Les valeurs ≈ 129,9 N et 75 N se calculent à partir de l'angle de 30°, avec le cosinus et le sinus du triangle rectangle vus en mathématiques en 3e ([trigonométrie](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md)) : $150 \times \cos 30° \approx 129{,}9$ N et $150 \times \sin 30° = 75$ N. Ce découpage d'une force en deux parts n'est pas au programme de 3e : il sert en Première pour calculer le travail.
:::

::: niveau Seconde
Un opérateur tire un chariot avec une sangle inclinée d'un angle $\theta$ au-dessus de l'horizontale. On écrit le vecteur force $\vec{F}$ comme la somme de deux vecteurs, ses **composantes** :

- la composante **le long du déplacement**, horizontale : dans le triangle rectangle qu'elle forme avec $\vec{F}$, elle est le côté adjacent à l'angle $\theta$, de valeur $F \cos \theta$ ; elle fait avancer le chariot, elle travaille ;
- la composante **perpendiculaire au déplacement**, verticale : côté opposé à $\theta$, de valeur $F \sin \theta$ ; elle soulage le sol mais ne fait pas avancer le chariot, elle ne travaille pas.

Exemple du cours (exercice 2) : avec $F = 150$ N et $\theta = 30°$, la composante utile vaut $150 \times \cos 30° \approx 129{,}9$ N et la composante perpendiculaire $150 \times \sin 30° = 75$ N. Sur un déplacement de 5,0 m, le travail vaut la composante utile multipliée par la longueur : $129{,}9 \times 5{,}0 \approx 649{,}5$ J, contre 750 J pour une traction horizontale. Ce calcul, composante utile multipliée par la longueur, donne le [produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md) du vecteur force par le vecteur déplacement $\overrightarrow{AB}$ : cet outil n'est pas au programme de Seconde, il est étudié en mathématiques en Première, en même temps que le travail en physique-chimie.
:::

::: niveau Première
Un opérateur tire un chariot avec une sangle inclinée d'un angle $\theta$ au-dessus de l'horizontale. On décompose la force $\vec{F}$ en deux composantes :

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

Le vérin qui pousse une pièce a un travail moteur. La réaction d'un sol horizontal, perpendiculaire au déplacement, a un travail nul. Exemple du cours (exercice 6) : une pièce glisse sur 3,0 m le long d'une rampe, et un frottement de 20 N la freine ; le frottement retire à la pièce $20 \times 3{,}0 = 60$ J, son travail vaut −60 J. Cette énergie n'est pas perdue : elle est convertie en énergie thermique, la pièce et la rampe chauffent un peu. Les mots « moteur » et « résistant » ne sont pas au programme de 3e : ils sont employés en Première.
:::

::: niveau Seconde
Le signe du travail dépend de l'angle $\theta$ entre la force et le déplacement, c'est-à-dire du sens de la composante de la force le long du déplacement :

- si $\theta < 90°$, cette composante a le sens du déplacement, la force aide le mouvement : le travail est **moteur**, positif ;
- si $\theta = 90°$, la force est perpendiculaire au déplacement, cette composante est nulle : le travail est **nul** ;
- si $\theta > 90°$, cette composante est de sens opposé au déplacement, la force s'oppose au mouvement : le travail est **résistant**, négatif.

Le vérin qui pousse une pièce a un travail moteur. La réaction normale d'un sol horizontal a un travail nul. Exemple du cours (exercice 6) : une pièce glisse sur une rampe, de $A$ à $B$, sur 3,0 m, freinée par un frottement de 20 N parallèle à la rampe et de sens opposé au mouvement ($\theta = 180°$) ; son travail vaut $-20 \times 3{,}0 = -60$ J : les frottements retirent de l'énergie au système. En Première, ce signe est donné directement par le produit scalaire.
:::

::: niveau Première
Le signe du travail dépend de l'angle $\theta$ entre la force et le déplacement :

- si $\theta < 90°$, la force aide le mouvement : le travail est **moteur**, positif ;
- si $\theta = 90°$, la force est perpendiculaire au déplacement : le travail est **nul** ;
- si $\theta > 90°$, la force s'oppose au mouvement : le travail est **résistant**, négatif.

Le vérin qui pousse une pièce a un travail moteur. Les frottements ont un travail résistant : ils retirent de l'énergie au système. La réaction normale d'un sol horizontal a un travail nul.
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
Le poids est l'action à distance de la Terre ; il est vertical, vers le bas, de valeur $P = m \times g$, avec $g = 9{,}81$ N/kg. Exemple du cours : un pont roulant soulève une charge de 250 kg, de poids $250 \times 9{,}81 = 2\,452{,}5$ N, de 2,0 m, puis la déplace à l'horizontale de 6,0 m.

- Pendant la montée, le poids s'oppose au déplacement : son travail vaut $-2\,452{,}5 \times 2{,}0 = -4\,905$ J.
- Pendant le déplacement horizontal, le poids est perpendiculaire au déplacement : son travail est nul, la hauteur ne change pas.

Pour le poids, seule compte donc la **différence de hauteur** entre le départ et l'arrivée, pas le chemin suivi : monter la charge de 2,0 m par une pente droite ou par un escalier donne le même travail du poids, −4 905 J, car sur les paliers il est nul.

Les 4 905 J fournis contre le poids ne sont pas perdus : la charge les garde tant qu'elle reste en hauteur, et les rend si on la laisse redescendre. C'est l'énergie de position vue en 3e. Le programme de 3e la range dans l'énergie potentielle, l'énergie qui dépend de la position de l'objet ; le lycée la nomme **énergie potentielle de pesanteur**. Son calcul, $E_{pp} = m \times g \times z$ avec $z$ l'altitude, n'est pas au programme de 3e : il est vu en Première, où l'on dit que le poids est une **force conservative**.
:::

::: niveau Seconde
Le poids $\vec{P} = m \, \vec{g}$ est vertical, vers le bas, de valeur $P = m \times g$, avec $g = 9{,}81$ N/kg. Sur un déplacement horizontal, il est perpendiculaire au déplacement : son travail est nul. Sur un déplacement vertical, il travaille. On repère l'altitude $z$ sur un axe vertical orienté vers le haut. Pour aller d'un point $A$ à un point $B$, par une pente droite ou par un escalier, le travail du poids ne dépend que de la **différence d'altitude** entre $A$ et $B$, pas du chemin suivi : sur chaque palier, il est nul ; sur chaque marche, il dépend seulement de la hauteur de la marche.

Exemple du cours : un pont roulant soulève une charge de 250 kg, de poids $250 \times 9{,}81 = 2\,452{,}5$ N, de $z = 0$ à $z = 2{,}0$ m, puis la déplace horizontalement de 6,0 m. Le travail du poids vaut $-2\,452{,}5 \times 2{,}0 = -4\,905$ J pendant la montée et 0 J pendant la translation.

Ces 4 905 J fournis contre le poids sont stockés dans la hauteur : on les appelle **énergie potentielle de pesanteur** $E_{pp}$, l'énergie de position du collège. Soulever une charge lui fait gagner de l'énergie potentielle ; la laisser descendre lui en fait perdre. Le travail, l'énergie potentielle de pesanteur et le nom de **force conservative** donné au poids ne sont pas au programme de Seconde : ils sont étudiés en Première.
:::

::: niveau Première
Le poids est une force particulière. Sur un déplacement horizontal, il est perpendiculaire au déplacement : son travail est nul. Sur un déplacement vertical, il travaille. Pour aller d'un point $A$ à un point $B$, par une pente droite ou par un escalier, son travail ne dépend que de la **différence d'altitude** entre $A$ et $B$, pas du chemin suivi. On dit que le poids est une **force conservative**.

On associe alors à chaque altitude une énergie stockée, l'**énergie potentielle de pesanteur** $E_{pp}$. Soulever une charge lui fait gagner de l'énergie potentielle ; la laisser descendre lui en fait perdre. Cette énergie est celle que la 3ème appelait énergie de position.
:::

![Deux chemins de A à B, la pente droite et l'escalier : le travail du poids vaut m g (zA − zB) par les deux, car sur les paliers il est nul](img/trv-chemin.svg)

> **À retenir** : le travail d'une force est l'énergie qu'elle transfère le long d'un déplacement. Il est moteur, nul ou résistant selon l'angle. Le travail du poids ne dépend que de la différence d'altitude, ce qui définit l'énergie potentielle de pesanteur.

::: facile
Le poids tire toujours vers le bas.
Pour le poids, seule la hauteur compte.
Le chemin suivi donne le même résultat.
Un objet en hauteur garde de l'énergie : l'**énergie potentielle**.
:::

```mermaid
flowchart TB
    F["Force constante F"] --> D["Déplacement AB"]
    D --> A{"Angle θ entre<br/>F et AB"}
    A -->|"θ < 90°"| M["Travail moteur<br/>W > 0"]
    A -->|"θ = 90°"| N["Travail nul"]
    A -->|"θ > 90°"| R["Travail résistant<br/>W < 0"]
```

# Les formules

## Le travail d'une force constante

Le travail d'une force constante $\vec{F}$ dont le point d'application se déplace de $A$ à $B$ est le produit scalaire de la force par le vecteur déplacement :

$$W_{AB}(\vec{F}) = \vec{F} \cdot \overrightarrow{AB} = F \times AB \times \cos \theta$$

Les unités : $F$ en newtons (N), $AB$ en mètres (m), $W$ en joules (J). Un joule est le travail d'une force de 1 N dont le point d'application se déplace de 1 m dans le sens de la force.

**Ce que cela représente.**

- **Données.** Une traction de 150 N inclinée de 30°, sur un déplacement horizontal de 5,0 m.
- **Méthode.** On multiplie la composante le long du déplacement par la longueur : $W = 150 \times 5{,}0 \times \cos 30°$.
- **Résultat.** $W \approx 649{,}5$ J, contre 750 J pour une traction horizontale.
- **Interprétation.** Plus la sangle est inclinée, moins la traction travaille : à 90°, le travail est nul.

![Courbe W = 750 cos θ : 750 J à 0°, ≈ 649,5 J à 30°, 0 J à 90°](img/trv-graphe-ex1.svg)

## Le travail du poids

On repère l'altitude $z$ sur un axe vertical orienté **vers le haut**. Le travail du poids entre $A$ et $B$ vaut :

$$W_{AB}(\vec{P}) = m \times g \times (z_A - z_B)$$

Il est positif quand l'objet descend ($z_A > z_B$) et négatif quand il monte.

## L'énergie potentielle de pesanteur

L'énergie potentielle de pesanteur d'un objet de masse $m$ à l'altitude $z$ vaut, avec l'origine de l'axe choisie comme référence :

$$E_{pp} = m \times g \times z$$

La variation d'énergie potentielle entre $A$ et $B$ est l'opposé du travail du poids :

$$\Delta E_{pp} = E_{pp}(B) - E_{pp}(A) = -W_{AB}(\vec{P})$$

**Ce que cela représente.**

- **Données.** Une charge de 250 kg, l'origine de l'axe au sol.
- **Méthode.** On multiplie la masse par $g$ et par l'altitude : $E_{pp} = 250 \times 9{,}81 \times z$.
- **Résultat.** À 2 m de haut, $E_{pp} = 4\,905$ J.
- **Interprétation.** $E_{pp}$ est proportionnelle à l'altitude. Sa valeur dépend du zéro choisi, mais ses **variations** n'en dépendent pas : c'est elles qui comptent dans un bilan.

![Droite Epp = 2452,5 × z pour une charge de 250 kg : 4 905 J à 2 m](img/trv-epp.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $W_{AB}(\vec{F})$ | travail de la force entre $A$ et $B$, en J | traction d'un chariot |
| $F$ | valeur de la force, en N | 150 N sur la sangle |
| $AB$ | longueur du déplacement, en m | 5,0 m de couloir |
| $\theta$ | angle entre la force et le déplacement | 30° pour la sangle |
| $z$ | altitude, axe vertical vers le haut, en m | hauteur de la plate-forme |
| $E_{pp}$ | énergie potentielle de pesanteur, en J | charge du pont roulant |
| $g$ | intensité de la pesanteur, 9,81 N/kg | la même dans tout l'atelier |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    E["Formes d'énergie<br/>(3ème)"] --> T["Travail d'une force<br/>(1ère)"]
    S["Produit scalaire<br/>(maths, 1ère)"] --> T
    F["Lois de Newton<br/>(fil 1, 1ère)"] --> T
    T --> K["Énergie cinétique,<br/>énergie mécanique (1ère)"]
    K --> R["Puissance et<br/>rendement (Tle)"]
    click E href "energies-conversions.md"
    click S href "../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md"
    click F href "../fil-1-forces-equilibre/lois-newton-equilibre.md"
    click K href "energie-cinetique-potentielle.md"
    click R href "puissance-rendement.md"
```

La 3ème nommait les conversions ; le travail les **chiffre** en joules. On réutilise les forces des [lois de Newton](../fil-1-forces-equilibre/lois-newton-equilibre.md), mais on ne cherche plus leur somme : on calcule l'énergie que chacune transfère. Le [produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md) porte tout le calcul.

Le cours suivant, [énergie cinétique et énergie mécanique](energie-cinetique-potentielle.md), relie la somme des travaux à la variation de vitesse : c'est le théorème de l'énergie cinétique. En Terminale, le travail fourni par seconde deviendra la [puissance](puissance-rendement.md).

# Exemple travaillé

**Un pont roulant soulève verticalement une charge de 250 kg de 2,0 m, puis la déplace horizontalement de 6,0 m.** On cherche le travail du poids pendant chaque phase et l'énergie potentielle gagnée. L'axe $z$ est vertical, vers le haut, avec l'origine au sol.

**Étape 1, calculer le poids.**

$$P = m \times g = 250 \times 9{,}81 = 2\,452{,}5 \text{ N}$$

**Étape 2, travail du poids pendant la montée.** Le poids est vertical vers le bas, le déplacement est vertical vers le haut : $\theta = 180°$ et $\cos 180° = -1$.

$$W_1 = 2\,452{,}5 \times 2{,}0 \times (-1) = -4\,905 \text{ J}$$

Le travail est **résistant** : le poids s'oppose à la montée. On retrouve la formule du travail du poids, $m \, g \, (z_A - z_B) = 2\,452{,}5 \times (0 - 2{,}0) = -4\,905$ J.

**Étape 3, travail du poids pendant la translation.** Le déplacement est horizontal : $\theta = 90°$ et $\cos 90° = 0$, donc $W_2 = 0$ J. Le poids ne travaille pas sur un déplacement horizontal.

**Étape 4, énergie potentielle gagnée.** La charge passe de $z = 0$ à $z = 2{,}0$ m :

$$\Delta E_{pp} = m \times g \times \Delta z = 2\,452{,}5 \times 2{,}0 = 4\,905 \text{ J}$$

On a bien $\Delta E_{pp} = -(W_1 + W_2)$ ✓ : l'énergie que le câble a dû fournir contre le poids est stockée dans la hauteur.

![Pont roulant : montée de 2,0 m, travail du poids −4 905 J ; translation de 6,0 m, travail nul ; énergie potentielle gagnée 4 905 J](img/trv-graphe-ex.svg)

**Sur le schéma.**

- **Flèche verte verticale.** Pendant la montée, le poids est opposé au déplacement : travail de −4 905 J.
- **Flèche verte horizontale.** Pendant la translation, le poids est perpendiculaire au déplacement : travail nul.
- **Interprétation.** Déplacer la charge à l'horizontale ne coûte aucune énergie contre le poids ; seuls les frottements du chariot en consomment.

# Pièges classiques

> **Piège classique** : oublier le cosinus. Écrire $W = F \times d$ sans l'angle surestime le travail dès que la force est inclinée. Le bon réflexe : chercher quelle part de la force agit dans le sens du déplacement, c'est $F \cos \theta$.

> **Piège n°2** : oublier le signe. Une force opposée au mouvement a un travail **négatif**. Le poids pendant une montée retire de l'énergie à la charge ; l'écrire positif fausse tout le bilan.
>
> Avec l'axe $z$ vers le haut, la formule $m \, g \, (z_A - z_B)$ donne le signe toute seule : départ moins arrivée.

> **Piège n°3** : mélanger les unités. Le travail s'exprime en joules, pas en newtons ni en watts. La hauteur se met en mètres : 150 cm s'écrivent 1,5 m, sinon le travail est 100 fois trop grand.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le travail d'un vérin pousseur

**Difficulté : 1/5**

**Énoncé.** Sur un convoyeur, un vérin pousse une pièce horizontalement sur 0,15 m, avec une force constante de 300 N dirigée dans le sens du déplacement. La pièce glisse sur une table horizontale.

1. Calculer le travail de la force du vérin. Est-il moteur ou résistant ?
2. Quel est le travail de la réaction normale de la table ? Justifier.

**Solution**

1. **Vérin.** La force et le déplacement ont le même sens : $\theta = 0°$ et $W = 300 \times 0{,}15 \times \cos 0° = 45$ J. Le travail est moteur.
2. **Réaction normale.** Elle est verticale, perpendiculaire au déplacement horizontal : $\cos 90° = 0$, son travail est nul.

::: demonstration

**Données.** $F = 300$ N ; $AB = 0{,}15$ m ; force parallèle au déplacement et de même sens ; réaction normale verticale.

**On cherche.** Le travail de chaque force.

**Raisonnement.** Démonstration directe : on applique $W = F \times AB \times \cos \theta$, avec l'angle $\theta$ entre la force et le déplacement.

**Étape 1, force du vérin.** $\theta = 0°$, donc $\cos \theta = 1$ :

$$W(\vec{F}) = 300 \times 0{,}15 \times 1 = 45 \text{ J}$$

Le travail est positif : il est moteur.

**Étape 2, réaction normale.** $\theta = 90°$, donc $\cos \theta = 0$ :

$$W(\vec{R}_N) = R_N \times 0{,}15 \times 0 = 0 \text{ J}$$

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

Un opérateur tire un chariot sur un sol horizontal, sur une distance de 5,0 m, avec une force constante de 150 N inclinée de 30° au-dessus de l'horizontale.

1. Calculer le travail de la force de traction.
2. Calculer le travail qu'aurait une traction horizontale de même valeur.
3. Quelle est la valeur de la composante verticale de la traction ? Travaille-t-elle ?

**Solution**

1. On applique la formule du travail avec $\theta = 30°$ :

   $$W = 150 \times 5{,}0 \times \cos 30° \approx 649{,}5 \text{ J}$$

2. Avec une traction horizontale, $\theta = 0°$ et $\cos 0° = 1$ :

   $$W' = 150 \times 5{,}0 = 750 \text{ J}$$

   La sangle inclinée transfère environ 100 J de moins.

3. La composante verticale vaut $150 \times \sin 30° = 75$ N. Elle est perpendiculaire au déplacement : elle ne travaille pas. Elle soulage le sol sans faire avancer le chariot.

::: demonstration

**Données.** $F = 150$ N ; $AB = 5{,}0$ m ; $\theta = 30°$.

**Travail de la traction.**

:::: calcul Travail de la sangle inclinée
- [3] Le travail d'une force constante est le produit scalaire de la force par le déplacement :

  $$W_{AB}(\vec{F}) = F \times AB \times \cos \theta$$

- [4] La calculatrice, en mode degrés, donne $\cos 30° \approx 0{,}866$.
- [4] On regroupe les deux premiers facteurs : $F \times AB = 150 \times 5{,}0 = 750$ J.
- [2] Le travail s'écrit :

  $$W_{AB}(\vec{F}) = 750 \times \cos 30°$$

- [1] Application numérique :

  $$W_{AB}(\vec{F}) \approx 750 \times 0{,}866 \approx 649{,}5 \text{ J}$$

::::

**Comparaison.**

:::: calcul Écart avec une traction horizontale
- [3] Une traction horizontale fait un angle nul avec le déplacement, et $\cos 0° = 1$ :

  $$W' = F \times AB = 750 \text{ J}$$

- [4] On retranche le travail de la sangle inclinée : $W' - W \approx 750 - 649{,}5$, soit $W' - W \approx 100{,}5$ J.
- [1] La sangle inclinée transfère environ 100 J de moins :

  $$W' - W \approx 100 \text{ J}$$

::::

**Composante verticale.** Elle vaut $F \sin \theta = 150 \times 0{,}5 = 75$ N. Elle fait un angle de 90° avec le déplacement, et $\cos 90° = 0$ : son travail est nul.

**Conclusion.** La traction inclinée travaille $W \approx 649{,}5$ J, contre 750 J à l'horizontale ; sa composante verticale de 75 N ne travaille pas.

:::

```python run
from math import cos, sin, radians
F = 150       # valeur de la traction, en N
AB = 5.0      # longueur du déplacement, en m
theta = 30    # angle de la sangle, en degrés
W = F * AB * cos(radians(theta))
W_horizontal = F * AB
print(f"W = {W:.1f} J ; traction horizontale : {W_horizontal:.0f} J")
print(f"écart : {W_horizontal - W:.1f} J ; composante verticale : {F * sin(radians(theta)):.0f} N")
```

![Courbe W = 750 cos θ : 750 J à 0°, ≈ 649,5 J à 30°, 0 J à 90°](img/trv-graphe-ex1.svg)

**Sur le graphe.**

- **La courbe orange.** Elle donne le travail de la traction pour chaque inclinaison de la sangle.
- **Les points bleus.** 750 J à 0°, ≈ 649,5 J à 30°, 0 J à 90° : la traction verticale ne fait pas avancer le chariot.
- **Interprétation.** La courbe descend lentement au début : une sangle un peu inclinée ne coûte presque rien. Au-delà de 45°, la perte devient forte.

## Exercice 3 — La caisse montée sur une plate-forme

**Difficulté : 3/5**

Un opérateur monte verticalement une caisse de 40 kg du sol jusqu'à une plate-forme située 1,5 m plus haut. La montée se fait à vitesse constante ; on néglige l'action de l'air : la caisse ne subit que son poids et la force de l'opérateur. L'axe $z$ est vertical, vers le haut, avec l'origine au sol.

1. Calculer le travail du poids pendant la montée.
2. Quel est le travail de la force exercée par l'opérateur ?
3. Calculer la variation d'énergie potentielle de la caisse.

**Solution**

1. La caisse passe de $z_A = 0$ à $z_B = 1{,}5$ m :

   $$W(\vec{P}) = 40 \times 9{,}81 \times (0 - 1{,}5) = -588{,}6 \text{ J}$$

   Le travail du poids est résistant.

2. La vitesse est constante : d'après le principe d'inertie, la force de l'opérateur compense le poids. Elle est verticale vers le haut, de valeur $P = 392{,}4$ N, dans le sens du déplacement : $W(\vec{F}) = +588{,}6$ J.

3. $\Delta E_{pp} = m \, g \, \Delta z = 40 \times 9{,}81 \times 1{,}5 = 588{,}6$ J. L'énergie fournie par l'opérateur est stockée dans la hauteur.

::: demonstration

**Données.** $m = 40$ kg ; $g = 9{,}81$ N/kg ; $z_A = 0$ ; $z_B = 1{,}5$ m ; montée verticale à vitesse constante.

**Travail du poids.**

:::: calcul Travail du poids pendant la montée
- [3] On applique la formule du travail du poids, avec l'axe $z$ vers le haut :

  $$W_{AB}(\vec{P}) = m \times g \times (z_A - z_B)$$

- [4] La différence d'altitude, départ moins arrivée, vaut $0 - 1{,}5 = -1{,}5$ m : elle est négative car la caisse monte.
- [4] Le poids vaut $m \times g = 40 \times 9{,}81 = 392{,}4$ N.
- [1] Le travail du poids vaut :

  $$W_{AB}(\vec{P}) = 392{,}4 \times (-1{,}5) = -588{,}6 \text{ J}$$

::::

**Force de l'opérateur.** Le mouvement est rectiligne et uniforme : d'après le principe d'inertie, les forces qui s'exercent sur la caisse se compensent :

$$\vec{F} + \vec{P} = \vec{0}$$

La force $\vec{F}$ est l'opposée du poids : verticale, vers le haut, de valeur $F = 392{,}4$ N. Elle a le sens du déplacement, $\theta = 0°$ :

$$W_{AB}(\vec{F}) = F \times AB \times \cos 0° = 392{,}4 \times 1{,}5 = 588{,}6 \text{ J}$$

**Énergie potentielle.** La variation d'énergie potentielle est l'opposée du travail du poids :

$$\Delta E_{pp} = -W_{AB}(\vec{P}) = 588{,}6 \text{ J}$$

**Conclusion.** $W(\vec{P}) = -588{,}6$ J, $W(\vec{F}) = +588{,}6$ J, et la caisse gagne 588,6 J d'énergie potentielle.

:::

```python run
m = 40       # masse de la caisse, en kg
g = 9.81     # N/kg
zA, zB = 0, 1.5   # altitudes de départ et d'arrivée, en m
W_poids = m * g * (zA - zB)
W_operateur = m * g * (zB - zA)   # vitesse constante : F compense P
dEpp = m * g * (zB - zA)
print(f"W(P) = {W_poids:.1f} J ; W(F) = {W_operateur:.1f} J")
print(f"variation de Epp : {dEpp:.1f} J")
```

![Caisse de 40 kg montée de 1,5 m : la force de l'opérateur travaille +588,6 J, le poids −588,6 J](img/trv-graphe-ex2.svg)

**Sur le schéma.**

- **Flèche orange.** La force de l'opérateur a le sens de la montée : travail moteur, +588,6 J.
- **Flèche violette.** Le poids s'oppose à la montée : travail résistant, −588,6 J.
- **Interprétation.** La somme des travaux est nulle, et la vitesse reste constante. Le cours suivant montre que ce n'est pas un hasard : c'est le [théorème de l'énergie cinétique](energie-cinetique-potentielle.md).

## Exercice 4 — Par l'escalier ou par le monte-charge

**Difficulté : 3/5**

**Énoncé.** Une caisse de 30 kg est descendue d'une mezzanine, à 3 m au-dessus du sol, jusqu'au sol de l'atelier. Deux chemins sont possibles : l'escalier, qui fait des allers-retours sur 12 m de long, ou le monte-charge, qui descend verticalement. On prend l'origine des altitudes au sol, l'axe $z$ vers le haut, et $g = 9{,}81$ N/kg.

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

**Raisonnement.** Démonstration directe : on découpe un chemin quelconque en petits déplacements ; seule leur partie verticale fait travailler le poids, et ces parties s'ajoutent pour donner la différence d'altitude.

**Étape 1, énergies potentielles.**

$$E_{pp}(A) = m \, g \, z_A = 30 \times 9{,}81 \times 3 = 882{,}9 \text{ J} \qquad E_{pp}(B) = 0 \text{ J}$$

**Étape 2, monte-charge.** Le déplacement est vertical, vers le bas, comme le poids : $\theta = 0°$ et :

$$W(\vec{P}) = m \, g \times AB = 30 \times 9{,}81 \times 3 = 882{,}9 \text{ J}$$

**Étape 3, escalier.** Sur chaque petit déplacement de composantes $(\Delta x \,;\, \Delta z)$, le travail du poids $(0 \,;\, -m \, g)$ vaut $-m \, g \, \Delta z$ : les parties horizontales ne comptent pas. La somme des $\Delta z$ sur tout le chemin vaut $z_B - z_A$, d'où :

$$W(\vec{P}) = -m \, g \, (z_B - z_A) = m \, g \, (z_A - z_B) = 882{,}9 \text{ J}$$

**Conclusion.** Par les deux chemins, le poids travaille de 882,9 J, ce qui est aussi la baisse d'énergie potentielle : le poids est une force conservative.

:::

```python run
MASS_KG = 30
GRAVITY = 9.81            # N/kg
START_ALTITUDE_M = 3
END_ALTITUDE_M = 0
# escalier : paliers successifs (déplacement horizontal en m, variation d'altitude en m)
STAIR_STEPS = [(3, -0.75), (-3, -0.75), (3, -0.75), (-3, -0.75)]


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


lift_work = MASS_KG * GRAVITY * (START_ALTITUDE_M - END_ALTITUDE_M)
stair_work = sum(-MASS_KG * GRAVITY * dz for dx, dz in STAIR_STEPS)    # P · Δ = 0 × Δx − m g Δz
print(f"Epp sur la mezzanine : {fr(MASS_KG * GRAVITY * START_ALTITUDE_M)} J")
print(f"travail du poids, monte-charge : {fr(lift_work)} J")
print(f"travail du poids, escalier : {fr(stair_work)} J")
```

![Exercice 4 : caisse de 30 kg descendue de 3 m, par le monte-charge (trajet vertical) ou par l'escalier (allers-retours de 12 m) ; le travail du poids vaut 882,9 J sur les deux chemins](img/trv-escalier.svg)

**Sur le schéma.**

- **Trajet violet.** Le monte-charge descend tout droit de 3 m.
- **Trajet orange.** L'escalier fait quatre volées de 3 m de long, soit 12 m en plan, pour la même descente de 3 m.
- **Interprétation.** Le poids ne « voit » que la différence d'altitude : 882,9 J dans les deux cas.

## Exercice 5 — Un treuil qui tire un wagonnet sur une pente

**Difficulté : 4/5**

**Énoncé.** Un treuil tire un wagonnet de 150 kg sur un rail incliné de 10° sur l'horizontale, sur 8 m vers le haut. Le câble exerce une force constante de 400 N, inclinée de 15° au-dessus de la direction du rail. Le long du rail, un frottement constant de 60 N s'oppose au mouvement ; $g = 9{,}81$ N/kg.

1. Faire l'inventaire des forces et donner le signe du travail de chacune.
2. Calculer le travail de chaque force sur les 8 m.
3. Calculer la somme des travaux. Que peut-on dire de la vitesse du wagonnet ?

**Solution**

1. **Signes.** Câble : moteur ; poids : résistant, le wagonnet monte ; frottement : résistant ; réaction normale : nul.
2. **Travaux.** $W(\vec{T}) = 400 \times 8 \times \cos 15° \approx 3091$ J ; $W(\vec{P}) = -150 \times 9{,}81 \times 8 \sin 10° \approx -2044$ J ; $W(\vec{f}) = -60 \times 8 = -480$ J ; $W(\vec{R}_N) = 0$.
3. **Somme.** $3091 - 2044 - 480 \approx 567$ J : la somme est positive, le wagonnet gagne de l'énergie cinétique, il accélère.

::: demonstration

**Données.** $m = 150$ kg ; pente $\alpha = 10°$ ; $AB = 8$ m vers le haut ; $T = 400$ N à 15° du rail ; $f = 60$ N ; $g = 9{,}81$ N/kg.

**On cherche.** Le travail de chaque force, puis leur somme.

**Raisonnement.** Démonstration directe : pour chaque force, on repère l'angle entre la force et le déplacement, ou on utilise la différence d'altitude pour le poids, puis on additionne.

**Étape 1, câble.** L'angle entre la force et le déplacement vaut 15° :

$$W(\vec{T}) = T \times AB \times \cos 15° = 400 \times 8 \times 0{,}966 \approx 3091 \text{ J}$$

**Étape 2, poids.** Le wagonnet monte de $8 \sin 10° \approx 1{,}389$ m ; avec $z_B - z_A = 1{,}389$ m :

$$W(\vec{P}) = m \, g \, (z_A - z_B) \approx 150 \times 9{,}81 \times (-1{,}389) \approx -2044 \text{ J}$$

**Étape 3, frottement et réaction.** Le frottement est opposé au déplacement, $\theta = 180°$ : $W(\vec{f}) = -60 \times 8 = -480$ J. La réaction normale est perpendiculaire au rail : $W(\vec{R}_N) = 0$.

**Étape 4, somme.**

$$\sum W \approx 3091 - 2044 - 480 + 0 \approx 567 \text{ J}$$

**Conclusion.** La somme des travaux vaut 567 J, positive : le wagonnet accélère pendant la montée.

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

works = {
    "câble": CABLE_FORCE_N * DISTANCE_M * cos(radians(CABLE_ANGLE_DEG)),
    "poids": -MASS_KG * GRAVITY * DISTANCE_M * sin(radians(SLOPE_DEG)),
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
- **Flèches rouge et orange.** Le frottement et le poids freinent la montée.
- **Interprétation.** Le câble fournit plus que ce que prennent le poids et le frottement : les 567 J restants font accélérer le wagonnet.

## Exercice 6 — La rampe de chargement

**Difficulté : 4/5**

Une pièce de 12 kg glisse sur une rampe de chargement, de son sommet $A$ jusqu'à son pied $B$. La rampe est inclinée de 25° sur l'horizontale et mesure $AB = 3{,}0$ m. Le long de la rampe, une force de frottement constante de 20 N s'oppose au mouvement.

![Rampe inclinée de 25° : la pièce glisse de A à B sur 3,0 m ; la hauteur h vaut 3,0 × sin 25°](img/trv-montage.svg)

1. Faire l'inventaire des forces qui s'exercent sur la pièce.
2. Calculer le travail du poids de deux façons : avec le produit scalaire, puis avec la différence d'altitude.
3. Calculer le travail de la réaction normale et celui du frottement.
4. Calculer la somme des travaux. Que devient cette énergie ?

**Solution**

1. La pièce subit son poids $\vec{P}$, vertical vers le bas ; la réaction normale $\vec{R}$ de la rampe, perpendiculaire à la rampe ; la force de frottement $\vec{f}$, parallèle à la rampe et opposée au mouvement.

2. Le poids vaut $P = 12 \times 9{,}81 = 117{,}72$ N. Le déplacement descend à 25° sous l'horizontale ; le poids est vertical. L'angle entre eux vaut $90° - 25° = 65°$ :

   $$W(\vec{P}) = 117{,}72 \times 3{,}0 \times \cos 65° \approx 149{,}3 \text{ J}$$

   Autre méthode : la hauteur de la rampe vaut $h = 3{,}0 \times \sin 25° \approx 1{,}268$ m, et $W(\vec{P}) = m \, g \, h \approx 149{,}3$ J. Les deux méthodes donnent le même résultat.

3. La réaction normale est perpendiculaire au déplacement : $W(\vec{R}) = 0$ J. Le frottement est opposé au déplacement, $\theta = 180°$ : $W(\vec{f}) = 20 \times 3{,}0 \times (-1) = -60$ J.

4. La somme vaut $149{,}3 + 0 - 60 \approx 89{,}3$ J. Cette énergie fait accélérer la pièce : le cours suivant montrera qu'elle se retrouve en énergie cinétique.

::: demonstration

**Données.** $m = 12$ kg ; $g = 9{,}81$ N/kg ; $AB = 3{,}0$ m ; inclinaison $\alpha = 25°$ ; $f = 20$ N.

**Angle entre le poids et le déplacement.** Le déplacement fait l'angle $\alpha$ avec l'horizontale, et le poids est vertical. L'angle cherché vaut donc $\theta = 90° - \alpha = 65°$.

**Travail du poids par le produit scalaire.**

:::: calcul Travail du poids sur la rampe
- [3] On applique la formule du travail d'une force constante :

  $$W_{AB}(\vec{P}) = P \times AB \times \cos \theta$$

- [4] Le poids vaut $P = m \times g = 12 \times 9{,}81 = 117{,}72$ N.
- [4] Les angles $65°$ et $25°$ sont complémentaires, donc $\cos 65° = \sin 25° \approx 0{,}42262$.
- [2] On remplace par les valeurs :

  $$W_{AB}(\vec{P}) = 117{,}72 \times 3{,}0 \times \cos 65°$$

- [1] Application numérique :

  $$W_{AB}(\vec{P}) \approx 353{,}16 \times 0{,}42262 \approx 149{,}3 \text{ J}$$

::::

**Travail du poids par l'altitude.**

:::: calcul Même travail par la différence d'altitude
- [3] Dans le triangle rectangle formé par la rampe, la hauteur est le côté opposé à l'angle $\alpha$, et la rampe est l'hypoténuse :

  $$h = AB \times \sin \alpha$$

- [4] Application numérique : $h = 3{,}0 \times \sin 25° \approx 3{,}0 \times 0{,}42262 \approx 1{,}268$ m.
- [4] La pièce descend de la hauteur $h$, donc $z_A - z_B = h$.
- [2] Le travail du poids s'écrit :

  $$W_{AB}(\vec{P}) = m \times g \times h$$

- [1] Application numérique :

  $$W_{AB}(\vec{P}) \approx 117{,}72 \times 1{,}268 \approx 149{,}3 \text{ J}$$

::::

**Réaction et frottement.** $\vec{R}$ est perpendiculaire au déplacement, $\cos 90° = 0$, donc $W(\vec{R}) = 0$. $\vec{f}$ est opposée au déplacement, $\cos 180° = -1$ :

$$W_{AB}(\vec{f}) = f \times AB \times \cos 180° = 20 \times 3{,}0 \times (-1) = -60 \text{ J}$$

**Somme des travaux.**

$$\sum W \approx 149{,}3 + 0 - 60 \approx 89{,}3 \text{ J}$$

**Conclusion.** Le poids fournit ≈ 149,3 J, le frottement en retire 60 J : il reste ≈ 89,3 J pour faire accélérer la pièce.

:::

```python run
from math import cos, sin, radians
m = 12        # masse de la pièce, en kg
g = 9.81      # N/kg
AB = 3.0      # longueur de la rampe, en m
alpha = 25    # inclinaison de la rampe, en degrés
f = 20        # frottement, en N
P = m * g
W_produit = P * AB * cos(radians(90 - alpha))
h = AB * sin(radians(alpha))
W_altitude = m * g * h
W_f = -f * AB
print(f"W(P) par le produit scalaire : {W_produit:.1f} J ; par l'altitude : {W_altitude:.1f} J (h = {h:.3f} m)")
print(f"W(f) = {W_f:.1f} J ; somme : {W_produit + W_f:.1f} J")
```

![Pièce sur la rampe : le poids fait 65° avec le déplacement, travail ≈ +149,3 J ; réaction normale, travail nul ; frottement, travail −60 J ; somme ≈ +89,3 J](img/trv-graphe-ex3.svg)

**Sur le schéma.**

- **Flèche violette.** Le poids fait un angle de 65° avec le déplacement : travail moteur de ≈ 149,3 J.
- **Flèche orange.** La réaction est perpendiculaire à la rampe : travail nul.
- **Flèche rouge.** Le frottement remonte la pente : travail résistant, −60 J.
- **Interprétation.** Le travail du poids ne dépend que de la hauteur $h$ : une rampe plus longue et moins inclinée, de même hauteur, donnerait le même travail du poids, mais plus de frottement.

## Exercice 7 — La trajectoire d'un robot de transfert (exercice pivot : économiser l'énergie)

**Difficulté : 5/5**

**Énoncé.** Un robot transfère une pièce de 4 kg d'un poste $A$ à un poste $C$, dans un plan vertical muni d'un repère $(O \,;\, x, z)$, en mètres, l'axe $z$ étant vertical vers le haut : $A(0{,}2 \,;\, 0{,}8)$ et $C(1{,}5 \,;\, 0{,}9)$. Le programme actuel passe par un point de dégagement $B(1{,}1 \,;\, 0{,}3)$. Une autre trajectoire va directement de $A$ à $C$. Les moteurs du robot fournissent le travail nécessaire pour monter la pièce ; quand elle descend, l'énergie libérée est perdue dans les freins. Le robot fait 2000 cycles par jour ; $g = 9{,}81$ N/kg.

![Exercice 7 : trajectoires du robot dans le plan vertical ; A(0,2 ; 0,8), B(1,1 ; 0,3), C(1,5 ; 0,9) en mètres ; trajet actuel A → B → C, trajet direct A → C ; poids de la pièce 39,24 N vers le bas](img/trv-robot.svg)

**Rappel.** [Les coordonnées d'un vecteur](../../mathematiques/fil-2-geometrie-vecteurs/reperes-vecteurs.md) $\overrightarrow{AB}$ sont $(x_B - x_A \,;\, z_B - z_A)$.

**Rappel.** [Le produit scalaire en coordonnées](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md) : si $\vec{u}(a \,;\, b)$ et $\vec{v}(c \,;\, d)$ dans un repère orthonormé, alors $\vec{u} \cdot \vec{v} = a \, c + b \, d$.

1. Donner les coordonnées du poids $\vec{P}$ de la pièce et des vecteurs $\overrightarrow{AB}$, $\overrightarrow{BC}$ et $\overrightarrow{AC}$.
2. Calculer, avec le produit scalaire, le travail du poids sur $AB$, sur $BC$ et sur $AC$. Vérifier avec $m \, g \, (z_{\text{départ}} - z_{\text{arrivée}})$.
3. Quelle énergie les moteurs fournissent-ils pour lever la pièce à chaque cycle, sur chaque trajectoire ?
4. Quelle énergie économise-t-on par jour avec la trajectoire directe ? Conclure.

**Solution**

1. **Coordonnées.** $\vec{P}(0 \,;\, -39{,}24)$ N ; $\overrightarrow{AB}(0{,}9 \,;\, -0{,}5)$, $\overrightarrow{BC}(0{,}4 \,;\, 0{,}6)$ et $\overrightarrow{AC}(1{,}3 \,;\, 0{,}1)$, en m.
2. **Travaux.** $W_{AB} = 0 \times 0{,}9 + (-39{,}24) \times (-0{,}5) = 19{,}62$ J ; $W_{BC} = -39{,}24 \times 0{,}6 \approx -23{,}54$ J ; $W_{AC} = -39{,}24 \times 0{,}1 \approx -3{,}92$ J. La différence d'altitude donne les mêmes valeurs.
3. **Énergie des moteurs.** Seules les montées coûtent : 23,54 J par cycle en passant par $B$, 3,92 J en trajet direct. Les 19,62 J libérés de $A$ à $B$ sont perdus dans les freins.
4. **Économie.** $(23{,}54 - 3{,}92) \times 2000 \approx 39\,240$ J par jour, six fois moins d'énergie pour lever la pièce.

**Décision : programmer la trajectoire directe A → C, si l'espace de travail le permet ; elle demande 3,92 J par cycle au lieu de 23,54 J, soit environ 39 240 J économisés par jour.**

::: demonstration

**Données.** $m = 4$ kg ; $g = 9{,}81$ N/kg ; $A(0{,}2 \,;\, 0{,}8)$, $B(1{,}1 \,;\, 0{,}3)$, $C(1{,}5 \,;\, 0{,}9)$ ; 2000 cycles par jour ; énergie des descentes perdue.

**On cherche.** Le travail du poids sur chaque segment, puis l'énergie fournie par les moteurs sur chaque trajectoire.

**Raisonnement.** Démonstration directe : le poids est une force constante, donc son travail sur un segment est le produit scalaire du poids et du vecteur déplacement ; on le calcule en coordonnées, puis on additionne ce que les moteurs doivent fournir sur les montées.

**Étape 1, coordonnées.** $P = m \, g = 4 \times 9{,}81 = 39{,}24$ N, vertical vers le bas, donc $\vec{P}(0 \,;\, -39{,}24)$. Les déplacements :

$$\overrightarrow{AB}(1{,}1 - 0{,}2 \,;\, 0{,}3 - 0{,}8) = (0{,}9 \,;\, -0{,}5) \qquad \overrightarrow{BC}(0{,}4 \,;\, 0{,}6) \qquad \overrightarrow{AC}(1{,}3 \,;\, 0{,}1)$$

**Étape 2, travaux du poids.**

$$W_{AB} = \vec{P} \cdot \overrightarrow{AB} = 0 \times 0{,}9 + (-39{,}24) \times (-0{,}5) = 19{,}62 \text{ J}$$

$$W_{BC} = 0 \times 0{,}4 + (-39{,}24) \times 0{,}6 \approx -23{,}54 \text{ J} \qquad W_{AC} = (-39{,}24) \times 0{,}1 \approx -3{,}92 \text{ J}$$

**Étape 3, contrôle par les altitudes.** De $A$ à $B$ : $m \, g \, (z_A - z_B) = 39{,}24 \times 0{,}5 = 19{,}62$ J ; de $B$ à $C$ : $39{,}24 \times (-0{,}6) \approx -23{,}54$ J. La somme, $-3{,}92$ J, égale $W_{AC}$ : le travail du poids ne dépend pas du chemin.

**Étape 4, énergie des moteurs.** Sur une montée, les moteurs fournissent l'opposé du travail du poids ; sur une descente, rien n'est récupéré. Par $B$ : 23,54 J par cycle ; en direct : 3,92 J.

**Étape 5, sur une journée.**

$$(23{,}54 - 3{,}92) \times 2000 \approx 39\,240 \text{ J}$$

**Conclusion.** Le trajet par $B$ coûte six fois plus d'énergie de levage, parce que les 19,62 J libérés en descendant vers $B$ sont perdus dans les freins.

:::

```python run
MASS_KG = 4
GRAVITY = 9.81            # N/kg
CYCLES_PER_DAY = 2000
A, B, C = (0.2, 0.8), (1.1, 0.3), (1.5, 0.9)    # coordonnées (x ; z), en m
WEIGHT = (0.0, -MASS_KG * GRAVITY)               # poids (0 ; −m g), en N


def fr(value, digits=2):
    return f"{value:.{digits}f}".replace(".", ",")


def vector(start, end):
    return (end[0] - start[0], end[1] - start[1])


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def lifting_energy(path):
    """Énergie fournie par les moteurs : somme des −W(P) sur les segments où la pièce monte."""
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
```

![Exercice 7 : travail du poids et énergie de levage par cycle ; trajet A → B → C : 19,62 J puis −23,54 J, soit 23,54 J fournis par les moteurs ; trajet direct A → C : −3,92 J, soit 3,92 J fournis ; économie de 39 240 J par jour pour 2000 cycles](img/trv-robot-graphe.svg)

**Sur le graphe.**

- **Barres vertes.** Le travail du poids sur chaque segment : positif quand la pièce descend, négatif quand elle monte.
- **Barres orange.** L'énergie de levage fournie par les moteurs : 23,54 J en passant par $B$, 3,92 J en direct.
- **Interprétation.** Le travail du poids ne dépend que des altitudes, mais l'énergie consommée dépend du chemin dès que la descente n'est pas récupérée.

# Ce qu'il faut retenir

- Le travail d'une force est l'énergie qu'elle transfère le long d'un déplacement, en joules.
  - $\boldsymbol{W_{AB}(\vec{F}) = \vec{F} \cdot \overrightarrow{AB} = F \times AB \times \cos \theta}$
- Le travail est moteur si l'angle est aigu, nul si la force est perpendiculaire au déplacement, résistant si l'angle est obtus.
- Le travail du poids ne dépend que de la différence d'altitude, avec l'axe $z$ vers le haut.
  - $\boldsymbol{W_{AB}(\vec{P}) = m \times g \times (z_A - z_B)}$
- L'énergie potentielle de pesanteur mesure l'énergie stockée par l'altitude ; sa variation est l'opposée du travail du poids.
  - $\boldsymbol{E_{pp} = m \times g \times z}$
  - $\boldsymbol{\Delta E_{pp} = -W_{AB}(\vec{P})}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer le travail d'une force constante | $W = F \times AB \times \cos \theta$ | Les formules |
| Donner le signe d'un travail | $\theta < 90°$ moteur, $90°$ nul, $> 90°$ résistant | Ce que la notion représente |
| Calculer le travail du poids | $W = m \, g \, (z_A - z_B)$, axe vers le haut | Les formules |
| Calculer une énergie potentielle | $E_{pp} = m \, g \, z$ | Les formules |
| Traiter un déplacement horizontal | le poids ne travaille pas | Exemple travaillé |
| Travail d'une force parallèle au déplacement | $W = F \times AB$ | Exercice 1 |
| Comparer deux chemins | le travail du poids ne dépend que de $z_A - z_B$ | Exercice 4 |
| Travail d'une force inclinée sur une pente | angle entre la force et le rail | Exercice 5 |
| Travail d'un frottement constant | $W = -f \times AB$ | Exercice 6 |
| Faire un bilan de travaux | somme des travaux de toutes les forces | Exercice 6 |
| Travail en coordonnées | $W = \vec{F} \cdot \overrightarrow{AB} = F_x \, \Delta x + F_z \, \Delta z$ | Exercice 7 |

# Ressources et liens

- [Vidéos : travail d'une force constante, 1ère (YouTube)](https://www.youtube.com/results?search_query=travail+d%27une+force+constante+1%C3%A8re+sp%C3%A9cialit%C3%A9)
- [Vidéos : travail du poids et force conservative (YouTube)](https://www.youtube.com/results?search_query=travail+du+poids+force+conservative+1%C3%A8re)
- [Vidéos : énergie potentielle de pesanteur (YouTube)](https://www.youtube.com/results?search_query=%C3%A9nergie+potentielle+de+pesanteur+1%C3%A8re)
- [Vidéos : produit scalaire et travail (YouTube)](https://www.youtube.com/results?search_query=produit+scalaire+travail+d%27une+force)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
