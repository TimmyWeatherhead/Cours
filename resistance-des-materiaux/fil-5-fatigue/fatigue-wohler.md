---
id: Timmy-RDM-FAT-FWOH-001
titre: Fatigue des métaux et courbe de Wöhler
niveau: expert
classe: BAC+4
tags: [master, BC05, fatigue, courbe de Wöhler, loi de Basquin, limite d'endurance, facteurs de Marin, Kf, arbre]
metiers: [Conception mécanique et calcul]
ordre: 2
resume: Une pièce qui subit des contraintes répétées peut rompre bien en dessous de sa limite élastique : c'est la fatigue. Ce cours apprend à lire la courbe de Wöhler d'un acier, à calculer une durée de vie, puis à passer de l'éprouvette d'essai à la pièce réelle. Il traite un banc d'essai, une biellette, deux arbres et l'essieu d'un chariot.
---

> **Fil rouge 5 (concentrations de contraintes et fatigue)** · **Vient de** : [concentrations de contraintes](concentrations-contraintes.md), [flexion et torsion des arbres](../fil-3-composees/flexion-torsion-arbres.md), [essai de traction](../fil-1-bases/contrainte-deformation-essai-traction.md) · outil mathématique : [exponentielle et logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) · **Sert à** : [diagramme de Haigh, Goodman et règle de Miner](haigh-goodman-miner.md), dimensionnement des arbres en bureau d'études

> **Programme officiel** · Master Mécanique, fiche nationale RNCP38682 (France compétences) · bloc RNCP38682BC05 « Résoudre des problèmes complexes en mobilisant les concepts fondamentaux de mécanique » (compétence « Dimensionner ou modéliser tout ou partie de systèmes mécaniques et énergétiques en mettant en place les méthodes analytiques ou numériques adaptées » : fatigue des métaux, chargement cyclique, courbe de Wöhler, loi de Basquin, limite d'endurance, facteurs correctifs, coefficient de sécurité en fatigue)

**À la fin de ce cours, vous saurez :**

- décrire un cycle de contrainte et dire s'il se lit sur une courbe de Wöhler (exercice 2) ;
- calculer une durée de vie avec la loi de Basquin (exercices 1, 3 et 5) ;
- passer de l'éprouvette à la pièce avec les facteurs de Marin et le coefficient $K_f$ (exercices 3 à 5) ;
- choisir un acier, une épaisseur ou un diamètre pour une vie illimitée (exercices 4, 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une pièce qui rompt sous une contrainte modérée

Dans le cours de [flexion et torsion des arbres](../fil-3-composees/flexion-torsion-arbres.md), l'arbre du tambour du treuil, de diamètre 45 mm, porte au point $A$ une contrainte de flexion $\sigma = 41{,}1$ MPa.

Ce cours-là le prenait en acier S235. Pour un arbre qui tourne, on choisit ici un acier de construction mécanique, le C45 trempé et revenu. Sa limite élastique vaut 370 MPa : la marge semble énorme.

Pourtant cet arbre **tourne**. À chaque tour, le point $A$ passe du bas de l'arbre, tendu, au haut, comprimé : sa contrainte va de $+41{,}1$ à $-41{,}1$ MPa. En 20 000 heures de service à 30 tr/min, il subit 36 millions de cycles.

Une contrainte répétée un très grand nombre de fois endommage le métal, même si elle reste sous $R_e$. Ce phénomène s'appelle la **fatigue** : une rupture progressive, sans déformation visible, sous des contraintes variables dans le temps.

::: facile
L'arbre du treuil tourne.
Un point de sa surface est tiré, puis poussé, à chaque tour.
36 millions de tours, c'est 36 millions d'allers-retours.
Le métal se fatigue, même si la contrainte est petite.
Il peut rompre d'un coup, sans avoir plié avant.
On appelle cela la **fatigue**.
:::

## Amorçage, propagation, rupture finale

Une rupture par fatigue se fait en trois temps, que l'on lit sur la cassure (le **faciès de rupture**) :

- **amorçage** : une microfissure naît en surface, presque toujours là où la contrainte est concentrée (congé, rainure, trou, rayure d'usinage) ;
- **propagation** : la fissure avance un peu à chaque cycle ; la zone parcourue est lisse et porte des **lignes d'arrêt**, en arcs centrés sur l'amorce ;
- **rupture finale** : la section restante devient trop petite et rompt d'un coup ; cette zone est rugueuse.

Ces trois zones sont décrites dans le [module *Fatigue* du MIT](https://web.mit.edu/course/3/3.11/www/modules/fatigue.pdf) (Massachusetts Institute of Technology), p. 1 et 2.

![1. Arbre épaulé de 45 et 55 mm, qui tourne : la fissure s'amorce en A, au pied du congé de l'épaulement, sur la surface. 2. Faciès de la section rompue, en schéma : amorçage en A, zone de propagation lisse avec des lignes d'arrêt en arcs centrés sur A, zone de rupture finale rugueuse du côté opposé](img/fat-facies.svg)

**Sur le schéma.**

- **Panneau 1.** La fissure part de $A$, au pied du congé : c'est là que l'épaulement concentre la contrainte.
- **Panneau 2.** Les arcs bleus sont les positions successives du front de fissure. La zone rouge, en haut, a cédé au dernier tour.
- **Interprétation.** Un faciès lisse avec des lignes d'arrêt signe une rupture par fatigue ; l'amorce montre l'endroit à corriger.

::: facile
La cassure commence par une toute petite fissure.
Elle naît sur la surface, souvent dans un angle de la pièce.
Elle grandit un peu à chaque tour.
Sa trace est lisse, avec des lignes comme des vagues.
À la fin, ce qui reste rompt d'un coup : c'est rugueux.
:::

## L'essai de fatigue et la courbe de Wöhler

On mesure la résistance en fatigue d'un matériau sur des **éprouvettes polies**, souvent en **flexion rotative** : l'éprouvette tourne sous un moment constant, comme l'arbre du treuil. On impose une **amplitude de contrainte** $\sigma_a$ et l'on compte le nombre de cycles $N$ jusqu'à la rupture.

On recommence à plusieurs amplitudes. Les points $(N\,;\,\sigma_a)$ forment la **courbe de Wöhler**, ou **courbe S-N** (contrainte, nombre de cycles). $N$ va de quelques cycles à des centaines de millions : on le porte en **échelle logarithmique**, où chaque graduation multiplie $N$ par 10.

![Courbe de Wöhler d'une éprouvette polie de C45, Rm = 630 MPa, en flexion rotative, N en échelle logarithmique de 1 à 10⁸ : 630 MPa à N = 1, 0,9 Rm = 567 MPa à 10³ cycles, limite d'endurance de l'éprouvette σ′D = 315 MPa à 10⁶ cycles puis palier ; domaines oligocyclique (N < 10³), d'endurance limitée (10³ à 10⁶ cycles) et d'endurance illimitée (N > 10⁶)](img/fat-wohler.svg)

La courbe a trois domaines :

- **fatigue oligocyclique** (jusqu'à environ $10^3$ cycles ; certains auteurs vont jusqu'à $10^4$) : la contrainte approche $R_m$, le métal se déforme plastiquement à chaque cycle ;
- **endurance limitée** (de $10^3$ à $10^6$ cycles) : la pièce rompt après un nombre de cycles fini, d'autant plus grand que $\sigma_a$ est faible. La **loi de Basquin** décrit ce domaine ;
- **endurance illimitée** (au-delà de $10^6$ à $10^7$ cycles) : pour les aciers, la courbe devient horizontale. Sous la **limite d'endurance** de l'éprouvette, notée $\sigma'_D$, on ne constate plus de rupture.

Ce palier existe pour les aciers. L'aluminium, lui, n'en a pas : sa courbe continue de descendre ([MIT, *Fatigue*, p. 3](https://web.mit.edu/course/3/3.11/www/modules/fatigue.pdf)).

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

> **À retenir** : une pièce chargée de façon répétée se dimensionne avec la **courbe de Wöhler** du matériau, corrigée pour la pièce réelle. La contrainte statique comparée à $R_e$ ne dit rien de sa durée de vie.

::: facile
On fait tourner des éprouvettes jusqu'à la rupture.
On note la contrainte et le nombre de tours.
On place les points : c'est la courbe de Wöhler.
Plus la contrainte est forte, plus la rupture vient vite.
Sous une certaine contrainte, l'acier supporte tous les tours : c'est $\sigma'_D$.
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

Dans le domaine d'endurance limitée, la **loi de Basquin** décrit bien la courbe de Wöhler des aciers :

$$\sigma_a = \sigma'_f\,(2N)^b$$

- $2N$ est le nombre d'**alternances** : il y en a deux par cycle ;
- $\sigma'_f$ est le **coefficient de résistance à la fatigue**, en MPa ;
- $b$ est l'**exposant de Basquin**, négatif et sans unité.

Cette loi est **empirique** : Basquin l'a tirée d'essais en 1910. On ne la démontre pas. On démontre en revanche ce qu'on en tire : une droite en échelle logarithmique, puis la durée de vie.

::: demonstration La droite de Basquin et la durée de vie

**Données.** La loi $\sigma_a = \sigma'_f\,(2N)^b$, avec $\sigma_a$ et $\sigma'_f$ positifs, $2N \geq 2$ et $b$ non nul ; deux points d'essai $(N_1\,;\,\sigma_1)$ et $(N_2\,;\,\sigma_2)$.

**On cherche.** L'exposant $b$, puis la durée de vie $N$ sous une amplitude $\sigma_a$.

**Raisonnement.** Démonstration directe : on applique le logarithme décimal à la loi, on lit la pente de la droite obtenue, puis on isole $N$.

:::: calcul La loi de Basquin en échelle log-log
- [4] $\sigma_a$, $\sigma'_f$ et $2N$ sont strictement positifs : leurs logarithmes existent.
- [3] On applique le logarithme décimal aux deux membres :

  $$\log \sigma_a = \log\left(\sigma'_f\,(2N)^b\right)$$

- [3] Le logarithme d'un produit est la somme des logarithmes, et $\log(X^b) = b \log X$ pour $X > 0$ :

  $$\log \sigma_a = \log \sigma'_f + b \log(2N)$$

- [4] En coordonnées $(\log 2N\,;\,\log \sigma_a)$, c'est une droite de pente $b$ et d'ordonnée à l'origine $\log \sigma'_f$.
- [3] On écrit la pente avec les deux points d'essai. Les facteurs 2 se simplifient, car $\log(2N_2) - \log(2N_1) = \log(N_2/N_1)$ :

  $$b = \frac{\log(\sigma_2/\sigma_1)}{\log(N_2/N_1)}$$

- [3] On isole $\log(2N)$ : on retranche $\log \sigma'_f$, puis on divise par $b$, non nul :

  $$\log(2N) = \frac{\log(\sigma_a/\sigma'_f)}{b}$$

- [4] La fonction $x \mapsto 10^x$ est la réciproque de $\log$. On l'applique aux deux membres, avec $10^{(\log X)/b} = X^{1/b}$, puis on divise par 2.
- [1] Résultat :

  $$N = \frac{1}{2}\left(\frac{\sigma_a}{\sigma'_f}\right)^{1/b}$$

::::

**Conclusion.** Deux essais suffisent à fixer $b$ et $\sigma'_f$. On en tire $N$, en cycles, pour toute amplitude du domaine d'endurance limitée. Comme $1/b$ est négatif, $N$ diminue quand $\sigma_a$ augmente.

**Source.** [NJIT (New Jersey Institute of Technology), *Design for Cyclic Loading*, p. 1 et 2](https://web.njit.edu/~sengupta/met%20301/cyclic_loading%20finite.pdf) : même passage au logarithme, mêmes deux points. La forme en $2N$ est celle du [MIT, *Defect-Free Fatigue*, p. 19 à 21](https://ocw.mit.edu/courses/2-002-mechanics-and-materials-ii-spring-2004/db45866e2fc0cf164d96828936748e8f_lec21_notes.pdf).

:::

![Loi de Basquin en coordonnées log-log, éprouvette polie de C45 : en abscisse le nombre d'alternances, deux par cycle ; droite exacte par (2·10³ alternances ; 567 MPa) et (2·10⁶ alternances ; 315 MPa), pente b = −0,0851 ; prolongée jusqu'à une alternance, elle coupe l'axe en σ'f ≈ 1 083 MPa ; triangle de pente : 3 décades en abscisse et Δlog σa = −0,255](img/fat-basquin.svg)

**Ce que cela représente.**

- **Données.** Éprouvette polie de C45 : 567 MPa à $N_1 = 10^3$ cycles, 315 MPa à $N_2 = 10^6$ cycles (exemple travaillé).
- **Méthode.** $b = \log(315/567)/\log(10^6/10^3) = -0{,}2553/3$.
- **Résultat.** $b \approx -0{,}0851$ et $\sigma'_f = 567/(2 \cdot 10^3)^{b} \approx 1\,083$ MPa.
- **Interprétation.** Sur le graphe log-log, $\sigma'_f$ est l'ordonnée de la droite prolongée jusqu'à $2N = 1$. C'est un paramètre d'ajustement, pas une contrainte mesurée.

## La limite d'endurance des aciers

L'essai de fatigue est long : $10^7$ cycles à 50 Hz demandent plus de deux jours par éprouvette.

Pour un avant-projet, on estime la limite d'endurance de l'éprouvette polie, en flexion rotative, à partir de $R_m$. C'est une règle **empirique**, valable jusqu'à $R_m = 1\,400$ MPa ([Indian Institute of Technology Madras, p. 8 à 10](https://archive.nptel.ac.in/content/storage2/courses/112106137/pdf/1_4.pdf)) :

$$\sigma'_D \approx 0{,}5\,R_m$$

Le début du domaine d'endurance limitée s'estime de même : environ $0{,}9\,R_m$ à $10^3$ cycles en flexion ([Iowa State University, *Factors that effect fatigue strength*, p. 2](https://www.engineering.iastate.edu/~gkstarns/me325/fatigue_2.pdf)). Ces deux points suffisent à tracer la droite de Basquin.

**Ce que cela représente.**

- **Données.** C45 trempé et revenu, barre de 40 à 100 mm : $R_m = 630$ à 780 MPa, $R_{p0,2} \geq 370$ MPa ([fiche Saarstahl](https://en.saarstahl.com/app/uploads/2024/03/20160401102929-0503_C45.pdf)). On prend le minimum.
- **Méthode.** $\sigma'_D = 0{,}5 \times 630$ et $0{,}9\,R_m = 0{,}9 \times 630$.
- **Résultat.** $\sigma'_D \approx 315$ MPa à $10^6$ cycles et 567 MPa à $10^3$ cycles.
- **Interprétation.** C'est un ordre de grandeur, à $\pm 20$ % près : les essais donnent de $0{,}4\,R_m$ à $0{,}6\,R_m$. Un essai le remplace dès que la pièce est critique.

## Les facteurs correctifs de Marin

La pièce n'est pas l'éprouvette : sa surface est usinée et non polie, son diamètre est plus grand, on lui demande une fiabilité meilleure que 50 %. L'ingénieur Joseph Marin multiplie donc $\sigma'_D$ par des facteurs, le plus souvent inférieurs à 1. Il obtient la **limite d'endurance de la pièce** :

$$\sigma_D = k_a\,k_b\,k_c\,k_d\,k_e\,\sigma'_D$$

Ces facteurs sont **empiriques**, tirés d'essais. Les valeurs ci-dessous sont celles du manuel de Shigley ($R_m$ en MPa, $d$ en mm) :

| Facteur | Effet | Valeur |
|---|---|---|
| $k_a$ | état de surface | $k_a = a\,R_m^{\,b}$ : les coefficients $a$ et $b$ sont dans le tableau suivant |
| $k_b$ | taille, arbre en flexion rotative ou torsion | $k_b = 1{,}24\,d^{-0{,}107}$ pour $2{,}79 \leq d \leq 51$ mm ; $k_b = 1{,}51\,d^{-0{,}157}$ pour $51 < d \leq 254$ mm ; $k_b = 1$ en traction |
| $k_c$ | type de charge | 1 en flexion ; 0,85 en traction ; 0,59 en torsion |
| $k_d$ | température | 1 de 20 à 250 °C environ ; 0,975 à 300 °C ; 0,84 à 450 °C |
| $k_e$ | fiabilité | 1 (50 %) ; 0,897 (90 %) ; 0,868 (95 %) ; 0,814 (99 %) ; 0,753 (99,9 %) |

| État de surface | $a$ | $b$ |
|---|---|---|
| rectifié | 1,58 | $-0{,}085$ |
| usiné ou étiré à froid | 4,51 | $-0{,}265$ |
| laminé à chaud | 57,7 | $-0{,}718$ |
| brut de forge | 272 | $-0{,}995$ |

On retrouve la surface et la taille dans le cours de l'[Indian Institute of Technology Madras](https://archive.nptel.ac.in/content/storage2/courses/112106137/pdf/1_4.pdf) (p. 2 à 5), la température et la fiabilité dans celui de l'[université d'Anbar](https://www.uoanbar.edu.iq/eStoreImages/Bank/3249.pdf) (p. 11 à 13).

Le facteur de charge varie selon les auteurs. En traction, l'université d'Iowa prend 0,70 et Madras 0,923, contre 0,85 ici. C'est une raison de plus de garder une marge.

![Facteurs de Marin, arbre usiné de C45 (Rm = 630 MPa), d = 45 mm, flexion rotative, 20 °C, fiabilité 99 % : σ'D = 315 MPa ; × ka = 0,817 : 257,4 MPa ; × kb = 0,825 : 212,4 MPa ; × kc kd = 1 : 212,4 MPa ; × ke = 0,814 : σD = 172,9 MPa](img/fat-marin.svg)

**Ce que cela représente.**

- **Données.** Arbre usiné de C45, $R_m = 630$ MPa, $d = 45$ mm, flexion, 20 °C, fiabilité 99 %.
- **Méthode.** $k_a = 4{,}51 \times 630^{-0{,}265} \approx 0{,}817$ ; $k_b = 1{,}24 \times 45^{-0{,}107} \approx 0{,}825$ ; $\sigma_D = 0{,}817 \times 0{,}825 \times 0{,}814 \times 315$, avec les facteurs non arrondis.
- **Résultat.** $\sigma_D \approx 172{,}9$ MPa, soit 55 % de $\sigma'_D$.
- **Interprétation.** La pièce perd presque la moitié de l'endurance de l'éprouvette, avant même de compter son entaille.

## L'entaille : le coefficient Kf

Le cours des [concentrations de contraintes](concentrations-contraintes.md) donne le coefficient théorique $K_t$ d'un épaulement, et le **coefficient effectif en fatigue** $K_f$, plus petit. Le métal est moins sensible à une entaille très aiguë que ne le prévoit un modèle élastique :

$$K_f = 1 + q\,(K_t - 1)$$

La **sensibilité à l'entaille** $q$, entre 0 et 1, se calcule par la [formule empirique de Peterson](https://fcp.mechse.illinois.edu/files/2014/07/1-Notches.pdf), avec le rayon d'entaille $r$ et une longueur $a$ propre à l'acier :

$$q = \frac{1}{1 + a/r} \qquad a = 0{,}025 \left(\frac{2\,070}{R_m}\right)^{1{,}8} \text{ mm}$$

En fatigue, on applique $K_f$ à l'amplitude nominale : $\sigma_a = K_f\,\sigma_{a,\text{nom}}$.

**Ce que cela représente.**

- **Données.** Épaulement de l'arbre du treuil, 55/45 mm, congé $r = 3$ mm : $K_t \approx 1{,}84$ en flexion ; C45, $R_m = 630$ MPa.
- **Méthode.** $a = 0{,}025 \times (2\,070/630)^{1{,}8} \approx 0{,}213$ mm ; $q = 1/(1 + 0{,}213/3) \approx 0{,}934$ ; $K_f = 1 + 0{,}934 \times 0{,}84$.
- **Résultat.** $K_f \approx 1{,}78$.
- **Interprétation.** $q$ est proche de 1 : pour un acier mi-dur et un congé de 3 mm, presque toute la concentration de contrainte compte en fatigue.

## Le coefficient de sécurité en fatigue

Pour une durée de vie illimitée, on compare l'amplitude réelle au pied de l'entaille à la limite d'endurance de la pièce. Le **coefficient de sécurité en fatigue** est, par définition, leur rapport :

$$s = \frac{\sigma_D}{K_f\,\sigma_{a,\text{nom}}}$$

Pour une durée de vie finie $N$, on remplace $\sigma_D$ par la résistance à $N$ cycles lue sur la courbe de Wöhler de la pièce. Ce cours garde un choix pédagogique pour un appareil de levage : $s \geq 3$. Un vrai projet suit la norme de l'appareil.

**Ce que cela représente.**

- **Données.** Arbre du treuil en C45 : $\sigma_D \approx 172{,}9$ MPa, $K_f \approx 1{,}784$, $\sigma_{a,\text{nom}} \approx 41{,}12$ MPa (exercice 6).
- **Méthode.** $s = 172{,}9/(1{,}784 \times 41{,}12)$.
- **Résultat.** $s \approx 2{,}36$.
- **Interprétation.** En statique, le même arbre avait $R_e/\sigma = 370/41{,}1 \approx 9$ : la fatigue divise la marge par presque 4.

## Les conventions de calcul en fatigue

Le cours [Haigh, Goodman et Miner](haigh-goodman-miner.md) reprend les conventions suivantes :

- **Deux limites d'endurance.** $\sigma'_D \approx 0{,}5\,R_m$ est celle de l'éprouvette polie, à 50 % de fiabilité ; $\sigma_D$ est celle de la pièce, après les facteurs de Marin.
- **Facteurs de Marin.** Valeurs de Shigley, $R_m$ en MPa et $d$ en mm ; arbre usiné, 20 °C, flexion : $k_c = k_d = 1$.
- **Fiabilité.** 99 % dans les deux cours, d'où $k_e = 0{,}814$.
- **Entaille.** Épaulement 55/45 mm, congé $r = 3$ mm, $K_t \approx 1{,}84$ en flexion (cours des [concentrations de contraintes](concentrations-contraintes.md), exercice 6).
- **Sensibilité.** $q$ par la formule de Peterson ; $K_f$ multiplie l'amplitude nominale, et l'on garde $\sigma_D$ sans entaille.
- **Sécurité.** $s \geq 3$ (appareil de levage) ; $N = 3{,}6 \cdot 10^7$ cycles (30 tr/min, 20 000 h).

Le facteur $k_e$ se démontre à partir d'une hypothèse de Shigley : la limite d'endurance suit une loi normale, d'écart type égal à 8 % de sa moyenne. On note $c$ ce rapport.

::: demonstration Le facteur de fiabilité

**Données.** La limite d'endurance d'une éprouvette suit une loi normale de moyenne $\mu$ et d'écart type $c\,\mu$ ; une fiabilité demandée $p$.

**On cherche.** Le facteur $k_e$ tel que la limite $k_e\,\mu$ soit dépassée avec la probabilité $p$.

**Raisonnement.** Démonstration directe : on centre et on réduit la loi normale, puis on isole $k_e$.

:::: calcul Isoler le facteur de fiabilité
- [3] On note $\Sigma$ la limite d'endurance d'une éprouvette prise au hasard. Sa variable centrée réduite suit la loi normale de moyenne 0 et d'écart type 1 :

  $$Z = \frac{\Sigma - \mu}{c\,\mu}$$

- [4] On veut $P(\Sigma \geq k_e\,\mu) = p$. On retranche $\mu$, puis on divise par $c\,\mu$, positif. La condition devient $P(Z \geq (k_e - 1)/c) = p$.
- [4] Soit $z_p$ le nombre tel que $P(Z \leq z_p) = p$. La loi est symétrique autour de 0, donc $P(Z \geq -z_p) = p$.
- [3] On identifie les deux conditions :

  $$\frac{k_e - 1}{c} = -z_p$$

- [1] Résultat :

  $$k_e = 1 - c\,z_p$$

::::

**Conclusion.** $k_e$ n'a pas d'unité et diminue quand la fiabilité demandée augmente. À 50 %, $z_p$ est nul et $k_e$ vaut 1 : la limite de l'éprouvette est bien une valeur moyenne.

**Source.** [Iowa State University, *Factors that effect fatigue strength*, « Reliability », p. 3](https://www.engineering.iastate.edu/~gkstarns/me325/fatigue_2.pdf) : valeurs du facteur, dont 0,814 à 99 %.

:::

À 99 %, la table de la loi normale donne $z_p \approx 2{,}326$. Avec $c = 0{,}08$, on trouve $k_e \approx 1 - 0{,}186 = 0{,}814$. L'écart type de 8 % est celui du tableau 3-3 de l'[université d'Anbar](https://www.uoanbar.edu.iq/eStoreImages/Bank/3249.pdf).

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
- le cours de mathématiques sur l'[exponentielle et le logarithme](../../mathematiques/fil-1-linearite/exponentielle-logarithme.md) justifie le passage en échelle log.

Il prépare le cours sur le [diagramme de Haigh, Goodman et la règle de Miner](haigh-goodman-miner.md) :

- la torsion de l'arbre du treuil est presque constante : elle ajoute une contrainte moyenne, que la courbe de Wöhler tracée à $\sigma_m = 0$ ne traite pas ;
- le palan ne soulève pas toujours 500 kg : la règle de Miner additionne les dommages de charges différentes, chacun lu sur la courbe de Wöhler.

# Exemple travaillé

**On veut la courbe de Wöhler d'une éprouvette polie de C45 trempé et revenu ($R_m = 630$ MPa), en flexion rotative, sans faire d'essai. Combien de cycles supporte-t-elle sous une amplitude de 400 MPa ? Et sous 300 MPa ?**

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

- [3] Pour calculer la puissance, on passe par le logarithme :

  $$\log(2N) = \frac{\log(\sigma_a/\sigma'_f)}{b}$$

- [4] $\sigma_a < \sigma'_f$, donc le logarithme du rapport est négatif. $b$ l'est aussi : $\log(2N)$ est positif, comme attendu.
- [2] $400/1\,083 \approx 0{,}3695$, dont le logarithme vaut $-0{,}4324$. On divise par $-0{,}0851$, avec toutes les décimales : $\log(2N) \approx 5{,}082$.
- [2] $2N = 10^{5{,}082} \approx 1{,}207 \cdot 10^5$ alternances, soit la moitié en cycles.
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
- **Interprétation.** Une baisse de 25 % de l'amplitude, de 400 à 300 MPa, fait passer de 60 000 cycles environ à une vie illimitée.

**Étape 6, interpréter.** Ces valeurs valent pour une éprouvette polie de petit diamètre. Pour une pièce réelle, il faut appliquer les facteurs de Marin et le coefficient $K_f$ : c'est l'objet des exercices 3 à 7.

# Pièges classiques

> **Piège classique** : vérifier une pièce qui tourne avec $R_e$ seule. **Copie fautive :** « exercice 6 : $370/41{,}1 \approx 9$, l'arbre en C45 est largement admis ». **Diagnostic :** ce calcul vaut pour une charge appliquée une seule fois. **Correction :** en fatigue, avec l'usinage, la taille, la fiabilité et le congé, $s \approx 2{,}36$.

> **Piège n°2** : prendre la limite de l'éprouvette pour celle de la pièce. **Copie fautive :** « exercice 3 : $250 < 315$ MPa, la vie de l'arbre est illimitée ». **Diagnostic :** 315 MPa concerne une petite éprouvette polie, à 50 % de fiabilité. **Correction :** les facteurs de Marin donnent 172,9 MPa ; l'arbre rompt après 65 h environ.

> **Piège n°3** : confondre cycles et alternances. **Copie fautive :** « exercice 1 : $(400/1\,083)^{1/b} \approx 121\,000$ cycles ». **Diagnostic :** la loi de Basquin est écrite avec $2N$ ; ce nombre compte les alternances. **Correction :** on divise par 2, soit 60 500 cycles environ, puis on reporte $N$ dans la loi pour contrôler.

> **Piège n°4** : oublier l'entaille. **Copie fautive :** « exercice 5 : $110 < 180{,}6$ MPa, la vie est illimitée ». **Diagnostic :** 110 MPa est l'amplitude nominale, pas celle du pied du congé. **Correction :** $K_f\,\sigma_{a,\text{nom}} \approx 200{,}7$ MPa dépasse 180,6 MPa ; l'arbre rompt après 88 h environ.

> **Piège n°5** : garder les facteurs de la flexion pour une pièce tendue. **Copie fautive :** « exercice 4 : $k_c = 1$, donc $\sigma_D \approx 133$ MPa ». **Diagnostic :** en traction, toute la section subit la contrainte maximale. **Correction :** $k_b = 1$ et $k_c = 0{,}85$, d'où $\sigma_D \approx 113{,}2$ MPa.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — L'éprouvette de C45 au banc de flexion rotative

**Difficulté : 1/5**

**Énoncé.** Au laboratoire, une éprouvette polie de C45 tourne sur un banc de flexion rotative. La fréquence est $f = 50$ Hz, soit 50 cycles par seconde. Sa loi de Basquin est celle de l'exemple travaillé : $\sigma'_f \approx 1\,083$ MPa et $b \approx -0{,}0851$ ; sa limite d'endurance vaut $\sigma'_D \approx 315$ MPa.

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
- [3] Loi de Basquin inversée, puis durée de l'essai à la fréquence $f$ :

  $$N = \frac{1}{2}\left(\frac{\sigma_a}{\sigma'_f}\right)^{1/b} \qquad t = \frac{N}{f}$$

- [4] Cette loi ne sert que si $\sigma_a$ dépasse $\sigma'_D$. C'est le cas à 400 MPa. À 300 MPa, on est sous 315 MPa : la vie est illimitée.
- [3] On calcule la puissance par le logarithme :

  $$\log(2N) = \frac{\log(\sigma_a/\sigma'_f)}{b}$$

- [2] $400/1\,083 \approx 0{,}3693$, donc $\log(2N) \approx -0{,}4326/(-0{,}0851) \approx 5{,}083$.
- [2] $2N \approx 1{,}211 \cdot 10^5$ alternances, donc $N \approx 60\,538$ cycles.
- [2] $t = 60\,538/50 \approx 1\,211$ s, soit $1\,211/60 \approx 20{,}2$ min.
- [1] Résultat :

  $$N \approx 6{,}05 \cdot 10^4 \text{ cycles} \qquad t \approx 20 \text{ min}$$

::::

**Conclusion.** Sous 400 MPa, l'éprouvette rompt après environ $6{,}05 \cdot 10^4$ cycles, en 20 minutes de banc. À 300 MPa, sous la limite d'endurance de 315 MPa, elle ne rompt pas.

L'exemple travaillé donnait $6{,}04 \cdot 10^4$ cycles : l'écart vient des paramètres arrondis de l'énoncé.

:::

```python run
import math

SIGMA_F = 1083.0        # MPa, Basquin coefficient of polished C45
EXPONENT = -0.0851      # Basquin exponent
ENDURANCE = 315.0       # MPa, endurance limit of the specimen
FREQUENCY = 50.0        # Hz, cycles per second
AMPLITUDES = (400.0, 300.0)   # MPa
SECONDS_PER_MINUTE = 60


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


for amplitude in AMPLITUDES:
    if amplitude <= ENDURANCE:
        print(f"{fr(amplitude, 0)} MPa : sous la limite d'endurance,"
              " pas de rupture")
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
- **Interprétation.** Une baisse de 25 % de l'amplitude fait passer de 20 minutes de vie à une vie illimitée. En fatigue, la durée de vie est très sensible à la contrainte.

## Exercice 2 — Les paramètres de trois chargements

**Difficulté : 2/5**

**Énoncé.** Pour chaque pièce, la contrainte au point le plus sollicité varie de façon sinusoïdale entre deux valeurs :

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
- [3] Sur une période, le sinus prend toutes les valeurs de $-1$ à $1$. Comme $\sigma_a > 0$ :

  $$\sigma_{\max} = \sigma_m + \sigma_a \qquad \sigma_{\min} = \sigma_m - \sigma_a$$

- [4] La demi-somme de ces deux égalités élimine $\sigma_a$. Leur demi-différence élimine $\sigma_m$.
- [3] On obtient les trois paramètres :

  $$\sigma_m = \frac{\sigma_{\max} + \sigma_{\min}}{2} \qquad \sigma_a = \frac{\sigma_{\max} - \sigma_{\min}}{2} \qquad R = \frac{\sigma_{\min}}{\sigma_{\max}}$$

- [2] Arbre : $\sigma_m = (41{,}1 - 41{,}1)/2 = 0$ MPa, $\sigma_a = 82{,}2/2 = 41{,}1$ MPa et $R = -1$.
- [2] Crochet : $\sigma_m = 120/2 = 60$ MPa, $\sigma_a = 120/2 = 60$ MPa et $R = 0$.
- [2] Vis : $\sigma_m = 440/2 = 220$ MPa, $\sigma_a = 40/2 = 20$ MPa et $R = 200/240 \approx 0{,}83$.
- [1] Résultat :

  $$R_{\text{arbre}} = -1 \qquad R_{\text{crochet}} = 0 \qquad R_{\text{vis}} \approx 0{,}83$$

::::

**Conclusion.** Arbre : $\sigma_m = 0$ MPa, $\sigma_a = 41{,}1$ MPa, $R = -1$ (alternée symétrique). Crochet : $\sigma_m = \sigma_a = 60$ MPa, $R = 0$ (répétée). Vis : $\sigma_m = 220$ MPa, $\sigma_a = 20$ MPa, $R \approx 0{,}83$ (ondulée). Seul l'arbre se lit directement sur la courbe de Wöhler.

:::

```python run
CYCLES = {                       # MPa: (sigma_min, sigma_max)
    "arbre": (-41.1, 41.1),
    "crochet": (0.0, 120.0),
    "vis": (200.0, 240.0),
}


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


for name, (s_min, s_max) in CYCLES.items():
    s_mean = (s_max + s_min) / 2
    s_amp = (s_max - s_min) / 2
    ratio = s_min / s_max
    print(f"{name} : σm = {fr(s_mean)} MPa,"
          f" σa = {fr(s_amp)} MPa, R = {fr(ratio, 2)}")
```

![Exercice 2 : trois chargements cycliques, graphes exacts de σ(t) sur deux périodes. 1. Point A de l'arbre tournant : de −41,1 à 41,1 MPa, σm = 0, R = −1. 2. Crochet : de 0 à 120 MPa, σm = 60 MPa, R = 0. 3. Vis serrée : de 200 à 240 MPa, σm = 220 MPa, R ≈ 0,83](img/fat-graphe-ex1.svg)

**Sur le graphe.**

- **Panneau 1.** La sinusoïde bleue est centrée sur 0 : $\sigma_m = 0$, les pics à $\pm 41{,}1$ MPa.
- **Panneau 2.** La verte touche 0 en bas et 120 MPa en haut : centrée sur 60 MPa.
- **Panneau 3.** La violette oscille peu, entre 200 et 240 MPa, autour de 220 MPa.
- **Interprétation.** La vis a la plus petite amplitude, mais la plus grande contrainte moyenne : seule la vérification de Haigh dira si elle est admise.

## Exercice 3 — L'arbre usiné en surcharge

**Difficulté : 3/5**

**Énoncé.** Un arbre de 45 mm en C45 ($R_m = 630$ MPa), usiné, sans entaille, tourne en flexion à 20 °C. On veut une fiabilité de 99 %.

1. Calculer sa limite d'endurance $\sigma_D$ avec les facteurs de Marin.
2. Construire sa loi de Basquin entre $0{,}9\,R_m$ à $10^3$ cycles et $\sigma_D$ à $10^6$ cycles.
3. Une erreur de montage porte l'amplitude à 250 MPa. Combien de cycles l'arbre supporte-t-il, et combien d'heures à 30 tr/min ?

**Solution**

1. **Marin.** $k_a \approx 0{,}817$, $k_b \approx 0{,}825$, $k_c = k_d = 1$, $k_e = 0{,}814$ : $\sigma_D \approx 172{,}9$ MPa.
2. **Basquin.** $b \approx -0{,}172$ et $\sigma'_f \approx 2\,095$ MPa.
3. **Durée de vie.** $N \approx 1{,}17 \cdot 10^5$ cycles, soit environ 65 h de rotation.

::: demonstration

**Données.** $R_m = 630$ MPa ; $d = 45$ mm ; surface usinée ; flexion ; 20 °C ; fiabilité 99 % ; $\sigma_a = 250$ MPa ; 30 tr/min.

**On cherche.** $\sigma_D$, les paramètres $b$ et $\sigma'_f$, puis $N$ et la durée en heures.

**Raisonnement.** Démonstration directe : on corrige $\sigma'_D$ par Marin, on fait passer la droite de Basquin par deux points, puis on inverse la loi.

:::: calcul Limite d'endurance et durée de vie de l'arbre usiné
- [3] Limite d'endurance de la pièce, avec $k_c = k_d = 1$ (flexion, 20 °C) :

  $$\sigma_D = k_a\,k_b\,k_e \times 0{,}5\,R_m \qquad k_a = 4{,}51\,R_m^{-0{,}265} \qquad k_b = 1{,}24\,d^{-0{,}107}$$

- [4] La formule de $k_b$ convient : 45 mm est entre 2,79 et 51 mm.
- [3] Droite de Basquin de $\sigma_1 = 0{,}9\,R_m$ à $N_1 = 10^3$ cycles jusqu'à $\sigma_D$ à $N_2 = 10^6$ cycles :

  $$b = \frac{\log(\sigma_D/\sigma_1)}{\log(N_2/N_1)} \qquad \sigma'_f = \frac{\sigma_1}{(2N_1)^b}$$

- [3] Durée de vie sous $\sigma_a$, puis durée en heures à $n$ tours par heure :

  $$N = \frac{1}{2}\left(\frac{\sigma_a}{\sigma'_f}\right)^{1/b} \qquad t = \frac{N}{n}$$

- [2] $k_a \approx 0{,}817$ et $k_b \approx 0{,}825$, donc $\sigma_D \approx 0{,}817 \times 0{,}825 \times 0{,}814 \times 315 \approx 172{,}9$ MPa (facteurs non arrondis).
- [2] $\sigma_1 = 567$ MPa et $b \approx \log(172{,}9/567)/3 \approx -0{,}1719$. Puis $\sigma'_f \approx 567 \times 2\,000^{0{,}1719} \approx 2\,095$ MPa.
- [4] 250 MPa est entre 172,9 et 567 MPa : on est bien en endurance limitée.
- [2] $N \approx 1{,}17 \cdot 10^5$ cycles. À $30 \times 60 = 1\,800$ tours par heure, $t \approx 65$ h.
- [1] Résultat :

  $$\sigma_D \approx 172{,}9 \text{ MPa} \qquad N \approx 1{,}17 \cdot 10^5 \text{ cycles} \qquad t \approx 65 \text{ h}$$

::::

**Conclusion.** $\sigma_D \approx 172{,}9$ MPa ; $b \approx -0{,}172$ et $\sigma'_f \approx 2\,095$ MPa ; sous 250 MPa, l'arbre rompt après environ $1{,}17 \cdot 10^5$ cycles, soit 65 h de rotation.

:::

```python run
import math

RM = 630.0                  # MPa, C45 +QT
DIAMETER = 45.0             # mm
SURFACE_A, SURFACE_B = 4.51, -0.265   # Marin, machined surface
SIZE_A, SIZE_B = 1.24, -0.107         # Marin, size (2.79 to 51 mm)
K_C, K_D, K_E = 1.0, 1.0, 0.814       # bending, 20 °C, 99 % reliability
ENDURANCE_RATIO = 0.5       # σ'D = 0.5 Rm
LOW_CYCLE_RATIO = 0.9       # 0.9 Rm at 10^3 cycles
N_1, N_2 = 1e3, 1e6         # cycles, the two Basquin points
AMPLITUDE = 250.0           # MPa
SPEED = 30.0                # rev/min
MINUTES_PER_HOUR = 60


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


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
print(f"ka = {fr(k_a, 3)}, kb = {fr(k_b, 3)}, σD = {fr(sigma_d)} MPa")
print(f"b = {fr(b, 4)}, σ'f = {fr(sigma_f, 0)} MPa")
print(f"N = {fr(cycles / 1e5, 2)}·10^5 cycles, soit {fr(hours, 0)} h")
```

![Exercice 3 : courbes de Wöhler exactes, N en échelle logarithmique de 10² à 10⁸. Bleu : éprouvette polie de C45, σ′D = 315 MPa. Orange : arbre usiné de 45 mm, fiabilité 99 %, de 567 MPa à 10³ cycles à σD = 172,9 MPa à 10⁶ cycles. À σa = 250 MPa, l'arbre tient N ≈ 1,17·10⁵ cycles ; l'éprouvette a une vie illimitée](img/fat-graphe-ex2.svg)

**Sur le graphe.**

- **Courbe bleue.** L'éprouvette polie : palier à 315 MPa, au-dessus de 250 MPa.
- **Courbe orange.** L'arbre usiné part du même point, 567 MPa à $10^3$ cycles, mais descend jusqu'à 172,9 MPa.
- **Point rouge.** À 250 MPa, la courbe orange donne $N \approx 1{,}17 \cdot 10^5$ cycles.
- **Interprétation.** L'éprouvette supporte cette amplitude sans limite de durée, mais l'arbre rompt en 65 h : les facteurs de Marin changent la décision.

## Exercice 4 — La biellette en traction alternée

**Difficulté : 3/5**

**Énoncé.** La biellette d'un mécanisme de pompe est un plat d'acier S355 laminé à chaud, de largeur 30 mm et d'épaisseur $t$ à choisir. Sa surface reste brute de laminage. La norme française (NF) et européenne (EN) NF EN 10025-2 garantit $R_m \geq 470$ MPa de 3 à 100 mm d'épaisseur ; on prend ce minimum.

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
- [3] Limite d'endurance du corps, avec $k_b = k_d = 1$ (traction, 20 °C) :

  $$\sigma_D = k_a\,k_c\,k_e \times 0{,}5\,R_m \qquad k_a = 57{,}7\,R_m^{-0{,}718}$$

- [3] Amplitude de contrainte et coefficient de sécurité, pour une section de largeur $\ell$ et d'épaisseur $t$ :

  $$\sigma_a = \frac{F_a}{\ell\,t} \qquad s = \frac{\sigma_D}{\sigma_a} = \frac{\sigma_D\,\ell\,t}{F_a}$$

- [4] L'effort va de $-F_a$ à $+F_a$ : la contrainte moyenne est nulle, la courbe de Wöhler s'applique.
- [3] On isole $t$ dans la condition $s \geq s_0$ ; $\sigma_D$ et $\ell$ sont positifs :

  $$t \geq \frac{s_0\,F_a}{\sigma_D\,\ell}$$

- [2] $k_a \approx 0{,}696$, donc $\sigma_D \approx 0{,}696 \times 0{,}85 \times 0{,}814 \times 235 \approx 113{,}2$ MPa.
- [2] Pour 10 mm : $\sigma_a = 25\,000/300 \approx 83{,}3$ MPa et $s \approx 1{,}36$.
- [2] Avec $s_0 = 2$ : $t \geq 2 \times 25\,000/(113{,}2 \times 30) \approx 14{,}7$ mm. La série donne 15 mm.
- [2] Vérification : $\sigma_a = 25\,000/450 \approx 55{,}6$ MPa et $s \approx 2{,}04$.
- [1] Résultat :

  $$\sigma_D \approx 113{,}2 \text{ MPa} \qquad t = 15 \text{ mm} \qquad s \approx 2{,}04$$

::::

**Conclusion.** La surface brute de laminage, la traction et la fiabilité réduisent la limite d'endurance à 113,2 MPa, moins de la moitié de $\sigma'_D$. Le plat de 10 mm ne donne que $s \approx 1{,}36$ ; il faut un plat de 15 mm, avec $s \approx 2{,}04$.

La marge est mince : avec le facteur $k_c = 0{,}70$ de l'université d'Iowa, $s$ tomberait à 1,68. On choisirait alors le plat de 20 mm, avec $s \approx 2{,}24$.

:::

```python run
RM = 470.0                  # MPa, S355, minimum of NF EN 10025-2
SURFACE_A, SURFACE_B = 57.7, -0.718    # Marin, hot rolled
K_B, K_C, K_D, K_E = 1.0, 0.85, 1.0, 0.814   # axial load, 20 °C, 99 %
ENDURANCE_RATIO = 0.5       # σ'D = 0.5 Rm
FORCE_AMPLITUDE = 25000.0   # N
WIDTH = 30.0                # mm
THICKNESSES = (10, 12, 15, 20)   # mm, available series
SAFETY = 2.0


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


k_a = SURFACE_A * RM ** SURFACE_B
sigma_d = k_a * K_B * K_C * K_D * K_E * ENDURANCE_RATIO * RM
print(f"ka = {fr(k_a, 3)}, σD = {fr(sigma_d)} MPa")
min_area = SAFETY * FORCE_AMPLITUDE / sigma_d
print(f"section mini = {fr(min_area, 0)} mm²,"
      f" t mini = {fr(min_area / WIDTH)} mm")
for thickness in THICKNESSES:
    sigma_a = FORCE_AMPLITUDE / (WIDTH * thickness)
    safety = sigma_d / sigma_a
    verdict = "admis" if safety >= SAFETY else "refusé"
    print(f"t = {thickness} mm : σa = {fr(sigma_a)} MPa,"
          f" s = {fr(safety, 2)} ({verdict})")
```

![Exercice 4 : graphe exact du coefficient de sécurité en fatigue s = σD × 30 t / 25 000 de la biellette en S355 laminé à chaud (σD ≈ 113,2 MPa) en fonction de l'épaisseur t de 8 à 20 mm ; tirets rouges : s = 2 ; points : t = 10 mm, s ≈ 1,36 ; t = 12 mm, s ≈ 1,63 ; t = 15 mm, s ≈ 2,04 (choix) ; épaisseur minimale 14,7 mm](img/fat-biellette.svg)

**Sur le graphe.**

- **Droite bleue.** Le coefficient $s$ est proportionnel à l'épaisseur, car l'amplitude de contrainte varie comme $1/t$.
- **Tirets rouges.** Le seuil $s = 2$, coupé par la droite à $t = 14{,}7$ mm.
- **Points.** 10 et 12 mm restent sous le seuil ; 15 mm le dépasse, avec $s \approx 2{,}04$.
- **Interprétation.** Le plat de 15 mm est le premier de la série qui est admis. En statique, le plat de 10 mm aurait eu une marge de 4,3 sur $R_e = 355$ MPa.

## Exercice 5 — L'arbre de convoyeur entaillé en surcharge

**Difficulté : 4/5**

**Énoncé.** Un arbre de convoyeur en C45 ($R_m = 630$ MPa), usiné, a un diamètre $d = 30$ mm au pied d'un épaulement. Le congé a un rayon $r = 1$ mm et l'on a lu $K_t = 2{,}0$ en flexion sur un abaque de [concentration de contraintes](concentrations-contraintes.md). L'arbre tourne à 100 tr/min sous un moment fixe, à 20 °C, avec une fiabilité demandée de 99 %.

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

**Raisonnement.** Démonstration directe : on corrige $\sigma'_D$ par Marin et l'on calcule $K_f$ par Peterson. On construit la droite de Basquin de l'arbre, puis on l'inverse. Enfin, on isole $\sigma_{a,\text{nom}}$ dans la condition de sécurité.

:::: calcul Arbre entaillé en endurance limitée
- [3] Limite d'endurance de la pièce, avec $k_c = k_d = 1$ :

  $$\sigma_D = k_a\,k_b\,k_e \times 0{,}5\,R_m \qquad k_a = 4{,}51\,R_m^{-0{,}265} \qquad k_b = 1{,}24\,d^{-0{,}107}$$

- [3] Entaille, par la formule de Peterson, puis amplitude au pied du congé :

  $$q = \frac{1}{1 + a/r} \qquad K_f = 1 + q\,(K_t - 1) \qquad \sigma_a = K_f\,\sigma_{a,\text{nom}}$$

- [3] Droite de Basquin de l'arbre, puis durée de vie :

  $$b = \frac{\log(\sigma_D/\sigma_1)}{\log(N_2/N_1)} \qquad \sigma'_f = \frac{\sigma_1}{(2N_1)^b} \qquad N = \frac{1}{2}\left(\frac{\sigma_a}{\sigma'_f}\right)^{1/b}$$

- [3] Vie illimitée : on isole l'amplitude nominale dans $\sigma_D \geq s\,K_f\,\sigma_{a,\text{nom}}$ :

  $$\sigma_{a,\text{nom}} \leq \frac{\sigma_D}{s\,K_f}$$

- [2] $k_a \approx 0{,}817$ et $k_b \approx 0{,}862$, donc $\sigma_D \approx 0{,}817 \times 0{,}862 \times 0{,}814 \times 315 \approx 180{,}6$ MPa.
- [2] $a \approx 0{,}213$ mm, $q \approx 1/1{,}213 \approx 0{,}825$ et $K_f \approx 1{,}825$, donc $\sigma_a \approx 200{,}7$ MPa.
- [4] $\sigma_a$ dépasse $\sigma_D$ et reste sous 567 MPa : l'arbre est en endurance limitée.
- [2] $b \approx \log(180{,}6/567)/3 \approx -0{,}1656$ et $\sigma'_f \approx 1\,997$ MPa, d'où $N \approx 5{,}28 \cdot 10^5$ cycles.
- [2] À $100 \times 60 = 6\,000$ cycles par heure, $t \approx 88$ h.
- [2] Avec $s = 1{,}5$ : $\sigma_{a,\text{nom}} \leq 180{,}6/(1{,}5 \times 1{,}825) \approx 66{,}0$ MPa.
- [1] Résultat :

  $$N \approx 5{,}28 \cdot 10^5 \text{ cycles} \qquad t \approx 88 \text{ h} \qquad \sigma_{a,\text{nom}} \leq 66{,}0 \text{ MPa}$$

::::

**Conclusion.** Le congé de 1 mm porte l'amplitude réelle à 200,7 MPa, au-dessus de la limite d'endurance de 180,6 MPa. L'arbre romprait après environ $5{,}28 \cdot 10^5$ cycles, soit 88 h de marche.

Pour une vie illimitée avec $s = 1{,}5$, l'amplitude nominale doit redescendre à 66,0 MPa, 40 % de moins.

:::

```python run
import math

RM = 630.0                  # MPa, C45 +QT
DIAMETER = 30.0             # mm
FILLET = 1.0                # mm
KT = 2.0                    # bending, given shoulder
NOMINAL_AMPLITUDE = 110.0   # MPa
SPEED = 100.0               # rev/min
SAFETY = 1.5
SURFACE_A, SURFACE_B = 4.51, -0.265   # Marin, machined surface
SIZE_A, SIZE_B = 1.24, -0.107         # Marin, size (2.79 to 51 mm)
K_C, K_D, K_E = 1.0, 1.0, 0.814       # bending, 20 °C, 99 % reliability
ENDURANCE_RATIO = 0.5       # σ'D = 0.5 Rm
LOW_CYCLE_RATIO = 0.9       # 0.9 Rm at 10^3 cycles
N_1, N_2 = 1e3, 1e6         # cycles, the two Basquin points
PETERSON_CONSTANT = 0.025   # mm
PETERSON_RM = 2070.0        # MPa
PETERSON_EXPONENT = 1.8
MINUTES_PER_HOUR = 60


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


k_a = SURFACE_A * RM ** SURFACE_B
k_b = SIZE_A * DIAMETER ** SIZE_B
sigma_d = k_a * k_b * K_C * K_D * K_E * ENDURANCE_RATIO * RM
length = PETERSON_CONSTANT * (PETERSON_RM / RM) ** PETERSON_EXPONENT
q = 1 / (1 + length / FILLET)
kf = 1 + q * (KT - 1)
sigma_a = kf * NOMINAL_AMPLITUDE
print(f"ka = {fr(k_a, 3)}, kb = {fr(k_b, 3)}, σD = {fr(sigma_d)} MPa")
print(f"a = {fr(length, 3)} mm, q = {fr(q, 3)},"
      f" Kf = {fr(kf, 3)}, σa = {fr(sigma_a)} MPa")

sigma_1 = LOW_CYCLE_RATIO * RM
b = math.log10(sigma_d / sigma_1) / math.log10(N_2 / N_1)
sigma_f = sigma_1 / (2 * N_1) ** b
cycles = 0.5 * (sigma_a / sigma_f) ** (1 / b)
hours = cycles / (SPEED * MINUTES_PER_HOUR)
print(f"b = {fr(b, 4)}, σ'f = {fr(sigma_f, 0)} MPa")
print(f"N = {fr(cycles / 1e5, 2)}·10^5 cycles, soit {fr(hours, 0)} h")
print(f"amplitude nominale admise = {fr(sigma_d / (SAFETY * kf))} MPa")
```

![Exercice 5 : courbe de Wöhler exacte de l'arbre usiné de 30 mm en C45 (fiabilité 99 %), N en échelle logarithmique de 10³ à 10⁷ cycles : de 567 MPa à 10³ cycles jusqu'à σD = 180,6 MPa à 10⁶ cycles, puis palier ; point rouge : amplitude au pied du congé σa = Kf σa,nom ≈ 200,7 MPa (Kf ≈ 1,82), N ≈ 5,28·10⁵ cycles ; tirets verts : σD/1,5 ≈ 120,4 MPa, amplitude au pied du congé admise en vie illimitée, soit 66,0 MPa nominaux](img/fat-arbre-entaille.svg)

**Sur le graphe.**

- **Courbe orange.** La droite de Basquin de l'arbre, entre 567 MPa à $10^3$ cycles et le palier de 180,6 MPa.
- **Point rouge.** L'amplitude de 200,7 MPa au pied du congé coupe la courbe à $N \approx 5{,}28 \cdot 10^5$ cycles, juste avant le palier.
- **Tirets verts.** L'amplitude admise au pied du congé, $\sigma_D/1{,}5 \approx 120{,}4$ MPa, soit 66,0 MPa nominaux.
- **Interprétation.** Le point rouge est à peine 11 % au-dessus du palier, mais cela suffit pour passer d'une vie illimitée à 88 heures.

## Exercice 6 — L'arbre du treuil

**Difficulté : 4/5**

**Énoncé.** L'[arbre du tambour du treuil](../fil-3-composees/flexion-torsion-arbres.md) passe de $d = 45$ mm à $D = 55$ mm sous le tambour, avec un congé de rayon 3 mm. Le cours des [concentrations de contraintes](concentrations-contraintes.md) donne, au pied du congé, $K_t \approx 1{,}84$ en flexion.

- **Modèle.** Le tambour est le point C. Par prudence, on garde au point $A$ le moment maximal $M_f = 367{,}9$ N·m.
- **Service.** Arbre usiné, 20 °C, fiabilité 99 % ; 30 tr/min pendant 20 000 h ; coefficient de sécurité demandé $s \geq 3$.
- **Acier C45 trempé et revenu.** $R_m = 630$ MPa, $R_{p0,2} \geq 370$ MPa, barre de 40 à 100 mm ([fiche Saarstahl](https://en.saarstahl.com/app/uploads/2024/03/20160401102929-0503_C45.pdf)).
- **Acier 42CrMo4 trempé et revenu.** $R_m = 900$ MPa, $R_{p0,2} \geq 650$ MPa, barre de 40 à 80 mm ([fiche Swiss Steel](https://swisssteel-group.com/content-media/documents/Data-Sheets/Engineering-Steel/42CrMoS4_en.pdf)).

![Exercice 6 : arbre du tambour du treuil, tournant à 30 tr/min. 1. Vue de face à l'échelle : paliers O et B à ℓ = 300 mm, tambour de rayon r = 100 mm au milieu C, câble vertical F = 4 905 N ; l'arbre de d = 45 mm passe à D = 55 mm sous le tambour ; le point A est au pied du congé, en bas, juste à gauche du tambour. 2. Zoom sur le congé : d = 45 mm, D = 55 mm, épaulement de 5 mm, rayon de congé 3 mm](img/fat-montage-ex3.svg)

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
- [3] Amplitude nominale de flexion, sur le petit diamètre :

  $$\sigma_{a,\text{nom}} = \frac{32\,M_f}{\pi d^3}$$

- [4] L'arbre tourne sous un moment fixe. Le point $A$ passe de $+\sigma_{a,\text{nom}}$ à $-\sigma_{a,\text{nom}}$ à chaque tour : $\sigma_m = 0$ et $R = -1$.
- [3] Nombre de cycles, un par tour, pour $n$ tours par minute pendant $T$ heures :

  $$N = 60\,n\,T$$

- [3] Coefficient de sécurité en vie illimitée, avec $K_f$ de Peterson et $\sigma_D$ de Marin :

  $$s = \frac{\sigma_D}{K_f\,\sigma_{a,\text{nom}}}$$

- [2] $\sigma_{a,\text{nom}} = 32 \times 367\,875/(\pi \times 45^3) \approx 41{,}12$ MPa.
- [2] $N = 60 \times 30 \times 20\,000 = 3{,}6 \cdot 10^7$ cycles.
- [4] C'est plus que $10^6$ : on est en endurance illimitée, la référence est bien $\sigma_D$.
- [2] C45 : $a \approx 0{,}213$ mm, $q \approx 0{,}934$ et $K_f \approx 1{,}784$, donc $\sigma_a \approx 73{,}4$ MPa. Avec $\sigma_D \approx 172{,}9$ MPa (exercice 3), $s \approx 2{,}36$.
- [2] 42CrMo4 : $a \approx 0{,}112$ mm, $q \approx 0{,}964$ et $K_f \approx 1{,}81$, donc $\sigma_a \approx 74{,}4$ MPa.
- [2] Son facteur de surface baisse à $k_a = 4{,}51 \times 900^{-0{,}265} \approx 0{,}744$. Il reste $\sigma_D \approx 0{,}744 \times 0{,}825 \times 0{,}814 \times 450 \approx 224{,}7$ MPa et $s \approx 3{,}02$.
- [1] Résultat :

  $$s_{\text{C45}} \approx 2{,}36 < 3 \qquad s_{\text{42CrMo4}} \approx 3{,}02 \geq 3$$

::::

**Conclusion.** Au point $A$, $\sigma_m = 0$ et $R = -1$ ; l'amplitude au pied du congé vaut 73,4 MPa en C45. Les $3{,}6 \cdot 10^7$ cycles placent l'arbre en endurance illimitée. Le C45 donne $s \approx 2{,}36$, insuffisant ; le 42CrMo4 donne $s \approx 3{,}02$ : on le retient.

:::

```python run
import math

FORCE = 4905.0               # N, cable
SPAN = 300.0                 # mm, between bearings O and B
DIAMETER = 45.0              # mm
FILLET = 3.0                 # mm, fillet radius
KT = 1.84                    # bending, 55/45 shoulder, r = 3 mm
KT_R5 = 1.64                 # bending, same shoulder, r = 5 mm
LARGE_FILLET = 5.0           # mm
K_C, K_D, K_E = 1.0, 1.0, 0.814     # bending, 20 °C, 99 % reliability
ENDURANCE_RATIO = 0.5        # σ'D = 0.5 Rm
SPEED = 30                   # rev/min
SERVICE_HOURS = 20000        # h
MINUTES_PER_HOUR = 60
MACHINED = (4.51, -0.265)    # Marin, machined surface: ka = a Rm^b
GROUND = (1.58, -0.085)      # Marin, ground surface
SIZE = (1.24, -0.107)        # Marin, size: kb = a d^b (2.79 to 51 mm)
PETERSON_CONSTANT = 0.025    # mm, Peterson constant in bending
PETERSON_RM = 2070.0         # MPa
PETERSON_EXPONENT = 1.8
STEELS = {"C45": 630.0, "42CrMo4": 900.0}   # Rm in MPa


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


def notch_factor(rm, fillet, kt):
    """Peterson sensitivity q and coefficient Kf."""
    length = PETERSON_CONSTANT * (PETERSON_RM / rm) ** PETERSON_EXPONENT
    q = 1 / (1 + length / fillet)
    return q, 1 + q * (kt - 1)


def part_endurance(rm, surface):
    """Endurance limit of the part, ka kb kc kd ke σ'D."""
    k_a = surface[0] * rm ** surface[1]
    k_b = SIZE[0] * DIAMETER ** SIZE[1]
    return k_a * k_b * K_C * K_D * K_E * ENDURANCE_RATIO * rm


bending = FORCE * SPAN / 4                   # N·mm, moment at A
sigma_nom = 32 * bending / (math.pi * DIAMETER ** 3)
cycles = SPEED * MINUTES_PER_HOUR * SERVICE_HOURS   # one cycle per turn
print(f"σnom = {fr(sigma_nom)} MPa, N = {fr(cycles / 1e7)}·10^7 cycles")
for name, rm in STEELS.items():
    q, kf = notch_factor(rm, FILLET, KT)
    sigma_a = kf * sigma_nom
    sigma_d = part_endurance(rm, MACHINED)
    safety = sigma_d / sigma_a
    print(f"{name} : q = {fr(q, 3)}, Kf = {fr(kf, 2)},"
          f" σa = {fr(sigma_a)} MPa,")
    print(f"  σD = {fr(sigma_d)} MPa, s = {fr(safety, 2)}")

# C45: two changes that are not enough
rm_c45 = STEELS["C45"]
_, kf_c45 = notch_factor(rm_c45, FILLET, KT)
safety_ground = part_endurance(rm_c45, GROUND) / (kf_c45 * sigma_nom)
print(f"C45 rectifié : s = {fr(safety_ground, 2)}")
_, kf_r5 = notch_factor(rm_c45, LARGE_FILLET, KT_R5)
safety_r5 = part_endurance(rm_c45, MACHINED) / (kf_r5 * sigma_nom)
print(f"C45, r = 5 mm : s = {fr(safety_r5, 2)}")
```

![Exercice 6 : courbes de Wöhler exactes de l'arbre usiné de 45 mm (fiabilité 99 %), N en échelle logarithmique de 10³ à 10⁹ ; C45 : σD = 172,9 MPa ; 42CrMo4 : σD = 224,7 MPa ; durée de vie demandée N = 3,6·10⁷ cycles ; amplitude au pied du congé σa = 73,4 MPa (C45) et 74,4 MPa (42CrMo4) ; s = 2,36 pour le C45, 3,02 pour le 42CrMo4](img/fat-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe orange.** Le C45 : palier à 172,9 MPa dès $10^6$ cycles.
- **Courbe violette.** Le 42CrMo4 : partie de 810 MPa à $10^3$ cycles, palier à 224,7 MPa.
- **Tirets rouges.** La durée demandée, $3{,}6 \cdot 10^7$ cycles, tombe sur les deux paliers.
- **Points.** Les amplitudes au pied du congé, 73,4 et 74,4 MPa, presque confondues, bien sous les paliers.
- **Interprétation.** Les deux points sont sous leur palier. Seul le 42CrMo4 garde la marge de 3 demandée pour un appareil de levage.

**Décision : on retient un arbre en 42CrMo4 trempé et revenu, usiné, avec un congé de 3 mm ($s \approx 3{,}02$).** Le C45 n'atteint pas 3, ni rectifié ($s \approx 2{,}63$), ni avec un congé de 5 mm ($K_t \approx 1{,}64$ et $s \approx 2{,}61$).

La torsion, presque constante, reste à ajouter : c'est l'objet du [diagramme de Haigh](haigh-goodman-miner.md).

## Exercice 7 — L'essieu du chariot de transfert (exercice pivot : diamètre d'un essieu tournant en fatigue)

**Difficulté : 5/5**

**Énoncé.** Un chariot de transfert d'atelier a une masse de 4 t en charge. Il roule sur deux rails, avec deux essieux tournants. Les roues, de diamètre 200 mm, sont calées aux deux bouts de chaque essieu, à 1 000 mm l'une de l'autre.

Le châssis repose sur chaque essieu par deux paliers à roulements, placés à $c = 60$ mm à l'intérieur des roues. On admet que la charge se répartit également sur les quatre roues, avec $g = 9{,}81$ m/s².

- **Essieu.** Acier 42CrMo4 trempé et revenu, $R_m = 900$ MPa, usiné. Portée de roulement de diamètre $d$, corps central de diamètre $D = d + 10$ mm entre les paliers ; congé $r = 3$ mm au pied de l'épaulement, juste à l'intérieur de chaque palier.
- **Service.** 20 km par jour, 250 jours par an, pendant 20 ans ; 20 °C, fiabilité 99 % ; $s \geq 3$, même choix que pour le treuil.
- **Épaulement.** [Formule empirique de Pilkey](https://amesweb.info/StressConcentrationFactor/SteppedShaftWithShoulderFillet.aspx) en flexion, $K_t = C_1 + C_2\,x + C_3\,x^2 + C_4\,x^3$ avec $x = 2h/D$ et $h = 5$ mm. Ici $h/r = 5/3$ pour tous les diamètres, d'où $C_1 \approx 2{,}286$, $C_2 \approx -2{,}849$, $C_3 \approx 2{,}238$ et $C_4 \approx -0{,}699$.
- **Taille.** Au-delà de 51 mm, on prend $k_b = 1{,}51\,d^{-0{,}157}$.

1. Tracer le diagramme du moment fléchissant de l'essieu et donner le moment au pied du congé.
2. Calculer le nombre de cycles vu par un point de l'essieu. Dans quel domaine de la courbe de Wöhler est-on ?
3. Calculer le coefficient de sécurité $s$ pour $d = 45$, 50 et 55 mm, puis choisir le plus petit diamètre qui convient.

![Exercice 7 : essieu tournant du chariot de transfert, à l'échelle. En haut : roues de 200 mm calées aux deux bouts, à 1 000 mm, réactions des rails P = 9 810 N vers le haut ; paliers du châssis à c = 60 mm à l'intérieur des roues, charges P = 9 810 N vers le bas ; portées de diamètre d, corps central D = d + 10 mm, congé r = 3 mm au pied de chaque épaulement (points rouges). En bas : diagramme exact du moment fléchissant, nul aux roues, croissant jusqu'à 588,6 N·m aux paliers, constant à 588,6 N·m entre eux](img/fat-essieu-montage.svg)

**Rappel.** [Efforts tranchants et moments fléchissants](../fil-2-flexion/efforts-tranchants-moments-flechissants.md) : le moment fléchissant dans une section est la somme des moments des forces situées d'un côté. Il varie de façon affine entre deux charges et reste constant là où l'effort tranchant est nul.

**Rappel.** [Concentrations de contraintes](concentrations-contraintes.md) : au pied d'un épaulement d'arbre en flexion, $\sigma_{\max} = K_t\,\sigma_{\text{nom}}$, avec $\sigma_{\text{nom}}$ calculée sur le petit diamètre. La formule de Pilkey donne $K_t$ à partir de $x = 2h/D$ et de $h/r$.

**Solution**

1. **Moment.** $P = 4\,000 \times 9{,}81/4 = 9\,810$ N par roue. Le moment croît de 0 à la roue jusqu'à $P\,c = 588{,}6$ N·m au palier, puis reste constant entre les paliers : c'est la valeur au pied du congé.
2. **Cycles.** Un tour de roue fait $\pi \times 0{,}2 \approx 0{,}628$ m : $N \approx 1{,}59 \cdot 10^8$ cycles, au-delà de $10^6$ : endurance illimitée, on vérifie avec $\sigma_D$.
3. **Diamètre.** $q \approx 0{,}964$ et $k_a \approx 0{,}744$ pour tous les diamètres. $d = 45$ mm : $s \approx 1{,}89$ ; $d = 50$ mm : $s \approx 2{,}52$ ; $d = 55$ mm : $K_t \approx 1{,}898$, $K_f \approx 1{,}866$, $\sigma_D \approx 219{,}2$ MPa, $s \approx 3{,}26$.

**Décision : on retient un essieu en 42CrMo4 avec des portées de 55 mm et un corps de 65 mm, congé de 3 mm ($s \approx 3{,}26$).** L'essieu de 50 mm, avec $s \approx 2{,}52$, n'atteint pas la marge de 3 demandée.

::: demonstration

**Données.** $m = 4\,000$ kg ; 4 roues ; $c = 60$ mm ; roues de 200 mm ; 20 km/jour, 250 jours/an, 20 ans ; $R_m = 900$ MPa ; usiné ; 99 % ; $D = d + 10$ mm ; $r = 3$ mm ; $C_1$ à $C_4$ ; $s \geq 3$.

**On cherche.** Le moment au pied du congé, le nombre de cycles $N$ et le coefficient $s(d)$ pour $d = 45$, 50 et 55 mm.

**Raisonnement.** Démonstration directe : on trace le moment par la méthode des sections et l'on compte les tours de roue. On calcule ensuite $K_t$, $K_f$, $\sigma_D$ et la contrainte nominale de chaque diamètre.

:::: calcul Essieu tournant du chariot de transfert
- [3] Charge par roue, répartie également sur les quatre roues :

  $$P = \frac{m\,g}{4}$$

- [3] Entre la roue et le palier, à la distance $x$ de la roue, seule la réaction du rail agit à gauche de la coupure :

  $$M(x) = P\,x$$

- [3] Entre les paliers, la charge du châssis s'ajoute, vers le bas, à la distance $c$ :

  $$M(x) = P\,x - P\,(x - c) = P\,c$$

- [4] Le moment est donc constant entre les paliers, où se trouve le congé. L'essieu tourne sous ce moment fixe : $\sigma_m = 0$, un cycle par tour de roue.
- [3] Nombre de cycles pour une distance $L$ et une roue de diamètre $D_r$, puis coefficient de sécurité :

  $$N = \frac{L}{\pi\,D_r} \qquad s = \frac{\sigma_D}{K_f\,\sigma_{a,\text{nom}}} \qquad \sigma_{a,\text{nom}} = \frac{32\,P\,c}{\pi\,d^3}$$

- [2] $P = 4\,000 \times 9{,}81/4 = 9\,810$ N et $M_f = 9\,810 \times 60 = 588\,600$ N·mm, soit 588,6 N·m.
- [2] $L = 20\,000 \times 250 \times 20 = 10^8$ m, donc $N = 10^8/(0{,}2\,\pi) \approx 1{,}59 \cdot 10^8$ cycles.
- [4] C'est plus que $10^6$ : on vérifie avec $\sigma_D$. L'acier et le congé étant fixés, $k_a \approx 0{,}744$ et $q \approx 0{,}964$ pour tous les diamètres.
- [2] $d = 55$ mm : $x = 10/65 \approx 0{,}154$ et $K_t \approx 2{,}286 - 0{,}438 + 0{,}053 - 0{,}003 \approx 1{,}898$. Donc $K_f = 1 + 0{,}964 \times 0{,}898 \approx 1{,}866$.
- [2] $k_b = 1{,}51 \times 55^{-0{,}157} \approx 0{,}805$, donc $\sigma_D \approx 219{,}2$ MPa. Avec $\sigma_{a,\text{nom}} \approx 36{,}0$ MPa, $s \approx 3{,}26$.
- [2] $d = 45$ mm : $K_t \approx 1{,}838$, $\sigma_D \approx 224{,}7$ MPa et $\sigma_{a,\text{nom}} \approx 65{,}8$ MPa, donc $s \approx 1{,}89$.
- [2] $d = 50$ mm : $K_t \approx 1{,}870$, $\sigma_D \approx 222{,}2$ MPa et $\sigma_{a,\text{nom}} \approx 48{,}0$ MPa, donc $s \approx 2{,}52$.
- [1] Résultat :

  $$s(45) \approx 1{,}89 \qquad s(50) \approx 2{,}52 \qquad s(55) \approx 3{,}26 \geq 3$$

::::

**Conclusion.** Le moment vaut 588,6 N·m au pied du congé, et l'essieu voit $1{,}59 \cdot 10^8$ cycles : la vérification se fait en vie illimitée.

Quand $d$ grandit, $K_t$ monte un peu et $\sigma_D$ baisse un peu, mais la contrainte nominale chute comme $1/d^3$. Le premier diamètre qui donne $s \geq 3$ est $d = 55$ mm, avec $s \approx 3{,}26$.

Le cours de Madras donne pour ce diamètre un facteur de taille voisin, 0,813 au lieu de 0,805 : la décision ne change pas.

:::

```python run
import math

MASS = 4000.0               # kg, loaded carriage
GRAVITY = 9.81              # m/s²
WHEELS = 4
OVERHANG = 60.0             # mm, from wheel to bearing
WHEEL_DIAMETER = 0.2        # m
DISTANCE_PER_DAY = 20000.0  # m
DAYS_PER_YEAR = 250
YEARS = 20
RM = 900.0                  # MPa, 42CrMo4 +QT
STEP = 10.0                 # mm, D = d + 10
FILLET = 3.0                # mm
PILKEY = (2.286, -2.849, 2.238, -0.699)   # C1 to C4 for h/r = 5/3
MACHINED = (4.51, -0.265)   # Marin, machined surface
SMALL_SIZE = (1.24, -0.107)   # Marin, size from 2.79 to 51 mm
LARGE_SIZE = (1.51, -0.157)   # Marin, size from 51 to 254 mm
SIZE_LIMIT = 51.0           # mm
K_C, K_D, K_E = 1.0, 1.0, 0.814   # bending, 20 °C, 99 % reliability
ENDURANCE_RATIO = 0.5       # σ'D = 0.5 Rm
PETERSON_CONSTANT = 0.025   # mm
PETERSON_RM = 2070.0        # MPa
PETERSON_EXPONENT = 1.8
DIAMETERS = (45.0, 50.0, 55.0)   # mm
SAFETY = 3.0


def fr(value, digits=1):
    text = f"{value:,.{digits}f}".replace(",", " ")
    return text.replace(".", ",").replace("-", "−")


load = MASS * GRAVITY / WHEELS
moment = load * OVERHANG                     # N·mm, between the bearings
distance = DISTANCE_PER_DAY * DAYS_PER_YEAR * YEARS
cycles = distance / (math.pi * WHEEL_DIAMETER)
print(f"P = {fr(load, 0)} N, M = {fr(moment / 1000)} N·m,"
      f" N = {fr(cycles / 1e8, 2)}·10^8 cycles")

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
    verdict = "admis" if safety >= SAFETY else "refusé"
    print(f"d = {fr(d, 0)} mm : Kt = {fr(kt, 3)}, Kf = {fr(kf, 3)},"
          f" σD = {fr(sigma_d)} MPa,")
    print(f"  σnom = {fr(sigma_nom)} MPa, s = {fr(safety, 2)} ({verdict})")
```

![Exercice 7 : graphe exact du coefficient de sécurité en fatigue s(d) de l'essieu en 42CrMo4 en fonction du diamètre d des portées, de 40 à 60 mm, avec D = d + 10 mm, r = 3 mm et M = 588,6 N·m ; tirets rouges : s = 3 ; points : d = 45 mm, s ≈ 1,89 ; d = 50 mm, s ≈ 2,52 ; d = 55 mm, s ≈ 3,26 (choix) ; la courbe coupe s = 3 vers d ≈ 53,3 mm](img/fat-essieu-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** Le coefficient $s$ croît vite avec $d$, à peu près comme $d^3$. La baisse de la contrainte nominale l'emporte sur la hausse de $K_t$ et la baisse de $k_b$.
- **Tirets rouges.** Le seuil $s = 3$, franchi entre 50 et 55 mm.
- **Points.** 45 et 50 mm restent sous le seuil ; 55 mm le dépasse avec $s \approx 3{,}26$.
- **Interprétation.** Gagner 5 mm de diamètre fait passer de 2,52 à 3,26 : en fatigue, quelques millimètres décident de la marge.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une contrainte va de 20 à 100 MPa. Combien valent sa moyenne et son amplitude ?
2. Une éprouvette polie est en acier de résistance à la traction 800 MPa. Quelle limite d'endurance peut-on estimer ?
3. Un arbre usiné et une éprouvette polie sont du même acier. Lequel a la plus petite limite d'endurance ?
4. La loi de Basquin donne 200 000 alternances. Combien de cycles cela fait-il ?
5. Cette question vient du cours sur les concentrations de contraintes. Un congé a un coefficient théorique de 2 et une sensibilité de 0,8. Combien vaut son coefficient de fatigue ?

**Solution**

1. **60 MPa et 40 MPa.** La demi-somme, puis la demi-différence. À revoir : [Les paramètres d'un cycle](#les-parametres-d-un-cycle).
2. **400 MPa environ.** La moitié de la résistance à la traction. À revoir : [La limite d'endurance des aciers](#la-limite-d-endurance-des-aciers).
3. **L'arbre.** Sa surface, sa taille et la fiabilité demandée réduisent sa limite. À revoir : [Les facteurs correctifs de Marin](#les-facteurs-correctifs-de-marin).
4. **100 000 cycles.** Il y a deux alternances par cycle. À revoir : [La loi de Basquin](#la-loi-de-basquin-et-son-usage-en-echelle-logarithmique).
5. **1,8.** Un, plus 0,8 fois un. À revoir : [Concentrations de contraintes](concentrations-contraintes.md#la-sensibilite-a-l-entaille-et-le-coefficient-kf).

## L'essentiel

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

## Sources du cours

- [David Roylance, *Fatigue*, MIT (PDF, en anglais)](https://web.mit.edu/course/3/3.11/www/modules/fatigue.pdf) : faciès de rupture, courbe de Wöhler, limite d'endurance (p. 1 à 4).
- [Lallit Anand et David Parks, *Defect-Free Fatigue*, MIT (PDF, en anglais)](https://ocw.mit.edu/courses/2-002-mechanics-and-materials-ii-spring-2004/db45866e2fc0cf164d96828936748e8f_lec21_notes.pdf) : loi de Basquin en alternances (p. 19 à 21).
- [NJIT, *Design for Cyclic Loading* (PDF, en anglais)](https://web.njit.edu/~sengupta/met%20301/cyclic_loading%20finite.pdf) : loi de Basquin construite avec deux points (p. 1 à 3).
- [Indian Institute of Technology Madras, *Machine Design II* (PDF, en anglais)](https://archive.nptel.ac.in/content/storage2/courses/112106137/pdf/1_4.pdf) : limite d'endurance, facteurs de surface et de taille.
- [Université d'Anbar, chapitre 3 (PDF, en anglais)](https://www.uoanbar.edu.iq/eStoreImages/Bank/3249.pdf) : facteurs de Marin, température et fiabilité.
- [Iowa State University, *Factors that effect fatigue strength* (PDF, en anglais)](https://www.engineering.iastate.edu/~gkstarns/me325/fatigue_2.pdf) : résistance à 1 000 cycles, facteurs de charge.
- [Saarstahl, acier C45 (PDF, en anglais)](https://en.saarstahl.com/app/uploads/2024/03/20160401102929-0503_C45.pdf) et [Swiss Steel, acier 42CrMo4 (PDF, en anglais)](https://swisssteel-group.com/content-media/documents/Data-Sheets/Engineering-Steel/42CrMoS4_en.pdf) : caractéristiques à l'état trempé et revenu.

## Vidéos et liens

- [Vidéo — Samuel Rey-Mermet : la fatigue, partie 1](https://www.youtube.com/watch?v=-TfepXT32gM)
- [Vidéo — Elminor Hassan : estimation de la durée de vie en fatigue, partie 1](https://www.youtube.com/watch?v=JgscSK9_bcw)
- [Vidéo — Techniques de l'Ingénieur : découverte de la fatigue des matériaux](https://www.youtube.com/watch?v=gxDnTCulb1M)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
