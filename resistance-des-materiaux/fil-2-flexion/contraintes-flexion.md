---
id: Timmy-RDM-FLX-CFLE-002
titre: Contraintes normales en flexion : choisir un profilé
niveau: avance
classe: BAC+1
tags: [but-gmp, R2.02, flexion, contrainte normale, fibre neutre, module de flexion, condition de résistance, profilé]
ordre: 3
resume: Une poutre fléchie s'allonge d'un côté et se raccourcit de l'autre. La contrainte normale σ = −Mfz y / IGz est nulle sur la fibre neutre, qui passe par G, et maximale sur les fibres les plus éloignées. La condition σ max ≤ Rpe donne le module de flexion Wel minimal, et le catalogue donne le profilé IPE à choisir.
---

> **Fil rouge 2 (flexion)** · **Vient de** : [efforts tranchants et moments fléchissants](efforts-tranchants-moments-flechissants.md), [moments quadratiques](moments-quadratiques.md), [hypothèses (Navier-Bernoulli)](../fil-1-bases/hypotheses-modele-poutre.md) · **Sert à** : [cisaillement en flexion](cisaillement-flexion.md), [déformée et flèche](deformee-fleche.md), flexion et traction, flexion et torsion (fil 3)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R2.02 « Dimensionnement des structures » (flexion simple : contrainte normale, condition de résistance, choix d'un profilé) ; repère : fiche F112 « RDM » du PPN du DUT GMP 2010

# Ce que la notion représente

## Une poutre qui plie

Le bras de la potence d'atelier porte le palan à son extrémité ; la poutre d'un pont roulant porte le sien en son milieu. Ces deux poutres plient : on dit qu'elles sont **fléchies**.

Le cours sur les [efforts tranchants et les moments fléchissants](efforts-tranchants-moments-flechissants.md) donne, en chaque section, l'effort tranchant $T_y$ et le moment fléchissant $M_{fz}$. Une portion de poutre est en **flexion pure** quand le [torseur de cohésion](../fil-1-bases/torseur-cohesion.md) s'y réduit au seul moment fléchissant :

$$\{\mathcal{T}_{\text{coh}}\}_G = \left\{\begin{array}{cc} 0 & 0 \\ 0 & 0 \\ 0 & M_{fz} \end{array}\right\}_{(G,\vec{x},\vec{y},\vec{z})}$$

Quand $T_y$ n'est pas nul, on parle de **flexion simple**. Ce cours calcule la contrainte due à $M_{fz}$ ; celle due à $T_y$, beaucoup plus petite dans une poutre longue, est traitée dans le cours sur le [cisaillement en flexion](cisaillement-flexion.md).

::: facile
Une poutre qui porte une charge plie.
On dit qu'elle est **fléchie**.
On coupe la poutre et on regarde l'intérieur.
En flexion pure, il ne reste qu'un moment : $M_{fz}$.
Ce cours dit comment ce moment charge la matière.
:::

## Des fibres qui s'allongent, d'autres qui se raccourcissent

On imagine la poutre faite de **fibres**, des fils de matière parallèles à la ligne moyenne. Sous un moment fléchissant positif, la poutre se courbe vers le haut : les fibres du haut se raccourcissent, celles du bas s'allongent.

Entre les deux, une couche de fibres garde sa longueur : c'est la **fibre neutre**. D'après l'hypothèse de [Navier-Bernoulli](../fil-1-bases/hypotheses-modele-poutre.md), les sections droites restent planes : elles tournent autour de la fibre neutre.

![Tronçon de poutre en flexion pure avant et après chargement : avant, sections droites parallèles et fibres de même longueur ; après, sous M_fz positif, le tronçon se courbe vers le haut, les sections restent planes et tournent ; les fibres du haut se raccourcissent (compression), celles du bas s'allongent (traction), la fibre neutre garde sa longueur](img/cfl-flexion-pure.svg)

::: facile
La poutre est faite de fils de matière : les **fibres**.
Quand elle plie, un côté s'allonge.
L'autre côté se raccourcit.
Au milieu, une fibre garde sa longueur : la **fibre neutre**.
Les sections restent planes et tournent.
:::

## Une contrainte qui grandit avec la distance à la fibre neutre

Une fibre allongée est tendue, une fibre raccourcie est comprimée. L'allongement grandit avec la distance à la fibre neutre : la **contrainte normale** $\sigma$ aussi. Elle est nulle sur la fibre neutre et maximale sur les fibres les plus éloignées, en haut et en bas de la section.

Toute la matière proche de la fibre neutre travaille peu. C'est pourquoi les poutres de charpente sont des profilés en I : on place la matière loin du centre, dans les semelles, reliées par une âme mince.

```mermaid
flowchart TB
    A["Moment fléchissant Mfz"] --> B["Sections planes<br/>qui tournent"]
    B --> C["Déformation<br/>ε = −y/ρ"]
    C --> D["Loi de Hooke<br/>σ = E ε"]
    D --> E["σ = −Mfz y / IGz"]
    E --> F["σ max = |Mf| max / Wel"]
    F --> G["Condition σ max ≤ Rpe :<br/>choix du profilé"]
```

> **À retenir** : en flexion, la contrainte normale est **nulle sur la fibre neutre, qui passe par G**, et **maximale sur les fibres les plus éloignées** ; on choisit le profilé par son module de flexion, $W_{el} \geq |M_f|_{\max} / R_{pe}$.

::: facile
Une fibre allongée est tendue.
Une fibre raccourcie est comprimée.
Plus la fibre est loin du milieu, plus la contrainte est grande.
Le milieu travaille peu.
On met donc la matière loin du milieu : profilé en I.
:::

## Choisir un profilé dans un catalogue

Le bureau d'études ne calcule pas la forme de la poutre : il la choisit dans un **catalogue de profilés** (IPE, HEA, UPN…). Chaque ligne du catalogue donne les dimensions du profilé et son **module de flexion** $W_{el}$, en cm³.

La méthode tient en trois temps : trouver le moment maximal, en déduire le module de flexion minimal, puis lire dans le catalogue le premier profilé qui convient.

::: facile
On choisit la poutre dans un catalogue, sans la dessiner.
Le catalogue donne $W_{el}$ pour chaque profilé.
On calcule le $W_{el}$ minimal.
On prend le premier profilé qui a assez.
:::

# Les formules

## La déformation d'une fibre

On isole un petit tronçon de longueur $dx$ entre deux sections voisines. Après flexion, d'après Navier-Bernoulli, ces sections restent planes : elles se coupent au **centre de courbure** $C$ et font entre elles un petit angle $d\theta$. La fibre neutre a pour **rayon de courbure** $\rho$.

Le rayon $\rho$ est compté positivement quand la poutre est creusée vers le haut ($C$ du côté des $y$ positifs) et négativement dans le cas contraire. Une fibre à la hauteur $y$ au-dessus de la fibre neutre se déforme de :

$$\varepsilon = -\frac{y}{\rho}$$

**Ce que cela représente.**

- **Données.** Un IPE 180 courbé avec un rayon $\rho = 200$ m $= 200\,000$ mm ; sa fibre du haut est à $y = 90$ mm.
- **Méthode.** On applique la formule : $\varepsilon = -y/\rho = -90/200\,000$.
- **Résultat.** $\varepsilon = -4{,}5 \times 10^{-4}$ : la fibre du haut se raccourcit de 0,45 mm par mètre.
- **Interprétation.** $\varepsilon$ est une fonction linéaire de $y$ : nulle sur la fibre neutre, elle change de signe en la traversant.

![Déformation d'une fibre entre deux sections voisines après flexion : les sections planes se coupent au centre de courbure C et font l'angle dθ ; la fibre neutre, de rayon ρ, garde la longueur dx = ρ dθ ; la fibre à la hauteur y au-dessus a pour rayon ρ − y et pour longueur (ρ − y) dθ, d'où ε = −y/ρ](img/cfl-deformation.svg)

Voici comment on obtient cette déformation, à partir du dessin.

:::: calcul Déformation d'une fibre à la hauteur y
- [3] La fibre neutre garde sa longueur : c'est la définition de la fibre neutre. Un arc de rayon $\rho$ et d'angle $d\theta$ mesure :

  $$dx = \rho\,d\theta$$

- [4] La fibre à la hauteur $y$ est plus proche du centre $C$ quand $y > 0$ : son rayon vaut $\rho - y$.
- [3] Sa longueur après déformation est donc :

  $$ds = (\rho - y)\,d\theta$$

- [3] La déformation est l'allongement divisé par la longueur initiale, qui est $dx$ (avant flexion, toutes les fibres mesurent $dx$) :

  $$\varepsilon = \frac{ds - dx}{dx} = \frac{(\rho - y)\,d\theta - \rho\,d\theta}{\rho\,d\theta}$$

- [4] Au numérateur, on développe : $\rho\,d\theta - y\,d\theta - \rho\,d\theta = -y\,d\theta$.
- [4] On simplifie par $d\theta$, non nul, en haut et en bas.
- [1] Résultat :

  $$\varepsilon = -\frac{y}{\rho}$$

::::

## La contrainte normale par la loi de Hooke

Chaque fibre est tendue ou comprimée dans sa direction, comme une petite éprouvette de traction. Le matériau reste élastique : la [loi de Hooke](../fil-1-bases/contrainte-deformation-essai-traction.md) $\sigma = E\,\varepsilon$ s'applique fibre par fibre :

$$\sigma = E\,\varepsilon = -\frac{E\,y}{\rho}$$

**Ce que cela représente.**

- **Données.** Acier, $E = 210\,000$ MPa ; fibre du haut de l'IPE 180, $\varepsilon = -4{,}5 \times 10^{-4}$.
- **Méthode.** On multiplie : $\sigma = E\,\varepsilon = 210\,000 \times (-4{,}5 \times 10^{-4})$.
- **Résultat.** $\sigma = -94{,}5$ MPa : la fibre du haut est comprimée.
- **Interprétation.** Le rayon $\rho$ est difficile à mesurer ; on va l'exprimer avec le moment fléchissant, que l'on sait calculer.

## La relation fondamentale de la flexion

On relie la contrainte au moment fléchissant en écrivant que les petites forces $\sigma\,dS$ de la section forment le torseur de cohésion. On obtient la formule centrale du cours :

$$\sigma = -\frac{M_{fz}\,y}{I_{Gz}}$$

**Ce que cela représente.**

- **Données.** Un IPE 180, $I_{Gz} = 1\,317$ cm⁴ $= 13\,170\,000$ mm⁴, sous $M_{fz} = 13{,}83$ kN·m $= 13\,830\,000$ N·mm ; fibre du haut, $y = 90$ mm.
- **Méthode.** $\sigma = -M_{fz}\,y / I_{Gz} = -13\,830\,000 \times 90 / 13\,170\,000$.
- **Résultat.** $\sigma \approx -94{,}5$ MPa : c'est le moment qui courbe l'IPE 180 avec $\rho = 200$ m.
- **Interprétation.** Pour $M_{fz} > 0$, le haut ($y > 0$) est comprimé et le bas tendu ; pour $M_{fz} < 0$, comme dans le bras de la potence, c'est l'inverse.

::: demonstration

**Données.** Section droite de centre de gravité $G$, symétrique par rapport au plan $(G, \vec{x}, \vec{y})$ ; flexion pure : $N = 0$ et seul $M_{fz}$ est non nul ; en chaque point, $\sigma = -E\,y/\rho$, avec $y$ mesuré depuis la fibre neutre.

**On cherche.** La position de la fibre neutre, puis $\sigma$ en fonction de $M_{fz}$.

**Raisonnement.** Démonstration directe : on écrit que les petites forces $\sigma\,dS$ ont pour résultante $N$ et pour moment $M_{fz}$, puis on calcule ces deux intégrales.

:::: calcul Contrainte normale à partir du torseur de cohésion
- [3] Sur une petite surface $dS$ de la section, la matière de droite exerce la petite force $\sigma\,dS\,\vec{x}$. Leur somme est l'effort normal :

  $$N = \int_S \sigma\,dS$$

- [4] On remplace $\sigma = -E\,y/\rho$ ; $E$ (même matériau) et $\rho$ (même courbure pour toute la section) ne dépendent pas du point : par linéarité de l'intégrale, on les sort.

  $$N = -\frac{E}{\rho}\int_S y\,dS$$

- [3] En flexion pure, $N = 0$, et $E/\rho$ n'est pas nul : il reste $\int_S y\,dS = 0$.
- [4] Or $\int_S y\,dS = S\,y_G$, où $y_G$ est l'ordonnée du centre de gravité mesurée depuis la fibre neutre (cours sur les [moments quadratiques](moments-quadratiques.md)). Donc $y_G = 0$ : **la fibre neutre passe par $G$**.
- [3] Le point $P$ de la section, de coordonnées $(0\,;\,y\,;\,z)$ depuis $G$, porte la force $\sigma\,dS\,\vec{x}$. Son moment en $G$ est le produit vectoriel :

  $$\overrightarrow{GP} \wedge \sigma\,dS\,\vec{x} = (y\,\vec{y} + z\,\vec{z}) \wedge \sigma\,dS\,\vec{x}$$

- [4] On utilise $\vec{y} \wedge \vec{x} = -\vec{z}$ et $\vec{z} \wedge \vec{x} = \vec{y}$ : la composante sur $\vec{z}$ vaut $-y\,\sigma\,dS$.
- [4] La composante sur $\vec{y}$, $z\,\sigma\,dS$, donne $M_{fy} = 0$ en somme, grâce à la symétrie de la section par rapport au plan $(G, \vec{x}, \vec{y})$.
- [3] On somme sur toute la section :

  $$M_{fz} = -\int_S y\,\sigma\,dS$$

- [4] On remplace $\sigma = -E\,y/\rho$ ; les deux signes moins se compensent et l'on sort $E/\rho$, constant :

  $$M_{fz} = \frac{E}{\rho}\int_S y^2\,dS$$

- [3] On reconnaît le moment quadratique $I_{Gz} = \int_S y^2\,dS$, d'où :

  $$\frac{1}{\rho} = \frac{M_{fz}}{E\,I_{Gz}}$$

- [4] On remplace $1/\rho$ dans $\sigma = -E\,y/\rho$ ; $E$ est en haut et en bas : on simplifie par $E$.
- [1] Résultat :

  $$\sigma = -\frac{M_{fz}\,y}{I_{Gz}}$$

::::

**Conclusion.** La fibre neutre passe par $G$ et $\sigma = -M_{fz}\,y/I_{Gz}$, avec $M_{fz}$ en N·mm, $y$ en mm, $I_{Gz}$ en mm⁴ et $\sigma$ en MPa.

:::

La relation $1/\rho = M_{fz}/(E\,I_{Gz})$, trouvée en chemin, sert de point de départ au cours sur la [déformée et la flèche](deformee-fleche.md).

## La contrainte maximale et le module de flexion

La contrainte est une fonction linéaire de $y$ : sa répartition dans la section se dessine avec deux triangles. Elle est maximale en valeur absolue sur la fibre la plus éloignée de $G$, à la distance $v$. On pose le **module de flexion** $W_{el} = I_{Gz}/v$ (en mm³ ou en cm³) :

$$\sigma_{\max} = \frac{|M_{fz}|\,v}{I_{Gz}} = \frac{|M_{fz}|}{W_{el}}$$

**Ce que cela représente.**

- **Données.** Bras de la potence en IPE 180 : $W_{el} = 146{,}3$ cm³ $= 146\,300$ mm³ ; à l'encastrement, $|M_{fz}| = 9\,810$ N·m $= 9\,810\,000$ N·mm.
- **Méthode.** $\sigma_{\max} = |M_{fz}| / W_{el} = 9\,810\,000 / 146\,300$.
- **Résultat.** $\sigma_{\max} \approx 67{,}1$ MPa, en traction en haut et en compression en bas.
- **Interprétation.** Tout le profilé est résumé par un seul nombre, $W_{el}$ : c'est lui qu'on lit dans le catalogue.

![Répartition linéaire de σ = −M_fz y / I_Gz pour M_fz positif : nulle sur la fibre neutre qui passe par G, compression en haut (rouge), traction en bas (vert) ; à gauche, section rectangulaire symétrique, extrêmes ±M_fz v/I_Gz ; à droite, section en T non symétrique, v₁ ≠ v₂, la fibre la plus éloignée de G porte la plus grande contrainte](img/cfl-repartition.svg)

Pour une section rectangulaire de largeur $b$ et de hauteur $h$, on part de $I_{Gz} = b\,h^3/12$ et de $v = h/2$ :

:::: calcul Module de flexion d'un rectangle
- [3] On écrit la définition du module de flexion :

  $$W_{el} = \frac{I_{Gz}}{v} = \frac{b\,h^3/12}{h/2}$$

- [4] Diviser par $h/2$, c'est multiplier par son inverse, $2/h$ :

  $$W_{el} = \frac{b\,h^3}{12} \times \frac{2}{h} = \frac{2\,b\,h^3}{12\,h}$$

- [4] On simplifie : $h^3/h = h^2$ et $2/12 = 1/6$.
- [1] Résultat :

  $$W_{el} = \frac{b\,h^2}{6}$$

::::

La hauteur $h$ est au carré : une règle posée sur chant résiste bien mieux qu'à plat (exercice 1).

## Une section non symétrique

Dans une section en T, $G$ n'est pas au milieu de la hauteur : la fibre du haut est à la distance $v_1$ de $G$, celle du bas à la distance $v_2$, avec $v_1 \neq v_2$. Les deux contraintes extrêmes sont différentes :

$$\sigma_{\text{haut}} = -\frac{M_{fz}\,v_1}{I_{Gz}} \qquad \sigma_{\text{bas}} = \frac{M_{fz}\,v_2}{I_{Gz}}$$

**Ce que cela représente.**

- **Données.** Section en T de l'exercice 2 : $I_{Gz} \approx 606\,667$ mm⁴, $v_1 = 20$ mm, $v_2 = 50$ mm ; $M_{fz} = 1\,000\,000$ N·mm.
- **Méthode.** $\sigma_{\text{haut}} = -M_{fz}\,v_1/I_{Gz} = -1\,000\,000 \times 20 / 606\,667$ et $\sigma_{\text{bas}} = M_{fz}\,v_2/I_{Gz} = 1\,000\,000 \times 50 / 606\,667$.
- **Résultat.** $\sigma_{\text{haut}} \approx -33{,}0$ MPa et $\sigma_{\text{bas}} \approx 82{,}4$ MPa.
- **Interprétation.** La section a deux modules, $I_{Gz}/v_1$ et $I_{Gz}/v_2$ ; pour un acier, on prend le plus petit, $I_{Gz}/\max(v_1, v_2)$.

Un matériau qui résiste mieux en compression qu'en traction, comme la fonte, demande deux vérifications : la fibre tendue avec la résistance en traction, la fibre comprimée avec la résistance en compression.

## La condition de résistance

La contrainte maximale de toute la poutre se trouve dans la section où $|M_{fz}|$ est maximal, sur la fibre la plus éloignée. Elle ne doit pas dépasser la **résistance pratique** $R_{pe}$, quotient de la limite élastique par le coefficient de sécurité $s$ :

$$\sigma_{\max} = \frac{|M_{fz}|_{\max}}{W_{el}} \leq R_{pe} \qquad R_{pe} = \frac{R_e}{s}$$

**Ce que cela représente.**

- **Données.** Acier S235, $R_e = 235$ MPa ; appareil de levage, $s = 3$ (choix pédagogique) ; bras en IPE 180, $\sigma_{\max} \approx 67{,}1$ MPa.
- **Méthode.** $R_{pe} = R_e / s = 235 / 3$.
- **Résultat.** $R_{pe} \approx 78{,}3$ MPa, et $67{,}1 \leq 78{,}3$ : la condition est vérifiée.
- **Interprétation.** Le profilé travaille à $67{,}1/78{,}3 \approx 86$ % de ce qui est permis.

L'effort tranchant $T_y$ est négligé dans ce calcul : il crée une contrainte tangentielle maximale sur la fibre neutre, là où $\sigma$ est nulle, et petite devant $\sigma_{\max}$ dans une poutre longue. Le cours sur le [cisaillement en flexion](cisaillement-flexion.md) la calcule : environ 5,7 MPa dans le bras de la potence, contre 67,1 MPa pour $\sigma_{\max}$.

## Choisir un profilé dans un catalogue

On isole $W_{el}$ dans la condition de résistance. Le profilé doit avoir un module de flexion au moins égal à :

$$W_{el} \geq \frac{|M_{fz}|_{\max}}{R_{pe}}$$

**Ce que cela représente.**

- **Données.** $|M_{fz}|_{\max} = 9\,810\,000$ N·mm, $R_{pe} = 235/3 \approx 78{,}33$ MPa.
- **Méthode.** $W_{el} \geq |M_{fz}|_{\max} / R_{pe} = 9\,810\,000 / (235/3)$, avec la valeur exacte de $R_{pe}$.
- **Résultat.** $W_{el} \geq 125\,234$ mm³, soit environ $125{,}2$ cm³.
- **Interprétation.** On lit le catalogue de haut en bas et l'on prend le premier profilé dont $W_{el}$ dépasse 125,2 cm³ : l'IPE 180.

Voici comment on isole $W_{el}$, étape par étape.

:::: calcul Isoler le module de flexion
- [3] On part de la condition de résistance :

  $$\frac{|M_{fz}|_{\max}}{W_{el}} \leq R_{pe}$$

- [4] On multiplie les deux membres par $W_{el}$, positif : le sens de l'inégalité ne change pas.
- [4] On divise les deux membres par $R_{pe}$, positif : le sens ne change toujours pas.
- [1] Résultat :

  $$W_{el} \geq \frac{|M_{fz}|_{\max}}{R_{pe}}$$

::::

Les valeurs des profilés IPE de ce cours viennent des catalogues [Stad](https://www.stad.fr/types-profils-ipe) et [ArcelorMittal (Orange Book)](https://orangebook.arcelormittal.com/fr/node/6) : IPE 140, 77,3 cm³ ; IPE 160, 108,7 cm³ (arrondi à 109 chez ArcelorMittal) ; IPE 180, 146,3 cm³ ; IPE 200, 194,3 cm³.

![Profilé IPE 180 à l'échelle (h = 180 mm, b = 91 mm, âme de 5,3 mm, semelles de 8 mm, congés non dessinés), âme verticale : la flexion se fait autour de l'axe z du cours, noté y-y dans les catalogues ; à droite, extrait de catalogue de W_el : IPE 140, 77,3 cm³ ; IPE 160, 108,7 cm³ ; IPE 180, 146,3 cm³ ; IPE 200, 194,3 cm³](img/cfl-catalogue.svg)

Attention aux axes : les catalogues appellent y-y l'axe de flexion « forte », âme verticale, qui est notre axe $z$. On lit donc la colonne $W_{el,y}$ du catalogue.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $M_{fz}$ | moment fléchissant (N·m ou N·mm) | $-9\,810$ N·m à l'encastrement du bras |
| $y$ | distance algébrique à la fibre neutre (mm) | 90 mm en haut d'un IPE 180 |
| $\rho$ | rayon de courbure de la fibre neutre (mm) | 200 m pour l'IPE 180 sous 13,83 kN·m |
| $\varepsilon$ | déformation d'une fibre, sans unité | $-4{,}5 \times 10^{-4}$ en haut de cet IPE |
| $\sigma$ | contrainte normale (MPa) | 67,1 MPa en haut du bras |
| $I_{Gz}$ | moment quadratique par rapport à l'axe $(G, \vec{z})$ (mm⁴) | 1 317 cm⁴ pour l'IPE 180 |
| $v$, $v_1$, $v_2$ | distance de $G$ à la fibre la plus éloignée (mm) | $v = 90$ mm pour l'IPE 180 |
| $W_{el}$ | module de flexion, $I_{Gz}/v$ (mm³ ou cm³) | 146,3 cm³ pour l'IPE 180 |
| $R_{pe}$ | résistance pratique, $R_e/s$ (MPa) | 78,3 MPa, S235 avec $s = 3$ |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Efforts tranchants et<br/>moments fléchissants"] --> C["Contraintes normales<br/>en flexion"]
    B["Moments quadratiques :<br/>IGz"] --> C
    H["Navier-Bernoulli,<br/>loi de Hooke"] --> C
    C --> D["Déformée et flèche"]
    C --> E["Flexion et traction,<br/>flexion et torsion (fil 3)"]
```

Ce cours réunit trois outils déjà vus :

- les [efforts tranchants et moments fléchissants](efforts-tranchants-moments-flechissants.md) donnent $|M_{fz}|_{\max}$ et la section où il agit ;
- les [moments quadratiques](moments-quadratiques.md) donnent $I_{Gz}$ et la position de $G$ ;
- les [hypothèses](../fil-1-bases/hypotheses-modele-poutre.md) (Navier-Bernoulli) et la [loi de Hooke](../fil-1-bases/contrainte-deformation-essai-traction.md) donnent $\varepsilon = -y/\rho$ et $\sigma = E\,\varepsilon$.

La relation $1/\rho = M_{fz}/(E\,I_{Gz})$ ouvre le cours sur la [déformée et la flèche](deformee-fleche.md). Dans le fil 3, on ajoute à $\sigma$ de flexion celle de la [traction](../fil-1-bases/traction-compression.md), ou l'on combine $\sigma$ avec le $\tau$ de la [torsion](../fil-1-bases/torsion.md).

# Exemple travaillé

**Choisir le profilé IPE du bras de la potence d'atelier : bras console de longueur $L = 2$ m, palan au bout, $F = 4\,905$ N, acier S235, coefficient de sécurité $s = 3$. On néglige le poids propre du bras.**

**Étape 1, le moment maximal.** On reprend la fonction $M_{fz}(x)$ du cours sur le [torseur de cohésion](../fil-1-bases/torseur-cohesion.md), avec $x$ compté depuis l'encastrement.

:::: calcul Moment fléchissant maximal dans le bras
- [3] On coupe le bras à l'abscisse $x$. La partie II, de $x$ à $L$, ne porte que la charge du palan, $-F\,\vec{y}$, appliquée au bout.
- [4] Le bout est à la distance $L - x$ de $G$, le long de $\vec{x}$ ; le moment en $G$ est le produit vectoriel, avec $\vec{x} \wedge \vec{y} = \vec{z}$ :

  $$(L - x)\,\vec{x} \wedge (-F\,\vec{y}) = -F\,(L - x)\,\vec{z}$$

- [3] Le torseur de cohésion vaut les actions extérieures sur II, donc :

  $$M_{fz}(x) = -F\,(L - x)$$

- [4] Pour $0 \leq x \leq L$, $L - x \geq 0$ et $F > 0$ : $|M_{fz}(x)| = F\,(L - x)$, qui diminue quand $x$ augmente. Le maximum est en $x = 0$, à l'encastrement.
- [2] Application numérique en $x = 0$ :

  $$|M_{fz}(0)| = F\,L = 4\,905 \times 2 = 9\,810 \text{ N·m}$$

- [4] On convertit avec 1 N·m = 1 000 N·mm, pour calculer en N, mm et MPa.
- [1] Résultat :

  $$|M_{fz}|_{\max} = 9\,810 \text{ N·m} = 9\,810\,000 \text{ N·mm}$$

::::

Le poids propre d'un IPE 180, 18,8 kg/m soit environ 184 N/m, ajouterait $q\,L^2/2 \approx 369$ N·m, environ 4 % : on le négligera ici, et l'on vérifiera à l'étape 5 qu'il reste de la marge.

**Étape 2, la résistance pratique.** Avec $R_e = 235$ MPa et $s = 3$ :

$$R_{pe} = \frac{R_e}{s} = \frac{235}{3} \approx 78{,}33 \text{ MPa}$$

**Étape 3, le module de flexion minimal.** On applique $W_{el} \geq |M_{fz}|_{\max}/R_{pe}$ :

$$W_{el} \geq \frac{9\,810\,000}{235/3} \approx 125\,234 \text{ mm}^3 \approx 125{,}2 \text{ cm}^3$$

**Étape 4, le catalogue.** L'IPE 160 a $W_{el} = 108{,}7$ cm³, moins que 125,2 cm³ : il ne convient pas. L'IPE 180 a $W_{el} = 146{,}3$ cm³ : c'est le premier profilé qui convient.

**Étape 5, la vérification.** On calcule la contrainte maximale dans l'IPE 180 :

$$\sigma_{\max} = \frac{|M_{fz}|_{\max}}{W_{el}} = \frac{9\,810\,000}{146\,300} \approx 67{,}1 \text{ MPa}$$

On a bien $67{,}1 \leq 78{,}3$ MPa. Avec le poids propre, on ajoute 369 N·m au moment d'encastrement :

$$\sigma_{\max} = \frac{(9\,810 + 369) \times 1\,000}{146\,300} \approx 69{,}6 \text{ MPa}$$

Or $69{,}6 \leq 78{,}3$ MPa : la condition reste vérifiée. Comme $M_{fz} < 0$, la formule $\sigma = -M_{fz}\,y/I_{Gz}$ donne une traction en haut ($y > 0$) et une compression en bas.

![Bras de la potence, section d'encastrement en IPE 180, M_fz = −9 810 N·m : graphe exact de σ = −M_fz y / I_Gz en fonction de y, même échelle que la section dessinée à gauche ; σ = 67,1 MPa en traction en haut (y = 90 mm), −67,1 MPa en compression en bas (y = −90 mm), nulle sur la fibre neutre ; tirets rouges : Rpe = 78,3 MPa (S235, s = 3)](img/cfl-section-ex.svg)

**Sur le graphe.**

- **Section bleue.** L'IPE 180 est dessiné à la même échelle verticale que le graphe : chaque fibre est en face de sa contrainte.
- **Droite orange.** $\sigma$ varie linéairement de $67{,}1$ MPa en haut à $-67{,}1$ MPa en bas, et s'annule en $G$.
- **Tirets rouges.** $\pm R_{pe} = \pm 78{,}3$ MPa : les deux fibres extrêmes restent à l'intérieur.
- **Interprétation.** Les semelles portent presque toute la contrainte ; l'âme, proche de la fibre neutre, travaille peu.

**Étape 6, et si le palan n'est pas au bout ?** Le palan roule sur le bras. On cherche jusqu'où il pourrait aller si l'on avait pris l'IPE 160.

:::: calcul Position limite du palan avec l'IPE 160
- [3] Palan à la distance $a$ de l'encastrement : comme à l'étape 1, avec $a$ à la place de $L$, $|M_{fz}(0)| = F\,a$, donc $\sigma_{\max} = F\,a/W_{el}$.
- [3] On écrit la condition de résistance :

  $$\frac{F\,a}{W_{el}} \leq R_{pe}$$

- [4] On multiplie les deux membres par $W_{el}/F$, positif : le sens de l'inégalité ne change pas.

  $$a \leq \frac{R_{pe}\,W_{el}}{F}$$

- [2] Application numérique avec l'IPE 160, $W_{el} = 108\,700$ mm³ :

  $$a \leq \frac{78{,}33 \times 108\,700}{4\,905} \approx 1\,736 \text{ mm}$$

- [1] Résultat : avec l'IPE 160, le palan ne doit pas dépasser

  $$a_{\lim} \approx 1{,}74 \text{ m}$$

::::

![Contrainte maximale à l'encastrement du bras en fonction de la position a du palan, graphe exact σ max = F a / W_el pour a de 0 à 2 m, F = 4 905 N : IPE 160 en violet, 90,2 MPa en a = 2 m ; IPE 180 en bleu, 67,1 MPa en a = 2 m ; tirets rouges : Rpe = 78,3 MPa ; l'IPE 160 dépasse Rpe dès a = 1,74 m](img/cfl-graphe-ex.svg)

**Sur le graphe.**

- **Droite violette.** Avec l'IPE 160, $\sigma_{\max}$ dépasse $R_{pe}$ dès que le palan passe $a = 1{,}74$ m, et atteint 90,2 MPa au bout.
- **Droite bleue.** Avec l'IPE 180, $\sigma_{\max}$ reste sous $R_{pe}$ sur toute la longueur : 67,1 MPa au bout.
- **Interprétation.** Le cas le plus défavorable est le palan au bout du bras : c'est lui qui dimensionne.

**Décision : on retient un IPE 180 pour le bras ; il travaille à 67,1 MPa pour 78,3 MPa permis. Il reste à vérifier sa flèche, dans le cours sur la [déformée et la flèche](deformee-fleche.md).**

# Pièges classiques

> **Piège classique** : mélanger les unités. Le moment est souvent en N·m et le catalogue donne $W_{el}$ en cm³ ; on passe tout en N·mm et en mm³ (1 cm³ = 1 000 mm³) pour obtenir des MPa. Oublier un facteur 1 000 donne un profilé 1 000 fois trop petit ou trop gros.

> **Piège n°2** : lire la mauvaise colonne du catalogue. Notre axe $z$ de flexion, âme verticale, est l'axe y-y des catalogues ; la colonne $W_{el,z}$ du catalogue correspond au profilé couché, environ 6,6 fois plus faible pour un IPE 180 (22 cm³ au lieu de 146,3, d'après ArcelorMittal).

> **Piège n°3** : prendre $v = h/2$ pour une section non symétrique. Dans une section en T, $G$ n'est pas au milieu : on calcule $v_1$ et $v_2$ depuis $G$. Pour une fonte, on vérifie la fibre tendue en traction et la fibre comprimée en compression, séparément.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Une règle à plat ou sur chant

Une règle en acier de section 30 × 3 mm est serrée dans un étau ; elle dépasse de 200 mm et l'on appuie à son bout avec une force verticale de $F = 10$ N, vers le bas. Le cours sur les [moments quadratiques](moments-quadratiques.md) a donné $I_{Gz} = 67{,}5$ mm⁴ à plat et $I_{Gz} = 6\,750$ mm⁴ sur chant.

1. Calculer le moment fléchissant au ras de l'étau.
2. Calculer la contrainte maximale, la règle posée à plat ($h = 3$ mm), puis sur chant ($h = 30$ mm).
3. Dans quel rapport sont les deux contraintes ? Comparer au rapport des moments quadratiques.

**Solution**

1. **Moment.** La règle est une console : $M_{fz} = -F\,a = -10 \times 200 = -2\,000$ N·mm, soit $-2$ N·m.
2. **Contraintes.** À plat, $W_{el} = 45$ mm³ et $\sigma_{\max} \approx 44{,}4$ MPa ; sur chant, $W_{el} = 450$ mm³ et $\sigma_{\max} \approx 4{,}44$ MPa.
3. **Rapport.** Les contraintes sont dans le rapport 10, celui des hauteurs ($30/3$) ; les moments quadratiques sont dans le rapport 100.

::: demonstration

**Données.** $F = 10$ N ; $a = 200$ mm ; section $b \times h$ = 30 × 3 mm à plat, 3 × 30 mm sur chant ; $I_{Gz} = 67{,}5$ mm⁴ et $6\,750$ mm⁴.

**On cherche.** $M_{fz}$ à l'encastrement, $\sigma_{\max}$ dans les deux positions et leur rapport.

**Raisonnement.** Démonstration directe : le torseur de cohésion donne le moment, le module de flexion donne la contrainte maximale.

:::: calcul Contraintes dans la règle à plat et sur chant
- [3] On coupe la règle à l'abscisse $x$, comptée depuis l'étau. La partie II ne porte que $-F\,\vec{y}$, à la distance $a - x$ de $G$.
- [4] Son moment en $G$ vaut $(a - x)\,\vec{x} \wedge (-F\,\vec{y}) = -F\,(a - x)\,\vec{z}$, d'où $M_{fz}(x) = -F\,(a - x)$.
- [3] $|M_{fz}(x)| = F\,(a - x)$ est maximal au ras de l'étau, en $x = 0$ :

  $$M_{fz}(0) = -F\,a = -10 \times 200 = -2\,000 \text{ N·mm}$$

- [3] À plat, $v = h/2 = 1{,}5$ mm, donc :

  $$W_{el} = \frac{I_{Gz}}{v} = \frac{67{,}5}{1{,}5} = 45 \text{ mm}^3$$

- [4] On vérifie avec $W_{el} = b\,h^2/6 = 30 \times 3^2/6 = 45$ mm³ : même valeur.
- [2] Contrainte maximale à plat :

  $$\sigma_{\max} = \frac{|M_{fz}|}{W_{el}} = \frac{2\,000}{45} \approx 44{,}4 \text{ MPa}$$

- [3] Sur chant, $v = 15$ mm, et $W_{el} = 6\,750/15 = 450$ mm³, ce que confirme $3 \times 30^2/6 = 450$ mm³.
- [2] Contrainte maximale sur chant :

  $$\sigma_{\max} = \frac{2\,000}{450} \approx 4{,}44 \text{ MPa}$$

- [4] Les contraintes sont en raison inverse des modules ; le rapport des modules vaut :

  $$\frac{W_{\text{chant}}}{W_{\text{plat}}} = \frac{3 \times 30^2/6}{30 \times 3^2/6} = \frac{450}{45} = 10$$

- [4] Celui des moments quadratiques vaut $6\,750/67{,}5 = 100$, soit $10^2$.
- [1] Résultat :

  $$\sigma_{\text{plat}} \approx 44{,}4 \text{ MPa} \qquad \sigma_{\text{chant}} \approx 4{,}44 \text{ MPa} \qquad \frac{\sigma_{\text{plat}}}{\sigma_{\text{chant}}} = 10$$

::::

**Conclusion.** Le moment vaut $-2$ N·m ; la contrainte maximale vaut 44,4 MPa à plat et 4,44 MPa sur chant, 10 fois moins, alors que le moment quadratique est 100 fois plus grand.

:::

```python run
FORCE = 10        # N
REACH = 200       # mm
moment = -FORCE * REACH
print(f"Mfz = {moment} N·mm")
sigmas = []
for name, width, height in (("à plat", 30, 3), ("sur chant", 3, 30)):
    inertia = width * height ** 3 / 12
    modulus = inertia / (height / 2)
    sigma = abs(moment) / modulus
    sigmas.append(sigma)
    print(f"{name} : I = {inertia:.1f} mm4, Wel = {modulus:.0f} mm3, "
          f"sigma max = {sigma:.3g} MPa")
print(f"rapport des contraintes = {sigmas[0] / sigmas[1]:.0f}")
```

![Règle en acier de 30 × 3 mm en porte-à-faux, M_fz = −2 N·m à l'encastrement : graphes exacts de σ = −M_fz y / I_Gz en fonction de y ; à plat (h = 3 mm, violet), σ va de −44,4 MPa à 44,4 MPa sur ±1,5 mm ; sur chant (h = 30 mm, bleu), σ va de −4,4 MPa à 4,4 MPa sur ±15 mm ; rapport 10](img/cfl-graphe-ex1.svg)

**Sur le graphe.**

- **Segment violet.** À plat, la règle n'a que 3 mm de haut : la droite est presque horizontale et monte à 44,4 MPa.
- **Segment bleu.** Sur chant, la droite s'étend sur 30 mm mais reste sous 4,4 MPa.
- **Interprétation.** Les deux droites passent par 0 sur la fibre neutre ; plus la section est haute, plus la pente $\sigma/y$ est faible.

## Exercice 2 — Un support en fonte de section en T

Un support de machine en fonte grise EN-GJL-250 est une poutre sur deux appuis de section en T : une table de 80 × 10 mm et une âme de 10 × 60 mm, soit 70 mm de haut. Son moment quadratique vaut $I_{Gz} \approx 606\,667$ mm⁴ ; la section la plus chargée subit $M_{fz} = +1{,}5$ kN·m.

Valeurs typiques de cette fonte, d'après la norme NF EN 1561 (fiche [KIPP, EN-GJL-250](https://www.kippusa.com/en-us/en-gjl-250)) : résistance à la rupture en traction $R_m = 250$ MPa, en compression $840$ MPa. La fonte est fragile : on prend $s = 4$ (hypothèse de l'exercice) sur ces résistances à la rupture, d'où 62,5 MPa en traction et 210 MPa en compression.

1. Situer $G$ : calculer $v_1$ (fibre du haut) et $v_2$ (fibre du bas), table en haut.
2. Table en haut : calculer les contraintes en haut et en bas. Le support tient-il ?
3. On retourne la section (table en bas). Mêmes questions ; quelle position faut-il choisir ?

**Solution**

1. **Centre de gravité.** Depuis le bas, $y_G = 50$ mm : $v_1 = 20$ mm et $v_2 = 50$ mm.
2. **Table en haut.** $\sigma_{\text{haut}} \approx -49{,}5$ MPa et $\sigma_{\text{bas}} \approx 123{,}6$ MPa : la traction en bas dépasse 62,5 MPa, **le support casse**.
3. **Table en bas.** $\sigma_{\text{haut}} \approx -123{,}6$ MPa (sous 210 MPa en compression) et $\sigma_{\text{bas}} \approx 49{,}5$ MPa (sous 62,5 MPa) : **le support tient**. On place la table du côté tendu.

::: demonstration

**Données.** Table $80 \times 10$ mm, âme $10 \times 60$ mm ; $I_{Gz} \approx 606\,667$ mm⁴ ; $M_{fz} = 1\,500\,000$ N·mm ; limites 62,5 MPa en traction et 210 MPa en compression.

**On cherche.** $v_1$, $v_2$ et les contraintes extrêmes dans les deux positions.

**Raisonnement.** Démonstration directe : le barycentre des deux rectangles donne $G$, puis $\sigma = -M_{fz}\,y/I_{Gz}$ donne chaque fibre extrême.

:::: calcul Contraintes extrêmes dans la section en T
- [3] Table en haut, on mesure les hauteurs depuis le bas. Table : aire $800$ mm², centre à 65 mm ; âme : aire $600$ mm², centre à 30 mm. Le centre de gravité est le barycentre des centres pondérés par les aires :

  $$y_G = \frac{800 \times 65 + 600 \times 30}{800 + 600} = \frac{70\,000}{1\,400} = 50 \text{ mm}$$

- [4] Donc $v_2 = 50$ mm jusqu'en bas et $v_1 = 70 - 50 = 20$ mm jusqu'en haut.
- [3] Fibre du haut, $y = v_1 = 20$ mm :

  $$\sigma_{\text{haut}} = -\frac{M_{fz}\,v_1}{I_{Gz}} = -\frac{1\,500\,000 \times 20}{606\,667} \approx -49{,}5 \text{ MPa}$$

- [3] Fibre du bas, $y = -v_2 = -50$ mm :

  $$\sigma_{\text{bas}} = -\frac{M_{fz} \times (-v_2)}{I_{Gz}} = \frac{1\,500\,000 \times 50}{606\,667} \approx 123{,}6 \text{ MPa}$$

- [4] $123{,}6 > 62{,}5$ MPa : la fibre du bas, tendue, dépasse la limite en traction.
- [3] Table en bas, la section est retournée autour du même axe : $I_{Gz}$ ne change pas, mais $v_1 = 50$ mm et $v_2 = 20$ mm. Les valeurs s'échangent :

  $$\sigma_{\text{haut}} = -\frac{M_{fz}\,v_1}{I_{Gz}} = -\frac{1\,500\,000 \times 50}{606\,667} \approx -123{,}6 \text{ MPa} \qquad \sigma_{\text{bas}} = \frac{M_{fz}\,v_2}{I_{Gz}} = \frac{1\,500\,000 \times 20}{606\,667} \approx 49{,}5 \text{ MPa}$$

- [4] $|-123{,}6| = 123{,}6 \leq 210$ MPa en compression et $49{,}5 \leq 62{,}5$ MPa en traction : les deux vérifications passent.
- [1] Résultat :

  $$\text{table en haut : } \sigma_{\text{bas}} \approx 123{,}6 \text{ MPa} > 62{,}5 \qquad \text{table en bas : } \sigma_{\text{bas}} \approx 49{,}5 \text{ MPa} \leq 62{,}5$$

::::

**Conclusion.** $v_1 = 20$ mm et $v_2 = 50$ mm ; table en haut, la fibre tendue atteint 123,6 MPa et le support casse ; table en bas, 123,6 MPa en compression et 49,5 MPa en traction restent sous 210 MPa et 62,5 MPa : on monte le T renversé.

:::

```python run
MOMENT = 1.5e6                     # N·mm
SAFETY = 4
R_TENSION = 250 / SAFETY           # MPa
R_COMPRESSION = 840 / SAFETY       # MPa
FLANGE_WIDTH, FLANGE_THICKNESS = 80, 10   # mm
WEB_THICKNESS, WEB_HEIGHT = 10, 60        # mm
HEIGHT = WEB_HEIGHT + FLANGE_THICKNESS    # mm
flange_area = FLANGE_WIDTH * FLANGE_THICKNESS
flange_centre = HEIGHT - FLANGE_THICKNESS / 2   # height from bottom, mm
web_area = WEB_THICKNESS * WEB_HEIGHT
web_centre = WEB_HEIGHT / 2
area = flange_area + web_area
y_g = (flange_area * flange_centre + web_area * web_centre) / area
inertia = (FLANGE_WIDTH * FLANGE_THICKNESS ** 3 / 12
           + flange_area * (flange_centre - y_g) ** 2
           + WEB_THICKNESS * WEB_HEIGHT ** 3 / 12
           + web_area * (web_centre - y_g) ** 2)
print(f"yG = {y_g:.0f} mm, IGz = {inertia:.0f} mm4")
for name, v_top, v_bottom in (("table en haut", HEIGHT - y_g, y_g),
                              ("table en bas", y_g, HEIGHT - y_g)):
    top = -MOMENT * v_top / inertia
    bottom = MOMENT * v_bottom / inertia
    ok = bottom <= R_TENSION and -top <= R_COMPRESSION
    print(f"{name} : haut {top:.1f} MPa, bas {bottom:.1f} MPa, "
          f"{'tient' if ok else 'casse'}")
```

![Support en fonte EN-GJL-250, section en T (table 80 × 10 mm, âme 10 × 60 mm, I_Gz = 606 667 mm⁴) sous M_fz = +1,5 kN·m, dessin à l'échelle et graphes exacts de σ ; en haut, table en haut (v = 20 mm en haut, 50 mm en bas) : −49,5 MPa en haut, +123,6 MPa en bas, au-delà de la limite en traction 62,5 MPa ; en bas, T renversé : −123,6 MPa en haut, +49,5 MPa en bas, sous la limite](img/cfl-ex2.svg)

**Sur le schéma.**

- **Section du haut.** Table en haut, la fibre tendue est la plus éloignée de $G$ (50 mm) : $+123{,}6$ MPa, au-delà des tirets orange.
- **Section du bas.** T renversé, la fibre tendue est à 20 mm de $G$ : $+49{,}5$ MPa, sous la limite.
- **Interprétation.** Pour une fonte, on met la fibre la plus éloignée du côté comprimé, puisque la fonte résiste environ 3 fois mieux en compression.

## Exercice 3 — La poutre du pont roulant (exercice pivot : choisir le profilé IPE d'une poutre fléchie)

La poutre principale d'un pont roulant d'atelier a une portée de 6 m, articulée en $A$ et en appui simple en $B$. Elle porte son poids propre et ses équipements, répartis, $q = 0{,}5$ kN/m, et le palan au milieu $C$, $P = 10$ kN. Le cours sur les [efforts tranchants et moments fléchissants](efforts-tranchants-moments-flechissants.md) a donné le moment maximal au milieu : $M_{fz} = 17{,}25$ kN·m.

![Montage de l'exercice pivot : poutre principale d'un pont roulant, portée de 6 m sur deux appuis A et B, charge répartie q = 0,5 kN/m sur toute la longueur et palan P = 10 kN au milieu C (3 m de chaque appui)](img/cfl-montage.svg)

La poutre est en acier S235. Pour une poutre de charpente, on prend ici $s = 1{,}5$ (hypothèse de l'exercice, sans les coefficients détaillés de l'Eurocode 3).

1. Retrouver $|M_{fz}|_{\max}$ à partir de $q$, $P$ et $L$.
2. Calculer $R_{pe}$ et le module de flexion minimal.
3. Choisir l'IPE dans le catalogue (140 : 77,3 cm³ ; 160 : 108,7 cm³ ; 180 : 146,3 cm³ ; 200 : 194,3 cm³) et calculer la contrainte maximale.

**Solution**

1. **Moment.** $M_{\max} = q\,L^2/8 + P\,L/4 = 2{,}25 + 15 = 17{,}25$ kN·m, au milieu.
2. **Module minimal.** $R_{pe} = 235/1{,}5 \approx 156{,}7$ MPa, d'où $W_{el} \geq 110\,106$ mm³ $\approx 110{,}1$ cm³.
3. **Choix.** L'IPE 160 (108,7 cm³) manque de peu ; l'**IPE 180** convient, avec $\sigma_{\max} \approx 117{,}9$ MPa.

::: demonstration

**Données.** $L = 6$ m ; $q = 0{,}5$ kN/m ; $P = 10$ kN au milieu ; $R_e = 235$ MPa ; $s = 1{,}5$.

**On cherche.** $|M_{fz}|_{\max}$, le $W_{el}$ minimal, le profilé et $\sigma_{\max}$.

**Raisonnement.** Démonstration directe : on additionne les moments au milieu des deux charges, puis la condition de résistance donne le module de flexion minimal.

:::: calcul Choix du profilé de la poutre du pont roulant
- [3] Par symétrie, chaque appui porte la moitié de la charge totale, $(q\,L + P)/2$. Au milieu, le moment de la charge répartie seule est $q\,L^2/8$ et celui du palan seul est $P\,L/4$ (cours précédent) ; par superposition, on additionne les effets des deux charges :

  $$M_{\max} = \frac{q\,L^2}{8} + \frac{P\,L}{4} = \frac{0{,}5 \times 6^2}{8} + \frac{10 \times 6}{4}$$

- [4] Application numérique : $18/8 = 2{,}25$ et $60/4 = 15$, donc $M_{\max} = 17{,}25$ kN·m $= 17\,250\,000$ N·mm.
- [3] Résistance pratique :

  $$R_{pe} = \frac{R_e}{s} = \frac{235}{1{,}5} \approx 156{,}7 \text{ MPa}$$

- [3] Module de flexion minimal, isolé comme dans « Choisir un profilé dans un catalogue » :

  $$W_{el} \geq \frac{|M_{fz}|_{\max}}{R_{pe}} = \frac{17\,250\,000}{235/1{,}5} \approx 110\,106 \text{ mm}^3$$

- [4] Soit 110,1 cm³ ; l'IPE 160 n'a que 108,7 cm³, et sa contrainte serait $17\,250\,000/108\,700 \approx 158{,}7$ MPa $> 156{,}7$ MPa.
- [2] L'IPE 180 a $W_{el} = 146{,}3$ cm³ $\geq 110{,}1$ cm³ ; sa contrainte maximale vaut :

  $$\sigma_{\max} = \frac{17\,250\,000}{146\,300} \approx 117{,}9 \text{ MPa}$$

- [4] $M_{fz} > 0$ au milieu : d'après $\sigma = -M_{fz}\,y/I_{Gz}$, le haut est comprimé et le bas tendu.
- [1] Résultat :

  $$W_{el} \geq 110{,}1 \text{ cm}^3 \qquad \text{IPE 180} \qquad \sigma_{\max} \approx 117{,}9 \text{ MPa} \leq 156{,}7 \text{ MPa}$$

::::

**Conclusion.** $|M_{fz}|_{\max} = 17{,}25$ kN·m ; il faut $W_{el} \geq 110{,}1$ cm³ ; l'IPE 160 est juste insuffisant et l'on choisit l'IPE 180, où $\sigma_{\max} \approx 117{,}9$ MPa reste sous $R_{pe} \approx 156{,}7$ MPa.

:::

```python run
SPAN = 6.0          # m
LOAD_Q = 0.5        # kN/m
LOAD_P = 10.0       # kN
YIELD = 235         # MPa
SAFETY = 1.5
CATALOGUE = {"IPE 140": 77.3e3, "IPE 160": 108.7e3,
             "IPE 180": 146.3e3, "IPE 200": 194.3e3}   # mm3
moment = (LOAD_Q * SPAN ** 2 / 8 + LOAD_P * SPAN / 4) * 1e6   # N·mm
rpe = YIELD / SAFETY
w_min = moment / rpe
print(f"Mmax = {moment / 1e6:.2f} kN·m, Rpe = {rpe:.1f} MPa")
print(f"Wel mini = {w_min / 1e3:.1f} cm3")
for name, modulus in CATALOGUE.items():
    sigma = moment / modulus
    verdict = "convient" if sigma <= rpe else "ne convient pas"
    print(f"{name} : sigma max = {sigma:.1f} MPa, {verdict}")
```

![Poutre du pont roulant en IPE 180, section du milieu, M_fz = +17,25 kN·m : graphe exact de σ = −M_fz y / I_Gz en fonction de y, même échelle que la section ; −117,9 MPa en compression en haut (y = 90 mm), 117,9 MPa en traction en bas (y = −90 mm) ; tirets rouges : Rpe = 156,7 MPa (S235, s = 1,5)](img/cfl-graphe-ex3.svg)

**Sur le graphe.**

- **Droite orange.** Au milieu de la poutre, $\sigma$ va de $-117{,}9$ MPa en haut (compression) à $117{,}9$ MPa en bas (traction).
- **Tirets rouges.** $\pm R_{pe} = \pm 156{,}7$ MPa : il reste une marge d'environ 25 %.
- **Interprétation.** Le signe est l'inverse de celui du bras de la potence : poutre sur deux appuis, $M_{fz} > 0$, compression en haut.

**Décision : on retient un IPE 180 pour la poutre du pont roulant ; il travaille à 117,9 MPa pour 156,7 MPa permis. Sa flèche sera vérifiée dans le cours sur la [déformée et la flèche](deformee-fleche.md) : avec la limite $L/500 = 12$ mm, l'IPE 180 fléchit de 19,3 mm, et c'est la rigidité qui imposera l'IPE 220.**

# Ce qu'il faut retenir

- En flexion, les fibres d'un côté s'allongent, celles de l'autre se raccourcissent ; la fibre neutre garde sa longueur et passe par $G$.
- Déformation d'une fibre (Navier-Bernoulli) :
  - $\boldsymbol{\varepsilon = -y/\rho}$
- Contrainte normale, linéaire en $y$ :
  - $\boldsymbol{\sigma = -M_{fz}\,y / I_{Gz}}$
- Courbure de la poutre :
  - $\boldsymbol{1/\rho = M_{fz} / (E\,I_{Gz})}$
- Contrainte maximale et module de flexion :
  - $\boldsymbol{\sigma_{\max} = |M_{fz}|_{\max} / W_{el}}$
  - $\boldsymbol{W_{el} = I_{Gz} / v}$
- Rectangle :
  - $\boldsymbol{W_{el} = b\,h^2 / 6}$
- Condition de résistance et choix du profilé :
  - $\boldsymbol{\sigma_{\max} \leq R_{pe}}$
  - $\boldsymbol{W_{el} \geq |M_{fz}|_{\max} / R_{pe}}$
- Section non symétrique : on calcule $v_1$ et $v_2$ depuis $G$ ; pour une fonte, on vérifie la traction et la compression séparément.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Calculer la contrainte en un point | $\sigma = -M_{fz}\,y/I_{Gz}$ | Les formules |
| Trouver la contrainte maximale | $\sigma_{\max} = \lvert M_{fz}\rvert_{\max}/W_{el}$ | Les formules |
| Calculer le module de flexion d'un rectangle | $W_{el} = b\,h^2/6$ | Exercice 1 |
| Choisir un profilé | $W_{el} \geq \lvert M_{fz}\rvert_{\max}/R_{pe}$, puis catalogue | Exemple travaillé |
| Traiter une section en T | $v_1 \neq v_2$, deux contraintes extrêmes | Exercice 2 |
| Savoir quel côté est tendu | signe de $-M_{fz}\,y$ | Exercice 3 |
| Préparer le calcul de la flèche | $1/\rho = M_{fz}/(E\,I_{Gz})$ | Les formules |

# Ressources et liens

- [YouTube — contrainte normale en flexion simple, cours de RDM](https://www.youtube.com/results?search_query=contrainte+normale+flexion+simple+rdm+cours)
- [YouTube — choisir un profilé IPE en flexion, module de flexion](https://www.youtube.com/results?search_query=choix+profil%C3%A9+IPE+flexion+module+de+flexion)
- [YouTube — fibre neutre et répartition des contraintes en flexion](https://www.youtube.com/results?search_query=fibre+neutre+r%C3%A9partition+contraintes+flexion)
- [Stad — caractéristiques des profilés IPE](https://www.stad.fr/types-profils-ipe)
- [ArcelorMittal — Orange Book, poutrelles IPE](https://orangebook.arcelormittal.com/fr/node/6)
- [KIPP — fonte grise EN-GJL-250](https://www.kippusa.com/en-us/en-gjl-250)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
