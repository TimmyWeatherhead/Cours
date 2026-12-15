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

# Ce que la notion représente

## Le travail, une énergie transférée par une force

<!-- zone-niveau travail-transfert : 3ème → Première -->
::: niveau 3ème
En 3e, on modélise une action mécanique par une **force**, qui a une direction, un sens et une valeur en newtons (N). On sait aussi que l'énergie, exprimée en joules (J), passe d'un objet à un autre et change de forme sans disparaître. Ce cours apprend à calculer **combien** d'énergie une force donne à un objet en le déplaçant. Quand un opérateur tire un chariot, quand un vérin pousse une pièce, quand le câble d'un pont roulant soulève une charge, la force déplace l'endroit où elle s'applique, et de l'énergie passe à l'objet. Cette énergie s'appelle le **travail** de la force ; elle s'exprime en joules. Le travail d'une force n'est pas au programme de 3e : il est défini en Première.

Exemple du cours (exercice 2) : un opérateur monte une caisse de 40 kg de 1,5 m, à vitesse constante. Le poids de la caisse vaut $P = m \times g = 40 \times 9{,}81 = 392{,}4$ N ; pour la monter sans à-coup, l'opérateur exerce vers le haut une force de même valeur. Il donne à la caisse $392{,}4 \times 1{,}5 = 588{,}6$ J : c'est le travail de sa force.

Une force ne travaille que si l'objet se déplace : le poids d'une pièce posée sur une étagère ne travaille pas, car rien ne bouge. Et la force ne travaille pas toujours en entier : seule compte sa part **dans le sens du déplacement** (partie suivante).
:::

::: niveau Seconde
En Seconde, une action mécanique est modélisée par une force, représentée par un vecteur, et l'on a vu avec le principe d'inertie comment les forces agissent sur le mouvement. L'énergie, en joules (J), est connue depuis le collège sous plusieurs formes. Ce cours de Première apprend à calculer **combien** d'énergie une force transfère. Quand un opérateur tire un chariot, quand un vérin pousse une pièce, quand le câble d'un pont roulant soulève une charge, la force déplace son point d'application et transfère de l'énergie au système. Cette énergie s'appelle le **travail** de la force ; elle s'exprime en joules. Le travail n'est pas au programme de Seconde : il est défini en Première, dans la partie consacrée aux aspects énergétiques des phénomènes mécaniques.

Exemple du cours (exercice 2) : un opérateur monte une caisse de 40 kg de 1,5 m, à vitesse constante. D'après le principe d'inertie, sa force compense le poids $P = m \times g = 40 \times 9{,}81 = 392{,}4$ N : elle est verticale, vers le haut, de valeur 392,4 N. Elle transfère à la caisse $392{,}4 \times 1{,}5 = 588{,}6$ J.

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
Exemple du cours (exercice 1) : un opérateur tire un chariot sur un sol horizontal, sur 5,0 m, avec une sangle inclinée de 30° au-dessus de l'horizontale. Sa force vaut 150 N, mais elle tire à la fois **vers l'avant** et **vers le haut**. On peut la remplacer par deux forces qui, ensemble, ont le même effet :

- une force horizontale, dans le sens du déplacement, de valeur ≈ 129,9 N : elle fait avancer le chariot, elle travaille ;
- une force verticale, de valeur 75 N : elle soulage le sol mais ne fait pas avancer le chariot, elle ne travaille pas.

Le travail vaut la part utile multipliée par la longueur du déplacement : $129{,}9 \times 5{,}0 \approx 649{,}5$ J, au lieu de $150 \times 5{,}0 = 750$ J si la sangle tirait à l'horizontale. Les valeurs ≈ 129,9 N et 75 N se calculent à partir de l'angle de 30°, avec le cosinus et le sinus du triangle rectangle vus en mathématiques en 3e ([trigonométrie](../../mathematiques/fil-3-trigonometrie/trigonometrie-triangle.md)) : $150 \times \cos 30° \approx 129{,}9$ N et $150 \times \sin 30° = 75$ N. Ce découpage d'une force en deux parts n'est pas au programme de 3e : il sert en Première pour calculer le travail.
:::

::: niveau Seconde
Un opérateur tire un chariot avec une sangle inclinée d'un angle $\theta$ au-dessus de l'horizontale. On écrit le vecteur force $\vec{F}$ comme la somme de deux vecteurs, ses **composantes** :

- la composante **le long du déplacement**, horizontale : dans le triangle rectangle qu'elle forme avec $\vec{F}$, elle est le côté adjacent à l'angle $\theta$, de valeur $F \cos \theta$ ; elle fait avancer le chariot, elle travaille ;
- la composante **perpendiculaire au déplacement**, verticale : côté opposé à $\theta$, de valeur $F \sin \theta$ ; elle soulage le sol mais ne fait pas avancer le chariot, elle ne travaille pas.

Exemple du cours (exercice 1) : avec $F = 150$ N et $\theta = 30°$, la composante utile vaut $150 \times \cos 30° \approx 129{,}9$ N et la composante perpendiculaire $150 \times \sin 30° = 75$ N. Sur un déplacement de 5,0 m, le travail vaut la composante utile multipliée par la longueur : $129{,}9 \times 5{,}0 \approx 649{,}5$ J, contre 750 J pour une traction horizontale. Ce calcul, composante utile multipliée par la longueur, donne le [produit scalaire](../../mathematiques/fil-2-geometrie-vecteurs/produit-scalaire.md) du vecteur force par le vecteur déplacement $\overrightarrow{AB}$ : cet outil n'est pas au programme de Seconde, il est étudié en mathématiques en Première, en même temps que le travail en physique-chimie.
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

Le vérin qui pousse une pièce a un travail moteur. La réaction d'un sol horizontal, perpendiculaire au déplacement, a un travail nul. Exemple du cours (exercice 3) : une pièce glisse sur 3,0 m le long d'une rampe, et un frottement de 20 N la freine ; le frottement retire à la pièce $20 \times 3{,}0 = 60$ J, son travail vaut −60 J. Cette énergie n'est pas perdue : elle est convertie en énergie thermique, la pièce et la rampe chauffent un peu. Les mots « moteur » et « résistant » ne sont pas au programme de 3e : ils sont employés en Première.
:::

::: niveau Seconde
Le signe du travail dépend de l'angle $\theta$ entre la force et le déplacement, c'est-à-dire du sens de la composante de la force le long du déplacement :

- si $\theta < 90°$, cette composante a le sens du déplacement, la force aide le mouvement : le travail est **moteur**, positif ;
- si $\theta = 90°$, la force est perpendiculaire au déplacement, cette composante est nulle : le travail est **nul** ;
- si $\theta > 90°$, cette composante est de sens opposé au déplacement, la force s'oppose au mouvement : le travail est **résistant**, négatif.

Le vérin qui pousse une pièce a un travail moteur. La réaction normale d'un sol horizontal a un travail nul. Exemple du cours (exercice 3) : une pièce glisse sur une rampe, de $A$ à $B$, sur 3,0 m, freinée par un frottement de 20 N parallèle à la rampe et de sens opposé au mouvement ($\theta = 180°$) ; son travail vaut $-20 \times 3{,}0 = -60$ J : les frottements retirent de l'énergie au système. En Première, ce signe est donné directement par le produit scalaire.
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

## Exercice 1 — Le chariot tiré par une sangle inclinée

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

## Exercice 2 — La caisse montée sur une plate-forme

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

## Exercice 3 — La rampe de chargement (exercice pivot : travail sur une pente)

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
| Travail d'un frottement constant | $W = -f \times AB$ | Exercice 3 |
| Faire un bilan de travaux | somme des travaux de toutes les forces | Exercice 3 |

# Ressources et liens

- [Vidéos : travail d'une force constante, 1ère (YouTube)](https://www.youtube.com/results?search_query=travail+d%27une+force+constante+1%C3%A8re+sp%C3%A9cialit%C3%A9)
- [Vidéos : travail du poids et force conservative (YouTube)](https://www.youtube.com/results?search_query=travail+du+poids+force+conservative+1%C3%A8re)
- [Vidéos : énergie potentielle de pesanteur (YouTube)](https://www.youtube.com/results?search_query=%C3%A9nergie+potentielle+de+pesanteur+1%C3%A8re)
- [Vidéos : produit scalaire et travail (YouTube)](https://www.youtube.com/results?search_query=produit+scalaire+travail+d%27une+force)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
