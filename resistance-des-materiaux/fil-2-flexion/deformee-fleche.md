---
id: Timmy-RDM-FLX-DFLE-001
titre: Déformée et flèche d'une poutre
niveau: avance
classe: BAC+2
tags: [but-gmp, R3.02, flexion, déformée, flèche, rotation, équation différentielle, superposition]
ordre: 4
resume: Une poutre fléchie se courbe. Sa ligne moyenne devient la déformée y(x), solution de E I y'' = Mfz ; on l'obtient par double intégration avec les conditions aux limites. On en tire la flèche f et la rotation, on additionne les cas de charge par superposition, et l'on vérifie la condition de rigidité f ≤ f lim.
---

> **Fil rouge 2 (flexion)** · **Vient de** : [contraintes normales en flexion](contraintes-flexion.md), [moments quadratiques](moments-quadratiques.md) · outil maths : [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md), [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) · **Sert à** : poutres hyperstatiques et Castigliano (fil 4), éléments finis de poutre (fil 6)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R3.02 « Dimensionnement des Structures » (déformée des poutres en flexion : équation de la déformée, flèche, rotation, superposition, condition de rigidité) ; repère : fiche F213 « RDM » du PPN du DUT GMP 2010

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
La **flèche** f est la plus grande descente.
La **rotation** est la pente de la courbe.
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

**Ce que cela représente.**

- **Données.** Bras de la potence en IPE 180 : $M_{fz} = -9{,}81 \times 10^{6}$ N·mm à l'encastrement, $E = 210\,000$ MPa, $I_{Gz} = 1{,}317 \times 10^{7}$ mm⁴.
- **Méthode.** On divise le moment par la rigidité de flexion : $1/\rho = M_{fz} / (E\,I_{Gz}) = -9{,}81 \times 10^{6} / (2{,}766 \times 10^{12})$.
- **Résultat.** $1/\rho \approx -3{,}55 \times 10^{-6}$ mm⁻¹, soit un rayon $|\rho| \approx 282$ m.
- **Interprétation.** Un rayon de 282 m pour un bras de 2 m : la courbure est minuscule. Le signe moins dit que la concavité est tournée vers le bas.

![1. Tronçon de longueur dx soumis à Mfz > 0 : il se courbe vers le haut ; les deux sections tournent de dθ autour du centre de courbure C ; la fibre neutre a le rayon ρ, une fibre à y > 0 est raccourcie. 2. Courbe y(x) : la tangente en M fait l'angle θ avec l'horizontale, tan θ = y'(x)](img/def-courbure.svg)

**Sur le schéma.**

- **Panneau 1.** Avec $M_{fz} > 0$, le tronçon sourit : le centre $C$ est au-dessus, la fibre rouge du haut raccourcit, celle du bas s'allonge.
- **Panneau 2.** La tangente à la déformée fait l'angle $\theta$ avec l'horizontale ; quand on avance sur la courbe, $\theta$ varie : c'est la courbure.
- **Interprétation.** La courbure $1/\rho$ est la vitesse de rotation de la tangente le long de la ligne moyenne.

## L'équation de la déformée

Il reste à relier la courbure à la fonction $y(x)$. Pour une courbe quelconque, la courbure s'écrit $y'' / (1 + y'^2)^{3/2}$. Ce résultat de géométrie des courbes est admis en R3.02 ; la démonstration ci-dessous le retrouve.

En petites déformations, la pente $y'$ reste de l'ordre de $10^{-3}$, et $y'^2$ est négligeable devant 1. On obtient l'**équation de la déformée**, dans la convention de signe de ce fil :

$$E\,I_{Gz}\,y''(x) = M_{fz}(x)$$

**Ce que cela représente.**

- **Données.** Bras de la potence : pente maximale $|y'| = 3{,}55 \times 10^{-3}$ (exemple travaillé).
- **Méthode.** On calcule le terme négligé : $y'^2 = (3{,}55 \times 10^{-3})^2 \approx 1{,}26 \times 10^{-5}$.
- **Résultat.** $(1 + y'^2)^{3/2} \approx 1{,}000\,02$ : l'erreur commise vaut 0,002 %.
- **Interprétation.** Le signe est cohérent : $M_{fz} > 0$ donne $y'' > 0$, une courbe tournée vers le haut, comme le tronçon du panneau 1.

::: demonstration

**Données.** Fibre neutre de rayon $\rho$ ; une fibre à la hauteur $y$ ; matériau élastique de module $E$ ; contrainte de flexion $\sigma = -M_{fz}\,y / I_{Gz}$ ; déformée $x \mapsto y(x)$, de pente petite.

**On cherche.** Le lien entre $M_{fz}(x)$ et la fonction $y(x)$.

**Raisonnement.** Démonstration directe : la géométrie du tronçon donne l'allongement, la loi de Hooke la contrainte ; on identifie avec la formule de flexion, puis on exprime la courbure avec les dérivées de $y$.

:::: calcul Courbure, moment et dérivée seconde
- [3] Les sections restent planes (hypothèse de Navier-Bernoulli) : la fibre neutre a la longueur $\rho\,d\theta$ ; une fibre à la hauteur $y$, plus proche de $C$ quand $y > 0$, a la longueur :

  $$(\rho - y)\,d\theta$$

- [4] Son allongement relatif est la variation de longueur divisée par la longueur initiale $\rho\,d\theta$ ; on simplifie par $d\theta$ :

  $$\varepsilon = \frac{(\rho - y)\,d\theta - \rho\,d\theta}{\rho\,d\theta} = -\frac{y}{\rho}$$

- [3] Loi de Hooke $\sigma = E\,\varepsilon$ :

  $$\sigma = -\frac{E\,y}{\rho}$$

- [4] Le cours sur les contraintes normales donne $\sigma = -M_{fz}\,y / I_{Gz}$ pour toute hauteur $y$ ; on égale les deux expressions et on simplifie par $-y$, pour $y \neq 0$ :

  $$\frac{E}{\rho} = \frac{M_{fz}}{I_{Gz}}$$

- [2] On divise par $E$, non nul :

  $$\frac{1}{\rho} = \frac{M_{fz}}{E\,I_{Gz}}$$

- [3] Pour la courbe $x \mapsto y(x)$, la tangente fait l'angle $\theta$ avec l'horizontale, avec $\tan\theta = y'$, et la courbure est la dérivée de $\theta$ par rapport à la longueur d'arc $s$ :

  $$\frac{1}{\rho} = \frac{d\theta}{ds}$$

- [4] On dérive $\theta = \arctan(y')$ par rapport à $x$ (dérivée de $\arctan u$ : $u' / (1 + u^2)$), puis on utilise $ds = \sqrt{1 + y'^2}\,dx$ (théorème de Pythagore sur un petit arc) :

  $$\frac{1}{\rho} = \frac{y''}{1 + y'^2} \times \frac{1}{\sqrt{1 + y'^2}} = \frac{y''}{\left(1 + y'^2\right)^{3/2}}$$

- [4] Petites déformations : $|y'|$ de l'ordre de $10^{-3}$, donc $y'^2$ de l'ordre de $10^{-6}$, négligeable devant 1. Le dénominateur vaut 1 à $10^{-5}$ près.
- [3] Il reste $1/\rho \approx y''$ ; on égale avec $M_{fz}/(E\,I_{Gz})$ et on multiplie par $E\,I_{Gz}$.
- [1] Résultat :

  $$E\,I_{Gz}\,y''(x) = M_{fz}(x)$$

::::

**Conclusion.** En petites déformations, $E\,I_{Gz}\,y''(x) = M_{fz}(x)$, avec $M_{fz}$ en N·mm, $E$ en MPa, $I_{Gz}$ en mm⁴ et $y$ en mm.

:::

## Intégrer deux fois avec les conditions aux limites

On intègre l'équation de la déformée une première fois : on obtient la **rotation** $y'(x)$, à une constante $C_1$ près. On intègre une seconde fois : on obtient la **déformée** $y(x)$, à une constante $C_2$ près.

$$E\,I_{Gz}\,y'(x) = \int M_{fz}(x)\,dx + C_1$$

Les deux constantes viennent des **conditions aux limites**, c'est-à-dire de ce que les appuis empêchent :

| Liaison | Ce qu'elle empêche | Conditions |
|---|---|---|
| encastrement en $x = a$ | le déplacement et la rotation | $y(a) = 0$ et $y'(a) = 0$ |
| appui simple ou articulation en $x = a$ | le déplacement seulement | $y(a) = 0$ |
| axe de symétrie en $x = a$ (charge et appuis symétriques) | la rotation, par symétrie | $y'(a) = 0$ |

**Ce que cela représente.**

- **Données.** Une console encastrée en $x = 0$, ou une poutre sur deux appuis en $x = 0$ et $x = L$.
- **Méthode.** Console : $y(0) = 0$ et $y'(0) = 0$ ; deux appuis : $y(0) = 0$ et $y(L) = 0$.
- **Résultat.** Dans les deux cas, 2 conditions pour 2 constantes : $\text{nombre de conditions} = 2 = \text{nombre de constantes}$, et la déformée est unique.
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

Le cas 1 est démontré dans l'exemple travaillé, le cas 4 dans l'exercice 1, le cas 2 dans l'exercice 2. Voici le cas 3, qui utilise la condition de symétrie.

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

## Le principe de superposition

L'équation $E\,I\,y'' = M_{fz}$ est **linéaire** : si deux charges agissent ensemble, leurs moments s'additionnent, donc leurs déformées aussi. Tant que le matériau reste élastique et les déplacements petits :

$$y_{1+2}(x) = y_1(x) + y_2(x)$$

**Ce que cela représente.**

- **Données.** Bras de la potence : flèche due au palan $f_F = 4{,}73$ mm, flèche due au poids propre du profilé $f_q = 0{,}133$ mm (exercice 2).
- **Méthode.** Les deux flèches sont au même point, le bout : $f = f_F + f_q = 4{,}73 + 0{,}133$.
- **Résultat.** $f \approx 4{,}86$ mm.
- **Interprétation.** On découpe un chargement compliqué en cas usuels du formulaire, puis on additionne. On n'additionne que des flèches **au même point** : sinon, on additionne les fonctions $y(x)$.

## La condition de rigidité

La **condition de rigidité** compare la flèche calculée à une **flèche limite** $f_{\lim}$, fixée par le cahier des charges, souvent comme une fraction de la portée $L$ :

$$f \le f_{\lim}$$

**Ce que cela représente.**

- **Données.** Ordres de grandeur pour l'acier : l'annexe nationale française de l'Eurocode 3 (NF EN 1993-1-1/NA) propose, sauf accord avec le client, $L/200$ pour une toiture courante et $L/400$ pour un plancher qui porte des poteaux.
- **Méthode.** Pour une portée $L = 6$ m et la limite $L/500$, choix courant de bureau d'études pour une poutre de pont roulant : $f_{\lim} = L/500 = 6\,000/500$.
- **Résultat.** $f_{\lim} = 12$ mm.
- **Interprétation.** Plus la machine exige de précision, plus la limite est sévère. Pour les chemins de roulement, la norme NF EN 1993-6 donne ses propres valeurs recommandées : c'est elle qu'on lit pour un projet réel.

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

Ce cours prolonge les [contraintes normales en flexion](contraintes-flexion.md) : la même hypothèse des sections planes donne la contrainte et la courbure. Le [moment quadratique](moments-quadratiques.md) $I_{Gz}$ mesure la raideur de la section ; en maths, les [équations différentielles](../../mathematiques/fil-1-linearite/equations-differentielles.md) et le [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) donnent la méthode de double intégration.

La suite utilise la déformée partout. Une poutre **hyperstatique** (fil 4) a plus d'appuis que la statique n'en résout : les conditions de déplacement donnent les équations qui manquent.

Le théorème de **Castigliano** (fil 4) calcule une flèche par l'énergie. Les **éléments finis de poutre** (fil 6) découpent la poutre en éléments dont la déformée est un polynôme de degré 3, celui des cas usuels.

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

**Étape 5, vérifier.** Rapport à la portée : $L/f = 2\,000/4{,}73 \approx 423$. La pente $3{,}55 \times 10^{-3}$ est bien petite devant 1 : l'hypothèse des petites déformations tient.

![Graphes exacts du bras de la potence (IPE 180, L = 2 m, F = 4 905 N) : en haut la déformée y(x) = F x² (x − 3L)/(6 E I), de 0 à l'encastrement à −4,73 mm au bout, −1,48 mm à mi-longueur ; en bas la rotation y'(x), de 0 à −3,55 mrad au bout ; échelle verticale exagérée environ 110 fois](img/def-graphe-ex.svg)

**Sur le graphe.**

- **Courbe bleue.** La déformée part de 0 avec une tangente horizontale (encastrement) et descend jusqu'à $y(L) = -4{,}73$ mm.
- **Point à mi-longueur.** $y(1\text{ m}) = F\,x^2\,(x - 3L)/(6EI) = 4\,905 \times 10^{6} \times (-5\,000) / (6 \times 2{,}766 \times 10^{12}) \approx -1{,}48$ mm : moins du tiers de la flèche.
- **Courbe violette.** La rotation est une parabole, de 0 à $-3{,}55$ mrad au bout.
- **Interprétation.** L'échelle verticale est exagérée environ 110 fois : à l'échelle, la déformée se confondrait avec un trait droit.

**Étape 6, interpréter.** Le bras descend de 4,73 mm sous 500 kg, soit $L/423$. Pour cette potence, le bureau d'études retient $f_{\lim} = L/250 = 8$ mm (choix du bureau d'études, faute de norme propre aux potences dans ce cours) : la condition $4{,}73 \le 8$ est vérifiée.

# Pièges classiques

> **Piège classique** : oublier les unités cohérentes. Avec $F$ en N, $L$ en m et $E$ en MPa (N/mm²), on mélange mètres et millimètres : le bras de la potence donnerait $f = 4\,905 \times 2^3 / (3 \times 210\,000 \times 1\,317) \approx 4{,}7 \times 10^{-5}$, absurde. Tout en N et mm : $f$ sort en mm.

> **Piège n°2** : se tromper de conditions aux limites. Sur une poutre à deux appuis, écrire $y'(0) = 0$ comme pour un encastrement donne une poutre trop raide : la flèche calculée est fausse. Un appui simple n'empêche que le déplacement ; seul l'encastrement bloque aussi la rotation.

> **Piège n°3** : additionner les flèches maximales de deux cas qui ne sont pas au même point. Une console portant $F$ au milieu et $q$ partout : la flèche de $F$ en $x = L/2$ ne s'ajoute pas à la flèche de $q$ au bout. Superposez les fonctions $y(x)$, puis cherchez le maximum.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — Poutre sur deux appuis sous charge uniforme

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

Par la gauche, le moment fléchissant est l'opposé du moment en $G$ des actions sur la partie I : la réaction $Y_A$, à la distance $x$ de $G$, et la charge $q\,x$, de résultante au milieu de $[0\,;\,x]$, à la distance $x/2$ :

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
YOUNG = 210_000.0          # MPa
INERTIA = 1317e4           # mm^4, IPE 180
LOAD = 3.0                 # N/mm
SPAN = 4000.0              # mm
ei = YOUNG * INERTIA


def deflection(x):
    return -LOAD * x * (SPAN**3 - 2 * SPAN * x**2 + x**3) / (24 * ei)


for x in (0.0, 1000.0, 2000.0, 3000.0, 4000.0):
    print(f"x = {x / 1000:.0f} m : y = {deflection(x) + 0.0:.2f} mm")
f_formula = 5 * LOAD * SPAN**4 / (384 * ei)
slope_a = LOAD * SPAN**3 / (24 * ei)
print(f"flèche 5 q L^4 / (384 E I) = {f_formula:.2f} mm")
print(f"rotation en A = {slope_a * 1000:.2f} x 10^-3 rad")
```

![Graphe exact de la déformée de la poutre sur deux appuis (IPE 180, L = 4 m, q = 3 kN/m) : nulle en A et B, minimum −3,62 mm au milieu (x = 2 m), symétrique ; tangente en A en tirets, de pente y'(0) = −2,89 × 10⁻³](img/def-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe bleue.** La déformée est nulle aux appuis et symétrique ; son minimum, au milieu, vaut $-3{,}62$ mm.
- **Tirets.** La tangente en $A$ a la pente $y'(0) = -2{,}89 \times 10^{-3}$ : l'appui laisse la section tourner.
- **Interprétation.** $L/f = 4\,000/3{,}62 \approx 1\,106$ : la passerelle est très raide pour cette charge.

## Exercice 2 — Superposition : palan et poids propre du bras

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

$$q = m\,g = 18{,}8 \times 9{,}81 = 184{,}4 \text{ N/m} = 0{,}1844 \text{ N/mm}$$

**Étape 2, la déformée sous le poids propre.** Par la droite, la partie II, de longueur $L - x$, porte la charge $q\,(L - x)$ vers le bas, de résultante à mi-distance $(L - x)/2$ de $G$ :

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

**Étape 3, application numérique.** Avec $L^4 = 1{,}6 \times 10^{13}$ mm⁴ :

$$f_q = \frac{0{,}1844 \times 1{,}6 \times 10^{13}}{8 \times 2{,}766 \times 10^{12}} \approx 0{,}133 \text{ mm}$$

**Étape 4, la superposition.** L'équation de la déformée est linéaire et les deux flèches sont au même point $B$ : on les additionne.

$$f = f_F + f_q = 4{,}73 + 0{,}133 \approx 4{,}86 \text{ mm}$$

**Conclusion.** Le poids propre du bras donne $f_q \approx 0{,}133$ mm ; avec le palan, la flèche totale au bout vaut $f \approx 4{,}86$ mm.

:::

```python run
YOUNG = 210_000.0          # MPa
INERTIA = 1317e4           # mm^4, IPE 180
LENGTH = 2000.0            # mm
GRAVITY = 9.81             # m/s2
HOOK_LOAD = 500 * GRAVITY  # N
MASS_PER_M = 18.8          # kg/m
ei = YOUNG * INERTIA
q = MASS_PER_M * GRAVITY / 1000        # N/mm
f_hook = HOOK_LOAD * LENGTH**3 / (3 * ei)
f_weight = q * LENGTH**4 / (8 * ei)
print(f"q = {q:.4f} N/mm")
print(f"flèche due au palan = {f_hook:.2f} mm")
print(f"flèche due au poids propre = {f_weight:.3f} mm")
print(f"flèche totale = {f_hook + f_weight:.2f} mm")
print(f"part du poids propre = {100 * f_weight / f_hook:.1f} %")
```

![Superposition sur le bras de la potence (IPE 180, L = 2 m), graphes exacts : déformée due au palan seul (orange, −4,73 mm au bout), due au poids propre seul (vert) et déformée totale, leur somme (bleu, −4,86 mm au bout) ; zoom sur le poids propre seul, −0,133 mm au bout](img/def-graphe-ex2.svg)

**Sur le graphe.**

- **Courbe orange en tirets.** Le palan seul : $-4{,}73$ mm au bout.
- **Courbe verte.** Le poids propre seul, presque confondue avec l'axe ; le zoom montre $-0{,}133$ mm au bout.
- **Courbe bleue.** La somme, point par point : $-4{,}86$ mm au bout.
- **Interprétation.** Pour ce bras, le poids propre est négligeable devant la charge ; sur une longue poutre légèrement chargée, ce n'est plus vrai (exercice 3).

## Exercice 3 — Rigidité de la poutre du pont roulant (exercice pivot : rigidité du pont roulant)

On reprend l'exercice pivot du cours sur les [contraintes normales](contraintes-flexion.md), avec les mêmes données. La poutre d'un pont roulant d'atelier a une portée $L = 6$ m entre les galets qui roulent sur les deux chemins de roulement : on la modélise, comme dans ce cours, par une poutre articulée en $A$ et en appui simple en $B$.

Le chariot et son palan exercent $P = 10$ kN au milieu ; la charge répartie $q = 0{,}5$ kN/m représente le poids propre et les équipements. En acier S235 avec $s = 1{,}5$, le cours sur les contraintes normales a retenu un **IPE 180** en résistance : $\sigma_{\max} \approx 117{,}9$ MPa $\le R_{pe} \approx 156{,}7$ MPa.

Pour la rigidité, le bureau d'études choisit la flèche limite $f_{\lim} = L/500$, valeur courante pour un pont roulant mais qui n'est pas une règle de ce cours.

![Montage de l'exercice pivot à l'échelle : poutre du pont roulant de 6 m entre les galets A et B qui roulent sur les rails, chariot et palan au milieu exerçant P = 10 kN, charge répartie q = 0,5 kN/m sur toute la poutre, poutre dessinée en IPE 180](img/def-montage-ex3.svg)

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

$$f_{\lim} = \frac{L}{500} = \frac{6\,000}{500} = 12 \text{ mm}$$

**Étape 2, la flèche en fonction de $I$.**

:::: calcul Flèche au milieu par superposition
- [3] Cas 3, charge $P$ au milieu : le calcul du cas 3 (section « Les quatre cas usuels ») donne $E\,I\,y_P(x) = P\,x^3/12 - P\,L^2\,x/16$ ; on met $-P\,x/48$ en facteur : $y_P(x) = -P\,x\,(3\,L^2 - 4\,x^2)/(48\,E\,I)$ sur $[0\,;\,L/2]$.
- [4] Au milieu, $x = L/2$ : $3\,L^2 - 4\,(L/2)^2 = 3\,L^2 - L^2 = 2\,L^2$.
- [4] On multiplie par $x = L/2$ : $P \times L/2 \times 2\,L^2 = P\,L^3$, donc $y_P(L/2) = -P\,L^3/(48\,E\,I)$.
- [3] Cas 4, charge répartie : l'exercice 1 donne $y_q(L/2) = -5\,q\,L^4/(384\,E\,I)$.
- [4] Les deux flèches maximales sont au même point, le milieu : le principe de superposition permet de les additionner.
- [3] On met $1/(E\,I)$ en facteur :

  $$f(I) = \frac{1}{E\,I}\left(\frac{P\,L^3}{48} + \frac{5\,q\,L^4}{384}\right)$$

- [4] Application numérique de la parenthèse, avec $L^3 = 2{,}16 \times 10^{11}$ mm³ et $L^4 = 1{,}296 \times 10^{15}$ mm⁴ : $4{,}5 \times 10^{13} + 8{,}4375 \times 10^{12} = 5{,}344 \times 10^{13}$ N·mm³.
- [1] Résultat, avec $I$ en mm⁴ :

  $$f(I) = \frac{5{,}344 \times 10^{13}}{210\,000 \times I}$$

::::

**Étape 3, l'IPE 180.** On remplace $I = 1{,}317 \times 10^{7}$ mm⁴ :

$$f = \frac{5{,}344 \times 10^{13}}{210\,000 \times 1{,}317 \times 10^{7}} \approx 19{,}3 \text{ mm}$$

Or $19{,}3 > 12$ : l'IPE 180, suffisant en résistance, est trop souple.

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
YOUNG = 210_000.0          # MPa
SPAN = 6000.0              # mm
POINT_LOAD = 10_000.0      # N
LINE_LOAD = 0.5            # N/mm
F_LIMIT = SPAN / 500       # mm
CATALOGUE = {"IPE 180": 1317e4, "IPE 200": 1943e4, "IPE 220": 2772e4}

F_LIMIT_LOOSE = SPAN / 250  # mm

load_term = POINT_LOAD * SPAN**3 / 48 + 5 * LINE_LOAD * SPAN**4 / 384
print(f"flèche limite = {F_LIMIT:.0f} mm")
for name, inertia in CATALOGUE.items():
    deflection = load_term / (YOUNG * inertia)
    verdict = "accepté" if deflection <= F_LIMIT else "refusé"
    print(f"{name} : f = {deflection:.3g} mm, {verdict}")
i_min = load_term / (YOUNG * F_LIMIT)
print(f"I minimal = {i_min / 1e4:.0f} cm^4")
f_ipe180 = load_term / (YOUNG * CATALOGUE["IPE 180"])
print(f"avec L/250 = {F_LIMIT_LOOSE:.0f} mm, "
      f"IPE 180 accepté : {f_ipe180 <= F_LIMIT_LOOSE}")
```

![Poutre du pont roulant (L = 6 m, P = 10 kN au milieu, q = 0,5 kN/m), graphes exacts de la déformée pour trois profilés : IPE 180, 19,3 mm au milieu (rouge) et IPE 200, 13,1 mm (orange), au-delà de la limite ; IPE 220, 9,18 mm (vert), qui la respecte ; tirets rouges : limite L/500 = 12 mm](img/def-graphe-ex3.svg)

**Sur le graphe.**

- **Courbe rouge.** L'IPE 180 descend à $-19{,}3$ mm au milieu, bien sous la limite de $-12$ mm.
- **Courbe orange.** L'IPE 200 descend à $-13{,}1$ mm : encore trop.
- **Courbe verte.** L'IPE 220 s'arrête à $-9{,}18$ mm, au-dessus des tirets rouges.
- **Interprétation.** La flèche varie comme $1/I$ : $2\,772 / 1\,317 \approx 2{,}1$, donc l'IPE 220 divise la flèche de l'IPE 180 par 2,1.

**Décision : l'IPE 180, suffisant en résistance avec $s = 1{,}5$, ne respecte pas la limite $L/500$ choisie par le bureau d'études ; ce critère de rigidité, plus sévère, impose l'IPE 220. Pour un projet réel, la limite se lit dans la norme des chemins de roulement, NF EN 1993-6, et son annexe nationale.**

# Ce qu'il faut retenir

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
| Trouver $y(x)$ | deux intégrations, conditions aux limites | Exemple travaillé, exercice 1 |
| Fixer les constantes | encastrement $y = y' = 0$ ; appui $y = 0$ ; symétrie $y' = 0$ | Les formules |
| Flèche d'un cas courant | formulaire des quatre cas usuels | Les formules |
| Cumuler plusieurs charges | superposition, au même point | Exercice 2 |
| Vérifier la rigidité | $f \le f_{\lim}$, par exemple $L/500$ | Exercice 3 |
| Choisir un profilé en rigidité | $I_{\min}$, puis catalogue | Exercice 3 |

# Ressources et liens

- [YouTube — déformée et flèche d'une poutre, RDM](https://www.youtube.com/results?search_query=d%C3%A9form%C3%A9e+fl%C3%A8che+poutre+RDM+cours)
- [YouTube — équation de la déformée, double intégration](https://www.youtube.com/results?search_query=%C3%A9quation+de+la+d%C3%A9form%C3%A9e+double+int%C3%A9gration+poutre)
- [YouTube — principe de superposition en flexion](https://www.youtube.com/results?search_query=principe+de+superposition+fl%C3%A8che+poutre)
- [Catalogue STAD des poutrelles IPE (moments quadratiques, masses)](https://www.stad.fr/types-profils-ipe)
- [Équations différentielles (cours de maths du dépôt)](../../mathematiques/fil-1-linearite/equations-differentielles.md)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
