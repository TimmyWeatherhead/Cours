---
id: Timmy-PHY-MFL-FPRE-001
titre: Forces de pression sur les parois
niveau: avance
classe: BAC+1
filiere: [BUT]
tags: [but-gmp, mécanique des fluides, hydrostatique, force de pression, centre de poussée, paroi plane, paroi courbe, moment quadratique]
metiers: [Conception mécanique et calcul, Maintenance]
ordre: 1
resume: Sur une paroi plane, la pression d'un liquide au repos donne une force F = ρ g h_G S, celle qu'exercerait la pression du centre de gravité G sur toute la surface. Comme la pression croît avec la profondeur, cette force s'applique plus bas que G, au centre de poussée, h_P = h_G + I_G / (h_G S). Sur une paroi courbe, la composante horizontale est la force sur la projection verticale, et la composante verticale le poids du liquide au-dessus.
---

> **Fil rouge 8 (mécanique des fluides)** · **Vient de** : [pression et statique des fluides](../fil-7-fluides/pression-statique-fluides.md) (1ère), [statique du solide](../fil-1-forces-equilibre/statique-solide-liaisons.md) (BUT) · outils mathématiques : [intégrales](../../mathematiques/fil-1-linearite/integrales.md), [moments quadratiques](../../resistance-des-materiaux/fil-2-flexion/moments-quadratiques.md) · **Sert à** : [Bernoulli et le fluide parfait](bernoulli-fluide-parfait.md) (BUT), dimensionner les cuves, trappes, hublots et vannes

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R5.05 « Ingénierie de construction mécanique » (« Notions élémentaires d'hydraulique industrielle »), vue en 3e année ; la force de pression sur une paroi n'y est pas nommée, ce cours la présente en plus

**À la fin de ce cours, vous saurez :**

- calculer la force d'un liquide au repos sur une paroi plane, verticale ou inclinée (exercices 1, 2 et 3) ;
- placer cette force au centre de poussée (exercices 2, 3, 5 et 7) ;
- calculer la force sur une paroi courbe (exercice 4) ;
- tenir compte d'un gaz sous pression au-dessus du liquide (exercice 5) ;
- choisir un verrou ou régler un clapet (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

Une trappe de vidange fuit souvent par le bas, et les cuves sont renforcées près du fond. La raison est la même : l'eau pousse plus fort en bas qu'en haut.

**Place dans les programmes.** Le lycée calcule la force $F = P \times S$ quand la pression est la même partout. Ici, la pression change avec la profondeur : il faut une intégrale, vue en mathématiques de Terminale.

**Le fluide de ce cours est au repos.** Un liquide immobile ne frotte pas sur la paroi : les résultats valent pour un fluide parfait comme pour un fluide réel.

## La pression croît avec la profondeur

<!-- zone-niveau pression-profondeur : Première → BAC+1 -->
::: niveau Première
La loi de la statique des fluides relie les pressions en deux points d'un liquide au repos : $P_2 - P_1 = \rho \, g \, (z_1 - z_2)$. Plaçons le point 1 à la surface et le point 2 à la profondeur $h$ : la pression y dépasse celle de l'air de $\rho \, g \, h$.

Cet excès s'appelle la **pression relative**, notée $p = \rho \, g \, h$. Dans l'eau, il vaut 9 810 Pa à 1 m et 19 620 Pa à 2 m : il est proportionnel à la profondeur.

La force pressante est perpendiculaire à la paroi. Sur la paroi verticale d'un bac, les flèches sont donc horizontales et s'allongent vers le bas : elles dessinent un triangle.

L'air pousse aussi la face sèche de la paroi, avec la même pression que sur l'eau. Ces deux effets s'annulent : seul l'excès $\rho \, g \, h$ compte.
:::

::: niveau Terminale
Dans un liquide au repos, la pression à la profondeur $h$ vaut $P = P_0 + \rho \, g \, h$, où $P_0$ est la pression de l'air au-dessus. Le terme $p = \rho \, g \, h$ est la **pression relative** : c'est une fonction linéaire de la profondeur.

En un point, la pression a la même valeur dans toutes les directions, et la force pressante est perpendiculaire à chaque paroi. Sur une paroi verticale, les flèches dessinent un triangle.

L'air pousse aussi la face sèche avec $P_0$. Cette force annule la part de $P_0$ côté mouillé : on travaille en pression relative.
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
La relation $F = P \times S$ demande une pression identique partout. Sur une paroi verticale, on découpe donc la surface en bandes horizontales très minces : sur chacune, la pression est presque la même. La force totale est la somme des forces des bandes.

Prenons une paroi de 1 m de large et 2 m d'eau. À chaque bande proche du haut correspond une bande aussi proche du fond. La moyenne de leurs deux pressions est celle de la mi-hauteur, 9 810 Pa. La force vaut donc $9\,810 \times 2 = 19\,620$ N.

Le bas est plus poussé que le haut. La force totale s'applique donc plus bas que la mi-hauteur : au tiers de la hauteur en partant du fond.
:::

::: niveau Terminale
La pression relative $p(h) = \rho \, g \, h$ varie avec la profondeur. On découpe la paroi en bandes horizontales minces : chacune reçoit à peu près sa pression fois son aire.

Quand les bandes deviennent infiniment minces, la somme devient une **intégrale**. Pour une largeur $b$ et une hauteur d'eau $H$ :

$$F = b \int_0^H \rho \, g \, h \, \mathrm{d}h = \frac{\rho \, g \, b \, H^2}{2}$$

C'est l'aire du triangle de pression multipliée par la largeur. La force passe au tiers de la hauteur en partant du fond, car le bas, plus poussé, compte davantage.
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
Une plaque de 0,8 m de haut est plongée dans l'eau, son bord haut à 0,5 m sous la surface. La pression relative vaut 4 905 Pa en haut et 12 753 Pa en bas : le bas est 2,6 fois plus poussé.

Imaginez que cette plaque soit une porte, tenue en haut par une charnière. Les poussées du bas sont plus fortes, et aussi plus loin de la charnière. Elles font donc tourner la porte davantage que celles du haut.

La force unique qui produit le même effet s'applique **plus bas** que le centre de gravité $G$, en un point $P$ appelé **centre de poussée**. Plus la plaque est profonde, plus la pression y est uniforme, et plus $P$ se rapproche de $G$.
:::

::: niveau Terminale
Sur une plaque immergée, la pression est une fonction affine de la profondeur : la force totale vaut la pression au centre de gravité $G$, multipliée par l'aire.

L'effet de rotation autour d'une charnière se mesure par le **moment** : la force multipliée par sa distance à l'axe. Les forces du bas, plus grandes, comptent davantage. La force unique équivalente s'applique donc **plus bas** que $G$, au **centre de poussée** $P$.

Plus la plaque est profonde, plus la pression y est uniforme, et plus $P$ se rapproche de $G$.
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

Sur une paroi plane verticale, la force est celle qu'exercerait la pression du centre de gravité $G$ sur toute la surface :

$$F = \rho \, g \, h_G \, S$$

Elle s'applique au centre de poussée $P$, à la profondeur :

$$h_P = h_G + \frac{I_G}{h_G \, S}$$

- $\rho$ est la masse volumique du liquide, en kg/m³, et $g$ l'intensité de la pesanteur, en N/kg ;
- $h_G$ est la profondeur du centre de gravité de la surface mouillée, en m ;
- $S$ est l'aire mouillée, en m² ;
- $I_G$ est le [moment quadratique](../../resistance-des-materiaux/fil-2-flexion/moments-quadratiques.md) autour de l'axe horizontal qui passe par $G$, en m⁴ : $b \, h^3 / 12$ pour un rectangle, $\pi R^4 / 4$ pour un disque.

Par exemple, une plaque de 1 m² centrée à 2 m dans l'eau reçoit $1\,000 \times 9{,}81 \times 2 \times 1 = 19\,620$ N.

**Ce que cela représente.**

- **Données.** Une plaque verticale de 0,6 m de large et 0,8 m de haut, dans l'eau, son bord haut à 0,5 m sous la surface.
- **Méthode.** On calcule $h_G$, puis $F = \rho \, g \, h_G \, S$, puis l'écart $h_P - h_G = I_G / (h_G \, S)$.
- **Résultat.** $h_G = 0{,}9$ m et $F = 9\,810 \times 0{,}9 \times 0{,}48 \approx 4\,238$ N. Avec $I_G = 0{,}6 \times 0{,}8^3 / 12 = 0{,}0256$ m⁴, $h_P \approx 0{,}959$ m.
- **Interprétation.** La force s'applique 5,9 cm sous $G$ : c'est peu, mais cela compte pour un moment autour d'une charnière.

![Plaque rectangulaire verticale de 0,6 m de large et 0,8 m de haut, immergée dans l'eau, son bord supérieur à 0,5 m sous la surface : la pression va de ≈ 4,9 kPa en haut à ≈ 12,75 kPa en bas et forme un trapèze ; la force vaut F = ρ g h_G S ≈ 4 238 N avec h_G = 0,9 m ; elle s'applique au centre de poussée P, à ≈ 0,959 m, soit ≈ 5,9 cm sous le centre de gravité G](img/prp-trapeze.svg)

::: demonstration Force et centre de poussée sur une paroi plane verticale

**Données.** Une surface plane verticale d'aire $S$ est mouillée par un liquide au repos. À la profondeur $h$, la pression relative vaut $\rho \, g \, h$. Par définition du centre de gravité, $\int_S h \, \mathrm{d}S = h_G \, S$.

**On cherche.** La force $F$, puis la profondeur $h_P$ où elle s'applique.

**Raisonnement.** Démonstration directe : on additionne les petites forces, puis leurs moments par rapport à la ligne de surface de l'eau.

:::: calcul Force
- [3] Chaque petite surface reçoit $p \, \mathrm{d}S$. Les petites forces sont parallèles, on les additionne :

  $$F = \int_S \rho \, g \, h \, \mathrm{d}S$$

- [4] Le produit $\rho \, g$ ne dépend pas de $h$, il sort de l'intégrale :

  $$F = \rho \, g \int_S h \, \mathrm{d}S$$

- [1] On reconnaît la définition du centre de gravité :

  $$F = \rho \, g \, h_G \, S$$

::::

:::: calcul Centre de poussée
- [3] La force unique $F$, placée à la profondeur $h_P$, a le même moment que toutes les petites forces :

  $$F \, h_P = \int_S \rho \, g \, h \times h \, \mathrm{d}S = \rho \, g \int_S h^2 \, \mathrm{d}S$$

- [4] L'intégrale de $h^2$ est le moment quadratique autour de la ligne de surface. Le théorème de Huygens le ramène à $G$ :

  $$\int_S h^2 \, \mathrm{d}S = I_G + h_G^2 \, S$$

- [4] On remplace, puis on divise par $F = \rho \, g \, h_G \, S$ :

  $$h_P = \frac{\rho \, g \, (I_G + h_G^2 \, S)}{\rho \, g \, h_G \, S}$$

- [1] On simplifie par $\rho \, g$, puis on sépare la fraction :

  $$h_P = h_G + \frac{I_G}{h_G \, S}$$

::::

**Conclusion.** La force, en newtons, vaut $\rho \, g \, h_G \, S$. Le quotient $I_G / (h_G \, S)$, en mètres, est positif : $P$ est toujours plus profond que $G$.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 3 « Statique des fluides », École polytechnique fédérale de Lausanne, « Calcul des forces en pratique » et « Exemple du barrage », pour la méthode](https://lhe.epfl.ch/cours/bachelor/slides/chapitre3.pdf)

:::

## La paroi inclinée

La paroi fait un angle $\alpha$ avec l'horizontale. On mesure la position $y$ **le long de la paroi**, depuis la ligne de surface. La profondeur vaut alors $h = y \sin\alpha$, et la force garde la même forme :

$$F = \rho \, g \, h_G \, S \qquad h_G = y_G \sin\alpha$$

Elle reste perpendiculaire à la paroi et s'applique à la position :

$$y_P = y_G + \frac{I_G}{y_G \, S}$$

- $y_G$ et $y_P$ sont des distances le long de la paroi, en m ;
- $h_G$ est une profondeur, mesurée à la verticale, en m.

Par exemple, à 30° de l'horizontale, un point situé à 2 m le long de la paroi n'est qu'à $2 \times \sin 30° = 1$ m de profondeur.

**Ce que cela représente.**

- **Données.** Un rectangle de longueur $L$ et de largeur $b$, incliné, dont le bord haut affleure la surface.
- **Méthode.** Ici $y_G = L / 2$, $S = b \, L$ et $I_G = b \, L^3 / 12$.
- **Résultat.** $y_P = L / 2 + L / 6 = 2 L / 3$ : la force passe aux deux tiers de la longueur.
- **Interprétation.** L'angle change la force, mais pas la position de $P$ le long de la paroi. Pour $\alpha = 90°$, on retrouve la paroi verticale.

![Paroi plane inclinée d'un angle α sur l'horizontale : on mesure y le long de la paroi depuis la surface ; le centre de gravité G de la surface mouillée est à y_G, à la profondeur h_G = y_G sin α ; la force F = ρ g h_G S est perpendiculaire à la paroi et s'applique au centre de poussée P, plus bas que G : y_P = y_G + I_G / (y_G S)](img/prp-incline.svg)

::: demonstration Force et centre de poussée sur une paroi inclinée

**Données.** La paroi fait l'angle $\alpha$ avec l'horizontale, avec $\sin\alpha$ non nul. Un point à la distance $y$ de la ligne de surface est à la profondeur $h = y \sin\alpha$.

**On cherche.** La force $F$ et la position $y_P$ de son point d'application.

**Raisonnement.** Démonstration directe : on reprend le calcul de la paroi verticale avec la variable $y$.

:::: calcul Paroi inclinée
- [3] On additionne les petites forces, toutes perpendiculaires à la paroi :

  $$F = \int_S \rho \, g \, y \sin\alpha \, \mathrm{d}S = \rho \, g \sin\alpha \times y_G \, S$$

- [4] Comme $y_G \sin\alpha = h_G$, la force s'écrit :

  $$F = \rho \, g \, h_G \, S$$

- [3] On écrit l'égalité des moments autour de la ligne de surface. Le bras de levier est $y$ :

  $$F \, y_P = \rho \, g \sin\alpha \int_S y^2 \, \mathrm{d}S = \rho \, g \sin\alpha \, (I_G + y_G^2 \, S)$$

- [1] On divise par $F = \rho \, g \sin\alpha \, y_G \, S$. Le facteur $\rho \, g \sin\alpha$ se simplifie :

  $$y_P = y_G + \frac{I_G}{y_G \, S}$$

::::

**Conclusion.** L'angle disparaît de $y_P$, en mètres : il n'agit que sur la force.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 3 « Statique des fluides », École polytechnique fédérale de Lausanne, « Calcul des forces en pratique », pour la méthode](https://lhe.epfl.ch/cours/bachelor/slides/chapitre3.pdf)

:::

## La paroi courbe

Sur une paroi courbe, les petites forces n'ont pas toutes la même direction. On calcule donc deux composantes. La composante horizontale est la force sur la **projection** de la paroi sur un plan vertical :

$$F_H = \rho \, g \, h_G \, S_{\text{projetée}}$$

Quand le liquide est au-dessus de la paroi, la composante verticale est le **poids du liquide** situé entre elle et la surface libre :

$$F_V = \rho \, g \, V_{\text{au-dessus}}$$

- $h_G$ est ici la profondeur du centre de gravité de la **projection**, en m ;
- $S_{\text{projetée}}$ est l'aire de cette projection, en m² ;
- $V_{\text{au-dessus}}$ est le volume de liquide au-dessus de la paroi, en m³.

Par exemple, si 0,1 m³ d'eau se trouve au-dessus d'une paroi, $F_V = 9\,810 \times 0{,}1 = 981$ N.

**Ce que cela représente.**

- **Données.** Une vanne en quart de cylindre, de rayon $R = 1$ m et de largeur $b = 1$ m. L'eau est au-dessus, jusqu'au niveau de son axe O.
- **Méthode.** La projection est un rectangle centré à $h_G = R / 2$. Le volume au-dessus vaut $V = \pi R^2 b / 4$.
- **Résultat.** $F_H = 9\,810 \times 0{,}5 \times 1 = 4\,905$ N et $F_V = 9\,810 \times \pi / 4 \approx 7\,705$ N. La force totale vaut $\sqrt{F_H^2 + F_V^2} \approx 9\,134$ N, à 57,5° sous l'horizontale.
- **Interprétation.** Chaque petite force est perpendiculaire à l'arc, donc dirigée selon un rayon. La résultante passe par l'axe O : elle ne fait pas tourner la vanne.

![Vanne en quart de cylindre de rayon R = 1 m et de largeur 1 m, l'eau au-dessus jusqu'au niveau de l'axe O : la composante horizontale vaut la force sur la projection verticale, F_H = ρ g R² / 2 = 4 905 N ; la composante verticale vaut le poids de l'eau au-dessus de la vanne, F_V = ρ g π R² / 4 ≈ 7 705 N ; la résultante, ≈ 9 134 N, passe par l'axe O et fait ≈ 57,5° avec l'horizontale](img/prp-courbe.svg)

::: demonstration Les deux composantes sur une paroi courbe

**Données.** Une paroi courbe a une génératrice horizontale, et le liquide est au-dessus. Une petite surface $\mathrm{d}S$, à la profondeur $h$, a une normale inclinée d'un angle $\theta$ sur l'horizontale.

**On cherche.** Les composantes $F_H$ et $F_V$ de la force de pression.

**Raisonnement.** Démonstration directe : on projette chaque petite force $p \, \mathrm{d}S$ sur l'horizontale et sur la verticale, puis on additionne.

:::: calcul Composante horizontale
- [3] On additionne les projections des petites forces sur l'horizontale :

  $$F_H = \int_S \rho \, g \, h \cos\theta \, \mathrm{d}S$$

- [4] Le produit $\cos\theta \, \mathrm{d}S$ est l'aire $\mathrm{d}S'$ de la petite surface projetée sur un plan vertical :

  $$F_H = \int_{S_{\text{projetée}}} \rho \, g \, h \, \mathrm{d}S'$$

- [1] C'est la force sur une paroi plane verticale, déjà calculée :

  $$F_H = \rho \, g \, h_G \, S_{\text{projetée}}$$

::::

:::: calcul Composante verticale
- [3] On additionne les projections des petites forces sur la verticale :

  $$F_V = \int_S \rho \, g \, h \sin\theta \, \mathrm{d}S$$

- [4] Le produit $\sin\theta \, \mathrm{d}S$ est l'aire projetée sur un plan horizontal. Multipliée par $h$, elle donne le volume $\mathrm{d}V$ de la colonne de liquide au-dessus :

  $$F_V = \rho \, g \int \mathrm{d}V$$

- [1] La somme de toutes les colonnes est le volume au-dessus de la paroi :

  $$F_V = \rho \, g \, V_{\text{au-dessus}}$$

::::

**Conclusion.** On obtient $F_H = \rho \, g \, h_G \, S_{\text{projetée}}$ et $F_V = \rho \, g \, V_{\text{au-dessus}}$, en newtons.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 3 « Statique des fluides », École polytechnique fédérale de Lausanne, « Calcul des forces en pratique », pour l'intégrale de départ](https://lhe.epfl.ch/cours/bachelor/slides/chapitre3.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\rho$ | masse volumique du liquide, en kg/m³ | huile de trempe : 870 kg/m³ |
| $h_G$ | profondeur du centre de gravité de la surface mouillée, en m | 1,45 m pour la trappe de l'exercice 6 |
| $S$ | aire de la surface mouillée, en m² | 0,2 m² |
| $I_G$ | moment quadratique autour de l'axe horizontal par $G$, en m⁴ | $b h^3 / 12$ |
| $h_P$ | profondeur du centre de poussée, en m | environ 1,464 m |
| $y_G$, $y_P$ | mêmes points, mesurés le long d'une paroi inclinée, en m | 0,5 m et 0,667 m pour l'exercice 3 |
| $F_H$, $F_V$ | composantes sur une paroi courbe, en N | 4 905 N et environ 7 705 N |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    S["Statique<br/>des fluides (1ère)"] --> N["Forces sur<br/>les parois (BUT)"]
    T["Statique<br/>du solide (BUT)"] --> N
    I["Intégrales<br/>(mathématiques)"] --> N
    Q["Moments<br/>quadratiques (RDM)"] --> N
    N --> D["Cuves, trappes,<br/>hublots, vannes"]
    click S href "../fil-7-fluides/pression-statique-fluides.md"
    click T href "../fil-1-forces-equilibre/statique-solide-liaisons.md"
    click I href "../../mathematiques/fil-1-linearite/integrales.md"
    click Q href "../../resistance-des-materiaux/fil-2-flexion/moments-quadratiques.md"
```

La [statique des fluides](../fil-7-fluides/pression-statique-fluides.md) donnait la pression en un point. Ici, on additionne ces pressions sur une surface avec une [intégrale](../../mathematiques/fil-1-linearite/integrales.md), et l'on retrouve le [moment quadratique](../../resistance-des-materiaux/fil-2-flexion/moments-quadratiques.md) de la résistance des matériaux.

La force obtenue entre ensuite dans un bilan de [statique du solide](../fil-1-forces-equilibre/statique-solide-liaisons.md) : on isole la trappe, on écrit les moments autour de la charnière, on trouve l'effort sur le verrou.

Ce cours ouvre le fil 8. Les cours suivants mettent le fluide en mouvement.

# Exemple travaillé

**La paroi d'une cuve de trempe.** La cuve contient 1,5 m d'huile de masse volumique 870 kg/m³ ; sa paroi verticale mesure 1,2 m de large. On cherche la force sur la paroi et son point d'application ; on prend $g = 9{,}81$ N/kg.

**Étape 1, la pression au fond.**

$$p_{\text{fond}} = \rho \, g \, H = 870 \times 9{,}81 \times 1{,}5 \approx 12\,802 \text{ Pa}$$

**Étape 2, la force.** Le centre de gravité de la paroi est à $h_G = 0{,}75$ m, et $S = 1{,}2 \times 1{,}5 = 1{,}8$ m² :

$$F = \rho \, g \, h_G \, S = 870 \times 9{,}81 \times 0{,}75 \times 1{,}8 \approx 11\,522 \text{ N}$$

**Étape 3, le point d'application.** $I_G = 1{,}2 \times 1{,}5^3 / 12 = 0{,}3375$ m⁴ :

$$h_P = h_G + \frac{I_G}{h_G \, S} = 0{,}75 + \frac{0{,}3375}{0{,}75 \times 1{,}8} = 1 \text{ m}$$

**Étape 4, contrôler.** La force s'applique à 1 m sous la surface, soit à 0,5 m du fond : c'est bien le tiers de 1,5 m. Et l'aire du triangle de pression, multipliée par la largeur, redonne la force : $12\,802 \times 1{,}5 / 2 \times 1{,}2 \approx 11\,522$ N.

![Paroi de la cuve de trempe, 1,2 m de large, 1,5 m d'huile de masse volumique 870 kg/m³ : la pression relative va de 0 à ≈ 12,8 kPa au fond ; la force vaut F = ρ g b H² / 2 ≈ 11 522 N, soit ≈ 11,5 kN ; elle s'applique à H / 3 = 0,5 m au-dessus du fond](img/prp-graphe-ex.svg)

**Sur le schéma.**

- **Le triangle orange.** La pression va de 0 à la surface à ≈ 12,8 kPa au fond.
- **La flèche rouge.** Les ≈ 11,5 kN s'appliquent au tiers de la hauteur.
- **Interprétation.** C'est à peu près le poids d'une voiture de 1,2 t, appuyé surtout sur le bas de la paroi : les raidisseurs d'une cuve se placent en bas.

# Pièges classiques

> **Piège classique** : appliquer la force au centre de gravité. **Copie fautive :** « la trappe est poussée en son milieu, donc le verrou reprend la moitié, 1 238 N ». **Diagnostic :** le bas est plus poussé que le haut. **Correction :** on prend le centre de poussée et l'on trouve 1 309 N, soit 6 % de plus.

> **Piège n°2** : compter la pression atmosphérique d'un seul côté. **Copie fautive :** « trappe de 0,2 m² : j'ajoute $10^5 \times 0{,}2 = 20\,000$ N ». **Diagnostic :** l'air pousse aussi la face sèche, en sens contraire. **Correction :** on travaille en pression relative, $p = \rho \, g \, h$.

> **Piège n°3** : prendre la profondeur du bord au lieu de celle du centre de gravité. **Copie fautive :** « le bord haut est à 1,2 m, donc $F = \rho \, g \times 1{,}2 \times S$ ». **Diagnostic :** la pression au bord haut est la plus faible de la trappe. **Correction :** $h_G = 1{,}2 + 0{,}25 = 1{,}45$ m ; l'erreur sous-estime la force de 17 %.

> **Piège n°4** : confondre profondeur et distance le long de la paroi. **Copie fautive :** « trappe inclinée à 60° : $h_G = 0{,}5$ m ». **Diagnostic :** 0,5 m se mesure sur la trappe, pas à la verticale. **Correction :** $h_G = y_G \sin\alpha = 0{,}5 \times \sin 60° \approx 0{,}433$ m.

> **Piège n°5** : garder la formule de $h_P$ quand un gaz sous pression surmonte le liquide. **Copie fautive :** « la porte est à 0,8 m de profondeur, je garde $h_G = 0{,}8$ m ». **Diagnostic :** la pression n'est plus nulle à la surface. **Correction :** on remplace le gaz par une hauteur de liquide, $p_{\text{gaz}} / (\rho \, g)$ (exercice 5).

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le fond et la paroi d'un bac de rinçage

**Difficulté : 1/5**

Un bac de rinçage ouvert, de 1,2 m de long et 0,8 m de large, contient 0,6 m d'eau ($\rho = 1\,000$ kg/m³, $g = 9{,}81$ N/kg).

1. Calculer la pression relative de l'eau sur le fond.
2. Calculer la force sur le fond.
3. Calculer la force de l'eau sur la grande paroi verticale, de 1,2 m de long.
4. À quelle profondeur s'applique cette force ?

**Solution**

1. **Pression au fond.** $p = \rho \, g \, H = 1\,000 \times 9{,}81 \times 0{,}6 = 5\,886$ Pa.

2. **Force sur le fond.** La pression y est la même partout, et $S = 1{,}2 \times 0{,}8 = 0{,}96$ m² :

   $$F = p \, S = 5\,886 \times 0{,}96 \approx 5\,651 \text{ N}$$

3. **Force sur la paroi.** La pression varie : on prend celle du centre de gravité, à $h_G = 0{,}3$ m. L'aire vaut $1{,}2 \times 0{,}6 = 0{,}72$ m² :

   $$F = \rho \, g \, h_G \, S = 1\,000 \times 9{,}81 \times 0{,}3 \times 0{,}72 \approx 2\,119 \text{ N}$$

4. **Point d'application.** La paroi est un rectangle qui affleure la surface. La force passe aux deux tiers de la profondeur : $2 \times 0{,}6 / 3 = 0{,}4$ m.

![Exercice 1 : bac de rinçage de 0,6 m d'eau ; sur le fond, la pression est uniforme, 5 886 Pa, et la force vaut ≈ 5 651 N ; sur la grande paroi, la pression forme un triangle de 0 à 5 886 Pa et la force, ≈ 2 119 N, s'applique à 0,4 m de profondeur](img/prp-bac-rincage.svg)

**Sur le schéma.**

- **Le rectangle orange.** Sous le fond, la pression est la même partout : 5 886 Pa.
- **Le triangle orange.** Sur la paroi, elle croît de 0 en surface à 5 886 Pa au fond.
- **Interprétation.** La force sur la paroi passe par le centre de gravité du triangle, à 0,4 m de profondeur, plus bas que le milieu de la paroi.

## Exercice 2 — Le hublot d'une cuve de lavage

**Difficulté : 2/5**

Une cuve de lavage pleine d'eau porte, sur sa paroi verticale, un hublot circulaire de diamètre 300 mm. Son centre est à 2 m sous la surface. Le hublot est tenu par 6 vis.

1. Calculer la force de l'eau sur le hublot.
2. Calculer l'écart entre le centre de poussée et le centre du hublot.
3. Les vis se partagent la force également. Quelle force reprend chaque vis ?
4. L'hypothèse de la question 3 est-elle raisonnable ?

**Solution**

1. **Force.** Le rayon vaut $R = 0{,}15$ m, et l'aire $S = \pi \times 0{,}15^2 \approx 0{,}0707$ m² :

   $$F = \rho \, g \, h_G \, S = 1\,000 \times 9{,}81 \times 2 \times 0{,}0707 \approx 1\,387 \text{ N}$$

2. **Écart.** Pour un disque, $I_G = \pi R^4 / 4$ et $S = \pi R^2$. On simplifie par $\pi R^2$ :

   $$h_P - h_G = \frac{I_G}{h_G \, S} = \frac{R^2}{4 \, h_G} = \frac{0{,}15^2}{4 \times 2} \approx 0{,}00281 \text{ m}$$

   Le centre de poussée est 2,81 mm sous le centre du hublot.

3. **Force par vis.** $1\,387 / 6 \approx 231$ N.

4. **Hypothèse.** Oui : 2,81 mm est très petit devant les 300 mm du hublot. Les vis du bas sont à peine plus chargées que celles du haut.

![Écart entre le centre de poussée et le centre du hublot de diamètre 300 mm, en fonction de la profondeur du centre : h_P − h_G = R² / (4 h_G) ; 11,25 mm à 0,5 m, ≈ 5,63 mm à 1 m, ≈ 2,81 mm à 2 m, ≈ 1,41 mm à 4 m ; plus le hublot est profond, plus la pression est uniforme et plus P se rapproche de G](img/prp-graphe-ex1.svg)

**Sur le graphe.**

- **La courbe.** L'écart est inversement proportionnel à la profondeur.
- **Le point rouge.** À 2 m, il ne vaut que ≈ 2,81 mm.
- **Interprétation.** Pour une petite surface profonde, on peut appliquer la force au centre ; pour une grande surface près de la surface libre, jamais.

## Exercice 3 — La trappe inclinée d'une goulotte

**Difficulté : 3/5**

Une trappe rectangulaire ferme la paroi inclinée d'une goulotte pleine d'eau. Elle mesure 1 m de long et 0,8 m de large. Elle penche au-dessus de l'eau, à 60° de l'horizontale, et son bord haut affleure la surface.

1. Calculer la profondeur du centre de gravité de la trappe.
2. Calculer la force de l'eau.
3. Où s'applique cette force, mesurée le long de la trappe depuis son bord haut ?
4. On couche la trappe à 30°. Que deviennent la force et la position du centre de poussée ?

**Solution**

1. **Profondeur.** Le centre est au milieu, à $y_G = 0{,}5$ m du bord haut :

   $$h_G = y_G \sin\alpha = 0{,}5 \times \sin 60° \approx 0{,}433 \text{ m}$$

2. **Force.** L'aire vaut $1 \times 0{,}8 = 0{,}8$ m² :

   $$F = \rho \, g \, h_G \, S = 1\,000 \times 9{,}81 \times 0{,}433 \times 0{,}8 \approx 3\,398 \text{ N}$$

   Elle est perpendiculaire à la trappe et pousse vers l'extérieur.

3. **Point d'application.** $I_G = 0{,}8 \times 1^3 / 12 \approx 0{,}0667$ m⁴ :

   $$y_P = y_G + \frac{I_G}{y_G \, S} = 0{,}5 + \frac{0{,}0667}{0{,}5 \times 0{,}8} \approx 0{,}667 \text{ m}$$

   On retrouve les deux tiers de la longueur.

4. **Trappe à 30°.** $\sin 30° = 0{,}5$, donc $h_G = 0{,}25$ m et $F = 9\,810 \times 0{,}25 \times 0{,}8 = 1\,962$ N. Le centre de poussée reste à 0,667 m du bord haut, car $y_P$ ne dépend pas de l'angle.

![Trappe rectangulaire de 1 m de long et 0,8 m de large, inclinée à 60° sur l'horizontale, son bord haut affleurant la surface de l'eau : la pression va de 0 à ≈ 8,50 kPa au bord bas, à ≈ 0,866 m de profondeur ; h_G ≈ 0,433 m ; F = ρ g h_G S ≈ 3 398 N, perpendiculaire à la trappe, à y_P ≈ 0,667 m du bord haut, soit aux deux tiers de la longueur](img/prp-graphe-ex2.svg)

**Sur le schéma.**

- **Le triangle bleu.** La pression croît le long de la trappe, de 0 à ≈ 8,50 kPa.
- **La flèche rouge.** La force est perpendiculaire à la trappe et passe aux deux tiers de sa longueur.
- **Interprétation.** L'inclinaison change la force, par $\sin\alpha$, mais pas la position relative du centre de poussée.

## Exercice 4 — Le coin arrondi d'une cuve de dégraissage

**Difficulté : 3/5**

Une cuve de dégraissage de 1,5 m de large contient 1,6 m d'eau. Pour faciliter le nettoyage, le coin entre la paroi verticale et le fond est arrondi. C'est un quart de cylindre de rayon $R = 0{,}6$ m, dont l'axe est dans l'eau, à 1,0 m de profondeur. L'eau est donc au-dessus de l'arrondi.

1. Calculer la composante horizontale de la force de l'eau sur l'arrondi.
2. Calculer le volume d'eau situé au-dessus de l'arrondi.
3. En déduire la composante verticale.
4. Calculer la force résultante et son angle avec l'horizontale.
5. Par quel point passe-t-elle ? Justifier.

**Solution**

1. **Horizontale.** La projection de l'arrondi est un rectangle de 0,6 m de haut et 1,5 m de large, centré à $h_G = 1{,}0 + 0{,}3 = 1{,}3$ m :

   $$F_H = \rho \, g \, h_G \, S_{\text{projetée}} = 9\,810 \times 1{,}3 \times 0{,}9 \approx 11\,478 \text{ N}$$

2. **Volume.** Vue de côté, l'eau au-dessus de l'arrondi forme un rectangle de 0,6 m sur 1,0 m, plus un quart de disque. L'aire vaut $0{,}6 + \pi \times 0{,}6^2 / 4 \approx 0{,}8827$ m². Le volume vaut $0{,}8827 \times 1{,}5 \approx 1{,}324$ m³.

3. **Verticale.** C'est le poids de cette eau, vers le bas, calculé avec le volume non arrondi :

   $$F_V = \rho \, g \, V = 9\,810 \times 1{,}324 \approx 12\,990 \text{ N}$$

4. **Résultante.** Les deux composantes sont perpendiculaires :

   $$F = \sqrt{F_H^2 + F_V^2} = \sqrt{11\,478^2 + 12\,990^2} \approx 17\,334 \text{ N}$$

   L'angle vérifie $\tan\beta = F_V / F_H \approx 1{,}132$, donc $\beta \approx 48{,}5°$ sous l'horizontale.

5. **Point.** Chaque petite force est perpendiculaire à l'arrondi, donc dirigée selon un rayon. Toutes passent par l'axe du cylindre : la résultante aussi.

![Exercice 4 : coin arrondi d'une cuve de dégraissage, quart de cylindre de rayon 0,6 m sous 1,6 m d'eau ; composante horizontale ≈ 11 478 N, sur la projection verticale ; composante verticale ≈ 12 990 N, poids de l'eau au-dessus ; résultante ≈ 17 334 N à ≈ 48,5° sous l'horizontale, qui passe par l'axe de l'arrondi](img/prp-coin-arrondi.svg)

**Sur le schéma.**

- **La zone bleu foncé.** C'est l'eau au-dessus de l'arrondi : son poids donne $F_V \approx 12\,990$ N.
- **Le trait vertical orange.** C'est la projection verticale de l'arrondi, qui reçoit $F_H \approx 11\,478$ N.
- **Interprétation.** La résultante, ≈ 17 334 N, passe par l'axe du cylindre : les forces de pression, toutes normales à l'arrondi, ne le font pas tourner autour de cet axe.

## Exercice 5 — La porte de visite d'une cuve sous pression

**Difficulté : 4/5**

Une cuve fermée contient 1,2 m d'eau. Au-dessus, de l'air comprimé est à une pression relative de 0,3 bar. Une porte de visite rectangulaire, verticale, mesure 0,5 m de large et 0,6 m de haut. Son bord haut est à 0,5 m sous la surface de l'eau. Dehors, l'air est à la pression atmosphérique.

1. Calculer la force de l'eau sur la porte sans l'air comprimé.
2. Calculer la force sur la porte avec l'air comprimé.
3. Quelle hauteur d'eau donnerait la même pression que l'air comprimé ?
4. En déduire la profondeur équivalente du centre de gravité de la porte.
5. Calculer l'écart entre le centre de poussée et le centre de gravité, sans puis avec l'air comprimé. Commenter.

**Solution**

1. **Sans l'air.** $h_G = 0{,}5 + 0{,}3 = 0{,}8$ m et $S = 0{,}3$ m² :

   $$F_0 = \rho \, g \, h_G \, S = 9\,810 \times 0{,}8 \times 0{,}3 \approx 2\,354 \text{ N}$$

2. **Avec l'air.** La pression de l'air, 30 000 Pa, s'ajoute partout :

   $$F = (p_{\text{air}} + \rho \, g \, h_G) \, S = (30\,000 + 7\,848) \times 0{,}3 \approx 11\,354 \text{ N}$$

3. **Hauteur équivalente.** On cherche $h_{\text{éq}}$ telle que $\rho \, g \, h_{\text{éq}} = p_{\text{air}}$ : $h_{\text{éq}} = 30\,000 / 9\,810 \approx 3{,}058$ m.

4. **Profondeur équivalente.** Tout se passe comme si la surface était 3,058 m plus haut : $h'_G = 0{,}8 + 3{,}058 = 3{,}858$ m.

5. **Écart.** Pour un rectangle de hauteur $h$, $I_G / S = h^2 / 12$ :

   $$h_P - h_G = \frac{h^2}{12 \, h_G} = \frac{0{,}36}{12 \times 0{,}8} = 0{,}0375 \text{ m}$$

   Avec l'air, on remplace $h_G$ par $h'_G$ : $0{,}36 / (12 \times 3{,}858) \approx 0{,}0078$ m. La force est presque multipliée par 5, mais elle s'applique plus près du centre, car la pression de l'air est uniforme.

::: demonstration

**Données.** Une porte verticale d'aire $S$ et de moment quadratique $I_G$ est centrée à la profondeur $h_G$. Le liquide est surmonté d'un gaz à la pression relative $p_{\text{gaz}}$.

**On cherche.** L'écart entre le centre de poussée et le centre de gravité.

**Raisonnement.** Démonstration directe : on sépare la force du gaz, uniforme, et celle du liquide, puis on écrit les moments autour de $G$.

**Étape 1, les deux forces.** La force du gaz, $p_{\text{gaz}} \, S$, s'applique en $G$ : son moment autour de $G$ est nul. La force du liquide, $\rho \, g \, h_G \, S$, s'applique à $I_G / (h_G \, S)$ sous $G$. Son moment vaut :

$$M_G = \rho \, g \, h_G \, S \times \frac{I_G}{h_G \, S} = \rho \, g \, I_G$$

**Étape 2, l'écart.** On divise ce moment par la force totale, puis on divise le haut et le bas par $\rho \, g$ :

$$\frac{M_G}{F} = \frac{\rho \, g \, I_G}{(p_{\text{gaz}} + \rho \, g \, h_G) \, S} = \frac{I_G}{\left(h_G + \dfrac{p_{\text{gaz}}}{\rho \, g}\right) S}$$

**Conclusion.** C'est la formule du cours, avec la profondeur équivalente $h_G + p_{\text{gaz}} / (\rho \, g)$. L'écart est en mètres.

:::

![Exercice 5 : répartition de la pression sur la porte de visite de 0,6 m de haut ; sans air comprimé, trapèze de 4 905 à 10 791 Pa, force ≈ 2 354 N, centre de poussée 37,5 mm sous G ; avec 0,3 bar d'air, on ajoute 30 000 Pa partout, force ≈ 11 354 N, écart ≈ 7,8 mm](img/prp-porte-pression.svg)

**Sur le schéma.**

- **Le trapèze orange.** C'est la pression de l'eau seule, de 4 905 Pa en haut de la porte à 10 791 Pa en bas.
- **La bande bleue.** L'air ajoute 30 000 Pa partout, la même valeur du haut en bas.
- **Interprétation.** Plus la part uniforme de la pression est grande, plus la répartition ressemble à un rectangle et plus la force s'applique près du centre de la porte.

## Exercice 6 — La trappe de vidange de la cuve de trempe

**Difficulté : 4/5**

La cuve de trempe contient 1,7 m d'huile de masse volumique 870 kg/m³. Sa paroi verticale porte une trappe de vidange de 0,4 m de large et 0,5 m de haut. Une charnière tient son bord haut, à 1,2 m sous la surface. Un verrou tient son bord bas.

L'atelier dispose de verrous de 1,6 kN et de 2,5 kN, et applique un coefficient de sécurité de 1,5. On néglige le poids de la trappe et les frottements.

![Cuve de trempe de l'atelier : 1,7 m d'huile de masse volumique 870 kg/m³ ; dans la paroi verticale, une trappe de vidange de 0,4 m de large et 0,5 m de haut, articulée par une charnière sur son bord haut, situé à 1,2 m sous la surface ; un verrou la tient fermée sur son bord bas ; verrous disponibles : 1,6 kN ou 2,5 kN](img/prp-montage.svg)

1. Calculer la force de l'huile sur la trappe.
2. Calculer la profondeur du centre de poussée.
3. En déduire la distance entre la charnière et la force de l'huile.
4. Calculer la force sur le verrou, puis sur la charnière.
5. Quel verrou choisir ?

**Solution**

1. **Force.** $h_G = 1{,}2 + 0{,}25 = 1{,}45$ m et $S = 0{,}2$ m² :

   $$F = \rho \, g \, h_G \, S = 870 \times 9{,}81 \times 1{,}45 \times 0{,}2 \approx 2\,475 \text{ N}$$

2. **Centre de poussée.** Pour un rectangle de hauteur $h$, $I_G / S = h^2 / 12$ :

   $$h_P = h_G + \frac{h^2}{12 \, h_G} = 1{,}45 + \frac{0{,}25}{17{,}4} \approx 1{,}4644 \text{ m}$$

3. **Bras de levier.** $1{,}4644 - 1{,}2 = 0{,}2644$ m sous la charnière.

4. **Verrou et charnière.** La trappe est immobile. On écrit les moments autour de la charnière, où la force de la charnière n'a pas d'effet :

   $$F_{\text{verrou}} \times h = F \times 0{,}2644$$

   On divise par $h = 0{,}5$ m :

   $$F_{\text{verrou}} = \frac{2\,475 \times 0{,}2644}{0{,}5} \approx 1\,309 \text{ N}$$

   La charnière reprend le reste : $2\,475 - 1\,309 = 1\,166$ N.

5. **Choix.** Avec la sécurité, il faut $1{,}5 \times 1\,309 \approx 1\,963$ N. Le verrou de 1,6 kN est insuffisant : on prend celui de 2,5 kN.

Le programme refait le calcul pour plusieurs niveaux d'huile. Changez la liste pour savoir jusqu'où remplir la cuve.

```python run
density = 870     # masse volumique de l'huile, en kg/m³
gravity = 9.81    # intensité de la pesanteur, en N/kg
width = 0.4       # largeur de la trappe, en m
height = 0.5      # hauteur de la trappe, en m
latch_limit = 2500  # verrou choisi, en N
safety = 1.5

for level in [1.7, 2.0, 2.5]:
    hinge_depth = level - height
    centre_depth = hinge_depth + height / 2
    force = density * gravity * centre_depth * width * height
    pressure_centre = centre_depth + height ** 2 / (12 * centre_depth)
    latch_force = force * (pressure_centre - hinge_depth) / height
    needed = safety * latch_force
    verdict = "convient" if needed <= latch_limit else "trop faible"
    line = f"{level} m d'huile : verrou {latch_force:.0f} N, "
    line += f"avec sécurité {needed:.0f} N, {verdict}"
    print(line.replace(".", ","))
```

![Trappe isolée : la pression de l'huile va de ≈ 10,24 kPa à la charnière à ≈ 14,51 kPa au verrou et forme un trapèze ; la force F ≈ 2 475 N s'applique à ≈ 0,264 m sous la charnière ; l'équilibre des moments autour de la charnière donne la force du verrou, 2 475 × 0,2644 / 0,5 ≈ 1 309 N ; la charnière reprend ≈ 1 166 N](img/prp-graphe-ex3.svg)

**Sur le schéma.**

- **Le trapèze orange.** La pression va de ≈ 10,24 kPa en haut à ≈ 14,51 kPa en bas.
- **Les trois flèches.** L'huile pousse avec ≈ 2 475 N ; le verrou et la charnière retiennent ≈ 1 309 N et ≈ 1 166 N.
- **Interprétation.** Le centre de poussée est sous le milieu de la trappe : le verrou, en bas, reprend plus de la moitié de la force.

## Exercice 7 — Le clapet de trop-plein du bassin de décantation (exercice pivot : placer l'axe pour qu'il s'ouvre seul)

**Difficulté : 5/5**

Un bassin de décantation se vide par un clapet rectangulaire vertical, de 1 m de haut et de largeur $b = 0{,}8$ m, dont le bord bas est au fond. Le clapet tourne autour d'un axe horizontal placé à la hauteur $a$ au-dessus du fond. Une **butée**, une cale fixe, retient son bord bas côté sec.

Tant que le centre de poussée est sous l'axe, l'eau plaque le clapet sur sa butée. Dès qu'il passe au-dessus, le clapet bascule et vide le bassin.

Le niveau normal est de 1,2 m et le bassin déborde à 1,6 m. Le support de l'axe a trois perçages : $a = 0{,}35$ m, 0,40 m ou 0,45 m. On néglige le poids du clapet et les frottements.

![Exercice 7 : bassin de décantation et clapet de trop-plein, de 1 m de haut et 0,8 m de large, articulé sur un axe à la hauteur a au-dessus du fond ; butée en aval sur le bord bas ; niveau normal 1,2 m, débordement à 1,6 m ; perçages possibles de l'axe à 0,35, 0,40 ou 0,45 m](img/prp-clapet.svg)

**Rappel.** [Intégrales](../../mathematiques/fil-1-linearite/integrales.md) : une intégrale additionne une grandeur qui varie. Ici, on additionne les petites forces de pression $\rho \, g \, (H - y) \, b \, \mathrm{d}y$ et leurs moments, de $y = 0$ à $y = 1$ m.

**Rappel.** [Fonctions de référence](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) : la fonction inverse $x \mapsto 1/x$ est décroissante sur $]0 \,; +\infty[$ ; son opposée est donc croissante.

1. Pour un niveau $H \geq 1$ m, exprimer la force de l'eau sur le clapet par une intégrale, puis la calculer.
2. Montrer que le centre de poussée est à la hauteur $y_P = 0{,}5 - \dfrac{1}{12 \, (H - 0{,}5)}$ au-dessus du fond.
3. Montrer que $y_P$ croît avec $H$ et ne dépasse jamais 0,5 m.
4. Exprimer le niveau d'ouverture en fonction de $a$, puis le calculer pour chaque perçage.
5. Quel perçage choisir ?
6. Pour ce perçage, calculer la force sur la butée au niveau normal.

**Solution**

1. **Force.** À la hauteur $y$, la profondeur vaut $H - y$ :

   $$F = \int_0^1 \rho \, g \, (H - y) \, b \, \mathrm{d}y = \rho \, g \, b \, (H - 0{,}5)$$

2. **Centre de poussée.** Le moment par rapport au fond vaut $M = \rho \, g \, b \, (H / 2 - 1 / 3)$. On divise par la force :

   $$y_P = \frac{M}{F} = \frac{H/2 - 1/3}{H - 0{,}5} = 0{,}5 - \frac{1}{12 \, (H - 0{,}5)}$$

   La démonstration ci-dessous détaille ce calcul.

3. **Variation.** $H - 0{,}5$ est positif et croît avec $H$, donc son inverse décroît, et $y_P$ croît. Le terme retranché reste positif : $y_P < 0{,}5$ m.

4. **Niveau d'ouverture.** Le clapet s'ouvre quand $y_P = a$. On isole $H$ :

   $$H = 0{,}5 + \frac{1}{12 \, (0{,}5 - a)}$$

   On trouve 1,056 m pour $a = 0{,}35$ m, 1,333 m pour 0,40 m et 2,167 m pour 0,45 m.

5. **Choix.** À 1,056 m, le bassin se viderait sous le niveau normal. À 2,167 m, il aurait déjà débordé. Seul 0,40 m convient.

6. **Butée.** À $H = 1{,}2$ m, $F = 9\,810 \times 0{,}8 \times 0{,}7 \approx 5\,494$ N et $y_P \approx 0{,}381$ m. On écrit les moments autour de l'axe :

   $$F_{\text{butée}} = \frac{F \, (a - y_P)}{a} \approx 262 \text{ N}$$

**Décision : axe au perçage de 0,40 m.** Le clapet s'ouvre seul à 1,333 m d'eau, entre le niveau normal et le débordement.

::: demonstration

**Données.** Le clapet a une hauteur de 1 m et une largeur $b$. Son bord bas est au fond, et le niveau d'eau $H$ vaut au moins 1 m.

**On cherche.** La force $F$ et la hauteur $y_P$ du centre de poussée au-dessus du fond.

**Raisonnement.** Démonstration directe : on découpe le clapet en bandes horizontales de hauteur $\mathrm{d}y$, puis on intègre les forces et leurs moments.

:::: calcul Force et moment
- [3] On sort $\rho \, g \, b$ de l'intégrale, puis on prend une primitive de $H - y$ :

  $$F = \rho \, g \, b \int_0^1 (H - y) \, \mathrm{d}y = \rho \, g \, b \left[H y - \frac{y^2}{2}\right]_0^1$$

- [4] On remplace $y$ par 1, puis par 0 :

  $$F = \rho \, g \, b \left(H - \frac{1}{2}\right)$$

- [3] Le moment par rapport au fond multiplie chaque force par $y$ :

  $$M = \rho \, g \, b \int_0^1 (H y - y^2) \, \mathrm{d}y = \rho \, g \, b \left[\frac{H y^2}{2} - \frac{y^3}{3}\right]_0^1$$

- [1] On remplace de la même façon :

  $$M = \rho \, g \, b \left(\frac{H}{2} - \frac{1}{3}\right)$$

::::

:::: calcul Hauteur du centre de poussée
- [3] On divise le moment par la force ; $\rho \, g \, b$ se simplifie :

  $$y_P = \frac{H / 2 - 1 / 3}{H - 1 / 2}$$

- [4] On fait apparaître le dénominateur en haut, car $H / 2 - 1 / 3 = (H - 1 / 2) / 2 - 1 / 12$ :

  $$y_P = \frac{(H - 1 / 2) / 2 - 1 / 12}{H - 1 / 2}$$

- [1] On sépare la fraction :

  $$y_P = \frac{1}{2} - \frac{1}{12 \, (H - 1 / 2)}$$

::::

**Conclusion.** C'est la formule du cours, comptée en mètres depuis le fond : $h_G = H - 1 / 2$ et $I_G / S = 1 / 12$.

:::

![Exercice 7 : hauteur du centre de poussée du clapet en fonction du niveau d'eau, y_P = 0,5 − 1 / (12 (H − 0,5)) ; la courbe croît vers 0,5 m ; elle coupe l'axe à 0,35 m vers ≈ 1,056 m, l'axe à 0,40 m vers ≈ 1,333 m et l'axe à 0,45 m vers ≈ 2,167 m ; seul le perçage de 0,40 m s'ouvre entre le niveau normal, 1,2 m, et le débordement, 1,6 m](img/prp-clapet-graphe.svg)

**Sur le graphe.**

- **La courbe bleue.** Le centre de poussée monte avec le niveau et s'approche de 0,5 m sans l'atteindre.
- **Les trois droites horizontales.** Ce sont les trois perçages ; le clapet s'ouvre là où la courbe les coupe.
- **La bande verte.** C'est la plage admise, de 1,2 m à 1,6 m : seule la droite de 0,40 m y coupe la courbe, à ≈ 1,333 m.
- **Interprétation.** Le clapet est un capteur de niveau sans électricité : la seule position de l'axe règle le niveau d'ouverture.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit. Pour l'eau, le produit de la masse volumique par la pesanteur vaut 9 810 N/m³.

1. Une plaque verticale de 0,5 m² a son centre à 3 m sous la surface de l'eau. Calculez la force de l'eau.
2. On double la hauteur d'eau contre la paroi rectangulaire verticale d'une cuve. Par combien la force est-elle multipliée ?
3. Lina affirme : « Le centre de poussée se rapproche du centre de gravité quand la plaque descend. » Vrai ou faux ? Justifiez par une phrase.
4. Une paroi courbe a 0,2 m³ d'eau au-dessus d'elle. Calculez la composante verticale de la force.
5. Cette question vient du cours sur la pression dans les liquides. Calculez la pression relative à 4 m de profondeur dans l'eau, en kPa.

**Solution**

1. **14 715 N.** On multiplie 9 810 par 3, puis par 0,5. À revoir : [La force sur une paroi plane](#la-force-sur-une-paroi-plane).
2. **Par 4.** La force dépend du carré de la hauteur d'eau. À revoir : [La force est le volume du diagramme de pression](#la-force-est-le-volume-du-diagramme-de-pression).
3. **Vrai.** Plus la plaque est profonde, plus la pression y est uniforme. À revoir : [Le centre de poussée est sous le centre de gravité](#le-centre-de-poussee-est-sous-le-centre-de-gravite).
4. **1 962 N.** C'est le poids de l'eau au-dessus : 9 810 fois 0,2. À revoir : [La paroi courbe](#la-paroi-courbe).
5. **39,24 kPa.** On multiplie 9 810 par 4, ce qui donne 39 240 Pa. À revoir : [pression et statique des fluides](../fil-7-fluides/pression-statique-fluides.md).

## L'essentiel

- Sur une paroi plane, la force vaut la pression du centre de gravité fois l'aire.
  - $\boldsymbol{F = \rho \, g \, h_G \, S}$
- Elle s'applique au centre de poussée, plus bas que le centre de gravité.
  - $\boldsymbol{h_P = h_G + \dfrac{I_G}{h_G \, S}}$
- Sur une paroi rectangulaire verticale qui affleure la surface, la force passe au tiers de la hauteur, en partant du fond.
  - $\boldsymbol{F = \dfrac{\rho \, g \, b \, H^2}{2}}$
- Sur une paroi courbe, on calcule les deux composantes.
  - $\boldsymbol{F_H = \rho \, g \, h_G \, S_{\text{projetée}}}$
  - $\boldsymbol{F_V = \rho \, g \, V_{\text{au-dessus}}}$
- Image mentale : un triangle de flèches couché contre la paroi, pointe en haut. La force passe par son centre de gravité.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Force sur une paroi de cuve | $F = \rho g b H^2 / 2$, au tiers de la hauteur en partant du fond | Exemple travaillé |
| Force sur un fond horizontal | $F = \rho g H S$, pression uniforme | Exercice 1 |
| Force sur un hublot ou une plaque | $F = \rho g h_G S$ | Exercice 2 |
| Placer la force | $h_P = h_G + I_G / (h_G S)$ | Exercice 6 |
| Paroi inclinée | $h_G = y_G \sin\alpha$, $y_P = y_G + I_G / (y_G S)$ | Exercice 3 |
| Dimensionner un verrou | moments autour de la charnière | Exercice 6 |
| Paroi courbe | $F_H$ sur la projection, $F_V$ = poids au-dessus | Exercice 4 |
| Cuve fermée sous pression de gaz | $p_G = p_{\text{gaz}} + \rho g h_G$, hauteur équivalente $p_{\text{gaz}} / (\rho g)$ | Exercice 5 |
| Régler un clapet qui s'ouvre seul | $y_P = M / F$ par intégration, clapet ouvert quand $y_P$ passe l'axe | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Christophe Ancey, *Mécanique des fluides*, chapitre 3 « Statique des fluides », École polytechnique fédérale de Lausanne](https://lhe.epfl.ch/cours/bachelor/slides/chapitre3.pdf) : méthode reprise dans les preuves « Force et centre de poussée sur une paroi plane verticale », « Force et centre de poussée sur une paroi inclinée » et « Les deux composantes sur une paroi courbe ».

## Vidéos et liens

- [Vidéos : force de pression sur une paroi plane, centre de poussée (YouTube)](https://www.youtube.com/results?search_query=force+de+pression+paroi+plane+centre+de+pouss%C3%A9e)
- [Vidéos : force hydrostatique sur une surface courbe (YouTube)](https://www.youtube.com/results?search_query=force+hydrostatique+surface+courbe+vanne)
- [Vidéos : hydrostatique, exercices corrigés de mécanique des fluides (YouTube)](https://www.youtube.com/results?search_query=hydrostatique+exercice+corrig%C3%A9+m%C3%A9canique+des+fluides)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
