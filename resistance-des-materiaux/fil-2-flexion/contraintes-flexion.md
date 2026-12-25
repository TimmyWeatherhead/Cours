---
id: Timmy-RDM-FLX-CFLE-002
titre: Contraintes normales en flexion : choisir un profilé
niveau: avance
classe: BAC+1
tags: [but-gmp, R2.02, flexion, contrainte normale, fibre neutre, module de flexion, condition de résistance, profilé]
metiers: [Conception mécanique et calcul]
ordre: 3
resume: Quand une poutre plie, un côté s'allonge et l'autre se raccourcit. Entre les deux, une fibre garde sa longueur. La contrainte normale grandit avec la distance à cette fibre neutre. Ce cours montre comment la calculer, comment la comparer à ce que la matière supporte, puis comment choisir un profilé dans un catalogue.
---

> **Fil rouge 2 (flexion)** · **Vient de** : [efforts tranchants et moments fléchissants](efforts-tranchants-moments-flechissants.md), [moments quadratiques](moments-quadratiques.md), [hypothèses (Navier-Bernoulli)](../fil-1-bases/hypotheses-modele-poutre.md) · **Sert à** : [cisaillement en flexion](cisaillement-flexion.md), [déformée et flèche](deformee-fleche.md), flexion et traction, flexion et torsion (fil 3)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R3.02 « Dimensionnement des Structures », point « Dimensionner en sollicitation simple de flexion », vue en 2e année ; ce cours la prépare dès la 1re année ; repère : fiche F112 « RDM » du PPN du DUT GMP 2010

**À la fin de ce cours, vous saurez :**

- dire quel côté d'une poutre est tendu et quel côté est comprimé (exercices 1, 5 et 6) ;
- calculer la contrainte normale en un point d'une section (exercices 1 à 3) ;
- vérifier une poutre avec la condition de résistance (exercices 3 à 5) ;
- choisir un profilé dans un catalogue (exercice 6) ;
- trouver les dimensions d'une section rectangulaire (exercices 4 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

Quelle poutrelle faut-il commander pour le bras de la potence ? Trop petite, elle se déforme pour de bon. Trop grosse, elle coûte et pèse pour rien. Ce cours permet de choisir.

## Une poutre qui plie

Le bras de la potence d'atelier porte le palan à son extrémité ; la poutre d'un pont roulant porte le sien en son milieu. Ces deux poutres plient : on dit qu'elles sont **fléchies**.

Le cours sur les [efforts tranchants et les moments fléchissants](efforts-tranchants-moments-flechissants.md) donne, en chaque section, l'effort tranchant $T_y$ et le moment fléchissant $M_{fz}$. Une portion de poutre est en **flexion pure** quand le [torseur de cohésion](../fil-1-bases/torseur-cohesion.md) s'y réduit au seul moment fléchissant :

$$\{\mathcal{T}_{\text{coh}}\}_G = \left\{\begin{array}{cc} 0 & 0 \\ 0 & 0 \\ 0 & M_{fz} \end{array}\right\}_{(G,\vec{x},\vec{y},\vec{z})}$$

Quand $T_y$ n'est pas nul, on parle de **flexion simple**. Ce cours calcule la contrainte due à $M_{fz}$. Celle due à $T_y$, beaucoup plus petite dans une poutre longue, est traitée dans le cours sur le [cisaillement en flexion](cisaillement-flexion.md).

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

> **À retenir** : en flexion, la contrainte normale est **nulle sur la fibre neutre, qui passe par G**, et **maximale sur les fibres les plus éloignées**. On choisit le profilé par son module de flexion : $W_{el} \geq |M_{fz}|_{\max} / R_{pe}$.

::: facile
Une fibre allongée est tendue.
Une fibre raccourcie est comprimée.
Plus la fibre est loin du milieu, plus la contrainte est grande.
Le milieu travaille peu.
On met donc la matière loin du milieu : profilé en I.
:::

## Choisir un profilé dans un catalogue

Le bureau d'études ne calcule pas la forme de la poutre : il la choisit le plus souvent dans un **catalogue de profilés**. IPE désigne des poutrelles en I ; HEA, des poutrelles en H, plus larges ; UPN, des profilés en U. Chaque ligne du catalogue donne les dimensions du profilé et son **module de flexion** $W_{el}$, en cm³.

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

::: demonstration La déformation d'une fibre

**Données.** Un tronçon de longueur $dx$, dont les deux sections restent planes. L'une tourne de l'angle $d\theta$ par rapport à l'autre ; $\rho$ est le rayon de courbure de la fibre neutre.

**On cherche.** La déformation $\varepsilon$ de la fibre à la hauteur $y$.

**Raisonnement.** Démonstration directe : on compare la longueur de l'arc à la hauteur $y$ avec celle de la fibre neutre.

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

**Conclusion.** $\varepsilon$ est sans unité, avec $y$ et $\rho$ dans la même unité de longueur. Elle est proportionnelle à la distance à la fibre neutre.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Constatations expérimentales et conséquences », p. 27](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf)

:::

## La contrainte normale par la loi de Hooke

Chaque fibre est tendue ou comprimée dans sa direction, comme une petite éprouvette de traction. Le matériau reste élastique : la [loi de Hooke](../fil-1-bases/contrainte-deformation-essai-traction.md) $\sigma = E\,\varepsilon$ s'applique fibre par fibre :

$$\sigma = E\,\varepsilon = -\frac{E\,y}{\rho}$$

**Ce que cela représente.**

- **Données.** Acier, $E = 210\,000$ MPa ; fibre du haut de l'IPE 180, $\varepsilon = -4{,}5 \times 10^{-4}$.
- **Méthode.** On multiplie : $\sigma = E\,\varepsilon = 210\,000 \times (-4{,}5 \times 10^{-4})$.
- **Résultat.** $\sigma = -94{,}5$ MPa : la fibre du haut est comprimée.
- **Interprétation.** Le rayon $\rho$ est difficile à mesurer ; on va l'exprimer avec le moment fléchissant, que l'on sait calculer.

::: demonstration La contrainte dans une fibre

**Données.** Chaque fibre est tirée ou comprimée selon $\vec{x}$ seulement ; le matériau est élastique, de module $E$ ; $\varepsilon = -y / \rho$.

**On cherche.** La contrainte $\sigma$ à la hauteur $y$.

**Raisonnement.** Démonstration directe : on remplace $\varepsilon$ dans la loi de Hooke.

:::: calcul Remplacer la déformation
- [3] Loi de Hooke dans une fibre :

  $$\sigma = E\,\varepsilon$$

- [4] On remplace $\varepsilon$ par $-y / \rho$. $E$ et $\rho$ sont les mêmes pour toutes les fibres de la section.
- [1] Résultat :

  $$\sigma = -\frac{E\,y}{\rho}$$

::::

**Conclusion.** Avec $E$ en MPa, et $y$ et $\rho$ en mm, $\sigma$ est en MPa. Ce résultat cesse d'être vrai dès qu'une fibre dépasse la limite élastique.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Constatations expérimentales et conséquences », p. 27](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf)

:::

## La relation fondamentale de la flexion

On relie la contrainte au moment fléchissant en écrivant que les petites forces $\sigma\,dS$ de la section forment le torseur de cohésion. On obtient la formule centrale du cours :

$$\sigma = -\frac{M_{fz}\,y}{I_{Gz}}$$

**Ce que cela représente.**

- **Données.** Un IPE 180, $I_{Gz} = 1\,317$ cm⁴ $= 13\,170\,000$ mm⁴, sous $M_{fz} = 13{,}83$ kN·m $= 13\,830\,000$ N·mm ; fibre du haut, $y = 90$ mm.
- **Méthode.** $\sigma = -M_{fz}\,y / I_{Gz} = -13\,830\,000 \times 90 / 13\,170\,000$.
- **Résultat.** $\sigma \approx -94{,}5$ MPa : c'est le moment qui courbe l'IPE 180 avec $\rho = 200$ m.
- **Interprétation.** Pour $M_{fz} > 0$, le haut ($y > 0$) est comprimé et le bas tendu ; pour $M_{fz} < 0$, comme dans le bras de la potence, c'est l'inverse.

::: demonstration La contrainte normale de flexion

**Données.** Section droite de centre de gravité $G$, symétrique par rapport au plan $(G, \vec{x}, \vec{y})$. Flexion pure : $N = 0$ et seul $M_{fz}$ est non nul. En chaque point, $\sigma = -E\,y/\rho$, avec $y$ mesuré depuis la fibre neutre.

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

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Relation contrainte-moment fléchissant », p. 27-28](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf)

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

Pour une section rectangulaire de largeur $b$ et de hauteur $h$, on part de $I_{Gz} = b\,h^3/12$ et de $v = h/2$.

::: demonstration La contrainte maximale et le module d'un rectangle

**Données.** $\sigma = -M_{fz}\,y / I_{Gz}$ ; la fibre la plus éloignée de $G$ est à la distance $v$, donc $|y| \le v$.

**On cherche.** La plus grande valeur de $|\sigma|$ dans la section, puis $W_{el}$ pour un rectangle $b \times h$.

**Raisonnement.** Démonstration directe : $|\sigma| = |M_{fz}|\,|y| / I_{Gz}$ croît avec $|y|$, donc $\sigma_{\max} = |M_{fz}|\,v / I_{Gz}$. On pose $W_{el} = I_{Gz} / v$ et l'on calcule ce quotient.

:::: calcul Module de flexion d'un rectangle
- [3] On écrit la définition du module de flexion :

  $$W_{el} = \frac{I_{Gz}}{v} = \frac{b\,h^3/12}{h/2}$$

- [4] Diviser par $h/2$, c'est multiplier par son inverse, $2/h$ :

  $$W_{el} = \frac{b\,h^3}{12} \times \frac{2}{h} = \frac{2\,b\,h^3}{12\,h}$$

- [4] On simplifie : $h^3/h = h^2$ et $2/12 = 1/6$.
- [1] Résultat :

  $$W_{el} = \frac{b\,h^2}{6}$$

::::

**Conclusion.** $\sigma_{\max} = |M_{fz}| / W_{el}$, en MPa avec des N·mm et des mm³ ; pour un rectangle, $W_{el} = b\,h^2 / 6$.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Relation contrainte-moment fléchissant », p. 28](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) pour la contrainte et le moment quadratique du rectangle ; le quotient est calculé pour ce cours.

:::

La hauteur $h$ est au carré : une règle posée sur chant résiste bien mieux qu'à plat (exercice 2).

## Une section non symétrique

Dans une section en T, $G$ n'est pas au milieu de la hauteur. La fibre du haut est à la distance $v_1$ de $G$. Celle du bas est à la distance $v_2$, différente de $v_1$. Les deux contraintes extrêmes sont différentes :

$$\sigma_{\text{haut}} = -\frac{M_{fz}\,v_1}{I_{Gz}} \qquad \sigma_{\text{bas}} = \frac{M_{fz}\,v_2}{I_{Gz}}$$

**Ce que cela représente.**

- **Données.** Section en T de l'exercice 3 : $I_{Gz} \approx 606\,667$ mm⁴, $v_1 = 20$ mm, $v_2 = 50$ mm ; $M_{fz} = 1\,000\,000$ N·mm.
- **Méthode.** $\sigma_{\text{haut}} = -M_{fz}\,v_1/I_{Gz} = -1\,000\,000 \times 20 / 606\,667$ et $\sigma_{\text{bas}} = M_{fz}\,v_2/I_{Gz} = 1\,000\,000 \times 50 / 606\,667$.
- **Résultat.** $\sigma_{\text{haut}} \approx -33{,}0$ MPa et $\sigma_{\text{bas}} \approx 82{,}4$ MPa.
- **Interprétation.** La section a deux modules, $I_{Gz}/v_1$ et $I_{Gz}/v_2$ ; pour un acier, on prend le plus petit, $I_{Gz}/\max(v_1, v_2)$.

Un matériau qui résiste mieux en compression qu'en traction, comme la fonte, demande deux vérifications. On compare la fibre tendue à la résistance en traction, et la fibre comprimée à la résistance en compression.

::: demonstration Deux fibres extrêmes, deux contraintes

**Données.** $\sigma(y) = -M_{fz}\,y / I_{Gz}$ ; le haut est en $y = v_1$ et le bas en $y = -v_2$.

**On cherche.** Les contraintes en haut et en bas.

**Raisonnement.** Démonstration directe : on remplace $y$ par sa valeur sur chaque face.

:::: calcul Remplacer y sur les deux faces
- [3] En haut, $y = v_1$ :

  $$\sigma_{\text{haut}} = -\frac{M_{fz}\,v_1}{I_{Gz}}$$

- [4] En bas, $y = -v_2$ : les deux signes moins se compensent.
- [1] Résultat :

  $$\sigma_{\text{bas}} = \frac{M_{fz}\,v_2}{I_{Gz}}$$

::::

**Conclusion.** Les deux contraintes, en MPa, sont de signes contraires. Leur rapport, en valeur absolue, est $v_1 / v_2$.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Relation contrainte-moment fléchissant », p. 28](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) pour la formule de départ.

:::

## La condition de résistance

La contrainte maximale de toute la poutre se trouve dans la section où $|M_{fz}|$ est maximal, sur la fibre la plus éloignée. Elle ne doit pas dépasser la **résistance pratique** $R_{pe}$, quotient de la limite élastique par le coefficient de sécurité $s$ :

$$\sigma_{\max} = \frac{|M_{fz}|_{\max}}{W_{el}} \leq R_{pe} \qquad R_{pe} = \frac{R_e}{s}$$

**Ce que cela représente.**

- **Données.** Acier S235, $R_e = 235$ MPa ; appareil de levage, $s = 3$ (choix pédagogique) ; bras en IPE 180, $\sigma_{\max} \approx 67{,}1$ MPa.
- **Méthode.** $R_{pe} = R_e / s = 235 / 3$.
- **Résultat.** $R_{pe} \approx 78{,}3$ MPa, et $67{,}1 \leq 78{,}3$ : la condition est vérifiée.
- **Interprétation.** Le profilé travaille à $67{,}1/78{,}3 \approx 86$ % de ce qui est permis.

::: demonstration Une seule fibre à vérifier

**Données.** Une poutre de section constante ; dans chaque section, $\sigma_{\max}(x) = |M_{fz}(x)| / W_{el}$. L'essai de traction donne la limite élastique $R_e$ ; on choisit un coefficient de sécurité $s$.

**On cherche.** Une condition pour que toute la poutre reste élastique, avec la marge $s$.

**Raisonnement.** Démonstration directe : on cherche la fibre la plus chargée de la poutre et l'on impose que sa contrainte, multipliée par $s$, ne dépasse pas $R_e$.

:::: calcul De la limite élastique à la condition
- [4] $W_{el}$ est le même partout : la plus grande contrainte est dans la section où $|M_{fz}|$ est maximal.
- [3] On impose la marge :

  $$s \times \frac{|M_{fz}|_{\max}}{W_{el}} \le R_e$$

- [4] On divise les deux membres par $s$, positif, et on note $R_{pe} = R_e / s$.
- [1] Résultat :

  $$\frac{|M_{fz}|_{\max}}{W_{el}} \le R_{pe}$$

::::

**Conclusion.** Si cette fibre respecte la condition, en MPa, toutes les autres la respectent aussi. Pour un matériau fragile, on part de la résistance à la rupture au lieu de $R_e$.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Critère de dimensionnement », p. 30](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf)

:::

**Ce que ce calcul oublie.** Une poutre longue et mince peut se coucher de côté avant d'atteindre $R_{pe}$ : c'est le **déversement**. Un trou ou un angle vif augmente la contrainte près de lui. Ces vérifications viennent en plus.

L'effort tranchant $T_y$ est négligé dans ce calcul. Il crée une contrainte tangentielle, maximale près de la fibre neutre, là où $\sigma$ est nulle, et petite devant $\sigma_{\max}$ dans une poutre longue. Le cours sur le [cisaillement en flexion](cisaillement-flexion.md) la calcule : environ 5,7 MPa dans le bras de la potence, contre 67,1 MPa pour $\sigma_{\max}$.

## Choisir un profilé dans un catalogue

On isole $W_{el}$ dans la condition de résistance. Le profilé doit avoir un module de flexion au moins égal à :

$$W_{el} \geq \frac{|M_{fz}|_{\max}}{R_{pe}}$$

**Ce que cela représente.**

- **Données.** $|M_{fz}|_{\max} = 9\,810\,000$ N·mm, $R_{pe} = 235/3 \approx 78{,}33$ MPa.
- **Méthode.** $W_{el} \geq |M_{fz}|_{\max} / R_{pe} = 9\,810\,000 / (235/3)$, avec la valeur exacte de $R_{pe}$.
- **Résultat.** $W_{el} \geq 125\,234$ mm³, soit environ $125{,}2$ cm³.
- **Interprétation.** On lit le catalogue de haut en bas et l'on prend le premier profilé dont $W_{el}$ dépasse 125,2 cm³ : l'IPE 180.

::: demonstration Isoler le module de flexion

**Données.** La condition de résistance ; $|M_{fz}|_{\max}$, $W_{el}$ et $R_{pe}$ sont positifs.

**On cherche.** La plus petite valeur permise de $W_{el}$.

**Raisonnement.** Démonstration directe : on multiplie, puis on divise les deux membres par des nombres positifs.

:::: calcul Isoler le module de flexion
- [3] On part de la condition de résistance :

  $$\frac{|M_{fz}|_{\max}}{W_{el}} \leq R_{pe}$$

- [4] On multiplie les deux membres par $W_{el}$, positif : le sens de l'inégalité ne change pas.
- [4] On divise les deux membres par $R_{pe}$, positif : le sens ne change toujours pas.
- [1] Résultat :

  $$W_{el} \geq \frac{|M_{fz}|_{\max}}{R_{pe}}$$

::::

**Conclusion.** Des N·mm divisés par des MPa donnent des mm³ ; on divise par 1 000 pour comparer aux cm³ du catalogue.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Critère de dimensionnement », p. 30](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) pour la condition de départ.

:::

Les valeurs des profilés de ce cours viennent des catalogues [Stad](https://www.stad.fr/types-profils-ipe) et [ArcelorMittal (Orange Book)](https://orangebook.arcelormittal.com/fr/node/6) :

- IPE 140 : 77,3 cm³ ;
- IPE 160 : 108,7 cm³ (arrondi à 109 chez ArcelorMittal) ;
- IPE 180 : 146,3 cm³ ;
- IPE 200 : 194,3 cm³.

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

Le poids propre d'un IPE 180, 18,8 kg/m soit environ 184 N/m, ajouterait $q\,L^2/2 \approx 369$ N·m, environ 4 %. On le néglige ici. L'étape 5 vérifiera qu'il reste de la marge.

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
- **Interprétation.** Les semelles portent la plus grande part du moment ; le milieu de l'âme, proche de la fibre neutre, travaille peu.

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

  $$a_{\lim} \approx 1{,}736 \text{ m}$$

::::

Une limite à ne pas dépasser s'arrondit vers le bas : on placerait la butée à 1,73 m.

![Contrainte maximale à l'encastrement du bras en fonction de la position a du palan, graphe exact σ max = F a / W_el pour a de 0 à 2 m, F = 4 905 N : IPE 160 en violet, 90,2 MPa en a = 2 m ; IPE 180 en bleu, 67,1 MPa en a = 2 m ; tirets rouges : Rpe = 78,3 MPa ; l'IPE 160 dépasse Rpe dès a = 1,736 m](img/cfl-graphe-ex.svg)

**Sur le graphe.**

- **Droite violette.** Avec l'IPE 160, $\sigma_{\max}$ dépasse $R_{pe}$ dès que le palan passe $a = 1{,}736$ m, et atteint 90,2 MPa au bout.
- **Droite bleue.** Avec l'IPE 180, $\sigma_{\max}$ reste sous $R_{pe}$ sur toute la longueur : 67,1 MPa au bout.
- **Interprétation.** Le cas le plus défavorable est le palan au bout du bras : c'est lui qui dimensionne.

**Décision : on retient un IPE 180 pour le bras ; il travaille à 67,1 MPa pour 78,3 MPa permis. Il reste à vérifier sa flèche, dans le cours sur la [déformée et la flèche](deformee-fleche.md).**

# Pièges classiques

> **Piège classique** : mélanger les unités. **Copie fautive :** « $\sigma_{\max} = 9\,810 / 146{,}3 \approx 67{,}1$, donc 67,1 Pa ». **Diagnostic :** des N·m divisés par des cm³ ne donnent pas des pascals. **Correction :** on passe en N·mm et en mm³ : $9\,810\,000 / 146\,300 \approx 67{,}1$ MPa.

> **Piège n°2** : lire la mauvaise colonne du catalogue. **Copie fautive :** « IPE 180 debout : 22 cm³ ». **Diagnostic :** c'est la colonne $W_{el,z}$, celle du profilé couché. **Correction :** notre axe $z$ est l'axe y-y des catalogues ; on lit $W_{el,y} = 146{,}3$ cm³, environ 6,6 fois plus.

> **Piège n°3** : prendre la moitié de la hauteur dans une section en T. **Copie fautive :** « exercice 3 : $v = 70 / 2 = 35$ mm, donc 86,5 MPa en haut et en bas ». **Diagnostic :** $G$ n'est pas à mi-hauteur. **Correction :** $v_1 = 20$ mm et $v_2 = 50$ mm : 49,5 MPa d'un côté, 123,6 MPa de l'autre.

> **Piège n°4** : croire que le bas est toujours tendu. **Copie fautive :** « bras de la potence : traction en bas ». **Diagnostic :** le bras est une console, $M_{fz}$ y est négatif. **Correction :** $\sigma = -M_{fz}\,y / I_{Gz}$ est positive pour $y > 0$ : la traction est en haut.

> **Piège n°5** : prendre le profilé le plus proche, même s'il est en dessous. **Copie fautive :** « exercice 6 : il faut 110,1 cm³, l'IPE 160 en a 108,7, c'est presque pareil ». **Diagnostic :** sa contrainte, 158,7 MPa, dépasse 156,7 MPa. **Correction :** on prend le premier profilé au-dessus, l'IPE 180.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Le levier de la presse à main

**Difficulté : 1/5**

**Énoncé.** Le levier d'une presse à main est un plat d'acier de section 12 × 30 mm, posé sur chant : la hauteur $h = 30$ mm est verticale, perpendiculaire à l'axe $(G, \vec{z})$. Près de l'articulation, la section la plus chargée subit $M_{fz} = -90$ N·m : le levier travaille en console.

1. Calculer $I_{Gz}$ et $W_{el}$.
2. Calculer la contrainte normale en haut ($y = 15$ mm) et en bas ($y = -15$ mm). Quel côté est tendu ?
3. Un trou de goupille est percé à $y = 10$ mm. Quelle contrainte y règne-t-il, sans tenir compte du trou ?

**Solution**

1. **Section.** $I_{Gz} = 12 \times 30^3/12 = 27\,000$ mm⁴ et $W_{el} = 12 \times 30^2/6 = 1\,800$ mm³.
2. **Fibres extrêmes.** $\sigma = -M_{fz}\,y/I_{Gz} = 90\,000\,y/27\,000$ : $+50$ MPa en haut (traction) et $-50$ MPa en bas (compression).
3. **Trou.** En $y = 10$ mm, $\sigma \approx 33{,}3$ MPa, en traction.

::: demonstration

**Données.** Rectangle $b = 12$ mm, $h = 30$ mm ; $M_{fz} = -90$ N·m $= -90\,000$ N·mm.

**On cherche.** $I_{Gz}$, $W_{el}$, puis $\sigma$ en $y = 15$, $y = -15$ et $y = 10$ mm.

**Raisonnement.** Démonstration directe : formules du rectangle, puis $\sigma = -M_{fz}\,y/I_{Gz}$, linéaire en $y$.

:::: calcul Contraintes dans le levier
- [3] Moment quadratique et module du rectangle :

  $$I_{Gz} = \frac{b\,h^3}{12} \qquad W_{el} = \frac{b\,h^2}{6}$$

- [3] Contrainte à la hauteur $y$ :

  $$\sigma(y) = -\frac{M_{fz}\,y}{I_{Gz}}$$

- [2] Application numérique : $I_{Gz} = 12 \times 30^3/12 = 27\,000$ mm⁴ et $W_{el} = 12 \times 30^2/6 = 1\,800$ mm³.
- [4] Avec $M_{fz} = -90\,000$ N·mm, la contrainte vaut $90\,000\,y/27\,000 \approx 3{,}333\,y$, en MPa si $y$ est en mm.
- [4] En haut, $y = 15$ mm : $\sigma = 90\,000 \times 15/27\,000 = +50$ MPa, positive, donc traction. En bas, $y = -15$ mm : $-50$ MPa, compression.
- [4] On retrouve la valeur maximale par le module : $|M_{fz}|/W_{el} = 90\,000/1\,800 = 50$ MPa.
- [1] Résultat :

  $$\frac{90\,000 \times 10}{27\,000} \approx 33{,}3 \text{ MPa au trou}$$

::::

**Conclusion.** $I_{Gz} = 27\,000$ mm⁴ et $W_{el} = 1\,800$ mm³ ; $+50$ MPa en haut (traction), $-50$ MPa en bas (compression) ; environ 33,3 MPa au trou, en $y = 10$ mm.

:::

```python run
WIDTH = 12.0  # mm
HEIGHT = 30.0  # mm
MOMENT = -90_000.0  # N·mm
HOLE_Y = 10.0  # mm


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


inertia = WIDTH * HEIGHT ** 3 / 12
modulus = inertia / (HEIGHT / 2)


def sigma(y):
    return -MOMENT * y / inertia + 0.0


print(f"I_Gz = {fr(inertia)} mm⁴, W_el = {fr(modulus)} mm³")
for y in (HEIGHT / 2, -HEIGHT / 2, HOLE_Y):
    kind = "traction" if sigma(y) > 0 else "compression"
    print(f"y = {fr(y)} mm : sigma = {fr(sigma(y), 1)} MPa ({kind})")
```

![Exercice 1 : graphe exact de σ(y) = 90 000 y / 27 000 ≈ 3,333 y MPa dans le levier 12 × 30 mm sous M_fz = −90 N·m, pour y de −15 à 15 mm ; +50 MPa en haut (traction), −50 MPa en bas (compression), 0 sur la fibre neutre ; au trou, y = 10 mm, σ ≈ 33,3 MPa](img/cfl-levier.svg)

**Sur le graphe.**

- **Droite bleue.** $\sigma$ est proportionnelle à $y$ : nulle sur la fibre neutre, elle atteint $+50$ MPa en haut et $-50$ MPa en bas.
- **Point orange.** Le trou de goupille, en $y = 10$ mm, voit environ 33,3 MPa : les deux tiers du maximum.
- **Interprétation.** Le levier est en console, $M_{fz} < 0$ : c'est le dessus qui est tendu ; on perce donc le trou près de la fibre neutre si l'on peut.

## Exercice 2 — Une règle à plat ou sur chant

**Difficulté : 2/5**

Une règle en acier de section 30 × 3 mm est serrée dans un étau. Elle dépasse de $a = 200$ mm. On appuie à son bout avec une force verticale $F = 10$ N, vers le bas, et on néglige son poids. Le cours sur les [moments quadratiques](moments-quadratiques.md) a donné $I_{Gz} = 67{,}5$ mm⁴ à plat et $I_{Gz} = 6\,750$ mm⁴ sur chant.

1. Calculer le moment fléchissant au ras de l'étau.
2. Calculer la contrainte maximale, la règle posée à plat ($h = 3$ mm), puis sur chant ($h = 30$ mm).
3. Dans quel rapport sont les deux contraintes ? Comparer au rapport des moments quadratiques.

**Solution**

1. **Moment.** La règle est une console : $M_{fz} = -F\,a = -10 \times 200 = -2\,000$ N·mm, soit $-2$ N·m.
2. **Contraintes.** À plat, $W_{el} = 45$ mm³ et $\sigma_{\max} \approx 44{,}4$ MPa ; sur chant, $W_{el} = 450$ mm³ et $\sigma_{\max} \approx 4{,}44$ MPa.
3. **Rapport.** Les contraintes sont dans le rapport 10, celui des hauteurs ($30/3$) ; les moments quadratiques sont dans le rapport 100.

::: demonstration

**Données.** $F = 10$ N ; $a = 200$ mm ; section $b \times h$ : 30 × 3 mm à plat, 3 × 30 mm sur chant ; $I_{Gz} = 67{,}5$ mm⁴ et $6\,750$ mm⁴.

**On cherche.** $M_{fz}$ à l'encastrement, $\sigma_{\max}$ dans les deux positions et leur rapport.

**Raisonnement.** Démonstration directe : le torseur de cohésion donne le moment, le module de flexion donne la contrainte maximale.

:::: calcul Contraintes dans la règle à plat et sur chant
- [3] On coupe la règle à l'abscisse $x$, comptée depuis l'étau. La partie II ne porte que $-F\,\vec{y}$, à la distance $a - x$ de $G$.
- [4] Son moment en $G$ vaut $(a - x)\,\vec{x} \wedge (-F\,\vec{y}) = -F\,(a - x)\,\vec{z}$, d'où $M_{fz}(x) = -F\,(a - x)$.
- [3] $|M_{fz}(x)| = F\,(a - x)$ est maximal au ras de l'étau, en $x = 0$ :

  $$M_{fz}(0) = -F\,a$$

- [3] Contrainte maximale, avec $v = h/2$ :

  $$\sigma_{\max} = \frac{F\,a}{W_{el}} \qquad W_{el} = \frac{b\,h^2}{6}$$

- [4] Quand on tourne la règle, $b$ et $h$ s'échangent. Le rapport des modules est $(h\,b^2)/(b\,h^2) = b/h$, celui des dimensions de la section.
- [2] Application numérique : $|M_{fz}(0)| = 10 \times 200 = 2\,000$ N·mm. À plat, $W_{el} = 30 \times 3^2/6 = 45$ mm³, ce que confirme $67{,}5/1{,}5$.
- [2] Contrainte maximale à plat :

  $$\sigma_{\max} = \frac{2\,000}{45} \approx 44{,}4 \text{ MPa}$$

- [2] Sur chant, $W_{el} = 3 \times 30^2/6 = 450$ mm³, ce que confirme $6\,750/15$.
- [2] Contrainte maximale sur chant :

  $$\sigma_{\max} = \frac{2\,000}{450} \approx 4{,}44 \text{ MPa}$$

- [4] Le rapport des modules vaut $450/45 = 10$, soit $30/3$.
- [4] Celui des moments quadratiques vaut $6\,750/67{,}5 = 100$, soit $10^2$.
- [1] Résultat :

  $$\sigma_{\text{plat}} \approx 44{,}4 \text{ MPa} \qquad \sigma_{\text{chant}} \approx 4{,}44 \text{ MPa} \qquad \frac{\sigma_{\text{plat}}}{\sigma_{\text{chant}}} = 10$$

::::

**Conclusion.** Le moment vaut $-2$ N·m. La contrainte maximale vaut 44,4 MPa à plat et 4,44 MPa sur chant, 10 fois moins. Pourtant, le moment quadratique est 100 fois plus grand.

:::

```python run
FORCE = 10  # N
REACH = 200  # mm
moment = -FORCE * REACH
print(f"Mfz = {moment} N·mm".replace("-", "−"))
sigmas = []
for name, width, height in (("à plat", 30, 3), ("sur chant", 3, 30)):
    inertia = width * height ** 3 / 12
    modulus = inertia / (height / 2)
    sigma = abs(moment) / modulus
    sigmas.append(sigma)
    print(f"{name} : I = {inertia:.1f} mm⁴, Wel = {modulus:.0f} mm³, "
          f"sigma max = {sigma:.3g} MPa".replace(".", ","))
print(f"rapport des contraintes = {sigmas[0] / sigmas[1]:.0f}")
```

![Règle en acier de 30 × 3 mm en porte-à-faux, M_fz = −2 N·m à l'encastrement : graphes exacts de σ = −M_fz y / I_Gz en fonction de y ; à plat (h = 3 mm, violet), σ va de −44,4 MPa à 44,4 MPa sur ±1,5 mm ; sur chant (h = 30 mm, bleu), σ va de −4,4 MPa à 4,4 MPa sur ±15 mm ; rapport 10](img/cfl-graphe-ex1.svg)

**Sur le graphe.**

- **Segment violet.** À plat, la règle n'a que 3 mm de haut : la droite est presque horizontale et monte à 44,4 MPa.
- **Segment bleu.** Sur chant, la droite s'étend sur 30 mm mais reste sous 4,4 MPa.
- **Interprétation.** Les deux droites passent par 0 sur la fibre neutre ; plus la section est haute, plus la pente $\sigma/y$ est faible.

## Exercice 3 — Un support en fonte de section en T

**Difficulté : 3/5**

Un support de machine en fonte grise EN-GJL-250 est une poutre sur deux appuis, de section en T. Elle a une table de 80 × 10 mm et une âme de 10 × 60 mm, soit 70 mm de haut. Son moment quadratique vaut $I_{Gz} \approx 606\,667$ mm⁴ ; la section la plus chargée subit $M_{fz} = +1{,}5$ kN·m.

Valeurs typiques de cette fonte, d'après la norme NF EN 1561 (fiche [KIPP, EN-GJL-250](https://www.kippusa.com/en-us/en-gjl-250)) : résistance à la rupture en traction $R_m = 250$ MPa, en compression 840 MPa.

La fonte est fragile : elle casse sans prévenir. On prend donc $s = 4$ (hypothèse de l'exercice) sur ces résistances à la rupture. Les contraintes admises sont 62,5 MPa en traction et 210 MPa en compression.

1. Situer $G$ : calculer $v_1$ (fibre du haut) et $v_2$ (fibre du bas), table en haut.
2. Table en haut : calculer les contraintes en haut et en bas. Le support est-il assez sûr ?
3. On retourne la section (table en bas). Mêmes questions ; quelle position faut-il choisir ?

**Solution**

1. **Centre de gravité.** Depuis le bas, $y_G = 50$ mm : $v_1 = 20$ mm et $v_2 = 50$ mm.
2. **Table en haut.** $\sigma_{\text{haut}} \approx -49{,}5$ MPa et $\sigma_{\text{bas}} \approx 123{,}6$ MPa : la traction en bas dépasse 62,5 MPa, **cette position est refusée**. Le support ne casse pas forcément : il lui reste une marge de 2 environ, au lieu de 4.
3. **Table en bas.** $\sigma_{\text{haut}} \approx -123{,}6$ MPa (sous 210 MPa en compression) et $\sigma_{\text{bas}} \approx 49{,}5$ MPa (sous 62,5 MPa) : **cette position est admise**. On place la table du côté tendu.

::: demonstration

**Données.** Table $80 \times 10$ mm, âme $10 \times 60$ mm ; $I_{Gz} \approx 606\,667$ mm⁴ ; $M_{fz} = 1\,500\,000$ N·mm ; limites 62,5 MPa en traction et 210 MPa en compression.

**On cherche.** $v_1$, $v_2$ et les contraintes extrêmes dans les deux positions.

**Raisonnement.** Démonstration directe : le barycentre des deux rectangles donne $G$, puis $\sigma = -M_{fz}\,y/I_{Gz}$ donne chaque fibre extrême.

:::: calcul Contraintes extrêmes dans la section en T
- [3] Table en haut, on mesure les hauteurs depuis le bas. Table : aire $800$ mm², centre à 65 mm ; âme : aire $600$ mm², centre à 30 mm. Le centre de gravité est le barycentre des centres, pondérés par les aires :

  $$y_G = \frac{S_1\,y_1 + S_2\,y_2}{S_1 + S_2}$$

- [3] Fibres extrêmes, avec $y = v_1$ en haut et $y = -v_2$ en bas :

  $$\sigma_{\text{haut}} = -\frac{M_{fz}\,v_1}{I_{Gz}} \qquad \sigma_{\text{bas}} = \frac{M_{fz}\,v_2}{I_{Gz}}$$

- [2] Application numérique : $y_G = (800 \times 65 + 600 \times 30)/1\,400 = 50$ mm.
- [4] Donc $v_2 = 50$ mm jusqu'en bas et $v_1 = 70 - 50 = 20$ mm jusqu'en haut.
- [2] Fibre du haut :

  $$\sigma_{\text{haut}} = -\frac{1\,500\,000 \times 20}{606\,667} \approx -49{,}5 \text{ MPa}$$

- [2] Fibre du bas :

  $$\sigma_{\text{bas}} = \frac{1\,500\,000 \times 50}{606\,667} \approx 123{,}6 \text{ MPa}$$

- [4] $123{,}6 > 62{,}5$ MPa : la fibre du bas, tendue, dépasse la limite en traction.
- [3] Table en bas, la section est retournée autour du même axe : $I_{Gz}$ ne change pas, mais $v_1 = 50$ mm et $v_2 = 20$ mm. Les valeurs s'échangent :

  $$\sigma_{\text{haut}} \approx -123{,}6 \text{ MPa} \qquad \sigma_{\text{bas}} \approx 49{,}5 \text{ MPa}$$

- [4] $|-123{,}6| = 123{,}6 \leq 210$ MPa en compression et $49{,}5 \leq 62{,}5$ MPa en traction : les deux vérifications passent.
- [1] Résultat :

  $$\text{table en haut : } \sigma_{\text{bas}} \approx 123{,}6 \text{ MPa} > 62{,}5 \qquad \text{table en bas : } \sigma_{\text{bas}} \approx 49{,}5 \text{ MPa} \leq 62{,}5$$

::::

**Conclusion.** Table en haut, $v_1 = 20$ mm et $v_2 = 50$ mm : la fibre tendue atteint 123,6 MPa, au-delà des 62,5 MPa admis. Table en bas, 123,6 MPa en compression et 49,5 MPa en traction restent sous 210 MPa et 62,5 MPa. On monte le T renversé.

:::

```python run
MOMENT = 1.5e6  # N·mm
SAFETY = 4
R_TENSION = 250 / SAFETY  # MPa
R_COMPRESSION = 840 / SAFETY  # MPa
FLANGE_WIDTH, FLANGE_THICKNESS = 80, 10  # mm
WEB_THICKNESS, WEB_HEIGHT = 10, 60  # mm
HEIGHT = WEB_HEIGHT + FLANGE_THICKNESS  # mm
flange_area = FLANGE_WIDTH * FLANGE_THICKNESS
flange_centre = HEIGHT - FLANGE_THICKNESS / 2  # height from bottom, mm
web_area = WEB_THICKNESS * WEB_HEIGHT
web_centre = WEB_HEIGHT / 2
area = flange_area + web_area
y_g = (flange_area * flange_centre + web_area * web_centre) / area
inertia = (FLANGE_WIDTH * FLANGE_THICKNESS ** 3 / 12
           + flange_area * (flange_centre - y_g) ** 2
           + WEB_THICKNESS * WEB_HEIGHT ** 3 / 12
           + web_area * (web_centre - y_g) ** 2)
print(f"yG = {y_g:.0f} mm, IGz = {inertia:.0f} mm⁴")
for name, v_top, v_bottom in (("table en haut", HEIGHT - y_g, y_g),
                              ("table en bas", y_g, HEIGHT - y_g)):
    top = -MOMENT * v_top / inertia
    bottom = MOMENT * v_bottom / inertia
    ok = bottom <= R_TENSION and -top <= R_COMPRESSION
    verdict = "admis" if ok else "refusé"
    line = f"{name} : haut {top:.1f} MPa, bas {bottom:.1f} MPa, {verdict}"
    print(line.replace(".", ",").replace("-", "−"))
```

![Support en fonte EN-GJL-250, section en T (table 80 × 10 mm, âme 10 × 60 mm, I_Gz = 606 667 mm⁴) sous M_fz = +1,5 kN·m, dessin à l'échelle et graphes exacts de σ ; en haut, table en haut (v = 20 mm en haut, 50 mm en bas) : −49,5 MPa en haut, +123,6 MPa en bas, au-delà de la limite en traction 62,5 MPa ; en bas, T renversé : −123,6 MPa en haut, +49,5 MPa en bas, sous la limite](img/cfl-ex2.svg)

**Sur le schéma.**

- **Section du haut.** Table en haut, la fibre tendue est la plus éloignée de $G$ (50 mm) : $+123{,}6$ MPa, au-delà des tirets orange.
- **Section du bas.** T renversé, la fibre tendue est à 20 mm de $G$ : $+49{,}5$ MPa, sous la limite.
- **Interprétation.** Pour une fonte, on met la fibre la plus éloignée du côté comprimé, puisque la fonte résiste environ 3 fois mieux en compression.

## Exercice 4 — La solive en bois : trouver la hauteur

**Difficulté : 3/5**

**Énoncé.** Une solive en bois massif C24 de largeur $b = 75$ mm franchit $L = 4$ m entre deux murs, sur deux appuis simples. Elle porte une charge répartie $q = 1{,}5$ kN/m, poids propre compris. On prend une résistance pratique $R_{pe} = 10$ MPa (hypothèse de l'exercice, qui couvre la durée de charge et l'humidité sans le détail de l'Eurocode 5).

1. Calculer $|M_{fz}|_{\max}$.
2. Exprimer $\sigma_{\max}$ en fonction de la hauteur $h$, puis la hauteur minimale.
3. Choisir la hauteur du commerce parmi 150, 175, 200 et 225 mm, puis calculer $\sigma_{\max}$.

**Solution**

1. **Moment.** Au milieu, $M_{\max} = q\,L^2/8 = 1{,}5 \times 16/8 = 3$ kN·m $= 3 \times 10^6$ N·mm.
2. **Hauteur minimale.** $\sigma_{\max}(h) = 6\,M_{\max}/(b\,h^2)$ ; la condition $\sigma_{\max} \leq R_{pe}$ donne $h \geq \sqrt{24\,000} \approx 154{,}9$ mm.
3. **Choix.** 150 mm donnerait 10,7 MPa, trop. On prend la solive de 75 × 175 mm : $W_{el} = 382\,812{,}5$ mm³ et $\sigma_{\max} \approx 7{,}84$ MPa.

::: demonstration

**Données.** $b = 75$ mm ; $L = 4\,000$ mm ; $q = 1{,}5$ N/mm ; $R_{pe} = 10$ MPa ; section rectangulaire.

**On cherche.** $M_{\max}$, la fonction $\sigma_{\max}(h)$, la hauteur minimale et la hauteur retenue.

**Raisonnement.** Démonstration directe : moment au milieu d'une poutre sur deux appuis, module du rectangle, puis condition de résistance résolue en $h$.

:::: calcul Hauteur minimale de la solive
- [3] Moment maximal au milieu d'une poutre sur deux appuis sous charge répartie :

  $$M_{\max} = \frac{q\,L^2}{8}$$

- [4] Avec $W_{el} = b\,h^2/6$, la fonction $\sigma_{\max}(h) = 6\,M_{\max}/(b\,h^2)$ décroît comme $1/h^2$.
- [3] La condition $\sigma_{\max} \leq R_{pe}$ s'isole en $h$ :

  $$h \geq \sqrt{\frac{6\,M_{\max}}{b\,R_{pe}}}$$

- [2] Application numérique : $M_{\max} = 1{,}5 \times 4\,000^2/8 = 3 \times 10^6$ N·mm, puis $6 \times 3 \times 10^6/(75 \times 10) = 24\,000$ mm².
- [2] D'où $h \geq \sqrt{24\,000} \approx 154{,}9$ mm.
- [4] Pour $h = 150$ mm : $W_{el} = 75 \times 150^2/6 = 281\,250$ mm³ et $\sigma_{\max} \approx 10{,}7$ MPa, au-dessus de 10 MPa.
- [4] Pour $h = 175$ mm : $W_{el} = 75 \times 175^2/6 = 382\,812{,}5$ mm³.
- [1] Résultat :

  $$\sigma_{\max} = \frac{3 \times 10^6}{382\,812{,}5} \approx 7{,}84 \text{ MPa} \leq 10 \text{ MPa}$$

::::

**Conclusion.** $M_{\max} = 3$ kN·m ; il faut $h \geq 154{,}9$ mm ; la solive de 75 × 175 mm travaille à 7,84 MPa et convient.

:::

```python run
import math

WIDTH = 75.0  # mm
SPAN = 4000.0  # mm
LINE_LOAD = 1.5  # N/mm, i.e. 1.5 kN/m
RPE = 10.0  # MPa
STOCK = (150, 175, 200, 225)  # mm, commercial heights


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


moment = LINE_LOAD * SPAN ** 2 / 8
h_min = math.sqrt(6 * moment / (WIDTH * RPE))
print(f"M max = {fr(moment / 1e6, 1)} kN·m")
print(f"h mini = {fr(h_min, 1)} mm")
for h in STOCK:
    modulus = WIDTH * h ** 2 / 6
    sigma = moment / modulus
    verdict = "convient" if sigma <= RPE else "refusée"
    print(f"h = {h} mm : W = {fr(modulus, 1)} mm³, "
          f"sigma = {fr(sigma, 2)} MPa, {verdict}")
```

![Exercice 4 : graphe exact de σ_max(h) = 6 M_max / (b h²) pour la solive de 75 mm sous M_max = 3 kN·m, h de 100 à 250 mm ; la courbe coupe la droite R_pe = 10 MPa en h ≈ 154,9 mm ; 10,67 MPa pour h = 150 mm (refusée), 7,84 MPa pour h = 175 mm (retenue)](img/cfl-solive.svg)

**Sur le graphe.**

- **Courbe bleue.** $\sigma_{\max}$ chute vite quand $h$ grandit : 25 mm de plus font passer de 10,67 à 7,84 MPa.
- **Droite rouge.** La limite $R_{pe} = 10$ MPa coupe la courbe en $h \approx 154{,}9$ mm.
- **Points orange.** 150 mm est juste au-dessus de la limite, 175 mm nettement en dessous.
- **Interprétation.** Ajouter de la hauteur est le moyen le plus économe : $\sigma_{\max}$ varie comme $1/h^2$ et non comme $1/h$.

## Exercice 5 — Le support en fonte en porte-à-faux : le moment change de signe

**Difficulté : 4/5**

**Énoncé.** On reprend la section en T en fonte de l'exercice 3 : table 80 × 10 mm, âme 10 × 60 mm, $I_{Gz} \approx 606\,667$ mm⁴. $G$ est à 20 mm de la face de la table et à 50 mm de l'autre face. Contraintes admises : 62,5 MPa en traction, 210 MPa en compression.

Cette fois, la poutre $ABC$ dépasse de ses appuis : articulation en $A$ ($x = 0$), appui simple en $B$ ($x = 1$ m), porte-à-faux jusqu'en $C$ ($x = 1{,}4$ m). Elle porte $P_1 = 4$ kN au milieu de $AB$ et $P_2 = 2$ kN au bout $C$. On néglige son poids.

1. Calculer les réactions, puis $M_{fz}$ sous $P_1$ et sur l'appui $B$.
2. Table en bas (le T renversé, retenu à l'exercice 3) : calculer les contraintes extrêmes dans les deux sections. Le support est-il assez sûr ?
3. Table en haut : mêmes questions. Quelle position faut-il choisir ?

**Solution**

1. **Moments.** $Y_A = 1{,}2$ kN et $Y_B = 4{,}8$ kN. Sous $P_1$ : $M_{fz} = +0{,}6$ kN·m ; sur $B$ : $M_{fz} = -0{,}8$ kN·m.
2. **Table en bas.** Sous $P_1$ : $-49{,}5$ MPa en haut et $+19{,}8$ MPa en bas. Sur $B$ : $+65{,}9$ MPa en haut, au-delà de 62,5 MPa : **cette position est refusée**.
3. **Table en haut.** Sous $P_1$ : $+49{,}5$ MPa en bas ; sur $B$ : $+26{,}4$ MPa en haut et $-65{,}9$ MPa en bas. Toutes les tractions restent sous 62,5 MPa : **on met la table en haut**.

::: demonstration

**Données.** $I_{Gz} \approx 606\,667$ mm⁴ ; distances à $G$ : 20 mm côté table, 50 mm côté âme ; $P_1 = 4$ kN en $x = 0{,}5$ m ; $P_2 = 2$ kN en $x = 1{,}4$ m ; appuis en $x = 0$ et $x = 1$ m.

**On cherche.** $Y_A$, $Y_B$, les deux moments, puis les quatre contraintes extrêmes de chaque position.

**Raisonnement.** Démonstration directe : PFS pour les réactions, torseur de cohésion pour les moments, puis $\sigma = -M_{fz}\,y/I_{Gz}$ sur chaque fibre extrême.

:::: calcul Support en fonte avec porte-à-faux
- [3] On note $\ell = 1$ m la distance $AB$ et $c = 0{,}4$ m le porte-à-faux. Moments en $B$ des actions extérieures :

  $$-Y_A\,\ell + P_1\,\frac{\ell}{2} - P_2\,c = 0$$

- [3] On isole $Y_A$, puis la somme des forces donne $Y_B$ :

  $$Y_A = \frac{P_1}{2} - \frac{P_2\,c}{\ell} \qquad Y_B = P_1 + P_2 - Y_A$$

- [3] Moment sous $P_1$, par la gauche, puis moment sur $B$, par la droite :

  $$M_1 = \frac{Y_A\,\ell}{2} \qquad M_B = -P_2\,c$$

- [2] Application numérique : $Y_A = 2 - 0{,}8 = 1{,}2$ kN et $Y_B = 4{,}8$ kN ; $M_1 = +0{,}6$ kN·m et $M_B = -0{,}8$ kN·m.
- [2] Table en bas, avec $\sigma = -M_{fz}\,y / I_{Gz}$ : $y = +50$ mm en haut, $y = -20$ mm en bas. Sur $B$, la fibre du haut vaut :

  $$\sigma_{\text{haut}} = -\frac{(-800\,000) \times 50}{606\,667} \approx +65{,}9 \text{ MPa}$$

- [4] $65{,}9 > 62{,}5$ MPa en traction : la position est refusée, alors qu'elle passait sous $P_1$ ($-49{,}5$ et $+19{,}8$ MPa).
- [4] Table en haut : $y = +20$ mm en haut, $y = -50$ mm en bas. Sous $P_1$ : $-19{,}8$ MPa en haut, $+49{,}5$ MPa en bas. Sur $B$ : $+26{,}4$ MPa en haut, $-65{,}9$ MPa en bas.
- [4] Tractions : 49,5 et 26,4 MPa, sous 62,5 MPa ; compressions : 19,8 et 65,9 MPa, sous 210 MPa.
- [1] Résultat :

  $$\text{table en bas : } 65{,}9 \text{ MPa} > 62{,}5 \qquad \text{table en haut : } \sigma_{\text{traction}} \leq 49{,}5 \text{ MPa}$$

::::

**Conclusion.** $M_{fz} = +0{,}6$ kN·m sous $P_1$ et $-0{,}8$ kN·m sur $B$. Le T renversé est refusé sur l'appui : 65,9 MPa en traction. Table en haut, la traction ne dépasse pas 49,5 MPa : on monte la table en haut.

:::

```python run
INERTIA = 606_667.0  # mm⁴
V_TABLE = 20.0  # mm, from G to the table face
V_WEB = 50.0  # mm, from G to the web end
R_TENSION = 62.5  # MPa
R_COMPRESSION = 210.0  # MPa
P1, P2 = 4.0, 2.0  # kN
X_P1, X_B, X_C = 0.5, 1.0, 1.4  # m
KNM_TO_NMM = 1e6


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


y_a = (P1 * (X_B - X_P1) - P2 * (X_C - X_B)) / X_B
y_b = P1 + P2 - y_a
moments = {"sous P1": y_a * X_P1, "sur B": -P2 * (X_C - X_B)}
print(f"Y_A = {fr(y_a)} kN, Y_B = {fr(y_b)} kN")
for name, (y_top, y_bottom) in {"table en bas": (V_WEB, -V_TABLE),
                                "table en haut": (V_TABLE, -V_WEB)}.items():
    ok = True
    for where, m in moments.items():
        top = -m * KNM_TO_NMM * y_top / INERTIA
        bottom = -m * KNM_TO_NMM * y_bottom / INERTIA
        tension = max(top, bottom, 0.0)
        compression = -min(top, bottom, 0.0)
        ok = ok and tension <= R_TENSION and compression <= R_COMPRESSION
        print(f"{name}, {where} (M = {fr(m)} kN·m) : "
              f"haut {fr(top)} MPa, bas {fr(bottom)} MPa")
    print(f"{name} : {'admis' if ok else 'refusé'}")
```

![Exercice 5 : contrainte de traction maximale, en MPa, dans les deux sections critiques (sous P1, M = +0,6 kN·m ; sur l'appui B, M = −0,8 kN·m) pour les deux positions du T en fonte ; table en bas : 19,8 et 65,9 ; table en haut : 49,5 et 26,4 ; droite rouge : limite en traction 62,5 MPa, dépassée seulement par le T renversé sur l'appui](img/cfl-porte-a-faux.svg)

**Sur le graphe.**

- **Barres violettes.** Le T renversé va bien sous $P_1$ (19,8 MPa) mais dépasse la limite sur l'appui (65,9 MPa). Là, $M_{fz}$ est négatif et tend la fibre la plus éloignée.
- **Barres bleues.** Table en haut, la traction culmine à 49,5 MPa sous $P_1$.
- **Droite rouge.** La limite en traction, 62,5 MPa, sépare les deux positions.
- **Interprétation.** Avec une fonte, on regarde **tous** les signes du moment : un porte-à-faux retourne la conclusion de l'exercice 3.

## Exercice 6 — La poutre du pont roulant

**Difficulté : 4/5**

La poutre principale d'un pont roulant d'atelier a une portée de 6 m, articulée en $A$ et en appui simple en $B$. Elle porte son poids propre et ses équipements, répartis, $q = 0{,}5$ kN/m, et le palan au milieu $C$, $P = 10$ kN. Le cours sur les [efforts tranchants et moments fléchissants](efforts-tranchants-moments-flechissants.md) a donné le moment maximal au milieu : $M_{fz} = 17{,}25$ kN·m.

![Montage de l'exercice 6 : poutre principale d'un pont roulant, portée de 6 m sur deux appuis A et B, charge répartie q = 0,5 kN/m sur toute la longueur et palan P = 10 kN au milieu C (3 m de chaque appui)](img/cfl-montage.svg)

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

  $$M_{\max} = \frac{q\,L^2}{8} + \frac{P\,L}{4}$$

- [3] Module de flexion minimal, avec $R_{pe} = R_e/s$ :

  $$W_{el} \geq \frac{s\,M_{\max}}{R_e}$$

- [2] Moment : $0{,}5 \times 6^2/8 = 2{,}25$ et $10 \times 6/4 = 15$, donc $M_{\max} = 17{,}25$ kN·m $= 17\,250\,000$ N·mm.
- [2] Résistance pratique : $R_{pe} = 235/1{,}5 \approx 156{,}7$ MPa.
- [2] Module minimal :

  $$\frac{1{,}5 \times 17\,250\,000}{235} \approx 110\,106 \text{ mm}^3$$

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
SPAN = 6.0  # m
LOAD_Q = 0.5  # kN/m
LOAD_P = 10.0  # kN
YIELD = 235  # MPa
SAFETY = 1.5
CATALOGUE = {"IPE 140": 77.3e3, "IPE 160": 108.7e3,
             "IPE 180": 146.3e3, "IPE 200": 194.3e3}  # mm³


def fr(value, digits=1):
    return f"{value:.{digits}f}".replace(".", ",")


moment = (LOAD_Q * SPAN ** 2 / 8 + LOAD_P * SPAN / 4) * 1e6  # N·mm
rpe = YIELD / SAFETY
w_min = moment / rpe
print(f"Mmax = {fr(moment / 1e6, 2)} kN·m, Rpe = {fr(rpe)} MPa")
print(f"Wel mini = {fr(w_min / 1e3)} cm³")
for name, modulus in CATALOGUE.items():
    sigma = moment / modulus
    verdict = "convient" if sigma <= rpe else "ne convient pas"
    print(f"{name} : sigma max = {fr(sigma)} MPa, {verdict}")
```

![Poutre du pont roulant en IPE 180, section du milieu, M_fz = +17,25 kN·m : graphe exact de σ = −M_fz y / I_Gz en fonction de y, même échelle que la section ; −117,9 MPa en compression en haut (y = 90 mm), 117,9 MPa en traction en bas (y = −90 mm) ; tirets rouges : Rpe = 156,7 MPa (S235, s = 1,5)](img/cfl-graphe-ex3.svg)

**Sur le graphe.**

- **Droite orange.** Au milieu de la poutre, $\sigma$ va de $-117{,}9$ MPa en haut (compression) à $117{,}9$ MPa en bas (traction).
- **Tirets rouges.** $\pm R_{pe} = \pm 156{,}7$ MPa : il reste une marge d'environ 25 %.
- **Interprétation.** Le signe est l'inverse de celui du bras de la potence : poutre sur deux appuis, $M_{fz} > 0$, compression en haut.

**Décision : on retient un IPE 180 pour la poutre du pont roulant ; il travaille à 117,9 MPa pour 156,7 MPa permis. Sa flèche sera vérifiée dans le cours sur la [déformée et la flèche](deformee-fleche.md). Avec la limite $L/500 = 12$ mm, l'IPE 180 fléchit trop, de 19,3 mm : c'est la rigidité qui imposera l'IPE 220.**

## Exercice 7 — La poutre taillée dans un tronc (exercice pivot : la section rectangulaire la plus résistante)

**Difficulté : 5/5**

**Énoncé.** Pour l'auvent de l'atelier, un scieur taille une poutre rectangulaire $b \times h$ dans un tronc de diamètre $D = 300$ mm. Les quatre arêtes touchent le cercle : $b^2 + h^2 = D^2$. La poutre franchit $L = 5$ m sur deux appuis simples et porte $q = 4$ kN/m, poids propre compris ; on garde $R_{pe} = 10$ MPa, comme à l'exercice 4.

![Exercice 7 : section d'un tronc de diamètre D = 300 mm et rectangle inscrit b × h dont la diagonale vaut D ; axe z horizontal par G, hauteur h verticale ; pour la découpe optimale b ≈ 173,2 mm et h ≈ 244,9 mm, soit h = √2 b](img/cfl-tronc.svg)

**Rappel.** [Moments quadratiques](moments-quadratiques.md) : pour un rectangle de largeur $b$ et de hauteur $h$ perpendiculaire à l'axe, $I_{Gz} = b\,h^3/12$, donc $W_{el} = b\,h^2/6$.

**Rappel.** [Dérivation](../../mathematiques/fil-1-linearite/derivation-vitesse.md) : une fonction dérivable sur un intervalle atteint son maximum en un point où sa dérivée s'annule en passant du signe $+$ au signe $-$.

1. Exprimer $W_{el}$ en fonction de la seule largeur $b$.
2. Trouver $b$ et $h$ qui rendent $W_{el}$ maximal ; comparer à la découpe carrée.
3. Calculer $M_{\max}$ et $\sigma_{\max}$ avec la découpe optimale.
4. Quel est le plus petit diamètre de tronc qui convient ?

**Solution**

1. **Fonction.** $h^2 = D^2 - b^2$, d'où $W_{el}(b) = b\,(D^2 - b^2)/6$ pour $0 < b < D$.
2. **Optimum.** $W_{el}'(b) = (D^2 - 3\,b^2)/6$ s'annule en $b = D/\sqrt{3} \approx 173{,}2$ mm ; alors $h = D\sqrt{2/3} \approx 244{,}9$ mm, soit $h = \sqrt{2}\,b$. $W_{el,\max} \approx 1\,732\,051$ mm³, contre 1 590 990 mm³ pour le carré ($b = h \approx 212{,}1$ mm) : 8,9 % de mieux.
3. **Contrainte.** $M_{\max} = q\,L^2/8 = 12{,}5$ kN·m et $\sigma_{\max} \approx 7{,}22$ MPa $\leq 10$ MPa.
4. **Tronc minimal.** $W_{el,\max} = D^3/(9\sqrt{3})$ ; la condition $W_{el,\max} \geq M_{\max}/R_{pe} = 1\,250\,000$ mm³ donne $D \geq 269{,}1$ mm.

**Décision : on fait tailler la poutre 173 × 245 mm dans le tronc de 300 mm, posée sur chant ; elle travaille à 7,22 MPa. Il faut un tronc d'au moins 269,1 mm de diamètre.**

::: demonstration

**Données.** $D = 300$ mm ; $b^2 + h^2 = D^2$ ; $L = 5\,000$ mm ; $q = 4$ N/mm ; $R_{pe} = 10$ MPa.

**On cherche.** La fonction $W_{el}(b)$, son maximum, $\sigma_{\max}$ et le diamètre minimal.

**Raisonnement.** Démonstration directe : on écrit $W_{el}$ en fonction d'une seule variable, on étudie le signe de sa dérivée, puis on applique la condition de résistance.

:::: calcul Découpe optimale d'une poutre dans un tronc
- [3] Avec $h^2 = D^2 - b^2$, le module du rectangle devient une fonction de $b$ seul :

  $$W_{el}(b) = \frac{b\,h^2}{6} = \frac{b\,(D^2 - b^2)}{6} = \frac{D^2\,b - b^3}{6}$$

- [4] Sa dérivée vaut $W_{el}'(b) = (D^2 - 3\,b^2)/6$ : positive pour $b < D/\sqrt{3}$, négative au-delà. Le maximum est en $b = D/\sqrt{3}$.
- [4] Alors $h^2 = D^2 - D^2/3 = 2\,D^2/3$, d'où $h = D\,\sqrt{2/3}$ et $h/b = \sqrt{2}$.
- [3] On remplace dans $W_{el}$ :

  $$W_{el,\max} = \frac{1}{6} \times \frac{D}{\sqrt{3}} \times \frac{2\,D^2}{3} = \frac{D^3}{9\sqrt{3}}$$

- [3] La condition $W_{el,\max} \geq M_{\max}/R_{pe}$, avec $M_{\max} = q\,L^2/8$, donne le diamètre :

  $$D \geq \sqrt[3]{\frac{9\sqrt{3}\,M_{\max}}{R_{pe}}}$$

- [2] Application numérique : $b \approx 173{,}2$ mm, $h \approx 244{,}9$ mm et $W_{el,\max} \approx 1\,732\,051$ mm³.
- [4] Découpe carrée : $b = h = D/\sqrt{2} \approx 212{,}1$ mm et $W_{el} = b^3/6 \approx 1\,590\,990$ mm³ ; le rapport vaut environ 1,089.
- [4] Moment au milieu : $M_{\max} = q\,L^2/8 = 4 \times 5\,000^2/8 = 12{,}5 \times 10^6$ N·mm ; contrainte $12{,}5 \times 10^6/1\,732\,051 \approx 7{,}22$ MPa.
- [2] Tronc minimal : $9\sqrt{3} \times 1\,250\,000 \approx 19{,}49 \times 10^6$ mm³ sous la racine cubique.
- [1] Résultat :

  $$D \geq 269{,}1 \text{ mm} \qquad \sigma_{\max} \approx 7{,}22 \text{ MPa}$$

::::

**Conclusion.** La découpe optimale est $b \approx 173{,}2$ mm, $h \approx 244{,}9$ mm ($h = \sqrt{2}\,b$), avec $W_{el} \approx 1\,732\,051$ mm³ ; la poutre travaille à 7,22 MPa ; il faut un tronc d'au moins 269,1 mm.

:::

```python run
import math

DIAMETER = 300.0  # mm
SPAN = 5000.0  # mm
LINE_LOAD = 4.0  # N/mm, i.e. 4 kN/m
RPE = 10.0  # MPa


def fr(value, digits=0):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",").replace("-", "−")


def modulus(b):
    """Elastic modulus of the b × h rectangle inscribed in the log, mm³."""
    return b * (DIAMETER ** 2 - b ** 2) / 6


b_best = DIAMETER / math.sqrt(3)
h_best = math.sqrt(DIAMETER ** 2 - b_best ** 2)
square = DIAMETER / math.sqrt(2)
best = modulus(b_best)
print(f"b = {fr(b_best, 1)} mm, h = {fr(h_best, 1)} mm, "
      f"h/b = {fr(h_best / b_best, 3)}")
print(f"W max = {fr(best)} mm³, carré = {fr(modulus(square))} mm³")
print(f"gain sur le carré = {fr(best / modulus(square), 3)}")
moment = LINE_LOAD * SPAN ** 2 / 8
print(f"M max = {fr(moment / 1e6, 1)} kN·m, sigma = {fr(moment / best, 2)} MPa")
d_min = (9 * math.sqrt(3) * moment / RPE) ** (1 / 3)
print(f"D mini = {fr(d_min, 1)} mm")
```

![Exercice 7 : graphe exact de W_el(b) = b (300² − b²) / 6 en 10⁶ mm³ pour b de 0 à 300 mm ; maximum 1,732 en b ≈ 173,2 mm ; découpe carrée b ≈ 212,1 mm : 1,591 ; droite rouge du module requis 1,25 × 10⁶ mm³, coupée en b ≈ 92,0 mm et b ≈ 243,2 mm ; toute largeur entre ces deux valeurs convient](img/cfl-tronc-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** $W_{el}(b)$ est nul pour une planche infiniment mince et pour $b = D$, où la hauteur s'annule ; entre les deux, il passe par un maximum.
- **Point violet.** Le sommet, en $b \approx 173{,}2$ mm, vaut $1{,}732 \times 10^6$ mm³ ; le carré, en $b \approx 212{,}1$ mm, ne donne que $1{,}591 \times 10^6$ mm³.
- **Droite rouge.** Le module requis, $1{,}25 \times 10^6$ mm³, laisse une plage de largeurs possibles ; le sommet donne la plus grande marge.
- **Interprétation.** La règle des charpentiers, $h/b = \sqrt{2}$ (environ 7 sur 5), sort d'une dérivée nulle.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Une poutre sur deux appuis porte une charge au milieu. Quel côté est tendu, le haut ou le bas ?
2. La fibre du haut d'une section symétrique est à 60 MPa. Que vaut la contrainte à mi-distance entre cette fibre et le centre de gravité ?
3. Un moment de 5 000 N·m agit sur un profilé de module 100 cm³. Calculez la contrainte maximale.
4. Le moment maximal vaut 8 000 N·m et la résistance pratique 100 MPa. Quel module de flexion faut-il au moins ?
5. Cette question vient du cours sur les moments quadratiques. On double la hauteur d'un rectangle sans changer sa largeur. Par combien son module de flexion est-il multiplié ?

**Solution**

1. **Le bas.** Le moment est positif : le haut est comprimé, le bas est tendu. À revoir : [La relation fondamentale de la flexion](#la-relation-fondamentale-de-la-flexion).
2. **30 MPa.** La contrainte est proportionnelle à la distance à la fibre neutre. À revoir : [Une contrainte qui grandit avec la distance à la fibre neutre](#une-contrainte-qui-grandit-avec-la-distance-a-la-fibre-neutre).
3. **50 MPa.** On divise 5 000 000 N·mm par 100 000 mm³. À revoir : [La contrainte maximale et le module de flexion](#la-contrainte-maximale-et-le-module-de-flexion).
4. **80 cm³.** On divise 8 000 000 N·mm par 100 MPa : 80 000 mm³. À revoir : [La condition de résistance](#la-condition-de-resistance).
5. **Par 4.** Dans le module du rectangle, la hauteur est au carré. À revoir : [moments quadratiques](moments-quadratiques.md#le-module-de-flexion).

## L'essentiel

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
| Calculer le module de flexion d'un rectangle | $W_{el} = b\,h^2/6$ | Exercices 1, 2 et 4 |
| Choisir un profilé | $W_{el} \geq \lvert M_{fz}\rvert_{\max}/R_{pe}$, puis catalogue | Exemple travaillé |
| Traiter une section en T | $v_1 \neq v_2$, deux contraintes extrêmes | Exercice 3 |
| Savoir quel côté est tendu | signe de $-M_{fz}\,y$ | Exercices 1 et 6 |
| Vérifier une fonte quand le moment change de signe | chaque section critique, traction et compression | Exercice 5 |
| Trouver la hauteur d'une section rectangulaire | $h \geq \sqrt{6\,M_{\max}/(b\,R_{pe})}$ | Exercice 4 |
| Tailler la poutre la plus résistante dans un tronc | $W_{el}'(b) = 0$, d'où $h = \sqrt{2}\,b$ | Exercice 7 |
| Préparer le calcul de la flèche | $1/\rho = M_{fz}/(E\,I_{Gz})$ | Les formules |

# Ressources et liens

## Sources du cours

- [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA, 2017 (PDF)](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) : flexion pure, déformation d'une fibre, contrainte normale, critère de résistance (p. 27 à 30).
- [Stad — caractéristiques des profilés IPE](https://www.stad.fr/types-profils-ipe) et [ArcelorMittal — Orange Book, poutrelles IPE](https://orangebook.arcelormittal.com/fr/node/6) : modules de flexion des profilés.
- [KIPP — fonte grise EN-GJL-250](https://www.kippusa.com/en-us/en-gjl-250) : résistances de la fonte de l'exercice 3.

## Vidéos et liens

- [Vidéo — Frederic Bruyere : le calcul de contrainte pour une flexion simple](https://www.youtube.com/watch?v=RKjXzvb47oU)
- [Vidéo — Bâtisseurs du Futur : la contrainte normale en flexion simple](https://www.youtube.com/watch?v=G23mSICvzZk)
- [YouTube — contrainte normale en flexion simple, cours de résistance des matériaux](https://www.youtube.com/results?search_query=contrainte+normale+flexion+simple+rdm+cours)
- [YouTube — choisir un profilé IPE en flexion, module de flexion](https://www.youtube.com/results?search_query=choix+profil%C3%A9+IPE+flexion+module+de+flexion)
- [YouTube — fibre neutre et répartition des contraintes en flexion](https://www.youtube.com/results?search_query=fibre+neutre+r%C3%A9partition+contraintes+flexion)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
