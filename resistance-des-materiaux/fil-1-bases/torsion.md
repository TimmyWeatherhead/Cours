---
id: Timmy-RDM-BAS-TORS-001
titre: Torsion des arbres circulaires
niveau: avance
classe: BAC+1
filiere: [BUT]
tags: [but-gmp, R3.02, torsion, arbre, moment quadratique polaire, angle de torsion, contrainte tangentielle, puissance]
metiers: [Conception mécanique et calcul, Maintenance]
ordre: 6
resume: Un arbre qui transmet un couple se tord. Ses sections tournent les unes par rapport aux autres, et la contrainte tangentielle grandit du centre vers la surface. Pour choisir son diamètre, on vérifie deux choses. L'arbre doit résister, donc la contrainte en surface reste limitée. Il doit aussi rester rigide, donc l'angle de torsion par mètre reste limité.
---

> **Fil rouge 1 (bases de la résistance des matériaux)** · **Vient de** : [cisaillement](cisaillement.md) (τ = G γ), [torseur de cohésion](torseur-cohesion.md) · outil mathématique : [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) · **Sert à** : [flexion et torsion des arbres](../fil-3-composees/flexion-torsion-arbres.md), [critères de Tresca et de von Mises](../fil-3-composees/criteres-tresca-von-mises.md)

> **Programme officiel** · Programme national du BUT Génie mécanique et productique (BO spécial n° 4 du 26 mai 2022) · ressource R3.02 « Dimensionnement des Structures » (« Dimensionner en sollicitation simple de torsion »), vue en 2e année ; ce cours la prépare dès la 1re année, à la suite du cisaillement (ressource R2.02)

**À la fin de ce cours, vous saurez :**

- calculer la contrainte maximale dans un arbre, plein ou creux (exercices 1, 3 et 4) ;
- passer d'une puissance à un moment de torsion (exercices 2, 5, 6 et 7) ;
- calculer l'angle de torsion d'un arbre, même en plusieurs tronçons (exercices 4 et 5) ;
- choisir un diamètre en résistance, puis en rigidité (exercices 2, 6 et 7).

**Par où passer :**

- **Vous découvrez.** Lisez [Ce que la notion représente](#ce-que-la-notion-represente) et ouvrez les blocs « facile à lire ».
- **Vous apprenez.** Continuez avec [Les formules](#les-formules), l'[exemple travaillé](#exemple-travaille), puis les [exercices](#exercices-corriges). Les démonstrations sont repliées : vous pouvez les sauter en première lecture.
- **Vous révisez.** Répondez d'abord aux [cinq questions](#cinq-questions-pour-verifier). Pour chaque question ratée, relisez la partie du cours indiquée dans la réponse. Finissez par [L'essentiel](#l-essentiel).

# Ce que la notion représente

## Un arbre qui transmet un couple

Un moteur entraîne un **réducteur**, un boîtier d'engrenages qui tourne moins vite en sortie qu'en entrée. Le réducteur entraîne le tambour d'un treuil. Entre deux machines, une pièce cylindrique tourne et transmet un couple : cette pièce s'appelle un **arbre**.

On coupe l'arbre par une section droite et on écrit le [torseur de cohésion](torseur-cohesion.md) au centre $O$ de la section, qui est aussi son centre de gravité. Un arbre est sollicité en **torsion simple** quand ce torseur se réduit au seul **moment de torsion** $M_t$, porté par l'axe $\vec{x}$ de l'arbre :

$$\{\mathcal{T}_{\text{coh}}\}_O = \left\{\begin{array}{cc} 0 & M_t \\ 0 & 0 \\ 0 & 0 \end{array}\right\}_{(O,\vec{x},\vec{y},\vec{z})}$$

Le moment de torsion s'exprime en N·m ou en N·mm ; on dit toujours laquelle de ces deux unités on emploie. Dans la suite, $M_t$ est une valeur positive : son signe ne change ni la contrainte maximale ni la taille de l'angle.

**Une lettre, un sens.** Dans ce cours, $G$ est toujours le module de Coulomb du matériau. Le centre de la section s'appelle donc $O$, alors que le cours sur le torseur de cohésion le note $G$.

::: facile
Un **arbre** est une pièce ronde qui tourne.
Il transmet un couple, par exemple du moteur au tambour.
On coupe l'arbre et on regarde l'intérieur.
Il ne reste qu'un moment autour de l'axe.
Ce moment s'appelle le **moment de torsion** $M_t$.
:::

## Ce que l'on observe quand on tord un arbre

On trace sur un arbre circulaire des génératrices (des droites parallèles à l'axe), puis on le tord. On observe trois faits, vérifiés par l'expérience pour un arbre de section circulaire, pleine ou creuse :

- chaque génératrice devient une **hélice**, inclinée d'un petit angle $\gamma$ ;
- chaque section droite reste un disque plan et **tourne** d'un bloc, sans se déformer ;
- l'angle dont tourne une section, $\varphi$, est proportionnel à sa distance $x$ à l'encastrement, si le diamètre et le moment sont les mêmes partout.

![Arbre circulaire encastré à gauche et tordu par un moment M_t à droite : la génératrice droite devient une hélice inclinée de l'angle γ ; en vue de bout, le rayon OB de la section d'extrémité tourne de l'angle φ et devient OB', la section reste un disque plan](img/trs-observation.svg)

**Quand ce modèle est-il valable ?** Les formules du cours demandent quatre conditions :

- la section est circulaire, pleine ou creuse : une section carrée ou fendue se **gauchit**, c'est-à-dire qu'elle ne reste pas plane ;
- le matériau est le même partout et reste élastique ;
- on regarde loin des bouts, des changements de diamètre et des rainures, où la contrainte monte localement ([concentrations de contraintes](../fil-5-fatigue/concentrations-contraintes.md)) ;
- l'arbre tourne à vitesse constante : le moment ne varie pas avec le temps.

::: facile
On dessine des traits droits sur l'arbre.
On tord l'arbre.
Les traits droits deviennent des **hélices**.
Chaque section tourne comme un disque rigide.
Plus on s'éloigne de l'encastrement, plus elle tourne.
:::

## Une contrainte qui grandit avec le rayon

Deux sections voisines tournent l'une par rapport à l'autre : la matière entre elles glisse, comme dans le [cisaillement](cisaillement.md). Le glissement est nul sur l'axe, qui ne bouge pas, et maximal sur la surface, qui se déplace le plus.

La **contrainte tangentielle** $\tau$ suit le glissement : elle est nulle au centre et maximale à la surface. Le cœur d'un arbre plein travaille donc peu, ce qui explique l'intérêt des arbres creux.

```mermaid
flowchart TB
    A["Couple transmis"] --> B["Moment de torsion Mt"]
    B --> C["Sections qui tournent :<br/>angle unitaire θ"]
    C --> D["Glissement γ = ρ θ"]
    D --> E["Contrainte τ = G ρ θ"]
    E --> F["τ max en surface :<br/>résistance"]
    C --> G["θ limité :<br/>rigidité"]
```

::: facile
La matière glisse entre 2 sections voisines.
Au centre, rien ne glisse : la contrainte est nulle.
À la surface, le glissement est le plus grand.
La contrainte y est donc maximale.
Le centre d'un arbre plein travaille peu.
:::

## Résister et rester rigide

Un arbre de transmission doit d'abord **résister** : la contrainte maximale ne doit pas dépasser la résistance pratique au glissement $R_{pg}$. Il doit aussi rester **rigide** : un arbre trop souple se comporte comme un ressort, et la transmission peut vibrer.

On calcule un diamètre pour chaque condition et l'on garde le plus grand des deux.

> **À retenir** :
>
> - **Contrainte.** Elle est **nulle au centre et maximale à la surface**.
> - **Choix du diamètre.** Il y a deux conditions : la **résistance** (τ max ≤ Rpg) et la **rigidité** (θ ≤ θ lim).

::: facile
1re condition : l'arbre résiste sans casser.
2e condition : l'arbre se tord peu.
On calcule un diamètre pour chaque condition.
On garde le plus grand des 2.
:::

# Les formules

## L'angle de torsion unitaire

L'**angle de torsion unitaire** $\theta$ est l'angle de rotation par unité de longueur. Si les deux extrémités d'un arbre de longueur $L$ tournent de $\varphi$ l'une par rapport à l'autre, et si le diamètre et le moment sont les mêmes partout :

$$\theta = \frac{\varphi}{L}$$

**Ce que cela représente.**

- **Données.** Un arbre de longueur $L = 1{,}2$ m dont l'extrémité tourne de $\varphi = 0{,}24°$ par rapport à l'autre.
- **Méthode.** On divise l'angle, en degrés, par la longueur, en mètres : $\theta = \varphi / L = 0{,}24 / 1{,}2$.
- **Résultat.** $\theta = 0{,}2$ °/m, soit $\theta \approx 3{,}5 \times 10^{-6}$ rad/mm.
- **Interprétation.** Pour un arbre et un moment donnés, $\theta$ ne dépend pas de la longueur : c'est lui que l'on compare à une valeur limite.

L'angle $\theta$ s'exprime en rad/m ou en rad/mm dans les calculs, et en °/m dans les cahiers des charges. Pour passer de rad/mm à °/m, on multiplie par $180/\pi$ puis par 1 000.

::: demonstration De l'angle unitaire à l'angle total

**Données.** Un arbre de longueur $L$, dont le diamètre, le matériau et le moment de torsion ne changent pas. La section d'abscisse $x$ tourne de l'angle $\varphi(x)$, avec $\varphi(0) = 0$ à l'encastrement.

**On cherche.** Le lien entre $\theta$ et l'angle $\varphi(L)$ de la section d'extrémité.

**Raisonnement.** Démonstration directe : on définit $\theta$ comme une dérivée, puis on additionne les petites rotations par une intégrale.

:::: calcul Additionner les petites rotations
- [3] L'angle unitaire est l'angle entre deux sections voisines, divisé par leur distance :

  $$\theta = \frac{\mathrm{d}\varphi}{\mathrm{d}x}$$

- [3] On additionne les petites rotations de $0$ à $L$ :

  $$\varphi(L) - \varphi(0) = \int_0^L \theta \, \mathrm{d}x$$

- [4] Toutes les tranches de l'arbre sont identiques et reçoivent le même moment : $\theta$ ne dépend pas de $x$ et sort de l'intégrale.
- [2] Comme $\varphi(0) = 0$, il reste :

  $$\varphi(L) = \theta \, L$$

- [1] On divise par $L$, non nul :

  $$\theta = \frac{\varphi(L)}{L}$$

::::

**Conclusion.** $\theta = \varphi / L$, en rad/mm si $\varphi$ est en radians et $L$ en millimètres. Si le diamètre ou le moment change, on fait le calcul tronçon par tronçon, puis on additionne les angles.

**Source.** [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA (institut national des sciences appliquées), 2017, « La torsion », p. 37-38](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf)

:::

## Le glissement et la contrainte tangentielle

À la distance $\rho$ du centre, la matière glisse d'un angle $\gamma$ proportionnel à $\rho$. La [loi de Hooke en glissement](cisaillement.md), $\tau = G\,\gamma$, donne ensuite la contrainte :

$$\gamma = \rho\,\theta \qquad \tau = G\,\rho\,\theta$$

- $\rho$ (lettre grecque « rhô ») est la distance au centre $O$, en mm ;
- $\gamma$ est l'angle de glissement, en radians ;
- $G$ est le **module de Coulomb** du matériau, en MPa : environ 80 800 MPa pour l'acier.

**Ce que cela représente.**

- **Données.** Arbre plein en acier S235, $G = 80\,800$ MPa, de diamètre 40 mm, tordu de $\theta = 2{,}415 \times 10^{-5}$ rad/mm.
- **Méthode.** À la surface, $\rho = R = 20$ mm : $\tau = G\,R\,\theta = 80\,800 \times 20 \times 2{,}415 \times 10^{-5}$.
- **Résultat.** $\tau = 39{,}0$ MPa en surface, $19{,}5$ MPa à mi-rayon, $\tau = 0$ au centre.
- **Interprétation.** La contrainte est une fonction linéaire de $\rho$ : le dessin de sa répartition est un triangle.

![Répartition de la contrainte tangentielle dans la section d'un arbre plein (d = 40 mm) soumis à M_t = 490,5 N·m : les flèches τ tournent dans le sens de M_t, perpendiculaires au rayon et proportionnelles à ρ, nulles au centre O ; le graphe exact τ = G ρ θ est une droite de 0 au centre à 39,0 MPa en surface (ρ = 20 mm)](img/trs-repartition.svg)

::: demonstration Du glissement à la contrainte

**Données.** Un arbre circulaire tordu, d'angle unitaire $\theta$. Les sections restent planes et tournent sans se déformer. Le matériau suit la loi de Hooke, $\tau = G\,\gamma$.

**On cherche.** Le glissement $\gamma$, puis la contrainte $\tau$, à la distance $\rho$ du centre.

**Raisonnement.** Démonstration directe : on compare deux sections distantes de $\mathrm{d}x$ et l'on exprime l'arc parcouru de deux façons.

:::: calcul Glissement et contrainte
- [3] Entre les deux sections, la rotation vaut $\mathrm{d}\varphi = \theta \, \mathrm{d}x$. Un point à la distance $\rho$ du centre parcourt l'arc :

  $$\rho \, \mathrm{d}\varphi = \rho \, \theta \, \mathrm{d}x$$

- [4] Le petit segment de longueur $\mathrm{d}x$, parallèle à l'axe, s'incline de $\gamma$. Son extrémité se déplace donc de $\mathrm{d}x \tan\gamma$, soit $\gamma \, \mathrm{d}x$, car $\tan\gamma \approx \gamma$ pour un petit angle en radians.
- [3] Les deux expressions donnent le même déplacement :

  $$\gamma \, \mathrm{d}x = \rho \, \theta \, \mathrm{d}x$$

- [2] On divise par $\mathrm{d}x$, non nul :

  $$\gamma = \rho \, \theta$$

- [1] On remplace $\gamma$ dans la loi de Hooke :

  $$\tau = G \, \rho \, \theta$$

::::

**Conclusion.** La contrainte, en MPa, est proportionnelle à la distance au centre. Elle est perpendiculaire au rayon, dans le plan de la section.

**Source.** [Eric Davalle, *Mécanique des structures I*, chapitre 8 « Torsion uniforme », École polytechnique fédérale de Lausanne, diapositives 8 et 9](https://epfl.ch/labs/lsms/wp-content/uploads/2018/10/Chap8.pdf)

:::

## La relation entre le moment et l'angle

Le moment de torsion est la somme des moments des contraintes sur toute la section. On obtient la relation entre le moment et l'angle unitaire :

$$M_t = G\,\theta\,I_0 \qquad \text{avec} \qquad I_0 = \int_S \rho^2 \, dS$$

**Ce que cela représente.**

- **Données.** Le moment $M_t$, le module de Coulomb $G$ et la section, résumée par son moment quadratique polaire $I_0$ (en mm⁴).
- **Méthode.** On isole l'angle : $\theta = M_t / (G\,I_0)$.
- **Résultat.** Pour $M_t = 490\,500$ N·mm, $G = 80\,800$ MPa et $I_0 = 251\,327$ mm⁴, on trouve $\theta \approx 2{,}415 \times 10^{-5}$ rad/mm.
- **Interprétation.** Le produit $G\,I_0$ est la **rigidité de torsion** : plus il est grand, moins l'arbre se tord.

::: demonstration Le moment, somme des moments des contraintes

**Données.** Section droite d'un arbre circulaire ; en chaque point, à la distance $\rho$ du centre, la contrainte $\tau = G\,\rho\,\theta$ est perpendiculaire au rayon.

**On cherche.** Le lien entre $M_t$ et $\theta$.

**Raisonnement.** Démonstration directe : le moment de torsion est la somme des moments, autour de l'axe, des petites forces $\tau\,dS$ ; on la calcule par une intégrale.

:::: calcul Moment de torsion à partir de la contrainte
- [3] Sur une petite surface $dS$, la contrainte exerce une petite force tangentielle :

  $$dF = \tau \, dS$$

- [4] Cette force est perpendiculaire au rayon : son bras de levier autour de l'axe est exactement $\rho$.
- [3] Son moment autour de l'axe vaut donc :

  $$dM_t = \rho \, \tau \, dS$$

- [3] On somme sur toute la section $S$, ce qui s'écrit avec une intégrale :

  $$M_t = \int_S \rho \, \tau \, dS$$

- [4] On remplace $\tau$ par son expression $\tau = G\,\rho\,\theta$ :

  $$M_t = \int_S \rho \, G \, \rho \, \theta \, dS$$

- [4] $G$ (même matériau partout) et $\theta$ (même rotation de la section) ne dépendent pas du point : par linéarité de l'intégrale, on les sort.
- [2] Il reste :

  $$M_t = G\,\theta \int_S \rho^2 \, dS$$

- [3] On nomme $I_0 = \int_S \rho^2 \, dS$ le moment quadratique polaire de la section, en mm⁴.
- [1] Résultat :

  $$M_t = G\,\theta\,I_0$$

::::

**Conclusion.** $M_t = G\,\theta\,I_0$, avec $M_t$ en N·mm, $G$ en MPa, $I_0$ en mm⁴ et $\theta$ en rad/mm.

**Source.** [Frédéric Golay, *Résistance des matériaux*, SeaTech, université de Toulon, « Torsion », p. 38 et 39](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) ; [Eric Davalle, *Mécanique des structures I*, chapitre 8 « Torsion uniforme », École polytechnique fédérale de Lausanne, diapositives 10](https://epfl.ch/labs/lsms/wp-content/uploads/2018/10/Chap8.pdf)

:::

## Le moment quadratique polaire d'une section circulaire

Le moment quadratique polaire $I_0$ ne dépend que de la forme de la section. Pour un arbre plein (diamètre $d$), puis pour un arbre creux de diamètres $D$ (extérieur) et $d$ (intérieur) :

$$I_0 = \frac{\pi d^4}{32} \qquad I_0 = \frac{\pi \left(D^4 - d^4\right)}{32}$$

**Ce que cela représente.**

- **Données.** Arbre plein, $d = 40$ mm ; arbre creux, $D = 42$ mm et $d = 25$ mm.
- **Méthode.** On applique les formules : $I_0 = \pi \times 40^4 / 32$ et $I_0 = \pi \times (42^4 - 25^4) / 32$.
- **Résultat.** $I_0 \approx 251\,327$ mm⁴ pour l'arbre plein, $I_0 \approx 267\,141$ mm⁴ pour l'arbre creux.
- **Interprétation.** $d$ est à la puissance 4 : doubler le diamètre multiplie $I_0$ par 16. L'arbre creux, à peine plus gros, a un $I_0$ un peu plus grand, avec 29 % de matière en moins.

![Calcul du moment quadratique polaire : section pleine de rayon R découpée en couronnes ; la couronne de rayon ρ et d'épaisseur dρ a pour aire dS = 2π ρ dρ ; section creuse de diamètres D et d : on n'intègre que de d/2 à D/2](img/trs-couronne.svg)

::: demonstration Le moment quadratique, couronne par couronne

**Données.** Section pleine de rayon $R = d/2$ ; section creuse entre les rayons $d/2$ et $D/2$.

**On cherche.** $I_0 = \int_S \rho^2 \, dS$.

**Raisonnement.** Démonstration directe : on découpe la section en couronnes fines, sur lesquelles $\rho$ est constant, puis on intègre de $0$ à $R$.

:::: calcul Moment quadratique polaire par intégration en couronnes
- [3] La couronne de rayon $\rho$ et d'épaisseur $d\rho$ a pour aire son périmètre fois son épaisseur :

  $$dS = 2\pi\rho \, d\rho$$

- [4] Tous les points de cette couronne sont à la même distance $\rho$ du centre : ils apportent tous $\rho^2$.
- [3] On remplace $dS$ dans l'intégrale, $\rho$ allant de $0$ à $R$ :

  $$I_0 = \int_0^R \rho^2 \times 2\pi\rho \, d\rho$$

- [4] On regroupe les puissances de $\rho$ et on sort la constante $2\pi$ :

  $$I_0 = 2\pi \int_0^R \rho^3 \, d\rho$$

- [4] Une primitive de $\rho \mapsto \rho^3$ est $\rho \mapsto \rho^4/4$.
- [2] On évalue entre $0$ et $R$ :

  $$I_0 = 2\pi \times \frac{R^4}{4} = \frac{\pi R^4}{2}$$

- [4] On remplace $R = d/2$, donc $R^4 = d^4/16$ :

  $$I_0 = \frac{\pi}{2} \times \frac{d^4}{16}$$

- [3] Pour une section creuse, seules les bornes changent : $\rho$ va de $d/2$ à $D/2$, avec la même primitive.

  $$I_0 = 2\pi \left[\frac{\rho^4}{4}\right]_{d/2}^{D/2}$$

- [4] On évalue aux deux bornes, puis on remplace $(D/2)^4 = D^4/16$ et $(d/2)^4 = d^4/16$ : c'est la différence des deux sections pleines.

  $$I_0 = \frac{\pi}{2} \times \frac{D^4 - d^4}{16}$$

- [1] Résultat :

  $$I_0 = \frac{\pi d^4}{32} \qquad I_0 = \frac{\pi \left(D^4 - d^4\right)}{32}$$

::::

**Conclusion.** $I_0 = \pi d^4/32$ pour un arbre plein et $I_0 = \pi (D^4 - d^4)/32$ pour un arbre creux, en mm⁴.

**Source.** [Frédéric Golay, *Résistance des matériaux*, SeaTech, université de Toulon, « Torsion », p. 39 et 40](https://freddy.univ-tln.fr/en/Doc/RDM.pdf)

:::

## La contrainte maximale

La contrainte est maximale à la surface, en $\rho = R$, où $R$ est le rayon extérieur :

$$\tau_{\max} = \frac{M_t \, R}{I_0}$$

Cette formule vaut pour un arbre plein ou creux. Pour un arbre plein de diamètre $d$, elle devient :

$$\tau_{\max} = \frac{16 \, M_t}{\pi d^3}$$

**Ce que cela représente.**

- **Données.** $M_t = 490\,500$ N·mm, arbre plein, $d = 40$ mm.
- **Méthode.** $\tau_{\max} = 16\,M_t / (\pi d^3) = 16 \times 490\,500 / (\pi \times 40^3)$.
- **Résultat.** $\tau_{\max} \approx 39{,}0$ MPa.
- **Interprétation.** $d$ est au cube : un diamètre 2 fois plus grand divise la contrainte par 8.

::: demonstration La contrainte en surface

**Données.** Un arbre circulaire de rayon extérieur $R$, avec $\tau = G\,\rho\,\theta$ et $M_t = G\,\theta\,I_0$.

**On cherche.** La contrainte maximale en fonction de $M_t$.

**Raisonnement.** Démonstration directe : on élimine $\theta$ entre les deux relations, puis on prend le point le plus éloigné du centre.

:::: calcul Contrainte maximale d'un arbre plein
- [3] On isole l'angle unitaire dans $M_t = G\,\theta\,I_0$ en divisant par $G\,I_0$, non nul :

  $$\theta = \frac{M_t}{G\,I_0}$$

- [3] On remplace $\theta$ dans $\tau = G\,\rho\,\theta$ :

  $$\tau = G\,\rho \times \frac{M_t}{G\,I_0}$$

- [4] $G$ est en haut et en bas : on simplifie par $G$.
- [2] Il reste $\tau = M_t\,\rho / I_0$, fonction croissante de $\rho$ car $M_t / I_0 > 0$ : elle est maximale pour le plus grand rayon $\rho = R$ :

  $$\tau_{\max} = \frac{M_t\,R}{I_0}$$

- [4] Arbre plein : on remplace $R = d/2$ et $I_0 = \pi d^4/32$ ; diviser par une fraction, c'est multiplier par son inverse :

  $$\tau_{\max} = M_t \times \frac{d}{2} \times \frac{32}{\pi d^4}$$

- [4] On simplifie $32/2 = 16$ et $d/d^4 = 1/d^3$.
- [1] Résultat :

  $$\tau_{\max} = \frac{16 \, M_t}{\pi d^3}$$

::::

**Conclusion.** La contrainte est en MPa si $M_t$ est en N·mm et les longueurs en mm. Le module $G$ a disparu : à dimensions et moment égaux, deux matériaux différents portent la même contrainte.

**Source.** [Frédéric Golay, *Résistance des matériaux*, SeaTech, université de Toulon, « Torsion », p. 39](https://freddy.univ-tln.fr/en/Doc/RDM.pdf)

:::

## Les conditions de résistance et de rigidité

La **condition de résistance** compare la contrainte maximale à la **résistance pratique au glissement** $R_{pg}$. C'est la limite élastique au glissement $R_{eg}$ divisée par un coefficient de sécurité $s$. Le [critère de Tresca](../fil-3-composees/criteres-tresca-von-mises.md) donne $R_{eg} = 0{,}5\,R_e$ : pour l'acier S235, 117,5 MPa.

Ici, $s = 3$ est un choix pédagogique pour un appareil de levage : dans un projet, il vient de la réglementation ou du cahier des charges. On trouve $R_{pg} = 117{,}5 / 3 \approx 39{,}2$ MPa :

$$\tau_{\max} \leq R_{pg}$$

La **condition de rigidité** limite l'angle de torsion unitaire. Le cahier des charges fixe cette limite. Sans autre donnée, ce cours prend 0,25 °/m, comme l'exemple d'arbre du [cours de Frédéric Golay](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) (p. 39) :

$$\theta \leq \theta_{\lim}$$

**Ce que cela représente.**

- **Données.** Arbre plein, $M_t$ connu, $R_{pg} \approx 39{,}2$ MPa, $\theta_{\lim} = 0{,}25$ °/m, soit $4{,}363 \times 10^{-6}$ rad/mm.
- **Méthode.** On isole $d$ dans chaque condition : $d \geq \sqrt[3]{16\,M_t / (\pi R_{pg})}$ et $d \geq \sqrt[4]{32\,M_t / (\pi G \theta_{\lim})}$.
- **Résultat.** Pour $M_t = 490\,500$ N·mm : $d \geq 39{,}96$ mm en résistance, $d \geq 61{,}4$ mm en rigidité.
- **Interprétation.** La plus grande des deux valeurs l'emporte. Avec ces deux limites, c'est la rigidité pour tout arbre plein de moins de 222 mm : $\theta_{\lim}$ est un angle par mètre, donc la longueur de l'arbre n'y change rien.

**Une simplification.** On garde $R_e = 235$ MPa pour tous les diamètres en S235. C'est la valeur nominale : la valeur garantie baisse pour les fortes épaisseurs. Dans un projet, on lit celle du diamètre choisi dans la norme du produit.

::: demonstration Le diamètre minimal dans les deux conditions

**Données.** Un arbre plein de diamètre $d$, avec $\tau_{\max} = 16\,M_t / (\pi d^3)$ et $\theta = M_t / (G\,I_0)$. Les limites $R_{pg}$ et $\theta_{\lim}$ sont positives.

**On cherche.** Le plus petit $d$ qui vérifie chaque condition.

**Raisonnement.** Démonstration directe : on isole $d$ dans chaque inégalité.

:::: calcul Isoler le diamètre dans les deux conditions
- [3] Résistance : on remplace $\tau_{\max}$ par son expression pour un arbre plein :

  $$\frac{16\,M_t}{\pi d^3} \leq R_{pg}$$

- [4] On multiplie par $d^3$, puis on divise par $R_{pg}$, tous deux positifs : le sens de l'inégalité ne change pas.

  $$d^3 \geq \frac{16\,M_t}{\pi R_{pg}}$$

- [4] La racine cubique est croissante : on l'applique aux deux membres.
- [3] Rigidité : on remplace $\theta = M_t / (G\,I_0)$ avec $I_0 = \pi d^4/32$ :

  $$\frac{32\,M_t}{G\,\pi d^4} \leq \theta_{\lim}$$

- [4] On multiplie par $d^4$, puis on divise par $G\,\theta_{\lim}$, positifs, et l'on prend la racine quatrième, croissante sur les nombres positifs.
- [1] Résultat :

  $$d \geq \sqrt[3]{\frac{16\,M_t}{\pi R_{pg}}} \qquad d \geq \sqrt[4]{\frac{32\,M_t}{\pi G \theta_{\lim}}}$$

::::

**Laquelle l'emporte ?** À la surface, $\tau_{\max} = G \, \theta \, d / 2$. Quand $\theta$ atteint sa limite, la contrainte atteint $R_{pg}$ pour un seul diamètre, noté $d_c$ :

$$d_c = \frac{2\,R_{pg}}{G\,\theta_{\lim}}$$

En dessous de $d_c$, $\theta$ atteint sa limite avant la contrainte : la rigidité impose le diamètre. Au-dessus, c'est la résistance. Avec 39,17 MPa et 0,25 °/m, $d_c \approx 222$ mm.

**Conclusion.** Les deux diamètres sont en mm, avec $M_t$ en N·mm, $R_{pg}$ et $G$ en MPa et $\theta_{\lim}$ en rad/mm. On garde le plus grand.

**Source.** [Frédéric Golay, *Résistance des matériaux*, SeaTech, université de Toulon, « Torsion », p. 39 et 40](https://freddy.univ-tln.fr/en/Doc/RDM.pdf), exemple avec les deux critères

:::

## La puissance transmise

Un arbre tourne à la fréquence de rotation $N$, en tr/min, et transmet le moment $M_t$. Sa vitesse angulaire est $\omega$ (lettre grecque « oméga »), en rad/s. Il transmet la puissance $P$, en watts :

$$P = M_t \, \omega \qquad \omega = \frac{2\pi N}{60}$$

**Ce que cela représente.**

- **Données.** Moteur de $P = 1\,500$ W à $N = 1\,450$ tr/min.
- **Méthode.** $\omega = 2\pi N / 60 = 2\pi \times 1\,450 / 60 \approx 151{,}84$ rad/s, puis $M_t = P / \omega = 1\,500 / 151{,}84$.
- **Résultat.** $M_t \approx 9{,}88$ N·m.
- **Interprétation.** À puissance égale, un arbre lent transmet un grand couple : l'arbre de sortie d'un réducteur est plus gros que l'arbre du moteur.

::: demonstration La puissance d'un arbre qui tourne

**Données.** Un arbre tourne à la vitesse angulaire constante $\omega$. Dans une section, chaque petite surface $dS$, à la distance $\rho$ de l'axe, transmet la force $\tau\,dS$, tangente au cercle de rayon $\rho$.

**On cherche.** La puissance transmise par la section, puis $\omega$ en fonction de $N$.

**Raisonnement.** Démonstration directe : on calcule la puissance de chaque petite force, puis on additionne.

:::: calcul Puissance transmise par une section
- [3] Un point à la distance $\rho$ de l'axe a la vitesse $v = \rho\,\omega$, tangente au même cercle.
- [3] La puissance d'une force dirigée comme la vitesse est leur produit :

  $$dP = \tau \, dS \times \rho \, \omega$$

- [4] La vitesse angulaire $\omega$ est la même pour toute la section : elle sort de l'intégrale.

  $$P = \omega \int_S \rho \, \tau \, dS$$

- [2] L'intégrale est le moment de torsion $M_t$, donc $P = M_t\,\omega$.
- [3] En 60 secondes, l'arbre fait $N$ tours de $2\pi$ radians.
- [1] Résultat :

  $$P = M_t \, \omega \qquad \omega = \frac{2\pi N}{60}$$

::::

**Conclusion.** La puissance est en watts si $M_t$ est en N·m et $\omega$ en rad/s. Avec $M_t$ en N·mm, il faut d'abord diviser par 1 000.

**Source.** [Pierre Stephan, *Cinématique du solide*, université Toulouse 2, partie « Mouvement de rotation autour d'un axe fixe »](https://moodle.luniversitenumerique.fr/pluginfile.php/57450/mod_page/content/7/cinematique-du-solide.pdf) pour la vitesse du point. [Thierry Nowak, *Fondamentaux de la transmission de puissance électromécanique*, « Choix du couple moteur », École nationale d'ingénieurs de Metz, université de Lorraine](https://opale.enim.univ-lorraine.fr/nowak2/motorisations_6KEL1M01/publications/650321F1_web.publi/auroraW/co/choix_couple_moteur.html) pour le couple tiré de la puissance

:::

| Symbole | Signification | Exemple à l'atelier |
|---|---|---|
| $M_t$ | moment de torsion (N·m ou N·mm) | 490,5 N·m sur l'arbre du tambour |
| $\varphi$ | angle de rotation d'une section (rad ou °) | 0,234° sur l'arbre de 1,2 m de l'exercice 6 |
| $\theta$ | angle de torsion unitaire (rad/mm ou °/m) | 0,195 °/m pour l'arbre de 60 mm de l'exercice 6 |
| $\rho$ | distance d'un point au centre de la section (mm) | 20 mm en surface d'un arbre de 40 mm |
| $\gamma$ | glissement, $\gamma = \rho\,\theta$ (rad) | inclinaison d'une génératrice |
| $\tau$ | contrainte tangentielle (MPa) | 39,0 MPa en surface d'un arbre de 40 mm |
| $G$ | module de Coulomb (MPa) | 80 800 MPa pour l'acier |
| $I_0$ | moment quadratique polaire (mm⁴) | $\pi d^4/32 \approx 251\,327$ mm⁴ pour 40 mm |
| $R_{pg}$ | résistance pratique au glissement (MPa) | 39,2 MPa, S235 avec $s = 3$ |
| $P$, $\omega$, $N$ | puissance (W), vitesse angulaire (rad/s), fréquence de rotation (tr/min) | 1 500 W, environ 151,8 rad/s et 1 450 tr/min |

# Le lien dans le fil rouge

```mermaid
flowchart TB
    A["Cisaillement :<br/>τ = G γ"] --> T["Torsion des arbres"]
    B["Torseur de cohésion :<br/>Mt seul"] --> T
    C["Calcul intégral :<br/>I0 = ∫ ρ² dS"] --> T
    T --> D["Flexion et torsion<br/>des arbres (fil 3)"]
    T --> E["Tresca, von Mises<br/>(fil 3)"]
    click A href "cisaillement.md"
    click B href "torseur-cohesion.md"
    click C href "../../mathematiques/fil-1-linearite/calcul-integral.md"
    click D href "../fil-3-composees/flexion-torsion-arbres.md"
    click E href "../fil-3-composees/criteres-tresca-von-mises.md"
```

La torsion réunit trois outils déjà vus :

- le [torseur de cohésion](torseur-cohesion.md) dit quand une section est en torsion simple, avec le seul moment $M_t$ ;
- le [cisaillement](cisaillement.md) donne la loi $\tau = G\,\gamma$ et la résistance pratique $R_{pg}$ ;
- le [calcul intégral](../../mathematiques/fil-1-linearite/calcul-integral.md) donne $I_0$ par intégration en couronnes.

Un arbre réel est à la fois tordu et fléchi, car les engrenages et les poulies le poussent aussi sur le côté. Le cours [flexion et torsion des arbres](../fil-3-composees/flexion-torsion-arbres.md) combine les deux contraintes avec les [critères de Tresca et de von Mises](../fil-3-composees/criteres-tresca-von-mises.md).

# Exemple travaillé

**Le palan de la potence d'atelier soulève la charge maximale, $F = 4\,905$ N. Son câble s'enroule sur un tambour de rayon 100 mm.** L'arbre du tambour est plein, en acier S235, avec $s = 3$ et $G = 80\,800$ MPa. On étudie la torsion seule, à vitesse constante. Choisir le diamètre en résistance, puis vérifier la rigidité avec $\theta_{\lim} = 0{,}25$ °/m.

![Le treuil du palan : le câble s'enroule sur un tambour de rayon 100 mm et porte F = 4 905 N, d'où un moment de torsion M_t = 490,5 N·m sur l'arbre ; en vue de côté, l'arbre du tambour entre deux paliers, entraîné par le réducteur](img/trs-treuil.svg)

**Étape 1, le moment de torsion.** La charge agit au rayon du tambour, $r = 100$ mm $= 0{,}1$ m. Son moment autour de l'axe est la force fois le bras de levier.

$$M_t = F \times r = 4\,905 \times 0{,}1 = 490{,}5 \text{ N·m}$$

Soit $M_t = 490\,500$ N·mm pour les calculs en N, mm et MPa.

**Étape 2, la résistance pratique.** $R_{eg} = 0{,}5\,R_e = 0{,}5 \times 235 = 117{,}5$ MPa, d'où :

$$R_{pg} = \frac{R_{eg}}{s} = \frac{117{,}5}{3} \approx 39{,}17 \text{ MPa}$$

On garde 39,17 MPa dans les calculs et l'on écrit 39,2 MPa dans les résultats.

**Étape 3, le diamètre en résistance.** On écrit $16\,M_t/(\pi d^3) \leq R_{pg}$ et on isole $d$, comme dans « Les conditions de résistance et de rigidité » :

$$d \geq \sqrt[3]{\frac{16 \times 490\,500}{\pi \times 39{,}17}} \approx 39{,}95 \text{ mm}$$

La valeur exacte est 39,954 mm : on l'arrondit vers le haut, 39,96 mm.

On choisit le diamètre usuel juste au-dessus, $d = 40$ mm. Alors $\tau_{\max} = 16 \times 490\,500/(\pi \times 40^3) \approx 39{,}0$ MPa, juste sous $R_{pg}$.

**Étape 4, l'angle de torsion.** Avec $I_0 = \pi \times 40^4/32 \approx 251\,327$ mm⁴ :

$$\theta = \frac{M_t}{G\,I_0} = \frac{490\,500}{80\,800 \times 251\,327} \approx 2{,}415 \times 10^{-5} \text{ rad/mm}$$

On convertit en °/m : $\theta = 2{,}415 \times 10^{-5} \times 180/\pi \times 1\,000 \approx 1{,}38$ °/m.

**Étape 5, la rigidité.** $1{,}38$ °/m dépasse nettement $0{,}25$ °/m : **la condition de rigidité n'est pas vérifiée** avec 40 mm. On isole $d$ dans $\theta \leq \theta_{\lim}$, avec $\theta_{\lim} = 4{,}363 \times 10^{-6}$ rad/mm :

$$d \geq \sqrt[4]{\frac{32 \times 490\,500}{\pi \times 80\,800 \times 4{,}363 \times 10^{-6}}} \approx 61{,}4 \text{ mm}$$

**Étape 6, le choix.** On retient le diamètre usuel $d = 65$ mm et l'on recalcule la contrainte :

$$\tau_{\max} = \frac{16 \times 490\,500}{\pi \times 65^3} \approx 9{,}1 \text{ MPa}$$

Puis l'angle unitaire, avec $I_0 = \pi \times 65^4/32 \approx 1\,752\,481$ mm⁴, converti en °/m :

$$\theta = \frac{490\,500}{80\,800 \times 1\,752\,481} \approx 3{,}464 \times 10^{-6} \text{ rad/mm} \approx 0{,}198 \text{ °/m}$$

Les deux conditions sont vérifiées ; la rigidité impose le diamètre.

**Étape 7, contrôler autrement.** À la surface, $\tau_{\max} = G\,\theta\,d/2 = 80\,800 \times 3{,}464 \times 10^{-6} \times 32{,}5 \approx 9{,}1$ MPa : on retrouve la contrainte de l'étape 6.

![Arbre du tambour, M_t = 490,5 N·m, graphes exacts en fonction du diamètre d de 35 à 80 mm : à gauche τ max = 16 M_t/(π d³), qui coupe Rpg = 39,2 MPa vers d = 40 mm ; 39,0 MPa pour d = 40 mm, 9,1 MPa pour d = 65 mm ; à droite θ en °/m, qui coupe θ lim = 0,25 °/m en d = 61,4 mm ; 1,38 °/m pour d = 40 mm, 0,198 °/m pour d = 65 mm](img/trs-graphe-ex.svg)

**Sur le graphe.**

- **Courbe bleue.** $\tau_{\max}$ décroît comme $1/d^3$ ; elle passe sous $R_{pg}$ à partir de 40 mm.
- **Courbe violette.** $\theta$ décroît comme $1/d^4$ ; elle ne passe sous 0,25 °/m qu'à partir de 61,4 mm.
- **Points orange.** À 40 mm, la résistance tient mais $\theta = 1{,}38$ °/m ; à 65 mm, tout est vérifié.
- **Interprétation.** La rigidité est la condition la plus sévère : on passe de 40 mm à 65 mm.

**Et si l'arbre est court ?** L'angle total est $\varphi = \theta\,L$. Sur 200 mm, l'arbre de 40 mm ne se tord que de $1{,}38 \times 0{,}2 \approx 0{,}28$°. Le cahier des charges peut donc accepter une limite plus large ; le calcul reste le même.

# Pièges classiques

> **Piège classique** : mélanger les unités.
>
> - **Copie fautive.** « $M_t = 490{,}5$ N·m et $d = 40$ mm, donc $\tau_{\max} = 16 \times 490{,}5 / (\pi \times 40^3) \approx 0{,}039$ MPa. »
> - **Diagnostic.** Avec $d$ en mm, il faut $M_t$ en N·mm. Le résultat est 1 000 fois trop petit.
> - **Correction.** $M_t = 490\,500$ N·mm, donc $\tau_{\max} \approx 39{,}0$ MPa.

> **Piège n°2** : garder l'angle en degrés dans $M_t = G\,\theta\,I_0$.
>
> - **Copie fautive.** « $\theta_{\lim} = 0{,}25$ °/m $= 0{,}00025$ par mm, donc $d \approx 22{,}3$ mm. »
> - **Diagnostic.** Cette relation demande $\theta$ en radians par millimètre.
> - **Correction.** $\theta_{\lim} = 4{,}363 \times 10^{-6}$ rad/mm, donc $d \geq 61{,}4$ mm.

> **Piège n°3** : ne vérifier que la résistance.
>
> - **Copie fautive.** « $\tau_{\max} = 39{,}0 \leq 39{,}2$ MPa, donc l'arbre de 40 mm convient. »
> - **Diagnostic.** Il manque la seconde condition : cet arbre se tord de 1,38 °/m.
> - **Correction.** On calcule les deux diamètres et l'on garde le plus grand.

> **Piège n°4** : soustraire les diamètres avant de prendre la puissance 4.
>
> - **Copie fautive.** « $D = 42$ mm et $d = 25$ mm, donc $I_0 = \pi \times (42 - 25)^4 / 32 \approx 8\,200$ mm⁴. »
> - **Diagnostic.** On retire le moment du trou à celui du disque : $D^4 - d^4$ n'est pas $(D - d)^4$.
> - **Correction.** $I_0 = \pi \times (42^4 - 25^4) / 32 \approx 267\,141$ mm⁴.

> **Piège n°5** : prendre la vitesse du moteur pour l'arbre de sortie d'un réducteur.
>
> - **Copie fautive.** « Il sort 3 760 W et le moteur tourne à 1 450 tr/min, donc $M_t = 3\,760 / 151{,}84 \approx 24{,}8$ N·m. »
> - **Diagnostic.** L'arbre de sortie tourne 10 fois moins vite, à 145 tr/min.
> - **Correction.** $M_t = 3\,760 / 15{,}184 \approx 247{,}6$ N·m.

# Exercices corrigés

Mettez en pratique. Essayez chaque exercice avant de regarder la solution.

## Exercice 1 — La rallonge d'une clé à douille

**Difficulté : 1/5**

**Énoncé.** Un mécanicien serre un écrou à $M_t = 40$ N·m avec une clé à douille. La rallonge, entre le cliquet et la douille, est assimilée à un arbre plein de diamètre $d = 12$ mm. Le fabricant admet une contrainte tangentielle de 250 MPa dans son acier.

1. Calculer le moment quadratique polaire $I_0$ de la rallonge.
2. Calculer la contrainte tangentielle maximale.
3. La rallonge résiste-t-elle ?

**Solution**

1. **Moment quadratique.** $I_0 = \pi d^4 / 32 = \pi \times 12^4 / 32 \approx 2\,035{,}8$ mm⁴.
2. **Contrainte.** $\tau_{\max} = 16\,M_t / (\pi d^3) = 16 \times 40\,000 / (\pi \times 12^3) \approx 117{,}9$ MPa.
3. **Verdict.** $117{,}9 \leq 250$ MPa : la rallonge **résiste**.

::: demonstration

**Données.** $M_t = 40$ N·m $= 40\,000$ N·mm ; $d = 12$ mm ; contrainte admise 250 MPa.

**On cherche.** $I_0$, $\tau_{\max}$ et le verdict.

**Raisonnement.** Démonstration directe : on applique les formules d'un arbre plein, puis la condition de résistance.

**Étape 1, le moment quadratique.** Pour une section pleine de diamètre $d$ :

$$I_0 = \frac{\pi d^4}{32} = \frac{\pi \times 20\,736}{32} \approx 2\,035{,}8 \text{ mm}^4$$

**Étape 2, la contrainte maximale.** À la surface, $\rho = d/2 = 6$ mm, donc $\tau_{\max} = M_t \times 6 / I_0 = 240\,000 / 2\,035{,}8 \approx 117{,}9$ MPa, ce que donne aussi $16\,M_t / (\pi d^3)$.

**Conclusion.** La rallonge travaille à ≈ 117,9 MPa en surface, moins de la moitié des 250 MPa admis : elle résiste.

:::

```python run
from math import pi

TORQUE = 40000  # N·mm
DIAMETER = 12  # mm
ALLOWED_SHEAR = 250  # MPa


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


polar_moment = pi * DIAMETER**4 / 32
max_shear = TORQUE * (DIAMETER / 2) / polar_moment
print(f"I0 = {fr(polar_moment)} mm⁴ ; τ max = {fr(max_shear)} MPa")
holds = max_shear <= ALLOWED_SHEAR
print("la rallonge résiste" if holds else "contrainte trop forte")
```

![Exercice 1 : contrainte tangentielle dans la section de la rallonge de Ø 12 mm sous 40 N·m, τ(ρ) = Mt ρ / I0, nulle au centre, ≈ 117,9 MPa en surface (ρ = 6 mm) ; limite admise 250 MPa](img/trs-rallonge.svg)

**Sur le graphe.**

- **Droite bleue.** La contrainte croît en ligne droite du centre ($\rho = 0$) à la surface ($\rho = 6$ mm).
- **Point rouge.** En surface, 117,9 MPa : c'est là que la matière est la plus chargée.
- **Interprétation.** Le cœur de la rallonge travaille peu : c'est pourquoi un tube peut remplacer un rond plein.

## Exercice 2 — Le moteur du palan

**Difficulté : 2/5**

Le moteur du palan fournit $P = 1{,}5$ kW sur son arbre, à $N = 1\,450$ tr/min. Son arbre est plein, en acier S235, avec $R_{pg} \approx 39{,}2$ MPa.

1. Calculer la vitesse angulaire et le moment de torsion $M_t$ (le couple) sur l'arbre moteur.
2. En déduire le diamètre minimal en résistance, puis choisir un diamètre parmi 10, 12, 15, 17 et 20 mm.
3. Comment varie $M_t$ si la même puissance est transmise à une autre vitesse ?

**Solution**

1. **Moment de torsion.** $\omega = 2\pi \times 1\,450/60 \approx 151{,}84$ rad/s, puis $M_t = P/\omega = 1\,500/151{,}84 \approx 9{,}879$ N·m, soit 9,88 N·m.
2. **Diamètre.** $d \geq \sqrt[3]{16 \times 9\,879/(\pi \times 39{,}17)} \approx 10{,}9$ mm ; on choisit $d = 12$ mm, avec $\tau_{\max} \approx 29{,}1$ MPa. La rigidité n'est pas demandée ici ; elle se vérifie à part, comme à l'exercice 6.
3. **Autre vitesse.** À puissance constante, $M_t = 60\,P/(2\pi N)$ : le moment est inversement proportionnel à $N$. À 2 900 tr/min, il est divisé par 2 : 4,94 N·m.

::: demonstration

**Données.** $P = 1\,500$ W ; $N = 1\,450$ tr/min ; $R_{pg} = 117{,}5/3 \approx 39{,}17$ MPa ; arbre plein.

**On cherche.** Le moment de torsion $M_t$, le diamètre minimal $d$ et la loi $M_t(N)$.

**Raisonnement.** Démonstration directe : la relation $P = M_t\,\omega$ donne le moment, puis la condition de résistance donne le diamètre.

:::: calcul Couple et diamètre de l'arbre moteur
- [3] On isole le moment dans $P = M_t\,\omega$ en divisant par $\omega$, non nul, avec $\omega = 2\pi N / 60$ :

  $$M_t = \frac{P}{\omega} = \frac{60\,P}{2\pi N}$$

- [3] À puissance constante, seul $N$ varie : $M_t$ est inversement proportionnel à $N$.
- [3] La condition de résistance s'écrit :

  $$\frac{16\,M_t}{\pi d^3} \leq R_{pg}$$

- [4] On multiplie par $d^3$ et on divise par $R_{pg}$, tous deux positifs. Le sens de l'inégalité ne change pas, et la racine cubique est croissante :

  $$d \geq \sqrt[3]{\frac{16\,M_t}{\pi R_{pg}}}$$

- [4] Application numérique : $\omega \approx 151{,}84$ rad/s, puis $M_t = 1\,500 / 151{,}84 \approx 9{,}879$ N·m, soit 9 879 N·mm.
- [4] Le quotient $16 \times 9\,879 / (\pi \times 39{,}17)$ vaut environ 1 284 mm³ ; sa racine cubique vaut environ 10,87 mm.
- [1] Résultat, avec le diamètre arrondi vers le haut :

  $$M_t \approx 9{,}88 \text{ N·m} \qquad d \geq 10{,}9 \text{ mm}$$

::::

On choisit $d = 12$ mm et l'on vérifie :

$$\tau_{\max} = \frac{16 \times 9\,879}{\pi \times 12^3} \approx 29{,}1 \text{ MPa}$$

**Conclusion.** Le moment de torsion vaut 9,88 N·m. L'arbre moteur doit faire au moins 10,9 mm : on prend 12 mm, où $\tau_{\max} \approx 29{,}1$ MPa reste sous 39,2 MPa. À 2 900 tr/min, la même puissance demande un moment 2 fois plus petit, 4,94 N·m.

:::

```python run
import math

power = 1500  # W
speed = 1450  # tr/min
allowed_shear = 0.5 * 235 / 3  # MPa


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


omega = 2 * math.pi * speed / 60
torque = power / omega
d_min = (16 * torque * 1000 / (math.pi * allowed_shear)) ** (1 / 3)
shear_12 = 16 * torque * 1000 / (math.pi * 12 ** 3)
torque_2900 = power / (2 * math.pi * 2900 / 60)
print(f"ω = {fr(omega, 2)} rad/s")
print(f"Mt = {fr(torque, 2)} N·m")
print(f"d minimal = {fr(d_min, 1)} mm")
print(f"τ max pour 12 mm = {fr(shear_12, 1)} MPa")
print(f"Mt à 2 900 tr/min = {fr(torque_2900, 2)} N·m")
```

![Moment de torsion sur l'arbre moteur à puissance constante P = 1,5 kW, graphe exact M_t = 60 P/(2π N) pour N de 500 à 3 000 tr/min : hyperbole décroissante ; 9,88 N·m à 1 450 tr/min, 4,94 N·m à 2 900 tr/min](img/trs-graphe-ex1.svg)

**Sur le graphe.**

- **Courbe bleue.** C'est une hyperbole : le moment de torsion diminue quand la vitesse augmente.
- **Points orange.** 9,88 N·m à 1 450 tr/min, 4,94 N·m à 2 900 tr/min : vitesse doublée, moment divisé par 2.
- **Interprétation.** Le réducteur, qui baisse la vitesse, augmente le couple : ses arbres lents sont plus gros.

## Exercice 3 — Arbre creux contre arbre plein

**Difficulté : 3/5**

On remplace un arbre plein de diamètre $d_0$ par un arbre creux de même matériau. Son diamètre extérieur est $D$, son diamètre intérieur $d = 0{,}6\,D$. Sous le même moment $M_t$, il doit avoir la même contrainte maximale.

1. Exprimer $D$ en fonction de $d_0$.
2. Calculer le rapport des masses, à longueur égale, et le gain de masse.
3. Application : $d_0 = 40$ mm.

**Solution**

1. **Même résistance.** Il faut la même valeur de $I_0/R$. On trouve $D = d_0 / \sqrt[3]{1 - 0{,}6^4} \approx 1{,}047\,d_0$.
2. **Masses.** À longueur et matériau égaux, les masses sont dans le rapport des aires : $0{,}702$. L'arbre creux est environ **30 % plus léger**.
3. **Application.** $D \approx 41{,}9$ mm et $d \approx 25{,}1$ mm.

::: demonstration

**Données.** Arbre plein $d_0$ ; arbre creux $D$ et $d = k\,D$ avec $k = 0{,}6$ ; même $M_t$, même $\tau_{\max}$.

**On cherche.** $D$ en fonction de $d_0$ et le rapport des masses $m$.

**Raisonnement.** Démonstration directe : on égale les contraintes maximales des deux arbres, puis on compare leurs aires.

:::: calcul Arbre creux de même résistance
- [3] Pour l'arbre creux, $R = D/2$ et $I_0 = \pi (D^4 - k^4 D^4)/32$, donc :

  $$\tau_{\max} = \frac{M_t \times D/2}{\pi D^4 (1 - k^4)/32} = \frac{16\,M_t}{\pi D^3 (1 - k^4)}$$

- [4] On a simplifié par $D$ en haut et en bas, puis regroupé $32/2 = 16$.
- [3] On égale à la contrainte de l'arbre plein, $16\,M_t/(\pi d_0^3)$, et on simplifie par $16\,M_t/\pi$, non nul :

  $$\frac{1}{D^3 (1 - k^4)} = \frac{1}{d_0^3}$$

- [4] Deux nombres non nuls égaux ont des inverses égaux : on passe aux inverses.

  $$D^3 (1 - k^4) = d_0^3$$

- [4] Avec $k = 0{,}6$ : $k^4 = 0{,}1296$, donc $1 - k^4 = 0{,}8704$.
- [2] On isole $D$ par la racine cubique, croissante :

  $$D = \frac{d_0}{\sqrt[3]{0{,}8704}} \approx 1{,}047\,d_0$$

- [3] Les masses, à longueur et masse volumique égales, sont dans le rapport des aires :

  $$m = \frac{\pi (D^2 - d^2)/4}{\pi d_0^2/4} = \frac{D^2 (1 - k^2)}{d_0^2}$$

- [4] On remplace $D^2 = d_0^2 / (1 - k^4)^{2/3}$ : la fonction $m(k) = (1 - k^2)/(1 - k^4)^{2/3}$ ne dépend que de $k$.
- [4] Application numérique : $1 - k^2 = 0{,}64$ et $0{,}8704^{2/3} \approx 0{,}9116$.
- [1] Résultat :

  $$D \approx 1{,}047\,d_0 \qquad m = \frac{0{,}64}{0{,}9116} \approx 0{,}702$$

::::

Pour $d_0 = 40$ mm, on multiplie :

$$D \approx 1{,}047 \times 40 \approx 41{,}9 \text{ mm} \qquad d = 0{,}6 \times 41{,}9 \approx 25{,}1 \text{ mm}$$

**Conclusion.** $D \approx 1{,}047\,d_0$, et l'arbre creux pèse 0,702 fois l'arbre plein, soit un gain d'environ 30 %. Pour $d_0 = 40$ mm, $D \approx 41{,}9$ mm et $d \approx 25{,}1$ mm.

:::

```python run
k = 0.6
d0 = 40


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


ratio_d = (1 / (1 - k ** 4)) ** (1 / 3)
mass_ratio = ratio_d ** 2 * (1 - k ** 2)
print(f"D / d0 = {fr(ratio_d, 3)}")
print(f"masse creux / masse plein = {fr(mass_ratio, 3)}")
print(f"gain = {100 * (1 - mass_ratio):.0f} %")
print(f"D = {fr(d0 * ratio_d, 1)} mm, d = {fr(k * d0 * ratio_d, 1)} mm")
```

![Masse d'un arbre creux rapportée à celle de l'arbre plein qui a la même résistance, graphe exact m = (1 − k²)/(1 − k⁴)^(2/3) pour k = d/D de 0 à 0,9 : 1 pour k = 0, 0,702 pour k = 0,6 (gain de 30 %), 0,387 pour k = 0,9](img/trs-graphe-ex2.svg)

**Sur le graphe.**

- **Courbe verte.** Elle part de 1 (arbre plein) et descend quand le trou grandit.
- **Points orange.** 0,702 pour $k = 0{,}6$ ; 0,387 pour $k = 0{,}9$, un tube mince.
- **Interprétation.** On enlève la matière du centre, qui travaille peu ; mais une paroi trop mince peut se cabosser ou se plisser. On ne pousse donc pas $k$ jusqu'à 1.

## Exercice 4 — L'arbre étagé : contrainte et angle par tronçon

**Difficulté : 3/5**

**Énoncé.** Un arbre en acier C45 ($G = 80\,800$ MPa) transmet $M_t = 400$ N·m. Il a deux tronçons : 500 mm de Ø 40 mm, puis 300 mm de Ø 30 mm. On admet $R_{pg} = 80$ MPa.

1. Calculer la contrainte maximale dans chaque tronçon. Où l'arbre est-il le plus sollicité ? Résiste-t-il ?
2. Calculer l'angle de torsion de chaque tronçon, puis l'angle total entre les deux bouts, en degrés.
3. Quel tronçon se tord le plus ? Pourquoi ?

**Solution**

1. **Contraintes.** Ø 40 : $\tau \approx 31{,}8$ MPa ; Ø 30 : $\tau \approx 75{,}5$ MPa. Le petit tronçon est le plus sollicité, et $75{,}5 \leq 80$ : l'arbre résiste.
2. **Angles.** $\varphi_1 = M_t L_1 / (G I_{01}) \approx 0{,}009849$ rad et $\varphi_2 \approx 0{,}018676$ rad ; total $\approx 0{,}028525$ rad, soit $\approx 1{,}634°$.
3. **Comparaison.** Le tronçon de Ø 30, pourtant plus court, se tord presque deux fois plus. $I_0$ varie comme $d^4$ : par mètre, il se tord $(40/30)^4 \approx 3{,}16$ fois plus.

::: demonstration

**Données.** $M_t = 400\,000$ N·mm ; $G = 80\,800$ MPa ; tronçon 1 : $d_1 = 40$ mm, $L_1 = 500$ mm ; tronçon 2 : $d_2 = 30$ mm, $L_2 = 300$ mm ; $R_{pg} = 80$ MPa.

**On cherche.** $\tau_{\max}$ et $\varphi$ dans chaque tronçon, puis l'angle total.

**Raisonnement.** Démonstration directe : le moment de torsion est le même dans les deux tronçons. On applique à chacun les formules de l'arbre plein, puis on additionne les angles.

**Étape 1, les moments quadratiques.** $I_{01} = \pi \times 40^4 / 32 \approx 251\,327$ mm⁴ et $I_{02} = \pi \times 30^4 / 32 \approx 79\,522$ mm⁴.

**Étape 2, les contraintes.** $\tau_1 = 16 \times 400\,000 / (\pi \times 40^3) \approx 31{,}8$ MPa et $\tau_2 = 16 \times 400\,000 / (\pi \times 30^3) \approx 75{,}5$ MPa.

**Étape 3, les angles.** Pour un tronçon de longueur $L$, $\varphi = \theta\,L$ avec $\theta = M_t / (G\,I_0)$ :

:::: calcul Angle de torsion total de l'arbre étagé
- [3] Somme des angles des deux tronçons :

  $$\varphi = \frac{M_t\,L_1}{G\,I_{01}} + \frac{M_t\,L_2}{G\,I_{02}}$$

- [4] Tronçon 1 : $400\,000 \times 500 / (80\,800 \times 251\,327) \approx 0{,}009849$ rad.
- [4] Tronçon 2 : $400\,000 \times 300 / (80\,800 \times 79\,522) \approx 0{,}018676$ rad.
- [4] Somme $\approx 0{,}028525$ rad ; on multiplie par $180 / \pi$ pour passer en degrés.
- [1] Résultat :

  $$\varphi \approx 0{,}028525 \text{ rad} \approx 1{,}634°$$

::::

**Conclusion.** Le tronçon de Ø 30 mm travaille à ≈ 75,5 MPa, sous les 80 MPa admis. L'arbre se tord en tout de ≈ 1,634°, dont près des deux tiers dans ce petit tronçon.

:::

```python run
from math import degrees, pi

TORQUE = 400000  # N·mm
SHEAR_MODULUS = 80800  # MPa
ALLOWED_SHEAR = 80  # MPa
SEGMENTS = ((40, 500), (30, 300))  # (diameter mm, length mm)


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


total_angle = 0.0
for diameter, length in SEGMENTS:
    polar_moment = pi * diameter**4 / 32
    max_shear = 16 * TORQUE / (pi * diameter**3)
    angle = TORQUE * length / (SHEAR_MODULUS * polar_moment)
    total_angle += angle
    verdict = "tient" if max_shear <= ALLOWED_SHEAR else "trop"
    print(f"Ø {diameter} : τ = {fr(max_shear)} MPa ({verdict})")
    print(f"  φ = {fr(angle, 6)} rad")
print(f"angle total = {fr(total_angle, 6)} rad")
print(f"soit {fr(degrees(total_angle), 3)}°")
```

![Exercice 4 : rotation des sections le long de l'arbre étagé, en degrés : de 0 à x = 500 mm (Ø 40), pente faible, ≈ 0,564° ; de 500 à 800 mm (Ø 30), pente plus forte, jusqu'à ≈ 1,634° ; contraintes ≈ 31,8 MPa puis ≈ 75,5 MPa](img/trs-etage.svg)

**Sur le graphe.**

- **Premier segment.** Sur le tronçon de Ø 40, la rotation monte doucement jusqu'à 0,564° en 500 mm.
- **Second segment.** Sur le tronçon de Ø 30, la pente est plus de trois fois plus forte : 1,07° de plus en 300 mm.
- **Interprétation.** L'angle total se lit au bout : 1,634°. Pour rendre l'arbre plus rigide, c'est le petit diamètre qu'il faut grossir.

## Exercice 5 — L'arbre qui distribue la puissance à deux machines

**Difficulté : 4/5**

**Énoncé.** Un arbre plein de Ø 35 mm, en acier ($G = 80\,800$ MPa), tourne à $N = 600$ tr/min. En $A$ ($x = 0$), une poulie motrice lui apporte $P = 15$ kW. En $B$ ($x = 0{,}8$ m), une machine prélève 9 kW ; en $C$ ($x = 1{,}5$ m), une seconde machine prélève les 6 kW restants. On néglige les pertes.

1. Calculer la vitesse angulaire, puis le moment de torsion dans les tronçons $AB$ et $BC$.
2. Calculer la contrainte maximale dans chaque tronçon.
3. Calculer l'angle de torsion entre $A$ et $C$, en degrés.

**Solution**

1. **Moments.** $\omega = 2\pi \times 600 / 60 \approx 62{,}832$ rad/s. Sur $AB$, toute la puissance passe : $M_{AB} = 15\,000 / 62{,}832 \approx 238{,}7$ N·m. Sur $BC$, il ne reste que 6 kW : $M_{BC} \approx 95{,}5$ N·m.
2. **Contraintes.** $\tau_{AB} \approx 28{,}4$ MPa et $\tau_{BC} \approx 11{,}3$ MPa : le tronçon $AB$ est le plus sollicité.
3. **Angle.** $\varphi_{AC} = (M_{AB} \times 800 + M_{BC} \times 700) / (G\,I_0) \approx 0{,}02166$ rad, soit $\approx 1{,}241°$.

::: demonstration

**Données.** $d = 35$ mm ; $G = 80\,800$ MPa ; $N = 600$ tr/min ; 15 kW entrent en $A$ ; 9 kW sortent en $B$, à 800 mm ; 6 kW sortent en $C$, à 1 500 mm.

**On cherche.** $M_t(x)$ sur chaque tronçon, $\tau_{\max}$ et l'angle $\varphi_{AC}$.

**Raisonnement.** Démonstration directe : on coupe l'arbre dans chaque tronçon ; la puissance qui traverse la coupure donne le moment, par $P = M_t\,\omega$. Puis formules de l'arbre plein, tronçon par tronçon.

**Étape 1, les moments.** Dans $AB$, la coupure laisse à droite les deux machines, qui prélèvent 15 kW ; dans $BC$, la seule machine $C$, 6 kW. Avec $\omega \approx 62{,}832$ rad/s, $M_{AB} \approx 238\,732$ N·mm et $M_{BC} \approx 95\,493$ N·mm.

**Étape 2, contraintes et angle.** $I_0 = \pi \times 35^4 / 32 \approx 147\,324$ mm⁴, le même sur toute la longueur.

:::: calcul Contraintes et angle de torsion entre A et C
- [3] Contrainte en surface, $\tau = 16\,M_t / (\pi d^3)$ avec $\pi \times 35^3 \approx 134\,695$ mm³ :

  $$\tau_{AB} \approx \frac{16 \times 238\,732}{134\,695} \approx 28{,}4 \text{ MPa}$$

- [4] De même, $\tau_{BC} \approx 16 \times 95\,493 / 134\,695 \approx 11{,}3$ MPa.
- [3] Angles : $\varphi_{AB} = M_{AB} \times 800 / (G\,I_0) \approx 0{,}01604$ rad et $\varphi_{BC} = M_{BC} \times 700 / (G\,I_0) \approx 0{,}00562$ rad.
- [4] Somme : $0{,}01604 + 0{,}00562 \approx 0{,}02166$ rad ; fois $180 / \pi$ pour les degrés.
- [1] Résultat :

  $$\varphi_{AC} \approx 0{,}02166 \text{ rad} \approx 1{,}241°$$

::::

**Conclusion.** Le moment vaut ≈ 238,7 N·m sur $AB$ et ≈ 95,5 N·m sur $BC$. La contrainte maximale, ≈ 28,4 MPa, est dans $AB$. La poulie $C$ tourne à la même vitesse que la poulie $A$, avec un retard fixe de ≈ 1,241°.

:::

```python run
from math import degrees, pi

DIAMETER = 35  # mm
SHEAR_MODULUS = 80800  # MPa
SPEED = 600  # rpm
INPUT_POWER = 15000  # W at A
TAKE_OFFS = ((800, 9000), (1500, 6000))  # (position mm, power W) at B and C


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


omega = 2 * pi * SPEED / 60
polar_moment = pi * DIAMETER**4 / 32
print(f"ω = {fr(omega, 3)} rad/s ; I0 = {fr(polar_moment, 0)} mm⁴")
power, start, total_angle = INPUT_POWER, 0, 0.0
for position, taken in TAKE_OFFS:
    torque = power / omega * 1000  # N·mm
    max_shear = 16 * torque / (pi * DIAMETER**3)
    total_angle += torque * (position - start) / (SHEAR_MODULUS * polar_moment)
    print(f"de {start} à {position} mm : Mt = {fr(torque / 1000)} N·m")
    print(f"  τ = {fr(max_shear)} MPa")
    power, start = power - taken, position
print(f"angle entre A et C = {fr(total_angle, 5)} rad")
print(f"soit {fr(degrees(total_angle), 3)}°")
```

![Exercice 5 : diagramme du moment de torsion le long de l'arbre de Ø 35 mm à 600 tr/min : ≈ 238,7 N·m de A (x = 0) à B (0,8 m), ≈ 95,5 N·m de B à C (1,5 m) ; τ ≈ 28,4 MPa puis ≈ 11,3 MPa ; angle entre A et C ≈ 1,241°](img/trs-distribution.svg)

**Sur le graphe.**

- **Premier palier.** Entre $A$ et $B$, toute la puissance traverse l'arbre : 238,7 N·m.
- **Marche en B.** La machine $B$ prélève 9 kW : le moment tombe à 95,5 N·m.
- **Interprétation.** À vitesse donnée, le moment suit la puissance qui traverse la coupure : on pourrait affiner l'arbre après $B$.

## Exercice 6 — Arbre de transmission

**Difficulté : 4/5**

Un moteur transmet $P = 11$ kW à $N = 300$ tr/min à un réducteur, par un arbre plein, en acier S235, de longueur $L = 1{,}2$ m porté par deux paliers. On prend $s = 3$ ($R_{pg} \approx 39{,}2$ MPa), $G = 80\,800$ MPa et $\theta_{\lim} = 0{,}25$ °/m.

![Montage de l'exercice 6 : un moteur électrique de 11 kW à 300 tr/min, un accouplement, un arbre de transmission de 1,2 m porté par deux paliers, puis le réducteur ; l'arbre est tordu sur toute sa longueur](img/trs-montage.svg)

1. Calculer le moment de torsion.
2. Calculer le diamètre minimal en résistance, puis en rigidité.
3. Choisir un diamètre usuel (de 5 en 5 mm) et calculer l'angle de torsion total de l'arbre.

**Solution**

1. **Moment.** $\omega = 2\pi \times 300/60 = 10\pi \approx 31{,}42$ rad/s, puis $M_t = 11\,000/(10\pi) \approx 350{,}1$ N·m.
2. **Diamètres.** Résistance : $d \geq 35{,}8$ mm. Rigidité : $d \geq 56{,}4$ mm. La rigidité l'emporte.
3. **Choix.** $d = 60$ mm : $\tau_{\max} \approx 8{,}3$ MPa, $\theta \approx 0{,}195$ °/m, et l'angle total vaut $0{,}195 \times 1{,}2 \approx 0{,}234°$.

::: demonstration

**Données.** $P = 11\,000$ W ; $N = 300$ tr/min ; $L = 1\,200$ mm ; $R_{pg} \approx 39{,}17$ MPa ; $G = 80\,800$ MPa ; $\theta_{\lim} = 0{,}25$ °/m.

**On cherche.** $M_t$, les deux diamètres minimaux, le diamètre choisi et l'angle total $\varphi$.

**Raisonnement.** Démonstration directe : la puissance donne le moment, chaque condition donne un diamètre, et l'on garde le plus grand.

:::: calcul Dimensionnement de l'arbre de transmission
- [3] Vitesse angulaire, puis moment de torsion par $M_t = P/\omega$ :

  $$\omega = \frac{2\pi \times 300}{60} = 10\pi \approx 31{,}42 \text{ rad/s}$$

- [2] $M_t = 11\,000 / (10\pi) \approx 350{,}1$ N·m, soit 350 141 N·mm.
- [3] Condition de résistance, isolée comme à l'exemple travaillé :

  $$d \geq \sqrt[3]{\frac{16 \times 350\,141}{\pi \times 39{,}17}} \approx 35{,}71 \text{ mm}$$

  On arrondit vers le haut : 35,8 mm.

- [4] On convertit la limite de rigidité en rad/mm : $0{,}25 \times \pi/180 / 1\,000 \approx 4{,}363 \times 10^{-6}$ rad/mm.
- [3] Condition de rigidité, $M_t/(G\,\pi d^4/32) \leq \theta_{\lim}$, isolée en multipliant par $d^4$ et en divisant par $G\,\theta_{\lim}$, positifs :

  $$d \geq \sqrt[4]{\frac{32 \times 350\,141}{\pi \times 80\,800 \times 4{,}363 \times 10^{-6}}} \approx 56{,}4 \text{ mm}$$

- [4] Le diamètre usuel juste au-dessus de 56,4 mm est 60 mm ; on calcule $I_0 = \pi \times 60^4/32 \approx 1\,272\,345$ mm⁴.
- [3] Angle unitaire pour 60 mm :

  $$\theta = \frac{350\,141}{80\,800 \times 1\,272\,345} \approx 3{,}406 \times 10^{-6} \text{ rad/mm}$$

- [4] En °/m : $3{,}406 \times 10^{-6} \times 180/\pi \times 1\,000 \approx 0{,}195$ °/m ; la fonction $\varphi(x) = \theta\,x$ est linéaire, donc l'angle total est $\theta\,L$.
- [1] Résultat :

  $$d = 60 \text{ mm} \qquad \theta \approx 0{,}195 \text{ °/m} \qquad \varphi = 0{,}195 \times 1{,}2 \approx 0{,}234°$$

::::

On vérifie aussi la contrainte avec le diamètre choisi :

$$\tau_{\max} = \frac{16 \times 350\,141}{\pi \times 60^3} \approx 8{,}3 \text{ MPa}$$

**Conclusion.** $M_t \approx 350{,}1$ N·m. Il faut 35,8 mm en résistance et 56,4 mm en rigidité. On choisit 60 mm, avec $\tau_{\max} \approx 8{,}3$ MPa, $\theta \approx 0{,}195$ °/m et un angle total de 0,234°.

:::

```python run
import math

power = 11000  # W
speed = 300  # tr/min
length = 1.2  # m
shear_modulus = 80800  # MPa
allowed_shear = 0.5 * 235 / 3  # MPa
twist_limit = math.radians(0.25) / 1000  # rad/mm
diameter = 60  # mm


def fr(value, digits):
    return f"{value:.{digits}f}".replace(".", ",")


torque = power / (2 * math.pi * speed / 60) * 1000  # N·mm
d_strength = (16 * torque / (math.pi * allowed_shear)) ** (1 / 3)
d_stiffness = 32 * torque / (math.pi * shear_modulus * twist_limit)
d_stiffness = d_stiffness ** 0.25
max_shear = 16 * torque / (math.pi * diameter ** 3)
twist = torque / (shear_modulus * math.pi * diameter ** 4 / 32)
twist = math.degrees(twist) * 1000  # °/m
print(f"Mt = {fr(torque / 1000, 1)} N·m")
print(f"résistance : {fr(d_strength, 2)} mm")
print(f"rigidité : {fr(d_stiffness, 2)} mm")
print(f"Ø {diameter} : τ max = {fr(max_shear, 1)} MPa")
print(f"Ø {diameter} : θ = {fr(twist, 3)} °/m")
print(f"angle total = {fr(twist * length, 3)}°")
```

![Arbre de transmission, M_t = 350,1 N·m, graphes exacts en fonction du diamètre d : à gauche τ max de 30 à 80 mm, qui coupe Rpg = 39,2 MPa vers d = 35,7 mm ; 8,3 MPa pour d = 60 mm ; à droite θ en °/m de 40 à 80 mm, qui coupe θ lim = 0,25 °/m en d = 56,4 mm ; 0,195 °/m pour d = 60 mm](img/trs-graphe-ex3.svg)

**Sur le graphe.**

- **Panneau de gauche.** La courbe coupe $R_{pg}$ vers 35,7 mm.
- **Panneau de droite.** L'angle unitaire ne passe sous 0,25 °/m qu'à partir de 56,4 mm.
- **Points orange.** À 60 mm, 8,3 MPa et 0,195 °/m : les deux conditions sont vérifiées.
- **Interprétation.** La rigidité impose le diamètre ; en contrainte, l'arbre de 60 mm n'utilise qu'environ 21 % de $R_{pg}$.

**Décision : on retient un arbre plein, $d = 60$ mm.** Son angle unitaire, 0,195 °/m, reste sous la limite de 0,25 °/m. L'arbre se tord de 0,234° sur 1,2 m.

## Exercice 7 — L'arbre de sortie d'un réducteur et sa clavette (exercice pivot : puissance, torsion, puis cisaillement)

**Difficulté : 5/5**

**Énoncé.** Un moteur de 4 kW tournant à 1 450 tr/min entraîne un réducteur de rapport 1/10 et de rendement $\eta = 0{,}94$. L'arbre de sortie, plein, en acier C45 ($R_e = 340$ MPa, $G = 80\,800$ MPa), entraîne un tambour de convoyeur par une clavette parallèle.

Le bureau d'études prend $R_{eg} = 0{,}5\,R_e$ et $s = 2$. L'arbre est court : on accepte $\theta_{\lim} = 1$ °/m. Les diamètres vont de 5 en 5 mm.

La clavette a une section de 12 mm × 8 mm, largeur $b$ fois hauteur. On la coupe dans une barre, à une longueur de 18, 20, 22 ou 25 mm. On admet 60 MPa de cisaillement dans la clavette. On néglige la rainure qu'elle demande dans l'arbre.

![Exercice 7 : moteur de 4 kW à 1 450 tr/min, réducteur 1/10 de rendement 0,94, arbre de sortie de diamètre d à choisir, clavette 12 × 8 de longueur ℓ dans le moyeu du tambour](img/trs-reducteur.svg)

**Rappel.** [Puissance et rendement](../../physique/fil-3-energie-puissance/puissance-rendement.md) : le rendement $\eta$ (lettre grecque « êta ») est la part de puissance qui ressort. La puissance de sortie vaut $P_s = \eta\,P_a$, où $P_a$ est la puissance reçue.

**Rappel.** [Cisaillement](cisaillement.md) : une clavette qui transmet le moment $M_t$ sur un arbre de diamètre $d$ porte l'effort $T = 2\,M_t/d$ dans son plan cisaillé, d'aire $b \times \ell$.

1. Calculer la puissance, la vitesse angulaire et le moment de torsion en sortie de réducteur.
2. Calculer le diamètre minimal en résistance, puis en rigidité. Choisir $d$.
3. Calculer l'effort sur la clavette et sa longueur minimale au cisaillement. Choisir $\ell$.

**Solution**

1. **Sortie du réducteur.** $P_s = 0{,}94 \times 4\,000 = 3\,760$ W ; $N_s = 145$ tr/min, $\omega \approx 15{,}184$ rad/s ; $M_t = 3\,760 / 15{,}184 \approx 247{,}6$ N·m.
2. **Diamètre.** $R_{pg} = 0{,}5 \times 340 / 2 = 85$ MPa. Résistance : $d \geq 24{,}6$ mm. Rigidité : $d \geq 36{,}6$ mm. La rigidité l'emporte : **$d = 40$ mm**, avec $\tau_{\max} \approx 19{,}7$ MPa et $\theta \approx 0{,}699$ °/m.
3. **Clavette.** $T = 2 \times 247\,623 / 40 \approx 12\,381$ N ; $\ell \geq 12\,381 / (12 \times 60) \approx 17{,}2$ mm : **$\ell = 18$ mm**, à $\tau \approx 57{,}3$ MPa.

**Ce calcul ne suffit pas pour la clavette.** Ses flancs sont aussi écrasés contre la rainure : c'est le **matage**. Si la moitié de la hauteur porte, soit 4 mm, la pression vaut $12\,381 / (4 \times 18) \approx 172$ MPa. Si le moyeu admet moins, il faut une clavette plus longue.

**Décision : arbre de sortie de Ø 40 mm ; clavette 12 × 8 × 18 mm au cisaillement, à confirmer au matage.** C'est la rigidité qui fixe l'arbre : un Ø 35 se tordrait de ≈ 1,19 °/m. L'arbre de Ø 40 ne travaille qu'à ≈ 19,7 MPa.

::: demonstration

**Données.** $P_a = 4\,000$ W ; $N_m = 1\,450$ tr/min ; rapport 1/10 ; $\eta = 0{,}94$ ; $R_e = 340$ MPa ; $R_{eg} = 0{,}5\,R_e$ ; $s = 2$ ; $G = 80\,800$ MPa ; $\theta_{\lim} = 1$ °/m ; clavette $b = 12$ mm, 60 MPa admis.

**On cherche.** $M_t$ en sortie, le diamètre $d$ de l'arbre et la longueur $\ell$ de la clavette.

**Raisonnement.** Démonstration directe : le bilan de puissance du réducteur donne le moment. Les deux conditions de torsion donnent le diamètre, puis la condition de cisaillement donne la longueur de la clavette.

**Étape 1, le moment en sortie.** Le réducteur divise la vitesse par 10 et garde 94 % de la puissance. Donc $N_s = 145$ tr/min et $\omega = 2\pi \times 145 / 60 \approx 15{,}184$ rad/s. Le moment vaut $M_t = P_s / \omega \approx 247{,}62$ N·m, soit 247 623 N·mm.

**Étape 2, le diamètre.**

:::: calcul Diamètre de l'arbre en résistance et en rigidité
- [3] Résistance, avec $R_{pg} = 85$ MPa :

  $$d \geq \sqrt[3]{\frac{16\,M_t}{\pi R_{pg}}} \qquad \text{soit} \qquad d \geq 24{,}6 \text{ mm}$$

- [4] $\theta_{\lim} = 1$ °/m $= \pi / 180 / 1\,000 \approx 1{,}745 \times 10^{-5}$ rad/mm.
- [3] Rigidité :

  $$d \geq \sqrt[4]{\frac{32\,M_t}{\pi G \theta_{\lim}}} \qquad \text{soit} \qquad d \geq 36{,}6 \text{ mm}$$

- [4] On prend le plus grand, arrondi au multiple de 5 supérieur : 40 mm. Vérification : $\tau_{\max} \approx 19{,}7$ MPa et $\theta \approx 0{,}699$ °/m ; Ø 35 donnerait 1,19 °/m, trop.
- [1] Résultat :

  $$d = 40 \text{ mm}$$

::::

**Étape 3, la clavette.** L'effort tangentiel au rayon de l'arbre vaut $T = 2\,M_t / d \approx 12\,381$ N. La condition $T / (b\,\ell) \leq 60$ MPa donne $\ell \geq 17{,}2$ mm ; la longueur de 18 mm convient, à $\tau = 12\,381 / (12 \times 18) \approx 57{,}3$ MPa.

**Conclusion.** En sortie, $M_t \approx 247{,}6$ N·m. L'arbre de Ø 40 mm respecte la rigidité (≈ 0,699 °/m) avec une contrainte de ≈ 19,7 MPa. La clavette 12 × 8 × 18 mm travaille à ≈ 57,3 MPa en cisaillement.

:::

```python run
from math import ceil, pi, radians

MOTOR_POWER = 4000  # W
MOTOR_SPEED = 1450  # rpm
GEAR_RATIO = 1 / 10
EFFICIENCY = 0.94
YIELD_STRENGTH = 340  # MPa, C45
SHEAR_RATIO = 0.5
SAFETY_FACTOR = 2
SHEAR_MODULUS = 80800  # MPa
TWIST_LIMIT = radians(1) / 1000  # rad/mm, 1 °/m
DIAMETER_STEP = 5  # mm
KEY_WIDTH = 12  # mm
KEY_ALLOWED_SHEAR = 60  # MPa
KEY_LENGTHS = (18, 20, 22, 25)  # mm


def fr(value, digits=1):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


power = EFFICIENCY * MOTOR_POWER
omega = 2 * pi * MOTOR_SPEED * GEAR_RATIO / 60
torque = power / omega * 1000  # N·mm
allowed = SHEAR_RATIO * YIELD_STRENGTH / SAFETY_FACTOR
d_strength = (16 * torque / (pi * allowed)) ** (1 / 3)
d_stiffness = (32 * torque / (pi * SHEAR_MODULUS * TWIST_LIMIT)) ** 0.25
diameter = DIAMETER_STEP * ceil(max(d_strength, d_stiffness) / DIAMETER_STEP)
max_shear = 16 * torque / (pi * diameter**3)
twist = torque / (SHEAR_MODULUS * pi * diameter**4 / 32)  # rad/mm
twist = twist * 180 / pi * 1000  # °/m
print(f"P = {fr(power, 0)} W ; ω = {fr(omega, 3)} rad/s")
print(f"Mt = {fr(torque / 1000)} N·m")
print(f"résistance : {fr(d_strength, 2)} mm")
print(f"rigidité : {fr(d_stiffness, 2)} mm ; choix : {diameter} mm")
print(f"τ max = {fr(max_shear)} MPa ; θ = {fr(twist, 3)} °/m")
key_force = 2 * torque / diameter
min_length = key_force / (KEY_WIDTH * KEY_ALLOWED_SHEAR)
key_length = next(size for size in KEY_LENGTHS if size >= min_length)
key_shear = key_force / (KEY_WIDTH * key_length)
print(f"T = {fr(key_force, 0)} N ; ℓ min = {fr(min_length)} mm")
print(f"clavette 12 × 8 × {key_length} : τ = {fr(key_shear)} MPa")
```

![Exercice 7 : diamètre minimal de l'arbre de sortie selon le critère, pour Mt ≈ 247,6 N·m : résistance ≈ 24,6 mm, rigidité à 1 °/m ≈ 36,6 mm ; diamètre retenu 40 mm (τ ≈ 19,7 MPa, θ ≈ 0,699 °/m) ; clavette 12 × 8 × 18 mm à ≈ 57,3 MPa](img/trs-reducteur-choix.svg)

**Sur le schéma.**

- **Barre bleue.** La résistance seule demanderait un arbre de 24,6 mm.
- **Barre orange.** La rigidité, 1 °/m, en demande 36,6 mm : c'est elle qui fixe le diamètre.
- **Trait vert.** Le diamètre retenu, 40 mm, premier multiple de 5 au-dessus des deux barres.
- **Interprétation.** Dans un arbre dimensionné en rigidité, la contrainte reste faible, 19,7 MPa. La clavette, elle, travaille près de sa limite.

# Ce qu'il faut retenir

## Cinq questions pour vérifier

Répondez par écrit, sans relire le cours, puis ouvrez les réponses. Une calculatrice suffit.

1. Un arbre transmet 2 000 W à la vitesse angulaire de 100 rad/s. Calculez son moment de torsion.
2. On double le diamètre d'un arbre plein sans changer le moment. Par combien la contrainte maximale est-elle divisée ? Et l'angle unitaire ?
3. Dans un arbre plein, la contrainte vaut 30 MPa en surface. Combien vaut-elle au centre ? À la moitié du rayon ?
4. Lina affirme : « La contrainte de cet arbre est sous la limite, donc son diamètre convient. » Vrai ou faux ? Justifiez par une phrase.
5. Cette question vient du cours sur le cisaillement. Un axe a une seule section cisaillée, de 100 mm², sous un effort de 6 000 N. Calculez la contrainte moyenne.

**Solution**

1. **20 N·m.** On divise 2 000 par 100. À revoir : [La puissance transmise](#la-puissance-transmise).
2. **Par 8, puis par 16.** La contrainte dépend du cube du diamètre, l'angle de sa puissance 4. À revoir : [La contrainte maximale](#la-contrainte-maximale) et [Le moment quadratique polaire d'une section circulaire](#le-moment-quadratique-polaire-d-une-section-circulaire).
3. **0 au centre, 15 MPa à mi-rayon.** La contrainte est proportionnelle à la distance au centre. À revoir : [Une contrainte qui grandit avec le rayon](#une-contrainte-qui-grandit-avec-le-rayon).
4. **Faux.** Il faut aussi vérifier que l'arbre ne se tord pas trop. À revoir : [Résister et rester rigide](#resister-et-rester-rigide).
5. **60 MPa.** On divise 6 000 N par 100 mm². À revoir : [cisaillement](cisaillement.md).

## L'essentiel

- En torsion simple, il ne reste qu'un moment autour de l'axe ; les sections tournent sans se déformer.
- La contrainte est nulle au centre et maximale à la surface.
  - $\boldsymbol{\tau = G\,\rho\,\theta}$
- Le moment et l'angle par unité de longueur sont proportionnels.
  - $\boldsymbol{M_t = G\,\theta\,I_0}$
- Moment quadratique polaire, plein puis creux.
  - $\boldsymbol{I_0 = \pi d^4 / 32}$
  - $\boldsymbol{I_0 = \pi (D^4 - d^4) / 32}$
- Contrainte maximale, cas général puis arbre plein.
  - $\boldsymbol{\tau_{\max} = M_t\,R / I_0}$
  - $\boldsymbol{\tau_{\max} = 16\,M_t / (\pi d^3)}$
- Il y a deux conditions, et on garde le plus grand diamètre.
  - $\boldsymbol{\tau_{\max} \leq R_{pg}}$
  - $\boldsymbol{\theta \leq \theta_{\lim}}$
- La puissance donne le moment.
  - $\boldsymbol{P = M_t\,\omega}$
  - $\boldsymbol{\omega = 2\pi N / 60}$
- Image mentale : une pile de pièces de monnaie que l'on tord. Chaque pièce tourne un peu plus que celle du dessous, et c'est le bord qui glisse le plus.

# Récapitulatif / antisèche

| Ce que je veux faire | Outil / formule | Section |
|---|---|---|
| Trouver le moment de torsion d'un moteur | $M_t = P/\omega$, $\omega = 2\pi N/60$ | Exercice 2 |
| Calculer la contrainte maximale d'un arbre plein | $\tau_{\max} = 16\,M_t/(\pi d^3)$, avec $M_t$ en N·mm et $d$ en mm | Exercice 1 |
| Calculer celle d'un arbre creux | $\tau_{\max} = M_t\,R/I_0$, avec $R = D/2$ et $I_0 = \pi(D^4 - d^4)/32$ | Exercice 3 |
| Calculer l'angle de torsion | $\theta = M_t/(G\,I_0)$ en rad/mm, puis $\varphi = \theta\,L$ | Exercice 6 |
| Traiter un arbre étagé | $\varphi = \theta\,L$ dans chaque tronçon, puis additionner | Exercice 4 |
| Tracer le moment le long d'un arbre | $M_t$ = puissance qui traverse la coupure divisée par $\omega$ | Exercice 5 |
| Dimensionner en résistance | $d \geq \sqrt[3]{16\,M_t/(\pi R_{pg})}$ | Exemple travaillé |
| Dimensionner en rigidité | $d \geq \sqrt[4]{32\,M_t/(\pi G \theta_{\lim})}$ | Exemple travaillé |
| Remplacer un arbre plein $d_0$ par un creux de même résistance | $D = d_0 / \sqrt[3]{1 - k^4}$, avec $k$ = diamètre intérieur ÷ diamètre extérieur | Exercice 3 |
| Passer un réducteur | puissance × rendement, vitesse × rapport, puis $M_t = P/\omega$ | Exercice 7 |
| Trouver l'effort sur une clavette | $T = 2M_t/d$, puis cisaillement et matage | Exercice 7 |
| Savoir quelle condition l'emporte | rigidité si $d < 2R_{pg}/(G\,\theta_{\lim})$, résistance au-dessus | Les conditions de résistance et de rigidité |
| Convertir rad/mm en °/m | multiplier par $180/\pi$ puis par 1 000 | L'angle de torsion unitaire |

# Ressources et liens

## Sources du cours

- [Frédéric Golay, *Résistance des matériaux*, SeaTech, université de Toulon (PDF)](https://freddy.univ-tln.fr/en/Doc/RDM.pdf) : preuves « Le moment, somme des moments des contraintes », « Le moment quadratique, couronne par couronne », « La contrainte en surface » et « Le diamètre minimal dans les deux conditions » ; limite de 0,25 °/m prise dans son exemple.
- [Pierre Stephan et Vincent Blanchot, *Résistance des matériaux*, INSA, 2017 (PDF)](https://moodle.luniversitenumerique.fr/pluginfile.php/830/mod_resource/content/2/INSA-Alternance-2017.pdf) : observations sur un barreau tordu, limite aux sections circulaires ; preuve « De l'angle unitaire à l'angle total ».
- [Eric Davalle, *Mécanique des structures I*, chapitre 8 « Torsion uniforme », École polytechnique fédérale de Lausanne (PDF)](https://epfl.ch/labs/lsms/wp-content/uploads/2018/10/Chap8.pdf) : preuves « Du glissement à la contrainte » et « Le moment, somme des moments des contraintes ».
- [Pierre Stephan, *Cinématique du solide*, université Toulouse 2, partie « Mouvement de rotation autour d'un axe fixe »](https://moodle.luniversitenumerique.fr/pluginfile.php/57450/mod_page/content/7/cinematique-du-solide.pdf) : vitesse d'un point, preuve « La puissance d'un arbre qui tourne ».
- [Thierry Nowak, *Fondamentaux de la transmission de puissance électromécanique*, « Choix du couple moteur », École nationale d'ingénieurs de Metz, université de Lorraine](https://opale.enim.univ-lorraine.fr/nowak2/motorisations_6KEL1M01/publications/650321F1_web.publi/auroraW/co/choix_couple_moteur.html) : couple tiré de la puissance, même preuve.

## Vidéos et liens

- [Vidéo — Fondation UNIT : sollicitations simples, la torsion](https://www.youtube.com/watch?v=rLkt-vCKNlY)
- [Vidéo — TSI Alès : torsion](https://www.youtube.com/watch?v=lg6qUoRuuT8)
- [YouTube — torsion des arbres circulaires, cours de résistance des matériaux](https://www.youtube.com/results?search_query=torsion+arbre+circulaire+rdm+cours)
- [YouTube — dimensionnement d'un arbre en torsion, résistance et rigidité](https://www.youtube.com/results?search_query=dimensionnement+arbre+torsion+condition+rigidit%C3%A9)
- [YouTube — moment quadratique polaire d'un cercle](https://www.youtube.com/results?search_query=moment+quadratique+polaire+cercle+d%C3%A9monstration)
- [Annuaire des sites de résistance des matériaux (cours, exercices, formulaires)](../parcours/ressources.md)
