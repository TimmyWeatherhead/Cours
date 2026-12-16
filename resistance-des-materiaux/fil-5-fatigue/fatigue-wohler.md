---
id: Timmy-RDM-FAT-FWOH-001
titre: Fatigue des métaux et courbe de Wöhler
niveau: expert
classe: BAC+4
tags: [master, BC05, fatigue, courbe de Wöhler, loi de Basquin, limite d'endurance, facteurs de Marin, Kf, arbre]
ordre: 2
resume: Une pièce qui subit des contraintes répétées peut rompre bien en dessous de sa limite élastique : c'est la fatigue. L'essai de fatigue donne la courbe de Wöhler, nombre de cycles N en échelle logarithmique ; la loi de Basquin σa = σ′f (2N)ᵇ la décrit en endurance limitée, la limite d'endurance de l'éprouvette σ′D ≈ 0,5 Rm des aciers en endurance illimitée. Les facteurs de Marin (fiabilité 99 %) et le coefficient Kf de l'entaille passent à la limite d'endurance σD de la pièce. Application : l'arbre tournant du treuil.
---

> **Fil rouge 5 (concentrations de contraintes et fatigue)** · **Vient de** : [concentrations de contraintes](concentrations-contraintes.md), [flexion et torsion des arbres](../fil-3-composees/flexion-torsion-arbres.md) (fil 3), [essai de traction](../fil-1-bases/contrainte-deformation-essai-traction.md) (fil 1) · outil maths : [exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) · **Sert à** : [diagramme de Haigh, Goodman et règle de Miner](haigh-goodman-miner.md), dimensionnement des arbres en bureau d'études

> **Programme officiel** · Master Mécanique, fiche nationale RNCP38682 (France compétences) · bloc RNCP38682BC05 « Résoudre des problèmes complexes en mobilisant les concepts fondamentaux de mécanique » (compétence « Dimensionner ou modéliser tout ou partie de systèmes mécaniques et énergétiques en mettant en place les méthodes analytiques ou numériques adaptées » : fatigue des métaux, chargement cyclique, courbe de Wöhler, loi de Basquin, limite d'endurance, facteurs correctifs, coefficient de sécurité en fatigue)

# Ce que la notion représente

## Une pièce qui casse sous une contrainte qu'elle supporte

Dans le cours de [flexion et torsion des arbres](../fil-3-composees/flexion-torsion-arbres.md), l'arbre du tambour du treuil, de diamètre 45 mm, porte au point $A$ une contrainte normale de flexion $\sigma = 41{,}1$ MPa.

Ce cours-là le prenait en acier S235. Pour un arbre qui tourne, on choisit ici un acier de construction mécanique, le C45 trempé et revenu, de limite élastique 370 MPa : la marge semble énorme.

Pourtant cet arbre **tourne**. À chaque tour, le point $A$ passe du bas de l'arbre, tendu, au haut, comprimé : sa contrainte va de $+41{,}1$ à $-41{,}1$ MPa. En 20 000 heures de service à 30 tr/min, il subit 36 millions de cycles.

Une contrainte répétée un très grand nombre de fois endommage le métal, même si elle reste sous $R_e$. Ce phénomène s'appelle la **fatigue** : une rupture progressive, sans déformation visible, sous des contraintes variables dans le temps.

::: facile
L'arbre du treuil tourne.
Un point de sa surface est tiré, puis poussé, à chaque tour.
36 millions de tours, c'est 36 millions d'allers-retours.
Le métal se fatigue, même si la contrainte est petite.
Il peut casser d'un coup, sans avoir plié avant.
On appelle cela la **fatigue**.
:::

## Amorçage, propagation, rupture finale

Une rupture par fatigue se fait en trois temps, que l'on lit sur la cassure (le **faciès de rupture**) :

- **amorçage** : une microfissure naît en surface, presque toujours là où la contrainte est concentrée (congé, rainure, trou, rayure d'usinage) ;
- **propagation** : la fissure avance un peu à chaque cycle ; la zone parcourue est lisse et porte des **lignes d'arrêt**, en arcs centrés sur l'amorce ;
- **rupture finale** : la section restante devient trop petite et casse d'un coup ; cette zone est rugueuse.

![1. Arbre épaulé de 45 et 55 mm, qui tourne : la fissure s'amorce en A, au pied du congé de l'épaulement, sur la surface. 2. Faciès de la section rompue, en schéma : amorçage en A, zone de propagation lisse avec des lignes d'arrêt en arcs centrés sur A, zone de rupture finale rugueuse du côté opposé](img/fat-facies.svg)

**Sur le schéma.**

- **Panneau 1.** La fissure part de $A$, au pied du congé : c'est là que l'épaulement concentre la contrainte.
- **Panneau 2.** Les arcs bleus sont les positions successives du front de fissure ; la zone rouge, en haut, a cédé au dernier tour.
- **Interprétation.** Un faciès lisse avec des lignes d'arrêt signe une rupture par fatigue ; l'amorce montre l'endroit à corriger.

::: facile
La cassure commence par une toute petite fissure.
Elle naît sur la surface, souvent dans un angle de la pièce.
Elle grandit un peu à chaque tour.
Sa trace est lisse, avec des lignes comme des vagues.
À la fin, ce qui reste casse d'un coup : c'est rugueux.
:::

## L'essai de fatigue et la courbe de Wöhler

On mesure la tenue en fatigue d'un matériau sur des **éprouvettes polies**, souvent en **flexion rotative** : l'éprouvette tourne sous un moment constant, comme l'arbre du treuil. On impose une **amplitude de contrainte** $\sigma_a$ et l'on compte le nombre de cycles $N$ jusqu'à la rupture.

On recommence à plusieurs amplitudes. Les points $(N\,;\,\sigma_a)$ forment la **courbe de Wöhler**, ou **courbe S-N** (contrainte, nombre de cycles). $N$ va de quelques cycles à des centaines de millions : on le porte en **échelle logarithmique**, où chaque graduation multiplie $N$ par 10.

![Courbe de Wöhler d'une éprouvette polie de C45, Rm = 630 MPa, en flexion rotative, N en échelle logarithmique de 1 à 10⁸ : 630 MPa à N = 1, 0,9 Rm = 567 MPa à 10³ cycles, limite d'endurance de l'éprouvette σ′D = 315 MPa à 10⁶ cycles puis palier ; domaines oligocyclique (N < 10³), d'endurance limitée (10³ à 10⁶ cycles) et d'endurance illimitée (N > 10⁶)](img/fat-wohler.svg)

La courbe a trois domaines :

- **fatigue oligocyclique** (jusqu'à environ $10^3$ cycles ; certains auteurs vont jusqu'à $10^4$) : la contrainte approche $R_m$, le métal se déforme plastiquement à chaque cycle ;
- **endurance limitée** (de $10^3$ à $10^6$ cycles) : la pièce casse après un nombre de cycles fini, d'autant plus grand que $\sigma_a$ est faible ; la **loi de Basquin** décrit ce domaine ;
- **endurance illimitée** (au-delà de $10^6$ à $10^7$ cycles) : pour les aciers, la courbe devient horizontale ; sous la **limite d'endurance** de l'éprouvette, notée $\sigma'_D$, elle ne casse plus.

```mermaid
flowchart TB
    A["Contrainte<br/>qui varie"] --> B["Cycles<br/>σmax, σmin, σa, σm"]
    B --> C["Essai :<br/>N à rupture"]
    C --> D["Courbe de Wöhler<br/>N en log"]
    D --> E["Basquin :<br/>vie finie"]
    D --> F["Limite σD :<br/>vie illimitée"]
    F --> G["Marin et Kf :<br/>de l'éprouvette à la pièce"]
    E --> G
    G --> H["Coefficient<br/>de sécurité"]
```

> **À retenir** : une pièce chargée de façon répétée se dimensionne avec la **courbe de Wöhler** du matériau, corrigée pour la pièce réelle ; la contrainte statique comparée à $R_e$ ne dit rien de sa durée de vie.

::: facile
On fait tourner des éprouvettes jusqu'à ce qu'elles cassent.
On note la contrainte et le nombre de tours.
On place les points : c'est la courbe de Wöhler.
Plus la contrainte est forte, plus la pièce casse vite.
Sous une certaine contrainte, l'acier tient pour toujours : c'est $\sigma'_D$.
:::

# Les formules

## Les paramètres d'un cycle

Un **cycle** de contrainte va d'un maximum $\sigma_{\max}$ à un minimum $\sigma_{\min}$ et revient. On le décrit par sa **contrainte moyenne** $\sigma_m$ et son **amplitude** $\sigma_a$ (la moitié de l'**étendue** $\Delta\sigma = \sigma_{\max} - \sigma_{\min}$) :

$$\sigma_m = \frac{\sigma_{\max} + \sigma_{\min}}{2}$$

L'amplitude est la demi-étendue :

$$\sigma_a = \frac{\sigma_{\max} - \sigma_{\min}}{2}$$

Le **rapport de charge** $R$ compare le minimum au maximum :

$$R = \frac{\sigma_{\min}}{\sigma_{\max}}$$

Trois cas reviennent sans cesse : la contrainte **alternée symétrique** ($\sigma_m = 0$, $R = -1$), celle d'un arbre tournant ; la contrainte **répétée** ($\sigma_{\min} = 0$, $R = 0$) ; la contrainte **ondulée** ($0 < R < 1$).

![Chargement cyclique sinusoïdal σ(t) = σm + σa sin(2πt/T), graphe exact sur deux périodes : σmax = 160 MPa, σmin = 40 MPa, σm = 100 MPa, σa = 60 MPa, étendue Δσ = 120 MPa, R = 0,25](img/fat-cycle.svg)

**Ce que cela représente.**

- **Données.** Un cycle de $\sigma_{\min} = 40$ MPa à $\sigma_{\max} = 160$ MPa.
- **Méthode.** $\sigma_m = (160 + 40)/2$, $\sigma_a = (160 - 40)/2$ et $R = 40/160$.
- **Résultat.** $\sigma_m = 100$ MPa, $\sigma_a = 60$ MPa, $R = 0{,}25$.
- **Interprétation.** La courbe de Wöhler se trace à $\sigma_m = 0$ : ce cours traite ce cas ; l'effet de $\sigma_m$ est l'objet du [diagramme de Haigh](haigh-goodman-miner.md).

## La loi de Basquin et son usage en échelle logarithmique

Dans le domaine d'endurance limitée, la courbe de Wöhler des aciers est bien décrite par la **loi de Basquin**, où $2N$ est le nombre d'alternances (deux par cycle), $\sigma'_f$ le **coefficient de résistance à la fatigue** (MPa) et $b$ l'**exposant de Basquin**, négatif :

$$\sigma_a = \sigma'_f\,(2N)^b$$

Une puissance devient une droite quand on passe au logarithme. C'est ce qui permet de construire la loi avec deux points d'essai, puis d'en tirer la durée de vie $N$ pour une amplitude donnée.

:::: calcul La loi de Basquin en échelle log-log
- [3] On applique le logarithme décimal aux deux membres, tous deux strictement positifs :

  $$\log \sigma_a = \log\left(\sigma'_f\,(2N)^b\right)$$

- [2] Le logarithme d'un produit est la somme des logarithmes, et $\log(X^b) = b \log X$ pour $X > 0$ :

  $$\log \sigma_a = \log \sigma'_f + b \log(2N)$$

- [4] Les deux membres sont strictement positifs : $\sigma_a > 0$, $\sigma'_f > 0$ et $2N \geq 2$, donc les logarithmes existent.
- [3] En coordonnées $(\log 2N\,;\,\log \sigma_a)$, c'est une fonction affine de pente $b$ et d'ordonnée à l'origine $\log \sigma'_f$ : une droite.
- [3] Deux points $(2N_1\,;\,\sigma_1)$ et $(2N_2\,;\,\sigma_2)$ de la droite donnent sa pente :

  $$b = \frac{\log \sigma_2 - \log \sigma_1}{\log(2N_2) - \log(2N_1)}$$

- [4] Avec $\log X - \log Y = \log(X/Y)$, le dénominateur vaut $\log(N_2/N_1)$ : les facteurs 2 se simplifient.
- [3] On isole $\log(2N)$ dans l'équation affine : on retranche $\log \sigma'_f$, puis on divise par $b$, non nul :

  $$\log(2N) = \frac{\log \sigma_a - \log \sigma'_f}{b}$$

- [4] La fonction $x \mapsto 10^x$ est la réciproque de $\log$ : $10^{\log(2N)} = 2N$, et $10^{(\log X)/b} = X^{1/b}$.
- [1] Résultat, la durée de vie pour une amplitude $\sigma_a$ :

  $$N = \frac{1}{2}\left(\frac{\sigma_a}{\sigma'_f}\right)^{1/b}$$

::::

![Loi de Basquin en coordonnées log-log, éprouvette polie de C45 : en abscisse le nombre d'alternances, deux par cycle ; droite exacte par (2·10³ alternances ; 567 MPa) et (2·10⁶ alternances ; 315 MPa), pente b = −0,0851 ; prolongée jusqu'à une alternance, elle coupe l'axe en σ'f ≈ 1 083 MPa ; triangle de pente : 3 décades en abscisse et Δlog σa = −0,255](img/fat-basquin.svg)

**Ce que cela représente.**

- **Données.** Éprouvette polie de C45 : 567 MPa à $N_1 = 10^3$ cycles, 315 MPa à $N_2 = 10^6$ cycles (exemple travaillé).
- **Méthode.** $b = \log(315/567)/\log(10^6/10^3) = -0{,}2553/3$.
- **Résultat.** $b \approx -0{,}0851$ et $\sigma'_f = 567/(2 \cdot 10^3)^{b} \approx 1\,083$ MPa.
- **Interprétation.** Sur le graphe log-log, $\sigma'_f$ est l'ordonnée de la droite prolongée jusqu'à $2N = 1$ ; c'est un paramètre d'ajustement, pas une contrainte mesurée.

## La limite d'endurance des aciers

L'essai de fatigue est long : $10^7$ cycles à 50 Hz demandent plus de deux jours par éprouvette. Pour un avant-projet, on estime la limite d'endurance de l'éprouvette polie, en flexion rotative, à partir de $R_m$. Pour les aciers de $R_m \leq 1\,400$ MPa (Shigley, *Mechanical Engineering Design* ; au-delà, on plafonne à 700 MPa) :

$$\sigma'_D \approx 0{,}5\,R_m$$

Le début du domaine d'endurance limitée s'estime de même : environ $0{,}9\,R_m$ à $10^3$ cycles en flexion (documentation Altair HyperLife, estimation à partir de $R_m$). Ces deux points suffisent à tracer la droite de Basquin.

**Ce que cela représente.**

- **Données.** C45 trempé et revenu (+QT), barre de 40 à 100 mm : $R_m = 630$ à 780 MPa, $R_{p0,2} \geq 370$ MPa (NF EN ISO 683-1, qui reprend l'ancienne EN 10083-2 ; fiche Saarstahl) ; on prend le minimum.
- **Méthode.** $\sigma'_D = 0{,}5 \times 630$ et $0{,}9\,R_m = 0{,}9 \times 630$.
- **Résultat.** $\sigma'_D \approx 315$ MPa à $10^6$ cycles et 567 MPa à $10^3$ cycles.
- **Interprétation.** C'est un ordre de grandeur, à $\pm 20$ % près selon les nuances : un essai le remplace dès que la pièce est critique.

## Les facteurs correctifs de Marin

La pièce n'est pas l'éprouvette : sa surface est usinée et non polie, son diamètre est plus grand, on lui demande une fiabilité meilleure que 50 %. Marin multiplie $\sigma'_D$ par des facteurs, inférieurs à 1 pour une pièce de plus de 8 mm, pour obtenir la **limite d'endurance de la pièce** :

$$\sigma_D = k_a\,k_b\,k_c\,k_d\,k_e\,\sigma'_D$$

Les valeurs ci-dessous sont celles de Shigley, reprises par Engineers Edge et MechRef ($R_m$ en MPa, $d$ en mm) :

| Facteur | Effet | Valeur |
|---|---|---|
| $k_a$ | état de surface | $k_a = a\,R_m^{\,b}$ : rectifié $a = 1{,}58$, $b = -0{,}085$ ; usiné ou étiré à froid $a = 4{,}51$, $b = -0{,}265$ ; laminé à chaud $a = 57{,}7$, $b = -0{,}718$ ; brut de forge $a = 272$, $b = -0{,}995$ |
| $k_b$ | taille, arbre en flexion rotative ou torsion | $k_b = 1{,}24\,d^{-0{,}107}$ pour $2{,}79 \leq d \leq 51$ mm ; $k_b = 1$ en traction |
| $k_c$ | type de charge | 1 en flexion ; 0,85 en traction ; 0,59 en torsion |
| $k_d$ | température | 1 de 20 à 250 °C environ ; 0,975 à 300 °C ; 0,84 à 450 °C |
| $k_e$ | fiabilité | 1 (50 %) ; 0,897 (90 %) ; 0,868 (95 %) ; 0,814 (99 %) ; 0,753 (99,9 %) |

![Facteurs de Marin, arbre usiné de C45 (Rm = 630 MPa), d = 45 mm, flexion rotative, 20 °C, fiabilité 99 % : σ'D = 315 MPa ; × ka = 0,817 : 257,4 MPa ; × kb = 0,825 : 212,4 MPa ; × kc kd = 1 : 212,4 MPa ; × ke = 0,814 : σD = 172,9 MPa](img/fat-marin.svg)

**Ce que cela représente.**

- **Données.** Arbre usiné de C45, $R_m = 630$ MPa, $d = 45$ mm, flexion, 20 °C, fiabilité 99 %.
- **Méthode.** $k_a = 4{,}51 \times 630^{-0{,}265} \approx 0{,}817$ ; $k_b = 1{,}24 \times 45^{-0{,}107} \approx 0{,}825$ ; $\sigma_D = 0{,}817 \times 0{,}825 \times 0{,}814 \times 315$, avec les facteurs non arrondis.
- **Résultat.** $\sigma_D \approx 172{,}9$ MPa, soit 55 % de $\sigma'_D$.
- **Interprétation.** La pièce perd presque la moitié de l'endurance de l'éprouvette, avant même de compter son entaille.

## L'entaille : le coefficient Kf

Le cours des [concentrations de contraintes](concentrations-contraintes.md) donne le coefficient théorique $K_t$ d'un épaulement, et le **coefficient effectif en fatigue** $K_f$, plus petit, car le métal est moins sensible qu'un modèle élastique à une entaille très aiguë :

$$K_f = 1 + q\,(K_t - 1)$$

La **sensibilité à l'entaille** $q$, entre 0 et 1, se calcule par la formule de Peterson, avec le rayon d'entaille $r$ et une longueur $a$ propre à l'acier :

$$q = \frac{1}{1 + a/r} \qquad a = 0{,}025 \left(\frac{2\,070}{R_m}\right)^{1{,}8} \text{ mm}$$

En fatigue, on applique $K_f$ à l'amplitude nominale : $\sigma_a = K_f\,\sigma_{a,\text{nom}}$.

**Ce que cela représente.**

- **Données.** Épaulement de l'arbre du treuil, 55/45 mm, congé $r = 3$ mm : $K_t \approx 1{,}84$ en flexion ; C45, $R_m = 630$ MPa.
- **Méthode.** $a = 0{,}025 \times (2\,070/630)^{1{,}8} \approx 0{,}213$ mm ; $q = 1/(1 + 0{,}213/3) \approx 0{,}934$ ; $K_f = 1 + 0{,}934 \times 0{,}84$.
- **Résultat.** $K_f \approx 1{,}78$.
- **Interprétation.** $q$ est proche de 1 : pour un acier mi-dur et un congé de 3 mm, presque toute la concentration de contrainte compte en fatigue.

## Le coefficient de sécurité en fatigue

Pour une durée de vie illimitée, on compare l'amplitude réelle au pied de l'entaille à la limite d'endurance de la pièce. Le **coefficient de sécurité en fatigue** vaut :

$$s = \frac{\sigma_D}{K_f\,\sigma_{a,\text{nom}}}$$

Pour une durée de vie finie $N$, on remplace $\sigma_D$ par la résistance à $N$ cycles lue sur la courbe de Wöhler de la pièce. Ce cours garde le choix pédagogique du fil pour un appareil de levage : $s \geq 3$.

**Ce que cela représente.**

- **Données.** Arbre du treuil en C45 : $\sigma_D \approx 172{,}9$ MPa, $K_f \approx 1{,}784$, $\sigma_{a,\text{nom}} \approx 41{,}12$ MPa (exercice 6).
- **Méthode.** $s = 172{,}9/(1{,}784 \times 41{,}12)$.
- **Résultat.** $s \approx 2{,}36$.
- **Interprétation.** En statique, le même arbre avait $R_e/\sigma = 370/41{,}1 \approx 9$ : la fatigue divise la marge par presque 4.

## Les conventions du fil 5 pour la fatigue

Le cours [Haigh, Goodman et Miner](haigh-goodman-miner.md) reprend telles quelles les conventions suivantes :

- **Deux limites d'endurance.** $\sigma'_D \approx 0{,}5\,R_m$ est celle de l'éprouvette polie, à 50 % de fiabilité ; $\sigma_D$ est celle de la pièce, après les facteurs de Marin.
- **Facteurs de Marin.** Valeurs de Shigley, $R_m$ en MPa et $d$ en mm ; arbre usiné, 20 °C, flexion : $k_c = k_d = 1$.
- **Fiabilité.** 99 % pour tout le fil, d'où $k_e = 0{,}814$.
- **Entaille.** Épaulement 55/45 mm, congé $r = 3$ mm, $K_t \approx 1{,}84$ en flexion (cours des [concentrations de contraintes](concentrations-contraintes.md), exercice 6).
- **Sensibilité.** $q$ par la formule de Peterson ; $K_f$ multiplie l'amplitude nominale, et l'on garde $\sigma_D$ sans entaille.
- **Sécurité.** $s \geq 3$ (appareil de levage) ; $N = 3{,}6 \cdot 10^7$ cycles (30 tr/min, 20 000 h).

Le facteur $k_e$ vient d'une hypothèse de Shigley : la limite d'endurance suit une loi normale d'écart type 8 % de sa moyenne. On note $z$ la valeur de la loi normale centrée réduite dépassée avec la probabilité $1 - 0{,}99$.

:::: calcul Facteur de fiabilité à 99 %
- [3] On note $\mu$ la limite d'endurance moyenne. La limite garantie à 99 % est $\mu$ diminuée de $z$ écarts types $0{,}08\,\mu$ :

  $$\sigma_{99} = \mu - z \times 0{,}08\,\mu = \mu\,(1 - 0{,}08\,z)$$

- [4] Pour la loi normale centrée réduite, $P(Z \leq 2{,}326) \approx 0{,}99$ : on lit $z \approx 2{,}326$ dans la table, ou par la fonction réciproque de la fonction de répartition.
- [3] Le facteur de fiabilité est le rapport des deux limites : $k_e = \sigma_{99}/\mu = 1 - 0{,}08\,z$.
- [4] Application numérique : $0{,}08 \times 2{,}326 \approx 0{,}186$.
- [1] Résultat :

  $$k_e = 1 - 0{,}186 \approx 0{,}814$$

::::

Avec ces conventions, l'arbre du treuil a au pied du congé :

| Acier | $q$ | $K_f$ | $\sigma_a$ (MPa) | $\sigma_D$ (MPa) | $s$ |
|---|---|---|---|---|---|
| C45, $R_m = 630$ MPa | 0,934 | 1,78 | 73,4 | 172,9 | 2,36 |
| 42CrMo4, $R_m = 900$ MPa | 0,964 | 1,81 | 74,4 | 224,7 | 3,02 |

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $\sigma_{\max}$, $\sigma_{\min}$ | contraintes extrêmes du cycle (MPa) | $\pm 41{,}1$ MPa au point $A$ de l'arbre |
| $\sigma_m$ | contrainte moyenne (MPa) | 0 en flexion rotative |
| $\sigma_a$ | amplitude de contrainte (MPa) | 41,1 MPa nominale ; au pied du congé, 73,4 MPa (C45), 74,4 MPa (42CrMo4) |
| $R$ | rapport de charge $\sigma_{\min}/\sigma_{\max}$ | $-1$ pour un arbre tournant |
| $N$ | nombre de cycles à rupture ou demandé | $3{,}6 \cdot 10^7$ cycles pour le treuil |
| $\sigma'_f$, $b$ | paramètres de Basquin | 1 083 MPa et $-0{,}0851$, C45 poli |
| $\sigma'_D$ | limite d'endurance de l'éprouvette (MPa) | 315 MPa pour le C45 |
| $k_a$ … $k_e$ | facteurs de Marin | 0,817 ; 0,825 ; 1 ; 1 ; 0,814 |
| $\sigma_D$ | limite d'endurance de la pièce (MPa) | 172,9 MPa (C45), 224,7 MPa (42CrMo4), arbre usiné de 45 mm |
| $K_t$, $q$, $K_f$ | concentration, sensibilité, coefficient effectif | 1,84 ; 0,934 ; 1,78 (C45) ; 1,84 ; 0,964 ; 1,81 (42CrMo4) |
| $s$ | coefficient de sécurité en fatigue | 2,36 (C45), 3,02 (42CrMo4) |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Essai de traction :<br/>Re, Rm"] --> F["Fatigue et<br/>courbe de Wöhler"]
    B["Flexion et torsion<br/>des arbres : σ en A"] --> F
    C["Concentrations<br/>de contraintes : Kt, Kf"] --> F
    D["Logarithme"] --> F
    F --> G["Haigh, Goodman :<br/>contrainte moyenne"]
    F --> H["Règle de Miner :<br/>charges variables"]
```

Ce cours s'appuie sur quatre acquis :

- l'[essai de traction](../fil-1-bases/contrainte-deformation-essai-traction.md) donne $R_m$, d'où l'on estime $\sigma'_D$ et la résistance à $10^3$ cycles ;
- la [flexion et torsion des arbres](../fil-3-composees/flexion-torsion-arbres.md) donne la contrainte nominale au point $A$ de l'arbre de 45 mm : $\sigma = 41{,}1$ MPa et $\tau = 27{,}4$ MPa ;
- les [concentrations de contraintes](concentrations-contraintes.md) donnent $K_t$ et $K_f$ au pied du congé ;
- le cours de maths sur l'[exponentielle et le logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) justifie le passage en échelle log.

Ce cours sert ensuite au cours sur le [diagramme de Haigh, Goodman et la règle de Miner](haigh-goodman-miner.md) :

- la torsion de l'arbre du treuil est presque constante : elle ajoute une contrainte moyenne, que la courbe de Wöhler, tracée à $\sigma_m = 0$, ne sait pas traiter ;
- le palan ne soulève pas toujours 500 kg : la règle de Miner cumule les dommages de charges différentes, chacun lu sur la courbe de Wöhler de ce cours.

# Exemple travaillé

**On veut la courbe de Wöhler d'une éprouvette polie de C45 trempé et revenu ($R_m = 630$ MPa), en flexion rotative, sans faire d'essai. Combien de cycles tient-elle sous une amplitude de 400 MPa ? Et sous 300 MPa ?**

**Étape 1, les deux points de la droite de Basquin.** On estime la résistance à $10^3$ cycles et la limite d'endurance à $10^6$ cycles à partir de $R_m$ :

$$\sigma_1 = 0{,}9\,R_m = 0{,}9 \times 630 = 567 \text{ MPa}$$

La limite d'endurance de l'éprouvette vaut :

$$\sigma'_D = 0{,}5\,R_m = 0{,}5 \times 630 = 315 \text{ MPa}$$

**Étape 2, l'exposant de Basquin.** La pente de la droite en log-log, entre $N_1 = 10^3$ et $N_2 = 10^6$ cycles, s'écrit d'abord en symboles :

$$b = \frac{\log(\sigma'_D/\sigma_1)}{\log(N_2/N_1)}$$

Application numérique :

$$b = \frac{\log(315/567)}{\log(10^3)} = \frac{-0{,}2553}{3} \approx -0{,}0851$$

**Étape 3, le coefficient de résistance à la fatigue.** On isole $\sigma'_f$ dans $\sigma_1 = \sigma'_f\,(2N_1)^b$ :

$$\sigma'_f = \frac{\sigma_1}{(2N_1)^b} = \frac{567}{2\,000^{-0{,}0851}} \approx 1\,083 \text{ MPa}$$

Contrôle avec le second point : $1\,083 \times (2 \cdot 10^6)^{-0{,}0851} \approx 315$ MPa ✓.

**Étape 4, la durée de vie à 400 MPa.** 400 MPa est entre 315 et 567 MPa : on est en endurance limitée, la loi de Basquin s'applique.

:::: calcul Durée de vie de l'éprouvette à 400 MPa
- [3] On part de la loi inversée, établie dans « Les formules » :

  $$N = \frac{1}{2}\left(\frac{\sigma_a}{\sigma'_f}\right)^{1/b}$$

- [4] L'exposant vaut $1/b = 1/(-0{,}0851) \approx -11{,}75$ ; il est négatif, donc $N$ diminue quand $\sigma_a$ augmente.
- [3] Le rapport des contraintes, sans unité :

  $$\frac{\sigma_a}{\sigma'_f} = \frac{400}{1\,083} \approx 0{,}3695$$

- [4] On passe au logarithme pour calculer la puissance : $\log 0{,}3695 \approx -0{,}4324$, puis $-0{,}4324 \times (-11{,}75) \approx 5{,}082$.
- [4] La fonction $x \mapsto 10^x$ est la réciproque de $\log$ : $2N = 10^{5{,}082} \approx 1{,}207 \cdot 10^5$ alternances.
- [2] On divise par 2, deux alternances par cycle :

  $$N = \frac{1}{2}\left(\frac{400}{1\,083}\right)^{-1/0{,}0851} = \frac{1{,}207 \cdot 10^5}{2}$$

- [1] Résultat :

  $$N \approx 6{,}04 \cdot 10^4 \text{ cycles}$$

::::

Contrôle en remplaçant $N$ dans la loi : $1\,083 \times (2 \times 6{,}04 \cdot 10^4)^{-0{,}0851} \approx 400$ MPa ✓.

**Étape 5, l'amplitude de 300 MPa.** $300 < \sigma'_D = 315$ MPa : le point est sous le palier, l'éprouvette a une durée de vie illimitée.

![Exemple travaillé : courbe de Wöhler exacte de l'éprouvette polie de C45 (σ'f ≈ 1 083 MPa, b = −0,0851), N en échelle logarithmique de 10² à 10⁸ ; à σa = 400 MPa, N ≈ 6,04·10⁴ cycles ; à 300 MPa, sous σ′D = 315 MPa, la vie est illimitée](img/fat-graphe-ex.svg)

**Sur le graphe.**

- **Courbe bleue.** La loi de Basquin, de 567 MPa à $10^3$ cycles à 315 MPa à $10^6$ cycles ; en échelle semi-log, elle n'est pas tout à fait droite.
- **Tirets orange.** Le niveau 400 MPa coupe la courbe en $N \approx 6{,}04 \cdot 10^4$ cycles, le résultat de l'étape 4.
- **Tirets violets.** Le niveau 300 MPa reste sous le palier vert à 315 MPa : il ne coupe jamais la courbe.
- **Interprétation.** Une baisse de 25 % de l'amplitude, de 400 à 300 MPa, fait passer de 60 000 cycles à une vie illimitée.

**Étape 6, interpréter.** Ces valeurs valent pour une éprouvette polie de petit diamètre. Pour une pièce réelle, il faut appliquer les facteurs de Marin et le coefficient $K_f$ : c'est l'objet des exercices 2 et 3.

# Pièges classiques

> **Piège classique** : vérifier une pièce qui tourne avec $R_e$ seule. L'arbre du treuil en C45 a $\sigma = 41{,}1$ MPa pour $R_e = 370$ MPa : un coefficient 9 en statique. En fatigue, avec l'usinage, la taille, la fiabilité et le congé, il ne reste que 2,36. Dès qu'une contrainte varie, on vérifie la fatigue.

> **Piège n°2** : prendre $\sigma'_D = 0{,}5\,R_m$ comme limite d'endurance de la pièce. Ce n'est que celle d'une éprouvette polie de 7 à 8 mm, à 50 % de fiabilité. Pour l'arbre usiné de 45 mm, les facteurs de Marin donnent 172,9 MPa au lieu de 315 MPa : oublier Marin surestime l'endurance de 82 %.

> **Piège n°3** : confondre cycles et alternances dans la loi de Basquin. Elle est écrite avec $2N$ : oublier le facteur $\frac{1}{2}$ dans $N = \frac{1}{2}(\sigma_a/\sigma'_f)^{1/b}$ double la durée de vie. À 400 MPa, on annoncerait 120 700 cycles au lieu de 60 400. On vérifie toujours en remplaçant $N$ dans la loi.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — L'éprouvette de C45 au banc de flexion rotative

**Difficulté : 1/5**

Au laboratoire, une éprouvette polie de C45 tourne sur un banc de flexion rotative à la fréquence $f = 50$ Hz, soit 50 cycles par seconde. Sa loi de Basquin est celle de l'exemple travaillé : $\sigma'_f \approx 1\,083$ MPa et $b \approx -0{,}0851$ ; sa limite d'endurance vaut $\sigma'_D \approx 315$ MPa.

1. Calculer le nombre de cycles à rupture sous une amplitude $\sigma_a = 400$ MPa.
2. Combien de minutes dure cet essai ?
3. Que se passe-t-il sous une amplitude de 300 MPa ?

**Solution**

1. **Durée de vie.** $N = \tfrac{1}{2}\,(400/1\,083)^{1/(-0{,}0851)} \approx 6{,}05 \cdot 10^4$ cycles.
2. **Durée de l'essai.** $60\,538/50 \approx 1\,211$ s, soit environ 20 min.
3. **Sous la limite d'endurance.** $300 < 315$ MPa : l'éprouvette ne rompt pas, sa vie est illimitée ; on arrête l'essai à $10^7$ cycles.

::: demonstration

**Données.** $\sigma'_f = 1\,083$ MPa ; $b = -0{,}0851$ ; $\sigma'_D = 315$ MPa ; $f = 50$ Hz ; $\sigma_a = 400$ MPa, puis 300 MPa.

**On cherche.** Le nombre de cycles $N$ sous 400 MPa, la durée de l'essai, et le comportement sous 300 MPa.

**Raisonnement.** Démonstration directe : on applique la loi de Basquin inversée, établie dans « Les formules », puis on compare 300 MPa à la limite d'endurance.

:::: calcul Durée de vie de l'éprouvette
- [3] La loi de Basquin inversée donne la durée de vie :

  $$N = \frac{1}{2}\left(\frac{\sigma_a}{\sigma'_f}\right)^{1/b}$$

- [4] Rapport des contraintes : $400/1\,083 \approx 0{,}3693$, dont le logarithme décimal vaut $-0{,}4326$.
- [3] On passe au logarithme, puis on divise par $b$ :

  $$\log(2N) = \frac{\log(\sigma_a/\sigma'_f)}{b} = \frac{-0{,}4326}{-0{,}0851} \approx 5{,}083$$

- [4] $2N = 10^{5{,}083} \approx 1{,}211 \cdot 10^5$, donc $N \approx 6{,}05 \cdot 10^4$ cycles.
- [3] À 50 cycles par seconde, la durée de l'essai vaut :

  $$t = \frac{N}{f} = \frac{60\,538}{50} \approx 1\,211 \text{ s}$$

- [4] En minutes : $1\,211/60 \approx 20{,}2$ min.
- [4] Sous 300 MPa : $300 < \sigma'_D = 315$ MPa, on est dans le domaine d'endurance illimitée.
- [1] Résultat :

  $$N \approx 6{,}05 \cdot 10^4 \text{ cycles} \qquad t \approx 20 \text{ min}$$

::::

**Conclusion.** Sous 400 MPa, l'éprouvette casse après environ $6{,}05 \cdot 10^4$ cycles, en 20 minutes de banc. Sous 300 MPa, sous la limite d'endurance de 315 MPa, elle ne casse pas.

:::

```python run
import math

SIGMA_F = 1083.0        # MPa, coefficient de Basquin du C45 poli
EXPONENT = -0.0851      # exposant de Basquin
ENDURANCE = 315.0       # MPa, limite d'endurance de l'éprouvette
FREQUENCY = 50.0        # Hz, cycles par seconde
AMPLITUDES = (400.0, 300.0)   # MPa
SECONDS_PER_MINUTE = 60


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


for amplitude in AMPLITUDES:
    if amplitude <= ENDURANCE:
        print(f"{fr(amplitude, 0)} MPa : sous la limite d'endurance, pas de rupture")
        continue
    log_2n = math.log10(amplitude / SIGMA_F) / EXPONENT
    cycles = 10 ** log_2n / 2
    minutes = cycles / FREQUENCY / SECONDS_PER_MINUTE
    print(f"{fr(amplitude, 0)} MPa : log(2N) = {fr(log_2n, 3)},"
          f" N = {fr(cycles, 0)} cycles, soit {fr(minutes)} min")
```

![Exercice 1 : courbe de Wöhler exacte de l'éprouvette polie de C45, N en échelle logarithmique de 10³ à 10⁷ cycles : droite de Basquin de 567 MPa à 10³ cycles jusqu'à 315 MPa à 10⁶ cycles, puis palier à σ′D = 315 MPa ; point rouge : σa = 400 MPa, N ≈ 6,05·10⁴ cycles ; tirets verts : σa = 300 MPa, sous le palier, pas de rupture](img/fat-eprouvette-c45.svg)

**Sur le graphe.**

- **Courbe bleue.** La loi de Basquin descend de 567 à 315 MPa entre $10^3$ et $10^6$ cycles, puis le palier reste à 315 MPa.
- **Point rouge.** À 400 MPa, la courbe donne $N \approx 6{,}05 \cdot 10^4$ cycles.
- **Tirets verts.** La droite de 300 MPa passe sous le palier : elle ne coupe jamais la courbe.
- **Interprétation.** Une baisse de 25 % de l'amplitude fait passer de 20 minutes de vie à une vie illimitée : en fatigue, la durée de vie est très sensible à la contrainte.

## Exercice 2 — Les paramètres de trois chargements

**Difficulté : 2/5**

Pour chaque pièce, la contrainte au point le plus sollicité varie de façon sinusoïdale entre deux valeurs :

- point $A$ de l'arbre du treuil, qui tourne : de $-41{,}1$ à $41{,}1$ MPa ;
- section du crochet du palan, qui lève puis repose la charge : de 0 à 120 MPa ;
- vis de fixation serrée, qui reçoit un effort variable : de 200 à 240 MPa.

1. Calculer pour chacune la contrainte moyenne $\sigma_m$, l'amplitude $\sigma_a$ et le rapport de charge $R$.
2. Nommer chaque type de cycle.
3. Lequel peut se vérifier directement sur une courbe de Wöhler tracée à $\sigma_m = 0$ ?

**Solution**

1. **Paramètres.** Arbre : $\sigma_m = 0$, $\sigma_a = 41{,}1$ MPa, $R = -1$. Crochet : $\sigma_m = \sigma_a = 60$ MPa, $R = 0$. Vis : $\sigma_m = 220$ MPa, $\sigma_a = 20$ MPa, $R \approx 0{,}83$.
2. **Types.** Alternée symétrique, répétée, ondulée.
3. **Courbe de Wöhler.** Seul l'arbre a $\sigma_m = 0$ ; les deux autres demandent le diagramme de Haigh.

::: demonstration

**Données.** $\sigma(t) = \sigma_m + \sigma_a \sin(2\pi t/T)$ entre $\sigma_{\min}$ et $\sigma_{\max}$ : $(-41{,}1\,;\,41{,}1)$, $(0\,;\,120)$, $(200\,;\,240)$ MPa.

**On cherche.** $\sigma_m$, $\sigma_a$ et $R$ pour chaque pièce.

**Raisonnement.** Démonstration directe : on relie les extrêmes de la fonction sinus aux extrêmes de $\sigma(t)$, puis on applique les définitions.

:::: calcul Paramètres d'un cycle sinusoïdal
- [3] La fonction $t \mapsto \sin(2\pi t/T)$ prend toutes les valeurs de $[-1\,;\,1]$ sur une période ; $\sigma_a > 0$, donc :

  $$\sigma_{\max} = \sigma_m + \sigma_a \qquad \sigma_{\min} = \sigma_m - \sigma_a$$

- [4] On ajoute les deux égalités, puis on divise par 2 : $\sigma_m = (\sigma_{\max} + \sigma_{\min})/2$ ; on les retranche : $\sigma_a = (\sigma_{\max} - \sigma_{\min})/2$.
- [2] Arbre : $\sigma_m = (41{,}1 - 41{,}1)/2 = 0$ ; $\sigma_a = (41{,}1 + 41{,}1)/2 = 41{,}1$ MPa ; $R = -41{,}1/41{,}1 = -1$.
- [2] Crochet : $\sigma_m = (120 + 0)/2 = 60$ MPa ; $\sigma_a = (120 - 0)/2 = 60$ MPa ; $R = 0/120 = 0$.
- [3] Vis : on applique les mêmes définitions :

  $$\sigma_m = \frac{240 + 200}{2} = 220 \text{ MPa} \qquad \sigma_a = \frac{240 - 200}{2} = 20 \text{ MPa}$$

- [4] Le rapport de charge de la vis : $R = 200/240 \approx 0{,}833$, entre 0 et 1, donc cycle ondulé.
- [1] Résultat :

  $$R_{\text{arbre}} = -1 \qquad R_{\text{crochet}} = 0 \qquad R_{\text{vis}} \approx 0{,}83$$

::::

**Conclusion.** Arbre : $\sigma_m = 0$ MPa, $\sigma_a = 41{,}1$ MPa, $R = -1$ (alternée symétrique). Crochet : $\sigma_m = \sigma_a = 60$ MPa, $R = 0$ (répétée). Vis : $\sigma_m = 220$ MPa, $\sigma_a = 20$ MPa, $R \approx 0{,}83$ (ondulée). Seul l'arbre se lit directement sur la courbe de Wöhler.

:::

```python run
CYCLES = {                       # MPa : (sigma_min, sigma_max)
    "arbre": (-41.1, 41.1),
    "crochet": (0.0, 120.0),
    "vis": (200.0, 240.0),
}

for name, (s_min, s_max) in CYCLES.items():
    s_mean = (s_max + s_min) / 2
    s_amp = (s_max - s_min) / 2
    ratio = s_min / s_max
    print(f"{name} : sigma m = {s_mean:.1f} MPa,"
          f" sigma a = {s_amp:.1f} MPa, R = {ratio:.2f}")
```

![Exercice 2 : trois chargements cycliques, graphes exacts de σ(t) sur deux périodes. 1. Point A de l'arbre tournant : de −41,1 à 41,1 MPa, σm = 0, R = −1. 2. Crochet : de 0 à 120 MPa, σm = 60 MPa, R = 0. 3. Vis serrée : de 200 à 240 MPa, σm = 220 MPa, R ≈ 0,83](img/fat-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** La sinusoïde bleue est centrée sur 0 : $\sigma_m = 0$, les pics à $\pm 41{,}1$ MPa.
- **Panneau 2.** La verte touche 0 en bas et 120 MPa en haut : centrée sur 60 MPa.
- **Panneau 3.** La violette oscille peu, entre 200 et 240 MPa, autour de 220 MPa.
- **Interprétation.** La vis a la plus petite amplitude, mais la plus grande contrainte moyenne : seule la vérification de Haigh dira si elle tient.

## Exercice 3 — L'arbre usiné en surcharge

**Difficulté : 3/5**

Un arbre de 45 mm en C45 ($R_m = 630$ MPa), usiné, sans entaille, tourne en flexion à 20 °C. On veut une fiabilité de 99 %.

1. Calculer sa limite d'endurance $\sigma_D$ avec les facteurs de Marin.
2. Construire sa loi de Basquin entre $0{,}9\,R_m$ à $10^3$ cycles et $\sigma_D$ à $10^6$ cycles.
3. Une erreur de montage porte l'amplitude à 250 MPa. Combien de cycles l'arbre tient-il, et combien d'heures à 30 tr/min ?

**Solution**

1. **Marin.** $k_a \approx 0{,}817$, $k_b \approx 0{,}825$, $k_c = k_d = 1$, $k_e = 0{,}814$ : $\sigma_D \approx 172{,}9$ MPa.
2. **Basquin.** $b \approx -0{,}172$ et $\sigma'_f \approx 2\,095$ MPa.
3. **Durée de vie.** $N \approx 1{,}17 \cdot 10^5$ cycles, soit environ 65 h de rotation.

::: demonstration

**Données.** $R_m = 630$ MPa ; $d = 45$ mm ; surface usinée ; flexion ; 20 °C ; fiabilité 99 % ; $\sigma_a = 250$ MPa ; 30 tr/min.

**On cherche.** $\sigma_D$, les paramètres $b$ et $\sigma'_f$, puis $N$ et la durée en heures.

**Raisonnement.** Démonstration directe : on corrige $\sigma'_D$ par Marin, on fait passer la droite de Basquin par deux points, puis on inverse la loi.

:::: calcul Limite d'endurance et durée de vie de l'arbre usiné
- [3] Facteur de surface, usiné ($a = 4{,}51$, $b = -0{,}265$), et facteur de taille, $2{,}79 \leq 45 \leq 51$ mm :

  $$k_a = 4{,}51 \times 630^{-0{,}265} \approx 0{,}817 \qquad k_b = 1{,}24 \times 45^{-0{,}107} \approx 0{,}825$$

- [4] Flexion : $k_c = 1$ ; 20 °C : $k_d = 1$ ; fiabilité 99 % : $k_e = 0{,}814$. Et $\sigma'_D = 0{,}5 \times 630 = 315$ MPa.
- [2] Limite d'endurance de la pièce, calculée avec les facteurs non arrondis (les valeurs arrondies donnent 172,8 MPa) :

  $$\sigma_D = 0{,}817 \times 0{,}825 \times 1 \times 1 \times 0{,}814 \times 315 \approx 172{,}9 \text{ MPa}$$

- [3] Exposant de Basquin entre $\sigma_1 = 567$ MPa à $10^3$ cycles et $\sigma_D$ à $10^6$ cycles :

  $$b = \frac{\log(172{,}9/567)}{3} = \frac{-0{,}5158}{3} \approx -0{,}1719$$

- [4] On isole $\sigma'_f$ dans $\sigma_1 = \sigma'_f\,(2N_1)^b$, avec $2N_1 = 2\,000$ : $\sigma'_f = 567 \times 2\,000^{0{,}1719} \approx 2\,095$ MPa.
- [4] $250$ MPa est entre 172,9 et 567 MPa : on est en endurance limitée, la loi s'applique.
- [3] On inverse la loi de Basquin :

  $$N = \frac{1}{2}\left(\frac{250}{2\,095}\right)^{-1/0{,}1719} \approx 1{,}17 \cdot 10^5 \text{ cycles}$$

- [4] À 30 tr/min, un tour par cycle, l'arbre fait $30 \times 60 = 1\,800$ cycles par heure.
- [1] Résultat :

  $$t = \frac{1{,}17 \cdot 10^5}{1\,800} \approx 65 \text{ h}$$

::::

**Conclusion.** $\sigma_D \approx 172{,}9$ MPa ; $b \approx -0{,}172$ et $\sigma'_f \approx 2\,095$ MPa ; sous 250 MPa, l'arbre tient environ $1{,}17 \cdot 10^5$ cycles, soit 65 h de rotation.

:::

```python run
import math

RM = 630.0                  # MPa, C45 +QT
DIAMETER = 45.0             # mm
SURFACE_A, SURFACE_B = 4.51, -0.265   # Marin, surface usinée
SIZE_A, SIZE_B = 1.24, -0.107         # Marin, taille (2,79 à 51 mm)
K_C, K_D, K_E = 1.0, 1.0, 0.814       # flexion, 20 °C, fiabilité 99 %
ENDURANCE_RATIO = 0.5       # sigma'D = 0,5 Rm
LOW_CYCLE_RATIO = 0.9       # 0,9 Rm à 10^3 cycles
N_1, N_2 = 1e3, 1e6         # cycles, les deux points de Basquin
AMPLITUDE = 250.0           # MPa
SPEED = 30.0                # tr/min
MINUTES_PER_HOUR = 60

k_a = SURFACE_A * RM ** SURFACE_B
k_b = SIZE_A * DIAMETER ** SIZE_B
sigma_d_specimen = ENDURANCE_RATIO * RM
sigma_d = k_a * k_b * K_C * K_D * K_E * sigma_d_specimen
sigma_1 = LOW_CYCLE_RATIO * RM
b = math.log10(sigma_d / sigma_1) / math.log10(N_2 / N_1)
sigma_f = sigma_1 / (2 * N_1) ** b
cycles = 0.5 * (AMPLITUDE / sigma_f) ** (1 / b)
cycles_per_hour = SPEED * MINUTES_PER_HOUR
hours = cycles / cycles_per_hour
print(f"ka = {k_a:.3f}, kb = {k_b:.3f}, sigma D = {sigma_d:.1f} MPa")
print(f"b = {b:.4f}, sigma'f = {sigma_f:.0f} MPa")
print(f"N = {cycles:.3g} cycles, soit {hours:.0f} h")
```

![Exercice 3 : courbes de Wöhler exactes, N en échelle logarithmique de 10² à 10⁸. Bleu : éprouvette polie de C45, σ′D = 315 MPa. Orange : arbre usiné de 45 mm, fiabilité 99 %, de 567 MPa à 10³ cycles à σD = 172,9 MPa à 10⁶ cycles. À σa = 250 MPa, l'arbre tient N ≈ 1,17·10⁵ cycles ; l'éprouvette a une vie illimitée](img/fat-graphe-ex2.svg)

**Sur le graphe.**

- **Courbe bleue.** L'éprouvette polie : palier à 315 MPa, au-dessus de 250 MPa.
- **Courbe orange.** L'arbre usiné part du même point, 567 MPa à $10^3$ cycles, mais descend jusqu'à 172,9 MPa.
- **Point rouge.** À 250 MPa, la courbe orange donne $N \approx 1{,}17 \cdot 10^5$ cycles.
- **Interprétation.** La même amplitude est sans danger pour l'éprouvette et casse l'arbre en 65 h : les facteurs de Marin changent la décision.

## Exercice 4 — La biellette en traction alternée

**Difficulté : 3/5**

La biellette d'un mécanisme de pompe est un plat d'acier S355 laminé à chaud, de largeur 30 mm et d'épaisseur $t$ à choisir. Sa surface reste brute de laminage. La norme NF EN 10025-2 garantit $R_m \geq 470$ MPa de 3 à 100 mm d'épaisseur ; on prend ce minimum.

L'effort axial varie de $-25$ kN à $+25$ kN, à 20 °C, et l'on veut une vie illimitée avec une fiabilité de 99 %. On vérifie le corps de la biellette, loin des yeux d'articulation.

1. Calculer la limite d'endurance $\sigma_D$ du corps avec les facteurs de Marin ; en traction, $k_b = 1$ et $k_c = 0{,}85$.
2. Calculer le coefficient de sécurité $s$ pour $t = 10$ mm.
3. Choisir $t$ dans la série 10, 12, 15, 20 mm pour obtenir $s \geq 2$.

**Solution**

1. **Marin.** $k_a = 57{,}7 \times 470^{-0{,}718} \approx 0{,}696$ et $\sigma'_D = 235$ MPa : $\sigma_D \approx 113{,}2$ MPa.
2. **Épaisseur de 10 mm.** $\sigma_a = 25\,000/300 \approx 83{,}3$ MPa, d'où $s \approx 1{,}36 < 2$ : insuffisant.
3. **Choix.** Il faut $30\,t \geq 2 \times 25\,000/113{,}2 \approx 442$ mm², soit $t \geq 14{,}7$ mm : on prend $t = 15$ mm, avec $s \approx 2{,}04$.

::: demonstration

**Données.** $R_m = 470$ MPa ; surface laminée à chaud ($a = 57{,}7$, $b = -0{,}718$) ; traction : $k_b = 1$, $k_c = 0{,}85$ ; 20 °C : $k_d = 1$ ; 99 % : $k_e = 0{,}814$ ; $F_a = 25\,000$ N ; largeur 30 mm ; $s \geq 2$.

**On cherche.** $\sigma_D$, le coefficient $s$ pour $t = 10$ mm, puis l'épaisseur $t$ qui donne $s \geq 2$.

**Raisonnement.** Démonstration directe : on corrige $\sigma'_D$ par Marin, on calcule l'amplitude de la contrainte normale, puis on isole la section dans la condition $s \geq 2$.

:::: calcul Biellette en traction alternée
- [3] Facteur de surface, laminé à chaud :

  $$k_a = 57{,}7 \times 470^{-0{,}718} \approx 0{,}696$$

- [4] Limite d'endurance de l'éprouvette : $\sigma'_D = 0{,}5 \times 470 = 235$ MPa.
- [2] Limite d'endurance du corps de la biellette :

  $$\sigma_D = 0{,}696 \times 1 \times 0{,}85 \times 1 \times 0{,}814 \times 235 \approx 113{,}2 \text{ MPa}$$

- [4] L'effort va de $-25$ à $+25$ kN : $\sigma_m = 0$ et l'amplitude de l'effort vaut $F_a = 25\,000$ N.
- [3] Pour $t = 10$ mm, la section vaut $30 \times 10 = 300$ mm², et :

  $$\sigma_a = \frac{F_a}{S} = \frac{25\,000}{300} \approx 83{,}3 \text{ MPa} \qquad s = \frac{113{,}2}{83{,}3} \approx 1{,}36$$

- [3] La condition $s \geq 2$ s'écrit $\sigma_D \geq 2\,F_a/S$ ; on isole la section :

  $$S \geq \frac{2\,F_a}{\sigma_D} = \frac{2 \times 25\,000}{113{,}2} \approx 442 \text{ mm}^2$$

- [4] Avec une largeur de 30 mm : $t \geq 442/30 \approx 14{,}7$ mm ; la série donne 15 mm.
- [4] Vérification : $S = 450$ mm², $\sigma_a \approx 55{,}6$ MPa et $s = 113{,}2/55{,}6 \approx 2{,}04$.
- [1] Résultat :

  $$\sigma_D \approx 113{,}2 \text{ MPa} \qquad t = 15 \text{ mm} \qquad s \approx 2{,}04$$

::::

**Conclusion.** La surface brute de laminage et la traction réduisent la limite d'endurance à 113,2 MPa, moins de la moitié de $\sigma'_D$. Le plat de 10 mm ne donne que $s \approx 1{,}36$ ; il faut un plat de 15 mm, avec $s \approx 2{,}04$.

:::

```python run
RM = 470.0                  # MPa, S355, minimum de NF EN 10025-2
SURFACE_A, SURFACE_B = 57.7, -0.718    # Marin, laminé à chaud
K_B, K_C, K_D, K_E = 1.0, 0.85, 1.0, 0.814   # traction, 20 °C, 99 %
ENDURANCE_RATIO = 0.5       # sigma'D = 0,5 Rm
FORCE_AMPLITUDE = 25000.0   # N
WIDTH = 30.0                # mm
THICKNESSES = (10, 12, 15, 20)   # mm, série disponible
SAFETY = 2.0


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


k_a = SURFACE_A * RM ** SURFACE_B
sigma_d = k_a * K_B * K_C * K_D * K_E * ENDURANCE_RATIO * RM
print(f"ka = {fr(k_a, 3)}, sigma D = {fr(sigma_d)} MPa")
min_area = SAFETY * FORCE_AMPLITUDE / sigma_d
print(f"section mini = {fr(min_area, 0)} mm², t mini = {fr(min_area / WIDTH)} mm")
for thickness in THICKNESSES:
    sigma_a = FORCE_AMPLITUDE / (WIDTH * thickness)
    safety = sigma_d / sigma_a
    verdict = "convient" if safety >= SAFETY else "insuffisant"
    print(f"t = {thickness} mm : sigma a = {fr(sigma_a)} MPa, s = {fr(safety, 2)} ({verdict})")
```

![Exercice 4 : graphe exact du coefficient de sécurité en fatigue s = σD × 30 t / 25 000 de la biellette en S355 laminé à chaud (σD ≈ 113,2 MPa) en fonction de l'épaisseur t de 8 à 20 mm ; tirets rouges : s = 2 ; points : t = 10 mm, s ≈ 1,36 ; t = 12 mm, s ≈ 1,63 ; t = 15 mm, s ≈ 2,04 (choix) ; épaisseur minimale 14,7 mm](img/fat-biellette.svg)

**Sur le graphe.**

- **Droite bleue.** Le coefficient $s$ est proportionnel à l'épaisseur, car l'amplitude de contrainte varie comme $1/t$.
- **Tirets rouges.** Le seuil $s = 2$, coupé par la droite à $t = 14{,}7$ mm.
- **Points.** 10 et 12 mm restent sous le seuil ; 15 mm le dépasse, avec $s \approx 2{,}04$.
- **Interprétation.** Le plat de 15 mm est le premier de la série qui passe ; en statique, le plat de 10 mm aurait eu une marge de 4,3 sur $R_e = 355$ MPa.

## Exercice 5 — L'arbre de convoyeur entaillé en surcharge

**Difficulté : 4/5**

Un arbre de convoyeur en C45 ($R_m = 630$ MPa), usiné, a un diamètre $d = 30$ mm au pied d'un épaulement. Le congé a un rayon $r = 1$ mm et le cours des [concentrations de contraintes](concentrations-contraintes.md) donne $K_t \approx 2{,}0$ en flexion. L'arbre tourne à 100 tr/min sous un moment fixe, à 20 °C, avec une fiabilité demandée de 99 %.

Après un changement de tambour, l'amplitude nominale de flexion au pied du congé atteint $\sigma_{a,\text{nom}} = 110$ MPa.

1. Calculer la limite d'endurance $\sigma_D$ de l'arbre et le coefficient effectif $K_f$.
2. Construire la loi de Basquin de l'arbre, de $0{,}9\,R_m$ à $10^3$ cycles jusqu'à $\sigma_D$ à $10^6$ cycles, et calculer sa durée de vie, en cycles puis en heures.
3. Quelle amplitude nominale maximale donnerait une vie illimitée avec $s = 1{,}5$ ?

**Solution**

1. **Endurance et entaille.** $k_a \approx 0{,}817$, $k_b = 1{,}24 \times 30^{-0{,}107} \approx 0{,}862$ : $\sigma_D \approx 180{,}6$ MPa. $a \approx 0{,}213$ mm, $q \approx 0{,}825$ : $K_f \approx 1{,}82$.
2. **Durée de vie.** $\sigma_a = 1{,}825 \times 110 \approx 200{,}7$ MPa, au-dessus de $\sigma_D$ : endurance limitée. $b \approx -0{,}1656$, $\sigma'_f \approx 1\,997$ MPa, $N \approx 5{,}28 \cdot 10^5$ cycles, soit environ 88 h.
3. **Vie illimitée.** $\sigma_{a,\text{nom}} \leq 180{,}6/(1{,}5 \times 1{,}825) \approx 66{,}0$ MPa.

::: demonstration

**Données.** $R_m = 630$ MPa ; $d = 30$ mm ; usiné ; flexion ; 20 °C ; 99 % ; $r = 1$ mm ; $K_t = 2{,}0$ ; $\sigma_{a,\text{nom}} = 110$ MPa ; 100 tr/min ; $s = 1{,}5$.

**On cherche.** $\sigma_D$, $K_f$, la durée de vie $N$ et l'amplitude nominale admissible en vie illimitée.

**Raisonnement.** Démonstration directe : on corrige $\sigma'_D$ par Marin, on calcule $K_f$ par Peterson, on construit la droite de Basquin de l'arbre puis on l'inverse ; enfin on isole $\sigma_{a,\text{nom}}$ dans la condition de sécurité.

:::: calcul Arbre entaillé en endurance limitée
- [3] Facteurs de surface et de taille, $2{,}79 \leq 30 \leq 51$ mm :

  $$k_a = 4{,}51 \times 630^{-0{,}265} \approx 0{,}817 \qquad k_b = 1{,}24 \times 30^{-0{,}107} \approx 0{,}862$$

- [2] Avec $k_c = k_d = 1$, $k_e = 0{,}814$ et $\sigma'_D = 315$ MPa :

  $$\sigma_D = 0{,}817 \times 0{,}862 \times 0{,}814 \times 315 \approx 180{,}6 \text{ MPa}$$

- [3] Sensibilité à l'entaille du C45 pour $r = 1$ mm, formule de Peterson :

  $$a = 0{,}025 \left(\frac{2\,070}{630}\right)^{1{,}8} \approx 0{,}213 \text{ mm} \qquad q = \frac{1}{1 + 0{,}213/1} \approx 0{,}825$$

- [4] $K_f = 1 + 0{,}825 \times (2{,}0 - 1) \approx 1{,}825$, puis $\sigma_a = 1{,}825 \times 110 \approx 200{,}7$ MPa $> \sigma_D$ : endurance limitée.
- [3] Droite de Basquin de l'arbre, entre 567 MPa à $10^3$ cycles et 180,6 MPa à $10^6$ cycles :

  $$b = \frac{\log(180{,}6/567)}{3} = \frac{-0{,}4969}{3} \approx -0{,}1656$$

- [4] $\sigma'_f = 567 \times 2\,000^{0{,}1656} \approx 1\,997$ MPa.
- [3] On inverse la loi de Basquin :

  $$N = \frac{1}{2}\left(\frac{200{,}7}{1\,997}\right)^{-1/0{,}1656} \approx 5{,}28 \cdot 10^5 \text{ cycles}$$

- [4] À 100 tr/min, un cycle par tour : $100 \times 60 = 6\,000$ cycles par heure, d'où $5{,}28 \cdot 10^5/6\,000 \approx 88$ h.
- [3] Vie illimitée avec $s = 1{,}5$ : $\sigma_D \geq s\,K_f\,\sigma_{a,\text{nom}}$, donc :

  $$\sigma_{a,\text{nom}} \leq \frac{\sigma_D}{s\,K_f} = \frac{180{,}6}{1{,}5 \times 1{,}825} \approx 66{,}0 \text{ MPa}$$

- [1] Résultat :

  $$N \approx 5{,}28 \cdot 10^5 \text{ cycles} \qquad t \approx 88 \text{ h} \qquad \sigma_{a,\text{nom}} \leq 66{,}0 \text{ MPa}$$

::::

**Conclusion.** Le congé de 1 mm porte l'amplitude réelle à 200,7 MPa, au-dessus de la limite d'endurance de 180,6 MPa. L'arbre casserait après environ $5{,}28 \cdot 10^5$ cycles, soit 88 h de marche.

Pour une vie illimitée avec $s = 1{,}5$, l'amplitude nominale doit redescendre à 66,0 MPa, 40 % de moins.

:::

```python run
import math

RM = 630.0                  # MPa, C45 +QT
DIAMETER = 30.0             # mm
FILLET = 1.0                # mm
KT = 2.0                    # flexion, épaulement donné
NOMINAL_AMPLITUDE = 110.0   # MPa
SPEED = 100.0               # tr/min
SAFETY = 1.5
SURFACE_A, SURFACE_B = 4.51, -0.265   # Marin, surface usinée
SIZE_A, SIZE_B = 1.24, -0.107         # Marin, taille (2,79 à 51 mm)
K_C, K_D, K_E = 1.0, 1.0, 0.814       # flexion, 20 °C, fiabilité 99 %
ENDURANCE_RATIO = 0.5       # sigma'D = 0,5 Rm
LOW_CYCLE_RATIO = 0.9       # 0,9 Rm à 10^3 cycles
N_1, N_2 = 1e3, 1e6         # cycles, les deux points de Basquin
PETERSON_CONSTANT = 0.025   # mm
PETERSON_RM = 2070.0        # MPa
PETERSON_EXPONENT = 1.8
MINUTES_PER_HOUR = 60


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


k_a = SURFACE_A * RM ** SURFACE_B
k_b = SIZE_A * DIAMETER ** SIZE_B
sigma_d = k_a * k_b * K_C * K_D * K_E * ENDURANCE_RATIO * RM
length = PETERSON_CONSTANT * (PETERSON_RM / RM) ** PETERSON_EXPONENT
q = 1 / (1 + length / FILLET)
kf = 1 + q * (KT - 1)
sigma_a = kf * NOMINAL_AMPLITUDE
print(f"ka = {fr(k_a, 3)}, kb = {fr(k_b, 3)}, sigma D = {fr(sigma_d)} MPa")
print(f"a = {fr(length, 3)} mm, q = {fr(q, 3)}, Kf = {fr(kf, 3)}, sigma a = {fr(sigma_a)} MPa")

sigma_1 = LOW_CYCLE_RATIO * RM
b = math.log10(sigma_d / sigma_1) / math.log10(N_2 / N_1)
sigma_f = sigma_1 / (2 * N_1) ** b
cycles = 0.5 * (sigma_a / sigma_f) ** (1 / b)
hours = cycles / (SPEED * MINUTES_PER_HOUR)
print(f"b = {fr(b, 4)}, sigma'f = {fr(sigma_f, 0)} MPa")
print(f"N = {cycles:.3g} cycles, soit {fr(hours, 0)} h".replace(".", ","))
print(f"amplitude nominale admissible = {fr(sigma_d / (SAFETY * kf))} MPa")
```

![Exercice 5 : courbe de Wöhler exacte de l'arbre usiné de 30 mm en C45 (fiabilité 99 %), N en échelle logarithmique de 10³ à 10⁷ cycles : de 567 MPa à 10³ cycles jusqu'à σD = 180,6 MPa à 10⁶ cycles, puis palier ; point rouge : amplitude au pied du congé σa = Kf σa,nom ≈ 200,7 MPa (Kf ≈ 1,82), N ≈ 5,28·10⁵ cycles ; tirets verts : σD/1,5 ≈ 120,4 MPa, amplitude au pied du congé admise en vie illimitée, soit 66,0 MPa nominaux](img/fat-arbre-entaille.svg)

**Sur le graphe.**

- **Courbe orange.** La droite de Basquin de l'arbre, entre 567 MPa à $10^3$ cycles et le palier de 180,6 MPa.
- **Point rouge.** L'amplitude de 200,7 MPa au pied du congé coupe la courbe à $N \approx 5{,}28 \cdot 10^5$ cycles, juste avant le palier.
- **Tirets verts.** L'amplitude admise au pied du congé, $\sigma_D/1{,}5 \approx 120{,}4$ MPa, soit 66,0 MPa nominaux.
- **Interprétation.** Le point rouge est à peine 11 % au-dessus du palier, mais cela suffit pour passer d'une vie illimitée à 88 heures.

## Exercice 6 — L'arbre du treuil

**Difficulté : 4/5**

L'arbre du tambour du treuil (fil 3) passe de $d = 45$ mm à $D = 55$ mm sous le tambour, avec un congé de rayon 3 mm. Le cours des [concentrations de contraintes](concentrations-contraintes.md) donne, au pied du congé, $K_t \approx 1{,}84$ en flexion.

- **Modèle.** Le tambour est le point C, comme au fil 3 ; par prudence, on garde au point $A$ le moment maximal $M_f = 367{,}9$ N·m.
- **Service.** Arbre usiné, 20 °C, fiabilité 99 % ; 30 tr/min pendant 20 000 h ; coefficient de sécurité demandé $s \geq 3$.
- **Acier C45 trempé et revenu.** $R_m = 630$ MPa, $R_{p0,2} \geq 370$ MPa, barre de 40 à 100 mm (NF EN ISO 683-1, ex-EN 10083-2).
- **Acier 42CrMo4 trempé et revenu.** $R_m = 900$ MPa, $R_{p0,2} \geq 650$ MPa, barre de 40 à 100 mm (NF EN ISO 683-2, ex-EN 10083-3).

![Exercice 6 : arbre du tambour du treuil, tournant à 30 tr/min. 1. Vue de face à l'échelle 1,2 px/mm : paliers O et B à ℓ = 300 mm, tambour de rayon r = 100 mm au milieu C, câble vertical F = 4 905 N ; l'arbre de d = 45 mm passe à D = 55 mm sous le tambour ; le point A est au pied du congé, en bas, juste à gauche du tambour. 2. Zoom sur le congé : d = 45 mm, D = 55 mm, épaulement de 5 mm, rayon de congé 3 mm](img/fat-montage-ex3.svg)

1. Décrire le cycle de la contrainte normale au point $A$ pour le C45 : $\sigma_m$, $\sigma_a$ au pied du congé, $R$.
2. Calculer le nombre de cycles demandé. Dans quel domaine de la courbe de Wöhler est-on ?
3. Calculer le coefficient de sécurité en fatigue avec chaque acier, et choisir.

**Solution**

1. **Cycle.** $\sigma_{a,\text{nom}} = 41{,}1$ MPa ; $q \approx 0{,}934$, $K_f \approx 1{,}78$ : $\sigma_a \approx 73{,}4$ MPa, $\sigma_m = 0$, $R = -1$.
2. **Nombre de cycles.** $N = 3{,}6 \cdot 10^7$ cycles, au-delà de $10^6$ : endurance illimitée, on vérifie avec $\sigma_D$.
3. **Choix.** C45 : $\sigma_D \approx 172{,}9$ MPa, $s \approx 2{,}36 < 3$. 42CrMo4 : $\sigma_D \approx 224{,}7$ MPa, $K_f \approx 1{,}81$, $s \approx 3{,}02 \geq 3$. On retient le 42CrMo4.

::: demonstration

**Données.** $M_f = 367\,875$ N·mm ; $d = 45$ mm ; $K_t = 1{,}84$ ; congé de 3 mm ; $R_m = 630$ ou 900 MPa ; usiné, 20 °C, 99 % ; 30 tr/min pendant 20 000 h ; $s \geq 3$.

**On cherche.** Le cycle au point $A$, le nombre de cycles $N$ et le coefficient $s$ de chaque acier.

**Raisonnement.** Démonstration directe : contrainte nominale de flexion, coefficient $K_f$, limite d'endurance de la pièce par Marin, puis rapport $\sigma_D/\sigma_a$.

:::: calcul Vérification en fatigue de l'arbre épaulé
- [3] Contrainte nominale de flexion au point $A$, sur le petit diamètre :

  $$\sigma_{a,\text{nom}} = \frac{32\,M_f}{\pi d^3} = \frac{32 \times 367\,875}{\pi \times 45^3} \approx 41{,}1 \text{ MPa}$$

- [4] L'arbre tourne sous un moment fixe : $\sigma_{\max} = 41{,}1$ MPa en bas, $\sigma_{\min} = -41{,}1$ MPa en haut, donc $\sigma_m = 0$ et $R = -1$.
- [3] Sensibilité à l'entaille du C45, formule de Peterson avec le congé de 3 mm :

  $$a = 0{,}025 \left(\frac{2\,070}{630}\right)^{1{,}8} \approx 0{,}213 \text{ mm} \qquad q = \frac{1}{1 + 0{,}213/3} \approx 0{,}934$$

- [4] $K_f = 1 + 0{,}934 \times (1{,}84 - 1) \approx 1{,}784$, puis $\sigma_a = 1{,}784 \times 41{,}12 \approx 73{,}4$ MPa.
- [3] Nombre de cycles, un cycle par tour :

  $$N = 30 \times 60 \times 20\,000 = 3{,}6 \cdot 10^7 \text{ cycles}$$

- [4] $3{,}6 \cdot 10^7 > 10^6$ : on est dans le domaine d'endurance illimitée, la référence est $\sigma_D$.
- [3] Limite d'endurance de l'arbre en C45 (exercice 3) : $\sigma_D = 0{,}817 \times 0{,}825 \times 0{,}814 \times 315 \approx 172{,}9$ MPa, facteurs non arrondis.
- [2] Coefficient de sécurité du C45 :

  $$s = \frac{\sigma_D}{K_f\,\sigma_{a,\text{nom}}} = \frac{172{,}9}{73{,}4} \approx 2{,}36$$

- [3] 42CrMo4 : $a = 0{,}025 \times (2\,070/900)^{1{,}8} \approx 0{,}112$ mm, $q \approx 0{,}964$, $K_f \approx 1{,}81$, $\sigma_a \approx 74{,}4$ MPa.
- [4] Son facteur de surface baisse, car un acier plus dur est plus sensible à l'usinage : $k_a = 4{,}51 \times 900^{-0{,}265} \approx 0{,}744$.
- [3] Limite d'endurance de l'arbre en 42CrMo4 :

  $$\sigma_D = 0{,}744 \times 0{,}825 \times 0{,}814 \times 0{,}5 \times 900 \approx 224{,}7 \text{ MPa}$$

- [1] Résultat :

  $$s_{\text{C45}} \approx 2{,}36 < 3 \qquad s_{\text{42CrMo4}} = \frac{224{,}7}{74{,}4} \approx 3{,}02 \geq 3$$

::::

**Conclusion.** Au point $A$, $\sigma_m = 0$ et $R = -1$ ; l'amplitude au pied du congé vaut 73,4 MPa en C45. Les $3{,}6 \cdot 10^7$ cycles placent l'arbre en endurance illimitée. Le C45 donne $s \approx 2{,}36$, insuffisant ; le 42CrMo4 donne $s \approx 3{,}02$ : on le retient.

:::

```python run
import math

FORCE = 4905.0               # N, câble
SPAN = 300.0                 # mm, entre les paliers O et B
DIAMETER = 45.0              # mm
FILLET = 3.0                 # mm, rayon du congé
KT = 1.84                    # flexion, épaulement 55/45, r = 3 mm
KT_R5 = 1.64                 # flexion, même épaulement, r = 5 mm
LARGE_FILLET = 5.0           # mm
K_C, K_D, K_E = 1.0, 1.0, 0.814     # flexion, 20 °C, fiabilité 99 %
ENDURANCE_RATIO = 0.5        # sigma'D = 0,5 Rm
SPEED = 30                   # tr/min
SERVICE_HOURS = 20000        # h
MINUTES_PER_HOUR = 60
MACHINED = (4.51, -0.265)    # Marin, surface usinée : ka = a Rm^b
GROUND = (1.58, -0.085)      # Marin, surface rectifiée
SIZE = (1.24, -0.107)        # Marin, taille : kb = a d^b (2,79 à 51 mm)
PETERSON_CONSTANT = 0.025    # mm, constante de Peterson en flexion
PETERSON_RM = 2070.0         # MPa
PETERSON_EXPONENT = 1.8
STEELS = {"C45": 630.0, "42CrMo4": 900.0}   # Rm en MPa


def notch_factor(rm, fillet, kt):
    """Sensibilité q de Peterson et coefficient Kf."""
    length = PETERSON_CONSTANT * (PETERSON_RM / rm) ** PETERSON_EXPONENT
    q = 1 / (1 + length / fillet)
    return q, 1 + q * (kt - 1)


def part_endurance(rm, surface):
    """Limite d'endurance de la pièce, sigma D = ka kb kc kd ke sigma'D."""
    k_a = surface[0] * rm ** surface[1]
    k_b = SIZE[0] * DIAMETER ** SIZE[1]
    return k_a * k_b * K_C * K_D * K_E * ENDURANCE_RATIO * rm


bending = FORCE * SPAN / 4                   # N.mm, moment au point A
sigma_nom = 32 * bending / (math.pi * DIAMETER ** 3)
cycles = SPEED * MINUTES_PER_HOUR * SERVICE_HOURS   # un cycle par tour
print(f"sigma nom = {sigma_nom:.1f} MPa, N = {cycles:.2g} cycles")
for name, rm in STEELS.items():
    q, kf = notch_factor(rm, FILLET, KT)
    sigma_a = kf * sigma_nom
    sigma_d = part_endurance(rm, MACHINED)
    safety = sigma_d / sigma_a
    print(f"{name} : q = {q:.3f}, Kf = {kf:.2f},"
          f" sigma a = {sigma_a:.1f} MPa,")
    print(f"  sigma D = {sigma_d:.1f} MPa, s = {safety:.2f}")

# C45 : deux retouches qui ne suffisent pas
rm_c45 = STEELS["C45"]
_, kf_c45 = notch_factor(rm_c45, FILLET, KT)
safety_ground = part_endurance(rm_c45, GROUND) / (kf_c45 * sigma_nom)
print(f"C45 rectifié : s = {safety_ground:.2f}")
_, kf_r5 = notch_factor(rm_c45, LARGE_FILLET, KT_R5)
safety_r5 = part_endurance(rm_c45, MACHINED) / (kf_r5 * sigma_nom)
print(f"C45, r = 5 mm : s = {safety_r5:.2f}")
```

![Exercice 6 : courbes de Wöhler exactes de l'arbre usiné de 45 mm (fiabilité 99 %), N en échelle logarithmique de 10³ à 10⁹ ; C45 : σD = 172,9 MPa ; 42CrMo4 : σD = 224,7 MPa ; durée de vie demandée N = 3,6·10⁷ cycles ; amplitude au pied du congé σa = 73,4 MPa (C45) et 74,4 MPa (42CrMo4) ; s = 2,36 pour le C45, 3,02 pour le 42CrMo4](img/fat-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe orange.** Le C45 : palier à 172,9 MPa dès $10^6$ cycles.
- **Courbe violette.** Le 42CrMo4 : partie de 810 MPa à $10^3$ cycles, palier à 224,7 MPa.
- **Tirets rouges.** La durée demandée, $3{,}6 \cdot 10^7$ cycles, tombe sur les deux paliers.
- **Points.** Les amplitudes au pied du congé, 73,4 et 74,4 MPa, presque confondues, bien sous les paliers.
- **Interprétation.** Les deux aciers tiennent indéfiniment ; seul le 42CrMo4 garde la marge de 3 demandée pour un appareil de levage.

**Décision : on retient un arbre en 42CrMo4 trempé et revenu, usiné, avec un congé de 3 mm ($s \approx 3{,}02$). Le C45 ne passe ni rectifié ($s \approx 2{,}63$) ni avec le plus grand congé, $r = 5$ mm, $K_t \approx 1{,}64$ ($s \approx 2{,}61$). La torsion, presque constante, reste à ajouter : c'est le [diagramme de Haigh](haigh-goodman-miner.md).**

## Exercice 7 — L'essieu du chariot de transfert (exercice pivot : diamètre d'un essieu tournant en fatigue)

**Difficulté : 5/5**

Un chariot de transfert d'atelier pèse 4 t en charge. Il roule sur deux rails, avec deux essieux tournants : les roues, de diamètre 200 mm, sont calées aux deux bouts de chaque essieu, à 1 000 mm l'une de l'autre.

Le châssis repose sur chaque essieu par deux paliers à roulements, placés à $c = 60$ mm à l'intérieur des roues. On admet que la charge se répartit également sur les quatre roues, avec $g = 9{,}81$ m/s².

- **Essieu.** Acier 42CrMo4 trempé et revenu, $R_m = 900$ MPa, usiné. Portée de roulement de diamètre $d$, corps central de diamètre $D = d + 10$ mm entre les paliers ; congé $r = 3$ mm au pied de l'épaulement, juste à l'intérieur de chaque palier.
- **Service.** 20 km par jour, 250 jours par an, pendant 20 ans ; 20 °C, fiabilité 99 % ; $s \geq 3$, convention du fil pour la manutention.
- **Épaulement.** Formule de Pilkey en flexion, $K_t = C_1 + C_2\,x + C_3\,x^2 + C_4\,x^3$ avec $x = 2h/D$ et $h = 5$ mm. Ici $h/r = 5/3$ pour tous les diamètres, d'où $C_1 \approx 2{,}286$, $C_2 \approx -2{,}849$, $C_3 \approx 2{,}238$ et $C_4 \approx -0{,}699$.
- **Taille.** Au-delà de 51 mm, Shigley donne $k_b = 1{,}51\,d^{-0{,}157}$ pour $51 < d \leq 254$ mm.

1. Tracer le diagramme du moment fléchissant de l'essieu et donner le moment au pied du congé.
2. Calculer le nombre de cycles vu par un point de l'essieu. Dans quel domaine de la courbe de Wöhler est-on ?
3. Calculer le coefficient de sécurité $s$ pour $d = 45$, 50 et 55 mm, puis choisir le plus petit diamètre qui convient.

![Exercice 7 : essieu tournant du chariot de transfert, à l'échelle 0,6 px/mm. En haut : roues de 200 mm calées aux deux bouts, à 1 000 mm, réactions des rails P = 9 810 N vers le haut ; paliers du châssis à c = 60 mm à l'intérieur des roues, charges P = 9 810 N vers le bas ; portées de diamètre d, corps central D = d + 10 mm, congé r = 3 mm au pied de chaque épaulement (points rouges). En bas : diagramme exact du moment fléchissant, nul aux roues, croissant jusqu'à 588,6 N·m aux paliers, constant à 588,6 N·m entre eux](img/fat-essieu-montage.svg)

**Rappel.** [Efforts tranchants et moments fléchissants](../fil-2-flexion/efforts-tranchants-moments-flechissants.md) : le moment fléchissant dans une section est la somme des moments des forces situées d'un côté ; il varie de façon affine entre deux charges et reste constant là où l'effort tranchant est nul.

**Rappel.** [Concentrations de contraintes](concentrations-contraintes.md) : au pied d'un épaulement d'arbre en flexion, $\sigma_{\max} = K_t\,\sigma_{\text{nom}}$, avec $\sigma_{\text{nom}}$ calculée sur le petit diamètre ; la formule de Pilkey donne $K_t$ à partir de $x = 2h/D$ et de $h/r$.

**Solution**

1. **Moment.** $P = 4\,000 \times 9{,}81/4 = 9\,810$ N par roue. Le moment croît de 0 à la roue jusqu'à $P\,c = 588{,}6$ N·m au palier, puis reste constant entre les paliers : c'est la valeur au pied du congé.
2. **Cycles.** Un tour de roue fait $\pi \times 0{,}2 \approx 0{,}628$ m : $N \approx 1{,}59 \cdot 10^8$ cycles, au-delà de $10^6$ : endurance illimitée, on vérifie avec $\sigma_D$.
3. **Diamètre.** $q \approx 0{,}964$ et $k_a \approx 0{,}744$ pour tous les diamètres. $d = 45$ mm : $s \approx 1{,}89$ ; $d = 50$ mm : $s \approx 2{,}52$ ; $d = 55$ mm : $K_t \approx 1{,}898$, $K_f \approx 1{,}866$, $\sigma_D \approx 219{,}2$ MPa, $s \approx 3{,}26$.

**Décision : on retient un essieu en 42CrMo4 avec des portées de 55 mm et un corps de 65 mm, congé de 3 mm ($s \approx 3{,}26$). L'essieu de 50 mm, avec $s \approx 2{,}52$, n'atteint pas la marge de 3 demandée.**

::: demonstration

**Données.** $m = 4\,000$ kg ; 4 roues ; $c = 60$ mm ; roues de 200 mm ; 20 km/jour, 250 jours/an, 20 ans ; $R_m = 900$ MPa ; usiné ; 99 % ; $D = d + 10$ mm ; $r = 3$ mm ; $C_1$ à $C_4$ ; $s \geq 3$.

**On cherche.** Le moment au pied du congé, le nombre de cycles $N$ et le coefficient $s(d)$ pour $d = 45$, 50 et 55 mm.

**Raisonnement.** Démonstration directe : on trace le moment par la méthode des sections, on compte les tours de roue, puis on calcule pour chaque diamètre $K_t$, $K_f$, $\sigma_D$ et la contrainte nominale.

:::: calcul Essieu tournant du chariot de transfert
- [3] Charge par roue, répartie également sur les quatre roues :

  $$P = \frac{m\,g}{4} = \frac{4\,000 \times 9{,}81}{4} = 9\,810 \text{ N}$$

- [4] Coupure entre la roue et le palier, à la distance $x \leq c$ de la roue : seule la réaction $P$ agit à gauche, donc $M(x) = P\,x$, affine.
- [4] Coupure entre les paliers : à gauche, $P$ vers le haut à la roue et $P$ vers le bas au palier, d'où $M = P\,x - P\,(x - c) = P\,c$, constant.
- [3] Moment au pied du congé, entre les paliers :

  $$M_f = P\,c = 9\,810 \times 60 = 588\,600 \text{ N·mm} = 588{,}6 \text{ N·m}$$

- [4] L'essieu tourne sous ce moment fixe : en un point du congé, $\sigma_m = 0$ et $R = -1$, un cycle par tour de roue.
- [3] Nombre de tours sur la vie du chariot :

  $$N = \frac{20\,000 \text{ m}}{\pi \times 0{,}2 \text{ m}} \times 250 \times 20 \approx 1{,}59 \cdot 10^8 \text{ cycles}$$

- [4] $1{,}59 \cdot 10^8 > 10^6$ : domaine d'endurance illimitée, la référence est $\sigma_D$.
- [4] Pour le 42CrMo4 et $r = 3$ mm, communs à tous les diamètres : $k_a = 4{,}51 \times 900^{-0{,}265} \approx 0{,}744$ ; $a \approx 0{,}112$ mm et $q = 1/(1 + 0{,}112/3) \approx 0{,}964$.
- [3] Pour $d = 55$ mm, $D = 65$ mm et $x = 10/65 \approx 0{,}1538$ :

  $$K_t = 2{,}286 - 2{,}849 \times 0{,}1538 + 2{,}238 \times 0{,}0237 - 0{,}699 \times 0{,}0036 \approx 1{,}898$$

- [4] $K_f = 1 + 0{,}964 \times 0{,}898 \approx 1{,}866$ ; $k_b = 1{,}51 \times 55^{-0{,}157} \approx 0{,}805$.
- [3] Limite d'endurance et contrainte nominale pour $d = 55$ mm :

  $$\sigma_D = 0{,}744 \times 0{,}805 \times 0{,}814 \times 450 \approx 219{,}2 \text{ MPa} \qquad \sigma_{a,\text{nom}} = \frac{32 \times 588\,600}{\pi \times 55^3} \approx 36{,}0 \text{ MPa}$$

- [2] Coefficient de sécurité pour $d = 55$ mm :

  $$s = \frac{\sigma_D}{K_f\,\sigma_{a,\text{nom}}} = \frac{219{,}2}{1{,}866 \times 36{,}0} \approx 3{,}26$$

- [4] Mêmes calculs pour $d = 45$ mm ($K_t \approx 1{,}838$, $\sigma_D \approx 224{,}7$ MPa, $\sigma_{a,\text{nom}} \approx 65{,}8$ MPa) : $s \approx 1{,}89$. Pour $d = 50$ mm ($K_t \approx 1{,}870$, $\sigma_D \approx 222{,}2$ MPa, $\sigma_{a,\text{nom}} \approx 48{,}0$ MPa) : $s \approx 2{,}52$.
- [1] Résultat :

  $$s(45) \approx 1{,}89 \qquad s(50) \approx 2{,}52 \qquad s(55) \approx 3{,}26 \geq 3$$

::::

**Conclusion.** Le moment vaut 588,6 N·m au pied du congé, et l'essieu voit $1{,}59 \cdot 10^8$ cycles : la vérification se fait en vie illimitée.

Quand $d$ grandit, $K_t$ monte un peu et $\sigma_D$ baisse un peu, mais la contrainte nominale chute comme $1/d^3$. Le premier diamètre qui donne $s \geq 3$ est $d = 55$ mm, avec $s \approx 3{,}26$.

:::

```python run
import math

MASS = 4000.0               # kg, chariot en charge
GRAVITY = 9.81              # m/s²
WHEELS = 4
OVERHANG = 60.0             # mm, de la roue au palier
WHEEL_DIAMETER = 0.2        # m
DISTANCE_PER_DAY = 20000.0  # m
DAYS_PER_YEAR = 250
YEARS = 20
RM = 900.0                  # MPa, 42CrMo4 +QT
STEP = 10.0                 # mm, D = d + 10
FILLET = 3.0                # mm
PILKEY = (2.286, -2.849, 2.238, -0.699)   # C1 à C4 pour h/r = 5/3
MACHINED = (4.51, -0.265)   # Marin, surface usinée
SMALL_SIZE = (1.24, -0.107)   # Marin, taille de 2,79 à 51 mm
LARGE_SIZE = (1.51, -0.157)   # Marin, taille de 51 à 254 mm
SIZE_LIMIT = 51.0           # mm
K_C, K_D, K_E = 1.0, 1.0, 0.814   # flexion, 20 °C, fiabilité 99 %
ENDURANCE_RATIO = 0.5       # sigma'D = 0,5 Rm
PETERSON_CONSTANT = 0.025   # mm
PETERSON_RM = 2070.0        # MPa
PETERSON_EXPONENT = 1.8
DIAMETERS = (45.0, 50.0, 55.0)   # mm
SAFETY = 3.0


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


load = MASS * GRAVITY / WHEELS
moment = load * OVERHANG                     # N.mm, entre les paliers
cycles = DISTANCE_PER_DAY / (math.pi * WHEEL_DIAMETER) * DAYS_PER_YEAR * YEARS
print(f"P = {fr(load, 0)} N, M = {fr(moment / 1000)} N·m, N = {fr(cycles / 1e8, 2)}·10^8 cycles")

k_a = MACHINED[0] * RM ** MACHINED[1]
length = PETERSON_CONSTANT * (PETERSON_RM / RM) ** PETERSON_EXPONENT
q = 1 / (1 + length / FILLET)
print(f"ka = {fr(k_a, 3)}, q = {fr(q, 3)}")
for d in DIAMETERS:
    x = 2 * (STEP / 2) / (d + STEP)
    kt = sum(c * x ** k for k, c in enumerate(PILKEY))
    kf = 1 + q * (kt - 1)
    size = SMALL_SIZE if d <= SIZE_LIMIT else LARGE_SIZE
    k_b = size[0] * d ** size[1]
    sigma_d = k_a * k_b * K_C * K_D * K_E * ENDURANCE_RATIO * RM
    sigma_nom = 32 * moment / (math.pi * d ** 3)
    safety = sigma_d / (kf * sigma_nom)
    verdict = "convient" if safety >= SAFETY else "insuffisant"
    print(f"d = {fr(d, 0)} mm : Kt = {fr(kt, 3)}, Kf = {fr(kf, 3)}, sigma D = {fr(sigma_d)} MPa,")
    print(f"  sigma nom = {fr(sigma_nom)} MPa, s = {fr(safety, 2)} ({verdict})")
```

![Exercice 7 : graphe exact du coefficient de sécurité en fatigue s(d) de l'essieu en 42CrMo4 en fonction du diamètre d des portées, de 40 à 60 mm, avec D = d + 10 mm, r = 3 mm et M = 588,6 N·m ; tirets rouges : s = 3 ; points : d = 45 mm, s ≈ 1,89 ; d = 50 mm, s ≈ 2,52 ; d = 55 mm, s ≈ 3,26 (choix) ; la courbe coupe s = 3 vers d ≈ 53,3 mm](img/fat-essieu-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** Le coefficient $s$ croît vite avec $d$, à peu près comme $d^3$ : la baisse de la contrainte nominale l'emporte sur la hausse de $K_t$ et la baisse de $k_b$.
- **Tirets rouges.** Le seuil $s = 3$, franchi entre 50 et 55 mm.
- **Points.** 45 et 50 mm restent sous le seuil ; 55 mm le dépasse avec $s \approx 3{,}26$.
- **Interprétation.** Gagner 5 mm de diamètre fait passer de 2,52 à 3,26 : en fatigue, quelques millimètres décident de la marge.

# Ce qu'il faut retenir

- Une contrainte qui varie un grand nombre de fois peut rompre une pièce bien sous $R_e$ : amorçage en surface, propagation lisse, rupture finale rugueuse.
- Un cycle se décrit par sa moyenne, son amplitude et son rapport de charge :
  - $\boldsymbol{\sigma_m = (\sigma_{\max} + \sigma_{\min})/2}$
  - $\boldsymbol{\sigma_a = (\sigma_{\max} - \sigma_{\min})/2}$
  - $\boldsymbol{R = \sigma_{\min}/\sigma_{\max}}$
- La courbe de Wöhler, $N$ en échelle log, a trois domaines : oligocyclique, endurance limitée, endurance illimitée.
- En endurance limitée, la loi de Basquin est une droite en log-log :
  - $\boldsymbol{\sigma_a = \sigma'_f\,(2N)^b}$
  - $\boldsymbol{N = \tfrac{1}{2}\,(\sigma_a/\sigma'_f)^{1/b}}$
- Ordres de grandeur pour un acier, éprouvette polie en flexion :
  - $\boldsymbol{\sigma'_D \approx 0{,}5\,R_m}$
  - $\boldsymbol{\sigma(10^3) \approx 0{,}9\,R_m}$
- De l'éprouvette à la pièce, Marin puis l'entaille :
  - $\boldsymbol{\sigma_D = k_a\,k_b\,k_c\,k_d\,k_e\,\sigma'_D}$
  - $\boldsymbol{K_f = 1 + q\,(K_t - 1)}$
- Coefficient de sécurité en vie illimitée :
  - $\boldsymbol{s = \sigma_D / (K_f\,\sigma_{a,\text{nom}})}$
- Image mentale : un point de la surface d'un arbre qui tourne, tiré puis poussé à chaque tour, 36 millions de fois.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Décrire un cycle | $\sigma_m$, $\sigma_a$, $R = \sigma_{\min}/\sigma_{\max}$ | Exercice 2 |
| Lire la durée d'un essai d'éprouvette | $N = \tfrac{1}{2}(\sigma_a/\sigma'_f)^{1/b}$, $t = N/f$ | Exercice 1 |
| Estimer la courbe d'un acier sans essai | $0{,}9\,R_m$ à $10^3$ cycles, $0{,}5\,R_m$ à $10^6$ cycles | Exemple travaillé |
| Trouver les paramètres de Basquin | $b = \log(\sigma_2/\sigma_1)/\log(N_2/N_1)$, $\sigma'_f = \sigma_1/(2N_1)^b$ | Les formules |
| Calculer une durée de vie | $N = \frac{1}{2}(\sigma_a/\sigma'_f)^{1/b}$ | Exemple travaillé, exercice 3 |
| Passer de l'éprouvette à la pièce | $\sigma_D = k_a k_b k_c k_d k_e\,\sigma'_D$ | Exercice 3 |
| Tenir compte d'un congé | $K_f = 1 + q(K_t - 1)$, $q = 1/(1 + a/r)$ | Exercice 6 |
| Vérifier une vie illimitée | $s = \sigma_D/(K_f\,\sigma_{a,\text{nom}}) \geq 3$ | Exercice 6 |
| Vérifier une pièce en traction alternée | $k_b = 1$, $k_c = 0{,}85$, $s = \sigma_D/\sigma_a$ | Exercice 4 |
| Calculer la vie d'une pièce entaillée | Basquin de la pièce avec $\sigma_a = K_f\,\sigma_{a,\text{nom}}$ | Exercice 5 |
| Choisir le diamètre d'un essieu tournant | $s(d) = \sigma_D(d)/(K_f(d)\,\sigma_{a,\text{nom}}(d)) \geq 3$ | Exercice 7 |

# Ressources et liens

- [YouTube — fatigue des matériaux et courbe de Wöhler, cours](https://www.youtube.com/results?search_query=fatigue+des+mat%C3%A9riaux+courbe+de+W%C3%B6hler+cours)
- [YouTube — limite d'endurance et facteurs de Marin, dimensionnement en fatigue](https://www.youtube.com/results?search_query=endurance+limit+Marin+factors+fatigue+design)
- [YouTube — loi de Basquin, courbe S-N en échelle log-log](https://www.youtube.com/results?search_query=Basquin+equation+S-N+curve+log+log)
- [Engineers Edge — limite d'endurance corrigée de Marin (facteurs de surface, de taille et de température)](https://engineersedge.com/calculators/marin_endurance_limit_15637.htm)
- [MechRef — fatigue : limite d'endurance et facteur de fiabilité](https://www.mechref.org/mf/Fatigue)
- [Altair HyperLife — estimer une courbe S-N à partir de Rm](https://help.altair.com/2023/hwdesktop/hlife/topics/fatigue/material_create_fit_curve_uts_t.htm)
- [Saarstahl — fiche de l'acier C45 (caractéristiques à l'état trempé et revenu)](https://en.saarstahl.com/app/uploads/2024/03/20160401102929-0503_C45.pdf)
- [Swiss Steel — fiche de l'acier 42CrMo4 (caractéristiques à l'état trempé et revenu)](https://swisssteel-group.com/content-media/documents/Data-Sheets/Engineering-Steel/42CrMoS4_en.pdf)
- [Master Mécanique, fiche nationale RNCP38682 (France compétences)](https://www.francecompetences.fr/recherche/rncp/38682/)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
