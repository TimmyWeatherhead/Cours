---
id: Timmy-RDM-FLX-DFLE-001
titre: Déformée et flèche d'une poutre
niveau: avance
classe: BAC+2
tags: [but-gmp, R3.02, flexion, déformée, flèche, rotation, équation différentielle, superposition]
metiers: [Conception mécanique et calcul]
ordre: 4
resume: Une poutre peut résister et plier trop. Ce cours calcule de combien elle descend et de combien ses sections tournent, à partir du moment fléchissant et des appuis. Il montre aussi comment additionner plusieurs charges, puis comment choisir un profilé assez raide.
---

> **Fil rouge 2 (flexion)** · **Vient de** : [contraintes normales en flexion](contraintes-flexion.md), [moments quadratiques](moments-quadratiques.md) · outils mathématiques : [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md), [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) · **Sert à** : [poutres hyperstatiques](../fil-4-stabilite-energie/poutres-hyperstatiques.md), [Castigliano](../fil-4-stabilite-energie/energie-castigliano-menabrea.md), [éléments finis de poutre](../fil-6-elements-finis/elements-finis-poutres.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R3.02 « Dimensionnement des Structures », point « Dimensionner en sollicitation simple de flexion »

**À la fin de ce cours, vous saurez :**

- écrire l'équation de la déformée et choisir les conditions données par les appuis (exercice 2) ;
- calculer une flèche et une rotation, par intégration ou avec le formulaire (exercices 1 à 3) ;
- additionner les effets de plusieurs charges (exercices 3 et 6) ;
- trouver où une poutre fléchit le plus (exercices 4 et 5) ;
- choisir une section assez raide (exercices 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Une poutre qui résiste peut encore trop fléchir

Le cours sur les [contraintes normales en flexion](contraintes-flexion.md) vérifie qu'une poutre **résiste** : $\sigma_{\max} \le R_{pe}$. Cela ne suffit pas. Une poutre qui ne casse pas peut **trop plier** : le chariot d'un pont roulant monte une pente, un plancher vibre, une glissière d'usinage perd sa précision.

Le bureau d'études vérifie donc aussi la **rigidité** de la poutre : son déplacement doit rester petit.

::: facile
Une poutre peut résister et plier quand même.
Trop plier gêne la machine.
On vérifie donc 2 choses.
La poutre résiste.
La poutre plie peu.
:::

## La déformée, la flèche et la rotation

Sous la charge, la ligne moyenne de la poutre, droite au départ, se courbe. Le point d'abscisse $x$ descend ou monte d'un petit **déplacement vertical** $y(x)$, compté positif vers le haut ($+\vec{y}$). La fonction $x \mapsto y(x)$ s'appelle la **déformée**.

La **flèche** $f$ est le plus grand déplacement, en valeur absolue. La **rotation** de la section d'abscisse $x$ est l'angle dont elle tourne : en petites déformations, elle vaut la pente $y'(x)$, en radians.

![Console encastrée en A et chargée en bout B par F vers le bas : ligne moyenne avant chargement en tirets gris, déformée y(x) en bleu, tracée avec la formule exacte, échelle verticale exagérée ; en x, le déplacement y(x) négatif ; en B, la flèche f et la rotation θB, angle entre la tangente et l'horizontale](img/def-grandeurs.svg)

**Sur le schéma.**

- **Tirets gris.** La ligne moyenne avant chargement, droite.
- **Courbe bleue.** La déformée : $y(x) < 0$ partout, la console descend.
- **Flèche rouge.** La flèche $f = |y(L)|$, au bout libre.
- **Angle violet.** La rotation $\theta_B$ de la section du bout, entre la tangente et l'horizontale.
- **Interprétation.** Les déplacements réels font quelques millimètres sur des mètres : on exagère toujours l'échelle verticale pour les voir.

::: facile
La poutre droite devient courbe.
Chaque point descend de y(x).
La flèche f est la plus grande descente.
La rotation est la pente de la courbe.
:::

## Le moment fléchissant courbe la poutre

Le moment fléchissant $M_{fz}$ courbe chaque petit tronçon : plus il est grand, plus la courbure est forte. Une poutre raide, avec un grand produit $E\,I_{Gz}$, se courbe moins. En additionnant ces petites courbures le long de la poutre, on retrouve la déformée : c'est une **double intégration**.

```mermaid
flowchart TB
    A["Charges et appuis"] --> B["Moment fléchissant<br/>Mfz(x)"]
    B --> C["Courbure<br/>1/ρ = Mfz/(E I)"]
    C --> D["Équation<br/>E I y'' = Mfz"]
    D --> E["1re intégration :<br/>rotation y'(x)"]
    E --> F["2e intégration :<br/>déformée y(x)"]
    F --> G["Flèche f ≤ f lim :<br/>rigidité"]
```

> **À retenir** : la déformée vérifie $E\,I_{Gz}\,y''(x) = M_{fz}(x)$ ; on l'intègre deux fois, et les **conditions aux limites** des appuis donnent les deux constantes. La flèche $f$ se compare ensuite à une **flèche limite** $f_{\lim}$.

::: facile
Le moment courbe la poutre.
Une poutre raide se courbe peu.
On intègre 2 fois pour trouver y(x).
Les appuis donnent les 2 constantes.
:::

# Les formules

## La courbure d'un tronçon fléchi

On isole un tronçon de longueur $dx$. Sous le moment $M_{fz}$, ses deux sections tournent l'une par rapport à l'autre d'un petit angle $d\theta$ autour d'un point $C$, le **centre de courbure**. La fibre neutre devient un arc de rayon $\rho$, le **rayon de courbure** ; son inverse $1/\rho$ est la **courbure**.

Le cours sur les [contraintes normales](contraintes-flexion.md) donne l'allongement relatif d'une fibre à la hauteur $y$, puis la contrainte. On en tire la courbure :

$$\frac{1}{\rho} = \frac{M_{fz}}{E\,I_{Gz}}$$

::: demonstration Le lien entre courbure et moment

**Données.** Une fibre à la hauteur $y$ ; la fibre neutre a le rayon $\rho$ ; matériau élastique de module $E$ ; contrainte de flexion $\sigma = -M_{fz}\,y / I_{Gz}$.

**On cherche.** $1/\rho$ en fonction de $M_{fz}$.

**Raisonnement.** Démonstration directe : on écrit la même contrainte de deux façons, par la géométrie du tronçon et par la formule de flexion.

:::: calcul Deux écritures de la même contrainte
- [3] Les sections restent planes : la fibre neutre a la longueur $\rho\,d\theta$. Une fibre à la hauteur $y$ a la longueur :

  $$(\rho - y)\,d\theta$$

- [4] Son allongement relatif est la variation de longueur divisée par la longueur initiale. On simplifie par $d\theta$ :

  $$\varepsilon = \frac{(\rho - y)\,d\theta - \rho\,d\theta}{\rho\,d\theta} = -\frac{y}{\rho}$$

- [3] Loi de Hooke, $\sigma = E\,\varepsilon$ :

  $$\sigma = -\frac{E\,y}{\rho}$$

- [4] On égale avec $\sigma = -M_{fz}\,y / I_{Gz}$ et on simplifie par $-y$, pour $y \neq 0$ :

  $$\frac{E}{\rho} = \frac{M_{fz}}{I_{Gz}}$$

- [4] On divise les deux membres par $E$, non nul.
- [1] Résultat :

  $$\frac{1}{\rho} = \frac{M_{fz}}{E\,I_{Gz}}$$

::::

**Conclusion.** Avec des N·mm, des MPa et des mm⁴, la courbure est en mm⁻¹.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Relation contrainte-déformation et déformation-déplacement », p. 30](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf)

:::

**Ce que cela représente.**

- **Données.** Bras de la potence en IPE 180, une poutrelle en I : $M_{fz} = -9{,}81 \times 10^{6}$ N·mm à l'encastrement, $E = 210\,000$ MPa, $I_{Gz} = 1{,}317 \times 10^{7}$ mm⁴.
- **Méthode.** On divise le moment par la rigidité de flexion : $1/\rho = M_{fz} / (E\,I_{Gz}) = -9{,}81 \times 10^{6} / (2{,}766 \times 10^{12})$.
- **Résultat.** $1/\rho \approx -3{,}55 \times 10^{-6}$ mm⁻¹, soit un rayon $|\rho| \approx 282$ m.
- **Interprétation.** Un rayon de 282 m pour un bras de 2 m : la courbure est minuscule. Le signe moins dit que la concavité est tournée vers le bas.

![1. Tronçon de longueur dx soumis à Mfz > 0 : il se courbe vers le haut ; les deux sections tournent de dθ autour du centre de courbure C ; la fibre neutre a le rayon ρ, une fibre à y > 0 est raccourcie. 2. Courbe y(x) : la tangente en M fait l'angle θ avec l'horizontale, tan θ = y'(x)](img/def-courbure.svg)

**Sur le schéma.**

- **Panneau 1.** Avec $M_{fz} > 0$, le tronçon sourit : le centre $C$ est au-dessus, la fibre rouge du haut raccourcit, celle du bas s'allonge.
- **Panneau 2.** La tangente à la déformée fait l'angle $\theta$ avec l'horizontale ; quand on avance sur la courbe, $\theta$ varie : c'est la courbure.
- **Interprétation.** La courbure $1/\rho$ est la vitesse de rotation de la tangente le long de la ligne moyenne.

## L'équation de la déformée

Il reste à relier la courbure à la fonction $y(x)$. Pour une courbe quelconque, la courbure s'écrit $y'' / (1 + y'^2)^{3/2}$. La démonstration ci-dessous retrouve ce résultat de géométrie des courbes.

En petites déformations, la pente $y'$ reste de l'ordre de $10^{-3}$, et $y'^2$ est négligeable devant 1. On obtient l'**équation de la déformée**, dans la convention de signe de ce fil :

$$E\,I_{Gz}\,y''(x) = M_{fz}(x)$$

**Ce que cela représente.**

- **Données.** Bras de la potence : pente maximale $|y'| = 3{,}55 \times 10^{-3}$ (exemple travaillé).
- **Méthode.** On calcule le terme négligé : $y'^2 = (3{,}55 \times 10^{-3})^2 \approx 1{,}26 \times 10^{-5}$.
- **Résultat.** $(1 + y'^2)^{3/2} \approx 1{,}000\,02$ : l'erreur commise vaut 0,002 %.
- **Interprétation.** Le signe est cohérent : $M_{fz} > 0$ donne $y'' > 0$, une courbe tournée vers le haut, comme le tronçon du panneau 1.

**Attention à la lettre $y$.** Seule, dans $\sigma = -M_{fz}\,y / I_{Gz}$, elle désigne la hauteur d'une fibre dans la section. Ici, $y(x)$ est le déplacement de la ligne moyenne.

::: demonstration L'équation de la déformée

**Données.** $1/\rho = M_{fz} / (E\,I_{Gz})$ ; déformée $x \mapsto y(x)$, de pente petite.

**On cherche.** Le lien entre $M_{fz}(x)$ et la fonction $y(x)$.

**Raisonnement.** Démonstration directe : on exprime la courbure de la courbe $y(x)$ avec ses dérivées, on la simplifie, puis on l'égale à la courbure due au moment.

:::: calcul De la courbure à la dérivée seconde
- [3] La tangente à la courbe fait l'angle $\theta$ avec l'horizontale, avec $\tan\theta = y'$. La courbure est la dérivée de $\theta$ par rapport à la longueur d'arc $s$ :

  $$\frac{1}{\rho} = \frac{d\theta}{ds}$$

- [4] On dérive $\theta = \arctan(y')$ par rapport à $x$ (dérivée de $\arctan u$ : $u' / (1 + u^2)$), puis on utilise $ds = \sqrt{1 + y'^2}\,dx$ (théorème de Pythagore sur un petit arc) :

  $$\frac{1}{\rho} = \frac{y''}{1 + y'^2} \times \frac{1}{\sqrt{1 + y'^2}} = \frac{y''}{\left(1 + y'^2\right)^{3/2}}$$

- [4] Petites déformations : $|y'|$ de l'ordre de $10^{-3}$, donc $y'^2$ de l'ordre de $10^{-6}$, négligeable devant 1. Le dénominateur vaut 1 à $10^{-5}$ près.
- [3] Il reste $1/\rho \approx y''$ ; on égale avec $M_{fz}/(E\,I_{Gz})$ et on multiplie par $E\,I_{Gz}$.
- [1] Résultat :

  $$E\,I_{Gz}\,y''(x) = M_{fz}(x)$$

::::

**Conclusion.** En petites déformations, $E\,I_{Gz}\,y''(x) = M_{fz}(x)$, avec $M_{fz}$ en N·mm, $E$ en MPa, $I_{Gz}$ en mm⁴ et $y$ en mm.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Déformée de la fibre moyenne », p. 42](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) pour la courbure et l'équation ; le calcul de la courbure est détaillé pour ce cours.

:::

**Ce que cette équation oublie.** L'effort tranchant déforme aussi un peu la poutre. On le néglige pour une poutre longue devant sa hauteur, comme toutes celles de ce cours.

## Intégrer deux fois avec les conditions aux limites

On intègre l'équation de la déformée une première fois : on obtient la **rotation** $y'(x)$, à une constante $C_1$ près. On intègre une seconde fois : on obtient la **déformée** $y(x)$, à une constante $C_2$ près.

$$E\,I_{Gz}\,y'(x) = \int M_{fz}(x)\,dx + C_1$$

::: demonstration Pourquoi deux constantes

**Données.** $E\,I_{Gz}$ est constant le long de la poutre ; $E\,I_{Gz}\,y''(x) = M_{fz}(x)$. On note $P$ une primitive de $M_{fz}$ et $Q$ une primitive de $P$.

**On cherche.** Toutes les fonctions $y$ possibles.

**Raisonnement.** Démonstration directe : deux primitives d'une même fonction sur un intervalle diffèrent d'une constante ; on applique ce résultat deux fois.

:::: calcul Deux primitives successives
- [3] $E\,I_{Gz}\,y'$ est une primitive de $M_{fz}$, comme $P$ :

  $$E\,I_{Gz}\,y'(x) = P(x) + C_1$$

- [4] Une primitive de la constante $C_1$ est $x \mapsto C_1\,x$.
- [1] Résultat :

  $$E\,I_{Gz}\,y(x) = Q(x) + C_1\,x + C_2$$

::::

**Conclusion.** Il reste 2 constantes : $C_1$ en N·mm² et $C_2$ en N·mm³. Il faut 2 conditions pour les fixer.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Méthode de la double intégration », p. 46-48](https://freddy.univ-tln.fr/en/Doc/RDM.pdf)

:::

Les deux constantes viennent des **conditions aux limites**, c'est-à-dire de ce que les appuis empêchent :

| Liaison | Ce qu'elle empêche | Conditions |
|---|---|---|
| encastrement en $x = a$ | le déplacement et la rotation | $y(a) = 0$ et $y'(a) = 0$ |
| appui simple ou articulation en $x = a$ | le déplacement seulement | $y(a) = 0$ |
| axe de symétrie en $x = a$ (charge et appuis symétriques) | la rotation, par symétrie | $y'(a) = 0$ |

**Ce que cela représente.**

- **Données.** Une console encastrée en $x = 0$, ou une poutre sur deux appuis en $x = 0$ et $x = L$.
- **Méthode.** Console : $y(0) = 0$ et $y'(0) = 0$ ; deux appuis : $y(0) = 0$ et $y(L) = 0$.
- **Résultat.** 2 conditions pour 2 constantes. Pour la console, $y'(0) = 0$ fixe $C_1$, puis $y(0) = 0$ fixe $C_2$ : la déformée est unique.
- **Interprétation.** L'encastrement donne ses deux conditions au même point ; la poutre sur deux appuis en donne une à chaque bout.

## Les quatre cas usuels

En intégrant une fois pour toutes les cas les plus courants, on obtient un formulaire. Les flèches sont données en valeur absolue ; les rotations aussi, à l'encastrement ou aux appuis :

| Cas | Flèche $f$ | Où | Rotation |
|---|---|---|---|
| console, charge $F$ en bout | $F\,L^3/(3\,E\,I)$ | au bout | $F\,L^2/(2\,E\,I)$ au bout |
| console, charge répartie $q$ | $q\,L^4/(8\,E\,I)$ | au bout | $q\,L^3/(6\,E\,I)$ au bout |
| deux appuis, $F$ au milieu | $F\,L^3/(48\,E\,I)$ | au milieu | $F\,L^2/(16\,E\,I)$ aux appuis |
| deux appuis, charge répartie $q$ | $5\,q\,L^4/(384\,E\,I)$ | au milieu | $q\,L^3/(24\,E\,I)$ aux appuis |

![Les quatre cas usuels, déformées exactes à échelle verticale exagérée en tirets bleus : 1. console, charge F en bout, f = F L³/(3 E I) ; 2. console, charge répartie q, f = q L⁴/(8 E I) ; 3. deux appuis, F au milieu, f = F L³/(48 E I) ; 4. deux appuis, charge répartie q, f = 5 q L⁴/(384 E I)](img/def-cas-usuels.svg)

**Sur le schéma.**

- **Panneaux 1 et 2.** La console descend le plus au bout libre, et sa tangente reste horizontale à l'encastrement.
- **Panneaux 3 et 4.** La poutre sur deux appuis descend le plus au milieu, où la tangente est horizontale par symétrie.
- **Interprétation.** La flèche varie comme $L^3$ (charge ponctuelle) ou $L^4$ (charge répartie) : doubler la portée multiplie la flèche par 8 ou par 16.

Le cas 1 est démontré dans l'exemple travaillé, le cas 4 dans l'exercice 2, le cas 2 dans l'exercice 3. Voici le cas 3, qui utilise la condition de symétrie.

::: demonstration Deux appuis, charge au milieu

**Données.** Portée $L$, charge $F$ vers le bas en $x = L/2$, rigidité $E\,I$ constante. Par symétrie, chaque appui porte $F/2$.

**On cherche.** La flèche $f$ au milieu.

**Raisonnement.** Démonstration directe : on intègre deux fois sur la moitié gauche ; l'appui et la symétrie donnent les constantes.

:::: calcul Deux appuis, charge F au milieu
- [3] Sur $[0\,;\,L/2]$, par la gauche, seule la réaction $F/2$ de l'appui $A$ agit : $M_{fz}(x) = F\,x/2$. L'équation de la déformée s'écrit :

  $$E\,I\,y''(x) = \frac{F\,x}{2}$$

- [4] Une primitive de $x \mapsto x$ est $x \mapsto x^2/2$. On intègre une fois :

  $$E\,I\,y'(x) = \frac{F\,x^2}{4} + C_1$$

- [4] Par symétrie, la tangente est horizontale au milieu : $y'(L/2) = 0$, donc $F\,L^2/16 + C_1 = 0$, d'où $C_1 = -F\,L^2/16$.
- [3] Une primitive de $x \mapsto x^2$ est $x \mapsto x^3/3$. On intègre une seconde fois :

  $$E\,I\,y(x) = \frac{F\,x^3}{12} - \frac{F\,L^2\,x}{16} + C_2$$

- [4] Appui en $A$ : $y(0) = 0$, donc $C_2 = 0$.
- [4] Au milieu, $x = L/2$ : $E\,I\,y(L/2) = F\,L^3/96 - F\,L^3/32 = F\,L^3/96 - 3\,F\,L^3/96 = -2\,F\,L^3/96 = -F\,L^3/48$ ; on divise par $E\,I$.
- [1] Résultat, la flèche au milieu :

  $$y\left(\frac{L}{2}\right) = -\frac{F\,L^3}{48\,E\,I} \qquad f = \frac{F\,L^3}{48\,E\,I}$$

::::

**Conclusion.** $f = F\,L^3/(48\,E\,I)$, en mm avec des N, des mm et des MPa.

**Source.** [Frédéric Golay, *Résistance des matériaux*, université de Toulon, « Méthode de la double intégration », p. 46-48](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) pour la méthode ; elle est appliquée ici à la charge centrée.

:::

## Le principe de superposition

L'équation $E\,I\,y'' = M_{fz}$ est **linéaire** : si deux charges agissent ensemble, leurs moments s'additionnent, donc leurs déformées aussi. Tant que le matériau reste élastique et les déplacements petits :

$$y_{1+2}(x) = y_1(x) + y_2(x)$$

::: demonstration La somme des déformées convient

**Données.** Même poutre, mêmes appuis. La charge 1 donne le moment $M_1$ et la déformée $y_1$ ; la charge 2 donne $M_2$ et $y_2$. Ensemble, elles donnent le moment $M_1 + M_2$, car les équations d'équilibre sont linéaires.

**On cherche.** La déformée sous les deux charges.

**Raisonnement.** Démonstration directe : on vérifie que $y_1 + y_2$ satisfait l'équation et les conditions des appuis ; la solution étant unique, c'est elle.

:::: calcul Additionner deux équations
- [3] La dérivée seconde d'une somme est la somme des dérivées secondes :

  $$E\,I\,(y_1 + y_2)'' = E\,I\,y_1'' + E\,I\,y_2''$$

- [4] On remplace chaque terme : $E\,I\,y_1'' = M_1$ et $E\,I\,y_2'' = M_2$.
- [4] Aux appuis, $y_1$ et $y_2$ sont nulles, donc leur somme aussi ; de même pour les pentes à un encastrement.
- [1] Résultat :

  $$E\,I\,(y_1 + y_2)'' = M_1 + M_2$$

::::

**Conclusion.** $y_1 + y_2$, en mm, est la déformée sous les deux charges réunies.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Relation contrainte-déformation et déformation-déplacement », p. 30](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) pour l'équation de départ ; l'addition est faite pour ce cours.

:::

**Ce que cela représente.**

- **Données.** Bras de la potence : flèche due au palan $f_F = 4{,}73$ mm, flèche due au poids propre du profilé $f_q = 0{,}133$ mm (exercice 3).
- **Méthode.** Les deux flèches sont au même point, le bout : $f = f_F + f_q = 4{,}73 + 0{,}133$.
- **Résultat.** $f \approx 4{,}86$ mm.
- **Interprétation.** On découpe un chargement compliqué en cas usuels du formulaire, puis on additionne. On n'additionne que des flèches **au même point** : sinon, on additionne les fonctions $y(x)$.

## La condition de rigidité

La **condition de rigidité** compare la flèche calculée à une **flèche limite** $f_{\lim}$, fixée par le cahier des charges, souvent comme une fraction de la portée $L$ :

$$f \le f_{\lim}$$

::: demonstration Le moment quadratique qui suffit

**Données.** Une flèche qui s'écrit $f = K/(E\,I)$, où $K$ ne dépend que des charges et de la portée ; par exemple $K = F\,L^3/48$ pour le cas 3. $E$, $I$, $K$ et $f_{\lim}$ sont positifs.

**On cherche.** Le plus petit $I$ qui respecte la condition de rigidité.

**Raisonnement.** Démonstration directe : on multiplie, puis on divise l'inégalité par des nombres positifs, ce qui garde son sens.

:::: calcul Isoler le moment quadratique
- [3] Condition de rigidité :

  $$\frac{K}{E\,I} \le f_{\lim}$$

- [4] On multiplie les deux membres par $I$, puis on les divise par $f_{\lim}$.
- [1] Résultat :

  $$I \geq \frac{K}{E\,f_{\lim}}$$

::::

**Conclusion.** Avec $K$ en N·mm³, $E$ en MPa et $f_{\lim}$ en mm, $I$ est en mm⁴. On prend ensuite le premier profilé au-dessus.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « Critère de dimensionnement », p. 30](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) pour le critère de rigidité ; $I$ est isolé pour ce cours.

:::

**Ce que cela représente.**

- **Données.** Repères pour les bâtiments en acier, dans l'annexe nationale française de l'Eurocode 3 : $L/200$ pour une toiture courante, $L/400$ pour un plancher qui porte des poteaux.
- **Méthode.** Pour une portée $L = 6$ m et la limite $L/500$, choix courant de bureau d'études pour une poutre de pont roulant : $f_{\lim} = L/500 = 6\,000/500$.
- **Résultat.** $f_{\lim} = 12$ mm.
- **Interprétation.** Plus la machine exige de précision, plus la limite est sévère. Pour les chemins de roulement, la partie 6 de l'Eurocode 3 donne ses propres valeurs : c'est elle qu'on lit pour un projet réel.

| Symbole | Signification | Exemple GMP |
|---|---|---|
| $y(x)$ | déformée : déplacement vertical, positif vers le haut (mm) | bras de la potence : $y(2\text{ m}) = -4{,}73$ mm |
| $y'(x)$ | rotation de la section, pente de la déformée (rad) | bout du bras : $-3{,}55 \times 10^{-3}$ rad |
| $f$ | flèche : plus grand déplacement, en valeur absolue (mm) | bras de la potence : 4,73 mm |
| $\rho$, $1/\rho$ | rayon de courbure (mm), courbure (mm⁻¹) | encastrement du bras : $\rho \approx 282$ m |
| $E\,I_{Gz}$ | rigidité de flexion (N·mm²) | IPE 180 : $2{,}766 \times 10^{12}$ N·mm² |
| $C_1$, $C_2$ | constantes d'intégration | fixées par les appuis |
| $f_{\lim}$ | flèche limite (mm) | pont roulant de 6 m : $L/500 = 12$ mm |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    C["Contraintes normales<br/>en flexion"] --> D["Déformée<br/>et flèche"]
    Q["Moments<br/>quadratiques"] --> D
    M["Équations<br/>différentielles"] --> D
    I["Calcul intégral"] --> D
    D --> H["Poutres<br/>hyperstatiques (fil 4)"]
    D --> K["Castigliano<br/>(fil 4)"]
    D --> EF["Éléments finis<br/>de poutre (fil 6)"]
```

Ce cours prolonge les [contraintes normales en flexion](contraintes-flexion.md) : la même hypothèse des sections planes donne la contrainte et la courbure. Le [moment quadratique](moments-quadratiques.md) $I_{Gz}$ mesure ce que la forme de la section apporte à la raideur. En mathématiques, les [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) et le [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) donnent la méthode de double intégration.

La suite utilise la déformée partout. Une [poutre hyperstatique](../fil-4-stabilite-energie/poutres-hyperstatiques.md) a plus d'appuis que la statique n'en résout : les conditions de déplacement donnent les équations qui manquent.

Le [théorème de Castigliano](../fil-4-stabilite-energie/energie-castigliano-menabrea.md) calcule une flèche par l'énergie. Les [éléments finis de poutre](../fil-6-elements-finis/elements-finis-poutres.md) découpent la poutre en éléments dont la déformée est un polynôme de degré 3, celui des cas usuels.

# Exemple travaillé

**Le bras de la potence est une console de longueur $L = 2$ m en IPE 180, encastrée en $A$ ($x = 0$) en haut du poteau. Le palan exerce en $B$ ($x = L$) la charge $F = 4\,905$ N vers le bas. Calculer la déformée, la flèche et la rotation au bout.**

![Le bras de la potence à l'échelle : console en IPE 180 de longueur L = 2 m, encastrée en A en haut du poteau, charge F = 4 905 N vers le bas en B ; en médaillon, la section IPE 180, hauteur 180 mm et largeur 91 mm](img/def-console-ipe.svg)

**Étape 1, les données du profilé.** Le catalogue STAD des poutrelles IPE donne pour l'IPE 180 : $I_{Gz} = 1\,317$ cm⁴, soit $1{,}317 \times 10^{7}$ mm⁴. Acier S235 : $E = 210\,000$ MPa. La rigidité de flexion vaut :

$$E\,I_{Gz} = 210\,000 \times 1{,}317 \times 10^{7} = 2{,}766 \times 10^{12} \text{ N·mm²}$$

**Étape 2, le moment fléchissant.** Le [torseur de cohésion](../fil-1-bases/torseur-cohesion.md), calculé par la droite, donne pour $0 \le x \le L$ :

$$M_{fz}(x) = -F\,(L - x)$$

**Étape 3, la double intégration.**

:::: calcul Déformée de la console chargée en bout
- [3] Équation de la déformée, avec $M_{fz}(x) = -F\,(L - x)$, que l'on développe :

  $$E\,I\,y''(x) = F\,x - F\,L$$

- [4] Une primitive de $x \mapsto F\,x$ est $x \mapsto F\,x^2/2$ ; une primitive de la constante $-F\,L$ est $x \mapsto -F\,L\,x$.
- [3] Première intégration, la rotation :

  $$E\,I\,y'(x) = \frac{F\,x^2}{2} - F\,L\,x + C_1$$

- [4] Encastrement en $A$ : la section ne tourne pas, $y'(0) = 0$. En $x = 0$, les deux premiers termes sont nuls, donc $C_1 = 0$.
- [4] Une primitive de $x \mapsto x^2/2$ est $x \mapsto x^3/6$ ; une primitive de $x \mapsto x$ est $x \mapsto x^2/2$.
- [3] Seconde intégration, la déformée :

  $$E\,I\,y(x) = \frac{F\,x^3}{6} - \frac{F\,L\,x^2}{2} + C_2$$

- [4] Encastrement en $A$ : le point ne bouge pas, $y(0) = 0$, donc $C_2 = 0$.
- [4] On met $F\,x^2/6$ en facteur : $F\,x^3/6 - 3\,F\,L\,x^2/6 = F\,x^2\,(x - 3\,L)/6$.
- [1] Résultat, pour $0 \le x \le L$ :

  $$y(x) = \frac{F\,x^2\,(x - 3\,L)}{6\,E\,I} \qquad y'(x) = \frac{F\,x\,(x - 2\,L)}{2\,E\,I}$$

::::

**Étape 4, la flèche et la rotation au bout.** En $x = L$, $x - 3\,L = -2\,L$ et $x - 2\,L = -L$ :

$$y(L) = -\frac{F\,L^3}{3\,E\,I} \qquad y'(L) = -\frac{F\,L^2}{2\,E\,I}$$

Application numérique, en N et mm, avec $L^3 = 8 \times 10^{9}$ mm³ :

$$f = \frac{4\,905 \times 8 \times 10^{9}}{3 \times 2{,}766 \times 10^{12}} \approx 4{,}73 \text{ mm}$$

Avec $L^2 = 4 \times 10^{6}$ mm², la rotation au bout vaut :

$$\theta_B = \frac{4\,905 \times 4 \times 10^{6}}{2 \times 2{,}766 \times 10^{12}} \approx 3{,}55 \times 10^{-3} \text{ rad}$$

soit $0{,}203°$, vers le bas.

**Étape 5, vérifier.** Dimensions : N·mm³ divisés par N·mm² donnent bien des mm. Rapport à la portée : $L/f = 2\,000/4{,}73 \approx 423$. La pente $3{,}55 \times 10^{-3}$ est bien petite devant 1 : l'hypothèse des petites déformations tient.

![Graphes exacts du bras de la potence (IPE 180, L = 2 m, F = 4 905 N) : en haut la déformée y(x) = F x² (x − 3L)/(6 E I), de 0 à l'encastrement à −4,73 mm au bout, −1,48 mm à mi-longueur ; en bas la rotation y'(x), de 0 à −3,55 mrad au bout ; échelle verticale exagérée environ 110 fois](img/def-graphe-ex.svg)

**Sur le graphe.**

- **Courbe bleue.** La déformée part de 0 avec une tangente horizontale (encastrement) et descend jusqu'à $y(L) = -4{,}73$ mm.
- **Point à mi-longueur.** $y(1\text{ m}) = F\,x^2\,(x - 3L)/(6EI) = 4\,905 \times 10^{6} \times (-5\,000) / (6 \times 2{,}766 \times 10^{12}) \approx -1{,}48$ mm : moins du tiers de la flèche.
- **Courbe violette.** La rotation est une parabole, de 0 à $-3{,}55$ mrad au bout.
- **Interprétation.** L'échelle verticale est exagérée environ 110 fois : à l'échelle, la déformée se confondrait avec un trait droit.

**Étape 6, interpréter.** Le bras descend de 4,73 mm sous 500 kg, soit $L/423$. Pour cette potence, le bureau d'études retient $f_{\lim} = L/250 = 8$ mm (choix du bureau d'études, faute de norme propre aux potences dans ce cours) : la condition $4{,}73 \le 8$ est vérifiée.

# Pièges classiques

> **Piège classique** : mélanger mètres et millimètres. **Copie fautive :** « bras de la potence : $f = 4\,905 \times 2^3 / (3 \times 210\,000 \times 1\,317) \approx 4{,}7 \times 10^{-5}$ ». **Diagnostic :** des mètres, des MPa et des cm⁴ dans la même formule. **Correction :** tout en N et en mm ; la flèche sort en mm, ici 4,73 mm.

> **Piège n°2** : bloquer la rotation sur un appui simple. **Copie fautive :** « exercice 2 : $y'(0) = 0$ et $y(0) = 0$ en $A$ ». **Diagnostic :** ce sont les conditions d'un encastrement ; avec elles, la poutre ne repose même plus sur l'appui $B$. **Correction :** un appui simple n'empêche que le déplacement : $y(0) = 0$ et $y(L) = 0$.

> **Piège n°3** : additionner deux flèches prises en deux points différents. **Copie fautive :** « palan au milieu du bras et poids propre : $f = 0{,}591 + 0{,}133$ ». **Diagnostic :** 0,591 mm est la flèche au milieu, 0,133 mm la flèche au bout. **Correction :** au bout, l'exercice 4 donne 1,478 mm pour le palan, donc $1{,}478 + 0{,}133 \approx 1{,}61$ mm.

> **Piège n°4** : oublier que la portée est au cube. **Copie fautive :** « bras deux fois plus long, donc flèche deux fois plus grande ». **Diagnostic :** la flèche de la console chargée au bout est proportionnelle à $L^3$. **Correction :** $2^3 = 8$ : elle passe de 4,73 à 37,9 mm.

> **Piège n°5** : choisir un acier plus résistant pour réduire la flèche. **Copie fautive :** « exercice 6 : on garde l'IPE 180, en acier S355 ». **Diagnostic :** tous les aciers de construction ont le même $E$, environ 210 000 MPa ; la flèche reste 19,3 mm. **Correction :** on augmente $I$, ou l'on réduit la portée.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La lame flexible d'une butée de posage

**Difficulté : 1/5**

**Énoncé.** Sur un posage d'usinage, une butée escamotable est une lame d'acier ($E = 210\,000$ MPa) de section 20 × 5 mm. Elle est encastrée à une extrémité et longue de $L = 100$ mm. La pièce appuie au bout avec $F = 20$ N, perpendiculairement à la face de 20 mm. La hauteur fléchie vaut $h = 5$ mm.

1. Calculer le moment quadratique $I_{Gz}$ de la lame.
2. Calculer la flèche et la rotation au bout avec le formulaire (cas 1).
3. En déduire la raideur de la butée, $k = F/f$.

**Solution**

1. **Section.** $I_{Gz} = 20 \times 5^3/12 \approx 208{,}3$ mm⁴.
2. **Bout de la lame.** $f = F\,L^3/(3\,E\,I) \approx 0{,}152$ mm et $\theta = F\,L^2/(2\,E\,I) \approx 2{,}29 \times 10^{-3}$ rad.
3. **Raideur.** $k = F/f = 3\,E\,I/L^3 \approx 131{,}25$ N/mm : il faut environ 131 N pour enfoncer la butée d'un millimètre.

::: demonstration

**Données.** $b = 20$ mm ; $h = 5$ mm ; $L = 100$ mm ; $F = 20$ N au bout ; $E = 210\,000$ MPa ; encastrement en $x = 0$.

**On cherche.** $I_{Gz}$, la flèche $f$, la rotation $\theta$ au bout et la raideur $k$.

**Raisonnement.** Démonstration directe : on applique le cas 1 du formulaire, démontré dans l'exemple travaillé, à la console chargée en bout.

:::: calcul Flèche de la lame de butée
- [3] Moment quadratique du rectangle, la hauteur fléchie étant $h = 5$ mm :

  $$I_{Gz} = \frac{b\,h^3}{12}$$

- [3] Cas 1 du formulaire, flèche et rotation au bout :

  $$f = \frac{F\,L^3}{3\,E\,I} \qquad \theta = \frac{F\,L^2}{2\,E\,I}$$

- [3] Raideur, en divisant $F$ par $f$ :

  $$k = \frac{3\,E\,I}{L^3}$$

- [2] Section : $I_{Gz} = 20 \times 5^3/12 \approx 208{,}3$ mm⁴.
- [4] On calcule une fois le produit $E\,I$, qui sert trois fois : $E\,I \approx 4{,}375 \times 10^{7}$ N·mm².
- [2] Flèche : $20 \times 10^{6}/(3 \times 4{,}375 \times 10^{7}) \approx 0{,}152$ mm.
- [2] Rotation : $20 \times 10^{4}/(8{,}75 \times 10^{7}) \approx 2{,}29 \times 10^{-3}$ rad.
- [1] Résultat :

  $$k = \frac{3 \times 4{,}375 \times 10^{7}}{10^{6}} \approx 131{,}25 \text{ N/mm}$$

::::

**Conclusion.** $I_{Gz} \approx 208{,}3$ mm⁴ ; la lame fléchit de 0,152 mm et tourne de $2{,}29 \times 10^{-3}$ rad au bout ; sa raideur vaut environ 131,25 N/mm.

:::

```python run
YOUNG = 210_000.0  # MPa
WIDTH = 20.0  # mm
THICKNESS = 5.0  # mm, bent height
LENGTH = 100.0  # mm
FORCE = 20.0  # N


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")
    return text.replace("-", "−")


inertia = WIDTH * THICKNESS ** 3 / 12
ei = YOUNG * inertia
deflection = FORCE * LENGTH ** 3 / (3 * ei)
rotation = FORCE * LENGTH ** 2 / (2 * ei)
print(f"I_Gz = {fr(inertia, 1)} mm⁴")
print(f"f = {fr(deflection, 3)} mm, "
      f"rotation = {fr(rotation * 1000, 2)} × 10⁻³ rad")
print(f"k = {fr(FORCE / deflection, 2)} N/mm")
for x in (25.0, 50.0, 75.0, 100.0):
    y = FORCE * x ** 2 * (x - 3 * LENGTH) / (6 * ei)
    print(f"x = {fr(x)} mm : y = {fr(y, 4)} mm")
```

![Exercice 1 : graphe exact de la déformée y(x) = F x² (x − 3L) / (6 E I) de la lame de butée 20 × 5 mm, L = 100 mm, F = 20 N, pour x de 0 à 100 mm ; tangente horizontale à l'encastrement, y = −0,0476 mm à mi-longueur et −0,152 mm au bout ; échelle verticale très exagérée](img/def-lame.svg)

**Sur le graphe.**

- **Courbe bleue.** La lame part à l'horizontale de l'encastrement et descend de plus en plus vite : $-0{,}0476$ mm à mi-longueur, $-0{,}152$ mm au bout.
- **Point orange.** La flèche au bout, 0,152 mm, vaut 3,2 fois celle du milieu : la courbe est de degré 3.
- **Interprétation.** Une butée doit être raide : avec 131 N/mm, un appui de 20 N ne la fait reculer que de 0,15 mm.

## Exercice 2 — Poutre sur deux appuis sous charge uniforme

**Difficulté : 2/5**

Une passerelle d'atelier repose sur une articulation en $A$ ($x = 0$) et un appui simple en $B$ ($x = L = 4$ m). La poutre est un IPE 180 ($E\,I = 2{,}766 \times 10^{12}$ N·mm²) ; elle porte une charge uniforme $q = 3$ kN/m, soit 3 N/mm, vers le bas.

1. Écrire $M_{fz}(x)$.
2. Intégrer l'équation de la déformée et trouver $y(x)$.
3. En déduire la flèche au milieu, $5\,q\,L^4/(384\,E\,I)$, et la rotation en $A$ ; faire l'application numérique.

**Solution**

1. **Moment.** Par symétrie, $Y_A = Y_B = q\,L/2$. Par la gauche, $M_{fz}(x) = q\,L\,x/2 - q\,x^2/2$, positif : la poutre sourit.
2. **Déformée.** Deux intégrations, $y(0) = 0$ et $y(L) = 0$ : $y(x) = -q\,x\,(L^3 - 2\,L\,x^2 + x^3)/(24\,E\,I)$.
3. **Valeurs.** $f = 5\,q\,L^4/(384\,E\,I) \approx 3{,}62$ mm au milieu ; $|y'(0)| = q\,L^3/(24\,E\,I) \approx 2{,}89 \times 10^{-3}$ rad.

::: demonstration

**Données.** $L = 4\,000$ mm ; $q = 3$ N/mm vers le bas ; $E\,I = 2{,}766 \times 10^{12}$ N·mm² ; articulation en $A$, appui simple en $B$.

**On cherche.** $M_{fz}(x)$, $y(x)$, la flèche $f$ et la rotation en $A$.

**Raisonnement.** Démonstration directe : le PFS et le torseur de cohésion donnent le moment, puis on intègre deux fois l'équation de la déformée et l'on fixe les constantes avec les deux appuis.

**Étape 1, le moment fléchissant.** Par symétrie et par le PFS, chaque appui porte la moitié de la charge totale $q\,L$ :

$$Y_A = \frac{q\,L}{2}$$

Par la gauche, le moment fléchissant est l'opposé du moment en $G$ des actions sur la partie I. La réaction $Y_A$ est à la distance $x$ de $G$. La charge $q\,x$ a sa résultante au milieu de $[0\,;\,x]$, à la distance $x/2$ :

$$M_{fz}(x) = \frac{q\,L\,x}{2} - \frac{q\,x^2}{2}$$

**Étape 2, la double intégration.**

:::: calcul Déformée de la poutre sous charge uniforme
- [3] Équation de la déformée :

  $$E\,I\,y''(x) = \frac{q\,L\,x}{2} - \frac{q\,x^2}{2}$$

- [4] Primitives : $x \mapsto x^2/2$ pour $x$, $x \mapsto x^3/3$ pour $x^2$.
- [3] Première intégration :

  $$E\,I\,y'(x) = \frac{q\,L\,x^2}{4} - \frac{q\,x^3}{6} + C_1$$

- [4] Primitives : $x \mapsto x^3/3$ pour $x^2$, $x \mapsto x^4/4$ pour $x^3$, $x \mapsto x$ pour 1.
- [3] Seconde intégration :

  $$E\,I\,y(x) = \frac{q\,L\,x^3}{12} - \frac{q\,x^4}{24} + C_1\,x + C_2$$

- [4] Articulation en $A$ : $y(0) = 0$, tous les termes en $x$ s'annulent, donc $C_2 = 0$.
- [4] Appui en $B$ : $y(L) = 0$, donc $q\,L^4/12 - q\,L^4/24 + C_1\,L = 0$, soit $q\,L^4/24 + C_1\,L = 0$ ; on divise par $L$ :

  $$C_1 = -\frac{q\,L^3}{24}$$

- [4] On remplace $C_1$ et on met $-q\,x/24$ en facteur : $2\,q\,L\,x^3/24 - q\,x^4/24 - q\,L^3\,x/24 = -q\,x\,(L^3 - 2\,L\,x^2 + x^3)/24$.
- [2] Déformée :

  $$y(x) = -\frac{q\,x\,\left(L^3 - 2\,L\,x^2 + x^3\right)}{24\,E\,I}$$

- [4] Au milieu, $x = L/2$ : $L^3 - 2\,L \times L^2/4 + L^3/8 = L^3\,(1 - 1/2 + 1/8) = 5\,L^3/8$, puis on multiplie par $x = L/2$ : $5\,L^4/16$ ; enfin $q \times 5\,L^4/16 / 24 = 5\,q\,L^4/384$.
- [3] Rotation en $A$ : $E\,I\,y'(0) = C_1 = -q\,L^3/24$.
- [1] Résultat :

  $$y\left(\frac{L}{2}\right) = -\frac{5\,q\,L^4}{384\,E\,I} \qquad y'(0) = -\frac{q\,L^3}{24\,E\,I}$$

::::

**Étape 3, application numérique.** Avec $L^4 = 2{,}56 \times 10^{14}$ mm⁴ :

$$f = \frac{5 \times 3 \times 2{,}56 \times 10^{14}}{384 \times 2{,}766 \times 10^{12}} \approx 3{,}62 \text{ mm}$$

Avec $L^3 = 6{,}4 \times 10^{10}$ mm³, la rotation en $A$ vaut :

$$|y'(0)| = \frac{3 \times 6{,}4 \times 10^{10}}{24 \times 2{,}766 \times 10^{12}} \approx 2{,}89 \times 10^{-3} \text{ rad}$$

**Conclusion.** $y(x) = -q\,x\,(L^3 - 2\,L\,x^2 + x^3)/(24\,E\,I)$ ; flèche au milieu $f \approx 3{,}62$ mm ; rotation aux appuis $2{,}89 \times 10^{-3}$ rad.

:::

```python run
YOUNG = 210_000.0  # MPa
INERTIA = 1317e4  # mm⁴, IPE 180
LOAD = 3.0  # N/mm
SPAN = 4000.0  # mm
ei = YOUNG * INERTIA


def fr(value, digits=0):
    text = f"{value:.{digits}f}".replace(".", ",")
    return text.replace("-", "−")


def deflection(x):
    return -LOAD * x * (SPAN**3 - 2 * SPAN * x**2 + x**3) / (24 * ei)


for x in (0.0, 1000.0, 2000.0, 3000.0, 4000.0):
    print(f"x = {fr(x / 1000)} m : y = {fr(deflection(x) + 0.0, 2)} mm")
f_formula = 5 * LOAD * SPAN**4 / (384 * ei)
slope_a = LOAD * SPAN**3 / (24 * ei)
print(f"flèche au milieu = {fr(f_formula, 2)} mm")
print(f"rotation en A = {fr(slope_a * 1000, 2)} × 10⁻³ rad")
```

![Graphe exact de la déformée de la poutre sur deux appuis (IPE 180, L = 4 m, q = 3 kN/m) : nulle en A et B, minimum −3,62 mm au milieu (x = 2 m), symétrique ; tangente en A en tirets, de pente y'(0) = −2,89 × 10⁻³](img/def-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe bleue.** La déformée est nulle aux appuis et symétrique ; son minimum, au milieu, vaut $-3{,}62$ mm.
- **Tirets.** La tangente en $A$ a la pente $y'(0) = -2{,}89 \times 10^{-3}$ : l'appui laisse la section tourner.
- **Interprétation.** $L/f = 4\,000/3{,}62 \approx 1\,106$ : la passerelle est très raide pour cette charge.

## Exercice 3 — Superposition : palan et poids propre du bras

**Difficulté : 3/5**

On reprend le bras de la potence (IPE 180, $L = 2$ m, $E\,I = 2{,}766 \times 10^{12}$ N·mm²). On tient compte maintenant de son **poids propre** : le catalogue STAD donne une masse linéique de 18,8 kg/m.

1. Calculer la charge répartie $q$ due au poids propre, en N/mm.
2. Intégrer l'équation de la déformée de la console sous $q$ seule et retrouver $f_q = q\,L^4/(8\,E\,I)$.
3. Par superposition avec le palan ($f_F = 4{,}73$ mm), calculer la flèche totale au bout.

**Solution**

1. **Charge.** $q = 18{,}8 \times 9{,}81 = 184{,}4$ N/m, soit $0{,}1844$ N/mm.
2. **Flèche due au poids propre.** $f_q = q\,L^4/(8\,E\,I) \approx 0{,}133$ mm.
3. **Total.** Les deux flèches sont au bout : $f = 4{,}73 + 0{,}133 \approx 4{,}86$ mm. Le poids propre n'ajoute que 2,8 %.

::: demonstration

**Données.** $L = 2\,000$ mm ; $m = 18{,}8$ kg/m ; $g = 9{,}81$ m/s² ; $E\,I = 2{,}766 \times 10^{12}$ N·mm² ; encastrement en $x = 0$ ; $f_F = 4{,}73$ mm.

**On cherche.** $q$, la déformée sous $q$, $f_q$, puis la flèche totale.

**Raisonnement.** Démonstration directe : on intègre deux fois l'équation de la déformée sous la charge répartie, puis on applique le principe de superposition, valable car l'équation est linéaire.

**Étape 1, la charge répartie.** Le poids d'un mètre de profilé :

$$q = m\,g$$

**Étape 2, la déformée sous le poids propre.** Par la droite, la partie II a la longueur $L - x$. Elle porte la charge $q\,(L - x)$ vers le bas, de résultante à mi-distance $(L - x)/2$ de $G$ :

$$M_{fz}(x) = -\frac{q\,(L - x)^2}{2}$$

:::: calcul Déformée de la console sous charge répartie
- [3] Équation de la déformée :

  $$E\,I\,y''(x) = -\frac{q\,(L - x)^2}{2}$$

- [4] Une primitive de $x \mapsto (L - x)^2$ est $x \mapsto -(L - x)^3/3$ (dérivée de la composée : le facteur $-1$ de $L - x$).
- [3] Première intégration :

  $$E\,I\,y'(x) = \frac{q\,(L - x)^3}{6} + C_1$$

- [4] Encastrement : $y'(0) = 0$, donc $q\,L^3/6 + C_1 = 0$, d'où $C_1 = -q\,L^3/6$.
- [4] Une primitive de $x \mapsto (L - x)^3$ est $x \mapsto -(L - x)^4/4$.
- [3] Seconde intégration :

  $$E\,I\,y(x) = -\frac{q\,(L - x)^4}{24} - \frac{q\,L^3\,x}{6} + C_2$$

- [4] Encastrement : $y(0) = 0$, donc $-q\,L^4/24 + C_2 = 0$, d'où $C_2 = q\,L^4/24$.
- [4] Au bout, $x = L$ : le premier terme est nul ; il reste $E\,I\,y(L) = -q\,L^4/6 + q\,L^4/24 = -4\,q\,L^4/24 + q\,L^4/24 = -3\,q\,L^4/24 = -q\,L^4/8$ ; on divise par $E\,I$.
- [1] Résultat :

  $$y(L) = -\frac{q\,L^4}{8\,E\,I} \qquad f_q = \frac{q\,L^4}{8\,E\,I}$$

::::

**Étape 3, application numérique.** $q = 18{,}8 \times 9{,}81 \approx 184{,}4$ N/m, soit $0{,}1844$ N/mm. Avec $L^4 = 1{,}6 \times 10^{13}$ mm⁴ :

$$\frac{0{,}1844 \times 1{,}6 \times 10^{13}}{8 \times 2{,}766 \times 10^{12}} \approx 0{,}133 \text{ mm}$$

**Étape 4, la superposition.** L'équation de la déformée est linéaire et les deux flèches sont au même point $B$ : on les additionne.

$$4{,}73 + 0{,}133 \approx 4{,}86 \text{ mm}$$

**Conclusion.** Le poids propre du bras donne $f_q \approx 0{,}133$ mm ; avec le palan, la flèche totale au bout vaut $f \approx 4{,}86$ mm.

:::

```python run
YOUNG = 210_000.0  # MPa
INERTIA = 1317e4  # mm⁴, IPE 180
LENGTH = 2000.0  # mm
GRAVITY = 9.81  # m/s2
HOOK_LOAD = 500 * GRAVITY  # N
MASS_PER_M = 18.8  # kg/m
ei = YOUNG * INERTIA


def fr(value, digits=0):
    text = f"{value:.{digits}f}".replace(".", ",")
    return text.replace("-", "−")


q = MASS_PER_M * GRAVITY / 1000  # N/mm
f_hook = HOOK_LOAD * LENGTH**3 / (3 * ei)
f_weight = q * LENGTH**4 / (8 * ei)
print(f"q = {fr(q, 4)} N/mm")
print(f"flèche due au palan = {fr(f_hook, 2)} mm")
print(f"flèche due au poids propre = {fr(f_weight, 3)} mm")
print(f"flèche totale = {fr(f_hook + f_weight, 2)} mm")
print(f"poids propre / palan = {fr(100 * f_weight / f_hook, 1)} %")
```

![Superposition sur le bras de la potence (IPE 180, L = 2 m), graphes exacts : déformée due au palan seul (orange, −4,73 mm au bout), due au poids propre seul (vert) et déformée totale, leur somme (bleu, −4,86 mm au bout) ; zoom sur le poids propre seul, −0,133 mm au bout](img/def-graphe-ex2.svg)

**Sur le graphe.**

- **Courbe orange en tirets.** Le palan seul : $-4{,}73$ mm au bout.
- **Courbe verte.** Le poids propre seul, presque confondue avec l'axe ; le zoom montre $-0{,}133$ mm au bout.
- **Courbe bleue.** La somme, point par point : $-4{,}86$ mm au bout.
- **Interprétation.** Pour ce bras, le poids propre est négligeable devant la charge ; sur une longue poutre légèrement chargée, ce n'est plus vrai (exercice 6).

## Exercice 4 — Le palan arrêté au milieu du bras

**Difficulté : 3/5**

**Énoncé.** On reprend le bras de la potence (IPE 180, $L = 2$ m, $E\,I = 2{,}766 \times 10^{12}$ N·mm²), encastré en $A$ ($x = 0$). Cette fois, le palan est arrêté au milieu du bras, en $C$ ($x = a = 1$ m), avec la même charge $F = 4\,905$ N. On néglige le poids propre.

1. Calculer la flèche et la rotation en $C$ avec le cas 1 du formulaire, appliqué à la console $AC$.
2. Que vaut $M_{fz}$ entre $C$ et le bout $B$ ? Quelle est la forme de la déformée sur $[a\,;\,L]$ ?
3. En déduire la flèche au bout $B$ et la comparer à celle du palan placé au bout.

**Solution**

1. **En $C$.** $f_C = F\,a^3/(3\,E\,I) \approx 0{,}591$ mm et $\theta_C = F\,a^2/(2\,E\,I) \approx 8{,}87 \times 10^{-4}$ rad.
2. **Entre $C$ et $B$.** Aucune charge sur $CB$ : $M_{fz} = 0$, donc $y'' = 0$ et la déformée y est un segment de droite, tangent à la courbe en $C$.
3. **Au bout.** $f_B = f_C + \theta_C\,(L - a) \approx 0{,}591 + 0{,}887 = 1{,}478$ mm, soit 5/16 des 4,73 mm du palan placé au bout.

::: demonstration

**Données.** $E\,I = 2{,}766 \times 10^{12}$ N·mm² ; $F = 4\,905$ N en $x = a = 1\,000$ mm ; $L = 2\,000$ mm ; encastrement en $x = 0$.

**On cherche.** $f_C$, $\theta_C$, la forme de $y$ sur $[a\,;\,L]$ et $f_B$.

**Raisonnement.** Démonstration directe : sur $[0\,;\,a]$, la console $AC$ est dans le cas 1 ; sur $[a\,;\,L]$, le moment est nul et la déformée prolonge la tangente en $C$.

:::: calcul Flèche au bout quand la charge est au milieu
- [3] Sur $[0\,;\,a]$, par la droite, seule $F$ agit : $M_{fz}(x) = -F\,(a - x)$. C'est le cas 1 avec la longueur $a$ :

  $$f_C = \frac{F\,a^3}{3\,E\,I} \qquad \theta_C = \frac{F\,a^2}{2\,E\,I}$$

- [4] Sur $]a\,;\,L]$, la partie à droite de la coupure ne porte rien : $M_{fz} = 0$, donc $E\,I\,y'' = 0$ ; la fonction $y$ est affine, de pente constante $y'(a) = -\theta_C$.
- [4] La déformée est continue et dérivable en $C$ : la droite part de $y(a) = -f_C$ avec la pente $-\theta_C$.
- [3] Au bout, à la distance $L - a$ de $C$ :

  $$f_B = f_C + \theta_C\,(L - a) = \frac{F\,a^3}{3\,E\,I} + \frac{F\,a^2\,(L - a)}{2\,E\,I}$$

- [4] Avec $a = L/2$ : $f_B = F\,L^3/(24\,E\,I) + F\,L^3/(16\,E\,I) = 5\,F\,L^3/(48\,E\,I)$, soit $5/16$ de $F\,L^3/(3\,E\,I)$.
- [2] Application numérique : $f_C = 4\,905 \times 10^{9}/(8{,}298 \times 10^{12}) \approx 0{,}591$ mm et $\theta_C = 4\,905 \times 10^{6}/(5{,}532 \times 10^{12}) \approx 8{,}87 \times 10^{-4}$ rad.
- [1] Résultat :

  $$f_B \approx 0{,}591 + 8{,}87 \times 10^{-4} \times 1\,000 \approx 1{,}478 \text{ mm}$$

::::

**Conclusion.** $f_C \approx 0{,}591$ mm et $\theta_C \approx 8{,}87 \times 10^{-4}$ rad ; la déformée est droite entre $C$ et $B$ ; $f_B \approx 1{,}478$ mm, soit 5/16 de la flèche du palan placé au bout (4,73 mm).

:::

```python run
EI = 2.766e12  # N·mm², IPE 180
FORCE = 4905.0  # N
LOAD_X = 1000.0  # mm, hoist position a
LENGTH = 2000.0  # mm


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")
    return text.replace("-", "−")


def deflection(x):
    """y(x) for a load F at x = a on a cantilever, mm."""
    if x <= LOAD_X:
        return FORCE * x ** 2 * (x - 3 * LOAD_X) / (6 * EI)
    f_c = FORCE * LOAD_X ** 3 / (3 * EI)
    slope_c = FORCE * LOAD_X ** 2 / (2 * EI)
    return -f_c - slope_c * (x - LOAD_X)


f_c = FORCE * LOAD_X ** 3 / (3 * EI)
theta_c = FORCE * LOAD_X ** 2 / (2 * EI)
f_end = -deflection(LENGTH)
f_tip_load = FORCE * LENGTH ** 3 / (3 * EI)
print(f"f_C = {fr(f_c, 3)} mm, theta_C = {fr(theta_c * 1e4, 2)} × 10⁻⁴ rad")
print(f"f_B = {fr(f_end, 3)} mm")
print(f"palan au bout : {fr(f_tip_load, 2)} mm, "
      f"rapport = {fr(f_end / f_tip_load, 4)}")
```

![Exercice 4 : graphes exacts de la déformée du bras de la potence (IPE 180, L = 2 m, F = 4 905 N) ; palan au milieu (bleu) : cubique jusqu'à −0,591 mm en C (x = 1 m), puis droite jusqu'à −1,478 mm au bout ; palan au bout (tirets orange) : −4,73 mm au bout ; échelle verticale exagérée](img/def-palan-milieu.svg)

**Sur le graphe.**

- **Courbe bleue.** Jusqu'en $C$, la déformée est une cubique ; au-delà, c'est la tangente en $C$, un segment droit jusqu'à $-1{,}478$ mm.
- **Tirets orange.** Avec le palan au bout, la flèche vaut 4,73 mm : 3,2 fois plus.
- **Interprétation.** On n'additionne pas $f_C$ et une flèche « au bout » d'un autre cas : la partie non chargée suit la pente en $C$, ce qui ajoute $\theta_C\,(L - a)$.

## Exercice 5 — Le chariot décentré : où la poutre fléchit-elle le plus ?

**Difficulté : 4/5**

**Énoncé.** La poutre du pont roulant, en IPE 220 ($E\,I = 210\,000 \times 2\,772 \times 10^{4} \approx 5{,}821 \times 10^{12}$ N·mm²), a une portée $L = 6$ m entre l'articulation $A$ ($x = 0$) et l'appui simple $B$. Le chariot s'arrête en $C$, à $a = 4$ m de $A$ et $b = 2$ m de $B$, avec $F = 10$ kN. On néglige ici la charge répartie.

1. Écrire $M_{fz}(x)$ sur $[0\,;\,a]$ et sur $[a\,;\,L]$.
2. Intégrer l'équation de la déformée sur les deux zones et montrer que, sur $[0\,;\,a]$ : $y(x) = -F\,b\,x\,(L^2 - b^2 - x^2)/(6\,L\,E\,I)$.
3. Trouver l'abscisse $x_m$ de la flèche maximale et la flèche $f_{\max}$ ; comparer à la flèche au milieu et à celle du chariot centré.

**Solution**

1. **Moment.** $Y_A = F\,b/L$ ; sur $[0\,;\,a]$, $M_{fz} = F\,b\,x/L$ ; sur $[a\,;\,L]$, $M_{fz} = F\,b\,x/L - F\,(x - a)$.
2. **Déformée.** Deux intégrations par zone, raccord de $y$ et de $y'$ en $C$, puis $y(0) = y(L) = 0$ : on obtient la formule demandée.
3. **Maximum.** $y'(x_m) = 0$ donne $x_m = \sqrt{(L^2 - b^2)/3} \approx 3{,}266$ m, du côté de la plus grande longueur. $f_{\max} \approx 6{,}65$ mm, contre 6,59 mm au milieu (écart de 1 %) et 7,73 mm pour le chariot centré.

::: demonstration

**Données.** $L = 6\,000$ mm ; $a = 4\,000$ mm ; $b = 2\,000$ mm ; $F = 10\,000$ N ; $E\,I \approx 5{,}821 \times 10^{12}$ N·mm².

**On cherche.** $M_{fz}$ par zone, la fonction $y(x)$ sur $[0\,;\,a]$, $x_m$, $f_{\max}$ et la flèche au milieu.

**Raisonnement.** Démonstration directe : double intégration sur chaque zone ; la continuité de $y$ et de $y'$ en $C$ égale les constantes des deux zones, puis les appuis fixent celles qui restent.

:::: calcul Déformée sous une charge décentrée
- [3] Zone 1, $0 \le x \le a$ : $E\,I\,y_1'' = F\,b\,x/L$. Zone 2 : le terme $-F\,(x - a)$ s'ajoute. On intègre deux fois :

  $$E\,I\,y_2(x) = \frac{F\,b\,x^3}{6\,L} - \frac{F\,(x - a)^3}{6} + C_1\,x + C_2$$

- [4] Le terme en $(x - a)$ et sa dérivée sont nuls en $x = a$ : $y$ et $y'$ se raccordent en $C$ avec les **mêmes** constantes $C_1$ et $C_2$ dans les deux zones.
- [4] $y(0) = 0$ donne $C_2 = 0$. $y(L) = 0$, avec $L - a = b$, donne $F\,b\,L^2/6 - F\,b^3/6 + C_1\,L = 0$, d'où $C_1 = -F\,b\,(L^2 - b^2)/(6\,L)$.
- [3] Sur $[0\,;\,a]$, on met $F\,b\,x/(6\,L)$ en facteur :

  $$y(x) = -\frac{F\,b\,x\,(L^2 - b^2 - x^2)}{6\,L\,E\,I}$$

- [4] La dérivée de la fonction $x \mapsto x\,(L^2 - b^2 - x^2)$ vaut $L^2 - b^2 - 3\,x^2$ : elle s'annule en $x_m = \sqrt{(L^2 - b^2)/3}$. Comme $L^2 - b^2 = a\,(L + b)$, $x_m$ est dans $[0\,;\,a]$ dès que $a \geq b$.
- [4] En $x_m$, $L^2 - b^2 - x_m^2 = 2\,(L^2 - b^2)/3$ ; on remplace et on simplifie : $f_{\max} = F\,b\,(L^2 - b^2)^{3/2}/(9\sqrt{3}\,L\,E\,I)$.
- [4] Au milieu, $x = L/2$ : $f(L/2) = F\,b\,(3\,L^2 - 4\,b^2)/(48\,E\,I)$. Chariot centré : $F\,L^3/(48\,E\,I)$, le cas 3.
- [2] Application numérique : $x_m = \sqrt{32 \times 10^{6}/3} \approx 3\,266$ mm. Au milieu, 6,59 mm ; chariot centré, 7,73 mm.
- [1] Résultat :

  $$f_{\max} = \frac{10\,000 \times 2\,000 \times (32 \times 10^{6})^{3/2}}{9\sqrt{3} \times 6\,000 \times 5{,}821 \times 10^{12}} \approx 6{,}65 \text{ mm}$$

::::

**Conclusion.** Sur $[0\,;\,a]$, $y(x) = -F\,b\,x\,(L^2 - b^2 - x^2)/(6\,L\,E\,I)$ ; la flèche maximale, $f_{\max} \approx 6{,}65$ mm, est en $x_m \approx 3{,}266$ m ; au milieu, 6,59 mm ; chariot centré, 7,73 mm.

:::

```python run
import math

EI = 210_000.0 * 2772e4  # N·mm², IPE 220
SPAN = 6000.0  # mm
FORCE = 10_000.0  # N
POS_A = 4000.0  # mm, trolley from A
POS_B = SPAN - POS_A  # mm, trolley from B


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")
    return text.replace("-", "−")


def deflection(x):
    """Exact deflection for a point load at POS_A, mm (both zones)."""
    left = FORCE * POS_B * x ** 3 / (6 * SPAN)
    jump = FORCE * (x - POS_A) ** 3 / 6 if x > POS_A else 0.0
    c1 = -FORCE * POS_B * (SPAN ** 2 - POS_B ** 2) / (6 * SPAN)
    return (left - jump + c1 * x) / EI


x_max = math.sqrt((SPAN ** 2 - POS_B ** 2) / 3)
f_max = -deflection(x_max)
f_mid = -deflection(SPAN / 2)
f_centred = FORCE * SPAN ** 3 / (48 * EI)
print(f"x_m = {fr(x_max)} mm, f max = {fr(f_max, 2)} mm")
print(f"au milieu : {fr(f_mid, 2)} mm ({fr(100 * f_mid / f_max, 1)} % du maximum)")
print(f"chariot centré : {fr(f_centred, 2)} mm")
print(f"contrôle y(L) = {fr(deflection(SPAN) + 0.0, 6)} mm")
```

![Exercice 5 : graphe exact de la déformée de la poutre du pont roulant (IPE 220, L = 6 m) sous F = 10 kN en C (x = 4 m) ; minimum −6,65 mm en x ≈ 3,266 m, −6,59 mm au milieu (x = 3 m), −6,11 mm sous la charge ; en tirets, chariot centré : −7,73 mm au milieu ; échelle verticale exagérée](img/def-decentre.svg)

**Sur le graphe.**

- **Courbe bleue.** La flèche maximale, 6,65 mm, n'est pas sous la charge ($x = 4$ m) mais en $x \approx 3{,}266$ m, du côté de la plus longue travée.
- **Point violet.** Au milieu, 6,59 mm : 99 % du maximum. Pour cette charge, vérifier la rigidité au milieu suffit presque.
- **Tirets orange.** Chariot centré : 7,73 mm, le cas le plus défavorable.
- **Interprétation.** Pour une seule charge entre deux appuis, $x_m$ reste toujours entre $0{,}5\,L$ et $0{,}577\,L$ : la flèche maximale reste proche du milieu.

## Exercice 6 — Rigidité de la poutre du pont roulant

**Difficulté : 4/5**

On reprend l'exercice 6 du cours sur les [contraintes normales](contraintes-flexion.md), avec les mêmes données. La poutre d'un pont roulant d'atelier a une portée $L = 6$ m entre les galets qui roulent sur les deux rails. On la modélise par une poutre articulée en $A$ et en appui simple en $B$.

Le chariot et son palan exercent $P = 10$ kN au milieu ; la charge répartie $q = 0{,}5$ kN/m représente le poids propre et les équipements. En acier S235 avec $s = 1{,}5$, le cours sur les contraintes normales a retenu un **IPE 180** en résistance : $\sigma_{\max} \approx 117{,}9$ MPa $\le R_{pe} \approx 156{,}7$ MPa.

Pour la rigidité, le bureau d'études choisit la flèche limite $f_{\lim} = L/500$, valeur courante pour un pont roulant mais qui n'est pas une règle de ce cours.

![Montage de l'exercice 6 à l'échelle : poutre du pont roulant de 6 m entre les galets A et B qui roulent sur les rails, chariot et palan au milieu exerçant P = 10 kN, charge répartie q = 0,5 kN/m sur toute la poutre, poutre dessinée en IPE 180](img/def-montage-ex3.svg)

1. Calculer la flèche au milieu avec l'IPE 180 ($I = 1\,317$ cm⁴) et la comparer à $f_{\lim}$.
2. Quel moment quadratique minimal faut-il pour respecter $f_{\lim}$ ?
3. Choisir le profilé dans le catalogue : IPE 200 ($1\,943$ cm⁴) ou IPE 220 ($2\,772$ cm⁴).

**Solution**

1. **IPE 180.** Par superposition des cas 3 et 4 : $f = P\,L^3/(48\,E\,I) + 5\,q\,L^4/(384\,E\,I) \approx 16{,}27 + 3{,}05 = 19{,}3$ mm $> f_{\lim} = 12$ mm : **refusé**.
2. **Moment quadratique minimal.** $I_{\min} = (P\,L^3/48 + 5\,q\,L^4/384) / (E\,f_{\lim}) \approx 2\,121$ cm⁴.
3. **Choix.** L'IPE 200 ($1\,943 < 2\,121$ cm⁴) donne 13,1 mm : refusé. L'**IPE 220** donne 9,18 mm : accepté.

::: demonstration

**Données.** $L = 6\,000$ mm ; $P = 10\,000$ N au milieu ; $q = 0{,}5$ N/mm ; $E = 210\,000$ MPa ; $f_{\lim} = L/500$ ; catalogue STAD : IPE 180, 200, 220 de moments quadratiques $1\,317$, $1\,943$ et $2\,772$ cm⁴. L'IPE 180 a été retenu en résistance, avec $\sigma_{\max} \approx 117{,}9$ MPa $\le R_{pe} \approx 156{,}7$ MPa.

**On cherche.** La flèche de l'IPE 180, le moment quadratique minimal, puis le profilé.

**Raisonnement.** Démonstration directe : on superpose deux cas usuels de flèche maximale **au même point**, le milieu, puis on isole $I$ dans la condition de rigidité.

**Étape 1, la flèche limite.**

$$f_{\lim} = \frac{L}{500}$$

**Étape 2, la flèche en fonction de $I$.**

:::: calcul Flèche au milieu par superposition
- [3] Cas 3, charge $P$ au milieu : le calcul du cas 3 (section « Les quatre cas usuels ») donne $E\,I\,y_P(x) = P\,x^3/12 - P\,L^2\,x/16$ ; on met $-P\,x/48$ en facteur : $y_P(x) = -P\,x\,(3\,L^2 - 4\,x^2)/(48\,E\,I)$ sur $[0\,;\,L/2]$.
- [4] Au milieu, $x = L/2$ : $3\,L^2 - 4\,(L/2)^2 = 3\,L^2 - L^2 = 2\,L^2$.
- [4] On multiplie par $x = L/2$ : $P \times L/2 \times 2\,L^2 = P\,L^3$, donc $y_P(L/2) = -P\,L^3/(48\,E\,I)$.
- [3] Cas 4, charge répartie : l'exercice 2 donne $y_q(L/2) = -5\,q\,L^4/(384\,E\,I)$.
- [4] Les deux flèches maximales sont au même point, le milieu : le principe de superposition permet de les additionner.
- [3] On met $1/(E\,I)$ en facteur :

  $$f(I) = \frac{1}{E\,I}\left(\frac{P\,L^3}{48} + \frac{5\,q\,L^4}{384}\right)$$

- [2] Application numérique de la parenthèse, avec $L^3 = 2{,}16 \times 10^{11}$ mm³ et $L^4 = 1{,}296 \times 10^{15}$ mm⁴ : $4{,}5 \times 10^{13} + 8{,}4375 \times 10^{12} = 5{,}344 \times 10^{13}$ N·mm³.
- [1] Résultat, avec $I$ en mm⁴ :

  $$f(I) = \frac{5{,}344 \times 10^{13}}{210\,000 \times I}$$

::::

**Étape 3, l'IPE 180.** On remplace $I = 1{,}317 \times 10^{7}$ mm⁴ :

$$f = \frac{5{,}344 \times 10^{13}}{210\,000 \times 1{,}317 \times 10^{7}} \approx 19{,}3 \text{ mm}$$

La limite vaut $f_{\lim} = 6\,000/500 = 12$ mm. Or $19{,}3 > 12$ : l'IPE 180, suffisant en résistance, est trop souple.

**Étape 4, le moment quadratique minimal.** La condition $f(I) \le f_{\lim}$ s'écrit avec $I$ au dénominateur ; on multiplie par $I$, puis on divise par $f_{\lim}$, tous deux positifs : le sens de l'inégalité ne change pas.

$$I \ge \frac{5{,}344 \times 10^{13}}{210\,000 \times 12} \approx 2{,}121 \times 10^{7} \text{ mm⁴}$$

**Étape 5, le choix.** L'IPE 200 a $I = 1\,943$ cm⁴ $< 2\,121$ cm⁴ : refusé, sa flèche vaut 13,1 mm. L'IPE 220 a $I = 2\,772$ cm⁴ $\ge 2\,121$ cm⁴ ; sa flèche vaut :

$$f = \frac{5{,}344 \times 10^{13}}{210\,000 \times 2{,}772 \times 10^{7}} \approx 9{,}18 \text{ mm}$$

**Étape 6, comparer les deux critères.** En résistance, l'IPE 180 suffit ($117{,}9 \le 156{,}7$ MPa) ; en rigidité avec $L/500$, il faut l'IPE 220. Le critère de rigidité est ici plus sévère. Avec une limite moins exigeante, $L/250$, on aurait :

$$f_{\lim} = \frac{6\,000}{250} = 24 \text{ mm}$$

Or $19{,}3 \le 24$ : l'IPE 180 conviendrait. Le choix de la limite décide donc du profilé.

**Conclusion.** L'IPE 180 fléchit de 19,3 mm, plus que $f_{\lim} = L/500 = 12$ mm ; il faut $I \ge 2\,121$ cm⁴, et l'on retient l'IPE 220, de flèche 9,18 mm.

:::

```python run
YOUNG = 210_000.0  # MPa
SPAN = 6000.0  # mm
POINT_LOAD = 10_000.0  # N
LINE_LOAD = 0.5  # N/mm
F_LIMIT = SPAN / 500  # mm
CATALOGUE = {"IPE 180": 1317e4, "IPE 200": 1943e4, "IPE 220": 2772e4}  # mm⁴
F_LIMIT_LOOSE = SPAN / 250  # mm


def fr(value, digits=0):
    return f"{value:.{digits}f}".replace(".", ",")


load_term = POINT_LOAD * SPAN**3 / 48 + 5 * LINE_LOAD * SPAN**4 / 384
print(f"flèche limite = {F_LIMIT:.0f} mm")
for name, inertia in CATALOGUE.items():
    deflection = load_term / (YOUNG * inertia)
    verdict = "accepté" if deflection <= F_LIMIT else "refusé"
    print(f"{name} : f = {fr(deflection, 1)} mm, {verdict}")
i_min = load_term / (YOUNG * F_LIMIT)
print(f"I minimal = {fr(i_min / 1e4)} cm⁴")
f_ipe180 = load_term / (YOUNG * CATALOGUE["IPE 180"])
answer = "accepté" if f_ipe180 <= F_LIMIT_LOOSE else "refusé"
print(f"avec L/250 = {fr(F_LIMIT_LOOSE)} mm : IPE 180 {answer}")
```

![Poutre du pont roulant (L = 6 m, P = 10 kN au milieu, q = 0,5 kN/m), graphes exacts de la déformée pour trois profilés : IPE 180, 19,3 mm au milieu (rouge) et IPE 200, 13,1 mm (orange), au-delà de la limite ; IPE 220, 9,18 mm (vert), qui la respecte ; tirets rouges : limite L/500 = 12 mm](img/def-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe rouge.** L'IPE 180 descend à $-19{,}3$ mm au milieu, bien sous la limite de $-12$ mm.
- **Courbe orange.** L'IPE 200 descend à $-13{,}1$ mm : encore trop.
- **Courbe verte.** L'IPE 220 s'arrête à $-9{,}18$ mm, au-dessus des tirets rouges.
- **Interprétation.** La flèche varie comme $1/I$ : $2\,772 / 1\,317 \approx 2{,}1$, donc l'IPE 220 divise la flèche de l'IPE 180 par 2,1.

**Décision : l'IPE 180, suffisant en résistance avec $s = 1{,}5$, ne respecte pas la limite $L/500$ choisie par le bureau d'études ; ce critère de rigidité, plus sévère, impose l'IPE 220. Pour un projet réel, la limite se lit dans la partie 6 de l'Eurocode 3, sur les chemins de roulement, et dans son annexe nationale.**

## Exercice 7 — La barre d'alésage en porte-à-faux (exercice pivot : flèche d'outil et tolérance H7)

**Difficulté : 5/5**

**Énoncé.** On alèse sur tour un trou Ø 50 H7 de 120 mm de profondeur. La barre d'alésage, en acier ($E = 210\,000$ MPa), est un cylindre massif de diamètre $d$, serré dans la tourelle : elle travaille en console de longueur $L = 120$ mm. L'effort de coupe radial vaut $F = 200$ N au bout, là où se trouve la plaquette.

Quand la barre fléchit de $f$, l'outil recule de $f$ et le diamètre usiné diminue de $2\,f$. Le bureau des méthodes accorde à ce défaut la moitié de la tolérance : $2\,f \leq T/2$. On néglige le poids de la barre et la souplesse de la tourelle.

![Exercice 7 : 1. barre d'alésage en porte-à-faux, serrée dans la tourelle, longueur L = 120 mm dans l'alésage Ø 50 H7, effort radial F = 200 N sur la plaquette au bout ; 2. le recul f de l'outil réduit le diamètre de 2 f](img/def-alesage.svg)

**Rappel.** [Cotes limites et tolérances](../../mathematiques/fil-7-dimensionnel/tolerances-cotes-limites.md) : pour un alésage Ø 50 H7, la norme ISO 286 donne $es = +0{,}025$ mm et $ei = 0$ ; la tolérance vaut $T = es - ei = 25$ µm.

**Rappel.** [Moments quadratiques](moments-quadratiques.md) : un disque de diamètre $d$ a pour moment quadratique $I_{Gz} = \pi\,d^4/64$.

1. Traduire la condition de l'atelier en flèche limite $f_{\lim}$.
2. Calculer la flèche d'une barre de Ø 32 mm. Convient-elle ?
3. Exprimer la flèche en fonction de $d$, puis le diamètre minimal.
4. Choisir la barre parmi Ø 32, Ø 36 et Ø 40 mm ; la barre doit laisser au moins 5 mm de jeu par côté pour les copeaux.

**Solution**

1. **Flèche limite.** $2\,f \leq 25/2$ µm, soit $f_{\lim} = T/4 = 6{,}25$ µm.
2. **Ø 32.** $I = \pi \times 32^4/64 \approx 51\,472$ mm⁴ et $f = F\,L^3/(3\,E\,I) \approx 10{,}66$ µm $> 6{,}25$ µm : refusée.
3. **Fonction.** $f(d) = 64\,F\,L^3/(3\,\pi\,E\,d^4)$ ; $f(d) \leq f_{\lim}$ donne $d \geq 36{,}6$ mm.
4. **Choix.** Ø 36 est trop juste (6,65 µm) ; Ø 40 donne $f \approx 4{,}37$ µm et laisse 5 mm de jeu par côté dans le Ø 50 : on la retient.

**Décision : on alèse avec la barre de Ø 40 mm ; son recul, 4,37 µm, enlève 8,7 µm au diamètre, soit 35 % des 25 µm de la tolérance H7.**

::: demonstration

**Données.** $L = 120$ mm ; $F = 200$ N ; $E = 210\,000$ MPa ; $T = 25$ µm $= 0{,}025$ mm ; diamètres possibles 32, 36 et 40 mm.

**On cherche.** $f_{\lim}$, la flèche de chaque barre, la fonction $f(d)$ et le diamètre minimal.

**Raisonnement.** Démonstration directe : la tolérance fixe la flèche limite ; le cas 1 du formulaire et le moment quadratique du disque donnent $f(d)$ ; on isole $d$.

:::: calcul Diamètre minimal de la barre d'alésage
- [3] Le diamètre perd $2\,f$ ; la condition $2\,f \leq T/2$ s'écrit :

  $$f_{\lim} = \frac{T}{4}$$

- [3] Cas 1 du formulaire :

  $$f = \frac{F\,L^3}{3\,E\,I}$$

- [3] On remplace $I$ par $\pi\,d^4/64$ ; la flèche devient une fonction de $d$ :

  $$f(d) = \frac{64\,F\,L^3}{3\,\pi\,E\,d^4}$$

- [4] La fonction décroît comme $1/d^4$ : 10 % de diamètre en plus réduisent la flèche d'environ 32 %.
- [3] $f(d) \leq f_{\lim}$ s'isole en :

  $$d^4 \geq \frac{64\,F\,L^3}{3\,\pi\,E\,f_{\lim}}$$

- [2] Limite : $f_{\lim} = 0{,}025/4 = 0{,}006\,25$ mm.
- [2] Ø 32 : $I \approx 51\,472$ mm⁴ et $f = 200 \times 1{,}728 \times 10^{6}/(3{,}243 \times 10^{10}) \approx 0{,}010\,66$ mm, soit 10,66 µm.
- [2] Diamètre minimal : $d^4 \geq 2{,}212 \times 10^{10}/12\,370 \approx 1{,}788 \times 10^{6}$ mm⁴.
- [2] Ø 40 : $I \approx 125\,664$ mm⁴ et $f = 3{,}456 \times 10^{8}/(7{,}917 \times 10^{10}) \approx 0{,}004\,37$ mm ; jeu par côté $(50 - 40)/2 = 5$ mm.
- [1] Résultat :

  $$d_{\min} = \sqrt[4]{1{,}788 \times 10^{6}} \approx 36{,}6 \text{ mm} \qquad f(40) \approx 4{,}37 \text{ µm}$$

::::

**Conclusion.** La flèche limite vaut 6,25 µm. La barre de Ø 32 fléchit de 10,66 µm et ne convient pas. Il faut $d \geq 36{,}6$ mm ; la barre de Ø 40 fléchit de 4,37 µm et convient.

:::

```python run
import math

YOUNG = 210_000.0  # MPa
OVERHANG = 120.0  # mm
FORCE = 200.0  # N, radial cutting force
TOLERANCE = 0.025  # mm, Ø 50 H7
BORE = 50.0  # mm
MIN_CLEARANCE = 5.0  # mm per side, chip room
BARS = (32, 36, 40)  # mm
UM_PER_MM = 1000


def fr(value, digits=0):
    text = f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")
    return text.replace("-", "−")


def deflection(d):
    inertia = math.pi * d ** 4 / 64
    return FORCE * OVERHANG ** 3 / (3 * YOUNG * inertia)


f_lim = TOLERANCE / 4
d_min = (64 * FORCE * OVERHANG ** 3 / (3 * math.pi * YOUNG * f_lim)) ** 0.25
print(f"f lim = {fr(f_lim * UM_PER_MM, 2)} µm, d mini = {fr(d_min, 1)} mm")
for d in BARS:
    f = deflection(d)
    clearance = (BORE - d) / 2
    ok = f <= f_lim and clearance >= MIN_CLEARANCE
    print(f"Ø {d} : f = {fr(f * UM_PER_MM, 2)} µm, jeu = {fr(clearance, 1)} mm, "
          f"{'convient' if ok else 'refusée'}")
print(f"perte de diamètre avec Ø 40 = {fr(2 * deflection(40) * UM_PER_MM, 1)} µm")
```

![Exercice 7 : graphe exact de la flèche f(d) = 64 F L³ / (3 π E d⁴) de la barre d'alésage, en µm, pour d de 28 à 44 mm (F = 200 N, L = 120 mm) ; droite rouge f_lim = 6,25 µm, coupée en d ≈ 36,6 mm ; Ø 32 : 10,66 µm (refusée), Ø 36 : 6,65 µm (refusée), Ø 40 : 4,37 µm (retenue)](img/def-alesage-graphe.svg)

**Sur le graphe.**

- **Courbe bleue.** La flèche chute vite quand le diamètre augmente : de 10,66 µm pour Ø 32 à 4,37 µm pour Ø 40.
- **Droite rouge.** La limite de 6,25 µm coupe la courbe en $d \approx 36{,}6$ mm.
- **Points orange.** Ø 36 est juste au-dessus de la limite (6,65 µm) ; Ø 40 passe avec de la marge.
- **Interprétation.** Le diamètre de la barre est le premier levier : la flèche varie comme $1/d^4$ et comme $L^3$. On sort la barre le moins possible de la tourelle.

En atelier, une passe d'essai puis une correction de la position de l'outil compensent un recul constant. Ce qui reste, c'est sa variation d'une pièce à l'autre. Une barre raide réduit les deux.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Quelles sont les deux conditions données par un encastrement ? Et celle donnée par un appui simple ?
2. Une console porte une charge au bout. On triple sa longueur. Par combien la flèche est-elle multipliée ?
3. Au même point, une charge donne une flèche de 3 mm et une autre de 1,5 mm. Quelle est la flèche avec les deux ?
4. Une poutre de 5 m ne doit pas fléchir de plus de L/500. Avec un moment quadratique de 1 000 cm⁴, elle fléchit de 15 mm. Quel moment quadratique faut-il au moins ?
5. Cette question vient du cours sur les contraintes normales. Une poutre respecte la condition de résistance. Peut-on conclure qu'elle convient ?

**Solution**

1. **Encastrement : déplacement nul et rotation nulle. Appui simple : déplacement nul seulement.** À revoir : [Intégrer deux fois avec les conditions aux limites](#integrer-deux-fois-avec-les-conditions-aux-limites).
2. **Par 27.** La flèche varie comme le cube de la longueur. À revoir : [Les quatre cas usuels](#les-quatre-cas-usuels).
3. **4,5 mm**, si les deux charges poussent dans le même sens. À revoir : [Le principe de superposition](#le-principe-de-superposition).
4. **1 500 cm⁴.** La limite vaut 10 mm. Il faut diviser la flèche par 1,5, donc multiplier le moment quadratique par 1,5. À revoir : [La condition de rigidité](#la-condition-de-rigidite).
5. **Non.** Elle peut encore trop plier : il faut aussi vérifier la rigidité. À revoir : [contraintes normales en flexion](contraintes-flexion.md#la-condition-de-resistance).

## L'essentiel

- La courbure d'un tronçon est proportionnelle au moment fléchissant :
  - $\boldsymbol{\dfrac{1}{\rho} = \dfrac{M_{fz}}{E\,I_{Gz}}}$
- En petites déformations, la courbure vaut $y''$ ; la déformée vérifie :
  - $\boldsymbol{E\,I_{Gz}\,y''(x) = M_{fz}(x)}$
- On intègre deux fois ; les appuis donnent les constantes :
  - $\boldsymbol{\text{encastrement : } y = 0 \text{ et } y' = 0}$
  - $\boldsymbol{\text{appui simple : } y = 0}$
- Les quatre cas usuels :
  - $\boldsymbol{f = \dfrac{F\,L^3}{3\,E\,I}}$
  - $\boldsymbol{f = \dfrac{q\,L^4}{8\,E\,I}}$
  - $\boldsymbol{f = \dfrac{F\,L^3}{48\,E\,I}}$
  - $\boldsymbol{f = \dfrac{5\,q\,L^4}{384\,E\,I}}$
- L'équation est linéaire : les déformées s'additionnent.
  - $\boldsymbol{y_{1+2}(x) = y_1(x) + y_2(x)}$
- La condition de rigidité complète la condition de résistance :
  - $\boldsymbol{f \le f_{\lim}}$
- Image mentale : la flèche grandit comme $L^3$ ou $L^4$ et diminue comme $1/I$ ; une longue poutre se dimensionne souvent en rigidité.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Relier moment et courbure | $1/\rho = M_{fz}/(E\,I_{Gz})$ | Les formules |
| Écrire l'équation de la déformée | $E\,I_{Gz}\,y'' = M_{fz}$ | Les formules |
| Trouver $y(x)$ | deux intégrations, conditions aux limites | Exemple travaillé, exercices 2 et 5 |
| Fixer les constantes | encastrement $y = y' = 0$ ; appui $y = 0$ ; symétrie $y' = 0$ | Les formules |
| Flèche d'un cas courant | formulaire des quatre cas usuels | Les formules |
| Cumuler plusieurs charges | superposition, au même point | Exercice 3 |
| Vérifier la rigidité | $f \le f_{\lim}$, par exemple $L/500$ | Exercices 6 et 7 |
| Choisir un profilé en rigidité | $I_{\min}$, puis catalogue | Exercice 6 |
| Raideur d'une console | $k = F/f = 3\,E\,I/L^3$ | Exercice 1 |
| Flèche au bout, charge en $x = a$ | $f_B = f_C + \theta_C\,(L - a)$ | Exercice 4 |
| Flèche maximale, charge décentrée | $y' = 0$ en $x_m = \sqrt{(L^2 - b^2)/3}$ | Exercice 5 |
| Lier flèche d'outil et tolérance | $2\,f \le T/2$, puis $d_{\min}$ | Exercice 7 |

# Ressources et liens

## Sources du cours

- [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA, 2017 (PDF)](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) : courbure, équation de la déformée, critère de rigidité (p. 30).
- [Frédéric Golay, *Résistance des matériaux*, université de Toulon (PDF)](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) : équation de la déformée (p. 42), méthode de la double intégration et exemples (p. 46 à 51).
- [Stad — caractéristiques des profilés IPE](https://www.stad.fr/types-profils-ipe) : moments quadratiques et masses des profilés.

## Vidéos et liens

- [Vidéo — Bâtisseurs du Futur : l'équation de la déformée](https://www.youtube.com/watch?v=uxx_BhiYt6k)
- [Vidéo — Omar CHERKAOUI : la flèche d'une poutre](https://www.youtube.com/watch?v=v_DbOFY7oik)
- [Équations différentielles (cours de mathématiques)](../../mathematiques/fil-1-linearite/equations-differentielles.md)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
