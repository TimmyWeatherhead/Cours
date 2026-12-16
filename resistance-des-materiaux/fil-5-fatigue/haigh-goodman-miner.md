---
id: Timmy-RDM-FAT-HGOO-001
titre: Contrainte moyenne et cumul du dommage, Haigh, Goodman, Miner
niveau: expert
classe: BAC+4
tags: [master, BC05, fatigue, contrainte moyenne, diagramme de Haigh, Goodman, Gerber, Soderberg, von Mises, Miner, dommage, rainflow, Eurocode 3]
ordre: 3
resume: Une contrainte moyenne de traction abaisse l'amplitude qu'une pièce supporte sans rompre en fatigue. Le diagramme de Haigh place le point de fonctionnement (σm, σa) face aux droites de Goodman et de Soderberg et à la parabole de Gerber ; le coefficient de sécurité se lit sur le rayon de charge. Un arbre fléchi et tordu se ramène à ce cas par von Mises. Quand les charges varient, la règle de Palmgren-Miner additionne les dommages, D = Σ nᵢ/Nᵢ, et la rupture est attendue pour D = 1.
---

> **Fil rouge 5 (concentrations de contraintes et fatigue)** · **Vient de** : [fatigue et courbe de Wöhler](fatigue-wohler.md), [concentrations de contraintes](concentrations-contraintes.md), [critères de Tresca et de von Mises](../fil-3-composees/criteres-tresca-von-mises.md) (fil 3), [flexion et torsion des arbres](../fil-3-composees/flexion-torsion-arbres.md) (fil 3) · **Sert à** : dimensionnement en fatigue des arbres et des assemblages soudés, calcul des structures en bureau d'études

> **Programme officiel** · Master Mécanique, fiche nationale RNCP38682 (France compétences) · bloc RNCP38682BC05 « Résoudre des problèmes complexes en mobilisant les concepts fondamentaux de mécanique » (compétence « Dimensionner ou modéliser tout ou partie de systèmes mécaniques et énergétiques en mettant en place les méthodes analytiques ou numériques adaptées » : effet de la contrainte moyenne, diagramme de Haigh, critères de Goodman, Gerber et Soderberg, chargement multiaxial, cumul du dommage de Palmgren-Miner)

# Ce que la notion représente

## La contrainte moyenne compte aussi

Le cours sur la [fatigue et la courbe de Wöhler](fatigue-wohler.md) mesure la tenue d'une pièce sous un cycle **alterné** : la contrainte oscille autour de zéro, autant en traction qu'en compression. C'est le cas de la flexion d'un arbre qui tourne.

Beaucoup de pièces travaillent autrement. Le crochet du palan, la vis serrée, le ressort de soupape oscillent autour d'une **contrainte moyenne** non nulle. L'expérience montre qu'une contrainte moyenne de traction **abaisse l'amplitude** que la pièce supporte sans rompre : la matière déjà tendue fissure plus vite.

::: facile
Un cycle a 2 morceaux : une moyenne et une amplitude.
La moyenne, c'est le milieu du cycle.
L'amplitude, c'est de combien on s'écarte du milieu.
Une moyenne en traction rend la pièce plus fragile.
Il faut alors réduire l'amplitude.
:::

## Un diagramme pour juger un point de fonctionnement

Le **diagramme de Haigh** porte la contrainte moyenne $\sigma_m$ en abscisse et l'amplitude $\sigma_a$ en ordonnée. Chaque façon de charger la pièce y devient un **point de fonctionnement**.

Une courbe limite relie deux points connus : la limite d'endurance $\sigma_D$ (cycle alterné, $\sigma_m = 0$) et la résistance à la rupture $R_m$ (charge statique, $\sigma_a = 0$). Les droites de **Goodman** et de **Soderberg** et la parabole de **Gerber** sont trois façons de les relier.

Sous la courbe, la pièce tient ; le **coefficient de sécurité** dit à quelle distance elle se trouve de la limite.

::: facile
On place le point de la pièce sur un graphique.
En bas à gauche : la pièce est tranquille.
Au-dessus de la courbe limite : la pièce casse un jour.
Le coefficient de sécurité dit combien on peut encore charger.
:::

## Des cycles qui changent : le dommage s'additionne

Le palan ne lève pas toujours 500 kg : un jour 125 kg, un autre 250 kg, parfois la charge maximale. Chaque niveau de contrainte use la pièce à sa façon.

La règle de **Palmgren-Miner** compte cette usure, le **dommage** $D$. Un cycle d'un niveau qui casse la pièce en $N$ cycles consomme $1/N$ de sa vie ; on additionne les parts, et la rupture est attendue quand $D$ atteint 1. Pour un signal irrégulier, on compte d'abord les cycles par la méthode **rainflow**.

::: facile
Chaque cycle use un peu la pièce.
Un gros cycle use beaucoup, un petit cycle use peu.
On additionne toutes les usures.
Quand le total vaut 1, la pièce est usée : elle casse.
:::

```mermaid
flowchart TB
    A["Cycle de contrainte"] --> B["Moyenne σm,<br/>amplitude σa"]
    B --> C["Point sur le<br/>diagramme de Haigh"]
    C --> D["Goodman, Gerber,<br/>Soderberg"]
    D --> E["Coefficient<br/>de sécurité s"]
    B --> F["Amplitude équivalente<br/>alternée"]
    F --> G["Wöhler : Nᵢ"]
    G --> H["Miner :<br/>D = Σ nᵢ/Nᵢ"]
```

> **À retenir** : une contrainte moyenne de traction **réduit l'amplitude admissible** ; le diagramme de Haigh donne le coefficient de sécurité sous une charge constante, la règle de Miner **additionne les dommages** quand la charge varie.

# Les formules

## Contrainte moyenne, amplitude et rapport de charge

Un **cycle** de contrainte va d'un minimum $\sigma_{\min}$ à un maximum $\sigma_{\max}$. Comme au cours sur la [courbe de Wöhler](fatigue-wohler.md), on le décrit par sa **contrainte moyenne** $\sigma_m$, son **amplitude** $\sigma_a$ et son **rapport de charge** $R$ :

$$\sigma_m = \frac{\sigma_{\max} + \sigma_{\min}}{2} \qquad \sigma_a = \frac{\sigma_{\max} - \sigma_{\min}}{2} \qquad R = \frac{\sigma_{\min}}{\sigma_{\max}}$$

L'**étendue** de contrainte est $\Delta\sigma = \sigma_{\max} - \sigma_{\min} = 2\,\sigma_a$ ; les normes de construction métallique raisonnent en étendue.

**Ce que cela représente.**

- **Données.** Le crochet du palan lève puis repose la charge : sa contrainte va de $\sigma_{\min} = 0$ à $\sigma_{\max} = 120$ MPa.
- **Méthode.** On applique les définitions : $\sigma_m = (120 + 0)/2$, $\sigma_a = (120 - 0)/2$ et $R = 0/120$.
- **Résultat.** $\sigma_m = \sigma_a = 60$ MPa, $\Delta\sigma = 120$ MPa et $R = 0$ : c'est un cycle **répété**.
- **Interprétation.** $R = -1$ pour un cycle alterné ($\sigma_m = 0$), comme la flexion d'un arbre qui tourne ; $R = 0$ pour un cycle répété, qui demande le diagramme de Haigh.

![Cycle répété dans le crochet du palan, qui lève puis repose la charge, graphe exact σ(t) = σm + σa sin(2π t/T) sur deux périodes T : σmax = 120 MPa, σmin = 0, contrainte moyenne σm = 60 MPa (tirets), amplitude σa = 60 MPa (flèche double de σm à σmax), étendue Δσ = 120 MPa, rapport R = σmin/σmax = 0](img/hgm-cycle.svg)

## Le diagramme de Haigh et ses courbes limites

On garde les notations du cours sur la [courbe de Wöhler](fatigue-wohler.md) : $\sigma'_D$ est la limite d'endurance de l'éprouvette polie, $\sigma_D$ celle de la **pièce**, corrigée par les facteurs de Marin. Sur le diagramme de Haigh de la pièce, chaque courbe limite part de $(0\,;\,\sigma_D)$. Goodman, Soderberg et Gerber s'écrivent :

$$\frac{\sigma_a}{\sigma_D} + \frac{\sigma_m}{R_m} = 1 \qquad \frac{\sigma_a}{\sigma_D} + \frac{\sigma_m}{R_e} = 1 \qquad \frac{\sigma_a}{\sigma_D} + \left(\frac{\sigma_m}{R_m}\right)^2 = 1$$

On y ajoute la **droite de Langer**, qui interdit la plastification au premier cycle : la contrainte maximale $\sigma_m + \sigma_a$ ne doit pas dépasser $R_e$.

$$\sigma_a + \sigma_m = R_e$$

**Ce que cela représente.**

- **Données.** Arbre du treuil en 42CrMo4 trempé et revenu : $R_e = 650$ MPa, $R_m = 900$ MPa, $\sigma_D \approx 224{,}7$ MPa (valeurs justifiées à l'exemple travaillé).
- **Méthode.** On isole l'amplitude admissible : $\sigma_a = \sigma_D\,(1 - \sigma_m/R_m)$ (Goodman), $\sigma_a = \sigma_D\,(1 - \sigma_m/R_e)$ (Soderberg), $\sigma_a = \sigma_D\,(1 - (\sigma_m/R_m)^2)$ (Gerber).
- **Résultat.** Pour $\sigma_m = 300$ MPa : $\sigma_a = 224{,}7 \times (1 - 300/900) \approx 149{,}8$ MPa (Goodman), $\approx 121{,}0$ MPa (Soderberg), $\approx 199{,}8$ MPa (Gerber).
- **Interprétation.** Soderberg est le plus prudent, Gerber le plus proche des essais sur aciers ductiles ; Goodman, entre les deux, est le plus employé en bureau d'études.

![Diagramme de Haigh de l'arbre du treuil en 42CrMo4 trempé et revenu (d = 45 mm, usiné, fiabilité 99 %), même échelle sur les deux axes, amplitude σa en fonction de la contrainte moyenne σm : droite de Goodman de σD = 224,7 MPa à Rm = 900 MPa (bleu), droite de Soderberg de σD à Re = 650 MPa (vert), parabole de Gerber de σD à Rm (violet), droite de Langer σa + σm = Re, de (0 ; 650) à (650 ; 0) (rouge, tirets) ; zone verte : sous Goodman et sous Langer](img/hgm-haigh.svg)

Une contrainte moyenne de **compression** ne réduit pas l'amplitude admissible : on prolonge en général la limite par l'horizontale $\sigma_a = \sigma_D$ à gauche de l'axe, et l'on garde Langer côté compression.

## Le coefficient de sécurité sur un rayon de charge

Quand toutes les charges grandissent ensemble, $\sigma_a$ et $\sigma_m$ restent proportionnelles : le point de fonctionnement $P$ glisse sur la demi-droite $OP$, le **rayon de charge**. Le **coefficient de sécurité en fatigue** $s$ est le facteur qui amène $P$ sur la courbe limite. Avec Goodman :

$$\frac{1}{s} = \frac{\sigma_a}{\sigma_D} + \frac{\sigma_m}{R_m}$$

**Ce que cela représente.**

- **Données.** Point de fonctionnement $P(\sigma_m\,;\,\sigma_a)$, droite de Goodman.
- **Méthode.** Le point $(s\,\sigma_m\,;\,s\,\sigma_a)$ du rayon de charge vérifie l'équation de Goodman : $s\,\sigma_a/\sigma_D + s\,\sigma_m/R_m = 1$.
- **Résultat.** On factorise par $s$ et l'on passe à l'inverse : $1/s = \sigma_a/\sigma_D + \sigma_m/R_m$. Soderberg remplace $R_m$ par $R_e$.
- **Interprétation.** $s = OG/OP$, où $G$ est l'intersection du rayon de charge et de la droite : on le lit directement sur le diagramme.

::: demonstration

**Données.** Point de fonctionnement $P(\sigma_m\,;\,\sigma_a)$ avec $\sigma_m > 0$ et $\sigma_a > 0$ ; courbes de Goodman et de Gerber de limite d'endurance $\sigma_D$.

**On cherche.** Le coefficient de sécurité $s$ le long du rayon de charge, pour Goodman puis pour Gerber.

**Raisonnement.** Démonstration directe : on écrit qu'un point du rayon de charge, multiple de $P$, est sur la courbe limite, puis on isole $s$.

:::: calcul Coefficient de sécurité de Goodman et de Gerber
- [3] Un point du rayon de charge s'écrit $(s\,\sigma_m\,;\,s\,\sigma_a)$, avec $s > 0$. Il est sur la droite de Goodman si :

  $$\frac{s\,\sigma_a}{\sigma_D} + \frac{s\,\sigma_m}{R_m} = 1$$

- [4] On met $s$ en facteur dans le membre de gauche :

  $$s\left(\frac{\sigma_a}{\sigma_D} + \frac{\sigma_m}{R_m}\right) = 1$$

- [4] La parenthèse et $s$ sont strictement positifs : on divise les deux membres par $s$.
- [2] Goodman :

  $$\frac{1}{s} = \frac{\sigma_a}{\sigma_D} + \frac{\sigma_m}{R_m}$$

- [3] Gerber : le même point est sur la parabole si :

  $$\frac{s\,\sigma_a}{\sigma_D} + \left(\frac{s\,\sigma_m}{R_m}\right)^2 = 1$$

- [4] On pose $A = (\sigma_m/R_m)^2$ et $B = \sigma_a/\sigma_D$, tous deux positifs ; l'équation devient un trinôme du second degré en $s$ :

  $$A\,s^2 + B\,s - 1 = 0$$

- [4] Son discriminant vaut $B^2 + 4A > 0$ ; le produit des racines, $-1/A$, est négatif : une racine est négative, l'autre positive. On garde la racine positive.
- [1] Résultat :

  $$\frac{1}{s_{\text{Goodman}}} = \frac{\sigma_a}{\sigma_D} + \frac{\sigma_m}{R_m} \qquad s_{\text{Gerber}} = \frac{-B + \sqrt{B^2 + 4A}}{2A}$$

::::

**Conclusion.** Sur le rayon de charge, $1/s = \sigma_a/\sigma_D + \sigma_m/R_m$ (Goodman, $s$ sans unité) ; Gerber donne $s$ comme racine positive de $A\,s^2 + B\,s - 1 = 0$. On vérifie toujours aussi Langer : $s_y = R_e/(\sigma_a + \sigma_m)$.

:::

## Chargement multiaxial : von Mises sur les amplitudes et sur les moyennes

L'arbre du treuil est fléchi et tordu. Comme il **tourne**, le point $A$ passe tour à tour en bas (tendu) et en haut (comprimé) : la flexion y est **alternée**. Le couple, lui, reste le même : la torsion est **constante**.

On ramène cet état à un cycle uniaxial en appliquant le [critère de von Mises](../fil-3-composees/criteres-tresca-von-mises.md) séparément aux amplitudes et aux moyennes :

$$\sigma_{a,\text{éq}} = \sqrt{\sigma_a^2 + 3\,\tau_a^2} \qquad \sigma_{m,\text{éq}} = \sqrt{\sigma_m^2 + 3\,\tau_m^2}$$

**Ce que cela représente.**

- **Données.** Arbre de 45 mm du [fil 3](../fil-3-composees/flexion-torsion-arbres.md), contraintes nominales en $A$ : $\sigma_a = 41{,}1$ MPa, $\sigma_m = 0$ ; $\tau_a = 0$, $\tau_m = 27{,}4$ MPa.
- **Méthode.** $\sigma_{a,\text{éq}} = \sqrt{41{,}1^2 + 0}$ et $\sigma_{m,\text{éq}} = \sqrt{0 + 3 \times 27{,}4^2} = \sqrt{3} \times 27{,}4$.
- **Résultat.** $\sigma_{a,\text{éq}} = 41{,}1$ MPa et $\sigma_{m,\text{éq}} \approx 47{,}5$ MPa, avant les coefficients d'entaille.
- **Interprétation.** La torsion constante devient une contrainte moyenne équivalente : elle déplace le point vers la droite du diagramme de Haigh.

![Contraintes nominales au point A de l'arbre du treuil de 45 mm pendant deux tours, graphes exacts en fonction de l'angle de rotation θ : la contrainte normale de flexion σ = σa cos θ est alternée, de +41,1 à −41,1 MPa (σm = 0) ; la contrainte tangentielle de torsion τ = 27,4 MPa reste constante (τa = 0, τm = 27,4 MPa)](img/hgm-arbre-etat.svg)

Cette méthode suppose que les composantes varient **en phase**, ou que l'une est constante, comme ici. Pour des chargements déphasés, on emploie des critères multiaxiaux dédiés (Crossland, Dang Van), hors de ce cours.

## L'amplitude équivalente alternée

Pour utiliser une courbe de Wöhler tracée en cycle alterné, on remplace le cycle $(\sigma_m\,;\,\sigma_a)$ par le cycle alterné **de même dommage**. Sur la droite de Goodman qui passe par le point, son amplitude $\sigma_{ar}$ est l'ordonnée à l'origine :

$$\sigma_{ar} = \frac{\sigma_a}{1 - \sigma_m / R_m}$$

**Ce que cela représente.**

- **Données.** Au pied du congé de l'arbre (exemple travaillé) : $\sigma_a = 74{,}4$ MPa et $\sigma_m = 69{,}8$ MPa ; $R_m = 900$ MPa.
- **Méthode.** $\sigma_{ar} = 74{,}4 / (1 - 69{,}8/900) = 74{,}4 / 0{,}922$.
- **Résultat.** $\sigma_{ar} \approx 80{,}7$ MPa.
- **Interprétation.** La torsion moyenne « coûte » environ 8 % d'amplitude ; c'est $\sigma_{ar}$ que l'on reporte sur la courbe de Wöhler pour trouver $N$.

## La règle de Palmgren-Miner

Une pièce subit $n_i$ cycles d'amplitude $\sigma_i$, pour lesquels la courbe de Wöhler donne une durée de vie $N_i$. La **règle de Palmgren-Miner** définit le **dommage** et prévoit la rupture quand il atteint 1 :

$$D = \sum_i \frac{n_i}{N_i} \qquad \text{rupture attendue pour} \qquad D = 1$$

**Ce que cela représente.**

- **Données.** Éprouvette polie en C45 : $N_1 \approx 15\,120$ cycles à 450 MPa et $N_2 \approx 110\,300$ cycles à 380 MPa (exercice 3) ; $n_1 = 5\,000$ et $n_2 = 50\,000$.
- **Méthode.** $D = n_1/N_1 + n_2/N_2 = 5\,000/15\,120 + 50\,000/110\,300$.
- **Résultat.** $D \approx 0{,}331 + 0{,}453 = 0{,}784 < 1$.
- **Interprétation.** Il reste en principe $1 - D \approx 0{,}216$ de la vie ; la durée de vie restante se calcule au niveau qui suit.

::: demonstration

**Données.** Une pièce soumise successivement à des blocs de $n_i$ cycles d'amplitude $\sigma_i$ ; la courbe de Wöhler donne $N_i$ cycles jusqu'à rupture sous l'amplitude $\sigma_i$ seule.

**On cherche.** La condition de rupture sous l'ensemble des blocs.

**Raisonnement.** Démonstration directe, à partir de l'hypothèse de Miner : le dommage d'un cycle ne dépend que de son amplitude, et non de l'histoire passée.

:::: calcul Cumul linéaire du dommage
- [3] Sous l'amplitude $\sigma_i$ seule, la pièce casse après $N_i$ cycles identiques. Si chaque cycle apporte le même dommage $d_i$ et que la rupture correspond au dommage 1 :

  $$N_i \times d_i = 1$$

- [4] $N_i$ est non nul : on divise par $N_i$.

  $$d_i = \frac{1}{N_i}$$

- [3] Les $n_i$ cycles du bloc $i$ apportent $n_i$ fois ce dommage, puisque, par hypothèse, $d_i$ ne dépend pas de l'histoire :

  $$D_i = \frac{n_i}{N_i}$$

- [4] Les dommages des blocs s'ajoutent, dans n'importe quel ordre, car l'addition est commutative.
- [2] Le dommage total vaut donc :

  $$D = \sum_i \frac{n_i}{N_i}$$

- [3] La rupture survient quand le dommage atteint celui d'une pièce cassée sous un seul niveau, c'est-à-dire 1.
- [1] Résultat :

  $$D = \sum_i \frac{n_i}{N_i} \qquad \text{rupture pour} \qquad D = 1$$

::::

**Conclusion.** La règle de Palmgren-Miner $D = \sum n_i/N_i$, sans unité, découle de l'hypothèse d'un dommage par cycle indépendant de l'histoire ; c'est aussi sa limite, car l'ordre des charges n'y joue aucun rôle.

:::

Pour calculer $N_i$, on prend la droite de Basquin du cours sur la [courbe de Wöhler](fatigue-wohler.md), de $(10^3\,;\,0{,}9\,R_m)$ à $(10^6\,;\,\sigma_D)$ en échelles logarithmiques. On l'écrit avec sa pente $k = -1/b$, où $b$ est l'exposant de Basquin de ce cours ; pour une éprouvette, on y met $\sigma'_D$ à la place de $\sigma_D$ :

$$N = 10^6 \left(\frac{\sigma_D}{\sigma}\right)^{k} \qquad k = \frac{3}{\log_{10}\left(0{,}9\,R_m/\sigma_D\right)}$$

**Ce que cela représente.**

- **Données.** Éprouvette polie en C45, $R_m = 630$ MPa et $\sigma'_D \approx 0{,}5\,R_m = 315$ MPa ; amplitude $\sigma = 450$ MPa.
- **Méthode.** $k = 3/\log_{10}(567/315) = 3/0{,}255$, puis $N = 10^6 \times (315/450)^{11{,}75}$.
- **Résultat.** $k \approx 11{,}75$ et $N \approx 15\,120$ cycles.
- **Interprétation.** $k$ est grand : une amplitude 10 % plus forte divise la durée de vie par environ 3. Les cycles les plus forts dominent le dommage.

![Courbe de Wöhler de l'éprouvette polie en C45, échelles logarithmiques : droite de Basquin de (10³ ; 567 MPa) à (10⁶ ; σ′D = 315 MPa), puis palier d'endurance ; à σ1 = 450 MPa la rupture survient après N1 ≈ 15 120 cycles, à σ2 = 380 MPa après N2 ≈ 110 300 cycles ; n1 cycles à σ1 consomment la fraction n1/N1 de la vie](img/hgm-wohler.svg)

## Les limites de la règle de Miner et le comptage rainflow

La règle de Miner est simple et additive, mais elle ignore l'**ordre des charges**. Les essais par blocs montrent qu'une séquence **forte puis faible** casse souvent avant $D = 1$ (la fissure amorcée par les gros cycles progresse ensuite sous les petits), et qu'une séquence **faible puis forte** dure souvent plus longtemps.

Deux autres limites comptent en bureau d'études :

- **Cycles sous la limite d'endurance.** Miner pur leur donne $N_i$ infini, donc aucun dommage. Une fois la pièce endommagée, ils deviennent nocifs : la variante **Miner élémentaire** prolonge la droite de Basquin sous $\sigma_D$, par prudence.
- **Dispersion.** On vise souvent $D \leq 0{,}5$, voire moins, plutôt que $D = 1$ (choix du bureau d'études ou de la norme).

Un signal réel n'est pas fait de blocs réguliers. La méthode de comptage **rainflow** (« goutte d'eau », normalisée par l'ASTM E1049) découpe l'historique en cycles fermés, chacun avec sa moyenne et son amplitude ; on applique ensuite Goodman puis Miner, cycle par cycle.

## Approfondissement : les catégories de détail de l'Eurocode 3 partie 1-9

Pour les assemblages soudés de charpente, la norme NF EN 1993-1-9 (Eurocode 3, partie 1-9, édition 2005, dont les valeurs sont citées ici ; une 2e génération, EN 1993-1-9:2025, est publiée) remplace la courbe de Wöhler du matériau par celle du **détail constructif**. Chaque détail a une **catégorie** $\Delta\sigma_C$ : l'étendue de contrainte qu'il supporte $2 \times 10^6$ fois.

La norme définit 14 catégories, de 160 à 36 MPa. Les courbes ont une pente $m = 3$ jusqu'à $5 \times 10^6$ cycles, puis $m = 5$ jusqu'à $10^8$ cycles :

$$\Delta\sigma_D = \left(\frac{2}{5}\right)^{1/3} \Delta\sigma_C \qquad \Delta\sigma_L = \left(\frac{5}{100}\right)^{1/5} \Delta\sigma_D$$

**Ce que cela représente.**

- **Données.** Catégorie $\Delta\sigma_C = 80$ MPa, par exemple un joint en croix soudé à pleine pénétration, dont la pièce rapportée a une longueur $\ell \leq 50$ mm dans le sens de la contrainte, d'après la présentation de la norme par A. Nussbaumer (EPFL).
- **Méthode.** $(2/5)^{1/3} \approx 0{,}7368$ et $(5/100)^{1/5} \approx 0{,}5493$ ; donc $\Delta\sigma_D = 0{,}7368 \times 80$, puis $\Delta\sigma_L = 0{,}5493 \times \Delta\sigma_D$.
- **Résultat.** $\Delta\sigma_D \approx 58{,}9$ MPa (limite de fatigue sous amplitude constante ; la norme tabule la valeur arrondie, 59 MPa) et $\Delta\sigma_L \approx 32{,}4$ MPa (limite de troncature).
- **Interprétation.** Les cycles sous $\Delta\sigma_L$ ne comptent pas ; entre $\Delta\sigma_L$ et $\Delta\sigma_D$, ils comptent avec la pente 5 : c'est une règle de Miner modifiée.

![Courbe de résistance à la fatigue de l'Eurocode 3 partie 1-9 pour la catégorie de détail ΔσC = 80 MPa, échelles logarithmiques : pente m = 3 jusqu'à 5 × 10⁶ cycles (ΔσD ≈ 58,9 MPa, limite de fatigue sous amplitude constante ; 59 MPa dans la norme), puis m = 5 jusqu'à 10⁸ cycles (ΔσL ≈ 32,4 MPa, limite de troncature), palier au-delà](img/hgm-eurocode.svg)

La norme raisonne en **étendue** $\Delta\sigma$, sans correction de contrainte moyenne : les contraintes résiduelles de soudage, proches de $R_e$, rendent la moyenne appliquée peu influente. Elle compte les cycles par rainflow ou par la méthode du réservoir, applique Miner et majore par un coefficient partiel $\gamma_{Mf}$ de 1,00 à 1,35 selon la méthode et les conséquences d'une rupture.

Prudence : la catégorie d'un détail se lit dans les tableaux du chapitre 8 de la norme elle-même, avec ses conditions de fabrication ; les valeurs de ce paragraphe illustrent la méthode et ne remplacent pas sa lecture.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\sigma_m$, $\sigma_a$ | contrainte moyenne et amplitude du cycle (MPa) | 60 MPa et 60 MPa, crochet du palan |
| $R$ | rapport de charge, $\sigma_{\min}/\sigma_{\max}$ | $-1$ pour la flexion d'un arbre qui tourne |
| $\Delta\sigma$ | étendue de contrainte, $2\,\sigma_a$ (MPa) | 120 MPa, crochet du palan |
| $\sigma'_D$ | limite d'endurance de l'éprouvette polie (MPa) | 450 MPa, 42CrMo4 ; 315 MPa, C45 |
| $\sigma_D$ | limite d'endurance de la pièce (MPa) | 224,7 MPa, arbre de 45 mm usiné |
| $q$, $q_s$ | sensibilités à l'entaille de Peterson, en flexion et en torsion | 0,964 et 0,978, congé de 3 mm, 42CrMo4 |
| $K_f$, $K_{fs}$ | coefficients effectifs en fatigue, en flexion et en torsion | 1,81 et 1,47 au pied du congé |
| $R_e$, $R_m$ | limite élastique, résistance à la rupture (MPa) | 650 MPa et 900 MPa, 42CrMo4 trempé et revenu |
| $s$ | coefficient de sécurité en fatigue | 2,45 (Goodman) au pied du congé |
| $\sigma_{a,\text{éq}}$, $\sigma_{m,\text{éq}}$ | amplitude et moyenne équivalentes de von Mises (MPa) | 74,4 MPa et 69,8 MPa au pied du congé |
| $\sigma_{ar}$ | amplitude alternée équivalente (MPa) | 80,7 MPa au pied du congé |
| $n_i$, $N_i$ | cycles subis, cycles jusqu'à rupture au niveau $i$ | $7{,}2 \times 10^6$ et $2{,}5 \times 10^8$ à pleine charge |
| $D$ | dommage de Miner (sans unité) | 0,030 en 20 000 h, arbre du treuil |
| $\Delta\sigma_C$ | catégorie de détail de l'Eurocode 3 (MPa) | 80 MPa, joint en croix à pleine pénétration |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    P1["Concentrations<br/>de contraintes : Kt"] --> N["Haigh, Goodman,<br/>Miner"]
    P2["Fatigue,<br/>courbe de Wöhler"] --> N
    P3["Von Mises<br/>(fil 3)"] --> N
    P4["Arbre du treuil<br/>(fil 3)"] --> N
    N --> S1["Arbres de<br/>transmission"]
    N --> S2["Assemblages soudés,<br/>Eurocode 3"]
```

Ce cours termine le fil 5. Les [concentrations de contraintes](concentrations-contraintes.md) donnent les coefficients $K_t$ de l'épaulement de l'arbre ; la [fatigue et la courbe de Wöhler](fatigue-wohler.md) donnent sa limite d'endurance $\sigma_D$ et le choix du 42CrMo4, vérifié en flexion seule.

L'arbre du treuil vient de la [flexion et torsion des arbres](../fil-3-composees/flexion-torsion-arbres.md) : son diamètre de 45 mm a été choisi en statique. Le [critère de von Mises](../fil-3-composees/criteres-tresca-von-mises.md) sert ici deux fois, sur les amplitudes et sur les moyennes.

# Exemple travaillé

**L'arbre du tambour du treuil, en 42CrMo4 trempé et revenu, usiné : $d = 45$ mm, épaulement à $D = 55$ mm, congé de 3 mm au point A. Dans cette section, $M_f = 367{,}9$ N·m et $M_t = 490{,}5$ N·m. Le cours sur la courbe de Wöhler l'a vérifié en flexion seule ($s \approx 3{,}02$). Ajouter la torsion constante ; calculer $s$ avec Goodman, Soderberg et Gerber.**

**Étape 1, le matériau.** Pour un diamètre de 40 à 100 mm, la fiche Saarstahl du 42CrMo4 trempé et revenu (acier allié de la norme NF EN ISO 683-2, qui remplace l'EN 10083-3) donne $R_e \geq 650$ MPa et $R_m$ de 900 à 1 100 MPa ; on prend les minimums.

**Étape 2, la limite d'endurance de la pièce.** Comme au cours sur la [courbe de Wöhler](fatigue-wohler.md), $\sigma'_D = 0{,}5\,R_m = 450$ MPa, puis les facteurs de Marin : surface usinée $k_a = 4{,}51\,R_m^{-0{,}265} \approx 0{,}7435$, taille $k_b \approx 0{,}825$, fiabilité 99 % $k_e = 0{,}814$.

$$\sigma_D = k_a\,k_b\,k_e\,\sigma'_D = 0{,}7435 \times 0{,}825 \times 0{,}814 \times 450 \approx 224{,}7 \text{ MPa}$$

**Étape 3, les coefficients d'entaille.** Le cours sur les [concentrations de contraintes](concentrations-contraintes.md) donne, pour ce congé, $K_t \approx 1{,}84$ en flexion et $K_{ts} \approx 1{,}48$ en torsion. Comme au cours sur la [courbe de Wöhler](fatigue-wohler.md), la sensibilité à l'entaille suit la formule de Peterson, $q = 1/(1 + a/r)$.

En torsion, Peterson garde la même forme avec une longueur caractéristique 0,6 fois plus petite : $0{,}015$ mm au lieu de $0{,}025$ mm devant $(2\,070/R_m)^{1{,}8}$. Cette constante est relevée dans McKelvey, Lee et Barkey (*Journal of Failure Analysis and Prevention*, 2012 : 0,01524 mm en torsion contre 0,0254 mm en flexion).

:::: calcul Sensibilités et coefficients effectifs du 42CrMo4
- [3] Longueur caractéristique de Peterson en flexion, avec $R_m = 900$ MPa :

  $$a = 0{,}025 \left(\frac{2\,070}{900}\right)^{1{,}8} \approx 0{,}112 \text{ mm}$$

- [4] En torsion, la constante est multipliée par 0,6 : $a_s = 0{,}6 \times 0{,}112 \approx 0{,}0672$ mm.
- [3] Sensibilités pour le congé $r = 3$ mm :

  $$q = \frac{1}{1 + 0{,}112/3} \approx 0{,}964 \qquad q_s = \frac{1}{1 + 0{,}0672/3} \approx 0{,}978$$

- [4] $a_s < a$, donc $a_s/r < a/r$ et $q_s > q$ : un acier est un peu plus sensible à l'entaille en torsion.
- [2] Coefficients effectifs en fatigue, $K_f = 1 + q\,(K_t - 1)$ et $K_{fs} = 1 + q_s\,(K_{ts} - 1)$ :

  $$K_f = 1 + 0{,}964 \times 0{,}84 \approx 1{,}81 \qquad K_{fs} = 1 + 0{,}978 \times 0{,}48 \approx 1{,}47$$

- [1] Résultat :

  $$K_f \approx 1{,}81 \qquad K_{fs} \approx 1{,}47$$

::::

**Étape 4, les contraintes au pied du congé.** Contraintes nominales du fil 3, $\sigma_{a,\text{nom}} = 32\,M_f/(\pi d^3) \approx 41{,}1$ MPa et $\tau_{m,\text{nom}} = 16\,M_t/(\pi d^3) \approx 27{,}4$ MPa, multipliées par les coefficients ; pour un acier ductile, on majore aussi la moyenne.

$$\sigma_a = 1{,}81 \times 41{,}1 \approx 74{,}4 \text{ MPa} \qquad \tau_m = 1{,}47 \times 27{,}4 \approx 40{,}3 \text{ MPa}$$

**Étape 5, von Mises.** L'arbre tourne : la flexion est alternée, la torsion constante. On applique le critère aux amplitudes, puis aux moyennes :

$$\sigma_{a,\text{éq}} = \sigma_a \approx 74{,}4 \text{ MPa} \qquad \sigma_{m,\text{éq}} = \sqrt{3}\,\tau_m \approx 69{,}8 \text{ MPa}$$

**Étape 6, Goodman.** On écrit d'abord la formule, puis l'application numérique :

$$\frac{1}{s} = \frac{\sigma_{a,\text{éq}}}{\sigma_D} + \frac{\sigma_{m,\text{éq}}}{R_m} = \frac{74{,}4}{224{,}7} + \frac{69{,}8}{900} \approx 0{,}331 + 0{,}078 = 0{,}409$$

On prend l'inverse : $s \approx 2{,}45$. Le rayon de charge coupe la droite de Goodman en $(170{,}7\,;\,182{,}1)$, soit 2,45 fois les coordonnées de $P$.

**Étape 7, Soderberg et Gerber.** Soderberg remplace $R_m$ par $R_e$ : $1/s = 0{,}331 + 69{,}8/650 \approx 0{,}438$, donc $s \approx 2{,}28$. Gerber, avec $A = (69{,}8/900)^2 \approx 0{,}00601$ et $B \approx 0{,}331$, donne la racine positive :

$$s = \frac{-B + \sqrt{B^2 + 4A}}{2A} \approx 2{,}87$$

**Étape 8, Langer et bilan.** La plastification au premier cycle demande $s_y = R_e/(\sigma_{a,\text{éq}} + \sigma_{m,\text{éq}}) = 650/144{,}2 \approx 4{,}51$ : elle est loin. La torsion moyenne fait passer $s$ de 3,02 (flexion seule) à 2,45 avec Goodman.

On vérifie toute la chaîne de calcul en Python, avec les mêmes formules qu'au cours sur la [courbe de Wöhler](fatigue-wohler.md) :

```python run
import math

FORCE = 4905.0                  # N, câble
SPAN = 300.0                    # mm, entre les paliers O et B
DRUM_RADIUS = 100.0             # mm
FILLET = 3.0                    # mm, rayon du congé
RE, RM = 650.0, 900.0           # MPa, 42CrMo4 +QT
PETERSON_BENDING = 0.025        # mm, constante de Peterson en flexion
PETERSON_RM = 2070.0            # MPa, résistance de référence de la loi
PETERSON_EXPONENT = 1.8
TORSION_RATIO = 0.6             # constante de torsion = 0,6 fois
MACHINED = (4.51, -0.265)       # Marin, surface usinée : ka = a Rm^b
SIZE = (1.24, -0.107)           # Marin, taille : kb = a d^b
K_E = 0.814                     # fiabilité 99 %
ENDURANCE_RATIO = 0.5           # sigma'D = 0,5 Rm
DIAMETER = 45.0                 # mm
KT, KTS = 1.84, 1.48            # épaulement 55/45, congé de 3 mm


def gerber_safety(amplitude, mean, sigma_d):
    """Racine positive de A s² + B s - 1 = 0."""
    a_coef = (mean / RM) ** 2
    b_coef = amplitude / sigma_d
    discriminant = b_coef ** 2 + 4 * a_coef
    return (-b_coef + math.sqrt(discriminant)) / (2 * a_coef)


bending = FORCE * SPAN / 4                       # N.mm, moment au point A
torque = FORCE * DRUM_RADIUS                     # N.mm, couple
strength_factor = (PETERSON_RM / RM) ** PETERSON_EXPONENT
length = PETERSON_BENDING * strength_factor      # mm, Peterson en flexion
length_torsion = TORSION_RATIO * length          # mm, Peterson en torsion
q = 1 / (1 + length / FILLET)
q_s = 1 / (1 + length_torsion / FILLET)
k_a = MACHINED[0] * RM ** MACHINED[1]
k_b = SIZE[0] * DIAMETER ** SIZE[1]
sigma_d = k_a * k_b * K_E * ENDURANCE_RATIO * RM
kf = 1 + q * (KT - 1)
kfs = 1 + q_s * (KTS - 1)
sigma_nom = 32 * bending / (math.pi * DIAMETER ** 3)
tau_nom = 16 * torque / (math.pi * DIAMETER ** 3)
amplitude = kf * sigma_nom                       # sigma a,éq (flexion seule)
tau_m = kfs * tau_nom
mean = math.sqrt(3) * tau_m                      # sigma m,éq (von Mises)
goodman = 1 / (amplitude / sigma_d + mean / RM)
soderberg = 1 / (amplitude / sigma_d + mean / RE)
gerber = gerber_safety(amplitude, mean, sigma_d)
langer = RE / (amplitude + mean)
print(f"q = {q:.3f} ; qs = {q_s:.3f} ; Kf = {kf:.2f} ; Kfs = {kfs:.2f}")
print(f"sigma D = {sigma_d:.1f} MPa")
print(f"sigma a,éq = {amplitude:.1f} MPa ; tau m = {tau_m:.1f} MPa ;"
      f" sigma m,éq = {mean:.1f} MPa")
print(f"Goodman {goodman:.2f} ; Soderberg {soderberg:.2f} ;"
      f" Gerber {gerber:.2f} ; Langer {langer:.2f}")
```

![Exemple travaillé, diagramme de Haigh exact de l'arbre en 42CrMo4, même échelle sur les deux axes : point de fonctionnement P (σm,éq = 69,8 MPa ; σa,éq = 74,4 MPa) au pied du congé ; rayon de charge OP prolongé (orange, tirets) ; il coupe Soderberg en (159,1 ; 169,7), Goodman en (170,7 ; 182,1) et Gerber en (200,3 ; 213,6) : s = 2,28 (Soderberg), 2,45 (Goodman), 2,87 (Gerber) ; Langer donne 4,51](img/hgm-graphe-ex.svg)

**Sur le graphe.**

- **Point orange P.** Le point de fonctionnement est dans la zone verte, près de l'origine, décalé vers la droite par la torsion.
- **Tirets orange.** Le rayon de charge coupe Soderberg, puis Goodman, puis Gerber, dans l'ordre des coefficients 2,28, 2,45 et 2,87.
- **Ligne rouge.** Langer est bien plus loin sur ce rayon : $s_y \approx 4{,}51$.
- **Interprétation.** Sous la pleine charge permanente, l'arbre ne garde plus la marge de 3 demandée au cours sur la courbe de Wöhler ; l'exercice 2 et l'exercice 6 cherchent la décision.

# Pièges classiques

> **Piège classique** : traiter la torsion constante comme une amplitude. L'arbre tourne, mais le couple ne change pas : $\tau_m = 40{,}3$ MPa et $\tau_a = 0$. Mettre $\sqrt{3}\,\tau$ dans l'amplitude donnerait $\sigma_{a,\text{éq}} \approx 102{,}0$ MPa au lieu de 74,4 MPa, et $s \approx 2{,}20$ au lieu de 2,45.

> **Piège n°2** : oublier Langer avec Gerber. La parabole de Gerber dépasse la droite $\sigma_a + \sigma_m = R_e$ pour les fortes moyennes : un point « sûr » pour Gerber peut plastifier dès le premier cycle. On calcule toujours $s_y = R_e/(\sigma_a + \sigma_m)$ et l'on garde le plus petit des deux.

> **Piège n°3** : croire que Miner est exact et indépendant de l'ordre. $D = 1$ n'est qu'une estimation : une séquence forte puis faible casse souvent avant. On garde une marge ($D \leq 0{,}5$ par exemple) et l'on ne néglige pas les petits cycles sans justification.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le tirant de la presse pneumatique

**Difficulté : 1/5**

Le tirant d'une presse pneumatique reste tendu en permanence ; à chaque coup, sa contrainte va de $\sigma_{\min} = 100$ MPa à $\sigma_{\max} = 200$ MPa. L'acier a $R_e = 400$ MPa et $R_m = 600$ MPa, et la limite d'endurance du tirant, facteurs de Marin compris, vaut $\sigma_D = 120$ MPa.

1. Calculer $\sigma_m$, $\sigma_a$ et $R$.
2. Calculer le coefficient de sécurité de Goodman.
3. Calculer la marge de Langer $s_y = R_e/\sigma_{\max}$. Le tirant convient-il pour $s \geq 1{,}5$ ?

**Solution**

1. **Cycle.** $\sigma_m = 150$ MPa, $\sigma_a = 50$ MPa, $R = 0{,}5$ : cycle ondulé.
2. **Goodman.** $1/s = 50/120 + 150/600 \approx 0{,}667$, d'où $s = 1{,}50$.
3. **Langer.** $s_y = 400/200 = 2{,}00$. Le tirant convient, tout juste en fatigue ($s = 1{,}50$).

::: demonstration

**Données.** $\sigma_{\min} = 100$ MPa ; $\sigma_{\max} = 200$ MPa ; $R_e = 400$ MPa ; $R_m = 600$ MPa ; $\sigma_D = 120$ MPa ; $s \geq 1{,}5$.

**On cherche.** $\sigma_m$, $\sigma_a$, $R$, puis le coefficient de Goodman $s$ et la marge de Langer $s_y$.

**Raisonnement.** Démonstration directe : on applique les définitions du cycle, puis la formule du rayon de charge établie dans « Les formules ».

:::: calcul Tirant en cycle ondulé
- [3] Paramètres du cycle :

  $$\sigma_m = \frac{200 + 100}{2} = 150 \text{ MPa} \qquad \sigma_a = \frac{200 - 100}{2} = 50 \text{ MPa}$$

- [4] Rapport de charge : $R = 100/200 = 0{,}5$, entre 0 et 1 : cycle ondulé.
- [3] Coefficient de Goodman sur le rayon de charge :

  $$\frac{1}{s} = \frac{\sigma_a}{\sigma_D} + \frac{\sigma_m}{R_m} = \frac{50}{120} + \frac{150}{600} \approx 0{,}4167 + 0{,}25 = 0{,}6667$$

- [4] On passe à l'inverse : $s = 1/0{,}6667 = 1{,}50$.
- [4] Marge de Langer : $s_y = R_e/(\sigma_m + \sigma_a) = 400/200 = 2{,}00$.
- [1] Résultat :

  $$s = 1{,}50 \qquad s_y = 2{,}00$$

::::

**Conclusion.** Le cycle a $\sigma_m = 150$ MPa, $\sigma_a = 50$ MPa et $R = 0{,}5$. Goodman donne $s = 1{,}50$ et Langer $s_y = 2{,}00$ : le tirant convient, juste au seuil demandé.

:::

```python run
SIGMA_MIN = 100.0       # MPa
SIGMA_MAX = 200.0       # MPa
RE = 400.0              # MPa
RM = 600.0              # MPa
SIGMA_D = 120.0         # MPa, limite d'endurance du tirant
REQUIRED = 1.5


def fr(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


sigma_m = (SIGMA_MAX + SIGMA_MIN) / 2
sigma_a = (SIGMA_MAX - SIGMA_MIN) / 2
ratio = SIGMA_MIN / SIGMA_MAX
goodman = 1 / (sigma_a / SIGMA_D + sigma_m / RM)
langer = RE / (sigma_m + sigma_a)
print(f"sigma m = {fr(sigma_m, 0)} MPa, sigma a = {fr(sigma_a, 0)} MPa, R = {fr(ratio, 1)}")
print(f"Goodman : s = {fr(goodman)} ; Langer : sy = {fr(langer)}")
verdict = "convient" if round(min(goodman, langer), 2) >= REQUIRED else "ne convient pas"
print(f"pour s >= {fr(REQUIRED, 1)} : le tirant {verdict}")
```

![Exercice 1 : diagramme de Haigh exact du tirant, même échelle sur les deux axes : droite de Goodman de σD = 120 MPa à Rm = 600 MPa (bleu), droite de Langer σa + σm = Re = 400 MPa (rouge, tirets) ; point P (150 ; 50) ; le rayon de charge OP coupe Goodman en G (225 ; 75) : s = OG/OP = 1,50](img/hgm-tirant-haigh.svg)

**Sur le graphe.**

- **Droite bleue.** Goodman, de 120 MPa sur l'axe des amplitudes à 600 MPa sur l'axe des moyennes.
- **Point P.** Le cycle du tirant, (150 ; 50), sous la droite.
- **Rayon de charge.** La demi-droite $OP$ coupe Goodman en $G$ (225 ; 75) : $OG$ vaut 1,5 fois $OP$.
- **Interprétation.** La contrainte moyenne de 150 MPa consomme un quart de la marge ; sans elle, la même amplitude de 50 MPa donnerait $s = 2{,}4$.

## Exercice 2 — Un arbre plus gros

**Difficulté : 2/5**

Pour retrouver $s \geq 3$ sous pleine charge permanente, on grossit l'arbre : $d = 50$ mm, $D = 60$ mm, même congé de 3 mm, même acier 42CrMo4 usiné ($R_e = 650$ MPa, $R_m = 900$ MPa, fiabilité 99 %).

Le congé ne change pas : les sensibilités de l'exemple travaillé restent valables, $q \approx 0{,}964$ en flexion et $q_s \approx 0{,}978$ en torsion. Les formules de Pilkey du cours sur les [concentrations de contraintes](concentrations-contraintes.md) donnent $K_t \approx 1{,}87$ et $K_{ts} \approx 1{,}50$.

1. Calculer la limite d'endurance $\sigma_D$ de ce nouvel arbre.
2. Calculer l'amplitude et la moyenne équivalentes de von Mises au pied du congé.
3. Calculer le coefficient de sécurité avec Goodman, Soderberg et Gerber, puis la marge de Langer. Conclure.

**Solution**

1. **Endurance.** $k_b = 1{,}24 \times 50^{-0{,}107} \approx 0{,}816$, d'où $\sigma_D \approx 222{,}2$ MPa : à peine moins qu'à 45 mm.
2. **Contraintes.** $K_f \approx 1{,}84$ et $K_{fs} \approx 1{,}49$ ; $\sigma_a \approx 55{,}1$ MPa ; $\tau_m \approx 29{,}8$ MPa, d'où $\sigma_{m,\text{éq}} \approx 51{,}5$ MPa.
3. **Coefficients.** Goodman $s \approx 3{,}28$ ; Soderberg $s \approx 3{,}05$ ; Gerber $s \approx 3{,}84$ ; Langer $s_y \approx 6{,}09$. L'arbre de 50 mm respecte $s \geq 3$ avec les trois critères.

::: demonstration

**Données.** $M_f = 367\,875$ N·mm, $M_t = 490\,500$ N·mm ; $d = 50$ mm ; $K_t = 1{,}87$, $K_{ts} = 1{,}50$, $q = 0{,}964$, $q_s = 0{,}978$ ; $k_a = 0{,}7435$, $k_e = 0{,}814$, $\sigma'_D = 450$ MPa ; $R_e = 650$ MPa, $R_m = 900$ MPa.

**On cherche.** $\sigma_D$, $\sigma_{a,\text{éq}}$, $\sigma_{m,\text{éq}}$, puis $s$ pour chaque critère.

**Raisonnement.** Démonstration directe : facteurs de Marin, contraintes nominales majorées par $K_f$ et $K_{fs}$, von Mises sur les amplitudes et sur les moyennes, puis les formules du rayon de charge.

:::: calcul Coefficients de sécurité de l'arbre de 50 mm
- [3] Facteur de taille, $d = 50$ mm étant dans le domaine de validité (au plus 51 mm) :

  $$k_b = 1{,}24 \times 50^{-0{,}107} \approx 0{,}816$$

- [4] Limite d'endurance de la pièce : $\sigma_D = 0{,}7435 \times 0{,}816 \times 0{,}814 \times 450 \approx 222{,}2$ MPa.
- [3] Contraintes nominales sur le petit diamètre :

  $$\sigma_{a,\text{nom}} = \frac{32 \times 367\,875}{\pi \times 50^3} \approx 30{,}0 \text{ MPa} \qquad \tau_{m,\text{nom}} = \frac{16 \times 490\,500}{\pi \times 50^3} \approx 20{,}0 \text{ MPa}$$

- [4] Coefficients effectifs, chacun avec sa sensibilité : $K_f = 1 + 0{,}964 \times 0{,}87 \approx 1{,}84$ et $K_{fs} = 1 + 0{,}978 \times 0{,}50 \approx 1{,}49$.
- [3] Contraintes au pied du congé, puis von Mises sur la moyenne :

  $$\sigma_{a,\text{éq}} = 1{,}84 \times 30{,}0 \approx 55{,}1 \text{ MPa} \qquad \sigma_{m,\text{éq}} = \sqrt{3} \times 1{,}49 \times 20{,}0 \approx 51{,}5 \text{ MPa}$$

- [3] Goodman : on remplace dans $1/s = \sigma_a/\sigma_D + \sigma_m/R_m$.

  $$\frac{1}{s} = \frac{55{,}1}{222{,}2} + \frac{51{,}5}{900} \approx 0{,}248 + 0{,}057 = 0{,}305$$

- [4] On prend l'inverse, la somme étant positive : $s \approx 3{,}28$.
- [3] Soderberg : $1/s = 0{,}248 + 51{,}5/650 \approx 0{,}327$, donc $s \approx 3{,}05$.
- [4] Gerber : $A = (51{,}5/900)^2 \approx 0{,}00328$ et $B \approx 0{,}248$, puis la racine positive du trinôme :

  $$s = \frac{-B + \sqrt{B^2 + 4A}}{2A} = \frac{-0{,}2480 + \sqrt{0{,}06152 + 0{,}01312}}{0{,}00656} \approx 3{,}84$$

- [3] Langer : $s_y = R_e/(\sigma_a + \sigma_m) = 650/106{,}7 \approx 6{,}09$.
- [1] Résultat :

  $$s_{\text{Goodman}} \approx 3{,}28 \qquad s_{\text{Soderberg}} \approx 3{,}05 \qquad s_{\text{Gerber}} \approx 3{,}84 \qquad s_y \approx 6{,}09$$

::::

**Conclusion.** L'arbre de 50 mm a $\sigma_D \approx 222{,}2$ MPa, $\sigma_{a,\text{éq}} \approx 55{,}1$ MPa et $\sigma_{m,\text{éq}} \approx 51{,}5$ MPa au pied du congé ; son coefficient de sécurité vaut 3,28 avec Goodman (3,05 avec Soderberg, 3,84 avec Gerber, 6,09 pour Langer) : il respecte $s \geq 3$.

:::

```python run
import math

FORCE = 4905.0                  # N, câble
SPAN = 300.0                    # mm, entre les paliers O et B
DRUM_RADIUS = 100.0             # mm
FILLET = 3.0                    # mm, rayon du congé
RE, RM = 650.0, 900.0           # MPa, 42CrMo4 +QT
PETERSON_BENDING = 0.025        # mm, constante de Peterson en flexion
PETERSON_RM = 2070.0            # MPa, résistance de référence de la loi
PETERSON_EXPONENT = 1.8
TORSION_RATIO = 0.6             # constante de torsion = 0,6 fois
MACHINED = (4.51, -0.265)       # Marin, surface usinée : ka = a Rm^b
SIZE = (1.24, -0.107)           # Marin, taille : kb = a d^b
K_E = 0.814                     # fiabilité 99 %
ENDURANCE_RATIO = 0.5           # sigma'D = 0,5 Rm
DIAMETER = 50.0                 # mm, arbre grossi
KT, KTS = 1.87, 1.50            # épaulement 60/50, congé de 3 mm


def gerber_safety(amplitude, mean, sigma_d):
    """Racine positive de A s² + B s - 1 = 0."""
    a_coef = (mean / RM) ** 2
    b_coef = amplitude / sigma_d
    discriminant = b_coef ** 2 + 4 * a_coef
    return (-b_coef + math.sqrt(discriminant)) / (2 * a_coef)


bending = FORCE * SPAN / 4                       # N.mm, moment au point A
torque = FORCE * DRUM_RADIUS                     # N.mm, couple
strength_factor = (PETERSON_RM / RM) ** PETERSON_EXPONENT
length = PETERSON_BENDING * strength_factor      # mm, Peterson en flexion
length_torsion = TORSION_RATIO * length          # mm, Peterson en torsion
q = 1 / (1 + length / FILLET)
q_s = 1 / (1 + length_torsion / FILLET)
k_a = MACHINED[0] * RM ** MACHINED[1]
k_b = SIZE[0] * DIAMETER ** SIZE[1]
sigma_d = k_a * k_b * K_E * ENDURANCE_RATIO * RM
kf = 1 + q * (KT - 1)
kfs = 1 + q_s * (KTS - 1)
sigma_nom = 32 * bending / (math.pi * DIAMETER ** 3)
tau_nom = 16 * torque / (math.pi * DIAMETER ** 3)
amplitude = kf * sigma_nom                       # sigma a,éq (flexion seule)
tau_m = kfs * tau_nom
mean = math.sqrt(3) * tau_m                      # sigma m,éq (von Mises)
goodman = 1 / (amplitude / sigma_d + mean / RM)
soderberg = 1 / (amplitude / sigma_d + mean / RE)
gerber = gerber_safety(amplitude, mean, sigma_d)
langer = RE / (amplitude + mean)
print(f"q = {q:.3f} ; qs = {q_s:.3f}")
print(f"kb = {k_b:.3f} ; sigma D = {sigma_d:.1f} MPa")
print(f"sigma a,éq = {amplitude:.1f} MPa ; sigma m,éq = {mean:.1f} MPa")
print(f"Goodman : s = {goodman:.2f}")
print(f"Soderberg : s = {soderberg:.2f}")
print(f"Gerber : s = {gerber:.2f}")
print(f"Langer : s = {langer:.2f}")
```

![Exercice 2, diagramme de Haigh exact, même échelle sur les deux axes : point P de l'arbre 45/55 mm (69,8 ; 74,4) et point P′ de l'arbre 50/60 mm (51,5 ; 55,1), congé de 3 mm ; courbes de l'arbre de 50 mm, Goodman de σD = 222,2 MPa à Rm = 900 MPa ; le rayon de charge de P′ coupe Goodman en (168,8 ; 180,5) : s = 3,28 (Goodman), 3,05 (Soderberg), 3,84 (Gerber), Langer 6,09](img/hgm-graphe-ex1.svg)

**Sur le graphe.**

- **Point gris P.** L'arbre de 45 mm de l'exemple travaillé.
- **Point orange P′.** L'arbre de 50 mm : les contraintes baissent comme $1/d^3$, soit 27 % de moins, alors que $\sigma_D$ ne perd que 1 %.
- **Point bleu.** Le rayon de charge de P′ coupe Goodman en $(168{,}8\,;\,180{,}5)$, à 3,28 fois P′.
- **Interprétation.** Grossir l'arbre de 5 mm suffit à retrouver la marge de 3, même sous pleine charge permanente.

## Exercice 3 — Essai par blocs et ordre des charges

**Difficulté : 3/5**

Une éprouvette polie en C45 ($R_m = 630$ MPa, $\sigma'_D = 315$ MPa) est essayée en flexion rotative (cycle alterné). Sa courbe de Wöhler est la droite de Basquin de $(10^3\,;\,0{,}9\,R_m)$ à $(10^6\,;\,\sigma'_D)$, comme au cours sur la [courbe de Wöhler](fatigue-wohler.md). On applique 5 000 cycles à 450 MPa, puis on poursuit à 380 MPa jusqu'à rupture.

1. Calculer la pente $k$ de la droite de Basquin, puis $N_1$ à 450 MPa et $N_2$ à 380 MPa.
2. Calculer le dommage après le premier bloc, puis le nombre de cycles à 380 MPa avant la rupture prévue par Miner.
3. Que prévoit Miner si l'on inverse l'ordre des blocs ? Que montrent les essais ?

**Solution**

1. **Courbe.** $k = 3/\log_{10}(567/315) \approx 11{,}75$ ; $N_1 \approx 15\,120$ cycles et $N_2 \approx 110\,300$ cycles.
2. **Miner.** $D_1 = 5\,000/15\,120 \approx 0{,}331$ ; il reste $(1 - 0{,}331) \times 110\,300 \approx 73\,800$ cycles à 380 MPa, soit 78 800 cycles en tout.
3. **Ordre.** Miner donne le même dommage total, car la somme ne dépend pas de l'ordre. Les essais montrent qu'une séquence forte puis faible casse souvent avant, avec $D < 1$.

::: demonstration

**Données.** $R_m = 630$ MPa ; $\sigma'_D = 315$ MPa à $10^6$ cycles ; $0{,}9\,R_m = 567$ MPa à $10^3$ cycles ; $n_1 = 5\,000$ cycles à $\sigma_1 = 450$ MPa, puis $\sigma_2 = 380$ MPa.

**On cherche.** $k$, $N_1$, $N_2$, $D_1$ et le nombre $n_2$ de cycles à 380 MPa avant rupture.

**Raisonnement.** Démonstration directe : on écrit la droite de Basquin en échelles logarithmiques, puis on applique la règle de Miner avec $D = 1$ à la rupture.

:::: calcul Basquin et cumul de Miner
- [3] La droite de Basquin s'écrit $N = 10^6 (\sigma'_D/\sigma)^k$. Elle passe par $(10^3\,;\,567)$ :

  $$10^3 = 10^6 \left(\frac{315}{567}\right)^{k}$$

- [4] On divise par $10^6$ ; les deux membres sont strictement positifs, on passe au logarithme décimal : $-3 = k \log_{10}(315/567)$, soit $k = 3/\log_{10}(567/315)$.
- [2] Application numérique :

  $$k = \frac{3}{\log_{10} 1{,}8} = \frac{3}{0{,}2553} \approx 11{,}75$$

- [3] Durées de vie aux deux niveaux :

  $$N_1 = 10^6 \left(\frac{315}{450}\right)^{11{,}75} \approx 15\,120 \qquad N_2 = 10^6 \left(\frac{315}{380}\right)^{11{,}75} \approx 110\,300$$

- [3] Dommage du premier bloc : $D_1 = n_1/N_1 = 5\,000/15\,120 \approx 0{,}331$.
- [4] Rupture prévue quand $D_1 + n_2/N_2 = 1$ ; on retranche $D_1$, puis on multiplie par $N_2$, positif :

  $$n_2 = (1 - D_1)\,N_2 = 0{,}669 \times 110\,300 \approx 73\,800$$

- [4] L'addition est commutative : dans l'ordre inverse, Miner donne le même total.
- [1] Résultat :

  $$k \approx 11{,}75 \qquad D_1 \approx 0{,}331 \qquad n_2 \approx 73\,800 \text{ cycles}$$

::::

**Conclusion.** Miner prévoit la rupture après 73 800 cycles à 380 MPa, soit 78 800 cycles en tout ; l'ordre des blocs n'y change rien, alors que les essais montrent un effet de séquence.

:::

```python run
import math

RM = 630.0                    # MPa, C45
SIGMA_D_SPECIMEN = 0.5 * RM   # MPa, éprouvette polie
LOW_CYCLE_RATIO = 0.9         # 0,9 Rm à 10^3 cycles
N_LOW, N_KNEE = 1e3, 1e6      # cycles, les deux points de Basquin
STRESS_1, STRESS_2 = 450.0, 380.0   # MPa, les deux blocs
FIRST_BLOCK = 5000            # cycles à 450 MPa

decades = math.log10(N_KNEE / N_LOW)
slope = decades / math.log10(LOW_CYCLE_RATIO * RM / SIGMA_D_SPECIMEN)


def cycles_to_failure(stress):
    """Durée de vie N sur la droite de Basquin, N = 10^6 (sigma'D/sigma)^k."""
    return N_KNEE * (SIGMA_D_SPECIMEN / stress) ** slope


def round_to(value, step):
    """Arrondi au multiple de step le plus proche, comme dans le texte."""
    return step * round(value / step)


life_1 = cycles_to_failure(STRESS_1)
life_2 = cycles_to_failure(STRESS_2)
damage_1 = FIRST_BLOCK / life_1
remaining = (1 - damage_1) * life_2
total = FIRST_BLOCK + remaining
print(f"k = {slope:.2f}")
print(f"N1 = {round_to(life_1, 10)} cycles ; "
      f"N2 = {round_to(life_2, 100)} cycles")
print(f"D1 = {damage_1:.3f}")
print(f"cycles à 380 MPa : {round_to(remaining, 100)}")
print(f"total : {round_to(total, 100)} cycles")
```

![Exercice 3, dommage de Miner D en fonction du nombre total de cycles n, graphe exact : 5 000 cycles à 450 MPa (pente 1/15 120) portent D à 0,331 ; puis à 380 MPa (pente 1/110 300), D atteint 1 après 73 800 cycles de plus, soit 78 800 cycles en tout](img/hgm-graphe-ex2.svg)

**Sur le graphe.**

- **Segment orange.** À 450 MPa, le dommage monte vite : 0,331 en 5 000 cycles.
- **Segment violet.** À 380 MPa, la pente est 7 fois plus faible ; $D$ atteint 1 à 78 800 cycles.
- **Tirets rouges.** La rupture est prévue à $D = 1$.
- **Interprétation.** Miner trace des segments de droite : le dommage n'y garde aucune mémoire de l'ordre, d'où sa limite.

## Exercice 4 — La bielle de la presse à découper

**Difficulté : 3/5**

La bielle d'une presse à découper donne 60 coups par minute. Au point le plus chargé, sa contrainte va de $-130$ MPa à $+330$ MPa à chaque coup. L'acier a $R_e = 600$ MPa et $R_m = 800$ MPa ; la limite d'endurance de la bielle, facteurs de Marin compris, vaut $\sigma_D = 200$ MPa.

Sa courbe de Wöhler est la droite de Basquin de $(10^3\,;\,0{,}9\,R_m)$ à $(10^6\,;\,\sigma_D)$, comme au cours sur la [courbe de Wöhler](fatigue-wohler.md).

1. Calculer $\sigma_m$ et $\sigma_a$, puis vérifier Langer.
2. Calculer l'amplitude alternée équivalente $\sigma_{ar}$ (Goodman) et la comparer à $\sigma_D$.
3. Calculer la pente $k$ de la droite de Basquin, la durée de vie $N$ et la durée de service en heures.

**Solution**

1. **Cycle.** $\sigma_m = 100$ MPa, $\sigma_a = 230$ MPa ; $\sigma_{\max} = 330 < R_e = 600$ MPa : pas de plastification.
2. **Amplitude équivalente.** $\sigma_{ar} = 230/(1 - 100/800) \approx 262{,}9$ MPa $> \sigma_D$ : vie limitée.
3. **Durée de vie.** $k \approx 5{,}39$ ; $N \approx 2{,}29 \cdot 10^5$ coups, soit environ 64 h à 60 coups par minute.

::: demonstration

**Données.** $\sigma_{\min} = -130$ MPa ; $\sigma_{\max} = 330$ MPa ; $R_e = 600$ MPa ; $R_m = 800$ MPa ; $\sigma_D = 200$ MPa ; 60 coups par minute.

**On cherche.** $\sigma_m$, $\sigma_a$, $\sigma_{ar}$, la pente $k$, la durée de vie $N$ et la durée en heures.

**Raisonnement.** Démonstration directe : on ramène le cycle à un cycle alterné de même dommage par Goodman, puis on lit sa durée de vie sur la droite de Basquin de la bielle.

:::: calcul Durée de vie de la bielle
- [3] Paramètres du cycle :

  $$\sigma_m = \frac{330 - 130}{2} = 100 \text{ MPa} \qquad \sigma_a = \frac{330 + 130}{2} = 230 \text{ MPa}$$

- [4] Langer : $\sigma_{\max} = 330$ MPa $< R_e = 600$ MPa, le premier coup ne plastifie pas la bielle.
- [3] Amplitude alternée équivalente, sur la droite de Goodman qui passe par le point :

  $$\sigma_{ar} = \frac{\sigma_a}{1 - \sigma_m/R_m} = \frac{230}{1 - 100/800} = \frac{230}{0{,}875} \approx 262{,}9 \text{ MPa}$$

- [4] $262{,}9 > \sigma_D = 200$ MPa : la bielle est en endurance limitée.
- [3] Pente de la droite de Basquin, avec $0{,}9\,R_m = 720$ MPa :

  $$k = \frac{3}{\log_{10}(720/200)} = \frac{3}{0{,}5563} \approx 5{,}393$$

- [3] Durée de vie sous l'amplitude équivalente :

  $$N = 10^6 \left(\frac{200}{262{,}9}\right)^{5{,}393} \approx 2{,}29 \cdot 10^5 \text{ coups}$$

- [4] À 60 coups par minute, soit 3 600 coups par heure : $2{,}29 \cdot 10^5/3\,600 \approx 64$ h.
- [1] Résultat :

  $$\sigma_{ar} \approx 262{,}9 \text{ MPa} \qquad N \approx 2{,}29 \cdot 10^5 \text{ coups} \qquad t \approx 64 \text{ h}$$

::::

**Conclusion.** La contrainte moyenne de 100 MPa porte l'amplitude équivalente de 230 à 262,9 MPa, au-dessus de la limite d'endurance. La bielle casserait après environ $2{,}29 \cdot 10^5$ coups, soit 64 h de marche : il faut la redimensionner.

:::

```python run
import math

SIGMA_MIN = -130.0          # MPa
SIGMA_MAX = 330.0           # MPa
RE = 600.0                  # MPa
RM = 800.0                  # MPa
SIGMA_D = 200.0             # MPa, limite d'endurance de la bielle
LOW_CYCLE_RATIO = 0.9       # 0,9 Rm à 10^3 cycles
DECADES = 3                 # de 10^3 à 10^6 cycles
N_ENDURANCE = 1e6           # cycles
STROKES_PER_MINUTE = 60
MINUTES_PER_HOUR = 60


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


sigma_m = (SIGMA_MAX + SIGMA_MIN) / 2
sigma_a = (SIGMA_MAX - SIGMA_MIN) / 2
print(f"sigma m = {fr(sigma_m, 0)} MPa, sigma a = {fr(sigma_a, 0)} MPa")
print(f"Langer : sigma max = {fr(SIGMA_MAX, 0)} MPa pour Re = {fr(RE, 0)} MPa")
sigma_ar = sigma_a / (1 - sigma_m / RM)
slope = DECADES / math.log10(LOW_CYCLE_RATIO * RM / SIGMA_D)
cycles = N_ENDURANCE * (SIGMA_D / sigma_ar) ** slope
hours = cycles / (STROKES_PER_MINUTE * MINUTES_PER_HOUR)
print(f"sigma ar = {fr(sigma_ar)} MPa, k = {fr(slope, 3)}")
print(f"N = {fr(cycles, 0)} coups, soit {fr(hours, 0)} h")
```

![Exercice 4 : courbe de Wöhler exacte de la bielle, échelles logarithmiques : droite de Basquin de (10³ ; 720 MPa) à (10⁶ ; σD = 200 MPa), pente k ≈ 5,39, puis palier ; point rouge : amplitude alternée équivalente σar ≈ 262,9 MPa, N ≈ 2,29·10⁵ coups ; tirets : amplitude réelle σa = 230 MPa](img/hgm-bielle-wohler.svg)

**Sur le graphe.**

- **Courbe bleue.** La droite de Basquin de la bielle, de 720 MPa à $10^3$ cycles jusqu'au palier de 200 MPa.
- **Tirets orange.** L'amplitude réelle, 230 MPa : on ne l'utilise pas telle quelle, car le cycle n'est pas alterné.
- **Point rouge.** L'amplitude équivalente, 262,9 MPa, coupe la droite à $2{,}29 \cdot 10^5$ coups.
- **Interprétation.** Avec l'amplitude réelle, on lirait une vie environ deux fois plus longue : oublier la contrainte moyenne rend le calcul dangereux.

## Exercice 5 — Le bras du banc d'essai de sièges

**Difficulté : 4/5**

Le bras d'un banc d'essai de sièges a la même courbe de Wöhler que la bielle de l'exercice 4 : $\sigma_D = 200$ MPa, $k \approx 5{,}393$, $N = 10^6\,(\sigma_D/\sigma)^k$. Chaque journée d'essai lui impose, en amplitudes alternées équivalentes déjà corrigées par Goodman :

- 200 cycles à 300 MPa ;
- 2 000 cycles à 240 MPa ;
- 20 000 cycles à 160 MPa.

Le bureau d'études vise $D \leq 0{,}5$ avant le contrôle du bras.

1. Calculer la durée de vie $N_i$ de chaque bloc, en prolongeant la droite sous $\sigma_D$ pour le troisième (Miner élémentaire).
2. Calculer le dommage d'une journée avec Miner pur (cycles sous $\sigma_D$ ignorés), puis avec Miner élémentaire.
3. Au bout de combien de journées faut-il contrôler le bras ? Quel calcul retenir ?

**Solution**

1. **Durées de vie.** $N_1 \approx 1{,}12 \cdot 10^5$, $N_2 \approx 3{,}74 \cdot 10^5$ et $N_3 \approx 3{,}33 \cdot 10^6$ cycles.
2. **Dommage par jour.** Miner pur : $D \approx 0{,}00178 + 0{,}00535 \approx 0{,}00713$. Miner élémentaire : on ajoute $0{,}00600$, soit $D \approx 0{,}0131$.
3. **Contrôle.** $0{,}5/0{,}00713 \approx 70$ jours avec Miner pur, mais $0{,}5/0{,}0131 \approx 38$ jours avec Miner élémentaire. On retient 38 jours.

::: demonstration

**Données.** $\sigma_D = 200$ MPa ; $k = 5{,}393$ ; blocs $(n_i\,;\,\sigma_i)$ par jour : $(200\,;\,300)$, $(2\,000\,;\,240)$, $(20\,000\,;\,160)$ MPa ; $D \leq 0{,}5$.

**On cherche.** Les durées de vie $N_i$, le dommage d'une journée selon les deux variantes, et le nombre de journées avant le contrôle.

**Raisonnement.** Démonstration directe : on lit chaque $N_i$ sur la droite de Basquin, on additionne les dommages $n_i/N_i$ par la règle de Palmgren-Miner, puis on divise le dommage admis par le dommage d'une journée.

:::: calcul Dommage journalier du bras
- [3] Durée de vie du premier bloc, sur la droite de Basquin :

  $$N_1 = 10^6 \left(\frac{200}{300}\right)^{5{,}393} \approx 1{,}12 \cdot 10^5 \text{ cycles}$$

- [4] De même : $N_2 = 10^6 \times (200/240)^{5{,}393} \approx 3{,}74 \cdot 10^5$ cycles.
- [4] Le troisième bloc est sous $\sigma_D$ : Miner pur lui donne une vie infinie ; Miner élémentaire prolonge la droite, $N_3 = 10^6 \times (200/160)^{5{,}393} \approx 3{,}33 \cdot 10^6$ cycles.
- [3] Dommage d'une journée, Miner pur :

  $$D_{\text{pur}} = \frac{200}{1{,}12 \cdot 10^5} + \frac{2\,000}{3{,}74 \cdot 10^5} \approx 0{,}00178 + 0{,}00535 \approx 0{,}00713$$

- [4] Miner élémentaire ajoute $20\,000/3{,}33 \cdot 10^6 \approx 0{,}00600$ : $D_{\text{él}} \approx 0{,}0131$.
- [3] Nombre de journées avant d'atteindre $D = 0{,}5$, dommage proportionnel au nombre de jours :

  $$j_{\text{pur}} = \frac{0{,}5}{0{,}00713} \approx 70 \qquad j_{\text{él}} = \frac{0{,}5}{0{,}0131} \approx 38$$

- [4] Le bras est déjà endommagé par les gros cycles : les petits cycles, sous $\sigma_D$, deviennent nocifs ; on retient le calcul prudent.
- [1] Résultat :

  $$D_{\text{él}} \approx 0{,}0131 \text{ par jour} \qquad \text{contrôle au bout de } 38 \text{ jours}$$

::::

**Conclusion.** Les 20 000 petits cycles, que Miner pur ignore, comptent pour près de la moitié du dommage d'une journée. On programme le contrôle du bras après 38 journées d'essai, et non 70.

:::

```python run
SIGMA_D = 200.0             # MPa
SLOPE = 5.393               # pente k de la droite de Basquin
N_ENDURANCE = 1e6           # cycles
BLOCKS = [(200, 300.0), (2000, 240.0), (20000, 160.0)]   # (cycles par jour, MPa)
DAMAGE_LIMIT = 0.5


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


pure = 0.0
elementary = 0.0
for cycles, amplitude in BLOCKS:
    life = N_ENDURANCE * (SIGMA_D / amplitude) ** SLOPE
    damage = cycles / life
    elementary += damage
    if amplitude > SIGMA_D:
        pure += damage
    print(f"{fr(amplitude, 0)} MPa : N = {fr(life, 0)} cycles, dommage = {fr(damage, 5)}")
print(f"Miner pur : D = {fr(pure, 5)} par jour, contrôle après {fr(DAMAGE_LIMIT / pure, 0)} jours")
print(f"Miner élémentaire : D = {fr(elementary, 4)} par jour,"
      f" contrôle après {fr(DAMAGE_LIMIT / elementary, 0)} jours")
```

![Exercice 5 : dommage cumulé D du bras en fonction du nombre de journées d'essai, graphes exacts de 0 à 80 jours : Miner pur, pente 0,00713 par jour (bleu), atteint D = 0,5 après 70 jours ; Miner élémentaire, pente 0,0131 par jour (rouge), l'atteint après 38 jours ; tirets : seuil D = 0,5](img/hgm-banc-dommage.svg)

**Sur le graphe.**

- **Droite bleue.** Miner pur : seuls les blocs de 300 et 240 MPa comptent, le seuil arrive à 70 jours.
- **Droite rouge.** Miner élémentaire : avec les 20 000 cycles à 160 MPa, la pente presque double.
- **Tirets.** Le seuil $D = 0{,}5$ du bureau d'études.
- **Interprétation.** Négliger les cycles sous la limite d'endurance ferait contrôler le bras 32 jours trop tard.

## Exercice 6 — Le palan sur sa durée de service

**Difficulté : 4/5**

On reprend l'arbre de 45 mm de l'exemple travaillé : au pied du congé et à pleine charge, $\sigma_a = 74{,}4$ MPa et $\sigma_{m,\text{éq}} = 69{,}8$ MPa ; $\sigma_D \approx 224{,}7$ MPa, $R_m = 900$ MPa. Le tambour tourne à 30 tr/min pendant 20 000 h, comme au cours sur la [courbe de Wöhler](fatigue-wohler.md).

Le spectre de charges du palan est une hypothèse du bureau d'études : 25 % de 500 kg pendant 50 % du temps, 50 % pendant 30 % et 100 % pendant 20 %. Les contraintes sont proportionnelles à la charge levée.

![Exercice 6, montage, arbre dessiné à l'échelle (1,2 px/mm) : arbre du tambour en 42CrMo4 entre les paliers O et B distants de 300 mm, diamètre d = 45 mm puis épaulement à D = 55 mm avec un congé de 3 mm au point A, juste à gauche du tambour ; câble F ; tambour à 30 tr/min pendant 20 000 h ; à droite, le spectre de charges du palan : 25 % de 500 kg pendant 50 % du temps, 50 % pendant 30 %, 100 % pendant 20 %](img/hgm-montage-ex3.svg)

1. Calculer le nombre total de cycles de flexion, puis le nombre de cycles de chaque bloc.
2. Calculer l'amplitude alternée équivalente $\sigma_{ar}$ de chaque bloc (Goodman) et la comparer à $\sigma_D$.
3. Calculer le dommage de Miner élémentaire (droite de Basquin de la pièce, de $(10^3\,;\,0{,}9\,R_m)$ à $(10^6\,;\,\sigma_D)$, prolongée sous $\sigma_D$) et la durée de vie prévue. Conclure.

**Solution**

1. **Cycles.** Un tour donne un cycle de flexion : $30 \times 60 \times 20\,000 = 3{,}6 \times 10^7$ cycles, soit $1{,}8 \times 10^7$ (25 %), $1{,}08 \times 10^7$ (50 %) et $7{,}2 \times 10^6$ (100 %).
2. **Amplitudes.** $\sigma_{ar} \approx 19{,}0$ MPa, 38,7 MPa et 80,7 MPa, toutes sous $\sigma_D = 224{,}7$ MPa : avec le palier d'endurance, $D = 0$.
3. **Miner élémentaire.** $k \approx 5{,}39$ ; $D \approx 0{,}030$ en 20 000 h, dont 97 % pour le bloc à pleine charge ; durée de vie prévue de l'ordre de 673 000 h. L'arbre de 45 mm convient pour ce spectre.

::: demonstration

**Données.** Pied du congé à pleine charge : $\sigma_a = 74{,}4$ MPa, $\sigma_m = 69{,}8$ MPa ; $\sigma_D = 224{,}7$ MPa ; $R_m = 900$ MPa ; 30 tr/min ; 20 000 h ; spectre 25 %, 50 %, 100 % pendant 50 %, 30 %, 20 % du temps.

**On cherche.** Les $n_i$, les $\sigma_{ar,i}$, les $N_i$, le dommage $D$ et la durée de vie prévue.

**Raisonnement.** Démonstration directe : on compte les cycles, on ramène chaque bloc à un cycle alterné par Goodman, on lit $N_i$ sur la droite de Basquin de la pièce, puis on applique Miner.

:::: calcul Dommage du palan en 20 000 h
- [3] Un tour de tambour donne un cycle de flexion alternée au point A :

  $$n = 30 \times 60 \times 20\,000 = 3{,}6 \times 10^7 \text{ cycles}$$

- [4] Par bloc : $n_{25} = 0{,}5\,n = 1{,}8 \times 10^7$ ; $n_{50} = 0{,}3\,n = 1{,}08 \times 10^7$ ; $n_{100} = 0{,}2\,n = 7{,}2 \times 10^6$.
- [3] Bloc à pleine charge, amplitude équivalente de Goodman :

  $$\sigma_{ar,100} = \frac{\sigma_a}{1 - \sigma_m/R_m} = \frac{74{,}4}{1 - 69{,}8/900} \approx 80{,}7 \text{ MPa}$$

- [4] Les contraintes sont proportionnelles à la charge : à 50 %, $37{,}2/(1 - 34{,}9/900) \approx 38{,}7$ MPa ; à 25 %, $18{,}6/(1 - 17{,}4/900) \approx 19{,}0$ MPa.
- [4] Les trois amplitudes sont sous $\sigma_D = 224{,}7$ MPa : avec le palier d'endurance, $N_i$ est infini et $D = 0$.
- [3] Miner élémentaire : droite de Basquin de la pièce de $(10^3\,;\,810)$ à $(10^6\,;\,224{,}7)$, prolongée :

  $$k = \frac{3}{\log_{10}(810/224{,}7)} \approx 5{,}39 \qquad N_i = 10^6 \left(\frac{224{,}7}{\sigma_{ar,i}}\right)^{5{,}39}$$

- [4] Application numérique : $N_{100} \approx 2{,}50 \times 10^8$, $N_{50} \approx 1{,}30 \times 10^{10}$, $N_{25} \approx 6{,}08 \times 10^{11}$ cycles.
- [3] Dommage de Miner, bloc par bloc :

  $$D = \frac{7{,}2 \times 10^6}{2{,}50 \times 10^8} + \frac{1{,}08 \times 10^7}{1{,}30 \times 10^{10}} + \frac{1{,}8 \times 10^7}{6{,}08 \times 10^{11}}$$

- [4] Soit $D \approx 0{,}0289 + 0{,}0008 + 0{,}00003 \approx 0{,}0297$, arrondi à 0,030.
- [4] Le spectre est supposé le même chaque heure : chaque $n_i$, donc $D$, est proportionnel au temps de service, et $D = 1$ est atteint après $20\,000/D$ heures.
- [1] Résultat :

  $$D \approx 0{,}030 \text{ en 20 000 h} \qquad \text{durée prévue} \approx \frac{20\,000}{0{,}0297} \approx 673\,000 \text{ h}$$

::::

**Conclusion.** En 20 000 h, l'arbre subit $3{,}6 \times 10^7$ cycles ; toutes les amplitudes équivalentes (80,7 MPa au plus) restent sous $\sigma_D = 224{,}7$ MPa, et même Miner élémentaire ne donne que $D \approx 0{,}030$, loin de la limite prudente 0,5 : durée de vie prévue de l'ordre de 673 000 h.

:::

```python run
import math

RM = 900.0                  # MPa
SIGMA_D = 224.73            # MPa, limite d'endurance de l'arbre
SIGMA_A_FULL = 74.42        # MPa, au pied du congé, pleine charge
SIGMA_M_FULL = 69.77        # MPa, au pied du congé, pleine charge
LOW_CYCLE_RATIO = 0.9       # 0,9 Rm à 10^3 cycles
N_LOW, N_KNEE = 1e3, 1e6    # cycles, les deux points de Basquin
SPEED = 30                  # tr/min
MINUTES_PER_HOUR = 60
HOURS = 20000               # h de rotation
SPECTRUM = ((0.25, 0.5), (0.5, 0.3), (1.0, 0.2))   # (charge, part du temps)

decades = math.log10(N_KNEE / N_LOW)
slope = decades / math.log10(LOW_CYCLE_RATIO * RM / SIGMA_D)
total_cycles = SPEED * MINUTES_PER_HOUR * HOURS
damage = 0.0
print(f"k = {slope:.2f} ; cycles en {HOURS} h = {total_cycles:.2e}")
for load, share in SPECTRUM:
    amplitude = load * SIGMA_A_FULL
    mean = load * SIGMA_M_FULL
    reversed_amplitude = amplitude / (1 - mean / RM)   # Goodman
    life = N_KNEE * (SIGMA_D / reversed_amplitude) ** slope
    cycles = share * total_cycles
    block_damage = cycles / life
    damage += block_damage
    print(f"{load * 100:.0f} % : sigma ar = {reversed_amplitude:.1f} MPa, "
          f"N = {life:.2e}, n/N = {block_damage:.2e}")
life_hours = HOURS / damage
print(f"D en {HOURS} h = {damage:.3f}")
print(f"durée de vie prévue = {round(life_hours, -3):.0f} h")
```

![Exercice 6, courbe de Wöhler de l'arbre en 42CrMo4 au pied du congé, échelles logarithmiques : droite de Basquin de (10³ ; 810 MPa) à (10⁶ ; σD = 224,7 MPa), prolongée en tirets sous σD (Miner élémentaire, pente k = 5,39) ; amplitudes équivalentes des trois blocs : 80,7 MPa (100 %), N ≈ 2,50 × 10⁸ ; 38,7 MPa (50 %), N ≈ 1,30 × 10¹⁰ ; 19,0 MPa (25 %), N ≈ 6,08 × 10¹¹](img/hgm-graphe-ex3.svg)

**Sur le graphe.**

- **Trait bleu plein.** La courbe de Wöhler de la pièce, avec son palier à $\sigma_D = 224{,}7$ MPa : les trois blocs sont dessous.
- **Tirets bleus.** Miner élémentaire prolonge la droite ; les blocs s'y placent entre $10^8$ et $10^{12}$ cycles.
- **Points orange.** Seul le bloc à pleine charge pèse : il fait 97 % du dommage.
- **Interprétation.** Le spectre réel ménage l'arbre : le dommage reste très faible, alors que la pleine charge permanente donnait $s \approx 2{,}45$.

**Décision : l'arbre de 45 mm en 42CrMo4, congé de 3 mm, convient en fatigue pour 20 000 h si le spectre de charges est garanti ($D \approx 0{,}030$ avec Miner élémentaire). Si le cahier des charges impose $s \geq 3$ sous pleine charge permanente, ou si le spectre n'est pas connu, on retient l'arbre de 50 mm de l'exercice 2 ($s \approx 3{,}28$ avec Goodman).**

## Exercice 7 — L'arbre du motoréducteur de convoyeur (exercice pivot : diamètre d'un arbre fléchi et tordu en fatigue)

**Difficulté : 5/5**

Un motoréducteur entraîne un convoyeur à bande. Son arbre de sortie transmet $P = 5{,}5$ kW à $n = 140$ tr/min, sans à-coups. Une poulie, montée en porte-à-faux, tire sur l'arbre avec un effort radial $F = 4$ kN, fixe dans l'espace, à 80 mm de l'épaulement voisin du roulement.

- **Arbre.** Acier C45 trempé et revenu, $R_e = 370$ MPa, $R_m = 630$ MPa, usiné ; 20 °C, fiabilité 99 %.
- **Épaulement.** Congé $r = 2$ mm ; dans les proportions retenues, $K_t \approx 1{,}9$ en flexion et $K_{ts} \approx 1{,}5$ en torsion, quel que soit $d$. En torsion, la longueur de Peterson est 0,6 fois celle de la flexion, comme à l'exemple travaillé.
- **Exigence.** Vie illimitée avec $s \geq 2$ (Goodman), et marge de Langer $s_y \geq 1{,}5$.

1. Calculer le couple $M_t$ et le moment de flexion $M_f$ au pied du congé ; décrire le cycle de chaque contrainte.
2. Calculer $K_f$ et $K_{fs}$.
3. Calculer $s$ et $s_y$ pour $d = 35$, 40 et 45 mm, puis choisir.

![Exercice 7 : arbre de sortie du motoréducteur, à l'échelle 1,5 px/mm : réducteur à gauche, roulement, épaulement de diamètre d avec un congé de 2 mm (point rouge A), poulie en porte-à-faux à 80 mm de l'épaulement ; effort radial de la courroie F = 4 kN vers le bas ; couple transmis Mt = 375,2 N·m ; l'arbre tourne à 140 tr/min : au point A, flexion alternée, torsion constante](img/hgm-reducteur-montage.svg)

**Rappel.** [Puissance et rendement](../../physique/fil-3-energie-puissance/puissance-rendement.md) : un arbre qui tourne à la vitesse angulaire $\omega$ en transmettant le couple $C$ fournit la puissance $P = C\,\omega$, avec $\omega = 2\pi n/60$ en rad/s pour $n$ en tr/min.

**Rappel.** [Torsion des arbres circulaires](../fil-1-bases/torsion.md) : un arbre plein de diamètre $d$ soumis au couple $M_t$ a une contrainte tangentielle maximale $\tau = 16\,M_t/(\pi d^3)$, à sa surface.

**Solution**

1. **Efforts.** $\omega \approx 14{,}66$ rad/s, d'où $M_t = 5\,500/14{,}66 \approx 375{,}2$ N·m ; $M_f = 4\,000 \times 0{,}08 = 320$ N·m. L'arbre tourne sous un effort fixe : flexion alternée ($\sigma_m = 0$) ; le couple est constant : torsion constante ($\tau_a = 0$).
2. **Entaille.** $a \approx 0{,}213$ mm, $q \approx 0{,}904$, $K_f \approx 1{,}81$ ; $a_s \approx 0{,}128$ mm, $q_s \approx 0{,}940$, $K_{fs} \approx 1{,}47$.
3. **Choix.** $d = 35$ mm : $s \approx 1{,}05$ ; $d = 40$ mm : $s \approx 1{,}54$ ; $d = 45$ mm : $\sigma_D \approx 172{,}9$ MPa, $s \approx 2{,}17$ et $s_y \approx 3{,}13$.

**Décision : on retient un arbre de 45 mm au pied de l'épaulement, en C45 usiné avec un congé de 2 mm ($s \approx 2{,}17$ avec Goodman, $s_y \approx 3{,}13$). L'arbre de 40 mm, avec $s \approx 1{,}54$, ne tient pas la marge de 2.**

::: demonstration

**Données.** $P = 5\,500$ W ; $n = 140$ tr/min ; $F = 4\,000$ N à 80 mm ; $R_e = 370$ MPa ; $R_m = 630$ MPa ; usiné, 99 % ; $r = 2$ mm ; $K_t = 1{,}9$ ; $K_{ts} = 1{,}5$ ; $s \geq 2$ ; $s_y \geq 1{,}5$.

**On cherche.** $M_t$, $M_f$, $K_f$, $K_{fs}$, puis $s$ et $s_y$ pour $d = 35$, 40 et 45 mm.

**Raisonnement.** Démonstration directe : on tire le couple de la puissance, on applique les coefficients effectifs aux contraintes nominales, on combine flexion alternée et torsion constante par von Mises, puis on calcule Goodman sur le rayon de charge.

:::: calcul Arbre du motoréducteur fléchi et tordu
- [3] Vitesse angulaire et couple transmis :

  $$\omega = \frac{2\pi \times 140}{60} \approx 14{,}66 \text{ rad/s} \qquad M_t = \frac{P}{\omega} = \frac{5\,500}{14{,}66} \approx 375{,}2 \text{ N·m}$$

- [4] Moment au pied du congé : $M_f = F \times 0{,}08 = 320$ N·m ; l'arbre tourne sous l'effort fixe, la flexion est alternée en $A$.
- [3] Sensibilités de Peterson pour le C45 et $r = 2$ mm, avec $a_s = 0{,}6\,a$ en torsion :

  $$a = 0{,}025 \left(\frac{2\,070}{630}\right)^{1{,}8} \approx 0{,}213 \text{ mm} \qquad q = \frac{1}{1 + 0{,}213/2} \approx 0{,}904$$

- [4] En torsion : $a_s = 0{,}6 \times 0{,}213 \approx 0{,}128$ mm et $q_s = 1/(1 + 0{,}128/2) \approx 0{,}940$.

- [4] Coefficients effectifs : $K_f = 1 + 0{,}904 \times 0{,}9 \approx 1{,}813$ et $K_{fs} = 1 + 0{,}940 \times 0{,}5 = 1{,}470$.
- [3] Pour $d = 45$ mm, amplitude de la flexion au pied du congé :

  $$\sigma_a = K_f\,\frac{32\,M_f}{\pi d^3} \approx 1{,}813 \times 35{,}77 \approx 64{,}9 \text{ MPa}$$

- [3] Torsion moyenne au même point :

  $$\tau_m = K_{fs}\,\frac{16\,M_t}{\pi d^3} \approx 1{,}470 \times 20{,}97 \approx 30{,}8 \text{ MPa}$$

- [4] Von Mises sur les moyennes : $\sigma_{m,\text{éq}} = \sqrt{3} \times 30{,}8 \approx 53{,}4$ MPa ; sur les amplitudes, $\sigma_{a,\text{éq}} = 64{,}9$ MPa.
- [4] Limite d'endurance pour $d = 45$ mm : $k_a \approx 0{,}817$, $k_b \approx 0{,}825$, $\sigma_D = 0{,}817 \times 0{,}825 \times 0{,}814 \times 315 \approx 172{,}9$ MPa.
- [2] Coefficient de Goodman sur le rayon de charge :

  $$\frac{1}{s} = \frac{64{,}9}{172{,}9} + \frac{53{,}4}{630} \approx 0{,}375 + 0{,}085 = 0{,}460 \qquad s \approx 2{,}17$$

- [4] Langer : $s_y = 370/(64{,}9 + 53{,}4) \approx 3{,}13$.
- [4] Mêmes calculs pour $d = 40$ mm ($\sigma_D \approx 175{,}1$ MPa, $\sigma_a \approx 92{,}4$ MPa, $\sigma_{m,\text{éq}} \approx 76{,}0$ MPa) : $s \approx 1{,}54$ ; pour $d = 35$ mm : $s \approx 1{,}05$.
- [1] Résultat :

  $$s(35) \approx 1{,}05 \qquad s(40) \approx 1{,}54 \qquad s(45) \approx 2{,}17 \geq 2$$

::::

**Conclusion.** La flexion alternée de 320 N·m et la torsion constante de 375,2 N·m donnent, au pied du congé de l'arbre de 45 mm, $\sigma_a \approx 64{,}9$ MPa et $\sigma_{m,\text{éq}} \approx 53{,}4$ MPa.

Goodman donne $s \approx 2{,}17$ et Langer $s_y \approx 3{,}13$ : le diamètre de 45 mm est le premier de la série qui convient.

:::

```python run
import math

POWER = 5500.0              # W
SPEED = 140.0               # tr/min
RADIAL_FORCE = 4000.0       # N, tension de la courroie
OVERHANG = 80.0             # mm, de la poulie à l'épaulement
SECONDS_PER_MINUTE = 60
RE, RM = 370.0, 630.0       # MPa, C45 +QT
FILLET = 2.0                # mm
KT, KTS = 1.9, 1.5          # flexion, torsion
SURFACE_A, SURFACE_B = 4.51, -0.265   # Marin, surface usinée
SIZE_A, SIZE_B = 1.24, -0.107         # Marin, taille (2,79 à 51 mm)
K_C, K_D, K_E = 1.0, 1.0, 0.814       # flexion, 20 °C, fiabilité 99 %
ENDURANCE_RATIO = 0.5       # sigma'D = 0,5 Rm
PETERSON_CONSTANT = 0.025   # mm, flexion
TORSION_FACTOR = 0.6        # longueur de Peterson en torsion
PETERSON_RM = 2070.0        # MPa
PETERSON_EXPONENT = 1.8
DIAMETERS = (35.0, 40.0, 45.0)   # mm
REQUIRED, REQUIRED_YIELD = 2.0, 1.5


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


omega = 2 * math.pi * SPEED / SECONDS_PER_MINUTE
torque = POWER / omega * 1000                # N.mm
bending = RADIAL_FORCE * OVERHANG            # N.mm
print(f"omega = {fr(omega, 2)} rad/s, Mt = {fr(torque / 1000)} N·m, Mf = {fr(bending / 1000, 0)} N·m")
length = PETERSON_CONSTANT * (PETERSON_RM / RM) ** PETERSON_EXPONENT
q = 1 / (1 + length / FILLET)
q_s = 1 / (1 + TORSION_FACTOR * length / FILLET)
kf = 1 + q * (KT - 1)
kfs = 1 + q_s * (KTS - 1)
print(f"q = {fr(q, 3)}, qs = {fr(q_s, 3)}, Kf = {fr(kf, 3)}, Kfs = {fr(kfs, 3)}")
k_a = SURFACE_A * RM ** SURFACE_B
for d in DIAMETERS:
    k_b = SIZE_A * d ** SIZE_B
    sigma_d = k_a * k_b * K_C * K_D * K_E * ENDURANCE_RATIO * RM
    sigma_a = kf * 32 * bending / (math.pi * d ** 3)
    tau_m = kfs * 16 * torque / (math.pi * d ** 3)
    sigma_m = math.sqrt(3) * tau_m
    safety = 1 / (sigma_a / sigma_d + sigma_m / RM)
    yield_margin = RE / (sigma_a + sigma_m)
    ok = safety >= REQUIRED and yield_margin >= REQUIRED_YIELD
    print(f"d = {fr(d, 0)} mm : sigma D = {fr(sigma_d)}, sigma a = {fr(sigma_a)},"
          f" sigma m éq = {fr(sigma_m)} MPa")
    print(f"  s = {fr(safety, 2)}, sy = {fr(yield_margin, 2)} ({'convient' if ok else 'insuffisant'})")
```

![Exercice 7 : graphe exact du coefficient de sécurité de Goodman s(d) de l'arbre du motoréducteur en C45 en fonction du diamètre d au pied de l'épaulement, de 30 à 50 mm, avec Mf = 320 N·m alterné et Mt = 375,2 N·m constant ; tirets rouges : s = 2 ; points : d = 35 mm, s ≈ 1,05 ; d = 40 mm, s ≈ 1,54 ; d = 45 mm, s ≈ 2,17 (choix) ; la courbe coupe s = 2 vers d ≈ 43,7 mm](img/hgm-reducteur-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** Le coefficient $s$ croît à peu près comme $d^3$ : les deux contraintes baissent ensemble quand l'arbre grossit.
- **Tirets rouges.** Le seuil $s = 2$, franchi vers 43,7 mm.
- **Points.** 35 et 40 mm restent sous le seuil ; 45 mm le dépasse avec $s \approx 2{,}17$.
- **Interprétation.** Le seuil tombe entre deux diamètres de la série : on prend le diamètre supérieur, 45 mm.

# Ce qu'il faut retenir

- Un cycle se décrit par sa moyenne et son amplitude :
  - $\boldsymbol{\sigma_m = (\sigma_{\max} + \sigma_{\min})/2 \qquad \sigma_a = (\sigma_{\max} - \sigma_{\min})/2}$
- Une contrainte moyenne de traction réduit l'amplitude admissible ; le diagramme de Haigh porte $\sigma_a$ en fonction de $\sigma_m$.
- Goodman relie $\sigma_D$ à $R_m$ ; Soderberg, plus prudent, à $R_e$ ; Gerber est une parabole, à compléter par Langer :
  - $\boldsymbol{\sigma_a/\sigma_D + \sigma_m/R_m = 1}$
- Le coefficient de sécurité se lit sur le rayon de charge :
  - $\boldsymbol{1/s = \sigma_a/\sigma_D + \sigma_m/R_m}$
- Au pied d'un congé, chaque contrainte nominale est multipliée par son coefficient effectif ; en torsion, la constante de Peterson est 0,6 fois celle de la flexion :
  - $\boldsymbol{K_f = 1 + q\,(K_t - 1) \qquad K_{fs} = 1 + q_s\,(K_{ts} - 1)}$
- Flexion alternée et torsion constante : von Mises séparément sur les amplitudes et sur les moyennes :
  - $\boldsymbol{\sigma_{a,\text{éq}} = \sqrt{\sigma_a^2 + 3\,\tau_a^2} \qquad \sigma_{m,\text{éq}} = \sqrt{\sigma_m^2 + 3\,\tau_m^2}}$
- Règle de Palmgren-Miner : la rupture est attendue quand le dommage atteint 1, sans effet d'ordre ; on garde une marge :
  - $\boldsymbol{D = \sum n_i/N_i}$
- Arbre du treuil en 42CrMo4 : coefficient de sécurité 2,45 sous pleine charge permanente (3,28 à 50 mm) ; dommage de 0,03 en 20 000 h sous le spectre du palan.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Décrire un cycle | $\sigma_m$, $\sigma_a$, $R = \sigma_{\min}/\sigma_{\max}$ | Les formules |
| Juger un point de fonctionnement | diagramme de Haigh, Goodman, Soderberg, Gerber | Les formules |
| Calculer le coefficient de sécurité | $1/s = \sigma_a/\sigma_D + \sigma_m/R_m$ | Exemple travaillé |
| Vérifier la plastification | Langer : $s_y = R_e/(\sigma_a + \sigma_m)$ | Exemple travaillé |
| Traiter flexion et torsion | von Mises sur amplitudes et sur moyennes | Exemple travaillé |
| Tenir compte d'un épaulement | $K_f$ avec $q$, $K_{fs}$ avec $q_s$ (constante de Peterson × 0,6), sur les contraintes nominales | Exemple travaillé |
| Redimensionner un arbre | Marin, $K_f$, puis Goodman | Exercice 2 |
| Calculer une durée de vie | Basquin $N = 10^6 (\sigma_D/\sigma)^k$ | Exercice 3 |
| Cumuler des blocs de charge | Miner $D = \sum n_i/N_i$ | Exercices 3 et 6 |
| Ramener un cycle à un cycle alterné | $\sigma_{ar} = \sigma_a/(1 - \sigma_m/R_m)$ | Exercice 6 |
| Juger un cycle ondulé | $1/s = \sigma_a/\sigma_D + \sigma_m/R_m$, $s_y = R_e/\sigma_{\max}$ | Exercice 1 |
| Durée de vie d'un cycle à moyenne non nulle | $\sigma_{ar}$ puis $N = 10^6 (\sigma_D/\sigma_{ar})^k$ | Exercice 4 |
| Comparer Miner pur et Miner élémentaire | $D$ avec ou sans les cycles sous $\sigma_D$ | Exercice 5 |
| Dimensionner un arbre fléchi et tordu | $P = M_t\,\omega$, von Mises, Goodman | Exercice 7 |
| Vérifier un assemblage soudé | catégorie de détail, NF EN 1993-1-9 | Les formules |

# Ressources et liens

- [YouTube — diagramme de Haigh et droite de Goodman, fatigue](https://www.youtube.com/results?search_query=diagramme+de+Haigh+Goodman+fatigue)
- [YouTube — règle de Miner, cumul du dommage en fatigue](https://www.youtube.com/results?search_query=r%C3%A8gle+de+Miner+cumul+dommage+fatigue)
- [YouTube — rainflow counting, fatigue analysis](https://www.youtube.com/results?search_query=rainflow+counting+fatigue)
- [Saarstahl — fiche technique de l'acier 42CrMo4 (caractéristiques à l'état trempé et revenu)](https://www.saarstahl.com/app/uploads/2024/03/20160318093454-42CrMo4-42CrMoS4-.pdf)
- [McKelvey, Lee et Barkey (2012) — analyse en fatigue selon la directive FKM, constantes de Peterson en flexion et en torsion](https://mbarkey.eng.ua.edu/courses/AEM649/McKelvey-Lee-Barkey-2012.pdf)
- [Engineers Edge — limite d'endurance et facteurs de Marin](https://engineersedge.com/calculators/marin_endurance_limit_15637.htm)
- [IDEA StatiCa — fatigue selon l'EN 1993-1-9 (catégories, pentes, limites)](https://www.ideastatica.com/support-center/support-center-knowledge-base/fatigue-analysis-according-to-en-1993-1-9)
- [A. Nussbaumer, EPFL — présentation de la norme européenne de fatigue des structures en acier](https://infoscience.epfl.ch/record/116049/files/Nussbaumer%20-%20European%20standard%20for%20fatigue%20design%20of%20steel%20stru.pdf)
- [Wikipedia (en) — Fatigue (material), règle de Miner et comptage rainflow](https://en.wikipedia.org/wiki/Fatigue_(material))
- [Master Mécanique, fiche nationale RNCP38682 (France compétences)](https://www.francecompetences.fr/recherche/rncp/38682/)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
