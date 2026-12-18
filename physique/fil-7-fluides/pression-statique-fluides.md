---
id: Timmy-PHY-FLU-PSTA-001
titre: Pression et statique des fluides
niveau: intermediaire
classe: Première
tags: [premiere, fluides, pression hydrostatique, principe de Pascal, poussée d'Archimède, presse hydraulique, vérin, bar]
ordre: 1
resume: Dans un liquide au repos, la pression grandit avec la profondeur, p = p0 + ρ g h. Le principe de Pascal transmet une variation de pression à tout le fluide : une presse multiplie la force par le rapport des surfaces, F = p × S, et divise la course d'autant. La poussée d'Archimède vaut le poids du fluide déplacé, ρ g V.
---

> **Fil rouge 7 (fluides et hydraulique)** · **Vient de** : [pression d'un gaz et force d'un vérin](../fil-4-matiere-contrainte/pression-fluides.md) (2nde) · outil maths : [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) · **Sert à** : [débit et continuité](debit-continuite.md) (Tle), puis la [puissance hydraulique et les vérins](puissance-hydraulique-verins.md) (BUT), et les [forces de pression sur les parois](../fil-8-mecanique-fluides/forces-pression-parois.md) (BUT)

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · « Mouvement et interactions », partie « Description d'un fluide au repos » : pression, forces pressantes F = P × S, loi fondamentale de la statique des fluides

# Ce que la notion représente

**Place dans les programmes.** Dans la voie générale, le programme de physique-chimie de Première (partie « Description d'un fluide au repos ») étudie la masse volumique, la pression, les forces pressantes, $F = P \times S$ pour une surface plane, et la loi fondamentale de la statique des fluides, $P_2 - P_1 = \rho \, g \, (z_1 - z_2)$ pour un fluide incompressible au repos ; le programme note $P$ la pression et $z$ l'altitude, ce cours note $p$ la pression et $h$ la profondeur. Le principe de Pascal n'est pas nommé dans les programmes de physique-chimie du lycée : ce cours le présente comme une conséquence de cette loi. La poussée d'Archimède est au programme de Terminale de la voie générale, qui en explique l'origine qualitativement : ce cours en emploie la formule en avance.

## La pression grandit avec la profondeur

<!-- zone-niveau pression-profondeur : 3ème → Première -->
::: niveau 3ème
Un liquide au repos pousse sur toutes les parois qu'il touche : le fond et les côtés d'une cuve, ou la membrane d'un capteur. Cette action s'exerce **perpendiculairement** à chaque paroi, et la force est d'autant plus grande que la paroi est grande. Pour comparer deux situations, on calcule la force qui s'exerce sur une surface de 1 m² : c'est la **pression**, notée $p$. Elle s'exprime en pascals (Pa) : 1 Pa correspond à une force de 1 N sur 1 m². À l'atelier, on emploie aussi le bar : 1 bar = 100 000 Pa.

La pression d'un liquide ne dépend que de la **profondeur** sous la surface libre, la surface du liquide en contact avec l'air : chaque couche de liquide porte le poids des couches au-dessus d'elle. Exemple du cours : 1 m³ d'huile a une masse de 900 kg ; on dit que sa masse volumique vaut 900 kg/m³. À 1 m sous la surface, une plaque de 1 m² porte une colonne d'huile de 1 m³, donc de 900 kg, dont le poids vaut $P = m \times g = 900 \times 9{,}81 = 8\,829$ N. La pression due à l'huile y vaut donc 8 829 Pa, ≈ 0,088 bar. Sous 2 m, elle double, ≈ 0,177 bar ; au fond d'une cuve de 3 m, elle triple, ≈ 0,265 bar : elle est proportionnelle à la profondeur. Dans l'eau, dont 1 m³ a une masse de 1 000 kg, elle gagne 9 810 Pa, ≈ 0,098 bar, par mètre.

À cette pression due au liquide s'ajoute celle de l'air sur la surface libre, la pression atmosphérique. Un manomètre d'atelier indique seulement l'écart avec la pression de l'air, la partie due au liquide : on l'appelle la pression relative. Au lycée, la pression d'un fluide et la loi qui relie sa variation à la profondeur sont au programme de physique-chimie de Première dans la voie générale, de Terminale en STI2D.
:::

::: niveau Seconde
Un liquide au repos agit sur toutes les parois qu'il touche. Sur une paroi plane, on modélise cette action par une force perpendiculaire à la paroi, dirigée vers elle ; à une profondeur donnée, sa valeur est proportionnelle à la surface de la paroi. La valeur de cette force par mètre carré s'appelle la **pression** : $p = F / S$, en pascals (Pa), avec 1 Pa = 1 N/m² et 1 bar = $10^5$ Pa. La pression d'un fluide n'est pas au programme de Seconde : elle est étudiée en Première dans la voie générale (en Terminale en STI2D), où la force exercée par un fluide sur une paroi est appelée force pressante.

La pression d'un liquide ne dépend que de la **profondeur** sous la surface libre : chaque couche de liquide porte le poids des couches au-dessus d'elle. Exemple du cours : la masse volumique de l'huile vaut $\rho = 900$ kg/m³. À 1 m sous la surface, une plaque de 1 m² porte une colonne d'huile de volume 1 m³ et de masse 900 kg, dont le poids vaut $900 \times 9{,}81 = 8\,829$ N ; la pression due à l'huile vaut donc 8 829 Pa, ≈ 0,088 bar. Sous une profondeur $h$, la colonne a une masse $\rho \times h$ par mètre carré : la pression due au liquide vaut $\rho \times g \times h$, proportionnelle à la profondeur, ≈ 0,265 bar au fond d'une cuve de 3 m. Dans l'eau, $\rho = 1\,000$ kg/m³, elle gagne 9 810 Pa, ≈ 0,098 bar, par mètre.

La pression totale ajoute à cette valeur la pression atmosphérique $p_0$, celle de l'air sur la surface libre. Un manomètre d'atelier indique l'écart avec $p_0$ : c'est la pression relative. La relation entre la variation de pression et la différence de profondeur, appelée loi fondamentale de la statique des fluides, est énoncée en Première dans la voie générale, en Terminale en STI2D.
:::

::: niveau Première
Un liquide au repos pousse sur toutes les parois qu'il touche, perpendiculairement à chacune. Sa pression ne dépend que de la **profondeur** sous la surface libre : chaque couche porte le poids des couches au-dessus d'elle. Dans une cuve d'huile, la pression relative gagne ≈ 0,088 bar par mètre ; dans l'eau, ≈ 0,098 bar.
:::

::: facile
Un liquide pousse sur les parois de sa cuve.
Plus on descend, plus il pousse fort.
Au fond, il porte tout le liquide du dessus.
:::

## Pascal : la pression se transmet

<!-- zone-niveau principe-pascal : 3ème → Première -->
::: niveau 3ème
Une presse hydraulique est un récipient fermé, rempli d'huile, muni de deux pistons : un petit, de surface 1 cm², et un grand, de surface 100 cm². On appuie sur le petit piston avec une force de 100 N. Cette force est répartie sur 1 cm², c'est-à-dire 0,0001 m² : elle crée dans l'huile une pression de $100 \div 0{,}0001 = 1\,000\,000$ Pa, soit 10 bar. Autrement dit, chaque centimètre carré du piston reçoit 100 N.

L'huile enfermée transmet cette pression **partout** : chaque centimètre carré du grand piston reçoit lui aussi 100 N. Comme le grand piston mesure 100 cm², il reçoit $100 \times 100 = 10\,000$ N. C'est le **principe de Pascal**, du nom du savant Blaise Pascal ; il fait fonctionner les presses, les crics et les freins hydrauliques. On néglige ici le poids de l'huile : quelques centimètres d'huile ajoutent bien moins de 0,1 bar, très peu devant 10 bar. Le nom « principe de Pascal » n'apparaît pas dans les programmes de physique-chimie du lycée : cette transmission découle de la loi de la statique des fluides, étudiée en Première dans la voie générale, en Terminale en STI2D.
:::

::: niveau Seconde
Dans un fluide enfermé et au repos, une augmentation de pression en un point se transmet à **tout** le fluide : c'est le **principe de Pascal**, celui des presses, des crics et des freins hydrauliques. La pression, valeur de la force par unité de surface, n'est pas au programme de Seconde ; elle est étudiée en Première dans la voie générale (en Terminale en STI2D), et le principe de Pascal, qui n'est pas nommé dans les programmes de physique-chimie du lycée, découle de la loi de la statique des fluides.

Exemple du cours : une force de valeur $F_1 = 100$ N s'exerce sur un petit piston de surface $S_1 = 1$ cm² $= 10^{-4}$ m². Elle crée dans l'huile une pression $p = F_1 / S_1 = 100 / 10^{-4} = 10^6$ Pa, soit 10 bar. Transmise jusqu'au grand piston, de surface $S_2 = 100$ cm² $= 10^{-2}$ m², elle y exerce une force de valeur $F_2 = p \times S_2 = 10^6 \times 10^{-2} = 10\,000$ N, perpendiculaire au piston. Le poids de l'huile est négligé : quelques centimètres d'huile ajoutent bien moins de 0,1 bar.
:::

::: niveau Première
Dans un fluide enfermé, une pression ajoutée en un point se retrouve **partout**. C'est le **principe de Pascal**, celui des presses, des crics et des freins hydrauliques. Une force de 100 N sur un piston de 1 cm² crée 10 bar ; ces 10 bar, sur un piston de 100 cm², donnent 10 000 N.
:::

<!-- zone-niveau travail-presse : 3ème → Première -->
::: niveau 3ème
La force est multipliée par 100, mais rien n'est gratuit. L'huile ne se comprime presque pas : le volume qu'elle quitte d'un côté se retrouve de l'autre. Quand le petit piston, de 1 cm², descend de 100 mm, c'est-à-dire 10 cm, il chasse $1 \times 10 = 10$ cm³ d'huile. Ces 10 cm³ passent sous le grand piston, de 100 cm², qui monte seulement de $10 \div 100 = 0{,}1$ cm, soit 1 mm.

Multiplions chaque force par le déplacement de son piston, en mètres : $100 \times 0{,}1 = 10$ du côté du petit piston, et $10\,000 \times 0{,}001 = 10$ du côté du grand. Le résultat est le même, 10 joules (J), l'unité de l'énergie : dans une presse idéale, sans frottement, l'énergie fournie au petit piston se retrouve entière sur le grand. Ce produit d'une force par un déplacement s'appelle le **travail** de la force ; au lycée, il est étudié en physique-chimie de Première.
:::

::: niveau Seconde
La force est multipliée par 100, mais rien n'est gratuit. L'huile est quasiment incompressible : le volume qui quitte le petit cylindre entre dans le grand. Quand le petit piston descend de $d_1 = 100$ mm, il déplace $1 \times 10 = 10$ cm³ d'huile ; le grand piston, de 100 cm², ne monte que de $d_2 = 10 / 100 = 0{,}1$ cm, soit 1 mm : la course est divisée par le rapport des surfaces.

Le produit de la valeur d'une force par le déplacement de son point d'application, quand ils ont la même direction et le même sens, s'appelle le **travail** de la force, en joules (J). Ici, $F_1 \, d_1 = 100 \times 0{,}1 = 10$ J et $F_2 \, d_2 = 10\,000 \times 0{,}001 = 10$ J : sans frottement, le travail fourni d'un côté se retrouve de l'autre. Le travail d'une force n'est pas au programme de Seconde : il est défini en Première, dans le cas général, par le produit scalaire du vecteur force et du vecteur déplacement.
:::

::: niveau Première
La force est multipliée par 100, mais rien n'est gratuit : quand le petit piston descend de 100 mm, le grand ne monte que de 1 mm. Le travail fourni d'un côté se retrouve de l'autre, $F_1 \, d_1 = F_2 \, d_2 = 10$ J.
:::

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

<!-- zone-niveau poussee-archimede : 3ème → Première -->
::: niveau 3ème
Un objet plongé dans un liquide subit une action du liquide, que l'on modélise par une force : verticale, dirigée vers le haut, appelée **poussée d'Archimède**. Sa valeur est égale au **poids du liquide que l'objet chasse**, c'est-à-dire du liquide qui occuperait la place de la partie plongée.

Exemple du cours (exercice 2) : un flotteur sphérique de 60 g et de volume ≈ 268,1 cm³ est posé sur de l'huile. Son poids vaut $P = m \times g = 0{,}060 \times 9{,}81 \approx 0{,}589$ N. Il s'enfonce jusqu'à ce que la poussée ait la même valeur que son poids : les deux forces ont alors la même direction, des sens opposés et la même valeur, elles se compensent, et le flotteur reste immobile (cette règle est énoncée en Seconde sous le nom de principe d'inertie). Il doit donc chasser 60 g d'huile ; comme 1 cm³ d'huile a une masse de 0,9 g, cela représente $60 \div 0{,}9 \approx 66{,}7$ cm³, ≈ un quart de son volume. Entièrement enfoncé, il chasserait ≈ 241 g d'huile et recevrait une poussée ≈ 2,37 N, ≈ 4 fois son poids : lâché au fond de la cuve, il remonte. C'est ainsi que fonctionnent les indicateurs de niveau à flotteur des réservoirs. Au lycée, la poussée d'Archimède est au programme de physique-chimie de Terminale de la voie générale.
:::

::: niveau Seconde
Un objet plongé dans un fluide subit une action du fluide modélisée par une force $\vec{\Pi}$, la **poussée d'Archimède** : verticale, vers le haut, de valeur égale au **poids du fluide déplacé**. Si $V_{\text{imm}}$ est le volume de la partie immergée et $\rho$ la masse volumique du fluide, la masse de fluide déplacé vaut $\rho \times V_{\text{imm}}$ et $\Pi = \rho \times V_{\text{imm}} \times g$. La poussée d'Archimède n'est pas au programme de Seconde : la Terminale de la voie générale en explique l'origine, et ce cours en emploie la formule en avance.

Exemple du cours (exercice 2) : un flotteur de masse 60 g flotte sur de l'huile, $\rho = 900$ kg/m³. Il est immobile : d'après le principe d'inertie, les forces qui s'exercent sur lui se compensent, $\vec{P} + \vec{\Pi} = \vec{0}$. La poussée a donc la valeur du poids, $P = m \times g = 0{,}060 \times 9{,}81 \approx 0{,}589$ N, et le flotteur s'enfonce jusqu'à déplacer 60 g d'huile : $V_{\text{imm}} = m / \rho = 0{,}060 / 900 \approx 6{,}67 \times 10^{-5}$ m³, soit ≈ 66,7 cm³, ≈ un quart de ses ≈ 268,1 cm³. Entièrement plongé, il recevrait $\Pi \approx 2{,}37$ N, ≈ 4 fois son poids : il remonte. C'est le principe des indicateurs de niveau à flotteur dans les réservoirs.
:::

::: niveau Première
Tout corps plongé dans un fluide reçoit une poussée verticale, vers le haut, égale au **poids du fluide qu'il déplace**. Un flotteur s'enfonce jusqu'à ce que cette poussée égale son poids : c'est le principe des indicateurs de niveau à flotteur dans les réservoirs.
:::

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
- **Méthode.** La pression relative, celle que lit un manomètre, vaut $p - p_0 = \rho g h$.
- **Résultat.** $p - p_0 = 900 \times 9{,}81 \times 3 \approx 26\,500$ Pa, soit ≈ 0,265 bar.
- **Interprétation.** La pression relative est proportionnelle à la profondeur : 8 829 Pa, soit ≈ 0,088 bar, par mètre d'huile.

![Pression relative dans une cuve d'huile de masse volumique 900 kg/m³ : p = ρ g h croît de ≈ 0,088 bar par mètre ; ≈ 0,088 bar à 1 m, ≈ 0,177 bar à 2 m, ≈ 0,265 bar à 3 m sous la surface libre](img/pst-profondeur.svg)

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

- **Données.** Une sphère de ≈ 268,1 cm³ entièrement plongée dans l'huile.
- **Méthode.** On multiplie la masse volumique du fluide, $g$ et le volume immergé, en m³ : $V_{\text{immergé}} = 268{,}1 \text{ cm}^3 = 268{,}1 \times 10^{-6} \text{ m}^3$.
- **Résultat.** $\Pi = 900 \times 9{,}81 \times 268{,}1 \times 10^{-6} \approx 2{,}37$ N.
- **Interprétation.** La poussée dépend du volume immergé ; la profondeur où se trouve l'objet ne compte pas.

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $p$ | pression, en Pa ; 1 bar = $10^5$ Pa | 120 bar dans un circuit de presse |
| $\rho$ | masse volumique du fluide, en kg/m³ | huile : 900 ; eau : 1 000 |
| $h$ | profondeur sous la surface libre, en m | 3 m pour une cuve de stockage |
| $S$ | surface du piston, en m² | Ø 100 mm : ≈ 78,54 cm² |
| $F$ | force pressante, en N | ≈ 94,2 kN pour un vérin Ø 100 à 120 bar |
| $\Pi$ | poussée d'Archimède, en N | ≈ 0,589 N sur un flotteur de 60 g |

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

Dans le cours de Seconde de ce site, la [pression d'un gaz](../fil-4-matiere-contrainte/pression-fluides.md) donnait déjà la force d'un vérin, $F = p \times S$. Ce cours ajoute le poids du liquide, la transmission de Pascal et la poussée d'Archimède, qui se traite comme une force de plus dans l'[équilibre d'un solide](../fil-1-forces-equilibre/forces-poids-equilibre.md). Toutes ces relations sont des [proportionnalités](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md).

La suite du fil met le fluide en mouvement : le [débit](debit-continuite.md) dit à quelle vitesse le vérin avance, et la [puissance hydraulique](puissance-hydraulique-verins.md) réunit pression et débit.

# Exemple travaillé

**Une presse d'atelier est alimentée à 120 bar par un vérin de diamètre 100 mm.** Quelle force délivre-t-elle ? Quelle pression suffit pour soulever une tonne ?

**Étape 1, la surface du piston.**

$$S = \frac{\pi \, D^2}{4} = \frac{\pi \times 0{,}1^2}{4} \approx 7{,}854 \times 10^{-3} \text{ m}^2 = 78{,}54 \text{ cm}^2$$

**Étape 2, la force à 120 bar.** On passe en pascals : 120 bar = $12 \times 10^6$ Pa.

$$F = p \times S = 12 \times 10^6 \times 7{,}854 \times 10^{-3} \approx 94\,200 \text{ N}$$

Le vérin pousse ≈ 94,2 kN, le poids d'environ 9,6 tonnes.

**Étape 3, la question inverse.** Une tonne pèse $1\,000 \times 9{,}81 = 9\,810$ N.

$$p = \frac{F}{S} = \frac{9\,810}{7{,}854 \times 10^{-3}} \approx 1{,}25 \times 10^6 \text{ Pa} \approx 12{,}5 \text{ bar}$$

![Force d'un vérin de diamètre 100 mm, S ≈ 78,54 cm², en fonction de la pression : F = p S, soit ≈ 0,785 kN par bar ; ≈ 12,5 bar suffisent pour 9,81 kN, le poids d'une tonne ; à 120 bar, le vérin pousse ≈ 94,2 kN](img/pst-graphe-ex.svg)

**Sur le graphe.**

- **La droite bleue.** La force est proportionnelle à la pression : ≈ 0,785 kN par bar.
- **Le point orange.** ≈ 12,5 bar suffisent pour soulever une tonne.
- **Le point rouge.** À 120 bar, le vérin pousse ≈ 94,2 kN.
- **Interprétation.** Choisir un vérin, c'est d'abord choisir un diamètre : la pression du circuit est fixée par la centrale.

# Pièges classiques

> **Piège classique** : mélanger bar, MPa et Pa. 120 bar valent 12 MPa, soit 12 000 000 Pa. On convertit tout en pascals et en mètres carrés avant de calculer $F = p \times S$ : oublier un facteur 10 donne ≈ 9,4 kN au lieu de ≈ 94,2 kN.

> **Piège n°2** : croire que la poussée d'Archimède dépend de la profondeur. $\Pi = \rho g V$ ne dépend que du volume immergé : à 1 m ou à 10 m de fond, un objet entièrement plongé reçoit la même poussée. Seule la pression sur ses parois augmente.

> **Piège n°3** : mesurer $h$ depuis le fond. Dans $p = \rho g h$, $h$ est la profondeur sous la surface libre, en mètres. Dans un circuit fermé à 120 bar, la colonne d'huile ajoute moins de 0,1 bar par mètre : elle est négligeable devant la pression de la pompe.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le fond d'une cuve d'eau

**Difficulté : 1/5**

**Énoncé.** Une cuve ouverte de liquide de refroidissement, assimilé à de l'eau, $\rho = 1\,000$ kg/m³, est remplie sur 2 m de hauteur. On prend $g = 9{,}81$ N/kg et une pression atmosphérique $p_0 = 101\,300$ Pa.

1. Calculer la pression relative au fond de la cuve, en pascals puis en bars.
2. Calculer la pression absolue au fond.

**Solution**

1. **Relative.** $\rho g h = 1\,000 \times 9{,}81 \times 2 = 19\,620$ Pa, soit ≈ 0,196 bar.
2. **Absolue.** $p = 101\,300 + 19\,620 = 120\,920$ Pa, soit ≈ 1,21 bar.

::: demonstration

**Données.** $\rho = 1\,000$ kg/m³ ; $g = 9{,}81$ N/kg ; $h = 2$ m ; $p_0 = 101\,300$ Pa.

**On cherche.** La pression relative et la pression absolue au fond de la cuve.

**Raisonnement.** Démonstration directe : on applique la loi de l'hydrostatique, $p = p_0 + \rho g h$.

**Étape 1, pression relative.**

$$p - p_0 = \rho \, g \, h = 1\,000 \times 9{,}81 \times 2 = 19\,620 \text{ Pa}$$

Avec 1 bar = $10^5$ Pa, cela fait ≈ 0,196 bar.

**Étape 2, pression absolue.**

$$p = p_0 + \rho \, g \, h = 101\,300 + 19\,620 = 120\,920 \text{ Pa}$$

**Conclusion.** Un manomètre au fond lit environ 0,196 bar ; la pression absolue vaut 120 920 Pa, soit environ 1,21 bar.

:::

```python run
DENSITY = 1000          # kg/m³
GRAVITY = 9.81          # N/kg
HEIGHT_M = 2
ATMOSPHERE_PA = 101_300


def fr(value, digits=0):
    return f"{value:.{digits}f}".replace(".", ",")


relative = DENSITY * GRAVITY * HEIGHT_M
absolute = ATMOSPHERE_PA + relative
print(f"pression relative : {fr(relative)} Pa, soit {fr(relative / 1e5, 3)} bar")
print(f"pression absolue : {fr(absolute)} Pa, soit {fr(absolute / 1e5, 2)} bar")
```

![Exercice 1 : pression relative dans la cuve d'eau en fonction de la profondeur, p = 9 810 × h ; 19 620 Pa, soit ≈ 0,196 bar, au fond, à 2 m](img/pst-cuve-eau.svg)

**Sur le graphe.**

- **La droite bleue.** La pression relative croît de 9 810 Pa par mètre de profondeur.
- **Le point du fond.** À 2 m, elle vaut 19 620 Pa.
- **Interprétation.** Il faudrait environ 10 m d'eau pour ajouter 1 bar : c'est pourquoi les cuves d'atelier restent à faible pression.

## Exercice 2 — Le flotteur de niveau

**Difficulté : 2/5**

Un flotteur sphérique de diamètre 80 mm et de masse 60 g flotte sur de l'huile, $\rho = 900$ kg/m³.

1. Écrire la condition d'équilibre du flotteur.
2. Calculer le volume immergé.
3. Quelle fraction de la sphère est immergée ?

**Solution**

1. À l'équilibre, la poussée égale le poids : $\rho \, g \, V_{\text{imm}} = m \, g$.

2. $V_{\text{imm}} = m / \rho = 0{,}060 / 900 \approx 6{,}67 \times 10^{-5}$ m³, soit ≈ 66,7 cm³.

3. Le volume de la sphère vaut $4 \pi r^3 / 3 \approx 268{,}1$ cm³ ; la fraction vaut $66{,}7 / 268{,}1 \approx 24{,}9$ %, environ un quart.

::: demonstration

**Données.** $m = 0{,}060$ kg ; $\rho = 900$ kg/m³ ; rayon $r = 4$ cm.

:::: calcul Volume immergé
- [3] Le flotteur est immobile : d'après le principe d'inertie, la poussée d'Archimède compense son poids, $\Pi = m \, g$. Avec $\Pi = \rho \, g \, V_{\text{imm}}$, on simplifie par $g$ :

  $$\rho \, g \, V_{\text{imm}} = m \, g \quad \Longrightarrow \quad V_{\text{imm}} = \frac{m}{\rho}$$

- [4] $V_{\text{imm}} = 0{,}060 / 900 \approx 6{,}67 \times 10^{-5}$ m³ $= 66{,}7$ cm³.
- [1] Le flotteur déplace ≈ 66,7 cm³ d'huile.

::::

:::: calcul Fraction immergée
- [3] Le volume d'une sphère vaut :

  $$V = \frac{4}{3} \, \pi \, r^3$$

- [4] $V = 4 \times \pi \times 4^3 / 3 \approx 268{,}1$ cm³ et $66{,}7 / 268{,}1 \approx 0{,}249$.
- [1] La sphère est immergée à ≈ 24,9 %.

::::

**Conclusion.** Le flotteur s'enfonce de ≈ 66,7 cm³, soit ≈ 24,9 % de son volume, environ un quart.

:::

```python run
from math import pi

masse, rho = 0.060, 900            # kg, kg/m³
rayon = 4                          # en cm

v_immerge = masse / rho * 1e6      # en cm³
v_sphere = 4 / 3 * pi * rayon**3
print(f"volume immergé : {v_immerge:.1f} cm³ sur {v_sphere:.1f} cm³, soit {100 * v_immerge / v_sphere:.1f} %")
```

![Flotteur sphérique de 60 g dans l'huile : la poussée Π = ρ g V croît avec le volume immergé ; elle égale le poids, ≈ 0,589 N, pour ≈ 66,7 cm³, soit ≈ 24,9 % des ≈ 268,1 cm³ de la sphère](img/pst-graphe-ex1.svg)

**Sur le graphe.**

- **La droite bleue.** La poussée croît proportionnellement au volume immergé.
- **La droite rouge.** Le poids du flotteur, ≈ 0,589 N, reste le même.
- **Le point orange.** L'équilibre est au croisement, pour ≈ 66,7 cm³.
- **Interprétation.** Entièrement plongée, la sphère recevrait ≈ 2,37 N : ≈ quatre fois son poids, elle remonte.

## Exercice 3 — Le manomètre du fond de cuve

**Difficulté : 3/5**

Une cuve ouverte de 3 m de haut contient de l'huile, $\rho = 900$ kg/m³. Un manomètre placé au fond lit 0,25 bar.

1. Quelle pression lirait-il si la cuve était pleine ?
2. Quelle est la hauteur d'huile au-dessus du manomètre ?

**Solution**

1. $\rho g h = 900 \times 9{,}81 \times 3 \approx 26\,500$ Pa, soit ≈ 0,265 bar.

2. $h = p / (\rho g) = 25\,000 / 8\,829 \approx 2{,}83$ m : la cuve est remplie à ≈ 94 % de sa hauteur. Le manomètre mesure le niveau : c'est le principe des capteurs de niveau hydrostatiques.

::: demonstration

**Données.** $\rho = 900$ kg/m³ ; $g = 9{,}81$ N/kg ; hauteur de cuve 3 m ; lecture 0,25 bar = 25 000 Pa.

:::: calcul Cuve pleine
- [3] La cuve est ouverte : la surface libre est à la pression atmosphérique $p_0$. D'après la loi de la statique des fluides (huile au repos, incompressible), la pression relative au fond vaut :

  $$p - p_0 = \rho \, g \, h$$

- [4] $p - p_0 = 900 \times 9{,}81 \times 3 \approx 26\,490$ Pa $\approx 0{,}265$ bar.
- [1] Cuve pleine, le manomètre lirait ≈ 0,265 bar.

::::

:::: calcul Hauteur d'huile
- [3] Le manomètre lit la pression relative $p - p_0$ ; on isole la hauteur :

  $$h = \frac{p - p_0}{\rho \, g}$$

- [4] $h = 25\,000 / (900 \times 9{,}81) = 25\,000 / 8\,829 \approx 2{,}83$ m.
- [1] L'huile monte à ≈ 2,83 m au-dessus du manomètre.

::::

**Conclusion.** Pleine, la cuve donnerait ≈ 0,265 bar ; la lecture de 0,25 bar correspond à ≈ 2,83 m d'huile.

:::

```python run
rho, g = 900, 9.81
hauteur_cuve = 3          # en m
lecture = 0.25e5          # en Pa

print(f"cuve pleine : {rho * g * hauteur_cuve / 1e5:.3f} bar")
print(f"niveau : {lecture / (rho * g):.2f} m")
```

![Manomètre au fond d'une cuve d'huile de 3 m : cuve pleine, il lirait ρ g h ≈ 0,265 bar ; il lit 0,25 bar, donc le niveau d'huile est à h ≈ 2,83 m au-dessus du capteur](img/pst-graphe-ex2.svg)

**Sur le graphe.**

- **La droite bleue.** La lecture du manomètre est proportionnelle au niveau d'huile.
- **Le point rouge.** 0,25 bar correspondent à ≈ 2,83 m.
- **Interprétation.** On lit le graphe à l'envers : la pression donne le niveau, sans voir l'intérieur de la cuve.

## Exercice 4 — Le cric hydraulique

**Difficulté : 3/5**

**Énoncé.** Un cric hydraulique d'atelier a un piston de pompe de diamètre 12 mm et un piston de levage de diamètre 60 mm. Il doit soulever une charge qui pèse 6 000 N.

1. Calculer la pression dans le cric, en bars.
2. Quelle force faut-il exercer sur le piston de pompe ?
3. Le piston de pompe descend de 5 cm à chaque coup. Combien de coups faut-il pour lever la charge de 10 cm ?

**Solution**

1. **Pression.** $S_2 = \pi \times 0{,}03^2 \approx 2{,}827 \times 10^{-3}$ m², donc $p = 6\,000 / S_2 \approx 2{,}12 \times 10^6$ Pa, soit ≈ 21,2 bar.
2. **Force.** Le rapport des surfaces vaut $(60 / 12)^2 = 25$ : $F_1 = 6\,000 / 25 = 240$ N.
3. **Coups.** Le volume se conserve : pour 10 cm de levage, la pompe doit balayer $25 \times 10 = 250$ cm de course, soit $250 / 5 = 50$ coups.

::: demonstration

**Données.** $d_1 = 12$ mm ; $d_2 = 60$ mm ; $F_2 = 6\,000$ N ; 5 cm par coup ; levée de 10 cm.

**On cherche.** La pression, la force sur le piston de pompe, puis le nombre de coups.

**Raisonnement.** Démonstration directe : la pression est la même dans tout le fluide (principe de Pascal) ; le liquide est incompressible, donc le volume chassé par la pompe égale le volume reçu par le piston de levage.

**Étape 1, pression.**

$$p = \frac{F_2}{S_2} = \frac{6\,000}{\pi \times 0{,}03^2} \approx 2{,}12 \times 10^6 \text{ Pa}$$

**Étape 2, force sur la pompe.** Les surfaces sont dans le rapport des carrés des diamètres :

$$F_1 = F_2 \times \frac{S_1}{S_2} = 6\,000 \times \left(\frac{12}{60}\right)^2 = 240 \text{ N}$$

**Étape 3, nombre de coups.** $S_1 \times c_1 = S_2 \times c_2$ donne une course de pompe totale $c_1 = 25 \times 10 = 250$ cm, soit 50 coups de 5 cm.

**Conclusion.** Le cric travaille à environ 21,2 bar ; une force de 240 N suffit à soulever 6 000 N, mais il faut 50 coups de pompe pour lever la charge de 10 cm.

:::

```python run
from math import pi

PUMP_DIAMETER_M = 0.012
LIFT_DIAMETER_M = 0.060
LOAD_N = 6000
STROKE_PER_PUMP_CM = 5
LIFT_CM = 10


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


lift_area = pi * LIFT_DIAMETER_M ** 2 / 4
pressure = LOAD_N / lift_area
ratio = (LIFT_DIAMETER_M / PUMP_DIAMETER_M) ** 2
pump_force = LOAD_N / ratio
strokes = ratio * LIFT_CM / STROKE_PER_PUMP_CM
print(f"pression : {fr(pressure / 1e5)} bar ; rapport des surfaces : {fr(ratio, 0)}")
print(f"force sur la pompe : {fr(pump_force, 0)} N ; coups pour {LIFT_CM} cm : {fr(strokes, 0)}")
```

![Exercice 4 : cric hydraulique ; piston de pompe Ø 12 mm poussé par 240 N, piston de levage Ø 60 mm qui porte 6 000 N ; pression commune ≈ 21,2 bar ; 5 cm de pompe pour 2 mm de levage](img/pst-cric.svg)

**Sur le schéma.**

- **Le petit piston.** 240 N sur une surface 25 fois plus petite créent la même pression que la charge.
- **Le grand piston.** Il reçoit 25 fois plus de force, mais monte 25 fois moins : 2 mm par coup de 5 cm.
- **Interprétation.** Le cric échange de la course contre de la force : le travail fourni à la pompe se retrouve, aux pertes près, dans la charge levée.

## Exercice 5 — Plonger une pièce dans le bain de trempe

**Difficulté : 4/5**

**Énoncé.** Un palan descend une pièce d'acier de 50 kg, $\rho_{\text{acier}} = 7\,850$ kg/m³, dans un bain d'huile de trempe, $\rho = 900$ kg/m³. On prend $g = 9{,}81$ N/kg.

1. Calculer le volume de la pièce et son poids.
2. Calculer la poussée d'Archimède et la tension du câble quand la pièce est entièrement immergée.
3. Montrer que la baisse relative de la tension vaut $\rho_{\text{huile}} / \rho_{\text{acier}}$. Que lirait le peson dans de l'eau ?

**Solution**

1. **Volume et poids.** $V = 50 / 7\,850 \approx 6{,}37 \times 10^{-3}$ m³ ; $P = 50 \times 9{,}81 = 490{,}5$ N.
2. **Immergée.** $\Pi = 900 \times 9{,}81 \times 6{,}37 \times 10^{-3} \approx 56{,}2$ N ; $T = 490{,}5 - 56{,}2 \approx 434{,}3$ N.
3. **Baisse relative.** $\Pi / P = \rho_{\text{huile}} V g / (\rho_{\text{acier}} V g) = 900 / 7\,850 \approx 11{,}5$ %. Dans l'eau, $\Pi \approx 62{,}5$ N et $T \approx 428{,}0$ N.

::: demonstration

**Données.** $m = 50$ kg ; $\rho_{\text{acier}} = 7\,850$ kg/m³ ; $\rho_{\text{huile}} = 900$ kg/m³ ; $\rho_{\text{eau}} = 1\,000$ kg/m³ ; $g = 9{,}81$ N/kg.

**On cherche.** La tension du câble, pièce immergée, et la baisse relative qu'apporte la poussée.

**Raisonnement.** Démonstration directe : la pièce est immobile, donc les forces se compensent : $T + \Pi = P$. On exprime ensuite $\Pi / P$ avec les masses volumiques.

**Étape 1, volume et poids.** $V = m / \rho_{\text{acier}} = 50 / 7\,850 \approx 6{,}37 \times 10^{-3}$ m³ et $P = m g = 490{,}5$ N.

**Étape 2, tension.** La poussée vaut :

$$\Pi = \rho_{\text{huile}} \, g \, V = 900 \times 9{,}81 \times 6{,}37 \times 10^{-3} \approx 56{,}2 \text{ N}$$

L'équilibre donne $T = P - \Pi \approx 490{,}5 - 56{,}2 = 434{,}3$ N.

**Étape 3, baisse relative.** Comme $P = \rho_{\text{acier}} \, g \, V$, on a :

$$\frac{\Pi}{P} = \frac{\rho_{\text{huile}} \, g \, V}{\rho_{\text{acier}} \, g \, V} = \frac{900}{7\,850} \approx 0{,}115$$

Dans l'eau, $\Pi = 1\,000 \times 9{,}81 \times 6{,}37 \times 10^{-3} \approx 62{,}5$ N et $T \approx 428{,}0$ N.

**Conclusion.** Plongée dans l'huile, la pièce ne tire plus que 434,3 N sur le câble, environ 11,5 % de moins que dans l'air ; dans l'eau, 428,0 N.

:::

```python run
MASS_KG = 50
STEEL_DENSITY = 7850
GRAVITY = 9.81
FLUIDS = {"huile": 900, "eau": 1000}


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


volume = MASS_KG / STEEL_DENSITY
weight = MASS_KG * GRAVITY
print(f"volume : {fr(volume * 1000, 2)} L ; poids : {fr(weight)} N")
for name, density in FLUIDS.items():
    buoyancy = density * GRAVITY * volume
    tension = weight - buoyancy
    print(f"{name} : poussée {fr(buoyancy)} N ; tension {fr(tension)} N ; "
          f"baisse {fr(buoyancy / weight * 100)} %")
```

![Exercice 5 : bilan des forces sur la pièce immergée dans l'huile ; poids 490,5 N vers le bas ; tension du câble 434,3 N et poussée d'Archimède 56,2 N vers le haut](img/pst-trempe.svg)

**Sur le schéma.**

- **La flèche rouge.** Le poids, 490,5 N, ne change pas quand la pièce entre dans l'huile.
- **Les deux flèches vers le haut.** Le câble et l'huile se partagent la charge : 434,3 N et 56,2 N.
- **Interprétation.** La poussée ne dépend que du volume immergé : une pièce d'aluminium de même volume perdrait une part bien plus grande de son poids.

## Exercice 6 — La presse d'atelier

**Difficulté : 4/5**

La presse de l'exemple travaillé a un vérin double effet de diamètre 100 mm, avec une tige de diamètre 56 mm et une course de 200 mm. Le circuit est à 120 bar.

![Presse d'atelier : un vérin double effet de diamètre 100 mm, tige de 56 mm, alimenté à 120 bar, pousse sur la pièce en extension par la face pleine et rentre par la face annulaire ; course 200 mm](img/pst-montage.svg)

1. Calculer la force en extension.
2. En rentrée, l'huile pousse sur la face annulaire, autour de la tige. Calculer sa surface et la force de rentrée.
3. Quel volume d'huile faut-il fournir pour chaque course ?

**Solution**

1. $F = p \, S = 12 \times 10^6 \times 7{,}854 \times 10^{-3} \approx 94\,200$ N.

2. $S_{\text{ann}} = \pi (0{,}1^2 - 0{,}056^2) / 4 \approx 5{,}391 \times 10^{-3}$ m², soit ≈ 53,91 cm² ; $F = p \, S_{\text{ann}} = 12 \times 10^6 \times 5{,}391 \times 10^{-3} \approx 64\,700$ N, ≈ 31 % de moins qu'en extension.

3. Le volume vaut $V = S \times c$, avec la course $c = 20$ cm. Extension : $78{,}54 \times 20 \approx 1\,571$ cm³, soit ≈ 1,57 L ; rentrée : $53{,}91 \times 20 \approx 1\,078$ cm³, soit ≈ 1,08 L.

::: demonstration

**Données.** $p = 12 \times 10^6$ Pa ; $D = 0{,}100$ m ; $d = 0{,}056$ m ; course $c = 20$ cm. La pression est la même sur toute la face du piston : le poids de l'huile est négligé devant 120 bar.

:::: calcul Force en extension
- [3] Sur la face pleine :

  $$F_{\text{sortie}} = p \, \frac{\pi \, D^2}{4}$$

- [4] $F = 12 \times 10^6 \times 7{,}854 \times 10^{-3} \approx 94\,250$ N.
- [1] En extension, le vérin pousse ≈ 94,2 kN.

::::

:::: calcul Force en rentrée
- [3] Sur la face annulaire :

  $$F_{\text{rentrée}} = p \, \frac{\pi \left(D^2 - d^2\right)}{4}$$

- [4] $S_{\text{ann}} = \pi \times (0{,}01 - 0{,}003\,136) / 4 \approx 5{,}391 \times 10^{-3}$ m² et $F = 12 \times 10^6 \times 5{,}391 \times 10^{-3} \approx 64\,690$ N.
- [2] Rapport : $F_{\text{rentrée}} / F_{\text{sortie}} = 64\,690 / 94\,250 \approx 0{,}686$, et $1 - 0{,}686 \approx 0{,}31$.
- [1] En rentrée, le vérin tire ≈ 64,7 kN, ≈ 31 % de moins.

::::

:::: calcul Volumes d'huile
- [3] Le volume balayé vaut la surface fois la course :

  $$V = S \times c$$

- [4] $S$ en cm² et $c$ en cm donnent $V$ en cm³ : $78{,}54 \times 20 \approx 1\,571$ cm³ et $53{,}91 \times 20 \approx 1\,078$ cm³.
- [1] Il faut ≈ 1,57 L pour sortir la tige et ≈ 1,08 L pour la rentrer.

::::

**Conclusion.** À 120 bar, le vérin pousse ≈ 94,2 kN en extension et tire ≈ 64,7 kN en rentrée ; chaque aller-retour demande ≈ 1,57 L puis ≈ 1,08 L d'huile.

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

![Forces du vérin de la presse à 120 bar : en extension, sur la face pleine de ≈ 78,54 cm², ≈ 94,2 kN ; en rentrée, sur la face annulaire de ≈ 53,91 cm², ≈ 64,7 kN, soit ≈ 31 % de moins ; volume d'huile pour la course de 200 mm : ≈ 1,57 L en extension, ≈ 1,08 L en rentrée](img/pst-graphe-ex3.svg)

**Sur le graphe.**

- **La barre bleue.** En extension, toute la face du piston travaille : ≈ 94,2 kN.
- **La barre orange.** En rentrée, la tige masque une partie de la face : ≈ 64,7 kN.
- **Interprétation.** Un vérin simple tige est asymétrique : on le choisit pour l'effort le plus exigeant, et on vérifie l'autre sens.

## Exercice 7 — Choisir le vérin d'une presse de démoulage (exercice pivot : sortir et arracher)

**Difficulté : 5/5**

**Énoncé.** Une presse doit pousser une pièce dans un moule avec 50 kN, puis l'arracher en rentrée avec 30 kN au moins. La centrale hydraulique peut fournir jusqu'à 160 bar. Le catalogue propose des vérins de diamètres 50, 63, 80 et 100 mm ; pour le Ø 80, les tiges existent en 45 mm et 56 mm.

![Exercice 7 : presse de démoulage ; un vérin double effet pousse la pièce dans le moule avec 50 kN en extension, puis l'arrache avec 30 kN au moins en rentrée ; centrale jusqu'à 160 bar](img/pst-demoulage.svg)

**Rappel.** [Fonction carré et racine carrée](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) : sur $[0 \, ; +\infty[$, $x \mapsto x^2$ est croissante ; si $x \ge 0$, alors $x^2 \ge a$ équivaut à $x \ge \sqrt{a}$.

**Rappel.** [Équations et calcul littéral](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) : pour isoler $D$ dans $S = \pi D^2 / 4$, on multiplie par 4, on divise par $\pi$, puis on prend la racine carrée.

1. À 160 bar, quel diamètre minimal faut-il pour 50 kN ? Choisir le diamètre du catalogue.
2. Avec ce vérin, à quelle pression faut-il régler la centrale pour obtenir 50 kN ? On arrondit le réglage à 100 bar.
3. À 100 bar, calculer la force de rentrée avec chacune des deux tiges. Choisir la tige.

**Solution**

1. **Diamètre.** $S \ge 50\,000 / (160 \times 10^5) = 3{,}125 \times 10^{-3}$ m², donc $D \ge \sqrt{4 S / \pi} \approx 63{,}1$ mm. Le Ø 63 donne ≈ 49,9 kN, juste trop peu : on prend le **Ø 80**.
2. **Réglage.** $S = \pi \times 0{,}08^2 / 4 \approx 5{,}027 \times 10^{-3}$ m², donc $p = 50\,000 / S \approx 99{,}5$ bar ; à 100 bar, $F \approx 50{,}3$ kN.
3. **Tige.** Tige 45 : $S_{\text{ann}} \approx 3{,}436 \times 10^{-3}$ m², $F \approx 34{,}4$ kN. Tige 56 : $S_{\text{ann}} \approx 2{,}564 \times 10^{-3}$ m², $F \approx 25{,}6$ kN, moins que 30 kN. On prend la **tige de 45 mm**.

**Décision : vérin Ø 80 avec tige Ø 45, centrale réglée à 100 bar ; 50,3 kN en extension et 34,4 kN en rentrée.**

::: demonstration

**Données.** $F_{\text{sortie}} = 50\,000$ N ; $F_{\text{rentrée}} \ge 30\,000$ N ; $p_{\max} = 160 \times 10^5$ Pa ; diamètres 50, 63, 80, 100 mm ; tiges 45 et 56 mm pour le Ø 80.

**On cherche.** Le diamètre du vérin, la pression de réglage et la tige.

**Raisonnement.** Démonstration directe : on écrit $F = p S$ en extension puis en rentrée, on isole le diamètre minimal, et on compare chaque option du catalogue aux deux exigences.

**Étape 1, diamètre minimal.** Il faut $p_{\max} \, \pi D^2 / 4 \ge 50\,000$, soit :

$$D \ge \sqrt{\frac{4 \times 50\,000}{\pi \times 160 \times 10^5}} \approx 0{,}0631 \text{ m}$$

Le Ø 63 est juste en dessous : $160 \times 10^5 \times \pi \times 0{,}063^2 / 4 \approx 49\,900$ N. Le premier diamètre qui convient est 80 mm.

**Étape 2, pression de réglage.** Avec $S \approx 5{,}027 \times 10^{-3}$ m², $p = F / S \approx 9{,}95 \times 10^6$ Pa, soit ≈ 99,5 bar. Réglée à 100 bar, la centrale donne $F \approx 50\,300$ N.

**Étape 3, rentrée.** L'huile pousse sur la couronne entre le piston et la tige :

$$S_{\text{ann}} = \frac{\pi \left(D^2 - d^2\right)}{4}$$

Pour $d = 45$ mm, $S_{\text{ann}} \approx 3{,}436 \times 10^{-3}$ m² et $F = 10^7 \times S_{\text{ann}} \approx 34\,400$ N. Pour $d = 56$ mm, $S_{\text{ann}} \approx 2{,}564 \times 10^{-3}$ m² et $F \approx 25\,600$ N.

**Conclusion.** Le vérin Ø 80 réglé à 100 bar pousse avec environ 50,3 kN ; seule la tige de 45 mm laisse assez de surface en rentrée pour arracher la pièce, avec environ 34,4 kN.

:::

```python run
from math import pi, sqrt

PUSH_N = 50_000
PULL_MIN_N = 30_000
MAX_PRESSURE_PA = 160e5
BORES_M = (0.050, 0.063, 0.080, 0.100)
RODS_M = (0.045, 0.056)
SETTING_PA = 100e5


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


def area(diameter):
    return pi * diameter ** 2 / 4


d_min = sqrt(4 * PUSH_N / (pi * MAX_PRESSURE_PA))
print(f"diamètre minimal : {fr(d_min * 1000)} mm")
for bore in BORES_M:
    print(f"Ø {fr(bore * 1000, 0)} à 160 bar : {fr(MAX_PRESSURE_PA * area(bore) / 1000)} kN")
bore = next(b for b in BORES_M if MAX_PRESSURE_PA * area(b) >= PUSH_N)
print(f"choix Ø {fr(bore * 1000, 0)} ; pression pour 50 kN : {fr(PUSH_N / area(bore) / 1e5)} bar")
print(f"à 100 bar : sortie {fr(SETTING_PA * area(bore) / 1000)} kN")
for rod in RODS_M:
    pull = SETTING_PA * (area(bore) - area(rod))
    verdict = "convient" if pull >= PULL_MIN_N else "trop faible"
    print(f"tige {fr(rod * 1000, 0)} mm : rentrée {fr(pull / 1000)} kN ({verdict})")
```

![Exercice 7 : force de sortie à 160 bar en fonction du diamètre du vérin, F = p π D² / 4 ; 31,4 kN pour Ø 50, 49,9 kN pour Ø 63, 80,4 kN pour Ø 80 ; seuil de 50 kN franchi à D ≈ 63,1 mm](img/pst-demoulage-graphe.svg)

**Sur le graphe.**

- **La parabole bleue.** La force croît comme le carré du diamètre : doubler le diamètre multiplie la force par 4.
- **La ligne pointillée.** Le seuil de 50 kN est franchi à 63,1 mm, juste au-dessus du Ø 63.
- **Interprétation.** Le Ø 63 manque l'objectif de 0,1 kN : sans marge, on prend le diamètre suivant, et on règle la pression au plus juste.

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
| Calculer la pression d'une colonne | $p = \rho g h$, sous la surface libre | Exercices 1 et 3 |
| Faire flotter un objet | $\rho g V_{\text{imm}} = m g$ | Exercice 2 |
| Multiplier une force par un cric | $F_1 = F_2 \, S_1 / S_2$, volumes égaux | Exercice 4 |
| Calculer la tension d'un câble dans un fluide | $T = P - \Pi$ | Exercice 5 |
| Calculer la force de rentrée | $S = \pi (D^2 - d^2) / 4$ | Exercices 6 et 7 |
| Choisir un diamètre de vérin | $D \ge \sqrt{4 F / (\pi p)}$ | Exercice 7 |

# Ressources et liens

- [Vidéos : pression hydrostatique p = ρ g h (YouTube)](https://www.youtube.com/results?search_query=pression+hydrostatique+%CF%81gh+cours+premi%C3%A8re)
- [Vidéos : principe de Pascal et presse hydraulique (YouTube)](https://www.youtube.com/results?search_query=principe+de+Pascal+presse+hydraulique)
- [Vidéos : poussée d'Archimède, exercices (YouTube)](https://www.youtube.com/results?search_query=pouss%C3%A9e+d%27Archim%C3%A8de+exercice+corrig%C3%A9)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
