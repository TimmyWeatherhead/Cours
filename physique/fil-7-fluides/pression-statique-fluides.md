---
id: Timmy-PHY-FLU-PSTA-001
titre: Pression et statique des fluides
niveau: intermediaire
classe: Première
filiere: [lycée]
tags: [premiere, fluides, pression hydrostatique, principe de Pascal, poussée d'Archimède, presse hydraulique, vérin, bar]
metiers: [Maintenance, Conception mécanique et calcul]
ordre: 1
resume: Plus on descend dans un liquide, plus il appuie fort, p = p0 + ρ g h. Une presse hydraulique utilise cette pression, un petit effort sur un petit piston devient un grand effort sur un grand piston, mais la course diminue d'autant. Un liquide pousse aussi les objets vers le haut, c'est la poussée d'Archimède, égale au poids du liquide déplacé.
---

> **Fil rouge 7 (fluides et hydraulique)** · **Vient de** : [pression d'un gaz et force d'un vérin](../fil-4-matiere-contrainte/pression-fluides.md) (2nde) · outil mathématique : [proportionnalité](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md) · **Sert à** : [débit et continuité](debit-continuite.md) (Tle), puis la [puissance hydraulique et les vérins](puissance-hydraulique-verins.md) (BUT), et les [forces de pression sur les parois](../fil-8-mecanique-fluides/forces-pression-parois.md) (BUT)

> **Programme officiel** · Programme de spécialité physique-chimie de première générale (BO spécial n° 1 du 22 janvier 2019) · « Mouvement et interactions », partie « Description d'un fluide au repos » : pression, forces pressantes F = P × S, loi fondamentale de la statique des fluides

**À la fin de ce cours, vous saurez :**

- calculer la pression au fond d'une cuve, ou trouver le niveau à partir du manomètre (exercices 1 et 3) ;
- calculer la force et la course d'une presse ou d'un cric (exercice 4) ;
- calculer une poussée d'Archimède et l'équilibre d'un objet plongé (exercices 2 et 5) ;
- choisir un vérin et régler sa pression (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

Au fond d'une piscine, vos oreilles vous font mal : l'eau appuie plus fort qu'en surface. À l'atelier, la pression de l'huile fait avancer les presses et lève les crics.

**Place dans les programmes.** Trois notions, trois situations :

- **La loi de la statique des fluides.** Elle est au programme de Première générale, sous la forme $P_2 - P_1 = \rho \, g \, (z_1 - z_2)$, où $z$ est l'altitude. Ce cours note $p$ la pression et $h$ la profondeur.
- **Le principe de Pascal.** Le programme de Première générale ne le nomme pas. Ce cours le présente comme une conséquence de cette loi.
- **La poussée d'Archimède.** Elle est au programme de Terminale générale. Ce cours emploie sa formule en avance.

## La pression grandit avec la profondeur

<!-- zone-niveau pression-profondeur : 3ème → Première -->
::: niveau 3ème
Un liquide au repos pousse sur toutes les parois qu'il touche : le fond, les côtés d'une cuve, un capteur. Il pousse **perpendiculairement** à chaque paroi. Plus la paroi est grande, plus la force est grande.

Pour comparer deux situations, on calcule la force sur une surface de 1 m². C'est la **pression**, notée $p$, en pascals (Pa) : 1 Pa correspond à une force de 1 N sur 1 m². À l'atelier, on emploie aussi le bar : 1 bar = 100 000 Pa.

La pression d'un liquide dépend de la **profondeur** sous la surface libre, c'est-à-dire la surface en contact avec l'air. Chaque couche de liquide porte en effet le poids des couches au-dessus d'elle.

Prenons de l'huile : 1 m³ a une masse de 900 kg, sa masse volumique vaut 900 kg/m³. À 1 m de profondeur, une plaque de 1 m² porte 1 m³ d'huile. Le poids de cette huile vaut $900 \times 9{,}81 = 8\,829$ N.

La pression due à l'huile y vaut donc 8 829 Pa, soit environ 0,088 bar. À 2 m, elle double ; à 3 m, elle triple, environ 0,265 bar. Elle est **proportionnelle** à la profondeur. Dans l'eau, elle gagne 9 810 Pa, environ 0,098 bar, par mètre.

L'air appuie aussi sur la surface libre : c'est la pression atmosphérique. Un manomètre d'atelier n'en tient pas compte. Il indique la **pression relative**, l'écart avec la pression de l'air.
:::

::: niveau Seconde
Un liquide au repos agit sur toutes les parois qu'il touche. Sur une petite surface plane, on modélise cette action par une force perpendiculaire à la paroi et dirigée vers elle. La valeur de cette force par mètre carré s'appelle la **pression** : $p = F / S$, en pascals (Pa), avec 1 Pa = 1 N/m² et 1 bar = $10^5$ Pa.

La pression d'un liquide dépend de la **profondeur** sous la surface libre : chaque couche de liquide porte le poids des couches au-dessus d'elle. Prenons de l'huile, de masse volumique $\rho = 900$ kg/m³.

À 1 m de profondeur, une plaque de 1 m² porte 1 m³ d'huile, soit 900 kg. Le poids de cette huile vaut $900 \times 9{,}81 = 8\,829$ N. La pression due à l'huile vaut donc 8 829 Pa, environ 0,088 bar.

À la profondeur $h$, la colonne a une masse $\rho \times h$ par mètre carré. La pression due au liquide vaut donc $\rho \times g \times h$ : elle est **proportionnelle** à la profondeur. Au fond d'une cuve de 3 m, on trouve environ 0,265 bar. Dans l'eau, elle gagne environ 0,098 bar par mètre.

La pression totale, dite **absolue**, ajoute à cette valeur la pression atmosphérique $p_0$, celle de l'air sur la surface libre. Un manomètre d'atelier indique l'écart avec $p_0$ : c'est la **pression relative**.
:::

::: niveau Première
Un liquide au repos pousse sur toutes les parois qu'il touche, perpendiculairement à chacune. Sa pression dépend de la **profondeur** sous la surface libre, la surface en contact avec l'air : chaque couche porte le poids des couches au-dessus d'elle. La forme de la cuve ne compte pas.

L'air appuie déjà sur la surface libre : c'est la pression atmosphérique, notée $p_0$. On distingue donc deux pressions :

- la **pression absolue** compte tout, l'air et le liquide ;
- la **pression relative**, celle que lit un manomètre d'atelier, est l'écart avec $p_0$ : ici, la part due au liquide.

Dans une cuve d'huile, la pression relative gagne environ 0,088 bar par mètre ; dans l'eau, environ 0,098 bar.
:::

::: facile
Un liquide pousse sur les parois de sa cuve.
Plus on descend, plus il pousse fort.
Au fond, il porte tout le liquide du dessus.
:::

## Pascal : la pression se transmet

<!-- zone-niveau principe-pascal : 3ème → Première -->
::: niveau 3ème
Une presse hydraulique est un récipient fermé, rempli d'huile, avec deux pistons : un petit, de surface 1 cm², et un grand, de surface 100 cm². On appuie sur le petit piston avec une force de 100 N.

Cette force est répartie sur 1 cm², c'est-à-dire 0,0001 m². Elle crée dans l'huile une pression de $100 \div 0{,}0001 = 1\,000\,000$ Pa, soit 10 bar. Autrement dit, chaque centimètre carré du piston reçoit 100 N.

L'huile enfermée transmet cette pression **partout** : chaque centimètre carré du grand piston reçoit lui aussi 100 N. Le grand piston mesure 100 cm², il reçoit donc $100 \times 100 = 10\,000$ N.

C'est le **principe de Pascal**, du nom du savant Blaise Pascal. Il fait fonctionner les presses, les crics et les freins hydrauliques. On néglige ici le poids de l'huile : quelques centimètres d'huile ajoutent bien moins de 0,1 bar.
:::

::: niveau Seconde
Dans un liquide enfermé et au repos, une augmentation de pression en un point se transmet à **tout** le liquide. C'est le **principe de Pascal**, celui des presses, des crics et des freins hydrauliques.

Une force de valeur $F_1 = 100$ N s'exerce sur un petit piston de surface $S_1 = 1$ cm² $= 10^{-4}$ m². Elle crée dans l'huile une pression $p = F_1 / S_1 = 100 / 10^{-4} = 10^6$ Pa, soit 10 bar.

Cette pression agit aussi sur le grand piston, de surface $S_2 = 100$ cm² $= 10^{-2}$ m². Il reçoit une force de valeur $F_2 = p \times S_2 = 10^6 \times 10^{-2} = 10\,000$ N. On néglige le poids de l'huile : quelques centimètres d'huile ajoutent bien moins de 0,1 bar.
:::

::: niveau Première
Dans un liquide enfermé et au repos, une pression ajoutée en un point se retrouve **partout**. C'est le **principe de Pascal**, celui des presses, des crics et des freins hydrauliques.

Une force de 100 N sur un piston de 1 cm² crée 10 bar. Ces 10 bar, sur un piston de 100 cm², donnent 10 000 N.
:::

<!-- zone-niveau travail-presse : 3ème → Première -->
::: niveau 3ème
La force est multipliée par 100, mais rien n'est gratuit. L'huile ne se comprime presque pas : le volume qui quitte un côté arrive de l'autre.

Quand le petit piston descend de 100 mm, c'est-à-dire 10 cm, il chasse $1 \times 10 = 10$ cm³ d'huile. Ces 10 cm³ passent sous le grand piston, de 100 cm². Il monte donc seulement de $10 \div 100 = 0{,}1$ cm, soit 1 mm.

Multiplions chaque force par le déplacement de son piston, en mètres. Petit piston : $100 \times 0{,}1 = 10$. Grand piston : $10\,000 \times 0{,}001 = 10$. Le résultat est le même.

Ce produit s'appelle le **travail** de la force, en joules (J), l'unité de l'énergie. Sans frottement, l'énergie fournie au petit piston se retrouve entière sur le grand.
:::

::: niveau Seconde
La force est multipliée par 100, mais rien n'est gratuit. L'huile est presque incompressible : le volume qui quitte le petit cylindre entre dans le grand.

Quand le petit piston descend de $d_1 = 100$ mm, il déplace $1 \times 10 = 10$ cm³ d'huile. Le grand piston, de 100 cm², ne monte que de $d_2 = 10 / 100 = 0{,}1$ cm, soit 1 mm. La course, c'est-à-dire le déplacement du piston, est divisée par le rapport des surfaces.

Quand une force pousse dans le sens du déplacement, le produit des deux s'appelle le **travail** de la force, en joules (J). Ici, $F_1 \, d_1 = 100 \times 0{,}1 = 10$ J et $F_2 \, d_2 = 10\,000 \times 0{,}001 = 10$ J. Sans frottement, le travail fourni d'un côté se retrouve de l'autre.
:::

::: niveau Première
La force est multipliée par 100, mais rien n'est gratuit : quand le petit piston descend de 100 mm, le grand ne monte que de 1 mm. La **course**, le déplacement du piston, est divisée par 100.

Sans frottement, le travail fourni d'un côté se retrouve de l'autre : $F_1 \, d_1 = F_2 \, d_2 = 10$ J.
:::

![Presse hydraulique de Pascal : une force de 100 N sur un petit piston de 1 cm² crée une pression de 10 bar, qui se transmet dans tout le fluide ; sur le grand piston de 100 cm², elle donne 10 000 N ; le petit piston descend de 100 mm quand le grand monte de 1 mm](img/pst-presse.svg)

```mermaid
flowchart TB
    A["Petit piston<br/>100 N sur 1 cm²"] --> B["Pression<br/>de 10 bar"]
    B --> C["Transmise<br/>à tout le fluide"]
    C --> D["Grand piston<br/>10 000 N sur 100 cm²"]
```

> **À retenir** : une presse échange de la force contre de la course. Sans frottement, le travail se conserve.

::: facile
On appuie sur un petit piston.
L'huile transmet la poussée jusqu'au grand piston.
Le grand piston pousse 100 fois plus fort.
Il avance 100 fois moins loin.
:::

## Archimède : le fluide porte

<!-- zone-niveau poussee-archimede : 3ème → Première -->
::: niveau 3ème
Un objet plongé dans un liquide est poussé vers le haut. Cette force s'appelle la **poussée d'Archimède**. Sa valeur est égale au **poids du liquide que l'objet chasse**, celui qui occuperait la place de la partie plongée.

Une boule creuse de 60 g et d'environ 268,1 cm³ est posée sur de l'huile : c'est un flotteur. Son poids vaut $P = m \times g = 0{,}060 \times 9{,}81 \approx 0{,}589$ N. Elle s'enfonce jusqu'à ce que la poussée ait la même valeur que son poids. Les deux forces se compensent, et le flotteur reste immobile.

Il doit donc chasser 60 g d'huile. Comme 1 cm³ d'huile a une masse de 0,9 g, cela fait $60 \div 0{,}9 \approx 66{,}7$ cm³, environ un quart de son volume.

Entièrement enfoncé, il chasserait environ 241 g d'huile. La poussée vaudrait environ 2,37 N, 4 fois son poids : si on le lâche au fond de la cuve, il remonte. Les indicateurs de niveau à flotteur des réservoirs utilisent cette poussée.
:::

::: niveau Seconde
Un objet plongé dans un fluide au repos reçoit une force $\vec{\Pi}$, la **poussée d'Archimède**. Elle est verticale, dirigée vers le haut, et sa valeur est égale au **poids du fluide déplacé**.

Soit $V_{\text{imm}}$ le volume de la partie immergée et $\rho$ la masse volumique du fluide. La masse de fluide déplacé vaut $\rho \times V_{\text{imm}}$, donc $\Pi = \rho \times V_{\text{imm}} \times g$.

Un flotteur de 60 g flotte sur de l'huile, $\rho = 900$ kg/m³. Il est immobile : d'après le principe d'inertie, les forces se compensent, $\vec{P} + \vec{\Pi} = \vec{0}$. La poussée a donc la valeur du poids, $P = m \times g = 0{,}060 \times 9{,}81 \approx 0{,}589$ N.

Le flotteur s'enfonce jusqu'à déplacer 60 g d'huile. Cela donne $V_{\text{imm}} = m / \rho = 0{,}060 / 900 \approx 6{,}67 \times 10^{-5}$ m³, soit environ 66,7 cm³. C'est un quart environ de son volume, 268,1 cm³.

Entièrement plongé, il recevrait environ 2,37 N, 4 fois son poids : il remonterait. Les indicateurs de niveau à flotteur des réservoirs utilisent cette poussée.
:::

::: niveau Première
Tout corps plongé dans un fluide au repos reçoit une poussée verticale, vers le haut, égale au **poids du fluide qu'il déplace**. C'est la **poussée d'Archimède**. Elle vient de la pression : le fluide appuie plus fort sous l'objet qu'au-dessus.

Un flotteur s'enfonce jusqu'à ce que cette poussée égale son poids. Les indicateurs de niveau à flotteur des réservoirs utilisent cet équilibre.
:::

![Poussée d'Archimède sur un flotteur : le poids P tire vers le bas, la poussée Π pousse vers le haut ; elle vaut le poids du fluide déplacé par la partie immergée, ρ g V immergé, quelle que soit la profondeur de la cuve](img/pst-archimede.svg)

::: facile
L'huile pousse un objet vers le haut.
Cette poussée vaut le poids de l'huile chassée par l'objet.
Un flotteur s'enfonce jusqu'à l'équilibre.
:::

# Les formules

## La pression hydrostatique

Dans un liquide au repos, la pression absolue à la profondeur $h$ ajoute la part du liquide à celle de l'air :

$$p = p_0 + \rho \, g \, h$$

- $p$ est la pression absolue, en pascals (Pa) ;
- $p_0$ est la pression atmosphérique sur la surface libre, en Pa ;
- $\rho$ (lettre grecque « rhô ») est la masse volumique du liquide, en kg/m³ ;
- $g = 9{,}81$ N/kg, et $h$ est la profondeur sous la surface libre, en m.

La pression relative vaut donc $p - p_0 = \rho \, g \, h$. La loi suppose un liquide **au repos** et **incompressible** : sa masse volumique est la même partout.

Par exemple, sous 5 m d'eau, la pression relative vaut $1\,000 \times 9{,}81 \times 5 = 49\,050$ Pa, soit environ 0,49 bar.

**Ce que cela représente.**

- **Données.** Huile, $\rho = 900$ kg/m³ ; $g = 9{,}81$ N/kg ; profondeur $h = 3$ m.
- **Méthode.** La pression relative, celle que lit un manomètre, vaut $p - p_0 = \rho g h$.
- **Résultat.** $p - p_0 = 900 \times 9{,}81 \times 3 \approx 26\,500$ Pa, soit ≈ 0,265 bar.
- **Interprétation.** La pression relative est proportionnelle à la profondeur : 8 829 Pa, soit ≈ 0,088 bar, par mètre d'huile.

![Pression relative dans une cuve d'huile de masse volumique 900 kg/m³ : p = ρ g h croît de ≈ 0,088 bar par mètre ; ≈ 0,088 bar à 1 m, ≈ 0,177 bar à 2 m, ≈ 0,265 bar à 3 m sous la surface libre](img/pst-profondeur.svg)

::: demonstration L'équilibre d'une colonne de liquide

**Données.** Un liquide au repos, de masse volumique constante $\rho$. L'air appuie sur la surface libre avec la pression $p_0$. On isole par la pensée une colonne verticale de liquide, de section $S$, qui va de la surface libre à la profondeur $h$.

**On cherche.** La pression $p$ à la profondeur $h$.

**Raisonnement.** Démonstration directe : la colonne est immobile, donc les forces qui s'exercent sur elle se compensent, d'après le principe d'inertie.

**Étape 1, le poids de la colonne.** Son volume vaut $S \times h$ et sa masse $\rho \, S \, h$. Son poids vaut donc :

$$P = \rho \, S \, h \, g$$

**Étape 2, les forces verticales.** L'air pousse vers le bas avec la force $p_0 \, S$. Le liquide du dessous pousse vers le haut avec la force $p \, S$. Les forces sur les côtés sont horizontales : elles n'interviennent pas ici. L'équilibre vertical s'écrit :

$$p \, S = p_0 \, S + \rho \, S \, h \, g$$

**Étape 3, diviser par la section.** $S$ n'est pas nulle, on divise tous les termes par $S$ :

$$p = p_0 + \rho \, g \, h$$

**Conclusion.** La section a disparu : la pression, en pascals, ne dépend que de la profondeur. Entre deux points, $p_2 - p_1 = \rho \, g \, (h_2 - h_1)$ : c'est la loi du programme, écrite avec des profondeurs au lieu d'altitudes.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 3 « Statique des fluides », École polytechnique fédérale de Lausanne, « Loi de Pascal », pour le bilan des forces et le résultat](https://lhe.epfl.ch/cours/bachelor/slides/chapitre3.pdf)

:::

## La force pressante et la presse

Une pression $p$ exerce sur une surface plane $S$ une force pressante :

$$F = p \times S$$

Dans une presse, la même pression agit sur les deux pistons. On en déduit :

$$\frac{F_2}{F_1} = \frac{S_2}{S_1} = \frac{d_1}{d_2}$$

- $F$ est en newtons (N) quand $p$ est en pascals et $S$ en m² ;
- $F_1$, $S_1$ et $d_1$ sont la force, la surface et la course du petit piston ;
- $F_2$, $S_2$ et $d_2$ sont celles du grand piston.

**Quelle pression ?** Dans un circuit hydraulique, $p$ désigne la **pression relative**, celle du manomètre. Elle donne directement la force utile, car l'air pousse aussi de l'autre côté du piston. La suite du cours garde cette habitude.

Par exemple, 200 N sur 2 cm² créent 100 N par cm² ; un piston de 50 cm² reçoit alors 5 000 N.

**Ce que cela représente.**

- **Données.** $F_1 = 100$ N sur $S_1 = 1$ cm² ; $S_2 = 100$ cm².
- **Méthode.** On calcule la pression, $p = F_1 / S_1$, puis la force sur le grand piston, $F_2 = p \times S_2$, en pascals et en mètres carrés.
- **Résultat.** $p = 100 / 10^{-4} = 10^6$ Pa, soit 10 bar ; $F_2 = 10^6 \times 10^{-2} = 10\,000$ N.
- **Interprétation.** La force est multipliée par le rapport des surfaces, la course est divisée par ce même rapport.

::: demonstration Le principe de Pascal et le rapport des forces

**Données.** Une presse sans frottement contient un liquide au repos et incompressible. Le petit piston, de surface $S_1$, reçoit la force $F_1$. Le grand, de surface $S_2$, reçoit la force $F_2$. Les pistons sont presque au même niveau : on néglige le poids du liquide.

**On cherche.** Le rapport des forces, puis celui des courses.

**Raisonnement.** Démonstration directe : on montre que la pression ajoutée est la même partout, puis on écrit que le volume de liquide se conserve.

**Étape 1, la pression se transmet.** Entre deux points du liquide, la loi de la statique donne $p_2 - p_1 = \rho \, g \, (h_2 - h_1)$. Cette différence ne dépend pas de la force exercée. Si $p_1$ augmente, $p_2$ augmente donc d'autant : c'est le principe de Pascal.

**Étape 2, les forces.** Les deux pistons sont soumis à la même pression ajoutée $p$ :

$$p = \frac{F_1}{S_1} = \frac{F_2}{S_2}$$

On multiplie par $S_2$, puis on divise par $F_1$ :

$$\frac{F_2}{F_1} = \frac{S_2}{S_1}$$

**Étape 3, les courses.** Le liquide est incompressible. Le volume chassé par le petit piston égale le volume reçu par le grand :

$$S_1 \, d_1 = S_2 \, d_2$$

On divise par $S_1$, puis par $d_2$ :

$$\frac{d_1}{d_2} = \frac{S_2}{S_1}$$

**Conclusion.** Les trois rapports, sans unité, sont égaux. On en tire $F_1 \, d_1 = F_2 \, d_2$, en joules : la presse multiplie la force, pas le travail.

**Source.** [R. Nave, *HyperPhysics*, « Pascal's Principle » et « Hydraulic Press », Georgia State University (en anglais), pour l'égalité des pressions, le rapport des forces et celui des travaux](http://hyperphysics.phy-astr.gsu.edu/hbase/pasc.html)

:::

## La poussée d'Archimède

Un fluide au repos pousse vers le haut un objet qu'il entoure :

$$\Pi = \rho_{\text{fluide}} \, g \, V_{\text{immergé}}$$

- $\Pi$ (lettre grecque « pi » majuscule) est la poussée d'Archimède, en N ;
- $\rho_{\text{fluide}}$ est la masse volumique du **fluide**, pas celle de l'objet, en kg/m³ ;
- $V_{\text{immergé}}$ est le volume de la partie plongée, en m³. On l'écrit aussi $V_{\text{imm}}$.

Le liquide doit pouvoir passer sous l'objet : la formule ne vaut plus pour une pièce collée au fond.

Par exemple, un bloc de 1 L ($10^{-3}$ m³) plongé dans l'eau reçoit $1\,000 \times 9{,}81 \times 10^{-3} = 9{,}81$ N, le poids d'un litre d'eau.

**Ce que cela représente.**

- **Données.** Une sphère de ≈ 268,1 cm³ entièrement plongée dans l'huile.
- **Méthode.** On multiplie la masse volumique du fluide, $g$ et le volume immergé, en m³ : $V_{\text{immergé}} = 268{,}1 \text{ cm}^3 = 268{,}1 \times 10^{-6} \text{ m}^3$.
- **Résultat.** $\Pi = 900 \times 9{,}81 \times 268{,}1 \times 10^{-6} \approx 2{,}37$ N.
- **Interprétation.** La poussée dépend du volume immergé ; la profondeur où se trouve l'objet ne compte pas.

::: demonstration La poussée vient de l'écart de pression

**Données.** Un cylindre droit a deux faces horizontales de surface $S$. Il est plongé verticalement dans un liquide au repos de masse volumique $\rho$. Sa face du dessus est à la profondeur $h_1$, celle du dessous à la profondeur $h_2$.

**On cherche.** La force totale $\Pi$ que le liquide exerce sur le cylindre.

**Raisonnement.** Démonstration directe : on additionne les forces pressantes sur toutes les faces, puis on étend le résultat à une forme quelconque.

**Étape 1, les côtés.** Les forces y sont horizontales. À chaque profondeur, elles se compensent deux à deux, d'un côté à l'autre.

**Étape 2, le dessus et le dessous.** Le liquide pousse la face du dessous vers le haut et celle du dessus vers le bas :

$$\Pi = p_2 \, S - p_1 \, S = (p_2 - p_1) \, S$$

**Étape 3, la loi de la statique.** On remplace l'écart de pression par $\rho \, g \, (h_2 - h_1)$ :

$$\Pi = \rho \, g \, (h_2 - h_1) \, S$$

Or $(h_2 - h_1) \, S$ est le volume $V$ du cylindre :

$$\Pi = \rho \, g \, V$$

**Étape 4, une forme quelconque.** Remplaçons l'objet par du liquide de même forme. Ce liquide serait au repos : la poussée du reste du liquide compenserait donc son poids, $\rho \, g \, V$. La surface étant la même, l'objet reçoit la même poussée.

**Conclusion.** La poussée, en newtons, égale le poids du liquide déplacé. Pour un objet qui flotte, le dessus est dans l'air, à la pression $p_0$ : le calcul est le même avec $h_1 = 0$, et $V$ devient le volume immergé.

**Source.** [Christophe Ancey, *Mécanique des fluides*, chapitre 3 « Statique des fluides », École polytechnique fédérale de Lausanne, « Principe d'Archimède », pour l'énoncé et le lien avec la loi de la statique](https://lhe.epfl.ch/cours/bachelor/slides/chapitre3.pdf)

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $p$ | pression, en Pa ; 1 bar = $10^5$ Pa | 120 bar dans un circuit de presse |
| $p_0$ | pression atmosphérique, en Pa | environ 101 300 Pa au niveau de la mer |
| $\rho$ | masse volumique du fluide, en kg/m³ | huile : 900 ; eau : 1 000 |
| $h$ | profondeur sous la surface libre, en m | 3 m pour une cuve de stockage |
| $S$ | surface du piston, en m² | Ø 100 mm : ≈ 78,54 cm² |
| $F$ | force pressante, en N | ≈ 94,2 kN pour un vérin Ø 100 à 120 bar |
| $d_1$, $d_2$ | courses des pistons, dans la même unité | 100 mm et 1 mm dans la presse du cours |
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

Dans le cours de Seconde, la [pression d'un gaz](../fil-4-matiere-contrainte/pression-fluides.md) donnait déjà la force d'un vérin, $F = p \times S$. Ce cours ajoute le poids du liquide, la transmission de Pascal et la poussée d'Archimède. Cette poussée est une force de plus dans l'[équilibre d'un solide](../fil-1-forces-equilibre/forces-poids-equilibre.md).

La force d'une presse, la pression relative et la poussée sont des [proportionnalités](../../mathematiques/fil-1-linearite/proportionnalite-fonctions.md). La pression absolue, elle, n'en est pas une : elle vaut déjà $p_0$ à la surface.

La suite du fil met le fluide en mouvement : le [débit](debit-continuite.md) dit à quelle vitesse le vérin avance, et la [puissance hydraulique](puissance-hydraulique-verins.md) réunit pression et débit.

# Exemple travaillé

**Une presse d'atelier a un vérin de diamètre 100 mm, alimenté en huile à 120 bar.** Un vérin est un cylindre où l'huile pousse un piston. Quelle force exerce-t-il ? Quelle pression suffit pour soulever une tonne ? On néglige les frottements et le poids du piston.

**Étape 1, la surface du piston.**

$$S = \frac{\pi \, D^2}{4} = \frac{\pi \times 0{,}1^2}{4} \approx 7{,}854 \times 10^{-3} \text{ m}^2 = 78{,}54 \text{ cm}^2$$

**Étape 2, la force à 120 bar.** On passe en pascals : 120 bar = $12 \times 10^6$ Pa.

$$F = p \times S = 12 \times 10^6 \times 7{,}854 \times 10^{-3} \approx 94\,200 \text{ N}$$

Le vérin pousse ≈ 94,2 kN, le poids d'environ 9,6 tonnes.

**Étape 3, la question inverse.** Le poids d'une tonne vaut $1\,000 \times 9{,}81 = 9\,810$ N. On isole la pression dans $F = p \times S$ :

$$p = \frac{F}{S} = \frac{9\,810}{7{,}854 \times 10^{-3}} \approx 1{,}25 \times 10^6 \text{ Pa} \approx 12{,}5 \text{ bar}$$

![Force d'un vérin de diamètre 100 mm, S ≈ 78,54 cm², en fonction de la pression : F = p S, soit ≈ 0,785 kN par bar ; ≈ 12,5 bar suffisent pour 9,81 kN, le poids d'une tonne ; à 120 bar, le vérin pousse ≈ 94,2 kN](img/pst-graphe-ex.svg)

**Sur le graphe.**

- **La droite bleue.** La force est proportionnelle à la pression : ≈ 0,785 kN par bar.
- **Le point orange.** ≈ 12,5 bar suffisent pour soulever une tonne.
- **Le point rouge.** À 120 bar, le vérin pousse ≈ 94,2 kN.
- **Interprétation.** La pression maximale est fixée par la **centrale hydraulique**, le groupe qui réunit la pompe et le réservoir. Pour obtenir plus de force, on choisit donc un diamètre plus grand.

# Pièges classiques

> **Piège classique** : multiplier des bars par des cm². **Copie fautive :** « $F = 120 \times 78{,}54 \approx 9\,425$ N ». **Diagnostic :** 1 bar sur 1 cm² donne 10 N, pas 1 N ; la force est 10 fois trop petite. **Correction :** en pascals et en m², $F = 12 \times 10^6 \times 7{,}854 \times 10^{-3} \approx 94\,200$ N.

> **Piège n°2** : croire que la poussée d'Archimède grandit avec la profondeur. **Copie fautive :** « à 1 m, $\Pi = 2{,}37$ N, donc à 2 m, $\Pi = 4{,}74$ N ». **Diagnostic :** la pression augmente autant dessus que dessous, l'écart ne change pas. **Correction :** pour un objet entièrement plongé, $\Pi = 2{,}37$ N partout.

> **Piège n°3** : mesurer $h$ depuis le fond. **Copie fautive :** « cuve de 3 m pleine d'huile, capteur à 1 m du fond : $h = 1$ m, donc 0,088 bar ». **Diagnostic :** $h$ se compte depuis la surface libre. **Correction :** $h = 3 - 1 = 2$ m, et la pression relative vaut environ 0,177 bar.

> **Piège n°4** : prendre le rapport des diamètres pour celui des surfaces. **Copie fautive :** « pistons de 12 mm et 60 mm : la force est multipliée par 5 ». **Diagnostic :** la surface dépend du carré du diamètre. **Correction :** le rapport des surfaces vaut $5^2 = 25$, la force est multipliée par 25.

> **Piège n°5** : prendre la masse volumique de l'objet. **Copie fautive :** « pièce d'acier dans l'huile : $\Pi = 7\,850 \times 9{,}81 \times V$ ». **Diagnostic :** ce produit est le poids de la pièce ; aucun objet ne coulerait. **Correction :** on prend celle du fluide déplacé, $\Pi = 900 \times 9{,}81 \times V$.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le fond d'une cuve d'eau

**Difficulté : 1/5**

**Énoncé.** Une cuve ouverte de liquide de refroidissement, assimilé à de l'eau, $\rho = 1\,000$ kg/m³, est remplie sur 2 m de hauteur. On prend $g = 9{,}81$ N/kg et une pression atmosphérique $p_0 = 101\,300$ Pa.

1. Calculer la pression relative au fond de la cuve, en pascals puis en bars.
2. Calculer la pression absolue au fond.

**Solution**

1. **Relative.** $p - p_0 = \rho g h = 1\,000 \times 9{,}81 \times 2 = 19\,620$ Pa, soit ≈ 0,196 bar.
2. **Absolue.** $p = 101\,300 + 19\,620 = 120\,920$ Pa, soit ≈ 1,21 bar.

::: demonstration

**Données.** $\rho = 1\,000$ kg/m³ ; $g = 9{,}81$ N/kg ; $h = 2$ m ; $p_0 = 101\,300$ Pa.

**On cherche.** La pression relative et la pression absolue au fond de la cuve.

**Raisonnement.** Démonstration directe : la cuve est ouverte et l'eau est au repos, on applique la loi de la statique des fluides.

**Étape 1, écrire les deux pressions.** La loi donne la pression absolue, puis la pression relative :

$$p = p_0 + \rho \, g \, h \qquad p - p_0 = \rho \, g \, h$$

**Étape 2, pression relative.** On remplace :

$$p - p_0 = 1\,000 \times 9{,}81 \times 2 = 19\,620 \text{ Pa}$$

Avec 1 bar = $10^5$ Pa, cela fait ≈ 0,196 bar.

**Étape 3, pression absolue.** On ajoute la pression de l'air :

$$p = 101\,300 + 19\,620 = 120\,920 \text{ Pa}$$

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
print(f"relative : {fr(relative)} Pa, soit {fr(relative / 1e5, 3)} bar")
print(f"absolue : {fr(absolute)} Pa, soit {fr(absolute / 1e5, 2)} bar")
```

![Exercice 1 : pression relative dans la cuve d'eau en fonction de la profondeur, p = 9 810 × h ; 19 620 Pa, soit ≈ 0,196 bar, au fond, à 2 m](img/pst-cuve-eau.svg)

**Sur le graphe.**

- **La droite bleue.** La pression relative croît de 9 810 Pa par mètre de profondeur.
- **Le point du fond.** À 2 m, elle vaut 19 620 Pa.
- **Interprétation.** Il faudrait environ 10 m d'eau pour ajouter 1 bar. Dans une cuve de quelques mètres, la pression due au liquide reste donc faible.

## Exercice 2 — Le flotteur de niveau

**Difficulté : 2/5**

Un flotteur sphérique de diamètre 80 mm et de masse 60 g flotte sur de l'huile, $\rho = 900$ kg/m³. On néglige la poussée de l'air.

1. Écrire la condition d'équilibre du flotteur.
2. Calculer le volume immergé.
3. Quelle fraction de la sphère est immergée ?

**Solution**

1. **Équilibre.** Le flotteur est immobile, la poussée a la même valeur que le poids : $\rho \, g \, V_{\text{imm}} = m \, g$.

2. **Volume immergé.** On simplifie par $g$ : $V_{\text{imm}} = m / \rho = 0{,}060 / 900 \approx 6{,}67 \times 10^{-5}$ m³, soit ≈ 66,7 cm³.

3. **Fraction.** Avec $r = 4$ cm, le volume de la sphère vaut $4 \pi r^3 / 3 \approx 268{,}1$ cm³. La fraction vaut $66{,}7 / 268{,}1 \approx 24{,}9$ %, environ un quart.

::: demonstration

**Données.** $m = 0{,}060$ kg ; $\rho = 900$ kg/m³ ; rayon $r = 4$ cm.

**On cherche.** Le volume immergé, puis sa part dans le volume de la sphère.

**Raisonnement.** Démonstration directe : l'équilibre des deux forces donne le volume immergé, que l'on compare au volume de la sphère.

:::: calcul Volume immergé
- [3] Le flotteur est immobile : d'après le principe d'inertie, la poussée d'Archimède compense son poids.

  $$\rho \, g \, V_{\text{imm}} = m \, g$$

- [4] On divise les deux membres par $\rho \, g$, qui n'est pas nul :

  $$V_{\text{imm}} = \frac{m}{\rho}$$

- [4] $V_{\text{imm}} = 0{,}060 / 900 \approx 6{,}67 \times 10^{-5}$ m³, soit ≈ 66,7 cm³.
- [1] Le flotteur déplace ≈ 66,7 cm³ d'huile.

::::

:::: calcul Fraction immergée
- [3] Le volume d'une sphère vaut :

  $$V = \frac{4}{3} \, \pi \, r^3$$

- [4] $V = 4 \times \pi \times 4^3 / 3 \approx 268{,}1$ cm³ et $66{,}7 / 268{,}1 \approx 0{,}249$.
- [1] La sphère est immergée à ≈ 24,9 %.

::::

**Conclusion.** Le flotteur déplace ≈ 66,7 cm³ d'huile, soit ≈ 24,9 % de son volume, environ un quart.

:::

```python run
from math import pi

MASS_KG = 0.060
OIL_DENSITY = 900       # kg/m³
RADIUS_CM = 4

immersed = MASS_KG / OIL_DENSITY * 1e6      # en cm³
sphere = 4 / 3 * pi * RADIUS_CM ** 3        # en cm³
share = 100 * immersed / sphere
print(f"volume immergé : {immersed:.1f} cm³".replace(".", ","))
print(f"sphère : {sphere:.1f} cm³ ; part : {share:.1f} %".replace(".", ","))
```

![Flotteur sphérique de 60 g dans l'huile : la poussée Π = ρ g V croît avec le volume immergé ; elle égale le poids, ≈ 0,589 N, pour ≈ 66,7 cm³, soit ≈ 24,9 % des ≈ 268,1 cm³ de la sphère](img/pst-graphe-ex1.svg)

**Sur le graphe.**

- **La droite bleue.** La poussée croît proportionnellement au volume immergé.
- **La droite rouge.** Le poids du flotteur, ≈ 0,589 N, reste le même.
- **Le point orange.** L'équilibre est au croisement, pour ≈ 66,7 cm³.
- **Interprétation.** Entièrement plongée, la sphère recevrait ≈ 2,37 N, ≈ 4 fois son poids : elle remonterait.

## Exercice 3 — Le manomètre du fond de cuve

**Difficulté : 3/5**

Une cuve ouverte de 3 m de haut contient de l'huile, $\rho = 900$ kg/m³. Un manomètre placé au fond lit 0,25 bar. On prend $g = 9{,}81$ N/kg.

1. Quelle pression lirait-il si la cuve était pleine ?
2. Quelle est la hauteur d'huile au-dessus du manomètre ?

**Solution**

1. **Cuve pleine.** Le manomètre lit la pression relative, $\rho g h = 900 \times 9{,}81 \times 3 \approx 26\,500$ Pa, soit ≈ 0,265 bar.

2. **Hauteur.** On divise la pression relative, 25 000 Pa, par $\rho g$ : $h = 25\,000 / 8\,829 \approx 2{,}83$ m. La cuve est remplie à ≈ 94 % de sa hauteur. Le manomètre sert ici de capteur de niveau.

::: demonstration

**Données.** $\rho = 900$ kg/m³ ; $g = 9{,}81$ N/kg ; hauteur de cuve 3 m ; lecture 0,25 bar = 25 000 Pa.

**On cherche.** La lecture cuve pleine, puis la hauteur d'huile actuelle.

**Raisonnement.** Démonstration directe : on applique la loi de la statique des fluides, puis on isole la hauteur.

:::: calcul Cuve pleine
- [3] La cuve est ouverte : la surface libre est à la pression atmosphérique $p_0$. L'huile est au repos et incompressible, donc la pression relative au fond vaut :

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
OIL_DENSITY = 900        # kg/m³
GRAVITY = 9.81           # N/kg
TANK_HEIGHT_M = 3
READING_PA = 0.25e5

full_bar = OIL_DENSITY * GRAVITY * TANK_HEIGHT_M / 1e5
level = READING_PA / (OIL_DENSITY * GRAVITY)
print(f"cuve pleine : {full_bar:.3f} bar".replace(".", ","))
print(f"niveau : {level:.2f} m".replace(".", ","))
```

![Manomètre au fond d'une cuve d'huile de 3 m : cuve pleine, il lirait ρ g h ≈ 0,265 bar ; il lit 0,25 bar, donc le niveau d'huile est à h ≈ 2,83 m au-dessus du capteur](img/pst-graphe-ex2.svg)

**Sur le graphe.**

- **La droite bleue.** La lecture du manomètre est proportionnelle au niveau d'huile.
- **Le point rouge.** 0,25 bar correspondent à ≈ 2,83 m.
- **Interprétation.** On lit le graphe à l'envers : la pression donne le niveau, sans voir l'intérieur de la cuve.

## Exercice 4 — Le cric hydraulique

**Difficulté : 3/5**

**Énoncé.** Un cric hydraulique d'atelier a un piston de pompe de diamètre 12 mm et un piston de levage de diamètre 60 mm. Il doit soulever une charge dont le poids vaut 6 000 N. On néglige les frottements et le poids de l'huile.

1. Calculer la pression dans le cric, en bars.
2. Quelle force faut-il exercer sur le piston de pompe ?
3. Le piston de pompe descend de 5 cm à chaque coup. Quand il remonte, un clapet retient l'huile sous la charge. Combien de coups faut-il pour lever la charge de 10 cm ?

**Solution**

1. **Pression.** $S_2 = \pi \times 0{,}03^2 \approx 2{,}827 \times 10^{-3}$ m², donc $p = F_2 / S_2 = 6\,000 / (2{,}827 \times 10^{-3}) \approx 2{,}12 \times 10^6$ Pa, soit ≈ 21,2 bar.
2. **Force.** Le rapport des surfaces vaut $(60 / 12)^2 = 25$ : $F_1 = 6\,000 / 25 = 240$ N.
3. **Coups.** Le volume se conserve : pour 10 cm de levage, le piston de pompe doit parcourir $25 \times 10 = 250$ cm, soit $250 / 5 = 50$ coups.

::: demonstration

**Données.** Diamètres $D_1 = 12$ mm et $D_2 = 60$ mm ; $F_2 = 6\,000$ N ; 5 cm par coup ; levée de 10 cm.

**On cherche.** La pression, la force sur le piston de pompe, puis le nombre de coups.

**Raisonnement.** Démonstration directe : la pression est la même dans tout le liquide (principe de Pascal). Le liquide est incompressible : le volume chassé par la pompe égale le volume reçu par le piston de levage.

**Étape 1, les relations.** La pression commune s'écrit de deux façons, et le volume aussi :

$$p = \frac{F_1}{S_1} = \frac{F_2}{S_2} \qquad S_1 \, d_1 = S_2 \, d_2$$

On isole la force et la course de la pompe. Le rapport des surfaces est le carré du rapport des diamètres :

$$F_1 = F_2 \times \left(\frac{D_1}{D_2}\right)^2 \qquad d_1 = d_2 \times \left(\frac{D_2}{D_1}\right)^2$$

**Étape 2, pression.** On remplace dans $p = F_2 / S_2$ :

$$p = \frac{6\,000}{\pi \times 0{,}03^2} \approx 2{,}12 \times 10^6 \text{ Pa}$$

**Étape 3, force sur la pompe.** Le rapport des diamètres vaut $12 / 60 = 0{,}2$ :

$$F_1 = 6\,000 \times 0{,}2^2 = 240 \text{ N}$$

**Étape 4, nombre de coups.** La course totale de la pompe vaut $d_1 = 10 \times 5^2 = 250$ cm, soit 50 coups de 5 cm.

**Conclusion.** Le cric travaille à environ 21,2 bar. Une force de 240 N suffit pour 6 000 N, mais il faut 50 coups de pompe pour lever la charge de 10 cm.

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
print(f"pression : {fr(pressure / 1e5)} bar ; rapport : {fr(ratio, 0)}")
print(f"force : {fr(pump_force, 0)} N ; coups : {fr(strokes, 0)}")
```

![Exercice 4 : cric hydraulique ; piston de pompe Ø 12 mm poussé par 240 N, piston de levage Ø 60 mm qui porte 6 000 N ; pression commune ≈ 21,2 bar ; 5 cm de pompe pour 2 mm de levage](img/pst-cric.svg)

**Sur le schéma.**

- **Le petit piston.** 240 N sur une surface 25 fois plus petite créent la même pression que la charge.
- **Le grand piston.** Il reçoit 25 fois plus de force, mais monte 25 fois moins : 2 mm par coup de 5 cm.
- **Interprétation.** Le cric échange de la course contre de la force. Le travail se conserve : $240 \times 2{,}5 = 600$ J à la pompe, $6\,000 \times 0{,}1 = 600$ J pour la charge.

## Exercice 5 — Plonger une pièce dans le bain de trempe

**Difficulté : 4/5**

**Énoncé.** Un palan descend une pièce d'acier de 50 kg, $\rho_{\text{acier}} = 7\,850$ kg/m³, dans un bain d'huile de trempe, $\rho_{\text{huile}} = 900$ kg/m³. La pièce reste suspendue, immobile, sans toucher le fond. Un **peson**, une balance à crochet, mesure la tension du câble. On néglige la poussée de l'air et on prend $g = 9{,}81$ N/kg.

1. Calculer le volume de la pièce et son poids.
2. Calculer la poussée d'Archimède et la tension du câble quand la pièce est entièrement immergée.
3. Montrer que la baisse relative de la tension vaut $\rho_{\text{huile}} / \rho_{\text{acier}}$. Que lirait le peson dans de l'eau, $\rho_{\text{eau}} = 1\,000$ kg/m³ ?

**Solution**

1. **Volume et poids.** $V = 50 / 7\,850 \approx 6{,}37 \times 10^{-3}$ m³ ; $P = 50 \times 9{,}81 = 490{,}5$ N.
2. **Immergée.** $\Pi = 900 \times 9{,}81 \times 6{,}37 \times 10^{-3} \approx 56{,}2$ N ; $T = 490{,}5 - 56{,}2 \approx 434{,}3$ N.
3. **Baisse relative.** $\Pi / P = \rho_{\text{huile}} V g / (\rho_{\text{acier}} V g) = 900 / 7\,850 \approx 11{,}5$ %. Dans l'eau, $\Pi \approx 62{,}5$ N et $T \approx 428{,}0$ N.

::: demonstration

**Données.** $m = 50$ kg ; $\rho_{\text{acier}} = 7\,850$ kg/m³ ; $\rho_{\text{huile}} = 900$ kg/m³ ; $\rho_{\text{eau}} = 1\,000$ kg/m³ ; $g = 9{,}81$ N/kg.

**On cherche.** La tension du câble, pièce immergée, et la baisse relative qu'apporte la poussée.

**Raisonnement.** Démonstration directe : la pièce est immobile, donc les forces se compensent, d'après le principe d'inertie. On compare ensuite la poussée au poids avec les masses volumiques.

**Étape 1, équilibre.** Le câble et l'huile portent ensemble la pièce :

$$T + \Pi = P$$

On isole la tension :

$$T = P - \Pi$$

**Étape 2, baisse relative.** Le poids s'écrit $P = \rho_{\text{acier}} \, g \, V$. On simplifie par $g \, V$ :

$$\frac{\Pi}{P} = \frac{\rho_{\text{huile}} \, g \, V}{\rho_{\text{acier}} \, g \, V} = \frac{\rho_{\text{huile}}}{\rho_{\text{acier}}}$$

**Étape 3, valeurs dans l'huile.** Le volume vaut $V = m / \rho_{\text{acier}} = 50 / 7\,850 \approx 6{,}37 \times 10^{-3}$ m³ :

$$\Pi = 900 \times 9{,}81 \times 6{,}37 \times 10^{-3} \approx 56{,}2 \text{ N}$$

Donc $T \approx 490{,}5 - 56{,}2 = 434{,}3$ N. La baisse relative vaut $900 / 7\,850 \approx 0{,}115$.

**Étape 4, valeurs dans l'eau.** $\Pi = 1\,000 \times 9{,}81 \times 6{,}37 \times 10^{-3} \approx 62{,}5$ N et $T \approx 490{,}5 - 62{,}5 = 428{,}0$ N.

**Conclusion.** Dans l'huile, la pièce ne tire plus que 434,3 N sur le câble, environ 11,5 % de moins que dans l'air. Dans l'eau, le peson lirait 428,0 N.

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
- **Interprétation.** À volume égal, une pièce en aluminium recevrait la même poussée. Comme elle est plus légère, la tension baisserait d'une part plus grande.

## Exercice 6 — La presse d'atelier

**Difficulté : 4/5**

La presse de l'exemple travaillé a un vérin **double effet** : l'huile peut arriver d'un côté ou de l'autre du piston. Le piston a un diamètre de 100 mm, la tige un diamètre de 56 mm, et la course est de 200 mm. Le circuit est à 120 bar.

On néglige les frottements. La face opposée à l'huile sous pression est à la pression atmosphérique.

![Presse d'atelier : un vérin double effet de diamètre 100 mm, tige de 56 mm, alimenté à 120 bar, pousse sur la pièce en extension par la face pleine et rentre par la face annulaire ; course 200 mm](img/pst-montage.svg)

1. Calculer la force en extension.
2. En rentrée, l'huile pousse sur la face annulaire, autour de la tige. Calculer sa surface et la force de rentrée.
3. Quel volume d'huile faut-il fournir pour chaque course ?

**Solution**

1. **Extension.** $F = p \, S = 12 \times 10^6 \times 7{,}854 \times 10^{-3} \approx 94\,200$ N.

2. **Rentrée.** $S_{\text{ann}} = \pi (0{,}1^2 - 0{,}056^2) / 4 \approx 5{,}391 \times 10^{-3}$ m², soit ≈ 53,91 cm². La force vaut $F = p \, S_{\text{ann}} = 12 \times 10^6 \times 5{,}391 \times 10^{-3} \approx 64\,700$ N, ≈ 31 % de moins qu'en extension.

3. **Volumes.** Le volume vaut $V = S \times c$, avec la course $c = 20$ cm. Extension : $78{,}54 \times 20 \approx 1\,571$ cm³, soit ≈ 1,57 L ; rentrée : $53{,}91 \times 20 \approx 1\,078$ cm³, soit ≈ 1,08 L.

::: demonstration

**Données.** $p = 12 \times 10^6$ Pa ; diamètre du piston $D = 0{,}100$ m ; diamètre de la tige $d_t = 0{,}056$ m ; course $c = 20$ cm.

**On cherche.** La force et le volume d'huile dans chaque sens.

**Raisonnement.** Démonstration directe : la pression est la même sur toute la face du piston, car le poids de l'huile est négligeable devant 120 bar. On applique $F = p \, S$ à chaque face.

:::: calcul Force en extension
- [3] Sur la face pleine :

  $$F_{\text{sortie}} = p \, \frac{\pi \, D^2}{4}$$

- [4] $F = 12 \times 10^6 \times 7{,}854 \times 10^{-3} \approx 94\,248$ N.
- [1] En extension, le vérin pousse ≈ 94,2 kN.

::::

:::: calcul Force en rentrée
- [3] Sur la face annulaire :

  $$F_{\text{rentrée}} = p \, \frac{\pi \left(D^2 - d_t^2\right)}{4}$$

- [4] $S_{\text{ann}} = \pi \times (0{,}01 - 0{,}003\,136) / 4 \approx 5{,}391 \times 10^{-3}$ m² et $F = 12 \times 10^6 \times 5{,}391 \times 10^{-3} \approx 64\,692$ N.
- [2] Rapport : $F_{\text{rentrée}} / F_{\text{sortie}} = 64\,692 / 94\,248 \approx 0{,}686$, et $1 - 0{,}686 \approx 0{,}31$.
- [1] En rentrée, le vérin tire ≈ 64,7 kN, ≈ 31 % de moins.

::::

:::: calcul Volumes d'huile
- [3] Le volume balayé vaut la surface fois la course :

  $$V = S \times c$$

- [4] $S$ en cm² et $c$ en cm donnent $V$ en cm³ : $78{,}54 \times 20 \approx 1\,571$ cm³ et $53{,}91 \times 20 \approx 1\,078$ cm³.
- [1] Il faut ≈ 1,57 L pour sortir la tige et ≈ 1,08 L pour la rentrer.

::::

**Conclusion.** À 120 bar, le vérin pousse ≈ 94,2 kN en extension et tire ≈ 64,7 kN en rentrée. Il faut ≈ 1,57 L d'huile pour sortir la tige, puis ≈ 1,08 L pour la rentrer.

:::

```python run
from math import pi

PRESSURE_PA = 120e5
BORE_M, ROD_M, STROKE_M = 0.100, 0.056, 0.200

full_area = pi * BORE_M ** 2 / 4
ring_area = pi * (BORE_M ** 2 - ROD_M ** 2) / 4
for name, area in (("extension", full_area), ("rentrée", ring_area)):
    force_kn = PRESSURE_PA * area / 1000
    litres = area * STROKE_M * 1000
    line = f"{name} : {area * 1e4:.2f} cm², {force_kn:.1f} kN, {litres:.2f} L"
    print(line.replace(".", ","))
```

![Forces du vérin de la presse à 120 bar : en extension, sur la face pleine de ≈ 78,54 cm², ≈ 94,2 kN ; en rentrée, sur la face annulaire de ≈ 53,91 cm², ≈ 64,7 kN, soit ≈ 31 % de moins ; volume d'huile pour la course de 200 mm : ≈ 1,57 L en extension, ≈ 1,08 L en rentrée](img/pst-graphe-ex3.svg)

**Sur le graphe.**

- **La barre bleue.** En extension, toute la face du piston travaille : ≈ 94,2 kN.
- **La barre orange.** En rentrée, la tige masque une partie de la face : ≈ 64,7 kN.
- **Interprétation.** Ce vérin tire moins fort qu'il ne pousse : quand les deux sens travaillent, on calcule les deux forces.

## Exercice 7 — Choisir le vérin d'une presse de démoulage (exercice pivot : sortir et arracher)

**Difficulté : 5/5**

**Énoncé.** Une presse doit pousser une pièce dans un moule avec 50 kN, puis l'arracher en rentrée avec 30 kN au moins. La centrale hydraulique peut fournir jusqu'à 160 bar. On néglige les frottements, et la face opposée à l'huile sous pression est à la pression atmosphérique.

Le catalogue propose des vérins de diamètres 50, 63, 80 et 100 mm ; pour le Ø 80, les tiges existent en 45 mm et 56 mm.

![Exercice 7 : presse de démoulage ; un vérin double effet pousse la pièce dans le moule avec 50 kN en extension, puis l'arrache avec 30 kN au moins en rentrée ; centrale jusqu'à 160 bar](img/pst-demoulage.svg)

**Rappel.** [Fonction carré et racine carrée](../../mathematiques/fil-1-linearite/fonctions-reference-second-degre.md) : sur $[0 \, ; +\infty[$, $x \mapsto x^2$ est croissante ; si $x \ge 0$, alors $x^2 \ge a$ équivaut à $x \ge \sqrt{a}$.

**Rappel.** [Équations et calcul littéral](../../mathematiques/fil-5-algorithmique/equations-calcul-litteral.md) : pour isoler $D$ dans $S = \pi D^2 / 4$, on multiplie par 4, on divise par $\pi$, puis on prend la racine carrée.

1. À 160 bar, quel diamètre minimal faut-il pour 50 kN ? Choisir le diamètre du catalogue.
2. Avec ce vérin, à quelle pression faut-il régler la centrale pour obtenir 50 kN ? On arrondira ce réglage à 100 bar.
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

**Étape 1, les formules.** En extension, il faut $p_{\max} \, \pi D^2 / 4 \ge F_{\text{sortie}}$. On isole $D^2$, puis on prend la racine carrée, qui est croissante :

$$D \ge \sqrt{\frac{4 \, F_{\text{sortie}}}{\pi \, p_{\max}}}$$

En rentrée, l'huile pousse sur la couronne entre le piston et la tige, de diamètre $d_t$ :

$$S_{\text{ann}} = \frac{\pi \left(D^2 - d_t^2\right)}{4}$$

**Étape 2, diamètre minimal.** On remplace :

$$D \ge \sqrt{\frac{4 \times 50\,000}{\pi \times 160 \times 10^5}} \approx 0{,}0631 \text{ m}$$

Le Ø 63 est juste en dessous : $160 \times 10^5 \times \pi \times 0{,}063^2 / 4 \approx 49\,900$ N. Le premier diamètre du catalogue qui convient est 80 mm.

**Étape 3, pression de réglage.** Avec $S \approx 5{,}027 \times 10^{-3}$ m², $p = F / S \approx 9{,}95 \times 10^6$ Pa, soit ≈ 99,5 bar. Réglée à 100 bar, la centrale donne $F \approx 50\,300$ N.

**Étape 4, rentrée.** Pour $d_t = 45$ mm, $S_{\text{ann}} \approx 3{,}436 \times 10^{-3}$ m² et $F = 10^7 \times S_{\text{ann}} \approx 34\,400$ N. Pour $d_t = 56$ mm, $S_{\text{ann}} \approx 2{,}564 \times 10^{-3}$ m² et $F \approx 25\,600$ N.

**Conclusion.** À 100 bar, le vérin Ø 80 pousse avec environ 50,3 kN. Seule la tige de 45 mm laisse assez de surface en rentrée : elle tire environ 34,4 kN, plus que les 30 kN demandés.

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
    push_kn = MAX_PRESSURE_PA * area(bore) / 1000
    print(f"Ø {fr(bore * 1000, 0)} à 160 bar : {fr(push_kn)} kN")
bore = next(b for b in BORES_M if MAX_PRESSURE_PA * area(b) >= PUSH_N)
needed_bar = PUSH_N / area(bore) / 1e5
print(f"choix Ø {fr(bore * 1000, 0)} ; pour 50 kN : {fr(needed_bar)} bar")
print(f"à 100 bar : sortie {fr(SETTING_PA * area(bore) / 1000)} kN")
for rod in RODS_M:
    pull = SETTING_PA * (area(bore) - area(rod))
    verdict = "convient" if pull >= PULL_MIN_N else "trop faible"
    print(f"tige {fr(rod * 1000, 0)} mm : {fr(pull / 1000)} kN ({verdict})")
```

![Exercice 7 : force de sortie à 160 bar en fonction du diamètre du vérin, F = p π D² / 4 ; 31,4 kN pour Ø 50, 49,9 kN pour Ø 63, 80,4 kN pour Ø 80 ; seuil de 50 kN franchi à D ≈ 63,1 mm](img/pst-demoulage-graphe.svg)

**Sur le graphe.**

- **La parabole bleue.** La force croît comme le carré du diamètre : doubler le diamètre multiplie la force par 4.
- **La ligne pointillée.** Le seuil de 50 kN est franchi à 63,1 mm, juste au-dessus du Ø 63.
- **Interprétation.** Le Ø 63 manque l'objectif d'environ 0,1 kN : on prend le diamètre suivant, puis on baisse la pression pour obtenir la force voulue.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit. On prend g = 9,81 N/kg.

1. Calculez la pression relative au fond d'une cuve ouverte remplie de 4 m d'eau, de masse volumique 1 000 kg/m³.
2. Une presse a des pistons de 2 cm² et de 60 cm². On appuie avec 150 N sur le petit. Quelle force reçoit le grand ?
3. Dans cette presse, le petit piston descend de 60 mm. De combien monte le grand ?
4. Sarah affirme : « Une bille d'acier plongée deux fois plus profond reçoit une poussée d'Archimède deux fois plus grande. » Vrai ou faux ? Justifiez par une phrase.
5. Cette question vient du cours de Seconde sur le vérin. De l'air à 5 bar pousse sur un piston de 800 mm². Calculez la force.

**Solution**

1. **39 240 Pa, soit environ 0,39 bar.** On multiplie 1 000 par 9,81, puis par 4. À revoir : [La pression hydrostatique](#la-pression-hydrostatique).
2. **4 500 N.** La surface est 30 fois plus grande, la force aussi. À revoir : [La force pressante et la presse](#la-force-pressante-et-la-presse).
3. **2 mm.** Le volume d'huile se conserve : la course est divisée par 30. À revoir : [Pascal : la pression se transmet](#pascal-la-pression-se-transmet).
4. **Faux : la poussée ne change pas.** Elle ne dépend que du liquide et du volume immergé. À revoir : [La poussée d'Archimède](#la-poussee-d-archimede).
5. **400 N.** 5 bar valent 0,5 N/mm², et 0,5 fois 800 donne 400. À revoir : [pression d'un gaz et force d'un vérin](../fil-4-matiere-contrainte/pression-fluides.md).

## L'essentiel

- La pression d'un liquide au repos grandit avec la profondeur sous la surface libre.
  - $\boldsymbol{p = p_0 + \rho \, g \, h}$
- Le manomètre lit la pression relative, l'écart avec la pression de l'air.
  - $\boldsymbol{p - p_0 = \rho \, g \, h}$
- La pression multipliée par la surface donne la force.
  - $\boldsymbol{F = p \times S}$
- Une presse multiplie la force par le rapport des surfaces et divise la course par ce même rapport.
  - $\boldsymbol{\dfrac{F_2}{F_1} = \dfrac{S_2}{S_1} = \dfrac{d_1}{d_2}}$
- La poussée d'Archimède vaut le poids du fluide déplacé.
  - $\boldsymbol{\Pi = \rho_{\text{fluide}} \, g \, V_{\text{immergé}}}$
- On calcule en pascals et en mètres carrés.
  - $\boldsymbol{1 \text{ bar} = 10^5 \text{ Pa}}$
- Image mentale : un cric. La main descend de beaucoup avec peu de force, la voiture monte d'un rien.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Convertir une pression | 1 bar = $10^5$ Pa ; 1 bar sur 1 cm² donne 10 N | Les formules |
| Calculer la pression d'une colonne | relative : $\rho \, g \, h$ ; absolue : $p_0 + \rho \, g \, h$ | Exercice 1 |
| Trouver un niveau avec un manomètre | $h$ = pression relative ÷ $(\rho \, g)$ | Exercice 3 |
| Calculer la force d'un vérin | $F = p \times S$, avec $S = \pi D^2 / 4$ | Exemple travaillé |
| Trouver la pression nécessaire | $p = F / S$ | Exemple travaillé |
| Multiplier une force par un cric | $F_1 = F_2 \, S_1 / S_2$ | Exercice 4 |
| Trouver une course | volumes égaux : $S_1 \, d_1 = S_2 \, d_2$ | Exercice 4 |
| Faire flotter un objet | $\rho_{\text{fluide}} \, V_{\text{imm}} = m$ | Exercice 2 |
| Calculer la tension d'un câble dans un fluide | $T = P - \Pi$, avec $P$ le poids | Exercice 5 |
| Calculer la force de rentrée | surface $\pi (D^2 - d_t^2) / 4$, avec $d_t$ le diamètre de la tige | Exercices 6 et 7 |
| Choisir un diamètre de vérin | $D \ge \sqrt{4 F / (\pi p)}$, puis le diamètre du catalogue au-dessus | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Christophe Ancey, *Mécanique des fluides*, chapitre 3 « Statique des fluides », École polytechnique fédérale de Lausanne](https://lhe.epfl.ch/cours/bachelor/slides/chapitre3.pdf) : preuves « L'équilibre d'une colonne de liquide » et « La poussée vient de l'écart de pression ».
- [R. Nave, *HyperPhysics*, « Pascal's Principle », Georgia State University (en anglais)](http://hyperphysics.phy-astr.gsu.edu/hbase/pasc.html) : preuve « Le principe de Pascal et le rapport des forces ».

## Vidéos et liens

- [Vidéo — Richard Paut : la statique des fluides, spécialité de Première](https://youtu.be/Cy-oUNHxVxg)
- [Vidéo — Christophe Finot : le principe de Pascal et la presse hydraulique](https://youtu.be/dfMlE1kkPA0)
- [Vidéo — Christophe Finot : la poussée d'Archimède et la loi de l'hydrostatique](https://youtu.be/19LTY60ucpI)
- [Vidéos : pression hydrostatique p = ρ g h (YouTube)](https://www.youtube.com/results?search_query=pression+hydrostatique+%CF%81gh+cours+premi%C3%A8re)
- [Vidéos : principe de Pascal et presse hydraulique (YouTube)](https://www.youtube.com/results?search_query=principe+de+Pascal+presse+hydraulique)
- [Vidéos : poussée d'Archimède, exercices (YouTube)](https://www.youtube.com/results?search_query=pouss%C3%A9e+d%27Archim%C3%A8de+exercice+corrig%C3%A9)
- [Annuaire des sites de physique (cours, exercices, annales)](../parcours/ressources.md)
