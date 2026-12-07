---
titre: Pression et statique des fluides
niveau: intermediaire
classe: Première
tags: [premiere, fluides, pression hydrostatique, principe de Pascal, poussée d'Archimède, presse hydraulique, vérin, bar]
ordre: 1
resume: Dans un liquide au repos, la pression grandit avec la profondeur, p = p0 + ρ g h. Le principe de Pascal transmet une variation de pression à tout le fluide : une presse multiplie la force par le rapport des surfaces, F = p × S, et divise la course d'autant. La poussée d'Archimède vaut le poids du fluide déplacé, ρ g V.
---

> **Fil rouge 7 (fluides et hydraulique)** · **Vient de** : [pression d'un gaz et force d'un vérin](../fil-4-matiere-contrainte/pression-fluides.md) (2nde) · outil maths : [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) · **Sert à** : [débit et continuité](debit-continuite.md) (Tle), puis la [puissance hydraulique et les vérins](puissance-hydraulique-verins.md) (BUT), et les [forces de pression sur les parois](../fil-8-mecanique-fluides/forces-pression-parois.md) (BUT)

# Ce que la notion représente

## La pression grandit avec la profondeur

Un liquide au repos pousse sur toutes les parois qu'il touche, perpendiculairement à chacune. Sa pression ne dépend que de la **profondeur** sous la surface libre : chaque couche porte le poids des couches au-dessus d'elle. Dans une cuve d'huile, la pression relative gagne 0,088 bar par mètre ; dans l'eau, 0,098 bar.

::: facile
Un liquide pousse sur les parois de sa cuve.
Plus on descend, plus il pousse fort.
Au fond, il porte tout le liquide du dessus.
:::

## Pascal : la pression se transmet

Dans un fluide enfermé, une pression ajoutée en un point se retrouve **partout**. C'est le **principe de Pascal**, celui des presses, des crics et des freins hydrauliques. Une force de 100 N sur un piston de 1 cm² crée 10 bar ; ces 10 bar, sur un piston de 100 cm², donnent 10 000 N.

La force est multipliée par 100, mais rien n'est gratuit : quand le petit piston descend de 100 mm, le grand ne monte que de 1 mm. Le travail fourni d'un côté se retrouve de l'autre, $F_1 \, d_1 = F_2 \, d_2 = 10$ J.

![Presse hydraulique de Pascal : une force de 100 N sur un petit piston de 1 cm² crée une pression de 10 bar, qui se transmet dans tout le fluide ; sur le grand piston de 100 cm², elle donne 10 000 N ; le petit piston descend de 100 mm quand le grand monte de 1 mm](img/pst-presse.svg)

```mermaid
flowchart TB
    A["Petit piston<br/>100 N sur 1 cm²"] --> B["Pression<br/>de 10 bar"]
    B --> C["Transmise<br/>à tout le fluide"]
    C --> D["Grand piston<br/>10 000 N sur 100 cm²"]
```

> **À retenir** : une presse échange de la force contre de la course ; le travail, lui, se conserve.

::: facile
On appuie sur un petit piston.
L'huile transmet la poussée jusqu'au grand piston.
Le grand piston pousse 100 fois plus fort.
Il avance 100 fois moins loin.
:::

## Archimède : le fluide porte

Tout corps plongé dans un fluide reçoit une poussée verticale, vers le haut, égale au **poids du fluide qu'il déplace**. Un flotteur s'enfonce jusqu'à ce que cette poussée égale son poids : c'est le principe des indicateurs de niveau à flotteur dans les réservoirs.

![Poussée d'Archimède sur un flotteur : le poids P tire vers le bas, la poussée Π pousse vers le haut ; elle vaut le poids du fluide déplacé par la partie immergée, ρ g V immergé, quelle que soit la profondeur de la cuve](img/pst-archimede.svg)

::: facile
L'huile pousse un objet vers le haut.
Cette poussée vaut le poids de l'huile chassée par l'objet.
Un flotteur s'enfonce jusqu'à l'équilibre.
:::

# Les formules

## La pression hydrostatique

$$p = p_0 + \rho \, g \, h$$

**Ce que cela représente.**

- **Données.** Huile, $\rho = 900$ kg/m³ ; $g = 9{,}81$ N/kg ; profondeur $h = 3$ m ; $p_0$ est la pression atmosphérique sur la surface libre.
- **Méthode.** La pression relative, celle que lit un manomètre, vaut $\rho g h$.
- **Résultat.** $900 \times 9{,}81 \times 3 \approx 26\,500$ Pa, soit 0,265 bar.
- **Interprétation.** La pression relative est proportionnelle à la profondeur : 8 829 Pa, soit 0,088 bar, par mètre d'huile.

![Pression relative dans une cuve d'huile de masse volumique 900 kg/m³ : p = ρ g h croît de 0,088 bar par mètre ; 0,088 bar à 1 m, 0,177 bar à 2 m, 0,265 bar à 3 m sous la surface libre](img/pst-profondeur.svg)

## La force pressante et la presse

$$F = p \times S \qquad \frac{F_2}{F_1} = \frac{S_2}{S_1} = \frac{d_1}{d_2}$$

**Ce que cela représente.**

- **Données.** $F_1 = 100$ N sur $S_1 = 1$ cm² ; $S_2 = 100$ cm².
- **Méthode.** On calcule la pression, $p = F_1 / S_1$, puis la force sur le grand piston, $F_2 = p \times S_2$, en pascals et en mètres carrés.
- **Résultat.** $p = 100 / 10^{-4} = 10^6$ Pa, soit 10 bar ; $F_2 = 10^6 \times 10^{-2} = 10\,000$ N.
- **Interprétation.** La force est multipliée par le rapport des surfaces, la course est divisée par ce même rapport.

## La poussée d'Archimède

$$\Pi = \rho_{\text{fluide}} \, g \, V_{\text{immergé}}$$

**Ce que cela représente.**

- **Données.** Une sphère de 268,1 cm³ entièrement plongée dans l'huile.
- **Méthode.** On multiplie la masse volumique du fluide, $g$ et le volume immergé, en m³.
- **Résultat.** $\Pi = 900 \times 9{,}81 \times 268{,}1 \times 10^{-6} \approx 2{,}37$ N.
- **Interprétation.** La poussée dépend du volume immergé ; la profondeur où se trouve l'objet ne compte pas.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $p$ | pression, en Pa ; 1 bar = $10^5$ Pa | 120 bar dans un circuit de presse |
| $\rho$ | masse volumique du fluide, en kg/m³ | huile : 900 ; eau : 1 000 |
| $h$ | profondeur sous la surface libre, en m | 3 m pour une cuve de stockage |
| $S$ | surface du piston, en m² | Ø 100 mm : 78,54 cm² |
| $F$ | force pressante, en N | 94,2 kN pour un vérin Ø 100 à 120 bar |
| $\Pi$ | poussée d'Archimède, en N | 0,589 N sur un flotteur de 60 g |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    G["Pression d'un gaz<br/>et vérin (2nde)"] --> N["Statique<br/>des fluides (1ère)"]
    M["Proportionnalité<br/>(maths)"] --> N
    F["Forces et<br/>équilibre (fil 1)"] --> N
    N --> D["Débit et<br/>continuité (Tle)"]
    N --> H["Puissance hydraulique<br/>et vérins (BUT)"]
    click G href "../fil-4-matiere-contrainte/pression-fluides.md"
    click M href "../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md"
    click F href "../fil-1-forces-equilibre/forces-poids-equilibre.md"
    click D href "debit-continuite.md"
    click H href "puissance-hydraulique-verins.md"
```

En Seconde, la [pression d'un gaz](../fil-4-matiere-contrainte/pression-fluides.md) donnait déjà la force d'un vérin, $F = p \times S$. Ce cours ajoute le poids du liquide, la transmission de Pascal et la poussée d'Archimède, qui se traite comme une force de plus dans l'[équilibre d'un solide](../fil-1-forces-equilibre/forces-poids-equilibre.md). Toutes ces relations sont des [proportionnalités](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md).

La suite du fil met le fluide en mouvement : le [débit](debit-continuite.md) dit à quelle vitesse le vérin avance, et la [puissance hydraulique](puissance-hydraulique-verins.md) réunit pression et débit.

# Exemple travaillé

**Une presse d'atelier est alimentée à 120 bar par un vérin de diamètre 100 mm.** Quelle force délivre-t-elle ? Quelle pression suffit pour soulever une tonne ?

**Étape 1, la surface du piston.**

$$S = \frac{\pi \, D^2}{4} = \frac{\pi \times 0{,}1^2}{4} \approx 7{,}854 \times 10^{-3} \text{ m}^2 = 78{,}54 \text{ cm}^2$$

**Étape 2, la force à 120 bar.** On passe en pascals : 120 bar = $12 \times 10^6$ Pa.

$$F = p \times S = 12 \times 10^6 \times 7{,}854 \times 10^{-3} \approx 94\,200 \text{ N}$$

Le vérin pousse 94,2 kN, le poids d'environ 9,6 tonnes.

**Étape 3, la question inverse.** Une tonne pèse $1\,000 \times 9{,}81 = 9\,810$ N.

$$p = \frac{F}{S} = \frac{9\,810}{7{,}854 \times 10^{-3}} \approx 1{,}25 \times 10^6 \text{ Pa} \approx 12{,}5 \text{ bar}$$

![Force d'un vérin de diamètre 100 mm, S = 78,54 cm², en fonction de la pression : F = p S, soit 0,785 kN par bar ; 12,5 bar suffisent pour 9,81 kN, le poids d'une tonne ; à 120 bar, le vérin pousse 94,2 kN](img/pst-graphe-ex.svg)

**Sur le graphe.**

- **La droite bleue.** La force est proportionnelle à la pression : 0,785 kN par bar.
- **Le point orange.** 12,5 bar suffisent pour soulever une tonne.
- **Le point rouge.** À 120 bar, le vérin pousse 94,2 kN.
- **Interprétation.** Choisir un vérin, c'est d'abord choisir un diamètre : la pression du circuit est fixée par la centrale.

# Pièges classiques

> **Piège classique** : mélanger bar, MPa et Pa. 120 bar valent 12 MPa, soit 12 000 000 Pa. On convertit tout en pascals et en mètres carrés avant de calculer $F = p \times S$ : oublier un facteur 10 donne 9,4 kN au lieu de 94,2 kN.

> **Piège n°2** : croire que la poussée d'Archimède dépend de la profondeur. $\Pi = \rho g V$ ne dépend que du volume immergé : à 1 m ou à 10 m de fond, un objet entièrement plongé reçoit la même poussée. Seule la pression sur ses parois augmente.

> **Piège n°3** : mesurer $h$ depuis le fond. Dans $p = \rho g h$, $h$ est la profondeur sous la surface libre, en mètres. Dans un circuit fermé à 120 bar, la colonne d'huile ajoute moins de 0,1 bar par mètre : elle est négligeable devant la pression de la pompe.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le flotteur de niveau

Un flotteur sphérique de diamètre 80 mm et de masse 60 g flotte sur de l'huile, $\rho = 900$ kg/m³.

1. Écrire la condition d'équilibre du flotteur.
2. Calculer le volume immergé.
3. Quelle fraction de la sphère est immergée ?

**Solution**

1. À l'équilibre, la poussée égale le poids : $\rho \, g \, V_{\text{imm}} = m \, g$.

2. $V_{\text{imm}} = m / \rho = 0{,}060 / 900 \approx 6{,}67 \times 10^{-5}$ m³, soit 66,7 cm³.

3. Le volume de la sphère vaut $4 \pi r^3 / 3 \approx 268{,}1$ cm³ ; la fraction vaut $66{,}7 / 268{,}1 \approx 24{,}9$ %, environ un quart.

::: demonstration

**Données.** $m = 0{,}060$ kg ; $\rho = 900$ kg/m³ ; rayon $r = 4$ cm.

:::: calcul Volume immergé
- [3] L'équilibre s'écrit, puis on simplifie par $g$ :

  $$\rho \, g \, V_{\text{imm}} = m \, g \quad \Longrightarrow \quad V_{\text{imm}} = \frac{m}{\rho}$$

- [4] $V_{\text{imm}} = 0{,}060 / 900 \approx 6{,}67 \times 10^{-5}$ m³ $= 66{,}7$ cm³.
- [1] Le flotteur déplace 66,7 cm³ d'huile.

::::

:::: calcul Fraction immergée
- [3] Le volume d'une sphère vaut :

  $$V = \frac{4}{3} \, \pi \, r^3$$

- [4] $V = 4 \times \pi \times 4^3 / 3 \approx 268{,}1$ cm³ et $66{,}7 / 268{,}1 \approx 0{,}249$.
- [1] La sphère est immergée à 24,9 %.

::::

**Conclusion.** Le flotteur s'enfonce de 66,7 cm³, soit 24,9 % de son volume, environ un quart.

:::

```python run
from math import pi

masse, rho = 0.060, 900            # kg, kg/m³
rayon = 4                          # en cm

v_immerge = masse / rho * 1e6      # en cm³
v_sphere = 4 / 3 * pi * rayon**3
print(f"volume immergé : {v_immerge:.1f} cm³ sur {v_sphere:.1f} cm³, soit {100 * v_immerge / v_sphere:.1f} %")
```

![Flotteur sphérique de 60 g dans l'huile : la poussée Π = ρ g V croît avec le volume immergé ; elle égale le poids, 0,589 N, pour 66,7 cm³, soit 24,9 % des 268,1 cm³ de la sphère](img/pst-graphe-ex1.svg)

**Sur le graphe.**

- **La droite bleue.** La poussée croît proportionnellement au volume immergé.
- **La droite rouge.** Le poids du flotteur, 0,589 N, reste le même.
- **Le point orange.** L'équilibre est au croisement, pour 66,7 cm³.
- **Interprétation.** Entièrement plongée, la sphère recevrait 2,37 N : quatre fois son poids, elle remonte.

## Exercice 2 — Le manomètre du fond de cuve

Une cuve ouverte de 3 m de haut contient de l'huile, $\rho = 900$ kg/m³. Un manomètre placé au fond lit 0,25 bar.

1. Quelle pression lirait-il si la cuve était pleine ?
2. Quelle est la hauteur d'huile au-dessus du manomètre ?

**Solution**

1. $\rho g h = 900 \times 9{,}81 \times 3 \approx 26\,500$ Pa, soit 0,265 bar.

2. $h = p / (\rho g) = 25\,000 / 8\,829 \approx 2{,}83$ m : la cuve est remplie à 94 % de sa hauteur. Le manomètre mesure le niveau : c'est le principe des capteurs de niveau hydrostatiques.

::: demonstration

**Données.** $\rho = 900$ kg/m³ ; $g = 9{,}81$ N/kg ; hauteur de cuve 3 m ; lecture 0,25 bar = 25 000 Pa.

:::: calcul Cuve pleine
- [3] La pression relative au fond vaut :

  $$p = \rho \, g \, h$$

- [4] $p = 900 \times 9{,}81 \times 3 \approx 26\,490$ Pa.
- [1] Cuve pleine, le manomètre lirait 0,265 bar.

::::

:::: calcul Hauteur d'huile
- [3] On isole la hauteur :

  $$h = \frac{p}{\rho \, g}$$

- [4] $h = 25\,000 / (900 \times 9{,}81) = 25\,000 / 8\,829 \approx 2{,}83$ m.
- [1] L'huile monte à 2,83 m au-dessus du manomètre.

::::

**Conclusion.** Pleine, la cuve donnerait 0,265 bar ; la lecture de 0,25 bar correspond à 2,83 m d'huile.

:::

```python run
rho, g = 900, 9.81
hauteur_cuve = 3          # en m
lecture = 0.25e5          # en Pa

print(f"cuve pleine : {rho * g * hauteur_cuve / 1e5:.3f} bar")
print(f"niveau : {lecture / (rho * g):.2f} m")
```

![Manomètre au fond d'une cuve d'huile de 3 m : cuve pleine, il lirait ρ g h = 0,265 bar ; il lit 0,25 bar, donc le niveau d'huile est à h = 2,83 m au-dessus du capteur](img/pst-graphe-ex2.svg)

**Sur le graphe.**

- **La droite bleue.** La lecture du manomètre est proportionnelle au niveau d'huile.
- **Le point rouge.** 0,25 bar correspondent à 2,83 m.
- **Interprétation.** On lit le graphe à l'envers : la pression donne le niveau, sans voir l'intérieur de la cuve.

## Exercice 3 — La presse d'atelier (exercice pivot : sortie et rentrée du vérin)

La presse de l'exemple travaillé a un vérin double effet de diamètre 100 mm, avec une tige de diamètre 56 mm et une course de 200 mm. Le circuit est à 120 bar.

![Presse d'atelier : un vérin double effet de diamètre 100 mm, tige de 56 mm, alimenté à 120 bar, pousse sur la pièce en extension par la face pleine et rentre par la face annulaire ; course 200 mm](img/pst-montage.svg)

1. Calculer la force en extension.
2. En rentrée, l'huile pousse sur la face annulaire, autour de la tige. Calculer sa surface et la force de rentrée.
3. Quel volume d'huile faut-il fournir pour chaque course ?

**Solution**

1. $F = 12 \times 10^6 \times 7{,}854 \times 10^{-3} \approx 94\,200$ N.

2. $S_{\text{ann}} = \pi (0{,}1^2 - 0{,}056^2) / 4 \approx 5{,}391 \times 10^{-3}$ m², soit 53,91 cm² ; $F = 12 \times 10^6 \times 5{,}391 \times 10^{-3} \approx 64\,700$ N, 31 % de moins qu'en extension.

3. Extension : $78{,}54 \times 20 \approx 1\,571$ cm³, soit 1,57 L ; rentrée : $53{,}91 \times 20 \approx 1\,078$ cm³, soit 1,08 L.

::: demonstration

**Données.** $p = 12 \times 10^6$ Pa ; $D = 0{,}100$ m ; $d = 0{,}056$ m ; course 20 cm.

:::: calcul Force en extension
- [3] Sur la face pleine :

  $$F_{\text{sortie}} = p \, \frac{\pi \, D^2}{4}$$

- [4] $F = 12 \times 10^6 \times 7{,}854 \times 10^{-3} \approx 94\,250$ N.
- [1] En extension, le vérin pousse 94,2 kN.

::::

:::: calcul Force en rentrée
- [3] Sur la face annulaire :

  $$F_{\text{rentrée}} = p \, \frac{\pi \left(D^2 - d^2\right)}{4}$$

- [4] $S_{\text{ann}} = \pi \times (0{,}01 - 0{,}003\,136) / 4 \approx 5{,}391 \times 10^{-3}$ m² et $F = 12 \times 10^6 \times 5{,}391 \times 10^{-3} \approx 64\,690$ N.
- [2] Rapport : $64{,}7 / 94{,}2 \approx 0{,}686$.
- [1] En rentrée, le vérin tire 64,7 kN, 31 % de moins.

::::

:::: calcul Volumes d'huile
- [3] Le volume balayé vaut la surface fois la course :

  $$V = S \times d$$

- [4] $78{,}54 \times 20 \approx 1\,571$ cm³ et $53{,}91 \times 20 \approx 1\,078$ cm³.
- [1] Il faut 1,57 L pour sortir la tige et 1,08 L pour la rentrer.

::::

**Conclusion.** À 120 bar, le vérin pousse 94,2 kN en extension et tire 64,7 kN en rentrée ; chaque aller-retour demande 1,57 L puis 1,08 L d'huile.

:::

```python run
from math import pi

pression = 120e5                    # en Pa
piston, tige, course = 0.100, 0.056, 0.200   # en m

s_pleine = pi * piston**2 / 4
s_annulaire = pi * (piston**2 - tige**2) / 4
for nom, surface in (("extension", s_pleine), ("rentrée", s_annulaire)):
    print(f"{nom} : S = {surface * 1e4:.2f} cm², F = {pression * surface / 1000:.1f} kN, V = {surface * course * 1000:.2f} L")
```

![Forces du vérin de la presse à 120 bar : en extension, sur la face pleine de 78,54 cm², 94,2 kN ; en rentrée, sur la face annulaire de 53,91 cm², 64,7 kN, soit 31 % de moins ; volume d'huile pour la course de 200 mm : 1,57 L en extension, 1,08 L en rentrée](img/pst-graphe-ex3.svg)

**Sur le graphe.**

- **La barre bleue.** En extension, toute la face du piston travaille : 94,2 kN.
- **La barre orange.** En rentrée, la tige masque une partie de la face : 64,7 kN.
- **Interprétation.** Un vérin simple tige est asymétrique : on le choisit pour l'effort le plus exigeant, et on vérifie l'autre sens.

# Ce qu'il faut retenir

- La pression d'un liquide au repos grandit avec la profondeur sous la surface libre.
  - $\boldsymbol{p = p_0 + \rho \, g \, h}$
- La pression multipliée par la surface donne la force ; une presse multiplie la force par le rapport des surfaces.
  - $\boldsymbol{F = p \times S}$
  - $\boldsymbol{\dfrac{F_2}{F_1} = \dfrac{S_2}{S_1}}$
- La poussée d'Archimède vaut le poids du fluide déplacé.
  - $\boldsymbol{\Pi = \rho \, g \, V_{\text{immergé}}}$
- On calcule toujours en pascals et en mètres carrés.
  - $\boldsymbol{1 \text{ bar} = 10^5 \text{ Pa}}$

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer la force d'un vérin | $F = p \times S$, $S = \pi D^2 / 4$ | Exemple travaillé |
| Trouver la pression nécessaire | $p = F / S$ | Exemple travaillé |
| Calculer la pression d'une colonne | $p = \rho g h$, sous la surface libre | Exercice 2 |
| Faire flotter un objet | $\rho g V_{\text{imm}} = m g$ | Exercice 1 |
| Calculer la force de rentrée | $S = \pi (D^2 - d^2) / 4$ | Exercice 3 |

# Ressources et liens

- [Vidéos : pression hydrostatique p = ρ g h (YouTube)](https://www.youtube.com/results?search_query=pression+hydrostatique+%CF%81gh+cours+premi%C3%A8re)
- [Vidéos : principe de Pascal et presse hydraulique (YouTube)](https://www.youtube.com/results?search_query=principe+de+Pascal+presse+hydraulique)
- [Vidéos : poussée d'Archimède, exercices (YouTube)](https://www.youtube.com/results?search_query=pouss%C3%A9e+d%27Archim%C3%A8de+exercice+corrig%C3%A9)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
