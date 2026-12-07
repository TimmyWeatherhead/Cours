---
titre: Forces de pression sur les parois
niveau: avance
classe: BAC+1
tags: [but-gmp, mécanique des fluides, hydrostatique, force de pression, centre de poussée, paroi plane, paroi courbe, moment quadratique]
ordre: 1
resume: Sur une paroi plane, la pression d'un liquide au repos donne une force F = ρ g h_G S, celle qu'exercerait la pression du centre de gravité G sur toute la surface. Comme la pression croît avec la profondeur, cette force s'applique plus bas que G, au centre de poussée, h_P = h_G + I_G / (h_G S). Sur une paroi courbe, la composante horizontale est la force sur la projection verticale, et la composante verticale le poids du liquide au-dessus.
---

> **Fil rouge 8 (mécanique des fluides)** · **Vient de** : [pression et statique des fluides](../fil-7-fluides/pression-statique-fluides.md) (1ère), [statique du solide](../fil-1-forces-equilibre/statique-solide-liaisons.md) (BUT) · outil maths : [intégrales](../../mathematiques/fil-1-linearite/integrales.md), [moments quadratiques](../../resistance-des-materiaux/fil-2-flexion/moments-quadratiques.md) · **Sert à** : [Bernoulli et le fluide parfait](bernoulli-fluide-parfait.md) (BUT), dimensionner les cuves, trappes, hublots et vannes

# Ce que la notion représente

## La pression croît avec la profondeur

Dans un liquide au repos, la pression relative vaut $p = \rho \, g \, h$ à la profondeur $h$ (cours de [statique des fluides](../fil-7-fluides/pression-statique-fluides.md)). Elle est la même dans toutes les directions et pousse **perpendiculairement** à chaque paroi. Sur une paroi verticale, les flèches de pression s'allongent régulièrement vers le bas : elles dessinent un triangle.

On travaille en pression **relative**. La pression atmosphérique agit aussi sur la face sèche de la paroi : elle s'annule dans le bilan.

![Pression de l'eau sur la paroi verticale d'un bac de 2 m de profondeur : la pression relative vaut 0 à la surface, 9,81 kPa à 1 m et 19,6 kPa au fond ; elle croît linéairement avec la profondeur, p = ρ g h ; les flèches, perpendiculaires à la paroi, s'allongent vers le bas et forment un triangle](img/prp-profil.svg)

::: facile
Plus on descend dans l'eau, plus la pression est forte.
La pression pousse la paroi bien en face.
En haut, elle pousse peu.
En bas, elle pousse beaucoup.
:::

## La force est le volume du diagramme de pression

Chaque petite surface $\mathrm{d}S$ reçoit la force $p \, \mathrm{d}S$. La force totale est la somme de ces petites forces, une [intégrale](../../mathematiques/fil-1-linearite/integrales.md). Pour une paroi rectangulaire verticale de largeur $b$ et de hauteur mouillée $H$, c'est l'aire du triangle de pression multipliée par la largeur :

$$F = \frac{\rho \, g \, H}{2} \times H \times b = \frac{\rho \, g \, b \, H^2}{2}$$

La force passe par le centre de gravité du triangle, au tiers de la hauteur en partant du fond.

![La force sur une paroi rectangulaire verticale de largeur b = 1 m, avec 2 m d'eau : vue de côté, la pression forme un triangle de 0 à 19,6 kPa ; la force est l'aire du triangle fois la largeur, F = ρ g H² b / 2 = 19 620 N ; elle passe par le centre de gravité du triangle, à H / 3 = 0,67 m au-dessus du fond, soit 1,33 m sous la surface](img/prp-prisme.svg)

> **À retenir** : la force croît comme le **carré** de la hauteur. Deux fois plus d'eau, quatre fois plus de force sur la paroi.

::: facile
On additionne toutes les petites poussées sur la paroi.
On obtient une seule grande force.
Elle s'applique au tiers de la hauteur, en partant du fond.
Avec 2 fois plus d'eau, la force est 4 fois plus grande.
:::

## Le centre de poussée est sous le centre de gravité

Sur une plaque immergée, le bas est plus poussé que le haut. La force résultante s'applique donc **plus bas** que le centre de gravité $G$ de la plaque, en un point $P$ appelé **centre de poussée**. Plus la plaque est profonde, plus la pression y est uniforme, et plus $P$ se rapproche de $G$.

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
- **Interprétation.** La force s'applique 5,9 cm sous $G$ : c'est peu sur la force, mais beaucoup sur un moment autour d'une charnière.

![Plaque rectangulaire verticale de 0,6 m de large et 0,8 m de haut, immergée dans l'eau, son bord supérieur à 0,5 m sous la surface : la pression va de 4,9 kPa en haut à 12,75 kPa en bas et forme un trapèze ; la force vaut F = ρ g h_G S = 4 238 N avec h_G = 0,9 m ; elle s'applique au centre de poussée P, à 0,959 m, soit 5,9 cm sous le centre de gravité G](img/prp-trapeze.svg)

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
- **Résultat.** $F_H = 9\,810 \times 0{,}5 \times 1 = 4\,905$ N ; $F_V = 9\,810 \times \pi \times 1^2 / 4 \approx 7\,705$ N ; $F = \sqrt{4\,905^2 + 7\,705^2} \approx 9\,134$ N, à 57,5° sous l'horizontale.
- **Interprétation.** Chaque force de pression est perpendiculaire à l'arc, donc passe par son centre O : la résultante aussi, et la vanne ne crée aucun moment autour de son axe.

![Vanne en quart de cylindre de rayon R = 1 m et de largeur 1 m, l'eau au-dessus jusqu'au niveau de l'axe O : la composante horizontale vaut la force sur la projection verticale, F_H = ρ g R² / 2 = 4 905 N ; la composante verticale vaut le poids de l'eau au-dessus de la vanne, F_V = ρ g π R² / 4 = 7 705 N ; la résultante, 9 134 N, passe par l'axe O et fait 57,5° avec l'horizontale](img/prp-courbe.svg)

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $\rho$ | masse volumique du liquide, en kg/m³ | huile de trempe : 870 kg/m³ |
| $h_G$ | profondeur du centre de gravité de la surface mouillée, en m | 1,45 m pour la trappe |
| $S$ | aire de la surface mouillée, en m² | 0,2 m² |
| $I_G$ | moment quadratique autour de l'axe horizontal par $G$, en m⁴ | $b h^3 / 12$ |
| $h_P$ | profondeur du centre de poussée, en m | 1,464 m |
| $F_H$, $F_V$ | composantes sur une paroi courbe, en N | 4 905 N et 7 705 N |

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

La [statique des fluides](../fil-7-fluides/pression-statique-fluides.md) donnait la pression en un point, $p = p_0 + \rho g h$. Ce cours additionne ces pressions sur une surface, avec une [intégrale](../../mathematiques/fil-1-linearite/integrales.md), et retrouve le [moment quadratique](../../resistance-des-materiaux/fil-2-flexion/moments-quadratiques.md) de la résistance des matériaux. La force obtenue entre ensuite dans un bilan de [statique du solide](../fil-1-forces-equilibre/statique-solide-liaisons.md) : on isole la trappe, on écrit les moments autour de la charnière, on trouve l'effort sur le verrou.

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

![Paroi de la cuve de trempe, 1,2 m de large, 1,5 m d'huile de masse volumique 870 kg/m³ : la pression relative va de 0 à 12,8 kPa au fond ; la force vaut F = ρ g b H² / 2 = 11 522 N, soit 11,5 kN ; elle s'applique à H / 3 = 0,5 m au-dessus du fond](img/prp-graphe-ex.svg)

**Sur le schéma.**

- **Le triangle orange.** La pression va de 0 à la surface à 12,8 kPa au fond.
- **La flèche rouge.** Les 11,5 kN s'appliquent au tiers de la hauteur.
- **Interprétation.** C'est le poids d'une voiture de 1,2 t, appuyé surtout sur le bas de la paroi : les raidisseurs d'une cuve se placent en bas.

# Pièges classiques

> **Piège classique** : appliquer la force en $G$. Le centre de poussée est toujours plus profond que $G$. Pour la trappe de l'exercice 3, prendre $G$ au lieu de $P$ donnerait 1 237 N au verrou au lieu de 1 309 N : 5 % de moins, du mauvais côté de la sécurité.

> **Piège n°2** : compter la pression atmosphérique d'un seul côté. Si l'air agit sur la face sèche, la pression atmosphérique s'annule : on travaille en pression relative. Ajouter 1 bar sur la face mouillée de la trappe de 0,2 m² ajouterait à tort 20 kN.

> **Piège n°3** : prendre la profondeur du bord au lieu de celle du centre de gravité. Sur la trappe de l'exercice 3, $h = 1{,}2$ m au lieu de $h_G = 1{,}45$ m sous-estime la force de 17 %.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le hublot d'une cuve de lavage

Une cuve de lavage pleine d'eau porte, sur sa paroi verticale, un hublot circulaire de diamètre 300 mm, dont le centre est à 2 m sous la surface. Le hublot est tenu par 6 vis.

1. Calculer la force de l'eau sur le hublot.
2. Calculer l'écart entre le centre de poussée et le centre du hublot.
3. En supposant que les vis se partagent la force également, quelle force reprend chaque vis ?

**Solution**

1. $S = \pi \times 0{,}15^2 \approx 0{,}0707$ m² ; $F = 1\,000 \times 9{,}81 \times 2 \times 0{,}0707 \approx 1\,387$ N.

2. $I_G = \pi R^4 / 4$, donc $h_P - h_G = R^2 / (4 h_G) = 0{,}0225 / 8 \approx 2{,}81$ mm.

3. $1\,387 / 6 \approx 231$ N par vis. Le décalage de 2,81 mm charge un peu plus les vis du bas, mais si peu qu'on le néglige.

::: demonstration

**Données.** $D = 0{,}3$ m ; $h_G = 2$ m ; $\rho = 1\,000$ kg/m³ ; 6 vis.

:::: calcul Force sur le hublot
- [3] La force vaut la pression au centre fois l'aire du disque :

  $$F = \rho \, g \, h_G \, \pi R^2$$

- [4] $F = 1\,000 \times 9{,}81 \times 2 \times \pi \times 0{,}15^2 \approx 1\,387$ N.
- [1] L'eau pousse le hublot avec 1 387 N.

::::

:::: calcul Centre de poussée
- [3] Avec $I_G = \pi R^4 / 4$ et $S = \pi R^2$, l'écart se simplifie :

  $$h_P - h_G = \frac{I_G}{h_G \, S} = \frac{\pi R^4 / 4}{h_G \, \pi R^2} = \frac{R^2}{4 \, h_G}$$

- [4] $h_P - h_G = 0{,}15^2 / (4 \times 2) \approx 0{,}00281$ m.
- [1] Le centre de poussée est 2,81 mm sous le centre du hublot.

::::

**Conclusion.** Le hublot reçoit 1 387 N, appliqués 2,81 mm sous son centre ; chaque vis reprend environ 231 N.

:::

```python run
from math import pi

rho, g, diametre, profondeur, vis = 1000, 9.81, 0.3, 2.0, 6    # kg/m³, N/kg, m, m, nombre

rayon = diametre / 2
surface = pi * rayon**2
force = rho * g * profondeur * surface
ecart = (pi * rayon**4 / 4) / (profondeur * surface)
print(f"F = {force:.0f} N, écart P-G = {1000 * ecart:.2f} mm, {force / vis:.0f} N par vis")
```

![Écart entre le centre de poussée et le centre du hublot de diamètre 300 mm, en fonction de la profondeur du centre : h_P − h_G = R² / (4 h_G) ; 11,25 mm à 0,5 m, 5,63 mm à 1 m, 2,81 mm à 2 m, 1,41 mm à 4 m ; plus le hublot est profond, plus la pression est uniforme et plus P se rapproche de G](img/prp-graphe-ex1.svg)

**Sur le graphe.**

- **La courbe.** L'écart est inversement proportionnel à la profondeur.
- **Le point rouge.** À 2 m, il ne vaut que 2,81 mm.
- **Interprétation.** Pour une petite surface profonde, on peut appliquer la force au centre ; pour une grande surface près de la surface libre, jamais.

## Exercice 2 — La trappe inclinée d'une goulotte

Une trappe rectangulaire de 1 m de long et 0,8 m de large ferme le fond incliné d'une goulotte d'eau. Elle fait 60° avec l'horizontale, et son bord haut affleure la surface de l'eau.

1. Calculer la profondeur du centre de gravité de la trappe et la force de l'eau.
2. Où s'applique cette force, mesurée le long de la trappe depuis son bord haut ?

**Solution**

1. $y_G = 0{,}5$ m, $h_G = 0{,}5 \sin 60° \approx 0{,}433$ m ; $S = 0{,}8$ m² ; $F = 1\,000 \times 9{,}81 \times 0{,}433 \times 0{,}8 \approx 3\,398$ N.

2. $I_G = 0{,}8 \times 1^3 / 12 \approx 0{,}0667$ m⁴ ; $y_P = 0{,}5 + 0{,}0667 / (0{,}5 \times 0{,}8) \approx 0{,}667$ m, aux deux tiers de la longueur.

::: demonstration

**Données.** $L = 1$ m ; $b = 0{,}8$ m ; $\alpha = 60°$ ; bord haut à la surface.

:::: calcul Force sur la trappe
- [3] On repère le centre de gravité le long de la trappe, puis en profondeur :

  $$h_G = y_G \sin\alpha \qquad F = \rho \, g \, h_G \, b \, L$$

- [4] $h_G = 0{,}5 \times 0{,}866 \approx 0{,}433$ m ; $F = 1\,000 \times 9{,}81 \times 0{,}433 \times 0{,}8 \approx 3\,398$ N.
- [1] L'eau pousse la trappe avec 3 398 N, perpendiculairement à sa surface.

::::

:::: calcul Centre de poussée
- [3] On mesure le long de la trappe, avec $I_G = b L^3 / 12$ :

  $$y_P = y_G + \frac{I_G}{y_G \, S} = \frac{L}{2} + \frac{b L^3 / 12}{(L / 2) \, b L} = \frac{2 L}{3}$$

- [4] $y_P = 0{,}5 + 0{,}0667 / 0{,}4 \approx 0{,}667$ m.
- [1] La force s'applique à 0,667 m du bord haut.

::::

**Conclusion.** La trappe reçoit 3 398 N, appliqués aux deux tiers de sa longueur, à 0,667 m du bord haut.

:::

```python run
from math import sin, radians

rho, g, longueur, largeur, angle = 1000, 9.81, 1.0, 0.8, 60    # kg/m³, N/kg, m, m, degrés

y_g = longueur / 2
h_g = y_g * sin(radians(angle))
surface = longueur * largeur
force = rho * g * h_g * surface
y_p = y_g + (largeur * longueur**3 / 12) / (y_g * surface)
print(f"h_G = {h_g:.3f} m, F = {force:.0f} N, y_P = {y_p:.3f} m")
```

![Trappe rectangulaire de 1 m de long et 0,8 m de large, inclinée à 60° sur l'horizontale, son bord haut affleurant la surface de l'eau : la pression va de 0 à 8,50 kPa au bord bas, à 0,866 m de profondeur ; h_G = 0,433 m ; F = ρ g h_G S = 3 398 N, perpendiculaire à la trappe, à y_P = 0,667 m du bord haut, soit aux deux tiers de la longueur](img/prp-graphe-ex2.svg)

**Sur le schéma.**

- **Le triangle bleu.** La pression croît le long de la trappe, de 0 à 8,50 kPa.
- **La flèche rouge.** La force est perpendiculaire à la trappe et passe aux deux tiers de sa longueur.
- **Interprétation.** L'inclinaison change la force, par $\sin\alpha$, mais pas la position relative du centre de poussée.

## Exercice 3 — La trappe de vidange de la cuve de trempe (exercice pivot : choisir le verrou)

La cuve de trempe contient 1,7 m d'huile de masse volumique 870 kg/m³. Sa paroi verticale porte une trappe de vidange de 0,4 m de large et 0,5 m de haut, articulée par une charnière sur son bord haut, à 1,2 m sous la surface. Un verrou la tient fermée sur son bord bas. L'atelier dispose de verrous de 1,6 kN et de 2,5 kN, et applique un coefficient de sécurité de 1,5.

![Cuve de trempe de l'atelier : 1,7 m d'huile de masse volumique 870 kg/m³ ; dans la paroi verticale, une trappe de vidange de 0,4 m de large et 0,5 m de haut, articulée par une charnière sur son bord haut, situé à 1,2 m sous la surface ; un verrou la tient fermée sur son bord bas ; verrous disponibles : 1,6 kN ou 2,5 kN](img/prp-montage.svg)

1. Calculer la force de l'huile sur la trappe.
2. Calculer la profondeur du centre de poussée et sa distance à la charnière.
3. Calculer la force sur le verrou et sur la charnière. Quel verrou choisir ?

**Solution**

1. $h_G = 1{,}2 + 0{,}25 = 1{,}45$ m ; $S = 0{,}2$ m² ; $F = 870 \times 9{,}81 \times 1{,}45 \times 0{,}2 \approx 2\,475$ N.

2. $I_G = 0{,}4 \times 0{,}5^3 / 12 \approx 4{,}167 \times 10^{-3}$ m⁴ ; $h_P = 1{,}45 + 4{,}167 \times 10^{-3} / (1{,}45 \times 0{,}2) \approx 1{,}464$ m, soit 0,264 m sous la charnière.

3. Moments autour de la charnière : $F_{\text{verrou}} \times 0{,}5 = 2\,475 \times 0{,}264$, d'où $F_{\text{verrou}} \approx 1\,309$ N ; la charnière reprend $2\,475 - 1\,309 = 1\,166$ N. Avec la sécurité, $1{,}5 \times 1\,309 \approx 1\,963$ N : le verrou de 1,6 kN est insuffisant, on prend celui de 2,5 kN.

::: demonstration

**Données.** $\rho = 870$ kg/m³ ; $b = 0{,}4$ m ; $h = 0{,}5$ m ; bord haut à 1,2 m ; coefficient de sécurité 1,5.

:::: calcul Force de l'huile
- [3] On prend la pression au centre de gravité de la trappe :

  $$h_G = h_{\text{haut}} + \frac{h}{2} \qquad F = \rho \, g \, h_G \, b \, h$$

- [4] $h_G = 1{,}2 + 0{,}25 = 1{,}45$ m ; $F = 870 \times 9{,}81 \times 1{,}45 \times 0{,}2 \approx 2\,475$ N.
- [1] L'huile pousse la trappe avec 2 475 N.

::::

:::: calcul Centre de poussée
- [3] Le moment quadratique du rectangle donne l'écart sous $G$ :

  $$h_P = h_G + \frac{b \, h^3 / 12}{h_G \, b \, h} = h_G + \frac{h^2}{12 \, h_G}$$

- [4] $h_P = 1{,}45 + 0{,}25 / 17{,}4 \approx 1{,}45 + 0{,}0144 = 1{,}464$ m ; distance à la charnière : $1{,}464 - 1{,}2 = 0{,}264$ m.
- [1] La force s'applique 0,264 m sous la charnière.

::::

:::: calcul Verrou et charnière
- [3] On isole la trappe et on écrit les moments autour de la charnière, puis la somme des forces :

  $$F_{\text{verrou}} = F \, \frac{h_P - h_{\text{haut}}}{h} \qquad F_{\text{charnière}} = F - F_{\text{verrou}}$$

- [4] $F_{\text{verrou}} = 2\,475 \times 0{,}2644 / 0{,}5 \approx 1\,309$ N ; $F_{\text{charnière}} = 2\,475 - 1\,309 = 1\,166$ N ; avec la sécurité, $1{,}5 \times 1\,309 \approx 1\,963$ N.
- [2] Avec la force appliquée en $G$, on aurait $2\,475 \times 0{,}25 / 0{,}5 \approx 1\,237$ N : l'erreur sous-estime le verrou.
- [1] Il faut un verrou de plus de 1 963 N : le modèle de 2,5 kN.

::::

**Conclusion.** Le verrou reprend 1 309 N, 1 963 N avec la sécurité : le modèle de 1,6 kN ne suffit pas, on monte le verrou de 2,5 kN.

:::

```python run
rho, g = 870, 9.81                              # kg/m³, N/kg
largeur, hauteur, haut, securite = 0.4, 0.5, 1.2, 1.5

h_g = haut + hauteur / 2
force = rho * g * h_g * largeur * hauteur
h_p = h_g + hauteur**2 / (12 * h_g)
verrou = force * (h_p - haut) / hauteur
print(f"F = {force:.0f} N, h_P = {h_p:.3f} m, bras = {h_p - haut:.3f} m")
print(f"verrou {verrou:.0f} N, charnière {force - verrou:.0f} N, avec sécurité {securite * verrou:.0f} N")
```

![Trappe isolée : la pression de l'huile va de 10,24 kPa à la charnière à 14,51 kPa au verrou et forme un trapèze ; la force F = 2 475 N s'applique à 0,264 m sous la charnière ; l'équilibre des moments autour de la charnière donne la force du verrou, 2 475 × 0,264 / 0,5 = 1 309 N ; la charnière reprend 1 166 N](img/prp-graphe-ex3.svg)

**Sur le schéma.**

- **Le trapèze orange.** La pression va de 10,24 kPa en haut à 14,51 kPa en bas.
- **Les trois flèches.** L'huile pousse avec 2 475 N ; le verrou et la charnière retiennent 1 309 N et 1 166 N.
- **Interprétation.** Le centre de poussée est sous le milieu de la trappe : le verrou, en bas, reprend plus de la moitié de la force.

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
| Force sur un hublot ou une plaque | $F = \rho g h_G S$ | Exercice 1 |
| Placer la force | $h_P = h_G + I_G / (h_G S)$ | Exercice 3 |
| Paroi inclinée | $h_G = y_G \sin\alpha$, $y_P = y_G + I_G / (y_G S)$ | Exercice 2 |
| Dimensionner un verrou | moments autour de la charnière | Exercice 3 |
| Paroi courbe | $F_H$ sur la projection, $F_V$ = poids au-dessus | Les formules |

# Ressources et liens

- [Vidéos : force de pression sur une paroi plane, centre de poussée (YouTube)](https://www.youtube.com/results?search_query=force+de+pression+paroi+plane+centre+de+pouss%C3%A9e)
- [Vidéos : force hydrostatique sur une surface courbe (YouTube)](https://www.youtube.com/results?search_query=force+hydrostatique+surface+courbe+vanne)
- [Vidéos : hydrostatique, exercices corrigés de mécanique des fluides (YouTube)](https://www.youtube.com/results?search_query=hydrostatique+exercice+corrig%C3%A9+m%C3%A9canique+des+fluides)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
