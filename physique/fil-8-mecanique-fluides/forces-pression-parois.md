---
id: Timmy-PHY-MFL-FPRE-001
titre: Forces de pression sur les parois
niveau: avance
classe: BAC+1
tags: [but-gmp, mécanique des fluides, hydrostatique, force de pression, centre de poussée, paroi plane, paroi courbe, moment quadratique]
ordre: 1
resume: Sur une paroi plane, la pression d'un liquide au repos donne une force F = ρ g h_G S, celle qu'exercerait la pression du centre de gravité G sur toute la surface. Comme la pression croît avec la profondeur, cette force s'applique plus bas que G, au centre de poussée, h_P = h_G + I_G / (h_G S). Sur une paroi courbe, la composante horizontale est la force sur la projection verticale, et la composante verticale le poids du liquide au-dessus.
---

> **Fil rouge 8 (mécanique des fluides)** · **Vient de** : [pression et statique des fluides](../fil-7-fluides/pression-statique-fluides.md) (1ère), [statique du solide](../fil-1-forces-equilibre/statique-solide-liaisons.md) (BUT) · outil maths : [intégrales](../../mathematiques/fil-1-linearite/integrales.md), [moments quadratiques](../../resistance-des-materiaux/fil-2-flexion/moments-quadratiques.md) · **Sert à** : [Bernoulli et le fluide parfait](bernoulli-fluide-parfait.md) (BUT), dimensionner les cuves, trappes, hublots et vannes

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R5.05 « Ingénierie de construction mécanique » (« Notions élémentaires d'hydraulique industrielle »), vue en 3e année ; la force de pression sur une paroi n'y est pas nommée, ce cours la présente en plus

# Ce que la notion représente

**Place dans les programmes.** Dans la voie générale, le programme de physique-chimie de Première (2019) étudie la pression d'un fluide au repos, la force pressante sur une surface plane soumise à une pression $P$, $F = P \times S$, et la loi fondamentale de la statique des fluides, $P_2 - P_1 = \rho \, g \, (z_1 - z_2)$ ; le programme de Terminale ajoute la poussée d'Archimède. En série STI2D, le programme de physique-chimie de Terminale étudie la force pressante, la statique des fluides, les pressions absolue et relative, ainsi que le moment d'une force. Aucun de ces programmes ne calcule la force sur une paroi où la pression varie avec la profondeur, ni son point d'application, le centre de poussée, ni le moment quadratique : ce cours de BAC+1 les établit avec une intégrale, vue en mathématiques de Terminale (spécialité de la voie générale, et en STI2D), et les applique aux cuves de l'atelier.

## La pression croît avec la profondeur

<!-- zone-niveau pression-profondeur : Première → BAC+1 -->
::: niveau Première
En Première générale, la loi fondamentale de la statique des fluides relie les pressions en deux points d'un liquide incompressible au repos : $P_2 - P_1 = \rho \, g \, (z_1 - z_2)$, où $z$ est l'altitude du point. Plaçons le point 1 à la surface de l'eau et le point 2 à la profondeur $h = z_1 - z_2$ : la pression y dépasse celle de la surface de $\rho \, g \, h$. Exemple du cours, un bac de 2 m d'eau, de masse volumique 1 000 kg/m³ : cet excès vaut $1\,000 \times 9{,}81 \times 1 = 9\,810$ Pa, soit 9,81 kPa, à 1 m de profondeur, et $1\,000 \times 9{,}81 \times 2 = 19\,620$ Pa, soit ≈ 19,6 kPa, au fond. Il est proportionnel à la profondeur. Cet excès sur la pression de l'air s'appelle la **pression relative** ; ce cours la note $p = \rho \, g \, h$. Le mot n'est pas au programme de physique-chimie de Première générale : il est employé en Terminale STI2D et dans ce cours de BAC+1.

La pression exerce sur chaque surface une **force pressante** perpendiculaire à cette surface ; en un point du liquide, elle a la même valeur quelle que soit l'orientation de la surface. Sur la paroi verticale du bac, les flèches qui représentent ces forces sont donc horizontales et s'allongent régulièrement vers le bas : elles dessinent un triangle.

Pourquoi ne pas compter l'air ? Il pousse aussi sur la face sèche de la paroi, avec la **pression atmosphérique**, la pression de l'air qui nous entoure, celle qui s'exerce aussi sur la surface de l'eau. Elle vaut ≈ $10^5$ Pa, soit ≈ 1 bar : le bar est une unité de pression employée à l'atelier, avec 1 bar = $10^5$ Pa. Sur une trappe de 0,2 m², la relation $F = P \times S$ donne $10^5 \times 0{,}2 = 20\,000$ N côté sec. Côté mouillé, la pression vaut celle de l'air plus $\rho \, g \, h$ : la part due à l'air donne aussi 20 000 N, en sens opposé. Les deux forces s'annulent ; seul l'excès $\rho \, g \, h$ pousse la paroi : on travaille en pression relative.
:::

::: niveau Terminale
D'après la loi fondamentale de la statique des fluides, vue en Première générale et en Terminale STI2D, la pression dans un liquide incompressible au repos vaut $P = P_0 + \rho \, g \, h$ à la profondeur $h$ sous la surface libre, où $P_0$ est la pression de l'air au-dessus du liquide. Le terme $\rho \, g \, h$ est la **pression relative**, la pression comptée à partir de celle de l'air ; ce cours la note $p = \rho \, g \, h$. Elle est étudiée en Terminale STI2D ; le programme de physique-chimie de Terminale générale ne la nomme pas. Exemple du cours, 2 m d'eau : $p$ vaut 9,81 kPa à 1 m et ≈ 19,6 kPa au fond ; c'est une fonction linéaire de la profondeur.

En un point, la pression a la même valeur dans toutes les directions, et la force pressante qu'elle exerce est perpendiculaire à chaque paroi. Sur une paroi verticale, les flèches de ces forces sont horizontales et s'allongent régulièrement vers le bas : elles dessinent un triangle.

L'air pousse aussi la face sèche avec $P_0$ ≈ 1 bar, soit $10^5$ Pa. Côté mouillé, la part $P_0$ de la pression donne la même force, en sens opposé : sur une trappe de 0,2 m², $10^5 \times 0{,}2 = 20\,000$ N de chaque côté. Ces deux forces s'annulent dans le bilan : on travaille en pression relative.
:::

::: niveau BAC+1
Dans un liquide au repos, la pression relative vaut $p = \rho \, g \, h$ à la profondeur $h$ (cours de [statique des fluides](../fil-7-fluides/pression-statique-fluides.md)). Elle est la même dans toutes les directions et pousse **perpendiculairement** à chaque paroi. Sur une paroi verticale, les flèches de pression s'allongent régulièrement vers le bas : elles dessinent un triangle.

On travaille en pression **relative**. La pression atmosphérique agit aussi sur la face sèche de la paroi : elle s'annule dans le bilan.
:::

![Pression de l'eau sur la paroi verticale d'un bac de 2 m de profondeur : la pression relative vaut 0 à la surface, 9,81 kPa à 1 m et ≈ 19,6 kPa au fond ; elle croît linéairement avec la profondeur, p = ρ g h ; les flèches, perpendiculaires à la paroi, s'allongent vers le bas et forment un triangle](img/prp-profil.svg)

::: facile
Plus on descend dans l'eau, plus la pression est forte.
La pression pousse la paroi bien en face.
En haut, elle pousse peu.
En bas, elle pousse beaucoup.
:::

## La force est le volume du diagramme de pression

<!-- zone-niveau force-triangle : Première → BAC+1 -->
::: niveau Première
En Première générale, la relation $F = P \times S$ donne la force pressante sur une surface plane soumise à une même pression $P$ en tous ses points. Sur une paroi verticale, la pression change avec la profondeur : on ne peut pas l'appliquer d'un seul coup. On découpe alors la paroi en bandes horizontales très minces ; sur chacune, la pression est presque la même, et $F = P \times S$ donne la force de la bande. La force totale est la somme des forces de toutes les bandes.

Exemple du cours : une paroi de 1 m de large retient 2 m d'eau. La pression relative va de 0 Pa en haut à 19 620 Pa au fond, proportionnellement à la profondeur. Pour chaque bande proche du haut, il existe une bande aussi éloignée du fond, et leurs deux pressions ont pour moyenne celle de la mi-hauteur : la somme revient donc à appliquer la pression de mi-hauteur, $1\,000 \times 9{,}81 \times 1 = 9\,810$ Pa, à toute la surface, $2 \times 1 = 2$ m². D'où $F = 9\,810 \times 2 = 19\,620$ N. Sur le dessin, c'est l'aire du triangle de pression, $19\,620 \times 2 / 2 = 19\,620$ N/m, multipliée par la largeur, 1 m. Pour une largeur $b$ et une hauteur d'eau $H$ :

$$F = \frac{\rho \, g \, H}{2} \times H \times b = \frac{\rho \, g \, b \, H^2}{2}$$

Cette somme d'un très grand nombre de très petites forces est une **intégrale** ; elle n'est pas au programme de Première : l'intégrale est étudiée en mathématiques de Terminale.

Le bas de la paroi est plus poussé que le haut : la force totale s'applique plus bas que la mi-hauteur, au tiers de la hauteur en partant du fond, soit $2 / 3 \approx 0{,}67$ m au-dessus du fond, ≈ 1,33 m sous la surface. Ce point se calcule avec les moments des forces, étudiés en Terminale STI2D et employés dans ce cours de BAC+1.
:::

::: niveau Terminale
La force pressante $F = P \times S$, vue en Première générale et en Terminale STI2D, suppose la même pression sur toute la surface. Sur une paroi verticale de largeur $b$, la pression relative $p(h) = \rho \, g \, h$ varie avec la profondeur $h$. On découpe la paroi en bandes horizontales minces : chacune reçoit à peu près sa pression fois son aire, et la force totale est la somme de ces forces. Quand les bandes deviennent infiniment minces, cette somme devient une **intégrale**, étudiée en mathématiques de Terminale : $b$ fois l'aire sous la courbe de $p$, entre la surface et le fond, c'est-à-dire l'aire du triangle de pression fois la largeur. Pour une hauteur d'eau $H$, une primitive de $h \mapsto \rho \, g \, h$ est $h \mapsto \rho \, g \, h^2 / 2$, d'où :

$$F = b \int_0^H \rho \, g \, h \, \mathrm{d}h = \frac{\rho \, g \, H}{2} \times H \times b = \frac{\rho \, g \, b \, H^2}{2}$$

Exemple du cours : 2 m d'eau sur une paroi de 1 m de large donnent $F = 1\,000 \times 9{,}81 \times 1 \times 2^2 / 2 = 19\,620$ N.

La force passe au tiers de la hauteur en partant du fond, soit $2 / 3 \approx 0{,}67$ m au-dessus du fond : le bas, plus poussé, compte davantage. Ce point se calcule avec les moments des forces, au programme de physique-chimie de Terminale STI2D mais pas de Terminale générale ; ce cours de BAC+1 l'établit.
:::

::: niveau BAC+1
Chaque petite surface $\mathrm{d}S$ reçoit la force $p \, \mathrm{d}S$. La force totale est la somme de ces petites forces, une [intégrale](../../mathematiques/fil-1-linearite/integrales.md). Pour une paroi rectangulaire verticale de largeur $b$ et de hauteur mouillée $H$, c'est l'aire du triangle de pression multipliée par la largeur :

$$F = \frac{\rho \, g \, H}{2} \times H \times b = \frac{\rho \, g \, b \, H^2}{2}$$

La force passe par le centre de gravité du triangle, au tiers de la hauteur en partant du fond.
:::

![La force sur une paroi rectangulaire verticale de largeur b = 1 m, avec 2 m d'eau : vue de côté, la pression forme un triangle de 0 à ≈ 19,6 kPa ; la force est l'aire du triangle fois la largeur, F = ρ g H² b / 2 = 19 620 N ; elle passe par le centre de gravité du triangle, à H / 3 ≈ 0,67 m au-dessus du fond, soit ≈ 1,33 m sous la surface](img/prp-prisme.svg)

> **À retenir** : la force croît comme le **carré** de la hauteur. Deux fois plus d'eau, quatre fois plus de force sur la paroi.

::: facile
On additionne toutes les petites poussées sur la paroi.
On obtient une seule grande force.
Elle s'applique au tiers de la hauteur, en partant du fond.
Avec 2 fois plus d'eau, la force est 4 fois plus grande.
:::

## Le centre de poussée est sous le centre de gravité

<!-- zone-niveau centre-poussee : Première → BAC+1 -->
::: niveau Première
Prenons la plaque de l'exemple du cours : 0,6 m de large et 0,8 m de haut, verticale dans l'eau, son bord haut à 0,5 m sous la surface. La pression relative vaut $1\,000 \times 9{,}81 \times 0{,}5 = 4\,905$ Pa en haut et $1\,000 \times 9{,}81 \times 1{,}3 = 12\,753$ Pa en bas : le bas de la plaque est 2,6 fois plus poussé que le haut. Comme la pression croît régulièrement, la force totale vaut, comme pour la paroi du bac, la pression au milieu de la plaque, son centre de gravité $G$, à 0,9 m de profondeur, multipliée par l'aire $0{,}6 \times 0{,}8 = 0{,}48$ m² : $1\,000 \times 9{,}81 \times 0{,}9 \times 0{,}48 \approx 4\,238$ N.

Cette force ne s'applique pourtant pas en $G$. Pensez à une porte : une même force la fait d'autant plus tourner qu'elle pousse loin des gonds. Si la plaque était une trappe tenue en haut par une charnière, les poussées du bas, à la fois plus fortes et plus loin de la charnière, la feraient tourner davantage que celles du haut. La force unique qui produit le même effet doit donc s'appliquer **plus bas** que $G$, en un point $P$ appelé **centre de poussée** : ici à ≈ 0,959 m de profondeur, ≈ 5,9 cm sous $G$. Cet effet de rotation d'une force s'appelle son **moment** ; il n'est pas au programme de physique-chimie de Première générale : il est étudié en Terminale STI2D et sert à placer $P$ dans ce cours de BAC+1.

Plus la plaque est profonde, plus la pression y est presque la même du haut en bas, et plus $P$ se rapproche de $G$ : pour le hublot de 300 mm de diamètre de l'exercice 2, centré à 2 m de profondeur, l'écart n'est que de ≈ 2,81 mm.
:::

::: niveau Terminale
Sur une plaque immergée, le bas est plus poussé que le haut. Pour la plaque de l'exemple du cours, 0,6 m sur 0,8 m, son bord haut à 0,5 m sous la surface, la pression relative va de 4 905 Pa en haut à 12 753 Pa en bas. La pression étant une fonction affine de la profondeur, la force totale vaut la pression du centre de gravité $G$, à 0,9 m, fois l'aire : $F = \rho \, g \, h_G \, S = 1\,000 \times 9{,}81 \times 0{,}9 \times 0{,}48 \approx 4\,238$ N.

Pour l'effet de rotation autour d'une charnière, les forces du bas, plus grandes et plus éloignées d'une charnière placée en haut, comptent davantage : la force unique équivalente s'applique **plus bas** que $G$, en un point $P$ appelé **centre de poussée**, ici à ≈ 0,959 m de profondeur, ≈ 5,9 cm sous $G$. Cet effet se mesure par le **moment** d'une force, au programme de physique-chimie de Terminale STI2D mais pas de Terminale générale ; ce cours de BAC+1 l'utilise pour placer $P$. Plus la plaque est profonde, plus la pression y est uniforme, et plus $P$ se rapproche de $G$ : ≈ 2,81 mm d'écart seulement pour le hublot de l'exercice 2, à 2 m de profondeur.
:::

::: niveau BAC+1
Sur une plaque immergée, le bas est plus poussé que le haut. La force résultante s'applique donc **plus bas** que le centre de gravité $G$ de la plaque, en un point $P$ appelé **centre de poussée**. Plus la plaque est profonde, plus la pression y est uniforme, et plus $P$ se rapproche de $G$.
:::

```mermaid
flowchart TB
    A["Pression<br/>p = ρ g h"] --> B["Force élémentaire<br/>p dS"]
    B --> C["Somme : force<br/>F = ρ g h_G S"]
    B --> D["Somme des moments :<br/>centre de poussée P"]
    C --> E["Vis, charnière<br/>verrou à dimensionner"]
    D --> E
```

::: facile
Le bas de la plaque est poussé plus fort que le haut.
La force s'applique donc un peu plus bas que le milieu.
Ce point s'appelle le centre de poussée.
:::

# Les formules

## La force sur une paroi plane

$$F = \rho \, g \, h_G \, S \qquad h_P = h_G + \frac{I_G}{h_G \, S}$$

$h_G$ est la profondeur du centre de gravité $G$ de la surface mouillée, $S$ son aire, et $I_G$ son [moment quadratique](../../resistance-des-materiaux/fil-2-flexion/moments-quadratiques.md) autour de l'axe horizontal qui passe par $G$ : $b \, h^3 / 12$ pour un rectangle, $\pi R^4 / 4$ pour un disque. La force vaut celle qu'exercerait la pression du point $G$ sur toute la surface, car $\int h \, \mathrm{d}S = h_G \, S$. Le centre de poussée vient du moment, $\int h^2 \, \mathrm{d}S = I_G + h_G^2 \, S$ par le théorème de Huygens.

**Ce que cela représente.**

- **Données.** Une plaque verticale de 0,6 m de large et 0,8 m de haut, dans l'eau, son bord haut à 0,5 m sous la surface.
- **Méthode.** On calcule $h_G$, puis $F$, puis l'écart entre $P$ et $G$.
- **Résultat.** $h_G = 0{,}9$ m ; $F = 1\,000 \times 9{,}81 \times 0{,}9 \times 0{,}48 \approx 4\,238$ N ; $I_G = 0{,}6 \times 0{,}8^3 / 12 = 0{,}0256$ m⁴, d'où $h_P = 0{,}9 + 0{,}0256 / (0{,}9 \times 0{,}48) \approx 0{,}959$ m.
- **Interprétation.** La force s'applique ≈ 5,9 cm sous $G$ : c'est peu sur la force, mais beaucoup sur un moment autour d'une charnière.

![Plaque rectangulaire verticale de 0,6 m de large et 0,8 m de haut, immergée dans l'eau, son bord supérieur à 0,5 m sous la surface : la pression va de ≈ 4,9 kPa en haut à ≈ 12,75 kPa en bas et forme un trapèze ; la force vaut F = ρ g h_G S ≈ 4 238 N avec h_G = 0,9 m ; elle s'applique au centre de poussée P, à ≈ 0,959 m, soit ≈ 5,9 cm sous le centre de gravité G](img/prp-trapeze.svg)

## La paroi inclinée

Sur une paroi inclinée d'un angle $\alpha$ sur l'horizontale, on mesure la position $y$ le long de la paroi, depuis la ligne d'eau. La profondeur vaut $h = y \sin\alpha$ ; la force reste perpendiculaire à la paroi :

$$F = \rho \, g \, h_G \, S \qquad h_G = y_G \sin\alpha \qquad y_P = y_G + \frac{I_G}{y_G \, S}$$

**Ce que cela représente.**

- **Données.** Une paroi inclinée d'angle $\alpha$, une surface mouillée d'aire $S$ et de centre $G$ à la distance $y_G$ de la ligne d'eau.
- **Méthode.** Le calcul de la paroi verticale reste valable en remplaçant les profondeurs par les distances le long de la paroi ; $\sin\alpha$ ne reste que dans la force.
- **Résultat.** Le centre de poussée se place à $y_P$ ; pour un rectangle qui affleure la surface, $y_P$ vaut les deux tiers de sa longueur, quel que soit $\alpha$.
- **Interprétation.** Pour $\alpha = 90°$, on retrouve la paroi verticale.

![Paroi plane inclinée d'un angle α sur l'horizontale : on mesure y le long de la paroi depuis la surface ; le centre de gravité G de la surface mouillée est à y_G, à la profondeur h_G = y_G sin α ; la force F = ρ g h_G S est perpendiculaire à la paroi et s'applique au centre de poussée P, plus bas que G : y_P = y_G + I_G / (y_G S)](img/prp-incline.svg)

## La paroi courbe

Sur une paroi courbe, on calcule les deux composantes séparément :

$$F_H = \rho \, g \, h_G \, S_{\text{projetée}} \qquad F_V = \rho \, g \, V_{\text{au-dessus}}$$

La composante horizontale est la force sur la **projection** de la paroi sur un plan vertical. La composante verticale est le **poids du liquide** situé au-dessus de la paroi, jusqu'à la surface libre.

**Ce que cela représente.**

- **Données.** Une vanne en quart de cylindre, de rayon 1 m et de largeur 1 m, l'eau au-dessus jusqu'au niveau de son axe O.
- **Méthode.** La projection verticale est un rectangle de 1 m sur 1 m, de centre à 0,5 m ; le volume au-dessus est un quart de cylindre.
- **Résultat.** $F_H = 9\,810 \times 0{,}5 \times 1 = 4\,905$ N ; $F_V = 9\,810 \times \pi \times 1^2 / 4 \approx 7\,705$ N ; $F = \sqrt{4\,905^2 + 7\,705^2} \approx 9\,134$ N, à ≈ 57,5° sous l'horizontale.
- **Interprétation.** Chaque force de pression est perpendiculaire à l'arc, donc passe par son centre O : la résultante aussi, et la vanne ne crée aucun moment autour de son axe.

![Vanne en quart de cylindre de rayon R = 1 m et de largeur 1 m, l'eau au-dessus jusqu'au niveau de l'axe O : la composante horizontale vaut la force sur la projection verticale, F_H = ρ g R² / 2 = 4 905 N ; la composante verticale vaut le poids de l'eau au-dessus de la vanne, F_V = ρ g π R² / 4 ≈ 7 705 N ; la résultante, ≈ 9 134 N, passe par l'axe O et fait ≈ 57,5° avec l'horizontale](img/prp-courbe.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\rho$ | masse volumique du liquide, en kg/m³ | huile de trempe : 870 kg/m³ |
| $h_G$ | profondeur du centre de gravité de la surface mouillée, en m | 1,45 m pour la trappe |
| $S$ | aire de la surface mouillée, en m² | 0,2 m² |
| $I_G$ | moment quadratique autour de l'axe horizontal par $G$, en m⁴ | $b h^3 / 12$ |
| $h_P$ | profondeur du centre de poussée, en m | ≈ 1,464 m |
| $F_H$, $F_V$ | composantes sur une paroi courbe, en N | 4 905 N et ≈ 7 705 N |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Statique<br/>des fluides (1ère)"] --> N["Forces sur<br/>les parois (BUT)"]
    T["Statique<br/>du solide (BUT)"] --> N
    I["Intégrales<br/>(maths)"] --> N
    Q["Moments<br/>quadratiques (RDM)"] --> N
    N --> D["Cuves, trappes,<br/>hublots, vannes"]
    click S href "../fil-7-fluides/pression-statique-fluides.md"
    click T href "../fil-1-forces-equilibre/statique-solide-liaisons.md"
    click I href "../../mathematiques/fil-1-linearite/integrales.md"
    click Q href "../../resistance-des-materiaux/fil-2-flexion/moments-quadratiques.md"
```

La [statique des fluides](../fil-7-fluides/pression-statique-fluides.md) donnait la pression totale en un point, $p = p_0 + \rho g h$, dont ce cours ne garde que la part relative $\rho g h$. Ce cours additionne ces pressions sur une surface, avec une [intégrale](../../mathematiques/fil-1-linearite/integrales.md), et retrouve le [moment quadratique](../../resistance-des-materiaux/fil-2-flexion/moments-quadratiques.md) de la résistance des matériaux. La force obtenue entre ensuite dans un bilan de [statique du solide](../fil-1-forces-equilibre/statique-solide-liaisons.md) : on isole la trappe, on écrit les moments autour de la charnière, on trouve l'effort sur le verrou.

Ce cours ouvre le fil 8. Les cours suivants mettent le fluide en mouvement.

# Exemple travaillé

**La paroi d'une cuve de trempe.** La cuve contient 1,5 m d'huile de masse volumique 870 kg/m³ ; sa paroi verticale mesure 1,2 m de large. On cherche la force sur la paroi et son point d'application ; on prend $g = 9{,}81$ N/kg.

**Étape 1, la pression au fond.**

$$p_{\text{fond}} = \rho \, g \, H = 870 \times 9{,}81 \times 1{,}5 \approx 12\,802 \text{ Pa}$$

**Étape 2, la force.** Le centre de gravité de la paroi est à $h_G = 0{,}75$ m, et $S = 1{,}2 \times 1{,}5 = 1{,}8$ m² :

$$F = \rho \, g \, h_G \, S = 870 \times 9{,}81 \times 0{,}75 \times 1{,}8 \approx 11\,522 \text{ N}$$

**Étape 3, le point d'application.** $I_G = 1{,}2 \times 1{,}5^3 / 12 = 0{,}3375$ m⁴ :

$$h_P = 0{,}75 + \frac{0{,}3375}{0{,}75 \times 1{,}8} = 0{,}75 + 0{,}25 = 1 \text{ m}$$

La force s'applique à 1 m sous la surface, soit à 0,5 m du fond : on retrouve le tiers de la hauteur.

![Paroi de la cuve de trempe, 1,2 m de large, 1,5 m d'huile de masse volumique 870 kg/m³ : la pression relative va de 0 à ≈ 12,8 kPa au fond ; la force vaut F = ρ g b H² / 2 ≈ 11 522 N, soit ≈ 11,5 kN ; elle s'applique à H / 3 = 0,5 m au-dessus du fond](img/prp-graphe-ex.svg)

**Sur le schéma.**

- **Le triangle orange.** La pression va de 0 à la surface à ≈ 12,8 kPa au fond.
- **La flèche rouge.** Les ≈ 11,5 kN s'appliquent au tiers de la hauteur.
- **Interprétation.** C'est à peu près le poids d'une voiture de 1,2 t, appuyé surtout sur le bas de la paroi : les raidisseurs d'une cuve se placent en bas.

# Pièges classiques

> **Piège classique** : appliquer la force en $G$. Le centre de poussée est toujours plus profond que $G$. Pour la trappe de l'exercice 6, prendre $G$ au lieu de $P$ donnerait ≈ 1 238 N au verrou au lieu de ≈ 1 309 N : ≈ 5 % de moins, du mauvais côté de la sécurité.

> **Piège n°2** : compter la pression atmosphérique d'un seul côté. Si l'air agit sur la face sèche, la pression atmosphérique s'annule : on travaille en pression relative. Ajouter 1 bar sur la face mouillée de la trappe de 0,2 m² ajouterait à tort 20 kN.

> **Piège n°3** : prendre la profondeur du bord au lieu de celle du centre de gravité. Sur la trappe de l'exercice 6, $h = 1{,}2$ m au lieu de $h_G = 1{,}45$ m sous-estime la force de ≈ 17 %.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le fond et la paroi d'un bac de rinçage

**Difficulté : 1/5**

**Énoncé.** Un bac de rinçage ouvert, de 1,2 m de long et 0,8 m de large, contient 0,6 m d'eau ($\rho = 1\,000$ kg/m³, $g = 9{,}81$ N/kg).

1. Calculer la pression relative de l'eau sur le fond, puis la force sur le fond.
2. Calculer la force de l'eau sur la grande paroi verticale, de 1,2 m de long.
3. À quelle profondeur s'applique cette force ?

**Solution**

1. **Fond.** La pression y est la même partout : $p = 1\,000 \times 9{,}81 \times 0{,}6 = 5\,886$ Pa. La force vaut $F_{\text{fond}} = p \, S = 5\,886 \times 0{,}96 \approx 5\,651$ N.
2. **Paroi.** La pression croît de 0 à 5 886 Pa ; on prend celle du milieu, à $h_G = 0{,}3$ m : $F = 1\,000 \times 9{,}81 \times 0{,}3 \times 0{,}72 \approx 2\,119$ N.
3. **Point d'application.** Pour un rectangle qui affleure la surface, la force passe au tiers de la hauteur en partant du fond, soit à $2H/3 = 0{,}4$ m de profondeur.

::: demonstration

**Données.** $L = 1{,}2$ m ; $\ell = 0{,}8$ m ; $H = 0{,}6$ m ; $\rho = 1\,000$ kg/m³ ; $g = 9{,}81$ N/kg.

**On cherche.** Les forces de l'eau sur le fond et sur la grande paroi, et le point d'application de la seconde.

**Raisonnement.** Démonstration directe : sur une paroi plane, la force vaut la pression du centre de gravité fois l'aire, $F = \rho \, g \, h_G \, S$ ; sur le fond horizontal, $h_G = H$.

**Étape 1, fond.** $p = \rho \, g \, H = 1\,000 \times 9{,}81 \times 0{,}6 = 5\,886$ Pa, sur $S = 1{,}2 \times 0{,}8 = 0{,}96$ m², donc $F_{\text{fond}} \approx 5\,651$ N.

**Étape 2, paroi.** Avec $h_G = H/2$ et $S = L \, H$, on retrouve la formule du cours :

$$F = \rho \, g \, \frac{H}{2} \, L \, H = \frac{\rho \, g \, L \, H^2}{2}$$

Ici, $F = 1\,000 \times 9{,}81 \times 1{,}2 \times 0{,}36 / 2 \approx 2\,119$ N.

**Étape 3, centre de poussée.** $h_P = h_G + I_G / (h_G \, S)$ avec $I_G = L H^3 / 12$, d'où $h_P = H/2 + H/6 = 2H/3 = 0{,}4$ m.

**Conclusion.** Le fond reçoit ≈ 5 651 N et la grande paroi ≈ 2 119 N, appliqués à 0,4 m de profondeur, au tiers de la hauteur en partant du fond.

:::

```python run
WATER_DENSITY = 1000  # kg/m³
GRAVITY = 9.81  # N/kg
TANK_LENGTH = 1.2  # m
TANK_WIDTH = 0.8  # m
WATER_HEIGHT = 0.6  # m


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


bottom_pressure = WATER_DENSITY * GRAVITY * WATER_HEIGHT
bottom_force = bottom_pressure * TANK_LENGTH * TANK_WIDTH
wall_force = WATER_DENSITY * GRAVITY * TANK_LENGTH * WATER_HEIGHT**2 / 2
pressure_centre_depth = 2 * WATER_HEIGHT / 3
print(f"pression au fond : {fr(bottom_pressure)} Pa ; force sur le fond : {fr(bottom_force)} N")
print(f"force sur la paroi : {fr(wall_force)} N, à {fr(pressure_centre_depth, 1)} m de profondeur")
```

![Exercice 1 : bac de rinçage de 0,6 m d'eau ; sur le fond, la pression est uniforme, 5 886 Pa, et la force vaut ≈ 5 651 N ; sur la grande paroi, la pression forme un triangle de 0 à 5 886 Pa et la force, ≈ 2 119 N, s'applique à 0,4 m de profondeur](img/prp-bac-rincage.svg)

**Sur le schéma.**

- **Le rectangle orange.** Sous le fond, la pression est la même partout : 5 886 Pa.
- **Le triangle orange.** Sur la paroi, elle croît de 0 en surface à 5 886 Pa au fond.
- **Interprétation.** La force sur la paroi s'applique au centre de gravité du triangle, à 0,4 m de profondeur, plus bas que le milieu de la paroi.

## Exercice 2 — Le hublot d'une cuve de lavage

**Difficulté : 2/5**

Une cuve de lavage pleine d'eau porte, sur sa paroi verticale, un hublot circulaire de diamètre 300 mm, dont le centre est à 2 m sous la surface. Le hublot est tenu par 6 vis.

1. Calculer la force de l'eau sur le hublot.
2. Calculer l'écart entre le centre de poussée et le centre du hublot.
3. En supposant que les vis se partagent la force également, quelle force reprend chaque vis ?

**Solution**

1. $S = \pi \times 0{,}15^2 \approx 0{,}0707$ m² ; $F = 1\,000 \times 9{,}81 \times 2 \times 0{,}0707 \approx 1\,387$ N.

2. $I_G = \pi R^4 / 4$, donc $h_P - h_G = R^2 / (4 h_G) = 0{,}0225 / 8 \approx 0{,}00281$ m, soit ≈ 2,81 mm.

3. $1\,387 / 6 \approx 231$ N par vis. Le décalage de ≈ 2,81 mm charge un peu plus les vis du bas, mais si peu qu'on le néglige.

::: demonstration

**Données.** $D = 0{,}3$ m, soit $R = 0{,}15$ m ; $h_G = 2$ m ; $\rho = 1\,000$ kg/m³ ; $g = 9{,}81$ N/kg ; 6 vis.

:::: calcul Force sur le hublot
- [3] La force vaut la pression au centre fois l'aire du disque :

  $$F = \rho \, g \, h_G \, \pi R^2$$

- [4] $F = 1\,000 \times 9{,}81 \times 2 \times \pi \times 0{,}15^2 \approx 1\,387$ N.
- [1] L'eau pousse le hublot avec ≈ 1 387 N.

::::

:::: calcul Centre de poussée
- [3] Avec $I_G = \pi R^4 / 4$ et $S = \pi R^2$, l'écart se simplifie :

  $$h_P - h_G = \frac{I_G}{h_G \, S} = \frac{\pi R^4 / 4}{h_G \, \pi R^2} = \frac{R^2}{4 \, h_G}$$

- [4] $h_P - h_G = 0{,}15^2 / (4 \times 2) \approx 0{,}00281$ m.
- [1] Le centre de poussée est ≈ 2,81 mm sous le centre du hublot.

::::

**Conclusion.** Le hublot reçoit ≈ 1 387 N, appliqués ≈ 2,81 mm sous son centre ; chaque vis reprend environ 231 N.

:::

```python run
from math import pi

WATER_DENSITY = 1000  # kg/m³
GRAVITY = 9.81  # N/kg
WINDOW_DIAMETER = 0.3  # m
CENTRE_DEPTH = 2.0  # m, depth of the centre G
SCREW_COUNT = 6
MILLIMETRES_PER_METRE = 1000

radius = WINDOW_DIAMETER / 2
area = pi * radius**2
force = WATER_DENSITY * GRAVITY * CENTRE_DEPTH * area
second_moment = pi * radius**4 / 4
offset = second_moment / (CENTRE_DEPTH * area)
offset_mm = MILLIMETRES_PER_METRE * offset
force_per_screw = force / SCREW_COUNT
print(f"F = {force:.0f} N, écart P-G = {offset_mm:.2f} mm, "
      f"{force_per_screw:.0f} N par vis")
```

![Écart entre le centre de poussée et le centre du hublot de diamètre 300 mm, en fonction de la profondeur du centre : h_P − h_G = R² / (4 h_G) ; 11,25 mm à 0,5 m, ≈ 5,63 mm à 1 m, ≈ 2,81 mm à 2 m, ≈ 1,41 mm à 4 m ; plus le hublot est profond, plus la pression est uniforme et plus P se rapproche de G](img/prp-graphe-ex1.svg)

**Sur le graphe.**

- **La courbe.** L'écart est inversement proportionnel à la profondeur.
- **Le point rouge.** À 2 m, il ne vaut que ≈ 2,81 mm.
- **Interprétation.** Pour une petite surface profonde, on peut appliquer la force au centre ; pour une grande surface près de la surface libre, jamais.

## Exercice 3 — La trappe inclinée d'une goulotte

**Difficulté : 3/5**

Une trappe rectangulaire de 1 m de long et 0,8 m de large ferme le fond incliné d'une goulotte d'eau. Elle fait 60° avec l'horizontale, et son bord haut affleure la surface de l'eau.

1. Calculer la profondeur du centre de gravité de la trappe et la force de l'eau.
2. Où s'applique cette force, mesurée le long de la trappe depuis son bord haut ?

**Solution**

1. $y_G = 0{,}5$ m, $h_G = 0{,}5 \sin 60° \approx 0{,}433$ m ; $S = 0{,}8$ m² ; $F = 1\,000 \times 9{,}81 \times 0{,}433 \times 0{,}8 \approx 3\,398$ N.

2. $I_G = 0{,}8 \times 1^3 / 12 \approx 0{,}0667$ m⁴ ; $y_P = 0{,}5 + 0{,}0667 / (0{,}5 \times 0{,}8) \approx 0{,}667$ m, aux deux tiers de la longueur.

::: demonstration

**Données.** $L = 1$ m ; $b = 0{,}8$ m ; $\alpha = 60°$ ; $\rho = 1\,000$ kg/m³ ; $g = 9{,}81$ N/kg ; bord haut à la surface.

:::: calcul Force sur la trappe
- [3] On repère le centre de gravité le long de la trappe, puis en profondeur :

  $$h_G = y_G \sin\alpha \qquad F = \rho \, g \, h_G \, b \, L$$

- [4] $h_G = 0{,}5 \times 0{,}866 \approx 0{,}433$ m ; $F = 1\,000 \times 9{,}81 \times 0{,}433 \times 0{,}8 \approx 3\,398$ N.
- [1] L'eau pousse la trappe avec ≈ 3 398 N, perpendiculairement à sa surface.

::::

:::: calcul Centre de poussée
- [3] On mesure le long de la trappe, avec $I_G = b L^3 / 12$ :

  $$y_P = y_G + \frac{I_G}{y_G \, S} = \frac{L}{2} + \frac{b L^3 / 12}{(L / 2) \, b L} = \frac{2 L}{3}$$

- [4] $y_P = 0{,}5 + 0{,}0667 / 0{,}4 \approx 0{,}667$ m.
- [1] La force s'applique à ≈ 0,667 m du bord haut.

::::

**Conclusion.** La trappe reçoit ≈ 3 398 N, appliqués aux deux tiers de sa longueur, à ≈ 0,667 m du bord haut.

:::

```python run
from math import radians, sin

WATER_DENSITY = 1000  # kg/m³
GRAVITY = 9.81  # N/kg
HATCH_LENGTH = 1.0  # m, along the slope
HATCH_WIDTH = 0.8  # m
SLOPE_ANGLE = 60  # degrees from the horizontal

y_g = HATCH_LENGTH / 2
h_g = y_g * sin(radians(SLOPE_ANGLE))
area = HATCH_LENGTH * HATCH_WIDTH
force = WATER_DENSITY * GRAVITY * h_g * area
second_moment = HATCH_WIDTH * HATCH_LENGTH**3 / 12
y_p = y_g + second_moment / (y_g * area)
print(f"h_G = {h_g:.3f} m, F = {force:.0f} N, y_P = {y_p:.3f} m")
```

![Trappe rectangulaire de 1 m de long et 0,8 m de large, inclinée à 60° sur l'horizontale, son bord haut affleurant la surface de l'eau : la pression va de 0 à ≈ 8,50 kPa au bord bas, à ≈ 0,866 m de profondeur ; h_G ≈ 0,433 m ; F = ρ g h_G S ≈ 3 398 N, perpendiculaire à la trappe, à y_P ≈ 0,667 m du bord haut, soit aux deux tiers de la longueur](img/prp-graphe-ex2.svg)

**Sur le schéma.**

- **Le triangle bleu.** La pression croît le long de la trappe, de 0 à ≈ 8,50 kPa.
- **La flèche rouge.** La force est perpendiculaire à la trappe et passe aux deux tiers de sa longueur.
- **Interprétation.** L'inclinaison change la force, par $\sin\alpha$, mais pas la position relative du centre de poussée.

## Exercice 4 — Le coin arrondi d'une cuve de dégraissage

**Difficulté : 3/5**

**Énoncé.** Une cuve de dégraissage de 1,5 m de large contient 1,6 m d'eau. Pour faciliter le nettoyage, le coin entre la paroi verticale et le fond est arrondi : c'est un quart de cylindre de rayon $R = 0{,}6$ m, dont l'axe est dans l'eau, à 1,0 m de profondeur. L'eau est donc au-dessus et à l'intérieur de l'arrondi.

1. Calculer la composante horizontale de la force de l'eau sur l'arrondi.
2. Calculer le volume d'eau situé au-dessus de l'arrondi, puis la composante verticale de la force.
3. Calculer la force résultante et son angle avec l'horizontale. Par quel point passe-t-elle ?

**Solution**

1. **Horizontale.** C'est la force sur la projection verticale de l'arrondi, un rectangle de 0,6 m de haut et 1,5 m de large, de centre à $h_G = 1{,}3$ m : $F_H = 1\,000 \times 9{,}81 \times 1{,}3 \times 0{,}9 \approx 11\,478$ N.
2. **Verticale.** Au-dessus de l'arrondi, la section d'eau est un rectangle de $0{,}6 \times 1{,}0$ m² plus un quart de disque : $A = 0{,}6 + \pi \times 0{,}36 / 4 \approx 0{,}8827$ m². Volume : $V \approx 1{,}324$ m³ ; $F_V = 9\,810 \times 1{,}324 \approx 12\,990$ N, vers le bas.
3. **Résultante.** $F = \sqrt{F_H^2 + F_V^2} \approx 17\,334$ N, à ≈ 48,5° sous l'horizontale. Chaque force élémentaire de pression est normale à l'arrondi, donc passe par l'axe du cylindre : la résultante aussi.

::: demonstration

**Données.** $b = 1{,}5$ m ; $H = 1{,}6$ m ; $R = 0{,}6$ m ; axe à $H - R = 1{,}0$ m de profondeur ; $\rho = 1\,000$ kg/m³ ; $g = 9{,}81$ N/kg.

**On cherche.** Les composantes $F_H$ et $F_V$, la résultante et sa direction.

**Raisonnement.** Démonstration directe : on applique les deux règles des parois courbes du cours, puis on compose les deux composantes, perpendiculaires.

**Étape 1, composante horizontale.** La projection verticale est un rectangle $R \times b$, centré à $h_G = H - R/2$ :

$$F_H = \rho \, g \, \left(H - \frac{R}{2}\right) R \, b$$

Ici, $F_H = 1\,000 \times 9{,}81 \times 1{,}3 \times 0{,}6 \times 1{,}5 \approx 11\,478$ N.

**Étape 2, composante verticale.** Elle vaut le poids de l'eau au-dessus de l'arrondi, jusqu'à la surface libre :

$$F_V = \rho \, g \, b \left(R \, (H - R) + \frac{\pi R^2}{4}\right)$$

Ici, la section vaut $0{,}6 + 0{,}2827 \approx 0{,}8827$ m², le volume ≈ 1,324 m³ et $F_V \approx 12\,990$ N.

**Étape 3, résultante.** $F = \sqrt{11\,478^2 + 12\,990^2} \approx 17\,334$ N ; $\tan\alpha = F_V / F_H \approx 1{,}132$, donc $\alpha \approx 48{,}5°$.

**Conclusion.** L'eau pousse l'arrondi avec ≈ 17 334 N, inclinés de ≈ 48,5° sous l'horizontale ; cette force passe par l'axe du quart de cylindre.

:::

```python run
from math import atan2, degrees, hypot, pi

WATER_DENSITY = 1000  # kg/m³
GRAVITY = 9.81  # N/kg
TANK_WIDTH = 1.5  # m
WATER_HEIGHT = 1.6  # m
FILLET_RADIUS = 0.6  # m


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


specific_weight = WATER_DENSITY * GRAVITY
centre_depth = WATER_HEIGHT - FILLET_RADIUS / 2
horizontal = specific_weight * centre_depth * FILLET_RADIUS * TANK_WIDTH
section = FILLET_RADIUS * (WATER_HEIGHT - FILLET_RADIUS) + pi * FILLET_RADIUS**2 / 4
volume = section * TANK_WIDTH
vertical = specific_weight * volume
resultant = hypot(horizontal, vertical)
angle = degrees(atan2(vertical, horizontal))
print(f"F_H = {fr(horizontal)} N ; section {fr(section, 4)} m², volume {fr(volume, 3)} m³")
print(f"F_V = {fr(vertical)} N ; F = {fr(resultant)} N à {fr(angle, 1)}° sous l'horizontale")
```

![Exercice 4 : coin arrondi d'une cuve de dégraissage, quart de cylindre de rayon 0,6 m sous 1,6 m d'eau ; composante horizontale ≈ 11 478 N, sur la projection verticale ; composante verticale ≈ 12 990 N, poids de l'eau au-dessus ; résultante ≈ 17 334 N à ≈ 48,5° sous l'horizontale, qui passe par l'axe de l'arrondi](img/prp-coin-arrondi.svg)

**Sur le schéma.**

- **La zone bleue hachurée.** C'est l'eau au-dessus de l'arrondi : son poids donne $F_V \approx 12\,990$ N.
- **Le trait vertical orange.** C'est la projection verticale de l'arrondi, qui reçoit $F_H \approx 11\,478$ N.
- **Interprétation.** La résultante, ≈ 17 334 N, passe par l'axe du cylindre : les forces de pression, toutes normales à l'arrondi, ne le font pas tourner autour de cet axe.

## Exercice 5 — La porte de visite d'une cuve sous pression

**Difficulté : 4/5**

**Énoncé.** Une cuve fermée contient 1,2 m d'eau. Au-dessus, de l'air comprimé est à une pression relative de 0,3 bar. Une porte de visite rectangulaire, verticale, de 0,5 m de large et 0,6 m de haut, a son bord haut à 0,5 m sous la surface de l'eau. Dehors, l'air est à la pression atmosphérique.

1. Calculer la force de l'eau sur la porte sans l'air comprimé, puis avec.
2. Quelle hauteur d'eau donnerait la même pression que l'air comprimé ? En déduire la profondeur « équivalente » du centre de gravité de la porte.
3. Calculer l'écart entre le centre de poussée et le centre de gravité, avec et sans l'air comprimé. Commenter.

**Solution**

1. **Forces.** $h_G = 0{,}5 + 0{,}3 = 0{,}8$ m et $S = 0{,}3$ m². Sans l'air : $F_0 = 9\,810 \times 0{,}8 \times 0{,}3 \approx 2\,354$ N. Avec : $F = (30\,000 + 9\,810 \times 0{,}8) \times 0{,}3 \approx 11\,354$ N.
2. **Surface libre équivalente.** $h_{\text{éq}} = 30\,000 / 9\,810 \approx 3{,}058$ m. Tout se passe comme si la surface de l'eau était 3,058 m plus haut : $h'_G \approx 3{,}858$ m.
3. **Centre de poussée.** Pour un rectangle, l'écart vaut $h^2 / (12 \, h_G)$. Sans l'air : $0{,}36 / 9{,}6 = 0{,}0375$ m. Avec : $0{,}36 / (12 \times 3{,}858) \approx 0{,}0078$ m. La pression de l'air est uniforme : elle quintuple presque la force mais rapproche le centre de poussée du centre de gravité.

::: demonstration

**Données.** $p_{\text{air}} = 0{,}3$ bar $= 30\,000$ Pa ; $b = 0{,}5$ m ; $h = 0{,}6$ m ; bord haut à 0,5 m ; $\rho \, g = 9\,810$ N/m³.

**On cherche.** La force sur la porte et la position du centre de poussée, avec et sans l'air comprimé.

**Raisonnement.** Démonstration directe : on ajoute la pression uniforme de l'air à la pression de l'eau, puis on la remplace par une hauteur d'eau fictive pour réutiliser les formules du cours.

**Étape 1, force.** La pression au centre de gravité vaut $p_G = p_{\text{air}} + \rho \, g \, h_G$, donc :

$$F = \left(p_{\text{air}} + \rho \, g \, h_G\right) b \, h$$

Ici, $F = (30\,000 + 7\,848) \times 0{,}3 \approx 11\,354$ N, contre $F_0 \approx 2\,354$ N sans l'air.

**Étape 2, hauteur équivalente.** $p_{\text{air}} = \rho \, g \, h_{\text{éq}}$ donne $h_{\text{éq}} = 30\,000 / 9\,810 \approx 3{,}058$ m, d'où $h'_G = h_G + h_{\text{éq}} \approx 3{,}858$ m.

**Étape 3, centre de poussée.** Avec $I_G = b \, h^3 / 12$ et $S = b \, h$ :

$$h_P - h_G = \frac{I_G}{h'_G \, S} = \frac{h^2}{12 \, h'_G}$$

Ici, l'écart vaut ≈ 0,0078 m avec l'air, contre 0,0375 m sans l'air.

**Conclusion.** L'air comprimé porte la force de ≈ 2 354 N à ≈ 11 354 N ; le centre de poussée n'est plus qu'à ≈ 7,8 mm sous le centre de la porte, au lieu de 37,5 mm.

:::

```python run
AIR_PRESSURE = 30_000  # Pa, gauge
WATER_DENSITY = 1000  # kg/m³
GRAVITY = 9.81  # N/kg
DOOR_WIDTH = 0.5  # m
DOOR_HEIGHT = 0.6  # m
TOP_EDGE_DEPTH = 0.5  # m
MILLIMETRES_PER_METRE = 1000


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


specific_weight = WATER_DENSITY * GRAVITY
area = DOOR_WIDTH * DOOR_HEIGHT
centre_depth = TOP_EDGE_DEPTH + DOOR_HEIGHT / 2
force_without_air = specific_weight * centre_depth * area
force_with_air = (AIR_PRESSURE + specific_weight * centre_depth) * area
equivalent_height = AIR_PRESSURE / specific_weight
equivalent_depth = centre_depth + equivalent_height
offset_without_air = DOOR_HEIGHT**2 / (12 * centre_depth)
offset_with_air = DOOR_HEIGHT**2 / (12 * equivalent_depth)
print(f"F sans air : {fr(force_without_air)} N ; F avec air : {fr(force_with_air)} N")
print(f"hauteur équivalente : {fr(equivalent_height, 3)} m ; h'_G = {fr(equivalent_depth, 3)} m")
print(f"écart P-G : {fr(MILLIMETRES_PER_METRE * offset_without_air, 1)} mm sans air, "
      f"{fr(MILLIMETRES_PER_METRE * offset_with_air, 1)} mm avec air")
```

![Exercice 5 : répartition de la pression sur la porte de visite de 0,6 m de haut ; sans air comprimé, trapèze de 4 905 à 10 791 Pa, force ≈ 2 354 N, centre de poussée 37,5 mm sous G ; avec 0,3 bar d'air, on ajoute 30 000 Pa partout, force ≈ 11 354 N, écart ≈ 7,8 mm](img/prp-porte-pression.svg)

**Sur le schéma.**

- **Le trapèze orange.** C'est la pression de l'eau seule, de 4 905 Pa en haut de la porte à 10 791 Pa en bas.
- **La bande bleue.** L'air ajoute 30 000 Pa partout, la même valeur du haut en bas.
- **Interprétation.** Plus la part uniforme de la pression est grande, plus la répartition ressemble à un rectangle et plus la force s'applique près du centre de la porte.

## Exercice 6 — La trappe de vidange de la cuve de trempe

**Difficulté : 4/5**

La cuve de trempe contient 1,7 m d'huile de masse volumique 870 kg/m³. Sa paroi verticale porte une trappe de vidange de 0,4 m de large et 0,5 m de haut, articulée par une charnière sur son bord haut, à 1,2 m sous la surface. Un verrou la tient fermée sur son bord bas. L'atelier dispose de verrous de 1,6 kN et de 2,5 kN, et applique un coefficient de sécurité de 1,5.

![Cuve de trempe de l'atelier : 1,7 m d'huile de masse volumique 870 kg/m³ ; dans la paroi verticale, une trappe de vidange de 0,4 m de large et 0,5 m de haut, articulée par une charnière sur son bord haut, situé à 1,2 m sous la surface ; un verrou la tient fermée sur son bord bas ; verrous disponibles : 1,6 kN ou 2,5 kN](img/prp-montage.svg)

1. Calculer la force de l'huile sur la trappe.
2. Calculer la profondeur du centre de poussée et sa distance à la charnière.
3. Calculer la force sur le verrou et sur la charnière. Quel verrou choisir ?

**Solution**

1. $h_G = 1{,}2 + 0{,}25 = 1{,}45$ m ; $S = 0{,}2$ m² ; $F = 870 \times 9{,}81 \times 1{,}45 \times 0{,}2 \approx 2\,475$ N.

2. $I_G = 0{,}4 \times 0{,}5^3 / 12 \approx 4{,}167 \times 10^{-3}$ m⁴ ; $h_P = 1{,}45 + 4{,}167 \times 10^{-3} / (1{,}45 \times 0{,}2) \approx 1{,}464$ m, soit ≈ 0,264 m sous la charnière.

3. Moments autour de la charnière : $F_{\text{verrou}} \times 0{,}5 \approx 2\,475 \times 0{,}2644$, d'où $F_{\text{verrou}} \approx 1\,309$ N ; la charnière reprend $2\,475 - 1\,309 \approx 1\,166$ N. Avec la sécurité, $1{,}5 \times 1\,308{,}7 \approx 1\,963$ N : le verrou de 1,6 kN est insuffisant, on prend celui de 2,5 kN.

::: demonstration

**Données.** $\rho = 870$ kg/m³ ; $g = 9{,}81$ N/kg ; $b = 0{,}4$ m ; $h = 0{,}5$ m ; bord haut à $h_{\text{haut}} = 1{,}2$ m ; coefficient de sécurité 1,5. On néglige le poids de la trappe et les frottements de la charnière ; le verrou agit sur le bord bas, perpendiculairement à la trappe.

:::: calcul Force de l'huile
- [3] On prend la pression au centre de gravité de la trappe :

  $$h_G = h_{\text{haut}} + \frac{h}{2} \qquad F = \rho \, g \, h_G \, b \, h$$

- [4] $h_G = 1{,}2 + 0{,}25 = 1{,}45$ m ; $F = 870 \times 9{,}81 \times 1{,}45 \times 0{,}2 \approx 2\,475$ N.
- [1] L'huile pousse la trappe avec ≈ 2 475 N.

::::

:::: calcul Centre de poussée
- [3] Le moment quadratique du rectangle donne l'écart sous $G$ :

  $$h_P = h_G + \frac{b \, h^3 / 12}{h_G \, b \, h} = h_G + \frac{h^2}{12 \, h_G}$$

- [4] $h_P = 1{,}45 + 0{,}25 / 17{,}4 \approx 1{,}45 + 0{,}01437 \approx 1{,}4644$ m, soit ≈ 1,464 m ; distance à la charnière : $h_P - h_{\text{haut}} \approx 1{,}4644 - 1{,}2 \approx 0{,}2644$ m.
- [1] La force s'applique ≈ 0,264 m sous la charnière.

::::

:::: calcul Verrou et charnière
- [3] On isole la trappe et on écrit les moments autour de la charnière, puis la somme des forces :

  $$F_{\text{verrou}} = F \, \frac{h_P - h_{\text{haut}}}{h} \qquad F_{\text{charnière}} = F - F_{\text{verrou}}$$

- [4] $F_{\text{verrou}} \approx 2\,475 \times 0{,}2644 / 0{,}5 \approx 1\,309$ N ; $F_{\text{charnière}} \approx 2\,475 - 1\,309 \approx 1\,166$ N ; avec la sécurité, $1{,}5 \times 1\,308{,}7 \approx 1\,963$ N.
- [2] Avec la force appliquée en $G$, on aurait $2\,475 \times 0{,}25 / 0{,}5 \approx 1\,238$ N : l'erreur sous-estime le verrou.
- [1] Il faut un verrou de plus de ≈ 1 963 N : le modèle de 2,5 kN.

::::

**Conclusion.** Le verrou reprend ≈ 1 309 N, ≈ 1 963 N avec la sécurité : le modèle de 1,6 kN ne suffit pas, on monte le verrou de 2,5 kN.

:::

```python run
OIL_DENSITY = 870  # kg/m³
GRAVITY = 9.81  # N/kg
DOOR_WIDTH = 0.4  # m
DOOR_HEIGHT = 0.5  # m
HINGE_DEPTH = 1.2  # m, top edge of the door
SAFETY_FACTOR = 1.5

h_g = HINGE_DEPTH + DOOR_HEIGHT / 2
area = DOOR_WIDTH * DOOR_HEIGHT
force = OIL_DENSITY * GRAVITY * h_g * area
h_p = h_g + DOOR_HEIGHT**2 / (12 * h_g)
lever_arm = h_p - HINGE_DEPTH
latch_force = force * lever_arm / DOOR_HEIGHT
hinge_force = force - latch_force
design_latch_force = SAFETY_FACTOR * latch_force
print(f"F = {force:.0f} N, h_P = {h_p:.3f} m, bras = {lever_arm:.3f} m")
print(f"verrou {latch_force:.0f} N, charnière {hinge_force:.0f} N, "
      f"avec sécurité {design_latch_force:.0f} N")
```

![Trappe isolée : la pression de l'huile va de ≈ 10,24 kPa à la charnière à ≈ 14,51 kPa au verrou et forme un trapèze ; la force F ≈ 2 475 N s'applique à ≈ 0,264 m sous la charnière ; l'équilibre des moments autour de la charnière donne la force du verrou, 2 475 × 0,2644 / 0,5 ≈ 1 309 N ; la charnière reprend ≈ 1 166 N](img/prp-graphe-ex3.svg)

**Sur le schéma.**

- **Le trapèze orange.** La pression va de ≈ 10,24 kPa en haut à ≈ 14,51 kPa en bas.
- **Les trois flèches.** L'huile pousse avec ≈ 2 475 N ; le verrou et la charnière retiennent ≈ 1 309 N et ≈ 1 166 N.
- **Interprétation.** Le centre de poussée est sous le milieu de la trappe : le verrou, en bas, reprend plus de la moitié de la force.

## Exercice 7 — Le clapet de trop-plein du bassin de décantation (exercice pivot : placer l'axe pour qu'il s'ouvre seul)

**Difficulté : 5/5**

**Énoncé.** Le bassin de décantation des eaux de lavage de l'atelier se vide par un clapet rectangulaire vertical, de 1 m de haut et 0,8 m de large, dont le bord bas est au fond du bassin. Le clapet tourne autour d'un axe horizontal placé à la hauteur $a$ au-dessus du fond. Une butée, en aval, retient son bord bas. Tant que le centre de poussée est sous l'axe, l'eau plaque le clapet sur sa butée ; dès qu'il passe au-dessus, le clapet bascule et vide le bassin. Le niveau normal est de 1,2 m ; le bassin déborde à 1,6 m. Le support de l'axe a trois perçages : $a = 0{,}35$ m, 0,40 m ou 0,45 m. On néglige le poids du clapet et les frottements.

![Exercice 7 : bassin de décantation et clapet de trop-plein, de 1 m de haut et 0,8 m de large, articulé sur un axe à la hauteur a au-dessus du fond ; butée en aval sur le bord bas ; niveau normal 1,2 m, débordement à 1,6 m ; perçages possibles de l'axe à 0,35, 0,40 ou 0,45 m](img/prp-clapet.svg)

**Rappel.** [Intégrales](../../mathematiques/fil-1-linearite/integrales.md) : une intégrale additionne une grandeur qui varie ; ici, les petites forces de pression $\rho \, g \, (H - y) \, b \, \mathrm{d}y$ et leurs moments, de $y = 0$ à $y = 1$ m.

**Rappel.** [Fonctions de référence](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) : la fonction inverse $x \mapsto 1/x$ est décroissante sur $]0 \,; +\infty[$ ; son opposée est donc croissante.

1. Pour un niveau $H \geq 1$ m, montrer par intégration que le centre de poussée est à la hauteur $y_P = 0{,}5 - \dfrac{1}{12 \, (H - 0{,}5)}$ au-dessus du fond.
2. Montrer que $y_P$ croît avec $H$ et ne dépasse jamais 0,5 m.
3. Pour chaque perçage, calculer le niveau d'ouverture du clapet.
4. Pour le perçage retenu, calculer la force de l'eau au moment de l'ouverture et la force sur la butée au niveau normal. Conclure.

**Solution**

1. **Centre de poussée.** Force : $F = \int_0^1 \rho \, g \, (H - y) \, b \, \mathrm{d}y = \rho \, g \, b \, (H - 0{,}5)$. Moment par rapport au fond : $M = \int_0^1 \rho \, g \, (H - y) \, y \, b \, \mathrm{d}y = \rho \, g \, b \, (H/2 - 1/3)$. Donc $y_P = M / F = (H/2 - 1/3) / (H - 0{,}5) = 0{,}5 - 1 / (12 \, (H - 0{,}5))$.
2. **Variation.** $H - 0{,}5 > 0$ croît avec $H$, donc son inverse décroît et $y_P$ croît. Le terme retranché reste positif : $y_P < 0{,}5$ m.
3. **Niveaux d'ouverture.** Le clapet s'ouvre quand $y_P = a$, soit $H = 0{,}5 + 1 / (12 \, (0{,}5 - a))$. Pour $a = 0{,}35$ m : $H \approx 1{,}056$ m, sous le niveau normal, le bassin se viderait sans cesse. Pour $a = 0{,}40$ m : $H \approx 1{,}333$ m. Pour $a = 0{,}45$ m : $H \approx 2{,}167$ m, le bassin déborderait avant.
4. **Forces.** À l'ouverture, $F = 9\,810 \times 0{,}8 \times 0{,}8333 \approx 6\,540$ N. Au niveau normal, $F \approx 5\,494$ N, $y_P \approx 0{,}381$ m ; moments autour de l'axe : $F_{\text{butée}} \times 0{,}40 = 5\,494 \times (0{,}40 - 0{,}381)$, d'où $F_{\text{butée}} \approx 262$ N.

**Décision : axe au perçage de 0,40 m ; le clapet s'ouvre seul à ≈ 1,333 m d'eau, entre le niveau normal de 1,2 m et le débordement à 1,6 m.**

::: demonstration

**Données.** Clapet de hauteur 1 m et de largeur $b = 0{,}8$ m, bord bas au fond ; niveau $H \geq 1$ m ; $\rho \, g = 9\,810$ N/m³ ; axe à la hauteur $a$.

**On cherche.** La hauteur $y_P$ du centre de poussée, le niveau d'ouverture pour chaque perçage et les forces sur le clapet.

**Raisonnement.** Démonstration directe : on découpe le clapet en bandes horizontales de hauteur $\mathrm{d}y$, à la profondeur $H - y$ ; on intègre les forces et leurs moments, puis on écrit l'équilibre des moments autour de l'axe.

**Étape 1, force et moment.** On intègre de $y = 0$ à $y = 1$ :

$$F = \rho \, g \, b \int_0^1 (H - y) \, \mathrm{d}y = \rho \, g \, b \left(H - \frac{1}{2}\right)$$

Le moment par rapport au fond s'obtient de la même façon :

$$M = \rho \, g \, b \int_0^1 (H - y) \, y \, \mathrm{d}y = \rho \, g \, b \left(\frac{H}{2} - \frac{1}{3}\right)$$

**Étape 2, hauteur du centre de poussée.** On divise le moment par la force, puis on simplifie :

$$y_P = \frac{M}{F} = \frac{H/2 - 1/3}{H - 1/2} = \frac{1}{2} - \frac{1}{12 \, (H - 1/2)}$$

Cette expression retrouve celle du cours : $h_P - h_G = 1 / (12 \, h_G)$ avec $h_G = H - 0{,}5$.

**Étape 3, sens de variation.** Pour $H \geq 1$, $H - 0{,}5$ est positif et croît ; la fonction inverse étant décroissante, $1/(12 \, (H - 0{,}5))$ décroît, donc $y_P$ croît, en restant sous 0,5 m.

**Étape 4, ouverture.** $y_P = a$ donne $H = 0{,}5 + 1 / (12 \, (0{,}5 - a))$ : ≈ 1,056 m, ≈ 1,333 m et ≈ 2,167 m pour les trois perçages. Seul $a = 0{,}40$ m donne un niveau entre 1,2 m et 1,6 m.

**Étape 5, forces.** À $H \approx 1{,}333$ m, $F = 9\,810 \times 0{,}8 \times 0{,}8333 \approx 6\,540$ N. À $H = 1{,}2$ m, $F \approx 5\,494$ N et $y_P \approx 0{,}381$ m ; la butée, à 0,40 m sous l'axe, équilibre le moment : $F_{\text{butée}} = F \, (a - y_P) / a \approx 262$ N.

**Conclusion.** Avec l'axe à 0,40 m, le clapet reste fermé au niveau normal, plaqué sur sa butée par ≈ 262 N, et bascule seul à ≈ 1,333 m d'eau, sous ≈ 6 540 N, avant le débordement.

:::

```python run
GATE_HEIGHT = 1.0  # m
GATE_WIDTH = 0.8  # m
SPECIFIC_WEIGHT = 9810  # N/m³, water
NORMAL_LEVEL = 1.2  # m
OVERFLOW_LEVEL = 1.6  # m
HOLE_HEIGHTS = (0.35, 0.40, 0.45)  # m above the bottom
STRIP_COUNT = 100_000


def fr(value, digits=3):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def pressure_centre_height(level):
    """Height of the centre of pressure, by a sum of thin strips."""
    step = GATE_HEIGHT / STRIP_COUNT
    force = moment = 0.0
    for index in range(STRIP_COUNT):
        y = (index + 0.5) * step
        strip_force = SPECIFIC_WEIGHT * (level - y) * GATE_WIDTH * step
        force += strip_force
        moment += strip_force * y
    return force, moment / force


def opening_level(axis_height):
    return GATE_HEIGHT / 2 + GATE_HEIGHT**2 / (12 * (GATE_HEIGHT / 2 - axis_height))


for axis in HOLE_HEIGHTS:
    level = opening_level(axis)
    fits = NORMAL_LEVEL < level < OVERFLOW_LEVEL
    print(f"axe à {fr(axis, 2)} m : ouverture à {fr(level)} m -> {'convient' if fits else 'ne convient pas'}")

chosen_axis = 0.40
opening_force, check_height = pressure_centre_height(opening_level(chosen_axis))
normal_force, normal_height = pressure_centre_height(NORMAL_LEVEL)
stop_force = normal_force * (chosen_axis - normal_height) / chosen_axis
print(f"à l'ouverture : F = {fr(opening_force, 0)} N, y_P = {fr(check_height)} m")
print(f"niveau normal : F = {fr(normal_force, 0)} N, y_P = {fr(normal_height)} m, butée {fr(stop_force, 0)} N")
```

![Exercice 7 : hauteur du centre de poussée du clapet en fonction du niveau d'eau, y_P = 0,5 − 1 / (12 (H − 0,5)) ; la courbe croît vers 0,5 m ; elle coupe l'axe à 0,35 m vers ≈ 1,056 m, l'axe à 0,40 m vers ≈ 1,333 m et l'axe à 0,45 m vers ≈ 2,167 m ; seul le perçage de 0,40 m s'ouvre entre le niveau normal, 1,2 m, et le débordement, 1,6 m](img/prp-clapet-graphe.svg)

**Sur le graphe.**

- **La courbe bleue.** Le centre de poussée monte avec le niveau et s'approche de 0,5 m sans l'atteindre.
- **Les trois droites horizontales.** Ce sont les trois perçages ; le clapet s'ouvre là où la courbe les coupe.
- **La bande verte.** C'est la plage admise, de 1,2 m à 1,6 m : seule la droite de 0,40 m y coupe la courbe, à ≈ 1,333 m.
- **Interprétation.** Le clapet est un capteur de niveau sans électricité : la seule position de l'axe règle le niveau d'ouverture.

# Ce qu'il faut retenir

- Sur une paroi plane, la force vaut la pression du centre de gravité fois l'aire.
  - $\boldsymbol{F = \rho \, g \, h_G \, S}$
- Elle s'applique au centre de poussée, plus bas que le centre de gravité.
  - $\boldsymbol{h_P = h_G + \dfrac{I_G}{h_G \, S}}$
- Sur une paroi rectangulaire verticale qui affleure la surface, la force passe au tiers de la hauteur.
  - $\boldsymbol{F = \dfrac{\rho \, g \, b \, H^2}{2}}$
- Sur une paroi courbe, on calcule les deux composantes.
  - $\boldsymbol{F_H = \rho \, g \, h_G \, S_{\text{projetée}}}$
  - $\boldsymbol{F_V = \rho \, g \, V_{\text{au-dessus}}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Force sur une paroi de cuve | $F = \rho g b H^2 / 2$, au tiers de la hauteur | Exemple travaillé |
| Force sur un fond horizontal | $F = \rho g H S$, pression uniforme | Exercice 1 |
| Force sur un hublot ou une plaque | $F = \rho g h_G S$ | Exercice 2 |
| Placer la force | $h_P = h_G + I_G / (h_G S)$ | Exercice 6 |
| Paroi inclinée | $h_G = y_G \sin\alpha$, $y_P = y_G + I_G / (y_G S)$ | Exercice 3 |
| Dimensionner un verrou | moments autour de la charnière | Exercice 6 |
| Paroi courbe | $F_H$ sur la projection, $F_V$ = poids au-dessus | Exercice 4 |
| Cuve fermée sous pression de gaz | $p_G = p_{\text{gaz}} + \rho g h_G$, hauteur équivalente $p_{\text{gaz}} / (\rho g)$ | Exercice 5 |
| Régler un clapet qui s'ouvre seul | $y_P = M / F$ par intégration, clapet ouvert quand $y_P$ passe l'axe | Exercice 7 |

# Ressources et liens

- [Vidéos : force de pression sur une paroi plane, centre de poussée (YouTube)](https://www.youtube.com/results?search_query=force+de+pression+paroi+plane+centre+de+pouss%C3%A9e)
- [Vidéos : force hydrostatique sur une surface courbe (YouTube)](https://www.youtube.com/results?search_query=force+hydrostatique+surface+courbe+vanne)
- [Vidéos : hydrostatique, exercices corrigés de mécanique des fluides (YouTube)](https://www.youtube.com/results?search_query=hydrostatique+exercice+corrig%C3%A9+m%C3%A9canique+des+fluides)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
